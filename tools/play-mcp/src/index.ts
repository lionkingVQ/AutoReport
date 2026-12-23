import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { GoogleAuth } from "google-auth-library";
import { Storage } from "@google-cloud/storage";

import { readFileSync, existsSync } from "node:fs";
import { dirname, join, resolve } from "node:path";

const KEY_FILE = process.env.GOOGLE_SERVICE_ACCOUNT_KEY!;

// ── Định danh app: KHÔNG hardcode, đọc config/projects.json lúc chạy ──────
// Vì sao: server này chạy cho nhiều sản phẩm trong cùng một repo. Trước đây tên gói
// khoá cứng vào env PLAY_PACKAGE_NAME nên mỗi lần đổi app phải sửa .mcp.json + restart,
// và sản phẩm thứ hai trong portfolio không gọi được. Nguồn sự thật là registry dự án
// (cùng file mà scripts/registry.py và scripts/lib/registry.mjs đọc) — một nguồn, ba bộ đọc.
// Thứ tự: tham số `project` của lệnh → env PLAY_PACKAGE_NAME → default_project trong registry.
// KHÔNG có fallback ẩn về một sản phẩm cụ thể: thiếu khai báo thì báo lỗi rõ, vì server này
// có thao tác GHI (đổi giá gói, bật/tắt base plan) — ghi nhầm app là hỏng thật.
function findRepoRoot(): string {
  const envRoot = process.env.CLAUDE_PROJECT_DIR;
  if (envRoot && existsSync(join(resolve(envRoot), "config", "projects.json"))) return resolve(envRoot);
  let dir = __dirname;
  for (let i = 0; i < 8; i++) {
    if (existsSync(join(dir, "config", "projects.json"))) return dir;
    const up = dirname(dir);
    if (up === dir) break;
    dir = up;
  }
  const cwd = process.cwd();
  if (existsSync(join(cwd, "config", "projects.json"))) return cwd;
  throw new Error("Không tìm thấy config/projects.json — registry dự án PHẢI được commit.");
}

type ProjectEntry = { name?: string; play_package?: string; active?: boolean };
let PROJECTS_CACHE: { default_project?: string; projects: Record<string, ProjectEntry> } | null = null;

function loadProjects() {
  if (!PROJECTS_CACHE) {
    const path = join(findRepoRoot(), "config", "projects.json");
    PROJECTS_CACHE = JSON.parse(readFileSync(path, "utf8").replace(/^\uFEFF/, ""));
  }
  return PROJECTS_CACHE!;
}

/** Tên gói Play của dự án được chỉ định; bỏ trống = dự án mặc định. */
function resolvePkg(project?: string): string {
  const cfg = loadProjects();
  const code = (project ?? "").trim();
  if (code) {
    const entry = cfg.projects?.[code] ?? cfg.projects?.[code.toUpperCase()];
    if (!entry) {
      throw new Error(
        `Mã dự án '${code}' chưa khai trong config/projects.json. Mã đang có: ${Object.keys(cfg.projects ?? {}).join(", ")}`
      );
    }
    if (!entry.play_package) {
      throw new Error(`Dự án '${code}' (${entry.name ?? "?"}) chưa khai 'play_package' trong config/projects.json.`);
    }
    return entry.play_package;
  }
  const fromEnv = process.env.PLAY_PACKAGE_NAME?.trim();
  if (fromEnv) return fromEnv;
  const def = cfg.default_project;
  const defEntry = def ? cfg.projects?.[def] : undefined;
  if (defEntry?.play_package) return defEntry.play_package;
  throw new Error(
    "Không xác định được app: truyền tham số 'project', hoặc khai play_package cho default_project " +
    "trong config/projects.json, hoặc set PLAY_PACKAGE_NAME trong .mcp.json."
  );
}

/** Mã dự án của một lượt gọi: nhận cả `project` và bí danh `product`. */
function codeOf(a: any): string {
  return String(a?.project ?? a?.product ?? "").trim();
}

/** Bucket GCS của dự án — sản phẩm thuộc tài khoản nhà phát hành khác có bucket riêng. */
function bucketFor(a: any): string {
  const code = codeOf(a);
  if (!code) return BUCKET_NAME;
  const cfg = loadProjects();
  const entry: any = cfg.projects?.[code] ?? cfg.projects?.[code.toUpperCase()];
  return (entry?.gcs_bucket as string) || BUCKET_NAME;
}

/** Tên gói cho TOOL GHI — bắt buộc chỉ rõ dự án, KHÔNG lùi về env/default_project.
 *
 * Vì sao khắt khe hơn nhánh đọc: nhóm tool này đổi giá gói / bật-tắt base plan trên store
 * thật. Lùi về dự án mặc định nghĩa là một lệnh không ghi tên app nào vẫn đổi được giá của
 * app đang mặc định — hỏng không đảo ngược được, và không có cảnh báo nào trước đó.
 */
function resolvePkgWrite(a: any): string {
  const code = codeOf(a);
  if (!code) {
    throw new Error(
      "Tool GHI phải chỉ rõ dự án: truyền `project` (hoặc `product`) = mã dự án. Không có mặc định " +
      "cho nhánh ghi — đổi giá gói sai app là hỏng thật. Dự án có app Android: " + playProjects().join(", ")
    );
  }
  const pkg = resolvePkg(code);
  // LỚP KHOÁ THỨ HAI: người gọi phải tự gõ lại tên gói. Lớp thứ nhất (bắt buộc có mã dự án) chỉ
  // chặn việc KHÔNG chỉ định; nó không chặn được GÕ SAI MÃ — hai mã hai ký tự rất dễ lẫn, và hậu
  // quả ở nhánh này là đổi giá gói của app khác trên store thật.
  const expect = String(a?.expect_package ?? "").trim();
  if (!expect) {
    throw new Error(
      `Tool GHI cần thêm 'expect_package' = tên gói Android bạn ĐANG MUỐN đổi. Mã '${code}' đang trỏ ` +
      `tới '${pkg}' — nếu đúng thì truyền lại đúng chuỗi đó. Bắt gõ lại là để chặn gõ sai mã dự án.`
    );
  }
  if (expect !== pkg) {
    throw new Error(
      `KHÔNG khớp app: mã dự án '${code}' trỏ tới '${pkg}' nhưng 'expect_package' là '${expect}'. ` +
      "Không ghi gì cả. Kiểm lại mã dự án trong config/projects.json trước khi thử lại."
    );
  }
  return pkg;
}

/** Danh sách dự án có khai play_package — để báo lỗi và mô tả tool. */
function playProjects(): string[] {
  const cfg = loadProjects();
  return Object.entries(cfg.projects ?? {})
    .filter(([, v]) => !!v.play_package)
    .map(([k, v]) => `${k}=${v.name ?? k}`);
}

/** Mã dự án đang hoạt động — có ≥2 thì "bỏ trống" là một lựa chọn ngầm, phải nói ra. */
function activeCodes(): string[] {
  const cfg = loadProjects();
  return Object.entries(cfg.projects ?? {})
    .filter(([, v]) => v.active !== false && !!v.play_package)
    .map(([k]) => k);
}

/** Bản ghi quyết định của một lượt ĐỌC: app nào, chốt bằng đường nào, có phải mặc định không. */
type ReadTarget = {
  code: string | null;
  pkg: string;
  source: "cli" | "env" | "default_project";
  explicit: boolean;
  fallback: boolean;
  note?: string;
};

/** Chốt app cho nhánh ĐỌC — vẫn có bậc thang mặc định (đọc thì không hỏng gì), nhưng
 *  LUÔN trả kèm nguồn quyết định để kết quả tự nói nó là số của app nào.
 *  Trước đây bậc thang này im lặng: gọi không cờ thì ra số của dự án mặc định mà không
 *  dấu vết nào trong kết quả — đúng cái bẫy mà nhánh GHI đã chặn bằng expect_package.
 */
function resolveReadTarget(a: any): ReadTarget {
  const cfg = loadProjects();
  const code = codeOf(a);
  if (code) {
    const pkg = resolvePkg(code); // tự ném lỗi nếu mã chưa khai / chưa có play_package
    const canon = cfg.projects?.[code] ? code : code.toUpperCase();
    return { code: canon, pkg, source: "cli", explicit: true, fallback: false };
  }
  const active = activeCodes();
  const ambiguous = active.length >= 2;
  const fromEnv = process.env.PLAY_PACKAGE_NAME?.trim();
  if (fromEnv) {
    const hit = Object.entries(cfg.projects ?? {}).find(([, v]) => v.play_package === fromEnv);
    return {
      code: hit ? hit[0] : null,
      pkg: fromEnv,
      source: "env",
      explicit: false,
      fallback: ambiguous,
      note: ambiguous
        ? `Không chỉ định sản phẩm → lùi về PLAY_PACKAGE_NAME trong .mcp.json (${fromEnv}${hit ? ` = ${hit[0]}` : ""}). ` +
          `Đang hoạt động: ${active.join(", ")}. Truyền 'project' để chốt rõ.`
        : undefined,
    };
  }
  const def = cfg.default_project;
  const pkg = resolvePkg(); // ném lỗi rõ nếu default_project cũng không có play_package
  const defEntry = def ? cfg.projects?.[def] : undefined;
  return {
    code: def ?? null,
    pkg,
    source: "default_project",
    explicit: false,
    fallback: ambiguous,
    note: ambiguous
      ? `Không chỉ định sản phẩm → lùi về default_project ${def} (${defEntry?.name ?? "?"} / ${pkg}). ` +
        `Đang hoạt động: ${active.join(", ")}. Truyền 'project' để chốt rõ.`
      : undefined,
  };
}

/** Đóng dấu nguồn sản phẩm lên kết quả ĐỌC — người đọc luôn biết số thuộc app nào. */
function stampProduct(result: any, t: ReadTarget): any {
  if (!t || result?.isError) return result;
  const node = result?.content?.[0];
  if (!node || node.type !== "text") return result;
  let obj: any;
  try { obj = JSON.parse(node.text); } catch { return result; }
  if (!obj || typeof obj !== "object" || Array.isArray(obj)) return result;
  const stamp = compactObject({
    code: t.code ?? undefined,
    package: t.pkg,
    source: t.source,
    explicit: t.explicit,
    fallback: t.fallback || undefined,
    note: t.note,
  });
  node.text = JSON.stringify({ product: stamp, ...obj }, null, 2);
  return result;
}

try {
  resolvePkg();
} catch (err: any) {
  console.error(`[play-mcp] ${err.message}`);
  process.exit(1);
}
const BUCKET_NAME = process.env.GCS_BUCKET_NAME || "";
const PLAY_READONLY = (process.env.PLAY_READONLY ?? "true").toLowerCase() !== "false";
const READONLY_MESSAGE = "Read-only đang bật — để chỉnh giá/gói, set PLAY_READONLY=false trong .mcp.json rồi restart.";
const CONFIRM_MESSAGE = "Cần confirm:true để thực hiện thao tác ghi lên store thật.";

