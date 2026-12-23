"""Score User Quality Scorecard extracts using self-trailing baselines.

Pure compute: reads CSV extracts + config only. It does not call BigQuery.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from statistics import median
from typing import Any

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, load_product_json, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DEFAULT_CONFIG = "config/user_quality_scorecard.json"
DATA_DIR = raw_dir("GA4", "user_quality", code=PROJECT)


@dataclass(frozen=True)
class MetricSpec:
    column: str
    dimension: str
    higher_is_better: bool = True
    maturity_field: str | None = None


BASE_METRICS = [
    MetricSpec("onboarding_completion_rate", "engagement", True, "maturity_engagement"),
    MetricSpec("engaged_session_rate", "engagement", True, "maturity_engagement"),
    MetricSpec("sessions_per_user_7d", "engagement", True, "maturity_engagement"),
    MetricSpec("depth_core_action_distinct_median_7d", "engagement", True, "maturity_engagement"),
    MetricSpec("median_session_duration_sec_7d", "engagement", True, "maturity_engagement"),
    MetricSpec("first_open_rate", "engagement", True, "maturity_engagement"),
    MetricSpec("activation_rate", "activation", True, "maturity_activation"),
    MetricSpec("time_to_activation_median_hours", "activation", False, "maturity_activation"),
    MetricSpec("activation_touch_rate", "activation", True, "maturity_activation"),
    MetricSpec("paid_cr", "monetization", True, "maturity_monetization"),
    MetricSpec("trial_start_rate", "monetization", True, "maturity_monetization"),
    MetricSpec("arppu", "monetization", True, "maturity_monetization"),
    MetricSpec("refund_rate", "monetization", False, "maturity_monetization"),
]

DIMENSIONS = ("engagement", "activation", "retention", "monetization")


def configure_windows_utf8() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8")


def repo_path(path_text: str, *, must_exist: bool = False) -> Path:
    path = Path(path_text)
    if path.is_absolute():
        raise ValueError(f"Use a repo-relative path, not an absolute path: {path_text}")
    resolved = (REPO_ROOT / path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"Path escapes repo root: {path_text}") from exc
    if must_exist and not resolved.exists():
        raise FileNotFoundError(f"Path not found: {path_text}")
    return resolved


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")


def load_config(path_text: str) -> dict[str, Any]:
    return load_product_json(repo_path(path_text, must_exist=True))


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def to_float(value: Any) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        parsed = float(text)
    except ValueError:
        return None
    if math.isnan(parsed) or math.isinf(parsed):
        return None
    return parsed


def to_int(value: Any) -> int:
    parsed = to_float(value)
    return int(parsed) if parsed is not None else 0


def truthy(value: Any) -> bool:
    return str(value).strip().lower() in {"true", "1", "yes", "y"}


def parse_date(value: str) -> datetime:
    return datetime.strptime(str(value), "%Y%m%d")


def score_from_index(index: float | None, bands: list[dict[str, Any]]) -> float | None:
    if index is None or math.isnan(index) or math.isinf(index):
        return None
    for band in sorted(bands, key=lambda item: float(item["min"]), reverse=True):
        if index >= float(band["min"]):
            return float(band["score"])
    return None


def tier_from_score(score: float, tiers: list[dict[str, Any]]) -> str:
    for tier in sorted(tiers, key=lambda item: float(item["min"]), reverse=True):
        if score >= float(tier["min"]):
            return str(tier["tier"])
    return "D"


def metric_specs(config: dict[str, Any], columns: set[str]) -> list[MetricSpec]:
    specs = list(BASE_METRICS)
    retention = config.get("retention") or {}
    for point in retention.get("points_days", []):
        day = int(point)
        specs.append(MetricSpec(f"retention_d{day}_rate", "retention", True, f"maturity_retention_d{day}"))
        specs.append(
            MetricSpec(
                f"activated_retention_d{day}_rate",
                "retention",
                True,
                f"maturity_retention_d{day}",
            )
        )
    flatness = retention.get("flatness_pair")
    if isinstance(flatness, list) and len(flatness) == 2:
        low, high = int(flatness[0]), int(flatness[1])
        specs.append(
            MetricSpec(
                f"retention_curve_flatness_d{high}_d{low}",
                "retention",
                True,
                f"maturity_retention_d{high}",
            )
        )
    return [spec for spec in specs if spec.column in columns]


def metric_weight(config: dict[str, Any], spec: MetricSpec) -> float:
    weights = config.get("submetric_weights") or {}
    dim_weights = weights.get(spec.dimension)
    if isinstance(dim_weights, dict) and spec.column in dim_weights:
        return float(dim_weights[spec.column])
    return 0.0


def metric_index(value: float | None, baseline: float | None, higher_is_better: bool) -> float | None:
    if value is None or baseline is None:
        return None
    if value < 0 or baseline < 0:
        return None
    if higher_is_better:
        if baseline == 0:
            return 1.0 if value == 0 else None
        return value / baseline
    if value == 0:
        return 1.0 if baseline == 0 else None
    return baseline / value


def extract_period_from_name(path: Path) -> tuple[str, str] | None:
    match = re.search(r"_(\d{8})_(\d{8})\.csv$", path.name)
    if not match:
        return None
    return match.group(1), match.group(2)


def load_history(current_path: Path, current_rows: list[dict[str, str]]) -> list[tuple[Path, dict[str, str]]]:
    if not current_rows:
        return []
    market = current_rows[0].get("market")
    platform = current_rows[0].get("platform")
    pattern = f"uqs_{market}_{platform}_*.csv"
    history: list[tuple[Path, dict[str, str]]] = []
    for path in DATA_DIR.glob(pattern):
        if path.resolve() == current_path.resolve():
            continue
        if path.name.endswith("_score.csv"):
            continue
        if extract_period_from_name(path) is None:
            continue
        try:
            rows = load_csv(path)
        except Exception:
            continue
        for row in rows:
            history.append((path, row))
    return history


def trailing_rows_for(
    row: dict[str, str],
    history: list[tuple[Path, dict[str, str]]],
    current_start: str,
    trailing_periods: int,
) -> list[dict[str, str]]:
    channel = row.get("channel_key") or ""
    objective = row.get("objective_key") or "aggregate"
    market = row.get("market") or ""
    platform = row.get("platform") or ""
    candidates: list[tuple[str, dict[str, str]]] = []
    for path, hist in history:
        period = extract_period_from_name(path)
        if period is None:
            continue
        _, hist_end = period
        if hist_end >= current_start:
            continue
        if hist.get("market") != market or hist.get("platform") != platform:
            continue
        if hist.get("channel_key") != channel:
            continue
        hist_objective = hist.get("objective_key") or "aggregate"
        if hist_objective != objective:
            continue
        if to_int(hist.get("n_install")) <= 0:
            continue
        candidates.append((hist_end, hist))
    candidates.sort(key=lambda item: item[0], reverse=True)
    return [hist for _, hist in candidates[:trailing_periods]]


def baselines_for(specs: list[MetricSpec], trailing_rows: list[dict[str, str]]) -> dict[str, float]:
    baselines: dict[str, float] = {}
    for spec in specs:
        values = [to_float(row.get(spec.column)) for row in trailing_rows]
        clean = [value for value in values if value is not None]
        if clean:
            baselines[spec.column] = float(median(clean))
    return baselines


def dimension_scores(
    row: dict[str, str],
    specs: list[MetricSpec],
    baselines: dict[str, float],
    config: dict[str, Any],
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    bands = config["index_bands"]
    by_dim: dict[str, dict[str, Any]] = {
        dim: {"score_sum": 0.0, "index_sum": 0.0, "weight_sum": 0.0, "metrics": 0, "pending": False}
        for dim in DIMENSIONS
    }
    notes: list[str] = []
    for spec in specs:
        if spec.maturity_field and spec.maturity_field in row and not truthy(row.get(spec.maturity_field)):
            by_dim[spec.dimension]["pending"] = True
            notes.append(f"{spec.dimension}:tam_tinh")
            continue
        baseline = baselines.get(spec.column)
        value = to_float(row.get(spec.column))
        index = metric_index(value, baseline, spec.higher_is_better)
        subscore = score_from_index(index, bands)
        weight = metric_weight(config, spec)
        if weight <= 0:
            notes.append(f"{spec.column}:weight_0_or_missing")
            continue
        if index is None or subscore is None:
            continue
        item = by_dim[spec.dimension]
        item["score_sum"] += subscore * weight
        item["index_sum"] += index * weight
        item["weight_sum"] += weight
        item["metrics"] += 1

    output: dict[str, dict[str, Any]] = {}
    dim_weights = config["weights"]
    for dim in DIMENSIONS:
        item = by_dim[dim]
        if item["weight_sum"] <= 0:
            output[dim] = {
                "subscore": None,
                "weighted_score": None,
                "index": None,
                "metrics": item["metrics"],
                "pending": item["pending"],
            }
            continue
        subscore = item["score_sum"] / item["weight_sum"]
        avg_index = item["index_sum"] / item["weight_sum"]
        output[dim] = {
            "subscore": subscore,
            "weighted_score": subscore * float(dim_weights.get(dim, 0)) / 100.0,
            "index": avg_index,
            "metrics": item["metrics"],
            "pending": item["pending"],
        }
    return output, sorted(set(notes))


def classify(
    row: dict[str, str],
    dim: dict[str, dict[str, Any]],
    baselines: dict[str, float],
    trailing_count: int,
    config: dict[str, Any],
) -> dict[str, Any]:
    baseline_cfg = config["baseline"]
    min_trailing = int(baseline_cfg.get("min_trailing_periods", 2))
    n_install = to_int(row.get("n_install"))
    min_n = int(config["min_cohort_n"])
    scope = row.get("scoring_scope") or "full"
    pending_dims = [name for name, item in dim.items() if item.get("pending")]
    unavailable_dims = [name for name, item in dim.items() if item.get("weighted_score") is None]
    score_values = [item["weighted_score"] for item in dim.values() if item["weighted_score"] is not None]
    final_score = sum(score_values) if score_values else None

    flags: list[str] = []
    bootstrapping = trailing_count < min_trailing
    if bootstrapping:
        flags.append("bootstrapping_chua_du_lich_su")
    if n_install < min_n:
        flags.append("mau_mong")
    if pending_dims:
        flags.append("tam_tinh:" + ",".join(pending_dims))
    if scope == "engagement_only":
        flags.append("ios_engagement_only")

    onboarding = to_float(row.get("onboarding_completion_rate"))
    onboarding_baseline = baselines.get("onboarding_completion_rate")
    validity_cfg = config["validity_funnel"]
    junk = False
    if onboarding is not None:
        abs_floor = float(validity_cfg.get("junk_flag_abs_floor", 0.0))
        if onboarding < abs_floor:
            junk = True
        ratio = float(validity_cfg.get("junk_flag_ratio", 0.5))
        if onboarding_baseline is not None and onboarding < ratio * onboarding_baseline:
            junk = True
    if junk:
        flags.append("junk_channel")

    divergence = False
    divergence_reason = ""
    alarm_cfg = config.get("divergence_alarm") or {}
    paywall = to_float(row.get("paywall_reach_rate"))
    paywall_baseline = baselines.get("paywall_reach_rate")
    if alarm_cfg.get("enabled") and paywall is not None and paywall_baseline is not None:
        ratio = float(alarm_cfg.get("fire_if_monetization_intent_below_self_trailing_ratio", 0.5))
        if paywall < ratio * paywall_baseline:
            divergence = True
            divergence_reason = "paywall_reach_below_self_trailing"
            flags.append("divergence_alarm")

    if final_score is None:
        tier = "N/A"
    elif scope == "engagement_only":
        tier = "N/A_iOS_engagement_only"
    elif bootstrapping:
        tier = "N/A_bootstrapping"
    elif n_install < min_n:
        tier = "N/A_mau_mong"
    elif pending_dims or unavailable_dims:
        tier = "N/A_tam_tinh"
    elif junk:
        tier = "D"
    else:
        tier = tier_from_score(final_score, config["tiers"])

    return {
        "final_uqs": final_score,
        "tier": tier,
        "flags": ",".join(flags) if flags else "OK",
        "junk_flag": junk,
        "divergence_alarm": divergence,
        "divergence_reason": divergence_reason,
        "trailing_count": trailing_count,
        "baseline_mode": baseline_cfg.get("mode", "self_trailing"),
    }


def make_results(current_path: Path, rows: list[dict[str, str]], config: dict[str, Any]) -> list[dict[str, Any]]:
    if not rows:
        return []
    current_start = rows[0].get("cohort_start_date") or ""
    history = load_history(current_path, rows)
    specs = metric_specs(config, set(rows[0].keys()))
    trailing_periods = int(config["baseline"].get("trailing_periods", 3))
    results: list[dict[str, Any]] = []
    for row in rows:
        trailing = trailing_rows_for(row, history, current_start, trailing_periods)
        baselines = baselines_for(specs, trailing)
        dim, notes = dimension_scores(row, specs, baselines, config)
        classified = classify(row, dim, baselines, len(trailing), config)
        result: dict[str, Any] = {
            "market": row.get("market"),
            "platform": row.get("platform"),
            "cohort_start_date": row.get("cohort_start_date"),
            "cohort_end_date": row.get("cohort_end_date"),
            "channel_key": row.get("channel_key"),
            "objective_key": row.get("objective_key") or "aggregate",
            "n_install": row.get("n_install"),
            "baseline_mode": classified["baseline_mode"],
            "trailing_periods_used": classified["trailing_count"],
            "final_uqs": None if classified["final_uqs"] is None else round(float(classified["final_uqs"]), 2),
            "tier": classified["tier"],
            "flags": classified["flags"],
            "junk_flag": classified["junk_flag"],
            "divergence_alarm": classified["divergence_alarm"],
            "divergence_reason": classified["divergence_reason"],
            "retention_definition": row.get("retention_definition"),
            "metric_notes": ";".join(notes),
        }
        for dimension in DIMENSIONS:
            item = dim[dimension]
            result[f"{dimension}_index"] = None if item["index"] is None else round(float(item["index"]), 4)
            result[f"{dimension}_subscore"] = None if item["subscore"] is None else round(float(item["subscore"]), 2)
            result[f"{dimension}_points"] = None if item["weighted_score"] is None else round(float(item["weighted_score"]), 2)
        for spec in specs:
            if spec.column in baselines:
                result[f"baseline_{spec.column}"] = round(float(baselines[spec.column]), 10)
        results.append(result)
    return results


def fmt_value(value: Any) -> str:
    if value is None:
        return "N/A"
    if isinstance(value, float):
        return f"{value:.2f}"
    return str(value)


def print_table(rows: list[dict[str, Any]]) -> None:
    fields = [
        "channel_key",
        "objective_key",
        "n_install",
        "trailing_periods_used",
        "final_uqs",
        "tier",
        "engagement_index",
        "activation_index",
        "retention_index",
        "monetization_index",
        "flags",
    ]
    if not rows:
        print("(no rows)")
        return
    widths = {field: len(field) for field in fields}
    for row in rows:
        for field in fields:
            widths[field] = min(max(widths[field], len(fmt_value(row.get(field)))), 38)
    header = " | ".join(field.ljust(widths[field]) for field in fields)
    divider = "-+-".join("-" * widths[field] for field in fields)
    print(header)
    print(divider)
    for row in rows:
        print(" | ".join(fmt_value(row.get(field))[: widths[field]].ljust(widths[field]) for field in fields))


def write_output(path_text: str, rows: list[dict[str, Any]]) -> None:
    path = repo_path(path_text)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() == ".json":
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Output written: {rel(path)}", file=sys.stderr)
        return
    fields = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Output written: {rel(path)}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Compute UQS scores from a GA4 user_quality_extract CSV.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("extract_csv", help="Repo-relative extract CSV from scripts/user_quality_extract.py.")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help=f"Repo-relative config path. Default: {DEFAULT_CONFIG}.")
    parser.add_argument("--out", help="Repo-relative CSV or JSON output path.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()
    try:
        config = load_config(args.config)
        current_path = repo_path(args.extract_csv, must_exist=True)
        rows = load_csv(current_path)
        results = make_results(current_path, rows, config)
        print_table(results)
        if args.out:
            write_output(args.out, results)
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
