"""Dựng tin báo cáo tuần dạng BẢNG (tách nhiều tin ≤ max_message_chars) từ data.py + targets.py.

Khối: 1) Kinh doanh (Bảng 1) · 2) Quảng cáo 4 kênh · 3) ASO hai store · 4) Social · 5) Đề xuất cải tiến · Lưu ý.
Mỗi bảng có cột: Thực đạt · MT (mục tiêu tuần) · %MT · Δ so tuần trước · Δ cùng kỳ tháng trước · Δ cùng kỳ năm trước.
Ô thiếu số ghi "—" (không bao giờ điền 0); Δ của tỉ lệ (%CR, CTR…) tính bằng điểm phần trăm (đp).
Kiểu bảng (`table_style` trong products/<MÃ>/product-info/chat-bot.json): "code" = khối ``` canh cột (mặc định, hiện đúng ở mọi nơi
có Markdown), "markdown" = bảng Markdown | … | (đẹp hơn nếu nơi nhận vẽ được bảng).
Đề xuất cải tiến là LUẬT máy (ngưỡng ở config/chat_bot.json → advice), mỗi đề xuất có căn cứ bằng số và mốc đánh giá ở báo cáo sau.
"""

from __future__ import annotations

import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from chat_bot import data as D  # noqa: E402
from chat_bot import targets as T  # noqa: E402
from weekly_mkt_report import n  # noqa: E402  (định dạng số kiểu Việt dùng chung)
from email_report.shell import toned, tone_by_delta  # noqa: E402  (ô có sắc đỏ/xanh cho thư; với tin chat chỉ là chuỗi thường)

DASH = "—"
KEYS = ("cur", "wow", "mom", "yoy")


@dataclass
class Tbl:
    """Một bảng: caption (có thể rỗng), tiêu đề cột, các dòng (list ô, hoặc chuỗi = dòng tiêu đề nhóm)."""
    caption: str
    headers: list
    rows: list


@dataclass
class Block:
    """Một khối báo cáo: tiêu đề + các phần (Tbl hoặc đoạn chữ). Dựng một lần, vẽ ra tin chat (render_chat) hoặc thư HTML (mail.py)."""
    title: str
    parts: list = field(default_factory=list)


def _na(x) -> bool:
    return x is None or (isinstance(x, float) and x != x)


# ── định dạng ô ──────────────────────────────────────────────────
def fmt(v, kind: str) -> str:
    if _na(v):
        return DASH
    if kind == "vnd":  # tiền lớn → triệu
        return "0" if v == 0 else n(v / 1e6, 1) + "M"
    if kind == "d":  # đồng lẻ (ARPU, CPI)
        return n(v) + "đ"
    if kind == "pct":
        return n(v * 100, 2) + "%"
    return n(v)


def dcell(cur, other, kind: str) -> str:
    """Δ của `cur` so với `other`: % với số lượng/tiền, điểm phần trăm (đp) với tỉ lệ."""
    if _na(cur) or _na(other):
        return DASH
    if kind == "pct":
        d = round((cur - other) * 100, 1)
        return ("+" if d > 0 else "") + n(abs(d) if d == 0 else d, 1) + "đp"
    if not other:
        return DASH
    p = (cur / other - 1) * 100
    p = round(p, 0 if abs(p) >= 100 else 1)
    return ("+" if p > 0 else "") + n(abs(p) if p == 0 else p, 0 if abs(p) >= 100 else 1) + "%"


def pcell(cur, target) -> str:
    return DASH if _na(cur) or _na(target) or not target else n(cur / target * 100, 0) + "%"


def _w(s: str) -> int:
    return len(unicodedata.normalize("NFC", s))


# ── bảng ─────────────────────────────────────────────────────────
HEAD = ["Chỉ số", "Thực đạt", "MT", "%MT", "Δ tuần", "Δ tháng", "Δ năm"]


def table(rows: list, headers: list[str] = HEAD, style: str = "code") -> str:
    """rows: danh sách dòng (list ô) hoặc chuỗi = dòng tiêu đề nhóm. Cột đầu canh trái, các cột còn lại canh phải."""
    data = [r for r in rows if not isinstance(r, str)]
    widths = [max(_w(headers[i]), *(_w(r[i]) for r in data)) if data else _w(headers[i]) for i in range(len(headers))]

    def row(cells):
        return "| " + " | ".join(c.ljust(widths[i] - (_w(c) - len(c))) if i == 0 else " " * (widths[i] - _w(c)) + c
                                 for i, c in enumerate(cells)) + " |"

    if style == "markdown":
        out = ["| " + " | ".join(headers) + " |", "|" + "|".join(":--" if i == 0 else "--:" for i in range(len(headers))) + "|"]
        for r in rows:
            out.append("| " + " | ".join([f"**{r}**"] + [""] * (len(headers) - 1)) + " |" if isinstance(r, str) else "| " + " | ".join(r) + " |")
        return "\n".join(out)
    sep = "|" + "|".join("-" * (w + 2) for w in widths) + "|"
    out = [row(headers), sep]
    for r in rows:
        out.append(f"▸ {r}" if isinstance(r, str) else row(r))
    return "```\n" + "\n".join(out) + "\n```"


