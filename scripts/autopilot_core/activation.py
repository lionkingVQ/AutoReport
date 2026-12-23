"""activation — mã băm kích hoạt (network-agnostic, không import gì riêng engine).

    control   = sha256 nội dung file điều khiển của sản phẩm
    policy    = sha256 nội dung policy chung (+ policy_extra)
    engine    = sha256 ghép (đường dẫn tương đối, sha256 nội dung) của mọi file mã engine, theo thứ tự đường dẫn
    approvers = sha256 người duyệt — MỚI: `approvers_lock()` (bậc hiệu lực + super_approvers, KHÔNG email, KHÔNG
                always_cc); cách cũ: sha256 file danh sách người duyệt trên máy (None / không có → "missing")
Nội dung chuẩn hoá xuống dòng (CRLF → LF) để bản checkout Windows/Mac cho cùng mã băm.

KHOÁ ↔ KIỂM TOÁN (D5 · R6 — người dùng pull code/policy mới là chạy bản mới ngay, không rơi về SHADOW chờ KICHHOAT):
- LOCK_KEYS  = ("control", "approvers"): mã KHOÁ kích hoạt. Lệch so với dòng ACTIVATE mới nhất → hết kích hoạt
  (SHADOW tới KICHHOAT). Đổi KPI/ngân sách/ô/camp hay đổi NGƯỜI có quyền duyệt vẫn cần người xác nhận.
- AUDIT_KEYS = ("policy", "engine"): mã KIỂM TOÁN. Vẫn tính + ghi sổ, nhưng KHÔNG thuộc khoá → code/policy mới áp
  ngay lượt kế. Engine dùng `audit_drift()` để ghi ENGINE_UPDATE / POLICY_UPDATE và chạy tự kiểm (SELFCHECK).

API CŨ GIỮ NGUYÊN cho tới khi engine chuyển: `HASH_KEYS`, `compute_hashes()` (không truyền approvers_lock → mã file như
cũ), `is_activated()` (mặc định so ĐỦ 4 mã), `activation_diff()`.
API MỚI (engine chuyển sang):
- `approvers_lock(tiers, super_approvers, *, limits=None)` → mã người duyệt cho khoá (truyền vào
  `compute_hashes(..., approvers_lock=…)`).
- `authority_limits(raw_directory)` → phần QUYỀN (bậc/sản phẩm) của danh bạ cục bộ, đã bỏ mọi email — `limits=`.
- `is_lock_activated(state, hashes)` = is_activated chỉ trên LOCK_KEYS (ASA).
- `lock_mismatch(recorded, current, keys=…)` / `lock_matches(...)` — so khoá thuần (UAC dùng tên `*_sha`:
  UAC_LOCK_KEYS / UAC_AUDIT_KEYS).
- `audit_drift(recorded, current, keys=…)` → {khoá kiểm toán: (cũ, mới)} đã đổi.
- `lock_diff(old, new, ...)` → chữ đọc được tách phần KHOÁ (cần KICHHOAT) và phần THÔNG TIN (áp ngay).

    python scripts/autopilot_core/activation.py --selftest
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

HASH_KEYS = ("control", "policy", "engine", "approvers")
LOCK_KEYS = ("control", "approvers")
AUDIT_KEYS = ("policy", "engine")
# Cùng ý nghĩa, tên khoá của UAC (uac_autopilot.config._HASH_KEYS = control_sha, policy_sha, engine_sha, approvers_sha)
UAC_LOCK_KEYS = ("control_sha", "approvers_sha")
UAC_AUDIT_KEYS = ("policy_sha", "engine_sha")
MISSING = "missing"
APPROVERS_LOCK_SCHEMA = "approvers-lock/v1"
# Khoá của một mục danh bạ cục bộ là ĐỊA CHỈ (không phải quyền) → bỏ khỏi mã khoá (đổi email ≠ đổi người duyệt)
_EMAIL_KEYS = frozenset({"email", "emails", "address", "addresses", "mail", "mails", "from", "aliases"})
# Chỉ những khoá QUYỀN này của một mục danh bạ vào mã khoá (MAIL-ACTIVATION-5): tên hiển thị / ghi chú / khoá lạ khác
# không đổi ai được duyệt → không được làm lệch khoá.
AUTHORITY_KEYS = ("tier", "max_tier", "products")
# Dấu riêng engine đặt khi danh bạ cục bộ KHÔNG đọc được (ASA _approvers_limits) — luôn giữ trong mã (fail-closed).
UNREADABLE_DIRECTORY_KEY = "unreadable-directory"
_LABELS = {
    "control": "file điều khiển của sản phẩm (KPI, ngân sách, phạm vi)",
    "policy": "policy chung",
    "engine": "mã nguồn bộ máy",
    "approvers": "danh sách người duyệt",
}


def _label(k: str) -> str:
    return _LABELS.get(k) or _LABELS.get(str(k).removesuffix("_sha")) or str(k)


def _content(p: Path) -> bytes:
    return Path(p).read_bytes().replace(b"\r\n", b"\n")


def file_hash(p: Path) -> str:
    return hashlib.sha256(_content(p)).hexdigest()


def engine_hash(engine_paths: list[Path], *, root: Optional[Path] = None) -> str:
    paths = [Path(p).resolve() for p in engine_paths]
    if not paths:
        raise ValueError("engine_paths rỗng — không băm được mã engine")
    base = Path(root).resolve() if root else Path(os.path.commonpath([str(p.parent) for p in paths]))
    items = sorted((p.relative_to(base).as_posix(), p) for p in paths)
    h = hashlib.sha256()
    for rel, p in items:
        h.update(rel.encode("utf-8") + b"\0" + hashlib.sha256(_content(p)).hexdigest().encode() + b"\n")
    return h.hexdigest()


def _canon(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _handles(v: Any, where: str) -> list[str]:
    vals = [v] if isinstance(v, str) else ([] if v is None else v)
    if not isinstance(vals, (list, tuple)):
        raise ValueError(f"{where}: phải là danh sách handle")
    out: set[str] = set()
    for x in vals:
        if not isinstance(x, str):
            raise ValueError(f"{where}: handle phải là chuỗi ({x!r})")
        if x.strip():
            out.add(x.strip())
    return sorted(out)


def _norm_tiers(tiers: Any) -> dict[str, list[str]]:
    if tiers is None:
        return {}
    if not isinstance(tiers, Mapping):
        raise ValueError("bậc người duyệt phải là object {bậc: [handle]}")
    out: dict[str, list[str]] = {}
    for k, v in tiers.items():
        if str(k).startswith("_"):
            continue
        hs = _handles(v, f"bậc {k}")
        if hs:                                   # bậc rỗng ≡ không khai (mã ổn định)
            out[str(k)] = hs
    return out


def _strip_emails(v: Any) -> Any:
    if isinstance(v, Mapping):
        return {str(k): _strip_emails(x) for k, x in v.items()
                if not str(k).startswith("_") and str(k).lower() not in _EMAIL_KEYS}
    if isinstance(v, (list, tuple)):
        vals = [_strip_emails(x) for x in v]
        return sorted(vals, key=_canon) if all(isinstance(x, (str, int, float)) for x in vals) else vals
    return v


def _authority_entry(e: Any) -> dict[str, Any]:
    if not isinstance(e, Mapping):
        return {}
    out: dict[str, Any] = {}
    for k in AUTHORITY_KEYS:
        if k not in e:
            continue
        v = e[k]
        if k == "products":
            vals = [v] if isinstance(v, str) else (list(v) if isinstance(v, (list, tuple)) else [v])
            out[k] = sorted({str(x).strip().upper() for x in vals if str(x).strip()})
        else:
            out[k] = _strip_emails(v)
    return out


def authority_limits(raw_directory: Any) -> dict[str, Any]:
    """Phần QUYỀN của danh bạ người duyệt cục bộ (.secrets/<engine>/approvers.json): {handle: {tier/max_tier,
    products}} — CHỈ các khoá AUTHORITY_KEYS (bỏ email/địa chỉ, tên hiển thị, ghi chú, khoá '_…'); products chuẩn hoá
    chữ HOA + sắp xếp. Nhận cả file đầy đủ ({"approvers": {...}}) lẫn bảng handle. Dấu UNREADABLE_DIRECTORY_KEY (danh bạ
    không đọc được) giữ nguyên. Không phải object → {} (bộ kiểm danh bạ của engine báo lỗi)."""
    if not isinstance(raw_directory, Mapping):
        return {}
    table = raw_directory.get("approvers") if isinstance(raw_directory.get("approvers"), Mapping) else raw_directory
    out: dict[str, Any] = {}
    for h, e in table.items():
        if str(h).startswith("_") or str(h) in ("allowed_domains",):
            continue
        if str(h) == UNREADABLE_DIRECTORY_KEY:
            out[str(h)] = _strip_emails(e) if isinstance(e, Mapping) else {"value": str(e)}
            continue
        out[str(h)] = _authority_entry(e)
    return out


def scoped_limits(limits: Optional[Mapping[str, Any]], tiers: Any, super_approvers: Iterable[str] = (), *,
                  product: Optional[str] = None) -> dict[str, Any]:
    """Phần QUYỀN chỉ của những người DUYỆT ĐƯỢC sản phẩm này (MAIL-ACTIVATION-5): handle có trong bậc hiệu lực của
    control (tiers) hoặc super_approvers, VÀ (khi biết `product`) products ∋ mã sản phẩm hoặc 'ALL'. Người chỉ có quyền
    sản phẩm khác / không có trong bậc hiệu lực không đổi ai được duyệt sản phẩm này → không vào mã khoá. Dấu
    UNREADABLE_DIRECTORY_KEY luôn giữ (fail-closed)."""
    if not limits:
        return {}
    if not isinstance(limits, Mapping):
        raise ValueError("limits phải là object {handle: {...}}")
    lim = authority_limits(dict(limits))
    keep = {h for hs in _norm_tiers(tiers).values() for h in hs} | set(_handles(list(super_approvers or []),
                                                                             "super_approvers"))
    code = str(product or "").strip().upper()
    out: dict[str, Any] = {}
    for h, e in lim.items():
        if h == UNREADABLE_DIRECTORY_KEY:
            out[h] = e
            continue
        if h not in keep:
            continue
        if code:
            prods = set((e or {}).get("products") or []) if isinstance(e, Mapping) else set()
            if not ({"ALL", code} & prods):
                continue
        out[h] = e
    return out


def approvers_lock(tiers: Any, super_approvers: Optional[Iterable[str]] = (), *,
                   limits: Optional[Mapping[str, Any]] = None, product: Optional[str] = None) -> str:
    """Mã KHOÁ người duyệt (D5): sha256 của {bậc người duyệt HIỆU LỰC, super_approvers[, giới hạn quyền theo người]}.

    - `tiers`: bậc hiệu lực của engine (UAC approver_tiers {T1,T2,T3} đã merge_uac_tiers; ASA approvers {leader, owner}
      đã merge_asa_approvers). Khoá '_…' bỏ; chuỗi đơn = một handle; thứ tự / trùng / bậc rỗng không đổi mã.
    - `super_approvers`: approval_people.super_approvers (người duyệt toàn cục) — đổi người = đổi mã = KICHHOAT.
    - `limits` (tuỳ chọn): QUYỀN theo người lấy từ danh bạ cục bộ (authority_limits — max_tier/tier/products), đã bỏ
      email. Engine nào để danh bạ cục bộ quyết bậc thì NÊN truyền (đổi bậc trong danh bạ = đổi người duyệt). Chỉ phần
      của người DUYỆT ĐƯỢC sản phẩm này vào mã (scoped_limits: có trong tiers/super_approvers; `product` → products ∋
      mã hoặc ALL) — thêm/sửa người duyệt của sản phẩm KHÁC không làm lệch khoá sản phẩm này (MAIL-ACTIVATION-5).
    KHÔNG gồm: email trong danh bạ (config/autopilot_people.json hay danh bạ cục bộ), always_cc, danh tính máy.
    Dữ liệu sai kiểu → ValueError (không bao giờ băm khối hỏng như khối tốt)."""
    body: dict[str, Any] = {"schema": APPROVERS_LOCK_SCHEMA, "tiers": _norm_tiers(tiers),
                            "super_approvers": _handles(list(super_approvers or []), "super_approvers")}
    scoped = scoped_limits(limits, tiers, list(super_approvers or []), product=product)
    if scoped:
        body["limits"] = scoped
    return hashlib.sha256(_canon(body).encode("utf-8")).hexdigest()


def compute_hashes(*, control_path: Path, policy_path: Path, engine_paths: list[Path],
                   approvers_path: Optional[Path], engine_root: Optional[Path] = None,
                   policy_extra: Optional[dict] = None, approvers_lock: Optional[str] = None) -> dict[str, str]:
    """File control / policy / engine thiếu → FileNotFoundError (bên gọi đổi thành lỗi cấu hình).

    `policy_extra`: phần policy HIỆU LỰC nằm ngoài file policy — ghép vào mã policy (mã KIỂM TOÁN: không còn thuộc
    khoá khi engine dùng LOCK_KEYS; KHÔNG đưa danh tính máy vào đây — D3). None → mã policy = mã file như cũ.
    `approvers_lock`: mã người duyệt đã tính bằng approvers_lock() — có thì THAY mã file approvers_path (API mới, mã
    không phụ thuộc email/danh bạ trên máy); None → cách cũ (mã file trên máy hoặc "missing")."""
    if approvers_lock is not None:
        if not (isinstance(approvers_lock, str) and len(approvers_lock) == 64):
            raise ValueError("approvers_lock phải là sha256 hex do approvers_lock() tính")
        approvers = approvers_lock
    else:
        approvers = MISSING
        if approvers_path is not None and Path(approvers_path).is_file():
            approvers = file_hash(Path(approvers_path))
    policy = file_hash(Path(policy_path))
    if policy_extra is not None:
        policy = hashlib.sha256((policy + "\n" + _canon(policy_extra)).encode("utf-8")).hexdigest()
    return {"control": file_hash(Path(control_path)), "policy": policy,
            "engine": engine_hash(engine_paths, root=engine_root), "approvers": approvers}


def lock_hashes(hashes: Optional[Mapping[str, Any]], keys: Iterable[str] = LOCK_KEYS) -> dict[str, Any]:
    """Chỉ phần KHOÁ của bộ mã (để đưa vào phạm vi mã KICHHOAT / so khớp)."""
    h = dict(hashes or {})
    return {k: h.get(k) for k in keys}


def lock_mismatch(recorded: Optional[Mapping[str, Any]], current: Optional[Mapping[str, Any]],
                  keys: Iterable[str] = LOCK_KEYS) -> list[str]:
    """Các khoá KHOÁ lệch (hoặc thiếu ở một bên) giữa mã đã ghi lúc kích hoạt và mã hiện tại. [] = khớp."""
    rec, cur = dict(recorded or {}), dict(current or {})
    return [k for k in keys if not cur.get(k) or not rec.get(k) or cur.get(k) != rec.get(k)]


def lock_matches(recorded: Optional[Mapping[str, Any]], current: Optional[Mapping[str, Any]],
                 keys: Iterable[str] = LOCK_KEYS) -> bool:
    return bool(recorded) and bool(current) and not lock_mismatch(recorded, current, keys)


def audit_drift(recorded: Optional[Mapping[str, Any]], current: Optional[Mapping[str, Any]],
                keys: Iterable[str] = AUDIT_KEYS) -> dict[str, tuple[Any, Any]]:
    """{khoá kiểm toán: (cũ, mới)} đã đổi so với bản ghi (lần kích hoạt / SELFCHECK_OK gần nhất) — để engine ghi
    ENGINE_UPDATE / POLICY_UPDATE. Không quyết trạng thái kích hoạt. Chưa có bản ghi → {} (chưa có gì để so)."""
    if not recorded:
        return {}
    rec, cur = dict(recorded), dict(current or {})
    return {k: (rec.get(k), cur.get(k)) for k in keys if rec.get(k) != cur.get(k)}


def latest_activation(state: Any) -> Optional[dict]:
    acts = list(getattr(state, "activations", None) or [])
    return acts[-1] if acts else None


def is_activated(state: Any, hashes: dict, *, keys: Iterable[str] = HASH_KEYS) -> bool:
    """Dòng ACTIVATE mới nhất khớp `keys` và không có KILL nào sau nó. Mặc định ĐỦ 4 mã (API cũ); engine đã chuyển
    sang khoá hẹp gọi is_lock_activated()."""
    if state is None or not isinstance(hashes, dict):
        return False
    act = latest_activation(state)
    if not act:
        return False
    if lock_mismatch(act.get("hashes") or {}, hashes, keys):
        return False
    act_seq = act.get("seq") or 0
    for k in getattr(state, "kills", None) or []:
        if k.get("event") == "KILL" and (k.get("seq") or 0) > act_seq:
            return False
    return True


def is_lock_activated(state: Any, hashes: dict) -> bool:
    """D5: kích hoạt chỉ xét mã KHOÁ (control + approvers). Đổi engine/policy KHÔNG làm hết kích hoạt."""
    return is_activated(state, hashes, keys=LOCK_KEYS)


# ============================================================================================ tự kích hoạt (máy giữ khoá)
# Owner decision 16/11/2026: "cho phép người khác tự động kích hoạt không cần email, không cần qua tôi — tôi đã phân quyền write
# rồi; rule chống chạy trùng nhiều thiết bị giữ nguyên". Quyền ghi thật = CHÌA ghi nằm trên máy + khoá sản phẩm (GG|ASA,
# MÃ) trên nhánh autopilot-claims. Bật cờ `activation.auto_by_holder` trong policy → CHÍNH máy giữ khoá (đã có chìa ghi
# dùng được) tự ghi dòng kích hoạt cho bộ mã KHOÁ hiện hành, không chờ thư KICHHOAT.
# KHÔNG đổi: khoá sản phẩm / chống chạy trùng nhiều máy · trần cứng của writer · KILL (chỉ TIEPTUC gỡ) · worktree sạch ·
# product_core + múi giờ phải dùng được · mọi cổng toàn vẹn · sổ chỉ ghi thêm, dòng kích hoạt vẫn mang đủ 4 mã.
AUTO_SOURCE = "holder_auto"
AUTO_HANDLE = "holder-auto"
AUTO_ACTOR = f"system:{AUTO_HANDLE}"


def auto_by_holder(block: Any) -> bool:
    """Khối `activation` của policy có khai `auto_by_holder: true` (đúng kiểu bool)? Thiếu / sai kiểu / khối hỏng →
    False (lùi về đường thư KICHHOAT — fail-closed)."""
    return isinstance(block, Mapping) and block.get("auto_by_holder") is True


def auto_gate(*, holds_claim: bool, write_ok: bool, killed: bool, needs: bool,
              blockers: Iterable[str] = ()) -> str:
    """Lý do KHÔNG được tự kích hoạt ('' = được). Mọi điều kiện đều phải đúng: cần kích hoạt (chưa / lệch mã khoá), máy
    GIỮ KHOÁ sản phẩm còn hạn, năng lực ghi WRITE_OK (có chìa ghi dùng được), sản phẩm không đang DỪNG, và engine không
    báo vướng (worktree sửa dở, thiếu product_core / múi giờ / khoá HMAC…)."""
    if not needs:
        return "đã kích hoạt cho bộ mã khoá hiện hành — không cần"
    if not holds_claim:
        return "máy này không giữ khoá sản phẩm (hoặc chạy thử) — không tự kích hoạt"
    if not write_ok:
        return "máy chưa có chìa ghi dùng được (năng lực ghi khác WRITE_OK) — không tự kích hoạt"
    if killed:
        return "sản phẩm đang DỪNG — tự kích hoạt không gỡ dừng (chỉ TIEPTUC gỡ được)"
    bl = [str(b) for b in (blockers or []) if str(b).strip()]
    if bl:
        return "; ".join(bl)
    return ""


def activation_diff(old: Optional[dict], new: Optional[dict]) -> str:
    """Chữ đọc được: thành phần nào đổi so với lần kích hoạt trước (API cũ — đủ 4 mã, không tách khoá/thông tin)."""
    if not old:
        return "chưa kích hoạt lần nào"
    new = new or {}
    changed = []
    for k in HASH_KEYS:
        a, b = old.get(k), new.get(k)
        if a != b:
            changed.append(f"{_LABELS[k]}: {str(a or MISSING)[:12]} → {str(b or MISSING)[:12]}")
    for k in sorted(set(old) | set(new)):
        if k not in HASH_KEYS and old.get(k) != new.get(k):
            changed.append(f"{k}: {str(old.get(k))[:12]} → {str(new.get(k))[:12]}")
    return "không đổi" if not changed else "đã đổi — " + "; ".join(changed)


def lock_diff(old: Optional[Mapping[str, Any]], new: Optional[Mapping[str, Any]], *,
              lock_keys: Iterable[str] = LOCK_KEYS, audit_keys: Iterable[str] = AUDIT_KEYS) -> str:
    """Chữ cho thư 1/2 KICHHOAT / preflight: phần KHOÁ đổi (cần KICHHOAT) tách khỏi phần THÔNG TIN (đã áp ngay)."""
    if not old:
        return "chưa kích hoạt lần nào"
    o, n = dict(old), dict(new or {})

    def _fmt(k: str) -> str:
        return f"{_label(k)}: {str(o.get(k) or MISSING)[:12]} → {str(n.get(k) or MISSING)[:12]}"
    lk = [k for k in lock_keys if o.get(k) != n.get(k)]
    ak = [k for k in audit_keys if o.get(k) != n.get(k)]
    parts = []
    parts.append(("KHOÁ đã đổi (cần KICHHOAT) — " + "; ".join(_fmt(k) for k in lk)) if lk
                 else "khoá không đổi (control + người duyệt)")
    if ak:
        parts.append("thông tin (đã áp ngay, không cần KICHHOAT) — " + "; ".join(_fmt(k) for k in ak))
    return " · ".join(parts)


# ============================================================================================ selftest
def selftest() -> int:
    import tempfile
    from types import SimpleNamespace

    ok, bad = 0, []

    def chk(label: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail else ""))

    chk("LOCK_KEYS ∪ AUDIT_KEYS = HASH_KEYS, không giao nhau",
        set(LOCK_KEYS) | set(AUDIT_KEYS) == set(HASH_KEYS) and not set(LOCK_KEYS) & set(AUDIT_KEYS))
    chk("UAC_*_KEYS cùng nghĩa (tên *_sha)", [k.removesuffix("_sha") for k in UAC_LOCK_KEYS] == list(LOCK_KEYS)
        and [k.removesuffix("_sha") for k in UAC_AUDIT_KEYS] == list(AUDIT_KEYS))

    # ---- approvers_lock
    t1 = {"T1": ["ZzA"], "T2": [], "T3": ["ZzOwner", "ZzBoss"], "_note": "x"}
    t1b = {"T3": ["ZzBoss", "ZzOwner", "ZzBoss"], "T1": "ZzA", "_note": "khác"}
    base = approvers_lock(t1, ["ZzBoss"])
    chk("approvers_lock: sha256 hex", isinstance(base, str) and len(base) == 64)
    chk("approvers_lock: thứ tự / trùng / chuỗi đơn / bậc rỗng / khoá _ không đổi mã",
        approvers_lock(t1b, ["ZzBoss", "ZzBoss"]) == base)
    chk("approvers_lock: thêm người vào bậc → đổi mã", approvers_lock({**t1, "T1": ["ZzA", "ZzB"]}, ["ZzBoss"]) != base)
    chk("approvers_lock: chuyển người sang bậc khác → đổi mã",
        approvers_lock({"T2": ["ZzA"], "T3": ["ZzOwner", "ZzBoss"]}, ["ZzBoss"]) != base)
    chk("approvers_lock: đổi super_approvers → đổi mã", approvers_lock(t1, ["ZzBoss", "ZzNew"]) != base
        and approvers_lock(t1, []) != base)
    raw_dir = {"allowed_domains": ["example.test"], "_doc": "x",
               "approvers": {"ZzA": {"emails": ["a@example.test"], "max_tier": "T1", "products": ["ZZ"]},
                             "ZzOwner": {"emails": ["o@example.test"], "max_tier": "T3", "products": ["ALL"]}}}
    lim = authority_limits(raw_dir)
    chk("authority_limits: bỏ email + allowed_domains + _doc, giữ bậc/sản phẩm",
        lim == {"ZzA": {"max_tier": "T1", "products": ["ZZ"]}, "ZzOwner": {"max_tier": "T3", "products": ["ALL"]}},
        str(lim))
    # ---- MAIL-ACTIVATION-5: mã khoá chỉ theo người DUYỆT ĐƯỢC sản phẩm này
    tzz = {"T1": ["ZzLead"], "T3": ["ZzBoss"]}
    d_zz = {"approvers": {"ZzLead": {"emails": ["l@example.test"], "max_tier": "T1", "products": ["ZZ"]},
                          "ZzBoss": {"emails": ["b@example.test"], "max_tier": "T3", "products": ["ALL"]}}}
    k_zz = approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_zz), product="ZZ")
    d_other = json.loads(json.dumps(d_zz))
    d_other["approvers"]["ZzOther"] = {"emails": ["o@example.test"], "max_tier": "T2", "products": ["YY"]}
    chk("MAIL-ACT-5: thêm người duyệt CHỈ của sản phẩm khác (không trong bậc ZZ) → mã khoá ZZ KHÔNG đổi",
        approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_other), product="ZZ") == k_zz
        and approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_other)) ==
        approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_zz)))
    d_name = json.loads(json.dumps(d_zz))
    d_name["approvers"]["ZzLead"]["name"] = "Tên hiển thị mới"
    d_name["approvers"]["ZzLead"]["note"] = "ghi chú"
    chk("MAIL-ACT-5: đổi tên hiển thị / khoá không phải quyền → mã KHÔNG đổi",
        approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_name), product="ZZ") == k_zz)
    d_scope = json.loads(json.dumps(d_zz))
    d_scope["approvers"]["ZzLead"]["products"] = ["YY"]
    chk("MAIL-ACT-5: người trong bậc ZZ nhưng products ∌ ZZ (không duyệt được) → khác mã (mất quyền = đổi người)",
        approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_scope), product="ZZ") != k_zz)
    d_tier = json.loads(json.dumps(d_zz))
    d_tier["approvers"]["ZzLead"]["max_tier"] = "T2"
    chk("MAIL-ACT-5: đổi BẬC của người duyệt ZZ → đổi mã",
        approvers_lock(tzz, ["ZzBoss"], limits=authority_limits(d_tier), product="ZZ") != k_zz)
    chk("MAIL-ACT-5: products chữ thường / thứ tự khác → cùng mã",
        approvers_lock(tzz, ["ZzBoss"], limits={"ZzLead": {"max_tier": "T1", "products": ["zz"]},
                                                "ZzBoss": {"max_tier": "T3", "products": ["all"]}}, product="zz")
        == k_zz)
    unread = {"unreadable-directory": {"sha256": "ab" * 32}}
    chk("MAIL-ACT-5: dấu danh bạ KHÔNG đọc được luôn vào mã (fail-closed)",
        approvers_lock(tzz, ["ZzBoss"], limits=unread, product="ZZ") != approvers_lock(tzz, ["ZzBoss"], product="ZZ"))
    raw_dir2 = json.loads(json.dumps(raw_dir))
    raw_dir2["approvers"]["ZzA"]["emails"] = ["a.moi@example.test", "a2@example.test"]
    chk("approvers_lock(limits): đổi EMAIL trong danh bạ → KHÔNG đổi mã",
        approvers_lock(t1, ["ZzBoss"], limits=authority_limits(raw_dir2))
        == approvers_lock(t1, ["ZzBoss"], limits=lim))
    raw_dir3 = json.loads(json.dumps(raw_dir))
    raw_dir3["approvers"]["ZzA"]["max_tier"] = "T3"
    chk("approvers_lock(limits): đổi BẬC trong danh bạ cục bộ → đổi mã",
        approvers_lock(t1, ["ZzBoss"], limits=authority_limits(raw_dir3))
        != approvers_lock(t1, ["ZzBoss"], limits=lim))
    chk("approvers_lock: limits rỗng/None ≡ không truyền", approvers_lock(t1, ["ZzBoss"], limits={}) == base
        and approvers_lock(t1, ["ZzBoss"], limits=None) == base)
    chk("approvers_lock: không có tham số always_cc / danh bạ email (D5)",
        "always_cc" not in approvers_lock.__code__.co_varnames and "directory" not in approvers_lock.__code__.co_varnames)
    for badt, why in ((["T1"], "bậc không phải object"), ({"T1": 3}, "bậc không phải danh sách"),
                      ({"T1": [None]}, "handle None")):
        try:
            approvers_lock(badt, [])
            chk(f"approvers_lock từ chối ({why})", False)
        except ValueError:
            chk(f"approvers_lock từ chối ({why})", True)
    chk("approvers_lock: ASA {leader, owner} chạy cùng hàm",
        len(approvers_lock({"leader": ["ZzL"], "owner": ["ZzO", "ZzBoss"]}, ["ZzBoss"])) == 64)

    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        ctl, pol, e1, e2, appr = d / "c.json", d / "p.json", d / "e1.py", d / "e2.py", d / "approvers.json"
        ctl.write_text('{"k": 1}\n', encoding="utf-8")
        pol.write_text('{"a": 1}\n', encoding="utf-8")
        e1.write_text("x = 1\n", encoding="utf-8")
        e2.write_text("y = 2\n", encoding="utf-8")
        appr.write_text(json.dumps(raw_dir), encoding="utf-8")
        kw = dict(control_path=ctl, policy_path=pol, engine_paths=[e1, e2], approvers_path=appr)
        old = compute_hashes(**kw)
        chk("compute_hashes API cũ: approvers = mã file trên máy (không đổi hành vi)",
            old["approvers"] == file_hash(appr) and set(old) == set(HASH_KEYS))
        lk = approvers_lock(t1, ["ZzBoss"])
        new = compute_hashes(**kw, approvers_lock=lk)
        chk("compute_hashes(approvers_lock=…) → approvers = mã khoá, 3 mã còn lại như cũ",
            new["approvers"] == lk and all(new[k] == old[k] for k in ("control", "policy", "engine")))
        try:
            compute_hashes(**kw, approvers_lock="ngắn")
            chk("compute_hashes: approvers_lock sai dạng → ValueError", False)
        except ValueError:
            chk("compute_hashes: approvers_lock sai dạng → ValueError", True)
        chk("compute_hashes: policy_extra vẫn ghép vào mã policy (kiểm toán)",
            compute_hashes(**kw, policy_extra={"x": 1})["policy"] != old["policy"])

        st = SimpleNamespace(activations=[{"seq": 5, "hashes": dict(new)}], kills=[])
        e1.write_text("x = 2  # code mới\n", encoding="utf-8")
        pol.write_text('{"a": 2}\n', encoding="utf-8")
        cur = compute_hashes(**kw, approvers_lock=lk)
        chk("R6: đổi code + policy → is_lock_activated VẪN đúng", is_lock_activated(st, cur))
        chk("API cũ is_activated (đủ 4 mã) vẫn chạy: đổi code → False", not is_activated(st, cur))
        drift = audit_drift(new, cur)
        chk("audit_drift: nêu đúng engine + policy (cũ, mới)",
            set(drift) == {"engine", "policy"} and drift["engine"] == (new["engine"], cur["engine"]), str(drift))
        chk("audit_drift: chưa có bản ghi → {} ; không đổi → {}", audit_drift(None, cur) == {}
            and audit_drift(cur, dict(cur)) == {})
        ctl.write_text('{"k": 2}\n', encoding="utf-8")
        cur2 = compute_hashes(**kw, approvers_lock=lk)
        chk("đổi control → hết kích hoạt (lock)", not is_lock_activated(st, cur2)
            and lock_mismatch(new, cur2) == ["control"])
        cur3 = compute_hashes(**kw, approvers_lock=approvers_lock(t1, ["ZzBoss", "ZzNew"]))
        ctl.write_text('{"k": 1}\n', encoding="utf-8")
        chk("đổi super_approvers → hết kích hoạt (lock: approvers)", "approvers" in lock_mismatch(new, cur3))
        st_k = SimpleNamespace(activations=[{"seq": 5, "hashes": dict(new)}], kills=[{"event": "KILL", "seq": 9}])
        chk("KILL sau ACTIVATE → hết kích hoạt (KILL thắng, cả khoá hẹp)", not is_lock_activated(st_k, cur))
        chk("chưa có ACTIVATE / state None → False", not is_lock_activated(SimpleNamespace(activations=[]), cur)
            and not is_lock_activated(None, cur))
        chk("lock_mismatch: thiếu mã ở một bên = lệch", lock_mismatch({"control": "a"}, {"control": "a"}) == ["approvers"])
        chk("lock_matches / tên UAC *_sha",
            lock_matches({"control_sha": "a", "approvers_sha": "b", "engine_sha": "x"},
                         {"control_sha": "a", "approvers_sha": "b", "engine_sha": "y"}, UAC_LOCK_KEYS)
            and not lock_matches({}, {"control_sha": "a"}, UAC_LOCK_KEYS)
            and audit_drift({"engine_sha": "x", "policy_sha": "p"}, {"engine_sha": "y", "policy_sha": "p"},
                            UAC_AUDIT_KEYS) == {"engine_sha": ("x", "y")})
        chk("lock_hashes: chỉ control + approvers", set(lock_hashes(cur)) == set(LOCK_KEYS))
        txt = lock_diff(new, cur)
        chk("lock_diff: chỉ code/policy đổi → 'khoá không đổi' + phần thông tin",
            "khoá không đổi" in txt and "mã nguồn bộ máy" in txt and "không cần KICHHOAT" in txt, txt)
        txt2 = lock_diff(new, cur3, lock_keys=LOCK_KEYS)
        chk("lock_diff: người duyệt đổi → 'KHOÁ đã đổi'", "KHOÁ đã đổi" in txt2 and "người duyệt" in txt2, txt2)
        chk("lock_diff: chưa kích hoạt", lock_diff(None, cur) == "chưa kích hoạt lần nào")
        chk("activation_diff (API cũ) giữ nguyên chữ", activation_diff(new, dict(new)) == "không đổi"
            and "chưa kích hoạt" in activation_diff(None, new))
    # ---- tự kích hoạt bởi máy giữ khoá (16/11/2026)
    chk("auto_by_holder: chỉ True khi khai đúng bool True",
        auto_by_holder({"auto_by_holder": True}) and not auto_by_holder({"auto_by_holder": False})
        and not auto_by_holder({"auto_by_holder": "true"}) and not auto_by_holder({"auto_by_holder": 1})
        and not auto_by_holder({}) and not auto_by_holder(None) and not auto_by_holder("x") and not auto_by_holder([]))
    okw = dict(holds_claim=True, write_ok=True, killed=False, needs=True)
    chk("auto_gate: đủ điều kiện → '' (được)", auto_gate(**okw) == "")
    chk("auto_gate: không cần kích hoạt → từ chối", "không cần" in auto_gate(**{**okw, "needs": False}))
    chk("auto_gate: không giữ khoá → từ chối (chống chạy trùng nhiều máy)",
        "không giữ khoá" in auto_gate(**{**okw, "holds_claim": False}))
    chk("auto_gate: chìa ghi chưa dùng được → từ chối", "chìa ghi" in auto_gate(**{**okw, "write_ok": False}))
    chk("auto_gate: đang DỪNG → từ chối (không gỡ dừng)", "DỪNG" in auto_gate(**{**okw, "killed": True}))
    chk("auto_gate: có vướng (worktree sửa dở…) → từ chối kèm lý do",
        "sửa dở" in auto_gate(**okw, blockers=["file đường ghi sửa dở", ""]))
    chk("auto_gate: khoá nhiều máy thắng mọi điều kiện khác (không giữ khoá + KILL + vướng → lý do giữ khoá trước)",
        "không giữ khoá" in auto_gate(holds_claim=False, write_ok=False, killed=True, needs=True, blockers=["x"]))
    chk("AUTO_ACTOR / AUTO_HANDLE nhất quán", AUTO_ACTOR == "system:" + AUTO_HANDLE and AUTO_SOURCE == "holder_auto")
    total = ok + len(bad)
    print(f"[autopilot_core.activation] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--selftest"]:
        return selftest()
    print("Dùng: python scripts/autopilot_core/activation.py --selftest")
    return 2


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
