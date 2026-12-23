// meta-client.ts - Lop goi Meta Graph (Marketing API).
// Dung chung cho MCP server (index.ts) va cho web/creative-lab tuong lai.
// Khong phu thuoc MCP SDK -> import duoc o bat ky frontend nao.
import fs from "fs";
import path from "path";

export interface MetaCreds {
  access_token: string;
  primary_ad_account?: string;
  ad_accounts?: Array<{ id: string; name?: string; currency?: string; account_status?: number }>;
}

export interface MetaPostOptions {
  validateOnly?: boolean;
}

// Field insights mac dinh cho phan tich creative (video).
// LUU Y (verify tu API that v23, 23/06/2026):
//  - video_3_sec_views DA BI KHAI TU o v23 -> KHONG dua vao day.
//  - video_continuous_2_sec_watched_actions co the rong tuy account -> hook lay tu play_curve.
export const DEFAULT_INSIGHT_FIELDS = [
  "ad_id", "ad_name", "campaign_name", "spend", "impressions", "reach",
  "clicks", "ctr", "cpc", "cpm", "inline_link_clicks",
  "actions", "action_values", "purchase_roas",
  "video_play_actions", "video_continuous_2_sec_watched_actions",
  "video_thruplay_watched_actions", "video_avg_time_watched_actions",
  "video_p25_watched_actions", "video_p50_watched_actions",
  "video_p75_watched_actions", "video_p95_watched_actions",
  "video_p100_watched_actions",
];

// Xep hang cua Meta so voi cac ad khac cung tranh 1 tep doi tuong. CHI hop le o level=ad.
// KHONG gop vao DEFAULT_INSIGHT_FIELDS: goi kem bo field video nang -> Meta tra 500 (verify 07/08/2026).
// Phai keo bang 1 request rieng roi merge theo ad_id.
export const RANKING_FIELDS = ["quality_ranking", "engagement_rate_ranking", "conversion_rate_ranking"];

export function resolveRepoPath(p: string): string {
  return path.isAbsolute(p) ? p : path.resolve(process.cwd(), p);
}

export function loadCreds(): MetaCreds {
  const token = process.env.META_ACCESS_TOKEN;
  const credPath = resolveRepoPath(process.env.META_CREDENTIALS_PATH ?? "config/meta-credentials.json");
  if (token) return { access_token: token, primary_ad_account: process.env.META_AD_ACCOUNT };
  if (!fs.existsSync(credPath)) {
    throw new Error(
      "Thieu credentials Meta Ads: chua co " + credPath +
      " va chua set META_ACCESS_TOKEN. Xem config/meta-ads-token-setup-guide.md."
    );
  }
  return JSON.parse(fs.readFileSync(credPath, "utf-8")) as MetaCreds;
}

export class MetaClient {
  private currencyOffsetCache = new Map<string, { currency?: string; currency_offset: number }>();

  constructor(
    private token: string,
    private version: string = process.env.META_GRAPH_VERSION ?? "v23.0"
  ) {}

  private safeError(json: any, params: Record<string, any> = {}): string {
    let text = JSON.stringify(json?.error ?? json);
    const secrets: string[] = [this.token];
    const collect = (value: any, key = "") => {
      const k = key.toLowerCase();
      const sensitiveKey = k.includes("token") || k.includes("ad_code") || key === "content_search_input";
      if (typeof value === "string" && sensitiveKey) secrets.push(value);
      else if (value && typeof value === "object") {
        for (const [childKey, childValue] of Object.entries(value)) collect(childValue, childKey);
      }
    };
    collect(params);
    for (const secret of secrets) text = text.replaceAll(secret, "[REDACTED]");
    return text;
  }

  private encodeParams(params: Record<string, any> = {}): URLSearchParams {
    const sp = new URLSearchParams();
    sp.set("access_token", this.token);
    for (const [k, v] of Object.entries(params)) {
      if (v === undefined || v === null || v === "") continue;
      // Object/array (vd time_range={since,until}, filtering[]) phai JSON-encode,
      // KHONG de String(v) bien thanh "[object Object]".
      sp.set(k, typeof v === "object" ? JSON.stringify(v) : String(v));
    }
    return sp;
  }

  private async raw(node: string, params: Record<string, any> = {}) {
    const url = new URL(`https://graph.facebook.com/${this.version}/${node}`);
    url.search = this.encodeParams(params).toString();
    const res = await fetch(url.toString());
    const json: any = await res.json().catch(() => ({}));
    return { ok: res.ok, status: res.status, json };
  }

  private async mutate(method: "POST" | "DELETE", node: string, params: Record<string, any> = {}): Promise<any> {
    const url = new URL(`https://graph.facebook.com/${this.version}/${node}`);
    const res = await fetch(url.toString(), {
      method,
      headers: { "content-type": "application/x-www-form-urlencoded" },
      body: this.encodeParams(params),
    });
    const json: any = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(`Meta Graph ${res.status}: ${this.safeError(json, params)}`);
    return json;
  }

