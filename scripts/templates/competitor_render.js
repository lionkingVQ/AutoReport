/* ===================================================== render */
document.getElementById("hdr-period").textContent =
  `${fmtDate(DATA.meta.period.start)} – ${fmtDate(DATA.meta.period.end)}`;

/* ---------- hero ---------- */
document.getElementById("hero-h1").textContent = NAR.global.title || "Thay đổi nào đẩy chỉ số nào";
document.getElementById("hero-lede").innerHTML = NAR.global.lede || "";
const heroDl = document.getElementById("hero-dl");
(NAR.global.facts || []).forEach((f) => {
  heroDl.appendChild(el("dt", null, esc(f[0])));
  heroDl.appendChild(el("dd", null, f[1]));
});
document.getElementById("hero-warn").innerHTML =
  `<span class="k">Đọc số này cho đúng</span><span>${NAR.global.caveat || ""}</span>`;

/* ---------- method + reliability ---------- */
const mb = document.getElementById("method-body");
mb.appendChild(el("h3", null, "Cách đo tác động của một thay đổi"));
(NAR.global.method || []).forEach((p) => mb.appendChild(el("p", "small", p)));
const rb = document.getElementById("reliab-body");
rb.appendChild(el("h3", null, "Độ tin cậy & vùng mù"));
const ul = el("div", "stack gap-8");
(NAR.global.reliability || []).forEach((p) => {
  const row = el("div", "note-strip");
  row.innerHTML = `<span class="k">${esc(p[0])}</span><span>${p[1]}</span>`;
  ul.appendChild(row);
});
rb.appendChild(ul);
document.getElementById("foot").innerHTML =
  (NAR.global.footer || []).map((l) => `<div>${l}</div>`).join("");

/* ---------- tabs ---------- */
const tabsEl = document.getElementById("tabs");
const panelsEl = document.getElementById("panels");
const state = {};

MARKETS.forEach((mk, i) => {
  if (!DATA.per_market[mk]) return;
  const b = el("button", "tab");
  b.type = "button";
  b.setAttribute("role", "tab");
  b.setAttribute("aria-selected", i === 0 ? "true" : "false");
  b.dataset.mk = mk;
  const nEv = (DATA.events || []).filter((e) => e.market === mk).length;
  b.innerHTML = `${mk} · ${MK_NAME[mk]}<span class="n">${nEv}</span>`;
  b.addEventListener("click", () => selectMarket(mk));
  tabsEl.appendChild(b);
  const p = el("div", "panel" + (i === 0 ? "" : " hidden"));
  p.id = "panel-" + mk;
  p.setAttribute("role", "tabpanel");
  panelsEl.appendChild(p);
});

function selectMarket(mk) {
  [...tabsEl.children].forEach((t) => t.setAttribute("aria-selected", String(t.dataset.mk === mk)));
  [...panelsEl.children].forEach((p) => p.classList.toggle("hidden", p.id !== "panel-" + mk));
  if (!state[mk]) buildMarket(mk);
  window.scrollTo({ top: 0, behavior: "instant" });
}

