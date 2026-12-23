#!/usr/bin/env python3
"""Tách một lệnh shell thành các câu lệnh + các lời gọi `git` — dùng chung cho các cổng hook.

VÌ SAO TÁCH RIÊNG: các cổng nhánh/memory cần biết "lệnh này có chạy `git commit`/`git push` trong repo
này không". Bộ lọc regex cũ chỉ thấy `git commit` khi mọi thứ đứng cách nhau bằng dấu cách đơn; bản thử phá
độc lập (28/10/2026) cho thấy các dạng thường gặp đều lọt: `git -C <dir> commit`, `git -c k=v push`,
`a;git push`, xuống dòng, `(git push)`, `a&&git push`, `env X=1 git push`, `bash -c '…'`, `/usr/bin/git`.

CÁCH LÀM: một bộ tách token đúng cú pháp shell (`shlex` với dấu câu `; & | ( ) < >` tự thành token riêng),
bóc thân heredoc trước (quét tuyến tính, heredoc không đóng thì phần còn lại là thân), đổi xuống dòng thành
dấu tách, đổi `` `lệnh` `` thành `( lệnh )`, rồi duyệt từng câu lệnh:
  · bỏ tiền tố `sudo`/`env`/`nice`/`timeout`/`time`/`nohup`… (kể cả cờ nhận giá trị như `sudo -u x`,
    `nice -n 5`, `timeout 30`) và các phép gán `VAR=giá-trị` (gom vào `env` của câu lệnh);
  · `bash|sh|zsh -c|-lc|-ec '<chuỗi>'`, `cmd /c …`, `pwsh -Command …`, `eval …` → tách đệ quy chuỗi bên trong;
  · theo dõi `cd`/`pushd` (bỏ cờ `-P`/`-L`/`--`) để biết MỖI câu lệnh chạy ở thư mục nào; `( … )` là subshell
    nên `cd` bên trong không rò ra ngoài; `git -C <dir>`, `--git-dir`, `--work-tree`, `GIT_DIR`, `GIT_WORK_TREE`
    đổi thư mục tiếp;
  · từ khoá `if/then/do/done/{ }` chỉ là dấu tách khi đứng ĐẦU câu lệnh (`git commit -m done --no-verify` vẫn
    là một câu lệnh);
  · `git` đọc đúng các cờ toàn cục (`-C`, `-c`, `--git-dir`…) để tìm subcommand thật, bỏ các chuyển hướng
    (`> file`, `2>&1`) khỏi danh sách tham số.
Đường dẫn Windows (ổ đĩa + dấu gạch chéo ngược) làm shlex posix nuốt dấu `\\` → có dấu hiệu Windows thì tách ở chế độ không-posix.

KHÔNG làm được (về nguyên tắc): lệnh nằm trong file script chạy bằng `bash script.sh`, sinh động bằng biến
hoặc `xargs`/`find -exec`, và comment `#` (không phân biệt được `'#1'` trong nháy) — các cổng ở tầng git
(`.githooks/*`) là lưới đỡ cho phần đó.

Trả None khi không tách an toàn được (ngoặc lệch, lệnh dài quá 400KB) → cổng gọi nó phải FAIL-OPEN.
"""
from __future__ import annotations

import os
import re
import shlex
from pathlib import Path

MAX_COMMAND_LEN = 400_000
NL = "\x01"                      # dấu xuống dòng sau khi đổi (kết thúc câu lệnh)
PUSH_MARK, POP_MARK = ["\x02push"], ["\x02pop"]
HEREDOC_OPEN_RE = re.compile(r"<<(-?)[ \t]*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")
PS_HERESTRING_RE = re.compile(r"@(['\"])\s*\n(?P<body>.*?)\n\1@", re.DOTALL)
WINDOWS_PATH_RE = re.compile(r"[A-Za-z]:\\[^\s\"']|\\\.claude\\|\$env:|%[A-Za-z]+%")

