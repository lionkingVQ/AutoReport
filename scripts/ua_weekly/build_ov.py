#!/usr/bin/env python3
"""Tầng SỐ của tab Overview — GHÉP tự nhiên + trả phí trên CÙNG một lát.

Mỗi lát vẫn là 1 sản phẩm x 1 store x 1 thị trường như hai tab kia. Khác ở chỗ: tab ASO
nhìn nửa tự nhiên, tab Paid nhìn nửa trả phí, tab này nhìn TỔNG và tỷ lệ giữa hai nửa —
thứ mà không tab nào trả lời được: lát này tuần rồi kiếm được bao nhiêu user, bao nhiêu
phần là mua, tốn bao nhiêu tiền cho mỗi user, và hai bên đang cộng hưởng hay lấn nhau.

CẤU TRÚC KHOÁ CỨNG (nội dung tuần nằm ở week-notes, đừng sửa file này cho một tuần):

  0. CHỈ DÙNG SỐ PULL TRỰC TIẾP (Leader MKT chốt 23/08/2026): cửa hàng + các kênh quảng
     cáo. KHÔNG đọc sổ nội bộ (Business Metrics) vào tab này.

     Vì sao số của tab này KHÔNG bằng "User tổng" của sổ nội bộ — đã đo 22/08/2026, ghi lại
     để khỏi kiểm lại: sổ lấy `User tổng = New User + Returning User`, trong đó `New User`
     bằng đúng cột `Daily User Installs` của Play (đối chiếu từng ngày, 4 thị trường, lệch
     dưới 0,5%) còn `Returning User` là người **cài lại** — cột này KHÔNG có trong đường xuất
     tự động của Play (kho báo cáo chỉ có lượt cài theo thiết bị / theo người dùng / số sự
     kiện cài; nhóm `acquisition/*` của kho đã dừng từ 2019). Báo cáo này không dùng hai số
     đó, nên số tổng ở đây là **lượt cài mới đo từ cửa hàng**, thấp hơn tổng của sổ.

  1. HAI STORE ĐI HAI HƯỚNG NGƯỢC NHAU, vì nguồn số của chúng khác nhau về bản chất:
       Android : Play cho TỔNG (lượt cài trên THIẾT BỊ, đã gồm quảng cáo) → phần tự nhiên
                 phải TRỪ RA:  tự nhiên = tổng − lượt cài các kênh tự báo.
                 Phải là cột đếm theo THIẾT BỊ: các kênh quảng cáo đếm mỗi lượt cài trên một
                 thiết bị, nên phép trừ chỉ đúng đơn vị khi mẫu số cũng đếm theo thiết bị.
                 Cột đếm theo tài khoản Google nhỏ hơn (dồn nhiều máy của một người) và làm
                 phần mua vượt tổng.
       iOS     : Apple cho TỰ NHIÊN trực tiếp (bản pull qua API chỉ gồm bốn nguồn của cửa
                 hàng, quảng cáo Apple đã nằm ngoài) → tổng phải CỘNG VÀO:
                               tổng = tự nhiên + lượt cài các kênh tự báo.
     Trừ tiếp trên số của Apple là TRỪ HAI LẦN — đã có tiền lệ ra số ÂM ở thị trường chi
     quảng cáo nhiều (knowledge-base/methodology/asc-data-methodology.md §1.1: bản pull qua
     API đã ở mức organic, "trừ ASA khỏi API = double-removal"). Leader MKT xác nhận lại
     22/08/2026.

  2. Vì vậy `organic_kind` khác nhau theo store: iOS = "measured" (đo trực tiếp), Android =
     "residual" (số dư). Số dư không phải số đo: mỗi kênh đếm theo cửa sổ quy công của riêng
     nó nên có thể nhận công phần cửa hàng ghi cho tìm kiếm tự nhiên → số dư ra âm thì để
     TRỐNG kèm cờ. Chỉ Android mới có chuyện đó.

     Giới hạn đã biết của số Apple: lượt cài do quảng cáo của kênh KHÁC Apple (mạng xã hội,
     tìm kiếm ngoài) được Apple xếp vào nguồn "giới thiệu từ app/web", tức vẫn nằm trong
     phần tự nhiên. Cộng lượt cài các kênh đó vào để ra tổng thì phần chồng lấn bị đếm hai
     lần. Đây là đánh đổi có chủ ý: Apple không tách được, còn trừ ra thì rơi vào bẫy
     trừ-hai-lần ở trên. Caveat này in trên trang.

  3. KỲ NÀO KHÔNG ĐO ĐƯỢC PHẦN TỰ NHIÊN THÌ KHÔNG CÓ "USER TỔNG" CỦA KỲ ĐÓ (trả None).
     Đây là chỗ dễ ra số sai nhất: báo cáo phân tích của Apple mở từ tháng 7/2026 nên
     tuần cùng kỳ năm trước KHÔNG có số tự nhiên. Lấy 0 làm số tự nhiên rồi cộng lượt
     cài quảng cáo vào sẽ ra một "tổng" trông hợp lý, phần tự nhiên bằng 0, và mọi so
     sánh cùng kỳ thành rác. Thà để trống.

  4. Tiền trong tab này quy về MỘT đơn vị (đơn vị của khai báo tỷ giá trong week-notes) —
     không có cách nào khác để ra "chi phí trên mỗi user tổng" khi một lát chạy hai kênh
     khác đơn vị. Tab Paid vẫn giữ tiền gốc từng kênh, luật đó không đổi.

  5. Cộng hưởng / lấn nhau chỉ RA CỜ + phép thử, KHÔNG phán. Một tuần chênh lệch là tương
     quan, không phải nhân quả.

Chạy:
    python scripts/ua_weekly/build_ov.py --week 2026-W32
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
from collections import defaultdict
from datetime import date as _date
from pathlib import Path

import product  # noqa: E402
from common import (REPORT_DIR, market_list, market_of, market_pool_meta,
                    resolve_market_pool, markets as core_markets,
                    name_order, product_codes, trend_days, utf8_stdout)
import manifest
from notes import load as load_notes
from period import Period
from period import iso_week as iso

utf8_stdout()

PERIODS = ("cur", "pop", "yoy")

# Ngưỡng gắn cờ — IN THẲNG lên báo cáo, người đọc thấy cờ là biết vì sao có cờ.
TH_TOTAL_MOVE = 20.0     # % User tổng đổi so liền kỳ
TH_SPLIT_MOVE = 10.0     # % phần mua / phần tự nhiên đổi ngược chiều nhau
TH_COST_UP = 15.0        # % chi phí trên mỗi user tổng tăng
TH_SHARE_HIGH = 60.0     # % tỷ trọng phần mua
TH_SHARE_UP = 5.0        # điểm phần trăm tỷ trọng phần mua tăng
# Sàn quy mô: thị trường nhỏ đổi vài chục lượt là vượt mọi ngưỡng phần trăm. Không có sàn
# thì một phần ba số lát bị gắn cờ và cờ mất nghĩa.
TH_MIN_USERS = 100.0
TH_SHARE_STATE = 75.0    # % phần mua — mức tuyệt đối đủ để gắn cờ dù tuần này không tăng
TH_YOY_DROP = 30.0       # % User tổng tụt so cùng kỳ năm trước

VND = ("VND", "₫")


def d_pct(cur, base):
    if base in (None, 0) or cur is None:
        return None
    return (cur - base) / base * 100


def r1(v):
    return None if v is None else round(v, 1)


# ── Android: lượt cài NGƯỜI DÙNG của Play theo thị trường ───────────────────
def play_user_installs(folder: Path, rec=None, code=None):
    """{(thị trường, ngày): lượt cài trên THIẾT BỊ} của CHÍNH app đang xét.

    Ba cột của Play đều tên "lượt cài" nhưng đếm ba thứ khác nhau, chọn sai là hỏng phép trừ:
      · Daily Device Installs — mỗi THIẾT BỊ cài lần đầu tính một. ĐÂY LÀ CỘT DÙNG, vì các
        kênh quảng cáo cũng đếm theo thiết bị → hai bên cùng đơn vị mới trừ được nhau.
      · Daily User Installs   — dồn về một TÀI KHOẢN Google nên nhỏ hơn; lấy cột này làm tổng
        thì phần mua vượt tổng và số dư ra âm (22/08/2026, lát Nhật: kênh khai 1.453, cột
        tài khoản 1.105, cột thiết bị 1.471). Cột này bằng đúng "New User" của sổ nội bộ.
      · Install events        — đếm cả lần cài lại trên cùng thiết bị, phồng ~1,6 lần.

    Cũng khác lượt tải của trang gian hàng (tab ASO dùng): cái đó là số của PHỄU gian hàng,
    chỉ tính người đi qua trang, nhỏ hơn và khác nghĩa.
    """
    out = defaultdict(float)
    # Thứ tự đọc từ TÊN file, không từ giờ sửa file (`git pull` đặt lại giờ sửa).
    for p in name_order(glob.glob(str(folder / "PlayGCS_Installs_byCountry_Daily_*.csv"))):
        nrow, lo, hi = 0, None, None
        with open(p, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("Date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                nrow += 1
                lo = d if lo is None else min(lo, d)
                hi = d if hi is None else max(hi, d)
                mkt = market_of(r.get("Country") or r.get("Country / region"))
                try:
                    v = float(r.get("Daily Device Installs") or 0)
                except ValueError:
                    v = 0.0
                out[(mkt, d)] += v
        if rec:
            rec.add(p, "play_gcs_install", rows=nrow, dmin=lo, dmax=hi, product=code)
    return out


def android_totals(P: Period, rec=None):
    """Tổng theo kỳ / theo tuần / số ngày có bản ghi, cho mọi lát Android."""
    per = defaultdict(lambda: defaultdict(float))   # (prod, mkt) -> {kỳ: tổng}
    trend = defaultdict(float)                      # (prod, mkt, tuần) -> tổng
    days = defaultdict(set)                         # (prod, mkt, kỳ) -> ngày
    wdays = defaultdict(set)                        # (prod, mkt, tuần) -> ngày
    have = set()
    for code in product_codes():
        folder = product.raw_dir("UA", "ASO", "Play Console", "GCS", code=code)
        if not folder.exists():
            continue
        series = play_user_installs(folder, rec=rec, code=code)
        if not series:
            continue
        have.add(code)
        for (mkt, ds), v in series.items():
            d = _date.fromisoformat(ds)
            p = P.of(d)
            if p:
                per[(code, mkt)][p] += v
                days[(code, mkt, p)].add(ds)
            if P.trend_from <= d <= P.cur[1]:
                trend[(code, mkt, iso(d))] += v
                wdays[(code, mkt, iso(d))].add(ds)
    return per, trend, days, wdays, have


def build(P: Period, nt: dict, week_dir: Path, rec=None) -> dict:
    # Ghim danh sách thị trường có dòng riêng của kỳ TRƯỚC khi đọc dữ liệu: mọi phép gộp
    # "Other" phía dưới đều đi qua `market_of()` và phải dùng cùng một danh sách.
    resolve_market_pool(P)
    aso = json.loads((week_dir / "aso_slices.json").read_text(encoding="utf-8"))
    paid = json.loads((week_dir / "paid_slices.json").read_text(encoding="utf-8"))
    A, PD = aso["slices"], paid["slices"]
    fx = {p: (paid.get("_fx") or {}).get(p) for p in PERIODS}
    fx_weeks = paid.get("_fx_weeks") or {}
    adr_per, adr_trend, adr_days, adr_wdays, adr_have = android_totals(P, rec=rec)
    weeks = (aso.get("meta") or {}).get("weeks") or []

    def to_one_currency(v, cur_code, rate):
        """Quy về một đơn vị để cộng được. Thiếu tỷ giá thì TRẢ None, không đoán."""
        if v is None:
            return None
        if (cur_code or "").upper() in VND:
            return v
        return None if not rate else v * rate

    out = {}
    core_set = set(core_markets()) | {"Other"}
    for code in product_codes():
        for plat in ("iOS", "Android"):
            for mkt in market_list():
                key = f"{code}|{plat}|{mkt}"
                sl_a, sl_p = A.get(key) or {}, PD.get(key) or {}
                a_ok = sl_a.get("state") == "ok"
                p_ok = sl_p.get("state") == "ok"
                chans = (sl_p.get("channels") or []) if p_ok else []
                a_days = sl_a.get("days") or {}

                # ── nửa trả phí: lượt cài + chi của MỌI kênh trên lát này ──────
                ads = {p: 0.0 for p in PERIODS}
                ads_seen = {p: False for p in PERIODS}
                spend = {p: 0.0 for p in PERIODS}
                spend_full = {p: True for p in PERIODS}
                ch_rows = []
                for c in chans:
                    row = {"channel": c["channel"], "currency": c.get("currency"),
                           "days": c.get("days") or {}, "install": {}, "spend": {}}
                    for p in PERIODS:
                        cell = c.get(p) or {}
                        inst = cell.get("install")
                        row["install"][p] = inst
                        if inst is not None:
                            ads[p] += inst
                            ads_seen[p] = True
                        sv = to_one_currency(cell.get("spend"), c.get("currency"), fx.get(p))
                        row["spend"][p] = r1(sv)
                        if sv is None and cell.get("spend"):
                            spend_full[p] = False
                        else:
                            spend[p] += (sv or 0.0)
                    ch_rows.append(row)

                # ── mẫu số: sổ nội bộ trước, cửa hàng sau (xem §0) ─────────────
                warn, gaps = [], []
                total = {p: None for p in PERIODS}
                basis, tot_days = None, {}
                if plat == "Android":
                    if code in adr_have:
                        basis = "play_user_installs"
                        tot_days = {p: len(adr_days.get((code, mkt, p), ())) for p in PERIODS}
                        for p in PERIODS:
                            if tot_days.get(p):
                                total[p] = adr_per[(code, mkt)][p]
                    elif a_ok:
                        basis = "store_listing_acq"
                        tot_days = a_days
                        for p in PERIODS:
                            if a_days.get(p):
                                total[p] = sl_a["funnel"][p]["inst"] or 0.0
                        warn.append("Chưa có bản ghi lượt cài người dùng của Play cho app này nên "
                                    "tổng đang lấy theo lượt tải của trang gian hàng — nhỏ hơn "
                                    "tổng thật vì bỏ qua lượt cài không đi qua trang.")
                elif a_ok:
                    # Apple báo TỰ NHIÊN trực tiếp → cộng lượt cài của MỌI kênh vào mới
                    # thành tổng. Không trừ gì khỏi số của Apple (xem §1).
                    # (nhánh này chỉ chạy khi lát KHÔNG có sổ nội bộ)
                    basis = "asc_organic_plus_ads"
                    tot_days = a_days
                    for p in PERIODS:
                        if a_days.get(p):
                            total[p] = (sl_a["funnel"][p]["inst"] or 0.0) + ads[p]
                elif ads_seen["cur"]:
                    gaps.append("Có chi quảng cáo trên store này nhưng CHƯA đo được phần tự nhiên "
                                "(báo cáo phân tích của Apple chưa phủ tuần này) — không tính được "
                                "User tổng, và KHÔNG lấy số của store khác thay.")

                measured = basis == "asc_organic_plus_ads"

                if basis is None or total["cur"] is None:
                    # Thị trường ngoài danh sách core mà không có số thì KHÔNG sinh khoá: ô
                    # chọn của trang gộp khoá từ cả ba file, nên rải "chưa có số" cho mọi
                    # thị trường mới sẽ nhồi hàng chục dòng rỗng vào bộ chọn (đo bản dựng
                    # đầu: 48 → 132 ô rỗng). Core vẫn giữ ô rỗng vì người đọc chờ thấy nó.
                    if mkt in core_set:
                        out[key] = {"state": "nodata", "gaps": gaps,
                                    "note": gaps[0] if gaps
                                    else "Lát này chưa có số ở cả hai nửa."}
                    continue

                # ── nửa tự nhiên = số DƯ (xem §2) ─────────────────────────────
                organic, neg = {}, False
                for p in PERIODS:
                    if total[p] is None:
                        organic[p] = None
                        continue
                    if measured:
                        organic[p] = sl_a["funnel"][p]["inst"] or 0.0
                        continue
                    v = total[p] - ads[p]
                    if v < 0:
                        # Số dư âm nghĩa là PHÉP ĐO không dùng được ở lát này, không phải
                        # "tự nhiên bằng 0". Trả 0 sẽ làm mọi ô chênh lệch của dòng tự nhiên
                        # ra số (0% liền kỳ, −100% cùng kỳ) — người đọc tưởng tự nhiên sụp,
                        # trong khi thực ra không đọc được. Trả None để cả dòng để trống.
                        neg = True
                        organic[p] = None
                        continue
                    organic[p] = v
                if neg:
                    warn.append("Lượt cài các kênh quảng cáo tự báo VƯỢT số của cửa hàng nên phần tự "
                                "nhiên của lát này KHÔNG ĐỌC ĐƯỢC (để trống, không phải bằng 0). "
                                "Nguyên nhân đã kiểm: thị trường của chiến dịch "
                                "lấy từ quy ước đặt tên chiến dịch, còn thị trường của cửa hàng lấy "
                                "từ nước của tài khoản người dùng — hai cách gán khác nhau nên một "
                                "chiến dịch nhắm thị trường này có thể mang về người dùng mà cửa "
                                "hàng ghi ở thị trường khác. Cộng thêm: cửa sổ quy công của kênh dài "
                                "hơn, kênh đếm cả người cài lại còn cửa hàng chỉ đếm người mới, và "
                                "một lượt cài có thể được hai kênh cùng nhận công. Đọc phần mua ở "
                                "đây như TRẦN TRÊN, không phải số đúng.")
                if any(total[p] is None for p in ("pop", "yoy")):
                    miss = [n for p, n in (("pop", "liền kỳ"), ("yoy", "cùng kỳ năm trước"))
                            if total[p] is None]
                    gaps.append("Không có số tự nhiên cho kỳ " + " và ".join(miss)
                                + " nên kỳ đó không có User tổng để so — ô so sánh để trống, "
                                  "KHÔNG lấy 0 làm số tự nhiên.")

                share = {p: (None if not total[p] else ads[p] / total[p] * 100) for p in PERIODS}
                cpi = {p: (spend[p] / ads[p] if ads[p] else None) for p in PERIODS}
                cpu = {p: (spend[p] / total[p] if total[p] else None) for p in PERIODS}

                # ── chuỗi 8 tuần ──────────────────────────────────────────────
                tr = []
                a_tr = {x["w"]: x for x in (sl_a.get("trend") or [])} if a_ok else {}
                p_tr = {x["w"]: x for x in (sl_p.get("trend") or [])} if p_ok else {}
                def _org_ios(ww):
                    """Tự nhiên iOS của một tuần; None = tuần đó CHƯA ĐO (cả ba tầng phễu 0)."""
                    cell = a_tr.get(ww) or {}
                    seen = any((cell.get(k) or 0) > 0 for k in ("inst", "ppv", "impr"))
                    return (cell.get("inst") or 0.0) if seen else None

                for w in weeks:
                    ads_w, spend_w = 0.0, 0.0
                    for ch, v in ((p_tr.get(w) or {}).get("byChannel") or {}).items():
                        ads_w += v.get("install") or 0.0
                        cur_code = next((c.get("currency") for c in chans
                                         if c["channel"] == ch), None)
                        sv = to_one_currency(v.get("spend"), cur_code,
                                             fx_weeks.get(w) or fx.get("cur"))
                        spend_w += sv or 0.0
                    if measured:
                        org_w = _org_ios(w)
                        tot_w = None if org_w is None else org_w + ads_w
                        clamp = False
                    else:
                        tot_w = (adr_trend.get((code, mkt, w))
                                 if adr_wdays.get((code, mkt, w)) else None)
                        if tot_w is None and a_ok:
                            tot_w = _org_ios(w)
                        org_w = None if tot_w is None else (tot_w - ads_w)
                        clamp = org_w is not None and org_w < 0
                    tr.append({"w": w, "total": r1(tot_w), "ads": r1(ads_w),
                               "organic": None if org_w is None else r1(max(org_w, 0.0)),
                               "clamp": clamp, "spend": r1(spend_w)})

                # ── cộng hưởng hay lấn nhau: chỉ ra cờ + phép thử ──────────────
                quad = None
                d_ads = d_pct(ads["cur"], ads["pop"])
                d_org = d_pct(organic["cur"], organic["pop"])
                if d_ads is not None and d_org is not None and ads["cur"] > 0:
                    if d_ads >= TH_SPLIT_MOVE and d_org <= -TH_SPLIT_MOVE:
                        q = "nghi_lan"
                    elif d_ads >= TH_SPLIT_MOVE and d_org >= TH_SPLIT_MOVE:
                        q = "cong_huong"
                    elif d_ads <= -TH_SPLIT_MOVE and d_org >= TH_SPLIT_MOVE:
                        q = "tu_nhien_bu"
                    elif d_ads <= -TH_SPLIT_MOVE and d_org <= -TH_SPLIT_MOVE:
                        q = "cung_giam"
                    elif abs(d_ads) >= TH_SPLIT_MOVE or abs(d_org) >= TH_SPLIT_MOVE:
                        # MỘT nửa dịch mạnh, nửa kia đứng yên. Cổng AND cũ dồn cả nhóm này
                        # vào "chưa thành hình" và in "hai nửa dịch chưa đủ mạnh để nói lên
                        # điều gì" ngay cạnh những con số như +320,8% — kỳ 01–07/08/2026 có
                        # 16/32 lát như vậy, trong đó MA|Android|JP (+6,6% mua / −51,7% tự
                        # nhiên) là mẫu lấn nhau sách giáo khoa bị dập chỉ vì nửa mua không
                        # vượt +10%. Nhóm này có tên riêng và vẫn được đi kiểm.
                        q = "mot_nua"
                    else:
                        q = "khong_ro"
                    # Mức phần trăm của nửa tự nhiên tính trên nền rất nhỏ (lát gần như
                    # mua hết) thì con số nhảy vô nghĩa: 78 → 18 ra −77% nhưng cả hai đều
                    # nằm trong sai số quy công của kênh. Vẫn hiện ô, nhưng đánh dấu.
                    small = min(organic["cur"], organic["pop"]) < TH_MIN_USERS
                    quad = {"code": q, "d_ads": round(d_ads, 1), "d_org": round(d_org, 1),
                            "small_base": small,
                            "org_cur": r1(organic["cur"]), "org_pop": r1(organic["pop"])}

                # ── cờ: mỗi cờ mang NGƯỠNG của chính nó ───────────────────────
                flags = []
                big = (total["pop"] is not None
                       and min(total["cur"], total["pop"]) >= TH_MIN_USERS)
                dt = d_pct(total["cur"], total["pop"])
                if big and dt is not None and abs(dt) >= TH_TOTAL_MOVE:
                    flags.append({"code": "tong_dich", "level": "bad" if dt < 0 else "warn",
                                  "text": f"User tổng đổi {dt:+.1f}% so liền kỳ".replace(".", ","),
                                  "th": f"ngưỡng ±{TH_TOTAL_MOVE:.0f}%"})
                if big and quad and quad["code"] == "nghi_lan" and not quad["small_base"]:
                    flags.append({"code": "nghi_lan", "level": "warn",
                                  "text": (f"phần mua {quad['d_ads']:+.1f}% nhưng phần tự nhiên "
                                           f"{quad['d_org']:+.1f}%").replace(".", ","),
                                  "th": f"cả hai vượt ±{TH_SPLIT_MOVE:.0f}% và ngược chiều"})
                dc = d_pct(cpu["cur"], cpu["pop"])
                if big and dc is not None and dc >= TH_COST_UP:
                    flags.append({"code": "chi_phi_len", "level": "warn",
                                  "text": f"chi phí mỗi user tổng {dc:+.1f}%".replace(".", ","),
                                  "th": f"ngưỡng +{TH_COST_UP:.0f}%"})
                if big and share["cur"] is not None and share["pop"] is not None \
                        and share["cur"] >= TH_SHARE_HIGH \
                        and (share["cur"] - share["pop"]) >= TH_SHARE_UP:
                    flags.append({"code": "phu_thuoc_mua", "level": "warn",
                                  "text": (f"phần mua chiếm {share['cur']:.0f}% và tăng "
                                           f"{share['cur'] - share['pop']:+.1f} điểm").replace(".", ","),
                                  "th": (f"ngưỡng ≥{TH_SHARE_HIGH:.0f}% và tăng "
                                         f"≥{TH_SHARE_UP:.0f} điểm")})
                # TRẠNG THÁI, không chỉ CHUYỂN TRẠNG THÁI. Cờ phụ-thuộc-mua ở trên chỉ nổ
                # ở tuần phần mua tăng thêm ≥5 điểm, nên lát đã trượt tới mức phụ thuộc cực
                # đoan rồi thì vĩnh viễn im lặng (MA|Android|JP: phần mua 99,0% mà flags rỗng).
                if (big and share["cur"] is not None
                        and share["cur"] >= TH_SHARE_STATE
                        and not any(f["code"] == "phu_thuoc_mua" for f in flags)):
                    flags.append({"code": "phu_thuoc_mua", "level": "warn",
                                  "text": f"phần mua đang chiếm {share['cur']:.0f}% user của lát",
                                  "th": f"mức tuyệt đối ≥{TH_SHARE_STATE:.0f}%"})
                # SO CÙNG KỲ cũng phải ra cờ. Cả bốn luật trên đều dựng trên liền kỳ, nên một
                # lát nhích nhẹ so tuần trước được sơn "ổn" trong khi so cùng kỳ mất một nửa:
                # kỳ 01–07/08/2026 có 36/175 lát như vậy, sâu nhất −66,1% (MA|Android|Other
                # 2.725 → 925 user).
                dty = d_pct(total["cur"], total["yoy"]) if total.get("yoy") else None
                big_y = (total.get("yoy") is not None
                         and min(total["cur"], total["yoy"]) >= TH_MIN_USERS)
                if big_y and dty is not None and dty <= -TH_YOY_DROP:
                    flags.append({"code": "hut_dai_han", "level": "warn",
                                  "text": f"User tổng {dty:+.1f}% so cùng kỳ năm trước".replace(".", ","),
                                  "th": f"ngưỡng ≤ −{TH_YOY_DROP:.0f}% so cùng kỳ"})
                if neg:
                    flags.append({"code": "tu_bao_vuot", "level": "bad",
                                  "text": "kênh tự báo vượt số cửa hàng — phần tự nhiên không đọc được",
                                  "th": "số dư ra âm"})
                # Bản pull của kênh có thể ngắn hơn tuần báo cáo. Thiếu ngày ở phần mua thì
                # SỐ DƯ tự nhiên phồng lên đúng bằng phần thiếu — phải nói ra, vì nhìn bảng
                # không thấy được.
                short_ch = [(c["channel"], (c.get("days") or {}).get("cur"))
                            for c in ch_rows
                            if (c.get("days") or {}).get("cur") is not None
                            and tot_days.get("cur")
                            and (c["days"]["cur"] or 0) < tot_days["cur"]]
                if short_ch:
                    warn.append("Bản pull của " + ", ".join(
                        f"{n} ({d}/{tot_days['cur']} ngày)" for n, d in short_ch)
                        + " ngắn hơn tuần báo cáo, nên phần mua thiếu đúng số ngày đó và phần "
                          "tự nhiên (số dư) cao hơn thực tế.")
                if not spend_full["cur"]:
                    warn.append("Có kênh chưa quy đổi được về một đơn vị tiền (thiếu tỷ giá của kỳ) "
                                "nên ô chi phí chỉ cộng phần quy đổi được.")

                # iOS: KHÔNG trừ kênh ngoài Apple khỏi số của Apple. Thay vào đó đối
                # chiếu: các kênh đó tự khai bao nhiêu, so với chính hai nguồn "giới thiệu
                # từ app / từ web" mà Apple xếp lượt cài của chúng vào. Hai số gần nhau =
                # số của Apple đang phản ánh đúng phần đó; lệch xa = cần soi quy công.
                ios_ref = None
                if plat == "iOS" and a_ok:
                    REF = ("AppReferrer", "WebReferrer")
                    ref = sum((s.get("cur") or {}).get("inst") or 0.0
                              for s in (sl_a.get("sources") or [])
                              if s.get("source") in REF)
                    non_apple = sum((c.get(  # kênh KHÁC Apple, theo bản pull của kênh
                        "install") or {}).get("cur") or 0.0
                        for c in ch_rows
                        if not (c["channel"] or "").lower().startswith("apple"))
                    if ref or non_apple:
                        ios_ref = {"ref": r1(ref), "non_apple": r1(non_apple)}

                out[key] = {
                    "state": "ok",
                    "basis": basis,
                    "ios_ref": ios_ref,
                    "organic_kind": "measured" if measured else "residual",
                    "organic_unreadable": neg,
                    "total": {p: r1(total[p]) for p in PERIODS},
                    "ads": {p: r1(ads[p]) for p in PERIODS},
                    "ads_measured": ads_seen,
                    "organic": {p: r1(organic[p]) for p in PERIODS},
                    "share": {p: r1(share[p]) for p in PERIODS},
                    "spend": {p: r1(spend[p]) for p in PERIODS},
                    "cpi": {p: r1(cpi[p]) for p in PERIODS},
                    "cpu": {p: r1(cpu[p]) for p in PERIODS},
                    "channels": ch_rows,
                    "trend": tr,
                    "quad": quad,
                    "flags": flags,
                    "warn": warn,
                    "gaps": gaps,
                    "days": tot_days,
                }

    # Mức sản phẩm × store là mốc lành mạnh hơn mức thị trường: cách gán thị trường của
    # kênh và của cửa hàng khác nhau nên số dư ở một thị trường lẻ có thể âm trong khi
    # cộng cả sản phẩm thì không. Lát nào bị chặn ở 0 sẽ được dẫn về mốc này để đọc.
    prod_tot = {}
    for k, v in out.items():
        if v.get("state") != "ok":
            continue
        code, plat, _m = k.split("|")
        cell = prod_tot.setdefault(f"{code}|{plat}", {"total": 0.0, "ads": 0.0})
        cell["total"] += v["total"]["cur"] or 0.0
        cell["ads"] += v["ads"]["cur"] or 0.0
    for kk, cell in prod_tot.items():
        cell["share"] = r1(cell["ads"] / cell["total"] * 100) if cell["total"] else None
    for k, v in out.items():
        if v.get("state") != "ok" or not any(f["code"] == "tu_bao_vuot" for f in v["flags"]):
            continue
        code, plat, _m = k.split("|")
        cell = prod_tot.get(f"{code}|{plat}") or {}
        if cell.get("share") is not None:
            # dấu nghìn kiểu Việt: chỉ đổi TRÊN SỐ, không đổi trên cả câu
            n_tot = f"{cell['total']:,.0f}".replace(",", ".")
            n_ads = f"{cell['ads']:,.0f}".replace(",", ".")
            v["warn"].append(
                f"Cộng mọi thị trường của app này trên {plat}: cửa hàng {n_tot} user, kênh "
                f"tự báo {n_ads} — phần mua {cell['share']:.0f}%. Mốc đó không vượt 100%, nên "
                "chuyện vượt ở lát này là chuyện GÁN THỊ TRƯỜNG, không phải kênh báo sai "
                "toàn cục.")

    # ── CHI CHƯA CÓ MẪU SỐ TỰ NHIÊN ────────────────────────────────────────────
    # Lát nào có chi mà tab Overview không dựng được (cửa hàng chưa phát hành số cho app
    # đó) thì tiền ở đó biến khỏi mọi chỉ số ghép: không Paid Share, không chi phí mỗi
    # user, không khối cộng-hưởng/lấn-nhau. Đo kỳ 01–07/08/2026: 107.349.632 VND = 39,0%
    # tổng chi, toàn bộ ở iOS, riêng HA|iOS|VN đã 45,6 triệu. Câu "chưa đo được User tổng"
    # nằm trong từng lát đọc như độ trễ của tuần này; con số gộp mới cho thấy nó là lỗ
    # hổng cấu trúc. Tính ở đây (tầng dữ liệu) từ spine paid — nguồn ĐỘC LẬP với `out`.
    unpaired, spend_all, un_rows = 0.0, 0.0, []
    for k, v in (paid.get("slices") or {}).items():
        sp = 0.0
        for c in (v.get("channels") or []):
            sv = to_one_currency((c.get("cur") or {}).get("spend"), c.get("currency"), fx.get("cur"))
            sp += sv or 0.0
        if sp <= 0:
            continue
        spend_all += sp
        o = out.get(k)
        if not o or o.get("state") != "ok":
            unpaired += sp
            un_rows.append({"slice": k, "spend": r1(sp),
                            "why": "chưa có lát Overview" if not o else o.get("state")})
    un_rows.sort(key=lambda r: -(r["spend"] or 0))

    return {"_fx": fx, "_fx_weeks": fx_weeks, "_prod": prod_tot,
            "_unpaired_spend": {
                "spend": r1(unpaired), "spend_all": r1(spend_all),
                "pct": round(unpaired / spend_all * 100, 1) if spend_all else None,
                "n": len(un_rows), "top": un_rows[:6]},
            # Danh sách thị trường của kỳ đi kèm số, để báo cáo danh mục dùng ĐÚNG
            # danh sách này chứ không tự giải lại (hai bên lệch nhau là không ai thấy).
            "_markets": market_pool_meta(),
            "_trend_days": trend_days(P),
            "_th": {"total_move": TH_TOTAL_MOVE, "split_move": TH_SPLIT_MOVE,
                    "cost_up": TH_COST_UP, "share_high": TH_SHARE_HIGH,
                    "share_up": TH_SHARE_UP, "min_users": TH_MIN_USERS,
                    "share_state": TH_SHARE_STATE, "yoy_drop": TH_YOY_DROP},
            "_sources": list((nt.get("sources") or {}).get("overview") or []),
            "slices": out}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Tầng số của tab Overview trong báo cáo tuần UA")
    ap.add_argument("--week", default=None, help="tuần ISO, vd 2026-W32")
    ap.add_argument("--out", default=None, help="thư mục ghi payload")
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    nt = load_notes(P.label)
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    rec = manifest.Recorder("build_ov")
    res = build(P, nt, OUT, rec=rec)
    rec.write(OUT)
    # Sổ nguồn của chặng này chỉ liệt kê file thô CHÍNH NÓ đọc (bảng lượt cài theo thị
    # trường). Số của tab Overview còn thừa hưởng từ hai file lát kia — khai ở `inherits`
    # để bên đọc biết tập nguồn đầy đủ của kỳ là HỢP của ba sổ, không phải riêng sổ này.
    prov = rec.provenance()
    prov["inherits"] = ["aso_slices.json", "paid_slices.json"]
    res[manifest.PROV_KEY] = prov
    p = OUT / "ov_slices.json"
    p.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    ok = [k for k, v in res["slices"].items() if v.get("state") == "ok"]
    print(f"Ghi {p} | {len(ok)}/{len(res['slices'])} lát có số")
    for k in ok[:8]:
        v = res["slices"][k]
        sh = f"{v['share']['cur']:.0f}%" if v["share"]["cur"] is not None else "—"
        org = ("không đọc được" if v["organic"]["cur"] is None
               else f"{v['organic']['cur']:.0f}")
        print(f"  {k:22s} tổng {v['total']['cur']:>8.0f} · mua {v['ads']['cur']:>7.0f}"
              f" · tự nhiên {org:>14s} · phần mua {sh:>6s}"
              f" · cờ {len(v['flags'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