  private async postMultipart(node: string, params: Record<string, any>, fileField: string, filePath: string): Promise<any> {
    const url = new URL(`https://graph.facebook.com/${this.version}/${node}`);
    const fd = new FormData();
    fd.set("access_token", this.token);
    for (const [k, v] of Object.entries(params)) {
      if (v === undefined || v === null || v === "") continue;
      fd.set(k, typeof v === "object" ? JSON.stringify(v) : String(v));
    }
    const resolved = resolveRepoPath(filePath);
    const buf = await fs.promises.readFile(resolved);
    fd.set(fileField, new Blob([new Uint8Array(buf)]), path.basename(resolved));
    const res = await fetch(url.toString(), { method: "POST", body: fd });
    const json: any = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(`Meta Graph ${res.status}: ${this.safeError(json, params)}`);
    return json;
  }

  // Theo paging.next cua Graph de lay het cac trang (tranh mat ad im lang khi vuot limit).
  private async followPaging(firstJson: any, max = 25, budgetMs = 30000): Promise<{ rows: any[]; truncated: boolean }> {
    const start = Date.now();
    let rows: any[] = firstJson?.data ?? [];
    let next: string | undefined = firstJson?.paging?.next;
    let pages = 0;
    // Chan ca theo so trang VA theo thoi gian -> 1 tool call khong vuot timeout MCP (~60s).
    while (next && pages < max && Date.now() - start < budgetMs) {
      const nx: any = await fetch(next).then((x) => x.json()).catch(() => ({}));
      rows = rows.concat(nx?.data ?? []);
      next = nx?.paging?.next;
      pages++;
    }
    return { rows, truncated: !!next };
  }

  async get(node: string, params: Record<string, any> = {}): Promise<any> {
    const r = await this.raw(node, params);
    if (!r.ok) throw new Error(`Meta Graph ${r.status}: ${this.safeError(r.json, params)}`);
    return r.json;
  }

  async post(node: string, params: Record<string, any> = {}, options: MetaPostOptions = {}): Promise<any> {
    const body = options.validateOnly
      ? { ...params, execution_options: ["validate_only"] }
      : params;
    return this.mutate("POST", node, body);
  }

  async del(node: string, params: Record<string, any> = {}): Promise<any> {
    return this.mutate("DELETE", node, params);
  }

