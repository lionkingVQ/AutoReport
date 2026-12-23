/* draw-lifecycle.js — tab Vòng đời & nhịp creative: nhịp ra creative mới, nền IPM tuần, nhật ký thay đổi cài đặt (T1). */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const parse = d3.utcParse('%Y-%m-%d'), fmt = d3.utcFormat('%Y-%m-%d');
  A.t1 = { limit: 80 };

  /* số creative mới theo tuần */
  dash.draw('t_lc_launch', (el) => {
    const s = A.rows('lcLaunch');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'lcLaunch', f, r: 0 });
    A.put(el, 'Cao nhất ', m('peak_n', F.n0(r.peak_n)), ' creative mới ở tuần ', m('peak_week', A.d(r.peak_week)), '; tuần ', m('last_week', A.d(r.last_week)), ': ', m('last_n', F.n0(r.last_n)), '; tổng ', m('total', F.n0(r.total)), ' creative mới ở ', m('weeks', F.n0(r.weeks)), ' tuần có ra mắt.');
  });
  dash.draw('c_lc_launch', (host) => {
    const lw = A.rows('meta_launches_weekly'), st = A.rows('lcLaunch');
    if (!lw || !st) return A.wait(host);
    const cnt = new Map(lw.map((r) => [r.week, A.num(r.new_creatives) || 0]));
    const keys = lw.map((r) => r.week).sort();
    const weeks = [];
    for (let t = +parse(keys[0]); t <= +parse(keys[keys.length - 1]); t += 7 * 864e5) weeks.push(fmt(new Date(t)));
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 230 : 270, 'Số creative Meta mới theo tuần');
    const { svg, w, h, tip } = c;
    const m = { l: 34, r: 10, t: 22, b: 30 };
    const x = d3.scaleBand().domain(weeks).range([m.l, w - m.r]).padding(0.2);
    const ymax = d3.max(weeks, (k) => cnt.get(k) || 0);
    const y = d3.scaleLinear().domain([0, ymax]).nice(4).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(4), F.n0);
    const bw = Math.min(x.bandwidth(), 16);
    const peak = st[0].peak_week;
    svg.append('g').selectAll('rect').data(weeks).join('rect').attr('class', (k, i) => 'seg ' + (k === peak ? 'seg-acc' : i === 0 ? 'seg-dim' : 'seg-ink1'))
      .attr('x', (k) => x(k) + (x.bandwidth() - bw) / 2).attr('width', bw).attr('y', (k) => y(cnt.get(k) || 0)).attr('height', (k) => Math.max(0, h - m.b - y(cnt.get(k) || 0)));
    let prevM = '';
    weeks.forEach((k) => {
      const mm = k.slice(5, 7);
      if (mm !== prevM) svg.append('text').attr('class', 'tk').attr('x', x(k) + x.bandwidth() / 2).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(k.slice(0, 7)));
      prevM = mm;
    });
    svg.append('text').attr('class', 'tk vl pk').attr('x', x(peak) + x.bandwidth() / 2).attr('y', y(cnt.get(peak)) - 6).attr('text-anchor', 'middle').text(F.n0(cnt.get(peak)));
    svg.append('g').selectAll('rect').data(weeks).join('rect').attr('class', 'hit').attr('x', (k) => x(k) - 1).attr('width', x.bandwidth() + 2).attr('y', m.t - 6).attr('height', h - m.t - m.b + 6)
      .on('pointermove pointerdown', (ev, k) => tip.show(ev, 'Tuần ' + A.dy(k), [['Creative mới', F.n0(cnt.get(k) || 0)]])).on('pointerleave', () => tip.hide());
  });

  /* tỉ trọng chi vào creative mới */
  dash.draw('t_lc_new', (el) => {
    const s = A.rows('lcNew');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'lcNew', f, r: 0 });
    A.put(el, A.moy(r.cur_month), ': ', m('cur_new', F.n0(r.cur_new)), ' tên ad × thị trường mới nhận ', m('cur_share', F.pct(r.cur_share)), ' chi Meta; ', A.moy(r.prv_month), ': ', m('prv_new', F.n0(r.prv_new)), ' tên ad × thị trường mới nhận ', m('prv_share', F.pct(r.prv_share)), ' chi.');
  });
  dash.draw('c_lc_new', (host) => {
    const cm = A.rows('meta_concentration_monthly'), ln = A.rows('lcNew');
    if (!cm || !ln) return A.wait(host);
    const rows = cm.slice().sort((a, b) => (a.month < b.month ? -1 : 1)).map((r) => ({ month: r.month, share: A.num(r.share_spend_new_creatives), nnew: A.num(r.new_creatives), n: A.num(r.n_creatives) }));
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 260 : 290, 'Tỉ trọng chi Meta vào creative mới theo tháng');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: 10, t: 22, b: 52 };
    const x = d3.scaleBand().domain(rows.map((d) => d.month)).range([m.l, w - m.r]).padding(0.25);
    const y = d3.scaleLinear().domain([0, 1]).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, [0, 0.25, 0.5, 0.75, 1], F.pct0);
    const first = rows[0].month, last = rows[rows.length - 1].month, hi = new Set([ln[0].cur_month, ln[0].prv_month]);
    const bw = Math.min(x.bandwidth(), 30);
    svg.append('g').selectAll('rect').data(rows).join('rect').attr('class', (d) => 'seg ' + (hi.has(d.month) ? 'seg-acc' : d.month === first || d.month === last ? 'seg-dim' : 'seg-ink2'))
      .attr('x', (d) => x(d.month) + (x.bandwidth() - bw) / 2).attr('width', bw).attr('y', (d) => y(d.share || 0)).attr('height', (d) => Math.max(0, h - m.b - y(d.share || 0)));
    svg.append('text').attr('class', 'tk').attr('x', m.l - 6).attr('y', h - m.b + 36).attr('text-anchor', 'end').text('mới');
    rows.forEach((d) => {
      const cx = x(d.month) + x.bandwidth() / 2;
      svg.append('text').attr('class', 'tk').attr('x', cx).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(d.month) + (d.month === last ? '*' : ''));
      svg.append('text').attr('class', 'tk').attr('x', cx).attr('y', h - m.b + 36).attr('text-anchor', 'middle').text(F.n0(d.nnew));
      if (hi.has(d.month)) svg.append('text').attr('class', 'tk vl pk').attr('x', cx).attr('y', y(d.share) - 6).attr('text-anchor', 'middle').text(F.pct0(d.share));
    });
    svg.append('g').selectAll('rect').data(rows).join('rect').attr('class', 'hit').attr('x', (d) => x(d.month) - 2).attr('width', x.bandwidth() + 4).attr('y', m.t - 6).attr('height', h - m.t - m.b + 6)
      .on('pointermove pointerdown', (ev, d) => tip.show(ev, A.moy(d.month), [['Chi vào tên ad × thị trường mới', F.pct(d.share)], ['Tên ad × thị trường mới', F.n0(d.nnew)], ['Số tên ad × thị trường có chi', F.n0(d.n)]])).on('pointerleave', () => tip.hide());
  });
  dash.draw('tb_lc_new', (tb) => {
    const rows = A.rows('meta_concentration_monthly');
    if (!rows) return;
    A.fill(tb, rows.slice().sort((a, b) => (a.month < b.month ? -1 : 1)), A.cols('tb_lc_new'), { key: (r) => A.keyOf(r.month) });
  });

  /* nền IPM tuần của Meta US */
  dash.draw('t_lc_base', (el) => {
    const s = A.rows('lcBase');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 'lcBase', f, r: 0 });
    A.put(el, 'Nền IPM tuần Meta US dao động từ ', m('lo', F.n2(r.lo)), ' (tuần ', m('lo_week', A.d(r.lo_week)), ') tới ', m('hi', F.n2(r.hi)), ' (tuần ', m('hi_week', A.d(r.hi_week)), '); tuần cuối ', m('last', F.n2(r.last)), '.');
  });
  dash.draw('c_lc_base', (host) => {
    const bl = A.rows('meta_weekly_baseline');
    if (!bl) return A.wait(host);
    const pts = bl.filter((r) => r.market === 'US' && A.num(r.IPM) !== null).map((r) => ({ t: parse(r.week), v: A.num(r.IPM), week: r.week, n: A.num(r.creatives), inst: A.num(r.installs) })).sort((a, b) => a.t - b.t);
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 250 : 290, 'IPM nền theo tuần của Meta US');
    const { svg, w, h, tip } = c;
    const m = { l: 34, r: 12, t: 20, b: 30 };
    const x = d3.scaleUtc().domain([pts[0].t, new Date(+pts[pts.length - 1].t + 6 * 864e5)]).range([m.l, w - m.r]);
    const y = d3.scaleLinear().domain([0, Math.ceil(d3.max(pts, (d) => d.v))]).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, d3.ticks(0, Math.ceil(d3.max(pts, (d) => d.v)), 5), F.n0);
    const segs = [];
    let cur = [];
    pts.forEach((d, i) => { if (i && (d.t - pts[i - 1].t) / 864e5 > 10) { segs.push(cur); cur = []; } cur.push(d); });
    if (cur.length) segs.push(cur);
    const ln = d3.line().x((d) => x(d.t)).y((d) => y(d.v));
    for (const sg of segs) svg.append('path').attr('class', 'ln acc').attr('d', ln(sg));
    svg.append('g').selectAll('circle').data(pts).join('circle').attr('class', 'pt acc').attr('cx', (d) => x(d.t)).attr('cy', (d) => y(d.v)).attr('r', 3);
    const lo = pts.reduce((a, b) => (b.v < a.v ? b : a)), hi = pts.reduce((a, b) => (b.v > a.v ? b : a));
    for (const d of [lo, hi]) svg.append('text').attr('class', 'tk vl pk').attr('x', x(d.t)).attr('y', y(d.v) + (d === lo ? 16 : -8)).attr('text-anchor', 'middle').text(F.n2(d.v));
    let prevM = '';
    pts.forEach((d) => { const mm = d.week.slice(5, 7); if (mm !== prevM) svg.append('text').attr('class', 'tk').attr('x', x(d.t)).attr('y', h - m.b + 17).attr('text-anchor', 'middle').text(A.mo(d.week.slice(0, 7))); prevM = mm; });
    svg.append('g').selectAll('rect').data(pts).join('rect').attr('class', 'hit').attr('x', (d) => x(d.t) - 6).attr('width', 12).attr('y', m.t - 4).attr('height', h - m.t - m.b + 4)
      .on('pointermove pointerdown', (ev, d) => tip.show(ev, 'Tuần ' + A.dy(d.week), [['IPM nền Meta US', F.n2(d.v)], ['Install trong tuần', F.n0(d.inst)], ['Số creative có chi', F.n0(d.n)]])).on('pointerleave', () => tip.hide());
  });

  /* ───────── T1: thay đổi cài đặt ───────── */
  const FAM = { campaign_on_off: 'on', adset_on_off: 'on', ad_on_off: 'on', budget: 'bud', tcpa_or_bid: 'bud', creative_new_ad: 'cre', creative_change: 'cre', campaign_create: 'new', adset_create: 'new', targeting: 'oth', name_change: 'oth', other: 'oth' };
  const FK = ['on', 'bud', 'cre', 'new', 'oth'];
  const FNAME = { on: 'Bật / tắt', bud: 'Ngân sách và giá thầu', cre: 'Creative (thêm hoặc đổi quảng cáo)', new: 'Tạo campaign / nhóm', oth: 'Đối tượng, đổi tên, khác' };
  const CAT = { campaign_on_off: 'Bật / tắt campaign', adset_on_off: 'Bật / tắt nhóm', ad_on_off: 'Bật / tắt quảng cáo', budget: 'Ngân sách', tcpa_or_bid: 'tCPA / giá thầu', targeting: 'Đối tượng', creative_new_ad: 'Thêm quảng cáo mới', creative_change: 'Đổi creative', campaign_create: 'Tạo campaign', adset_create: 'Tạo nhóm', name_change: 'Đổi tên', other: 'Khác' };
  const SUB = { tat: 'tắt', bat_lai: 'bật lại', xoa: 'xoá', ngan_sach_campaign: 'ngân sách campaign', ngan_sach_chien_dich: 'ngân sách campaign', ngan_sach_nhom_quang_cao: 'ngân sách nhóm', ngan_sach_ad_group: 'ngân sách nhóm', tcpa_muc_tieu: 'tCPA mục tiêu', target_cost_per_result: 'chi phí mục tiêu mỗi kết quả' };

  dash.draw('t_t1_month', (el) => {
    const s = A.rows('t1Stats');
    if (!s) return A.wait(el);
    const r = s[0];
    const m = (f, text) => M(text, { s: 't1Stats', f, r: 0 });
    A.put(el, A.moy(r.peak_month), ' có ', m('peak_n', F.n0(r.peak_n)), ' thay đổi cài đặt ghi nhận (Meta ', m('peak_meta', F.n0(r.peak_meta)), ', TikTok ', m('peak_tiktok', F.n0(r.peak_tiktok)), ', Google ', m('peak_google', F.n0(r.peak_google)), '); cả kỳ ', m('real', F.n0(r.real)), ' thay đổi thật và ', m('initial', F.n0(r.initial)), ' bản ghi khởi tạo hoặc bật lần đầu.');
  });
  dash.draw('c_t1_month', (host) => {
    const tc = A.rows('t1_counts_by_month');
    if (!tc) return A.wait(host);
    host.replaceChildren();
    const months = [...new Set(tc.map((r) => r.month))].sort();
    const srcs = [['meta', 'Meta'], ['tiktok', 'TikTok'], ['google', 'Google']];
    const data = {};
    for (const r of tc) {
      const f = FAM[r.category] || 'oth';
      const a = (data[r.source] = data[r.source] || {});
      const b = (a[r.month] = a[r.month] || {});
      b[f] = (b[f] || 0) + (A.num(r.n_thay_doi_that) || 0);
    }
    let ymax = 1;
    for (const [s] of srcs) for (const mo of months) ymax = Math.max(ymax, FK.reduce((t, k) => t + (((data[s] || {})[mo] || {})[k] || 0), 0));
    const grid = A.h('div', { class: 't1-grid' });
    host.append(grid);
    const cells = srcs.map(([s, name]) => { const cell = A.h('div', { class: 'sm-cell' }, A.h('div', { class: 'sm-cap' }, A.h('span', { class: 'sm-n', text: name }))); grid.append(cell); return cell; });
    for (const [si, [s, name]] of srcs.entries()) {
      const cell = cells[si];
      const c = A.canvas(cell, 150, 'Số thay đổi cài đặt ' + name + ' theo tháng, xếp chồng theo loại', 280, true);
      const { svg, w, h, tip } = c;
      const m = { l: 30, r: 8, t: 8, b: 24 };
      const x = d3.scaleBand().domain(months).range([m.l, w - m.r]).padding(0.25);
      const y = d3.scaleLinear().domain([0, ymax]).nice(3).range([h - m.b, m.t]);
      A.yAxis(svg.append('g'), y, m.l, w - m.r, y.ticks(3), F.n0);
      const rows = months.map((mo) => ({ month: mo, ...Object.fromEntries(FK.map((k) => [k, ((data[s] || {})[mo] || {})[k] || 0])) }));
      const bw = Math.min(x.bandwidth(), 26);
      d3.stack().keys(FK)(rows).forEach((layer, i) => {
        svg.append('g').selectAll('rect').data(layer).join('rect').attr('class', 'seg seg-t1-' + FK[i]).attr('x', (d) => x(d.data.month) + (x.bandwidth() - bw) / 2).attr('width', bw)
          .attr('y', (d) => y(d[1]) + (d[1] > d[0] ? 1 : 0)).attr('height', (d) => Math.max(0, y(d[0]) - y(d[1]) - (d[1] > d[0] ? 2 : 0)));
      });
      months.forEach((mo) => svg.append('text').attr('class', 'tk').attr('x', x(mo) + x.bandwidth() / 2).attr('y', h - 8).attr('text-anchor', 'middle').text(A.mo(mo)));
      svg.append('g').selectAll('rect').data(rows).join('rect').attr('class', 'hit').attr('x', (d) => x(d.month) - 2).attr('width', x.bandwidth() + 4).attr('y', m.t).attr('height', h - m.t - m.b)
        .on('pointermove pointerdown', (ev, d) => tip.show(ev, name + ' · ' + A.moy(d.month), [...FK.map((k) => [FNAME[k], F.n0(d[k])]), ['Tổng', F.n0(FK.reduce((t, k) => t + d[k], 0))]])).on('pointerleave', () => tip.hide());
    }
  });

  const filt = () => ({
    src: (document.getElementById('f-t1-src') || {}).value || '',
    cat: (document.getElementById('f-t1-cat') || {}).value || '',
    imp: (document.getElementById('f-t1-imp') || {}).value || '',
  });
  const matches = (ch, im) => {
    const f = filt();
    let rows = ch.filter((r) => r.is_initial === '0');
    if (f.src) rows = rows.filter((r) => r.source === f.src);
    if (f.cat) rows = rows.filter((r) => r.category === f.cat);
    if (f.imp) rows = rows.filter((r) => im.has(r.event_id));
    return rows.sort((a, b) => (a.time_logged < b.time_logged ? 1 : a.time_logged > b.time_logged ? -1 : 0));
  };

  dash.draw('t_t1_events', (el) => {
    const s = A.rows('t1Stats');
    if (!s) return A.wait(el);
    const r = s[0];
    A.put(el, 'Sự kiện thay đổi cài đặt: ', M(F.n0(r.real), { s: 't1Stats', f: 'real', r: 0 }), ' bản ghi thay đổi thật (đã loại ', M(F.n0(r.initial), { s: 't1Stats', f: 'initial', r: 0 }), ' bản ghi khởi tạo); số 3 ngày trước ↔ sau chỉ là số đo, không kết luận nhân quả.');
  });
  dash.draw('tb_t1_events', (tb) => {
    const ch = A.rows('t1_changes_unified'), imr = A.rows('t1_impact_3d');
    if (!ch || !imr) return;
    const im = new Map(imr.map((r) => [r.event_id, r]));
    const rows = matches(ch, im).slice(0, A.t1.limit);
    if (!rows.length) return A.empty(tb, 11);
    const arrow = (a, b, f) => (a === null && b === null ? '—' : (a === null ? '—' : f(a)) + ' → ' + (b === null ? '—' : f(b)));
    const ACT = (s) => (/^tài khoản chung/.test(s || '') ? 'tài khoản chung của nhóm' : /^tài khoản API/.test(s || '') ? 'tài khoản API' : /^người dùng Google Ads/.test(s || '') ? 'người dùng Google Ads' : s === 'người' ? 'người dùng' : s || '—');
    const cols = A.cols('tb_t1_events', {
      category: (r) => (CAT[r.category] || r.category) + (r.subtype ? ' · ' + (SUB[r.subtype] || String(r.subtype).replace(/_/g, ' ')) : ''),
      oldnew: (r) => (r.old_value ? A.trunc(A.clean(r.old_value), 36) + ' → ' : '') + A.trunc(A.clean(r.new_value), 70),
      /* Mức số đo: sự kiện ở cấp nhóm quảng cáo / quảng cáo dùng số obj_* của chính đối tượng bị đổi; còn lại là số cả campaign. */
      level: (r) => {
        const i = im.get(r.event_id);
        if (!i) return '—';
        const lv = i.obj_level || '';
        const name = !lv ? 'campaign' : /^ad set|^ad group/.test(lv) ? 'nhóm quảng cáo' : /^ad \(/.test(lv) ? 'quảng cáo (Smart+)' : lv;
        const unit = r.source === 'google' ? 'first_open cấp campaign' : r.source === 'tiktok' ? (lv ? 'install cấp ad' : 'install tổng cấp campaign') : '';
        return A.h('span', { class: 'two' }, name, unit ? A.h('small', { text: unit }) : null);
      },
      m3: (r) => {
        const i = im.get(r.event_id);
        if (!i) return '—';
        const o = i.obj_level ? 'obj_' : '';
        const g = (k) => A.num(i[o + k]);
        const gg = r.source === 'google';
        const lines = [
          ['chi/ngày', g('spend_per_day_truoc'), g('spend_per_day_sau'), F.n0, ' ₫'],
          [gg ? 'first_open' : 'install', g('installs_truoc'), g('installs_sau'), F.n0, ''],
          [gg ? '₫/first_open' : 'CPI', g('CPI_truoc'), g('CPI_sau'), F.n0, gg ? '' : ' ₫'],
          [gg ? 'first_open/1.000 impression' : 'IPM', g('IPM_truoc'), g('IPM_sau'), F.n2, ''],
        ];
        return A.h('div', { class: 'm3' }, lines.map(([k, a, b, fm, u]) => A.h('div', { class: 'm3-l' }, A.h('span', { class: 'm3-k', text: k }), ' ', arrow(a, b, fm) + (a === null && b === null ? '' : u))));
      },
      actor: (r) => ACT(r.actor_kind),
      flags: (r) => {
        const i = im.get(r.event_id);
        if (!i) return '—';
        const out = [];
        if (i.chua_du_mau === '1') out.push(A.tag('chưa đủ mẫu', 'warn'));
        if (i.chong_khung === '1') out.push(A.tag('chồng khung ×' + (A.num(i.n_chong_khung) || ''), 'warn'));
        if (i.ten_trung === '1') out.push(A.tag('tên trùng', 'warn'));
        if (i.truoc_launch === '1') out.push(A.tag('trước ngày chi đầu', 'neu'));
        if (i.sau_bi_cat === '1' || i.truoc_bi_cat === '1') out.push(A.tag('khung bị cắt', 'neu'));
        return out.length ? A.h('span', { class: 'tags' }, out) : '—';
      },
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.event_id) });
  });
  dash.draw('t1_count', (el) => {
    const ch = A.rows('t1_changes_unified'), imr = A.rows('t1_impact_3d');
    if (!ch || !imr) return A.wait(el);
    const total = matches(ch, new Map(imr.map((r) => [r.event_id, r]))).length;
    const shown = Math.min(total, A.t1.limit);
    el.textContent = 'Hiển thị ' + F.n0(shown) + ' / ' + F.n0(total) + ' sự kiện khớp bộ lọc, mới nhất trước.';
  });
})();