def _tone_ratio(r, good_up):
    """%MT: tốt khi đạt/vượt (chỉ số muốn TĂNG) hoặc ≤ MT (chỉ số muốn GIẢM); đỏ khi hụt >20% hoặc vượt >10%. good_up None = trung tính."""
    if good_up is None or r is None:
        return None
    if good_up:
        return "good" if r >= 1 else ("bad" if r < 0.8 else None)
    return "good" if r <= 1 else ("bad" if r > 1.10 else None)


def _tone_delta(cur, other, kind, good_up):
    if good_up is None or _na(cur) or _na(other):
        return None
    if kind == "pct":
        return tone_by_delta((cur - other) * 100, 1.0, good_up)
    return tone_by_delta((cur / other - 1) * 100, 10.0, good_up) if other else None


def metric_row(label: str, kind: str, vals: dict, target=None, show_target: bool = True, comparable=None, good_up=None) -> list[str]:
    """Một dòng bảng: vals = {'cur','wow','mom','yoy'} → Thực đạt, MT, %MT, ba cột Δ. `comparable(key)` = False → Δ ghi "—".
    good_up: True = chỉ số muốn tăng, False = muốn giảm, None = không tô màu (chỉ dùng cho thư HTML)."""
    cur = vals.get("cur")
    t = target if show_target else None
    r = cur / t if t and not _na(cur) else None
    cells = [label, fmt(cur, kind), fmt(t, kind) if t is not None else DASH, toned(pcell(cur, t), _tone_ratio(r, good_up)) if t is not None else DASH]
    for k in ("wow", "mom", "yoy"):
        if comparable is None or comparable(k):
            cells.append(toned(dcell(cur, vals.get(k), kind), _tone_delta(cur, vals.get(k), kind, good_up)))
        else:
            cells.append(DASH)
    return cells


# ── 1) Kinh doanh ────────────────────────────────────────────────
# (nhóm, nhãn, khoá trong business(), kiểu, nhãn trong Bảng 1 của file KPI)
BANG1 = (
    ("Doanh thu", "Re", "Re", "vnd", "re"), ("", "IAP", "IAP", "vnd", "iap"), ("", "Admob", "Admob", "vnd", "admob"),
    ("", "Purchase", "Purchase", "vnd", "purchase"),
    ("Đơn hàng", "Tổng đơn", "orders", "n", "tổng đơn"), ("", "Số đơn IAP", "orders_iap", "n", "số đơn iap"),
    ("", "Số đơn CK", "orders_ck", "n", "số đơn ck"), ("", "ARPU", "arpu", "d", "arpu"), ("", "% CR", "cr", "pct", "% cr"),
    ("Người dùng", "User tổng", "users", "n", "user tổng"), ("", "New User", "new", "n", "new user"),
    ("", "Returning User", "returning", "n", "returning user"), ("", "User Ads", "ads_users", "n", "user ads"),
    ("", "User Organic", "organic", "n", "user organic"), ("", "% Organic", "pct_organic", "pct", "% organic"),
    ("Chi phí", "Me tổng", "me_total", "vnd", "me tổng"), ("", "CPI ads", "cpi_ads", "d", "cpi ads"),
    ("", "CPI tổng", "cpi_total", "d", "cpi tổng"), ("", "ME Ads", "me_ads", "vnd", "me ads"),
    ("", "ME Non Ads", "me_non", "vnd", "me non ads"), ("", "ME Booking", "booking", "vnd", "me booking"),
    ("", "ME Branding", "branding", "vnd", "me branding"), ("", "ME Tool", "tool", "vnd", "me tool"),
    ("", "Lương NS", "salary", "vnd", "lương ns"), ("", "Thuế", "tax", "vnd", "thuế"),
    ("", "Chi phí rủi ro", "risk", "vnd", "chi phÍ rủi ro"), ("Me/Re", "Me/Re", "me_re", "pct", "me/re"),
)


def target_ok(kpi: dict) -> bool:
    """Chỉ so mục tiêu khi khối tuần của file khớp TRỌN 7 ngày với tuần báo cáo."""
    return bool(kpi) and "error" not in kpi and kpi.get("block_days") == 7 and kpi.get("overlap") == 7


