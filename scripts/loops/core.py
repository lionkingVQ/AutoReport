#!/usr/bin/env python3
"""Loop Framework — ENGINE core (paths/state/ledger/archive). PRODUCT-AGNOSTIC, namespace-aware.

Mỗi loop instance = 1 CONTEXT, có namespace lưu trữ riêng dưới insights/loops/<context_id>/.
Cột ledger (unit schema) do FAMILY khai. Cờ distilled + cycle giữ qua các vòng.
"""
import sys, json, csv, datetime
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[1]))
from product import focus, kb_dir, shared_kb_dir  # noqa: E402

PROJECT = focus()

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parents[2]
LOOPS_ROOT = kb_dir("insights", "loops", code=PROJECT)
PLAYBOOK_DIR = shared_kb_dir("frameworks", "playbooks")
REGISTRY_FILE = LOOPS_ROOT / "_registry.json"

DEFAULT_STATE = {"context": None, "project": None, "last_run_date": None,
                 "cycle": 1, "distill_threshold": 100, "last_distill_date": None,
                 "last_distill_cycle": 0, "cumulative_units": 0}


def today():
    return datetime.date.today().isoformat()


def _playbook_path(context_id, d):
    """Playbook MẶC ĐỊNH nằm ở KB dùng chung (frameworks/playbooks/<id>.md). Context khai `"playbook_scope": "product"`
    trong _registry.json thì playbook ở NGAY thư mục context của sản phẩm — bắt buộc với loop mà bài học là số của
    CHÍNH sản phẩm (vd change--google-ads--all): để ở KB dùng chung thì sản phẩm khác đọc được số của sản phẩm này."""
    try:
        for e in json.loads(REGISTRY_FILE.read_text(encoding="utf-8")):
            if e.get("id") == context_id and e.get("playbook_scope") == "product":
                return d / "playbook.md"
    except (OSError, ValueError):
        pass
    return PLAYBOOK_DIR / f"{context_id}.md"


def ctx_paths(context_id):
    d = LOOPS_ROOT / context_id
    return {
        "dir": d, "ledger": d / "ledger.csv", "state": d / "loop_state.json",
        "agg": d / "aggregates.json", "gold": d / "gold_set.json",
        "archive": d / "_archive", "verifier_health": d / "verifier_health.md",
        "distill_batch": d / "distill_batch.json",
        "playbook": _playbook_path(context_id, d),
    }


def load_state(paths):
    if paths["state"].exists():
        return {**DEFAULT_STATE, **json.loads(paths["state"].read_text(encoding="utf-8"))}
    return dict(DEFAULT_STATE)


def save_state(paths, s):
    paths["dir"].mkdir(parents=True, exist_ok=True)
    paths["state"].write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")


def read_ledger(paths):
    if not paths["ledger"].exists():
        return []
    with open(paths["ledger"], encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_ledger(paths, rows, cols):
    paths["dir"].mkdir(parents=True, exist_ok=True)
    with open(paths["ledger"], "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def unit_to_row(u, cols, period, cycle, distilled):
    r = {c: u.get(c, "") for c in cols}
    r["theme"] = u.get("theme", "")
    r["features"] = json.dumps(u.get("features", {}), ensure_ascii=False)
    r["period"], r["cycle"], r["distilled"] = period, cycle, distilled
    return r


def upsert_units(paths, scored_units, cols, period, current_cycle):
    """Merge units mới; GIỮ distilled + cycle-đầu-tiên của unit đã có."""
    prev = {r["unit_id"]: r for r in read_ledger(paths)}
    rows, new_count = [], 0
    for u in scored_units:
        uid = u["unit_id"]
        if uid in prev:
            distilled = str(prev[uid].get("distilled", "False")) == "True"
            first_cycle = prev[uid].get("cycle", current_cycle)
        else:
            distilled, first_cycle, new_count = False, current_cycle, new_count + 1
        rows.append(unit_to_row(u, cols, period, first_cycle, distilled))
    write_ledger(paths, rows, cols)
    return {"total": len(rows), "new": new_count,
            "undistilled": sum(1 for r in rows if str(r["distilled"]) != "True")}


def archive_rows(paths, rows, cols, cycle):
    paths["archive"].mkdir(parents=True, exist_ok=True)
    snap = paths["archive"] / f"ledger_cycle_{cycle:03d}.csv"
    with open(snap, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return snap
