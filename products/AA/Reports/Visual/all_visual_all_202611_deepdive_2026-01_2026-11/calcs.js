/* calcs.js — mọi con số suy ra (tổng, tỉ trọng, đếm, ghép bảng) khai báo ở đây dưới dạng dash.calc,
   để người đọc kiểm được công thức ở mục Nguồn. Chỉ cộng/lọc/chia từ cột có sẵn của bảng Audited. */

/* ═════════ TỔNG QUAN ═════════ */
dash.calc('ovNet', {
  inputs: ['portfolio_monthly', 'tiktok_reconcile_campaign'],
  title: 'Chi campaign install 2026 theo network',
  description: 'Tổng chi (₫) của campaign install, tỉ trọng trên tổng và số tháng có chi theo network, cộng từ portfolio_monthly (AppLovin đã quy đổi USD → ₫). Chi TikTok ở mục tiêu khác (non-install) cộng riêng, ngoài tổng; tên mục tiêu lấy từ tiktok_reconcile_campaign.',
  fn: (pm, rc) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const isNon = (r) => String(r.objective_group).startsWith('non-install');
    const nets = ['Meta', 'TikTok', 'Google UAC', 'AppLovin'];
    const inst = pm.filter((r) => !isNon(r));
    const total = inst.reduce((s, r) => s + n(r.spend_vnd), 0);
    const objs = [...new Set(rc.filter((r) => r.objective_type !== 'APP_PROMOTION' && n(r.live_spend) > 0).map((r) => r.objective_type))].sort().join('/');
    const rows = nets.map((net) => {
      const rs = inst.filter((r) => r.network === net);
      const spend = rs.reduce((s, r) => s + n(r.spend_vnd), 0);
      const months = [...new Set(rs.filter((r) => n(r.spend_vnd) > 0).map((r) => r.month))].sort();
      const non = pm.filter((r) => r.network === net && isNon(r)).reduce((s, r) => s + n(r.spend_vnd), 0);
      return { network: net, spend, share: total ? spend / total : null, months: months.length, first_month: months[0] || '', last_month: months[months.length - 1] || '', non_install: non, non_objectives: non ? objs : '' };
    });
    const all = [...new Set(inst.filter((r) => n(r.spend_vnd) > 0).map((r) => r.month))].sort();
    rows.push({ network: 'Tất cả', spend: total, share: 1, months: all.length, first_month: all[0] || '', last_month: all[all.length - 1] || '', non_install: rows.reduce((s, r) => s + r.non_install, 0), non_objectives: objs });
    return rows;
  },
});

dash.calc('ovFx', {
  inputs: ['portfolio_applovin_monthly'],
  title: 'Tỉ giá quy đổi AppLovin',
  description: 'Tổng chi quy đổi (₫) chia tổng chi USD của AppLovin = tỉ giá đã dùng.',
  fn: (pa) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const usd = pa.reduce((s, r) => s + n(r.cost_usd), 0);
    const vnd = pa.reduce((s, r) => s + n(r.spend), 0);
    const inst = pa.reduce((s, r) => s + n(r.installs), 0);
    return [{ fx: usd ? vnd / usd : null, cost_usd: usd, spend: vnd, installs: inst }];
  },
});

dash.calc('ovMonth', {
  inputs: ['portfolio_monthly'],
  title: 'Chi campaign install theo tháng × network',
  description: 'Chi (₫) của campaign install theo tháng, tách theo network (TikTok chỉ tính campaign install). Chi TikTok ở mục tiêu khác (non-install) cộng riêng ở cột tiktok_other, ngoài tổng.',
  fn: (pm) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const key = { Meta: 'meta', TikTok: 'tiktok', 'Google UAC': 'google', AppLovin: 'applovin' };
    const by = {};
    for (const r of pm) {
      const k = key[r.network];
      if (!k) continue;
      const o = (by[r.month] = by[r.month] || { month: r.month, meta: 0, tiktok: 0, google: 0, applovin: 0, total: 0, tiktok_other: 0 });
      if (String(r.objective_group).startsWith('non-install')) { o.tiktok_other += n(r.spend_vnd); continue; }
      o[k] += n(r.spend_vnd);
      o.total += n(r.spend_vnd);
    }
    return Object.values(by).sort((a, b) => (a.month < b.month ? -1 : 1));
  },
});

dash.calc('ovPeak', {
  inputs: ['ovMonth'],
  title: 'Tháng chi cao nhất',
  description: 'Tháng có tổng chi lớn nhất và network chiếm nhiều nhất trong tháng đó.',
  fn: (mo) => {
    const p = mo.reduce((a, b) => (b.total > a.total ? b : a), mo[0]);
    const nets = [['Meta', p.meta], ['TikTok', p.tiktok], ['Google UAC', p.google], ['AppLovin', p.applovin]];
    const lead = nets.reduce((a, b) => (b[1] > a[1] ? b : a), nets[0]);
    const last = mo[mo.length - 1];
    return [{ month: p.month, total: p.total, lead_net: lead[0], lead_spend: lead[1], lead_share: p.total ? lead[1] / p.total : null, last_month: last.month, last_total: last.total }];
  },
});

dash.calc('ovStatus', {
  inputs: ['status_campaigns'],
  title: 'Trạng thái campaign theo network',
  description: 'Đếm campaign đang chạy / PAUSED / không có chi 3 ngày cuối, theo network, từ status_campaigns.',
  fn: (sc) => {
    const nets = ['Meta', 'TikTok', 'Google UAC', 'AppLovin'];
    return nets.map((net) => {
      const rs = sc.filter((r) => r.network === net);
      const st = (r) => String(r.status || '');
      const dates = rs.map((r) => r.last_spend_date).filter(Boolean).sort();
      return {
        network: net,
        active: rs.filter((r) => st(r).startsWith('ACTIVE')).length,
        paused: rs.filter((r) => st(r) === 'PAUSED').length,
        idle: rs.filter((r) => st(r).startsWith('không có chi')).length,
        total: rs.length,
        last_spend: dates.length ? dates[dates.length - 1] : '',
        source: rs.length ? rs[0].source : '',
      };
    });
  },
});

