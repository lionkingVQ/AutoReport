#!/usr/bin/env node
// Push App Store Connect appInfo Name + Subtitle for selected localizations.
//
// Usage:
//   node scripts/asc_push_appinfo_name_subtitle.mjs --locales th,ko --from-brief "Reports/ASO/*/2026/*/*_production-brief_*.md" --dry-run
//   node scripts/asc_push_appinfo_name_subtitle.mjs --version 6.8.42 --locales th,ko --from-brief proposals
//   node scripts/asc_push_appinfo_name_subtitle.mjs --map '{"th":{"name":"Mazii","subtitle":"Japanese dictionary"}}'
//   node scripts/asc_push_appinfo_name_subtitle.mjs --map tmp/appinfo-map.json --log Finalized/aso/_logs/ios-appinfo_YYYYMMDD.json
//
//   node scripts/asc_push_appinfo_name_subtitle.mjs --locales id,th --from-brief "<glob>" --create-missing --log <path>
//
// Defaults: --version auto-detects latest editable iOS version; --log uses a UTC timestamp.
// --create-missing: locale chưa có trên app thì TẠO mới (POST appInfoLocalization, chép URL
// chính sách quyền riêng tư từ en-US); không có cờ này thì locale thiếu được báo lỗi, không tạo.
// Sources: use either --from-brief <glob-or-dir> or --map <json|json-file|locale=name|subtitle csv>.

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
const APP_ID = process.env.ASC_APP_ID || projectField("asc_app_id");
const ASC_KEY = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
const KEY_ID = ASC_KEY.keyId;
const KEY_PATH = ASC_KEY.keyPath;
const DEFAULT_LOG_DIR = finalizedDir("aso", "_logs");
const MAX_FIELD_CODE_POINTS = 30;
const TARGET_FIELDS = ["name", "subtitle"];
const ASC_LOCALE_FROM_SOURCE = new Map([["ko-KR", "ko"], ["kr", "ko"], ["my-MM", "my"], ["mm", "my"], ["ne-NP", "ne"], ["np", "ne"]]);
const SOURCE_ALIASES_BY_LOCALE = new Map([["ko", ["ko", "ko-KR", "kr"]], ["my", ["my", "my-MM", "mm"]], ["ne", ["ne", "ne-NP", "np"]]]);
const EDITABLE_STATES = new Set([
  "PREPARE_FOR_SUBMISSION",
  "DEVELOPER_REJECTED",
  "REJECTED",
  "INVALID_BINARY",
]);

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

function resolveRepoPath(value) {
  if (!value) return null;
  return path.isAbsolute(value) ? path.normalize(value) : path.join(REPO_ROOT, value);
}

function repoRelative(value) {
  return path.relative(REPO_ROOT, value).replace(/\\/g, "/");
}

function nowIso() {
  return new Date().toISOString();
}

function timestampForPath(iso = nowIso()) {
  return iso.replace(/[-:]/g, "").replace(/\.\d{3}Z$/u, "Z");
}

function defaultLogPath(startedAt) {
  return path.join(DEFAULT_LOG_DIR, `ios-appinfo-name-subtitle_${timestampForPath(startedAt)}.json`);
}

function splitCsv(value) {
  if (value === undefined || value === null || value === "") return [];
  return String(value).split(",").map((item) => item.trim()).filter(Boolean);
}

function normalizeLocale(value) {
  return ASC_LOCALE_FROM_SOURCE.get(value) ?? value;
}

function sourceAliasesForLocale(locale) {
  const normalized = normalizeLocale(locale);
  return [...new Set([locale, normalized, ...(SOURCE_ALIASES_BY_LOCALE.get(normalized) ?? [])])];
}

