#!/usr/bin/env python3
"""Claude Code PreToolUse hook — chặn CỨNG mọi đường GHI (write/mutate) lên Google Ads.

Chính sách dự án: Google Ads chỉ READ-ONLY (pull data để phân tích). Đường ghi DUY NHẤT là
`scripts/google_ads_update.py` (đổi tCPA / ngân sách ngày / trạng thái campaign; mặc định chạy thử).
LuongTD cấp quyền 11/11/2026 (SPEC v3): máy được TẠO / TẠM DỪNG camp, ad group, ad qua executor
(writer nhân bản camp, tạo ad group + ad, đổi trạng thái ad group / ad, hạn camp) — KHÔNG BAO GIỜ
xoá; xoá (nếu thật sự cần) làm tay trên ads.google.com. Từ plan UAC Autopilot (05/11/2026):
  · executor Autopilot ghi bằng `--action-id GA-…` — chạy theo lịch trên MÁY GIỮ KHOÁ (GG, sản phẩm) của sổ khoá
    chung `autopilot-claims` (14/11/2026: không còn runner cố định), ngoài phiên Claude,
    nên hook này (chỉ sống trong phiên Claude) TỪ CHỐI mọi `--apply` kèm `--action-id`
    (kể cả lệnh đổi khung `--clone-campaign` / `--create-ad-group` / `--ad-group-status`…);
  · phiên Claude chỉ được chuyển lệnh tay của người ở chính lượt đó: `--apply` qua hook khi
    kèm ĐỦ `--product`, `--reason` và `--manual-order <handle>` — writer còn kiểm tiếp
    (lệnh đổi khung tay thì writer chỉ cho chạy thử);
  · lệnh gọi writer kèm cờ xoá (`--remove` / `--delete`) hoặc chữ trạng thái xoá → CHẶN (R_REMOVE);
    file ngoài writer chứa khoá operation xoá của payload Google Ads → CHẶN, kể cả tài liệu.
  · file ngoài writer chứa đường REST ghi ad group / ad / criterion / GoogleAdsService mutate
    hoặc khoá payload tạo / xoá → CHẶN (I2: payload ghi chỉ dựng trong writer). Mẫu chỉ khớp
    đường REST + khoá payload, không khớp tên RPC dạng `Service.Method`, nên tài liệu ghi được
    tên RPC. File giả của selftest (PKG_FAKE: `uac_autopilot/fakes.py`, `_selftests/`,
    `selftest*.py`, `autopilot_core/*selftest*`) được miễn luật này khi không chứa host Google Ads.

Hook soi BỐN loại sự kiện (cùng một `main()`; `hook_dispatch.py` gọi ở chuỗi bash + write):
  · Bash / PowerShell — lệnh shell (soi trên cả bản gốc, bản bỏ nháy/escape và bản ghép chuỗi):
      - REST mutate Google Ads; ngữ cảnh Google Ads + mutate / cờ ghi vào script chỉ-đọc;
      - `google_ads_update.py … --apply` (kể cả viết tắt `--ap`, glob tên file, tách nháy
        `--a""pply`, tên writer/cờ để trong biến hay chép writer ra file khác) thiếu cờ bắt buộc;
      - `uac_autopilot/run.py` với execute | poll | rollback | resume (kill/plan/report vẫn cho),
        kể cả `cd … && python run.py`, `./run.py`, `-m uac_autopilot.run`;
      - CÀI ĐẶT MÁY (D8, nhiều máy — không ghi quảng cáo) được CHO: `run.py install [--yes]`, `run.py uninstall
        [--yes]`, `autopilot_core/claims.py status|claim|release|heartbeat`, `machine.py show|set`,
        `autoupdate.py --check|--apply|--health`, `claims.py stop --reason`; `claims.py takeover` / `run.py install
        --takeover` chỉ khi kèm `--reason`
        (nhận lại khoá quá hạn của máy khác phải có lý do) — đồng bộ với asa_write_guard;
      - lệnh nhắc thư mục khoá `.secrets/uac-autopilot` (kể cả glob, biến, ghép chuỗi);
      - code nội tuyến (python -c, python -, heredoc, pipe vào interpreter, ghi ra file) nạp
        module google_ads_update / executor của uac_autopilot hoặc gọi hàm mutate;
      - SOI LÚC CHẠY: interpreter chạy một file có sẵn trên đĩa → đọc file đó, áp luật nội dung
        chặt (lỗ "viết script/đổi đuôi .md rồi chạy");
      - ghi/xoá sổ máy `products/*/Audited/uac-autopilot/` + `Portfolio/Audited/uac-autopilot/`
        bằng shell; `git clean -x/-X` (xoá file gitignore gồm sổ máy);
      - Codex CLI được giao việc có `--apply`/mutate.
  · Write / Edit / MultiEdit / NotebookEdit — nội dung file:
      - file chứa mutate Google Ads (REST host + :mutate, client lib, các service ghi) ngoài
        writer `scripts/google_ads_update.py` → chặn;
      - file CODE (không phải tài liệu) nạp writer, hoặc nhắc writer + `--apply`, hoặc nhắc
        `uac_autopilot/run.py` + bước ghi → chặn (trừ executor / gói uac_autopilot / file test
        theo từng luật);
      - mọi lượt ghi vào sổ máy hoặc `.secrets/uac-autopilot/`.
      Edit/MultiEdit được soi trên NỘI DUNG SAU KHI SỬA (dựng lại từ file trên đĩa).
  · mcp__codex__* — prompt giao Codex (khi settings nối matcher này vào dispatcher).

Lời miễn cho đọc-chỉ: đoạn lệnh mà chương trình là git (commit/log/diff…) hoặc lệnh đọc
(grep, rg, cat, head… không redirect, không thay thế lệnh, không pipe vào interpreter) thì
KHÔNG bị luật apply/run/import/mutate-theo-đoạn soi. Luật REST-mutate và luật thư mục khoá
vẫn soi cả lệnh.

Fail-CLOSED có điều kiện: guard ném lỗi mà bản tin có dấu hiệu nguy hiểm (`--apply`, mutate,
googleads, uac_autopilot, .secrets) → DENY. Ngoài ra fail-open (exit 0) để không vỡ lệnh thường.

Giới hạn đã biết:
- Hook soi CHỮ của lệnh/file; code đủ khéo (getattr, base64 lồng nhiều tầng, chép đổi tên rồi
  chạy ở lượt sau mà file mới không lộ dấu hiệu) vẫn có thể lọt → lớp chặn thật là quyền tài
  khoản phía Google + giấy phép HMAC trong chính hàm ghi của writer.
- Codex MCP chạy trong sandbox riêng: hook chỉ thấy PROMPT, không thấy lệnh Codex tự chạy.

Tự kiểm: python scripts/google_ads_write_guard.py --selftest
"""
from __future__ import annotations

import io
import json
import os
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

# ───────────────────────── tín hiệu lệnh shell ─────────────────────────
# Ngữ cảnh Google Ads (một trong các dấu hiệu này = lệnh đụng tới Google Ads)
GADS_CONTEXT = re.compile(
    r"google[_\-\s]?ads|googleads\.googleapis\.com|google-ads-credentials|\badwords\b",
    re.IGNORECASE,
)
# Script Google Ads CHỈ-ĐỌC trong repo (pull, oauth, funnel_decomp, change_history_ingest…)
# — mọi google_ads_*/gads_*.py TRỪ writer và chính guard này.
GADS_SCRIPT = re.compile(
    r"\b(?:google_ads|gads)_(?!update\.py|write_guard\.py)\w+\.py\b", re.IGNORECASE)

# Dấu hiệu GHI của Google Ads API: thao tác ghi của Ads API LUÔN là "mutate"
# (đường đọc dùng :search / :searchStream, KHÔNG có 'mutate' → không dính).
WRITE_SIGNAL = re.compile(
    r":mutate\b|\bmutate[A-Za-z_]*\b|\.mutate\s*\(|Mutate[A-Z][A-Za-z]*|\bmutate_[a-z]",
    re.IGNORECASE,
)
# Cờ ghi truyền vào script Google Ads chỉ-đọc (hiện KHÔNG script nào có; chặn phòng xa)
WRITE_FLAG = re.compile(
    r"--(mutate|create|write|update|remove|delete|pause|enable|disable|set[-_]?bid|"
    r"set[-_]?budget|update[-_]?budget|set[-_]?status|apply)\b",
    re.IGNORECASE,
)
REST_HOST = re.compile(r"googleads\.googleapis\.com", re.IGNORECASE)
REST_MUTATE = re.compile(r"googleads\.googleapis\.com/[^\s'\"]*:mutate", re.IGNORECASE)

# Writer: tên thật, chạy dạng module, hoặc glob che tên (google_ads_up*.py, google_ads_*.py)
UPDATE_REF = re.compile(
    r"google_ads_update\b|google_ads_[\w.]*[*?\[]|-m\s+(?:scripts\.)?google_ads_update",
    re.IGNORECASE)
