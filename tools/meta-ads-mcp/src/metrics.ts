// metrics.ts — Tinh derived creative metrics tu insight row cua Meta (PURE, khong network).
// Day la "IP" cua creative-lab: hook/hold/6-second/retention. Dung chung MCP + web.
//
// Cong thuc + dinh nghia (chot tu recon + verify API that 23/06/2026):
//  - hook_rate  = retention tai giay 3 (tu play_curve) * plays / impressions.
//                 Fallback khi khong co curve: video_continuous_2_sec / impressions.
//  - hold_rate  = thruplay / (so nguoi vuot qua giay 3). Fallback: thruplay / plays.
//  - 6_second_view = retention tai giay 6 (tu play_curve) * plays. Meta KHONG co field 6s native.
//  - thruplay_rate = thruplay / impressions ; completion_rate = p100 / impressions.

export type Num = number | null;

function num(v: any): Num {
  if (v === undefined || v === null || v === "") return null;
  const x = Number(v);
  return Number.isFinite(x) ? x : null;
}

// Field video_* tra ve [{action_type:"video_view", value:"123"}] -> lay so.
export function actionVal(field: any, type = "video_view"): Num {
  if (field === undefined || field === null) return null;
  if (!Array.isArray(field)) return num(field);
  const hit = field.find((a: any) => a.action_type === type) ?? field[0];
  return hit ? num(hit.value) : null;
}

// actions / action_values -> map {action_type: number}
export function actionMap(field: any): Record<string, number> {
  const m: Record<string, number> = {};
  if (Array.isArray(field)) {
    for (const a of field) {
      const v = Number(a.value);
      if (Number.isFinite(v)) m[a.action_type] = v;
    }
  }
  return m;
}

export function parsePlayCurve(row: any): number[] | null {
  const pc = row?.video_play_curve_actions;
  if (!Array.isArray(pc) || !pc.length) return null;
  const entry = pc.find((a: any) => a.action_type === "video_view") ?? pc[0];
  return Array.isArray(entry?.value) ? entry.value.map((x: any) => Number(x)) : null;
}

const INSTALL_TYPES = ["mobile_app_install", "omni_app_install", "app_install", "onsite_conversion.app_install"];
const PURCHASE_TYPES = ["omni_purchase", "purchase", "app_custom_event.fb_mobile_purchase", "subscribe", "start_trial"];

function pick(map: Record<string, number>, types: string[]): Num {
  for (const t of types) if (t in map) return map[t];
  return null;
}

function rate(a: Num, b: Num): Num {
  if (a === null || b === null || b === 0) return null;
  return a / b;
}

export interface CreativeMetrics {
  ad_id?: string;
  ad_name?: string;
  campaign_name?: string;
  is_video: boolean;
  raw: {
    spend: Num; impressions: Num; reach: Num; clicks: Num; link_clicks: Num;
    plays: Num; thruplay: Num; p25: Num; p50: Num; p75: Num; p95: Num; p100: Num;
    two_sec: Num; avg_watch_time: Num; installs: Num; revenue: Num;
    actions: Record<string, number>;
  };
  metrics: {
    ctr_all: Num; link_ctr: Num; cpm: Num; cpc: Num;
    hook_rate: Num; hook_method: string | null;
    hold_rate: Num; thruplay_rate: Num; completion_rate: Num;
    six_second_view_rate: Num; six_second_views: Num;
    quartile_retention: { p25: Num; p50: Num; p75: Num; p100: Num };
    avg_watch_time_sec: Num; cpi: Num; roas: Num; cvr_link: Num;
  };
  // Xep hang cua Meta cho ad NAY so voi cac ad khac cung tranh 1 tep doi tuong
  // (BELOW_AVERAGE_10 | BELOW_AVERAGE_20 | BELOW_AVERAGE_35 | AVERAGE | ABOVE_AVERAGE | UNKNOWN).
  // Chi co o level=ad va khi ad du 500 impressions.
  ranking: {
    quality: string | null;
    engagement_rate: string | null;
    conversion_rate: string | null;
  };
  retention_curve?: number[] | null;
  flags: string[];
}

