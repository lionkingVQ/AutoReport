#!/usr/bin/env node
// Ghi Store Listing LIVE lên Google Play Console qua Android Publisher API
// (androidpublisher.googleapis.com) cho app com.mazii.dictionary.
//
// Auth tái dùng đúng service account + scope của MCP play-console (tools/play-mcp/src/index.ts):
// GoogleAuth keyFile config/svc-handy-platform.json, scope androidpublisher.
//
// CHẾ ĐỘ HIỆN TẠI (bản này của script): CHỈ ghi fullDescription. TARGET_CONTENT KHÔNG chứa
// title/shortDescription — 2 field đó lấy trực tiếp từ listing LIVE hiện tại của từng locale
// (existingByLocale, đọc qua edits.listings.list ngay trong edit session đang ghi) rồi gửi lại
// y nguyên trong cùng PUT (Android Publisher edits.listings.update là PUT full-object, không có
// PATCH từng field — nếu không gửi lại title/shortDescription hiện tại, API có thể coi là rỗng).
// Nhờ vậy title/shortDescription đã duyệt trước đó KHÔNG BAO GIỜ bị đổi bởi script này, kể cả khi
// nội dung hardcode cũ trong git history không khớp với live.
//
// Flow (đúng thứ tự Android Publisher yêu cầu):
//   BƯỚC 1  edits.insert  -> edits.listings.list (+ edits.details.get để biết defaultLanguage)
//           => AUDIT bảng before, map 5 target locale -> mã locale thật đang tồn tại.
//   BƯỚC 2  edits.listings.update (PUT, title/shortDescription giữ nguyên từ live + fullDescription
//           mới) cho từng locale đã map và có fullDescription khác bản mới, CÙNG edit session bước 1
//           -> edits.commit. Locale nào fullDescription đã trùng bản mới thì bỏ qua, không PUT.
//   BƯỚC 3  edits.insert (edit session MỚI) -> edits.listings.get từng locale -> so khớp nguyên văn
//           fullDescription với bản mới, VÀ so khớp title/shortDescription với bản trước khi ghi
//           (phải giữ nguyên, không đổi).
//
// Usage:
//   node scripts/play_push_store_listing.mjs --mode audit
//   node scripts/play_push_store_listing.mjs --mode push [--only japanese,vietnamese] [--json]
//   node scripts/play_push_store_listing.mjs --mode verify [--json]
//   node scripts/play_push_store_listing.mjs --mode commit --edit-id <id>   # recovery nếu push bị ngắt trước commit

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { googleAuthShim } from "./lib/google_sa_token.mjs";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

// google-auth-library đã có sẵn trong tools/play-mcp/node_modules (dùng chung MCP play-console),
// tái dùng qua createRequire — không cần npm install thêm gì (giữ zero-setup).
const GoogleAuth = googleAuthShim;  // ký RS256 bằng node:crypto — xem scripts/lib/google_sa_token.mjs

const PACKAGE_NAME = process.env.PLAY_PACKAGE_NAME || projectField("play_package");
const KEY_FILE_RAW = process.env.GOOGLE_SERVICE_ACCOUNT_KEY || "config/svc-handy-platform.json";
const KEY_FILE = path.isAbsolute(KEY_FILE_RAW) ? KEY_FILE_RAW : path.join(REPO_ROOT, KEY_FILE_RAW);
const ASO_COPY_CONTENT_PATH = path.join(SCRIPT_DIR, "aso_copy_content.json");
const API_BASE = "https://androidpublisher.googleapis.com/androidpublisher/v3";
const SCOPES = ["https://www.googleapis.com/auth/androidpublisher"];

const LIMITS = { title: 30, shortDescription: 80, fullDescription: 4000 };

