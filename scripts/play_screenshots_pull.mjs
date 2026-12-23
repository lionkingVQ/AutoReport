#!/usr/bin/env node
// Pull current live Google Play screenshots through an edit session.
//
// Read-only listing/image flow:
//   edits.insert -> edits.listings.list -> edits.images.list
// No listing/image update, delete, upload, or edit commit is performed.

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { googleAuthShim } from "./lib/google_sa_token.mjs";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

const GoogleAuth = googleAuthShim;  // ký RS256 bằng node:crypto — xem scripts/lib/google_sa_token.mjs

const PACKAGE_NAME = process.env.PLAY_PACKAGE_NAME || projectField("play_package");
const KEY_FILE_RAW = process.env.GOOGLE_SERVICE_ACCOUNT_KEY || "config/svc-handy-platform.json";
const KEY_FILE = path.isAbsolute(KEY_FILE_RAW) ? KEY_FILE_RAW : path.join(REPO_ROOT, KEY_FILE_RAW);
const API_BASE = "https://androidpublisher.googleapis.com/androidpublisher/v3";
const SCOPES = ["https://www.googleapis.com/auth/androidpublisher"];
import { productInfoDir } from "./lib/product.mjs";
// Ảnh listing đang live là ASSET CỦA SẢN PHẨM → đi qua bộ giải phạm vi, không trỏ cứng.
const OUTPUT_ROOT = productInfoDir("aso-screenshots-live-play");
const IMAGE_TYPES = ["phoneScreenshots", "sevenInchScreenshots", "tenInchScreenshots"];

const auth = new GoogleAuth({ keyFile: KEY_FILE, scopes: SCOPES });
let authClient = null;

function relativePath(filePath) {
  return path.relative(REPO_ROOT, filePath).replaceAll(path.sep, "/");
}