LOWER_BETTER = {"me_total", "cpi_ads", "cpi_total", "me_ads", "me_non", "booking", "branding", "tool", "salary", "tax", "risk", "me_re"}


def _col(B: dict, key: str) -> dict:
    return {k: (B[k].get(key) if B.get(k) else None) for k in KEYS}


def sec_business(B: dict, kpi: dict, limits: list[str]) -> Block:
    ok = target_ok(kpi)
    cur = B["cur"]
    rows: list = []
    for grp, label, key, kind, kl in BANG1:
        if grp:
            rows.append(grp)
        name = label + ("*" if key in ("users", "new", "returning", "organic", "pct_organic", "cpi_total") and cur.get("user_est_days") else "")
        if key == "salary" and cur.get("salary_days", 7) < 7:
            name = "Lương NS†"
        rows.append(metric_row(name, kind, _col(B, key), kpi.get("bang1", {}).get(kl) if ok else None, ok,
                               comparable=lambda k: B.get(k) is not None, good_up=key not in LOWER_BETTER))
    if kpi and "error" in kpi:
        limits.append(f"Chưa đọc được mục tiêu tuần ({kpi['error']}).")
    elif kpi and not ok:
        limits.append(f"Tuần này lệch khung mục tiêu của file ({kpi.get('block')}, {kpi.get('block_days')} ngày, trùng {kpi.get('overlap')} ngày) nên chưa so mục tiêu.")
    if cur.get("user_est_days"):
        limits.append(f"* Power BI thiếu số User của {cur['user_est_days']} ngày-nền tảng trong tuần: đã ước tính bằng trung bình các ngày có số của chính nền tảng đó.")
    if cur.get("salary_days", 7) < 7:
        limits.append(f"† Lương NS mới vào Power BI {cur['salary_days']}/7 ngày của tuần nên Me tổng và Me/Re tuần này còn thiếu một phần lương.")
    limits.append("Chi phí rủi ro: chưa có nguồn trong Power BI (ghi —, không điền 0).")
    if cur["_last_re_day"] < cur["_end"]:
        limits.append(f"Power BI mới có số tới {D.vn(cur['_last_re_day'])}.")
    for k, nm in (("mom", "tháng trước"), ("yoy", "năm trước")):
        if B.get(k) is None:
            limits.append(f"Kho Power BI chưa có số kỳ cùng kỳ {nm}.")
    return Block("1) KINH DOANH (toàn sản phẩm, mọi thị trường)", [Tbl("", HEAD, rows)])


# ── 2) Ads ───────────────────────────────────────────────────────
def sec_ads(ad: dict, kpi: dict, b: date, limits: list[str]) -> Block:
    ok = target_ok(kpi)
    tgt = lambda *k: (T.pick(kpi.get("ads", {}), *k) if ok else None)  # noqa: E731
    names = dict(D.ADS_ROWS, total="TỔNG 4 KÊNH")
    short = {"asa": "Apple Ads", "uac_and": "Google Android", "uac_ios": "Google iOS", "meta": "Meta", "tiktok": "TikTok", "total": "TỔNG 4 KÊNH"}
    mkey = {"asa": ("asa",), "uac_and": ("uac android",), "uac_ios": ("uac ios",), "meta": ("meta",), "tiktok": ("tiktok",), "total": ("tổng 4 kênh",)}
    W_ = ad["w"]

    def comparable(key, k):  # TỔNG chỉ so được khi cùng bộ kênh có số ở cả hai kỳ
        if key != "total":
            return True
        return all(W_[k][c][0] is not None for c, _ in D.ADS_ROWS if W_["cur"][c][0] is not None)

    def vals(key, what):
        out = {}
        for k in KEYS:
            s, i = W_[k][key]
            out[k] = s if what == "spend" else (i if what == "inst" else (s / i if s is not None and i else None))
        return out

    parts = []
    for title, what, kind, tk, gu in (("Chi phí (quy VND)", "spend", "vnd", "chi phí", None), ("Lượt cài", "inst", "n", "lượt cài", True), ("CPI", "cpi", "d", "cpi", False)):
        rows = [metric_row(short[key], kind, vals(key, what), tgt(*mkey[key], tk), ok, comparable=lambda k, key=key: comparable(key, k), good_up=gu)
                for key in [x[0] for x in D.ADS_ROWS] + ["total"]]
        parts.append(Tbl(title, ["Kênh"] + HEAD[1:], rows))
    for k, nm in D.ADS_ROWS:
        last = ad["last"].get(k)
        if last and last < b:
            limits.append(f"{nm}: số mới tới {D.vn(last)}.")
        if W_["cur"][k][0] is None:
            limits.append(f"{nm}: chưa có số trong tuần.")
        for w, lab in (("mom", "tháng trước"), ("yoy", "năm trước")):
            if W_["cur"][k][0] is not None and W_[w][k][0] is None:
                limits.append(f"{nm}: kho chưa có số kỳ cùng kỳ {lab}.")
    limits.append("Lượt cài Google = chuyển đổi cấu hình của campaign (First Open); Apple Ads quy USD→VND theo tỷ giá trong dữ liệu; TỔNG 4 KÊNH chỉ so với kỳ có đủ kênh.")
    return Block("2) QUẢNG CÁO — 4 kênh (Apple · Google · Meta · TikTok)", parts)


