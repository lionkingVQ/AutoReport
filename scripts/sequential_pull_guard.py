#!/usr/bin/env python3
"""Claude Code PreToolUse hook — CHẶN kéo ≥2 NGUỒN KHÁC NHAU (hoặc ≥2 SẢN PHẨM) LẦN LƯỢT trong MỘT lệnh Bash/PowerShell.

VÌ SAO CÓ CỔNG NÀY. Kéo nhiều nguồn một lượt từng chạy LẦN LƯỢT dù skill extractor đã ghi "≥2 nguồn → fan-out song song":
trong 13 phiên đã quét (transcript 26/10–08/11/2026) main loop KHÔNG lần nào gọi fan-out; nó nối lệnh pull bằng `;`
(`meta_ads_pull.py …; echo ======; tiktok_ads_pull.py …`), lặp `for` qua sản phẩm, hoặc chạy `refresh_data.py` tuần tự.
Đo 06/11/2026: ba sản phẩm mất 70 phút (một bước Meta đã 1.777 giây trong khi TikTok/ASA/Google Ads/ASO đứng chờ).
Nhắc bằng chữ KHÔNG đủ — `config/hook_gates.json` để ask_mode=auto_allow nên lời nhắc chỉ vào context SAU khi lệnh đã
chạy xong; chỉ cổng CHẶN mới ngăn được lượt kéo lần lượt đang tới. Phiên 9d859365 còn chạy lệnh chéo mà chưa hề gọi
skill extractor, nên chữ trong SKILL.md chưa từng vào context — cổng này không phụ thuộc skill có được nạp hay không.

CHẶN khi lệnh CHẠY THẬT (không phải --help / --check / --dry-run / --selftest, không phải sed/cat/grep đọc nội dung script) rồi:
  A. kéo ≥2 HỌ nguồn NẶNG khác nhau (`config/pull_tools.json` → pullers; họ = nguồn, gộp họ cùng nền tảng), mà hai lượt kéo
     KHÔNG chồng thời gian lên nhau;
  B. kéo CÙNG một nguồn cho ≥2 sản phẩm lần lượt (vòng `for` qua sản phẩm, `for_each_product.py` không có `--jobs`, hoặc
     `refresh_data.py` lặp từng sản phẩm) — đúng ca đo 70 phút.
HAI LƯỢT KÉO CHỒNG THỜI GIAN khi lượt trước chạy NỀN (`&`, `Start-Process` không `-Wait`, `Start-Job`, `xargs -P`…) và chưa có
`wait` chen giữa: `A & B & wait` · `A & B; wait` qua; `A & wait; B` · `A; B &` bị chặn (B vẫn chạy SAU A). Cổng đọc CẤU TRÚC lệnh,
không tin nhãn: chữ `nohup`/`parallel`/`xargs` nằm trong chú thích hay chuỗi không làm cổng tắt.

Cổng nhìn xuyên: tên script viết kiểu Windows (`scripts\\x.py`, `.\\.venv\\Scripts\\python.exe`) · vòng `for` với biến (`${s}_pull.py`) ·
`bash -lc` / `eval` / `$(…)` / dấu huyền · bọc `timeout`/`caffeinate`/`nice`/`xargs` · heredoc nuôi python/bash (thân được soi, phần còn lại
của dòng mở heredoc KHÔNG bị nuốt) · `python -c "subprocess.run(…)"` · script `.sh` / python tạm do chính phiên viết rồi chạy ·
bọc `for_each_product.py` · `python scripts/par_run.py "lệnh 1" "lệnh 2"` (bộ chạy song song chuẩn: mỗi đối số một tiến trình, mã lỗi gom đủ).
Nguồn NHẸ (vài giây: tỷ giá, Power BI endpoint, Drive) không tính vào ngưỡng. Cùng một họ nguồn nối nhau vẫn qua.
Phương án `A || B` (B chỉ chạy khi A lỗi), nhánh `else`/`elif`, `if ! A; then B; fi` là lối lùi, không phải kéo hai nguồn — qua.
Đọc được cả: `export PROJECT_CODE=…` / `$env:PROJECT_CODE=…` đổi sản phẩm giữa các lượt · biến giữ lệnh/tên script (`M=…; $M`, `S=…; python $S`) ·
hàm shell (thân chạy tại chỗ GỌI) · `while read` / `xargs -n1` (chạy từng mục) · glob/brace tên puller · PowerShell `foreach`,
`ForEach-Object`, `powershell -Command`, `cmd /c` (`&` của cmd là tuần tự) · tệp do CHÍNH lệnh này ghi rồi chạy (`cat > x.sh <<EOF … EOF; bash x.sh`,
`… | bash`; hook chạy TRƯỚC lệnh nên tệp chưa có trên đĩa) · `par_run.py` nối tiếp hoặc trong vòng for (mỗi đợt par_run CHỜ xong rồi mới tới đợt sau).
Mã python chỉ tính khi chạy tiến trình con, tên script đứng cạnh `python`/`sys.executable`, không có cấu trúc song song (Thread/Pool/asyncio/≥2 Popen),
và không kèm cờ chỉ-soi trong cùng lời gọi.
GIỚI HẠN ĐÃ BIẾT (cổng là chốt chặn thứ hai, không phải trình thông dịch shell đầy đủ): tên script ghép lúc chạy (f-string, biến không gán trong chính lệnh),
mảng bash, zsh `for p in …; { }`, tên puller đến từ `ls`/`find` — lọt; `case`/`[ … ] && A; [ … ] && B` (chọn một nhánh) bị đếm như lần lượt — chặn oan, dùng
`if/else` hoặc tách lệnh. Kiểm bằng bộ ca của reviewer độc lập (còn 5 lọt / 2 chặn oan trên ~100 ca, đều là dạng hiếm) và phát lại 5.120 lệnh thật trong lịch sử phiên.

LỐI RA LUÔN CÓ (lời chặn ghi rõ): fan-out `python scripts/extractor_dispatch.py …` rồi N tool call Agent trong MỘT message;
nhóm nguồn định kỳ thì `refresh_data.py` (đã chạy song song theo làn; nhiều sản phẩm thêm `for_each_product.py --jobs N`);
hoặc ngay trong một lệnh: `python scripts/par_run.py "lệnh 1" "lệnh 2"` (mã thoát ≠ 0 nếu BẤT KỲ lệnh nào lỗi; `(l1) & (l2) & wait` làm
mất mã lỗi nên không còn là lối khuyên dùng).

Luật + ngưỡng: `config/pull_tools.json` → `sequential_guard` (thêm họ nguồn / nguồn nhẹ / puller phụ = sửa config, KHÔNG sửa code).
Fail-open: input lỗi / exception / config hỏng → exit 0, không bao giờ khoá người dùng vì bug của hook (thiếu khối cấu hình → dùng
mặc định trong file này, KHÔNG siết chặt hơn).
Tự kiểm: `python scripts/sequential_pull_guard.py --selftest`
"""
from __future__ import annotations

import json
import os
import re
import shlex
import sys
from dataclasses import dataclass, field, replace
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:
            pass

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

MAX_COMMAND_CHARS = 200_000    # lệnh dài hơn: bỏ qua (không phân tích) — chống hình dạng độc làm hook chậm
MAX_EVENTS = 200
MAX_DEPTH = 4
MAX_FILE_BYTES = 200_000
MAX_LOOP_ITEMS = 20

_ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
_PY_HEAD = re.compile(r"^(?:python[0-9.]*|py|pythonw)(?:\.exe)?$", re.IGNORECASE)
_SHELL_HEAD = re.compile(r"^(?:bash|sh|zsh|dash|ksh)(?:\.exe)?$", re.IGNORECASE)
_SHELL_C = re.compile(r"^-[A-Za-z]*c[A-Za-z]*$")
#: Từ khoá/bao bọc đứng TRƯỚC lệnh thật — bỏ qua để tìm trình thông dịch.
_PREFIX_WORDS = {"time", "nohup", "exec", "env", "sudo", "command", "do", "then", "else", "elif", "if", "while",
                 "until", "{", "!", "builtin", "stdbuf", "setsid", "xargs-shim"}
#: Bao bọc có cờ riêng: {tên: {cờ nhận một giá trị}}. Cờ không khai ở đây coi là cờ không có giá trị.
_WRAPPERS_WITH_FLAGS = {"nice": {"-n"}, "ionice": {"-c", "-n", "-t", "-p"}, "caffeinate": {"-t", "-w"}, "arch": set(),
                        "chrt": set(), "taskset": set(), "gtime": {"-o", "-f"}}
_HEREDOC_OP = re.compile(r"<<-?[ \t]*(['\"]?)([^\s'\";|&<>()]+)\1")
_FOR_LOOP = re.compile(r"\bfor[ \t]+([A-Za-z_]\w*)[ \t]+in[ \t]+((?:[^;\n]|\\\n)+?)[ \t]*(?:;|\n)[ \t\n]*do\b"
                       r"((?:(?!\bfor[ \t]+[A-Za-z_]\w*[ \t]+in\b).)*?)(?<=[;\n&])[ \t]*done\b", re.DOTALL)
_WHILE_LOOP = re.compile(r"\bwhile\b([^;\n]*?)(?:;|\n)[ \t\n]*do\b((?:(?!\b(?:for|while)[ \t])[^\x00])*?)(?<=[;\n&])[ \t]*done\b", re.DOTALL)
_EXEC_PRIMS = re.compile(r"\b(?:subprocess|os\.system|os\.popen|Popen|check_call|check_output|runpy|pexpect)\b")
_CONCURRENCY = re.compile(r"\b(?:ThreadPoolExecutor|ProcessPoolExecutor|multiprocessing|asyncio|threading|concurrent\.futures|"
                          r"lane_runner|par_run)\b|Thread\(")
#: Mã python nhắc các cổng hook này là mã DỰNG/THỬ cổng (chuỗi lệnh mẫu nằm trong chuỗi ký tự), không phải kéo thật.
_GUARD_SELF = ("sequential_pull_guard", "policy_guard", "hook_dispatch", "pull_redundancy_guard", "pull_tools.json")
_PROBE_FLAGS = re.compile(r"(?<![\w-])(?:--help|--dry-run|--check|--selftest|--list)(?![\w-])")
_WAIT_WORDS = {"wait", "wait-job", "receive-job", "wait-process"}

DEFAULT_GUARD = {
    "light_sources": ["fx", "busmetrics", "product_perf", "drive"],
    "families": {},
    "heavy_scripts": ["powerbi_pull.py", "powerbi_me_totals.py", "powerbi_sales_pkg_mix.py"],          # mở trình duyệt thật — không phải nguồn nhẹ như endpoint
    "split_sources": ["market_trends", "reviews"],            # tám puller, mỗi cái một site → mỗi script một họ (kéo song song được)
    "parallel_runners": ["par_run.py"],
    "wrappers": ["for_each_product.py"],
    "multi_product_gates": ["refresh_data.py"],
    "readonly_flags": ["--selftest", "--self-test", "--list", "--check-sources", "--list-places", "--show", "--status", "--version", "-V"],
    "extra_pullers": [],
}


@dataclass
class Ev:
    """MỘT lượt kéo mà lệnh chạy thật."""
    family: str                  # họ nguồn (hoặc 'refresh_data' cho cổng chuẩn)
    kind: str = "pull"           # pull | refresh
    thread: int = 0              # 0 = luồng chính; ≠0 = một job nền (các lệnh cùng job chạy LẦN LƯỢT với nhau)
    alt: bool = False            # chỉ chạy khi lệnh trước lỗi (`||`) hoặc là nhánh `else`
    epoch: int = 0               # số lần `wait` đã gặp trước lượt kéo này
    product: str = ""            # mã sản phẩm của lệnh ('' = không rõ)
    n_products: int = 1          # for_each_product: số sản phẩm lệnh trải ra
    products_parallel: bool = False   # for_each_product có --jobs ≥ 2


@dataclass
class Stmt:
    text: str
    thread: int = 0              # id cục bộ của job nền chứa đoạn này (0 = luồng chính)
    alt: bool = False
    pipe_next: bool = False      # đoạn này nối ống `|` sang đoạn kế (dữ liệu của nó là stdin của đoạn kế)

    @property
    def bg(self) -> bool:
        return self.thread != 0


