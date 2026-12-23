#!/usr/bin/env python3
"""Bộ ca thử cho cổng `scripts/pull_redundancy_guard.py`.

Khuôn theo `scripts/test_bq_cost_gate.py`: dựng event PreToolUse giả, chạy cổng bằng tiến
trình con, phân tầng kết quả thành `silent | note | block`.

Cây giả dựng trong thư mục tạm với mã sản phẩm **ZZ** và ngày tính từ `date.today()` — ca
thử không hết hạn theo thời gian, và không đụng một byte dữ liệu thật nào.

Chạy: `python scripts/test_pull_redundancy_gate.py`
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

ROOT = Path(__file__).resolve().parents[1]
GUARD = ROOT / "scripts" / "pull_redundancy_guard.py"
CODE = "ZZ"
TODAY = date.today()

sys.path.insert(0, str(ROOT / "scripts"))
from product import AREAS  # noqa: E402  — tên vùng dữ liệu lấy từ bộ giải phạm vi, không gõ cứng

RAW_AREA = AREAS["raw"]


def d(offset: int) -> str:
    return (TODAY + timedelta(days=offset)).isoformat()


# ─────────────────────────────── cây giả ───────────────────────────────

def _day_report(start: str, end: str, **over) -> dict:
    rep = {"project": CODE, "window": {"start": start, "end": end}, "status": "OK",
           "days_in_window": 1, "days_missing": 0, "days_partial": 0,
           "gap_pct": "0.00", "reportable": True}
    rep.update(over)
    return rep


def build_fixture(tmp: Path, *, paid_channels: dict, months: dict,
                  gads_files: list, corrupt_bm: bool = False) -> Path:
    repo = tmp
    (repo / "config").mkdir(parents=True, exist_ok=True)
    for name in ("pull_tools.json", "pull_redundancy.json", "data_scopes.json"):
        shutil.copyfile(ROOT / "config" / name, repo / "config" / name)
    (repo / "config" / "projects.json").write_text(json.dumps({
        "_doc": "khai báo tối thiểu cho ca thử",
        "focus_project": CODE,
        "strict_product_scope": True,
        "default_project": CODE,
        "env_overrides": {"project": "PROJECT_CODE"},
        "projects": {CODE: {"name": "San pham gia", "active": True, "markets": ["JP"]}},
    }, ensure_ascii=False), encoding="utf-8")

    raw = repo / "products" / CODE / RAW_AREA
    paid = raw / "UA" / "Paid Ads"
    paid.mkdir(parents=True, exist_ok=True)
    (paid / "_pull_coverage.json").write_text(
        json.dumps({"_doc": "giả", CODE: paid_channels}, ensure_ascii=False), encoding="utf-8")

    gads = paid / "Google Ads"
    gads.mkdir(parents=True, exist_ok=True)
    for name in gads_files:
        (gads / name).write_text("date,spend\n", encoding="utf-8")

    bm = raw / "Business Metrics"
    bm.mkdir(parents=True, exist_ok=True)
    if corrupt_bm:
        (bm / "_pull_coverage.json").write_text('{"2026-06": {"complete"', encoding="utf-8")
    else:
        (bm / "_pull_coverage.json").write_text(
            json.dumps({"_readme": "giả", **months}, ensure_ascii=False), encoding="utf-8")
    return repo


def write_transcript(path: Path, first_user_text: str) -> Path:
    path.write_text(json.dumps(
        {"message": {"role": "user", "content": [{"type": "text", "text": first_user_text}]}},
        ensure_ascii=False) + "\n", encoding="utf-8")
    return path


# ─────────────────────────────── chạy cổng ───────────────────────────────

def run_guard(repo: Path, command: str, *, transcript: Path | None,
              session: str = "ca-thu", tool: str = "Bash") -> str:
    event = {"hook_event_name": "PreToolUse", "tool_name": tool,
             "tool_input": {"command": command}, "session_id": session}
    if transcript is not None:
        event["transcript_path"] = str(transcript)
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(repo)
    env["PYTHONIOENCODING"] = "utf-8"
    proc = subprocess.run([sys.executable, "-X", "utf8", str(GUARD)],
                          input=json.dumps(event, ensure_ascii=False),
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=str(repo), env=env)
    if proc.returncode == 2:
        return "block"
    if proc.returncode != 0:
        return f"loi(rc={proc.returncode}): {(proc.stderr or '').strip()[:160]}"
    out = (proc.stdout or "").strip()
    if not out:
        return "silent"
    try:
        payload = json.loads(out)
    except ValueError:
        return f"stdout-la: {out[:120]}"
    hso = payload.get("hookSpecificOutput") or {}
    if hso.get("permissionDecision"):
        return "ask"
    return "note" if hso.get("additionalContext") else "silent"


def run_mcp(repo: Path, tool: str, transcript: Path) -> str:
    event = {"hook_event_name": "PreToolUse", "tool_name": tool,
             "tool_input": {"start_date": d(-30), "end_date": d(-1)},
             "session_id": "ca-thu", "transcript_path": str(transcript)}
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(repo)
    proc = subprocess.run([sys.executable, "-X", "utf8", str(GUARD)],
                          input=json.dumps(event), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", cwd=str(repo), env=env)
    if proc.returncode == 2:
        return "block"
    return "silent" if not (proc.stdout or "").strip() else "note"


# ─────────────────────────────── kiểm cấu trúc ───────────────────────────────

def structural_checks() -> list:
    """(nhãn, đạt, chi tiết) — soi khai báo và mã nguồn, không chạy tiến trình con."""
    out = []
    src = GUARD.read_text(encoding="utf-8")
    body = src.split('"""', 2)[-1].split("def selftest(", 1)[0]
    red = json.loads((ROOT / "config" / "pull_redundancy.json").read_text(encoding="utf-8-sig"))
    pt = json.loads((ROOT / "config" / "pull_tools.json").read_text(encoding="utf-8-sig"))

    out.append(("cổng không bao giờ phát quyết định quyền",
                "permissionDecision" not in body and '"deny"' not in body, ""))

    gates = json.loads((ROOT / "config" / "hook_gates.json").read_text(encoding="utf-8-sig"))
    keep = gates.get("keep_asking") or []
    out.append(("tên cổng KHÔNG nằm trong keep_asking",
                "pull_redundancy_guard" not in keep, f"keep_asking={keep}"))

    out.append(("không dùng mtime / kích thước file",
                not re.search(r"st_mtime|getmtime|st_size|os\.stat\(", body), ""))
    out.append(("không gọi focus()", "focus()" not in body, ""))
    out.append(("không mở thân CSV",
                "csv.DictReader" not in body and "import csv" not in src, ""))

    # lag_days không trôi khỏi refresh_data.LAG_BUDGET (đọc bằng VĂN BẢN — import nó sẽ
    # pin focus() và ném ProductAmbiguous).
    text = (ROOT / "scripts" / "refresh_data.py").read_text(encoding="utf-8")
    block = re.search(r"LAG_BUDGET\s*=\s*\{(.*?)\n\}", text, re.S)
    budget = dict(re.findall(r'"([a-z_]+)"\s*:\s*(\d+)', block.group(1))) if block else {}
    pairs = {"busmetrics": "busmetrics", "pkg_mix": "pkg_mix",
             "asa": "paid_ads", "google_ads": "paid_ads", "tiktok_ads": "paid_ads"}
    lệch = [f"{k}={red['sources'][k].get('lag_days')} vs {v}={budget.get(v)}"
            for k, v in pairs.items()
            if str(red["sources"][k].get("lag_days")) != budget.get(v)]
    out.append(("lag_days khớp refresh_data.LAG_BUDGET", not lệch, "; ".join(lệch)))

    declared = {s for v in red["sources"].values() for s in (v.get("scripts") or [])}
    exempt = set(red["exempt"]["scripts"])
    pullers = {p["script"] for p in pt["pullers"]}
    out.append(("mọi script khai đều có thật trên đĩa",
                all((ROOT / "scripts" / s).exists() for s in declared | exempt),
                str(sorted(s for s in declared | exempt if not (ROOT / "scripts" / s).exists()))))
    out.append(("mọi script trong khối nguồn đều có trong pull_tools.json",
                declared <= pullers, str(sorted(declared - pullers))))
    out.append(("mọi puller đều được gán khối hoặc miễn trừ",
                pullers <= (declared | exempt), str(sorted(pullers - declared - exempt))))

    projects = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    codes = {c.upper() for c in (projects.get("projects") or {})}
    blob = (ROOT / "config" / "pull_redundancy.json").read_text(encoding="utf-8")
    words = set(re.findall(r"(?<![A-Za-z0-9_])[A-Z]{2,8}(?![A-Za-z0-9_])", blob))
    out.append(("khai báo không chứa mã sản phẩm nào",
                not (words & codes), str(sorted(words & codes))))

    import pull_redundancy_guard as g  # noqa: E402
    blk = g._block_message("X", d(-30), d(-1), "sổ ghi đủ", "products/.../nơi nào đó", "lệnh đọc")
    nte = g._note_message("X", d(-30), d(-1), "sổ ghi tới hôm kia", "products/...", d(-2))
    cấm = ("cấm", "không được", "từ chối")
    out.append(("thông điệp CHẶN nói rõ chỗ để + đường chạy lại",
                "Chỗ để:" in blk and "chạy lại đúng lệnh vừa rồi" in blk, ""))
    out.append(("thông điệp NHẮC nói rõ là không bị chặn",
                "Chỗ để:" in nte and nte.rstrip().endswith("Lệnh KHÔNG bị chặn."), ""))
    out.append(("thông điệp không doạ",
                not any(w in blk.lower() or w in nte.lower() for w in cấm), ""))
    return out


