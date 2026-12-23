#!/usr/bin/env node
// Revert JP Google Play phoneScreenshots positions 2/3 only.
//
// Scope:
//   package com.mazii.dictionary, locale ja-JP, image type phoneScreenshots.
//
// Default mode is inspect-only. --apply opens a fresh edit, verifies the full
// known wrong-swapped order [1,3,2,6,4,5,7,8], stages current live full-size
// originals via =s0 URLs, then deleteall + reuploads the same eight images as
// [1,2,3,6,4,5,7,8]. Positions 1 and 4-8 stay in their current order.

import crypto from "node:crypto";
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
const UPLOAD_BASE = "https://androidpublisher.googleapis.com/upload/androidpublisher/v3";
const SCOPES = ["https://www.googleapis.com/auth/androidpublisher"];
const STAGING_PARENT = path.join(REPO_ROOT, "tmp", "play-jp-screenshots-revert23");

const MARKET = "JP";
const LOCALE = "ja-JP";
const IMAGE_TYPE = "phoneScreenshots";
const SCREENSHOT_COUNT = 8;

const EXPECTED_OLD_SHA1 = [
  "91430ce6d84dc687831dbf8cde327add1225edbb",
  "029209cc2637cebd80bbdd06fffe0e55c1c7f46a",
  "a09b41b72a15a03652eb28396bec740a905db29f",
  "5fa8e5d043df6e13b4413c4c003be521db28c834",
  "ddbd2f94320637053a744bf8625acb5f7aaf87d1",
  "4fb5fbc3db04499e2dde4fea81c2af13120de293",
  "43a2ac737dc7441035a9d36e7175f3c80811e87c",
  "01e2e4b39eabc54555d7a624d59b7f0a50591f3d",
];

const WRONG_SWAPPED_ORDER = [1, 3, 2, 6, 4, 5, 7, 8];
const TARGET_ORDER = [1, 2, 3, 6, 4, 5, 7, 8];
const WRONG_SWAPPED_SHA1 = shaOrderForOldOrder(WRONG_SWAPPED_ORDER);
const TARGET_SHA1 = shaOrderForOldOrder(TARGET_ORDER);

const CONTENT_LABEL_BY_SHA1 = new Map([
  ["029209cc2637cebd80bbdd06fffe0e55c1c7f46a", "JP source 02"],
  ["a09b41b72a15a03652eb28396bec740a905db29f", "JP source 03"],
]);

const auth = new GoogleAuth({ keyFile: KEY_FILE, scopes: SCOPES });
let authClient = null;

function rel(filePath) {
  return path.relative(REPO_ROOT, filePath).replaceAll(path.sep, "/");
}

function pad2(value) {
  return String(value).padStart(2, "0");
}

function bufferHash(buffer, algorithm) {
  return crypto.createHash(algorithm).update(buffer).digest("hex").toLowerCase();
}

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function arraysEqual(left, right) {
  return left.length === right.length && left.every((value, index) => value === right[index]);
}

function shaOrderForOldOrder(order) {
  return order.map((oldPosition) => EXPECTED_OLD_SHA1[oldPosition - 1]);
}

