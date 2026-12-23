// index.ts - MCP server mong cho Meta Ads.
// Logic that nam o meta-client.ts + metrics.ts (shared core). File nay chi:
//  - load creds, dang ky tool, dispatch, gate read-only.
// Style giong asc-mcp/play-mcp: ESM + StdioServerTransport + top-level await.
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { loadCreds, MetaClient, DEFAULT_INSIGHT_FIELDS, RANKING_FIELDS } from "./meta-client.js";
import { computeCreativeMetrics } from "./metrics.js";

const CREDS = loadCreds();
const META_READONLY = (process.env.META_READONLY ?? "true").toLowerCase() !== "false";
const client = new MetaClient(CREDS.access_token);
const READONLY_MESSAGE = "Read-only dang bat (META_READONLY=true). De ghi Meta Ads can token co ads_management, set META_READONLY=false va truyen confirm:true.";

function acct(a: any): string {
  const x = a?.account ?? CREDS.primary_ad_account ?? CREDS.ad_accounts?.[0]?.id;
  if (!x) throw new Error("Khong xac dinh duoc ad account (truyen account: act_... hoac set primary_ad_account trong config).");
  return String(x).startsWith("act_") ? String(x) : `act_${x}`;
}
function jsonText(d: any) { return { content: [{ type: "text", text: JSON.stringify(d, null, 2) }] }; }
function spendNum(c: any): number { const x = Number(c?.raw?.spend); return Number.isFinite(x) ? x : 0; }
function timeParams(a: any): Record<string, any> {
  return a?.time_range ? { time_range: a.time_range } : { date_preset: a?.date_preset ?? "last_30d" };
}
function assertWriteAllowed(args: any) {
  if (META_READONLY) throw new Error(READONLY_MESSAGE);
  if (args?.confirm !== true) throw new Error("Hanh dong ghi can confirm:true.");
}
function assertStatus(status: any): "PAUSED" | "ACTIVE" | "ARCHIVED" {
  if (!["PAUSED", "ACTIVE", "ARCHIVED"].includes(String(status))) throw new Error("status chi ho tro PAUSED|ACTIVE|ARCHIVED.");
  return String(status) as "PAUSED" | "ACTIVE" | "ARCHIVED";
}
function exactlyOne(a: any, b: any, labelA: string, labelB: string) {
  if (Boolean(a !== undefined && a !== null) === Boolean(b !== undefined && b !== null)) throw new Error(`Can dung dung 1 trong ${labelA} hoac ${labelB}.`);
}
async function budgetMinor(account: string, amount: any) {
  const n = Number(amount);
  if (!Number.isFinite(n) || n <= 0) throw new Error("budget phai la so duong theo don vi tien chinh.");
  const cur = await client.getCurrencyOffset(account);
  return { minor: Math.round(n * cur.currency_offset), currency: cur.currency, currency_offset: cur.currency_offset };
}
function confirmSchema() {
  return { type: "boolean", description: "Bat buoc true de thuc thi ghi." };
}
const CREATOR_AD_PERMISSION_TYPES = [
  "AUTOMATION_BRIEFS_PERMISSION",
  "FB_ADS_PERMISSION",
  "FB_AFFILIATE_ADS_PERMISSION",
  "FB_ORGANIC_PERMISSION",
  "FB_POST_PERMISSION",
  "FB_PRODUCT_TAG_PERMISSION",
  "IG_ADS_PERMISSION",
  "IG_ADS_PERMISSION_DIRECTION_AGNOSTIC",
  "IG_ORGANIC_PERMISSION",
  "IG_POST_PERMISSION",
  "SAME_BUSINESS_PERMISSION",
  "UGC_CREATOR_PAYMENTS_PERMISSION",
] as const;
function validateBrandedContent(value: any) {
  if (!value || typeof value !== "object" || Array.isArray(value)) throw new Error("branded_content phai la object.");
  const hasPartners = Array.isArray(value.partners) && value.partners.length > 0;
  const hasContentInput = Boolean(value.content_search_input);
  const hasBoostToken = Boolean(value.instagram_boost_post_access_token || value.facebook_boost_post_access_token);
  if (!hasPartners && !hasBoostToken && !hasContentInput) throw new Error("branded_content can partners[], Partnership Ad Code token hoac content_search_input.");
  if (hasPartners && !value.creator_ad_permission_type) throw new Error("branded_content co partners[] thi can creator_ad_permission_type.");
  if (value.creator_ad_permission_type !== undefined && !CREATOR_AD_PERMISSION_TYPES.includes(String(value.creator_ad_permission_type) as any)) {
    throw new Error(`branded_content.creator_ad_permission_type khong hop le. Gia tri v23: ${CREATOR_AD_PERMISSION_TYPES.join("|")}.`);
  }
  for (const partner of value.partners ?? []) {
    if (!partner || typeof partner !== "object" || Array.isArray(partner) || (!partner.fb_page_id && !partner.ig_user_id)) {
      throw new Error("Moi branded_content partner can fb_page_id hoac ig_user_id.");
    }
  }
}
function validateSponsorObject(value: any, field: string, idField: string) {
  if (!value || typeof value !== "object" || Array.isArray(value) || !value[idField]) throw new Error(`${field} can ${idField}.`);
}
function compactPaging(value: any) {
  if (!value?.paging) return undefined;
  return { cursors: value.paging.cursors ?? null };
}

