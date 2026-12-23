#!/usr/bin/env python3
"""Chấm tay bộ màu Giáng sinh (04/11/2026) cho 4 tranh playable bản xmas → colorways/<mã>.map.json.
Vùng "sọc" (gậy kẹo, nan hoa) tô xen kẽ 2 màu bằng cách tô 2 màu đồ thị kề nhau (không để 2 sọc liền kề cùng màu).
Dùng: python _src/author_xmas.py <mã tranh>   rồi   python _src/author_colorway.py export <mã tranh>
"""
from __future__ import annotations

import json
import sys
from collections import deque
from pathlib import Path

import numpy as np

import author_colorway as ac

HERE = Path(__file__).resolve().parent
P = dict(red="#C8102E", dred="#A80F28", pine="#1F7A4D", lpine="#2F8F5B", spruce="#0F4C3A", gold="#F4C542", dgold="#E0B345",
         cream="#FFF4E0", white="#FFFFFF", rose="#E8636F", orange="#F08A4B", burg="#8B1E2D", ice="#9CC9E8", sky="#D3E8EE",
         wood="#B5764A", lwood="#D9A066", ginger="#D39A62", snow="#F4F8FB", silver="#D9DBE0", mint="#7FB77E", paper="#FFF8EC")


def adjacency(lab: np.ndarray, ids: list[int], grow: int = 9) -> dict[int, set[int]]:
    """Hai vùng 'kề' nếu cách nhau ≤ grow px (bề dày nét) → dùng cho tô xen kẽ."""
    adj = {i: set() for i in ids}
    for i in ids:
        m = lab == i
        d = m.copy()
        for _ in range(grow):
            e = d.copy()
            e[1:] |= d[:-1]; e[:-1] |= d[1:]; e[:, 1:] |= d[:, :-1]; e[:, :-1] |= d[:, 1:]
            d = e
        for j in ids:
            if j != i and (d & (lab == j)).any():
                adj[i].add(j); adj[j].add(i)
    return adj


def alt(lab, by_n, ns: list[int], a: str, b: str) -> dict[int, str]:
    ids = [by_n[n]["id"] for n in ns]
    adj = adjacency(lab, ids)
    id2n = {by_n[n]["id"]: n for n in ns}
    out: dict[int, str] = {}
    for s in ids:
        if id2n[s] in out:
            continue
        out[id2n[s]] = a
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if id2n[v] not in out:
                    out[id2n[v]] = b if out[id2n[u]] == a else a
                    q.append(v)
    return out


def greedy(lab, by_n, ns: list[int], cols: list[str]) -> dict[int, str]:
    """Tô đồ thị kề bằng ít màu nhất có thể (mảnh chăn vá: hai mảnh liền kề không trùng màu)."""
    ns = [n for n in ns if n in by_n]
    adj = adjacency(lab, [by_n[n]["id"] for n in ns])
    id2n = {by_n[n]["id"]: n for n in ns}
    out: dict[int, str] = {}
    for n in sorted(ns, key=lambda n: -len(adj[by_n[n]["id"]])):
        used = {out[id2n[v]] for v in adj[by_n[n]["id"]] if id2n[v] in out}
        out[n] = next((c for c in cols if c not in used), cols[0])
    return out


def gingerbread(lab, by_n):
    m = {2: P["ginger"], 4: P["red"], 3: P["paper"], 28: P["red"], 85: P["red"], 74: P["red"], 40: P["red"], 66: P["red"], 44: P["red"],
         10: P["paper"], 9: P["burg"], 6: P["snow"], 5: P["pine"], 17: P["dgold"], 8: P["lpine"], 7: P["lpine"], 11: P["red"], 12: P["gold"],
         34: P["gold"], 35: P["gold"], 29: P["gold"], 31: P["gold"], 21: P["red"], 60: P["paper"], 22: P["red"], 61: P["paper"]}
    drops = {16: "lpine", 14: "gold", 15: "cream", 25: "gold", 23: "lpine", 13: "cream", 18: "gold", 24: "cream", 26: "gold", 20: "lpine", 19: "gold"}
    m.update({n: P[c] for n, c in drops.items()})
    for ns in ([27, 38, 37, 53, 33, 36, 43, 32, 39, 30],
               [45, 55, 58, 59, 62, 51, 42, 68, 71, 76, 49, 81],
               [46, 54, 57, 56, 52, 41, 67, 64, 69, 75, 48, 80],
               [47, 73, 63, 84, 77, 78, 82, 72, 50, 79, 65, 70, 83]):
        m.update(alt(lab, by_n, ns, P["red"], P["paper"]))
    return "Gingerbread Christmas — nhà bánh gừng, mái đỏ Noel, kẹo gậy đỏ/kem, kẹo gôm xanh thông + vàng", m