SEPARATOR_CHARS = set(";&|")
SEPARATOR_WORDS = {"{", "}", "then", "else", "elif", "do", "if", "while", "until", "!", "fi", "done"}
SHELL_NAMES = {"bash", "sh", "zsh", "dash", "ksh", "pwsh", "powershell", "cmd"}
# tiền tố bao quanh lệnh thật → các cờ NHẬN GIÁ TRỊ của chúng (để bỏ cả giá trị)
PREFIX_VALUE_OPTS = {
    "sudo": {"-u", "-g", "-h", "-p", "-C", "-D", "-R", "-T", "-U", "--user", "--group", "--host", "--prompt"},
    "env": {"-u", "-C", "-S", "--unset", "--chdir", "--split-string"},
    "nice": {"-n", "--adjustment"},
    "ionice": {"-c", "-n", "-p", "-P", "-u", "--class", "--classdata"},
    "timeout": {"-s", "-k", "--signal", "--kill-after"},
    "gtimeout": {"-s", "-k", "--signal", "--kill-after"},
    "stdbuf": {"-i", "-o", "-e"},
    "time": {"-f", "-o", "--format", "--output"},
    "command": set(), "exec": set(), "nohup": set(), "builtin": set(), "caffeinate": set(), "setsid": set(),
}
GIT_FLAGS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path", "--super-prefix",
                        "--config-env", "--attr-source"}
ASSIGN_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)=(.*)$", re.DOTALL)
REDIRECT_RE = re.compile(r"^(?:\d*>>?[|&]?|&>>?|>\|)$")
SHELL_C_FLAG_RE = re.compile(r"^-[A-Za-z]*c[A-Za-z]*$")


# ── heredoc ─────────────────────────────────────────────────────────────────────────────────

def strip_heredocs(command: str) -> tuple[str, list[str]]:
    """Bóc thân heredoc/here-string ra khỏi lệnh (thay bằng mốc) — chữ trong thân không phải cấu trúc lệnh.

    Quét tuyến tính (không regex lồi): heredoc không có dòng đóng thì phần còn lại là thân, như shell.
    Phần còn lại của dòng mở (`>> file`, `| tee x`) được giữ vì vẫn là lệnh.
    """
    bodies: list[str] = []
    out: list[str] = []
    pos = 0
    n = len(command)
    while pos < n:
        m = HEREDOC_OPEN_RE.search(command, pos)
        if not m:
            break
        if m.start() > 0 and command[m.start() - 1] == "<":          # `<<<` here-string, không phải heredoc
            out.append(command[pos:m.end()])
            pos = m.end()
            continue
        eol = command.find("\n", m.end())
        if eol == -1:
            break                                                    # có `<<TAG` nhưng không có thân
        tag, dash = m.group(3), m.group(1) == "-"
        rest = command[m.end():eol]
        i, body_end, after = eol + 1, None, n
        while i <= n:
            j = command.find("\n", i)
            line_end = n if j == -1 else j
            line = command[i:line_end].strip(" \t\r")
            if line == tag and (dash or True):
                body_end, after = max(i - 1, eol + 1), line_end
                break
            if j == -1:
                break
            i = j + 1
        body = command[eol + 1:body_end] if body_end is not None else command[eol + 1:]
        bodies.append(body)
        out.append(command[pos:m.start()])
        out.append(rest + " \x00HD{}\x00 ".format(len(bodies) - 1))
        pos = after
    out.append(command[pos:])
    stripped = "".join(out)
    if "@'" in stripped or '@"' in stripped:
        def _take(mm: re.Match) -> str:
            bodies.append(mm.group("body"))
            return " \x00HD{}\x00 ".format(len(bodies) - 1)
        stripped = PS_HERESTRING_RE.sub(_take, stripped)
    return stripped, bodies


# ── token ───────────────────────────────────────────────────────────────────────────────────

def _is_sep(tok: str) -> bool:
    return bool(tok) and all(c in SEPARATOR_CHARS for c in tok)


