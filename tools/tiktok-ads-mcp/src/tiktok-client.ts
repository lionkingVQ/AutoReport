// tiktok-client.ts — lop goi TikTok Marketing API (Business API v1.3).
// KHONG import MCP SDK (tach layer, tai dung duoc o web/script khac) — giong meta-client.ts.
// Khac Meta: token o header 'Access-Token' (khong phai query/Bearer), POST body JSON,
// loi nghiep vu nam o field 'code' (code===0 la OK, HTTP luon 200), paging page/page_size.
import fs from "fs";
import path from "path";
import crypto from "crypto";

export interface TikTokAdvertiser {
  advertiser_id: string;
  advertiser_name?: string;
  currency?: string;
  timezone?: string;
}

export interface TikTokCreds {
  app_id?: string;
  app_secret?: string;
  access_token: string;
  scopes?: string[];
  advertiser_ids?: TikTokAdvertiser[];
  primary_advertiser_id?: string;
  // Co mat khi chua co token (build-ahead) — server van khoi dong, bao loi luc goi tool.
  _missing?: boolean;
  _credPath?: string;
}

export const DEFAULT_REPORT_METRICS = [
  "spend",
  "impressions",
  "clicks",
  "ctr",
  "cpc",
  "cpm",
  "conversion",
  "cost_per_conversion",
  "conversion_rate",
  "reach",
  "frequency",
  "video_play_actions",
  "video_watched_2s",
  "video_watched_6s",
  "video_views_p100",
];

export function resolveRepoPath(p: string): string {
  return path.isAbsolute(p) ? p : path.resolve(process.cwd(), p);
}

// Doc creds: uu tien ENV, fallback file JSON path tuong doi (giong loadCreds cua meta).
export function loadCreds(): TikTokCreds {
  const token = process.env.TIKTOK_ACCESS_TOKEN;
  if (token) {
    return {
      access_token: token,
      app_id: process.env.TIKTOK_APP_ID,
      app_secret: process.env.TIKTOK_APP_SECRET,
      primary_advertiser_id: process.env.TIKTOK_ADVERTISER_ID,
    };
  }
  const credPath = resolveRepoPath(process.env.TIKTOK_CREDENTIALS_PATH ?? "config/tiktok-credentials.json");
  if (!fs.existsSync(credPath)) {
    // Chua co token: KHONG crash — server van liet ke tool duoc; bao loi luc goi tool nghiep vu.
    return { access_token: "", _missing: true, _credPath: credPath };
  }
  return JSON.parse(fs.readFileSync(credPath, "utf-8")) as TikTokCreds;
}

// Build query string: mang/object phai JSON.stringify (yeu cau cua TikTok API).
function encodeQuery(params: Record<string, any>): string {
  const sp = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v === undefined || v === null) continue;
    if (typeof v === "object") sp.set(k, JSON.stringify(v));
    else sp.set(k, String(v));
  }
  const s = sp.toString();
  return s ? `?${s}` : "";
}

interface ReqOpts {
  // app-level endpoint (oauth2/*) khong dung header Access-Token, truyen creds trong params/body.
  appLevel?: boolean;
}

export class TikTokClient {
  base: string;
  token: string;

  constructor(token: string, base?: string) {
    this.token = token;
    this.base = (base ?? process.env.TIKTOK_API_BASE ?? "https://business-api.tiktok.com/open_api/v1.3").replace(/\/+$/, "");
  }

  private headers(opts?: ReqOpts): Record<string, string> {
    const h: Record<string, string> = { "Content-Type": "application/json" };
    if (!opts?.appLevel) h["Access-Token"] = this.token;
    return h;
  }

  // Parse response chuan TikTok: { code, message, data, request_id }. code!==0 => throw.
  private async parse(res: Response, pathStr: string): Promise<any> {
    const text = await res.text();
    let j: any;
    try { j = text ? JSON.parse(text) : {}; } catch { throw new Error(`TikTok ${pathStr}: response khong phai JSON (HTTP ${res.status}).`); }
    if (typeof j.code === "number" && j.code !== 0) {
      throw new Error(`TikTok [${j.code}] ${j.message ?? "loi khong ro"} (${pathStr}, request_id=${j.request_id ?? "-"})`);
    }
    return j.data ?? {};
  }

  async get(pathStr: string, params: Record<string, any> = {}, opts?: ReqOpts): Promise<any> {
    const url = this.base + pathStr + encodeQuery(params);
    const res = await fetch(url, { method: "GET", headers: this.headers(opts) });
    return this.parse(res, pathStr);
  }

