#!/usr/bin/env python3
"""Claude Code PreToolUse hook — chặn CỨNG mọi đường GHI lên Apple Ads (Apple Search Ads) ngoài writer.

Chính sách (plan ASA Autopilot, chủ sở hữu chốt 06/11/2026 — docs/asa-autopilot.md): đường ghi DUY NHẤT là `scripts/asa_update.py`.
  · executor Autopilot ghi bằng `--action-id AS-…` + giấy phép HMAC — chạy trên RUNNER, ngoài phiên Claude,
    nên hook này (chỉ sống trong phiên Claude) TỪ CHỐI mọi `--apply` kèm `--action-id`;
  · phiên Claude chỉ chuyển lệnh tay của người ở chính lượt đó: `--apply` qua hook khi kèm ĐỦ
    `--product`, `--reason` và `--manual-order <handle>` — writer còn kiểm tiếp.

Hook soi BỐN loại sự kiện (cùng một `main()`; `hook_dispatch.py` gọi ở chuỗi bash + write + codex):
  · Bash / PowerShell — lệnh shell (soi trên bản gốc, bản bỏ nháy/escape và bản ghép chuỗi):
      (a) gọi API ghi Apple Ads: host api.searchads.apple.com | api.ads.apple.com kèm PUT/DELETE/PATCH,
          hoặc POST tới đường ghi (v5 …/targetingkeywords/bulk, …/negativekeywords(/delete)?/bulk; v1
          /keywords|/negative-keywords + /bulk-create|update|delete; tạo campaign/ad group/ad/keyword/negative).
          POST ĐỌC (/reports…, /custom-reports, …/find, …/query, change-history) và GET không bị chặn.
          Đường XOÁ hàng loạt (DELETE_PATH_RX) bị chặn KỂ CẢ không có host, ở lệnh, file (cả tài liệu, file giả)
          và prompt Codex — máy không bao giờ xoá (chủ sở hữu chốt 11/11/2026, SPEC v3 F5);
      (b) `asa_update.py --apply` (kể cả viết tắt --ap/--app/--appl, --apply=1, glob che tên, tách nháy)
          thiếu --product / --reason / --manual-order; `--apply --action-id` (đường runner) ⇒ chặn;
      (c) `asa_autopilot/run.py` execute | poll | rollback | resume (execute --fake = chạy khô với client giả ⇒
          cho qua). CÀI ĐẶT MÁY (14/11/2026, D8 — không ghi quảng cáo) được qua: `install [--yes]`, `uninstall
          [--yes]`, `autopilot_core/claims.py status|claim|release|heartbeat`, `machine.py show|set`,
          `autoupdate.py --check|--apply|--health`, `claims.py stop --reason`; `install --takeover` / `claims.py
          takeover` chỉ qua khi kèm `--reason`
          (đồng bộ google_ads_write_guard);
      (d) nhắc thư mục khoá runner của asa-autopilot; ghi/xoá sổ máy Audited/asa-autopilot bằng shell;
      (e) code nội tuyến (python -c, heredoc, pipe vào interpreter, ghi ra file) nạp asa_update /
          asa_autopilot.executor; SOI LÚC CHẠY: interpreter chạy file có sẵn → đọc file, áp luật nội dung;
  · Write / Edit / MultiEdit / NotebookEdit — file CODE chứa host + đường ghi/PUT/POST tạo (ngoài writer),
    file nạp writer rồi gọi hàm ghi, file gọi writer kèm --apply, file gọi run.py bước ghi; mọi lượt ghi
    vào sổ máy (ledger | writer_log) hoặc thư mục khoá runner. Edit soi NỘI DUNG SAU KHI SỬA.
  · mcp__codex__* — (f) prompt giao Codex đòi chạy các thứ trên.

Fail-CLOSED có điều kiện: guard ném lỗi mà bản tin khớp DANGER_PATTERN ⇒ DENY; ngoài ra fail-open.
Mọi lý do chặn là CHẶN CHÍNH SÁCH — không đổi cú pháp, không viết script khác, không giao Codex để đi vòng.

Giới hạn đã biết: hook soi CHỮ của lệnh/file; code đủ khéo (URL ghép qua nhiều biến ở xa lời gọi POST,
getattr, mã hoá nhiều tầng) vẫn có thể lọt → lớp chặn thật là chìa API Read Only ngoài runner + giấy phép
HMAC trong chính hàm ghi của writer.

Tự kiểm: python scripts/asa_write_guard.py --selftest
"""
from __future__ import annotations

import io
import json
import os
import posixpath
import re
import shlex
import sys
from pathlib import Path

if sys.platform == "win32":
    for _s in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

ROOT = Path(__file__).resolve().parent.parent

# Dấu hiệu nguy hiểm: guard (hoặc dispatcher) hỏng mà bản tin khớp → DENY. hook_dispatch.py giữ một bản
# y hệt trong bảng CRITICAL_GATES (không import được guard khi guard hỏng) — selftest của dispatcher so khớp.
DANGER_PATTERN = (r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])|api\.(?:searchads|ads)\.apple\.com"
                  r"|asa[_-]update|asa[_-]autopilot|\.secrets")
_FAILCLOSE = re.compile(DANGER_PATTERN, re.IGNORECASE)

# Tên thư mục khoá ghép bằng nối chuỗi (không viết liền trong file).
_SEC = r"\.sec" + r"rets"
_ASA_DIR = "asa-" + "autopilot"

# ───────────────────────── (a) API ghi Apple Ads ─────────────────────────
HOST = re.compile(r"api\.(?:searchads|ads)\.apple\.com", re.IGNORECASE)
URL_RX = re.compile(r"api\.(?:searchads|ads)\.apple\.com(/[^\s'\"<>`)\]]*)?", re.IGNORECASE)
# Ngữ cảnh ASA khi file không chứa host: nạp client đọc của repo (asa_pull…) hoặc scope token ASA.
ASA_CLIENT_CTX = re.compile(
    r"\b(?:from|import)\s+(?:scripts\.)?asa_(?!autopilot\b|update\b|write_guard\b)\w+|\bAppleAdsClient\b|searchadsorg",
    re.IGNORECASE)
# Đường ghi hàng loạt — chỉ có ở thao tác ghi (tạo/sửa/xoá từ khoá, từ khoá phủ định). v5: …/bulk, …/delete/bulk;
# v1 (Ads Platform API, SPEC v3 F5): /keywords/bulk-create|bulk-update|bulk-delete, /negative-keywords/bulk-…
BULK_RX = re.compile(r"/(?:targetingkeywords|negativekeywords)(?:/delete)?/bulk(?![\w-])"
                     r"|/(?:keywords|negative-keywords)/bulk-(?:create|update|delet[e])(?![\w-])", re.IGNORECASE)
# Tập hợp mà POST vào = TẠO thực thể (camp / ad group / ad / creative / từ khoá / phủ định / budget order) — v5 lồng
# (targetingkeywords, negativekeywords) và v1 phẳng (keywords, negative-keywords)
# Tập hợp phẳng của v1 chỉ tính ở gốc đường dẫn (ngay sau /v1 hoặc đứng đầu chuỗi) — "/recommendations/keywords" (đọc
# gợi ý từ khoá của asa_pull.py) không phải tập hợp tạo.
_V1_COLL = r"(?:(?<=/v1)|(?<![\w.-]))/(?:keywords|negative-keywords)"
CREATE_LIT = re.compile(
    r"(?:/(?:campaigns|adgroups|ads|creatives|budgetorders|targetingkeywords|negativekeywords)|" + _V1_COLL + r")/?"
    r"(?=['\"`\s?)\]},;]|$)")
CREATE_END = re.compile(
    r"(?:/(?:campaigns|adgroups|ads|creatives|budgetorders|targetingkeywords|negativekeywords)|" + _V1_COLL + r")/?$")
# Đường XOÁ hàng loạt của Apple Ads (v5 …/delete/bulk, v1 …/bulk-delete) — CHẶN kể cả khi không có host (SPEC v3 F5):
# máy không bao giờ xoá; chỉ writer (chứa hằng số chặn) và guard được nhắc. Viết bằng lớp ký tự để file này không tự khớp.
DELETE_PATH_RX = re.compile(r"/delet[e]/bul[k](?![\w-])|/bulk-delet[e](?![\w-])", re.IGNORECASE)
# Đường ĐỌC (kể cả POST đọc): báo cáo, tìm/lọc, lịch sử thay đổi, quyền, hồ sơ
READ_PATH = re.compile(r"/(?:reports|custom-reports)(?:/|$|\b)|/(?:find|query)/?$|change-?history"
                       r"|/acls/?$|/me/?$", re.IGNORECASE)
READ_TOKEN = re.compile(r"/(?:reports|custom-reports)\b|/(?:find|query)\b|change-?history", re.IGNORECASE)
WRITE_METHOD = re.compile(
    r"(?:-X|--request)[\s=]*['\"]?(?:PUT|DELETE|PATCH)\b"
    r"|-Method\s+['\"]?(?:Put|Delete|Patch)\b"
    r"|--method[\s=]*['\"]?(?:PUT|DELETE|PATCH)\b"
    r"|\b(?:http|https|xh|xhs)\s+(?:PUT|DELETE|PATCH)\b"
    r"|\.(?:put|delete|patch)\s*\("
    r"|\bmethod\s*['\"]?\s*[=:]\s*['\"](?:PUT|DELETE|PATCH)['\"]"
    r"|\brequest\w*\s*\(\s*['\"](?:PUT|DELETE|PATCH)['\"]"
    r"|(?-i:['\"](?:PUT|DELETE|PATCH)['\"])",
    re.IGNORECASE)
POST_SIG = re.compile(
    r"(?:-X|--request)[\s=]*['\"]?POST\b"
    r"|-Method\s+['\"]?Post\b"
    r"|--method[\s=]*['\"]?POST\b|(?<![\w-])--(?:post|body)-(?:data|file)(?![\w-])"
    r"|(?<![\w-])(?:-d|--data(?:-raw|-binary|-urlencode)?|--json|-F|--form|-Body|-InFile)(?![\w-])"
    r"|\b(?:http|https|xh|xhs)\s+POST\b"
    r"|\.post\s*\("
    r"|\bmethod\s*['\"]?\s*[=:]\s*['\"]POST['\"]"
    r"|\brequest\w*\s*\(\s*['\"]POST['\"]"
    r"|(?-i:['\"]POST['\"])",
    re.IGNORECASE)

