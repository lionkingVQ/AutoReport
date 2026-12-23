#!/usr/bin/env python3
"""Thẻ truy cập dữ liệu theo SẢN PHẨM — chìa nào, ID nào, lệnh nào, bẫy gì, cho từng nguồn.

Vì sao có script này: "sản phẩm X dùng chìa nào cho nguồn Y" trước đây nằm rải ở bốn nơi —
`config/credentials-registry.md` (xếp theo CHÌA), trường lẻ + ghi chú dài trong
`config/projects.json`, logic chọn chìa mặc định riêng của từng script, và trí nhớ cá nhân.
Không chỗ nào trả lời theo sản phẩm, nên khi một lệnh pull lỗi người ta dò từng chìa/tài khoản:
chậm, và dò sai (chìa Apple Ads của org khác vẫn ký được token nhưng API trả RỖNG, trông y hệt
"chi 0 đồng"). Script này ráp hai nguồn khai báo — công thức từng nguồn ở `config/data_access.json`
(engine) + định danh riêng sản phẩm ở `config/projects.json` — rồi ĐO trên đĩa máy này ra thẻ.

Thẻ chỉ chứa ĐƯỜNG DẪN chìa + ID tài khoản, không bao giờ in bí mật (chỉ các khoá được liệt kê
trong `peek` của công thức, và bộ lọc chặn mọi giá trị trông như token).

Trạng thái từng nguồn (đo, không khai tay): NỐI · SẴN SÀNG · THIẾU CHÌA · CHƯA NỐI ·
LỆCH KHAI BÁO · KHÔNG ÁP DỤNG — nghĩa từng mức: `config/data_access.json` → `_trang_thai`.

CLI:
    python scripts/data_access.py --product <MÃ>                  # thẻ gọn (đo trên đĩa máy này)
    python scripts/data_access.py --product <MÃ> --source asc     # một nguồn, đủ bẫy + danh sách tài khoản
    python scripts/data_access.py --product <MÃ> --full           # mọi nguồn, đủ bẫy
    python scripts/data_access.py --products active               # bảng sản phẩm × nguồn
    python scripts/data_access.py --product <MÃ> --write          # sinh products/<MÃ>/product-info/data-access.md
    python scripts/data_access.py --products active --write
    python scripts/data_access.py --check [--json]                # cổng: khai báo ↔ chìa ↔ thẻ chữ
    python scripts/data_access.py --selftest
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import ProductError, add_product_args, codes as product_codes, product_info_dir, raw_dir  # noqa: E402
from registry import RegistryError, project_codes, repo_root  # noqa: E402

if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")

CFG_REL = "config/data_access.json"
CAPS_REL = "config/product_capabilities.json"
PROJECTS_REL = "config/projects.json"
CARD_NAME = "data-access.md"

ST_NOI = "NỐI"
ST_SAN_SANG = "SẴN SÀNG"
ST_THIEU_CHIA = "THIẾU CHÌA"
ST_CHUA_NOI = "CHƯA NỐI"
ST_LECH = "LỆCH KHAI BÁO"
ST_NA = "KHÔNG ÁP DỤNG"
ST_DA_KHAI = "ĐÃ KHAI"

SHORT = {ST_NOI: "OK", ST_SAN_SANG: "sẵn", ST_THIEU_CHIA: "KEY?", ST_CHUA_NOI: "—", ST_LECH: "!!", ST_NA: "n/a", ST_DA_KHAI: "khai"}

# Khoá có tên trông như bí mật không bao giờ được in, kể cả khi ai đó lỡ liệt kê vào `peek`.
SECRET_KEY = re.compile(r"(secret|token|password|passwd|refresh|api_?key|report_key|private_key$)", re.I)

_JSON_CACHE: dict = {}


class AccessError(RuntimeError):
    """Khai báo thiếu/hỏng — báo rõ, không đoán."""


# --------------------------------------------------------------------------- đọc khai báo

def read_json(rel: str):
    """JSON tương đối với gốc repo; None khi thiếu/hỏng. Có cache để bộ tự kiểm nhét ca giả."""
    if rel in _JSON_CACHE:
        return _JSON_CACHE[rel]
    try:
        val = json.loads((repo_root() / rel).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        val = None
    _JSON_CACHE[rel] = val
    return val


def load_cfg() -> dict:
    cfg = read_json(CFG_REL)
    if not isinstance(cfg, dict) or not isinstance(cfg.get("sources"), dict):
        raise AccessError(f"Không đọc được {CFG_REL} — file khai báo PHẢI được commit.")
    return cfg


def project_raw(code: str) -> dict:
    """Khối sản phẩm đọc THẲNG từ projects.json (không áp biến môi trường) — để thẻ chữ
    giống nhau trên mọi máy."""
    cfg = read_json(PROJECTS_REL)
    p = ((cfg or {}).get("projects") or {}).get(code)
    if not isinstance(p, dict):
        raise AccessError(f"Mã sản phẩm '{code}' chưa khai trong {PROJECTS_REL}.")
    return p


def caps_for(code: str) -> dict:
    return (((read_json(CAPS_REL) or {}).get("products")) or {}).get(code) or {}


# --------------------------------------------------------------------------- định dạng

class _Safe(dict):
    def __missing__(self, key):
        return f"<chưa khai {key}>"


def _s(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, tuple)):
        return ",".join(str(x) for x in v)
    return str(v)


def fmt(text: str, p: dict, code: str) -> str:
    data = {k: _s(v) for k, v in p.items() if isinstance(k, str) and not isinstance(v, dict)}
    data["code"] = code
    try:
        return str(text).format_map(_Safe(data))
    except (ValueError, KeyError, IndexError):
        return str(text)


def safe_value(key: str, val):
    """Giá trị được phép in, hoặc None. Chặn khoá giống bí mật + chuỗi dài không dấu cách."""
    if val is None or isinstance(val, (dict, list)):
        return None
    if SECRET_KEY.search(key or ""):
        return None
    s = _s(val)
    if len(s) > 90 and " " not in s:
        return None
    return s


def shorten(text: str, limit: int = 320) -> str:
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    cut = text[:limit]
    stop = max(cut.rfind(". "), cut.rfind("; "), cut.rfind(" "))
    return cut[: stop if stop > limit * 0.6 else limit].rstrip(" ,;.") + " …"


# --------------------------------------------------------------------------- git (chỉ chế độ đo)

_GIT: dict = {}


def git_tracked() -> set | None:
    if "tracked" not in _GIT:
        try:
            r = subprocess.run(["git", "ls-files", "-z", "--", "config", ".secrets"], cwd=repo_root(),
                               capture_output=True, timeout=30)
            _GIT["tracked"] = ({x.decode("utf-8", "replace") for x in r.stdout.split(b"\0") if x}
                               if r.returncode == 0 else None)
        except Exception:  # noqa: BLE001 — không có git thì chỉ không nói được "đã commit hay chưa"
            _GIT["tracked"] = None
    return _GIT["tracked"]


def git_ignored(rel: str) -> bool | None:
    try:
        r = subprocess.run(["git", "check-ignore", "-q", "--", rel], cwd=repo_root(), capture_output=True, timeout=15)
        return r.returncode == 0
    except Exception:  # noqa: BLE001
        return None


# --------------------------------------------------------------------------- chìa

# Mã trạng thái tài khoản quảng cáo Meta (Graph API `account_status`) — để thấy ngay tài khoản
# đã đóng/nợ trong danh sách mà token vẫn "thấy", khỏi chọn nhầm.
ACCOUNT_STATUS = {"1": "đang hoạt động", "2": "bị vô hiệu", "3": "nợ chưa thanh toán", "7": "chờ duyệt rủi ro",
                  "9": "ân hạn", "100": "chờ tất toán", "101": "đã đóng", "201": "đang hoạt động", "202": "đã đóng"}


def _item_label(it: dict, fields: list, named: bool = False) -> str:
    bits = []
    for f in fields:
        v = safe_value(f, it.get(f))
        if v in (None, ""):
            continue
        if f == "account_status":
            v = f"{ACCOUNT_STATUS.get(v, 'mã ' + v)}"
        bits.append(f"{f}={v}" if named and f not in ("id", "name", "advertiser_id", "advertiser_name", "account_status") else v)
    return " · ".join(bits)


def _peek(rel: str, spec: dict, cred: dict, p: dict, allow_read: bool) -> None:
    """Đọc vài trường KHÔNG bí mật của file chìa (theo `peek` trong công thức) vào `cred`."""
    if not spec or not allow_read:
        return
    data = read_json(rel)
    if not isinstance(data, dict):
        return
    for key in spec.get("keys") or []:
        if key in data:
            v = safe_value(key, data[key])
            if v is not None:
                cred["facts"].append((key, v))
    for lname, fields in (spec.get("lists") or {}).items():
        items = [it for it in (data.get(lname) or []) if isinstance(it, dict)]
        cred["lists"][lname] = [_item_label(it, fields, named=True) for it in items]
        cred["list_counts"][lname] = len(items)


def _own_list(rel: str, cspec: dict, cred: dict, p: dict, allow_read: bool) -> None:
    own = cspec.get("own_list")
    if not own or not allow_read:
        return
    data = read_json(rel)
    if not isinstance(data, dict):
        return
    items = [it for it in (data.get(own["list"]) or []) if isinstance(it, dict)]
    want = p.get(own["field"])
    if want:
        hit = next((it for it in items if str(it.get(own["match"])) == str(want)), None)
        if hit is None:
            cred["problems"].append(
                f"`{own['field']}`={want} KHÔNG có trong danh sách của {rel} — token không thấy tài khoản này")
        else:
            cred["facts"].append(("tài khoản của sản phẩm",
                                  _item_label(hit, [own["match"], "name", "advertiser_name", "account_status"])))
    elif items:
        cred["facts"].append((f"số {own['list']} token thấy", str(len(items))))


def resolve_cred(cspec: dict, p: dict, code: str, live: bool) -> dict:
    """Ráp chìa của MỘT nguồn cho MỘT sản phẩm. Không đụng mạng.

    `problems` = khai báo/ghép chìa sai chắc chắn (cổng CHẶN); `warnings` = nghi ngờ (cổng NHẮC).
    Chế độ chữ cố định (live=False) không đọc file chìa local-only để thẻ giống nhau mọi máy.
    """
    kind = (cspec or {}).get("kind", "none")
    cred = {"kind": kind, "files": [], "facts": [], "lists": {}, "list_counts": {}, "problems": [],
            "warnings": [], "account": None, "own": None, "env": []}

    def add_file(rel, role, local_only=False, required=True, markers=None):
        cred["files"].append({"rel": rel, "role": role, "local_only": bool(local_only),
                              "required": bool(required), "markers": markers or []})

    def readable(local_only):
        return live or not local_only

    if kind == "asc_account":
        name = p.get(cspec["field"])
        reg = read_json(cspec["registry"])
        entry = None
        if isinstance(reg, list):
            entry = next((a for a in reg if isinstance(a, dict) and a.get("name") == name), None)
        if name and entry is None:
            cred["problems"].append(f"`{cspec['field']}`={name} KHÔNG có trong {cspec['registry']}")
        if entry:
            cred["account"] = entry
            if entry.get("p8Path"):
                add_file(entry["p8Path"], f"khoá .p8 của nhà {name}")
            cred["facts"].append(("nhà Apple", str(name)))
            for k, label in (("keyId", "keyId"), ("keyType", "loại khoá"), ("issuerId", "issuerId")):
                v = safe_value(k, entry.get(k))
                if v:
                    cred["facts"].append((label, v))
            cred["facts"].append(("vendorNumber", "có" if entry.get("vendorNumber") else "CHƯA khai"))
    elif kind == "field_file":
        rel = p.get(cspec["field"])
        # "RIÊNG" chỉ khi sản phẩm trỏ tới một file KHÁC chìa mặc định — khai thẳng đường dẫn mặc định
        # vẫn là chìa dùng chung.
        cred["own"] = bool(rel) and rel != (cspec.get("default") or "")
        rel = rel or cspec.get("default") or ""
        if rel:
            add_file(rel, "chìa RIÊNG của sản phẩm" if cred["own"] else "chìa mặc định dùng chung",
                     cspec.get("local_only"))
            _peek(rel, cspec.get("peek") or {}, cred, p, readable(cspec.get("local_only")))
            data = read_json(rel) if readable(cspec.get("local_only")) else None
            if isinstance(data, dict) and cspec.get("org_field") and p.get(cspec["org_field"]):
                got = str(data.get(cspec["org_key"], ""))
                want = str(p[cspec["org_field"]])
                if got == want:
                    cred["facts"].append((f"{cspec['org_key']} khớp {cspec['org_field']}", f"✓ {want}"))
                else:
                    cred["problems"].append(
                        f"{cspec['org_key']}={got or '(trống)'} trong {rel} KHÁC `{cspec['org_field']}`={want} của sản phẩm — "
                        "chìa này thuộc org khác: token vẫn ký được nhưng API trả RỖNG")
            if isinstance(data, dict) and cspec.get("billing_field") and p.get(cspec["billing_field"]):
                got = str(data.get(cspec["billing_key"], ""))
                want = str(p[cspec["billing_field"]])
                ack = p.get(cspec["billing_ack_field"]) if cspec.get("billing_ack_field") else None
                if got and got != want and ack:
                    # Chìa thuộc dự án khác nhưng đã kiểm dry-run tạo job được ở dự án tính tiền → không cảnh báo
                    cred["facts"].append((f"{cspec['billing_key']} KHÁC {cspec['billing_field']} (đã xác nhận)",
                                          f"✓ {got} → tính tiền {want}"))
                elif got and got != want:
                    cred["warnings"].append(
                        f"{cspec['billing_key']} của {rel} là '{got}' nhưng `{cspec['billing_field']}`={want} — "
                        "truy vấn sẽ tính tiền vào dự án của chìa, không phải dự án đã khai "
                        f"(đã kiểm dry-run tạo job được ở dự án khai thì ghi `{cspec.get('billing_ack_field', 'ga4_billing_cross_project')}` vào config/projects.json)")
    elif kind == "file":
        rel = cspec["file"]
        add_file(rel, "chìa dùng chung của danh mục", cspec.get("local_only"))
        allow = readable(cspec.get("local_only"))
        _peek(rel, cspec.get("peek") or {}, cred, p, allow)
        _own_list(rel, cspec, cred, p, allow)
    elif kind == "files":
        for f in cspec.get("files") or []:
            add_file(f["file"], f.get("role", ""), f.get("local_only"), f.get("required", True), f.get("placeholder_markers"))
    elif kind == "env":
        cred["env"] = list(cspec.get("names") or [])
    return cred


def annotate_presence(cred: dict, root: Path) -> None:
    """Chế độ đo: file chìa có trên máy này không, đã commit hay local-only, còn là khung mẫu không."""
    import os

    tracked = git_tracked()
    for f in cred["files"]:
        path = root / f["rel"]
        f["exists"] = path.exists()
        f["tracked"] = (f["rel"] in tracked) if tracked is not None else None
        f["ignored"] = None if (f["tracked"] or not f["exists"]) else git_ignored(f["rel"])
        f["placeholder"] = False
        if f["exists"] and f["markers"]:
            try:
                text = path.read_text(encoding="utf-8-sig", errors="replace").upper()
                f["placeholder"] = any(m.upper() in text for m in f["markers"])
            except OSError:
                pass
        if f["exists"] and f["local_only"]:
            try:
                f["mtime"] = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
            except OSError:
                pass
    cred["env_present"] = {n: bool(os.environ.get(n)) for n in cred["env"]}


def cred_missing(cred: dict) -> list:
    """Lý do chìa KHÔNG dùng được trên máy này (chỉ tính khi đã annotate_presence)."""
    out = []
    for f in cred["files"]:
        if f.get("required") and not f.get("exists"):
            out.append(f"thiếu file `{f['rel']}` trên máy này")
        elif f.get("required") and f.get("placeholder"):
            out.append(f"`{f['rel']}` vẫn là khung mẫu chưa điền")
    for name, ok in (cred.get("env_present") or {}).items():
        if not ok:
            out.append(f"thiếu biến môi trường {name} trên máy này")
    return out


# --------------------------------------------------------------------------- bằng chứng trên đĩa

_DAY_RE = re.compile(r"20\d{2}-\d{2}-\d{2}")
_NAME_DATE_RE = re.compile(r"(20\d{2})[-_]?(\d{2})(?:[-_]?(\d{2}))?")


def _ledger_days_latest(root: Path, pats: list) -> str | None:
    """Ngày `ok` mới nhất trong sổ độ phủ kiểu {loại: {days: {ngày: {status}}}} (vd ASC Sales).

    Tên file chỉ cho biết THÁNG của file gộp tháng (…_2026-10.csv) — sổ này cho biết ngày thật.
    """
    seen = set()
    for pat in pats:
        # phần cố định của mẫu: cắt tại ký tự đại diện đầu tiên
        parts = []
        for part in str(pat).replace("\\", "/").split("/"):
            if any(c in part for c in "*?["):
                break
            parts.append(part)
        head = "/".join(parts)
        if not head or head in seen:
            continue
        seen.add(head)
        try:
            book = json.loads((root / head / "_pull_coverage.json").read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        best = None
        for val in (book.values() if isinstance(book, dict) else []):
            days = val.get("days") if isinstance(val, dict) else None
            if isinstance(days, dict):
                for d, meta in days.items():
                    if isinstance(meta, dict) and meta.get("status") == "ok" and _DAY_RE.fullmatch(str(d)):
                        best = max(best or d, d)
        if best:
            return best
    return None


def _name_latest(hits: list) -> str | None:
    """Kỳ mới nhất đọc từ TÊN file (không dùng mtime — git pull đổi mtime). File chỉ mang
    tháng thì in `YYYY-MM (tháng)` chứ không bịa ngày mùng 1."""
    from datetime import date as _date

    best = None
    for f in hits:
        for m in _NAME_DATE_RE.finditer(f.name):
            y, mo, d = int(m.group(1)), int(m.group(2)), m.group(3)
            if not 1 <= mo <= 12:
                continue
            try:
                got = _date(y, mo, int(d) if d else 1)
            except ValueError:
                continue
            if got > _date.today():
                continue
            key = (got, bool(d))
            if best is None or key > best:
                best = key
    if not best:
        return None
    return best[0].isoformat() if best[1] else best[0].strftime("%Y-%m") + " (tháng)"


def evidence(code: str, probes: dict) -> list:
    """Mỗi probe → {label, files, latest, note}: dữ liệu đã land cho sản phẩm này, mới nhất tới ngày nào."""
    if not probes:
        return []
    try:
        root = raw_dir(code=code)
    except (ProductError, RegistryError, Exception):  # noqa: BLE001 — sản phẩm chưa dựng thư mục
        return []
    try:
        import product_readiness as pr  # noqa: PLC0415
    except Exception:  # noqa: BLE001
        pr = None
    out = []
    for label, pats in probes.items():
        every = sorted({f for pat in pats for f in root.glob(pat) if f.is_file()})
        # File chỉ có dòng tiêu đề (lượt kéo không tìm thấy gì) KHÔNG phải dữ liệu: đếm riêng,
        # không để "có file" đọc thành "có dữ liệu" (đo 27/10/2026: có sản phẩm 2 file Meta + 3 file
        # TikTok mà 0 dòng).
        hits = [f for f in every if _has_rows(f)]
        latest, note = (None, "")
        if hits:
            latest = _ledger_days_latest(root, pats)
            if not latest and pr is not None:
                try:
                    latest, note = pr._coverage_latest(root, pats)
                except Exception:  # noqa: BLE001
                    latest, note = (None, "")
            if not latest:
                latest = _name_latest(hits)
        out.append({"label": label, "files": len(hits), "empty": len(every) - len(hits),
                    "latest": latest, "note": note})
    return out


def _has_rows(path: Path) -> bool:
    """CSV có ít nhất một dòng dữ liệu sau dòng tiêu đề. Loại khác: coi là có."""
    if path.suffix.lower() != ".csv":
        return True
    try:
        with open(path, "rb") as fh:
            fh.readline()
            return bool(fh.readline().strip())
    except OSError:
        return False


# --------------------------------------------------------------------------- một ô (sản phẩm × nguồn)

def decide_state(rec: dict, p: dict, caps_prod: dict, cred: dict, evid: list, live: bool):
    expected = caps_prod.get("sources_expected")
    capkeys = rec.get("capability") or []
    if expected and capkeys and not (set(capkeys) & set(expected)):
        return ST_NA, shorten(caps_prod.get("note") or "sản phẩm khai không nối nguồn này", 260)
    req_all = rec.get("requires_all") or []
    req_any = rec.get("requires_any") or []
    miss_all = [f for f in req_all if not p.get(f)]
    any_ok = (not req_any) or any(p.get(f) for f in req_any)
    declared = not miss_all and any_ok
    has_data = any(e["files"] for e in evid)
    if not declared:
        need = list(miss_all) + ([" hoặc ".join(req_any)] if not any_ok else [])
        why = "chưa khai " + ", ".join(need) + " trong config/projects.json"
        if live and has_data:
            return ST_LECH, why + " — nhưng đã có dữ liệu trên đĩa (nghi khai thiếu)"
        return ST_CHUA_NOI, why + " ⇒ sản phẩm chưa có nguồn này; KHÔNG thử chìa của sản phẩm khác"
    if not live:
        return ST_DA_KHAI, ""
    reasons = list(cred["problems"]) + cred_missing(cred)
    if reasons:
        return ST_THIEU_CHIA, "; ".join(reasons[:2])
    return (ST_NOI if has_data else ST_SAN_SANG), ""


def build_cell(code: str, key: str, rec: dict, p: dict, live: bool) -> dict:
    caps_prod = caps_for(code)
    cred = resolve_cred(rec.get("credential") or {"kind": "none"}, p, code, live)
    if live:
        annotate_presence(cred, repo_root())
    evid = evidence(code, rec.get("probes") or {}) if live else []
    state, why = decide_state(rec, p, caps_prod, cred, evid, live)

    ids = [(f, _s(p[f])) for f in (rec.get("ids") or []) if p.get(f) not in (None, "", [])]
    scope = ""
    sc = rec.get("scope")
    if isinstance(sc, dict):
        own = any(p.get(f) for f in (sc.get("own_if") or []))
        if cred.get("own") is not None:  # chìa kiểu field_file: "riêng" = trỏ tới file KHÁC mặc định
            own = bool(cred["own"])
        scope = fmt(sc.get("own" if own else "shared", ""), p, code)
    elif isinstance(sc, str):
        scope = fmt(sc, p, code)

    warnings = list(cred["warnings"])
    for need in rec.get("needs") or []:
        if need.get("where") == "account" and cred.get("account") is not None and not cred["account"].get(need["key"]):
            warnings.append(f"thiếu {need['key']} ⇒ {need['unlocks']}")
    for fld, text in (rec.get("optional_ids_note") or {}).items():
        if not p.get(fld) and state not in (ST_CHUA_NOI, ST_NA):
            warnings.append(text)
    if live:
        for f in cred["files"]:
            if f.get("exists") and f.get("placeholder") and not f.get("required"):
                warnings.append(f"`{f['rel']}` là khung mẫu chưa điền — KHÔNG phải chìa, đừng tìm mật khẩu trong đó")

    notes = [(f, shorten(p[f])) for f in (rec.get("notes_fields") or []) if p.get(f)]
    missing = [f for f in (rec.get("requires_all") or []) if not p.get(f)]
    if rec.get("requires_any") and not any(p.get(f) for f in rec["requires_any"]):
        missing.append(" hoặc ".join(rec["requires_any"]))
    return {
        "key": key, "label": rec.get("label", key), "state": state, "why": why, "missing": missing,
        "cred": cred, "ids": ids, "scope": scope,
        "entry": [fmt(e, p, code) for e in (rec.get("entry") or [])],
        "evidence": evid, "warnings": warnings, "traps": list(rec.get("traps") or []),
        "notes": notes, "see": list(rec.get("see") or []),
    }


def build_card(code: str, live: bool = True, only: str | None = None) -> dict:
    cfg = load_cfg()
    p = project_raw(code)
    cells = []
    for key, rec in cfg["sources"].items():
        if key.startswith("_") or (only and key != only):
            continue
        cells.append(build_cell(code, key, rec, p, live))
    return {"code": code, "name": p.get("name", code), "active": bool(p.get("active")), "cells": cells, "cfg": cfg}


# --------------------------------------------------------------------------- hiển thị

def _git_word(f: dict) -> str:
    if f.get("tracked") is True:
        return "đã commit"
    if f.get("exists") and f.get("ignored"):
        return "gitignore (chỉ máy được cấp có)"
    if f.get("exists") and f.get("tracked") is False:
        return "CHƯA commit"
    return ""


def cred_lines(cell: dict, live: bool, full: bool) -> list:
    cred = cell["cred"]
    out = []
    for f in cred["files"]:
        bits = [f"`{f['rel']}`", f["role"]]
        if live:
            if f.get("exists"):
                w = _git_word(f)
                if w:
                    bits.append(w)
                if f.get("mtime"):
                    bits.append(f"sửa {f['mtime']}")
                bits.append("có trên máy")
            else:
                bits.append("KHÔNG có trên máy này")
        elif f["local_only"]:
            bits.append("gitignore — chỉ máy được cấp có")
        out.append(" — ".join(bits))
    for name in cred["env"]:
        ok = (cred.get("env_present") or {}).get(name)
        out.append(f"biến môi trường {name}" + ("" if not live else (" — có trên máy" if ok else " — THIẾU trên máy này")))
    if cred["facts"]:
        out.append(" · ".join(f"{k}={v}" for k, v in cred["facts"]))
    if full:
        for lname, rows in cred["lists"].items():
            out.append(f"{lname} ({len(rows)}):")
            out.extend(f"    - {r}" for r in rows)
    return out


def evid_line(cell: dict) -> str:
    parts = []
    for e in cell["evidence"]:
        if e["files"]:
            parts.append(f"{e['label']}: {e['files']} file, mới nhất {e['latest'] or 'không đọc được kỳ'}"
                         + (f" ({e['note']})" if e.get("note") else "")
                         + (f" [+{e['empty']} file rỗng]" if e.get("empty") else ""))
        elif e.get("empty"):
            parts.append(f"{e['label']}: CHƯA có dữ liệu ({e['empty']} file chỉ có dòng tiêu đề)")
        else:
            parts.append(f"{e['label']}: chưa có file")
    return " · ".join(parts)


def render_text(card: dict, full: bool, only: str | None) -> str:
    L = []
    L.append(f"THẺ TRUY CẬP DỮ LIỆU — {card['code']} · {card['name']} ({'đang hoạt động' if card['active'] else 'chưa bật'})")
    L.append("Chìa nằm ở config/ (đã commit, trừ ô ghi 'gitignore'). Thẻ chỉ có ĐƯỜNG DẪN + ID, không có bí mật. "
             "Trạng thái đo trên đĩa máy này.")
    L.append("Dùng ĐÚNG chìa + ID dưới đây. KHÔNG dò từng chìa/tài khoản, KHÔNG hỏi user đường dẫn chìa. "
             "CHƯA NỐI = sản phẩm không có nguồn đó.")
    L.append("")
    for c in card["cells"]:
        head = f"[{c['key']}] {c['state']} — {c['label']}"
        L.append(head)
        if c["state"] in (ST_CHUA_NOI, ST_NA) and not full and not only:
            L.append(f"    {c['why']}")
            continue
        if c["state"] in (ST_CHUA_NOI, ST_NA):
            L.append(f"    {c['why']}")
        for i, ln in enumerate(cred_lines(c, True, bool(only))):
            L.append(("    chìa : " if i == 0 else "           ") + ln)
        if c["ids"]:
            L.append("    ID   : " + " · ".join(f"{k}={v}" for k, v in c["ids"]))
        if c["scope"]:
            L.append("    phạm vi: " + c["scope"])
        ev = evid_line(c)
        if ev:
            L.append("    data : " + ev)
        if c["state"] == ST_THIEU_CHIA and c["why"]:
            L.append("    ✗    : " + c["why"])
        elif c["state"] == ST_LECH:
            L.append("    ✗    : " + c["why"])
        if c["state"] not in (ST_CHUA_NOI, ST_NA):
            for i, e in enumerate(c["entry"]):
                L.append(("    gọi  : " if i == 0 else "           ") + e)
        for w in c["warnings"]:
            L.append("    ⚠    : " + w)
        if full or only:
            for t in c["traps"]:
                L.append("    bẫy  : " + t)
            for f, n in c["notes"]:
                L.append(f"    ghi chú sản phẩm (`{f}`): {n}")
            if c["see"]:
                L.append("    xem  : " + " · ".join(c["see"]))
        elif c["traps"] and c["state"] not in (ST_CHUA_NOI, ST_NA):
            L.append(f"    bẫy  : {len(c['traps'])} điều — `--source {c['key']}` để đọc")
    if not only:
        L.append("")
        L.extend(footer_lines(card["cfg"]))
    return "\n".join(L)


def footer_lines(cfg: dict) -> list:
    L = []
    keyless = cfg.get("keyless") or []
    if keyless:
        L.append("KHÔNG cần chìa (chạy thẳng, đừng đi tìm chìa): " + " · ".join(f"{k['label']} ({k['entry']})" for k in keyless))
    for f in cfg.get("forbidden") or []:
        L.append(f"CẤM: {f['label']} — {f['why']}")
    decoys = [fam for fam in (cfg.get("credential_families") or []) if fam.get("owner") == "decoy"]
    if decoys:
        L.append("Chìa KHÔNG gán cho nguồn dữ liệu nào (đừng chọn): "
                 + " · ".join(f"`{d['glob']}` ({d['note']})" for d in decoys))
    return L


def render_matrix(cards: list, cfg: dict) -> str:
    keys = [k for k in cfg["sources"] if not k.startswith("_")]
    w = max(len(k) for k in keys)
    L = ["BẢN ĐỒ TRUY CẬP — sản phẩm × nguồn (đo trên đĩa máy này). "
         "OK=nối+có data · sẵn=khai đủ chưa kéo · KEY?=thiếu chìa · —=chưa nối · !!=lệch khai báo · n/a=không áp dụng", ""]
    head = "sản phẩm".ljust(10) + " ".join(k[:8].ljust(8) for k in keys)
    L.append(head)
    for card in cards:
        row = (card["code"] + ("" if card["active"] else "*")).ljust(10)
        row += " ".join(SHORT.get(c["state"], "?").ljust(8) for c in card["cells"])
        L.append(row)
    L.append("")
    L.append("(* = sản phẩm chưa bật.) Chi tiết một sản phẩm: python scripts/data_access.py --product <MÃ>")
    return "\n".join(L)


# --- thẻ chữ cố định (commit được, giống nhau mọi máy)

def render_md(code: str) -> str:
    card = build_card(code, live=False)
    L = []
    L.append(f"# Thẻ truy cập dữ liệu — {card['code']} · {card['name']}")
    L.append("")
    L.append(f"> **Sinh tự động** từ `config/projects.json` + `config/data_access.json` bởi "
             f"`python scripts/data_access.py --product {code} --write`. Sửa tay sẽ bị ghi đè — muốn đổi, sửa hai file nguồn rồi chạy lại.")
    L.append("> Thẻ chỉ có **đường dẫn chìa + ID tài khoản**, không có bí mật. Trạng thái đo trên máy "
             f"(chìa có/không, data tới ngày nào): `python scripts/data_access.py --product {code}`.")
    L.append("> **Luật dùng:** cần kéo data / gọi nền tảng cho sản phẩm này → dùng ĐÚNG chìa + ID ở đây. "
             "**Không dò từng chìa/tài khoản, không hỏi user đường dẫn chìa.** Ô `CHƯA NỐI` = sản phẩm không có nguồn đó → "
             "báo bản đồ năng lực, không thử chìa của sản phẩm khác. Biết thêm chìa/ID/bẫy mới → khai vào "
             "`config/projects.json` rồi chạy lại lệnh `--write`.")
    L.append("")
    L.append("| Nguồn | Khai báo | Chìa | ID |")
    L.append("|---|---|---|---|")
    na_why = ""
    for c in card["cells"]:
        off = c["state"] in (ST_CHUA_NOI, ST_NA)
        files = "—" if off else ("<br>".join(
            f"`{f['rel']}`" + (" (gitignore)" if f["local_only"] else "") for f in c["cred"]["files"]) or "—")
        ids = "<br>".join(f"`{k}`={v}" for k, v in c["ids"]) or "—"
        state = c["state"]
        if state == ST_CHUA_NOI and c["missing"]:
            state += f" (thiếu `{'`, `'.join(c['missing'])}`)"
        if state == ST_NA and not na_why:
            na_why = c["why"]
        L.append(f"| **{c['key']}** — {c['label']} | {state} | {files} | {ids} |")
    if na_why:
        L.append("")
        L.append(f"> **KHÔNG ÁP DỤNG:** {na_why}")
    L.append("")
    L.append("## Chi tiết từng nguồn đã khai")
    L.append("")
    L.append("*Bẫy chung của từng nguồn (không lặp ở đây): "
             f"`python scripts/data_access.py --product {code} --source <khoá>`.*")
    for c in card["cells"]:
        if c["state"] in (ST_CHUA_NOI, ST_NA):
            continue
        L.append("")
        L.append(f"### {c['key']} — {c['label']}")
        for ln in cred_lines(c, False, False):
            L.append(f"- **Chìa:** {ln}")
        if c["scope"]:
            L.append(f"- **Phạm vi:** {c['scope']}")
        for e in c["entry"]:
            L.append(f"- **Gọi:** {e}")
        for w in c["warnings"]:
            L.append(f"- ⚠ {w}")
        for f, n in c["notes"]:
            L.append(f"- *Ghi chú sản phẩm (`{f}`):* {n}")
    L.append("")
    L.append("## Ngoài các nguồn trên")
    L.append("")
    L.append("- Nguồn KHÔNG cần chìa · chìa không gán cho nguồn nào (đừng chọn) · nguồn bị CẤM: "
             f"xem cuối bản in của `python scripts/data_access.py --product {code}` hoặc `config/data_access.json`.")
    L.append("")
    return "\n".join(L)


def card_path(code: str, ensure: bool = False) -> Path:
    """Đường dẫn thẻ chữ. `ensure` chỉ bật khi GHI — cổng kiểm không được tạo thư mục."""
    return product_info_dir(code=code, ensure=ensure) / CARD_NAME


def write_card(code: str) -> Path:
    path = card_path(code, ensure=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_md(code))
    return path


# --------------------------------------------------------------------------- cổng kiểm

def orphan_credentials(cfg: dict) -> list:
    root = repo_root()
    rx = re.compile(cfg.get("credential_like_regex") or r"$^")
    fams = [f["glob"] for f in cfg.get("credential_families") or []]
    out = []
    cdir = root / "config"
    if not cdir.is_dir():
        return out
    for path in sorted(cdir.iterdir()):
        if not path.is_file():
            continue
        rel = f"config/{path.name}"
        if rx.search(rel) and not any(fnmatch.fnmatch(rel, g) for g in fams):
            out.append(rel)
    return out


def run_check(spec) -> dict:
    block, warn = [], []
    cfg = load_cfg()
    codes_list = product_codes(spec)
    for code in codes_list:
        p = project_raw(code)
        for key, rec in cfg["sources"].items():
            if key.startswith("_"):
                continue
            cred = resolve_cred(rec.get("credential") or {"kind": "none"}, p, code, live=False)
            # chỉ kiểm chìa khi sản phẩm ĐÃ khai định danh của nguồn đó (CHƯA NỐI thì không có gì để kiểm)
            req_all = rec.get("requires_all") or []
            req_any = rec.get("requires_any") or []
            declared = all(p.get(f) for f in req_all) and ((not req_any) or any(p.get(f) for f in req_any))
            if not declared:
                continue
            for msg in cred["problems"]:
                block.append(f"{code}/{key}: {msg}")
            for msg in cred["warnings"]:
                warn.append(f"{code}/{key}: {msg}")
            for f in cred["files"]:
                if f["local_only"] or not f["required"]:
                    continue
                if not (repo_root() / f["rel"]).exists():
                    block.append(f"{code}/{key}: file chìa `{f['rel']}` không có trong cây repo — khai sai đường dẫn hoặc quên commit")
        # thẻ chữ
        try:
            path = card_path(code)
            expected = render_md(code)
            if not path.exists():
                warn.append(f"{code}: chưa có thẻ chữ products/{code}/product-info/{CARD_NAME} — chạy "
                            f"`python scripts/data_access.py --product {code} --write`")
            elif path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
                warn.append(f"{code}: thẻ chữ products/{code}/product-info/{CARD_NAME} lệch khai báo — chạy "
                            f"`python scripts/data_access.py --product {code} --write` rồi commit kèm")
        except (OSError, ProductError, RegistryError) as exc:
            warn.append(f"{code}: không kiểm được thẻ chữ ({exc})")
    for rel in orphan_credentials(cfg):
        warn.append(f"`{rel}` trông như một chìa nhưng chưa khai trong `credential_families` của {CFG_REL} — "
                    "khai nguồn/chủ của nó để Claude khỏi phải dò")
    return {"block": block, "warn": warn, "products": codes_list}


# --------------------------------------------------------------------------- tự kiểm

def selftest() -> int:
    ok = True

    def chk(label, cond, extra=""):
        nonlocal ok
        print(f"  {'OK  ' if cond else 'FAIL'} {label} {extra}")
        ok = ok and bool(cond)

    chk("bộ lọc chặn khoá giống bí mật", safe_value("access_token", "abc") is None and safe_value("client_email", "a@b.c") == "a@b.c")
    chk("bộ lọc chặn chuỗi dài không dấu cách", safe_value("project_id", "x" * 120) is None)
    chk("`private_key_path` (đường dẫn) vẫn được in", safe_value("private_key_path", "config/k.pem") == "config/k.pem")

    # ca giả: nhét vào cache thay vì đụng file thật
    saved = dict(_JSON_CACHE)
    try:
        _JSON_CACHE["config/_t_asa.json"] = {"orgId": "111"}
        spec = {"kind": "field_file", "field": "asa_credentials", "default": "config/_t_asa.json",
                "org_field": "asa_org_id", "org_key": "orgId", "peek": {"keys": ["orgId"]}}
        bad = resolve_cred(spec, {"asa_org_id": "222"}, "XX", live=True)
        chk("orgId của chìa lệch asa_org_id ⇒ problem (cổng chặn)", any("RỖNG" in x for x in bad["problems"]))
        good = resolve_cred(spec, {"asa_org_id": "111"}, "XX", live=True)
        chk("orgId khớp ⇒ không problem", not good["problems"])
        _JSON_CACHE["config/_t_meta.json"] = {"ad_accounts": [{"id": "act_1", "name": "n", "account_status": 1}]}
        mspec = {"kind": "file", "file": "config/_t_meta.json", "own_list": {"list": "ad_accounts", "field": "meta_ad_account", "match": "id"},
                 "peek": {"lists": {"ad_accounts": ["id", "name"]}}}
        miss = resolve_cred(mspec, {"meta_ad_account": "act_999"}, "XX", live=True)
        chk("ID khai không có trong danh sách của token ⇒ problem", bool(miss["problems"]))
        hit = resolve_cred(mspec, {"meta_ad_account": "act_1"}, "XX", live=True)
        chk("ID khai có trong danh sách ⇒ sạch", not hit["problems"])
        chk("không rò token: không giá trị nào dài kiểu token trong facts",
            all(len(v) < 90 for _k, v in hit["facts"]))
    finally:
        _JSON_CACHE.clear()
        _JSON_CACHE.update(saved)

    rec_any = {"requires_any": ["a", "b"]}
    st, _ = decide_state(rec_any, {"b": "1"}, {}, {"problems": [], "files": [], "env": [], "env_present": {}}, [], live=False)
    chk("khai MỘT trong các trường any-of là đủ ⇒ ĐÃ KHAI", st == ST_DA_KHAI, st)
    st, _ = decide_state(rec_any, {}, {}, {"problems": [], "files": [], "env": [], "env_present": {}}, [], live=False)
    chk("không khai trường nào ⇒ CHƯA NỐI", st == ST_CHUA_NOI, st)
    st, _ = decide_state({"capability": ["x"], "requires_any": ["a"]}, {"a": "1"}, {"sources_expected": ["y"]},
                         {"problems": [], "files": [], "env": [], "env_present": {}}, [], live=False)
    chk("nguồn ngoài sources_expected ⇒ KHÔNG ÁP DỤNG", st == ST_NA, st)

    try:
        cfg = load_cfg()
        chk("config/data_access.json đọc được", bool(cfg["sources"]))
        code = next((c for c in project_codes(active_only=True)), None)
        if code:
            a, b = render_md(code), render_md(code)
            chk("thẻ chữ sinh hai lần giống hệt (tất định)", a == b)
            chk("thẻ chữ không chứa chuỗi dài giống token", not re.search(r"[A-Za-z0-9_\-]{60,}", a))
    except AccessError as exc:
        chk("config/data_access.json đọc được", False, str(exc))
    return 0 if ok else 1


# --------------------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Thẻ truy cập dữ liệu theo sản phẩm (chìa, ID, lệnh, bẫy)")
    add_product_args(ap)
    ap.add_argument("--source", help="chỉ một nguồn (khoá trong config/data_access.json → sources), kèm đủ bẫy + danh sách tài khoản")
    ap.add_argument("--full", action="store_true", help="mọi nguồn kèm bẫy + ghi chú sản phẩm")
    ap.add_argument("--write", action="store_true", help="sinh thẻ chữ products/<MÃ>/product-info/data-access.md")
    ap.add_argument("--check", action="store_true", help="cổng: khai báo ↔ chìa ↔ thẻ chữ (exit 1 nếu có lỗi chắc chắn)")
    ap.add_argument("--json", action="store_true", help="máy đọc")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    try:
        cfg = load_cfg()
        if args.check:
            res = run_check(args.products or args.product or "active")
            if args.json:
                print(json.dumps(res, ensure_ascii=False))
            else:
                for m in res["block"]:
                    print("CHẶN  " + m)
                for m in res["warn"]:
                    print("NHẮC  " + m)
                print(f"[data-access] {len(res['products'])} sản phẩm · {len(res['block'])} lỗi chắc chắn · {len(res['warn'])} nhắc")
            return 1 if res["block"] else 0

        spec = args.products or args.product
        codes_list = product_codes(spec)
        if args.source and args.source not in cfg["sources"]:
            valid = ", ".join(k for k in cfg["sources"] if not k.startswith("_"))
            print(f"[data-access] Nguồn '{args.source}' chưa khai. Hợp lệ: {valid}", file=sys.stderr)
            return 2

        if args.write:
            for code in codes_list:
                print(f"[data-access] đã ghi {write_card(code).relative_to(repo_root()).as_posix()}")
            return 0

        cards = [build_card(code, live=True, only=args.source) for code in codes_list]
        if args.json:
            slim = [{"code": c["code"], "name": c["name"], "active": c["active"],
                     "cells": [{k: v for k, v in cell.items() if k != "cred"} | {"cred": {
                         "files": cell["cred"]["files"], "facts": cell["cred"]["facts"],
                         "problems": cell["cred"]["problems"]}} for cell in c["cells"]]} for c in cards]
            print(json.dumps(slim, ensure_ascii=False, indent=1))
        elif len(cards) > 1 and not args.full and not args.source:
            print(render_matrix(cards, cfg))
        else:
            print("\n\n".join(render_text(c, args.full, args.source) for c in cards))
        return 0
    except (AccessError, ProductError, RegistryError) as exc:
        print(f"[data-access] {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
