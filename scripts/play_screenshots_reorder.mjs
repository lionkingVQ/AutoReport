#!/usr/bin/env node
// Reorder Google Play phoneScreenshots by deleteall + upload in a single edit.
//
// Dry-run is the default. Use --apply to modify an edit and commit it only after
// all five locales have exactly eight uploaded phone screenshots in the expected
// order.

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
import { productInfoDir } from "./lib/product.mjs";
// Ảnh listing đang live là ASSET CỦA SẢN PHẨM → đi qua bộ giải phạm vi, không trỏ cứng.
const SOURCE_ROOT = productInfoDir("aso-screenshots-live-play");
const STAGING_PARENT = path.join(REPO_ROOT, "tmp", "play-screenshots-reorder");
const IMAGE_TYPE = "phoneScreenshots";
const SCREENSHOT_COUNT = 8;

const PLAN_SPECS = [
  { market: "EN", locale: "en-US", order: [1, 4, 2, 6, 3, 7, 5, 8] },
  { market: "JP", locale: "ja-JP", order: [1, 3, 2, 6, 4, 5, 7, 8] },
  { market: "TW", locale: "zh-TW", order: [1, 2, 3, 5, 4, 6, 7, 8] },
  { market: "VI", locale: "vi", order: [1, 3, 4, 5, 2, 6, 7, 8] },
  { market: "ID", locale: "id", order: [1, 2, 4, 5, 3, 6, 7, 8] },
];

const EXPECTED_OLD_SHA1 = {
  "en-US": [
    "5133c74a16d68629c0231b652f1b0e5bab21be63",
    "414cecc7175b5b4ef24b4656b8ed746e669f03cf",
    "500ab6006cc0d5e7935da1667346e8d59627e733",
    "7c0a486c9bfbf8af20954e2e4add32c27e49fa77",
    "d5806c04e2fb956889a9a520375fe22b5162d658",
    "9e93d0e80dbdb78e53dc733fd58e1c3acca21ca3",
    "efc8f512b52a551403452972a94597ac43bf4106",
    "c6069593e4344af82528a4e141b70b56994d0c08",
  ],
  "ja-JP": [
    "91430ce6d84dc687831dbf8cde327add1225edbb",
    "029209cc2637cebd80bbdd06fffe0e55c1c7f46a",
    "a09b41b72a15a03652eb28396bec740a905db29f",
    "5fa8e5d043df6e13b4413c4c003be521db28c834",
    "ddbd2f94320637053a744bf8625acb5f7aaf87d1",
    "4fb5fbc3db04499e2dde4fea81c2af13120de293",
    "43a2ac737dc7441035a9d36e7175f3c80811e87c",
    "01e2e4b39eabc54555d7a624d59b7f0a50591f3d",
  ],
  "zh-TW": [
    "880bba9a0259f6dab4076c12e35797def73f0695",
    "c6daa8f88f1b4a1d6d2f0872bce6591708910f77",
    "48328dd5fe27e44e41647c9ed4b850601bcd8a7d",
    "55856015a10eca6ee4fa89f33f2a9508d58dc829",
    "31740dd343098b80675568c5389470e57ec398c8",
    "46c27804ddb2038ca413bf6ec2057c9c21fab595",
    "2cfaec960416f97887d31c480ed7834de83b514c",
    "76ea26c60b59a661c54e49f9e9f582ddbe77321f",
  ],
  vi: [
    "b40b974a68cc5b115d25a553817033062feebd8f",
    "a9b1f7c7286c4d378846b36afb5e64a3923b816e",
    "e6d558fa993a413b2d01679f1351272305c3c9d8",
    "20aa4e2105771170d3fe5a60e960433cc60bbec6",
    "b98ea55d42655fdad21e678bedbe3baa036e95a9",
    "3ae4c8058ae5093ed5c92a2a71153acc19403492",
    "a151a9ca8e37d93f40074dc6b97f7f06c786f9ba",
    "0c8a80754c93b8612ad2f9b446aed44ae2dac8ae",
  ],
  id: [
    "d6912051297b4162ba9951b7a4aa781533b16dc6",
    "fb211e4924c5fb5792f6b0ce912478ad1e5a5b8c",
    "da3964ec297e00616e88206542759d62cf9b9c60",
    "a15756de2660d070b4f6d028e11dbf43fc8a7328",
    "6636acaf73485f1c3013eda89015daf5ef8acaff",
    "81546b0b8c67b297477525ada33f21cc5ebd3539",
    "92a4a797d89f84c7f85e549f3eb48d90aa9ffba1",
    "2762a211ce2113201d5fe282b6d3bb2a6462ce10",
  ],
};