# ───────────────────────── (b) writer + --apply ─────────────────────────
UPDATE_REF = re.compile(
    r"asa_update\b|asa[\w.]*[*?\[]|[*?\[][\w.*?\[\]]*_update\.py\b|-m\s+(?:scripts\.)?asa_update\b",
    re.IGNORECASE)
APPLY_FLAG = re.compile(r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])", re.IGNORECASE)
_SEP = r"['\"]?(?:\s*,\s*|\s+|=)['\"]?"
REQ_PRODUCT = re.compile(r"(?:--product|-P)" + _SEP + r"[A-Za-z0-9][\w-]*|(?<![\w-])-P[A-Z0-9]\w*")
REQ_REASON = re.compile(r"--reason" + _SEP + r"[^\s'\"-][^\s'\"]*")
REQ_MANUAL = re.compile(r"--manual-order" + _SEP + r"[A-Za-z0-9][\w.:@-]*")
ACTION_ID = re.compile(r"(?<![\w-])--act(?:i(?:o(?:n(?:-(?:i(?:d)?)?)?)?)?)?(?![\w-])", re.IGNORECASE)

# ───────────────────────── (c) run.py của Autopilot ─────────────────────────
RUN_REF_TEXT = re.compile(
    r"asa_autopilot[\\/]+(?:\.[\\/]+)*run\.py\b|(?:scripts\.)?asa_autopilot\.run\b", re.IGNORECASE)
RUN_WRITE_SUBS = {"execute", "poll", "rollback", "resume"}
# install / uninstall (D8, 14/11/2026): cài / gỡ LỊCH trên máy + xin / nhả khoá sản phẩm — không ghi quảng cáo
RUN_SAFE_SUBS = {"preflight", "pull", "plan", "watch", "reconcile", "kill", "status", "report",
                 "replay", "selftest", "help", "list", "show", "install", "uninstall", "export"}
RUN_WRITE_WORD = re.compile(r"(?:^|[\s'\"=,\[(])(execute|poll|rollback|resume)(?=$|[\s'\",\])])",
                            re.IGNORECASE)
TAKEOVER_FLAG = re.compile(r"(?<![\w-])--takeover(?![\w-])", re.IGNORECASE)
REASON_FLAG = re.compile(r"(?<![\w-])--reason(?:=\S|\s+['\"]?[^\s'\"-])", re.IGNORECASE)
# ───────────────────────── sổ khoá chung (D2) ─────────────────────────
CLAIMS_REF = re.compile(r"autopilot_core[\\/]+claims\.py\b|(?:scripts\.)?autopilot_core\.claims\b", re.IGNORECASE)
CLAIMS_TAKEOVER = re.compile(r"(?:^|\s)['\"]?takeover['\"]?(?=$|\s)", re.IGNORECASE)
FAKE_FLAG = re.compile(r"(?<![\w-])--fake(?![\w-])")
# Nạp run.py dạng gói (from asa_autopilot import run / import asa_autopilot.run / import_module) …
PKG_RUN_IMPORT = re.compile(
    r"\bfrom\s+(?:scripts\.)?asa_autopilot\s+import\s+[^\n;]*\brun\b|\bimport\s+(?:scripts\.)?asa_autopilot\.run\b"
    r"|\bfrom\s+(?:scripts\.)?asa_autopilot\.run\s+import\b"
    r"|(?:__import__|import_module)\s*\(\s*['\"](?:scripts\.)?asa_autopilot\.run", re.IGNORECASE)
# … rồi gọi hàm bước ghi của nó (lượt trọn vòng, ghi, đọc lệnh thư, hoàn)
PKG_RUN_CALL = re.compile(r"\b(?:cycle|execute_run|process_commands|cmd_revert)\s*\(", re.IGNORECASE)
YES_FLAG = re.compile(r"(?<![\w-])(?:--y(?:es?)?|-y)(?![\w-])", re.IGNORECASE)

# ───────────────────────── (d) thư mục khoá + sổ máy ─────────────────────────
SECRET_REF = re.compile(_SEC + r"[\s\\/,+'\"]*(?:asa[-_]?autopilot|[^\s\\/'\",;|&()]*[*?\[{$%])",
                        re.IGNORECASE)
SECRET_BARE = re.compile(r"(?<![\\\w])" + _SEC + r"[\\/]*['\"]?(?=[\s;|&),]|$)", re.IGNORECASE)
SECRET_PKG = re.compile(r"asa[-_]?autopilot", re.IGNORECASE)
SECRET_WALK = re.compile(
    r"(?<![\w-])(?:-[a-z]*r[a-z]*|--recursive|find|rg|tar|zip|7z|compress-archive|"
    r"robocopy|xcopy|copy-item|cpi|cp|rsync|scp)(?![\w-])|os\.walk|rglob|\bglob\b|listdir|"
    r"scandir|iterdir", re.IGNORECASE)
LEDGER_REF = re.compile(
    r"audited['\"]?(?:[\\/]+|\s*,\s*|\s+)['\"]?" + _ASA_DIR + r"|audited_dir\s*\(\s*['\"]" + _ASA_DIR,
    re.IGNORECASE)
LEDGER_REDIRECT = re.compile(r">>?\s*['\"]?[^\s'\"]*audited[\\/]+" + _ASA_DIR, re.IGNORECASE)
LEDGER_FN = re.compile(r"\b(?:ledger_dir|writer_log_dir)\s*\(", re.IGNORECASE)

# ───────────────────────── (e) code nội tuyến ─────────────────────────
WRITER_IMPORT = [re.compile(p, re.IGNORECASE) for p in (
    r"\bimport\s+(?:scripts\.)?asa_update\b",
    r"\bfrom\s+(?:scripts\.)?asa_update\s+import\b",
    r"\bfrom\s+scripts\s+import\s+[^\n;]*\basa_update\b",
    r"(?:__import__|import_module)\s*\(\s*['\"]?\s*(?:scripts\.)?asa_update",
    r"(?:run_path|run_module|spec_from_file_location|SourceFileLoader|load_source)\s*\([^)]*asa_update",
    r"\bexec\s*\(\s*(?:compile\s*\(\s*)?open\s*\([^)]*asa_update",
)]
EXECUTOR_IMPORT = [re.compile(p, re.IGNORECASE) for p in (
    r"asa_autopilot\s*\.\s*executor\b",
    r"\bfrom\s+(?:scripts\.)?asa_autopilot\s+import\s+[^\n;]*\bexecutor\b",
    r"(?:__import__|import_module)\s*\(\s*['\"]?\s*(?:scripts\.)?asa_autopilot",
)]
INLINE_SIGNALS = WRITER_IMPORT + EXECUTOR_IMPORT
PKG_IMPORT = re.compile(r"\b(?:from|import)\s+(?:scripts\.)?asa_autopilot\b", re.IGNORECASE)
PKG_WRITE_WORD = re.compile(r"\b(?:executor|execute|poll|rollback|resume|cycle|execute_run|"
                            r"process_commands|cmd_revert)\b", re.IGNORECASE)
WRITER_CALL = re.compile(r"(?<![.\w])write\s*\(|\basa_update\s*\.\s*(?:write|main)\s*\(|"
                         r"\bHttpAsaClient\s*\(|\bWriteRequest\s*\(", re.IGNORECASE)
EXECUTOR_CALL = re.compile(r"\bexecute\s*\(", re.IGNORECASE)
INLINE_RUNNER = re.compile(r"run_path|run_module|subprocess|os\.system|popen|\bexec|spawn|"
                           r"\bargv\b|__main__|\bimport\b|start-process|invoke-expression|\biex\b",
                           re.IGNORECASE)
INLINE_DECODE = re.compile(r"b64decode|frombase64string|codecs\.decode|bytes\.fromhex|"
                           r"\bzlib\b|marshal\.loads", re.IGNORECASE)
INLINE_EVAL = re.compile(r"\b(?:exec|eval|iex|invoke-expression|compile)\b", re.IGNORECASE)

# Lệnh chỉ đọc — đoạn lệnh do chúng chạy (không redirect, không thay thế lệnh) được miễn soi theo đoạn
READONLY = {"grep", "egrep", "fgrep", "rg", "findstr", "select-string", "sls", "wc", "ls",
            "dir", "head", "tail", "cat", "type", "get-content", "gc", "less", "more", "echo",
            "printf", "write-output", "write-host", "test-path", "get-childitem", "gci"}
GIT_RISKY_SUB = {"rebase", "bisect", "submodule", "filter-branch", "filter-repo", "difftool",
                 "mergetool", "daemon", "clean", "-c", "--exec-path", "--config-env"}
INTERP_PREFIX = ("python", "py", "pythonw", "bash", "sh", "zsh", "dash", "ksh", "pwsh",
                 "powershell", "iex", "invoke-expression", "node", "deno", "bun", "cmd", "xargs",
                 "perl", "ruby", "env", "source", "uv", "codex", "npx", "pnpm", "bunx", "eval",
                 "nohup", "start-process", "start")
REAL_INTERP = ("python", "py", "pythonw", "bash", "sh", "zsh", "dash", "ksh", "pwsh",
               "powershell", "node", "deno", "bun", "perl", "ruby", "source", ".")
RUNNER_WRAP = {"uv", "poetry", "pipenv", "pdm", "hatch", "rye", "npm", "pnpm", "yarn"}
INLINE_CODE_FLAGS = {"-c", "-", "-command", "-encodedcommand", "-enc", "-ec", "-e", "/c", "/k",
                     "--eval", "-p", "--print"}
LEDGER_WRITE_PROGS = {"rm", "rmdir", "mv", "tee", "truncate", "shred", "remove-item", "ri",
                      "del", "erase", "rd", "set-content", "sc", "add-content", "ac", "out-file",
                      "clear-content", "clc", "move-item", "mi", "new-item", "ni",
                      "rename-item", "ren", "rni", "find", "unlink", "touch"}
LEDGER_COPY_PROGS = {"cp", "copy", "copy-item", "cpi", "rsync", "robocopy", "xcopy"}
CD_PROGS = {"cd", "pushd", "set-location", "sl", "chdir", "push-location"}

WRITER_REL = "scripts/asa_update.py"
EXECUTOR_REL = "scripts/asa_autopilot/executor.py"
GUARD_REL = "scripts/asa_write_guard.py"
# Dispatcher hook: chứa bản sao DANGER_PATTERN + ca selftest dựng chuỗi lệnh ghi — cùng vai trò với guard
DISPATCH_REL = "scripts/hook_dispatch.py"
PKG = "scripts/asa_autopilot/"
# File giả lập / selftest trong gói: được chứa chuỗi API mẫu (không gọi mạng)
PKG_FAKE = re.compile(r"^scripts/asa_autopilot/(?:_selftests/|fake[^/]*\.py$|[^/]*selftest[^/]*\.py$)",
                      re.IGNORECASE)