dash.calc('runWide', {
  inputs: ['running_campaign_metrics'],
  title: 'Camp đang chạy: 7 và 14 ngày gần nhất',
  description: 'Ghép hai cửa sổ last7/last14 của running_campaign_metrics thành một dòng mỗi campaign; giữ đơn vị tiền gốc của network.',
  fn: (rm) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const by = new Map();
    for (const r of rm) {
      const k = r.network + '\u0001' + r.campaign;
      let o = by.get(k);
      if (!o) {
        o = { network: r.network, campaign: r.campaign, group: r.group, currency: r.currency, note: r.note || '' };
        by.set(k, o);
      }
      const p = r.window === 'last7' ? '7' : '14';
      o['spend' + p] = n(r.spend);
      o['inst' + p] = n(r.installs);
      o['cpi' + p] = n(r.CPI);
      o['ipm' + p] = n(r.IPM);
      o['dates' + p] = r.window_dates;
    }
    return [...by.values()];
  },
});

dash.calc('ovConc', {
  inputs: ['meta_concentration_monthly'],
  title: 'Độ tập trung chi Meta: tháng cao nhất và tháng gần nhất',
  description: 'Tháng có top1_share lớn nhất; tháng gần nhất; số creative có chi.',
  fn: (cm) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const rows = cm.slice().sort((a, b) => (a.month < b.month ? -1 : 1));
    const pk = rows.reduce((a, b) => (n(b.top1_share) > n(a.top1_share) ? b : a), rows[0]);
    const done = rows.length > 1 ? rows[rows.length - 2] : rows[0];
    return [{ peak_month: pk.month, peak_top1: n(pk.top1_share), peak_n: n(pk.n_creatives), peak_name: pk.top1_name, done_month: done.month, done_top1: n(done.top1_share), done_n: n(done.n_creatives), done_name: done.top1_name }];
  },
});

dash.calc('ovNames', {
  inputs: ['meta_creative_lifetime'],
  title: 'Số creative Meta và độ tập trung theo tên ad',
  description: 'Số tên ad, số tên ad có chi ≥ 1.000.000 ₫ và tỉ trọng chi của nhóm đó; tính từ meta_creative_lifetime (tới 07/11, mọi thị trường).',
  fn: (lt) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    let total = 0, us = 0, last = '';
    for (const r of lt) {
      const s = n(r.spend);
      total += s;
      by[r.ad_name] = (by[r.ad_name] || 0) + s;
      if (r.market === 'US') us += s;
      if (r.last_date > last) last = r.last_date;
    }
    const arr = Object.entries(by).sort((a, b) => b[1] - a[1]);
    const big = arr.filter((e) => e[1] >= 1000000);
    const bigSpend = big.reduce((s, e) => s + e[1], 0);
    return [{ names: arr.length, big: big.length, big_share: total ? bigSpend / total : null, total_spend: total, top1: arr[0] ? arr[0][0] : '', top1_share: total && arr[0] ? arr[0][1] / total : null, us_share: total ? us / total : null, last_date: last }];
  },
});

/* ═════════ META ═════════ */
dash.calc('metaTiers', {
  inputs: ['meta_creative_lifetime'],
  title: 'Meta US vật chất: tier, độ tin và index',
  description: 'Đếm creative US đạt cổng vật chất theo tier, theo khoảng tin cậy của index_vs_concurrent so với 1,0, và tổng trần chi tiết kiệm.',
  fn: (lt) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const us = lt.filter((r) => r.market === 'US' && r.material === 'True');
    const idx = us.filter((r) => n(r.index_vs_concurrent) !== null);
    const tiered = us.filter((r) => r.tier === 'Winner' || r.tier === 'Loser');
    return [{
      n: us.length,
      winner: us.filter((r) => r.tier === 'Winner').length,
      loser: us.filter((r) => r.tier === 'Loser').length,
      learner: us.filter((r) => String(r.tier).startsWith('Learner')).length,
      not_conf: tiered.filter((r) => r.tier_not_confirmed_by_index === 'True').length,
      running: us.filter((r) => r.running_now === 'True').length,
      idx_n: idx.length,
      above: idx.filter((r) => n(r.index_lo95) > 1).length,
      below: idx.filter((r) => n(r.index_hi95) < 1).length,
      cross: idx.filter((r) => n(r.index_lo95) <= 1 && n(r.index_hi95) >= 1).length,
      money: us.reduce((s, r) => s + (n(r.money_at_stake) || 0), 0),
      imm_n: lt.filter((r) => r.market === 'US' && r.material !== 'True').length,
      imm_spend: lt.filter((r) => r.market === 'US' && r.material !== 'True').reduce((s, r) => s + (n(r.spend) || 0), 0),
      us_spend: lt.filter((r) => r.market === 'US').reduce((s, r) => s + (n(r.spend) || 0), 0),
    }];
  },
});

