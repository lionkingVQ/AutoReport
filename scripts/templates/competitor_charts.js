/* ===================================================== chart engine (SVG, không thư viện ngoài) */
const NS = "http://www.w3.org/2000/svg";
const mk = (t, a) => { const n = document.createElementNS(NS, t); for (const k in (a || {})) n.setAttribute(k, a[k]); return n; };

/* tooltip dùng chung cho mọi chart trong một khối */
function attachTip(host) {
  let tip = host.querySelector(":scope > .tt");
  if (!tip) { tip = el("div", "tt"); host.appendChild(tip); }
  return {
    show(html, px, py) {
      tip.innerHTML = html;
      tip.classList.add("on");
      const r = host.getBoundingClientRect();
      const w = tip.offsetWidth, h = tip.offsetHeight;
      let x = px + 14, y = py - h - 12;
      if (x + w > r.width - 4) x = px - w - 14;
      if (x < 4) x = 4;
      if (y < 4) y = py + 16;
      tip.style.left = x + "px"; tip.style.top = y + "px";
    },
    hide() { tip.classList.remove("on"); },
  };
}

function niceTicks(min, max, count) {
  if (min === max) { min = Math.min(0, min); max = max || 1; }
  const span = max - min || 1;
  const raw = span / Math.max(1, count);
  const mag = Math.pow(10, Math.floor(Math.log10(raw)));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= raw) || 10 * mag;
  const lo = Math.floor(min / step) * step, hi = Math.ceil(max / step) * step;
  const out = [];
  for (let v = lo; v <= hi + step * .001; v += step) out.push(+v.toFixed(10));
  return out;
}

