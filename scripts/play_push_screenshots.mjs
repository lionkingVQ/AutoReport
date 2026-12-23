#!/usr/bin/env node
// Push Google Play phone screenshots for localized listings.
//
// Usage:
//   node scripts/play_push_screenshots.mjs --mode audit
//   node scripts/play_push_screenshots.mjs --mode push --locales th,ko-KR --json
//   node scripts/play_push_screenshots.mjs --mode push --metadata-locale th --metadata-brief "Reports/ASO/th/2026/07/th_aso_all_YYYYMMDD_production-brief_2026-07.md"
//   node scripts/play_push_screenshots.mjs --mode push --metadata-only --metadata-locale zh-TW --metadata-brief "<brief>.md" --log <path>
//
// Flow per locale:
//   edits.insert -> optional listing metadata update -> images.deleteall(phoneScreenshots)
//   -> images.upload PNGs sorted by filename -> edits.commit -> verify in a new edit.
//
// --metadata-only: chỉ ghi title/shortDescription/fullDescription, KHÔNG xoá/tải ảnh. Có cờ này
// vì lượt đổi chữ mà không đổi ảnh trước đây buộc phải tải lại nguyên bộ ảnh — locale chưa có
// thư mục ảnh trên đĩa thì không đẩy được chữ, và locale có ảnh thì bị xoá-tải lại ảnh vô cớ.
// Mô tả Android lấy mục `### 1.6a Long Description Android` nếu brief có (bản có thẻ <b>/<i>,
// App Store không hiển thị thẻ nên iOS đọc mục 1.6); không có 1.6a thì lùi về mục 1.6.
// --create-listing (chỉ cùng --metadata-only): mở ngôn ngữ MỚI trên Play (PUT tạo listing chưa có);
// không có cờ này thì locale thiếu listing bị chặn, để lỗi gõ locale không mở nhầm ngôn ngữ.

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { googleAuthShim } from "./lib/google_sa_token.mjs";
import { finalizedDir, reportsDir } from './lib/product.mjs'
import { pendingConfirmations, describePending } from './lib/showcase_pending.mjs'

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");
const GoogleAuth = googleAuthShim;  // ký RS256 bằng node:crypto — xem scripts/lib/google_sa_token.mjs

const PACKAGE_NAME = process.env.PLAY_PACKAGE_NAME || projectField("play_package");
const KEY_FILE_RAW = process.env.GOOGLE_SERVICE_ACCOUNT_KEY || "config/svc-handy-platform.json";
const KEY_FILE = path.isAbsolute(KEY_FILE_RAW) ? KEY_FILE_RAW : path.join(REPO_ROOT, KEY_FILE_RAW);
const API_BASE = "https://androidpublisher.googleapis.com/androidpublisher/v3";
const UPLOAD_BASE = "https://androidpublisher.googleapis.com/upload/androidpublisher/v3";
const SCOPES = ["https://www.googleapis.com/auth/androidpublisher"];
let IMAGE_TYPE = "phoneScreenshots";   // đổi được bằng --image-type (phone | sevenInch | tenInch)
const DEFAULT_PLAY_SHOTS_ROOT = finalizedDir("aso", "play");

const LIMITS = { title: 30, shortDescription: 80, fullDescription: 4000 };
// Google Play nhận 2–8 ảnh điện thoại mỗi locale. Trần cứng 8 trước đây là số
// khung của bộ ảnh sản phẩm ĐẦU TIÊN dùng script này, không phải giới hạn của
// Google — nên nó chặn mọi bộ 6 khung với thông báo đọc như lỗi dữ liệu.
const EXPECTED = { minCount: 2, maxCount: 8, width: 1080, height: 1920 };
// Play từ chối ảnh > 8.000.000 byte ("Image size too big") — lỗi này chỉ lộ ở bước tải lên SAU khi đã xoá ảnh trong edit, nên kiểm trước.
const MAX_IMAGE_BYTES = 8_000_000;

const auth = new GoogleAuth({ keyFile: KEY_FILE, scopes: SCOPES });
let authClient = null;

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

function repoRelative(value) {
  return path.relative(REPO_ROOT, value).replaceAll(path.sep, "/");
}

function resolveRepoPath(value) {
  if (!value) return null;
  return path.isAbsolute(value) ? path.normalize(value) : path.join(REPO_ROOT, value);
}

function splitCsv(value) {
  if (value === undefined || value === null || value === "") return [];
  return String(value)
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}

function inferLocalesFromShotsRoot(shotsRoot) {
  if (!fs.existsSync(shotsRoot) || !fs.statSync(shotsRoot).isDirectory()) {
    throw new Error(`shots root is missing: ${repoRelative(shotsRoot)}`);
  }
  return fs.readdirSync(shotsRoot, { withFileTypes: true })
    .filter((entry) => entry.isDirectory())
    .map((entry) => entry.name)
    .sort((a, b) => a.localeCompare(b, "en"));
}