dash.calc('metaWeekly', {
  inputs: ['meta_creative_lifetime', 'meta_creative_weekly', 'meta_weekly_baseline'],
  title: 'IPM tuần của 4 creative US chi lớn so với nền tuần',
  description: 'Creative US vật chất chi nhiều nhất có từ 3 tuần số liệu; tuần đầu và tuần cuối của IPM creative và của nền tuần US cùng tuần.',
  fn: (lt, wk, bl) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const us = lt.filter((r) => r.market === 'US' && r.material === 'True').sort((a, b) => n(b.spend) - n(a.spend));
    const base = new Map(bl.filter((r) => r.market === 'US').map((r) => [r.week, n(r.IPM)]));
    const out = [];
    for (const r of us) {
      const ws = wk.filter((x) => x.market === 'US' && x.ad_name === r.ad_name).sort((a, b) => (a.week < b.week ? -1 : 1));
      if (ws.length < 3) continue;
      const a = ws[0], b = ws[ws.length - 1];
      out.push({
        ad_name: r.ad_name, weeks: ws.length, first_week: a.week, last_week: b.week,
        first_ipm: n(a.IPM), last_ipm: n(b.IPM),
        base_first: base.has(a.week) ? base.get(a.week) : null, base_last: base.has(b.week) ? base.get(b.week) : null,
        flags: ws.filter((x) => x.mix_shift_flag === 'True').length, spend: n(r.spend),
      });
      if (out.length === 4) break;
    }
    return out;
  },
});

dash.calc('metaYoy', {
  inputs: ['meta_yoy_q4_us'],
  title: 'Meta US 01/10–07/11: 2026 so với cùng cửa sổ 2025',
  description: 'Giá trị hai cửa sổ và mức đổi (2026 ÷ 2025 − 1) của IPM, CPM, CPI, số creative, chi, install.',
  fn: (y) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const cur = y.find((r) => String(r.window).startsWith('2026')) || {};
    const prv = y.find((r) => String(r.window).startsWith('2025')) || {};
    const d = (f) => (n(cur[f]) !== null && n(prv[f]) ? n(cur[f]) / n(prv[f]) - 1 : null);
    const o = {};
    for (const f of ['spend', 'installs', 'IPM', 'CPI', 'CPM', 'creatives']) { o[f + '_cur'] = n(cur[f]); o[f + '_prv'] = n(prv[f]); o[f + '_d'] = d(f); }
    return [o];
  },
});

dash.calc('metaBands', {
  inputs: ['meta_yoy_bands'],
  title: 'IPM theo dải chi: 2026 so với 2025 (Meta US 01/10–07/11)',
  description: 'IPM từng dải chi ở cửa sổ 2026 và 2025 và mức đổi; hai dải theo ngày ra mắt chỉ có ở 2026.',
  fn: (yb) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const bands = ['tất cả', 'top 1 theo chi', 'top 5 theo chi', 'phần còn lại'];
    const cur = (b) => yb.find((r) => String(r.window).startsWith('2026') && r.band === b);
    const prv = (b) => yb.find((r) => String(r.window).startsWith('2025') && r.band === b);
    const rows = bands.map((b) => {
      const c = cur(b) || {}, p = prv(b) || {};
      return { band: b, ipm_cur: n(c.IPM), ipm_prv: n(p.IPM), d: n(c.IPM) !== null && n(p.IPM) ? n(c.IPM) / n(p.IPM) - 1 : null, cre_cur: n(c.creatives), cre_prv: n(p.creatives), inst_cur: n(c.installs), inst_prv: n(p.installs) };
    });
    const nw = yb.find((r) => String(r.band).startsWith('creative ra mắt từ'));
    const od = yb.find((r) => String(r.band).startsWith('creative ra mắt trước'));
    if (nw) rows.push({ band: nw.band, ipm_cur: n(nw.IPM), ipm_prv: null, d: null, cre_cur: n(nw.creatives), cre_prv: null, inst_cur: n(nw.installs), inst_prv: null });
    if (od) rows.push({ band: od.band, ipm_cur: n(od.IPM), ipm_prv: null, d: null, cre_cur: n(od.creatives), cre_prv: null, inst_cur: n(od.installs), inst_prv: null });
    return rows;
  },
});

dash.calc('metaMk', {
  inputs: ['meta_creative_lifetime'],
  title: 'Chi Meta theo thị trường',
  description: 'Chi (₫) và tỉ trọng theo thị trường, số tên ad, tổng install; từ meta_creative_lifetime (tới 07/11).',
  fn: (lt) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    let total = 0;
    for (const r of lt) {
      const o = (by[r.market] = by[r.market] || { market: r.market, spend: 0, installs: 0, names: new Set() });
      o.spend += n(r.spend);
      o.installs += n(r.installs);
      o.names.add(r.ad_name);
      total += n(r.spend);
    }
    return Object.values(by).map((o) => ({ market: o.market, spend: o.spend, share: total ? o.spend / total : null, installs: o.installs, names: o.names.size })).sort((a, b) => b.spend - a.spend);
  },
});

dash.calc('metaWeeklyStats', {
  inputs: ['metaWeekly'],
  title: 'IPM tuần cuối so với tuần đầu: creative và nền',
  description: 'Số creative trong biểu đồ tuần có IPM tuần cuối thấp hơn tuần đầu, và số creative có nền tuần US thấp hơn ở cùng hai tuần.',
  fn: (mw) => [{
    n: mw.length,
    ipm_down: mw.filter((r) => r.first_ipm !== null && r.last_ipm !== null && r.last_ipm < r.first_ipm).length,
    base_down: mw.filter((r) => r.base_first !== null && r.base_last !== null && r.base_last < r.base_first).length,
  }],
});

dash.calc('metaBandStats', {
  inputs: ['metaBands'],
  title: 'Số dải chi có IPM 2026 thấp hơn 2025',
  description: 'Trong các dải có cả hai năm, số dải IPM 2026 thấp hơn IPM 2025.',
  fn: (b) => {
    const both = b.filter((r) => r.ipm_prv !== null && r.ipm_cur !== null);
    return [{ n: both.length, down: both.filter((r) => r.ipm_cur < r.ipm_prv).length }];
  },
});

