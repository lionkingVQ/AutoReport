"""people — NGƯỜI DUYỆT + NGƯỜI NHẬN dùng chung của mọi engine Autopilot (network-agnostic, không mạng, không config).

Khối `approval_people` của config/autopilot_core.json (settings.py nạp + kiểm, hỏng = fail-closed):

    {"super_approvers": [handle, …], "always_cc": [handle, …]}

- `super_approvers`: duyệt MỌI sản phẩm × MỌI engine × MỌI bậc. Engine gộp họ vào bậc CAO NHẤT của mình lúc nạp control
  (UAC: `approver_tiers.T3` — merge_uac_tiers; ASA: `approvers.owner` — merge_asa_approvers). Bậc là phân cấp nên bậc cao
  nhất duyệt được mọi bậc dưới (kể cả KICHHOAT và nâng KPI). CẤM/việc tay vẫn không ai duyệt được (trần cứng writer).
- `always_cc`: handle luôn được Cc MỌI thư autopilot — engine gọi add_cc ở MỘT điểm gửi của mình. Thư mang bí mật
  (mã xác nhận 6 số của lệnh tay) KHÔNG Cc: engine gửi riêng cho họ một thư báo không có mã.

Chỉ handle (không email) trong khối này. Tên người chỉ nằm trong config, không trong code. normalized() là dạng chuẩn
(không phụ thuộc thứ tự / trùng lặp). KHOÁ kích hoạt (D5): super_approvers vào mã KHOÁ người duyệt
(activation.approvers_lock); always_cc KHÔNG vào khoá nào (đổi người nhận Cc không bắt KICHHOAT).

DANH BẠ EMAIL (D6 · R4) — handle → email, HỢP NHẤT hai nguồn (load_directory):
  1. `config/autopilot_people.json` (commit chung): {"_doc": "...", "directory": {"<handle>": "<email>" | [email…]}}
     — có thể rỗng; mọi máy cùng thấy. KHÔNG bịa email: thiếu thì để trống, preflight báo.
  2. Danh bạ cục bộ của engine trên máy `.secrets/<engine>/approvers.json` ({"approvers": {handle: {"emails": […]}}}).
  Trùng handle → GỘP email (cục bộ trước, rồi email của file chung chưa có; bỏ trùng không phân biệt hoa/thường) — KHÔNG
  thay thế: người có 2 địa chỉ trong file chung vẫn đủ 2 dù danh bạ cục bộ của máy chỉ ghi 1 (15/11/2026, MUST-1).
  Danh bạ hợp nhất dùng cho MỌI việc của engine: xác thực người gửi lệnh qua thư + mọi người nhận thư. BẬC/QUYỀN duyệt
  KHÔNG đến từ file chung (chỉ email) — vẫn theo control + danh bạ cục bộ + approval_people.super_approvers.
  File chung hỏng → bỏ CẢ file chung (fail-closed: không đoán email), báo lỗi; danh bạ cục bộ vẫn dùng.
  always_cc không phân giải được email → `always_cc_status()` trả danh sách THIẾU: engine VẪN gửi thư (không chặn),
  preflight + báo cáo ghi P1 `missing_cc_problem(handle)` = "chưa Cc được <handle> — thiếu email trong
  config/autopilot_people.json". `add_always_cc()` = phân giải + add_cc ở một điểm gửi, trả (đã thêm, thiếu).

validate_recipients: bộ kiểm chung khối `recipients` {to, cc[, t3_cc]} của control file (UAC + ASA).

    python scripts/autopilot_core/people.py --selftest
"""
from __future__ import annotations

import copy
import json
import re
import sys
from dataclasses import dataclass, field
from email.utils import getaddresses
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

HANDLE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9._-]{1,39}\Z")   # trùng uac_autopilot.types.HANDLE_RE (selftest lõi soát lệch)
KEYS = ("super_approvers", "always_cc")
RECIPIENT_KEYS = ("to", "cc", "t3_cc")


def empty() -> dict[str, list[str]]:
    """Khối rỗng dạng chuẩn (không có người duyệt toàn cục, không Cc toàn cục)."""
    return {k: [] for k in KEYS}


def _as_list(xs: Any) -> Any:
    return [xs] if isinstance(xs, str) else xs


def _dedupe(xs: Iterable[str]) -> list[str]:
    out: list[str] = []
    for x in xs:
        if x not in out:
            out.append(x)
    return out


