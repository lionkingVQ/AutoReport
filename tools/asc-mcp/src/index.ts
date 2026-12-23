import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import jwt from "jsonwebtoken";
import fs from "fs";
import path from "path";
import zlib from "zlib";
import { promisify } from "util";

const gunzip = promisify(zlib.gunzip);
// App id KHÔNG có giá trị mặc định trong mã nguồn. Nhóm tool này có cả thao tác GHI
// (đổi giá gói/đăng ký, tạo CPP) — một mặc định ẩn nghĩa là app khác cùng tổ chức gọi
// tool mà quên truyền appId sẽ tác động lên app của dự án hiện tại mà không báo gì.
// Nguồn: biến môi trường ASC_APP_ID khai trong .mcp.json. Thiếu → báo lỗi rõ ràng.
const DEFAULT_APP_ID = process.env.ASC_APP_ID?.trim() || "";

function requireAppId(appId?: string): string {
  const v = (appId ?? DEFAULT_APP_ID).trim();
  if (!v) {
    throw new Error(
      "Thiếu appId: truyền tham số appId, hoặc khai ASC_APP_ID trong .mcp.json (env của server app-store-connect). " +
      "Server này KHÔNG có app mặc định — xem docs/plan-product-agnostic-migration.md §P5-1."
    );
  }
  return v;
}
const READONLY_MESSAGE = "Read-only đang bật — để chỉnh giá/gói/CPP, set ASC_READONLY=false trong .mcp.json rồi restart.";
const CONFIRM_MESSAGE = "Cần confirm:true để thực hiện thao tác ghi lên store thật.";

type AscKeyType = "team" | "individual";

type AscAccountConfig = {
  name: string;
  keyId: string;
  issuerId: string;
  p8Path: string;
  keyType: AscKeyType;
};

type AscAccount = AscAccountConfig & {
  privateKey: string;
};

function normalizeKeyType(value: unknown): AscKeyType {
  return String(value ?? "team").toLowerCase() === "individual" ? "individual" : "team";
}

type JsonApiResource = {
  id?: string;
  type?: string;
  attributes?: Record<string, any>;
  relationships?: Record<string, any>;
};

function resolveRepoPath(filePath: string): string {
  return path.isAbsolute(filePath) ? filePath : path.resolve(process.cwd(), filePath);
}

function loadAccounts(): AscAccount[] {
  const accountsPath = process.env.ASC_ACCOUNTS_PATH;
  let configs: AscAccountConfig[];

  if (accountsPath && fs.existsSync(resolveRepoPath(accountsPath))) {
    const raw = fs.readFileSync(resolveRepoPath(accountsPath), "utf-8");
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed)) {
      throw new Error("ASC_ACCOUNTS_PATH phải trỏ tới JSON array [{name,keyId,issuerId,p8Path}, ...].");
    }
    configs = parsed.map((item: any, idx: number) => ({
      name: String(item.name ?? `account-${idx + 1}`),
      keyId: String(item.keyId ?? ""),
      issuerId: String(item.issuerId ?? ""),
      p8Path: String(item.p8Path ?? ""),
      keyType: normalizeKeyType(item.keyType),
    }));
  } else {
    configs = [
      {
        name: process.env.ASC_ACCOUNT_NAME ?? "default",
        keyId: process.env.ASC_KEY_ID ?? "",
        issuerId: process.env.ASC_ISSUER_ID ?? "",
        p8Path: process.env.ASC_P8_PATH ?? "",
        keyType: normalizeKeyType(process.env.ASC_KEY_TYPE),
      },
    ];
  }

  const accounts = configs.map((cfg) => {
    // Individual keys (Users and Access > Integrations > Individual Keys) sign with sub:"user"
    // and do not use an Issuer ID; Team keys require issuerId.
    const needIssuer = cfg.keyType !== "individual";
    if (!cfg.keyId || !cfg.p8Path || (needIssuer && !cfg.issuerId)) {
      const fields = needIssuer ? "keyId, issuerId, p8Path" : "keyId, p8Path";
      throw new Error(`Thiếu cấu hình ASC cho account "${cfg.name}". Cần ${fields}.`);
    }
    return {
      ...cfg,
      privateKey: fs.readFileSync(resolveRepoPath(cfg.p8Path), "utf-8"),
    };
  });

  if (accounts.length === 0) throw new Error("Không có account App Store Connect khả dụng.");
  return accounts;
}

const ACCOUNTS = loadAccounts();
const ASC_READONLY = (process.env.ASC_READONLY ?? "true").toLowerCase() !== "false";
const TOKEN_CACHE = new Map<string, { token: string; expiresAt: number }>();

function getAccount(accountName?: string): AscAccount {
  if (!accountName) return ACCOUNTS[0];
  const account = ACCOUNTS.find((item) => item.name === accountName);
  if (!account) {
    const names = ACCOUNTS.map((item) => item.name).join(", ");
    throw new Error(`Không tìm thấy account "${accountName}". Account khả dụng: ${names}`);
  }
  return account;
}

function getToken(accountName?: string): string {
  const account = getAccount(accountName);
  const cached = TOKEN_CACHE.get(account.name);
  if (cached && cached.expiresAt > Date.now()) return cached.token;
  const issuedAt = Math.floor(Date.now() / 1000) - 60;

  const payload =
    account.keyType === "individual"
      ? { sub: "user", aud: "appstoreconnect-v1", iat: issuedAt }
      : { iss: account.issuerId, aud: "appstoreconnect-v1", iat: issuedAt };

  const token = jwt.sign(
    payload,
    account.privateKey,
    { algorithm: "ES256", expiresIn: "20m", header: { alg: "ES256", kid: account.keyId, typ: "JWT" } }
  );
  TOKEN_CACHE.set(account.name, { token, expiresAt: Date.now() + 18 * 60 * 1000 });
  return token;
}

function ascUrl(pathOrUrl: string): string {
  if (pathOrUrl.startsWith("https://")) return pathOrUrl;
  if (/^\/v\d+\//.test(pathOrUrl)) return `https://api.appstoreconnect.apple.com${pathOrUrl}`;
  return `https://api.appstoreconnect.apple.com/v1${pathOrUrl}`;
}

async function ascFetch(pathOrUrl: string, opts: RequestInit = {}, accountName?: string) {
  const account = getAccount(accountName);
  let lastStatus = 0;
  let lastBody = "";

  for (let attempt = 0; attempt < 3; attempt++) {
    const res = await fetch(ascUrl(pathOrUrl), {
      ...opts,
      headers: {
        Authorization: `Bearer ${getToken(account.name)}`,
        "Content-Type": "application/json",
        ...(opts.headers ?? {}),
      },
    });
    if (res.ok) {
      if (res.status === 204) return {};
      return res.json();
    }

    lastStatus = res.status;
    lastBody = await res.text();
    if (res.status === 401 && attempt < 2) {
      TOKEN_CACHE.delete(account.name);
      await new Promise((resolve) => setTimeout(resolve, 300 * (attempt + 1)));
      continue;
    }
    break;
  }

  throw new Error(`ASC ${lastStatus}: ${lastBody}`);
}

async function ascFetchRaw(url: string): Promise<Buffer> {
  // Analytics segment URLs are pre-signed (auth embedded in the query string).
  // Adding an Authorization header makes Apple's storage reject the request (400),
  // so fetch the URL raw and only retry on transient 429/5xx.
  let lastStatus = 0;
  let lastBody = "";

  for (let attempt = 0; attempt < 3; attempt++) {
    const res = await fetch(url);
    if (res.ok) return Buffer.from(await res.arrayBuffer());

    lastStatus = res.status;
    lastBody = await res.text();
    if ((res.status === 429 || res.status >= 500) && attempt < 2) {
      await new Promise((resolve) => setTimeout(resolve, 300 * (attempt + 1)));
      continue;
    }
    break;
  }

  throw new Error(`Download ${lastStatus}: ${lastBody}`);
}

function assertWriteAllowed(args: any) {
  if (ASC_READONLY) throw new Error(READONLY_MESSAGE);
  if (args?.confirm !== true) throw new Error(CONFIRM_MESSAGE);
}

function jsonText(data: any) {
  return { content: [{ type: "text", text: JSON.stringify(data, null, 2) }] };
}

function asArray(data: any): JsonApiResource[] {
  return Array.isArray(data?.data) ? data.data : [];
}

function relationshipId(resource: JsonApiResource, key: string): string | undefined {
  return resource.relationships?.[key]?.data?.id;
}

function buildQuery(params: Record<string, string | number | boolean | undefined>): string {
  const search = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== "") search.set(key, String(value));
  }
  const str = search.toString();
  return str ? `?${str}` : "";
}