  async post(pathStr: string, body: Record<string, any> = {}, opts?: ReqOpts): Promise<any> {
    const url = this.base + pathStr;
    const res = await fetch(url, { method: "POST", headers: this.headers(opts), body: JSON.stringify(body) });
    return this.parse(res, pathStr);
  }

  // Lay tat ca trang (page/page_size) cua endpoint list. Tra mang gop + page_info cuoi.
  async getAll(pathStr: string, params: Record<string, any>, listKey: string, pageSize = 100): Promise<{ list: any[]; page_info: any }> {
    let page = 1;
    const all: any[] = [];
    let lastInfo: any = {};
    // Gioi han an toan 50 trang de tranh loop vo han.
    for (let i = 0; i < 50; i++) {
      const data = await this.get(pathStr, { ...params, page, page_size: pageSize });
      const chunk = (data?.[listKey] ?? data?.list ?? []) as any[];
      all.push(...chunk);
      lastInfo = data?.page_info ?? {};
      const totalPage = Number(lastInfo?.total_page ?? 1);
      if (!totalPage || page >= totalPage) break;
      page += 1;
    }
    return { list: all, page_info: lastInfo };
  }

  // === Bootstrap OAuth (app-level — khong dung header Access-Token) ===
  static async exchangeAuthCode(appId: string, secret: string, authCode: string, base?: string): Promise<any> {
    const b = (base ?? process.env.TIKTOK_API_BASE ?? "https://business-api.tiktok.com/open_api/v1.3").replace(/\/+$/, "");
    const res = await fetch(b + "/oauth2/access_token/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ app_id: appId, secret, auth_code: authCode }),
    });
    const text = await res.text();
    const j = text ? JSON.parse(text) : {};
    if (typeof j.code === "number" && j.code !== 0) {
      throw new Error(`TikTok [${j.code}] ${j.message ?? "loi"} (/oauth2/access_token/)`);
    }
    return j.data ?? {};
  }

  // Liet ke advertiser ma token uy quyen truc tiep. TikTok yeu cau CA header Access-Token
  // LAN params app_id+secret (bo header -> loi 40104 'access_token is empty').
  async listAdvertisers(appId: string, secret: string): Promise<any[]> {
    const data = await this.get("/oauth2/advertiser/get/", { app_id: appId, secret, access_token: this.token });
    return (data?.list ?? []) as any[];
  }

  // === Upload creative (multipart/form-data) ===
  async uploadVideo(advertiserId: string, opts: { videoUrl?: string; videoPath?: string; fileName?: string }): Promise<any> {
    const fd = new FormData();
    fd.set("advertiser_id", advertiserId);
    if (opts.videoUrl) {
      fd.set("upload_type", "UPLOAD_BY_URL");
      fd.set("video_url", opts.videoUrl);
    } else if (opts.videoPath) {
      const buf = fs.readFileSync(resolveRepoPath(opts.videoPath));
      const sig = crypto.createHash("md5").update(buf).digest("hex");
      fd.set("upload_type", "UPLOAD_BY_FILE");
      fd.set("video_signature", sig);
      fd.set("video_file", new Blob([new Uint8Array(buf)]), opts.fileName ?? path.basename(opts.videoPath));
    } else {
      throw new Error("Can video_url hoac video_path.");
    }
    if (opts.fileName) fd.set("file_name", opts.fileName);
    return this.postMultipart("/file/video/ad/upload/", fd);
  }

  async uploadImage(advertiserId: string, opts: { imageUrl?: string; imagePath?: string; fileName?: string }): Promise<any> {
    const fd = new FormData();
    fd.set("advertiser_id", advertiserId);
    if (opts.imageUrl) {
      fd.set("upload_type", "UPLOAD_BY_URL");
      fd.set("image_url", opts.imageUrl);
    } else if (opts.imagePath) {
      const buf = fs.readFileSync(resolveRepoPath(opts.imagePath));
      const sig = crypto.createHash("md5").update(buf).digest("hex");
      fd.set("upload_type", "UPLOAD_BY_FILE");
      fd.set("image_signature", sig);
      fd.set("image_file", new Blob([new Uint8Array(buf)]), opts.fileName ?? path.basename(opts.imagePath));
    } else {
      throw new Error("Can image_url hoac image_path.");
    }
    if (opts.fileName) fd.set("file_name", opts.fileName);
    return this.postMultipart("/file/image/ad/upload/", fd);
  }

  private async postMultipart(pathStr: string, fd: FormData): Promise<any> {
    // KHONG set Content-Type — de fetch tu set boundary cho multipart.
    const res = await fetch(this.base + pathStr, { method: "POST", headers: { "Access-Token": this.token }, body: fd });
    return this.parse(res, pathStr);
  }
}