/* ═════════ TIKTOK ═════════ */
dash.calc('ttBanner', {
  inputs: ['tiktok_reconcile_campaign'],
  title: 'TikTok: install cấp ad so với install tổng cấp campaign',
  description: 'Campaign install (APP_PROMOTION): install tổng cấp campaign (tổng các cột install cấp campaign của bảng gốc) so với install cấp ad (ad_conv); tỉ lệ install mà cấp ad nhìn thấy.',
  fn: (rc) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const inst = rc.filter((r) => r.objective_type === 'APP_PROMOTION');
    const total = inst.reduce((s, r) => s + n(r.live_conv) + n(r.live_skan), 0);
    const ad = inst.reduce((s, r) => s + n(r.ad_conv), 0);
    return [{ camps: inst.length, total, ad, ad_share: total ? ad / total : null, missing: total ? 1 - ad / total : null, spend: inst.reduce((s, r) => s + n(r.live_spend), 0) }];
  },
});

dash.calc('ttRecon', {
  inputs: ['tiktok_reconcile_campaign'],
  title: 'TikTok: chi và install cấp ad so với cấp campaign, từng campaign',
  description: 'Mỗi campaign: chi cấp campaign và cấp ad; install tổng cấp campaign (tổng các cột install cấp campaign của bảng gốc); install cấp ad (ad_conv); tỉ lệ cấp ad ÷ tổng.',
  fn: (rc) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const z = (v) => n(v) || 0;
    return rc.map((r) => {
      const total = z(r.live_conv) + z(r.live_skan);
      return { campaign: r.campaign_name, objective: r.objective_type, live_spend: z(r.live_spend), ad_spend: z(r.ad_spend), inst_total: total, inst_ad: z(r.ad_conv), ad_share: total ? z(r.ad_conv) / total : null };
    });
  },
});

dash.calc('ttCamp', {
  inputs: ['tiktok_reconcile_campaign', 'tiktok_unit_campaign', 'status_campaigns'],
  title: 'TikTok: campaign install, số đơn vị và install cấp ad',
  description: 'Mỗi campaign install: chi, install tổng cấp campaign, install cấp ad, số đơn vị, số đơn vị material, IPM campaign; trạng thái lấy từ status_campaigns.',
  fn: (rc, tu, sc) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const z = (v) => n(v) || 0;
    const units = new Map();
    for (const r of tu) {
      let o = units.get(r.campaign_name);
      if (!o) { o = { units: 0, material: 0, ipm: n(r.ipm_campaign), group: r.group }; units.set(r.campaign_name, o); }
      o.units += 1;
      if (r.material === 'True') o.material += 1;
    }
    const st = new Map();
    for (const r of sc) {
      if (r.network !== 'TikTok') continue;
      const o = st.get(r.campaign) || { active: 0, rows: 0 };
      o.rows += 1;
      if (String(r.status).startsWith('ACTIVE')) o.active += 1;
      st.set(r.campaign, o);
    }
    return rc.filter((r) => r.objective_type === 'APP_PROMOTION').map((r) => {
      const u = units.get(r.campaign_name) || {};
      const s = st.get(r.campaign_name);
      const total = z(r.live_conv) + z(r.live_skan);
      return {
        campaign: r.campaign_name,
        status: s ? (s.active > 0 ? 'ACTIVE' : 'PAUSED') : '',
        group: u.group || '',
        spend: z(r.live_spend),
        units: u.units || 0,
        material: u.material || 0,
        inst_total: total,
        inst_ad: z(r.ad_conv),
        ad_share: total ? z(r.ad_conv) / total : null,
        ipm_campaign: u.ipm == null ? null : u.ipm,
      };
    }).sort((a, b) => b.spend - a.spend);
  },
});

dash.calc('ttPick', {
  inputs: ['ttCamp', 'tiktok_unit_campaign'],
  title: 'TikTok: đơn vị material của 6 campaign install chi lớn nhất',
  description: 'Đơn vị (video/Spark post) material trong 6 campaign install chi nhiều nhất có từ 2 đơn vị material; rel = IPM đơn vị ÷ IPM campaign (cột rel_ipm_vs_campaign).',
  fn: (camps, tu) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const pick = camps.filter((c) => c.material >= 2).slice(0, 6);
    const out = [];
    for (const c of pick) {
      const rs = tu.filter((r) => r.campaign_name === c.campaign && r.material === 'True').sort((a, b) => n(b.spend) - n(a.spend));
      for (const r of rs) {
        const base = n(r.ipm_campaign);
        out.push({
          campaign: c.campaign, camp_status: c.status, camp_spend: c.spend, unit: r.unit, name: r.ad_name || r.unit, spark: r.spark,
          spend: n(r.spend), conv: n(r.conv_nonSKAN), ipm: n(r.IPM_ad), ipm_camp: base,
          rel: n(r.rel_ipm_vs_campaign), rel_lo: base && n(r.IPM_lo95) !== null ? n(r.IPM_lo95) / base : null, rel_hi: base && n(r.IPM_hi95) !== null ? n(r.IPM_hi95) / base : null,
          label: r.label || '', hook2s: n(r.hook2s), hold: n(r.hold_p50), running: r.status_running === 'True',
        });
      }
    }
    return out;
  },
});

dash.calc('ttPickStats', {
  inputs: ['ttPick'],
  title: 'TikTok: đếm đơn vị material theo IPM so với campaign',
  description: 'Đếm đơn vị có rel > 1 và < 1, và số đơn vị có nhãn Chắc/Gợi ý cao hơn hoặc thấp hơn nhóm.',
  fn: (pk) => [{
    camps: new Set(pk.map((r) => r.campaign)).size,
    units: pk.length,
    above: pk.filter((r) => r.rel > 1).length,
    below: pk.filter((r) => r.rel < 1).length,
    up: pk.filter((r) => /^(Chắc|Gợi ý): cao hơn/.test(r.label)).length,
    down: pk.filter((r) => /^(Chắc|Gợi ý): thấp hơn/.test(r.label)).length,
  }],
});