async function getToken() {
  if (!authClient) authClient = await auth.getClient();
  const res = await authClient.getAccessToken();
  if (!res.token) throw new Error("Could not get access token from service account.");
  return res.token;
}

async function playRequest(endpoint, { method = "GET", body, upload = false, media, contentType } = {}) {
  const base = upload ? UPLOAD_BASE : API_BASE;
  const url = `${base}${endpoint}`;
  let lastErr = null;

  for (let attempt = 0; attempt < 3; attempt += 1) {
    const token = await getToken();
    const headers = { Authorization: `Bearer ${token}` };
    let requestBody;

    if (media) {
      headers["Content-Type"] = contentType || "application/octet-stream";
      headers["Content-Length"] = String(media.length);
      requestBody = media;
    } else if (body !== undefined) {
      headers["Content-Type"] = "application/json";
      requestBody = JSON.stringify(body);
    }

    const res = await fetch(url, { method, headers, body: requestBody });
    const text = await res.text();
    if (res.ok) return text ? JSON.parse(text) : {};

    const err = new PlayApiError(method, url, res.status, text);
    if ([429, 500, 502, 503, 504].includes(res.status) && attempt < 2) {
      lastErr = err;
      await new Promise((resolve) => setTimeout(resolve, 1000 * (attempt + 1)));
      continue;
    }
    throw err;
  }

  throw lastErr;
}

function pkg() {
  return encodeURIComponent(PACKAGE_NAME);
}

async function insertEdit() {
  return playRequest(`/applications/${pkg()}/edits`, { method: "POST", body: {} });
}

async function commitEdit(editId) {
  return playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}:commit`, { method: "POST", body: {} });
}

async function deleteEditBestEffort(editId) {
  if (!editId) return;
  try {
    await playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}`, { method: "DELETE" });
  } catch {
    // Best-effort cleanup only.
  }
}

async function listListings(editId) {
  const data = await playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings`);
  return Array.isArray(data.listings) ? data.listings : [];
}

async function getListing(editId, locale) {
  return playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/${encodeURIComponent(locale)}`);
}