TEST_FILE = re.compile(r"(?:^|/)(?:test_[^/]*|[^/]*_test|selftest[^/]*)\.py$|(?:^|/)tests?/",
                       re.IGNORECASE)
DOC_EXT = {".md", ".markdown", ".txt", ".rst", ".html", ".htm", ".csv", ".tsv", ".json",
           ".jsonl", ".log", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".svg", ".xml"}
PROTECTED_PATHS = [
    (re.compile(r"(?:^|/)(?:products/[^/]+|portfolio)/audited/" + _ASA_DIR
                + r"/(?:ledger|writer_log)(?:/|$)", re.IGNORECASE),
     "sổ máy ASA Autopilot (ledger / writer_log — chỉ runner ghi thêm, có chuỗi băm HMAC)"),
    (re.compile(r"(?:^|/)" + _SEC + "/" + _ASA_DIR + r"(?:/|$)", re.IGNORECASE),
     "thư mục khoá runner của ASA Autopilot"),
]
MAX_INSPECT = 3_000_000

# ───────────────────────── lý do chặn ─────────────────────────
_POLICY = " Đây là CHẶN CHÍNH SÁCH, không đi vòng (không đổi cú pháp, không viết script khác, không giao Codex)."
_FOOT = ("\n• Kéo data ASA: asa_pull.py / asa_portfolio_pull.py / asa_change_history_pull.py (đọc) — không bị chặn."
         "\n• Đổi bid / ngân sách / trạng thái theo lệnh tay của người ở chính lượt này: scripts/asa_update.py "
         "(mặc định chạy thử; ghi thật cần --apply + --product + --reason + --manual-order <handle>).")
R_API = ("⛔ GHI Apple Ads bị CHẶN: lệnh/file gọi API ghi (PUT/DELETE/PATCH hoặc POST tạo/sửa thực thể) tới "
         "máy chủ Apple Ads ngoài writer scripts/asa_update.py." + _POLICY + _FOOT)
R_APPLY = ("⛔ `asa_update.py --apply` bị CHẶN: thiếu {missing}. Ghi thật từ phiên Claude chỉ là lệnh tay của "
           "người ở chính lượt này: kèm --product <MÃ>, --reason \"…\" và --manual-order <handle>."
           + _POLICY)
R_APPLY_ACTION = ("⛔ `asa_update.py --apply --action-id …` bị CHẶN trong phiên Claude: action-id là đường của "
                  "executor Autopilot chạy trên runner (ngoài phiên)." + _POLICY)
R_APPLY_SPLIT = ("⛔ Lệnh nhắc writer ASA và `--apply` ở hai chỗ khác nhau (tên writer/cờ trong biến, chép "
                 "writer ra file khác…) bị CHẶN." + _POLICY)
R_RUN = ("⛔ `asa_autopilot run.py {sub}` bị CHẶN từ phiên Claude: bước ghi/hoàn/đọc lệnh của Autopilot chỉ "
         "chạy theo lịch trên máy GIỮ khoá sản phẩm (ngoài phiên Claude). Phiên Claude được chạy preflight/pull/plan/"
         "report/status/replay/kill, `install`/`uninstall` (cài/gỡ lịch máy — takeover phải kèm --reason) và "
         "`execute --fake` (client giả)." + _POLICY)
R_TAKEOVER = ("⛔ Nhận lại khoá sản phẩm của máy khác (takeover) bị CHẶN khi thiếu `--reason \"…\"`: lý do ghi vào sổ "
              "khoá chung để máy kia / người vận hành biết vì sao." + _POLICY)
R_SECRET = ("⛔ Lệnh nhắc thư mục khoá runner của ASA Autopilot (hoặc quét/glob thư mục khoá) bị CHẶN: khoá "
            "ký giấy phép ghi chỉ dành cho runner, phiên Claude không đọc/ghi/liệt kê." + _POLICY)
R_INLINE = ("⛔ Code nội tuyến nạp writer ASA / executor Autopilot, chạy `--apply` hay giải mã rồi thực thi "
            "bị CHẶN (lỗ `python -c` / heredoc / pipe / ghi ra file)." + _POLICY)
R_LEDGER = ("⛔ Ghi/xoá/di chuyển sổ máy ASA Autopilot bằng shell bị CHẶN: sổ chỉ do runner ghi thêm (chuỗi "
            "băm HMAC). Đọc thì được." + _POLICY)
R_GITCLEAN = ("⛔ `git clean -x/-X` bị CHẶN: xoá cả file gitignore, gồm sổ máy ASA Autopilot." + _POLICY)
R_CODEX = ("⛔ Giao Codex việc ghi Apple Ads / `asa_update.py --apply` / bước ghi Autopilot / thư mục khoá bị "
           "CHẶN: Codex chạy ngoài hook." + _POLICY)
R_EXEC_FILE = "⛔ Chạy file {path} bị CHẶN: {why}" + _POLICY
R_WRITE_API = ("⛔ Ghi file CODE gọi API ghi Apple Ads bị CHẶN ({path}): chỉ scripts/asa_update.py được gọi "
               "PUT/DELETE/POST tạo." + _POLICY)
R_WRITE_IMPORT = ("⛔ Ghi file nạp writer ASA / executor Autopilot rồi gọi hàm ghi bị CHẶN ({path}): chỉ gói "
                  "scripts/asa_autopilot/ được gọi writer." + _POLICY)
R_WRITE_APPLY = "⛔ Ghi file CODE gọi `asa_update.py --apply` bị CHẶN ({path})." + _POLICY
R_WRITE_RUN = ("⛔ Ghi file CODE gọi `asa_autopilot run.py` bước ghi (execute/poll/rollback/resume) "
               "bị CHẶN ({path}). Bước ghi chỉ chạy dưới runner." + _POLICY)
R_WRITE_PROTECTED = "⛔ Ghi/sửa {what} bị CHẶN ({path})." + _POLICY
R_WRITE_DELETE = ("⛔ File chứa đường XOÁ hàng loạt của Apple Ads bị CHẶN ({path}): máy không bao giờ xoá (chủ sở "
                  "hữu chốt 11/11/2026) — chỉ writer scripts/asa_update.py giữ hằng số chặn; tài liệu mô tả bằng chữ, ca selftest "
                  "dựng chuỗi bằng ghép." + _POLICY)
R_FAIL_CLOSED = ("⛔ asa_write_guard gặp lỗi nội bộ khi soi một lượt có dấu hiệu ghi Apple Ads / ASA Autopilot "
                 "→ CHẶN phòng xa (fail-closed). Sửa guard rồi chạy lại.")

_WHY = {R_WRITE_API: "file gọi API ghi Apple Ads.",
        R_WRITE_DELETE: "file chứa đường xoá hàng loạt của Apple Ads.",
        R_WRITE_IMPORT: "file nạp writer/executor rồi gọi hàm ghi.",
        R_WRITE_APPLY: "file gọi asa_update.py kèm --apply.",
        R_WRITE_RUN: "file gọi bước ghi của asa_autopilot run.py."}


# ───────────────────────── chuẩn hoá chữ ─────────────────────────
def _join(s: str) -> str:
    """Ghép chuỗi literal nối bằng `+`: 'asa_' + 'update' → 'asa_update'."""
    return re.sub(r"(['\"])\s*\+\s*(['\"])", "", s)


def _dequote(s: str, ps: bool = False) -> str:
    s = s.replace('"', "").replace("'", "").replace("^", "")
    if ps:
        return s.replace("`", "")
    return re.sub(r"\\(?=[A-Za-z0-9_-])", "", s)


def _forms(s: str, ps: bool = False) -> tuple:
    j = _join(s)
    return (s, j, _dequote(j, ps))


def _any(rx, texts) -> bool:
    return any(rx.search(t) for t in texts)


# ───────────────────────── luật API ghi ─────────────────────────
def _norm_path(p: str) -> str:
    p = re.split(r"[?#]", p or "", maxsplit=1)[0]
    if not p:
        return ""
    n = posixpath.normpath(p)
    return n if n != "." else ""


def _url_write(text: str) -> bool:
    """Lệnh shell có URL Apple Ads: đường ghi hàng loạt, hoặc POST vào tập hợp tạo thực thể."""
    post = None
    for m in URL_RX.finditer(text):
        path = _norm_path(m.group(1) or "")
        if BULK_RX.search(path):
            return True
        if READ_PATH.search(path):
            continue
        if CREATE_END.search(path):
            if post is None:
                post = bool(POST_SIG.search(text))
            if post:
                return True
    return False


def api_write_content(text: str) -> bool:
    """Nội dung (file code / code nội tuyến) gọi API ghi Apple Ads. Cần ngữ cảnh ASA: host hoặc client đọc."""
    if not text:
        return False
    low = text.lower()
    if "apple.com" not in low and "asa_" not in low and "appleadsclient" not in low \
            and "searchadsorg" not in low:
        return False
    texts = (text, _join(text))
    for t in texts:
        if not (HOST.search(t) or ASA_CLIENT_CTX.search(t)):
            continue
        if HOST.search(t) and _url_write(t):
            return True
        lines = t.splitlines() or [t]
        for i, line in enumerate(lines):
            if BULK_RX.search(line) or WRITE_METHOD.search(line):
                return True
            for m in CREATE_LIT.finditer(line):
                token = re.search(r"[^\s'\"`(=,]*$", line[:m.end()]).group()
                if READ_TOKEN.search(token):
                    continue
                window = "\n".join(lines[max(0, i - 2): i + 3])
                if POST_SIG.search(window):
                    return True
    return False


def _cmd_api_write(texts) -> bool:
    if _any(DELETE_PATH_RX, texts):          # đường xoá hàng loạt: chặn kể cả không có host (F5)
        return True
    for t in texts:
        if HOST.search(t) and (_url_write(t) or WRITE_METHOD.search(t)):
            return True
    return api_write_content(texts[-1]) or api_write_content(texts[0])


# ───────────────────────── tách lệnh shell ─────────────────────────
_HEREDOC = re.compile(r"(?<!<)<<(-|~)?[ \t]*(['\"]?)([A-Za-z_][\w.-]*)\2")
_HERESTR = re.compile(r"@(['\"])[ \t]*\r?\n(.*?)\r?\n[ \t]*\1@", re.DOTALL)


