/* draw-google.js — tab Google UAC. Số đo của Google là first_open của Firebase (không phải install ở store); chỉ so trong Google, trong cùng campaign. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const UP = /^(Chắc|Gợi ý): cao hơn/, DN = /^(Chắc|Gợi ý): thấp hơn/;
  const cls = (label) => (UP.test(label || '') ? 'pos' : DN.test(label || '') ? 'neg' : 'mid');

  dash.draw('gg_banner', (el) => {
    const s = A.rows('ggStat');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'ggStat', f, r: 0 });
    if (r.active > 0) {
      A.put(el, A.h('b', { class: 'bn-h', text: 'Google UAC có campaign đang chạy. ' }), m('active', F.n0(r.active)), ' campaign đang chạy trên ', m('total', F.n0(r.total)), '.');
      return;
    }
    A.put(el, A.h('b', { class: 'bn-h', text: 'Google UAC không có campaign đang chạy. ' }), m('paused', F.n0(r.paused)), '/', m('total', F.n0(r.total)), ' campaign đang PAUSED, chi gần nhất ngày ', m('last_spend', A.d(r.last_spend)),
      '. Tab này chỉ đọc kết quả; campaign đã tắt không có đề xuất tăng hoặc giảm.');
  });

  dash.draw('gg_def', (el) => {
    const g = A.rows('ggDefs');
    if (!g) return A.wait(el);
    const d = g[0];
    const m = (f, text, dd) => M(text, { s: 'ggDefs', f, r: 0, d: dd });
    A.put(el,
      A.h('p', { class: 'card-h' }, 'Conversion của Google là sự kiện Firebase ', A.h('code', { text: 'first_open' }), ', không phải lượt cài ở store.'),
      A.h('ul', { class: 'facts' },
        A.h('li', null, 'Tài khoản có ', m('total', F.n0(d.total)), ' conversion action: ', m('primary', F.n0(d.primary)), ' đang ENABLED, tính vào Conversions và đặt primary (First open Android và iOS, id ', m('ids', d.ids), '); ', m('enabled_off', F.n0(d.enabled_off)), ' ENABLED nhưng không tính vào Conversions; ', m('hidden', F.n0(d.hidden)), ' HIDDEN.'),
        A.h('li', null, 'Cửa sổ ghi nhận sau click: ', m('lookback', F.n0(d.lookback)), ' ngày.'),
        A.h('li', null, 'first_open 2026 theo action: ', m('conv_android', F.n0(d.conv_android)), ' first_open Android + ', m('conv_ios', F.n0(d.conv_ios)), ' first_open iOS = ', m('conv_action_total', F.n0(d.conv_action_total)), '. Theo bảng tháng: ', m('conv_month_total', F.n0(d.conv_month_total)),
          ' (khác bảng theo action vì đọc từ hai nguồn: google_conversions_by_action và portfolio_google_monthly). Chi 2026: ', m('spend_total', F.mil(d.spend_total), true), ' triệu ₫.'),
        A.h('li', null, 'Vì vậy ₫/first_open và first_open/1.000 impression của Google chỉ đọc trong Google và trong cùng campaign; không đặt cạnh install của network khác và không cộng vào tổng install.')));
  });

  /* chi và first_open theo thị trường × nền tảng: chỉ chi, % chi và first_open */
  dash.draw('t_gg_share', (el) => {
    const rows = A.rows('ggMkt');
    if (!rows || !rows.length) return A.wait(el);
    const sp = (r, f, t, d) => M(t, { s: 'ggMkt', f, w: W({ k: r.k }), d });
    const part = (r) => [r.k, ' chiếm ', sp(r, 'share_spend', F.pct(r.share_spend)), ' chi (', sp(r, 'spend', F.mil(r.spend), true), ' triệu ₫, ', sp(r, 'first_open', F.n0(r.first_open)), ' first_open)'];
    A.put(el, 'Google UAC 2026: ', ...part(rows[0]), ...(rows.length > 1 ? ['; ', ...part(rows[1])] : []), '.');
  });
  dash.draw('c_gg_share', (host) => {
    const rows = A.rows('ggMkt');
    if (!rows) return A.wait(host);
    const items = rows.map((r) => ({
      label: r.k + ' · ' + r.months + ' tháng', v: r.share_spend, text: F.pct(r.share_spend) + ' · ' + F.n0(r.first_open) + ' first_open', cls: 'ink',
      tip: [r.k, [['Chi', F.mil(r.spend) + ' triệu ₫'], ['% chi Google UAC', F.pct(r.share_spend)], ['first_open', F.n0(r.first_open)]]],
    }));
    A.hbars(host, items, { domain: [0, 1], fmt: F.pct0, aria: '% chi và số first_open theo thị trường và nền tảng của Google UAC' });
  });

  dash.draw('t_gg_mkt', (el) => {
    const g = A.rows('ggDefs');
    if (!g) return A.wait(el);
    const d = g[0];
    A.put(el, 'Chi Google UAC 2026: ', M(F.mil(d.spend_total), { s: 'ggDefs', f: 'spend_total', r: 0, d: true }), ' triệu ₫ và ', M(F.n0(d.conv_month_total), { s: 'ggDefs', f: 'conv_month_total', r: 0 }), ' first_open theo bảng tháng dưới đây.');
  });
  dash.draw('tb_gg_mkt', (tb) => {
    const rows = A.rows('google_market_platform_monthly');
    if (!rows) return;
    const sorted = rows.slice().sort((a, b) => (a.month === b.month ? (a.camp_country < b.camp_country ? -1 : 1) : a.month < b.month ? -1 : 1));
    A.fill(tb, sorted, A.cols('tb_gg_mkt'), { key: (r) => A.keyOf(r.month, r.camp_country, r.camp_platform) });
  });

  /* nhóm quảng cáo */
  dash.draw('t_gg_adg', (el) => {
    const s = A.rows('ggAdgStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'ggAdgStats', f, r: 0 });
    A.put(el, m('n', F.n0(r.n)), ' nhóm quảng cáo (chủ đề) trong ', m('camps', F.n0(r.camps)), ' campaign; ', m('sure', F.n0(r.sure)), ' nhóm có nhãn Chắc hoặc Gợi ý so với các nhóm khác cùng campaign.');
  });
  dash.draw('tb_gg_adg', (tb) => {
    const rows = A.rows('google_adgroups');
    if (!rows) return;
    const sorted = rows.slice().sort((a, b) => A.num(b.cost) - A.num(a.cost));
    A.fill(tb, sorted, A.cols('tb_gg_adg', { label: (r) => A.chip(r.label) }), { key: (r) => A.keyOf(r.campaign, r.adgroup) });
  });

  /* asset video / ảnh */
  dash.draw('t_gg_asset', (el) => {
    const s = A.rows('ggAssetStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'ggAssetStats', f, r: 0 });
    A.put(el, m('n', F.n0(r.n)), ' asset video / ảnh trong ', m('camps', F.n0(r.camps)), ' campaign: ', m('above', F.n0(r.above)), ' cao hơn và ', m('below', F.n0(r.below)), ' thấp hơn mức của campaign; ', m('sure', F.n0(r.sure)), ' asset có nhãn Chắc hoặc Gợi ý.');
  });
  dash.draw('c_gg_asset', (host) => {
    const ap = A.rows('ggAssetPick');
    if (!ap) return A.wait(host);
    const rows = [];
    let cur = null;
    for (const r of ap) {
      if (r.campaign !== cur) {
        cur = r.campaign;
        rows.push({ group: r.campaign, sub: r.market + ' · first_open/1.000 impression cả campaign ' + F.n1(r.camp_per1k) });
      }
      const kind = r.kind === 'YOUTUBE_VIDEO' ? 'Video' : r.kind === 'IMAGE' ? 'Ảnh' : 'Gói';
      rows.push({
        label: kind + ' ' + A.trunc(A.clean(r.title) || String(r.asset_id).slice(-6), 26), v: r.ratio, cls: cls(r.label),
        tip: [kind + ' · ' + (A.clean(r.title) || r.asset_id), [['ratio so với campaign', F.n2(r.ratio)], ['first_open/1.000 impression', F.n2(r.per1k)], ['Impressions', F.n0(r.impressions)], ['first_open', F.n0(r.conversions)], ['Nhãn', r.label], ['Campaign', r.campaign]]],
      });
    }
    const mx = d3.max(ap, (r) => r.ratio) || 2;
    A.rowPlot(host, rows, { domain: [0, Math.min(4, Math.max(2, Math.ceil(mx * 2) / 2))], ref: 1, refLabel: 'ngang campaign = 1,0', fmt: F.n1, rowH: 20, aria: 'first_open trên 1.000 impression của asset chia mức của campaign, theo campaign Google UAC' });
  });

  /* chủ đề text */
  dash.draw('t_gg_theme', (el) => {
    const s = A.rows('ggThemeStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'ggThemeStats', f, r: 0 });
    A.put(el, 'Chủ đề ', r.top_theme, ' chiếm ', m('top_share', F.pct(r.top_share)), ' impression text trong ', m('n', F.n0(r.n)), ' chủ đề; mỗi dòng gốc đã so với campaign của nó, bảng này chỉ cho thấy quy mô.');
  });
  dash.draw('tb_gg_theme', (tb) => {
    const rows = A.rows('ggThemes');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_gg_theme'), { key: (r) => A.keyOf(r.theme) });
  });
})();