// Mã locale Play Console CÓ THỂ dùng cho mỗi target — không đoán, chỉ so khớp với danh sách
// locale THẬT trả về từ edits.listings.list(). "english_us" ưu tiên defaultLanguage từ
// edits.details.get() (tín hiệu authoritative), candidates chỉ là fallback.
const LOCALE_CANDIDATES = {
  japanese: ["ja", "ja-JP"],
  vietnamese: ["vi"],
  chinese_tw: ["zh-TW", "zh_TW", "zh-Hant", "zh-Hant-TW"],
  indonesian: ["id", "in"],
  english_us: ["en-US", "en_US"],
};

const TARGET_ORDER = ["japanese", "vietnamese", "chinese_tw", "indonesian", "english_us"];
const TARGET_LABEL = {
  japanese: "Japanese",
  vietnamese: "Vietnamese",
  chinese_tw: "Traditional Chinese (Taiwan)",
  indonesian: "Indonesian",
  english_us: "English (default US)",
};

function readAsoCopyContent() {
  try {
    return JSON.parse(fs.readFileSync(ASO_COPY_CONTENT_PATH, "utf8"));
  } catch (error) {
    throw new Error(`Không đọc được ASO copy content tại ${ASO_COPY_CONTENT_PATH}: ${error.message}`);
  }
}

const ASO_COPY_CONTENT = readAsoCopyContent();

function getAsoCopyText(platform, locale) {
  const value = ASO_COPY_CONTENT?.[platform]?.[locale];
  if (typeof value !== "string" || value.trim() === "") {
    throw new Error(`Thiếu ASO copy content: ${platform}.${locale} trong ${ASO_COPY_CONTENT_PATH}`);
  }
  return value;
}

// TARGET_CONTENT (fullDescription-only) — nội dung mô tả dài mới đã duyệt (giọng văn tự nhiên hơn,
// giữ nguyên fact/SEO). title/shortDescription KHÔNG nằm trong object này, xem ghi chú đầu file.
const PLAY_CONTENT_LOCALE = {
  japanese: "ja-JP",
  vietnamese: "vi",
  chinese_tw: "zh-TW",
  indonesian: "id",
  english_us: "en-US",
};

const TARGET_CONTENT = Object.fromEntries(
  TARGET_ORDER.map((target) => [
    target,
    { fullDescription: getAsoCopyText("play", PLAY_CONTENT_LOCALE[target]) },
  ]),
);

// ---------------------------------------------------------------------------
// Auth + low-level Android Publisher REST helpers
// ---------------------------------------------------------------------------

const auth = new GoogleAuth({ keyFile: KEY_FILE, scopes: SCOPES });
let authClient = null;

async function getToken() {
  if (!authClient) authClient = await auth.getClient();
  const res = await authClient.getAccessToken();
  if (!res.token) throw new Error("Không lấy được access token từ service account.");
  return res.token;
}

class PlayApiError extends Error {
  constructor(method, url, status, bodyText) {
    super(`Play ${method} ${url} -> HTTP ${status}\n${bodyText}`);
    this.name = "PlayApiError";
    this.method = method;
    this.url = url;
    this.status = status;
    this.bodyText = bodyText;
    try {
      this.bodyJson = JSON.parse(bodyText);
    } catch {
      this.bodyJson = null;
    }
  }
}