function safePart(value, fallback) {
  const text = String(value ?? "").trim() || fallback;
  return text.replace(/[<>:"/\\|?*\x00-\x1f]+/g, "_").replace(/\s+/g, " ").replace(/[. ]+$/g, "").slice(0, 160) || fallback;
}

async function getToken() {
  if (!authClient) authClient = await auth.getClient();
  const res = await authClient.getAccessToken();
  if (!res.token) throw new Error("Could not get an access token from the service account.");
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
  }
}

async function playRequest(endpoint, { method = "GET", body } = {}) {
  const url = `${API_BASE}${endpoint}`;
  let lastErr = null;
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
      await new Promise((resolve) => setTimeout(resolve, 1000 * (attempt + 1)));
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

async function listListings(editId) {
  const data = await playRequest(`/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings`);
  return Array.isArray(data.listings) ? data.listings : [];
}

async function listImages(editId, locale, imageType) {
  const endpoint = `/applications/${pkg()}/edits/${encodeURIComponent(editId)}/listings/${encodeURIComponent(locale)}/${encodeURIComponent(imageType)}`;
  const data = await playRequest(endpoint);
  return Array.isArray(data.images) ? data.images : [];
}

async function downloadImage(url, outPath, { force = false } = {}) {
  if (fs.existsSync(outPath) && fs.statSync(outPath).size > 0 && !force) {
    return { status: "exists", contentType: "" };
  }
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  let lastError = "";
  for (let attempt = 0; attempt < 3; attempt += 1) {
    try {
      const res = await fetch(url, { headers: { "User-Agent": "mazii-play-screenshot-puller/1.0" } });
      const arrayBuffer = await res.arrayBuffer();
      if (!res.ok) {
        lastError = `HTTP ${res.status}: ${Buffer.from(arrayBuffer).toString("utf8", 0, 300)}`;
        await new Promise((resolve) => setTimeout(resolve, 1000 * (attempt + 1)));
        continue;
      }
      fs.writeFileSync(outPath, Buffer.from(arrayBuffer));
      return { status: "downloaded", contentType: res.headers.get("content-type") ?? "" };
    } catch (error) {
      lastError = String(error?.stack ?? error);
      await new Promise((resolve) => setTimeout(resolve, 1000 * (attempt + 1)));
    }
  }
  return { status: `failed: ${lastError}`, contentType: "" };
}

function writeJsonAtomic(filePath, data) {
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  const tmp = `${filePath}.tmp`;
  fs.writeFileSync(tmp, `${JSON.stringify(data, null, 2)}\n`, "utf8");
  fs.renameSync(tmp, filePath);
}

function parseArgs(argv) {
  const args = { force: false, dryRun: false };
  for (const arg of argv) {
    if (arg === "--force") args.force = true;
    else if (arg === "--dry-run") args.dryRun = true;
    else if (arg === "--help" || arg === "-h") args.help = true;
    else throw new Error(`Unsupported argument: ${arg}`);
  }
  return args;
}

function usage() {
  return [
    "Usage: node scripts/play_screenshots_pull.mjs [--force] [--dry-run]",
    "",
    "Pulls current Google Play listing screenshots into <gốc sản phẩm>/product-info/aso-screenshots-live-play.",
    "The script opens an edit session to read live listing images and does not commit it.",
  ].join("\n");
}

async function pull({ force = false, dryRun = false } = {}) {
  if (!fs.existsSync(KEY_FILE)) {
    throw new Error(`Service account key not found at ${KEY_FILE}`);
  }

  const edit = await insertEdit();
  console.log(`Play edit session opened for read: id=${edit.id} expiry=${edit.expiryTimeSeconds ?? ""}`);
  const listings = await listListings(edit.id);
  const locales = listings.map((listing) => listing.language).filter(Boolean);

  const manifest = {
    generatedAt: new Date().toISOString(),
    packageName: PACKAGE_NAME,
    editId: edit.id,
    editExpiryTimeSeconds: edit.expiryTimeSeconds ?? null,
    outputRoot: relativePath(OUTPUT_ROOT),
    locales,
    imageTypes: IMAGE_TYPES,
    groups: {},
    groupCount: 0,
    screenshotCount: 0,
    availableCount: 0,
    failedCount: 0,
    filePattern: "products/<MÃ>/product-info/aso-screenshots-live-play/{locale}/{imageType}/{position:02d}.png",
    errors: [],
  };

  for (const locale of locales) {
    console.log(`Play locale ${locale}`);
    manifest.groups[locale] = {};
    for (const imageType of IMAGE_TYPES) {
      let images = [];
      try {
        images = await listImages(edit.id, locale, imageType);
      } catch (error) {
        const detail = error instanceof PlayApiError ? `HTTP ${error.status}: ${error.bodyText}` : String(error?.stack ?? error);
        manifest.errors.push({ locale, imageType, error: detail });
        manifest.groups[locale][imageType] = 0;
        console.error(`  ${imageType}: failed ${detail}`);
        continue;
      }

      manifest.groups[locale][imageType] = images.length;
      for (const [index, image] of images.entries()) {
        const position = index + 1;
        const outPath = path.join(OUTPUT_ROOT, safePart(locale, "locale"), safePart(imageType, "imageType"), `${String(position).padStart(2, "0")}.png`);
        let result = { status: "dry-run", contentType: "" };
        if (!image.url) {
          result = { status: "failed: missing image.url", contentType: "" };
        } else if (!dryRun) {
          result = await downloadImage(image.url, outPath, { force });
        }
        if (!["downloaded", "exists", "dry-run"].includes(result.status)) {
          manifest.failedCount += 1;
          manifest.errors.push({ locale, imageType, position, imageId: image.id ?? "", error: result.status });
        } else {
          manifest.availableCount += 1;
        }
      }
      manifest.screenshotCount += images.length;
      console.log(`  ${imageType}: ${images.length} screenshots`);
    }
  }
  manifest.groupCount = Object.values(manifest.groups).reduce((sum, byType) => sum + Object.keys(byType).length, 0);

  if (!dryRun) {
    writeJsonAtomic(path.join(OUTPUT_ROOT, "manifest.json"), manifest);
  }
  return manifest;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }
  const manifest = await pull(args);
  console.log(
    [
      "Play screenshots pull:",
      `package=${manifest.packageName}`,
      `locales=${manifest.locales.length}`,
      `groups=${manifest.groupCount}`,
      `screenshots=${manifest.screenshotCount}`,
      `errors=${manifest.errors.length}`,
      `manifest=${relativePath(path.join(OUTPUT_ROOT, "manifest.json"))}`,
    ].join(" "),
  );
}

main().catch((error) => {
  console.error("\nPLAY SCREENSHOTS PULL FAILED");
  if (error instanceof PlayApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body:");
    console.error(error.bodyText);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