# ── 3) ASO ───────────────────────────────────────────────────────
def sec_aso(s: dict, kpi: dict, limits: list[str]) -> Block:
    ok = target_ok(kpi)
    tgt = lambda *k: (T.pick(kpi.get("aso", {}), *k) if ok else None)  # noqa: E731
    rows: list = []
    ios, an = s.get("ios"), s.get("android")
    if not ios or not ios.get("days"):
        limits.append("App Store Connect trễ ngày: tuần này chưa có số iOS.")
        rows.append("App Store — chưa có số trong tuần")
    else:
        k = ios["days"]
        rows.append("App Store (organic: StoreSearch + Browse)" + (f" — {k}/7 ngày, số tới {D.vn(ios['last'])}" if k < 7 else ""))
        g = lambda f: {w: (ios.get(w) or {}).get(f) for w in KEYS}  # noqa: E731
        for label, f, kind, tk in (("Impression", "impr", "n", ("app store", "impression")), ("CTR (PPV÷impr.)", "ctr", "pct", ("app store", "ctr")),
                                   ("Lượt xem trang (PPV)", "ppv", "n", ("app store", "lượt xem trang")), ("CR (cài÷PPV)", "cr", "pct", ("app store", "cr")),
                                   ("Cài organic iOS", "installs", "n", ("app store", "cài organic"))):
            rows.append(metric_row(label, kind, g(f), tgt(*tk), ok, good_up=True))
        if k < 7:
            limits.append(f"App Store Connect mới có {k}/7 ngày của tuần; mọi kỳ so sánh cắt cùng {k} ngày.")
        if all(_na((ios.get("yoy") or {}).get(f)) for f in ("impr", "ppv", "installs")):
            limits.append("App Store Connect chưa có số kỳ cùng kỳ năm trước (kho bắt đầu từ 09/2026).")
    if not an or not an.get("days"):
        limits.append("Kho báo cáo Google Play trễ ngày: tuần này chưa có số Android.")
        rows.append("Google Play — chưa có số trong tuần" + (f" (kho mới tới {D.vn(an['last'])})" if an else ""))
    else:
        k = an["days"]
        rows.append("Google Play (store listing, mọi nguồn)" + (f" — {k}/7 ngày, số tới {D.vn(an['last'])}" if k < 7 else ""))
        g = lambda f: {w: (an.get(w) or {}).get(f) for w in KEYS}  # noqa: E731
        for label, f, kind, tk in (("Người xem listing", "visitors", "n", ("google play", "người xem")), ("Cài từ listing", "acq", "n", ("google play", "tổng cài")),
                                   ("CR listing", "cr", "pct", ("google play", "cr store"))):
            rows.append(metric_row(label, kind, g(f), tgt(*tk), ok, good_up=True))
        if k < 7:
            limits.append(f"Google Play mới có {k}/7 ngày của tuần; mọi kỳ so sánh cắt cùng {k} ngày.")
    return Block(f"3) ASO — thị trường {s['market']}", [Tbl("", ["Chỉ số"] + HEAD[1:], rows),
                 "Cài organic Android (khám phá + tìm kiếm): — (nguồn tự động không còn từ 2026-08)"])


