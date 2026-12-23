/**
 * Chọn chìa App Store Connect theo NHÀ của sản phẩm đang xét.
 *
 * Vì sao có file này: cả sáu script asc_*.mjs từng gõ cứng chìa của nhà thứ nhất
 * (`R0PE1MN5CTT6`). Danh mục có BA nhà Apple (config/asc-accounts.json), và
 * config/projects.json đã khai từng sản phẩm thuộc nhà nào ở trường
 * `asc_account`. Gõ cứng nhà thứ nhất nghĩa là mọi lệnh đẩy cho 37 app thuộc
 * nhà 2 và nhà 3 đều gọi API bằng chìa không thấy app đó. Apple trả
 * `404 NOT_FOUND ... no resource of type 'apps' with id ...` — đọc như thể app
 * không tồn tại, nên rất dễ đi tìm sai chỗ. Đã gặp thật 04/09/2026 với một sản
 * phẩm thuộc nhà thứ hai.
 *
 * Thứ tự ưu tiên: biến môi trường (ASC_KEY_ID / ASC_KEY_PATH / ASC_ACCOUNT) →
 * nhà khai trong projects.json của sản phẩm đang xét → nhà đầu tiên trong sổ.
 */
import fs from "node:fs";
import path from "node:path";

/**
 * @param {object} opts
 * @param {string} opts.repoRoot
 * @param {string} [opts.ascAccount]  giá trị projectField("asc_account") của sản phẩm
 * @returns {{account: string, keyId: string, keyPath: string, keyType: string, issuerId: (string|undefined), source: string}}
 */
export function resolveAscKey({ repoRoot, ascAccount }) {
  const booksPath = path.join(repoRoot, "config", "asc-accounts.json");
  let accounts = [];
  try {
    accounts = JSON.parse(fs.readFileSync(booksPath, "utf8"));
  } catch (error) {
    throw new Error(`Không đọc được config/asc-accounts.json: ${error.message}`);
  }
  if (!Array.isArray(accounts) || accounts.length === 0) {
    throw new Error("config/asc-accounts.json rỗng — không biết dùng chìa nào");
  }

  const wanted = process.env.ASC_ACCOUNT || ascAccount || null;
  let hit = wanted ? accounts.find((a) => a.name === wanted) : accounts[0];
  let source = wanted ? (process.env.ASC_ACCOUNT ? "env ASC_ACCOUNT" : "projects.json asc_account") : "nhà đầu tiên trong sổ";
  if (wanted && !hit) {
    const names = accounts.map((a) => a.name).join(", ");
    throw new Error(
      `Nhà Apple '${wanted}' không có trong config/asc-accounts.json (đang có: ${names}). ` +
        "Khai thêm nhà đó vào sổ, hoặc sửa trường asc_account trong config/projects.json.",
    );
  }

  // ASC_KEY_ID đè keyId thì đường .p8 phải đi THEO keyId đó, không lấy của nhà
  // giải từ projects.json: mọi nhà trong sổ đều khai p8Path, nên lấy p8Path của
  // nhà khác nghĩa là token có `kid` của chìa A mà ký bằng khoá riêng của chìa B
  // → Apple trả 401, và 401 đọc như "sai quyền" chứ không như "sai chìa".
  const keyId = process.env.ASC_KEY_ID || hit.keyId;
  const byKeyId = process.env.ASC_KEY_ID ? accounts.find((a) => a.keyId === keyId) : null;
  const keyPathRaw =
    process.env.ASC_KEY_PATH ||
    (process.env.ASC_KEY_ID
      ? (byKeyId && byKeyId.p8Path) || path.join("config", `AuthKey_${keyId}.p8`)
      : hit.p8Path || path.join("config", `AuthKey_${keyId}.p8`));
  if (process.env.ASC_KEY_ID || process.env.ASC_KEY_PATH) source = "env ASC_KEY_ID/ASC_KEY_PATH";
  if (byKeyId) hit = byKeyId;

  return {
    account: hit.name,
    keyId,
    keyPath: path.isAbsolute(keyPathRaw) ? keyPathRaw : path.join(repoRoot, keyPathRaw),
    keyType: hit.keyType || "individual",
    // Chìa Team cần issuerId để ký token (claim `iss`); chìa cá nhân thì không có.
    issuerId: (hit.keyType === "team" ? (process.env.ASC_ISSUER_ID || hit.issuerId) : undefined) || undefined,
    source,
  };
}

export default { resolveAscKey };