@dataclass
class Ctx:
    cfg: dict
    guard: dict
    pullers: dict
    names_re: object
    gate_names: frozenset = frozenset()
    cwd: str = ""
    epoch: int = 0
    budget: int = MAX_EVENTS
    threads: int = 0             # bộ đếm id job nền toàn cục
    cur_thread: int = 0          # job nền của đoạn lệnh đang phân tích
    env_product: str = ""        # PROJECT_CODE đã `export`/gán trước đó trong cùng lệnh
    vars: dict = field(default_factory=dict)       # biến shell đã gán (NAME=giá trị)
    prescan: dict = field(default_factory=dict)    # gán biến đơn giản quét trước, để mở rộng `for x in $LIST`
    funcs: dict = field(default_factory=dict)      # hàm shell đã định nghĩa trong lệnh: tên → thân
    vfiles: dict = field(default_factory=dict)     # tệp mà lệnh GHI ra rồi chạy ngay (hook chạy trước lệnh nên chưa có trên đĩa)
    stdin_text: str = ""         # nội dung chảy qua ống `|` vào trình thông dịch của đoạn đang phân tích
    violations: list = field(default_factory=list)

    def new_thread(self) -> int:
        self.threads += 1
        return self.threads


# ───────────────────────────────────────── cấu hình ─────────────────────────────────────────

