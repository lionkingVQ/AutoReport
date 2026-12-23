#!/usr/bin/env python3
"""Tự kiểm cổng của TRANG BỔ TƯƠNG TÁC — đục lỗ có chủ ý rồi đòi cổng đỏ ĐÚNG CHỖ.

    python scripts/ua_portfolio/explore_selftest.py --period 2026-07
    python scripts/ua_portfolio/explore_selftest.py --period 2026-07 --fast   # bỏ nhóm mở trình duyệt

VÌ SAO CÓ BỘ RIÊNG, KHÔNG GỘP VÀO `selftest.py`. Bộ kia đục lỗ trên TRANG TĨNH đã dựng: nó cần
`blocks.document(ctx)` chạy được. Cổng của trang bổ phải chứng minh được nó biết đỏ **ngay cả khi
trang bổ chưa dựng xong** — nếu không thì hai việc (dựng trang / dựng cổng) khoá chân nhau, và cổng
chỉ được viết sau khi trang đã sai rồi. Vì vậy mọi phép ở đây chạy trên một TRANG MẪU TỐI THIỂU do
chính file này dựng trong thư mục tạm.

TRANG MẪU LÀ MỘT BẢN GIẢ, KHÔNG PHẢI ĐƯỜNG SỐ THỨ HAI. Nó nhúng đúng gói lá của
`explore.leaf_payload`, mang đúng những móc DOM mà `explore_gate` đọc, và có một hàm gộp JS dịch
từng dòng từ `explore.agg`. Vai của nó chỉ là *vật thí nghiệm*: mỗi phép đục lỗ phá đúng một điều
khoản rồi xem cổng có kêu. Bản thật do `explore_page.py` / `explore_blocks.py` dựng; trang mẫu này
đồng thời là bản đọc được của hợp đồng DOM — chỗ nào bản thật lệch khỏi nó thì cổng nói ra tên móc.

TÁM nhóm (`group_a` … `group_h`) — dòng này từng ghi "Sáu nhóm" trong khi nhóm G đã có mặt ngay ở
mục cuối danh sách bên dưới, tức tài liệu tự nói ngược chính đoạn văn của nó. Thêm nhóm thì sửa cả
con số này:

  A · SỐ         — gói nhúng và hàm gộp JS (payload, aggAll). Đây là nhóm phải xong TRƯỚC khi vẽ
                   một pixel nào: số sai thì trang càng đẹp càng nguy hiểm.
  B · KHUÔN      — hero, 4 nút điểm đầu, radio kỳ đối chiếu, bảng lớp 1, chữ trong DOM.
  C · CHỮ        — bảng mẫu câu (`NOTE_TPL`): có mẫu số, ngắn, và KHÔNG có từ nhân quả.
  D · TRANG THẬT — tắt JS, sáu đường bổ bấm thật, bản artifact.
  E · SÂN NODE   — đục lỗ trên TRANG THẬT đã dựng: xếp lớp, dây nối, kéo–phóng, và luật "màn hình
                   mở trang chỉ có bốn node chỉ số". Nhóm này KHÔNG dùng trang mẫu — sân node là
                   thứ chỉ tồn tại ở bản thật, và một trang mẫu dựng lại nó sẽ là bản thứ hai của
                   chính phép xếp cây đang cần soi.
  F · NHÂN TỬ    — bốn phép của chiều Nhân tử (LMDI · Mix-vs-Rate · nhân tử tổng · bảng khai),
                   đục lỗ trên TRANG THẬT và trên BẢNG KHAI. Cùng lý do với nhóm E, thêm một lý
                   do riêng: bảng khai không nằm trong HTML nên không đục bằng str.replace được,
                   mà đó lại đúng là chỗ phép so byte của cổng (17) mù.
  G · PHẠM VI    — bốn phép mới của 28/08/2026: phạm vi tử số/mẫu số (22) · ba nhánh của `Re` (23)
                   · một cái tên hai đường số (24) · ba lỗi giao diện của bậc sâu nhất (25). Nhóm
                   này thêm dạng đòn thứ ba: đục thẳng vào GÓI LÁ, vì `orders_app` là một CỘT chứ
                   không phải một dòng JS nào `str.replace` chạm tới được.
  H · DÒNG TỈ SỐ — bốn phép mới của 01/09/2026: ba số trên một dòng tự khép (26) · mẫu số in ra là
                   mẫu số PHÉP CHIA ĐÃ DÙNG chứ không phải mức gộp của node (27) · tương phản của
                   phần chữ mới (28) · hai bộ dựng in cùng một chuỗi (29). Nhóm này lấp BA VÙNG MÙ
                   đo được: tới trước nó, `node_lines`, phép (14) và các phép (12)(13)(15)(16)
                   KHÔNG có một đòn nào — tức phép duy nhất đọc hai dòng tỉ số chưa từng bị chứng
                   minh là còn răng, và nó đã mất răng thật (xem `group_h`).
"""
from __future__ import annotations

import argparse
import concurrent.futures as _cf
import io
import json
import os
import re
import sys
import tempfile
import threading as _threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import blocks as B  # noqa: E402
import data as D  # noqa: E402
import render as R  # noqa: E402
import metric_labels as ML  # noqa: E402
import explore as X  # noqa: E402
import explore_blocks as XB  # noqa: E402
import explore_gate as EG  # noqa: E402
import run as RUN  # noqa: E402

PASS, FAILM = "✓", "✗"
_res: list = []

# BỘ SÂN CỦA TRANG ĐANG ĐỤC LỖ — `None` = trang đủ bộ (tên file không hậu tố).
#
# VÌ SAO CÓ (04/09/2026). Tới lượt này mọi đòn lấy `page_of(label)` không tham số, tức
# CHỈ đục được bản đủ bộ. Trang một sân (`--stages biz`, và sắp tới là `--stages arppu`) vì vậy có
# cổng soi nhưng KHÔNG có đòn nào chứng minh cổng ấy còn răng trên nó — mà bộ đục lỗ chính là thứ
# duy nhất phân biệt "cổng đang canh" với "cổng không bao giờ khớp". Sân mới lên trang trước khi bộ
# đục lỗ với tới nó là đúng thứ tự đã sinh ra mọi vùng mù của bộ này.
_ONLY: tuple | None = None


def page_of(label: str) -> Path:
    """Trang bổ của BỘ SÂN đang đục lỗ."""
    return EG.page_paths(label, _ONLY)[0]


def tables_of(label: str) -> Path:
    """File bảng lớp 1 của BỘ SÂN đang đục lỗ."""
    return EG.tables_path(label, _ONLY)


def has_kind(label: str, kind: str) -> bool:
    """Trang đang đục lỗ có sân nào thuộc VŨ TRỤ SỐ này không."""
    return bool(EG.stages_of_kind(label, kind))


def max_node_lines(label: str) -> int:
    """Số dòng tỉ số NHIỀU NHẤT mà một sân trên trang này khai — vài đòn cần ≥2 mới đục được."""
    return max((len((st.get("cfg") or {}).get("node_lines") or []) for st in EG.stages(label)),
               default=0)


def no_bia(group: str, name: str, why: str) -> None:
    """Đòn này KHÔNG CÓ BIA trên trang đang đục — nói ra, không tính là hỏng.

    Cùng luật với phép (27) và (31) của cổng: "phép kiểm không có bia trên trang này thì NÓI RA,
    không đỏ". Trang một sân là ca có thật của luật ấy — đòn nhắm sân UA không có gì để bắn trên
    trang chỉ có sân Business, và ngược lại. Bắt nó phải đỏ ở đó là bắt nó bịa; để nó báo HỎNG thì
    một lượt `--stages` sạch cũng đọc ra như một lượt hỏng, và người chạy sẽ thôi đọc dòng tổng kết.
    """
    print(f"    [{group}] {name}: KHÔNG CÓ BIA trên trang này ({why}) — đòn vẫn còn răng trên "
          f"trang có bia, xem `no_bia`")


def ns_of(label: str) -> str:
    """Tiền tố id của sân ĐẦU TIÊN có mặt trên trang đang đục lỗ.

    Ba phép (6)/(10)/(11) nhận `ns` để biết khoanh theo sân nào; bỏ trống thì chúng rơi về sân đầu
    của SỔ, và trên trang một sân không chứa sân đó thì Playwright chờ `#<sân>-canvas` tới hết giờ
    rồi ném — bộ đục lỗ chết giữa chừng thay vì nói ra là bia nằm ở trang khác.
    """
    sts = EG.stages(label)
    return sts[0]["ns"] if sts else EG._first_reg()["ns"]


def rec(group: str, name: str, ok: bool, detail: str = "") -> bool:
    _res.append((group, name, ok, detail))
    print(f"  {PASS if ok else FAILM} [{group}] {name}"
          + (f" — {detail}" if detail and not ok else ""))
    return ok


def expect_red(group: str, name: str, errs: list, want: str) -> bool:
    """Đục lỗ phải làm cổng đỏ ĐÚNG CHỖ — đỏ vì lý do khác cũng là cổng chưa đúng."""
    hit = [e for e in errs if want in e]
    return rec(group, name, bool(hit),
               "cổng KHÔNG kêu" if not errs
               else f"đỏ nhưng không phải vì '{want}': {errs[0][:100]}")


def expect_stop(group: str, name: str, fn, want: str) -> bool:
    """Đục lỗ phải làm hàm DỪNG SẠCH ngay lúc dựng, kèm đúng lý do.

    Khác `expect_red`: có những điều khoản không đợi tới cổng được — dựng ra một trang mà node gộp
    trùng mã (hoặc trùng nhãn) với một giá trị thật là đã ghi ra đĩa một trang cộng nhầm hai rổ.
    Chỗ chặn đúng là lúc dựng, và phép kiểm phải đòi ĐÚNG chỗ đó.
    """
    try:
        fn()
    except SystemExit as e:
        return rec(group, name, want in str(e), f"dừng nhưng không phải vì '{want}': {str(e)[:120]}")
    except Exception as e:  # noqa: BLE001
        return rec(group, name, False, f"ném {type(e).__name__} chứ không dừng sạch: {str(e)[:100]}")
    return rec(group, name, False, "KHÔNG dừng — trang vẫn được dựng ra")


# ═══════════════════════════════════════════════════════════ trang mẫu tối thiểu
# Bảng mẫu câu ĐẠT luật, dùng làm mốc dương cho nhóm C. Mỗi mẫu: có `{n}`, ≤240 ký tự, ≤2 mệnh đề,
# không từ nhân quả. Bản thật khai ở `explore_blocks.NOTE_TPL`.
NOTE_TPL_OK = {
    "share": "Chiếm {p}% số của thẻ cha, trên {n} lát.",
    "delta": "Đổi {d} so kỳ đối chiếu, trên {n} lát ghép.",
    "level": "Ba thẻ đầu gom {p}% mức đổi, trên {n} lát ghép.",
    "thin": "Mẫu mỏng — chỉ {n} lát ghép, chưa đủ để nhận xét.",
}

DIM_LABEL = {"cat": "Nhóm ngôn ngữ", "team": "Đội ngũ", "mkt": "Thị trường", "prod": "Sản phẩm",
             "plat": "Nền tảng", "mix": "Mua / tự đến"}

CSS = """
:root{--ink-1:#0C0C0D;--ink-2:#5B5B60;--ink-3:#A8A8AE;--pap:#FBFAF7}
body{background:var(--pap);color:var(--ink-1);font-family:system-ui,sans-serif;margin:0;padding:24px}
.card{display:block;text-align:left;border:1px solid var(--ink-3);background:none;padding:8px;
      transition:border-color .18s ease}
.card:focus-visible,.dim:focus-visible,.root:focus-visible,.crumb:focus-visible{outline:2px solid var(--ink-1)}
.note{color:var(--ink-2);margin:4px 0 0}
.card .note{max-height:0;overflow:hidden;transition:max-height .18s ease}
.card:hover .note,.card:focus-within .note{max-height:6em}
.dim[disabled]{color:var(--ink-3)}
.why{display:block;font-size:.8em}
html.js .reveal{opacity:0;transition:opacity .2s ease}
html.js .reveal.in{opacity:1}
table{border-collapse:collapse}
td,th{border-bottom:1px solid var(--ink-3);padding:2px 8px}
@media (prefers-reduced-motion: reduce){*{transition:none!important;animation:none!important}}
"""

# Hàm gộp bên JS — DỊCH TỪNG DÒNG từ `explore.agg`, và `explore.agg` đã được `explore.check_payload`
# chứng minh bằng oracle `common.paired_sum`. Ba chỗ dễ dịch sai, viết đúng ngay từ đầu:
#   · `typeof x === 'number'` chứ KHÔNG phải `isFinite(x)` — `isFinite(null)` trả `true` bên JS nên
#     lát thiếu số sẽ được cộng như 0;
#   · tập ghép chỉ cộng khi CẢ HAI kỳ có số (`&&`, không phải `||`);
#   · bốn cặp tỉ số đòi ĐỦ CẢ BỐN số (tử, mẫu, hai kỳ) — cộng riêng rồi chia đã cho ra "tỉ trọng
#     mua 105,6%".
JS = r"""
(function(){
  document.documentElement.classList.add('js');
  var P = JSON.parse(document.getElementById('uax-data').textContent);
  var TPL = __TPL__;
  var DIMS = ['cat','team','mkt','prod','plat','mix'];
  var DIMLAB = __DIMLAB__;
  var LIST = {cat:P.meta.cats, team:P.meta.teams, mkt:P.meta.mkts, prod:P.meta.prods,
              plat:P.meta.plats};

  function num(x){ return (typeof x === 'number' && isFinite(x)) ? x : null; }

  /* MỘT thân hàm số học, HAI sân buộc vào. Chép thân hàm ra lần thứ hai cho sân Business thì mọi
     phép đục lỗ của nhóm A chỉ còn thử một bản — và bản kia lặng lẽ không ai canh. */
  function aggOn(P, filters, lang){
    var FIELDS = P.meta.fields, RP = P.meta.ratio_pairs;
    var row = {};
    function add(k,v){ row[k] = (row[k]||0) + v; }
    function bump(k){ row[k] = (row[k]||0) + 1; }
    for (var s=0; s<P.slices.length; s++){
      var leaf = P.slices[s];
      if (lang && lang !== 'ALL' && leaf.cat !== lang) continue;
      var ok = true, d;
      for (d in filters){ if (leaf[d] !== filters[d]) { ok = false; break; } }
      if (!ok) continue;
      var v = leaf.v; bump('n_ok');
      for (var i=0;i<FIELDS.length;i++){
        /* GÓI CỦA SÂN BUSINESS LÀ GÓI THƯA — bộ dựng lát bỏ hẳn trường rỗng cả ba kỳ để gói
           không phình. Gói của sân UA thì lát nào cũng đủ bốn trường, nên `v[f][0]` chạy tốt
           suốt và chỉ vỡ khi buộc vào gói thứ hai. Bản thật (`explore_page`) đọc bằng `.get`
           từ bước 3; bàn đục lỗ phải soi ĐÚNG hành vi đó, không thì nó thử một luật khác. */
        var f = FIELDS[i], vf = v[f];
        if (!vf) continue;
        var cur = num(vf[0]);
        if (cur !== null){ add(f+'_cur', cur); bump(f+'_n'); }
        for (var j=0;j<2;j++){
          var other = (j===0?'pop':'yoy'), base = num(vf[j+1]);
          if (base !== null) add(f+'_'+other, base);
          if (cur!==null&&base!==null){/*PAIR*/ add(f+'_cur_vs_'+other,cur); add(f+'_'+other+'_paired',base); bump(f+'_pair_'+other); }
        }
      }
      for (var k=0;k<RP.length;k++){
        var a = RP[k][0], b = RP[k][1];
        var va = v[a], vb = v[b];
        if (!va || !vb) continue;
        var ca = num(va[0]), cb = num(vb[0]);
        if (ca !== null && cb !== null){
          add('r_'+a+'_'+b+'_cur_a', ca); add('r_'+a+'_'+b+'_cur_b', cb);
          bump('r_'+a+'_'+b+'_n_cur');
        }
        for (var j2=0;j2<2;j2++){
          var o2 = (j2===0?'pop':'yoy'), oa = num(va[j2+1]), ob = num(vb[j2+1]);
          if (ca===null||cb===null||oa===null||ob===null) continue;
          add('r_'+a+'_'+b+'_'+o2+'_a', oa); add('r_'+a+'_'+b+'_'+o2+'_b', ob);
          bump('r_'+a+'_'+b+'_n_'+o2);
        }
      }
    }
    return row;
  }
  function agg(filters, lang){ return aggOn(P, filters, lang); }

  function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')
                     .replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
  function vn(x, dec){
    if (x === null || x === undefined) return '—';
    var neg = x < 0, v = Math.abs(x), f = dec ? v.toFixed(dec) : String(Math.round(v));
    var parts = f.split('.'), s = parts[0], out = '', c = 0;
    for (var i=s.length-1;i>=0;i--){ out = s[i] + out; c++; if (c%3===0 && i>0) out = '.' + out; }
    return (neg?'−':'') + out + (parts[1] ? (',' + parts[1]) : '');
  }
  function fill(t, o){ return t.replace(/\{(\w+)\}/g, function(m,k){
      return (o[k] === undefined ? '—' : o[k]); }); }

  /* THANG IN CỦA MỘT TRƯỜNG — dịch từng dòng từ `explore_page.fmtVal`. Danh sách trường tiền
     KHÔNG gõ ở đây: nó là `cfg.money` của chính sân, truyền vào lúc dựng trang mẫu. Trước
     04/09/2026 trang mẫu in MỌI trường bằng `vn()` trần, tức `spend` ra `784.738.053` trong khi
     bản thật in `784,7 tr` — hai bản đọc hai thang cho cùng một trường. Không ai thấy suốt nhiều
     lượt vì cổng chỉ soi điểm đầu THỨ NHẤT (`total`, không phải tiền); ngày cổng soi cả bốn điểm
     đầu thì trang mẫu đỏ 42 dòng, và đỏ ĐÚNG — bàn đục lỗ đang nói sai hợp đồng nó phải làm mẫu. */
  var MONEY = __MONEY__;
  function isMoney(f){ return MONEY.indexOf(f) >= 0; }
  function fval(f, x){
    if (x === null || x === undefined) return '—';
    return isMoney(f) ? (vn(x/1e6, 1) + ' tr') : vn(x);
  }

  var state = {i:'total', c:'pop', p:[], dim:null};
  var crumbEl = document.getElementById('uax-crumbs');
  var curEl   = document.getElementById('uax-cur');
  var dimEl   = document.getElementById('uax-dims');
  var kidEl   = document.getElementById('uax-children');
  var noteEl  = document.getElementById('uax-note');

  function filters(){ var f={}; for (var i=0;i<state.p.length;i++) f[state.p[i][0]] = state.p[i][1]; return f; }
  function label(d,v){ var L = LIST[d]||[]; for (var i=0;i<L.length;i++) if (L[i].code===v) return L[i].label; return v; }
  function cellVal(f){ return agg(f,null)[state.i+'_cur']; }
  function childVal(f,d,v){ var g={},k; for(k in f) g[k]=f[k]; g[d]=v; return agg(g,null)[state.i+'_cur']; }
  function nPair(f){ return agg(f,null)[state.i+'_pair_'+state.c] || 0; }

  /* `fld` là TRƯỜNG mà con số của thẻ đang đo — không phải lúc nào cũng `state.i`: bậc `mix` in
     `ads`/`organic` trong khi chỉ số đang xem vẫn là `total`. Lấy `state.i` cho cả hai là chọn
     thang theo chỉ số đang xem thay vì theo con số đang in. */
  function card(d,v,lab,fld,val,npair,share){
    return '<button class="card child" type="button" data-d="'+esc(d)+'" data-v="'+esc(v)+'">'
      + '<span class="card-lab">'+esc(lab)+'</span>'
      + '<span class="card-num">'+fval(fld,val)+'</span>'
      + '<span class="note">'+esc(fill(TPL.share,{p:vn(share,1),n:npair}))+'</span></button>';
  }

  function drawKids(d){
    var f = filters(), out = '', tot = cellVal(f) || 0;
    if (d === 'mix'){
      ['ads','organic'].forEach(function(m){
        var r = agg(f,null);
        out += card('mix', m, DIMLAB.mix + ' · ' + m, m, r[m+'_cur'],
                    r[m+'_pair_'+state.c]||0, tot ? (r[m+'_cur']||0)/tot*100 : null);
      });
    } else {
      var L = LIST[d];
      for (var i=0;i<L.length;i++){
        var v = L[i].code, g = {}, k;
        for (k in f) g[k] = f[k];
        g[d] = v;
        var r = agg(g,null);
        if (!r.n_ok) continue;
        out += card(d, v, L[i].label, state.i, childVal(f,d,v), r[state.i+'_pair_'+state.c]||0,
                    tot ? (childVal(f,d,v)||0)/tot*100 : null);
      }
    }
    kidEl.innerHTML = out;
    /* Dây nối: mỗi node con một sợi. Trang mẫu không xanh, không đẹp — nó chỉ giữ ĐÚNG HỢP
       ĐỒNG mà cổng đọc, ở đây là "số dây không được ít hơn số node con". */
    var sv = document.getElementById('uax-edges');
    if (sv) sv.innerHTML = kidEl.querySelectorAll('button.card').length
      ? new Array(kidEl.querySelectorAll('button.card').length + 1)
          .join('<path class="nvedge" d="M0 0 L10 10"></path>')
      : '';
    [].forEach.call(kidEl.querySelectorAll('button.card'), function(b){
      b.addEventListener('click', function(){
        if (b.dataset.d === 'mix'){ state.i = b.dataset.v; render(); return; }
        state.p.push([b.dataset.d, b.dataset.v]); state.dim = null; render();
      });
    });
  }

  function crumbHTML(step,i){
    return '<button class="crumb" type="button" data-k="'+i+'">'+esc(label(step[0],step[1]))+'</button>';
  }

  function render(){
    var f = filters();
    crumbEl.innerHTML = '<button class="crumb" type="button" data-k="-1">Cả danh mục</button>'
                      + state.p.map(crumbHTML).join('');
    curEl.setAttribute('data-i', state.i);
    curEl.querySelector('.card-num').textContent = fval(state.i, cellVal(f));
    noteEl.textContent = fill(TPL.level, {p: vn(100,1), n: nPair(f)});
    var html = '';
    for (var i=0;i<DIMS.length;i++){
      var d = DIMS[i], used = (d !== 'mix') && (f[d] !== undefined);
      var why = used ? ('Đã bổ theo chiều này ở bậc trên: ' + label(d, f[d])) : '';
      html += '<button class="dim" type="button" data-d="'+d+'"'
            + (used ? ' disabled data-why="'+esc(why)+'"' : '')
            + '><span class="dimlab">'+esc(DIMLAB[d])+'</span>'
            + (used ? '<span class="why">'+esc(why)+'</span>' : '')
            + '</button>';
    }
    dimEl.innerHTML = html;
    [].forEach.call(dimEl.querySelectorAll('button.dim'), function(b){
      b.addEventListener('click', function(){ state.dim = b.dataset.d; render(); });
    });
    [].forEach.call(crumbEl.querySelectorAll('button.crumb'), function(b){
      b.addEventListener('click', function(){
        state.p = state.p.slice(0, +b.dataset.k + 1); state.dim = null; render();
      });
    });
    kidEl.innerHTML = '';
    if (state.dim) drawKids(state.dim);
    /* Trạng thái ở URL: gửi link là gửi đúng chỗ đang đứng. Trang mẫu gán `location.hash` thay cho
       `history.pushState` vì bản thật chạy trên http còn trang mẫu chạy trên file:// — pushState
       trên file:// bị chặn ở vài phiên bản Chromium, và cổng chỉ đọc `location.hash`. */
    location.hash = 'i='+state.i+'&c='+state.c+'&p='
                  + state.p.map(function(s){ return s[0]+':'+s[1]; }).join('!');
    [].forEach.call(document.querySelectorAll('.reveal'), function(e){ e.classList.add('in'); });
  }

  /* Bấm node gốc là MỞ lớp đầu tiên — không phải chỉ đổi chỉ số rồi đứng yên. Trước
     25/08/2026 trên trang thật lớp con hiện sẵn lúc nạp nên chuyện này không lộ ra; nay màn hình
     đầu trống trơn, nên cú bấm đầu tiên phải sinh ra lớp con. */
  [].forEach.call(document.querySelectorAll('button.root'), function(b){
    b.addEventListener('click', function(){
      state.i = b.dataset.i; state.p = []; state.dim = DIMS[0]; render();
    });
  });
  [].forEach.call(document.querySelectorAll('input[name="x-cmp"]'), function(r){
    r.addEventListener('change', function(){ state.c = r.value; render(); });
  });
  /* @themebtn:start */
  var tb = document.getElementById('tt');
  if (tb) tb.addEventListener('click', function(){
    var d = document.documentElement;
    d.dataset.theme = (d.dataset.theme === 'dark' ? 'light' : 'dark');
  });
  /* @themebtn:end */
  window.__UAX = {
    agg: agg,
    aggAll: function(specs){
      return (specs || []).map(function(s){ return agg(s.f || {}, s.l); });
    },
    state: function(){ return JSON.parse(JSON.stringify(state)); }
  };
  /* MỌI SÂN NGOÀI SÂN ĐẦU SỔ. Cổng đòi `window.__<NS>.aggAll` MỘT LƯỢT MỖI SÂN từ 27/08/2026
     (phép (2)), nên trang mẫu phải phơi đủ — thiếu một sân thì ba phép của nhóm A đỏ vì BÀN ĐỤC
     LỖ thiếu, chứ không phải vì luật nào bị phá, và người đọc cổng đi tìm sai chỗ.

     LẶP THEO SỔ ĐĂNG KÝ, KHÔNG GÕ TÊN SÂN. Bản trước gõ thẳng `uab-data` và `window.__UAB`, nên
     sân thứ ba lên trang thật mà bàn đục lỗ vẫn hai sân: cổng báo `[thiếu] trang không phơi
     window.__UAP.aggAll()` ở đúng phép mà cả nhóm A dựa vào để chạy tiếp (nhóm A `return` sớm khi
     baseline đỏ). Gói lá tra theo `pack` chứ không theo `ns` — hai sân cùng vũ trụ đọc CHUNG một
     gói, và trang chỉ nhúng một bản của nó. */
  var MORE = __MORE__;
  MORE.forEach(function(s){
    var el = document.getElementById(s.pack + '-data');
    if (!el) return;
    var PB = JSON.parse(el.textContent);
    window['__' + s.ns.toUpperCase()] = {
      agg: function(f, l){ return aggOn(PB, f, l); },
      aggAll: function(specs){
        return (specs || []).map(function(x){ return aggOn(PB, x.f || {}, x.l); });
      },
      state: function(){ return {i: s.root, c: 'pop', p: [], dim: null}; }
    };
  });
  render();
})();
"""


def fake_slices() -> dict:
    """Lát TỰ DỰNG để thử những nhánh dữ liệu thật của kỳ không chạm tới.

    Đo trên kỳ 2026-07: 180/180 lát đều có `total`, `ads`, `spend` ở cả ba kỳ, nên luật "tỉ số ở kỳ
    đối chiếu đòi ĐỦ CẢ BỐN SỐ (tử, mẫu, hai kỳ)" KHÔNG BAO GIỜ được thử — bỏ hẳn luật đó khỏi hàm
    gộp JS thì cổng vẫn xanh, rồi vỡ ở kỳ đầu tiên có lát khuyết trường. Lát 1 dưới đây khuyết đúng
    `organic.cur` nhưng vẫn có `organic.pop` và cả hai kỳ của `ads`: bản đúng phải BỎ cặp
    (organic, ads) ở kỳ liền kỳ, bản bỏ luật thì cộng nó vào.

    Mã sản phẩm / thị trường / nền tảng lấy từ sổ khai lúc chạy (nhãn phải tra được, danh mục đổi
    thì phép kiểm vẫn chạy); chỉ các con số là dựng.
    """
    apps = list(C.lang_of_product())[:2]
    if len(apps) < 2:
        raise SystemExit("[lát tay] sổ nhóm ngôn ngữ có dưới 2 sản phẩm")
    import registry as REG
    mkt, plat = REG.market_codes()[0], D.PLATFORMS[0]
    return {
        f"{apps[0]}|{plat}|{mkt}": {
            "state": "ok",
            "total": {"cur": 100.0, "pop": 80.0, "yoy": 70.0},
            "ads": {"cur": 40.0, "pop": 20.0, "yoy": 18.0},
            "organic": {"pop": 60.0, "yoy": 52.0},
            "spend": {"cur": 500.0, "pop": 400.0}},
        f"{apps[1]}|{plat}|{mkt}": {
            "state": "ok",
            "total": {"cur": 10.0, "pop": 9.0},
            "ads": {"cur": 5.0},
            "organic": {"cur": 5.0, "pop": 4.0},
            "spend": {"cur": 20.0, "pop": 18.0}},
    }


def _l1(dim: str, roll: dict, head: dict) -> str:
    """Một bảng lớp 1 — dựng bằng ĐÚNG `blocks.dim_table` mà trang tĩnh dùng.

    Đây là chỗ luật "hai trang không được nói hai số" được thi hành: bảng lớp 1 của trang bổ là bản
    đọc được khi tắt JS, và nó phải là cùng một bảng với trang tĩnh chứ không phải bảng dựng lại.
    """
    if dim == "mix":
        rows = [[ML.en("ads"), C.vn(head.get("ads_cur"))],
                [ML.en("organic"), C.vn(head.get("organic_cur"))],
                [ML.en("total"), C.vn(head.get("total_cur"))]]
        body = R.table([("Phần", "l"), (ML.en("total"), "r")], rows, "num")
    else:
        level = EG.DIM_LEVEL[dim]
        body = B.dim_table(RUN.dim_rows(roll, level, "pop"), "pop", DIM_LABEL[dim])
    return (f'<details class="l1 reveal" data-dim="{dim}" open><summary>Lớp 1 · '
            f"{DIM_LABEL[dim]}</summary>{body}</details>")


