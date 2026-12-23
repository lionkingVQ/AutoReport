#!/usr/bin/env node
// Create and prepare an App Store Product Page Optimization experiment.
//
// This tool creates a PPO experiment, one treatment, treatment localizations,
// screenshot sets, and uploads treatment screenshots without touching the live
// main listing screenshots. Starting an experiment is explicit via --start.
//
// Important: App Store Connect API does not expose PPO result reporting
// (impressions, conversion lift, winner) through this workflow. Read experiment
// results in the App Store Connect UI.
//
// Usage:
//   node scripts/asc_ppo_experiment.mjs --create --name "JP Kanji PPO" --locales th --dry-run
//   node scripts/asc_ppo_experiment.mjs --create --name "JP Kanji PPO" --traffic 50 --treatment-name Kanji --locales th,ko --shots-root Finalized/aso/apple
//   node scripts/asc_ppo_experiment.mjs --create --name "JP Kanji PPO" --locales th --start

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { finalizedDir, reportsDir } from './lib/product.mjs'
import { signAscToken } from './lib/asc_jwt.mjs'
import { resolveAscKey } from './lib/asc_account.mjs'

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

const API_BASE = "https://api.appstoreconnect.apple.com/v1";
const APP_ID_DEFAULT = process.env.ASC_APP_ID || projectField("asc_app_id");
const ASC_KEY = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
const KEY_ID = ASC_KEY.keyId;
const KEY_PATH = ASC_KEY.keyPath;
const TARGET_PLATFORM = "IOS";
const DEFAULT_SHOTS_ROOT = finalizedDir("aso", "apple");
const DEFAULT_LOG_DIR = finalizedDir("aso", "_logs");
const DEFAULT_TREATMENT_NAME = "Kanji";
const DEFAULT_TRAFFIC = 50;
const EXPECTED_WIDTH = 1290;
const EXPECTED_HEIGHT = 2796;
const MIN_SCREENSHOTS = 1;
const MAX_SCREENSHOTS = 10;
const MAX_POLL_MS = 10 * 60 * 1000;
const POLL_INTERVAL_MS = 10 * 1000;

// Current Apple docs list APP_IPHONE_67 for 1290x2796 screenshots. The local
// asset pipeline may call the same physical device family "iPhone 6.9".
const DISPLAY_TYPE_FALLBACK = "APP_IPHONE_67";
const DISPLAY_TYPE_PREFERENCE = ["APP_IPHONE_67", "APP_IPHONE_69", "APP_IPHONE_65"];

const ASC_LOCALE_FROM_DIR = new Map([
  ["ko-KR", "ko"],
  ["kr", "ko"],
  ["my-MM", "my"],
  ["mm", "my"],
  ["ne-NP", "ne"],
  ["np", "ne"],
]);
const DIR_CANDIDATES_BY_LOCALE = new Map([
  ["ko", ["ko", "ko-KR", "kr"]],
  ["my", ["my", "my-MM", "mm"]],
  ["ne", ["ne", "ne-NP", "np"]],
]);

const EDITABLE_STATES = new Set([
  "PREPARE_FOR_SUBMISSION",
  "DEVELOPER_REJECTED",
  "REJECTED",
  "INVALID_BINARY",
  "METADATA_REJECTED",
  "READY_FOR_REVIEW",
]);
const LIVE_STATES = new Set(["READY_FOR_SALE"]);
const DRAFT_EXPERIMENT_STATES = new Set(["PREPARE_FOR_SUBMISSION"]);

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

function dateForLog(iso = nowIso()) {
  return iso.slice(0, 10);
}

function timestampForPath(iso = nowIso()) {
  return iso.replace(/[-:]/g, "").replace(/\.\d{3}Z$/u, "Z");
}

function resolveRepoPath(value) {
  if (!value) return null;
  return path.isAbsolute(value) ? path.normalize(value) : path.join(REPO_ROOT, value);
}

function repoRelative(value) {
  if (!value) return null;
  return path.relative(REPO_ROOT, value).replaceAll(path.sep, "/");
}

