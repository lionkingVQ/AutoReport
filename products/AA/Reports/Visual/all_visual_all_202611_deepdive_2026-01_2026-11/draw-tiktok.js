/* draw-tiktok.js — tab TikTok. Install cấp ad chỉ là một phần install tổng cấp campaign nên chỉ xếp hạng trong cùng campaign. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const UP = /^(Chắc|Gợi ý): cao hơn/, DN = /^(Chắc|Gợi ý): thấp hơn/;
  const cls = (label) => (UP.test(label || '') ? 'pos' : DN.test(label || '') ? 'neg' : 'mid');

  dash.draw('tt_banner', (el) => {
    const b = A.rows('ttBanner');
    if (!b) return A.wait(el);
    const r = b[0];
    const mb = (f, text) => M(text, { s: 'ttBanner', f, r: 0 });
    A.put(el, A.h('b', { class: 'bn-h', text: 'Install cấp ad của TikTok không đầy đủ. ' }), 'Cấp ad chỉ thấy ', mb('ad_share', F.pct(r.ad_share)), ' install của campaign install tới 07/11 (', mb('ad', F.n0(r.ad)), ' trên ', mb('total', F.n0(r.total)), ' install tổng cấp campaign của ', mb('camps', F.n0(r.camps)),
      ' campaign), nên chỉ xếp hạng creative trong cùng campaign; CPI theo tháng lấy từ cấp campaign.');
  });

  dash.draw('tt_tile', (el) => {
    const nets = A.rows('ovNet'), b = A.rows('ttBanner'), st = A.rows('ovStatus');
    if (!nets || !b || !st) return A.wait(el);
    const k = el.getAttribute('data-k');
    const tk = nets.find((r) => r.network === 'TikTok'), bb = b[0], ts = st.find((r) => r.network === 'TikTok');
    const mb = (f, text, d) => M(text, { s: 'ttBanner', f, r: 0, d });
    let val, cmp;
    if (k === 'spend') {
      val = A.h('div', { class: 'kpi-v' }, M(F.mil(tk.spend), { s: 'ovNet', f: 'spend', w: W({ network: 'TikTok' }), d: true }), A.h('small', { text: ' triệu ₫' }));
      cmp = A.h('div', { class: 'kpi-c' }, M(F.pct(tk.share), { s: 'ovNet', f: 'share', w: W({ network: 'TikTok' }) }), ' tổng chi campaign install · mục tiêu khác (', tk.non_objectives, ') ', M(F.mil(tk.non_install), { s: 'ovNet', f: 'non_install', w: W({ network: 'TikTok' }), d: true }), ' triệu ₫ ngoài tổng');
    } else if (k === 'camps') {
      val = A.h('div', { class: 'kpi-v' }, mb('camps', F.n0(bb.camps)), A.h('small', { text: ' campaign' }));
      cmp = A.h('div', { class: 'kpi-c' }, 'chi ', mb('spend', F.mil(bb.spend), true), ' triệu ₫ ở cấp campaign');
    } else if (k === 'installs') {
      val = A.h('div', { class: 'kpi-v' }, mb('total', F.n0(bb.total)), A.h('small', { text: ' install' }));
      cmp = A.h('div', { class: 'kpi-c' }, 'cấp campaign; cấp ad thấy ', mb('ad_share', F.pct(bb.ad_share)));
    } else {
      val = A.h('div', { class: 'kpi-v' }, M(F.n0(ts.active), { s: 'ovStatus', f: 'active', w: W({ network: 'TikTok' }) }), A.h('small', { text: ' campaign' }));
      cmp = A.h('div', { class: 'kpi-c' }, 'trên ', M(F.n0(ts.total), { s: 'ovStatus', f: 'total', w: W({ network: 'TikTok' }) }), ' campaign TikTok (mọi mục tiêu)');
    }
    A.put(el, val, cmp);
  });

  /* dot plot: IPM đơn vị ÷ IPM campaign */
  dash.draw('t_tt_dot', (el) => {
    const s = A.rows('ttPickStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'ttPickStats', f, r: 0 });
    A.put(el, 'Trong ', m('camps', F.n0(r.camps)), ' campaign install chi lớn nhất, ', m('above', F.n0(r.above)), '/', m('units', F.n0(r.units)), ' đơn vị material có IPM cao hơn IPM campaign; ', m('up', F.n0(r.up)), ' đơn vị có nhãn cao hơn và ', m('down', F.n0(r.down)), ' thấp hơn phần còn lại.');
  });
  dash.draw('c_tt_dot', (host) => {
    const pk = A.rows('ttPick');
    if (!pk) return A.wait(host);
    const list = pk.filter((r) => r.rel != null);
    const rows = [];
    let cur = null;
    for (const r of list) {
      if (r.campaign !== cur) {
        cur = r.campaign;
        rows.push({ group: r.campaign, sub: (r.camp_status === 'ACTIVE' ? 'đang chạy' : 'đã tắt') + ' · chi ' + F.mil(r.camp_spend) + ' triệu ₫' });
      }
      rows.push({
        label: A.trunc(A.clean(r.name), 24) + ' ·' + String(r.unit).slice(-4), v: r.rel, lo: r.rel_lo, hi: r.rel_hi, cls: cls(r.label), ring: r.running,
        tip: [A.clean(r.name), [['IPM đơn vị ÷ IPM campaign', F.n2(r.rel)], ['IPM đơn vị', F.n2(r.ipm)], ['IPM campaign', F.n2(r.ipm_camp)], ['Chi', F.mil(r.spend) + ' triệu ₫'], ['Install cấp ad', F.n0(r.conv)], ['Nhãn', r.label || '—'], ['hook2s', F.pct(r.hook2s)], ['hold_p50', F.pct(r.hold)], ['Campaign', r.campaign], ['Spark post', r.spark === 'True' ? 'Có' : 'Không'], ['Đang chạy', r.running ? 'Có' : 'Không']]],
      });
    }
    const mx = d3.max(list, (r) => r.rel_hi || r.rel) || 2;
    A.rowPlot(host, rows, { domain: [0, Math.min(5, Math.max(2, Math.ceil(mx * 2) / 2))], ref: 1, refLabel: 'ngang campaign = 1,0', fmt: F.n1, rowH: 20, aria: 'IPM của đơn vị material chia IPM campaign, theo từng campaign install chi lớn' });
  });

  /* bảng theo campaign */
  dash.draw('t_tt_camp', (el) => {
    const b = A.rows('ttBanner');
    if (!b) return A.wait(el);
    const r = b[0];
    const mb = (f, text, d) => M(text, { s: 'ttBanner', f, r: 0, d });
    A.put(el, 'Campaign install TikTok: ', mb('camps', F.n0(r.camps)), ' campaign, chi ', mb('spend', F.mil(r.spend), true), ' triệu ₫ ở cấp campaign; cấp ad thấy ', mb('ad_share', F.pct(r.ad_share)), ' install tổng.');
  });
  dash.draw('tb_tt_camp', (tb) => {
    const rows = A.rows('ttCamp');
    if (!rows) return;
    const sorted = A.sorted('tb_tt_camp', rows, { f: 'spend', dir: -1 });
    const cols = A.cols('tb_tt_camp', { status: (r) => (r.status === 'ACTIVE' ? A.tag('Đang chạy', 'pos') : r.status === 'PAUSED' ? A.tag('Đã tắt', 'neu') : '—') });
    A.fill(tb, sorted, cols, { key: (r) => A.keyOf(r.campaign) });
  });

  /* hook2s so với hold_p50 */
  dash.draw('t_tt_scatter', (el) => {
    const hh = A.rows('ttHH');
    if (!hh) return A.wait(el);
    const r = hh[0];
    const m = (f, text) => M(text, { s: 'ttHH', f, r: 0 });
    A.put(el, 'hook2s trung vị ', m('med_hook', F.pct(r.med_hook)), ' và hold_p50 trung vị ', m('med_hold', F.pct(r.med_hold)), ' ở ', m('n', F.n0(r.n)), ' đơn vị material; ', m('both_above', F.n0(r.both_above)), ' đơn vị cao hơn trung vị ở cả hai chỉ số.');
  });
  dash.draw('c_tt_scatter', (host) => {
    const tu = A.rows('tiktok_unit_campaign'), hh = A.rows('ttHH');
    if (!tu || !hh) return A.wait(host);
    const pts = tu.filter((r) => A.isTrue(r.material) && r.objective === 'APP_PROMOTION' && A.num(r.hook2s) !== null && A.num(r.hold_p50) !== null)
      .map((r) => ({ x: A.num(r.hook2s), y: A.num(r.hold_p50), label: r.label, name: A.clean(r.ad_name || r.unit), camp: r.campaign_name, rel: A.num(r.rel_ipm_vs_campaign), spend: A.num(r.spend) }));
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 320 : 380, 'hook2s so với hold_p50 của các đơn vị material TikTok');
    const { svg, w, h, tip } = c;
    const m = { l: 48, r: 12, t: 14, b: 44 };
    const xmax = d3.max(pts, (d) => d.x) * 1.08, ymax = d3.max(pts, (d) => d.y) * 1.08;
    const x = d3.scaleLinear().domain([0, xmax]).nice().range([m.l, w - m.r]);
    const y = d3.scaleLinear().domain([0, ymax]).nice().range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(5), F.pct0);
    for (const t of x.ticks(narrow ? 4 : 6)) svg.append('text').attr('class', 'tk').attr('x', x(t)).attr('y', h - m.b + 16).attr('text-anchor', 'middle').text(F.pct0(t));
    svg.append('text').attr('class', 'tk').attr('x', (m.l + w - m.r) / 2).attr('y', h - 6).attr('text-anchor', 'middle').text('hook2s: tỉ lệ lượt phát xem qua 2 giây');
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', m.t - 4).attr('text-anchor', 'end').text('hold_p50');
    const r0 = hh[0];
    svg.append('line').attr('class', 'refline').attr('x1', x(r0.med_hook)).attr('x2', x(r0.med_hook)).attr('y1', m.t).attr('y2', h - m.b);
    svg.append('line').attr('class', 'refline').attr('x1', m.l).attr('x2', w - m.r).attr('y1', y(r0.med_hold)).attr('y2', y(r0.med_hold));
    svg.append('g').selectAll('circle').data(pts).join('circle').attr('class', (d) => 'dot ' + cls(d.label)).attr('cx', (d) => x(d.x)).attr('cy', (d) => y(d.y)).attr('r', 4.5);
    const del = d3.Delaunay.from(pts, (d) => x(d.x), (d) => y(d.y));
    svg.append('rect').attr('class', 'hit').attr('x', m.l).attr('y', m.t).attr('width', w - m.l - m.r).attr('height', h - m.t - m.b)
      .on('pointermove pointerdown', (ev) => {
        const [px, py] = d3.pointer(ev, svg.node());
        const i = del.find(px, py), d = pts[i];
        if (!d || Math.hypot(x(d.x) - px, y(d.y) - py) > 30) return tip.hide();
        tip.show(ev, d.name, [['hook2s', F.pct(d.x)], ['hold_p50', F.pct(d.y)], ['Nhãn', d.label || '—'], ['IPM đơn vị ÷ IPM campaign', d.rel == null ? '—' : F.n2(d.rel)], ['Chi', F.mil(d.spend) + ' triệu ₫'], ['Campaign', d.camp]]);
      }).on('pointerleave', () => tip.hide());
  });

  /* chi, install, CPI theo tháng */
  dash.draw('t_tt_month', (el) => {
    const s = A.rows('ttMonthStats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text, d) => M(text, { s: 'ttMonthStats', f, r: 0, d });
    A.put(el, 'Chi install cao nhất ở ', A.moy(r.peak_month), ': ', m('peak_spend', F.mil(r.peak_spend), true), ' triệu ₫ (', m('peak_installs', F.n0(r.peak_installs)), ' install, CPI ', m('peak_cpi', F.n0(r.peak_cpi)), ' ₫); ',
      A.moy(r.last_month), ' tới 10/11: ', m('last_spend', F.mil(r.last_spend), true), ' triệu ₫, CPI ', m('last_cpi', F.n0(r.last_cpi)), ' ₫.');
  });
  dash.draw('c_tt_month', (host) => {
    const mo = A.rows('ttMonth');
    if (!mo) return A.wait(host);
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 260 : 300, 'Chi TikTok theo tháng, tách install và non-install');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: 10, t: 24, b: 30 };
    const x = d3.scaleBand().domain(mo.map((d) => d.month)).range([m.l, w - m.r]).padding(0.25);
    const y = d3.scaleLinear().domain([0, d3.max(mo, (d) => d.spend)]).nice(5).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(5), (v) => F.n0(v / 1e6));
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', m.t - 12).attr('text-anchor', 'end').text('triệu ₫');
    const bw = Math.min(x.bandwidth(), 30);
    const bx = (d) => x(d.data.month) + (x.bandwidth() - bw) / 2;
    const keys = ['spend_inst', 'spend_non'];
    d3.stack().keys(keys)(mo).forEach((layer, i) => {
      svg.append('g').selectAll('rect').data(layer).join('rect').attr('class', 'seg ' + (i === 0 ? 'seg-acc' : 'seg-ink4')).attr('x', bx).attr('width', bw).attr('y', (d) => y(d[1]) + 1).attr('height', (d) => Math.max(0, y(d[0]) - y(d[1]) - 2));
    });
    const last = mo[mo.length - 1].month;
    mo.forEach((d) => svg.append('text').attr('class', 'tk').attr('x', x(d.month) + x.bandwidth() / 2).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(d.month) + (d.month === last ? '*' : '')));
    svg.append('g').selectAll('rect').data(mo).join('rect').attr('class', 'hit').attr('x', (d) => x(d.month) - 2).attr('width', x.bandwidth() + 4).attr('y', m.t - 8).attr('height', h - m.t - m.b + 8)
      .on('pointermove pointerdown', (ev, d) => tip.show(ev, A.moy(d.month), [['Chi install', F.mil(d.spend_inst) + ' triệu ₫'], ['Chi non-install', F.mil(d.spend_non) + ' triệu ₫'], ['Install tổng cấp campaign', F.n0(d.installs)], ['CPI install', d.cpi == null ? '—' : F.n0(d.cpi) + ' ₫'], ['IPM install', d.ipm == null ? '—' : F.n2(d.ipm)]]))
      .on('pointerleave', () => tip.hide());
  });
  dash.draw('tb_tt_month', (tb) => {
    const rows = A.rows('ttMonth');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_tt_month'), { key: (r) => A.keyOf(r.month) });
  });
})();