async function resolveAppId(appIdOrName?: string, account?: string): Promise<string> {
  appIdOrName = requireAppId(appIdOrName);
  if (/^\d+$/.test(appIdOrName)) return appIdOrName;
  const data = await ascFetch("/apps?limit=50", {}, account);
  const apps: any[] = data.data ?? [];
  const q = appIdOrName.toLowerCase();
  const match = apps.find((a: any) =>
    a.attributes?.name?.toLowerCase().includes(q) ||
    a.attributes?.bundleId?.toLowerCase().includes(q)
  );
  if (!match) {
    const names = apps.map((a: any) => `${a.attributes?.name} (${a.id})`).join(", ");
    throw new Error(`Không tìm thấy app "${appIdOrName}". Apps có sẵn: ${names}`);
  }
  return match.id;
}

async function paginate(path: string, account?: string, maxItems = 500): Promise<JsonApiResource[]> {
  const items: JsonApiResource[] = [];
  let nextPath: string | undefined = path;

  while (nextPath && items.length < maxItems) {
    const data = await ascFetch(nextPath, {}, account);
    items.push(...asArray(data));
    const nextUrl = data.links?.next;
    nextPath = nextUrl ? nextUrl : undefined;
  }

  return items.slice(0, maxItems);
}

const REVIEW_DATE_RANGE_PAGE_LIMIT = 100;
const REVIEW_DATE_RANGE_MAX_PAGES = 50;

type DateBounds = { min: string | null; max: string | null };

type ReviewDateRange = {
  from?: string;
  to?: string;
  start: string;
  end: string;
};

type ReviewDateRangePageResult = {
  items: JsonApiResource[];
  pagesFetched: number;
  scannedReviews: number;
  missingCreatedDate: number;
  pageCapHit: boolean;
  stoppedEarly: boolean;
  stopReason: string;
  dateRangeCovered: DateBounds;
  scanCoverage: DateBounds;
};

function normalizeDateParam(value: unknown, name: string): string | undefined {
  if (value === undefined || value === null || value === "") return undefined;
  const text = String(value);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) {
    throw new Error(`${name} phải có định dạng YYYY-MM-DD.`);
  }

  const [year, month, day] = text.split("-").map(Number);
  const parsed = new Date(Date.UTC(year, month - 1, day));
  if (
    parsed.getUTCFullYear() !== year ||
    parsed.getUTCMonth() + 1 !== month ||
    parsed.getUTCDate() !== day
  ) {
    throw new Error(`${name} không phải ngày hợp lệ: ${text}`);
  }

  return text;
}

function reviewDateRangeFromArgs(args: any): ReviewDateRange | undefined {
  const from = normalizeDateParam(args.from, "from");
  const to = normalizeDateParam(args.to, "to");
  if (!from && !to) return undefined;
  if (from && to && from > to) throw new Error("from phải nhỏ hơn hoặc bằng to.");

  return {
    from,
    to,
    start: from ?? "0000-00-00",
    end: to ?? "9999-12-31",
  };
}

function reviewCreatedDate(review: JsonApiResource): string | undefined {
  const raw = review.attributes?.createdDate;
  if (typeof raw !== "string") return undefined;
  return raw.match(/^(\d{4}-\d{2}-\d{2})(?:T|$)/)?.[1];
}

function updateDateBounds(bounds: DateBounds, date: string) {
  if (!bounds.min || date < bounds.min) bounds.min = date;
  if (!bounds.max || date > bounds.max) bounds.max = date;
}

async function paginateReviewsByDateRange(
  requestPath: string,
  account: string | undefined,
  range: ReviewDateRange,
  maxPages = REVIEW_DATE_RANGE_MAX_PAGES
): Promise<ReviewDateRangePageResult> {
  const items: JsonApiResource[] = [];
  const dateRangeCovered: DateBounds = { min: null, max: null };
  const scanCoverage: DateBounds = { min: null, max: null };
  let nextPath: string | undefined = requestPath;
  let pagesFetched = 0;
  let scannedReviews = 0;
  let missingCreatedDate = 0;
  let pageCapHit = false;
  let stoppedEarly = false;
  let stopReason = "";

  while (nextPath && pagesFetched < maxPages) {
    const data = await ascFetch(nextPath, {}, account);
    pagesFetched += 1;
    const nextUrl = typeof data.links?.next === "string" ? data.links.next : undefined;

    for (const review of asArray(data)) {
      scannedReviews += 1;
      const date = reviewCreatedDate(review);
      if (!date) {
        missingCreatedDate += 1;
        continue;
      }

      updateDateBounds(scanCoverage, date);
      if (range.from && date < range.from) {
        stoppedEarly = true;
        stopReason = `encountered review older than from (${date} < ${range.from})`;
        break;
      }

      if (date >= range.start && date <= range.end) {
        items.push(review);
        updateDateBounds(dateRangeCovered, date);
      }
    }

    if (stoppedEarly) {
      nextPath = undefined;
      break;
    }
    nextPath = nextUrl;
  }

  if (nextPath && pagesFetched >= maxPages) {
    pageCapHit = true;
    stopReason = `page cap hit (${maxPages} pages)`;
  } else if (!stopReason) {
    stopReason = "no next page";
  }

  return {
    items,
    pagesFetched,
    scannedReviews,
    missingCreatedDate,
    pageCapHit,
    stoppedEarly,
    stopReason,
    dateRangeCovered,
    scanCoverage,
  };
}

function formatBounds(bounds: DateBounds): string {
  return bounds.min && bounds.max ? `${bounds.min}..${bounds.max}` : "không có review có createdDate";
}

function reviewDateRangeNote(range: ReviewDateRange, result: ReviewDateRangePageResult, count: number): string {
  const requested = `${range.from ?? "unbounded"}..${range.to ?? "unbounded"}`;
  return [
    `Đã quét customerReviews sort=-createdDate với coverage thực tế ${formatBounds(result.scanCoverage)}.`,
    `Requested date range: ${requested}; dateRangeCovered của review trả về: ${formatBounds(result.dateRangeCovered)}; count=${count}.`,
    `Dừng với lý do: ${result.stopReason}.`,
    "customerReviews chỉ gồm written reviews Apple API trả về, không phải histogram rating toàn store.",
  ].join(" ");
}

function summarizeReviewsForOutput(reviews: JsonApiResource[]) {
  return reviews.map((r: any) => ({
    rating: r.attributes?.rating,
    title: r.attributes?.title,
    body: r.attributes?.body,
    territory: r.attributes?.territory,
    date: r.attributes?.createdDate,
  }));
}

