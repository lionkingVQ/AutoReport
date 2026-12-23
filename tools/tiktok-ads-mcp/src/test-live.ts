// test-live.ts — harness goi THAT TikTok API (chay khi da co token).
// KHONG chay trong CI/build (can token). Chay tay: node test-live.mjs (sau bundle:test).
// Bundle: npm run bundle:test
import { loadCreds, TikTokClient } from "./tiktok-client.js";
import { buildReportParams } from "./report.js";

function ymd(d: Date): string { return d.toISOString().slice(0, 10); }

async function main() {
  const creds = loadCreds();
  if (!creds.access_token) {
    console.log("SKIP live-test: chua co token (config/tiktok-credentials.json). Build/khung van OK.");
    return;
  }
  const client = new TikTokClient(creds.access_token);

  // 1) Liet ke advertiser (neu co app_id/secret).
  if (creds.app_id && creds.app_secret) {
    const advs = await client.listAdvertisers(creds.app_id, creds.app_secret);
    console.log("advertisers:", JSON.stringify(advs, null, 2));
  }

  const advertiserId = creds.primary_advertiser_id ?? creds.advertiser_ids?.[0]?.advertiser_id;
  if (!advertiserId) { console.log("Khong co advertiser_id de test report."); return; }

  // 2) Advertiser info.
  const info = await client.get("/advertiser/info/", { advertiser_ids: [advertiserId] });
  console.log("advertiser_info:", JSON.stringify(info, null, 2));

  // 3) Report 7 ngay gan nhat, cap campaign.
  const end = new Date();
  const start = new Date(end.getTime() - 6 * 86400000);
  const params = buildReportParams({
    advertiser_id: advertiserId,
    data_level: "AUCTION_CAMPAIGN",
    by_day: false,
    start_date: ymd(start),
    end_date: ymd(end),
  });
  const report = await client.get("/report/integrated/get/", params);
  console.log("report:", JSON.stringify(report, null, 2));
}

main().catch((e) => { console.error("LIVE-TEST FAIL:", e.message); process.exit(1); });
