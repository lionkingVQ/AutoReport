#!/usr/bin/env python3
"""Cổng kiểm bộ ảnh cửa hàng — sáu tầng, mỗi tầng bắt một loại lỗi đã xảy ra thật.

    G1 ĐỦ ẢNH        mỗi gian hàng × thiết bị phải đủ số khung; thiếu = chưa xong,
                     không phải "gần xong".
    G2 ĐÚNG KÍCH CỠ  từng ảnh khớp px khai trong store-spec của gian hàng đó.
    G3 KÊNH TRONG SUỐT  Google Play không nhận ảnh có nền trong suốt; Apple thì nhận.
    G4 ĐỒNG ĐỀU      trong cùng gian hàng, 8 ảnh phải cùng kích cỡ. Chế độ "cơ bản"
                     bán chính cái đồng đều này — lệch là hỏng lời hứa.
    G5 CHỮ TRONG NGƯỠNG  số từ tiêu đề/phụ đề theo ngưỡng khai ở brand.json.
    G6 TÀI SẢN ĐÚNG QUY ƯỚC  mọi ảnh giao diện dùng phải đặt tên <NN>-<màn-hình>.
                     ĐÂY LÀ CỔNG QUAN TRỌNG NHẤT: đợt 23/08 bốc phải bộ ảnh đặt tên
                     tự do của một ngôn ngữ chưa chuyển đổi, kéo theo ảnh dính banner
                     quảng cáo hãng khác và lộ tên người dùng thật, mà không gì báo.
    G7 VÂN TAY       dựng lại kế hoạch từ cùng khai báo phải ra ĐÚNG vân tay cũ.
                     Đây là bằng chứng "chạy lần nào cũng như lần nào".
    G11 KHÔNG TRÙNG  một màn hình chỉ xuất hiện MỘT lần. Đưa màn X lên khung đầu mà quên
                     gỡ nó khỏi khung cũ là cách sinh trùng tự nhiên nhất, và mọi cổng
                     khác vẫn xanh vì từng khung riêng lẻ đều hợp lệ.
    G12 ĐÚNG DÃY SỔ  dãy màn hình trong kế hoạch khớp từng vị trí với dãy sổ khai. Đây là
                     chỗ biến "làm đúng brief" thành thứ máy kiểm được.
    G13 DỰNG XONG    bộ dựng phải BÁO XONG. Đếm file .png trên đĩa là bằng chứng yếu: `out/`
                     trước đây không bao giờ được dọn, nên một lượt render hỏng hoàn toàn
                     vẫn đủ ảnh (của lượt trước) và vẫn được niêm phong.
    G14 ĐỦ GIAN HÀNG mọi nền tảng cổng ô năng lực cho phép đều phải có gian hàng được dựng.
                     Phép kiểm cũ chỉ hỏi "danh sách rỗng?" — mà rỗng đã bị chặn từ trước
                     nên nhánh đỏ không bao giờ chạy được.

Cổng đỏ → KHÔNG ghi dấu niêm phong `gate.json`, ghi `GATE-FAILED.md` nói thiếu gì. Ảnh vẫn
nằm đó để soi, nhưng bản chưa đạt không được coi là bản dùng được.

    python scripts/aso_listing/gate.py --job 2026-08-en --product MA
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from common import (ROOT, ContractError, contract, job_dir, platforms_for, read_json, say,
                    store_spec, write_json)
import brief as brief_mod
import plan as plan_mod
import product  # noqa: E402


def rel(path) -> str:
    """Đường dẫn tương đối gốc repo — thông báo lỗi phải copy-dán chạy được."""
    try:
        return Path(path).resolve().relative_to(ROOT.resolve()).as_posix()
    except Exception:
        return str(path)


def _img_size_mode(path: Path):
    try:
        from PIL import Image
    except ImportError:
        raise ContractError("Thiếu thư viện ảnh (Pillow) — chạy `python setup.py`.")
    with Image.open(path) as im:
        return im.size, im.mode


def check_plan_only(plan: dict, job: str, code: str, gcfg: dict) -> list:
    """Ba phép kiểm chỉ cần KẾ HOẠCH — G10 trôi chữ, G11 trùng màn, G12 đúng dãy sổ.

    Tách ra để bộ thử thứ tự gọi được ĐÚNG mã này thay vì chép lại logic. Chép lại là
    đường ngắn nhất tới một phép kiểm xanh trong khi sự thật đỏ.
    """
    findings: list[dict] = []

    def fail(gate, msg, detail=""):
        findings.append({"gate": gate, "level": "đỏ", "msg": msg, "detail": detail})

    def ok(gate, msg):
        findings.append({"gate": gate, "level": "xanh", "msg": msg, "detail": ""})

    # ── G10 chữ được viết cho ĐÚNG màn hình đang dùng ───────────────────────
    # Cổng này KHÔNG cố hiểu nội dung ảnh — nó bắt đúng chỗ lỗi phát sinh: ẢNH ĐỔI MÀ CHỮ
    # CHƯA ĐỔI. Sổ ghi lại nó được viết cho màn nào; hôm nay giải ra màn khác nghĩa là thư
    # viện ảnh đã thay đổi và chữ thành lời hứa sai. Chọn ảnh thì đã làm ở khâu dựng sổ
    # (nhìn màn hình rồi mới viết), nên tới đây chỉ còn việc canh trôi.
    if gcfg.get("require_caption_written_for_screen"):
        drift = []
        for f in plan["frames"]:
            declared = str(f.get("screen_in_brief") or "").strip()
            actual = str(f.get("screen") or "").strip()
            if not declared:
                drift.append(f"khung {f['order']:02d}: sổ không ghi viết cho màn nào")
            elif declared != actual:
                drift.append(f"khung {f['order']:02d}: sổ viết cho '{declared}' "
                             f"nhưng đang dùng '{actual}'")
        if drift:
            fail("G10", f"{len(drift)} khung có chữ KHÔNG viết cho màn hình đang dùng",
                 "; ".join(drift[:5]) + " — đọc lại chữ, hoặc ghim app_image về đúng màn cũ")
        else:
            ok("G10", "mọi khung có chữ viết cho đúng màn hình đang dùng")

    # ── G11 KHÔNG trùng màn hình ────────────────────────────────────────────
    # Cách sinh trùng tự nhiên nhất: "đưa JLPT lên khung 01" → ghim khung 01, quên rằng
    # khung 06 vẫn đang mặc định là JLPT. Kết quả là bộ ảnh có hai khung y hệt nhau, mà
    # mọi cổng khác đều xanh: đủ ảnh, đúng px, chữ khớp màn, vân tay ổn định.
    if gcfg.get("require_unique_screens"):
        seen: dict[str, list[int]] = {}
        for f in plan["frames"]:
            sid = str(f.get("screen") or "").strip() or "(không rõ)"
            seen.setdefault(sid, []).append(f["order"])
        dup = {k: v for k, v in seen.items() if len(v) > 1}
        if dup:
            fail("G11", f"{len(dup)} màn hình bị dùng lại ở nhiều khung",
                 "; ".join(f"'{k}' ở khung {v}" for k, v in sorted(dup.items()))
                 + " — đổi khung thừa sang màn khác, đừng để hai khung kể cùng một chuyện")
        else:
            ok("G11", f"{len(seen)} khung dùng {len(seen)} màn hình khác nhau")

    # ── G12 kế hoạch đi ĐÚNG dãy sổ khai ────────────────────────────────────
    # Đây là chỗ biến "làm đúng brief" thành thứ máy kiểm được: sổ khai dãy nào thì kế hoạch
    # phải ra đúng dãy đó, đúng từng vị trí. Trước đây kế hoạch còn tự CẮT BỚT sổ cho vừa
    # số ảnh có sẵn, và không ai được báo.
    if gcfg.get("require_sequence_matches_brief"):
        want = [str(f.get("screen") or "").strip()
                for f in sorted(brief_mod.load(job, code=code)["frames"],
                                key=lambda x: x["order"])]
        got = list(plan.get("screen_sequence") or [f.get("screen") for f in plan["frames"]])
        if want != got:
            lech = [f"khung {i + 1:02d}: sổ '{w or '(trống)'}' → kế hoạch '{g or '(trống)'}'"
                    for i, (w, g) in enumerate(zip(want, got)) if w != g]
            if len(want) != len(got):
                lech.append(f"sổ khai {len(want)} khung, kế hoạch dựng {len(got)} khung")
            fail("G12", "kế hoạch KHÔNG đi đúng dãy màn hình sổ khai", "; ".join(lech[:5]))
        else:
            ok("G12", f"kế hoạch đi đúng dãy sổ khai: {' > '.join(got)}")
    return findings


def check(job: str, code: str) -> dict:
    con = contract()
    gcfg = con["gate"]
    jdir = job_dir(job, code=code)
    plan = read_json(jdir / con["output"]["plan_name"])
    build = read_json(jdir / con["output"]["build_name"])
    out_dir = jdir / "out"
    name_re = re.compile(con["asset"]["name_pattern"])

    findings: list[dict] = []

    def fail(gate, msg, detail=""):
        findings.append({"gate": gate, "level": "đỏ", "msg": msg, "detail": detail})

    def ok(gate, msg):
        findings.append({"gate": gate, "level": "xanh", "msg": msg, "detail": ""})

    # ── G1 đủ ảnh ───────────────────────────────────────────────────────────
    per_slot: dict[str, list[Path]] = {}
    for p in sorted(out_dir.glob("*.png")):
        for store in plan["stores"]:
            for dev in store["devices"]:
                if f"_{store['store']}_{dev['device']}_" in p.name:
                    per_slot.setdefault(f"{store['store']}/{dev['device']}", []).append(p)
    want = len(plan["frames"])
    for store in plan["stores"]:
        for dev in store["devices"]:
            key = f"{store['store']}/{dev['device']}"
            got = len(per_slot.get(key, []))
            if got != want:
                fail("G1", f"{key}: có {got}/{want} ảnh")
            else:
                ok("G1", f"{key}: đủ {want} ảnh")
    # Bộ dựng có thể HỎNG mà cổng vẫn đếm đủ ảnh (ảnh của lượt trước). Phán quyết của
    # chính bộ dựng là bằng chứng trực tiếp nhất, đọc nó trước khi tin số file trên đĩa.
    if gcfg.get("require_build_success"):
        bad = [r for r in (build.get("runs") or []) if r.get("exit") not in (0, None)]
        if bad:
            fail("G13", f"{len(bad)}/{len(build.get('runs') or [])} lượt dựng BÁO HỎNG",
                 "; ".join(f"{r.get('store')}/{r.get('device')} mã {r.get('exit')}: "
                           f"{(r.get('stderr') or '')[:90]}" for r in bad[:3]))
        else:
            ok("G13", f"{len(build.get('runs') or [])} lượt dựng đều báo xong")
        if not build.get("caption_lines_measured"):
            fail("G13", "chưa đo được số dòng chữ trên bản dựng này")

    if gcfg.get("require_all_gated_stores"):
        # Phép kiểm cũ chỉ hỏi "danh sách rỗng?" — mà rỗng đã bị plan chặn từ trước, nên
        # nhánh đỏ không bao giờ chạy được. Kiểm đúng thứ tên cổng hứa: MỌI nền tảng cổng
        # ô năng lực cho phép đều phải có gian hàng được dựng.
        want_plats, _ = platforms_for(code)
        got_plats = {str(s.get("platform") or "").strip().lower() for s in plan["stores"]}
        thieu = sorted(set(want_plats) - got_plats)
        if not plan["stores"]:
            fail("G14", "không gian hàng nào được dựng")
        elif thieu:
            fail("G14", f"cổng ô năng lực cho phép {sorted(want_plats)} nhưng thiếu gian hàng "
                       f"cho {thieu}",
                 "hợp đồng chưa khai gian hàng cho nền tảng này, hoặc khai sai tên nền tảng")
        else:
            ok("G14", f"đủ gian hàng cho mọi nền tảng cổng cho phép: {sorted(got_plats)}")

    # ── G2 + G3 + G4 kích cỡ, kênh trong suốt, đồng đều ─────────────────────
    for store in plan["stores"]:
        for dev in store["devices"]:
            key = f"{store['store']}/{dev['device']}"
            sizes, bad_px, bad_alpha = set(), [], []
            for p in per_slot.get(key, []):
                size, mode = _img_size_mode(p)
                sizes.add(size)
                if size != (dev["width"], dev["height"]):
                    bad_px.append(f"{p.name} {size[0]}x{size[1]}")
                if not store["alpha_allowed"] and "A" in mode:
                    bad_alpha.append(p.name)
            if bad_px:
                fail("G2", f"{key}: sai kích cỡ (cần {dev['width']}x{dev['height']})",
                     "; ".join(bad_px[:4]))
            elif per_slot.get(key):
                ok("G2", f"{key}: đúng {dev['width']}x{dev['height']}")
            if bad_alpha:
                fail("G3", f"{key}: còn kênh trong suốt", "; ".join(bad_alpha[:4]))
            elif per_slot.get(key) and not store["alpha_allowed"]:
                ok("G3", f"{key}: không còn kênh trong suốt")
            if gcfg.get("require_uniform_within_store") and len(sizes) > 1:
                fail("G4", f"{key}: bộ KHÔNG đồng đều, có {len(sizes)} kích cỡ khác nhau",
                     "; ".join(f"{w}x{h}" for w, h in sorted(sizes)))
            elif sizes:
                ok("G4", f"{key}: cả bộ cùng một kích cỡ")

    # ── G5 chữ trong ngưỡng ─────────────────────────────────────────────────
    if gcfg.get("require_caption_within_limits"):
        hmax = plan["limits"].get("headline_max_words")
        smax = plan["limits"].get("subcaption_max_words")
        over = []
        for f in plan["frames"]:
            if hmax and len(f["headline"].split()) > hmax:
                over.append(f"khung {f['order']:02d} tiêu đề {len(f['headline'].split())}/{hmax} từ")
            if smax and f["subcaption"] and len(f["subcaption"].split()) > smax:
                over.append(f"khung {f['order']:02d} phụ đề {len(f['subcaption'].split())}/{smax} từ")
        if over:
            fail("G5", f"{len(over)} chỗ chữ vượt ngưỡng", "; ".join(over[:5]))
        else:
            ok("G5", "chữ trong ngưỡng khai ở brand.json")

    # ── G6 tài sản đúng quy ước ─────────────────────────────────────────────
    if gcfg.get("require_convention_assets"):
        bad = [f"khung {f['order']:02d} → {f['app_image']}"
               for f in plan["frames"] if not name_re.match(str(f["app_image"]).lower())]
        if bad:
            fail("G6", f"{len(bad)} ảnh giao diện KHÔNG theo quy ước <NN>-<màn-hình>",
                 "; ".join(bad[:5]) + " — đây là đường dẫn tới ảnh cũ dính quảng cáo/PII")
        else:
            ok("G6", "mọi ảnh giao diện đều theo quy ước đặt tên")
        missing = [f"khung {f['order']:02d}" for f in plan["frames"]
                   if not (ROOT / f["app_image_path"]).is_file()]
        if missing:
            fail("G6", "ảnh giao diện khai trong kế hoạch không có trên đĩa", "; ".join(missing))

    if gcfg.get("forbid_placeholder"):
        holders = []
        for run in build.get("runs") or []:
            rep = run.get("report") or {}
            for fr in (rep.get("frames") or []):
                flags = fr.get("flags") or []
                if fr.get("app_status") == "placeholder" or "placeholder_ui" in flags:
                    holders.append(f"{run['store']}/{run['device']} khung {fr.get('order')}")
        if holders:
            fail("G7-ph", "còn khung dùng ảnh giả", "; ".join(holders[:6]))
        else:
            ok("G7-ph", "không khung nào dùng ảnh giả")

    # ── G8 khung máy thật phải có ảnh bezel THẬT ────────────────────────────
    # App Store không bắt phải có khung máy; nhưng đã vẽ phần cứng Apple thì phải dùng ảnh
    # sản phẩm chính thức của Apple, giữ nguyên. Engine khi thiếu asset thì tự lùi về khung
    # CSS mà KHÔNG báo — nên nếu không có cổng này, một ràng buộc của Apple biến thành một
    # khoảng trống vô hình, và ảnh nhái vẫn đi thẳng lên gian hàng.
    if gcfg.get("require_official_bezel_when_realistic"):
        for store in plan["stores"]:
            if (store.get("device_style") != "realistic"
                    or not store.get("require_official_bezel")):
                continue
            # KHÔNG đoán trước theo thư mục khe gian-hàng×thiết-bị: engine tự chọn model
            # theo ảnh chụp, nên thư mục đó có file KHÔNG chứng minh được gì. Một phép kiểm
            # có thể xanh trong khi sự thật đỏ còn tệ hơn là không kiểm.
            # NGUỒN SỰ THẬT là CỜ DO ENGINE GẮN, không phải phỏng đoán thư mục nào có file.
            # Bài học 23/08: bản vá đầu tiên của cổng này đi kiểm thư mục `apple_iphone69`
            # (khe gian-hàng×thiết-bị) và báo XANH, trong khi engine TỰ CHỌN model theo ảnh
            # chụp — nó chọn `apple_iphone17pro_silver`, thư mục đó không có bezel, nên lùi
            # về khung CSS. Cổng kiểm một thứ, engine làm một thứ khác. Engine đã gắn cờ
            # đầy đủ rồi; việc của cổng là ĐỌC cờ đó.
            missing_models, fell_back = set(), []
            for run in build.get("runs") or []:
                if run.get("store") != store["store"]:
                    continue
                for fr in ((run.get("report") or {}).get("frames") or []):
                    for fl in (fr.get("flags") or []):
                        f = str(fl)
                        if f.startswith("realistic_frame_missing:"):
                            missing_models.add(f.split(":", 2)[1])
                        # CHỈ `_css` mới là lùi về khung vẽ tay — đó là vấn đề giấy phép.
                        # `_app_image` / `_placeholder` vẫn phủ bezel THẬT lên trên (xem
                        # frame_compose ~dòng 1194), chúng nói về cách ghép ảnh vào ô màn
                        # hình, không nói về khung. Gộp chung thì cổng đỏ sai chỗ, và cổng
                        # đỏ sai chỗ thì người ta học cách bỏ qua nó.
                        if (f.startswith(("realistic_frame_fallback_css",
                                          "realistic_frame_missing",
                                          "device_frame_missing",
                                          "device_frame_fallback"))):
                            fell_back.append(f"khung {fr.get('order')}")
            if fell_back:
                keys = ", ".join(sorted(missing_models)) or "(không rõ model)"
                fail("G8",
                     f"{store['store']}: {len(set(fell_back))} khung RƠI VỀ khung CSS dù xin "
                     "khung thật — ảnh đang vẽ phần cứng Apple bằng hàng nhái",
                     f"thiếu bezel chính thức của: {keys} — tải bằng: "
                     "python scripts/aso-screenshot/fetch_device_frames.py --device all")
            elif per_slot.get(f"{store['store']}/{store['devices'][0]['device']}"):
                ok("G8", f"{store['store']}: mọi khung dùng bezel chính thức")

    # ── G8b giấy phép của bezel thật sự được dùng ───────────────────────────
    # Có ảnh bezel KHÔNG đủ. Repo có 24 thư mục khung Apple, 23 cái ghi license
    # "UNVERIFIED — nguồn Figma community", và bộ chọn tự động chấm theo màu nền chứ không
    # soi giấy phép. Dùng bezel nguồn chưa xác minh cho marketing công khai là đúng lớp rủi
    # ro mà cổng này sinh ra để chặn.
    if gcfg.get("require_verified_bezel_license"):
        for store in plan["stores"]:
            if store.get("device_style") != "realistic":
                continue
            used = set()
            for run in build.get("runs") or []:
                if run.get("store") != store["store"]:
                    continue
                for fr in ((run.get("report") or {}).get("frames") or []):
                    for fl in (fr.get("flags") or []):
                        f = str(fl)
                        for pre in ("auto_device_frame:", "device_frame_used:"):
                            if f.startswith(pre):
                                used.add(f.split(":", 1)[1])
            if store.get("device_frame"):
                used.add(store["device_frame"])
            bad = []
            for key in sorted(used):
                meta = product.product_info_dir("device-frames", key, code=code) / "meta.json"
                if not meta.is_file():
                    bad.append(f"{key}: không có meta.json")
                    continue
                lic = str(read_json(meta).get("license") or "")
                if "unverified" in lic.lower():
                    bad.append(f"{key}: giấy phép UNVERIFIED (nguồn do người dùng tự cấp)")
            if bad:
                fail("G8b", f"{store['store']}: dùng bezel có giấy phép CHƯA XÁC MINH",
                     "; ".join(bad[:4]) + " — chỉ dùng bezel có nguồn chính thức của hãng")
            elif used:
                ok("G8b", f"{store['store']}: bezel dùng có giấy phép xác minh "
                          f"({', '.join(sorted(used))})")

    # ── G9 số dòng chữ đồng đều (ĐO THẬT, không ước lượng) ──────────────────
    # Lỗi thấy bằng mắt: tiêu đề khung này 1 dòng khung kia 2 dòng → cả dải chữ nhấp nhô.
    # Cổng G5 cũ đếm SỐ TỪ, một thước đo sai: "Every word explained" 3 từ vẫn xuống 2 dòng
    # còn "Translate anything" 2 từ thì 1 dòng. Chỗ ngắt dòng phụ thuộc bề rộng chữ thật.
    if gcfg.get("require_uniform_caption_lines"):
        mpath = jdir / "measure.json"
        meas = read_json(mpath) if mpath.is_file() else {"measured": False, "frames": []}
        if not meas.get("measured"):
            fail("G9", "CHƯA ĐO ĐƯỢC số dòng chữ — không thể khẳng định bộ đồng đều",
                 str(meas.get("why") or "thiếu measure.json"))
        else:
            want = con.get("caption_lines") or {}
            # Khung KHÔNG có phụ đề trả về null và bị `continue` bỏ qua, nên bộ thiếu hẳn
            # phụ đề vài khung vẫn được chấm "đồng đều 1 dòng". Thiếu-hay-có cũng là một
            # dạng không đồng đều, và là dạng thấy bằng mắt rõ nhất.
            if gcfg.get("require_uniform_caption_presence"):
                miss: dict[str, list] = {}
                for r in meas["frames"]:
                    for part, label in (("headline", "tiêu đề"), ("subcaption", "phụ đề")):
                        if not (r.get(part) or {}).get("lines"):
                            miss.setdefault(f"{r.get('slot') or '?'} · {label}", []).append(
                                r.get("order"))
                if miss:
                    fail("G9", f"{len(miss)} chỗ có khung THIẾU HẲN chữ",
                         "; ".join(f"{k}: khung {sorted(v)}" for k, v in sorted(miss.items()))
                         + " — bộ nhấp nhô vì thiếu dòng, không phải vì dài ngắn")
                else:
                    ok("G9", "mọi khung đều có đủ tiêu đề và phụ đề")
            by_slot: dict[str, list] = {}
            for r in meas["frames"]:
                by_slot.setdefault(r.get("slot") or "?", []).append(r)
            for slot, rows in sorted(by_slot.items()):
                for part, label in (("headline", "tiêu đề"), ("subcaption", "phụ đề")):
                    counts = {}
                    for r in rows:
                        n = (r.get(part) or {}).get("lines")
                        if n is None:
                            continue
                        counts.setdefault(n, []).append(r.get("order"))
                    if not counts:
                        continue
                    if want.get("uniform_within_store") and len(counts) > 1:
                        detail = " · ".join(
                            f"{n} dòng: khung {sorted(v)}" for n, v in sorted(counts.items()))
                        fail("G9", f"{slot}: {label} KHÔNG đồng đều số dòng", detail)
                        continue
                    got = next(iter(counts))
                    target = want.get(part)
                    if target and got != target:
                        fail("G9", f"{slot}: {label} {got} dòng, hợp đồng khai {target} dòng",
                             f"khung {sorted(counts[got])}")
                    else:
                        ok("G9", f"{slot}: {label} đồng đều {got} dòng")

    findings.extend(check_plan_only(plan, job, code, gcfg))

    # ── G7 vân tay — bằng chứng chạy đồng nhất ──────────────────────────────
    if gcfg.get("require_plan_determinism"):
        again = plan_mod.build_plan(job, code, jdir / "brand.json")
        if again["fingerprint"] != plan.get("fingerprint"):
            fail("G7", "dựng lại kế hoạch ra vân tay KHÁC — có thứ không suy ra được",
                 f"{plan.get('fingerprint')} → {again['fingerprint']}")
        else:
            ok("G7", f"vân tay ổn định: {plan.get('fingerprint')}")
        if build.get("plan_fingerprint") != plan.get("fingerprint"):
            fail("G7", "bộ ảnh dựng từ kế hoạch KHÁC với kế hoạch hiện tại",
                 f"ảnh theo {build.get('plan_fingerprint')} · kế hoạch {plan.get('fingerprint')}")

    reds = [f for f in findings if f["level"] == "đỏ"]
    seal = {
        "job": job, "product": code,
        "fingerprint": plan.get("fingerprint"),
        "passed": not reds,
        "checks": findings,
        "images": build.get("image_count"),
        "expected": build.get("expected_images"),
    }
    if reds:
        lines = [f"# Cổng ĐỎ — lượt {job}", "",
                 f"{len(reds)} chỗ chưa đạt. Ảnh vẫn nằm trong `out/` để soi, nhưng bộ này "
                 "CHƯA phải bản dùng được.", ""]
        for f in reds:
            lines.append(f"- **{f['gate']}** — {f['msg']}" + (f"\n  - {f['detail']}" if f["detail"] else ""))
        (jdir / contract()["output"]["fail_name"]).write_text("\n".join(lines) + "\n",
                                                              encoding="utf-8")
        seal_path = jdir / contract()["output"]["seal_name"]
        if seal_path.exists():
            seal_path.unlink()
    else:
        (jdir / contract()["output"]["fail_name"]).unlink(missing_ok=True)
        write_json(jdir / contract()["output"]["seal_name"], seal)
    return seal


def main() -> int:
    ap = argparse.ArgumentParser(description="Cổng kiểm bộ ảnh cửa hàng")
    ap.add_argument("--job", required=True)
    ap.add_argument("--product")
    args = ap.parse_args()
    code = args.product or product.focus()
    seal = check(args.job, code)
    for f in seal["checks"]:
        mark = "PASS" if f["level"] == "xanh" else "FAIL"
        print(f"  {mark}  {f['gate']:<6} {f['msg']}" + (f"\n            {f['detail']}" if f["detail"] else ""))
    reds = sum(1 for f in seal["checks"] if f["level"] == "đỏ")
    say(f"{'ĐẠT — đã niêm phong' if seal['passed'] else f'ĐỎ — {reds} chỗ chưa đạt'}")
    return 0 if seal["passed"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