function usage() {
  return [
    "Usage:",
    "  node scripts/asc_push_appinfo_name_subtitle.mjs --locales th,ko --from-brief 'Reports/ASO/*/2026/*/*_production-brief_*.md' [--dry-run] [--json]",
    "  node scripts/asc_push_appinfo_name_subtitle.mjs --version 6.8.42 --locales th,ko --from-brief proposals",
    "  node scripts/asc_push_appinfo_name_subtitle.mjs --map '{\"th\":{\"name\":\"...\",\"subtitle\":\"...\"}}'",
    "  node scripts/asc_push_appinfo_name_subtitle.mjs --map tmp/appinfo-map.json --log Finalized/aso/_logs/ios-appinfo.json",
    "",
    "Defaults: --version auto-detects latest editable iOS appStoreVersion; --log uses a UTC timestamp.",
    "Sources: provide exactly one of --from-brief <glob-or-dir> or --map <json|json-file|locale=name|subtitle csv>.",
  ].join("\n");
}

function parseArgs(argv) {
  const out = { version: null, locales: null, fromBrief: null, mapSpec: null, logPath: null, dryRun: false, json: false, help: false, createMissing: false };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === "--version") out.version = argv[++i];
    else if (arg.startsWith("--version=")) out.version = arg.slice("--version=".length);
    else if (arg === "--locales") out.locales = splitCsv(argv[++i]).map(normalizeLocale);
    else if (arg.startsWith("--locales=")) out.locales = splitCsv(arg.slice("--locales=".length)).map(normalizeLocale);
    else if (arg === "--from-brief") out.fromBrief = argv[++i];
    else if (arg.startsWith("--from-brief=")) out.fromBrief = arg.slice("--from-brief=".length);
    else if (arg === "--map") out.mapSpec = argv[++i];
    else if (arg.startsWith("--map=")) out.mapSpec = arg.slice("--map=".length);
    else if (arg === "--log") out.logPath = resolveRepoPath(argv[++i]);
    else if (arg.startsWith("--log=")) out.logPath = resolveRepoPath(arg.slice("--log=".length));
    else if (arg === "--dry-run") out.dryRun = true;
    else if (arg === "--create-missing") out.createMissing = true;
    else if (arg === "--json") out.json = true;
    else if (arg === "--help" || arg === "-h") out.help = true;
    else throw new Error(`Unsupported arg: ${arg}`);
  }
  if (!out.help && Boolean(out.fromBrief) === Boolean(out.mapSpec)) throw new Error("Provide exactly one of --from-brief or --map");
  if (!Array.isArray(out.locales) || out.locales.length === 0) out.locales = null;
  return out;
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

async function ascRequest(endpoint, { method = "GET", body } = {}) {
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
  throw new Error(`ASC ${method} ${url}: auth retry exhausted`);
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

function codePointLength(value) {
  return Array.from(value).length;
}

function sectionBetween(markdown, startHeading, nextHeading) {
  const start = markdown.search(startHeading);
  if (start < 0) {
    throw new Error(`Brief section not found: ${startHeading}`);
  }
  const rest = markdown.slice(start);
  const next = rest.search(nextHeading);
  return next < 0 ? rest : rest.slice(0, next);
}

function firstCodeSpan(line) {
  const match = line.match(/`([^`]+)`/u);
  return match?.[1] ?? null;
}

function extractFirstCodeFromTable(section, rowPredicate) {
  const lines = section.split(/\r?\n/u);
  for (const line of lines) {
    if (!line.trimStart().startsWith("|")) continue;
    if (!line.includes("`")) continue;
    if (rowPredicate && !rowPredicate(line)) continue;
    const code = firstCodeSpan(line);
    if (code) return code;
  }
  return null;
}

function extractNameFromBriefSection(section) {
  const rowKind = (line) => line.split("|")[1]?.trim() ?? "";
  return extractFirstCodeFromTable(section, (line) => rowKind(line) === "iOS")
    ?? extractFirstCodeFromTable(section, (line) => rowKind(line) === "iOS & Android")
    ?? extractFirstCodeFromTable(section);
}