def load_cfg(root: Path = ROOT) -> dict:
    """Đọc `config/pull_tools.json` — danh sách puller + luật của chính cổng này. Hỏng → {} (fail-open)."""
    try:
        data = json.loads((root / "config" / "pull_tools.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def _list_of(value, default):
    return [str(x) for x in value] if isinstance(value, list) else list(default)


def guard_cfg(cfg: dict) -> dict:
    """Khối `sequential_guard` đã trộn với mặc định. Thiếu / sai kiểu từng khoá → mặc định (không bao giờ ném lỗi)."""
    raw = cfg.get("sequential_guard") if isinstance(cfg.get("sequential_guard"), dict) else {}
    out = {k: _list_of(raw.get(k), v) for k, v in DEFAULT_GUARD.items() if k not in ("families", "extra_pullers")}
    fam = raw.get("families")
    out["families"] = {str(k): str(v) for k, v in fam.items()} if isinstance(fam, dict) else {}
    extra = raw.get("extra_pullers")
    out["extra_pullers"] = [p for p in extra if isinstance(p, dict)] if isinstance(extra, list) else []
    return out


def _puller_map(cfg: dict, guard: dict) -> dict:
    """tên file script (viết thường) → nguồn."""
    out = {}
    for p in list(cfg.get("pullers") or []) + list(guard.get("extra_pullers") or []):
        if not isinstance(p, dict):
            continue
        script, source = str(p.get("script") or "").lower(), str(p.get("source") or "")
        if script and source:
            out[script] = source
    return out


def make_ctx(cfg: dict, cwd: str = "") -> Ctx:
    guard = guard_cfg(cfg)
    pullers = _puller_map(cfg, guard)
    gates = frozenset(s.lower() for s in guard["multi_product_gates"])
    names = sorted(set(pullers) | gates, key=len, reverse=True)
    names_re = re.compile(r"(?<![\w.-])(" + "|".join(re.escape(n) for n in names) + r")(?![\w-])", re.IGNORECASE) if names else None
    return Ctx(cfg=cfg, guard=guard, pullers=pullers, names_re=names_re, gate_names=gates, cwd=cwd or os.getcwd())


# ───────────────────────────────────────── tách lệnh ─────────────────────────────────────────

def split_statements(cmd: str) -> list:
    """Tách lệnh thành các đoạn `Stmt(text, thread, alt, pipe_next)` ở CẤP NGOÀI: `; && || | ( ) { } &` và xuống dòng, có để ý
    dấu nháy, dấu huyền, `$( )` và chuyển hướng (`2>&1`, `>&2`, `&>`).

    Lệnh NỀN: `&` đơn kết thúc cả đường ống đứng trước nó (`a | b &` → cả a lẫn b) hoặc cả nhóm ngoặc đứng trước nó
    (`(a | b) &`, `{ a; } &`) — cả nhóm là MỘT job nền (các lệnh trong nhóm chạy lần lượt). `alt` = đứng sau `||` (chỉ chạy
    khi lệnh trước lỗi; `&&` đặt lại). Một lượt quét, không nối chuỗi lặp lại (bản đầu nối `buf` ở mỗi `&`/`(` nên hình dạng
    độc chạy chậm bậc hai)."""
    out: list = []
    buf: list = []
    has_text = False           # buf có ký tự không phải khoảng trắng
    last_ch = ""               # ký tự không phải khoảng trắng cuối cùng trong buf
    groups: list = []
    last_group = None
    pipe_start = 0
    alt_chain = False
    tid = 0
    n = len(cmd)
    i = 0
    quote = ""
    dollar = 0

    def flush(bg: bool = False) -> None:
        nonlocal has_text, last_ch
        text = "".join(buf).strip()
        buf.clear()
        has_text, last_ch = False, ""
        if text:
            out.append(Stmt(text, 0, alt_chain))

    def put(s: str) -> None:
        nonlocal has_text, last_ch
        buf.append(s)
        stripped = s.strip()
        if stripped:
            has_text, last_ch = True, stripped[-1]

    def mark_bg(frm: int, to: int) -> None:
        """Gói các đoạn [frm, to) vào MỘT job nền mới (đoạn đã nằm trong job nền con thì giữ nguyên)."""
        nonlocal tid
        tid += 1
        for k in range(frm, min(to, len(out))):
            if out[k].thread == 0:
                out[k].thread = tid

    while i < n:
        c = cmd[i]
        if quote:
            put(c)
            if c == "\\" and quote == '"' and i + 1 < n:
                put(cmd[i + 1])
                i += 2
                continue
            if c == quote:
                quote = ""
            i += 1
            continue
        if c in ("'", '"', "`"):
            quote = c
            put(c)
            i += 1
            continue
        if c == "\\" and i + 1 < n:
            put(c)
            put(cmd[i + 1])
            i += 2
            continue
        if c in "$@" and i + 1 < n and cmd[i + 1] == "(":
            dollar += 1
            put(c + "(")
            i += 2
            continue
        if dollar:
            if c == "(":
                dollar += 1
            elif c == ")":
                dollar -= 1
            put(c)
            i += 1
            continue
        if c == "#" and (not has_text or buf[-1][-1:] in " \t\n;|&("):
            while i < n and cmd[i] != "\n":
                i += 1
            continue
        if c in ";\n":
            flush()
            alt_chain = False
            pipe_start = len(out)
            i += 1
            continue
        if c == "&":
            nxt = cmd[i + 1] if i + 1 < n else ""
            if nxt == "&":
                flush()
                alt_chain = False        # `A || B && C`: C chạy sau (A||B) thành công → không còn là lối lùi
                pipe_start = len(out)
                i += 2
                continue
            if last_ch in (">", "<") or nxt == ">":
                put(c)
                i += 1
                continue
            if not has_text:
                # `)`/`}` rồi `&` = nhóm chạy nền; còn lại là toán tử gọi `&` đứng đầu của PowerShell
                if last_group and cmd[:i].rstrip()[-1:] in (")", "}"):
                    mark_bg(*last_group)
                i += 1
                continue
            flush()
            alt_chain = False
            mark_bg(pipe_start, len(out))
            pipe_start = len(out)
            i += 1
            continue
        if c == "|":
            before = len(out)
            flush()
            if i + 1 < n and cmd[i + 1] == "|":
                alt_chain = True
                pipe_start = len(out)
                i += 2
            else:
                if len(out) > before:
                    out[-1].pipe_next = True
                i += 1
            continue
        if c == "(":
            flush()
            groups.append(len(out))
            i += 1
            continue
        if c == ")":
            flush()
            last_group = (groups.pop() if groups else len(out), len(out))
            i += 1
            continue
        if c == "{" and not has_text and (i + 1 >= n or cmd[i + 1] in " \t\n"):
            groups.append(len(out))
            i += 1
            continue
        if c == "}" and not has_text and (i + 1 >= n or cmd[i + 1] in " \t\n;&)|"):
            flush()
            last_group = (groups.pop() if groups else len(out), len(out))
            i += 1
            continue
        put(c)
        i += 1
    flush()
    return out


def _tokens(stmt: str) -> list:
    """Tách từ KHÔNG coi `\\` là ký tự thoát: đường dẫn Windows (`scripts\\x.py`) phải còn nguyên (shlex posix xoá `\\` nên
    tên script thành `scriptsx.py` và cổng mù hoàn toàn)."""
    try:
        lex = shlex.shlex(stmt, posix=True)
        lex.whitespace_split = True
        lex.escape = ""
        lex.commenters = ""
        return list(lex)
    except ValueError:
        return stmt.split()


def _base(token: str) -> str:
    """Tên cuối của một đường dẫn (cả `/` lẫn `\\`), viết thường, bỏ dấu nháy thừa."""
    return token.strip("'\"").replace("\\", "/").rstrip("/").rsplit("/", 1)[-1].lower()


def _bare(token: str) -> str:
    """Tên lệnh gọn: bỏ đường dẫn, đuôi `.exe`, viết thường."""
    b = _base(token)
    return b[:-4] if b.endswith(".exe") else b


# ───────────────────────────────────────── tiền xử lý ─────────────────────────────────────────

def _quote_states(line: str, targets: list) -> list:
    """Với mỗi vị trí trong `targets` (tăng dần): `line[:vị trí]` có kết thúc TRONG dấu nháy không. Một lượt quét. `$( … )` mở
    một ngữ cảnh lệnh MỚI (heredoc trong `"$(cat <<'EOF' …)"` là heredoc thật, dù nằm trong nháy kép bao ngoài)."""
    res: dict = {}
    stack: list = []
    q = ""
    i, n, wi = 0, len(line), 0
    want = sorted(set(targets))
    while wi < len(want):
        while wi < len(want) and want[wi] <= i:
            res[want[wi]] = bool(q)
            wi += 1
        if wi >= len(want):
            break
        if i >= n:
            for t in want[wi:]:
                res[t] = bool(q)
            break
        c = line[i]
        if q == "'":
            if c == "'":
                q = ""
        elif c == "\\" and i + 1 < n:
            i += 1
        elif c == '"':
            q = "" if q == '"' else '"'
        elif c == "'" and q == "":
            q = "'"
        elif c == "$" and line[i + 1: i + 2] == "(":
            stack.append(q)
            q = ""
            i += 1
        elif c == ")" and stack and q == "":
            q = stack.pop()
        i += 1
    return [res.get(t, bool(q)) for t in targets]


def extract_heredocs(cmd: str) -> tuple:
    """→ (lệnh đã cắt thân heredoc, {mã: thân}). Dòng MỞ heredoc được giữ nguyên (chỉ thay `<<DELIM` bằng một từ đánh dấu)
    nên lệnh đặt sau `<<'EOF' &&` vẫn được soi — bản đầu xoá cả phần còn lại của dòng đó. Không tìm thấy dòng kết thúc, `<<<`
    (here-string), hay `<<` nằm trong dấu nháy → KHÔNG coi là heredoc (không nuốt phần còn lại của lệnh). Tối đa 16 toán tử
    `<<` mỗi dòng và 64 heredoc mỗi lệnh (chống hình dạng độc)."""
    if "<<" not in cmd:
        return cmd, {}
    lines = cmd.split("\n")
    out_lines: list = []
    docs: dict = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        cands = []
        for m in _HEREDOC_OP.finditer(line):
            if m.start() > 0 and line[m.start() - 1] == "<":
                continue                                  # `<<<`
            if line[m.end(): m.end() + 1] == "<" and False:
                continue
            cands.append(m)
            if len(cands) >= 16:
                break
        if not cands or len(docs) >= 64:
            out_lines.append(line)
            continue
        flags = _quote_states(line, [m.start() for m in cands])
        ops = [m for m, inq in zip(cands, flags) if not inq]
        if not ops:
            out_lines.append(line)
            continue
        cursor = i
        bodies = []
        valid = []
        for m in ops:
            strip_tabs = m.group(0).startswith("<<-")
            delim = m.group(2)
            body, j, found = [], cursor, False
            while j < len(lines):
                cand = lines[j].rstrip("\r")
                if (cand.lstrip("\t") if strip_tabs else cand).rstrip() == delim:
                    found = True
                    break
                body.append(lines[j])
                j += 1
            if not found:
                continue                                  # không có dòng kết thúc → không phải heredoc thật
            valid.append(m)
            bodies.append("\n".join(body))
            cursor = j + 1
        if not valid:
            out_lines.append(line)
            continue
        new_line = line
        for m, body in reversed(list(zip(valid, bodies))):
            key = f"__HEREDOC_{len(docs)}__"
            docs[key] = body
            new_line = new_line[: m.start()] + key + new_line[m.end():]
        out_lines.append(new_line)
        i = cursor
    return "\n".join(out_lines), docs


def _strip_comments(cmd: str) -> str:
    """Bỏ chú thích `# …` (đứng đầu từ, ngoài dấu nháy) — chú thích chứa `for … done` hay tên script không phải lệnh."""
    if "#" not in cmd:
        return cmd
    out: list = []
    q = ""
    prev = "\n"
    i, n = 0, len(cmd)
    while i < n:
        c = cmd[i]
        if q:
            out.append(c)
            if c == "\\" and q == '"' and i + 1 < n:
                out.append(cmd[i + 1])
                prev = cmd[i + 1]
                i += 2
                continue
            if c == q:
                q = ""
            prev = c
            i += 1
            continue
        if c in ("'", '"', "`"):
            q = c
            out.append(c)
            prev = c
            i += 1
            continue
        if c == "\\" and i + 1 < n:
            out.append(c)
            out.append(cmd[i + 1])
            prev = cmd[i + 1]
            i += 2
            continue
        if c == "#" and (prev.isspace() or prev in ";|&("):
            while i < n and cmd[i] != "\n":
                i += 1
            continue
        out.append(c)
        prev = c
        i += 1
    return "".join(out)


def _blank_single_quoted(text: str) -> str:
    """Thay ruột các đoạn trong nháy ĐƠN bằng khoảng trắng: dấu huyền / `$( )` trong nháy đơn là chữ thường, không chạy."""
    if "'" not in text or ("`" not in text and "$(" not in text):
        return text
    out: list = []
    q = ""
    for c in text:
        if q == "'":
            out.append("'" if c == "'" else " ")
            if c == "'":
                q = ""
        else:
            out.append(c)
            if c == '"':
                q = "" if q == '"' else '"'
            elif c == "'" and q == "":
                q = "'"
    return "".join(out)


def _subst_inners(text: str) -> list:
    """Lệnh nằm trong `$( … )` và `` `…` `` — chúng CHẠY (trước lệnh bao ngoài)."""
    out: list = []
    n = len(text)
    i = 0
    while i < n - 1:
        if text[i] == "$" and text[i + 1] == "(" and text[i: i + 3] != "$((":
            depth, j = 1, i + 2
            while j < n and depth:
                depth += (text[j] == "(") - (text[j] == ")")
                j += 1
            out.append(text[i + 2: j - 1])
            i = j
            continue
        i += 1
    parts = text.split("`")
    out += [parts[k] for k in range(1, len(parts), 2) if parts[k].strip()]
    return out


_SIMPLE_ASSIGN = re.compile(r"(?:^|[;&|\n(]\s*|\bexport\s+)([A-Za-z_]\w*)=(\"[^\"\n]*\"|'[^'\n]*'|[^\s;&|]+)")


def _simple_assignments(cmd: str) -> dict:
    """Gán biến đơn giản `NAME=giá trị` / `export NAME="…"` (quét trước để mở rộng `for x in $LIST`). Gán cuối cùng thắng."""
    out: dict = {}
    for m in _SIMPLE_ASSIGN.finditer(cmd):
        out[m.group(1)] = m.group(2).strip("'\"")
        if len(out) > 64:
            break
    return out


def _brace_expand(item: str) -> list:
    m = re.search(r"\{([^{}]*,[^{}]*)\}", item)
    if not m:
        return [item]
    out: list = []
    for part in m.group(1).split(","):
        out += _brace_expand(item[: m.start()] + part + item[m.end():])
        if len(out) > MAX_LOOP_ITEMS:
            break
    return out


def _loop_items(items_text: str, ctx: Ctx):
    """Các mục của `for v in …`: mục chữ thường dùng nguyên; `$LIST` đã gán, `{a,b}`, glob tên puller được mở ra; mục không biết
    trước (`$(…)`, glob khác) → None (bên gọi dùng hai mã giữ chỗ khác nhau, đủ để thấy "lặp ≥ 2 lần")."""
    raw = _tokens(items_text.replace("\\\n", " "))
    if not raw:
        return None
    items: list = []
    for it in raw:
        m = re.fullmatch(r"\$\{?(\w+)\}?", it)
        if m and m.group(1) in ctx.prescan and not re.search(r"[$`*?{]", ctx.prescan[m.group(1)]):
            items += ctx.prescan[m.group(1)].split()
            continue
        for sub in _brace_expand(it):
            if re.search(r"[$`]", sub):
                return None
            if "*" in sub or "?" in sub:
                if not sub.endswith(".py"):
                    return None
                import fnmatch
                hits = sorted(f"scripts/{n}" for n in ctx.pullers if fnmatch.fnmatch(f"scripts/{n}", sub) or fnmatch.fnmatch(n, sub))
                if not hits:
                    return None
                items += hits
            else:
                items.append(sub)
    return items or None


def _expand_loop_match(var: str, items_text: str, body: str, ctx: Ctx) -> str:
    items = _loop_items(items_text, ctx) or ["__ITEM1__", "__ITEM2__"]
    pat = re.compile(r"\$\{%s\}|\$%s(?!\w)" % (re.escape(var), re.escape(var)))
    return "\n".join(pat.sub(lambda _m, it=it: it, body) for it in items[:MAX_LOOP_ITEMS])


def expand_loops(cmd: str, ctx: Ctx) -> str:
    """`for v in a b c; do … $v …; done` và `while read v; do … $v …; done` → thân lặp lại cho từng mục (thay `$v`/`${v}`). Mục không
    biết trước → hai bản thay bằng mã giữ chỗ khác nhau. Vòng trong cùng trước; `for`/`done` nằm TRONG chuỗi (`echo "pull for $p"`,
    `echo "done $p"`) không làm vòng hụt: tiêu đề vòng đòi đúng dạng `for TÊN in`, `done` đòi đứng đầu lệnh."""
    if "done" not in cmd or ("for" not in cmd and "while" not in cmd):
        return cmd

    def repl_for(m: re.Match) -> str:
        return _expand_loop_match(m.group(1), m.group(2), m.group(3), ctx)

    def repl_while(m: re.Match) -> str:
        toks = _tokens(m.group(1))
        if "read" not in toks:
            return m.group(0)                                  # `while true` / `while [ … ]`: không phải vòng theo danh sách
        names = [t for t in toks[toks.index("read") + 1:] if not t.startswith("-") and re.fullmatch(r"[A-Za-z_]\w*", t)]
        if not names:
            return m.group(0)
        return _expand_loop_match(names[-1], "", m.group(2), ctx)

    for _ in range(6):
        new = _WHILE_LOOP.sub(repl_while, _FOR_LOOP.sub(repl_for, cmd))
        if new == cmd:
            break
        cmd = new
    return cmd


_FUNC_DEF = re.compile(r"(?:^|(?<=[;&|\n(]))[ \t]*(?:function[ \t]+([A-Za-z_]\w*)[ \t]*(?:\([ \t]*\))?|([A-Za-z_]\w*)[ \t]*\([ \t]*\))[ \t\n]*\{")


def _extract_functions(cmd: str) -> tuple:
    """Hàm shell `name() { … }` / `function name { … }` → (lệnh đã cắt định nghĩa, {tên: thân}). Thân chỉ chạy khi hàm được GỌI —
    bản đầu tính thân hàm ngay lúc định nghĩa nên `pull_a() {…}; pull_b() {…}; pull_a & pull_b & wait` bị chặn oan."""
    if "{" not in cmd or ("()" not in cmd and "function" not in cmd):
        return cmd, {}
    funcs: dict = {}
    for _ in range(8):
        m = _FUNC_DEF.search(cmd)
        if not m:
            break
        depth, j = 1, m.end()
        while j < len(cmd) and depth:
            depth += (cmd[j] == "{") - (cmd[j] == "}")
            j += 1
        if depth:
            break
        funcs[m.group(1) or m.group(2)] = cmd[m.end(): j - 1]
        cmd = cmd[: m.start()] + " : " + cmd[j:]
    return cmd, funcs


_PS_BLOCK = re.compile(r"\b(?:Start-Job|ForEach-Object\s+-Parallel|Invoke-Command\s+-AsJob)\b[^{]*\{(.*?)\}", re.IGNORECASE | re.DOTALL)
_PS_FOREACH = re.compile(r"\bforeach\s*\(\s*\$(\w+)\s+in\s+([^)]*)\)\s*\{(.*?)\}", re.IGNORECASE | re.DOTALL)
_PS_PIPE_FOREACH = re.compile(r"((?:\"[^\"]*\"|'[^']*'|[\w.-]+)(?:\s*,\s*(?:\"[^\"]*\"|'[^']*'|[\w.-]+))*)\s*\|\s*(?:ForEach-Object|%)\s*\{(.*?)\}",
                              re.IGNORECASE | re.DOTALL)


def _powershell_blocks(cmd: str) -> str:
    """`Start-Job { … }` / `ForEach-Object -Parallel { … }` → `( … ) &` (chạy nền) để dùng chung cách phân tích."""
    if not re.search(r"start-job|-parallel|-asjob", cmd, re.IGNORECASE):
        return cmd
    return _PS_BLOCK.sub(lambda m: "( " + m.group(1) + " ) &", cmd)


def _powershell_loops(cmd: str) -> str:
    """`foreach ($p in "A","B") { … $p … }` và `"A","B" | ForEach-Object { … $_ … }` → thân lặp cho từng mục."""
    if not re.search(r"foreach|%\s*\{", cmd, re.IGNORECASE):
        return cmd

    def items_of(s: str) -> list:
        return [x.strip().strip("'\"") for x in s.split(",") if x.strip()][:MAX_LOOP_ITEMS]

    def sub_foreach(m: re.Match) -> str:
        pat = re.compile(r"\$%s\b" % re.escape(m.group(1)))
        return "\n".join(pat.sub(lambda _m, it=it: it, m.group(3)) for it in items_of(m.group(2)))

    def sub_pipe(m: re.Match) -> str:
        return "\n".join(m.group(2).replace("$_", it) for it in items_of(m.group(1)))

    return _PS_PIPE_FOREACH.sub(sub_pipe, _PS_FOREACH.sub(sub_foreach, cmd))


def _subst_vars(text: str, variables: dict) -> str:
    return re.sub(r"\$\{(\w+)\}|\$(\w+)", lambda m: variables.get(m.group(1) or m.group(2), m.group(0)), text)


# ───────────────────────────────────────── phân tích ─────────────────────────────────────────

def _flag_value(args: list, names: tuple) -> str:
    for k, a in enumerate(args):
        if a in names and k + 1 < len(args):
            return args[k + 1]
        for nm in names:
            if a.startswith(nm + "="):
                return a.split("=", 1)[1]
    return ""


def _is_readonly(args: list, ctx: Ctx) -> bool:
    flags = {str(f) for f in (ctx.cfg.get("readonly_flags") or [])} | set(ctx.guard["readonly_flags"])
    return any(a.split("=", 1)[0] in flags for a in args)


def _family(script: str, source: str, ctx: Ctx) -> str:
    if source in ctx.guard["split_sources"]:
        return Path(script).stem
    return ctx.guard["families"].get(source, source)


def _is_light(script: str, source: str, family: str, ctx: Ctx) -> bool:
    if script in {s.lower() for s in ctx.guard["heavy_scripts"]}:
        return False
    light = set(ctx.guard["light_sources"])
    return source in light or family in light


def _script_event(script: str, args: list, env_product: str, ctx: Ctx):
    """Lượt kéo của một script (puller hoặc cổng chuẩn refresh_data) — None nếu chỉ soi / nguồn nhẹ / không phải puller."""
    product = (_flag_value(args, ("--product", "-P", "--project")) or env_product or ctx.env_product).upper()
    if script in ctx.gate_names:
        if _is_readonly(args, ctx):
            return None
        return Ev(family="refresh_data", kind="refresh", epoch=ctx.epoch, thread=ctx.cur_thread, product=product)
    source = ctx.pullers.get(script)
    if not source or _is_readonly(args, ctx):
        return None
    heavy = script in {s.lower() for s in ctx.guard["heavy_scripts"]}
    family = "powerbi_ui" if heavy and source in ctx.guard["light_sources"] else _family(script, source, ctx)
    if _is_light(script, source, family, ctx):
        return None
    return Ev(family=family, epoch=ctx.epoch, thread=ctx.cur_thread, product=product)


_FLAG_PREFIX = {"sudo": {"-u", "-g", "-h", "-p", "-C", "-D", "-r", "-t"}, "env": {"-u", "-C", "-S", "--unset", "--chdir"},
                "stdbuf": set(), "command": set(), "builtin": set(), "time": set(), "exec": set()}


def _skip_prefix(toks: list) -> tuple:
    """→ (chỉ số lệnh thật, mã sản phẩm lấy từ `PROJECT_CODE=…` đứng trước)."""
    i, env_product = 0, ""
    while i < len(toks):
        t, tl = toks[i], _bare(toks[i])
        if _ENV_ASSIGN.match(t):
            if t.startswith("PROJECT_CODE="):
                env_product = t.split("=", 1)[1].strip("'\"")
            i += 1
        elif tl in ("timeout", "gtimeout"):
            i += 1
            while i < len(toks) and toks[i].startswith("-"):
                i += 2 if toks[i] in ("-k", "-s", "--kill-after", "--signal") else 1
            i += 1                                           # thời lượng
        elif tl in _WRAPPERS_WITH_FLAGS:
            valued = _WRAPPERS_WITH_FLAGS[tl]
            i += 1
            while i < len(toks) and toks[i].startswith("-"):
                i += 2 if toks[i] in valued else 1
        elif tl in ("uv", "poetry", "pipenv") and i + 1 < len(toks) and toks[i + 1] == "run":
            i += 2
            while i < len(toks) and toks[i].startswith("-"):
                i += 1
        elif tl in _FLAG_PREFIX:
            valued = _FLAG_PREFIX[tl]
            i += 1
            while i < len(toks) and toks[i].startswith("-") and len(toks[i]) > 1:
                i += 2 if toks[i] in valued else 1
        elif tl in _PREFIX_WORDS:
            i += 1
        else:
            break
    return i, env_product


def _norm_path(path: str, ctx: Ctx) -> str:
    p = os.path.expanduser(path.strip("'\""))
    if not os.path.isabs(p):
        p = os.path.join(ctx.cwd, p)
    return os.path.normpath(p)


def _file_events(path: str, depth: int, ctx: Ctx) -> list:
    """Script `.sh` / python tạm do chính phiên viết rồi chạy: soi nội dung — kể cả tệp mà CHÍNH lệnh này vừa ghi (hook chạy
    TRƯỚC lệnh nên tệp chưa có trên đĩa: `cat > x.sh <<EOF … EOF` rồi `bash x.sh` trong cùng lệnh). Script nằm trong scripts/ hay
    tools/ của repo là công cụ chuẩn — không soi."""
    try:
        key = _norm_path(path, ctx)
        if key in ctx.vfiles:
            text = ctx.vfiles[key]
            return _scan_code(text, ctx) if key.lower().endswith(".py") else flatten(text, depth + 1, ctx)
        p = Path(key).resolve()
        if not p.is_file() or p.stat().st_size > MAX_FILE_BYTES:
            return []
        for tool_dir in (ROOT / "scripts", ROOT / "tools"):
            if tool_dir in p.parents:
                return []
        text = p.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return []
    return _scan_code(text, ctx) if p.suffix.lower() == ".py" else flatten(text, depth + 1, ctx)


_EXEC_CALLS = re.compile(r"\b(?:subprocess\.\w+|os\.system|os\.popen|Popen|check_call|check_output)\s*\(")


def _scan_code(text: str, ctx: Ctx) -> list:
    """Mã python: chỉ tính khi CÓ chạy tiến trình con và KHÔNG có cấu trúc song song (Thread/Pool/asyncio, hoặc ≥ 2 `Popen`). Một
    lần nhắc tên script chỉ tính khi đứng cạnh `python`/`sys.executable` (không phải `git log -- x.py`, `ls x.py`, `py_compile`) và
    không kèm cờ `--help`/`--dry-run`/`--check` trong cùng lời gọi — in tên ra màn hình không phải kéo."""
    if not ctx.names_re or not _EXEC_PRIMS.search(text) or _CONCURRENCY.search(text):
        return []
    if len(re.findall(r"\bPopen\s*\(", text)) >= 2:
        return []                       # nhiều Popen rồi mới wait = chạy song song thật
    if any(t in text for t in _GUARD_SELF):
        return []                       # mã thử chính các cổng hook (chuỗi lệnh mẫu nằm trong chuỗi ký tự)
    prims, flags = len(_EXEC_CALLS.findall(text)), len(_PROBE_FLAGS.findall(text))
    if flags and flags >= prims:
        return []                       # mọi lời gọi tiến trình con đều kèm cờ chỉ-soi (vòng `--help` qua nhiều puller)
    out: list = []
    for m in ctx.names_re.finditer(text):
        before = text[max(0, m.start() - 100): m.start()]
        after = re.split(r"[\]\)\n]", text[m.end(): m.end() + 200], maxsplit=1)[0]
        if not (re.search(r"python[0-9.]*|sys\.executable", before, re.IGNORECASE) or re.search(r"\bPY\b", before)):
            continue
        if re.search(r"py_compile|['\"]-m['\"]|\s-m\s", before) or _PROBE_FLAGS.search(after):
            continue
        ev = _script_event(m.group(1).lower(), [], "", ctx)
        if not ev:
            continue
        if (re.search(r"\bfor\b[^\n:]*\bin\b", text[max(0, m.start() - 300): m.start()])
                or re.search(r"^[^\n]{0,160}?[\]\)]\s*for\s+\w+\s+in\b", text[m.end(): m.end() + 200])):
            out += [replace(ev, product=ev.product or "__ITEM1__"), replace(ev, product="__ITEM2__")]
        else:
            out.append(ev)
        if len(out) > MAX_EVENTS:
            break
    return out


def _xargs_parallel(rest: list) -> tuple:
    """→ (chỉ số lệnh con sau các cờ xargs, có -P ≥ 2 không, chạy MỘT lần mỗi mục đầu vào (`-I`/`-n`/`-L`) không)."""
    j, parallel, per_item = 0, False, False
    valued = {"-I", "-n", "-L", "-d", "-s", "-a", "-E", "-R", "-S"}
    while j < len(rest) and rest[j].startswith("-"):
        a = rest[j]
        if a in ("-P", "--max-procs") and j + 1 < len(rest):
            parallel = parallel or (rest[j + 1].isdigit() and int(rest[j + 1]) >= 2) or rest[j + 1] == "0"
            j += 2
            continue
        if a.startswith("-P") and a[2:].isdigit():
            parallel = parallel or int(a[2:]) >= 2
        elif a.startswith("--max-procs="):
            v = a.split("=", 1)[1]
            parallel = parallel or (v.isdigit() and (int(v) >= 2 or v == "0"))
        elif a[:2] in ("-I", "-n", "-L"):
            per_item = True
        j += 2 if a in valued else 1
        per_item = per_item or a in ("-I", "-n", "-L")
    return j, parallel, per_item


def _record_assignment(toks: list, ctx: Ctx) -> None:
    """Nhớ `NAME=giá trị` / `export NAME=giá trị` / `$env:PROJECT_CODE="X"` để thay vào lệnh sau và để biết sản phẩm."""
    body = toks[1:] if toks and _bare(toks[0]) == "export" else toks
    if not body:
        return
    for t in body:
        m = re.fullmatch(r"\$env:(\w+)=(.*)", t, re.IGNORECASE) or re.fullmatch(r"([A-Za-z_]\w*)=(.*)", t, re.DOTALL)
        if not m:
            return
        ctx.vars[m.group(1)] = m.group(2).strip("'\"")
        if m.group(1) == "PROJECT_CODE":
            ctx.env_product = m.group(2).strip("'\"").upper()


def resolve(toks: list, text: str, depth: int, ctx: Ctx) -> tuple:
    """Các lượt kéo mà MỘT đoạn lệnh chạy thật, theo thứ tự → (events, loại trình thông dịch: 'shell' | 'python' | 'other')."""
    i, env_product = _skip_prefix(toks)
    if i >= len(toks):
        return [], "other"
    head = _base(toks[i])
    head_noext = head[:-4] if head.endswith(".exe") else head
    rest = toks[i + 1:]
    readers = {str(c).lower() for c in (ctx.cfg.get("reader_commands") or [])}
    if head_noext in _WAIT_WORDS:
        ctx.epoch += 1
        return [], "other"
    if head_noext in readers:
        return [], "other"
    if head_noext == "export":
        return [], "other"
    if toks[i] in ctx.funcs:                                      # hàm tự định nghĩa trong cùng lệnh: thân chạy tại chỗ GỌI
        body = ctx.funcs[toks[i]]
        for k, a in enumerate(rest, 1):
            body = re.sub(r"\$\{?%d\}?" % k, a.replace("\\", "\\\\"), body)
        body = re.sub(r"\$[@*]|\"\$[@*]\"", " ".join(rest).replace("\\", "\\\\"), body)
        return flatten(body, depth + 1, ctx), "other"

    # ── PowerShell: Start-Process (nền trừ khi -Wait) ──
    if head_noext == "start-process":
        wait = any(t.lower() == "-wait" for t in rest)
        positional, arglist, k = [], [], 0
        while k < len(rest):
            a = rest[k]
            if a.lower() in ("-argumentlist", "-args") and k + 1 < len(rest):
                arglist.append(re.sub(r"[@()'\",]", " ", rest[k + 1]))
                k += 2
                continue
            if a.startswith("-"):
                k += 2 if a.lower() in ("-filepath", "-workingdirectory", "-redirectstandardoutput", "-redirectstandarderror") else 1
                continue
            positional.append(a)
            k += 1
        inner = flatten(" ".join(positional + arglist), depth + 1, ctx)
        if not wait:
            tid = ctx.new_thread()
            inner = [replace(e, thread=tid) for e in inner]
        return inner, "other"
    if re.fullmatch(r"powershell|pwsh", head_noext):
        for k, a in enumerate(rest):
            if a.lower() in ("-command", "-c") and k + 1 < len(rest):
                return flatten(" ".join(rest[k + 1:]), depth + 1, ctx), "other"
        return [], "other"
    if head_noext == "cmd":                                       # cmd /c "a & b": `&` của cmd là TUẦN TỰ
        for k, a in enumerate(rest):
            if a.lower() in ("/c", "/k") and k + 1 < len(rest):
                payload = re.sub(r"(?<![&>])&(?![&>])", ";", " ".join(rest[k + 1:]))
                return flatten(payload, depth + 1, ctx), "other"
        return [], "other"

    # ── shell lồng: bash -c / -lc / -ic …, hoặc chạy file .sh ──
    if _SHELL_HEAD.match(head):
        for k, a in enumerate(rest):
            if _SHELL_C.match(a) and k + 1 < len(rest):
                return flatten(rest[k + 1], depth + 1, ctx), "shell"
        script = next((a for a in rest if not a.startswith("-")), "")
        if script:
            if _is_readonly(rest, ctx):
                return [], "shell"                       # `bash x.sh --dry-run`: cờ chỉ-soi truyền cho script
            return _file_events(script, depth, ctx), "shell"
        return (flatten(ctx.stdin_text, depth + 1, ctx) if ctx.stdin_text else []), "shell"
    if head_noext == "eval":
        return flatten(" ".join(rest), depth + 1, ctx), "other"
    if head_noext in ("source", "."):
        return (_file_events(rest[0], depth, ctx) if rest else []), "other"
    if head_noext.endswith(".sh"):
        return _file_events(toks[i], depth, ctx), "shell"
    if head_noext == "xargs":
        j, parallel, per_item = _xargs_parallel(rest)
        inner, kind = resolve(rest[j:], " ".join(rest[j:]), depth + 1, ctx) if j < len(rest) else ([], "other")
        if parallel:                                     # các lần chạy chồng nhau, nhưng xargs CHỜ xong rồi lệnh sau mới chạy
            inner = [replace(e, thread=ctx.new_thread()) for e in inner]
            ctx.epoch += 1
        elif per_item and inner:                         # chạy lần lượt MỘT lần mỗi mục đầu vào (số mục không biết → ≥ 2)
            inner = [replace(e, product=f"__ITEM{k}__" if (not e.product or "{" in e.product) else e.product)
                     for k in (1, 2) for e in inner]
        return inner, kind

    # ── python (kể cả `$PY` giữ trình thông dịch) ──
    is_py = bool(_PY_HEAD.match(head_noext)) or toks[i].startswith("$") or head_noext.endswith(".py")
    if not is_py:
        return [], "other"
    if head_noext.endswith(".py"):
        script_tok, after = toks[i], rest
    else:
        script_tok, after, k = "", [], 0
        while k < len(rest):
            a = rest[k]
            if a == "-c" and k + 1 < len(rest):
                return _scan_code(rest[k + 1], ctx), "python"
            if a == "-m":
                mod = rest[k + 1] if k + 1 < len(rest) else ""
                script_tok, after = mod.rsplit(".", 1)[-1] + ".py", rest[k + 2:]
                break
            if a in ("-X", "-W"):
                k += 2
                continue
            if a.startswith("-") and a != "-":
                k += 1
                continue
            if a == "-":
                break
            script_tok, after = a, rest[k + 1:]
            break
        if not script_tok:
            return (_scan_code(ctx.stdin_text, ctx) if ctx.stdin_text else []), "python"
    script = _base(script_tok)
    guard = ctx.guard
    if script in {s.lower() for s in guard["parallel_runners"]}:
        # mỗi đối số là MỘT tiến trình chạy song song với các đối số khác; par_run CHỜ xong cả đợt rồi lệnh sau mới chạy, nên hai đợt
        # nối tiếp (hoặc một đợt mỗi sản phẩm trong vòng for) vẫn là kéo lần lượt
        saved_thread, saved_env = ctx.cur_thread, ctx.env_product
        own_product = _flag_value(after, ("--product",))
        if own_product:
            ctx.env_product = own_product.upper()
        evs: list = []
        for arg in [a for a in after if not a.startswith("-")]:
            ctx.cur_thread = ctx.new_thread()
            evs += flatten(arg, depth + 1, ctx)
        ctx.cur_thread, ctx.env_product = saved_thread, saved_env
        ctx.epoch += 1
        return evs, "python"
    if script in {s.lower() for s in guard["wrappers"]}:
        if "--" in after:
            k = after.index("--")
            opts, inner_toks = after[:k], after[k + 1:]
        else:
            opts, inner_toks = after, []
        if _is_readonly(opts, ctx):
            return [], "python"                          # `--dry-run` của bộ bọc chỉ in lệnh, không chạy gì
        spec = _flag_value(opts, ("--products", "-p")) or "active"   # for_each_product mặc định `active` — cả danh mục
        n = 9 if spec.lower() in ("active", "all") else len([x for x in spec.split(",") if x.strip()])
        jobs = _flag_value(opts, ("--jobs", "-j")) or next((a[2:] for a in opts if re.fullmatch(r"-j\d+", a)), "")
        parallel = jobs.isdigit() and int(jobs) >= 2
        inner, _k = resolve(inner_toks, " ".join(inner_toks), depth + 1, ctx) if inner_toks else ([], "other")
        return ([replace(e, n_products=max(e.n_products, n), products_parallel=parallel) for e in inner], "python")
    ev = _script_event(script, after, env_product, ctx)
    if ev:
        return [ev], "python"
    if script_tok and script not in ctx.pullers and script not in ctx.gate_names:
        if _is_readonly(after, ctx):
            return [], "python"
        return _file_events(script_tok, depth, ctx), "python"
    return [], "python"


def _first_head(toks: list) -> str:
    i, _ = _skip_prefix(toks)
    return _bare(toks[i]) if i < len(toks) else ""


def _redirect_target(toks: list) -> str:
    """Đích của `> file` / `>> file` / `>file` trong một đoạn lệnh ('' nếu không có)."""
    for k, t in enumerate(toks):
        if t in (">", ">>") and k + 1 < len(toks):
            return toks[k + 1]
        if re.match(r"^\d?>>?[^&>]", t):
            return re.sub(r"^\d?>>?", "", t)
    return ""


def _stdin_payload(toks: list, body: str) -> tuple:
    """(nội dung mà đoạn lệnh ghi ra stdout / vào file, đích file nếu có) cho `cat`/`tee` + heredoc, `echo`/`printf`."""
    head = _first_head(toks)
    i, _ = _skip_prefix(toks)
    args = toks[i + 1:] if i < len(toks) else []
    target = _redirect_target(toks)
    if head in ("cat", "tee") and body:
        if head == "tee" and not target:
            target = next((a for a in args if not a.startswith("-") and not a.startswith("__HEREDOC_")), "")
        return body, target
    if head in ("echo", "printf"):
        words = [a for a in args if not a.startswith("-") and a not in (">", ">>") and a != target]
        content = " ".join(words[:1]) if head == "printf" else " ".join(words)
        return content.replace("\\n", "\n").replace("\\t", "\t"), target
    return "", ""


def flatten(cmd: str, depth: int, ctx: Ctx) -> list:
    """Chuỗi lượt kéo mà lệnh chạy thật, theo thứ tự thời gian, kèm job nền (`thread`) / lối lùi (`alt`) / vạch `wait` (`epoch`).

    Lệnh con (`bash -c`, `eval`, `$(…)`, heredoc, hàm) chạy TRONG job nền của đoạn lệnh chứa nó: `(a; b) &` là MỘT job chạy a rồi b."""
    if depth > MAX_DEPTH or ctx.budget <= 0 or not cmd.strip():
        return []
    cmd = _powershell_blocks(cmd)
    cmd, docs = extract_heredocs(cmd)
    cmd = _powershell_loops(_strip_comments(cmd))
    cmd, funcs = _extract_functions(cmd)
    ctx.funcs.update(funcs)
    ctx.prescan.update(_simple_assignments(cmd))
    cmd = expand_loops(cmd, ctx)
    stmts = split_statements(cmd)
    base, saved = ctx.threads, ctx.cur_thread
    ctx.threads += max((st.thread for st in stmts), default=0)
    events: list = []
    pending_stdin = ""
    negated_if = False
    try:
        for st in stmts:
            ctx.cur_thread = saved if st.thread == 0 else base + st.thread
            text = _subst_vars(st.text, ctx.vars) if ctx.vars and "$" in st.text else st.text
            for inner in _subst_inners(_blank_single_quoted(text)):
                events += flatten(inner, depth + 1, ctx)
            toks = _tokens(text)
            if toks and (all(_ENV_ASSIGN.match(t) or re.match(r"^\$env:\w+=", t, re.IGNORECASE) for t in toks)
                         or _bare(toks[0]) == "export"):
                _record_assignment(toks, ctx)
            ctx.stdin_text, pending_stdin = pending_stdin, ""
            evs, kind = resolve(toks, text, depth, ctx)
            ctx.stdin_text = ""
            keys = re.findall(r"__HEREDOC_\d+__", text)
            for key in keys:
                body = docs.get(key, "")
                if kind == "shell":
                    evs = evs + flatten(body, depth + 1, ctx)
                elif kind == "python":
                    evs = evs + _scan_code(body, ctx)
            content, target = _stdin_payload(toks, docs.get(keys[0], "") if keys else "")
            if target and content and not target.startswith(("&", "/dev/")):
                ctx.vfiles[_norm_path(target, ctx)] = content        # tệp do CHÍNH lệnh này ghi rồi chạy ngay
            if st.pipe_next and content and not target:
                pending_stdin = content                              # `cat <<EOF | bash`, `echo "a; b" | bash`
            if re.match(r"if\s+!", text):
                negated_if = True                                    # `if ! A; then B; fi`: B chỉ chạy khi A lỗi → lối lùi
            elif re.match(r"(?:fi|if)\b", text):
                negated_if = False
            alt = st.alt or bool(re.match(r"(?:else|elif)\b", text)) or (negated_if and bool(re.match(r"then\b", text)))
            for e in evs:
                events.append(replace(e, alt=e.alt or alt))
                ctx.budget -= 1
                if ctx.budget <= 0:
                    return events
    finally:
        ctx.cur_thread = saved
    return events


def _overlap(e1: "Ev", e2: "Ev") -> bool:
    """Hai lượt kéo (e1 đứng TRƯỚC) có chạy chồng thời gian không: e1 nằm trong một job NỀN khác job của e2 và chưa có `wait`
    chen giữa. e1 chạy ở luồng chính thì đã xong trước khi e2 bắt đầu; hai lệnh cùng một job nền chạy lần lượt."""
    return e1.thread != 0 and e1.thread != e2.thread and e1.epoch == e2.epoch


def serial_families(events: list) -> list:
    """Họ nguồn tham gia một CẶP lượt kéo KHÁC họ mà hai lượt không chồng thời gian, theo thứ tự xuất hiện."""
    pulls = [e for e in events if e.kind == "pull"]
    involved: set = set()
    for j, e2 in enumerate(pulls):
        if e2.alt:
            continue
        for e1 in pulls[:j]:
            if e1.family != e2.family and not _overlap(e1, e2):
                involved.update((e1.family, e2.family))
    out: list = []
    for e in pulls:
        if e.family in involved and e.family not in out:
            out.append(e.family)
    return out


def serial_products(events: list) -> tuple:
    """(họ, sản phẩm) khi CÙNG một nguồn được kéo cho ≥2 sản phẩm lần lượt."""
    fams: list = []
    prods: list = []
    for e in events:                                             # for_each_product không --jobs
        if e.n_products >= 2 and not e.products_parallel and not e.alt:
            if e.family not in fams:
                fams.append(e.family)
            if "(nhiều sản phẩm)" not in prods:
                prods.append("(nhiều sản phẩm)")
    for j, e2 in enumerate(events):
        if e2.alt or not e2.product:
            continue
        for e1 in events[:j]:
            if e1.family != e2.family or not e1.product or e1.product == e2.product or _overlap(e1, e2):
                continue
            if e2.family not in fams:
                fams.append(e2.family)
            for p in (e1.product, e2.product):
                if p not in prods:
                    prods.append(p)
    return fams, prods


def verdict_of(events: list) -> list:
    out: list = []
    fams = serial_families(events)
    if fams:
        out.append({"kind": "sources", "families": fams})
    pf, pp = serial_products(events)
    if pf:
        out.append({"kind": "products", "families": pf, "products": pp})
    return out


def evaluate(command: str, cfg: dict, cwd: str = "") -> dict | None:
    """None = cho qua. Ngược lại {'kind': 'sources'|'products', 'sources': [họ nguồn…], 'products': […]} khi vi phạm."""
    if not command or len(command) > MAX_COMMAND_CHARS:
        return None
    ctx = make_ctx(cfg, cwd)
    if not ctx.pullers:
        return None
    low = command.lower()
    gates = ctx.guard["wrappers"] + ctx.guard["multi_product_gates"] + ctx.guard["parallel_runners"]
    if not (any(name in low for name in ctx.pullers) or any(g.lower() in low for g in gates)
            or re.search(r"\.sh\b|\bsource\b|\b(?:ba|z|da|k)?sh\s+\S|\bpython[0-9.]*\s+(?:-\S+\s+)*\S+\.py|\bpowershell\b|\bpwsh\b|\bcmd\b|-m\s+\S*pull|_pull", low)):
        return None                                              # 99% lệnh Bash thoát ở đây
    events = flatten(command, 0, ctx)
    found = verdict_of(events) + ctx.violations
    if not found:
        return None
    found.sort(key=lambda v: v["kind"] != "products")            # kéo từng sản phẩm một là cái giá lớn hơn → nêu trước
    first = found[0]
    return {"kind": first["kind"], "sources": first["families"], "products": first.get("products", []),
            "all": [v["kind"] for v in found], "verdicts": found}


# ───────────────────────────────────────── lời chặn ─────────────────────────────────────────

def reason_for(verdict, in_subagent: bool) -> str:
    """`verdict` = dict của evaluate() (hoặc danh sách họ nguồn — giữ tương thích bản cũ)."""
    if not isinstance(verdict, dict):
        verdict = {"kind": "sources", "sources": list(verdict), "products": []}
    names = ", ".join(verdict["sources"])
    if verdict["kind"] == "products":
        who = ", ".join(p for p in verdict.get("products") or [] if p) or "nhiều sản phẩm"
        head = (f"⛔ Lệnh này kéo CÙNG nguồn ({names}) cho {who} LẦN LƯỢT — sản phẩm sau đứng chờ sản phẩm trước, cả lượt chậm "
                "bằng CỘNG thời gian (đo 06/11/2026: ba sản phẩm 70 phút). Các sản phẩm có chìa/tài khoản/thư mục riêng, không giẫm nhau — "
                "phải chạy ĐỒNG THỜI.")
        if in_subagent:
            return head + ("\nBạn là agent source-extractor: chỉ kéo đúng sản phẩm được giao trong prompt. Cần nhiều sản phẩm trong một lệnh: "
                           "`python scripts/for_each_product.py --products <MÃ,MÃ> --jobs 4 -- <lệnh>`.")
        return (head + "\nChọn một:\n"
                "• `python scripts/for_each_product.py --products <MÃ,MÃ|active> --jobs 4 -- <lệnh kéo>` — mỗi sản phẩm một tiến trình, "
                "đầu ra gom thành khối riêng, mã lỗi gom đủ.\n"
                "• Fan-out: `python scripts/extractor_dispatch.py --products <MÃ,MÃ> --sources <…>` rồi N tool call Agent trong MỘT message "
                "(Meta kéo MỘT lượt cho cả danh mục).\n"
                "• Nhóm định kỳ cho nhiều sản phẩm: `for_each_product.py --products active --jobs 4 -- python scripts/refresh_data.py`.\n"
                "Muốn xem cấu hình: config/pull_tools.json → sequential_guard.")
    head = (f"⛔ Lệnh này kéo {len(verdict['sources'])} nguồn KHÁC NHAU ({names}) LẦN LƯỢT trong một lệnh — nguồn sau đứng chờ nguồn "
            "trước, cả lượt chậm bằng CỘNG thời gian (đo 06/11/2026: ba sản phẩm 70 phút). Các nguồn này là nền tảng khác "
            "nhau, không tranh nhau gì — phải chạy ĐỒNG THỜI.")
    if in_subagent:
        return (head + "\nBạn là agent source-extractor: mỗi agent kéo ĐÚNG 1 nguồn. Chỉ chạy script của nguồn được giao; "
                "nguồn kia do agent khác (chạy song song) lo. Nếu thật sự phải chạy nhiều lệnh độc lập trong một lượt (vd các puller của "
                "xu hướng thị trường): `python scripts/par_run.py \"lệnh 1\" \"lệnh 2\"` — chạy đồng thời, gom mã lỗi.")
    return (head + "\nChọn một:\n"
            f"• Fan-out (cách chuẩn): `python scripts/extractor_dispatch.py --product <MÃ> --sources {','.join(verdict['sources'])} "
            "[--period …]` → trong MỘT message gửi N tool call Agent (subagent_type=source-extractor) lấy từ kế hoạch in ra.\n"
            "• Nhóm nguồn định kỳ (paid ads · ASO · review · FX · Power BI): `python scripts/refresh_data.py --product <MÃ> "
            "--include … ` — tự chạy song song theo làn, xem trước bằng --dry-run.\n"
            "• Cần chạy ngay trong một lệnh Bash: `python scripts/par_run.py \"lệnh 1\" \"lệnh 2\"` — đồng thời, mã thoát ≠ 0 nếu BẤT KỲ lệnh "
            "nào lỗi (`(l1) & (l2) & wait` làm mất mã lỗi và xen dòng log nên không khuyên dùng).\n"
            "Muốn xem cấu hình: config/pull_tools.json → sequential_guard (họ nguồn, nguồn nhẹ không tính).")


def _in_subagent(event: dict) -> bool:
    """Lệnh đang chạy trong một agent con: bản tin hook của agent con mang `agent_id` (transcript lại là của PHIÊN CHÍNH nên
    cách soi prompt đầu của transcript KHÔNG nhận ra — đo 08/11/2026). Giữ cách cũ làm lối lùi."""
    if event.get("agent_id") or event.get("agent_type"):
        return True
    try:
        sys.path.insert(0, str(HERE))
        from policy_guard import first_prompt_text
        return "source-extractor" in (first_prompt_text(event.get("transcript_path") or "") or "")
    except Exception:
        return False


def main() -> int:
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict) or event.get("tool_name") not in ("Bash", "PowerShell"):
            return 0
        command = (event.get("tool_input") or {}).get("command")
        if not isinstance(command, str):
            return 0
        verdict = evaluate(command, load_cfg(), str(event.get("cwd") or ""))
        if not verdict:
            return 0
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason_for(verdict, _in_subagent(event)),
        }}, ensure_ascii=False))
        return 0
    except Exception:
        return 0


