#!/usr/bin/env node
// Push App Store Connect version screenshots for editable main-listing localizations.
//
// Usage:
//   node scripts/asc_push_version_screenshots.mjs --version 6.8.42 --locales th,ko
//   node scripts/asc_push_version_screenshots.mjs --shots-root Finalized/aso/apple --probe-locales my,my-MM,ne,ne-NP
//   node scripts/asc_push_version_screenshots.mjs --log Finalized/aso/_logs/ios-mainlisting_YYYYMMDD-HHMMSS.json
// Defaults: --version auto-detects latest editable; --locales infers from --shots-root; --probe-locales is empty.

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { finalizedDir, reportsDir } from './lib/product.mjs'
import { pendingConfirmations, describePending } from './lib/showcase_pending.mjs'
import { signAscToken } from './lib/asc_jwt.mjs'
import { resolveAscKey } from './lib/asc_account.mjs'

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

const API_BASE = "https://api.appstoreconnect.apple.com/v1";
const APP_ID = process.env.ASC_APP_ID || projectField("asc_app_id");
const ASC_KEY = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
const KEY_ID = ASC_KEY.keyId;
const KEY_PATH = ASC_KEY.keyPath;
const TARGET_PLATFORM = "IOS";
const DEFAULT_SHOTS_ROOT = finalizedDir("aso", "apple");
const DEFAULT_LOG_DIR = finalizedDir("aso", "_logs");
let LOG_PATH = null;
let TARGET_VERSION = null;
let TARGET_LOCALES = {};
let LOCALE_PROBE_CODES = [];
const ASC_LOCALE_FROM_DIR = new Map([["ko-KR", "ko"], ["my-MM", "my"], ["ne-NP", "ne"]]);
const DIR_CANDIDATES_BY_LOCALE = new Map([["ko", ["ko", "ko-KR"]], ["my", ["my", "my-MM"]], ["ne", ["ne", "ne-NP"]]]);
const EDITABLE_STATES = new Set([
  "PREPARE_FOR_SUBMISSION",
  "DEVELOPER_REJECTED",
  "REJECTED",
  "INVALID_BINARY",
]);
const DISPLAY_TYPE_FALLBACK = "APP_IPHONE_67";
const DISPLAY_TYPE_PREFERENCE = ["APP_IPHONE_67", "APP_IPHONE_69", "APP_IPHONE_65"];
// Mỗi ô ảnh trong App Store Connect đòi đúng một cỡ. Trước đây script khoá cứng
// ô 6.9"; đẩy bộ 6.5" phải sửa code. Bảng này để `--display-type` chọn ô, cỡ đi theo.
const DISPLAY_TYPE_SIZES = {
  APP_IPHONE_67: [1290, 2796],
  APP_IPHONE_65: [1284, 2778],
  APP_IPAD_PRO_3GEN_129: [2064, 2752],
};
let EXPECTED_WIDTH = 1290;
let EXPECTED_HEIGHT = 2796;
// Apple nhận 3–10 ảnh mỗi locale cho một cỡ máy. Trần 8 gõ cứng trước đây là số
// khung của bộ ảnh sản phẩm ĐẦU TIÊN dùng script này, không phải giới hạn của
// Apple — nên nó chặn mọi bộ 6 khung với thông báo đọc như lỗi dữ liệu.
const MIN_SCREENSHOT_COUNT = 3;
const MAX_SCREENSHOT_COUNT = 10;
const MAX_POLL_MS = 10 * 60 * 1000;
// Poll 3s (trước 10s): thời gian Apple xử lý ảnh thường 1–10s nên poll 10s cộng thêm ~5s chờ vô ích mỗi ngôn ngữ.
const POLL_INTERVAL_MS = 3 * 1000;
// Lỗi tạm của Apple (500/502/503/504/429) gặp thật khi đẩy hàng loạt (23/10/2026: 500 ở ngôn ngữ thứ 4 làm cả lượt dừng, phải chạy lại).
const TRANSIENT_STATUS = new Set([429, 500, 502, 503, 504]);
const IDEMPOTENT_METHODS = new Set(["GET", "PATCH", "DELETE", "PUT", "HEAD"]);
const TRANSIENT_RETRIES = 4;          // mỗi request idempotent
const LOCALE_RETRIES = 3;             // thử lại cả ngôn ngữ (xoá sạch + tải lại) khi POST đặt chỗ ảnh gặp lỗi tạm
let LOCALE_CONCURRENCY = 3;           // số ngôn ngữ đẩy cùng lúc (--concurrency N)
let UPLOAD_CONCURRENCY = 4;           // số ảnh tải cùng lúc trong một ngôn ngữ
let FORCE = false;                    // --force: không bỏ qua ngôn ngữ đã khớp checksum
let ONLY_FILES = null;                // --only-files a.png,b.png: chỉ thay ĐÚNG các ảnh này trong bộ, giữ nguyên ảnh còn lại (25/10/2026: sửa 1 khung không phải đẩy lại cả 8)

let cachedToken;