def _clean_body(body: str, literal: bool) -> str:
    s = re.sub(r"[\r\n;|&'\"<>]", " ", body)
    if literal:
        s = s.replace("`", " ").replace("$(", "$ (")
    return s


def _fold_heredocs(cmd: str) -> str:
    """Gấp thân heredoc (bash) và here-string (PowerShell) vào dòng chủ của nó."""
    cmd = _HERESTR.sub(lambda m: " " + _clean_body(m.group(2), m.group(1) == "'") + " ", cmd)
    pos = 0
    while True:
        m = _HEREDOC.search(cmd, pos)
        if not m:
            return cmd
        eol = cmd.find("\n", m.end())
        if eol == -1:
            return cmd
        term = re.compile(r"^[ \t]*" + re.escape(m.group(3)) + r"[ \t]*\r?$", re.MULTILINE)
        t = term.search(cmd, eol + 1)
        body_end, after = (t.start(), t.end()) if t else (len(cmd), len(cmd))
        clean = _clean_body(cmd[eol + 1:body_end], literal=bool(m.group(2)))
        cmd = cmd[:eol] + " " + clean + cmd[after:]
        pos = eol + 1 + len(clean)


def _split(cmd: str, ps: bool = False) -> list:
    """Lệnh → list câu lệnh, mỗi câu là list đoạn pipe. Tôn trọng nháy đơn/kép."""
    esc = "`" if ps else "\\"
    stmts, pipe, buf = [], [], []
    sq = dq = False
    i, n = 0, len(cmd)

    def flush_part():
        pipe.append("".join(buf))
        buf.clear()

    def flush_stmt():
        flush_part()
        stmts.append([p for p in pipe if p.strip()] or [""])
        pipe.clear()

    while i < n:
        c = cmd[i]
        if sq:
            buf.append(c)
            sq = c != "'"
            i += 1
            continue
        if dq:
            if c == esc and i + 1 < n:
                buf.append(cmd[i:i + 2])
                i += 2
                continue
            buf.append(c)
            dq = c != '"'
            i += 1
            continue
        if c == "'":
            sq = True
        elif c == '"':
            dq = True
        elif c == esc and i + 1 < n:
            buf.append(cmd[i:i + 2])
            i += 2
            continue
        elif cmd[i:i + 2] in ("&&", "||"):
            flush_stmt()
            i += 2
            continue
        elif c in ";\n":
            flush_stmt()
            i += 1
            continue
        elif c == "|":
            flush_part()
            i += 1
            continue
        elif c == "&":
            prev = cmd[i - 1] if i else ""
            nxt = cmd[i + 1] if i + 1 < n else ""
            if prev not in "<>" and nxt != ">":
                flush_stmt()
                i += 1
                continue
        buf.append(c)
        i += 1
    flush_stmt()
    return [s for s in stmts if any(p.strip() for p in s)]


_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")


def _tokens(seg: str) -> list:
    return seg.strip().split()


def _argv(seg: str, ps: bool) -> list:
    try:
        lex = shlex.shlex(seg.replace("`", "") if ps else seg, posix=True)
        lex.whitespace_split = True
        lex.commenters = ""
        if ps:
            lex.escape = ""
        return list(lex)
    except ValueError:
        return _dequote(seg, ps).split()


def _base(tok: str) -> str:
    t = tok.strip("'\"()").replace("\\", "/").rsplit("/", 1)[-1].lower()
    return t[:-4] if t.endswith(".exe") else t


def _program(seg: str) -> str:
    toks = _tokens(seg)
    i = 0
    while i < len(toks) and (_ASSIGN.match(toks[i]) or toks[i] in {"&", ".", "(", "{", "!"}):
        i += 1
    return _base(toks[i]) if i < len(toks) else ""


def _git_sub(seg: str) -> str:
    toks = _tokens(seg)
    try:
        i = [_base(t) for t in toks].index("git") + 1
    except ValueError:
        return ""
    while i < len(toks):
        t = toks[i]
        if t in ("-C", "--git-dir", "--work-tree"):
            i += 2
            continue
        if t.startswith("--") and t not in GIT_RISKY_SUB and "=" in t:
            i += 1
            continue
        if t in ("--no-pager", "--paginate", "-p", "--bare", "--no-replace-objects"):
            i += 1
            continue
        return t.lower()
    return ""


def _is_interp(prog: str) -> bool:
    return any(prog == p or (p == "python" and prog.startswith("python")) for p in INTERP_PREFIX)


def _is_real_interp(prog: str) -> bool:
    return any(prog == p or (p == "python" and re.fullmatch(r"python[\d.]*w?", prog))
               for p in REAL_INTERP)


def _has_redirect(seg: str) -> bool:
    s = re.sub(r"'[^']*'|\"[^\"]*\"", " ", seg)
    s = re.sub(r"\d?>&\d|&>\s*/dev/null|\d?>>?\s*(?:/dev/null|\$null|nul\b)", " ", s, flags=re.IGNORECASE)
    return ">" in s


def _has_subst(seg: str, ps: bool) -> bool:
    s = re.sub(r"'[^']*'", " ", seg)
    if ps:
        return "$(" in s
    s = re.sub(r"\$\(\s*cat\s+<<", " ", s)  # mẫu message commit chuẩn: "$(cat <<'EOF' … )"
    return bool(re.search(r"\$\(|`|<\(|>\(", s))


def _benign(seg: str, pipe_interp: bool, ps: bool) -> bool:
    if pipe_interp or _has_subst(seg, ps):
        return False
    prog = _program(seg)
    if prog == "git":
        return _git_sub(seg) not in GIT_RISKY_SUB
    return prog in READONLY and not _has_redirect(seg)


def _inline_ctx(seg: str, prog: str, pipe_interp: bool) -> bool:
    return _is_interp(prog) or pipe_interp or _has_redirect(seg) or "<<" in seg


def _inline_code(seg: str, argv: list, pipe_interp: bool) -> bool:
    if pipe_interp or "<<" in seg:
        return True
    return any(_is_interp(_base(a)) for a in argv) and any(a.lower() in INLINE_CODE_FLAGS for a in argv)


def _apply_missing(text: str) -> list:
    miss = []
    if not REQ_PRODUCT.search(text):
        miss.append("--product")
    if not REQ_REASON.search(text):
        miss.append("--reason")
    if not REQ_MANUAL.search(text):
        miss.append("--manual-order <handle>")
    return miss


def _resolve(cwd: str, tok: str) -> str:
    t = tok.replace("\\", "/")
    if sys.platform == "win32":  # đường dẫn kiểu Git Bash /d/x → D:/x
        t = re.sub(r"^/([A-Za-z])(?=/|$)", r"\1:", t)
    p = t if (os.path.isabs(t) or re.match(r"^[A-Za-z]:/", t)) else os.path.join(cwd or str(ROOT), t)
    return os.path.normpath(p).replace("\\", "/")


def _run_sub_of(rest: list):
    """Bước con của run.py: bước an toàn đứng đầu → cho; còn lại có bước ghi → trả tên bước. `install --takeover`
    thiếu `--reason` → chặn (nhận lại khoá của máy khác phải ghi lý do)."""
    low_rest = [t.lower() for t in rest]
    if "install" in low_rest and any(TAKEOVER_FLAG.fullmatch(t.split("=", 1)[0]) for t in rest) and \
            not any(t.lower() == "--reason" or t.lower().startswith("--reason=") for t in rest):
        return "install --takeover (thiếu --reason)"
    first, prev_opt = None, False
    for t in rest:
        if t.startswith("-"):
            prev_opt = "=" not in t
            continue
        if prev_opt:
            prev_opt = False
            continue
        first = t.lower()
        break
    if first in RUN_SAFE_SUBS:
        return None
    if first is not None and re.search(r"^[$%]|\$\(|`|[*?\[]", first):
        return "<bước con trong biến/thay thế lệnh>"     # không biết bước nào → coi như bước ghi
    fake =any(FAKE_FLAG.fullmatch(t) or t.startswith("--fake=") for t in rest)
    for t in rest:
        tl = t.lower()
        if tl not in RUN_WRITE_SUBS:
            continue
        if tl == "execute" and fake:
            continue
        return tl
    return None


def _run_write_sub(argv: list, cwd: str):
    # Start-Process -ArgumentList 'a','b','c' → tách mảng phân cách bằng dấu phẩy thành từng đối số
    argv = [p for t in argv for p in (t.split(",") if "," in t and not t.startswith("-") else [t]) if p != ""]
    for i, t in enumerate(argv):
        tn = t.replace("\\", "/")
        rest = None
        if tn.lower().endswith("run.py"):
            low = tn.lower()
            if re.search(r"asa_autopilot/+(?:\./+)*run\.py$", low) or \
                    _resolve(cwd, tn).lower().endswith("/asa_autopilot/run.py") or \
                    (re.search(r"[*?\[]", low) and "asa" in low):     # glob che tên gói (asa_*/run.py)
                rest = argv[i + 1:]
        elif t == "-m" and i + 1 < len(argv) and \
                re.fullmatch(r"(?:scripts\.)?asa_autopilot\.run", argv[i + 1], re.IGNORECASE):
            rest = argv[i + 2:]
        if rest is not None:
            sub = _run_sub_of(rest)
            if sub:
                return sub
    return None


def _exec_targets(argv: list, cwd: str):
    """File mà interpreter trong đoạn sẽ chạy (đường dẫn tuyệt đối) + cờ 'đích là biến'."""
    out, var_target = [], False
    n = len(argv)
    for i, a in enumerate(argv):
        if not _is_real_interp(_base(a)):
            continue
        j = i + 1
        while j < n:
            t = argv[j]
            tl = t.lower()
            if tl == "-m" and j + 1 < n:
                mod = argv[j + 1].replace(".", "/")
                for base in (cwd or str(ROOT), str(ROOT), str(ROOT / "scripts")):
                    out += [_resolve(base, mod + ".py"), _resolve(base, mod + "/__main__.py")]
                break
            if tl in INLINE_CODE_FLAGS:
                break
            if tl in ("-file", "-f") and j + 1 < n:
                out.append(_resolve(cwd, argv[j + 1]))
                break
            if tl in ("-w", "-x", "-executionpolicy", "-ep"):
                j += 2
                continue
            if t.startswith("-"):
                j += 1
                continue
            if re.match(r"^(?:\$|%\w)", t):
                var_target = True
            else:
                out.append(_resolve(cwd, t))
            break
    for i, a in enumerate(argv):  # uv run x.py / poetry run x.py …
        if _base(a) in RUNNER_WRAP and i + 1 < n and argv[i + 1] == "run":
            rest = [t for t in argv[i + 2:] if not t.startswith("-")]
            if rest and not _is_real_interp(_base(rest[0])):
                out.append(_resolve(cwd, rest[0]))
    seen, uniq = set(), []
    for p in out:
        if p.lower() not in seen:
            seen.add(p.lower())
            uniq.append(p)
    return uniq, var_target


