/* core.js — thư viện dùng chung của dashboard: định dạng số, biểu đồ SVG, bảng, tab.
   Không chứa số liệu. Mọi con số hiển thị đến từ dataset hoặc dash.calc (xem calcs.js, t-*.js). */
(function () {
  'use strict';
  const A = (window.AA = window.AA || {});

  /* ───────── đọc dữ liệu ───────── */
  A.rows = (id) => {
    const g = dash.data(id);
    return g.status === 'ok' && Array.isArray(g.data) ? g.data : null;
  };
  A.all = (...ids) => {
    const out = ids.map(A.rows);
    return out.every(Boolean) ? out : null;
  };
  const num = (v) => (v === null || v === undefined || v === '' ? null : Number.isFinite(+v) ? +v : null);
  A.num = num;
  A.sum = (rows, f) => rows.reduce((s, r) => s + (num(typeof f === 'function' ? f(r) : r[f]) || 0), 0);
  A.isTrue = (v) => v === true || v === 'True' || v === 'true' || v === '1' || v === 1;
  A.median = (arr) => {
    const a = arr.filter((v) => v !== null && Number.isFinite(v)).sort((x, y) => x - y);
    if (!a.length) return null;
    const m = a.length >> 1;
    return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2;
  };

  /* ───────── định dạng (vi-VN: chấm ngăn nghìn, phẩy thập phân) ───────── */
  const nfs = {};
  const nf = (d) => nfs[d] || (nfs[d] = new Intl.NumberFormat('vi-VN', { minimumFractionDigits: d, maximumFractionDigits: d }));
  const MINUS = '−';
  const f = {
    n0: (v) => (v == null ? '—' : nf(0).format(Math.round(v))),
    n1: (v) => (v == null ? '—' : nf(1).format(v)),
    n2: (v) => (v == null ? '—' : nf(2).format(v)),
    n3: (v) => (v == null ? '—' : nf(3).format(v)),
    pct: (v) => (v == null ? '—' : nf(1).format(v * 100) + '%'),
    pct0: (v) => (v == null ? '—' : nf(0).format(v * 100) + '%'),
    mil: (v) => (v == null ? '—' : nf(1).format(v / 1e6)),
    sgn: (v) => (v == null ? '—' : (v > 0 ? '+' : v < 0 ? MINUS : '') + nf(1).format(Math.abs(v) * 100) + '%'),
  };
  f.vnd = f.n0;
  f.usd = f.n2;
  A.f = f;
  A.MINUS = MINUS;
  A.d = (iso) => (iso && iso.length >= 10 ? iso.slice(8, 10) + '/' + iso.slice(5, 7) : '—');
  A.dy = (iso) => (iso && iso.length >= 10 ? iso.slice(8, 10) + '/' + iso.slice(5, 7) + '/' + iso.slice(0, 4) : '—');
  A.mo = (ym) => (ym ? 'T' + +ym.slice(5, 7) : '—');
  A.moy = (ym) => (ym ? 'T' + +ym.slice(5, 7) + '/' + ym.slice(0, 4) : '—');
  A.trunc = (s, n) => (s && s.length > n ? s.slice(0, n - 1).trimEnd() + '…' : s || '');
  /* Từ ngữ của dữ liệu gốc được viết lại bằng từ ngữ nghiệp vụ khi hiển thị: install ghi ở cấp ad = "install cấp ad";
     dòng bị loại vì trùng = "loại dòng trùng". Đường dẫn trên máy ghi trong văn bản gốc không hiển thị. */
  A.clean = (s) => (typeof s === 'string'
    ? s.replace(/(không|non)-SKAN/gi, 'cấp ad').replace(/skan_app_install|SKAdNetwork|\bSKAN\b/gi, 'cấp campaign').replace(/khử trùng/gi, 'loại dòng trùng').replace(/\bspine\b/gi, 'file chi tiêu')
        .replace(/\/Users\/[^\s|)]+/g, '[đường dẫn nội bộ]')
    : s);
  /* Số thập phân trong văn bản gốc (dấu chấm) → dấu phẩy kiểu vi-VN; chỉ đổi cặp "số.số". */
  A.dec = (s) => (typeof s === 'string' ? s.replace(/(\d)\.(\d)/g, '$1,$2') : s);
  /* Khoảng tin cậy quanh 1,0: 2 chữ số; 3 chữ số khi một đầu sát 1,0 để không bị làm tròn thành 1,00. */
  A.ci = (lo, hi, sep) => {
    if (lo == null || hi == null) return '—';
    const near = (v) => Math.abs(v - 1) < 0.005 && v !== 1;
    const g = near(lo) || near(hi) ? f.n3 : f.n2;
    return g(lo) + (sep == null ? ' – ' : sep) + g(hi);
  };
  A.enc = (v) => encodeURIComponent(String(v));
  A.where = (o) => Object.entries(o).map(([k, v]) => A.enc(k) + '=' + A.enc(v)).join('&');
  A.keyOf = (...vals) => vals.map((v) => A.enc(v == null ? '' : v)).join(',');

  /* ───────── dựng DOM ───────── */
  A.h = (tag, props, ...kids) => {
    const e = document.createElement(tag);
    if (props) {
      for (const [k, v] of Object.entries(props)) {
        if (v == null || v === false) continue;
        if (k === 'class') e.className = v;
        else if (k === 'text') e.textContent = v;
        else e.setAttribute(k, v === true ? '' : v);
      }
    }
    for (const k of kids.flat()) if (k != null && k !== false) e.append(k.nodeType ? k : document.createTextNode(String(k)));
    return e;
  };
  /* số có đánh dấu nguồn: o = {s: id calc/dataset, f: cột, w: 'cột=giá trị' | r: số thứ tự dòng, d: số đã quy đổi đơn vị} */
  A.m = (text, o) => {
    const b = document.createElement('b');
    b.textContent = text;
    if (o) {
      b.setAttribute('data-source', o.s);
      if (o.f) b.setAttribute('data-field', o.f);
      if (o.w != null) b.setAttribute('data-where', o.w);
      else if (o.r != null) b.setAttribute('data-row', o.r);
      if (o.d) b.setAttribute('data-derived', '');
    }
    return b;
  };
  A.put = (el, ...parts) => el.replaceChildren(...parts.flat().map((p) => (p && p.nodeType ? p : document.createTextNode(String(p)))));
  A.wait = (el) => {
    el.replaceChildren();
    el.textContent = '—';
  };

  /* ───────── bảng ───────── */
  const CHIP = [
    [/^Chắc: cao hơn/, 'up2', '▲'],
    [/^Chắc: thấp hơn/, 'dn2', '▼'],
    [/^Gợi ý: cao hơn/, 'up1', '▲'],
    [/^Gợi ý: thấp hơn/, 'dn1', '▼'],
    [/^≈/, 'eq', '≈'],
    [/^Chưa đủ mẫu/, 'lo', '·'],
    [/^Mẫu quá nhỏ/, 'lo', '·'],
  ];
  A.chip = (label) => {
    if (!label) return document.createTextNode('—');
    const hit = CHIP.find(([re]) => re.test(label));
    const cls = hit ? hit[1] : 'lo';
    return A.h('span', { class: 'chip ' + cls }, A.h('i', { 'aria-hidden': 'true', text: hit ? hit[2] : '·' }), hit && hit[2] === '≈' ? label.replace(/^≈\s*/, '') : label);
  };
  A.tag = (text, cls) => A.h('span', { class: 'tag ' + (cls || ''), text });
  const KIND = {
    txt: (v) => A.clean(v),
    n0: f.n0, n1: f.n1, n2: f.n2, n3: f.n3, vnd: f.n0, usd: f.n2, mil: f.mil, pct: f.pct, pct0: f.pct0,
    date: A.d, dy: A.dy, mo: A.mo, moy: A.moy,
    bool: (v) => (A.isTrue(v) ? 'Có' : '—'),
  };
  const NUMK = new Set(['n0', 'n1', 'n2', 'n3', 'vnd', 'usd', 'mil', 'pct', 'pct0']);
  /* cột: {f: tên cột | hàm(row), k: kiểu, cls, node: hàm(row) → Node} */
  A.cell = (td, col, row) => {
    if (col.node) {
      const n = col.node(row);
      td.append(n && n.nodeType ? n : document.createTextNode(n == null || n === '' ? '—' : String(n)));
    } else {
      const raw = typeof col.f === 'function' ? col.f(row) : row[col.f];
      const k = col.k || 'txt';
      let out;
      if (raw === null || raw === undefined || raw === '') out = null;
      else if (NUMK.has(k)) { const v = num(raw); out = v === null ? null : KIND[k](v); }
      else out = KIND[k](raw);
      if (out === null || out === undefined || out === '') { td.textContent = '—'; td.classList.add('na'); }
      else td.textContent = out;
    }
    if (col.k && NUMK.has(col.k)) td.classList.add('num');
    if (col.cls) td.classList.add(...col.cls.split(' '));
  };
  /* Vẽ thân bảng. o: {key(row) → chuỗi 'a,b' đã mã hoá, cls(row) → lớp dòng, max: số dòng tối đa} */
  A.fill = (tbody, rows, cols, o) => {
    o = o || {};
    tbody.replaceChildren();
    const frag = document.createDocumentFragment();
    const list = o.max ? rows.slice(0, o.max) : rows;
    let lastGroup = null;
    for (const r of list) {
      if (o.group) {
        const g = o.group(r);
        if (g !== lastGroup) {
          lastGroup = g;
          const gtr = document.createElement('tr');
          gtr.className = 'grp';
          const gtd = document.createElement('td');
          gtd.colSpan = cols.length;
          gtd.textContent = g;
          gtr.append(gtd);
          frag.append(gtr);
        }
      }
      const tr = document.createElement('tr');
      if (o.key) tr.setAttribute('data-key', o.key(r));
      if (o.cls) { const c = o.cls(r); if (c) tr.className = c; }
      for (const c of cols) {
        const td = document.createElement('td');
        A.cell(td, c, r);
        tr.append(td);
      }
      frag.append(tr);
    }
    tbody.append(frag);
    return list.length;
  };
  A.empty = (tbody, ncols, text) => {
    tbody.replaceChildren(A.h('tr', null, A.h('td', { colspan: ncols, class: 'na', text: text || 'Không có dòng nào khớp bộ lọc.' })));
  };

  /* sắp xếp bảng: bấm tiêu đề cột (th[data-sort]) → đổi trạng thái rồi vẽ lại bảng */
  A.sortState = {};
  A.sorted = (name, rows, dflt) => {
    const s = A.sortState[name] || dflt;
    if (!s) return rows;
    const get = (r) => { const v = typeof s.f === 'function' ? s.f(r) : r[s.f]; return v; };
    const out = rows.slice();
    out.sort((a, b) => {
      let x = get(a), y = get(b);
      const nx = num(x), ny = num(y);
      if (nx !== null && ny !== null) { x = nx; y = ny; }
      else { x = x == null ? '' : String(x); y = y == null ? '' : String(y); }
      if (x === y) return 0;
      if (x === '' || x === null) return 1;
      if (y === '' || y === null) return -1;
      return (x < y ? -1 : 1) * s.dir;
    });
    return out;
  };
  A.wireSort = () => {
    for (const th of document.querySelectorAll('th[data-sort]')) {
      const table = th.closest('table');
      const body = table && table.querySelector('tbody[data-draw]');
      if (!body) continue;
      const name = body.getAttribute('data-draw');
      const go = () => {
        const cur = A.sortState[name];
        const field = th.getAttribute('data-sort');
        const dir = cur && cur.f === field ? -cur.dir : th.hasAttribute('data-asc') ? 1 : -1;
        A.sortState[name] = { f: field, dir };
        for (const t of table.querySelectorAll('th[data-sort]')) t.setAttribute('aria-sort', t === th ? (dir === 1 ? 'ascending' : 'descending') : 'none');
        dash.draw(name);
      };
      th.tabIndex = 0;
      th.setAttribute('aria-sort', 'none');
      th.addEventListener('click', go);
      th.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    }
  };

  /* ───────── biểu đồ ───────── */
  /* cột của bảng: gắn hàm dựng nút cho các cột node (theo tên cột hoặc theo tên n) */
  A.cols = (name, nodes) => A.T[name].cols.map((c) => ({ f: c.f, k: c.k, cls: c.cls, node: c.node ? (nodes && nodes[c.n || c.f]) || undefined : undefined }));

  A.canvas = (host, h, aria, minW, keep) => {
    if (!keep) host.replaceChildren();
    const w = Math.max(minW || 280, Math.round(host.clientWidth || 640));
    const svg = d3.select(host).append('svg').attr('class', 'aa-svg').attr('viewBox', '0 0 ' + w + ' ' + h)
      .attr('role', 'img').attr('aria-label', aria).style('width', '100%').style('height', 'auto').style('display', 'block');
    return { svg, w, h, host, tip: A.tip(host) };
  };
  A.tip = (host) => {
    const t = document.createElement('div');
    t.className = 'aa-tip';
    t.setAttribute('role', 'tooltip');
    t.hidden = true;
    host.append(t);
    return {
      show(ev, head, rows) {
        t.replaceChildren();
        if (head) t.append(A.h('div', { class: 'aa-tip-h', text: head }));
        for (const r of rows || []) t.append(A.h('div', { class: 'aa-tip-r' }, A.h('span', { class: 'aa-tip-v', text: r[1] }), A.h('span', { class: 'aa-tip-l', text: r[0] })));
        t.hidden = false;
        const hb = host.getBoundingClientRect();
        const tw = t.offsetWidth, th = t.offsetHeight;
        let x = ev.clientX - hb.left + 12, y = ev.clientY - hb.top + 14;
        if (x + tw > hb.width - 2) x = Math.max(2, ev.clientX - hb.left - tw - 12);
        if (x + tw > hb.width - 2) x = Math.max(2, hb.width - tw - 2);
        if (y + th > hb.height) y = Math.max(2, ev.clientY - hb.top - th - 10);
        t.style.left = x + 'px';
        t.style.top = y + 'px';
      },
      hide() { t.hidden = true; },
    };
  };
  A.hover = (sel, tip, build) => {
    sel.on('pointermove pointerdown', (ev, d) => { const b = build(d); tip.show(ev, b[0], b[1]); }).on('pointerleave', () => tip.hide());
    return sel;
  };
  A.tw = (svg, str, cls) => {
    const t = svg.append('text').attr('class', cls || 'tk').text(str);
    const w = t.node().getComputedTextLength();
    t.remove();
    return w || str.length * 6;
  };
  A.ticks = (lo, hi, n) => d3.ticks(lo, hi, n || 5);
  A.yAxis = (g, y, x0, x1, ticks, fmt) => {
    for (const t of ticks) {
      g.append('line').attr('class', 'grid').attr('x1', x0).attr('x2', x1).attr('y1', y(t)).attr('y2', y(t));
      g.append('text').attr('class', 'tk').attr('x', x0 - 6).attr('y', y(t)).attr('dy', '0.32em').attr('text-anchor', 'end').text(fmt(t));
    }
  };

  /* Biểu đồ hàng: forest (điểm + khoảng tin cậy), dot plot, dumbbell.
     rows: [{group} | {label, v, lo, hi, a, b, cls, ring, dim, tip:[head, [[l,v]...]]}], o: {ref, refLabel, domain, fmt, rowH, aria, kind} */
  A.rowPlot = (host, rows, o) => {
    const rowH = o.rowH || 22, groupH = 26, top = 30, bot = 30;
    let hh = top + bot;
    for (const r of rows) hh += r.group !== undefined ? groupH : rowH;
    const c = A.canvas(host, hh, o.aria || 'Biểu đồ');
    const { svg, w, tip } = c;
    const narrow = w < 520;
    let lw = 0;
    for (const r of rows) if (r.label) lw = Math.max(lw, A.tw(svg, A.trunc(r.label, narrow ? 22 : 34)));
    lw = Math.min(lw + 10, w * (narrow ? 0.46 : 0.36));
    const x0 = lw + 8, x1 = w - 14;
    const x = d3.scaleLinear().domain(o.domain).range([x0, x1]);
    const g = svg.append('g');
    const tks = o.ticks || A.ticks(o.domain[0], o.domain[1], narrow ? 4 : 6);
    for (const t of tks) {
      g.append('line').attr('class', 'grid').attr('x1', x(t)).attr('x2', x(t)).attr('y1', top - 6).attr('y2', hh - bot + 6);
      g.append('text').attr('class', 'tk').attr('x', x(t)).attr('y', hh - bot + 20).attr('text-anchor', 'middle').text(o.fmt ? o.fmt(t) : t);
    }
    if (o.ref != null) {
      g.append('line').attr('class', 'refline').attr('x1', x(o.ref)).attr('x2', x(o.ref)).attr('y1', top - 10).attr('y2', hh - bot + 6);
      if (o.refLabel) g.append('text').attr('class', 'tk refl').attr('x', x(o.ref)).attr('y', top - 14).attr('text-anchor', 'middle').text(o.refLabel);
    }
    let y = top;
    for (const r of rows) {
      if (r.group !== undefined) {
        g.append('text').attr('class', 'grp').attr('x', 0).attr('y', y + groupH - 9).text(A.trunc(r.group, narrow ? 40 : 90));
        if (r.sub) g.append('text').attr('class', 'tk').attr('x', w - 14).attr('y', y + groupH - 9).attr('text-anchor', 'end').text(narrow ? '' : r.sub);
        y += groupH;
        continue;
      }
      const cy = y + rowH / 2;
      const row = g.append('g').attr('class', 'rp-row' + (r.dim ? ' dim' : ''));
      row.append('rect').attr('class', 'hit').attr('x', 0).attr('y', y).attr('width', w).attr('height', rowH);
      row.append('line').attr('class', 'rowrule').attr('x1', 0).attr('x2', w).attr('y1', y + rowH).attr('y2', y + rowH);
      if (r.label) row.append('text').attr('class', 'rl').attr('x', 0).attr('y', cy).attr('dy', '0.32em').text(A.trunc(r.label, narrow ? 22 : 34));
      const cl = (v) => Math.max(o.domain[0], Math.min(o.domain[1], v));
      if (r.a != null && r.b != null) {
        row.append('line').attr('class', 'db-line').attr('x1', x(cl(r.a))).attr('x2', x(cl(r.b))).attr('y1', cy).attr('y2', cy);
        row.append('circle').attr('class', 'dot hollow').attr('cx', x(cl(r.a))).attr('cy', cy).attr('r', 5);
        row.append('circle').attr('class', 'dot acc').attr('cx', x(cl(r.b))).attr('cy', cy).attr('r', 5);
      } else {
        if (r.lo != null && r.hi != null) row.append('line').attr('class', 'ci ' + (r.cls || 'mid')).attr('x1', x(cl(r.lo))).attr('x2', x(cl(r.hi))).attr('y1', cy).attr('y2', cy);
        const over = r.v > o.domain[1] || r.v < o.domain[0];
        const dot = row.append('circle').attr('class', 'dot ' + (r.cls || 'mid')).attr('cx', x(cl(r.v))).attr('cy', cy).attr('r', r.r || 5);
        if (r.ring) row.append('circle').attr('class', 'dot-ring').attr('cx', x(cl(r.v))).attr('cy', cy).attr('r', (r.r || 5) + 3);
        if (over) row.append('text').attr('class', 'tk').attr('x', x(cl(r.v)) + (r.v > o.domain[1] ? -9 : 9)).attr('y', cy).attr('dy', '0.32em').attr('text-anchor', r.v > o.domain[1] ? 'end' : 'start').text(r.v > o.domain[1] ? '›' : '‹');
      }
      if (r.tip) row.on('pointermove pointerdown', (ev) => tip.show(ev, r.tip[0], r.tip[1])).on('pointerleave', () => tip.hide());
      y += rowH;
    }
    return c;
  };

  /* Thanh ngang: rows [{label, v, text, cls, tip}], o: {domain:[0,max], aria, fmt} */
  A.hbars = (host, rows, o) => {
    const rowH = 26, top = 8, bot = 26;
    const c = A.canvas(host, top + bot + rows.length * rowH, o.aria || 'Biểu đồ thanh');
    const { svg, w, tip } = c;
    const narrow = w < 520;
    let lw = 0;
    for (const r of rows) lw = Math.max(lw, A.tw(svg, A.trunc(r.label, narrow ? 18 : 28)));
    lw = Math.min(lw + 8, w * 0.4);
    let tw = 0;
    for (const r of rows) if (r.text) tw = Math.max(tw, A.tw(svg, r.text));
    const x0 = lw + 6, x1 = w - tw - 14;
    const x = d3.scaleLinear().domain(o.domain).range([x0, Math.max(x0 + 40, x1)]);
    const tks = A.ticks(o.domain[0], o.domain[1], narrow ? 3 : 5);
    for (const t of tks) {
      svg.append('line').attr('class', 'grid').attr('x1', x(t)).attr('x2', x(t)).attr('y1', top - 2).attr('y2', top + rows.length * rowH + 4);
      svg.append('text').attr('class', 'tk').attr('x', x(t)).attr('y', top + rows.length * rowH + 18).attr('text-anchor', 'middle').text(o.fmt ? o.fmt(t) : t);
    }
    rows.forEach((r, i) => {
      const y = top + i * rowH;
      const g = svg.append('g').attr('class', 'rp-row');
      g.append('rect').attr('class', 'hit').attr('x', 0).attr('y', y).attr('width', w).attr('height', rowH);
      g.append('text').attr('class', 'rl').attr('x', 0).attr('y', y + rowH / 2).attr('dy', '0.32em').text(A.trunc(r.label, narrow ? 18 : 28));
      g.append('rect').attr('class', 'bar ' + (r.cls || 'acc')).attr('x', x0).attr('y', y + 5).attr('width', Math.max(1, x(r.v) - x0)).attr('height', rowH - 10).attr('rx', 3);
      if (r.text) g.append('text').attr('class', 'tk vl').attr('x', x(r.v) + 6).attr('y', y + rowH / 2).attr('dy', '0.32em').text(r.text);
      if (r.tip) g.on('pointermove pointerdown', (ev) => tip.show(ev, r.tip[0], r.tip[1])).on('pointerleave', () => tip.hide());
    });
    return c;
  };

  /* ───────── tab ───────── */
  A.initTabs = () => {
    const tabs = [...document.querySelectorAll('.aa-tab')];
    if (!tabs.length) return;
    const ids = tabs.map((t) => t.getAttribute('data-target'));
    const secs = ids.map((id) => document.getElementById(id));
    const show = (id, push) => {
      tabs.forEach((t) => {
        const on = t.getAttribute('data-target') === id;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
      });
      secs.forEach((s) => { if (s) s.hidden = s.id !== id; });
      if (push) dash.setLink(id);
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(t.getAttribute('data-target'), true));
      t.addEventListener('keydown', (e) => {
        const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) return;
        const n = tabs[(i + d + tabs.length) % tabs.length];
        n.focus();
        show(n.getAttribute('data-target'), true);
      });
    });
    const want = (location.hash || '').slice(1);
    show(ids.includes(want) ? want : ids[0], false);
  };
})();