class AscApiError extends Error {
  constructor(method, url, status, bodyText) {
    super(`ASC ${method} ${url} -> HTTP ${status}\n${bodyText}`);
    this.name = "AscApiError";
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

function nowIso() {
  return new Date().toISOString();
}

function repoRelative(value) {
  return path.relative(REPO_ROOT, value).replaceAll(path.sep, "/");
}

function resolveRepoPath(value) {
  if (!value) return null;
  return path.isAbsolute(value) ? path.normalize(value) : path.join(REPO_ROOT, value);
}

function timestampForPath(iso = nowIso()) {
  return iso.replace(/[-:]/g, "").replace(/\.\d{3}Z$/u, "Z");
}

function defaultLogPath(startedAt) {
  return path.join(DEFAULT_LOG_DIR, `ios-mainlisting-screenshots_${timestampForPath(startedAt)}.json`);
}

function splitCsv(value) {
  if (value === undefined || value === null || value === "") return [];
  return String(value).split(",").map((item) => item.trim()).filter(Boolean);
}

function normalizeAscLocale(value) {
  return ASC_LOCALE_FROM_DIR.get(value) ?? value;
}

function dirCandidatesForLocale(inputLocale) {
  const locale = normalizeAscLocale(inputLocale);
  return [...new Set([inputLocale, locale, ...(DIR_CANDIDATES_BY_LOCALE.get(locale) ?? [])])];
}

function parseArgs(argv) {
  const args = { version: null, locales: null, shotsRoot: DEFAULT_SHOTS_ROOT, probeLocales: [], logPath: null, help: false };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--version") args.version = argv[++i];
    else if (arg.startsWith("--version=")) args.version = arg.slice("--version=".length);
    else if (arg === "--locales") args.locales = splitCsv(argv[++i]);
    else if (arg.startsWith("--locales=")) args.locales = splitCsv(arg.slice("--locales=".length));
    else if (arg === "--shots-root") args.shotsRoot = resolveRepoPath(argv[++i]);
    else if (arg.startsWith("--shots-root=")) args.shotsRoot = resolveRepoPath(arg.slice("--shots-root=".length));
    else if (arg === "--probe-locales") args.probeLocales = splitCsv(argv[++i]);
    else if (arg === "--prune-stale-iphone-sets") args.pruneStaleIphoneSets = true;
    else if (arg === "--display-type") args.displayType = String(argv[++i]).trim().toUpperCase();
    else if (arg.startsWith("--probe-locales=")) args.probeLocales = splitCsv(arg.slice("--probe-locales=".length));
    else if (arg === "--log") args.logPath = resolveRepoPath(argv[++i]);
    else if (arg.startsWith("--log=")) args.logPath = resolveRepoPath(arg.slice("--log=".length));
    else if (arg === "--help" || arg === "-h") args.help = true;
    else if (arg === "--dry-run") { /* đã đọc qua process.argv (DRY_RUN) — chỉ cần parser không từ chối */ }
    else if (arg === "--force") FORCE = true;
    else if (arg === "--only-files") ONLY_FILES = splitCsv(argv[++i]);
    else if (arg.startsWith("--only-files=")) ONLY_FILES = splitCsv(arg.slice("--only-files=".length));
    else if (arg === "--concurrency") { LOCALE_CONCURRENCY = Math.max(1, Math.min(6, Number(argv[++i]) || 3)); }
    else if (arg.startsWith("--concurrency=")) { LOCALE_CONCURRENCY = Math.max(1, Math.min(6, Number(arg.slice("--concurrency=".length)) || 3)); }
    else throw new Error(`Unsupported argument: ${arg}`);
  }
  if (!args.shotsRoot) args.shotsRoot = DEFAULT_SHOTS_ROOT;
  if (!Array.isArray(args.locales) || args.locales.length === 0) args.locales = null;
  if (args.displayType) {
    const size = DISPLAY_TYPE_SIZES[args.displayType];
    if (!size) {
      throw new Error(
        `--display-type ${args.displayType} chưa có trong bảng cỡ. Đang có: ${Object.keys(DISPLAY_TYPE_SIZES).join(", ")}`,
      );
    }
    [EXPECTED_WIDTH, EXPECTED_HEIGHT] = size;
  }
  return args;
}

function usage() {
  return [
    "Usage:",
    "  node scripts/asc_push_version_screenshots.mjs [--version 6.8.42] [--locales th,ko] [--shots-root Finalized/aso/apple] [--log <path>]",
    "  node scripts/asc_push_version_screenshots.mjs --probe-locales my,my-MM,ne,ne-NP",
    "  --prune-stale-iphone-sets: xoá bộ ảnh iPhone CỠ KHÁC còn sót của version trước (bộ iPad giữ nguyên)",
    "  --concurrency <N>: số ngôn ngữ đẩy cùng lúc (mặc định 3, tối đa 6). Ngôn ngữ nào đã khớp checksum thì BỎ QUA (chạy lại sau lỗi chỉ làm phần còn thiếu); --force để ép tải lại",
    "  --only-files <a.png,b.png>: chỉ thay ĐÚNG các ảnh trùng tên file (giữ nguyên ảnh khác, id, thứ tự); thư mục ảnh chỉ cần chứa các file đó",
    "  --dry-run: chỉ đọc (GET) rồi in kế hoạch từng ngôn ngữ (bỏ qua / thay N→M / tạo mới), không ghi gì",
    `  --display-type <TYPE>: chọn thẳng ô ảnh thay vì suy từ listing (${Object.keys(DISPLAY_TYPE_SIZES).join(", ")}); cỡ ảnh đòi hỏi đi theo ô`,
    "",
    "Defaults: --version auto-detects latest editable; --locales infers from --shots-root; --probe-locales is empty.",
    "Known source folder aliases normalized for ASC writes: ko-KR->ko, my-MM->my, ne-NP->ne.",
  ].join("\n");
}

function inferLocaleSpecs(shotsRoot) {
  if (!fs.existsSync(shotsRoot) || !fs.statSync(shotsRoot).isDirectory()) throw new Error(`shots root does not exist: ${repoRelative(shotsRoot)}`);
  const specs = fs.readdirSync(shotsRoot, { withFileTypes: true })
    .filter((entry) => entry.isDirectory())
    .map((entry) => ({ locale: normalizeAscLocale(entry.name), requestedLocale: entry.name, dirPath: path.join(shotsRoot, entry.name) }))
    .sort((a, b) => a.locale.localeCompare(b.locale, "en"));
  const seen = new Set();
  for (const spec of specs) {
    if (seen.has(spec.locale)) throw new Error(`Multiple screenshot directories map to ASC locale ${spec.locale}`);
    seen.add(spec.locale);
  }
  if (!specs.length) throw new Error(`No locale directories found in ${repoRelative(shotsRoot)}`);
  return specs;
}

function resolveLocaleSpecs(shotsRoot, requestedLocales) {
  if (!requestedLocales) return inferLocaleSpecs(shotsRoot);
  return requestedLocales.map((requestedLocale) => {
    const locale = normalizeAscLocale(requestedLocale);
    const sourceDir = dirCandidatesForLocale(requestedLocale).find((candidate) => {
      const candidatePath = path.join(shotsRoot, candidate);
      return fs.existsSync(candidatePath) && fs.statSync(candidatePath).isDirectory();
    }) ?? requestedLocale;
    return { locale, requestedLocale, dirPath: path.join(shotsRoot, sourceDir) };
  });
}

function configureRun(args, startedAt) {
  LOG_PATH = args.logPath ?? defaultLogPath(startedAt);
  TARGET_VERSION = args.version || null;
  TARGET_LOCALES = Object.fromEntries(resolveLocaleSpecs(args.shotsRoot, args.locales).map((spec) => [spec.locale, spec.dirPath]));
  LOCALE_PROBE_CODES = args.probeLocales;
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function getToken({ forceRefresh = false } = {}) {
  if (cachedToken && !forceRefresh) return cachedToken;

  const privateKey = fs.readFileSync(KEY_PATH, "utf8");
  const issuedAt = Math.floor(Date.now() / 1000) - 60;
  cachedToken = signAscToken({ privateKeyPem: privateKey, keyId: KEY_ID, issuerId: ASC_KEY.issuerId, issuedAt });
  return cachedToken;
}

function ascUrl(endpoint) {
  if (endpoint.startsWith("https://")) return endpoint;
  if (endpoint.startsWith("/v1/")) return `https://api.appstoreconnect.apple.com${endpoint}`;
  return `${API_BASE}${endpoint}`;
}

function parseJsonMaybe(text) {
  if (!text) return {};
  try {
    return JSON.parse(text);
  } catch {
    return null;
  }
}

// --- Chế độ thử (dry-run) -----------------------------------------------------
// Script này ghi THẲNG lên store. Trước đây không có cách nào chạy thử, nên mọi
// lần kiểm tra đều là một lần sửa thật. Cờ dưới đây chặn tại lớp gọi API: mọi
// method khác GET chỉ được IN RA, không gửi đi.
const DRY_RUN = process.argv.includes("--dry-run");
function dryRunBlock(method, endpoint, body) {
  if (!DRY_RUN || String(method || "GET").toUpperCase() === "GET") return false;
  const preview = body ? JSON.stringify(body).slice(0, 400) : "(không có body)";
  console.log(`[DRY-RUN] BỎ QUA ${method} ${endpoint} — body: ${preview}`);
  return true;
}

function backoffMs(attempt) {
  return [2000, 5000, 10000, 20000][Math.min(attempt, 3)];
}

async function ascRawRequest(endpoint, { method = "GET", body, retryAuth = true } = {}) {
  if (dryRunBlock(method, endpoint, body)) return { data: null, dryRun: true };
  const url = ascUrl(endpoint);
  const canRetry = IDEMPOTENT_METHODS.has(String(method).toUpperCase());
  let authRetried = false;

  for (let attempt = 0; ; attempt += 1) {
    let response;
    let text;
    const bearer = getToken({ forceRefresh: authRetried });   // ngoài try: lỗi ký token là lỗi CỤC BỘ, không retry như lỗi mạng
    try {
      response = await fetch(url, {
        method,
        headers: {
          Authorization: `Bearer ${bearer}`,
          Accept: "application/json",
          ...(body === undefined ? {} : { "Content-Type": "application/json" }),
        },
        body: body === undefined ? undefined : JSON.stringify(body),
      });
      text = await response.text();
    } catch (error) {
      if (canRetry && attempt < TRANSIENT_RETRIES) {
        await sleep(backoffMs(attempt));
        continue;
      }
      throw error;
    }
    const out = {
      method,
      url,
      status: response.status,
      ok: response.ok,
      bodyText: text,
      bodyJson: parseJsonMaybe(text),
    };

    if (response.ok) return out;
    if (response.status === 401 && retryAuth && !authRetried) {
      authRetried = true;
      continue;
    }
    // 429 = Apple từ chối vì quá tốc độ TRƯỚC khi xử lý → thử lại cả POST cũng không tạo trùng; 5xx chỉ retry method idempotent.
    const retryable = canRetry ? TRANSIENT_STATUS.has(response.status) : response.status === 429;
    if (retryable && attempt < TRANSIENT_RETRIES) {
      await sleep(backoffMs(attempt));
      continue;
    }
    return out;
  }
}

async function ascRequest(endpoint, { method = "GET", body } = {}) {
  if (dryRunBlock(method, endpoint, body)) return { data: null, dryRun: true };

  const result = await ascRawRequest(endpoint, { method, body });
  if (result.ok) return result.bodyJson ?? {};
  throw new AscApiError(method, result.url, result.status, result.bodyText);
}

async function uploadOperation(op, fileBytes, label) {
  const method = op.method ?? "PUT";
  const url = op.url;
  const offset = Number(op.offset ?? 0);
  const length = Number(op.length);
  const chunk = fileBytes.subarray(offset, offset + length);
  const headers = Object.fromEntries(
    (op.requestHeaders ?? []).map((header) => [header.name, header.value]),
  );
  delete headers.Authorization;

  for (let attempt = 0; attempt < 3; attempt += 1) {
    const response = await fetch(url, { method, headers, body: chunk });
    const text = await response.text();
    if (response.ok) return;
    if ((response.status === 429 || response.status >= 500) && attempt < 2) {
      await sleep(1500 * (attempt + 1));
      continue;
    }
    throw new AscApiError(method, url, response.status, `${label}\n${text}`);
  }
}

function resources(payload) {
  return Array.isArray(payload?.data) ? payload.data : [];
}

function buildQuery(params) {
  const search = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== null && value !== "") {
      search.set(key, String(value));
    }
  }
  const qs = search.toString();
  return qs ? `?${qs}` : "";
}