const auth = new GoogleAuth({ keyFile: KEY_FILE, scopes: SCOPES });
let authClient = null;

function rel(filePath) {
  return path.relative(REPO_ROOT, filePath).replaceAll(path.sep, "/");
}

function pad2(value) {
  return String(value).padStart(2, "0");
}

function imagePath(locale, oldPosition) {
  return path.join(SOURCE_ROOT, locale, IMAGE_TYPE, `${pad2(oldPosition)}.png`);
}

function bufferHash(buffer, algorithm) {
  return crypto.createHash(algorithm).update(buffer).digest("hex").toLowerCase();
}

function fileHash(filePath, algorithm) {
  return bufferHash(fs.readFileSync(filePath), algorithm);
}

function validateSpecOrders() {
  const expected = Array.from({ length: SCREENSHOT_COUNT }, (_, index) => index + 1).join(",");
  for (const spec of PLAN_SPECS) {
    const sorted = [...spec.order].sort((a, b) => a - b).join(",");
    if (spec.order.length !== SCREENSHOT_COUNT || sorted !== expected) {
      throw new Error(`Invalid order for ${spec.market}/${spec.locale}: ${JSON.stringify(spec.order)}`);
    }
  }
}

function arraysEqual(left, right) {
  return left.length === right.length && left.every((value, index) => value === right[index]);
}

function expectedNewSha1(plan) {
  const expectedOld = EXPECTED_OLD_SHA1[plan.locale];
  if (!expectedOld) throw new Error(`Missing EXPECTED_OLD_SHA1 for ${plan.locale}`);
  return plan.order.map((oldPosition) => expectedOld[oldPosition - 1]);
}

function expectedRowsWithSha1(plan, sha1List) {
  return plan.rows.map((row, index) => ({ ...row, sha1: sha1List[index], sha256: "" }));
}

