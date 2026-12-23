/* calcs2.js — số suy ra cho các tab nội dung, khung hình và đề xuất (pha 2, sửa ở pha 3). Chỉ đếm, nối bảng, xếp hạng từ cột có sẵn. */

dash.calc('ctStats', {
  inputs: ['content_profiles'],
  title: 'Nội dung 26 creative: đếm theo network, cảnh quay, lời thoại, nhóm kết quả',
  description: 'Số video theo network; số cảnh quay riêng (clip_group); số bộ cảnh quay dùng ở từ 2 video, số video trong các bộ đó và số bộ mà các video có nhóm kết quả khác nhau; số video có lời thoại (has_speech) kèm mã; số video định dạng pov-hand-on-ipad và chỉ có nhạc; số video theo nhóm kết quả (cao hơn, thấp hơn, ngang hoặc chưa tách).',
  fn: (cp) => {
    const cls = (g) => (/^cao hơn/.test(g || '') ? 'up' : /^thấp hơn/.test(g || '') ? 'down' : 'flat');
    const grp = (r) => r.clip_group || r.key;
    const groups = new Map();
    for (const r of cp) { const g = grp(r); if (!groups.has(g)) groups.set(g, []); groups.get(g).push(r); }
    const multi = [...groups.values()].filter((m) => m.length > 1);
    const diff = multi.filter((m) => new Set(m.map((r) => cls(r.outcome_group))).size > 1);
    const speech = cp.filter((r) => r.has_speech === 'True');
    const sg = new Map();
    for (const r of speech) { const g = grp(r); if (!sg.has(g)) sg.set(g, []); sg.get(g).push(r.key); }
    const speechText = [...sg.values()].map((ks) => ks.slice().sort().join(' và ') + (ks.length > 1 ? ' cùng một cảnh quay' : '')).sort().join('; ');
    return [{
      n: cp.length,
      meta: cp.filter((r) => r.network === 'Meta').length,
      tiktok: cp.filter((r) => r.network === 'TikTok').length,
      google: cp.filter((r) => r.network === 'Google UAC').length,
      clips: groups.size,
      multi_groups: multi.length,
      multi_videos: multi.reduce((s, m) => s + m.length, 0),
      multi_diff: diff.length,
      fmt_main: cp.filter((r) => r.format === 'pov-hand-on-ipad').length,
      voice: speech.length,
      speech_clips: sg.size,
      speech_text: speechText,
      music: cp.filter((r) => r.sound_type === 'music-only').length,
      up: cp.filter((r) => cls(r.outcome_group) === 'up').length,
      down: cp.filter((r) => cls(r.outcome_group) === 'down').length,
      flat: cp.filter((r) => cls(r.outcome_group) === 'flat').length,
    }];
  },
});

dash.calc('ctGroups', {
  inputs: ['content_profiles'],
  title: 'Số creative theo network × nhóm kết quả',
  description: 'Đếm creative theo network và nhóm kết quả (cao hơn, thấp hơn, ngang hoặc chưa tách); n_single = số video có cảnh quay riêng (bộ cảnh quay chỉ một video).',
  fn: (cp) => {
    const cls = (g) => (/^cao hơn/.test(g || '') ? 'up' : /^thấp hơn/.test(g || '') ? 'down' : 'flat');
    const grp = (r) => r.clip_group || r.key;
    const size = {};
    for (const r of cp) size[grp(r)] = (size[grp(r)] || 0) + 1;
    const out = [];
    for (const net of ['Meta', 'TikTok', 'Google UAC']) {
      for (const c of ['up', 'down', 'flat']) {
        const rs = cp.filter((r) => r.network === net && cls(r.outcome_group) === c);
        out.push({ network: net, cls: c, n: rs.length, n_single: rs.filter((r) => size[grp(r)] === 1).length });
      }
    }
    return out;
  },
});