function summarizeReviewStats(reviews: JsonApiResource[]) {
  const distribution: Record<string, number> = { "1": 0, "2": 0, "3": 0, "4": 0, "5": 0 };
  const byTerritory: Record<string, { count: number; sum: number; averageRating?: number }> = {};
  let sum = 0;
  let ratedCount = 0;

  for (const review of reviews) {
    const rating = Number(review.attributes?.rating ?? 0);
    if (rating >= 1 && rating <= 5) {
      distribution[String(rating)] += 1;
      sum += rating;
      ratedCount += 1;
    }
    const terr = String(review.attributes?.territory ?? "UNKNOWN");
    if (!byTerritory[terr]) byTerritory[terr] = { count: 0, sum: 0 };
    byTerritory[terr].count += 1;
    byTerritory[terr].sum += rating;
  }

  for (const value of Object.values(byTerritory)) {
    value.averageRating = value.count ? Number((value.sum / value.count).toFixed(2)) : 0;
    delete (value as any).sum;
  }

  return {
    averageRating: ratedCount ? Number((sum / ratedCount).toFixed(2)) : 0,
    ratingDistribution: distribution,
    byTerritory,
  };
}

function parseCsv(text: string): Record<string, string>[] {
  const lines = text.trim().split("\n");
  if (lines.length < 2) return [];
  const headers = lines[0].split("\t").map(h => h.trim().replace(/^"|"$/g, ""));
  return lines.slice(1).map(line => {
    const values = line.split("\t").map(v => v.trim().replace(/^"|"$/g, ""));
    return Object.fromEntries(headers.map((h, i) => [h, values[i] ?? ""]));
  });
}

function summarizeCsv(rows: Record<string, string>[], groupByCol: string, valueCol: string) {
  const map: Record<string, number> = {};
  for (const row of rows) {
    const key = row[groupByCol] ?? "Unknown";
    const val = parseFloat(row[valueCol] ?? "0") || 0;
    map[key] = (map[key] ?? 0) + val;
  }
  return Object.entries(map)
    .sort((a, b) => b[1] - a[1])
    .map(([key, value]) => ({ [groupByCol]: key, [valueCol]: value }));
}

// Report name per logical report key (Apple's detailed reports carry the metric in "Counts").
const ANALYTICS_REPORT_NAMES: Record<string, string> = {
  downloads: "App Downloads Detailed",
  discovery_engagement: "App Store Discovery and Engagement Detailed",
};

type AnalyticsRequest = { id: string; accessType: string; created?: boolean };

async function createOngoingAnalyticsRequest(appId: string, account?: string): Promise<AnalyticsRequest> {
  const created = await ascFetch("/analyticsReportRequests", {
    method: "POST",
    body: JSON.stringify({
      data: {
        type: "analyticsReportRequests",
        attributes: { accessType: "ONGOING" },
        relationships: { app: { data: { type: "apps", id: appId } } },
      },
    }),
  }, account);
  if (!created.data?.id) throw new Error("Could not create analytics report request");
  return { id: created.data.id, accessType: "ONGOING", created: true };
}

// Return candidate analytics requests, ONGOING first (freshest data when it works),
// then ONE_TIME_SNAPSHOT as a legacy fallback. A stale snapshot must not block
// creation of an ONGOING request for the current key.
async function findAnalyticsRequests(appId: string, account?: string): Promise<AnalyticsRequest[]> {
  const res = await ascFetch(`/apps/${appId}/analyticsReportRequests${buildQuery({ limit: 50 })}`, {}, account);
  const reqs = asArray(res);
  const activeOngoing = reqs
    .filter((r) => r.attributes?.accessType === "ONGOING" && !r.attributes?.stoppedDueToInactivity && r.id)
    .map((r) => ({ id: r.id!, accessType: "ONGOING" }));
  const snapshots = reqs
    .filter((r) => r.attributes?.accessType === "ONE_TIME_SNAPSHOT" && r.id)
    .map((r) => ({ id: r.id!, accessType: "ONE_TIME_SNAPSHOT" }));

  const out: AnalyticsRequest[] = [...activeOngoing, ...snapshots];
  if (activeOngoing.length === 0) out.unshift(await createOngoingAnalyticsRequest(appId, account));
  return out;
}

// Fetch rows from ONE request. ONGOING: one instance per day -> filter instances by
// processingDate. SNAPSHOT: one instance (dated when processed) whose segments contain
// every day -> take the latest instance and filter the resulting ROWS by their Date field.
async function fetchRowsForRequest(
  req: AnalyticsRequest,
  reportName: string,
  granularity: string,
  startDate: string | undefined,
  endDate: string | undefined,
  account?: string
): Promise<{ rows: Record<string, string>[]; meta: any }> {
  const reportsRes = await ascFetch(`/analyticsReportRequests/${req.id}/reports${buildQuery({ limit: 200 })}`, {}, account);
  const reports = asArray(reportsRes);
  if (reports.length === 0) {
    return { rows: [], meta: { request: req, note: "Apple đang khởi tạo report (request mới). Thử lại sau." } };
  }
  const report = reports.find((r) => r.attributes?.name === reportName);
  if (!report?.id) throw new Error(`Không tìm thấy report "${reportName}" trong ${reports.length} report.`);

  const instRes = await ascFetch(
    `/analyticsReports/${report.id}/instances${buildQuery({ "filter[granularity]": granularity, limit: 200 })}`,
    {},
    account
  );
  let instances = asArray(instRes)
    .map((i) => ({ id: i.id ?? "", date: String(i.attributes?.processingDate ?? "") }))
    .filter((i) => i.id)
    .sort((a, b) => a.date.localeCompare(b.date));
  if (instances.length === 0) {
    return { rows: [], meta: { request: req, report: reportName, granularity, note: "Chưa có instance cho granularity này (data đang generate)." } };
  }

  const isSnapshot = req.accessType === "ONE_TIME_SNAPSHOT";
  if (isSnapshot) {
    instances = instances.slice(-1); // latest snapshot instance holds the full history
  } else if (startDate || endDate) {
    const s = startDate ?? "0000-00-00";
    const e = endDate ?? "9999-99-99";
    instances = instances.filter((i) => i.date >= s && i.date <= e);
  } else {
    instances = instances.slice(-14);
  }
  if (instances.length === 0) {
    return { rows: [], meta: { request: req, report: reportName, granularity, note: "Không có instance trong khoảng ngày yêu cầu." } };
  }

  let rows: Record<string, string>[] = [];
  let skippedInstances = 0;
  let skippedSegments = 0;
  for (const inst of instances.slice(0, 62)) {
    let segRes: any;
    try {
      segRes = await ascFetch(`/analyticsReportInstances/${inst.id}/segments`, {}, account);
    } catch {
      // Apple can return transient 500s for individual daily instances; keep the rest.
      skippedInstances++;
      continue;
    }
    for (const seg of asArray(segRes)) {
      const url = seg.attributes?.url;
      if (!url) continue;
      try {
        const buf = await ascFetchRaw(url);
        let text: string;
        try { text = (await gunzip(buf)).toString("utf-8"); } catch { text = buf.toString("utf-8"); }
        rows.push(...parseCsv(text));
      } catch {
        // skip a broken segment download rather than discard the whole report
        skippedSegments++;
      }
    }
  }

  // Date-scope by the row's own Date column (required for snapshot; harmless for ONGOING).
  if ((startDate || endDate) && rows.length && "Date" in rows[0]) {
    const s = startDate ?? "0000-00-00";
    const e = endDate ?? "9999-99-99";
    rows = rows.filter((r) => { const d = r["Date"] ?? ""; return d >= s && d <= e; });
  } else if (isSnapshot && !startDate && !endDate && rows.length && "Date" in rows[0]) {
    const allDates = [...new Set(rows.map((r) => r["Date"]))].sort();
    const keep = new Set(allDates.slice(-14));
    rows = rows.filter((r) => keep.has(r["Date"]));
  }

  const rowDates = rows.map((r) => r["Date"]).filter(Boolean).sort();
  return {
    rows,
    meta: {
      request: req,
      report: reportName,
      granularity,
      instances: instances.length,
      skippedInstances,
      skippedSegments,
      dateFrom: rowDates[0],
      dateTo: rowDates[rowDates.length - 1],
    },
  };
}