def _handle_list_errs(xs: Any, where: str, *, case_dupes: bool = False) -> list[str]:
    if not isinstance(xs, list):
        return [f"{where} phải là danh sách handle"]
    errs = [f"{where}: handle `{h}` sai dạng" for h in xs if not (isinstance(h, str) and HANDLE_RE.match(h))]
    if case_dupes:
        seen: dict[str, str] = {}
        for h in xs:
            if not isinstance(h, str):
                continue
            first = seen.setdefault(h.lower(), h)
            if first != h:
                errs.append(f"{where}: `{first}` và `{h}` chỉ khác hoa/thường — giữ MỘT cách viết")
    return errs


def validate(block: Any) -> list[str]:
    """Lỗi của khối approval_people (rỗng = hợp lệ). None (không khai) = hợp lệ, coi như rỗng."""
    if block is None:
        return []
    if not isinstance(block, Mapping):
        return ["approval_people phải là object {super_approvers, always_cc}"]
    errs: list[str] = []
    for k in block:
        if str(k).startswith("_"):
            continue
        if k not in KEYS:
            errs.append(f"approval_people: khoá lạ `{k}` (chỉ nhận {', '.join(KEYS)})")
    for k in KEYS:
        if k in block:
            errs.extend(_handle_list_errs(block[k], f"approval_people.{k}", case_dupes=True))
    return errs


def normalized(block: Any) -> dict[str, list[str]]:
    """Dạng chuẩn để băm + dùng: {super_approvers, always_cc} mỗi khoá sắp xếp, không trùng, bỏ khoá '_…'.
    Khối sai → ValueError (bên gọi đã validate; không bao giờ băm một khối hỏng như khối tốt)."""
    errs = validate(block)
    if errs:
        raise ValueError("; ".join(errs))
    b = block or {}
    return {k: sorted(set(b.get(k) or [])) for k in KEYS}


def merge_uac_tiers(tiers: Any, block: Any) -> Any:
    """approver_tiers HIỆU LỰC của UAC: thêm super_approvers vào T3 (bậc cao nhất → duyệt được T1/T2 vì bậc phân cấp).
    Không đụng T1/T2 và khoá '_…', idempotent, không sửa đối tượng gốc. Chuỗi đơn = danh sách một handle.
    tiers không phải object (control sai) → trả bản sao nguyên trạng: không thêm ai, bộ kiểm control của engine báo lỗi."""
    if not isinstance(tiers, Mapping):
        return copy.deepcopy(tiers)
    t = copy.deepcopy(dict(tiers))
    sup = normalized(block)["super_approvers"]
    if sup:
        t["T3"] = _dedupe(list(_as_list(t.get("T3")) or []) + sup)
    return t


def merge_asa_approvers(approvers: Any, block: Any) -> Any:
    """approvers HIỆU LỰC của ASA: thêm super_approvers vào `owner` (bậc cao nhất, duyệt được cả mục LEADER). Không đụng
    `leader` (chỉ bảo đảm có khoá), idempotent, không sửa đối tượng gốc. Không phải object → bản sao nguyên trạng."""
    if approvers is not None and not isinstance(approvers, Mapping):
        return copy.deepcopy(approvers)
    a = copy.deepcopy(dict(approvers or {}))
    sup = normalized(block)["super_approvers"]
    if sup:
        a["owner"] = _dedupe(list(_as_list(a.get("owner")) or []) + sup)
        a.setdefault("leader", [])
    return a


def add_cc(msg: Any, emails: Iterable[str]) -> list[str]:
    """Thêm địa chỉ vào Cc của MỘT thư đã dựng (EmailMessage, hoặc đối tượng có get_all / __delitem__ / __setitem__).
    Bỏ trùng KHÔNG phân biệt hoa/thường với To/Cc/Bcc sẵn có và trong chính danh sách; giữ nguyên Cc cũ. Trả các địa chỉ
    đã thêm. Địa chỉ có ký tự xuống dòng hoặc không phải đúng một địa chỉ email → ValueError (không chèn header)."""
    present: set[str] = set()
    for h in ("To", "Cc", "Bcc"):
        for _, addr in getaddresses([str(v) for v in (msg.get_all(h) or [])]):
            if addr:
                present.add(addr.strip().lower())
    added: list[str] = []
    for e in emails or []:
        s = str(e or "").strip()
        if not s:
            continue
        if any(ch in s for ch in "\r\n\x00"):
            raise ValueError(f"địa chỉ Cc có ký tự xuống dòng: {s[:60]!r}")
        parsed = [a for _, a in getaddresses([s]) if a]
        if len(parsed) != 1 or "@" not in parsed[0]:
            raise ValueError(f"địa chỉ Cc không hợp lệ: {s[:60]!r}")
        key = parsed[0].strip().lower()
        if key in present:
            continue
        present.add(key)
        added.append(s)
    if added:
        old = [str(v) for v in (msg.get_all("Cc") or []) if str(v).strip()]
        del msg["Cc"]
        msg["Cc"] = ", ".join(old + added)
    return added