def build_fixture(label: str, raw: dict | None = None) -> dict:
    """Trang mẫu tối thiểu + bản artifact của nó. Trả {'html','frag','art','payload','tpl'}.

    `raw` thay bộ lát của kỳ bằng lát TỰ DỰNG — dùng cho những luật mà dữ liệu thật không thử được
    (xem `fake_slices`). Mọi thứ còn lại giữ nguyên, kể cả bảng lớp 1, để trang mẫu vẫn tự nhất quán.
    """
    S = D.load_slices(label)
    ov = S["ov"] if raw is None else dict(S["ov"], slices=raw)
    # Trang mẫu phải mang ĐÚNG bộ khoá mà trang thật mang, kể cả khối `usage` — thiếu nó thì
    # `stale_note` so gói của trang mẫu với gói Python sinh hôm nay rồi kết luận "trang cũ", và
    # đòn A1 báo đỏ vì một lý do KHÔNG PHẢI lỗi (đo 13/09/2026: cùng 216 lát, cùng mọi danh sách
    # giá trị, chỉ khác đúng một khối).
    payload = X.leaf_payload(ov, usage=S.get("usage"))
    roll = D.rollups(ov, "ALL")
    head = D.head_row(roll)
    meta = "".join(f"<dt>{R.esc(k)}</dt><dd>{R.esc(v)}</dd>" for k, v in zip(
        B.META_FIELDS, ("Leader MKT - Thân", "Claude Code", label[:10], "Cả danh mục",
                        "Lát của bộ báo cáo tuần")))
    roots = "".join(
        f'<button class="root" type="button" data-i="{m}">{R.esc(ML.en(m))}</button>'
        for m in EG.ROOT_METRICS)
    dims = "".join(f'<button class="dim" type="button" data-d="{d}">'
                   f'<span class="dimlab">{R.esc(DIM_LABEL[d])}</span></button>' for d in EG.DIMS)
    # Thanh tab của TRANG MẪU sinh từ đúng bảng khai `explore_blocks.TABS` — gõ lại ba nhãn ở đây
    # là dựng một trang mẫu hợp lệ theo hợp đồng CŨ, rồi mọi phép đục lỗ phía dưới thử một hợp đồng
    # đã hết hiệu lực. Trang mẫu chỉ dựng những pane nó thật sự có (`ua` + `info`), đúng luật
    # "một nút tab ứng một pane".
    # TRANG MẪU PHẢI CÓ ĐỦ SỐ SÂN MÀ CỔNG ĐANG SOI. Từ 27/08/2026 cổng chạy một lượt mỗi sân và
    # đòi cả gói lá lẫn `window.__<NS>.aggAll` — bàn đục lỗ thiếu một sân thì ba phép của nhóm A đỏ
    # vì BÀN thiếu, không phải vì luật bị phá, và năm phép sau nó không bao giờ chạy (nhóm A
    # `return` sớm khi baseline đỏ). Kỳ chưa có `bus_slices.json` thì bàn hai tab như cũ.
    # BỘ SÂN LẤY TỪ SỔ, KHÔNG GÕ TAY: `built` sinh từ chính danh sách vừa dựng được, nên thêm một
    # sân vào `explore_stages.REGISTRY` là trang mẫu tự mọc thêm nút tab và pane của nó.
    biz = _biz_fixture(label)
    built = ("ua",) + tuple(st["tab"] for st in biz) + ("info",)
    tabs = "\n".join(
        f'<button class="xtab" type="button" role="tab" id="tab-{code}" data-tab="{code}" '
        f'aria-controls="pane-{code}" '
        f'aria-selected="{"true" if code == XB.default_tab(built) else "false"}">'
        f'{R.esc(lab)}</button>'
        for code, lab in XB.TABS if code in built)
    biz_pane, biz_packs = _biz_markup(biz)
    _r0 = EG._first_reg()
    js = (JS.replace("__TPL__", json.dumps(NOTE_TPL_OK, ensure_ascii=False))
            .replace("__DIMLAB__", json.dumps(DIM_LABEL, ensure_ascii=False))
            # THANG IN đọc từ bảng khai của chính sân đầu sổ, không gõ lại `["spend"]`: gõ lại là
            # dựng bản khai thứ hai, và bản trôi ở đây làm trang mẫu in một thang khác bản thật.
            .replace("__MONEY__", json.dumps(list(XB.cfg(payload).get("money") or []),
                                             ensure_ascii=False))
            .replace("__MORE__", json.dumps(
                [{"ns": st["ns"], "pack": st["pack"], "root": st["roots"][0]} for st in biz],
                ensure_ascii=False)))
    head_pair = int(head.get("total_pair_pop") or 0)
    frag = f"""<style>{CSS}</style>
<div class="page">
<h1>UA Portfolio Explore — {R.esc(label)}</h1>
<dl class="meta-head">{meta}</dl>
<button class="xbtn themebtn" type="button" id="tt" aria-label="Đổi nền sáng hoặc tối">nền sáng</button>
<noscript>Tắt JavaScript thì sân bổ không chạy — bản đọc được là file
all_visual_ua_202607_portfolio-explore-tables_{R.esc(label)}.html (5 bảng lớp 1).</noscript>
<fieldset class="cmpsel"><legend>Kỳ đối chiếu</legend>
<label><input type="radio" name="x-cmp" value="pop" checked> Liền kỳ</label>
<label><input type="radio" name="x-cmp" value="yoy"> Cùng kỳ năm trước</label>
</fieldset>
<div class="xtabs" role="tablist">
{tabs}
</div>
<section class="xpane" id="pane-{_r0["tab"]}" data-stage="{_r0["ns"]}" data-pack="{_r0["pack"]}" role="tabpanel" aria-labelledby="tab-{_r0["tab"]}">
<div class="roots">{roots}</div>
<nav class="crumbs" id="uax-crumbs" aria-label="Đường bổ">
<button class="crumb" type="button" data-k="-1">Cả danh mục</button></nav>
<div class="dims" id="uax-dims">{dims}</div>
<svg id="uax-edges" width="1" height="1" aria-hidden="true"></svg>
<div class="grid" id="uax-children"></div>
</section>
{biz_pane}<section class="xpane" id="pane-info" role="tabpanel" aria-labelledby="tab-info">
<div class="card cur" id="uax-cur" data-i="total"><span class="card-lab">{R.esc(ML.en('total'))}</span>
<span class="card-num">{C.vn(head.get('total_cur'))}</span></div>
<p class="note" role="status" id="uax-note">{R.esc(NOTE_TPL_OK['level']
    .replace('{p}', C.vn(100, 1)).replace('{n}', str(head_pair)))}</p>
</section>
</div>
<script type="application/json" id="uax-data">{X.payload_json(payload)}</script>
{biz_packs}<script>{js}</script>
"""
    html = ('<!doctype html>\n<html lang="vi" data-theme="dark">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>UA Portfolio Explore</title>\n</head>\n<body>\n" + frag + "\n</body>\n</html>\n")
    # File bảng lớp 1 đứng RIÊNG từ 25/08/2026 (xem `explore_gate.tables_path`): sân node để TRA,
    # file này để ĐỌC HẾT khi không có JS. Cổng (4) và (5) soi nó chứ không soi trang bổ, nên
    # trang mẫu cũng phải tách làm hai — không thì phép đục lỗ đang thử một hợp đồng đã hết hiệu lực.
    tables_frag = (f'<style>{CSS}</style>\n<div class="page">\n'
                   f'<h1>UA Portfolio Explore — bảng lớp 1 · {R.esc(label)}</h1>\n'
                   f'<dl class="meta-head">{meta}</dl>\n'
                   + "".join(_l1(d, roll, head) for d in EG.DIMS) + "\n</div>\n")
    tables = ('<!doctype html>\n<html lang="vi" data-theme="dark">\n<head>\n<meta charset="utf-8">\n'
              '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
              "<title>UA Portfolio Explore · bảng lớp 1</title>\n</head>\n<body>\n"
              + tables_frag + "\n</body>\n</html>\n")
    return {"html": html, "frag": frag, "art": to_artifact_like(frag), "payload": payload,
            "tpl": NOTE_TPL_OK, "roll": roll, "head": head,
            "tables": tables, "tables_frag": tables_frag}




def _decl_punches(fx: dict, label: str, td: Path) -> None:
    """Đục lỗ BẢNG KHAI — năm bảng điều khiển hành vi trang mà trước 27/08/2026 không phép nào đọc.

    Bốn đòn dưới đây từng đi lọt hoàn toàn: cổng in `16/16 sạch` trong khi trang đã cư xử theo một
    luật KHÔNG có trong mã nguồn. Đo được lúc đó:
      · bỏ `"me"` khỏi `bad_up`   → cả trang tô ĐỎ việc tiết kiệm chi phí (ME −9,4% thành `bad`)
      · xoá `block_full`          → bậc nền tảng in `Me/Re đủ 24,8%`, THẤP HƠN `Me/Re` 27,7% của
                                     chính node đó — bất khả về định nghĩa, vì tử số thiếu trọn
                                     727,9 triệu VND chi chung không quy được về nền tảng
      · `cover_min` 60 → 0        → Todaii Super in `Me/Re 1.279,9%` đo trên 17,8% mẫu số
      · tráo nhãn `mere`↔`mere_full` → hai con số ĐÚNG đứng dưới hai nhãn NGƯỢC nhau
    Cả bốn thuộc lớp "số vẫn ra, vẫn đẹp, chỉ là sai" — mắt không bắt được, nên phải có cổng.
    """
    html = fx["html"]
    ns = "uab" if 'id="uab-cfg"' in html else "uax"
    m = re.search(r'<script type="application/json" id="%s-cfg">(.*?)</script>' % ns, html, re.S)
    if not m:
        rec("A", "bảng khai có mặt để đục lỗ", False, "trang mẫu không có gói `-cfg` nào")
        return
    base = json.loads(m.group(1))

    def swap(obj) -> Path:
        j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        out = html[:m.start(1)] + j + html[m.end(1):]
        f = td / ("decl_%d.html" % abs(hash(j)))
        f.write_text(out, encoding="utf-8", newline=chr(10))
        return f

    def mutate(fn, name: str) -> None:
        obj = json.loads(json.dumps(base))
        if not fn(obj):
            rec("A", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        expect_red("A", name, EG.check_decl_x(swap(obj), label), "LỆCH bản Python sinh")

    def _bad_up(o):
        v = o.get("bad_up")
        if not isinstance(v, list) or not v:
            return False
        o["bad_up"] = v[1:]
        return True

    def _block(o):
        return o.pop("block_full", None) is not None

    def _cover(o):
        t = o.get("thresh")
        if not isinstance(t, dict) or "cover_min" not in t:
            return False
        t["cover_min"] = 0
        return True

    def _label(o):
        d = o.get("derived_label")
        if not isinstance(d, dict) or len(d) < 2:
            return False
        k = list(d)[:2]
        d[k[0]], d[k[1]] = d[k[1]], d[k[0]]
        return True

    mutate(_bad_up, "bảng khai hướng xấu mất một chỉ số")
    mutate(_block, "bảng khai chỗ chặn in tỉ số bị xoá")
    mutate(_cover, "ngưỡng độ phủ bị hạ về 0")
    mutate(_label, "hai nhãn chỉ số bị tráo cho nhau")

    # Gói bảng khai MẤT HẲN — trang chạy bằng bảng nào thì không ai biết.
    gone = td / "decl_gone.html"
    gone.write_text(re.sub(r'<script type="application/json" id="%s-cfg">.*?</script>' % ns,
                           "", html, count=1, flags=re.S), encoding="utf-8", newline=chr(10))
    expect_red("A", "mất hẳn gói bảng khai", EG.check_decl_x(gone, label), "%s-cfg" % ns)


def _biz_fixture(label: str):
    """Bộ sân NGOÀI SÂN ĐẦU SỔ cho TRANG MẪU — danh sách rỗng khi kỳ chưa có lát Business.

    Dùng ĐÚNG hàm sinh của bản thật (`explore.bus_leaf_payload` + `cfg_of`/`tpl_of` của vũ trụ số),
    không dựng một bản rút gọn: phép (17) so BYTE bảng khai trên trang với bản Python sinh, nên một
    bản rút gọn sẽ làm trang mẫu đỏ ở phép đó mà chẳng chứng minh được gì.

    LẶP TRÊN SỔ ĐĂNG KÝ, KHÔNG GÕ TÊN SÂN (04/09/2026). Bản trước trả về đúng MỘT sân `uab` gõ
    cứng, nên sân thứ ba lên trang thật mà bàn đục lỗ vẫn hai sân — và hậu quả không phải một dòng
    đỏ lẻ: phép (2) `check_js_agg` chạy một lượt MỖI SÂN nên nó báo `[thiếu] trang không phơi
    window.__UAP.aggAll()`, baseline nhóm A đỏ, và nhóm A `return` sớm nên **năm đòn sau nó không
    bao giờ chạy**. Nay bảng khai của từng sân tra qua `explore_gate.KIND_DECL[kind]`, đúng chỗ
    cổng tra — thêm một sân vào sổ là trang mẫu tự có sân đó.
    """
    try:
        bus = D.load_slices(label).get("bus")
    except SystemExit:
        return []
    if not bus:
        return []
    payload = X.bus_leaf_payload(bus, usage=D.load_slices(label).get("usage"))
    pj = X.payload_json(payload)
    import explore_stages as XS
    out = []
    for s in XS.REGISTRY[1:]:
        d = EG.KIND_DECL.get(s["kind"])
        if not d:
            continue
        cfg_of, tpl_of = getattr(XB, d["cfg_of"], None), getattr(XB, d["tpl_of"], None)
        roots_of = tuple(getattr(XB, d["roots_of"], ()) or ()) if d.get("roots_of") else ()
        if cfg_of is None or tpl_of is None or not roots_of:
            continue
        tpl = dict(tpl_of)
        tpl.update(XB.CLASS_TPL)
        out.append({"ns": s["ns"], "tab": s["tab"], "pack": s["pack"], "roots": roots_of,
                    "payload": payload, "payload_json": pj,
                    "cfg": cfg_of(payload), "tpl": tpl})
    return out


def _biz_markup(more):
    """(pane, gói) của MỌI sân ngoài sân đầu sổ — hai chuỗi rỗng khi kỳ chưa có lát Business.

    GÓI LÁ PHÁT MỘT BẢN MỖI `pack`, đúng luật của phép (37c): hai sân cùng vũ trụ đọc CHUNG một gói,
    và nhúng hai bản của cùng một bộ số trong một file là mở đường cho chúng trôi khỏi nhau. Bảng
    khai (`-cfg`) và mẫu câu (`-tpl`) thì phát theo `ns` vì chúng là tài sản của SÂN, không của gói.
    """
    if not more:
        return "", ""
    nl = chr(10)
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
    panes, packs, seen = [], [], set()
    for st in more:
        ns, tab = st["ns"], st["tab"]
        roots = "".join(
            f'<button class="root" type="button" data-i="{r}">'
            f'<span class="card-lab">{R.esc(ML.en(r))}</span></button>' for r in st["roots"])
        panes += [
            f'<section class="xpane" id="pane-{tab}" data-stage="{ns}" data-pack="{st["pack"]}" '
            f'role="tabpanel" aria-labelledby="tab-{tab}" hidden>',
            f'<div class="roots">{roots}</div>',
            f'<nav class="crumbs" id="{ns}-crumbs" aria-label="Đường bổ">'
            f'<button class="crumb" type="button" data-k="-1">Cả danh mục</button></nav>',
            f'<div class="dims" id="{ns}-dims"></div>',
            f'<svg id="{ns}-edges" width="1" height="1" aria-hidden="true"></svg>',
            f'<div class="grid" id="{ns}-children"></div>',
            "</section>", ""]
        if st["pack"] not in seen:
            seen.add(st["pack"])
            packs.append(f'<script type="application/json" id="{st["pack"]}-data">'
                         f'{st["payload_json"]}</script>')
        packs += [f'<script type="application/json" id="{ns}-tpl">{dump(st["tpl"])}</script>',
                  f'<script type="application/json" id="{ns}-cfg">{dump(st["cfg"])}</script>']
    return nl.join(panes), nl.join(packs + [""])

def to_artifact_like(frag: str) -> str:
    """Bản artifact của trang mẫu — GIỮ nút đổi nền, chỉ kiểm mốc; gương đúng `explore.to_artifact`.

    Đổi luật 25/08/2026: bản phát hành phải MANG THEO nút đổi nền (người xem đổi nền ngay trên
    trang). Phép kiểm mốc thì giữ nguyên, vì đó là thứ đã trả giá 24/08/2026: mốc mất nghĩa là khối
    JS của nút không còn nhận diện được, và một cái nút không chạy còn tệ hơn không có nút.
    """
    btn = ('<button class="xbtn themebtn" type="button" id="tt" '
           'aria-label="Đổi nền sáng hoặc tối">nền sáng</button>')
    if btn not in frag:
        raise SystemExit("[artifact] trang mẫu không mang nút đổi nền")
    for mark in ("/* @themebtn:start */", "/* @themebtn:end */"):
        if mark not in frag:
            raise SystemExit(f"[artifact] thiếu mốc {mark} — không nhận diện được khối JS của nút")
    return frag


# ═══════════════════════════════════════════════════════════ nhóm A · số
def group_a(fx: dict, label: str, td: Path, fast: bool) -> None:
    html = fx["html"]
    rec("A", "trang mẫu sạch trước khi đục lỗ (gói nhúng)",
        not EG.check_payload(html, label),
        "; ".join(EG.check_payload(html, label))[:140])

    # 1 · đổi MỘT con số trong gói nhúng
    m = re.search(r'"v":\{"total":\[(\d+(?:\.\d+)?)', html)
    mut = html[:m.start(1)] + str(float(m.group(1)) + 7) + html[m.end(1):]
    # Neo bám cụm `lệch bản do Python sinh` chứ không bám `gói nhúng lệch`: từ 27/08/2026 thông
    # điệp chèn tên gói vào giữa (`gói nhúng `uax-data` lệch …`) để nói rõ SÂN NÀO lệch khi
    # trang có hai gói. Neo cũ vẫn "chạy" — nó chỉ thôi khớp, và một phép đục lỗ thôi khớp là một
    # phép đục lỗ nghỉ việc trong im lặng.
    expect_red("A", "đổi một số trong gói nhúng", EG.check_payload(mut, label),
               "lệch bản do Python sinh")

    # 2 · mất hẳn thẻ gói nhúng
    mut = re.sub(r'<script type="application/json" id="uax-data">.*?</script>', "", html,
                 count=1, flags=re.S)
    expect_red("A", "mất thẻ gói nhúng", EG.check_payload(mut, label), "id=\"uax-data\"")

    _decl_punches(fx, label, td)

    # ── RỔ GỘP CỦA BỘ LỌC vs GIÁ TRỊ THẬT TÊN "OTHER" (26/08/2026) ───────────────────────────
    # Kỳ 2026-07 có sẵn hai giá trị THẬT tên "other": thị trường `Other` ("Thị trường khác",
    # 12 lát — rổ gom của chính nguồn dữ liệu) và nhóm team `OTHER` ("Team khác", 53 lát). Node
    # gộp mà bộ lọc sinh ra khi bỏ tick KHÔNG được đụng vào mã hay nhãn của chúng: hai rổ cộng
    # đè lên nhau thì cả hai con số đều có thật, mắt không bắt được.
    rec("A", "mã rổ gộp không đụng giá trị thật nào của kỳ này",
        not [f"{d}:{r['code']}" for d, k in X.META_KEY.items()
             for r in fx["payload"]["meta"][k] if r["code"] == X.OTHER_CODE],
        f"có giá trị thật mang đúng mã {X.OTHER_CODE!r}")

    # 3 · một nhóm khai trong sổ mang ĐÚNG mã dành riêng → phải dừng ngay lúc dựng gói
    S_ok = D.load_slices(label)
    lm_bad = dict(C.lang_of_product())
    lm_bad[next(iter(lm_bad))] = X.OTHER_CODE
    expect_stop("A", "một giá trị thật của chiều mang đúng mã rổ gộp",
                lambda: X.leaf_payload(S_ok["ov"], lm_bad), "đúng mã mà node gộp")

    # 4 · nhãn node gộp trùng nhãn thật của một chiều → hai ô cùng tên đứng cùng một bậc
    def _label_clash():
        keep = XB.OTHER_LABEL
        XB.OTHER_LABEL = fx["payload"]["meta"]["mkts"][0]["label"]
        try:
            XB.cfg(fx["payload"])
        finally:
            XB.OTHER_LABEL = keep
    expect_stop("A", "nhãn node gộp trùng nhãn thật của một chiều", _label_clash, "trùng nhãn")

    # 5 · gói nhúng mất khai báo mã rổ gộp → trang và tầng số hết gọi chung một tên
    expect_red("A", "gói nhúng mất khai báo mã rổ gộp",
               EG.check_payload(html.replace(f'"other_code":"{X.OTHER_CODE}",', "", 1), label),
               "mã rổ gộp")

    # 6 · trang gõ cứng mã rổ gộp lần thứ hai (ngoài gói) → mã hết còn "khai một chỗ"
    expect_red("A", "trang gõ cứng mã rổ gộp ngoài gói nhúng",
               EG.check_payload(html + f"<script>var OC='{X.OTHER_CODE}';</script>", label),
               "gõ cứng")

    # ── TRANG CŨ PHẢI ĐƯỢC GỌI TÊN LÀ TRANG CŨ (26/08/2026) ──────────────────────────────────
    # `config/markets.json` nở thêm ba thị trường lõi làm bộ lát đi từ 180 → 216, và trang HTML
    # trên đĩa vẫn là bản cũ: cổng ra 123 lỗi trên 11/11 phép, mọi lỗi đọc lên y hệt lỗi phép
    # gộp (`thẻ con Other in 59.282 còn agg cho 53.966` — lệch 5.316 đúng bằng phần ba nước mới
    # tách khỏi rổ `Other`). Cổng phải NÓI RA là trang cũ, không để người sửa đi vá phép gộp.
    rec("A", "trang đúng bản thì không bị gọi là trang cũ", not EG.stale_note(html, label),
        EG.stale_note(html, label)[:140])
    stale_html = build_fixture(label, raw=fake_slices())["html"]
    rec("A", "trang dựng từ bộ lát khác bị gọi tên là bản cũ",
        bool(EG.stale_note(stale_html, label)), "stale_note im lặng")
    expect_red("A", "cổng nói rõ trang là BẢN DỮ LIỆU KHÁC, không nói lỗi phép gộp",
               EG.check_payload(stale_html, label), "BẢN DỮ LIỆU KHÁC")

    if fast:
        return
    base = td / "goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    errs = EG.check_js_agg(base, label, depth=2)
    if not rec("A", "trang mẫu sạch trước khi đục lỗ (hàm gộp JS, 2.618 ô)", not errs,
               "; ".join(errs)[:200]):
        return

    # 3 · tập ghép cộng cả lát CHỈ CÓ MỘT KỲ (đổi `&&` thành `||`)
    p = td / "pair.html"
    p.write_text(html.replace(
        "if (cur!==null&&base!==null){/*PAIR*/ add(f+'_cur_vs_'+other,cur); "
        "add(f+'_'+other+'_paired',base);",
        "if (cur!==null||base!==null){/*PAIR*/ add(f+'_cur_vs_'+other,cur||0); "
        "add(f+'_'+other+'_paired',base||0);", 1), encoding="utf-8", newline="\n")
    expect_red("A", "hàm gộp JS cộng cả lát chỉ có một kỳ",
               EG.check_js_agg(p, label, depth=1), "paired_sum")

    # 4 · Organic bị quy về 0 khi lát không đo được — đúng cái bẫy `isFinite(null) === true`
    p = td / "org.html"
    # Neo bám câu `var cur = num(vf[0]);` — từ 27/08/2026 hàm gộp của bàn đục lỗ đọc trường qua
    # biến `vf` (gói của sân Business là gói THƯA, trường rỗng cả ba kỳ bị bỏ hẳn). Neo cũ bám
    # `v[f][0]` vẫn "chạy" — nó chỉ thôi khớp, và một phép đục lỗ thôi khớp là một phép đục lỗ
    # nghỉ việc trong im lặng.
    p.write_text(html.replace("var cur = num(vf[0]);",
                              "var cur = (f==='organic' ? (num(vf[0])||0) : num(vf[0]));", 1),
                 encoding="utf-8", newline="\n")
    expect_red("A", "Organic lấy 0 thay cho lát chưa đo được",
               EG.check_js_agg(p, label, depth=1), "Organic")

    # 5 · tỉ số của KỲ NÀY bỏ luật "đủ cả tử và mẫu" — cắn được trên dữ liệu thật vì kỳ 2026-07 có
    #     3 lát thiếu `organic.cur` (cặp organic/ads mất tử số ở đúng 3 lát đó).
    p = td / "ratio_cur.html"
    p.write_text(html.replace("if (ca !== null && cb !== null){", "if (ca !== null || cb !== null){",
                              1), encoding="utf-8", newline="\n")
    expect_red("A", "tỉ số kỳ này bỏ luật đủ cả tử và mẫu",
               EG.check_js_agg(p, label, depth=1), "r_organic_ads")

    # 6 · luật "tỉ số kỳ đối chiếu đòi ĐỦ CẢ BỐN SỐ" — dữ liệu thật của kỳ KHÔNG thử được nó
    #     (180/180 lát đều có total/ads/spend ở cả hai kỳ), nên dựng lát tay như `check_fallback`.
    #     Không dựng thì bỏ hẳn luật đó đi cổng vẫn xanh, rồi vỡ ở kỳ đầu tiên có lát khuyết trường.
    fake = fake_slices()
    fx2 = build_fixture(label, raw=fake)
    p = td / "synth.html"
    p.write_text(fx2["html"], encoding="utf-8", newline="\n")
    errs = EG.check_js_agg(p, label, depth=2, raw=fake)
    if rec("A", "trang mẫu dựng trên lát tay cũng khớp paired_sum", not errs,
           "; ".join(errs)[:200]):
        p = td / "synth_ratio.html"
        p.write_text(fx2["html"].replace(
            "if (ca===null||cb===null||oa===null||ob===null) continue;",
            "if (oa===null||ob===null) continue;", 1), encoding="utf-8", newline="\n")
        expect_red("A", "tỉ số kỳ đối chiếu bỏ luật đủ cả bốn số",
                   EG.check_js_agg(p, label, depth=2, raw=fake), "r_organic_ads")


# ═══════════════════════════════════════════════════════════ nhóm B · khuôn
def group_b(fx: dict, label: str) -> None:
    html, tbl = fx["html"], fx["tables"]
    for name, fn in (("khung màn hình", lambda: EG.check_shell_x(html)),
                     ("lớp 1 khớp bảng tĩnh", lambda: EG.check_static_vs_js(tbl, label)),
                     ("chữ nằm trong DOM", lambda: EG.check_a11y_x(html))):
        errs = fn()
        rec("B", f"trang mẫu sạch trước khi đục lỗ ({name})", not errs, "; ".join(errs)[:160])

    # 6 · hai <h1>
    expect_red("B", "trang có hai tiêu đề chính",
               EG.check_shell_x(html.replace("</h1>", "</h1><h1>Thêm một tiêu đề</h1>", 1)),
               "đúng một <h1>")

    # 7 · mất một trường trong khối 5 trường
    m = re.search(r"<dt>Ngày báo cáo</dt><dd>.*?</dd>", html, re.S)
    expect_red("B", "mất một trường bắt buộc ở đầu trang",
               EG.check_shell_x(html.replace(m.group(0), "", 1)), "cần đúng các trường")

    # 8 · còn 3 nút điểm đầu
    m = re.search(r'<button class="root" type="button" data-i="spend">.*?</button>', html, re.S)
    expect_red("B", "thiếu một nút điểm đầu",
               EG.check_shell_x(html.replace(m.group(0), "", 1)), "4 nút điểm đầu")

    # 9 · radio kỳ đối chiếu bị thay bằng nút giả
    mut = html.replace('<input type="radio" name="x-cmp" value="yoy">',
                       '<span role="radio" data-name="x-cmp" data-value="yoy"></span>', 1)
    expect_red("B", "bộ chọn kỳ đối chiếu không phải radio thật",
               EG.check_shell_x(mut), "radio THẬT")

    # 10 · đổi MỘT con số ở bảng lớp 1 cho lệch trang tĩnh
    m = re.search(r'(<details class="l1 reveal" data-dim="mkt".*?<tbody>.*?<td class="r">)'
                  r'([\d.]+)(</td>)', tbl, re.S)
    mut = tbl[:m.start(2)] + "999.111" + tbl[m.end(2):]
    expect_red("B", "số ở bảng lớp 1 lệch trang tĩnh",
               EG.check_static_vs_js(mut, label), "hai trang đang nói hai số")

    # 11 · mất một bảng lớp 1
    m = re.search(r'<details class="l1 reveal" data-dim="prod".*?</details>', tbl, re.S)
    expect_red("B", "mất một bảng lớp 1",
               EG.check_static_vs_js(tbl.replace(m.group(0), "", 1), label), "['prod']")

    # 11b · bày lại bảng lớp 1 trên sân node — đúng cái đã bị trả lại ngày 25/08/2026
    expect_red("B", "bảng lớp 1 bị bày lại trên trang bổ",
               EG.check_shell_x(html.replace("</div>", fx["tables_frag"] + "</div>", 1)),
               "thuộc file bảng riêng")

    # 11d · mất hết nút tab → sân node lại phải chia màn hình với mọi khối chữ
    expect_red("B", "trang bổ mất hết nút tab",
               EG.check_shell_x(re.sub(r'<button class="xtab".*?</button>', "", html, flags=re.S)),
               "không có nút tab nào")

    # 11e · dòng ô-đang-đứng bị kéo ra khỏi tab Appendix — mẫu số mất nơi ở cuối cùng
    m = re.search(r'<div class="card cur" id="uax-cur".*?</div>', html, re.S)
    expect_red("B", "dòng ô-đang-đứng không nằm ở tab số liệu",
               EG.check_shell_x(html.replace(m.group(0), "", 1).replace(
                   '<section class="xpane" id="pane-ua"',
                   m.group(0) + '<section class="xpane" id="pane-ua"', 1)),
               "nơi ở duy nhất")

    # 11c · trang bổ không trỏ tới file bảng — người tắt JS mất đường đọc số
    expect_red("B", "trang bổ không trỏ tới file bảng lớp 1",
               EG.check_shell_x(html.replace("portfolio-explore-tables", "khong-co-file", 1)),
               "trỏ tới file bảng lớp 1")

    # 13 · câu phân tích bị đẩy sang `title=`
    m = re.search(r'<p class="note" role="status" id="uax-note">(.*?)</p>', html, re.S)
    mut = html.replace(m.group(0), f'<p class="note" id="uax-note" title="{m.group(1)}"></p>', 1)
    expect_red("B", "câu phân tích chuyển sang title=", EG.check_a11y_x(mut), "title=")

    # 14 · mất luật tôn trọng người tắt hiệu ứng
    expect_red("B", "CSS mất prefers-reduced-motion",
               EG.check_a11y_x(html.replace("prefers-reduced-motion", "prefers-color-scheme", 1)),
               "prefers-reduced-motion")


# ═══════════════════════════════════════════════════════════ nhóm C · chữ
def group_c(fx: dict) -> None:
    tpl = dict(fx["tpl"])
    rec("C", "bảng mẫu câu đạt luật trước khi đục lỗ", not EG.check_notes_x(tpl),
        "; ".join(EG.check_notes_x(tpl))[:160])

    # 15 · thêm từ nhân quả
    mut = dict(tpl, share="Chiếm {p}% số của thẻ cha vì nhóm này lớn, trên {n} lát.")
    expect_red("C", "mẫu câu chứa từ nhân quả “vì”", EG.check_notes_x(mut), "từ nhân quả")

    # 15b · từ nhân quả khác, dạng hai chữ
    mut = dict(tpl, delta="Đổi {d} so kỳ đối chiếu, dẫn đến mức mới trên {n} lát ghép.")
    expect_red("C", "mẫu câu chứa “dẫn đến”", EG.check_notes_x(mut), "từ nhân quả")

    # 16 · mất chỗ điền mẫu số
    mut = dict(tpl, level="Ba thẻ đầu gom {p}% mức đổi.")
    expect_red("C", "mẫu câu không có chỗ điền mẫu số", EG.check_notes_x(mut), "{n}")

    # 17 · mẫu câu dài quá trần
    mut = dict(tpl, thin="Mẫu mỏng — " + "chỉ vài lát ghép " * 20 + "trên {n} lát.")
    expect_red("C", "mẫu câu dài quá 240 ký tự", EG.check_notes_x(mut), "trần 240")

    # 18 · mẫu câu ba mệnh đề
    mut = dict(tpl, share="Chiếm {p}% số của thẻ cha. Trên {n} lát. Xếp thứ hai.")
    expect_red("C", "mẫu câu quá hai mệnh đề", EG.check_notes_x(mut), "mệnh đề")

    # 19 · chưa có bảng mẫu câu nào (trang bổ chưa dựng xong) — cổng phải NÓI THIẾU, không nổ
    errs = EG.check_notes_x({})
    rec("C", "bảng mẫu câu rỗng → cổng nói thiếu, không ném lỗi",
        bool(errs) and all(isinstance(e, str) for e in errs),
        "cổng không kêu khi bảng mẫu rỗng")


# ═══════════════════════════════════════════════════════════ nhóm D · trang thật
def group_d(fx: dict, label: str, td: Path) -> None:
    html, tbl = fx["html"], fx["tables"]
    base = td / "goc_dom.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    base_tbl = td / "goc_bang.html"
    base_tbl.write_text(tbl, encoding="utf-8", newline="\n")

    errs = EG.check_nojs_x(base_tbl)
    if rec("D", "file bảng lớp 1 tắt JS vẫn đọc được", not errs, "; ".join(errs)[:160]):
        # 20 · xoá một bảng lớp 1 → bản tắt JS không còn đủ 5 bảng
        m = re.search(r'<details class="l1 reveal" data-dim="cat".*?</details>', tbl, re.S)
        p = td / "nojs_l1.html"
        p.write_text(tbl.replace(m.group(0), "", 1), encoding="utf-8", newline="\n")
        expect_red("D", "xoá bảng lớp 1 → tắt JS không đọc được", EG.check_nojs_x(p),
                   "bảng lớp 1")

        # 21 · luật ẩn vô điều kiện: tắt JS là trang mờ
        p = td / "nojs_fade.html"
        p.write_text(tbl.replace("html.js .reveal{", ".reveal{", 1), encoding="utf-8", newline="\n")
        expect_red("D", "hiệu ứng ẩn vô điều kiện → tắt JS trang mờ", EG.check_nojs_x(p),
                   "làm mờ")

    errs = EG.check_drill_dom(base, label)
    if rec("D", "sáu đường bổ trên trang mẫu đều đúng", not errs, "; ".join(errs)[:220]):
        # 22 · nút chiều `disabled` mất chữ lý do
        p = td / "drill_why.html"
        p.write_text(html.replace("+ (used ? '<span class=\"why\">'+esc(why)+'</span>' : '')",
                                  "+ ''", 1), encoding="utf-8", newline="\n")
        expect_red("D", "nút chiều disabled mất chữ lý do",
                   EG.check_drill_dom(p, label, max_paths=2), "hiện thành chữ")

        # 22b · mất hẳn `data-why`
        p = td / "drill_nowhy.html"
        p.write_text(html.replace("(used ? ' disabled data-why=\"'+esc(why)+'\"' : '')",
                                  "(used ? ' disabled' : '')", 1), encoding="utf-8", newline="\n")
        expect_red("D", "nút chiều disabled không nói lý do",
                   EG.check_drill_dom(p, label, max_paths=2), "data-why")

        # 23 · thẻ con cộng lại không bằng thẻ cha
        p = td / "drill_sum.html"
        p.write_text(html.replace("return agg(g,null)[state.i+'_cur']; }",
                                  "return agg(g,null)[state.i+'_cur']*1.07; }", 1),
                     encoding="utf-8", newline="\n")
        expect_red("D", "thẻ con cộng lại không bằng thẻ cha",
                   EG.check_drill_dom(p, label, max_paths=2), "explore.agg")

        # 23b · nút chiều BIẾN MẤT thay vì bị vô hiệu hoá — luật này chỉ đo được sau khi JS vẽ lại
        #       thanh chiều, nên nó nằm ở đây chứ không ở phép soi HTML tĩnh.
        p = td / "drill_gone.html"
        # CHIỀU BỊ GỠ PHẢI LÀ CHIỀU MÀ ĐƯỜNG BỔ ĐANG DÙNG — hỏi chính `drill_paths`, đừng gõ cứng.
        # Bản cũ gõ `mkt` rồi gọi `max_paths=1`; khi bộ đường đổi cách sinh (27/08/2026: lấy cặp
        # đầu của `CUT_DIMS` thay vì gõ cứng `cat→mkt`), đường duy nhất còn lại là `cat→team`,
        # KHÔNG đi qua `mkt` → cổng im và phép đục lỗ này nghỉ việc TRONG IM LẶNG suốt một lượt.
        # Đây là loại lỗi tệ nhất của một bộ đục lỗ: phép còn đó, chữ còn đó, chỉ là nó thôi phá
        # cái nó định phá — và một dấu ✓ trống mua lòng tin đúng bằng một dấu ✓ thật.
        _paths = EG.drill_paths(fx["payload"], EG.CUT_DIMS, 1)
        _gone = _paths[0][0][0] if _paths and _paths[0] else "mkt"
        p.write_text(html.replace("var d = DIMS[i], used = (d !== 'mix') && (f[d] !== undefined);",
                                  "var d = DIMS[i]; if (d === '%s') continue; "
                                  "var used = (d !== 'mix') && (f[d] !== undefined);" % _gone, 1),
                     encoding="utf-8", newline="\n")
        expect_red("D", "nút chiều biến mất thay vì bị vô hiệu hoá",
                   EG.check_drill_dom(p, label, max_paths=1), "không bấm được nút chiều")

        # 24 · breadcrumb không thêm bậc khi bổ xuống
        p = td / "drill_crumb.html"
        p.write_text(html.replace("+ state.p.map(crumbHTML).join('');", "+ '';", 1),
                     encoding="utf-8", newline="\n")
        expect_red("D", "bổ xuống mà breadcrumb không thêm bậc",
                   EG.check_drill_dom(p, label, max_paths=2), "breadcrumb")

    art = fx["art"]
    errs = EG.check_artifact_x(art, td)
    if rec("D", "bản artifact của trang mẫu chạy được", not errs, "; ".join(errs)[:200]):
        # 25 · bản artifact MẤT nút đổi nền — từ 25/08/2026 nó phải đi cùng bản phát hành
        expect_red("D", "bản artifact mất nút đổi nền",
                   EG.check_artifact_x(art.replace('id="tt"', 'id="khong-co"', 1), td), "id=\"tt\"")

        # 26 · bản artifact chết JS ngay khi mở (mọi phép bổ biến mất im lặng)
        expect_red("D", "bản artifact chết JS",
                   EG.check_artifact_x(art.replace("var P = JSON.parse(", "var P = KHONG_CO(", 1),
                                       td), "chết JS")



# ═══════════════════════════════════════════════════════════ nhóm E · sân node
def group_e(label: str, td: Path) -> None:
    """Đục lỗ trên TRANG THẬT đã dựng — sân node không có bản mẫu, và đó là chủ ý.

    Bốn nhóm trên chạy trên một trang mẫu tối thiểu để cổng chứng minh được mình biết đỏ ngay cả
    khi trang thật chưa xong. Sân node thì khác: phép xếp cây, phép vẽ dây và phép kéo–phóng CHÍNH
    LÀ thứ cần soi, nên dựng lại chúng trong trang mẫu là dựng bản thứ hai của đúng đoạn mã đang
    nghi ngờ — và hai bản rồi sẽ trôi khỏi nhau. Ở đây lấy trang thật rồi đục đúng một dòng.
    """
    page = page_of(label)
    if not page.exists():
        rec("E", "có trang thật để đục lỗ", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "canvas_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    errs = EG.check_canvas_x(base, label, ns=ns_of(label))
    if not rec("E", "sân node của trang thật sạch trước khi đục lỗ", not errs,
               "; ".join(errs)[:200]):
        return

    def punch(name, old, new, want, n=1):
        q = td / f"canvas_{name}.html"
        mut = html.replace(old, new, n)
        if mut == html:
            rec("E", name, False, f"không tìm thấy chỗ đục: {old[:60]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("E", name, EG.check_canvas_x(q, label, ns=ns_of(label)), want)

    # 27 · lớp con hiện sẵn lúc mở trang — đúng cái Leader MKT trả lại ngày 25/08/2026
    punch("lớp con hiện sẵn khi chưa bấm node nào",
          "var open=!!st.on;", "var open=true;", "màn hình đầu")

    # 28 · sân mất `touch-action:none` → điện thoại chỉ cuộn trang, không kéo được sân
    punch("sân mất touch-action:none",
          "touch-action:none;cursor:grab", "touch-action:auto;cursor:grab", "touch-action")

    # 29 · dây nối không được gắn vào SVG → cây mất phần thể hiện tương quan
    punch("dây nối không vẽ ra", "elEdges.appendChild(p);", "", "dây nối")

    # 30 · phép xếp HÀNG trả về cùng một toạ độ ngang → cả hàng chồng thành một cục.
    #      Cây đổ XUỐNG nên "chồng trong một bậc" là chồng theo trục X; đục vào `top` thì cái gãy
    #      là khoảng cách GIỮA các bậc, và cổng phải kêu bằng một câu khác (xem phép 30b).
    punch("node chồng lên nhau trong một bậc",
          "nd.el.style.left=nd.x+'px';", "nd.el.style.left='0px';", "chồng lên nhau")

    # 30b · các bậc dồn về cùng một hàng → dây nối cắt ngang node
    punch("các bậc dồn về cùng một hàng",
          "nd.el.style.top=nd.y+'px';", "nd.el.style.top='0px';", "chồng hàng")

    # 31 · kéo nền chết: `transform` không đổi sau một cú kéo chuột
    punch("kéo nền không ăn", "if(DRAG){", "if(false&&DRAG){", "kéo nền")

    # 32 · sân bị bóp thấp → không còn là "chiếm trọn màn hình"
    punch("sân bị bóp thấp còn một dải",
          "if(elWrap.style.height!==h+'px') elWrap.style.height=h+'px';",
          "elWrap.style.height='260px';", "chiếm trọn phần màn hình")

    # 33 · mọi node cùng một mức độ → mất hẳn phép chỉ ra chỗ hỏng nhất
    punch("mọi node cùng một sắc độ",
          "b.dataset.sev=sevOf(item,other);", "b.dataset.sev='flat';", "cùng một mức độ")

    # 34–35 · BỘ CHỌN CHIỀU giờ là `<select>` đặt giữa hai bậc, không còn là dãy nút. Hai điều
    #         khoản của nó (có mặt · lựa chọn bị khoá phải nói lý do THÀNH CHỮ) chỉ `check_drill_dom`
    #         đo được, nên hai phép này gọi thẳng nó với hai đường bổ là đủ chạm.
    def punch_drill(name, old_js, new_js, want):
        q = td / f"drill_{len(_res)}.html"
        mut = html.replace(old_js, new_js, 1)
        if mut == html:
            rec("E", name, False, f"không tìm thấy chỗ đục: {old_js[:60]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("E", name, EG.check_drill_dom(q, label, max_paths=2, ns=ns_of(label)), want)

    punch_drill("ô chọn chiều biến mất khỏi sân",
                "elPicks.appendChild(wrap);", "", "thanh chọn chiều")
    punch_drill("lựa chọn bị khoá không nói lý do thành chữ",
                "+(stt.ok?'':' — '+stt.why)", "+''", "lý do không hiện thành chữ")

    # 36–37 · SIDEBAR LỌC: mất hẳn ô lọc, và lọc mà không khai là đang lọc
    punch("sidebar mất danh sách tick", "elFind.appendChild(row);", "", "danh sách tick")

    # 38b · bỏ tick mà GIẤU luôn phần còn lại thay vì gộp thành `Others` — tổng các node con hụt
    #       so với ô cha, mà người đọc vẫn tin bậc đó là toàn bộ. Đây là điều khoản gốc của phép
    #       lọc; hai phép kia (có node Others, có chip đếm) chỉ là cách nói ra.
    punch("bỏ tick thì giấu luôn thay vì gộp",
          "if(!off.length) return {list:on, total:kids.length, shown:on.length, merged:0};",
          "return {list:on, total:kids.length, shown:on.length, merged:0};",
          "cộng lại")
    # 39 · TƯƠNG PHẢN: trả dây nối về màu đường kẻ — đúng bản đã đo được 1,12:1 (vô hình).
    def punch_contrast(name, old_js, new_js, want):
        q = td / f"contrast_{len(_res)}.html"
        mut = html.replace(old_js, new_js, 1)
        if mut == html:
            rec("E", name, False, f"không tìm thấy chỗ đục: {old_js[:60]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("E", name, EG.check_contrast_x(q, label, ns=ns_of(label)), want)

    # 40 · PHÉP TÁCH Paid–Organic mở cả khi đang xem Paid User — hai node con cộng lại lớn hơn
    #      node cha. Bỏ đúng câu chặn là dựng lại nguyên trạng bản hỏng.
    #      NEO ĐỔI 26/08/2026: chỉ số cha và khoá câu từ chối đọc từ bảng `CFG.metric_dims` thay vì
    #      gõ cứng `'total'`/`mix_metric`, nên chỗ đục phải bám câu MỚI. Neo cũ vẫn "chạy" — nó chỉ
    #      không tìm thấy chỗ nào để đục, tức phép kiểm im lặng ngừng canh (bẫy đã trả giá ở
    #      `gate.ASA_CHAP`).
    # NEO ĐỔI LẦN HAI (03/09/2026): nhãn chỉ số nay đi qua `mlabel()` để mang hậu tố phạm vi
    # doanh thu, nên câu từ chối đọc `mlabel(md.root)` chứ không còn `L[md.root]`. Neo cũ vẫn
    # "chạy" — nó chỉ không tìm thấy chỗ nào để đục, tức phép kiểm im lặng ngừng canh.
    punch("tách Paid–Organic khi đang xem Paid User",
          "if(st.i!==md.root) return {ok:false, why:fill(CFG.why[md.why_key],"
          "{name:mlabel(md.root)})};",
          "", "số học sai")

    # 41 · tầng điểm đầu ở dải đường đi đứng yên khi đổi điểm đầu — nhãn sai còn tệ hơn không có nhãn
    #      NEO ĐỔI 05/09/2026: ô ấy in `rootOf(st)` chứ không còn `st.i` (Leader MKT: *"bấm transfer
    #      thì điểm khởi đầu cũng bị đổi thành transfer luôn, đáng lẽ vẫn phải là Revenue"*). Neo cũ
    #      vẫn "chạy" — nó chỉ không tìm thấy chỗ nào để đục, tức phép kiểm im lặng ngừng canh.
    #      ĐÒN GIỮ NGUYÊN NGHĨA: đóng băng về `ROOTS[0][0]` là in `Revenue` cả khi đường bổ xuất
    #      phát từ `Orders` hay `ME tổng`, nên hai lượt đọc của cổng vẫn ra cùng một chuỗi ⇒ ĐỎ.
    punch("tầng điểm đầu không đổi theo đường bổ",
          "var mDiv=el('div','nvmetric', L[rootOf(st)]);",
          "var mDiv=el('div','nvmetric', L[ROOTS[0][0]]);", "đứng yên")

    # 42 · nút ONLY giữ nhầm nhiều ô — người đọc bấm "chỉ xem cái này" mà vẫn thấy cả chục ô
    punch("nút ONLY không giữ đúng một ô",
          "if(x.code!==v.code && x.code!==lockCode) m[x.code]=true;",
          "if(false) m[x.code]=true;", "giữ ĐÚNG MỘT ô")

    punch_contrast("dây nối tụt về màu đường kẻ (vô hình)",
                   ".nvedge{fill:none;stroke:var(--ink-3)",
                   ".nvedge{fill:none;stroke:var(--hair-2)", "dây nối mảnh nhất")

    punch("lọc mà không khai là đang lọc",
          "head.appendChild(el('span','nvcount',", "if(0) head.appendChild(el('span','nvcount',",
          "không có chip đếm")

    # 38 · SÂN CƯỚP `pointerdown` CỦA CONTROL — đúng lỗi 25/08/2026 "không click được filter".
    #      Trả `inCtl` về `false` là dựng lại nguyên trạng bản hỏng: bấm vào ô lọc thì sân bắt
    #      con trỏ, kéo cả cây đi và ô không nhận tiêu điểm.
    punch("sân cướp con trỏ của ô lọc và ô chọn chiều",
          "if(inCtl(e)) return;", "if(false) return;", "bị kéo đi")

_LABEL = [""]


def _bus_payload() -> dict:
    """Gói lá của sân Business — một chỗ lấy, để hai hàm dưới không dựng hai bản."""
    st = EG.stage_of(_LABEL[0], "uab")
    return st["payload"] if st else {"slices": [], "meta": {}}


def _mr_cells() -> list:
    """Mọi ô Mix-vs-Rate của kỳ: `(nhân tử, chiều, phần dư, số ô mẫu số rỗng)`.

    Đọc thẳng `explore.mix_rate`, KHÔNG qua trang: đòn F9 đục vào TRANG, nên câu hỏi "có gì để đục
    không" phải trả lời bằng số của NGUỒN, không bằng chính cái sắp bị đục.
    """
    payload = _bus_payload()
    ratios = {n for n, _a, _b, _k in X.DERIVED_BUS}
    out = []
    for d, _nm, _k in XB.BIZ_FACTOR_DIMS:
        for f in (XB.FACTOR_DIMS[d].get("parts") or ()):
            if f not in ratios:
                continue
            for cdim in XB.BIZ_CUT_DIMS:
                mr = X.mix_rate(payload, {}, f, cdim, "pop")
                if mr["d"] is None or mr["sum"] is None:
                    continue
                out.append((f, cdim, mr["sum"] - mr["d"],
                            sum(1 for c in mr["cells"] if c.get("hole"))))
    return out


def _residuals() -> list:
    """Những ô CÒN sinh phần dư — nguyên liệu của đòn F9."""
    return [c for c in _mr_cells() if abs(c[2]) > 1e-4 or c[3]]


def _residual_span() -> tuple:
    """(số ô đã đo, lệch tuyệt đối lớn nhất) — bằng chứng cho phép DƯƠNG khi phần dư đã hết."""
    cells = _mr_cells()
    return len(cells), max((abs(c[2]) for c in cells), default=0.0)


def group_f(label: str, td: Path) -> None:
    """NHÓM F — bốn phép của chiều NHÂN TỬ, đục lỗ trên TRANG THẬT rồi đòi cổng đỏ ĐÚNG CHỖ.

    Cùng lý do với nhóm E: phép phân rã LMDI, phép Mix-vs-Rate và mặt node của chúng CHỈ tồn tại ở
    bản thật, nên dựng lại trong trang mẫu là dựng bản thứ hai của đúng đoạn mã đang cần soi.

    MƯỜI BỐN ĐÒN, và chúng cố tình chia làm hai loại:
      · **ĐÒN VÀO TRANG** — đổi một dòng JS trong HTML đã dựng, rồi gọi phép (18)/(19)/(20). Đây là
        loại đòn nói được điều mạnh nhất: con số Leader THẤY trên màn hình đã sai mà cổng có bắt
        không.
      · **ĐÒN VÀO BẢNG KHAI** — vá tạm module rồi gọi phép (21). Bảng khai không nằm trong HTML nên
        không đục bằng `str.replace` được; và chính bảng khai là chỗ phép so byte của (17) mù.

    ĐÒN QUAN TRỌNG NHẤT LÀ ĐÒN ĐẦU: bỏ một nhân tử rồi CHIA PHẦN CỦA NÓ cho hai nhân tử còn lại.
    Sau đòn đó `Σ đóng góp` vẫn bằng ĐÚNG ΔRe và ba phần trăm vẫn cộng thành 100% — mọi phép cộng
    đều xanh. Thứ duy nhất bắt được là phép ĐẾM node so với bảng khai, và nếu phép đếm đó không có
    thì cổng sẽ chứng nhận cho một phép phân rã đã mất một nhân tử.
    """
    _LABEL[0] = label
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("F", "cả nhóm F (chiều nhân tử)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    tables = tables_of(label)
    if not page.exists():
        rec("F", "có trang thật để đục lỗ chiều nhân tử", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    if not XB.BIZ_FACTOR_DIMS:
        rec("F", "sân Business có khai chiều nhân tử", False,
            "`explore_blocks.BIZ_FACTOR_DIMS` rỗng — không có gì để đục")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "factor_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = (EG.check_driver_x(base, label) + EG.check_mixrate_x(base, label)
             + EG.check_factor_sum_x(base, label)
             + EG.check_factor_decl_x(base, label, tables=tables))
    if not rec("F", "bốn phép nhân tử của trang thật sạch trước khi đục lỗ", not clean,
               "; ".join(clean)[:220]):
        return

    def punch(fn, name, old, new, want, n=1):
        """Đổi một dòng JS trong trang thật rồi đòi ĐÚNG phép `fn` kêu."""
        q = td / f"factor_{len(_res)}.html"
        mut = html.replace(old, new, n)
        if mut == html:
            rec("F", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("F", name, fn(q, label), want)

    # ─────────────────────────────────────────────── (18) phân rã ba nhân tử
    LMDI_RET = "return {d:d, ok:ok, parts:out, sum:ok?s:null, root:root};"

    # F0 · SAI LỆCH ĐỀU, DƯỚI BƯỚC LÀM TRÒN. Nhân MỌI đóng góp với 1,00001: lệch 8.071 đ ở node
    #      lớn nhất và 16.320 đ ở tổng — dưới bước phân biệt của mặt node (0,05 triệu), nên DOM
    #      khớp, hai vế câu của lớp vẫn in cùng chuỗi, ba phần trăm vẫn cộng 100,0. Đòn này ĐI LỌT
    #      cả 21 phép ngày 27/08/2026, và đó là lý do `window.__UAB.lmdi` phơi con số THÔ: một phép
    #      so mượn độ chính xác của phép in thì chỉ chặt tới đúng chỗ phép in dừng lại.
    punch(EG.check_driver_x, "đóng góp lệch đều dưới bước làm tròn của mặt node",
          LMDI_RET,
          "out.forEach(function(p){ if(typeof p.contrib==='number') p.contrib*=1.00001; }); "
          + LMDI_RET, "công thức LMDI cho")

    # F1 · LỐI TẮT NGUY HIỂM NHẤT: bỏ nhân tử cuối rồi CHIA PHẦN CỦA NÓ cho hai nhân tử còn lại.
    #      Σ vẫn bằng đúng ΔRe, ba phần trăm vẫn cộng thành 100% — mọi phép CỘNG đều xanh. Chỉ phép
    #      ĐẾM node so với bảng khai bắt được, và đó chính là lý do điều khoản (a) của (18) tồn tại.
    punch(EG.check_driver_x, "bỏ một nhân tử, hai nhân tử còn lại nuốt phần của nó (tổng vẫn khít)",
          LMDI_RET,
          "if(ok&&out.length>1){var dr=out.pop();"
          "out.forEach(function(p){p.contrib+=dr.contrib/out.length;});}" + LMDI_RET,
          "bậc nhân tử hiện")

    # F2 · giữ đủ ba node và giữ TỔNG KHÍT, chỉ chuyển 500 triệu từ nhân tử này sang nhân tử kia.
    #      Không phép cộng nào thấy; chỉ phép so từng đóng góp với `explore.lmdi` thấy.
    punch(EG.check_driver_x, "đổi một đóng góp LMDI mà giữ tổng khít",
          LMDI_RET,
          "if(ok&&out.length>1){out[0].contrib+=5e8;out[1].contrib-=5e8;}" + LMDI_RET,
          "còn `explore.lmdi` cho")

    # F3 · QUY `—` VỀ 0 khi loga không xác định. "Đóng góp 0" nghĩa là *nhân tử này không đổi* —
    #      một phát biểu khác hẳn *không đo được*, và nó là con số đẹp nhất trang.
    punch(EG.check_driver_x, "quy dấu gạch thành 0 khi loga không xác định",
          "if(c===null) ok=false;", "if(c===null){ c=0; }", "thay vì dấu gạch")

    # F4 · CỤM HỤT MÀ KHÔNG NÓI LÝ DO — node in `— ()`, một dấu ngoặc rỗng trông như đã giải thích.
    punch(EG.check_driver_x, "cụm hụt mà node không nói lý do (dấu ngoặc rỗng)",
          "out.forEach(function(p){ p.contrib=null; if(!p.gap) p.gap=first; });",
          "out.forEach(function(p){ p.contrib=null; });", "KHÔNG kèm lý do")

    # F5 · ĐỔI MẪU SỐ CỦA `ARPPU` SANG `Re` ĐẦY ĐỦ. Bản trước nhắm vào `arpu`, nhưng từ 28/08/2026
    #      `arpu` KHÔNG còn là nhân tử của phép phân rã (node cha đổi sang `Transfer`), nên đòn cũ
    #      đục vào một trường mà không phép kiểm nào còn đọc — nó "nghỉ việc trong im lặng" và vẫn
    #      in một dấu tích. Đòn mới nhắm đúng nhân tử đang phục vụ: `ARPPU = Transfer / Số đơn
    #      (app)`; đổi tử số sang `Re` là cộng lại cả `Admob` lẫn `Web`, tức mặt node in một mức
    #      KHÁC mức của đồng nhất thức trong khi con số vẫn "có thật".
    punch(EG.check_driver_x, "đổi tử số ARPPU sang Re đầy đủ (cộng lại Admob và Web)",
          "DERIV.forEach(function(x){ KIND[x[0]]=x[3]; PAIRA[x[0]]=x[1]; PAIRB[x[0]]=x[2]; });",
          "DERIV.forEach(function(x){ KIND[x[0]]=x[3]; PAIRA[x[0]]=x[1]; PAIRB[x[0]]=x[2]; });"
          "PAIRA['arppu']='re';",
          "mặt node phải in mức của CHÍNH nhân tử")

    # F6 · GỠ CÂU CHẶN "chỉ phân rã được khi đang xem Transfer hoặc Web" — đứng trên `ME tổng` mà
    #      bổ nhân tử của `Transfer` thì các node con cộng lại thành mức đổi của MỘT CHỈ SỐ KHÁC.
    #      Neo cũ (`if(st.i!==xd.root) …`) chết ngày 28/08/2026 khi chiều nhân tử thành BA NHÁNH:
    #      phép chọn nhánh nay là `fbranch(xd,st.i)`. Đòn mới cho `fbranch` luôn trả nhánh mặc
    #      định, tức mọi chỉ số đều "hợp lệ".
    punch(EG.check_driver_x, "bổ nhân tử của Transfer khi đang xem một chỉ số khác",
          "var br=fbranch(xd,st.i);",
          "var br=fbranch(xd,st.i)||(xd.branches||[])[0];", "vẫn bấm được")

    # ─────────────────────────────────────────────── (19) Mix-vs-Rate
    # F7 · BẢN BẤT ĐỐI XỨNG (lấy kỳ cũ làm gốc cho mix, kỳ mới cho rate) — đẻ ra một phần dư, và
    #      khi đó ai chọn kỳ gốc thì người đó chọn luôn kết quả.
    punch(EG.check_mixrate_x, "Mix-vs-Rate bất đối xứng (lấy một kỳ làm gốc)",
          "var mx=(s1-s0)*(p0+p1)/2*sc, rt=(s0+s1)/2*(p1-p0)*sc;",
          "var mx=(s1-s0)*p0*sc, rt=s1*(p1-p0)*sc;", "còn `explore.mix_rate` cho")

    # F8 · IN MỖI TỔNG, BỎ MỘT PHẦN — đúng cửa cho nghịch lý Simpson: đơn giá tăng mạnh bị cơ cấu
    #      âm triệt tiêu sẽ đọc lên thành "không có gì xảy ra".
    punch(EG.check_mixrate_x, "ô chỉ in một phần thay vì cả cơ cấu lẫn đơn giá",
          "['mix','rate'].forEach(function(k){", "['mix'].forEach(function(k){", "thay vì hai")

    # F9 · GIẤU PHẦN DƯ: bỏ chip "mẫu số rỗng" ở chính những ô sinh ra phần dư.
    #
    #      ĐÒN NÀY TỰ TẮT TỪ 28/08/2026, VÀ LÝ DO CHÍNH LÀ BẰNG CHỨNG PHÉP SỬA ĐÃ CHẠY. Phần dư cũ
    #      (0,0143 điểm ở `%CR_Tổng` × Platform) sinh ra vì tử số `Số đơn` mang đơn Web còn mẫu số
    #      `User Tổng` không có lát Web nào — những ô đó rơi khỏi tổng Mix-vs-Rate. Đổi tử số sang
    #      `orders_app` là tử và mẫu về cùng phạm vi app, nên KHÔNG còn ô nào sinh phần dư.
    #      Đục một trang không có phần dư rồi đòi cổng kêu là đòi cổng bịa: nó sẽ đỏ mãi rồi bị tắt.
    #      Nên đòn này đổi thành PHÉP DƯƠNG CÓ ĐIỀU KIỆN — còn phần dư thì vẫn đục và vẫn đòi đỏ;
    #      hết phần dư thì phải CHỨNG MINH bằng số rằng nó hết, chứ không được lặng lẽ bỏ qua.
    _res_mr = _residuals()
    if _res_mr:
        punch(EG.check_mixrate_x, "phần dư có thật mà không ô nào mang chip nói ra",
              "(item.mr && item.mr.hole && CFG.mr_hole)", "(false && CFG.mr_hole)",
              "KHÔNG ô nào mang chip")
    else:
        n, mx = _residual_span()
        rec("F", f"không còn ô nào sinh phần dư Mix-vs-Rate ({n} ô, lệch lớn nhất "
                 f"{mx:.6f}) — tử và mẫu đã về cùng phạm vi app", True)

    # F10 · BỎ HẲN NHÁNH Mix-vs-Rate khi chỉ số đang xem là một tỉ số → cả bậc in dấu gạch, mà cả
    #       bậc đều "trông có thật".
    punch(EG.check_mixrate_x, "bổ một tỉ số theo chiều cắt lát mà không tách hai phần",
          "var mr=ratio ? mrOne(r,parent,st.i,other) : null;", "var mr=null;", "thay vì hai")

    # ─────────────────────────────────────────────── (20) nhân tử TỔNG
    # F11 · NHÂN 7 LẦN `User Tổng` của MỘT ô con — tổng các ô con không còn bằng ô cha, mà con số
    #       trên ô đó vẫn "trông có thật".
    punch(EG.check_factor_sum_x, "nhân 7 lần User Tổng của một ô con",
          "var r=agg(f,null,gx);",
          "var r=agg(f,null,gx);"
          "if(v.code==='JP'&&typeof r.users_cur==='number') r=Object.assign({},r,"
          "{users_cur:r.users_cur*7});",
          "cộng lại")

    # F12 · BẤM NODE NHÂN TỬ LẠI CẮT LÁT — điều khoản ĐẢO CHIỀU ngày 03/09/2026.
    #       Tới trước lượt đó, bậc nhân tử KHÔNG được thêm một bậc breadcrumb, và đòn này đục đúng
    #       chỗ đó. Từ lượt Leader MKT yêu cầu bổ tiếp được sau `Platform`, bậc nhân tử LÀ một bậc
    #       thật — nên điều khoản còn lại là cái gốc: nó không được CẮT LÁT. Đòn mới đục đúng chỗ
    #       ấy: bắt bậc nhân tử thêm một bộ lọc, và `agg` sẽ lọc theo một khoá không lát nào có.
    #       Đục vào ĐÚNG chỗ điều khoản đọc: `api.state().cuts`. Bấm một nhân tử mà danh sách bậc
    #       cắt lát đổi nghĩa là bậc ấy vừa cắt lát — và đây là cách duy nhất dựng lại đúng lỗi ấy
    #       mà KHÔNG kéo theo một triệu chứng khác (thêm bộ lọc thật thì mọi node in `—`, và điều
    #       khoản BẮT ĐƯỢC nó bằng một vế khác, tức đòn không chứng minh được vế đang cần chứng minh).
    punch(EG.check_factor_sum_x, "bấm node nhân tử lại cắt lát (đường cắt lát đổi)",
          "cuts:STATE.path.filter(function(s){ return isCut(s.d); })",
          "cuts:STATE.path.filter(function(s){ return true; })",
          "ĐƯỜNG CẮT LÁT đổi từ")

    # ─────────────────────────────────────────────── (21) BẢNG KHAI — đục vào module, không vào HTML
    def punch_decl(name, patch, want, tbl=None):
        """Vá tạm một bảng khai rồi đòi phép (21) kêu — hoàn nguyên dù có ném lỗi."""
        undo = patch()
        try:
            expect_red("F", name, EG.check_factor_decl_x(base, label, tables=tbl or tables), want)
        finally:
            undo()

    def _empty_decl():
        old = XB.BIZ_FACTOR_DIMS
        XB.BIZ_FACTOR_DIMS = ()
        return lambda: setattr(XB, "BIZ_FACTOR_DIMS", old)

    # F13 · XOÁ BẢNG KHAI. Phép (17) so byte vẫn XANH ở đây — hai bảng rỗng bằng nhau từng byte —
    #       nên nếu (21) cũng xanh thì chiều Nhân tử biến mất khỏi trang mà cổng vẫn in đủ dấu tích.
    punch_decl("xoá bảng khai chiều nhân tử (phép so byte vẫn xanh)", _empty_decl, "RỖNG")

    def _clash_label():
        old = ML.en

        def en(f, *a, **k):
            # Nhãn của `User Tổng` (sổ nội bộ) đọc trùng `Total User` (lượt cài cửa hàng) — hai
            # phép đo khác nhau, cách nhau đúng một cú bấm tab.
            return "Total User" if f == "users" else old(f, *a, **k)
        ML.en = en
        return lambda: setattr(ML, "en", old)

    # F14 · NHÃN ĐỌC TRÙNG CHỈ SỐ CỦA SÂN KIA — §36 tái sinh ngay giữa chỗ vừa dựng ba cổng chặn nó.
    if has_kind(label, "ua"):
        punch_decl("nhãn User Tổng đọc trùng Total User của sân UA", _clash_label, "TRÙNG nhãn")
    else:
        no_bia("F", "nhãn User Tổng đọc trùng Total User của sân UA",
               "điều khoản (21d) so với bộ nhãn của sân vũ trụ UA, mà trang này không có sân đó")

    def _arppu_decl():
        old_d, old_fv = X.DERIVED_BUS, X.factor_value
        # Tử số của `ARPPU` đổi từ `Transfer` sang `Re` đầy đủ — cộng lại cả `Admob` lẫn `Web`.
        new_d = tuple(("arppu", "re", t[2], t[3]) if t[0] == "arppu" else t for t in old_d)
        X.DERIVED_BUS = new_d
        X.factor_value = lambda row, name, per, derived=new_d: old_fv(row, name, per, derived)

        def undo():
            X.DERIVED_BUS, X.factor_value = old_d, old_fv
        return undo

    # F15 · ĐỔI TỬ SỐ CỦA `ARPPU` SANG `Re` ĐẦY ĐỦ NGAY TRONG BẢNG KHAI: tích ba nhân tử vượt đúng
    #       phần `Admob` + `Web`, nên đồng nhất thức `User Tổng × %CR_Tổng × ARPPU = Transfer`
    #       không còn khép. Bản trước đục vào `arpu`, một trường KHÔNG còn là nhân tử từ
    #       28/08/2026 — đòn cũ không phá gì mà vẫn in dấu tích.
    punch_decl("bảng khai đổi tử số ARPPU sang Re đầy đủ",
               _arppu_decl, "đồng nhất thức KHÔNG khép")

    # ─────────────────────────────────────────────── (21) BẢNG LỚP 1 của chiều nhân tử
    if not tables.exists():
        rec("F", "có file bảng lớp 1 để đục lỗ", False, f"chưa có {tables.name}")
        return
    thtml = tables.read_text(encoding="utf-8")

    def punch_tbl(name, mut, want):
        if mut == thtml:
            rec("F", name, False, "không tìm thấy chỗ đục trong file bảng lớp 1")
            return
        q = td / f"tables_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("F", name, EG.check_factor_decl_x(base, label, tables=q), want)

    # F16 · BẢNG NHÂN TỬ BIẾN MẤT khỏi bản đọc-khi-tắt-JS — người không chạy JS mất hẳn phép phân rã.
    punch_tbl("bảng nhân tử biến mất khỏi file bảng lớp 1",
              thtml.replace('data-factor="', 'data-khac="'), "data-factor")

    m = EG.M_FSEC.search(thtml)
    if m is None:
        rec("F", "đọc được một bảng nhân tử trong file bảng lớp 1", False,
            "không khớp được `EG.M_FSEC` — neo của phép đục lỗ đã chết")
        return
    rows = re.findall(r"<tr>.*?</tr>", m.group(3), re.S)

    # F17 · BỎ DÒNG KIỂM CUỐI — bản tắt JS không còn hai vế để đối chiếu, người đọc phải tự cộng ba
    #       con số ĐÃ LÀM TRÒN rồi tin kết quả của chính mình.
    punch_tbl("bỏ dòng kiểm cuối của bảng nhân tử",
              thtml.replace(rows[-1], "", 1), "dòng thân")

    # F18 · HAI VẾ IN HAI SỐ KHÁC NHAU mà bảng vẫn đủ dòng — đúng dạng hỏng mà phép đếm dòng bỏ qua.
    bad = re.sub(r"(<td[^>]*>)([^<]*tr)(</td>)", r"\g<1>+9.999,9 tr\g<3>", rows[-1], count=1)
    punch_tbl("hai dòng kiểm của bảng nhân tử in hai số khác nhau",
              thtml.replace(rows[-1], bad, 1), "HAI VẾ")



# ═══════════════════════════════════════════════════════════ G · PHẠM VI · BA NHÁNH · GIAO DIỆN
def group_g(label: str, td: Path) -> None:
    """G · BỐN PHÉP MỚI CỦA 28/08/2026 — đục lỗ vào GÓI LÁ, vào BẢNG KHAI và vào TRANG THẬT.

    Nhóm này canh phép sửa vừa làm, và mỗi đòn nhắm đúng một cách nó có thể lặng lẽ lùi lại:

      · **(22) phạm vi** — `orders_app` là một phép TRỪ có thật. Ba đòn: trả nó về đúng `Số đơn`
        (phép sửa chưa chạy) · bỏ `orders_web` (mất đơn thật khi cộng lại) · cho một lát Web mang
        `User Tổng` (giả định gốc đã đổi mà không ai chốt).
      · **(23) ba nhánh** — bốn đòn: bịa một mẫu số user cho `Web` · kéo node cha về `Re` đầy đủ ·
        gỡ chip *không sinh đơn* của `Admob` · đổi câu khoá của `Admob` sang câu "đứng sai chỗ".
      · **(24) một cái tên, hai đường số** — hai đòn: bỏ `GSKIP` (ô tích bật lên là `Transfer`
        nhân đôi, 14.094.998.408 = 1,73 lần cả `Re`) · lệch trường `transfer` khỏi `IAP + Mobile`.
      · **(25) ba lỗi giao diện** — ba đòn, MỖI LỖI MỘT ĐÒN, dựng lại đúng bản trước khi vá.

      · **XOÁ KHAI BÁO LÀ TẮT CỔNG** — sáu đòn thêm 28/08/2026 sau một vòng đục lỗ độc lập, xem
        khối riêng ở cuối hàm. Đây là lớp lỗi đã xuất hiện LẦN THỨ TƯ trong bộ này (`MERGE_GROUPS`
        · `BIZ_FACTOR_DIMS` · bảng khai nhân tử, nay tới `locked` / `branches` / `FIELD_CHIPS` /
        `BIZ_CHIPS` / `WHY` / `NODIM_PICK`), nên nó được đục thành một khối chứ không rải lẻ.

    ĐÒN VÀO GÓI LÁ (`punch_pay`) là dạng thứ ba của bộ này, cạnh đòn vào HTML và đòn vào bảng khai:
    `orders_app` không nằm trong một dòng JS nào để `str.replace` được — nó là một CỘT, và chỗ duy
    nhất đục được nó là tập lát mà cổng đọc.
    """
    import copy
    _LABEL[0] = label
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("G", "cả nhóm G (phạm vi tử/mẫu · ba nhánh của Re · hai đường đọc Transfer)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    tables = tables_of(label)
    if not page.exists():
        rec("G", "có trang thật để đục lỗ bốn phép mới", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "scope_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = (EG.check_scope_x(label) + EG.check_branches_x(base, label)
             + EG.check_transfer_two_ways_x(base, label) + EG.check_deadend_x(base, label))
    if not rec("G", "bốn phép mới của trang thật sạch trước khi đục lỗ", not clean,
               "; ".join(clean)[:220]):
        return

    def punch(fn, name, old, new, want, n=1):
        """Đổi một dòng JS trong trang thật rồi đòi ĐÚNG phép `fn` kêu."""
        q = td / f"scope_{len(_res)}.html"
        mut = html.replace(old, new, n)
        if mut == html:
            rec("G", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("G", name, fn(q, label), want)

    def punch_pay(name, mut, want):
        """Đục vào GÓI LÁ của sân Business rồi đòi phép (22) kêu — hoàn nguyên dù có ném lỗi."""
        st = EG.stage_of(label, "uab")
        old = st["payload"]
        st["payload"] = mut(copy.deepcopy(old))
        try:
            expect_red("G", name, EG.check_scope_x(label), want)
        finally:
            st["payload"] = old

    def punch_mod(name, fn, patch, want):
        """Vá tạm một bảng khai rồi đòi `fn` kêu — hoàn nguyên dù có ném lỗi."""
        undo = patch()
        try:
            expect_red("G", name, fn(base, label), want)
        finally:
            undo()

    # ─────────────────────────────────────────────── (22) PHẠM VI CỦA TỬ SỐ VÀ MẪU SỐ
    def _same(pay):
        for sl in pay["slices"]:
            v = sl["v"]
            if "orders" in v:
                v["orders_app"] = list(v["orders"])
            else:
                v.pop("orders_app", None)
        return pay

    # G1 · PHÉP TRỪ CHƯA CHẠY: `orders_app` bằng đúng `Số đơn` ở mọi lát. Mọi phép cộng vẫn khít,
    #      mọi bảng vẫn đầy, chỉ có `%CR_Tổng` phồng trở lại 1,2978% — dạng hỏng im lặng nhất.
    punch_pay("orders_app lấy thẳng Số đơn (phép trừ chưa chạy)", _same, "PHÉP DƯƠNG ĐỎ")

    def _drop_web(pay):
        for sl in pay["slices"]:
            if sl.get("plat") == X.BUS_WEB_PLATFORM:
                sl["v"].pop("orders_web", None)
        return pay

    # G2 · MẤT ĐƠN THẬT: bỏ `orders_web` thì `orders_app` + đơn Web không còn cộng lại thành
    #      `Số đơn`, và 628 đơn biến mất khỏi mọi phép đối chiếu.
    punch_pay("bỏ orders_web ở lát Web (628 đơn biến mất khỏi phép cộng)",
              _drop_web, "mất đơn thật")

    def _web_users(pay):
        for sl in pay["slices"]:
            if sl.get("plat") == X.BUS_WEB_PLATFORM:
                sl["v"]["users"] = [1000, 900, 800]
                break
        return pay

    # G3 · GIẢ ĐỊNH GỐC ĐỔI MÀ KHÔNG AI CHỐT: nguồn bắt đầu đo user Web. Khi đó nhánh `Web` có mẫu
    #      số user và bản hai nhân tử không còn đúng — cổng phải DỪNG, không tính tiếp.
    punch_pay("một lát Web mang User Tổng (giả định gốc đã đổi)", _web_users, "MANG `User Tổng`")

    # ─────────────────────────────────────────────── (23) BA NHÁNH CỦA `Re`
    def _web_cr():
        fd = XB.FACTOR_DIMS["driver"]
        old = copy.deepcopy(fd["branches"])
        for b in fd["branches"]:
            if b["root"] == X.BUS_WEB_FACTOR_ROOT and "cr" not in b["parts"]:
                b["parts"] = list(b["parts"]) + ["cr"]
        return lambda: fd.__setitem__("branches", old)

    # G4 · BỊA MỘT MẪU SỐ CHO `Web`: thêm node `%CR_Tổng` vào nhánh không có lấy một lát nào mang
    #      `User Tổng`. Đây đúng là lỗi mà lượt 28/08/2026 sinh ra để sửa, dựng lại nguyên bản.
    punch_mod("thêm node %CR cho nhánh Web (bịa một mẫu số user không tồn tại)",
              EG.check_branches_x, _web_cr, "chia cho `User Tổng`")

    def _root_re():
        fd = XB.FACTOR_DIMS["driver"]
        keep = (X.BUS_FACTOR_ROOT, fd["root"], copy.deepcopy(fd["branches"]))
        X.BUS_FACTOR_ROOT = "re"
        fd["root"] = "re"
        fd["branches"] = ([{"root": "re", "parts": list(fd["parts"])}]
                          + [b for b in fd["branches"] if b["root"] != keep[1]])

        def undo():
            X.BUS_FACTOR_ROOT, fd["root"], fd["branches"] = keep
        return undo

    # G5 · KÉO NODE CHA VỀ `Re` ĐẦY ĐỦ. Phép nhân VẪN KHÉP về số học — đó là lý do điều khoản đếm
    #      phạm vi (21b2) phải tồn tại: `Re` gồm `Admob` 698.441.291 đ, một khoản không sinh đơn.
    punch_mod("đổi node cha của đồng nhất thức về Re đầy đủ",
              lambda b, l: EG.check_factor_decl_x(b, l, tables=tables), _root_re, "GỒM")

    # G6 · GỠ CHIP *không sinh đơn* CỦA `Admob`. Không có chip thì nó đứng cạnh `Transfer` và `Web`
    #      trông y hệt hai nhánh kia, và người đọc bấm vào rồi tưởng trang hỏng — đúng câu Leader
    #      hỏi ngày 28/08/2026.
    punch(EG.check_branches_x, "gỡ chip “không sinh đơn” của Admob",
          '"field_chips":{"admob":"noorders"}', '"field_chips":{}', "KHÔNG mang chip")

    # G7 · ĐỔI CÂU KHOÁ CỦA `Admob` SANG CÂU "ĐỨNG SAI CHỖ". Hai câu KHÁC NGHĨA: câu kia hứa rằng
    #      đi tới đúng node là mở được, trong khi ở đây không có phép phân rã nào tồn tại.
    punch(EG.check_branches_x, "Admob khoá bằng câu “đứng sai chỗ” thay vì “không sinh đơn”",
          "var lk=(xd.locked||{})[st.i];", "var lk=null;", "chứ không phải")

    # ─────────────────────────────────────────────── (24) MỘT CÁI TÊN, HAI ĐƯỜNG SỐ
    # G8 · BỎ `GSKIP`: vòng `FIELDS` cộng trường `transfer` rồi vòng `extra` cộng lần nữa lên CÙNG
    #      một khoá — bật ô tích lên là con số NHÂN ĐÔI (7.047.499.204 → 14.094.998.408, tức 1,73
    #      lần cả `Re`), và nó nhân đôi im lặng vì cả hai đường đều có thật.
    punch(EG.check_transfer_two_ways_x, "bỏ GSKIP — ô tích bật lên là Transfer nhân đôi",
          "if(GSKIP[f]) continue;", "", "cùng một cái tên")

    # G9 · LỆCH TRƯỜNG `transfer` KHỎI `IAP + Mobile` ở tầng lá — một đồng mỗi lát, không đủ để
    #      đổi một chữ số nào trên mặt node, nhưng hai đường số đã nói hai chuyện.
    punch(EG.check_transfer_two_ways_x, "trường transfer lệch IAP + Mobile một đồng mỗi lát",
          "var cur=NUM(VF(v,f)[0]);",
          "var cur=NUM(VF(v,f)[0]); if(f==='transfer'&&cur!==null) cur+=1;",
          "HAI con số")

    # ─────────────────────────────────────────────── (25) BA LỖI GIAO DIỆN
    # G10 · NGÕ CỤT CÂM: bỏ lớp chờ rỗng khỏi `levels`. Số ô chọn chiều buộc chặt vào
    #       `levels.length-1`, nên ô chọn của khe cuối KHÔNG được dựng — bấm xong node cuối mà số ô
    #       chọn vẫn y nguyên, và ô gần nhất là điều khiển của lớp TRÊN.
    punch(EG.check_deadend_x, "ngõ cụt câm — lớp chờ rỗng bị bỏ khỏi levels",
          "if(lvN.nodes.length || open) levels.push(lvN);",
          "if(lvN.nodes.length) levels.push(lvN);", "số ô chọn chiều vẫn là")

    # G11 · BA KHỐI CHỮ NÓI SAI: để `pend` ở lại một chiều KHÔNG hợp lệ. Trang in "0 ô ở bậc
    #       Project… Bấm một ô để bổ tiếp", "bậc tiếp theo Project (0 ô)" và một lý do SAI HẲN —
    #       "Kỳ so sánh không ghép được lát nào ở tầng này".
    punch(EG.check_deadend_x, "ba khối chữ ở bậc sâu nhất nói sai (pend ở lại chiều không hợp lệ)",
          "        pend=alt;", "        pend=pend;", "KHÔNG mang câu")

    # G12 · NODE BỊ SIDEBAR CHE: bỏ phép né thanh `Current flow` (`.nvrail`, `z-index:8`). Đo
    #       27/08/2026: node `Team Hanzii` nằm dưới thanh và cú bấm chuột thật HẾT GIỜ 30 giây.
    #       ĐÒN NÀY ĐÃ CÓ LÚC CHẾT LẶNG LẼ, và đó là lý do phép (25) vừa được sửa: nó gõ cứng sân
    #       `uab`, mà ở sân đó phép chừa chỗ trong `safeBox` một mình đã đủ nên cổng im. Chỗ thật
    #       sự hỏng nằm ở sân UA, khổ 988×596: node `JP` của bậc `mkt` nằm HẲN dưới thanh. Từ nay
    #       (25) soi cả hai sân, nên đòn này lại có răng.
    punch(EG.check_deadend_x, "bỏ phép chừa chỗ cho sidebar — node nằm dưới thanh, bấm không trúng",
          "      avoidRail(levels);", "", "node bị che")

    # ───────────────────────────── XOÁ KHAI BÁO LÀ TẮT CỔNG — lớp lỗi đã xuất hiện lần thứ tư
    #
    # Sáu điều khoản của (23) đều LẶP bảng khai (`for … in branches` · `for … in locked`) và ba
    # phép tra chuỗi của nó đều dùng `.get(..., "")`. Cả hai hình thức đều tự tắt khi bảng khai
    # rỗng đi: vòng lặp ngắn một lượt, phép tra ra chuỗi rỗng, và `if want and …` bỏ qua. Sáu đòn
    # dưới đây là sáu cách rút một mục ra khỏi bảng khai — trước lượt 28/08/2026 **cả sáu đều đi
    # lọt sạch**, kể cả đòn làm `Admob` mất trọn chip, mất câu lý do và tắt luôn điều khoản phạm
    # vi (21b2). Không đòn nào trong số này đổi một con số; chúng chỉ làm cổng thôi nhìn.

    def _drop_locked():
        fd = XB.FACTOR_DIMS["driver"]
        old = copy.deepcopy(fd["locked"])
        fd["locked"] = {}
        return lambda: fd.__setitem__("locked", old)

    # G15 · XOÁ BẢNG `locked`. `Admob` vẫn đứng trên cây, vẫn có số, nhưng không còn ai đòi nó
    #       mang chip, đòi nó khoá chiều `Nhân tử`, hay đòi nó nói lý do — và điều khoản phạm vi
    #       (21b2) cũng tắt theo, vì nó đọc chính bảng này để biết khoản nào không sinh đơn.
    punch_mod("xoá bảng `locked` — nhánh Admob mất chip, mất lý do, và (21b2) tắt theo",
              EG.check_branches_x, _drop_locked, "ngõ cụt (`locked`)")

    def _drop_web_branch():
        fd = XB.FACTOR_DIMS["driver"]
        old = copy.deepcopy(fd["branches"])
        fd["branches"] = [b for b in old if b["root"] != X.BUS_WEB_FACTOR_ROOT]
        return lambda: fd.__setitem__("branches", old)

    # G16 · RÚT NHÁNH `Web` KHỎI `branches`. Node `Web` vẫn hiện trên cây và vẫn bổ ra hai nhân
    #       tử, nhưng không còn phép kiểm nào đòi đúng bộ hai đó, đòi nó không mượn mẫu số user,
    #       hay đòi Σ đóng góp khép về ΔWeb.
    punch_mod("rút nhánh Web khỏi `branches` — không còn ai canh hai nhân tử của nó",
              EG.check_branches_x, _drop_web_branch, "bổ tiếp bằng gì")

    def _drop_field_chips():
        old = dict(XB.FIELD_CHIPS)
        XB.FIELD_CHIPS.clear()
        return lambda: XB.FIELD_CHIPS.update(old)

    # G17 · XOÁ `FIELD_CHIPS`. Phép tra `.get(lroot)` trả `None`, `want_chip` thành rỗng, và điều
    #       khoản (f) bỏ qua chính mình — đúng cú lùi mà G6 đục ở phía TRANG, nhưng đi từ phía
    #       BẢNG KHAI, chỗ `str.replace` không với tới.
    punch_mod("xoá `FIELD_CHIPS` — điều khoản chip tự bỏ qua chính nó",
              EG.check_branches_x, _drop_field_chips, "KHÔNG khai chip nào")

    def _drop_biz_chips():
        old = dict(XB.BIZ_CHIPS)
        XB.BIZ_CHIPS.clear()
        return lambda: XB.BIZ_CHIPS.update(old)

    # G18 · XOÁ `BIZ_CHIPS`. Bước tra THỨ HAI của cùng một chuỗi — `FIELD_CHIPS` còn nguyên nên
    #       trông như bảng khai vẫn đủ, nhưng mã chip trỏ vào một khoá chết.
    punch_mod("xoá `BIZ_CHIPS` — mã chip còn, câu chip thì không",
              EG.check_branches_x, _drop_biz_chips, "khoá chết")

    def _dead_why():
        fd = XB.FACTOR_DIMS["driver"]
        old = copy.deepcopy(fd["locked"])
        fd["locked"] = {k: "khoa_khong_ton_tai" for k in old}
        return lambda: fd.__setitem__("locked", old)

    # G19 · `locked` TRỎ MỘT KHOÁ `WHY` CHẾT. `_why_text` nuốt mọi lỗi và trả chuỗi rỗng, nên ba
    #       điều khoản mở đầu bằng `elif want_why` tắt cùng lúc — trang được phép khoá `Admob`
    #       mà không nói một chữ nào, và bảng khai vẫn "có đủ mục".
    punch_mod("`locked` trỏ một khoá WHY chết — ba điều khoản đọc lý do tắt cùng lúc",
              EG.check_branches_x, _dead_why, "KHÔNG có mục đó")

    def _drop_nodim_pick():
        old = XB.NODIM_PICK
        XB.NODIM_PICK = ""
        return lambda: setattr(XB, "NODIM_PICK", old)

    # G20 · XOÁ `NODIM_PICK` — cùng hình thức, ở phép (25): `if want_pick and …` tự tắt. Phép so
    #       byte của (17) bắt được cú này chỉ khi trang KHÔNG dựng lại; dựng lại thì hai bên cùng
    #       rỗng và cùng bằng nhau.
    punch_mod("xoá `NODIM_PICK` — ô chọn cuối hết chiều mà vẫn trưng tên một chiều",
              EG.check_deadend_x, _drop_nodim_pick, "`explore_blocks.NODIM_PICK` rỗng")

    # ───────────────── (21f) CÂU KHẲNG ĐỊNH TRONG KHỐI *GIỚI HẠN* — VĂN XUÔI CŨNG PHẢI ĐÚNG
    #
    # Khối *Giới hạn* nằm ngoài mọi phép đo số của bộ này: (17) so byte BẢNG KHAI chứ không so câu
    # chữ, (18)–(21) đo trên hàng gộp và bảng lớp 1. Câu công bố đồng nhất thức từng gõ cứng ba tên
    # của công thức CŨ, nên sau khi đổi node cha nó ghép `%CR_Tổng` MỚI với `ARPU` CŨ, in ra
    # 7.760.761.646 VND rồi khẳng định *"đúng bằng Revenue của kỳ"* — trong khi Revenue là
    # 8.130.097.681. Cả trang vẫn `25/25 sạch`, và lỗi chỉ lộ ra lúc đối chiếu bản đang phát hành
    # với bản vừa dựng. Hai đòn dưới đây dựng lại đúng hai nửa của nó.
    _mroot = EG._mlabel(X.BUS_FACTOR_ROOT)
    _mother = EG._mlabel("re" if X.BUS_FACTOR_ROOT != "re" else "me")

    # G21 · GỌI TÊN NODE CHA KHÁC. Phép nhân vẫn ra đúng số nó in, chỉ cái tên ở vế "đúng bằng …"
    #       là của một chỉ số khác — đúng hình dạng lỗi đã xảy ra.
    punch(EG.check_factor_decl_x,
          "câu khẳng định ở khối Giới hạn gọi tên node cha khác bảng khai",
          f"đúng bằng {_mroot} của kỳ", f"đúng bằng {_mother} của kỳ", "tra nhầm chỗ")

    # G22 · THÊM MỘT THỪA SỐ vào vế trái: phép nhân không còn ra con số mà chính câu đó in ngay
    #       sau dấu `=`. Đòn này canh điều khoản (a), tức phần "câu tự mâu thuẫn với số của nó".
    punch(EG.check_factor_decl_x,
          "vế trái câu khẳng định thừa một thừa số — tích không ra con số đã in",
          "khép chính xác: ", "khép chính xác: 2 × ", "tự mâu thuẫn")

    # ─────────────────────────────────────────────── (21) BẢNG LỚP 1 THEO NHÁNH
    if not tables.exists():
        rec("G", "có file bảng lớp 1 để đục lỗ theo nhánh", False, f"chưa có {tables.name}")
        return
    thtml = tables.read_text(encoding="utf-8")

    def punch_tbl(name, mut, want):
        if mut == thtml:
            rec("G", name, False, "không tìm thấy chỗ đục trong file bảng lớp 1")
            return
        q = td / f"tables_g_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("G", name, EG.check_factor_decl_x(base, label, tables=q), want)

    # G13 · GỠ MÓC NHÁNH khỏi thẻ bảng: hai nhánh cùng một `cmp` dồn về một khoá, bản sau ĐÈ bản
    #       trước, và bản đọc-khi-tắt-JS mất trọn một nhánh trong khi vẫn "đủ số bảng".
    punch_tbl("gỡ móc data-root — hai nhánh dồn về một khoá, một nhánh biến mất",
              thtml.replace('data-root="', 'data-khac="'), "KHÔNG có bảng lớp 1")

    # G14 · XOÁ KHỐI KHAI CỦA NHÁNH KHOÁ. Hai nhánh kia có bảng, `Admob` im lặng — người đọc đếm
    #       hai bảng trên một cây ba nhánh rồi kết luận nhánh thứ ba bị quên.
    m = re.search(r'<section class="[^"]*" data-factor="[^"]*" data-root="[^"]*" '
                  r'data-locked="1">.*?</section>', thtml, re.S)
    if m is None:
        rec("G", "đọc được khối khai của nhánh khoá trong file bảng lớp 1", False,
            "không khớp được thẻ `data-locked` — neo của phép đục lỗ đã chết")
    else:
        punch_tbl("xoá khối khai của nhánh khoá Admob khỏi bản đọc-khi-tắt-JS",
                  thtml.replace(m.group(0), "", 1), "không có khối khai")


# ═══════════════════════════════════════════════════════════ chạy

# ═══════════════════════════════════════════════════════════ nhóm H · dòng tỉ số in đủ ba con số
def group_h(label: str, td: Path) -> None:
    """H · BỐN PHÉP CỦA 01/09/2026 — và ba vùng mù đã đo được trước khi có nhóm này.

    Tới trước lượt này bộ đục lỗ **KHÔNG có một đòn nào** cho `node_lines`, cho phép (14)
    `check_ratio_recomputed_x`, và cho các phép (12)(13)(15)(16). Tức phép DUY NHẤT đọc hai dòng tỉ
    số **chưa từng bị chứng minh là còn răng** — và nó đã lặng lẽ mất răng thật: điều khoản (14d′)
    dùng chỉ số cứng `lines[0]`/`lines[1]` trên sân Business, nên khi sân đó rút còn MỘT dòng
    (28/08/2026) thì `pairs` thành rỗng và điều khoản **xanh vĩnh viễn** trong khi chữ vẫn còn
    nguyên. Đó là lần thứ năm lớp lỗi "phép kiểm nghỉ việc trong im lặng" xuất hiện trong bộ này.

    Sáu đòn bắt buộc của lượt này, mỗi đòn dựng lại đúng một cách dòng tỉ số có thể rã ra:
      · xoá / làm rỗng `node_lines`            → (26)(27) phải đỏ
      · đổi thứ tự `node_lines`                → (38e) phải đỏ ở CẢ HAI ca: dòng cộng thô lên đầu,
                                                 và đảo hai dòng ghép của sân UA. Đòn này bắn vào
                                                 (27) tới 04/09/2026, rồi mất răng khi (27) học
                                                 miễn trừ cho sân GIÁ — xem chú thích tại H3.
      · in mức GỘP của node thay mức phép chia → (26)(27) phải đỏ — **đòn quan trọng nhất lượt này**
      · tử số lệch mẫu số MỘT ĐỒNG             → tầng số phải DỪNG SẠCH (mặt node không đủ chữ số
                                                 để thấy một đồng, nên chỗ chặn đúng là tầng số)
      · bỏ nhãn / vế còn lại khỏi khuôn        → (26)(27) phải đỏ
      · bản Python in khác bản JS              → (29) phải đỏ
    """
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("H", "cả nhóm H (dòng tỉ số in đủ ba con số)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    if not page.exists():
        rec("H", "có trang thật để đục lỗ dòng tỉ số", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "ratio_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = (EG.check_ratio_closes_x(base, label) + EG.check_ratio_used_x(base, label)
             + EG.check_two_builders_x(base, label) + EG.check_contrast_new_x(base, label)
             + EG.check_ratio_recomputed_x(base, label))
    if not rec("H", "năm phép của dòng tỉ số sạch trước khi đục lỗ", not clean,
               "; ".join(clean)[:220]):
        return

    def punch(fn, name, old, new, want, n=1):
        """Đổi một dòng JS của TRANG THẬT rồi đòi ĐÚNG phép `fn` kêu."""
        q = td / f"ratio_{len(_res)}.html"
        mut = html.replace(old, new, n)
        if mut == html:
            rec("H", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("H", name, fn(q, label), want)

    def punch_cfg(fn, name, ns, mut, want):
        """Đục vào BẢNG KHAI ĐANG NHÚNG TRÊN TRANG — trang chạy bằng luật đã bị đổi."""
        pat = r'<script type="application/json" id="%s-cfg">(.*?)</script>' % ns
        m = re.search(pat, html, re.S)
        if not m:
            rec("H", name, False, f"trang thật không có gói `{ns}-cfg`")
            return
        obj = json.loads(m.group(1))
        if not mut(obj):
            rec("H", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        q = td / f"ratio_cfg_{len(_res)}.html"
        q.write_text(html[:m.start(1)] + j + html[m.end(1):], encoding="utf-8", newline="\n")
        expect_red("H", name, fn(q, label), want)

    def punch_decl(fn, name, ns, mut, want):
        """Đục vào BẢNG KHAI mà CỔNG đọc — hoàn nguyên dù có ném lỗi.

        Khác `punch_cfg`: chỗ này đổi thứ mà cổng TIN, không đổi thứ trang CHẠY. Hai hướng đục cho
        hai lớp lỗi khác nhau — trang chạy sai luật (cổng phải thấy), và luật tự nó nói một điều
        vô nghĩa (cổng phải từ chối thay vì im lặng đo theo).
        """
        st = EG.stage_of(label, ns)
        if not st:
            rec("H", name, False, f"kỳ này không có sân {ns}")
            return
        old = st["cfg"]
        st["cfg"] = json.loads(json.dumps(old))
        if not mut(st["cfg"]):
            st["cfg"] = old
            rec("H", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        try:
            expect_red("H", name, fn(base, label), want)
        finally:
            st["cfg"] = old

    # ───────────────────────────────────── `node_lines` — bảng khai chưa từng có một đòn nào
    # H1 · BẢNG KHAI RỖNG PHẢI LÀ ĐỎ. Xoá `node_lines` là gỡ hết dòng tỉ số khỏi mặt node, và một
    #      phép kiểm không còn gì để kiểm thì nó XANH vì không thấy gì — đúng lớp lỗi mà
    #      `MERGE_GROUPS` rỗng đã phơi ra ngày 27/08/2026.
    punch_decl(EG.check_ratio_used_x, "bảng khai `node_lines` rỗng", "uab",
               lambda o: (o.update({"node_lines": []}), True)[1], "rỗng")

    # H2 · Cùng chỗ ấy nhưng đục vào TRANG: mặt node thôi in phép chia nào, mà cổng vẫn phải kêu
    #      thay vì đếm ra 0 dòng rồi báo xanh.
    punch_cfg(EG.check_ratio_closes_x, "trang thôi in dòng tỉ số nào", "uab",
              lambda o: (o.update({"node_lines": [], "read_lines": []}), True)[1],
              "KHÔNG đọc được")

    # H3 · ĐỔI THỨ TỰ `node_lines` — dòng CỘNG THÔ lên vị trí 0. Không một con số nào trên trang
    #      đổi, nhưng `ratioChips()` chỉ đọc `LINES[0]` nên ba chip `nocost`/`norev`/`cover` tắt
    #      hết trong im lặng, và `sevOf` chấm màu node chi phí theo một phép chia khác.
    #
    #      ĐÒN NÀY ĐÃ MẤT RĂNG MỘT LƯỢT, và nó mất theo đúng kiểu đáng ghi lại. Bản trước bắn vào
    #      (27) và ăn câu *"không có độ phủ mẫu số"*: dòng cộng thô không ghép theo lát nên (27)
    #      thấy `ratio_cover` trả `None` rồi đỏ. Ngày 04/09/2026 sân GIÁ ra đời với dòng đầu VỐN
    #      là cộng thô (cặp `(transfer, orders_app)` cố ý vắng `BUS_RATIO_PAIRS`), nên (27) phải
    #      học một miễn trừ ĐO ĐƯỢC: dòng đầu khai `raw_sum` + có đủ hai chip lý do thì hợp lệ. Sân
    #      Business khai `mere_full` trong `raw_sum` và có đủ hai chip ⇒ đòn này đi qua cửa miễn
    #      trừ và (27) XANH. Một đòn đúng, một phép đúng, và cái mất là **hiệu lực của đòn**.
    #
    #      Nay nó bắn vào (38e) — chỗ ĐÚNG của luật này. Câu hỏi không phải *"dòng đầu có độ phủ
    #      không"* mà *"dòng đầu có phải nguồn màu sân đã khai không"*, và câu ấy không có cửa miễn
    #      trừ nào cả: `sev_line` là một lời khai độc lập, đảo thứ tự là hai lời khai nói hai chuyện.
    punch_decl(EG.check_stage_identity_x,
               "`node_lines` đảo thứ tự — dòng cộng thô lên đầu", "uab",
               lambda o: (o.update({"node_lines": ["mere_full"] + list(o["node_lines"])}),
                          True)[1], "nguồn màu")

    # H3b · CÙNG LUẬT, KHÔNG DÍNH DÒNG CỘNG THÔ — đảo hai dòng của sân UA (`CPI Ads` ↔ `CPI Tổng`).
    #       Cả hai đều là tỉ số GHÉP, cả hai đều có độ phủ, nên mọi cửa miễn trừ của (27) không liên
    #       quan: đòn này chứng minh (38e) canh CƠ CHẾ (thứ tự bảng khai đổi nguồn màu) chứ không
    #       canh riêng ca dòng-cộng-thô. Sau cú đảo, mặt mọi node chi phí của sân UA chấm màu theo
    #       `CPI Tổng` thay vì `CPI Ads` — hai con số đi ngược nhau ở chính node gốc kỳ 2026-07
    #       (`CPI Ads −5,0%` xanh, `CPI Tổng +1,2%` đỏ), tức cả sân đổi kết luận màu.
    if _lines2 := [s for s in EG.stages(label)
                   if len(((s.get("cfg") or {}).get("node_lines") or [])) >= 2]:
        punch_decl(EG.check_stage_identity_x,
                   "`node_lines` đảo thứ tự ở sân có HAI dòng tỉ số ghép", _lines2[0]["ns"],
                   lambda o: (o.update({"node_lines": list(reversed(o["node_lines"]))}),
                              True)[1], "nguồn màu")
    else:
        no_bia("H", "`node_lines` đảo thứ tự ở sân có HAI dòng tỉ số ghép",
               "không sân nào trên trang khai từ hai dòng tỉ số, nên đảo thứ tự không đổi gì")

    # H3c · LÀM RỖNG `sev_line`. Cùng họ với H1: một bảng khai rỗng phải là ĐỎ, không phải một dấu
    #       tích trống. Rỗng thì vế "dòng đầu là nguồn màu đã khai" không so được gì, và một vế
    #       không chạy đọc lên y hệt một vế đã qua — đúng cơ chế đã đếm được sáu lần trong bộ này.
    punch_decl(EG.check_stage_identity_x, "bảng khai `sev_line` rỗng", "uab",
               lambda o: (o.update({"sev_line": ""}), True)[1], "RỖNG")

    # H3e · LÀM RỖNG BẢNG `units` CỦA MỘT ĐIỂM ĐẦU TỈ SỐ. Đòn này ĐI LỌT trọn 38 phép + 207 đòn
    #       ngày 05/09/2026: rút `ARPPU_UNITS` về `{"*": "đơn"}` thì trang in `534.063 đơn` cho một
    #       con số đang đo ĐỒNG TRÊN MỖI ĐƠN. Phép chia đúng, mẫu số đúng, Σ khép — chỉ có cái tên
    #       đơn vị nói ngược con số đứng cạnh nó, và cả (17) lẫn (29) đều mù vì hai bộ dựng cùng
    #       đọc bảng đã teo. Nay (38f) neo vào `root_kind` (đọc `meta.derived` của GÓI), thứ không
    #       teo theo bảng khai.
    _rat = next((s for s in EG.stages(label)
                 if any(EG.root_kind(s, r) == EG.ROOT_RATIO for r in (s.get("roots") or ()))), None)
    if _rat is not None:
        punch_decl(EG.check_stage_identity_x,
                   "bảng `units` mất đơn vị của điểm đầu TỈ SỐ (mức giá in ra đơn vị của phép đếm)",
                   _rat["ns"],
                   lambda o: (o.update({"units": {"*": (o.get("units") or {}).get("*", "đơn")}}),
                              True)[1], "TỈ SỐ")
    else:
        no_bia("H", "bảng `units` mất đơn vị của điểm đầu TỈ SỐ",
               "không sân nào trên trang có điểm đầu là tỉ số")

    # H3f · SỔ CƠ CẤU GÓI: ô đơn giá KHÔNG TỒN TẠI in `0` thay vì `—`. Đòn này cũng đi lọt ngày
    #       05/09/2026. Bia đếm được ở kỳ 2026-07: 5/38 ô gói có `price is None` (bán ra tiền mà
    #       không ghi được đơn nào), và `0` ở đó đọc thành *"gói này bán 0 đồng một đơn"* — §40 ở
    #       cột dễ tin nhất của bảng, vì một cột đơn giá toàn số thì mắt không dừng ở đâu cả.
    #       ĐỤC VÀO Ô `<td>`, KHÔNG ĐỤC VÀO CHỮ. Bản đầu của đòn này thay dấu gạch ĐẦU TIÊN của
    #       mục `data-bizbook` đầu tiên — mà trên trang ĐỦ BỘ, hai dấu gạch của mục ấy đều nằm
    #       trong câu dẫn (`(8 gói) — cơ cấu vs…` và `Số của sổ KHÔNG phải số của node —`), còn 4 ô
    #       `—` thật thì nằm ở mục `arppu_web`. Đòn khi đó sửa một dấu gạch trong CHỮ, cổng không
    #       kêu (đúng), và bộ đục lỗ báo "cổng KHÔNG kêu" về một cái cổng chưa bao giờ bị đục —
    #       đúng lớp lỗi mà chính nhóm này canh. Nay tìm mục nào có `<td>—</td>` thật.
    # H3g · CHIỀU NGƯỢC của J11 — hậu tố `(cộng thô)` CÒN trong bảng khai nhưng NHÃN in ra không
    #       mang nó. Không đục được ở cấp module (`biz_cfg` dựng `derived_label` TỪ CHÍNH
    #       `RAW_SUM_LINES`, nên đổi bảng là đổi luôn nhãn và hai bên vẫn khớp — đúng cái bẫy "hai
    #       bộ dựng đọc cùng một bảng đã lệch"). Ở đây đục vào `cfg` của sân để hai lời khai tách
    #       nhau ra, và cổng phải nói bảng khai một đằng cái tên người đọc thấy một nẻo.
    _rs = next((s for s in EG.stages(label) if ((s.get("cfg") or {}).get("raw_sum") or {})), None)
    if _rs is not None:
        def _strip_sfx(o):
            raws, lbl = (o.get("raw_sum") or {}), (o.get("derived_label") or {})
            nm = next((k for k in raws if k in lbl), None)
            if nm is None:
                return False
            lbl[nm] = str(lbl[nm]).replace(str(raws[nm].get("suffix") or ""), "")
            return True

        punch_decl(lambda p, l: EG.check_cover_chip_x(l),
                   "nhãn dòng cộng thô không mang hậu tố đã khai", _rs["ns"],
                   _strip_sfx, "nói một nẻo")
    else:
        no_bia("H", "nhãn dòng cộng thô không mang hậu tố đã khai",
               "không sân nào trên trang khai `raw_sum`")

    _tbl = tables_of(label)
    if _tbl.exists():
        _t = _tbl.read_text(encoding="utf-8")
        _cell = re.compile(r"<td[^>]*>—</td>")
        _m = next((m for m in re.finditer(
            r'<section[^>]*\sdata-bizbook="[^"]*"(?![^>]*data-locked)[^>]*>.*?</section>', _t, re.S)
            if _cell.search(m.group(0))), None)
        if _m:
            _c = _cell.search(_m.group(0))
            _q = _m.group(0)[:_c.start()] + _c.group(0).replace(">—<", ">0<") \
                + _m.group(0)[_c.end():]
            expect_red("H", "sổ cơ cấu gói in `0` ở ô đơn giá KHÔNG TỒN TẠI",
                       EG.check_bizbook_dash(_t[:_m.start()] + _q + _t[_m.end():], label), "§40")
            # Chiều ngược lại — một đơn giá CÓ THẬT bị giấu sau dấu gạch.
            _n = re.search(r"<tr><td[^>]*>[^<]+</td><td[^>]*>([\d][\d.]*)</td>", _m.group(0))
            if _n:
                _q2 = (_m.group(0)[:_n.start(1)] + "—" + _m.group(0)[_n.end(1):])
                expect_red("H", "sổ cơ cấu gói giấu một đơn giá có thật sau dấu gạch",
                           EG.check_bizbook_dash(_t[:_m.start()] + _q2 + _t[_m.end():], label),
                           "bị giấu sau dấu gạch")
            else:
                no_bia("H", "sổ cơ cấu gói giấu một đơn giá có thật sau dấu gạch",
                       "mục `Pack mix` đục được không có ô đơn giá nào in ra số")
        else:
            no_bia("H", "sổ cơ cấu gói in `0` ở ô đơn giá KHÔNG TỒN TẠI",
                   "file bảng lớp 1 của kỳ này không có mục `Pack mix` nào mang ô `<td>—</td>`")
    else:
        rec("H", "có file bảng lớp 1 để đục sổ cơ cấu gói", False, f"chưa có {_tbl.name}")

    # H3d · BỎ MỘT ĐIỂM ĐẦU KHỎI HAI BẢNG THANG (`money` / `counts`). Trước 04/09/2026 oracle của
    #       (6) chọn thang bằng một phép đoán — `1e6 if root in money else 1.0` — nên trường vắng
    #       `money` rơi ngầm về thang 1 và không ai biết. Đoán đúng thì im, đoán sai thì đỏ ở 100%
    #       số ô rồi ngưỡng bị nới. Nay thiếu khai là DỪNG kèm tên trường, ngay trước khi mở trình
    #       duyệt — nên đòn này rẻ như một phép đọc bảng khai.
    _ua0 = next(iter(EG.stages_of_kind(label, "ua")), None)
    if _ua0 is not None:
        punch_decl(lambda p, l: EG.check_drill_dom(p, l, max_paths=1),
                   "điểm đầu vắng cả `money` lẫn `counts` — oracle không biết thang in",
                   _ua0["ns"],
                   lambda o: (o.update({"counts": [c for c in (o.get("counts") or [])
                                                   if c != "total"]}), True)[1],
                   "thang")
    else:
        no_bia("H", "điểm đầu vắng cả `money` lẫn `counts` — oracle không biết thang in",
               "trang không có sân nào của vũ trụ UA để đục hai bảng thang")

    # H4 · HAI DÒNG TỈ SỐ Y HỆT NHAU ở sân còn hai dòng (điều khoản 14d′). Bản cũ của điều khoản
    #      này dùng chỉ số cứng `lines[0]`/`lines[1]` VÀ chỉ soi sân Business, nên nó xanh vĩnh
    #      viễn từ 28/08/2026. Đòn khai hai dòng TRÙNG TÊN dựng lại đúng tình trạng "dòng sau là
    #      bản sao câm của dòng trước".
    _ua = next(iter(EG.stages_of_kind(label, "ua")), None)
    if _ua is not None:
        punch_decl(EG.check_ratio_recomputed_x, "sân UA khai hai dòng tỉ số trùng tên", _ua["ns"],
                   lambda o: (o.update({"node_lines": [o["node_lines"][0], o["node_lines"][0]]}),
                              True)[1], "Y HỆT NHAU")
    else:
        no_bia("H", "sân UA khai hai dòng tỉ số trùng tên",
               "trang không có sân nào của vũ trụ UA")

    # H5 · Cùng điều khoản, đục vào TRANG: cả hai dòng in ra CÙNG một dòng tỉ số, nên dòng thứ hai
    #      biến mất khỏi mặt node mà mặt node vẫn có hai dòng chữ.
    if max_node_lines(label) >= 2:
        punch(EG.check_ratio_recomputed_x, "mặt node in dòng tỉ số đầu HAI LẦN",
              "LINES.forEach(function(nm){ ratioLine(b,nm,item.dr,item.row,other,item.cutd); });",
              "LINES.forEach(function(nm){ "
              "ratioLine(b,LINES[0],item.dr,item.row,other,item.cutd); });",
              "KHÔNG node nào in đủ")
    else:
        no_bia("H", "mặt node in dòng tỉ số đầu HAI LẦN",
               "không sân nào trên trang khai từ hai dòng tỉ số, nên in dòng đầu hai lần "
               "không đổi một ký tự nào")

    # ───────────────────────────────────── mức GỘP thay cho mức phép chia — đòn chính của lượt này
    # H6/H7 · MỘT DÒNG ĐỤC, HAI PHÉP PHẢI KÊU. Đây là cái bẫy mà cả lượt sửa 28/08/2026 đi gỡ: in
    #         mức gộp của node cạnh một tỉ số ghép. Ở node `Thị trường khác` mẫu số thật 275,2 tr
    #         còn mức gộp 803,1 tr — người đọc bấm máy tính ra một con số lệch gần BA LẦN.
    _GROSS = ("var num=dr[nm+'_cur_a'], den=dr[nm+'_cur_b'];",
              "var num=dr[nm+'_cur_a'], den=row[PAIRB[nm]+'_cur'];")
    punch(EG.check_ratio_used_x, "mẫu số in ra là mức GỘP của node", *_GROSS,
          want="phép chia THẬT SỰ dùng")
    punch(EG.check_ratio_closes_x, "mức gộp làm dòng ba số thôi tự khép", *_GROSS,
          want="KHÔNG tự khép")

    # H8 · TỬ SỐ LẤY NHẦM KỲ — ba con số vẫn "trông có thật", chỉ là chúng không thuộc cùng một
    #      phép chia. Phép (26) chia lại nên nó thấy; mắt thì không.
    punch(EG.check_ratio_closes_x, "tử số lấy của kỳ đối chiếu, mẫu số của kỳ này",
          "var num=dr[nm+'_cur_a'], den=dr[nm+'_cur_b'];",
          "var num=dr[nm+'_pop_a'], den=dr[nm+'_cur_b'];", "KHÔNG tự khép")

    # ───────────────────────────────────── khuôn phép chia — bỏ vế còn lại, bỏ đơn vị
    # H9 · BỎ HẲN VẾ CÒN LẠI khỏi khuôn: dòng in `Me/Re 28,9% = 1.925,6` — đúng bản mà câu hỏi ban
    #      đầu của Leader mô tả ("ghi Me/Re và Re"), và đo lại thì nó VẪN chưa tái lập được.
    punch_cfg(EG.check_ratio_closes_x, "khuôn phép chia bỏ vế mẫu số", "uab",
              lambda o: (o.update({"ratio_div": " = {num}", "ratio_div_unit": " = {num} {unit}"}),
                         True)[1], "KHÔNG đọc được")

    # H10 · BỎ ĐƠN VỊ DÙNG CHUNG: `= 1.925,6 / 6.661,1` không có chữ `tr` thì hai con số đọc thành
    #       hai khoản nghìn đồng. Tỉ số vẫn khép (đơn vị triệt tiêu trong phép chia) nên phép (26)
    #       KHÔNG thấy — chỗ thấy là phép (27), nơi mẫu số in ra được đem so với mẫu số thật.
    punch_cfg(EG.check_ratio_used_x, "phép chia mất đơn vị dùng chung", "uab",
              lambda o: (o.update({"ratio_div_unit": " = {num} / {den}"}), True)[1],
              "phép chia THẬT SỰ dùng")

    # ───────────────────────────────────── hai bộ dựng
    # H11 · BẢN TĨNH IN KHÁC BẢN JS ở dòng tỉ số của node gốc. Bản tắt JS và bản artifact chết JS
    #       chỉ còn bản Python, nên hai bản nói hai con số là hai trang khác nhau cùng một tên file.
    m_roots = re.search(r'<div class="nvlevel" id="uab-roots">(.*?)</div>', html, re.S)
    if not m_roots:
        rec("H", "bản tĩnh có hàng node gốc để đục", False, "không thấy `#uab-roots`")
    else:
        seg = m_roots.group(1)
        # NEO ĐỔI 03/09/2026: phép chia RỜI KHỎI MẶT NODE (Leader MKT — *"không ai đọc phần công
        # thức phía sau"*), nên `#uab-roots` không còn con số nào theo khuôn `tử / mẫu tr` để đục.
        # BẤT BIẾN KHÔNG ĐỔI — hai bộ dựng phải in CÙNG MỘT CHUỖI trên mặt node — nên đòn chuyển
        # sang đục chính TỈ SỐ đang in (`Me/Re 32,1%`), thứ vẫn còn ở đó. Neo cũ vẫn "chạy": nó chỉ
        # không tìm thấy chỗ nào để đục, tức phép kiểm im lặng ngừng canh.
        m_num = re.search(r"(\d[\d.]*,\d)%", seg)
        if not m_num:
            rec("H", "bản tĩnh in tỉ số ở node gốc", False,
                "không thấy tỉ số nào trong `#uab-roots`")
        else:
            bad = seg[:m_num.start(1)] + "99,9" + seg[m_num.end(1):]
            q = td / "ratio_static.html"
            q.write_text(html[:m_roots.start(1)] + bad + html[m_roots.end(1):],
                         encoding="utf-8", newline="\n")
            expect_red("H", "bản tĩnh in tỉ số khác bản JS",
                       EG.check_two_builders_x(q, label), "hai bộ dựng in KHÁC NHAU")

    # H12 · BẢN TĨNH MẤT DÒNG TỈ SỐ Ở NODE GỐC — tắt JS là mặt node chỉ còn tên và số, và không ai
    #       biết vì bản có JS vẫn đầy đủ.
    m_cur = re.search(r'<div class="nvread" id="uab-cur">(.*?)</div>', html, re.S)
    if not m_cur:
        rec("H", "bản tĩnh có khối đọc để đục", False, "không thấy `#uab-cur`")
    else:
        inner = re.sub(r"<i>.*?</i>", "", m_cur.group(1), count=1, flags=re.S)
        q = td / "ratio_static_cur.html"
        q.write_text(html[:m_cur.start(1)] + inner + html[m_cur.end(1):],
                     encoding="utf-8", newline="\n")
        expect_red("H", "bản tĩnh của khối đọc thiếu một câu so bản JS",
                   EG.check_two_builders_x(q, label), "hai bộ dựng in KHÁC NHAU")

    # ───────────────────────────────────── (14d) chỗ ở mới của dòng cộng thô
    # H13 · `read_lines` RỖNG — `Me/Re đủ` rời mặt node rồi lại rời nốt khối đọc thì con số duy
    #       nhất nói ra 732,9 tr chi phí không gắn vào lát có doanh thu biến mất khỏi trang.
    punch_decl(EG.check_ratio_recomputed_x, "bảng khai `read_lines` rỗng", "uab",
               lambda o: (o.update({"read_lines": []}), True)[1], "read_lines")

    # H14 · KHỐI ĐỌC THÔI IN CÂU SỐ DẪN XUẤT — hai tỉ số và hai mẫu số của chúng mất cùng lúc.
    punch(EG.check_ratio_recomputed_x, "khối đọc thôi in câu số dẫn xuất",
          "nz.appendChild(el('i','',extraLine(row,dr,readNames(),Object.keys(filters))));", "",
          "không in `Me/Re đủ`")

    # H15 · KHỐI ĐỌC IN `Me/Re đủ` MÀ BỎ MẪU SỐ RIÊNG CỦA NÓ — hai tỉ số cùng họ tên đứng cạnh
    #       nhau, một cái có mẫu số một cái không, và người đọc mặc định gán mẫu số của cái trên
    #       cho cái dưới. Đó đúng là §36.
    punch(EG.check_ratio_recomputed_x, "khối đọc in dòng cộng thô mà bỏ mẫu số của nó",
          "return fill(CFG.ratio_div_unit||'',{num:moneyTr(num),den:moneyTr(den),unit:'tr'});",
          "return '';", "KHÔNG in mẫu số của chính nó")

    # ───────────────────────────────────── (28) mốc tương phản của phần chữ mới
    # H16 · XOÁ MỐC LÀ TẮT PHÉP ĐO. `check_contrast_x` đọc `querySelector` nên phần chữ mới không
    #       bao giờ lọt vào tầm nó; nếu bảng mốc riêng cũng rỗng thì phần chữ ấy trở lại thành chỗ
    #       không ai đo, và cổng vẫn in dấu tích.
    keep = (EG.CONTRAST_RATIO, EG.CONTRAST_READ)
    EG.CONTRAST_RATIO, EG.CONTRAST_READ = [], []
    try:
        expect_red("H", "bảng mốc tương phản của phần chữ mới bị xoá",
                   EG.check_contrast_new_x(base, label), "rỗng")
    finally:
        EG.CONTRAST_RATIO, EG.CONTRAST_READ = keep

    # H17 · MỐC TRÔI KHỎI TRANG: bộ chọn còn đó nhưng chẳng khớp gì. Phải ĐỎ, không được im lặng
    #       đo được 0 chỗ rồi qua cửa.
    keep2 = EG.CONTRAST_READ
    EG.CONTRAST_READ = [("câu số dẫn xuất ở khối đọc", "#{ns}-cur .khong-co-lop-nay i", "text")]
    try:
        expect_red("H", "mốc tương phản trỏ vào một lớp không tồn tại",
                   EG.check_contrast_new_x(base, label), "không thấy")
    finally:
        EG.CONTRAST_READ = keep2

    # ───────────────────────────────────── tầng số: MỘT ĐỒNG cũng phải dừng
    # H18 · TỬ SỐ LỆCH MẪU SỐ MỘT ĐỒNG. Mặt node in tiền theo TRIỆU với một chữ số lẻ nên bước phân
    #       biệt nhỏ nhất là 0,05 triệu — một đồng KHÔNG BAO GIỜ hiện ra ở đó, và mọi phép cổng đọc
    #       số từ trang đều mù với nó (bài học 27/08/2026: đòn nhân 1,00001 từng qua 21/21 phép).
    #       Chỗ chặn đúng vì vậy là TẦNG SỐ: `explore.derive` chia từ chính hai mức đã phơi ra rồi
    #       đối chiếu lại với `common._ratio`, và lệch một đồng là DỪNG SẠCH.
    row = X.agg(EG.stage_of(label, "uab")["payload"], {}) if EG.stage_of(label, "uab") else None
    if row is None:
        rec("H", "có hàng gộp để đục tầng số", False, "kỳ này không có sân Business")
    else:
        real = X.ratio_parts

        def off_by_one(r, a, b, p, _f=real):
            num, den = _f(r, a, b, p)
            return (None, None) if num is None else (num + 1, den)

        X.ratio_parts = off_by_one
        try:
            expect_stop("H", "tử số lệch mẫu số MỘT ĐỒNG ở tầng số",
                        lambda: X.derive(row, X.DERIVED_BUS, X.BUS_FIELDS, X.BUS_RATIO_PAIRS,
                                         X.OVER_FLAGS_BUS),
                        "rẽ khác nhau")
        finally:
            X.ratio_parts = real


# ═══════════════════════════════════════════ nhóm I · toàn bộ mặt node · nền phủ thấp
def group_i(label: str, td: Path) -> None:
    """I · BẢY ĐÒN CỦA 02/09/2026 — phần chữ mặt node NGOÀI dòng tỉ số, và nền phủ thấp.

    HAI VÙNG MÙ ĐO ĐƯỢC TRƯỚC KHI CÓ NHÓM NÀY, cả hai đều là "phép kiểm khoanh vùng hẹp hơn thứ nó
    bảo vệ":

      · **Phép (29) chỉ so `.xr`.** Ba mảnh chữ khác của mặt node nằm ngoài tầm nó, và cả ba đã lệch
        thật: bản Python in thêm một `.xnote` lặp lại y nguyên dòng tỉ số ngay trên nó (chuỗi
        `Me/Re 28,9% = 1.925,6 / 6.661,1 tr` in ra **10 lần** trên một trang, `.xnote` **10** so với
        `.xd.xr` **12**); bản Python còn tiền tố `PoP`/`YoY` mà bản JS bỏ từ 25/08/2026; và
        `.xchips` của bản Python RỖNG trong khi bản JS in `Me/Re phủ 82%` — tắt JS là mất trắng câu
        nói "mẫu số chỉ ghép được 82% doanh thu".
      · **Không phép nào canh cặp hợp đồng của nền phủ thấp.** Mặt node chặn `%` dưới `cover_min`,
        khối đọc in đủ số kèm chip độ phủ — hai điều ngược nhau về cùng một con số, và cho tới lượt
        này cả hai chỉ sống trong chú thích. Chip rơi khỏi khối đọc thì trang in `Me/Re 7,0%` KHÔNG
        CHẮN, đúng con số mà đòn `cover_min` 60 → 0 đã dựng cổng để diệt.

    Bảy đòn, mỗi đòn dựng lại đúng một cách hai hợp đồng ấy rã ra:
      · bản tĩnh in thừa một mảnh chữ / thừa tiền tố / thiếu chip  → (29) phải đỏ
      · mặt node thôi chặn `%` dưới nền phủ thấp (đục MÃ và đục BẢNG KHAI) → (30) phải đỏ
      · khối đọc mất chip độ phủ / mất phép chia                    → (30) phải đỏ
    """
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("I", "cả nhóm I (mặt node của bản tĩnh và bản JS)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    if not page.exists():
        rec("I", "có trang thật để đục mặt node", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "mat_node_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = EG.check_two_builders_x(base, label) + EG.check_read_cover_x(base, label)
    if not rec("I", "hai phép của mặt node sạch trước khi đục lỗ", not clean,
               "; ".join(clean)[:220]):
        return

    m_roots = re.search(r'<div class="nvlevel" id="uab-roots">(.*?)</div>', html, re.S)
    if not m_roots:
        rec("I", "bản tĩnh có hàng node gốc để đục", False, "không thấy `#uab-roots`")
        return
    seg = m_roots.group(1)

    def punch_roots(name: str, mut, want: str):
        """Đổi PHẦN CHỮ của hàng node gốc TĨNH rồi đòi phép (29) kêu."""
        bad = mut(seg)
        if bad == seg:
            rec("I", name, False, "không tìm thấy chỗ đục — mặt node tĩnh đã đổi hình")
            return
        q = td / f"mat_node_{len(_res)}.html"
        q.write_text(html[:m_roots.start(1)] + bad + html[m_roots.end(1):],
                     encoding="utf-8", newline="\n")
        expect_red("I", name, EG.check_two_builders_x(q, label), want)

    def punch_js(fn, name: str, old: str, new: str, want: str):
        """Đổi một dòng JS của TRANG THẬT rồi đòi ĐÚNG phép `fn` kêu."""
        mut = html.replace(old, new, 1)
        if mut == html:
            rec("I", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q = td / f"phu_thap_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("I", name, fn(q, label), want)

    def punch_cfg(fn, name: str, ns: str, mut, want: str):
        """Đục vào BẢNG KHAI ĐANG NHÚNG TRÊN TRANG — trang chạy bằng luật đã bị đổi."""
        pat = r'<script type="application/json" id="%s-cfg">(.*?)</script>' % ns
        m = re.search(pat, html, re.S)
        if not m:
            rec("I", name, False, f"trang thật không có gói `{ns}-cfg`")
            return
        obj = json.loads(m.group(1))
        if not mut(obj):
            rec("I", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        q = td / f"phu_thap_cfg_{len(_res)}.html"
        q.write_text(html[:m.start(1)] + j + html[m.end(1):], encoding="utf-8", newline="\n")
        expect_red("I", name, fn(q, label), want)

    # ───────────────────────────────────── (29) ba mảnh chữ ngoài dòng tỉ số
    # I1 · MẢNH CHỮ THỪA TRÊN MẶT NODE TĨNH — dựng lại đúng lỗi vừa gỡ: một `.xnote` mang lại y
    #      nguyên dòng tỉ số vừa in ở `.xd.xr` ngay trên nó. Bản có JS không có nó, nên chỉ người
    #      TẮT JS (và bản artifact chết JS) đọc con số đó hai lần — không ai trong nhóm dựng thấy.
    punch_roots("bản tĩnh in thêm một mảnh chữ mà bản JS không có",
                lambda s: s.replace('<span class="xchips">',
                                    '<span class="xnote"><i>Me/Re 28,9%</i></span>'
                                    '<span class="xchips">', 1),
                "phần chữ NGOÀI dòng tỉ số")

    # I2 · TIỀN TỐ `PoP` QUAY LẠI MẶT NODE TĨNH. Không một con số nào đổi; chỉ là hai bộ dựng nói
    #      hai câu, và câu của bản tĩnh còn ĐÚNG hơn về nghĩa — đúng thứ làm lệch này sống sót lâu.
    punch_roots("bản tĩnh in tiền tố kỳ đối chiếu mà bản JS đã bỏ",
                lambda s: re.sub(r'(<i class="xdelta d [a-z]+">)', r'\1PoP ', s, count=1),
                "phần chữ NGOÀI dòng tỉ số")

    # I3 · DẢI CHIP CỦA HAI BỘ DỰNG LỆCH NHAU. ĐỔI CHIỀU ĐỤC 05/09/2026: bản cũ LÀM RỖNG `.xchips`
    #      của bản tĩnh rồi đòi (29) kêu, và nó chỉ đục được khi mặt node CÓ chip để bỏ. Từ lượt
    #      sân Business bỏ chip ngưỡng khỏi mặt node, dải chip của ba node gốc RỖNG SẴN — biểu thức
    #      `.+?` không còn khớp, `punch_roots` ghi "không tìm thấy chỗ đục", và đòn CHẾT LẶNG.
    #      Điều khoản nó canh không đổi một chữ (*hai bộ dựng in cùng một mặt node*), nên đòn chỉ
    #      đảo chiều: THÊM một chip vào bản tĩnh mà bản JS không in. Chuỗi chọn cố ý trông y như
    #      thật — một chip bịa mà đọc lên như chip thật mới là ca (29) sinh ra để bắt.
    punch_roots("bản tĩnh in thêm một chip mà bản JS không in",
                lambda s: s.replace('<span class="xchips">',
                                    '<span class="xchips">'
                                    '<span class="chip t3">Me/Re phủ 81%</span>', 1),
                "phần chữ NGOÀI dòng tỉ số")

    # ───────────────────────────────────── (30) mặt node thôi chặn `%`
    # I4 · ĐỤC MÃ: nhánh chặn `%` dưới `cover_min` bị vô hiệu. Node `MULTI` (phủ 18%) in
    #      `Me/Re 1.279,9%` đo trên chưa tới một phần năm mẫu số — con số vô nghĩa nhưng "trông
    #      bình thường", và trước lượt này không phép nào đọc tới nó.
    #      MỐC ĐỤC PHẢI DUY NHẤT: chuỗi `if(cv!==null && cv<TH.cover_min){` có mặt HAI lần trên
    #      trang (một ở `cardNote` cho chip của khối đọc, một ở `ratioLine` cho mặt node), nên đục
    #      chỗ đầu tiên là đục nhầm hàm — cổng im và phép đục lỗ trông y hệt một cổng đã hỏng. Neo
    #      vào câu gán `cv` của chính `ratioLine`, chuỗi duy nhất trên trang.
    punch_js(EG.check_read_cover_x, "mặt node thôi chặn % dưới nền phủ thấp",
             "var cv=dcov(row,name,'cur');", "var cv=null;",
             "MẶT NODE vẫn in phần trăm")

    # I5 · ĐỤC BẢNG KHAI: cùng hậu quả, khác đường vào. `thresh.cover_min` 60 → 0 là đòn mà §41 đã
    #      ghi tên; nay nó có thêm một cổng nữa đọc tới, và cổng này đọc ở chỗ NGƯỜI ĐỌC nhìn.
    punch_cfg(EG.check_read_cover_x, "bảng khai hạ `cover_min` xuống 0", "uab",
              lambda o: (o.get("thresh", {}).update({"cover_min": 0}), True)[1],
              "MẶT NODE vẫn in phần trăm")

    # ───────────────────────────────────── (30) khối đọc mất phần chắn
    # I6 · KHỐI ĐỌC MẤT CHIP. Mặt node đã từ chối in `%` ở ô này, nên khối đọc là chỗ DUY NHẤT còn
    #      lại người đọc tra được — in đủ số ở đó là đúng, nhưng in đủ mà không nói nền chỉ 18% thì
    #      con số ấy không chắn gì cả.
    punch_js(EG.check_read_cover_x, "khối đọc in đủ số mà bỏ chip độ phủ",
             "note.chips.forEach(function(c){ chwrap.appendChild(chip(c[0],c[1])); });",
             "note.chips.forEach(function(c){ });",
             "KHÔNG mang chip độ phủ")

    # I7 · KHỐI ĐỌC MẤT PHÉP CHIA. Còn `Me/Re 7,0%` mà không còn `= 19,2 / 275,2 tr` thì khối đọc
    #      thôi làm cái việc duy nhất biện minh cho việc nó in `%` ở nền 18%.
    punch_js(EG.check_read_cover_x, "khối đọc bỏ phép chia ở ô nền phủ thấp",
             "return fill(CFG.ratio_div_unit||'',{num:moneyTr(num),den:moneyTr(den),unit:'tr'});",
             "return '';", "không in đủ phép chia")


# ═══════════════════════════════════════════ nhóm J · ba đòn đã ĐI LỌT trọn bộ ba mươi phép
def group_j(label: str, td: Path) -> None:
    """Ba đòn mà vòng nghiệm thu 02/09/2026 đo được là KHÔNG ĐỎ — và ba phép mới sinh ra từ đó.

    Cả ba cùng một họ, và cái họ ấy mới là bài học: **bảng khai TEO ĐI thì hai bộ dựng teo cùng
    nhau**, nên phép so byte (17) — thứ được dựng ngày 27/08/2026 để canh đúng loại lỗi này — vẫn
    thấy hai chuỗi bằng nhau từng byte và vẫn in dấu tích. Một cổng neo vào BẢNG KHAI chỉ chứng
    nhận rằng hai bên đọc cùng một bảng; nó không nói được bảng ấy còn đủ hay không. Thuốc giải là
    neo vào PHÉP ĐO TRÊN DỮ LIỆU:

      · **`BLOCK_FULL` rỗng / mất một bậc / cấm oan** — đòn `H18` của vòng nghiệm thu không đỏ ở CẢ
        HAI tầng (cổng 30/30, đục lỗ 145/145). Lý do: cái chắn chỉ được TRA ở hàm dựng mặt node, mà
        dòng `Me/Re đủ` đã rời mặt node sang khối đọc từ 28/08/2026 — bảng khai còn nguyên nhưng
        không còn đường nào bắn. Phép (31) đo lại phần TỬ SỐ rơi khỏi từng bậc (`plat`
        727.916.299 đ = 27,38% · `mkt` 538.932.954 đ = 20,27%) rồi đòi bảng khai khớp đúng phép đo
        ấy — CẢ HAI CHIỀU: thiếu bậc là ĐỂ LỌT, thừa bậc là CẤM OAN.
      · **bỏ MỘT dòng khỏi `node_lines`** (`CPI Tổng` biến khỏi mọi mặt node sân UA): cổng cũ 30/30
        xanh, đục lỗ 144/145. Phép (32) neo vào `meta.derived` + `meta.ratio_pairs` của gói nhúng.
      · **xoá chip `cover` khỏi bảng khai**: cổng cũ 30/30 xanh, đục lỗ 140/145 — phép (30) mở đầu
        bằng một lối thoát *"sân không khai chip độ phủ thì điều khoản không áp"*. Phép (33) biến
        lối thoát ấy thành thứ phải KIẾM ĐƯỢC bằng phép đo.

    HAI ĐƯỜNG ĐỤC, VÀ ĐÂY LÀ CHỖ VÒNG NGHIỆM THU TRƯỚC ĐÃ TRƯỢT. Ba phép mới đọc bảng khai từ
    **MODULE** (`stages()` → `_decl_obj`) chứ không đọc gói `-cfg` nhúng trên trang, nên đục vào
    gói nhúng chỉ đổi HÀNH VI của trang, không đổi thứ cổng coi là hợp đồng. Vì vậy mỗi điều khoản
    phải bị bắn từ đúng đường của nó: **`punch_mod`** cho điều khoản BẢNG KHAI, **`punch_cfg` /
    `punch_js`** cho điều khoản HÀNH VI. Đục nhầm đường thì phép đục lỗ đỏ vì một lý do khác — và
    một phép đục lỗ đỏ sai lý do đọc lên y hệt một phép đục lỗ đang làm việc.
    """
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("J", "cả nhóm J (bậc cấm · nhà của dòng tỉ số · chip độ phủ)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    if not page.exists():
        rec("J", "có trang thật để đục bảng khai", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "khai_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = (EG.check_block_full_x(base, label) + EG.check_lines_home_x(base, label)
             + EG.check_cover_chip_x(label))
    if not rec("J", "ba phép mới sạch trước khi đục lỗ", not clean, "; ".join(clean)[:220]):
        return
    XB, XU = EG._mod("explore_blocks"), EG._mod("explore")
    if XB is None or XU is None:
        rec("J", "nạp được hai module của bộ dựng để đục bảng khai", False, "module chưa nạp")
        return

    def punch_mod(fn, name: str, attrs: dict, want: str, page_arg: bool = True):
        """Đục vào BẢNG KHAI CẤP MODULE — đúng chỗ ba phép mới đọc hợp đồng.

        `attrs` là `{module: {tên thuộc tính: giá trị mới}}`. Xoá sổ `_STAGES` ở cả hai đầu vì
        `stages()` nhớ theo kỳ; quên xoá thì đòn không tới nơi và phép đục lỗ báo "cổng KHÔNG kêu"
        về một cái cổng chưa bao giờ được đục.
        """
        old = {m: {k: getattr(m, k) for k in kv} for m, kv in attrs.items()}
        try:
            for m, kv in attrs.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()
            expect_red("J", name, fn(base, label) if page_arg else fn(label), want)
        finally:
            for m, kv in old.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()

    def punch_cfg(fn, name: str, ns: str, mut, want: str):
        """Đục vào GÓI KHAI ĐANG NHÚNG TRÊN TRANG — trang CHẠY bằng luật đã bị đổi, cổng thì không."""
        pat = r'<script type="application/json" id="%s-cfg">(.*?)</script>' % ns
        m = re.search(pat, html, re.S)
        if not m:
            rec("J", name, False, f"trang thật không có gói `{ns}-cfg`")
            return
        obj = json.loads(m.group(1))
        if not mut(obj):
            rec("J", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        q = td / f"khai_{len(_res)}.html"
        q.write_text(html[:m.start(1)] + j + html[m.end(1):], encoding="utf-8", newline="\n")
        expect_red("J", name, fn(q, label), want)

    def punch_js(fn, name: str, old: str, new: str, want: str):
        """Đổi một dòng JS của TRANG THẬT rồi đòi ĐÚNG phép `fn` kêu."""
        mut = html.replace(old, new, 1)
        if mut == html:
            rec("J", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q = td / f"khai_js_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("J", name, fn(q, label), want)

    blk = dict(getattr(XB, "BLOCK_FULL", {}) or {})
    key = next(iter(blk), None)
    if key is None:
        rec("J", "bảng `BLOCK_FULL` có mục để đục", False, "bảng rỗng sẵn")
        return
    dims = list(blk[key].get("dims") or [])

    def _blk(**over):
        d = dict(blk[key])
        d.update(over)
        return {key: d}

    # ───────────────────────────────────── (31) bậc cấm của dòng "đủ"
    # J1 · BẢNG KHAI RỖNG — đòn `H18` của vòng nghiệm thu, và trước lượt này nó không đỏ ở đâu cả.
    #      Phép (31) không đọc bảng khai để biết phải cấm gì; nó ĐO tử số rơi khỏi từng bậc rồi
    #      đối chiếu ngược lại bảng khai, nên bảng rỗng là hai lỗi ĐỂ LỌT (`plat` và `mkt`).
    punch_mod(EG.check_block_full_x, "bảng khai `BLOCK_FULL` rỗng", {XB: {"BLOCK_FULL": {}}},
              "ĐỂ LỌT bậc")

    # J2 · MẤT MỘT BẬC — tinh vi hơn J1 vì bảng vẫn còn, vẫn khác rỗng, bậc còn lại vẫn chặn nên
    #      trang "trông vẫn có chắn". Đây đúng là hình dạng của bảng khai TRƯỚC lượt này: chỉ có
    #      `plat`, trong khi `mkt` cũng thiếu 538,9 tr tử số và vẫn đang in `Me/Re đủ`.
    if len(dims) >= 2:
        punch_mod(EG.check_block_full_x, "`BLOCK_FULL` mất một bậc, bậc còn lại vẫn chặn",
                  {XB: {"BLOCK_FULL": _blk(dims=tuple(dims[:1]))}}, "ĐỂ LỌT bậc")
    else:
        rec("J", "`BLOCK_FULL` có từ hai bậc trở lên để đục", False, f"chỉ có {dims}")

    # J3 · CHIỀU NGƯỢC LẠI — CẤM OAN. Khai thêm một bậc mà phép đo nói tử số không thiếu đồng nào.
    #      Không có vế này thì "chặn cho chắc" là cách hợp lệ để giấu mọi con số, và một bảng khai
    #      chặn sạch mọi bậc sẽ đi qua điều khoản ĐỂ LỌT mà không ai kêu.
    punch_mod(EG.check_block_full_x, "`BLOCK_FULL` cấm thêm một bậc không có gì để cấm",
              {XB: {"BLOCK_FULL": _blk(dims=tuple(dims) + ("prod",))}}, "CẤM OAN bậc")

    # J4 · BẬC CẤM MẤT LÝ DO — trang in `Me/Re đủ — ()`: một con số biến mất mà không nói vì sao,
    #      và người đọc không có đường nào biết đó là chủ ý hay là hỏng.
    punch_mod(EG.check_block_full_x, "bậc cấm không còn lý do",
              {XB: {"BLOCK_FULL": _blk(why="")}}, "không có LÝ DO")

    # J5 · CÁI CHẮN QUAY LẠI CHỈ TRA Ở MỘT CHỖ IN — dựng lại ĐÚNG con số sai đã lên màn hình suốt
    #      năm ngày. `extraLine` thôi tra `blockedAt`, nên khối đọc in `Me/Re đủ (cộng thô) 24,8%
    #      = 1.200,9 / 4.841,3 tr` ở bậc nền tảng, trong khi Σ`me_full`(iOS) bằng ĐÚNG Σ`me_ads`
    #      (iOS) từng đồng — con số mang nhãn "đủ" ở đó không chứa một đồng chi phí chung nào.
    punch_js(EG.check_block_full_x, "khối đọc thôi tra bậc cấm (lỗi cũ dựng lại)",
             "var blk=blockedAt(nm,cutd);", "var blk=null;", "vẫn in đủ phép chia")

    # ───────────────────────────────────── (32) nhà của dòng tỉ số
    # J6 · BỎ MỘT DÒNG KHỎI `node_lines` — sân UA mất `CPI Tổng` khỏi MỌI mặt node. Cổng cũ in
    #      `30/30 sạch`: phép (17) so bảng khai Python với bảng khai JS, mà cả hai đọc CÙNG một
    #      bảng đã teo. Neo đúng là `meta.derived` — nó vẫn khai `cpu` vì phép chia đó có thật.
    ua_lines = tuple(getattr(XB, "UA_NODE_LINES", ()) or ())
    if not has_kind(label, "ua"):
        no_bia("J", "`node_lines` mất một dòng (sân UA mất CPI Tổng)",
               "trang không có sân nào của vũ trụ UA")
    elif len(ua_lines) >= 2:
        punch_mod(EG.check_lines_home_x, "`node_lines` mất một dòng (sân UA mất CPI Tổng)",
                  {XB: {"UA_NODE_LINES": ua_lines[:1]}}, "KHÔNG có nhà trên trang")
    else:
        rec("J", "sân UA có từ hai dòng tỉ số để đục", False, f"chỉ có {ua_lines}")

    # J7 · CÙNG ĐÒN Ở SÂN BUSINESS, nhắm dòng CỘNG THÔ: `read_lines` rỗng thì `Me/Re đủ` mất nốt
    #      chỗ ở cuối cùng — con số duy nhất nói ra 732,9 tr chi phí không gắn được vào lát có
    #      doanh thu biến khỏi trang, và bậc cấm cũng không còn gì để cấm.
    punch_mod(EG.check_lines_home_x, "`read_lines` rỗng — dòng cộng thô mất nốt chỗ ở",
              {XB: {"BIZ_READ_LINES": ()}}, "KHÔNG có nhà trên trang")

    # J8 · KHAI CÓ MÀ KHÔNG IN — nửa lỗi còn lại của cùng một đòn: bảng khai đầy đủ, hai bộ dựng
    #      khớp byte, nhưng nhãn không hiện ra ở đâu trên trang. Đục vào NHÃN TRÊN GÓI NHÚNG để
    #      trang in một chuỗi khác chuỗi cổng đang chờ. Phải nhắm dòng CỘNG THÔ: đổi nhãn `Me/Re`
    #      thành `Me/Re …` thì chuỗi cũ vẫn là khúc đầu của chuỗi mới và phép CHỨA vẫn khớp.
    def _rename(o):
        d = o.get("derived_label")
        raws = list((o.get("raw_sum") or {}))
        if not isinstance(d, dict) or not raws or raws[0] not in d:
            return False
        d[raws[0]] = "Chi trên doanh thu (bản khác)"
        return True

    punch_cfg(EG.check_lines_home_x, "nhãn dòng tỉ số khai một đằng, trang in một nẻo", "uab",
              _rename, "KHÔNG hiện ra ở đâu")

    # ───────────────────────────────────── (33) miễn trừ chip độ phủ
    # J9 · XOÁ CHIP `cover` KHỎI BẢNG KHAI. Cổng cũ 30/30 xanh vì (30) tự miễn trừ cho sân không
    #      khai chip. Phép (33) đo lại: sân Business có 33 ô mà `Me/Re` in ra trên một mẫu số ghép
    #      DỞ DANG (thấp nhất `MULTI` 17,81%) — có bia thì chip là bắt buộc.
    chips = dict(getattr(XB, "BIZ_CHIPS", {}) or {})
    if "cover" not in chips:
        rec("J", "bảng chip Business có mục `cover` để đục", False, f"chỉ thấy {sorted(chips)}")
    else:
        punch_mod(EG.check_cover_chip_x, "xoá chip độ phủ khỏi bảng khai",
                  {XB: {"BIZ_CHIPS": {k: v for k, v in chips.items() if k != "cover"}}},
                  "KHÔNG có chip độ phủ", page_arg=False)

    # J10 · CHIỀU NGƯỢC LẠI — chip độ phủ khai cho một dòng KHÔNG ghép theo lát. Chip ấy không bao
    #       giờ bắn, và một chip không bao giờ bắn đọc lên y hệt một chip đang canh.
    if getattr(XU, "BUS_RATIO_PAIRS", ()):
        punch_mod(EG.check_cover_chip_x, "khai chip độ phủ cho dòng không ghép theo lát",
                  {XU: {"BUS_RATIO_PAIRS": ()}}, "không bao giờ bắn", page_arg=False)
    else:
        rec("J", "`BUS_RATIO_PAIRS` khác rỗng để đục", False, "bảng rỗng sẵn")

    # J11 · HẬU TỐ CỘNG THÔ BỊ LÀM RỖNG. Đòn này ĐI LỌT trọn 38 phép + 207 đòn ngày 05/09/2026
    #       (vòng phá lại độc lập của pha 2): trang in `ARPPU (đơn trong app) 534.063 = 7.047,5 tr
    #       / 13.196` ở đúng khuôn của một dòng GHÉP-THEO-LÁT, mà hai phép cộng ấy cho hai con số
    #       khác nhau ở mọi ô có lát khuyết một vế (`plat:Web`: 628 đơn, 0 `orders_app`). Lời khai
    #       `raw_sum` MIỄN chip độ phủ, nên nó phải trả bằng cái tên — nay là vế thứ ba của (33).
    raw_a = dict(getattr(XB, "ARPPU_RAW_SUM", {}) or {})
    if raw_a:
        punch_mod(EG.check_cover_chip_x, "hậu tố *(cộng thô)* bị làm rỗng ở bảng khai sân GIÁ",
                  {XB: {"ARPPU_RAW_SUM": {k: {**v, "suffix": ""} for k, v in raw_a.items()}}},
                  "hậu tố nhãn RỖNG", page_arg=False)

    # (Chiều NGƯỢC LẠI của cùng điều khoản — nhãn in ra không mang hậu tố đã khai — nằm ở nhóm H
    #  dưới tên H3g. Nó KHÔNG đục được bằng `punch_mod`: `biz_cfg` dựng `derived_label` TỪ CHÍNH
    #  `RAW_SUM_LINES`, nên đổi bảng khai là đổi luôn cái nhãn và hai bên vẫn khớp — đúng cái bẫy
    #  "hai bộ dựng đọc cùng một bảng đã lệch" mà điều khoản này sinh ra để chặn. Muốn tách hai
    #  lời khai ra thì phải đục vào `cfg` của sân, tức `punch_decl` bên nhóm H.)



# ═══════════════════════════════════════════ nhóm K · LUẬT MÀU của node (03/09/2026)
def group_k(label: str, td: Path) -> None:
    """K · MƯỜI BỐN ĐÒN vào luật màu — và vùng mù đo được TRƯỚC khi có nhóm này.

    Luật màu đổi ngày 03/09/2026: **màu của một node CHI PHÍ là một kết luận, mà kết luận nằm ở
    TỈ SỐ chứ không ở mức chi**. Đo kỳ 2026-07 trước lượt đổi: node `ME tổng` in `−9,37%` và tô
    XANH trong khi `Me/Re` ở đúng node đó xấu đi `+4,02 điểm`; 5/12 sản phẩm đo được có dấu ΔME
    nói NGƯỢC dấu Δ`Me/Re`; sân UA cùng bệnh — node `Spend` in `−9,2%` cạnh `CPI Ads −5,0%` và
    `CPI Tổng +1,2%`, ba con số cho hai kết luận ngược nhau.

    VÙNG MÙ: **`data-sev` chưa từng bị một phép nào đọc.** Phép (11) và (28) đo TƯƠNG PHẢN của màu
    (nhìn có ra không), không đo màu ấy nói ĐÚNG hay SAI. Phép (29) so từng ký tự của mặt node, mà
    màu KHÔNG nằm trong `textContent` — nó là một thuộc tính. Phép (17) so byte hai gói khai, tức
    nó chứng minh hai bộ dựng đọc CÙNG một bảng `cost_fields`, không chứng minh bảng ấy được thi
    hành. Hệ quả đo được: đưa luật màu quay về mức chi bằng MỘT dòng `return` không đổi một byte
    bảng khai, không đổi một con số nào trên trang, và cả ba mươi ba phép cũ đều im.

    Mười bốn đòn, mỗi đòn dựng lại đúng một cách luật màu rã ra:
      · bỏ hẳn nhánh node chi phí (màu về mức chi)                 → (34) phải đỏ
      · màu đi theo dòng tỉ số CUỐI thay vì dòng đầu               → (34) phải đỏ
      · tỉ số `—` mà vẫn tô xanh                                   → (34) phải đỏ
      · hai bộ dựng tô KHÁC MÀU cùng một node gốc                  → (34) phải đỏ
      · chip “chưa chấm được màu” không bắn / bắn một chữ khác     → (34) phải đỏ
      · gói khai trên trang bỏ trắng `cost_fields`                 → (34) phải đỏ
      · `cost_fields` rỗng · THIẾU một mục · THỪA một mục          → (34) phải đỏ
      · `SEV_NA` rỗng · `BIZ_NODE_LINES` rỗng · `BAD_WHEN_UP` rỗng → (34) phải đỏ
      · mức đổi chấm màu đi qua một biến DÙNG CHUNG                → (34) phải đỏ

    BA ĐÒN TỰ NGHĨ, VÀ HAI TRONG SỐ ĐÓ ĐÃ LỌT Ở BẢN ĐẦU CỦA PHÉP (34).

    `cost_fields` **THIẾU một mục** (không phải rỗng) là đúng lớp lỗi đã xuất hiện NĂM LẦN trong
    repo này — bảng khai teo đi thì hai bộ dựng teo cùng nhau, nên phép so byte vẫn thấy hai chuỗi
    bằng nhau và mọi phần khác của phép (34) cũng đi theo bảng đã teo nên nó cũng im. Bản đầu của
    phép (34) đọc `cost_fields` như một sự thật và đòn ấy KHÔNG ĐỎ; nó đã được vá bằng cách ĐO LẠI
    phép trừ mà `COST_FIELDS` tự khai nó là — `bad_up` trừ tên các số dẫn xuất của
    `DERIVED_UA + DERIVED_BUS` — rồi đòi bảng khai khớp đúng phép đo ấy. Ba bảng ở ba chỗ; muốn qua
    thì phải sửa khớp cả ba, tức phải cố ý chứ không lỡ tay. Đòn **THỪA một mục** là vế đảo: cho
    `re` vào `cost_fields` là chấm màu doanh thu bằng `Me/Re`, và không có vế này thì “cứ cho hết
    vào cho chắc” là một cách hợp lệ để mọi node đọc màu từ một con số không phải của nó.

    Đòn thứ ba — **mức đổi chấm màu đi qua một biến DÙNG CHUNG** — là đòn khó thấy nhất nhóm: mọi
    node vẫn có màu, vẫn có chip đúng chỗ, vẫn in đủ ba con số; chỉ có điều con số chấm màu cho
    node này là con số của node dựng sau nó.
    """
    page = page_of(label)
    if not page.exists():
        rec("K", "có trang thật để đục luật màu", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "mau_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = EG.check_sev_law_x(base, label)
    if not rec("K", "phép màu node sạch trước khi đục lỗ", not clean, "; ".join(clean)[:220]):
        return

    def punch_js(name: str, *pairs, want: str):
        """Đổi MỘT HOẶC NHIỀU dòng JS của TRANG THẬT rồi đòi phép (34) kêu.

        Nhận nhiều cặp vì có đòn phải đổi HAI chỗ mới thành một lỗi thật (chỗ GHI con số và chỗ
        ĐỌC nó); đục nửa vời thì trang ném lỗi JS và phép đục lỗ đỏ vì một lý do khác — mà một
        phép đục lỗ đỏ sai lý do đọc lên y hệt một phép đục lỗ đang làm việc.
        """
        mut = html
        for old, new in pairs:
            if old not in mut:
                rec("K", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
                return
            mut = mut.replace(old, new, 1)
        q = td / f"mau_js_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("K", name, EG.check_sev_law_x(q, label), want)

    def punch_cfg(name: str, ns: str, mut, want: str):
        """Đục GÓI KHAI ĐANG NHÚNG — trang CHẠY bằng luật đã đổi, cổng vẫn giữ hợp đồng cũ."""
        pat = r'<script type="application/json" id="%s-cfg">(.*?)</script>' % ns
        m = re.search(pat, html, re.S)
        if not m:
            rec("K", name, False, f"trang thật không có gói `{ns}-cfg`")
            return
        obj = json.loads(m.group(1))
        if not mut(obj):
            rec("K", name, False, "không tìm thấy khoá để đục — bảng khai đã đổi hình")
            return
        j = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        q = td / f"mau_cfg_{len(_res)}.html"
        q.write_text(html[:m.start(1)] + j + html[m.end(1):], encoding="utf-8", newline="\n")
        expect_red("K", name, EG.check_sev_law_x(q, label), want)

    def punch_mod(name: str, attrs: dict, want: str):
        """Đục BẢNG KHAI CẤP MODULE — đúng chỗ phép (34) đọc hợp đồng. Hoàn nguyên dù có ném lỗi."""
        old = {m: {k: getattr(m, k) for k in kv} for m, kv in attrs.items()}
        try:
            for m, kv in attrs.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()
            expect_red("K", name, EG.check_sev_law_x(base, label), want)
        finally:
            for m, kv in old.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()

    def punch_static(name: str, mut, want: str):
        """Đổi thuộc tính của hàng node gốc TĨNH — bản tắt JS và bản artifact chết JS chỉ có nó."""
        m = re.search(r'<div class="nvlevel" id="uab-roots">(.*?)</div>', html, re.S)
        if not m:
            rec("K", name, False, "không thấy `#uab-roots`")
            return
        bad = mut(m.group(1))
        if bad == m.group(1):
            rec("K", name, False, "không tìm thấy chỗ đục — mặt node tĩnh đã đổi hình")
            return
        q = td / f"mau_static_{len(_res)}.html"
        q.write_text(html[:m.start(1)] + bad + html[m.end(1):], encoding="utf-8", newline="\n")
        expect_red("K", name, EG.check_sev_law_x(q, label), want)

    # ───────────────────────────────── HÀNH VI: màu đọc sai chỗ
    # K1 · BỎ HẲN NHÁNH NODE CHI PHÍ — luật màu quay về đúng trạng thái trước 03/09/2026. Đây là
    #      đòn gốc: một dòng `if`, không byte bảng khai nào đổi, không con số nào trên trang đổi.
    punch_js("luật màu node chi phí quay về đi theo mức chi",
             ("if(isCost(item.field)) return sevRatio(item.dp0);",
              "if(false) return sevRatio(item.dp0);"), want="mức chi")

    # K2 · MÀU ĐI THEO DÒNG TỈ SỐ CUỐI thay vì dòng đầu. Sân UA có hai dòng nên đòn này đổi thật:
    #      `Spend` đang tô theo `CPI Ads −5,0%` sẽ tô theo `CPI Tổng +1,2%` — đổi hẳn hướng màu
    #      trong khi mặt node vẫn in y nguyên hai dòng cũ, tức màu và bằng chứng của màu rời nhau.
    if max_node_lines(label) >= 2:
        punch_js("màu đi theo dòng tỉ số CUỐI thay vì dòng đầu",
                 ("if(name===LINES[0] && b.__dp0===undefined) b.__dp0=dp;",
                  "if(name===LINES[LINES.length-1]) b.__dp0=dp;"), want="mức chi")
    else:
        no_bia("K", "màu đi theo dòng tỉ số CUỐI thay vì dòng đầu",
               "không sân nào trên trang khai từ hai dòng tỉ số, nên dòng CUỐI chính là dòng ĐẦU")

    # K3 · TỈ SỐ `—` MÀ VẪN TÔ XANH. Node `Chưa quy được về Platform` mang 727,9 tr chi phí, đổi
    #      −17,0%, và KHÔNG có doanh thu nào để chia — tô xanh ở đó là chấm điểm bằng một con số
    #      không tồn tại, đúng màu mà trang mang trước lượt này.
    punch_js("tỉ số không đo được mà node vẫn tô xanh",
             ("if(!LINES.length || dp0===null || dp0===undefined) return 'flat';",
              "if(!LINES.length || dp0===null || dp0===undefined) return 'good';"),
             want="con số không tồn tại")

    # K4 · HAI BỘ DỰNG TÔ KHÁC MÀU cùng một node gốc. Màu không nằm trong `textContent` nên phép
    #      (29) — thứ so từng ký tự mặt node — không bao giờ chạm tới nó; chỉ người TẮT JS (và bản
    #      artifact chết JS) đọc một kết luận khác người bật JS, mà không ai trong nhóm dựng thấy.
    #      ĐỔI SANG MỘT MÃ KHÁC MÃ ĐANG CÓ, không gõ cứng một mã: node gốc đầu tiên của sân
    #      Business đang là `bad3`, nên một cú thay bằng đúng `bad3` là không đục gì cả — và phép
    #      đục lỗ sẽ báo “không tìm thấy chỗ đục” đúng như nó vừa báo lần chạy trước.
    if has_kind(label, EG.BUS_KIND):
        punch_static("hai bộ dựng tô khác màu cùng một node gốc",
                     lambda s: re.sub(r'data-sev="[a-z0-9]+"',
                                      lambda mm: ('data-sev="flat"'
                                                  if mm.group(0) != 'data-sev="flat"'
                                                  else 'data-sev="bad3"'), s, count=1),
                     "TÔ KHÁC MÀU")
    else:
        no_bia("K", "hai bộ dựng tô khác màu cùng một node gốc",
               "bia là hàng node gốc BẢN TĨNH của sân vũ trụ Business, mà trang này không có")

    # ───────────────────────────────── HÀNH VI: chip “chưa chấm được màu”
    # K5 · CHIP KHÔNG BAO GIỜ BẮN. Node vẫn tô trung tính đúng luật, nhưng `flat` trên trang này
    #      vốn nghĩa là “không đổi” — một node đang đổi 17% mang màu ấy mà im lặng là dựng lại đúng
    #      lỗi `—` KHÁC `0%` ở một chỗ khác.
    punch_js("chip “chưa chấm được màu” không bao giờ bắn",
             ("if(SEVNA && sevUngraded(item,other)) chs.appendChild(chip(SEVNA,'t2'));",
              "if(false) chs.appendChild(chip(SEVNA,'t2'));"), want="KHÔNG mang chip")

    # K6 · CHIP BẮN MỘT CHỮ KHÁC CHỮ ĐÃ KHAI. Trang in một câu, cổng chờ một câu khác — và vì cả
    #      hai câu đều đọc xuôi tai nên mắt không phân biệt được. Đục vào GÓI NHÚNG: trang chạy
    #      bằng chữ mới, còn hợp đồng cấp module vẫn là chữ cũ.
    _bus = next(iter(EG.stages_of_kind(label, EG.BUS_KIND)), None)
    if _bus is not None:
        punch_cfg("chip nói một chữ khác chữ đã khai", _bus["ns"],
                  lambda o: (o.update({"sev_na": "chưa xếp hạng"}), True)[1], "KHÔNG mang chip")
    else:
        no_bia("K", "chip nói một chữ khác chữ đã khai",
               "đục vào gói khai của sân vũ trụ Business, mà trang này không có sân đó")

    # K7 · GÓI KHAI TRÊN TRANG BỎ TRẮNG `cost_fields` — trang thôi coi khoản chi là khoản chi, cổng
    #      thì vẫn coi. Khác đường vào với K10 (đục MODULE): ở đây hợp đồng còn nguyên, chỉ HÀNH VI
    #      đổi, và đó đúng là dạng hỏng mà một cổng neo vào bảng khai không thấy.
    if _bus is not None:
        punch_cfg("gói khai trên trang bỏ trắng `cost_fields`", _bus["ns"],
                  lambda o: (o.update({"cost_fields": []}), True)[1], "mức chi")
    else:
        no_bia("K", "gói khai trên trang bỏ trắng `cost_fields`",
               "đục vào gói khai của sân vũ trụ Business, mà trang này không có sân đó")

    # ───────────────────────────────── BẢNG KHAI: rỗng, teo, phình
    # K8 · THIẾU MỘT MỤC — ĐÒN TỰ NGHĨ THỨ NHẤT, và nó ĐÃ LỌT ở bản đầu của phép (34). Bỏ một khoản
    #      chi khỏi `COST_FIELDS` thì gói khai của CẢ HAI sân cùng mất mục ấy: phép (17) vẫn so ra
    #      hai chuỗi bằng nhau từng byte, node của trường đó lặng lẽ quay về chấm màu theo mức chi,
    #      và một phép (34) đọc `cost_fields` như sự thật cũng đi theo bảng đã teo nên nó cũng im.
    cf = tuple(getattr(XB, "COST_FIELDS", ()) or ())
    # MỤC ĐEM ĐI PHẢI CÓ TRONG BẢNG KHAI CỦA MỘT SÂN TRÊN TRANG. `COST_FIELDS` là HỢP của mọi vũ
    # trụ số, nên mục cuối của nó có thể thuộc một vũ trụ vắng mặt — lúc đó bảng khai của trang
    # không teo đi một byte và đòn này im lặng, đúng dạng "phép đục lỗ nghỉ việc" mà §41 gọi tên.
    # Ưu tiên mục của một sân khai TỪ HAI khoản chi: bỏ một mục ở đó thì bảng TEO ĐI (cổng nói
    # "THIẾU"), còn bỏ mục duy nhất của một sân thì bảng RỖNG — cùng một điều khoản, hai câu khác
    # nhau, và chờ sai câu là phép đục lỗ đỏ mà vẫn bị tính là hỏng.
    _multi = [st for st in EG.stages(label)
              if len((st.get("cfg") or {}).get("cost_fields") or []) >= 2]
    _pool = _multi or EG.stages(label)
    _on = [f for st in _pool for f in ((st.get("cfg") or {}).get("cost_fields") or [])]
    _victim = next((f for f in reversed(cf) if f in _on), None)
    _want = "THIẾU" if _multi else "RỖNG"
    if len(cf) < 2 or _victim is None:
        rec("K", "`COST_FIELDS` có mục của một sân trên trang để đục", False,
            f"bảng khai {list(cf)}, trang đang khai {sorted(set(_on))}")
    else:
        punch_mod(f"`cost_fields` bỏ một mục của sân trên trang (bảng khai {_want.lower()})",
                  {XB: {"COST_FIELDS": tuple(f for f in cf if f != _victim)}}, _want)

    # K9 · THỪA MỘT MỤC — vế đảo, ĐÒN TỰ NGHĨ THỨ HAI. Cho `re` vào bảng là chấm màu doanh thu bằng
    #      `Me/Re`; không có vế này thì “cứ cho hết vào cho chắc” là cách hợp lệ để mọi node đọc màu
    #      từ một con số không phải của nó.
    punch_mod("`cost_fields` THỪA một trường không phải khoản chi",
              {XB: {"COST_FIELDS": cf + ("re",)}}, "THỪA")

    # K10 · BẢNG KHAI RỖNG PHẢI LÀ ĐỎ — không phải “không có việc”. Xoá bảng đi là tắt luật màu, và
    #       một phép kiểm không kiểm gì mà vẫn xanh còn tệ hơn không có phép nào.
    punch_mod("bảng khai `COST_FIELDS` rỗng", {XB: {"COST_FIELDS": ()}}, "RỖNG")

    # K11 · `SEV_NA` RỖNG — node chi phí không chấm được màu sẽ tô trung tính mà KHÔNG nói ra.
    punch_mod("bảng khai `SEV_NA` rỗng", {XB: {"SEV_NA": ""}}, "`sev_na` RỖNG")

    # K12 · `BAD_WHEN_UP` RỖNG — chính cái bảng mà phép trừ dựng ra `COST_FIELDS` đọc từ đó. Nó
    #       rỗng thì phép trừ không còn nghĩa, và cổng phải nói ra chứ không im lặng đo theo.
    punch_mod("bảng khai `BAD_WHEN_UP` rỗng", {XB: {"BAD_WHEN_UP": ()}}, "`bad_up` RỖNG")

    # K13 · `BIZ_NODE_LINES` RỖNG — sân Business không còn dòng tỉ số nào để chấm màu node chi phí.
    if has_kind(label, EG.BUS_KIND):
        punch_mod("bảng khai `BIZ_NODE_LINES` rỗng", {XB: {"BIZ_NODE_LINES": ()}},
                  "`node_lines` RỖNG")
    else:
        no_bia("K", "bảng khai `BIZ_NODE_LINES` rỗng",
               "bảng khai này chỉ đi vào gói của sân vũ trụ Business, mà trang này không có")

    # ───────────────────────────────── K14 · con số chấm màu đi lạc sang node khác
    # Mọi node vẫn có màu, vẫn có chip đúng chỗ, vẫn in đủ ba con số — chỉ có điều con số chấm màu
    # cho node này là con số của node dựng SAU nó. Một biến cấp module là toàn bộ khoảng cách giữa
    # “màu đứng cạnh bằng chứng của nó” và “màu đứng cạnh bằng chứng của người khác”.
    punch_js("mức đổi chấm màu đi qua biến dùng chung — node đọc số của node khác",
             ("if(name===LINES[0] && b.__dp0===undefined) b.__dp0=dp;",
              "if(name===LINES[0] && b.__dp0===undefined){"
              "b.__dp0=(window.__DP0===undefined?dp:window.__DP0); window.__DP0=dp;}"),
             want="mức chi")


# ═══════════════════════════════════════════ nhóm L · PHÉP ĐỔI TÊN `me_ads` → `me_slice`
def group_l(label: str, td: Path) -> None:
    """L · BỐN ĐÒN “khoá tên cũ còn sót ở MỘT chỗ” — phép đổi tên ngày 03/09/2026.

    Tử số của `Me/Re` đổi tên hai lần: `me` → `me_ads` (27/08/2026) → `me_slice` (03/09/2026). Lần
    này là phép đổi TÊN thuần tuý — không một con số nào đổi theo (đối chiếu từng trường gói nhúng
    với `git show HEAD:…`: 3 khác biệt, cả ba đều là chính cái tên trong bảng khai). Nhưng đúng vì
    KHÔNG con số nào đổi mà một cái tên còn sót lại nguy hiểm: nó không ném lỗi ở đâu cả.

    BỐN CHỖ, BỐN HẬU QUẢ KHÁC NHAU — và mỗi chỗ phải bị bắn từ đúng đường của nó:
      · `BUS_FIELDS` giữ tên cũ  → gói lá thiếu hẳn trường, `Me/Re` thành `None` ở mọi ô. Phép (1)
        so gói nhúng với bản Python sinh phải đỏ.
      · sổ NHÃN giữ tên cũ (“ME quảng cáo”) → khuôn `RATIO_LOW` in NGUYÊN VĂN nhãn tử số lên MẶT
        NODE khi độ phủ dưới ngưỡng, nên trang in `Me/Re: ME quảng cáo 4,5 tr` cho một con số gồm
        cả thuế (126,8 tr / 1.930,6 tr = 6,6% kỳ 2026-07). Phép (17) so byte bảng khai phải đỏ.
      · `BUS_RATIO_PAIRS` giữ tên cũ → cặp tử/mẫu không còn khớp trường nào, `Me/Re` rơi xuống
        nhánh CỘNG THÔ và mất hẳn độ phủ mẫu số. Phép (33) phải đỏ.
      · khoá ĐỘ PHỦ mà bộ dựng tra giữ tên cũ → `dict.get` trả `None`, cái chắn “phủ dưới ngưỡng
        thì không in %” không bao giờ bắn, và bảng lớp 1 in phần trăm ở ĐÚNG những ô mà mặt node từ
        chối in. Đây là chỗ KHÔNG ĐỎ ở vòng nghiệm thu 03/09/2026 — không con số nào sai lộ ra, chỉ
        một cái chắn tắt đi — nên phép (33) đã được vá thêm một vế: dựng lại khoá theo đúng cách bộ
        dựng dựng nó rồi đòi nó CÓ MẶT trong hàng gộp.
    """
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("L", "cả nhóm L (phép đổi tên tử số của Me/Re)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    if not page.exists():
        rec("L", "có trang thật để đục phép đổi tên", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")

    def punch_mod(fn, name: str, attrs: dict, want: str, arg=None):
        """Đục BẢNG KHAI CẤP MODULE rồi đòi ĐÚNG phép `fn` kêu. Hoàn nguyên dù có ném lỗi."""
        old = {m: {k: getattr(m, k) for k in kv} for m, kv in attrs.items()}
        try:
            for m, kv in attrs.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()
            expect_red("L", name, fn() if arg is None else fn(arg), want)
        finally:
            for m, kv in old.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            EG._STAGES.clear()

    # L1 · `BUS_FIELDS` CÒN TÊN CŨ trong khi `DERIVED_BUS` đã đổi — gói lá không còn trường tử số.
    punch_mod(lambda: EG.check_payload(html, label), "`BUS_FIELDS` còn khoá cũ `me_ads`",
              {X: {"BUS_FIELDS": tuple("me_ads" if f == "me_slice" else f
                                       for f in X.BUS_FIELDS)}},
              "lệch bản do Python sinh")

    # L2 · SỔ NHÃN CÒN TÊN CŨ — “nhãn nói một đằng, khoá một nẻo”. Cái tên này ĐI LÊN MẶT NODE, và
    #      người đọc không mở mã ra để kiểm một cái tên: họ đọc `ME quảng cáo` rồi trừ thuế ra khỏi
    #      đầu, trong khi con số ĐÃ gồm thuế.
    old_lbl = dict(ML.BIZ_ONLY)
    lbl = dict(ML.BIZ_ONLY)
    lbl["me_slice"] = ("ME quảng cáo", "nhãn của lần đổi tên trước, cố ý để sót")
    punch_mod(lambda: EG.check_decl_x(page, label, tables_of(label)),
              "sổ nhãn còn tên cũ “ME quảng cáo” cho khoá mới",
              {ML: {"BIZ_ONLY": lbl}}, "LỆCH bản Python sinh")
    assert ML.BIZ_ONLY == old_lbl  # `punch_mod` đã hoàn nguyên; câu này chỉ để nó không im lặng

    # L3 · `BUS_RATIO_PAIRS` CÒN TÊN CŨ — cặp tử/mẫu không khớp trường nào nữa, nên `Me/Re` rơi
    #      xuống nhánh cộng thô và ba chip `nocost`/`norev`/`cover` tắt hết trong im lặng.
    punch_mod(lambda: EG.check_cover_chip_x(label), "`BUS_RATIO_PAIRS` còn khoá cũ `me_ads`",
              {X: {"BUS_RATIO_PAIRS": (("me_ads", "re"),)}}, "không bao giờ bắn")

    # L4 · KHOÁ ĐỘ PHỦ CÒN TÊN CŨ — đòn KHÔNG ĐỎ ở vòng nghiệm thu, và là lý do phép (33) mọc thêm
    #      một vế. Hậu quả: không một con số sai nào lộ ra, chỉ có cái chắn “phủ dưới ngưỡng thì
    #      không in %” tắt đi, và bảng lớp 1 in phần trăm ở đúng những ô mặt node từ chối in.
    punch_mod(lambda: EG.check_cover_chip_x(label), "khoá độ phủ mà bộ dựng tra còn tên cũ",
              {XB: {"_MERE_A": "me_ads"}}, "bộ dựng tra độ phủ bằng khoá")


def group_m(label: str) -> None:
    """M · MƯỜI BỐN ĐÒN cho năm phép cổng mới của 03/09/2026 — lớp lỗi “BẢNG KHAI TEO ĐI”.

    VÌ SAO NHÓM NÀY TỒN TẠI. Vòng nghiệm thu độc lập ngày 03/09/2026 đục mười tám lỗ vào bộ dựng
    và **tám lỗ đi lọt trọn 34 phép cổng cộng 175 đòn cũ**. Tám lỗ ấy không đổi lấy một con số:
    chúng làm một chiều biến mất khỏi trang, một nhãn thôi phân biệt hai phép đo, một lý do khoá
    nói sai chuyện, hay một chip lý do rơi khỏi ô `—`. Cùng một lớp lỗi đã đếm được **sáu lần**
    trong bộ này (§41 · §45 · `check_merge_x` từng `return []` khi `MERGE_GROUPS` rỗng), và lần
    nào cũng cùng một cơ chế: **phép tự kiểm lặp trên chính bảng khai đang teo**, nên bảng rỗng
    làm nó “đạt” bằng cách không kiểm gì.

    Con số đo được của tám lỗ đó, trước khi vá:
      · `BIZ_COUNT_DIMS = ()`             → nút `User mix` biến mất; cổng in `34/34 sạch`.
      · `BIZ_BOOK_DIMS = ()`              → chiều `Pack mix` biến mất; cổng in `34/34 sạch`.
      · `BUS_USER_PARTS` bớt một mục      → sân Business MẤT TRỌN (cổng tự in `1 sân (ua)`).
      · nhãn `users` bỏ `(sổ nội bộ)`     → `User Tổng` đứng cạnh `Total User`, lệch 1,70 lần.
      · nhãn `users_ads` bỏ `(sổ nội bộ)` → `User Organic` ↔ `Organic User`, hai chữ ĐẢO NHAU.
      · sáu lý do khoá gộp làm một        → trang chỉ một câu cho sáu chuyện khác nhau.
      · dây nối chip `pkg_no_sale` rỗng   → ô không bán được đơn nào thôi nói vì sao.
      · dây nối chip `mr_hole` rỗng       → ô không có mẫu số thôi nói vì sao.

    HAI ĐÒN QUAN TRỌNG NHẤT CỦA NHÓM, vì chúng canh chính chỗ phép mới có thể tự tắt:
      · **M3** bớt MỘT mục khỏi `BUS_USER_PARTS` chứ không làm rỗng nó — đúng đòn mà (34) đã phải
        học ở §45 (*bảng khai teo đi thì hai bộ dựng teo cùng nhau*). Phép mới neo vào TẦNG SỐ nên
        nó bắt được; neo vào bảng chiều thì không.
      · **M9** đục vào DÂY NỐI (`"pkg_no_sale": ""` trong bảng khai gửi sang JS) mà để nguyên hằng
        số. Bản đầu của phép chip soi hằng số nên đòn này **KHÔNG ĐỎ**; đó là lý do phép ấy chuyển
        sang soi `dict` mà `_cfg_base` thật sự trả về.
    """
    def punch_decl(name: str, attrs: dict, fn, want: str):
        """Đục BẢNG KHAI CẤP MODULE rồi đòi ĐÚNG phép tự kiểm dừng sạch. Hoàn nguyên dù có ném lỗi."""
        old = {m: {k: getattr(m, k) for k in kv} for m, kv in attrs.items()}
        try:
            for m, kv in attrs.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            expect_stop("M", name, fn, want)
        finally:
            for m, kv in old.items():
                for k, v in kv.items():
                    setattr(m, k, v)

    def punch_dict(name: str, tbl: dict, key: str, val, fn, want: str):
        """Đục MỘT KHOÁ của một bảng khai dạng `dict` — dạng teo đi hay gặp nhất."""
        miss = key not in tbl
        old = tbl.get(key)
        try:
            tbl[key] = val
            expect_stop("M", name, fn, want)
        finally:
            if miss:
                tbl.pop(key, None)
            else:
                tbl[key] = old

    DH, PW = XB._assert_dim_home, XB._assert_pkg_why
    GC, BM = XB._assert_gap_chip, XB._assert_book_mark

    # ── M1–M4 · MỖI HỌ TRƯỜNG CỦA TẦNG SỐ PHẢI CÓ NHÀ TRONG BẢNG CHIỀU
    punch_decl("làm rỗng bảng khai chiều đếm người (`BIZ_COUNT_DIMS`)",
               {XB: {"BIZ_DIMS_ALL": tuple(d for d in XB.BIZ_DIMS_ALL if d[0] != "usermix")}},
               DH, "[bảng chiều]")
    punch_decl("làm rỗng bảng khai chiều sổ (`BIZ_BOOK_DIMS`)",
               {XB: {"BIZ_DIMS_ALL": tuple(d for d in XB.BIZ_DIMS_ALL if d[0] != "pkg")}},
               DH, "[bảng chiều]")
    punch_decl("bớt MỘT mục khỏi `BUS_USER_PARTS` (teo, không rỗng)",
               {X: {"BUS_USER_PARTS": ("users_ads",)}}, DH, "[bảng chiều]")
    # Bản chép phải có mặt trong CẢ HAI bảng, đúng như một chiều thật: thêm vào bảng chiều mà
    # quên `METRIC_DIMS` thì phép dừng vì `KeyError`, tức dừng vì một lý do khác hẳn lý do cần thử.
    punch_decl("HAI chiều cùng mở ra một họ trường",
               {XB: {"BIZ_DIMS_ALL": XB.BIZ_DIMS_ALL
                     + (("usermix2", "User mix (bản chép)", "metric"),),
                     "METRIC_DIMS": dict(XB.METRIC_DIMS,
                                         usermix2=dict(XB.METRIC_DIMS["usermix"]))}},
               DH, "[bảng chiều]")

    # ── M5–M7 · SÁU LÝ DO KHOÁ: khác nhau, và điền hết chỗ trống
    punch_dict("hai mã lý do khoá nói y hệt nhau", XB.PKG_WHY, "sach", XB.PKG_WHY["root"],
               PW, "nói y hệt")
    punch_dict("mẫu lý do dùng SAI tên chỗ điền", XB.PKG_WHY, "sach",
               "chỉ tách được khi đang xem {name}", PW, "còn chỗ điền chưa thay")
    punch_dict("một mã lý do bị làm rỗng", XB.PKG_WHY, "don", "   ", PW, "RỖNG")

    # ── M8–M10 · CHIP THAY CHO MỘT CON SỐ VẮNG
    punch_decl("hằng số chip `mr_hole` rỗng", {XB: {"MR_HOLE": ""}}, GC, "hằng số")
    expect_stop("M", "dây nối chip trong bảng khai gửi sang JS bị rỗng",
                lambda: XB._checked_cfg({"mr_hole": XB.MR_HOLE, "pkg_no_sale": ""}),
                "RỖNG trong bảng khai")
    expect_stop("M", "dây nối chip bị TRÁO sang chuỗi khác",
                lambda: XB._checked_cfg({"mr_hole": "một chuỗi khác",
                                         "pkg_no_sale": XB.PKG_NO_SALE}),
                "hai tầng nói hai câu")

    # ── M11–M12 · NHÃN CỦA SỔ NỘI BỘ ĐỌC RA KHÁC NHÃN CỦA CỬA HÀNG
    punch_dict("nhãn `User Tổng` mất chữ phân biệt với `Total User`", ML.BIZ_ONLY, "users",
               ("User Tổng", ML.BIZ_ONLY["users"][1]), BM, "thiếu chữ phân biệt")
    # ĐÒN NÀY ĐI TỪ PHÍA SÂN UA, và đó là chủ ý. Bỏ chữ phân biệt khỏi nhãn sổ nội bộ thì điều
    # khoản (a) bắn trước, nên điều khoản (b) không bao giờ được thử. Đổi nhãn của SÂN UA để nó
    # đọc trùng một nhãn sổ nội bộ ĐANG CÓ ĐỦ chữ phân biệt mới dựng đúng tình huống (b) canh:
    # hai phép đo khác nhau đọc ra một chữ, cách nhau đúng một cú bấm tab.
    # `organic` sinh từ SỔ KHAI chứ không từ `ML.UA_ONLY`, mà `labels()` áp `UA_ONLY` SAU sổ khai
    # — nên thêm khoá đó vào `UA_ONLY` là cách đè nhãn sân UA đúng đường bộ dựng thật sẽ đi.
    punch_dict("nhãn sân UA đổi thành trùng nhãn sổ nội bộ", ML.UA_ONLY, "organic",
               (ML.en("users_org"), "nhãn đục lỗ"), BM, "TRÙNG chỉ số")

    # ── M13–M14 · SỔ CỦA MỘT SẢN PHẨM KHÔNG ĐỌC SANG NHÁNH CỦA SẢN PHẨM KHÁC
    # Đục vào `pkg_rate` chứ vào bảng khai: phép này đo trên DỮ LIỆU THẬT, nên chỗ nó có thể hỏng
    # là cái cửa khoá, không phải một hằng số. Hai chiều, vì hai chiều hỏng theo hai cách:
    # cửa mở quá rộng thì nhánh không có sổ mượn số của người khác; cửa đóng quá rộng thì nhánh
    # CÓ sổ bị khoá và người đọc kết luận sản phẩm ấy không bán gói nào.
    # DÙNG GÓI THẬT CỦA SÂN BUSINESS, không dùng trang mẫu: `_assert_pkg_scope` trả về ngay khi
    # gói không có khối `pkg`, mà trang mẫu tối thiểu thì không có. Đục vào một phép đã tự tắt vì
    # thiếu dữ liệu là đòn KHÔNG BAO GIỜ ĐỎ — đúng dạng "phép đục lỗ nghỉ việc trong im lặng" mà
    # §41 đã gọi tên.
    # SÂN CỦA VŨ TRỤ BUSINESS, hỏi theo `kind` — không hỏi đích danh một tiền tố id.
    #
    # KHÔNG CÓ BIA THÌ NÓI RA, KHÔNG BÁO HỎNG. Trang một sân UA (`--stages ua`) không có gói sổ gói
    # nào, nên đòi nó là đòi một bia không tồn tại — đúng cách phép (27) và (31) của cổng đã xử lý
    # ca này. Nhưng ranh giới phải rõ: "kỳ này CHƯA DỰNG ĐƯỢC sân Business" vẫn là HỎNG (bia lẽ ra
    # phải có), còn "trang này KHÔNG KHAI sân nào của vũ trụ ấy" mới là không có việc.
    st = next(iter(EG.stages_of_kind(label, EG.BUS_KIND)), None)
    if st is None:
        import explore_stages as XS
        want = [r["key"] for r in XS.REGISTRY
                if r["kind"] == EG.BUS_KIND and (_ONLY is None or r["key"] in _ONLY)]
        if want:
            rec("M", "có gói sân Business để đục phép phạm vi sổ", False,
                f"trang khai sân {want} của vũ trụ Business mà kỳ này chưa dựng được gói — chạy "
                f"`run.py --period <kỳ> --interactive` trước")
        else:
            print("    [M] trang này không khai sân nào của vũ trụ Business — hai đòn cửa khoá sổ "
                  "gói không có bia ở đây; chúng vẫn còn răng trên trang có sân ấy")
        return
    pay, bv = st["payload"], XB.BOOK_DIMS["pkg"]
    punch_decl("cửa khoá MỞ hết — nhánh không có sổ vẫn bổ ra gói",
               {X: {"pkg_rate": lambda *a, **k: {"gap": None}}},
               lambda: XB._assert_pkg_scope(pay, "pkg", bv), "đang bổ ra gói của sản phẩm khác")
    punch_decl("cửa khoá ĐÓNG hết bằng `sach` — nhánh CÓ sổ cũng bị khoá",
               {X: {"pkg_rate": lambda *a, **k: {"gap": ("sach", [], [])}}},
               lambda: XB._assert_pkg_scope(pay, "pkg", bv), "CÓ sổ mà vẫn khoá")


def group_n(label: str, td: Path) -> None:
    """N · SÁU ĐÒN cho ba phép sửa của 03/09/2026 — cây bổ sâu, phạm vi doanh thu, sân nở ra.

    Ba phép sửa ấy đều có một tính chất chung khiến chúng nguy hiểm: **rã ra mà không con số nào
    sai**. Cây bổ mất một bậc thì mọi node còn lại vẫn đúng; phạm vi áp nửa vời thì node đổi số mà
    mẫu số của tỉ số thì không; trần bề ngang trôi về 1440 thì sân vẫn vẽ đủ node. Không đòn nào
    dưới đây làm một phép cộng lệch — và đó chính là lý do chúng phải có.

    SÁU ĐÒN, MỖI ĐÒN MỘT CÁCH RÃ:
      · gắn lại phép chia lên MẶT NODE          → (26) vế âm phải đỏ (Leader vừa gỡ nó)
      · chiều nhân tử thôi đẩy bậc              → (20) phải đỏ — đây đúng lỗi Leader báo
      · phạm vi áp ở vòng trường, BỎ vòng cặp   → (36) phải đỏ — lỗ hổng cả 34 phép cũ để lọt
      · trần `--stage-max` trôi về 1440px       → (35) phải đỏ
      · bậc cơ cấu giữ lại mảnh ngoài phạm vi   → (36) phải đỏ (Σ con > cha)
      · hạ cỡ chữ tag về 11,5px                 → KHÔNG phép nào được đỏ (phép kiểm NGƯỢC: cỡ chữ
        không phải điều khoản của cổng, và nói ra để lần sau không ai đi tìm một phép không có)
    """
    # CẢ NHÓM NÀY BẮN VÀO VŨ TRỤ BUSINESS — trang không có sân nào của vũ trụ đó thì
    # không có bia, và đòi nó phải đỏ là đòi nó bịa (luật §53 của cổng: phép kiểm không
    # có bia trên trang này thì NÓI RA, không đỏ).
    if not has_kind(label, EG.BUS_KIND):
        no_bia("N", "cả nhóm N (cây bổ sâu · phạm vi doanh thu · sân nở ra)",
               "mọi đòn của nhóm bắn vào sân của vũ trụ Business, mà trang đang đục lỗ không khai sân nào như vậy")
        return
    page = page_of(label)
    if not page.exists():
        rec("N", "có trang thật để đục ba phép sửa 03/09", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "n_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = (EG.check_ratio_closes_x(base, label) + EG.check_wide_x(base, label)
             + EG.check_scope_ui_x(base, label))
    if not rec("N", "ba phép của lượt 03/09 sạch trước khi đục lỗ", not clean,
               "; ".join(clean)[:220]):
        return

    def punch(fn, name, old, new, want, n=1):
        q = td / f"n_{len(_res)}.html"
        mut = html.replace(old, new, n)
        if mut == html:
            rec("N", name, False, f"không tìm thấy chỗ đục: {old[:70]!r}")
            return
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("N", name, fn(q), want)

    # N1 · GẮN LẠI PHÉP CHIA LÊN MẶT NODE. Leader MKT gỡ nó ngày 03/09/2026; không có vế ÂM của
    #      (26) thì gắn lại là một đòn đi lọt — phép chia gắn lại vẫn TỰ KHÉP nên vế dương im.
    punch(lambda q: EG.check_ratio_closes_x(q, label),
          "gắn lại phép chia lên mặt node",
          "txt=lab+' '+pct(cur);", "txt=lab+' '+pct(cur)+divTxt(row,dr,name);",
          "MẶT NODE lại in phép chia")

    # N2 · CHIỀU NHÂN TỬ THÔI ĐẨY BẬC — dựng lại đúng hành vi trước 03/09/2026, tức đúng lỗi Leader
    #      báo ("decomposition luôn dừng ở 6 level"). Cây vẫn vẽ, mọi node vẫn đúng số.
    punch(lambda q: EG.check_factor_sum_x(q, label),
          "chiều nhân tử thôi đẩy một bậc (bản trước 03/09)",
          "var np=st.path.slice(); np.push({d:pend,v:k2.code});",
          "var np=st.path.slice(); if(isCut(pend)) np.push({d:pend,v:k2.code});",
          "phải TĂNG ĐÚNG MỘT")

    # N3 · PHẠM VI ÁP Ở VÒNG TRƯỜNG, BỎ VÒNG CẶP TỈ SỐ — đòn quan trọng nhất nhóm. Node `Re` đổi
    #      số, `Me/Re` thì không: cả 34 phép trước lượt này đều im, vì (26) vẫn khép trên chính hai
    #      con số đang in và (27) vẫn thấy mẫu số khác mức gộp.
    punch(lambda q: EG.check_scope_ui_x(q, label),
          "phạm vi áp ở vòng trường mà BỎ vòng cặp tỉ số",
          "var VA=SVF(v,a,GMAP), VB=SVF(v,b,GMAP);",
          "var VA=VF(v,a), VB=VF(v,b);",
          "DÒNG TỈ SỐ giữ nguyên")

    # N4 · TRẦN BỀ NGANG TRÔI VỀ 1440 — sân vẫn vẽ đủ node, không con số nào đổi, chỉ là màn 21:9
    #      lại bỏ trắng hai bên đúng như trước.
    punch(lambda q: EG.check_wide_x(q, label),
          "trần `--stage-max` trôi về 1440px",
          "--stage-max:2640px", "--stage-max:1440px",
          "HAI KHUNG NHÌN CHO CÙNG MỘT BỀ NGANG")

    # N5 · BẬC CƠ CẤU GIỮ LẠI MẢNH NGOÀI PHẠM VI — Σ node con LỚN HƠN node cha, và cả ba node đều
    #      mang số có thật nên mắt không bắt được.
    punch(lambda q: EG.check_scope_ui_x(q, label),
          "bậc cơ cấu giữ lại mảnh ngoài phạm vi",
          "scopeParts(st,md).forEach(function(f){", "(md.parts||[]).forEach(function(f){",
          "Σ node con phải bằng node cha")

    # N6 · PHÉP KIỂM NGƯỢC — hạ cỡ chữ tag về mức cũ. KHÔNG phép nào được đỏ: cỡ chữ là quyết định
    #      của Leader, không phải một điều khoản đo được, và một phép "canh cỡ chữ" sẽ đỏ ở mọi lần
    #      chỉnh gu. Nói ra ở đây để lần sau không ai đi tìm một phép không tồn tại.
    q6 = td / "n_size.html"
    q6.write_text(html.replace("font-size:13px;color:var(--ink-2)",
                               "font-size:11.5px;color:var(--ink-2)", 1),
                  encoding="utf-8", newline="\n")
    back = EG.check_ratio_closes_x(q6, label) + EG.check_wide_x(q6, label)
    rec("N", "hạ cỡ chữ tag về 11,5px → KHÔNG phép nào đỏ (phép kiểm ngược)", not back,
        "; ".join(back)[:200])


def group_p(label: str, td: Path, dom: bool = True) -> None:
    """NHÓM P · CHIỀU `Prod Usage` — sáu đòn vào phép (39) và hai phép tự kiểm cấp module.

    VÌ SAO CÓ NHÓM NÀY (13/09/2026). Thêm trọn một LOẠI CHIỀU THỨ NĂM vào cả ba sân, dựng lại
    trang, chạy cổng: **38/38 sạch**. Không một phép nào trong ba mươi tám phép cũ hỏi câu *"bốn
    con số ấy có phải là dòng của nguồn không"* — vì chúng đều neo vào một phép cộng (`Σ node con
    = node cha`, `Σ đóng góp = Δ`), mà bốn tỉ số này không cộng lại thành gì. Một chiều không phép
    nào soi tới là nửa trang không ai đo (§54), nên nó phải có đòn.

    Sáu đòn, ba cửa vào KHÁC NHAU:
      · P1 làm rỗng `metrics` của bảng khai        → `_assert_usage_decl` phải DỪNG SẠCH
      · P2 bỏ một đơn vị khỏi `USAGE_UNITS`        → `_assert_usage_decl` phải DỪNG SẠCH
      · P3 gộp hai lý do khoá làm một              → `_assert_usage_decl` phải DỪNG SẠCH
      · P4 đảo `meta.usage.order` của gói Python   → (39) điều khoản (a) phải ĐỎ
      · P5 đổi MỘT con số trong `usage.cells`      → (39) điều khoản (b) phải ĐỎ
      · P6 gỡ chiều khỏi bảng khai của một sân     → (39) phải ĐỎ (số có trong gói, không nút nào mở)

    BA ĐÒN ĐẦU KHÔNG CẦN TRÌNH DUYỆT nên chúng chạy cả ở `--fast`: chúng canh lớp lỗi "bảng khai
    teo đi" — dạng hỏng IM LẶNG nhất của bộ này, vì hai bộ dựng teo cùng nhau và phép so byte (17)
    vẫn thấy chúng bằng nhau. Ba đòn sau đục vào GÓI và cần cổng (39) chạy thật.
    """
    import copy  # noqa: PLC0415
    import explore_blocks as XB2

    def punch_decl(name: str, attrs: dict, want: str):
        """Đục bảng khai cấp module rồi đòi `_assert_usage_decl` dừng sạch. Hoàn nguyên dù ném lỗi."""
        old = {m: {k: getattr(m, k) for k in kv} for m, kv in attrs.items()}
        try:
            for m, kv in attrs.items():
                for k, v in kv.items():
                    setattr(m, k, v)
            expect_stop("P", name, XB2._assert_usage_decl, want)
        finally:
            for m, kv in old.items():
                for k, v in kv.items():
                    setattr(m, k, v)

    punch_decl("bảng khai `metrics` rỗng",
               {XB2: {"USAGE_DIMS": {"produse": dict(XB2.USAGE_DIMS["produse"], metrics=())}}},
               "Prod Usage")
    punch_decl("bỏ một đơn vị khỏi `USAGE_UNITS`",
               {XB2: {"USAGE_UNITS": {k: v for k, v in XB2.USAGE_UNITS.items() if k != "sessau"}}},
               "Prod Usage")
    punch_decl("gộp hai lý do khoá làm một",
               {XB2: {"USAGE_WHY": dict(XB2.USAGE_WHY,
                                        usage_plat=XB2.USAGE_WHY["usage_mkt"])}},
               "Prod Usage")

    if not dom:
        return
    page = page_of(label)
    if not page.exists():
        rec("P", "có trang thật để đục chiều Prod Usage", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    base = td / "usage_goc.html"
    base.write_text(page.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    clean = EG.check_usage_dim_x(base, label)
    if not rec("P", "phép chiều Prod Usage sạch trước khi đục lỗ", not clean, "; ".join(clean)[:220]):
        return

    sts = [st for st in EG.stages(label)
           if ((st["payload"].get("meta") or {}).get("usage"))]
    if not sts:
        rec("P", "có sân mang khối `meta.usage` để đục", False, "không sân nào có khối ấy")
        return
    st = sts[0]

    def punch_pay(name: str, mut, want: str):
        """Đục GÓI của một sân rồi đòi (39) kêu — hoàn nguyên dù có ném lỗi."""
        old = st["payload"]
        st["payload"] = mut(copy.deepcopy(old))
        try:
            expect_red("P", name, EG.check_usage_dim_x(base, label), want)
        finally:
            st["payload"] = old

    def _swap_order(pay):
        u = pay["meta"]["usage"]
        u["order"] = list(reversed(u["order"]))
        return pay

    def _bend(pay):
        u = pay["meta"]["usage"]
        key = next(k for k in u["cells"] if k.endswith("|App|Total"))
        row = u["cells"][key]
        nm = next(n for n in ("r1", "r7", "sessau") if row.get(n))
        row[nm] = [None if v is None else v * 1.03 for v in row[nm]]
        return pay

    punch_pay("đảo thứ tự bốn chỉ số trong gói", _swap_order, "USAGE_ORDER")
    punch_pay("bẻ 3% một con số trong `usage.cells`", _bend, "usage_pick")

    def punch_cfg(name: str, want: str):
        """Gỡ chiều khỏi bảng khai của một sân — số vẫn trong gói mà không nút nào mở được."""
        old = st.get("cfg")
        st["cfg"] = dict(old or {}, usage_dims={})
        try:
            expect_red("P", name, EG.check_usage_dim_x(base, label), want)
        finally:
            st["cfg"] = old

    punch_cfg("gỡ chiều khỏi bảng khai của một sân", "usage_dims")


def group_o(label: str, td: Path) -> None:
    """NHÓM O · BỘ SÂN LÀ DỮ LIỆU — bảy đòn vào phép (37).

    VÌ SAO CÓ NHÓM NÀY (04/09/2026). Sổ đăng ký sân hứa *"thêm một sân = thêm MỘT DÒNG"*, và tới
    lượt này lời hứa ấy KHÔNG có một đòn nào canh. Đo lại thì nó sai ở chín chỗ — và cả chín hỏng
    theo cùng một kiểu: sân mới lên trang, cổng vẫn in đủ số phép, mà nửa trang không ai đo. Đó là
    dạng hỏng đắt nhất của bộ này (một dấu tích mua lòng tin cho đúng thứ nó không nhìn), nên nó
    phải có đòn.

    Bảy đòn, mỗi đòn một cửa vào KHÁC NHAU:
      · O1 đổi `ns` của một sân trong SỔ            → cổng và trang thôi nói cùng một tên
      · O2 bỏ một sân khỏi SỔ                       → trang mang một gói lá không ai đọc
      · O3 đổi `pack` của một sân trong SỔ          → pane khai một gói khác gói nó đọc
      · O4 thêm một sân thuộc VŨ TRỤ SỐ chưa khai   → không oracle, không khuôn dựng
      · O5 nhân bản gói lá trên TRANG               → hai bản của cùng một bộ số trong một file
      · O6 gỡ `data-pack` khỏi pane trên TRANG      → bộ định tuyến mất đường tra gói
      · O7 cho một file CÓ gõ cứng tên sân vào tầm soi → điều khoản (b) phải đọc ra và gọi tên file

    Bốn đòn đầu đục vào SỔ (hợp đồng cấp module), hai đòn giữa đục vào TRANG (hành vi), đòn cuối
    đục vào TẦM SOI. Ba cửa cho ba dạng hỏng; đục một cửa rồi kết luận phép (37) còn răng là lặp
    lại đúng cái sai mà chính nó sinh ra để chặn.
    """
    import explore_stages as XS
    page = page_of(label)
    if not page.exists():
        rec("O", "có trang thật để đục bộ sân", False,
            f"chưa có {page.name} — chạy `run.py --period <kỳ> --interactive` trước")
        return
    html = page.read_text(encoding="utf-8")
    base = td / "san_goc.html"
    base.write_text(html, encoding="utf-8", newline="\n")
    clean = EG.check_stage_wiring_x(base, label)
    if not rec("O", "phép bộ sân sạch trước khi đục lỗ", not clean, "; ".join(clean)[:220]):
        return

    def punch_reg(name: str, reg: tuple, want: str):
        """Đục SỔ ĐĂNG KÝ SÂN rồi đòi phép (37) kêu. Hoàn nguyên dù có ném lỗi."""
        old = XS.REGISTRY
        try:
            XS.REGISTRY = reg
            EG._STAGES.clear()
            expect_red("O", name, EG.check_stage_wiring_x(base, label), want)
        finally:
            XS.REGISTRY = old
            EG._STAGES.clear()

    def punch_html(name: str, mut: str, want: str):
        """Đục TRANG THẬT rồi đòi phép (37) kêu."""
        q = td / f"san_html_{len(_res)}.html"
        q.write_text(mut, encoding="utf-8", newline="\n")
        expect_red("O", name, EG.check_stage_wiring_x(q, label), want)

    reg = tuple(dict(r) for r in XS.REGISTRY)
    # ĐỤC VÀO MỘT SÂN CÓ MẶT TRÊN TRANG NÀY, không phải sân thứ hai của sổ. Trang một sân
    # (`--stages ua`) không có sân thứ hai, nên đục nó là đục vào chỗ trang không nói gì — ba đòn
    # sẽ im lặng, và ba dòng "cổng KHÔNG kêu" ấy đọc lên như cổng hỏng trong khi cổng đang đúng.
    on_page = [st["key"] for st in EG.stages(label)]
    ix = max((i for i, r in enumerate(reg) if r["key"] in on_page), default=None)
    if ix is None:
        rec("O", "có sân trên trang để đục sổ đăng ký", False,
            f"trang không mang sân nào của sổ {[r['key'] for r in reg]}")
        return

    # O1 · ĐỔI `ns` CỦA MỘT SÂN TRONG SỔ. Đây là đòn mà cả pha này sinh ra để chặn: trước lượt sửa,
    #      cổng giữ một bảng sân gõ tay song song sổ, nên đổi `ns` trong sổ KHÔNG làm cổng động
    #      đậy — nó vẫn đi soi cái tên cũ, vẫn tìm thấy nó trên trang cũ, vẫn xanh. Sổ và cổng nói
    #      hai cái tên khác nhau mà không dòng nào kêu.
    r1 = tuple(dict(r) for r in reg)
    r1[ix]["ns"] = r1[ix]["ns"] + "z"
    punch_reg("đổi `ns` của một sân trong sổ đăng ký", r1, "data-stage")

    # O2 · BỎ MỘT SÂN KHỎI SỔ. Trọn một pane cùng bảng khai của nó ở lại trên trang mà không phép
    #      nào soi tới, và dòng tổng kết vẫn in đủ số phép.
    #
    #      ĐÒN NÀY ĐI LỌT TỚI 04/09/2026, và lý do đáng ghi lại: bản đầu của nó trông cậy vào vế
    #      "gói lá thừa" — bỏ một sân thì gói của sân ấy thành gói không ai đọc. Vế đó chỉ bắn được
    #      khi mỗi sân một `pack`. Sân GIÁ ra đời dùng CHUNG `pack` với sân Business (đúng thiết
    #      kế: một gói lá cho cả vũ trụ số), nên bỏ nó khỏi sổ KHÔNG để lại gói thừa nào —
    #      `want_packs` teo cùng `sts`, phép đếm gói vẫn khớp, và cổng in `2 sân trên 2 gói lá` kèm
    #      một dấu tích. Cả ba vế (a)(b)(c) của phép (37) đều đi theo chiều sổ → trang nên chúng
    #      cùng teo với sổ.
    #      Nay vế (d) đếm sân bằng đường NGƯỢC LẠI (những `<section class="xpane">` mang
    #      `data-stage` trên chính trang), nên bỏ một mục là hai con số lệch ⇒ ĐỎ, dù hai sân có
    #      dùng chung gói hay không.
    punch_reg("bỏ một sân khỏi sổ đăng ký",
              tuple(r for i, r in enumerate(reg) if i != ix), "KHÔNG có trong sổ")

    # O3 · ĐỔI `pack` CỦA MỘT SÂN. `pack` là khoá từng CHẾT (không ai đọc) tới 04/09/2026; một khoá
    #      chết đổi giá trị mà không gì xảy ra là bằng chứng nó vẫn chết.
    r3 = tuple(dict(r) for r in reg)
    r3[ix]["pack"] = r3[ix]["pack"] + "z"
    punch_reg("đổi `pack` của một sân trong sổ đăng ký", r3, "data-pack")

    # O4 · THÊM MỘT SÂN THUỘC VŨ TRỤ SỐ CHƯA KHAI. Trước lượt sửa, `kind` lạ rơi vào nhánh `else`
    #      của `stage_spec` và `_one_stage`, tức sân ấy lên trang mang tiền tố id của mình nhưng
    #      kể chuyện bằng bộ chiều, bộ điểm đầu và mẫu câu của sân khác — mọi con số đều thật, chỉ
    #      là chúng thuộc về một sân khác.
    r4 = reg + ({"key": "xx", "ns": "uaz", "tab": "xx", "label": "XX",
                 "pack": "uaz", "kind": "khong-co-vu-tru-nay"},)
    punch_reg("thêm một sân thuộc vũ trụ số chưa khai", r4, "vũ trụ số")

    # O5 · NHÂN BẢN GÓI LÁ TRÊN TRANG — dựng lại đúng hành vi trước 04/09/2026 (phát gói theo `ns`
    #      chứ không theo `pack`). Hai bản của cùng 137 KB số nằm trong một file, và KHÔNG phép nào
    #      so hai gói trong cùng một trang với nhau: chúng sẽ trôi khỏi nhau ở lần dựng lát kế tiếp.
    m = re.search(r'<script type="application/json" id="([A-Za-z0-9_]+)-data">(.*?)</script>',
                  html, re.S)
    if m is None:
        rec("O", "nhân bản gói lá trên trang", False, "trang thật không có gói lá nào để nhân bản")
    else:
        dup = (html[:m.end()] + '\n<script type="application/json" id="'
               + m.group(1) + 'dup-data">' + m.group(2) + "</script>" + html[m.end():])
        punch_html("nhân bản gói lá trên trang (phát theo `ns` thay vì theo `pack`)",
                   dup, "gói lá")

    # O6 · GỠ `data-pack` KHỎI MỘT PANE. Bộ định tuyến đọc gói lá từ thuộc tính đó; thiếu nó thì
    #      sân rơi về đọc theo `ns` — đúng lúc trang chỉ còn một gói cho cả vũ trụ, nên sân thứ hai
    #      TỰ TẮT ngay lúc nạp trang, im lặng, không một lỗi JS nào.
    m2 = re.search(r'(<section class="xpane" id="pane-[a-z]+"[^>]*?) data-pack="[^"]*"', html)
    if m2 is None:
        rec("O", "gỡ `data-pack` khỏi một pane", False, "trang thật không có pane mang `data-pack`")
    else:
        punch_html("gỡ `data-pack` khỏi một pane",
                   html[:m2.start()] + m2.group(1) + html[m2.end():], "thiếu `data-pack`")

    # O7 · CHO MỘT FILE CÓ GÕ CỨNG TÊN SÂN VÀO TẦM SOI. Điều khoản (b) chỉ có nghĩa nếu nó THẬT SỰ
    #      đọc ra được một tên sân gõ trong mã — một phép quét không bao giờ khớp nhìn giống hệt
    #      một phép quét luôn xanh. `explore_selftest.py` cố ý gõ cứng tên sân (trang mẫu tối thiểu
    #      phải dựng ra đúng những id mà cổng đọc), nên nó là bia sẵn có, không phải bia dựng thêm.
    old_files = EG.WIRING_FILES
    try:
        EG.WIRING_FILES = old_files + ("explore_selftest.py",)
        expect_red("O", "một file trong tầm soi có gõ cứng tên sân trong mã",
                   EG.check_stage_wiring_x(base, label), "gõ cứng tên sân")
    finally:
        EG.WIRING_FILES = old_files


_TLS = _threading.local()


class _Fan:
    """Cửa ra theo luồng — có đệm thì viết vào đệm, không thì ra màn hình như thường.

    Nhóm nào cũng tự `print()` từng dòng đòn của mình. Chạy song song mà để chúng viết thẳng ra
    màn hình thì hai dòng của hai nhóm DÍNH VÀO NHAU thành một dòng vô nghĩa — không mất chữ nào,
    nhưng một dòng chẩn đoán bị chắp là một dòng đọc ra nghĩa khác. Nên mỗi luồng viết vào đệm
    riêng, rồi phát lại ĐÚNG THỨ TỰ CŨ: thứ tự các nhóm là một hợp đồng, hai lượt chạy phải so
    được với nhau.
    """

    def __init__(self, real):
        self._real = real

    def write(self, t):
        return (getattr(_TLS, "buf", None) or self._real).write(t)

    def flush(self):
        if getattr(_TLS, "buf", None) is None:
            self._real.flush()

    def __getattr__(self, k):
        return getattr(self._real, k)


def _par(groups: list, label: str, td: Path, jobs: int | None) -> None:
    """Chạy vài nhóm đục lỗ song song, in lại đúng thứ tự đã khai."""
    if jobs is None:
        jobs = max(1, min(6, (os.cpu_count() or 2)))
    if jobs <= 1 or len(groups) <= 1:
        for g in groups:
            g(label, td)
        return

    def one(g):
        _TLS.buf = io.StringIO()
        try:
            g(label, td)
        finally:
            said, _TLS.buf = _TLS.buf.getvalue(), None
        return said

    real = sys.stdout
    sys.stdout = _Fan(real)
    try:
        with _cf.ThreadPoolExecutor(max_workers=min(jobs, len(groups))) as ex:
            said = list(ex.map(one, groups))
    finally:
        sys.stdout = real
    for t in said:
        real.write(t)


def main(argv=None) -> int:
    global _ONLY
    from period import Period
    import explore_stages as XS
    ap = argparse.ArgumentParser(description="Tự kiểm cổng trang bổ tương tác")
    ap.add_argument("--period", required=True, help="2026-07 hoặc 2026-07-01:2026-07-31")
    ap.add_argument("--fast", action="store_true", help="bỏ nhóm cần mở trình duyệt")
    ap.add_argument("--stages",
                    help=f"bộ sân của trang đem ra đục lỗ ({','.join(XS.KEYS)}; mặc định: đủ bộ)")
    ap.add_argument("--jobs", type=int, default=None,
                    help="số nhóm chạy song song (mặc định: theo số lõi, trần 6; 1 = nối đuôi)")
    a = ap.parse_args(argv)
    label = Period.from_iso_week(RUN.resolve_spec(a.period)).label
    only = XS.parse(a.stages) if a.stages else None
    if only is not None and tuple(only) == tuple(XS.KEYS):
        only = None
    _ONLY = only
    # BỘ SÂN PHẢI TRUYỀN SANG CỔNG, không chỉ sang phép giải đường dẫn. `EG.stages()` đọc `EG._ONLY`
    # để biết trang khai dựng những sân nào; thiếu nó thì mọi đòn chạy trên trang một sân sẽ ĐỎ
    # SẴN vì cổng đòi đủ sân — và một phép đục lỗ chạy trên nền đã đỏ thì không chứng minh được gì.
    EG._ONLY = only
    EG._STAGES.clear()
    print(f"Tự kiểm cổng trang bổ tương tác · kỳ {label}"
          + (f" · sân {','.join(only)}" if only else ""))
    with tempfile.TemporaryDirectory() as t:
        td = Path(t)
        fx = build_fixture(label)
        print(f"  trang mẫu {len(fx['html']):,} ký tự · gói nhúng "
              f"{C.vn(X.payload_bytes(fx['payload']))} byte · {len(fx['payload']['slices'])} lát lá")
        # BỐN NHÓM ĐẦU BẮN VÀO TRANG MẪU, KHÔNG VÀO TRANG THẬT — và trang mẫu luôn dựng ĐỦ BỘ SÂN
        # (`build_fixture` in ra cả hai pane). Nên chúng phải đo với hợp đồng ĐỦ SỔ, kể cả khi lượt
        # chạy này đang đục lỗ một trang một sân. Đo thật: để chúng theo `--stages biz` thì bốn đòn
        # của nhóm A (đổi một số trong gói · mất thẻ gói · hai đòn `stale_note`) KHÔNG ĐỎ nữa —
        # cổng thôi soi gói của sân vắng mặt trong `--stages`, nên đòn bắn vào gói đó rơi vào chỗ
        # không ai đứng. Một phép đục lỗ im lặng vì bia bị dời đi đọc lên y hệt một cổng đang tốt.
        EG._ONLY = None
        EG._STAGES.clear()
        group_a(fx, label, td, a.fast)
        group_b(fx, label)
        group_c(fx)
        if not a.fast:
            group_d(fx, label, td)
        EG._ONLY = only
        EG._STAGES.clear()
        if not a.fast:
            # NĂM NHÓM ĐẦU CHẠY SONG SONG, BỐN NHÓM SAU KHÔNG — và ranh giới không phải chuyện
            # tốc độ, mà là chuyện DÙNG CHUNG BIẾN TOÀN CỤC. `group_j` `group_k` `group_l`
            # `group_n` đều đặt lại `EG._ONLY` / `EG._STAGES` giữa chừng (đếm: 2·2·2·9 lượt); hai
            # nhóm như thế chạy cùng lúc thì nhóm này đọc bộ sân do nhóm kia vừa đặt, và một đòn
            # đục lỗ chạy trên nền sai thì không chứng minh được gì — kể cả khi nó XANH.
            # `group_e` … `group_i` không đụng hai biến đó, và mỗi nhóm ghi tệp tạm mang tên riêng
            # (`canvas_goc` · `factor_goc` · `scope_goc` · `ratio_goc` …) nên không giẫm nhau.
            _par([group_e, group_f, group_g, group_h, group_i], label, td, a.jobs)
            group_j(label, td)
            group_k(label, td)
            group_l(label, td)
            group_n(label, td)
        # NHÓM M KHÔNG CẦN TRÌNH DUYỆT — nó đục vào bảng khai rồi gọi thẳng phép tự kiểm cấp
        # module. Vì vậy nó chạy CẢ Ở `--fast`: tám lỗ nó canh là tám lỗ đã đi lọt trọn bộ cổng,
        # và một phép chỉ chạy ở lượt đầy đủ là một phép hay bị bỏ qua đúng lúc cần nhất.
        group_m(label)
        # NHÓM O CŨNG KHÔNG CẦN TRÌNH DUYỆT — nó đọc sổ đăng ký, đọc trang trên đĩa, và quét cây cú
        # pháp của hai file mã. Chạy cả ở `--fast` vì bảy lỗ nó canh là bảy lỗ IM LẶNG: sân mới lên
        # trang mà không phép nào soi tới thì không có triệu chứng nào để ai đó đi chạy bản đầy đủ.
        group_o(label, td)
        # NHÓM P — ba đòn đầu là bảng khai (chạy cả ở `--fast`, cùng lý do với nhóm M),
        # ba đòn sau đục vào GÓI nên cần cổng (39) chạy thật trên trình duyệt.
        group_p(label, td, dom=not a.fast)
    bad = [r for r in _res if not r[2]]
    print(f"\n{len(_res) - len(bad)}/{len(_res)} phép kiểm đạt"
          + (f" · {len(bad)} phép KHÔNG đạt" if bad else " · cổng biết đỏ đúng chỗ"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