# ── 4) Social ────────────────────────────────────────────────────
def sec_social(S: dict, limits: list[str]) -> Block:
    cur = S["cur"]
    title = "4) SOCIAL (sheet báo cáo tháng, team Social nhập tay)" + (f" — {cur['block']}" if "block" in cur else "")
    if "error" in cur:
        limits.append("Chưa đọc được số Social.")
        return Block(title, [f"Chưa đọc được: {cur['error']}"])

    def lookup(w):
        s = S.get(w) or {}
        return {(c, m): act for c, m, _, act, _ in s.get("items", [])} if "error" not in s else {}

    others = {w: lookup(w) for w in ("wow", "mom", "yoy")}
    rows: list = []
    empty, chan = 0, ""
    for ch, metric, tgt_s, act, pct_s in cur["items"]:
        if ch != chan:
            rows.append({"TIKTOK": "TikTok"}.get(ch, ch.title() if ch.isupper() else ch))
            chan = ch
        a_v, t_v = T.vn_num(act), T.vn_num(tgt_s)
        if not act:
            empty += 1
        ratio = a_v[0] / t_v[0] if a_v and t_v and t_v[0] else None
        cells = [metric, act or "chưa nhập", tgt_s or DASH, toned(pct_s or (pcell(a_v[0], t_v[0]) if a_v and t_v else DASH), _tone_ratio(ratio, True))]
        for w in ("wow", "mom", "yoy"):
            o = T.vn_num(others[w].get((ch, metric), ""))
            k_ = "pct" if a_v and a_v[1] else "n"
            cells.append(toned(dcell(a_v[0], o[0], k_), _tone_delta(a_v[0], o[0], k_, True)) if a_v and o else DASH)
        rows.append(cells)
    if cur.get("overlap", 7) < 7:
        limits.append(f"Khung tuần của sheet Social ({cur['block']}) chỉ trùng {cur['overlap']} ngày với tuần báo cáo.")
    if empty:
        limits.append(f"Social: {empty} chỉ số chưa được nhập ở cột Thực đạt của tuần.")
    for w, lab in (("wow", "tuần trước"), ("mom", "tháng trước"), ("yoy", "năm trước")):
        e = (S.get(w) or {}).get("error")
        if e:
            limits.append(f"Social kỳ cùng kỳ {lab}: {'sheet chưa có tab' if 'tab' in e else e[:60]}.")
    return Block(title, [Tbl("", HEAD, rows)])


