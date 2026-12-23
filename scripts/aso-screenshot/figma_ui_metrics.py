# -*- coding: utf-8 -*-
"""Trích BẢNG SỐ ĐO hệ thiết kế từ Figma (đo kích cỡ element — KHÔNG lấy nội dung).

Đọc subtree các screen/node được chỉ định qua Figma REST API, gom số đo theo
HỌ COMPONENT (Button Primary, Search Input, Tab item, Segmented, ...) + spacing
scale, xuất JSON để callout DETECT dùng làm chuẩn-mềm (validate/normalize khung
chủ thể, lề thở, radius ring). Đơn vị = pt của khung thiết kế (base_frame_width_pt);
quy đổi sang px ảnh chụp: px = pt × (ảnh_rộng_px / base_frame_width_pt).

Token: config/figma-token.local (gitignored, máy có token mới chạy được — output
JSON commit vào repo nên người khác KHÔNG cần token để dùng số đo).

CLI:
  python scripts/aso-screenshot/figma_ui_metrics.py \
    --file-key Nk5L22h5xSC09Or0GeNXDw \
    --nodes "20714:244510,20714:514173" \
    --out products/<MÃ>/product-info/figma-ui-metrics.json
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aso_utils import configure_stdout, repo_root, write_json  # noqa: E402

configure_stdout()

TOKEN_PATH = "config/figma-token.local"
API = "https://api.figma.com/v1"

# Node được tính là "component đo được" khi tên khớp 1 trong các họ dưới
# (INSTANCE luôn được tính; FRAME chỉ tính khi tên khớp — tránh gom mọi frame layout).
FAMILY_PATTERNS = [
    (r"button", "button"),
    (r"\bbtn\b", "button"),
    (r"chip", "chip"),
    (r"tag\b", "chip"),
    (r"search\s*input|input\b|text\s*field", "input"),
    (r"nav\s*item", "nav_item"),
    (r"tab[-\s_]?menu|tab[-\s_]?item|_tab", "tab_item"),
    (r"tab\s*bar|bottom\s*nav|navigation\s*bar", "tab_bar"),
    (r"segmented", "segmented"),
    (r"badge", "badge"),
    (r"toast", "toast"),
    (r"card\b", "card"),
    (r"top\s*navigation|nav\s*bar|header", "top_nav"),
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Extract UI element metrics from Figma design file.")
    p.add_argument("--file-key", required=True, help="Figma file key (từ URL figma.com/design/<key>/...)")
    p.add_argument("--nodes", required=True, help="Danh sách node id screen/section, phân cách dấu phẩy")
    p.add_argument("--out", required=True, help="Đường dẫn JSON output")
    p.add_argument("--token-file", default=TOKEN_PATH, help=f"File chứa Figma token (default {TOKEN_PATH})")
    p.add_argument("--timeout", type=int, default=280)
    return p.parse_args()


def load_token(path: str) -> str:
    fp = repo_root() / path
    if not fp.exists():
        print(f"ERROR: thiếu Figma token ({fp}). Máy này chưa cấu hình — số đo vẫn dùng được từ JSON đã commit.",
              file=sys.stderr)
        raise SystemExit(2)
    return fp.read_text(encoding="utf-8-sig").strip()


def fetch_nodes(file_key: str, ids: list[str], token: str, timeout: int) -> dict:
    url = f"{API}/files/{file_key}/nodes?ids={urllib.parse.quote(','.join(ids))}"
    req = urllib.request.Request(url, headers={"X-Figma-Token": token})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def family_of(name: str, node_type: str) -> str | None:
    low = name.lower()
    for pat, fam in FAMILY_PATTERNS:
        if re.search(pat, low):
            return fam
    if node_type == "INSTANCE":
        return "other_component"
    return None


def clean_name(name: str) -> str:
    return re.sub(r"\s+", " ", name).strip()


def mode_or_none(values: list) -> float | None:
    vals = [v for v in values if v is not None]
    if not vals:
        return None
    return Counter(vals).most_common(1)[0][0]


def main() -> None:
    args = parse_args()
    token = load_token(args.token_file)
    ids = [s.strip() for s in args.nodes.split(",") if s.strip()]
    data = fetch_nodes(args.file_key, ids, token, args.timeout)

    by_component: dict[str, dict] = defaultdict(lambda: {"family": None, "w": [], "h": [], "r": [],
                                                         "pad_l": [], "pad_t": [], "gap": [], "count": 0})
    spacing_hist: Counter = Counter()
    radius_hist: Counter = Counter()
    base_widths: list[float] = []
    total_nodes = 0

    def walk(node: dict, depth: int) -> None:
        nonlocal total_nodes
        total_nodes += 1
        bb = node.get("absoluteBoundingBox") or {}
        if depth == 0 and bb.get("width"):
            base_widths.append(bb["width"])
        gap = node.get("itemSpacing")
        if gap is not None and 0 < gap <= 64:
            spacing_hist[round(gap)] += 1
        radius = node.get("cornerRadius")
        if radius is not None and 0 < radius <= 64:
            radius_hist[round(radius)] += 1
        fam = family_of(node.get("name", ""), node.get("type", ""))
        if fam and bb.get("width") and bb.get("height"):
            entry = by_component[clean_name(node.get("name", ""))]
            entry["family"] = fam
            entry["w"].append(bb["width"])
            entry["h"].append(bb["height"])
            entry["r"].append(radius)
            entry["pad_l"].append(node.get("paddingLeft"))
            entry["pad_t"].append(node.get("paddingTop"))
            entry["gap"].append(gap)
            entry["count"] += 1
        for child in node.get("children", []):
            walk(child, depth + 1)

    for nid in ids:
        wrapper = data.get("nodes", {}).get(nid)
        if not wrapper:
            print(f"WARNING: node {nid} không đọc được (id sai hoặc không có quyền).", file=sys.stderr)
            continue
        walk(wrapper["document"], 0)

    components = {}
    for name, e in sorted(by_component.items(), key=lambda kv: -kv[1]["count"]):
        if e["count"] < 1:
            continue
        components[name] = {
            "family": e["family"],
            "count": e["count"],
            "h_pt": round(statistics.median(e["h"]), 1),
            "w_pt_median": round(statistics.median(e["w"]), 1),
            "corner_radius_pt": mode_or_none(e["r"]),
            "pad_l_pt": mode_or_none(e["pad_l"]),
            "pad_t_pt": mode_or_none(e["pad_t"]),
            "item_gap_pt": mode_or_none(e["gap"]),
        }

    heights_by_family: dict[str, list] = defaultdict(list)
    for c in components.values():
        heights_by_family[c["family"]].append(c["h_pt"])
    family_summary = {fam: {"h_pt_common": sorted(Counter(hs).most_common(3))}
                      for fam, hs in heights_by_family.items()}

    out = {
        "_meta": {
            "source": "figma",
            "file_key": args.file_key,
            "file_name": data.get("name"),
            "file_last_modified": data.get("lastModified"),
            "screens_sampled": ids,
            "nodes_walked": total_nodes,
            "units": "figma_pt",
            "base_frame_width_pt": mode_or_none(base_widths) or 390,
            "px_mapping": "px = pt × (screenshot_width_px / base_frame_width_pt)",
            "usage": "Chuẩn-MỀM cho callout DETECT (validate/normalize subject, lề, radius). Lệch với app thật → tin ảnh chụp + flag, KHÔNG ép cứng.",
        },
        "spacing_scale_pt": [v for v, _ in spacing_hist.most_common(8)],
        "radius_scale_pt": [v for v, _ in radius_hist.most_common(8)],
        "family_summary": family_summary,
        "components": components,
    }
    out_path = repo_root() / args.out
    write_json(out_path, out)
    print(json.dumps({"out": str(out_path), "components": len(components), "nodes_walked": total_nodes,
                      "spacing_scale_pt": out["spacing_scale_pt"], "radius_scale_pt": out["radius_scale_pt"]},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
