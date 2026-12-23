// Đọc `pending_confirmations` trong products/<MÃ>/product-info/aso-showcase/showcase-manifest.json (nếu sản phẩm có bộ showcase).
// Script đẩy store dùng để NHẮC các điều còn chờ xác nhận TRƯỚC khi ghi ảnh (Play = lên live ngay khi commit).
// Không có manifest / manifest hỏng → trả [] (không chặn việc đẩy các bộ không phải showcase).
import fs from "node:fs";
import path from "node:path";
import { productInfoDir } from "./product.mjs";

export function pendingConfirmations() {
  try {
    const p = path.join(productInfoDir("aso-showcase"), "showcase-manifest.json");
    if (!fs.existsSync(p)) return [];
    return JSON.parse(fs.readFileSync(p, "utf8")).pending_confirmations || [];
  } catch {
    return [];
  }
}

export function describePending(list) {
  return list.map((p) => `  • [${p.id}] khung ${(p.frames || []).join(",")} — ${p.text || ""}`).join("\n");
}
