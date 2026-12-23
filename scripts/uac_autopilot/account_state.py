"""account_state — bộ đếm CẤP TÀI KHOẢN quảng cáo dùng chung nhiều sản phẩm. Chủ: config-ledger.

Hợp đồng: contract.md §4.3. Vị trí: product.portfolio_dir("Audited", "uac-autopilot", "accounts") (giống
asa_bid_watch.py để trạng thái cấp tài khoản ở Portfolio). Một file JSONL/tháng, chỉ ghi thêm, chuỗi HMAC
khoá "account" (cùng cơ chế chuỗi với ledger: seq từ 1, GENESIS, HMAC(prev_hash + canonical_json(dòng bỏ hash))).
Khai script trong config/data_scopes.json → multi_product_scripts (xử lý nhiều sản phẩm trong một tiến trình).
Không giữ dữ liệu theo sản phẩm ngoài mã sản phẩm + action_id (không số chi, không KPI).

Dòng: {seq, ts, prev_hash, kind: "change"|"api_ops", customer_id?, product?, action_id?, n?, purpose?, day?, hash}.
- change  = một lần đổi đã áp (EXECUTED/ALREADY_APPLIED) lên tài khoản — đếm G16 (caps.per_account_day).
- api_ops = giữ chỗ n lượt API trong ngày `day` (theo global.schedule_tz) — G24.
Đọc không có khoá (counts_on, api_ops_left) chỉ kiểm hình thức chuỗi (seq, prev_hash); truyền `key=` để kiểm HMAC.
"""
from __future__ import annotations

import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Literal, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import ledger as L  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

FIELDS = ("seq", "ts", "prev_hash", "kind", "customer_id", "product", "action_id", "n", "purpose", "day", "hash")
_PURPOSES = ("normal", "safety")


def state_dir(ensure: bool = False) -> Path:
    import product
    return product.portfolio_dir("Audited", T.AUDIT_AREA, "accounts", ensure=ensure)


def _lines(key: Optional[bytes] = None) -> list[dict[str, Any]]:
    lines = L.read_dir(state_dir())
    if key is not None:
        ok, bad, why = L.verify_lines(lines, key)
    else:
        ok, bad, why = _shape_ok(lines)
    if not ok:
        raise T.LedgerError(f"Chuỗi bộ đếm tài khoản hỏng ở seq {bad}: {why}")
    return lines


def _shape_ok(lines: list[dict[str, Any]]) -> tuple[bool, Optional[int], str]:
    prev, expect = T.GENESIS_HASH, 1
    for ln in lines:
        if ln.get("seq") != expect:
            return False, expect, f"seq {ln.get('seq')!r} không liên tục"
        if ln.get("prev_hash") != prev:
            return False, expect, "prev_hash không nối"
        prev, expect = str(ln.get("hash") or ""), expect + 1
    return True, None, ""


def verify(key: bytes) -> tuple[bool, Optional[int], str]:
    """Kiểm HMAC toàn chuỗi bộ đếm tài khoản."""
    return L.verify_lines(L.read_dir(state_dir()), key)


def _zone(tz: str):
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(tz)
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Múi giờ `{tz}` không hợp lệ") from e


def _norm_acct(customer_id: str) -> str:
    cid = str(customer_id or "").replace("-", "").strip()
    if not T.CUSTOMER_ID_RE.match(cid):
        raise T.LedgerError(f"customer_id `{customer_id}` sai dạng 10 số")
    return cid


def record_change(customer_id: str, product: str, action_id: str, ts: datetime, *, key: bytes) -> None:
    """Ghi một lần đổi đã chạy (EXECUTED/ALREADY_APPLIED) lên tài khoản — đếm G16 10/tài khoản/ngày.
    Idempotent theo action_id: ghi lại cùng action_id (khôi phục WAL) không đếm hai lần."""
    cid = _norm_acct(customer_id)
    m = T.ACTION_ID_RE.match(str(action_id or ""))
    if not m:
        raise T.LedgerError(f"action_id `{action_id}` sai dạng")
    if m.group(1) != str(product):
        raise T.LedgerError(f"action_id {action_id} không thuộc sản phẩm {product}")
    entry = {"kind": "change", "customer_id": cid, "product": str(product), "action_id": str(action_id)}

    def fresh(lines: list[dict[str, Any]]) -> bool:
        return not any(ln.get("kind") == "change" and ln.get("action_id") == action_id for ln in lines)

    L.chain_append(state_dir(ensure=True), [entry], key=key, now=ts, guard=fresh, field_order=FIELDS,
                   what="bộ đếm tài khoản")


def counts_on(customer_ids: Iterable[str], day: date, *, tz: str, key: Optional[bytes] = None) -> dict[str, int]:
    """Số lần đổi theo tài khoản trong ngày (múi giờ tài khoản). Tài khoản không có lần đổi nào → 0."""
    z = _zone(tz)
    want = [_norm_acct(c) for c in customer_ids]
    out = {c: 0 for c in want}
    for ln in _lines(key):
        if ln.get("kind") != "change" or ln.get("customer_id") not in out:
            continue
        t = datetime.fromisoformat(str(ln["ts"]))
        t = t if t.tzinfo else t.replace(tzinfo=timezone.utc)
        if t.astimezone(z).date() == day:
            out[ln["customer_id"]] += 1
    return out


def _used(lines: list[dict[str, Any]], day: date) -> int:
    d = day.isoformat()
    return sum(int(ln.get("n") or 0) for ln in lines if ln.get("kind") == "api_ops" and ln.get("day") == d)


def _budget(policy: T.PolicyBundle) -> tuple[int, int]:
    g = policy.global_
    total, reserve = g.get("api_ops_daily_budget"), g.get("api_ops_reserved_safety")
    if not isinstance(total, int) or not isinstance(reserve, int) or isinstance(total, bool):
        raise T.ConfigError("global.api_ops_daily_budget / api_ops_reserved_safety chưa khai (số nguyên)")
    return total, reserve


def api_ops_left(day: date, policy: T.PolicyBundle, *, key: Optional[bytes] = None) -> int:
    """global.api_ops_daily_budget − đã dùng (mọi sản phẩm), không âm. Phần global.api_ops_reserved_safety nằm
    TRONG số này và chỉ dành cho phanh/hoàn/dừng (reserve_api_ops purpose='normal' không ăn vào được)."""
    total, _ = _budget(policy)
    return max(0, total - _used(_lines(key), day))


def reserve_api_ops(n: int, *, day: date, purpose: Literal["normal", "safety"], policy: T.PolicyBundle,
                    key: bytes) -> bool:
    """Giữ chỗ n lượt API; purpose='normal' không được ăn vào phần dành cho an toàn. False = hết quota (G24).
    Đếm + ghi trong cùng một khoá file (hai tiến trình không cùng lấy được lượt cuối)."""
    if not (isinstance(n, int) and not isinstance(n, bool) and n > 0):
        raise T.LedgerError("n phải là số nguyên > 0")
    if purpose not in _PURPOSES:
        raise T.LedgerError(f"purpose phải thuộc {_PURPOSES}")
    total, reserve = _budget(policy)
    floor = reserve if purpose == "normal" else 0

    def room(lines: list[dict[str, Any]]) -> bool:
        return total - _used(lines, day) - n >= floor

    wrote = L.chain_append(state_dir(ensure=True), [{"kind": "api_ops", "n": n, "purpose": purpose,
                                                     "day": day.isoformat()}],
                           key=key, now=datetime.now(timezone.utc), guard=room, field_order=FIELDS,
                           what="bộ đếm tài khoản")
    return bool(wrote)
