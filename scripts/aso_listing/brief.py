#!/usr/bin/env python3
"""Sổ nội dung của MỘT lượt dựng ảnh cửa hàng — phần thay đổi, tách khỏi phần cấu trúc.

VÌ SAO TÁCH. Cấu trúc phải giống hệt nhau giữa các lượt (thứ tự vai trò, gian hàng nào,
kích thước nào, ảnh giao diện lấy ở đâu, bộ nền chọn theo luật gì). Nội dung thì lượt nào
cũng khác (chữ trên ảnh, ngôn ngữ, nhóm người xem). Trước đây hai thứ này lẫn vào nhau
nên mỗi lượt người chạy tự quyết, và hai lượt cùng một yêu cầu ra hai kết quả khác nhau.
Từ nay:

    config/aso_listing.json + scripts/aso_listing/*.py   = CẤU TRÚC — khoá cứng
    products/<MÃ>/Reports/ASO/_jobs/<lượt>/brief.json    = NỘI DUNG lượt đó

Tạo sổ cho một lượt mới:
    python scripts/aso_listing/brief.py --new 2026-08-en --product MA --locale en

Trường bắt buộc (thiếu là DỪNG, không lặng lẽ mượn giá trị lượt trước):
    job · locale · audience · requested_by · frames[8].headline

Ba luật viết chữ:
  1. `headline` và `subcaption` phải nằm trong ngưỡng số từ khai ở brand.json
     (screenshot_layout.headline_max_words / subcaption_max_words) — cổng sẽ kiểm.
  2. Chữ phải KHỚP với màn hình sẽ hiện trong khung đó. Hứa "dịch hội thoại" mà ảnh là
     màn tra từ = ảnh không chứng minh được điều đang quảng bá.
  3. Không đưa tôn giáo / LGBTQ+ / hôn nhân vào nội dung (guardrail brand toàn cục).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from common import (ContractError, asset_index, contract, job_dir, read_json, rel_to_root,
                    say, screen_catalog, write_json)
import product  # noqa: E402


TEMPLATE_HINT = {
    "hook": "Ấn tượng đầu — nói thẳng tính năng lõi",
    "clarity": "Nói rõ nó làm được gì",
    "differentiation": "Khác đối thủ ở chỗ nào",
    "depth": "Chiều sâu nội dung",
    "transformation": "Người dùng đổi khác ra sao",
    "trust": "Bằng chứng đáng tin",
    "action": "Kêu gọi hành động",
}


def screen_of(path) -> str:
    """Tên logic của màn hình, bóc từ tên file (bỏ số thứ tự và hậu tố bản phụ)."""
    m = re.match(contract()["asset"]["name_pattern"], Path(path).name.lower())
    return m.group("screen_id") if m else ""


def resolve_order(spec: list[str], locale: str, code: str) -> list:
    """Dãy tên màn hình (hoặc tên file) → dãy Path. Sai một chữ là DỪNG, không đoán gần đúng.

    Đây là chỗ sổ CẦM QUYỀN quyết thứ tự. Trước đây thứ tự đến từ tiền tố số trong tên file,
    nên "đưa JLPT lên đầu" phải đổi tên tài sản hoặc sửa tay từng khung — và sửa tay một
    khung thì màn cũ vẫn nằm ở chỗ cũ, thành ra trùng.
    """
    cat = screen_catalog(locale, code=code)
    have = ", ".join(cat["screens"]) or "(không có màn nào theo quy ước)"
    seen, out = {}, []
    for i, raw in enumerate(spec, start=1):
        key = raw.strip().lower()
        if not key:
            raise ContractError(f"--order có phần tử rỗng ở vị trí {i}.")
        path = cat["by_file"].get(key) or cat["by_screen"].get(key)
        if path is None:
            raise ContractError(
                f"--order vị trí {i}: ngôn ngữ '{locale}' KHÔNG có màn hình '{raw}'.\n"
                f"  Màn hình đang có: {have}")
        sid = screen_of(path)
        if sid in seen:
            raise ContractError(
                f"--order lặp màn hình '{sid}' ở vị trí {seen[sid]} và {i}.\n"
                "  Một màn hình chỉ được xuất hiện một lần trong bộ.")
        seen[sid] = i
        out.append(path)
    return out


def captions_from(job: str, code: str) -> dict:
    """Chữ của một lượt cũ, tra theo TÊN MÀN HÌNH — không theo số khung.

    Đảo thứ tự mà phải chép tay lại chữ thì đảo một lần là sai một lần. Chữ thuộc về MÀN
    HÌNH chứ không thuộc về vị trí: màn luyện thi lên khung 01 thì chữ của nó đi theo.
    """
    try:
        old = read_json(job_dir(job, code=code) / "brief.json")
    except ContractError:
        raise ContractError(f"--from '{job}': không thấy sổ của lượt đó để lấy chữ.")
    out = {}
    for f in old.get("frames") or []:
        sid = str(f.get("screen") or "").strip()
        if sid and (f.get("headline") or "").strip():
            out[sid] = (f.get("headline") or "", f.get("subcaption") or "")
    if not out:
        raise ContractError(f"--from '{job}': sổ đó chưa có khung nào có chữ.")
    return out


def new_brief(job: str, code: str, locale: str, audience: str, requested_by: str,
              order: list[str] | None = None, carry: dict | None = None) -> dict:
    """Dựng sổ nội dung — ẢNH ĐÃ ĐƯỢC CHỐT SẴN cho từng khung.

    Đây là chỗ đảo thứ tự. Người viết chữ mở sổ ra là thấy ngay khung này dùng màn hình nào,
    thay vì viết mù rồi mới biết ảnh ghép vào là gì.

    `order` khai dãy màn hình mong muốn. Không khai thì lùi về thứ tự MẶC ĐỊNH — tiền tố số
    trong tên file — và chỉ lấy chuỗi liên tục từ 01 (đứt ở đâu dừng ở đó, KHÔNG dồn ảnh).
    """
    roles = contract()["roles"]
    index = asset_index(locale, code=code)
    available = sorted({screen_of(p) for paths in index.values() for p in paths})

    warnings: list[str] = []
    if order:
        chosen_paths = resolve_order(order, locale, code)
        source = "sổ (--order)"
    else:
        chosen_paths = []
        for i in range(1, len(roles) + 1):
            picks = index.get(i) or []
            if not picks:
                break                    # đứt chuỗi → dừng, không dồn ảnh khung sau lên trước
            chosen_paths.append(picks[0])
        source = "mặc định theo tiền tố số trong tên file"
        # LỖ HỔNG SỐ: dừng ở chỗ đứt là đúng (không dồn ảnh), nhưng nếu phía SAU chỗ đứt vẫn
        # còn màn hình thì im lặng bỏ chúng là sai — người ta chụp đủ 01-05 và 07-08, thiếu
        # mỗi 06, mà bộ ra 5 khung và không ai được báo hai màn cuối đã rơi.
        after = sorted(o for o in index if o > len(chosen_paths))
        if after:
            lost = [screen_of((index[o] or [None])[0]) for o in after]
            warnings.append(
                f"ngôn ngữ '{locale}' ĐỨT chuỗi ở số {len(chosen_paths) + 1:02d} nên bộ mặc định "
                f"dừng ở {len(chosen_paths)} khung — {len(after)} màn phía sau bị bỏ: "
                f"{', '.join(lost)}. Muốn dùng chúng thì khai --order.")

    if len(chosen_paths) > len(roles):
        raise ContractError(
            f"Dãy khai {len(chosen_paths)} màn hình nhưng hợp đồng chỉ có {len(roles)} vai trò.")
    # SÀN kiểm NGAY LÚC TẠO SỔ. Trước đây sàn chỉ nằm ở load(), nên lệnh tạo sổ báo
    # "Đã tạo… Xong chạy run.py" rồi run.py mới chết — người dùng đọc câu thành công xong
    # nhận lỗi ở bước sau, và tưởng lỗi nằm ở file sổ.
    floor = int((contract().get("frames") or {}).get("min") or 1)
    if len(chosen_paths) < floor:
        have = sorted({screen_of(p) for paths in index.values() for p in paths})
        raise ContractError(
            f"Chỉ dựng được {len(chosen_paths)} khung cho ngôn ngữ '{locale}', "
            f"hợp đồng cần tối thiểu {floor}.\n"
            f"  Màn hình ngôn ngữ này đang có: {have or '(không màn nào theo quy ước)'}\n"
            f"  Ảnh phải đặt tên <NN>-<tên-màn-hình>.png trong\n"
            f"  products/<MÃ>/product-info/app-ui/{locale}/.")

    alt_of = {}
    for paths in index.values():
        for pth in paths:
            alt_of.setdefault(screen_of(pth), []).append(pth.name)

    frames = []
    for i, chosen in enumerate(chosen_paths):
        r = roles[i]
        sid = screen_of(chosen)
        frames.append({
            "order": i + 1,
            "role": r["role"],
            "_vai_tro": TEMPLATE_HINT.get(r["role"], r.get("y_nghia", "")),
            # ẢNH CHỐT TRƯỚC — viết chữ theo màn hình này, không viết mù rồi ghép.
            "screen": sid,
            "app_image": chosen.name,
            "_ban_khac": [n for n in alt_of.get(sid, []) if n != chosen.name],
            "headline": (carry or {}).get(sid, ("", ""))[0],
            "subcaption": (carry or {}).get(sid, ("", ""))[1],
        })
    return {
        "order_source": source,
        "_canh_bao": warnings,
        "_doc": ("NỘI DUNG của một lượt. Cấu trúc nằm ở config/aso_listing.json — đừng chép "
                 "cấu trúc vào đây. ẢNH ĐÃ CHỐT SẴN ở trường `screen`/`app_image` của từng "
                 "khung: MỞ TỜ ẢNH `screens.png` cạnh file này, nhìn màn hình rồi mới viết "
                 "chữ. Muốn màn khác thì đổi `app_image` sang một tên trong `_ban_khac` hoặc "
                 "`_man_hinh_co_san` — đổi có chủ đích, không đổi bừa. THỨ TỰ do sổ này "
                 "quyết: dãy `frames` là dãy sẽ dựng, đổi chỗ thì đổi cả cụm "
                 "`screen`+`app_image`+chữ, ĐỪNG để hai khung trùng màn hình. Xong chạy "
                 "`python scripts/aso_listing/run.py --job <lượt>`."),
        "job": job,
        "product": code,
        "locale": locale,
        "audience": audience,
        "variant": "A",
        "requested_by": requested_by,
        "brief_source": "",
        "_man_hinh_co_san": available,
        "frames": frames,
    }


def contact_sheet(job: str, code: str, locale: str, frames: list | None = None) -> Path | None:
    """Tờ ảnh các màn hình đã chốt — thứ khiến người viết chữ NHÌN THẤY trước khi viết.

    Không có tờ này thì "viết chữ theo màn hình" vẫn chỉ là lời khuyên; có nó thì mở sổ ra
    là thấy. Thiếu thư viện ảnh thì bỏ qua, không làm chết lệnh tạo sổ.
    """
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    cat = screen_catalog(locale, code=code)
    if frames:
        # Tờ ảnh phải theo ĐÚNG dãy sổ khai — nếu nó vẽ theo thứ tự số thì người viết nhìn
        # một dãy còn máy dựng một dãy khác, tờ ảnh thành ra nói dối.
        picks = [(f["order"], cat["by_file"].get(f.get("app_image") or ""))
                 for f in sorted(frames, key=lambda x: x["order"])]
    else:
        index = asset_index(locale, code=code)
        picks = [(o, (index.get(o) or [None])[0]) for o in sorted(index)]
    picks = [(o, p) for o, p in picks if p is not None]
    if not picks:
        return None
    tw, label_h = 300, 46
    tiles = []
    for order, path in picks:
        with Image.open(path) as im:
            im = im.convert("RGB")
            th = int(tw * im.size[1] / im.size[0])
            tiles.append((order, path, im.resize((tw, th))))
    h = max(t[2].size[1] for t in tiles)
    sheet = Image.new("RGB", (tw * len(tiles), h + label_h), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (order, path, im) in enumerate(tiles):
        sheet.paste(im, (i * tw, label_h))
        draw.text((i * tw + 10, 14), f"{order:02d}  {screen_of(path)}", fill=(20, 20, 20))
    out = job_dir(job, code=code, ensure=True) / "screens.png"
    sheet.save(out)
    return out


def reorder(job: str, code: str, order: list[str]) -> dict:
    """Sắp lại dãy màn hình của một sổ ĐÃ CÓ, giữ nguyên chữ theo TÊN MÀN.

    Đây là vòng lặp duyệt thật: xem bản 1 → "đưa màn luyện thi lên khung 01". Trước đây
    cách gọi hiển nhiên (chạy lại `--new` với dãy mới) bị chặn bởi luật không-ghi-đè, thoát
    mã 0, và lượt dựng lại vẫn ra DÃY CŨ với mọi cổng xanh — brief bị vứt lặng lẽ.
    """
    path = job_dir(job, code=code) / "brief.json"
    old = read_json(path)
    locale = str(old.get("locale") or "").strip()
    if not locale:
        raise ContractError(f"Sổ {path} không ghi ngôn ngữ — không sắp lại được.")
    carry = {}
    for f in old.get("frames") or []:
        sid = str(f.get("screen") or "").strip()
        if sid:
            carry[sid] = (f.get("headline") or "", f.get("subcaption") or "")
    fresh = new_brief(job, code, locale, old.get("audience") or "unspecified",
                      old.get("requested_by") or "", order=order, carry=carry)
    for keep in ("brief_source", "variant"):
        if old.get(keep):
            fresh[keep] = old[keep]
    write_json(path, fresh)
    return fresh


def load(job: str, code: str | None = None) -> dict:
    path = job_dir(job, code=code) / "brief.json"
    data = read_json(path)
    missing = [k for k in ("job", "locale", "audience", "requested_by", "frames") if not data.get(k)]
    if missing:
        raise ContractError(
            f"brief.json thiếu trường bắt buộc {missing} — {path}\n"
            "  Thiếu thì DỪNG, không mượn giá trị lượt trước.")
    con = contract()
    n = len(data["frames"])
    orders = sorted(f.get("order") for f in data["frames"])
    floor = int((con.get("frames") or {}).get("min") or 1)
    ceil = len(con["roles"])
    if orders != list(range(1, n + 1)):
        raise ContractError(
            f"brief.json phải đánh số khung liên tục 1..{n}, đang có {orders}.")
    if not (floor <= n <= ceil):
        raise ContractError(
            f"brief.json có {n} khung — hợp đồng cho phép {floor}..{ceil}.")
    # TRÙNG MÀN HÌNH: cách sinh tự nhiên nhất là ghim màn X lên khung đầu mà quên gỡ nó ở
    # khung cũ. Bắt ngay tại sổ thì người viết còn sửa được trước khi dựng 14 ảnh.
    seen: dict[str, list[int]] = {}
    for f in data["frames"]:
        sid = str(f.get("screen") or "").strip()
        if sid:
            seen.setdefault(sid, []).append(f["order"])
    dup = {k: v for k, v in seen.items() if len(v) > 1}
    if dup:
        raise ContractError(
            "brief.json dùng CÙNG một màn hình ở nhiều khung: "
            + "; ".join(f"'{k}' ở khung {v}" for k, v in sorted(dup.items()))
            + "\n  Đưa một màn lên vị trí mới thì phải thay màn ở vị trí cũ bằng màn khác,"
              " không để nguyên.")
    empty = [f["order"] for f in data["frames"] if not str(f.get("headline") or "").strip()]
    if empty:
        raise ContractError(f"brief.json còn khung chưa có chữ tiêu đề: {empty}")
    return data


def main() -> int:
    ap = argparse.ArgumentParser(description="Sổ nội dung cho một lượt dựng ảnh cửa hàng")
    ap.add_argument("--new", metavar="JOB", help="tạo sổ cho một lượt mới")
    ap.add_argument("--check", metavar="JOB", help="kiểm sổ đã điền đủ chưa")
    ap.add_argument("--reorder", metavar="JOB",
                    help="sắp lại dãy màn hình của sổ ĐÃ CÓ (giữ chữ theo tên màn) — "
                         "dùng cùng --order")
    ap.add_argument("--product", help="mã sản phẩm (thiếu thì lấy sản phẩm đang focus)")
    ap.add_argument("--locale", default="", help="mã ngôn ngữ, ví dụ en / th / ko-KR")
    ap.add_argument("--audience", default="unspecified", help="mature | young | unspecified")
    ap.add_argument("--requested-by", default="", help="Vị trí - Tên người yêu cầu")
    ap.add_argument("--order", default="",
                    help="dãy màn hình mong muốn, ngăn bằng dấu phẩy — ví dụ "
                         "'trust-jlpt,hook-dictionary,diff-kanji'. Không khai thì lùi về "
                         "thứ tự mặc định (tiền tố số trong tên file).")
    ap.add_argument("--list-screens", metavar="LOCALE",
                    help="in danh sách màn hình có thật của một ngôn ngữ rồi thoát")
    ap.add_argument("--from", dest="from_job", default="",
                    help="lấy lại chữ của một lượt cũ, tra THEO MÀN HÌNH — dùng khi chỉ "
                         "đổi thứ tự chứ không đổi nội dung")
    args = ap.parse_args()

    code = args.product or product.focus()

    if args.list_screens:
        cat = screen_catalog(args.list_screens, code=code)
        say(f"Màn hình có thật cho '{args.list_screens}' ({len(cat['screens'])}):")
        for sid in cat["screens"]:
            say(f"  {sid:<24} {cat['by_screen'][sid].name}")
        return 0

    if args.check:
        load(args.check, code=code)
        say(f"OK — sổ nội dung lượt {args.check} đã đủ.")
        return 0

    if args.reorder:
        if not args.order:
            ap.error("--reorder cần --order <dãy màn hình>")
        data = reorder(args.reorder, code,
                       [s for s in args.order.split(",") if s.strip()])
        sheet = contact_sheet(args.reorder, code, data["locale"], frames=data["frames"])
        say(f"Đã sắp lại sổ lượt {args.reorder} — {len(data['frames'])} khung")
        for f in data["frames"]:
            mark = "" if f["headline"] else "   ← CHƯA CÓ CHỮ, phải viết"
            say(f"  {f['order']:02d} {f['role']:<16} {f['screen']}{mark}")
        thieu = [f["order"] for f in data["frames"] if not f["headline"]]
        if thieu:
            say(f"CÒN {len(thieu)} khung chưa có chữ (khung {thieu}) — viết xong mới chạy được.")
        if sheet:
            say(f"Tờ ảnh vẽ lại theo dãy mới: {rel_to_root(sheet)}")
        say(f"Xong chạy: python scripts/aso_listing/run.py --job {args.reorder}")
        return 0

    if not args.new:
        ap.error("cần --new <lượt> hoặc --check <lượt>")

    if not args.locale:
        ap.error("--locale bắt buộc: ảnh giao diện lấy theo ngôn ngữ, không có mặc định an toàn")

    path = job_dir(args.new, code=code, ensure=True) / "brief.json"
    if path.exists():
        # Luật không-ghi-đè là đúng (chữ đã viết không được mất). Nhưng NUỐT LUÔN --order
        # rồi thoát 0 thì sai: người duyệt bảo đổi thứ tự, lệnh báo thành công, lượt dựng
        # lại vẫn ra dãy cũ và mọi cổng vẫn xanh. Có khai dãy mới thì phải nói thẳng.
        if args.order or args.from_job:
            raise ContractError(
                f"Lượt '{args.new}' đã có sổ rồi nên --new KHÔNG ghi đè — mà lệnh này lại "
                "khai dãy/nguồn chữ mới.\n"
                "  Muốn SẮP LẠI dãy của sổ đó (giữ nguyên chữ đã viết):\n"
                f"    python scripts/aso_listing/brief.py --reorder {args.new} "
                f"--product {code} --order <dãy>\n"
                "  Muốn làm một bộ KHÁC thì đặt tên lượt khác.")
        say(f"Đã có sẵn, KHÔNG ghi đè: {path}")
        return 0
    order = [s for s in (args.order or "").split(",") if s.strip()]
    carry = captions_from(args.from_job, code) if args.from_job else None
    data = new_brief(args.new, code, args.locale, args.audience, args.requested_by,
                     order=order, carry=carry)
    write_json(path, data)
    say(f"Đã tạo {path}")
    sheet = contact_sheet(args.new, code, args.locale, frames=data["frames"])
    for w in data.get("_canh_bao") or []:
        say(f"CHÚ Ý — {w}")
    say(f"Thứ tự lấy từ: {data['order_source']} — {len(data['frames'])} khung")
    if carry:
        got = sum(1 for f in data["frames"] if f["headline"])
        say(f"Chữ lấy lại từ lượt '{args.from_job}' theo tên màn: {got}/{len(data['frames'])} khung"
            + ("" if got == len(data["frames"]) else " — khung còn lại phải tự viết"))
    say("Ảnh đã CHỐT SẴN cho từng khung:")
    for f in data["frames"]:
        say(f"  {f['order']:02d} {f['role']:<16} {f['screen'] or '(chưa có ảnh)'}")
    if sheet:
        say(f"Tờ ảnh để nhìn trước khi viết: {rel_to_root(sheet)}")
    say("NHÌN màn hình rồi mới viết chữ. Xong chạy: "
        f"python scripts/aso_listing/run.py --job {args.new}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
