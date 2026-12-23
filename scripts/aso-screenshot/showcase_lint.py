#!/usr/bin/env python3
"""showcase_lint — cổng MÁY cho bộ screenshot CREATIVE SHOWCASE (đọc `showcase-manifest.json` của sản phẩm + thư mục ảnh).

Mỗi phép kiểm mang mã `R-…` khớp SỔ QUY TẮC ở `.claude/skills/designer-aso/references/creative-showcase-playbook.md` §9 —
mỗi mã là một lỗi mà Leader đã phải nhắc; mục đích: không bao giờ sửa cùng một lỗi lần thứ hai.

  python scripts/aso-screenshot/showcase_lint.py --product <MÃ>                 # kiểm manifest + ảnh + báo cáo dán chữ
  python scripts/aso-screenshot/showcase_lint.py --product <MÃ> --no-files      # chỉ kiểm manifest (trước khi dựng ảnh)
  python scripts/aso-screenshot/showcase_lint.py --product <MÃ> --recount-arts  # đếm lại vùng tô từng tranh từ SVG (cần Playwright)
  python scripts/aso-screenshot/showcase_lint.py --product <MÃ> --root <thư mục chứa apple/ play/ …>
  python scripts/aso-screenshot/showcase_lint.py --product <MÃ> --selftest      # đục lỗ: cổng phải ĐỎ đúng chỗ
  python scripts/aso-screenshot/showcase_lint.py --product <MÃ> --json

PASS / WARN / FAIL; thoát mã 1 nếu có FAIL. Không ghi gì, không gọi mạng.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import re
import sys
import tempfile
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))

LEVELS = ("PASS", "WARN", "FAIL")


class Report:
    def __init__(self):
        self.rows: list[tuple[str, str, str]] = []

    def add(self, level: str, rule: str, msg: str):
        assert level in LEVELS
        self.rows.append((level, rule, msg))

    def count(self, level: str) -> int:
        return sum(1 for r in self.rows if r[0] == level)


def _info_dir(product: str | None) -> Path:
    from product import product_info_dir
    return product_info_dir("aso-showcase", code=product) if product else product_info_dir("aso-showcase")


# ───────────────────────── đo độ KHÁC NHAU của hai bảng màu (R-PALETTE-DIST) ─────────────────────────
def _lab(hexc: str):
    h = hexc.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    r, g, b = lin(r), lin(g), lin(b)
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116  # noqa: E731
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def _de2000(c1, c2) -> float:
    l1, a1, b1 = c1
    l2, a2, b2 = c2
    cb = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    g = 0.5 * (1 - math.sqrt(cb ** 7 / (cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + g) * a1, (1 + g) * a2
    c1p, c2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1, h2 = math.degrees(math.atan2(b1, a1p)) % 360, math.degrees(math.atan2(b2, a2p)) % 360
    dl, dc = l2 - l1, c2p - c1p
    if c1p * c2p == 0:
        dh = 0.0
    else:
        dh = h2 - h1
        dh = dh - 360 if dh > 180 else dh + 360 if dh < -180 else dh
    dhh = 2 * math.sqrt(c1p * c2p) * math.sin(math.radians(dh) / 2)
    lb, cbp = (l1 + l2) / 2, (c1p + c2p) / 2
    if c1p * c2p == 0:
        hb = h1 + h2
    else:
        hb = (h1 + h2) / 2 if abs(h1 - h2) <= 180 else ((h1 + h2 + 360) / 2 if h1 + h2 < 360 else (h1 + h2 - 360) / 2)
    t = (1 - 0.17 * math.cos(math.radians(hb - 30)) + 0.24 * math.cos(math.radians(2 * hb))
         + 0.32 * math.cos(math.radians(3 * hb + 6)) - 0.20 * math.cos(math.radians(4 * hb - 63)))
    sl = 1 + 0.015 * (lb - 50) ** 2 / math.sqrt(20 + (lb - 50) ** 2)
    sc, sh = 1 + 0.045 * cbp, 1 + 0.015 * cbp * t
    rc = 2 * math.sqrt(cbp ** 7 / (cbp ** 7 + 25 ** 7))
    rt = -math.sin(math.radians(2 * 30 * math.exp(-(((hb - 275) / 25) ** 2)))) * rc
    return math.sqrt((dl / sl) ** 2 + (dc / sc) ** 2 + (dhh / sh) ** 2 + rt * (dc / sc) * (dhh / sh))


def palette_distance(hexes_a: list[str], hexes_b: list[str]) -> tuple[float, float]:
    """(chồng hue 0..1, ΔE00 trung bình theo màu gần nhất, đối xứng). Hiệu chỉnh trên dữ liệu thật: cặp bị Leader bác vì 'giống nhau'
    (hồng-cam / hồng-cam) ra chồng hue 0,71; ba bảng được duyệt ra 0,00–0,16 và ΔE 24,6–35,5 → ngưỡng mặc định ≤ 0,35 và ≥ 20."""
    la, lb = [_lab(c) for c in hexes_a], [_lab(c) for c in hexes_b]

    def hist(lab, bins=12):
        h = [0.0] * bins
        for _l, a, b in lab:
            c = math.hypot(a, b)
            if c >= 12:
                h[int((math.degrees(math.atan2(b, a)) % 360) // (360 / bins)) % bins] += c
        tot = sum(h) or 1.0
        return [x / tot for x in h]

    overlap = sum(min(x, y) for x, y in zip(hist(la), hist(lb)))
    mean_de = lambda A, B: sum(min(_de2000(a, b) for b in B) for a in A) / len(A)  # noqa: E731
    return overlap, (mean_de(la, lb) + mean_de(lb, la)) / 2


def _load_palettes(m: dict, info: Path | None) -> dict:
    rel = m.get("palettes_file")
    p = (info / rel) if (info is not None and rel) else None
    return json.loads(p.read_text(encoding="utf-8")) if p and p.exists() else {}


# ───────────────────────── kiểm manifest (thuần dữ liệu — selftest chạy được) ─────────────────────────
def check_schema(m: dict, rep: Report) -> bool:
    """R-MANIFEST — thiếu khoá bắt buộc phải ĐỎ NGAY, đừng để phép kiểm phía sau lặng lẽ biến mất (đã gặp: target thiếu `store` → 32 dòng R-FILES không chạy)."""
    probs = []
    for tname, t in (m.get("targets") or {}).items():
        miss = [k for k in ("store", "folder", "w", "h") if k not in t]
        if miss:
            probs.append(f"target {tname} thiếu {miss}")
        elif not (m.get("locales") or {}).get(t["store"]):
            probs.append(f"target {tname}: locales không có store '{t['store']}'")
    if not m.get("targets"):
        probs.append("manifest không khai targets (cỡ ảnh từng đích)")
    for f in m.get("frames") or []:
        miss = [k for k in ("n", "role", "features", "proof", "arts", "elements") if k not in f]
        if miss:
            probs.append(f"khung {f.get('n')} thiếu {miss}")
    rep.add("FAIL" if probs else "PASS", "R-MANIFEST", "; ".join(probs) if probs else "manifest đủ khoá bắt buộc (targets, locales, frames)")
    return not probs


def check_manifest(m: dict, info: Path | None, rep: Report):
    frames = m.get("frames") or []
    rules = m.get("rules") or {}
    arts = m.get("arts") or {}
    if not frames:
        rep.add("FAIL", "R-MANIFEST", "manifest không có frames")
        return
    if not check_schema(m, rep):
        return
    nums = [f.get("n") for f in frames]
    if nums != list(range(1, len(frames) + 1)):
        rep.add("FAIL", "R-MANIFEST", f"số khung phải liên tục 1..{len(frames)}, đang {nums}")

    # R-ART-UNIQUE — mỗi tranh chỉ ở 1 khung (trừ khung so sánh biến thể)
    if rules.get("unique_art", True):
        seen: dict[str, list[int]] = {}
        for f in frames:
            for a in set(f.get("arts") or []):
                seen.setdefault(a, []).append(f["n"])
        dup = {a: ns for a, ns in seen.items() if len(ns) > 1}
        if dup:
            rep.add("FAIL", "R-ART-UNIQUE", "tranh xuất hiện ở nhiều khung (người xem tưởng kho nghèo): " + "; ".join(f"{a} → khung {ns}" for a, ns in dup.items()))
        else:
            rep.add("PASS", "R-ART-UNIQUE", f"{len(seen)} tranh, mỗi tranh đúng 1 khung")

    # R-ART-DETAIL — hero đủ chi tiết
    hero_frames = set(rules.get("hero_frames") or [])
    min_regions = rules.get("min_hero_regions", 60)
    weak = []
    for f in frames:
        if f["n"] in hero_frames:
            for a in f.get("hero_arts") or []:
                r = (arts.get(a) or {}).get("regions")
                if r is None:
                    weak.append(f"{a} (khung {f['n']}) chưa khai số vùng")
                elif r < min_regions:
                    weak.append(f"{a} (khung {f['n']}) chỉ {r} vùng < {min_regions}")
    rep.add("FAIL" if weak else "PASS", "R-ART-DETAIL", "; ".join(weak) if weak else f"hero khung {sorted(hero_frames)} đều ≥ {min_regions} vùng")

    # R-PALETTE-UNIQUE — bảng màu cấp callout không lặp giữa các khung
    if rules.get("unique_hero_palette", True):
        seenp: dict[str, list[int]] = {}
        for f in frames:
            for p in set(f.get("hero_palettes") or []):
                seenp.setdefault(p, []).append(f["n"])
        dupp = {p: ns for p, ns in seenp.items() if len(ns) > 1}
        if dupp:
            rep.add("FAIL", "R-PALETTE-UNIQUE", "bảng màu hero lặp giữa các khung (thiếu sáng tạo): " + "; ".join(f"{p} → khung {ns}" for p, ns in dupp.items()))
        else:
            rep.add("PASS", "R-PALETTE-UNIQUE", f"{len(seenp)} bảng màu hero, mỗi bảng đúng 1 khung")

    # R-PARTIAL — tô dở chỉ ở khung cho phép
    allowed = set(rules.get("partial_color_frames") or [])
    bad = [f["n"] for f in frames if f.get("partial_color") and f["n"] not in allowed]
    rep.add("FAIL" if bad else "PASS", "R-PARTIAL", f"khung {bad} tô dở nhưng chỉ khung {sorted(allowed)} được phép" if bad else f"tô dở chỉ ở khung {sorted(allowed)}")

    # R-PAIR-SAME-ART — cặp trước/sau cùng một tranh
    for pair in rules.get("pairs") or []:
        f = next((x for x in frames if x["n"] == pair["frame"]), None)
        roles = (f or {}).get("art_roles") or {}
        vals = [roles.get(k) for k in pair.get("same_art", [])]
        if f is None or not all(vals) or len(set(vals)) != 1:
            rep.add("FAIL", "R-PAIR-SAME-ART", f"khung {pair['frame']}: {pair.get('same_art')} phải cùng một tranh, đang {vals}")
        else:
            rep.add("PASS", "R-PAIR-SAME-ART", f"khung {pair['frame']}: {pair['same_art']} = {vals[0]}")

    # R-NO-LOGO — không logo/icon sản phẩm trong ảnh store
    if rules.get("no_own_logo", True):
        logo = [f["n"] for f in frames if {"logo", "app_icon"} & set(f.get("elements") or [])]
        rep.add("FAIL" if logo else "PASS", "R-NO-LOGO", f"khung {logo} có logo/icon sản phẩm (người xem đang ở trang sản phẩm)" if logo else "không khung nào có logo/icon sản phẩm")

    # R-FEATURES — tính năng bắt buộc đều có khung
    req = set(m.get("required_features") or [])
    have = {x for f in frames for x in (f.get("features") or [])}
    miss = sorted(req - have)
    if req:
        rep.add("FAIL" if miss else "PASS", "R-FEATURES", f"thiếu khung cho tính năng bắt buộc: {miss}" if miss else f"đủ {len(req)} tính năng bắt buộc")
    nproof = [f["n"] for f in frames if not (f.get("proof") or "").strip()]
    rep.add("FAIL" if nproof else "PASS", "R-FEATURES", f"khung {nproof} chưa khai 'proof' (thứ nhìn thấy chứng minh tính năng)" if nproof else "mọi khung đều khai 'proof'")
    if rules.get("require_roles", True):
        bad_roles = []
        if frames[0].get("role") != "hook":
            bad_roles.append(f"khung 1 role={frames[0].get('role')!r}, phải là 'hook' (ảnh đầu = hook gây chú ý)")
        if len(frames) > 2 and frames[-1].get("role") != "closer":
            bad_roles.append(f"khung {frames[-1]['n']} role={frames[-1].get('role')!r}, phải là 'closer'")
        rep.add("FAIL" if bad_roles else "PASS", "R-FEATURES", "; ".join(bad_roles) if bad_roles else "khung 1 = hook, khung cuối = closer")

    # R-MIXED-DEVICE — trộn khung có máy và không máy (Leader: 'có screenshot có và có screenshot không có bezel')
    if rules.get("mixed_device", True) and len(frames) > 2:
        with_dev = [f["n"] for f in frames if "device" in (f.get("elements") or [])]
        without = [f["n"] for f in frames if "device" not in (f.get("elements") or [])]
        ok = bool(with_dev) and bool(without)
        rep.add("PASS" if ok else "FAIL", "R-MIXED-DEVICE", f"có máy ở khung {with_dev}, không máy ở khung {without}" if ok else "toàn bộ khung cùng kiểu (đều có máy hoặc đều không) — phải trộn có-bezel và không-bezel")

    # R-PALETTE-DIST — bảng màu đặt cạnh nhau trong MỘT khung phải khác nhau thật (đo, không nhìn)
    pal = _load_palettes(m, info)
    max_ov, min_de = rules.get("palette_max_hue_overlap", 0.35), rules.get("palette_min_delta_e", 20)
    if pal or any(len(f.get("hero_palettes") or []) > 1 for f in frames):
        rows_ok, rows_bad, unmeasured = 0, [], set()
        for f in frames:
            names = list(dict.fromkeys(f.get("hero_palettes") or []))
            for i in range(len(names)):
                for j in range(i + 1, len(names)):
                    a, b = names[i], names[j]
                    if a not in pal or b not in pal:
                        unmeasured.update(x for x in (a, b) if x not in pal)
                        continue
                    ov, de = palette_distance(pal[a], pal[b])
                    if ov > max_ov or de < min_de:
                        rows_bad.append(f"khung {f['n']}: {a} ~ {b} (chồng hue {ov:.0%}, ΔE {de:.1f}; cần ≤ {max_ov:.0%} và ≥ {min_de:g})")
                    else:
                        rows_ok += 1
        if rows_bad:
            rep.add("FAIL", "R-PALETTE-DIST", "bảng màu đặt cạnh nhau giống nhau (Leader: 'chưa rõ mức độ khác nhau'): " + "; ".join(rows_bad))
        elif rows_ok:
            rep.add("PASS", "R-PALETTE-DIST", f"{rows_ok} cặp bảng màu cùng khung đủ khác nhau (chồng hue ≤ {max_ov:.0%}, ΔE ≥ {min_de:g})")
        if unmeasured:
            rep.add("WARN", "R-PALETTE-DIST", f"chưa có dữ liệu màu để đo: {sorted(unmeasured)} (thêm vào palettes_file)")
        # khác khung: chỉ nhắc (khẩu vị) — Leader bắt trùng TÊN ở khác khung, còn giống-màu-khác-tên chỉ là cảnh báo
        by_frame = {f["n"]: [p for p in dict.fromkeys(f.get("hero_palettes") or []) if p in pal] for f in frames}
        near = []
        for fa in by_frame:
            for fb in by_frame:
                if fa < fb:
                    for a in by_frame[fa]:
                        for b in by_frame[fb]:
                            ov, de = palette_distance(pal[a], pal[b])
                            if ov > max_ov or de < min_de:
                                near.append(f"{a} (khung {fa}) ~ {b} (khung {fb}): chồng hue {ov:.0%}, ΔE {de:.1f}")
        if near:
            rep.add("WARN", "R-PALETTE-DIST", "bảng màu ở HAI khung khác nhau trông gần nhau (khẩu vị, nên đổi nếu thấy lặp): " + "; ".join(near))

    # R-CLAIMS — claim chưa xác nhận phải nằm trong pending_confirmations; luôn in nhắc
    pend = m.get("pending_confirmations") or []
    pend_frames = {n for p in pend for n in p.get("frames", [])}
    bad_claims = []
    for f in frames:
        for c in f.get("claims") or []:
            st = c.get("status")
            if st not in ("verified", "message", "pending"):
                bad_claims.append(f"khung {f['n']}: '{c.get('text', '')[:40]}' status={st!r}")
            elif st == "pending" and f["n"] not in pend_frames:
                bad_claims.append(f"khung {f['n']}: claim pending '{c.get('text', '')[:40]}' chưa có trong pending_confirmations")
    rep.add("FAIL" if bad_claims else "PASS", "R-CLAIMS", "; ".join(bad_claims) if bad_claims else "mọi claim có trạng thái hợp lệ và claim pending đều được theo dõi")
    for p in pend:
        rep.add("WARN", "R-CLAIMS", f"CHỜ XÁC NHẬN [{p.get('id')}] khung {p.get('frames')} — {p.get('text', '')[:110]} (đang live trên: {', '.join(p.get('live_on') or ['chưa'])})")

    # R-CREATIVE-ART — Header (cùng trang sản phẩm với screenshot) không được dùng tranh đã có trong bộ screenshot
    ca = m.get("creative_assets") or {}
    if ca.get("items"):
        shot_arts = {a for f in frames for a in (f.get("arts") or [])}
        clash = [f"{it['id']} dùng {it['art']}" for it in ca["items"] if it.get("on_product_page", it["id"] == "header") and it.get("art") in shot_arts]
        rep.add("FAIL" if clash else "PASS", "R-CREATIVE-ART", ("tranh trùng bộ screenshot cùng trang: " + "; ".join(clash)) if clash else "tranh Header không trùng tranh nào trong bộ screenshot")
        texty = [it["id"] for it in ca["items"] if it.get("text") and not it.get("localized")]
        rep.add("FAIL" if texty else "PASS", "R-CREATIVE-ART", f"asset có chữ nhưng chưa khai bản địa hoá: {texty}" if texty else "asset không chữ (khỏi bản địa hoá) hoặc đã khai bản địa hoá")

    # R-ASSET-SOURCES — nguồn tài sản đã được ghi, không hỏi lại Leader
    src = m.get("asset_sources")
    if info is not None:
        ok = bool(src) and any((base / src).exists() for base in (info.parent, info.parent.parent, info))
        rep.add("PASS" if ok else "FAIL", "R-ASSET-SOURCES", f"nguồn tài sản: {src}" if ok else f"asset_sources '{src}' không tồn tại (ghi nguồn thiết kế + kho nội dung vào product-info)")


def check_builders(m: dict, info: Path, rep: Report):
    """Khai báo tranh trong manifest phải khớp mã tranh thật trong mã nguồn dựng (hết 'manifest nói một đằng, ảnh một nẻo')."""
    b = m.get("builders") or {}
    bdir = (info / b["dir"]) if b.get("dir") else None
    if not bdir or not bdir.exists():
        rep.add("WARN", "R-BUILDER-ARTS", "không có thư mục mã dựng để đối chiếu mã tranh")
        return
    frames = {f["n"]: f for f in m["frames"]}
    for n, scripts in (b.get("frame_scripts") or {}).items():
        found: set[str] = set()
        for sname in scripts if isinstance(scripts, list) else [scripts]:
            p = bdir / sname
            if p.exists():
                found |= set(re.findall(r"(?<!\d)(\d{10})(?!\d)", p.read_text(encoding="utf-8", errors="replace")))
        declared = set(frames[int(n)].get("arts") or [])
        extra, missing = found - declared, declared - found
        if extra or missing:
            rep.add("FAIL", "R-BUILDER-ARTS", f"khung {n}: mã dựng dùng {sorted(found)} ≠ manifest {sorted(declared)}")
        else:
            rep.add("PASS", "R-BUILDER-ARTS", f"khung {n}: tranh trong mã dựng khớp manifest")


# ───────────────────────── kiểm ảnh + báo cáo dán chữ ─────────────────────────
def check_files(m: dict, root: Path, rep: Report):
    from PIL import Image
    nframes = len(m["frames"])
    for tname, t in (m.get("targets") or {}).items():
        store = t.get("store")
        locales = (m.get("locales") or {}).get(store) or []
        base = root / t["folder"]
        if not base.exists():
            rep.add("WARN", "R-FILES", f"{tname}: không có thư mục '{t['folder']}' trên máy này (ảnh Finalized không nằm trong git) — dựng lại bằng setup_workdir.py + i18n_compose.py rồi lint lại; CHƯA kiểm spec/dung lượng đích này")
            continue
        for loc in locales:
            d = base / loc
            files = sorted(d.glob("*.png")) if d.exists() else []
            tag = f"{tname}/{loc}"
            problems = []
            if len(files) != nframes:
                problems.append(f"{len(files)} ảnh, manifest có {nframes} khung")
            if not (t.get("min", 1) <= len(files) <= t.get("max", 10)):
                problems.append(f"số ảnh {len(files)} ngoài [{t.get('min')}, {t.get('max')}] của store")
            names = [f.name for f in files]
            expect = [f"{i:02d}_" for i in range(1, len(files) + 1)]
            if [n[:3] for n in names] != expect:
                problems.append("tên file phải đánh số liên tục 01_, 02_, …")
            for f in files:
                try:
                    with Image.open(f) as im:
                        if im.size != (t["w"], t["h"]):
                            problems.append(f"{f.name} {im.size[0]}x{im.size[1]} ≠ {t['w']}x{t['h']}")
                        if im.mode != "RGB":
                            problems.append(f"{f.name} mode {im.mode} (cần RGB, không alpha)")
                except Exception as e:  # noqa: BLE001
                    problems.append(f"{f.name}: {e}")
                mb = t.get("max_bytes")
                if mb and f.stat().st_size > mb:
                    problems.append(f"{f.name} nặng {f.stat().st_size / 1e6:.2f} MB > {mb / 1e6:g} MB")
            rep.add("FAIL" if problems else "PASS", "R-FILES", f"{tag}: " + ("; ".join(problems[:4]) + (" …" if len(problems) > 4 else "") if problems else f"{len(files)} ảnh đạt spec"))
    # R-LOCALES — mọi locale khai trong manifest đều có thư mục cho mọi đích cùng store (đã nằm trong R-FILES: thư mục thiếu = 0 ảnh = FAIL)


def check_creative_files(m: dict, root: Path, rep: Report):
    """R-CREATIVE-FILES — asset Header/Search Result của App Store: đúng cỡ/tỉ lệ Apple, RGB không alpha. Thiếu file trên máy → WARN (ảnh Finalized không nằm trong git)."""
    from PIL import Image
    ca = m.get("creative_assets") or {}
    jobs = []
    for it in ca.get("items") or []:
        if it.get("per_locale"):      # asset có chữ → mỗi ngôn ngữ một file: <folder>/<id>/<locale>/<file>
            jobs += [(it, f"{it['id']}/{loc}", root / ca.get("folder", "creative-assets") / it["id"] / loc / it["file"]) for loc in (m.get("locales") or {}).get(it.get("store", "apple"), [])]
        else:
            jobs.append((it, it["id"], root / ca.get("folder", "creative-assets") / it["file"]))
    for it, tag, f in jobs:
        if not f.exists():
            rep.add("WARN", "R-CREATIVE-FILES", f"{tag}: không có {f.name} trên máy này — dựng lại (Header: build_assets.py · Search Result: build_search_collage.py --decks all rồi export_search.py) rồi lint lại")
            continue
        problems = []
        with Image.open(f) as im:
            w, h = im.size
            if im.mode != "RGB":
                problems.append(f"mode {im.mode} (cần RGB, không alpha)")
        if it.get("w") and it.get("h") and (w, h) != (it["w"], it["h"]):
            problems.append(f"{w}x{h} ≠ {it['w']}x{it['h']}")
        if it.get("w_range") and not (it["w_range"][0] <= w <= it["w_range"][1]):
            problems.append(f"rộng {w} ngoài {it['w_range']}")
        if it.get("h_range") and not (it["h_range"][0] <= h <= it["h_range"][1]):
            problems.append(f"cao {h} ngoài {it['h_range']}")
        if it.get("ratio"):
            a, b = [int(x) for x in it["ratio"].split(":")]
            if abs(w * b - h * a) > max(w, h) * 0.002 * max(a, b):
                problems.append(f"tỉ lệ {w}:{h} ≠ {it['ratio']}")
        rep.add("FAIL" if problems else "PASS", "R-CREATIVE-FILES", f"{tag} ({f.name}): " + ("; ".join(problems) if problems else f"{w}x{h} RGB đạt spec Apple"))


def check_compose(m: dict, rep: Report):
    cr = m.get("compose_report")
    p = (REPO / cr) if cr else None
    if not p or not p.exists():
        rep.add("WARN", "R-TEXT-FIT", "không có compose_report.json (báo cáo dán chữ) — CHƯA kiểm chữ vừa khung / tương phản; dựng lại bằng i18n_compose.py rồi lint lại")
        rep.add("WARN", "R-TEXT-CONTRAST", "không có compose_report.json — CHƯA đo tương phản chữ/nền")
        return
    check_compose_rows(json.loads(p.read_text(encoding="utf-8")), rep)


def check_compose_rows(rows: list, rep: Report):
    nofit = [r for r in rows if "error" in r or not r["h1"]["fit"] or not r["sub"]["fit"]]
    rep.add("FAIL" if nofit else "PASS", "R-TEXT-FIT", f"{len(nofit)} (ngôn ngữ × khung) chữ KHÔNG vừa khung" if nofit else f"{len(rows)} ảnh: chữ vừa khung")
    heavy = [r for r in rows if "error" not in r and (r["h1"]["fs"] < r["h1"]["base"] * 0.74 or r["sub"]["fs"] < r["sub"]["base"] * 0.74)]
    if heavy:
        rep.add("WARN", "R-TEXT-FIT", f"{len(heavy)} ảnh phải co chữ quá 26% — viết lại câu cho ngắn hơn, đừng co thêm")
    low, unmeasured = [], []
    for r in rows:
        if "error" in r:
            continue
        tag = f"{r.get('variant')}/{r.get('locale')} #{r.get('frame')}"
        c = r.get("contrast")
        # Thiếu số đo ≠ đạt: dòng không đo được (khung chữ rỗng / báo cáo cũ không có khoá) phải ĐỎ, không được lặng lẽ qua cổng.
        if not isinstance(c, dict) or c.get("title") is None or c.get("sub") is None:
            unmeasured.append(tag)
            continue
        if c["title"] < 4.5 or c["sub"] < 4.5 or (c.get("accent") is not None and c["accent"] < 3.0):
            low.append(f"{tag} {c}")
    if unmeasured:
        rep.add("FAIL", "R-TEXT-CONTRAST", f"{len(unmeasured)} ảnh KHÔNG đo được tương phản (thiếu số đo ≠ đạt): " + ", ".join(unmeasured[:4]))
    if low:
        rep.add("FAIL", "R-TEXT-CONTRAST", f"{len(low)} chỗ chữ/nền không đạt (tiêu đề & phụ ≥ 4,5; nhấn ≥ 3,0 — thường do trang trí/thẻ sáng lọt dưới chữ): " + "; ".join(low[:3]))
    if not unmeasured and not low:
        rep.add("PASS", "R-TEXT-CONTRAST", "tương phản chữ/nền đạt ở mọi ngôn ngữ")


def recount_arts(m: dict, info: Path, rep: Report):
    """R-ART-DETAIL (đo lại): số vùng tô trong manifest do TAY nhập → đếm lại từ SVG bằng bộ đếm sản phẩm khai ở `region_counter`
    (định nghĩa chuẩn: vùng kín KHÔNG phải nền ngoài, diện tích ≥ min_area px ở lưới 1024). Cần Playwright; chạy bằng --recount-arts."""
    import importlib.util
    rc = m.get("region_counter") or {}
    mod_path = (info.parent / rc["module"]) if rc.get("module") else None
    if not mod_path or not mod_path.exists():
        rep.add("WARN", "R-ART-DETAIL", "manifest không khai region_counter (hoặc file không tồn tại) — không đếm lại được số vùng, đang tin số khai tay")
        return
    spec = importlib.util.spec_from_file_location("showcase_region_counter", mod_path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(mod_path.parent))
    spec.loader.exec_module(mod)
    fn = getattr(mod, rc.get("func", "regions"))
    min_area = rc.get("min_area", 350)
    for code, a in (m.get("arts") or {}).items():
        _img, _lab, regs = fn(code)
        n = sum(1 for r in regs if not r.get("outside") and r["area"] >= min_area)
        declared = a.get("regions")
        rep.add("PASS" if n == declared else "FAIL", "R-ART-DETAIL", f"{code}: đếm lại {n} vùng ≥ {min_area}px" + ("" if n == declared else f" ≠ manifest {declared} — sửa manifest theo số đếm lại"))


# ───────────────────────── selftest (đục lỗ) ─────────────────────────
def selftest(base: dict, info: Path | None = None) -> int:
    """Mỗi lần phá MỘT quy tắc trên bản sao của dữ liệu thật; cổng phải ĐỎ đúng mã đó, và bản gốc phải không đỏ.
    Phủ cả phép đọc PIXEL/FILE (R-FILES, R-TEXT-*) bằng ảnh và báo cáo giả dựng tạm — không chỉ phép kiểm manifest."""
    def run(mm: dict) -> Report:
        r = Report()
        check_manifest(mm, info, r)
        return r

    def mut(fn):
        mm = copy.deepcopy(base)
        fn(mm)
        return mm

    cases: list[tuple[str, str, dict]] = [
        ("R-ART-UNIQUE", "R-ART-UNIQUE", mut(lambda m: m["frames"][-1].setdefault("arts", []).append(m["frames"][0]["arts"][0]))),
        ("R-ART-DETAIL", "R-ART-DETAIL", mut(lambda m: m["arts"][m["frames"][0]["hero_arts"][0]].update(regions=10))),
        ("R-PALETTE-UNIQUE", "R-PALETTE-UNIQUE", mut(lambda m: [f.setdefault("hero_palettes", []).append("__dup__") for f in (m["frames"][0], m["frames"][-1])])),
        ("R-PARTIAL", "R-PARTIAL", mut(lambda m: m["frames"][2].update(partial_color=True))),
        ("R-NO-LOGO", "R-NO-LOGO", mut(lambda m: m["frames"][-1].setdefault("elements", []).append("app_icon"))),
        ("R-FEATURES(thiếu tính năng)", "R-FEATURES", mut(lambda m: m.update(required_features=list(m.get("required_features", [])) + ["__missing__"]))),
        ("R-FEATURES(khung 1 không phải hook)", "R-FEATURES", mut(lambda m: m["frames"][0].update(role="feature"))),
        ("R-FEATURES(thiếu proof)", "R-FEATURES", mut(lambda m: m["frames"][1].update(proof=""))),
        ("R-CLAIMS", "R-CLAIMS", mut(lambda m: m["frames"][0].setdefault("claims", []).append({"text": "claim sai trạng thái", "status": "???"}))),
        ("R-MIXED-DEVICE", "R-MIXED-DEVICE", mut(lambda m: [f.update(elements=[e for e in f.get("elements", []) if e != "device"]) for f in m["frames"]])),
        ("R-MANIFEST(target thiếu store)", "R-MANIFEST", mut(lambda m: next(iter(m["targets"].values())).pop("store"))),
    ]
    if (base.get("rules") or {}).get("pairs"):
        cases.append(("R-PAIR-SAME-ART", "R-PAIR-SAME-ART", mut(lambda m: m["frames"][m["rules"]["pairs"][0]["frame"] - 1]["art_roles"].update({m["rules"]["pairs"][0]["same_art"][0]: "__khac__"}))))
    if (base.get("creative_assets") or {}).get("items"):
        def clash(m):
            m["creative_assets"]["items"][0]["art"] = m["frames"][0]["arts"][0]
            m["creative_assets"]["items"][0]["on_product_page"] = True
        cases.append(("R-CREATIVE-ART (tranh Header trùng screenshot)", "R-CREATIVE-ART", mut(clash)))
        cases.append(("R-CREATIVE-ART (asset có chữ chưa bản địa hoá)", "R-CREATIVE-ART", mut(lambda m: m["creative_assets"]["items"][0].update(text=True, localized=False))))
    pal = _load_palettes(base, info)
    near = next(((a, b) for a in pal for b in pal if a < b and palette_distance(pal[a], pal[b])[0] > 0.5), None)
    if near:
        cases.append(("R-PALETTE-DIST", "R-PALETTE-DIST", mut(lambda m: m["frames"][1].update(hero_palettes=list(near)))))

    clean = run(base)
    ok = True
    if clean.count("FAIL"):
        print("selftest: manifest gốc đã có FAIL — sửa trước khi đục lỗ:")
        for lv, rule, msg in clean.rows:
            if lv == "FAIL":
                print(f"  {rule}: {msg}")
        return 1

    def verdict(label: str, hit: bool):
        nonlocal ok
        print(f"  {'ĐỎ đúng chỗ' if hit else 'KHÔNG BẮT ĐƯỢC'}: {label}")
        ok &= hit

    for label, rule, mm in cases:
        r = run(mm)
        verdict(label, any(lv == "FAIL" and ru == rule for lv, ru, _ in r.rows))
    if not near:
        print("  (bỏ qua R-PALETTE-DIST: manifest không khai palettes_file có cặp giống nhau để đục lỗ)")

    # --- phép đọc báo cáo dán chữ (R-TEXT-*): báo cáo giả
    good = {"variant": "v", "locale": "en-US", "frame": 1, "h1": {"fit": True, "fs": 100, "base": 100}, "sub": {"fit": True, "fs": 60, "base": 60},
            "contrast": {"title": 7.0, "sub": 6.0, "accent": 4.0}}
    def rows_case(label, rule, row):
        r = Report()
        check_compose_rows([good, row], r)
        verdict(label, any(lv == "FAIL" and ru == rule for lv, ru, _ in r.rows))
    rows_case("R-TEXT-FIT (chữ không vừa)", "R-TEXT-FIT", {**good, "h1": {"fit": False, "fs": 70, "base": 100}})
    rows_case("R-TEXT-CONTRAST (tương phản thấp)", "R-TEXT-CONTRAST", {**good, "contrast": {"title": 2.0, "sub": 6.0, "accent": 4.0}})
    rows_case("R-TEXT-CONTRAST (thiếu số đo ≠ đạt)", "R-TEXT-CONTRAST", {**good, "contrast": {"title": None, "sub": None, "accent": None}})
    rows_case("R-TEXT-CONTRAST (thiếu khoá contrast)", "R-TEXT-CONTRAST", {k: v for k, v in good.items() if k != "contrast"})
    r = Report()
    check_compose_rows([good], r)
    verdict("(đối chứng) báo cáo tốt không bị đỏ", r.count("FAIL") == 0)

    # --- phép đọc FILE (R-FILES): ảnh giả sai cỡ / thiếu thư mục
    from PIL import Image
    tname, t = next(iter(base["targets"].items()))
    store = t["store"]
    loc = base["locales"][store][0]
    one = copy.deepcopy(base)
    one["targets"] = {tname: t}
    one["locales"] = {store: [loc]}
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / t["folder"] / loc
        d.mkdir(parents=True)
        Image.new("RGB", (10, 10)).save(d / "01_x.png")
        r = Report()
        check_files(one, Path(td), r)
        verdict("R-FILES (ảnh sai cỡ / thiếu ảnh)", any(lv == "FAIL" and ru == "R-FILES" for lv, ru, _ in r.rows))
        (d / "01_x.png").unlink()
        Image.new("RGBA", (t["w"], t["h"])).save(d / "01_x.png")
        r = Report()
        check_files({**one, "frames": [one["frames"][0]]}, Path(td), r)
        verdict("R-FILES (ảnh có alpha)", any(lv == "FAIL" and ru == "R-FILES" and "alpha" in msg for lv, ru, msg in r.rows))
    if (base.get("creative_assets") or {}).get("items"):
        it0 = base["creative_assets"]["items"][0]
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / base["creative_assets"].get("folder", "creative-assets")
            d.mkdir(parents=True)
            Image.new("RGBA", (it0.get("w", 100), it0.get("h", 100))).save(d / it0["file"])
            r = Report()
            check_creative_files(base, Path(td), r)
            verdict("R-CREATIVE-FILES (ảnh có alpha)", any(lv == "FAIL" and ru == "R-CREATIVE-FILES" for lv, ru, _ in r.rows))
        with tempfile.TemporaryDirectory() as td:
            r = Report()
            check_creative_files(base, Path(td), r)
            verdict("(đối chứng) chưa có file creative asset → WARN, không FAIL", r.count("FAIL") == 0 and any(lv == "WARN" for lv, _, _ in r.rows))
    with tempfile.TemporaryDirectory() as td:
        r = Report()
        check_files(one, Path(td), r)
        verdict("(đối chứng) máy chưa có thư mục ảnh → WARN, không FAIL", r.count("FAIL") == 0 and any(lv == "WARN" and ru == "R-FILES" for lv, ru, _ in r.rows))

    print("selftest:", "ĐẠT" if ok else "HỎNG — cổng bỏ lọt lỗi")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (hoặc PROJECT_CODE)")
    ap.add_argument("--manifest", type=Path)
    ap.add_argument("--root", type=Path, help="thư mục chứa các thư mục đích (mặc định: Finalized/aso của sản phẩm)")
    ap.add_argument("--no-files", action="store_true")
    ap.add_argument("--recount-arts", action="store_true", help="đếm lại số vùng tô từng tranh từ SVG (cần Playwright, chậm)")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    info = a.manifest.parent if a.manifest else _info_dir(a.product)
    mp = a.manifest or (info / "showcase-manifest.json")
    if not mp.exists():
        print(f"[showcase_lint] chưa có {mp} — tạo theo playbook §10 (creative-showcase-playbook.md)")
        return 2
    m = json.loads(mp.read_text(encoding="utf-8"))
    if a.selftest:
        return selftest(m, info)

    rep = Report()
    check_manifest(m, info, rep)
    check_builders(m, info, rep)
    if a.recount_arts:
        recount_arts(m, info, rep)
    if not a.no_files:
        root = a.root
        if root is None:
            from product import finalized_dir
            root = finalized_dir("aso", code=a.product) if a.product else finalized_dir("aso")
        check_files(m, Path(root), rep)
        check_creative_files(m, Path(root), rep)
        check_compose(m, rep)

    if a.json:
        print(json.dumps([{"level": l, "rule": r, "msg": s} for l, r, s in rep.rows], ensure_ascii=False, indent=1))
    else:
        for lv, rule, msg in rep.rows:
            print(f"[{lv}] {rule} — {msg}")
        print(f"\nshowcase_lint: {rep.count('PASS')} PASS · {rep.count('WARN')} WARN · {rep.count('FAIL')} FAIL")
    return 1 if rep.count("FAIL") else 0


if __name__ == "__main__":
    sys.exit(main())