# ───────────────────────────────────────── tự kiểm ─────────────────────────────────────────

def selftest() -> int:
    import io
    import tempfile
    import time
    from contextlib import redirect_stdout

    cfg = load_cfg()
    ok = total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    def srcs(cmd: str, **kw):
        v = evaluate(cmd, kw.pop("cfg", cfg), kw.pop("cwd", ""))
        hit = [x for x in (v or {}).get("verdicts", []) if x["kind"] == "sources"]
        return hit[0]["families"] if hit else None

    def prods(cmd: str, **kw):
        v = evaluate(cmd, kw.pop("cfg", cfg), kw.pop("cwd", ""))
        hit = [x for x in (v or {}).get("verdicts", []) if x["kind"] == "products"]
        return {"kind": "products", "sources": hit[0]["families"], "products": hit[0]["products"]} if hit else None

    A = "python scripts/"
    M, T, S, G = f"{A}meta_ads_pull.py --end x", f"{A}tiktok_ads_pull.py --end x", f"{A}asa_pull.py --end x", f"{A}google_ads_pull.py --end x"
    # ── PHẢI CHẶN: đúng các dạng đã thấy trong transcript thật ──
    check("`;` nối Meta + TikTok (phiên 9d859365, bọc trong subshell + echo)",
          srcs("export PROJECT_CODE=XX; (python scripts/meta_ads_pull.py --product XX --start 2026-10-08 --end 2026-10-27 "
               "--refresh-existing 2>&1 | tail -15); echo ======; (python scripts/tiktok_ads_pull.py --product XX --start "
               "2026-10-08 --end 2026-10-27 2>&1 | tail -12)") == ["meta_ads", "tiktok_ads"])
    check("`&&` nối ASO iOS + ASO Android", srcs(f"{A}asc_pull.py --product XX && {A}play_gcs_pull.py --product XX") == ["aso_ios", "aso_android"])
    check("xuống dòng nối Google Ads + ASA (python kiểu .venv)",
          srcs(".venv/bin/python3 scripts/google_ads_pull.py --project XX\n python3 scripts/asa_pull.py --campaign-daily") == ["google_ads", "asa"])
    check("vòng for lặp qua sản phẩm, thân có hai nguồn",
          srcs(f"for p in A B; do {A}meta_ads_pull.py --product $p; {A}tiktok_ads_pull.py --product $p; done") == ["meta_ads", "tiktok_ads"])
    check("cd && … | tail && …", srcs(f"cd /x && {M} 2>&1 | tail -5 && {T}") == ["meta_ads", "tiktok_ads"])
    check("`$PY` là biến giữ trình thông dịch", srcs(f"PY=python3; $PY scripts/meta_ads_pull.py --end x; $PY scripts/asa_pull.py --end x") == ["meta_ads", "asa"])
    check("bash -c bọc cả hai nguồn", srcs(f"bash -c '{M}; {T}'") == ["meta_ads", "tiktok_ads"])
    check("ba nguồn: liệt kê đủ theo thứ tự", srcs(f"{S}; {M}; {T}") == ["asa", "meta_ads", "tiktok_ads"])
    # ── các lỗ hổng reviewer tìm ra (08/11/2026) ──
    check("đường dẫn Windows không nháy (`scripts\\x.py`, `.\\.venv\\Scripts\\python.exe`)",
          srcs(".\\.venv\\Scripts\\python.exe scripts\\meta_ads_pull.py --end x; python scripts\\tiktok_ads_pull.py --end x") == ["meta_ads", "tiktok_ads"])
    check("đường dẫn Windows tuyệt đối", srcs("C:\\py\\python.exe C:\\repo\\scripts\\asa_pull.py --end x & C:\\py\\python.exe C:\\repo\\scripts\\google_ads_pull.py --end x; wait; C:\\py\\python.exe scripts\\meta_ads_pull.py") == ["asa", "google_ads", "meta_ads"])  # agnostic-ok: ví dụ minh hoạ
    check("chữ nohup trong chú thích KHÔNG tắt cổng", srcs(f"# nohup parallel xargs -P 4\n{M}; {T}") == ["meta_ads", "tiktok_ads"])
    check("chữ parallel trong chuỗi echo KHÔNG tắt cổng", srcs(f"echo 'parallel -j2 nohup'; {M}; {T}") == ["meta_ads", "tiktok_ads"])
    check("nohup trước từng lệnh nhưng chạy lần lượt vẫn bị chặn", srcs(f"nohup {M}; nohup {T}") == ["meta_ads", "tiktok_ads"])
    check("`A & wait; B` — B chạy SAU A", srcs(f"{M} & wait; {T}") == ["meta_ads", "tiktok_ads"])
    check("`A & B & wait; C` — C chạy sau nhóm", srcs(f"{M} & {T} & wait; {S}") is not None)
    check("`A; B &` — B vẫn chạy SAU A", srcs(f"{M}; {T} &") == ["meta_ads", "tiktok_ads"])
    check("chuỗi tuần tự bọc trong MỘT job nền", srcs(f"({M}; {T}) &") == ["meta_ads", "tiktok_ads"])
    check("heredoc: lệnh sau `<<'EOF' &&` KHÔNG bị nuốt",
          srcs(f"{M}; python3 - <<'EOF' && {T}\nprint(1)\nEOF") == ["meta_ads", "tiktok_ads"])
    check("heredoc python tự kéo hai nguồn tuần tự bằng subprocess",
          srcs("python3 - <<'EOF'\nimport subprocess\nsubprocess.run(['python','scripts/meta_ads_pull.py'])\nsubprocess.run(['python','scripts/tiktok_ads_pull.py'])\nEOF") == ["meta_ads", "tiktok_ads"])
    check("heredoc bash chạy hai nguồn tuần tự",
          srcs(f"bash <<'EOF'\n{M}\n{T}\nEOF") == ["meta_ads", "tiktok_ads"])
    check("delimiter heredoc lạ (END-OF-FILE)", srcs(f"bash <<END-OF-FILE\n{M}\n{T}\nEND-OF-FILE") == ["meta_ads", "tiktok_ads"])
    check("vòng for với biến trong tên script (`${s}_pull.py`)", srcs("for s in meta_ads tiktok_ads; do python scripts/${s}_pull.py --end x; done") == ["meta_ads", "tiktok_ads"])
    check("`bash -lc`", srcs(f"bash -lc '{M}; {T}'") == ["meta_ads", "tiktok_ads"])
    check("`zsh -ic`", srcs(f"zsh -ic \"{M} && {T}\"") == ["meta_ads", "tiktok_ads"])
    check("eval", srcs(f"eval \"{M}; {T}\"") == ["meta_ads", "tiktok_ads"])
    check("$(…) chạy lệnh kéo", srcs(f"X=$({M}); {T}") == ["meta_ads", "tiktok_ads"])
    check("dấu huyền chạy lệnh kéo", srcs(f"X=`{M}`; {T}") == ["meta_ads", "tiktok_ads"])
    check("caffeinate / nice / timeout bọc lệnh", srcs(f"caffeinate -i {M}; nice -n 5 {T}; timeout 600 {S}") == ["meta_ads", "tiktok_ads", "asa"])
    check("xargs (không -P) chạy puller", srcs(f"echo x | xargs {M}; {T}") == ["meta_ads", "tiktok_ads"])
    check("python -c gọi subprocess hai nguồn tuần tự",
          srcs("python -c \"import subprocess as s; s.run(['python','scripts/meta_ads_pull.py']); s.run(['python','scripts/tiktok_ads_pull.py'])\"") == ["meta_ads", "tiktok_ads"])
    check("Power BI qua trình duyệt là nguồn NẶNG (+ Meta)", srcs(f"{A}powerbi_pull.py --pull x; {M}") == ["powerbi_ui", "meta_ads"])
    check("xu hướng thị trường: mỗi puller một họ (kéo song song được)", srcs(f"{A}news_pull.py --markets VN; {A}gdelt_pull.py --markets VN") == ["news_pull", "gdelt_pull"])
    check("puller phụ ngoài pull_tools (asc_sales_reports) tính là ASO iOS", srcs(f"{A}asc_sales_reports_pull.py --end x; {M}") == ["aso_ios", "meta_ads"])
    with tempfile.TemporaryDirectory() as d:
        Path(d, "run.sh").write_text(f"#!/bin/bash\n{M}\n{T}\n", encoding="utf-8")
        Path(d, "run.py").write_text(f"import subprocess\nsubprocess.run('{M}', shell=True)\nsubprocess.run('{T}', shell=True)\n", encoding="utf-8")
        Path(d, "run_par.py").write_text(f"import subprocess\nfrom concurrent.futures import ThreadPoolExecutor\nsubprocess.run('{M}', shell=True)\nsubprocess.run('{T}', shell=True)\n", encoding="utf-8")
        check("viết file .sh hai nguồn rồi `bash run.sh`", srcs("bash run.sh", cwd=d) == ["meta_ads", "tiktok_ads"])
        check("`./run.sh` và `source run.sh`", srcs("./run.sh", cwd=d) == ["meta_ads", "tiktok_ads"] and srcs("source run.sh", cwd=d) == ["meta_ads", "tiktok_ads"])
        check("python tạm gọi hai nguồn tuần tự", srcs("python run.py", cwd=d) == ["meta_ads", "tiktok_ads"])
        check("python tạm có ThreadPoolExecutor → qua", srcs("python run_par.py", cwd=d) is None)
        check("file không tồn tại → qua (fail-open)", srcs("bash nope.sh", cwd=d) is None)
    # ── nhiều SẢN PHẨM ──
    v = prods(f"for p in P1 P2 P3; do {A}refresh_data.py --product $p; done")
    check("vòng for qua sản phẩm với refresh_data.py", v and v["sources"] == ["refresh_data"] and v["products"] == ["P1", "P2", "P3"], f"({v})")
    v = prods(f"for p in P1 P2; do {A}meta_ads_pull.py --product $p --end x; done")
    check("vòng for qua sản phẩm với một puller nặng", v and v["sources"] == ["meta_ads"])
    check("for_each_product không --jobs + puller nặng → chặn", prods(f"{A}for_each_product.py --products active -- {M}") is not None)
    check("for_each_product không --jobs + refresh_data → chặn", prods(f"{A}for_each_product.py --products P1,P2 -- {A}refresh_data.py --end x") is not None)
    check("for_each_product CÓ --jobs 4 → qua", prods(f"{A}for_each_product.py --products active --jobs 4 -- {M}") is None)
    check("for_each_product một sản phẩm → qua", prods(f"{A}for_each_product.py --products P1 -- {M}") is None)
    check("for_each_product + refresh_data --check → qua", prods(f"{A}for_each_product.py --products active -- {A}refresh_data.py --check") is None)
    check("for_each_product + nguồn nhẹ (Power BI endpoint) → qua", prods(f"{A}for_each_product.py --products active -- {A}powerbi_api_pull.py --start a --end b") is None)
    check("bọc for_each_product nối hai nguồn nặng", srcs(f"{A}for_each_product.py --products P1 --jobs 3 -- {M}; {A}for_each_product.py --products P1 --jobs 3 -- {T}") == ["meta_ads", "tiktok_ads"])
    check("vòng for qua sản phẩm, mỗi vòng chạy NỀN rồi wait → qua", prods(f"for p in P1 P2; do {A}refresh_data.py --product $p & done; wait") is None)
    check("PROJECT_CODE=… lặp theo sản phẩm", prods(f"PROJECT_CODE=P1 {A}refresh_data.py; PROJECT_CODE=P2 {A}refresh_data.py") is not None)
    # ── PHẢI CHO QUA ──
    check("cùng họ Power BI nối nhau (phiên 7a8773f3)", srcs(f"{A}powerbi_api_pull.py --product XX --start a --end b 2>&1 | tail -12; echo ======; {A}powerbi_api_pkgmix.py --product XX --start a --end b") is None)
    check("--help của hai nguồn", srcs(f"{A}meta_ads_pull.py --help | head -30; {A}tiktok_ads_pull.py --help | head -30; python setup.py") is None)
    check("--dry-run của hai nguồn", srcs(f"{A}meta_ads_pull.py --dry-run; {A}tiktok_ads_pull.py --dry-run") is None)
    check("--list / --check-sources của hai nguồn", srcs(f"{A}x_trends_pull.py --check-sources; {A}news_pull.py --check-sources") is None)
    check("`A & B & wait`", srcs(f"({M}) & ({T}) & wait") is None)
    check("`A & B; wait`", srcs(f"{M} & {T}; wait") is None)
    check("cả hai chạy nền `&` (không wait)", srcs(f"{M} & {T} &") is None)
    check("nhóm ngoặc nhọn chạy nền rồi wait", srcs(f"{{ {M}; }} & {{ {T}; }} & wait") is None)
    check("bash -c bọc lệnh nền + wait", srcs(f"bash -c '{M} & {T} & wait'") is None)
    check("xargs -P xong rồi lệnh sau mới chạy: nguồn kéo SAU xargs vẫn là lần lượt", srcs(f"printf 'a\\nb\\n' | xargs -P 2 -I{{}} {M}; echo; {T}") == ["meta_ads", "tiktok_ads"])
    check("xargs -P: hai lần chạy cùng một puller song song, không có nguồn thứ hai → qua", srcs(f"printf 'a\\nb\\n' | xargs -P 2 -I{{}} {M}") is None)
    check("`A || B` là lối lùi, không phải kéo hai nguồn", srcs(f"{M} || {T}") is None)
    check("par_run: hai lệnh hai đối số", srcs(f"{A}par_run.py \"{M}\" \"{T}\"") is None)
    check("par_run: một đối số chứa chuỗi tuần tự → chặn", srcs(f"{A}par_run.py \"{M}; {T}\" \"{S}\"") == ["meta_ads", "tiktok_ads"])
    check("par_run có cờ --jobs", srcs(f"{A}par_run.py --jobs 2 \"{M}\" \"{T}\"") is None)
    check("PowerShell Start-Process (không -Wait) hai nguồn", srcs(f"Start-Process python -ArgumentList 'scripts\\meta_ads_pull.py --end x'; Start-Process python -ArgumentList 'scripts\\tiktok_ads_pull.py --end x'") is None)
    check("PowerShell Start-Process -Wait hai nguồn → chặn", srcs(f"Start-Process python -Wait -ArgumentList 'scripts\\meta_ads_pull.py --end x'; Start-Process python -Wait -ArgumentList 'scripts\\tiktok_ads_pull.py --end x'") == ["meta_ads", "tiktok_ads"])
    check("PowerShell Start-Job + Wait-Job", srcs(f"Start-Job {{ {M} }}; Start-Job {{ {T} }}; Wait-Job *") is None)
    check("cùng nguồn nhiều script (research voice)", srcs(f"{A}pull_reddit_posts.py --x; {A}research_voice_extract.py --x") is None)
    check("kéo + bước gộp (clean_paid_ads không phải puller)", srcs(f"{M} && {A}clean_paid_ads.py") is None)
    check("chỉ ĐỌC nội dung hai script (sed)", srcs("sed -n '1,50p' scripts/meta_ads_pull.py; sed -n '1,50p' scripts/tiktok_ads_pull.py") is None)
    check("grep trên hai script", srcs("grep -n extras scripts/meta_ads_pull.py scripts/tiktok_ads_pull.py") is None)
    check("tên script nằm trong chuỗi echo", srcs('echo "chạy meta_ads_pull.py rồi tiktok_ads_pull.py"') is None)
    check("heredoc ghi file bằng cat chứa hai nguồn (dữ liệu, không chạy)",
          srcs("cat > run.sh <<'EOF'\npython scripts/meta_ads_pull.py --end x &\npython scripts/tiktok_ads_pull.py --end x &\nwait\nEOF\nchmod +x run.sh") is None)
    check("nguồn nhẹ (tỷ giá) + một nguồn nặng", srcs(f"{A}fx_rate.py --date 2026-01-01; {M}") is None)
    check("Power BI endpoint (nhẹ) + Meta", srcs(f"{A}powerbi_api_pull.py --start a --end b; {M}") is None)
    check("cổng chuẩn refresh_data + một puller", srcs(f"{A}refresh_data.py --product XX; {M}") is None)
    check("python -c nhúng tên script (in ra, không chạy)", srcs("python -c \"print('meta_ads_pull.py tiktok_ads_pull.py')\"") is None)
    check("python -c: `1 << 3` không phải heredoc, lệnh sau vẫn được soi", srcs(f"python -c 'print(1 << 3)'; {M}; {T}") == ["meta_ads", "tiktok_ads"])
    check("một nguồn, hai lệnh", srcs(f"{M}; {A}meta_ads_pull.py --extras placement --end x") is None)
    check("họ Meta: kéo spine + video quảng cáo Meta", srcs(f"{M}; {A}meta_ad_videos_pull.py --end x") is None)
    check("lệnh không liên quan", srcs("git status && ls -la") is None)
    check("lệnh rỗng", srcs("") is None)
    # ── ca do reviewer độc lập tìm ra (08/11/2026): lọt + chặn oan ──
    P = "python scripts/"
    check("vòng sản phẩm có chữ 'for' trong echo (`echo \"Pulling Meta for $p\"`)", (prods(f"for p in P1 P2 P3; do echo \"=== Pulling Meta for $p ===\"; {P}meta_ads_pull.py --product $p --end x; done") or {}).get("products") == ["P1", "P2", "P3"])
    check("vòng sản phẩm có chữ 'done' trong echo", prods(f"for p in P1 P2; do {P}meta_ads_pull.py --product $p --end x; echo \"done $p\"; done") is not None)
    check("vòng sản phẩm có chú thích chứa 'for' trong thân", prods(f"for p in P1 P2 P3; do\n  # pull for each product\n  {P}refresh_data.py --product $p\ndone") is not None)
    check("`export PROJECT_CODE=…` đổi sản phẩm giữa hai lượt", prods(f"export PROJECT_CODE=P1; {M}; export PROJECT_CODE=P2; {M}") is not None)
    check("`export PROJECT_CODE=$p` trong vòng for", prods(f"for p in P1 P2 P3; do export PROJECT_CODE=$p; {M}; done") is not None)
    check("PowerShell `$env:PROJECT_CODE=…` đổi sản phẩm", prods(f"$env:PROJECT_CODE=\"P1\"; {P}meta_ads_pull.py --end x; $env:PROJECT_CODE=\"P2\"; {P}meta_ads_pull.py --end x") is not None)
    check("par_run trong vòng for qua sản phẩm (kéo từng sản phẩm một)", prods(f"for p in P1 P2 P3; do {P}par_run.py \"{P}meta_ads_pull.py --product $p --end x\" \"{P}tiktok_ads_pull.py --product $p --end x\"; done") is not None)
    check("hai đợt par_run nối tiếp = kéo lần lượt", srcs(f"{P}par_run.py \"{M}\" \"{T}\"; {P}par_run.py \"{G}\" \"{S}\"") is not None)
    check("for_each_product không `--products` = mặc định cả danh mục", prods(f"{P}for_each_product.py -- {M}") is not None)
    check("for_each_product `-j4` / `-j 4` → song song, qua", prods(f"{P}for_each_product.py --products active -j4 -- {M}") is None and prods(f"{P}for_each_product.py --products active -j 4 -- {M}") is None)
    check("for_each_product `--dry-run` chỉ in lệnh → qua", prods(f"{P}for_each_product.py --products active --dry-run -- {M}") is None)
    check("`A || echo x && B` — B chạy sau A", srcs(f"{M} || echo \"fail\" && {T}") == ["meta_ads", "tiktok_ads"])
    check("`cd x || exit 1 && A && B`", srcs(f"cd /tmp || exit 1 && {M} && {T}") == ["meta_ads", "tiktok_ads"])
    check("`/usr/bin/env python3 …` và `/usr/bin/time -l …`", srcs(f"/usr/bin/env python3 scripts/meta_ads_pull.py --end x; /usr/bin/time -l python scripts/tiktok_ads_pull.py --end x") == ["meta_ads", "tiktok_ads"])
    check("`env -u VAR python …`, `uv run python …`", srcs(f"env -u HTTPS_PROXY {M}; uv run {T}") == ["meta_ads", "tiktok_ads"])
    check("`python -m scripts.meta_ads_pull`", srcs("python -m scripts.meta_ads_pull --end x; python -m scripts.tiktok_ads_pull --end x") == ["meta_ads", "tiktok_ads"])
    check("biến giữ lệnh: `M=…; T=…; $M; $T` và `eval \"$M\"`", srcs(f"M=\"{M}\"; T=\"{T}\"; $M; $T") == ["meta_ads", "tiktok_ads"] and srcs(f"M=\"{M}\"; T=\"{T}\"; eval \"$M\"; eval \"$T\"") == ["meta_ads", "tiktok_ads"])
    check("biến giữ tên script: `S=scripts/x.py; python $S`", srcs("S=scripts/meta_ads_pull.py; python $S --end x; S=scripts/tiktok_ads_pull.py; python $S --end x") == ["meta_ads", "tiktok_ads"])
    check("`SRCS=\"a b\"; for s in $SRCS; do …${s}_pull.py`", srcs("SRCS=\"meta_ads tiktok_ads\"; for s in $SRCS; do python scripts/${s}_pull.py --product P1 --end x; done") == ["meta_ads", "tiktok_ads"])
    check("hàm gọi nhiều lần theo sản phẩm", prods(f"pull() {{ {P}meta_ads_pull.py --product \"$1\" --end x; }}; pull P1; pull P2; pull P3") is not None)
    check("hàm định nghĩa rồi gọi song song `f & g & wait` → qua", srcs(f"pull_meta() {{ {M}; }}\npull_tiktok() {{ {T}; }}\npull_meta & pull_tiktok & wait") is None)
    check("hàm định nghĩa mà KHÔNG gọi → qua", srcs(f"pull_meta() {{ {M}; }}\npull_tiktok() {{ {T}; }}") is None)
    check("`while read p; do … $p …; done` (danh sách không biết) → lần lượt qua sản phẩm", prods(f"while read p; do {P}meta_ads_pull.py --product $p --end x; done < products.txt") is not None)
    check("xargs -n1/-I{} (không -P) chạy tuần tự từng mục", prods(f"printf '%s\\n' P1 P2 P3 | xargs -n1 -I{{}} {P}meta_ads_pull.py --product {{}} --end x") is not None)
    check("vòng qua glob tên puller (`scripts/*_ads_pull.py`)", srcs("for f in scripts/*_ads_pull.py; do python \"$f\" --product P1 --end x; done") is not None)
    check("vòng qua brace (`scripts/{meta,tiktok}_ads_pull.py`)", srcs("for f in scripts/{meta,tiktok}_ads_pull.py; do python $f --product P1 --end x; done") == ["meta_ads", "tiktok_ads"])
    check("App Store + Google Play review là hai nguồn khác họ", srcs(f"{P}asc_reviews_export.py --product P1; {P}play_reviews_export.py --product P1") is not None)
    check("Power BI giao diện (me_totals + sales_pkg_mix) là nguồn NẶNG", srcs(f"{P}powerbi_sales_pkg_mix.py --product P1; {P}powerbi_me_totals.py --months 2026-10; {M}") is not None)
    check("python -c list-comprehension lặp refresh_data theo sản phẩm", prods("python3 -c \"import subprocess; [subprocess.run(['python','scripts/refresh_data.py','--product',p]) for p in ['P1','P2']]\"") is not None)
    check("PowerShell `foreach ($p in …) { … }`", prods("foreach ($p in \"P1\",\"P2\",\"P3\") { python scripts\\meta_ads_pull.py --product $p --end x }") is not None)
    check("PowerShell `\"A\",\"B\" | ForEach-Object { … $_ … }`", prods("\"P1\",\"P2\" | ForEach-Object { python scripts\\meta_ads_pull.py --product $_ --end x }") is not None)
    check("`powershell -Command \"A; B\"` và `cmd /c \"A & B\"` (`&` của cmd là tuần tự)",
          srcs("powershell -NoProfile -Command \"python scripts\\meta_ads_pull.py --end x; python scripts\\tiktok_ads_pull.py --end x\"") is not None
          and srcs("cmd /c \"python scripts\\meta_ads_pull.py --end x & python scripts\\tiktok_ads_pull.py --end x\"") is not None)
    check("PowerShell Start-Process -Wait với mảng `@('…')`", srcs("Start-Process -Wait python -ArgumentList @('scripts\\meta_ads_pull.py','--end','x'); Start-Process -Wait python -ArgumentList @('scripts\\tiktok_ads_pull.py','--end','x')") is not None)
    check("`if ! A; then B; fi` là lối lùi", srcs(f"if ! {P}asc_pull.py --end x; then {P}play_gcs_pull.py --end x; fi") is None)
    check("`if … then A else B fi` chọn một nguồn", srcs(f"if [ \"$SRC\" = meta ]; then {M}; else {T}; fi") is None)
    check("`--version` của hai nguồn", srcs(f"{M} --version; {T} --version") is None)
    check("commit heredoc chuẩn có dấu huyền quanh tên script → qua", srcs("git commit -m \"$(cat <<'EOF'\nfix(pull): `meta_ads_pull.py` và `tiktok_ads_pull.py` chạy song song\nEOF\n)\"") is None)
    check("`gh pr create --body \"$(cat <<'EOF' …` có dấu huyền", srcs("gh pr create --title t --body \"$(cat <<'EOF'\nGộp `asa_pull.py` với `google_ads_pull.py`\nEOF\n)\"") is None)
    check("commit nháy đơn có dấu huyền / $(…) là chữ thường", srcs("git commit -m 'docs: chạy `python scripts/meta_ads_pull.py --end x` rồi `python scripts/tiktok_ads_pull.py --end x`'") is None
          and srcs("echo 'chạy $(python scripts/meta_ads_pull.py --end x) rồi $(python scripts/tiktok_ads_pull.py --end x)'") is None)
    check("heredoc trong `$(` nhưng lệnh THẬT sau đó vẫn bị soi", srcs(f"X=\"$(cat <<'EOF'\nghi chú\nEOF\n)\"; {M}; {T}") == ["meta_ads", "tiktok_ads"])
    check("python hai Popen rồi wait = song song thật", srcs("python3 - <<'EOF'\nimport subprocess\na=subprocess.Popen(['python','scripts/meta_ads_pull.py'])\nb=subprocess.Popen(['python','scripts/tiktok_ads_pull.py'])\na.wait();b.wait()\nEOF") is None)
    check("python nhắc tên script ở `git log`/`py_compile`/`ls` (không chạy puller) → qua",
          srcs("python3 - <<'EOF'\nimport subprocess\nfor f in ['scripts/meta_ads_pull.py','scripts/tiktok_ads_pull.py']:\n    print(subprocess.check_output(['git','log','-1','--',f]).decode())\nEOF") is None
          and srcs("python3 -c \"import subprocess; subprocess.run(['python3','-m','py_compile','scripts/meta_ads_pull.py','scripts/tiktok_ads_pull.py'])\"") is None
          and srcs("python3 -c \"import os; os.system('ls -la scripts/meta_ads_pull.py scripts/tiktok_ads_pull.py')\"") is None)
    check("python sửa tài liệu có chuỗi tên script rồi `git diff` → qua", srcs("python3 - <<'EOF'\nimport subprocess\nt=open('a.md').read().replace('meta_ads_pull.py','meta_ads_pull.py (song song)').replace('tiktok_ads_pull.py','tiktok_ads_pull.py (song song)')\nopen('a.md','w').write(t)\nsubprocess.run(['git','diff','--stat'])\nEOF") is None)
    check("vòng bị chú thích + một lệnh thật → qua", srcs(f"# cách cũ: for s in meta_ads tiktok_ads; do python scripts/${{s}}_pull.py --end x; done\n{M}") is None)
    with tempfile.TemporaryDirectory() as d2:
        Path(d2, "pull_all").write_text(f"{M}\n{T}\n", encoding="utf-8")
        Path(d2, "pull_all.sh").write_text(f"{M}\n{T}\n", encoding="utf-8")
        Path(d2, "runner.py").write_text(f"import subprocess\nsubprocess.run('{M}', shell=True)\nsubprocess.run('{T}', shell=True)\n", encoding="utf-8")
        check("`bash pull_all` (không đuôi .sh)", srcs("bash pull_all", cwd=d2) is not None)
        check("`python3 -u runner.py` (cờ trước tên file)", srcs("python3 -u runner.py", cwd=d2) is not None)
        check("`bash x.sh --dry-run` → cờ chỉ-soi truyền cho script → qua", srcs("bash pull_all.sh --dry-run", cwd=d2) is None)
    check("ghi script bằng heredoc rồi chạy NGAY trong cùng lệnh", srcs(f"cat > /tmp/zz_pull_all.sh <<'EOF'\n{M}\n{T}\nEOF\nbash /tmp/zz_pull_all.sh") is not None)
    check("`printf … > file && bash file` trong cùng lệnh", srcs(f"printf \"{M}\\n{T}\\n\" > /tmp/zz_pull_y.sh && bash /tmp/zz_pull_y.sh") is not None)
    check("`cat <<EOF | bash` và `echo \"A; B\" | bash`", srcs(f"cat <<'EOF' | bash\n{M}\n{T}\nEOF") is not None and srcs(f"echo \"{M}; {T}\" | bash") is not None)
    check("ghi file chạy song song rồi chạy file → qua", srcs(f"cat > /tmp/zz_ok.sh <<'EOF'\n{M} &\n{T} &\nwait\nEOF\nbash /tmp/zz_ok.sh") is None)
    # ── độ bền ──
    t0 = time.monotonic()
    nasty = ("(" * 3000) + "a; " * 20000
    r1 = evaluate(f"{M}; " + nasty + T, cfg)
    check("hình dạng độc (hàng nghìn `(`, 60 KB `a;`) chạy < 3 giây", time.monotonic() - t0 < 3.0, f"({time.monotonic() - t0:.1f}s)")
    t0 = time.monotonic()
    evaluate(("a & " * 30000) + M + "; " + T, cfg)
    check("hàng chục nghìn `&` chạy < 3 giây", time.monotonic() - t0 < 3.0, f"({time.monotonic() - t0:.1f}s)")
    t0 = time.monotonic()
    evaluate(("echo << " * 20000) + M + "; " + T, cfg)
    check("20.000 toán tử `<<` trên một dòng chạy < 3 giây (không bậc hai)", time.monotonic() - t0 < 3.0, f"({time.monotonic() - t0:.1f}s)")
    t0 = time.monotonic()
    evaluate(("for i in a b; do " * 400) + M + ("; done" * 400) + "; " + T, cfg)
    check("400 vòng for lồng nhau chạy < 3 giây", time.monotonic() - t0 < 3.0, f"({time.monotonic() - t0:.1f}s)")
    check("lệnh dài quá ngưỡng → bỏ qua (fail-open)", evaluate(f"{M}; {T}; " + "x" * (MAX_COMMAND_CHARS + 1), cfg) is None)
    bare = {"pullers": cfg.get("pullers", [])}
    check("thiếu khối sequential_guard → dùng mặc định, vẫn chặn đúng", (evaluate(f"{M}; {T}", bare) or {}).get("sources") == ["meta_ads", "tiktok_ads"])
    check("thiếu khối: nguồn nhẹ mặc định vẫn nhẹ (không siết hơn)", evaluate(f"{A}fx_rate.py --date x; {M}", bare) is None)
    broken = {"pullers": cfg.get("pullers", []), "sequential_guard": {"light_sources": "fx", "families": ["x"], "parallel_markers": ["(["]}}
    check("khối cấu hình sai kiểu / regex hỏng → không ném lỗi, vẫn chặn đúng", (evaluate(f"{M}; {T}", broken) or {}).get("sources") == ["meta_ads", "tiktok_ads"])
    # ── main(): vào/ra ──
    def run_main(payload) -> str:
        saved = sys.stdin
        sys.stdin = io.StringIO(payload if isinstance(payload, str) else json.dumps(payload))
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = main()
        finally:
            sys.stdin = saved
        return buf.getvalue() if rc == 0 else f"rc={rc}"

    out = run_main({"tool_name": "Bash", "tool_input": {"command": f"{M}; {T}"}})
    pay = json.loads(out) if out.strip().startswith("{") else {}
    reason = (pay.get("hookSpecificOutput") or {}).get("permissionDecisionReason", "")
    check("main(): chặn bằng deny kèm lối ra", (pay.get("hookSpecificOutput") or {}).get("permissionDecision") == "deny"
          and "extractor_dispatch.py" in reason and "refresh_data.py" in reason and "par_run.py" in reason)
    check("main(): lời chặn nêu đúng các nguồn", "meta_ads, tiktok_ads" in reason)
    check("main(): tool khác → im", run_main({"tool_name": "Read", "tool_input": {"file_path": "x"}}) == "")
    check("main(): rác → im (fail-open)", run_main("không phải json") == "")
    check("main(): PowerShell cũng bị soi", "deny" in run_main({"tool_name": "PowerShell", "tool_input": {"command": f"{M}; {S}"}}))
    sub = json.loads(run_main({"tool_name": "Bash", "agent_id": "a1b2", "transcript_path": "/không/có", "tool_input": {"command": f"{M}; {T}"}}))
    sub_reason = sub["hookSpecificOutput"]["permissionDecisionReason"]
    check("main(): agent con (nhận qua agent_id) KHÔNG được khuyên fan-out bằng Agent", "extractor_dispatch" not in sub_reason and "par_run" in sub_reason)
    pr = json.loads(run_main({"tool_name": "Bash", "tool_input": {"command": f"{A}for_each_product.py --products active -- {M}"}}))
    check("main(): lời chặn đa sản phẩm nêu --jobs", "--jobs" in pr["hookSpecificOutput"]["permissionDecisionReason"])
    # ── cấu hình ──
    check("config có khối sequential_guard", isinstance(cfg.get("sequential_guard"), dict))
    check("fx và Power BI endpoint khai là nguồn nhẹ", {"fx", "busmetrics", "product_perf"} <= set((cfg.get("sequential_guard") or {}).get("light_sources") or []))
    check("mọi puller phụ khai trong sequential_guard.extra_pullers có file thật",
          all((ROOT / "scripts" / str(p.get("script"))).exists() for p in (cfg.get("sequential_guard") or {}).get("extra_pullers") or []))

    print(f"sequential_pull_guard selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    sys.exit(main())
