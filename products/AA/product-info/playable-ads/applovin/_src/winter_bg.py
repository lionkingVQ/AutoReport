"""Nền mùa đông cozy cho playable (--theme winter, 09/11/2026): tuyết rơi + dây đèn vàng ấm ở trên đầu và quanh khung tranh.
KHÔNG cây thông, KHÔNG bóng đỏ-xanh Noel. Chỉ hình + CSS animation (không timer, không âm thanh) nằm TRONG #scrib — lớp sau cùng, không chặn chạm."""
from __future__ import annotations

import xmas_bg

WARM = ["#ffd98a", "#ffc46b", "#ffe7b0", "#ffb866"]
WIRE = "#6b4a3a"
CSS = xmas_bg.CSS


def scene() -> str:
    saved = (xmas_bg.BULBS, xmas_bg.WIRE)
    xmas_bg.BULBS, xmas_bg.WIRE = WARM, WIRE
    try:
        return "".join([xmas_bg.snow(),
                        xmas_bg.side(24, 500, 1370, 7, 1), xmas_bg.side(1056, 500, 1370, 7, 3),
                        xmas_bg.swag(-20, 8, 360, 20, 170, 120, 5, 5), xmas_bg.swag(360, 20, 720, 20, 540, 128, 5, 9), xmas_bg.swag(720, 20, 1100, 8, 910, 120, 5, 13),
                        xmas_bg.swag(-20, 402, 540, 410, 260, 470, 7, 2), xmas_bg.swag(540, 410, 1100, 402, 820, 470, 7, 6)])
    finally:
        xmas_bg.BULBS, xmas_bg.WIRE = saved
