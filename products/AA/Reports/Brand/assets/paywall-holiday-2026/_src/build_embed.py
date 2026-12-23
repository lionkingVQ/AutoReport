#!/usr/bin/env python3
"""Nhúng bản bấm thử (Giáng sinh, Black Friday, Cyber Monday) thẳng vào một trang HTML, không cần mở trang khác.

Dùng lại hình cảnh, CSS và logic bấm thử của gen_prototype.py (chạy phần khai báo của nó cho từng dịp), rồi đóng gói thành:
  - css: kiểu cho khung bấm thử + theme từng dịp (lớp theme đổi tên thành s-xmas / s-bf / s-cm để không đụng class của trang chủ)
  - fragments[theme]: HTML của khung bấm thử (hai iPad dọc + ngang), id SVG đã đặt hậu tố theo dịp
  - js: thư viện AAProto(root, cfg) + khởi tạo; hiệu ứng chỉ chạy khi khung đang hiện trên màn hình
Dùng: from build_embed import build; e = build()
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = (HERE / "gen_prototype.py").read_text(encoding="utf-8")
HEAD = SRC[: SRC.index("HTML = f'''")]
THEMES = ("xmas", "bf", "cm")

UI = {
    "xmas": dict(note="Mô phỏng giao diện, không phải giao dịch thật. Giá và ngày gia hạn (hôm nay cộng một năm) theo ưu đãi Giáng sinh: $23.99 năm đầu, sau đó $55.99/năm. "
                      "Cửa sổ App Store theo ảnh chụp app hiện tại; tài khoản hiển thị là giá trị mẫu."),
    "bf": dict(note="Mô phỏng giao diện, không phải giao dịch thật. Giá và ngày gia hạn (hôm nay cộng một năm) theo ưu đãi Black Friday: $16.99 năm đầu, sau đó $55.99/năm. "
                    "Đồng hồ đếm ngược là số minh hoạ. Cửa sổ App Store theo ảnh chụp app hiện tại; tài khoản hiển thị là giá trị mẫu."),
    "cm": dict(note="Mô phỏng giao diện, không phải giao dịch thật. Giá và ngày gia hạn (hôm nay cộng một năm) theo ưu đãi Cyber Monday: $16.99 năm đầu, sau đó $55.99/năm "
                    "(giữ số của Black Friday, chờ xác nhận). Đồng hồ đếm ngược là số minh hoạ. Cửa sổ App Store theo ảnh chụp app hiện tại; tài khoản hiển thị là giá trị mẫu."),
}

LAYOUT_CSS = """
.proto{margin:26px calc(50% - min(50vw - 16px, 880px)) 8px}
.proto .pbar{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;margin:0 0 20px}
.proto .preset{font:700 13.5px var(--font-body);border:1px solid var(--line);background:var(--surface);color:var(--fg);padding:8px 18px;border-radius:999px;cursor:pointer}
.proto .preset:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.proto .ptip{font-size:14px;color:var(--muted)}
.proto .ptip b{color:var(--fg)}
.proto .stage{width:100%}
.proto .pair{display:flex;flex-direction:column;align-items:center;gap:40px}
.proto .pair.row{flex-direction:row;justify-content:center;align-items:flex-start;gap:36px}
.proto .devunit{margin:0;display:grid;gap:12px;justify-items:center;max-width:100%}
.proto .devunit figcaption{font-size:13.5px;font-weight:700;color:var(--muted)}
.proto .devunit figcaption b{color:var(--fg)}
.proto .dev{background:#18181c;border-radius:42px;padding:14px;box-shadow:0 30px 70px rgba(20,10,30,.35),inset 0 0 0 2px #36363e;max-width:100%}
.proto .dbox{position:relative;overflow:hidden;border-radius:28px;background:#000}
.proto .pnote{font-size:13px;color:var(--muted);max-width:90ch;margin:26px auto 0;text-align:center}
.proto:not(.live) .screen *,.proto:not(.live) .screen *::after{animation-play-state:paused!important}
"""


def _scope(css):
    return re.sub(r"\.(xmas|bf|cm)(?![A-Za-z0-9_-])", r".s-\1", css)


def _load(theme):
    ns = {"__file__": str(HERE / "gen_prototype.py"), "__name__": "gen_prototype_embed"}
    old = sys.argv
    sys.argv = ["gen_prototype.py", theme, "unused.html"]
    try:
        exec(compile(HEAD, "gen_prototype.py", "exec"), ns)
    finally:
        sys.argv = old
    return ns


def _lib_js(js):
    pairs = [
        ("(function(){\n  var CFG=__CFG__;\n", "function AAProto(root,CFG){\n"),
        ("var STAR='__STAR__', ICON='__ICON__';", "var STAR=AA_STAR, ICON=AA_ICON;"),
        ("document.querySelectorAll('.screen')", "root.querySelectorAll('.screen')"),
        ("document.querySelectorAll('.devunit')", "root.querySelectorAll('.devunit')"),
        ("document.getElementById('pair')", "root.querySelector('[data-pair]')"),
        ("document.getElementById('stage')", "root.querySelector('[data-stage]')"),
        ("document.getElementById('tpl-fp')", "root.querySelector('[data-tpl=fp]')"),
        ("document.getElementById('tpl-ok')", "root.querySelector('[data-tpl=ok]')"),
        ("document.getElementById('reset')", "root.querySelector('[data-reset]')"),
        ("document.getElementById('replay')", "root.querySelector('[data-replay]')"),
    ]
    for a, b in pairs:
        assert a in js, a
        js = js.replace(a, b)
    assert js.rstrip().endswith("})();"), js[-40:]
    return js.rstrip()[: -len("})();")] + "}\n"


INIT_JS = """
(function(){
  var CFGS=__CFGS__;
  var roots=[].slice.call(document.querySelectorAll('.proto'));
  roots.forEach(function(r){AAProto(r,CFGS[r.getAttribute('data-proto')]);});
  function start(r){r.classList.add('live');r.querySelectorAll('.screen').forEach(function(s){s.classList.add('go');});}
  function stop(r){r.classList.remove('live');}
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)start(e.target);else stop(e.target);});},{rootMargin:'160px 0px'});
    roots.forEach(function(r){io.observe(r);});
  }else{roots.forEach(start);}
})();
"""


def build():
    css_parts, frags, cfgs, lib, icon_uri, star = [], {}, {}, None, None, None
    shared_done = False
    for theme in THEMES:
        ns = _load(theme)
        g, sc, T = ns["g"], ns["T"]["scope"], ns["T"]
        css_parts.append(_scope(g.CSS_THEME[theme]))
        if not shared_done:
            screen_css = ns["PAGE_CSS"].split("/* ---- màn hình paywall", 1)[1]
            css_parts.insert(0, "/* ---- màn hình paywall" + screen_css + "\n" + _scope(ns["OVERRIDE_CSS"]))
            lib = _lib_js(ns["JS"])
            icon_uri, star = ns["icon_uri"], g.STAR
            shared_done = True

        def dev(o, label, dims):
            h = ns["devunit"](o, label, dims)
            old = f'class="screen {sc} {o} go"'
            assert old in h, old
            return h.replace(old, f'class="screen s-{sc} {o}"')

        replay = '<button class="preset" data-replay type="button">Chạy lại hiệu ứng cọ</button>' if theme in ("bf", "cm") else ""
        frags[theme] = (
            f'<div class="proto" data-proto="{theme}">'
            f'<div class="pbar"><button class="preset" data-reset type="button">Đặt lại</button>{replay}'
            f'<span class="ptip"><b>Thử:</b> chọn gói, bấm nút, rồi bấm vân tay để hoàn tất thanh toán (mô phỏng). Màn hình tiếng Anh vì đó là nội dung trong app.</span></div>'
            f'<div class="stage" data-stage><div class="pair" data-pair>{dev("P", "iPad dọc", "834 × 1210 pt")}{dev("L", "iPad ngang", "1210 × 834 pt")}</div>'
            f'<p class="pnote">{UI[theme]["note"]}</p></div>'
            f'<template data-tpl="fp">{ns["FP"]}</template><template data-tpl="ok">{ns["OK"]}</template></div>')
        cfgs[theme] = ns["CFG"]
    css = "\n".join(css_parts) + "\n" + LAYOUT_CSS
    js = (f"var AA_STAR={json.dumps(star)}, AA_ICON={json.dumps(icon_uri)};\n" + lib + INIT_JS.replace("__CFGS__", json.dumps(cfgs, ensure_ascii=False)))
    return dict(css=css, fragments=frags, js=js)


if __name__ == "__main__":
    e = build()
    print("css", len(e["css"]) // 1024, "KB | js", len(e["js"]) // 1024, "KB |", {k: len(v) // 1024 for k, v in e["fragments"].items()}, "KB")
