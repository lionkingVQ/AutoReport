// index.ts — MCP server cho TikTok Ads (Marketing API v1.3).
// Logic transport o tiktok-client.ts, build report o report.ts. File nay chi:
//  - load creds, dang ky tool (JSON Schema viet tay), dispatch, gate read-only.
// Style giong meta-ads-mcp: ESM + StdioServerTransport + top-level await.
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { loadCreds, TikTokClient, DEFAULT_REPORT_METRICS } from "./tiktok-client.js";
import { buildReportParams, DATA_LEVELS } from "./report.js";

const CREDS = loadCreds();
const CREDS_MISSING = !CREDS.access_token;
const CREDS_MISSING_MESSAGE =
  "Chua co token TikTok Ads (" + (CREDS._credPath ?? "config/tiktok-credentials.json") +
  "). Server da san sang — chi can lay token theo config/tiktok-ads-token-setup-guide.md va luu vao file do (xem .example).";
const TIKTOK_READONLY = (process.env.TIKTOK_READONLY ?? "true").toLowerCase() !== "false";
const client = new TikTokClient(CREDS.access_token);
const READONLY_MESSAGE =
  "Read-only dang bat (TIKTOK_READONLY=true). De ghi/tao/sua/xoa quang cao TikTok: set TIKTOK_READONLY=false trong .mcp.json va truyen confirm:true.";

function jsonText(d: any) { return { content: [{ type: "text", text: JSON.stringify(d, null, 2) }] }; }

// Resolve advertiser_id: args -> primary -> phan tu dau trong creds.
function adv(a: any): string {
  const x = a?.advertiser_id ?? CREDS.primary_advertiser_id ?? CREDS.advertiser_ids?.[0]?.advertiser_id;
  if (!x) throw new Error("Khong xac dinh duoc advertiser_id (truyen advertiser_id hoac set primary_advertiser_id trong config).");
  return String(x);
}

function assertWriteAllowed(args: any) {
  if (TIKTOK_READONLY) throw new Error(READONLY_MESSAGE);
  if (args?.confirm !== true) throw new Error("Hanh dong ghi can confirm:true.");
}
function confirmSchema() { return { type: "boolean", description: "Bat buoc true de thuc thi ghi." }; }
function requireApp(): { app_id: string; app_secret: string } {
  if (!CREDS.app_id || !CREDS.app_secret) throw new Error("Endpoint nay can app_id + app_secret trong config/tiktok-credentials.json.");
  return { app_id: CREDS.app_id, app_secret: CREDS.app_secret };
}