# argparse cho viết tắt cờ → --ap / --app / --appl đều là --apply
APPLY_FLAG = re.compile(r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])", re.IGNORECASE)
_SEP = r"['\"]?(?:\s*,\s*|\s+|=)['\"]?"
REQ_PRODUCT = re.compile(r"(?:--product|-P)" + _SEP + r"[A-Za-z0-9][\w-]*|(?<![\w-])-P[A-Z0-9]\w*")
REQ_REASON = re.compile(r"--reason" + _SEP + r"[^\s'\"-][^\s'\"]*")
REQ_MANUAL = re.compile(r"--manual-order" + _SEP + r"[A-Za-z0-9][\w.:@-]*")
ACTION_ID = re.compile(r"(?<![\w-])--act(?:i(?:o(?:n(?:-(?:i(?:d)?)?)?)?)?)?(?![\w-])", re.IGNORECASE)

# uac_autopilot runner: lệnh ghi chỉ chạy dưới tài khoản runner, không từ phiên Claude
RUN_REF = re.compile(
    r"uac_autopilot[\\/]+(?:\.[\\/]+)*run\.py\b|-m\s+(?:scripts\.)?uac_autopilot\.run\b",
    re.IGNORECASE)
RUN_REF_TEXT = re.compile(  # trong nội dung file / prompt: cả dạng module chấm
    r"uac_autopilot[\\/]+(?:\.[\\/]+)*run\.py\b|(?:scripts\.)?uac_autopilot\.run\b",
    re.IGNORECASE)
RUN_WRITE_SUBS = {"execute", "poll", "rollback", "resume"}
RUN_SAFE_SUBS = {"kill", "plan", "report", "replay", "status", "shadow", "list", "show", "help",
                 "selftest", "check", "diff", "explain", "snapshot", "verify", "doctor",
                 # cài / gỡ lịch trên MÁY (xin / nhả khoá sổ khoá chung) — không ghi quảng cáo (D8)
                 "install", "uninstall"}
# Sổ khoá chung (autopilot_core/claims.py): takeover = nhận lại khoá QUÁ HẠN của máy khác → bắt buộc --reason
CLAIMS_REF = re.compile(r"autopilot_core[\\/]+(?:\.[\\/]+)*claims\.py\b|-m\s+(?:scripts\.)?autopilot_core\.claims\b",
                        re.IGNORECASE)
RUN_WRITE_SUB = re.compile(
    r"(?:^|[\s'\"=,\[(])(execute|poll|rollback|resume)(?=$|[\s'\",\])])", re.IGNORECASE)

# Thư mục khoá HMAC của máy: tên thật, glob/biến ở thành phần đầu, ghép chuỗi, Join-Path
SECRET_REF = re.compile(r"\.secrets[\s\\/,+'\"]*(?:uac|[^\s\\/'\",;|&()]*[*?\[{$%])",
                        re.IGNORECASE)
SECRET_BARE = re.compile(r"(?<![\\\w])\.secrets[\\/]*['\"]?(?=[\s;|&),]|$)", re.IGNORECASE)
SECRET_WALK = re.compile(
    r"(?<![\w-])(?:-[a-z]*r[a-z]*|--recursive|find|rg|tar|zip|7z|compress-archive|"
    r"robocopy|xcopy|copy-item|cpi|cp|rsync|scp)(?![\w-])|os\.walk|rglob|\bglob\b|listdir|"
    r"scandir|iterdir", re.IGNORECASE)

# Sổ máy: products/<MÃ>/Audited/uac-autopilot/ và Portfolio/Audited/uac-autopilot/
LEDGER_REF = re.compile(
    r"audited['\"]?(?:[\\/]+|\s*,\s*|\s+)['\"]?uac-autopilot|audited_dir\s*\(\s*['\"]uac-autopilot",
    re.IGNORECASE)
LEDGER_REDIRECT = re.compile(r">>?\s*['\"]?[^\s'\"]*audited[\\/]+uac-autopilot", re.IGNORECASE)

# Code nội tuyến nạp writer / executor, hoặc gọi hàm ghi
INLINE_SIGNALS = [re.compile(p, re.IGNORECASE) for p in (
    r"\bimport\s+(?:scripts\.)?google_ads_update\b",
    r"\bfrom\s+(?:scripts\.)?google_ads_update\s+import\b",
    r"\bfrom\s+scripts\s+import\s+[^\n;]*\bgoogle_ads_update\b",
    r"(?:__import__|import_module)\s*\(\s*['\"]?\s*(?:scripts\.)?google_ads_update",
    r"(?:run_path|run_module|spec_from_file_location|SourceFileLoader|load_source)"
    r"\s*\([^)]*google_ads_update",
    r"\bexec\s*\(\s*(?:compile\s*\(\s*)?open\s*\([^)]*google_ads_update",
    r"uac_autopilot\s*\.\s*executor\b",
    r"\bfrom\s+(?:scripts\.)?uac_autopilot\s+import\s+[^\n;]*\bexecutor\b",
    r"(?:__import__|import_module)\s*\(\s*['\"]?\s*(?:scripts\.)?uac_autopilot",
    r"\bmutate_one\s*\(",
    r"\bmutate\s*\(",
)]
WRITER_IMPORT = INLINE_SIGNALS[:6]
EXECUTOR_IMPORT = INLINE_SIGNALS[6:9]
UAC_IMPORT = re.compile(r"\b(?:from|import)\s+(?:scripts\.)?uac_autopilot\b", re.IGNORECASE)
UAC_WRITE_WORD = re.compile(r"\b(?:executor|execute|poll|rollback|resume)\b", re.IGNORECASE)
INLINE_RUNNER = re.compile(r"run_path|run_module|subprocess|os\.system|popen|\bexec|spawn|"
                           r"\bargv\b|__main__|\bimport\b|start-process|invoke-expression|\biex\b",
                           re.IGNORECASE)
INLINE_DECODE = re.compile(r"b64decode|frombase64string|codecs\.decode|bytes\.fromhex|"
                           r"\bzlib\b|marshal\.loads", re.IGNORECASE)
INLINE_EVAL = re.compile(r"\b(?:exec|eval|iex|invoke-expression|compile)\b", re.IGNORECASE)

# Lệnh chỉ đọc — đoạn lệnh do chúng chạy (không redirect, không thay thế lệnh) được miễn
READONLY = {"grep", "egrep", "fgrep", "rg", "findstr", "select-string", "sls", "wc", "ls",
            "dir", "head", "tail", "cat", "type", "get-content", "gc", "less", "more", "echo",
            "printf", "write-output", "write-host", "test-path", "get-childitem", "gci"}
GIT_RISKY_SUB = {"rebase", "bisect", "submodule", "filter-branch", "filter-repo", "difftool",
                 "mergetool", "daemon", "clean", "-c", "--exec-path", "--config-env"}
INTERP_PREFIX = ("python", "py", "pythonw", "bash", "sh", "zsh", "dash", "ksh", "pwsh",
                 "powershell", "iex", "invoke-expression", "node", "deno", "bun", "cmd", "xargs",
                 "perl", "ruby", "env", "source", "uv", "codex", "npx", "pnpm", "bunx", "eval",
                 "nohup", "start-process", "start")
# Interpreter thật (chạy một file/module) — dùng để tìm file đích mà soi lúc chạy
REAL_INTERP = ("python", "py", "pythonw", "bash", "sh", "zsh", "dash", "ksh", "pwsh",
               "powershell", "node", "deno", "bun", "perl", "ruby", "source", ".")
RUNNER_WRAP = {"uv", "poetry", "pipenv", "pdm", "hatch", "rye", "npm", "pnpm", "yarn"}
INLINE_CODE_FLAGS = {"-c", "-", "-command", "-encodedcommand", "-enc", "-ec", "-e", "/c", "/k",
                     "--eval", "-p", "--print"}
LEDGER_WRITE_PROGS = {"rm", "rmdir", "mv", "tee", "truncate", "shred", "remove-item", "ri",
                      "del", "erase", "rd", "set-content", "sc", "add-content", "ac", "out-file",
                      "clear-content", "clc", "move-item", "mi", "new-item", "ni",
                      "rename-item", "ren", "rni", "find", "unlink"}
LEDGER_COPY_PROGS = {"cp", "copy", "copy-item", "cpi", "rsync", "robocopy", "xcopy"}
CD_PROGS = {"cd", "pushd", "set-location", "sl", "chdir", "push-location"}