async function playRequest(endpoint, { method = "GET", body } = {}) {
  const url = `${API_BASE}${endpoint}`;
  let lastErr;
  for (let attempt = 0; attempt < 3; attempt += 1) {
    const token = await getToken();
    const res = await fetch(url, {
      method,
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const text = await res.text();
    if (res.ok) return text ? JSON.parse(text) : {};

    const err = new PlayApiError(method, url, res.status, text);
    if ([429, 500, 502, 503, 504].includes(res.status) && attempt < 2) {
      lastErr = err;
      await new Promise((r) => setTimeout(r, 1000 * (attempt + 1)));
      continue;
    }
    throw err;
  }
  throw lastErr;
}

const pkg = () => encodeURIComponent(PACKAGE_NAME);

async function insertEdit() {
  return playRequest(`/applications/${pkg()}/edits`, { method: "POST", body: {} });
}
async function getDetails(editId) {
  return playRequest(`/applications/${pkg()}/edits/${editId}/details`);
}
async function listListings(editId) {
  const data = await playRequest(`/applications/${pkg()}/edits/${editId}/listings`);
  return Array.isArray(data.listings) ? data.listings : [];
}
async function getListing(editId, locale) {
  return playRequest(`/applications/${pkg()}/edits/${editId}/listings/${encodeURIComponent(locale)}`);
}
async function updateListing(editId, locale, payload) {
  return playRequest(`/applications/${pkg()}/edits/${editId}/listings/${encodeURIComponent(locale)}`, {
    method: "PUT",
    body: { language: locale, ...payload },
  });
}
async function commitEdit(editId) {
  return playRequest(`/applications/${pkg()}/edits/${editId}:commit`, { method: "POST", body: {} });
}
async function deleteEditBestEffort(editId) {
  if (!editId) return;
  try {
    await playRequest(`/applications/${pkg()}/edits/${editId}`, { method: "DELETE" });
  } catch {
    // best-effort cleanup only — bỏ qua lỗi (edit sẽ tự hết hạn)
  }
}

// ---------------------------------------------------------------------------
// Locale mapping — KHÔNG đoán, chỉ so khớp với locale THẬT trả về từ API
// ---------------------------------------------------------------------------

function mapLocales(existingListings, defaultLanguage) {
  const byExactLang = new Map(existingListings.map((l) => [l.language, l]));
  const byLowerLang = new Map(existingListings.map((l) => [l.language.toLowerCase(), l.language]));
  const mapping = {};
  const missing = [];

  for (const target of TARGET_ORDER) {
    let resolved = null;

    // english_us: ưu tiên defaultLanguage (tín hiệu authoritative từ edits.details.get)
    if (target === "english_us" && defaultLanguage && byExactLang.has(defaultLanguage)) {
      resolved = defaultLanguage;
    }

    if (!resolved) {
      const candidates = LOCALE_CANDIDATES[target];
      resolved =
        candidates.find((c) => byExactLang.has(c)) ??
        candidates.map((c) => byLowerLang.get(c.toLowerCase())).find(Boolean) ??
        null;
    }

    if (resolved) mapping[target] = resolved;
    else missing.push({ target, label: TARGET_LABEL[target], candidates_tried: LOCALE_CANDIDATES[target] });
  }

  return { mapping, missing };
}

// ---------------------------------------------------------------------------
// Reporting helpers
// ---------------------------------------------------------------------------

function esc(s) {
  return String(s ?? "").replace(/\|/g, "\\|").replace(/\r?\n/g, " ⏎ ");
}

function auditTable(listings) {
  const header = "| locale (thật) | title | shortDescription | fullDescription (số ký tự) |";
  const sep = "|---|---|---|---|";
  const rows = listings
    .slice()
    .sort((a, b) => a.language.localeCompare(b.language))
    .map((l) => `| ${l.language} | ${esc(l.title)} | ${esc(l.shortDescription)} | ${(l.fullDescription ?? "").length} |`);
  return [header, sep, ...rows].join("\n");
}

function mappingTable(mapping, missing) {
  const header = "| target | label | locale thật map được |";
  const sep = "|---|---|---|";
  const rows = TARGET_ORDER.map((t) => `| ${t} | ${TARGET_LABEL[t]} | ${mapping[t] ?? "**CHƯA TỒN TẠI**"} |`);
  const missingLines = missing.length
    ? "\n\nLocale CHƯA TỒN TẠI trong Play Console (không tự tạo mới):\n" +
      missing.map((m) => `- ${m.label} (${m.target}) — đã thử: ${m.candidates_tried.join(", ")}`).join("\n")
    : "";
  return [header, sep, ...rows].join("\n") + missingLines;
}

function validateLengths(content) {
  const issues = [];
  for (const [field, limit] of Object.entries(LIMITS)) {
    if (content[field] === undefined) continue;
    const len = content[field].length;
    if (len > limit) issues.push(`${field}: ${len} ký tự > giới hạn ${limit}`);
  }
  return issues;
}

function resultTable(rows) {
  const header = "| target | locale thật | field | status | lỗi |";
  const sep = "|---|---|---|---|---|";
  const body = rows.map(
    (r) => `| ${r.target} | ${r.locale ?? ""} | ${r.field} | ${r.status} | ${esc(r.error).slice(0, 300)} |`,
  );
  return [header, sep, ...body].join("\n");
}

function verifyTable(rows) {
  const header = "| target | locale thật | field | khớp nguyên văn? | ghi chú |";
  const sep = "|---|---|---|---|---|";
  const body = rows.map(
    (r) => `| ${r.target} | ${r.locale} | ${r.field} | ${r.match ? "OK" : "MISMATCH"} | ${esc(r.note)} |`,
  );
  return [header, sep, ...body].join("\n");
}

// ---------------------------------------------------------------------------
// CLI
// ---------------------------------------------------------------------------

function parseArgs(argv) {
  const out = { mode: "audit", only: null, json: false, editId: null };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--mode") out.mode = argv[++i];
    else if (a.startsWith("--mode=")) out.mode = a.slice("--mode=".length);
    else if (a === "--only") out.only = argv[++i].split(",").map((s) => s.trim()).filter(Boolean);
    else if (a.startsWith("--only=")) out.only = a.slice("--only=".length).split(",").map((s) => s.trim()).filter(Boolean);
    else if (a === "--edit-id") out.editId = argv[++i];
    else if (a.startsWith("--edit-id=")) out.editId = a.slice("--edit-id=".length);
    else if (a === "--json") out.json = true;
    else if (a === "--help" || a === "-h") out.help = true;
    else throw new Error(`Tham số không hỗ trợ: ${a}`);
  }
  if (out.only) {
    const invalid = out.only.filter((t) => !TARGET_ORDER.includes(t));
    if (invalid.length) throw new Error(`--only chứa target không hợp lệ: ${invalid.join(", ")} (cho phép: ${TARGET_ORDER.join(", ")})`);
  }
  if (!["audit", "push", "verify", "commit", "lengthcheck"].includes(out.mode)) {
    throw new Error(`--mode không hợp lệ: ${out.mode} (cho phép: audit, push, verify, commit, lengthcheck)`);
  }
  return out;
}

function usage() {
  return [
    "Usage: node scripts/play_push_store_listing.mjs --mode <audit|push|verify|commit> [options]",
    "",
    "  --mode audit    Mở edit, list toàn bộ locale hiện có (title/shortDescription/fullDescription),",
    "                   map 5 locale target, KHÔNG ghi gì. Xoá edit sau khi audit xong.",
    "  --mode push     audit + ghi (PUT) fullDescription mới cho 5 locale target, title/shortDescription",
    "                   giữ nguyên từ live hiện tại, trong CÙNG 1 edit + edits.commit + verify lại bằng",
    "                   edit session MỚI. Locale nào fullDescription đã trùng bản mới thì bỏ qua.",
    "  --mode verify   Mở edit MỚI, GET từng locale target, so khớp fullDescription với nội dung mong muốn.",
    "  --mode commit   Recovery: commit 1 edit còn mở (--edit-id bắt buộc) nếu lần push trước bị ngắt",
    "                   trước bước commit.",
    "",
    "  --only <target[,target...]>   Giới hạn target xử lý: japanese,vietnamese,chinese_tw,indonesian,english_us",
    "  --json                          In thêm HANDOFF_JSON ở cuối",
  ].join("\n");
}

// ---------------------------------------------------------------------------
// Modes
// ---------------------------------------------------------------------------

async function runAudit() {
  const edit = await insertEdit();
  console.log(`Edit session (audit): id=${edit.id} expiry=${edit.expiryTimeSeconds}`);

  const [listings, details] = await Promise.all([listListings(edit.id), getDetails(edit.id).catch(() => null)]);
  console.log(`\ndefaultLanguage (edits.details.get) = ${details?.defaultLanguage ?? "(không đọc được)"}`);

  console.log("\nBẢNG AUDIT (before) — TẤT CẢ locale hiện có:");
  console.log(auditTable(listings));

  const { mapping, missing } = mapLocales(listings, details?.defaultLanguage);
  console.log("\nMAP target -> locale thật:");
  console.log(mappingTable(mapping, missing));

  await deleteEditBestEffort(edit.id);
  console.log(`\nEdit ${edit.id} đã được xoá (chỉ audit, không có thay đổi nào cần giữ).`);

  return { edit, listings, details, mapping, missing };
}

async function runPush(only) {
  const targets = only ?? TARGET_ORDER;

  console.log("=== BƯỚC 1 — AUDIT (mở edit, đọc toàn bộ locale hiện có) ===\n");
  const edit = await insertEdit();
  console.log(`Edit session (write): id=${edit.id} expiry=${edit.expiryTimeSeconds}`);

  const [listingsBefore, details] = await Promise.all([listListings(edit.id), getDetails(edit.id).catch(() => null)]);
  console.log(`\ndefaultLanguage (edits.details.get) = ${details?.defaultLanguage ?? "(không đọc được)"}`);
  console.log("\nBẢNG AUDIT (before):");
  console.log(auditTable(listingsBefore));

  const { mapping, missing } = mapLocales(listingsBefore, details?.defaultLanguage);
  console.log("\nMAP target -> locale thật:");
  console.log(mappingTable(mapping, missing));

  const existingByLocale = new Map(listingsBefore.map((l) => [l.language, l]));
  // target -> { title, shortDescription } đọc từ live TRƯỚC khi ghi, dùng để verify KHÔNG bị đổi.
  const beforeSnapshot = new Map();

  console.log("\n=== BƯỚC 2 — GHI (edits.listings.update, chỉ fullDescription) ===\n");
  const rows = [];
  const attemptedTargets = [];
  const skippedUnchangedTargets = [];
  let blockedByPermission = false;
  const blockers = [];

  for (const target of targets) {
    const locale = mapping[target];
    if (!locale) {
      rows.push({ target, locale: null, field: "fullDescription", status: "skipped", error: "locale chưa tồn tại trong Play Console — không tự tạo mới" });
      continue;
    }

    const content = TARGET_CONTENT[target];
    const lengthIssues = validateLengths(content);
    if (lengthIssues.length) {
      console.log(`[${target}/${locale}] CẢNH BÁO vượt giới hạn ký tự: ${lengthIssues.join("; ")}`);
    }

    const existingListing = existingByLocale.get(locale);
    if (!existingListing) {
      rows.push({ target, locale, field: "fullDescription", status: "skipped", error: "Không đọc được listing hiện tại cho locale này qua edits.listings.list — bỏ qua để tránh ghi đè title/shortDescription bằng giá trị rỗng." });
      continue;
    }
    beforeSnapshot.set(target, { title: existingListing.title, shortDescription: existingListing.shortDescription });

    if (existingListing.fullDescription === content.fullDescription) {
      rows.push({ target, locale, field: "fullDescription", status: "unchanged-already-matched", error: "" });
      skippedUnchangedTargets.push(target);
      console.log(`[${target}/${locale}] fullDescription đã trùng bản mới — không cần ghi.`);
      continue;
    }

    const payload = {
      title: existingListing.title,
      shortDescription: existingListing.shortDescription,
      fullDescription: content.fullDescription,
      ...(existingListing.video ? { video: existingListing.video } : {}),
    };

    try {
      await updateListing(edit.id, locale, payload);
      rows.push({ target, locale, field: "fullDescription", status: "updated", error: "" });
      attemptedTargets.push(target);
      console.log(`[${target}/${locale}] fullDescription updated OK (title/shortDescription giữ nguyên giá trị live hiện tại)`);
    } catch (error) {
      const isPlayErr = error instanceof PlayApiError;
      const status = isPlayErr ? error.status : null;
      const errMsg = isPlayErr ? `HTTP ${status}: ${error.bodyText}` : String(error?.stack ?? error);
      rows.push({ target, locale, field: "fullDescription", status: "failed", error: errMsg });
      console.error(`[${target}/${locale}] FAILED: ${errMsg}`);
      if (status === 403) {
        blockers.push(`edits.listings.update ${target}/${locale} bị 403: ${error.bodyText}`);
        blockedByPermission = true;
        break; // 403 permission là lỗi hệ thống, không phải per-locale — dừng ngay
      }
    }
  }

  if (blockedByPermission) {
    const attemptedSet = new Set(rows.map((r) => `${r.target}:${r.field}`));
    for (const target of targets) {
      if (attemptedTargets.includes(target) || skippedUnchangedTargets.includes(target)) continue;
      const locale = mapping[target] ?? null;
      const key = `${target}:fullDescription`;
      if (attemptedSet.has(key)) continue;
      rows.push({ target, locale, field: "fullDescription", status: "not-attempted", error: "Dừng sau khi gặp HTTP 403 ở locale trước đó (permission-level, không phải per-locale)." });
    }
  }

  console.log("\nBẢNG KẾT QUẢ GHI:");
  console.log(resultTable(rows));

  let commitResult = null;
  if (attemptedTargets.length === 0) {
    console.log("\nKHÔNG có locale nào cần ghi (đã trùng bản mới hoặc bị skip) -> KHÔNG commit. Xoá edit nháp.");
    await deleteEditBestEffort(edit.id);
  } else {
    console.log(`\n=== Commit edit ${edit.id} (${attemptedTargets.length}/${targets.length} locale ghi thành công) ===`);
    try {
      commitResult = await commitEdit(edit.id);
      console.log(`Commit OK: editId=${commitResult.id}`);
    } catch (error) {
      const isPlayErr = error instanceof PlayApiError;
      const errMsg = isPlayErr ? `HTTP ${error.status}: ${error.bodyText}` : String(error?.stack ?? error);
      blockers.push(`edits.commit thất bại: ${errMsg}`);
      console.error(`Commit FAILED: ${errMsg}`);
      console.error(`Edit ${edit.id} vẫn đang mở (chưa commit) — chạy lại với "--mode commit --edit-id ${edit.id}" sau khi khắc phục.`);
    }
  }

  let verifyRows = [];
  let verifyEdit = null;
  const targetsToVerify = [...attemptedTargets, ...skippedUnchangedTargets];
  if (targetsToVerify.length > 0 && (commitResult || skippedUnchangedTargets.length > 0)) {
    console.log("\n=== BƯỚC 3 — VERIFY (edit session MỚI) ===\n");
    verifyEdit = await insertEdit();
    console.log(`Edit session (verify): id=${verifyEdit.id}`);
    for (const target of targetsToVerify) {
      const locale = mapping[target];
      const expected = TARGET_CONTENT[target];
      const before = beforeSnapshot.get(target);
      try {
        const actual = await getListing(verifyEdit.id, locale);
        const fdMatch = actual.fullDescription === expected.fullDescription;
        verifyRows.push({
          target,
          locale,
          field: "fullDescription",
          match: fdMatch,
          note: fdMatch ? "" : `expected len=${expected.fullDescription.length}, actual len=${(actual.fullDescription ?? "").length}`,
        });
        if (before) {
          const titleUnchanged = actual.title === before.title;
          const shortUnchanged = actual.shortDescription === before.shortDescription;
          verifyRows.push({
            target,
            locale,
            field: "title (phải giữ nguyên)",
            match: titleUnchanged,
            note: titleUnchanged ? "" : `before=${JSON.stringify(before.title)} actual=${JSON.stringify(actual.title)}`,
          });
          verifyRows.push({
            target,
            locale,
            field: "shortDescription (phải giữ nguyên)",
            match: shortUnchanged,
            note: shortUnchanged ? "" : `before=${JSON.stringify(before.shortDescription)} actual=${JSON.stringify(actual.shortDescription)}`,
          });
        }
      } catch (error) {
        const isPlayErr = error instanceof PlayApiError;
        const errMsg = isPlayErr ? `HTTP ${error.status}: ${error.bodyText}` : String(error?.stack ?? error);
        verifyRows.push({ target, locale, field: "fullDescription", match: false, note: `GET lỗi: ${errMsg}` });
      }
    }
    console.log("\nBẢNG VERIFY:");
    console.log(verifyTable(verifyRows));
    await deleteEditBestEffort(verifyEdit.id);
  }

  return {
    editIdWrite: edit.id,
    editIdVerify: verifyEdit?.id ?? null,
    defaultLanguage: details?.defaultLanguage ?? null,
    listingsBefore,
    mapping,
    missing,
    rows,
    committed: Boolean(commitResult),
    verifyRows,
    blockers,
  };
}

async function runVerify() {
  const edit = await insertEdit();
  console.log(`Edit session (verify-only): id=${edit.id}`);
  const [listings, details] = await Promise.all([listListings(edit.id), getDetails(edit.id).catch(() => null)]);
  const { mapping, missing } = mapLocales(listings, details?.defaultLanguage);
  console.log("\nMAP target -> locale thật:");
  console.log(mappingTable(mapping, missing));

  const verifyRows = [];
  for (const target of TARGET_ORDER) {
    const locale = mapping[target];
    if (!locale) continue;
    const expected = TARGET_CONTENT[target];
    const actual = await getListing(edit.id, locale);
    const match = actual.fullDescription === expected.fullDescription;
    verifyRows.push({
      target,
      locale,
      field: "fullDescription",
      match,
      note: match ? "" : `expected len=${expected.fullDescription.length}, actual len=${(actual.fullDescription ?? "").length}`,
    });
  }
  console.log("\nBẢNG VERIFY:");
  console.log(verifyTable(verifyRows));
  await deleteEditBestEffort(edit.id);
  return { editId: edit.id, mapping, missing, verifyRows };
}

function runLengthCheck() {
  // Kiểm tra offline (không gọi API) độ dài fullDescription so với giới hạn Play Console.
  const header = "| target | fullDescription (len/limit) | vượt giới hạn? |";
  const sep = "|---|---|---|";
  const rows = TARGET_ORDER.map((t) => {
    const c = TARGET_CONTENT[t];
    const issues = validateLengths(c);
    return `| ${t} | ${c.fullDescription.length}/${LIMITS.fullDescription} | ${issues.length ? issues.join("; ") : "OK"} |`;
  });
  console.log([header, sep, ...rows].join("\n"));
  return { checked: TARGET_ORDER };
}

async function runCommit(editId) {
  if (!editId) throw new Error("--mode commit cần --edit-id <id>");
  console.log(`Commit edit đang mở: ${editId}`);
  const result = await commitEdit(editId);
  console.log(`Commit OK: editId=${result.id}`);
  return result;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  if (!fs.existsSync(KEY_FILE)) {
    throw new Error(`Không tìm thấy service account key tại ${KEY_FILE}`);
  }

  let summary;
  if (args.mode === "audit") summary = await runAudit();
  else if (args.mode === "push") summary = await runPush(args.only);
  else if (args.mode === "verify") summary = await runVerify();
  else if (args.mode === "commit") summary = await runCommit(args.editId);
  else if (args.mode === "lengthcheck") summary = runLengthCheck();

  if (args.json) {
    console.log("\nHANDOFF_JSON");
    console.log(
      JSON.stringify(
        {
          task_id: `play-push-store-listing-${PACKAGE_NAME}`,
          mode: args.mode,
          package_name: PACKAGE_NAME,
          ...summary,
        },
        null,
        2,
      ),
    );
  }
}

main().catch((error) => {
  console.error("\nPLAY PUSH STORE LISTING THẤT BẠI");
  if (error instanceof PlayApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body nguyên văn:");
    console.error(error.bodyText);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
