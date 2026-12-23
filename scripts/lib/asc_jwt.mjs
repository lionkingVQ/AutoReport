/**
 * Ký JWT ES256 cho App Store Connect — KHÔNG phụ thuộc package ngoài.
 *
 * Vì sao có file này: sáu script asc_*.mjs trước đây đều `createRequire` gói
 * `jsonwebtoken` từ `tools/asc-mcp/package.json`, mà thư mục node_modules dưới
 * tools cố ý KHÔNG commit (.gitignore — runtime chỉ cần bản bundle server.mjs).
 * Hệ quả: cả sáu lệnh đẩy ASO chết ngay dòng import trên máy vừa `git pull`, với
 * lỗi `Cannot find module 'jsonwebtoken'` — không phải lỗi quyền, không phải lỗi
 * chìa khoá, nên rất dễ đi tìm sai chỗ. `node:crypto` ký được ES256 sẵn, nên
 * không cần dependency nào.
 *
 * `exp` KHÔNG đổi so với bản cũ: `expiresIn` của jsonwebtoken cũng tính từ
 * `payload.iat` khi payload đã có `iat`, nên cả hai đường đều ra `exp = iat + 1200`.
 * Khác biệt duy nhất là bỏ được dependency. Đừng viết lại chỗ này thành "bản cũ
 * ký sai" — nó không sai, nó chỉ cần một gói không có trên máy vừa clone.
 */
import crypto from "node:crypto";

const b64url = (input) => Buffer.from(input).toString("base64url");

/**
 * @param {object} opts
 * @param {string} opts.privateKeyPem  nội dung file .p8
 * @param {string} opts.keyId          Key ID (vào header `kid`)
 * @param {number} opts.issuedAt       epoch giây cho `iat`
 * @param {number} [opts.ttlSeconds]   mặc định 1200 (20 phút — trần của Apple)
 * @param {string} [opts.issuerId]     BẮT BUỘC với chìa Team: vào claim `iss` thay cho `sub: "user"`.
 *   Chìa Team ký theo kiểu chìa cá nhân (thiếu `iss`) thì Apple trả 401 NOT_AUTHORIZED,
 *   đọc như sai quyền chứ không như sai loại chìa.
 * @returns {string} JWT dạng compact
 */
export function signAscToken({ privateKeyPem, keyId, issuedAt, ttlSeconds = 1200, issuerId }) {
  if (!privateKeyPem) throw new Error("signAscToken: thiếu privateKeyPem");
  if (!keyId) throw new Error("signAscToken: thiếu keyId");
  if (!Number.isFinite(issuedAt)) throw new Error("signAscToken: issuedAt phải là epoch giây");

  const header = { alg: "ES256", kid: keyId, typ: "JWT" };
  const payload = issuerId
    ? { iss: issuerId, aud: "appstoreconnect-v1", iat: issuedAt, exp: issuedAt + ttlSeconds }
    : { sub: "user", aud: "appstoreconnect-v1", iat: issuedAt, exp: issuedAt + ttlSeconds };
  const signingInput = `${b64url(JSON.stringify(header))}.${b64url(JSON.stringify(payload))}`;
  // `ieee-p1363` trả chữ ký thô R||S 64 byte — đúng dạng JWS đòi.
  // Mặc định của node là DER, dán vào JWT sẽ bị Apple trả 401 mà không nói vì sao.
  const signature = crypto.sign("sha256", Buffer.from(signingInput), {
    key: crypto.createPrivateKey(privateKeyPem),
    dsaEncoding: "ieee-p1363",
  });
  return `${signingInput}.${b64url(signature)}`;
}

export default { signAscToken };