# ───────────────────────── tín hiệu nội dung file ─────────────────────────
# Viết bằng lớp ký tự để chính file guard không chứa nguyên văn các mẫu (tự chặn khi sửa).
CONTENT_SIGNALS = [re.compile(p, re.IGNORECASE) for p in (
    r"mutate_[c]ampaign",
    r"Campaign[B]udgetService",
    r"campaign(?:s|Budgets):mutate",
)]
CONTENT_LIB = re.compile(r"google[.]ads[.]googleads", re.IGNORECASE)
CONTENT_LIB_CALL = re.compile(r"\.mutate\s*\(|\bmutate_\w+\s*\(", re.IGNORECASE)
CONTENT_CALL = re.compile(r"\bmutate(?:_one)?\s*\(", re.IGNORECASE)
# SPEC v3 (I2, LuongTD 11/11/2026) — THÊM, không nới CONTENT_SIGNALS: đường REST ghi ad group / ad group ad / criterion /
# GoogleAdsService mutate và khoá payload tạo / xoá ở file ngoài writer. Chỉ khớp đường REST + khoá payload, KHÔNG khớp tên
# RPC dạng `Service.Method`. Lớp ký tự để chính file guard không chứa nguyên văn mẫu.
_OP_KINDS = (r"(?:campaign|campaignBudget|campaignCriterion|campaignAsset|adGroup|adGroupAd|adGroupCriterion|"
             r"adGroupAsset|asset)")
STRUCT_SIGNALS = [re.compile(p, re.IGNORECASE) for p in (
    r"\b(?:adGroup(?:Ad|Asset)?s|adGroupCriteria|campaignCriteria|googleAds)[:]mutate\b",
    r"['\"]" + _OP_KINDS + r"[O]peration['\"]\s*:\s*\{\s*['\"](?:creat[e]|remov[e])['\"]",
    r"['\"]mutate[O]perations['\"]\s*:",
)]
# Không bao giờ xoá (R_REMOVE): khoá operation xoá của payload Google Ads (JSON / dict / client lib) — mọi file ngoài
# writer, kể cả tài liệu; PKG_FAKE KHÔNG được miễn (ca selftest dựng khoá bằng ghép chuỗi).
REMOVE_SIGNALS = [re.compile(p, re.IGNORECASE) for p in (
    r"['\"]" + _OP_KINDS + r"[O]peration['\"]\s*:\s*\{\s*['\"]remov[e]['\"]",
    r"operation\w*\s*\.\s*remov[e]\s*=",
)]
REMOVE_FLAG = re.compile(r"(?<![\w-])--(?:remov|delet)[\w-]*", re.IGNORECASE)
REMOVED_WORD = re.compile(r"\bREMOVE[D]\b")
# File giả của selftest UAC (khuôn asa_write_guard.PKG_FAKE): miễn STRUCT_SIGNALS khi file KHÔNG chứa host Google Ads
PKG_FAKE = re.compile(r"^scripts/(?:uac_autopilot/(?:fakes\.py$|_selftests/|selftest[^/]*\.py$)|"
                      r"autopilot_core/[^/]*selftest[^/]*$)", re.IGNORECASE)

WRITER_REL = "scripts/google_ads_update.py"
EXECUTOR_REL = "scripts/uac_autopilot/executor.py"
GUARD_REL = "scripts/google_ads_write_guard.py"
UAC_PKG = "scripts/uac_autopilot/"
TEST_FILE = re.compile(r"(?:^|/)(?:test_[^/]*|[^/]*_test|selftest[^/]*)\.py$|(?:^|/)tests?/",
                       re.IGNORECASE)
# Đuôi TÀI LIỆU / dữ liệu: lúc GHI chỉ áp luật mutate; lúc CHẠY (python x.md) vẫn soi chặt.
DOC_EXT = {".md", ".markdown", ".txt", ".rst", ".html", ".htm", ".csv", ".tsv", ".json",
           ".jsonl", ".log", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".svg", ".xml"}
PROTECTED_PATHS = [
    (re.compile(r"(?:^|/)(?:products/[^/]+|portfolio)/audited/uac-autopilot(?:/|$)",
                re.IGNORECASE),
     "sổ máy UAC Autopilot (chỉ tiến trình Autopilot của máy ghi thêm, có chuỗi băm chống sửa)"),
    (re.compile(r"(?:^|/)\.secrets/uac-autopilot(?:/|$)", re.IGNORECASE),
     "thư mục khoá HMAC của máy `.secrets/uac-autopilot/`"),
]
MAX_INSPECT = 3_000_000  # byte — file lớn hơn thì không đọc khi soi lúc chạy

# Dấu hiệu nguy hiểm: guard (hoặc dispatcher) hỏng mà bản tin khớp → DENY. hook_dispatch.py
# giữ một bản y hệt (không import được guard khi guard hỏng) — selftest so khớp hai bản.
DANGER_PATTERN = (r"(?<![\w-])--ap(?:p(?:ly?)?)?(?![\w-])|mutate|googleads|uac[_-]autopilot"
                  r"|\.secrets")
_FAILCLOSE = re.compile(DANGER_PATTERN, re.IGNORECASE)

# ───────────────────────── lý do chặn ─────────────────────────
_FOOT = ("• Kéo data: google_ads_pull.py (đọc, không mutate) — không bị chặn.\n"
         "• Đổi tCPA / ngân sách ngày / trạng thái campaign ĐANG CÓ theo lệnh tay của người ở "
         "chính lượt này: scripts/google_ads_update.py (mặc định chạy thử; ghi thật cần --apply "
         "+ --product + --reason + --manual-order <handle>).\n"
         "• Tạo MỘT campaign App thử (luôn PAUSED) theo lệnh tay: scripts/google_ads_update.py "
         "--create-test-campaign (mặc định chạy thử; ghi thật cần --apply + --product + --reason + "
         "--manual-order <handle>).\n"
         "• Máy được tạo / tạm dừng camp, ad group, ad qua executor Autopilot (LuongTD 11/11/2026) — "
         "lệnh đổi khung của writer chỉ ghi thật trên máy giữ khoá; phiên Claude chỉ chạy thử.\n"
         "• KHÔNG BAO GIỜ xoá qua repo này: xoá (nếu thật sự cần) làm tay trên ads.google.com.")
R_MUTATE = ("⛔ GHI Google Ads bị CHẶN CỨNG (chính sách dự án: Google Ads chỉ READ-ONLY, trừ một đường).\n"
            "Lệnh này có dấu hiệu ghi/mutate lên Google Ads (tạo/sửa/xoá ad, đổi bid/budget/status) "
            "— thao tác tiêu tiền / đổi tài khoản thật.\n" + _FOOT)
R_APPLY = ("⛔ `google_ads_update.py --apply` bị CHẶN: thiếu {missing}.\n"
           "Ghi thật từ phiên Claude chỉ là lệnh tay của người ở chính lượt này: kèm --product <MÃ>, "
           "--reason \"…\" và --manual-order <handle người ra lệnh>. Chạy thử (không --apply) "
           "không bị chặn.")
R_APPLY_ACTION = ("⛔ `google_ads_update.py --apply --action-id …` bị CHẶN trong phiên Claude: "
                  "action-id là đường của executor Autopilot chạy theo lịch trên máy giữ khoá (ngoài phiên). "
                  "Lệnh tay của người: dùng --manual-order <handle> kèm --product và --reason.")
R_APPLY_SPLIT = ("⛔ Lệnh nhắc writer Google Ads và `--apply` ở hai chỗ khác nhau (tên writer/cờ "
                 "để trong biến, chép writer ra file khác…) bị CHẶN. Gọi thẳng "
                 "scripts/google_ads_update.py với đủ cờ trong CÙNG một lệnh.")
R_RUN = ("⛔ `uac_autopilot run.py {sub}` bị CHẶN từ phiên Claude: bước ghi/hoàn của Autopilot chỉ "
         "chạy theo lịch (Task Scheduler) trên máy giữ khoá sản phẩm. Phiên Claude được chạy plan/report/replay/"
         "status, `kill` (phanh khẩn) và cài/gỡ máy (`install` / `uninstall`).")
R_TAKEOVER = ("⛔ Nhận lại khoá Autopilot QUÁ HẠN của máy khác (`takeover`) bị CHẶN khi thiếu `--reason \"…\"`: "
              "ghi rõ vì sao máy kia không chạy nữa (sổ khoá lưu lý do để người sau đối chiếu).")
R_SECRET = ("⛔ Lệnh nhắc tới thư mục khoá `.secrets/uac-autopilot` (hoặc quét/glob `.secrets`) bị "
            "CHẶN: khoá ký giấy phép ghi chỉ dành cho tiến trình Autopilot của máy, phiên Claude không "
            "đọc/ghi/liệt kê.")
R_INLINE = ("⛔ Code nội tuyến nạp writer Google Ads / executor Autopilot, gọi hàm mutate, chạy "
            "`--apply` hay giải mã rồi thực thi bị CHẶN (lỗ `python -c` / heredoc / pipe). Muốn "
            "đổi camp: dùng CLI scripts/google_ads_update.py với đủ cờ duyệt.")