const tools = [
  {
    name: "meta_list_accounts",
    description: "Liet ke cac ad account da biet (tu config/meta-credentials.json): id, ten, currency, status + trang thai readonly. Khong tra token.",
    inputSchema: { type: "object", properties: { live: { type: "boolean", description: "true = goi /me/adaccounts lay truc tiep tu Meta thay vi tu config." } } },
  },
  {
    name: "meta_creative_performance",
    description: "Bang xep hang hieu suat per-creative (level=ad): spend, impressions, CTR, thruplay, completion, hook/hold/6-second view. Mac dinh sort theo spend. Dat include_curve=true de tinh hook/6s chinh xac (lay retention curve cho top N ad video).",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary_ad_account." },
        level: { type: "string", enum: ["account", "campaign", "adset", "ad"], description: "Mac dinh ad (per-creative)." },
        date_preset: { type: "string", description: "vd last_7d, last_14d, last_30d, this_month. (Bo qua neu co time_range.)" },
        time_range: { type: "object", description: '{"since":"YYYY-MM-DD","until":"YYYY-MM-DD"}' },
        limit: { type: "number", description: "So ad moi trang (mac dinh 200; tu thu nho neu Meta bao qua nang). De thap (vd 50) lam CHAM hon vi phai keo nhieu trang." },
        include_curve: { type: "boolean", description: "true = lay retention curve tung giay cho top N ad video de tinh hook/6s chinh xac." },
        curve_top_n: { type: "number", description: "So ad video lay curve khi include_curve (mac dinh 8)." },
        include_creative: { type: "boolean", description: "true = gan kem noi dung creative (anh/thumbnail/title/body/cta) theo ad." },
        campaign_filter: { type: "string", description: "Chi giu creative co ten campaign CHUA chuoi nay. Khong phan biet hoa thuong. Loc server-side truoc khi lay curve." },
        compact: { type: "boolean", description: "Mac dinh true: bo raw.actions de output gon (tranh tran context). Dat false de tra day du." },
        include_ranking: { type: "boolean", description: "true = keo them xep hang cua Meta cho tung ad (chat luong / ty le tuong tac / ty le chuyen doi) so voi cac ad khac cung tranh 1 tep doi tuong. Ton them 1 request; chi co o level=ad va ad du 500 impressions." },
      },
    },
  },
  {
    name: "meta_ad_retention_curve",
    description: "Retention curve theo tung giay cho 1 ad video cu the + derived hook/6s/drop-off + day du metric creative cua ad do.",
    inputSchema: {
      type: "object",
      properties: {
        ad_id: { type: "string", description: "ID cua ad (bat buoc)." },
        date_preset: { type: "string", description: "vd last_30d (bo qua neu co time_range)." },
        time_range: { type: "object", description: '{"since":"...","until":"..."}' },
      },
      required: ["ad_id"],
    },
  },
  {
    name: "meta_get_insights",
    description: "Insights tho (escape hatch): tuy chon level/fields/breakdowns/time_increment. Tra nguyen JSON tu Meta (chua tinh derived).",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        level: { type: "string", enum: ["account", "campaign", "adset", "ad"] },
        fields: { type: "string", description: "CSV field insights. Bo trong = bo field mac dinh (spend,impressions,clicks,ctr,cpm,reach,actions,purchase_roas)." },
        breakdowns: { type: "string", description: "vd publisher_platform, age, gender, country, platform_position." },
        date_preset: { type: "string" },
        time_range: { type: "object", description: '{"since":"...","until":"..."}' },
        time_increment: { type: "string", description: "1 = theo ngay, 7 = theo tuan, monthly, all_days." },
        limit: { type: "number" },
      },
    },
  },
  {
    name: "meta_activity_log",
    description: "READ: Nhat ky thay doi cua ad account (bang trang lich su trong Ads Manager): ai doi bid/budget/target/bat-tat ad, luc nao, gia tri cu -> gia tri moi. Dung de tra loi 'CPI hom X vot len, co ai dung vao khong'.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        since: { type: "string", description: "YYYY-MM-DD (mac dinh 30 ngay truoc)." },
        until: { type: "string", description: "YYYY-MM-DD (mac dinh hom nay)." },
        limit: { type: "number", description: "So dong toi da (mac dinh 100)." },
        event_types: { type: "array", items: { type: "string" }, description: "Loc theo loai su kien, khop chuoi con. VD [\"budget\",\"bid\",\"targeting\",\"status\"]. Bo trong = tat ca." },
        object_id: { type: "string", description: "Chi lay thay doi cua 1 campaign/adset/ad cu the." },
        exclude_delivery_events: { type: "boolean", description: "Mac dinh true: bo cac dong 'Meta da bat dau/dung phan phoi' (nhieu va khong phai thao tac cua nguoi)." },
      },
    },
  },
  {
    name: "meta_ad_issues",
    description: "READ: Liet ke ad/adset/campaign dang bi loi chan phan phoi (bi tu choi, doi tuong khong ton tai, thieu quyen partnership...) kem thong bao loi nguyen van cua Meta.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        level: { type: "string", enum: ["ad", "adset", "campaign"], description: "Mac dinh ad." },
        limit: { type: "number", description: "So entity quet (mac dinh 300)." },
      },
    },
  },
  {
    name: "meta_ad_preview",
    description: "READ: Xem truoc ad hien thi thuc te o tung vi tri (Feed / Story / Reels / Right column...). Tra URL preview mo duoc bang trinh duyet.",
    inputSchema: {
      type: "object",
      properties: {
        ad_id: { type: "string", description: "ID ad (dung 1 trong ad_id / creative_id)." },
        creative_id: { type: "string", description: "ID creative." },
        ad_formats: {
          type: "array", items: { type: "string" },
          description: "Mac dinh [\"MOBILE_FEED_STANDARD\"]. VD khac: INSTAGRAM_STORY, INSTAGRAM_STANDARD, FACEBOOK_STORY_MOBILE, INSTAGRAM_REELS, DESKTOP_FEED_STANDARD, MOBILE_BANNER.",
        },
      },
    },
  },
  {
    name: "meta_list_studies",
    description: "READ: Liet ke A/B test (split test) va Conversion Lift study cua ad account — do incremental that bang nhom giu lai, khong phai attribution.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        limit: { type: "number", description: "Mac dinh 50." },
      },
    },
  },
  {
    name: "meta_study_get",
    description: "READ: Chi tiet + ket qua 1 A/B test hoac lift study (cell, ty le chia, muc tieu do luong).",
    inputSchema: { type: "object", properties: { study_id: { type: "string" } }, required: ["study_id"] },
  },
  {
    name: "meta_list_custom_audiences",
    description: "READ: Liet ke tep doi tuong (Custom Audience / Lookalike) cua ad account: ten, loai, quy mo uoc tinh, trang thai.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        limit: { type: "number", description: "Mac dinh 100." },
        include_rule: { type: "boolean", description: "true = kem dinh nghia rule (dai)." },
      },
    },
  },
  {
    name: "meta_create_custom_audience",
    description: "WRITE: Tao tep doi tuong moi (CUSTOM / WEBSITE / APP / ENGAGEMENT) hoac Lookalike tu tep goc. Khong tu bat quang cao — chi tao tep.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        name: { type: "string" },
        subtype: { type: "string", enum: ["CUSTOM", "WEBSITE", "APP", "ENGAGEMENT", "LOOKALIKE"] },
        description: { type: "string" },
        rule: { type: "object", description: "Rule cho WEBSITE/APP/ENGAGEMENT (theo dinh dang rule cua Meta)." },
        retention_days: { type: "number", description: "So ngay giu user trong tep (VD 30, 90, 180)." },
        origin_audience_id: { type: "string", description: "Bat buoc khi subtype=LOOKALIKE: tep goc de nhan ban." },
        lookalike_spec: { type: "object", description: "VD {\"type\":\"similarity\",\"country\":\"VN\",\"ratio\":0.01}." },
        customer_file_source: { type: "string", description: "Bat buoc khi subtype=CUSTOM (danh sach khach): USER_PROVIDED_ONLY | PARTNER_PROVIDED_ONLY | BOTH_USER_AND_PARTNER_PROVIDED." },
        confirm: confirmSchema(),
      },
      required: ["name", "subtype", "confirm"],
    },
  },
  {
    name: "meta_list_campaigns",
    description: "READ: Liet ke campaign cua ad account, kem objective/status/budget.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string", description: "act_XXXX; bo trong = primary." },
        limit: { type: "number" },
        effective_status_filter: { type: "array", items: { type: "string" }, description: "VD [\"ACTIVE\",\"PAUSED\"]." },
      },
    },
  },
  {
    name: "meta_list_adsets",
    description: "READ: Liet ke adset theo campaign_id hoac account.",
    inputSchema: {
      type: "object",
      properties: {
        campaign_id: { type: "string" },
        account: { type: "string", description: "act_XXXX; dung khi khong truyen campaign_id." },
        limit: { type: "number" },
      },
    },
  },
  {
    name: "meta_update_status",
    description: "WRITE: Doi status campaign/adset/ad. Chi tool nay moi duoc bat ACTIVE.",
    inputSchema: { type: "object", properties: { entity_id: { type: "string" }, status: { type: "string", enum: ["PAUSED", "ACTIVE", "ARCHIVED"] }, confirm: confirmSchema() }, required: ["entity_id", "status", "confirm"] },
  },
  {
    name: "meta_update_budget",
    description: "WRITE: Doi daily_budget hoac lifetime_budget cho campaign/adset. Input theo don vi tien chinh; tool tu nhan currency_offset Meta.",
    inputSchema: { type: "object", properties: { entity_id: { type: "string" }, daily_budget: { type: "number" }, lifetime_budget: { type: "number" }, confirm: confirmSchema() }, required: ["entity_id", "confirm"] },
  },
  {
    name: "meta_create_campaign",
    description: "WRITE: Tao campaign moi voi status bi ep PAUSED.",
    inputSchema: { type: "object", properties: { account: { type: "string" }, name: { type: "string" }, objective: { type: "string" }, special_ad_categories: { type: "array", items: { type: "string" }, default: [] }, confirm: confirmSchema() }, required: ["name", "objective", "confirm"] },
  },
  {
    name: "meta_create_adset",
    description: "WRITE: Tao adset moi voi status bi ep PAUSED.",
    inputSchema: {
      type: "object",
      properties: {
        campaign_id: { type: "string" },
        name: { type: "string" },
        optimization_goal: { type: "string" },
        billing_event: { type: "string" },
        bid_amount: { type: "number", description: "Minor unit Meta." },
        daily_budget: { type: "number", description: "Don vi tien chinh." },
        lifetime_budget: { type: "number", description: "Don vi tien chinh." },
        targeting: { type: "object" },
        promoted_object: { type: "object" },
        start_time: { type: "string" },
        end_time: { type: "string" },
        confirm: confirmSchema(),
      },
      required: ["campaign_id", "name", "optimization_goal", "billing_event", "targeting", "confirm"],
    },
  },
  {
    name: "meta_upload_image",
    description: "WRITE: Upload image vao act_X/adimages bang URL hoac file local. Tra image_hash.",
    inputSchema: { type: "object", properties: { account: { type: "string" }, image_url: { type: "string" }, image_path: { type: "string" }, confirm: confirmSchema() }, required: ["confirm"] },
  },
  {
    name: "meta_upload_video",
    description: "WRITE: Upload video vao act_X/advideos bang file_url hoac file local nho. Video lon can resumable upload rieng.",
    inputSchema: { type: "object", properties: { account: { type: "string" }, video_url: { type: "string" }, video_path: { type: "string" }, name: { type: "string" }, confirm: confirmSchema() }, required: ["confirm"] },
  },
  {
    name: "meta_partnership_content_discovery",
    description: "READ: Partnership Ads Advertisable Content API. Resolve advertisable Instagram/Facebook partnership content by business_id plus fb_page_id/ig_user_id and optional content_ids/permalinks/ad_codes. Requires business_management + branded-content brand scopes.",
    inputSchema: {
      type: "object",
      properties: {
        business_id: { type: "string", description: "Business ID node for /{business_id}/partnership-ads-advertisable-content." },
        fb_page_id: { type: "string" },
        ig_user_id: { type: "string" },
        content_ids: { type: "array", items: { type: "string" }, description: "Instagram media IDs or Facebook post IDs. Max 50." },
        permalinks: { type: "array", items: { type: "string" }, description: "Instagram/Facebook permalink URLs. Max 50." },
        ad_codes: { type: "array", items: { type: "string" }, writeOnly: true, description: "Partnership ad codes. Khong log/tra lai." },
        fields: { type: "string", description: "CSV fields. Mac dinh mot tap fields gon." },
        limit: { type: "number" },
        after: { type: "string" },
      },
      required: ["business_id"],
    },
  },
  {
    name: "meta_upload_partnership_video",
    description: "WRITE: Upload/redeem Instagram partnership video asset vao act_X/advideos tu source_instagram_media_id + partnership_ad_ad_code. Ep is_partnership_ad=true mac dinh.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string" },
        source_instagram_media_id: { type: "string" },
        partnership_ad_ad_code: { type: "string", writeOnly: true, description: "Partnership Ad Code; khong log/tra lai." },
        is_partnership_ad: { type: "boolean", description: "Mac dinh true." },
        name: { type: "string" },
        confirm: confirmSchema(),
      },
      required: ["source_instagram_media_id", "partnership_ad_ad_code", "confirm"],
    },
  },
  {
    name: "meta_delete_video",
    description: "WRITE: Delete video object/ad video da tao de cleanup.",
    inputSchema: { type: "object", properties: { video_id: { type: "string" }, confirm: confirmSchema() }, required: ["video_id", "confirm"] },
  },
  {
    name: "meta_create_creative",
    description: "WRITE: Tao ad creative thuong hoac Partnership Ads tu object_story_id/source Facebook post/source Instagram media. validate_only van can META_READONLY=false va confirm:true.",
    inputSchema: {
      type: "object",
      properties: {
        account: { type: "string" },
        name: { type: "string" },
        page_id: { type: "string" },
        object_id: { type: "string", description: "Top-level object_id/Page ID for source media/post flows." },
        image_hash: { type: "string" },
        image_url: { type: "string", description: "Public thumbnail URL; useful for validate-only video creatives without uploading an image asset." },
        video_id: { type: "string" },
        link: { type: "string" },
        message: { type: "string" },
        cta_type: { type: "string" },
        object_story_id: { type: "string", description: "Existing published post ID, format <post_owner_id>_<post_id>." },
        source_instagram_media_id: { type: "string", description: "Top-level AdCreative field: creator Instagram media ID." },
        source_facebook_post_id: { type: "string", description: "Top-level AdCreative field: numeric Facebook post ID (khong dung <page_id>_<post_id>)." },
        instagram_user_id: { type: "string", description: "Instagram identity. Top-level for source media/post flows; nested into object_story_spec for inline link/video." },
        branded_content: {
          type: "object",
          description: "Unified v23 declaration. creator_ad_permission_type is on branded_content, not inside each partner.",
          additionalProperties: false,
          properties: {
            creator_ad_permission_type: { type: "string", enum: [...CREATOR_AD_PERMISSION_TYPES] },
            acting_business_id: { type: "string" },
            ad_format: { type: "number" },
            ui_version: { type: "number" },
            promoted_page_id: { type: "string" },
            parent_source_facebook_post_id: { type: "string" },
            parent_source_instagram_media_id: { type: "string" },
            deliver_dynamic_partner_content: { type: "boolean" },
            automated_adgroup_creation: { type: "boolean" },
            testimonial: { type: "string" },
            testimonial_locale: { type: "string" },
            content_search_input: { type: "string", writeOnly: true, description: "UI-style input: Partnership Ad Code, post ID, or post URL; khong log hoac tra lai." },
            instagram_boost_post_access_token: { type: "string", writeOnly: true, description: "Instagram Partnership Ad Code/token; khong log hoac tra lai." },
            facebook_boost_post_access_token: { type: "string", writeOnly: true, description: "Facebook Partnership Ad Code/token; khong log hoac tra lai." },
            partners: {
              type: "array",
              minItems: 1,
              items: {
                type: "object",
                additionalProperties: false,
                properties: {
                  fb_page_id: { type: "string" },
                  ig_user_id: { type: "string" },
                },
                anyOf: [{ required: ["fb_page_id"] }, { required: ["ig_user_id"] }],
              },
            },
          },
          anyOf: [
            { required: ["partners", "creator_ad_permission_type"] },
            { required: ["content_search_input"] },
            { required: ["instagram_boost_post_access_token"] },
            { required: ["facebook_boost_post_access_token"] },
          ],
        },
        facebook_branded_content: {
          type: "object",
          additionalProperties: false,
          properties: { sponsor_page_id: { type: "string" } },
          required: ["sponsor_page_id"],
        },
        instagram_branded_content: {
          type: "object",
          additionalProperties: false,
          properties: { sponsor_id: { type: "string" } },
          required: ["sponsor_id"],
        },
        validate_only: { type: "boolean", description: "true = POST voi execution_options=[\"validate_only\"], khong tao object." },
        confirm: confirmSchema(),
      },
      required: ["name", "confirm"],
    },
  },
  {
    name: "meta_create_ad",
    description: "WRITE: Tao ad moi tu creative voi status bi ep PAUSED. validate_only chi validate va khong tao object.",
    inputSchema: { type: "object", properties: { adset_id: { type: "string" }, name: { type: "string" }, creative_id: { type: "string" }, creative: { type: "object" }, validate_only: { type: "boolean", description: "true = POST voi execution_options=[\"validate_only\"], khong tao object." }, confirm: confirmSchema() }, required: ["adset_id", "name", "confirm"] },
  },
];

