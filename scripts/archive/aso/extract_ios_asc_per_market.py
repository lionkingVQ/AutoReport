"""Extract iOS App Store Connect metrics per market per source.

Sources: StoreSearch, Browse, AppReferrer, WebReferrer
Metrics: Impression, ProductPageView, Install
Markets: JP (Japon), TW (Taïwan), VN (Vietnam), ID (Indonésie), US (États-Unis)

Periods:
- T3_2026 (01-31/03/2026)
- T2_2026 (01-28/02/2026) — PoP
- T3_2025 (01-31/03/2025) — YoY

Output: wide CSV per metric.
"""
from pathlib import Path
import pandas as pd

ASC_ROOT = Path("Raw Data/UA/ASO/App Store Connect")

MARKET_FR = {
    "JP": "Japon",
    "TW": "Taïwan",
    "VN": "Vietnam",
    "ID": "Indonésie",
    "US": "États-Unis",
}
SOURCES = ["StoreSearch", "Browse", "AppReferrer", "WebReferrer"]
METRICS = {
    "Impression": "Impression",
    "ProductPageView": "ProductPageView",
    "Install": "Install",
}
PERIODS = [
    ("T3_2026", "2026-03-01", "2026-03-31"),
    ("T2_2026", "2026-02-01", "2026-02-28"),
    ("T3_2025", "2025-03-01", "2025-03-31"),
]


def load_asc(metric_folder: str, source: str) -> pd.DataFrame:
    path = ASC_ROOT / metric_folder / f"{metric_folder}_iOS_{source}_2025_Q1-2026.csv"
    df = pd.read_csv(path, skiprows=4)
    df["Date"] = pd.to_datetime(df.iloc[:, 0], format="%d/%m/%Y", errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df


def sum_market_period(df: pd.DataFrame, market_fr: str, start: str, end: str) -> int:
    # Find column by market French name (matches any col ending with " - {market_fr}")
    cols = [c for c in df.columns if c.endswith(f"- {market_fr}")]
    if not cols:
        return 0
    col = cols[0]
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    return int(pd.to_numeric(df.loc[mask, col], errors="coerce").fillna(0).sum())


def main():
    rows = []
    for metric_name, metric_folder in METRICS.items():
        for source in SOURCES:
            df = load_asc(metric_folder, source)
            for market, market_fr in MARKET_FR.items():
                for period_label, s, e in PERIODS:
                    val = sum_market_period(df, market_fr, s, e)
                    rows.append({
                        "metric": metric_name,
                        "source": source,
                        "market": market,
                        "period": period_label,
                        "value": val,
                    })
    out = pd.DataFrame(rows)
    # Pivot: metric × source × market → 3 period columns
    wide = out.pivot_table(
        index=["metric", "source", "market"],
        columns="period",
        values="value",
        aggfunc="sum",
    ).reset_index()
    # Compute deltas
    wide["PoP_abs"] = wide["T3_2026"] - wide["T2_2026"]
    wide["PoP_pct"] = (wide["PoP_abs"] / wide["T2_2026"].replace(0, pd.NA) * 100).round(1)
    wide["YoY_abs"] = wide["T3_2026"] - wide["T3_2025"]
    wide["YoY_pct"] = (wide["YoY_abs"] / wide["T3_2025"].replace(0, pd.NA) * 100).round(1)
    print(wide.to_csv(index=False))


if __name__ == "__main__":
    main()
