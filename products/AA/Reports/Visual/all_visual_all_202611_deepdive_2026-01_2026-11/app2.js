/* app2.js — bộ lọc của các tab pha 2. Chỉ gắn trình lắng nghe; nội dung do dash.draw vẽ. */
(function () {
  'use strict';
  const wire = (ids, names) => {
    for (const id of ids) {
      const el = document.getElementById(id);
      if (el) el.addEventListener('change', () => names.forEach((n) => dash.draw(n)));
    }
  };
  wire(['f-ct-net', 'f-ct-out'], ['tb_ct', 'ct_count']);
  wire(['f-fr-net', 'f-fr-out'], ['c_gallery']);
})();
