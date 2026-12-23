#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phân tích Magic Number từ bảng cấp user (output của magic_number_bigquery.sql).

Tìm magic number THẬT theo 3 bước:
  1. Quét ngưỡng N cho từng hành vi -> retention (w1, w4) của nhóm >=N vs <N.
  2. Tìm "điểm gãy khúc" (kink): ngưỡng có mức tăng retention biên lớn nhất.
  3. Khử confounder: hồi quy logistic retained_w4 ~ behavior_flag + active_days + platform + country
     -> chỉ giữ hành vi còn ý nghĩa SAU khi kiểm soát tần suất/intent.

Cách chạy:
  pip install pandas numpy statsmodels --break-system-packages
  python products/MA/scripts/analyze_magic_number.py "products/MA/Raw Data/Product Performance Metrics/magic_number_userlevel.csv"

Output: in bảng ra console + ghi products/MA/Reports/Business/magic-number-findings_<date>.md
"""
import sys, os, datetime
import numpy as np
import pandas as pd

BEHAVIORS = [
    "active_days_d0_6", "dict_query_d0_6", "notebook_save_d0_6", "login_d0_6",
    "study_d0_6", "jlpt_test_d0_6", "quiz_d0_6", "ai_d0_6", "news_d0_6",
    "flashcard_d0_6", "translate_d0_6",
]
THRESHOLDS = [1, 2, 3, 4, 5, 6, 8, 10, 13, 21]
OUTCOME = "retained_w4"          # đổi sang retained_w1 nếu muốn week-1
MIN_GROUP = 200                  # cỡ nhóm tối thiểu để con số đáng tin


def threshold_scan(df, col, outcome=OUTCOME):
    rows = []
    base = df[outcome].mean()
    for n in THRESHOLDS:
        hi = df[df[col] >= n]
        lo = df[df[col] < n]
        if len(hi) < MIN_GROUP or len(lo) < MIN_GROUP:
            continue
        rows.append({
            "threshold": n,
            "users_ge": len(hi),
            "ret_ge": hi[outcome].mean(),
            "ret_lt": lo[outcome].mean(),
            "lift_abs": hi[outcome].mean() - lo[outcome].mean(),
            "lift_x": (hi[outcome].mean() / lo[outcome].mean()) if lo[outcome].mean() > 0 else np.nan,
        })
    return pd.DataFrame(rows)


def find_kink(scan):
    """Điểm gãy khúc = ngưỡng có lift tuyệt đối lớn nhất so với baseline (nhỏ nhất phải đủ user)."""
    if scan.empty:
        return None
    return scan.loc[scan["lift_abs"].idxmax()].to_dict()


def confounder_check(df, col, n, outcome=OUTCOME):
    """Hồi quy logistic: outcome ~ (behavior>=n) + active_days + platform + country.
       Trả hệ số + p-value của flag hành vi (sau kiểm soát)."""
    try:
        import statsmodels.formula.api as smf
    except ImportError:
        return {"note": "statsmodels chưa cài; bỏ qua khử confounder"}
    d = df.copy()
    d["flag"] = (d[col] >= n).astype(int)
    d["plat"] = d["platform"].astype(str)
    d["ctry"] = d["country"].astype(str)
    ctrl = "active_days_d0_6" if col != "active_days_d0_6" else "dict_query_d0_6"
    try:
        m = smf.logit(f"{outcome} ~ flag + {ctrl} + C(plat) + C(ctry)", data=d).fit(disp=0)
        return {"coef_flag": m.params.get("flag"), "p_flag": m.pvalues.get("flag"),
                "odds_ratio": float(np.exp(m.params.get("flag")))}
    except Exception as e:
        return {"note": f"logit lỗi: {e}"}


def main(path):
    df = pd.read_csv(path)
    df = df.dropna(subset=["platform"])
    for c in BEHAVIORS + [OUTCOME, "retained_w1"]:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)

    lines = [f"# Business — Magic Number findings (data-driven)\n",
             f"> Nguồn: `{os.path.basename(path)}` | n_users = {len(df):,} | "
             f"baseline {OUTCOME} = {df[OUTCOME].mean():.4f} | Ngày: {datetime.date.today()}\n",
             "\n---\n"]
    print(lines[0]); print(f"n_users={len(df):,}  baseline {OUTCOME}={df[OUTCOME].mean():.4f}")

    results = []
    for col in BEHAVIORS:
        if col not in df.columns:
            continue
        scan = threshold_scan(df, col)
        kink = find_kink(scan)
        if not kink:
            continue
        conf = confounder_check(df, col, int(kink["threshold"]))
        results.append((col, kink, conf, scan))

    # xếp theo lift tuyệt đối sau khi có kink
    results.sort(key=lambda r: r[1]["lift_abs"], reverse=True)

    lines.append("## Bảng magic number (xếp theo lift retention tuyệt đối)\n\n")
    lines.append("| Hành vi | Ngưỡng N | % user đạt | Ret≥N | Ret<N | Lift tuyệt đối | Lift × | OR sau khử confounder | p |\n")
    lines.append("|---|---|---|---|---|---|---|---|---|\n")
    for col, kink, conf, scan in results:
        pct = 100 * kink["users_ge"] / len(df)
        orr = conf.get("odds_ratio")
        pval = conf.get("p_flag")
        lines.append(
            f"| {col} | ≥{int(kink['threshold'])} | {pct:.1f}% | {kink['ret_ge']:.3f} | "
            f"{kink['ret_lt']:.3f} | +{kink['lift_abs']:.3f} | {kink['lift_x']:.2f}× | "
            f"{('%.2f'%orr) if orr else '—'} | {('%.3g'%pval) if pval is not None else '—'} |\n")
        print(f"{col:22s} N>={int(kink['threshold']):<3d} lift +{kink['lift_abs']:.3f} "
              f"({kink['lift_x']:.2f}x)  OR={orr if orr else '—'}")

    lines.append("\n**Đọc kết quả:** magic number THẬT = hành vi có lift cao **và** OR>1 với p<0.05 "
                 "(còn ý nghĩa sau khi kiểm soát active_days + platform + country). "
                 "Hành vi lift cao nhưng OR≈1/p lớn = chỉ là proxy của intent, KHÔNG phải đòn bẩy nhân quả.\n")

    # chi tiết đường cong từng hành vi
    lines.append("\n---\n## Đường cong ngưỡng chi tiết\n")
    for col, kink, conf, scan in results:
        lines.append(f"\n### {col}\n\n| N | users≥N | ret≥N | ret<N | lift |\n|---|---|---|---|---|\n")
        for _, r in scan.iterrows():
            lines.append(f"| {int(r['threshold'])} | {int(r['users_ge']):,} | {r['ret_ge']:.3f} | "
                         f"{r['ret_lt']:.3f} | +{r['lift_abs']:.3f} |\n")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Reports", "Business",
                       f"magic-number-findings_{datetime.date.today().strftime('%Y%m%d')}.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print(f"\n→ Đã ghi: {out}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Dùng: python scripts/analyze_magic_number.py <path_to_csv>")
        sys.exit(1)
    main(sys.argv[1])