dash.calc('ttHH', {
  inputs: ['tiktok_unit_campaign'],
  title: 'TikTok: hook2s và hold_p50 của đơn vị material (campaign install)',
  description: 'Số đơn vị material có đủ hook2s và hold_p50; trung vị từng chỉ số.',
  fn: (tu) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const rs = tu.filter((r) => r.material === 'True' && r.objective === 'APP_PROMOTION' && n(r.hook2s) !== null && n(r.hold_p50) !== null);
    const med = (a) => { const s = a.slice().sort((x, y) => x - y); const m = s.length >> 1; return s.length ? (s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2) : null; };
    const mh = med(rs.map((r) => n(r.hook2s))), md = med(rs.map((r) => n(r.hold_p50)));
    return [{ n: rs.length, med_hook: mh, med_hold: md, both_above: rs.filter((r) => n(r.hook2s) > mh && n(r.hold_p50) > md).length, hook_only: rs.filter((r) => n(r.hook2s) > mh && n(r.hold_p50) <= md).length }];
  },
});

dash.calc('ttMonth', {
  inputs: ['portfolio_tiktok_monthly'],
  title: 'TikTok theo tháng: chi install và non-install, install, CPI, IPM',
  description: 'Chi (₫) tách install / non-install; install = install tổng cấp campaign (cột installs); CPI = chi install ÷ install và IPM = install ÷ impression × 1.000, chỉ tính khi chi install > 0.',
  fn: (pt) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    for (const r of pt) {
      const o = (by[r.month] = by[r.month] || { month: r.month, spend_inst: 0, spend_non: 0, installs: 0, impr_inst: 0 });
      if (String(r.objective_group).startsWith('non-install')) o.spend_non += n(r.spend);
      else { o.spend_inst += n(r.spend); o.installs += n(r.installs); o.impr_inst += n(r.impressions); }
    }
    return Object.values(by).sort((a, b) => (a.month < b.month ? -1 : 1)).map((o) => ({ ...o, spend: o.spend_inst + o.spend_non, cpi: o.spend_inst > 0 && o.installs > 0 ? o.spend_inst / o.installs : null, ipm: o.spend_inst > 0 && o.impr_inst > 0 ? (o.installs / o.impr_inst) * 1000 : null }));
  },
});

dash.calc('ttMonthStats', {
  inputs: ['ttMonth'],
  title: 'TikTok: tháng chi install cao nhất và CPI các tháng gần nhất',
  description: 'Tháng có chi install lớn nhất; chi install và CPI ở tháng đó và tháng gần nhất đủ dữ liệu.',
  fn: (mo) => {
    const pk = mo.reduce((a, b) => (b.spend_inst > a.spend_inst ? b : a), mo[0]);
    const last = mo[mo.length - 1];
    return [{ peak_month: pk.month, peak_spend: pk.spend_inst, peak_installs: pk.installs, peak_cpi: pk.cpi, last_month: last.month, last_spend: last.spend_inst, last_installs: last.installs, last_cpi: last.cpi, non_total: mo.reduce((s, r) => s + r.spend_non, 0), inst_total: mo.reduce((s, r) => s + r.spend_inst, 0) }];
  },
});

/* ═════════ GOOGLE UAC ═════════ */
dash.calc('ggDefs', {
  inputs: ['google_conversion_defs', 'google_conversions_by_action', 'portfolio_google_monthly'],
  title: 'Google UAC: định nghĩa "conversion"',
  description: 'Đếm conversion action theo trạng thái / tính vào Conversions / primary; first_open theo action First open; tổng chi và tổng first_open theo tháng.',
  fn: (defs, byAct, pg) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const T = (v) => v === 'True';
    const key = (r) => T(r['conversionAction.includeInConversionsMetric']) && T(r['conversionAction.primaryForGoal']) && r['conversionAction.status'] === 'ENABLED';
    const prim = defs.filter(key);
    const fo = (os) => byAct.filter((r) => String(r['segments.conversionActionName']).includes('(' + os + ') First open') && n(r.conversions) > 0).reduce((s, r) => s + n(r.conversions), 0);
    return [{
      total: defs.length,
      primary: prim.length,
      enabled_off: defs.filter((r) => r['conversionAction.status'] === 'ENABLED' && !T(r['conversionAction.includeInConversionsMetric'])).length,
      hidden: defs.filter((r) => r['conversionAction.status'] === 'HIDDEN').length,
      ids: prim.map((r) => r['conversionAction.id']).join(' · '),
      lookback: prim.length ? n(prim[0]['conversionAction.clickThroughLookbackWindowDays']) : null,
      conv_android: fo('Android'),
      conv_ios: fo('iOS'),
      conv_action_total: byAct.reduce((s, r) => s + n(r.conversions), 0),
      conv_month_total: pg.reduce((s, r) => s + n(r.installs), 0),
      spend_total: pg.reduce((s, r) => s + n(r.spend), 0),
    }];
  },
});

dash.calc('ggMkt', {
  inputs: ['google_market_platform_monthly'],
  title: 'Google UAC: chi và first_open theo thị trường × nền tảng',
  description: 'Cộng chi và first_open (cột conversions của bảng gốc) 2026 theo cặp thị trường × nền tảng; tỉ trọng chi trên tổng chi của Google.',
  fn: (mp) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    let S = 0;
    for (const r of mp) {
      const k = r.camp_country + ' ' + r.camp_platform;
      const o = (by[k] = by[k] || { k, country: r.camp_country, platform: r.camp_platform, spend: 0, first_open: 0, months: new Set() });
      o.spend += n(r.spend); o.first_open += n(r.conversions); o.months.add(r.month);
      S += n(r.spend);
    }
    return Object.values(by).map((o) => ({ k: o.k, country: o.country, platform: o.platform, spend: o.spend, first_open: o.first_open, share_spend: S ? o.spend / S : null, months: o.months.size })).sort((a, b) => b.spend - a.spend);
  },
});