const tools = [
  // ===================== READ (luon bat) =====================
  {
    name: "tiktok_list_advertisers",
    description: "READ: Liet ke advertiser (ad account) ma token uy quyen. Tra advertiser_id + ten. Can app_id + app_secret trong config.",
    inputSchema: { type: "object", properties: {} },
  },
  {
    name: "tiktok_advertiser_info",
    description: "READ: Chi tiet ad account (ten, currency, timezone, status...) cho 1 hoac nhieu advertiser_id.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_ids: { type: "array", items: { type: "string" }, description: "Mang advertiser_id. Bo trong = dung advertiser mac dinh trong config." },
        fields: { type: "array", items: { type: "string" }, description: "Gioi han cot tra ve (optional)." },
      },
    },
  },
  {
    name: "tiktok_get_report",
    description: "READ: So lieu hieu suat tong hop (/report/integrated/get/). Default report_type=BASIC, data_level=AUCTION_CAMPAIGN. dimensions tu dong theo data_level; by_day=true them stat_time_day. Tra spend/impressions/clicks/ctr/cpc/conversion/video metrics.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string", description: "Bo trong = advertiser mac dinh." },
        report_type: { type: "string", description: "BASIC | AUDIENCE | PLAYABLE_MATERIAL | CATALOG | BC. Mac dinh BASIC." },
        data_level: { type: "string", enum: [...DATA_LEVELS], description: "Cap do report. Mac dinh AUCTION_CAMPAIGN." },
        dimensions: { type: "array", items: { type: "string" }, description: "Override dimensions. Bo trong = tu suy tu data_level (+ stat_time_day neu by_day)." },
        metrics: { type: "array", items: { type: "string" }, description: "Override metrics. Bo trong = bo metric mac dinh." },
        by_day: { type: "boolean", description: "true = breakdown theo ngay (them stat_time_day)." },
        start_date: { type: "string", description: "'YYYY-MM-DD' (theo timezone advertiser)." },
        end_date: { type: "string", description: "'YYYY-MM-DD'." },
        query_lifetime: { type: "boolean", description: "true = lay lifetime, bo qua start/end." },
        page: { type: "number" },
        page_size: { type: "number", description: "Mac dinh 100 (toi da ~1000)." },
        filtering: { type: "array", items: { type: "object" }, description: "Mang filter object [{field_name, filter_type, filter_value}]." },
        enable_total_metrics: { type: "boolean", description: "true = tra them dong total." },
        order_field: { type: "string" },
        order_type: { type: "string", description: "ASC | DESC." },
      },
    },
  },
  {
    name: "tiktok_list_campaigns",
    description: "READ: Liet ke campaign cua advertiser (campaign_id, objective, budget, status).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        filtering: { type: "object", description: "Optional: {campaign_ids:[], objective_type, primary_status...}." },
        fields: { type: "array", items: { type: "string" } },
        page_size: { type: "number" },
      },
    },
  },
  {
    name: "tiktok_list_adgroups",
    description: "READ: Liet ke ad group (targeting, bid, budget, schedule, status).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        filtering: { type: "object", description: "Optional: {campaign_ids:[], adgroup_ids:[], primary_status...}." },
        fields: { type: "array", items: { type: "string" } },
        page_size: { type: "number" },
      },
    },
  },
  {
    name: "tiktok_list_ads",
    description: "READ: Liet ke ad + trang thai duyet (secondary_status). Ad moi vao IN_REVIEW truoc khi phan phoi.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        filtering: { type: "object", description: "Optional: {campaign_ids:[], adgroup_ids:[], ad_ids:[]...}." },
        fields: { type: "array", items: { type: "string" } },
        page_size: { type: "number" },
      },
    },
  },
  {
    name: "tiktok_list_videos",
    description: "READ: Tim video creative trong Asset Library cua advertiser (/file/video/ad/search/).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        filtering: { type: "object", description: "Optional: {video_ids:[], material_ids:[]...}." },
        page_size: { type: "number" },
      },
    },
  },
  {
    name: "tiktok_video_info",
    description: "READ: Metadata + trang thai xu ly cua video da upload (/file/video/ad/info/). Poll cho toi khi co video_cover_url = ready.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        video_ids: { type: "array", items: { type: "string" }, description: "Mang video_id (bat buoc)." },
      },
      required: ["video_ids"],
    },
  },
  {
    name: "tiktok_image_info",
    description: "READ: Metadata cua anh da upload (/file/image/ad/info/).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        image_ids: { type: "array", items: { type: "string" }, description: "Mang image_id (bat buoc)." },
      },
      required: ["image_ids"],
    },
  },
  {
    name: "tiktok_list_identities",
    description: "READ: Danh sach identity cua advertiser (/identity/get/). Moi ad can 1 identity. identity_type=AUTH_CODE = identity tao tu ma Spark Ads creator cung cap.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        identity_type: { type: "string", description: "CUSTOMIZED_USER | AUTH_CODE | TT_USER | BC_AUTH_TT (optional)." },
        page_size: { type: "number" },
      },
    },
  },
  {
    name: "tiktok_identity_video_info",
    description: "READ: Thong tin post TikTok cua 1 identity da uy quyen (/identity/video/info/) — dung cho SPARK ADS (post code creator cung cap). Tra item_id + cover/preview de gan vao tiktok_create_ad.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        identity_type: { type: "string", description: "AUTH_CODE | TT_USER | BC_AUTH_TT (bat buoc)." },
        identity_id: { type: "string", description: "Bat buoc — lay tu tiktok_list_identities." },
        item_id: { type: "string", description: "ID post TikTok goc (bat buoc)." },
        identity_authorized_bc_id: { type: "string", description: "Khi identity uy quyen qua Business Center (optional)." },
      },
      required: ["identity_type", "identity_id", "item_id"],
    },
  },
  {
    name: "tiktok_list_business_centers",
    description: "READ: Liet ke Business Center ma token co quyen (/bc/get/).",
    inputSchema: { type: "object", properties: { page_size: { type: "number" } } },
  },
  {
    name: "tiktok_bc_advertisers",
    description: "READ: Liet ke advertiser trong 1 Business Center (/bc/advertiser/get/).",
    inputSchema: {
      type: "object",
      properties: { bc_id: { type: "string", description: "Business Center ID (bat buoc)." }, page_size: { type: "number" } },
      required: ["bc_id"],
    },
  },
  {
    name: "tiktok_tool_region",
    description: "READ: Danh sach region_code de targeting (/tool/region/). Phu thuoc placements + objective_type.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        placements: { type: "array", items: { type: "string" }, description: "vd [\"PLACEMENT_TIKTOK\"]." },
        objective_type: { type: "string", description: "Bat buoc voi mot so context." },
      },
    },
  },
  {
    name: "tiktok_tool_language",
    description: "READ: Danh sach ma ngon ngu de targeting (/tool/language/).",
    inputSchema: { type: "object", properties: { advertiser_id: { type: "string" } } },
  },
  {
    name: "tiktok_tool_interest",
    description: "READ: Cay interest category de targeting (/tool/interest_category/).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        version: { type: "string", description: "vd v2 (interest_category_v2)." },
        placements: { type: "array", items: { type: "string" } },
        language: { type: "string" },
      },
    },
  },

  // ===================== WRITE (gate TIKTOK_READONLY + confirm:true) =====================
  {
    name: "tiktok_create_campaign",
    description: "WRITE: Tao campaign moi. operation_status bi EP 'DISABLE' (khong tu tieu tien) — dung tiktok_set_status de bat ENABLE.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        campaign_name: { type: "string" },
        objective_type: { type: "string", description: "vd APP_PROMOTION | TRAFFIC | WEB_CONVERSIONS | REACH | VIDEO_VIEWS | LEAD_GENERATION | PRODUCT_SALES." },
        budget_mode: { type: "string", description: "BUDGET_MODE_INFINITE | BUDGET_MODE_DAY | BUDGET_MODE_TOTAL." },
        budget: { type: "number", description: "Bat buoc neu budget_mode != INFINITE (theo currency ad account)." },
        budget_optimize_on: { type: "boolean", description: "true = bat CBO (budget o campaign)." },
        extra: { type: "object", description: "Field TikTok bo sung (passthrough)." },
        confirm: confirmSchema(),
      },
      required: ["campaign_name", "objective_type", "confirm"],
    },
  },
  {
    name: "tiktok_update_campaign",
    description: "WRITE: Sua campaign (ten, budget, budget_mode, CBO). objective_type KHONG doi duoc.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        campaign_id: { type: "string" },
        params: { type: "object", description: "Field can sua (campaign_name, budget, budget_mode, budget_optimize_on...)." },
        confirm: confirmSchema(),
      },
      required: ["campaign_id", "params", "confirm"],
    },
  },
  {
    name: "tiktok_create_adgroup",
    description: "WRITE: Tao ad group (targeting/bid/budget/schedule/placement). operation_status bi EP 'DISABLE'. Cac field theo TikTok API truyen trong params.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        campaign_id: { type: "string" },
        adgroup_name: { type: "string" },
        params: { type: "object", description: "Field TikTok adgroup/create (optimization_goal, billing_event, pacing, budget_mode, budget, schedule_type, schedule_start_time, location_ids, placements, bid_type, bid_price, pixel_id...)." },
        confirm: confirmSchema(),
      },
      required: ["campaign_id", "adgroup_name", "params", "confirm"],
    },
  },
  {
    name: "tiktok_update_adgroup",
    description: "WRITE: Sua ad group (bid, budget cap adgroup, targeting, schedule). Mot so field khoa sau khi co spend.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        adgroup_id: { type: "string" },
        params: { type: "object", description: "Field can sua." },
        confirm: confirmSchema(),
      },
      required: ["adgroup_id", "params", "confirm"],
    },
  },
  {
    name: "tiktok_smart_plus_update_budget",
    description: "WRITE: Sua budget cho campaign/adgroup Upgraded Smart Plus (Smart+). Endpoint /campaign/update/ va /adgroup/update/ thuong tu choi Smart+ (loi 40002) — dung tool nay thay the. level=campaign dung /smart_plus/campaign/update/, level=adgroup dung /smart_plus/adgroup/update/.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        level: { type: "string", enum: ["campaign", "adgroup"] },
        id: { type: "string", description: "campaign_id (level=campaign) hoac adgroup_id (level=adgroup)." },
        budget: { type: "number", description: "Budget moi (theo currency ad account)." },
        extra: { type: "object", description: "Field Smart+ bo sung (min_budget, bid_price, conversion_bid_price, roas_bid...)." },
        confirm: confirmSchema(),
      },
      required: ["level", "id", "budget", "confirm"],
    },
  },
  {
    name: "tiktok_create_ad",
    description: "WRITE: Tao ad trong ad group (gom SPARK ADS). operation_status bi EP 'DISABLE'. Creative thuong: upload video/image (video_id/image_ids) + identity_id. SPARK ADS (boost post creator): truyen tiktok_item_id (post goc) + identity_id + identity_type (TT_USER/AUTH_CODE) + identity_authorized_bc_id, KHONG can upload video.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        adgroup_id: { type: "string" },
        creatives: { type: "array", items: { type: "object" }, description: "Mang creative TikTok. Thuong: ad_name, ad_format, ad_text, call_to_action, video_id/image_ids, identity_id, identity_type, landing_page_url. SPARK ADS: tiktok_item_id, identity_id, identity_type, identity_authorized_bc_id, music_id, dark_post_status, item_duet_status, item_stitch_status." },
        confirm: confirmSchema(),
      },
      required: ["adgroup_id", "creatives", "confirm"],
    },
  },
  {
    name: "tiktok_update_ad",
    description: "WRITE: Sua ad (ad_text, CTA, landing page, creative). Doi creative -> ad quay lai IN_REVIEW. Moi creative can ad_id.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        adgroup_id: { type: "string" },
        creatives: { type: "array", items: { type: "object" }, description: "Mang creative, moi phan tu co ad_id + field can sua." },
        confirm: confirmSchema(),
      },
      required: ["creatives", "confirm"],
    },
  },
  {
    name: "tiktok_authorize_spark_code",
    description: "WRITE (an toan — KHONG tieu tien): Nap ma Spark Ads (post code creator cung cap) qua /tt_video/authorize/. Tra identity_id (AUTH_CODE) de dung trong tiktok_create_ad lam Spark Ad. Khong tao ad, khong tieu tien.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        auth_code: { type: "string", description: "Ma Spark Ads creator generate (post code)." },
        confirm: confirmSchema(),
      },
      required: ["auth_code", "confirm"],
    },
  },
  {
    name: "tiktok_set_status",
    description: "WRITE: Bat/tat/xoa campaign|adgroup|ad (batch). operation_status: ENABLE (chay - bat dau tieu tien) | DISABLE (tam dung) | DELETE (xoa vinh vien, KHONG hoan tac).",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        level: { type: "string", enum: ["campaign", "adgroup", "ad"] },
        ids: { type: "array", items: { type: "string" }, description: "Mang id can doi trang thai." },
        operation_status: { type: "string", enum: ["ENABLE", "DISABLE", "DELETE"] },
        confirm: confirmSchema(),
      },
      required: ["level", "ids", "operation_status", "confirm"],
    },
  },
  {
    name: "tiktok_upload_video",
    description: "WRITE: Upload video creative (UPLOAD_BY_URL hoac UPLOAD_BY_FILE local). Tra video_id. Video xu ly bat dong bo -> poll tiktok_video_info toi khi co video_cover_url.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        video_url: { type: "string", description: "URL public (UPLOAD_BY_URL)." },
        video_path: { type: "string", description: "Path file local (UPLOAD_BY_FILE — tu tinh MD5 signature)." },
        file_name: { type: "string" },
        confirm: confirmSchema(),
      },
      required: ["confirm"],
    },
  },
  {
    name: "tiktok_upload_image",
    description: "WRITE: Upload anh creative (UPLOAD_BY_URL hoac UPLOAD_BY_FILE local). Tra image_id.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        image_url: { type: "string" },
        image_path: { type: "string" },
        file_name: { type: "string" },
        confirm: confirmSchema(),
      },
      required: ["confirm"],
    },
  },
  {
    name: "tiktok_create_identity",
    description: "WRITE: Tao CUSTOMIZED_USER identity (display_name + avatar) de gan vao ad. image_uri = image_id da upload.",
    inputSchema: {
      type: "object",
      properties: {
        advertiser_id: { type: "string" },
        display_name: { type: "string" },
        image_uri: { type: "string", description: "image_id tu tiktok_upload_image (lam avatar)." },
        confirm: confirmSchema(),
      },
      required: ["display_name", "confirm"],
    },
  },
];