# ─────────────────────────────── ma trận ───────────────────────────────

def main() -> int:
    results = []

    def add(label: str, got: str, want: str) -> None:
        results.append((label, got == want, f"chờ {want}, ra {got}"))

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # Dấu mốc chặn-một-lần sống ở thư mục tạm của HỆ ĐIỀU HÀNH, qua được nhiều
        # lượt chạy — mã phiên phải riêng từng lượt, không thì lần chạy thứ hai thấy
        # "đã nhắc rồi" và ca CHẶN hoá ra im.
        tag = tmp.name
        plain = write_transcript(tmp / "plain.jsonl", "kéo data paid ads tháng này")
        agent = write_transcript(
            tmp / "agent.jsonl",
            "Kéo dữ liệu cho ĐÚNG 1 nguồn (source-extractor, fan-out của skill extractor).")

        channels = {
            "asa": _day_report(d(-400), d(-10)),
            "google_ads:campaign_daily": _day_report(d(-3), d(-1)),
            "tiktok": _day_report(d(-100), d(-10), status="THIẾU",
                                  days_missing=5, reportable=False),
        }
        months = {
            "2026-05": {"pulled_at": d(-30), "month_end": "2026-05-31"},
            "2026-06": {"pulled_at": d(-30), "month_end": "2026-06-30", "complete": True},
            "2026-07": {"pulled_at": d(-30), "month_end": "2026-07-31", "complete": False},
        }
        A = build_fixture(tmp / "A", paid_channels=channels, months=months, gads_files=[])

        asa = f"python scripts/asa_pull.py --product {CODE}"
        bm = f"python scripts/powerbi_api_pull.py --product {CODE}"

        add("sổ ngày phủ trọn → chặn",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=plain, session=f"{tag}-s1"),
            "block")
        add("chạy lại y hệt trong cùng phiên → cho qua",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=plain, session=f"{tag}-s1"),
            "silent")
        add("phiên khác vẫn được nhắc một lần",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=plain, session=f"{tag}-s2"),
            "block")
        add("trùng gần hết, hở đuôi → nhắc",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-5)}", transcript=plain, session=f"{tag}-s3"),
            "note")
        add("kéo delta (ca thường) → im",
            run_guard(A, f"{asa} --start {d(-5)} --end {d(0)}", transcript=plain, session=f"{tag}-s4"),
            "silent")
        add("sổ ngày là ảnh chụp lượt cuối, không ngoại suy lùi",
            run_guard(A, f"python scripts/google_ads_pull.py --project {CODE} "
                         f"--start 2025-01-01 --end {d(0)}", transcript=plain, session=f"{tag}-s5"),
            "silent")
        add("một channel chưa đạt chuẩn (THIẾU) → im",
            run_guard(A, f"python scripts/tiktok_ads_pull.py --product {CODE} "
                         f"--start {d(-100)} --end {d(-30)}", transcript=plain, session=f"{tag}-s6"),
            "silent")

        add("sổ tháng trọn tháng → chặn",
            run_guard(A, f"{bm} --start 2026-06-01 --end 2026-06-30", transcript=plain, session=f"{tag}-s7"),
            "block")
        add("tháng cụt complete:false → im tuyệt đối",
            run_guard(A, f"{bm} --start 2026-07-01 --end 2026-07-31", transcript=plain, session=f"{tag}-s8"),
            "silent")
        add("cửa sổ chạm tháng cụt → im",
            run_guard(A, f"{bm} --start 2026-06-01 --end 2026-07-31", transcript=plain, session=f"{tag}-s9"),
            "silent")
        add("tháng thiếu cờ complete → không tính là phủ",
            run_guard(A, f"{bm} --start 2026-05-01 --end 2026-05-31", transcript=plain, session=f"{tag}-s10"),
            "silent")
        add("cửa sổ chạm tháng đang chạy → im",
            run_guard(A, f"{bm} --start {TODAY.replace(day=1)} --end {d(0)}",
                      transcript=plain, session=f"{tag}-s11"),
            "silent")
        add("dạng --period YYYY-MM cũng đọc được",
            run_guard(A, f"{bm} --period 2026-06", transcript=plain, session=f"{tag}-s12"),
            "block")
        add("--period dạng quý cố tình không đọc",
            run_guard(A, f"{bm} --period 2026-Q2", transcript=plain, session=f"{tag}-s13"),
            "silent")

        add("cờ chỉ-soi --dry-run → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)} --dry-run",
                      transcript=plain, session=f"{tag}-s14"),
            "silent")
        add("cờ cố-ý-kéo-lại --force → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)} --force",
                      transcript=plain, session=f"{tag}-s15"),
            "silent")
        add("cờ cố-ý-kéo-lại --refresh-existing → im",
            run_guard(A, f"python scripts/tiktok_ads_pull.py --product {CODE} "
                         f"--start {d(-100)} --end {d(-30)} --refresh-existing",
                      transcript=plain, session=f"{tag}-s16"),
            "silent")
        add("cổng chuẩn refresh_data.py → im",
            run_guard(A, f"python scripts/refresh_data.py --product {CODE}",
                      transcript=plain, session=f"{tag}-s17"),
            "silent")
        add("for_each_product giấu puller sau -- → im",
            run_guard(A, f"python scripts/for_each_product.py --products active -- "
                         f"python scripts/asa_pull.py --start {d(-300)} --end {d(-30)}",
                      transcript=plain, session=f"{tag}-s18"),
            "silent")
        add("chỉ ĐỌC nội dung script pull → im",
            run_guard(A, "sed -n '1,50p' scripts/asa_pull.py", transcript=plain, session=f"{tag}-s19"),
            "silent")
        add("nạp script qua stdin → im",
            run_guard(A, "cat scripts/asa_pull.py | python -", transcript=plain, session=f"{tag}-s20"),
            "silent")
        add("hai đoạn cùng chạy puller → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)} && "
                         f"python scripts/google_ads_pull.py --project {CODE} "
                         f"--start {d(-3)} --end {d(-2)}", transcript=plain, session=f"{tag}-s21"),
            "silent")
        add("đoạn kèm lệnh không phải puller vẫn hoạt động",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)} && "
                         f"python scripts/clean_paid_ads.py", transcript=plain, session=f"{tag}-s22"),
            "block")
        add("không giải được mã sản phẩm → im",
            run_guard(A, f"python scripts/asa_pull.py --start {d(-300)} --end {d(-30)}",
                      transcript=plain, session=f"{tag}-s23"),
            "silent")
        add("mã sản phẩm chưa khai → im",
            run_guard(A, f"python scripts/asa_pull.py --product QQ "
                         f"--start {d(-300)} --end {d(-30)}", transcript=plain, session=f"{tag}-s24"),
            "silent")
        add("nhiều app một lệnh (--apps) → im",
            run_guard(A, f"python scripts/asa_portfolio_pull.py --apps {CODE},MJ "
                         f"--start {d(-300)} --end {d(-30)}", transcript=plain, session=f"{tag}-s25"),
            "silent")
        add("nguồn không lấp lại được (xu hướng) → im",
            run_guard(A, f"python scripts/news_pull.py --markets JP --from {d(-20)} --to {d(-1)}",
                      transcript=plain, session=f"{tag}-s26"),
            "silent")
        add("tiếng nói cộng đồng Meta (hạn mức) → im",
            run_guard(A, f"python scripts/meta_organic_harvest.py --since {d(-30)}",
                      transcript=plain, session=f"{tag}-s27"),
            "silent")
        add("Meta Ads: sổ lược đồ khác → im",
            run_guard(A, f"python scripts/meta_ads_pull.py --product {CODE} "
                         f"--start {d(-100)} --end {d(-30)}", transcript=plain, session=f"{tag}-s28"),
            "silent")
        add("làn BigQuery đã có cổng khác → im",
            run_guard(A, "python scripts/bq_extract.py --period 2026-06",
                      transcript=plain, session=f"{tag}-s29"),
            "silent")
        add("trong agent fan-out → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=agent, session=f"{tag}-s30"),
            "silent")
        add("thiếu transcript → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=None, session=f"{tag}-s31"),
            "silent")
        add("không phải lệnh terminal → im",
            run_guard(A, f"{asa} --start {d(-300)} --end {d(-30)}", transcript=plain,
                      session=f"{tag}-s32", tool="Read"),
            "silent")
        add("tool MCP chưa khai ở v1 → im",
            run_mcp(A, "mcp__play-console__play_get_installs_detail", plain),
            "silent")

        # Sổ hỏng → im (fail-open)
        B = build_fixture(tmp / "B", paid_channels=channels, months={},
                          gads_files=[], corrupt_bm=True)
        add("sổ tháng JSON hỏng → im",
            run_guard(B, f"{bm} --start 2026-06-01 --end 2026-06-30", transcript=plain, session=f"{tag}-s33"),
            "silent")

        # Không có channel google_ads trong sổ → lùi về TÊN FILE (chỉ được nhắc, không chặn)
        only_asa = {"asa": channels["asa"]}
        C = build_fixture(tmp / "C", paid_channels=only_asa, months=months, gads_files=[
            f"google_ads_campaign_daily_777_{CODE}_JP_{d(-30)}_{d(-20)}.csv"])
        add("lát theo thị trường không được tính là phủ",
            run_guard(C, f"python scripts/google_ads_pull.py --project {CODE} "
                         f"--start {d(-30)} --end {d(-20)}", transcript=plain, session=f"{tag}-s34"),
            "silent")
        D = build_fixture(tmp / "D", paid_channels=only_asa, months=months, gads_files=[
            f"google_ads_campaign_daily_777_{CODE}_{d(-30)}_{d(-20)}.csv"])
        add("bằng chứng chỉ từ tên file → NHẮC, không bao giờ chặn",
            run_guard(D, f"python scripts/google_ads_pull.py --project {CODE} "
                         f"--start {d(-30)} --end {d(-25)}", transcript=plain, session=f"{tag}-s35"),
            "note")

    for label, ok, detail in structural_checks():
        results.append((label, ok, detail))

    bad = [(l, dt) for l, ok, dt in results if not ok]
    for label, detail in bad:
        print(f"  FAIL  {label} — {detail}")
    print(f"[pull-redundancy] {len(results) - len(bad)}/{len(results)} ca đúng")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