async function paginate(endpoint, maxItems = 1000) {
  const out = [];
  let next = endpoint;
  while (next && out.length < maxItems) {
    const payload = await ascRequest(next);
    out.push(...resources(payload));
    next = payload?.links?.next ?? null;
  }
  return out.slice(0, maxItems);
}

function attr(item, ...names) {
  const attrs = item?.attributes ?? {};
  for (const name of names) {
    const value = attrs[name];
    if (value !== undefined && value !== null && value !== "") return value;
  }
  return null;
}

function versionString(item) {
  return attr(item, "versionString", "version");
}

function versionState(item) {
  return attr(item, "appStoreState", "appVersionState", "state");
}

function imageDimensionsFromScreenshot(item) {
  const attrs = item?.attributes ?? {};
  const image = attrs.imageAsset ?? {};
  const width = Number(image.width ?? attrs.width ?? 0);
  const height = Number(image.height ?? attrs.height ?? 0);
  return { width, height };
}

function readPngDimensions(filePath) {
  const fd = fs.openSync(filePath, "r");
  try {
    const header = Buffer.alloc(24);
    fs.readSync(fd, header, 0, 24, 0);
    const signature = header.subarray(0, 8).toString("hex");
    if (signature !== "89504e470d0a1a0a") {
      throw new Error(`not a PNG file: ${repoRelative(filePath)}`);
    }
    return {
      width: header.readUInt32BE(16),
      height: header.readUInt32BE(20),
    };
  } finally {
    fs.closeSync(fd);
  }
}

function pngFiles(dirPath) {
  if (!fs.existsSync(dirPath) || !fs.statSync(dirPath).isDirectory()) {
    throw new Error(`Screenshot directory does not exist: ${repoRelative(dirPath)}`);
  }
  const all = fs.readdirSync(dirPath)
    .filter((name) => name.toLowerCase().endsWith(".png"))
    .sort((a, b) => a.localeCompare(b, "en"));
  if (ONLY_FILES) {
    const missing = ONLY_FILES.filter((name) => !all.includes(name));
    if (missing.length) throw new Error(`--only-files: không thấy ${missing.join(", ")} trong ${repoRelative(dirPath)}`);
  }
  const files = (ONLY_FILES ? all.filter((name) => ONLY_FILES.includes(name)) : all).map((name) => path.join(dirPath, name));
  if (!ONLY_FILES && (files.length < MIN_SCREENSHOT_COUNT || files.length > MAX_SCREENSHOT_COUNT)) {
    throw new Error(
      `Expected ${MIN_SCREENSHOT_COUNT}-${MAX_SCREENSHOT_COUNT} PNG files in ${repoRelative(dirPath)}, found ${files.length}`,
    );
  }
  for (const filePath of files) {
    const dims = readPngDimensions(filePath);
    if (dims.width !== EXPECTED_WIDTH || dims.height !== EXPECTED_HEIGHT) {
      throw new Error(
        `${repoRelative(filePath)} has ${dims.width}x${dims.height}; expected ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}`,
      );
    }
  }
  return files;
}