# ── 5) Đề xuất cải tiến (luật máy) ───────────────────────────────
def advice(B: dict, ad: dict, aso_s: dict, S: dict, kpi: dict, a: date, b: date, th: dict) -> list[dict]:
    """Mỗi đề xuất: area · action · basis (số làm căn cứ) · milestone (mốc đánh giá ở báo cáo sau). Luật + ngưỡng ở config/chat_bot.json → advice."""
    ok = target_ok(kpi)
    nxt_a, nxt_b = a + timedelta(days=7), b + timedelta(days=7)
    when = f"báo cáo Thứ Ba {D.vn(b + timedelta(days=10))} (tuần {D.vn(nxt_a)}–{D.vn(nxt_b)})"
    items: list[dict] = []
    cur, wow = B["cur"], B.get("wow")
    t1 = kpi.get("bang1", {}) if ok else {}

    # a) Doanh thu: tách Re = User × CR × ARPU, chỉ ra thừa số thiếu nhiều nhất
    base_re, base_lbl = (t1.get("re"), "MT") if ok and t1.get("re") else ((wow or {}).get("Re"), "tuần trước")
    if cur.get("Re") is not None and base_re and cur["Re"] / base_re < th["revenue_gap"]:
        fac = {}
        for nm, key, lbl in (("User", "users", "user tổng"), ("CR", "cr", "% cr"), ("ARPU", "arpu", "arpu")):
            ref_v = t1.get(lbl) if ok else (wow or {}).get(key)
            if cur.get(key) is not None and ref_v:
                fac[nm] = cur[key] / ref_v
        if fac:
            worst = min(fac, key=fac.get)
            basis = f"Re {fmt(cur['Re'], 'vnd')} = {n(cur['Re'] / base_re * 100, 0)}% {base_lbl}; " + ", ".join(f"{k} {n(v * 100, 0)}%" for k, v in fac.items()) + f" so {base_lbl}"
            if worst == "User":
                sub = []
                for nm, key, lbl in (("User Ads", "ads_users", "user ads"), ("User Organic", "organic", "user organic")):
                    rv = t1.get(lbl) if ok else (wow or {}).get(key)
                    if cur.get(key) is not None and rv:
                        sub.append(f"{nm} {n(cur[key] / rv * 100, 0)}% {base_lbl}")
                act = "Ưu tiên kéo thêm người dùng (traffic là thừa số thiếu nhiều nhất); xem các đề xuất Quảng cáo/ASO/Social cùng danh sách này"
                basis += ("; " + ", ".join(sub)) if sub else ""
                miles = "User tổng tuần sau ≥ " + (f"mức MT tuần này ({fmt(t1['user tổng'], 'n')})" if ok and t1.get("user tổng") else f"mức tuần này ({fmt(cur.get('users'), 'n')})")
            elif worst == "CR":
                act = "Đẩy chuyển đổi: rà paywall, ưu đãi/popup và điểm chạm vào paywall (báo cáo paywall hằng ngày)"
                miles = "%CR tuần sau ≥ " + (f"mức MT tuần này ({fmt(t1['% cr'], 'pct')})" if ok and t1.get("% cr") else f"mức tuần này ({fmt(cur.get('cr'), 'pct')})")
            else:
                act = "Nâng giá trị mỗi đơn: đẩy gói Master/dài hạn trong cơ cấu gói bán"
                miles = "ARPU tuần sau ≥ " + (f"mức MT tuần này ({fmt(t1['arpu'], 'd')})" if ok and t1.get("arpu") else f"mức tuần này ({fmt(cur.get('arpu'), 'd')})")
            items.append({"area": "Kinh doanh", "action": act, "basis": basis, "milestone": f"{when}: {miles}"})

    # b) Ads từng kênh: CPI so MT (hoặc tuần trước khi chưa có MT)
    W_ = ad["w"]
    ads_t = kpi.get("ads", {}) if ok else {}
    mk = {"asa": "asa", "uac_and": "uac android", "uac_ios": "uac ios", "meta": "meta", "tiktok": "tiktok"}
    cand = []
    for key, nm in D.ADS_ROWS:
        s_c, i_c = W_["cur"][key]
        if s_c is None or not i_c:
            continue
        cpi = s_c / i_c
        cpi_t, sp_t = T.pick(ads_t, mk[key], "cpi"), T.pick(ads_t, mk[key], "chi phí")
        ws, wi = W_["wow"][key]
        cpi_w = ws / wi if ws is not None and wi else None
        if cpi_t:
            r = cpi / cpi_t
            sp = s_c / sp_t if sp_t else None
            if r > th["cpi_over"]:
                cand.append((r - 1, {"area": "Quảng cáo", "action": f"Siết {nm}: giảm bid hoặc tạm dừng nhóm kém, rà creative"
                                     + (" (chi đã vượt MT mà CPI vẫn cao: cắt bớt ngân sách)" if sp and sp > 1 else ""),
                                     "basis": f"CPI {fmt(cpi, 'd')} = {n(r * 100, 0)}% MT ({fmt(cpi_t, 'd')})" + (f", chi {n(sp * 100, 0)}% MT" if sp else "")
                                     + (f"; so tuần trước {dcell(cpi, cpi_w, 'd')}" if cpi_w else ""),
                                     "milestone": f"{when}: CPI {nm} ≤ {fmt(cpi_t * th['cpi_over'], 'd')} (không quá {n(th['cpi_over'] * 100, 0)}% MT {fmt(cpi_t, 'd')})"}))
            elif r < th["cpi_under"] and sp is not None and sp < th["spend_under"]:
                cand.append((1 - r, {"area": "Quảng cáo", "action": f"Còn dư địa scale {nm}: tăng ngân sách dần (≤ +20%/ngày) và theo dõi CPI",
                                     "basis": f"CPI {fmt(cpi, 'd')} = {n(r * 100, 0)}% MT mà chi mới {n(sp * 100, 0)}% MT",
                                     "milestone": f"{when}: chi {nm} ≥ {fmt(sp_t, 'vnd')} với CPI ≤ {fmt(cpi_t, 'd')}"}))
        elif cpi_w and cpi / cpi_w - 1 > th["cpi_wow_rise"]:
            cand.append((cpi / cpi_w - 1, {"area": "Quảng cáo", "action": f"Kiểm {nm}: CPI tăng mạnh (creative mỏi, đối thủ, đổi bid)",
                                           "basis": f"CPI {fmt(cpi, 'd')}, {dcell(cpi, cpi_w, 'd')} so tuần trước",
                                           "milestone": f"{when}: CPI {nm} ≤ {fmt(cpi_w, 'd')}"}))
    items += [x[1] for x in sorted(cand, key=lambda t: -t[0])[:3]]

    # c) ASO
    ios = (aso_s or {}).get("ios") or {}
    if ios.get("days") and ios.get("cur"):
        c, w = ios["cur"], ios.get("wow") or {}
        aso_t = kpi.get("aso", {}) if ok else {}
        ctr_t, cr_t = T.pick(aso_t, "app store", "ctr"), T.pick(aso_t, "app store", "cr")
        if c.get("ctr") is not None and ctr_t and c["ctr"] / ctr_t < th["aso_gap"]:
            items.append({"area": "ASO", "action": "Thử nghiệm icon/screenshot đầu để nâng CTR trang kết quả tìm kiếm (Product Page Optimization)",
                          "basis": f"CTR iOS {fmt(c['ctr'], 'pct')} = {n(c['ctr'] / ctr_t * 100, 0)}% MT ({fmt(ctr_t, 'pct')})",
                          "milestone": f"{when}: CTR ≥ {fmt(ctr_t, 'pct')}"})
        if c.get("cr") is not None and cr_t and c["cr"] / cr_t < th["aso_gap"]:
            items.append({"area": "ASO", "action": "Thử nghiệm mô tả/video xem trước để nâng CR trang app",
                          "basis": f"CR iOS {fmt(c['cr'], 'pct')} = {n(c['cr'] / cr_t * 100, 0)}% MT ({fmt(cr_t, 'pct')})",
                          "milestone": f"{when}: CR ≥ {fmt(cr_t, 'pct')}"})
        if c.get("impr") is not None and w.get("impr") and c["impr"] / w["impr"] - 1 < -th["aso_impr_drop"]:
            items.append({"area": "ASO", "action": "Rà thứ hạng từ khoá chính (Impression organic iOS giảm): bổ sung/đổi từ khoá, kiểm đối thủ lên hạng",
                          "basis": f"Impression {fmt(c['impr'], 'n')}, {dcell(c['impr'], w['impr'], 'n')} so tuần trước (cùng {ios['days']} ngày)",
                          "milestone": f"{when}: Impression ≥ {fmt(w['impr'], 'n')} (cùng số ngày)"})

    # d) Social
    cur_s = (S or {}).get("cur") or {}
    low, missing = [], 0
    for ch, metric, tgt_s, act, pct_s in cur_s.get("items", []):
        a_v, t_v = T.vn_num(act), T.vn_num(tgt_s)
        if not act:
            missing += 1
        elif a_v and t_v and t_v[0] and not t_v[1] and a_v[0] / t_v[0] < th["social_gap"]:
            low.append((a_v[0] / t_v[0], f"{ch.title() if ch.isupper() else ch} {metric} {n(a_v[0] / t_v[0] * 100, 0)}% MT"))
    if low:
        low.sort()
        items.append({"area": "Social", "action": "Tăng tần suất và đổi chủ đề cho kênh đang hụt mục tiêu; nhân rộng dạng bài đang vượt MT",
                      "basis": "; ".join(x[1] for x in low[:3]), "milestone": f"{when}: các chỉ số trên ≥ {n(th['social_gap'] * 100, 0)}% MT"})
    if missing:
        items.append({"area": "Social", "action": "Nhắc team Social nhập cột Thực đạt của tuần vào sheet báo cáo tháng trước 09:00 Thứ Ba",
                      "basis": f"{missing} chỉ số tuần này còn trống", "milestone": f"{when}: 0 chỉ số trống"})
    return items[: th.get("max_items", 6)]