dash.calc('ggStat', {
  inputs: ['status_campaigns', 'portfolio_google_monthly'],
  title: 'Google UAC: trạng thái campaign và tháng chi cuối',
  description: 'Số campaign PAUSED / tổng và ngày chi cuối cùng, từ status_campaigns.',
  fn: (sc, pg) => {
    const g = sc.filter((r) => r.network === 'Google UAC');
    const dates = g.map((r) => r.last_spend_date).filter(Boolean).sort();
    const months = pg.filter((r) => +r.spend > 0).map((r) => r.month).sort();
    return [{ total: g.length, paused: g.filter((r) => r.status === 'PAUSED').length, active: g.filter((r) => String(r.status).startsWith('ACTIVE')).length, last_spend: dates.length ? dates[dates.length - 1] : '', last_month: months.length ? months[months.length - 1] : '' }];
  },
});

dash.calc('ggAssetPick', {
  inputs: ['google_asset_campaign'],
  title: 'Google UAC: asset video / ảnh so trong campaign',
  description: 'Asset không phải text, nhãn khác "Mẫu quá nhỏ", trong campaign có từ 2 asset như vậy; ratio = conv_per_1k_impr ÷ campaign_conv_per_1k.',
  fn: (ac) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const rows = ac.filter((r) => r.asset_type !== 'TEXT' && r.label !== 'Mẫu quá nhỏ' && n(r.campaign_conv_per_1k));
    const cnt = {};
    for (const r of rows) cnt[r.campaign] = (cnt[r.campaign] || 0) + 1;
    const impr = {};
    for (const r of rows) impr[r.campaign] = (impr[r.campaign] || 0) + (n(r.impressions) || 0);
    return rows.filter((r) => cnt[r.campaign] >= 2).map((r) => ({
      campaign: r.campaign, market: r.camp_country + ' ' + r.camp_platform, asset_id: r.asset_id, kind: r.asset_type, field: r.field_type, title: r.youtube_title || '',
      impressions: n(r.impressions), conversions: n(r.conversions), per1k: n(r.conv_per_1k_impr), camp_per1k: n(r.campaign_conv_per_1k),
      ratio: n(r.conv_per_1k_impr) / n(r.campaign_conv_per_1k), label: r.label, camp_impr: impr[r.campaign],
    })).sort((a, b) => b.camp_impr - a.camp_impr || (a.campaign === b.campaign ? 0 : a.campaign < b.campaign ? -1 : 1) || b.impressions - a.impressions);
  },
});

dash.calc('ggAssetStats', {
  inputs: ['ggAssetPick'],
  title: 'Google UAC: đếm asset theo ratio so với campaign',
  description: 'Số asset trong biểu đồ, số asset ratio > 1 và < 1, số asset có nhãn Chắc/Gợi ý.',
  fn: (ap) => [{
    n: ap.length,
    camps: new Set(ap.map((r) => r.campaign)).size,
    above: ap.filter((r) => r.ratio > 1).length,
    below: ap.filter((r) => r.ratio < 1).length,
    sure: ap.filter((r) => /^(Chắc|Gợi ý)/.test(r.label)).length,
  }],
});

dash.calc('ggThemes', {
  inputs: ['google_text_themes'],
  title: 'Google UAC: chủ đề text so trong campaign',
  description: 'Gộp theo chủ đề (RELAX, EXPRESS, FEATURE, CHALLENGE, OTHER): số asset, impressions, first_open và first_open/1.000 impression; so với trung bình campaign cùng dòng.',
  fn: (gt) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const by = {};
    for (const r of gt) {
      const o = (by[r.theme] = by[r.theme] || { theme: r.theme, assets: 0, impr: 0, conv: 0, rows: 0, strong_up: 0, strong_dn: 0 });
      o.assets += n(r.n_assets); o.impr += n(r.impressions); o.conv += n(r.conversions); o.rows += 1;
      if (/^Chắc: cao hơn/.test(r.label || '')) o.strong_up += 1;
      if (/^Chắc: thấp hơn/.test(r.label || '')) o.strong_dn += 1;
    }
    return Object.values(by).map((o) => ({ ...o, per1k: o.impr ? (o.conv / o.impr) * 1000 : null })).sort((a, b) => b.impr - a.impr);
  },
});

dash.calc('ggAdgStats', {
  inputs: ['google_adgroups'],
  title: 'Google UAC: số nhóm quảng cáo và nhãn',
  description: 'Số nhóm quảng cáo (chủ đề), số campaign và số nhóm có nhãn Chắc hoặc Gợi ý.',
  fn: (ag) => [{ n: ag.length, camps: new Set(ag.map((r) => r.campaign)).size, sure: ag.filter((r) => /^(Chắc|Gợi ý)/.test(r.label || '')).length }],
});

dash.calc('ggThemeStats', {
  inputs: ['ggThemes'],
  title: 'Google UAC: chủ đề text chiếm nhiều impression nhất',
  description: 'Số chủ đề, chủ đề có impression lớn nhất và tỉ trọng impression của nó.',
  fn: (t) => {
    const tot = t.reduce((s, r) => s + r.impr, 0);
    const top = t[0];
    return [{ n: t.length, top_theme: top ? top.theme : '', top_share: tot && top ? top.impr / tot : null, impr: tot }];
  },
});