/* ===================================================== một thị trường */
function buildMarket(mk) {
  state[mk] = { metric: "units", scale: "real", hidden: new Set(),
                ledger: { kind: "all", conf: "all", app: "all", grp: "all", sort: "net", dir: -1 } };
  const host = document.getElementById("panel-" + mk);
  const nar = (NAR.markets || {})[mk] || {};
  const per = (DATA.per_market[mk] || {}).apps || {};
  const apps = appsOf(mk);
  const cmap = colorMap(mk);
  const events = (DATA.events || []).filter((e) => e.market === mk);

  /* mặc định hiện: Mazii + tối đa 4 app CÙNG THANG ĐO (chênh ≤8× downloads) —
     app quá lớn (vd Duolingo) bị ẩn để đường của mình không bị bẹt; bật lại bằng legend
     hoặc xem ở chế độ "chỉ số tăng trưởng". */
  const selfDl = (per[SELF] || {}).downloads || 0;
  let shownCount = 0;
  apps.forEach((a) => {
    if (a === SELF) { shownCount++; return; }
    const dl = (per[a] || {}).downloads || 0;
    const comparable = selfDl > 0 && dl > 0 && dl <= selfDl * 8 && dl >= selfDl / 8;
    if (comparable && shownCount < 5) { shownCount++; } else { state[mk].hidden.add(a); }
  });
  if (shownCount < 3) { /* thị trường quá nhỏ → hiện thêm cho đủ đường so sánh */
    apps.slice(1, 4).forEach((a) => state[mk].hidden.delete(a));
  }

  host.innerHTML = "";

  /* ---------- 1. kết luận nhanh ---------- */
  const s1 = el("section", "section");
  const w1 = el("div", "wrap stack gap-24");
  const h1 = el("div", "head");
  h1.appendChild(el("h2", null, `${MK_NAME[mk]} — đọc trong 30 giây`));
  h1.appendChild(el("span", "pill", `${apps.length} app · ${events.length} thay đổi store đo được`));
  w1.appendChild(h1);
  const split = el("div", "verdict-split");
  const vcol = el("div", "read stack gap-12");
  if (nar.verdict) {
    vcol.appendChild(el("div", "callout", nar.verdict));
    (nar.verdict_more || []).forEach((p) => vcol.appendChild(el("p", null, p)));
  }
  split.appendChild(vcol);
  const tiles = el("div", "tilegrid");
  (nar.kpis || autoKpis(mk, per, apps)).forEach((k) => {
    const t = el("div", "tile");
    t.innerHTML = `<div class="lab">${esc(k.label)}</div><div class="val num">${k.value}</div>`
      + `<div class="note">${k.note || ""}</div>`;
    tiles.appendChild(t);
  });
  split.appendChild(tiles);
  w1.appendChild(split);
  s1.appendChild(w1);
  host.appendChild(s1);

  /* ---------- 2. trục thời gian: chỉ số + mốc thay đổi + đột biến ---------- */
  const s2 = el("section", "section");
  const w2 = el("div", "wrap stack gap-16");
  const h2 = el("div", "head");
  h2.appendChild(el("h2", null, "Đường chỉ số, mốc thay đổi và đột biến"));
  const ctl = el("div", "ctl");
  ctl.style.marginLeft = "auto";
  const seg = el("select");
  seg.setAttribute("aria-label", "Chọn chỉ số");
  seg.innerHTML =
      `<optgroup label="Chỉ số marketing">`
    + `<option value="units">Downloads</option><option value="dau">DAU</option></optgroup>`
    + `<optgroup label="Chỉ số tiền"><option value="revenue">Doanh thu</option></optgroup>`
    + `<optgroup label="Chỉ số sản phẩm">`
    + `<option value="time_spent">Phút dùng / ngày</option>`
    + `<option value="session_duration">Phút mỗi lần mở</option>`
    + `<option value="session_count">Lần mở / ngày</option>`
    + `<option value="ret_d1">Retention D1 (theo tháng)</option>`
    + `<option value="ret_d7">Retention D7 (theo tháng)</option>`
    + `<option value="ret_d30">Retention D30 (theo tháng)</option></optgroup>`;
  seg.addEventListener("change", () => { state[mk].metric = seg.value; drawTimeline(); });
  ctl.appendChild(seg);
  const seg2 = el("div", "seg");
  [["real", "Số thật"], ["index", "Chỉ số tăng trưởng"]].forEach(([k, lab]) => {
    const b = el("button", null, lab);
    b.type = "button";
    b.setAttribute("aria-pressed", String(k === "real"));
    b.title = k === "index" ? "Mỗi app quy về 100 tại điểm đầu kỳ — so được app khác thang đo trên cùng một trục"
                            : "Giá trị tuyệt đối theo tuần";
    b.addEventListener("click", () => {
      state[mk].scale = k;
      [...seg2.children].forEach((c) => c.setAttribute("aria-pressed", String(c === b)));
      drawTimeline();
    });
    seg2.appendChild(b);
  });
  ctl.appendChild(seg2);
  h2.appendChild(ctl);
  w2.appendChild(h2);

  const legend = el("div", "legend");
  apps.forEach((a) => {
    const b = el("button");
    b.type = "button";
    b.setAttribute("aria-pressed", String(!state[mk].hidden.has(a)));
    b.innerHTML = `<span class="dot" style="background:var(${cmap[a]})"></span>${esc(a)}`
      + (a === SELF ? ' <span class="tiny">(của mình)</span>' : "");
    b.addEventListener("click", () => {
      if (state[mk].hidden.has(a)) state[mk].hidden.delete(a); else state[mk].hidden.add(a);
      b.setAttribute("aria-pressed", String(!state[mk].hidden.has(a)));
      drawTimeline();
    });
    legend.appendChild(b);
  });
  w2.appendChild(legend);

  const cardTl = el("div", "card stack gap-12");
  const tlHost = el("div", "chart");
  cardTl.appendChild(tlHost);
  const tlNote = el("p", "small");
  cardTl.appendChild(tlNote);
  const spikeBox = el("div", "stack gap-8");
  cardTl.appendChild(spikeBox);
  const mkLegend = el("div", "legend tiny");
  mkLegend.innerHTML = `<span><span class="dot" style="background:var(--ink)"></span> mốc thay đổi có tác động đã xác nhận</span>`
    + `<span><span class="dot" style="background:var(--muted)"></span> mốc thay đổi khác</span>`
    + `<span><span class="dot" style="background:var(--band-line)"></span> dải đột biến (≥2× nền 28 ngày)</span>`;
  cardTl.appendChild(mkLegend);
  w2.appendChild(cardTl);
  if (nar.charts && nar.charts.timeline) {
    w2.appendChild(el("div", "read", `<p class="small">${nar.charts.timeline}</p>`));
  }
  s2.appendChild(w2);
  host.appendChild(s2);

  function drawTimeline() {
    const m = state[mk].metric;
    const indexed = state[mk].scale === "index";
    const isMonthly = m.startsWith("ret_");
    const series = apps.map((a) => {
      let pts = isMonthly
        ? Object.entries(((DATA.monthly[mk] || {})[a] || {})[m] || {})
            .map(([mo, v]) => [mo + "-01", v == null ? null : v * 100]).sort()
        : Object.entries(((DATA.weekly[mk] || {})[a] || {})[m] || {}).sort();
      if (indexed && pts.length) {
        /* nền = trung bình 8 tuần đầu có số > 0, tránh chia cho điểm nhiễu */
        const base0 = pts.map((p) => p[1]).filter((v) => v > 0).slice(0, 8);
        const base = base0.length ? base0.reduce((x, y) => x + y, 0) / base0.length : 0;
        pts = base > 0 ? pts.map((p) => [p[0], p[1] == null ? null : p[1] / base * 100]) : [];
      }
      return { key: a, label: a, cssvar: cmap[a], visible: !state[mk].hidden.has(a), points: pts };
    });
    const shown = new Set(series.filter((s) => s.visible).map((s) => s.key));
    const evs = events.filter((e) => shown.has(e.app));
    const sp = [];
    Object.entries(DATA.spikes[mk] || {}).forEach(([app, byMetric]) => {
      if (!shown.has(app)) return;
      (byMetric[m] || []).forEach((e) => sp.push({ ...e, app, metricLabel: METRIC_META[m].label }));
    });
    sp.sort((a, b) => (b.ratio || 0) - (a.ratio || 0));
    const spTop = sp.slice(0, 14);
    timeLine(tlHost, {
      series, selfKey: SELF, events: evs, spikes: (indexed || isMonthly) ? [] : spTop,
      yFmt: indexed ? ((v) => Math.round(v) + "") : METRIC_META[m].fmt, height: 360,
      markLabel: (iso) => (isMonthly ? "Tháng " + iso.slice(0, 7) : "Tuần từ " + fmtDate(iso)),
      aria: `${METRIC_META[m].label} theo tuần tại ${MK_NAME[mk]}`,
    });
    /* bảng đột biến: mỗi dải kèm "trùng với" (gói thay đổi trong ±7 ngày, hoặc mùa vụ) */
    spikeBox.innerHTML = "";
    if (!indexed && !isMonthly && spTop.length) {
      const JLPT_PEAK = { 4: "cao điểm ôn JLPT T7", 5: "cao điểm ôn JLPT T7", 6: "cao điểm ôn JLPT T7",
                          7: "tháng thi JLPT", 9: "cao điểm ôn JLPT T12", 10: "cao điểm ôn JLPT T12",
                          11: "cao điểm ôn JLPT T12", 12: "tháng thi JLPT" };
      const t = el("table", "data");
      t.innerHTML = `<thead><tr><th>App</th><th>Khoảng</th><th style="text-align:right">Đỉnh</th>`
        + `<th style="text-align:right">So nền</th><th>Trùng với</th></tr></thead><tbody>`
        + spTop.slice(0, 8).map((sp) => {
          const near = events.filter((e) => e.app === sp.app
            && Math.abs((new Date(e.date) - new Date(sp.peak_date)) / 864e5) <= 7);
          const mo = +sp.peak_date.slice(5, 7);
          const bits = [];
          if (near.length) bits.push(near.map((e) => `${esc(e.type_label)} (${fmtDate(e.date)})`).join("; "));
          if (JLPT_PEAK[mo]) bits.push(JLPT_PEAK[mo]);
          return `<tr class="${sp.app === SELF ? "selfrow" : ""}">`
            + `<td class="app"><span class="dot" style="background:var(${cmap[sp.app] || "--muted"})"></span> ${esc(sp.app)}</td>`
            + `<td class="n">${fmtDate(sp.start)}${sp.end !== sp.start ? " → " + fmtDate(sp.end) : ""}</td>`
            + `<td class="n">${METRIC_META[m].fmt(sp.peak_value)}</td>`
            + `<td class="n">×${sp.ratio}</td>`
            + `<td>${bits.length ? bits.join(" · ") : '<span class="tiny">chưa giải thích được — cần soi thêm</span>'}</td></tr>`;
        }).join("") + `</tbody>`;
      const wrap = el("div", "tbl-wrap");
      wrap.appendChild(t);
      const h = el("div", "head");
      h.style.marginBottom = "0";
      h.appendChild(el("h3", null, `Đột biến ${METRIC_META[m].label} — và trùng với cái gì`));
      spikeBox.appendChild(h);
      spikeBox.appendChild(wrap);
      spikeBox.appendChild(el("p", "tiny", "“Đỉnh” là giá trị ngày cao nhất trong dải; “so nền” = đỉnh chia mức nền 28 ngày liền trước. "
        + "Cột “trùng với” chỉ nêu sự trùng thời điểm, chưa phải nhân quả — muốn kết luận thì xem mức tin cậy ở sổ tác động."));
    }
    const nEv = evs.length, nSp = (indexed || isMonthly) ? 0 : spTop.length;
    const hiddenBig = apps.filter((a) => state[mk].hidden.has(a) && ((per[a] || {}).downloads || 0) > ((per[SELF] || {}).downloads || 0) * 8);
    tlNote.innerHTML = (indexed
        ? `Mỗi app quy về <b>100</b> ở đầu kỳ (nền = trung bình 8 tuần đầu) — đọc được tốc độ tăng của app khác thang đo trên cùng một trục. `
        : isMonthly
        ? `Retention chỉ có độ phân giải <b>tháng</b> nên đường này vẽ theo tháng và không có dải đột biến. `
        : `Chuỗi theo tuần (downloads/doanh thu = tổng tuần; DAU và các chỉ số dùng app = trung bình tuần). `)
      + `Đang hiện <b>${shown.size}</b> app, <b>${nEv}</b> tuần có thay đổi store`
      + (indexed ? "" : `, <b>${nSp}</b> dải đột biến của ${METRIC_META[m].label}`) + `. `
      + `Trỏ vào biểu đồ để xem số từng app và thay đổi trong tuần đó.`
      + (hiddenBig.length && !indexed ? ` <span class="tiny">${hiddenBig.join(", ")} đang ẩn vì lớn hơn ${SELF} trên 8 lần — bật ở legend hoặc chuyển sang chỉ số tăng trưởng.</span>` : "");
  }
  drawTimeline();

  /* ---------- 3. sổ tác động ---------- */
  const s3 = el("section", "section");
  const w3 = el("div", "wrap stack gap-16");
  const h3 = el("div", "head");
  h3.appendChild(el("h2", null, "Sổ tác động — thay đổi nào đẩy chỉ số nào"));
  h3.appendChild(el("span", "grow"));
  const f = el("div", "ctl");
  const selKind = el("select");
  selKind.innerHTML = `<option value="all">Mọi loại thay đổi</option>`
    + Object.entries(KIND_LABEL).map(([k, v]) => `<option value="${k}">${v}</option>`).join("");
  const selConf = el("select");
  selConf.innerHTML = `<option value="all">Mọi mức tin cậy</option>`
    + `<option value="verified">🟢 Đã xác nhận</option><option value="likely">🟡 Có khả năng</option>`;
  const selApp = el("select");
  selApp.innerHTML = `<option value="all">Mọi app</option>` + apps.map((a) => `<option value="${esc(a)}">${esc(a)}</option>`).join("");
  const selGrp = el("select");
  selGrp.innerHTML = `<option value="all">Mọi chỉ số</option>`
    + Object.entries(METRIC_GROUP_LABEL).map(([k, v]) => `<option value="${k}">${v}</option>`).join("");
  [selKind, selConf, selApp, selGrp].forEach((s) => {
    s.addEventListener("change", () => {
      state[mk].ledger.kind = selKind.value;
      state[mk].ledger.conf = selConf.value;
      state[mk].ledger.app = selApp.value;
      state[mk].ledger.grp = selGrp.value;
      drawLedger();
    });
    f.appendChild(s);
  });
  h3.appendChild(f);
  w3.appendChild(h3);
  /* playbook: loại thay đổi nào lặp lại vẫn cho tác động cùng chiều */
  const pats = ((DATA.patterns || {})[mk] || []).filter((x) => x.n >= 4).slice(0, 12);
  if (pats.length) {
    const cardP = el("div", "card stack gap-12");
    const hp = el("header");
    hp.appendChild(el("h3", null, "Playbook — loại thay đổi nào làm nhiều lần vẫn có tác động"));
    cardP.appendChild(hp);
    const twp = el("div", "tbl-wrap");
    const tp = el("table", "data");
    tp.innerHTML = `<thead><tr><th>Loại thay đổi</th><th>Nhóm</th><th>Chỉ số</th>`
      + `<th style="text-align:right">Số lần đo</th><th style="text-align:right">Có tín hiệu</th>`
      + `<th style="text-align:right">Tác động thuần (trung vị)</th><th style="text-align:right">Khoảng 25–75%</th>`
      + `<th style="text-align:right">Tỷ lệ dương</th></tr></thead><tbody>`
      + pats.map((x) => {
        const cls = x.median_net7 > 0 ? "up" : "down";
        return `<tr><td>${esc(x.type_label)}`
          + (x.directional ? ` <span class="pill verified">có hướng</span>`
             : ` <span class="pill assumption">không hướng</span>`) + `</td>`
          + `<td><span class="pill ${x.kind}">${KIND_LABEL[x.kind] || x.kind}</span></td>`
          + `<td>${(METRIC_META[x.metric] || {}).label || x.metric}`
          + `<div class="tiny">${METRIC_GROUP_LABEL[(METRIC_META[x.metric] || {}).group] || ""}</div></td>`
          + `<td class="n">${x.n}</td><td class="n">${x.n_signal}</td>`
          + `<td class="n"><span class="delta ${cls}">${fmtPct(x.median_net7)}</span></td>`
          + `<td class="n tiny">${fmtPct(x.p25)} → ${fmtPct(x.p75)}</td>`
          + `<td class="n">${x.share_positive}%</td></tr>`;
      }).join("") + `</tbody>`;
    twp.appendChild(tp);
    cardP.appendChild(twp);
    cardP.appendChild(el("p", "tiny", "Đọc từ trên xuống: hàng gắn <b>“có hướng”</b> là loại thay đổi mà khi lặp lại "
      + "vẫn nghiêng về một phía (lệch ≥12 điểm so với 50/50, đo ≥6 lần) — đây là thứ đáng copy. "
      + "Hàng <b>“không hướng”</b> tỷ lệ dương xấp xỉ 50%: làm hay không làm cũng vậy, đừng gán công cho nó. "));
    cardP.appendChild(el("p", "tiny", "Gom mọi gói thay đổi trong 3,5 năm theo cặp (loại thay đổi × chỉ số). "
      + "“Có tín hiệu” = số lần đạt mức 🟢 hoặc 🟡. “Tỷ lệ dương” = bao nhiêu phần trăm số lần đo có tác động thuần > 0 — "
      + "gần 50% nghĩa là loại thay đổi đó không có hướng rõ ràng, làm hay không làm cũng vậy. "
      + "Chỉ hiện cặp đo được từ 4 lần trở lên."));
    if (nar.charts && nar.charts.playbook) cardP.appendChild(el("p", "small", nar.charts.playbook));
    w3.appendChild(cardP);
  }

  const cardL = el("div", "card stack gap-12");
  const ledgerHost = el("div", "tbl-wrap");
  cardL.appendChild(ledgerHost);
  const ledgerNote = el("p", "tiny");
  cardL.appendChild(ledgerNote);
  w3.appendChild(cardL);
  if (nar.charts && nar.charts.ledger) w3.appendChild(el("div", "read", `<p class="small">${nar.charts.ledger}</p>`));
  s3.appendChild(w3);
  host.appendChild(s3);

  function ledgerRows() {
    const L = state[mk].ledger;
    const out = [];
    events.forEach((e) => {
      if (L.kind !== "all" && e.kind !== L.kind) return;
      if (L.app !== "all" && e.app !== L.app) return;
      Object.entries(e.effects || {}).forEach(([metric, ef]) => {
        if (ef.net7_pct == null) return;
        if (L.conf !== "all" && ef.confidence !== L.conf) return;
        if (L.grp && L.grp !== "all" && (METRIC_META[metric] || {}).group !== L.grp) return;
        if (L.conf === "all" && ef.confidence === "assumption" && Math.abs(ef.net7_pct) < 15) return;
        out.push({ e, metric, ef });
      });
    });
    const key = { net: (r) => Math.abs(r.ef.net7_pct), date: (r) => r.e.date, app: (r) => r.e.app };
    out.sort((a, b) => {
      const ka = key[L.sort](a), kb = key[L.sort](b);
      return (ka > kb ? 1 : ka < kb ? -1 : 0) * L.dir;
    });
    return out;
  }

  function drawLedger() {
    const rows = ledgerRows();
    const t = el("table", "data");
    const cols = [
      ["date", "Ngày"], ["app", "App"], ["type", "Gói thay đổi"], ["kind", "Nhóm"],
      ["metric", "Chỉ số"], ["pre", "Nền"], ["d7", "Δ 7n"], ["ctrl", "Đối chứng"],
      ["net", "Thuần 7n"], ["d28", "Thuần 28n"], ["conf", "Tin cậy"],
    ];
    const thead = el("thead");
    const tr = el("tr");
    cols.forEach(([k, lab]) => {
      const th = el("th", ["date", "app", "net"].includes(k) ? "sortable" : null, esc(lab));
      if (["date", "app", "net"].includes(k)) {
        th.addEventListener("click", () => {
          const L = state[mk].ledger;
          if (L.sort === k) L.dir *= -1; else { L.sort = k; L.dir = k === "net" ? -1 : -1; }
          drawLedger();
        });
      }
      if (["pre", "d7", "ctrl", "net", "d28"].includes(k)) th.style.textAlign = "right";
      tr.appendChild(th);
    });
    thead.appendChild(tr);
    t.appendChild(thead);
    const tb = el("tbody");
    rows.slice(0, 220).forEach(({ e, metric, ef }) => {
      const r = el("tr", e.app === SELF ? "selfrow" : null);
      const netCls = ef.net7_pct > 0 ? "up" : "down";
      const span = e.date_end && e.date_end !== e.date ? ` → ${fmtDate(e.date_end)}` : "";
      const nch = (e.n_changes || 1) > 1 ? `<span class="tiny"> · gói ${e.n_changes} thay đổi</span>` : "";
      const what = (e.summary ? `<div class="tiny">${esc(e.summary.slice(0, 180))}</div>` : "")
        + (span ? `<div class="tiny">kéo dài đến ${fmtDate(e.date_end)}</div>` : "");
      const why = ef.confidence === "assumption"
        ? (e.confounded ? "trùng sự kiện khác trong cửa sổ đo → không tách được công"
           : ef.n_control < 3 ? "nhóm đối chứng quá mỏng (<3 app)"
           : Math.abs(ef.net7_pct) < 10 ? "tác động thuần dưới ngưỡng 10%" : "chưa lặp lại")
        : ef.confidence === "likely" ? "đủ ngưỡng nhưng chỉ quan sát 1 lần"
        : `lặp lại ${ef.repeats || 2} lần, cùng chiều ở 7 và 28 ngày`;
      r.innerHTML = `<td class="n">${fmtDate(e.date)}</td>`
        + `<td class="app"><span class="dot" style="background:var(${cmap[e.app] || "--muted"})"></span> ${esc(e.app)}`
        + (e.confounded ? ' <span class="tiny">· trùng</span>' : "") + `</td>`
        + `<td class="what">${esc(e.type_label)}${nch}${what}</td>`
        + `<td><span class="pill ${e.kind}">${KIND_LABEL[e.kind] || e.kind}</span></td>`
        + `<td>${METRIC_META[metric].label}`
        + `<div class="tiny">${METRIC_GROUP_LABEL[(METRIC_META[metric] || {}).group] || ""}`
        + (ef.resolution === "month" ? " · đo theo tháng" : "") + `</div></td>`
        + `<td class="n">${METRIC_META[metric].fmt(ef.pre)}</td>`
        + `<td class="n">${fmtPct(ef.delta7_pct)}</td>`
        + `<td class="n">${fmtPct(ef.control7_pct)} <span class="tiny">n=${ef.n_control}</span></td>`
        + `<td class="n"><span class="delta ${netCls}">${fmtPct(ef.net7_pct)}</span></td>`
        + `<td class="n">${fmtPct(ef.net28_pct)}</td>`
        + `<td><span class="pill ${ef.confidence}" title="${esc(why)}">${CONF_LABEL[ef.confidence]}</span>`
        + `<div class="tiny">${esc(why)}</div></td>`;
      tb.appendChild(r);
    });
    t.appendChild(tb);
    ledgerHost.innerHTML = "";
    ledgerHost.appendChild(t);
    const nv = rows.filter((r) => r.ef.confidence === "verified").length;
    ledgerNote.innerHTML = `${rows.length} dòng (hiện tối đa 220). Mỗi dòng là một <b>gói thay đổi</b> — `
      + `các thay đổi của cùng app cách nhau ≤5 ngày được gộp lại, vì store thường ship bản cập nhật, `
      + `ảnh screenshot và mô tả cùng lúc nên đo riêng lẻ sẽ không tách được công. `
      + `🟢 ${nv} dòng đạt mức xác nhận: `
      + `tác động thuần ≥10%, cùng chiều ở cả 7 và 28 ngày, không trùng sự kiện khác, và lặp lại ≥2 lần. `
      + `“Tác động thuần” = mức đổi của app trừ mức đổi trung vị của nhóm đối chứng cùng thị trường (khử mùa vụ và nhiễu chung).`;
  }
  drawLedger();

  /* ---------- 4. giữ người + chân dung hành vi ---------- */
  const s4 = el("section", "section");
  const w4 = el("div", "wrap stack gap-16");
  w4.appendChild((() => { const h = el("div", "head"); h.appendChild(el("h2", null, "Giữ người và mức độ dính")); return h; })());
  const g4 = el("div", "grid2");

  const cRet = el("div", "card stack gap-12");
  cRet.appendChild(el("h3", null, "Retention D1 / D7 / D30"));
  const retHost = el("div", "chart");
  cRet.appendChild(retHost);
  const retLegend = el("div", "legend");
  cRet.appendChild(retLegend);
  if (nar.charts && nar.charts.retention) cRet.appendChild(el("p", "small", nar.charts.retention));
  g4.appendChild(cRet);

  const cArc = el("div", "card stack gap-12");
  cArc.appendChild(el("h3", null, "Chân dung hành vi: số lần mở/ngày × thời lượng mỗi lần"));
  const arcHost = el("div", "chart");
  cArc.appendChild(arcHost);
  if (nar.charts && nar.charts.archetype) cArc.appendChild(el("p", "small", nar.charts.archetype));
  g4.appendChild(cArc);
  w4.appendChild(g4);
  s4.appendChild(w4);
  host.appendChild(s4);

  const retApps = apps.filter((a) => per[a] && per[a].retention && per[a].retention.d1 != null).slice(0, 8);
  groupedBars(retHost, {
    categories: ["d1", "d7", "d30"],
    xLabel: (c) => ({ d1: "D1", d7: "D7", d30: "D30" }[c]),
    catLabel: (c) => ({ d1: "Retention D1", d7: "Retention D7", d30: "Retention D30" }[c]),
    series: retApps.map((a) => ({
      label: a, cssvar: cmap[a],
      values: ["d1", "d7", "d30"].map((k) => per[a].retention[k]),
    })),
    yFmt: (v) => v.toFixed(0) + "%", height: 260,
    aria: `Retention D1 D7 D30 tại ${MK_NAME[mk]}`,
  });
  retLegend.innerHTML = retApps.map((a) =>
    `<span style="font-size:12.5px;color:var(--ink-2)"><span class="dot" style="background:var(${cmap[a]})"></span> ${esc(a)}</span>`).join("");

  scatter(arcHost, {
    points: apps.filter((a) => per[a] && per[a].usage_min && per[a].usage_min.sessions_per_day != null)
      .map((a) => ({
        x: per[a].usage_min.sessions_per_day, y: per[a].usage_min.per_session,
        label: a, self: a === SELF,
        extra: `<tr><td>Phút/ngày</td><td class="v">${per[a].usage_min.per_day ?? "—"}</td></tr>`
          + `<tr><td>Retention D7</td><td class="v">${per[a].retention.d7 != null ? per[a].retention.d7 + "%" : "—"}</td></tr>`,
      })),
    xLab: "Số lần mở app / user / ngày", yLab: "Phút mỗi lần mở",
    xFmt: (v) => v.toFixed(1), yFmt: (v) => v.toFixed(1) + "′", height: 340,
    quadLabels: [
      { label: "tra nhanh, nhiều lần", x: .82, y: .93 },
      { label: "học lâu, ít lần", x: .18, y: .12 },
    ],
    aria: `Chân dung hành vi tại ${MK_NAME[mk]}`,
  });

  /* ---------- 5. nguồn install + áp lực quảng cáo ---------- */
  const s5 = el("section", "section");
  const w5 = el("div", "wrap stack gap-16");
  w5.appendChild((() => { const h = el("div", "head"); h.appendChild(el("h2", null, "Install đến từ đâu, ai đang tăng áp lực quảng cáo")); return h; })());
  const g5 = el("div", "grid2");

  const cCh = el("div", "card stack gap-12");
  const chHead = el("header");
  chHead.appendChild(el("h3", null, "Cơ cấu nguồn install"));
  const chSel = el("select");
  chSel.style.marginLeft = "auto";
  chSel.innerHTML = apps.filter((a) => hasChannels(mk, a)).map((a) => `<option value="${esc(a)}"${a === SELF ? " selected" : ""}>${esc(a)}</option>`).join("");
  chHead.appendChild(chSel);
  cCh.appendChild(chHead);
  const chHost = el("div", "chart");
  cCh.appendChild(chHost);
  const chLegend = el("div", "legend");
  chLegend.innerHTML = [["--s3", "Organic search"], ["--s1", "Organic browse"], ["--s2", "Paid"], ["--s4", "Từ web"]]
    .map(([v, l]) => `<span style="font-size:12.5px;color:var(--ink-2)"><span class="dot" style="background:var(${v})"></span> ${l}</span>`).join("");
  cCh.appendChild(chLegend);
  if (nar.charts && nar.charts.channels) cCh.appendChild(el("p", "small", nar.charts.channels));
  g5.appendChild(cCh);

  const cIm = el("div", "card stack gap-12");
  cIm.appendChild(el("h3", null, "Áp lực quảng cáo — tỷ phần trong nhóm"));
  cIm.appendChild(el("p", "tiny", "Chia impression share của mỗi app cho tổng của cả nhóm app đang theo dõi, "
    + "vì con số tuyệt đối của Sensor Tower chỉ ở mức 0,0x% toàn thị trường nên vẽ trực tiếp sẽ dính đáy. "
    + "Đọc là “ai đang chi mạnh hơn ai trong nhóm này”, không phải share toàn thị trường."));
  const imHost = el("div", "chart");
  cIm.appendChild(imHost);
  if (nar.charts && nar.charts.impression) cIm.appendChild(el("p", "small", nar.charts.impression));
  g5.appendChild(cIm);
  w5.appendChild(g5);

  /* creative đang chạy — dữ liệu Sensor Tower gộp nước trong 1 cột nên không tách theo thị trường */
  const crea = DATA.creatives || {};
  const creaApps = Object.keys(crea).filter((a) => apps.includes(a));
  if (creaApps.length) {
    const cCr = el("div", "card stack gap-12");
    const hc = el("header");
    hc.appendChild(el("h3", null, "Creative quảng cáo đang chạy — nhóm creative, network, độ sống"));
    cCr.appendChild(hc);
    cCr.appendChild(el("p", "tiny", "Sensor Tower gộp danh sách nước vào một cột cho mỗi creative "
      + "(một creative thường chạy nhiều nước) nên khối này ở mức <b>toàn bộ 5 thị trường</b>, không tách riêng "
      + `${MK_NAME[mk]}. Kỳ: 01/2025–07/2026.`));
    const tw2 = el("div", "tbl-wrap");
    const t2 = el("table", "data");
    t2.innerHTML = `<thead><tr><th>App</th><th style="text-align:right">Nhóm creative</th>`
      + `<th style="text-align:right">Độ sống trung vị</th><th style="text-align:right">Dài nhất</th>`
      + `<th>Network dùng nhiều nhất</th><th>Nước phủ</th></tr></thead><tbody>`
      + creaApps.map((a) => {
        const c = crea[a];
        const nets = Object.entries(c.networks || {}).slice(0, 4)
          .map(([n, v]) => `${esc(n)} <span class="tiny">${v}</span>`).join(" · ");
        return `<tr class="${a === SELF ? "selfrow" : ""}">`
          + `<td class="app"><span class="dot" style="background:var(${cmap[a] || "--muted"})"></span> ${esc(a)}</td>`
          + `<td class="n">${c.n_groups}</td>`
          + `<td class="n">${c.median_life_days != null ? c.median_life_days + " ngày" : "—"}</td>`
          + `<td class="n">${c.max_life_days != null ? c.max_life_days + " ngày" : "—"}</td>`
          + `<td>${nets || "—"}</td><td class="tiny">${(c.countries || []).join(", ")}</td></tr>`;
      }).join("") + `</tbody>`;
    tw2.appendChild(t2);
    cCr.appendChild(tw2);
    cCr.appendChild(el("p", "tiny", "Creative sống lâu = đối thủ đã xác nhận nó hiệu quả (họ trả tiền để giữ nó chạy) → "
      + "đáng học thông điệp. Nhiều nhóm creative mới trong thời gian ngắn = họ đang test hoặc vừa đổi hướng."));
    if (nar.charts && nar.charts.creatives) cCr.appendChild(el("p", "small", nar.charts.creatives));
    w5.appendChild(cCr);
  }

  /* giao thoa tệp user */
  const ovl = ((DATA.overlap || {})[mk] || {});
  const ovlSelf = ovl[SELF] || [];
  if (ovlSelf.length) {
    const cOv = el("div", "card stack gap-12");
    cOv.appendChild(el("h3", null, `User của ${SELF} còn dùng app nào (${MK_NAME[mk]})`));
    const tw3 = el("div", "tbl-wrap");
    const t3 = el("table", "data");
    t3.innerHTML = `<thead><tr><th>App dùng song song</th><th style="text-align:right">% user ${SELF} cũng dùng</th>`
      + `<th style="text-align:right">Kỳ trước</th><th style="text-align:right">Chênh</th>`
      + `<th style="text-align:right">Hệ số khả năng</th></tr></thead><tbody>`
      + ovlSelf.map((o) => {
        const diff = (o.prev != null) ? (o.share - o.prev) : null;
        const cls = diff == null ? "" : (diff > 0 ? "up" : "down");
        return `<tr${o.other_is_tracked ? ' class="selfrow"' : ""}>`
          + `<td>${esc(o.other)}${o.other_is_tracked ? ' <span class="pill">đang theo dõi</span>' : ""}</td>`
          + `<td class="n">${o.share}%</td><td class="n">${o.prev != null ? o.prev + "%" : "—"}</td>`
          + `<td class="n">${diff == null ? "—" : `<span class="delta ${cls}">${fmtPP(diff)}</span>`}</td>`
          + `<td class="n">${o.mult != null ? Math.round(o.mult).toLocaleString("vi-VN") : "—"}</td></tr>`;
      }).join("") + `</tbody>`;
    tw3.appendChild(t3);
    cOv.appendChild(tw3);
    cOv.appendChild(el("p", "tiny", `Kỳ đo: ${esc(ovlSelf[0].period || "")}. `
      + "“Hệ số khả năng” = user của mình có xu hướng dùng app kia gấp bao nhiêu lần so với người dùng bình thường. "
      + "App có % cao và hệ số cao là app đang tranh thời gian thật, dù quy mô tải về của nó nhỏ."));
    if (nar.charts && nar.charts.overlap) cOv.appendChild(el("p", "small", nar.charts.overlap));
    w5.appendChild(cOv);
  }

  s5.appendChild(w5);
  host.appendChild(s5);

  function drawChannels() {
    const app = chSel.value;
    const m = (DATA.monthly[mk] || {})[app] || {};
    const months = [...new Set([
      ...Object.keys(m.organic_search_abs || {}), ...Object.keys(m.paid_abs || {}),
    ])].sort();
    stackedBars(chHost, {
      categories: months,
      xLabel: (c) => c.endsWith("-01") ? c.slice(0, 4) : (c.endsWith("-07") ? "T7" : null),
      catLabel: (c) => "Tháng " + fmtDate(c),
      pct: true,
      series: [
        { label: "Organic search", cssvar: "--s3", values: months.map((mo) => (m.organic_search_abs || {})[mo] || 0) },
        { label: "Organic browse", cssvar: "--s1", values: months.map((mo) => (m.organic_browse_abs || {})[mo] || 0) },
        { label: "Paid", cssvar: "--s2", values: months.map((mo) => ((m.paid_abs || {})[mo] || 0) + ((m.paid_search_abs || {})[mo] || 0)) },
        { label: "Từ web", cssvar: "--s4", values: months.map((mo) => (m.browser_abs || {})[mo] || 0) },
      ],
      height: 250, aria: `Cơ cấu nguồn install của ${app} tại ${MK_NAME[mk]}`,
    });
  }
  chSel.addEventListener("change", drawChannels);
  drawChannels();

  /* impression share tuyệt đối của ST rất nhỏ (0,0x%) → quy về TỶ PHẦN TRONG NHÓM để đọc được;
     ghi rõ nhãn để không nhầm với share toàn thị trường. */
  const imApps = apps.filter((a) => Object.keys(((DATA.monthly[mk] || {})[a] || {}).impression_share || {}).length);
  const imMonths = [...new Set(imApps.flatMap((a) => Object.keys(((DATA.monthly[mk] || {})[a] || {}).impression_share || {})))].sort();
  const imTotal = {};
  imMonths.forEach((mo) => {
    imTotal[mo] = imApps.reduce((s2, a) => s2 + (((DATA.monthly[mk] || {})[a] || {}).impression_share || {})[mo] || 0, 0);
  });
  const imAvg = (a) => {
    const o = ((DATA.monthly[mk] || {})[a] || {}).impression_share || {};
    const v = Object.values(o); return v.length ? v.reduce((x, y) => x + y, 0) / v.length : 0;
  };
  const imTop = imApps.slice().sort((a, b) => imAvg(b) - imAvg(a)).slice(0, 6);
  timeLine(imHost, {
    series: imTop.map((a) => ({
      key: a, label: a, cssvar: cmap[a],
      points: imMonths.filter((mo) => imTotal[mo] > 0).map((mo) => {
        const v = (((DATA.monthly[mk] || {})[a] || {}).impression_share || {})[mo];
        return [mo + "-01", v == null ? null : v / imTotal[mo] * 100];
      }),
    })),
    selfKey: SELF, events: [], spikes: [],
    yFmt: (v) => v.toFixed(0) + "%", height: 250,
    markLabel: (iso) => "Tháng " + iso.slice(0, 7),
    aria: `Tỷ phần áp lực quảng cáo trong nhóm tại ${MK_NAME[mk]}`,
  });

  /* ---------- 6. mùa vụ ---------- */
  const s6 = el("section", "section");
  const w6 = el("div", "wrap stack gap-16");
  w6.appendChild((() => { const h = el("div", "head"); h.appendChild(el("h2", null, "Mùa vụ — tháng nào tự khắc lên, tháng nào tự khắc xuống")); return h; })());
  const cSe = el("div", "card stack gap-12");
  const seHost = el("div", "chart");
  cSe.appendChild(seHost);
  const seLegend = el("div", "legend");
  seLegend.innerHTML = `<span style="font-size:12.5px;color:var(--ink-2)"><span class="dot" style="background:var(--s1)"></span> Downloads</span>`
    + `<span style="font-size:12.5px;color:var(--ink-2)"><span class="dot" style="background:var(--s3)"></span> DAU</span>`
    + `<span class="tiny">Dải vàng = tháng thi JLPT (T7, T12)</span>`;
  cSe.appendChild(seLegend);
  if (nar.charts && nar.charts.season) cSe.appendChild(el("p", "small", nar.charts.season));
  const holi = (DATA.meta.season_notes.holiday || {})[mk];
  if (holi) {
    const n = el("div", "note-strip");
    n.innerHTML = `<span class="k">Nghỉ lễ ${mk}</span><span>${esc(holi)} — kỳ nghỉ làm hoạt động giảm, ngược với ngành bán lẻ.</span>`;
    cSe.appendChild(n);
  }
  w6.appendChild(cSe);
  s6.appendChild(w6);
  host.appendChild(s6);

  const seas = (DATA.seasonality || {})[mk] || {};
  groupedBars(seHost, {
    categories: [1,2,3,4,5,6,7,8,9,10,11,12],
    xLabel: (c) => MONTH_VI[c],
    catLabel: (c) => "Tháng " + c,
    series: [
      { label: "Downloads (chỉ số mùa)", cssvar: "--s1", values: [1,2,3,4,5,6,7,8,9,10,11,12].map((m) => (seas.units_sum || {})[m] ?? null) },
      { label: "DAU (chỉ số mùa)", cssvar: "--s3", values: [1,2,3,4,5,6,7,8,9,10,11,12].map((m) => (seas.dau_avg || {})[m] ?? null) },
    ],
    bands: [{ from: 6, to: 6, label: "JLPT" }, { from: 11, to: 11, label: "JLPT" }],
    yFmt: (v) => v.toFixed(0), height: 250,
    aria: `Chỉ số mùa vụ tại ${MK_NAME[mk]} (100 = trung bình cả kỳ)`,
  });

  /* ---------- 7. quyết định ---------- */
  if ((nar.decisions || []).length) {
    const s7 = el("section", "section");
    const w7 = el("div", "wrap stack gap-16");
    w7.appendChild((() => { const h = el("div", "head"); h.appendChild(el("h2", null, `Nên làm gì ở ${MK_NAME[mk]}`)); return h; })());
    const d = el("div", "card decide");
    (nar.decisions || []).forEach((x, i) => {
      const row = el("div", "row");
      row.innerHTML = `<div class="idx">${String(i + 1).padStart(2, "0")}</div>`
        + `<div class="stack gap-4"><div><b>${x.do}</b></div>`
        + `<div class="why">${x.why}</div><div class="ev">${esc(x.evidence || "")}</div></div>`;
      d.appendChild(row);
    });
    w7.appendChild(d);
    if ((nar.watch || []).length) {
      const wl = el("div", "card stack gap-8");
      wl.appendChild(el("h3", null, "Cần theo dõi tiếp"));
      (nar.watch || []).forEach((x) => {
        const n = el("div", "note-strip");
        n.innerHTML = `<span class="k">▪</span><span>${x}</span>`;
        wl.appendChild(n);
      });
      w7.appendChild(wl);
    }
    s7.appendChild(w7);
    host.appendChild(s7);
  }

  /* ---------- 8. bảng số ---------- */
  const s8 = el("section", "section");
  const w8 = el("div", "wrap stack gap-16");
  w8.appendChild((() => {
    const h = el("div", "head");
    h.appendChild(el("h2", null, "Bảng số gốc"));
    h.appendChild(el("span", "pill", "dùng để đối chiếu mọi biểu đồ ở trên"));
    return h;
  })());
  const cT = el("div", "card");
  const tw = el("div", "tbl-wrap");
  const t = el("table", "data");
  t.innerHTML = `<thead><tr>
      <th>App</th><th>Nhóm</th><th style="text-align:right">Downloads</th>
      <th style="text-align:right">Doanh thu</th><th style="text-align:right">DAU tháng gần nhất</th><th style="text-align:right">MAU tháng gần nhất</th>
      <th style="text-align:right">D1</th><th style="text-align:right">D7</th><th style="text-align:right">D30</th>
      <th style="text-align:right">Phút/ngày</th><th style="text-align:right">Phút/lần</th><th style="text-align:right">Lần mở/ngày</th>
      <th style="text-align:right">Organic</th><th style="text-align:right">Paid</th>
      <th style="text-align:right">Máy đang cài</th><th style="text-align:right">Tỷ lệ mở</th>
    </tr></thead><tbody>${apps.map((a) => {
      const p = per[a] || {};
      const tierLab = { self: "Của mình", eup: "Cùng nhà eUp", A: "Trực tiếp", B: "Khác job", C: "Theo dõi" }[p.tier] || p.tier || "—";
      const g = (v, s) => (v == null ? "—" : v + (s || ""));
      return `<tr class="${a === SELF ? "selfrow" : ""}">
        <td><span class="dot" style="background:var(${cmap[a]})"></span> ${esc(a)}</td>
        <td class="tiny">${tierLab}</td>
        <td class="n">${fmtNum(p.downloads)}</td>
        <td class="n">$${fmtNum(p.revenue_usd)}</td>
        <td class="n">${fmtNum(p.dau_last_month)}</td>
        <td class="n">${fmtNum(p.mau_last_month)}</td>
        <td class="n">${g(p.retention && p.retention.d1, "%")}</td>
        <td class="n">${g(p.retention && p.retention.d7, "%")}</td>
        <td class="n">${g(p.retention && p.retention.d30, "%")}</td>
        <td class="n">${g(p.usage_min && p.usage_min.per_day)}</td>
        <td class="n">${g(p.usage_min && p.usage_min.per_session)}</td>
        <td class="n">${g(p.usage_min && p.usage_min.sessions_per_day)}</td>
        <td class="n">${p.channel_mix_pct ? p.channel_mix_pct.organic + "%" : "—"}</td>
        <td class="n">${p.channel_mix_pct ? p.channel_mix_pct.paid + "%" : "—"}</td>
        <td class="n">${fmtNum(p.install_base_last)}</td>
        <td class="n">${g(p.open_rate_avg, "%")}</td>
      </tr>`;
    }).join("")}</tbody>`;
  tw.appendChild(t);
  cT.appendChild(tw);
  const nt = el("p", "tiny");
  nt.textContent = "Downloads và doanh thu = tổng cả kỳ tại thị trường này. Retention và các chỉ số dùng app = trung bình các tháng có data. "
    + "Doanh thu là ước lượng net của store, quy đổi từ cent USD.";
  cT.appendChild(nt);
  w8.appendChild(cT);
  s8.appendChild(w8);
  host.appendChild(s8);
}