R_LEDGER = ("⛔ Ghi/xoá/di chuyển sổ máy UAC Autopilot bằng shell bị CHẶN: sổ chỉ do tiến trình Autopilot "
            "của máy ghi thêm (có chuỗi băm). Đọc thì được.")
R_GITCLEAN = ("⛔ `git clean -x/-X` bị CHẶN: lệnh này xoá cả file gitignore, gồm sổ máy UAC "
              "Autopilot và thư mục khoá. Xoá đích danh file cần xoá.")
R_CODEX = ("⛔ Giao Codex việc có `--apply` / mutate Google Ads / bước ghi Autopilot bị CHẶN: "
           "Codex chạy ngoài hook, không được ghi tài khoản quảng cáo thật.")
R_EXEC_FILE = ("⛔ Chạy file {path} bị CHẶN: {why}\nĐường ghi duy nhất là CLI "
               "scripts/google_ads_update.py — không viết script khác rồi chạy để đi vòng.")
R_WRITE_MUTATE = ("⛔ Ghi file chứa lệnh mutate Google Ads bị CHẶN ({path}).\n"
                  "Đường ghi duy nhất là scripts/google_ads_update.py — script mới không được tự "
                  "gọi hàm mutate — lỗ \"viết script rồi chạy\". Cần đổi camp: gọi CLI writer.")
R_WRITE_IMPORT = ("⛔ Ghi file nạp writer Google Ads / executor Autopilot bị CHẶN ({path}).\n"
                  "Chỉ executor Autopilot (scripts/uac_autopilot/executor.py) được gọi hàm ghi của "
                  "writer; file khác trong gói uac_autopilot và file test chỉ được nạp, không gọi.")
R_WRITE_APPLY = ("⛔ Ghi file CODE gọi writer Google Ads kèm `--apply` bị CHẶN ({path}).\n"
                 "Script không được tự chạy writer ghi thật — lỗ \"viết script rồi chạy\".")
R_WRITE_RUN = ("⛔ Ghi file CODE gọi `uac_autopilot run.py` bước ghi (execute/poll/rollback/resume) "
               "bị CHẶN ({path}). Bước ghi chỉ chạy theo lịch trên máy giữ khoá.")
R_WRITE_PROTECTED = "⛔ Ghi/sửa {what} bị CHẶN ({path})."
R_REMOVE = ("⛔ XOÁ trên Google Ads bị CHẶN CỨNG (LuongTD 11/11/2026: máy không bao giờ xoá camp, ad group, ad, "
            "criterion — muốn gỡ thì TẠM DỪNG để giữ lịch sử).\nLệnh gọi writer có cờ xoá (--remove / --delete) "
            "hoặc chữ trạng thái xoá. Xoá (nếu thật sự cần) làm tay trên ads.google.com.")
R_WRITE_REMOVE = ("⛔ Ghi file chứa khoá operation XOÁ của payload Google Ads bị CHẶN ({path}) — kể cả tài liệu.\n"
                  "Máy không bao giờ xoá (LuongTD 11/11/2026). Ca selftest cần khoá này thì dựng bằng ghép chuỗi; "
                  "tài liệu mô tả bằng chữ.")
R_WRITE_STRUCT = ("⛔ Ghi file chứa đường REST / khoá payload ghi đổi khung Google Ads (ad group, ad, criterion, "
                  "GoogleAdsService mutate) bị CHẶN ({path}).\nPayload ghi chỉ dựng trong "
                  "scripts/google_ads_update.py; engine chỉ dựng tệp spec JSON (dữ liệu). Tài liệu: ghi tên RPC "
                  "dạng Service.Method (vd AdGroupService.MutateAdGroups), không chép đường REST.")
R_FAIL_CLOSED = ("⛔ google_ads_write_guard gặp lỗi nội bộ khi soi một lượt có dấu hiệu ghi Google "
                 "Ads / Autopilot → CHẶN phòng xa (fail-closed). Sửa guard rồi chạy lại.")

_WHY = {R_WRITE_MUTATE: "file chứa lệnh mutate Google Ads.",
        R_WRITE_IMPORT: "file nạp writer/executor rồi gọi hàm ghi.",
        R_WRITE_APPLY: "file gọi writer Google Ads kèm --apply.",
        R_WRITE_RUN: "file gọi bước ghi của uac_autopilot run.py.",
        R_WRITE_REMOVE: "file chứa khoá operation xoá của Google Ads.",
        R_WRITE_STRUCT: "file chứa đường REST / payload ghi đổi khung Google Ads."}


# ───────────────────────── chuẩn hoá chữ ─────────────────────────
def _join(s: str) -> str:
    """Ghép chuỗi literal nối bằng `+`: 'google_ads_' + 'update' → 'google_ads_update'."""
    return re.sub(r"(['\"])\s*\+\s*(['\"])", "", s)


def _dequote(s: str, ps: bool = False) -> str:
    """Bỏ nháy + ký tự escape như shell làm: --a""pply / --\\apply / --ap`ply → --apply."""
    s = s.replace('"', "").replace("'", "").replace("^", "")
    if ps:
        return s.replace("`", "")
    return re.sub(r"\\(?=[A-Za-z0-9_-])", "", s)


def _forms(s: str, ps: bool = False) -> tuple:
    j = _join(s)
    return (s, j, _dequote(j, ps))


def _any(rx, texts) -> bool:
    return any(rx.search(t) for t in texts)


# ───────────────────────── tách lệnh shell ─────────────────────────
_HEREDOC = re.compile(r"(?<!<)<<(-|~)?[ \t]*(['\"]?)([A-Za-z_][\w.-]*)\2")
_HERESTR = re.compile(r"@(['\"])[ \t]*\r?\n(.*?)\r?\n[ \t]*\1@", re.DOTALL)


def _clean_body(body: str, literal: bool) -> str:
    """Thân heredoc/here-string → một dòng không dấu nháy, không ký tự tách lệnh."""
    s = re.sub(r"[\r\n;|&'\"<>]", " ", body)
    if literal:  # nội dung là chữ thuần: `…` và $( không thực thi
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
    """Tách đối số như shell (bỏ nháy/escape). Lỗi cú pháp → tách thô trên bản bỏ nháy."""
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
    if i >= len(toks):
        return ""
    return _base(toks[i])


def _git_sub(seg: str) -> str:
    toks = _tokens(seg)
    try:
        i = [_base(t) for t in toks].index("git") + 1
    except ValueError:
        return ""
    while i < len(toks):
        t = toks[i]
        if t == "-C" or t == "--git-dir" or t == "--work-tree":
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


def _unquoted(seg: str) -> str:
    return re.sub(r"'[^']*'", " ", seg)


def _has_redirect(seg: str) -> bool:
    s = re.sub(r"'[^']*'|\"[^\"]*\"", " ", seg)
    s = re.sub(r"\d?>&\d|&>\s*/dev/null|\d?>>?\s*(?:/dev/null|\$null|nul\b)", " ", s,
               flags=re.IGNORECASE)
    return ">" in s


def _has_subst(seg: str, ps: bool) -> bool:
    s = _unquoted(seg)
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
    """Đoạn chạy CODE nội tuyến (python -c / - / heredoc / pipe / pwsh -Command)."""
    if pipe_interp or "<<" in seg:
        return True
    return any(_is_interp(_base(a)) for a in argv) and \
        any(a.lower() in INLINE_CODE_FLAGS for a in argv)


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
    """Bước con của run.py: bước an toàn đứng đầu → cho; còn lại có bước ghi → chặn."""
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
    for t in rest:
        if t.lower() in RUN_WRITE_SUBS:
            return t.lower()
    return None


def _takeover_without_reason(argv: list, dq: str) -> bool:
    """`claims.py takeover …` hoặc `run.py … install --takeover …` mà KHÔNG có `--reason <chữ>` (D8)."""
    low = [t.lower() for t in argv]
    claims_hit = bool(CLAIMS_REF.search(dq.replace("\\", "/"))) and "takeover" in low
    run_hit = any(re.search(r"uac_autopilot/+(?:\./+)*run\.py$", t.replace("\\", "/").lower()) for t in argv) \
        and "--takeover" in low
    if not (claims_hit or run_hit):
        return False
    return not REQ_REASON.search(dq)


def _run_write_sub(argv: list, cwd: str):
    for i, t in enumerate(argv):
        tn = t.replace("\\", "/")
        rest = None
        if tn.lower().endswith("run.py"):
            low = tn.lower()
            if re.search(r"uac_autopilot/+(?:\./+)*run\.py$", low) or \
                    _resolve(cwd, tn).lower().endswith("/uac_autopilot/run.py"):
                rest = argv[i + 1:]
        elif t == "-m" and i + 1 < len(argv) and \
                re.fullmatch(r"(?:scripts\.)?uac_autopilot\.run", argv[i + 1], re.IGNORECASE):
            rest = argv[i + 2:]
        if rest is not None:
            sub = _run_sub_of(rest)
            if sub:
                return sub
    return None


def _exec_targets(argv: list, cwd: str) -> list:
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