// GCS client for Phase B bucket reads
const gcs = new Storage({ keyFilename: KEY_FILE });

// Helper: download a GCS file và parse CSV (UTF-16 LE)
async function readGcsCsv(filePath: string, bucket: string = BUCKET_NAME): Promise<Record<string, string>[]> {
  const [content] = await gcs.bucket(bucket).file(filePath).download();
  const text = content.toString("utf16le").replace(/^﻿/, "").replace(/\r\n/g, "\n").replace(/\r/g, "\n");
  const lines = text.trim().split("\n").filter(Boolean);
  if (lines.length < 2) return [];
  const headers = parseCsvLine(lines[0]);
  return lines.slice(1).map((line) => {
    const vals = parseCsvLine(line);
    return Object.fromEntries(headers.map((h, i) => [h.trim(), (vals[i] ?? "").trim()]));
  });
}

function parseCsvLine(line: string): string[] {
  const result: string[] = [];
  let cur = "", inQuote = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') { inQuote = !inQuote; continue; }
    if (ch === "," && !inQuote) { result.push(cur); cur = ""; continue; }
    cur += ch;
  }
  result.push(cur);
  return result;
}

// ── Phân loại lỗi khi đọc GCS ────────────────────────────────────────────
// Vì sao cần: trước đây mọi lỗi đọc file tháng đều bị nuốt thành "bỏ qua tháng này",
// nên mất quyền (403), sai thùng, hay sai tên gói đều trả ra total=0 + rows rỗng.
// Người đọc không phân biệt được "tháng này thật sự chưa có số" với "không đọc được" —
// và số 0 đó đi thẳng vào báo cáo. Chỉ đúng MỘT ca được phép nuốt: object không tồn tại.

/** Đúng ca được nuốt: file của tháng đó chưa có trên thùng (404 No such object). */
function isMissingObject(err: any): boolean {
  const code = Number(err?.code ?? err?.response?.status ?? 0);
  const msg = String(err?.message ?? "");
  return code === 404 && /No such object/i.test(msg);
}

/** Mọi lỗi đọc GCS còn lại → lỗi thật, nói rõ nguyên nhân và chỗ phải sửa. */
function gcsReadError(err: any, bucket: string, filePath: string): Error {
  const code = Number(err?.code ?? err?.response?.status ?? 0);
  const msg = String(err?.message ?? err);
  const at = `gs://${bucket}/${filePath}`;
  if (/invalid bucket name/i.test(msg)) {
    return new Error(
      `Tên thùng GCS '${bucket}' sai cú pháp. Kiểm 'gcs_bucket' của dự án trong config/projects.json, ` +
      `hoặc GCS_BUCKET_NAME trong .mcp.json. Lỗi gốc: ${msg}`
    );
  }
  if (code === 403 || /permission|forbidden|access denied/i.test(msg)) {
    return new Error(
      `Không đọc được thùng GCS '${bucket}' (403) — thường là service account trong ` +
      `GOOGLE_SERVICE_ACCOUNT_KEY chưa được cấp quyền đọc thùng của nhà phát hành này. ` +
      `Đây KHÔNG phải "kỳ này không có số". Chỗ đọc: ${at}. Lỗi gốc: ${msg}`
    );
  }
  if (code === 404) {
    return new Error(
      `Thùng GCS '${bucket}' không tồn tại. Kiểm 'gcs_bucket' của dự án trong config/projects.json, ` +
      `hoặc GCS_BUCKET_NAME trong .mcp.json. Chỗ đọc: ${at}. Lỗi gốc: ${msg}`
    );
  }
  if (code === 401 || /invalid_grant|unauthorized|default credentials/i.test(msg)) {
    return new Error(`Không xác thực được với GCS khi đọc ${at}: ${msg}`);
  }
  return new Error(`Lỗi đọc GCS ${at}: ${msg}`);
}

/** Các tháng CÓ file của một gói trong thư mục báo cáo — dùng để phân giải ca rỗng. */
async function listPackageMonths(folder: string, filePrefixes: string[], pkg: string, bucket: string): Promise<string[]> {
  const months = new Set<string>();
  for (const p of filePrefixes) {
    const prefix = `stats/${folder}/${p}_${pkg}_`;
    let files: any[];
    try {
      [files] = await gcs.bucket(bucket).getFiles({ prefix, autoPaginate: false, maxResults: 1000 });
    } catch (err: any) {
      throw gcsReadError(err, bucket, `${prefix}*`);
    }
    for (const f of files) {
      const m = String(f.name).match(/_(\d{6})_/);
      if (m) months.add(m[1]);
    }
  }
  return [...months].sort();
}

/** Gói nào ĐANG có file trong thư mục báo cáo — chỉ để gợi ý trong thông báo lỗi. */
async function listPackagesInFolder(folder: string, filePrefixes: string[], bucket: string): Promise<string[]> {
  const pkgs = new Set<string>();
  for (const p of filePrefixes) {
    try {
      const [files] = await gcs.bucket(bucket).getFiles({ prefix: `stats/${folder}/${p}_`, autoPaginate: false, maxResults: 1000 });
      for (const f of files) {
        const base = String(f.name).split("/").pop() ?? "";
        if (!base.startsWith(`${p}_`)) continue; // 'store_performance_' không được nhận nhầm 'total_store_performance_'
        const rest = base.slice(p.length + 1);
        const cut = rest.search(/_\d{6}_/);
        if (cut > 0) pkgs.add(rest.slice(0, cut));
      }
    } catch { /* chỉ là gợi ý — không có thì thôi */ }
  }
  return [...pkgs].sort();
}

// Tên file theo từng loại báo cáo trong thùng GCS của Play.
const GCS_REPORTS: Record<string, string[]> = {
  ratings: ["ratings"],
  installs: ["installs"],
  store_performance: ["store_performance", "total_store_performance"],
};

/** Kỳ rỗng: tách "sai gói / sai thùng" khỏi "gói đúng nhưng kỳ này chưa có số".
 *
 * Chỉ chạy khi KHÔNG đọc được dòng nào — đường chạy bình thường không tốn thêm lượt gọi.
 * Trả months (kèm count/first/last) nếu gói có dữ liệu loại này; reportMissing=true nếu gói có mặt trong thùng
 * nhưng chưa từng có loại báo cáo này (sản phẩm mới, Google chưa xuất). Ném lỗi CHỈ khi gói
 * không có file nào trong thùng — lúc đó mới đúng là sai tên gói hoặc sai thùng.
 */
async function resolveEmptyPeriod(
  folder: string, pkg: string, bucket: string, months: string[]
): Promise<{ months: string[]; reportMissing: boolean; count?: number; first?: string; last?: string }> {
  const have = await listPackageMonths(folder, GCS_REPORTS[folder], pkg, bucket);
  // Gói chạy nhiều năm có cả trăm tháng — trả gọn (đếm + biên + vài tháng gần nhất),
  // đủ để người đọc biết "gói có dữ liệu, chỉ kỳ hỏi là chưa có" mà không phình kết quả.
  if (have.length) {
    return { months: have.slice(-6), reportMissing: false, count: have.length, first: have[0], last: have[have.length - 1] };
  }

  // Gói có mặt ở loại báo cáo khác → gói + thùng đúng, chỉ là loại này chưa từng được xuất.
  for (const [other, prefixes] of Object.entries(GCS_REPORTS)) {
    if (other === folder) continue;
    const hit = await listPackageMonths(other, prefixes, pkg, bucket);
    if (hit.length) return { months: [], reportMissing: true };
  }

  const others = await listPackagesInFolder(folder, GCS_REPORTS[folder], bucket);
  throw new Error(
    `Thùng '${bucket}' không có file nào của gói '${pkg}' (đã dò cả ${Object.keys(GCS_REPORTS).join(", ")}) — ` +
    `sai tên gói hoặc sai thùng, KHÔNG phải "kỳ này không có số" (đã hỏi các tháng: ${months.join(", ") || "—"}). ` +
    (others.length
      ? `Gói đang có trong thùng này: ${others.join(", ")}. Kiểm 'play_package' + 'gcs_bucket' của dự án trong config/projects.json.`
      : `Thùng này không có file nào cho loại báo cáo '${folder}'.`)
  );
}

// Both scopes: publisher (reviews/IAP/purchases) + reporting (vitals)
const auth = new GoogleAuth({
  keyFile: KEY_FILE,
  scopes: [
    "https://www.googleapis.com/auth/androidpublisher",
    "https://www.googleapis.com/auth/playdeveloperreporting",
  ],
});

async function getToken(): Promise<string> {
  const client = await auth.getClient();
  const res = await client.getAccessToken();
  return res.token!;
}

async function publisherFetch(path: string, options?: RequestInit): Promise<any> {
  const res = await fetch(
    `https://androidpublisher.googleapis.com/androidpublisher/v3${path}`,
    { ...options, headers: { Authorization: `Bearer ${await getToken()}`, "Content-Type": "application/json" } }
  );
  const raw = await res.text();
  if (!res.ok) {
    if (res.status === 403 && raw.includes("SERVICE_DISABLED")) {
      throw new Error(
        "Android Publisher API chưa được bật cho GCP project của service account. " +
        "Bật tại Google Cloud Console, đợi vài phút rồi thử lại."
      );
    }
    if (res.status === 403 && (raw.includes("PERMISSION_DENIED") || raw.toLowerCase().includes("permission"))) {
      throw new Error(
        "Publisher API 403: service account chưa có đủ quyền Play Console để đọc/ghi catalog. " +
        "Để chỉnh giá/gói, cấp quyền Manage orders and subscriptions cùng quyền financial/store phù hợp trong Play Console. " +
        `Raw: ${raw}`
      );
    }
    throw new Error(`Publisher API ${res.status}: ${raw}`);
  }
  if (!raw.trim()) return {};
  try {
    return JSON.parse(raw);
  } catch {
    return raw;
  }
}

function assertWriteAllowed(args: any) {
  if (PLAY_READONLY) throw new Error(READONLY_MESSAGE);
  if (args?.confirm !== true) throw new Error(CONFIRM_MESSAGE);
}

function jsonText(data: any) {
  return { content: [{ type: "text", text: JSON.stringify(data, null, 2) }] };
}

function compactObject<T extends Record<string, any>>(obj: T): T {
  return Object.fromEntries(
    Object.entries(obj).filter(([, value]) => value !== undefined)
  ) as T;
}

function normalizeUpdateMask(updateMask: any): string {
  if (Array.isArray(updateMask)) return updateMask.join(",");
  return String(updateMask ?? "");
}

