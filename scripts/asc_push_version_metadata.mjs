#!/usr/bin/env node
/**
 * Đẩy trường từ khoá, mô tả dài và promotional text của iOS — ĐỌC TỪ BRIEF.
 *
 * Vì sao có script này: hai script `asc_push_aso_metadata*.mjs` gõ cứng câu chữ
 * của một sản phẩm (có cổng chủ sở hữu chặn dùng sang sản phẩm khác), và
 * `asc_push_appinfo_name_subtitle.mjs` chỉ đẩy tên + phụ đề (trên `appInfo`).
 * Ba trường còn lại nằm trên `appStoreVersionLocalization` và trước đây không có
 * đường đẩy nào đọc brief — nên mọi sản phẩm ngoài sản phẩm gõ cứng đều phải vào
 * ASC dán tay, tức mất bản ghi "đã đổi gì" mà `.claude/rules/aso-store-push.md`
 * mục 2 đòi.
 *
 * Hợp đồng đọc brief — GIỐNG asc_push_appinfo_name_subtitle.mjs, đừng đổi:
 *   `### 1.4 Keyword field iOS`      → code span ĐẦU TIÊN trong bảng
 *   `### 1.5 Promotional text iOS`   → dòng bảng có ô đầu là locale; lấy code span thứ hai
 *   `### 1.6 Long Description`       → khối ``` đầu tiên
 * Thiếu mục nào thì bỏ qua trường đó và ghi vào log, KHÔNG ghi rỗng lên store.
 *
 *   node scripts/asc_push_version_metadata.mjs --locales zh-Hant --from-brief "<path>" --dry-run
 *   node scripts/asc_push_version_metadata.mjs --locales zh-Hant --from-brief "<path>" --log <path>
 *   node scripts/asc_push_version_metadata.mjs --version <bản đang bán> --fields promotional-text --locales zh-Hant --from-brief "<path>"
 *     (promotionalText là trường DUY NHẤT sửa được trên bản đang bán — lên kệ ngay, không qua duyệt)
 *   node scripts/asc_push_version_metadata.mjs --locales id --from-brief "<path>" --create-missing --log <path>
 *     (locale chưa có trên version thì TẠO mới; supportUrl/marketingUrl chép từ en-US)
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { signAscToken } from "./lib/asc_jwt.mjs";
import { resolveAscKey } from "./lib/asc_account.mjs";

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const API = "https://api.appstoreconnect.apple.com/v1";

// Trần Apple tính theo CODE POINT, không theo byte: một chữ Hán là 1 code point
// nhưng 3 byte, nên đếm byte sẽ báo tràn oan ở mọi thị trường CJK.
const LIMITS = { keywords: 100, description: 4000, promotionalText: 170 };
const EDITABLE = new Set([
  "PREPARE_FOR_SUBMISSION", "DEVELOPER_REJECTED", "REJECTED",
  "METADATA_REJECTED", "INVALID_BINARY", "WAITING_FOR_REVIEW",
  "DEVELOPER_REMOVED_FROM_SALE",
]);
const FIELD_ALIASES = {
  keywords: "keywords",
  description: "description",
  "promotional-text": "promotionalText",
  promotionaltext: "promotionalText",
};

function parseArgs(argv) {
  const out = { locales: [], fields: ["keywords", "description", "promotionalText"], dryRun: false, createMissing: false };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--locales") out.locales = String(argv[++i]).split(",").map((x) => x.trim()).filter(Boolean);
    else if (a === "--from-brief") out.brief = argv[++i];
    else if (a === "--fields") {
      out.fields = String(argv[++i]).split(",").map((x) => {
        const key = FIELD_ALIASES[x.trim().toLowerCase()];
        if (!key) throw new Error(`Trường không hiểu: ${x.trim()} (chọn trong keywords, description, promotional-text)`);
        return key;
      });
    } else if (a === "--version") out.version = argv[++i];
    else if (a === "--log") out.logPath = argv[++i];
    else if (a === "--dry-run") out.dryRun = true;
    else if (a === "--create-missing") out.createMissing = true;
    else if (a === "--help" || a === "-h") out.help = true;
    else throw new Error(`Tham số không hiểu: ${a}`);
  }
  if (!out.help) {
    if (!out.brief) throw new Error("Thiếu --from-brief");
    if (out.locales.length === 0) throw new Error("Thiếu --locales");
  }
  return out;
}

let token;
function getToken() {
  if (token) return token;
  const key = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
  const keyPath = path.isAbsolute(key.keyPath) ? key.keyPath : path.join(REPO_ROOT, key.keyPath);
  // iat lùi 60 giây: đồng hồ máy chạy nhanh hơn Apple thì token thành "phát hành
  // ở tương lai" và Apple trả 401 — đọc như sai quyền chứ không như lệch giờ.
  token = signAscToken({
    privateKeyPem: fs.readFileSync(keyPath, "utf8"),
    keyId: key.keyId,
    issuerId: key.issuerId,
    issuedAt: Math.floor(Date.now() / 1000) - 60,
  });
  return token;
}

async function api(endpoint, { method = "GET", body } = {}) {
  const res = await fetch(`${API}${endpoint}`, {
    method,
    headers: { Authorization: `Bearer ${getToken()}`, ...(body ? { "Content-Type": "application/json" } : {}) },
    ...(body ? { body: JSON.stringify(body) } : {}),
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`ASC ${method} ${endpoint} → HTTP ${res.status}\n${text.slice(0, 800)}`);
  return text ? JSON.parse(text) : {};
}

const codePoints = (v) => Array.from(String(v ?? "")).length;

function section(markdown, start, next) {
  const at = markdown.search(start);
  if (at < 0) return null;
  const rest = markdown.slice(at);
  const end = rest.search(next);
  return end < 0 ? rest : rest.slice(0, end);
}

function codeSpans(line) {
  return [...line.matchAll(/`([^`]+)`/gu)].map((m) => m[1]);
}

function firstTableCodeSpan(sec) {
  for (const line of sec.split(/\r?\n/u)) {
    if (!line.trimStart().startsWith("|")) continue;
    const spans = codeSpans(line);
    if (spans.length > 0) return spans[0];
  }
  return null;
}

function localeRowValue(sec, locale) {
  for (const line of sec.split(/\r?\n/u)) {
    if (!line.trimStart().startsWith("|")) continue;
    const spans = codeSpans(line);
    if (spans.length >= 2 && spans[0] === locale) return spans[1];
  }
  return null;
}

function firstFencedBlock(sec) {
  const m = sec.match(/```[a-zA-Z0-9_-]*\r?\n([\s\S]*?)\r?\n```/u);
  // Bỏ CR: brief lưu bằng CRLF trên Windows, giữ nguyên là đẩy lên store một ký
  // tự CR sau mỗi dòng — Apple nhận, nhưng số ký tự đếm ra lệch đúng bằng số dòng
  // so với con số ghi trong brief, và người đọc log sẽ đi tìm chỗ chữ bị thêm.
  return m ? m[1].replace(/\r\n/gu, "\n") : null;
}

function readBrief(briefPath, locale, fields) {
  const md = fs.readFileSync(briefPath, "utf8");
  const values = {};
  const missing = [];
  if (fields.includes("keywords")) {
    const sec = section(md, /^### 1\.4 Keyword field iOS.*$/mu, /^### 1\.5 /mu);
    const val = sec ? firstTableCodeSpan(sec) : null;
    if (val) values.keywords = val; else missing.push("keywords (mục 1.4)");
  }
  if (fields.includes("promotionalText")) {
    const sec = section(md, /^### 1\.5 Promotional text iOS.*$/mu, /^### 1\.6 /mu);
    const val = sec ? localeRowValue(sec, locale) : null;
    if (val) values.promotionalText = val; else missing.push(`promotionalText (mục 1.5, dòng ${locale})`);
  }
  if (fields.includes("description")) {
    const sec = section(md, /^### 1\.6 Long Description.*$/mu, /^### 1\.7 /mu);
    const val = sec ? firstFencedBlock(sec) : null;
    if (val) values.description = val; else missing.push("description (mục 1.6)");
  }
  return { values, missing };
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(fs.readFileSync(fileURLToPath(import.meta.url), "utf8").split("*/")[0]);
    return 0;
  }
  const appId = projectField("asc_app_id");
  const briefPath = path.isAbsolute(args.brief) ? args.brief : path.join(REPO_ROOT, args.brief);
  if (!fs.existsSync(briefPath)) throw new Error(`Không thấy brief: ${args.brief}`);

  const list = await api(`/apps/${appId}/appStoreVersions?limit=200&filter[platform]=IOS`);
  const rows = (list.data || []).map((v) => ({
    id: v.id, version: v.attributes.versionString,
    state: v.attributes.appStoreState ?? v.attributes.appVersionState,
  }));
  const target = args.version
    ? rows.find((r) => r.version === args.version)
    : rows.filter((r) => EDITABLE.has(r.state))[0];
  if (!target) {
    throw new Error(
      "Không có version nào đang sửa được. Mở một bản nháp rồi chạy lại:\n" +
      "  node scripts/asc_ensure_editable_version.mjs\n" +
      `Đang có: ${rows.map((r) => `${r.version}:${r.state}`).join(", ")}`,
    );
  }
  // Apple cho sửa riêng promotionalText trên version ĐANG BÁN, không cần bản mới, không qua duyệt.
  // Chỉ mở khi gọi đích danh --version và chỉ đẩy đúng trường đó — mọi trường khác vẫn phải lên
  // version đang sửa được.
  const promoOnlyLive = args.version && target.state === "READY_FOR_SALE"
    && args.fields.length === 1 && args.fields[0] === "promotionalText";
  if (!EDITABLE.has(target.state) && !promoOnlyLive) throw new Error(`Version ${target.version} đang ở ${target.state} — không ghi được`);

  const locs = await api(`/appStoreVersions/${target.id}/appStoreVersionLocalizations?limit=200`);
  const byLocale = new Map((locs.data || []).map((l) => [l.attributes.locale, l]));

  const summary = {
    app_id: appId, version: target.version, version_state: target.state,
    brief: path.relative(REPO_ROOT, briefPath).split(path.sep).join("/"),
    dry_run: args.dryRun, requested_by: process.env.ASO_REQUESTED_BY || null,
    ran_at: new Date().toISOString(), locales: {},
  };

  const printed = [];
  for (const locale of args.locales) {
    const loc = byLocale.get(locale);
    if (!loc && args.createMissing) {
      // Ngôn ngữ MỚI cho app: tạo localization trên version đang sửa, lấy thẳng chữ từ brief.
      // supportUrl là trường bắt buộc của Apple — chép từ en-US (hoặc localization đầu tiên),
      // cùng marketingUrl nếu có.
      const { values, missing } = readBrief(briefPath, locale, args.fields);
      if (!values.description) throw new Error(`Brief thiếu mô tả (mục 1.6) cho ${locale} — không tạo localization rỗng`);
      const tooLong = Object.entries(values).filter(([f, v]) => codePoints(v) > LIMITS[f]).map(([f, v]) => `${f}: ${codePoints(v)}/${LIMITS[f]}`);
      if (tooLong.length > 0) throw new Error(`Vượt trần Apple, KHÔNG tạo: ${tooLong.join(" · ")}`);
      const template = byLocale.get("en-US") ?? (locs.data || [])[0];
      const urls = Object.fromEntries(["supportUrl", "marketingUrl"]
        .map((f) => [f, template?.attributes?.[f]]).filter(([, v]) => v));
      summary.locales[locale] = { created: true, missing_in_brief: missing, fields: Object.keys(values), copied_urls: urls };
      if (!args.dryRun) {
        const created = await api("/appStoreVersionLocalizations", {
          method: "POST",
          body: {
            data: {
              type: "appStoreVersionLocalizations",
              attributes: { locale, ...values, ...urls },
              relationships: { appStoreVersion: { data: { type: "appStoreVersions", id: target.id } } },
            },
          },
        });
        const back = await api(`/appStoreVersionLocalizations/${created.data.id}`);
        summary.locales[locale].localization_id = created.data.id;
        summary.locales[locale].read_back_matched = Object.entries(values)
          .every(([f, v]) => (back.data.attributes[f] ?? "") === v);
      }
      for (const [f, v] of Object.entries(values)) printed.push(`| ${locale} | ${f} | tạo mới → ${codePoints(v)}/${LIMITS[f]} |`);
      continue;
    }
    if (!loc) {
      summary.locales[locale] = { error: `locale ${locale} chưa tồn tại trên version ${target.version} (thêm --create-missing để tạo)` };
      continue;
    }
    const { values, missing } = readBrief(briefPath, locale, args.fields);
    const changes = {};
    const tooLong = [];
    for (const [field, value] of Object.entries(values)) {
      const n = codePoints(value);
      if (n > LIMITS[field]) { tooLong.push(`${field}: ${n}/${LIMITS[field]}`); continue; }
      const before = loc.attributes[field] ?? "";
      if (before === value) continue;
      changes[field] = { before, after: value, count: `${n}/${LIMITS[field]}` };
    }
    if (tooLong.length > 0) throw new Error(`Vượt trần Apple, KHÔNG đẩy: ${tooLong.join(" · ")}`);
    // Tạo appInfoLocalization cho ngôn ngữ mới thì Apple tự sinh localization của version
    // nhưng để trống supportUrl (trường bắt buộc khi gửi duyệt) — --create-missing điền nốt từ en-US.
    if (args.createMissing) {
      const template = byLocale.get("en-US") ?? (locs.data || [])[0];
      for (const f of ["supportUrl", "marketingUrl"]) {
        const want = template?.attributes?.[f];
        if (want && !loc.attributes[f]) changes[f] = { before: "", after: want, count: "url" };
      }
    }
    summary.locales[locale] = { localization_id: loc.id, missing_in_brief: missing, changes };

    if (Object.keys(changes).length > 0 && !args.dryRun) {
      await api(`/appStoreVersionLocalizations/${loc.id}`, {
        method: "PATCH",
        body: {
          data: {
            type: "appStoreVersionLocalizations", id: loc.id,
            attributes: Object.fromEntries(Object.entries(changes).map(([f, c]) => [f, c.after])),
          },
        },
      });
      const back = await api(`/appStoreVersionLocalizations/${loc.id}`);
      summary.locales[locale].read_back_matched = Object.entries(changes)
        .every(([f, c]) => (back.data.attributes[f] ?? "") === c.after);
    }
    for (const [f, c] of Object.entries(changes)) {
      printed.push(`| ${locale} | ${f} | ${codePoints(c.before)} → ${c.count} |`);
    }
  }

  console.log("| locale | trường | ký tự trước → sau |");
  console.log("|---|---|---|");
  if (printed.length === 0) console.log("| (không có gì đổi) | | |");
  for (const r of printed) console.log(r);
  console.log(`version=${target.version} (${target.state})`);
  console.log(args.dryRun ? "status=dry-run" : "status=completed");

  if (args.logPath && !args.dryRun) {
    const dest = path.isAbsolute(args.logPath) ? args.logPath : path.join(REPO_ROOT, args.logPath);
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.writeFileSync(dest, JSON.stringify(summary, null, 1), "utf8");
    console.log(`log=${path.relative(REPO_ROOT, dest).split(path.sep).join("/")}`);
  }
  return 0;
}

main().then((c) => process.exit(c)).catch((e) => {
  console.error(String(e.message || e));
  process.exit(1);
});
