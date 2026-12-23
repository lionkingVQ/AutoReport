#!/usr/bin/env node
// Audit + sync ASO metadata cho 4 locale English (en-US/en-GB/en-AU/en-CA); app đọc từ config/projects.json.
// Tái dùng đúng pattern của scripts/asc_push_aso_metadata.mjs (JWT key R0PE1MN5CTT6,
// GET preflight -> PATCH/POST scoped -> GET read-back verify), chỉ đổi locale list + nội dung.
//
// Usage:
//   node scripts/asc_push_aso_metadata_en.mjs --audit-only [--version 6.8.39] [--json]
//   node scripts/asc_push_aso_metadata_en.mjs [--version 6.8.39] [--json] [--only description]

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { focus } from "./lib/product.mjs";
import { signAscToken } from './lib/asc_jwt.mjs'
import { resolveAscKey } from './lib/asc_account.mjs'

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

const API_BASE = "https://api.appstoreconnect.apple.com/v1";
const APP_ID = projectField("asc_app_id");
const DEFAULT_VERSION = "6.8.39";
const ASC_KEY = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
const KEY_ID = ASC_KEY.keyId;
const KEY_PATH = ASC_KEY.keyPath;
const ASO_COPY_CONTENT_PATH = path.join(SCRIPT_DIR, "aso_copy_content.json");

const LOCALE_ORDER = ["en-US", "en-GB", "en-AU", "en-CA"];
const APP_INFO_FIELDS = ["name", "subtitle"];
const VERSION_FIELDS = ["keywords", "promotionalText", "description"];
const EDITABLE_STATES = new Set([
  "PREPARE_FOR_SUBMISSION",
  "DEVELOPER_REJECTED",
  "REJECTED",
  "INVALID_BINARY",
]);
const LIVE_STATES = new Set(["READY_FOR_SALE"]);

function readAsoCopyContent() {
  try {
    return JSON.parse(fs.readFileSync(ASO_COPY_CONTENT_PATH, "utf8"));
  } catch (error) {
    throw new Error(`Không đọc được ASO copy content tại ${ASO_COPY_CONTENT_PATH}: ${error.message}`);
  }
}

const ASO_COPY_CONTENT = readAsoCopyContent();
// ── Cổng chủ-sở-hữu nội dung ─────────────────────────────────────────────────
// Bảng nội dung trong file này gõ cứng metadata của MỘT sản phẩm (khai ở
// `_owner_product` trong aso_copy_content.json), còn APP_ID lại lấy động theo
// sản phẩm đang xét. Không có cổng này thì chạy dưới sản phẩm khác là ghi
// metadata của sản phẩm chủ lên listing của sản phẩm đó — đúng luật cứng
// "KHÔNG MƯỢN" mà CLAUDE.md cấm, và ghi live theo mặc định.
function assertContentOwner() {
  const owner = ASO_COPY_CONTENT?._owner_product;
  if (!owner) {
    throw new Error(
      `${ASO_COPY_CONTENT_PATH} thiếu khoá "_owner_product". Bảng nội dung gõ cứng ` +
        "thuộc một sản phẩm cụ thể — phải khai mã sản phẩm đó để cổng chặn hoạt động.",
    );
  }
  let current;
  try {
    current = focus();
  } catch (error) {
    throw new Error(`Không chốt được sản phẩm đang xét: ${error.message}`);
  }
  if (current !== owner) {
    throw new Error(
      `DỪNG — script này gõ cứng metadata của sản phẩm ${owner}, nhưng sản phẩm đang xét là ` +
        `${current} (APP_ID ${APP_ID} lấy từ config/projects.json).\n` +
        `  Chạy tiếp là ghi câu chữ của ${owner} lên listing của ${current}.\n` +
        `  Muốn đẩy metadata cho ${current}: viết brief rồi dùng script đọc-brief ` +
        "(scripts/asc_push_appinfo_name_subtitle.mjs), hoặc khai bảng nội dung riêng cho sản phẩm đó.",
    );
  }
  return owner;
}
assertContentOwner();


function getAsoCopyText(platform, locale) {
  const value = ASO_COPY_CONTENT?.[platform]?.[locale];
  if (typeof value !== "string" || value.trim() === "") {
    throw new Error(`Thiếu ASO copy content: ${platform}.${locale} trong ${ASO_COPY_CONTENT_PATH}`);
  }
  return value;
}

