// test-live.ts — Smoke test LIVE: keo data that tu account primary, in bang xep hang creative.
// Chay tu repo root: node tools/meta-ads-mcp/test-live.mjs  (sau khi npm run bundle:test)
// Khong commit test-live.mjs (artifact). Day la dev smoke test.
import { loadCreds, MetaClient, DEFAULT_INSIGHT_FIELDS } from "./meta-client.js";
import { computeCreativeMetrics } from "./metrics.js";

function pct(x: number | null): string { return x === null ? "  -  " : (x * 100).toFixed(1) + "%"; }
function vnd(x: number | null): string { return x === null ? "-" : Math.round(x).toLocaleString("vi-VN"); }

const C = loadCreds();
const client = new MetaClient(C.access_token);
const account = C.primary_ad_account!;
console.log("account:", account, "| graph:", process.env.META_GRAPH_VERSION ?? "v23.0");

const { rows, fields, notes } = await client.insights(account, DEFAULT_INSIGHT_FIELDS, {
  level: "ad", date_preset: "last_14d", limit: 25,
});
console.log("insight rows:", rows.length, "| fields used:", fields.length, "| notes:", notes.join(",") || "none");

const byId = new Map(rows.map((r: any) => [r.ad_id, r]));
let comp = rows.map((r: any) => computeCreativeMetrics(r));
comp.sort((a, b) => Number(b.raw.spend ?? 0) - Number(a.raw.spend ?? 0));

const top = comp.filter((c) => c.is_video).slice(0, 5);
console.log("\n=== TOP video creative (lay retention curve cho hook/6s) ===");
console.log("ad_name".padEnd(26), "spend".padStart(12), "impr".padStart(10), "hook".padStart(7), "hold".padStart(7), "6s".padStart(7), "thru".padStart(7), "compl".padStart(7), "ctr".padStart(7));
for (const c of top) {
  const curve = await client.playCurve(c.ad_id as string, { date_preset: "last_14d" });
  const m = computeCreativeMetrics(byId.get(c.ad_id), curve);
  const M = m.metrics;
  console.log(
    String(c.ad_name ?? "").slice(0, 26).padEnd(26),
    vnd(m.raw.spend).padStart(12),
    vnd(m.raw.impressions).padStart(10),
    pct(M.hook_rate).padStart(7),
    pct(M.hold_rate).padStart(7),
    pct(M.six_second_view_rate).padStart(7),
    pct(M.thruplay_rate).padStart(7),
    pct(M.completion_rate).padStart(7),
    pct(M.ctr_all).padStart(7),
  );
}

if (top[0]) {
  const curve = await client.playCurve(top[0].ad_id as string, { date_preset: "last_14d" });
  console.log("\n=== Retention curve (ad #1) ===");
  console.log("hook_method:", computeCreativeMetrics(byId.get(top[0].ad_id), curve).metrics.hook_method);
  console.log("curve (% theo giay):", curve);
}
// Verify fix: time_range (object) phai serialize JSON dung (khong "[object Object]")
const tr = await client.insights(account, ["ad_id", "spend", "impressions"], {
  level: "ad", time_range: { since: "2026-06-09", until: "2026-06-22" }, limit: 5,
});
console.log("\ntime_range smoke -> rows:", tr.rows.length, "| notes:", tr.notes.join(",") || "none", "(>0 rows = serialize OK)");

console.log("\nSMOKE TEST OK.");
