#!/usr/bin/env python3
"""Email báo cáo chỉ số IN-APP theo tuần — dựng trên khung dùng chung `shell.py` (cùng khung Paid Ads).

Một email cho MỘT sản phẩm; số đọc từ CSV đã kéo (CSV-first), màu đọc từ brand guideline của sản phẩm.
Mục email (vấn đề chính LÊN ĐẦU, bảng số chi tiết XUỐNG DƯỚI):
  1. Tóm tắt các vấn đề chính và đề xuất  ← người phân tích viết (`issues` trong analysis.json); mỗi dòng có số làm căn cứ + việc nên làm + mốc đánh giá.
                                             Chưa có nhận định thì in các điểm bất thường máy tự phát hiện (`detect_flags`).
  2. Kết quả theo dõi đề xuất đã đặt        ← chỉ khi có `followups`
  n. Chi tiết funnel: Onboarding · Dẫn tới paywall · Thanh toán ← GA4 funnel (người đếm MỘT lần ở cấp market × platform)
  n. Chi tiết paywall theo loại / nguồn     ← GA4 funnel Thanh toán chia type × nguồn (lượt người vào + CR, có Δ so với tuần trước)
  n. Chi tiết giữ chân & hoạt động          ← Product Performance (R1, R7, DAU, DAU/MAU, Session/AU)
  n. Cần lưu ý khi đọc số                   ← giới hạn dữ liệu / định nghĩa (tự sinh từ độ phủ + ghi chú của người phân tích)

Phần số do máy dựng; phần chữ nhận định/đề xuất do người phân tích (Claude) viết vào `analysis.json`
(`--analysis`) SAU KHI đọc `slices.json` do chính lượt chạy này ghi ra — không có câu nào không truy được về một ô số.

Ví dụ:
  python scripts/email_report/inapp.py --product <MÃ> --week 2026-10-W2
  python scripts/email_report/inapp.py --product <MÃ> --week 2026-10-W2 --analysis <đường dẫn analysis.json>

Chỉ DỰNG file (html + bản chữ + slices). Gửi mail là bước riêng: `scripts/send_email.py` sau khi người nhận duyệt bản nháp.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from dataclasses import asdict, dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import product  # noqa: E402
import registry  # noqa: E402
from email_report import sources as S  # noqa: E402
from email_report.palette import load_palette  # noqa: E402
from email_report.shell import (  # noqa: E402
    DASH, GROUP_NAME, Col, Email, Raw, Row, delta_pct, delta_pp, num, pct, tone_by_delta, toned, with_delta,
)

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

MIN_N = 30  # dưới ngưỡng này không đưa dòng vào bảng — mẫu quá nhỏ
# Ngưỡng tô đỏ/xanh (chỉ so với CHÍNH dòng đó ở tuần trước, và chỉ khi đủ mẫu như ngưỡng MIN_N_RATE):
TONE_STEP2_PP = 3.0     # tỉ lệ bước 2 của phễu (vd first_open → bước kế, xem paywall → bấm)
TONE_STEP_LATER_PP = 4.0  # các bước sau (mẫu nhỏ dần nên ngưỡng cao hơn)
TONE_END_PP = 5.0       # cuối phễu Onboarding
TONE_TYPE_PP = 4.0      # CR bước 2 của từng loại/nguồn paywall
TONE_RETENTION_PP = 4.0  # R1/R7
TONE_DAU_PCT = 20.0     # DAU trung bình ngày
MIN_DAU_TONE = 100      # chỉ tô màu DAU khi nền ≥ 100 người/ngày ở cả hai kỳ (nền nhỏ thì ±% chỉ là nhiễu)
MIN_N_RATE = 100  # chênh TỈ LỆ so với kỳ trước chỉ in khi mẫu số ≥ ngưỡng này ở cả hai kỳ (n=30, p=10% đã lệch ±5,5 điểm)
MONTH_ABBR = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
PLATFORM_ORDER = {"iOS": 0, "Android": 1, "Web": 2}
APP_PLATFORMS = ("iOS", "Android")  # Product Performance: Web là giống khác (đếm khác hẳn app), không đặt cạnh app trong một bảng
SHOWN_MARKETS = 5
MIN_MARKET_SHARE = 0.03
FUNNELS = [  # (id trong config/ga4_funnels.json, tên hiển thị)
    ("activation_onboarding", "Onboarding người dùng mới"),
    ("path_to_paywall_overall", "Dẫn tới paywall"),
    ("payment_overall", "Thanh toán"),
]
BY_SOURCE_FUNNEL = "monetization_feature"
ROLE = "Growth Strategist (AI)"


@dataclass
class Window:
    start: date
    end: date
    prev_start: date
    prev_end: date
    label: str  # 'W2 Oct'

    @property
    def days(self) -> int:
        return (self.end - self.start).days + 1


def parse_window(spec: str, label: str | None) -> Window:
    """`YYYY-MM-DD:YYYY-MM-DD` — khung tuần tuỳ ý (để khớp đúng kỳ của email Paid Ads đã gửi); kỳ trước = cùng độ dài liền trước."""
    a, b = spec.split(":")
    start, end = S.to_date(a), S.to_date(b)
    length = (end - start).days + 1
    prev_end = start - timedelta(days=1)
    n = min((end.day - 1) // 7 + 1, 5)
    return Window(start, end, prev_end - timedelta(days=length - 1), prev_end, label or f"W{n} {MONTH_ABBR[end.month - 1]}")


def parse_week(spec: str | None) -> Window:
    if spec:
        year, month, tag = spec.split("-")
        y, m, n = int(year), int(month), int(tag.upper().lstrip("W"))
    else:
        y, m, n = S.latest_complete_week(date.today())
    start, end = S.week_block(y, m, n)
    length = (end - start).days + 1
    prev_end = start - timedelta(days=1)
    return Window(start, end, prev_end - timedelta(days=length - 1), prev_end, f"W{n} {MONTH_ABBR[m - 1]}")


def fmt_range(a: date, b: date, with_year: bool = True) -> str:
    year = f"/{b.year}" if with_year else ""
    return f"{a:%d}–{b:%d/%m}{year}" if a.month == b.month else f"{a:%d/%m}–{b:%d/%m}{year}"


def short_vnd(value: float | None) -> str:
    return DASH if value is None else num(value / 1e6, 2 if abs(value) < 1e8 else 1)


def order_key(rank: dict[str, int], market: str, platform: str) -> tuple:
    return (rank.get(market, 999), market, PLATFORM_ORDER.get(platform, 9), platform)


# ── tự phát hiện điểm bất thường (nguyên liệu cho mục Tóm tắt) ───────────────
@dataclass
class Flag:
    score: float
    scope: str
    text: str


def _median(values: list[float]) -> float:
    ordered = sorted(values)
    mid = len(ordered) // 2
    return ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2


def _pct_change(cur: float, prev: float) -> float:
    return (cur / prev - 1) * 100


def detect_flags(rank: dict[str, int], funnels: dict, ppm_win: dict, win: Window) -> list[Flag]:
    """Quy tắc cố định, CHỈ so mỗi dòng (market × platform × tính năng) với CHÍNH NÓ ở kỳ trước — không so chéo
    market, platform hay tính năng (mỗi tính năng có mức CR nền khác nhau), và chỉ xét dòng đủ mẫu (≥100 người ở cả hai kỳ):
    onboarding cuối phễu giảm ≥5 pp · số người mới đổi ≥30% · CR xem paywall → bấm giảm ≥3 pp ·
    lượt vào một loại paywall đổi ≥30% hoặc CR bước 2 đổi ≥4 pp · R1 giảm ≥4 pp."""
    flags: list[Flag] = []

    cur_a, prev_a = funnels["activation_onboarding"]
    if cur_a:
        prev_by = {(r.market, r.platform): r for r in (prev_a.rows if prev_a else [])}
        rows = [r for r in cur_a.rows if r.market in rank]
        last = cur_a.steps[-1]
        for r in rows:
            if r.users[0] < MIN_N_RATE or r.anchor_conv[-1] is None:
                continue
            end, p = r.anchor_conv[-1], prev_by.get((r.market, r.platform))
            p_ok = p is not None and p.users[0] >= MIN_N_RATE and p.anchor_conv[-1] is not None
            scope = f"{r.market} · {r.platform} · Onboarding"
            if p_ok:
                d = end - p.anchor_conv[-1]
                if d <= -5:
                    flags.append(Flag(abs(d), scope, f"{r.steps[0]} → {last} còn {pct(end)}, giảm {num(abs(d), 1)} pp so với {pct(p.anchor_conv[-1])} tuần trước (mẫu {num(r.users[0])} và {num(p.users[0])} người)."))
                change = _pct_change(r.users[0], p.users[0])
                if abs(change) >= 30:
                    flags.append(Flag(abs(change) / 5, f"{r.market} · {r.platform} · Người dùng mới", f"{r.steps[0]} {'tăng' if change > 0 else 'giảm'} {num(abs(change), 1)}% ({num(p.users[0])} → {num(r.users[0])} người)."))

    cur_p, prev_p = funnels["payment_overall"]
    if cur_p and prev_p and not (not cur_p.window_complete and prev_p.window_complete):  # kỳ này chưa đủ ngày theo dõi mà kỳ trước đủ → chênh tỉ lệ lệch xuống, bỏ
        prev_by = {(r.market, r.platform): r for r in prev_p.rows}
        for r in cur_p.rows:
            p = prev_by.get((r.market, r.platform))
            if r.market not in rank or p is None or r.users[0] < MIN_N_RATE or p.users[0] < MIN_N_RATE:
                continue
            d = (r.prev_conv[1] or 0) - (p.prev_conv[1] or 0)
            if d <= -3:
                flags.append(Flag(abs(d), f"{r.market} · {r.platform} · Paywall", f"{r.steps[0]} → {r.steps[1]} còn {pct(r.prev_conv[1])}, giảm {num(abs(d), 1)} pp so với {pct(p.prev_conv[1])} tuần trước (mẫu {num(r.users[0])} và {num(p.users[0])} người)."))

    cur_s, prev_s = funnels[BY_SOURCE_FUNNEL]
    if cur_s and prev_s:
        prev_by = {(r.market, r.platform, tuple(sorted(r.dims.items()))): r for r in prev_s.rows}
        for r in cur_s.rows:
            p = prev_by.get((r.market, r.platform, tuple(sorted(r.dims.items()))))
            if r.market not in rank or p is None or r.users[0] < MIN_N_RATE or p.users[0] < MIN_N_RATE:
                continue
            kind = " · ".join(v for v in r.dims.values() if v)
            scope = f"{r.market} · {r.platform} · Paywall {kind}"
            change = _pct_change(r.users[0], p.users[0])
            if abs(change) >= 30:
                flags.append(Flag(abs(change) / 5, scope, f"lượt người vào {'tăng' if change > 0 else 'giảm'} {num(abs(change), 1)}% ({num(p.users[0])} → {num(r.users[0])} người)."))
            d = (r.prev_conv[1] or 0) - (p.prev_conv[1] or 0)
            if abs(d) >= 4 and not (not cur_s.window_complete and prev_s.window_complete):
                flags.append(Flag(abs(d), scope, f"CR {r.steps[0]} → {r.steps[1]} {'tăng' if d > 0 else 'giảm'} {num(abs(d), 1)} pp ({pct(p.prev_conv[1])} → {pct(r.prev_conv[1])})."))

    for (market, platform), (cur, prev) in ppm_win.items():
        if market not in rank or platform not in APP_PLATFORMS or cur.r1 is None or prev.r1 is None:
            continue
        if cur.new_users >= MIN_N_RATE and prev.new_users >= MIN_N_RATE:
            d = (cur.r1 - prev.r1) * 100
            if d <= -4:
                flags.append(Flag(abs(d), f"{market} · {platform} · Giữ chân", f"R1 Rate còn {pct(cur.r1 * 100)}, giảm {num(abs(d), 1)} pp so với {pct(prev.r1 * 100)} tuần trước (New User {num(cur.new_users)} và {num(prev.new_users)})."))
    return sorted(flags, key=lambda f: -f.score)


def auto_headline(funnels: dict, rank: dict[str, int]) -> str:
    """Một câu về dòng market × platform lớn nhất (theo số người dùng mới), lấy từ chính số của báo cáo."""
    cur_a, prev_a = funnels["activation_onboarding"]
    if not cur_a:
        return ""
    big = max((r for r in cur_a.rows if r.market in rank), key=lambda r: r.users[0], default=None)
    if big is None:
        return ""
    prev = {(r.market, r.platform): r for r in (prev_a.rows if prev_a else [])}.get((big.market, big.platform))
    bits = [f"{num(big.users[0])} người dùng mới" + (f" ({delta_pct(big.users[0], prev.users[0])} so với tuần trước)" if prev and prev.users[0] >= MIN_N else "")]
    end = big.anchor_conv[-1]
    bits.append(f"{big.steps[0]} → {cur_a.steps[-1]} {pct(end)}" + (f" ({delta_pp(end, prev.anchor_conv[-1], unit=' pp')} so với tuần trước)" if prev and prev.users[0] >= MIN_N_RATE and big.users[0] >= MIN_N_RATE else ""))
    cur_p, prev_p = funnels["payment_overall"]
    if cur_p:
        pay = next((r for r in cur_p.rows if (r.market, r.platform) == (big.market, big.platform)), None)
        pay_prev = next((r for r in (prev_p.rows if prev_p else []) if (r.market, r.platform) == (big.market, big.platform)), None)
        if pay and pay.users[0] >= MIN_N:
            bits.append(f"xem paywall → {pay.steps[1]} {pct(pay.prev_conv[1])}" + (f" ({delta_pp(pay.prev_conv[1], pay_prev.prev_conv[1], unit=' pp')})" if pay_prev and pay_prev.users[0] >= MIN_N_RATE and pay.users[0] >= MIN_N_RATE and not (not cur_p.window_complete and prev_p.window_complete) else ""))
    return f"Dòng lớn nhất là {big.market} · {big.platform}: " + "; ".join(bits) + "."


# ── dựng báo cáo ──────────────────────────────────────────────────────────────
def build(code: str, win: Window, analysis: dict | None, with_business: bool = False) -> tuple[Email, dict, list[str]]:
    pal = load_palette(code)
    brand = pal.brand
    years = {win.start.year, win.prev_start.year}
    notes: list[str] = []
    analysis = analysis or {}
    slices: dict = {"product": code, "window": {"cur": [str(win.start), str(win.end)], "prev": [str(win.prev_start), str(win.prev_end)]}}

    # nguồn số
    bm = S.load_bm(code, years) if with_business else {}
    ppm = S.load_ppm(code, years)
    bm_win = {k: (S.bm_window(v, win.start, win.end), S.bm_window(v, win.prev_start, win.prev_end)) for k, v in bm.items()}
    bm_best_days = max((cur.days_with_users for cur, _ in bm_win.values()), default=0)
    bm_ok = with_business and bm_best_days >= 4
    covered = S.bm_covered_to(code) if with_business else None
    funnels: dict[str, tuple[S.FunnelData | None, S.FunnelData | None]] = {}
    missing: list[str] = []
    for fid, label in FUNNELS + [(BY_SOURCE_FUNNEL, "Paywall theo loại/nguồn")]:
        cur, why_c = S.load_funnel(code, fid, win.start, win.end)
        prev, why_p = S.load_funnel(code, fid, win.prev_start, win.prev_end)
        funnels[fid] = (cur, prev)
        for reason, span in ((why_c, "kỳ này"), (why_p, "kỳ trước")):
            if reason:
                missing.append(f"{label} ({span}): {reason}")

    # xếp hạng market: BM (User tổng) nếu có, không thì số user mở app lần đầu của funnel Onboarding
    totals: dict[str, float] = {}
    rank_source = ""
    if bm_ok:
        for (market, _platform), (cur, _prev) in bm_win.items():
            if market != "Other":
                totals[market] = totals.get(market, 0.0) + cur.users
        rank_source = "User tổng (Business Metrics)"
    elif funnels["activation_onboarding"][0]:
        for row in funnels["activation_onboarding"][0].rows:
            totals[row.market] = totals.get(row.market, 0.0) + row.users[0]
        rank_source = "số user mở app lần đầu (GA4)"
    ordered = sorted(totals, key=lambda m: -totals[m])
    grand = sum(totals.values()) or 1.0
    shown = [m for m in ordered if totals[m] / grand >= MIN_MARKET_SHARE][:SHOWN_MARKETS]
    rank = {m: i for i, m in enumerate(shown)}
    hidden_share = 1 - sum(totals[m] for m in shown) / grand if shown else 0.0
    slices["markets_shown"] = shown
    slices["rank_source"] = rank_source

    mail = Email(
        pal,
        kicker=f"{GROUP_NAME} · {brand}",
        title=f"{code} In-app Report {win.label}",
        subtitle=f"{fmt_range(win.start, win.end)}, so sánh với {fmt_range(win.prev_start, win.prev_end)}",
        role=ROLE,
        subject=f"{code} In-app Report {win.label} ({win.start:%d}-{win.end:%d/%m/%Y})",
    )
    mail.greeting("Hi Leaders,", bold=True)
    intro = analysis.get("intro")
    if intro:
        mail.paragraph(intro)
    summary_at = mail.mark()  # mục Tóm tắt dựng SAU CÙNG nhưng in LÊN ĐẦU (chèn vào đây)
    followups = analysis.get("followups") or []
    tone_off = set(analysis.get("tone_off") or [])  # "Market · Platform" cần TẮT màu (số bị nhiễu, vd cụm cài kiểm thử) — người phân tích khai kèm lý do ở mục Tóm tắt
    counter = iter(range(2 + (1 if followups else 0), 30))

    def heading(text: str) -> str:
        return f"{next(counter)}. {text}"

    # ── Doanh thu & chuyển đổi (tuỳ chọn) ──
    sec1: list[dict] = []
    if with_business:
        mail.section(heading("Chi tiết doanh thu và chuyển đổi theo market và platform"), "(Business Metrics; Re quy ra triệu VND):")
        if not bm_ok:
            mail.note(
                f"Chưa có số Business Metrics cho {fmt_range(win.start, win.end, False)}: lần kéo gần nhất tới "
                f"{covered:%d/%m/%Y}." if covered else "Chưa có số Business Metrics cho kỳ này."
            )
            missing.append("Business Metrics: kỳ này chưa đủ ngày (cần kéo lại Power BI)")
        else:
            cols = [Col("Market", 8), Col("Platform", 9), Col("Re (triệu VND)", 18, "right"), Col("trong đó Admob", 14, "right"),
                    Col("Số đơn", 14, "right"), Col("%CR_Tổng", 18, "right"), Col("ARPPU/đơn (VND)", 19, "right")]
            rows: list[Row] = []
            small_cr = False
            missing_user_days: set[date] = set()

            def bm_row(label_m: str, label_p: str, cur: S.BMWindow, prev: S.BMWindow, kind: str = "normal") -> Row:
                nonlocal small_cr
                comparable = cur.days_with_data == cur.days_in_window and prev.days_with_data == prev.days_in_window
                dre = delta_pct(cur.re_vnd, prev.re_vnd) if comparable else None
                dor = delta_pct(cur.orders, prev.orders) if comparable else None
                cr, pcr = cur.cr_pct, prev.cr_pct
                cr_txt = with_delta(pct(cr, 2), delta_pp(cr, pcr, 2, unit=" pp") if (cur.orders >= MIN_N_RATE and prev.orders >= MIN_N_RATE) else None)
                if cr is not None and cur.orders < MIN_N:
                    cr_txt += " †"
                    small_cr = True
                ar, par = cur.arppu, prev.arppu
                ar_txt = with_delta(num(ar, 0), delta_pct(ar, par) if (cur.orders >= MIN_N and prev.orders >= MIN_N) else None)
                missing_user_days.update(cur.days_missing_users)
                return Row([label_m, label_p, with_delta(short_vnd(cur.re_vnd), dre), short_vnd(cur.admob) if cur.admob else DASH,
                            with_delta(num(cur.orders), dor), cr_txt, ar_txt], kind)

            for market in shown:
                parts = sorted(((k[1], v) for k, v in bm_win.items() if k[0] == market), key=lambda kv: PLATFORM_ORDER.get(kv[0], 9))
                parts = [(p, v) for p, v in parts if v[0].re_vnd or v[0].orders or v[1].re_vnd or v[1].orders]
                if not parts:
                    continue
                for i, (platform, (cur, prev)) in enumerate(parts):
                    rows.append(bm_row(market if i == 0 else "", platform, cur, prev))
                    sec1.append({"market": market, "platform": platform, "cur": asdict(cur), "prev": asdict(prev)})
                if len(parts) > 1:
                    tc, tp = S.BMWindow(), S.BMWindow()
                    for _p, (c, p) in parts:
                        for tgt, src in ((tc, c), (tp, p)):
                            tgt.re_vnd += src.re_vnd; tgt.admob += src.admob; tgt.orders += src.orders
                            tgt.users += src.users; tgt.days_with_users = max(tgt.days_with_users, src.days_with_users)
                            tgt.days_with_data = max(tgt.days_with_data, src.days_with_data); tgt.days_in_window = src.days_in_window
                    rows.append(bm_row("", f"Tổng {market}", tc, tp, "total"))
            mail.table(cols, rows)
            if small_cr:
                mail.note("† Dưới 30 đơn trong kỳ: tỉ lệ dao động mạnh, chưa đọc thành xu hướng.")
            if missing_user_days:
                days = ", ".join(f"{d:%d/%m}" for d in sorted(missing_user_days))
                notes.append(f"%CR_Tổng bỏ các ngày chưa có User tổng trong Business Metrics ({days}); Re và Số đơn vẫn tính đủ.")
            if covered and covered < win.end:
                notes.append(f"Business Metrics mới kéo tới {covered:%d/%m/%Y}.")
            if hidden_share >= 0.01:
                notes.append(f"Các market ngoài danh sách chiếm {num(hidden_share * 100, 1)}% {rank_source}, không hiển thị.")
        slices["business_metrics"] = sec1

    # ── Chi tiết funnel ──
    mail.section(heading("Chi tiết funnel theo market và platform"), "(GA4, mỗi người đếm một lần trong mỗi market × platform):")
    mail.note("% trong ngoặc = tỉ lệ từ bước trước. pp = chênh điểm phần trăm so với kỳ trước, chỉ in khi mẫu số từ 100 người ở cả hai kỳ; số người ghi kèm % chênh so với kỳ trước. Ô ĐỎ = xấu đi, ô XANH = tốt lên so với chính dòng đó tuần trước khi chênh vượt ngưỡng (bước 2: 3 pp; các bước sau: 4 pp; cuối phễu Onboarding: 5 pp).")
    hidden_small = 0
    sec2: dict[str, list] = {}
    for fid, label in FUNNELS:
        cur, prev = funnels[fid]
        mail.subheading(label)
        if cur is None:
            mail.note("Chưa có số kỳ này cho funnel này (xem mục lưu ý).")
            continue
        prev_by = {(r.market, r.platform): r for r in (prev.rows if prev else [])}
        steps = cur.steps
        # Phễu có cửa sổ theo dõi nhiều ngày: kỳ này chưa đủ ngày mà kỳ trước đã đủ thì chênh tỉ lệ bước sau luôn lệch xuống → không in chênh/không tô màu
        biased = fid == "payment_overall" and not cur.window_complete and bool(prev and prev.window_complete)
        tail = [Col("Cuối phễu", 16, "right")]
        step_w = (100 - 16 - sum(c.width for c in tail)) // len(steps)
        cols = [Col("Market · Platform", 16)] + [Col(s, step_w, "right") for s in steps] + tail
        rows = []
        keep = sorted((r for r in cur.rows if r.market in rank), key=lambda r: order_key(rank, r.market, r.platform))
        for r in keep:
            if r.users[0] < MIN_N_RATE:
                hidden_small += 1
                continue
            p = prev_by.get((r.market, r.platform))
            comparable_p = p is not None and p.users[0] >= MIN_N_RATE
            cells: list[str] = [f"{r.market} · {r.platform}"]
            for i, users in enumerate(r.users):
                if i == 0:
                    cells.append(with_delta(num(users), delta_pct(users, p.users[0]) if comparable_p else None))
                else:
                    prev_conv = r.prev_conv[i]
                    solid = p is not None and p.users[i - 1] >= MIN_N_RATE and r.users[i - 1] >= MIN_N_RATE and not biased
                    d_num = (prev_conv - p.prev_conv[i]) if solid and prev_conv is not None and p.prev_conv[i] is not None else None
                    dpp = delta_pp(prev_conv, p.prev_conv[i], unit=" pp") if solid else None
                    cells.append(toned(f"{num(users)} ({pct(prev_conv)})" + (f" {dpp}" if dpp else ""),
                                       None if cells[0] in tone_off else tone_by_delta(d_num, TONE_STEP2_PP if i == 1 else TONE_STEP_LATER_PP)))
            end_to_end = r.anchor_conv[-1]
            solid_end = p is not None and p.users[0] >= MIN_N_RATE and r.users[0] >= MIN_N_RATE and not biased
            end_d = (end_to_end - p.anchor_conv[-1]) if solid_end and end_to_end is not None and p.anchor_conv[-1] is not None else None
            end_cell = with_delta(pct(end_to_end), delta_pp(end_to_end, p.anchor_conv[-1], unit=" pp") if solid_end else None)
            cells.append(toned(end_cell, None if cells[0] in tone_off else tone_by_delta(end_d, TONE_END_PP)) if fid == "activation_onboarding" else end_cell)
            rows.append(Row(cells))
        sec2.setdefault(fid, []).extend({"market": r.market, "platform": r.platform, "users": r.users, "prev_conv": r.prev_conv, "anchor_conv": r.anchor_conv} for r in keep)
        if rows:
            mail.table(cols, rows)
        else:
            mail.note("Không có market × platform nào đủ 100 người ở bước đầu.")
        if not cur.window_complete and fid == "payment_overall":
            notes.append(f"Phễu Thanh toán (kể cả bảng paywall theo loại): GA4 mới có số tới {cur.cache_until[6:8]}/{cur.cache_until[4:6]}, người xem paywall ở cuối kỳ chưa đủ 7 ngày để bấm hay hoàn tất, nên các bước sau đang tạm tính (thường thấp hơn số cuối)."
                         + (" Tuần trước đã đủ 7 ngày nên không in chênh tỉ lệ và không tô màu các bước sau của phễu này (so sẽ lệch xuống)." if biased else ""))
    if hidden_small:
        notes.append(f"{hidden_small} dòng market × platform có dưới {MIN_N_RATE} người ở bước đầu không hiển thị trong các bảng funnel.")
    slices["funnels"] = sec2

    # ── Chi tiết paywall theo loại / nguồn ──
    cur_s, prev_s = funnels[BY_SOURCE_FUNNEL]
    mail.section(heading("Chi tiết paywall theo loại và nguồn"), "(GA4; mọi market × platform trong danh sách, mỗi nơi tối đa 4 loại có nhiều người nhất, chỉ loại từ 100 người):")
    mail.note("Cột đầu là số người vào paywall của loại đó (feature bị khoá) kèm % chênh so với tuần trước. Một người vào nhiều loại được tính ở từng loại nên không cộng các dòng. Ô đỏ/xanh: CR bước 2 xấu đi/tốt lên từ 4 pp so với chính loại đó tuần trước.")
    sec3: list[dict] = []
    if cur_s is None:
        mail.note("Chưa có số kỳ này cho phễu Thanh toán theo loại/nguồn.")
    else:
        steps = cur_s.steps
        prev_by = {(r.market, r.platform, tuple(sorted(r.dims.items()))): r for r in (prev_s.rows if prev_s else [])}
        biased_s = not cur_s.window_complete and bool(prev_s and prev_s.window_complete)
        combos = sorted({(r.market, r.platform) for r in cur_s.rows if r.market in rank},
                        key=lambda k: order_key(rank, k[0], k[1]))
        combos = [k for k in combos if sum(r.users[0] for r in cur_s.rows if (r.market, r.platform) == k) >= MIN_N_RATE]
        first_w, step_w = 18, 14
        cols = [Col("Market · Platform", 14), Col("Loại · nguồn", 22), Col(steps[0], first_w, "right")] + [Col(s, step_w, "right") for s in steps[1:]]
        cols.append(Col("Δ CR bước 2", 100 - sum(c.width for c in cols), "right"))
        rows = []
        for combo in combos:
            group = sorted((r for r in cur_s.rows if (r.market, r.platform) == combo and r.users[0] >= MIN_N_RATE), key=lambda r: -r.users[0])[:4]
            for i, r in enumerate(group):
                p = prev_by.get((r.market, r.platform, tuple(sorted(r.dims.items()))))
                label = " · ".join(v for v in r.dims.values() if v)
                views = with_delta(num(r.users[0]), delta_pct(r.users[0], p.users[0]) if p is not None and p.users[0] >= MIN_N else None)
                cells = [f"{combo[0]} · {combo[1]}" if i == 0 else "", label, views]
                cells += [f"{num(r.users[k])} ({pct(r.prev_conv[k])})" for k in range(1, len(steps))]
                ok = p is not None and p.users[0] >= MIN_N_RATE and r.users[0] >= MIN_N_RATE and not biased_s
                dtype = (r.prev_conv[1] - p.prev_conv[1]) if ok and r.prev_conv[1] is not None and p.prev_conv[1] is not None else None
                cells.append(toned((delta_pp(r.prev_conv[1], p.prev_conv[1], unit=" pp") or DASH) if ok else DASH, tone_by_delta(dtype, TONE_TYPE_PP)))
                rows.append(Row(cells))
                sec3.append({"market": r.market, "platform": r.platform, "dims": r.dims, "users": r.users,
                             "prev_users": p.users if p else None, "prev_conv": r.prev_conv})
        if rows:
            mail.table(cols, rows)
        else:
            mail.note("Không có loại paywall nào đủ 100 người.")
    slices["paywall_by_source"] = sec3

    # ── Chi tiết giữ chân & hoạt động ──
    mail.section(heading("Chi tiết giữ chân và hoạt động theo market và platform"), "(Product Performance; số tuần là xấp xỉ — xem mục Cần lưu ý; ô đỏ/xanh: R1/R7 chênh từ 4 pp, DAU chênh từ 20% so với tuần trước):")
    sec4: list[dict] = []
    ppm_win = {k: (S.ppm_window(v, win.start, win.end), S.ppm_window(v, win.prev_start, win.prev_end)) for k, v in ppm.items()}
    ppm_ok = max((c.days for (m, p), (c, _x) in ppm_win.items() if p != "App"), default=0) >= 4
    if not ppm_ok:
        last = max((r["date"] for rows_ in ppm.values() for r in rows_), default=None)
        mail.note(f"Chưa có số Product Performance cho {fmt_range(win.start, win.end, False)}" + (f": lần kéo gần nhất tới {last:%d/%m/%Y}." if last else "."))
        missing.append("Product Performance: kỳ này chưa đủ ngày (cần kéo lại Power BI)")
    else:
        cols = [Col("Market", 8), Col("Platform", 9), Col("New User", 14, "right"), Col("DAU (TB ngày)", 15, "right"),
                Col("R1 Rate", 14, "right"), Col("R7 Rate", 14, "right"), Col("DAU/MAU", 13, "right"), Col("Session/AU", 13, "right")]
        rows = []
        for market in shown:
            parts = sorted(((k[1], v) for k, v in ppm_win.items() if k[0] == market and k[1] in APP_PLATFORMS), key=lambda kv: PLATFORM_ORDER[kv[0]])
            parts = [(p, v) for p, v in parts if v[0].days]
            for i, (platform, (cur, prev)) in enumerate(parts):
                full = cur.days == win.days and prev.days == (win.prev_end - win.prev_start).days + 1
                big = cur.new_users >= MIN_N_RATE and prev.new_users >= MIN_N_RATE
                def rate(a, b, big=big):
                    shown = with_delta(pct(a * 100 if a is not None else None), delta_pp(a * 100, b * 100, unit=" pp") if (a is not None and b is not None and big) else None)
                    d = (a - b) * 100 if (a is not None and b is not None and big) else None
                    return toned(shown, None if f"{market} · {platform}" in tone_off else tone_by_delta(d, TONE_RETENTION_PP))
                rows.append(Row([
                    market if i == 0 else "", platform,
                    with_delta(num(cur.new_users), delta_pct(cur.new_users, prev.new_users) if full else None),
                    toned(with_delta(num(cur.dau_avg), delta_pct(cur.dau_avg, prev.dau_avg) if full else None),
                          None if f"{market} · {platform}" in tone_off else
                          tone_by_delta(_pct_change(cur.dau_avg, prev.dau_avg) if full and (cur.dau_avg or 0) >= MIN_DAU_TONE and (prev.dau_avg or 0) >= MIN_DAU_TONE else None, TONE_DAU_PCT)),
                    rate(cur.r1, prev.r1), rate(cur.r7, prev.r7),
                    pct(cur.dau_mau * 100) if cur.dau_mau is not None else DASH,
                    num(cur.session_au, 2),
                ]))
                sec4.append({"market": market, "platform": platform, "cur": asdict(cur), "prev": asdict(prev)})
        mail.table(cols, rows)
        notes.append("Product Performance: R1/R7 của tuần là trung bình có trọng số theo New User từng ngày (xấp xỉ, file ngày không có mẫu số thật; R7 chỉ gồm ngày cài đã đủ 7 ngày); DAU trung bình ngày; DAU/MAU lấy ngày cuối kỳ.")
        if any(c.days < win.days for (_m, _p), (c, _x) in ppm_win.items() if _m in rank and _p != "App" and c.days):
            notes.append("Product Performance chưa đủ 7 ngày ở một số dòng — các dòng đó không in Δ cho New User và DAU.")
    slices["product_performance"] = sec4

    # ── Cần lưu ý (chỉ giới hạn dữ liệu / định nghĩa; vấn đề của kỳ đã nằm ở mục Tóm tắt) ──
    mail.section(heading("Cần lưu ý khi đọc số:"))
    all_notes = notes + [f"Chưa có: {m}" for m in missing if "kỳ này" in m] + list(analysis.get("notes", []))
    mail.bullets(all_notes or ["Không có lưu ý riêng cho kỳ này."])

    sources = ["GA4 BigQuery"]
    if bm_ok:
        sources.append("Business Metrics")
    if ppm_ok:
        sources.append("Product Performance")
    mail.callout(f"Giới hạn dữ liệu: số lấy từ {', '.join(sources)}; chưa đối chiếu với nguồn ngoài. Funnel GA4 đếm người dùng riêng biệt trong từng market × platform; tên bước giữ nguyên tên event của app.")

    # ── 1. Tóm tắt (dựng sau cùng, in lên đầu) ──
    flags = detect_flags(rank, funnels, ppm_win, win)
    slices["flags"] = [{"score": round(f.score, 1), "scope": f.scope, "text": f.text} for f in flags[:15]]
    top = Email(pal, kicker="", title="", subtitle="", role=ROLE)
    top.section("1. Tóm tắt các vấn đề chính và đề xuất")
    headline = analysis.get("headline") or auto_headline(funnels, rank)
    if headline:
        top.paragraph(headline)
    issues = analysis.get("issues") or [
        {"scope": p["scope"], "seen": p["evidence"], "action": p["proposal"], "checkpoint": p["checkpoint"]}
        for p in analysis.get("proposals", [])
    ]
    if issues:
        cols = [Col("#", 4), Col("Market · Platform · Hạng mục", 16), Col("Điều đang thấy", 38), Col("Việc nên làm", 28), Col("Mốc đánh giá", 14)]
        top.table(cols, [Row([toned(str(i + 1), x.get("tone")), toned(x["scope"], x.get("tone")), x["seen"], x["action"], x["checkpoint"]]) for i, x in enumerate(issues)])
    elif flags:
        top.note("Chưa có nhận định của người phân tích; dưới đây là các điểm bất thường máy tự phát hiện theo quy tắc cố định (xem số ở các mục chi tiết).")
        top.bullets([f"{f.scope}: {f.text}" for f in flags[:5]])
    else:
        top.paragraph("Không có thay đổi nào vượt ngưỡng cảnh báo trong kỳ này.")
    if followups:
        top.section("2. Kết quả theo dõi các đề xuất đã đặt", "(đề xuất của email kỳ trước, đọc lại bằng số của kỳ này):")
        cols = [Col("Đề xuất", 32), Col("Mốc đã đặt", 14), Col("Kết quả", 36), Col("Kết luận", 18)]
        top.table(cols, [Row([f["proposal"], f["checkpoint"], f["result"], f["verdict"]]) for f in followups])
    mail.splice(summary_at, top)

    slices["notes"] = all_notes
    slices["palette_notes"] = pal.notes
    return mail, slices, missing


def main() -> int:
    ap = argparse.ArgumentParser(description="Dựng email báo cáo in-app theo tuần (chỉ dựng file, không gửi).")
    ap.add_argument("--product", "-P", required=True, help="Mã sản phẩm")
    ap.add_argument("--week", help="YYYY-MM-Wn (W1 = 01–07, W2 = 08–14, W3 = 15–21, W4 = 22–28, W5 = 29–hết tháng). Bỏ trống = khối tuần trọn mới nhất.")
    ap.add_argument("--window", help="YYYY-MM-DD:YYYY-MM-DD — khung tuần tuỳ ý (ưu tiên hơn --week); dùng khi cần khớp đúng kỳ của email Paid Ads đã gửi.")
    ap.add_argument("--label", help="Nhãn tuần khi dùng --window, vd \"W2 Oct\".")
    ap.add_argument("--analysis", help="analysis.json: {headline, issues:[{scope, seen, action, checkpoint}], notes:[...], followups:[{proposal, checkpoint, result, verdict}]} (proposals cũ vẫn được nhận)")
    ap.add_argument("--with-business", action="store_true", help="Thêm mục Doanh thu/chuyển đổi từ Business Metrics (mặc định tắt: đã có email Business Metrics riêng)")
    ap.add_argument("--out-dir", help="Thư mục ghi (mặc định: thư mục tạm của hệ điều hành)")
    args = ap.parse_args()

    code = registry.argv_product([ "--product", args.product]) or args.product
    win = parse_window(args.window, args.label) if args.window else parse_week(args.week)
    analysis = json.loads(Path(args.analysis).read_text(encoding="utf-8")) if args.analysis else None
    mail, slices, missing = build(code, win, analysis, args.with_business)

    out_dir = Path(args.out_dir) if args.out_dir else Path(tempfile.gettempdir()) / "eup_email_report" / code / f"{win.start:%Y%m%d}_{win.end:%Y%m%d}"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "email.html").write_text(mail.render_html(), encoding="utf-8")
    (out_dir / "email.txt").write_text(mail.render_text(), encoding="utf-8")
    (out_dir / "slices.json").write_text(json.dumps(slices, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(f"Tiêu đề: {mail.subject}")
    print(f"HTML: {out_dir / 'email.html'}")
    print(f"Bản chữ: {out_dir / 'email.txt'}")
    print(f"Số liệu dựng (cho người phân tích): {out_dir / 'slices.json'}")
    for line in missing:
        print(f"CHƯA CÓ: {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