def reindeer(lab, by_n):
    c = P
    m = {6: "#8B5A3C", 8: "#6F4A30", 2: "#C98F5E", 4: c["wood"], 3: "#C98F5E", 9: "#9C6238", 15: "#9C6238", 49: c["red"], 73: "#F4B8B8", 67: c["rose"],
         62: "#F2A7A7", 19: c["cream"], 31: c["cream"], 53: c["gold"],
         81: c["gold"], 85: c["dgold"], 56: c["gold"], 79: c["dgold"], 78: c["gold"],
         18: c["red"], 26: c["gold"], 27: c["dred"], 13: c["spruce"], 37: c["white"], 40: c["burg"], 33: c["dgold"],
         5: "#F5C6A5", 80: c["rose"], 68: "#F29A9A", 77: "#F29A9A", 12: "#F4D58D", 36: c["dgold"], 21: c["dgold"],
         11: c["white"], 17: c["red"], 47: c["white"], 7: c["pine"], 22: c["cream"], 52: c["gold"], 16: c["spruce"], 10: c["white"], 30: c["white"],
         46: c["red"], 14: c["pine"], 45: c["red"], 50: c["white"],
         41: c["red"], 32: c["dred"], 72: "#D63A4D", 70: "#D63A4D", 55: c["gold"], 75: c["gold"], 66: c["gold"], 61: c["gold"], 64: c["gold"], 83: c["dgold"],
         38: c["pine"], 39: c["spruce"], 69: c["gold"], 84: c["gold"],
         58: c["pine"], 59: c["lpine"], 74: c["spruce"], 54: c["gold"], 63: c["gold"], 65: c["cream"], 71: c["red"], 82: c["red"], 76: c["gold"]}
    txt = [25, 28, 35, 34, 44, 48, 24, 23, 57, 42, 51, 20, 29, 43, 60]
    cyc = [c["red"], c["pine"], c["gold"]]
    txt.sort(key=lambda n: by_n[n]["cx"])
    for i, n in enumerate(txt):
        m[n] = cyc[i % 3]
    return "Christmas reindeer ride — tuần lộc nâu + mũi đỏ, áo xanh thông, mũ đỏ viền kem, quà đỏ/xanh/vàng", m


def tree_room(lab, by_n):
    c = P
    m = {2: "#F5E1D3", 4: "#2E7D5B", 21: "#276B4E", 10: "#A85A47", 77: c["burg"], 67: "#C0674F",
         24: c["lwood"], 15: c["wood"], 12: c["cream"], 41: "#8B5A3C", 36: "#C98F5E", 45: "#8B5A3C", 74: "#C98F5E", 22: c["pine"], 16: c["red"], 65: c["lpine"],
         18: c["cream"], 31: c["cream"], 29: "#3C5AA6", 23: "#34498F", 37: "#DCEBF1", 34: "#DCEBF1", 93: c["white"], 108: c["white"], 99: c["white"], 55: c["wood"],
         79: c["gold"], 95: c["red"], 141: c["gold"],
         27: "#8B5A3C", 33: "#A8723F", 62: "#F2B6A0", 17: "#9C6238", 8: "#D9B38C", 30: c["red"], 57: c["dred"], 98: c["gold"],
         7: c["ice"], 32: "#7FB1D6", 59: "#7FB1D6", 125: "#9C6238", 81: c["red"],
         52: c["gold"], 48: c["pine"], 19: c["lpine"], 25: c["pine"], 11: c["lpine"], 14: c["pine"], 54: "#8B5A3C",
         5: "#B5232F", 13: c["cream"], 3: c["wood"],
         6: "#FFF8F0", 92: "#F2A7A7", 80: "#F2A7A7", 9: c["pine"], 152: c["cream"], 101: "#C98F5E", 51: c["cream"], 39: c["burg"], 94: c["white"],
         20: "#5A3A33", 44: c["orange"], 61: c["gold"], 69: "#8B5A3C", 35: c["lpine"], 26: c["cream"],
         46: c["red"], 68: c["white"], 88: c["pine"], 63: c["white"], 49: c["pine"], 105: c["gold"], 119: c["white"],
         47: "#9C6238", 38: "#8B5A3C", 64: c["pine"], 28: c["lpine"],
         111: c["gold"], 106: c["gold"], 66: c["pine"], 76: c["red"], 71: c["gold"], 91: c["dred"], 86: c["burg"], 96: c["dgold"],
         60: c["pine"], 42: c["lpine"], 43: c["gold"], 109: c["dgold"], 50: c["spruce"], 53: c["red"], 73: c["rose"], 87: c["red"], 84: c["dred"], 149: c["pine"], 151: c["spruce"],
         40: c["red"], 127: c["gold"], 129: c["lpine"], 122: c["dgold"], 103: c["pine"], 75: c["cream"], 120: c["gold"],
         102: c["wood"], 113: c["cream"],
         56: c["red"], 70: c["dred"], 58: c["gold"], 78: c["dgold"], 110: c["cream"], 117: c["pine"], 107: c["spruce"], 116: c["cream"], 72: c["gold"], 82: c["dred"]}
    bulbs = [133, 130, 123, 134, 137, 140, 138, 131, 139, 135, 132, 145, 142, 114, 100]
    bulbs = [n for n in bulbs if n in by_n]
    bulbs.sort(key=lambda n: by_n[n]["cx"])
    cyc = [c["red"], c["gold"], c["lpine"], c["ice"]]
    for i, n in enumerate(bulbs):
        m[n] = cyc[i % 4]
    orn = [124, 121, 112, 126, 144, 148, 143, 146, 154, 147, 115]
    for i, n in enumerate(orn):
        if n in by_n:
            m[n] = [c["red"], c["gold"], c["ice"], c["red"]][i % 4]
    m.update(alt(lab, by_n, [83, 89, 90, 97, 104, 85], "#A85A47", "#C0674F"))
    m.update(alt(lab, by_n, [150, 128, 118, 136, 153], c["red"], c["cream"]))
    return "Christmas tree room — phòng khách đêm Noel: cây thông xanh, lò sưởi gạch đỏ, tường xanh thông, quà đỏ/xanh/vàng", m


