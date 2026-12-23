/* draw-content.js — tab Mẫu nội dung: bảng 26 creative, bộ cảnh quay dùng nhiều nơi, đếm nhãn theo nhóm kết quả, đường giữ chân Meta.
   Mô tả, n nhỏ: không gọi là quy luật; không đặt chỉ số của các network cạnh nhau để xếp hạng. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const cls = (g) => (/^cao hơn/.test(g || '') ? 'up' : /^thấp hơn/.test(g || '') ? 'down' : 'flat');
  A.outCls = cls;
  A.outChip = (g) => {
    const c = cls(g);
    return A.h('span', { class: 'chip o-' + c }, A.h('i', { 'aria-hidden': 'true', text: c === 'up' ? '▲' : c === 'down' ? '▼' : '≈' }), A.clean(g || '—'));
  };
  /* Dòng số đo của creative: dấu thập phân kiểu vi-VN; khoảng tin cậy của index sát 1,0 hiện 3 chữ số (đọc lại từ meta_creative_lifetime). */
  A.note = (network, name, note) => {
    let s = String(note || '');
    const lt = A.rows('meta_creative_lifetime');
    if (network === 'Meta' && lt) {
      const i = lt.find((r) => r.market === 'US' && r.ad_name === name);
      if (i) {
        const lo = A.num(i.index_lo95), hi = A.num(i.index_hi95);
        if (lo !== null && hi !== null && (Math.abs(lo - 1) < 0.005 || Math.abs(hi - 1) < 0.005)) s = s.replace(/\[[\d.]+–[\d.]+\]/, '[' + A.ci(lo, hi, '–') + ']');
      }
    }
    /* "first_open/1.000 impr" của Google: giữ dấu chấm ngăn nghìn, viết đủ chữ impression */
    s = s.replace(/first_open\/1[.,]000 impr(?:ession)?/g, 'first_open/1§000 impression');
    return A.dec(A.clean(s)).replace(/§/g, '.');
  };
  const GLOSS = {
    hook_type: { 'pov-scenario': 'POV tình huống', 'visual-satisfying': 'hình dễ chịu', 'problem-pain': 'nêu nỗi đau', 'demo-first': 'demo ngay', 'curiosity-gap': 'gợi tò mò', 'bold-claim': 'tuyên bố mạnh', question: 'câu hỏi' },
    angle: { 'relax-calm': 'thư giãn', 'creative-hobby': 'sở thích sáng tạo', 'feature-demo': 'demo tính năng', 'cute-animals': 'thú dễ thương', 'seasonal-holiday': 'mùa lễ', 'anti-doomscroll': 'bỏ lướt vô tận', 'sleep-routine': 'trước khi ngủ' },
    sound_type: { 'music-only': 'chỉ nhạc', mixed: 'nhạc + tiếng', 'asmr-sfx': 'ASMR / hiệu ứng', voiceover: 'lời thoại', silent: 'không tiếng' },
    text_overlay: { light: 'chữ ít', heavy: 'chữ nhiều', none: 'không chữ' },
  };
  const sel = (id) => (document.getElementById(id) || {}).value || '';
  const grpOf = (r) => r.clip_group || r.key;

  /* câu kết luận của tab */
  dash.draw('ct_banner', (el) => {
    const st = A.rows('ctStats');
    if (!st) return A.wait(el);
    const s = st[0];
    const ms = (f, text) => M(text, { s: 'ctStats', f, r: 0 });
    A.put(el, A.h('b', { class: 'bn-h', text: 'Nhãn nội dung chưa tách được thắng và thua. ' }),
      ms('n', F.n0(s.n)), ' video chỉ có ', ms('clips', F.n0(s.clips)), ' cảnh quay riêng: ', ms('multi_groups', F.n0(s.multi_groups)), ' bộ cảnh quay được dùng ở ', ms('multi_videos', F.n0(s.multi_videos)), ' video, trong đó ', ms('multi_diff', F.n0(s.multi_diff)), ' bộ có nhóm kết quả khác nhau giữa các video. ',
      ms('fmt_main', F.n0(s.fmt_main)), '/', ms('n', F.n0(s.n)), ' video cùng định dạng tay cầm bút trên iPad; ', ms('voice', F.n0(s.voice)), '/', ms('n', F.n0(s.n)), ' video có lời thoại (', s.speech_text, '). Nhãn âm thanh suy từ transcript và phổ âm, chưa nghe trực tiếp. Đây là mô tả trên mẫu nhỏ, không phải quy luật.');
  });

  /* bảng 26 creative, lọc theo network và nhóm kết quả */
  dash.draw('tb_ct', (tb) => {
    const cp = A.rows('content_profiles');
    if (!cp) return;
    const net = sel('f-ct-net'), out = sel('f-ct-out');
    const ORD = { Meta: 0, TikTok: 1, 'Google UAC': 2 }, CO = { up: 0, down: 1, flat: 2 };
    let rows = cp.filter((r) => (!net || r.network === net) && (!out || cls(r.outcome_group) === out));
    rows.sort((a, b) => ((ORD[a.network] ?? 9) - (ORD[b.network] ?? 9)) || (CO[cls(a.outcome_group)] - CO[cls(b.outcome_group)]) || (a.name < b.name ? -1 : 1));
    rows = A.sorted('tb_ct', rows);
    if (!rows.length) return A.empty(tb, 16);
    const cols = A.cols('tb_ct', {
      outcome_group: (r) => A.outChip(r.outcome_group),
      metrics_note: (r) => A.note(r.network, r.name, r.metrics_note),
      clip: (r) => {
        const others = cp.filter((x) => grpOf(x) === grpOf(r) && x.key !== r.key).map((x) => x.key);
        return others.length ? others.join(', ') : '—';
      },
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.network, r.key) });
  });
  dash.draw('ct_count', (el) => {
    const cp = A.rows('content_profiles');
    if (!cp) return A.wait(el);
    const net = sel('f-ct-net'), out = sel('f-ct-out');
    const n = cp.filter((r) => (!net || r.network === net) && (!out || cls(r.outcome_group) === out)).length;
    el.textContent = 'Hiển thị ' + F.n0(n) + ' / ' + F.n0(cp.length) + ' creative theo bộ lọc.';
  });

  /* bộ cảnh quay dùng ở nhiều video */
  dash.draw('t_ct_clips', (el) => {
    const st = A.rows('ctStats');
    if (!st) return A.wait(el);
    const s = st[0];
    const ms = (f, text) => M(text, { s: 'ctStats', f, r: 0 });
    A.put(el, ms('multi_groups', F.n0(s.multi_groups)), ' bộ cảnh quay được dùng ở ', ms('multi_videos', F.n0(s.multi_videos)), ' video; ', ms('multi_diff', F.n0(s.multi_diff)), ' bộ có nhóm kết quả khác nhau giữa các video.');
  });
  dash.draw('tb_ct_clips', (tb) => {
    const rows = A.rows('ctClips');
    if (!rows) return;
    const cols = A.cols('tb_ct_clips', {
      outcome: (r) => A.outChip(r.outcome),
      metrics: (r) => A.note(r.network, r.name, r.metrics),
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.clip, r.key), group: (r) => 'Cảnh quay ' + r.clip });
  });

  /* đếm giá trị nhãn theo nhóm kết quả */
  dash.draw('t_ct_bars', (el) => {
    const t = A.rows('ctTop');
    if (!t) return A.wait(el);
    const r = t[0];
    const m = (f, text) => M(text, { s: 'ctTop', f, r: 0 });
    A.put(el, 'Hook phổ biến nhất «', (GLOSS.hook_type[r.value] || r.value), '» có ', m('n', F.n0(r.n)), '/', m('total', F.n0(r.total)), ' creative: cao hơn ', m('up', F.n0(r.up)), ', thấp hơn ', m('down', F.n0(r.down)), ', ngang hoặc chưa tách ', m('flat', F.n0(r.flat)), '; mỗi giá trị nhãn chỉ có vài creative nên không tách được thắng và thua.');
  });
  dash.draw('c_ct_bars', (host) => {
    const cpat = A.rows('content_patterns');
    if (!cpat) return A.wait(host);
    host.replaceChildren();
    const grid = A.h('div', { class: 'sm-grid' });
    host.append(grid);
    const nn = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const panels = [['hook_type', 'Hook'], ['angle', 'Góc nội dung'], ['sound_type', 'Âm thanh'], ['text_overlay', 'Chữ phủ']].map(([tag, label]) => {
      const by = {};
      for (const r of cpat) {
        if (r.tag !== tag) continue;
        const o = (by[r.value] = by[r.value] || { value: r.value, n: 0, up: 0, down: 0, flat: 0 });
        o.n += nn(r.n); o.up += nn(r.n_above); o.down += nn(r.n_below); o.flat += nn(r.n_unseparated);
      }
      const rows = Object.values(by).sort((a, b) => b.n - a.n);
      const cell = A.h('div', { class: 'sm-cell' }, A.h('div', { class: 'sm-cap' }, A.h('span', { class: 'sm-n', text: label })));
      grid.append(cell);
      return { tag, label, rows, cell };
    });
    for (const { tag, label, rows, cell } of panels) {
      const rowH = 24;
      const c = A.canvas(cell, 8 + rows.length * rowH + 6, 'Số creative theo ' + label + ', tách theo nhóm kết quả', 240, true);
      const { svg, w, tip } = c;
      const gl = (r) => GLOSS[tag][r.value] || r.value;
      let lw = 0;
      for (const r of rows) lw = Math.max(lw, A.tw(svg, A.trunc(gl(r), 20)));
      lw = Math.min(lw + 8, w * 0.42);
      const mx = d3.max(rows, (r) => r.n) || 1;
      const x = d3.scaleLinear().domain([0, mx]).range([lw + 6, w - 30]);
      rows.forEach((r, i) => {
        const y = 8 + i * rowH;
        const g = svg.append('g').attr('class', 'rp-row');
        g.append('rect').attr('class', 'hit').attr('x', 0).attr('y', y).attr('width', w).attr('height', rowH);
        g.append('text').attr('class', 'rl').attr('x', 0).attr('y', y + rowH / 2).attr('dy', '0.32em').text(A.trunc(gl(r), 20));
        let acc = 0;
        for (const [k, cl] of [['up', 'seg-pos'], ['down', 'seg-neg'], ['flat', 'seg-ink4']]) {
          const v = r[k];
          if (!v) continue;
          const x0 = x(acc), x1 = x(acc + v);
          g.append('rect').attr('class', 'seg ' + cl).attr('x', x0).attr('y', y + 4).attr('width', Math.max(2, x1 - x0 - 2)).attr('height', rowH - 8).attr('rx', 2);
          acc += v;
        }
        g.append('text').attr('class', 'tk vl').attr('x', x(acc) + 5).attr('y', y + rowH / 2).attr('dy', '0.32em').text(F.n0(r.n));
        g.on('pointermove pointerdown', (ev) => tip.show(ev, gl(r) + (gl(r) !== r.value ? ' (' + r.value + ')' : ''), [['Cao hơn', F.n0(r.up)], ['Thấp hơn', F.n0(r.down)], ['Ngang hoặc chưa tách', F.n0(r.flat)], ['Tổng creative', F.n0(r.n)]])).on('pointerleave', () => tip.hide());
      });
    }
  });

  /* đường giữ chân của 12 video Meta */
  dash.draw('x_perm', (el) => {
    const s = A.rows('ctSpear');
    if (!s) return A.wait(el);
    A.put(el, M(F.n0(s[0].perms), { s: 'ctSpear', f: 'perms', r: 0 }));
  });
  dash.draw('t_ct_ret', (el) => {
    const s = A.rows('ctSpear');
    if (!s || s.length < 2) return A.wait(el);
    const a = s[0], b = s[1];
    const m = (i, f, text) => M(text, { s: 'ctSpear', f, r: i });
    A.put(el, '% còn lại ở giây ', m(0, 'sec', F.n0(a.sec)), ' từ ', m(0, 'ret_min', F.n0(a.ret_min)), '% tới ', m(0, 'ret_max', F.n0(a.ret_max)), '% ở ', m(0, 'n', F.n0(a.n)), ' video Meta (', m(0, 'clips', F.n0(a.clips)), ' cảnh quay riêng',
      a.dup_names ? ': ' + a.dup_names + ' là cùng một cảnh quay' : '', '). Spearman với index vs nền cùng tuần: giây ', m(0, 'sec', F.n0(a.sec)), ' ρ = ', m(0, 'rho', F.n2(a.rho)), ', p hoán vị = ', m(0, 'p', F.n2(a.p)),
      '; giây ', m(1, 'sec', F.n0(b.sec)), ' ρ = ', m(1, 'rho', F.n2(b.rho)), ', p hoán vị = ', m(1, 'p', F.n2(b.p)), '.');
  });
  dash.draw('c_ct_ret', (host) => {
    const rr = A.rows('ctRet');
    if (!rr) return A.wait(host);
    const narrow = host.clientWidth < 520;
    const c = A.canvas(host, narrow ? 300 : 380, '% lượt phát còn lại theo giây của 12 video Meta');
    const { svg, w, h, tip } = c;
    const m = { l: 40, r: narrow ? 12 : 118, t: 22, b: 36 };
    const maxT = 21;
    const x = d3.scaleLinear().domain([0, maxT]).range([m.l, w - m.r]);
    const y = d3.scaleLinear().domain([0, 100]).range([h - m.b, m.t]);
    A.yAxis(svg.append('g'), y, m.l, w - m.r, [0, 25, 50, 75, 100], (v) => v + '%');
    for (const t of d3.range(0, maxT + 1, narrow ? 5 : 3)) svg.append('text').attr('class', 'tk').attr('x', x(t)).attr('y', h - m.b + 16).attr('text-anchor', 'middle').text(t);
    svg.append('text').attr('class', 'tk').attr('x', (m.l + w - m.r) / 2).attr('y', h - 6).attr('text-anchor', 'middle').text('giây kể từ lúc bắt đầu phát');
    for (const sec of [3, 6]) {
      svg.append('line').attr('class', 'refline').attr('x1', x(sec)).attr('x2', x(sec)).attr('y1', m.t - 4).attr('y2', h - m.b);
      svg.append('text').attr('class', 'tk').attr('x', x(sec)).attr('y', m.t - 8).attr('text-anchor', 'middle').text('giây ' + sec);
    }
    const data = rr.map((r) => {
      let curve = [];
      try { curve = JSON.parse(r.curve); } catch (e) { curve = []; }
      const lim = Math.min(curve.length - 1, Math.floor(r.duration == null ? maxT : r.duration), maxT);
      return { ...r, pts: curve.slice(0, lim + 1).map((v, i) => ({ t: i, v })) };
    });
    const order = { flat: 0, down: 1, up: 2 };
    data.slice().sort((a, b) => order[a.cls] - order[b.cls]).forEach((d) => {
      const k = d.cls === 'up' ? 'ret-up' : d.cls === 'down' ? 'ret-down' : 'ret-flat';
      svg.append('path').attr('class', 'ln ' + k).attr('d', d3.line().x((p) => x(p.t)).y((p) => y(p.v))(d.pts));
      svg.append('circle').attr('class', 'pt ' + k).attr('cx', x(3)).attr('cy', y(d.ret3)).attr('r', 3.5);
      svg.append('circle').attr('class', 'pt ' + k).attr('cx', x(6)).attr('cy', y(d.ret6)).attr('r', 3.5);
    });
    const hi = data.reduce((a, b) => (b.ret3 > a.ret3 ? b : a)), lo = data.reduce((a, b) => (b.ret3 < a.ret3 ? b : a));
    if (!narrow) {
      for (const [d, dy] of [[hi, -4], [lo, 10]]) svg.append('text').attr('class', 'tk vl').attr('x', x(6) + 8).attr('y', y(d.ret6) + dy).text(d.key + ' ' + F.n0(d.ret3) + '% → ' + F.n0(d.ret6) + '%');
    }
    svg.append('g').selectAll('rect').data(d3.range(0, maxT + 1)).join('rect').attr('class', 'hit').attr('x', (t) => x(t) - (x(1) - x(0)) / 2).attr('width', x(1) - x(0)).attr('y', m.t).attr('height', h - m.t - m.b)
      .on('pointermove pointerdown', (ev, t) => {
        const rows = data.map((d) => [d.key + (d.cls === 'up' ? ' ▲' : ''), t < d.pts.length ? F.n0(d.pts[t].v) + '%' : '—']).sort((a, b) => parseFloat(b[1]) - parseFloat(a[1]));
        tip.show(ev, 'Giây ' + t, rows);
      }).on('pointerleave', () => tip.hide());
  });
  dash.draw('tb_ct_ret', (tb) => {
    const rows = A.rows('ctRet');
    if (!rows) return;
    A.fill(tb, rows, A.cols('tb_ct_ret', { outcome: (r) => A.outChip(r.outcome) }), { key: (r) => A.keyOf(r.key) });
  });
})();