def validate_recipients(rec: Any, where: str = "recipients", *, keys: Iterable[str] = RECIPIENT_KEYS,
                        require_to: bool = False) -> list[str]:
    """Bộ kiểm chung khối `recipients` của control: object {to, cc[, t3_cc]} → handle hợp lệ (rỗng = hợp lệ).
    None = không khai (engine lùi về khai báo cũ) → không lỗi. Khoá '_…' bỏ qua. Chuỗi đơn = danh sách một handle.
    `require_to`: khối đã khai thì `to` phải có ít nhất một handle (thư không rơi về địa chỉ giả)."""
    if rec is None:
        return []
    allowed = tuple(keys)
    if not isinstance(rec, Mapping):
        return [f"`{where}` phải là object {{{', '.join(allowed)}}}"]
    errs: list[str] = []
    for r, hs in rec.items():
        if str(r).startswith("_"):
            continue
        if r not in allowed:
            errs.append(f"{where}: khoá lạ `{r}`")
        errs.extend(_handle_list_errs(_as_list(hs), f"{where}.{r}"))
    if require_to:
        to = _as_list(rec.get("to"))
        if not (isinstance(to, list) and to):
            errs.append(f"{where}.to phải có ít nhất một handle")
    return errs


# ============================================================================================ danh bạ email (D6)
PEOPLE_FILE_REL = ("config", "autopilot_people.json")
PEOPLE_FILE_DISPLAY = "config/autopilot_people.json"
# Danh bạ cục bộ của từng engine (tương đối thư mục bí mật — runner.secrets_root, mặc định .secrets)
LOCAL_DIRECTORY_REL = {"GG": ("uac-autopilot", "approvers.json"), "ASA": ("asa-autopilot", "approvers.json")}
EMAIL_RE = re.compile(r"^[^@\s<>,;\"'()\[\]\\]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+\Z")
MISSING_CC_SEVERITY = "P1"


def people_file_path(root: Path) -> Path:
    return Path(root).joinpath(*PEOPLE_FILE_REL)


def local_directory_path(root: Path, network: str, *, secrets_root: str = ".secrets") -> Path:
    """Đường dẫn danh bạ cục bộ của engine (GG → uac-autopilot, ASA → asa-autopilot). Chỉ dựng đường dẫn."""
    return Path(root) / (secrets_root or ".secrets") / Path(*LOCAL_DIRECTORY_REL[str(network).upper()])


def _clean_email(e: Any) -> Optional[str]:
    s = str(e or "").strip()
    if not s or any(ch in s for ch in "\r\n\x00") or not EMAIL_RE.match(s):
        return None
    return s.lower()


def validate_people_file(raw: Any) -> list[str]:
    """Lỗi của config/autopilot_people.json (rỗng = hợp lệ). Khoá gốc: `directory` + khoá '_…'."""
    if not isinstance(raw, Mapping):
        return [f"{PEOPLE_FILE_DISPLAY} phải là object {{\"directory\": {{handle: email}}}}"]
    errs = [f"{PEOPLE_FILE_DISPLAY}: khoá lạ `{k}` (chỉ nhận directory)" for k in raw
            if not str(k).startswith("_") and k != "directory"]
    d = raw.get("directory", {})
    if not isinstance(d, Mapping):
        return errs + [f"{PEOPLE_FILE_DISPLAY}: directory phải là object {{handle: email}}"]
    seen: dict[str, str] = {}
    for h, v in d.items():
        if str(h).startswith("_"):
            continue
        if not (isinstance(h, str) and HANDLE_RE.match(h)):
            errs.append(f"{PEOPLE_FILE_DISPLAY}: handle `{h}` sai dạng")
            continue
        first = seen.setdefault(h.lower(), h)
        if first != h:
            errs.append(f"{PEOPLE_FILE_DISPLAY}: `{first}` và `{h}` chỉ khác hoa/thường — giữ MỘT cách viết")
        vals = _as_list(v)
        if not isinstance(vals, list) or not vals:
            errs.append(f"{PEOPLE_FILE_DISPLAY}: {h} phải là một email hoặc danh sách email")
            continue
        for e in vals:
            if not isinstance(e, str) or _clean_email(e) is None:
                errs.append(f"{PEOPLE_FILE_DISPLAY}: {h} — `{str(e)[:60]}` không phải một địa chỉ email")
    return errs