def tokenize(command: str) -> list[str] | None:
    s = command.replace("\\\r\n", " ").replace("\\\n", " ").replace("\r\n", "\n")
    s = re.sub(r"`([^`]*)`", r" ( \1 ) ", s)
    s = s.replace("\n", " " + NL + " ")
    posix = not WINDOWS_PATH_RE.search(s)
    try:
        lex = shlex.shlex(s, posix=posix, punctuation_chars=True)
        lex.whitespace_split = True
        lex.commenters = ""
        toks = list(lex)
    except ValueError:
        return None
    if not posix:
        toks = [t[1:-1] if len(t) >= 2 and t[0] == t[-1] and t[0] in "\"'" else t for t in toks]
    return toks


def _split_statements(tokens: list[str]) -> list[list[str]]:
    out: list[list[str]] = []
    cur: list[str] = []

    def flush() -> None:
        nonlocal cur
        if cur:
            out.append(cur)
        cur = []

    for t in tokens:
        if t and set(t) <= set(";&|()"):            # một cụm dấu câu như `);` `&&(` `))`: xử lý từng ký tự
            flush()
            for ch in t:
                if ch == "(":
                    out.append(PUSH_MARK)
                elif ch == ")":
                    out.append(POP_MARK)
        elif t == NL:
            flush()
        elif t in SEPARATOR_WORDS and not cur:
            continue                          # từ khoá chỉ là dấu tách khi đứng ĐẦU câu lệnh
        else:
            cur.append(t)
    flush()
    return out


def _basename(tok: str) -> str:
    name = re.split(r"[\\/]", tok)[-1].lower()
    return name[:-4] if name.endswith(".exe") else name