ADVICE_TITLE = "5) ĐỀ XUẤT CẢI TIẾN (gợi ý tự động từ số liệu tuần — người phụ trách duyệt trước khi làm)"


def sec_advice(items: list[dict]) -> Block:
    if not items:
        return Block(ADVICE_TITLE, ["Không có chỉ số nào chạm ngưỡng cảnh báo tuần này: giữ nhịp hiện tại."])
    out = []
    for i, it in enumerate(items, 1):
        out += [f"{i}. [{it['area']}] {it['action']}", f"   Căn cứ: {it['basis']}", f"   Mốc đánh giá: {it['milestone']}"]
    return Block(ADVICE_TITLE, ["\n".join(out)])


def render_chat(b: Block, style: str = "code") -> str:
    """Vẽ một Block thành văn bản cho tin chat: tiêu đề, rồi từng bảng (kiểu `style`) hoặc đoạn chữ."""
    out = [b.title]
    for p in b.parts:
        out.append(((p.caption + "\n") if p.caption else "") + table(p.rows, p.headers, style) if isinstance(p, Tbl) else p)
    return "\n".join(out)


# ── ghép + tách tin ──────────────────────────────────────────────
def split_messages(blocks: list[str], limit: int) -> list[str]:
    """Mỗi khối là một tin nếu vừa; khối dài hơn `limit` được cắt theo dòng."""
    msgs: list[str] = []
    for blk in blocks:
        if len(blk) <= limit:
            msgs.append(blk)
            continue
        cur = ""
        for ln in blk.split("\n"):
            if len(cur) + len(ln) + 1 > limit and cur:
                msgs.append(cur)
                cur = ""
            cur += ("\n" if cur else "") + ln
        if cur:
            msgs.append(cur)
    return msgs