/* ═════════ APPLOVIN ═════════ */
dash.calc('alSum', {
  inputs: ['applovin_creative_sets', 'portfolio_applovin_monthly'],
  title: 'AppLovin: cửa sổ dữ liệu, chi và install',
  description: 'Ngày đầu / cuối, chi USD và ₫ (quy đổi), conversion, số dòng creative set và số campaign; tỉ giá = ₫ ÷ USD.',
  fn: (cs, pa) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const first = cs.map((r) => r.first_day).filter(Boolean).sort();
    const last = cs.map((r) => r.last_day).filter(Boolean).sort();
    const usd = cs.reduce((s, r) => s + n(r.cost_usd), 0);
    const vnd = cs.reduce((s, r) => s + n(r.cost_vnd), 0);
    return [{
      first_day: first[0] || '', last_day: last[last.length - 1] || '', usd, vnd, conv: cs.reduce((s, r) => s + n(r.conversions), 0),
      rows: cs.length, camps: new Set(cs.map((r) => r.campaign)).size, sets: new Set(cs.map((r) => r.creative_set)).size, mat: cs.filter((r) => r.material === 'True').length,
      fx: usd ? vnd / usd : null, month_installs: pa.reduce((s, r) => s + n(r.installs), 0),
    }];
  },
});

dash.calc('alType', {
  inputs: ['applovin_type_summary'],
  title: 'AppLovin: chi và IPM theo loại creative',
  description: 'Mỗi loại creative: chi USD, tỉ trọng chi, impressions, conversions, IPM, CPI (USD); chỉ so các loại trong AppLovin.',
  fn: (ts) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const tot = ts.reduce((s, r) => s + n(r.cost_usd), 0);
    return ts.map((r) => ({ type: r.ad_creative_type, cost_usd: n(r.cost_usd), share: tot ? n(r.cost_usd) / tot : null, impressions: n(r.impressions), conversions: n(r.conversions), sets: n(r.sets), ipm: n(r.impressions) ? (n(r.conversions) / n(r.impressions)) * 1000 : null, cpi_usd: n(r.conversions) ? n(r.cost_usd) / n(r.conversions) : null })).sort((a, b) => b.cost_usd - a.cost_usd);
  },
});

dash.calc('alPlay', {
  inputs: ['applovin_playables'],
  title: 'AppLovin: phễu playable (tổng)',
  description: 'Tổng impressions, người chạm (unique_interactions), người sang store (unique_redirects) của các playable và tỉ lệ từng bước.',
  fn: (pl) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const imp = pl.reduce((s, r) => s + n(r.impressions), 0);
    const ui = pl.reduce((s, r) => s + n(r.unique_interactions), 0);
    const ur = pl.reduce((s, r) => s + n(r.unique_redirects), 0);
    const er = pl.reduce((s, r) => s + n(r.black_view_error) + n(r.rendering_error) + n(r.runtime_error), 0);
    return [{ n: pl.length, impressions: imp, touchers: ui, redirects: ur, touch_rate: imp ? ui / imp : null, redirect_per_touch: ui ? ur / ui : null, redirect_per_impr: imp ? ur / imp : null, errors: er, error_rate: imp ? er / imp : null }];
  },
});

dash.calc('alDaily', {
  inputs: ['applovin_daily_campaign'],
  title: 'AppLovin: chuỗi theo ngày của campaign đang chạy',
  description: 'Campaign có chi ở ngày cuối của bảng; mỗi ngày (UTC): chi, impression, install, CPI (USD), IPM; ngày có thuộc cửa sổ kết luận (trong_cua_so_ket_luan) hay không; dưới 10 install = chưa đủ mẫu.',
  fn: (dc) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const last = dc.map((r) => r.day).sort().pop();
    const run = dc.filter((r) => r.day === last && n(r.cost_usd) > 0).sort((a, b) => n(b.cost_usd) - n(a.cost_usd))[0];
    if (!run) return [];
    return dc.filter((r) => r.campaign === run.campaign).sort((a, b) => (a.day < b.day ? -1 : 1)).map((r) => ({
      campaign: r.campaign, day: r.day, cost_usd: n(r.cost_usd), impressions: n(r.impressions), installs: n(r.installs), cpi: n(r.CPI_usd), ipm: n(r.IPM),
      in_window: r.trong_cua_so_ket_luan === 'True', low: (n(r.installs) || 0) < 10,
    }));
  },
});

dash.calc('alDailyStats', {
  inputs: ['alDaily'],
  title: 'AppLovin: CPI 7 ngày của campaign và hai ngưỡng',
  description: 'CPI 7 ngày = chi ÷ install của 7 ngày cuối trong cửa sổ kết luận. Ngưỡng tăng = 90% và ngưỡng giảm = 130% của CPI 7 ngày. Đếm trong các ngày xét (từ ngày đầu của 7 ngày tới ngày cuối của bảng) số ngày có từ 10 install mà CPI ≤ ngưỡng tăng hoặc > ngưỡng giảm; dưới 10 install = chưa đủ mẫu.',
  fn: (d) => {
    if (!d.length) return [];
    const win = d.filter((r) => r.in_window);
    const l7 = win.slice(-7);
    const cost = l7.reduce((s, r) => s + (r.cost_usd || 0), 0);
    const inst = l7.reduce((s, r) => s + (r.installs || 0), 0);
    const cpi7 = inst ? cost / inst : null;
    const up = cpi7 == null ? null : 0.9 * cpi7;
    const dn = cpi7 == null ? null : 1.3 * cpi7;
    const chk = d.filter((r) => r.day >= l7[0].day);
    const ok = (r) => !r.low && r.cpi != null;
    const upDays = chk.filter((r) => ok(r) && r.cpi <= up);
    const dnDays = chk.filter((r) => ok(r) && r.cpi > dn);
    return [{
      campaign: d[0].campaign, first_day: d[0].day, last_day: d[d.length - 1].day, last_window_day: win[win.length - 1].day, l7_from: l7[0].day, l7_to: l7[l7.length - 1].day,
      l7_cost: cost, l7_installs: inst, l7_cpi: cpi7, up_th: up, dn_th: dn, n_check: chk.length,
      up_n: upDays.length, up_day: upDays.length ? upDays[0].day : '', up_cpi: upDays.length ? upDays[0].cpi : null, up_installs: upDays.length ? upDays[0].installs : null,
      dn_n: dnDays.length, low_n: chk.filter((r) => r.low).length,
    }];
  },
});