def load_shared_directory(root: Path) -> tuple[dict[str, list[str]], list[str]]:
    """({handle: [email]}, lỗi) từ config/autopilot_people.json. Không có file → ({}, []). Hỏng → ({}, [lỗi])."""
    p = people_file_path(root)
    if not p.exists():
        return {}, []
    try:
        raw = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        return {}, [f"{PEOPLE_FILE_DISPLAY}: không đọc được ({type(e).__name__}) — bỏ cả file, không đoán email"]
    errs = validate_people_file(raw)
    if errs:
        return {}, errs
    out: dict[str, list[str]] = {}
    for h, v in (raw.get("directory") or {}).items():
        if str(h).startswith("_"):
            continue
        out[h] = _dedupe(e for e in (_clean_email(x) for x in _as_list(v)) if e)
    return out, []


def local_emails(raw: Any) -> dict[str, list[str]]:
    """{handle: [email]} từ danh bạ cục bộ của engine (UAC + ASA cùng dạng {"approvers": {handle: {"emails": […]}}};
    nhận cả bảng handle → email | [email] | {"emails": …}). Mục hỏng / địa chỉ hỏng bị bỏ (bộ kiểm của engine báo)."""
    if not isinstance(raw, Mapping):
        return {}
    table = raw.get("approvers") if isinstance(raw.get("approvers"), Mapping) else raw
    out: dict[str, list[str]] = {}
    for h, e in table.items():
        if str(h).startswith("_") or not (isinstance(h, str) and HANDLE_RE.match(h)):
            continue
        vals = _as_list(e.get("emails", e.get("email")) if isinstance(e, Mapping) else e)
        if not isinstance(vals, list):
            continue
        emails = _dedupe(x for x in (_clean_email(v) for v in vals) if x)
        if emails:
            out[h] = emails
    return out


@dataclass
class Directory:
    """Danh bạ HỢP NHẤT handle → [email]. `source[h]` ∈ {"shared", "local", "both"}; `errors`: lỗi file chung."""
    emails: dict[str, list[str]] = field(default_factory=dict)
    source: dict[str, str] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)

    def get(self, handle: str) -> list[str]:
        return list(self.emails.get(str(handle), []))

    def emails_for(self, handles: Iterable[str]) -> list[str]:
        out: list[str] = []
        for h in handles or []:
            for e in self.emails.get(str(h), []):
                if e not in out:
                    out.append(e)
        return out

    def missing(self, handles: Iterable[str]) -> list[str]:
        return _dedupe(str(h) for h in (handles or []) if not self.emails.get(str(h)))