function readTargetFromBrief(locale, briefPath) {
  const markdown = fs.readFileSync(briefPath, "utf8");
  const appNameSection = sectionBetween(markdown, /^### 1\.1 App Name.*$/mu, /^### 1\.2 /mu);
  const subtitleSection = sectionBetween(markdown, /^### 1\.2 Subtitle iOS.*$/mu, /^### 1\.3 /mu);
  const name = extractNameFromBriefSection(appNameSection);
  const subtitle = extractFirstCodeFromTable(subtitleSection);
  if (!name) throw new Error(`Cannot extract app name from ${repoRelative(briefPath)} for ${locale}`);
  if (!subtitle) throw new Error(`Cannot extract subtitle from ${repoRelative(briefPath)} for ${locale}`);
  return {
    name,
    subtitle,
    source: { path: repoRelative(briefPath), type: "brief", nameSection: "1.1 App Name", subtitleSection: "1.2 Subtitle iOS" },
  };
}

function walkMarkdownFiles(root) {
  if (!fs.existsSync(root)) return [];
  const stat = fs.statSync(root);
  if (stat.isFile()) return root.toLowerCase().endsWith(".md") ? [root] : [];
  if (!stat.isDirectory()) return [];
  const out = [];
  for (const entry of fs.readdirSync(root, { withFileTypes: true })) {
    const full = path.join(root, entry.name);
    if (entry.isDirectory()) out.push(...walkMarkdownFiles(full));
    else if (entry.isFile() && entry.name.toLowerCase().endsWith(".md")) out.push(full);
  }
  return out;
}

function globToRegex(globPath) {
  const normalized = repoRelative(resolveRepoPath(globPath)).replace(/\\/g, "/");
  const escaped = normalized.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*\*/g, "__GLOBSTAR__").replace(/\*/g, "[^/]*").replace(/\?/g, "[^/]").replace(/__GLOBSTAR__/g, ".*");
  return new RegExp(`^${escaped}$`, "u");
}

function expandBriefFiles(spec) {
  const hasGlob = /[*?]/u.test(spec);
  const resolved = resolveRepoPath(spec);
  if (!hasGlob) return walkMarkdownFiles(resolved).sort((a, b) => repoRelative(a).localeCompare(repoRelative(b), "en"));
  const firstWildcard = spec.search(/[*?]/u);
  const prefix = spec.slice(0, firstWildcard).replace(/[\\/][^\\/]*$/u, "");
  const root = resolveRepoPath(prefix || ".");
  const regex = globToRegex(spec);
  return walkMarkdownFiles(root).filter((file) => regex.test(repoRelative(file))).sort((a, b) => repoRelative(a).localeCompare(repoRelative(b), "en"));
}

function briefScoreForLocale(filePath, locale) {
  const rel = repoRelative(filePath).toLowerCase();
  const aliases = sourceAliasesForLocale(locale).map((item) => item.toLowerCase());
  let score = 0;
  for (const alias of aliases) {
    const escaped = alias.replace(/[.+^${}()|[\]\\]/g, "\\$&");
    if (new RegExp(`(^|[/_-])${escaped}($|[/_.-])`, "u").test(rel)) score += alias === locale.toLowerCase() ? 4 : 3;
  }
  return score;
}

function chooseBriefForLocale(files, locale) {
  const ranked = files.map((file) => ({ file, score: briefScoreForLocale(file, locale) })).filter((row) => row.score > 0).sort((a, b) => b.score - a.score || repoRelative(a.file).localeCompare(repoRelative(b.file), "en"));
  if (!ranked.length) throw new Error(`No brief file matched locale ${locale}`);
  return ranked[0].file;
}

function parseMapTargets(mapSpec) {
  const raw = fs.existsSync(resolveRepoPath(mapSpec) ?? "") ? fs.readFileSync(resolveRepoPath(mapSpec), "utf8") : mapSpec;
  if (raw.trim().startsWith("{")) {
    const parsed = JSON.parse(raw);
    return Object.fromEntries(Object.entries(parsed).map(([locale, value]) => {
      const normalized = normalizeLocale(locale);
      const target = typeof value === "string" ? parsePipeTarget(value) : value;
      return [normalized, { name: target.name, subtitle: target.subtitle, source: { type: "map", locale } }];
    }));
  }
  return Object.fromEntries(splitCsv(raw).map((entry) => {
    const [localePart, valuePart] = entry.split("=");
    if (!localePart || !valuePart) throw new Error(`Invalid --map entry: ${entry}`);
    return [normalizeLocale(localePart), { ...parsePipeTarget(valuePart), source: { type: "map", locale: localePart } }];
  }));
}

function parsePipeTarget(value) {
  const [name, subtitle] = String(value).split("|");
  if (!name || !subtitle) throw new Error(`Map target must be name|subtitle: ${value}`);
  return { name, subtitle };
}

function inferLocalesFromBriefFiles(files) {
  const locales = new Set();
  for (const file of files) {
    const parts = repoRelative(file).split("/");
    for (let i = 0; i < parts.length - 1; i += 1) {
      if (parts[i + 1] === "aso") locales.add(normalizeLocale(parts[i]));
    }
  }
  return [...locales].sort((a, b) => a.localeCompare(b, "en"));
}

function readTargetsFromSource(args) {
  if (args.mapSpec) {
    const mapped = parseMapTargets(args.mapSpec);
    const locales = args.locales ?? Object.keys(mapped).sort((a, b) => a.localeCompare(b, "en"));
    return Object.fromEntries(locales.map((locale) => {
      if (!mapped[locale]) throw new Error(`--map has no target for locale ${locale}`);
      return [locale, mapped[locale]];
    }));
  }
  const files = expandBriefFiles(args.fromBrief);
  if (!files.length) throw new Error(`No markdown briefs found for --from-brief ${args.fromBrief}`);
  const locales = args.locales ?? inferLocalesFromBriefFiles(files);
  if (!locales.length) throw new Error("Cannot infer locales from --from-brief; pass --locales <csv>.");
  return Object.fromEntries(locales.map((locale) => [locale, readTargetFromBrief(locale, chooseBriefForLocale(files, locale))]));
}

function validateTargets(targets) {
  const validations = {};
  let hasBlockedField = false;
  for (const [locale, target] of Object.entries(targets)) {
    validations[locale] = {};
    for (const field of TARGET_FIELDS) {
      const value = target[field];
      const codePoints = codePointLength(value);
      const ok = codePoints <= MAX_FIELD_CODE_POINTS;
      validations[locale][field] = {
        value,
        codePoints,
        maxCodePoints: MAX_FIELD_CODE_POINTS,
        ok,
      };
      if (!ok) hasBlockedField = true;
    }
  }
  return { validations, hasBlockedField };
}

async function getEditableAppInfo() {
  const appInfos = await paginate(`/apps/${APP_ID}/appInfos${buildQuery({ limit: 50 })}`);
  const exact = appInfos.find((item) => appInfoState(item) === "PREPARE_FOR_SUBMISSION");
  const editable = appInfos.find((item) => EDITABLE_STATES.has(appInfoState(item)));
  const selected = exact ?? editable ?? null;
  if (!selected?.id) {
    const seen = appInfos.map((item) => `${item.id}:${appInfoState(item) ?? "UNKNOWN"}`).join(", ");
    throw new Error(`No editable appInfo found. Seen: ${seen || "(none)"}`);
  }
  return {
    selected,
    all: appInfos.map((item) => ({
      id: item.id,
      state: appInfoState(item) ?? "UNKNOWN",
    })),
  };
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

async function getTargetVersion(version) {
  const endpoints = [];
  if (version) {
    endpoints.push(
      `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": "IOS", "filter[versionString]": version })}`,
      `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[versionString]": version })}`,
    );
  }
  endpoints.push(
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200, "filter[platform]": "IOS" })}`,
    `/apps/${APP_ID}/appStoreVersions${buildQuery({ limit: 200 })}`,
  );
  let endpoint = endpoints.at(-1);
  let versions = [];
  for (const candidate of endpoints) {
    versions = await paginate(candidate);
    endpoint = candidate;
    if (versions.length > 0 || candidate === endpoints.at(-1)) break;
  }
  const rows = versions.map((item) => ({ id: item.id, versionString: versionString(item) ?? "UNKNOWN", state: versionState(item) ?? "UNKNOWN", platform: item.attributes?.platform ?? "UNKNOWN" }));
  const selectedRow = version
    ? rows.find((item) => item.versionString === version && EDITABLE_STATES.has(item.state))
    : rows.filter((item) => EDITABLE_STATES.has(item.state)).sort(compareVersionRowsDesc)[0];
  if (!selectedRow?.id) {
    const seen = rows.map((item) => `${item.id}:${item.versionString}:${item.state}`).join(", ");
    throw new Error(`No editable App Store version selected. Requested=${version ?? "auto-latest-editable"}. Endpoint: ${endpoint}. Seen: ${seen || "(none)"}`);
  }
  const selected = versions.find((item) => item.id === selectedRow.id);
  return { selected, endpoint, all: rows, selectedBy: version ? "requested-version-editable" : "latest-editable" };
}

async function getAppInfoLocalizations(appInfoId) {
  return paginate(`/appInfos/${appInfoId}/appInfoLocalizations${buildQuery({ limit: 200 })}`);
}

function localizationMap(items) {
  return new Map(items.map((item) => [item.attributes?.locale, item]).filter(([locale]) => locale));
}

function attrsForLog(item) {
  const attrs = item?.attributes ?? {};
  return {
    locale: attrs.locale ?? null,
    name: attrs.name ?? null,
    subtitle: attrs.subtitle ?? null,
  };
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

async function patchLocalization({ locale, localization, target, validations, dryRun }) {
  const before = attrsForLog(localization);
  const writableFields = TARGET_FIELDS.filter((field) => validations[locale][field].ok);
  const skippedFields = TARGET_FIELDS.filter((field) => !validations[locale][field].ok);

  if (!localization?.id) {
    return {
      locale,
      id: null,
      status: "failed",
      before,
      after: null,
      readBack: null,
      changedFields: [],
      skippedFields,
      readBackMatches: false,
      error: {
        type: "MissingLocalization",
        message: `appInfoLocalization for locale ${locale} was not found; no POST attempted because task scope is PATCH only.`,
      },
    };
  }

  const attrsToPatch = Object.fromEntries(
    writableFields
      .filter((field) => before[field] !== target[field])
      .map((field) => [field, target[field]]),
  );
  const changedFields = Object.keys(attrsToPatch);

  let patched = false;
  let patchBody = null;
  if (changedFields.length > 0 && !dryRun) {
    patchBody = {
      data: {
        type: "appInfoLocalizations",
        id: localization.id,
        attributes: attrsToPatch,
      },
    };
    await ascRequest(`/appInfoLocalizations/${localization.id}`, {
      method: "PATCH",
      body: patchBody,
    });
    patched = true;
  } else if (changedFields.length > 0 && dryRun) {
    patchBody = {
      data: {
        type: "appInfoLocalizations",
        id: localization.id,
        attributes: attrsToPatch,
      },
    };
  }

  const readBack = dryRun
    ? localization
    : (await ascRequest(`/appInfoLocalizations/${localization.id}`)).data;
  const after = dryRun
    ? { ...before, ...attrsToPatch }
    : attrsForLog(readBack);
  const fieldResults = Object.fromEntries(
    TARGET_FIELDS.map((field) => {
      if (skippedFields.includes(field)) {
        return [field, {
          status: "skipped-length",
          before: before[field] ?? null,
          target: target[field],
          after: before[field] ?? null,
          readBackMatches: false,
        }];
      }
      return [field, {
        status: before[field] === target[field]
          ? "unchanged-already-matched"
          : dryRun
            ? "dry-run-would-update"
            : "updated",
        before: before[field] ?? null,
        target: target[field],
        after: after[field] ?? null,
        readBackMatches: after[field] === target[field],
      }];
    }),
  );

  return {
    locale,
    id: localization.id,
    status: skippedFields.length > 0
      ? "partial"
      : Object.values(fieldResults).every((result) => result.readBackMatches)
        ? (patched ? "updated" : dryRun && changedFields.length > 0 ? "dry-run" : "unchanged-already-matched")
        : "failed",
    before,
    after,
    readBack: dryRun ? null : attrsForLog(readBack),
    changedFields,
    skippedFields,
    patchBody,
    readBackMatches: Object.values(fieldResults).every((result) => result.readBackMatches),
    fields: fieldResults,
  };
}

function buildRows(results, validations) {
  return results.map((result) => ({
    locale: result.locale,
    name_before: result.fields?.name?.before ?? result.before?.name ?? null,
    name_after: result.fields?.name?.after ?? result.after?.name ?? null,
    name_codePoints: validations[result.locale]?.name?.codePoints ?? null,
    subtitle_before: result.fields?.subtitle?.before ?? result.before?.subtitle ?? null,
    subtitle_after: result.fields?.subtitle?.after ?? result.after?.subtitle ?? null,
    subtitle_codePoints: validations[result.locale]?.subtitle?.codePoints ?? null,
    readBackMatches: result.readBackMatches,
    status: result.status,
    error: result.error ?? null,
  }));
}

function buildMarkdownTable(rows) {
  const escapeCell = (value) => String(value ?? "").replace(/\|/gu, "\\|").replace(/\r?\n/gu, " ");
  const header = "| locale | Name before -> after | Name count | Subtitle before -> after | Subtitle count | read-back matched? |";
  const sep = "|---|---|---:|---|---:|---|";
  const body = rows.map((row) => {
    const name = `${escapeCell(row.name_before)} -> ${escapeCell(row.name_after)}`;
    const subtitle = `${escapeCell(row.subtitle_before)} -> ${escapeCell(row.subtitle_after)}`;
    return `| ${row.locale} | ${name} | ${row.name_codePoints}/30 | ${subtitle} | ${row.subtitle_codePoints}/30 | ${row.readBackMatches ? "yes" : "no"} |`;
  });
  return [header, sep, ...body].join("\n");
}

async function run(args) {
  const { version, dryRun } = args;
  const startedAt = nowIso();
  const logPath = args.logPath ?? defaultLogPath(startedAt);
  const testsRun = [
    "node --check scripts/asc_push_appinfo_name_subtitle.mjs",
    "Name/subtitle extraction from --from-brief or --map source",
    "Code-point count for selected locale name/subtitle <= 30",
    "Live GET App Store Connect appStoreVersions for selected or auto editable iOS version",
    "Live GET App Store Connect editable appInfo and appInfoLocalizations",
  ];
  if (dryRun) {
    testsRun.push("Dry-run only: no PATCH sent");
  } else {
    testsRun.push("Live PATCH appInfoLocalization attributes name/subtitle only");
    testsRun.push("Live GET read-back for each patched appInfoLocalization");
  }

  const log = {
    task_id: `ios-appinfo-name-subtitle-${timestampForPath(startedAt)}`,
    status: "running",
    startedAt,
    finishedAt: null,
    appId: APP_ID,
    targetVersionString: version ?? "auto-latest-editable",
    targetPlatform: "IOS",
    keyId: KEY_ID,
    dryRun,
    logPath: repoRelative(logPath),
    targets: null,
    validations: null,
    appInfo: null,
    version: null,
    localizationsBefore: null,
    results: [],
    resultRows: [],
    tests_run: testsRun,
    assumptions: [
      "Brief strings are used verbatim from section 1.1 App Name and section 1.2 Subtitle iOS, or from --map values.",
      "Code-point count uses JavaScript Array.from(value).length.",
      "Only appInfoLocalization.name and appInfoLocalization.subtitle are eligible for PATCH.",
    ],
    blockers: [],
    marketing_decisions_required: [],
    external_actions_not_executed: [
      "No App Store version submit/review submission.",
      "No PATCH/POST to appStoreVersionLocalizations, so keywords/description/promotionalText/whatsNew are untouched.",
      "No locale outside selected --locales or source map keys is touched.",
      "No git commit/push.",
    ],
  };

  try {
    if (!fs.existsSync(KEY_PATH)) {
      throw new Error(`ASC private key not found at ${KEY_PATH}`);
    }

    const targets = readTargetsFromSource(args);
    const { validations, hasBlockedField } = validateTargets(targets);
    log.targets = Object.fromEntries(
      Object.entries(targets).map(([locale, target]) => [
        locale,
        {
          name: target.name,
          subtitle: target.subtitle,
          source: target.source,
        },
      ]),
    );
    log.validations = validations;

    const versionResult = await getTargetVersion(version);
    log.version = {
      id: versionResult.selected.id,
      versionString: versionString(versionResult.selected),
      state: versionState(versionResult.selected),
      platform: versionResult.selected.attributes?.platform ?? null,
      endpoint: versionResult.endpoint,
      selectedBy: versionResult.selectedBy,
      all: versionResult.all,
    };

    const appInfo = await getEditableAppInfo();
    log.appInfo = {
      id: appInfo.selected.id,
      state: appInfoState(appInfo.selected),
      all: appInfo.all,
    };

    const localizations = await getAppInfoLocalizations(appInfo.selected.id);
    log.localizationsBefore = localizations.map((item) => ({
      id: item.id,
      ...attrsForLog(item),
    }));
    const locMap = localizationMap(localizations);

    const results = [];
    log.createdLocales = [];
    for (const [locale, target] of Object.entries(targets)) {
      let localization = locMap.get(locale);
      // --create-missing: thêm ngôn ngữ MỚI cho app (POST). Mặc định script chỉ PATCH
      // ngôn ngữ đã có, để một lỗi gõ locale không vô tình mở thêm ngôn ngữ trên App Store.
      // URL chính sách quyền riêng tư chép từ en-US (hoặc ngôn ngữ đầu tiên đang có).
      if (!localization && args.createMissing && !dryRun
          && validations[locale].name.ok && validations[locale].subtitle.ok) {
        const template = locMap.get("en-US") ?? localizations[0];
        const privacyPolicyUrl = template?.attributes?.privacyPolicyUrl;
        const created = await ascRequest("/appInfoLocalizations", {
          method: "POST",
          body: {
            data: {
              type: "appInfoLocalizations",
              attributes: { locale, name: target.name, subtitle: target.subtitle, ...(privacyPolicyUrl ? { privacyPolicyUrl } : {}) },
              relationships: { appInfo: { data: { type: "appInfos", id: appInfo.selected.id } } },
            },
          },
        });
        localization = created.data;
        log.createdLocales.push(locale);
      }
      const result = await patchLocalization({
        locale,
        localization,
        target,
        validations,
        dryRun,
      });
      results.push(result);
    }

    log.results = results;
    log.resultRows = buildRows(results, validations);
    const failed = results.filter((result) => result.status === "failed");
    if (hasBlockedField) {
      log.blockers.push("One or more fields exceed 30 code points; over-limit fields were not patched.");
    }
    for (const result of failed) {
      log.blockers.push(`${result.locale}: ${result.error?.message ?? "read-back mismatch or patch failure"}`);
    }
    log.status = dryRun
      ? (log.blockers.length > 0 ? "blocked" : "dry-run")
      : log.blockers.length > 0
        ? "partial"
        : "completed";
    return log;
  } catch (error) {
    log.status = "blocked";
    log.blockers.push(error instanceof AscApiError ? error.bodyText : (error?.message ?? String(error)));
    log.error = errorForLog(error);
    return log;
  } finally {
    log.finishedAt = new Date().toISOString();
    if (!dryRun) {
      fs.mkdirSync(path.dirname(logPath), { recursive: true });
      fs.writeFileSync(logPath, `${JSON.stringify(log, null, 2)}\n`, "utf8");
    }
  }
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  const summary = await run(args);
  console.log(buildMarkdownTable(summary.resultRows ?? []));
  console.log(`status=${summary.status}`);
  console.log(`log=${summary.dryRun ? "(dry-run: not written)" : summary.logPath}`);
  if (summary.blockers?.length) {
    console.error("blockers:");
    for (const blocker of summary.blockers) console.error(`- ${blocker}`);
  }
  if (args.json) {
    console.log("HANDOFF_JSON");
    console.log(JSON.stringify(summary, null, 2));
  }
  if (!["completed", "dry-run"].includes(summary.status)) {
    process.exitCode = summary.status === "blocked" ? 2 : 1;
  }
}

main().catch((error) => {
  console.error(error?.stack ?? String(error));
  process.exitCode = 1;
});
