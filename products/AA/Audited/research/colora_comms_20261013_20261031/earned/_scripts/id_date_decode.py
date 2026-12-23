#!/usr/bin/env python3
"""Doi ma bai -> thoi diem dang (UTC), dung khi trang cong khai khong hien ngay chinh xac.

  - TikTok: id >> 32 = giay Unix.
  - Instagram: shortcode (base64url) -> media id; (media_id >> 23) + 1314220021721 ms.
  - Reddit: khong doi duoc truc tiep (id base36 chi noi suy) -> dung trang thread (thuoc tinh created-timestamp / ts) hoac
    kho Arctic Shift (comments/ids, posts/ids).

Chay: python id_date_decode.py tiktok 7691545769190624542 | ig DfEnWX4z8Kz
Da doi chieu: IG DfEnWX4z8Kz -> 2026-10-29T08:48:43Z (khop nhan '4d' tren trang va bai Verge 29/10);
              TikTok 7691545769190624542 -> 2026-10-01T04:05:52Z.
"""
from __future__ import annotations

import datetime as dt
import sys

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def tiktok(i: str) -> dt.datetime:
    return dt.datetime.fromtimestamp(int(i) >> 32, dt.timezone.utc)


def instagram(sc: str) -> dt.datetime:
    n = 0
    for ch in sc:
        n = n * 64 + ALPHABET.index(ch)
    return dt.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, dt.timezone.utc)


if __name__ == "__main__":
    kind, val = sys.argv[1], sys.argv[2]
    print((tiktok if kind == "tiktok" else instagram)(val).isoformat())
