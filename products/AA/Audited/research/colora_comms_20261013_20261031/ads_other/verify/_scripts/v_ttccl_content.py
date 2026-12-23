#!/usr/bin/env python3
"""VERIFY ads_other — TikTok CCL, ĐƯỜNG KHÁC: tìm theo NỘI DUNG (cụm tổng quát về app tô màu + các câu quảng cáo Colora đã biết) với query_type=1
(ô 'Advertiser name or keyword' của giao diện), cửa sổ nghiêm ngặt 13/10 00:00Z -> 31/10 23:59:59Z, region=all, ad_status=0.
Ghi chú đã đo: query_type=2 luôn trả 0 (không hợp lệ); API chỉ trả tối đa ~96 bản ghi/truy vấn (8 trang x 12) dù 'total' báo 5000.
Tên nhà QC KHÔNG được lưu ra tệp (có thể là tài khoản cá nhân): chỉ lưu mã băm ngắn + tiêu đề (chữ quảng cáo) + ngày; tên chỉ in ra màn hình để người kiểm đọc.
"""
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import ttccl_session as S  # noqa: E402

RAW = HERE.parent / "_raw" / "ttccl"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
SIGN = re.compile(r"colora(?!d)|didi\s?plum|ohuhu|getcolora|\baf\s?10\b|ume\s?labs|real artist|never ai|cozy pages|marker feel", re.I)
COLORISH = re.compile(r"colou?r|paint|draw|marker|coloring|colouring", re.I)
PHRASES = ["coloring app", "colouring app", "coloring book app", "adult coloring", "color by number", "colour by number", "digital coloring",
           "coloring game", "paint by number", "marker coloring", "relaxing coloring", "cozy coloring", "coloring community", "coloring therapy",
           "tap to fill", "alcohol markers", "Didi Plums", "didiplums", "Ohuhu",
           "Ever been scared to ruin a page you love?", "A new page every day by a real artist. Never AI.", "Cozy Pages, Real Marker Feel",
           "The calm kind of creative", "Ohuhu Palette Generator", "the social app for color lovers"]


def anon(n):
    return "adv_" + hashlib.sha1((n or "").encode("utf-8")).hexdigest()[:6]


def one_line(s, n):
    return (s or "")[:n].replace("\n", " ")


def main():
    s_win, e_win = S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)
    out = {"read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "content_qt1": {}}
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Colora")
        print("x-ccl-str:", bool(ses.headers), flush=True)
        for ph in PHRASES:
            recs, total, errs = ses.search_all("all", ph, s_win, e_win, ad_status=0, query_type="1", max_pages=8)
            sign = [r for r in recs if SIGN.search((r.get("name") or "") + " " + (r.get("title") or ""))]
            uniq = {}
            for r in recs:
                uniq.setdefault(r.get("name") or "", []).append(r)
            print(f"[{ph!r}] total={total} lay={len(recs)} nha_QC={len(uniq)} dau-hieu={len(sign)} loi={errs}", flush=True)
            for n, rs in list(uniq.items())[:200]:
                t = one_line(rs[0].get("title"), 110)
                if COLORISH.search(n + " " + t):
                    print("      ~", n, "|", len(rs), "ad |", t, flush=True)
            for r in sign[:20]:
                print("      SIGN>", r.get("name"), "|", one_line(r.get("title"), 140), flush=True)
            out["content_qt1"][ph] = {
                "total_reported": total, "n": len(recs), "errs": errs, "n_adv": len(uniq),
                "sign_hits": [{"adv": anon(r.get("name")), "title": (r.get("title") or "")[:140],
                               "first": S.day(r["first_shown_date"]), "last": S.day(r["last_shown_date"])} for r in sign[:30]]}
        ses.close()
    (RAW / "v_ttccl_content_qt1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