// Nội dung đã duyệt qua research 3 nhánh + The Evil + Leader MKT chốt 10/07/2026
// (Reports/ASO/en_aso_all_20260710_dictionary-first-default-listing.md).
// Áp GIỐNG HỆT NHAU cho cả 4 locale English — không có evidence riêng từng locale nên
// không tự chế nội dung khác biệt, chỉ đồng bộ.
const SHARED_CONTENT = {
  name: "Mazii: Japanese Dictionary",
  subtitle: "Words, Grammar & AI Translator",
  keywords: "english,kanji,grammar,camera,translate,handwriting,furigana,vocab,srs,jlpt,n5,n4,n3,n2,n1,radical",
  promotionalText: "Look up any Japanese word by text, camera, or handwriting. AI Translate handles full sentences in context — not word by word. Your dictionary and translator in one.",
};

const TARGET_METADATA = Object.fromEntries(LOCALE_ORDER.map((locale) => [locale, { ...SHARED_CONTENT, description: getAsoCopyText("ios", locale) }]));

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

const ALL_WRITABLE_FIELDS = [...APP_INFO_FIELDS, ...VERSION_FIELDS];

function parseArgs(argv) {
  const out = { version: DEFAULT_VERSION, json: false, only: null, auditOnly: false };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--version") {
      out.version = argv[++i];
    } else if (arg.startsWith("--version=")) {
      out.version = arg.slice("--version=".length);
    } else if (arg === "--json") {
      out.json = true;
    } else if (arg === "--audit-only") {
      out.auditOnly = true;
    } else if (arg === "--only") {
      out.only = argv[++i].split(",").map((f) => f.trim()).filter(Boolean);
    } else if (arg.startsWith("--only=")) {
      out.only = arg.slice("--only=".length).split(",").map((f) => f.trim()).filter(Boolean);
    } else if (arg === "--dry-run") {
      out.dryRun = true;
    } else if (arg === "--help" || arg === "-h") {
      out.help = true;
    } else {
      throw new Error(`Tham số không hỗ trợ: ${arg}`);
    }
  }
  if (out.only) {
    const invalid = out.only.filter((f) => !ALL_WRITABLE_FIELDS.includes(f));
    if (invalid.length > 0) {
      throw new Error(`--only chứa field không hợp lệ: ${invalid.join(", ")} (cho phép: ${ALL_WRITABLE_FIELDS.join(", ")})`);
    }
  }
  return out;
}

function usage() {
  return [
    "Usage: node scripts/asc_push_aso_metadata_en.mjs [--audit-only] [--version 6.8.39] [--json] [--only description]",
    "",
    "Audit/ghi live App Store Connect metadata cho app khai trong config/projects.json, CHỈ locale en-US/en-GB/en-AU/en-CA.",
    "--audit-only: chỉ GET, in bảng hiện trạng đầy đủ, KHÔNG PATCH/POST gì.",
    "Không có audit-only: GET preflight rồi PATCH/POST đúng scope, GET read-back verify.",
    "--only <field[,field...]>: giới hạn CỨNG field được phép PATCH.",
  ].join("\n");
}

function getToken({ forceRefresh = false } = {}) {
  if (cachedToken && !forceRefresh) return cachedToken;

  const privateKey = fs.readFileSync(KEY_PATH, "utf8");
  const issuedAt = Math.floor(Date.now() / 1000) - 60;
  cachedToken = signAscToken({ privateKeyPem: privateKey, keyId: KEY_ID, issuedAt });
  return cachedToken;
}