export function computeCreativeMetrics(row: any, curve?: number[] | null): CreativeMetrics {
  row = row ?? {};
  const spend = num(row.spend), impressions = num(row.impressions), reach = num(row.reach);
  const clicks = num(row.clicks), link_clicks = num(row.inline_link_clicks);
  const plays = actionVal(row.video_play_actions);
  const thruplay = actionVal(row.video_thruplay_watched_actions);
  const p25 = actionVal(row.video_p25_watched_actions);
  const p50 = actionVal(row.video_p50_watched_actions);
  const p75 = actionVal(row.video_p75_watched_actions);
  const p95 = actionVal(row.video_p95_watched_actions);
  const p100 = actionVal(row.video_p100_watched_actions);
  const two_sec = actionVal(row.video_continuous_2_sec_watched_actions);
  const avg_watch = actionVal(row.video_avg_time_watched_actions);
  const amap = actionMap(row.actions);
  const vmap = actionMap(row.action_values);
  const installs = pick(amap, INSTALL_TYPES);
  const revenue = pick(vmap, PURCHASE_TYPES);

  const is_video = plays !== null || thruplay !== null || p25 !== null || (curve != null && curve.length > 0);
  const flags: string[] = [];
  if (impressions === null || impressions === 0) flags.push("no_impressions");

  // base = so PLAYS (play_curve la % cua plays). KHONG fallback sang impressions
  // (se sai cong thuc: hook_rate thanh thuan % retention, six_views bi thoi phong).
  const base = plays;
  let hook_rate: Num = null, hook_method: string | null = null;
  let six_rate: Num = null, six_views: Num = null;

  if (curve && curve.length) {
    if (base === null) flags.push("no_plays_base"); // co curve nhung thieu video_play_actions -> khong tinh tren impressions
    if (curve.length > 3 && base !== null && impressions) {
      hook_rate = ((curve[3] / 100) * base) / impressions;
      hook_method = "play_curve@3s";
    }
    if (curve.length > 6 && base !== null && impressions) {
      six_views = (curve[6] / 100) * base;
      six_rate = six_views / impressions;
    } else if (is_video && curve.length <= 6) {
      flags.push("video_shorter_than_6s");
    }
  } else if (two_sec !== null) {
    hook_rate = rate(two_sec, impressions);
    hook_method = "2sec_continuous";
    if (is_video) flags.push("hook_is_2sec_proxy_no_curve");
  } else if (is_video) {
    flags.push("hook_needs_play_curve");
  }

  let hold_rate: Num = null;
  if (thruplay !== null) {
    if (curve && curve.length > 3 && base !== null) {
      const hooked = (curve[3] / 100) * base;
      hold_rate = hooked ? thruplay / hooked : null;
    } else if (plays) {
      hold_rate = thruplay / plays;
    }
  }

  let roas: Num = null;
  if (row.purchase_roas) roas = actionVal(row.purchase_roas);
  if (roas === null) roas = rate(revenue, spend);

  return {
    ad_id: row.ad_id, ad_name: row.ad_name, campaign_name: row.campaign_name,
    is_video,
    raw: {
      spend, impressions, reach, clicks, link_clicks, plays, thruplay,
      p25, p50, p75, p95, p100, two_sec, avg_watch_time: avg_watch, installs, revenue, actions: amap,
    },
    metrics: {
      ctr_all: rate(clicks, impressions),
      link_ctr: rate(link_clicks, impressions),
      cpm: num(row.cpm), cpc: num(row.cpc),
      hook_rate, hook_method, hold_rate,
      thruplay_rate: rate(thruplay, impressions),
      completion_rate: rate(p100, impressions),
      six_second_view_rate: six_rate,
      six_second_views: six_views !== null ? Math.round(six_views) : null,
      quartile_retention: {
        p25: rate(p25, base), p50: rate(p50, base), p75: rate(p75, base), p100: rate(p100, base),
      },
      avg_watch_time_sec: avg_watch,
      cpi: rate(spend, installs),
      roas,
      cvr_link: rate(installs, link_clicks),
    },
    ranking: {
      quality: row.quality_ranking ?? null,
      engagement_rate: row.engagement_rate_ranking ?? null,
      conversion_rate: row.conversion_rate_ranking ?? null,
    },
    retention_curve: curve ?? null,
    flags,
  };
}
