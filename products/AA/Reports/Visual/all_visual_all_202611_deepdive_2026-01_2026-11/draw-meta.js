/* draw-meta.js — tab Meta. Chỉ so creative với nền cùng tuần và cùng thị trường; không đặt CPI / IPM của network khác cạnh nhau. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const isUS = (r) => r.market === 'US';
  const mat = (r) => A.isTrue(r.material);

  dash.draw('m_tile', (el) => {
    const nets = A.rows('ovNet'), nm = A.rows('ovNames'), ti = A.rows('metaTiers');
    if (!nets || !nm || !ti) return A.wait(el);
    const k = el.getAttribute('data-k');
    const meta = nets.find((r) => r.network === 'Meta');
    const n0 = nm[0], t = ti[0];
    const tm = (f, text, d) => M(text, { s: 'metaTiers', f, r: 0, d });
    const nn = (f, text) => M(text, { s: 'ovNames', f, r: 0 });
    let val, cmp;
    if (k === 'spend') {
      val = A.h('div', { class: 'kpi-v' }, M(F.mil(meta.spend), { s: 'ovNet', f: 'spend', w: W({ network: 'Meta' }), d: true }), A.h('small', { text: ' triệu ₫' }));
      cmp = A.h('div', { class: 'kpi-c' }, M(F.pct(meta.share), { s: 'ovNet', f: 'share', w: W({ network: 'Meta' }) }), ' tổng chi campaign install · đã loại dòng trùng');
    } else if (k === 'names') {
      val = A.h('div', { class: 'kpi-v' }, nn('names', F.n0(n0.names)), A.h('small', { text: ' tên ad' }));
      cmp = A.h('div', { class: 'kpi-c' }, nn('big', F.n0(n0.big)), ' tên từ 1 triệu ₫ = ', nn('big_share', F.pct(n0.big_share)), ' chi');
    } else if (k === 'us') {
      val = A.h('div', { class: 'kpi-v' }, nn('us_share', F.pct(n0.us_share)), A.h('small', { text: ' chi ở US' }));
      cmp = A.h('div', { class: 'kpi-c' }, tm('n', F.n0(t.n)), ' creative US vật chất, ', tm('running', F.n0(t.running)), ' đang chạy');
    } else {
      val = A.h('div', { class: 'kpi-v' }, tm('winner', F.n0(t.winner)), A.h('small', { text: ' Winner · ' }), tm('loser', F.n0(t.loser)), A.h('small', { text: ' Loser · ' }), tm('learner', F.n0(t.learner)), A.h('small', { text: ' Learner' }));
      cmp = A.h('div', { class: 'kpi-c' }, tm('not_conf', F.n0(t.not_conf)), ' tier chưa được index theo tuần xác nhận');
    }
    A.put(el, val, cmp);
  });

  /* forest plot */
  dash.draw('t_meta_forest', (el) => {
    const ti = A.rows('metaTiers');
    if (!ti) return A.wait(el);
    const t = ti[0];
    const tm = (f, text) => M(text, { s: 'metaTiers', f, r: 0 });
    A.put(el, 'Trong ', tm('idx_n', F.n0(t.idx_n)), ' creative US vật chất, ', tm('above', F.n0(t.above)), ' có khoảng tin cậy 95% của index trên 1,0 và ', tm('below', F.n0(t.below)), ' nằm dưới 1,0; ', tm('cross', F.n0(t.cross)), ' cắt 1,0.');
  });
  dash.draw('c_meta_forest', (host) => {
    const lt = A.rows('meta_creative_lifetime');
    if (!lt) return A.wait(host);
    const rows = lt.filter((r) => isUS(r) && mat(r) && A.num(r.index_vs_concurrent) !== null).sort((a, b) => A.num(b.spend) - A.num(a.spend));
    const hiMax = d3.max(rows, (r) => A.num(r.index_hi95)) || 2;
    const dom = [0, Math.min(4, Math.max(2, Math.ceil(hiMax * 2) / 2))];
    const items = rows.map((r) => {
      const v = A.num(r.index_vs_concurrent), lo = A.num(r.index_lo95), hi = A.num(r.index_hi95);
      return {
        label: r.ad_name, v, lo, hi, cls: lo > 1 ? 'pos' : hi < 1 ? 'neg' : 'mid', ring: A.isTrue(r.running_now),
        tip: [r.ad_name, [['Index vs nền', F.n2(v)], ['Khoảng tin cậy 95%', A.ci(lo, hi)], ['Chi', F.mil(A.num(r.spend)) + ' triệu ₫'], ['IPM', F.n2(A.num(r.IPM))], ['Nhãn', r.label || '—'], ['Tier', r.tier || '—'], ['Đang chạy', A.isTrue(r.running_now) ? 'Có' : 'Không']]],
      };
    });
    A.rowPlot(host, items, { domain: dom, ref: 1, refLabel: 'nền = 1,0', fmt: F.n1, aria: 'Index so với nền cùng tuần và khoảng tin cậy 95% của các creative US vật chất' });
  });

  /* bảng creative US */
  dash.draw('t_meta_tbl', (el) => {
    const ti = A.rows('metaTiers');
    if (!ti) return A.wait(el);
    const t = ti[0];
    const tm = (f, text) => M(text, { s: 'metaTiers', f, r: 0 });
    A.put(el, 'Winner ', tm('winner', F.n0(t.winner)), ' · Loser ', tm('loser', F.n0(t.loser)), ' · Learner ', tm('learner', F.n0(t.learner)), ' trong ', tm('n', F.n0(t.n)), ' creative US vật chất; ', tm('not_conf', F.n0(t.not_conf)), ' tier chưa được index theo tuần xác nhận.');
  });
  dash.draw('tb_meta_us', (tb) => {
    const lt = A.rows('meta_creative_lifetime');
    if (!lt) return;
    const rows = A.sorted('tb_meta_us', lt.filter((r) => isUS(r) && mat(r)), { f: 'spend', dir: -1 });
    const cols = A.cols('tb_meta_us', {
      ci: (r) => (A.num(r.index_lo95) === null ? '—' : A.ci(A.num(r.index_lo95), A.num(r.index_hi95))),
      label: (r) => A.chip(r.label),
      tier: (r) => A.h('span', null, r.tier || '—', r.tier_not_confirmed_by_index === 'True' ? [' ', A.tag('chưa xác nhận', 'warn')] : null),
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.ad_name, r.market) });
  });
  dash.draw('s_meta_imm', (el) => {
    const ti = A.rows('metaTiers');
    if (!ti) return A.wait(el);
    const t = ti[0];
    A.put(el, M(F.n0(t.imm_n), { s: 'metaTiers', f: 'imm_n', r: 0 }), ' creative US dưới cổng vật chất [immaterial], tổng chi ', M(F.mil(t.imm_spend), { s: 'metaTiers', f: 'imm_spend', r: 0, d: true }), ' triệu ₫: chỉ liệt kê');
  });
  dash.draw('tb_meta_imm', (tb) => {
    const lt = A.rows('meta_creative_lifetime');
    if (!lt) return;
    const rows = lt.filter((r) => isUS(r) && !mat(r)).sort((a, b) => A.num(b.spend) - A.num(a.spend));
    A.fill(tb, rows, A.cols('tb_meta_imm', { label: (r) => A.chip(r.label) }), { key: (r) => A.keyOf(r.ad_name, r.market), cls: () => 'dim' });
  });

  /* IPM theo tuần: 4 creative so với nền tuần, chung một thang */
  dash.draw('t_meta_weekly', (el) => {
    const st = A.rows('metaWeeklyStats');
    if (!st) return A.wait(el);
    const s = st[0];
    const sm = (f, text) => M(text, { s: 'metaWeeklyStats', f, r: 0 });
    A.put(el, 'IPM tuần cuối thấp hơn tuần đầu ở ', sm('ipm_down', F.n0(s.ipm_down)), '/', sm('n', F.n0(s.n)), ' creative US chi lớn; nền tuần US cùng hai tuần cũng thấp hơn ở ', sm('base_down', F.n0(s.base_down)), '/', sm('n', F.n0(s.n)), ' creative.');
  });
  dash.draw('c_meta_weekly', (host) => {
    const picks = A.rows('metaWeekly'), wk = A.rows('meta_creative_weekly'), bl = A.rows('meta_weekly_baseline');
    if (!picks || !wk || !bl) return A.wait(host);
    host.replaceChildren();
    const parse = d3.utcParse('%Y-%m-%d');
    const base = bl.filter((r) => r.market === 'US' && A.num(r.IPM) !== null).map((r) => ({ t: parse(r.week), v: A.num(r.IPM), week: r.week }));
    const series = picks.map((p) => ({
      p,
      pts: wk.filter((x) => x.market === 'US' && x.ad_name === p.ad_name && A.num(x.IPM) !== null).sort((a, b) => (a.week < b.week ? -1 : 1))
        .map((x) => ({ t: parse(x.week), v: A.num(x.IPM), week: x.week, inst: A.num(x.installs) || 0, flag: x.mix_shift_flag === 'True', reels: A.num(x.reels_share) })),
    }));
    let ymax = 0;
    for (const s of series) {
      const t0 = s.pts[0].t, t1 = s.pts[s.pts.length - 1].t;
      s.base = base.filter((b) => b.t >= t0 && b.t <= t1);
      ymax = Math.max(ymax, d3.max(s.pts, (d) => d.v), d3.max(s.base, (d) => d.v) || 0);
    }
    ymax = Math.max(4, Math.ceil(ymax));
    const grid = A.h('div', { class: 'sm-grid' });
    host.append(grid);
    for (const s of series) {
      const p = s.p;
      const pm = (f, text) => M(text, { s: 'metaWeekly', f, w: W({ ad_name: p.ad_name }) });
      s.cell = A.h('div', { class: 'sm-cell' },
        A.h('div', { class: 'sm-cap' }, A.h('span', { class: 'sm-n', text: p.ad_name }), A.h('span', { class: 'sm-d' }, pm('weeks', F.n0(p.weeks)), ' tuần · IPM ', pm('first_ipm', F.n2(p.first_ipm)), ' → ', pm('last_ipm', F.n2(p.last_ipm)), ' · nền ', pm('base_first', F.n2(p.base_first)), ' → ', pm('base_last', F.n2(p.base_last)))));
      grid.append(s.cell);
    }
    for (const s of series) {
      const p = s.p, cell = s.cell;
      const c = A.canvas(cell, 168, 'IPM theo tuần của ' + p.ad_name + ' so với nền tuần US', 240, true);
      const { svg, w, h, tip } = c;
      const m = { l: 30, r: 8, t: 10, b: 28 };
      const t0 = s.pts[0].t, t1 = s.pts[s.pts.length - 1].t;
      const x = d3.scaleUtc().domain([t0, new Date(+t1 + 6 * 864e5)]).range([m.l, w - m.r]);
      const y = d3.scaleLinear().domain([0, ymax]).range([h - m.b, m.t]);
      A.yAxis(svg.append('g'), y, m.l, w - m.r, d3.ticks(0, ymax, 4), F.n0);
      const seg = (pts) => { const out = []; let cur = []; pts.forEach((d, i) => { if (i && (d.t - pts[i - 1].t) / 864e5 > 10) { out.push(cur); cur = []; } cur.push(d); }); if (cur.length) out.push(cur); return out; };
      const ln = d3.line().x((d) => x(d.t)).y((d) => y(d.v));
      for (const sg of seg(s.base)) svg.append('path').attr('class', 'ln ink3 thin').attr('d', ln(sg));
      for (const sg of seg(s.pts)) svg.append('path').attr('class', 'ln acc').attr('d', ln(sg));
      svg.append('g').selectAll('circle').data(s.pts).join('circle').attr('class', (d) => 'pt acc' + (d.inst < 10 ? ' hollow' : '')).attr('cx', (d) => x(d.t)).attr('cy', (d) => y(d.v)).attr('r', 3.5);
      svg.append('g').selectAll('path').data(s.pts.filter((d) => d.flag)).join('path').attr('class', 'tri').attr('d', (d) => 'M' + x(d.t) + ' ' + (h - m.b - 1) + ' l-5 9 h10 z');
      const ticks = [s.pts[0], s.pts[s.pts.length - 1]];
      ticks.forEach((d, i) => svg.append('text').attr('class', 'tk').attr('x', i ? w - m.r : m.l).attr('y', h - 8).attr('text-anchor', i ? 'end' : 'start').text(A.d(d.week)));
      svg.append('g').selectAll('rect').data(s.pts).join('rect').attr('class', 'hit').attr('x', (d) => x(d.t) - 8).attr('width', 16).attr('y', m.t).attr('height', h - m.t - m.b)
        .on('pointermove pointerdown', (ev, d) => {
          const b = s.base.find((q) => q.week === d.week);
          tip.show(ev, p.ad_name + ' · tuần ' + A.d(d.week), [['IPM creative', F.n2(d.v)], ['Nền tuần US', b ? F.n2(b.v) : '—'], ['Install trong tuần', F.n0(d.inst)], ['Tỉ trọng Reels', d.reels == null ? '—' : F.pct(d.reels)], ['Đổi cơ cấu placement', d.flag ? 'Có' : 'Không']]);
        }).on('pointerleave', () => tip.hide());
    }
  });

  /* quý 4: 2026 so với 2025 */
  dash.draw('m_yoy', (el) => {
    const y = A.rows('metaYoy');
    if (!y) return A.wait(el);
    const k = el.getAttribute('data-k');
    const r = y[0];
    const fmt = k === 'IPM' ? F.n2 : F.n0;
    const good = k === 'IPM' ? 1 : k === 'creatives' ? 0 : -1;
    const d = r[k + '_d'];
    const mk = (f, text) => M(text, { s: 'metaYoy', f: k + '_' + f, r: 0 });
    const cls = good === 0 || d == null ? 'neu' : d * good > 0 ? 'pos' : 'neg';
    A.put(el, A.h('div', { class: 'kpi-v' }, mk('cur', fmt(r[k + '_cur']))),
      A.h('div', { class: 'kpi-c' }, 'cùng cửa sổ 2025: ', mk('prv', fmt(r[k + '_prv'])), ' ', A.h('span', { class: 'dlt ' + cls }, d == null ? '' : (d > 0 ? '▲ ' : '▼ '), mk('d', F.sgn(d)))));
  });
  dash.draw('t_meta_yoy', (el) => {
    const y = A.rows('metaYoy'), bs = A.rows('metaBandStats');
    if (!y || !bs) return A.wait(el);
    const r = y[0], b = bs[0];
    A.put(el, 'IPM Meta US 01/10–07/11: ', M(F.n2(r.IPM_cur), { s: 'metaYoy', f: 'IPM_cur', r: 0 }), ' so với ', M(F.n2(r.IPM_prv), { s: 'metaYoy', f: 'IPM_prv', r: 0 }), ' cùng cửa sổ 2025 (', M(F.sgn(r.IPM_d), { s: 'metaYoy', f: 'IPM_d', r: 0 }),
      '); IPM 2026 thấp hơn 2025 ở ', M(F.n0(b.down), { s: 'metaBandStats', f: 'down', r: 0 }), '/', M(F.n0(b.n), { s: 'metaBandStats', f: 'n', r: 0 }), ' dải chi.');
  });
  dash.draw('c_meta_yoy', (host) => {
    const bands = A.rows('metaBands');
    if (!bands) return A.wait(host);
    const lab = (r) => ({ 'tất cả': 'Tất cả creative', 'top 1 theo chi': 'Top 1 theo chi', 'top 5 theo chi': 'Top 5 theo chi', 'phần còn lại': 'Phần còn lại' }[r.band] || r.band);
    const both = bands.filter((r) => r.ipm_prv !== null && r.ipm_cur !== null);
    const only = bands.filter((r) => r.ipm_prv === null && r.ipm_cur !== null);
    const mx = d3.max(bands, (r) => Math.max(r.ipm_cur || 0, r.ipm_prv || 0));
    const rows = both.map((r) => ({ label: lab(r), a: r.ipm_prv, b: r.ipm_cur, tip: [lab(r), [['IPM 2025', F.n2(r.ipm_prv) + ' (' + F.n0(r.cre_prv) + ' creative)'], ['IPM 2026', F.n2(r.ipm_cur) + ' (' + F.n0(r.cre_cur) + ' creative)'], ['Đổi', F.sgn(r.d)]]] }));
    if (only.length) {
      rows.push({ group: 'Theo ngày ra mắt (chỉ có ở 2026)' });
      for (const r of only) rows.push({ label: r.band, v: r.ipm_cur, cls: 'acc', tip: [r.band, [['IPM 2026', F.n2(r.ipm_cur)], ['Số creative', F.n0(r.cre_cur)], ['Install', F.n0(r.inst_cur)]]] });
    }
    A.rowPlot(host, rows, { domain: [0, Math.ceil(mx)], fmt: F.n0, aria: 'IPM theo dải chi, Meta US 01/10–07/11, 2026 so với 2025' });
  });
  dash.draw('tb_meta_bands', (tb) => {
    const rows = A.rows('metaBands');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_meta_bands'), { key: (r) => A.keyOf(r.band) });
  });

  /* chi theo thị trường */
  dash.draw('t_meta_mk', (el) => {
    const mk = A.rows('metaMk');
    if (!mk || mk.length < 2) return A.wait(el);
    const a = mk[0], b = mk[1];
    A.put(el, a.market, ' chiếm ', M(F.pct(a.share), { s: 'metaMk', f: 'share', w: W({ market: a.market }) }), ' chi Meta tới 07/11; ', b.market, ' đứng thứ hai với ', M(F.pct(b.share), { s: 'metaMk', f: 'share', w: W({ market: b.market }) }), '.');
  });
  dash.draw('c_meta_mk', (host) => {
    const mk = A.rows('metaMk');
    if (!mk) return A.wait(host);
    const rows = mk.map((r, i) => ({ label: r.market + ' · ' + r.names + ' tên ad', v: r.share, text: F.pct(r.share) + ' · ' + F.mil(r.spend) + ' tr ₫', cls: i === 0 ? 'acc' : 'ink', tip: [r.market, [['Chi', F.mil(r.spend) + ' triệu ₫'], ['Tỉ trọng chi Meta', F.pct(r.share)], ['Số tên ad', F.n0(r.names)], ['Install', F.n0(r.installs)]]] }));
    A.hbars(host, rows, { domain: [0, d3.max(mk, (r) => r.share)], fmt: F.pct0, aria: 'Tỉ trọng chi Meta theo thị trường' });
  });
  dash.draw('tb_meta_mk', (tb) => {
    const rows = A.rows('metaMk');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_meta_mk'), { key: (r) => A.keyOf(r.market) });
  });
})();