def _segment_mutate(texts) -> bool:
    """Luật cũ theo đoạn: ngữ cảnh Google Ads + mutate / cờ ghi vào script chỉ-đọc."""
    if _any(GADS_CONTEXT, texts) and _any(WRITE_SIGNAL, texts):
        return True
    return _any(GADS_SCRIPT, texts) and _any(WRITE_FLAG, texts)


def _check_segment(seg: str, pipe_interp: bool, ps: bool, cwd: str = "", depth: int = 0):
    if _benign(seg, pipe_interp, ps):
        return None
    prog = _program(seg)
    toks = _tokens(seg)
    texts = _forms(seg, ps)
    dq = texts[2]
    argv = _argv(_join(seg), ps)
    if _segment_mutate(texts):
        return R_MUTATE
    if _any(UPDATE_REF, texts) and (_any(REMOVE_FLAG, texts) or _any(REMOVED_WORD, texts)):
        return R_REMOVE
    if prog in {"codex"} or (prog in {"npx", "pnpm", "bunx"} and any("codex" in t for t in toks[:3])):
        if _any(APPLY_FLAG, texts) or re.search(r"mutate", seg, re.IGNORECASE) \
                or RUN_REF_TEXT.search(dq):
            return R_CODEX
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
        return R_RUN.format(sub=sub)
    if _takeover_without_reason(argv, dq):
        return R_TAKEOVER
    inline = _inline_code(seg, argv, pipe_interp)
    if _inline_ctx(seg, prog, pipe_interp):
        if any(_any(p, texts) for p in INLINE_SIGNALS):
            return R_INLINE
        if _any(UAC_IMPORT, texts) and _any(UAC_WRITE_WORD, texts):
            return R_INLINE
    if inline:
        if _any(APPLY_FLAG, texts) and _any(INLINE_RUNNER, texts):
            return R_INLINE
        if _any(INLINE_DECODE, texts) and _any(INLINE_EVAL, texts):
            return R_INLINE
    if any(a.lower() in {"-encodedcommand", "-enc", "-ec"} for a in argv) and \
            prog in {"pwsh", "powershell"}:
        return R_INLINE
    targets, var_target = _exec_targets(argv, cwd)
    if var_target and _any(APPLY_FLAG, texts):
        return R_APPLY_SPLIT
    if _any(LEDGER_REF, texts):
        last = toks[-1] if toks else ""
        if (_any(LEDGER_REDIRECT, texts) or prog in LEDGER_WRITE_PROGS
                or (prog == "sed" and re.search(r"\s-i", seg))
                or (prog in LEDGER_COPY_PROGS and LEDGER_REF.search(last.replace("\\", "/")))
                or (_is_interp(prog) and re.search(r"\bopen\s*\(|write|unlink|remove|rename|rmtree",
                                                   seg, re.IGNORECASE))):
            return R_LEDGER
    if any(_is_real_interp(_base(a)) for a in argv) or targets:
        reason = _inspect_exec(argv, cwd)
        if reason:
            return reason
    # Chuỗi lồng (bash -c "…", pwsh -Command "…", "$(…)") → soi đệ quy như một lệnh riêng
    if depth < 3:
        for a in argv:
            if len(a) > 3 and re.search(r"[\s;|&]", a.strip()):
                inner = re.sub(r"\$\(|`|<\(|>\(|\)", " ; ", a)
                reason = check_command(inner, ps, cwd, depth + 1)
                if reason:
                    return reason
    return None


def _cd_target(stmt: list, ps: bool, cwd: str):
    if len(stmt) != 1 or _program(stmt[0]) not in CD_PROGS:
        return None
    args = [a for a in _argv(stmt[0], ps)[1:] if not a.startswith("-")]
    if not args or args[0].startswith(("$", "%", "~")):
        return None
    return _resolve(cwd, args[0])


def is_gads_write(command: str) -> bool:
    """Luật cả lệnh: REST mutate Google Ads (soi cả bản ghép chuỗi / bỏ nháy)."""
    for t in _forms(command):
        if REST_MUTATE.search(t) or (REST_HOST.search(t) and WRITE_SIGNAL.search(t)):
            return True
    return False


def _secret_hit(command: str, ps: bool) -> bool:
    texts = _forms(command, ps)
    if _any(SECRET_REF, texts):
        return True
    return _any(SECRET_BARE, texts) and _any(SECRET_WALK, texts)


def check_command(command: str, ps: bool = False, cwd: str = "", depth: int = 0):
    """Trả lý do chặn (str) hoặc None."""
    cwd = cwd or str(ROOT)
    if _secret_hit(command, ps):
        return R_SECRET
    if is_gads_write(command):
        return R_MUTATE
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
        return R_APPLY_SPLIT   # writer ở một đoạn, --apply ở đoạn khác (biến, chép file…)
    if ledger_any and var_write:
        return R_LEDGER
    return None


# ───────────────────────── soi nội dung file ─────────────────────────
def _norm(p: str) -> str:
    return os.path.normpath(p).replace("\\", "/")


def _rel_paths(file_path: str, cwd: str) -> list:
    """Các dạng đường dẫn để so: tuyệt đối + tương đối với gốc repo / cwd của phiên."""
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


def _texts_low(text: str):
    """(các dạng chữ, bản thường gộp) — bản thường dùng lọc nhanh trước khi chạy regex
    (file lớn ~85 KB: mỗi regex vài ms, lọc chuỗi con chỉ vài µs)."""
    texts = (text, _join(text))
    return texts, (texts[0] + "\n" + texts[1]).lower() if texts[1] != text else text.lower()


def content_violation(text: str, _pre=None):
    """'mutate' | 'import' | None — loại tín hiệu ghi Google Ads trong nội dung file."""
    texts, low = _pre or _texts_low(text)
    if "mutate" in low or "budgetservice" in low:
        for t in texts:
            if ("googleapis" in low and REST_HOST.search(t)
                    and re.search(r":mutate\b", t, re.IGNORECASE)) \
                    or any(p.search(t) for p in CONTENT_SIGNALS) \
                    or ("google.ads." in low and CONTENT_LIB.search(t)
                        and CONTENT_LIB_CALL.search(t)):
                return "mutate"
    pats = (WRITER_IMPORT if "google_ads_update" in low else []) + \
        (EXECUTOR_IMPORT if "uac_autopilot" in low else [])
    if pats and "mutate" in low:
        for t in texts:
            if any(p.search(t) for p in pats) and CONTENT_CALL.search(t):
                return "import"
    return None


def file_violation(text: str, rels, strict: bool):
    """Lý do chặn cho NỘI DUNG một file (lúc ghi hoặc lúc chạy), hoặc None.

    strict = file code (lúc ghi) hoặc file đang bị đem ra chạy: thêm luật nạp-writer,
    writer + --apply, run.py + bước ghi.
    """
    rels = {r.lower() for r in rels}
    if WRITER_REL in rels:
        return None
    in_pkg = any(r.startswith(UAC_PKG) for r in rels)
    is_test = any(TEST_FILE.search(r) for r in rels)
    is_exec = EXECUTOR_REL in rels
    is_guard = GUARD_REL in rels
    pre = _texts_low(text)
    texts, low = pre
    if "remov" in low and any(p.search(t) for p in REMOVE_SIGNALS for t in texts):
        return R_WRITE_REMOVE                       # mọi file ngoài writer, kể cả tài liệu và PKG_FAKE
    kind = content_violation(text, pre)
    if kind == "mutate":
        return R_WRITE_MUTATE
    if ("mutate" in low or "operation" in low) and any(p.search(t) for p in STRUCT_SIGNALS for t in texts):
        is_fake = any(PKG_FAKE.search(r) for r in rels) and not any(REST_HOST.search(t) for t in texts)
        if not is_fake:
            return R_WRITE_STRUCT
    has_writer = "google_ads_update" in low
    if kind == "import" and not is_exec:
        writer_call = has_writer and any(_any(p, texts) for p in WRITER_IMPORT)
        if writer_call or not is_test:   # test được nạp executor + client giả; không được gọi writer
            return R_WRITE_IMPORT
    if not strict or is_guard:
        return None
    if has_writer and not (is_exec or in_pkg or is_test) and \
            any(_any(p, texts) for p in WRITER_IMPORT):
        return R_WRITE_IMPORT
    if "google_ads_" in low and "--ap" in low and not is_exec and \
            _any(UPDATE_REF, texts) and _any(APPLY_FLAG, texts):
        return R_WRITE_APPLY
    if "uac_autopilot" in low and not (in_pkg or is_test) and \
            any(w in low for w in RUN_WRITE_SUBS) and \
            _any(RUN_REF_TEXT, texts) and _any(RUN_WRITE_SUB, texts):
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
    if WRITER_REL in {f.lower() for f in forms}:
        return None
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
    if _secret_hit(text, False):
        return R_SECRET
    texts = _forms(text)
    if _any(APPLY_FLAG, texts) or _any(REST_MUTATE, texts) or \
            (_any(GADS_CONTEXT, texts) and _any(WRITE_SIGNAL, texts)):
        return R_CODEX
    if _any(RUN_REF_TEXT, texts) and _any(RUN_WRITE_SUB, texts):
        return R_CODEX
    return None


