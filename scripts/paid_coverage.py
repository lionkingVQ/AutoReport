#!/usr/bin/env python3
"""Cổng độ phủ theo NGÀY dùng chung cho mọi kênh quảng cáo trả phí.

VÌ SAO CÓ FILE NÀY: bộ kéo nào cũng có thể nhận về ÍT dòng hơn số nền tảng thật sự
có — phân trang đứt giữa chừng, bộ lọc phía nền tảng âm thầm bỏ sót, một ngày rơi
mất — mà KHÔNG có lỗi nào được ném ra. File vẫn hợp lệ, `failed_ranges=0`, chỉ có số
là thiếu. Đo 14/09/2026 trên Meta: một spine hụt 7.992.721 VND (3,95%) suốt tháng 5–6
mà không cổng nào kêu. Bộ gộp `clean_paid_ads.py` có chấm độ phủ nhưng là phép so
TƯƠNG ĐỐI (kênh này với kênh kia); cả hai kênh cùng thiếu thì nó không thấy gì.

Phép chặn duy nhất đáng tin là phép so TUYỆT ĐỐI: hỏi lại chính nền tảng "ngày đó anh
tiêu bao nhiêu" bằng một đường khác với đường vừa kéo (grain thô hơn, endpoint khác,
hoặc tổng do server tự cộng), rồi so với tổng đã land. Lệch quá ngưỡng = báo đỏ.

Module này KHÔNG biết gì về nền tảng. Mỗi bộ kéo tự lo hai cuốn sổ:
  landed — ngày -> chi đã ghi xuống đĩa
  truth  — ngày -> chi do chính nền tảng khai, lấy bằng một đường ĐỘC LẬP
rồi gọi `check_day_coverage(...)`. Phần so sánh, ghi sổ và in báo động nằm ở đây, một
bản duy nhất, để bốn kênh không trôi mỗi nơi một kiểu.

Dùng:
    from paid_coverage import check_day_coverage
    report = check_day_coverage(
        channel="asa", project=project_code,
        start=start, end=end,
        landed=landed, truth=truth,
        ledger_path=out_dir / "_pull_coverage.json",
    )
    if report["status"] != "OK" and args.strict_coverage:
        raise SystemExit(2)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lane_runner import os_lock  # noqa: E402 — khoá liên tiến trình của hệ điều hành (xem `_ledger_lock`)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Dưới 98% chi của ngày = coi là hụt. Để 100% thì mọi sai số làm tròn của nền tảng
# đều thành báo động giả; để thấp hơn thì lỗi thật lọt lưới. 2% là mức Meta đã chạy thật.
DEFAULT_TOLERANCE = Decimal("0.98")

# Ngưỡng báo cho cả kỳ. Trên mức này thì số KHÔNG được dùng cho báo cáo mà không nêu
# trong phần giới hạn — luật này chép ở §5e skill extractor.
REPORTABLE_GAP_PCT = 1.0

LEDGER_DOC = (
    "Sổ độ phủ theo NGÀY của dữ liệu quảng cáo trả phí. Ghi bởi scripts/paid_coverage.py "
    "sau mỗi lượt kéo. `days_missing` > 0 nghĩa là nền tảng báo có chi trong ngày đó nhưng "
    "file KHÔNG có dòng nào — đọc số ngày đó là đọc thiếu. `days_partial` là ngày có dòng "
    "nhưng tổng chi hụt quá ngưỡng. TRƯỚC KHI dùng số cho báo cáo: mở sổ này; `gap_pct` > 1% "
    "thì phải nêu trong phần giới hạn của báo cáo."
)


def to_decimal(value: Any) -> Decimal:
    """Số tiền từ CSV/JSON về Decimal. Rác hoặc rỗng -> 0, không ném lỗi."""
    if value is None or value == "":
        return Decimal("0")
    if isinstance(value, Decimal):
        return value
    try:
        return Decimal(str(value).replace(",", "").strip() or "0")
    except (InvalidOperation, ValueError):
        return Decimal("0")


def fmt(value: Decimal) -> str:
    """Bỏ đuôi 0 thừa để sổ đọc được bằng mắt, giữ nguyên độ chính xác."""
    q = value.normalize()
    return format(q, "f")


def daily_from_rows(
    rows: list[Mapping[str, Any]],
    *,
    date_key: str = "date",
    spend_key: str = "spend",
    start: dt.date | None = None,
    end: dt.date | None = None,
) -> dict[str, Decimal]:
    """Gom chi theo ngày từ các dòng sắp ghi ra đĩa — tiện ích cho bộ kéo."""
    out: dict[str, Decimal] = {}
    lo = start.isoformat() if start else None
    hi = end.isoformat() if end else None
    for row in rows:
        day = str(row.get(date_key) or "")[:10]
        if not day:
            continue
        if lo and day < lo:
            continue
        if hi and day > hi:
            continue
        out[day] = out.get(day, Decimal("0")) + to_decimal(row.get(spend_key))
    return out


def check_day_coverage(
    *,
    channel: str,
    project: str,
    start: dt.date,
    end: dt.date,
    landed: Mapping[str, Decimal],
    truth: Mapping[str, Decimal],
    ledger_path: Path,
    currency: str = "",
    notes: list[str] | None = None,
    tolerance: Decimal = DEFAULT_TOLERANCE,
    log: Callable[[str], None] = print,
    truth_source: str = "",
) -> dict[str, Any]:
    """So chi từng ngày giữa file đã land và mốc sự thật của nền tảng.

    `truth` rỗng nghĩa là KHÔNG hỏi được mốc sự thật — trạng thái trả về là
    `KHÔNG ĐỐI CHIẾU ĐƯỢC`, KHÁC với `OK`. Gộp hai cái đó làm một là cách nhanh nhất
    để một lượt kéo hỏng đi qua cổng mà vẫn xanh.
    """
    notes = list(notes or [])
    lo, hi = start.isoformat(), end.isoformat()

    missing: list[dict[str, str]] = []
    partial: list[dict[str, str]] = []
    day = start
    while day <= end:
        key = day.isoformat()
        want = to_decimal(truth.get(key, Decimal("0")))
        have = to_decimal(landed.get(key, Decimal("0")))
        if want > 0:
            if have <= 0:
                missing.append({"date": key, "platform_spend": fmt(want)})
            elif have < want * tolerance:
                missing_pct = float((want - have) / want) * 100
                partial.append({
                    "date": key,
                    "platform_spend": fmt(want),
                    "landed_spend": fmt(have),
                    "gap_pct": f"{missing_pct:.1f}",
                })
        day += dt.timedelta(days=1)

    in_window = lambda k: lo <= k <= hi  # noqa: E731
    platform_total = sum((to_decimal(v) for k, v in truth.items() if in_window(k)), Decimal("0"))
    landed_total = sum((to_decimal(v) for k, v in landed.items() if in_window(k)), Decimal("0"))
    days_with_spend = sum(1 for k, v in truth.items() if in_window(k) and to_decimal(v) > 0)

    gap = sum((to_decimal(m["platform_spend"]) for m in missing), Decimal("0"))
    gap += sum(
        (to_decimal(p["platform_spend"]) - to_decimal(p["landed_spend"]) for p in partial),
        Decimal("0"),
    )
    gap_pct = float(gap / platform_total) * 100 if platform_total > 0 else 0.0

    if not truth and not landed and not notes:
        # Không có gì để đối chiếu vì cửa sổ này KHÔNG có chi ở cả hai vế — khác hẳn
        # với "hỏi không được". Gộp hai cái làm một thì mọi sản phẩm chưa chạy kênh đó
        # đều nhuộm đỏ sổ, và cảnh báo thật chìm trong báo động giả.
        status = "OK"
    elif not truth:
        status = "KHÔNG ĐỐI CHIẾU ĐƯỢC"
    elif missing or partial:
        status = "THIẾU"
    else:
        status = "OK"

    report = {
        "channel": channel,
        "project": project,
        "window": {"start": lo, "end": hi},
        "checked_at": dt.datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "truth_source": truth_source,
        "currency": currency,
        "days_in_window": (end - start).days + 1,
        "days_platform_has_spend": days_with_spend,
        "days_missing": len(missing),
        "days_partial": len(partial),
        "platform_spend": fmt(platform_total),
        "landed_spend": fmt(landed_total),
        "gap_spend": fmt(gap),
        "gap_pct": f"{gap_pct:.2f}",
        "reportable": gap_pct <= REPORTABLE_GAP_PCT and status != "KHÔNG ĐỐI CHIẾU ĐƯỢC",
        "missing": missing[:60],
        "partial": partial[:60],
        "api_notes": notes,
    }

    log(
        f"Coverage check [{channel}]: status={status} window={lo}..{hi} "
        f"days_in_window={report['days_in_window']} days_platform_has_spend={days_with_spend} "
        f"days_missing={len(missing)} days_partial={len(partial)} "
        f"platform_spend={report['platform_spend']} landed_spend={report['landed_spend']} "
        f"gap_spend={report['gap_spend']} gap_pct={report['gap_pct']}%"
    )
    for item in missing[:10]:
        log(f"  THIẾU TRỌN NGÀY {item['date']}: nền tảng báo {item['platform_spend']}, file trống")
    if len(missing) > 10:
        log(f"  ... và {len(missing) - 10} ngày nữa")
    for item in partial[:10]:
        log(
            f"  HỤT {item['date']}: nền tảng {item['platform_spend']} so file "
            f"{item['landed_spend']} (thiếu {item['gap_pct']}%)"
        )
    if len(partial) > 10:
        log(f"  ... và {len(partial) - 10} ngày nữa")
    for note in notes:
        log(f"  (mốc sự thật) {note}")
    if status == "KHÔNG ĐỐI CHIẾU ĐƯỢC":
        log("  KHÔNG hỏi được mốc sự thật của nền tảng — lượt kéo này CHƯA được đối chiếu.")
    elif gap_pct > REPORTABLE_GAP_PCT:
        log(
            f"  ⚠️  Hụt {report['gap_pct']}% > {REPORTABLE_GAP_PCT}% — số này KHÔNG được dùng cho "
            "báo cáo mà không nêu trong phần giới hạn."
        )

    write_ledger(ledger_path, channel=channel, project=project, report=report, log=log)
    return report


# Sổ này là điểm GHI CHUNG của mọi kênh trả phí (Google Ads · Meta · TikTok · ASA · AppLovin ·
# Singular) và là bằng chứng độ phủ duy nhất `refresh_data.py --check` + báo cáo tin vào. Khi các
# kênh được kéo SONG SONG (fan-out nhiều nguồn), nhiều tiến trình đọc-sửa-ghi cùng một file cùng lúc.
# Bản cũ (đọc → sửa → `write_text`, không khoá, không ghi nguyên tử) mất 29/40 mục khi 8 tiến trình
# ghi đồng thời (đo 08/11/2026): tiến trình xong sau đè sổ bằng bản đọc từ trước nên xoá mục của
# kênh xong trước, và một lượt đọc trúng file đang ghi dở bị coi là "sổ hỏng" rồi dựng lại từ {}
# — xoá trắng bằng chứng của MỌI kênh khác mà không báo gì. Vì vậy: khoá liên tiến trình quanh
# đọc-sửa-ghi + ghi nguyên tử (tệp tạm rồi thay).
#
# Khoá là khoá CỦA HỆ ĐIỀU HÀNH (`lane_runner.os_lock`: flock / msvcrt.locking) trên tệp `.lock` BỀN — hệ điều
# hành tự nhả khi tiến trình giữ khoá chết (kể cả SIGKILL). Bản trước tạo-tệp-rồi-xoá và "gỡ khoá cũ hơn 10 giây":
# kiểm-rồi-xoá không nguyên tử nên hai người cùng đợi cùng gỡ thì người sau xoá nhầm khoá MỚI của người trước
# → hai tiến trình cùng ghi → mất mục. Không còn khái niệm "khoá cũ", không còn gỡ khoá.
LEDGER_LOCK_TIMEOUT_S = 30.0   # chờ khoá tối đa; quá hạn thì ghi không khoá (không để lượt kéo chết theo). Người giữ
                               # khoá chỉ đọc + ghi một file JSON nhỏ (mili-giây) nên 30s là rất rộng.


@contextmanager
def _ledger_lock(ledger_path: Path, log: Callable[[str], None]) -> Iterator[None]:
    """Khoá liên tiến trình quanh đọc-sửa-ghi sổ. Không khoá được (thư mục chỉ đọc, hệ tệp lạ, quá hạn chờ) thì CHO
    QUA: mất khoá chỉ đưa về hành vi cũ, còn để lượt kéo chết vì sổ độ phủ thì tệ hơn."""
    lock = ledger_path.with_name(ledger_path.name + ".lock")
    with os_lock(lock, timeout_s=LEDGER_LOCK_TIMEOUT_S) as got:
        if got.busy:
            log(f"Coverage ledger: chờ khoá > {LEDGER_LOCK_TIMEOUT_S:.0f}s, ghi KHÔNG khoá ({lock.name})")
        yield


def _atomic_write_text(path: Path, text: str) -> None:
    """Ghi tệp tạm rồi thay vào — người đọc không bao giờ thấy file ghi dở. Windows có thể từ chối
    thay khi đích đang được tiến trình khác mở: thử lại vài lần."""
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(text, encoding="utf-8")
        for attempt in range(6):
            try:
                os.replace(tmp, path)
                return
            except PermissionError:
                if attempt == 5:
                    raise
                time.sleep(0.05 * (attempt + 1))
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass


def write_ledger(
    ledger_path: Path,
    *,
    channel: str,
    project: str,
    report: dict[str, Any],
    log: Callable[[str], None] = print,
) -> None:
    """Ghi sổ độ phủ. Sổ hỏng thì dựng lại (cất bản hỏng lại), KHÔNG để lượt kéo chết theo.

    An toàn khi nhiều tiến trình ghi cùng lúc: đọc-sửa-ghi nằm trọn trong một khoá, ghi nguyên tử."""
    try:
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        log(f"Coverage ledger KHÔNG ghi được: {exc}")
        return
    with _ledger_lock(ledger_path, log):
        try:
            raw = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.exists() else {}
        except json.JSONDecodeError:
            # Sổ hỏng thật (ghi dở từ bản cũ / sửa tay): cất lại để còn truy được, rồi dựng lại.
            try:
                stamp = time.strftime("%Y%m%d-%H%M%S")
                ledger_path.replace(ledger_path.with_name(f"{ledger_path.name}.corrupt-{stamp}"))
                log(f"Coverage ledger HỎNG → cất thành {ledger_path.name}.corrupt-{stamp}, dựng lại")
            except OSError:
                pass
            raw = {}
        except OSError:
            raw = {}
        if not isinstance(raw, dict):
            raw = {}
        raw.setdefault("_doc", LEDGER_DOC)
        # Khoá theo sản phẩm rồi mới tới kênh: một nhà có thể chạy nhiều kênh, và người đọc
        # sổ luôn hỏi "sản phẩm này phủ tới đâu" trước khi hỏi "kênh nào".
        bucket = raw.get(project)
        if not isinstance(bucket, dict):
            bucket = {}
        bucket[channel] = report
        raw[project] = bucket
        try:
            _atomic_write_text(ledger_path, json.dumps(raw, ensure_ascii=False, indent=1))
            log(f"Coverage ledger: {ledger_path}")
        except OSError as exc:
            log(f"Coverage ledger KHÔNG ghi được: {exc}")


def _selftest_writer(args: tuple) -> str:
    """Tiến trình con của ca thử đồng thời (phải nằm ở mức module để `spawn` nạp được)."""
    ledger, channel, rounds = args
    for i in range(rounds):
        write_ledger(Path(ledger), channel=channel, project="P",
                     report={"channel": channel, "i": i, "status": "OK"}, log=lambda s: None)
    return channel


def selftest() -> None:
    """Ca thử chạy được không cần mạng — giữ cho luật so sánh không trôi khi sửa file này."""
    import tempfile

    d0 = dt.date(2026, 5, 1)
    d1 = dt.date(2026, 5, 4)
    D = lambda x: Decimal(str(x))  # noqa: E731

    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"

        # 1. khớp hoàn toàn -> OK
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d1, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(100), "2026-05-02": D(50), "2026-05-03": D(0), "2026-05-04": D(10)},
            truth={"2026-05-01": D(100), "2026-05-02": D(50), "2026-05-03": D(0), "2026-05-04": D(10)},
        )
        assert r["status"] == "OK", r
        assert r["days_missing"] == 0 and r["days_partial"] == 0
        assert r["reportable"] is True

        # 2. một ngày trống trơn -> THIẾU, tính đúng phần hụt
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d1, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(100)},
            truth={"2026-05-01": D(100), "2026-05-02": D(50)},
        )
        assert r["status"] == "THIẾU" and r["days_missing"] == 1, r
        assert r["gap_spend"] == "50" and r["gap_pct"] == "33.33", r

        # 3. hụt 5% trong ngày -> partial; hụt 1% -> bỏ qua (trong dung sai)
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d0, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(95)}, truth={"2026-05-01": D(100)},
        )
        assert r["days_partial"] == 1, r
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d0, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(99)}, truth={"2026-05-01": D(100)},
        )
        assert r["days_partial"] == 0 and r["status"] == "OK", r

        # 4. không hỏi được mốc sự thật -> KHÔNG được coi là OK
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d1, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(100)}, truth={}, notes=["403 rate limit"],
        )
        assert r["status"] == "KHÔNG ĐỐI CHIẾU ĐƯỢC", r
        assert r["reportable"] is False, r

        # 4b. cả hai vế đều rỗng và KHÔNG có lỗi -> không có gì để đối chiếu, coi là OK
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d1, ledger_path=led, log=lambda s: None,
            landed={}, truth={},
        )
        assert r["status"] == "OK" and r["reportable"] is True, r

        # 4c. có tiền đã land nhưng không hỏi được mốc -> vẫn phải đỏ
        r = check_day_coverage(
            channel="t", project="P", start=d0, end=d1, ledger_path=led, log=lambda s: None,
            landed={"2026-05-01": D(10)}, truth={},
        )
        assert r["status"] == "KHÔNG ĐỐI CHIẾU ĐƯỢC", r

        # 5. sổ giữ được nhiều kênh của cùng một sản phẩm
        saved = json.loads(led.read_text(encoding="utf-8"))
        assert "_doc" in saved and "P" in saved and "t" in saved["P"], saved

        # 6. gom theo ngày bỏ đúng dòng ngoài cửa sổ
        got = daily_from_rows(
            [{"date": "2026-04-30", "spend": "5"}, {"date": "2026-05-01", "spend": "1.5"},
             {"date": "2026-05-01", "spend": "2.5"}, {"date": "2026-05-09", "spend": "9"}],
            start=d0, end=d1,
        )
        assert got == {"2026-05-01": Decimal("4.0")}, got

    # 7. nhiều tiến trình ghi sổ CÙNG LÚC (fan-out nhiều kênh): không mất mục nào, JSON luôn hợp lệ,
    #    không để lại tệp tạm (tệp `.lock` là BỀN theo thiết kế — được phép còn lại). Bản cũ không khoá mất
    #    ~70% mục ở ca này.
    import multiprocessing as mp

    n_proc, rounds = 6, 12
    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"
        with mp.get_context("spawn").Pool(n_proc) as pool:
            pool.map(_selftest_writer, [(str(led), f"ch{k}", rounds) for k in range(n_proc)])
        saved = json.loads(led.read_text(encoding="utf-8"))
        assert set(saved["P"]) == {f"ch{k}" for k in range(n_proc)}, f"mất mục khi ghi đồng thời: {sorted(saved['P'])}"
        assert all(saved["P"][f"ch{k}"]["i"] == rounds - 1 for k in range(n_proc)), "mục không phải bản ghi cuối"
        left = sorted(p.name for p in Path(tmp).iterdir() if p.name not in (led.name, led.name + ".lock"))
        assert not left, f"còn tệp thừa sau khi ghi: {left}"

    # 8. sổ hỏng (ghi dở từ bản cũ) KHÔNG làm lượt kéo chết, và bản hỏng được cất lại để truy
    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"
        led.write_text('{"P": {"old": {"status": "OK"', encoding="utf-8")
        write_ledger(led, channel="new", project="P", report={"status": "OK"}, log=lambda s: None)
        saved = json.loads(led.read_text(encoding="utf-8"))
        assert "new" in saved["P"], saved
        assert any(p.name.startswith("_pull_coverage.json.corrupt-") for p in Path(tmp).iterdir()), "không cất bản hỏng"

    # 9. tiến trình ĐANG GIỮ khoá thì người sau phải CHỜ (không ghi đè lên nó); giữ khoá bị giết (SIGKILL) thì hệ
    #    điều hành tự nhả → người sau vào được NGAY, không đứng chờ hết hạn và không ai phải "gỡ khoá cũ".
    import subprocess

    holder_src = (
        "import sys, time\nfrom pathlib import Path\nsys.path.insert(0, sys.argv[1])\nimport paid_coverage as pc\n"
        "with pc._ledger_lock(Path(sys.argv[2]), print):\n    print('HELD', flush=True)\n    time.sleep(60)\n"
    )
    here = str(Path(__file__).resolve().parent)

    def spawn_holder(led_path: Path) -> "subprocess.Popen":
        proc = subprocess.Popen([sys.executable, "-c", holder_src, here, str(led_path)], stdout=subprocess.PIPE, text=True)
        assert (proc.stdout.readline() or "").strip() == "HELD", "tiến trình giữ khoá không lấy được khoá"
        return proc

    import threading

    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"
        holder = spawn_holder(led)
        try:
            threading.Timer(0.8, holder.kill).start()          # "chủ khoá chết" sau 0.8s
            t0 = time.monotonic()
            write_ledger(led, channel="after_kill", project="P", report={"status": "OK"}, log=lambda s: None)
            waited = time.monotonic() - t0
        finally:
            if holder.poll() is None:
                holder.kill()
            holder.wait(timeout=10)
        assert 0.5 < waited < 5, f"phải chờ chủ khoá còn sống rồi vào ngay khi nó chết (chờ {waited:.2f}s)"
        assert "after_kill" in json.loads(led.read_text(encoding="utf-8"))["P"], "mục ghi sau khi chủ khoá chết bị mất"

    # 9b. tệp `.lock` cũ do bản trước để lại (kèm pid chết + mtime xưa) KHÔNG cản gì: khoá giờ nằm ở hệ điều hành
    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"
        stale = led.with_name(led.name + ".lock")
        stale.write_text("99999", encoding="utf-8")
        old = time.time() - 3600
        os.utime(stale, (old, old))
        t0 = time.monotonic()
        write_ledger(led, channel="x", project="P", report={"status": "OK"}, log=lambda s: None)
        assert time.monotonic() - t0 < 2, "tệp .lock cũ còn trên đĩa làm lượt ghi đứng chờ"
        assert "x" in json.loads(led.read_text(encoding="utf-8"))["P"]

    # 10. quá hạn chờ khoá (chủ còn sống) → ghi KHÔNG khoá + báo trong log, lượt kéo không chết theo
    with tempfile.TemporaryDirectory() as tmp:
        led = Path(tmp) / "_pull_coverage.json"
        holder = spawn_holder(led)
        saved_timeout, logs = LEDGER_LOCK_TIMEOUT_S, []
        try:
            globals()["LEDGER_LOCK_TIMEOUT_S"] = 0.4
            write_ledger(led, channel="late", project="P", report={"status": "OK"}, log=logs.append)
        finally:
            globals()["LEDGER_LOCK_TIMEOUT_S"] = saved_timeout
            holder.kill()
            holder.wait(timeout=10)
        assert "late" in json.loads(led.read_text(encoding="utf-8"))["P"], "quá hạn chờ mà không ghi được sổ"
        assert any("KHÔNG khoá" in line for line in logs), f"không báo ghi không khoá: {logs}"

    print("paid_coverage selftest: 13/13 ca đạt")


if __name__ == "__main__":
    selftest()