def _expand(base: Path | None, token: str) -> Path | None:
    if base is None or token in ("", "-") or "`" in token or "$(" in token:
        return None
    tok = token
    m = re.fullmatch(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?(.*)", tok)
    if m:
        val = os.environ.get(m.group(1))
        if not val:
            return None
        tok = val + m.group(2)
    if "$" in tok:
        return None
    p = Path(os.path.expanduser(tok))
    p = p if p.is_absolute() else base / p
    try:
        return p.resolve() if p.exists() else p
    except OSError:
        return p


def _strip_prefix(st: list[str]) -> tuple[list[str], dict[str, str]]:
    """Bỏ `sudo`/`env`/`nice`/`timeout`/… (cả giá trị của cờ) và gán biến đứng đầu câu lệnh → (phần còn lại, env)."""
    env: dict[str, str] = {}
    i = 0
    while i < len(st):
        t = st[i]
        m = ASSIGN_RE.match(t)
        if m:
            env[m.group(1)] = m.group(2)
            i += 1
            continue
        name = _basename(t)
        if name not in PREFIX_VALUE_OPTS:
            break
        opts = PREFIX_VALUE_OPTS[name]
        i += 1
        while i < len(st) and st[i].startswith("-") and len(st[i]) > 1:
            tok = st[i]
            i += 1
            if tok in opts and i < len(st):
                i += 1                                       # giá trị của cờ
        if name in ("timeout", "gtimeout") and i < len(st) and re.fullmatch(r"[0-9.]+[smhd]?", st[i]):
            i += 1                                           # thời lượng
    return st[i:], env


def strip_redirects(tokens: list[str]) -> tuple[list[str], list[str]]:
    """→ (tham số không tính chuyển hướng, các đích chuyển hướng ra)."""
    args, targets = [], []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if REDIRECT_RE.match(t) and ">" in t:
            if i + 1 < len(tokens):
                targets.append(tokens[i + 1])
            i += 2
            if args and re.fullmatch(r"\d+", args[-1]):
                args.pop()
            continue
        if re.fullmatch(r"<+", t):
            i += 2
            continue
        args.append(t)
        i += 1
    return args, targets


def parse(command: str, cwd: str | Path | None, _depth: int = 0) -> list[dict] | None:
    """→ [{tokens, cmd, env, cwd, heredocs}] theo thứ tự chạy; None nếu không tách an toàn được.

    `tokens[0]` là từ lệnh thật (sau khi bỏ tiền tố/gán biến); `cwd` là thư mục câu lệnh đó chạy (None = không biết);
    `heredocs` là thân heredoc của CHÍNH câu lệnh đó.
    """
    if len(command) > MAX_COMMAND_LEN:
        return None
    stripped, bodies = strip_heredocs(command)
    toks = tokenize(stripped)
    if toks is None:
        return None
    cur_cwd: Path | None = Path(cwd) if cwd else None
    stack: list[Path | None] = []
    stmts: list[dict] = []
    for st in _split_statements(toks):
        if st == PUSH_MARK:
            stack.append(cur_cwd)
            continue
        if st == POP_MARK:
            if stack:
                cur_cwd = stack.pop()
            continue
        rest, env = _strip_prefix(st)
        if not rest:
            continue
        cmd = _basename(rest[0])
        own = [bodies[int(k)] for tok in st for k in re.findall(r"\x00HD(\d+)\x00", tok) if int(k) < len(bodies)]
        if cmd in ("cd", "pushd", "chdir", "set-location", "sl"):
            operands = [a for a in rest[1:] if not (a.startswith("-") and a != "-")]
            cur_cwd = _expand(cur_cwd, operands[0] if operands else str(Path.home()))
            stmts.append({"tokens": rest, "cmd": cmd, "env": env, "cwd": cur_cwd, "heredocs": own})
            continue
        if _depth < 2:
            inner = None
            if cmd in SHELL_NAMES:
                for k, a in enumerate(rest[1:], start=1):
                    if SHELL_C_FLAG_RE.match(a) or a.lower() in ("-command", "/c"):
                        tail = rest[k + 1:]
                        inner = " ".join(tail) if cmd in ("cmd", "pwsh", "powershell") else (tail[0] if tail else None)
                        break
            elif cmd == "eval" and len(rest) > 1:
                inner = " ".join(rest[1:])
            if inner:
                sub = parse(inner, cur_cwd, _depth + 1)
                if sub:
                    stmts.extend(sub)
        stmts.append({"tokens": rest, "cmd": cmd, "env": env, "cwd": cur_cwd, "heredocs": own})
    return stmts


def git_calls(stmts: list[dict]) -> list[dict]:
    """Các lời gọi git: {sub, args, dir, env, config}. `dir` = thư mục git thật sự chạy (tính cả `-C`/`--git-dir`)."""
    out = []
    for s in stmts:
        if s["cmd"] != "git":
            continue
        toks = s["tokens"]
        j, here, config = 1, s["cwd"], []
        gitdir = worktree = None
        while j < len(toks) and toks[j].startswith("-"):
            flag = toks[j]
            val = toks[j + 1] if j + 1 < len(toks) else None
            if flag == "-C" and val is not None:
                here = _expand(here, val) if here else None
                j += 2
            elif flag == "-c" and val is not None:
                config.append(val)
                j += 2
            elif flag == "--git-dir" and val is not None:
                gitdir = val
                j += 2
            elif flag == "--work-tree" and val is not None:
                worktree = val
                j += 2
            elif flag in GIT_FLAGS_WITH_VALUE:
                j += 2
            else:
                if flag.startswith("--git-dir="):
                    gitdir = flag.split("=", 1)[1]
                elif flag.startswith("--work-tree="):
                    worktree = flag.split("=", 1)[1]
                elif flag.startswith("--config-env=") or flag.startswith("-c"):
                    config.append(flag.split("=", 1)[-1])
                j += 1
        if j >= len(toks):
            continue
        worktree = worktree or s["env"].get("GIT_WORK_TREE")
        gitdir = gitdir or s["env"].get("GIT_DIR")
        if worktree:
            here = _expand(here, worktree) if here else None
        elif gitdir:
            p = _expand(here, gitdir) if here else None
            here = p.parent if p is not None and p.name == ".git" else p
        args, _targets = strip_redirects(toks[j + 1:])
        out.append({"sub": toks[j], "args": args, "dir": here, "env": s["env"], "config": config})
    return out


def selftest() -> int:
    import time

    bad = 0

    def check(name: str, cond: bool, extra: str = "") -> None:
        nonlocal bad
        if cond:
            print(f"  ok    {name}")
        else:
            bad += 1
            print(f"  FAIL  {name} {extra}")

    here = Path("/tmp")

    def subs(cmd: str, cwd: Path | None = here) -> list[tuple[str, str | None]]:
        st = parse(cmd, cwd)
        return [(c["sub"], str(c["dir"]) if c["dir"] else None) for c in git_calls(st or [])]

    for cmd, want in [
        ("git commit -m x", ["commit"]),
        ("git add -A; git commit -m x", ["add", "commit"]),
        ("git add -A;git commit -m x", ["add", "commit"]),
        ("git status&&git push origin main", ["status", "push"]),
        ("git add .\ngit commit -m x", ["add", "commit"]),
        ("(git push origin main)", ["push"]),
        ("git add . & git commit -m x", ["add", "commit"]),
        ("git -C /tmp/other commit -m x", ["commit"]),
        ("git -c user.name=a commit -m x", ["commit"]),
        ("git -c http.x=1 push origin main", ["push"]),
        ("git --no-pager commit -m x", ["commit"]),
        ("env GIT_TERMINAL_PROMPT=0 git push origin main", ["push"]),
        ("env -u FOO git push origin main", ["push"]),
        ("env -C /tmp git push origin main", ["push"]),
        ("GIT_X=1 git push", ["push"]),
        ("sudo git commit -m x", ["commit"]),
        ("sudo -u me git push origin main", ["push"]),
        ("time git push", ["push"]),
        ("timeout 30 git push origin main", ["push"]),
        ("timeout -s KILL 30s git push origin main", ["push"]),
        ("nice -n 5 git push origin main", ["push"]),
        ("ionice -c 3 git push", ["push"]),
        ("command git commit -m x", ["commit"]),
        ("/usr/bin/git commit -m x", ["commit"]),
        ("git.exe commit -m x", ["commit"]),
        ("bash -c 'git push origin main'", ["push"]),
        ("bash -lc 'git push origin main'", ["push"]),
        ("zsh -ic \"git commit -m x\"", ["commit"]),
        ("sh -c \"cd /tmp && git commit -m x\"", ["commit"]),
        ("eval 'git push origin main'", ["push"]),
        ("echo `git push origin main`", ["push"]),
        ("echo $(git push origin main)", ["push"]),
        ("cmd /c git push origin main", ["push"]),
        ("powershell -Command \"git push origin main\"", ["push"]),
        ("if true; then git commit -m x; fi", ["commit"]),
        ("{ git commit -m x; }", ["commit"]),
        ("echo \"git commit\"", []),
        ("grep 'git push' file.txt", []),
        ("git commit-tree abc", ["commit-tree"]),
        ("git log --oneline | head -3", ["log"]),
        ("git push origin main > out.txt 2>&1", ["push"]),
    ]:
        got = [s for s, _ in subs(cmd)]
        check(f"git: {cmd!r} → {want}", got == want, f"(được {got})")

    # từ khoá shell chỉ là dấu tách khi đứng đầu câu lệnh
    st = parse("git commit -m done --no-verify", here)
    check("`-m done --no-verify` vẫn là MỘT câu lệnh", "--no-verify" in git_calls(st)[0]["args"])
    st = parse("git commit -m fi -n", here)
    check("`-m fi -n` vẫn là MỘT câu lệnh", "-n" in git_calls(st)[0]["args"])
    # redirect không lọt vào tham số git
    st = parse("git push origin luongtd > main", here)
    check("đích chuyển hướng không thành refspec", git_calls(st)[0]["args"] == ["origin", "luongtd"])

    check("cd đổi thư mục của lệnh sau", subs("cd /tmp/a && git commit -m x")[0][1].endswith("/tmp/a"))
    check("cd bỏ cờ -P", subs("cd -P /tmp/a && git commit -m x")[0][1].endswith("/tmp/a"))
    check("cd - → không rõ", subs("cd - && git commit -m x")[0][1] is None)
    check("subshell không làm rò cd ra ngoài", subs("(cd /tmp/a && ls); git commit -m x")[0][1] == str(here.resolve())
          or subs("(cd /tmp/a && ls); git commit -m x")[0][1] == "/tmp")
    check("git -C đổi thư mục", subs("git -C /tmp/b push")[0][1].endswith("/tmp/b"))
    check("--work-tree đổi thư mục", subs("git --git-dir=/tmp/w/.git --work-tree=/tmp/w commit -m x")[0][1].endswith("/tmp/w"))
    check("--git-dir đơn lẻ → cha của .git", subs("git --git-dir=/tmp/w/.git commit -m x")[0][1].endswith("/tmp/w"))
    check("GIT_DIR trong env", subs("GIT_DIR=/tmp/w/.git git push")[0][1].endswith("/tmp/w"))
    st = parse("MKT_ALLOW_PROTECTED_PUSH=1 git push origin main", here)
    check("env đứng trước được gom đúng", git_calls(st)[0]["env"] == {"MKT_ALLOW_PROTECTED_PUSH": "1"})
    st = parse("echo MKT_ALLOW_PROTECTED_PUSH=1; git push origin main", here)
    check("biến chỉ nằm trong echo KHÔNG tính", git_calls(st)[0]["env"] == {})
    st = parse("git commit -F - <<'EOF'\nfeat(x): y\n\nthân; git push origin main\nEOF", here)
    check("chữ trong heredoc không thành lệnh", [c["sub"] for c in git_calls(st)] == ["commit"])
    st = parse("cat <<'EOF' >> /x/out.md\nnội dung\nEOF", here)
    check("redirect sau thẻ heredoc vẫn còn trong lệnh", st is not None and ">>" in st[0]["tokens"] and "/x/out.md" in st[0]["tokens"])
    st = parse("python3 a.py && cat <<EOF > x.md\nmemory\nEOF", here)
    check("thân heredoc gắn đúng câu lệnh sở hữu nó", st[0]["heredocs"] == [] and st[1]["heredocs"] == ["memory"], str([s["heredocs"] for s in st]))
    check("ngoặc lệch → None (cổng phải fail-open)", parse("git commit -m \"abc", here) is None)
    st = parse(r"cd C:\repo && git -C C:\other commit -m x", here)  # agnostic-ok: ví dụ minh hoạ
    check("đường dẫn Windows không bị nuốt dấu gạch chéo ngược", st is not None and any("C:\\other" in " ".join(s["tokens"]) for s in st))  # agnostic-ok: ví dụ minh hoạ
    st = parse("git commit -m 'thông điệp\nnhiều dòng; git push' && git status", here)
    check("xuống dòng TRONG nháy không tách lệnh", [c["sub"] for c in git_calls(st)] == ["commit", "status"])

    t0 = time.time()
    parse("cat <<EOF\n" + "abc\n" * 20000, here)
    parse("cat <<EOF\nabc\n" * 3000, here)
    parse("<<A\n" * 20000, here)
    check("heredoc không đóng / bệnh lý không treo (tuyến tính)", time.time() - t0 < 3.0, f"({time.time() - t0:.1f}s)")
    check("lệnh quá dài → None (fail-open)", parse("a " * 300000, here) is None)
    for weird in ("", "   ", "&&", ";;", "$(", "<<<", "((", "\x00", "git", "git -C", "cd", "`"):
        try:
            parse(weird, here)
            ok = True
        except Exception as exc:
            ok = False
            print("   crash:", repr(weird), exc)
        check(f"đầu vào lạ không crash: {weird!r}", ok)
    print(f"[git-command-parse] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(selftest())
