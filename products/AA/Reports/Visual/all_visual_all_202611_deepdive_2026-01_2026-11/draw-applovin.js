/* draw-applovin.js — tab AppLovin. Dữ liệu chỉ từ ngày đầu của cửa sổ API; USD ở nguồn, ₫ chỉ để cộng chi. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;

  dash.draw('al_banner', (el) => {
    const s = A.rows('alSum');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text, d) => M(text, { s: 'alSum', f, r: 0, d });
    A.put(el, A.h('b', { class: 'bn-h', text: 'Dữ liệu AppLovin chỉ có từ ' }), m('first_day', A.d(r.first_day)), A.h('b', { class: 'bn-h', text: ' tới ' }), m('last_day', A.d(r.last_day)), '. ',
      m('usd', F.n2(r.usd)), ' USD (', m('vnd', F.mil(r.vnd), true), ' triệu ₫ theo tỉ giá ', m('fx', F.n2(r.fx)), ' ₫/USD) và ', m('conv', F.n0(r.conv)), ' install trong cửa sổ này; chưa đủ để kết luận dài hạn.');
  });

  dash.draw('t_al_sets', (el) => {
    const s = A.rows('alSum');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'alSum', f, r: 0 });
    A.put(el, m('rows', F.n0(r.rows)), ' dòng creative set × quốc gia trong ', m('camps', F.n0(r.camps)), ' campaign; ', m('mat', F.n0(r.mat)), ' dòng đạt cổng material, tổng ', m('conv', F.n0(r.conv)), ' install.');
  });
  dash.draw('tb_al_sets', (tb) => {
    const rows = A.rows('applovin_creative_sets');
    if (!rows) return;
    const sorted = A.sorted('tb_al_sets', rows, { f: 'cost_usd', dir: -1 });
    A.fill(tb, sorted, A.cols('tb_al_sets', { label: (r) => A.chip(r.label) }), { key: (r) => A.keyOf(r.campaign, r.creative_set, r.ad_creative_type, r.country) });
  });

  dash.draw('t_al_type', (el) => {
    const t = A.rows('alType');
    if (!t || t.length < 2) return A.wait(el);
    const a = t[0], b = t[1];
    const m = (r, f, text) => M(text, { s: 'alType', f, w: W({ type: r.type }) });
    A.put(el, a.type, ' chiếm ', m(a, 'share', F.pct(a.share)), ' chi AppLovin (', m(a, 'cost_usd', F.n2(a.cost_usd)), ' USD), IPM ', m(a, 'ipm', F.n2(a.ipm)), '; ', b.type, ' chiếm ', m(b, 'share', F.pct(b.share)), ', IPM ', m(b, 'ipm', F.n2(b.ipm)), '.');
  });
  dash.draw('c_al_type', (host) => {
    const t = A.rows('alType');
    if (!t) return A.wait(host);
    const rows = t.map((r, i) => ({
      label: r.type + ' · ' + r.sets + ' set', v: r.ipm || 0, text: 'IPM ' + F.n2(r.ipm) + ' · chi ' + F.pct0(r.share), cls: i === 0 ? 'acc' : 'ink',
      tip: [r.type, [['IPM', F.n2(r.ipm)], ['Chi', F.n2(r.cost_usd) + ' USD (' + F.pct(r.share) + ')'], ['Impressions', F.n0(r.impressions)], ['Install', F.n0(r.conversions)], ['CPI', r.cpi_usd == null ? '—' : F.n2(r.cpi_usd) + ' USD'], ['Số creative set', F.n0(r.sets)]]],
    }));
    A.hbars(host, rows, { domain: [0, d3.max(t, (r) => r.ipm || 0) * 1.05], fmt: F.n0, aria: 'IPM theo loại creative của AppLovin' });
  });
  dash.draw('tb_al_type', (tb) => {
    const rows = A.rows('alType');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_al_type'), { key: (r) => A.keyOf(r.type) });
  });

  dash.draw('t_al_play', (el) => {
    const s = A.rows('alPlay');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'alPlay', f, r: 0 });
    A.put(el, m('n', F.n0(r.n)), ' playable: ', m('touch_rate', F.pct(r.touch_rate)), ' impression có người chạm vào playable; ', m('redirect_per_touch', F.pct(r.redirect_per_touch)), ' người chạm sang store (', m('redirect_per_impr', F.pct(r.redirect_per_impr)), ' impression); lỗi hiển thị ', m('error_rate', F.pct(r.error_rate)), ' impression.');
  });
  dash.draw('tb_al_play', (tb) => {
    const rows = A.rows('applovin_playables');
    if (!rows) return;
    const sorted = A.sorted('tb_al_play', rows, { f: 'impressions', dir: -1 });
    A.fill(tb, sorted, A.cols('tb_al_play'), { key: (r) => A.keyOf(r.asset_id) });
  });

  dash.draw('tb_al_dev', (tb) => {
    const rows = A.rows('applovin_device');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_al_dev'), { key: (r) => A.keyOf(r.device_type, r.placement_type) });
  });
  dash.draw('tb_al_assets', (tb) => {
    const rows = A.rows('applovin_assets');
    if (!rows) return;
    const sorted = A.sorted('tb_al_assets', rows, { f: 'impressions', dir: -1 });
    A.fill(tb, sorted, A.cols('tb_al_assets'), { key: (r) => A.keyOf(r.asset_id) });
  });
  dash.draw('tb_al_sing', (tb) => {
    const rows = A.rows('applovin_singular_installs');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_al_sing'), { key: (r) => A.keyOf(r.campaign) });
  });

  /* CPI theo ngày của campaign đang chạy, kèm hai ngưỡng theo CPI 7 ngày của chính campaign (số đo, không kết luận nhân quả) */
  dash.draw('t_al_daily', (el) => {
    const st = A.rows('alDailyStats'), d = A.rows('alDaily');
    if (!st || !d || !st.length) return A.wait(el);
    const s = st[0];
    const sm = (f, text, dd) => M(text, { s: 'alDailyStats', f, r: 0, d: dd });
    const dr = (i, f, text) => M(text, { s: 'alDaily', f, r: i });
    const parts = [s.campaign, ': CPI 7 ngày (', sm('l7_from', A.d(s.l7_from)), '–', sm('l7_to', A.d(s.l7_to)), ') là ', sm('l7_cpi', F.n2(s.l7_cpi)), ' USD; ngưỡng tăng ≤ ', sm('up_th', F.n2(s.up_th)), ' USD, ngưỡng giảm > ', sm('dn_th', F.n2(s.dn_th)), ' USD. Trong ',
      sm('n_check', F.n0(s.n_check)), ' ngày xét: '];
    if (s.up_n === 1) parts.push('chỉ ', sm('up_day', A.d(s.up_day)), ' chạm ngưỡng tăng (', sm('up_cpi', F.n2(s.up_cpi)), ' USD, ', sm('up_installs', F.n0(s.up_installs)), ' install)');
    else if (s.up_n > 1) parts.push(sm('up_n', F.n0(s.up_n)), ' ngày chạm ngưỡng tăng');
    else parts.push('không ngày nào chạm ngưỡng tăng với từ 10 install');
    parts.push('; ', s.dn_n ? [sm('dn_n', F.n0(s.dn_n)), ' ngày chạm ngưỡng giảm'] : 'không ngày nào chạm ngưỡng giảm với từ 10 install');
    const low = d.map((r, i) => [r, i]).filter((e) => e[0].day >= s.l7_from && e[0].low);
    if (low.length) {
      parts.push('; chưa đủ mẫu (dưới 10 install): ');
      low.forEach((e, k) => parts.push(k ? ', ' : '', dr(e[1], 'day', A.d(e[0].day)), ' (', dr(e[1], 'installs', F.n0(e[0].installs)), ' install)'));
    }
    parts.push('.');
    A.put(el, ...parts);
  });
  dash.draw('c_al_daily', (host) => {
    const d = A.rows('alDaily'), st = A.rows('alDailyStats');
    if (!d || !st || !st.length) return A.wait(host);
    const s = st[0];
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 300 : 340, 'CPI theo ngày của campaign AppLovin đang chạy, kèm ngưỡng tăng và ngưỡng giảm');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: narrow ? 12 : 172, t: 26, b: 34 };
    const days = d.map((r) => r.day);
    const x = d3.scalePoint().domain(days).range([m.l + 8, w - m.r - 6]);
    const cap = Math.max(4, Math.ceil(2.4 * s.dn_th));
    const y = d3.scaleLinear().domain([0, cap]).range([h - m.b, m.t]);
    const cl = (v) => Math.min(cap, v);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(5), F.n0);
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', m.t - 12).attr('text-anchor', 'end').text('USD');
    for (const [v, label] of [[s.up_th, 'ngưỡng tăng ≤ ' + F.n2(s.up_th) + ' USD'], [s.dn_th, 'ngưỡng giảm > ' + F.n2(s.dn_th) + ' USD']]) {
      svg.append('line').attr('class', 'refline dash').attr('x1', m.l).attr('x2', w - m.r).attr('y1', y(v)).attr('y2', y(v));
      if (!narrow) svg.append('text').attr('class', 'tk').attr('x', w - m.r + 6).attr('y', y(v)).attr('dy', '0.32em').text(label);
    }
    const lastIn = d.filter((r) => r.in_window).pop(), firstOut = d.find((r) => !r.in_window);
    if (lastIn && firstOut) {
      const bx = (x(lastIn.day) + x(firstOut.day)) / 2;
      svg.append('line').attr('class', 'refline dash').attr('x1', bx).attr('x2', bx).attr('y1', m.t - 4).attr('y2', h - m.b);
      if (!narrow) svg.append('text').attr('class', 'tk').attr('x', bx + 4).attr('y', m.t - 8).text('ngoài cửa sổ kết luận');
    }
    const inW = d.filter((r) => r.in_window && r.cpi != null), outW = d.filter((r) => !r.in_window && r.cpi != null);
    const lg = d3.line().x((r) => x(r.day)).y((r) => y(cl(r.cpi)));
    if (inW.length) svg.append('path').attr('class', 'ln ink2').attr('d', lg(inW));
    if (inW.length && outW.length) svg.append('path').attr('class', 'ln ink2 dash').attr('d', lg([inW[inW.length - 1], ...outW]));
    svg.append('g').selectAll('circle').data(d.filter((r) => r.cpi != null)).join('circle').attr('class', (r) => 'pt ' + (!r.in_window ? 'out' : r.low ? 'lo' : 'ink2'))
      .attr('cx', (r) => x(r.day)).attr('cy', (r) => y(cl(r.cpi))).attr('r', 3.6);
    for (const r of d) if (r.cpi != null && r.cpi > cap) svg.append('text').attr('class', 'tk').attr('x', x(r.day)).attr('y', m.t - 2).attr('text-anchor', 'middle').text('↑ ' + F.n1(r.cpi));
    const ring = d.filter((r) => r.day >= s.l7_from && !r.low && r.cpi != null && r.cpi <= s.up_th);
    for (const r of ring) {
      const cx = x(r.day), txt = A.d(r.day) + ' · ' + F.n2(r.cpi) + ' USD · ' + F.n0(r.installs) + ' install';
      const tw = A.tw(svg, txt, 'tk vl');
      const anchor = cx + tw / 2 > w - 4 ? 'end' : cx - tw / 2 < 2 ? 'start' : 'middle';
      svg.append('circle').attr('class', 'dot-ring').attr('cx', cx).attr('cy', y(r.cpi)).attr('r', 8);
      svg.append('text').attr('class', 'tk vl pk').attr('x', anchor === 'end' ? Math.min(cx + 8, w - 4) : cx).attr('y', y(r.cpi) + 24).attr('text-anchor', anchor).text(txt);
    }
    const step = narrow ? 4 : 2;
    days.forEach((day, i) => { if (i % step === 0) svg.append('text').attr('class', 'tk').attr('x', x(day)).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.d(day)); });
    const bw = x.step();
    svg.append('g').selectAll('rect').data(d).join('rect').attr('class', 'hit').attr('x', (r) => x(r.day) - bw / 2).attr('width', bw).attr('y', m.t - 6).attr('height', h - m.t - m.b + 6)
      .on('pointermove pointerdown', (ev, r) => tip.show(ev, A.dy(r.day), [['CPI', r.cpi == null ? '—' : F.n2(r.cpi) + ' USD'], ['Install', F.n0(r.installs)], ['Chi', F.n2(r.cost_usd) + ' USD'], ['IPM', r.ipm == null ? '—' : F.n2(r.ipm)],
        ['Ghi chú', (r.low ? 'chưa đủ mẫu (dưới 10 install)' : 'đủ mẫu') + (r.in_window ? '' : ' · ngoài cửa sổ kết luận')]])).on('pointerleave', () => tip.hide());
  });
  dash.draw('tb_al_daily', (tb) => {
    const rows = A.rows('alDaily');
    if (!rows) return;
    const cols = A.cols('tb_al_daily', {
      note: (r) => {
        const t = [];
        if (r.low) t.push(A.tag('chưa đủ mẫu', 'warn'));
        if (!r.in_window) t.push(A.tag('ngoài cửa sổ kết luận', 'neu'));
        return t.length ? A.h('span', { class: 'tags' }, t) : '—';
      },
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.day) });
  });
})();