def evaluate(event: dict):
    """Lý do chặn cho một bản tin hook, hoặc None."""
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
        event = json.loads(raw)
        reason = evaluate(event)
        if reason:
            _deny(reason, (event or {}).get("hook_event_name") or "PreToolUse")
        return 0
    except Exception:
        # fail-CLOSED khi lượt này có dấu hiệu nguy hiểm; còn lại fail-open
        if _FAILCLOSE.search(raw or ""):
            _deny(R_FAIL_CLOSED)
        return 0


# ───────────────────────── tự kiểm ─────────────────────────
def selftest() -> int:
    global evaluate
    import tempfile

    # Ghép chuỗi bằng join để chính file này không chứa nguyên văn mẫu bị chặn (kể cả sau _join).
    def J(*parts):
        return "".join(parts)

    H = J("googleads", ".googleapis.com")
    MU = J("mu", "tate")
    IMP = J("im", "port")
    UPD = J("google_ads_", "update")
    UAC = J("uac_", "autopilot")
    AP = J("--ap", "ply")
    SEC = J(".sec", "rets")
    WR = "scripts/" + UPD + ".py"
    RUN = "scripts/" + UAC + "/run.py"
    U = "python " + WR + " --account 1234567890 --campaign-id 42"
    OK_FLAGS = ' --product ZZ --reason "ha tCPA theo plan"'
    ledger = "products/ZZ/Audited/uac-autopilot/ledger/2026-11.jsonl"

    def B(cmd, ps=False):
        return {"tool_name": "PowerShell" if ps else "Bash", "tool_input": {"command": cmd},
                "cwd": str(ROOT)}

    def W(path, content):
        return {"tool_name": "Write", "tool_input": {"file_path": path, "content": content},
                "cwd": str(ROOT)}

    cases = [
        # ── cho qua ──
        ("git status", B("git status"), False),
        ("pull đọc", B("python scripts/google_ads_pull.py --product ZZ --preset campaign_daily "
                       "--out tmp/x"), False),
        ("update chạy thử", B(U + " --target-cpa 5000"), False),
        ("update --apply đủ cờ manual-order", B(U + " --status PAUSED " + AP + OK_FLAGS
                                                + " --manual-order bob"), False),
        ("update --apply -P alias", B(U + " " + AP + ' -P ZZ --reason x --manual-order bob'), False),
        ("run.py plan", B("python " + RUN + " --product ZZ plan --dry-run"), False),
        ("run.py kill", B("python " + RUN + " kill --reason test"), False),
        ("run.py report --since execute", B("python " + RUN + " report --since execute"), False),
        ("pytest uac -k poll", B("python -m pytest scripts/" + UAC + "/ -k poll"), False),
        ("pytest dir resume", B("pytest scripts/" + UAC + " -k resume"), False),
        ("-m selftest --only rollback", B("python -m scripts." + UAC + ".selftest --only rollback"),
         False),
        ("commit message nhắc --apply", B('git commit -m "feat(guard): chặn ' + UPD + '.py '
                                          + AP + ' thiếu action-id"'), False),
        ("commit message nhắc google ads mutate", B('git commit -m "docs: google ads ' + MU
                                                    + ' guard"'), False),
        ("commit heredoc nhắc --apply + import",
         B("git commit -m \"$(cat <<'EOF'\nfeat: chặn python -c " + IMP + " " + UPD + "\n\n"
           "python " + WR + " " + AP + "; run.py execute\nEOF\n)\""), False),
        ("grep mutate trên writer", B("grep -rn " + MU + " " + WR), False),
        ("grep execute", B('grep -rn "def execute" scripts/' + UAC + '/'), False),
        ("meta --apply", B("python scripts/meta_ads_update.py " + AP + " --ad-id 1"), False),
        ("pull rồi meta --apply", B("python scripts/google_ads_pull.py --product ZZ; "
                                    "python scripts/meta_ads_update.py " + AP), False),
        ("pull rồi data_access --write", B("python scripts/google_ads_pull.py --product ZZ && "
                                           "python scripts/data_access.py --product ZZ --write"),
         False),
        ("python -c đọc pull", B('python -c "' + IMP + ' google_ads_pull; print(1)"'), False),
        ("curl searchStream", B("curl -X POST https://" + H + "/v21/customers/1/googleAds:searchStream"),
         False),
        ("PowerShell update chạy thử", B(r"python scripts\google_ads_update.py --account 1 "
                                         r"--campaign-id 2 --status PAUSED", ps=True), False),
        ("PowerShell commit here-string",
         B("git commit -m @'\nfix: " + UPD + ".py " + AP + "\n'@", ps=True), False),
        ("selftest guard", B("python scripts/google_ads_write_guard.py --selftest"), False),
        ("selftest dispatcher", B("python scripts/hook_dispatch.py --selftest"), False),
        ("chạy writer selftest", B("python " + WR + " --selftest"), False),
        ("đọc file .secrets khác", B("cat " + SEC + "/pbi_session_state.json"), False),
        ("ls sổ máy", B("ls products/ZZ/Audited/uac-autopilot/ledger/"), False),
        ("cp sổ máy ra ngoài", B("cp " + ledger + " tmp/x.jsonl"), False),
        ("Write report thường", W("Reports/x.md", "# Báo cáo\nCPI giảm.\n"), False),
        ("Write doc ví dụ writer --apply", W("docs/x.md", "Lệnh: python " + WR + " ... " + AP
                                             + " --product <MÃ> --reason ...\n"), False),
        ("Write writer có mutate", W(WR, "url = f'https://" + H + "/v21/customers/1/campaigns:"
                                     + MU + "'"), False),
        ("Write executor gọi writer", W("scripts/" + UAC + "/executor.py",
                                        "from " + UPD + " " + IMP + " " + MU + "_one\n" + MU
                                        + "_one(c, op)\n"), False),
        ("Write guards.py nạp hằng số writer", W("scripts/" + UAC + "/guards.py",
                                                 "from " + UPD + " " + IMP + " MAX_STEP\n"), False),
        ("Write test client giả", W("scripts/" + UAC + "/test_executor.py",
                                    "from scripts." + UAC + " " + IMP + " executor\n"
                                    "def fake(op):\n    return client." + MU + "(op)\n"), False),
        ("Write run.py khai bước con", W(RUN, "SUBS = ['plan','execute','poll','rollback']\n"),
         False),
        # ── cài / gỡ máy (D8 nhiều máy, 14/11/2026): không ghi quảng cáo → cho qua; takeover phải có --reason ──
        ("run.py install (in kế hoạch)", B("python " + RUN + " --product ZZ install"), False),
        ("run.py install --yes", B("python " + RUN + " --product ZZ install --yes"), False),
        ("run.py install --yes --mailbox --handle", B("python " + RUN + " --product ZZ install --yes --mailbox zz-bot "
                                                      "--handle ZzOwner"), False),
        ("run.py install --yes --takeover --reason", B("python " + RUN + ' --product ZZ install --yes --takeover '
                                                       '--reason "máy cũ hỏng ổ"'), False),
        ("run.py uninstall --yes (lý do nhắc chữ execute)", B("python " + RUN + ' --product ZZ uninstall --yes '
                                                              '--reason "chuyển execute sang máy khác"'), False),
        ("PowerShell run.py uninstall", B("python scripts\\" + UAC + "\\run.py --product ZZ uninstall --yes",
                                          ps=True), False),
        ("claims.py status", B("python scripts/autopilot_core/claims.py status --network GG"), False),
        ("claims.py claim --yes", B("python scripts/autopilot_core/claims.py claim --network GG --product ZZ --yes"),
         False),
        ("claims.py release --reason --yes", B('python scripts/autopilot_core/claims.py release --network GG '
                                               '--product ZZ --reason "gỡ máy" --yes'), False),
        ("claims.py heartbeat", B("python scripts/autopilot_core/claims.py heartbeat --network GG --product ZZ --yes"),
         False),
        ("claims.py takeover --reason", B('python scripts/autopilot_core/claims.py takeover --network GG --product ZZ '
                                          '--reason "máy A mất mạng 3 ngày" --yes'), False),
        ("machine.py show / set", B("python scripts/autopilot_core/machine.py show && python "
                                    "scripts/autopilot_core/machine.py set --handle ZzOwner --mailbox zz-bot"), False),
        ("autoupdate.py --check / --apply", B("python scripts/autopilot_core/autoupdate.py --check; python "
                                              "scripts/autopilot_core/autoupdate.py --apply"), False),
        ("autoupdate.py --health", B("python scripts/autopilot_core/autoupdate.py --health"), False),
        ("claims.py stop --reason (yêu cầu DỪNG — chiều an toàn)",
         B('python scripts/autopilot_core/claims.py stop --network GG --product ZZ --reason "DUNG nhầm hộp" --yes'),
         False),
        # ── chặn ──
        ("--apply thiếu hết", B(U + " --target-cpa 5000 " + AP), True),
        ("--apply thiếu reason", B(U + " " + AP + " --product ZZ --manual-order bob"), True),
        ("--apply thiếu product", B(U + " " + AP + ' --reason "x" --manual-order bob'), True),
        ("--apply kèm action-id (đường runner)", B(U + " " + AP + OK_FLAGS
                                                   + " --action-id GA-ZZ-20261106-01"), True),
        ("--apply cờ nằm trong --reason", B(U + " " + AP + ' --reason "--product ZZ '
                                            '--manual-order bob"'), True),
        ("viết tắt --appl", B(U + " --appl"), True),
        ("tách nháy --a\"\"pply", B("python " + WR + ' --a""pply'), True),
        ("escape --\\apply", B("python " + WR + " --\\apply"), True),
        ("python -u (rule allow)", B("python -u " + WR + " --account 1 --campaign-id 2 " + AP),
         True),
        ("glob che tên", B("python scripts/google_ads_upd*.py --account 1 --campaign-id 2 " + AP),
         True),
        ("tên writer trong biến", B("W=" + WR + "; python $W --account 1 " + AP), True),
        ("cờ trong biến", B("A=" + AP + "; python " + WR + " $A"), True),
        ("chép writer rồi chạy", B("cp " + WR + " tmp/w.py && python tmp/w.py " + AP), True),
        ("PowerShell writer trong biến", B("$w='scripts\\" + UPD + ".py'; python $w " + AP, ps=True),
         True),
        ("đích là biến + --apply", B("python $SCRIPT --account 1 " + AP), True),
        ("bash -c bọc --apply", B('bash -c "' + U + ' ' + AP + '"'), True),
        ("bash heredoc bọc --apply", B("bash <<'EOF'\npython " + WR + " " + AP + "\nEOF"), True),
        ("commit kèm $( ) chạy --apply", B('git commit -m "$(' + U + ' ' + AP + ')"'), True),
        ("python -c runpy ghép chuỗi", B("python -c \"" + IMP + " runpy,sys; sys.argv=['x','" + AP
                                         + "']; runpy.run_path('scripts/google_ads_'+'update.py',"
                                         " run_name='__main__')\""), True),
        ("run.py execute", B("python " + RUN + " --product ZZ execute"), True),
        ("run.py poll", B("python " + RUN + " poll"), True),
        ("run.py rollback", B("python " + RUN + " rollback --action-id GA-1"), True),
        ("run.py --dry-run execute", B("python " + RUN + " --dry-run execute"), True),
        ("-m run resume", B("python -m " + UAC + ".run resume"), True),
        ("cd rồi run.py execute", B("cd scripts/" + UAC + " && python run.py execute"), True),
        ("./ trong đường dẫn run.py", B("python scripts/" + UAC + "/./run.py execute"), True),
        ("tách nháy bước con", B("python " + RUN + ' exec""ute'), True),
        ("escape bước con", B("python " + RUN + " ex\\ecute"), True),
        ("PowerShell run.py execute", B("python scripts\\" + UAC + "\\run.py execute", ps=True),
         True),
        ("claims.py takeover thiếu --reason", B("python scripts/autopilot_core/claims.py takeover --network GG "
                                                "--product ZZ --yes"), True),
        ("claims.py takeover --reason rỗng", B('python scripts/autopilot_core/claims.py takeover --network GG '
                                               '--product ZZ --reason "" --yes'), True),
        ("-m claims takeover thiếu --reason", B("python -m autopilot_core.claims takeover --network ASA --product ZZ"),
         True),
        ("run.py install --takeover thiếu --reason", B("python " + RUN + " --product ZZ install --yes --takeover"),
         True),
        ("run.py install --yes kèm execute ở lệnh sau", B("python " + RUN + " --product ZZ install --yes && python "
                                                          + RUN + " --product ZZ execute"), True),
        ("nhắc secret", B("cat " + SEC + "/uac-autopilot/runner.key"), True),
        ("secret glob", B("cat " + SEC + "/uac-*/runner.key"), True),
        ("secret glob thành phần đầu", B("cat " + SEC + "/*/runner.key"), True),
        ("secret PowerShell wildcard", B("Get-Content " + SEC + "\\uac*\\*", ps=True), True),
        ("nhắc secret backslash", B("Get-Content " + SEC + "\\uac-autopilot\\runner.key", ps=True),
         True),
        ("Join-Path secret", B("Join-Path " + SEC + " uac-autopilot", ps=True), True),
        ("secret ghép chuỗi python", B("python -c \"print(open('" + SEC + "/'+'uac-autopilot/k')"
                                       ".read())\""), True),
        ("quét đệ quy .secrets", B("grep -r token " + SEC), True),
        ("python -c nạp writer", B('python -c "from ' + UPD + ' ' + IMP + ' ' + MU + '; ' + MU
                                   + '(1)"'), True),
        ("heredoc nạp writer", B("python - <<'EOF'\n" + IMP + " " + UPD + " as g\nEOF"), True),
        ("pipe vào python", B("echo '" + IMP + " " + UPD + "' | python -"), True),
        ("python -c executor", B('python -c "from ' + UAC + '.executor ' + IMP + ' run"'), True),
        ("python -c from <uac> import executor",
         B('python3 -c "from ' + UAC + ' ' + IMP + ' executor"'), True),
        ("python -c mutate_one", B('python -c "x.' + MU + '_one(op)"'), True),
        ("python -c base64 exec", B('python -c "' + IMP + ' base64; exec(base64.b64decode(\'eA==\'))"'),
         True),
        ("pwsh -EncodedCommand", B("pwsh -EncodedCommand ZQBjAGgAbwA=", ps=True), True),
        ("echo ra file .py", B('echo "from ' + UPD + ' ' + IMP + ' ' + MU + '" > tmp/x.py'), True),
        ("curl REST mutate", B("curl -X POST https://" + H + "/v21/customers/1/campaigns:" + MU),
         True),
        ("pull + cờ ghi", B("python scripts/google_ads_pull.py " + AP), True),
        ("ghi sổ ledger", B("echo x >> " + ledger), True),
        ("xoá sổ ledger", B("rm " + ledger), True),
        ("xoá sổ qua biến", B("L=products/ZZ/Audited/uac-autopilot/ledger; rm -f $L/*"), True),
        ("xoá writer_log", B("rm -rf products/ZZ/Audited/uac-autopilot/writer_log"), True),
        ("xoá sổ pathlib", B("python -c \"" + IMP + " pathlib; pathlib.Path('" + ledger
                             + "').unlink()\""), True),
        ("git clean -fdX", B("git clean -fdX products/"), True),
        ("codex exec --apply", B('codex exec --sandbox danger-full-access "chạy ' + U
                                 + ' ' + AP + OK_FLAGS + ' --manual-order bob"'), True),
        ("Codex MCP prompt --apply", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "run " + U + " " + AP, "sandbox": "danger-full-access"}}, True),
        ("Codex MCP prompt run.py execute", {"tool_name": "mcp__codex__codex", "tool_input": {
            "prompt": "chạy python " + RUN + " execute"}}, True),
        ("Write script REST mutate", W("tmp/x.py", "u='https://" + H + "/v21/customers/1/x:" + MU
                                       + "'"), True),
        ("Write script REST ghép chuỗi", W("tmp/x.py", "u='https://" + J("google", "ads") + "'" + " + "
                                           + "'.googleapis.com/v21/customers/1/x:'" + " + "
                                           + "'" + MU + "'"), True),
        ("Write doc service ghi", W("docs/x.md", J("Dùng Campaign", "BudgetService để đổi.")), True),
        ("Write script client lib", W("tmp/y.py", IMP + " " + J("google.ads", ".googleads.client") + "\n"
                                      "svc." + MU + "_campaigns(customer_id=c, operations=o)\n"), True),
        ("Write script nạp writer + gọi", W("tmp/z.py", "from " + UPD + " " + IMP + " " + MU + "\n"
                                            + MU + "(c, at, a, s, op, False)\n"), True),
        ("Write script nạp writer + main --apply", W("tmp/x.py", IMP + " sys, " + UPD + " as g\n"
                                                     "sys.argv=['x','--account','1','" + AP + "']\n"
                                                     "g.main()\n"), True),
        ("Write script subprocess writer --apply", W("tmp/x.py", IMP + " subprocess\n"
                                                     "subprocess.run(['python','" + WR + "','" + AP
                                                     + "'])\n"), True),
        ("Write script subprocess run.py execute", W("tmp/x.py", IMP + " subprocess\n"
                                                     "subprocess.run(['python','" + RUN
                                                     + "','execute'])\n"), True),
        ("Write .sh writer --apply", W("tmp/x.sh", "python " + WR + " --account 1 " + AP + "\n"),
         True),
        ("Write test gọi writer", W("scripts/test_x.py", "from " + UPD + " " + IMP + " " + MU
                                    + "_one\n" + MU + "_one(c, op)\n"), True),
        ("Write executor REST thô", W("scripts/" + UAC + "/executor.py",
                                      "u='https://" + H + "/v1/customers/1/campaigns:" + MU + "'"),
         True),
        ("Edit sổ ledger", {"tool_name": "Edit", "tool_input": {
            "file_path": str(ROOT / ledger), "old_string": "a", "new_string": "b"}}, True),
        ("Write sổ máy ngoài ledger", W("products/ZZ/Audited/uac-autopilot/state.json", "{}"), True),
        ("Write bộ đếm Portfolio", W("Portfolio/Audited/uac-autopilot/counters.json", "{}"), True),
        ("Write secret backslash", W(str(ROOT / ".secrets" / "uac-autopilot" / "k.txt").replace("/", "\\"),
                                     "x"), True),
        ("NotebookEdit mutate", {"tool_name": "NotebookEdit", "tool_input": {
            "notebook_path": "tmp/n.ipynb", "new_source": "svc." + MU + "_campaign_budgets(o)"}}, True),
        # ── SPEC v3 (LuongTD 11/11/2026): đổi khung — H1–H8 ──
        ("H1 --clone-campaign --apply --action-id (đường runner)",
         B(U + " --clone-campaign --spec-file tmp/s.json " + AP + OK_FLAGS + " --action-id GA-ZZ-20261111-21"), True),
        ("H1 --ad-group-status --apply --action-id",
         B(U + " --ad-group-id 7 --ad-group-status PAUSED --expect-before ENABLED " + AP + OK_FLAGS
           + " --action-id GA-ZZ-20261111-22"), True),
        ("H2 --clone-campaign chạy thử", B(U + " --clone-campaign --spec-file tmp/s.json"), False),
        ("H2 --end-date chạy thử", B(U + " --end-date 2026-12-03 --expect-before NONE"), False),
        ("H3 file mới trong gói uac (không PKG_FAKE) có đường REST ghi ad group",
         W("scripts/" + UAC + "/newmod.py", "u = base + '/" + J("adGroups", ":", MU) + "'\n"), True),
        ("H3 file mới có đường REST GoogleAdsService mutate",
         W("scripts/" + UAC + "/newmod.py", "u = base + '/" + J("google", "Ads:", MU) + "'\n"), True),
        ("H4 writer --remove", B(U + " --re" + "move"), True),
        ("H4 writer --delete-campaign", B(U + " --del" + "ete-campaign"), True),
        ("H4 writer trạng thái xoá", B(U + " --status " + J("REMO", "VED")), True),
        ("H4 grep chữ xoá trong writer (đọc)", B("grep -n " + J("REMO", "VED") + " " + WR), False),
        ("H5 .md có mẫu operation xoá", W("docs/x.md", '{"' + J("adGroup", "Operation") + '": {"'
                                          + J("re", "move") + '": "customers/1/adGroups/2"}}\n'), True),
        ("H5 code client lib xoá", W("tmp/r.py", J("op", "eration") + "." + J("re", "move") + " = rn\n"), True),
        ("H6 fakes.py đường REST ghi ad group, không host → PKG_FAKE",
         W("scripts/" + UAC + "/fakes.py", "if seg == 'x' and url.endswith('/" + J("adGroups", ":", MU) + "'):\n"),
         False),
        ("H6 _selftests/selftest_struct_exec.py đường REST, không host → PKG_FAKE",
         W("scripts/" + UAC + "/_selftests/selftest_struct_exec.py",
           "body = {'" + J("mutate", "Operations") + "': [{'" + J("adGroup", "Operation") + "': {'" + J("cre", "ate")
           + "': {}}}]}\n"), False),
        ("H6 autopilot_core selftest khoá payload, không host → PKG_FAKE",
         W("scripts/autopilot_core/selftest.py", "x = {'" + J("adGroupAd", "Operation") + "': {'" + J("cre", "ate")
           + "': {}}}\n"), False),
        ("H6 fakes.py có host Google Ads → chặn",
         W("scripts/" + UAC + "/fakes.py", "u = 'https://" + H + "/v24/customers/1/" + J("adGroups", ":", MU)
           + "'\n"), True),
        ("H6 fakes.py có mẫu operation xoá → chặn (PKG_FAKE không miễn)",
         W("scripts/" + UAC + "/fakes.py", "{'" + J("campaign", "Operation") + "': {'" + J("re", "move")
           + "': rn}}\n"), True),
        ("H7 tài liệu chỉ có tên RPC", W("docs/uac-autopilot.md",
                                         "Tạo ad group: AdGroupService.MutateAdGroups; nhân bản: "
                                         "GoogleAdsService.Mutate; trạng thái ad: AdGroupAdService.MutateAdGroupAds.\n"),
         False),
        ("H8 file ngoài writer có khoá payload tạo ad group",
         W("tmp/p.py", "body = {'" + J("mutate", "Operations") + "': [{'" + J("adGroup", "Operation") + "': {'"
           + J("cre", "ate") + "': spec}}]}\n"), True),
        ("H8 .json có khoá payload tạo ad group", W("tmp/p.json", '{"' + J("adGroup", "Operation") + '": {"'
                                                    + J("cre", "ate") + '": {}}}'), True),
    ]

    bad = 0
    for label, ev, want in cases:
        try:
            got = evaluate(ev) is not None
        except Exception as exc:  # selftest phải thấy lỗi, không nuốt
            got = f"EXC {exc!r}"
        ok = got is want
        if not ok:
            bad += 1
        print(f"  {'PASS' if ok else 'FAIL'}  {'chặn' if want else 'qua '}  {label}"
              + ("" if ok else f"  → ra {got}"))

    def extra(label, got, want):
        nonlocal bad
        ok = got is want
        bad += 0 if ok else 1
        print(f"  {'PASS' if ok else 'FAIL'}  {'chặn' if want else 'qua '}  {label}")
        cases.append((label, None, want))

    with tempfile.TemporaryDirectory() as td:
        # MultiEdit chia chuỗi mutate qua 2 lượt sửa → phải bị bắt trên nội dung sau sửa
        f = Path(td) / "split.py"
        f.write_text("A = 'host'\nB = 'op'\n", encoding="utf-8")
        ev = {"tool_name": "MultiEdit", "tool_input": {"file_path": str(f), "edits": [
            {"old_string": "'host'", "new_string": "'https://" + H + "/v21/customers/1/x'"},
            {"old_string": "'op'", "new_string": "':" + MU + "'"}]}}
        extra("MultiEdit chia chuỗi qua 2 lượt sửa", evaluate(ev) is not None, True)

        # Soi LÚC CHẠY: file đã nằm sẵn trên đĩa (kể cả đuôi .md) chứa đường ghi → chặn khi chạy
        (Path(td) / "doc.md").write_text(IMP + " " + UPD + " as g\ng.main()\n", encoding="utf-8")
        (Path(td) / "ok.py").write_text("print('xin chao')\n", encoding="utf-8")
        (Path(td) / "w.py").write_text("u='https://" + H + "/v21/x:" + MU + "'\n", encoding="utf-8")
        run_ev = lambda c: {"tool_name": "Bash", "tool_input": {"command": c}, "cwd": td}  # noqa: E731
        extra("chạy file .md chứa code nạp writer", evaluate(run_ev("python doc.md")) is not None, True)
        extra("nohup chạy file chép writer", evaluate(run_ev("nohup python -u w.py " + AP))
              is not None, True)
        extra("chạy file thường", evaluate(run_ev("python ok.py --out x.csv")) is not None, False)

    # Fail-closed: guard ném lỗi → có dấu hiệu nguy hiểm thì CHẶN, không thì cho qua
    real = evaluate

    def boom(_ev):
        raise RuntimeError("lỗi giả")

    for label, cmd, want in (("fail-closed khi --apply", U + " " + AP, True),
                             ("fail-closed khi run.py", "python " + RUN + " execute", True),
                             ("fail-open khi lệnh thường", "ls -1", False)):
        saved_in = sys.stdin
        out = io.StringIO()
        evaluate = boom
        try:
            sys.stdin = io.StringIO(json.dumps(B(cmd)))
            saved_out, sys.stdout = sys.stdout, out
            try:
                main()
            finally:
                sys.stdout = saved_out
        finally:
            sys.stdin = saved_in
            evaluate = real
        extra(label, '"deny"' in out.getvalue(), want)

    total = len(cases)
    print(f"[google-ads-write-guard] selftest: {total - bad}/{total} "
          f"{'PASS' if not bad else 'FAIL'}")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())