dash.calc('ctClips', {
  inputs: ['content_profiles'],
  title: 'Bộ cảnh quay dùng ở từ 2 video',
  description: 'Mỗi dòng một video thuộc bộ cảnh quay (clip_group) có từ 2 video: mã, network, tên, nhóm kết quả và số đo; size = số video của bộ.',
  fn: (cp) => {
    const grp = (r) => r.clip_group || r.key;
    const by = new Map();
    for (const r of cp) { const g = grp(r); if (!by.has(g)) by.set(g, []); by.get(g).push(r); }
    const ORD = { Meta: 0, TikTok: 1, 'Google UAC': 2 };
    const out = [];
    for (const [g, m] of [...by.entries()].filter((e) => e[1].length > 1).sort((a, b) => (a[0] < b[0] ? -1 : 1))) {
      for (const r of m.slice().sort((a, b) => ((ORD[a.network] ?? 9) - (ORD[b.network] ?? 9)) || (a.key < b.key ? -1 : 1))) {
        out.push({ clip: g, size: m.length, key: r.key, network: r.network, name: r.name, outcome: r.outcome_group, metrics: r.metrics_note });
      }
    }
    return out;
  },
});

dash.calc('ctFlags', {
  inputs: ['content_profiles'],
  title: 'Cờ thương hiệu trong khung hình',
  description: 'Số video có cờ brand_safety_flags khác "none"; số video có icon Procreate theo procreate_status (xác nhận bằng khung hình, một phần, chưa kiểm được) và số cảnh quay riêng của nhóm xác nhận; số video có nhân vật bé gái minh hoạ, bao thuốc lá Marlboro, mã giảm giá mang tên người đại diện, logo COACH, mặt người thật ở cuối video; kèm mã video.',
  fn: (cp) => {
    const flag = (r) => (r.brand_safety_flags && r.brand_safety_flags !== 'none' ? r.brand_safety_flags : '');
    const st = (r) => String(r.procreate_status || '');
    const keys = (rows) => rows.map((r) => r.key).sort().join(', ');
    const by = (re) => cp.filter((r) => re.test(flag(r)));
    const proc = cp.filter((r) => /^xác nhận/.test(st(r)));
    const part = cp.filter((r) => /^một phần/.test(st(r)));
    const unk = cp.filter((r) => /^chưa kiểm được/.test(st(r)));
    const girl = by(/bé gái/i), smoke = by(/Marlboro/i), promo = by(/Mã giảm giá/i), coach = by(/COACH/i), face = by(/Mặt một người thật/i);
    return [{
      n: cp.length,
      any: cp.filter((r) => flag(r)).length,
      proc: proc.length,
      proc_clips: new Set(proc.map((r) => r.clip_group || r.key)).size,
      proc_part: part.length, proc_part_keys: keys(part),
      proc_unk: unk.length, proc_unk_keys: keys(unk),
      girl: girl.length, girl_keys: keys(girl),
      smoke: smoke.length, smoke_keys: keys(smoke),
      promo: promo.length, promo_keys: keys(promo),
      coach: coach.length, coach_keys: keys(coach),
      face: face.length, face_keys: keys(face),
    }];
  },
});

dash.calc('ctFrameStats', {
  inputs: ['content_frames', 'content_profiles'],
  title: 'Khung hình: số video đủ khung giây 0–3 và độ lệch giây',
  description: 'Số video có đủ 4 khung ở giây 0, 1, 2, 3 (cột t_sec); độ lệch lớn nhất giữa giây thật và giây danh nghĩa, đọc từ mô tả "Khung danh nghĩa X s (thực ≈ Y s)".',
  fn: (cf, cp) => {
    const num = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const by = new Map();
    for (const r of cf) { const k = r.network + '\u0001' + r.key; if (!by.has(k)) by.set(k, new Set()); by.get(k).add(num(r.t_sec)); }
    const full = [...by.values()].filter((s) => [0, 1, 2, 3].every((t) => s.has(t))).length;
    let off = null;
    for (const r of cf) {
      const m = /danh nghĩa\s*([\d.,]+)\s*s\s*\(thực\s*≈\s*([\d.,]+)\s*s\)/.exec(r.what || '');
      if (m) {
        const d = parseFloat(m[2].replace(',', '.')) - parseFloat(m[1].replace(',', '.'));
        if (off === null || d > off) off = d;
      }
    }
    return [{ videos: cp.length, with_frames: by.size, full4: full, max_offset: off, frames: cf.length }];
  },
});

