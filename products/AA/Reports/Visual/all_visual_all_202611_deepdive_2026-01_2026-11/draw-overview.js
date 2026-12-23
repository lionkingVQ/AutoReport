/* draw-overview.js — tab Tổng quan (và câu dẫn đầu trang). Mọi chữ có số do dữ liệu quyết định được vẽ ở đây. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const NETS = ['Meta', 'TikTok', 'Google UAC', 'AppLovin'];

  /* câu dẫn đầu trang */
  dash.draw('lead', (el) => {
    const nets = A.rows('ovNet'), nm = A.rows('ovNames');
    if (!nets || !nm) return A.wait(el);
    const by = (n) => nets.find((r) => r.network === n);
    const sh = (n) => M(F.pct(by(n).share), { s: 'ovNet', f: 'share', w: W({ network: n }) });
    const n0 = nm[0];
    const all = by('Tất cả');
    A.put(el,
      'Chi campaign install ', M(F.mil(all.spend), { s: 'ovNet', f: 'spend', w: W({ network: 'Tất cả' }), d: true }), ' triệu ₫ qua 4 network: Meta ', sh('Meta'),
      ', TikTok ', sh('TikTok'), ', Google UAC ', sh('Google UAC'), ', AppLovin ', sh('AppLovin'),
      '. TikTok mục tiêu khác (', all.non_objectives, ') ', M(F.mil(all.non_install), { s: 'ovNet', f: 'non_install', w: W({ network: 'Tất cả' }), d: true }), ' triệu ₫ ghi riêng, ngoài tổng. Meta có ', M(F.n0(n0.names), { s: 'ovNames', f: 'names', r: 0 }), ' tên ad; ', M(F.n0(n0.big), { s: 'ovNames', f: 'big', r: 0 }),
      ' tên có chi từ 1 triệu ₫ chiếm ', M(F.pct(n0.big_share), { s: 'ovNames', f: 'big_share', r: 0 }), ' chi Meta.');
  });

  /* dải số theo network */
  dash.draw('k_tile', (el) => {
    const nets = A.rows('ovNet');
    if (!nets) return A.wait(el);
    const k = el.getAttribute('data-k');
    const r = nets.find((x) => x.network === k);
    if (!r) return A.wait(el);
    const mk = (f, text, d) => M(text, { s: 'ovNet', f, w: W({ network: k }), d });
    const val = A.h('div', { class: 'kpi-v' }, mk('spend', F.mil(r.spend), true), A.h('small', { text: ' triệu ₫' }));
    const cmp = A.h('div', { class: 'kpi-c' });
    if (k === 'Tất cả') {
      const fx = A.rows('ovFx');
      A.put(cmp, 'Trong ', mk('months', F.n0(r.months)), ' tháng có chi. AppLovin quy đổi bằng ', fx ? M(F.n2(fx[0].fx), { s: 'ovFx', f: 'fx', r: 0 }) : '—', ' ₫/USD. TikTok mục tiêu khác (', r.non_objectives, '): ', mk('non_install', F.mil(r.non_install), true), ' triệu ₫, ghi riêng, ngoài tổng.');
    } else if (k === 'Meta') {
      A.put(cmp, mk('share', F.pct(r.share)), ' tổng chi · ', mk('months', F.n0(r.months)), ' tháng có chi');
    } else if (k === 'TikTok') {
      A.put(cmp, mk('share', F.pct(r.share)), ' tổng chi · mục tiêu khác (', r.non_objectives, ') ', mk('non_install', F.mil(r.non_install), true), ' triệu ₫ ngoài tổng');
    } else if (k === 'Google UAC') {
      const gs = A.rows('ggStat');
      A.put(cmp, mk('share', F.pct(r.share)), ' tổng chi · chi gần nhất ', gs ? M(A.d(gs[0].last_spend), { s: 'ggStat', f: 'last_spend', r: 0 }) : '—');
    } else {
      const al = A.rows('alSum');
      A.put(cmp, mk('share', F.pct(r.share)), ' tổng chi · từ ', al ? M(A.d(al[0].first_day), { s: 'alSum', f: 'first_day', r: 0 }) : '—', al ? [' · ', M(F.n2(al[0].usd), { s: 'alSum', f: 'usd', r: 0 }), ' USD'] : '');
    }
    A.put(el, val, cmp);
  });

  dash.draw('ov_names', (el) => {
    const nm = A.rows('ovNames');
    if (!nm) return A.wait(el);
    const r = nm[0];
    A.put(el, 'Meta tới ', M(A.d(r.last_date), { s: 'ovNames', f: 'last_date', r: 0 }), ': ', M(F.n0(r.names), { s: 'ovNames', f: 'names', r: 0 }), ' tên ad; ',
      M(F.n0(r.big), { s: 'ovNames', f: 'big', r: 0 }), ' tên có chi từ 1.000.000 ₫ chiếm ', M(F.pct(r.big_share), { s: 'ovNames', f: 'big_share', r: 0 }),
      ' chi; tên đứng đầu «', r.top1, '» chiếm ', M(F.pct(r.top1_share), { s: 'ovNames', f: 'top1_share', r: 0 }), '.');
  });

  dash.draw('x_fx', (el) => {
    const fx = A.rows('ovFx');
    if (!fx) return A.wait(el);
    A.put(el, M(F.n2(fx[0].fx), { s: 'ovFx', f: 'fx', r: 0 }));
  });

  /* chi theo tháng, xếp chồng theo network */
  dash.draw('t_ov_stack', (el) => {
    const pk = A.rows('ovPeak');
    if (!pk) return A.wait(el);
    const p = pk[0];
    A.put(el, 'Chi campaign install cao nhất ở ', A.moy(p.month), ': ', M(F.mil(p.total), { s: 'ovPeak', f: 'total', r: 0, d: true }), ' triệu ₫, ', p.lead_net, ' chiếm ',
      M(F.pct(p.lead_share), { s: 'ovPeak', f: 'lead_share', r: 0 }), ' chi tháng đó; ', A.moy(p.last_month), ' mới tới 10/11: ', M(F.mil(p.last_total), { s: 'ovPeak', f: 'last_total', r: 0, d: true }), ' triệu ₫.');
  });

  dash.draw('c_ov_stack', (host) => {
    const mo = A.rows('ovMonth'), pk = A.rows('ovPeak');
    if (!mo || !pk) return A.wait(host);
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 280 : 330, 'Chi paid theo tháng, xếp chồng theo network');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: narrow ? 8 : 78, t: 26, b: 30 };
    const keys = ['meta', 'tiktok', 'google', 'applovin'];
    const x = d3.scaleBand().domain(mo.map((d) => d.month)).range([m.l, w - m.r]).padding(0.25);
    const y = d3.scaleLinear().domain([0, d3.max(mo, (d) => d.total)]).nice(5).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(5), (v) => F.n0(v / 1e6));
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', m.t - 12).attr('text-anchor', 'end').text('triệu ₫');
    const bw = Math.min(x.bandwidth(), 30);
    const bx = (d) => x(d.data.month) + (x.bandwidth() - bw) / 2;
    d3.stack().keys(keys)(mo).forEach((layer, i) => {
      svg.append('g').selectAll('rect').data(layer).join('rect').attr('class', 'seg seg-' + keys[i])
        .attr('x', bx).attr('width', bw).attr('y', (d) => y(d[1]) + 1).attr('height', (d) => Math.max(0, y(d[0]) - y(d[1]) - 2));
    });
    const peak = pk[0].month, last = mo[mo.length - 1].month;
    mo.forEach((d) => {
      const cx = x(d.month) + x.bandwidth() / 2;
      svg.append('text').attr('class', 'tk').attr('x', cx).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(d.month) + (d.month === last ? '*' : ''));
      if (d.month === peak || d.month === last) svg.append('text').attr('class', 'tk vl' + (d.month === peak ? ' pk' : '')).attr('x', cx).attr('y', y(d.total) - 6).attr('text-anchor', 'middle').text(F.n0(d.total / 1e6));
    });
    if (!narrow) {
      const l = mo[mo.length - 1];
      let acc = 0;
      ['Meta', 'TikTok', 'Google UAC', 'AppLovin'].forEach((nm, i) => {
        const v = l[keys[i]];
        const y0 = y(acc), y1 = y(acc + v);
        acc += v;
        if (y0 - y1 >= 11) svg.append('text').attr('class', 'tk').attr('x', x(l.month) + (x.bandwidth() + bw) / 2 + 6).attr('y', (y0 + y1) / 2).attr('dy', '0.32em').text(nm);
      });
    }
    svg.append('g').selectAll('rect').data(mo).join('rect').attr('class', 'hit').attr('x', (d) => x(d.month) - 2).attr('width', x.bandwidth() + 4).attr('y', m.t - 8).attr('height', h - m.t - m.b + 8)
      .on('pointermove pointerdown', (ev, d) => tip.show(ev, A.moy(d.month), [['Meta', F.mil(d.meta) + ' triệu ₫'], ['TikTok', F.mil(d.tiktok) + ' triệu ₫'], ['Google UAC', F.mil(d.google) + ' triệu ₫'], ['AppLovin', F.mil(d.applovin) + ' triệu ₫'], ['Tổng campaign install', F.mil(d.total) + ' triệu ₫'], ['TikTok mục tiêu khác (ngoài tổng)', F.mil(d.tiktok_other) + ' triệu ₫']]))
      .on('pointerleave', () => tip.hide());
  });

  dash.draw('tb_ov_month', (tb) => {
    const rows = A.rows('ovMonth');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_ov_month'), { key: (r) => A.keyOf(r.month) });
  });

  /* trạng thái campaign */
  dash.draw('t_ov_status', (el) => {
    const st = A.rows('ovStatus');
    if (!st) return A.wait(el);
    const parts = ['Đang chạy ngày 10/11: '];
    st.forEach((r, i) => {
      parts.push(i ? ', ' : '', r.network, ' ', M(F.n0(r.active), { s: 'ovStatus', f: 'active', w: W({ network: r.network }) }));
    });
    parts.push(' campaign.');
    A.put(el, ...parts);
  });
  dash.draw('tb_ov_status', (tb) => {
    const rows = A.rows('ovStatus');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_ov_status'), { key: (r) => A.keyOf(r.network) });
  });

  dash.draw('t_ov_run', (el) => {
    const rw = A.rows('runWide');
    if (!rw) return A.wait(el);
    const r = rw.find((x) => x.dates7) || {};
    const dd = (s) => String(s || '').replace(/(\d{4})-(\d\d)-(\d\d)/g, '$3/$2').replace('..', '–');
    A.put(el, 'Camp đang chạy: chi và install 7 ngày (', M(dd(r.dates7), { s: 'runWide', f: 'dates7', r: rw.indexOf(r) }), ') và 14 ngày (',
      M(dd(r.dates14), { s: 'runWide', f: 'dates14', r: rw.indexOf(r) }), '), mỗi network một khối.');
  });
  const runTable = (name, net) => dash.draw(name, (tb) => {
    const rw = A.rows('runWide');
    if (!rw) return;
    const rows = rw.filter((r) => r.network === net).sort((a, b) => (a.group === 'mốc') - (b.group === 'mốc'));
    if (!rows.length) return A.empty(tb, 10, 'Không có campaign đang chạy ở network này.');
    A.fill(tb, rows, A.cols(name), { key: (r) => A.keyOf(r.network, r.campaign), cls: (r) => (r.group === 'mốc' ? 'ref' : '') });
  });
  runTable('tb_run_meta', 'Meta');
  runTable('tb_run_tiktok', 'TikTok');
  runTable('tb_run_applovin', 'AppLovin');

  /* độ tập trung chi Meta */
  dash.draw('t_ov_conc', (el) => {
    const c = A.rows('ovConc');
    if (!c) return A.wait(el);
    const r = c[0];
    A.put(el, A.moy(r.peak_month), ': ', r.peak_name, ' chiếm ', M(F.pct(r.peak_top1), { s: 'ovConc', f: 'peak_top1', r: 0 }), ' chi Meta (', M(F.n0(r.peak_n), { s: 'ovConc', f: 'peak_n', r: 0 }),
      ' tên ad × thị trường có chi); ', A.moy(r.done_month), ': ', r.done_name, ' chiếm ', M(F.pct(r.done_top1), { s: 'ovConc', f: 'done_top1', r: 0 }), ' (', M(F.n0(r.done_n), { s: 'ovConc', f: 'done_n', r: 0 }), ' tên ad × thị trường).');
  });
  dash.draw('c_ov_conc', (host) => {
    const cm = A.rows('meta_concentration_monthly');
    if (!cm) return A.wait(host);
    const rows = cm.slice().sort((a, b) => (a.month < b.month ? -1 : 1)).map((r) => ({ month: r.month, n: A.num(r.n_creatives), t1: A.num(r.top1_share), t3: A.num(r.top3_share), t5: A.num(r.top5_share), name: r.top1_name }));
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 290 : 330, 'Tỉ trọng chi của top 1, top 3 và top 5 creative Meta theo tháng');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: narrow ? 10 : 56, t: 18, b: 56 };
    const x = d3.scalePoint().domain(rows.map((d) => d.month)).range([m.l + 10, w - m.r - 6]);
    const y = d3.scaleLinear().domain([0, 1]).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, [0, 0.25, 0.5, 0.75, 1], F.pct0);
    const last = rows[rows.length - 1].month;
    const S = [['t5', 'ink3', 'Top 5'], ['t3', 'ink2', 'Top 3'], ['t1', 'acc', 'Top 1']];
    for (const [k, cls, nm] of S) {
      svg.append('path').attr('class', 'ln ' + cls).attr('d', d3.line().x((d) => x(d.month)).y((d) => y(d[k])).defined((d) => d[k] != null)(rows));
      svg.append('g').selectAll('circle').data(rows.filter((d) => d[k] != null)).join('circle').attr('class', 'pt ' + cls).attr('cx', (d) => x(d.month)).attr('cy', (d) => y(d[k])).attr('r', k === 't1' ? 4 : 3);
      if (!narrow) { const d = rows[rows.length - 1]; svg.append('text').attr('class', 'tk').attr('x', x(d.month) + 9).attr('y', y(d[k])).attr('dy', '0.32em').text(nm); }
    }
    const pk = rows.reduce((a, b) => (b.t1 > a.t1 ? b : a), rows[0]);
    svg.append('text').attr('class', 'tk vl pk').attr('x', x(pk.month)).attr('y', y(pk.t1) - 10).attr('text-anchor', 'middle').text(F.pct(pk.t1));
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', h - m.b + 36).attr('text-anchor', 'end').text('n');
    rows.forEach((d) => {
      svg.append('text').attr('class', 'tk').attr('x', x(d.month)).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(d.month) + (d.month === last ? '*' : ''));
      svg.append('text').attr('class', 'tk').attr('x', x(d.month)).attr('y', h - m.b + 36).attr('text-anchor', 'middle').text(F.n0(d.n));
    });
    svg.append('g').selectAll('rect').data(rows).join('rect').attr('class', 'hit').attr('x', (d) => x(d.month) - 14).attr('width', 28).attr('y', m.t - 6).attr('height', h - m.t - m.b + 6)
      .on('pointermove pointerdown', (ev, d) => tip.show(ev, A.moy(d.month), [['Top 1 (' + d.name + ')', F.pct(d.t1)], ['Top 3', F.pct(d.t3)], ['Top 5', F.pct(d.t5)], ['Số tên ad × thị trường có chi', F.n0(d.n)]]))
      .on('pointerleave', () => tip.hide());
  });
  dash.draw('tb_ov_conc', (tb) => {
    const rows = A.rows('meta_concentration_monthly');
    if (!rows) return;
    A.fill(tb, rows.slice().sort((a, b) => (a.month < b.month ? -1 : 1)), A.cols('tb_ov_conc'), { key: (r) => A.keyOf(r.month) });
  });
})();
