/* app.js — nối tab, sắp xếp bảng và bộ lọc. Chỉ gắn trình lắng nghe và đổi hidden / aria; mọi nội dung do dash.draw vẽ. */
(function () {
  'use strict';
  const A = AA;
  A.initTabs();
  A.wireSort();
  const redo = () => { A.t1.limit = 80; dash.draw('tb_t1_events'); dash.draw('t1_count'); };
  for (const id of ['f-t1-src', 'f-t1-cat', 'f-t1-imp']) {
    const el = document.getElementById(id);
    if (el) el.addEventListener('change', redo);
  }
  const more = document.getElementById('t1-more');
  if (more) more.addEventListener('click', () => { A.t1.limit += 100; dash.draw('tb_t1_events'); dash.draw('t1_count'); });
  /* tab Phần 2 (nội dung, khung hình, đề xuất) gắn thêm ở các tệp riêng nếu có */
  if (A.after) for (const fn of A.after) fn();
})();