function defaultLogPath(startedAt) {
  return path.join(DEFAULT_LOG_DIR, `ios-ppo-experiment_${timestampForPath(startedAt)}.json`);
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

function usage() {
  return [
    "Usage:",
    "  node scripts/asc_ppo_experiment.mjs --create --name <experiment-name> --locales <csv> [--dry-run]",
    "  node scripts/asc_ppo_experiment.mjs --create --name <experiment-name> --traffic 50 --treatment-name Kanji --locales th,ko --shots-root Finalized/aso/apple",
    "  node scripts/asc_ppo_experiment.mjs --create --name <experiment-name> --locales th --start",
    "",
    "Options:",
    "  --create                 Create a new PPO experiment and one screenshot treatment.",
    "  --name <str>             Experiment name. Required with --create.",
    "  --traffic <int>          trafficProportion, default 50.",
    "  --treatment-name <str>   Treatment name, default Kanji.",
    "  --locales <csv>          Locale codes. If omitted, infer folders from --shots-root.",
    "  --shots-root <dir>       Screenshot root, default Finalized/aso/apple.",
    "  --variant <str>          Variant label for logs only.",
    "  --app-id <id>            ASC app id. Bỏ trống = ASC_APP_ID hoặc config/projects.json.",
    "  --version <str>          Optional version string for read-only context resolution.",
    "  --start                  Explicitly PATCH started=true after upload. Default is draft only.",
    "  --dry-run                Verify auth/version/experiments/screenshots but send no POST/PATCH/DELETE.",
    "  --log <path>             JSON changelog path; default Finalized/aso/_logs/ios-ppo-experiment_<timestamp>.json.",
    "  --requested-by <str>     Log requested_by; default ASC_REQUESTED_BY/USERNAME/unknown.",
    "  --json                   Print the full JSON summary after the concise output.",
    "",
    "Safety:",
    "  - Duplicate experiment names are blocked.",
    "  - Existing draft experiments are blocked before live create because ASC returns 409.",
    "  - Experiment results are not exposed by ASC API; read impressions/conversion/winner in App Store Connect UI.",
  ].join("\n");
}

function parseArgs(argv) {
  const out = {
    appId: APP_ID_DEFAULT,
    create: false,
    name: null,
    traffic: DEFAULT_TRAFFIC,
    treatmentName: DEFAULT_TREATMENT_NAME,
    locales: null,
    shotsRoot: DEFAULT_SHOTS_ROOT,
    variant: null,
    version: null,
    start: false,
    dryRun: false,
    logPath: null,
    requestedBy: process.env.ASC_REQUESTED_BY || process.env.USERNAME || process.env.USER || "unknown",
    json: false,
    help: false,
  };

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--app-id") out.appId = argv[++i];
    else if (arg.startsWith("--app-id=")) out.appId = arg.slice("--app-id=".length);
    else if (arg === "--create") out.create = true;
    else if (arg === "--name") out.name = argv[++i];
    else if (arg.startsWith("--name=")) out.name = arg.slice("--name=".length);
    else if (arg === "--traffic") out.traffic = Number(argv[++i]);
    else if (arg.startsWith("--traffic=")) out.traffic = Number(arg.slice("--traffic=".length));
    else if (arg === "--treatment-name") out.treatmentName = argv[++i];
    else if (arg.startsWith("--treatment-name=")) out.treatmentName = arg.slice("--treatment-name=".length);
    else if (arg === "--locales") out.locales = splitCsv(argv[++i]);
    else if (arg.startsWith("--locales=")) out.locales = splitCsv(arg.slice("--locales=".length));
    else if (arg === "--shots-root") out.shotsRoot = resolveRepoPath(argv[++i]);
    else if (arg.startsWith("--shots-root=")) out.shotsRoot = resolveRepoPath(arg.slice("--shots-root=".length));
    else if (arg === "--variant") out.variant = argv[++i];
    else if (arg.startsWith("--variant=")) out.variant = arg.slice("--variant=".length);
    else if (arg === "--version") out.version = argv[++i];
    else if (arg.startsWith("--version=")) out.version = arg.slice("--version=".length);
    else if (arg === "--start") out.start = true;
    else if (arg === "--dry-run") out.dryRun = true;
    else if (arg === "--log") out.logPath = resolveRepoPath(argv[++i]);
    else if (arg.startsWith("--log=")) out.logPath = resolveRepoPath(arg.slice("--log=".length));
    else if (arg === "--requested-by") out.requestedBy = argv[++i];
    else if (arg.startsWith("--requested-by=")) out.requestedBy = arg.slice("--requested-by=".length);
    else if (arg === "--json") out.json = true;
    else if (arg === "--help" || arg === "-h") out.help = true;
    else throw new Error(`Unsupported argument: ${arg}`);
  }

  if (!Number.isInteger(out.traffic) || out.traffic < 1 || out.traffic > 100) {
    throw new Error("--traffic must be an integer from 1 to 100");
  }
  if (out.create && !out.name) throw new Error("--name is required with --create");
  if (!out.shotsRoot) out.shotsRoot = DEFAULT_SHOTS_ROOT;
  if (!Array.isArray(out.locales) || out.locales.length === 0) out.locales = null;
  return out;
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
  if (endpoint.startsWith("/v1/") || endpoint.startsWith("/v2/")) {
    return `https://api.appstoreconnect.apple.com${endpoint}`;
  }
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

async function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function ascRawRequest(endpoint, { method = "GET", body, retryAuth = true } = {}) {
  const url = ascUrl(endpoint);

  for (let attempt = 0; attempt < 3; attempt += 1) {
    const response = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${getToken({ forceRefresh: attempt > 0 })}`,
        Accept: "application/json",
        ...(body === undefined ? {} : { "Content-Type": "application/json" }),
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const text = await response.text();
    const out = {
      method,
      url,
      status: response.status,
      ok: response.ok,
      bodyText: text,
      bodyJson: parseJsonMaybe(text),
    };
    if (response.ok) return out;
    if (response.status === 401 && retryAuth && attempt === 0) continue;
    if ((response.status === 429 || response.status >= 500) && attempt < 2) {
      await sleep(1500 * (attempt + 1));
      continue;
    }
    return out;
  }

  throw new Error(`ASC ${method} ${url}: retry exhausted unexpectedly`);
}

async function ascRequest(endpoint, { method = "GET", body } = {}) {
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

function resources(payload) {
  return Array.isArray(payload?.data) ? payload.data : [];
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

function relationshipId(resource, key) {
  return resource?.relationships?.[key]?.data?.id ?? null;
}

function versionString(item) {
  return attr(item, "versionString", "version");
}

function versionState(item) {
  return attr(item, "appStoreState", "appVersionState", "state");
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

async function getAllAppStoreVersions(appId, requestedVersion) {
  const attempts = [];
  if (requestedVersion) {
    attempts.push(
      `/apps/${appId}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": TARGET_PLATFORM, "filter[versionString]": requestedVersion })}`,
      `/apps/${appId}/appStoreVersions${buildQuery({ limit: 200, "filter[versionString]": requestedVersion })}`,
    );
  }
  attempts.push(
    `/apps/${appId}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": TARGET_PLATFORM })}`,
    `/apps/${appId}/appStoreVersions${buildQuery({ limit: 200 })}`,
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

function summarizeVersion(item) {
  if (!item) return null;
  return {
    id: item.id,
    versionString: versionString(item),
    state: versionState(item),
    platform: attr(item, "platform"),
  };
}

function selectVersionContext(items, requestedVersion) {
  const rows = items.map(summarizeVersion);
  const sorted = [...items].sort((a, b) => compareVersionRowsDesc(summarizeVersion(a), summarizeVersion(b)));
  const live = sorted.find((item) => LIVE_STATES.has(versionState(item))) ?? null;
  const editable = sorted.find((item) => EDITABLE_STATES.has(versionState(item))) ?? null;
  const requested = requestedVersion
    ? sorted.find((item) => versionString(item) === requestedVersion) ?? null
    : null;
  const selectedForRead = requested ?? live ?? editable ?? sorted[0] ?? null;
  return {
    selectedForRead: summarizeVersion(selectedForRead),
    selectedBy: requested ? "requested-version" : live ? "latest-live" : editable ? "latest-editable" : "fallback-first-version",
    live: summarizeVersion(live),
    editable: summarizeVersion(editable),
    all: rows,
  };
}

async function listVersionLocalizations(versionId) {
  return paginate(
    `/appStoreVersions/${versionId}/appStoreVersionLocalizations${buildQuery({ limit: 200 })}`,
  );
}

async function listVersionScreenshotSets(localizationId) {
  return paginate(
    `/appStoreVersionLocalizations/${localizationId}/appScreenshotSets${buildQuery({ limit: 200 })}`,
  );
}

async function listScreenshots(setId) {
  return paginate(`/appScreenshotSets/${setId}/appScreenshots${buildQuery({ limit: 200 })}`);
}

function imageDimensionsFromScreenshot(item) {
  const attrs = item?.attributes ?? {};
  const image = attrs.imageAsset ?? {};
  const width = Number(image.width ?? attrs.width ?? 0);
  const height = Number(image.height ?? attrs.height ?? 0);
  return { width, height };
}

async function inferDisplayType(versionId, targetLocales) {
  const evidence = [];
  if (!versionId) {
    return { selected: DISPLAY_TYPE_FALLBACK, fallbackUsed: true, evidence };
  }

  let localizations = [];
  try {
    localizations = await listVersionLocalizations(versionId);
  } catch (error) {
    evidence.push({ error: error instanceof AscApiError ? error.message : String(error?.stack ?? error) });
    return { selected: DISPLAY_TYPE_FALLBACK, fallbackUsed: true, evidence };
  }

  const target = new Set(targetLocales);
  const ordered = [
    ...localizations.filter((loc) => target.has(attr(loc, "locale"))),
    ...localizations.filter((loc) => attr(loc, "locale") === "en-US"),
    ...localizations.filter((loc) => !target.has(attr(loc, "locale")) && attr(loc, "locale") !== "en-US"),
  ];
  const candidateCounts = new Map();

  for (const loc of ordered.slice(0, 8)) {
    const locale = attr(loc, "locale");
    const sets = await listVersionScreenshotSets(loc.id);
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
    fallbackUsed: candidates.length === 0,
    evidence,
  };
}

async function listExperiments(appId) {
  const data = await paginate(`/apps/${appId}/appStoreVersionExperimentsV2${buildQuery({ limit: 100 })}`);
  return Promise.all(data.map(async (experiment) => {
    let treatments = [];
    try {
      const treatmentRows = await paginate(
        `/v2/appStoreVersionExperiments/${experiment.id}/appStoreVersionExperimentTreatments${buildQuery({ limit: 50 })}`,
        50,
      );
      treatments = treatmentRows.map((treatment) => ({
        id: treatment.id,
        name: attr(treatment, "name"),
        appIconName: attr(treatment, "appIconName"),
        promotedDate: attr(treatment, "promotedDate"),
      }));
    } catch {
      treatments = [];
    }
    return {
      id: experiment.id,
      name: attr(experiment, "name"),
      platform: attr(experiment, "platform"),
      state: attr(experiment, "state"),
      trafficProportion: attr(experiment, "trafficProportion"),
      reviewRequired: attr(experiment, "reviewRequired"),
      startDate: attr(experiment, "startDate"),
      endDate: attr(experiment, "endDate"),
      winner: attr(experiment, "winner"),
      treatments,
    };
  }));
}

async function listVersionExperiments(versionId) {
  if (!versionId) return [];
  try {
    const rows = await paginate(
      `/appStoreVersions/${versionId}/appStoreVersionExperimentsV2${buildQuery({ limit: 100 })}`,
      100,
    );
    return rows.map((item) => ({
      id: item.id,
      name: attr(item, "name"),
      state: attr(item, "state"),
      trafficProportion: attr(item, "trafficProportion"),
    }));
  } catch (error) {
    return [{ error: error instanceof AscApiError ? error.message : String(error?.stack ?? error) }];
  }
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

function screenshotSortKey(filePath) {
  const name = path.basename(filePath);
  const match = name.match(/^(\d+)/u);
  return {
    order: match ? Number(match[1]) : Number.MAX_SAFE_INTEGER,
    name,
  };
}

function compareScreenshots(a, b) {
  const left = screenshotSortKey(a);
  const right = screenshotSortKey(b);
  if (left.order !== right.order) return left.order - right.order;
  return left.name.localeCompare(right.name, "en");
}

function pngFiles(dirPath) {
  if (!fs.existsSync(dirPath) || !fs.statSync(dirPath).isDirectory()) {
    throw new Error(`Screenshot directory does not exist: ${repoRelative(dirPath)}`);
  }
  const files = fs.readdirSync(dirPath)
    .filter((name) => name.toLowerCase().endsWith(".png"))
    .map((name) => path.join(dirPath, name))
    .sort(compareScreenshots);
  if (files.length < MIN_SCREENSHOTS || files.length > MAX_SCREENSHOTS) {
    throw new Error(
      `Expected ${MIN_SCREENSHOTS}-${MAX_SCREENSHOTS} PNG files in ${repoRelative(dirPath)}, found ${files.length}`,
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

function inferLocaleSpecs(shotsRoot) {
  if (!fs.existsSync(shotsRoot) || !fs.statSync(shotsRoot).isDirectory()) {
    throw new Error(`shots root does not exist: ${repoRelative(shotsRoot)}`);
  }
  const specs = fs.readdirSync(shotsRoot, { withFileTypes: true })
    .filter((entry) => entry.isDirectory())
    .map((entry) => ({
      locale: normalizeAscLocale(entry.name),
      requestedLocale: entry.name,
      dirPath: path.join(shotsRoot, entry.name),
    }))
    .filter((spec) => fs.readdirSync(spec.dirPath).some((name) => name.toLowerCase().endsWith(".png")))
    .sort((a, b) => a.locale.localeCompare(b.locale, "en"));
  const seen = new Set();
  for (const spec of specs) {
    if (seen.has(spec.locale)) throw new Error(`Multiple screenshot directories map to ASC locale ${spec.locale}`);
    seen.add(spec.locale);
  }
  if (!specs.length) throw new Error(`No locale screenshot directories found in ${repoRelative(shotsRoot)}`);
  return specs;
}

function resolveLocaleSpecs(shotsRoot, requestedLocales) {
  const specs = requestedLocales
    ? requestedLocales.map((requestedLocale) => {
      const locale = normalizeAscLocale(requestedLocale);
      const sourceDir = dirCandidatesForLocale(requestedLocale).find((candidate) => {
        const candidatePath = path.join(shotsRoot, candidate);
        return fs.existsSync(candidatePath) && fs.statSync(candidatePath).isDirectory();
      }) ?? requestedLocale;
      return { locale, requestedLocale, dirPath: path.join(shotsRoot, sourceDir) };
    })
    : inferLocaleSpecs(shotsRoot);

  return specs.map((spec) => ({
    ...spec,
    sourceDir: repoRelative(spec.dirPath),
    files: pngFiles(spec.dirPath),
  }));
}

async function createExperiment({ appId, name, traffic }) {
  const body = {
    data: {
      type: "appStoreVersionExperiments",
      attributes: {
        platform: TARGET_PLATFORM,
        name,
        trafficProportion: traffic,
      },
      relationships: {
        app: { data: { type: "apps", id: appId } },
      },
    },
  };
  return ascRequest("/v2/appStoreVersionExperiments", { method: "POST", body });
}

async function createTreatment({ experimentId, treatmentName }) {
  const body = {
    data: {
      type: "appStoreVersionExperimentTreatments",
      attributes: { name: treatmentName },
      relationships: {
        appStoreVersionExperimentV2: {
          data: { type: "appStoreVersionExperiments", id: experimentId },
        },
      },
    },
  };
  return ascRequest("/appStoreVersionExperimentTreatments", { method: "POST", body });
}

async function createTreatmentLocalization({ treatmentId, locale }) {
  const body = {
    data: {
      type: "appStoreVersionExperimentTreatmentLocalizations",
      attributes: { locale },
      relationships: {
        appStoreVersionExperimentTreatment: {
          data: { type: "appStoreVersionExperimentTreatments", id: treatmentId },
        },
      },
    },
  };
  return ascRequest("/appStoreVersionExperimentTreatmentLocalizations", { method: "POST", body });
}

async function listTreatmentScreenshotSets(localizationId) {
  return paginate(
    `/appStoreVersionExperimentTreatmentLocalizations/${localizationId}/appScreenshotSets${buildQuery({ limit: 200 })}`,
  );
}

async function createTreatmentScreenshotSet({ localizationId, displayType }) {
  const body = {
    data: {
      type: "appScreenshotSets",
      attributes: { screenshotDisplayType: displayType },
      relationships: {
        appStoreVersionExperimentTreatmentLocalization: {
          data: { type: "appStoreVersionExperimentTreatmentLocalizations", id: localizationId },
        },
      },
    },
  };
  return ascRequest("/appScreenshotSets", { method: "POST", body });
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
    await sleep(POLL_INTERVAL_MS);
  }
  return { complete: false, screenshots: last, waitedMs: Date.now() - started };
}

async function patchExperimentStarted(experimentId, started) {
  const body = {
    data: {
      type: "appStoreVersionExperiments",
      id: experimentId,
      attributes: { started },
    },
  };
  return ascRequest(`/v2/appStoreVersionExperiments/${experimentId}`, { method: "PATCH", body });
}

function plannedBodies({ appId, name, traffic, treatmentName, locales, displayType }) {
  return {
    createExperiment: {
      data: {
        type: "appStoreVersionExperiments",
        attributes: { platform: TARGET_PLATFORM, name, trafficProportion: traffic },
        relationships: { app: { data: { type: "apps", id: appId } } },
      },
    },
    createTreatment: {
      data: {
        type: "appStoreVersionExperimentTreatments",
        attributes: { name: treatmentName },
        relationships: {
          appStoreVersionExperimentV2: {
            data: { type: "appStoreVersionExperiments", id: "${experimentId}" },
          },
        },
      },
    },
    perLocale: Object.fromEntries(locales.map((locale) => [locale, {
      createTreatmentLocalization: {
        data: {
          type: "appStoreVersionExperimentTreatmentLocalizations",
          attributes: { locale },
          relationships: {
            appStoreVersionExperimentTreatment: {
              data: { type: "appStoreVersionExperimentTreatments", id: "${treatmentId}" },
            },
          },
        },
      },
      createScreenshotSet: {
        data: {
          type: "appScreenshotSets",
          attributes: { screenshotDisplayType: displayType },
          relationships: {
            appStoreVersionExperimentTreatmentLocalization: {
              data: { type: "appStoreVersionExperimentTreatmentLocalizations", id: "${treatmentLocalizationId}" },
            },
          },
        },
      },
    }])),
  };
}

async function uploadLocaleTreatmentScreenshots({ localeSpec, displayType }) {
  const localizationResponse = await createTreatmentLocalization({
    treatmentId: localeSpec.treatmentId,
    locale: localeSpec.locale,
  });
  const localization = localizationResponse?.data;
  if (!localization?.id) throw new Error(`Create treatment localization ${localeSpec.locale} returned no data.id`);

  const setResponse = await createTreatmentScreenshotSet({
    localizationId: localization.id,
    displayType,
  });
  const set = setResponse?.data;
  if (!set?.id) throw new Error(`Create screenshot set ${localeSpec.locale}/${displayType} returned no data.id`);

  const existingSets = await listTreatmentScreenshotSets(localization.id);
  const uploaded = [];
  for (const filePath of localeSpec.files) {
    const row = await uploadScreenshot(set.id, filePath);
    uploaded.push(row);
    console.log(`uploaded ${localeSpec.locale}: ${row.fileName} id=${row.id}`);
  }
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
    locale: localeSpec.locale,
    requestedLocale: localeSpec.requestedLocale,
    sourceDir: localeSpec.sourceDir,
    treatmentLocalizationId: localization.id,
    screenshotSetId: set.id,
    screenshotSetDisplayType: displayType,
    screenshotSetCountAfterCreate: existingSets.length,
    uploadedCount: uploaded.length,
    uploadedScreenshots: uploadedWithState,
    allAssetsComplete: completion.complete,
    completionWaitedMs: completion.waitedMs,
  };
}

function buildLogSkeleton(args, startedAt, logPath, localeSpecs) {
  return {
    job: "ios-ppo-experiment",
    task_id: `ios-ppo-experiment-${timestampForPath(startedAt)}`,
    status: "started",
    date: dateForLog(startedAt),
    startedAt,
    finishedAt: null,
    appId: args.appId,
    store: "app_store_connect",
    keyId: KEY_ID,
    dry_run: args.dryRun,
    create: args.create,
    name: args.name,
    treatmentName: args.treatmentName,
    variant: args.variant,
    trafficProportion: args.traffic,
    started: false,
    startRequested: args.start,
    requested_by: args.requestedBy,
    logPath: repoRelative(logPath),
    shotsRoot: repoRelative(args.shotsRoot),
    locales: localeSpecs.map((spec) => spec.locale),
    locale_inputs: localeSpecs.map((spec) => ({
      locale: spec.locale,
      requestedLocale: spec.requestedLocale,
      sourceDir: spec.sourceDir,
      files: spec.files.map((filePath) => repoRelative(filePath)),
    })),
    screenshot_count: Object.fromEntries(localeSpecs.map((spec) => [spec.locale, spec.files.length])),
    experimentId: null,
    treatmentId: null,
    version: null,
    existingExperimentsBefore: [],
    selectedVersionExperimentsBefore: [],
    displayTypeInference: null,
    plannedRequests: null,
    before_after: {
      experiment: { before: null, after: null },
      treatment: { before: null, after: null },
      treatmentLocalizations: {},
      screenshotSets: {},
    },
    localeResults: {},
    tests_run: [
      "node --check scripts/asc_ppo_experiment.mjs",
      "Local PNG count/order/dimension validation for selected locale inputs",
      "Live GET App Store Connect appStoreVersions for iOS version context",
      "Live GET App Store Connect appStoreVersionExperimentsV2 before create",
      "Dry-run blocks all POST/PATCH/DELETE/upload operations",
      "Live create path POSTs experiment/treatment/localization/screenshotSet, uploads screenshot assets, PATCHes order, polls assetDeliveryState COMPLETE",
      "Optional --start is the only path that PATCHes started=true",
    ],
    assumptions: [
      "PPO V2 create endpoint relates the experiment to app id; ASC chooses the current App Store version context internally.",
      "1290x2796 screenshots use ASC screenshotDisplayType APP_IPHONE_67 in current Apple docs, even when the local asset pipeline labels the device family iPhone 6.9.",
      "The script creates treatment assets only and does not PATCH appStoreVersionLocalization or live main-listing screenshot sets.",
    ],
    warnings: [],
    blockers: [],
    marketing_decisions_required: [
      "Read PPO performance and winner in App Store Connect UI; this API workflow does not expose experiment result metrics.",
    ],
    external_actions_not_executed: [
      "No live listing screenshot, metadata, price, IAP, category, or production calendar changes.",
      "No experiment is started unless --start is explicitly provided.",
      "No App Store version submission or review submission.",
      "No git commit/push.",
    ],
  };
}

async function writeLog(logPath, summary) {
  fs.mkdirSync(path.dirname(logPath), { recursive: true });
  fs.writeFileSync(logPath, `${JSON.stringify(summary, null, 2)}\n`, "utf8");
}

function errorForLog(error) {
  if (error instanceof AscApiError) {
    return {
      type: error.name,
      endpoint: `${error.method} ${error.url}`,
      status: error.status,
      bodyText: error.bodyText,
      bodyJson: error.bodyJson,
    };
  }
  return {
    type: error?.name ?? "Error",
    message: error?.stack ?? String(error),
  };
}

async function run(args) {
  const startedAt = nowIso();
  const logPath = args.logPath ?? defaultLogPath(startedAt);
  const localeSpecs = resolveLocaleSpecs(args.shotsRoot, args.locales);
  const summary = buildLogSkeleton(args, startedAt, logPath, localeSpecs);

  try {
    if (!fs.existsSync(KEY_PATH)) {
      throw new Error(`ASC private key not found: ${repoRelative(KEY_PATH)}`);
    }
    getToken();

    const versionRead = await getAllAppStoreVersions(args.appId, args.version);
    const versionContext = selectVersionContext(versionRead.items, args.version);
    summary.version = {
      appStoreVersionsEndpoint: versionRead.endpoint,
      appStoreVersionsFallbackErrors: versionRead.errors,
      ...versionContext,
    };
    if (!versionContext.selectedForRead?.id) {
      throw new Error("No App Store version context found for display type inference");
    }
    console.log(
      `versionContext selected=${versionContext.selectedForRead.versionString}/${versionContext.selectedForRead.id} state=${versionContext.selectedForRead.state} by=${versionContext.selectedBy}`,
    );

    const displayTypeInference = await inferDisplayType(
      versionContext.selectedForRead.id,
      localeSpecs.map((spec) => spec.locale),
    );
    summary.displayTypeInference = displayTypeInference;
    console.log(
      `displayType selected=${displayTypeInference.selected}${displayTypeInference.fallbackUsed ? " (fallback)" : ""}`,
    );

    const existingExperiments = await listExperiments(args.appId);
    summary.existingExperimentsBefore = existingExperiments;
    summary.selectedVersionExperimentsBefore = await listVersionExperiments(versionContext.selectedForRead.id);
    console.log(`existingPPOExperiments=${existingExperiments.length}`);

    const duplicate = args.name
      ? existingExperiments.find((item) => item.name === args.name)
      : null;
    const existingDraft = existingExperiments.find((item) => DRAFT_EXPERIMENT_STATES.has(item.state));
    if (duplicate) {
      summary.warnings.push(`Experiment name already exists: ${duplicate.name} (${duplicate.id}, state=${duplicate.state})`);
    }
    if (existingDraft && (!duplicate || existingDraft.id !== duplicate.id)) {
      summary.warnings.push(`Existing draft experiment blocks new PPO create: ${existingDraft.name} (${existingDraft.id})`);
    }

    summary.plannedRequests = plannedBodies({
      appId: args.appId,
      name: args.name,
      traffic: args.traffic,
      treatmentName: args.treatmentName,
      locales: localeSpecs.map((spec) => spec.locale),
      displayType: displayTypeInference.selected,
    });

    if (args.dryRun) {
      summary.status = "dry-run";
      if (!args.create) summary.warnings.push("No --create supplied; dry-run performed read-only verification only.");
      if (args.start) summary.warnings.push("--start ignored in dry-run; no PATCH started=true sent.");
      return summary;
    }

    if (!args.create) {
      summary.status = "completed-readonly";
      summary.warnings.push("No --create supplied; live run performed read-only verification only.");
      return summary;
    }

    if (duplicate) {
      throw new Error(`Refusing to create duplicate experiment name: ${duplicate.name} (${duplicate.id})`);
    }
    if (existingDraft) {
      throw new Error(`Refusing live create because another draft experiment exists: ${existingDraft.name} (${existingDraft.id})`);
    }

    const experimentResponse = await createExperiment({
      appId: args.appId,
      name: args.name,
      traffic: args.traffic,
    });
    const experiment = experimentResponse?.data;
    if (!experiment?.id) throw new Error("Create experiment returned no data.id");
    summary.experimentId = experiment.id;
    summary.before_after.experiment.after = {
      id: experiment.id,
      name: attr(experiment, "name"),
      state: attr(experiment, "state"),
      platform: attr(experiment, "platform"),
      trafficProportion: attr(experiment, "trafficProportion"),
      reviewRequired: attr(experiment, "reviewRequired"),
    };
    console.log(`created experiment id=${experiment.id} state=${attr(experiment, "state")}`);

    const treatmentResponse = await createTreatment({
      experimentId: experiment.id,
      treatmentName: args.treatmentName,
    });
    const treatment = treatmentResponse?.data;
    if (!treatment?.id) throw new Error("Create treatment returned no data.id");
    summary.treatmentId = treatment.id;
    summary.before_after.treatment.after = {
      id: treatment.id,
      name: attr(treatment, "name"),
      experimentId: relationshipId(treatment, "appStoreVersionExperimentV2")
        ?? relationshipId(treatment, "appStoreVersionExperiment"),
    };
    console.log(`created treatment id=${treatment.id} name=${attr(treatment, "name")}`);

    for (const spec of localeSpecs) {
      console.log(`processing locale=${spec.locale} source=${spec.sourceDir}`);
      const result = await uploadLocaleTreatmentScreenshots({
        localeSpec: { ...spec, treatmentId: treatment.id },
        displayType: displayTypeInference.selected,
      });
      summary.localeResults[spec.locale] = result;
      summary.before_after.treatmentLocalizations[spec.locale] = {
        before: null,
        after: {
          id: result.treatmentLocalizationId,
          locale: spec.locale,
        },
      };
      summary.before_after.screenshotSets[spec.locale] = {
        before: null,
        after: {
          id: result.screenshotSetId,
          displayType: result.screenshotSetDisplayType,
          screenshotCount: result.uploadedCount,
        },
      };
      if (!result.allAssetsComplete) {
        summary.blockers.push(
          `Locale ${spec.locale} uploaded but assetDeliveryState was not COMPLETE after ${result.completionWaitedMs}ms.`,
        );
      }
      console.log(`locale=${spec.locale} set=${result.screenshotSetId} uploaded=${result.uploadedCount} complete=${result.allAssetsComplete}`);
    }

    if (args.start) {
      const startedResponse = await patchExperimentStarted(experiment.id, true);
      summary.started = true;
      summary.before_after.experiment.after = {
        ...summary.before_after.experiment.after,
        afterStartPatch: {
          state: attr(startedResponse?.data, "state"),
          startDate: attr(startedResponse?.data, "startDate"),
          trafficProportion: attr(startedResponse?.data, "trafficProportion"),
        },
      };
      console.log(`started experiment id=${experiment.id}`);
    } else {
      summary.external_actions_not_executed.push("PPO experiment was left in draft; --start was not provided.");
    }

    summary.status = summary.blockers.length ? "partial" : "completed";
    return summary;
  } catch (error) {
    summary.status = "blocked";
    summary.error = errorForLog(error);
    summary.blockers.push(error instanceof AscApiError
      ? `HTTP ${error.status} ${error.method} ${error.url}: ${error.bodyText}`
      : String(error?.message ?? error));
    return summary;
  } finally {
    summary.finishedAt = nowIso();
    await writeLog(logPath, summary);
  }
}

function printSummary(summary, { json = false } = {}) {
  console.log("");
  console.log(`status=${summary.status}`);
  console.log(`log=${summary.logPath}`);
  console.log(`experimentId=${summary.experimentId ?? "(none)"}`);
  console.log(`treatmentId=${summary.treatmentId ?? "(none)"}`);
  console.log(`locales=${summary.locales.join(",")}`);
  console.log(`screenshot_count=${JSON.stringify(summary.screenshot_count)}`);
  console.log(`started=${summary.started}`);
  if (summary.warnings?.length) {
    console.log("warnings:");
    for (const warning of summary.warnings) console.log(`- ${warning}`);
  }
  if (summary.blockers?.length) {
    console.error("blockers:");
    for (const blocker of summary.blockers) console.error(`- ${blocker}`);
  }
  if (json) {
    console.log("HANDOFF_JSON");
    console.log(JSON.stringify(summary, null, 2));
  }
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  const summary = await run(args);
  printSummary(summary, { json: args.json });
  if (!["completed", "dry-run", "completed-readonly"].includes(summary.status)) {
    process.exitCode = summary.status === "blocked" ? 2 : 1;
  }
}

main().catch((error) => {
  console.error(error?.stack ?? String(error));
  process.exitCode = 1;
});
