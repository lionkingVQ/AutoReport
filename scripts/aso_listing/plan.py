#!/usr/bin/env python3
"""Suy ra TOÀN BỘ kế hoạch dựng từ khai báo — không chừa chỗ nào cho người chọn tay.

Đây là chỗ chữa gốc rễ của "hai lượt ra hai kết quả". Sáu quyết định trước đây do người
chạy tự quyết, nay mỗi cái là một luật suy ra được:

    gian hàng nào   ← cổng ô năng lực (sản phẩm có nền tảng nào) ∩ hợp đồng
    thiết bị nào    ← store-spec, lấy thiết bị `required`
    ngôn ngữ nào    ← brief (một trường, bắt buộc khai)
    thứ tự & số khung ← SỔ (dãy frames). Sổ không ghim ảnh thì lùi về tiền tố thứ tự
    ảnh giao diện   ← sổ ghim `app_image`, không ghim thì khớp tiền tố trong app-ui/<ngôn ngữ>/
    bộ nền nào      ← nhóm người xem → danh sách ưu tiên ∩ bộ có thật trong brand.json
    chữ trên ảnh    ← brief

Kết quả ghi ra `plan.json` kèm **dấu vân tay**. Dựng lại lần hai mà vân tay khác nghĩa là
có thứ gì đó không suy ra được — cổng sẽ báo đỏ. Đó là bảo đảm "chạy lần nào cũng như
lần nào", chứng minh được chứ không phải hứa.

    python scripts/aso_listing/plan.py --job 2026-08-en --product MA
    python scripts/aso_listing/plan.py --job 2026-08-en --print   # xem, không ghi
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from common import (ASO_SCRIPTS, ContractError, asset_index, contract, job_dir,
                    platforms_for, read_json, rel_to_root, say, store_spec, write_json)
import brief as brief_mod
import product  # noqa: E402


def pick_background_set(brand: dict, audience: str) -> dict:
    """Bộ nền suy từ nhóm người xem — KHÔNG chọn theo cảm tính, và có phá hoà xác định."""
    cfg = contract()["background"]
    have = {s["name"]: s for s in (brand.get("background_sets") or []) if isinstance(s, dict)}
    if not have:
        raise ContractError(
            "brand.json không có bộ nền nào (background_sets rỗng).\n"
            "  Cần thư mục products/<MÃ>/product-info/aso-backgrounds/sets/<tên>/01..08.png")
    key = str(audience or "").strip().lower()
    table = cfg["audience_priority"]
    if key not in table:
        raise ContractError(
            f"Nhóm người xem '{audience}' không có trong bảng.\n"
            f"  Giá trị hợp lệ: {', '.join(sorted(table))}\n"
            "  DỪNG ở đây là cố ý: trước đây viết hoa một chữ hoặc thừa một dấu cách là "
            "lặng lẽ đổi sang bộ nền của nhóm khác, và người điền sổ không có cách nào biết.")
    for name in table[key]:
        if name in have:
            return have[name]
    # Nhóm hợp lệ nhưng không bộ nào trong danh sách ưu tiên có thật → lấy tên đầu bảng
    # chữ cái. Phá hoà xác định, để hai lượt cùng khai báo vẫn ra cùng một bộ nền.
    return have[sorted(have)[0]]


def _screen_of(path) -> str:
    """Tên logic màn hình, bóc từ tên file (bỏ số thứ tự và hậu tố bản phụ)."""
    import re
    m = re.match(contract()["asset"]["name_pattern"], Path(path).name.lower())
    return m.group("screen_id") if m else ""


def resolve_asset(index: dict, order: int, locale: str) -> Path:
    paths = index.get(order)
    if not paths:
        raise ContractError(
            f"Ngôn ngữ '{locale}' KHÔNG có ảnh giao diện cho khung số {order:02d}.\n"
            "  Ảnh phải đặt tên theo quy ước <NN>-<tên-màn-hình>.png trong\n"
            f"  products/<MÃ>/product-info/app-ui/{locale}/ (hoặc app-ui/shared/).\n"
            "  DỪNG ở đây là cố ý: bốc đại ảnh đặt tên tự do đã từng kéo vào ảnh dính\n"
            "  quảng cáo hãng khác và tên người dùng thật.")
    return paths[0]


def fingerprint(plan: dict) -> str:
    """Vân tay của kế hoạch — bỏ những trường vốn đổi theo lần chạy."""
    skinny = json.loads(json.dumps(plan, ensure_ascii=False))
    skinny.pop("fingerprint", None)
    skinny.pop("_paths", None)
    return hashlib.sha256(
        json.dumps(skinny, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:16]


def build_plan(job: str, code: str, brand_json: Path) -> dict:
    con = contract()
    data = brief_mod.load(job, code=code)
    locale = data["locale"]
    brand = read_json(brand_json)

    plats, dropped_raw = platforms_for(code)
    # Cổng trả một dòng "bỏ" cho MỖI thị trường × nền tảng; ở đây chỉ quan tâm nền tảng,
    # nên gộp lại kẻo in ra năm dòng y hệt nhau và người đọc tưởng có năm vấn đề.
    seen_drop, dropped = set(), []
    for d in dropped_raw:
        key = (d.get("platform"), d.get("why"))
        if key in seen_drop:
            continue
        seen_drop.add(key)
        dropped.append({k: v for k, v in d.items() if k != "market"})
    spec = store_spec()
    stores = []
    for store_key, scfg in sorted(con["stores"].items()):
        if scfg["platform"].lower() not in plats:
            dropped.append({"platform": scfg["platform"], "store": store_key,
                            "why": "sản phẩm không có nền tảng này (cổng ô năng lực)"})
            continue
        sspec = spec.get(store_key) or {}
        devices = []
        for dev in scfg["devices"]:
            dspec = (sspec.get("devices") or {}).get(dev)
            if not dspec:
                raise ContractError(
                    f"store-spec không khai thiết bị '{dev}' cho gian hàng '{store_key}'.")
            devices.append({"device": dev, "width": dspec["width"], "height": dspec["height"]})
        stores.append({
            "store": store_key, "platform": scfg["platform"], "devices": devices,
            "alpha_allowed": bool(sspec.get("alpha_allowed")),
            "count_max": sspec.get("count_max"),
            # Kiểu khung máy do HỢP ĐỒNG quyết, không do người chạy. Mặc định của engine là
            # khung CSS — với gian hàng Apple thì đó là vẽ phần cứng Apple bằng hàng nhái.
            "device_style": scfg.get("device_style") or "phone",
            "require_official_bezel": bool(scfg.get("require_official_bezel")),
            # Model khung GHIM, không để bộ chọn tự bốc theo màu nền: vừa tránh bezel
            # nguồn chưa xác minh, vừa giữ kết quả không đổi giữa các lượt.
            "device_frame": scfg.get("device_frame") or "",
        })
    if not stores:
        raise ContractError(
            "Không gian hàng nào hợp lệ cho sản phẩm này — cổng ô năng lực không cho nền tảng nào.\n"
            f"  Nền tảng cổng trả về: {plats or '(rỗng)'}")

    bset = pick_background_set(brand, data.get("audience") or "unspecified")
    index = asset_index(locale, code=code)
    limits = brand.get("screenshot_layout") or {}

    # SỐ KHUNG do SỔ quyết — sổ khai bao nhiêu khung thì dựng bấy nhiêu.
    # Trước đây số này suy từ tài sản (chuỗi số liên tục từ 01) rồi CẮT BỚT sổ cho vừa, nên
    # sổ khai 8 khung mà chỉ ra 7 ảnh và không ai được báo. Cắt im lặng chính là "không làm
    # đúng brief". Nay thiếu ảnh thì DỪNG và nói thiếu khung nào.
    fcfg = con.get("frames") or {}
    n_frames = len(data["frames"])
    floor = int(fcfg.get("min") or 1)
    if n_frames < floor:
        raise ContractError(
            f"Sổ khai {n_frames} khung, hợp đồng cần tối thiểu {floor}.\n"
            f"  Màn hình ngôn ngữ '{locale}' đang có: "
            f"{sorted({_screen_of(p) for ps in index.values() for p in ps}) or '(không có)'}")
    caps = [s.get("count_max") for s in stores if s.get("count_max")]
    if caps and n_frames > min(caps):
        tight = min(s for s in stores if s.get("count_max") == min(caps))["store"]
        raise ContractError(
            f"Sổ khai {n_frames} khung nhưng gian hàng '{tight}' chỉ nhận tối đa {min(caps)}.")

    bg_frames = bset.get("frames") or []
    if len(bg_frames) < n_frames:
        raise ContractError(
            f"Bộ nền '{bset['name']}' chỉ có {len(bg_frames)} khung nền nhưng bộ này cần "
            f"{n_frames}.\n"
            "  Trước đây khung thiếu nền bị gán nền RỖNG và đi tiếp lặng lẽ — ảnh ra khác "
            "hẳn các khung còn lại.\n"
            "  Bổ sung file vào products/<MÃ>/product-info/aso-backgrounds/sets/"
            f"{bset['name']}/ rồi chạy lại.")

    by_order = {f["order"]: f for f in data["frames"]}
    frames = []
    for role_row in con["roles"][:n_frames]:
        order = role_row["order"]
        src = by_order.get(order)
        if src is None:
            raise ContractError(f"Sổ thiếu khung số {order:02d}.")
        # Sổ GHIM ảnh nào thì dùng ảnh đó — người viết đã nhìn màn hình rồi chọn có chủ đích.
        # Không ghim thì lùi về mặc định theo tiền tố thứ tự.
        pinned = str(src.get("app_image") or "").strip()
        if pinned:
            asset = next((p for p in (index.get(order) or []) if p.name == pinned), None)
            if asset is None:
                asset = next((p for paths in index.values() for p in paths
                              if p.name == pinned), None)
            if asset is None:
                raise ContractError(
                    f"Khung {order:02d} ghim ảnh '{pinned}' nhưng không thấy file đó trong\n"
                    f"  products/<MÃ>/product-info/app-ui/{locale}/ (hoặc app-ui/shared/).")
        else:
            asset = resolve_asset(index, order, locale)
        bg = (bset.get("frames") or [])[order - 1]
        frames.append({
            "order": order,
            "role": role_row["role"],
            "headline": str(src.get("headline") or "").strip(),
            "subcaption": str(src.get("subcaption") or "").strip(),
            "app_image": asset.name,
            "app_image_path": rel_to_root(asset),
            # Tên logic màn hình — dùng để cổng bắt "ảnh đã đổi mà chữ chưa đổi".
            "screen": _screen_of(asset),
            "screen_in_brief": str(src.get("screen") or "").strip(),
            "bg_ai": bg.get("file", ""),
            "text_theme": bg.get("text_theme_recommended", bset.get("default_text_theme", "light")),
        })

    plan = {
        "job": job,
        "product": code,
        "locale": locale,
        "audience": data.get("audience") or "unspecified",
        "variant": data.get("variant") or "A",
        "mode": con["mode"],
        "requested_by": data.get("requested_by") or "",
        "brief_source": data.get("brief_source") or "",
        "background_set": bset["name"],
        "limits": {
            "headline_max_words": limits.get("headline_max_words"),
            "subcaption_max_words": limits.get("subcaption_max_words"),
        },
        "stores": stores,
        "stores_dropped": dropped,
        "frames": frames,
        # Dãy màn hình — để cổng so thẳng với dãy sổ khai, và để người đọc kế hoạch thấy
        # ngay bộ này kể chuyện theo trình tự nào mà không phải dò từng khung.
        "screen_sequence": [f["screen"] for f in frames],
        "order_source": data.get("order_source") or "(sổ cũ, không ghi nguồn thứ tự)",
        "expected_images": sum(len(s["devices"]) for s in stores) * len(frames),
    }
    plan["fingerprint"] = fingerprint(plan)
    return plan


def refresh_contact_sheet(job: str, code: str, plan: dict) -> None:
    """Vẽ lại tờ ảnh theo ĐÚNG kế hoạch vừa suy ra.

    README hứa "tờ ảnh vẽ theo đúng dãy sổ khai, nếu nó vẽ một dãy còn máy dựng một dãy
    khác thì chính tờ ảnh đang nói dối" — mà trước đây nó chỉ được vẽ MỘT lần lúc tạo sổ,
    nên sửa thứ tự bằng tay xong là nó nói dối thật. Vẽ lại ở đây thì nó luôn khớp bản dựng.
    """
    try:
        brief_mod.contact_sheet(job, code, plan["locale"], frames=plan["frames"])
    except Exception:      # thiếu thư viện ảnh không được làm chết lượt dựng
        pass


def manifests_from(plan: dict) -> list[dict]:
    """Kế hoạch → danh sách manifest, đúng khuôn mà bộ dựng khung đọc được."""
    out = []
    for store in plan["stores"]:
        for dev in store["devices"]:
            out.append({
                "mode": plan["mode"],
                "store": store["store"],
                "device": dev["device"],
                "device_style": store.get("device_style") or "phone",
                "locale": plan["locale"],
                "variant": plan["variant"],
                "brief_source": plan.get("brief_source") or f"aso_listing job {plan['job']}",
                "frames": [
                    {**{k: v for k, v in f.items() if k not in ("app_image_path",)},
                     # device_frame là trường CẤP KHUNG theo lược đồ manifest; gắn ở đây để
                     # mọi khung của cùng gian hàng dùng đúng một model đã ghim.
                     **({"device_frame": store["device_frame"]} if store.get("device_frame") else {})}
                    for f in plan["frames"]
                ],
            })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Suy kế hoạch dựng từ khai báo")
    ap.add_argument("--job", required=True)
    ap.add_argument("--product")
    ap.add_argument("--brand-json", help="mặc định <thư mục lượt>/brand.json")
    ap.add_argument("--print", action="store_true", help="in ra, không ghi file")
    args = ap.parse_args()

    code = args.product or product.focus()
    jdir = job_dir(args.job, code=code, ensure=True)
    brand_json = Path(args.brand_json) if args.brand_json else (jdir / "brand.json")
    if not brand_json.is_file():
        raise ContractError(
            f"Chưa có brand.json cho lượt này: {brand_json}\n"
            f"  Chạy: PROJECT_CODE={code} python {rel_to_root(ASO_SCRIPTS)}/resolve_brand_pack.py "
            f"--out {brand_json}")

    plan = build_plan(args.job, code, brand_json)
    if args.print:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0

    out = write_json(jdir / contract()["output"]["plan_name"], plan)
    refresh_contact_sheet(args.job, code, plan)
    say(f"Kế hoạch: {out}")
    say(f"  vân tay {plan['fingerprint']} · bộ nền {plan['background_set']} · "
        f"{len(plan['stores'])} gian hàng · {plan['expected_images']} ảnh")
    say(f"  thứ tự ({plan['order_source']}): {' > '.join(plan['screen_sequence'])}")
    for s in plan["stores"]:
        dev = ", ".join(f"{d['device']} {d['width']}x{d['height']}" for d in s["devices"])
        say(f"  {s['store']:<6} {dev}")
    for d in plan["stores_dropped"]:
        say(f"  (bỏ) {d.get('store') or d.get('platform')}: {d.get('why')}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ContractError as exc:
        print(f"[aso-listing] DỪNG — {exc}", file=sys.stderr)
        raise SystemExit(2)
