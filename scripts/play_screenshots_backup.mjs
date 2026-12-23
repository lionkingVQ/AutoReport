#!/usr/bin/env node
// Sao lưu ảnh listing Google Play ĐANG LIVE ở độ phân giải gốc (=s0) trước khi đẩy ghi đè. CHỈ ĐỌC (mở edit rồi xoá, không commit).
//
// Vì sao có: Play commit = LIVE ngay và không giữ lịch sử listing — muốn hoàn tác chỉ còn file đã lưu. Quy tắc: backup TRƯỚC
// khi đẩy (.claude/rules/aso-store-push.md §1). iOS có script tương ứng: asc_screenshots_backup.py.
//
//   node scripts/play_screenshots_backup.mjs --product AA
//   node scripts/play_screenshots_backup.mjs --product AA --locales en-US,de-DE --out products/AA/scratchpad/aso-backup/play-truoc-2.2.0
//
// Ra: <out>/<locale>/<loại ảnh>/NN.png + <out>/manifest.json (id, sha256, byte). Mặc định <out> =
// products/<MÃ>/scratchpad/aso-backup/play_<giờ> (scratchpad không vào git — ảnh gốc nặng hàng trăm MB).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { productRoot } from "./lib/product.mjs";
import { googleAuthShim } from "./lib/google_sa_token.mjs";

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const opt = (name) => {
  const i = args.indexOf(name);
  if (i >= 0) return args[i + 1];
  const eq = args.find((a) => a.startsWith(`${name}=`));
  return eq ? eq.slice(name.length + 1) : null;
};
const only = opt("--locales") ? new Set(opt("--locales").split(",")) : null;
const stamp = new Date().toISOString().replace(/[-:T]/g, "").slice(0, 14);
const OUT = opt("--out")
  ? path.resolve(REPO_ROOT, opt("--out"))
  : path.join(productRoot(), "scratchpad", "aso-backup", `play_${stamp}`);
const PKG = process.env.PLAY_PACKAGE_NAME || projectField("play_package");
const KEY_RAW = process.env.GOOGLE_SERVICE_ACCOUNT_KEY || "config/svc-handy-platform.json";
const auth = new googleAuthShim({
  keyFile: path.isAbsolute(KEY_RAW) ? KEY_RAW : path.join(REPO_ROOT, KEY_RAW),
  scopes: ["https://www.googleapis.com/auth/androidpublisher"],
});
const client = await auth.getClient();
const token = async () => (await client.getAccessToken()).token;
const base = `https://androidpublisher.googleapis.com/androidpublisher/v3/applications/${encodeURIComponent(PKG)}`;

async function api(endpoint, method = "GET", body) {
  const res = await fetch(base + endpoint, {
    method,
    headers: { Authorization: `Bearer ${await token()}`, "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`${method} ${endpoint} ${res.status} ${text.slice(0, 300)}`);
  return text ? JSON.parse(text) : {};
}

const edit = await api("/edits", "POST", {});
let failed = 0;
try {
  const listings = (await api(`/edits/${edit.id}/listings`)).listings || [];
  const manifest = { package: PKG, edit: edit.id, at: new Date().toISOString(), listings: [] };
  for (const l of listings) {
    if (only && !only.has(l.language)) continue;
    const entry = { language: l.language, title: l.title, shortDescription: l.shortDescription, fullDescription: l.fullDescription, images: {} };
    for (const type of ["phoneScreenshots", "sevenInchScreenshots", "tenInchScreenshots", "featureGraphic", "icon"]) {
      let imgs = [];
      try { imgs = (await api(`/edits/${edit.id}/listings/${encodeURIComponent(l.language)}/${type}`)).images || []; } catch { imgs = []; }
      entry.images[type] = [];
      let i = 0;
      for (const im of imgs) {
        i += 1;
        const dir = path.join(OUT, l.language, type);
        fs.mkdirSync(dir, { recursive: true });
        const file = path.join(dir, `${String(i).padStart(2, "0")}.png`);
        const res = await fetch(`${im.url}=s0`);
        if (!res.ok) { failed += 1; console.error(`  LỖI tải ${l.language}/${type}/${i}: HTTP ${res.status}`); continue; }
        const buf = Buffer.from(await res.arrayBuffer());
        fs.writeFileSync(file, buf);
        entry.images[type].push({ id: im.id, sha256: im.sha256, file: path.relative(OUT, file).replaceAll("\\", "/"), bytes: buf.length });
      }
    }
    manifest.listings.push(entry);
    console.log(l.language, Object.fromEntries(Object.entries(entry.images).map(([k, v]) => [k, v.length])));
  }
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, "manifest.json"), JSON.stringify(manifest, null, 2));
  const n = manifest.listings.reduce((s, e) => s + Object.values(e.images).reduce((a, v) => a + v.length, 0), 0);
  console.log(`\nĐã sao lưu ${n} ảnh Play (${manifest.listings.length} ngôn ngữ) → ${OUT}${failed ? ` (⚠ ${failed} ảnh không lấy được)` : ""}`);
} finally {
  await api(`/edits/${edit.id}`, "DELETE").catch(() => {});
}
process.exitCode = failed ? 1 : 0;