async function getAnalyticsRows(
  appId: string,
  reportKey: string,
  granularity: string,
  startDate: string | undefined,
  endDate: string | undefined,
  account?: string
): Promise<{ rows: Record<string, string>[]; meta: any }> {
  const reportName = ANALYTICS_REPORT_NAMES[reportKey] ?? ANALYTICS_REPORT_NAMES.downloads;
  const requests = await findAnalyticsRequests(appId, account);
  const ongoing = requests.filter((req) => req.accessType === "ONGOING");
  const snapshots = requests.filter((req) => req.accessType === "ONE_TIME_SNAPSHOT");
  let bestEmptyMeta: any = undefined;
  let lastErrorMeta: any = { note: "Không có analytics request khả dụng." };
  let readableOngoing = false;
  const attempted = new Set<string>();

  async function tryRequest(req: AnalyticsRequest): Promise<{ rows: Record<string, string>[]; meta: any } | undefined> {
    attempted.add(req.id);
    try {
      const result = await fetchRowsForRequest(req, reportName, granularity, startDate, endDate, account);
      if (req.accessType === "ONGOING") readableOngoing = true;
      if (result.rows.length > 0) return result;
      bestEmptyMeta = req.accessType === "ONGOING" || !bestEmptyMeta ? result.meta : bestEmptyMeta;
    } catch (e: any) {
      // Fall back to the next request (for example, stale requests created under an older key).
      lastErrorMeta = { request: req, report: reportName, granularity, note: `Lỗi đọc request ${req.accessType}: ${e?.message ?? e}` };
    }
    return undefined;
  }

  for (const req of ongoing) {
    const result = await tryRequest(req);
    if (result) return result;
  }

  if (!readableOngoing && !ongoing.some((req) => req.created)) {
    try {
      const created = await createOngoingAnalyticsRequest(appId, account);
      const result = await tryRequest(created);
      if (result) return result;
    } catch (e: any) {
      lastErrorMeta = {
        request: { accessType: "ONGOING", attemptedCreate: true },
        report: reportName,
        granularity,
        note: `Lỗi tạo ONGOING request: ${e?.message ?? e}`,
      };
    }
  }

  for (const req of snapshots) {
    if (attempted.has(req.id)) continue;
    const result = await tryRequest(req);
    if (result) return result;
  }

  return { rows: [], meta: bestEmptyMeta ?? lastErrorMeta };
}

async function listCustomProductPages(appId: string, account?: string) {
  const data = await ascFetch(
    `/apps/${appId}/appCustomProductPages${buildQuery({ limit: 100, include: "appCustomProductPageVersions" })}`,
    {},
    account
  );
  const included = Array.isArray(data.included) ? data.included : [];

  const pages = await Promise.all(asArray(data).map(async (page) => {
    let localizations: any[] = [];
    let versions: any[] = included.filter((item: any) =>
      item.type === "appCustomProductPageVersions" &&
      item.relationships?.appCustomProductPage?.data?.id === page.id
    );

    if (versions.length === 0) {
      try {
        const versionsRes = await ascFetch(`/appCustomProductPages/${page.id}/appCustomProductPageVersions?limit=20`, {}, account);
        versions = asArray(versionsRes);
      } catch {
        versions = [];
      }
    }

    for (const version of versions.slice(0, 5)) {
      try {
        const locRes = await ascFetch(`/appCustomProductPageVersions/${version.id}/appCustomProductPageLocalizations?limit=50`, {}, account);
        localizations.push(...asArray(locRes).map((loc) => ({
          id: loc.id,
          locale: loc.attributes?.locale,
          state: loc.attributes?.state,
        })));
      } catch {
        // Some roles cannot read CPP localizations; keep the page list usable.
      }
    }

    return {
      id: page.id,
      name: page.attributes?.name,
      url: page.attributes?.url,
      state: page.attributes?.state,
      versions: versions.map((version) => ({
        id: version.id,
        version: version.attributes?.version,
        state: version.attributes?.state,
        createdDate: version.attributes?.createdDate,
      })),
      localizations,
    };
  }));

  return pages;
}

async function listExperiments(appId: string, account?: string) {
  const data = await ascFetch(`/apps/${appId}/appStoreVersionExperimentsV2?limit=100`, {}, account);

  return Promise.all(asArray(data).map(async (experiment) => {
    let treatments: JsonApiResource[] = [];
    try {
      const treatmentsRes = await ascFetch(
        `/v2/appStoreVersionExperiments/${experiment.id}/appStoreVersionExperimentTreatments?limit=50`,
        {},
        account
      );
      treatments = asArray(treatmentsRes);
    } catch {
      treatments = [];
    }

    return {
      id: experiment.id,
      name: experiment.attributes?.name,
      platform: experiment.attributes?.platform,
      state: experiment.attributes?.state,
      trafficProportion: experiment.attributes?.trafficProportion,
      reviewRequired: experiment.attributes?.reviewRequired,
      startDate: experiment.attributes?.startDate,
      endDate: experiment.attributes?.endDate,
      winner: experiment.attributes?.winner,
      metrics: experiment.attributes?.metrics,
      treatments: treatments.map((treatment: any) => ({
        id: treatment.id,
        name: treatment.attributes?.name,
        appIcon: treatment.attributes?.appIcon,
        appIconName: treatment.attributes?.appIconName,
        promotedDate: treatment.attributes?.promotedDate,
        metrics: treatment.attributes?.metrics,
      })),
    };
  }));
}

function includedResource(data: any, type: string, id?: string): JsonApiResource | undefined {
  if (!id || !Array.isArray(data?.included)) return undefined;
  return data.included.find((item: JsonApiResource) => item.type === type && item.id === id);
}

function summarizeSubscriptionPrice(price: JsonApiResource, data: any) {
  const territoryId = relationshipId(price, "territory");
  const pricePointId = relationshipId(price, "subscriptionPricePoint");
  const pricePoint = includedResource(data, "subscriptionPricePoints", pricePointId);
  return {
    id: price.id,
    territoryId,
    pricePointId,
    customerPrice: pricePoint?.attributes?.customerPrice,
    proceeds: pricePoint?.attributes?.proceeds,
    startDate: price.attributes?.startDate,
    preserveCurrentPrice: price.attributes?.preserveCurrentPrice,
  };
}

function compactAttributes(attributes: Record<string, any>) {
  return Object.fromEntries(Object.entries(attributes).filter(([, value]) => value !== undefined));
}

function pickCurrentPrice(rows: any[]) {
  const today = new Date().toISOString().slice(0, 10);
  const eff = rows.filter((r) => !r.startDate || r.startDate <= today);
  eff.sort((a, b) => String(a.startDate ?? "").localeCompare(String(b.startDate ?? "")));
  return eff.length ? [eff[eff.length - 1]] : rows.slice(0, 1);
}

