/* draw-recs.js — tab Đề xuất: bảng Campaign, Creative asset và khối "Điều kiện bật lại" từ recs_all_table. Chỉ là đề xuất chờ người duyệt; trang không có nút thực thi. */
(function () {
  'use strict';
  const A = AA, F = A.f, M = A.m, W = A.where;
  const NET = { Meta: 0, TikTok: 1, 'Google UAC': 2, AppLovin: 3 };
  const REOPEN = 'Điều kiện bật lại';
  const num = (r) => +String(r.id).slice(1);

  dash.draw('rc_banner', (el) => {
    const st = A.rows('recStats'), gs = A.rows('ggStat');
    if (!st || !gs) return A.wait(el);
    const r = st[0], g = gs[0];
    const m = (f, text) => M(text, { s: 'recStats', f, r: 0 });
    const gm = (f, text) => M(text, { s: 'ggStat', f, r: 0 });
    A.put(el, A.h('b', { class: 'bn-h', text: 'Đề xuất chờ người duyệt, không phải lệnh. ' }), m('props', F.n0(r.props)), ' đề xuất: ', m('p1', F.n0(r.p1)), ' P1, ', m('p2', F.n0(r.p2)), ' P2, ', m('p3', F.n0(r.p3)), ' P3 (',
      m('camp', F.n0(r.camp)), ' ở cấp campaign, ', m('asset', F.n0(r.asset)), ' ở cấp creative asset), cộng ', m('reopen', F.n0(r.reopen)), ' điều kiện bật lại ở khối riêng, không phải đề xuất cho campaign đang chạy. Trang không có nút thực thi và không kết nối với network. Google UAC: ',
      gm('paused', F.n0(g.paused)), '/', gm('total', F.n0(g.total)), ' campaign đang PAUSED nên không có đề xuất.');
  });

  const recTable = (name, type) => dash.draw(name, (tb) => {
    const rc = A.rows('recs_all_table');
    if (!rc) return;
    const reopen = type === REOPEN;
    const rows = rc.filter((r) => r.type === type).sort((a, b) => ((NET[a.network] ?? 9) - (NET[b.network] ?? 9)) || (a.priority < b.priority ? -1 : a.priority > b.priority ? 1 : 0) || num(a) - num(b));
    if (!rows.length) return A.empty(tb, reopen ? 7 : 8, 'Không có mục nào ở khối này.');
    const cols = A.cols(name, {
      priority: (r) => A.h('span', { class: 'prio ' + String(r.priority).toLowerCase(), text: r.priority }),
      group: (r) => A.clean(String(r.group_label || r.group || '—').replace(/`/g, '')),
      campaign: (r) => A.h('span', null, A.clean(r.campaign), reopen ? [' ', A.tag('điều kiện bật lại', 'warn')] : /ACTIVE/.test(r.campaign || '') ? [' ', A.tag('đang chạy', 'pos')] : null),
      expected: (r) => A.h('span', { class: 'two' }, A.clean(r.expected_metric), A.h('small', { text: 'Mốc đo: ' + A.clean(r.checkpoint) })),
    });
    A.fill(tb, rows, cols, { key: (r) => A.keyOf(r.id), group: (r) => r.network });
  });
  recTable('tb_rec_camp', 'Campaign');
  recTable('tb_rec_asset', 'Creative asset');
  recTable('tb_rec_reopen', REOPEN);
})();