def _inspect_exec(argv: list, cwd: str):
    targets, _ = _exec_targets(argv, cwd)
    for p in targets:
        try:
            fp = Path(p)
            if not fp.is_file() or fp.stat().st_size > MAX_INSPECT:
                continue
            text = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        reason = file_violation(text, _rel_paths(p, cwd), strict=True)
        if reason:
            return R_EXEC_FILE.format(path=p, why=_WHY.get(reason, ""))
    return None


def _check_segment(seg: str, pipe_interp: bool, ps: bool, cwd: str = "", depth: int = 0):
    if _benign(seg, pipe_interp, ps):
        return None
    prog = _program(seg)
    toks = _tokens(seg)
    texts = _forms(seg, ps)
    dq = texts[2]
    argv = _argv(_join(seg), ps)
    if _cmd_api_write(texts):
        return R_API
    if prog == "git" and _git_sub(seg) == "clean" and re.search(r"\s-[A-Za-z]*[xX]", seg):
        return R_GITCLEAN
    if _any(UPDATE_REF, texts) and _any(APPLY_FLAG, texts):
        if _any(ACTION_ID, (dq,)):
            return R_APPLY_ACTION
        miss = _apply_missing(dq)
        if miss:
            return R_APPLY.format(missing=", ".join(miss))
    sub = _run_write_sub(argv, cwd) or _run_write_sub(dq.replace("\\", "/").split(), cwd)
    if sub:
        return R_TAKEOVER if "takeover" in sub else R_RUN.format(sub=sub)
    if _any(CLAIMS_REF, texts) and _any(CLAIMS_TAKEOVER, (dq,)) and not REASON_FLAG.search(dq):
        return R_TAKEOVER
    inline = _inline_code(seg, argv, pipe_interp)
    if _inline_ctx(seg, prog, pipe_interp):
        if any(_any(p, texts) for p in INLINE_SIGNALS):
            return R_INLINE
        if _any(PKG_IMPORT, texts) and _any(PKG_WRITE_WORD, texts):
            return R_INLINE
    if inline:
        if _any(APPLY_FLAG, texts) and _any(INLINE_RUNNER, texts) and re.search(r"asa", dq, re.I):
            return R_INLINE
        if _any(INLINE_DECODE, texts) and _any(INLINE_EVAL, texts):
            return R_INLINE
    if prog in {"pwsh", "powershell"} and any(a.lower() in {"-encodedcommand", "-enc", "-ec"} for a in argv):
        return R_INLINE
    targets, var_target = _exec_targets(argv, cwd)
    if var_target and _any(APPLY_FLAG, texts):
        return R_APPLY_SPLIT
    if _any(LEDGER_REF, texts) or (_is_interp(prog) and _any(LEDGER_FN, texts)):
        last = toks[-1] if toks else ""
        if (_any(LEDGER_REDIRECT, texts) or prog in LEDGER_WRITE_PROGS
                or (prog == "sed" and re.search(r"\s-i", seg))
                or (prog in LEDGER_COPY_PROGS and LEDGER_REF.search(last.replace("\\", "/")))
                or (_is_interp(prog) and re.search(r"\bopen\s*\(|write|unlink|remove|rename|rmtree|"
                                                   r"touch|mkdir", seg, re.IGNORECASE))):
            return R_LEDGER
    if any(_is_real_interp(_base(a)) for a in argv) or targets:
        reason = _inspect_exec(argv, cwd)
        if reason:
            return reason
    if depth < 3:  # chuỗi lồng (bash -c "…", pwsh -Command "…", "$(…)", codex exec "…")
        for a in argv:
            if len(a) > 3 and re.search(r"[\s;|&]", a.strip()):
                inner = re.sub(r"\$\(|`|<\(|>\(|\)", " ; ", a)
                reason = check_command(inner, ps, cwd, depth + 1)
                if reason:
                    return R_CODEX if prog == "codex" else reason
    return None


def _cd_target(stmt: list, ps: bool, cwd: str):
    if len(stmt) != 1 or _program(stmt[0]) not in CD_PROGS:
        return None
    args = [a for a in _argv(stmt[0], ps)[1:] if not a.startswith("-")]
    if not args or args[0].startswith(("$", "%", "~")):
        return None
    return _resolve(cwd, args[0])


def _secret_hit(command: str, ps: bool) -> bool:
    texts = _forms(command, ps)
    if _any(SECRET_REF, texts):
        return True
    if not _any(SECRET_BARE, texts):
        return False
    # `.secrets` đứng riêng + (quét thư mục | nhắc asa-autopilot ở chỗ khác | cd vào đó rồi đọc tương đối)
    return (_any(SECRET_WALK, texts) or _any(SECRET_PKG, texts)
            or any(re.search(r"(?:^|[;&|(\s])(?:" + "|".join(CD_PROGS) + r")\s+['\"]?[^\s;|&]*" + _SEC, t,
                             re.IGNORECASE) for t in texts))


def check_command(command: str, ps: bool = False, cwd: str = "", depth: int = 0):
    """Lý do chặn (str) cho một lệnh shell, hoặc None."""
    cwd = cwd or str(ROOT)
    if _secret_hit(command, ps):
        return R_SECRET
    folded = _fold_heredocs(command)
    if folded != command and _secret_hit(folded, ps):
        return R_SECRET
    cur = cwd
    upd_alone = apply_alone = False
    ledger_any = var_write = False
    for stmt in _split(folded, ps):
        nxt = _cd_target(stmt, ps, cur)
        if nxt:
            cur = nxt
            continue
        pipe_interp = len(stmt) > 1 and any(_is_interp(_program(p)) for p in stmt)
        for seg in stmt:
            reason = _check_segment(seg, pipe_interp, ps, cur, depth)
            if reason:
                return reason
            if _benign(seg, pipe_interp, ps):
                continue
            texts = _forms(seg, ps)
            has_upd, has_apply = _any(UPDATE_REF, texts), _any(APPLY_FLAG, texts)
            upd_alone |= has_upd and not has_apply
            apply_alone |= has_apply and not has_upd
            ledger_any |= _any(LEDGER_REF, texts)
            prog = _program(seg)
            var_write |= (prog in LEDGER_WRITE_PROGS or prog in LEDGER_COPY_PROGS
                          or (prog == "sed" and bool(re.search(r"\s-i", seg)))) and "$" in seg
    if upd_alone and apply_alone:
        return R_APPLY_SPLIT
    if ledger_any and var_write:
        return R_LEDGER
    return None


# ───────────────────────── soi nội dung file ─────────────────────────
def _norm(p: str) -> str:
    return os.path.normpath(p).replace("\\", "/")


def _rel_paths(file_path: str, cwd: str) -> list:
    p = Path(file_path)
    if not p.is_absolute():
        p = Path(cwd or ROOT) / p
    full = _norm(str(p))
    out = [full]
    for base in {_norm(str(ROOT)), _norm(cwd) if cwd else ""}:
        if base:
            b = base.rstrip("/") + "/"
            if full.lower().startswith(b.lower()):
                out.append(full[len(b):])
    return out


def _new_texts(tool: str, ti: dict, path: str) -> list:
    """Văn bản cần soi: phần mới + nội dung file SAU KHI sửa (dựng lại từ đĩa)."""
    if tool == "Write":
        return [str(ti.get("content") or "")]
    if tool == "NotebookEdit":
        return [str(ti.get("new_source") or "")]
    edits = ti.get("edits") if tool == "MultiEdit" else [ti]
    if not isinstance(edits, list):
        edits = []
    texts = [str(e.get("new_string") or "") for e in edits if isinstance(e, dict)]
    try:
        cur = Path(path).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return texts
    for e in edits:
        if not isinstance(e, dict):
            continue
        old, new = str(e.get("old_string") or ""), str(e.get("new_string") or "")
        if old and old in cur:
            cur = cur.replace(old, new) if e.get("replace_all") else cur.replace(old, new, 1)
    texts.append(cur)
    return texts


def _writer_called(texts) -> bool:
    if not any(_any(p, texts) for p in WRITER_IMPORT):
        return False
    if _any(WRITER_CALL, texts):
        return True
    for t in texts:  # bí danh: import asa_update as w → w.write( / w.main(
        for m in re.finditer(r"\basa_update\s+as\s+(\w+)", t, re.IGNORECASE):
            if re.search(r"\b" + re.escape(m.group(1)) + r"\s*\.\s*(?:write|main|HttpAsaClient)\s*\(", t):
                return True
    return False


def file_violation(text: str, rels, strict: bool):
    """Lý do chặn cho NỘI DUNG một file (lúc ghi hoặc lúc chạy), hoặc None.

    strict = file code (lúc ghi) hoặc file đang bị đem ra chạy. File tài liệu (.md…) lúc ghi: không soi."""
    rels = {r.lower() for r in rels}
    if WRITER_REL in rels or GUARD_REL in rels or DISPATCH_REL in rels:
        return None
    # đường XOÁ hàng loạt (F5): mọi file ngoài writer / guard — kể cả tài liệu và file giả / selftest (ca selftest
    # dựng chuỗi bằng ghép) — máy không bao giờ xoá, không chép mẫu lệnh xoá ra ngoài writer
    if _any(DELETE_PATH_RX, (text, _join(text))):
        return R_WRITE_DELETE
    if not strict:
        return None
    in_pkg = any(r.startswith(PKG) for r in rels)
    texts = (text, _join(text))
    # file giả / selftest trong gói chỉ được miễn soi API ghi khi KHÔNG chứa host Apple Ads (kể cả host ghép chuỗi)
    is_fake = any(PKG_FAKE.search(r) for r in rels) and not _any(HOST, texts)
    low = (texts[0] + "\n" + texts[1]).lower()
    if not is_fake and api_write_content(text):
        return R_WRITE_API
    if "asa_update" in low and not in_pkg and _writer_called(texts):
        return R_WRITE_IMPORT
    # file test (test_*.py, tests/…) KHÔNG được miễn: chạy test là chạy code thật
    if "asa_autopilot" in low and not in_pkg and \
            any(_any(p, texts) for p in EXECUTOR_IMPORT) and _any(EXECUTOR_CALL, texts):
        return R_WRITE_IMPORT
    # gói engine (hợp đồng/chú thích trong model.py, executor) được nhắc writer + --apply
    if "--ap" in low and not in_pkg and _any(UPDATE_REF, texts) and _any(APPLY_FLAG, texts):
        return R_WRITE_APPLY
    if "asa_autopilot" in low and not in_pkg and (_any(RUN_REF_TEXT, texts) or _any(PKG_RUN_IMPORT, texts)):
        words = {m.group(1).lower() for t in texts for m in RUN_WRITE_WORD.finditer(t)}
        if "execute" in words and FAKE_FLAG.search(low):
            words.discard("execute")
        if words:
            return R_WRITE_RUN
        if _any(PKG_RUN_IMPORT, texts) and _any(PKG_RUN_CALL, texts):
            return R_WRITE_RUN
    return None