function regionsVersionValue(regionsVersion: any): string | undefined {
  if (!regionsVersion) return undefined;
  if (typeof regionsVersion === "string") return regionsVersion;
  return regionsVersion.version ? String(regionsVersion.version) : undefined;
}

function buildQuery(params: Record<string, any>): string {
  const search = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value === undefined || value === null || value === "") continue;
    if (key === "regionsVersion") {
      const version = regionsVersionValue(value);
      if (version) search.set("regionsVersion.version", version);
      continue;
    }
    search.set(key, String(value));
  }
  const str = search.toString();
  return str ? `?${str}` : "";
}

function normalizeMoney(input: any): { currencyCode: string; units: string; nanos: number } {
  if (!input) throw new Error("Thiếu price. Cần Money {currencyCode, units, nanos}.");
  if (input.currencyCode && input.units !== undefined) {
    return {
      currencyCode: String(input.currencyCode),
      units: String(input.units),
      nanos: Number(input.nanos ?? 0),
    };
  }
  if ((input.currency || input.currencyCode) && input.priceMicros !== undefined) {
    const micros = Number(input.priceMicros);
    if (!Number.isFinite(micros)) throw new Error("priceMicros không hợp lệ.");
    const units = Math.trunc(micros / 1_000_000);
    const nanos = Math.round((micros - units * 1_000_000) * 1000);
    return {
      currencyCode: String(input.currency ?? input.currencyCode),
      units: String(units),
      nanos,
    };
  }
  throw new Error("Price phải là Money {currencyCode, units, nanos} hoặc legacy Price {currency, priceMicros}.");
}

function moneyToLegacyPrice(input: any): { priceMicros: string; currency: string } {
  if (input?.priceMicros !== undefined && (input.currency || input.currencyCode)) {
    return { priceMicros: String(input.priceMicros), currency: String(input.currency ?? input.currencyCode) };
  }
  const money = normalizeMoney(input);
  const micros = Math.round((Number(money.units) + Number(money.nanos ?? 0) / 1e9) * 1_000_000);
  return { priceMicros: String(micros), currency: money.currencyCode };
}

function firstMoneyFromRegionalConfigs(regionalConfigs: any[]): any | undefined {
  for (const cfg of regionalConfigs ?? []) {
    const price = cfg?.price ?? (cfg?.currencyCode ? cfg : undefined);
    if (price) return normalizeMoney(price);
  }
  return undefined;
}

async function resolveRegionsVersion(pkg: string, regionsVersion: any, regionalConfigs: any[], productTaxCategoryCode?: string): Promise<{ version: string }> {
  const explicit = regionsVersionValue(regionsVersion);
  if (explicit) return { version: explicit };

  const seedPrice = firstMoneyFromRegionalConfigs(regionalConfigs);
  if (!seedPrice) {
    throw new Error("Thiếu regionsVersion và không có regional price để tự lấy regionVersion qua pricing:convertRegionPrices.");
  }

  const data = await publisherFetch(
    `/applications/${pkg}/pricing:convertRegionPrices`,
    { method: "POST", body: JSON.stringify(compactObject({ price: seedPrice, productTaxCategoryCode })) }
  );
  const inferred = data.regionVersion ?? data.regionsVersion;
  const version = regionsVersionValue(inferred);
  if (!version) throw new Error("Không lấy được regionVersion từ pricing:convertRegionPrices.");
  return { version };
}

function normalizeRegionalBasePlanConfig(cfg: any, existing?: any): any {
  if (!cfg?.regionCode) throw new Error("regionalConfigs[] cần regionCode.");
  const priceInput = cfg.price ?? (cfg.currencyCode ? cfg : undefined) ?? existing?.price;
  return {
    ...existing,
    regionCode: String(cfg.regionCode).toUpperCase(),
    newSubscriberAvailability: cfg.newSubscriberAvailability ?? existing?.newSubscriberAvailability ?? true,
    price: normalizeMoney(priceInput),
  };
}

function normalizeRegionalBasePlanConfigs(configs: any[]): any[] {
  if (!Array.isArray(configs) || configs.length === 0) {
    throw new Error("Cần regionalConfigs[] với regionCode và price.");
  }
  return configs.map((cfg) => normalizeRegionalBasePlanConfig(cfg));
}

function normalizeOneTimeRegionalConfig(cfg: any, existing?: any): any {
  if (!cfg?.regionCode) throw new Error("regionalPricingAndAvailabilityConfigs[] cần regionCode.");
  const priceInput = cfg.price ?? (cfg.currencyCode ? cfg : undefined) ?? existing?.price;
  return {
    ...existing,
    regionCode: String(cfg.regionCode).toUpperCase(),
    price: normalizeMoney(priceInput),
    availability: cfg.availability ?? existing?.availability ?? "AVAILABLE",
  };
}

function normalizeOneTimeRegionalConfigs(configs: any[]): any[] {
  if (!Array.isArray(configs) || configs.length === 0) {
    throw new Error("Cần regionalPricingAndAvailabilityConfigs[] với regionCode và price.");
  }
  return configs.map((cfg) => normalizeOneTimeRegionalConfig(cfg));
}

function mergeRegionalConfigs(existingConfigs: any[] = [], incomingConfigs: any[], normalizer: (cfg: any, existing?: any) => any): any[] {
  const map = new Map<string, any>();
  for (const cfg of existingConfigs ?? []) {
    if (cfg?.regionCode) map.set(String(cfg.regionCode).toUpperCase(), cfg);
  }
  for (const cfg of incomingConfigs ?? []) {
    const region = String(cfg?.regionCode ?? "").toUpperCase();
    if (!region) throw new Error("Regional config thiếu regionCode.");
    map.set(region, normalizer(cfg, map.get(region)));
  }
  return [...map.values()];
}

function collectSubscriptionRegionalConfigs(subscription: any): any[] {
  return (subscription?.basePlans ?? []).flatMap((bp: any) => bp.regionalConfigs ?? []);
}

function cleanSubscriptionForWrite(subscription: any): any {
  const clean = JSON.parse(JSON.stringify(subscription));
  delete clean.archived;
  if (Array.isArray(clean.basePlans)) {
    clean.basePlans = clean.basePlans.map((bp: any) => {
      const out = { ...bp };
      delete out.state;
      return out;
    });
  }
  return clean;
}

function cleanOneTimeProductForWrite(product: any): any {
  const clean = JSON.parse(JSON.stringify(product));
  delete clean.regionsVersion;
  if (Array.isArray(clean.purchaseOptions)) {
    clean.purchaseOptions = clean.purchaseOptions.map((po: any) => {
      const out = { ...po };
      delete out.state;
      return out;
    });
  }
  return clean;
}

function normalizeListingsArray(listings: any): any[] {
  if (Array.isArray(listings)) return listings;
  if (listings && typeof listings === "object") {
    return Object.entries(listings).map(([languageCode, value]: any) => ({ languageCode, ...value }));
  }
  throw new Error("Cần listings[] hoặc listings map theo languageCode.");
}

function listingsArrayToLegacyMap(listings: any): Record<string, any> {
  const out: Record<string, any> = {};
  for (const item of normalizeListingsArray(listings)) {
    const language = item.languageCode ?? item.language;
    if (!language) throw new Error("Listing cần languageCode.");
    out[String(language)] = compactObject({
      title: item.title,
      description: item.description,
      benefits: item.benefits,
    });
  }
  return out;
}

function legacyPricesMap(regionalConfigs: any[]): Record<string, any> {
  const out: Record<string, any> = {};
  for (const cfg of regionalConfigs ?? []) {
    if (!cfg?.regionCode) throw new Error("regional price legacy cần regionCode.");
    out[String(cfg.regionCode).toUpperCase()] = moneyToLegacyPrice(cfg.price ?? cfg);
  }
  return out;
}

function buildLegacyInAppProduct(args: any, pkg: string): any {
  const regionalConfigs = args.regionalPricingAndAvailabilityConfigs ?? args.regionalConfigs ?? [];
  return compactObject({
    packageName: pkg,
    sku: args.productId,
    status: args.status ?? "inactive",
    purchaseType: "managedUser",
    defaultPrice: moneyToLegacyPrice(args.defaultPrice ?? args.price ?? regionalConfigs[0]?.price ?? regionalConfigs[0]),
    prices: regionalConfigs.length ? legacyPricesMap(regionalConfigs) : undefined,
    listings: args.listings ? listingsArrayToLegacyMap(args.listings) : undefined,
    defaultLanguage: args.defaultLanguage,
    managedProductTaxesAndComplianceSettings: args.managedProductTaxesAndComplianceSettings,
  });
}