def _union_emails(*lists: Iterable[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for es in lists:
        for e in es or []:
            k = str(e).strip().lower()
            if k and k not in seen:
                seen.add(k)
                out.append(str(e).strip())
    return out


def merge_directories(shared: Mapping[str, list[str]], local: Mapping[str, list[str]]) -> Directory:
    """Hợp nhất: file chung ∪ cục bộ; trùng handle → GỘP email (cục bộ trước, rồi email chung chưa có — bỏ trùng không
    phân biệt hoa/thường). KHÔNG thay thế: một handle có 2 địa chỉ ở file chung luôn giữ đủ 2 dù cục bộ chỉ ghi 1."""
    d = Directory()
    sh = {str(h): list(es or []) for h, es in (shared or {}).items() if es}
    lo = {str(h): list(es or []) for h, es in (local or {}).items() if es}
    for h in list(lo) + [h for h in sh if h not in lo]:
        emails = _union_emails(lo.get(h, []), sh.get(h, []))
        if not emails:
            continue
        d.emails[h] = emails
        d.source[h] = "both" if (h in lo and h in sh) else ("local" if h in lo else "shared")
    return d


def load_directory(root: Path, *, local_raw: Any = None, local_path: Optional[Path] = None) -> Directory:
    """Danh bạ hiệu lực của máy = config/autopilot_people.json ∪ danh bạ cục bộ (trùng handle → gộp email).

    `local_raw`: nội dung danh bạ cục bộ ENGINE ĐÃ NẠP (ưu tiên — không đọc file hai lần); hoặc `local_path` để đọc.
    Danh bạ cục bộ không có / không đọc được → chỉ dùng file chung (không lỗi: máy mới chưa có danh bạ riêng)."""
    shared, errs = load_shared_directory(root)
    raw = local_raw
    if raw is None and local_path is not None:
        try:
            raw = json.loads(Path(local_path).read_text(encoding="utf-8-sig"))
        except Exception:  # noqa: BLE001
            raw = None
    d = merge_directories(shared, local_emails(raw))
    d.errors = list(errs)
    return d


def missing_cc_problem(handle: str) -> str:
    """Câu P1 cho preflight + báo cáo khi một always_cc không có email (D6) — thư VẪN gửi."""
    return f"chưa Cc được {handle} — thiếu email trong {PEOPLE_FILE_DISPLAY}"


def always_cc_status(always_cc: Iterable[str], directory: Directory) -> tuple[list[str], list[str]]:
    """(email phân giải được, handle THIẾU email). Engine: thiếu ≠ [] → báo P1 missing_cc_problem, KHÔNG chặn thư."""
    hs = _dedupe(str(h) for h in (always_cc or []) if str(h).strip())
    return directory.emails_for(hs), directory.missing(hs)


def add_always_cc(msg: Any, always_cc: Iterable[str], directory: Directory, *,
                  only: Optional[Iterable[str]] = None) -> tuple[list[str], list[str]]:
    """Thêm email của always_cc vào Cc của MỘT thư (một điểm gửi của engine). `only`: chỉ những handle trong tập này
    (thư mang mã TIEPTUC/KICHHOAT — chỉ người được dùng mã). Trả (địa chỉ đã thêm, handle thiếu email). Địa chỉ không
    chèn được (ký tự lạ) tính là thiếu — không bao giờ chặn thư."""
    hs = _dedupe(str(h) for h in (always_cc or []) if str(h).strip())
    if only is not None:
        allow = {str(x) for x in only}
        hs = [h for h in hs if h in allow]
    added: list[str] = []
    missing = directory.missing(hs)
    for h in hs:
        got = False
        for e in directory.get(h):
            try:
                added += add_cc(msg, [e])
                got = True
            except (ValueError, TypeError, AttributeError, KeyError):
                continue
        if not got and h not in missing and not _already_has(msg, directory.get(h)):
            missing.append(h)
    return added, missing


def _already_has(msg: Any, emails: Iterable[str]) -> bool:
    try:
        present = {a.strip().lower() for h in ("To", "Cc", "Bcc")
                   for _, a in getaddresses([str(v) for v in (msg.get_all(h) or [])]) if a}
    except Exception:  # noqa: BLE001
        return False
    return any(str(e).strip().lower() in present for e in emails or [])


# ============================================================================================ selftest
def selftest() -> int:
    from email.message import EmailMessage

    ok, bad = 0, []

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    good = {"_doc": "x", "super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss", "ZzCc"]}
    chk("validate: khối tốt / None / rỗng / chỉ có _doc → hợp lệ",
        validate(good) == [] and validate(None) == [] and validate({}) == [] and validate({"_doc": "x"}) == [])
    for bad_block, why in (([], "không phải object"), ({"super_approvers": "ZzBoss"}, "chuỗi thay vì danh sách"),
                           ({"super_approvers": ["1bad"]}, "handle sai dạng"), ({"always_cc": [None]}, "handle None"),
                           ({"approvers": ["ZzBoss"]}, "khoá lạ"), ({"always_cc": ["ZzBoss", "zzboss"]}, "trùng khác hoa/thường"),
                           ({"super_approvers": ["Zz Boss"]}, "handle có dấu cách"), ({"always_cc": ["a@b.test"]}, "email thay handle")):
        chk(f"validate từ chối ({why})", validate(bad_block) != [], str(validate(bad_block)))
    try:
        normalized({"super_approvers": ["1bad"]})
        chk("normalized: khối sai → ValueError", False)
    except ValueError:
        chk("normalized: khối sai → ValueError", True)
    n1 = normalized({"super_approvers": ["ZzB", "ZzA", "ZzB"], "always_cc": ["ZzC"], "_doc": "a"})
    n2 = normalized({"always_cc": ["ZzC", "ZzC"], "super_approvers": ["ZzA", "ZzB"], "_doc": "b"})
    chk("normalized: không phụ thuộc thứ tự / trùng / _doc (mã băm ổn định)",
        n1 == n2 == {"super_approvers": ["ZzA", "ZzB"], "always_cc": ["ZzC"]}, str((n1, n2)))
    chk("normalized: None / {} → khối rỗng chuẩn", normalized(None) == normalized({}) == empty()
        and empty() == {"super_approvers": [], "always_cc": []})
    chk("normalized idempotent", normalized(n1) == n1)

    tiers = {"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": ["ZzOwner"], "_note": "x"}
    m = merge_uac_tiers(tiers, good)
    chk("merge_uac_tiers: thêm vào T3, giữ T1/T2/_note", m == {"T1": ["ZzLead1"], "T2": ["ZzLead2"],
                                                         "T3": ["ZzOwner", "ZzBoss"], "_note": "x"}, str(m))
    chk("merge_uac_tiers: idempotent + không sửa bản gốc", merge_uac_tiers(m, good) == m
        and tiers["T3"] == ["ZzOwner"])
    chk("merge_uac_tiers: control không có T3 → tạo T3; T3 chuỗi đơn → danh sách",
        merge_uac_tiers({"T1": ["ZzLead1"]}, good)["T3"] == ["ZzBoss"]
        and merge_uac_tiers({"T3": "ZzOwner"}, good)["T3"] == ["ZzOwner", "ZzBoss"])
    chk("merge_uac_tiers: khối rỗng/None → bản sao nguyên trạng (không thêm khoá)",
        merge_uac_tiers(tiers, None) == tiers and merge_uac_tiers({"T1": ["ZzLead1"]}, {}) == {"T1": ["ZzLead1"]})
    chk("merge_uac_tiers: tiers sai kiểu → nguyên trạng (bộ kiểm control báo lỗi)", merge_uac_tiers(["x"], good) == ["x"])
    appr = {"leader": ["ZzLead"], "owner": ["ZzOwner"]}
    ma = merge_asa_approvers(appr, good)
    chk("merge_asa_approvers: thêm vào owner, giữ leader, idempotent, không sửa gốc",
        ma == {"leader": ["ZzLead"], "owner": ["ZzOwner", "ZzBoss"]} and merge_asa_approvers(ma, good) == ma
        and appr["owner"] == ["ZzOwner"], str(ma))
    chk("merge_asa_approvers: control chưa khai approvers → owner = super, leader = []",
        merge_asa_approvers(None, good) == {"owner": ["ZzBoss"], "leader": []})
    chk("merge_asa_approvers: khối rỗng → nguyên trạng; sai kiểu → nguyên trạng",
        merge_asa_approvers(appr, None) == appr and merge_asa_approvers("x", good) == "x")
    try:
        merge_uac_tiers(tiers, {"super_approvers": ["1bad"]})
        chk("merge_*: khối sai → ValueError (không gộp khối hỏng)", False)
    except ValueError:
        chk("merge_*: khối sai → ValueError (không gộp khối hỏng)", True)

    msg = EmailMessage()
    msg["To"] = "Lead <Lead@Example.test>"
    msg["Cc"] = "cc1@example.test"
    added = add_cc(msg, ["boss@example.test", "LEAD@example.test", "Cc1@Example.test", "Boss@example.test", ""])
    chk("add_cc: thêm boss, bỏ trùng To/Cc/chính nó (không phân biệt hoa/thường)",
        added == ["boss@example.test"] and msg.get_all("Cc") == ["cc1@example.test, boss@example.test"],
        str((added, msg.get_all("Cc"))))
    chk("add_cc: gọi lại → không thêm gì", add_cc(msg, ["boss@example.test"]) == []
        and len(msg.get_all("Cc")) == 1)
    m2 = EmailMessage()
    m2["To"] = "a@example.test"
    m2["Bcc"] = "hidden@example.test"
    chk("add_cc: thư chưa có Cc → tạo Cc; trùng Bcc → bỏ",
        add_cc(m2, ["Boss <boss@example.test>", "hidden@example.test"]) == ["Boss <boss@example.test>"]
        and m2["Cc"] == "Boss <boss@example.test>", str(m2["Cc"]))
    chk("add_cc: danh sách rỗng → không tạo Cc", add_cc(m2, []) == [] and add_cc(EmailMessage(), []) == [])
    for evil, why in (("boss@example.test\r\nBcc: e@x.test", "xuống dòng"), ("không-phải-email", "không có @"),
                      ("a@x.test, b@x.test", "hai địa chỉ một mục")):
        try:
            add_cc(EmailMessage(), [evil])
            chk(f"add_cc từ chối ({why})", False)
        except ValueError:
            chk(f"add_cc từ chối ({why})", True)

    chk("validate_recipients: tốt / None / chuỗi đơn / khoá _", validate_recipients(
        {"to": ["ZzLead"], "cc": "ZzBoss", "t3_cc": [], "_note": "x"}) == [] and validate_recipients(None) == [])
    chk("validate_recipients: khoá lạ / handle sai / không phải object",
        validate_recipients({"bcc": ["ZzLead"]}) and validate_recipients({"to": ["1x"]})
        and validate_recipients(["ZzLead"]) and validate_recipients({"to": 3}))
    chk("validate_recipients: khoá do engine chọn (ASA không có t3_cc)",
        validate_recipients({"to": ["ZzLead"], "t3_cc": ["ZzBoss"]}, keys=("to", "cc")) != []
        and validate_recipients({"to": ["ZzLead"], "cc": []}, keys=("to", "cc")) == [])
    chk("validate_recipients require_to: to rỗng/thiếu → lỗi; có → hợp lệ",
        validate_recipients({"cc": ["ZzBoss"]}, require_to=True) and validate_recipients({"to": []}, require_to=True)
        and validate_recipients({"to": "ZzLead"}, require_to=True) == [])
    chk("validate_recipients: thông báo nêu chỗ sai", any("ctl.recipients.to" in e for e in
                                                        validate_recipients({"to": ["1x"]}, "ctl.recipients")))

    # ---- danh bạ hợp nhất (D6)
    import tempfile
    from pathlib import Path as _P
    chk("validate_people_file: rỗng / có _doc / chuỗi hoặc danh sách email → hợp lệ",
        validate_people_file({"_doc": "x", "directory": {}}) == []
        and validate_people_file({"directory": {"ZzBoss": "boss@example.test", "ZzCc": ["c1@example.test"]}}) == []
        and validate_people_file({}) == [])
    for bad_f, why in (([], "không phải object"), ({"directory": []}, "directory không phải object"),
                       ({"directory": {"1x": "a@example.test"}}, "handle sai"),
                       ({"directory": {"ZzBoss": "không-phải-email"}}, "email sai"),
                       ({"directory": {"ZzBoss": "a@example.test\r\nBcc: e@x.test"}}, "chèn xuống dòng"),
                       ({"directory": {"ZzBoss": []}}, "danh sách rỗng"),
                       ({"directory": {"ZzBoss": "a@example.test", "zzboss": "b@example.test"}}, "trùng hoa/thường"),
                       ({"directory": {}, "approvers": {}}, "khoá lạ")):
        chk(f"validate_people_file từ chối ({why})", validate_people_file(bad_f) != [], str(validate_people_file(bad_f)))
    loc = local_emails({"allowed_domains": ["example.test"],
                        "approvers": {"ZzBoss": {"emails": ["Boss.Local@Example.test"], "max_tier": "T3"},
                                      "ZzLead": {"emails": ["lead@example.test", "x"], "tier": "LEADER"},
                                      "ZzNoMail": {"max_tier": "T1"}, "1x": {"emails": ["a@example.test"]}}})
    chk("local_emails: đọc approvers.<h>.emails (UAC/ASA), chữ thường, bỏ địa chỉ hỏng/handle sai/không email",
        loc == {"ZzBoss": ["boss.local@example.test"], "ZzLead": ["lead@example.test"]}, str(loc))
    chk("local_emails: bảng phẳng handle → email cũng nhận; không phải object → {}",
        local_emails({"ZzA": "a@example.test"}) == {"ZzA": ["a@example.test"]} and local_emails(None) == {})
    with tempfile.TemporaryDirectory() as tmp:
        root = _P(tmp)
        d0 = load_directory(root)
        chk("load_directory: chưa có file chung, chưa có cục bộ → rỗng, không lỗi", d0.emails == {} and d0.errors == [])
        (root / "config").mkdir()
        people_file_path(root).write_text(json.dumps({"_doc": "x", "directory": {
            "ZzBoss": "boss.shared@example.test", "ZzCc": ["cc@example.test"]}}), encoding="utf-8")
        d1 = load_directory(root, local_raw={"approvers": {"ZzBoss": {"emails": ["boss.local@example.test"]},
                                                           "ZzLead": {"emails": ["lead@example.test"]}}})
        chk("load_directory: file chung ∪ cục bộ, trùng handle → GỘP email (cục bộ trước), không thay thế",
            d1.emails == {"ZzBoss": ["boss.local@example.test", "boss.shared@example.test"],
                          "ZzCc": ["cc@example.test"], "ZzLead": ["lead@example.test"]}
            and d1.source == {"ZzBoss": "both", "ZzCc": "shared", "ZzLead": "local"}, str((d1.emails, d1.source)))
        mu = merge_directories({"ZzBoss": ["a@example.test", "b@example.test"]}, {"ZzBoss": ["A@Example.test"]})
        chk("MUST-1 merge_directories: chung có 2 địa chỉ, cục bộ chỉ 1 (khác hoa/thường) → đủ 2, không trùng",
            mu.get("ZzBoss") == ["A@Example.test", "b@example.test"] and mu.source["ZzBoss"] == "both", str(mu.emails))
        mu0 = merge_directories({"ZzBoss": ["a@example.test", "b@example.test"]}, {})
        chk("MUST-1 máy mới (không danh bạ cục bộ) → đủ email của file chung",
            mu0.get("ZzBoss") == ["a@example.test", "b@example.test"] and mu0.source["ZzBoss"] == "shared")
        lp = local_directory_path(root, "GG")
        chk("local_directory_path: GG → .secrets/uac-autopilot/approvers.json, ASA → asa-autopilot",
            lp.as_posix().endswith(".secrets/uac-autopilot/approvers.json")
            and local_directory_path(root, "asa").as_posix().endswith(".secrets/asa-autopilot/approvers.json"))
        lp.parent.mkdir(parents=True)
        lp.write_text(json.dumps({"approvers": {"ZzCc": {"emails": ["cc.local@example.test"]}}}), encoding="utf-8")
        d2 = load_directory(root, local_path=lp)
        chk("load_directory(local_path): đọc file cục bộ (fixture tạm) + gộp với file chung",
            d2.get("ZzCc") == ["cc.local@example.test", "cc@example.test"]
            and d2.get("ZzBoss") == ["boss.shared@example.test"], str(d2.emails))
        lp.write_text("{hỏng", encoding="utf-8")
        chk("load_directory: cục bộ hỏng → chỉ file chung, không ném lỗi",
            load_directory(root, local_path=lp).emails == {"ZzBoss": ["boss.shared@example.test"],
                                                           "ZzCc": ["cc@example.test"]})
        people_file_path(root).write_text(json.dumps({"directory": {"ZzBoss": "sai"}}), encoding="utf-8")
        d3 = load_directory(root, local_raw={"approvers": {"ZzLead": {"emails": ["lead@example.test"]}}})
        chk("file chung sai → BỎ cả file (fail-closed) + nêu lỗi; cục bộ vẫn dùng",
            d3.emails == {"ZzLead": ["lead@example.test"]} and d3.errors and "autopilot_people.json" in d3.errors[0])
        people_file_path(root).write_text("{hỏng", encoding="utf-8")
        chk("file chung không đọc được → bỏ + lỗi", load_directory(root).errors != [])
        emails, missing = always_cc_status(["ZzCc", "ZzBoss", "ZzCc"], d1)
        chk("always_cc_status: phân giải được → email (đủ mọi địa chỉ đã gộp); THIẾU → danh sách handle (không chặn)",
            emails == ["cc@example.test", "boss.local@example.test", "boss.shared@example.test"] and missing == [],
            str((emails, missing)))
        emails, missing = always_cc_status(["ZzBoss", "ZzGhost"], d3)
        chk("always_cc_status: handle không có email → trả về để engine báo P1",
            emails == [] and missing == ["ZzBoss", "ZzGhost"], str((emails, missing)))
        chk("missing_cc_problem: câu P1 đúng thiết kế",
            missing_cc_problem("ZzBoss") == "chưa Cc được ZzBoss — thiếu email trong config/autopilot_people.json"
            and MISSING_CC_SEVERITY == "P1")
        m3 = EmailMessage()
        m3["To"] = "cc@example.test"
        added, miss = add_always_cc(m3, ["ZzCc", "ZzBoss", "ZzGhost"], d1)
        chk("add_always_cc: thêm MỌI email phân giải được (bỏ trùng To), trả handle thiếu, thư vẫn dựng được",
            added == ["boss.local@example.test", "boss.shared@example.test"] and miss == ["ZzGhost"]
            and m3["Cc"] == "boss.local@example.test, boss.shared@example.test", str((added, miss, m3["Cc"])))
        m4 = EmailMessage()
        m4["To"] = "x@example.test"
        added, miss = add_always_cc(m4, ["ZzCc", "ZzBoss"], d1, only=["ZzBoss"])
        chk("add_always_cc(only=): chỉ người trong tập được dùng mã",
            added == ["boss.local@example.test", "boss.shared@example.test"] and miss == [], str((added, miss)))
        evil = Directory(emails={"ZzBoss": ["boss@example.test\r\nBcc: e@x.test"]}, source={"ZzBoss": "local"})
        m5 = EmailMessage()
        m5["To"] = "x@example.test"
        added, miss = add_always_cc(m5, ["ZzBoss"], evil)
        chk("add_always_cc: địa chỉ chèn header → không chèn, tính là thiếu (không ném lỗi)",
            added == [] and miss == ["ZzBoss"] and m5["Cc"] is None, str((added, miss)))
    repo = _P(__file__).resolve().parents[2]
    real = people_file_path(repo)
    if real.exists():
        try:
            rraw = json.loads(real.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            rraw = {"_err": str(e)}
        chk("config/autopilot_people.json thật: hợp lệ + có _doc", validate_people_file(rraw) == []
            and bool(rraw.get("_doc")), str(validate_people_file(rraw)))
        shared_real, _e = load_shared_directory(repo)
        if "LuongTD" in shared_real:
            dm = merge_directories(shared_real, {"LuongTD": [shared_real["LuongTD"][0]]})
            chk("MUST-1 danh bạ thật: LuongTD đủ mọi địa chỉ của file chung dù cục bộ chỉ ghi 1",
                sorted(dm.get("LuongTD")) == sorted(shared_real["LuongTD"]) and len(dm.get("LuongTD")) >= 2,
                str(dm.get("LuongTD")))
    total = ok + len(bad)
    print(f"[autopilot_core.people] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--selftest"]:
        return selftest()
    print("Dùng: python scripts/autopilot_core/people.py --selftest")
    return 2


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