function hasChannels(mk, app) {
  const m = (DATA.monthly[mk] || {})[app] || {};
  return Object.keys(m.organic_search_abs || m.paid_abs || {}).length > 0;
}

/* KPI tự động khi narrative chưa ghi đè */
function autoKpis(mk, per, apps) {
  const self = per[SELF] || {};
  const others = apps.filter((a) => a !== SELF).map((a) => per[a]);
  const bestD7 = others.filter((o) => o.retention && o.retention.d7 != null)
    .sort((a, b) => b.retention.d7 - a.retention.d7)[0];
  const totalDl = apps.reduce((s, a) => s + (per[a].downloads || 0), 0) || 1;
  return [
    { label: "Downloads cả kỳ", value: fmtNum(self.downloads), note: `${(self.downloads / totalDl * 100).toFixed(1)}% trong nhóm ${apps.length} app` },
    { label: "Doanh thu cả kỳ", value: "$" + fmtNum(self.revenue_usd), note: "ước lượng net của store" },
    { label: "Retention D7", value: (self.retention && self.retention.d7 != null ? self.retention.d7 + "%" : "—"),
      note: bestD7 ? `cao nhất nhóm: ${bestD7.retention.d7}%` : "" },
    { label: "Phút dùng / ngày", value: (self.usage_min && self.usage_min.per_day != null ? self.usage_min.per_day : "—"),
      note: `${self.usage_min && self.usage_min.sessions_per_day != null ? self.usage_min.sessions_per_day : "—"} lần mở/ngày` },
  ];
}

/* ---------- theme toggle ---------- */
document.getElementById("themebtn").addEventListener("click", () => {
  const cur = document.documentElement.getAttribute("data-theme");
  const dark = cur ? cur === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.setAttribute("data-theme", dark ? "light" : "dark");
  Object.keys(state).forEach((k) => delete state[k]);
  const active = [...tabsEl.children].find((t) => t.getAttribute("aria-selected") === "true");
  panelsEl.querySelectorAll(".panel").forEach((p) => { p.innerHTML = ""; });
  if (active) buildMarket(active.dataset.mk);
});

/* khởi động */
const first = [...tabsEl.children][0];
if (first) buildMarket(first.dataset.mk);