function buildPlan() {
  validateSpecOrders();
  const plans = [];

  for (const spec of PLAN_SPECS) {
    const sourceDir = path.join(SOURCE_ROOT, spec.locale, IMAGE_TYPE);
    if (!fs.existsSync(sourceDir)) {
      throw new Error(`Missing source directory: ${rel(sourceDir)}`);
    }

    const rows = spec.order.map((oldPosition, index) => {
      const filePath = imagePath(spec.locale, oldPosition);
      if (!fs.existsSync(filePath)) {
        throw new Error(`Missing screenshot file: ${rel(filePath)}`);
      }
      const stat = fs.statSync(filePath);
      if (!stat.isFile() || stat.size <= 0) {
        throw new Error(`Invalid screenshot file: ${rel(filePath)} size=${stat.size}`);
      }
      return {
        newPosition: index + 1,
        oldPosition,
        filePath,
        relativePath: rel(filePath),
        bytes: stat.size,
        sha1: fileHash(filePath, "sha1"),
        sha256: fileHash(filePath, "sha256"),
      };
    });

    plans.push({
      market: spec.market,
      locale: spec.locale,
      imageType: IMAGE_TYPE,
      order: spec.order,
      rows,
    });
  }

  return plans;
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
      await new Promise((resolve) => setTimeout(resolve, 1000 * (attempt + 1)));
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

async function listImages(editId, locale, imageType) {
  const data = await playRequest(`/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(locale)}/${enc(imageType)}`);
  return Array.isArray(data.images) ? data.images : [];
}

async function deleteAllImages(editId, locale, imageType) {
  return playRequest(`/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(locale)}/${enc(imageType)}`, {
    method: "DELETE",
  });
}

async function uploadImage(editId, locale, imageType, row) {
  const filePath = row.uploadPath ?? row.filePath;
  const contentType = row.contentType || "image/png";
  const data = await playUpload(`/applications/${pkg()}/edits/${enc(editId)}/listings/${enc(locale)}/${enc(imageType)}`, filePath, contentType);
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

async function downloadLiveOriginal(sourceImage, outPath) {
  const url = originalImageUrl(sourceImage?.url);
  const res = await fetch(url, { headers: { "User-Agent": "mazii-play-screenshot-reorder/1.0" } });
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

async function stageLiveOriginals(editId, plans, stagingRoot) {
  const stagedByLocale = new Map();

  console.log("\nPreflight live image counts and stage full-size originals:");
  for (const plan of plans) {
    const before = await listImages(editId, plan.locale, IMAGE_TYPE);
    console.log(`  ${plan.market}/${plan.locale}: ${before.length} ${IMAGE_TYPE}`);
    if (before.length !== SCREENSHOT_COUNT) {
      throw new Error(`Preflight failed for ${plan.market}/${plan.locale}: expected 8 current ${IMAGE_TYPE}, observed ${before.length}`);
    }

    const currentSha1 = before.map((image) => imageValue(image, "sha1"));
    const expectedOldSha1 = EXPECTED_OLD_SHA1[plan.locale];
    const expectedNew = expectedNewSha1(plan);
    if (!currentSha1.every(Boolean)) {
      throw new Error(`Preflight failed for ${plan.market}/${plan.locale}: images.list did not return sha1 for all current images`);
    }
    if (arraysEqual(currentSha1, expectedNew)) {
      console.log(`    already applied; skip delete/upload for ${plan.market}/${plan.locale}`);
      stagedByLocale.set(plan.locale, {
        state: "already_applied",
        expectedRows: expectedRowsWithSha1(plan, expectedNew),
      });
      continue;
    }
    if (!arraysEqual(currentSha1, expectedOldSha1)) {
      throw new Error(
        `Preflight failed for ${plan.market}/${plan.locale}: current sha1 order is neither expected old nor expected new order; refusing to apply.`,
      );
    }

    const safeLocale = plan.locale.replace(/[^a-zA-Z0-9._-]+/g, "_");
    const stagedRows = [];
    for (const row of plan.rows) {
      const sourceImage = before[row.oldPosition - 1];
      if (!sourceImage?.url) {
        throw new Error(`Missing live image URL for ${plan.market}/${plan.locale} old position ${pad2(row.oldPosition)}`);
      }
      const outPath = path.join(stagingRoot, safeLocale, `${pad2(row.oldPosition)}.png`);
      const staged = await downloadLiveOriginal(sourceImage, outPath);
      stagedRows.push({
        ...row,
        ...staged,
        sourceImage,
        sourceId: sourceImage.id ?? "",
        stagedRelativePath: rel(outPath),
      });
      console.log(
        `    staged old ${pad2(row.oldPosition)} -> ${rel(outPath)} bytes=${staged.bytes} sha1=${staged.sha1}`,
      );
    }
    stagedByLocale.set(plan.locale, { state: "ready_to_apply", expectedRows: stagedRows });
  }

  return stagedByLocale;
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

function compareListedOrder(listed, expectedRows, uploadedRows) {
  if (listed.length !== expectedRows.length) {
    return {
      ok: false,
      basis: "count",
      expected: expectedRows.map((row) => row.relativePath),
      observed: listed.map((image) => image.id ?? ""),
      error: `expected ${expectedRows.length} images, observed ${listed.length}`,
    };
  }

  const comparisons = [
    {
      basis: "sha1",
      expected: expectedRows.map((row) => row.sha1),
      observed: listed.map((image) => imageValue(image, "sha1")),
    },
    {
      basis: "sha256",
      expected: expectedRows.map((row) => row.sha256),
      observed: listed.map((image) => imageValue(image, "sha256")),
    },
    {
      basis: "id",
      expected: uploadedRows.map((row) => imageValue(row.uploadedImage, "id")),
      observed: listed.map((image) => imageValue(image, "id")),
    },
    {
      basis: "url",
      expected: uploadedRows.map((row) => imageValue(row.uploadedImage, "url")),
      observed: listed.map((image) => imageValue(image, "url")),
    },
  ];

  for (const comparison of comparisons) {
    if (comparison.expected.every(Boolean) && comparison.observed.every(Boolean)) {
      const ok = comparison.expected.join("\n") === comparison.observed.join("\n");
      return { ok, ...comparison, error: ok ? "" : `${comparison.basis} sequence mismatch` };
    }
  }

  return {
    ok: false,
    basis: "unavailable",
    expected: expectedRows.map((row) => row.relativePath),
    observed: listed,
    error: "images.list did not expose sha1/sha256/id/url values sufficient to verify order",
  };
}

function printPlan(plans, { apply }) {
  const mode = apply ? "APPLY" : "DRY-RUN";
  console.log(`Play ${mode} plan: package=${PACKAGE_NAME} imageType=${IMAGE_TYPE}`);
  for (const plan of plans) {
    console.log(`\n${plan.market} | locale=${plan.locale} | order=${JSON.stringify(plan.order)}`);
    if (apply) console.log(`  action: deleteall ${IMAGE_TYPE}, then upload in this order`);
    else console.log(`  dry-run action: would deleteall ${IMAGE_TYPE}, then upload in this order`);
    for (const row of plan.rows) {
      console.log(`  new ${pad2(row.newPosition)} <- old ${pad2(row.oldPosition)} file=${row.relativePath} bytes=${row.bytes}`);
    }
  }
}

async function applyPlans(plans) {
  if (!fs.existsSync(KEY_FILE)) {
    throw new Error(`Service account key not found at ${KEY_FILE}`);
  }

  let edit = null;
  let stagingRoot = null;
  let didWrite = false;
  const uploadedByLocale = new Map();

  try {
    edit = await insertEdit();
    console.log(`\nPlay edit session opened for write: id=${edit.id} expiry=${edit.expiryTimeSeconds ?? ""}`);
    stagingRoot = path.join(STAGING_PARENT, edit.id);
    const stagedByLocale = await stageLiveOriginals(edit.id, plans, stagingRoot);

    for (const plan of plans) {
      const staged = stagedByLocale.get(plan.locale);
      const expectedRows = staged.expectedRows;
      if (staged.state === "already_applied") {
        console.log(`\nSKIP Play ${plan.market}/${plan.locale}/${IMAGE_TYPE}: already applied and verified by sha1 preflight`);
        uploadedByLocale.set(plan.locale, { expectedRows, uploadedRows: [] });
        continue;
      }

      didWrite = true;
      console.log(`\nDELETEALL Play ${plan.market}/${plan.locale}/${IMAGE_TYPE}`);
      await deleteAllImages(edit.id, plan.locale, IMAGE_TYPE);
      const afterDelete = await listImages(edit.id, plan.locale, IMAGE_TYPE);
      if (afterDelete.length !== 0) {
        throw new Error(`deleteall verification failed for ${plan.market}/${plan.locale}: observed ${afterDelete.length} images after deleteall`);
      }

      const uploadedRows = [];
      for (const row of expectedRows) {
        console.log(`UPLOAD Play ${plan.market}/${plan.locale}: new ${pad2(row.newPosition)} <- old ${pad2(row.oldPosition)} ${row.stagedRelativePath}`);
        const uploadedImage = await uploadImage(edit.id, plan.locale, IMAGE_TYPE, row);
        uploadedRows.push({ ...row, uploadedImage });
      }

      const pending = await listImages(edit.id, plan.locale, IMAGE_TYPE);
      const pendingCompare = compareListedOrder(pending, expectedRows, uploadedRows);
      if (!pendingCompare.ok) {
        throw new Error(
          `Pending verify failed for ${plan.market}/${plan.locale}: ${pendingCompare.error}. ` +
            `expected=${JSON.stringify(pendingCompare.expected)} observed=${JSON.stringify(pendingCompare.observed)}`,
        );
      }
      console.log(`PENDING VERIFY OK Play ${plan.market}/${plan.locale}: basis=${pendingCompare.basis} order=${JSON.stringify(plan.order)}`);
      uploadedByLocale.set(plan.locale, { expectedRows, uploadedRows });
    }

    if (!didWrite) {
      console.log(`\nNo Play changes needed: all ${plans.length} locales already have the expected order. No commit.`);
      await deleteEditBestEffort(edit.id);
      edit = null;
      const verifyResults = await verifyCommitted(plans, uploadedByLocale);
      return { commitResult: null, verifyResults, alreadyApplied: true };
    }

    const commitResult = await commitEdit(edit.id);
    console.log(`\nCOMMIT OK Play edit=${commitResult.id ?? edit.id}`);
    edit = null;

    const verifyResults = await verifyCommitted(plans, uploadedByLocale);
    return { commitResult, verifyResults };
  } catch (error) {
    if (edit?.id) {
      console.error(`\nPlay apply failed before commit. Edit ${edit.id} will not be committed; deleting draft edit best-effort.`);
      await deleteEditBestEffort(edit.id);
    }
    throw error;
  } finally {
    if (stagingRoot) {
      cleanupStaging(stagingRoot);
    }
  }
}

async function verifyCommitted(plans, uploadedByLocale) {
  let verifyEdit = null;
  const verifyResults = [];
  try {
    verifyEdit = await insertEdit();
    console.log(`\nIndependent Play verify edit opened: id=${verifyEdit.id} expiry=${verifyEdit.expiryTimeSeconds ?? ""}`);
    for (const plan of plans) {
      const listed = await listImages(verifyEdit.id, plan.locale, IMAGE_TYPE);
      const staged = uploadedByLocale.get(plan.locale) ?? { expectedRows: plan.rows, uploadedRows: [] };
      const expectedRows = staged.expectedRows;
      const uploadedRows = staged.uploadedRows;
      const comparison = compareListedOrder(listed, expectedRows, uploadedRows);
      if (!comparison.ok) {
        throw new Error(
          `Committed verify failed for ${plan.market}/${plan.locale}: ${comparison.error}. ` +
            `expected=${JSON.stringify(comparison.expected)} observed=${JSON.stringify(comparison.observed)}`,
        );
      }

      const rows = plan.rows.map((row, index) => ({
        newPosition: row.newPosition,
        oldPosition: row.oldPosition,
        file: expectedRows[index]?.relativePath ?? row.relativePath,
        stagedFile: expectedRows[index]?.stagedRelativePath ?? "",
        verifiedId: listed[index]?.id ?? "",
      }));
      verifyResults.push({ market: plan.market, locale: plan.locale, order: plan.order, basis: comparison.basis, rows });
      console.log(`VERIFY OK Play ${plan.market}/${plan.locale}: basis=${comparison.basis} count=${listed.length} order=${JSON.stringify(plan.order)}`);
      for (const row of rows) {
        console.log(`  new ${pad2(row.newPosition)} <- old ${pad2(row.oldPosition)} verifiedId=${row.verifiedId}`);
      }
    }
    return verifyResults;
  } finally {
    if (verifyEdit?.id) {
      await deleteEditBestEffort(verifyEdit.id);
    }
  }
}

function parseArgs(argv) {
  const args = { apply: false, dryRun: false, json: false };
  for (const arg of argv) {
    if (arg === "--apply") args.apply = true;
    else if (arg === "--dry-run") args.dryRun = true;
    else if (arg === "--json") args.json = true;
    else if (arg === "--help" || arg === "-h") args.help = true;
    else throw new Error(`Unsupported argument: ${arg}`);
  }
  if (args.apply && args.dryRun) throw new Error("Use only one of --apply or --dry-run.");
  return args;
}

function usage() {
  return [
    "Usage: node scripts/play_screenshots_reorder.mjs [--dry-run|--apply] [--json]",
    "",
    "Dry-run is default. --apply opens one Google Play edit, deleteall+uploads",
    "phoneScreenshots for exactly the five configured locales, verifies order,",
    "commits, then verifies again from a new edit session.",
  ].join("\n");
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(usage());
    return;
  }

  const plans = buildPlan();
  printPlan(plans, { apply: args.apply });

  let result = null;
  if (args.apply) {
    result = await applyPlans(plans);
  } else {
    console.log("\nDRY-RUN only: no Play deleteall/upload/commit request was sent.");
  }

  if (args.json) {
    console.log("\nRESULT_JSON");
    console.log(JSON.stringify({ mode: args.apply ? "apply" : "dry-run", packageName: PACKAGE_NAME, imageType: IMAGE_TYPE, plans, result }, null, 2));
  }
}

main().catch((error) => {
  console.error("\nPLAY SCREENSHOTS REORDER FAILED");
  if (error instanceof PlayApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body:");
    console.error(error.bodyText);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