async function reportingFetch(path: string, body?: object): Promise<any> {
  const res = await fetch(
    `https://playdeveloperreporting.googleapis.com/v1beta1${path}`,
    {
      method: body ? "POST" : "GET",
      headers: { Authorization: `Bearer ${await getToken()}`, "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined,
    }
  );
  if (!res.ok) {
    const raw = await res.text();
    if (res.status === 403 && raw.includes("SERVICE_DISABLED")) {
      throw new Error(
        "Play Developer Reporting API chưa được bật cho GCP project. " +
        "Bật tại: https://console.developers.google.com/apis/api/playdeveloperreporting.googleapis.com/overview " +
        "(chọn đúng project của service account), đợi vài phút rồi thử lại."
      );
    }
    // HTML 404 = endpoint không tồn tại; JSON = lỗi API có cấu trúc
    const msg = raw.trim().startsWith("{") ? raw : `${res.status} (endpoint không hợp lệ)`;
    throw new Error(`Reporting API ${res.status}: ${msg}`);
  }
  return res.json();
}

// Fetch all pages from a Reporting API :query endpoint (auto-handles nextPageToken)
async function reportingFetchAll(path: string, body: object): Promise<any[]> {
  const rows: any[] = [];
  let pageToken: string | undefined;
  do {
    const reqBody: any = { ...body };
    if (pageToken) reqBody.pageToken = pageToken;
    const data = await reportingFetch(path, reqBody);
    if (Array.isArray(data.rows)) rows.push(...data.rows);
    pageToken = data.nextPageToken;
  } while (pageToken);
  return rows;
}

// Parse period string → {startDate, endDate} as {year, month, day}
// Supported formats:
//   last-N          → last N days inclusive (e.g. last-5, last-30)
//   YYYY-MM-DD      → single day
//   YYYY-MM-DD:YYYY-MM-DD → explicit date range
//   YYYY-MM         → calendar month
//   YYYY-QN         → calendar quarter
//   YYYY            → calendar year
function parsePeriod(period: string): { start: Record<string, number>; end: Record<string, number> } {
  const now = new Date();

  // last-N
  if (/^last-(\d+)$/.test(period)) {
    const n = Number(period.match(/^last-(\d+)$/)![1]);
    const start = new Date(now);
    start.setDate(start.getDate() - (n - 1));
    return {
      start: { year: start.getFullYear(), month: start.getMonth() + 1, day: start.getDate() },
      end: { year: now.getFullYear(), month: now.getMonth() + 1, day: now.getDate() },
    };
  }

  // YYYY-MM-DD:YYYY-MM-DD
  if (/^\d{4}-\d{2}-\d{2}:\d{4}-\d{2}-\d{2}$/.test(period)) {
    const [s, e] = period.split(":");
    const [sy, sm, sd] = s.split("-").map(Number);
    const [ey, em, ed] = e.split("-").map(Number);
    return { start: { year: sy, month: sm, day: sd }, end: { year: ey, month: em, day: ed } };
  }

  // YYYY-MM-DD
  if (/^\d{4}-\d{2}-\d{2}$/.test(period)) {
    const [y, m, d] = period.split("-").map(Number);
    return { start: { year: y, month: m, day: d }, end: { year: y, month: m, day: d } };
  }

  if (/^\d{4}-Q[1-4]$/.test(period)) {
    const [year, q] = period.split("-Q");
    const quarter = Number(q);
    const startMonth = (quarter - 1) * 3 + 1;
    const endMonth = quarter * 3;
    const endDay = new Date(Number(year), endMonth, 0).getDate();
    return {
      start: { year: Number(year), month: startMonth, day: 1 },
      end: { year: Number(year), month: endMonth, day: endDay },
    };
  }

  if (/^\d{4}-\d{2}$/.test(period)) {
    const [year, month] = period.split("-").map(Number);
    const endDay = new Date(year, month, 0).getDate();
    return {
      start: { year, month, day: 1 },
      end: { year, month, day: endDay },
    };
  }

  if (/^\d{4}$/.test(period)) {
    return {
      start: { year: Number(period), month: 1, day: 1 },
      end: { year: Number(period), month: 12, day: 31 },
    };
  }

  // Default: last 30 days
  const start = new Date(now);
  start.setDate(start.getDate() - 29);
  return {
    start: { year: start.getFullYear(), month: start.getMonth() + 1, day: start.getDate() },
    end: { year: now.getFullYear(), month: now.getMonth() + 1, day: now.getDate() },
  };
}

const MARKET_LANG: Record<string, string> = { JP: "ja", VN: "vi", TW: "zh", ID: "id", US: "en" };
const MARKET_COUNTRY: Record<string, string> = { JP: "JP", VN: "VN", TW: "TW", ID: "ID", US: "US" };

// Generate all YYYYMM strings between two {year,month} points (inclusive)
function monthsInRange(sy: number, sm: number, ey: number, em: number): string[] {
  const months: string[] = [];
  let y = sy, m = sm;
  while (y < ey || (y === ey && m <= em)) {
    months.push(`${y}${String(m).padStart(2, "0")}`);
    if (++m > 12) { m = 1; y++; }
  }
  return months;
}

// Convert period string → array of YYYYMM strings for GCS file lookup
function periodToMonths(period: string): string[] {
  if (/^\d{4}-Q[1-4]$/.test(period)) {
    const [year, q] = period.split("-Q");
    const startMonth = (Number(q) - 1) * 3 + 1;
    return [0, 1, 2].map((i) => {
      const m = startMonth + i;
      return `${year}${String(m).padStart(2, "0")}`;
    });
  }
  if (/^\d{4}-\d{2}$/.test(period)) {
    const [year, month] = period.split("-");
    return [`${year}${month}`];
  }
  if (/^\d{4}$/.test(period)) {
    return Array.from({ length: 12 }, (_, i) => `${period}${String(i + 1).padStart(2, "0")}`);
  }
  // Date-based formats: derive months from parsePeriod
  if (/^last-\d+$/.test(period) || /^\d{4}-\d{2}-\d{2}/.test(period)) {
    const { start, end } = parsePeriod(period);
    return monthsInRange(start.year, start.month, end.year, end.month);
  }
  // Fallback: last month
  const d = new Date();
  d.setMonth(d.getMonth() - 1);
  return [`${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, "0")}`];
}

// Filter GCS rows to an exact date range using the CSV's Date column
function toDateStr(d: Record<string, number>): string {
  return `${d.year}-${String(d.month).padStart(2, "0")}-${String(d.day).padStart(2, "0")}`;
}

function filterRowsByDateRange(
  rows: Record<string, string>[],
  start: Record<string, number>,
  end: Record<string, number>
): Record<string, string>[] {
  if (!rows.length) return rows;
  const dateCol = Object.keys(rows[0]).find((k) => /^date$/i.test(k.trim()));
  if (!dateCol) return rows;
  const startStr = toDateStr(start);
  const endStr = toDateStr(end);
  return rows.filter((row) => {
    let v = (row[dateCol] ?? "").trim();
    // Normalise YYYYMMDD → YYYY-MM-DD
    if (/^\d{8}$/.test(v)) v = `${v.slice(0, 4)}-${v.slice(4, 6)}-${v.slice(6, 8)}`;
    return v >= startStr && v <= endStr;
  });
}

const confirmProperty = {
  type: "boolean",
  description: "Bắt buộc true khi PLAY_READONLY=false để thực hiện thao tác ghi.",
};

const regionsVersionProperty = {
  description: "Optional. String version hoặc {version}. Nếu bỏ trống, tool tự gọi pricing:convertRegionPrices để lấy regionVersion từ price đầu tiên.",
  anyOf: [
    { type: "string" },
    {
      type: "object",
      properties: { version: { type: "string" } },
    },
  ],
};

const moneyProperty = {
  type: "object",
  required: ["currencyCode", "units"],
  properties: {
    currencyCode: { type: "string", description: "ISO 4217, ví dụ USD, JPY, VND." },
    units: { type: "string", description: "Whole units, int64 string." },
    nanos: { type: "number", description: "Fractional amount in nanos, default 0." },
  },
};

const latencyToleranceProperty = {
  type: "string",
  description: "Optional ProductUpdateLatencyTolerance, ví dụ PRODUCT_UPDATE_LATENCY_TOLERANCE_LATENCY_TOLERANT.",
};

const subscriptionRegionalConfigSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["regionCode", "price"],
    properties: {
      regionCode: { type: "string", description: "ISO region code, ví dụ JP, VN, US." },
      newSubscriberAvailability: { type: "boolean", description: "Mặc định giữ giá trị cũ; region mới mặc định true." },
      price: moneyProperty,
    },
  },
};

const oneTimeRegionalConfigSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["regionCode", "price"],
    properties: {
      regionCode: { type: "string", description: "ISO region code, ví dụ JP, VN, US." },
      availability: { type: "string", description: "AVAILABLE | NO_LONGER_AVAILABLE | AVAILABLE_IF_RELEASED | AVAILABLE_FOR_OFFERS_ONLY." },
      price: moneyProperty,
    },
  },
};

const listingsSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["languageCode", "title"],
    properties: {
      languageCode: { type: "string", description: "BCP-47, ví dụ en-US, ja-JP, vi-VN." },
      title: { type: "string" },
      description: { type: "string" },
      benefits: { type: "array", items: { type: "string" } },
    },
  },
};

