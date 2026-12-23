#!/usr/bin/env python3
"""loop_job — job learning loop TUẦN của Autopilot cho một network (network-agnostic).

Context: GG → `autopilot--google-ads--all`, ASA → `autopilot--asa--all` (autopilot_core.networks.NETWORKS). Lịch:
thứ Hai sau bản xuất sổ (GG 11:20, ASA 11:50 — autopilot_core.schedule, cài cùng lệnh `install` của engine).

Các bước mỗi sản phẩm (nhịp theo skill learning-loop, .claude/skills/learning-loop/SKILL.md):
  1. `loop.py run` — mọi tuần (thu số + chấm, cửa sổ 180 ngày).
  2. `distill-prepare` — CHỈ khi lượt run báo chạm ngưỡng nén ("CHẠM NGƯỠNG NÉN"); distill-finalize là việc của
     người/Claude sau khi cập nhật playbook (không tự chạy).
  3. `measure` — tuần ISO chẵn, nếu adapter có measure() (GG có; ASA chưa) — đo các đợt từ 28 ngày trước.
  4. `audit` — tuần ISO chia hết cho 4.

AI CHẠY THẬT (D9 — bỏ "chỉ runner"): máy đang GIỮ KHOÁ `(NET, "LOOP")` trong sổ khoá chung (autopilot_core.claims —
nhánh `autopilot-claims`). `install` của engine gọi `ensure_loop_claim(NET)`: khoá LOOP còn trống thì xin, máy khác
đang giữ thì KHÔNG giành. Máy không giữ LOOP chỉ IN kế hoạch (mã thoát 0). Chưa có lõi khoá trên máy → không ai chạy
thật (fail-closed).

MÁY GIỮ LOOP ĐỌC SỔ CỦA MỌI SẢN PHẨM NETWORK ĐÓ (mỗi lượt gọi = sản phẩm chỉ định + quét mọi sản phẩm bật network,
mỗi sản phẩm tối đa MỘT lần/tuần ISO — dấu `.autopilot-runtime/loop/<NET>_<YYYY-Www>.json`):
  - máy giữ khoá (NET, MÃ) → `local`: bản xuất sổ đã làm sạch của chính máy (knowledge-base/actions/<area>/).
  - máy khác giữ (hoặc không ai giữ) → `mirror`: `claims.download_mirror(NET, MÃ, .autopilot-runtime/mirror/<NET>/<MÃ>/)`
    — CHỈ ĐỌC; bản xuất ĐÃ LÀM SẠCH có trong mirror (`…/knowledge-base/actions/<area>/<MÃ>_<area>-ledger_<kỳ>.jsonl`,
    qua `export.assert_clean`) được chép vào thư mục bản xuất cục bộ của sản phẩm — nơi adapter loop đọc. Không bao
    giờ ghi ngược lên mirror / sổ khoá, không đụng sổ máy (Audited/…/ledger).
  - mirror không có bản xuất (engine chưa đưa bản xuất vào mirror_files) nhưng máy có bản xuất cũ → `stale` (chạy, ghi
    rõ "số có thể cũ"); không có gì → bỏ sản phẩm, ghi rõ lý do.
GIỚI HẠN: mirror chỉ chứa file engine khai trong `mirror_files`. Sản phẩm của máy khác chỉ được chấm khi engine của máy
đó đưa BẢN XUẤT đã làm sạch vào mirror (sổ thô ký HMAC của máy kia không đọc thẳng được ở đây).
Trạng thái loop (ledger.csv, loop_state.json… trong knowledge-base/insights/loops/) do máy giữ LOOP ghi; máy khác
không sửa các file đó.

    python scripts/autopilot_core/loop_job.py --product <MÃ> --network GG|ASA   # giữ LOOP: chạy MÃ + quét; không: in
    python scripts/autopilot_core/loop_job.py --network ASA --all               # mọi sản phẩm bật ASA
    python scripts/autopilot_core/loop_job.py --product <MÃ> --network ASA --dry-run     # chỉ in kế hoạch
    python scripts/autopilot_core/loop_job.py --selftest
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from autopilot_core import export as CE  # noqa: E402
from autopilot_core import networks as NET  # noqa: E402

RUN_WINDOW_DAYS = 180
MEASURE_LOOKBACK_DAYS = 28
THRESHOLD_MARK = "CHẠM NGƯỠNG NÉN"
# adapter có measure() (đọc từ mã adapter thì phải import loops → để khai báo tường minh ở đây, selftest đối chiếu)
HAS_MEASURE = {"GG": True, "ASA": False}
LOOP_PRODUCT = "LOOP"                                     # khoá đặc biệt cấp network trong sổ khoá (D1/D9)
RUNTIME_REL = ".autopilot-runtime"
MIRROR_REL = (RUNTIME_REL, "mirror")                      # gitignore (cả .autopilot-runtime/)
DONE_REL = (RUNTIME_REL, "loop")


def plan(code: str, network: str, today: date, *, python: Optional[str] = None) -> list[dict[str, Any]]:
    """Các bước của tuần này: [{step, cmd, when}] — when ∈ always | threshold."""
    net = NET.check_network(network)
    ctx = NET.NETWORKS[net]["loop_context"]
    py = python or sys.executable or "python"
    base = [py, str(_SCRIPTS / "loops" / "loop.py"), "--product", code, "--context", ctx]
    wk = today.isocalendar()[1]
    out: list[dict[str, Any]] = [
        {"step": "run", "when": "always",
         "cmd": base + ["run", "--project", code, "--start", (today - timedelta(days=RUN_WINDOW_DAYS)).isoformat(),
                        "--end", today.isoformat()]},
        {"step": "distill-prepare", "when": "threshold", "cmd": base + ["distill-prepare", "--project", code]},
    ]
    if HAS_MEASURE[net] and wk % 2 == 0:
        out.append({"step": "measure", "when": "always",
                    "cmd": base + ["measure", "--project", code, "--applied",
                                   (today - timedelta(days=MEASURE_LOOKBACK_DAYS)).isoformat(),
                                   "--window", "14", "--lag", "7"]})
    if wk % 4 == 0:
        out.append({"step": "audit", "when": "always", "cmd": base + ["audit", "--project", code]})
    return out


def check_enabled(code: str, network: str, *, projects: Optional[dict] = None,
                  contexts: Optional[list[str]] = None) -> Optional[str]:
    """None = được chạy; ngược lại lý do (tiếng Việt). Không lùi về sản phẩm khác."""
    net = NET.check_network(network)
    if projects is None:
        import registry
        try:
            projects = {code: registry.project(code)}
        except Exception as e:  # noqa: BLE001
            return f"mã {code} chưa khai trong config/projects.json: {e}"
    p = projects.get(code)
    if not isinstance(p, dict):
        return f"mã {code} chưa khai trong config/projects.json"
    if net not in NET.enabled_networks(p):
        return f"{code} chưa bật `{NET.NETWORKS[net]['project_flag']}` — không chạy loop {net}"
    if contexts is None:
        from product import kb_dir
        f = kb_dir("insights", "loops", code=code) / "_registry.json"
        try:
            contexts = [e.get("id") for e in json.loads(f.read_text(encoding="utf-8"))]
        except Exception:  # noqa: BLE001
            contexts = []
    if NET.NETWORKS[net]["loop_context"] not in contexts:
        return (f"context {NET.NETWORKS[net]['loop_context']} chưa đăng ký trong _registry.json của {code} "
                "(máy dev đăng ký rồi commit)")
    return None


def execute(steps: list[dict[str, Any]], *, runner: Callable[..., Any] = subprocess.run,
            cwd: Optional[Path] = None) -> list[dict[str, Any]]:
    """Chạy tuần tự; distill-prepare chỉ khi lượt run in dấu chạm ngưỡng. Một bước lỗi không chặn bước sau."""
    res: list[dict[str, Any]] = []
    hit = False
    for st in steps:
        if st["when"] == "threshold" and not hit:
            res.append({"step": st["step"], "skipped": "chưa chạm ngưỡng nén"})
            continue
        try:
            cp = runner(st["cmd"], cwd=str(cwd or _SCRIPTS.parent), capture_output=True, text=True,
                        encoding="utf-8", errors="replace", timeout=3600)
            rc, out = int(getattr(cp, "returncode", 1)), str(getattr(cp, "stdout", "") or "")
        except Exception as e:  # noqa: BLE001
            rc, out = -1, f"{type(e).__name__}: {e}"
        if st["step"] == "run" and THRESHOLD_MARK in out:
            hit = True
        res.append({"step": st["step"], "rc": rc, "tail": out.strip().splitlines()[-3:] if out.strip() else []})
    return res


# ----------------------------------------------------------------------------------------------- khoá LOOP (D9)
def _claims():
    """Lõi khoá (autopilot_core.claims) — import lười; chưa có → None (không ai chạy thật: fail-closed)."""
    try:
        from autopilot_core import claims as _CL  # noqa: WPS433
        return _CL
    except Exception:  # noqa: BLE001
        return None


def _ok(r: Any) -> bool:
    return r is True or (r is not None and r is not False and bool(getattr(r, "ok", False)))


def _holder_text(claim: Any) -> str:
    if not isinstance(claim, dict):
        return ""
    h = claim.get("holder") or {}
    who = "/".join(str(h.get(k) or "?") for k in ("host", "user"))
    handle = f" ({h.get('handle')})" if h.get("handle") else ""
    return f"máy {who}{handle}"


def loop_holder(network: str, *, holds: Optional[Callable[..., Any]] = None, fetch: bool = True) -> tuple[bool, str]:
    """(máy này đang giữ khoá (NET, "LOOP")?, lý do đọc được). fetch lỗi → lõi khoá dùng ref đã fetch (offline grace)."""
    net = NET.check_network(network)
    fn = holds
    if fn is None:
        cl = _claims()
        if cl is None:
            return False, "chưa có lõi khoá (scripts/autopilot_core/claims.py) — không máy nào chạy loop thật"
        fn = cl.holds
    try:
        r = fn(net, LOOP_PRODUCT, fetch=fetch)
    except Exception as e:  # noqa: BLE001
        return False, f"không đọc được sổ khoá: {type(e).__name__}: {e}"
    if _ok(r):
        return True, "máy này giữ khoá LOOP" + (" (ngoại tuyến — dùng sổ khoá đã fetch)" if getattr(r, "offline", False)
                                                 else "")
    other = _holder_text(getattr(r, "claim", None))
    why = str(getattr(r, "reason", "") or "")
    return False, (f"khoá ({net}, LOOP) do {other} giữ" if other else (why or f"máy này không giữ khoá ({net}, LOOP)"))


def _machine_id(root: Optional[Path] = None) -> str:
    try:
        from autopilot_core import machine as _MC  # noqa: WPS433
        return str(_MC.machine_id(root) or "")
    except Exception:  # noqa: BLE001
        return ""


def _root_kw(root: Optional[Path]) -> dict[str, Any]:
    """Gốc repo của sổ khoá + machine.json — engine truyền gốc hiện hành (registry.repo_root()); None = mặc định lõi."""
    return {"root": Path(root)} if root is not None else {}


def ensure_loop_claim(network: str, *, claims_mod: Any = None, my_machine_id: Optional[str] = None,
                      root: Optional[Path] = None) -> tuple[bool, str]:
    """Cho `install` của engine: khoá (NET, "LOOP") còn trống → xin; máy này đang giữ → làm mới; máy khác giữ (kể cả đã
    HẾT hạn) → KHÔNG giành (takeover chỉ làm tay qua claims.py). Trả (máy này giữ LOOP sau lệnh?, lý do). `root` = gốc
    repo của engine (sổ khoá + machine.json của ĐÚNG checkout đang cài — không lấy gốc mặc định của lõi)."""
    net = NET.check_network(network)
    cl = claims_mod if claims_mod is not None else _claims()
    if cl is None:
        return False, "chưa có lõi khoá — bỏ qua khoá LOOP"
    try:
        r = cl.holds(net, LOOP_PRODUCT, fetch=True, **_root_kw(root))
    except Exception as e:  # noqa: BLE001
        return False, f"không đọc được sổ khoá: {type(e).__name__}: {e}"
    if _ok(r):
        return True, "máy này đã giữ khoá LOOP"
    if getattr(r, "offline", False):
        return False, "mất mạng — không nhận khoá mới khi ngoại tuyến"
    claim = getattr(r, "claim", None)
    if isinstance(claim, dict) and str(claim.get("status") or "").upper() == "ACTIVE":
        holder_id = str((claim.get("holder") or {}).get("machine_id") or "")
        if not holder_id or holder_id != (my_machine_id if my_machine_id is not None else _machine_id(root)):
            return False, f"khoá ({net}, LOOP) do {_holder_text(claim) or 'máy khác'} giữ — không giành"
        # khoá ACTIVE của CHÍNH máy này nhưng đã hết hạn → claim() làm mới (luật lõi khoá: ACTIVE của chính máy)
    try:
        c = cl.claim(net, LOOP_PRODUCT, reason="install: khoá LOOP còn trống", **_root_kw(root))
    except Exception as e:  # noqa: BLE001
        return False, f"xin khoá LOOP lỗi: {type(e).__name__}: {e}"
    if _ok(c) or (c is not None and not hasattr(c, "ok") and c is not False):
        return True, "đã nhận khoá LOOP"
    return False, str(getattr(c, "message", "") or getattr(c, "reason", "") or "không nhận được khoá LOOP")


def _py_cmd() -> str:
    """Lệnh python để in trong hướng dẫn (Mac: python3) — autopilot_core.runner.py_cmd."""
    from autopilot_core.runner import py_cmd   # noqa: WPS433
    return py_cmd()


def release_loop_claim(network: str, *, reason: str, claims_mod: Any = None,
                       root: Optional[Path] = None) -> tuple[bool, str]:
    """Cho `uninstall` của engine khi máy gỡ sản phẩm CUỐI CÙNG của network (R3: gỡ hệ thống → tự nhả để máy khác
    nhận). Chỉ nhả khi máy này đang giữ (NET, "LOOP"); không giữ → không làm gì. Trả (đã nhả?, lý do)."""
    net = NET.check_network(network)
    cl = claims_mod if claims_mod is not None else _claims()
    if cl is None:
        return False, "chưa có lõi khoá — không có khoá LOOP để nhả"
    try:
        if not _ok(cl.holds(net, LOOP_PRODUCT, fetch=True, **_root_kw(root))):
            return False, "máy này không giữ khoá LOOP — không cần nhả"
        r = cl.release(net, LOOP_PRODUCT, reason=reason, **_root_kw(root))
    except Exception as e:  # noqa: BLE001
        return False, (f"nhả khoá LOOP lỗi: {type(e).__name__}: {e} — thử lại: {_py_cmd()} scripts/autopilot_core/"
                       "claims.py "
                       f"release --network {net} --product {LOOP_PRODUCT} --reason \"...\" --yes")
    if getattr(r, "offline", False):
        return False, "mất mạng — chưa nhả được khoá LOOP; thử lại: " + str(getattr(r, "retry_cmd", "") or "")
    if r is False or (hasattr(r, "ok") and not getattr(r, "ok")):
        return False, str(getattr(r, "message", "") or getattr(r, "reason", "") or "không nhả được khoá LOOP")
    return True, "đã nhả khoá LOOP"


# ----------------------------------------------------------------------------------------------- nguồn sổ (D9)
def _kb_export_dir(code: str, network: str) -> Path:
    from product import kb_dir
    return kb_dir("actions", CE.AREAS[NET.check_network(network)], code=code)


def mirror_dir(root: Path, network: str, code: str) -> Path:
    return Path(root).joinpath(*MIRROR_REL, NET.check_network(network), str(code).upper())


def export_files(directory: Path, code: str, network: str) -> list[Path]:
    """Bản xuất đã làm sạch của (MÃ, NET) trong một thư mục (tên theo export.file_name)."""
    d = Path(directory)
    if not d.is_dir():
        return []
    out = []
    for f in sorted(d.glob("*.jsonl")):
        meta = CE.parse_file_name(f.name)
        if meta and meta["code"] == str(code).upper() and meta["network"] == NET.check_network(network):
            out.append(f)
    return out


def _clean_jsonl(data: bytes) -> bool:
    try:
        recs = [json.loads(ln) for ln in data.decode("utf-8").splitlines() if ln.strip()]
        CE.assert_clean(r for r in recs if isinstance(r, dict))
        return all(isinstance(r, dict) for r in recs)
    except Exception:  # noqa: BLE001
        return False


def stage_mirror_exports(mirror_root: Path, code: str, network: str, dest_dir: Path) -> dict[str, list[str]]:
    """Chép bản xuất ĐÃ LÀM SẠCH trong mirror (…/knowledge-base/actions/<area>/<MÃ>_<area>-ledger_<kỳ>.jsonl) vào thư
    mục bản xuất cục bộ của sản phẩm. Chỉ ĐỌC mirror; không xoá gì. Trùng tên khác nội dung → thay (máy giữ khoá là
    nguồn đúng); giống → bỏ qua; dòng không sạch (export.assert_clean) / hỏng → KHÔNG chép.
    Trả {"copied": [...], "same": [...], "rejected": [...]} (tên file)."""
    net = NET.check_network(network)
    area = CE.AREAS[net]
    res: dict[str, list[str]] = {"copied": [], "same": [], "rejected": []}
    root = Path(mirror_root)
    if not root.is_dir():
        return res
    for f in sorted(root.rglob("*.jsonl")):
        rel = "/" + f.relative_to(root).as_posix()
        if f"/knowledge-base/actions/{area}/" not in rel:
            continue
        meta = CE.parse_file_name(f.name)
        if not meta or meta["code"] != str(code).upper() or meta["network"] != net:
            continue
        data = f.read_bytes()
        if not _clean_jsonl(data):
            res["rejected"].append(f.name)
            continue
        dst = Path(dest_dir) / f.name
        if dst.is_file() and dst.read_bytes() == data:
            res["same"].append(f.name)
            continue
        Path(dest_dir).mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, dst)
        res["copied"].append(f.name)
    return res


def resolve_source(code: str, network: str, *, root: Path, holds: Optional[Callable[..., Any]] = None,
                   download: Optional[Callable[..., Any]] = None,
                   kb_export_dir: Callable[[str, str], Path] = _kb_export_dir) -> dict[str, Any]:
    """Nguồn sổ cho loop của (MÃ, NET) trên máy giữ LOOP: {source: local|mirror|stale|none, detail}."""
    net = NET.check_network(network)
    code = str(code).upper()
    cl = None if (holds is not None and download is not None) else _claims()
    h_fn = holds or (cl.holds if cl is not None else None)
    try:
        mine = bool(h_fn) and _ok(h_fn(net, code, fetch=False))
    except Exception:  # noqa: BLE001
        mine = False
    dest_kb = kb_export_dir(code, net)
    if mine:
        n = len(export_files(dest_kb, code, net))
        return {"source": "local", "detail": f"máy này giữ khoá ({net}, {code}) — sổ cục bộ ({n} file bản xuất)"}
    d_fn = download or (getattr(cl, "download_mirror", None) if cl is not None else None)
    mdir = mirror_dir(root, net, code)
    note = ""
    if d_fn is None:
        note = "chưa có lõi khoá để tải mirror"
    else:
        try:
            base = Path(root).joinpath(*MIRROR_REL).resolve()
            if mdir.exists() and base in mdir.resolve().parents:
                shutil.rmtree(mdir)                 # bộ đệm mirror của chính máy này (gitignore) — tải lại sạch
            mdir.mkdir(parents=True, exist_ok=True)
            got = d_fn(net, code, mdir)
            if got is False or (got is not None and hasattr(got, "ok") and not getattr(got, "ok")):
                note = "mirror không dùng được (" + str(getattr(got, "message", "") or "lõi khoá từ chối") + ")"
        except Exception as e:  # noqa: BLE001
            note = f"tải mirror lỗi ({type(e).__name__}: {e})"
    st = stage_mirror_exports(mdir, code, net, dest_kb) if not note else {"copied": [], "same": [], "rejected": []}
    if st["copied"] or st["same"]:
        return {"source": "mirror", "detail": (f"mirror của máy giữ khoá ({net}, {code}), chỉ đọc — chép "
                                               f"{len(st['copied'])} / giữ {len(st['same'])} file bản xuất"
                                               + (f"; bỏ {len(st['rejected'])} file không sạch" if st["rejected"]
                                                  else "")), "staged": st}
    local = export_files(dest_kb, code, net)
    why = note or ("mirror chưa có bản xuất đã làm sạch (engine của máy giữ khoá cần đưa bản xuất vào mirror_files)"
                   + (f"; bỏ {len(st['rejected'])} file không sạch" if st["rejected"] else ""))
    if local:
        return {"source": "stale", "detail": f"{why} — chạy trên {len(local)} file bản xuất cũ của máy này "
                                             "(số có thể cũ)"}
    return {"source": "none", "detail": f"{why} — không có sổ trong tay, bỏ {code}"}


# ----------------------------------------------------------------------------------------------- dấu tuần
def _week(today: date) -> str:
    y, w, _ = today.isocalendar()
    return f"{y}-W{w:02d}"


def done_path(root: Path, network: str, today: date) -> Path:
    return Path(root).joinpath(*DONE_REL, f"{NET.check_network(network)}_{_week(today)}.json")


def read_done(root: Path, network: str, today: date) -> dict[str, Any]:
    try:
        raw = json.loads(done_path(root, network, today).read_text(encoding="utf-8"))
        return raw if isinstance(raw, dict) else {}
    except Exception:  # noqa: BLE001
        return {}


def mark_done(root: Path, network: str, today: date, code: str, info: dict[str, Any]) -> None:
    p = done_path(root, network, today)
    cur = read_done(root, network, today)
    cur[str(code).upper()] = {**info, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(cur, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, p)


def network_products(network: str, *, projects: Optional[dict] = None) -> list[str]:
    """Mọi sản phẩm (active) bật network trong config/projects.json."""
    net = NET.check_network(network)
    if projects is None:
        import registry
        projects = {}
        for c in registry.project_codes():
            try:
                projects[c] = registry.project(c)
            except Exception:  # noqa: BLE001
                continue
    return sorted(c for c, p in projects.items() if isinstance(p, dict) and p.get("active") is not False
                  and net in NET.enabled_networks(p))


def targets(network: str, product: Optional[str], *, sweep: bool, projects: Optional[dict] = None) -> list[str]:
    first = [str(product).upper()] if product else []
    rest = network_products(network, projects=projects) if sweep else []
    return first + [c for c in rest if c not in first]


def run_network(network: str, codes: Iterable[str], today: date, *, root: Path,
                holds: Optional[Callable[..., Any]] = None, download: Optional[Callable[..., Any]] = None,
                runner: Callable[..., Any] = subprocess.run, projects: Optional[dict] = None,
                contexts: Optional[dict[str, list[str]]] = None,
                kb_export_dir: Callable[[str, str], Path] = _kb_export_dir, force: bool = False,
                python: Optional[str] = None) -> list[dict[str, Any]]:
    """Máy giữ LOOP: chạy loop cho từng sản phẩm (mỗi sản phẩm tối đa MỘT lần/tuần trừ khi force)."""
    net = NET.check_network(network)
    done = read_done(root, net, today)
    out: list[dict[str, Any]] = []
    for code in codes:
        code = str(code).upper()
        if not force and (done.get(code) or {}).get("ok"):
            out.append({"code": code, "skipped": f"đã chạy tuần {_week(today)} ({done[code].get('source')})"})
            continue
        why = check_enabled(code, net, projects=projects,
                            contexts=None if contexts is None else contexts.get(code, []))
        if why:
            out.append({"code": code, "skipped": why})
            continue
        src = resolve_source(code, net, root=root, holds=holds, download=download, kb_export_dir=kb_export_dir)
        if src["source"] == "none":
            out.append({"code": code, "skipped": src["detail"], "source": "none"})
            continue
        res = execute(plan(code, net, today, python=python), runner=runner)
        ok = all(r.get("skipped") or r.get("rc") == 0 for r in res)
        if ok:
            mark_done(root, net, today, code, {"ok": True, "source": src["source"]})
        out.append({"code": code, "source": src["source"], "detail": src["detail"], "steps": res, "ok": ok})
    return out


# ----------------------------------------------------------------------------------------------- selftest
def selftest() -> int:
    import tempfile
    from types import SimpleNamespace
    ok = bad = 0

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    mon_even = date(2026, 11, 9)          # ISO tuần 46 (chẵn, không chia hết 4)
    mon_44 = date(2026, 10, 26)           # ISO tuần 44 (chia hết 4)
    p = plan("ZZ", "GG", mon_even, python="py")
    chk("GG tuần chẵn: run + distill-prepare(ngưỡng) + measure, không audit",
        [s["step"] for s in p] == ["run", "distill-prepare", "measure"], str([s["step"] for s in p]))
    chk("lệnh đúng context + sản phẩm + cửa sổ 180 ngày",
        p[0]["cmd"][2:6] == ["--product", "ZZ", "--context", "autopilot--google-ads--all"]
        and "2026-05-13" in p[0]["cmd"] and p[2]["cmd"][-5] == "2026-10-12", str(p[0]["cmd"]))
    p = plan("ZZ", "ASA", mon_44, python="py")
    chk("ASA tuần 44: run + distill + audit; không measure (adapter ASA chưa có)",
        [s["step"] for s in p] == ["run", "distill-prepare", "audit"] and "autopilot--asa--all" in p[0]["cmd"])
    calls: list[list[str]] = []

    def fake(out_run: str):
        def _r(cmd, **kw):
            calls.append(cmd)
            return type("CP", (), {"returncode": 0, "stdout": out_run if "run" in cmd else "ok"})()
        return _r
    r = execute(plan("ZZ", "ASA", mon_44), runner=fake("RUN ...\n  (còn 40 unit tới ngưỡng 100)"))
    chk("chưa chạm ngưỡng → bỏ distill-prepare, vẫn audit",
        [x.get("skipped") is not None for x in r] == [False, True, False] and len(calls) == 2, str(r))
    calls.clear()
    r = execute(plan("ZZ", "ASA", mon_44), runner=fake(f"  >>> {THRESHOLD_MARK} (120>=100) — chạy distill-prepare"))
    chk("chạm ngưỡng → chạy distill-prepare", len(calls) == 3 and "distill-prepare" in calls[1], str(calls))
    pr = {"ZZ": {"google_uac_autopilot": True}, "YY": {"asa_autopilot": True}}
    chk("chưa bật network → từ chối", check_enabled("YY", "GG", projects=pr, contexts=[]) is not None)
    chk("chưa đăng ký context → từ chối", "chưa đăng ký" in str(check_enabled("ZZ", "GG", projects=pr, contexts=[])))
    chk("đủ điều kiện → None", check_enabled("ZZ", "GG", projects=pr, contexts=["autopilot--google-ads--all"]) is None)
    chk("mã lạ → từ chối, không lùi sản phẩm khác", check_enabled("QQ", "GG", projects=pr, contexts=[]) is not None)
    try:
        src_g = (_SCRIPTS / "loops" / "adapter_uac_autopilot.py").read_text(encoding="utf-8")
        src_a = (_SCRIPTS / "loops" / "adapter_asa_autopilot.py").read_text(encoding="utf-8")
        chk("HAS_MEASURE khớp mã adapter (GG có measure, ASA chưa)",
            ("\ndef measure(" in src_g) == HAS_MEASURE["GG"] and ("\ndef measure(" in src_a) == HAS_MEASURE["ASA"])
    except OSError as e:
        chk("đọc được mã adapter", False, str(e))

    # ---- D9: khoá LOOP + nguồn sổ (lõi khoá GIẢ — không git, không mạng)
    held = {("ASA", "LOOP"), ("ASA", "AB")}
    other = {"status": "ACTIVE", "holder": {"host": "MAY-B", "user": "nv", "handle": "ZzOp"}}

    def fake_holds(net, product, fetch=True):
        okk = (net, product) in held
        return SimpleNamespace(ok=okk, reason="" if okk else "máy khác giữ", claim=None if okk else other,
                               offline=False)
    hl, why = loop_holder("ASA", holds=fake_holds)
    chk("loop_holder: máy giữ (ASA, LOOP) → chạy thật", hl and "giữ khoá LOOP" in why, why)
    hl, why = loop_holder("GG", holds=fake_holds)
    chk("loop_holder: máy khác giữ (GG, LOOP) → không chạy, nêu máy/người giữ", not hl and "MAY-B/nv" in why
        and "ZzOp" in why, why)

    def boom(*a, **k):
        raise RuntimeError("git hỏng")
    chk("loop_holder: sổ khoá lỗi → không chạy (fail-closed)", loop_holder("ASA", holds=boom)[0] is False)

    class FakeClaims:
        def __init__(self, claim_obj=None, active_other=False, offline=False):
            self.claims: list = []
            self.active_other, self.offline = active_other, offline

        def holds(self, net, product, fetch=True):
            c = dict(other) if self.active_other else ({"status": "RELEASED"} if not self.claims else None)
            mine = bool(self.claims)
            return SimpleNamespace(ok=mine, reason="", claim=None if mine else c, offline=self.offline)

        def claim(self, net, product, *, takeover=False, reason=None, mirror_files=None):
            assert not takeover, "không bao giờ giành"
            self.claims.append((net, product, reason))
            return SimpleNamespace(ok=True, reason="", claim={"status": "ACTIVE"}, offline=False)

        def release(self, net, product, *, reason, mirror_files=None):
            self.released = (net, product, reason)
            self.claims.clear()
            return SimpleNamespace(ok=True, reason="", claim={"status": "RELEASED"}, offline=False)
    fc = FakeClaims()
    got = ensure_loop_claim("GG", claims_mod=fc)
    chk("ensure_loop_claim: khoá LOOP trống/RELEASED → xin (không takeover)", got[0] and fc.claims
        and fc.claims[0][:2] == ("GG", "LOOP"), str((got, fc.claims)))
    chk("ensure_loop_claim: đã giữ → không xin lại", ensure_loop_claim("GG", claims_mod=fc)[0] and len(fc.claims) == 1)
    fc2 = FakeClaims(active_other=True)
    got2 = ensure_loop_claim("ASA", claims_mod=fc2)
    chk("ensure_loop_claim: máy khác đang giữ → KHÔNG giành, nêu người giữ", not got2[0] and fc2.claims == []
        and "MAY-B" in got2[1], str(got2))
    fc3 = FakeClaims(offline=True)
    chk("ensure_loop_claim: ngoại tuyến → không nhận khoá mới", not ensure_loop_claim("ASA", claims_mod=fc3)[0]
        and fc3.claims == [])
    fc4 = FakeClaims(active_other=True)
    other["holder"]["machine_id"] = "id-cua-may-nay"
    got4 = ensure_loop_claim("ASA", claims_mod=fc4, my_machine_id="id-cua-may-nay")
    chk("ensure_loop_claim: khoá ACTIVE của CHÍNH máy (hết hạn) → làm mới, không phải giành", got4[0]
        and fc4.claims and fc4.claims[0][:2] == ("ASA", "LOOP"), str(got4))
    got5 = ensure_loop_claim("ASA", claims_mod=FakeClaims(active_other=True), my_machine_id="id-khac")
    other["holder"].pop("machine_id")
    chk("ensure_loop_claim: machine_id khác → vẫn không giành", not got5[0])
    rel = release_loop_claim("GG", reason="gỡ sản phẩm cuối của GG", claims_mod=fc)
    chk("release_loop_claim: máy đang giữ → nhả (lý do ghi sổ)", rel[0] and fc.released[:2] == ("GG", "LOOP")
        and not fc.claims, str(rel))
    chk("release_loop_claim: không giữ → không làm gì", not release_loop_claim("GG", reason="x", claims_mod=fc)[0]
        and not hasattr(fc2, "released") and not release_loop_claim("ASA", reason="x", claims_mod=fc2)[0]
        and not hasattr(fc2, "released"))

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        kb = {c: root / "products" / c / "knowledge-base" / "actions" / "asa-autopilot" for c in ("AB", "BB", "CC", "DD")}
        kbf = lambda code, net: kb[code]  # noqa: E731
        good_line = json.dumps({"export_schema": CE.EXPORT_SCHEMA, "network": "ASA", "product": "BB", "event": "X"})
        dirty_line = json.dumps({"product": "CC", "note": "gửi tới lead@example.test"})
        dl_calls: list = []

        def fake_download(net, code, dest):
            dl_calls.append((net, code))
            base = Path(dest) / "products" / code
            if code == "BB":
                f = base / "knowledge-base" / "actions" / "asa-autopilot" / f"BB_asa-autopilot-ledger_2026-W45.jsonl"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(good_line + "\n", encoding="utf-8")
                raw = base / "Audited" / "asa-autopilot" / "ledger" / "BB.jsonl"
                raw.parent.mkdir(parents=True, exist_ok=True)
                raw.write_text('{"hash": "x"}\n', encoding="utf-8")
            if code == "CC":
                f = base / "knowledge-base" / "actions" / "asa-autopilot" / f"CC_asa-autopilot-ledger_2026-W45.jsonl"
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(dirty_line + "\n", encoding="utf-8")
            return dest
        s_aa = resolve_source("AB", "ASA", root=root, holds=fake_holds, download=fake_download, kb_export_dir=kbf)
        chk("nguồn: máy giữ (ASA, AB) → local, KHÔNG tải mirror", s_aa["source"] == "local" and dl_calls == [], str(s_aa))
        s_bb = resolve_source("BB", "ASA", root=root, holds=fake_holds, download=fake_download, kb_export_dir=kbf)
        chk("nguồn: máy khác giữ BB → tải mirror vào .autopilot-runtime/mirror/ASA/BB, chép bản xuất sạch",
            s_bb["source"] == "mirror" and (kb["BB"] / "BB_asa-autopilot-ledger_2026-W45.jsonl").is_file()
            and (root / ".autopilot-runtime" / "mirror" / "ASA" / "BB").is_dir(), str(s_bb))
        chk("nguồn mirror: sổ thô (Audited/…/ledger) KHÔNG chép vào cây sản phẩm",
            not (root / "products" / "BB" / "Audited").exists())
        mirror_file = root / ".autopilot-runtime" / "mirror" / "ASA" / "BB" / "products" / "BB" / "knowledge-base" \
            / "actions" / "asa-autopilot" / "BB_asa-autopilot-ledger_2026-W45.jsonl"
        before = mirror_file.read_bytes()
        s_bb2 = resolve_source("BB", "ASA", root=root, holds=fake_holds, download=fake_download, kb_export_dir=kbf)
        chk("nguồn mirror lần 2: nội dung giống → 'giữ', mirror không bị sửa (chỉ đọc)",
            s_bb2["source"] == "mirror" and s_bb2["staged"]["same"] and mirror_file.read_bytes() == before, str(s_bb2))
        s_cc = resolve_source("CC", "ASA", root=root, holds=fake_holds, download=fake_download, kb_export_dir=kbf)
        chk("nguồn mirror: bản xuất có email (không sạch) → KHÔNG chép; không sổ cục bộ → bỏ (none)",
            s_cc["source"] == "none" and not kb["CC"].exists() and "không sạch" in s_cc["detail"], str(s_cc))
        kb["DD"].mkdir(parents=True)
        (kb["DD"] / "DD_asa-autopilot-ledger_2026-W40.jsonl").write_text(good_line + "\n", encoding="utf-8")
        s_dd = resolve_source("DD", "ASA", root=root, holds=fake_holds, download=fake_download, kb_export_dir=kbf)
        chk("nguồn: mirror không có bản xuất nhưng máy có bản xuất cũ → stale (ghi rõ số có thể cũ)",
            s_dd["source"] == "stale" and "số có thể cũ" in s_dd["detail"] and "mirror_files" in s_dd["detail"],
            str(s_dd))
        s_x = resolve_source("BB", "ASA", root=root, holds=fake_holds, download=boom, kb_export_dir=kbf)
        chk("nguồn: tải mirror lỗi → dùng bản đã chép trước (stale), nêu lỗi", s_x["source"] == "stale"
            and "tải mirror lỗi" in s_x["detail"], str(s_x))
        s_y = resolve_source("BB", "ASA", root=root, holds=fake_holds, kb_export_dir=kbf,
                             download=lambda n, c, d: SimpleNamespace(ok=False, message="sha256 lệch manifest"))
        chk("nguồn: lõi khoá báo mirror không dùng được (MirrorResult.ok=False) → không chép, stale + lý do",
            s_y["source"] == "stale" and "sha256 lệch" in s_y["detail"], str(s_y))

        projects = {c: {"asa_autopilot": True} for c in ("AB", "BB", "CC", "DD")}
        projects["EE"] = {"asa_autopilot": True, "active": False}
        projects["FF"] = {"google_uac_autopilot": True}
        chk("network_products: mọi sản phẩm active bật ASA",
            network_products("ASA", projects=projects) == ["AB", "BB", "CC", "DD"])
        chk("targets: sản phẩm chỉ định trước + quét phần còn lại, không trùng",
            targets("ASA", "cc", sweep=True, projects=projects) == ["CC", "AB", "BB", "DD"]
            and targets("ASA", "CC", sweep=False, projects=projects) == ["CC"])
        ctx = {c: ["autopilot--asa--all"] for c in ("AB", "BB", "CC")}
        calls.clear()
        res = run_network("ASA", ["AB", "BB", "CC", "DD"], mon_44, root=root, holds=fake_holds,
                          download=fake_download, runner=fake("ok"), projects=projects, contexts=ctx,
                          kb_export_dir=kbf, python="py")
        st = {x["code"]: (x.get("source"), bool(x.get("skipped"))) for x in res}
        chk("run_network: AB local + BB mirror chạy; CC (không sổ) + DD (chưa đăng ký context) bỏ có lý do",
            st == {"AB": ("local", False), "BB": ("mirror", False), "CC": ("none", True), "DD": (None, True)}
            and len([c for c in calls if "run" in c]) == 2, str(res))
        dn = read_done(root, "ASA", mon_44)
        chk("dấu tuần: AB + BB đã chạy tuần 2026-W44", set(dn) == {"AB", "BB"} and dn["BB"]["source"] == "mirror"
            and done_path(root, "ASA", mon_44).name == "ASA_2026-W44.json", str(dn))
        calls.clear()
        res2 = run_network("ASA", ["BB", "AB"], mon_44, root=root, holds=fake_holds, download=fake_download,
                           runner=fake("ok"), projects=projects, contexts=ctx, kb_export_dir=kbf, python="py")
        chk("lượt gọi thứ hai cùng tuần (task sản phẩm khác) → không chạy lại", calls == []
            and all("đã chạy tuần" in x.get("skipped", "") for x in res2), str(res2))
        res3 = run_network("ASA", ["BB"], mon_44, root=root, holds=fake_holds, download=fake_download,
                           runner=fake("ok"), projects=projects, contexts=ctx, kb_export_dir=kbf, force=True,
                           python="py")
        chk("--force → chạy lại", res3[0].get("source") == "mirror" and not res3[0].get("skipped"))

        def failing(cmd, **kw):
            return type("CP", (), {"returncode": 1, "stdout": "lỗi"})()
        res4 = run_network("ASA", ["AB"], mon_even, root=root, holds=fake_holds, download=fake_download,
                           runner=failing, projects=projects, contexts=ctx, kb_export_dir=kbf, python="py")
        chk("bước lỗi → không đánh dấu xong (lượt sau chạy lại)", res4[0]["ok"] is False
            and "AB" not in read_done(root, "ASA", mon_even))
    src = Path(__file__).read_text(encoding="utf-8")
    chk("không còn giả định runner cố định (is_runner / runner_block)",
        ("RN." + "is_runner") not in src and ("runner_" + "block(") not in src)
    print(f"loop_job selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"loop_job selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def _print_plan(code: str, network: str, steps: list[dict[str, Any]], head: str) -> None:
    print(head + f"loop {NET.NETWORKS[network]['loop_context']} cho {code}:")
    for st in steps:
        print(("  [nếu chạm ngưỡng] " if st["when"] == "threshold" else "  ") + " ".join(st["cmd"]))


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Learning loop tuần của Autopilot (máy giữ khoá LOOP của network)")
    ap.add_argument("--product", "-P")
    ap.add_argument("--network", choices=sorted(NET.NETWORKS))
    ap.add_argument("--all", action="store_true", help="Mọi sản phẩm bật network (máy giữ khoá LOOP)")
    ap.add_argument("--no-sweep", action="store_true", help="Chỉ sản phẩm chỉ định (không quét sản phẩm khác)")
    ap.add_argument("--force", action="store_true", help="Chạy lại dù tuần này đã chạy")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch")
    ap.add_argument("--today", help="Ngày chạy YYYY-MM-DD (mặc định hôm nay)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.network or not (a.product or a.all):
        ap.error("cần --network GG|ASA và --product <MÃ> (hoặc --all)")
    net = a.network
    code = a.product.upper() if a.product else None
    if code:
        why = check_enabled(code, net)
        if why:
            print(f"Không chạy loop: {why}")
            return 1
    today = date.fromisoformat(a.today) if a.today else date.today()
    root = _SCRIPTS.parent
    holder, why = (False, "--dry-run") if a.dry_run else loop_holder(net)
    if not holder:
        head = "(--dry-run) " if a.dry_run else f"(máy này không chạy loop thật — {why}; chỉ in) "
        for c in ([code] if code else network_products(net)):
            _print_plan(c, net, plan(c, net, today), head)
        return 0
    print(f"Máy này giữ khoá ({net}, LOOP) — {why}")
    codes = targets(net, code, sweep=(a.all or not a.no_sweep))
    results = run_network(net, codes, today, root=root, force=a.force)
    for r in results:
        if r.get("skipped"):
            print(f"  {r['code']}: bỏ — {r['skipped']}")
            continue
        print(f"  {r['code']} [{r['source']}] {r['detail']}")
        for s in r["steps"]:
            print(f"    {s['step']}: " + (s.get("skipped") or f"mã {s.get('rc')} — {' | '.join(s.get('tail') or [])}"))
    return 0 if all(r.get("skipped") or r.get("ok") for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