  // Insights co tu-phuc-hoi: bo field invalid (#100) + tu thu nho khi "reduce data" (code 1).
  async insights(
    account: string,
    fields: string[],
    params: Record<string, any> = {}
  ): Promise<{ rows: any[]; fields: string[]; notes: string[] }> {
    let flist = [...fields];
    let limit = Number(params.limit ?? 50);
    const notes: string[] = [];
    const rest = { ...params }; delete (rest as any).limit;
    for (let i = 0; i < 30; i++) {
      const r = await this.raw(`${account}/insights`, { ...rest, fields: flist.join(","), limit });
      if (r.ok) {
        const { rows, truncated } = await this.followPaging(r.json);
        if (truncated) notes.push("truncated:paging_more_available");
        return { rows, fields: flist, notes };
      }
      const msg: string = r.json?.error?.message ?? "";
      const code = r.json?.error?.code;
      const m = msg.match(/nonexistent field \(([^)]+)\)/) || msg.match(/(\w+) is not valid for fields param/);
      if (m && flist.includes(m[1])) {
        notes.push(`drop_invalid_field:${m[1]}`);
        flist = flist.filter((f) => f !== m[1]);
        if (flist.length === 0) {
          throw new Error("insights: tat ca field deu invalid, khong con field hop le. " + notes.filter((nx) => nx.startsWith("drop_invalid_field")).join(", "));
        }
        continue;
      }
      // Meta tra 500 khi bo field qua nang (vd bo video_* + *_ranking cung luc) -> xu ly nhu "reduce data".
      if (code === 1 || r.status >= 500 || /reduce the amount of data/i.test(msg)) {
        // Bo field nang TRUOC (giam payload/row) -> giu page lon -> it trang -> nhanh.
        // Chi thu nho limit khi het field nang de bo (floor 10, tranh no so trang).
        const heavy = ["action_values", "frequency", "reach"].find((f) => flist.includes(f));
        if (heavy) { notes.push(`drop_heavy:${heavy}`); flist = flist.filter((f) => f !== heavy); continue; }
        if (limit > 10) { limit = Math.max(10, Math.floor(limit / 2)); notes.push(`shrink_limit:${limit}`); continue; }
      }
      throw new Error(`Meta Graph ${r.status}: ${this.safeError(r.json, { ...rest, fields: flist.join(","), limit })}`);
    }
    throw new Error("insights: het retry sau khi thu thu nho request. notes=" + notes.join(","));
  }

  // Retention curve theo tung giay cho 1 ad video. Tra mang % (index = giay), hoac null.
  async playCurve(adId: string, params: Record<string, any> = {}): Promise<number[] | null> {
    const j = await this.get(`${adId}/insights`, {
      fields: "impressions,video_play_actions,video_play_curve_actions", ...params,
    });
    const row = (j.data ?? [])[0];
    const pc = row?.video_play_curve_actions;
    if (!Array.isArray(pc) || !pc.length) return null;
    const entry = pc.find((a: any) => a.action_type === "video_view") ?? pc[0];
    return Array.isArray(entry?.value) ? entry.value.map((x: any) => Number(x)) : null;
  }

  async listAds(account: string, params: Record<string, any> = {}): Promise<any[]> {
    const j = await this.get(`${account}/ads`, {
      fields:
        "id,name,effective_status,creative{id,object_type,video_id,image_url,thumbnail_url,title,body,call_to_action_type,instagram_permalink_url}",
      limit: params.limit ?? 200, ...params,
    });
    const { rows } = await this.followPaging(j);
    return rows;
  }

  async listCampaigns(account: string, params: Record<string, any> = {}): Promise<any[]> {
    const effectiveStatus = params.effective_status_filter ?? params.effective_status;
    const rest = { ...params };
    delete rest.effective_status_filter;
    delete rest.effective_status;
    const j = await this.get(`${account}/campaigns`, {
      fields: "id,name,objective,status,effective_status,daily_budget,lifetime_budget",
      limit: params.limit ?? 200,
      ...(effectiveStatus ? { effective_status: effectiveStatus } : {}),
      ...rest,
    });
    const { rows } = await this.followPaging(j);
    return rows;
  }

  async listAdsets(parent: string, params: Record<string, any> = {}): Promise<any[]> {
    const j = await this.get(`${parent}/adsets`, {
      fields: "id,name,status,effective_status,daily_budget,lifetime_budget,optimization_goal,billing_event,campaign_id",
      limit: params.limit ?? 200,
      ...params,
    });
    const { rows } = await this.followPaging(j);
    return rows;
  }

  async getCurrencyOffset(account: string): Promise<{ currency?: string; currency_offset: number }> {
    const accountId = account.startsWith("act_") ? account : `act_${account}`;
    const cached = this.currencyOffsetCache.get(accountId);
    if (cached) return cached;
    const j = await this.get(accountId, { fields: "currency" });
    const offsets: Record<string, number> = { VND: 1, JPY: 1, KRW: 1, USD: 100, EUR: 100, GBP: 100, AUD: 100, CAD: 100, SGD: 100 };
    const raw = offsets[String(j.currency).toUpperCase()];
    if (!raw) throw new Error(`Chua khai currency_offset cho tien te ${j.currency} (Graph khong co field currency_offset). Them vao bang offsets trong getCurrencyOffset sau khi doi chieu tai lieu Meta.`);
    const out = { currency: j.currency as string | undefined, currency_offset: raw };
    this.currencyOffsetCache.set(accountId, out);
    return out;
  }

  async getEntityAccount(entityId: string): Promise<string> {
    const j = await this.get(entityId, { fields: "account_id" });
    if (!j.account_id) throw new Error(`Khong doc duoc account_id cua entity ${entityId}.`);
    return String(j.account_id).startsWith("act_") ? String(j.account_id) : `act_${j.account_id}`;
  }

  async uploadImage(account: string, input: { imageUrl?: string; imagePath?: string }): Promise<{ image_hash: string; raw: any }> {
    if (Boolean(input.imageUrl) === Boolean(input.imagePath)) throw new Error("Can dung dung 1 trong imageUrl hoac imagePath.");
    const json = input.imageUrl
      ? await this.post(`${account}/adimages`, { url: input.imageUrl })
      : await this.postMultipart(`${account}/adimages`, {}, "filename", input.imagePath as string);
    const images = json?.images;
    const first = images && typeof images === "object" ? Object.values(images)[0] as any : null;
    const hash = json?.hash ?? first?.hash;
    if (!hash) throw new Error(`Meta upload image khong tra image_hash: ${JSON.stringify(json)}`);
    return { image_hash: String(hash), raw: json };
  }

  async uploadVideo(account: string, input: { videoUrl?: string; videoPath?: string; name?: string }): Promise<{ video_id: string; raw: any }> {
    if (Boolean(input.videoUrl) === Boolean(input.videoPath)) throw new Error("Can dung dung 1 trong videoUrl hoac videoPath.");
    // v1 chi ho tro file_url hoac multipart file nho. Video lon nen dung resumable upload rieng.
    const json = input.videoUrl
      ? await this.post(`${account}/advideos`, { file_url: input.videoUrl, name: input.name })
      : await this.postMultipart(`${account}/advideos`, { name: input.name }, "source", input.videoPath as string);
    const id = json?.id ?? json?.video_id;
    if (!id) throw new Error(`Meta upload video khong tra video_id: ${JSON.stringify(json)}`);
    return { video_id: String(id), raw: json };
  }

  async listAccountsLive(): Promise<any[]> {
    const j = await this.get("me/adaccounts", {
      fields: "id,account_id,name,currency,account_status", limit: 200,
    });
    return j.data ?? [];
  }
}
