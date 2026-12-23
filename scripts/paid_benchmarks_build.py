#!/usr/bin/env python3
"""Sinh bảng benchmark paid ads TỪ DATA THẬT — thay cho bảng chép tay trong playbook.

Vì sao có script này (docs/plan-product-agnostic-migration.md, P3-3):
4 playbook paid ads đang chứa bảng benchmark **chép tay**, và `SKILL.md` +
`campaign-scoring.md` ra lệnh dùng chính bảng đó làm chuẩn chấm creative/campaign.
Hai vấn đề chồng nhau:
  1. Số đo của một tài khoản nằm trong tài liệu dùng chung → sản phẩm khác chấm
     theo số của sản phẩm hiện tại mà tưởng đang tự so với mình.
  2. Bảng chép tay thì cũ dần mà không ai biết cũ bao nhiêu.

Script này **import lại chính hàm nạp/tính của từng engine** (không viết lại công
thức — viết lại là sinh nguồn số thứ hai), rồi ghi ra:
  - knowledge-base/insights/paid-ads-benchmarks.json  (máy đọc)
  - knowledge-base/insights/paid-ads-benchmarks.md    (người đọc)

Mọi dòng mang `n_days` + cờ `low_volume` để máy tự loại nhóm ít dữ liệu — trước đây
quy tắc này chỉ là một câu văn xuôi trong tài liệu.

CLI:
    python scripts/paid_benchmarks_build.py --period 2026-01:2026-07-22
    python scripts/paid_benchmarks_build.py --period 2026-06 --channels asa,meta
    python scripts/paid_benchmarks_build.py --period 2026-06 --stdout
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

from registry import market_codes, project_code  # noqa: E402
from product import file_prefix, focus, kb_dir, paid_spine_read_path, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

OUT_JSON = kb_dir("insights", "paid-ads-benchmarks.json", code=PROJECT)
OUT_MD = kb_dir("insights", "paid-ads-benchmarks.md", code=PROJECT)

# Ngưỡng dữ liệu tối thiểu để một dòng được coi là đủ tin (dưới ngưỡng → low_volume).
MIN_IMPRESSIONS = 2000
MIN_DAYS = 7


def _safe(fn, *a, **kw):
    try:
        return fn(*a, **kw)
    except Exception as exc:  # engine thiếu data / thiếu file → ghi lại, không chết cả lượt
        return exc


def _rate(num, den):
    try:
        return round(float(num) / float(den), 6) if float(den) else None
    except Exception:
        return None


def build_asa(period: str) -> dict:
    import asa_funnel_decomp as e

    path = e.newest_file(f"asa_campaign_daily_usd_{project_code()}_*.csv")
    if path is None:
        return {"error": "không thấy file data ASA"}
    windows = e.derive_windows(period, "pop")
    res = e.load_daily(path, windows, market="all", group_by="type")
    cur = windows["period"]
    n_days = (cur.end - cur.start).days + 1
    rows = []
    for key, m in sorted(res.windows.get("period", {}).items()):
        impr = getattr(m, "impressions", 0) or 0
        rows.append({
            "tier": key,
            "spend": float(getattr(m, "spend", 0) or 0),
            "impression": impr,
            "tap": getattr(m, "taps", None),
            "install": getattr(m, "installs", None),
            "ttr": _rate(getattr(m, "taps", 0), impr),
            "install_per_impr": _rate(getattr(m, "installs", 0), impr),
            "cpa": _rate(getattr(m, "spend", 0), getattr(m, "installs", 0)),
            "n_days": n_days,
            "low_volume": impr < MIN_IMPRESSIONS or n_days < MIN_DAYS,
        })
    total = sum(r["spend"] for r in rows) or 1
    for r in rows:
        r["spend_share"] = round(r["spend"] / total, 4)
    return {"source_file": path.name, "window": f"{cur.start}..{cur.end}", "currency": e.CURRENCY, "rows": rows}


def build_meta(period: str) -> dict:
    import meta_ads_funnel_decomp as e

    # Nhánh `e.newest_file(...)` cũ LUÔN trả None — chỉ `asa_funnel_decomp` có hàm đó,
    # engine Meta thì không — nên đường đọc này thực chất chưa bao giờ chạy qua nó.
    path = paid_spine_read_path("fb", PROJECT)
    if not Path(path).exists():
        return {"error": "không thấy spine Meta"}
    windows = e.derive_windows(period, "pop")
    cur = windows["period"]
    n_days = (cur.end - cur.start).days + 1
    out = []
    for mk in market_codes():
        # Tên nền tảng theo đúng cách spine Meta ghi (không phải cách project gọi)
        for plat in ("iOS", "Android"):
            res = _safe(e.load_spine, Path(path), windows, market=mk, platform=plat,
                        row_type="install", group_by="ALL")
            if isinstance(res, Exception):
                continue
            m = (res.windows.get("period") or {}).get("ALL")
            if m is None:
                continue
            impr = getattr(m, "impressions", 0) or 0
            spend = float(getattr(m, "spend", 0) or 0)
            if spend <= 0 and impr <= 0:
                continue
            out.append({
                "market": mk,
                "platform": plat,
                "spend": spend,
                "impression": impr,
                "install": getattr(m, "installs", None),
                "cpm": _rate(spend * 1000, impr),
                "ipm": _rate((getattr(m, "installs", 0) or 0) * 1000, impr),
                "cpi": _rate(spend, getattr(m, "installs", 0)),
                "ctr": _rate(getattr(m, "clicks", 0), impr),
                "n_days": n_days,
                "low_volume": impr < MIN_IMPRESSIONS or n_days < MIN_DAYS,
            })
    total = sum(r["spend"] for r in out) or 1
    for r in out:
        r["spend_share"] = round(r["spend"] / total, 4)
    return {"source_file": Path(path).name, "window": f"{cur.start}..{cur.end}", "currency": e.CURRENCY, "rows": out}


def build_tiktok(period: str) -> dict:
    import tiktok_ads_funnel_decomp as e

    path = paid_spine_read_path("tiktok", PROJECT)
    if not path.exists():
        return {"error": "không thấy spine TikTok"}
    return {
        "source_file": path.name,
        "currency": e.CURRENCY,
        "rows": [],
        "note": (
            "Chưa dựng bảng tự động cho TikTok: engine tách install / non-install theo objective "
            "và số hook/hold nằm ở file breakdown riêng. Chạy trực tiếp "
            "`python scripts/tiktok_ads_funnel_decomp.py --period <kỳ> --by-placement --by-objective` "
            "để lấy số cho kỳ cần, rồi cập nhật mục này."
        ),
    }


def build_google(period: str) -> dict:
    return {
        "rows": [],
        "note": (
            "Kênh này CHƯA TỪNG có bảng đo thật — playbook chỉ có số ngành mượn. Dựng benchmark "
            "cho nó là việc PHÂN TÍCH MỚI (chọn chiều cắt, chốt định nghĩa install, đối chiếu số "
            "tài chính), không phải việc trích xuất. Chạy "
            "`python scripts/google_ads_funnel_decomp.py --period <kỳ> --by-network` và quyết định "
            "chiều cắt trước khi đưa vào đây."
        ),
    }


BUILDERS = {"asa": build_asa, "meta": build_meta, "tiktok": build_tiktok, "google": build_google}


def render_md(data: dict) -> str:
    today = dt.date.today().strftime("%d/%m/%Y")
    L = [
        "# Insights — Benchmark paid ads (tự sinh)",
        "",
        f"> **Cập nhật:** {today} | **Nguồn:** `python scripts/paid_benchmarks_build.py --period {data['period']}`",
        "> **TỰ SINH — sửa tay sẽ bị ghi đè.** Playbook trong `.claude/skills/ua-paid-ads-specialist/references/`"
        " chỉ mô tả PHƯƠNG PHÁP và trỏ về đây; số của từng dự án sống ở file này.",
        f"> Dự án: `{data['project']}` · kỳ đo: `{data['period']}`",
        "",
        "**Cách đọc:** dòng có `low_volume: true` là nhóm ít dữ liệu"
        f" (dưới {MIN_IMPRESSIONS:,} impression hoặc dưới {MIN_DAYS} ngày) — in cho đủ, KHÔNG dùng làm chuẩn chấm.",
        "",
        "---",
        "",
    ]
    ch = data["channels"]

    if ch.get("asa", {}).get("rows"):
        a = ch["asa"]
        L += [f"## Apple Search Ads ({a.get('currency','?')}) — `{a.get('source_file','')}`", "",
              "| Nhóm campaign | Spend share | TTR | Install/Impr | CPA | Ngày | Ít dữ liệu |",
              "|---|---:|---:|---:|---:|---:|:--:|"]
        for r in sorted(a["rows"], key=lambda x: -x["spend"]):
            L.append(
                f"| {r['tier']} | {r['spend_share']*100:.1f}% | "
                f"{(r['ttr'] or 0)*100:.1f}% | {(r['install_per_impr'] or 0)*100:.1f}% | "
                f"{r['cpa'] or 0:.2f} | {r['n_days']} | {'⚠️' if r['low_volume'] else ''} |"
            )
        L.append("")

    if ch.get("meta", {}).get("rows"):
        m = ch["meta"]
        L += [f"## Meta Ads ({m.get('currency','?')}) — `{m.get('source_file','')}`", "",
              "| Thị trường × Nền tảng | Spend share | CPM | IPM | CPI | CTR | Ngày | Ít dữ liệu |",
              "|---|---:|---:|---:|---:|---:|---:|:--:|"]
        for r in sorted(m["rows"], key=lambda x: -x["spend"]):
            L.append(
                f"| {r['market']} × {r['platform']} | {r['spend_share']*100:.1f}% | "
                f"{r['cpm'] or 0:,.0f} | {r['ipm'] or 0:.2f} | {r['cpi'] or 0:,.0f} | "
                f"{(r['ctr'] or 0)*100:.2f}% | {r['n_days']} | {'⚠️' if r['low_volume'] else ''} |"
            )
        L.append("")

    for key, label in (("tiktok", "TikTok Ads"), ("google", "Google Ads")):
        blk = ch.get(key, {})
        if blk.get("note"):
            L += [f"## {label}", "", blk["note"], ""]
        if blk.get("error"):
            L += [f"## {label}", "", f"*{blk['error']}*", ""]

    L += ["---", "", f"*Mã kiểm: `{data['checksum']}`. Sinh bởi `scripts/paid_benchmarks_build.py`.*", ""]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Sinh bảng benchmark paid ads từ data thật")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--period", required=True, help="YYYY-MM | YYYY-Qn | YYYY | YYYY-MM-DD:YYYY-MM-DD")
    ap.add_argument("--channels", default="asa,meta,tiktok,google")
    ap.add_argument("--stdout", action="store_true", help="in ra màn hình, không ghi file")
    args = ap.parse_args()

    chans = [c.strip().lower() for c in args.channels.split(",") if c.strip()]
    data = {"project": project_code(), "period": args.period, "channels": {}}
    for c in chans:
        fn = BUILDERS.get(c)
        if not fn:
            print(f"[benchmarks] Bỏ qua kênh chưa hỗ trợ: {c}", file=sys.stderr)
            continue
        res = _safe(fn, args.period)
        data["channels"][c] = {"error": str(res)} if isinstance(res, Exception) else res

    payload = json.dumps(data["channels"], ensure_ascii=False, sort_keys=True)
    import hashlib

    data["checksum"] = hashlib.md5(payload.encode()).hexdigest()[:12]

    md = render_md(data)
    if args.stdout:
        print(md)
        return 0

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    # Sửa tay rồi chạy lại → dừng, đòi xác nhận (bảng là sản phẩm của data, không phải văn bản).
    if OUT_MD.exists():
        cur = OUT_MD.read_text(encoding="utf-8")
        old_sum = ""
        for ln in cur.split("\n"):
            if ln.startswith("*Mã kiểm:"):
                old_sum = ln.split("`")[1] if "`" in ln else ""
        recorded = json.loads(OUT_JSON.read_text(encoding="utf-8")) if OUT_JSON.exists() else {}
        recorded_sum = hashlib.md5(
            json.dumps(recorded.get("channels", {}), ensure_ascii=False, sort_keys=True).encode()
        ).hexdigest()[:12]
        if old_sum and recorded_sum and old_sum != recorded_sum:
            raise SystemExit(
                "[benchmarks] File .md đã bị SỬA TAY (mã kiểm không khớp bản .json đi kèm). "
                "Xoá file rồi chạy lại nếu muốn ghi đè — bảng này là sản phẩm của data, "
                "sửa tay sẽ mất ở lần sinh sau."
            )

    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"[benchmarks] Đã ghi {OUT_MD.relative_to(REPO_ROOT).as_posix()} + .json (mã kiểm {data['checksum']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