/* ---------------------------------------------------------------- line chart theo thời gian
   opts: series[{key,label,cssvar,points:[[isoDate, value]]}], events[], spikes[], yFmt, selfKey,
         markLabel(iso) → nhãn ngày, height
*/
function timeLine(host, opts) {
  host.innerHTML = "";
  const tip = attachTip(host);
  const W = 1000, H = opts.height || 340;
  const M = { t: 14, r: 78, b: 30, l: 52 };
  const svg = mk("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": opts.aria || "Biểu đồ theo thời gian" });
  host.appendChild(svg);

  const visible = opts.series.filter((s) => s.visible !== false && s.points.length);
  if (!visible.length) { host.appendChild(el("p", "tiny", "Không có dữ liệu cho lựa chọn này.")); return; }

  const xs = [...new Set(visible.flatMap((s) => s.points.map((p) => p[0])))].sort();
  const t0 = new Date(xs[0]).getTime(), t1 = new Date(xs[xs.length - 1]).getTime();
  const allY = visible.flatMap((s) => s.points.map((p) => p[1])).filter((v) => v != null);
  const yMax = Math.max(...allY, 1), yMin = Math.min(0, ...allY);
  const ticks = niceTicks(yMin, yMax, 4);
  const yLo = ticks[0], yHi = ticks[ticks.length - 1];
  const X = (iso) => M.l + (new Date(iso).getTime() - t0) / Math.max(1, t1 - t0) * (W - M.l - M.r);
  const Y = (v) => H - M.b - (v - yLo) / (yHi - yLo || 1) * (H - M.t - M.b);

  /* dải đột biến (vẽ dưới cùng) */
  (opts.spikes || []).forEach((sp) => {
    const x1 = X(sp.start), x2 = Math.max(X(sp.end), X(sp.start) + 2.5);
    svg.appendChild(mk("rect", { class: "spikeband", x: x1, y: M.t, width: x2 - x1, height: H - M.t - M.b, rx: 2 }));
    svg.appendChild(mk("line", { class: "spikeline", x1: x1, x2: x1, y1: M.t, y2: H - M.b }));
  });

  /* grid + trục y */
  ticks.forEach((v) => {
    svg.appendChild(mk("line", { class: "grid-l", x1: M.l, x2: W - M.r, y1: Y(v), y2: Y(v) }));
    const tx = mk("text", { class: "axis-t", x: M.l - 8, y: Y(v) + 4, "text-anchor": "end" });
    tx.textContent = opts.yFmt ? opts.yFmt(v) : fmtNum(v);
    svg.appendChild(tx);
  });
  svg.appendChild(mk("line", { class: "axis-l", x1: M.l, x2: W - M.r, y1: Y(yLo), y2: Y(yLo) }));

  /* trục x: nhãn theo quý/năm */
  const seenY = new Set();
  xs.forEach((iso) => {
    const d = new Date(iso), m = d.getUTCMonth(), y = d.getUTCFullYear();
    const isJan = m === 0, isJul = m === 6;
    if (!(isJan || isJul)) return;
    const key = y + "-" + m;
    if (seenY.has(key)) return;
    seenY.add(key);
    const x = X(iso);
    svg.appendChild(mk("line", { class: "grid-l", x1: x, x2: x, y1: M.t, y2: H - M.b, opacity: .55 }));
    const tx = mk("text", { class: "axis-t", x: x, y: H - M.b + 16, "text-anchor": "middle" });
    tx.textContent = isJan ? String(y) : "T7";
    svg.appendChild(tx);
  });

  /* mốc sự kiện — gom theo TUẦN, mỗi tuần tối đa 1 mốc để không thành hàng rào */
  const weekKey = (iso) => { const d = new Date(iso); return new Date(d.getTime() - d.getUTCDay() * 864e5).toISOString().slice(0, 10); };
  const evByWeek = new Map();
  (opts.events || []).forEach((e) => {
    if (e.date < xs[0] || e.date > xs[xs.length - 1]) return;
    const k = weekKey(e.date);
    if (!evByWeek.has(k)) evByWeek.set(k, []);
    evByWeek.get(k).push(e);
  });
  const evWeeks = [...evByWeek.entries()].sort((a, b) => a[0] < b[0] ? -1 : 1);
  let lastCountX = -99;
  evWeeks.forEach(([wk, list]) => {
    const x = X(wk);
    const strong = list.some((e) => Object.values(e.effects || {}).some((f) => f.confidence === "verified"));
    svg.appendChild(mk("line", { class: "evtick", x1: x, x2: x, y1: M.t + 6, y2: H - M.b, opacity: strong ? .95 : .4 }));
    svg.appendChild(mk("rect", {
      class: "evglyph", x: x - 3, y: M.t - 3, width: 6, height: 6, rx: 1.5,
      fill: strong ? cssv("--ink") : cssv("--muted"), "fill-opacity": strong ? 1 : .55,
    }));
    if (list.length > 1 && x - lastCountX > 16) {
      const t = mk("text", { class: "axis-t", x: x, y: M.t - 7, "text-anchor": "middle", "font-size": 9 });
      t.textContent = list.length;
      svg.appendChild(t);
      lastCountX = x;
    }
  });

  /* đường */
  const ends = [];
  visible.forEach((s) => {
    const pts = s.points.filter((p) => p[1] != null);
    if (!pts.length) return;
    const d = pts.map((p, i) => `${i ? "L" : "M"}${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join("");
    svg.appendChild(mk("path", {
      class: "serie" + (s.key === opts.selfKey ? " self" : ""), d,
      stroke: cssv(s.cssvar), "stroke-opacity": s.key === opts.selfKey ? 1 : .92,
    }));
    const last = pts[pts.length - 1];
    ends.push({ s, x: X(last[0]), y: Y(last[1]) });
    svg.appendChild(mk("circle", { cx: X(last[0]), cy: Y(last[1]), r: 3.2, fill: cssv(s.cssvar), stroke: cssv("--surface"), "stroke-width": 2 }));
  });
  /* nhãn trực tiếp — đẩy dọc để không chồng nhau */
  if (visible.length <= 7) {
    ends.sort((a, b) => a.y - b.y);
    const MIN = 13;
    for (let i = 1; i < ends.length; i++) {
      if (ends[i].y - ends[i - 1].y < MIN) ends[i].y = ends[i - 1].y + MIN;
    }
    const over = ends.length ? ends[ends.length - 1].y - (H - M.b) : 0;
    if (over > 0) ends.forEach((e) => { e.y -= over; });
    ends.forEach((e) => {
      const tx = mk("text", { class: "dlabel", x: e.x + 9, y: e.y + 4, fill: cssv(e.s.cssvar) });
      tx.textContent = e.s.label;
      svg.appendChild(tx);
    });
  }

  /* crosshair + hover */
  const cross = mk("line", { class: "axis-l", y1: M.t, y2: H - M.b, opacity: 0 });
  svg.appendChild(cross);
  const dots = mk("g", {});
  svg.appendChild(dots);
  const hit = mk("rect", { x: M.l, y: M.t, width: W - M.l - M.r, height: H - M.t - M.b, fill: "transparent" });
  svg.appendChild(hit);

  hit.addEventListener("mousemove", (evt) => {
    const box = svg.getBoundingClientRect();
    const px = (evt.clientX - box.left) / box.width * W;
    let best = xs[0], bd = Infinity;
    xs.forEach((iso) => { const dd = Math.abs(X(iso) - px); if (dd < bd) { bd = dd; best = iso; } });
    const x = X(best);
    cross.setAttribute("x1", x); cross.setAttribute("x2", x); cross.setAttribute("opacity", .6);
    dots.innerHTML = "";
    const rows = [];
    visible.forEach((s) => {
      const p = s.points.find((q) => q[0] === best);
      if (!p || p[1] == null) return;
      dots.appendChild(mk("circle", { cx: x, cy: Y(p[1]), r: 4, fill: cssv(s.cssvar), stroke: cssv("--surface"), "stroke-width": 2 }));
      rows.push([s, p[1]]);
    });
    rows.sort((a, b) => b[1] - a[1]);
    let html = `<div class="tt-h">${opts.markLabel ? opts.markLabel(best) : fmtDate(best)}</div><table>`;
    rows.forEach(([s, v]) => {
      html += `<tr><td><span class="dot" style="background:${cssv(s.cssvar)}"></span> ${esc(s.label)}</td>`
        + `<td class="v">${opts.yFmt ? opts.yFmt(v) : fmtNum(v)}</td></tr>`;
    });
    html += "</table>";
    /* sự kiện trong tuần đó */
    const wEnd = new Date(new Date(best).getTime() + 6 * 864e5).toISOString().slice(0, 10);
    const evs = (opts.events || []).filter((e) => e.date >= best && e.date <= wEnd);
    if (evs.length) {
      html += `<div class="ev">`;
      evs.slice(0, 5).forEach((e) => {
        html += `<div>▪ ${fmtDate(e.date)} · <b>${esc(e.app)}</b> — ${esc(e.type_label)}</div>`;
      });
      if (evs.length > 5) html += `<div class="tiny">+${evs.length - 5} thay đổi khác</div>`;
      html += `</div>`;
    }
    const sp = (opts.spikes || []).find((s2) => best >= s2.start && best <= s2.end);
    if (sp) html += `<div class="ev">⚡ Đột biến ${esc(sp.app || "")} ${esc(sp.metricLabel || "")} ×${sp.ratio} (đỉnh ${fmtDate(sp.peak_date)})</div>`;
    tip.show(html, x / W * host.clientWidth, Y(rows.length ? rows[0][1] : yHi) / H * (host.querySelector("svg").clientHeight || H));
  });
  hit.addEventListener("mouseleave", () => { cross.setAttribute("opacity", 0); dots.innerHTML = ""; tip.hide(); });
}

/* ---------------------------------------------------------------- stacked bars (nguồn install) */
function stackedBars(host, opts) {
  host.innerHTML = "";
  const tip = attachTip(host);
  const W = 1000, H = opts.height || 260;
  const M = { t: 12, r: 12, b: 28, l: 46 };
  const svg = mk("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": opts.aria || "Cột xếp lớp" });
  host.appendChild(svg);
  const cats = opts.categories;
  if (!cats.length) { host.appendChild(el("p", "tiny", "Không có dữ liệu.")); return; }
  const totals = cats.map((_, i) => opts.series.reduce((s, ss) => s + (ss.values[i] || 0), 0));
  const yMax = Math.max(...totals, 1);
  const ticks = niceTicks(0, opts.pct ? 100 : yMax, 4);
  const yHi = opts.pct ? 100 : ticks[ticks.length - 1];
  const bw = Math.min(34, (W - M.l - M.r) / cats.length - 3);
  const X = (i) => M.l + (i + .5) * ((W - M.l - M.r) / cats.length);
  const Y = (v) => H - M.b - v / yHi * (H - M.t - M.b);

  ticks.forEach((v) => {
    if (v > yHi) return;
    svg.appendChild(mk("line", { class: "grid-l", x1: M.l, x2: W - M.r, y1: Y(v), y2: Y(v) }));
    const tx = mk("text", { class: "axis-t", x: M.l - 7, y: Y(v) + 4, "text-anchor": "end" });
    tx.textContent = opts.pct ? v + "%" : fmtNum(v);
    svg.appendChild(tx);
  });
  svg.appendChild(mk("line", { class: "axis-l", x1: M.l, x2: W - M.r, y1: Y(0), y2: Y(0) }));

  cats.forEach((c, i) => {
    if (opts.xLabel && opts.xLabel(c, i) != null) {
      const tx = mk("text", { class: "axis-t", x: X(i), y: H - M.b + 15, "text-anchor": "middle" });
      tx.textContent = opts.xLabel(c, i);
      svg.appendChild(tx);
    }
    let acc = 0;
    const tot = totals[i] || 1;
    opts.series.forEach((s) => {
      const raw = s.values[i] || 0;
      const v = opts.pct ? raw / tot * 100 : raw;
      if (v <= 0) { return; }
      const y0 = Y(acc), y1 = Y(acc + v);
      const h = Math.max(1, y0 - y1 - 2);
      const r = mk("rect", {
        x: X(i) - bw / 2, y: y1, width: bw, height: h, rx: 2,
        fill: cssv(s.cssvar), "shape-rendering": "crispEdges",
      });
      r.addEventListener("mousemove", (evt) => {
        const box = host.getBoundingClientRect();
        tip.show(`<div class="tt-h">${esc(opts.catLabel ? opts.catLabel(c) : c)}</div><table>`
          + opts.series.map((s2) => {
            const rv = s2.values[i] || 0;
            return `<tr><td><span class="dot" style="background:${cssv(s2.cssvar)}"></span> ${esc(s2.label)}</td>`
              + `<td class="v">${opts.pct ? (rv / tot * 100).toFixed(1) + "%" : fmtNum(rv)}</td></tr>`;
          }).join("")
          + `</table><div class="ev">Tổng ${fmtNum(tot)}</div>`,
          evt.clientX - box.left, evt.clientY - box.top);
      });
      r.addEventListener("mouseleave", () => tip.hide());
      svg.appendChild(r);
      acc += v;
    });
  });
}

/* ---------------------------------------------------------------- grouped bars (retention / mùa vụ) */
function groupedBars(host, opts) {
  host.innerHTML = "";
  const tip = attachTip(host);
  const W = 1000, H = opts.height || 250;
  const M = { t: 14, r: 12, b: 30, l: 46 };
  const svg = mk("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": opts.aria || "Cột nhóm" });
  host.appendChild(svg);
  const cats = opts.categories, ser = opts.series.filter((s) => s.visible !== false);
  if (!cats.length || !ser.length) { host.appendChild(el("p", "tiny", "Không có dữ liệu.")); return; }
  const allV = ser.flatMap((s) => s.values).filter((v) => v != null);
  const ticks = niceTicks(0, Math.max(...allV, 1), 4);
  const yHi = ticks[ticks.length - 1];
  const gw = (W - M.l - M.r) / cats.length;
  const bw = Math.max(3, Math.min(26, (gw - 8) / ser.length - 2));
  const Y = (v) => H - M.b - v / yHi * (H - M.t - M.b);

  ticks.forEach((v) => {
    svg.appendChild(mk("line", { class: "grid-l", x1: M.l, x2: W - M.r, y1: Y(v), y2: Y(v) }));
    const tx = mk("text", { class: "axis-t", x: M.l - 7, y: Y(v) + 4, "text-anchor": "end" });
    tx.textContent = opts.yFmt ? opts.yFmt(v) : fmtNum(v);
    svg.appendChild(tx);
  });
  svg.appendChild(mk("line", { class: "axis-l", x1: M.l, x2: W - M.r, y1: Y(0), y2: Y(0) }));

  /* dải nền (vd tháng JLPT) */
  (opts.bands || []).forEach((b) => {
    const x1 = M.l + b.from * gw, x2 = M.l + (b.to + 1) * gw;
    svg.appendChild(mk("rect", { class: "spikeband", x: x1, y: M.t, width: x2 - x1, height: H - M.t - M.b, rx: 2 }));
    if (b.label) {
      const tx = mk("text", { class: "axis-t", x: (x1 + x2) / 2, y: M.t + 11, "text-anchor": "middle" });
      tx.textContent = b.label;
      svg.appendChild(tx);
    }
  });

  cats.forEach((c, i) => {
    const tx = mk("text", { class: "axis-t", x: M.l + (i + .5) * gw, y: H - M.b + 15, "text-anchor": "middle" });
    tx.textContent = opts.xLabel ? opts.xLabel(c, i) : c;
    svg.appendChild(tx);
    const start = M.l + (i + .5) * gw - (ser.length * (bw + 2) - 2) / 2;
    ser.forEach((s, j) => {
      const v = s.values[i];
      if (v == null) return;
      const x = start + j * (bw + 2);
      const r = mk("rect", { x: x, y: Y(v), width: bw, height: Math.max(1, Y(0) - Y(v)), rx: 2, fill: cssv(s.cssvar) });
      r.addEventListener("mousemove", (evt) => {
        const box = host.getBoundingClientRect();
        tip.show(`<div class="tt-h">${esc(opts.catLabel ? opts.catLabel(c) : c)}</div><table><tr>`
          + `<td><span class="dot" style="background:${cssv(s.cssvar)}"></span> ${esc(s.label)}</td>`
          + `<td class="v">${opts.yFmt ? opts.yFmt(v) : fmtNum(v)}</td></tr></table>`,
          evt.clientX - box.left, evt.clientY - box.top);
      });
      r.addEventListener("mouseleave", () => tip.hide());
      svg.appendChild(r);
    });
  });
}

/* ---------------------------------------------------------------- scatter (chân dung hành vi) */
function scatter(host, opts) {
  host.innerHTML = "";
  const tip = attachTip(host);
  const W = 1000, H = opts.height || 360;
  const M = { t: 18, r: 24, b: 44, l: 58 };
  const svg = mk("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": opts.aria || "Biểu đồ phân tán" });
  host.appendChild(svg);
  const pts = opts.points.filter((p) => p.x != null && p.y != null);
  if (!pts.length) { host.appendChild(el("p", "tiny", "Không có dữ liệu.")); return; }
  const xt = niceTicks(0, Math.max(...pts.map((p) => p.x)) * 1.08, 4);
  const yt = niceTicks(0, Math.max(...pts.map((p) => p.y)) * 1.12, 4);
  const xHi = xt[xt.length - 1], yHi = yt[yt.length - 1];
  const X = (v) => M.l + v / xHi * (W - M.l - M.r);
  const Y = (v) => H - M.b - v / yHi * (H - M.t - M.b);

  yt.forEach((v) => {
    svg.appendChild(mk("line", { class: "grid-l", x1: M.l, x2: W - M.r, y1: Y(v), y2: Y(v) }));
    const tx = mk("text", { class: "axis-t", x: M.l - 7, y: Y(v) + 4, "text-anchor": "end" });
    tx.textContent = opts.yFmt ? opts.yFmt(v) : fmtNum(v);
    svg.appendChild(tx);
  });
  xt.forEach((v) => {
    const tx = mk("text", { class: "axis-t", x: X(v), y: H - M.b + 16, "text-anchor": "middle" });
    tx.textContent = opts.xFmt ? opts.xFmt(v) : fmtNum(v);
    svg.appendChild(tx);
    svg.appendChild(mk("line", { class: "grid-l", x1: X(v), x2: X(v), y1: M.t, y2: H - M.b, opacity: .5 }));
  });
  svg.appendChild(mk("line", { class: "axis-l", x1: M.l, x2: W - M.r, y1: Y(0), y2: Y(0) }));
  svg.appendChild(mk("line", { class: "axis-l", x1: M.l, x2: M.l, y1: M.t, y2: H - M.b }));

  /* đường trung vị chia 4 ô */
  const medX = pts.map((p) => p.x).sort((a, b) => a - b)[Math.floor(pts.length / 2)];
  const medY = pts.map((p) => p.y).sort((a, b) => a - b)[Math.floor(pts.length / 2)];
  svg.appendChild(mk("line", { class: "spikeline", x1: X(medX), x2: X(medX), y1: M.t, y2: H - M.b }));
  svg.appendChild(mk("line", { class: "spikeline", x1: M.l, x2: W - M.r, y1: Y(medY), y2: Y(medY) }));

  (opts.quadLabels || []).forEach((q) => {
    const tx = mk("text", { class: "axis-t", x: q.x * (W - M.l - M.r) + M.l, y: q.y * (H - M.t - M.b) + M.t, "text-anchor": q.anchor || "middle", opacity: .85 });
    tx.textContent = q.label;
    svg.appendChild(tx);
  });

  /* xếp nhãn: nếu 2 điểm gần nhau thì đẩy nhãn xuống dưới điểm */
  const placed = [];
  pts.forEach((p) => {
    const isSelf = !!p.self;
    const c = mk("circle", {
      cx: X(p.x), cy: Y(p.y), r: isSelf ? 8 : 6,
      fill: isSelf ? cssv("--s1") : cssv("--ink-2"),
      "fill-opacity": isSelf ? 1 : .55,
      stroke: cssv("--surface"), "stroke-width": 2,
    });
    c.addEventListener("mousemove", (evt) => {
      const box = host.getBoundingClientRect();
      tip.show(`<div class="tt-h">${esc(p.label)}</div><table>`
        + `<tr><td>${esc(opts.xLab)}</td><td class="v">${opts.xFmt ? opts.xFmt(p.x) : fmtNum(p.x)}</td></tr>`
        + `<tr><td>${esc(opts.yLab)}</td><td class="v">${opts.yFmt ? opts.yFmt(p.y) : fmtNum(p.y)}</td></tr>`
        + (p.extra || "") + `</table>`, evt.clientX - box.left, evt.clientY - box.top);
    });
    c.addEventListener("mouseleave", () => tip.hide());
    svg.appendChild(c);
    let lx = X(p.x) + (isSelf ? 12 : 10), ly = Y(p.y) + 4;
    let guard = 0;
    while (placed.some((q) => Math.abs(q.x - lx) < 78 && Math.abs(q.y - ly) < 12) && guard++ < 6) ly += 13;
    placed.push({ x: lx, y: ly });
    const tx = mk("text", { class: "dlabel", x: lx, y: ly, fill: isSelf ? cssv("--s1") : cssv("--ink-2") });
    tx.textContent = p.label;
    svg.appendChild(tx);
  });

  const ax = mk("text", { class: "axis-t", x: (W + M.l - M.r) / 2, y: H - 6, "text-anchor": "middle" });
  ax.textContent = opts.xLab; svg.appendChild(ax);
  const ay = mk("text", { class: "axis-t", x: 12, y: (H - M.b + M.t) / 2, "text-anchor": "middle", transform: `rotate(-90 12 ${(H - M.b + M.t) / 2})` });
  ay.textContent = opts.yLab; svg.appendChild(ay);
}

/* ---------------------------------------------------------------- thanh ngang xếp hạng */
function rankBars(host, opts) {
  host.innerHTML = "";
  const tip = attachTip(host);
  const rows = opts.rows.filter((r) => r.value != null);
  if (!rows.length) { host.appendChild(el("p", "tiny", "Không có dữ liệu.")); return; }
  const W = 1000, rowH = 26, H = rows.length * rowH + 26;
  const M = { t: 6, r: 92, b: 18, l: 108 };
  const svg = mk("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": opts.aria || "Xếp hạng" });
  host.appendChild(svg);
  const maxV = Math.max(...rows.map((r) => r.value), 1);
  const X = (v) => M.l + v / maxV * (W - M.l - M.r);
  rows.forEach((r, i) => {
    const y = M.t + i * rowH;
    const lab = mk("text", { class: "axis-t", x: M.l - 9, y: y + rowH / 2 + 4, "text-anchor": "end", fill: r.self ? cssv("--s1") : cssv("--ink-2") });
    lab.textContent = r.label; svg.appendChild(lab);
    const bar = mk("rect", {
      x: M.l, y: y + 5, width: Math.max(2, X(r.value) - M.l), height: rowH - 12, rx: 3,
      fill: r.self ? cssv("--s1") : cssv("--ink-2"), "fill-opacity": r.self ? 1 : .38,
    });
    bar.addEventListener("mousemove", (evt) => {
      const box = host.getBoundingClientRect();
      tip.show(`<div class="tt-h">${esc(r.label)}</div><table><tr><td>${esc(opts.vLab || "Giá trị")}</td>`
        + `<td class="v">${opts.fmt ? opts.fmt(r.value) : fmtNum(r.value)}</td></tr>${r.extra || ""}</table>`,
        evt.clientX - box.left, evt.clientY - box.top);
    });
    bar.addEventListener("mouseleave", () => tip.hide());
    svg.appendChild(bar);
    const vt = mk("text", { class: "axis-t", x: X(r.value) + 8, y: y + rowH / 2 + 4, fill: cssv("--ink") });
    vt.textContent = opts.fmt ? opts.fmt(r.value) : fmtNum(r.value);
    svg.appendChild(vt);
  });
}