function oldPositionForSha1(sha1) {
  const index = EXPECTED_OLD_SHA1.indexOf(String(sha1 || "").toLowerCase());
  return index >= 0 ? index + 1 : null;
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

async function playRequest(endpoint, { method = "GET", body, tries = 3 } = {}) {
  const url = `${API_BASE}${endpoint}`;
  let lastErr = null;
  for (let attempt = 0; attempt < tries; attempt += 1) {
    const token = await getToken();
    const res = await fetch(url, {
      method,
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const text = await res.text();
    if (res.ok) return text ? JSON.parse(text) : {};

    const err = new PlayApiError(method, url, res.status, text);
    if ([429, 500, 502, 503, 504].includes(res.status) && attempt < tries - 1) {
      lastErr = err;
      await sleep(1000 * (attempt + 1));
      continue;
    }
    throw err;
  }
  throw lastErr;
}

async function playUpload(endpoint, filePath, contentType = "image/png") {
  const url = `${UPLOAD_BASE}${endpoint}?uploadType=media`;
  const token = await getToken();
  const body = fs.readFileSync(filePath);
  const res = await fetch(url, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": contentType,
      "Content-Length": String(body.length),
    },
    body,
  });
  const text = await res.text();
  if (res.ok) return text ? JSON.parse(text) : {};
  throw new PlayApiError("POST", url, res.status, text);
}

const pkg = () => encodeURIComponent(PACKAGE_NAME);
const enc = (value) => encodeURIComponent(value);

async function insertEdit() {
  return playRequest(`/applications/${pkg()}/edits`, { method: "POST", body: {} });
}

async function deleteEditBestEffort(editId) {
  if (!editId) return;
  try {
    await playRequest(`/applications/${pkg()}/edits/${enc(editId)}`, { method: "DELETE" });
  } catch {
    // Best-effort cleanup only. Uncommitted edits expire automatically.
  }
}

async function listImages(editId) {
  const endpoint = `/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`;
  const data = await playRequest(endpoint);
  return Array.isArray(data.images) ? data.images : [];
}

async function deleteAllImages(editId) {
  const endpoint = `/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`;
  return playRequest(endpoint, { method: "DELETE" });
}

async function uploadImage(editId, row) {
  const endpoint = `/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`;
  const data = await playUpload(endpoint, row.uploadPath, row.contentType || "image/png");
  return data.image ?? data;
}

async function commitEdit(editId) {
  return playRequest(`/applications/${pkg()}/edits/${enc(editId)}:commit`, { method: "POST", body: {} });
}

function imageValue(image, field) {
  const value = image?.[field];
  return typeof value === "string" ? value.toLowerCase() : "";
}

function originalImageUrl(url) {
  if (!url) throw new Error("Missing image URL from Play images.list");
  const hashIndex = url.indexOf("#");
  const beforeHash = hashIndex >= 0 ? url.slice(0, hashIndex) : url;
  const hash = hashIndex >= 0 ? url.slice(hashIndex) : "";
  const queryIndex = beforeHash.indexOf("?");
  const beforeQuery = queryIndex >= 0 ? beforeHash.slice(0, queryIndex) : beforeHash;
  const query = queryIndex >= 0 ? beforeHash.slice(queryIndex) : "";
  const withoutTransform = beforeQuery.replace(/=[^/?#]*$/, "");
  return `${withoutTransform}=s0${query}${hash}`;
}

function buildState(images, editId) {
  const rows = images.map((image, index) => {
    const sha1 = imageValue(image, "sha1");
    return {
      position: index + 1,
      oldPosition: oldPositionForSha1(sha1),
      id: image?.id ?? "",
      sha1,
      sha256: imageValue(image, "sha256"),
    };
  });
  const sha1Order = rows.map((row) => row.sha1);
  const oldPositions = rows.map((row) => row.oldPosition);
  return {
    platform: "Play",
    market: MARKET,
    locale: LOCALE,
    imageType: IMAGE_TYPE,
    packageName: PACKAGE_NAME,
    editId,
    rows,
    oldPositions,
    sha1Order,
    matchesWrongSwapped: arraysEqual(sha1Order, WRONG_SWAPPED_SHA1),
    matchesTarget: arraysEqual(sha1Order, TARGET_SHA1),
    wrongSwappedOrder: WRONG_SWAPPED_ORDER,
    targetOrder: TARGET_ORDER,
  };
}

function printState(state, label) {
  console.log(`\nPlay ${label}: package=${PACKAGE_NAME} locale=${LOCALE} imageType=${IMAGE_TYPE} edit=${state.editId}`);
  console.log(`  current old-position order: ${JSON.stringify(state.oldPositions)}`);
  console.log(`  wrong-swapped guard order: ${JSON.stringify(state.wrongSwappedOrder)}`);
  console.log(`  target order: ${JSON.stringify(state.targetOrder)}`);
  console.log(`  matches wrong-swapped guard: ${state.matchesWrongSwapped}`);
  console.log(`  matches target: ${state.matchesTarget}`);
  console.log("  current live images:");
  for (const row of state.rows) {
    const oldLabel = row.oldPosition ? `old${row.oldPosition}` : "old?";
    const contentLabel = CONTENT_LABEL_BY_SHA1.get(row.sha1);
    const suffix = contentLabel ? ` content=${contentLabel}` : "";
    console.log(`    pos${pad2(row.position)}: ${oldLabel} id=${row.id} sha1=${row.sha1}${suffix}`);
  }
}

async function inspectFresh(label) {
  let edit = null;
  try {
    edit = await insertEdit();
    const images = await listImages(edit.id);
    if (images.length !== SCREENSHOT_COUNT) {
      throw new Error(`Expected ${SCREENSHOT_COUNT} ${IMAGE_TYPE} for ${LOCALE}, observed ${images.length}`);
    }
    const state = buildState(images, edit.id);
    printState(state, label);
    return { state, images };
  } finally {
    if (edit?.id) await deleteEditBestEffort(edit.id);
  }
}

async function downloadLiveOriginal(sourceImage, outPath) {
  const url = originalImageUrl(sourceImage?.url);
  const res = await fetch(url, { headers: { "User-Agent": "mazii-play-jp-screenshot-revert23/1.0" } });
  const arrayBuffer = await res.arrayBuffer();
  const buffer = Buffer.from(arrayBuffer);
  if (!res.ok) {
    throw new Error(`Download live original failed: HTTP ${res.status}: ${buffer.toString("utf8", 0, 300)}`);
  }

  const contentType = res.headers.get("content-type") || "image/png";
  const sha1 = bufferHash(buffer, "sha1");
  const sha256 = bufferHash(buffer, "sha256");
  const expectedSha1 = imageValue(sourceImage, "sha1");
  const expectedSha256 = imageValue(sourceImage, "sha256");
  if (expectedSha1 && sha1 !== expectedSha1) {
    throw new Error(`Downloaded live original sha1 mismatch: expected=${expectedSha1} observed=${sha1}`);
  }
  if (expectedSha256 && sha256 !== expectedSha256) {
    throw new Error(`Downloaded live original sha256 mismatch: expected=${expectedSha256} observed=${sha256}`);
  }

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, buffer);
  return { uploadPath: outPath, contentType, bytes: buffer.length, sha1, sha256, originalUrl: url };
}

async function stageCurrentImages(images, stagingRoot) {
  const stagedRows = [];
  for (const [index, sourceImage] of images.entries()) {
    const currentPosition = index + 1;
    const outPath = path.join(stagingRoot, `${pad2(currentPosition)}.png`);
    const staged = await downloadLiveOriginal(sourceImage, outPath);
    stagedRows.push({
      currentPosition,
      oldPosition: oldPositionForSha1(staged.sha1),
      sourceId: sourceImage?.id ?? "",
      ...staged,
      stagedRelativePath: rel(outPath),
    });
    console.log(
      `    staged current pos${pad2(currentPosition)} old${stagedRows.at(-1).oldPosition ?? "?"} -> ` +
        `${rel(outPath)} bytes=${staged.bytes} sha1=${staged.sha1}`,
    );
  }
  return stagedRows;
}

function targetRowsFromCurrent(stagedRows) {
  const corrected = stagedRows.slice();
  corrected[1] = stagedRows[2];
  corrected[2] = stagedRows[1];
  const observed = corrected.map((row) => row.sha1);
  if (!arraysEqual(observed, TARGET_SHA1)) {
    throw new Error(
      `Refusing Play upload: swapping current positions 2/3 does not produce target JP order. ` +
        `observed=${JSON.stringify(observed)} expected=${JSON.stringify(TARGET_SHA1)}`,
    );
  }
  return corrected.map((row, index) => ({ ...row, newPosition: index + 1 }));
}

function verifyListedShaOrder(label, images, expectedRows) {
  const observed = images.map((image) => imageValue(image, "sha1"));
  const expected = expectedRows.map((row) => row.sha1);
  if (!arraysEqual(observed, expected)) {
    throw new Error(`${label} verify failed: expected sha1=${JSON.stringify(expected)} observed=${JSON.stringify(observed)}`);
  }
}

function cleanupStaging(stagingRoot) {
  if (!stagingRoot) return;
  const resolvedRoot = path.resolve(stagingRoot);
  const resolvedParent = path.resolve(STAGING_PARENT);
  if (resolvedRoot === resolvedParent || !resolvedRoot.startsWith(`${resolvedParent}${path.sep}`)) {
    throw new Error(`Refusing to cleanup unexpected staging path: ${stagingRoot}`);
  }
  fs.rmSync(resolvedRoot, { recursive: true, force: true });
}

async function verifyFreshExpected(label, expectedRows) {
  const { state, images } = await inspectFresh(label);
  verifyListedShaOrder(label, images, expectedRows);
  return state;
}

async function applyFix(waitSeconds) {
  if (!fs.existsSync(KEY_FILE)) {
    throw new Error(`Service account key not found at ${KEY_FILE}`);
  }

  let edit = null;
  let stagingRoot = null;
  let committed = false;
  try {
    edit = await insertEdit();
    console.log(`\nPlay edit session opened for write: id=${edit.id} expiry=${edit.expiryTimeSeconds ?? ""}`);
    const beforeImages = await listImages(edit.id);
    if (beforeImages.length !== SCREENSHOT_COUNT) {
      throw new Error(`Expected ${SCREENSHOT_COUNT} ${IMAGE_TYPE} for ${LOCALE}, observed ${beforeImages.length}`);
    }
    const before = buildState(beforeImages, edit.id);
    printState(before, "BEFORE WRITE");

    if (before.matchesTarget) {
      console.log("\nPlay already matches target JP order; no delete/upload/commit sent.");
      await deleteEditBestEffort(edit.id);
      edit = null;
      const expectedRows = before.rows.map((row) => ({ ...row }));
      const immediateVerify = await verifyFreshExpected("VERIFY IMMEDIATE", expectedRows);
      if (waitSeconds > 0) {
        console.log(`\nPlay wait ${waitSeconds}s before delayed verify...`);
        await sleep(waitSeconds * 1000);
      }
      const delayedVerify = await verifyFreshExpected("VERIFY DELAYED", expectedRows);
      return { status: "already_target_no_write", before, immediateVerify, delayedVerify };
    }

    if (!before.matchesWrongSwapped) {
      throw new Error(
        `Refusing Play write: live order is not the exact known wrong-swapped JP state. ` +
          `observed=${JSON.stringify(before.sha1Order)} expectedWrong=${JSON.stringify(WRONG_SWAPPED_SHA1)}`,
      );
    }

    stagingRoot = path.join(STAGING_PARENT, edit.id);
    console.log("\nStage current live full-size originals for ja-JP phoneScreenshots:");
    const stagedRows = await stageCurrentImages(beforeImages, stagingRoot);
    const correctedRows = targetRowsFromCurrent(stagedRows);

    console.log("\nPlay API write to execute:");
    console.log(`  DELETE ${API_BASE}/applications/${pkg()}/edits/${enc(edit.id)}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`);
    console.log(`  POST ${UPLOAD_BASE}/applications/${pkg()}/edits/${enc(edit.id)}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}?uploadType=media x 8`);
    console.log(`  POST ${API_BASE}/applications/${pkg()}/edits/${enc(edit.id)}:commit`);
    console.log("  upload order by new position:");
    for (const row of correctedRows) {
      console.log(
        `    new pos${pad2(row.newPosition)} <- current pos${pad2(row.currentPosition)} ` +
          `old${row.oldPosition ?? "?"} sha1=${row.sha1}`,
      );
    }

    await deleteAllImages(edit.id);
    const afterDelete = await listImages(edit.id);
    if (afterDelete.length !== 0) {
      throw new Error(`deleteall verification failed: observed ${afterDelete.length} images after deleteall`);
    }

    const uploadedRows = [];
    for (const row of correctedRows) {
      console.log(`UPLOAD Play ${LOCALE}: new pos${pad2(row.newPosition)} <- current pos${pad2(row.currentPosition)} ${row.stagedRelativePath}`);
      const uploadedImage = await uploadImage(edit.id, row);
      uploadedRows.push({ ...row, uploadedImage });
    }

    const pendingImages = await listImages(edit.id);
    verifyListedShaOrder("PENDING", pendingImages, correctedRows);
    console.log(`PENDING VERIFY OK Play ${LOCALE}/${IMAGE_TYPE}: sha1 order matches target ${JSON.stringify(TARGET_ORDER)}`);

    const commitResult = await commitEdit(edit.id);
    committed = true;
    console.log(`\nCOMMIT OK Play edit=${commitResult.id ?? edit.id}`);
    edit = null;

    const immediateVerify = await verifyFreshExpected("VERIFY IMMEDIATE", correctedRows);
    if (waitSeconds > 0) {
      console.log(`\nPlay wait ${waitSeconds}s before delayed verify...`);
      await sleep(waitSeconds * 1000);
    }
    const delayedVerify = await verifyFreshExpected("VERIFY DELAYED", correctedRows);

    return {
      status: "deleteall_reuploaded_committed_and_verified",
      before,
      targetRows: correctedRows.map((row) => ({
        newPosition: row.newPosition,
        sourceCurrentPosition: row.currentPosition,
        oldPosition: row.oldPosition,
        sourceId: row.sourceId,
        sha1: row.sha1,
        sha256: row.sha256,
        bytes: row.bytes,
      })),
      uploadedRows: uploadedRows.map((row) => ({
        newPosition: row.newPosition,
        oldPosition: row.oldPosition,
        uploadedId: row.uploadedImage?.id ?? "",
        uploadedSha1: imageValue(row.uploadedImage, "sha1"),
      })),
      commitResult: { id: commitResult.id ?? "", expiryTimeSeconds: commitResult.expiryTimeSeconds ?? null },
      immediateVerify,
      delayedVerify,
    };
  } catch (error) {
    if (edit?.id && !committed) {
      console.error(`\nPlay apply failed before commit. Edit ${edit.id} will be deleted best-effort.`);
      await deleteEditBestEffort(edit.id);
    }
    throw error;
  } finally {
    if (stagingRoot) cleanupStaging(stagingRoot);
  }
}

function parseArgs(argv) {
  const args = { apply: false, json: false, waitSeconds: 65 };
  for (let index = 0; index < argv.length; index += 1) {
    const arg = argv[index];
    if (arg === "--apply") args.apply = true;
    else if (arg === "--json") args.json = true;
    else if (arg === "--wait-seconds") {
      index += 1;
      if (index >= argv.length) throw new Error("--wait-seconds requires a value");
      args.waitSeconds = Number(argv[index]);
    } else if (arg === "--help" || arg === "-h") {
      args.help = true;
    } else {
      throw new Error(`Unsupported argument: ${arg}`);
    }
  }
  if (!Number.isFinite(args.waitSeconds) || args.waitSeconds < 0) {
    throw new Error("--wait-seconds must be a number >= 0");
  }
  return args;
}

function usage() {
  return [
    "Usage: node scripts/play_jp_screenshots_revert23.mjs [--apply] [--json] [--wait-seconds 65]",
    "",
    "Default is inspect-only. --apply writes only ja-JP phoneScreenshots.",
  ].join("\n");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }

  console.log("Play API calls:");
  console.log(`  POST ${API_BASE}/applications/${pkg()}/edits`);
  console.log(`  GET ${API_BASE}/applications/${pkg()}/edits/{editId}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`);
  if (args.apply) {
    console.log(`  DELETE ${API_BASE}/applications/${pkg()}/edits/{editId}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}`);
    console.log(`  POST ${UPLOAD_BASE}/applications/${pkg()}/edits/{editId}/listings/${enc(LOCALE)}/${enc(IMAGE_TYPE)}?uploadType=media`);
    console.log(`  POST ${API_BASE}/applications/${pkg()}/edits/{editId}:commit`);
  }

  let result;
  if (args.apply) {
    result = await applyFix(Math.trunc(args.waitSeconds));
  } else {
    const { state } = await inspectFresh("INSPECT ONLY");
    result = { status: "inspect_only_no_write", before: state };
  }

  if (args.json) {
    console.log("\nRESULT_JSON");
    console.log(JSON.stringify(result, null, 2));
  }
}

main().catch((error) => {
  console.error("\nPLAY JP SCREENSHOTS REVERT23 FAILED");
  if (error instanceof PlayApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body:");
    console.error(error.bodyText);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