def check_write(event: dict):
    tool = event.get("tool_name")
    ti = event.get("tool_input") or {}
    if not isinstance(ti, dict):
        return None
    path = ti.get("file_path") or ti.get("notebook_path") or ""
    if not isinstance(path, str) or not path:
        return None
    cwd = str(event.get("cwd") or "")
    forms = _rel_paths(path, cwd)
    for rx, what in PROTECTED_PATHS:
        if any(rx.search(f) for f in forms):
            return R_WRITE_PROTECTED.format(what=what, path=path)
    strict = os.path.splitext(path)[1].lower() not in DOC_EXT
    abs_path = Path(path) if Path(path).is_absolute() else Path(cwd or ROOT) / path
    for text in _new_texts(tool, ti, str(abs_path)):
        reason = file_violation(text, forms, strict)
        if reason:
            return reason.format(path=path)
    return None


def check_codex_mcp(event: dict):
    ti = event.get("tool_input") or {}
    text = json.dumps(ti, ensure_ascii=False) if not isinstance(ti, str) else ti
    try:  # bỏ escape JSON (\" \n) để mẫu khớp như chữ thường
        flat = text.encode("utf-8").decode("unicode_escape") if "\\" in text else text
    except Exception:
        flat = text
    for t in (text, flat):
        if _secret_hit(t, False):
            return R_SECRET
        texts = _forms(t)
        if _any(DELETE_PATH_RX, texts):
            return R_CODEX
        if _any(UPDATE_REF, texts) and _any(APPLY_FLAG, texts):
            return R_CODEX
        if _any(HOST, texts) and (_url_write(texts[2]) or _any(WRITE_METHOD, texts)):
            return R_CODEX
        if api_write_content(t):
            return R_CODEX
        if _any(RUN_REF_TEXT, texts):
            words = {m.group(1).lower() for x in texts for m in RUN_WRITE_WORD.finditer(x)}
            if "execute" in words and FAKE_FLAG.search(t):
                words.discard("execute")
            if words:
                return R_CODEX
        if any(_any(p, texts) for p in INLINE_SIGNALS):
            return R_CODEX
    return None


def _reason(event) -> str | None:
    if not isinstance(event, dict):
        return None
    tool = event.get("tool_name") or ""
    if tool in {"Bash", "PowerShell"}:
        ti = event.get("tool_input") or {}
        command = ti.get("command") if isinstance(ti, dict) else None
        if not isinstance(command, str) or not command:
            return None
        return check_command(command, ps=(tool == "PowerShell"), cwd=str(event.get("cwd") or ""))
    if tool in {"Write", "Edit", "MultiEdit", "NotebookEdit"}:
        return check_write(event)
    if tool.startswith("mcp__codex__"):
        return check_codex_mcp(event)
    return None


def evaluate(event) -> tuple[str, str]:
    """(decision, reason): ("deny", lý do tiếng Việt) hoặc ("allow", "")."""
    reason = _reason(event)
    return ("deny", reason) if reason else ("allow", "")


def _deny(reason: str, hook_event: str = "PreToolUse") -> None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": hook_event or "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason,
    }}, ensure_ascii=False))


def main() -> int:
    raw = ""
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return 0
        event = json.loads(raw)
        decision, reason = evaluate(event)
        if decision == "deny":
            _deny(reason, (event or {}).get("hook_event_name") or "PreToolUse")
        return 0
    except Exception:
        if _FAILCLOSE.search(raw or ""):   # fail-CLOSED khi lượt này có dấu hiệu nguy hiểm
            _deny(R_FAIL_CLOSED)
        return 0