const server = new Server({ name: "tiktok-ads-mcp", version: "1.0.0" }, { capabilities: { tools: {} } });
server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools }));
server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args = {} } = req.params as any;
  try {
    if (CREDS_MISSING) throw new Error(CREDS_MISSING_MESSAGE);
    // ===================== READ =====================
    if (name === "tiktok_list_advertisers") {
      const app = requireApp();
      const list = await client.listAdvertisers(app.app_id, app.app_secret);
      return jsonText({ readonly: TIKTOK_READONLY, count: list.length, advertisers: list });
    }

    if (name === "tiktok_advertiser_info") {
      const ids = (args.advertiser_ids && args.advertiser_ids.length) ? args.advertiser_ids.map(String) : [adv(args)];
      const params: Record<string, any> = { advertiser_ids: ids };
      if (args.fields) params.fields = args.fields;
      const data = await client.get("/advertiser/info/", params);
      return jsonText({ readonly: TIKTOK_READONLY, advertisers: data?.list ?? data });
    }

    if (name === "tiktok_get_report") {
      const params = buildReportParams({ ...args, advertiser_id: adv(args) });
      const data = await client.get("/report/integrated/get/", params);
      return jsonText({
        readonly: TIKTOK_READONLY, advertiser_id: params.advertiser_id, data_level: params.data_level,
        dimensions: params.dimensions, metrics_used: params.metrics ?? DEFAULT_REPORT_METRICS,
        page_info: data?.page_info ?? null, count: (data?.list ?? []).length, list: data?.list ?? [],
      });
    }

    if (name === "tiktok_list_campaigns") {
      const r = await client.getAll("/campaign/get/", { advertiser_id: adv(args), filtering: args.filtering, fields: args.fields }, "list", args.page_size ?? 100);
      return jsonText({ readonly: TIKTOK_READONLY, count: r.list.length, campaigns: r.list, page_info: r.page_info });
    }

    if (name === "tiktok_list_adgroups") {
      const r = await client.getAll("/adgroup/get/", { advertiser_id: adv(args), filtering: args.filtering, fields: args.fields }, "list", args.page_size ?? 100);
      return jsonText({ readonly: TIKTOK_READONLY, count: r.list.length, adgroups: r.list, page_info: r.page_info });
    }

    if (name === "tiktok_list_ads") {
      const r = await client.getAll("/ad/get/", { advertiser_id: adv(args), filtering: args.filtering, fields: args.fields }, "list", args.page_size ?? 100);
      return jsonText({ readonly: TIKTOK_READONLY, count: r.list.length, ads: r.list, page_info: r.page_info });
    }

    if (name === "tiktok_list_videos") {
      const r = await client.getAll("/file/video/ad/search/", { advertiser_id: adv(args), filtering: args.filtering }, "list", args.page_size ?? 100);
      return jsonText({ readonly: TIKTOK_READONLY, count: r.list.length, videos: r.list, page_info: r.page_info });
    }

    if (name === "tiktok_video_info") {
      if (!args.video_ids?.length) throw new Error("Thieu video_ids.");
      const data = await client.get("/file/video/ad/info/", { advertiser_id: adv(args), video_ids: args.video_ids.map(String) });
      return jsonText({ readonly: TIKTOK_READONLY, videos: data?.list ?? data });
    }

    if (name === "tiktok_image_info") {
      if (!args.image_ids?.length) throw new Error("Thieu image_ids.");
      const data = await client.get("/file/image/ad/info/", { advertiser_id: adv(args), image_ids: args.image_ids.map(String) });
      return jsonText({ readonly: TIKTOK_READONLY, images: data?.list ?? data });
    }

    if (name === "tiktok_list_identities") {
      const params: Record<string, any> = { advertiser_id: adv(args), page_size: args.page_size ?? 100 };
      if (args.identity_type) params.identity_type = args.identity_type;
      const data = await client.get("/identity/get/", params);
      return jsonText({ readonly: TIKTOK_READONLY, identities: data?.identity_list ?? data?.list ?? data });
    }

    if (name === "tiktok_identity_video_info") {
      if (!args.identity_type || !args.identity_id || !args.item_id) throw new Error("Thieu identity_type/identity_id/item_id.");
      const params: Record<string, any> = {
        advertiser_id: adv(args),
        identity_type: args.identity_type,
        identity_id: String(args.identity_id),
        item_id: String(args.item_id),
      };
      if (args.identity_authorized_bc_id) params.identity_authorized_bc_id = String(args.identity_authorized_bc_id);
      const data = await client.get("/identity/video/info/", params);
      return jsonText({ readonly: TIKTOK_READONLY, video: data });
    }

    if (name === "tiktok_list_business_centers") {
      const data = await client.get("/bc/get/", { page_size: args.page_size ?? 100 });
      return jsonText({ readonly: TIKTOK_READONLY, business_centers: data?.list ?? data });
    }

    if (name === "tiktok_bc_advertisers") {
      if (!args.bc_id) throw new Error("Thieu bc_id.");
      const data = await client.get("/bc/advertiser/get/", { bc_id: String(args.bc_id), page_size: args.page_size ?? 100 });
      return jsonText({ readonly: TIKTOK_READONLY, advertisers: data?.list ?? data });
    }

    if (name === "tiktok_tool_region") {
      const params: Record<string, any> = { advertiser_id: adv(args) };
      if (args.placements) params.placements = args.placements;
      if (args.objective_type) params.objective_type = args.objective_type;
      const data = await client.get("/tool/region/", params);
      return jsonText({ readonly: TIKTOK_READONLY, regions: data?.list ?? data });
    }

    if (name === "tiktok_tool_language") {
      const data = await client.get("/tool/language/", { advertiser_id: adv(args) });
      return jsonText({ readonly: TIKTOK_READONLY, languages: data?.list ?? data });
    }

    if (name === "tiktok_tool_interest") {
      const params: Record<string, any> = { advertiser_id: adv(args) };
      if (args.version) params.version = args.version;
      if (args.placements) params.placements = args.placements;
      if (args.language) params.language = args.language;
      const data = await client.get("/tool/interest_category/", params);
      return jsonText({ readonly: TIKTOK_READONLY, interest_categories: data?.interest_categories ?? data?.list ?? data });
    }

    // ===================== WRITE =====================
    if (name === "tiktok_create_campaign") {
      assertWriteAllowed(args);
      if (!args.campaign_name || !args.objective_type) throw new Error("Thieu campaign_name hoac objective_type.");
      const body: Record<string, any> = {
        advertiser_id: adv(args),
        campaign_name: args.campaign_name,
        objective_type: args.objective_type,
        operation_status: "DISABLE", // ep an toan
        ...(args.extra ?? {}),
      };
      if (args.budget_mode) body.budget_mode = args.budget_mode;
      if (args.budget !== undefined) body.budget = args.budget;
      if (args.budget_optimize_on !== undefined) body.budget_optimize_on = args.budget_optimize_on;
      const data = await client.post("/campaign/create/", body);
      return jsonText({ advertiser_id: body.advertiser_id, operation_status: "DISABLE", result: data });
    }

    if (name === "tiktok_update_campaign") {
      assertWriteAllowed(args);
      if (!args.campaign_id || !args.params) throw new Error("Thieu campaign_id hoac params.");
      const body = { advertiser_id: adv(args), campaign_id: String(args.campaign_id), ...args.params };
      const data = await client.post("/campaign/update/", body);
      return jsonText({ advertiser_id: body.advertiser_id, campaign_id: body.campaign_id, result: data });
    }

    if (name === "tiktok_create_adgroup") {
      assertWriteAllowed(args);
      if (!args.campaign_id || !args.adgroup_name || !args.params) throw new Error("Thieu campaign_id/adgroup_name/params.");
      const body = {
        advertiser_id: adv(args),
        campaign_id: String(args.campaign_id),
        adgroup_name: args.adgroup_name,
        operation_status: "DISABLE", // ep an toan
        ...args.params,
      };
      const data = await client.post("/adgroup/create/", body);
      return jsonText({ advertiser_id: body.advertiser_id, operation_status: "DISABLE", result: data });
    }

    if (name === "tiktok_update_adgroup") {
      assertWriteAllowed(args);
      if (!args.adgroup_id || !args.params) throw new Error("Thieu adgroup_id hoac params.");
      const body = { advertiser_id: adv(args), adgroup_id: String(args.adgroup_id), ...args.params };
      const data = await client.post("/adgroup/update/", body);
      return jsonText({ advertiser_id: body.advertiser_id, adgroup_id: body.adgroup_id, result: data });
    }

    if (name === "tiktok_smart_plus_update_budget") {
      assertWriteAllowed(args);
      if (!args.level || !args.id || args.budget === undefined) throw new Error("Thieu level/id/budget.");
      const idField = args.level === "campaign" ? "campaign_id" : "adgroup_id";
      const pathStr = args.level === "campaign" ? "/smart_plus/campaign/update/" : "/smart_plus/adgroup/update/";
      const body: Record<string, any> = { advertiser_id: adv(args), [idField]: String(args.id), budget: args.budget, ...(args.extra ?? {}) };
      const data = await client.post(pathStr, body);
      return jsonText({ advertiser_id: body.advertiser_id, [idField]: body[idField], budget: body.budget, result: data });
    }

    if (name === "tiktok_create_ad") {
      assertWriteAllowed(args);
      if (!args.adgroup_id || !args.creatives?.length) throw new Error("Thieu adgroup_id hoac creatives.");
      const body = {
        advertiser_id: adv(args),
        adgroup_id: String(args.adgroup_id),
        operation_status: "DISABLE", // ep an toan
        creatives: args.creatives,
      };
      const data = await client.post("/ad/create/", body);
      return jsonText({ advertiser_id: body.advertiser_id, operation_status: "DISABLE", result: data });
    }

    if (name === "tiktok_update_ad") {
      assertWriteAllowed(args);
      if (!args.creatives?.length) throw new Error("Thieu creatives.");
      const body: Record<string, any> = { advertiser_id: adv(args), creatives: args.creatives };
      if (args.adgroup_id) body.adgroup_id = String(args.adgroup_id);
      const data = await client.post("/ad/update/", body);
      return jsonText({ advertiser_id: body.advertiser_id, result: data });
    }

    if (name === "tiktok_authorize_spark_code") {
      assertWriteAllowed(args);
      if (!args.auth_code) throw new Error("Thieu auth_code (ma Spark post code).");
      const data = await client.post("/tt_video/authorize/", { advertiser_id: adv(args), auth_code: String(args.auth_code) });
      return jsonText({ advertiser_id: adv(args), identity_id: data?.identity_id ?? null, identity_type: "AUTH_CODE", note: "Dung identity_id nay trong tiktok_create_ad (identity_type=AUTH_CODE) de tao Spark Ad.", result: data });
    }

    if (name === "tiktok_set_status") {
      assertWriteAllowed(args);
      if (!args.level || !args.ids?.length || !args.operation_status) throw new Error("Thieu level/ids/operation_status.");
      const ids = args.ids.map(String);
      const op = String(args.operation_status);
      let pathStr: string;
      const body: Record<string, any> = { advertiser_id: adv(args), operation_status: op };
      if (args.level === "campaign") { pathStr = "/campaign/status/update/"; body.campaign_ids = ids; }
      else if (args.level === "adgroup") { pathStr = "/adgroup/status/update/"; body.adgroup_ids = ids; }
      else if (args.level === "ad") { pathStr = "/ad/status/update/"; body.ad_ids = ids; }
      else throw new Error("level chi ho tro campaign|adgroup|ad.");
      const data = await client.post(pathStr, body);
      return jsonText({ advertiser_id: body.advertiser_id, level: args.level, operation_status: op, count: ids.length, result: data });
    }

    if (name === "tiktok_upload_video") {
      assertWriteAllowed(args);
      if (!args.video_url && !args.video_path) throw new Error("Can video_url hoac video_path.");
      const data = await client.uploadVideo(adv(args), { videoUrl: args.video_url, videoPath: args.video_path, fileName: args.file_name });
      return jsonText({ advertiser_id: adv(args), result: data });
    }

    if (name === "tiktok_upload_image") {
      assertWriteAllowed(args);
      if (!args.image_url && !args.image_path) throw new Error("Can image_url hoac image_path.");
      const data = await client.uploadImage(adv(args), { imageUrl: args.image_url, imagePath: args.image_path, fileName: args.file_name });
      return jsonText({ advertiser_id: adv(args), result: data });
    }

    if (name === "tiktok_create_identity") {
      assertWriteAllowed(args);
      if (!args.display_name) throw new Error("Thieu display_name.");
      const body: Record<string, any> = { advertiser_id: adv(args), display_name: args.display_name };
      if (args.image_uri) body.image_uri = args.image_uri;
      const data = await client.post("/identity/create/", body);
      return jsonText({ advertiser_id: body.advertiser_id, result: data });
    }

    return { content: [{ type: "text", text: `Unknown tool: ${name}` }], isError: true };
  } catch (err: any) {
    return { content: [{ type: "text", text: `Loi: ${err.message}` }], isError: true };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
