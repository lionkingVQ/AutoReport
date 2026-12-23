#!/usr/bin/env node
/**
 * Mở (hoặc tìm lại) một version App Store ĐANG SỬA ĐƯỢC để chứa metadata ASO.
 *
 * Vì sao cần: tên app, phụ đề, trường từ khoá, mô tả và ảnh cửa hàng của iOS đều
 * treo trên một `appStoreVersion`. Khi mọi version đều `READY_FOR_SALE` — tức bản
 * cuối đã lên kệ và chưa ai mở bản kế — thì KHÔNG có chỗ nào để ghi, và cả bốn
 * script đẩy đều dừng với "No editable appStoreVersion found". Đó không phải lỗi
 * chìa khoá hay lỗi dữ liệu, mà là thiếu một bước mà trước đây phải vào ASC bấm tay.
 *
 * Version tạo ra ở trạng thái `PREPARE_FOR_SUBMISSION`: KHÔNG có bản build, KHÔNG
 * tự gửi duyệt, KHÔNG đổi gì trên bản đang bán. Metadata ghi vào đây chỉ lên kệ
 * khi Product gắn build và gửi duyệt. Xoá được bằng `--delete <số version>` khi
 * nó còn ở trạng thái nháp.
 *
 *   node scripts/asc_ensure_editable_version.mjs --product PA --dry-run
 *   node scripts/asc_ensure_editable_version.mjs --product PA --version 2.10.8
 *   node scripts/asc_ensure_editable_version.mjs --product PA --delete 2.10.8
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { projectField } from "./lib/registry.mjs";
import { signAscToken } from "./lib/asc_jwt.mjs";
import { resolveAscKey } from "./lib/asc_account.mjs";

const REPO_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const API = "https://api.appstoreconnect.apple.com/v1";

// Trạng thái còn ghi được metadata. Cùng danh sách với asc_push_version_screenshots.mjs.
const EDITABLE = new Set([
  "PREPARE_FOR_SUBMISSION",
  "DEVELOPER_REJECTED",
  "REJECTED",
  "METADATA_REJECTED",
  "INVALID_BINARY",
  "WAITING_FOR_REVIEW",
  "DEVELOPER_REMOVED_FROM_SALE",
]);

function parseArgs(argv) {
  const out = { dryRun: false };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--version") out.version = argv[++i];
    else if (a === "--delete") out.remove = argv[++i];
    else if (a === "--platform") out.platform = argv[++i];
    else if (a === "--dry-run") out.dryRun = true;
    else if (a === "--product" || a === "-p") i += 1; // registry đọc từ env/argv, bỏ qua ở đây
    else if (a === "--help" || a === "-h") out.help = true;
    else throw new Error(`Tham số không hiểu: ${a}`);
  }
  return out;
}

let token;
function getToken() {
  if (token) return token;
  const key = resolveAscKey({ repoRoot: REPO_ROOT, ascAccount: projectField("asc_account") });
  const keyPath = path.isAbsolute(key.keyPath) ? key.keyPath : path.join(REPO_ROOT, key.keyPath);
  // iat lùi 60 giây: lệch đồng hồ máy so với Apple làm token "phát hành ở tương lai" → 401.
  token = signAscToken({
    privateKeyPem: fs.readFileSync(keyPath, "utf8"),
    keyId: key.keyId,
    issuedAt: Math.floor(Date.now() / 1000) - 60,
  });
  return token;
}

async function api(endpoint, { method = "GET", body } = {}) {
  const res = await fetch(`${API}${endpoint}`, {
    method,
    headers: {
      Authorization: `Bearer ${getToken()}`,
      ...(body ? { "Content-Type": "application/json" } : {}),
    },
    ...(body ? { body: JSON.stringify(body) } : {}),
  });
  const text = await res.text();
  if (!res.ok) throw new Error(`ASC ${method} ${endpoint} → HTTP ${res.status}\n${text.slice(0, 800)}`);
  return text ? JSON.parse(text) : {};
}

function bumpPatch(versionString) {
  const parts = String(versionString).split(".");
  const last = Number(parts[parts.length - 1]);
  if (!Number.isFinite(last)) throw new Error(`Không suy được số version kế từ '${versionString}' — truyền --version`);
  parts[parts.length - 1] = String(last + 1);
  return parts.join(".");
}

function compareDesc(a, b) {
  const pa = a.split(".").map(Number);
  const pb = b.split(".").map(Number);
  for (let i = 0; i < Math.max(pa.length, pb.length); i += 1) {
    const d = (pb[i] ?? 0) - (pa[i] ?? 0);
    if (d) return d;
  }
  return 0;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help) {
    console.log(fs.readFileSync(fileURLToPath(import.meta.url), "utf8").split("*/")[0]);
    return 0;
  }
  const appId = projectField("asc_app_id");
  const platform = args.platform || "IOS";

  const list = await api(`/apps/${appId}/appStoreVersions?limit=200&filter[platform]=${platform}`);
  const rows = (list.data || []).map((v) => ({
    id: v.id,
    version: v.attributes.versionString,
    state: v.attributes.appStoreState ?? v.attributes.appVersionState,
    copyright: v.attributes.copyright ?? null,
  }));

  if (args.remove) {
    const hit = rows.find((r) => r.version === args.remove);
    if (!hit) throw new Error(`Không có version '${args.remove}' trên app ${appId}`);
    if (hit.state !== "PREPARE_FOR_SUBMISSION") {
      throw new Error(`Version ${hit.version} đang ở '${hit.state}' — chỉ xoá được bản còn nháp (PREPARE_FOR_SUBMISSION)`);
    }
    if (args.dryRun) {
      console.log(`[dry-run] sẽ xoá version ${hit.version} (${hit.id})`);
      return 0;
    }
    await api(`/appStoreVersions/${hit.id}`, { method: "DELETE" });
    console.log(`đã xoá version nháp ${hit.version}`);
    return 0;
  }

  const editable = rows.filter((r) => EDITABLE.has(r.state)).sort((a, b) => compareDesc(a.version, b.version));
  if (editable.length > 0) {
    const e = editable[0];
    console.log(`đã có version sửa được: ${e.version} (${e.state}) id=${e.id} — không tạo thêm`);
    return 0;
  }

  const live = rows.slice().sort((a, b) => compareDesc(a.version, b.version))[0];
  const version = args.version || bumpPatch(live.version);
  if (rows.some((r) => r.version === version)) {
    throw new Error(`Version '${version}' đã tồn tại (${rows.find((r) => r.version === version).state}) — chọn số khác`);
  }
  console.log(`app ${appId} · ${platform} · bản mới nhất đang bán: ${live.version} (${live.state})`);
  if (args.dryRun) {
    console.log(`[dry-run] sẽ tạo version ${version} ở PREPARE_FOR_SUBMISSION (không build, không gửi duyệt)`);
    return 0;
  }
  const created = await api("/appStoreVersions", {
    method: "POST",
    body: {
      data: {
        type: "appStoreVersions",
        attributes: {
          platform,
          versionString: version,
          ...(live.copyright ? { copyright: live.copyright } : {}),
          releaseType: "MANUAL",
        },
        relationships: { app: { data: { type: "apps", id: appId } } },
      },
    },
  });
  console.log(`đã tạo version ${version} id=${created.data.id} state=${created.data.attributes.appStoreState ?? created.data.attributes.appVersionState}`);
  console.log(`  gỡ nếu không dùng: node scripts/asc_ensure_editable_version.mjs --delete ${version}`);
  return 0;
}

main().then((c) => process.exit(c)).catch((e) => {
  console.error(String(e.message || e));
  process.exit(1);
});