async function updateListing(editId, locale, payload) {
  return playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/${encodeURIComponent(locale)}`, {
    method: "PUT",
    body: { language: locale, ...payload },
  });
}

async function listImages(editId, locale) {
  const data = await playRequest(
    `/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/${encodeURIComponent(locale)}/${IMAGE_TYPE}`,
  );
  return Array.isArray(data.images) ? data.images : [];
}

async function deleteAllImages(editId, locale) {
  return playRequest(
    `/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/${encodeURIComponent(locale)}/${IMAGE_TYPE}`,
    { method: "DELETE" },
  );
}

async function uploadImage(editId, locale, filePath) {
  const data = fs.readFileSync(filePath);
  const endpoint =
    `/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/` +
    `${encodeURIComponent(locale)}/${IMAGE_TYPE}?uploadType=media`;
  return playRequest(endpoint, { method: "POST", upload: true, media: data, contentType: "image/png" });
}

function parseArgs(argv) {
  const args = {
    mode: "audit",
    only: null,
    locales: null,
    shotsRoot: DEFAULT_PLAY_SHOTS_ROOT,
    metadataLocale: null,
    metadataBrief: null,
    metadataOnly: false,
    createListing: false,
    ackPending: false,
    logPath: null,
    json: false,
    help: false,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--mode") args.mode = argv[++i];
    else if (a.startsWith("--mode=")) args.mode = a.slice("--mode=".length);
    else if (a === "--locales") args.locales = splitCsv(argv[++i]);
    else if (a.startsWith("--locales=")) args.locales = splitCsv(a.slice("--locales=".length));
    else if (a === "--shots-root") args.shotsRoot = resolveRepoPath(argv[++i]);
    else if (a.startsWith("--shots-root=")) args.shotsRoot = resolveRepoPath(a.slice("--shots-root=".length));
    else if (a === "--metadata-locale") args.metadataLocale = argv[++i];
    else if (a.startsWith("--metadata-locale=")) args.metadataLocale = a.slice("--metadata-locale=".length);
    else if (a === "--metadata-brief") args.metadataBrief = resolveRepoPath(argv[++i]);
    else if (a.startsWith("--metadata-brief=")) args.metadataBrief = resolveRepoPath(a.slice("--metadata-brief=".length));
    else if (a === "--log") args.logPath = resolveRepoPath(argv[++i]);
    else if (a.startsWith("--log=")) args.logPath = resolveRepoPath(a.slice("--log=".length));
    else if (a === "--only") args.only = splitCsv(argv[++i]);
    else if (a.startsWith("--only=")) args.only = splitCsv(a.slice("--only=".length));
    else if (a === "--metadata-only") args.metadataOnly = true;
    else if (a === "--create-listing") args.createListing = true;
    else if (a === "--ack-pending") args.ackPending = true;
    else if (a === "--json") args.json = true;
    else if (a === "--image-type") args.imageType = argv[++i];
    else if (a.startsWith("--image-type=")) args.imageType = a.slice("--image-type=".length);
    else if (a === "--help" || a === "-h") args.help = true;
    else throw new Error(`Unsupported argument: ${a}`);
  }

  // --image-type: ô ảnh của Play cần đẩy. Mặc định điện thoại 1080x1920 (hành vi cũ). Máy tính bảng 7"/10": 1548x2064 (Play nhận cạnh 320–3840 px, tỉ lệ dài/ngắn <= 2, TỐI ĐA 8 MB mỗi ảnh — bản 2064x2752 có ảnh tới 10 MB bị từ chối).
  if (args.imageType) {
    const TYPES = {
      phone: ["phoneScreenshots", 1080, 1920], phoneScreenshots: ["phoneScreenshots", 1080, 1920],
      sevenInch: ["sevenInchScreenshots", 1548, 2064], sevenInchScreenshots: ["sevenInchScreenshots", 1548, 2064],
      tenInch: ["tenInchScreenshots", 1548, 2064], tenInchScreenshots: ["tenInchScreenshots", 1548, 2064],
    };
    const t = TYPES[args.imageType];
    if (!t) throw new Error(`--image-type ${args.imageType} không hợp lệ. Có: phone, sevenInch, tenInch`);
    [IMAGE_TYPE, EXPECTED.width, EXPECTED.height] = t;
  }

  if (!args.shotsRoot) args.shotsRoot = DEFAULT_PLAY_SHOTS_ROOT;
  if (!args.metadataLocale && args.metadataBrief) throw new Error("--metadata-brief requires --metadata-locale");
  if (args.metadataLocale && !args.metadataBrief) throw new Error("--metadata-locale requires --metadata-brief");
  if (args.metadataOnly && !args.metadataLocale) throw new Error("--metadata-only requires --metadata-locale and --metadata-brief");
  if (args.createListing && !args.metadataOnly) throw new Error("--create-listing chỉ dùng cùng --metadata-only");
  if (!Array.isArray(args.locales) || args.locales.length === 0) args.locales = null;
  if (!Array.isArray(args.only) || args.only.length === 0) args.only = null;

  if (!args.help && !["audit", "push"].includes(args.mode)) {
    throw new Error(`Invalid --mode: ${args.mode}. Allowed: audit, push`);
  }
  return args;
}

function usage() {
  return [
    "Usage:",
    "  node scripts/play_push_screenshots.mjs --mode audit [--shots-root Finalized/aso/play] [--locales th,ko-KR] [--only th] [--json]",
    "  node scripts/play_push_screenshots.mjs --mode push --locales th,ko-KR [--json] [--ack-pending]",
    "    (--ack-pending: bộ showcase còn điều CHỜ XÁC NHẬN trong showcase-manifest.json — chỉ thêm sau khi Leader đồng ý)",
    "  node scripts/play_push_screenshots.mjs --mode push --metadata-locale th --metadata-brief 'Reports/ASO/th/2026/07/th_aso_all_YYYYMMDD_production-brief_2026-07.md'",
    "",
    "Defaults:",
    "  --shots-root        Finalized/aso/play",
    "  --locales           subdirectory names under --shots-root",
    "  --metadata-locale   omitted; screenshots only",
    "",
    "Modes:",
    "  audit  Opens a temporary edit, validates local PNGs, lists current Play images/listings, writes nothing.",
    "  push   For each locale, creates an edit, overwrites phoneScreenshots, commits, then verifies in a new edit.",
    "",
    "Options:",
    "  --metadata-locale <loc>   Listing locale whose title/shortDescription/fullDescription should be updated.",
    "  --metadata-brief <path>   Markdown brief used to extract Play listing metadata for --metadata-locale.",
    "  --metadata-only           Chỉ ghi chữ listing của --metadata-locale; không xoá, không tải ảnh (không cần thư mục ảnh).",
    "  --create-listing          Cùng --metadata-only: locale chưa có listing thì TẠO mới (mặc định: báo lỗi, không tạo).",
    "  --log <path>              Ghi changelog JSON của lượt đẩy (aso-store-push.md mục 2 đòi mỗi lượt push một file).",
    "  --only <csv>              Compatibility filter applied after --locales/default locale inference.",
  ].join("\n");
}

function targetLocalesFromArgs(args) {
  const configured = args.locales ?? (args.metadataOnly ? [args.metadataLocale] : inferLocalesFromShotsRoot(args.shotsRoot));
  const targets = args.only ? configured.filter((locale) => args.only.includes(locale)) : configured;
  if (args.only) {
    const missing = args.only.filter((locale) => !configured.includes(locale));
    if (missing.length) {
      throw new Error(`--only locale(s) not present in target locale set: ${missing.join(", ")}`);
    }
  }
  if (!targets.length) {
    throw new Error(`No target locales. Check --locales/--only and --shots-root ${repoRelative(args.shotsRoot)}`);
  }
  return targets;
}

function readPngSize(filePath) {
  const fd = fs.openSync(filePath, "r");
  try {
    const header = Buffer.alloc(26);
    fs.readSync(fd, header, 0, header.length, 0);
    if (header.toString("ascii", 1, 4) !== "PNG") throw new Error("not a PNG");
    // IHDR byte 25 = color type: 4 (xám+alpha) và 6 (RGBA) có kênh alpha — Play đòi PNG 24-bit KHÔNG alpha (store-spec.md).
    return { width: header.readUInt32BE(16), height: header.readUInt32BE(20), hasAlpha: header[25] === 4 || header[25] === 6 };
  } finally {
    fs.closeSync(fd);
  }
}

function localPngs(locale, shotsRoot) {
  const dir = path.join(shotsRoot, locale);
  if (!fs.existsSync(dir) || !fs.statSync(dir).isDirectory()) {
    throw new Error(`shots dir is missing: ${repoRelative(dir)}`);
  }
  const files = fs
    .readdirSync(dir)
    .filter((name) => name.toLowerCase().endsWith(".png"))
    .sort((a, b) => a.localeCompare(b))
    .map((name) => path.join(dir, name));
  const issues = [];
  if (files.length < EXPECTED.minCount || files.length > EXPECTED.maxCount) {
    issues.push(`expected ${EXPECTED.minCount}-${EXPECTED.maxCount} PNGs, found ${files.length}`);
  }
  for (const file of files) {
    try {
      const size = readPngSize(file);
      if (size.width !== EXPECTED.width || size.height !== EXPECTED.height) {
        issues.push(`${path.basename(file)} is ${size.width}x${size.height}, expected ${EXPECTED.width}x${EXPECTED.height}`);
      }
      if (size.hasAlpha) issues.push(`${path.basename(file)} có kênh alpha — chạy flatten_play.py (Play đòi PNG không alpha)`);
      const bytes = fs.statSync(file).size;
      if (bytes > MAX_IMAGE_BYTES) {
        issues.push(`${path.basename(file)} nặng ${(bytes / 1e6).toFixed(2)} MB, Play tối đa ${MAX_IMAGE_BYTES / 1e6} MB`);
      }
    } catch (error) {
      issues.push(`${path.basename(file)}: ${error.message}`);
    }
  }
  return {
    locale,
    dir,
    count: files.length,
    files,
    filenames: files.map((file) => path.basename(file)),
    issues,
  };
}

function section(text, marker) {
  const start = text.indexOf(marker);
  if (start < 0) throw new Error(`Brief section not found: ${marker}`);
  const rest = text.slice(start);
  const next = rest.slice(marker.length).search(/\n###?\s+\d+(?:\.\d+)?\s+/);
  return next < 0 ? rest : rest.slice(0, marker.length + next);
}

function firstCodeSpan(block, label) {
  const match = block.match(/`([^`]+)`/);
  if (!match) throw new Error(`Could not extract code span for ${label}`);
  return match[1];
}

function firstCodeBlock(block, label) {
  const match = block.match(/```(?:[^\n]*)\n([\s\S]*?)\n```/);
  if (!match) throw new Error(`Could not extract fenced code block for ${label}`);
  // Bỏ CR: brief lưu bằng CRLF trên Windows, giữ nguyên là đẩy lên store một ký tự
  // CR sau mỗi dòng — số ký tự đếm ra lệch đúng bằng số dòng so với brief.
  return match[1].split(String.fromCharCode(13, 10)).join(String.fromCharCode(10)).trim();
}

function readListingMetadataFromBrief(briefPath, locale) {
  const text = fs.readFileSync(briefPath, "utf8");
  const title = firstCodeSpan(section(text, "### 1.1 App Name"), `${locale} title`);
  const shortDescription = firstCodeSpan(section(text, "### 1.3 Short Description Android"), `${locale} shortDescription`);
  const androidLongMarker = "### 1.6a Long Description Android";
  const longMarker = text.includes(androidLongMarker) ? androidLongMarker : "### 1.6 Long Description";
  const fullDescription = firstCodeBlock(section(text, longMarker), `${locale} fullDescription`);
  const metadata = { title, shortDescription, fullDescription };
  const issues = validateMetadata(metadata);
  return { locale, path: briefPath, metadata, issues };
}

function validateMetadata(metadata) {
  const issues = [];
  for (const [field, limit] of Object.entries(LIMITS)) {
    const value = metadata[field] || "";
    if (value.length > limit) issues.push(`${field} length ${value.length} > ${limit}`);
    if (!value.trim()) issues.push(`${field} is empty`);
  }
  return issues;
}

function summarizeError(error) {
  if (error instanceof PlayApiError) {
    return {
      message: error.message,
      status: error.status,
      method: error.method,
      url: error.url,
      body: error.bodyText,
      bodyJson: error.bodyJson,
    };
  }
  return { message: String(error?.stack || error?.message || error) };
}

function listingSummary(listing) {
  if (!listing) return null;
  return {
    language: listing.language,
    title: listing.title ?? "",
    shortDescription: listing.shortDescription ?? "",
    fullDescriptionLength: (listing.fullDescription ?? "").length,
    hasVideo: Boolean(listing.video),
  };
}

async function runAudit(targets, { shotsRoot, metadataPlan, metadataOnly }) {
  const edit = await insertEdit();
  const summary = {
    mode: "audit",
    packageName: PACKAGE_NAME,
    editId: edit.id,
    shotsRoot: metadataOnly ? null : repoRelative(shotsRoot),
    metadataOnly: Boolean(metadataOnly),
    locales: [],
    metadataPlan: null,
    errors: [],
  };

  try {
    const listings = await listListings(edit.id);
    const existingLanguages = new Set(listings.map((item) => item.language));
    const listingByLang = new Map(listings.map((item) => [item.language, item]));
    if (metadataPlan) {
      summary.metadataPlan = {
        locale: metadataPlan.locale,
        sourcePath: repoRelative(metadataPlan.path),
        lengths: Object.fromEntries(Object.entries(metadataPlan.metadata).map(([k, v]) => [k, v.length])),
        issues: metadataPlan.issues,
      };
    }

    for (const locale of targets) {
      if (metadataOnly) {
        const current = listingByLang.get(locale);
        const planned = metadataPlan?.locale === locale ? metadataPlan.metadata : null;
        summary.locales.push({
          locale,
          listingExists: existingLanguages.has(locale),
          currentListing: listingSummary(current),
          plannedChanges: planned && current
            ? Object.fromEntries(Object.keys(planned).map((k) => [k, { changes: (current[k] ?? "") !== planned[k], before: current[k] ?? "", after: planned[k] }]))
            : null,
          plannedActions: { deleteAllPhoneScreenshots: false, uploadPhoneScreenshots: 0, updateListingMetadata: Boolean(planned) },
        });
        continue;
      }
      const local = localPngs(locale, shotsRoot);
      let remoteImages = [];
      let remoteError = null;
      try {
        remoteImages = existingLanguages.has(locale) ? await listImages(edit.id, locale) : [];
      } catch (error) {
        remoteError = summarizeError(error);
      }
      summary.locales.push({
        locale,
        localDir: repoRelative(local.dir),
        localCount: local.count,
        localFiles: local.filenames,
        localIssues: local.issues,
        listingExists: existingLanguages.has(locale),
        currentListing: listingSummary(listingByLang.get(locale)),
        currentImageCount: remoteImages.length,
        currentImages: remoteImages,
        remoteError,
        plannedActions: {
          deleteAllPhoneScreenshots: existingLanguages.has(locale),
          uploadPhoneScreenshots: existingLanguages.has(locale) ? local.count : 0,
          updateListingMetadata: metadataPlan?.locale === locale,
        },
      });
    }
  } finally {
    await deleteEditBestEffort(edit.id);
  }

  return summary;
}

const shaList = (images) => images.map((img) => String(img.sha256 || "").toLowerCase());
// Play nào không trả sha256 cho ảnh (rỗng) thì không có gì để so → coi như khớp (vẫn còn kiểm số lượng); đừng chặn đẩy vì thiếu trường.
const sameShaSet = (a, b) => a.length === b.length && (a.some((v) => !v) || [...a].sort().every((v, i) => v === [...b].sort()[i]));

async function verifyLocale(locale, expectedUploadCount, expectedMetadata, expectedSha = null) {
  const edit = await insertEdit();
  try {
    const images = await listImages(edit.id, locale);
    const listing = expectedMetadata ? await getListing(edit.id, locale) : null;
    const metadataMatches = expectedMetadata
      ? {
          title: listing.title === expectedMetadata.title,
          shortDescription: listing.shortDescription === expectedMetadata.shortDescription,
          fullDescription: listing.fullDescription === expectedMetadata.fullDescription,
        }
      : null;
    return {
      editId: edit.id,
      imageCount: images.length,
      expectedImageCount: expectedUploadCount,
      // null = lượt --metadata-only không đụng ảnh, nên không có số ảnh nào để đối chiếu.
      imageCountMatches: expectedUploadCount === null ? true : images.length === expectedUploadCount,
      // Đối chiếu NỘI DUNG (sha256), không chỉ số lượng: Play trả sha256 từng ảnh. Thứ tự chỉ báo, không làm hỏng trạng thái.
      imageShaMatches: expectedSha === null ? true : sameShaSet(shaList(images), expectedSha),
      imageOrderMatches: expectedSha === null ? true : shaList(images).every((v, i) => v === expectedSha[i]),
      images,
      listing: listingSummary(listing),
      metadataMatches,
    };
  } finally {
    await deleteEditBestEffort(edit.id);
  }
}

async function pushLocale(locale, { shotsRoot, metadataPlan, metadataOnly, createListing }) {
  const local = metadataOnly
    ? { dir: null, count: 0, files: [], filenames: [], issues: [] }
    : localPngs(locale, shotsRoot);
  const result = {
    locale,
    metadataOnly: Boolean(metadataOnly),
    localDir: local.dir ? repoRelative(local.dir) : null,
    localCount: local.count,
    localFiles: local.filenames,
    localIssues: local.issues,
    writeEditId: null,
    verifyEditId: null,
    status: "pending",
    listingExists: null,
    deletedCount: null,
    uploaded: [],
    metadata: null,
    commit: null,
    verify: null,
    error: null,
  };

  if (local.issues.length) {
    result.status = "blocked_local_validation";
    result.error = { message: local.issues.join("; ") };
    return result;
  }

  const localeMetadataPlan = metadataPlan?.locale === locale ? metadataPlan : null;
  if (metadataOnly && !localeMetadataPlan) {
    result.status = "skipped_no_metadata_for_locale";
    result.error = { message: `--metadata-only nhưng không có metadata cho ${locale}` };
    return result;
  }
  if (localeMetadataPlan?.issues.length) {
    result.status = "blocked_metadata_validation";
    result.error = { message: localeMetadataPlan.issues.join("; ") };
    return result;
  }

  const edit = await insertEdit();
  result.writeEditId = edit.id;

  try {
    const listings = await listListings(edit.id);
    const listingByLang = new Map(listings.map((item) => [item.language, item]));
    const existingListing = listingByLang.get(locale);
    result.listingExists = Boolean(existingListing);
    // Mặc định KHÔNG tạo listing mới: một lỗi gõ locale sẽ mở thêm ngôn ngữ đang bán trên Play.
    // --create-listing (chỉ đi cùng --metadata-only) mới cho PUT tạo listing chưa có.
    result.listingCreated = !existingListing && Boolean(metadataOnly && createListing);
    if (!existingListing && !result.listingCreated) {
      result.status = "blocked_missing_listing";
      result.error = { message: `Play listing locale does not exist: ${locale}` };
      await deleteEditBestEffort(edit.id);
      return result;
    }

    if (localeMetadataPlan) {
      const payload = {
        title: localeMetadataPlan.metadata.title,
        shortDescription: localeMetadataPlan.metadata.shortDescription,
        fullDescription: localeMetadataPlan.metadata.fullDescription,
        ...(existingListing?.video ? { video: existingListing.video } : {}),
      };
      await updateListing(edit.id, locale, payload);
      result.metadata = {
        sourcePath: repoRelative(localeMetadataPlan.path),
        fieldsUpdated: ["title", "shortDescription", "fullDescription"],
        lengths: Object.fromEntries(Object.entries(localeMetadataPlan.metadata).map(([k, v]) => [k, v.length])),
        // Play không lưu lịch sử chữ listing — bản trước khi ghi chỉ còn ở log này.
        before: existingListing
          ? {
            title: existingListing.title ?? "",
            shortDescription: existingListing.shortDescription ?? "",
            fullDescription: existingListing.fullDescription ?? "",
          }
          : null,
      };
    }

    const localSha = metadataOnly ? [] : local.files.map((f) => crypto.createHash("sha256").update(fs.readFileSync(f)).digest("hex"));
    if (!metadataOnly && !localeMetadataPlan) {
      // BỎ QUA nếu ảnh live đã khớp từng ảnh (sha256, đúng thứ tự): chạy lại sau lỗi không xoá-tải lại phần đã đúng.
      const remote = await listImages(edit.id, locale);
      if (remote.length === localSha.length && remote.every((img, i) => String(img.sha256 || "").toLowerCase() === localSha[i])) {
        result.status = "unchanged_skipped";
        result.deletedCount = 0;
        await deleteEditBestEffort(edit.id);
        return result;
      }
    }

    if (!metadataOnly) {
      const deleted = await deleteAllImages(edit.id, locale);
      result.deletedCount = Array.isArray(deleted.deleted) ? deleted.deleted.length : 0;
      // Log là nơi DUY NHẤT còn dấu vết ảnh live bị ghi đè (Play không có lịch sử listing) — giữ id + sha256.
      result.deletedImages = (Array.isArray(deleted.deleted) ? deleted.deleted : []).map((img) => ({ id: img.id, sha256: img.sha256 ?? null }));

      for (const file of local.files) {
        const response = await uploadImage(edit.id, locale, file);
        result.uploaded.push({
          fileName: path.basename(file),
          image: response.image || response,
        });
      }
      // CỔNG TRƯỚC COMMIT (commit = lên live ngay): playRequest retry cả POST khi gặp 5xx, nên một ảnh có thể bị tạo trùng dù phản hồi
      // chỉ báo một lần. Edit chưa commit thì xoá được → live không đổi. Đối chiếu số lượng + sha256 trước khi cho lên.
      const staged = await listImages(edit.id, locale);
      if (staged.length !== local.count || !sameShaSet(shaList(staged), localSha)) {
        throw new Error(`Trước commit: ảnh trong edit không khớp file cục bộ (edit ${staged.length} ảnh, cục bộ ${local.count}) — huỷ edit, live giữ nguyên`);
      }
    }

    result.commitAttempted = true;
    const commit = await commitEdit(edit.id);
    result.commit = commit;
    result.status = "committed";

    const expectedMetadata = localeMetadataPlan?.metadata || null;
    const verify = await verifyLocale(locale, metadataOnly ? null : local.count, expectedMetadata, metadataOnly ? null : localSha);
    result.verifyEditId = verify.editId;
    result.verify = verify;
    if (!verify.imageCountMatches || !verify.imageShaMatches || (verify.metadataMatches && Object.values(verify.metadataMatches).some((v) => !v))) {
      result.status = "committed_verify_mismatch";
    } else {
      result.status = "committed_verified";
    }
  } catch (error) {
    // Lỗi NGAY TẠI commit (mạng đứt sau khi Play đã áp dụng, hoặc retry :commit gặp 4xx vì edit đã commit) KHÔNG chứng minh live còn nguyên.
    result.status = result.commit ? "commit_or_verify_failed" : result.commitAttempted ? "commit_unknown_check_live" : "failed_before_commit";
    result.error = summarizeError(error);
    if (!result.commit && !result.commitAttempted) {
      await deleteEditBestEffort(edit.id);
    }
  }

  return result;
}

async function runPush(targets, { shotsRoot, metadataPlan, metadataOnly, createListing }) {
  const summary = {
    mode: "push",
    packageName: PACKAGE_NAME,
    imageType: metadataOnly ? null : IMAGE_TYPE,
    shotsRoot: metadataOnly ? null : repoRelative(shotsRoot),
    metadataOnly: Boolean(metadataOnly),
    metadataLocale: metadataPlan?.locale ?? null,
    locales: [],
    untouchedMetadataLocales: targets.filter((locale) => locale !== metadataPlan?.locale),
    errors: [],
  };

  if (!metadataOnly) {
    // Kiểm TẤT CẢ ngôn ngữ trước khi chạm Play: một ảnh sai ở ngôn ngữ thứ 7 không được lộ ra sau khi 6 ngôn ngữ đầu đã bị ghi.
    const bad = targets.map((locale) => localPngs(locale, shotsRoot)).filter((item) => item.issues.length);
    if (bad.length) {
      throw new Error(`Kiểm tra cục bộ không đạt, CHƯA ghi gì lên Play:
${bad.map((b) => `  ${b.locale}: ${b.issues.join("; ")}`).join("\n")}`);
    }
  }

  // Cùng tinh thần: ngôn ngữ thiếu listing / metadata sai phải lộ ra TRƯỚC khi commit ngôn ngữ đầu (không phải sau khi vài ngôn ngữ đã lên live).
  if (metadataPlan?.issues?.length) {
    throw new Error(`Metadata không hợp lệ, CHƯA ghi gì lên Play: ${metadataPlan.issues.join("; ")}`);
  }
  if (!(metadataOnly && createListing)) {
    const needListing = metadataOnly ? targets.filter((locale) => locale === metadataPlan?.locale) : targets;
    const probe = await insertEdit();
    try {
      const have = new Set((await listListings(probe.id)).map((item) => item.language));
      const missing = needListing.filter((locale) => !have.has(locale));
      if (missing.length) {
        throw new Error(`Play chưa có listing cho: ${missing.join(", ")} — CHƯA ghi gì lên Play (gõ sai locale, hoặc thêm cờ --create-listing cùng --metadata-only)`);
      }
    } finally {
      await deleteEditBestEffort(probe.id);
    }
  }

  for (const locale of targets) {
    const t0 = Date.now();
    let result;
    try {
      result = await pushLocale(locale, { shotsRoot, metadataPlan, metadataOnly, createListing });
    } catch (error) {
      // Lỗi ngoài try của pushLocale (vd không tạo được edit vì mạng): ghi nhận riêng ngôn ngữ này, các ngôn ngữ khác vẫn chạy
      // và log lượt đẩy vẫn được ghi — trước đây một ngoại lệ làm mất toàn bộ changelog của những ngôn ngữ ĐÃ lên live.
      result = { locale, status: "crashed_before_write", error: summarizeError(error), localCount: null, uploaded: [] };
    }
    summary.locales.push(result);
    console.log(`→ ${locale}: ${result.status} (${Math.round((Date.now() - t0) / 1000)}s)`);
  }

  return summary;
}

function printHumanSummary(summary) {
  console.log(`mode=${summary.mode} package=${summary.packageName}`);
  if (summary.metadataPlan) {
    console.log(
      `metadata ${summary.metadataPlan.locale} planned lengths=${JSON.stringify(summary.metadataPlan.lengths)} issues=${summary.metadataPlan.issues.length}`,
    );
  }
  for (const item of summary.locales) {
    const parts = [
      `locale=${item.locale}`,
      `status=${item.status || "audit"}`,
      `listing=${item.listingExists}`,
      `local=${item.localCount}`,
    ];
    if (item.currentImageCount !== undefined) parts.push(`remote=${item.currentImageCount}`);
    if (item.deletedCount !== null && item.deletedCount !== undefined) parts.push(`deleted=${item.deletedCount}`);
    if (item.uploaded) parts.push(`uploaded=${item.uploaded.length}`);
    if (item.writeEditId) parts.push(`edit=${item.writeEditId}`);
    if (item.verifyEditId) parts.push(`verifyEdit=${item.verifyEditId}`);
    if (item.metadata) parts.push(`metadata=${item.metadata.fieldsUpdated.join(",")}`);
    if (item.error) parts.push(`error=${item.error.message}`);
    if (item.localIssues?.length) parts.push(`localIssues=${item.localIssues.join("; ")}`);
    console.log(parts.join(" "));
  }
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  if (!fs.existsSync(KEY_FILE)) throw new Error(`Missing service account key: ${KEY_FILE}`);

  // Play commit = LIVE ngay. Bộ showcase còn điều CHỜ XÁC NHẬN thì phải có Leader đồng ý bằng lời rồi mới đẩy (--ack-pending).
  if (args.mode === "push" && !args.metadataOnly) {
    const pending = pendingConfirmations();
    if (pending.length) {
      console.warn(`CHỜ XÁC NHẬN (${pending.length}) — các điều sau chưa được Product/đối tác xác nhận:\n${describePending(pending)}`);
      if (!args.ackPending) {
        throw new Error("Chưa đẩy: Play lên live ngay khi commit. Hỏi Leader; khi Leader đồng ý giữ các điều trên thì chạy lại với --ack-pending.");
      }
    }
  }

  const targets = targetLocalesFromArgs(args);
  const metadataPlan = args.metadataLocale
    ? readListingMetadataFromBrief(args.metadataBrief, args.metadataLocale)
    : null;
  if (metadataPlan && !targets.includes(metadataPlan.locale)) {
    throw new Error(`--metadata-locale ${metadataPlan.locale} is not in target locales: ${targets.join(", ")}`);
  }

  const context = { shotsRoot: args.shotsRoot, metadataPlan, metadataOnly: args.metadataOnly, createListing: args.createListing };
  const summary = args.mode === "audit" ? await runAudit(targets, context) : await runPush(targets, context);
  printHumanSummary(summary);
  if (args.mode === "audit") {
    const bad = summary.locales.filter((item) => item.localIssues?.length || item.remoteError);
    if (bad.length) {
      process.exitCode = 1;
      console.error(`AUDIT: ${bad.length}/${summary.locales.length} ngôn ngữ có lỗi cục bộ/từ xa: ${bad.map((item) => item.locale).join(", ")}`);
    }
  }
  if (args.mode === "push") {
    const OK_STATUSES = new Set(["committed_verified", "unchanged_skipped", "skipped_no_metadata_for_locale"]);
    const notOk = summary.locales.filter((item) => !OK_STATUSES.has(item.status));
    if (notOk.length) {
      process.exitCode = 1;
      console.error(`CÓ ${notOk.length}/${summary.locales.length} ngôn ngữ KHÔNG đạt: ${notOk.map((item) => `${item.locale}=${item.status}`).join(", ")}`);
    }
  }
  if (args.logPath && args.mode === "push") {
    // Play KHÔNG có changelog cấp trường qua API và không diff listing, nên file
    // này là nguồn duy nhất trả lời "lượt đó đổi gì" — xem aso-store-push.md mục 2.
    try {
      fs.mkdirSync(path.dirname(args.logPath), { recursive: true });
      fs.writeFileSync(args.logPath, JSON.stringify({ ran_at: new Date().toISOString(), requested_by: process.env.ASO_REQUESTED_BY || null, ...summary }, null, 1), "utf8");
      console.log(`log=${path.relative(REPO_ROOT, args.logPath).split(path.sep).join("/")}`);
    } catch (error) {
      console.error(`KHÔNG ghi được log (${error?.message ?? error}) — bản tóm tắt JSON dưới đây là bản duy nhất:`);
      console.error(JSON.stringify(summary));
      process.exitCode = 3;
    }
  }
  if (args.json) {
    console.log("RESULT_JSON: " + JSON.stringify(summary));
  }
}

main().catch((error) => {
  console.error("PLAY PUSH SCREENSHOTS FAILED");
  if (error instanceof PlayApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error(error.bodyText);
  } else {
    console.error(error?.stack || String(error));
  }
  process.exitCode = 1;
});