"""schedule — MỘT sổ lịch cho mọi engine Autopilot chạy trên CÙNG một máy (network-agnostic).

Lệnh `install` của từng engine đọc lịch của mình từ đây (`jobs(network)`), rồi gọi `check_runner_plan()` để chắc
không job nào của hai engine (và của chính engine) bắt đầu cùng một phút. Giờ là giờ đồng hồ của máy (đặt cùng múi
giờ lịch chạy, `runner.schedule_tz` của config/autopilot_core.json).

Vì sao lệch phút mà vẫn cần khoá kéo chung: lượt MAIN của Google (10:00) có thể kéo lâu hơn 5 phút, nên lượt MAIN của
Apple (10:05) sẽ chồng lên. Khoá sổ của từng engine (run.lock trong thư mục sổ của sản phẩm) chỉ giữ cho MỘT engine
không chạy hai lượt cùng lúc; hai engine ghi hai sổ khác nhau nên không cần khoá chung cho phần quyết định/ghi. Phần
KÉO SỐ thì dùng chung tài nguyên (file `_pull_coverage.json` của cây Paid Ads, băng thông/hạn mức của máy) → mọi
bước kéo của mọi engine đi qua `runner.pull_lock()` (khoá chung cấp máy), lượt sau CHỜ lượt trước kéo xong.

Lượt QUALITY: thứ/giờ thật nằm trong policy của engine (UAC: global.quality.weekly_run {dow, time}; ASA:
_default.quality.schedule {weekday 0=T2, time_local}). `policy_overrides(root)` đọc thẳng hai file JSON đó (không
import engine) để kiểm trùng phút xuyên engine khi cài; `product_jobs(root, network, MÃ)` = lịch một sản phẩm
(ASA gộp khối policy của sản phẩm) — nguồn của taskreg.plan và autoupdate (tự làm mới lịch sau `git pull`).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Optional

from .networks import NETWORKS, check_network

RETRY_MINUTES = (0, 20, 60)          # lượt chính + 2 lần thử lại (RUN_DONE chống chạy trùng)
DOW_LONG = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
DOW_SHORT = {"MON": "Monday", "TUE": "Tuesday", "WED": "Wednesday", "THU": "Thursday", "FRI": "Friday",
             "SAT": "Saturday", "SUN": "Sunday"}
LOOP_SCRIPT = "scripts/autopilot_core/loop_job.py"


def hhmm_plus(t: str, minutes: int) -> str:
    h, m = (int(x) for x in str(t).split(":"))
    tot = min(h * 60 + m + int(minutes), 23 * 60 + 59)
    return f"{tot // 60:02d}:{tot % 60:02d}"


def _retry(t: str, offsets: Iterable[int] = RETRY_MINUTES) -> list[str]:
    return [hhmm_plus(t, m) for m in offsets]


# Lịch gốc. `pull`: job có bước KÉO SỐ (đi qua khoá kéo chung). `from_policy`: thứ/giờ đọc từ policy engine.
# `script`: lệnh không phải run.py của engine (vd learning loop). Đổi giờ ở đây → selftest kiểm lại trùng phút.
REGISTRY: dict[str, tuple[dict[str, Any], ...]] = {
    "GG": (
        {"name": "MAIN", "args": ["execute", "--slot", "MAIN", "--pull"], "times": _retry("10:00"), "pull": True},
        {"name": "POLL", "args": ["poll"], "every_minutes": 30, "from": "10:30", "to": "18:00"},
        {"name": "AUTO_UP", "args": ["execute", "--slot", "AUTO_UP"], "times": _retry("12:00", (0, 20))},
        {"name": "REFRESH", "args": ["execute", "--slot", "REFRESH"], "times": _retry("13:30")},
        {"name": "PACING", "args": ["execute", "--slot", "PACING"], "times": _retry("18:00", (0, 20))},
        # 1 lần/tuần: kéo GA4 tuần cohort T2–CN vừa xong (R3 chín từ thứ Năm 13:30) — giờ thật từ policy
        {"name": "QUALITY", "args": ["execute", "--slot", "QUALITY", "--pull"], "times": _retry("13:45"),
         "weekday": "Thursday", "from_policy": "quality", "pull": True},
        # ASSETS + DIGEST có 2 lượt thử lại (phút riêng, không trùng job nào của hai engine). Thử lại không làm lại
        # việc đã xong: ASSETS bỏ preset cấp tài khoản đã kéo xong hôm nay (dấu kéo của run.pull); DIGEST chỉ gửi
        # người duyệt chưa có dòng NOTIFIED kind=WEEKLY_DIGEST của tuần.
        {"name": "ASSETS", "args": ["pull", "--assets"], "times": _retry("09:00", (0, 10, 20)), "weekday": "Monday",
         "pull": True},
        {"name": "EXPORT", "args": ["export"], "times": ["09:30"], "weekday": "Monday"},
        {"name": "DIGEST", "args": ["digest"], "times": _retry("09:40", (0, 10, 15)), "weekday": "Monday"},
        # learning loop tuần (sau EXPORT 09:30): loop.py run (+ distill-prepare khi chạm ngưỡng, measure/audit theo nhịp)
        {"name": "LOOP", "script": LOOP_SCRIPT, "args": ["--network", "GG"], "times": ["11:20"], "weekday": "Monday"},
    ),
    "ASA": (
        {"name": "MAIN", "args": ["execute", "--slot", "MAIN"], "times": _retry("10:05"), "pull": True},
        {"name": "POLL", "args": ["poll"], "every_minutes": 30, "from": "10:40", "to": "17:40"},
        {"name": "QUALITY_WEEKLY", "args": ["quality-weekly"], "times": _retry("13:35"), "weekday": "Thursday",
         "from_policy": "quality", "pull": True},
        {"name": "AFTERNOON", "args": ["execute", "--slot", "AFTERNOON"], "times": _retry("14:55")},
        {"name": "EVENING", "args": ["execute", "--slot", "EVENING"], "times": _retry("18:05")},
        {"name": "EXPORT", "args": ["export"], "times": _retry("09:15", (0, 20)), "weekday": "Monday"},
        {"name": "LOOP", "script": LOOP_SCRIPT, "args": ["--network", "ASA"], "times": ["11:50"],
         "weekday": "Monday"},
    ),
}


def times_of(job: dict[str, Any]) -> list[str]:
    if job.get("times"):
        return list(job["times"])
    h0, m0 = (int(x) for x in job["from"].split(":"))
    h1, m1 = (int(x) for x in job["to"].split(":"))
    out, t = [], h0 * 60 + m0
    while t <= h1 * 60 + m1:
        out.append(f"{t // 60:02d}:{t % 60:02d}")
        t += int(job["every_minutes"])
    return out


def jobs(network: str, *, quality: Optional[tuple[str, str]] = None) -> tuple[dict[str, Any], ...]:
    """Lịch của một network (bản sao). `quality` = (thứ dạng 'Thursday', 'HH:MM') thay thứ/giờ lượt from_policy,
    giữ số lần thử lại (+20/+60)."""
    out = []
    for job in REGISTRY[check_network(network)]:
        j = json.loads(json.dumps(job))
        if j.get("from_policy") and quality:
            j["weekday"] = quality[0]
            j["times"] = _retry(quality[1])
        out.append(j)
    return tuple(out)


# ----------------------------------------------------------------------------------------------- policy → giờ QUALITY
def _uac_quality(raw: dict) -> Optional[tuple[str, str]]:
    wr = (((raw or {}).get("global") or {}).get("quality") or {}).get("weekly_run") or {}
    if wr.get("dow") in DOW_SHORT and wr.get("time"):
        return DOW_SHORT[wr["dow"]], str(wr["time"])
    return None


def _asa_quality(raw: dict) -> Optional[tuple[str, str]]:
    qs = (((raw or {}).get("_default") or {}).get("quality") or {}).get("schedule") or {}
    try:
        return DOW_LONG[int(qs["weekday"])], str(qs["time_local"])
    except (KeyError, ValueError, TypeError, IndexError):
        return None


_POLICY_FILES = {"GG": (("config", "uac_autopilot.json"), _uac_quality),
                 "ASA": (("config", "asa_autopilot.json"), _asa_quality)}


def policy_overrides(root: Path) -> dict[str, Optional[tuple[str, str]]]:
    """{network: (thứ, giờ) lượt QUALITY theo policy đang có trên đĩa | None}. Đọc lỗi → None (dùng giờ gốc)."""
    out: dict[str, Optional[tuple[str, str]]] = {}
    for net, (rel, fn) in _POLICY_FILES.items():
        try:
            out[net] = fn(json.loads(Path(root).joinpath(*rel).read_text(encoding="utf-8-sig")))
        except Exception:  # noqa: BLE001
            out[net] = None
    return out


def runner_plan(root: Optional[Path] = None, *, overrides: Optional[dict] = None) -> dict[str, tuple[dict, ...]]:
    """Lịch đầy đủ của MỘT máy (mọi network) — giờ QUALITY theo policy trên đĩa nếu có."""
    ov = overrides if overrides is not None else (policy_overrides(root) if root else {})
    return {net: jobs(net, quality=ov.get(net)) for net in NETWORKS}


def product_quality(root: Path, network: str, code: Optional[str] = None) -> Optional[tuple[str, str]]:
    """(thứ, giờ) lượt QUALITY của (network, sản phẩm) theo policy trên đĩa — như engine tính khi cài: UAC đọc
    global.quality.weekly_run; ASA đọc _default.quality.schedule ⊕ khối <MÃ>.quality.schedule (khối sản phẩm chỉ siết).
    Đọc lỗi / thiếu → None (giờ gốc của REGISTRY). Dùng bởi taskreg.plan + autoupdate (tự làm mới lịch sau pull)."""
    net = check_network(network)
    rel, fn = _POLICY_FILES[net]
    try:
        raw = json.loads(Path(root).joinpath(*rel).read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return None
    if net == "ASA" and code and isinstance(raw, dict):
        blk = (((raw.get(str(code).upper()) or {}).get("quality") or {}).get("schedule")
               if isinstance(raw.get(str(code).upper()), dict) else None)
        if isinstance(blk, dict):
            base = dict((((raw.get("_default") or {}).get("quality") or {}).get("schedule") or {}))
            base.update(blk)
            raw = {"_default": {"quality": {"schedule": base}}}
    try:
        return fn(raw)
    except Exception:  # noqa: BLE001
        return None


def product_jobs(root: Path, network: str, code: Optional[str] = None) -> tuple[dict[str, Any], ...]:
    """Lịch của (network, sản phẩm) với giờ QUALITY theo policy trên đĩa (product_quality)."""
    return jobs(network, quality=product_quality(root, network, code))


# ----------------------------------------------------------------------------------------------- kiểm trùng phút
def _days(job: dict) -> set[str]:
    return {job["weekday"]} if job.get("weekday") else set(DOW_LONG)


def collisions(plan: dict[str, Iterable[dict]], *, scope: str = "cross") -> list[str]:
    """Các phút (trong cùng một thứ) có từ hai job trở lên bắt đầu. Rỗng = sạch.

    scope="cross": chỉ khi các job thuộc HAI engine khác nhau (đây là điều kiện cài lịch — hai engine dùng hai sổ, hai
    khoá sổ; trùng phút xuyên engine thì hai tiến trình cùng kéo/cùng gửi thư một lúc). scope="engine:<NET>": chỉ trùng
    phút BÊN TRONG một engine. scope="all": cả hai. Trùng trong UAC (POLL :00/:30 với lượt thử lại MAIN 11:00, AUTO_UP
    12:00, REFRESH 13:30/14:30, PACING 18:00) là thiết kế sẵn có của UAC: khoá sổ của engine tuần tự hoá hai tiến trình,
    POLL chỉ chạy việc đã duyệt; ASA không có trùng trong engine."""
    slots: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for net, js in plan.items():
        for j in js:
            for t in sorted(set(times_of(j))):
                for d in _days(j):
                    slots.setdefault((d, t), []).append((net, j["name"]))
    out = []
    for (d, t), who in sorted(slots.items()):
        uniq = sorted(set(who))
        nets = {n for n, _ in uniq}
        if len(uniq) < 2:
            continue
        if scope == "cross" and len(nets) < 2:
            continue
        if scope.startswith("engine:"):
            mine = [x for x in uniq if x[0] == scope.split(":", 1)[1]]
            if len(mine) < 2:
                continue
            uniq = mine
        out.append(f"{d} {t}: {', '.join(f'{n}.{j}' for n, j in uniq)}")
    return out


def pull_starts(plan: dict[str, Iterable[dict]]) -> list[tuple[str, str, str]]:
    """(thứ, giờ, network.job) của mọi lần BẮT ĐẦU một job có bước kéo số."""
    out = []
    for net, js in plan.items():
        for j in js:
            if j.get("pull"):
                for t in times_of(j):
                    for d in _days(j):
                        out.append((d, t, f"{net}.{j['name']}"))
    return sorted(out)


def check_runner_plan(root: Optional[Path] = None, *, network: Optional[str] = None,
                      quality: Optional[tuple[str, str]] = None, overrides: Optional[dict] = None) -> list[str]:
    """Lỗi trùng phút XUYÊN ENGINE của lịch runner + trùng phút MỚI trong chính engine `network` (khác các cặp sẵn có
    của lịch gốc). `network` + `quality`: giờ QUALITY mà engine đó SẮP cài (đè bản đọc từ đĩa)."""
    ov = dict(overrides if overrides is not None else (policy_overrides(root) if root else {}))
    if network and quality:
        ov[check_network(network)] = quality
    plan = runner_plan(overrides=ov)
    out = collisions(plan)
    if network:
        net = check_network(network)
        known = set(collisions(runner_plan(overrides={}), scope=f"engine:{net}"))
        out += [x for x in collisions(plan, scope=f"engine:{net}") if x not in known]
    return out


def task_name(network: str, code: str, job: str) -> str:
    """Tên task Task Scheduler (giữ tên cũ của từng engine để `-Force` thay đúng task đã cài)."""
    net = check_network(network)
    return f"UAC Autopilot {code} {job}" if net == "GG" else f"ASA-Autopilot-{code}-{job}"


_TASK_PREFIX = {"GG": "UAC Autopilot ", "ASA": "ASA-Autopilot-"}
_TASK_SEP = {"GG": " ", "ASA": "-"}
LAUNCHD_PREFIX = "com.eup.autopilot"   # agnostic-ok: tên miền đảo ngược của CÔNG TY (không phải sản phẩm) làm tiền tố nhãn launchd — DESIGN2 M-a; chỗ DUY NHẤT, nơi khác dùng hằng này


def parse_task_name(name: str) -> Optional[tuple[str, str, str]]:
    """Đảo task_name: tên task → (network, MÃ, job); tên lạ → None. Job không chứa dấu cách / '-' (sổ lịch) nên tách
    từ phải."""
    s = str(name or "")
    for net, pre in _TASK_PREFIX.items():
        if s.startswith(pre):
            rest = s[len(pre):]
            code, sep, job = rest.rpartition(_TASK_SEP[net])
            if sep and code and job:
                return net, code, job
    return None


def launchd_label(network: str, code: str, job: str) -> str:
    """Nhãn LaunchAgent (macOS) của một task: <LAUNCHD_PREFIX>.<net>.<mã>.<job> — chữ thường, chỉ a-z 0-9 _ -."""
    import re as _re   # noqa: WPS433
    net = check_network(network)
    parts = [_re.sub(r"[^a-z0-9_-]", "-", str(x).strip().lower()) for x in (net, code, job)]
    return LAUNCHD_PREFIX + "." + ".".join(parts)