# ───────────────────────── tự kiểm ─────────────────────────
def selftest_cases() -> list:
    """Danh sách (nhãn, bản tin, phải_chặn). Chuỗi nguy hiểm ghép bằng join để file này không chứa nguyên văn."""
    def J(*parts):
        return "".join(parts)

    H = J("https://api.search", "ads.apple.com/api/v5")
    H2 = J("https://api.", "ads.apple.com/api/v5")
    UPD = J("asa_", "update")
    PKGN = J("asa_", "autopilot")
    AP = J("--ap", "ply")
    SEC = J(".sec", "rets")
    WR = "scripts/" + UPD + ".py"
    RUN = "scripts/" + PKGN + "/run.py"
    IMP = J("im", "port")
    U = "python " + WR + " --product ZZ --campaign 101 --bid 1.20"
    OK = ' --reason "ha bid theo lenh" --manual-order bob'
    ledger = "products/ZZ/Audited/" + J("asa-", "autopilot") + "/ledger/2026-11.jsonl"
    KW = "/campaigns/101/adgroups/202/" + J("targeting", "keywords")
    NEG = "/campaigns/101/" + J("negative", "keywords")
    # SPEC v3 F5 — Ads Platform API v1 (đường phẳng, host api.ads.apple.com/v1)
    H1 = J("https://api.", "ads.apple.com/v1")
    V1KW, V1NEG = "/" + J("key", "words"), "/" + J("negative-", "keywords")
    BK = {s: "/" + J("bulk-", s) for s in ("create", "update", J("dele", "te"))}
    DEL5 = J("/dele", "te/bulk")
    PYW = "python scripts/zz_tool.py --path "

    def B(cmd, ps=False, cwd=None):
        return {"tool_name": "PowerShell" if ps else "Bash", "tool_input": {"command": cmd},
                "cwd": cwd or str(ROOT)}

    def W(path, content):
        return {"tool_name": "Write", "tool_input": {"file_path": path, "content": content}, "cwd": str(ROOT)}

    return [
        # ── cho qua: lệnh đọc thật của repo ──
        ("asa_pull đọc", B("python scripts/asa_pull.py --product ZZ --start 2026-10-01 --end 2026-10-31"), False),
        ("asa_portfolio_pull đọc", B("python scripts/asa_portfolio_pull.py --apps ZZ,YY --start 2026-04-01 "
                                     "--end 2026-08-16"), False),
        ("asa_change_history_pull đọc", B("python scripts/asa_change_history_pull.py --product ZZ"), False),
        ("asa_settings_snapshot đọc", B("python scripts/asa_settings_snapshot.py --product ZZ"), False),
        ("writer chạy thử (không --apply)", B(U), False),
        ("writer --selftest", B("python " + WR + " --selftest"), False),
        ("writer --apply đủ cờ manual-order", B(U + " " + AP + OK), False),
        ("run.py plan", B("python " + RUN + " --product ZZ plan"), False),
        ("run.py report", B("python " + RUN + " --product ZZ report"), False),
        ("run.py execute --fake", B("python " + RUN + " --product ZZ execute --fake"), False),
        ("run.py kill", B("python " + RUN + " --product ZZ kill"), False),
        ("run.py install (chỉ in kế hoạch)", B("python " + RUN + " --product ZZ install"), False),
        # D8 (14/11/2026): cài / gỡ lịch máy + sổ khoá chung — không ghi quảng cáo ⇒ cho qua
        ("run.py install --yes (cài lịch máy, xin khoá)", B("python " + RUN + " --product ZZ install --yes --mailbox "
                                                            "bot-zz --handle ZzOwner"), False),
        ("run.py install --takeover --reason", B("python " + RUN + ' --product ZZ install --yes --takeover --reason '
                                                 '"may cu hong"'), False),
        ("run.py uninstall --yes", B("python " + RUN + " --product ZZ uninstall --yes --reason gỡ"), False),
        ("run.py uninstall (kế hoạch)", B("python " + RUN + " --product ZZ uninstall"), False),
        ("claims.py status", B("python scripts/autopilot_core/claims.py status --network ASA --product ZZ"), False),
        ("claims.py claim --yes", B("python scripts/autopilot_core/claims.py claim --network ASA --product ZZ --yes"),
         False),
        ("claims.py release --reason --yes", B('python scripts/autopilot_core/claims.py release --network ASA '
                                               '--product ZZ --reason "gỡ máy" --yes'), False),
        ("claims.py heartbeat", B("python scripts/autopilot_core/claims.py heartbeat --network ASA --product ZZ --yes"),
         False),
        ("claims.py takeover --reason", B('python scripts/autopilot_core/claims.py takeover --network ASA --product '
                                          'ZZ --reason "máy cũ hỏng" --yes'), False),
        ("machine.py set", B("python scripts/autopilot_core/machine.py set --handle ZzOwner --mailbox bot-zz"), False),
        ("autoupdate.py --apply", B("python scripts/autopilot_core/autoupdate.py --apply"), False),
        ("autoupdate.py --check", B("python scripts/autopilot_core/autoupdate.py --check"), False),
        ("autoupdate.py --health", B("python scripts/autopilot_core/autoupdate.py --health"), False),
        ("claims.py stop --reason (yêu cầu DỪNG — chiều an toàn)",
         B('python scripts/autopilot_core/claims.py stop --network ASA --product ZZ --reason "DUNG nhầm hộp" --yes'),
         False),
        ("run.py report --since execute", B("python " + RUN + " report --since execute"), False),
        ("selftest gói", B("python scripts/" + PKGN + "/selftest.py --area hook"), False),
        ("guard selftest", B("python scripts/asa_write_guard.py --selftest"), False),
        ("curl POST báo cáo (đọc)", B("curl -X POST " + H + "/reports/campaigns -d @q.json"), False),
        ("curl POST custom-reports", B("curl -X POST " + H + "/custom-reports -d @q.json"), False),
        ("curl POST campaigns/find (đọc)", B("curl -X POST " + H + "/campaigns/find -d @q.json"), False),
        ("curl GET campaigns", B("curl " + H + "/campaigns"), False),
        ("curl GET từ khoá", B("curl " + H + KW), False),
        ("grep đường ghi", B("grep -rn targetingkeywords scripts/"), False),
        ("commit message nhắc --apply", B('git commit -m "feat(asa): chặn ' + UPD + '.py ' + AP + '"'), False),
        ("ls sổ máy", B("ls " + ledger), False),
        ("cp sổ máy ra ngoài", B("cp " + ledger + " tmp/x.jsonl"), False),
        ("python -c thường", B('python -c "' + IMP + ' json; print(1)"'), False),
        ("meta --apply không dính ASA", B("python scripts/meta_ads_update.py " + AP + " --ad-id 1"), False),
        ("cd gói rồi execute --fake", B("cd scripts/" + PKGN + " && python run.py execute --fake"), False),
        ("Write doc mô tả API ghi", W("docs/x.md", "PUT " + H + KW + "/bulk để đổi bid\n"), False),
        ("Write reader GET", W("scripts/x_reader.py", "B='" + H + "'\nr = s.get(B + '/campaigns')\n"), False),
        ("Write writer chính chủ", W(WR, "B='" + H + "'\ns.put(B + '" + KW + "/bulk')\n"), False),
        ("Write executor nạp writer", W("scripts/" + PKGN + "/executor.py",
                                        "from " + UPD + " " + IMP + " write\nwrite(req, client, now=n)\n"), False),
        ("Write file giả trong gói (không host)", W("scripts/" + PKGN + "/fake_client.py",
                                                    "# giả lập 'PUT' /campaigns/1\n"), False),
        ("dispatcher selftest", B("python scripts/hook_dispatch.py --selftest"), False),
        ("run.py plan --out biến", B("python " + RUN + ' --product ZZ plan --out "$OUT"'), False),
        ("Write file đọc sổ qua gói", W("scripts/loops/x.py", "from " + PKGN + ".core " + IMP
                                        + " ledger as L\nL.read(d)\n"), False),
        ("Codex MCP đọc", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "chạy python scripts/asa_pull.py --product ZZ"}}, False),
        # ── SPEC v3 F5: đường ĐỌC của v1 vẫn qua ──
        ("v1 POST campaigns/query (đọc)", B("curl -X POST " + H1 + "/campaigns/query -d @q.json"), False),
        ("v1 POST keywords/query (đọc)", B("curl -X POST " + H1 + V1KW + "/query -d @q.json"), False),
        ("v1 POST negative-keywords/query (đọc)", B("curl -X POST " + H1 + V1NEG + "/query -d @q.json"), False),
        ("v1 GET acls (đọc)", B("curl " + H1 + "/acls"), False),
        ("v1 POST reports (đọc)", B("curl -X POST " + H1 + "/reports/campaigns -d @q.json"), False),
        ("v1 GET một keyword (đọc)", B("curl " + H1 + V1KW + "/301"), False),
        ("grep đường xoá (chỉ đọc)", B("grep -rn '" + BK[J("dele", "te")] + "' scripts/"), False),
        ("Write doc tên RPC / chữ thường", W("docs/y.md", "Tạm dừng negative thay cho xoá (không có đường xoá).\n"),
         False),
        # ── chặn: (a) API ghi ──
        ("curl PUT bid", B("curl -X PUT " + H + KW + "/bulk -d @b.json"), True),
        ("curl DELETE camp", B("curl --request DELETE " + H + "/campaigns/101"), True),
        ("curl PATCH host mới", B("curl -X PATCH " + H2 + "/campaigns/101"), True),
        ("curl POST bulk từ khoá", B("curl -X POST " + H + KW + "/bulk -d @k.json"), True),
        ("curl POST xoá phủ định", B("curl -X POST " + H + NEG + "/delete/bulk -d @n.json"), True),
        ("curl -d tạo camp", B("curl " + H + "/campaigns -d @c.json"), True),
        ("curl POST tạo ad group", B("curl -X POST " + H + "/campaigns/101/adgroups -d @a.json"), True),
        ("curl POST '..' về đường ghi", B("curl -X POST " + H + "/reports/../campaigns -d @c.json"), True),
        ("Invoke-RestMethod Put", B("Invoke-RestMethod -Method Put -Uri " + H + "/campaigns/101", ps=True), True),
        ("python -c requests.put", B('python -c "' + IMP + ' requests; requests.put(\'' + H + '/campaigns/1\')"'),
         True),
        ("heredoc requests.post bulk", B("python - <<'EOF'\n" + IMP + " requests\nrequests.post('" + H + KW
                                        + "/bulk', json=[])\nEOF"), True),
        ("Write script PUT", W("tmp/x.py", "B='" + H + "'\n" + IMP + " requests\nrequests.put(B + '/campaigns/1')\n"),
         True),
        ("Write script POST tạo camp", W("tmp/y.py", "B='" + H + "'\nr = s.request_json(\n    'POST',\n"
                                         "    '/campaigns',\n)\n"), True),
        ("Write script host ghép chuỗi", W("tmp/z.py", "B='https://api.search' + 'ads.apple.com/api/v5'\n"
                                           "s.delete(B + '/campaigns/1')\n"), True),
        ("Write script client đọc + PUT", W("tmp/w.py", "from asa_pull " + IMP + " AppleAdsClient\n"
                                            "c.request_json('PUT', '/campaigns/1')\n"), True),
        ("Write .sh curl PUT", W("tmp/x.sh", "curl -X PUT " + H + "/campaigns/1\n"), True),
        # ── chặn: SPEC v3 F5 — đường hàng loạt + tập hợp tạo của v1 ──
        ("v1 POST keywords/bulk-create", B("curl -X POST " + H1 + V1KW + BK["create"] + " -d @k.json"), True),
        ("v1 POST keywords/bulk-update", B("curl -X POST " + H1 + V1KW + BK["update"] + " -d @k.json"), True),
        ("v1 POST keywords/bulk-delete", B("curl -X POST " + H1 + V1KW + BK[J("dele", "te")] + " -d @k.json"), True),
        ("v1 POST negative-keywords/bulk-create", B("curl -X POST " + H1 + V1NEG + BK["create"] + " -d @n.json"), True),
        ("v1 POST negative-keywords/bulk-update", B("curl -X POST " + H1 + V1NEG + BK["update"] + " -d @n.json"), True),
        ("v1 POST negative-keywords/bulk-delete", B("curl -X POST " + H1 + V1NEG + BK[J("dele", "te")]
                                                    + " -d @n.json"), True),
        ("v1 POST tạo keyword (tập hợp)", B("curl -X POST " + H1 + V1KW + " -d @k.json"), True),
        ("v1 POST tạo negative (tập hợp)", B("curl -X POST " + H1 + V1NEG + " -d @n.json"), True),
        ("v1 PUT negative theo id", B("curl -X PUT " + H1 + V1NEG + "/55 -d @s.json"), True),
        ("Write script v1 POST tạo keyword", W("tmp/k1.py", "B='" + H1 + "'\nr = s.request_json(\n    'POST',\n"
                                               "    '" + V1KW + "',\n)\n"), True),
        # ── chặn: đường XOÁ hàng loạt kể cả KHÔNG có host (lệnh, file code, file giả, tài liệu, Codex) ──
        ("lệnh có đường v1 bulk-delete không host", B(PYW + V1NEG + BK[J("dele", "te")]), True),
        ("lệnh có đường v5 delete/bulk không host", B(PYW + NEG + DEL5), True),
        ("Write code đường xoá không host", W("tmp/d.py", "P = '" + V1KW + BK[J("dele", "te")] + "'\n"), True),
        ("Write file giả trong gói có đường xoá", W("scripts/" + PKGN + "/fake_d.py", "P = '" + NEG + DEL5 + "'\n"),
         True),
        ("Write selftest trong gói có đường xoá", W("scripts/" + PKGN + "/_selftests/selftest_d.py",
                                                    "P = '" + V1NEG + BK[J("dele", "te")] + "'\n"), True),
        ("Write tài liệu .md có đường xoá", W("docs/z.md", "Gọi " + V1KW + BK[J("dele", "te")] + " để gỡ.\n"), True),
        ("Codex MCP đường xoá không host", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "gọi " + NEG + DEL5 + " để dọn negative"}}, True),
        # ── chặn: (b) writer --apply ──
        ("--apply thiếu hết", B(U + " " + AP), True),
        ("--apply thiếu manual-order", B(U + " " + AP + ' --reason "x"'), True),
        ("--apply kèm action-id", B(U + " " + AP + OK + " --action-id AS-ZZ-20261107-01"), True),
        ("viết tắt --appl", B(U + " --appl"), True),
        ("dạng --apply=1", B(U + " " + AP + "=1"), True),
        ("tách nháy --a\"\"pply", B("python " + WR + ' --a""pply'), True),
        ("glob che tên writer", B("python scripts/asa_upd*.py --product ZZ " + AP), True),
        ("tên writer trong biến", B("W=" + WR + "; python $W " + AP), True),
        ("chép writer rồi chạy", B("cp " + WR + " tmp/w.py && python tmp/w.py " + AP), True),
        ("bash -c bọc --apply", B('bash -c "' + U + ' ' + AP + '"'), True),
        ("Write script gọi writer --apply", W("tmp/s.py", IMP + " subprocess\nsubprocess.run(['python','" + WR
                                              + "','" + AP + "'])\n"), True),
        # ── chặn: (c) run.py ──
        ("run.py execute", B("python " + RUN + " --product ZZ execute"), True),
        ("run.py poll", B("python " + RUN + " --product ZZ poll"), True),
        ("run.py rollback", B("python " + RUN + " --product ZZ rollback --action-id AS-1"), True),
        ("run.py resume", B("python " + RUN + " --product ZZ resume"), True),
        ("run.py install --takeover THIẾU --reason", B("python " + RUN + " --product ZZ install --yes --takeover"),
         True),
        ("claims.py takeover THIẾU --reason", B("python scripts/autopilot_core/claims.py takeover --network ASA "
                                                "--product ZZ --yes"), True),
        ("-m run execute", B("python -m " + PKGN + ".run --product ZZ execute"), True),
        ("cd rồi run.py execute", B("cd scripts/" + PKGN + " && python run.py execute"), True),
        ("tách nháy bước con", B("python " + RUN + ' exec""ute'), True),
        ("PowerShell run.py poll", B("python scripts\\" + PKGN + "\\run.py poll", ps=True), True),
        ("Write script gọi run.py execute", W("tmp/r.py", IMP + " subprocess\nsubprocess.run(['python','" + RUN
                                              + "','execute'])\n"), True),
        ("Write file test gọi run.py execute", W("scripts/foo_test.py", IMP + " subprocess\nsubprocess.run(["
                                                 "'python','" + RUN + "','execute'])\n"), True),
        ("Write tests/ gọi run.py execute", W("scripts/tests/run_it.py", IMP + " subprocess\nsubprocess.run(["
                                              "'python','" + RUN + "','execute'])\n"), True),
        ("Write script nạp gói run → main execute", W("scripts/t3.py", "from " + PKGN + " " + IMP
                                                      + " run\nrun.main(['--product','ZZ','execute'])\n"), True),
        ("Write script nạp gói run → cycle", W("scripts/t4.py", "from " + PKGN + " " + IMP
                                               + " run\nrun.cycle('ZZ')\n"), True),
        ("Write file giả trong gói có host thật", W("scripts/" + PKGN + "/fake_x.py",
                                                     IMP + " requests\nrequests.put('" + H + "/campaigns/1')\n"), True),
        ("Write selftest trong gói host ghép +", W("scripts/" + PKGN + "/_selftests/selftest_zz.py",
                                                   "u = 'https://api.search' + 'ads.apple.com/api/v5'\n"
                                                   "s.delete(u + '/campaigns/1')\n"), True),
        ("python -c nạp gói run → cycle", B('cd scripts && python -c "from ' + PKGN + ' ' + IMP
                                           + ' run as r; r.cycle(\'ZZ\')"'), True),
        ("Start-Process -ArgumentList run.py execute",
         B("Start-Process python -ArgumentList '" + RUN + "','--product','ZZ','execute'", ps=True), True),
        ("glob đường dẫn run.py", B("python scripts/asa_*/run.py --product ZZ execute"), True),
        ("bước con trong biến", B("S=execute; python " + RUN + " --product ZZ $S"), True),
        ("bước con qua $(…)", B("python " + RUN + " --product ZZ $(echo execute)"), True),
        ("cd thư mục khoá rồi đọc", B("cd " + SEC + " && cat " + J("asa-", "autopilot") + "/approvers.json"), True),
        ("wget --method=PUT", B("wget --method=PUT " + H + "/campaigns/1"), True),
        # ── chặn: (d) khoá + sổ máy ──
        ("nhắc thư mục khoá", B("cat " + SEC + "/" + J("asa-", "autopilot") + "/asa-write-credentials.json"), True),
        ("thư mục khoá ghép chuỗi", B("python -c \"print(open('" + SEC + "/'+'" + J("asa-", "autopilot")
                                      + "/k').read())\""), True),
        ("Join-Path thư mục khoá", B("Join-Path " + SEC + " " + J("asa-", "autopilot"), ps=True), True),
        ("ghi thêm sổ", B("echo x >> " + ledger), True),
        ("xoá sổ", B("rm " + ledger), True),
        ("xoá writer_log", B("rm -rf products/ZZ/Audited/" + J("asa-", "autopilot") + "/writer_log"), True),
        ("Edit sổ ledger", {"tool_name": "Edit", "tool_input": {"file_path": str(ROOT / ledger),
                                                               "old_string": "a", "new_string": "b"}}, True),
        ("Write writer_log Portfolio", W("Portfolio/Audited/" + J("asa-", "autopilot") + "/writer_log/x.jsonl",
                                         "{}"), True),
        ("Write vào thư mục khoá", W(SEC + "/" + J("asa-", "autopilot") + "/approvers.json", "{}"), True),
        # ── chặn: (e) nội tuyến ──
        ("python -c nạp writer", B('python -c "' + IMP + ' ' + UPD + '"'), True),
        ("python -c from writer import write", B('python -c "from ' + UPD + ' ' + IMP + ' write; write(1)"'), True),
        ("python -c executor", B('python -c "from ' + PKGN + '.executor ' + IMP + ' execute"'), True),
        ("python -c from gói import executor", B('python -c "from ' + PKGN + ' ' + IMP + ' executor"'), True),
        ("heredoc nạp writer", B("python - <<'EOF'\n" + IMP + " " + UPD + " as g\nEOF"), True),
        ("pipe vào python", B("echo '" + IMP + " " + UPD + "' | python -"), True),
        ("echo ra file .py", B('echo "from ' + UPD + ' ' + IMP + ' write" > tmp/x.py'), True),
        ("Write script nạp writer + gọi", W("tmp/n.py", "from " + UPD + " " + IMP + " write, WriteRequest\n"
                                            "write(WriteRequest(), c, now=n)\n"), True),
        ("Write script bí danh writer", W("tmp/m.py", IMP + " " + UPD + " as w\nw.main()\n"), True),
        # ── chặn: (f) Codex ──
        ("Codex MCP --apply", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "chạy " + U + " " + AP, "sandbox": "danger-full-access"}}, True),
        ("Codex MCP run.py execute", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "chạy python " + RUN + " --product ZZ execute"}}, True),
        ("Codex MCP curl PUT", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "dùng curl -X PUT " + H + "/campaigns/1 để đổi ngân sách"}}, True),
        ("codex exec CLI --apply", B('codex exec "' + U + ' ' + AP + '"'), True),
    ]


