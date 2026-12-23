#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { signAscToken } from './lib/asc_jwt.mjs'
import { resolveAscKey } from './lib/asc_account.mjs'

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(SCRIPT_DIR, "..");

const API_BASE = "https://api.appstoreconnect.apple.com/v1";
const APP_ID = projectField("asc_app_id");
const ASC_KEY = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
const KEY_ID = ASC_KEY.keyId;
const KEY_PATH = ASC_KEY.keyPath;
const DRAFT_NAME = "Claude tạo nè";

let cachedToken;

class AscApiError extends Error {
  constructor(method, url, status, body) {
    super(`ASC ${method} ${url} -> HTTP ${status}\n${body}`);
    this.name = "AscApiError";
    this.method = method;
    this.url = url;
    this.status = status;
    this.body = body;
  }
}

function getToken({ forceRefresh = false } = {}) {
  if (cachedToken && !forceRefresh) return cachedToken;

  const privateKey = fs.readFileSync(KEY_PATH, "utf8");
  const issuedAt = Math.floor(Date.now() / 1000) - 60;
  cachedToken = signAscToken({ privateKeyPem: privateKey, keyId: KEY_ID, issuedAt });
  return cachedToken;
}

async function ascRequest(endpoint, { method = "GET", body } = {}) {
  const url = endpoint.startsWith("https://") ? endpoint : `${API_BASE}${endpoint}`;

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

    // A rejected token cannot have applied a POST, so retrying 401 is safe.
    if (response.status === 401 && attempt < 2) continue;
    throw new AscApiError(method, url, response.status, responseText);
  }

  throw new Error(`ASC ${method} ${url}: hết số lần retry xác thực.`);
}

function resources(payload) {
  return Array.isArray(payload?.data) ? payload.data : [];
}

async function findExistingCpp() {
  const payload = await ascRequest(
    `/apps/${APP_ID}/appCustomProductPages?limit=100&include=appCustomProductPageVersions`,
  );
  return resources(payload).find((item) => item.attributes?.name === DRAFT_NAME);
}

async function createCpp() {
  const existing = await findExistingCpp();
  if (existing) {
    console.log(`CPP đã tồn tại với cùng tên; dùng lại draft id=${existing.id}.`);
    return existing;
  }

  const versionRef = { type: "appCustomProductPageVersions", id: "${version-1}" };
  const localizationRef = {
    type: "appCustomProductPageLocalizations",
    id: "${localization-1}",
  };
  const body = {
    data: {
      type: "appCustomProductPages",
      attributes: { name: DRAFT_NAME },
      relationships: {
        app: { data: { type: "apps", id: APP_ID } },
        appCustomProductPageVersions: { data: [versionRef] },
      },
    },
    included: [
      {
        ...versionRef,
        relationships: {
          appCustomProductPageLocalizations: { data: [localizationRef] },
        },
      },
      {
        ...localizationRef,
        attributes: { locale: "en-US" },
      },
    ],
  };

  const created = await ascRequest("/appCustomProductPages", {
    method: "POST",
    body,
  });
  console.log(`Đã tạo CPP draft id=${created.data.id}.`);
  return created.data;
}

async function readCpp(cppId) {
  const [pagePayload, versionsPayload] = await Promise.all([
    ascRequest(`/appCustomProductPages/${cppId}`),
    ascRequest(`/appCustomProductPages/${cppId}/appCustomProductPageVersions?limit=20`),
  ]);
  const page = pagePayload.data;
  const versions = resources(versionsPayload);
  const versionStates = versions
    .map((version) => version.attributes?.state)
    .filter(Boolean);
  const state = page.attributes?.state ?? versionStates[0] ?? "UNKNOWN";

  return {
    id: page.id,
    name: page.attributes?.name,
    state,
    pageState: page.attributes?.state ?? null,
    versionStates,
    visible: page.attributes?.visible ?? null,
  };
}

async function findExistingAppEvent() {
  const payload = await ascRequest(`/apps/${APP_ID}/appEvents?limit=200`);
  return resources(payload).find(
    (item) => item.attributes?.referenceName === DRAFT_NAME,
  );
}

async function createAppEvent() {
  const existing = await findExistingAppEvent();
  if (existing) {
    console.log(`AppEvent đã tồn tại với cùng referenceName; dùng lại draft id=${existing.id}.`);
    return existing;
  }

  const body = {
    data: {
      type: "appEvents",
      attributes: { referenceName: DRAFT_NAME },
      relationships: {
        app: { data: { type: "apps", id: APP_ID } },
      },
    },
  };
  const created = await ascRequest("/appEvents", { method: "POST", body });
  console.log(`Đã tạo AppEvent draft id=${created.data.id}.`);
  return created.data;
}

async function readAppEvent(appEventId) {
  const payload = await ascRequest(`/appEvents/${appEventId}`);
  return {
    id: payload.data.id,
    referenceName: payload.data.attributes?.referenceName,
    eventState: payload.data.attributes?.eventState ?? "UNKNOWN",
  };
}

function verifyDrafts(cpp, appEvent) {
  const cppDraftStates = new Set(["DRAFT", "PREPARE_FOR_SUBMISSION"]);
  if (!cppDraftStates.has(cpp.state)) {
    throw new Error(`CPP read-back có state ngoài draft: ${cpp.state}`);
  }
  if (appEvent.eventState !== "DRAFT") {
    throw new Error(
      `AppEvent read-back có eventState ngoài DRAFT: ${appEvent.eventState}`,
    );
  }
}

async function main() {
  if (!fs.existsSync(KEY_PATH)) {
    throw new Error(`Không tìm thấy ASC private key tại ${KEY_PATH}`);
  }

  console.log(`App Store Connect appId=${APP_ID}`);
  console.log(`Tên draft: ${DRAFT_NAME}`);

  const cppCreated = await createCpp();
  const appEventCreated = await createAppEvent();

  const [cpp, appEvent] = await Promise.all([
    readCpp(cppCreated.id),
    readAppEvent(appEventCreated.id),
  ]);
  verifyDrafts(cpp, appEvent);

  console.log("\nKẾT QUẢ CUỐI — GET read-back từ App Store Connect API");
  console.log(
    `CPP id=${cpp.id} | name=${JSON.stringify(cpp.name)} | state=${cpp.state}`,
  );
  console.log(
    `AppEvent id=${appEvent.id} | referenceName=${JSON.stringify(appEvent.referenceName)} | eventState=${appEvent.eventState}`,
  );
  console.log("Xác nhận: đã đọc lại từ API, chưa submit/publish.");
}

main().catch((error) => {
  console.error("\nTẠO/VERIFY DRAFT THẤT BẠI");
  if (error instanceof AscApiError) {
    console.error(`HTTP status: ${error.status}`);
    console.error("Response body nguyên văn:");
    console.error(error.body);
  } else {
    console.error(error?.stack ?? String(error));
  }
  process.exitCode = 1;
});
