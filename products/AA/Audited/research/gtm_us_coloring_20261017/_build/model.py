# -*- coding: utf-8 -*-
"""Mô hình chi phí thử — cùng công thức với tab Phụ lục C của Google Sheet (để số trong .md khớp Sheet)."""
import math

FEE = 0.15                       # Small Business Program
FEE_ALT = 0.30                   # phí tiêu chuẩn (so sánh cạnh nhau)
PRICE_YEAR, PRICE_MONTH, PRICE_WEEK = 39.99, 9.99, 6.99
RPI_D60_MED, RPI_D60_TOP, RPI_D60_P90 = 0.55, 1.39, 3.19   # RevenueCat 2026, Bắc Mỹ (theo vùng)
LTV12_GD_GLOBAL = 0.78
NA_FACTOR = 2.0                  # Adapty: Bắc Mỹ ≈2× toàn cầu (mô tả chung nhiều category) — T4
CONV_MED, CONV_TOP, CONV_P90 = 0.028, 0.060, 0.104   # D35: 2,8%/6,0% theo địa lý người dùng; 10,4% P90 theo trụ sở nhà phát triển
TRIAL_TO_PAID_MED, TRIAL_TO_PAID_TOP = 0.342, 0.479  # RevenueCat, Bắc Mỹ
VIEW_TO_INSTALL = 0.002          # giả định; không có benchmark công khai
VIEW_TO_INSTALL_LO, VIEW_TO_INSTALL_HI = 0.001, 0.005

CPI = {                          # (thấp, cơ sở, cao, nguồn)
    "Apple Search Ads": (1.80, 3.76, 4.60, "SplitMetrics CPA 2025 = $3,76 (T3); khoảng thấp/cao: CPT÷CR và khoảng thứ cấp (T4)"),
    "Meta (Facebook/Instagram)": (2.50, 3.50, 4.50, "RocketShip HQ (T3, nguồn không nêu dataset, độ tin Thấp)"),
    "TikTok": (1.50, 2.35, 3.20, "RocketShip HQ (T3, nguồn không nêu dataset, độ tin Thấp)"),
    "Pinterest": (2.20, 3.10, 4.00, "RocketShip HQ (T3, nguồn không nêu dataset, độ tin Thấp)"),
}
CPI_MIN = min(v[0] for v in CPI.values())
CPI_MAX = max(v[2] for v in CPI.values())

CREATOR_FEE = {"nano": 134.0, "micro": 150.0, "mid": 417.0}
CREATOR_QTY = {"thấp": (6, 4, 0), "cơ sở": (10, 6, 1), "cao": (16, 10, 3)}   # (nano, micro, mid)

ASA_DAYS = {"thấp": (14, 30), "cơ sở": (28, 50), "cao": (28, 100)}   # (ngày, trần ngày USD)

OTHER = {   # (thấp, cơ sở, cao) — giả định kế hoạch
    "P1 ASO + thử nghiệm trang + lịch sự kiện (sản xuất ngoài)": (0, 1500, 3000),
    "P5 Học creative trả phí (Meta/TikTok)": (1500, 3000, 5000),
}
DEFAULT_ON = {"P1": True, "P2": True, "P4": False, "P5": False}   # P4/P5 mặc định TẮT; chỉ mở qua cổng


def net_payer_year(fee=FEE):
    return PRICE_YEAR * (1 - fee)


def net_rpi(fee=FEE):
    return {
        "D60 trung vị Bắc Mỹ (RevenueCat)": RPI_D60_MED * (1 - fee),
        "D60 top quartile Bắc Mỹ (RevenueCat)": RPI_D60_TOP * (1 - fee),
        "D60 P90 Bắc Mỹ (RevenueCat)": RPI_D60_P90 * (1 - fee),
        "12 tháng Graphics & Design toàn cầu (Adapty)": LTV12_GD_GLOBAL * (1 - fee),
        "12 tháng Bắc Mỹ ≈2× toàn cầu (Adapty, T4)": LTV12_GD_GLOBAL * NA_FACTOR * (1 - fee),
    }


def rpi_na12(fee=FEE):
    return LTV12_GD_GLOBAL * NA_FACTOR * (1 - fee)


def rpi_med(fee=FEE):
    return RPI_D60_MED * (1 - fee)


def breakeven_conv(cpi, fee=FEE):
    return cpi / net_payer_year(fee)


def breakeven_trial(cpi, trial_to_paid, fee=FEE):
    return breakeven_conv(cpi, fee) / trial_to_paid


def creators_cost(level):
    n, m, d = CREATOR_QTY[level]
    return n * CREATOR_FEE["nano"] + m * CREATOR_FEE["micro"] + d * CREATOR_FEE["mid"]


def asa_cost(level):
    d, cap = ASA_DAYS[level]
    return d * cap


def budgets():
    rows = []
    rows.append(("P1 ASO + thử nghiệm trang + lịch sự kiện (sản xuất ngoài)",) + OTHER["P1 ASO + thử nghiệm trang + lịch sự kiện (sản xuất ngoài)"])
    rows.append(("P2 Creator trả phí (nano/micro/mid)", creators_cost("thấp"), creators_cost("cơ sở"), creators_cost("cao")))
    rows.append(("P4 Apple Search Ads ý định cao (mặc định TẮT)", asa_cost("thấp"), asa_cost("cơ sở"), asa_cost("cao")))
    rows.append(("P5 Học creative trả phí Meta/TikTok (mặc định TẮT)",) + OTHER["P5 Học creative trả phí (Meta/TikTok)"])
    return rows


def totals(default_only=False):
    b = budgets()
    if default_only:
        b = [x for x in b if DEFAULT_ON[x[0].split()[0]]]
    return [sum(x[i] for x in b) for i in (1, 2, 3)]


def n_single_prop(p_null, p_alt, z_a=1.96, z_b=0.8416):
    """Cỡ mẫu một nhánh để phân biệt p_null với p_alt (mức tin 95% hai phía, power 80%)."""
    return ((z_a * math.sqrt(p_null * (1 - p_null)) + z_b * math.sqrt(p_alt * (1 - p_alt))) / (p_alt - p_null)) ** 2


def ppo_n(p, rel):
    """n mỗi nhánh ≈ 16·p(1−p)/δ², δ = p·rel."""
    return 16 * p * (1 - p) / (p * rel) ** 2


N_REJECT_10 = math.ceil(n_single_prop(0.10, 0.06))          # bác "hoà vốn ở 10%" khi tỉ lệ thật là 6%


def learn_cost(spend, cpi, fee=FEE):
    inst = spend / cpi
    return inst, inst * rpi_med(fee), inst * rpi_na12(fee)


if __name__ == "__main__":
    print(net_rpi(), net_payer_year(), net_payer_year(FEE_ALT))
    for r in budgets():
        print(r)
    print("total", totals(), "default", totals(True), "N_REJECT_10", N_REJECT_10, "CPI range", CPI_MIN, CPI_MAX)
    print("BE conv 1.50/4.60", breakeven_conv(1.50), breakeven_conv(4.60), "CPI 3.40 ->", breakeven_conv(3.40))
    print("trial need 10%:", 0.10 / TRIAL_TO_PAID_TOP, 0.10 / TRIAL_TO_PAID_MED)
    print("P4", learn_cost(1400, 3.76), learn_cost(1400, 3.76, FEE_ALT))
    print("P5", learn_cost(3000, 3.50), learn_cost(3000, 3.50, FEE_ALT))