def headline(B: dict, kpi: dict) -> str:
    """Một dòng tóm tắt: Re và so sánh với MT + ba kỳ."""
    cur = B["cur"]
    t = kpi.get("bang1", {}).get("re") if target_ok(kpi) else None
    parts = [f"Doanh thu (Re) {fmt(cur['Re'], 'vnd')}"]
    if t:
        parts[0] += f" = {n(cur['Re'] / t * 100, 0)}% MT"
    parts += [f"{lab} {dcell(cur['Re'], B[k]['Re'], 'vnd')}" for k, lab in (("wow", "so tuần trước"), ("mom", "so tháng trước"), ("yoy", "so năm trước")) if B.get(k)]
    return "Tóm tắt: " + " · ".join(parts[:1]) + (" (" + ", ".join(parts[1:]) + ")" if len(parts) > 1 else "") + "."


def build(code: str, cfg: dict, a: date, b: date, limit: int = 3400, name: str | None = None,
          extra_limits: list[str] | None = None, advice_cfg: dict | None = None) -> dict:
    """→ {'messages': [...], 'limits': [...], 'week': (a, b)}. Mỗi nguồn lỗi chỉ làm trống khối của nó."""
    limits: list[str] = list(extra_limits or [])
    style = cfg.get("table_style", "code")
    market = cfg.get("market", "VN")
    win = D.compare_windows(a, b)
    kpi = T.kpi_targets(cfg, a, b)
    blocks: list[str] = []
    B = ad = aso_s = S = None
    items: list[dict] = []

    try:
        B = {k: D.business(code, wa, wb) for k, (wa, wb) in win.items()}
        B["cur"]["_end"] = b
        blocks.append(sec_business(B, kpi, limits))
    except Exception as e:  # noqa: BLE001
        blocks.append(Block("1) KINH DOANH", ["Chưa dựng được số Power BI: " + str(e)[:160]]))
        limits.append("Khối Kinh doanh lỗi: " + str(e)[:120])
    try:
        ad = D.ads(code, win)
        blocks.append(sec_ads(ad, kpi, b, limits))
    except Exception as e:  # noqa: BLE001
        blocks.append(Block("2) QUẢNG CÁO", ["Chưa dựng được số 4 kênh: " + str(e)[:160]]))
        limits.append("Khối Quảng cáo lỗi: " + str(e)[:120])
    try:
        aso_s = D.aso(code, win, market)
        blocks.append(sec_aso(aso_s, kpi, limits))
    except Exception as e:  # noqa: BLE001
        blocks.append(Block("3) ASO", ["Chưa dựng được số store: " + str(e)[:160]]))
        limits.append("Khối ASO lỗi: " + str(e)[:120])
    try:
        S = T.social_compare(cfg, win)
        blocks.append(sec_social(S, limits))
    except Exception as e:  # noqa: BLE001
        blocks.append(Block("4) SOCIAL", ["Chưa đọc được số Social: " + str(e)[:160]]))
        limits.append("Khối Social lỗi: " + str(e)[:120])
    try:
        if B and ad:
            items = advice(B, ad, aso_s, S or {}, kpi, a, b, advice_cfg or DEFAULT_ADVICE)
            blocks.append(sec_advice(items))
    except Exception as e:  # noqa: BLE001
        limits.append("Khối Đề xuất lỗi: " + str(e)[:120])

    ref = lambda k: f"{D.vn(win[k][0])}–{D.vn(win[k][1])}" + (f"/{win[k][1].year}" if k == "yoy" else "")  # noqa: E731
    head = (f"BÁO CÁO TUẦN {name or code} · {D.vn(a)}–{D.vn(b)}/{b.year} (Chủ Nhật–Thứ Bảy)\n"
            f"So sánh: tuần trước {ref('wow')} · cùng kỳ tháng trước {ref('mom')} · cùng kỳ năm trước {ref('yoy')}\n"
            f"MT = mục tiêu tuần trong file Kế hoạch" + (f" ({kpi.get('block')})" if kpi.get("block") else "") +
            ". Δ = chênh so với kỳ đó (đp = điểm phần trăm); — = chưa có số.")
    if B and B.get("cur"):
        head += "\n" + headline(B, kpi)
    foot = "LƯU Ý\n" + "\n".join(f"• {x}" for x in dict.fromkeys(limits)) if limits else ""
    msgs = split_messages([head] + [render_chat(x, style) for x in blocks] + ([foot] if foot else []), limit)
    return {"messages": msgs, "limits": list(dict.fromkeys(limits)), "week": (a, b), "blocks": blocks, "advice": items, "head": head,
            "windows": win, "kpi_block": kpi.get("block"), "headline": headline(B, kpi) if B and B.get("cur") else ""}


DEFAULT_ADVICE = {"revenue_gap": 0.90, "cpi_over": 1.10, "cpi_under": 0.90, "spend_under": 0.90, "cpi_wow_rise": 0.20,
                  "aso_gap": 0.95, "aso_impr_drop": 0.10, "social_gap": 0.80, "max_items": 6}
