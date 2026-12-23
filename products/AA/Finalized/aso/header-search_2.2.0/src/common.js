/* Thành phần dựng chung cho header + search result: vệt cọ, bánh xe màu, dụng cụ vẽ, tia lấp lánh, vân giấy. */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const q = new URLSearchParams(location.search);
  if (q.get("guides")) document.body.classList.add("show-guides");

  window.ART = (id) => `art/${id}.png`;
  window.LINES = (id) => `art/${id}_lines.png`;

  /* ---------- vân giấy ---------- */
  window.grain = function (w, h) {
    return `<svg class="grain" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="11" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 .55  0 0 0 0 .5  0 0 0 0 .7  0 0 0 .6 0"/></filter><rect width="100%" height="100%" filter="url(#gr)"/></svg>`;
  };

  /* ---------- vệt cọ ---------- */
  window.strokes = function (w, h, list) {
    const defs = `<defs>
      <filter id="brush" filterUnits="userSpaceOnUse" x="-400" y="-400" width="${w + 800}" height="${h + 800}" color-interpolation-filters="sRGB">
        <feTurbulence type="fractalNoise" baseFrequency="0.0028 0.075" numOctaves="4" seed="7" result="bristle"/>
        <feColorMatrix in="bristle" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.6 0 0 0 -0.16" result="mask"/>
        <feComposite in="SourceGraphic" in2="mask" operator="in" result="bristled"/>
        <feTurbulence type="fractalNoise" baseFrequency="0.004 0.012" numOctaves="2" seed="3" result="wob"/>
        <feDisplacementMap in="bristled" in2="wob" scale="46" xChannelSelector="R" yChannelSelector="G"/>
      </filter>
      <filter id="brushSoft" filterUnits="userSpaceOnUse" x="-400" y="-400" width="${w + 800}" height="${h + 800}" color-interpolation-filters="sRGB">
        <feTurbulence type="fractalNoise" baseFrequency="0.0022 0.04" numOctaves="3" seed="21" result="bristle"/>
        <feColorMatrix in="bristle" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.9 0 0 0 -0.18" result="mask"/>
        <feComposite in="SourceGraphic" in2="mask" operator="in" result="bristled"/>
        <feTurbulence type="fractalNoise" baseFrequency="0.003 0.01" numOctaves="2" seed="5" result="wob"/>
        <feDisplacementMap in="bristled" in2="wob" scale="60" xChannelSelector="R" yChannelSelector="G" result="d"/>
        <feGaussianBlur in="d" stdDeviation="2"/>
      </filter></defs>`;
    const paths = list.map((s) =>
      `<path d="${s.d}" fill="none" stroke="${s.c}" stroke-width="${s.w}" stroke-linecap="round" stroke-linejoin="round" opacity="${s.o ?? 1}" filter="url(#${s.soft ? "brushSoft" : "brush"})"/>` +
      (s.dry ? `<path d="${s.d}" transform="translate(0 ${-s.w * 0.34})" fill="none" stroke="${s.c}" stroke-width="${s.w * 0.34}" stroke-linecap="round" stroke-dasharray="${s.w * 1.6} ${s.w * 0.25} ${s.w * 0.7} ${s.w * 0.4} ${s.w * 2.2} ${s.w * 0.2}" opacity="${(s.o ?? 1) * 0.55}" filter="url(#brush)"/>` : "")).join("");
    return `<svg class="strokes" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${defs}${paths}</svg>`;
  };

  /* ---------- tia lấp lánh 4 cánh ---------- */
  window.sparkle = function (x, y, s, o = 1, rot = 0) {
    return `<svg class="sparkle" style="left:${x - s / 2}px;top:${y - s / 2}px;opacity:${o};transform:rotate(${rot}deg)" width="${s}" height="${s}" viewBox="-50 -50 100 100"><path d="M0 -50 C4 -16 16 -4 50 0 C16 4 4 16 0 50 C-4 16 -16 4 -50 0 C-16 -4 -4 -16 0 -50Z" fill="#fff"/></svg>`;
  };
  window.dot = (x, y, d, c, o = 1) => `<i class="dot" style="left:${x - d / 2}px;top:${y - d / 2}px;width:${d}px;height:${d}px;background:${c};opacity:${o}"></i>`;

  /* ---------- bánh xe màu (9 mảnh bộ màu mặc định của app, mảnh hồng nổi lên) ---------- */
  window.wheel = function (size, popIndex = 4, rot = 0) {
    const cols = ["#B88D6D", "#9EC582", "#F3A8AD", "#FFE5E4", "#F084A4", "#667057", "#F59F84", "#914D4E", "#C0B2E3"];
    const c = size / 2, R = size * 0.5, r = size * 0.3, n = cols.length, step = 360 / n;
    const pt = (rad, deg) => [c + rad * Math.cos((deg - 90) * Math.PI / 180), c + rad * Math.sin((deg - 90) * Math.PI / 180)];
    let wedges = "";
    cols.forEach((col, i) => {
      const a0 = i * step - step / 2 + 2 + rot, a1 = i * step + step / 2 - 2 + rot;
      const pop = i === popIndex ? size * 0.05 : 0;
      const [x0, y0] = pt(R + pop, a0), [x1, y1] = pt(R + pop, a1), [x2, y2] = pt(r, a1), [x3, y3] = pt(r, a0);
      const d = `M${x0} ${y0} A${R + pop} ${R + pop} 0 0 1 ${x1} ${y1} L${x2} ${y2} A${r} ${r} 0 0 0 ${x3} ${y3}Z`;
      wedges += `<path d="${d}" fill="${col}" ${pop ? 'filter="url(#wshadow)"' : ""} stroke="rgba(255,255,255,.55)" stroke-width="${size * 0.006}" stroke-linejoin="round"/>`;
    });
    const ring = `<circle cx="${c}" cy="${c}" r="${r - size * 0.012}" fill="#fff"/>
      <circle cx="${c}" cy="${c}" r="${r - size * 0.055}" fill="none" stroke="#EDE6F7" stroke-width="${size * 0.02}"/>
      <path d="${(() => { const [a, b] = pt(r - size * 0.055, -70), [d2, e] = pt(r - size * 0.055, 61); return `M${a} ${b} A${r - size * 0.055} ${r - size * 0.055} 0 0 1 ${d2} ${e}`; })()}" fill="none" stroke="#3E3B47" stroke-width="${size * 0.02}" stroke-linecap="round"/>
      <circle cx="${pt(r - size * 0.055, 62)[0]}" cy="${pt(r - size * 0.055, 62)[1]}" r="${size * 0.026}" fill="#F084A4" stroke="#fff" stroke-width="${size * 0.01}"/>
      <g transform="translate(${c} ${c + size * 0.012})" fill="none" stroke="#3E3B47" stroke-width="${size * 0.011}" stroke-linecap="round" stroke-linejoin="round"><path d="M${-size * 0.05} ${size * 0.01} C${-size * 0.07} ${-size * 0.06} ${size * 0.05} ${-size * 0.09} ${size * 0.062} ${-size * 0.01} C${size * 0.068} ${size * 0.04} ${size * 0.02} ${size * 0.04} ${size * 0.012} ${size * 0.058} C${size * 0.004} ${size * 0.08} ${-size * 0.04} ${size * 0.075} ${-size * 0.05} ${size * 0.01}Z"/><circle cx="${-size * 0.022}" cy="${-size * 0.008}" r="${size * 0.005}" fill="#3E3B47"/><circle cx="${size * 0.008}" cy="${-size * 0.03}" r="${size * 0.005}" fill="#3E3B47"/><circle cx="${size * 0.038}" cy="${-size * 0.012}" r="${size * 0.005}" fill="#3E3B47"/></g>`;
    return `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" style="overflow:visible"><defs><filter id="wshadow" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="${size * 0.014}" stdDeviation="${size * 0.014}" flood-color="#1c0750" flood-opacity=".42"/></filter></defs>${wedges}${ring}</svg>`;
  };

  /* ---------- xô sơn tím ---------- */
  window.bucket = function (w) {
    return `<svg width="${w}" viewBox="0 0 260 300" style="overflow:visible"><defs>
      <linearGradient id="bk-body" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F1EAFB"/><stop offset="1" stop-color="#D9CBEF"/></linearGradient>
      <linearGradient id="bk-paint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CB93F2"/><stop offset=".6" stop-color="#AE61E5"/><stop offset="1" stop-color="#8E45C8"/></linearGradient>
      <filter id="bk-sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#1c0750" flood-opacity=".4"/></filter></defs>
      <g filter="url(#bk-sh)">
      <path d="M46 98 C16 -14 244 -14 214 98" fill="none" stroke="#D5C7EE" stroke-width="9" stroke-linecap="round"/>
      <path d="M38 92 L58 268 Q130 296 202 268 L222 92 Z" fill="url(#bk-body)"/>
      <ellipse cx="130" cy="92" rx="92" ry="30" fill="#F7F1FD"/>
      <ellipse cx="130" cy="95" rx="78" ry="21" fill="url(#bk-paint)"/>
      <ellipse cx="108" cy="90" rx="26" ry="6" fill="#fff" opacity=".42"/>
      <path d="M86 108 Q86 168 98 184 Q111 200 121 178 Q128 140 126 112 Z" fill="#AE61E5"/>
      <path d="M150 112 Q152 150 162 156 Q172 160 172 136 Q172 120 170 112 Z" fill="#AE61E5"/>
      <path d="M60 150 Q130 182 200 150" fill="none" stroke="#E4D8F6" stroke-width="6" opacity=".7"/>
      </g></svg>`;
  };

  /* ---------- cọ + bút máy trắng điểm tím ---------- */
  window.brush = function (w) {
    return `<svg width="${w}" viewBox="0 0 620 90" style="overflow:visible"><defs>
      <linearGradient id="br-h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EEE7FA"/><stop offset="1" stop-color="#CDBDEA"/></linearGradient>
      <linearGradient id="br-f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F4F1FA"/><stop offset=".5" stop-color="#C9C3D8"/><stop offset="1" stop-color="#9F98B4"/></linearGradient>
      <linearGradient id="br-b" x1="0" x2="1"><stop offset="0" stop-color="#F084A4"/><stop offset="1" stop-color="#F7B0C6"/></linearGradient>
      <filter id="br-sh" x="-10%" y="-60%" width="120%" height="240%"><feDropShadow dx="0" dy="12" stdDeviation="9" flood-color="#1c0750" flood-opacity=".4"/></filter></defs>
      <g filter="url(#br-sh)">
      <path d="M200 27 H574 Q604 27 604 45 Q604 63 574 63 H200 Z" fill="url(#br-h)"/>
      <rect x="236" y="27" width="22" height="36" fill="#AE61E5"/>
      <rect x="130" y="22" width="84" height="46" rx="8" fill="url(#br-f)"/>
      <path d="M146 22 v46 M164 22 v46 M182 22 v46" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>
      <path d="M130 24 C92 22 48 36 14 45 C48 54 92 68 130 66 Z" fill="url(#br-b)"/>
      <path d="M130 34 C100 34 60 40 26 45" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>
      </g></svg>`;
  };
  window.pen = function (w) {
    return `<svg width="${w}" viewBox="0 0 560 80" style="overflow:visible"><defs>
      <linearGradient id="pn-h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EFE8FB"/><stop offset="1" stop-color="#CFC0EC"/></linearGradient>
      <linearGradient id="pn-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B98AF0"/><stop offset="1" stop-color="#7E43CE"/></linearGradient>
      <linearGradient id="pn-n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6F3FB"/><stop offset="1" stop-color="#B2AAC8"/></linearGradient>
      <filter id="pn-sh" x="-10%" y="-60%" width="120%" height="240%"><feDropShadow dx="0" dy="12" stdDeviation="9" flood-color="#1c0750" flood-opacity=".4"/></filter></defs>
      <g filter="url(#pn-sh)">
      <path d="M186 20 H520 Q548 20 548 40 Q548 60 520 60 H186 Z" fill="url(#pn-h)"/>
      <rect x="486" y="20" width="14" height="40" fill="#AE61E5"/>
      <path d="M122 24 H190 V56 H122 Q112 40 122 24Z" fill="url(#pn-g)"/>
      <path d="M122 24 Q60 30 10 40 Q60 50 122 56 Z" fill="url(#pn-n)"/>
      <path d="M118 40 H30" stroke="#8A83A0" stroke-width="3" stroke-linecap="round"/>
      <circle cx="40" cy="40" r="4" fill="#8A83A0"/>
      </g></svg>`;
  };

  /* ---------- nhãn bảng màu dán băng keo ---------- */
  window.chip = (txt, bg = "#B15CE0") => `<span style="display:inline-block;font:700 44px/1 Manrope;color:#fff;background:${bg};border-radius:20px;padding:20px 34px;box-shadow:0 14px 30px rgba(26,8,74,.35)">${txt}</span>`;
})();
