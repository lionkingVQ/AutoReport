#!/usr/bin/env python3
"""AA — đánh giá cửa hàng có nhắc tới việc huỷ / gia hạn không, và GA4 có sự kiện huỷ / gia hạn không (đọc file có sẵn trong repo, không gọi mạng).

1) Đọc đánh giá App Store (products/AA/Raw Data/Reviews/asc_reviews_AA_*.csv) và Google Play (products/AA/Raw Data/UA/ASO/Reviews/play_reviews_*.csv),
   khử trùng theo review_id, ghép tiêu đề + nội dung rồi đếm bài khớp từ khoá.
   - Mẫu rộng (giá, tiền, premium, đăng ký... — 37 bài) là MÃ TRÍCH từ phiên phân tích 19/10/2026: đó là bước lọc, rồi người phân tích đọc tay 37 bài và thấy không bài nào nói về huỷ.
   - Mẫu hẹp (chỉ từ khoá huỷ / gia hạn / hoàn tiền) là MÃ DỰNG LẠI ngày 28/10/2026 để thay bước đọc tay.
2) Đọc products/AA/product-info/event-tracking/AA_event_catalog_spec-vs-ga4_20261002.csv: năm sự kiện huỷ / gia hạn có trạng thái "chưa thấy từ 14/05/2026" và 0 lượt trong 09/2026.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_reviews_cancel_mentions.py

Số KB được kiểm (insights/subscription-renewal-cancel.md mục 5): "0 trên 288 đánh giá cửa hàng nhắc tới việc huỷ"; GA4 không ghi sự kiện huỷ hay gia hạn.
"""
import csv
import glob
import re
import sys
from pathlib import Path

from _kb_check import Checker, utf8

ROOT = Path(__file__).resolve().parents[3]
PRODUCT = "AA"
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
RAW = raw_dir(code=PRODUCT)
CATALOG = ROOT / "products" / PRODUCT / "product-info" / "event-tracking" / "AA_event_catalog_spec-vs-ga4_20261002.csv"
BROAD = re.compile(r"cancel|unsub|subscri|charg|refund|auto.?renew|renew|billed|billing|trial|scam|rip.?off|money|price|expens|pay|paid|premium|membership|"
                   r"hủy|huỷ|đăng ký|trừ tiền|tiền|cancelar|suscrip|cobr|dinero|assin|batal|langganan|bayar|abonnement|annul|kündig|abo\b", re.I)
NARROW = re.compile(r"cancel|unsub|auto.?renew|renew|refund|hủy|huỷ|cancelar|annul|kündig|batal|berhenti langganan|dar de baja|desuscrib|cancella|disdett", re.I)
EVENTS = ("subscription_cancelled", "subscription_renewed", "subscription_expired", "subscription_failed", "payment_cancel_scr_view")


def read_reviews():
    rows = {}
    for f in sorted(glob.glob(str(RAW / "Reviews" / f"asc_reviews_{PRODUCT}_*.csv"))):
        with open(f, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                rows[("iOS", r["review_id"])] = (r.get("tieu_de") or "") + " | " + (r.get("noi_dung") or "")
    for f in sorted(glob.glob(str(RAW / "UA" / "ASO" / "Reviews" / "play_reviews_*.csv"))):
        with open(f, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                rows[("Android", r["review_id"])] = (r.get("title") or "") + " | " + (r.get("text") or "")
    return rows


def main():
    utf8()
    rows = read_reviews()
    by_src = {s: sum(1 for k in rows if k[0] == s) for s in ("iOS", "Android")}
    broad = sum(1 for v in rows.values() if BROAD.search(v))
    narrow = sum(1 for v in rows.values() if NARROW.search(v))
    print(f"{len(rows)} đánh giá khác nhau {by_src}; khớp mẫu rộng {broad}; khớp mẫu hẹp (huỷ / gia hạn / hoàn tiền) {narrow}")

    ev = {}
    with open(CATALOG, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["event_name"] in EVENTS:
                ev[r["event_name"]] = r
    for name in EVENTS:
        r = ev.get(name)
        print(f"  {name:<26} trạng thái: {r['trang_thai_ga4'] if r else '(không có trong catalog)'}; lượt 09/2026: {r['luot_09_2026'] if r else '-'}")

    c = Checker("đánh giá cửa hàng và sự kiện GA4 về huỷ / gia hạn (insights/subscription-renewal-cancel.md §5)")
    k = "subscription-renewal-cancel.md §5"
    c.add(f"{k}: số đánh giá cửa hàng (App Store + Google Play)", len(rows), 288)
    c.add(f"{k}: trong đó App Store", by_src["iOS"], 69)
    c.add(f"{k}: trong đó Google Play", by_src["Android"], 219)
    c.add(f"{k}: đánh giá nhắc tới việc huỷ (mẫu hẹp)", narrow, 0)
    c.add(f"{k}: sự kiện huỷ / gia hạn khai trong catalog (năm sự kiện)", len(ev), 5)
    c.add(f"{k}: trong năm sự kiện, số sự kiện 'chưa thấy từ 14/05/2026'", sum(1 for r in ev.values() if r["trang_thai_ga4"] == "chưa thấy từ 14/05/2026"), 5)
    c.add(f"{k}: tổng lượt 09/2026 của năm sự kiện", sum(int(float(r["luot_09_2026"] or 0)) for r in ev.values()), 0)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