async function listSubscriptionsForGroup(
  group: JsonApiResource,
  account?: string,
  options: { territory?: string; verbose?: boolean; priceLimit?: number } = {}
) {
  const subsRes = await ascFetch(`/subscriptionGroups/${group.id}/subscriptions?limit=100`, {}, account);
  const subscriptions = asArray(subsRes);
  const territory = options.territory ?? "USA";
  const verbose = options.verbose === true;
  const priceLimit = Math.min(Math.max(options.priceLimit ?? (verbose ? 20 : 1), 1), 50);

  return Promise.all(subscriptions.map(async (sub) => {
    let priceSummary: any = {
      mode: verbose ? "limited" : "reference-territory",
      territory: verbose ? null : territory,
      returned: 0,
      totalAvailable: undefined,
      sample: [],
    };
    try {
      const query = buildQuery({
        // Không verbose: lấy đủ lịch sử giá của territory để chọn đúng giá ĐANG HIỆU LỰC (API trả giá gốc trước).
        limit: verbose ? priceLimit : 50,
        include: "subscriptionPricePoint,territory",
        "filter[territory]": verbose ? undefined : territory,
      });
      const pricesRes = await ascFetch(`/subscriptions/${sub.id}/prices${query}`, {}, account);
      const priceRows = asArray(pricesRes).map((price) => summarizeSubscriptionPrice(price, pricesRes));
      priceSummary = {
        mode: verbose ? "limited" : "reference-territory",
        territory: verbose ? null : territory,
        returned: priceRows.length,
        totalAvailable: pricesRes.meta?.paging?.total,
        sample: verbose ? priceRows.slice(0, priceLimit) : pickCurrentPrice(priceRows),
      };
    } catch (err: any) {
      priceSummary = {
        ...priceSummary,
        error: err?.message ? String(err.message).slice(0, 300) : "price lookup failed",
      };
    }

    return {
      id: sub.id,
      productId: sub.attributes?.productId,
      name: sub.attributes?.name,
      state: sub.attributes?.state,
      period: sub.attributes?.subscriptionPeriod,
      groupId: group.id,
      groupName: group.attributes?.referenceName,
      priceSummary,
    };
  }));
}

const accountProperty = {
  type: "string",
  description: "Tên account trong ASC_ACCOUNTS_PATH; bỏ trống dùng account đầu tiên/current.",
};

const appIdProperty = {
  type: "string",
  // KHÔNG khai `default` ở đây: client sẽ tự điền giá trị đó vào mọi lệnh, kể cả
  // lệnh GHI. Bỏ trống → server lấy từ env ASC_APP_ID, thiếu thì báo lỗi rõ.
  description: "App ID hoặc tên app. Bỏ trống = dùng ASC_APP_ID khai trong .mcp.json.",
};

const confirmProperty = {
  type: "boolean",
  description: "Bắt buộc true khi ASC_READONLY=false để thực hiện thao tác ghi.",
};

const reviewFromProperty = {
  type: "string",
  pattern: "^\\d{4}-\\d{2}-\\d{2}$",
  description: "YYYY-MM-DD. Khi truyền from/to, tool phân trang customerReviews sort=-createdDate, lọc client-side theo date của createdDate và dừng khi gặp review cũ hơn from.",
};

const reviewToProperty = {
  type: "string",
  pattern: "^\\d{4}-\\d{2}-\\d{2}$",
  description: "YYYY-MM-DD. Khi truyền from/to, chỉ giữ review có createdDate nằm trong khoảng ngày bao gồm hai đầu.",
};

