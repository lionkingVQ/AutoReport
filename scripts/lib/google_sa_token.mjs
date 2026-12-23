/**
 * Lấy access token Google từ service account — KHÔNG phụ thuộc package ngoài.
 *
 * Vì sao có file này: sáu script `play_*.mjs` đều `createRequire` gói
 * `google-auth-library` từ `tools/play-mcp/package.json`, mà node_modules dưới
 * `tools/` cố ý không commit (runtime chỉ cần bản bundle `server.mjs`). Hệ quả:
 * mọi lệnh đẩy Google Play chết ngay dòng import trên máy vừa `git pull`, với lỗi
 * `Cannot find module 'google-auth-library'` — không phải lỗi quyền, không phải
 * lỗi chìa khoá, nên rất dễ đi tìm sai chỗ. Đúng cùng một lỗi đã gặp với
 * `jsonwebtoken` ở nhánh App Store, và cách chữa cũng vậy: `node:crypto` ký được
 * RS256 sẵn.
 *
 * Luồng chuẩn của Google (OAuth 2.0 JWT bearer): tự ký một JWT bằng khoá riêng
 * của service account rồi đổi lấy access token ở `token_uri`. Token sống 1 giờ;
 * hàm này giữ lại trong bộ nhớ tiến trình và tự lấy mới khi gần hết hạn.
 */
import crypto from "node:crypto";
import fs from "node:fs";

const b64url = (input) => Buffer.from(input).toString("base64url");
const cache = new Map();

/**
 * @param {object} opts
 * @param {string} opts.keyFile  đường dẫn file JSON của service account
 * @param {string[]} opts.scopes
 * @returns {Promise<string>} access token
 */
export async function getGoogleAccessToken({ keyFile, scopes }) {
  if (!keyFile) throw new Error("getGoogleAccessToken: thiếu keyFile");
  if (!Array.isArray(scopes) || scopes.length === 0) throw new Error("getGoogleAccessToken: thiếu scopes");

  const scope = scopes.join(" ");
  const cacheKey = `${keyFile}::${scope}`;
  const hit = cache.get(cacheKey);
  // Lấy mới khi còn dưới 60 giây: token hết hạn giữa một lượt tải nhiều ảnh sẽ
  // fail ở giữa, để lại listing nửa cũ nửa mới.
  if (hit && hit.expiresAt - Date.now() > 60_000) return hit.token;

  let sa;
  try {
    sa = JSON.parse(fs.readFileSync(keyFile, "utf8"));
  } catch (error) {
    throw new Error(`Không đọc được service account '${keyFile}': ${error.message}`);
  }
  if (!sa.client_email || !sa.private_key) {
    throw new Error(`File '${keyFile}' thiếu client_email hoặc private_key — không phải khoá service account`);
  }
  const tokenUri = sa.token_uri || "https://oauth2.googleapis.com/token";

  const now = Math.floor(Date.now() / 1000);
  const header = { alg: "RS256", typ: "JWT", kid: sa.private_key_id };
  const payload = { iss: sa.client_email, scope, aud: tokenUri, iat: now, exp: now + 3600 };
  const signingInput = `${b64url(JSON.stringify(header))}.${b64url(JSON.stringify(payload))}`;
  const signature = crypto.sign("RSA-SHA256", Buffer.from(signingInput), crypto.createPrivateKey(sa.private_key));
  const assertion = `${signingInput}.${b64url(signature)}`;

  const res = await fetch(tokenUri, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion }),
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`Đổi token Google thất bại (HTTP ${res.status}): ${text.slice(0, 400)}`);
  const body = JSON.parse(text);
  if (!body.access_token) throw new Error(`Phản hồi token không có access_token: ${text.slice(0, 400)}`);

  cache.set(cacheKey, {
    token: body.access_token,
    expiresAt: Date.now() + (Number(body.expires_in) || 3600) * 1000,
  });
  return body.access_token;
}

/**
 * Bản bọc giữ đúng hình dạng `new GoogleAuth({keyFile, scopes}).getClient()` mà
 * các script đang gọi, để thay thế mà không phải sửa lại luồng của từng script.
 */
export function googleAuthShim({ keyFile, scopes }) {
  return {
    async getClient() {
      return {
        async getAccessToken() {
          return { token: await getGoogleAccessToken({ keyFile, scopes }) };
        },
      };
    },
  };
}

export default { getGoogleAccessToken, googleAuthShim };