const server = new Server(
  { name: "play-mcp", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

// Mô tả dựng lúc chạy (ListTools gọi lại mỗi lần) để mã dự án hợp lệ luôn khớp registry.
function projectParam(write: boolean) {
  const codes = playProjects().join(", ");
  return {
    type: "string",
    description: write
      ? `Mã dự án trong config/projects.json — BẮT BUỘC cho tool GHI, không có mặc định (đổi giá sai app là hỏng thật). ` +
        `Bí danh: \`product\`. Mã hợp lệ: ${codes}.`
      : `Mã dự án trong config/projects.json — chọn app để đọc. BỎ TRỐNG thì server lùi về ` +
        `PLAY_PACKAGE_NAME trong .mcp.json, không có nữa thì lùi về default_project; khi đó kết quả mang khối ` +
        `\`product\` với fallback=true kèm note, để không ai đọc nhầm số của app khác. Bí danh: \`product\`. ` +
        `Mã hợp lệ: ${codes}.`,
  };
}

const PRODUCT_ALIAS_PARAM = {
  type: "string",
  description: "Bí danh của `project` (tài liệu kiến trúc đa sản phẩm dùng chữ `product`). Truyền một trong hai.",
};

// Tool GHI: đổi giá gói / bật-tắt base plan trên store thật → bắt buộc chỉ rõ dự án.
const WRITE_TOOLS = new Set([
  "play_set_subscription_price",
  "play_migrate_subscription_prices",
  "play_create_subscription",
  "play_update_subscription",
  "play_activate_subscription_baseplan",
  "play_deactivate_subscription_baseplan",
  "play_create_onetime_product",
  "play_set_onetime_price",
]);

/** Gắn tham số `project` vào mọi tool — server chạy được cho mọi sản phẩm trong registry. */
function withProject(tools: any[]): any[] {
  for (const t of tools) {
    const schema = t.inputSchema ?? (t.inputSchema = { type: "object", properties: {} });
    schema.properties = schema.properties ?? {};
    if (!schema.properties.project) schema.properties.project = projectParam(WRITE_TOOLS.has(t.name));
    if (!schema.properties.product) schema.properties.product = PRODUCT_ALIAS_PARAM;
    if (WRITE_TOOLS.has(t.name)) {
      schema.properties.expect_package = {
        type: "string",
        description: "Tên gói Android bạn ĐANG MUỐN đổi (vd com.example.app). Server so khớp tuyệt đối " +
          "với tên gói mà mã dự án trỏ tới; lệch là không ghi gì. Bắt gõ lại để chặn gõ sai mã dự án.",
      };
      schema.required = Array.from(new Set([...(schema.required ?? []), "project", "expect_package"]));
    }
  }
  return tools;
}

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: withProject([
    {
      name: "play_get_reviews",
      description: "Lấy reviews từ Google Play Store. market: JP|VN|TW|ID|US (bỏ trống = tất cả). rating: 1-5.",
      inputSchema: {
        type: "object",
        properties: {
          market: { type: "string", description: "JP | VN | TW | ID | US" },
          rating: { type: "number", description: "Lọc theo star rating 1-5" },
          limit: { type: "number", description: "Số review tối đa (default 100)" },
        },
      },
    },
    {
      name: "play_get_app_info",
      description: "Lấy store listing info của app (title, short description theo từng ngôn ngữ).",
      inputSchema: { type: "object", properties: {} },
    },
    {
      name: "play_get_crash_rate",
      description: "Lấy crash rate từ Android Vitals. period: 2026-04 | 2026-Q1 | 2026. market: JP|VN|TW|ID|US (bỏ trống = tất cả).",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "2026-04 | 2026-Q1 | 2026" },
          market: { type: "string", description: "JP | VN | TW | ID | US" },
        },
      },
    },
    {
      name: "play_get_anr_rate",
      description: "Lấy ANR rate từ Android Vitals. period: 2026-04 | 2026-Q1 | 2026. market: JP|VN|TW|ID|US (bỏ trống = tất cả).",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "2026-04 | 2026-Q1 | 2026" },
          market: { type: "string", description: "JP | VN | TW | ID | US" },
        },
      },
    },
    {
      name: "play_get_voided_purchases",
      description: "Lấy danh sách purchase bị refund/chargeback/cancel. period: 2026-04 | 2026-Q1 | 2026.",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "2026-04 | 2026-Q1 | 2026" },
        },
      },
    },
    {
      name: "play_get_iap_catalog",
      description: "Lấy danh sách tất cả IAP products và subscription plans (tên, giá, trạng thái).",
      inputSchema: { type: "object", properties: {} },
    },
    {
      name: "play_set_subscription_price",
      description: "GATED WRITE. Đổi regionalConfigs.price của một subscription base plan bằng monetization.subscriptions.patch. Mặc định KHÔNG migrate subscriber hiện tại; chỉ migrate khi migrateExistingSubscribers:true và truyền regionalPriceMigrations.",
      inputSchema: {
        type: "object",
        required: ["productId", "basePlanId", "regionalConfigs"],
        properties: {
          productId: { type: "string", description: "Subscription productId." },
          basePlanId: { type: "string", description: "Base plan cần đổi giá." },
          regionalConfigs: subscriptionRegionalConfigSchema,
          regionsVersion: regionsVersionProperty,
          productTaxCategoryCode: { type: "string", description: "Optional, dùng khi tự infer regionVersion qua convertRegionPrices." },
          migrateExistingSubscribers: { type: "boolean", description: "Optional. Mặc định false. true sẽ gọi basePlans:migratePrices sau khi patch giá." },
          regionalPriceMigrations: {
            type: "array",
            description: "Bắt buộc nếu migrateExistingSubscribers:true. Mỗi item: {regionCode, oldestAllowedPriceVersionTime, priceIncreaseType?}.",
            items: {
              type: "object",
              required: ["regionCode", "oldestAllowedPriceVersionTime"],
              properties: {
                regionCode: { type: "string" },
                oldestAllowedPriceVersionTime: { type: "string", description: "RFC3339 timestamp." },
                priceIncreaseType: { type: "string", description: "PRICE_INCREASE_TYPE_OPT_IN | PRICE_INCREASE_TYPE_OPT_OUT." },
              },
            },
          },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_create_subscription",
      description: "GATED WRITE. Tạo subscription mới bằng monetization.subscriptions.create. Base plan mới ở DRAFT cho tới khi gọi play_activate_subscription_baseplan.",
      inputSchema: {
        type: "object",
        required: ["productId", "listings", "basePlan"],
        properties: {
          productId: { type: "string", description: "Subscription productId mới." },
          listings: listingsSchema,
          basePlan: {
            type: "object",
            required: ["basePlanId", "billingPeriodDuration", "regionalConfigs"],
            properties: {
              basePlanId: { type: "string" },
              billingPeriodDuration: { type: "string", description: "ISO 8601, ví dụ P1M, P1Y." },
              regionalConfigs: subscriptionRegionalConfigSchema,
              autoRenewingBasePlanType: { type: "object", description: "Optional override cho auto-renewing base plan." },
              prepaidBasePlanType: { type: "object", description: "Optional, nếu tạo prepaid base plan." },
              installmentsBasePlanType: { type: "object", description: "Optional, nếu tạo installments base plan." },
              offerTags: { type: "array", items: { type: "object" } },
              otherRegionsConfig: { type: "object" },
            },
          },
          taxAndComplianceSettings: { type: "object" },
          restrictedPaymentCountries: { type: "object" },
          regionsVersion: regionsVersionProperty,
          productTaxCategoryCode: { type: "string", description: "Optional, dùng khi tự infer regionVersion qua convertRegionPrices." },
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_update_subscription",
      description: "GATED WRITE. Sửa listings/basePlans/tax config của subscription bằng monetization.subscriptions.patch. updateMask là bắt buộc để tránh replace nhầm.",
      inputSchema: {
        type: "object",
        required: ["productId", "updateMask"],
        properties: {
          productId: { type: "string" },
          updateMask: { description: "FieldMask string hoặc array, ví dụ listings hoặc basePlans,listings.", anyOf: [{ type: "string" }, { type: "array", items: { type: "string" } }] },
          subscription: { type: "object", description: "Optional raw Subscription body. Tool sẽ gắn packageName/productId và strip output-only state." },
          listings: listingsSchema,
          basePlans: { type: "array", items: { type: "object" } },
          taxAndComplianceSettings: { type: "object" },
          restrictedPaymentCountries: { type: "object" },
          allowMissing: { type: "boolean" },
          regionsVersion: regionsVersionProperty,
          productTaxCategoryCode: { type: "string", description: "Optional, dùng khi tự infer regionVersion qua convertRegionPrices." },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_activate_subscription_baseplan",
      description: "GATED WRITE. Bật bán một subscription base plan bằng monetization.subscriptions.basePlans.activate.",
      inputSchema: {
        type: "object",
        required: ["productId", "basePlanId"],
        properties: {
          productId: { type: "string" },
          basePlanId: { type: "string" },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_deactivate_subscription_baseplan",
      description: "GATED WRITE. Tắt bán một subscription base plan bằng monetization.subscriptions.basePlans.deactivate; subscriber hiện tại vẫn giữ subscription.",
      inputSchema: {
        type: "object",
        required: ["productId", "basePlanId"],
        properties: {
          productId: { type: "string" },
          basePlanId: { type: "string" },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_create_onetime_product",
      description: "GATED WRITE. Tạo/upsert one-time product Lifetime bằng monetization.onetimeproducts.patch (modern). Nếu catalog chỉ dùng legacy inappproducts, đặt apiMode:\"legacy\" để gọi inappproducts.insert.",
      inputSchema: {
        type: "object",
        required: ["productId", "listings"],
        properties: {
          apiMode: { type: "string", enum: ["modern", "legacy"], description: "Default modern. legacy dùng inappproducts." },
          productId: { type: "string" },
          listings: listingsSchema,
          purchaseOption: {
            type: "object",
            description: "Modern one-time purchase option. Required khi apiMode modern.",
            properties: {
              purchaseOptionId: { type: "string", description: "Mặc định buy." },
              regionalPricingAndAvailabilityConfigs: oneTimeRegionalConfigSchema,
              newRegionsConfig: { type: "object" },
              offerTags: { type: "array", items: { type: "object" } },
              taxAndComplianceSettings: { type: "object" },
              buyOption: { type: "object", description: "Mặc định {legacyCompatible:true, multiQuantityEnabled:false}." },
              rentOption: { type: "object" },
            },
          },
          regionalPricingAndAvailabilityConfigs: oneTimeRegionalConfigSchema,
          defaultLanguage: { type: "string", description: "Legacy only." },
          defaultPrice: { description: "Legacy only. Price/Money cho developer checkout currency.", anyOf: [moneyProperty, { type: "object" }] },
          status: { type: "string", description: "Legacy only: active | inactive. Default inactive." },
          autoConvertMissingPrices: { type: "boolean", description: "Legacy only." },
          taxAndComplianceSettings: { type: "object" },
          managedProductTaxesAndComplianceSettings: { type: "object", description: "Legacy only." },
          restrictedPaymentCountries: { type: "object" },
          offerTags: { type: "array", items: { type: "object" } },
          regionsVersion: regionsVersionProperty,
          productTaxCategoryCode: { type: "string", description: "Optional, dùng khi tự infer regionVersion qua convertRegionPrices." },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    {
      name: "play_set_onetime_price",
      description: "GATED WRITE. Đổi giá regional của one-time product. Default dùng monetization.onetimeproducts.patch (modern); apiMode:\"legacy\" dùng inappproducts.update cho Lifetime legacy.",
      inputSchema: {
        type: "object",
        required: ["productId", "regionalPricingAndAvailabilityConfigs"],
        properties: {
          apiMode: { type: "string", enum: ["modern", "legacy"], description: "Default modern. legacy dùng inappproducts." },
          productId: { type: "string" },
          purchaseOptionId: { type: "string", description: "Modern only. Mặc định buy." },
          regionalPricingAndAvailabilityConfigs: oneTimeRegionalConfigSchema,
          defaultPrice: { description: "Legacy only optional Price/Money.", anyOf: [moneyProperty, { type: "object" }] },
          autoConvertMissingPrices: { type: "boolean", description: "Legacy only." },
          regionsVersion: regionsVersionProperty,
          productTaxCategoryCode: { type: "string", description: "Optional, dùng khi tự infer regionVersion qua convertRegionPrices." },
          latencyTolerance: latencyToleranceProperty,
          confirm: confirmProperty,
        },
      },
    },
    // ── Phase B — GCS Bucket ────────────────────────────────────────────
    {
      name: "play_get_ratings_detail",
      description: "Lấy ratings breakdown daily từ GCS bucket. Luôn trả về daily rows. period: last-7 | 2026-05-01:2026-05-19 | 2026-05-19 | 2026-04 | 2026-Q1 | 2026. dimension: country | device | language | os_version | overview.",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "last-N | YYYY-MM-DD | YYYY-MM-DD:YYYY-MM-DD | YYYY-MM | YYYY-QN | YYYY" },
          dimension: { type: "string", description: "country | device | language | os_version | overview (default: country)" },
        },
      },
    },
    {
      name: "play_get_installs_detail",
      description: "Lấy install stats daily từ GCS bucket. Luôn trả về daily rows — tháng/quý tính từ daily. period: last-7 | 2026-05-01:2026-05-19 | 2026-05-19 | 2026-04 | 2026-Q1 | 2026. dimension: country | device | language | os_version | carrier | overview.",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "last-N | YYYY-MM-DD | YYYY-MM-DD:YYYY-MM-DD | YYYY-MM | YYYY-QN | YYYY" },
          dimension: { type: "string", description: "country | device | language | os_version | carrier | overview (default: country)" },
        },
      },
    },
    {
      name: "play_get_store_performance",
      description: "Phễu trang cửa hàng daily từ GCS bucket — trả ĐỦ 3 chỉ số: Store listing visitors, Store listing acquisitions, Store listing conversion rate (thay thế manual TrafficType + Store export). Luôn trả về daily rows. period: last-7 | 2026-05-01:2026-05-19 | 2026-04 | 2026-Q1 | 2026. dimension: traffic_source | country. LƯU Ý dimension=country: Google chỉ ghi nhận thị trường trong ngày khi đạt ≥50 visitors, ngày thấp hơn dồn vào nhãn 'Other' → thị trường nhỏ có thể trông như mất ~99%; đếm số ngày có mặt trước khi tính %. KHÔNG có bảng chéo country × traffic_source (Google không xuất).",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "last-N | YYYY-MM-DD | YYYY-MM-DD:YYYY-MM-DD | YYYY-MM | YYYY-QN | YYYY" },
          dimension: { type: "string", description: "traffic_source | country (default: traffic_source)" },
        },
      },
    },
    {
      name: "play_get_store_traffic_cross",
      description: "[KHÔNG KHẢ DỤNG] Reporting API không có report store acquisitions/traffic source. Dùng play_get_store_performance (GCS) thay thế.",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "last-N | YYYY-MM-DD:YYYY-MM-DD | YYYY-MM | YYYY-QN | YYYY" },
          market: { type: "string", description: "JP | VN | TW | ID | US (bỏ trống = tất cả)" },
          aggregate: { type: "string", description: "daily (default) | full_range" },
        },
      },
    },
    {
      name: "play_get_keyword_installs",
      description: "[KHÔNG KHẢ DỤNG theo market] Không có install theo keyword × market qua API. NHƯNG bản xuất GCS `store_performance_*_traffic_source.csv` CÓ cột `Search term` với keyword thật ở mức TOÀN CẦU (visitors + acquisitions + CR) — lấy qua play_get_store_performance với dimension=traffic_source. Keyword theo từng market thì chỉ có trên Play Console UI.",
      inputSchema: {
        type: "object",
        properties: {
          period: { type: "string", description: "last-N | YYYY-MM-DD:YYYY-MM-DD | YYYY-MM | YYYY-QN | YYYY" },
          market: { type: "string", description: "JP | VN | TW | ID | US (bỏ trống = tất cả)" },
          limit: { type: "number", description: "Số keyword tối đa trả về (default 50, max 200)" },
        },
      },
    },
  ]),
}));

