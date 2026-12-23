#!/usr/bin/env python3
"""autoupdate — sau `git pull` trên máy đang chạy Autopilot: làm mới lịch (Windows: Task Scheduler; macOS: launchd
LaunchAgent) nếu bản code mới đổi lịch (R6).

Gọi từ hook git (.githooks/post-merge, post-rewrite khi $1=rebase, post-checkout khi cờ=1 + HEAD đổi + không có rebase
đang dở, post-commit khi commit KẾT THÚC một lần gộp bị xung đột — git không chạy post-merge trong trường hợp đó):
    python scripts/autopilot_core/autoupdate.py --hook post-merge|post-rewrite|post-checkout|post-commit [đối số]
- Không có .autopilot-runtime/installed.json (máy không cài lịch) → thoát NGAY, không in gì.
- Có → với mỗi (network, sản phẩm) đã cài: dựng lại lịch từ bản code + policy trên đĩa (taskreg.plan, cùng python /
  thư mục chạy đã ghi lúc cài), so dấu vân tay; khác → đăng ký lại task (thay đúng tên cũ, gỡ task không còn trong
  lịch), cập nhật installed.json. Code mới tự có hiệu lực ở lượt chạy kế (mỗi lượt là một tiến trình mới).
- macOS (M-c): đăng ký lại bằng MÔI TRƯỜNG ĐÃ CHỐT LÚC CÀI (installed.json → env: PATH có claude / git Homebrew…) —
  KHÔNG lấy PATH của tiến trình hook (app git GUI có PATH tối thiểu). Job đang chạy → KHÔNG bootout (giết lượt — H5):
  plist mới ghi sẵn, nhãn chờ nạp lại, launch.py nạp khi lượt xong (dòng in ghi "chờ nạp lại"); lần chạy sau của hook /
  --apply cũng nạp các nhãn chờ đã rảnh. Nhãn đã cài mà launchd chưa nạp (đăng nhập lại, bị gỡ tay…) → nạp lại.
- In ĐÚNG MỘT dòng. LUÔN thoát 0 ở chế độ hook (hook không được làm hỏng git pull), có trần thời gian cứng, làm sạch
  biến môi trường git (GIT_DIR, GIT_INDEX_FILE… do git đặt cho hook). Không mạng, không commit, không sửa file đang
  theo dõi, không gửi thư. Ghi kết quả gần nhất vào .autopilot-runtime/autoupdate_last.json; hook không tìm thấy
  Python cũng ghi ok=false vào đó.

KIỂM PHÍA ENGINE (E2E-REAL-5 · GIT-CLAIMS-4) — không phải mọi đường đổi code đều qua hook (`git reset --hard`,
`git pull --rebase` mà mọi commit cục bộ đã có ở upstream, client GUI giấu dòng in của hook…):
    health(root) -> {installed, ok, problems:[{severity, text}], stale:[(NET:MÃ)], tz_note}
  — KHÔNG mạng, rẻ: đọc autoupdate_last.json (ok=false → P1) + so dấu vân tay lịch của code / policy / múi giờ hiện
  tại với installed.json (lệch → P2) + python đã ghi còn không (mất → P1; macOS: brew upgrade xoá python Cellar) +
  macOS: plist còn trên đĩa, đã nạp vào launchd, không bị TẮT ở Login Items (P1), không kẹt chờ nạp lại (P2) —
  `launchctl print` chỉ đọc. Preflight + dòng đầu báo cáo ngày của engine gọi hàm này; heal(root) = áp lại khi lệch
  (cùng đường với --apply).

Tay (Mac: python3):
    python scripts/autopilot_core/autoupdate.py --check     # chỉ báo lịch nào lệch, không đăng ký
    python scripts/autopilot_core/autoupdate.py --apply     # đăng ký lại lịch lệch (mã thoát 1 nếu lỗi)
    python scripts/autopilot_core/autoupdate.py --health    # như health(): in vấn đề, mã thoát 1 nếu có
    python scripts/autopilot_core/autoupdate.py --selftest
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from autopilot_core import taskreg as _TR  # noqa: E402
else:
    from . import taskreg as _TR

REPO = Path(__file__).resolve().parents[2]
HOOKS = ("post-merge", "post-rewrite", "post-checkout", "post-commit")
HARD_LIMIT_S = 240.0         # trần cứng cả lượt (hook): quá giờ → in một dòng, thoát 0
SOFT_LIMIT_S = 180.0         # trước mỗi sản phẩm: quá giờ thì dừng, báo lệnh --apply
LAST_REL = (".autopilot-runtime", "autoupdate_last.json")
_GIT_ENV_DROP = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY",
                 "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_CONFIG_PARAMETERS",
                 "GIT_CONFIG_COUNT", "GIT_REFLOG_ACTION", "GIT_EDITOR", "GIT_QUARANTINE_PATH")
# MAC-REAL-2: in đúng python đã cài cho lịch (.autopilot-runtime/python / .venv/bin/python) — python3 trơn trên Mac
# Homebrew không có thư viện của lịch
APPLY_CMD = _TR.py_cmd() + " scripts/autopilot_core/autoupdate.py --apply"
PREFIX = "[autopilot]"


def clean_git_env(env: Optional[dict] = None) -> dict:
    """Bỏ biến môi trường git do hook đặt (trỏ repo/index) — sửa TẠI CHỖ os.environ nếu env=None."""
    target = os.environ if env is None else env
    for k in list(target):
        if k in _GIT_ENV_DROP or k.startswith(("GIT_CONFIG_KEY_", "GIT_CONFIG_VALUE_")):
            target.pop(k, None)
    return target


def _git_path(root: Path, name: str) -> Optional[Path]:
    try:
        cp = subprocess.run(["git", "-C", str(root), "rev-parse", "--git-path", name], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=20, env=clean_git_env(dict(os.environ)))
    except Exception:  # noqa: BLE001
        return None
    if cp.returncode != 0 or not cp.stdout.strip():
        return None
    p = Path(cp.stdout.strip())
    return p if p.is_absolute() else Path(root) / p


def rebase_in_progress(root: Path) -> bool:
    return any((p is not None and p.is_dir()) for p in (_git_path(root, "rebase-merge"), _git_path(root, "rebase-apply")))


def _gate(hook: str, args: list[str], root: Path) -> Optional[str]:
    """None = chạy; ngược lại lý do bỏ qua (im lặng)."""
    if hook == "post-rewrite":
        return None if (args[:1] == ["rebase"]) else "post-rewrite không phải rebase"
    if hook == "post-checkout":
        if len(args) < 3 or args[2] != "1":
            return "checkout file, không đổi nhánh"
        if args[0] == args[1]:
            return "HEAD không đổi"
        if rebase_in_progress(root):
            return "rebase đang dở — chờ post-rewrite"
    return None


def read_last(root: Optional[Path] = None) -> Optional[dict]:
    """Kết quả lần tự cập nhật lịch gần nhất (.autopilot-runtime/autoupdate_last.json) — None = chưa có / không đọc được."""
    try:
        d = json.loads(Path(root or REPO).joinpath(*LAST_REL).read_text(encoding="utf-8-sig"))
        return d if isinstance(d, dict) else None
    except Exception:  # noqa: BLE001
        return None


def _plat(e: dict, platform: Optional[str]) -> str:
    """Nền của một mục installed.json: tham số (selftest) → nền đã ghi lúc cài → nền đang chạy."""
    return str(platform or e.get("platform") or sys.platform)


def _entry_env(e: dict, plat: str, py: str) -> Optional[dict]:
    """macOS: môi trường chốt lúc cài (installed.json); mục cũ thiếu → dựng lại từ python đã ghi. Nền khác: None."""
    if plat != "darwin":
        return None
    env = e.get("env")
    return dict(env) if isinstance(env, dict) and env.get("PATH") else _TR.launchd_env(py or sys.executable)


def health(root: Optional[Path] = None, *, platform: Optional[str] = None, runner: Any = None) -> dict[str, Any]:
    """Sức khoẻ lịch đã cài của MÁY NÀY, không mạng (E2E-REAL-5 · GIT-CLAIMS-4). Không cài → installed=False, ok=True.
    problems: [{"severity": "P1"|"P2", "text"}] — engine đưa vào preflight + dòng đầu báo cáo ngày. macOS: thêm sức khoẻ
    LaunchAgent (taskreg.launchd_problems — `launchctl print` chỉ đọc, runner tiêm được) cho mục cài qua launchd."""
    root = Path(root) if root is not None else REPO
    out: dict[str, Any] = {"installed": False, "ok": True, "problems": [], "stale": [], "tz_note": ""}
    if not _TR.installed_path(root).exists():
        return out
    out["installed"] = True
    probs: list[dict[str, str]] = []
    inst = _TR.load_installed(root)
    if inst.get("_error"):
        probs.append({"severity": "P1", "text": f".autopilot-runtime/installed.json hỏng ({inst['_error'][:120]}) — "
                      "chạy lại `run.py --product <MÃ> install --yes`"})
    last = read_last(root)
    if last is not None and last.get("ok") is False:
        why = "; ".join(str(x) for x in (last.get("failed") or [])) or str(last.get("line") or "")
        probs.append({"severity": "P1", "text": (f"tự cập nhật lịch sau {last.get('hook') or 'lần chạy tay'} lúc "
                                                 f"{last.get('at') or '?'} LỖI: {why[:220]} — lịch cũ vẫn chạy; chạy: "
                                                 f"{APPLY_CMD}")})
    stale: list[str] = []
    stale_plats: set[str] = set()
    for key, e in sorted((inst.get("entries") or {}).items()):
        py = str(e.get("python") or "")
        plat = _plat(e, platform)
        if plat in _TR.SUPPORTED_PLATFORMS and py and not Path(py).exists():
            probs.append({"severity": "P1", "text": f"{key}: python đã ghi lúc cài không còn ({py}) — task không chạy "
                          "được" + (" (Homebrew nâng cấp Python?)" if plat == "darwin" else "")
                          + "; cài lại `run.py --product <MÃ> install --yes`"})
            continue
        try:
            specs = _TR.plan(root, e["network"], e["product"], python=py or None,
                             workdir=Path(e.get("workdir") or root))
        except Exception as ex:  # noqa: BLE001
            probs.append({"severity": "P2", "text": f"{key}: không dựng được lịch ({type(ex).__name__}: {ex})"[:240]})
            continue
        if _TR.fingerprint(specs, platform=plat, env=_entry_env(e, plat, py)) != e.get("fingerprint"):
            stale.append(key)
            stale_plats.add(plat)
        if plat == "darwin" and e.get("labels"):
            try:
                probs.extend(_TR.launchd_problems(root, e, runner=runner))
            except Exception as ex:  # noqa: BLE001
                probs.append({"severity": "P2", "text": f"{key}: không kiểm được launchd ({type(ex).__name__}: {ex})"
                              [:240]})
    if stale:
        # tên lịch theo NỀN đã ghi lúc cài của các mục lệch (gate5 — không theo nền đang chạy)
        sname = _TR.scheduler_name(next(iter(stale_plats)) if len(stale_plats) == 1 else platform)
        probs.append({"severity": "P2", "text": (f"lịch {sname} LỆCH bản code / policy / múi "
                                                 f"giờ máy hiện tại ({', '.join(stale)}) — đổi code không qua hook "
                                                 "(reset, rebase, commit "
                                                 f"gộp…) hoặc đổi múi giờ máy; chạy: {APPLY_CMD}")})
    try:
        out["tz_note"] = str(_TR.tz_status(root).get("note") or "")
    except Exception:  # noqa: BLE001
        out["tz_note"] = ""
    out.update(problems=probs, stale=stale, ok=not probs)
    return out


def heal(root: Optional[Path] = None, *, runner: Any = None, platform: Optional[str] = None) -> tuple[int, str]:
    """Lịch lệch (health().stale) → đăng ký lại như --apply; không lệch → (0, ""). Engine gọi khi muốn tự sửa."""
    h = health(root, platform=platform, runner=runner)
    if not h["installed"] or not h["stale"]:
        return 0, ""
    return run("", [], root=root, runner=runner, apply=True, platform=platform)


def _write_last(root: Path, data: dict) -> None:
    try:
        p = Path(root).joinpath(*LAST_REL)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except OSError:
        pass


def run(hook: str = "", args: Optional[list[str]] = None, *, root: Optional[Path] = None, runner: Any = None,
        apply: bool = True, platform: Optional[str] = None, soft_limit: float = SOFT_LIMIT_S) -> tuple[int, str]:
    """→ (mã thoát của chế độ tay, một dòng tóm tắt; "" = im lặng). Chế độ hook dùng dòng, bỏ mã thoát."""
    root = Path(root) if root is not None else REPO
    args = list(args or [])
    if not _TR.installed_path(root).exists():
        return 0, ""
    if hook:
        why = _gate(hook, args, root)
        if why:
            return 0, ""
    t0 = time.monotonic()
    inst = _TR.load_installed(root)
    if inst.get("_error"):
        line = (f"{PREFIX} .autopilot-runtime/installed.json hỏng ({inst['_error'][:120]}) — chạy lại "
                "`run.py --product <MÃ> install --yes` để cài lại lịch")
        _write_last(root, {"at": _now(), "hook": hook, "ok": False, "line": line})
        return 1, line
    branch = _TR.current_branch(root)
    changed, same, failed, pending, notes = [], [], [], [], []
    darwin_entries = [e for e in inst["entries"].values() if _plat(e, platform) == "darwin" and e.get("labels")]
    if apply and darwin_entries and _TR.pending_reloads(root):
        # macOS (H5): plist mới đã ghi lúc job còn chạy — nạp các nhãn nay đã rảnh (nhãn còn chạy giữ chờ)
        rp = _TR.reload_pending(root, runner=runner)
        if rp.done:
            notes.append(f"đã nạp lại {len(rp.done)} lịch launchd chờ (lượt trước đã xong)")
        if rp.errors:
            failed.append("nạp lại lịch launchd chờ lỗi: " + "; ".join(rp.errors)[:200])
    for key, e in sorted(inst["entries"].items()):
        if time.monotonic() - t0 > soft_limit:
            pending.append(key)
            continue
        plat = _plat(e, platform)
        try:
            py = str(e.get("python") or "")
            if plat in _TR.SUPPORTED_PLATFORMS and py and not Path(py).exists():
                failed.append(f"{key}: python đã ghi lúc cài không còn ({py}) — cài lại `install --yes`")
                continue
            specs = _TR.plan(root, e["network"], e["product"], python=py or None,
                             workdir=Path(e.get("workdir") or root))
        except Exception as ex:  # noqa: BLE001
            failed.append(f"{key}: không dựng được lịch ({type(ex).__name__}: {ex})")
            continue
        env = _entry_env(e, plat, py)
        unloaded = []
        if apply and plat == "darwin" and e.get("labels"):
            # nhãn đã cài mà launchd chưa nạp (gỡ tay, plist mất…) → đăng ký lại dù dấu vân tay khớp
            unloaded = [x for x in e["labels"] if not _TR.plist_path(x).exists()
                        or not _TR.launchd_status(x, runner=runner)["loaded"]]
        if _TR.fingerprint(specs, platform=plat, env=env) == e.get("fingerprint") and not unloaded:
            same.append(key)
            continue
        if not apply:
            changed.append(key)
            continue
        clash = _TR.collisions(root, e["network"], e["product"])
        if clash:
            failed.append(f"{key}: lịch mới trùng phút với engine khác ({'; '.join(clash[:2])}) — giữ lịch cũ, sửa policy")
            continue
        # --apply / heal (người dùng chủ động) bật lại nhãn bị tắt; hook sau pull KHÔNG (chỉ báo) — MAC-REAL-6
        reg = _TR.register(specs, runner=runner, platform=plat, env=env, root=root, enable=not hook)
        if not reg.ok:
            failed.append(f"{key}: đăng ký lại lỗi ({'; '.join(reg.errors)[:160]})")
            continue
        if reg.deferred:
            notes.append(f"{key}: {len(reg.deferred)} lịch đang chạy dở — chờ nạp lại khi lượt đó xong")
        stale = sorted(set(e.get("tasks") or []) - {s.name for s in specs})
        if stale:
            un = _TR.unregister(stale, runner=runner, platform=plat, root=root)
            if not un.ok:
                notes.append(f"{key}: chưa gỡ được task cũ {', '.join(stale)}")
        _TR.record_install(root, e["network"], e["product"], specs, python=py or (sys.executable or "python"),
                           workdir=Path(e.get("workdir") or root), branch=e.get("branch"), platform=plat,
                           extra=_TR.darwin_entry_extra(specs, env or {}) if plat == "darwin" else None)
        changed.append(key)
        if e.get("branch") and branch and branch != e.get("branch"):
            notes.append(f"đang ở nhánh {branch}, lịch cài từ nhánh {e['branch']} — task chạy code của nhánh hiện tại")
    parts = []
    where = f"sau {hook}" if hook else ("kiểm" if not apply else "áp")
    if changed:
        parts.append(("lịch LỆCH bản code mới: " if not apply else "đã đăng ký lại lịch ") + ", ".join(changed))
    if same and not changed:
        parts.append(f"lịch không đổi ({len(same)} mục)")
    if failed:
        parts.append("LỖI: " + "; ".join(failed)[:300] + f" — chạy: {APPLY_CMD}")
    if pending:
        parts.append(f"hết giờ, chưa xét {', '.join(pending)} — chạy: {APPLY_CMD}")
    parts += notes
    line = f"{PREFIX} {where}: code mới có hiệu lực ở lượt chạy kế; " + "; ".join(parts or ["không có mục nào"])
    rc = 1 if (failed or pending or (changed and not apply)) else 0
    _write_last(root, {"at": _now(), "hook": hook, "ok": rc == 0, "changed": changed, "same": same,
                       "failed": failed, "pending": pending, "line": line})
    return rc, line


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main(argv: Optional[list[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    if "--selftest" in argv:
        return selftest()
    clean_git_env()
    root = REPO
    if "--root" in argv:
        i = argv.index("--root")
        root = Path(argv[i + 1])
        del argv[i:i + 2]
    if "--hook" in argv:
        i = argv.index("--hook")
        hook = argv[i + 1] if i + 1 < len(argv) else ""
        rest = argv[i + 2:]
        if hook not in HOOKS:
            return 0
        if not _TR.installed_path(root).exists():
            return 0                                         # máy không cài lịch: im lặng, ngay
        done = threading.Event()

        def _bail() -> None:
            if not done.is_set():
                print(f"{PREFIX} sau {hook}: quá {int(HARD_LIMIT_S)} giây — bỏ dở; chạy: {APPLY_CMD}", flush=True)
                os._exit(0)
        timer = threading.Timer(HARD_LIMIT_S, _bail)
        timer.daemon = True
        timer.start()
        try:
            _, line = run(hook, rest, root=root)
        except Exception as e:  # noqa: BLE001 — hook không bao giờ làm hỏng git pull
            line = f"{PREFIX} sau {hook}: lỗi tự cập nhật lịch ({type(e).__name__}: {e}) — chạy: {APPLY_CMD}"
        done.set()
        timer.cancel()
        if line:
            print(line, flush=True)
        return 0
    if "--health" in argv:
        h = health(root)
        if not h["installed"]:
            print(f"{PREFIX} máy này chưa cài lịch Autopilot.")
            return 0
        for pr in h["problems"]:
            print(f"{PREFIX} {pr['severity']}: {pr['text']}")
        if h["tz_note"]:
            print(f"{PREFIX} {h['tz_note']}")
        if h["ok"]:
            print(f"{PREFIX} lịch khớp bản code hiện tại; lần tự cập nhật gần nhất không lỗi.")
        return 0 if h["ok"] else 1
    if "--check" in argv or "--apply" in argv:
        rc, line = run("", [], root=root, apply="--apply" in argv)
        print(line or f"{PREFIX} máy này chưa cài lịch Autopilot (không có .autopilot-runtime/installed.json).")
        return rc
    print(__doc__)
    return 0


# ============================================================================================ selftest
def _selftest_darwin(check: Any, tmp: Path) -> None:  # noqa: C901 — kịch bản dài, đọc từ trên xuống
    """M-c / M-g: autoupdate + health trên nền darwin GIẢ LẬP (LaunchAgents tạm, launchctl giả)."""
    import plistlib
    from autopilot_core import runner as _RN  # noqa: WPS433
    with _TR.darwin_sandbox(tmp / "LaunchAgents_au"):
        root = tmp / "repo-mac"
        root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(root)], capture_output=True,
                       env=clean_git_env(dict(os.environ)))
        py = sys.executable
        fl = _TR.FakeLaunchctl()
        res = _TR.install(root, "GG", "ZZ", python=py, runner=fl, platform="darwin", git_hooks=False)
        e0 = _TR.load_installed(root)["entries"]["GG:ZZ"]
        labels = list(e0.get("labels") or [])
        check("darwin tiền đề: install qua launchctl giả → installed.json có env (PATH chốt) + nhãn",
              res["ok"] and labels and (e0.get("env") or {}).get("PATH"), str(res.get("errors")))
        rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
        check("darwin: lịch không đổi → không đăng ký lại (dấu vân tay theo env đã ghi)", rc == 0 and "không đổi" in line,
              line)
        rc, line = run("post-merge", [], root=root, runner=fl)
        check("darwin: hook không truyền nền → dùng nền đã ghi trong installed.json (darwin)", rc == 0
              and "không đổi" in line, line)
        (root / "config").mkdir(exist_ok=True)
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "14:05"}}}}), encoding="utf-8")
        saved_path = os.environ.get("PATH", "")
        os.environ["PATH"] = str(tmp / "path-toi-thieu")        # hook từ app git GUI: PATH tối thiểu
        try:
            n0 = len(fl.calls)
            rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
        finally:
            os.environ["PATH"] = saved_path
        lab_q = f"{_TR.LAUNCHD_PREFIX}.gg.zz.quality"
        pq = plistlib.loads(_TR.plist_path(lab_q).read_bytes())
        check("darwin: policy đổi sau pull → đăng ký lại (bootout + bootstrap qua launchctl giả), plist QUALITY thứ Sáu "
              "14:05", rc == 0 and "đã đăng ký lại lịch GG:ZZ" in line and any(c[1] == "bootstrap" for c in fl.calls[n0:])
              and {"Hour": 14, "Minute": 5, "Weekday": 5} in pq["StartCalendarInterval"], line)
        check("M-c: đăng ký lại dùng env ĐÃ CHỐT lúc cài (installed.json), KHÔNG lấy PATH tối thiểu của hook",
              pq["EnvironmentVariables"]["PATH"] == e0["env"]["PATH"]
              and _TR.load_installed(root)["entries"]["GG:ZZ"]["env"] == e0["env"], pq["EnvironmentVariables"]["PATH"])
        busy = f"{_TR.LAUNCHD_PREFIX}.gg.zz.main"
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "15:05"}}}}), encoding="utf-8")
        with _RN.exclusive_lock(_TR.job_lock_path(root, busy), timeout=1):
            n1 = len(fl.calls)
            rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
            hit = [c for c in fl.calls[n1:] if c[1] == "bootout" and c[2].endswith("/" + busy)]
            check("H5: lượt MAIN đang chạy → KHÔNG bootout nhãn đó (không giết lượt), chờ nạp lại; nhãn khác nạp ngay",
                  rc == 0 and not hit and busy in _TR.pending_reloads(root) and "chờ nạp lại" in line, line)
            rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
            check("H5: hook lần sau khi lượt VẪN chạy → vẫn giữ chờ", busy in _TR.pending_reloads(root), line)
        n2 = len(fl.calls)
        rc, line = run("", [], root=root, runner=fl, apply=True, platform="darwin")
        mine = [c[1] for c in fl.calls[n2:] if c[-1].endswith("/" + busy) or c[-1].endswith(busy + ".plist")]
        check("--apply sau khi lượt xong → nạp các nhãn chờ (bootout + bootstrap), danh sách chờ rỗng",
              rc == 0 and not _TR.pending_reloads(root) and "đã nạp lại 1 lịch" in line
              and mine[:2] == ["bootout", "bootstrap"], f"{line} {mine}")
        fl.loaded.pop(labels[3], None)
        rc, line = run("", [], root=root, runner=fl, apply=True, platform="darwin")
        check("--apply: nhãn đã cài mà launchd chưa nạp (đăng xuất / gỡ tay) → đăng ký lại dù lịch không đổi",
              rc == 0 and "đã đăng ký lại lịch GG:ZZ" in line and labels[3] in fl.loaded, line)
        h = health(root, platform="darwin", runner=fl)
        check("health darwin: sạch khi plist đủ + đã nạp + không tắt", h["ok"] and not h["problems"], str(h)[:300])
        _TR.plist_path(labels[1]).unlink()
        fl.disabled = {labels[2]}
        h = health(root, platform="darwin", runner=fl)
        txt = " | ".join(pr["text"] for pr in h["problems"])
        check("health darwin: plist mất + bị tắt (Allow in the Background) → P1 kèm lệnh --apply bằng ĐÚNG python đã "
              "cài (MAC-REAL-2)", not h["ok"] and sum(pr["severity"] == "P1" for pr in h["problems"]) >= 2
              and "Allow in the Background" in txt
              and f"{_TR.py_cmd('darwin', root=root)} scripts/autopilot_core/autoupdate.py --apply" in txt, txt)
        # MAC-REAL-6: nhãn bị TẮT — hook sau pull KHÔNG bật lại (chỉ báo); --apply (người dùng chủ động) bật lại + nạp
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "16:05"}}}}), encoding="utf-8")
        n_e = len(fl.calls)
        rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
        check("MAC-REAL-6: hook + nhãn bị TẮT → LỖI 'bị TẮT' + lệnh --apply, KHÔNG `launchctl enable`",
              rc == 1 and "bị TẮT" in line and "--apply" in line and not [c for c in fl.calls[n_e:] if c[1] == "enable"],
              line)
        rc, line = run("", [], root=root, runner=fl, apply=True, platform="darwin")
        check("MAC-REAL-6: --apply → `launchctl enable gui/<uid>/<nhãn>` rồi nạp lại → hết lỗi",
              rc == 0 and [c for c in fl.calls[n_e:] if c[1] == "enable"] and labels[2] in fl.loaded
              and labels[2] not in fl.disabled, line)
        fl.disabled = set()
        run("", [], root=root, runner=fl, apply=True, platform="darwin")
        check("--apply dựng lại plist mất → health sạch", health(root, platform="darwin", runner=fl)["ok"])
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "17:05"}}}}), encoding="utf-8")
        h = health(root, runner=fl)          # không truyền nền: tên lịch theo nền ĐÃ GHI lúc cài (darwin), không nền chạy
        txt = " | ".join(pr["text"] for pr in h["problems"])
        check("health: lịch Mac lệch → câu báo nêu 'launchd (LaunchAgent)' theo installed.json (không 'Task Scheduler')",
              "lịch launchd (LaunchAgent) LỆCH" in txt and "Task Scheduler" not in txt, txt)
        run("", [], root=root, runner=fl, apply=True, platform="darwin")
        data = json.loads(_TR.installed_path(root).read_text(encoding="utf-8"))
        data["entries"]["GG:ZZ"]["python"] = str(tmp / "Cellar" / "python@3.12" / "3.12.1" / "bin" / "python3.12")
        _TR.installed_path(root).write_text(json.dumps(data), encoding="utf-8")
        h = health(root, platform="darwin", runner=fl)
        rc, line = run("post-merge", [], root=root, runner=fl, platform="darwin")
        check("darwin: python ghi lúc cài đã mất (brew upgrade) → health P1 (Homebrew) + hook báo LỖI cài lại",
              any(pr["severity"] == "P1" and "Homebrew" in pr["text"] for pr in h["problems"])
              and "python đã ghi lúc cài không còn" in line, line)
        _TR.uninstall(root, "GG", "ZZ", runner=fl, platform="darwin")


def _find_sh() -> Optional[str]:
    sh = shutil.which("sh")
    if sh:
        return sh
    git = shutil.which("git")
    if git:
        base = Path(git).resolve().parent.parent
        for cand in (base / "bin" / "sh.exe", base / "usr" / "bin" / "sh.exe"):
            if cand.exists():
                return str(cand)
    return None


def selftest() -> int:  # noqa: C901
    ok, bad = 0, []

    def check(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    FR = _TR.FakeRunner
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "repo"
        root.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(root)], capture_output=True,
                       env=clean_git_env(dict(os.environ)))
        py = sys.executable
        fr = FR()
        rc, line = run("post-merge", [], root=root, runner=fr, platform="win32")
        check("không có installed.json → thoát 0 ngay, im lặng, không gọi PowerShell", rc == 0 and line == ""
              and not fr.calls)
        t = time.monotonic()
        cp = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--hook", "post-merge", "--root", str(root)],
                            capture_output=True, timeout=60)
        check("CLI --hook khi chưa cài: mã 0, không in, nhanh", cp.returncode == 0 and not cp.stdout.strip()
              and time.monotonic() - t < 20, cp.stdout.decode("utf-8", "replace"))
        res = _TR.install(root, "GG", "ZZ", python=py, runner=fr, platform="win32", git_hooks=False)
        res2 = _TR.install(root, "ASA", "ZZ", python=py, runner=fr, platform="win32", git_hooks=False)
        check("tiền đề: đã cài GG:ZZ + ASA:ZZ bằng runner giả", res["ok"] and res2["ok"])
        n0 = len(fr.calls)
        rc, line = run("post-merge", [], root=root, runner=fr, platform="win32")
        check("lịch không đổi → không đăng ký lại, in 1 dòng", rc == 0 and len(fr.calls) == n0
              and "không đổi" in line and "\n" not in line, line)
        (root / "config").mkdir()
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "14:05"}}}}), encoding="utf-8")
        rc, line = run("post-merge", [], root=root, runner=fr, platform="win32")
        reg_calls = fr.calls[n0:]
        check("lịch đổi (policy QUALITY mới sau pull) → gọi đăng ký lại ĐÚNG GG:ZZ (runner giả)",
              rc == 0 and len(reg_calls) == 1 and "UAC Autopilot ZZ QUALITY" in reg_calls[0]["script"]
              and "-DaysOfWeek Friday" in reg_calls[0]["script"] and "đã đăng ký lại lịch GG:ZZ" in line
              and "ASA:ZZ" not in line.split("đã đăng ký lại lịch")[1], line)
        e = _TR.load_installed(root)["entries"]["GG:ZZ"]
        check("installed.json cập nhật dấu vân tay mới",
              e["fingerprint"] == _TR.fingerprint(_TR.plan(root, "GG", "ZZ", python=py)))
        n1 = len(fr.calls)
        run("post-merge", [], root=root, runner=fr, platform="win32")
        check("chạy lại sau khi đã khớp → không gọi nữa", len(fr.calls) == n1)
        fp_ok = _TR.load_installed(root)["entries"]["GG:ZZ"]["fingerprint"]
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "FRI", "time": "14:10"}}}}), encoding="utf-8")
        rc, line = run("post-merge", [], root=root, runner=fr, platform="win32")
        check("bản pull làm lịch trùng phút (14:30 trùng POLL) → KHÔNG đăng ký, giữ lịch cũ, báo lỗi",
              rc == 1 and "trùng phút" in line and len(fr.calls) == n1
              and _TR.load_installed(root)["entries"]["GG:ZZ"]["fingerprint"] == fp_ok, line)
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "WED", "time": "15:25"}}}}), encoding="utf-8")
        old_fp = _TR.load_installed(root)["entries"]["GG:ZZ"]["fingerprint"]
        rc, line = run("post-merge", [], root=root, runner=FR(fail=True), platform="win32")
        check("đăng ký lại lỗi → báo LỖI + lệnh --apply, installed.json giữ bản cũ",
              rc == 1 and "LỖI" in line and "--apply" in line
              and _TR.load_installed(root)["entries"]["GG:ZZ"]["fingerprint"] == old_fp, line)
        last = json.loads(root.joinpath(*LAST_REL).read_text(encoding="utf-8"))
        check("ghi autoupdate_last.json (preflight đọc được)", last.get("ok") is False and last.get("failed"))
        rc, line = run("", [], root=root, runner=fr, apply=False, platform="win32")
        check("--check: chỉ báo lệch, không đăng ký", rc == 1 and "LỆCH" in line and len(fr.calls) == n1, line)
        # cổng của từng hook
        n2 = len(fr.calls)
        for hook, args, why in (("post-rewrite", ["amend"], "post-rewrite amend"),
                                ("post-checkout", ["a" * 40, "b" * 40, "0"], "checkout file (cờ 0)"),
                                ("post-checkout", ["a" * 40, "a" * 40, "1"], "HEAD không đổi")):
            rc, line = run(hook, args, root=root, runner=fr, platform="win32")
            check(f"bỏ qua: {why}", rc == 0 and line == "" and len(fr.calls) == n2, line)
        gp = _git_path(root, "rebase-merge")
        gp.mkdir(parents=True)
        rc, line = run("post-checkout", ["a" * 40, "b" * 40, "1"], root=root, runner=fr, platform="win32")
        check("post-checkout bỏ qua khi rebase đang dở (.git/rebase-merge)", line == "" and len(fr.calls) == n2, line)
        gp.rmdir()
        rc, line = run("post-checkout", ["a" * 40, "b" * 40, "1"], root=root, runner=fr, platform="win32")
        check("post-checkout đổi nhánh thật → chạy (đăng ký lại lịch lệch)", "đã đăng ký lại lịch GG:ZZ" in line
              and len(fr.calls) == n2 + 1, line)
        rc, line = run("post-rewrite", ["rebase"], root=root, runner=fr, platform="win32")
        check("post-rewrite rebase → chạy", line.startswith(PREFIX))
        h0 = health(root, platform="win32")
        check("health: lịch khớp + lần tự cập nhật cuối không lỗi → sạch", h0["installed"] and h0["ok"]
              and not h0["stale"], str(h0)[:300])
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "WED", "time": "16:05"}}}}), encoding="utf-8")
        run("post-merge", [], root=root, runner=FR(fail=True), platform="win32")
        hh = health(root, platform="win32")
        sev = {pr["severity"] for pr in hh["problems"]}
        check("E2E-REAL-5: health đọc autoupdate_last.json ok=false → P1 kèm lệnh --apply; lịch lệch → P2 (stale)",
              hh["installed"] and not hh["ok"] and "P1" in sev and "P2" in sev and "GG:ZZ" in hh["stale"]
              and any("--apply" in pr["text"] for pr in hh["problems"]), str(hh)[:400])
        rc_h, line_h = heal(root, runner=fr, platform="win32")
        hh2 = health(root, platform="win32")
        check("GIT-CLAIMS-4: heal() đăng ký lại lịch lệch (đổi code KHÔNG qua hook: reset/rebase/commit gộp) → health "
              "sạch", rc_h == 0 and "đã đăng ký lại lịch GG:ZZ" in line_h and hh2["ok"] and not hh2["stale"],
              f"{line_h} | {hh2}")

        class SlowRunner(FR):
            def __call__(self, argv: list[str], timeout: float) -> Any:
                time.sleep(0.4)
                return super().__call__(argv, timeout)
        (root / "config" / "uac_autopilot.json").write_text(json.dumps(
            {"global": {"quality": {"weekly_run": {"dow": "TUE", "time": "16:45"}}}}), encoding="utf-8")
        (root / "config" / "asa_autopilot.json").write_text(json.dumps(
            {"_default": {"quality": {"schedule": {"weekday": 1, "time_local": "16:55"}}}}), encoding="utf-8")
        rc, line = run("post-merge", [], root=root, runner=SlowRunner(), platform="win32", soft_limit=0.2)
        check("trần thời gian: quá giờ → dừng, báo mục chưa xét + lệnh --apply", "hết giờ" in line and "--apply" in line
              and rc == 1, line)
        _TR.installed_path(root).write_text("{hỏng", encoding="utf-8")
        rc, line = run("post-merge", [], root=root, runner=fr, platform="win32")
        check("installed.json hỏng → một dòng hướng dẫn cài lại", "hỏng" in line and "install --yes" in line, line)
        env = {"GIT_DIR": "x", "GIT_INDEX_FILE": "y", "GIT_CONFIG_KEY_0": "core.hooksPath", "PATH": "p"}
        clean_git_env(env)
        check("làm sạch env git của hook", env == {"PATH": "p"}, str(env))
        _selftest_darwin(check, Path(tmp))

        # ---- hook shell thật (sh): gọi bộ điều phối giả, kiểm điều kiện của hook ---------------------------------------
        sh = _find_sh()
        if not sh:
            check("tìm được sh để chạy hook (Git for Windows)", False, "không thấy sh")
        else:
            hrepo = Path(tmp) / "hookrepo"
            (hrepo / "scripts" / "autopilot_core").mkdir(parents=True)
            subprocess.run(["git", "init", "-q", "-b", "main", str(hrepo)], capture_output=True,
                           env=clean_git_env(dict(os.environ)))
            marker = hrepo / "called.txt"
            (hrepo / "scripts" / "autopilot_core" / "autoupdate.py").write_text(
                "import sys, pathlib\n"
                f"pathlib.Path(r'{marker}').open('a', encoding='utf-8').write(' '.join(sys.argv[1:]) + '\\n')\n",
                encoding="utf-8")
            hooks_src = REPO / ".githooks"

            def hook(name: str, *a: str) -> list[str]:
                before = marker.read_text(encoding="utf-8").splitlines() if marker.exists() else []
                env = clean_git_env(dict(os.environ))
                subprocess.run([sh, str(hooks_src / name), *a], cwd=str(hrepo), capture_output=True, timeout=60,
                               env=env)
                after = marker.read_text(encoding="utf-8").splitlines() if marker.exists() else []
                return after[len(before):]
            o, n = "a" * 40, "b" * 40
            check("hook post-checkout: chưa có installed.json → không gọi Python", hook("post-checkout", o, n, "1") == [])
            (hrepo / ".autopilot-runtime").mkdir()
            (hrepo / ".autopilot-runtime" / "installed.json").write_text('{"schema":1,"entries":{}}', encoding="utf-8")
            got = hook("post-checkout", o, n, "1")
            check("hook post-checkout: đổi nhánh → gọi autoupdate --hook post-checkout <cũ> <mới> 1",
                  got == [f"--hook post-checkout {o} {n} 1"], str(got))
            check("hook post-checkout: cờ 0 (checkout file) → bỏ qua", hook("post-checkout", o, n, "0") == [])
            check("hook post-checkout: HEAD không đổi → bỏ qua", hook("post-checkout", o, o, "1") == [])
            rm = hrepo / ".git" / "rebase-merge"
            rm.mkdir()
            check("hook post-checkout: rebase đang dở → bỏ qua (post-rewrite lo)",
                  hook("post-checkout", o, n, "1") == [])
            rm.rmdir()
            (hrepo / ".git" / "rebase-apply").mkdir()
            check("hook post-checkout: rebase-apply đang dở → bỏ qua", hook("post-checkout", o, n, "1") == [])
            (hrepo / ".git" / "rebase-apply").rmdir()
            check("hook post-rewrite rebase → gọi", hook("post-rewrite", "rebase") == ["--hook post-rewrite rebase"])
            check("hook post-rewrite amend → bỏ qua", hook("post-rewrite", "amend") == [])
            check("hook post-merge → gọi autoupdate --hook post-merge", "--hook post-merge 0" in hook("post-merge", "0"))
            # macOS: hook dùng python ghi lúc cài (.autopilot-runtime/python) TRƯỚC python3 trên PATH (app git GUI)
            fake_py = Path(tmp) / "py rt" / "fakepy"
            fake_py.parent.mkdir()
            fake_py.write_text("#!/bin/sh\n[ \"$1\" = \"-c\" ] && exit 0\n"
                               f"echo \"RT $*\" >> \"{marker.as_posix()}\"\n", encoding="utf-8", newline="\n")
            os.chmod(fake_py, 0o755)
            rtp = hrepo / ".autopilot-runtime" / "python"
            rtp.write_text(fake_py.as_posix() + "\n", encoding="utf-8", newline="\n")
            got_rt = hook("post-merge", "0")
            check("hook: .autopilot-runtime/python (python đã cài) được dùng TRƯỚC python3 trên PATH",
                  len(got_rt) == 1 and got_rt[0].startswith("RT ") and "--hook post-merge 0" in got_rt[0], str(got_rt))
            rtp.write_text((Path(tmp) / "khong-co" / "python3").as_posix() + "\n", encoding="utf-8", newline="\n")
            check("hook: python đã ghi không còn (brew upgrade) → lùi về python3 / python trên PATH",
                  hook("post-merge", "0") == ["--hook post-merge 0"])
            rtp.unlink()
            # GIT-CLAIMS-4: commit KẾT THÚC lần gộp bị xung đột (post-merge không chạy) → post-commit gọi; commit thường → không
            def gitc(*a: str) -> None:
                subprocess.run(["git", "-C", str(hrepo), "-c", "user.name=t", "-c", "user.email=t@example.test",
                                "-c", "commit.gpgsign=false", "-c", "core.hooksPath=" + str(Path(tmp) / "nohooks"), *a],
                               capture_output=True, env=clean_git_env(dict(os.environ)), timeout=60)
            (hrepo / "a.txt").write_text("1\n", encoding="utf-8")
            gitc("add", "a.txt")
            gitc("commit", "-q", "-m", "c1")
            check("hook post-commit: commit thường → không gọi Python", hook("post-commit") == [])
            gitc("checkout", "-q", "-b", "nhanh")
            (hrepo / "b.txt").write_text("1\n", encoding="utf-8")
            gitc("add", "b.txt")
            gitc("commit", "-q", "-m", "c2")
            gitc("checkout", "-q", "main")
            (hrepo / "c.txt").write_text("1\n", encoding="utf-8")
            gitc("add", "c.txt")
            gitc("commit", "-q", "-m", "c3")
            gitc("merge", "-q", "--no-ff", "--no-edit", "nhanh")
            check("hook post-commit: HEAD là commit gộp (kết thúc gộp có xung đột) → gọi autoupdate --hook post-commit",
                  hook("post-commit") == ["--hook post-commit"])
            last_p = hrepo / ".autopilot-runtime" / "autoupdate_last.json"
            env_np = {k: v for k, v in clean_git_env(dict(os.environ)).items() if k.upper() != "PATH"}
            env_np["PATH"] = str(Path(tmp) / "khong-co-python")
            cpn = subprocess.run([sh, str(hooks_src / "post-merge"), "0"], cwd=str(hrepo), capture_output=True,
                                 timeout=60, env=env_np)
            txt_np = (cpn.stdout + cpn.stderr).decode("utf-8", "replace")
            try:
                last_np = json.loads(last_p.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                last_np = {}
            check("E2E-REAL-5: hook KHÔNG tìm thấy Python trên máy có cài lịch → in cảnh báo + ghi autoupdate_last ok=false"
                  " (health báo P1), vẫn thoát 0", cpn.returncode == 0 and "Python" in txt_np
                  and last_np.get("ok") is False and any(pr["severity"] == "P1" for pr in health(
                      hrepo, platform="linux")["problems"]), f"{cpn.returncode} {txt_np[-200:]} {last_np}")
            for name in ("post-merge", "post-rewrite", "post-checkout", "post-commit"):
                src = (hooks_src / name).read_bytes()
                check(f".githooks/{name}: shebang, LF, luôn exit 0", src.startswith(b"#!/bin/sh") and b"\r\n" not in src
                      and src.rstrip().endswith(b"exit 0"))
    total = ok + len(bad)
    print(f"[autoupdate] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