const server = new Server({ name: "meta-ads-mcp", version: "1.0.0" }, { capabilities: { tools: {} } });
server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools }));
server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const { name, arguments: args = {} } = req.params as any;
  try {
    if (name === "meta_list_accounts") {
      if (args?.live) {
        const accounts = await client.listAccountsLive();
        return jsonText({ readonly: META_READONLY, source: "live", primary: CREDS.primary_ad_account ?? null, accounts });
      }
      return jsonText({
        readonly: META_READONLY, source: "config", primary: CREDS.primary_ad_account ?? null,
        accounts: (CREDS.ad_accounts ?? []).map((x) => ({ id: x.id, name: x.name, currency: x.currency, status: x.account_status })),
      });
    }

    if (name === "meta_creative_performance") {
      const account = acct(args);
      const tp = timeParams(args);
      const { rows, fields, notes } = await client.insights(account, DEFAULT_INSIGHT_FIELDS, {
        ...tp, level: args.level ?? "ad", limit: args.limit ?? 200,
      });
      const byId = new Map(rows.map((r: any) => [r.ad_id, r]));
      let computed = rows.map((r: any) => computeCreativeMetrics(r));
      if (args.campaign_filter) {
        const f = String(args.campaign_filter).toLowerCase();
        computed = computed.filter((c) => (c.campaign_name ?? "").toLowerCase().includes(f));
      }
      computed.sort((x, y) => spendNum(y) - spendNum(x));

      const curveNotes: string[] = [];
      if (args.include_curve) {
        const topN = args.curve_top_n ?? 8;
        const targets = computed.filter((c) => c.is_video && c.ad_id).slice(0, topN);
        for (const c of targets) {
          try {
            const curve = await client.playCurve(c.ad_id as string, tp);
            if (curve) {
              const idx = computed.findIndex((x) => x.ad_id === c.ad_id);
              if (idx >= 0) computed[idx] = computeCreativeMetrics(byId.get(c.ad_id), curve);
            } else curveNotes.push(`no_curve:${c.ad_id}`);
          } catch (e: any) { curveNotes.push(`curve_err:${c.ad_id}`); }
        }
        computed.sort((x, y) => spendNum(y) - spendNum(x));
      }

      // Ranking phai keo bang request RIENG (gop chung bo field video -> Meta 500).
      const rankingNotes: string[] = [];
      let rankingMap: Map<string, any> | null = null;
      if (args.include_ranking) {
        try {
          // limit lon co chu dich: request nay nhe, de 1-2 trang thay vi hang chuc trang nho (moi trang ~5s).
          const rk = await client.insights(account, ["ad_id", ...RANKING_FIELDS], {
            ...tp, level: "ad", limit: Math.max(Number(args.limit ?? 200), 200),
          });
          rankingMap = new Map(rk.rows.map((r: any) => [r.ad_id, r]));
          rankingNotes.push(...rk.notes.map((n) => `ranking:${n}`));
        } catch (e: any) {
          rankingNotes.push(`ranking_err:${String(e?.message ?? e).slice(0, 120)}`);
        }
      }

      let creativeMap: Map<string, any> | null = null;
      if (args.include_creative) {
        const ads = await client.listAds(account, { limit: 200 });
        creativeMap = new Map(ads.map((ad: any) => [ad.id, ad.creative ?? null]));
      }

      const compact = args.compact !== false;
      const out = computed.map((c) => {
        const base: any = compact
          ? {
              ad_id: c.ad_id, ad_name: c.ad_name, campaign_name: c.campaign_name, is_video: c.is_video,
              spend: c.raw.spend, impressions: c.raw.impressions, clicks: c.raw.clicks,
              installs: c.raw.installs, revenue: c.raw.revenue,
              metrics: c.metrics, flags: c.flags,
            }
          : c;
        if (rankingMap && c.ad_id) {
          const rk = rankingMap.get(c.ad_id);
          base.ranking = {
            quality: rk?.quality_ranking ?? null,
            engagement_rate: rk?.engagement_rate_ranking ?? null,
            conversion_rate: rk?.conversion_rate_ranking ?? null,
          };
        }
        if (creativeMap && c.ad_id) base.creative = creativeMap.get(c.ad_id) ?? null;
        return base;
      });

      return jsonText({
        account, readonly: META_READONLY, level: args.level ?? "ad", period: tp,
        compact, campaign_filter: args.campaign_filter ?? null,
        fields_used: fields, notes: [...notes, ...curveNotes, ...rankingNotes],
        count: out.length, creatives: out,
      });
    }

    if (name === "meta_ad_retention_curve") {
      if (!args.ad_id) throw new Error("Thieu ad_id.");
      const tp = timeParams(args);
      const j = await client.get(`${args.ad_id}/insights`, { fields: DEFAULT_INSIGHT_FIELDS.join(","), ...tp });
      const row = (j.data ?? [])[0] ?? { ad_id: args.ad_id };
      const curve = await client.playCurve(args.ad_id, tp);
      const m = computeCreativeMetrics(row, curve);
      const dropoff = curve ? curve.map((v, i) => ({ second: i, pct_remaining: v })) : null;
      return jsonText({ ad_id: args.ad_id, period: tp, retention_curve: curve, dropoff, metrics: m });
    }

    if (name === "meta_get_insights") {
      const account = acct(args);
      const tp = timeParams(args);
      const fieldsRaw = (args.fields && String(args.fields).trim()) ? String(args.fields) : "spend,impressions,clicks,ctr,cpm,reach,actions,purchase_roas";
      const fields = fieldsRaw.split(",").map((s: string) => s.trim()).filter(Boolean);
      const extra: Record<string, any> = { ...tp, level: args.level ?? "account", limit: args.limit ?? 100 };
      if (args.breakdowns) extra.breakdowns = args.breakdowns;
      if (args.time_increment) extra.time_increment = args.time_increment;
      const { rows, fields: used, notes } = await client.insights(account, fields, extra);
      return jsonText({ account, level: extra.level, fields_used: used, notes, count: rows.length, data: rows });
    }

    if (name === "meta_activity_log") {
      const account = acct(args);
      const until = args.since || args.until ? args.until : undefined;
      const since = args.since ?? new Date(Date.now() - 30 * 864e5).toISOString().slice(0, 10);
      const j = await client.get(`${account}/activities`, {
        fields: "event_type,event_time,translated_event_type,object_id,object_name,object_type,actor_id,actor_name,extra_data",
        since, until, limit: args.limit ?? 100,
      });
      const wanted: string[] = (args.event_types ?? []).map((s: any) => String(s).toLowerCase());
      const skipDelivery = args.exclude_delivery_events !== false;
      const rows = (j.data ?? [])
        .filter((r: any) => !(skipDelivery && /delivery/i.test(String(r.event_type ?? ""))))
        .filter((r: any) => !args.object_id || String(r.object_id) === String(args.object_id))
        .filter((r: any) => !wanted.length || wanted.some((w) => String(r.event_type ?? "").toLowerCase().includes(w)))
        .map((r: any) => {
          let extra: any = {};
          try { extra = r.extra_data ? JSON.parse(r.extra_data) : {}; } catch { extra = { _raw: r.extra_data }; }
          return {
            time: r.event_time, event_type: r.event_type, label: r.translated_event_type,
            actor: r.actor_name ?? null,
            object: { id: r.object_id ?? null, name: r.object_name ?? null, type: r.object_type ?? null },
            old_value: extra.old_value ?? null, new_value: extra.new_value ?? null,
            campaign_id: extra.campaign_id ?? null,
          };
        });
      return jsonText({
        account, period: { since, until: until ?? "now" },
        excluded_delivery_events: skipDelivery,
        count: rows.length, paging: compactPaging(j), changes: rows,
      });
    }

    if (name === "meta_ad_issues") {
      const account = acct(args);
      const level = ["ad", "adset", "campaign"].includes(String(args.level)) ? String(args.level) : "ad";
      const j = await client.get(`${account}/${level}s`, {
        fields: "name,effective_status,issues_info", limit: args.limit ?? 300,
      });
      const all = j.data ?? [];
      const rows = all
        .filter((r: any) => Array.isArray(r.issues_info) && r.issues_info.length)
        .map((r: any) => ({
          id: r.id, name: r.name, effective_status: r.effective_status,
          issues: r.issues_info.map((i: any) => ({
            level: i.level, type: i.error_type, code: i.error_code,
            summary: i.error_summary, message: i.error_message,
          })),
        }));
      return jsonText({ account, level, scanned: all.length, blocked_count: rows.length, blocked: rows });
    }

    if (name === "meta_ad_preview") {
      exactlyOne(args.ad_id, args.creative_id, "ad_id", "creative_id");
      const node = String(args.ad_id ?? args.creative_id);
      const formats: string[] = Array.isArray(args.ad_formats) && args.ad_formats.length
        ? args.ad_formats.map(String) : ["MOBILE_FEED_STANDARD"];
      const previews: any[] = [];
      for (const f of formats) {
        try {
          const j = await client.get(`${node}/previews`, { ad_format: f });
          const body = (j.data ?? [])[0]?.body ?? "";
          const src = body.match(/src="([^"]+)"/)?.[1]?.replaceAll("&amp;", "&") ?? null;
          previews.push({ ad_format: f, preview_url: src });
        } catch (e: any) {
          previews.push({ ad_format: f, preview_url: null, error: String(e?.message ?? e).slice(0, 200) });
        }
      }
      return jsonText({ node, note: "URL preview cua Meta het han sau vai gio.", previews });
    }

    if (name === "meta_list_studies") {
      const account = acct(args);
      const j = await client.get(`${account}/ad_studies`, {
        fields: "id,name,type,description,start_time,end_time,observation_end_time,updated_time",
        limit: args.limit ?? 50,
      });
      return jsonText({
        account, count: (j.data ?? []).length, studies: j.data ?? [],
        note: (j.data ?? []).length ? undefined : "Chua co A/B test hoac lift study nao tren account nay.",
      });
    }

    if (name === "meta_study_get") {
      if (!args.study_id) throw new Error("Thieu study_id.");
      const id = String(args.study_id);
      const base = await client.get(id, {
        fields: "id,name,type,description,start_time,end_time,observation_end_time,updated_time",
      });
      let cells: any = null, objectives: any = null;
      try { cells = (await client.get(`${id}/cells`, { fields: "id,name,treatment_percentage,adsets,campaigns" })).data ?? null; } catch { cells = "unavailable"; }
      try { objectives = (await client.get(`${id}/objectives`, { fields: "id,name,type,is_primary,results" })).data ?? null; } catch { objectives = "unavailable"; }
      return jsonText({ study: base, cells, objectives });
    }

    if (name === "meta_list_custom_audiences") {
      const account = acct(args);
      const fields = [
        "id", "name", "subtype", "description", "approximate_count_lower_bound",
        "approximate_count_upper_bound", "operation_status", "time_updated", "retention_days",
        ...(args.include_rule ? ["rule"] : []),
      ].join(",");
      const j = await client.get(`${account}/customaudiences`, { fields, limit: args.limit ?? 100 });
      return jsonText({ account, count: (j.data ?? []).length, paging: compactPaging(j), audiences: j.data ?? [] });
    }

    if (name === "meta_create_custom_audience") {
      assertWriteAllowed(args);
      const account = acct(args);
      const subtype = String(args.subtype ?? "");
      if (!args.name) throw new Error("Thieu name.");
      if (subtype === "LOOKALIKE" && !args.origin_audience_id) throw new Error("subtype=LOOKALIKE can origin_audience_id (tep goc).");
      if (subtype === "CUSTOM" && !args.customer_file_source) throw new Error("subtype=CUSTOM can customer_file_source.");
      const payload: Record<string, any> = {
        name: args.name, subtype, description: args.description,
        rule: args.rule, retention_days: args.retention_days,
        origin_audience_id: args.origin_audience_id, lookalike_spec: args.lookalike_spec,
        customer_file_source: args.customer_file_source,
      };
      const result = await client.post(`${account}/customaudiences`, payload);
      return jsonText({ account, subtype, name: args.name, result });
    }

    if (name === "meta_list_campaigns") {
      const account = acct(args);
      const campaigns = await client.listCampaigns(account, { limit: args.limit ?? 200, effective_status_filter: args.effective_status_filter });
      return jsonText({ account, readonly: META_READONLY, count: campaigns.length, campaigns });
    }

    if (name === "meta_list_adsets") {
      if (args.campaign_id && args.account) throw new Error("Chi truyen campaign_id hoac account, khong truyen ca hai.");
      const parent = args.campaign_id ? String(args.campaign_id) : acct(args);
      const adsets = await client.listAdsets(parent, { limit: args.limit ?? 200 });
      return jsonText({ parent, readonly: META_READONLY, count: adsets.length, adsets });
    }

    if (name === "meta_update_status") {
      assertWriteAllowed(args);
      if (!args.entity_id) throw new Error("Thieu entity_id.");
      const status = assertStatus(args.status);
      const result = await client.post(String(args.entity_id), { status });
      return jsonText({ entity_id: String(args.entity_id), status, result });
    }

    if (name === "meta_update_budget") {
      assertWriteAllowed(args);
      if (!args.entity_id) throw new Error("Thieu entity_id.");
      exactlyOne(args.daily_budget, args.lifetime_budget, "daily_budget", "lifetime_budget");
      const account = await client.getEntityAccount(String(args.entity_id));
      const which = args.daily_budget !== undefined && args.daily_budget !== null ? "daily_budget" : "lifetime_budget";
      const converted = await budgetMinor(account, args[which]);
      const result = await client.post(String(args.entity_id), { [which]: converted.minor });
      return jsonText({ entity_id: String(args.entity_id), account, [which]: converted.minor, input_main_unit: Number(args[which]), currency: converted.currency, currency_offset: converted.currency_offset, result });
    }

    if (name === "meta_create_campaign") {
      assertWriteAllowed(args);
      const account = acct(args);
      if (!args.name || !args.objective) throw new Error("Thieu name hoac objective.");
      const result = await client.post(`${account}/campaigns`, {
        name: args.name,
        objective: args.objective,
        special_ad_categories: args.special_ad_categories ?? [],
        status: "PAUSED",
      });
      return jsonText({ account, campaign_id: result.id, status: "PAUSED", result });
    }

    if (name === "meta_create_adset") {
      assertWriteAllowed(args);
      if (!args.campaign_id || !args.name || !args.optimization_goal || !args.billing_event || !args.targeting) throw new Error("Thieu campaign_id/name/optimization_goal/billing_event/targeting.");
      exactlyOne(args.daily_budget, args.lifetime_budget, "daily_budget", "lifetime_budget");
      const account = await client.getEntityAccount(String(args.campaign_id));
      const which = args.daily_budget !== undefined && args.daily_budget !== null ? "daily_budget" : "lifetime_budget";
      const converted = await budgetMinor(account, args[which]);
      const params: Record<string, any> = {
        campaign_id: args.campaign_id,
        name: args.name,
        optimization_goal: args.optimization_goal,
        billing_event: args.billing_event,
        targeting: args.targeting,
        status: "PAUSED",
        [which]: converted.minor,
      };
      if (args.bid_amount !== undefined) params.bid_amount = args.bid_amount;
      if (args.promoted_object) params.promoted_object = args.promoted_object;
      if (args.start_time) params.start_time = args.start_time;
      if (args.end_time) params.end_time = args.end_time;
      const result = await client.post(`${account}/adsets`, params);
      return jsonText({ account, adset_id: result.id, status: "PAUSED", [which]: converted.minor, input_main_unit: Number(args[which]), currency: converted.currency, currency_offset: converted.currency_offset, result });
    }

    if (name === "meta_upload_image") {
      assertWriteAllowed(args);
      exactlyOne(args.image_url, args.image_path, "image_url", "image_path");
      const account = acct(args);
      const result = await client.uploadImage(account, { imageUrl: args.image_url, imagePath: args.image_path });
      return jsonText({ account, image_hash: result.image_hash, result: result.raw });
    }

    if (name === "meta_upload_video") {
      assertWriteAllowed(args);
      exactlyOne(args.video_url, args.video_path, "video_url", "video_path");
      const account = acct(args);
      const result = await client.uploadVideo(account, { videoUrl: args.video_url, videoPath: args.video_path, name: args.name });
      return jsonText({ account, video_id: result.video_id, result: result.raw });
    }

    if (name === "meta_partnership_content_discovery") {
      if (!args.business_id) throw new Error("Thieu business_id.");
      if (!args.fb_page_id && !args.ig_user_id) throw new Error("Can fb_page_id hoac ig_user_id.");
      const params: Record<string, any> = {
        fb_page_id: args.fb_page_id,
        ig_user_id: args.ig_user_id,
        fields: args.fields ?? "content_id,platform,media_type,post_type,permalink_url,created_time",
        limit: args.limit ?? 25,
        after: args.after,
      };
      if (args.content_ids) params.content_ids = args.content_ids;
      if (args.permalinks) params.permalinks = args.permalinks;
      if (args.ad_codes) params.ad_codes = args.ad_codes;
      const result = await client.get(`${args.business_id}/partnership-ads-advertisable-content`, params);
      return jsonText({
        business_id: String(args.business_id),
        fb_page_id: args.fb_page_id ?? null,
        ig_user_id: args.ig_user_id ?? null,
        used_filters: {
          content_ids: Array.isArray(args.content_ids) ? args.content_ids.length : 0,
          permalinks: Array.isArray(args.permalinks) ? args.permalinks.length : 0,
          ad_codes: Array.isArray(args.ad_codes) ? args.ad_codes.length : 0,
        },
        count: result.data?.length ?? 0,
        data: result.data ?? [],
        paging: compactPaging(result),
      });
    }

    if (name === "meta_upload_partnership_video") {
      assertWriteAllowed(args);
      if (!args.source_instagram_media_id || !args.partnership_ad_ad_code) throw new Error("Thieu source_instagram_media_id hoac partnership_ad_ad_code.");
      const account = acct(args);
      const params: Record<string, any> = {
        source_instagram_media_id: args.source_instagram_media_id,
        partnership_ad_ad_code: args.partnership_ad_ad_code,
        is_partnership_ad: args.is_partnership_ad ?? true,
      };
      if (args.name) params.name = args.name;
      const result = await client.post(`${account}/advideos`, params);
      return jsonText({ account, video_id: result.id ?? null, result });
    }

    if (name === "meta_delete_video") {
      assertWriteAllowed(args);
      if (!args.video_id) throw new Error("Thieu video_id.");
      const result = await client.del(String(args.video_id));
      return jsonText({ video_id: String(args.video_id), result });
    }

    if (name === "meta_create_creative") {
      assertWriteAllowed(args);
      const account = acct(args);
      if (!args.name) throw new Error("Thieu name.");
      const hasBoostPostToken = Boolean(
        args.branded_content?.content_search_input ||
        args.branded_content?.instagram_boost_post_access_token ||
        args.branded_content?.facebook_boost_post_access_token
      );
      const origins = [args.object_story_id, args.source_instagram_media_id, args.source_facebook_post_id].filter((x) => x !== undefined && x !== null && x !== "");
      if (origins.length > 1) throw new Error("Chi dung mot creative origin: object_story_id, source_instagram_media_id hoac source_facebook_post_id.");
      let params: Record<string, any>;
      if (args.object_story_id) {
        params = { name: args.name, object_story_id: args.object_story_id };
      } else if (args.source_instagram_media_id) {
        params = { name: args.name, source_instagram_media_id: args.source_instagram_media_id };
      } else if (args.source_facebook_post_id) {
        params = { name: args.name, source_facebook_post_id: args.source_facebook_post_id };
      } else if (hasBoostPostToken) {
        // Allow a code-only validation request to reach Graph and return its missing-content diagnostics.
        const linkData: Record<string, any> = {};
        if (args.link) linkData.link = args.link;
        if (args.message) linkData.message = args.message;
        if (args.cta_type && args.link) linkData.call_to_action = { type: args.cta_type, value: { link: args.link } };
        const videoData: Record<string, any> = {};
        if (args.video_id) videoData.video_id = args.video_id;
        if (args.image_hash) videoData.image_hash = args.image_hash;
        if (args.image_url) videoData.image_url = args.image_url;
        if (args.message) videoData.message = args.message;
        if (args.cta_type && args.link) videoData.call_to_action = { type: args.cta_type, value: { link: args.link } };
        params = {
          name: args.name,
          ...(args.page_id ? {
            object_story_spec: {
              page_id: args.page_id,
              ...(args.video_id
                ? { video_data: videoData }
                : Object.keys(linkData).length ? { link_data: linkData } : {}),
            },
          } : {}),
        };
      } else {
        if (!args.page_id || !args.link || !args.message || !args.cta_type) throw new Error("Creative link/video can page_id, link, message, cta_type.");
        if (args.video_id) {
          if (!args.image_hash) throw new Error("Video creative can image_hash lam thumbnail.");
          params = {
            name: args.name,
            object_story_spec: {
              page_id: args.page_id,
              video_data: {
                video_id: args.video_id,
                image_hash: args.image_hash,
                message: args.message,
                call_to_action: { type: args.cta_type, value: { link: args.link } },
              },
            },
          };
        } else {
          if (!args.image_hash) throw new Error("Image creative can image_hash.");
          params = {
            name: args.name,
            object_story_spec: {
              page_id: args.page_id,
              link_data: {
                image_hash: args.image_hash,
                link: args.link,
                message: args.message,
                call_to_action: { type: args.cta_type, value: { link: args.link } },
              },
            },
          };
        }
      }
      if (args.object_id) params.object_id = args.object_id;
      if (args.instagram_user_id) {
        if (params.object_story_spec) params.object_story_spec.instagram_user_id = args.instagram_user_id;
        else params.instagram_user_id = args.instagram_user_id;
      }
      if (args.branded_content) {
        validateBrandedContent(args.branded_content);
        params.branded_content = args.branded_content;
      }
      if (args.facebook_branded_content) {
        validateSponsorObject(args.facebook_branded_content, "facebook_branded_content", "sponsor_page_id");
        params.facebook_branded_content = args.facebook_branded_content;
      }
      if (args.instagram_branded_content) {
        validateSponsorObject(args.instagram_branded_content, "instagram_branded_content", "sponsor_id");
        params.instagram_branded_content = args.instagram_branded_content;
      }
      const validateOnly = args.validate_only === true;
      const result = await client.post(`${account}/adcreatives`, params, { validateOnly });
      return jsonText({ account, creative_id: result.id ?? null, validate_only: validateOnly, result });
    }

    if (name === "meta_create_ad") {
      assertWriteAllowed(args);
      if (!args.adset_id || !args.name) throw new Error("Thieu adset_id hoac name.");
      const creative = args.creative ?? (args.creative_id ? { creative_id: args.creative_id } : null);
      if (!creative) throw new Error("Can creative_id hoac creative object.");
      const account = await client.getEntityAccount(String(args.adset_id));
      const validateOnly = args.validate_only === true;
      const result = await client.post(`${account}/ads`, {
        adset_id: args.adset_id,
        name: args.name,
        creative,
        status: "PAUSED",
      }, { validateOnly });
      return jsonText({ account, ad_id: result.id ?? null, status: "PAUSED", validate_only: validateOnly, creative, result });
    }

    return { content: [{ type: "text", text: `Unknown tool: ${name}` }], isError: true };
  } catch (err: any) {
    return { content: [{ type: "text", text: `Loi: ${err.message}` }], isError: true };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