function ascUrl(endpoint) {
  if (endpoint.startsWith("https://")) return endpoint;
  if (endpoint.startsWith("/v1/")) return `https://api.appstoreconnect.apple.com${endpoint}`;
  return `${API_BASE}${endpoint}`;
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

async function ascRequest(endpoint, { method = "GET", body } = {}) {
  if (dryRunBlock(method, endpoint, body)) return { data: null, dryRun: true };

  const url = ascUrl(endpoint);

  for (let attempt = 0; attempt < 3; attempt += 1) {
    const response = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${getToken({ forceRefresh: attempt > 0 })}`,
        "Content-Type": "application/json",
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const responseText = await response.text();

    if (response.ok) {
      return responseText ? JSON.parse(responseText) : {};
    }

    if (response.status === 401 && attempt < 2) continue;
    throw new AscApiError(method, url, response.status, responseText);
  }

  throw new Error(`ASC ${method} ${url}: hết số lần retry xác thực.`);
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

async function paginate(endpoint, maxItems = 500) {
  const out = [];
  let next = endpoint;
  while (next && out.length < maxItems) {
    const payload = await ascRequest(next);
    out.push(...resources(payload));
    next = payload?.links?.next ?? null;
  }
  return out.slice(0, maxItems);
}

function appInfoState(item) {
  const attrs = item?.attributes ?? {};
  return attrs.appStoreState ?? attrs.state ?? attrs.appInfoState ?? null;
}

function versionString(item) {
  const attrs = item?.attributes ?? {};
  return attrs.versionString ?? attrs.version ?? null;
}

function versionState(item) {
  const attrs = item?.attributes ?? {};
  return attrs.appStoreState ?? attrs.appVersionState ?? attrs.state ?? null;
}

function localeMap(items) {
  return new Map(items.map((item) => [item.attributes?.locale, item]).filter(([locale]) => locale));
}

function compactAttributes(values) {
  return Object.fromEntries(
    Object.entries(values).filter(([, value]) => value !== undefined),
  );
}

function jsonErrorForReport(error) {
  if (error instanceof AscApiError) {
    return {
      status: error.status,
      message: error.bodyText,
      endpoint: `${error.method} ${error.url}`,
    };
  }
  return {
    status: null,
    message: error?.stack ?? String(error),
    endpoint: null,
  };
}

function rawErrorSummary(error) {
  if (error instanceof AscApiError) {
    return `HTTP ${error.status}: ${error.bodyText}`;
  }
  return error?.message ?? String(error);
}

function errorMentions(error, fieldName) {
  return String(error?.bodyText ?? error?.message ?? error).toLowerCase().includes(fieldName.toLowerCase());
}

function assertAllowedLocale(locale) {
  if (!LOCALE_ORDER.includes(locale)) {
    throw new Error(`Locale ngoài scope bị chặn trước khi ghi: ${locale}`);
  }
}

function assertAllowedFields(fields, allowed) {
  const invalid = fields.filter((field) => !allowed.includes(field));
  if (invalid.length > 0) {
    throw new Error(`Field ngoài scope bị chặn trước khi ghi: ${invalid.join(", ")}`);
  }
}

function addRows(rows, locale, fields, status, resource, id, error = null) {
  for (const field of fields) {
    rows.push({
      locale,
      field,
      status,
      resource,
      id: id ?? "",
      errorStatus: error?.status ?? "",
      errorMessage: error?.message ?? "",
      errorEndpoint: error?.endpoint ?? "",
    });
  }
}

function updateRowsWithVerification(rows, locale, fields, beforeAttrs, afterAttrs, target, resource, id, created) {
  for (const field of fields) {
    const verified = afterAttrs?.[field] === target[field];
    rows.push({
      locale,
      field,
      status: verified
        ? (created ? "created" : beforeAttrs?.[field] === target[field] ? "unchanged-already-matched" : "updated")
        : "failed",
      resource,
      id: id ?? "",
      errorStatus: verified ? "" : "verify",
      errorMessage: verified
        ? ""
        : `GET read-back mismatch for ${field}: expected ${JSON.stringify(target[field])}, got ${JSON.stringify(afterAttrs?.[field])}`,
      errorEndpoint: verified ? "" : `${resource}/${id}`,
    });
  }
}

async function getAppInfo() {
  const appInfos = await paginate(`/apps/${APP_ID}/appInfos${buildQuery({ limit: 50 })}`);
  const exact = appInfos.find((item) => appInfoState(item) === "PREPARE_FOR_SUBMISSION");
  const editable = appInfos.find((item) => EDITABLE_STATES.has(appInfoState(item)));
  const selected = exact ?? editable ?? (appInfos.length === 1 ? appInfos[0] : null);

  if (!selected?.id) {
    const seen = appInfos.map((item) => `${item.id}:${appInfoState(item) ?? "UNKNOWN"}`).join(", ");
    throw new Error(`Không tìm thấy appInfo editable. appInfos đọc được: ${seen || "(none)"}`);
  }

  return {
    selected,
    all: appInfos.map((item) => ({ id: item.id, state: appInfoState(item) ?? "UNKNOWN" })),
  };
}

async function getAllAppStoreVersions() {
  const attempts = [
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": "IOS" })}`,
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200 })}`,
  ];
  const errors = [];
  for (const endpoint of attempts) {
    try {
      const items = await paginate(endpoint);
      return { items, endpoint, fallbackErrors: errors };
    } catch (error) {
      if (error instanceof AscApiError && error.status === 403) throw error;
      errors.push({ endpoint, error: rawErrorSummary(error) });
    }
  }
  throw new Error(`Không đọc được appStoreVersions qua các endpoint thử nghiệm: ${JSON.stringify(errors, null, 2)}`);
}

async function getVersion(version) {
  const { items, endpoint, fallbackErrors } = await getAllAppStoreVersions();
  const selected = items.find((item) => versionString(item) === version && versionState(item) === "PREPARE_FOR_SUBMISSION")
    ?? items.find((item) => versionString(item) === version);

  if (!selected?.id) {
    const seen = items.map((item) => `${item.id}:${versionString(item) ?? "UNKNOWN"}:${versionState(item) ?? "UNKNOWN"}`).join(", ");
    throw new Error(`Không tìm thấy appStoreVersion ${version}. Endpoint dùng: ${endpoint}. Versions đọc được: ${seen || "(none)"}`);
  }

  // Bản live gần nhất (để audit baseline khi 6.8.39 chưa có localization cho 1 locale nào đó)
  const liveCandidates = items
    .filter((item) => LIVE_STATES.has(versionState(item)))
    .sort((a, b) => (versionString(b) ?? "").localeCompare(versionString(a) ?? "", undefined, { numeric: true }));
  const liveVersion = liveCandidates[0] ?? null;

  return { selected, endpoint, fallbackErrors, allItems: items, liveVersion };
}

async function readState(version) {
  const capabilityMap = [];

  try {
    const appInfo = await getAppInfo();
    capabilityMap.push({
      endpoint: `GET /v1/apps/${APP_ID}/appInfos`,
      status: "works",
      detail: `selected ${appInfo.selected.id}`,
    });

    const appInfoLocs = await paginate(
      `/appInfos/${appInfo.selected.id}/appInfoLocalizations${buildQuery({ limit: 200 })}`,
    );
    capabilityMap.push({
      endpoint: `GET /v1/appInfos/${appInfo.selected.id}/appInfoLocalizations`,
      status: "works",
      detail: `${appInfoLocs.length} localizations`,
    });

    const versionResult = await getVersion(version);
    capabilityMap.push({
      endpoint: `GET /v1/apps/${APP_ID}/appStoreVersions`,
      status: "works",
      detail: `selected ${versionResult.selected.id} via ${versionResult.endpoint}`,
    });

    const versionLocs = await paginate(
      `/appStoreVersions/${versionResult.selected.id}/appStoreVersionLocalizations${buildQuery({ limit: 200 })}`,
    );
    capabilityMap.push({
      endpoint: `GET /v1/appStoreVersions/${versionResult.selected.id}/appStoreVersionLocalizations`,
      status: "works",
      detail: `${versionLocs.length} localizations`,
    });

    let liveVersionLocs = [];
    if (versionResult.liveVersion?.id) {
      liveVersionLocs = await paginate(
        `/appStoreVersions/${versionResult.liveVersion.id}/appStoreVersionLocalizations${buildQuery({ limit: 200 })}`,
      );
      capabilityMap.push({
        endpoint: `GET /v1/appStoreVersions/${versionResult.liveVersion.id}/appStoreVersionLocalizations (live baseline)`,
        status: "works",
        detail: `${liveVersionLocs.length} localizations`,
      });
    }

    return {
      appInfo,
      appInfoLocs,
      version: versionResult,
      versionLocs,
      liveVersionLocs,
      capabilityMap,
    };
  } catch (error) {
    if (error instanceof AscApiError && error.status === 403) {
      capabilityMap.push({
        endpoint: `${error.method} ${error.url}`,
        status: "blocked",
        detail: `HTTP ${error.status}: ${error.bodyText}`,
      });
      error.capabilityMap = capabilityMap;
    }
    throw error;
  }
}

function truncate(value, max = 4000) {
  if (value === undefined || value === null) return "(none)";
  const s = String(value);
  if (s.length <= max) return s;
  return `${s.slice(0, max)}… [truncated, full length ${s.length}]`;
}

function printAuditReport(state, version) {
  const appInfoLocMap = localeMap(state.appInfoLocs);
  const draftLocMap = localeMap(state.versionLocs);
  const liveLocMap = localeMap(state.liveVersionLocs);

  console.log("=".repeat(100));
  console.log("BƯỚC 1 — AUDIT (READ-ONLY, chưa ghi gì)");
  console.log("=".repeat(100));
  console.log(`appId=${APP_ID}`);
  console.log(`appInfo selected id=${state.appInfo.selected.id} state=${appInfoState(state.appInfo.selected) ?? "UNKNOWN"}`);
  console.log(`appInfo candidates=${state.appInfo.all.map((item) => `${item.id}:${item.state}`).join(", ")}`);
  console.log(`appStoreVersion (editable/draft) selected id=${state.version.selected.id} version=${versionString(state.version.selected) ?? version} state=${versionState(state.version.selected) ?? "UNKNOWN"}`);
  console.log(`appStoreVersion endpoint=${state.version.endpoint}`);
  console.log(`appStoreVersion live baseline=${state.version.liveVersion ? `id=${state.version.liveVersion.id} version=${versionString(state.version.liveVersion)} state=${versionState(state.version.liveVersion)}` : "(none found)"}`);
  console.log(`Tất cả appStoreVersions đọc được: ${state.version.allItems.map((it) => `${versionString(it)}:${versionState(it)}`).join(", ")}`);

  for (const locale of LOCALE_ORDER) {
    console.log("\n" + "-".repeat(100));
    console.log(`LOCALE: ${locale}`);
    console.log("-".repeat(100));

    const appInfoLoc = appInfoLocMap.get(locale);
    console.log(`\n[appInfoLocalization] exists=${appInfoLoc ? `YES (id=${appInfoLoc.id})` : "NO"}`);
    if (appInfoLoc) {
      console.log(`  name       = ${JSON.stringify(appInfoLoc.attributes?.name ?? null)}`);
      console.log(`  subtitle   = ${JSON.stringify(appInfoLoc.attributes?.subtitle ?? null)}`);
    }

    const draftLoc = draftLocMap.get(locale);
    const liveLoc = liveLocMap.get(locale);
    const sourceUsed = draftLoc ? `draft version ${versionString(state.version.selected)}` : (liveLoc ? `live version ${state.version.liveVersion ? versionString(state.version.liveVersion) : "?"}` : "(none)");
    console.log(`\n[appStoreVersionLocalization] draft(${versionString(state.version.selected)}) exists=${draftLoc ? `YES (id=${draftLoc.id})` : "NO"} | live baseline exists=${liveLoc ? `YES (id=${liveLoc.id})` : "NO"} | source dùng cho audit = ${sourceUsed}`);
    const refLoc = draftLoc ?? liveLoc ?? null;
    if (refLoc) {
      console.log(`  keywords         = ${JSON.stringify(refLoc.attributes?.keywords ?? null)}`);
      console.log(`  promotionalText  = ${JSON.stringify(refLoc.attributes?.promotionalText ?? null)}`);
      console.log(`  whatsNew         = ${JSON.stringify(refLoc.attributes?.whatsNew ?? null)}`);
      console.log(`  description (full text below):`);
      console.log(truncate(refLoc.attributes?.description, 100000));
    } else {
      console.log("  (không có appStoreVersionLocalization nào cho locale này, ở cả draft lẫn live)");
    }
  }
  console.log("\n" + "=".repeat(100));
}

async function patchOrCreateAppInfoLocalization({ appInfoId, existing, locale, target, rows }) {
  assertAllowedLocale(locale);
  assertAllowedFields(APP_INFO_FIELDS, APP_INFO_FIELDS);

  if (existing?.id) {
    const beforeAttrs = existing.attributes ?? {};
    const changedFields = APP_INFO_FIELDS.filter((field) => beforeAttrs[field] !== target[field]);
    let readBack = existing;

    if (changedFields.length > 0) {
      const body = {
        data: {
          type: "appInfoLocalizations",
          id: existing.id,
          attributes: compactAttributes(Object.fromEntries(changedFields.map((field) => [field, target[field]]))),
        },
      };
      await ascRequest(`/appInfoLocalizations/${existing.id}`, { method: "PATCH", body });
      readBack = (await ascRequest(`/appInfoLocalizations/${existing.id}`)).data;
    } else {
      readBack = (await ascRequest(`/appInfoLocalizations/${existing.id}`)).data;
    }

    updateRowsWithVerification(
      rows,
      locale,
      APP_INFO_FIELDS,
      beforeAttrs,
      readBack?.attributes ?? {},
      target,
      "appInfoLocalizations",
      existing.id,
      false,
    );
    return { id: existing.id, created: false, changedFields };
  }

  const body = {
    data: {
      type: "appInfoLocalizations",
      attributes: {
        locale,
        name: target.name,
        subtitle: target.subtitle,
      },
      relationships: {
        appInfo: { data: { type: "appInfos", id: appInfoId } },
      },
    },
  };
  const created = await ascRequest("/appInfoLocalizations", { method: "POST", body });
  const id = created?.data?.id;
  const readBack = (await ascRequest(`/appInfoLocalizations/${id}`)).data;
  updateRowsWithVerification(
    rows,
    locale,
    APP_INFO_FIELDS,
    {},
    readBack?.attributes ?? {},
    target,
    "appInfoLocalizations",
    id,
    true,
  );
  return { id, created: true, changedFields: APP_INFO_FIELDS };
}

async function createVersionLocalization(versionId, locale, target, enUsWhatsNew, placeholders) {
  const baseBody = {
    data: {
      type: "appStoreVersionLocalizations",
      attributes: {
        locale,
        description: target.description,
        keywords: target.keywords,
        promotionalText: target.promotionalText,
      },
      relationships: {
        appStoreVersion: { data: { type: "appStoreVersions", id: versionId } },
      },
    },
  };

  try {
    return await ascRequest("/appStoreVersionLocalizations", { method: "POST", body: baseBody });
  } catch (error) {
    if (!errorMentions(error, "whatsNew")) throw error;
    if (!enUsWhatsNew) throw error;
    const retryBody = structuredClone(baseBody);
    retryBody.data.attributes.whatsNew = enUsWhatsNew;
    placeholders.push(locale);
    return await ascRequest("/appStoreVersionLocalizations", { method: "POST", body: retryBody });
  }
}

async function patchOrCreateVersionLocalization({ versionId, existing, locale, target, enUsWhatsNew, placeholders, rows, fields = VERSION_FIELDS }) {
  assertAllowedLocale(locale);
  assertAllowedFields(fields, VERSION_FIELDS);

  if (existing?.id) {
    // Locale đã có appStoreVersionLocalization sẵn (PATCH, không tạo mới) -> whatsNew giữ nguyên,
    // không nằm trong `fields` nên không bao giờ bị đụng ở nhánh này.
    const beforeAttrs = existing.attributes ?? {};
    const changedFields = fields.filter((field) => beforeAttrs[field] !== target[field]);
    let readBack = existing;

    if (changedFields.length > 0) {
      const body = {
        data: {
          type: "appStoreVersionLocalizations",
          id: existing.id,
          attributes: compactAttributes(Object.fromEntries(changedFields.map((field) => [field, target[field]]))),
        },
      };
      await ascRequest(`/appStoreVersionLocalizations/${existing.id}`, { method: "PATCH", body });
      readBack = (await ascRequest(`/appStoreVersionLocalizations/${existing.id}`)).data;
    } else {
      readBack = (await ascRequest(`/appStoreVersionLocalizations/${existing.id}`)).data;
    }

    updateRowsWithVerification(
      rows,
      locale,
      fields,
      beforeAttrs,
      readBack?.attributes ?? {},
      target,
      "appStoreVersionLocalizations",
      existing.id,
      false,
    );
    return { id: existing.id, created: false, changedFields };
  }

  if (fields.length < VERSION_FIELDS.length) {
    throw new Error(`Locale ${locale} chưa có appStoreVersionLocalization sẵn có — từ chối tạo mới trong chế độ --only=${fields.join(",")} (cần đủ field để tạo mới).`);
  }

  const created = await createVersionLocalization(versionId, locale, target, enUsWhatsNew, placeholders);
  const id = created?.data?.id;
  const readBack = (await ascRequest(`/appStoreVersionLocalizations/${id}`)).data;
  updateRowsWithVerification(
    rows,
    locale,
    fields,
    {},
    readBack?.attributes ?? {},
    target,
    "appStoreVersionLocalizations",
    id,
    true,
  );
  return { id, created: true, changedFields: fields };
}

function markdownTable(rows) {
  const header = "| locale | field | status | resource | id | error |";
  const sep = "|---|---|---|---|---|---|";
  const body = rows.map((row) => {
    const error = row.errorStatus
      ? `${row.errorStatus} ${String(row.errorMessage).replace(/\r?\n/g, " ").slice(0, 500)}`
      : "";
    return `| ${row.locale} | ${row.field} | ${row.status} | ${row.resource} | ${row.id} | ${error.replace(/\|/g, "\\|")} |`;
  });
  return [header, sep, ...body].join("\n");
}

function statusJson(rows, state, version, placeholders, testsRun, assumptions, blockers, externalActionsNotExecuted) {
  return {
    task_id: "asc-push-aso-metadata-en-locales",
    status: blockers.length > 0
      ? "blocked"
      : rows.some((row) => row.status === "failed")
        ? "partial"
        : "completed",
    artifacts: ["scripts/asc_push_aso_metadata_en.mjs"],
    files_changed: ["scripts/asc_push_aso_metadata_en.mjs"],
    tests_run: testsRun,
    assumptions,
    blockers,
    marketing_decisions_required: [],
    external_actions_not_executed: externalActionsNotExecuted,
    app_store_connect: state ? {
      appId: APP_ID,
      appInfoId: state.appInfo.selected.id,
      appInfoState: appInfoState(state.appInfo.selected) ?? "UNKNOWN",
      version,
      versionId: state.version.selected.id,
      versionState: versionState(state.version.selected) ?? "UNKNOWN",
      whatsNewPlaceholders: placeholders,
    } : null,
    result_rows: rows,
  };
}

async function pushMetadata(version, only = null) {
  if (!fs.existsSync(KEY_PATH)) {
    throw new Error(`Không tìm thấy ASC private key tại ${KEY_PATH}`);
  }

  const appInfoFieldsToWrite = only ? APP_INFO_FIELDS.filter((f) => only.includes(f)) : APP_INFO_FIELDS;
  const versionFieldsToWrite = only ? VERSION_FIELDS.filter((f) => only.includes(f)) : VERSION_FIELDS;

  const rows = [];
  const placeholders = [];
  const testsRun = [
    "node --check scripts/asc_push_aso_metadata_en.mjs",
    "Live GET preflight App Store Connect",
    "Live PATCH/POST scoped metadata",
    "GET read-back verify sau mỗi PATCH/POST/unchanged resource",
  ];
  const assumptions = [
    "Dùng đúng copy đã duyệt (Reports/ASO/en_aso_all_20260710_dictionary-first-default-listing.md), không dịch/sửa/rút gọn.",
    "Áp cùng 1 bộ nội dung cho cả 4 locale en-US/en-GB/en-AU/en-CA — không tự chế nội dung khác biệt.",
    "whatsNew: giữ nguyên nếu locale đã có appStoreVersionLocalization (chỉ PATCH field trong VERSION_FIELDS); nếu phải tạo mới và API bắt buộc whatsNew, dùng placeholder từ en-US.",
    "Không gọi MCP server; script gọi thẳng REST API bằng JWT individual key R0PE1MN5CTT6.",
  ];
  const blockers = [];
  const externalActionsNotExecuted = [
    "Không đụng Google Play.",
    "Không gọi PATCH/POST cho locale ngoài en-US/en-GB/en-AU/en-CA.",
    "Không đụng screenshot, icon, category, price, IAP, subscription.",
    "Không đụng ja/vi/zh-Hant/id (đã xong ở task trước).",
    "Không commit/push.",
  ];
  if (only) {
    assumptions.push(`Chế độ --only=${only.join(",")}: chỉ PATCH đúng field này; field khác hoàn toàn không gọi PATCH/POST.`);
  }

  const state = await readState(version);
  printAuditReport(state, version);
  if (state.version.fallbackErrors.length > 0) {
    console.log(`appStoreVersions fallback errors=${JSON.stringify(state.version.fallbackErrors)}`);
  }

  const appInfoLocMap = localeMap(state.appInfoLocs);
  const versionLocMap = localeMap(state.versionLocs);
  // whatsNew placeholder nguồn = en-US hiện tại trong version đang PATCH (draft), fallback live nếu draft chưa có.
  const enUsWhatsNew = versionLocMap.get("en-US")?.attributes?.whatsNew
    ?? localeMap(state.liveVersionLocs).get("en-US")?.attributes?.whatsNew;

  console.log("\nBƯỚC 2 — LIVE WRITE");
  let stopAfterWrite403 = false;
  for (const locale of LOCALE_ORDER) {
    const target = TARGET_METADATA[locale];

    if (appInfoFieldsToWrite.length > 0) {
      try {
        const result = await patchOrCreateAppInfoLocalization({
          appInfoId: state.appInfo.selected.id,
          existing: appInfoLocMap.get(locale),
          locale,
          target,
          rows,
        });
        console.log(`appInfoLocalization ${locale}: id=${result.id} ${result.created ? "created" : result.changedFields.length ? "updated" : "unchanged"}`);
      } catch (error) {
        const reportError = jsonErrorForReport(error);
        addRows(rows, locale, APP_INFO_FIELDS, "failed", "appInfoLocalizations", appInfoLocMap.get(locale)?.id, reportError);
        console.error(`appInfoLocalization ${locale} failed: ${rawErrorSummary(error)}`);
        if (error instanceof AscApiError && error.status === 403) {
          blockers.push(`PATCH/POST appInfoLocalization ${locale} bị 403: ${error.bodyText}`);
          stopAfterWrite403 = true;
          break;
        }
      }
    }

    if (versionFieldsToWrite.length > 0) {
      try {
        const result = await patchOrCreateVersionLocalization({
          versionId: state.version.selected.id,
          existing: versionLocMap.get(locale),
          locale,
          target,
          enUsWhatsNew,
          placeholders,
          rows,
          fields: versionFieldsToWrite,
        });
        console.log(`appStoreVersionLocalization ${locale}: id=${result.id} ${result.created ? "created" : result.changedFields.length ? "updated" : "unchanged"}`);
      } catch (error) {
        const reportError = jsonErrorForReport(error);
        addRows(rows, locale, versionFieldsToWrite, "failed", "appStoreVersionLocalizations", versionLocMap.get(locale)?.id, reportError);
        console.error(`appStoreVersionLocalization ${locale} failed: ${rawErrorSummary(error)}`);
        if (error instanceof AscApiError && error.status === 403) {
          blockers.push(`PATCH/POST appStoreVersionLocalization ${locale} bị 403: ${error.bodyText}`);
          stopAfterWrite403 = true;
          break;
        }
      }
    }
  }

  if (stopAfterWrite403) {
    const attempted = new Set(rows.map((row) => `${row.locale}:${row.field}`));
    for (const locale of LOCALE_ORDER) {
      for (const field of [...appInfoFieldsToWrite, ...versionFieldsToWrite]) {
        const key = `${locale}:${field}`;
        if (!attempted.has(key)) {
          rows.push({
            locale,
            field,
            status: "failed",
            resource: APP_INFO_FIELDS.includes(field) ? "appInfoLocalizations" : "appStoreVersionLocalizations",
            id: "",
            errorStatus: "not-attempted",
            errorMessage: "Dừng sau khi gặp HTTP 403 ở write request trước đó, đúng constraint task.",
            errorEndpoint: "",
          });
        }
      }
    }
  }

  console.log("\nBẢNG KẾT QUẢ");
  console.log(markdownTable(rows));
  console.log(`\nwhatsNew placeholder locales: ${placeholders.length ? placeholders.join(", ") : "(none)"}`);
  console.log("Script: scripts/asc_push_aso_metadata_en.mjs");

  return statusJson(rows, state, version, placeholders, testsRun, assumptions, blockers, externalActionsNotExecuted);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }

  if (args.auditOnly) {
    if (!fs.existsSync(KEY_PATH)) {
      throw new Error(`Không tìm thấy ASC private key tại ${KEY_PATH}`);
    }
    const state = await readState(args.version);
    printAuditReport(state, args.version);
    if (args.json) {
      console.log("\nHANDOFF_JSON");
      console.log(JSON.stringify({
        task_id: "asc-audit-aso-metadata-en-locales",
        status: "completed",
        app_store_connect: {
          appId: APP_ID,
          appInfoId: state.appInfo.selected.id,
          version: args.version,
          versionId: state.version.selected.id,
          liveVersionId: state.version.liveVersion?.id ?? null,
        },
      }, null, 2));
    }
    return;
  }

  const summary = await pushMetadata(args.version, args.only);
  if (args.json) {
    console.log("\nHANDOFF_JSON");
    console.log(JSON.stringify(summary, null, 2));
  }

  if (summary.status !== "completed") {
    process.exitCode = summary.status === "blocked" ? 2 : 1;
  }
}

main().catch((error) => {
  console.error("\nASC PUSH ASO METADATA (EN LOCALES) THẤT BẠI");
  if (error.capabilityMap) {
    console.error("Capability map:");
    console.error(JSON.stringify(error.capabilityMap, null, 2));
  }
  if (error instanceof AscApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body nguyên văn:");
    console.error(error.bodyText);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
