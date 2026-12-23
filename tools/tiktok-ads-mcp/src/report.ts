// report.ts — helper PURE (khong network) cho /report/integrated/get/.
// Tach rieng de test request-builder ma khong goi mang.
import { DEFAULT_REPORT_METRICS } from "./tiktok-client.js";

export const DATA_LEVELS = [
  "AUCTION_ADVERTISER",
  "AUCTION_CAMPAIGN",
  "AUCTION_ADGROUP",
  "AUCTION_AD",
] as const;
export type DataLevel = (typeof DATA_LEVELS)[number];

// Dimension ID chinh tuong ung tung data_level.
export function primaryDimension(dataLevel: string): string {
  switch (dataLevel) {
    case "AUCTION_CAMPAIGN": return "campaign_id";
    case "AUCTION_ADGROUP": return "adgroup_id";
    case "AUCTION_AD": return "ad_id";
    case "AUCTION_ADVERTISER":
    default: return "advertiser_id";
  }
}

export interface ReportArgs {
  advertiser_id: string;
  report_type?: string;     // default BASIC
  data_level?: string;      // default AUCTION_CAMPAIGN
  dimensions?: string[];    // override; neu bo trong -> auto tu data_level (+ stat_time_day neu by_day)
  metrics?: string[];       // override; bo trong -> DEFAULT_REPORT_METRICS
  by_day?: boolean;         // true -> them stat_time_day
  start_date?: string;      // 'YYYY-MM-DD'
  end_date?: string;        // 'YYYY-MM-DD'
  query_lifetime?: boolean; // bo qua start/end, lay lifetime
  page?: number;
  page_size?: number;
  filtering?: any[];
  enable_total_metrics?: boolean;
  order_field?: string;
  order_type?: string;      // ASC | DESC
}

// Build params object cho GET /report/integrated/get/. PURE — chi tao object, khong goi mang.
export function buildReportParams(args: ReportArgs): Record<string, any> {
  if (!args.advertiser_id) throw new Error("Thieu advertiser_id.");
  const dataLevel = args.data_level ?? "AUCTION_CAMPAIGN";
  const reportType = args.report_type ?? "BASIC";

  let dimensions = args.dimensions;
  if (!dimensions || dimensions.length === 0) {
    dimensions = [primaryDimension(dataLevel)];
    if (args.by_day) dimensions.push("stat_time_day");
  }
  const metrics = args.metrics && args.metrics.length ? args.metrics : DEFAULT_REPORT_METRICS;

  const params: Record<string, any> = {
    advertiser_id: args.advertiser_id,
    report_type: reportType,
    data_level: dataLevel,
    dimensions,
    metrics,
    page: args.page ?? 1,
    page_size: args.page_size ?? 100,
  };
  if (args.query_lifetime) {
    params.query_lifetime = true;
  } else {
    if (!args.start_date || !args.end_date) {
      throw new Error("Can start_date + end_date ('YYYY-MM-DD'), hoac query_lifetime=true.");
    }
    params.start_date = args.start_date;
    params.end_date = args.end_date;
  }
  if (args.filtering) params.filtering = args.filtering;
  if (args.enable_total_metrics) params.enable_total_metrics = true;
  if (args.order_field) params.order_field = args.order_field;
  if (args.order_type) params.order_type = args.order_type;
  return params;
}