async function getAllAppStoreVersions() {
  const attempts = [];
  if (TARGET_VERSION) {
    attempts.push(
      `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": TARGET_PLATFORM, "filter[versionString]": TARGET_VERSION })}`,
      `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[versionString]": TARGET_VERSION })}`,
    );
  }
  attempts.push(
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": TARGET_PLATFORM })}`,
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200 })}`,
  );

  const errors = [];
  for (const endpoint of attempts) {
    try {
      const items = await paginate(endpoint);
      if (items.length > 0 || endpoint === attempts.at(-1)) return { items, endpoint, errors };
    } catch (error) {
      errors.push({
        endpoint,
        error: error instanceof AscApiError ? { status: error.status, bodyText: error.bodyText } : String(error?.stack ?? error),
      });
    }
  }
  throw new Error(`Cannot read appStoreVersions: ${JSON.stringify(errors, null, 2)}`);
}

function parseVersionParts(value) {
  return String(value ?? "").split(/[^0-9]+/u).filter(Boolean).map((part) => Number(part));
}

function compareVersionRowsDesc(a, b) {
  const aParts = parseVersionParts(a.versionString);
  const bParts = parseVersionParts(b.versionString);
  const max = Math.max(aParts.length, bParts.length);
  for (let i = 0; i < max; i += 1) {
    const av = aParts[i] ?? 0;
    const bv = bParts[i] ?? 0;
    if (av !== bv) return bv - av;
  }
  return String(b.id).localeCompare(String(a.id), "en");
}

function selectEditableVersion(items) {
  const annotated = items.map((item) => ({
    id: item.id,
    versionString: versionString(item),
    state: versionState(item),
    platform: attr(item, "platform"),
    rawAttributes: item.attributes ?? {},
  }));
  if (TARGET_VERSION) {
    const targetEditable = annotated.find((item) => item.versionString === TARGET_VERSION && EDITABLE_STATES.has(item.state));
    return { selected: targetEditable ?? null, all: annotated, selectedBy: targetEditable ? "requested-version-editable" : "requested-version-not-editable" };
  }
  const editable = annotated.filter((item) => EDITABLE_STATES.has(item.state)).sort(compareVersionRowsDesc);
  return { selected: editable[0] ?? null, all: annotated, selectedBy: editable[0] ? "latest-editable" : "no-editable-version" };
}

async function listVersionLocalizations(versionId) {
  return paginate(
    `/appStoreVersions/${versionId}/appStoreVersionLocalizations${buildQuery({ limit: 200 })}`,
  );
}

function localizationMap(items) {
  return new Map(items.map((item) => [attr(item, "locale"), item]).filter(([locale]) => locale));
}

async function createVersionLocalization(versionId, locale) {
  const body = {
    data: {
      type: "appStoreVersionLocalizations",
      attributes: { locale },
      relationships: {
        appStoreVersion: { data: { type: "appStoreVersions", id: versionId } },
      },
    },
  };
  return ascRequest("/appStoreVersionLocalizations", { method: "POST", body });
}

async function ensureVersionLocalization(versionId, locale, locsByLocale) {
  const existing = locsByLocale.get(locale);
  if (existing?.id) {
    return {
      id: existing.id,
      locale,
      created: false,
      rawCreatedResponse: null,
      attributes: existing.attributes ?? {},
    };
  }

  let created;
  try {
    created = await createVersionLocalization(versionId, locale);
  } catch (error) {
    // Lượt thử lại sau khi POST tạo đã thành công phía Apple nhưng phản hồi lỗi tạm: map cục bộ đã cũ → 409. Đọc lại rồi dùng bản đã có.
    if (error instanceof AscApiError && error.status === 409) {
      const fresh = localizationMap(await listVersionLocalizations(versionId)).get(locale);
      if (fresh?.id) {
        locsByLocale.set(locale, fresh);
        return { id: fresh.id, locale, created: false, rawCreatedResponse: null, attributes: fresh.attributes ?? {} };
      }
    }
    throw error;
  }
  const item = created?.data;
  if (!item?.id) {
    throw new Error(`Create localization ${locale} did not return data.id`);
  }
  locsByLocale.set(locale, item);
  return {
    id: item.id,
    locale,
    created: true,
    rawCreatedResponse: created,
    attributes: item.attributes ?? {},
  };
}

async function listScreenshotSets(localizationId) {
  return paginate(
    `/appStoreVersionLocalizations/${localizationId}/appScreenshotSets${buildQuery({ limit: 200 })}`,
  );
}

async function listScreenshots(setId) {
  return paginate(`/appScreenshotSets/${setId}/appScreenshots${buildQuery({ limit: 200 })}`);
}

async function createScreenshotSet(localizationId, displayType) {
  const body = {
    data: {
      type: "appScreenshotSets",
      attributes: { screenshotDisplayType: displayType },
      relationships: {
        appStoreVersionLocalization: {
          data: { type: "appStoreVersionLocalizations", id: localizationId },
        },
      },
    },
  };
  return (await ascRequest("/appScreenshotSets", { method: "POST", body })).data;
}

async function getOrCreateScreenshotSet(localizationId, displayType) {
  const sets = await listScreenshotSets(localizationId);
  const match = sets.find(
    (item) => attr(item, "screenshotDisplayType", "displayType") === displayType,
  );
  if (match?.id) return { set: match, created: false, allSets: sets };
  const created = await createScreenshotSet(localizationId, displayType);
  return { set: created, created: true, allSets: sets };
}

async function deleteScreenshot(screenshotId) {
  return ascRawRequest(`/appScreenshots/${screenshotId}`, { method: "DELETE" });
}

async function reserveScreenshot(setId, filePath) {
  const stat = fs.statSync(filePath);
  const body = {
    data: {
      type: "appScreenshots",
      attributes: { fileName: path.basename(filePath), fileSize: stat.size },
      relationships: {
        appScreenshotSet: { data: { type: "appScreenshotSets", id: setId } },
      },
    },
  };
  return (await ascRequest("/appScreenshots", { method: "POST", body })).data;
}

async function commitScreenshot(screenshotId, checksum) {
  const body = {
    data: {
      type: "appScreenshots",
      id: screenshotId,
      attributes: { uploaded: true, sourceFileChecksum: checksum },
    },
  };
  return ascRequest(`/appScreenshots/${screenshotId}`, { method: "PATCH", body });
}

async function uploadScreenshot(setId, filePath) {
  const fileBytes = fs.readFileSync(filePath);
  const checksum = crypto.createHash("md5").update(fileBytes).digest("hex");
  const reserved = await reserveScreenshot(setId, filePath);
  const screenshotId = reserved?.id;
  if (!screenshotId) {
    throw new Error(`Reserve screenshot ${repoRelative(filePath)} did not return data.id`);
  }
  const uploadOperations = reserved?.attributes?.uploadOperations ?? [];
  if (!uploadOperations.length) {
    throw new Error(`Reserve screenshot ${repoRelative(filePath)} returned no uploadOperations`);
  }
  for (const [index, op] of uploadOperations.entries()) {
    await uploadOperation(op, fileBytes, `upload ${path.basename(filePath)} op ${index + 1}`);
  }
  await commitScreenshot(screenshotId, checksum);
  return {
    id: screenshotId,
    fileName: path.basename(filePath),
    fileSize: fileBytes.length,
    sourceFileChecksum: checksum,
  };
}

async function orderScreenshots(setId, screenshotIds) {
  const body = {
    data: screenshotIds.map((id) => ({ type: "appScreenshots", id })),
  };
  return ascRequest(`/appScreenshotSets/${setId}/relationships/appScreenshots`, {
    method: "PATCH",
    body,
  });
}

function assetStateValue(item) {
  const state = item?.attributes?.assetDeliveryState;
  if (typeof state === "string") return state;
  return state?.state ?? null;
}

async function waitForComplete(setId, expectedIds) {
  const expected = new Set(expectedIds);
  const started = Date.now();
  let last = [];
  while (Date.now() - started <= MAX_POLL_MS) {
    const screenshots = await listScreenshots(setId);
    last = screenshots.filter((item) => expected.has(item.id));
    const complete = last.length === expectedIds.length
      && last.every((item) => assetStateValue(item) === "COMPLETE");
    if (complete) return { complete: true, screenshots: last, waitedMs: Date.now() - started };
    // Apple đã báo FAILED thì chờ thêm vô ích (trước đây vẫn poll đủ 10 phút).
    if (last.some((item) => assetStateValue(item) === "FAILED")) {
      return { complete: false, failed: true, screenshots: last, waitedMs: Date.now() - started };
    }
    await sleep(POLL_INTERVAL_MS);
  }
  return { complete: false, screenshots: last, waitedMs: Date.now() - started };
}

async function inferDisplayType(versionLocalizations, targetLocalizationIds) {
  const candidateCounts = new Map();
  const evidence = [];

  const orderedLocs = [
    ...versionLocalizations.filter((loc) => targetLocalizationIds.has(loc.id)),
    ...versionLocalizations.filter((loc) => attr(loc, "locale") === "en-US"),
    ...versionLocalizations.filter((loc) => !targetLocalizationIds.has(loc.id) && attr(loc, "locale") !== "en-US"),
  ];

  for (const loc of orderedLocs.slice(0, 8)) {
    const locale = attr(loc, "locale");
    const sets = await listScreenshotSets(loc.id);
    for (const set of sets) {
      const displayType = attr(set, "screenshotDisplayType", "displayType");
      const screenshots = await listScreenshots(set.id);
      const first = screenshots[0] ?? null;
      const dims = first ? imageDimensionsFromScreenshot(first) : { width: 0, height: 0 };
      evidence.push({
        locale,
        localizationId: loc.id,
        screenshotSetId: set.id,
        displayType,
        screenshotCount: screenshots.length,
        firstImageDimensions: dims,
      });
      if (displayType && dims.width === EXPECTED_WIDTH && dims.height === EXPECTED_HEIGHT) {
        candidateCounts.set(displayType, (candidateCounts.get(displayType) ?? 0) + 1);
      }
    }
  }

  const candidates = [...candidateCounts.keys()].sort((a, b) => {
    const preferred = DISPLAY_TYPE_PREFERENCE.indexOf(a) - DISPLAY_TYPE_PREFERENCE.indexOf(b);
    if (preferred !== 0) return preferred;
    return candidateCounts.get(b) - candidateCounts.get(a);
  });
  return {
    selected: candidates[0] ?? DISPLAY_TYPE_FALLBACK,
    evidence,
    fallbackUsed: candidates.length === 0,
  };
}

/**
 * Dọn các bộ ảnh iPhone CỠ KHÁC còn sót trên version (opt-in `--prune-stale-iphone-sets`).
 *
 * Vì sao cần: version mới kế thừa mọi bộ ảnh của version trước. Đẩy bộ mới ở
 * 6.9" (`APP_IPHONE_67`) mà để nguyên bộ 6.5" (`APP_IPHONE_65`) của lượt trước thì
 * máy 6.5" vẫn thấy ảnh CŨ — nửa gian hàng mang câu chữ mới, nửa mang câu chữ cũ,
 * và không ai thấy được điều đó khi xem trang sản phẩm trên máy đời mới. Apple từ
 * 04/2025 chỉ đòi 6.9" và tự thu nhỏ cho các cỡ nhỏ hơn khi không có bộ riêng, nên
 * xoá bộ cũ là cách để cả dải máy iPhone dùng đúng một bộ.
 *
 * CHỈ đụng các bộ iPhone. Bộ iPad giữ nguyên — app bán cả trên iPad thì Apple đòi
 * ảnh iPad, xoá đi là không gửi duyệt được.
 */
async function pruneStaleIphoneSets(localizationId, keepDisplayType, journal = {}) {
  // Chỉ bộ iPhone mới có "bộ iPhone cỡ khác": đẩy ô iPad kèm cờ này sẽ xoá SẠCH bộ iPhone của ngôn ngữ — chặn từ đầu.
  if (!String(keepDisplayType).startsWith("APP_IPHONE")) {
    throw new Error(`--prune-stale-iphone-sets chỉ dùng khi đẩy ô iPhone (đang đẩy ${keepDisplayType}) — nếu không sẽ xoá hết bộ iPhone`);
  }
  journal.prunedStaleIphoneSets ??= [];
  const sets = await listScreenshotSets(localizationId);
  const stale = sets.filter((item) => {
    const dt = attr(item, "screenshotDisplayType", "displayType") ?? "";
    return dt.startsWith("APP_IPHONE") && dt !== keepDisplayType;
  });
  const removed = [];
  for (const item of stale) {
    const shots = await listScreenshots(item.id);
    for (const shot of shots) {
      const raw = await deleteScreenshot(shot.id);
      if (!raw.ok && raw.status !== 404) throw new AscApiError("DELETE", raw.url, raw.status, raw.bodyText);
      journal.prunedStaleIphoneSets.push({ setId: item.id, displayType: attr(item, "screenshotDisplayType", "displayType"), id: shot.id, fileName: attr(shot, "fileName") });
    }
    const raw = await ascRawRequest(`/appScreenshotSets/${item.id}`, { method: "DELETE" });
    if (!raw.ok && raw.status !== 404) throw new AscApiError("DELETE", raw.url, raw.status, raw.bodyText);
    journal.prunedStaleIphoneSets.push({ setId: item.id, displayType: attr(item, "screenshotDisplayType", "displayType"), setDeleted: true });
    removed.push({
      setId: item.id,
      displayType: attr(item, "screenshotDisplayType", "displayType"),
      screenshotCount: shots.length,
      screenshots: shots.map((shot) => attr(shot, "fileName")),
    });
  }
  return removed;
}


/** Chạy fn trên từng phần tử, tối đa `limit` cái cùng lúc, GIỮ THỨ TỰ kết quả. Chờ hết mọi worker rồi mới ném lỗi đầu tiên
 *  (để lượt thử lại không xoá ảnh trong lúc worker cũ còn đang tải). */
async function mapLimit(items, limit, fn) {
  const out = new Array(items.length);
  const errors = [];
  let next = 0;
  const worker = async () => {
    while (true) {
      const i = next;
      next += 1;
      if (i >= items.length) return;
      try {
        out[i] = await fn(items[i], i);
      } catch (error) {
        errors.push(error);
      }
    }
  };
  await Promise.all(Array.from({ length: Math.max(1, Math.min(limit, items.length)) }, worker));
  if (errors.length) throw errors[0];
  return out;
}

function isTransientError(error) {
  if (error instanceof AscApiError) return TRANSIENT_STATUS.has(error.status);
  return /fetch failed|ECONNRESET|ETIMEDOUT|EAI_AGAIN|socket|terminated/i.test(String(error?.message ?? error));
}

function md5File(filePath) {
  return crypto.createHash("md5").update(fs.readFileSync(filePath)).digest("hex");
}

/** `--only-files`: thay đúng các ảnh trùng TÊN FILE trong bộ, các ảnh khác giữ nguyên id/nội dung/thứ tự.
 *  Idempotent theo tên (không theo chỉ số) nên lượt thử lại sau lỗi tạm vẫn đúng. Vị trí ảnh mới = số đầu tên file (01_… → vị trí 1). */
async function replaceNamedScreenshots({ base, files, localMd5, localization, set, beforeScreenshots, journal }) {
  const names = files.map((f) => path.basename(f));
  const upToDate = !FORCE && files.every((f, i) => beforeScreenshots.some((item) => attr(item, "fileName") === names[i]
    && attr(item, "sourceFileChecksum") === localMd5[i] && assetStateValue(item) === "COMPLETE"));
  if (upToDate) {
    return { ...base, localizationId: localization.id, screenshotSetId: set.id, skipped: true, onlyFiles: names,
      plan: `${names.join(", ")} đã khớp (checksum) — bỏ qua`, uploadedCount: 0, allAssetsComplete: true };
  }
  const stale = beforeScreenshots.filter((item) => names.includes(attr(item, "fileName")));
  const kept = beforeScreenshots.filter((item) => !names.includes(attr(item, "fileName")));
  if (DRY_RUN) {
    return { ...base, dryRun: true, localizationId: localization.id, screenshotSetId: set.id, onlyFiles: names,
      plan: `thay riêng ${names.join(", ")} (xoá ${stale.length} ảnh cùng tên, giữ nguyên ${kept.length} ảnh còn lại)`, uploadedCount: 0, allAssetsComplete: true };
  }
  journal.oldScreenshots ??= beforeScreenshots.map((item, index) => ({ position: index + 1, id: item.id, fileName: attr(item, "fileName"), checksum: attr(item, "sourceFileChecksum") }));
  journal.deleteResults ??= [];
  for (const shot of stale) {
    const raw = await deleteScreenshot(shot.id);
    const row = { id: shot.id, fileName: attr(shot, "fileName"), status: raw.status, ok: raw.ok, bodyText: raw.bodyText };
    journal.deleteResults.push(row);
    if (!raw.ok && raw.status !== 404) throw new AscApiError("DELETE", raw.url, raw.status, raw.bodyText);
  }
  const uploaded = await mapLimit(files, UPLOAD_CONCURRENCY, async (filePath) => {
    const row = await uploadScreenshot(set.id, filePath);
    console.log(`uploaded ${base.locale}: ${row.fileName} id=${row.id}`);
    return row;
  });
  const order = kept.map((item) => item.id);
  uploaded
    .map((row) => ({ row, pos: Math.max(0, (parseInt(String(row.fileName).match(/^(\d+)/)?.[1] ?? "", 10) || (order.length + 1)) - 1) }))
    .sort((a, b) => a.pos - b.pos)
    .forEach(({ row, pos }) => order.splice(Math.min(pos, order.length), 0, row.id));
  await orderScreenshots(set.id, order);
  const completion = await waitForComplete(set.id, order);
  const byId = new Map(completion.screenshots.map((item) => [item.id, item]));
  return {
    ...base, localizationId: localization.id, screenshotSetId: set.id, onlyFiles: names,
    replacedOldScreenshots: stale.length > 0, oldScreenshotCount: beforeScreenshots.length,
    oldScreenshots: beforeScreenshots.map((item, index) => ({ position: index + 1, id: item.id, fileName: attr(item, "fileName"), checksum: attr(item, "sourceFileChecksum") })),
    keptScreenshotIds: kept.map((item) => item.id),
    deleteResults: journal.deleteResults, uploadedCount: uploaded.length,
    uploadedScreenshots: uploaded.map((row) => ({ ...row, position: order.indexOf(row.id) + 1, assetDeliveryState: byId.get(row.id)?.attributes?.assetDeliveryState ?? null, state: assetStateValue(byId.get(row.id)) })),
    finalOrder: order, allAssetsComplete: completion.complete, completionWaitedMs: completion.waitedMs,
  };
}

async function uploadLocaleScreenshots({ versionId, locale, dirPath, locsByLocale, displayType, pruneStale = false, journal = {} }) {
  const files = pngFiles(dirPath);
  const localMd5 = files.map(md5File);
  const base = { locale, sourceDir: repoRelative(dirPath), displayType };

  const existingLoc = locsByLocale.get(locale);
  if (!existingLoc?.id && DRY_RUN) {
    return { ...base, dryRun: true, plan: `tạo localization + bộ ảnh mới, tải ${files.length} ảnh`, uploadedCount: 0, allAssetsComplete: true };
  }
  const localization = await ensureVersionLocalization(versionId, locale, locsByLocale);
  const sets = await listScreenshotSets(localization.id);
  const match = sets.find((item) => attr(item, "screenshotDisplayType", "displayType") === displayType);
  if (!match?.id && DRY_RUN) {
    return { ...base, dryRun: true, localizationId: localization.id, plan: `tạo bộ ảnh ${displayType} mới, tải ${files.length} ảnh`, uploadedCount: 0, allAssetsComplete: true };
  }
  const set = match ?? (await createScreenshotSet(localization.id, displayType));
  const screenshotSetCreated = !match;
  const allSets = sets;
  if (!set?.id) {
    throw new Error(`No screenshot set id for locale ${locale} displayType ${displayType}`);
  }

  const beforeScreenshots = screenshotSetCreated ? [] : await listScreenshots(set.id);

  if (ONLY_FILES) return replaceNamedScreenshots({ base, files, localMd5, localization, set, beforeScreenshots, journal });

  // BỎ QUA nếu bộ ảnh trên Apple đã khớp từng ảnh (tên + checksum + COMPLETE, đúng thứ tự): chạy lại sau lỗi chỉ làm phần còn thiếu.
  const unchanged = !FORCE
    && beforeScreenshots.length === files.length
    && beforeScreenshots.every((item, i) => attr(item, "fileName") === path.basename(files[i])
      && attr(item, "sourceFileChecksum") === localMd5[i]
      && assetStateValue(item) === "COMPLETE");
  if (unchanged) {
    const prunedSets = pruneStale && !DRY_RUN ? await pruneStaleIphoneSets(localization.id, displayType, journal) : [];
    return {
      ...base,
      localizationId: localization.id,
      screenshotSetId: set.id,
      skipped: true,
      plan: `đã khớp ${files.length}/${files.length} ảnh (checksum) — bỏ qua`,
      prunedStaleIphoneSets: prunedSets,
      uploadedCount: 0,
      allAssetsComplete: true,
    };
  }
  if (DRY_RUN) {
    return {
      ...base,
      dryRun: true,
      localizationId: localization.id,
      screenshotSetId: set.id,
      plan: `thay ${beforeScreenshots.length} ảnh cũ bằng ${files.length} ảnh mới${pruneStale ? " + dọn bộ iPhone cỡ khác" : ""}`,
      uploadedCount: 0,
      allAssetsComplete: true,
    };
  }

  const prunedSets = pruneStale ? await pruneStaleIphoneSets(localization.id, displayType, journal) : [];
  const deleteResults = [];
  // Nhật ký sống: nếu ngôn ngữ lỗi sau khi đã xoá ảnh cũ, log vẫn ghi được ảnh nào đã mất (bản nháp Apple không khôi phục được qua API).
  // `??=`: lượt thử lại của cùng ngôn ngữ thấy bộ ảnh dở dang, không được đè danh sách ảnh cũ ghi từ lượt đầu.
  journal.oldScreenshots ??= beforeScreenshots.map((item, index) => ({ position: index + 1, id: item.id, fileName: attr(item, "fileName") }));
  journal.deleteResults ??= [];
  for (const screenshot of beforeScreenshots) {
    const raw = await deleteScreenshot(screenshot.id);
    const deleteRow = {
      id: screenshot.id,
      fileName: attr(screenshot, "fileName"),
      status: raw.status,
      ok: raw.ok,
      bodyText: raw.bodyText,
    };
    deleteResults.push(deleteRow);
    journal.deleteResults.push(deleteRow);
    if (!raw.ok && raw.status !== 404) {
      throw new AscApiError("DELETE", raw.url, raw.status, raw.bodyText);
    }
  }

  // Tải song song trong ngôn ngữ (thứ tự hiển thị do bước PATCH order bên dưới quyết định, không phụ thuộc thứ tự tải xong).
  const uploaded = await mapLimit(files, UPLOAD_CONCURRENCY, async (filePath) => {
    const row = await uploadScreenshot(set.id, filePath);
    console.log(`uploaded ${locale}: ${row.fileName} id=${row.id}`);
    return row;
  });
  await orderScreenshots(set.id, uploaded.map((item) => item.id));
  const completion = await waitForComplete(set.id, uploaded.map((item) => item.id));
  const byId = new Map(completion.screenshots.map((item) => [item.id, item]));
  const uploadedWithState = uploaded.map((item, index) => {
    const observed = byId.get(item.id);
    return {
      position: index + 1,
      ...item,
      assetDeliveryState: observed?.attributes?.assetDeliveryState ?? null,
      state: assetStateValue(observed),
      imageAsset: observed?.attributes?.imageAsset ?? null,
    };
  });

  return {
    locale,
    sourceDir: repoRelative(dirPath),
    localizationId: localization.id,
    localizationCreated: localization.created,
    screenshotSetId: set.id,
    screenshotSetCreated,
    displayType,
    replacedOldScreenshots: beforeScreenshots.length > 0,
    oldScreenshotCount: beforeScreenshots.length,
    oldScreenshots: beforeScreenshots.map((item, index) => ({
      position: index + 1,
      id: item.id,
      fileName: attr(item, "fileName"),
      assetDeliveryState: item.attributes?.assetDeliveryState ?? null,
    })),
    deleteResults,
    prunedStaleIphoneSets: prunedSets,
    uploadedCount: uploaded.length,
    uploadedScreenshots: uploadedWithState,
    allSetDisplayTypesBeforeCreate: allSets.map((item) => ({
      id: item.id,
      displayType: attr(item, "screenshotDisplayType", "displayType"),
    })),
    allAssetsComplete: completion.complete,
    completionWaitedMs: completion.waitedMs,
  };
}

/** Thử lại CẢ ngôn ngữ khi gặp lỗi tạm (POST đặt chỗ ảnh không idempotent nên không retry riêng lẻ): lượt sau liệt kê lại bộ ảnh,
 *  xoá sạch mọi ảnh dở dang rồi tải lại từ đầu. Lỗi không phải tạm thì ném ngay. */
async function uploadLocaleWithRetry(params) {
  for (let attempt = 1; ; attempt += 1) {
    try {
      return await uploadLocaleScreenshots(params);
    } catch (error) {
      if (!isTransientError(error) || attempt >= LOCALE_RETRIES) throw error;
      const brief = error instanceof AscApiError ? `HTTP ${error.status}` : String(error?.message ?? error).slice(0, 80);
      console.warn(`[${params.locale}] lỗi tạm thời (${brief}) — thử lại cả ngôn ngữ, lần ${attempt + 1}/${LOCALE_RETRIES} sau 15s`);
      await sleep(15000);
    }
  }
}

async function probeLocaleCreate(versionId, locale) {
  const body = {
    data: {
      type: "appStoreVersionLocalizations",
      attributes: { locale },
      relationships: {
        appStoreVersion: { data: { type: "appStoreVersions", id: versionId } },
      },
    },
  };
  const raw = await ascRawRequest("/appStoreVersionLocalizations", {
    method: "POST",
    body,
    retryAuth: true,
  });
  return {
    locale,
    request: {
      method: "POST",
      url: `${API_BASE}/appStoreVersionLocalizations`,
      body,
    },
    response: {
      status: raw.status,
      ok: raw.ok,
      bodyText: raw.bodyText,
      bodyJson: raw.bodyJson,
    },
  };
}

async function writeLog(summary) {
  fs.mkdirSync(path.dirname(LOG_PATH), { recursive: true });
  fs.writeFileSync(LOG_PATH, `${JSON.stringify(summary, null, 2)}\n`, "utf8");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  const startedAt = nowIso();
  configureRun(args, startedAt);
  // iOS chỉ ghi vào BẢN NHÁP (chưa submit) nên chỉ NHẮC, không chặn — nhưng người duyệt phải thấy các điều còn chờ xác nhận.
  const pending = pendingConfirmations();
  if (pending.length) console.warn(`CHỜ XÁC NHẬN (${pending.length}) — chưa Product/đối tác xác nhận, đừng submit bản này khi chưa rõ:\n${describePending(pending)}`);
  const summary = {
    task_id: `ios-mainlisting-screenshots-${timestampForPath(startedAt)}`,
    status: "started",
    startedAt,
    finishedAt: null,
    appId: APP_ID,
    targetVersionString: TARGET_VERSION ?? "auto-latest-editable",
    targetPlatform: TARGET_PLATFORM,
    keyId: KEY_ID,
    logPath: repoRelative(LOG_PATH),
    shotsRoot: repoRelative(args.shotsRoot),
    requestedLocales: Object.entries(TARGET_LOCALES).map(([locale, dirPath]) => ({ locale, sourceDir: repoRelative(dirPath) })),
    probeLocales: LOCALE_PROBE_CODES,
    version: null,
    appStoreVersionsEndpoint: null,
    appStoreVersionsFallbackErrors: [],
    localizationsBefore: [],
    displayTypeInference: null,
    screenshotResults: {},
    localeProbeResults: [],
    tests_run: [
      "node --check scripts/asc_push_version_screenshots.mjs",
      "Local PNG count/dimension validation for selected locale inputs",
      "Live GET appStoreVersions and appStoreVersionLocalizations",
      "Live DELETE old screenshots in target screenshot sets when present",
      "Live POST/PATCH/upload screenshot assets, PATCH order, poll assetDeliveryState COMPLETE",
      "Optional live POST locale probes only when --probe-locales is provided; raw Apple response persisted",
    ],
    assumptions: [
      "Script does not modify metadata: it only POSTs version localization with locale when missing, then replaces screenshots.",
      "1290x2796 is mapped via display type inferred from existing listing assets; if no evidence exists, APP_IPHONE_67 is used.",
    ],
    blockers: [],
    marketing_decisions_required: [],
    external_actions_not_executed: [
      "Không submit version review.",
      "No price, metadata, IAP, category, or locale outside selected --locales/--probe-locales is touched.",
      "Không git commit/push.",
    ],
  };

  try {
    if (!fs.existsSync(KEY_PATH)) {
      throw new Error(`ASC private key not found: ${repoRelative(KEY_PATH)}`);
    }
    for (const dirPath of Object.values(TARGET_LOCALES)) {
      pngFiles(dirPath);
    }

    const versionRead = await getAllAppStoreVersions();
    summary.appStoreVersionsEndpoint = versionRead.endpoint;
    summary.appStoreVersionsFallbackErrors = versionRead.errors;
    const selection = selectEditableVersion(versionRead.items);
    if (!selection.selected) {
      summary.version = {
        selected: null,
        all: selection.all,
      };
      throw new Error(`No editable appStoreVersion found. Versions=${JSON.stringify(selection.all)}`);
    }
    const selected = selection.selected;
    const editable = EDITABLE_STATES.has(selected.state);
    summary.version = {
      id: selected.id,
      versionString: selected.versionString,
      state: selected.state,
      platform: selected.platform,
      editable,
      selectedBy: selection.selectedBy,
      all: selection.all,
    };
    if (TARGET_VERSION && selected.versionString !== TARGET_VERSION) {
      throw new Error(
        `Editable version found is ${selected.versionString}/${selected.id}, not requested ${TARGET_VERSION}; refusing writes.`,
      );
    }
    if (!editable) {
      throw new Error(`Version ${selected.versionString}/${selected.id} is not editable: ${selected.state}`);
    }

    console.log(
      `version ${selected.versionString} id=${selected.id} state=${selected.state} editable=${editable}`,
    );

    const versionLocalizations = await listVersionLocalizations(selected.id);
    summary.localizationsBefore = versionLocalizations.map((item) => ({
      id: item.id,
      locale: attr(item, "locale"),
    }));
    const locsByLocale = localizationMap(versionLocalizations);

    const targetLocalizationIds = new Set(
      Object.keys(TARGET_LOCALES).map((locale) => locsByLocale.get(locale)?.id).filter(Boolean),
    );
    const displayTypeInference = args.displayType
      ? { selected: args.displayType, evidence: [], fallbackUsed: false, chosenBy: "--display-type" }
      : await inferDisplayType(versionLocalizations, targetLocalizationIds);
    summary.displayTypeInference = displayTypeInference;
    console.log(
      `displayType selected=${displayTypeInference.selected} (${EXPECTED_WIDTH}x${EXPECTED_HEIGHT})${displayTypeInference.chosenBy ? " — chỉ định bằng --display-type" : ""}${displayTypeInference.fallbackUsed ? " (fallback)" : ""}`,
    );

    const entries = Object.entries(TARGET_LOCALES);
    console.log(`\nđẩy ${entries.length} ngôn ngữ, song song ${Math.min(LOCALE_CONCURRENCY, entries.length)} (ảnh/ngôn ngữ song song ${UPLOAD_CONCURRENCY})${FORCE ? " — --force" : ""}${DRY_RUN ? " — DRY-RUN (chỉ đọc)" : ""}`);
    let nextLocale = 0;
    const runWorker = async () => {
      while (true) {
        const idx = nextLocale;
        nextLocale += 1;
        if (idx >= entries.length) return;
        const [locale, dirPath] = entries[idx];
        const t0 = Date.now();
        const journal = {};
        console.log(`processing locale=${locale} source=${repoRelative(dirPath)}`);
        try {
          const result = await uploadLocaleWithRetry({
            versionId: selected.id,
            locale,
            dirPath,
            locsByLocale,
            displayType: displayTypeInference.selected,
            pruneStale: Boolean(args.pruneStaleIphoneSets),
            journal,
          });
          result.elapsedMs = Date.now() - t0;
          // Lượt thử lại thành công thấy bộ ảnh dở dang của lượt trước nên `oldScreenshots` của kết quả KHÔNG phải ảnh gốc —
          // nhật ký sống giữ ảnh gốc + mọi thứ đã xoá/dọn từ mọi lượt.
          if (journal.oldScreenshots || journal.prunedStaleIphoneSets) result.deletedAcrossAttempts = journal;
          summary.screenshotResults[locale] = result;
          console.log(
            `locale=${locale} ${result.skipped ? "BỎ QUA (đã khớp)" : result.dryRun ? `PLAN: ${result.plan}` : `uploaded=${result.uploadedCount} complete=${result.allAssetsComplete}`} (${Math.round(result.elapsedMs / 1000)}s)`,
          );
          if (!result.allAssetsComplete) {
            summary.blockers.push(
              `Locale ${locale} uploaded nhưng assetDeliveryState chưa COMPLETE sau ${result.completionWaitedMs}ms.`,
            );
          }
        } catch (error) {
          const msg = error instanceof AscApiError ? `HTTP ${error.status} ${error.method} ${error.url}: ${error.bodyText}` : String(error?.stack ?? error);
          summary.screenshotResults[locale] = { locale, error: msg, elapsedMs: Date.now() - t0, deletedBeforeFailure: journal };
          summary.blockers.push(`Locale ${locale} LỖI: ${msg.slice(0, 400)}`);
          console.error(`locale=${locale} LỖI: ${msg.slice(0, 300)}`);
        }
        // Ghi log DẦN sau mỗi ngôn ngữ: tiến trình bị kill giữa chừng vẫn còn dấu vết ảnh nào đã xoá/tải (log là changelog duy nhất).
        try { await writeLog({ ...summary, status: "in-progress" }); } catch (error) { console.warn(`không ghi được log dần: ${error?.message ?? error}`); }
      }
    };
    await Promise.all(Array.from({ length: Math.max(1, Math.min(LOCALE_CONCURRENCY, entries.length)) }, runWorker));

    if (LOCALE_PROBE_CODES.length) {
      console.log("\nprobing requested localization evidence locales");
      for (const locale of LOCALE_PROBE_CODES) {
        const result = await probeLocaleCreate(selected.id, locale);
        summary.localeProbeResults.push(result);
        console.log(`probe ${locale}: HTTP ${result.response.status}`);
      }
    }

    summary.status = summary.blockers.length ? "partial" : (DRY_RUN ? "dry-run" : "completed");
  } catch (error) {
    summary.status = "blocked";
    summary.blockers.push(error instanceof AscApiError
      ? `HTTP ${error.status} ${error.method} ${error.url}: ${error.bodyText}`
      : String(error?.stack ?? error));
    console.error(error instanceof AscApiError ? error.message : error?.stack ?? String(error));
  } finally {
    summary.finishedAt = nowIso();
    try {
      await writeLog(summary);
      console.log(`\nLOG_JSON ${repoRelative(LOG_PATH)}`);
    } catch (error) {
      // Không ghi được file log thì ĐỪNG nuốt kết quả: in tóm tắt JSON ra console để còn dấu vết.
      console.error(`KHÔNG ghi được log (${error?.message ?? error}) — tóm tắt dưới đây là bản duy nhất:`);
      console.error(JSON.stringify(summary));
      process.exitCode = 3;
    }
    // Bảng tóm tắt gọn (toàn bộ chi tiết nằm trong file log) — trước đây dump cả JSON hàng chục KB ra console.
    const rows = Object.values(summary.screenshotResults ?? {});
    if (rows.length) {
      const tally = { skipped: 0, uploaded: 0, planned: 0, failed: 0 };
      for (const r of rows) {
        if (r.error || r.allAssetsComplete === false) tally.failed += 1;
        else if (r.skipped) tally.skipped += 1;
        else if (r.dryRun) tally.planned += 1;
        else tally.uploaded += 1;
      }
      console.log(`TÓM TẮT status=${summary.status} | đã tải=${tally.uploaded} bỏ-qua=${tally.skipped} kế-hoạch=${tally.planned} lỗi=${tally.failed}`);
      for (const r of rows.filter((x) => x.error)) console.log(`  LỖI ${r.locale}: ${String(r.error).slice(0, 160)}`);
    } else {
      console.log(`TÓM TẮT status=${summary.status} (không có kết quả theo ngôn ngữ)${summary.blockers.length ? `: ${String(summary.blockers[0]).slice(0, 300)}` : ""}`);
    }
  }

  // --dry-run chạy sạch = thành công (exit 0) để nối được `... --dry-run && ...`; partial/blocked vẫn khác 0.
  if (summary.status !== "completed" && summary.status !== "dry-run") {
    process.exitCode = summary.status === "blocked" ? 2 : 1;
  }
}

main();