dash.calc('ctTop', {
  inputs: ['content_patterns'],
  title: 'Hook phổ biến nhất và số creative theo nhóm kết quả',
  description: 'Cộng content_patterns của 3 network theo giá trị hook_type; giá trị có nhiều creative nhất, kèm số creative cao hơn, thấp hơn, ngang hoặc chưa tách.',
  fn: (cpat) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    for (const r of cpat) {
      if (r.tag !== 'hook_type') continue;
      const o = (by[r.value] = by[r.value] || { value: r.value, n: 0, up: 0, down: 0, flat: 0 });
      o.n += n(r.n); o.up += n(r.n_above); o.down += n(r.n_below); o.flat += n(r.n_unseparated);
    }
    const arr = Object.values(by).sort((a, b) => b.n - a.n);
    const tot = arr.reduce((s, r) => s + r.n, 0);
    const t = arr[0] || { value: '', n: 0, up: 0, down: 0, flat: 0 };
    return [{ value: t.value, n: t.n, up: t.up, down: t.down, flat: t.flat, total: tot, values: arr.length }];
  },
});

dash.calc('ctRet', {
  inputs: ['meta_retention_curves', 'content_selection', 'content_profiles', 'meta_creative_lifetime'],
  title: 'Meta: % lượt phát còn lại theo giây, chi và chỉ số so với nền cùng tuần',
  description: 'Nối 12 video Meta (ad_id → tên ad) với nhóm kết quả, cảnh quay (clip_group) và index_vs_concurrent (US); ret1, ret2, ret3, ret6 = % còn lại ở giây 1, 2, 3, 6; curve = cả đường theo giây; rep_spend = chi ad đại diện (mọi thị trường) và name_us_spend = chi tên ad ở US, đọc từ metrics_json của content_selection.',
  fn: (rc, sel, cp, lt) => {
    const num = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const selRow = new Map(sel.filter((r) => r.network === 'Meta').map((r) => [r.ad_id, r]));
    const prof = new Map(cp.filter((r) => r.network === 'Meta').map((r) => [r.name, r]));
    const idx = new Map(lt.filter((r) => r.market === 'US').map((r) => [r.ad_name, r]));
    const cls = (g) => (/^cao hơn/.test(g || '') ? 'up' : /^thấp hơn/.test(g || '') ? 'down' : 'flat');
    const out = [];
    for (const r of rc) {
      if (r.ok !== 'True') continue;
      const s = selRow.get(r.ad_id);
      if (!s) continue;
      let curve;
      try { curve = JSON.parse(r.retention_curve_pct); } catch (e) { continue; }
      if (!Array.isArray(curve) || curve.length < 7) continue;
      let mj = {};
      try { mj = JSON.parse(s.metrics_json); } catch (e) { mj = {}; }
      const p = prof.get(s.key) || {};
      const i = idx.get(s.key) || {};
      out.push({
        key: s.key, code: p.key || '', clip: p.clip_group || p.key || s.key, ad_id: r.ad_id, cls: cls(p.outcome_group), outcome: p.outcome_group || '',
        ret1: curve[1], ret2: curve[2], ret3: curve[3], ret6: curve[6], duration: num(r.duration_sec),
        idx: num(i.index_vs_concurrent), idx_lo: num(i.index_lo95), idx_hi: num(i.index_hi95),
        rep_spend: num(mj.rep_ad_spend_vnd), name_us_spend: num(mj.spend_name_us_vnd), curve: JSON.stringify(curve),
      });
    }
    return out.sort((a, b) => b.ret3 - a.ret3);
  },
});