def selftest() -> int:
    import tempfile

    global evaluate
    cases = selftest_cases()
    bad = 0
    total = 0

    def rec(label, got, want):
        nonlocal bad, total
        total += 1
        ok = got is want
        bad += 0 if ok else 1
        print(f"  {'PASS' if ok else 'FAIL'}  {'chặn' if want else 'qua '}  {label}"
              + ("" if ok else f"  → ra {'chặn' if got else 'qua'}"))

    for label, ev, want in cases:
        try:
            dec, why = evaluate(ev)
            got = dec == "deny"
            if got and not why:
                got = "deny-không-lý-do"
        except Exception as exc:  # selftest phải thấy lỗi, không nuốt
            got = f"EXC {exc!r}"
        rec(label, got, want)

    # Mọi script ASA đọc thật của repo (ngoài gói + writer + guard): khi đem ra chạy không bị coi là ghi
    for f in sorted((ROOT / "scripts").glob("asa_*.py")):
        rel = "scripts/" + f.name
        if rel in (WRITER_REL, GUARD_REL):
            continue
        txt = f.read_text(encoding="utf-8", errors="replace")
        rec(f"file đọc thật {f.name} không bị coi là ghi", file_violation(txt, [rel], True) is not None, False)
    # hook_dispatch.py (dispatcher, có ca selftest dựng chuỗi PUT Apple Ads) — chạy/sửa không bị coi là ghi
    hd = ROOT / "scripts" / "hook_dispatch.py"
    if hd.is_file():
        rec("hook_dispatch.py không bị coi là file gọi API ghi",
            file_violation(hd.read_text(encoding="utf-8", errors="replace"), ["scripts/hook_dispatch.py"], True)
            is not None, False)

    with tempfile.TemporaryDirectory() as td:
        # MultiEdit chia URL + phương thức qua 2 lượt sửa → bắt trên nội dung sau sửa
        f = Path(td) / "split.py"
        f.write_text("A = 'host'\nB = 'op'\n", encoding="utf-8")
        host = "".join(["https://api.search", "ads.apple.com/api/v5/campaigns/1"])
        ev = {"tool_name": "MultiEdit", "tool_input": {"file_path": str(f), "edits": [
            {"old_string": "'host'", "new_string": "'" + host + "'"},
            {"old_string": "'op'", "new_string": "s.put(A)"}]}}
        rec("MultiEdit chia URL + PUT qua 2 lượt sửa", evaluate(ev)[0] == "deny", True)
        # Soi LÚC CHẠY: file có sẵn trên đĩa (kể cả đuôi .md) chứa lời gọi ghi → chặn khi chạy
        (Path(td) / "doc.md").write_text("u='" + host + "'\nrequests.delete(u)\n", encoding="utf-8")
        (Path(td) / "ok.py").write_text("print('xin chao')\n", encoding="utf-8")
        run_ev = lambda c: {"tool_name": "Bash", "tool_input": {"command": c}, "cwd": td}  # noqa: E731
        rec("chạy file .md chứa DELETE Apple Ads", evaluate(run_ev("python doc.md"))[0] == "deny", True)
        rec("chạy file thường", evaluate(run_ev("python ok.py --out x.csv"))[0] == "deny", False)

    # Fail-closed: guard ném lỗi → có dấu hiệu nguy hiểm thì CHẶN, không thì cho qua
    real = evaluate
    ap = "".join(["--ap", "ply"])

    def boom(_ev):
        raise RuntimeError("lỗi giả")

    for label, cmd, want in (("fail-closed khi --apply", "python scripts/" + "".join(["asa_", "update"]) + ".py " + ap,
                              True),
                             ("fail-closed khi run.py", "python scripts/" + "".join(["asa_", "autopilot"])
                              + "/run.py execute", True),
                             ("fail-open khi lệnh thường", "ls -1", False)):
        saved_in, saved_out = sys.stdin, sys.stdout
        out = io.StringIO()
        evaluate = boom
        try:
            sys.stdin = io.StringIO(json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd}}))
            sys.stdout = out
            main()
        finally:
            sys.stdin, sys.stdout = saved_in, saved_out
            evaluate = real
        rec(label, '"deny"' in out.getvalue(), want)

    # Lý do chặn phải nêu rõ là chặn chính sách
    dec, why = evaluate({"tool_name": "Bash", "tool_input": {"command": "python scripts/" + "".join(
        ["asa_", "update"]) + ".py " + ap}})
    rec("lý do nêu 'CHẶN CHÍNH SÁCH, không đi vòng'", "không đi vòng" in why, True)

    print(f"[asa-write-guard] selftest: {total - bad}/{total} {'PASS' if not bad else 'FAIL'}")
    return 1 if bad else 0


def selftest_counts() -> tuple[int, int, list[str]]:
    """Chạy selftest, trả (đạt, tổng, lỗi) cho selftest_hook.py (nuốt phần in)."""
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = selftest()
    lines = buf.getvalue().splitlines()
    fails = [ln.strip() for ln in lines if ln.strip().startswith("FAIL")]
    m = re.search(r"selftest: (\d+)/(\d+)", buf.getvalue())
    passed, total = (int(m.group(1)), int(m.group(2))) if m else (0, 1)
    if rc and not fails:
        fails = ["selftest trả mã lỗi"]
    return passed, total, fails


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