def reading_room(lab, by_n):
    c = P
    m = {7: "#3C5AA6", 8: "#34498F", 31: c["cream"], 71: c["cream"], 63: c["red"], 17: c["red"], 14: c["wood"],
         50: "#C98F5E", 79: c["red"], 52: c["cream"], 74: c["pine"], 114: c["lpine"], 78: c["pine"], 103: c["lpine"], 110: c["pine"],
         4: "#2E7D5B", 11: "#276B4E", 10: "#A85A47", 9: "#4A2E2A", 19: c["gold"], 36: c["orange"], 65: "#8B5A3C", 80: "#9C6238", 120: "#8B5A3C",
         40: "#9C6238", 34: "#8B5A3C", 13: c["lwood"], 69: c["cream"], 60: c["dgold"], 123: c["dgold"], 48: c["red"], 27: c["pine"], 89: c["red"],
         57: c["gold"], 43: c["pine"], 24: c["lpine"], 20: c["pine"], 37: c["lpine"], 22: c["pine"], 99: "#8B5A3C", 54: c["red"], 88: c["dred"], 94: c["dgold"],
         101: c["red"], 118: c["gold"], 113: c["ice"],
         26: "#C98F5E", 39: "#8B5A3C", 75: c["cream"], 119: c["wood"], 111: c["cream"],
         3: "#B5232F", 1: "#C98F5E", 21: "#E08A4B", 32: "#E9A15B",
         5: "#A8723F", 116: "#F2B6A0", 12: "#FFFAF2", 68: c["cream"], 85: c["cream"], 115: c["cream"], 102: c["red"], 62: c["red"], 106: c["pine"],
         16: c["burg"], 23: "#8F5E36", 33: "#A8723F", 105: "#F2B6A0", 109: "#F2B6A0",
         6: "#FFF8F0", 66: "#F2A7A7", 70: "#F2A7A7", 15: "#FFF8F0", 72: c["rose"], 42: "#FFF8F0", 51: "#FFF8F0",
         18: c["red"], 49: c["cream"], 92: c["rose"], 117: c["gold"], 81: c["dred"], 73: c["gold"],
         29: c["wood"], 67: "#8B5A3C", 25: c["wood"], 90: "#9C6238", 96: c["cream"], 28: c["red"], 124: "#6B3E26", 38: c["pine"],
         112: "#C98F5E", 86: "#8B5A3C", 97: "#C98F5E", 121: "#8B5A3C", 30: "#E8D5B7"}
    m.update(alt(lab, by_n, [55, 46, 41, 45, 93, 61, 84, 87, 108], "#C0674F", c["burg"]))
    m.update(greedy(lab, by_n, [82, 100, 58, 83, 95, 44, 35, 91, 107, 53, 77, 47, 98], [c["red"], c["pine"], c["cream"], c["gold"]]))
    m.update(alt(lab, by_n, [76, 104, 59, 122, 56, 64], "#8B5A3C", "#9C6238"))
    return "Cozy Christmas reading — gấu + thỏ đọc sách bên lò sưởi: tường xanh thông, thảm đỏ, chăn vá đỏ/xanh/kem/vàng", m


ART = {"1840200001": gingerbread, "1820040001": reindeer, "1840280001": tree_room, "1840270001": reading_room}
OUTSIDE = {"1840200001": "#DCEBF1", "1820040001": "#DCEBF1"}

if __name__ == "__main__":
    art = sys.argv[1]
    _, lab, regs = ac.regions(art)
    by_n = {r["n"]: r for r in regs}
    name, m = ART[art](lab, by_n)
    out = {"name": name, "regions": {str(k): v for k, v in sorted(m.items())}}
    if art in OUTSIDE:
        out["outside"] = OUTSIDE[art]
    (HERE / "colorways" / f"{art}.map.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(art, len(m), "vùng đã chấm")
