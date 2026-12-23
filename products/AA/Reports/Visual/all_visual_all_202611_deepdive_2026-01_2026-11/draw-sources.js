/* draw-sources.js — tab Nguồn & giới hạn dữ liệu. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m;

  dash.draw('src_al', (el) => {
    const s = A.rows('alSum'), fx = A.rows('ovFx');
    if (!s || !fx) return A.wait(el);
    const r = s[0];
    A.put(el, A.h('b', { text: 'AppLovin. ' }), 'Dữ liệu từ ', M(A.d(r.first_day), { s: 'alSum', f: 'first_day', r: 0 }), ' tới ', M(A.d(r.last_day), { s: 'alSum', f: 'last_day', r: 0 }), '. USD quy đổi sang ₫ bằng tỉ giá trung bình ',
      M(F.n2(fx[0].fx), { s: 'ovFx', f: 'fx', r: 0 }), ' ₫/USD, chỉ để cộng chi giữa các network; ngày theo UTC.');
  });

  dash.draw('t_dq', (el) => {
    const s = A.rows('srcStats');
    if (!s) return A.wait(el);
    const r = s[0];
    A.put(el, M(F.n0(r.flags), { s: 'srcStats', f: 'flags', r: 0 }), ' cảnh báo dữ liệu, trong đó ', M(F.n0(r.high), { s: 'srcStats', f: 'high', r: 0 }), ' mức cao; mỗi dòng nêu ảnh hưởng và cách báo cáo xử lý.');
  });
  dash.draw('tb_dq', (tb) => {
    const rows = A.rows('data_quality_flags');
    if (!rows) return;
    const sev = { cao: 'bad', 'trung bình': 'warn', thấp: 'neu' };
    A.fill(tb, rows, A.cols('tb_dq', { severity: (r) => A.tag(r.severity, sev[r.severity] || 'neu') }), { key: (r) => A.keyOf(r.id) });
  });

  dash.draw('t_tie', (el) => {
    const s = A.rows('srcStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'srcStats', f, r: 0 });
    A.put(el, m('ties', F.n0(r.ties)), ' phép đối chiếu: ', m('ok', F.n0(r.ok)), ' đạt, ', m('gap', F.n0(r.gap)), ' lệch có giải thích, ', m('notadd', F.n0(r.notadd)), ' không cộng được giữa hai nguồn.');
  });
  dash.draw('tb_tie', (tb) => {
    const rows = A.rows('reconcile_tieouts');
    if (!rows) return;
    const v = (t) => (/^đạt/.test(t) ? 'pos' : /^LỆCH/.test(t) ? 'warn' : /^KHÔNG CỘNG/.test(t) ? 'bad' : 'neu');
    A.fill(tb, rows, A.cols('tb_tie', { verdict: (r) => A.tag(A.clean(r.verdict), v(r.verdict || '')) }), { key: (r) => A.keyOf(r.network, r.check) });
  });
  dash.draw('tb_tie_meta', (tb) => { const r = A.rows('meta_tieouts'); if (r) A.fill(tb, r, A.cols('tb_tie_meta'), { key: (x) => A.keyOf(x.check) }); });
  dash.draw('tb_tie_tt', (tb) => { const r = A.rows('ttRecon'); if (r) A.fill(tb, r, A.cols('tb_tie_tt'), { key: (x) => A.keyOf(x.campaign) }); });
  dash.draw('tb_tie_gg', (tb) => { const r = A.rows('google_reconcile_campaign'); if (r) A.fill(tb, r, A.cols('tb_tie_gg'), { key: (x) => A.keyOf(x.campaign) }); });
  dash.draw('tb_tie_al', (tb) => { const r = A.rows('applovin_reconcile_campaign'); if (r) A.fill(tb, r, A.cols('tb_tie_al'), { key: (x) => A.keyOf(x.campaign) }); });

  dash.draw('tb_sing', (tb) => {
    const rows = A.rows('singular_quality_proxy');
    if (!rows) return;
    const order = { Organic: 0, AppLovin: 1, Facebook: 2, 'TikTok Ads': 3 };
    const sorted = rows.slice().sort((a, b) => ((order[a.source] ?? 9) - (order[b.source] ?? 9)) || (A.num(b.installs) || 0) - (A.num(a.installs) || 0));
    A.fill(tb, sorted, A.cols('tb_sing'), { key: (r) => A.keyOf(r.source, r.os, r.unified_campaign_name) });
  });
  dash.draw('tb_manifest', (tb) => { const r = A.rows('inputs_manifest'); if (r) A.fill(tb, r, A.cols('tb_manifest'), { key: (x) => A.keyOf(x.path) }); });
  dash.draw('tb_sel', (tb) => { const r = A.rows('content_selection'); if (r) A.fill(tb, r, A.cols('tb_sel'), { key: (x) => A.keyOf(x.network, x.key) }); });
})();