/** Thân xử lý mọi tool. Tách khỏi handler để lượt ĐỌC còn đóng dấu được nguồn sản phẩm. */
async function dispatch(name: string, a: any, args: any, pkg: string): Promise<any> {
  { // khối lồng giữ nguyên thụt lề cũ của thân hàm — tách hàm không kéo theo diff giả
    // ── play_get_reviews ─────────────────────────────────────────────────
    if (name === "play_get_reviews") {
      const { market, rating, limit = 100 } = a;
      const params = new URLSearchParams({
        maxResults: String(Math.min(Number(limit), 100)),
        translationLanguage: "en",
      });
      const data = await publisherFetch(`/applications/${pkg}/reviews?${params}`);
      let reviews: any[] = data.reviews ?? [];

      if (market) {
        const prefix = MARKET_LANG[String(market).toUpperCase()];
        if (prefix) reviews = reviews.filter((r) =>
          (r.comments?.[0]?.userComment?.reviewerLanguage ?? "").startsWith(prefix)
        );
      }
      if (rating) reviews = reviews.filter((r) =>
        r.comments?.[0]?.userComment?.starRating === Number(rating)
      );

      const formatted = reviews.map((r) => {
        const uc = r.comments?.[0]?.userComment ?? {};
        return {
          rating: uc.starRating ?? null,
          text: uc.text ?? "",
          language: uc.reviewerLanguage ?? "",
          date: uc.lastModified?.seconds
            ? new Date(Number(uc.lastModified.seconds) * 1000).toISOString().split("T")[0]
            : null,
          thumbsUp: uc.thumbsUpCount ?? 0,
          device: uc.deviceMetadata?.productName ?? "",
          reviewId: r.reviewId ?? "",
        };
      });

      return { content: [{ type: "text", text: JSON.stringify({ total: formatted.length, market: market ?? "all", reviews: formatted }, null, 2) }] };
    }

    // ── play_get_app_info ────────────────────────────────────────────────
    if (name === "play_get_app_info") {
      // edits.insert chỉ nhận POST — GET vào collection /edits không phải route hợp lệ (trả HTML 404).
      const editRes = await publisherFetch(`/applications/${pkg}/edits`, { method: "POST" });
      const editId = editRes.id;
      try {
        const [details, listings] = await Promise.all([
          publisherFetch(`/applications/${pkg}/edits/${editId}/details`),
          publisherFetch(`/applications/${pkg}/edits/${editId}/listings`),
        ]);
        return {
          content: [{
            type: "text",
            text: JSON.stringify({
              packageName: pkg,
              defaultLanguage: details.defaultLanguage,
              listings: listings.listings?.map((l: any) => ({
                language: l.language,
                title: l.title,
                shortDescription: l.shortDescription,
              })),
            }, null, 2),
          }],
        };
      } finally {
        // edit chỉ để đọc — xoá ngay, không commit, không đụng listing live.
        await publisherFetch(`/applications/${pkg}/edits/${editId}`, { method: "DELETE" }).catch(() => {});
      }
    }

    // ── play_get_crash_rate ──────────────────────────────────────────────
    if (name === "play_get_crash_rate") {
      const { period = "2026-04", market } = a;
      const { start, end } = parsePeriod(period);

      const body: any = {
        dimensions: ["countryCode"],
        metrics: ["crashRate", "crashRate7dUserWeighted", "crashedDistinctUsers", "distinctUsers"],
        timelineSpec: { aggregationPeriod: "DAILY", startTime: start, endTime: end },
      };
      if (market) {
        const cc = MARKET_COUNTRY[String(market).toUpperCase()];
        if (cc) body.filter = `countryCode == "${cc}"`;
      }

      const data = await reportingFetch(
        `/apps/${encodeURIComponent(pkg)}/crashRateMetricSet:query`,
        body
      );

      return { content: [{ type: "text", text: JSON.stringify({ period, market: market ?? "all", rows: data.rows ?? [] }, null, 2) }] };
    }

    // ── play_get_anr_rate ────────────────────────────────────────────────
    if (name === "play_get_anr_rate") {
      const { period = "2026-04", market } = a;
      const { start, end } = parsePeriod(period);

      const body: any = {
        dimensions: ["countryCode"],
        metrics: ["anrRate", "anrRate7dUserWeighted", "anrDistinctUsers", "distinctUsers"],
        timelineSpec: { aggregationPeriod: "DAILY", startTime: start, endTime: end },
      };
      if (market) {
        const cc = MARKET_COUNTRY[String(market).toUpperCase()];
        if (cc) body.filter = `countryCode == "${cc}"`;
      }

      const data = await reportingFetch(
        `/apps/${encodeURIComponent(pkg)}/anrRateMetricSet:query`,
        body
      );

      return { content: [{ type: "text", text: JSON.stringify({ period, market: market ?? "all", rows: data.rows ?? [] }, null, 2) }] };
    }

    // ── play_get_voided_purchases ────────────────────────────────────────
    if (name === "play_get_voided_purchases") {
      const { period = "2026-04" } = a;
      const { start, end } = parsePeriod(period);

      const startMs = new Date(start.year, start.month - 1, start.day).getTime();
      const endMs = new Date(end.year, end.month - 1, end.day, 23, 59, 59).getTime();

      const params = new URLSearchParams({
        startTime: String(startMs),
        endTime: String(endMs),
        maxResults: "1000",
        type: "0", // 0 = all types
      });

      const data = await publisherFetch(`/applications/${pkg}/purchases/voidedpurchases?${params}`);
      const purchases = (data.voidedPurchases ?? []).map((p: any) => ({
        purchaseToken: p.purchaseToken,
        purchaseTimeMillis: p.purchaseTimeMillis,
        voidedTimeMillis: p.voidedTimeMillis,
        voidedSource: p.voidedSource, // 0=user, 1=developer, 2=Google
        voidedReason: p.voidedReason, // 0=other, 1=fraud, 2=friendly_fraud, 3=remorse
        orderId: p.orderId,
        priceAmountMicros: p.priceAmountMicros,
        priceCurrencyCode: p.priceCurrencyCode,
        kind: p.kind,
      }));

      const summary = {
        total: purchases.length,
        bySource: purchases.reduce((acc: any, p: any) => {
          const src = ["user", "developer", "google"][p.voidedSource] ?? String(p.voidedSource);
          acc[src] = (acc[src] ?? 0) + 1;
          return acc;
        }, {}),
        byReason: purchases.reduce((acc: any, p: any) => {
          const reason = ["other", "fraud", "friendly_fraud", "remorse"][p.voidedReason] ?? String(p.voidedReason);
          acc[reason] = (acc[reason] ?? 0) + 1;
          return acc;
        }, {}),
      };

      return { content: [{ type: "text", text: JSON.stringify({ period, summary, purchases }, null, 2) }] };
    }

    // ── play_get_iap_catalog ─────────────────────────────────────────────
    if (name === "play_get_iap_catalog") {
      const subData = await publisherFetch(`/applications/${pkg}/subscriptions?pageSize=500`);

      const iaps: any[] = []; // inappproducts endpoint deprecated — subscriptions is the primary catalog

      const subs = (subData.subscriptions ?? []).map((s: any) => ({
        productId: s.productId,
        listings: s.listings ? Object.entries(s.listings).map(([lang, v]: any) => ({
          lang,
          title: (v as any).title,
          description: (v as any).description,
        })) : [],
        basePlans: (s.basePlans ?? []).map((bp: any) => ({
          basePlanId: bp.basePlanId,
          state: bp.state,
          billingPeriod: bp.autoRenewingBasePlanType?.billingPeriodDuration,
          prices: bp.regionalConfigs?.map((r: any) => ({
            region: r.regionCode,
            price: r.price ? (Number(r.price.units ?? 0) + Number(r.price.nanos ?? 0) / 1e9).toFixed(2) : null,
            currency: r.price?.currencyCode,
          })) ?? [],
        })),
      }));

      return {
        content: [{
          type: "text",
          text: JSON.stringify({ iapCount: iaps.length, subscriptionCount: subs.length, iaps, subscriptions: subs }, null, 2),
        }],
      };
    }

    // ── play_set_subscription_price ─────────────────────────────────────
    if (name === "play_set_subscription_price") {
      assertWriteAllowed(args);
      const {
        productId,
        basePlanId,
        regionalConfigs,
        migrateExistingSubscribers = false,
        regionalPriceMigrations,
        latencyTolerance,
        productTaxCategoryCode,
      } = a;
      if (migrateExistingSubscribers === true && (!Array.isArray(regionalPriceMigrations) || regionalPriceMigrations.length === 0)) {
        throw new Error("migrateExistingSubscribers:true cần regionalPriceMigrations[] để Google Play biết cohort subscriber nào được migrate.");
      }

      const current = await publisherFetch(`/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}`);
      const basePlans = Array.isArray(current.basePlans) ? current.basePlans : [];
      const targetIndex = basePlans.findIndex((bp: any) => bp.basePlanId === basePlanId);
      if (targetIndex < 0) throw new Error(`Không tìm thấy basePlanId "${basePlanId}" trong subscription "${productId}".`);

      const targetBasePlan = {
        ...basePlans[targetIndex],
        regionalConfigs: mergeRegionalConfigs(
          basePlans[targetIndex].regionalConfigs ?? [],
          regionalConfigs,
          normalizeRegionalBasePlanConfig
        ),
      };
      const nextBasePlans = [...basePlans];
      nextBasePlans[targetIndex] = targetBasePlan;

      const regionsVersion = await resolveRegionsVersion(pkg, a.regionsVersion, targetBasePlan.regionalConfigs, productTaxCategoryCode);
      const body = cleanSubscriptionForWrite({ packageName: pkg, productId, basePlans: nextBasePlans });
      const updated = await publisherFetch(
        `/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}${buildQuery({
          updateMask: "basePlans",
          regionsVersion,
          latencyTolerance,
        })}`,
        { method: "PATCH", body: JSON.stringify(body) }
      );

      let migration: any = null;
      if (migrateExistingSubscribers === true) {
        migration = await publisherFetch(
          `/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}/basePlans/${encodeURIComponent(basePlanId)}:migratePrices`,
          {
            method: "POST",
            body: JSON.stringify(compactObject({
              regionalPriceMigrations,
              regionsVersion,
              latencyTolerance,
            })),
          }
        );
      }

      return jsonText({
        subscription: updated,
        migratedExistingSubscribers: migrateExistingSubscribers === true,
        migration,
      });
    }

    // ── play_create_subscription ─────────────────────────────────────────
    if (name === "play_create_subscription") {
      assertWriteAllowed(args);
      const { productId, taxAndComplianceSettings, restrictedPaymentCountries, productTaxCategoryCode } = a;
      const basePlanInput = a.basePlan ?? {};
      const regionalConfigs = normalizeRegionalBasePlanConfigs(basePlanInput.regionalConfigs);
      const regionsVersion = await resolveRegionsVersion(pkg, a.regionsVersion, regionalConfigs, productTaxCategoryCode);

      const basePlan: any = compactObject({
        basePlanId: basePlanInput.basePlanId,
        regionalConfigs,
        offerTags: basePlanInput.offerTags,
        otherRegionsConfig: basePlanInput.otherRegionsConfig,
      });

      if (basePlanInput.prepaidBasePlanType) {
        basePlan.prepaidBasePlanType = basePlanInput.prepaidBasePlanType;
      } else if (basePlanInput.installmentsBasePlanType) {
        basePlan.installmentsBasePlanType = basePlanInput.installmentsBasePlanType;
      } else {
        basePlan.autoRenewingBasePlanType = compactObject({
          ...(basePlanInput.autoRenewingBasePlanType ?? {}),
          billingPeriodDuration: basePlanInput.autoRenewingBasePlanType?.billingPeriodDuration ?? basePlanInput.billingPeriodDuration,
        });
      }

      const body = compactObject({
        packageName: pkg,
        productId,
        listings: normalizeListingsArray(a.listings),
        basePlans: [basePlan],
        taxAndComplianceSettings,
        restrictedPaymentCountries,
      });

      return jsonText(await publisherFetch(
        `/applications/${pkg}/subscriptions${buildQuery({ productId, regionsVersion })}`,
        { method: "POST", body: JSON.stringify(body) }
      ));
    }

    // ── play_update_subscription ─────────────────────────────────────────
    if (name === "play_update_subscription") {
      assertWriteAllowed(args);
      const {
        productId,
        allowMissing,
        productTaxCategoryCode,
        latencyTolerance,
        taxAndComplianceSettings,
        restrictedPaymentCountries,
      } = a;
      const updateMask = normalizeUpdateMask(a.updateMask);
      if (!updateMask) throw new Error("play_update_subscription cần updateMask.");

      const bodyInput: any = {
        ...(a.subscription ?? {}),
        packageName: pkg,
        productId,
      };
      if (a.listings !== undefined) bodyInput.listings = normalizeListingsArray(a.listings);
      if (a.basePlans !== undefined) bodyInput.basePlans = a.basePlans;
      if (taxAndComplianceSettings !== undefined) bodyInput.taxAndComplianceSettings = taxAndComplianceSettings;
      if (restrictedPaymentCountries !== undefined) bodyInput.restrictedPaymentCountries = restrictedPaymentCountries;

      const seedRegionalConfigs = collectSubscriptionRegionalConfigs(bodyInput);
      let current: any | undefined;
      if (!regionsVersionValue(a.regionsVersion) && seedRegionalConfigs.length === 0) {
        current = await publisherFetch(`/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}`);
      }
      const regionsVersion = await resolveRegionsVersion(pkg,
        a.regionsVersion,
        seedRegionalConfigs.length ? seedRegionalConfigs : collectSubscriptionRegionalConfigs(current),
        productTaxCategoryCode
      );

      return jsonText(await publisherFetch(
        `/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}${buildQuery({
          updateMask,
          regionsVersion,
          allowMissing,
          latencyTolerance,
        })}`,
        { method: "PATCH", body: JSON.stringify(cleanSubscriptionForWrite(bodyInput)) }
      ));
    }

    // ── play_activate/deactivate_subscription_baseplan ───────────────────
    if (name === "play_activate_subscription_baseplan" || name === "play_deactivate_subscription_baseplan") {
      assertWriteAllowed(args);
      const { productId, basePlanId, latencyTolerance } = a;
      const action = name === "play_activate_subscription_baseplan" ? "activate" : "deactivate";
      return jsonText(await publisherFetch(
        `/applications/${pkg}/subscriptions/${encodeURIComponent(productId)}/basePlans/${encodeURIComponent(basePlanId)}:${action}`,
        { method: "POST", body: JSON.stringify(compactObject({ latencyTolerance })) }
      ));
    }

    // ── play_create_onetime_product ──────────────────────────────────────
    if (name === "play_create_onetime_product") {
      assertWriteAllowed(args);
      const { productId, apiMode = "modern", productTaxCategoryCode, latencyTolerance } = a;

      if (apiMode === "legacy") {
        const body = buildLegacyInAppProduct(a, pkg);
        return jsonText(await publisherFetch(
          `/applications/${pkg}/inappproducts${buildQuery({ autoConvertMissingPrices: a.autoConvertMissingPrices })}`,
          { method: "POST", body: JSON.stringify(body) }
        ));
      }

      const purchaseOptionInput = a.purchaseOption ?? {};
      const regionalConfigs = normalizeOneTimeRegionalConfigs(
        purchaseOptionInput.regionalPricingAndAvailabilityConfigs ?? a.regionalPricingAndAvailabilityConfigs
      );
      const regionsVersion = await resolveRegionsVersion(pkg, a.regionsVersion, regionalConfigs, productTaxCategoryCode);
      const purchaseOption: any = compactObject({
        purchaseOptionId: purchaseOptionInput.purchaseOptionId ?? "buy",
        regionalPricingAndAvailabilityConfigs: regionalConfigs,
        newRegionsConfig: purchaseOptionInput.newRegionsConfig,
        offerTags: purchaseOptionInput.offerTags,
        taxAndComplianceSettings: purchaseOptionInput.taxAndComplianceSettings,
      });
      if (purchaseOptionInput.rentOption) {
        purchaseOption.rentOption = purchaseOptionInput.rentOption;
      } else {
        purchaseOption.buyOption = purchaseOptionInput.buyOption ?? { legacyCompatible: true, multiQuantityEnabled: false };
      }

      const body = compactObject({
        packageName: pkg,
        productId,
        listings: normalizeListingsArray(a.listings),
        purchaseOptions: [purchaseOption],
        taxAndComplianceSettings: a.taxAndComplianceSettings,
        restrictedPaymentCountries: a.restrictedPaymentCountries,
        offerTags: a.offerTags,
      });
      const updateMask = ["listings", "purchaseOptions"];
      if (a.taxAndComplianceSettings !== undefined) updateMask.push("taxAndComplianceSettings");
      if (a.restrictedPaymentCountries !== undefined) updateMask.push("restrictedPaymentCountries");
      if (a.offerTags !== undefined) updateMask.push("offerTags");

      return jsonText(await publisherFetch(
        `/applications/${pkg}/onetimeproducts/${encodeURIComponent(productId)}${buildQuery({
          updateMask: updateMask.join(","),
          regionsVersion,
          allowMissing: true,
          latencyTolerance,
        })}`,
        { method: "PATCH", body: JSON.stringify(body) }
      ));
    }

    // ── play_set_onetime_price ───────────────────────────────────────────
    if (name === "play_set_onetime_price") {
      assertWriteAllowed(args);
      const { productId, apiMode = "modern", latencyTolerance, productTaxCategoryCode } = a;
      const regionalConfigs = a.regionalPricingAndAvailabilityConfigs;

      if (apiMode === "legacy") {
        const current = await publisherFetch(`/applications/${pkg}/inappproducts/${encodeURIComponent(productId)}`);
        const nextPrices = { ...(current.prices ?? {}), ...legacyPricesMap(regionalConfigs) };
        const body = {
          ...current,
          prices: nextPrices,
          defaultPrice: a.defaultPrice ? moneyToLegacyPrice(a.defaultPrice) : current.defaultPrice,
        };
        return jsonText(await publisherFetch(
          `/applications/${pkg}/inappproducts/${encodeURIComponent(productId)}${buildQuery({
            autoConvertMissingPrices: a.autoConvertMissingPrices,
            latencyTolerance,
          })}`,
          { method: "PUT", body: JSON.stringify(body) }
        ));
      }

      const current = await publisherFetch(`/applications/${pkg}/oneTimeProducts/${encodeURIComponent(productId)}`);
      const purchaseOptionId = a.purchaseOptionId ?? "buy";
      const purchaseOptions = Array.isArray(current.purchaseOptions) ? current.purchaseOptions : [];
      const targetIndex = purchaseOptions.findIndex((po: any) => po.purchaseOptionId === purchaseOptionId);
      if (targetIndex < 0) throw new Error(`Không tìm thấy purchaseOptionId "${purchaseOptionId}" trong one-time product "${productId}".`);

      const targetPurchaseOption = {
        ...purchaseOptions[targetIndex],
        regionalPricingAndAvailabilityConfigs: mergeRegionalConfigs(
          purchaseOptions[targetIndex].regionalPricingAndAvailabilityConfigs ?? [],
          regionalConfigs,
          normalizeOneTimeRegionalConfig
        ),
      };
      const nextPurchaseOptions = [...purchaseOptions];
      nextPurchaseOptions[targetIndex] = targetPurchaseOption;
      const regionsVersion = await resolveRegionsVersion(pkg, a.regionsVersion, targetPurchaseOption.regionalPricingAndAvailabilityConfigs, productTaxCategoryCode);
      const body = cleanOneTimeProductForWrite({
        packageName: pkg,
        productId,
        purchaseOptions: nextPurchaseOptions,
      });

      return jsonText(await publisherFetch(
        `/applications/${pkg}/onetimeproducts/${encodeURIComponent(productId)}${buildQuery({
          updateMask: "purchaseOptions",
          regionsVersion,
          latencyTolerance,
        })}`,
        { method: "PATCH", body: JSON.stringify(body) }
      ));
    }

    // ── play_get_ratings_detail (Phase B — GCS) ──────────────────────────
    if (name === "play_get_ratings_detail") {
      const bucket = bucketFor(a);
      if (!bucket) throw new Error("Chưa có bucket GCS: khai `gcs_bucket` cho dự án trong config/projects.json hoặc GCS_BUCKET_NAME trong .mcp.json");
      const { period = "last-30", dimension = "country" } = a;
      const validDims = ["country", "device", "language", "os_version", "overview"];
      const dim = validDims.includes(dimension) ? dimension : "country";
      const { start, end } = parsePeriod(period);
      const months = periodToMonths(period);
      const allRows: Record<string, string>[] = [];
      const missing: string[] = [];
      for (const month of months) {
        const path = `stats/ratings/ratings_${pkg}_${month}_${dim}.csv`;
        try {
          allRows.push(...await readGcsCsv(path, bucket));
        } catch (err: any) {
          // Chỉ nuốt ca "tháng đó chưa có file"; 403 / sai thùng / sai gói phải nổi lên.
          if (!isMissingObject(err)) throw gcsReadError(err, bucket, path);
          missing.push(month);
        }
      }
      const rows = filterRowsByDateRange(allRows, start, end);
      const out: Record<string, unknown> = { period, dimension: dim, total: rows.length };
      if (missing.length) out.months_missing = missing;
      if (!allRows.length) {
        // Rỗng: hoặc sai gói/thùng (ném lỗi), hoặc gói đúng mà kỳ này chưa có số (nói rõ có tháng nào).
        const probe = await resolveEmptyPeriod("ratings", pkg, bucket, months);
        if (!probe.reportMissing) {
          out.months_available = { count: probe.count, first: probe.first, last: probe.last, recent: probe.months };
        }
        out.note = probe.reportMissing
          ? `Gói '${pkg}' có mặt trong thùng nhưng chưa từng có báo cáo ratings nào — Google chưa xuất loại này cho app.`
          : `Gói '${pkg}' có dữ liệu ratings, nhưng không có tháng nào của kỳ '${period}' — kỳ này thật sự chưa có số.`;
      }
      out.rows = rows;
      return { content: [{ type: "text", text: JSON.stringify(out, null, 2) }] };
    }

    // ── play_get_installs_detail (Phase B — GCS) ─────────────────────────
    if (name === "play_get_installs_detail") {
      const bucket = bucketFor(a);
      if (!bucket) throw new Error("Chưa có bucket GCS: khai `gcs_bucket` cho dự án trong config/projects.json hoặc GCS_BUCKET_NAME trong .mcp.json");
      const { period = "last-30", dimension = "country" } = a;
      const validDims = ["country", "device", "language", "os_version", "carrier", "app_version", "overview"];
      const dim = validDims.includes(dimension) ? dimension : "country";
      const { start, end } = parsePeriod(period);
      const months = periodToMonths(period);
      const allRows: Record<string, string>[] = [];
      const missing: string[] = [];
      for (const month of months) {
        const path = `stats/installs/installs_${pkg}_${month}_${dim}.csv`;
        try {
          allRows.push(...await readGcsCsv(path, bucket));
        } catch (err: any) {
          // Chỉ nuốt ca "tháng đó chưa có file"; 403 / sai thùng / sai gói phải nổi lên.
          if (!isMissingObject(err)) throw gcsReadError(err, bucket, path);
          missing.push(month);
        }
      }
      const rows = filterRowsByDateRange(allRows, start, end);
      const out: Record<string, unknown> = { period, dimension: dim, total: rows.length };
      if (missing.length) out.months_missing = missing;
      if (!allRows.length) {
        const probe = await resolveEmptyPeriod("installs", pkg, bucket, months);
        if (!probe.reportMissing) {
          out.months_available = { count: probe.count, first: probe.first, last: probe.last, recent: probe.months };
        }
        out.note = probe.reportMissing
          ? `Gói '${pkg}' có mặt trong thùng nhưng chưa từng có báo cáo installs nào — Google chưa xuất loại này cho app.`
          : `Gói '${pkg}' có dữ liệu installs, nhưng không có tháng nào của kỳ '${period}' — kỳ này thật sự chưa có số.`;
      }
      out.rows = rows;
      return { content: [{ type: "text", text: JSON.stringify(out, null, 2) }] };
    }

    // ── play_get_store_performance (Phase B — GCS) ────────────────────────
    if (name === "play_get_store_performance") {
      const bucket = bucketFor(a);
      if (!bucket) throw new Error("Chưa có bucket GCS: khai `gcs_bucket` cho dự án trong config/projects.json hoặc GCS_BUCKET_NAME trong .mcp.json");
      const { period = "last-30", dimension = "traffic_source" } = a;
      const dim = dimension === "country" ? "country" : "traffic_source";
      const { start, end } = parsePeriod(period);
      const months = periodToMonths(period);
      const allRows: Record<string, string>[] = [];
      const fellBack: string[] = [];
      const missing: string[] = [];
      for (const month of months) {
        // Phễu ĐẦY ĐỦ (visitors + acquisitions + conversion rate). Biến thể `total_`
        // chỉ có 1 cột acquisitions, phủ ít thị trường hơn và tự lệch với chính nó
        // (đối chiếu 07/2026: country 60.945 vs traffic_source 60.847) → chỉ dùng khi
        // tháng đó không có file phễu đầy đủ.
        const full = `stats/store_performance/store_performance_${pkg}_${month}_${dim}.csv`;
        const totalOnly = `stats/store_performance/total_store_performance_${pkg}_${month}_${dim}.csv`;
        try {
          allRows.push(...await readGcsCsv(full, bucket));
        } catch (errFull: any) {
          // Chỉ "chưa có file phễu đầy đủ" mới được hạ xuống biến thể total_;
          // 403 / sai thùng là lỗi thật, hạ cấp im lặng sẽ đẻ ra số 0 giả.
          if (!isMissingObject(errFull)) throw gcsReadError(errFull, bucket, full);
          try {
            allRows.push(...await readGcsCsv(totalOnly, bucket));
            fellBack.push(month);
          } catch (errTotal: any) {
            if (!isMissingObject(errTotal)) throw gcsReadError(errTotal, bucket, totalOnly);
            missing.push(month);
          }
        }
      }
      const rows = filterRowsByDateRange(allRows, start, end);
      const out: Record<string, unknown> = { period, dimension: dim, total: rows.length };
      if (missing.length) out.months_missing = missing;
      if (!allRows.length) {
        const probe = await resolveEmptyPeriod("store_performance", pkg, bucket, months);
        if (!probe.reportMissing) {
          out.months_available = { count: probe.count, first: probe.first, last: probe.last, recent: probe.months };
        }
        out.note = probe.reportMissing
          ? `Gói '${pkg}' có mặt trong thùng nhưng chưa từng có báo cáo store performance nào — Google chưa xuất loại này cho app.`
          : `Gói '${pkg}' có dữ liệu store performance, nhưng không có tháng nào của kỳ '${period}' — kỳ này thật sự chưa có số.`;
      }
      if (fellBack.length) {
        out.warning = `Các tháng ${fellBack.join(", ")} không có file phễu đầy đủ nên đọc từ biến thể total_ ` +
          `(chỉ có acquisitions, KHÔNG có visitors/conversion rate, phủ ít thị trường hơn) — không trộn với các tháng khác.`;
      }
      if (dim === "country") {
        out.caveat = "Google chỉ ghi nhận một thị trường trong ngày khi thị trường đó đạt tối thiểu 50 visitors; " +
          "ngày thấp hơn bị dồn vào nhãn 'Other'. Thị trường nhỏ vì vậy có thể trông như mất ~99% dù chỉ tụt dưới ngưỡng — " +
          "đếm số ngày có mặt của thị trường trong kỳ trước khi tính %. Nhãn 'Other' (đuôi dưới ngưỡng, thành phần đổi theo kỳ) " +
          "và 'ZZ' (không xác định vị trí) phải loại khỏi mọi tổng theo thị trường.";
      }
      out.rows = rows;
      return { content: [{ type: "text", text: JSON.stringify(out, null, 2) }] };
    }

    // ── play_get_store_traffic_cross ────────────────────────────────────
    // KHÔNG khả dụng: Play Developer Reporting API không có report store
    // performance / acquisitions. Dữ liệu traffic source nằm trong GCS export.
    if (name === "play_get_store_traffic_cross") {
      return {
        content: [{
          type: "text",
          text: "Tool này không khả dụng: Play Developer Reporting API không cung cấp dữ liệu store acquisitions/traffic source. " +
            "Dùng `play_get_store_performance` (đọc từ GCS export) để lấy visitor/acquisition theo traffic source hoặc country.",
        }],
        isError: true,
      };
    }

    // ── play_get_keyword_installs ───────────────────────────────────────
    // KHÔNG khả dụng: dữ liệu install theo search term/keyword chỉ xem được
    // trên Play Console UI (Acquisition > Search terms), không export qua
    // Reporting API hay GCS bucket.
    if (name === "play_get_keyword_installs") {
      return {
        content: [{
          type: "text",
          text: "Tool này không khả dụng cho lát keyword × market. Nhưng keyword CÓ ở mức toàn cầu: bản xuất GCS " +
            "`store_performance_{package}_{YYYYMM}_traffic_source.csv` có cột `Search term` với keyword thật kèm " +
            "visitors + acquisitions + conversion rate — gọi `play_get_store_performance` với dimension=traffic_source " +
            "rồi gộp theo cột Search term (lọc Traffic source = 'Google Play search' cho phần organic). " +
            "Keyword tách theo từng market thì chỉ có trên Play Console UI (Acquisition reports > Search terms).",
        }],
        isError: true,
      };
    }

    return { content: [{ type: "text", text: `Unknown tool: ${name}` }] };
  }
}

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args } = req.params;
  const a = (args ?? {}) as any;

  try {
    // Nhánh GHI: phải chỉ rõ dự án + gõ lại tên gói (resolvePkgWrite) — không có mặc định.
    // Nhánh ĐỌC: vẫn có bậc thang mặc định, nhưng kết quả luôn mang khối `product` nói rõ
    // app nào và chốt bằng đường nào, để "bỏ trống" không còn là lựa chọn vô hình.
    if (WRITE_TOOLS.has(name)) return await dispatch(name, a, args, resolvePkgWrite(a));
    const target = resolveReadTarget(a);
    return stampProduct(await dispatch(name, a, args, target.pkg), target);
  } catch (err: any) {
    return { content: [{ type: "text", text: `Lỗi: ${err.message}` }], isError: true };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
