#!/usr/bin/env python3
"""Session identity — ai đang làm việc trong phiên này, và nhánh cá nhân của người đó.

VÌ SAO CÓ FILE NÀY
Identity được hỏi ở đầu phiên (AskUserQuestion, header `Identity`) nhưng câu trả lời chỉ nằm trong
context của Claude — hook và git không nhìn thấy. Để cổng "commit/push về nhánh mang tên mình"
(`personal_branch_guard.py`) biết nhánh nào là của ai, câu trả lời phải được ghi ra một chỗ máy đọc được.

CÁCH GHI (không ai phải gõ lệnh)
  · Hook PostToolUse gác `AskUserQuestion` → `python scripts/session_identity.py hook` đọc câu trả lời
    của câu hỏi Identity, đối chiếu với `config/team-roster.md`, ghi lại.
  · Đường lui khi hook không bắt được (user khai identity giữa câu chat, không qua hộp thoại):
    `python scripts/session_identity.py set <Handle>`.
  · Máy chạy tự động (không có phiên tương tác): biến môi trường `MKT_IDENTITY=<Handle>`.

NƠI LƯU: `<git-common-dir>/session-identity.json` — nằm TRONG `.git/` nên không bao giờ bị commit,
không cần sửa .gitignore, và dùng chung giữa các worktree của cùng một clone.
Kho giữ identity THEO TỪNG PHIÊN (nhiều phiên Claude cùng một clone không làm nhau mất identity) cộng một
bản ghi "gần nhất" cho hook git ngoài phiên. Cổng của Claude chỉ tin identity đã khai TRONG PHIÊN này
(đúng luật "hỏi 1 lần mỗi phiên"); ghi file theo kiểu thay-nguyên-tử nên không ai đọc phải file dở.

NHÁNH CÁ NHÂN = handle viết thường (`AlphaDQ` → `alphadq`). Nếu remote đã có nhánh trùng handle
không phân biệt hoa/thường (vd `Alphadq`) thì dùng đúng tên đó, không tạo nhánh thứ hai.
Ngoại lệ khai ở `config/branch_policy.json` → `branch_overrides`.

Dùng:
    python scripts/session_identity.py set <Handle>
    python scripts/session_identity.py show
    python scripts/session_identity.py branch
    python scripts/session_identity.py --selftest
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

ROOT = Path(__file__).resolve().parent.parent
STORE_NAME = "session-identity.json"
POLICY_REL = Path("config") / "branch_policy.json"
ROSTER_REL = Path("config") / "team-roster.md"
ENV_IDENTITY = "MKT_IDENTITY"
MAX_SESSIONS = 40
_HANDLE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_.-]*$")


# ── git / đường dẫn ─────────────────────────────────────────────────────────────────────────

def _git(root: Path, *args: str, timeout: int = 15, err: bool = False) -> tuple[int, str]:
    """→ (rc, stdout). `err=True` gộp cả stderr — dùng cho thông báo lỗi, KHÔNG dùng khi cần parse stdout."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", LC_ALL="C")
    try:
        p = subprocess.run(["git", *args], cwd=str(root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout, env=env)
        out = ((p.stdout or "") + (("\n" + p.stderr) if err and p.stderr else "")) if err else (p.stdout or "")
        return p.returncode, out.strip()
    except Exception:
        return -1, ""


def store_path(root: Path = ROOT) -> Path:
    rc, out = _git(root, "rev-parse", "--git-common-dir")
    if rc == 0 and out:
        d = Path(out)
        if not d.is_absolute():
            d = root / d
        return d.resolve() / STORE_NAME
    return root / ".git" / STORE_NAME


def load_policy(root: Path = ROOT) -> dict:
    try:
        data = json.loads((root / POLICY_REL).read_text(encoding="utf-8-sig"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


# ── roster ──────────────────────────────────────────────────────────────────────────────────

def load_roster(root: Path = ROOT) -> dict[str, dict]:
    """Handle → {position, projects} đọc từ bảng trong `config/team-roster.md`."""
    roster: dict[str, dict] = {}
    try:
        text = (root / ROSTER_REL).read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return roster
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5:
            continue
        handle = cells[0]
        if handle.lower() == "handle" or not _HANDLE_RE.match(handle):
            continue
        roster[handle] = {"position": cells[2], "projects": cells[4]}
    return roster


def match_handle(text: str, roster: dict[str, dict]) -> str | None:
    """Handle trong roster xuất hiện NGUYÊN TỪ trong `text` (không phân biệt hoa/thường).

    Nhiều handle cùng xuất hiện → None (mơ hồ: không đoán). Handle ngắn không được khớp lẫn vào
    từ dài hơn, nên so theo ranh giới từ.
    """
    if not text:
        return None
    hits = []
    for handle in roster:
        if re.search(r"(?<![A-Za-z0-9_])" + re.escape(handle) + r"(?![A-Za-z0-9_])", text, re.IGNORECASE):
            hits.append(handle)
    return hits[0] if len(hits) == 1 else None


# ── nhánh cá nhân ───────────────────────────────────────────────────────────────────────────

def remote_branches(root: Path, remote: str = "origin") -> list[str]:
    rc, out = _git(root, "for-each-ref", f"refs/remotes/{remote}", "--format=%(refname)")
    if rc != 0:
        return []
    prefix = f"refs/remotes/{remote}/"
    return [r[len(prefix):] for r in out.splitlines() if r.startswith(prefix) and not r.endswith("/HEAD")]


def ls_remote_heads(root: Path, remote: str = "origin", timeout: int = 20) -> list[str]:
    """Tên nhánh THẬT trên remote (qua mạng) — dùng khi remote-tracking cục bộ chưa fetch nên không thấy
    nhánh cá nhân đã có với kiểu hoa/thường khác. Lỗi mạng → []."""
    rc, out = _git(root, "ls-remote", "--heads", remote, timeout=timeout)
    if rc != 0:
        return []
    return [ln.split("refs/heads/", 1)[1].strip() for ln in out.splitlines() if "refs/heads/" in ln]


def personal_branch(handle: str, root: Path = ROOT, remotes: list[str] | None = None,
                    policy: dict | None = None, network: bool = False) -> str:
    """Tên nhánh cá nhân. `network=True`: nếu chưa thấy nhánh trùng handle trong remote-tracking thì hỏi remote thật."""
    pol = policy if policy is not None else load_policy(root)
    overrides = pol.get("branch_overrides") or {}
    for key, val in overrides.items():
        if key.lower() == handle.lower() and isinstance(val, str) and val.strip():
            return val.strip()
    names = list(remotes) if remotes is not None else remote_branches(root, pol.get("remote") or "origin")
    if network and not any(b.lower() == handle.lower() for b in names):
        names += ls_remote_heads(root, pol.get("remote") or "origin")
    same = sorted(b for b in names if b.lower() == handle.lower())
    if same:
        return handle.lower() if handle.lower() in same else same[0]
    return handle.lower()


def foreign_personal_branches(mine: str, root: Path = ROOT, policy: dict | None = None,
                              remotes: list[str] | None = None) -> set[str]:
    """Nhánh cá nhân của NGƯỜI KHÁC trong roster (chữ thường) — không được đẩy vào."""
    roster = load_roster(root)
    names = remotes if remotes is not None else remote_branches(root)
    out: set[str] = set()
    for handle in roster:
        b = personal_branch(handle, root, names, policy)
        if b.lower() != mine.lower():
            out.add(b.lower())
    return out


# ── kho lưu ─────────────────────────────────────────────────────────────────────────────────

def read_store(root: Path = ROOT) -> dict:
    """→ {"last": {handle, source, set_at}, "sessions": {sid: {handle, set_at}}}. Hỏng/thiếu → rỗng."""
    try:
        data = json.loads(store_path(root).read_text(encoding="utf-8"))
    except Exception:
        return {"last": {}, "sessions": {}}
    if not isinstance(data, dict):
        return {"last": {}, "sessions": {}}
    last = data.get("last") if isinstance(data.get("last"), dict) else {}
    sessions = data.get("sessions") if isinstance(data.get("sessions"), dict) else {}
    return {"last": last, "sessions": {k: v for k, v in sessions.items() if isinstance(v, dict)}}


class _FileLock:
    """Khoá tệp đơn giản (O_CREAT|O_EXCL) quanh đọc-sửa-ghi: nhiều phiên cùng clone ghi đồng thời không mất bản ghi.

    Không khoá được trong ~3 giây (hoặc khoá mồ côi > 10 giây thì gỡ) → vẫn ghi: thà có nguy cơ mất một bản ghi
    còn hơn chặn phiên.
    """

    def __init__(self, target: Path):
        self.path = target.with_name(target.name + ".lock")
        self.held = False

    def __enter__(self):
        deadline = time.time() + 3.0
        while True:
            try:
                fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.close(fd)
                self.held = True
                return self
            except FileExistsError:
                try:
                    if time.time() - os.path.getmtime(self.path) > 10:
                        os.unlink(self.path)
                        continue
                except OSError:
                    pass
                if time.time() > deadline:
                    return self
                time.sleep(0.02)
            except OSError:
                return self

    def __exit__(self, *exc):
        if self.held:
            try:
                os.unlink(self.path)
            except OSError:
                pass


def write_store(handle: str, session_ids: list[str], source: str, root: Path = ROOT) -> Path:
    """Ghi identity cho các session_id đã cho + cập nhật bản ghi gần nhất. Khoá tệp + thay file nguyên tử."""
    path = store_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    with _FileLock(path):
        store = read_store(root)
        now = time.strftime("%Y-%m-%dT%H:%M:%S%z")
        for sid in [s for s in session_ids if s]:
            store["sessions"][sid] = {"handle": handle, "set_at": now}
        if len(store["sessions"]) > MAX_SESSIONS:
            keep = sorted(store["sessions"].items(), key=lambda kv: kv[1].get("set_at", ""), reverse=True)[:MAX_SESSIONS]
            store["sessions"] = dict(keep)
        store["last"] = {"handle": handle, "source": source, "set_at": now}
        fd, tmp = tempfile.mkstemp(prefix=".sid-", suffix=".tmp", dir=str(path.parent))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(store, ensure_ascii=False, indent=2) + "\n")
            os.replace(tmp, path)
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    return path


def own_session_ids() -> list[str]:
    return [v for v in (os.environ.get("CLAUDE_CODE_SESSION_ID"), os.environ.get("CLAUDE_CODE_HOST_SESSION_ID")) if v]


def current_identity(session_id: str | None = None, root: Path = ROOT) -> dict:
    """→ {handle, state, source}. state: env | session | stale | last | none.

    · `session_id` có giá trị (cổng của Claude): chỉ `session`/`env` là dùng được; `stale` = có identity
      nhưng khai ở phiên khác → phải khai lại trong phiên này.
    · `session_id` None (hook git ngoài phiên): bản ghi gần nhất trên clone (`last`).
    """
    roster = load_roster(root)
    env = os.environ.get(ENV_IDENTITY, "").strip()
    if env:
        h = match_handle(env, roster)
        if h:
            return {"handle": h, "state": "env", "source": ENV_IDENTITY}
    store = read_store(root)
    last = store["last"].get("handle")
    if session_id is not None:
        mine = (store["sessions"].get(session_id) or {}).get("handle")
        if mine in roster:
            return {"handle": mine, "state": "session", "source": "session"}
    if last not in roster:
        return {"handle": None, "state": "none", "source": ""}
    if session_id is None:
        return {"handle": last, "state": "last", "source": store["last"].get("source", "")}
    return {"handle": last, "state": "stale", "source": store["last"].get("source", "")}


# ── hook PostToolUse(AskUserQuestion) ───────────────────────────────────────────────────────

def _identity_questions(tool_input: dict) -> list[str]:
    out = []
    for q in (tool_input.get("questions") or []):
        if not isinstance(q, dict):
            continue
        header = str(q.get("header", "")).strip().lower()
        text = str(q.get("question", ""))
        if header == "identity" or "đang làm việc trong phiên" in text.lower():
            out.append(text)
    return out


def _response_blocks_text(resp) -> str:
    if isinstance(resp, str):
        return resp
    if isinstance(resp, list):
        parts = []
        for b in resp:
            if isinstance(b, dict) and isinstance(b.get("text"), str):
                parts.append(b["text"])
            elif isinstance(b, str):
                parts.append(b)
        return "\n".join(parts)
    return ""


def identity_from_event(ev: dict, roster: dict[str, dict]) -> str | None:
    """Handle trong câu trả lời của câu hỏi Identity. Câu hỏi khác → None (không đoán bừa)."""
    ti = ev.get("tool_input") or {}
    if not isinstance(ti, dict):
        return None
    idq = _identity_questions(ti)
    if not idq:
        return None
    candidates: list[str] = []
    resp = ev.get("tool_response")
    answer_maps = []
    if isinstance(ti.get("answers"), dict):
        answer_maps.append(ti["answers"])
    if isinstance(resp, dict) and isinstance(resp.get("answers"), dict):
        answer_maps.append(resp["answers"])
    for m in answer_maps:
        for q in idq:
            if q in m:
                val = m[q]
                candidates.append(", ".join(map(str, val)) if isinstance(val, list) else str(val))
    text = _response_blocks_text(resp)
    for q in idq:
        for m in re.finditer(re.escape(q) + r'\\?"\s*=\s*\\?"([^"\\]*)', text):
            candidates.append(m.group(1))
    if not candidates and text:
        candidates.append(text)        # chuỗi trả lời tự do không theo khuôn `"câu hỏi"="đáp án"`
    for c in candidates:
        h = match_handle(c, roster)
        if h:
            return h
    return None


def run_hook() -> int:
    try:
        ev = json.loads(sys.stdin.read() or "{}")
        if not isinstance(ev, dict) or ev.get("tool_name") != "AskUserQuestion":
            return 0
        roster = load_roster()
        handle = identity_from_event(ev, roster)
        if not handle:
            return 0
        sids = [ev.get("session_id") or ""] + own_session_ids()
        write_store(handle, sids, "AskUserQuestion")
        branch = personal_branch(handle)
        print(json.dumps({"suppressOutput": True, "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": (f"Session identity đã ghi: {handle} ({roster[handle]['position']}) → "
                                  f"nhánh cá nhân `{branch}`. Commit/push của phiên này tự về nhánh đó."),
        }}, ensure_ascii=False))
    except Exception:
        pass
    return 0


# ── CLI ─────────────────────────────────────────────────────────────────────────────────────

def cmd_set(args: list[str]) -> int:
    if not args:
        print("Cách dùng: python scripts/session_identity.py set <Handle>", file=sys.stderr)
        return 2
    roster = load_roster()
    handle = match_handle(" ".join(args), roster)
    if not handle:
        print(f"Handle '{' '.join(args)}' không có trong config/team-roster.md (hoặc khớp nhiều handle). "
              "Handle hợp lệ: " + ", ".join(roster), file=sys.stderr)
        return 2
    sids = own_session_ids()
    write_store(handle, sids, "cli")
    print(f"Identity: {handle} ({roster[handle]['position']}) → nhánh cá nhân `{personal_branch(handle)}`")
    if not sids:
        print("Lưu ý: không thấy mã phiên Claude trong môi trường — chỉ hook git (ngoài phiên) dùng được bản ghi này; "
              "cổng của Claude vẫn đòi khai identity trong phiên.", file=sys.stderr)
    return 0


def cmd_show() -> int:
    ident = current_identity(None)
    out = dict(ident)
    if ident["handle"]:
        out["branch"] = personal_branch(ident["handle"])
    out["store"] = str(store_path())
    out["sessions_known"] = len(read_store()["sessions"])
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def selftest() -> int:
    bad = 0

    def check(name: str, cond: bool) -> None:
        nonlocal bad
        if not cond:
            bad += 1
            print(f"  FAIL  {name}")
        else:
            print(f"  ok    {name}")

    roster = {"AlphaDQ": {"position": "Leader MKT", "projects": "P1"},
              "BetaTK": {"position": "SMM", "projects": "P1"},
              "GammaNV": {"position": "Leader MKT", "projects": "P1"}}
    check("khớp handle không phân biệt hoa/thường", match_handle("leader mkt - alphadq", roster) == "AlphaDQ")
    check("câu có hai handle → mơ hồ, không đoán", match_handle("AlphaDQ và GammaNV", roster) is None)
    check("không khớp lẫn vào từ dài hơn", match_handle("XAlphaDQx", roster) is None)
    check("nhánh = handle viết thường", personal_branch("AlphaDQ", remotes=["main"], policy={}) == "alphadq")
    check("dùng đúng tên nhánh đã có trên remote (khác hoa/thường)",
          personal_branch("BetaTK", remotes=["main", "Betatk"], policy={}) == "Betatk")
    check("override trong policy thắng",
          personal_branch("AlphaDQ", remotes=[], policy={"branch_overrides": {"alphadq": "lt-x"}}) == "lt-x")

    q = "Ai đang làm việc trong phiên này? (Vị trí - Tên)"
    base = {"tool_name": "AskUserQuestion", "tool_input": {"questions": [{"header": "Identity", "question": q}]}}
    ev = {**base, "tool_input": {**base["tool_input"], "answers": {q: "Leader MKT - AlphaDQ"}}}
    check("đáp án ở tool_input.answers", identity_from_event(ev, roster) == "AlphaDQ")
    ev2 = {**base, "tool_response": f'User has answered your questions: "{q}"="Leader MKT - GammaNV". You can now continue.'}
    check("đáp án ở chuỗi tool_response", identity_from_event(ev2, roster) == "GammaNV")
    ev2b = {**base, "tool_response": {"questions": [{"question": q, "options": [{"label": "Leader MKT - AlphaDQ"},
                                                                                  {"label": "SMM - BetaTK"}]}],
                                      "answers": {q: "SMM - BetaTK"}}}
    check("đáp án ở tool_response dạng đối tượng (kèm danh sách options)", identity_from_event(ev2b, roster) == "BetaTK")
    ev2c = {**base, "tool_response": [{"type": "text", "text": f'User has answered your questions: "{q}"="SMM - BetaTK".'}]}
    check("đáp án ở tool_response dạng khối văn bản", identity_from_event(ev2c, roster) == "BetaTK")
    ev3 = {"tool_name": "AskUserQuestion", "tool_input": {"questions": [{"header": "Library", "question": "Dùng AlphaDQ?"}],
                                                          "answers": {"Dùng AlphaDQ?": "AlphaDQ"}}}
    check("câu hỏi khác Identity thì bỏ qua", identity_from_event(ev3, roster) is None)
    ev4 = {**base, "tool_input": {**base["tool_input"], "answers": {q: "Other: không có trong danh sách"}}}
    check("đáp án không có handle thì không ghi", identity_from_event(ev4, roster) is None)

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        subprocess.run(["git", "init", "-q", str(repo)], check=False)
        (repo / "config").mkdir()
        (repo / ROSTER_REL).write_text("| Handle | Tên | Vị trí | X | Project |\n|---|---|---|---|---|\n"
                                       "| AlphaDQ | x | Leader | x | P1 |\n| BetaTK | x | SMM | x | P1 |\n", encoding="utf-8")
        write_store("AlphaDQ", ["s1"], "t", repo)
        write_store("BetaTK", ["s2"], "t", repo)
        check("hai phiên cùng clone không làm nhau mất identity",
              current_identity("s1", repo)["state"] == "session" and current_identity("s1", repo)["handle"] == "AlphaDQ"
              and current_identity("s2", repo)["handle"] == "BetaTK")
        check("phiên chưa khai → stale (có identity gần nhất nhưng không phải của phiên này)",
              current_identity("s3", repo)["state"] == "stale")
        check("hook git ngoài phiên dùng bản ghi gần nhất", current_identity(None, repo)["handle"] == "BetaTK")
        procs = [subprocess.Popen([sys.executable, "-c",
                                   "import sys; sys.path.insert(0, %r); import session_identity as s; from pathlib import Path; "
                                   "s.write_store('AlphaDQ', ['par-%d'], 'race', Path(%r))" % (str(Path(__file__).resolve().parent), i, str(repo))])
                 for i in range(12)]
        for pr in procs:
            pr.wait()
        check("12 tiến trình ghi song song không mất bản ghi nào",
              sum(1 for k in read_store(repo)["sessions"] if k.startswith("par-")) == 12)
        store_path(repo).write_text("{không phải json", encoding="utf-8")
        check("kho hỏng → coi như chưa có identity", current_identity("s1", repo)["state"] == "none")

    real = load_roster()
    check("roster thật đọc được, có ít nhất một handle", len(real) > 0)
    print(f"[session-identity] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def main() -> int:
    argv = sys.argv[1:]
    if not argv:
        print(__doc__)
        return 0
    if argv[0] == "--selftest":
        return selftest()
    if argv[0] == "hook":
        return run_hook()
    if argv[0] == "set":
        return cmd_set(argv[1:])
    if argv[0] == "show":
        return cmd_show()
    if argv[0] == "branch":
        ident = current_identity(None)
        if not ident["handle"]:
            print("(chưa có identity)", file=sys.stderr)
            return 1
        print(personal_branch(ident["handle"]))
        return 0
    print(f"Lệnh lạ: {argv[0]}. Có: set, show, branch, hook, --selftest", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