/* ═════════ VÒNG ĐỜI & NHỊP CREATIVE ═════════ */
dash.calc('lcLaunch', {
  inputs: ['meta_launches_weekly'],
  title: 'Meta: số creative mới theo tuần',
  description: 'Tổng creative mới, số tuần có creative mới, tuần cao nhất và tuần cuối (tuần không có dòng = 0 creative mới).',
  fn: (lw) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const rows = lw.slice().sort((a, b) => (a.week < b.week ? -1 : 1));
    const pk = rows.reduce((a, b) => (n(b.new_creatives) > n(a.new_creatives) ? b : a), rows[0]);
    const last = rows[rows.length - 1];
    return [{ total: rows.reduce((s, r) => s + n(r.new_creatives), 0), weeks: rows.length, first_week: rows[0].week, peak_week: pk.week, peak_n: n(pk.new_creatives), last_week: last.week, last_n: n(last.new_creatives) }];
  },
});

dash.calc('lcNew', {
  inputs: ['meta_concentration_monthly'],
  title: 'Meta: tỉ trọng chi vào creative mới theo tháng',
  description: 'Số creative mới và tỉ trọng chi của chúng ở hai tháng đủ gần nhất (loại tháng cuối còn dở).',
  fn: (cm) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const rows = cm.slice().sort((a, b) => (a.month < b.month ? -1 : 1));
    const a = rows[rows.length - 2], b = rows[rows.length - 3];
    const first = rows[0];
    return [{ cur_month: a.month, cur_new: n(a.new_creatives), cur_share: n(a.share_spend_new_creatives), prv_month: b.month, prv_new: n(b.new_creatives), prv_share: n(b.share_spend_new_creatives), first_month: first.month, first_share: n(first.share_spend_new_creatives) }];
  },
});

dash.calc('lcBase', {
  inputs: ['meta_weekly_baseline'],
  title: 'Nền IPM tuần của Meta US',
  description: 'IPM nền tuần US: thấp nhất, cao nhất, tuần đầu và tuần cuối.',
  fn: (bl) => {
    const n = (v) => (v == null || v === '' ? null : Number.isFinite(+v) ? +v : null);
    const rs = bl.filter((r) => r.market === 'US' && n(r.IPM) !== null).sort((a, b) => (a.week < b.week ? -1 : 1));
    const lo = rs.reduce((a, b) => (n(b.IPM) < n(a.IPM) ? b : a), rs[0]);
    const hi = rs.reduce((a, b) => (n(b.IPM) > n(a.IPM) ? b : a), rs[0]);
    const last = rs[rs.length - 1];
    return [{ weeks: rs.length, lo_week: lo.week, lo: n(lo.IPM), hi_week: hi.week, hi: n(hi.IPM), last_week: last.week, last: n(last.IPM) }];
  },
});

dash.calc('t1Stats', {
  inputs: ['t1_counts_by_month'],
  title: 'Thay đổi cài đặt T1: số lần ghi nhận theo tháng và network',
  description: 'Tổng số thay đổi thật (n_thay_doi_that), tổng khởi tạo / bật lần đầu, tháng nhiều nhất và tách theo network ở tháng đó.',
  fn: (tc) => {
    const n = (v) => (v == null || v === '' ? 0 : Number.isFinite(+v) ? +v : 0);
    const byM = {};
    for (const r of tc) byM[r.month] = (byM[r.month] || 0) + n(r.n_thay_doi_that);
    const months = Object.keys(byM).sort();
    const pk = months.reduce((a, b) => (byM[b] > byM[a] ? b : a), months[0]);
    const at = (src) => tc.filter((r) => r.month === pk && r.source === src).reduce((s, r) => s + n(r.n_thay_doi_that), 0);
    return [{ real: tc.reduce((s, r) => s + n(r.n_thay_doi_that), 0), initial: tc.reduce((s, r) => s + n(r.n_bat_lan_dau_hoac_khoi_tao), 0), peak_month: pk, peak_n: byM[pk], peak_meta: at('meta'), peak_tiktok: at('tiktok'), peak_google: at('google'), months: months.length }];
  },
});

/* ═════════ NGUỒN & GIỚI HẠN ═════════ */
dash.calc('srcStats', {
  inputs: ['data_quality_flags', 'reconcile_tieouts'],
  title: 'Cảnh báo dữ liệu và đối chiếu: số lượng',
  description: 'Số cảnh báo (và số mức cao), số phép đối chiếu (và số phép không cộng được hoặc lệch có giải thích).',
  fn: (dq, rt) => [{
    flags: dq.length,
    high: dq.filter((r) => r.severity === 'cao').length,
    ties: rt.length,
    notadd: rt.filter((r) => /^KHÔNG CỘNG ĐƯỢC/.test(r.verdict || '')).length,
    gap: rt.filter((r) => /^LỆCH/.test(r.verdict || '')).length,
    ok: rt.filter((r) => /^đạt/.test(r.verdict || '')).length,
  }],
});
