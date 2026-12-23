#!/usr/bin/env python3
"""Chấm tay bộ màu Giáng sinh/mùa đông đợt 2 (09/11/2026) cho 5 tranh playable → colorways/<mã>.map.json.
Bảng màu ấm: đỏ Noel, xanh thông, vàng, kem, nâu gỗ; tuyết = trắng kem.
Dùng: python _src/author_xmas2.py <mã tranh>   rồi   python _src/author_colorway.py export <mã tranh>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import author_colorway as ac
from author_xmas import P, adjacency, alt, greedy

HERE = Path(__file__).resolve().parent
c = P
SNOW = "#FFFDF8"


def penguin(lab, by_n):
    m = {2: "#F7DCC9", 3: "#F3E3D0", 37: SNOW, 55: SNOW, 57: SNOW, 56: SNOW,
         5: c["red"], 4: SNOW, 27: "#A85A47", 28: SNOW, 39: c["dgold"], 61: c["gold"], 60: c["gold"], 51: c["gold"], 52: c["gold"], 29: c["wood"],
         17: c["dgold"], 14: c["pine"], 30: c["cream"], 46: c["gold"], 49: c["gold"], 20: c["dred"], 36: c["pine"], 58: c["gold"], 45: c["gold"], 59: c["gold"],
         32: SNOW, 16: c["spruce"], 41: SNOW, 9: c["lpine"], 23: SNOW, 21: c["pine"], 35: c["mint"], 22: SNOW, 26: c["lpine"], 24: c["mint"],
         48: c["wood"], 47: "#8B5A3C",
         7: "#5C8DBA", 11: c["cream"], 40: c["orange"], 10: c["white"], 6: c["white"], 13: c["white"], 12: c["white"], 25: "#F1E6EA",
         33: c["red"], 31: c["pine"], 8: "#B9B2A8", 19: c["lpine"], 43: c["red"], 44: c["wood"], 34: c["lwood"], 18: c["lpine"],
         42: c["red"], 50: c["gold"], 62: c["red"], 53: c["gold"], 54: c["pine"], 63: c["lpine"], 15: c["spruce"], 38: c["pine"]}
    return "Penguin snowman — nhà đỏ Noel mái tuyết, cửa xanh thông, chim cánh cụt xanh băng, thông xanh có tuyết", m


def sleigh(lab, by_n):
    brown, dbrown = "#C98F5E", "#9C6238"
    m = {2: "#F9E0CC", 4: c["white"], 3: "#E8C9A0", 20: "#F3E3D0", 10: "#B9B2A8",
         5: brown, 48: c["cream"], 22: c["red"], 31: c["cream"], 75: c["white"], 29: c["red"], 58: c["red"], 8: brown, 57: c["red"],
         15: c["gold"], 60: c["dred"], 35: c["dred"], 26: c["red"], 12: c["cream"], 21: c["red"], 16: c["dgold"], 33: c["burg"], 39: c["wood"],
         80: c["gold"], 88: c["dgold"], 87: c["gold"], 44: c["pine"], 36: c["lpine"], 56: c["burg"], 53: c["gold"], 49: c["pine"], 63: c["cream"],
         42: c["cream"], 55: c["gold"], 79: c["red"], 77: c["pine"], 54: c["gold"], 47: c["gold"], 74: c["gold"], 46: c["gold"],
         67: c["red"], 89: c["gold"], 90: c["pine"], 95: c["red"], 97: c["gold"], 102: c["cream"],
         6: "#B5764A", 45: "#8B5A3C", 43: "#8B5A3C", 66: c["rose"], 37: c["cream"], 13: "#B5764A", 19: c["cream"], 59: c["red"], 70: c["pine"],
         98: c["red"], 91: c["gold"], 32: c["red"], 52: c["cream"], 100: c["cream"], 94: "#8B5A3C", 82: "#8B5A3C",
         7: c["white"], 11: "#C0674F", 51: "#E8D5B7", 40: c["pine"], 92: c["gold"], 103: c["gold"], 93: c["gold"],
         83: c["gold"], 84: c["gold"], 85: c["gold"], 86: c["gold"], 62: c["gold"], 64: c["gold"], 101: c["gold"],
         72: c["white"], 73: "#A85A47", 61: "#8F4A3A", 23: "#F5F0EE", 27: c["dred"],
         30: c["white"], 9: c["spruce"], 17: c["pine"], 14: c["lpine"], 34: c["white"], 18: c["pine"], 24: c["lpine"], 25: c["spruce"], 81: c["red"],
         38: c["pine"], 76: c["gold"], 28: c["lpine"], 41: c["spruce"], 69: c["gold"], 78: c["white"],
         96: c["gold"], 99: c["gold"], 68: c["white"], 65: c["white"], 50: c["white"], 71: c["white"]}
    return "Santa bear sleigh ride — gấu mũ Noel đỏ lái xe trượt tuyết đỏ, tuần lộc nâu, nhà gỗ tuyết, thông xanh", m


def sleepy(lab, by_n):
    brown = "#C98F5E"
    ice = "#DCEBF1"
    m = {2: "#F2D4B7", 4: c["dred"], 76: c["dred"], 63: "#B5764A", 39: c["lwood"],
         12: ice, 6: ice, 26: "#B5764A", 71: c["pine"], 43: c["lpine"], 59: c["spruce"], 50: c["pine"], 67: c["lpine"], 47: ice, 62: ice,
         64: c["white"], 38: c["white"], 139: c["white"],
         25: "#8B5A3C", 20: "#C0674F", 88: c["cream"], 81: c["red"], 95: c["wood"], 100: c["wood"], 134: c["wood"], 77: "#A85A47", 72: "#C0674F",
         82: "#A85A47", 119: c["cream"], 11: "#A85A47", 37: "#C0674F", 46: "#A85A47", 45: "#4A2E2A", 84: c["orange"], 125: c["gold"], 110: "#8B5A3C",
         91: c["burg"], 80: c["lwood"], 83: c["dgold"],
         73: c["cream"], 61: c["red"], 122: c["gold"], 137: c["gold"], 87: c["cream"], 57: c["pine"], 130: c["gold"], 141: c["gold"],
         54: c["gold"], 132: c["gold"], 117: c["gold"], 66: c["lpine"], 16: c["pine"], 21: c["lpine"], 19: c["pine"], 15: c["lpine"], 10: c["pine"], 18: c["lpine"],
         118: c["red"], 131: c["gold"], 98: c["red"], 123: c["gold"], 121: c["gold"], 128: c["gold"],
         70: "#8B5A3C", 90: c["gold"], 120: c["gold"], 97: c["gold"], 113: "#8B5A3C", 36: "#8B5A3C", 58: "#A8723F", 35: c["lwood"], 74: "#B5764A",
         69: "#9C6238", 7: brown, 86: "#9C6238", 85: c["cream"], 42: brown, 27: c["red"], 40: c["cream"], 111: c["white"], 17: c["cream"], 51: c["lwood"],
         5: c["red"], 79: c["gold"], 135: c["gold"], 31: "#8B5A3C", 22: "#8B5A3C", 8: c["burg"], 75: c["lwood"],
         55: c["red"], 124: c["gold"], 33: c["lwood"], 34: "#F4E4C8", 48: "#A85A47", 136: "#8B5A3C", 112: "#8B5A3C",
         3: c["lwood"], 9: c["red"], 65: "#B5764A", 102: c["lwood"], 78: c["dred"],
         103: c["gold"], 106: c["gold"], 93: c["pine"], 96: c["spruce"], 127: c["red"], 68: c["red"], 89: c["gold"], 92: c["gold"], 94: c["cream"], 116: c["spruce"],
         115: c["gold"], 140: c["gold"], 107: c["red"], 138: c["gold"], 105: c["pine"], 99: c["gold"], 108: c["red"], 109: c["cream"], 129: c["gold"],
         101: c["red"], 114: c["cream"], 126: c["pine"], 104: c["pine"], 133: c["gold"]}
    m.update(greedy(lab, by_n, [60, 44, 30, 23, 53, 14, 32, 29, 13, 41, 52, 49, 24, 28, 56], [c["pine"], c["cream"], c["gold"], c["lpine"]]))
    return "Cozy Christmas morning bear — gấu nâu mũ Noel đỏ ngủ trong chăn vá, lò sưởi gạch đỏ, cây thông, quà đỏ/xanh/vàng", m


def santacat(lab, by_n):
    cat, wood = "#F7EBDD", "#8B5A3C"
    m = {1: "#F5E1CC", 6: "#2E7D5B", 4: "#C9A27A", 3: "#B5764A", 9: "#A85A47", 8: c["lwood"], 10: "#B5764A", 27: wood, 25: wood,
         18: "#E8D5B7", 19: "#E8D5B7", 11: "#F0E0C8", 16: "#A85A47", 17: wood, 24: wood, 28: wood, 32: wood, 40: wood, 37: wood, 75: c["lwood"], 51: c["lwood"],
         36: c["mint"], 84: c["gold"], 45: c["cream"], 91: c["gold"], 43: c["red"], 64: c["cream"], 42: "#F0E4D0",
         85: c["red"], 63: c["gold"], 92: c["gold"], 56: c["dred"], 79: c["gold"], 80: "#F0E4D0",
         88: c["gold"], 66: c["mint"], 76: c["cream"], 57: c["gold"], 55: c["red"], 83: c["cream"], 68: c["red"], 46: c["lpine"], 70: c["cream"], 47: c["orange"],
         5: c["pine"], 35: c["gold"], 15: c["red"], 67: c["red"], 59: c["gold"], 58: c["silver"], 71: c["gold"], 69: c["red"],
         7: cat, 12: c["red"], 14: c["white"], 53: c["white"], 13: c["red"], 30: c["white"], 29: c["pine"], 20: c["white"], 39: c["dred"],
         38: "#3E2A24", 33: c["dred"], 26: c["cream"], 48: c["dred"], 54: c["pine"], 77: wood, 74: wood, 21: wood, 23: cat, 82: cat,
         41: c["pine"], 44: c["lpine"], 34: c["cream"], 50: c["red"], 65: c["red"], 81: c["gold"],
         61: c["gold"], 86: c["dgold"], 62: c["gold"], 90: c["gold"], 73: c["gold"], 89: c["gold"], 87: c["gold"], 72: c["gold"], 78: c["gold"], 52: c["gold"],
         60: c["red"], 49: c["red"], 22: c["red"], 31: c["cream"]}
    return "Santa cat gift prep — mèo mũ Noel gói quà bên cây thông, tường kem, cột xanh thông, kệ gỗ, quà đỏ/xanh/vàng", m


def cabin(lab, by_n):
    m = {2: c["white"], 5: c["red"], 3: c["dred"], 10: c["white"], 4: c["red"], 33: c["dred"], 8: c["burg"], 91: c["gold"],
         41: c["white"], 62: "#A85A47", 100: c["red"],
         81: c["gold"], 76: c["gold"], 77: c["gold"], 71: c["gold"], 89: c["pine"], 36: c["pine"], 39: "#8B5A3C",
         11: c["dgold"], 83: c["red"], 96: c["gold"], 92: c["orange"], 78: c["red"], 102: c["pine"],
         66: c["gold"], 70: c["gold"], 80: c["gold"], 82: c["gold"], 86: c["pine"], 31: c["pine"],
         28: c["white"], 63: c["lwood"], 50: c["wood"], 20: "#8B5A3C", 45: c["red"], 47: c["dred"], 38: c["wood"], 93: c["cream"], 87: "#B9B2A8",
         52: c["lpine"], 64: c["pine"], 49: c["lpine"], 60: c["spruce"], 54: c["pine"], 57: c["lpine"], 61: c["pine"],
         14: c["ginger"], 88: c["gold"], 53: c["gold"], 69: c["wood"],
         67: c["red"], 56: c["pine"], 59: c["lpine"], 79: c["pine"], 68: c["red"], 99: c["gold"], 90: c["pine"], 26: c["ice"], 32: c["white"],
         58: c["cream"], 24: "#D9733A", 35: "#D9733A", 23: c["cream"], 37: "#D9733A", 97: c["red"], 95: c["cream"], 44: c["red"], 75: c["white"], 103: c["white"],
         73: c["red"]}
    m.update(greedy(lab, by_n, [51, 42, 94, 74, 98, 101], ["#A85A47", "#C0674F"]))
    m.update(greedy(lab, by_n, [29, 34, 15, 43, 6, 27, 9, 12, 40, 30, 46, 16, 7, 25, 18, 22, 65, 72, 84, 85], ["#E8C9A0", "#D9A066", "#F2D9B5"]))
    m.update(greedy(lab, by_n, [55, 21, 13, 19, 17, 48], [c["pine"], c["lpine"]]))
    return "Cozy winter cabin — nhà gỗ mái đỏ phủ tuyết, cửa xanh thông, cáo mũ Noel và chim nhỏ, lá thông + quả đỏ", m


def mugcottage(lab, by_n):
    wood = "#8B5A3C"
    m = {2: c["red"], 41: "#E0465A", 9: c["dred"], 4: c["white"], 14: c["white"], 6: "#8B5A3C", 15: "#A8723F", 12: c["cream"], 11: "#E8D5B7",
         49: c["pine"], 29: c["cream"], 68: c["gold"], 8: "#B5764A", 7: "#C98F5E", 18: c["cream"],
         34: c["red"], 63: wood, 42: c["dred"], 67: c["pine"],
         33: c["white"], 55: c["dgold"], 20: c["dgold"], 23: c["pine"], 85: c["red"], 39: c["white"], 24: c["dgold"],
         74: c["gold"], 57: c["gold"], 76: c["gold"], 58: c["gold"], 65: c["gold"], 70: c["gold"], 84: c["gold"], 46: c["gold"],
         83: c["red"], 51: c["gold"], 50: wood, 37: c["white"], 17: "#6F4A30", 38: c["wood"], 22: c["pine"],
         5: c["dred"], 56: c["pine"], 69: c["lpine"], 43: c["pine"], 82: c["pine"], 59: c["lpine"], 62: c["red"], 44: c["pine"],
         73: c["lpine"], 72: c["pine"], 66: c["spruce"], 79: c["lpine"], 80: c["pine"], 60: wood, 81: c["pine"],
         13: "#C9B8A0", 35: c["lpine"], 26: "#CFE6F4", 10: "#A9ADB5", 3: "#F3E3D0", 75: c["white"], 78: c["white"], 52: c["white"]}
    m.update(greedy(lab, by_n, [32, 28, 47, 48, 30, 61, 36, 71, 21, 27, 77, 31, 64, 54, 53], [c["white"], c["red"], c["pine"], c["gold"]]))
    m.update(greedy(lab, by_n, [40, 45, 19, 25, 16], [c["pine"], c["lpine"]]))
    return "Squirrel's Christmas mug home - cốc đỏ Noel phủ tuyết, cửa xanh thông, vòng nguyệt quế, sóc nâu + chim ngực đỏ, cành ô rô", m


ART = {"1830030001": penguin, "1830040001": sleigh, "1830010001": sleepy, "1830080001": santacat, "1810070001": cabin, "1810090001": mugcottage}
OUTSIDE = {"1810070001": "#F4E1CB", "1810090001": "#F4E1CB"}

if __name__ == "__main__":
    art = sys.argv[1]
    _, lab, regs = ac.regions(art)
    by_n = {r["n"]: r for r in regs}
    name, m = ART[art](lab, by_n)
    out = {"name": name, "regions": {str(k): v for k, v in sorted(m.items())}}
    if art in OUTSIDE:
        out["outside"] = OUTSIDE[art]
    (HERE / "colorways" / f"{art}.map.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    big = [r["n"] for r in regs if r.get("area", 9999) >= 350 and r["n"] not in m]
    print(art, len(m), "vùng đã chấm; chưa chấm ≥350px:", big)