dash.calc('ctSpear', {
  inputs: ['ctRet'],
  title: 'Spearman giữa % còn lại ở giây 3 và giây 6 với index so với nền cùng tuần',
  description: 'Hệ số Spearman (hạng trung bình khi trùng) giữa % còn lại ở giây 3 (dòng 1) và giây 6 (dòng 2) với index_vs_concurrent của các video Meta. p hoán vị hai phía tính chính xác bằng cách đếm mọi n! hoán vị thứ hạng, không lấy mẫu ngẫu nhiên. clips = số cảnh quay riêng; dup_names = tên các video chung một cảnh quay.',
  fn: (rr) => {
    const pts = rr.filter((r) => r.idx !== null && r.ret3 !== null && r.ret6 !== null);
    const rank = (a) => {
      const o = a.map((v, i) => [v, i]).sort((p, q) => p[0] - q[0]);
      const r = new Array(a.length);
      let i = 0;
      while (i < o.length) { let j = i; while (j + 1 < o.length && o[j + 1][0] === o[i][0]) j++; const avg = (i + j) / 2 + 1; for (let k = i; k <= j; k++) r[o[k][1]] = avg; i = j + 1; }
      return r;
    };
    const corr = (a, b) => {
      const n = a.length; let ma = 0, mb = 0;
      for (let i = 0; i < n; i++) { ma += a[i]; mb += b[i]; }
      ma /= n; mb /= n;
      let sab = 0, saa = 0, sbb = 0;
      for (let i = 0; i < n; i++) { const da = a[i] - ma, db = b[i] - mb; sab += da * db; saa += da * da; sbb += db * db; }
      return saa && sbb ? sab / Math.sqrt(saa * sbb) : 0;
    };
    const exact = (rx, ry) => {
      const n = rx.length;
      const X = rx.map((v) => Math.round(v * 2)), Y = ry.map((v) => Math.round(v * 2));
      const sx = X.slice().sort((a, b) => b - a), sy = Y.slice().sort((a, b) => b - a);
      let size = 1;
      for (let i = 0; i < n; i++) size += sx[i] * sy[i];
      const v0 = new Float64Array(size);
      v0[0] = 1;
      let cur = new Map([[0, v0]]);
      for (let i = 0; i < n; i++) {
        const nxt = new Map();
        for (const [mask, vec] of cur) {
          for (let j = 0; j < n; j++) {
            if (mask & (1 << j)) continue;
            const nm = mask | (1 << j), sh = X[i] * Y[j];
            let t = nxt.get(nm);
            if (!t) { t = new Float64Array(size); nxt.set(nm, t); }
            for (let k = 0; k + sh < size; k++) if (vec[k]) t[k + sh] += vec[k];
          }
        }
        cur = nxt;
      }
      const dist = cur.get((1 << n) - 1);
      let total = 0;
      for (let s = 0; s < size; s++) total += dist[s];
      let so = 0, sX = 0, sY = 0;
      for (let i = 0; i < n; i++) { so += X[i] * Y[i]; sX += X[i]; sY += Y[i]; }
      const c = sX * sY, obs = Math.abs(so * n - c);
      let hit = 0;
      for (let s = 0; s < size; s++) if (Math.abs(s * n - c) >= obs) hit += dist[s];
      return { p: hit / total, total };
    };
    const byClip = new Map();
    for (const r of pts) { if (!byClip.has(r.clip)) byClip.set(r.clip, []); byClip.get(r.clip).push(r.key); }
    const dup = [...byClip.values()].filter((m) => m.length > 1).map((m) => m.join(' và ')).join('; ');
    const ys = pts.map((r) => r.idx), ry = rank(ys);
    return [['ret3', 3], ['ret6', 6]].map(([f, sec]) => {
      const xs = pts.map((r) => r[f]);
      const rx = rank(xs);
      const e = exact(rx, ry);
      return { sec, n: pts.length, rho: corr(rx, ry), p: e.p, perms: e.total, clips: byClip.size, dup_names: dup, ret_min: Math.min(...xs), ret_max: Math.max(...xs), idx_min: Math.min(...ys), idx_max: Math.max(...ys) };
    });
  },
});

dash.calc('recStats', {
  inputs: ['recs_all_table'],
  title: 'Đề xuất: số lượng theo ưu tiên và loại',
  description: 'Đếm mục trong bảng đề xuất: đề xuất theo mức ưu tiên (P1, P2, P3) và theo loại (Campaign, Creative asset); điều kiện bật lại (loại "Điều kiện bật lại", không phải đề xuất cho campaign đang chạy).',
  fn: (rc) => {
    const prop = rc.filter((r) => r.type !== 'Điều kiện bật lại');
    return [{
      n: rc.length,
      props: prop.length,
      p1: prop.filter((r) => r.priority === 'P1').length, p2: prop.filter((r) => r.priority === 'P2').length, p3: prop.filter((r) => r.priority === 'P3').length,
      camp: prop.filter((r) => r.type === 'Campaign').length, asset: prop.filter((r) => r.type === 'Creative asset').length,
      reopen: rc.filter((r) => r.type === 'Điều kiện bật lại').length,
    }];
  },
});