const tools = [
  {
    name: "asc_list_accounts",
    description: "Liệt kê các account App Store Connect MCP có thể dùng; không trả secret.",
    inputSchema: { type: "object", properties: {} },
  },
  {
    name: "asc_list_apps",
    description: "Liệt kê tất cả apps trong App Store Connect.",
    inputSchema: { type: "object", properties: { account: accountProperty } },
  },
  {
    name: "asc_get_reviews",
    description: "Lấy customer reviews có nội dung. Mặc định trả newest 100; nếu truyền from/to thì lấy đủ review trong date range bằng client-side pagination.",
    inputSchema: {
      type: "object",
      properties: {
        appId: appIdProperty,
        territory: { type: "string" },
        rating: { type: "number" },
        from: reviewFromProperty,
        to: reviewToProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_get_review_stats",
    description: "Tổng hợp customerReviews: mặc định newest 500; nếu truyền from/to thì tính rating trung bình/phân bố/byTerritory trên đúng date range. Đây không phải histogram toàn store.",
    inputSchema: {
      type: "object",
      properties: {
        appId: appIdProperty,
        territory: { type: "string" },
        from: reviewFromProperty,
        to: reviewToProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_get_sales_report",
    description: "Lấy sales/subscription report.",
    inputSchema: {
      type: "object",
      required: ["vendorNumber", "frequency", "reportDate"],
      properties: {
        vendorNumber: { type: "string" },
        frequency: { type: "string", enum: ["DAILY", "WEEKLY", "MONTHLY"] },
        reportDate: { type: "string", description: "YYYY-MM-DD" },
        reportType: { type: "string", enum: ["SALES", "SUBSCRIPTION", "SUBSCRIPTION_EVENT", "SUBSCRIBER"], default: "SALES" },
        version: { type: "string", description: "Phiên bản báo cáo; bỏ trống = mặc định theo loại (SALES 1_0, SUBSCRIPTION/SUBSCRIPTION_EVENT 1_4, SUBSCRIBER 1_3)" },
        maxRows: { type: "number", description: "Số dòng tối đa trả về (mặc định 500); tổng số dòng luôn báo trong rowCount" },
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_get_analytics",
    description: "Analytics App Store gộp theo dimension. Tự dùng lại report ONGOING (data daily có sẵn) thay vì tạo ONE_TIME_SNAPSHOT mới (tránh 409 + chờ generate). Mặc định report=downloads + lọc First-time download = lượt tải MỚI (acquisition); Counts thô gồm cả Auto-update nên cần lọc. Chỉ đọc, không đổi store.",
    inputSchema: {
      type: "object",
      properties: {
        appId: appIdProperty,
        report: {
          type: "string",
          enum: ["downloads", "discovery_engagement"],
          default: "downloads",
          description: "downloads = App Downloads Detailed (lượt tải); discovery_engagement = impression/product page view.",
        },
        groupBy: {
          type: "string",
          enum: ["sourceType", "territory", "device", "downloadType", "appVersion", "pageType"],
          default: "sourceType",
        },
        granularity: {
          type: "string",
          enum: ["DAILY", "WEEKLY", "MONTHLY"],
          default: "DAILY",
        },
        startDate: { type: "string", description: "YYYY-MM-DD (processingDate). Bỏ trống = 14 kỳ gần nhất." },
        endDate: { type: "string", description: "YYYY-MM-DD. Bỏ trống = đến kỳ mới nhất." },
        downloadType: {
          type: "string",
          enum: ["First-time download", "Redownload", "Auto-update", "Manual update", "Restore", "all"],
          default: "First-time download",
          description: "Chỉ áp dụng khi report=downloads.",
        },
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_list_custom_product_pages",
    description: "List Custom Product Pages của app, kèm versions và localizations đọc được.",
    inputSchema: {
      type: "object",
      properties: { appId: appIdProperty, account: accountProperty },
    },
  },
  {
    name: "asc_list_pp_experiments",
    description: "List App Store Product Page Optimization experiments V2, treatments, trạng thái và metrics nếu API trả.",
    inputSchema: {
      type: "object",
      properties: { appId: appIdProperty, account: accountProperty },
    },
  },
  {
    name: "asc_create_custom_product_page",
    description: "GATED WRITE. Tạo Custom Product Page cho appId bằng POST /v1/appCustomProductPages. Nếu truyền visible, tool sẽ PATCH visible sau khi tạo.",
    inputSchema: {
      type: "object",
      required: ["name"],
      properties: {
        appId: appIdProperty,
        name: { type: "string" },
        locale: { type: "string", default: "en-US", description: "Locale localization đầu tiên cho CPP draft." },
        promotionalText: { type: "string", description: "Optional promotional text cho localization đầu tiên." },
        deepLink: { type: "string", description: "Optional deep link cho CPP version đầu tiên." },
        visible: { type: "boolean", description: "Optional; AppCustomProductPageCreateRequest không có visible, nên tool PATCH sau khi tạo nếu truyền." },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_start_pp_experiment",
    description: "GATED WRITE. PATCH /v2/appStoreVersionExperiments/{id} với started=true. Có thể cần role App Manager/Admin.",
    inputSchema: {
      type: "object",
      required: ["experimentId"],
      properties: { experimentId: { type: "string" }, confirm: confirmProperty, account: accountProperty },
    },
  },
  {
    name: "asc_stop_pp_experiment",
    description: "GATED WRITE. PATCH /v2/appStoreVersionExperiments/{id} với started=false. Có thể cần role App Manager/Admin.",
    inputSchema: {
      type: "object",
      required: ["experimentId"],
      properties: { experimentId: { type: "string" }, confirm: confirmProperty, account: accountProperty },
    },
  },
  {
    name: "asc_list_iaps",
    description: "List inAppPurchasesV2 của app: id, productId, name/referenceName, state, type.",
    inputSchema: {
      type: "object",
      properties: { appId: appIdProperty, account: accountProperty },
    },
  },
  {
    name: "asc_list_subscriptions",
    description: "List subscriptionGroups -> subscriptions, kèm priceSummary gọn. Mặc định chỉ lấy territory tham chiếu USA; dùng verbose:true khi cần nhiều giá.",
    inputSchema: {
      type: "object",
      properties: {
        appId: appIdProperty,
        territory: { type: "string", default: "USA", description: "Territory tham chiếu cho giá mặc định, ví dụ USA, JPN, VNM." },
        verbose: { type: "boolean", default: false, description: "true để trả nhiều price sample hơn, vẫn bị giới hạn bởi priceLimit." },
        priceLimit: { type: "number", default: 20, description: "Số price tối đa mỗi subscription khi verbose:true; server clamp 1..50." },
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_create_iap",
    description: "GATED WRITE. Tạo IAP bằng POST /v2/inAppPurchases; chưa upload localization/screenshot.",
    inputSchema: {
      type: "object",
      required: ["appId", "productId", "name", "inAppPurchaseType"],
      properties: {
        appId: appIdProperty,
        productId: { type: "string" },
        name: { type: "string" },
        inAppPurchaseType: { type: "string", enum: ["CONSUMABLE", "NON_CONSUMABLE", "NON_RENEWING_SUBSCRIPTION"] },
        reviewNote: { type: "string" },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_update_iap",
    description: "GATED WRITE. Sửa referenceName/name của IAP bằng PATCH /v2/inAppPurchases/{id}.",
    inputSchema: {
      type: "object",
      required: ["iapId", "name"],
      properties: { iapId: { type: "string" }, name: { type: "string" }, confirm: confirmProperty, account: accountProperty },
    },
  },
  {
    name: "asc_create_subscription",
    description: "GATED WRITE. Tạo auto-renewable subscription trong subscriptionGroup bằng POST /v1/subscriptions.",
    inputSchema: {
      type: "object",
      required: ["subscriptionGroupId", "productId", "name", "subscriptionPeriod"],
      properties: {
        subscriptionGroupId: { type: "string" },
        productId: { type: "string" },
        name: { type: "string" },
        subscriptionPeriod: { type: "string", enum: ["ONE_WEEK", "ONE_MONTH", "TWO_MONTHS", "THREE_MONTHS", "SIX_MONTHS", "ONE_YEAR"] },
        familySharable: { type: "boolean" },
        reviewNote: { type: "string" },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_update_subscription",
    description: "GATED WRITE. Sửa metadata cơ bản của subscription bằng PATCH /v1/subscriptions/{id}.",
    inputSchema: {
      type: "object",
      required: ["subscriptionId"],
      properties: {
        subscriptionId: { type: "string" },
        name: { type: "string" },
        familySharable: { type: "boolean" },
        reviewNote: { type: "string" },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_set_subscription_price",
    description: "GATED WRITE. Tạo subscriptionPrices từ subscriptionPricePointId; cần tự chọn price point trước bằng API Apple/ASC UI.",
    inputSchema: {
      type: "object",
      required: ["subscriptionId", "subscriptionPricePointId"],
      properties: {
        subscriptionId: { type: "string" },
        subscriptionPricePointId: { type: "string" },
        territoryId: { type: "string", description: "Optional territory relationship id nếu áp dụng cho territory cụ thể." },
        startDate: { type: "string", description: "YYYY-MM-DD; bỏ trống để Apple xử lý effective date mặc định." },
        preserveCurrentPrice: { type: "boolean" },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
  {
    name: "asc_set_iap_price",
    description: "GATED WRITE. FULL REPLACE price schedule cho IAP bằng POST /v1/inAppPurchasePriceSchedules. Phải gửi đủ manualPrices hiện hành để không làm rơi giá theo territory.",
    inputSchema: {
      type: "object",
      required: ["iapId", "baseTerritoryId"],
      properties: {
        iapId: { type: "string" },
        baseTerritoryId: { type: "string", description: "Territory ID cho base price, ví dụ USA, DEU." },
        manualPrices: {
          type: "array",
          description: "Danh sách đầy đủ price points cần giữ/đặt. Mỗi item: { pricePointId, startDate?, endDate? }.",
          items: {
            type: "object",
            required: ["pricePointId"],
            properties: {
              pricePointId: { type: "string" },
              startDate: { type: "string", description: "YYYY-MM-DD; optional." },
              endDate: { type: "string", description: "YYYY-MM-DD; optional." },
            },
          },
        },
        pricePointId: { type: "string", description: "Legacy/single price point. Chỉ dùng khi allowPartialReplace:true." },
        startDate: { type: "string", description: "Default startDate cho manualPrices không có startDate." },
        allowPartialReplace: { type: "boolean", description: "Cho phép gửi schedule chỉ với pricePointId đơn lẻ. Nguy hiểm vì Apple full-replace." },
        confirm: confirmProperty,
        account: accountProperty,
      },
    },
  },
];

const server = new Server(
  { name: "asc-mcp", version: "2.1.0" },
  { capabilities: { tools: {} } }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools }));

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args = {} } = req.params;
  const account = (args as any).account as string | undefined;

  try {
    if (name === "asc_list_accounts") {
      return jsonText({
        readonly: ASC_READONLY,
        defaultAccount: ACCOUNTS[0].name,
        accounts: ACCOUNTS.map((item) => ({
          name: item.name,
          keyId: item.keyId,
          keyType: item.keyType,
          issuerId: item.keyType === "individual" ? null : item.issuerId,
          p8Path: item.p8Path,
        })),
      });
    }

    if (name === "asc_list_apps") {
      const data = await ascFetch("/apps?limit=50", {}, account);
      const apps = data.data?.map((a: any) => ({
        id: a.id,
        name: a.attributes.name,
        bundleId: a.attributes.bundleId,
      }));
      return jsonText(apps);
    }

    if (name === "asc_get_reviews") {
      const { appId, territory, rating } = args as any;
      const dateRange = reviewDateRangeFromArgs(args);
      const resolvedId = await resolveAppId(appId, account);
      const requestPath = `/apps/${resolvedId}/customerReviews${buildQuery({
        sort: "-createdDate",
        limit: dateRange ? REVIEW_DATE_RANGE_PAGE_LIMIT : 100,
        "filter[territory]": territory,
        "filter[rating]": rating,
      })}`;

      if (dateRange) {
        const result = await paginateReviewsByDateRange(requestPath, account, dateRange);
        const reviews = summarizeReviewsForOutput(result.items);
        return jsonText({
          note: reviewDateRangeNote(dateRange, result, reviews.length),
          appId: resolvedId,
          territory: territory ?? null,
          rating: rating ?? null,
          requestedDateRange: { from: dateRange.from ?? null, to: dateRange.to ?? null },
          dateRangeCovered: result.dateRangeCovered,
          scanCoverage: result.scanCoverage,
          count: reviews.length,
          pageCapHit: result.pageCapHit,
          pagesFetched: result.pagesFetched,
          scannedReviews: result.scannedReviews,
          missingCreatedDate: result.missingCreatedDate,
          stoppedEarly: result.stoppedEarly,
          stopReason: result.stopReason,
          reviews,
        });
      }

      const data = await ascFetch(requestPath, {}, account);
      const reviews = summarizeReviewsForOutput(asArray(data));
      return jsonText(reviews);
    }

    if (name === "asc_get_review_stats") {
      const { appId, territory } = args as any;
      const dateRange = reviewDateRangeFromArgs(args);
      const resolvedId = await resolveAppId(appId, account);
      const requestPath = `/apps/${resolvedId}/customerReviews${buildQuery({
        sort: "-createdDate",
        limit: dateRange ? REVIEW_DATE_RANGE_PAGE_LIMIT : 200,
        "filter[territory]": territory,
      })}`;

      if (dateRange) {
        const result = await paginateReviewsByDateRange(requestPath, account, dateRange);
        const stats = summarizeReviewStats(result.items);
        return jsonText({
          note: reviewDateRangeNote(dateRange, result, result.items.length),
          appId: resolvedId,
          territory: territory ?? null,
          requestedDateRange: { from: dateRange.from ?? null, to: dateRange.to ?? null },
          dateRangeCovered: result.dateRangeCovered,
          scanCoverage: result.scanCoverage,
          count: result.items.length,
          fetchedReviews: result.items.length,
          pageCapHit: result.pageCapHit,
          pagesFetched: result.pagesFetched,
          scannedReviews: result.scannedReviews,
          missingCreatedDate: result.missingCreatedDate,
          stoppedEarly: result.stoppedEarly,
          stopReason: result.stopReason,
          ...stats,
        });
      }

      const reviews = await paginate(requestPath, account, 500);
      const stats = summarizeReviewStats(reviews);
      return jsonText({
        note: `Thống kê dựa trên ${reviews.length} review lấy được. customerReviews chỉ trả review gần đây có nội dung, không phải toàn bộ histogram rating của store.`,
        appId: resolvedId,
        territory: territory ?? null,
        fetchedReviews: reviews.length,
        ...stats,
      });
    }

    if (name === "asc_get_sales_report") {
      // Apple trả báo cáo Sales/Subscription dạng TSV nén gzip, KHÔNG phải JSON — đọc bằng res.json()
      // (như trước 26/09/2026) luôn lỗi "Unexpected token". Tải nhị phân, giải nén, tách cột theo tab.
      const { vendorNumber, frequency, reportDate, reportType = "SALES", version, maxRows = 500 } = args as any;
      const defaultVersion: Record<string, string> = { SALES: "1_0", SUBSCRIPTION: "1_4", SUBSCRIPTION_EVENT: "1_4", SUBSCRIBER: "1_3" };
      const params = new URLSearchParams({
        "filter[reportType]": reportType,
        "filter[reportSubType]": reportType === "SUBSCRIBER" ? "DETAILED" : "SUMMARY",
        "filter[frequency]": frequency,
        "filter[reportDate]": reportDate,
        "filter[vendorNumber]": vendorNumber,
        "filter[version]": version ?? defaultVersion[reportType] ?? "1_0",
      });
      const acc = getAccount(account);
      const res = await fetch(ascUrl(`/salesReports?${params}`), {
        headers: { Authorization: `Bearer ${getToken(acc.name)}`, Accept: "application/a-gzip" },
      });
      if (!res.ok) throw new Error(`ASC ${res.status}: ${await res.text()}`);
      const buf = Buffer.from(await res.arrayBuffer());
      let text: string;
      try { text = (await gunzip(buf)).toString("utf-8"); } catch { text = buf.toString("utf-8"); }
      const rows = parseCsv(text.replace(/^﻿/, ""));
      return jsonText({ reportType, reportDate, frequency, rowCount: rows.length, rows: rows.slice(0, Number(maxRows) || 500) });
    }

    if (name === "asc_get_analytics") {
      const {
        appId,
        report = "downloads",
        groupBy = "sourceType",
        granularity = "DAILY",
        startDate,
        endDate,
        downloadType = "First-time download",
      } = args as any;

      const groupColMap: Record<string, string> = {
        sourceType: "Source Type",
        territory: "Territory",
        device: "Device",
        deviceType: "Device",
        appVersion: "App Version",
        downloadType: "Download Type",
        pageType: "Page Type",
      };
      const groupCol = groupColMap[groupBy] ?? "Source Type";

      const resolvedAppId = await resolveAppId(appId, account);
      const { rows, meta } = await getAnalyticsRows(resolvedAppId, report, granularity, startDate, endDate, account);

      if (rows.length === 0) {
        return jsonText({ ...meta, result: [], note: meta.note ?? "Không có data cho yêu cầu này." });
      }

      // Detailed reports carry the metric in "Counts".
      const countCol = ("Counts" in rows[0]) ? "Counts" : (Object.keys(rows[0]).find((k) => /count/i.test(k)) ?? "Counts");

      // For downloads, default to acquisition (First-time download). "all" keeps every type
      // (incl. Auto-update, which dominates Counts and is not a new install).
      let working = rows;
      if (report === "downloads" && downloadType && downloadType !== "all" && ("Download Type" in rows[0])) {
        working = rows.filter((r) => r["Download Type"] === downloadType);
      }

      const total = working.reduce((s, r) => s + (parseFloat(r[countCol]) || 0), 0);
      const result = summarizeCsv(working, groupCol, countCol)
        .map((row: any) => ({ ...row, pct: total ? Number(((row[countCol] / total) * 100).toFixed(1)) : 0 }));

      return jsonText({
        app: resolvedAppId,
        report: meta.report,
        requestType: meta.request?.accessType,
        granularity: meta.granularity,
        period: {
          from: meta.dateFrom,
          to: meta.dateTo,
          instances: meta.instances,
          skippedInstances: meta.skippedInstances ?? 0,
          skippedSegments: meta.skippedSegments ?? 0,
        },
        downloadTypeFilter: report === "downloads" ? downloadType : null,
        groupBy: groupCol,
        metric: countCol,
        total,
        result,
      });
    }

    if (name === "asc_list_custom_product_pages") {
      const { appId } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      return jsonText(await listCustomProductPages(resolvedId, account));
    }

    if (name === "asc_list_pp_experiments") {
      const { appId } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      return jsonText(await listExperiments(resolvedId, account));
    }

    if (name === "asc_create_custom_product_page") {
      assertWriteAllowed(args);
      const { appId, name: pageName, locale = "en-US", promotionalText, deepLink, visible } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      const versionRef = { type: "appCustomProductPageVersions", id: "${version-1}" };
      const localizationRef = { type: "appCustomProductPageLocalizations", id: "${localization-1}" };
      const body = {
        data: {
          type: "appCustomProductPages",
          attributes: { name: pageName },
          relationships: {
            app: { data: { type: "apps", id: resolvedId } },
            appCustomProductPageVersions: { data: [versionRef] },
          },
        },
        included: [
          {
            ...versionRef,
            attributes: compactAttributes({ deepLink }),
            relationships: {
              appCustomProductPageLocalizations: { data: [localizationRef] },
            },
          },
          {
            ...localizationRef,
            attributes: compactAttributes({ locale, promotionalText }),
          },
        ],
      };
      const created = await ascFetch("/appCustomProductPages", { method: "POST", body: JSON.stringify(body) }, account);
      if (visible !== undefined && created.data?.id) {
        const patchBody = {
          data: {
            type: "appCustomProductPages",
            id: created.data.id,
            attributes: { visible },
          },
        };
        return jsonText(await ascFetch(`/appCustomProductPages/${created.data.id}`, { method: "PATCH", body: JSON.stringify(patchBody) }, account));
      }
      return jsonText(created);
    }

    if (name === "asc_start_pp_experiment" || name === "asc_stop_pp_experiment") {
      assertWriteAllowed(args);
      const { experimentId } = args as any;
      const started = name === "asc_start_pp_experiment";
      const body = { data: { type: "appStoreVersionExperiments", id: experimentId, attributes: { started } } };
      return jsonText(await ascFetch(`/v2/appStoreVersionExperiments/${experimentId}`, { method: "PATCH", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_list_iaps") {
      const { appId } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      const data = await ascFetch(`/apps/${resolvedId}/inAppPurchasesV2?limit=200`, {}, account);
      const iaps = asArray(data).map((iap) => ({
        id: iap.id,
        productId: iap.attributes?.productId,
        name: iap.attributes?.name ?? iap.attributes?.referenceName,
        state: iap.attributes?.state,
        type: iap.attributes?.inAppPurchaseType,
      }));
      return jsonText(iaps);
    }

    if (name === "asc_list_subscriptions") {
      const { appId, territory = "USA", verbose = false, priceLimit } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      const groupsRes = await ascFetch(`/apps/${resolvedId}/subscriptionGroups?limit=100`, {}, account);
      const groups = asArray(groupsRes);
      const nested = await Promise.all(groups.map((group) => listSubscriptionsForGroup(group, account, { territory, verbose, priceLimit })));
      return jsonText({
        groups: groups.map((group) => ({
          id: group.id,
          referenceName: group.attributes?.referenceName,
          subscriptionCount: nested[groups.indexOf(group)]?.length ?? 0,
        })),
        subscriptions: nested.flat(),
      });
    }

    if (name === "asc_create_iap") {
      assertWriteAllowed(args);
      const { appId, productId, name: iapName, inAppPurchaseType, reviewNote } = args as any;
      const resolvedId = await resolveAppId(appId, account);
      const body = {
        data: {
          type: "inAppPurchases",
          attributes: { productId, name: iapName, inAppPurchaseType, reviewNote },
          relationships: { app: { data: { type: "apps", id: resolvedId } } },
        },
      };
      return jsonText(await ascFetch("/v2/inAppPurchases", { method: "POST", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_update_iap") {
      assertWriteAllowed(args);
      const { iapId, name: iapName } = args as any;
      const body = { data: { type: "inAppPurchases", id: iapId, attributes: { name: iapName } } };
      return jsonText(await ascFetch(`/v2/inAppPurchases/${iapId}`, { method: "PATCH", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_create_subscription") {
      assertWriteAllowed(args);
      const { subscriptionGroupId, productId, name: subName, subscriptionPeriod, familySharable, reviewNote } = args as any;
      const body = {
        data: {
          type: "subscriptions",
          attributes: {
            productId,
            name: subName,
            subscriptionPeriod,
            familySharable,
            reviewNote,
          },
          relationships: {
            group: { data: { type: "subscriptionGroups", id: subscriptionGroupId } },
          },
        },
      };
      return jsonText(await ascFetch("/subscriptions", { method: "POST", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_update_subscription") {
      assertWriteAllowed(args);
      const { subscriptionId, name: subName, familySharable, reviewNote } = args as any;
      const attributes: Record<string, any> = {};
      if (subName !== undefined) attributes.name = subName;
      if (familySharable !== undefined) attributes.familySharable = familySharable;
      if (reviewNote !== undefined) attributes.reviewNote = reviewNote;
      const body = { data: { type: "subscriptions", id: subscriptionId, attributes } };
      return jsonText(await ascFetch(`/subscriptions/${subscriptionId}`, { method: "PATCH", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_set_subscription_price") {
      assertWriteAllowed(args);
      const { subscriptionId, subscriptionPricePointId, territoryId, startDate, preserveCurrentPrice } = args as any;
      const relationships: Record<string, any> = {
        subscription: { data: { type: "subscriptions", id: subscriptionId } },
        subscriptionPricePoint: { data: { type: "subscriptionPricePoints", id: subscriptionPricePointId } },
      };
      if (territoryId) relationships.territory = { data: { type: "territories", id: territoryId } };
      const body = {
        data: {
          type: "subscriptionPrices",
          attributes: { startDate, preserveCurrentPrice },
          relationships,
        },
      };
      return jsonText(await ascFetch("/subscriptionPrices", { method: "POST", body: JSON.stringify(body) }, account));
    }

    if (name === "asc_set_iap_price") {
      assertWriteAllowed(args);
      const { iapId, baseTerritoryId, pricePointId, startDate, allowPartialReplace = false } = args as any;
      let manualPrices = Array.isArray((args as any).manualPrices) ? (args as any).manualPrices : [];
      if (manualPrices.length === 0 && pricePointId && allowPartialReplace === true) {
        manualPrices = [{ pricePointId, startDate }];
      }
      if (manualPrices.length === 0) {
        throw new Error("asc_set_iap_price là FULL REPLACE. Truyền manualPrices đầy đủ, hoặc allowPartialReplace:true nếu chủ động chấp nhận chỉ gửi pricePointId đơn lẻ.");
      }
      const manualPriceRefs = manualPrices.map((_: any, idx: number) => ({
        type: "inAppPurchasePrices",
        id: `\${manual-price-${idx + 1}}`,
      }));
      const body = {
        data: {
          type: "inAppPurchasePriceSchedules",
          relationships: {
            inAppPurchase: { data: { type: "inAppPurchases", id: iapId } },
            baseTerritory: { data: { type: "territories", id: baseTerritoryId } },
            manualPrices: { data: manualPriceRefs },
          },
        },
        included: manualPrices.map((price: any, idx: number) => ({
          type: "inAppPurchasePrices",
          id: manualPriceRefs[idx].id,
          attributes: compactAttributes({
            startDate: price.startDate ?? startDate,
            endDate: price.endDate,
          }),
          relationships: {
            inAppPurchaseV2: { data: { type: "inAppPurchases", id: iapId } },
            inAppPurchasePricePoint: { data: { type: "inAppPurchasePricePoints", id: price.pricePointId } },
          },
        })),
      };
      return jsonText(await ascFetch("/inAppPurchasePriceSchedules", { method: "POST", body: JSON.stringify(body) }, account));
    }

    return { content: [{ type: "text", text: `Unknown tool: ${name}` }], isError: true };
  } catch (err: any) {
    return { content: [{ type: "text", text: `Lỗi: ${err.message}` }], isError: true };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
