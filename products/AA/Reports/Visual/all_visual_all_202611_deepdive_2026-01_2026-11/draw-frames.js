/* draw-frames.js — tab Thư viện khung hình: mỗi video một thẻ, ảnh khung hình thật của chính AA (data: URL, tải lười khi mở tab).
   Video dùng chung một cảnh quay được xếp cạnh nhau; các video còn lại nhóm theo network và nhóm kết quả. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const sel = (id) => (document.getElementById(id) || {}).value || '';
  const CLS_LABEL = { up: 'Cao hơn', down: 'Thấp hơn', flat: 'Ngang hoặc chưa tách' };
  /* văn bản cờ thương hiệu: bỏ đường dẫn máy và tên tệp tài liệu nội bộ ghi trong ghi chú gốc */
  const clean = (s) => A.clean(String(s || '')).replace(/Ảnh phóng:\s*\[đường dẫn nội bộ\]\.?/g, '').replace(/\b(?:products|config|scripts|knowledge-base)\/[^\s|),;]+/g, 'tài liệu nội bộ').trim();
  const grpOf = (r) => r.clip_group || r.key;

  dash.draw('fr_banner', (el) => {
    const fl = A.rows('ctFlags'), st = A.rows('ctStats'), fs = A.rows('ctFrameStats');
    if (!fl || !st || !fs) return A.wait(el);
    const r = fl[0], s = st[0], f = fs[0];
    const m = (k, text) => M(text, { s: 'ctFlags', f: k, r: 0 });
    const ms = (k, text) => M(text, { s: 'ctStats', f: k, r: 0 });
    const mf = (k, text) => M(text, { s: 'ctFrameStats', f: k, r: 0 });
    const ks = (k) => (k ? ' (' + k + ')' : '');
    const item = (k, keys) => [m(k, F.n0(r[k])), '/', ms('n', F.n0(s.n)), ' video', ks(keys)];
    A.put(el, ms('n', F.n0(s.n)), ' video của chính AA (', ms('clips', F.n0(s.clips)), ' cảnh quay riêng), mỗi thẻ vài khung hình theo thời gian. Cờ thương hiệu, chỉ để người duyệt brand safety quyết định: icon Procreate (app vẽ của bên thứ ba) ở ',
      m('proc', F.n0(r.proc)), ' video xác nhận bằng khung hình (', m('proc_clips', F.n0(r.proc_clips)), ' cảnh quay)',
      r.proc_part ? ['; ', m('proc_part', F.n0(r.proc_part)), ' video chỉ thấy một phần', ks(r.proc_part_keys)] : '',
      r.proc_unk ? ['; ', m('proc_unk', F.n0(r.proc_unk)), ' video chưa kiểm được', ks(r.proc_unk_keys)] : '',
      '. Nhân vật bé gái minh hoạ: ', item('girl', r.girl_keys), '. Bao thuốc Marlboro: ', item('smoke', r.smoke_keys), '. Mã giảm giá mang tên người đại diện: ', item('promo', r.promo_keys),
      '. Logo COACH: ', item('coach', r.coach_keys), '. Mặt người thật ở cuối video: ', item('face', r.face_keys), '. Nhãn giây của khung hình là giây danh nghĩa, giờ thật lệch tới +', mf('max_offset', F.n1(f.max_offset)),
      ' s; chỉ ', mf('full4', F.n0(f.full4)), '/', ms('n', F.n0(s.n)), ' video có đủ 4 khung ở giây 0–3.');
  });

  function pick(frames, psf) {
    const fs = frames.slice().sort((a, b) => a.t - b.t);
    const pk = fs.filter((f) => f.t <= 3.05).slice(0, 4);
    if (psf != null && psf > 3.05) { const app = fs.find((f) => f.t >= psf - 0.05); if (app && !pk.includes(app)) pk.push(app); }
    const last = fs[fs.length - 1];
    if (last && !pk.includes(last)) pk.push(last);
    const target = fs.length ? (fs[0].t + last.t) / 2 : 0;
    while (pk.length < 4 && pk.length < fs.length) {
      const rest = fs.filter((f) => !pk.includes(f)).sort((a, b) => Math.abs(a.t - target) - Math.abs(b.t - target));
      pk.push(rest[0]);
    }
    return pk.sort((a, b) => a.t - b.t).slice(0, 6);
  }
  const flagTags = (r) => {
    const txt = r.brand_safety_flags && r.brand_safety_flags !== 'none' ? r.brand_safety_flags : '';
    const ps = String(r.procreate_status || '');
    const out = [];
    if (/^xác nhận/.test(ps)) out.push(['icon Procreate', 'warn']);
    else if (/^một phần/.test(ps)) out.push(['icon Procreate (một phần)', 'neu']);
    else if (/^chưa kiểm được/.test(ps)) out.push(['icon Procreate (chưa kiểm được)', 'neu']);
    if (/bé gái/i.test(txt)) out.push(['nhân vật bé gái minh hoạ', 'warn']);
    if (/Marlboro/i.test(txt)) out.push(['bao thuốc Marlboro', 'bad']);
    if (/Mã giảm giá/i.test(txt)) out.push(['mã giảm giá tên người đại diện', 'warn']);
    if (/COACH/i.test(txt)) out.push(['logo COACH', 'warn']);
    if (/Mặt một người thật/i.test(txt)) out.push(['mặt người thật ở cuối', 'warn']);
    if (txt && !out.length) out.push(['cờ khác', 'neu']);
    return out;
  };

  dash.draw('c_gallery', (host) => {
    const cp = A.rows('content_profiles'), cf = A.rows('content_frames'), gr = A.rows('ctGroups'), cl = A.rows('ctClips');
    if (!cp || !cf || !gr || !cl) return A.wait(host);
    const im = A.rows('frames_img');
    if (!im) { host.replaceChildren(A.h('p', { class: 'note', text: 'Đang tải khung hình…' })); return; }
    const img = new Map(im.map((r) => [r.file, r]));
    const frames = new Map();
    for (const r of cf) {
      const k = r.network + '\u0001' + r.key;
      if (!frames.has(k)) frames.set(k, []);
      frames.get(k).push({ t: A.num(r.t_sec), file: r.file, what: r.what });
    }
    const net = sel('f-fr-net'), out = sel('f-fr-out');
    const size = new Map();
    for (const r of cp) size.set(grpOf(r), (size.get(grpOf(r)) || 0) + 1);
    const pass = (r) => (!net || r.network === net) && (!out || A.outCls(r.outcome_group) === out);
    host.replaceChildren();
    let shown = 0;
    const card = (r) => {
      const fr = pick(frames.get(r.network + '\u0001' + r.key) || [], A.num(r.product_first_seen_sec));
      const strip = A.h('div', { class: 'fc-strip' });
      for (const f of fr) {
        const row = img.get(f.file);
        const fig = A.h('figure', { class: 'fr', 'data-source': 'frames_img', 'data-where': W({ file: f.file }) });
        if (row) fig.append(A.h('img', { src: row.data, alt: clean(f.what).slice(0, 160), width: row.w, height: row.h, title: clean(f.what) }));
        else fig.append(A.h('div', { class: 'fr-miss', text: 'không có ảnh' }));
        fig.append(A.h('figcaption', { text: 't = ' + F.n0(f.t) + ' s' }));
        strip.append(fig);
      }
      const tags = flagTags(r);
      const others = cp.filter((x) => grpOf(x) === grpOf(r) && x.key !== r.key).map((x) => x.key);
      shown += 1;
      return A.h('article', { class: 'fc', 'data-source': 'content_profiles', 'data-where': W({ network: r.network, key: r.key }) },
        A.h('div', { class: 'fc-h' }, A.h('span', { class: 'fc-n', text: A.trunc(clean(r.name), 70), title: clean(r.name) }), A.h('span', { class: 'fc-k', text: r.key })),
        A.h('div', { class: 'fc-o' }, A.outChip(r.outcome_group)),
        A.h('p', { class: 'fc-m', text: A.note(r.network, r.name, r.metrics_note) }),
        others.length ? A.h('p', { class: 'fc-c', text: 'cùng cảnh quay: ' + others.join(', ') }) : null,
        strip,
        A.h('p', { class: 'fc-s', text: A.trunc(clean(r.hook_scene), 170), title: clean(r.hook_scene) }),
        tags.length ? A.h('div', { class: 'tags' }, tags.map((t) => A.tag(t[0], t[1]))) : null,
        tags.length ? A.h('details', { class: 'twin' }, A.h('summary', { text: 'Chi tiết cờ thương hiệu' }), A.h('p', { class: 'note', text: clean(r.brand_safety_flags) })) : null);
    };

    /* 1) các bộ cảnh quay dùng ở từ 2 video: xếp cạnh nhau */
    const clips = [...new Set(cl.map((x) => x.clip))];
    for (const g of clips) {
      const members = cp.filter((r) => grpOf(r) === g && pass(r)).sort((a, b) => cl.findIndex((x) => x.key === a.key) - cl.findIndex((x) => x.key === b.key));
      if (!members.length) continue;
      const idx = cl.findIndex((x) => x.clip === g);
      host.append(A.h('h3', { class: 'gal-h' }, 'Cùng một cảnh quay · ', g, ' (', M(F.n0(cl[idx].size), { s: 'ctClips', f: 'size', r: idx }), ' video)'));
      const grid = A.h('div', { class: 'gal-grid' });
      host.append(grid);
      for (const r of members) grid.append(card(r));
    }
    /* 2) video có cảnh quay riêng: nhóm theo network và nhóm kết quả */
    for (const nw of ['Meta', 'TikTok', 'Google UAC']) {
      if (net && nw !== net) continue;
      for (const c of ['up', 'down', 'flat']) {
        if (out && c !== out) continue;
        const list = cp.filter((r) => r.network === nw && A.outCls(r.outcome_group) === c && size.get(grpOf(r)) === 1);
        if (!list.length) continue;
        host.append(A.h('h3', { class: 'gal-h' }, nw, ' · ', CLS_LABEL[c], ' · cảnh quay riêng (', M(F.n0(list.length), { s: 'ctGroups', f: 'n_single', w: W({ network: nw, cls: c }) }), ')'));
        const grid = A.h('div', { class: 'gal-grid' });
        host.append(grid);
        for (const r of list) grid.append(card(r));
      }
    }
    if (!shown) host.append(A.h('p', { class: 'note', text: 'Không có creative nào khớp bộ lọc.' }));
  });
})();
