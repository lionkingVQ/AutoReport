#!/usr/bin/env python3
"""Suy MÃ SẢN PHẨM từ TÊN CAMPAIGN — dùng chung cho mọi kênh quảng cáo.

VÌ SAO CÓ FILE NÀY
------------------
Mỗi puller quảng cáo trước đây tự viết luật khớp tên campaign, và ba bản đó lệch nhau:
`asa_pull.py` đọc `campaign_name_substrings` + mã app Apple; `meta_ads_pull.py` và
`tiktok_ads_pull.py` chỉ khớp đúng MÃ DỰ ÁN nằm giữa hai dấu gạch dưới. Hậu quả đo được
25/08/2026 trên 652 campaign TikTok: **457 campaign không khớp sản phẩm nào** — trong đó có
cả campaign đặt tên bằng tên gói Android và campaign của Hey Korea còn dùng mã cũ `HK`
(đổi thành `HKR` ngày 21/08/2026 vì trùng mã thị trường Hong Kong, xem `_doc_code_collision`
trong `config/projects.json`). Chi tiêu của chúng không nằm ở đâu cả — không phải "chưa có
data", mà là "công cụ không nhận ra".

QUY ƯỚC ĐẶT TÊN được dựa vào
----------------------------
    <THỊ TRƯỜNG>_<SẢN PHẨM>_<NỀN TẢNG>_<người đặt>_<ngày>
Ô thứ hai là sản phẩm. Vì vậy **luôn bỏ qua ô đầu** — ô đầu là thị trường, mà mã thị trường
có thể trùng mã sản phẩm (`HK` = Hong Kong, cũng là mã cũ của Hey Korea).

BỘ TỪ KHOÁ LẤY TỪ CONFIG, KHÔNG VIẾT CỨNG
-----------------------------------------
Mỗi sản phẩm trong `config/projects.json` góp: mã dự án · `campaign_name_substrings` ·
`play_package`. Thêm bí danh mới = sửa config, KHÔNG sửa file này.

KHI KHÔNG CHẮC THÌ BỎ, KHÔNG ĐOÁN
---------------------------------
Tên khớp từ hai sản phẩm trở lên mà không phân định được → trả None. Số của sản phẩm này
lọt vào báo cáo sản phẩm kia là lỗi không ai nhìn bằng mắt mà thấy (CLAUDE.md §KHÔNG MƯỢN),
nên thà thiếu một campaign còn hơn gán sai.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "projects.json"

#: Từ khoá ngắn hơn mức này chỉ được khớp khi đứng riêng thành một ô của tên campaign —
#: quét chuỗi con với từ 2-3 ký tự sẽ trúng bừa (vd "ma" nằm trong "Namhh").
MIN_SUBSTRING_LEN = 4

_SPLIT = re.compile(r"[_\-\s/|]+")


@lru_cache(maxsize=1)
def _aliases() -> dict[str, set[str]]:
    """{mã sản phẩm: {bí danh viết thường}} — đọc config, không viết cứng."""
    try:
        cfg = json.loads(CONFIG.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return {}
    out: dict[str, set[str]] = {}
    for code, entry in (cfg.get("projects") or {}).items():
        if code.startswith("_") or not isinstance(entry, dict):
            continue
        names = {code.lower()}
        for marker in entry.get("campaign_name_substrings") or []:
            marker = str(marker).strip().lower()
            if marker:
                names.add(marker)
        package = str(entry.get("play_package") or "").strip().lower()
        if package:
            names.add(package)
        out[code] = names
    return out


def _tokens(name: str) -> list[str]:
    """Các ô của tên campaign, BỎ ô đầu (ô đầu là thị trường theo quy ước)."""
    parts = [t.strip().lower() for t in _SPLIT.split(str(name or "")) if t.strip()]
    return parts[1:]


def resolve_project(name: str, candidates: set[str] | None = None) -> str | None:
    """Trả mã sản phẩm suy từ tên campaign, hoặc None khi không chắc.

    Hai vòng, vòng trên thắng: (1) một ô của tên trùng KHÍT một bí danh; (2) quét chuỗi con
    bằng bí danh dài (tên gói, tên thương hiệu đầy đủ), lấy bí danh DÀI NHẤT khớp được.
    """
    alias = _aliases()
    if candidates:
        alias = {k: v for k, v in alias.items() if k in candidates}
    if not alias:
        return None

    hits = {code for code, names in alias.items() if set(_tokens(name)) & names}
    if len(hits) == 1:
        return hits.pop()

    text = str(name or "").lower()
    best: tuple[int, set[str]] = (0, set())
    for code, names in alias.items():
        for marker in names:
            if len(marker) >= MIN_SUBSTRING_LEN and marker in text:
                if len(marker) > best[0]:
                    best = (len(marker), {code})
                elif len(marker) == best[0]:
                    best[1].add(code)
    if len(best[1]) == 1:
        return next(iter(best[1]))
    return None


def matches_project(name: str, project: str) -> bool:
    """Tên campaign này có thuộc đúng sản phẩm `project` không."""
    if not project:
        return False
    return resolve_project(name) == project.upper()


if __name__ == "__main__":  # tự kiểm nhanh
    import sys

    for arg in sys.argv[1:]:
        print(f"{arg!r} -> {resolve_project(arg)}")
