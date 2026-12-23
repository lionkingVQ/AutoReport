"""run — CLI điều phối ASA Autopilot (hợp đồng: model.MODULE_CONTRACTS). PRODUCT-AGNOSTIC.

    python scripts/asa_autopilot/run.py --product <MÃ> preflight
    python scripts/asa_autopilot/run.py --product <MÃ> pull [--dry-run]
    python scripts/asa_autopilot/run.py --product <MÃ> plan [--out plan.json]
    python scripts/asa_autopilot/run.py --product <MÃ> execute --fake [--ledger-dir <thư mục tạm>]
    python scripts/asa_autopilot/run.py --product <MÃ> report [--out <thư mục>]
    python scripts/asa_autopilot/run.py --product <MÃ> quality-weekly [--dry-run] [--out <thư mục>] [--force]
    python scripts/asa_autopilot/run.py --product <MÃ> {watch,reconcile,poll,status,replay,selftest}
    python scripts/asa_autopilot/run.py --product <MÃ> install [--yes] [--mailbox NHÃN] [--handle H] [--takeover --reason ..]
    python scripts/asa_autopilot/run.py --product <MÃ> uninstall [--yes] [--reason ..]
    python scripts/asa_autopilot/run.py --product <MÃ> {kill,resume,rollback}     (chỉ máy giữ khoá ghi sổ)

Luật vận hành (docs/asa-autopilot.md · .claude/rules/asa-autopilot.md) — nhiều máy từ 14/11/2026:
- MỌI máy chạy được; quyền chạy sản phẩm = máy GIỮ khoá (ASA, MÃ) trong sổ khoá chung (nhánh autopilot-claims,
  scripts/autopilot_core/claims.py). `install --yes` xin khoá + tự sinh khoá HMAC của máy + nhập sổ của máy trước +
  đăng ký lịch cho người dùng hiện tại; `uninstall --yes` gỡ lịch + nhả khoá. Máy KHÔNG giữ khoá: không ghi sổ thật,
  không gửi thư, không ghi Apple — mọi lệnh chỉ lập kế hoạch / báo cáo / in lệnh.
- `execute` trên máy giữ khoá + Mode LIVE (mã KHOÁ control + người duyệt khớp KICHHOAT; engine/policy mới áp ngay,
  lượt ghi đầu tự kiểm writer) + năng lực ghi WRITE_OK (chìa ghi của máy thấy org, không chỉ đọc): poll thư (DUNG
  trước tiên) → kế hoạch → guard → ghi qua scripts/asa_update.py → watch/tự hoàn → đối soát → báo cáo + thư. Thiếu
  chìa ghi = chỉ báo cáo (không lỗi). Báo cáo ngày gửi mọi chế độ, luôn Cc always_cc.
- `execute --fake`: client GIẢ dựng từ facts, sổ vào thư mục tạm (hoặc --ledger-dir), khoá ngẫu nhiên — mô phỏng
  "nếu đang LIVE thì hôm nay máy làm gì". Không bao giờ đụng Apple, không gửi thư.
- Số, lý do, lệnh ghi do Python tất định sinh. Chữ LLM không là tham số ghi.
- Chất lượng user chấm 1 LẦN/TUẦN (`quality-weekly`, lịch policy.quality.schedule — mặc định T5 13:30): chỉ job này
  kéo productPerf; kết quả ghi dòng sổ QUALITY_WEEK (runner) + file JSON. Lượt hằng ngày (MAIN/AFTERNOON/EVENING/
  POLL) không kéo/chấm chất lượng — dùng kết quả tuần mới nhất trong sổ.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import dataclasses
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import asdict, replace
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32" and __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402
from asa_autopilot.core import clock, ledger as L, runner as R  # noqa: E402

UTC = timezone.utc
# Giờ chạy: sổ lịch CHUNG scripts/autopilot_core/schedule.py (REGISTRY["ASA"]) — lệch phút với UAC Autopilot trên
# cùng máy (MAIN 10:05, AFTERNOON 14:55, EVENING 18:05, đọc thư 10:40–17:40, chất lượng tuần T5 13:35 theo policy,
# xuất sổ T2 09:15, learning loop T2 11:50).
CMD_REVERT_DAYS = 7
SHADOW_GUARDS = frozenset({M.GuardId.G02_MODE, M.GuardId.G04_ACTIVATION})
APPROVAL_GUARDS = frozenset({M.GuardId.G22_APPROVAL, M.GuardId.G21_BUDGET_CEILING})


# ----------------------------------------------------------------------------------------------- tiện ích
def utcnow() -> datetime:
    return datetime.now(UTC)


def _registry():
    import registry
    return registry


def product_name(code: str) -> str:
    try:
        return str(_registry().project(code).get("name") or code)
    except Exception:  # noqa: BLE001
        return code


def _jsonable(v: Any) -> Any:
    if dataclasses.is_dataclass(v) and not isinstance(v, type):
        return _jsonable(asdict(v))
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, set, frozenset)):
        return [_jsonable(x) for x in v]
    if hasattr(v, "value") and isinstance(getattr(v, "value"), (str, int)) and not isinstance(v, (str, int)):
        return v.value
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, float) and (v != v or v in (float("inf"), float("-inf"))):
        return None
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    try:
        import numpy as np  # noqa: PLC0415
        if isinstance(v, np.generic):
            return v.item()
    except Exception:  # noqa: BLE001
        pass
    return str(v)


def local_today(now: datetime, tz: str) -> date:
    return clock.local_date(now, tz)


def policy_global() -> dict:
    """Khối global của policy (đọc thẳng file — dùng trước khi dựng bundle; công tắc dừng chung đã phủ)."""
    try:
        from asa_autopilot import config as _config
        raw = json.loads(paths.policy_path().read_text(encoding="utf-8-sig"))
        g = raw.get("global")
        return _config.overlay_core_global(g) if isinstance(g, dict) else {}   # dừng chung (không còn runner)
    except Exception:  # noqa: BLE001
        return {}


# ----------------------------------------------------------------------------------------------- khoá sản phẩm (D3)
# Quyền chạy = máy này GIỮ khoá (ASA, MÃ) còn hạn trong sổ khoá chung (scripts/autopilot_core/claims.py, nhánh
# autopilot-claims). Không còn runner cố định (host/user). Không giữ khoá = chế độ báo cáo: không sổ, không thư, không
# ghi Apple. Selftest tiêm sổ khoá GIẢ qua CLAIMS_MOD (đối tượng có holds/claim/heartbeat/release/status/
# download_mirror/active_holders như claims.py) — chỉ trong tiến trình, không có đường tắt bằng file/biến môi trường.
CLAIM_NETWORK = "ASA"
CLAIMS_MOD: Any = None


def claims_mod() -> Any:
    if CLAIMS_MOD is not None:
        return CLAIMS_MOD
    from autopilot_core import claims as CL
    return CL


def _hold_result(ok: bool, reason: str, **kw: Any) -> Any:
    try:
        from autopilot_core import claims as CL
        return CL.HoldResult(ok, reason, **kw)
    except Exception:  # noqa: BLE001 — lõi khoá không nạp được: vẫn trả kết quả cùng dạng
        return dataclasses.make_dataclass("HoldResult", [("ok", bool), ("reason", str), ("claim", Any, None),
                                                          ("offline", bool, False)])(ok, reason, **kw)


HOLD_MAX_AGE_S = 900     # SAFETY-4: slot ngoài MAIN — ref sổ khoá cục bộ cũ hơn 15 phút thì fetch lại (máy khác takeover)


def _kw_accepted(fn: Callable[..., Any], **kw: Any) -> dict:
    """Chỉ giữ tham số `fn` nhận (sổ khoá giả của selftest / lõi cũ không có tham số mới → bỏ, không lỗi)."""
    import inspect
    try:
        ps = inspect.signature(fn).parameters
    except (TypeError, ValueError):
        return kw
    if any(x.kind is inspect.Parameter.VAR_KEYWORD for x in ps.values()):
        return kw
    return {k: v for k, v in kw.items() if k in ps}


def claim_hold(code: Optional[str], *, fetch: bool = False, max_age_s: Optional[float] = None) -> Any:
    """HoldResult(ok, reason, claim, offline) của khoá (ASA, `code`) cho MÁY NÀY. fetch=False: đọc ref đã fetch (nhanh,
    không mạng); đầu lượt MAIN gọi fetch=True một lần. `max_age_s` (SAFETY-4): fetch=False mà lần fetch được cuối cũ
    hơn ngần này giây → lõi fetch lại một lần (lỗi mạng → bản đã lưu). Mọi lỗi → ok=False (fail-closed)."""
    if not code:
        return _hold_result(False, "không có mã sản phẩm — không xét khoá")
    try:
        fn = claims_mod().holds
        extra = _kw_accepted(fn, max_age_s=float(max_age_s)) if max_age_s is not None and not fetch else {}
        r = fn(CLAIM_NETWORK, str(code).strip().upper(), fetch=fetch, root=paths.repo_root(), **extra)
    except Exception as e:  # noqa: BLE001
        return _hold_result(False, f"không đọc được sổ khoá: {type(e).__name__}: {e}"[:300])
    if r is True or r is False or r is None:
        return _hold_result(bool(r), "máy này giữ khoá" if r else "máy này không giữ khoá")
    why = str(getattr(r, "reason", "") or "")
    clean = _no_email(why)
    if clean != why:
        # lý do đi vào báo cáo ngày / .md / dòng năng lực ghi (không bao giờ chứa email): giữ NHÃN hộp, bỏ địa chỉ
        try:
            return dataclasses.replace(r, reason=clean)
        except Exception:  # noqa: BLE001 — đối tượng giả không phải dataclass
            return _hold_result(bool(getattr(r, "ok", False)), clean, claim=getattr(r, "claim", None),
                                offline=bool(getattr(r, "offline", False)))
    return r


_ADDR_IN_ANGLE = re.compile(r"\s*<[^<>\s@]+@[^<>\s]+>")
_ADDR_ANY = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def _no_email(text: str) -> str:
    """Bỏ địa chỉ email khỏi một dòng chữ (khoá do máy khác giữ: 'hộp thư <nhãn> <địa chỉ>' → 'hộp thư <nhãn>')."""
    return _ADDR_ANY.sub("[email]", _ADDR_IN_ANGLE.sub("", str(text or "")))


def is_runner(code: Optional[str] = None, *, fetch: bool = False) -> bool:
    """TÊN CŨ giữ cho bên gọi: nay = máy này GIỮ khoá (ASA, `code`) còn hạn (D3). Không truyền mã → False."""
    return bool(getattr(claim_hold(code, fetch=fetch), "ok", False))


def holder_text(claim: Any) -> str:
    """'máy <host>/<user> (người <handle>, hộp <địa chỉ|nhãn>)' của một file khoá; '' khi không có."""
    if not isinstance(claim, dict):
        return ""
    try:
        return str(claims_mod().describe_holder(claim))
    except Exception:  # noqa: BLE001
        h = claim.get("holder") or {}
        return f"máy {h.get('host') or '?'}/{h.get('user') or '?'}"


def machine_label() -> str:
    """'<host>/<user>' của máy này (cho dòng báo cáo / preflight)."""
    me = R.identity()
    return f"{me.get('host') or '?'}/{me.get('user') or '?'}"


def read_lines(ledger_dir: Path) -> list[dict]:
    if not Path(ledger_dir).exists():
        return []
    return L.read(Path(ledger_dir))


def load_state(ledger_dir: Path, now: datetime, key: Optional[bytes] = None) -> tuple[list[dict], L.LedgerState]:
    """Đọc sổ + suy trạng thái. Có `key` (khoá sổ của runner) → KIỂM chuỗi băm HMAC: sai một dòng (dòng chèn tay,
    ghi bằng khoá khác, sửa, xoá) ⇒ coi như DỪNG, bỏ mọi duyệt/kích hoạt suy từ sổ (không tin dòng nào)."""
    lines = read_lines(ledger_dir)
    st = L.derive_state(lines, now=now)
    if key:
        ok, _idx, why = L.verify(lines, key)
        if not ok:
            mark_chain_broken(st, why)
    return lines, st


def mark_chain_broken(st: L.LedgerState, why: str) -> None:
    st.killed = True
    st.kill_reason = f"sổ máy sai chuỗi băm HMAC ({why}) — dừng tới khi người kiểm sổ"
    st.kills.append({"event": "CHAIN_BROKEN", "seq": None, "ts": None, "reason": st.kill_reason})
    st.approvals = {}
    st.activations = []
    st.selfcheck = None


def load_keys(names: Iterable[str] = M.SECRET_KEY_NAMES) -> dict[str, bytes]:
    """Khoá HMAC của MÁY NÀY (thư mục bí mật, tự sinh ở `install --yes`). Thiếu khoá nào thì bỏ khoá đó."""
    out: dict[str, bytes] = {}
    sd = paths.secrets_dir()
    for n in names:
        try:
            out[n] = L.read_key(sd, n)
        except Exception:  # noqa: BLE001
            continue
    return out


def ensure_keys(names: Iterable[str] = M.SECRET_KEY_NAMES) -> dict[str, Any]:
    """D3: TỰ SINH khoá HMAC của máy còn thiếu (`<tên>-hmac.key`, 32 byte ngẫu nhiên, hex; tạo độc quyền O_EXCL, quyền
    đọc hạn chế 0o600) — mọi máy, lần cài đầu. Khoá đã có thì giữ nguyên (không bao giờ ghi đè: sổ cũ ký bằng nó).
    KHÔNG in nội dung khoá. → {"created": [tên], "kept": [tên], "errors": [lý do]}."""
    import secrets as _secrets
    out: dict[str, Any] = {"created": [], "kept": [], "errors": []}
    sd = paths.secrets_dir()
    try:
        sd.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        out["errors"].append(f"không tạo được thư mục bí mật: {type(e).__name__}")
        return out
    for n in names:
        p = sd / f"{n}-hmac.key"
        if p.exists():
            try:
                L.read_key(sd, n)
                out["kept"].append(n)
            except Exception as e:  # noqa: BLE001 — khoá hỏng: KHÔNG ghi đè (người kiểm), báo
                out["errors"].append(f"khoá '{n}' có sẵn nhưng hỏng ({type(e).__name__}) — không ghi đè, người kiểm")
            continue
        try:
            fd = os.open(str(p), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(_secrets.token_bytes(32).hex())
            out["created"].append(n)
        except FileExistsError:
            out["kept"].append(n)
        except OSError as e:
            out["errors"].append(f"không tạo được khoá '{n}': {type(e).__name__}")
    return out


def ephemeral_keys() -> dict[str, bytes]:
    """Khoá ngẫu nhiên cho chạy khô (--fake): sổ tạm tự nhất quán, không đụng khoá thật."""
    return {n: os.urandom(32) for n in M.SECRET_KEY_NAMES}


def append(ledger_dir: Path, keys: dict, entries: list[dict], now: datetime) -> list[dict]:
    if not entries:
        return []
    return L.append(Path(ledger_dir), entries, key=keys["ledger"], now=now)


# ----------------------------------------------------------------------------------------------- lượt chạy
@dataclasses.dataclass
class Run:
    product: str
    now: datetime
    today: date
    as_of: date
    slot: M.Slot
    bundle: M.Bundle
    ctx: M.RunContext
    state: L.LedgerState
    lines: list[dict]
    ledger_dir: Path
    facts: Any = None
    quality: dict = dataclasses.field(default_factory=dict)
    alloc: Optional[M.Allocation] = None
    diags: list = dataclasses.field(default_factory=list)
    memory: Optional[M.Memory] = None
    watch: list = dataclasses.field(default_factory=list)
    actions: list = dataclasses.field(default_factory=list)
    skipped: list = dataclasses.field(default_factory=list)
    gctx: Any = None
    proposal: Optional[dict] = None
    results: list = dataclasses.field(default_factory=list)
    reconcile: Optional[dict] = None
    alerts: list = dataclasses.field(default_factory=list)
    notes: list = dataclasses.field(default_factory=list)
    memory_changes: list = dataclasses.field(default_factory=list)
    commands: list = dataclasses.field(default_factory=list)
    simulated: bool = False
    error: Optional[str] = None
    ledger_key: Optional[bytes] = None     # khoá kiểm chuỗi băm sổ (runner / test); None = không kiểm (chạy khô)
    pull: list = dataclasses.field(default_factory=list)
    funnel: Optional[dict] = None          # A7: đối soát spend/install theo ô ↔ asa_funnel_decomp
    feasibility: Optional[dict] = None     # feasible.assess — KPI có khả thi không theo thị trường (rep_39 §6)
    kpi_reviews: list = dataclasses.field(default_factory=list)   # feasible.reviews — đề xuất xem lại KPI
    kpi_decisions: Optional[dict] = None   # feasible.decisions — KPI/ngân sách người đã duyệt trên sổ (tháng này)
    core: Optional[dict] = None            # pcore.assess — keyword cốt lõi: độ phủ, sàn bid, CORE_UNFUNDABLE (SPEC v2 §A)
    value: Optional[dict] = None           # valueguard.current — LTV/CAC 28 ngày, mục tiêu, hệ số k (SPEC v2 §C)
    test_lines: list = dataclasses.field(default_factory=list)   # testing_asa.review()["lines"] (TEST_* — lượt MAIN ghi)
    test_rows: list = dataclasses.field(default_factory=list)    # testing_asa.review()["rows"] (báo cáo §2c)
    # nhiều máy (14/11/2026)
    hold: Any = None                       # claim_hold(code) — HoldResult của khoá (ASA, MÃ)
    write_cap: Optional[dict] = None       # write_capability(): năng lực ghi tính TRƯỚC kế hoạch (D7)
    worktree: Optional[dict] = None        # config.write_path_state(code) — G05 đường ghi (D5)
    audit: list = dataclasses.field(default_factory=list)      # ENGINE_UPDATE / POLICY_UPDATE của lượt (D5)
    mail_problems: list = dataclasses.field(default_factory=list)   # P1 thư: always_cc thiếu email (D6)
    mailbox: Optional[dict] = None         # hộp thư hiệu lực của máy {label, address, source} (D6)


def _value_view(value: Optional[dict]) -> Optional[dict]:
    """Số giá trị để HIỂN THỊ: dòng sổ tuần nếu còn hạn, không thì số tính tại chỗ (preview) — hệ số áp vẫn theo
    valueguard.current (không lấy từ preview)."""
    if not value or not value.get("configured"):
        return value
    pv = value.get("preview")
    if value.get("source") == "ledger" or not isinstance(pv, dict):
        return value
    mk = {}
    for m, r in (pv.get("markets") or {}).items():
        applied = (value.get("markets") or {}).get(m) or {}
        mk[m] = {**r, "k_applied": applied.get("k"), "expand_applied": applied.get("expand")}
    return {**value, "markets": mk, "view": "preview"}


def _count_today(state: L.LedgerState, today: date, tz: str) -> dict:
    try:
        return L.count_on_day(state, today, tz)
    except Exception:  # noqa: BLE001
        return {"by_entity": {}, "numeric": 10 ** 6, "by_rule": {}, "total": 10 ** 6}   # đọc lỗi = coi như hết nhịp


def _org_count(bundle: M.Bundle, today: date, now: datetime) -> int:
    try:
        from asa_autopilot import account_state
        return int(account_state.org_write_count(bundle.org_id, today, bundle.timezone, now=now))
    except Exception:  # noqa: BLE001
        return 10 ** 6


def _assign_ids(actions: list[M.Action], state: L.LedgerState, code: str, today: date) -> None:
    """Mã tạm (PENDING-n của policy/structure, mã riêng của watch) → AS-<MÃ>-<YYYYMMDD>-<nn>; ánh xạ cả parent."""
    taken: list[str] = []
    mapping: dict[str, str] = {}
    for a in actions:
        new = L.next_action_id(state, code, today, prefix=M.ACTION_PREFIX, taken=taken)
        taken.append(new)
        mapping[a.action_id] = new
        a.action_id = new
    for a in actions:
        if a.parent_action_id and a.parent_action_id in mapping:
            a.parent_action_id = mapping[a.parent_action_id]


def _guard_context(run: Run, *, runner_ok: bool, worktree_ok: bool, worktree_dirty: Optional[list] = None) -> Any:
    """`runner_ok` (G03, D3) = máy giữ khoá (ASA, MÃ) còn hạn VÀ giữ khoá lượt cục bộ (hoặc client giả). `worktree_ok`
    / `worktree_dirty` (G05, D5) = config.write_path_state(code)."""
    from asa_autopilot import guards as G
    siblings = getattr(run.facts, "sibling_kw", None)
    return G.GuardContext(
        bundle=run.bundle, ctx=run.ctx, facts=run.facts, alloc=replace(run.alloc) if run.alloc else None,
        quality=run.quality, ledger_state=run.state, memory=run.memory, siblings=siblings,
        today_counts=copy.deepcopy(_count_today(run.state, run.today, run.bundle.timezone)),
        org_count=_org_count(run.bundle, run.today, run.now), approvals=dict(run.state.approvals or {}),
        runner_ok=runner_ok, worktree_ok=worktree_ok, plan_actions=list(run.actions),
        # SPEC v3: G32 (generation_allowed, camp A17), G29 / G33 (test đang mở) đọc dòng sổ đã kiểm chuỗi băm
        lines=list(run.lines or []), diags=list(run.diags or []), worktree_dirty=list(worktree_dirty or []))


def _bump_projection(gctx: Any, a: M.Action) -> None:
    d = float(a.month_spend_delta or 0.0)
    if a.direction == M.Direction.UP and d <= 0 and a.is_experiment:
        d = float(a.experiment_cost_cap or 0.0)
    if d > 0 and gctx.alloc is not None:
        gctx.alloc.projection_month = float(gctx.alloc.projection_month) + d
        if gctx.alloc.budget_month:
            gctx.alloc.projection_pct = gctx.alloc.projection_month / float(gctx.alloc.budget_month)


def guard_plan(run: Run, gctx: Any) -> None:
    """Guard pha PLAN cho mọi action; gán state. Dự phóng tháng CỘNG DỒN theo thứ tự (lệnh trước đã qua tính vào lệnh
    sau) để Σ lệnh tăng chi trong ngày không vượt trần đang được phép."""
    from asa_autopilot import guards as G
    for a in run.actions:
        if a.cls == M.ActionClass.FORBIDDEN:
            a.state = M.ActionState.FORBIDDEN
            try:
                a.guards = G.check(a, gctx, M.Phase.PLAN)
            except Exception as e:  # noqa: BLE001
                a.guards = [M.GuardResult(M.GuardId.G01_KILL, M.GuardOutcome.BLOCK, f"guard lỗi: {e}")]
            continue
        try:
            res = G.check(a, gctx, M.Phase.PLAN)
            out = G.outcome(res)
        except Exception as e:  # noqa: BLE001
            res, out = [M.GuardResult(M.GuardId.G01_KILL, M.GuardOutcome.BLOCK, f"guard lỗi: {e}")], M.GuardOutcome.BLOCK
        a.guards = list(res)
        bad = {g.gid for g in res if g.outcome != M.GuardOutcome.PASS}
        if out == M.GuardOutcome.PASS:
            a.state = M.ActionState.APPROVED if a.cls == M.ActionClass.NEEDS_APPROVAL else M.ActionState.PROPOSED
        elif bad and bad <= SHADOW_GUARDS:
            a.state = M.ActionState.SHADOW_ONLY
        elif a.cls == M.ActionClass.NEEDS_APPROVAL and bad and bad <= (APPROVAL_GUARDS | SHADOW_GUARDS):
            a.state = M.ActionState.PENDING_APPROVAL
        elif out == M.GuardOutcome.DEFER:
            a.state = M.ActionState.DEFERRED
        else:
            a.state = M.ActionState.BLOCKED
        if a.state in (M.ActionState.PROPOSED, M.ActionState.APPROVED, M.ActionState.SHADOW_ONLY):
            _bump_projection(gctx, a)
    _atomic_groups(run.actions)


GROUP_OK_STATES = frozenset({M.ActionState.PROPOSED, M.ActionState.APPROVED, M.ActionState.SHADOW_ONLY,
                             M.ActionState.PENDING_APPROVAL})


def _atomic_groups(actions: list) -> None:
    """Nhóm nguyên tử (harvest: từ khoá → negative; camp mới: tạo PAUSED → ad group → bật) chạy TRỌN hoặc KHÔNG chạy:
    một bước bị chặn/hoãn/CẤM ở pha PLAN thì cả nhóm BLOCKED — không để bước đầu chạy một mình (vd tạo camp PAUSED rồi
    bước bật bị chặn ⇒ camp rỗng nằm đó, quỹ thử nghiệm bị tính mà không học được gì). Có bước chờ duyệt ⇒ cả nhóm chờ."""
    groups: dict[str, list] = {}
    for a in actions:
        if a.group_id and not str(a.group_id).startswith("SCALE-"):
            groups.setdefault(a.group_id, []).append(a)
    for gid, members in groups.items():
        bad = [a for a in members if a.state not in GROUP_OK_STATES]
        if bad:
            why = f"nhóm nguyên tử {gid}: bước {bad[0].action_id} {bad[0].state.value} — cả nhóm không chạy"
            for a in members:
                if a.state in GROUP_OK_STATES:
                    a.state = M.ActionState.BLOCKED
                    a.guards = list(a.guards or []) + [M.GuardResult(M.GuardId.G24_IDEMPOTENT, M.GuardOutcome.BLOCK, why)]
        elif any(a.state == M.ActionState.PENDING_APPROVAL for a in members):
            for a in members:
                if a.state in (M.ActionState.PROPOSED, M.ActionState.APPROVED):
                    a.state = M.ActionState.PENDING_APPROVAL


def _approved_match(a: M.Action, state: L.LedgerState) -> Optional[str]:
    """Action của kế hoạch hôm nay khớp một việc ĐÃ DUYỆT (cùng thực thể, trường, chiều, giá trị đích) → mã đã duyệt."""
    for aid in (state.approvals or {}):
        d = state.actions.get(aid) or {}
        if d.get("entity_key") != a.entity.key() or str(d.get("field")) != a.field.value:
            continue
        if str(d.get("direction")) != a.direction.value:
            continue
        after = d.get("after")
        same = after == a.after or (isinstance(after, (int, float)) and isinstance(a.after, (int, float))
                                    and abs(float(after) - float(a.after)) < 0.005)
        if same and str(d.get("state")) == M.ActionState.APPROVED.value:
            return aid
    return None


def build_run(code: str, *, now: Optional[datetime] = None, slot: M.Slot = M.Slot.MAIN,
              ledger_dir: Optional[Path] = None, as_of: Optional[date] = None, simulate_live: bool = False,
              runner: Optional[bool] = None, fake_client: bool = False, reuse_approved: bool = False,
              ledger_key: Optional[bytes] = None, mailbox_problem: Optional[str] = None,
              bot_conflict: Optional[str] = None, write_cap: Optional[dict] = None, hold: Any = None,
              handover_problem: Optional[str] = None) -> Run:
    """Lập kế hoạch trọn vòng (không ghi gì): facts → quality → allocate → diagnose → luật số + đổi khung + hoàn
    của watch → mã thật → classify → guard PLAN. `simulate_live` (chỉ cho --fake/e2e): coi như đã KICHHOAT.
    `ledger_key`: kiểm chuỗi băm sổ (sai → DỪNG). `mailbox_problem`: lý do hộp thư bot không đọc được ở lượt này
    (cycle trên máy giữ khoá) → cổng toàn vẹn 'mailbox' trượt (chỉ phanh/giảm) + cảnh báo P1 HOP_THU. `bot_conflict`:
    handle người duyệt dùng chung hộp thư bot (bot_approver_conflict) → cảnh báo P2 HOP_THU_TRUNG (D6 — không chặn).
    `runner` None → máy có giữ khoá (ASA, MÃ) không (claim_hold, ref đã fetch). `write_cap` (D7, write_capability):
    năng lực ghi khác WRITE_OK → chế độ hiệu lực tối đa SHADOW (chỉ báo cáo, không MAT_PHANH hằng ngày).
    `handover_problem` (SAFETY-1): bản sao sổ của máy khác trên nhánh khoá chưa nhập → cổng 'handover' trượt (chỉ
    phanh/giảm) + P1 BAN_GIAO."""
    from asa_autopilot import (allocate, config, diagnose, facts as F, memory as MEM, policy as P,  # noqa: PLC0415
                               quality as Q, structure as S, watch as W)
    now = now or utcnow()
    ldir = Path(ledger_dir) if ledger_dir else paths.ledger_dir(code)
    lines, state = load_state(ldir, now, ledger_key)
    bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
    if simulate_live and bundle.mode != M.Mode.OFF:
        bundle = replace(bundle, mode=M.Mode.LIVE, activated=True)
    cap_note = None
    if write_cap and write_cap.get("status") != WRITE_OK and bundle.mode == M.Mode.LIVE and not simulate_live:
        bundle = replace(bundle, mode=M.Mode.SHADOW)
        cap_note = write_cap.get("line") or f"năng lực ghi {write_cap.get('status')} — chỉ báo cáo"
    tz = bundle.timezone
    today = local_today(now, tz)
    lag = int(bundle.p("global.data_lag_days", 2) or 2)
    as_of = as_of or clock.data_as_of(now, tz, lag)
    if runner is None:
        hold = hold if hold is not None else claim_hold(code)
        is_r = bool(getattr(hold, "ok", False))
    else:
        is_r = bool(runner)
    ctx = M.RunContext(product=code, now=now, as_of=as_of, slot=slot, mode=bundle.mode, is_runner=is_r,
                       fake_client=fake_client, commit=_git_head(), host=R.identity().get("host", ""),
                       dry_run=not (is_r or fake_client))
    run = Run(product=code, now=now, today=today, as_of=as_of, slot=slot, bundle=bundle, ctx=ctx, state=state,
              lines=lines, ledger_dir=ldir, simulated=simulate_live, ledger_key=ledger_key, hold=hold,
              write_cap=write_cap)
    if cap_note:
        run.notes.append(cap_note)
    try:
        from asa_autopilot import handover as _HO
        for t in _HO.handover_notes(lines, now):
            run.audit.append({"event": "HANDOVER", "text": t})
    except Exception:  # noqa: BLE001 — chỉ mất dòng nhắc
        pass
    if bundle.mode == M.Mode.OFF:
        # khẩn: thư riêng gửi một lần / ngày / nội dung (khử trùng bằng dòng ALERT trên sổ — send_urgent_alerts)
        run.alerts.append({"kind": "DUNG", "text": f"Sản phẩm đang DỪNG: {state.kill_reason or 'kill switch / file dừng khẩn'}",
                           "urgent": True, "subject": _kill_subject(state)})
    # SPEC v3: dòng sổ ĐÃ kiểm chuỗi băm → camp máy tạo (STRUCT_CREATED) nhận loại "created" (I19 phía ASA)
    run.facts = F.load_facts(bundle, as_of=as_of, ledger_lines=lines)
    if bundle.mode == M.Mode.OFF or state.killed:
        # I8 / §A.10: đang DỪNG mà còn thực thể máy tạo đang bật → P1 mỗi lượt (máy không ghi được, kể cả tạm dừng)
        run.alerts.extend(S.killed_alerts(run.facts, killed=True, now=now))
    # A7 đối soát số engine ↔ asa_funnel_decomp TRƯỚC khi phân bổ/lập lệnh: lệch thật ⇒ cổng toàn vẹn 'funnel' trượt
    # (chỉ phanh/giảm) + cảnh báo khẩn — luật 7 "đối soát lệch → không tăng chi".
    try:
        from asa_autopilot import reconcile as RC
        fc = RC.funnel_check(run.facts, bundle)
    except Exception as e:  # noqa: BLE001 — đọc lỗi = không khẳng định khớp
        fc = {"ok": False, "error": f"{type(e).__name__}: {e}"[:300], "cells": [], "unexplained": []}
    apply_funnel_check(run, fc)
    if mailbox_problem:
        apply_mailbox_gate(run, mailbox_problem)
    if handover_problem:
        apply_handover_gate(run, handover_problem)
    if bot_conflict:
        apply_bot_conflict(run, bot_conflict)
    # Chất lượng: kết quả TUẦN mới nhất trong sổ (không kéo/chấm productPerf ở lượt hằng ngày) + cổng "quality_week"
    run.quality = Q.for_run(run.facts, state, bundle, today)
    for g, v in (run.facts.integrity or {}).items():
        # 'funnel' / 'mailbox' đã có cảnh báo riêng (DOI_SOAT_SO / SO_LIEU / HOP_THU) — không báo lần hai
        if g not in ("_ok", "funnel", MAILBOX_GATE, HANDOVER_GATE) and isinstance(v, dict) and not v.get("ok"):
            tail = ("bỏ các luật đổi khung dựa search term (hái từ khoá, negative, đổi kiểu khớp, Search Match)"
                    if v.get("advisory") else "chỉ phanh/giảm")
            run.alerts.append({"kind": "DU_LIEU", "text": f"Cổng toàn vẹn '{g}' trượt: {v.get('detail', '')} — {tail}"})
    run.memory = MEM.derive(state, bundle)
    # KPI không khả thi (rep_39 §6 P3): quyết định người đã DUYET trên sổ (KPI_OVERRIDE / KPI_DECISION, HMAC) —
    # ngân sách tháng chỉ được GIẢM, KPI kẹp ≤ kpi_override_max_x × KPI control; trần cứng vẫn theo KPI control.
    from asa_autopilot import feasible as FE
    run.kpi_decisions = FE.decisions(lines, bundle, now=now, today=today)
    for why in run.kpi_decisions.get("invalid") or []:
        run.notes.append(f"bỏ quyết định KPI trên sổ: {why}")
    nb = run.kpi_decisions.get("budget")
    if nb is not None and nb < float(bundle.budget_month) - 1e-9:
        run.notes.append(f"ngân sách tháng theo phương án (c) người đã duyệt: {nb:.2f} USD (control "
                         f"{float(bundle.budget_month):.2f} USD)")
        bundle = replace(bundle, budget_month=float(nb))
        run.bundle = bundle
    for mkt, q in (run.quality or {}).items():
        st = q.get("state") if isinstance(q, dict) else q
        sv = getattr(st, "value", st)
        wk = q.get("week") if isinstance(q, dict) else None
        if sv in (M.QualityState.AMBER.value, M.QualityState.RED.value):
            from asa_autopilot import quality as _Q
            att = _Q.attribution(run.quality, mkt)
            ext = att.get("verdict") == _Q.ATTR_EXTERNAL
            tail = ((" — R1 tụt KHÔNG quy được cho traffic ASA (" + str(att.get("reason") or "")[:220]
                     + "): chỉ chặn tăng chi, KHÔNG hoàn; nghi app lỗi / bản phát hành / mùa vụ — báo Product kiểm")
                    if ext else (" (tự hoàn các lần tăng 7 ngày)" if sv == M.QualityState.RED.value else ""))
            run.alerts.append({"kind": "CHAT_LUONG", "text": f"Chất lượng {mkt}"
                               + (f" (tuần cohort {wk})" if wk else "") + f": {sv} — không tăng chi" + tail,
                               "urgent": sv == M.QualityState.RED.value, "subject": f"{mkt}|{wk or ''}|{sv}"})
    # LTV/CAC cấp thị trường (SPEC v2 §C): hệ số trần chi k_m từ dòng sổ VALUE_WEEK (job tuần). Chỉ áp khi
    # control.value_guard.enabled; tắt → chỉ tính tại chỗ để in báo cáo (không áp, không ghi sổ).
    from asa_autopilot import valueguard as VG
    run.value = VG.current(lines, bundle, today)
    if run.value.get("configured") and run.value.get("source") != "ledger":
        run.value["preview"] = VG.preview(code, bundle, lines, today)
    run.alloc = allocate.allocate(run.facts, bundle, run.memory, state, now=now, quality=run.quality,
                                  kpi_override={m: v["kpi"] for m, v in (run.kpi_decisions.get("kpi") or {}).items()},
                                  value_k=VG.alloc_factors(run.value), lines=lines)
    run.diags = diagnose.diagnose(run.facts, run.alloc, run.quality, bundle)
    run.watch = W.evaluate(run.facts, state, bundle, today=today)
    try:
        run.feasibility = FE.assess(run.facts, bundle, state, run.alloc, run.kpi_decisions, now=now, today=today)
    except M.ConfigError:
        raise
    except Exception as e:  # noqa: BLE001 — không đánh giá được: KHÔNG chặn phanh/giảm (luật mới chỉ nới lệnh giảm)
        run.feasibility = {"enabled": False, "error": f"{type(e).__name__}: {e}"[:300], "markets": {}}
        run.alerts.append({"kind": "SO_LIEU", "subject": "feasibility_error",
                           "text": f"Không đánh giá được KPI có khả thi không ({run.feasibility['error']}) — lượt này "
                                   "không giữ sàn volume"})
    # Đặc tính cốt lõi sản phẩm (product_core.json): độ phủ + sàn bid + CORE_UNFUNDABLE (sàn cốt lõi > trần cứng →
    # đề xuất người khai kpi_cpi_by_market; máy không tự nâng KPI). Thiếu/sai file → cảnh báo, máy chỉ SHADOW.
    from asa_autopilot import pcore as PCX
    try:
        run.core = PCX.assess(bundle, run.facts, run.memory, run.alloc)
    except Exception as e:  # noqa: BLE001 — đọc lỗi: chỉ mất mục báo cáo; G31 vẫn chặn theo bundle.core
        run.core = {"ok": bundle.core is not None, "error": f"{type(e).__name__}: {e}"[:300],
                    "status": bundle.core_status, "reason": bundle.core_reason, "markets": {}, "keywords": [],
                    "unfundable": [], "gaps": []}
    run.alerts.extend(PCX.alerts(run.core))
    skipped: list = []
    numeric = P.plan_numeric(run.facts, run.alloc, run.quality, run.diags, state, run.memory, bundle, ctx,
                             skipped=skipped)
    struct = S.plan_structure(run.facts, run.alloc, run.quality, run.diags, state, run.memory, bundle, ctx,
                              siblings=getattr(run.facts, "sibling_kw", None), numeric_actions=numeric,
                              skipped=skipped, lines=lines)
    # SPEC v3 §D: test key content theo yêu cầu (testing_asa — gói A4 điền; khung trả []). Đọc lỗi → không lệnh test nào
    # (không mở / bật / gia hạn), cảnh báo; phanh / đóng test của lượt sau vẫn chạy khi đọc lại được.
    tests: list = []
    try:
        from asa_autopilot import testing_asa as TA
        tkw = dict(facts=run.facts, alloc=run.alloc, bundle=bundle, ctx=ctx, lines=lines, now=now)
        # review = watch + dòng sổ TEST_* (kiểm tra / kết quả / đóng) + dòng báo cáo §2c (bàn giao A4 → Z)
        rv = TA.review(**tkw) or {}
        run.test_lines = [dict(x) for x in rv.get("lines") or [] if isinstance(x, dict)]
        run.test_rows = [dict(x) for x in rv.get("rows") or [] if isinstance(x, dict)]
        tests = list(rv.get("actions") or []) + list(TA.plan(**tkw) or [])
    except Exception as e:  # noqa: BLE001
        run.alerts.append({"kind": "SO_LIEU", "subject": "testing_error",
                           "text": f"Không lập được lệnh thử nghiệm nội dung ({type(e).__name__}: {e})"[:300]
                                   + " — lượt này không mở / bật / gia hạn thử nghiệm nào"})
    rollbacks = [wr.rollback for wr in run.watch if getattr(wr, "rollback", None) is not None]
    busy = {(a.entity.key(), a.field.value) for a in rollbacks}
    numeric = [a for a in numeric if (a.entity.key(), a.field.value) not in busy]
    run.actions = FE.keep_control(FE.hold_and_floor(rollbacks + numeric + struct + tests, run.feasibility, run.facts,
                                                    bundle, run.memory, skipped),
                                  run.facts, state, bundle, now=now, skipped=skipped)
    run.skipped = skipped
    run.alerts.extend(P.unclassified_alerts(skipped))   # camp chưa phân loại nguy hiểm / S5 bị chặn → người phải biết
    if slot == M.Slot.MAIN:
        run.kpi_reviews = FE.reviews(run.feasibility, run.kpi_decisions, lines, bundle, run.alloc, now=now,
                                     today=today)
        VG.annotate_reviews(run.kpi_reviews, _value_view(run.value))
    run.alerts.extend(FE.alerts(run.feasibility, today=today))
    run.alerts.extend(VG.alerts(_value_view(run.value)))
    _assign_ids(run.actions, state, code, today)
    P.classify(run.actions, run.alloc, bundle, day=today)
    # SPEC v3 §C.3 / §C.4.2 mục 6: camp khai mixed / camp A17 (tên lệch keyword) chỉ được giảm khi máy tự quyết
    S.post_classify(run.actions, bundle, run.facts, run.diags, day=today)
    if reuse_approved:
        for a in run.actions:
            hit = _approved_match(a, state) if a.direction != M.Direction.DOWN else None
            if hit:
                a.action_id = hit
    if slot != M.Slot.MAIN:     # lượt phụ: chỉ phanh / giảm / hoàn + việc ĐÃ DUYỆT; lượt POLL: chỉ việc đã duyệt
        approved = set(state.approvals or {})
        keep = (lambda a: a.action_id in approved) if slot == M.Slot.POLL else             (lambda a: a.direction == M.Direction.DOWN or a.action_id in approved)
        for a in run.actions:
            if not keep(a):
                run.skipped.append({"entity_key": a.entity.key(), "rule_id": a.rule_id.value,
                                    "reason_vi": f"lượt {slot.value} chỉ chạy "
                                                 + ("việc đã duyệt" if slot == M.Slot.POLL else
                                                    "lệnh giảm chi và việc đã duyệt")})
        run.actions = [a for a in run.actions if keep(a)]
    run.gctx = _guard_context(run, runner_ok=is_r or fake_client, worktree_ok=True)
    guard_plan(run, run.gctx)
    run.proposal = build_proposal(run)
    return run


MAILBOX_GATE = "mailbox"     # cổng toàn vẹn: hộp thư bot đọc được ở lượt này (chỉ cycle trên runner thật đặt)
HANDOVER_GATE = "handover"   # cổng toàn vẹn: bản sao sổ trên nhánh khoá (máy khác đẩy) đã được NHẬP (SAFETY-1)


def apply_handover_gate(run: Run, why: str) -> None:
    """SAFETY-1 (15/11/2026): máy GIỮ khoá nhưng bản sao sổ trên nhánh khoá do máy KHÁC đẩy CHƯA được nhập vào sổ máy
    này (tải lỗi, lệch, sổ cục bộ mới hơn — hai máy cùng ghi?) ⇒ máy chưa biết KILL / cooldown / HUMAN_EDIT / lịch sử 28
    ngày của máy kia ⇒ lượt này CHỈ phanh/giảm (cổng toàn vẹn 'handover' trượt: G10 chỉ cho lệnh chiều DOWN) + cảnh
    báo P1 khẩn BAN_GIAO. Áp ở MỌI slot (không chỉ MAIN). Không email trong chữ."""
    integ = getattr(run.facts, "integrity", None)
    if isinstance(integ, dict):
        integ[HANDOVER_GATE] = {"ok": False, "detail": f"bản sao sổ của máy trước chưa nhập: {why}"[:400]}
        integ["_ok"] = False
    run.alerts.append({"kind": "BAN_GIAO", "urgent": True, "priority": "P1", "subject": "handover_not_imported",
                       "text": f"P1 — {_no_email(why)[:300]}. Máy này chưa biết trạng thái (DỪNG, cooldown, người sửa, "
                               "lịch sử thay đổi) của máy giữ khoá trước ⇒ lượt này CHỈ phanh/giảm. Kiểm: máy trước "
                               "còn chạy không (gỡ lịch: run.py uninstall --yes trên máy đó), bản sao sổ trên nhánh "
                               "autopilot-claims có hỏng không; lượt sau máy tự thử nhập lại"})


def apply_mailbox_gate(run: Run, why: str) -> None:
    """Hộp thư bot KHÔNG đọc được ở lượt này (token hết hạn, nhãn chưa gắn sản phẩm, chưa khai…): thư DUNG có thể đang
    nằm đó mà máy không thấy ⇒ không tăng chi (cổng toàn vẹn 'mailbox' trượt: luật số/đổi khung không lập lệnh tăng,
    G10 chỉ cho phanh/hoàn chiều DOWN) — nhưng KHÔNG dừng lượt (phanh vẫn chạy). Cảnh báo P1 khẩn HOP_THU (khoá khử
    trùng cố định: một thư/ngày). Owner decision 11/11/2026, đồng bộ UAC."""
    integ = getattr(run.facts, "integrity", None)
    if isinstance(integ, dict):
        integ[MAILBOX_GATE] = {"ok": False, "detail": f"hộp thư bot không đọc được: {why}"[:400]}
        integ["_ok"] = False
    label = bot_mailbox(run.product)
    run.alerts.append({"kind": "HOP_THU", "urgent": True, "subject": "mailbox_unreadable",
                       "text": f"Hộp thư bot{f' ({label})' if label else ''} không đọc được ({why[:200]}) — thư DUNG "
                               "gửi lúc này có thể chưa tới máy. Lượt này máy CHỈ phanh/giảm (không tăng chi) tới khi "
                               "đọc lại được hộp thư; cần người trên máy đang giữ khoá kiểm token Gmail của hộp "
                               f"thư ({R.py_cmd()} scripts/gmail_oauth.py --account <nhãn>) và hộp thư của máy "
                               "(install --yes --mailbox <nhãn>)"})


def bot_approver_conflict(code: str, approvers: Optional[dict] = None) -> Optional[str]:
    """Handle người duyệt (danh bạ runner) có email TRÙNG địa chỉ hộp thư bot — thư người đó gửi bị coi là thư của
    chính bot (truy vấn '-from:me', verify_sender bỏ thư từ hộp bot) ⇒ DUNG của họ mất im lặng. None = không trùng hoặc
    chưa tra được địa chỉ hộp bot (đã có cảnh báo/preflight riêng)."""
    addr = bot_address(code)
    if not addr:
        return None
    book = sender_book(code, approvers)["approvers"]      # MUST-1: email theo danh bạ HỢP NHẤT
    hits = sorted(h for h, v in book.items() if isinstance(v, dict) and str(v.get("tier") or "NONE").upper() != "NONE"
                  and addr.lower() in {str(e).strip().lower() for e in (v.get("emails") or [])})
    return ", ".join(hits) or None


def apply_bot_conflict(run: Run, who: str) -> None:
    """Hộp thư bot của máy TRÙNG hộp thư của người duyệt `who` (bot_approver_conflict). D6 (14/11/2026, đồng bộ UAC):
    mỗi máy tự chọn hộp gửi ⇒ CẢNH BÁO P2 (không khẩn, KHÔNG chặn, không trượt cổng toàn vẹn): thư người đó gửi từ hộp
    này bị coi là thư của chính bot ⇒ người này không duyệt / dừng qua thư được TRÊN MÁY NÀY — họ dùng hộp khác, hoặc
    máy chọn hộp riêng (install --yes --mailbox <nhãn>). Người khác vẫn DUNG được; công tắc dừng chung vẫn thắng."""
    run.alerts.append({"kind": "HOP_THU_TRUNG", "urgent": False, "priority": "P2", "subject": f"bot_is_approver:{who}",
                       "text": f"[P2] Hộp thư bot của máy này cũng là hộp thư của người duyệt {who} — người này không "
                               "duyệt / dừng qua thư được trên máy này (thư từ hộp đó bị coi là thư của bot); gửi DUNG "
                               "từ hộp thư khác, hoặc chọn hộp riêng cho máy (install --yes --mailbox <nhãn>)"})


def apply_funnel_check(run: Run, fc: Optional[dict]) -> None:
    """Gắn kết quả A7 vào lượt. Khớp → không làm gì. Đọc lỗi → cổng 'funnel' trượt (chặn tăng chi, phanh vẫn qua)
    + cảnh báo SO_LIEU không khẩn (không khẳng định khớp, cũng không khẳng định lệch). LỆCH thật →
    cổng toàn vẹn 'funnel' trượt (facts.integrity_ok = False ⇒ luật số/đổi khung không lập lệnh tăng, G10 chặn mọi
    lệnh không phải phanh chiều DOWN) + cảnh báo KHẨN DOI_SOAT_SO (khoá khử trùng = các ô lệch)."""
    run.funnel = fc or {}
    if run.funnel.get("ok"):
        return
    integ = getattr(run.facts, "integrity", None)
    if run.funnel.get("error"):
        # luật 7 "đọc lỗi = từ chối": không đối soát được ⇒ cổng 'funnel' trượt (chặn tăng chi, phanh vẫn qua G10);
        # cảnh báo vẫn không khẩn (không khẳng định là lệch)
        if isinstance(integ, dict):
            integ["funnel"] = {"ok": False, "detail": f"không đối soát được: {run.funnel['error']} — chặn lệnh tăng "
                                                      "chi tới khi đối soát được", "cells": []}
            integ["_ok"] = False
        run.alerts.append({"kind": "SO_LIEU", "subject": "funnel_error",
                           "text": f"Spend/Install theo ô của engine chưa đối soát được với asa_funnel_decomp "
                                   f"({run.funnel['error']}) — chặn lệnh tăng chi tới khi đối soát được; "
                                   "xem mục đối soát số"})
        return
    cells = [str(c) for c in (run.funnel.get("mismatch_cells") or [])]
    unx = [x for x in (run.funnel.get("unexplained") or []) if x.get("campaign_id")]
    moved = [x for x in unx if x.get("market_change")]
    miss = [x for x in unx if not x.get("market_change")]
    detail = (f"đối soát số với asa_funnel_decomp LỆCH ở {len(cells)} ô ({', '.join(cells[:6]) or '?'})"
              + (f"; {len(miss)} camp có trong file nhưng engine không có số" if miss else "")
              + (f"; {len(moved)} camp đổi thị trường trong cửa sổ — engine dồn "
                 f"{round(sum(float(x.get('moved_spend') or 0.0) for x in moved), 2)} USD của thị trường cũ sang "
                 f"thị trường mới ({', '.join(str(x.get('to_cell')) for x in moved[:3])})" if moved else "")
              + " — chặn lệnh tăng chi tới khi khớp")
    if isinstance(integ, dict):
        integ["funnel"] = {"ok": False, "detail": detail, "cells": cells}
        integ["_ok"] = False
    run.alerts.append({"kind": "DOI_SOAT_SO", "urgent": True, "subject": "funnel:" + ",".join(sorted(cells)),
                       "text": f"Spend/Install theo ô của engine LỆCH asa_funnel_decomp: {detail}. Máy chỉ còn "
                               "phanh/giảm (không dừng hẳn); xem mục đối soát số trong báo cáo ngày."})


def _git_head() -> str:
    try:
        return R.git_head(paths.repo_root())
    except Exception:  # noqa: BLE001
        return ""


# ----------------------------------------------------------------------------------------------- đề xuất scale
def build_proposal(run: Run) -> Optional[dict]:
    """Gom mọi action PENDING_APPROVAL thành MỘT đề xuất scale/ngày. Mã đề xuất = mã action đầu tiên."""
    pend = [a for a in run.actions if a.state == M.ActionState.PENDING_APPROVAL]
    if not pend or run.alloc is None:
        return None
    al = run.alloc
    budget = float(al.budget_month) or 1.0
    usd = round(sum(max(0.0, float(a.month_spend_delta or 0.0)) for a in pend), 2)
    base = float(al.projection_month)
    pct_after = (base + sum(max(0.0, float(a.month_spend_delta or 0.0))
                            for a in run.actions if a.state in (M.ActionState.PROPOSED, M.ActionState.SHADOW_ONLY)
                            and a.direction == M.Direction.UP) + usd) / budget
    ceiling = min(float(run.bundle.p("budget.owner_ceiling_pct", 1.5)), max(pct_after, float(al.auto_ceiling_pct)))
    ceiling = round(int(ceiling * 100 + 0.999999) / 100.0, 2)
    tier = M.ApprovalTier.OWNER if any(a.tier == M.ApprovalTier.OWNER for a in pend) else M.ApprovalTier.LEADER
    inst, lo_hi = 0.0, []
    for a in pend:
        mc = (al.cell_marginal_cpi or {}).get(a.cell or "") or (al.cell_kpi or {}).get(a.cell or "") or run.bundle.kpi_cpi
        d = max(0.0, float(a.month_spend_delta or 0.0))
        if mc:
            inst += d / float(mc)
            lo_hi.append(float(mc))
    mcpi = round(usd / inst, 2) if inst > 0 else None
    ttl = float(run.bundle.p("budget.approval_ttl_hours", 24) or 24)
    expires = (run.now + timedelta(hours=ttl)).isoformat(timespec="seconds")
    ids = sorted(a.action_id for a in pend)
    groups = sorted({a.group_id for a in pend if a.group_id})
    scope = {"verb": "DUYET", "product": run.product, "proposal_id": ids[0], "actions": ids, "groups": groups,
             "ceiling_pct": ceiling, "tier": tier.value, "expires_at": expires}
    return {"proposal_id": ids[0], "scope": scope, "usd": usd, "installs": round(inst, 1), "marginal_cpi": mcpi,
            "marginal_cpi_range": [round(min(lo_hi), 2), round(max(lo_hi), 2)] if lo_hi else None,
            "projection_pct_after": round(pct_after, 4), "tier": tier.value, "ceiling_pct": ceiling,
            "auto_ceiling_pct": round(float(al.auto_ceiling_pct), 4),
            "expires_at": expires, "actions": ids}


def proposal_token(proposal: dict, keys: dict) -> Optional[str]:
    from asa_autopilot.core import commands as C
    k = keys.get("approval") if keys else None
    return C.issue_token(proposal["scope"], k) if k else None


COMMAND_TOKEN_TTL_HOURS = 24
COMMAND_VERBS = ("KICHHOAT", "TIEPTUC")


def command_scope(verb: str, code: str, *, hashes: Optional[dict] = None, kill_seq: Optional[int] = None,
                  expires_at: Optional[str] = None, nonce: Optional[str] = None) -> dict:
    """Phạm vi mã HMAC cho TIEPTUC (gắn với dòng dừng mới nhất) / KICHHOAT (gắn với mã KHOÁ hiện hành — control +
    approvers, D5; bên gọi truyền config.lock_hashes(bundle)), kèm hạn (`expires_at`) và định danh lượt cấp (`nonce`)
    — mã do máy giữ khoá cấp bằng khoá HMAC của máy, ghi dòng NOTIFIED, dùng MỘT lần."""
    if verb == "KICHHOAT":
        sc: dict = {"verb": "KICHHOAT", "product": code, "hashes": dict(hashes or {})}
    else:
        sc = {"verb": "TIEPTUC", "product": code, "kill_seq": int(kill_seq or 0)}
    if expires_at is not None:
        sc["expires_at"] = expires_at
    if nonce is not None:
        sc["nonce"] = nonce
    return sc


def _last_kill_seq(state: L.LedgerState) -> int:
    seqs = [k.get("seq") or 0 for k in (state.kills or []) if k.get("event") != "RESUME"]
    return int(max(seqs)) if seqs else 0


def command_needs(state: L.LedgerState, bundle: M.Bundle) -> list[str]:
    """Lệnh cần người: KICHHOAT khi mã KHOÁ (control + approvers — D5) khác dòng ACTIVATE mới nhất (hoặc chưa kích hoạt
    lần nào) — đổi engine/policy KHÔNG cần KICHHOAT (áp ngay, ghi ENGINE_UPDATE/POLICY_UPDATE); TIEPTUC khi sổ ghi
    DỪNG."""
    from asa_autopilot import config
    from asa_autopilot.core import activation as A
    out: list[str] = []
    act = A.latest_activation(state)
    if not act or not config.lock_matches(act.get("hashes") or {}, bundle):
        out.append("KICHHOAT")
    if state.killed:
        out.append("TIEPTUC")
    return out


def _scope_current(verb: str, scope: dict, state: L.LedgerState, bundle: M.Bundle) -> bool:
    if verb == "KICHHOAT":
        from asa_autopilot import config
        return config.lock_matches(scope.get("hashes") or {}, bundle)     # D5: chỉ mã KHOÁ
    return int(scope.get("kill_seq") if scope.get("kill_seq") is not None else -1) == _last_kill_seq(state)


def _used_issues(state: L.LedgerState) -> set:
    return {c.get("issue_id") for c in (state.commands or []) if c.get("ok") and c.get("issue_id")}


def live_issue(verb: str, code: str, *, lines: list[dict], state: L.LedgerState, bundle: M.Bundle,
               now: datetime) -> Optional[dict]:
    """Lượt cấp mã còn hiệu lực (chưa hết hạn, chưa dùng, đúng trạng thái hiện tại) — có thì không cấp lại."""
    used = _used_issues(state)
    for ln in reversed(lines):
        if ln.get("event") != M.LedgerEvent.NOTIFIED.value or ln.get("kind") != verb or ln.get("product") != code:
            continue
        sc = ln.get("scope") or {}
        exp = clock.parse_ts(sc.get("expires_at"))
        if exp is None or exp <= now or sc.get("nonce") in used or not _scope_current(verb, sc, state, bundle):
            continue
        return sc
    return None


def prepare_command_token(verb: str, code: str, *, now: datetime, state: L.LedgerState, bundle: M.Bundle,
                          keys: dict) -> tuple[str, dict]:
    """(mã, phạm vi) cho KICHHOAT/TIEPTUC. Chưa ghi sổ: record_command_issue() ghi khi thư đã đi."""
    from asa_autopilot.core import commands as C
    if verb not in COMMAND_VERBS:
        raise ValueError(f"không cấp mã cho {verb}")
    expires = (now + timedelta(hours=COMMAND_TOKEN_TTL_HOURS)).isoformat(timespec="seconds")
    from asa_autopilot import config
    scope = command_scope(verb, code, hashes=config.lock_hashes(bundle) if verb == "KICHHOAT" else None,
                          kill_seq=_last_kill_seq(state) if verb == "TIEPTUC" else None,
                          expires_at=expires, nonce=os.urandom(8).hex())
    return C.issue_token(scope, keys["approval"]), scope


def record_command_issue(code: str, scope: dict, *, ledger_dir: Path, keys: dict, now: datetime) -> None:
    append(ledger_dir, keys, [L.entry(M.LedgerEvent.NOTIFIED, product=code, kind=scope["verb"], scope=scope,
                                      issue_id=scope.get("nonce"))], now)


def issue_command_token(verb: str, code: str, *, now: datetime, ledger_dir: Path, keys: dict,
                        state: L.LedgerState, bundle: M.Bundle) -> tuple[str, dict]:
    """Cấp + ghi sổ ngay (selftest / lượt khô)."""
    tok, scope = prepare_command_token(verb, code, now=now, state=state, bundle=bundle, keys=keys)
    record_command_issue(code, scope, ledger_dir=ledger_dir, keys=keys, now=now)
    return tok, scope


def match_command_token(verb: str, code: str, tok: str, *, lines: list[dict], state: L.LedgerState,
                        bundle: M.Bundle, key: bytes, now: datetime) -> tuple[Optional[str], str]:
    """(issue_id, "") nếu `tok` khớp một lượt cấp còn hạn, chưa dùng, đúng trạng thái hiện tại; else (None, lý do)."""
    from asa_autopilot.core import commands as C
    used = _used_issues(state)
    for ln in reversed(lines):
        if ln.get("event") != M.LedgerEvent.NOTIFIED.value or ln.get("kind") != verb or ln.get("product") != code:
            continue
        sc = ln.get("scope") or {}
        if not C.verify_token(tok, sc, key, now=now):
            continue
        nonce = sc.get("nonce")
        if not nonce or "expires_at" not in sc:
            return None, "mã thiếu hạn/định danh lượt cấp — từ chối"
        if nonce in used:
            return None, "mã đã dùng (mã một lần)"
        if not _scope_current(verb, sc, state, bundle):
            return None, "mã cấp cho trạng thái cũ (cấu hình hoặc dòng dừng đã đổi) — chờ thư mã mới"
        return nonce, ""
    return None, "mã sai, hết hạn hoặc không do máy giữ khoá cấp"


_PEOPLE_ROWS = (("owner", "Chủ sở hữu (owner, gồm người duyệt toàn cục — được KICHHOAT, duyệt mọi bậc)"),
                ("leader", "Leader (duyệt bậc LEADER, được TIEPTUC)"),
                ("super_approvers", "Người duyệt toàn cục (approval_people.super_approvers)"),
                ("always_cc", "Luôn nhận Cc (approval_people.always_cc)"))


def activation_people(ctl: Optional[dict]) -> dict:
    """Ảnh chụp NGƯỜI của một cấu hình (chỉ handle, không email): owner/leader HIỆU LỰC của control + khối
    approval_people. In trong thư KICHHOAT và lưu trên dòng ACTIVATE để lần sau so 'thêm/bớt' (cùng ý UAC
    approvals.activation_people)."""
    ctl = ctl if isinstance(ctl, dict) else {}
    appr = ctl.get("approvers") if isinstance(ctl.get("approvers"), dict) else {}
    try:
        from asa_autopilot import config
        ppl = config.approval_people() or {}
    except Exception:  # noqa: BLE001 — khối hỏng đã dừng mọi network; thư vẫn in phần control
        ppl = {}
    return {"owner": sorted(set(_handles(appr.get("owner")))), "leader": sorted(set(_handles(appr.get("leader")))),
            "super_approvers": sorted(set(_handles(ppl.get("super_approvers")))),
            "always_cc": sorted(set(_handles(ppl.get("always_cc"))))}


def auto_activate(code: str, run: "Run", *, keys: dict, ledger_dir: Path, now: datetime, wcap: Optional[dict],
                  hold: Any, wt: Optional[dict] = None) -> dict:
    """Máy giữ khoá TỰ kích hoạt, không qua thư KICHHOAT (owner decision 16/11/2026 — quyền ghi thật nằm ở chìa ghi trên máy +
    khoá sản phẩm; chống chạy trùng nhiều máy giữ nguyên). Chỉ khi policy `activation.auto_by_holder` = true VÀ
    `autopilot_core.activation.auto_gate` cho qua: mã KHOÁ (control + người duyệt) chưa khớp dòng ACTIVATE gần nhất, máy
    GIỮ KHOÁ còn hạn, năng lực ghi WRITE_OK, sản phẩm không đang DỪNG, worktree đường ghi sạch, product_core + múi giờ org
    đã đối chiếu dùng được. Ghi MỘT dòng ACTIVATE mang đủ 4 mã (handle `holder-auto`, source `holder_auto`, kèm mã trước
    → nay). KHÔNG gỡ dừng, KHÔNG nới trần cứng, KHÔNG đổi luật khoá nhiều máy. Trả {enabled, done, why}; người gọi dựng
    lại run khi done."""
    from autopilot_core import activation as CA
    out: dict = {"enabled": False, "done": False, "why": ""}
    b = run.bundle
    if not CA.auto_by_holder((b.policy or {}).get("activation")):
        out["why"] = "policy activation.auto_by_holder tắt — kích hoạt qua thư KICHHOAT"
        return out
    out["enabled"] = True
    from asa_autopilot import config
    act = CA.latest_activation(run.state)
    needs = "KICHHOAT" in command_needs(run.state, b)
    blockers: list = []
    if needs:
        if not b.timezone_verified:
            blockers.append("múi giờ org chưa đối chiếu với Apple — kích hoạt xong vẫn chỉ SHADOW")
        if b.core is None:
            blockers.append("product_core không dùng được — kích hoạt xong vẫn chỉ SHADOW"
                            + (f": {b.core_reason}" if getattr(b, "core_reason", "") else ""))
        wt = wt if wt is not None else write_path_state(code)
        if not wt.get("ok"):
            files = list(wt.get("dirty") or [])
            blockers.append("file đường ghi đang sửa dở / chưa commit"
                            + (": " + ", ".join(files[:5]) + (f" (+{len(files) - 5} file)" if len(files) > 5 else "")
                               if files else " (không đọc được trạng thái git)")
                            + " — commit (hoặc bỏ sửa) rồi máy mới tự kích hoạt cho bản đó")
        if not keys.get("approval"):
            blockers.append("máy giữ khoá thiếu khoá HMAC 'approval' — chạy `install --yes` để tạo")
    why = CA.auto_gate(holds_claim=bool(getattr(hold, "ok", False)),
                       write_ok=bool(wcap) and wcap.get("status") == WRITE_OK,
                       killed=bool(run.state.killed) or b.mode == M.Mode.OFF, needs=needs, blockers=blockers)
    if why:
        out["why"] = why
        return out
    prev = (act or {}).get("hashes") or {}
    append(ledger_dir, keys, [L.entry(
        M.LedgerEvent.ACTIVATE, product=code, hashes=dict(b.hashes), handle=CA.AUTO_HANDLE, source=CA.AUTO_SOURCE,
        via=CA.AUTO_SOURCE, people=activation_people(b.control),
        previous={k: str(prev.get(k) or "")[:12] for k in CA.HASH_KEYS} if prev else None,
        note=("Máy giữ khoá tự kích hoạt (policy activation.auto_by_holder — không qua thư KICHHOAT)"
              + (" — mã khoá đã đổi so với lần kích hoạt trước" if prev else " — lần kích hoạt đầu")))], now)
    out["done"] = True
    return out


def people_diff(old: Optional[dict], new: dict) -> list[str]:
    """Dòng 'thêm/bớt' theo từng vai giữa hai ảnh chụp activation_people; [] = không đổi."""
    out: list[str] = []
    for key, label in _PEOPLE_ROWS:
        a = {str(x) for x in ((old or {}).get(key) or [])}
        b = {str(x) for x in (new.get(key) or [])}
        if a == b:
            continue
        parts = ([f"thêm {', '.join(sorted(b - a))}"] if b - a else []) + \
                ([f"bớt {', '.join(sorted(a - b))}"] if a - b else [])
        out.append(f"{label}: " + "; ".join(parts))
    return out


def _people_block(act: Optional[dict], ctl: Optional[dict]) -> list[str]:
    """Phần NGƯỜI của thư KICHHOAT: người hiệu lực theo từng vai + thay đổi so với lần kích hoạt trước (khi dòng ACTIVATE
    có ảnh chụp người). Chỉ handle."""
    people = activation_people(ctl)
    out = ["", "Người theo cấu hình này (chỉ handle):"]
    out += [f"- {label}: {', '.join(people.get(key) or []) or '—'}" for key, label in _PEOPLE_ROWS]
    if act:
        prev = act.get("people") if isinstance(act.get("people"), dict) else None
        if prev is None:
            out.append("Thay đổi người so với lần kích hoạt trước: sổ không có ảnh chụp người của lần đó.")
        else:
            diff = people_diff(prev, people)
            out += (["Thay đổi người so với lần kích hoạt trước:"] + [f"- {x}" for x in diff]) if diff else \
                ["Thay đổi người so với lần kích hoạt trước: không đổi."]
    return out


def command_mail(code: str, verb: str, token: str, scope: dict, *, state: L.LedgerState, bundle: M.Bundle,
                 nl: bool = False) -> tuple[str, str]:
    """Thư cấp mã KICHHOAT / TIEPTUC. `nl` (hiểu câu tự nhiên đang bật — DESIGN v5): dặn thêm cách đồng ý / chạy lại
    bằng lời NGAY TRÊN thư này (máy tự dùng mã của chính thư đó; người gửi vẫn phải đủ bậc)."""
    from asa_autopilot.core import activation as A
    name = product_name(code)
    if verb == "KICHHOAT":
        act = A.latest_activation(state)
        subject = f"[{M.SUBJECT_TAG}-KICH-HOAT] {name} ({code}) — cấu hình chờ kích hoạt"
        body = [f"{name} ({code}) — cấu hình ASA Autopilot (control / người duyệt) khác lần kích hoạt trước nên máy "
                "đang ở chế độ chỉ báo cáo.",
                "Thay đổi (mã băm, 12 ký tự đầu): " + A.lock_diff((act or {}).get("hashes") if act else None,
                                                                  bundle.hashes),
                "Mã engine / policy mới áp NGAY không cần kích hoạt (lượt ghi đầu tự kiểm writer trước lệnh tăng chi).",
                *_people_block(act, bundle.control), "",
                f"KPI CPI {bundle.kpi_cpi} USD · ngân sách tháng {bundle.budget_month} USD · múi giờ {bundle.timezone}.",
                ("Lưu ý: sản phẩm đang DỪNG — kích hoạt không gỡ dừng, cần thêm TIEPTUC." if state.killed else ""),
                "", "Đồng ý chạy thật với cấu hình này: trả lời thư, dòng đầu tiên ghi đúng:",
                f"KICHHOAT {code} {token}",
                f"Mã dùng một lần, hết hạn {scope.get('expires_at')}.",
                ("Hoặc bấm Trả lời NGAY TRÊN THƯ NÀY và viết 'đồng ý' (người owner) — máy tự dùng mã của thư này; trả "
                 "lời ở thư khác hoặc câu chưa rõ thì máy hỏi lại, không kích hoạt." if nl else None)]
    else:
        subject = f"[{M.SUBJECT_TAG}-TIEPTUC] {name} ({code}) — sản phẩm đang DỪNG"
        body = [f"{name} ({code}) — ASA Autopilot đang DỪNG: {state.kill_reason or 'không rõ lý do'}.",
                "Kiểm tra nguyên nhân trước khi cho chạy lại. Cho chạy tiếp: trả lời thư, dòng đầu tiên ghi đúng:",
                f"TIEPTUC {code} {token}",
                f"Mã dùng một lần, hết hạn {scope.get('expires_at')}.",
                ("Hoặc bấm Trả lời ngay trên thư này và viết 'chạy lại' (owner / leader) — máy tự dùng mã của thư "
                 "này." if nl else None)]
    return subject, "\n".join(x for x in body if x is not None)


def mailbox_info(code: str) -> dict:
    """Hộp thư HIỆU LỰC của máy này cho ASA `code` (D6 — cả GỬI lẫn ĐỌC lệnh): nhãn của máy (.autopilot-runtime/
    machine.json → mailbox, chọn lúc `install --yes --mailbox <nhãn>`) → lùi về config/projects.json
    (asa_autopilot_mailbox, rồi uac_autopilot_mailbox). → {label, source, address, warning, ...}
    (autopilot_core.networks.effective_mailbox_info, gốc repo HIỆN HÀNH — gốc giả của selftest không đọc máy thật)."""
    try:
        from autopilot_core import networks as NET
        return dict(NET.effective_mailbox_info(code, CLAIM_NETWORK, root=paths.repo_root()))
    except Exception:  # noqa: BLE001 — lõi không đọc được: khai báo cũ trong projects.json
        try:
            reg = _registry()
            lab = reg.project_field_or_none("asa_autopilot_mailbox", code) or \
                reg.project_field_or_none("uac_autopilot_mailbox", code)
        except Exception:  # noqa: BLE001
            lab = None
        return {"label": lab or "", "source": "projects" if lab else "", "address": "", "warning": ""}


def bot_mailbox(code: str) -> Optional[str]:
    """NHÃN token hộp thư bot HIỆU LỰC của ASA Autopilot trên máy này (mailbox_info: machine.json → projects.json). Là
    nhãn của config/gmail-<nhãn>-credentials.json, KHÔNG phải địa chỉ — cần địa chỉ: bot_address()."""
    return mailbox_info(code).get("label") or None


def bot_address(code: str, *, why: Optional[list] = None) -> Optional[str]:
    """ĐỊA CHỈ email thật (chữ thường) của hộp thư bot — dùng khi so người gửi (verify_sender: thư từ chính hộp bot),
    nhận biên nhận (receipts.is_receipt) và gửi biên nhận TỚI chính hộp bot. Thứ tự: địa chỉ ghi trong machine.json
    (hộp của máy) → nhãn đã là một địa chỉ (có '@') → send_email.mailbox_address(nhãn) (Gmail users/me/profile — chỉ
    máy GIỮ khoá (ASA, MÃ), nhớ trong phiên). Không xác định được → None (`why` nhận lý do)."""
    from email.utils import parseaddr
    info = mailbox_info(code)
    label = info.get("label") or None
    if not label:
        if why is not None:
            why.append("chưa có hộp thư bot (machine.json → mailbox, hoặc asa_autopilot_mailbox / uac_autopilot_mailbox "
                       "trong config/projects.json)")
        return None
    addr0 = str(info.get("address") or "").strip().lower()
    if "@" in addr0:
        return addr0
    if "@" in label:
        addr = parseaddr(label)[1].strip().lower()
        return addr if "@" in addr else None
    if mail_backend(label) == "imap":
        try:
            return _imap_box(label).address()
        except BaseException as e:  # noqa: BLE001
            if why is not None:
                why.append(f"không đọc được chìa hộp thư nội bộ '{label}': {type(e).__name__}: {str(e)[:200]}")
            return None
    if not is_runner(code):
        if why is not None:
            why.append(f"địa chỉ của hộp thư bot '{label}' chỉ tra trên máy đang giữ khoá ASA {code} (Gmail profile)")
        return None
    try:
        import send_email as SE
        return SE.mailbox_address(label) or None
    except BaseException as e:  # noqa: BLE001 — SystemExit của send_email (token hỏng / hộp chưa gắn sản phẩm)
        if why is not None:
            why.append(f"không đọc được địa chỉ hộp thư bot '{label}': {type(e).__name__}: {str(e)[:200]}")
        return None


# ----------------------------------------------------------------------------------------------- ghi sổ kế hoạch
def record_plan(run: Run, keys: dict) -> None:
    ents: list[dict] = [L.entry(M.LedgerEvent.RUN_START, product=run.product, slot=run.slot.value,
                                day=run.today.isoformat(), mode=run.bundle.mode.value, commit=run.ctx.commit,
                                as_of=run.as_of.isoformat())]
    for wr in run.watch:
        if not (wr.metrics or {}).get("final", True):
            continue
        from asa_autopilot import watch as W
        ents.append(L.entry(M.LedgerEvent.WATCH_RESULT, product=run.product,
                            **W.ledger_fields(wr, run.state.actions.get(wr.action_id))))
    for a in run.actions:
        if run.state.actions.get(a.action_id, {}).get("state") == M.ActionState.APPROVED.value:
            continue            # việc đã duyệt: giữ trạng thái APPROVED trong sổ
        ents.append(L.entry(M.LedgerEvent.PROPOSED, product=run.product, action=a, state=a.state.value))
    if run.proposal:
        ents.append(L.entry(M.LedgerEvent.NOTIFIED, product=run.product, proposal_id=run.proposal["proposal_id"],
                            scope=run.proposal["scope"], usd=run.proposal["usd"]))
    for rv in run.kpi_reviews or []:
        for pr in rv.get("proposals") or []:
            ents.append(L.entry(M.LedgerEvent.NOTIFIED, product=run.product, proposal_id=pr["proposal_id"],
                                scope=pr["scope"], usd=0.0))
    if run.slot == M.Slot.MAIN:
        # SPEC v3 §D: dòng TEST_* của lượt theo dõi test (testing_asa.review) — một lần mỗi ngày ở lượt chính
        for e in run.test_lines or []:
            e = dict(e)
            ev = e.pop("event", None)
            e.pop("product", None)
            if ev:
                ents.append(L.entry(ev, product=run.product, **e))
    append(run.ledger_dir, keys, ents, run.now)


def _record_after(run: Run, keys: dict) -> None:
    """Sau execute: ROLLED_BACK cho action cha của lệnh hoàn đã áp; HUMAN_EDIT/đối soát; bộ nhớ; RUN_DONE."""
    from asa_autopilot import memory as MEM
    ents: list[dict] = []
    by_id = {a.action_id: a for a in run.actions}
    for r in run.results:
        a = by_id.get(r.action_id)
        if a is None or r.state not in (M.ActionState.EXECUTED, M.ActionState.ALREADY_APPLIED):
            continue
        if a.parent_action_id and (a.rule_id in M.ROLLBACK_RULES):
            ents.append(L.entry(M.LedgerEvent.ROLLED_BACK, product=run.product, action_id=a.parent_action_id,
                                rolled_back_by=a.action_id))
    append(run.ledger_dir, keys, ents, run.now)
    run.lines, run.state = load_state(run.ledger_dir, run.now, run.ledger_key)
    rec = reconcile_run(run)
    ents = []
    for h in rec.get("human_edits", []):
        ents.append(L.entry(M.LedgerEvent.HUMAN_EDIT, product=run.product, entity_key=h.get("entity_key"),
                            field=h.get("field"), changed_at=h.get("ts"), old=h.get("old"), new=h.get("new"),
                            modified_by=h.get("modified_by")))
    removed = rec.get("bot_remove") or []
    ents.append(L.entry(M.LedgerEvent.RECONCILE, product=run.product, ok=bool(rec.get("ok")),
                        bot_without_ledger=len(rec.get("bot_without_ledger", [])),
                        ledger_without_apple=len(rec.get("ledger_without_apple", [])),
                        **({"bot_remove": len(removed)} if removed else {})))
    late = [b for b in (rec.get("bot_without_ledger") or []) if isinstance(b, dict) and b.get("former_late")]
    if not rec.get("ok"):
        why = ("tài khoản máy có thao tác XOÁ trên Apple (máy không bao giờ xoá) — dừng tới khi người kiểm" if removed
               else "bot của máy giữ khoá TRƯỚC còn ghi sau lúc bàn giao sổ (hai máy cùng ghi?) — dừng tới khi người "
                    "kiểm" if late
               else "đối soát sổ ↔ change history lệch — dừng tới khi người kiểm")
        ents.append(L.entry(M.LedgerEvent.KILL, product=run.product, source="reconcile", reason=why))
    append(run.ledger_dir, keys, ents, run.now)
    run.lines, run.state = load_state(run.ledger_dir, run.now, run.ledger_key)
    if not rec.get("ok"):
        # khoá = dòng KILL đối soát VỪA ghi (hoặc băm khoản lệch): lần lệch thứ hai trong ngày (sau TIEPTUC) có khoá mới
        text = "Đối soát sổ ↔ change history lệch — sản phẩm DỪNG"
        if removed:
            text = (f"P1 — tài khoản máy có {len(removed)} thao tác XOÁ trên Apple ("
                    + "; ".join(f"{x.get('entity_key')}: {x.get('signal')}" for x in removed[:5])
                    + ") trong khi máy không bao giờ xoá — sản phẩm DỪNG; kiểm ai dùng chìa API của máy")
        elif late:
            # SAFETY-9: máy cũ VẪN ghi sau bàn giao — sổ máy này không biết các thay đổi đó (trần luỹ kế, cooldown sai)
            text = (f"P1 — bot của máy giữ khoá TRƯỚC còn ghi {len(late)} thay đổi SAU lúc bàn giao sổ ("
                    + "; ".join(sorted({str(x.get('entity_key') or '?') for x in late})[:5])
                    + ") — máy cũ có thể vẫn đang chạy sản phẩm này (hoặc ai đó dùng chìa ghi của nó). Sản phẩm DỪNG: "
                      "gỡ lịch trên máy cũ (run.py uninstall --yes), kiểm chìa ghi, rồi TIEPTUC")
        run.alerts.append({"kind": "DOI_SOAT", "text": text, "urgent": True,
                           **({"priority": "P1"} if removed or late else {}),
                           "subject": _reconcile_subject(run.state, rec)})
    new_mem = MEM.derive(run.state, run.bundle)
    run.memory_changes = memory_diff(run.memory, new_mem)
    payload = _jsonable(new_mem)
    if payload != (run.state.memory or {}):
        append(run.ledger_dir, keys, [L.entry(M.LedgerEvent.MEMORY_UPDATE, product=run.product, payload=payload)],
               run.now)
    run.memory = new_mem
    append(run.ledger_dir, keys, [L.entry(M.LedgerEvent.RUN_DONE, product=run.product, slot=run.slot.value,
                                          day=run.today.isoformat())], run.now)
    run.lines, run.state = load_state(run.ledger_dir, run.now, run.ledger_key)


def memory_diff(old: Optional[M.Memory], new: Optional[M.Memory]) -> list[str]:
    if new is None:
        return []
    old = old or M.Memory()
    out: list[str] = []
    for k, v in sorted((new.tuned or {}).items()):
        if (old.tuned or {}).get(k) != v:
            out.append(f"Tự chỉnh {k} = {v} (trong dải policy)")
    for r, until in sorted((new.disabled_rules or {}).items()):
        if r not in (old.disabled_rules or {}):
            out.append(f"Tự tắt luật {r} tới {until} (tỉ lệ HOÀN cao)")
    for k, v in sorted((new.bid_floor or {}).items()):
        if (old.bid_floor or {}).get(k) != v:
            out.append(f"Sàn bid nhớ {k} = {v} USD")
    for k, v in sorted((new.elasticity or {}).items()):
        if (old.elasticity or {}).get(k) != v:
            out.append(f"Độ co giãn install theo bid ô {k} = {v}")
    return out


def reconcile_run(run: Run) -> dict:
    """Đối soát; chỉ xét thay đổi của bot SAU lần kích hoạt đầu (trước đó máy chưa ghi gì — không phải lệch)."""
    from asa_autopilot import reconcile as RC
    try:
        res = RC.reconcile(run.facts, run.state, run.bundle)
    except Exception as e:  # noqa: BLE001 — đọc lỗi = coi như lệch
        res = {"ok": False, "bot_without_ledger": [{"reason": f"đối soát lỗi: {e}"}], "ledger_without_apple": [],
               "human_edits": []}
    acts = [clock.parse_ts(a.get("ts")) for a in (run.state.activations or [])]
    acts = [t for t in acts if t is not None]
    first = min(acts) if acts else None
    kept, before = [], []
    for b in res.get("bot_without_ledger", []):
        t = clock.parse_ts(b.get("ts")) if b.get("ts") else None
        if first is None or (t is not None and t < first):
            before.append(b)
        else:
            kept.append(b)
    res["bot_without_ledger"] = kept
    res["bot_before_activation"] = before
    # SPEC v3 I1 tầng 5: thao tác XOÁ của tài khoản máy (sau lần kích hoạt đầu) → lệch → DỪNG + cảnh báo khẩn P1
    rm_kept, rm_before = [], []
    for b in res.get("bot_remove", []) or []:
        t = clock.parse_ts(b.get("ts")) if b.get("ts") else None
        (rm_before if first is not None and t is not None and t < first else rm_kept).append(b)
    res["bot_remove"] = rm_kept
    res["bot_remove_before_activation"] = rm_before
    res["ok"] = not kept and not res.get("ledger_without_apple") and not rm_kept
    run.reconcile = res
    return res


# ----------------------------------------------------------------------------------------------- ghi (execute)
def _client_for(run: Run, *, fake: bool, client: Any = None) -> Any:
    if client is not None:
        return client
    if fake:
        from asa_autopilot.fake_client import FakeAsaClient
        return FakeAsaClient.from_facts(run.facts)
    import asa_update
    cap_client = (getattr(run, "write_cap", None) or {}).get("_client")
    if cap_client is not None:
        return cap_client                    # client đã kiểm /acls ở write_capability (cùng chìa, cùng org)
    found = asa_update.discover_write_key(run.bundle.org_id)       # D7: .secrets riêng org > mặc định > config/
    creds = found["path"] or asa_update.write_credentials_path(paths.secrets_dir(), run.bundle.org_id)
    return asa_update.HttpAsaClient(creds, run.bundle.org_id)


# ----------------------------------------------------------------------------------------------- năng lực ghi (D7)
WRITE_OK = "WRITE_OK"
NO_WRITE_KEY = "NO_WRITE_KEY"
READ_ONLY_KEY = "READ_ONLY_KEY"
KEY_ORG_UNSEEN = "KEY_ORG_UNSEEN"
NO_HMAC = "NO_HMAC"
NOT_HOLDER = "NOT_HOLDER"
WRITE_CAPS = (WRITE_OK, NO_WRITE_KEY, READ_ONLY_KEY, KEY_ORG_UNSEEN, NO_HMAC, NOT_HOLDER)
KEY_CAPS = (NO_WRITE_KEY, READ_ONLY_KEY, KEY_ORG_UNSEEN)        # lỗi CHÌA ghi → giữ thư KICHHOAT (kichhoat_key_hold)
NEED_KEYS = ("ledger", "approval", "permit")                    # khoá HMAC của máy mà lượt ghi cần


def _cap(status: str, code: str, org: str, detail: str, **kw: Any) -> dict:
    m = machine_label()
    lines = {
        WRITE_OK: f"Máy {m} ghi được lên Apple Ads cho org {org}: {detail}",
        NOT_HOLDER: f"Máy {m} không giữ khoá ASA {code} ({detail}) — chỉ báo cáo, không ghi Apple",
        NO_HMAC: f"Máy {m} thiếu khoá HMAC của máy ({detail}) — chạy install --yes để tự sinh; chỉ báo cáo",
        NO_WRITE_KEY: f"Máy {m} không có chìa ghi Apple Ads cho org {org} ({detail}) — chỉ báo cáo",
        READ_ONLY_KEY: f"Máy {m}: chìa ghi cho org {org} chỉ có quyền ĐỌC ({detail}) — chỉ báo cáo",
        KEY_ORG_UNSEEN: f"Máy {m}: chìa ghi chưa dùng được cho org {org} ({detail}) — chỉ báo cáo",
    }
    return {"status": status, "detail": detail, "org": org, "line": lines[status], **kw}


def write_capability(code: str, *, hold: Any = None, keys: Optional[dict] = None, client: Any = None,
                     fake: bool = False, client_factory: Any = None, probe: bool = True,
                     record_me: bool = True) -> dict:
    """NĂNG LỰC GHI của máy này cho sản phẩm (D7) — tính TRƯỚC khi lập kế hoạch:
      NOT_HOLDER (không giữ khoá ASA MÃ) · NO_HMAC (thiếu khoá HMAC của máy) · NO_WRITE_KEY (không tìm được chìa ghi,
      hoặc mơ hồ) · KEY_ORG_UNSEEN (chìa không thấy org / không kiểm được) · READ_ONLY_KEY (/acls: chỉ vai trò đọc) ·
      WRITE_OK.
    Khác WRITE_OK → chế độ hiệu lực tối đa SHADOW (build_run), một dòng rõ trong báo cáo/preflight, mã thoát 0, KHÔNG
    MAT_PHANH hằng ngày (không lệnh nào tới writer). WRITE_OK + chìa thật → GET /me ghi userId vào cache bot_user_ids
    (config.record_bot_user_ids — không ghi control). `client` tiêm (selftest / client giả): kiểm qua chính client đó;
    `client_factory(creds, org)` thay HttpAsaClient (selftest, không mạng). Không bao giờ đọc/in nội dung chìa."""
    import asa_update
    try:
        org = str(asa_update.product_spec(code)["org_id"])
    except Exception as e:  # noqa: BLE001
        return _cap(NO_WRITE_KEY, code, "?", f"không đọc được org của sản phẩm: {e}"[:200])
    if fake:
        return _cap(WRITE_OK, code, org, "client GIẢ (chạy khô, không đụng Apple)", source="fake")
    hold = hold if hold is not None else claim_hold(code)
    if not getattr(hold, "ok", False):
        return _cap(NOT_HOLDER, code, org, str(getattr(hold, "reason", "") or "không giữ khoá")[:200])
    keys = keys if keys is not None else load_keys()
    miss = [n for n in NEED_KEYS if not (keys or {}).get(n)]
    if miss:
        return _cap(NO_HMAC, code, org, "thiếu " + ", ".join(miss))
    if client is not None:
        verify = getattr(client, "verify_org_access", None)
        if not callable(verify):
            if getattr(client, "is_fake", False) is True:
                return _cap(WRITE_OK, code, org, "client giả (không có phép kiểm)", source="client")
            return _cap(KEY_ORG_UNSEEN, code, org, f"client {type(client).__name__} không có phép kiểm chìa thấy org")
        try:
            verify()
        except Exception as e:  # noqa: BLE001 — không kiểm được = chưa dùng được (fail-closed)
            return _cap(KEY_ORG_UNSEEN, code, org, f"{type(e).__name__}: {getattr(e, 'body', '') or e}"[:200])
        roles = _roles_of(client)
        if asa_update.key_read_only(roles):
            return _cap(READ_ONLY_KEY, code, org, "vai trò " + ", ".join(roles or []), roles=roles)
        return _cap(WRITE_OK, code, org, "client tiêm vào thấy org", source="client", roles=roles)
    found = asa_update.discover_write_key(org)
    if found.get("path") is None:
        return _cap(NO_WRITE_KEY, code, org, found.get("error") or "không có chìa", candidates=found.get("candidates"))
    path = Path(found["path"])
    base = {"key": path.name, "source": found.get("source")}
    if not probe:
        return _cap(WRITE_OK, code, org, f"chìa {path.name} ({found.get('source')}) — chưa hỏi Apple", **base)
    try:
        cl = (client_factory or asa_update.HttpAsaClient)(path, org)
        cl.verify_org_access()
    except asa_update.KeyOrgUnseen as e:
        return _cap(KEY_ORG_UNSEEN, code, org, f"chìa {path.name} không thấy org: {e.body}"[:240], **base)
    except Exception as e:  # noqa: BLE001 — lỗi tạm / chìa hỏng: lượt này không ghi (fail-closed)
        return _cap(KEY_ORG_UNSEEN, code, org, f"không kiểm được chìa {path.name}: {type(e).__name__}: "
                                               f"{getattr(e, 'body', '') or e}"[:240], **base)
    roles = _roles_of(cl)
    if asa_update.key_read_only(roles):
        return _cap(READ_ONLY_KEY, code, org, f"chìa {path.name}: vai trò {', '.join(roles or [])}", roles=roles,
                    **base)
    uids: list[str] = []
    if record_me:
        try:
            uid = cl.me_user_id() if callable(getattr(cl, "me_user_id", None)) else None
            if uid:
                from asa_autopilot import config
                config.record_bot_user_ids(org, [uid])
                uids = [uid]
        except Exception:  # noqa: BLE001 — /me lỗi không chặn ghi (đối soát dùng control + cache cũ)
            uids = []
    return _cap(WRITE_OK, code, org, f"chìa {path.name} ({found.get('source')}) thấy org"
                + (f", vai trò {', '.join(roles)}" if roles else ""), roles=roles, user_ids=uids, _client=cl, **base)


def _roles_of(client: Any) -> Optional[list]:
    f = getattr(client, "org_roles", None)
    if not callable(f):
        return None
    try:
        r = f()
        return [str(x) for x in r] if isinstance(r, (list, tuple)) else None
    except Exception:  # noqa: BLE001
        return None


def cap_public(cap: Optional[dict]) -> Optional[dict]:
    """Bản in được của write_capability (bỏ đối tượng client)."""
    return {k: v for k, v in cap.items() if not str(k).startswith("_")} if isinstance(cap, dict) else None


def write_key_status(code: str, *, runner: bool, client_factory: Any = None) -> tuple[list[str], list[str]]:
    """Preflight chìa GHI của sản phẩm → (dòng OK, dòng THIẾU). Chọn file như _client_for (asa_update.
    discover_write_key: .secrets riêng org > mặc định > config/asa-write-*-credentials.json khớp orgId — chỉ đọc
    orgId). `runner` (= máy giữ khoá ASA MÃ): hỏi Apple chìa có thấy org không + vai trò (GET /acls, cùng profile
    writer dùng). `client_factory` (creds, org) → client: selftest tiêm client giả, không mạng."""
    import asa_update
    try:
        org = asa_update.product_spec(code)["org_id"]
    except asa_update.Refused as e:
        return [], [f"Không chọn được chìa ghi: {e}"]
    found = asa_update.discover_write_key(org)
    per_org = M.WRITE_CREDENTIALS_ORG_FILE.format(org=org)
    if found.get("path") is None:
        return [], [f"Thiếu chìa API ghi (Read & Write) cho org {org}: {found.get('error')}"]
    creds = Path(found["path"])
    basis = {"secrets-org": "riêng org", "secrets-default": f"mặc định — không có {per_org}",
             "config": "config/ khớp orgId"}.get(found.get("source"), found.get("source") or "?")
    if not runner:
        return [f"Chìa ghi cho org {org}: {creds.name} ({basis}); quyền thấy org chỉ kiểm trên máy giữ khoá ASA {code}"], []
    try:
        cl = (client_factory or asa_update.HttpAsaClient)(creds, org)
        cl.verify_org_access()
    except asa_update.KeyOrgUnseen as e:
        return [], [f"Chìa ghi {creds.name} ({basis}) KHÔNG thấy org {org}: {e.body} — mọi lệnh ghi bị từ chối "
                    f"KEY_ORG_UNSEEN; cần chìa Read & Write cấp trong org này, đặt tên {per_org}"]
    except Exception as e:  # noqa: BLE001 — không kiểm được = chưa sẵn sàng (không coi là thấy)
        return [], [f"Không kiểm được chìa ghi {creds.name} có thấy org {org}: {type(e).__name__}: {e}"]
    roles = _roles_of(cl)
    if asa_update.key_read_only(roles):
        return [], [f"Chìa ghi {creds.name} ({basis}) chỉ có quyền ĐỌC trong org {org} ({', '.join(roles or [])}) — "
                    "máy chỉ báo cáo (READ_ONLY_KEY); cần chìa vai trò API Campaign Manager / Account Manager"]
    return [f"Chìa ghi cho org {org}: {creds.name} ({basis}) — thấy org (GET /acls, profile "
            f"{getattr(cl, 'profile', '?')}" + (f", vai trò {', '.join(roles)}" if roles else "") + ")"], []


# Lý do writer từ chối vì NĂNG LỰC của profile API / thực thể (không phải vì dữ liệu hay guard): lệnh phanh bị từ chối
# kiểu này sẽ bị từ chối lại MỖI NGÀY — ô đó mất phanh tự động cho tới khi người xử lý. KEY_ORG_UNSEEN: chìa ghi
# không thấy org của sản phẩm; NO_CREDENTIALS: thiếu/không mở được file chìa ghi; KEY_ORG_UNVERIFIED: không xác nhận
# được chìa thấy org (Apple từ chối chắc chắn, client không có phép kiểm) — mọi lệnh bị từ chối tới khi người cấp/sửa
# chìa đúng org (executor._org_gate kiểm một lần trước vòng lệnh; writer._check_key_org kiểm lại từng lệnh).
BRAKE_REFUSALS = ("UNSUPPORTED_ON_PROFILE", "BID_STRATEGY_NOT_MANUAL", "WRITE_UNPROVEN", "KEY_ORG_UNSEEN",
                  "NO_CREDENTIALS", "KEY_ORG_UNVERIFIED")


def brake_unavailable_alert(actions: list[M.Action], results: list[M.ExecResult]) -> Optional[dict]:
    """Cảnh báo khẩn MAT_PHANH khi lệnh KHÔNG tăng chi (phanh/giảm) bị writer từ chối vì năng lực profile (vd CPA goal
    trên v1, ad group không MANUAL_CPT). Không có ⇒ None. Chữ tất định (đếm + loại + tối đa 5 thực thể)."""
    by_id = {a.action_id: a for a in actions}
    hits: list[tuple[str, str]] = []
    for r in results or []:
        w = r.write
        why = getattr(w, "refused_reason", "") if w is not None else ""
        # Apple từ chối CHẮC CHẮN (4xx: payload/trường đổi, thực thể khoá…) lệnh phanh: lặp lại mỗi ngày như từ chối vì
        # năng lực profile — ô đó mất phanh tự động, không được im lặng
        apple_reject = r.state == M.ActionState.FAILED and str(why or "").startswith("HTTP_4")
        if not ((r.state == M.ActionState.REFUSED and why in BRAKE_REFUSALS) or apple_reject):
            continue
        a = by_id.get(r.action_id)
        if a is None or a.direction == M.Direction.UP:
            continue
        hits.append((why, f"{a.entity.key()}·{getattr(a.field, 'value', a.field)}"))
    if not hits:
        return None
    reasons = sorted({h[0] for h in hits})
    sample = ", ".join(h[1] for h in hits[:5]) + (f" (+{len(hits) - 5})" if len(hits) > 5 else "")
    return {"kind": "MAT_PHANH", "urgent": True, "subject": "|".join(reasons + sorted({h[1] for h in hits})),
            "text": f"{len(hits)} lệnh phanh/giảm bị writer từ chối vì năng lực profile API, chìa ghi không dùng được "
                    f"cho org, hoặc Apple từ chối chắc chắn ({', '.join(reasons)}) — "
                    f"các thực thể này KHÔNG còn phanh tự động, cần người xử lý: {sample}"}


def execute_run(run: Run, *, keys: dict, client: Any = None, fake: bool = False,
                only: Optional[set] = None, record: bool = True,
                worktree_ok: Optional[bool] = None, sleep: Any = None) -> list[M.ExecResult]:
    """Ghi các action AUTO/APPROVED qua executor. `only`: tập action_id được phép chạy (lượt poll chạy việc đã duyệt)."""
    from asa_autopilot import executor as X
    if record:
        record_plan(run, keys)
        run.lines, run.state = load_state(run.ledger_dir, run.now, run.ledger_key)
    todo = [a for a in run.actions if a.state in (M.ActionState.PROPOSED, M.ActionState.APPROVED)
            and (only is None or a.action_id in only)]
    cl = _client_for(run, fake=fake, client=client)
    if worktree_ok is None and not fake:
        run.worktree = write_path_state(run.product)
        wt_ok, wt_dirty = bool(run.worktree.get("ok")), list(run.worktree.get("dirty") or [])
    else:
        wt_ok, wt_dirty = (True if worktree_ok is None else bool(worktree_ok)), []
    gctx = _guard_context(run, runner_ok=run.ctx.is_runner or fake, worktree_ok=wt_ok, worktree_dirty=wt_dirty)
    gctx.plan_actions = list(run.actions)
    run.results = X.execute(todo, bundle=run.bundle, ctx=run.ctx, gctx=gctx, client=cl, ledger_dir=run.ledger_dir,
                            keys=keys, now=run.now, sleep=sleep, verify_chain=run.ledger_key is not None)
    st = {r.action_id: r for r in run.results}
    for a in run.actions:
        r = st.get(a.action_id)
        if r is not None:
            a.state = r.state
    if any(r.state in (M.ActionState.UNKNOWN, M.ActionState.READBACK_MISMATCH) for r in run.results):
        run.alerts.append({"kind": "DOC_LAI", "text": "Đọc lại sau khi ghi lệch / không xác định — sản phẩm DỪNG",
                           "urgent": True, "subject": _readback_subject(run.results)})
    brake = brake_unavailable_alert(run.actions, run.results)
    if brake:
        run.alerts.append(brake)
    was_killed = bool(getattr(run.state, "killed", False))
    if record:
        _record_after(run, keys)
    now_killed = bool(getattr(run.state, "killed", False))
    if now_killed and not was_killed:
        # DUNG luôn được lập (khoá kill:<sự kiện>:<seq>); send_urgent_alerts chỉ nén nó khi cảnh báo DOC_LAI/DOI_SOAT
        # của chính lượt này THỰC SỰ được gửi mới (chưa gửi hôm nay) — đã gửi trước đó thì DUNG vẫn đi.
        cover = [alert_key(a) for a in run.alerts if a.get("kind") in ("DOC_LAI", "DOI_SOAT") and a.get("urgent")]
        dung = {"kind": "DUNG", "text": f"Máy vừa DỪNG sản phẩm trong lượt này: {run.state.kill_reason or ''}",
                "urgent": True, "subject": _kill_subject(run.state)}
        if cover:
            dung["covered_by"] = cover
        run.alerts.append(dung)
    return run.results


# G05 (D5, 14/11/2026): chỉ xét file "ĐƯỜNG GHI" (mã engine UAC/ASA/lõi, writer, send_email, overhead,
# config/*autopilot*.json, projects.json, control + product_core của sản phẩm) đang sửa dở / chưa theo dõi — tập ở
# config.write_path_state. docs, dữ liệu kéo về, báo cáo, sổ, .claude/ KHÔNG làm "bẩn". Bẩn → lượt đó chỉ giảm/phanh/
# DUNG, báo cáo nêu tên file. Không còn ràng buộc commit lúc kích hoạt.
def write_path_state(code: str) -> dict:
    """config.write_path_state(code) — lỗi → {"ok": False, "dirty": [], "error": …} (fail-closed: chỉ phanh/giảm)."""
    try:
        from asa_autopilot import config
        return config.write_path_state(code)
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "dirty": [], "error": f"{type(e).__name__}: {e}"[:300]}


def _worktree_ok(code: Optional[str] = None) -> bool:
    """TÊN CŨ: không file đường ghi nào của `code` đang sửa dở (write_path_state). Không có mã → False."""
    return bool(code) and bool(write_path_state(code).get("ok"))


# ----------------------------------------------------------------------------------------------- hộp thư nội bộ (IMAP)
def mail_backend(label: Any) -> str:
    """"imap" (mail nội bộ: config/mail-imap-<nhãn>-credentials.json có trên máy) hoặc "gmail" (đường cũ)."""
    try:
        from autopilot_core import imapbox as IB
        return IB.backend_for(label, Path(paths.repo_root()))
    except Exception:  # noqa: BLE001 — không phân giải được: đường Gmail cũ
        return "gmail"


def _imap_box(label: str) -> Any:
    from autopilot_core import imapbox as IB
    return IB.ImapBox.open(label, Path(paths.repo_root()))


def imap_auth_problems(code: str, *, box: Any = None) -> tuple[list, list]:
    """(vấn đề chặn, thông tin) về Authentication-Results của hộp thư NỘI BỘ — chỉ khi nhãn hộp dùng mail nội bộ. Máy chủ nhận
    KHÔNG ghi Authentication-Results → engine từ chối MỌI lệnh qua thư (kể cả DUNG): vấn đề."""
    label = bot_mailbox(code)
    if box is None and (not label or mail_backend(label) != "imap"):
        return [], []
    try:
        r = (box or _imap_box(label)).auth_probe()
    except BaseException as e:  # noqa: BLE001
        return [], [f"Không đo được Authentication-Results của hộp thư nội bộ ({type(e).__name__}) — lượt chạy sau thử lại."]
    if not r.get("checked"):
        return [], ["Hộp thư nội bộ chưa có thư nào từ người khác trong 30 ngày nên chưa đo được máy chủ có ghi "
                    "Authentication-Results không — nhờ một người trong công ty gửi thư tới hộp bot rồi chạy "
                    f"`{R.py_cmd()} scripts/autopilot_core/imapbox.py probe --account {label}`."]
    if not r.get("with_auth"):
        return [f"Máy chủ thư nội bộ KHÔNG ghi Authentication-Results vào {r['checked']} thư đến gần nhất — engine sẽ từ "
                "chối MỌI lệnh qua thư (kể cả DUNG). Quản trị máy chủ thư phải bật ghi header này, hoặc đổi nhãn hộp về "
                "Gmail (xoá config/mail-imap-<nhãn>-credentials.json)."], []
    if not r.get("with_pass"):
        return [], ["Thư đến có Authentication-Results nhưng chưa thấy dkim/spf/dmarc=pass — lệnh của người có thể vẫn bị từ "
                    "chối (kiểm DKIM/SPF của người gửi)."]
    return [], []


def _headers_dict(ah: Any) -> dict:
    """Bảng header cho InboundMail.headers từ send_email.auth_headers*: CHỈ header CÓ trong thư (bản đầu từ trên xuống).
    `auth_headers*` khởi tạo mọi tên header xác thực với danh sách RỖNG — gom cả khoá rỗng làm header người gửi của máy
    (send_email.SENDER_HEADER) "có mặt" ở MỌI thư và verify_sender bỏ HẾT lệnh email ("thư do máy dựng"). Lỗi này đã làm mọi lệnh
    qua thư của ASA bị từ chối (16/11/2026)."""
    return {k: vals[0] for k, vals in (ah or {}).items() if isinstance(vals, list) and vals and k != "dkim_domains"}


def _fetch_mail_imap(code: str, label: str, *, since_hours: int, why: Optional[list], box: Any = None) -> Optional[list]:
    """fetch_mail trên mail nội bộ: cùng dạng InboundMail như đường Gmail (header xác thực trên cùng, luồng, In-Reply-To /
    References thô). None = không đọc được (`why` nhận lý do)."""
    from asa_autopilot.core import commands as C
    try:
        box = box or _imap_box(label)
        since = utcnow() - timedelta(hours=max(24, int(since_hours)))
        out = []
        for uid in box.list_inbox(since, limit=50):
            d = box.fetch(uid)
            hdrs = _headers_dict(d["auth"])
            ars = d["auth_results"]
            out.append(C.InboundMail(from_addr=d["from_addr"], subject=d["subject"], text=d["text"], html="", headers=hdrs,
                                     message_id=d["message_id"], auth_results=ars[0] if ars else None,
                                     thread_id=d["thread_id"], in_reply_to=d["in_reply_to"], references=d["references"]))
        return out
    except BaseException as e:  # noqa: BLE001 — ImapBoxError / MailError (SystemExit) / lỗi mạng
        if why is not None:
            why.append(f"{type(e).__name__}: {str(e)[:300]}")
        return None


# ----------------------------------------------------------------------------------------------- lệnh email
def fetch_mail(code: str, *, since_hours: int = 48, why: Optional[list] = None) -> Optional[list]:
    """Đọc thư mới của hộp thư bot qua Gmail API của scripts/send_email.py (chỉ runner). None = không đọc được
    (`why` nhận lý do) — lượt theo lịch khi đó CHỈ phanh/giảm + cảnh báo P1 (cycle → build_run(mailbox_problem))."""
    from asa_autopilot.core import commands as C
    try:
        import send_email as SE
    except Exception as e:  # noqa: BLE001
        if why is not None:
            why.append(f"không nạp được send_email.py: {type(e).__name__}: {e}")
        return None
    mailbox = bot_mailbox(code)
    if not mailbox:
        if why is not None:
            why.append("chưa khai hộp thư bot (asa_autopilot_mailbox / uac_autopilot_mailbox) trong config/projects.json")
        return None
    if mail_backend(mailbox) == "imap":
        return _fetch_mail_imap(code, mailbox, since_hours=since_hours, why=why)
    prev = SE._ACCOUNT
    SE._ACCOUNT = mailbox
    try:
        q = f"newer_than:{max(1, since_hours // 24)}d -from:me"
        ids = [m["id"] for m in SE._api("GET", "messages", params={"q": q, "maxResults": 50}).get("messages", [])]
        out = []
        for mid in ids:
            m = SE._api("GET", f"messages/{mid}", params={"format": "full"})
            v = SE.message_view(m)
            ah = SE.auth_headers(m)
            hdrs = _headers_dict(ah)
            # CHỈ header Authentication-Results trên cùng (do máy chủ nhận của hộp thư bot thêm vào). Bản phía dưới
            # có thể do người gửi tự chèn ("dkim=pass" giả) — không ghép vào.
            ars = [x for x in (ah.get("Authentication-Results") or []) if str(x).strip()]
            # Ràng buộc luồng cho câu trả lời tự nhiên (nlmail / nl_intent.bind_thread): luồng Gmail + In-Reply-To +
            # References thô (đọc thẳng từ header thư, không qua bộ lọc header xác thực)
            out.append(C.InboundMail(from_addr=v.get("from", ""), subject=v.get("subject", ""), text=v.get("text", ""),
                                     html="", headers=hdrs, message_id=v.get("messageId") or mid,
                                     auth_results=ars[0] if ars else None, thread_id=str(v.get("threadId") or ""),
                                     in_reply_to=SE._header(m, "In-Reply-To"), references=SE._header(m, "References")))
        return out
    except BaseException as e:  # noqa: BLE001 — SystemExit của send_email khi thiếu quyền / token hết hạn
        if why is not None:
            why.append(f"{type(e).__name__}: {str(e)[:300]}")
        return None
    finally:
        SE._ACCOUNT = prev


def _approvers_file() -> dict:
    p = paths.secrets_dir() / M.APPROVERS_FILE
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def _mail_hash(mail: Any) -> str:
    return hashlib.sha256(f"{mail.message_id}|{mail.from_addr}|{mail.subject}".encode("utf-8")).hexdigest()[:24]


class _NLCmd:
    """Lệnh dựng từ câu trả lời NGÔN NGỮ TỰ NHIÊN đã qua kiểm tất định (nl_intent.interpret_reply) — đi CÙNG đường
    áp với lệnh cú pháp cứng (xác minh người gửi, bậc duyệt, sổ). Mã HMAC KHÔNG đến từ thư: Python tự tính từ phạm vi
    trong sổ lúc áp ("mã ngầm") nên mã một lần / hạn / phạm vi giữ nguyên. `amend_pct`: trần mới (% ngân sách) — chỉ
    được THẤP hơn đề xuất gốc (nl_intent.is_safer đã kiểm), guard đo lại khi chạy. `via` (N-f): rules | llm.
    `issue_id`: KICHHOAT — nonce của ĐÚNG thư cấp mã người viết trả lời (chỉ lượt cấp đó, còn hiệu lực)."""

    def __init__(self, verb: str, args: list, *, nl_verb: str, amend_pct: Optional[float] = None,
                 source: str = "llm", via: str = "rules", excerpt: str = "", issue_id: Optional[str] = None) -> None:
        self.verb, self.args, self.raw, self.network = verb, list(args), "nl", None
        self.nl_verb, self.amend_pct, self.source = nl_verb, amend_pct, source
        self.via, self.excerpt, self.issue_id = via, excerpt, issue_id


VETO_VERBS = ("DUYET", "TIEPTUC", "KICHHOAT", "TEST")   # bị bỏ khi cùng thư có ý dừng / không tăng (stop_prepass)
NL_RESUME_STALE = ("xác nhận TIẾP TỤC không áp: sản phẩm đã bị DỪNG lại sau lúc viết thư (hoặc không còn dừng) — máy "
                   "KHÔNG gỡ lần dừng mới; muốn chạy tiếp: trả lời 'chạy lại' trên thư báo dừng mới nhất")


def _cmd_mine(cmd: Any, code: str, subject: str = "") -> bool:
    """Lệnh ASA nhắm sản phẩm này: DUYET/TUCHOI mã đề xuất AS-<MÃ>-…; DUNG/TIEPTUC/KICHHOAT <MÃ>|ALL — trừ lệnh của
    network khác ("DUNG ZZ GG", luồng [UAC-…]) theo đúng bộ lọc process_commands dùng để nhận lệnh."""
    from asa_autopilot import config
    from autopilot_core import networks as NET
    a0 = str(cmd.args[0] if getattr(cmd, "args", None) else "").upper()
    if getattr(cmd, "network", None) and cmd.network != config.CORE_NETWORK:
        return False
    try:
        if not NET.command_for(config.CORE_NETWORK, cmd.verb, target=a0 or None, subject=subject):
            return False
    except Exception:  # noqa: BLE001 — không xác định được network: coi như của mình (phía an toàn: lọc dừng)
        pass
    if cmd.verb in ("DUYET", "TUCHOI", "HOAN"):
        return a0.startswith(f"{M.ACTION_PREFIX}-{code}-".upper())
    return a0 in (code.upper(), "ALL")


def _is_test_cmd(cmd: Any, lines: Iterable[dict], code: str) -> bool:
    """Lệnh của vòng đời test ASA (SPEC v3 §D.2): TEST, HOAN <test_id>, DUYET / TUCHOI <test_id> (đuôi 9000–9999).
    Mã đề xuất KHÁC đã gửi thư (dòng NOTIFIED — vd phiếu xem lại KPI cũng dùng đuôi ≥ 9000) đi đường duyệt cũ: chỉ mã
    đuôi test mà sổ KHÔNG có đề xuất nào cùng mã mới là lệnh test."""
    v = str(getattr(cmd, "verb", "") or "")
    if v in ("TEST", "HOAN"):
        return True
    if v in ("DUYET", "TUCHOI"):
        from autopilot_core import testing as TS
        a0 = str(cmd.args[0] if getattr(cmd, "args", None) else "").upper()
        if not TS.is_test_id(a0):
            return False
        return not any(ln.get("event") == M.LedgerEvent.NOTIFIED.value and str(ln.get("proposal_id") or "").upper() == a0
                       and ln.get("product") == code for ln in lines or ())
    return False


def _nl_cmds(code: str, *, kill: bool, intents: Iterable[Any], product_verbs: Iterable[dict],
             source: str, via: str = "rules", excerpt: str = "") -> list[_NLCmd]:
    """Ý đã chuẩn hoá → lệnh. DỪNG (kể cả DỪNG + HOÀN) đi trước; TIẾP TỤC (rõ ràng) đi cùng đường dòng TIEPTUC với mã
    ngầm. KICHHOAT không bao giờ có ở đây (chỉ _nl_scan dựng, khi đồng ý ngay trên thư cấp mã hiện hành)."""
    pv = {str(p.get("verb")) for p in product_verbs or []}
    kw = {"source": source, "via": via, "excerpt": excerpt}
    out: list[_NLCmd] = []
    if "DUNG_HOAN" in pv:
        out.append(_NLCmd("DUNG HOAN", [code], nl_verb="DUNG_HOAN", **kw))
    elif kill:
        out.append(_NLCmd("DUNG", [code], nl_verb="DUNG", **kw))
    for i in intents or []:
        verb = i.get("verb") if isinstance(i, dict) else getattr(i, "verb", None)
        aid = i.get("id") if isinstance(i, dict) else getattr(i, "id", None)
        amend = i.get("amend_after") if isinstance(i, dict) else getattr(i, "amend_after", None)
        if verb == "DUYET":
            out.append(_NLCmd("DUYET", [aid, ""], nl_verb="DUYET", amend_pct=amend, **kw))
        elif verb == "TUCHOI":
            out.append(_NLCmd("TUCHOI", [aid, "từ chối bằng câu trả lời tự nhiên"], nl_verb="TUCHOI", **kw))
    if "TIEPTUC" in pv:
        out.append(_NLCmd("TIEPTUC", [code, ""], nl_verb="TIEPTUC", **kw))
    return out


def _nl_command_issue(cmd: "_NLCmd", code: str, *, lines: list[dict], state: Any, bundle: Any, keys: dict,
                      now: datetime) -> tuple[Optional[str], str, bool]:
    """MÃ NGẦM cho TIẾP TỤC / KÍCH HOẠT bằng câu tự nhiên (DESIGN v5 N-d) → (issue_id, lý do từ chối, cấp_mới).
    Mã tính từ lượt cấp CÒN HIỆU LỰC trong sổ (live_issue) rồi kiểm y như dòng cú pháp cứng (match_command_token).
    KÍCH HOẠT: chỉ đúng lượt cấp của thư người viết trả lời (cmd.issue_id). TIẾP TỤC khi máy CHƯA cấp mã (thư mã chưa
    gửi): cấp_mới=True — người gọi cấp + ghi lượt cấp SAU khi người gửi đã đạt bậc + control (không để lượt cấp "treo"
    chặn thư mã thật)."""
    from asa_autopilot.core import commands as C
    if cmd.source == "stale":
        return None, NL_RESUME_STALE, False
    key = keys.get("approval", b"")
    if not key:
        return None, "thiếu khoá duyệt của runner — không tính được mã, bỏ lệnh", False
    if cmd.verb == "TIEPTUC" and not state.killed:
        return None, "sản phẩm không ở trạng thái dừng — không có gì để chạy tiếp", False
    sc = live_issue(cmd.verb, code, lines=lines, state=state, bundle=bundle, now=now)
    if cmd.verb == "KICHHOAT":
        if sc is None or not cmd.issue_id or str(sc.get("nonce") or "") != str(cmd.issue_id):
            return None, ("thư cấp mã kích hoạt bạn trả lời không còn hiệu lực (đã dùng, hết hạn hoặc cấu hình đã đổi) "
                          "— trả lời 'đồng ý' trên thư cấp mã KICHHOAT mới nhất"), False
    elif sc is None:
        return None, "", True
    issue, why = match_command_token(cmd.verb, code, C.issue_token(sc, key), lines=lines, state=state, bundle=bundle,
                                     key=key, now=now)
    return issue, why, False


def _nl_activation(code: str, binding: Any, *, lines: list[dict], state: Any, now: datetime) -> tuple[bool, str, bool]:
    """(được KÍCH HOẠT bằng câu tự nhiên, lý do không được, thư đang trả lời là thư cấp mã KICHHOAT). Chỉ khi: ràng
    buộc bằng HEADER (In-Reply-To/References — không suy từ luồng), thư cấp mã CỦA CHÍNH máy (issue_id không thuộc lượt
    cấp của máy giữ khoá trước), lượt cấp còn hiệu lực (chưa dùng, còn hạn, đúng mã khoá hiện hành)."""
    rec = binding.record if binding is not None else {}
    if str(rec.get("mail_kind") or "") != "COMMAND_KICHHOAT":
        return False, "", False
    if binding.via != "headers":
        return False, "thư trả lời không trỏ thẳng tới thư cấp mã kích hoạt", True
    iid = str(rec.get("issue_id") or "")
    if not iid:
        return False, "thư cấp mã này là bản cũ chưa ghi lượt cấp — dùng dòng KICHHOAT trong thư", True
    from asa_autopilot import config
    from asa_autopilot import handover as HO
    if iid in HO.revoked_issue_ids(lines):
        return False, "mã do máy giữ khoá trước cấp — hết hiệu lực khi bàn giao", True
    try:
        bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
    except M.ConfigError as e:
        return False, f"không đọc được cấu hình ({str(e)[:120]})", True
    live = live_issue("KICHHOAT", code, lines=lines, state=state, bundle=bundle, now=now)
    if not live or str(live.get("nonce") or "") != iid:
        return False, ("thư cấp mã này không còn hiệu lực (đã dùng, hết hạn hoặc cấu hình đã đổi) — trả lời trên thư "
                       "cấp mã KICHHOAT mới nhất"), True
    return True, "", True


# ----------------------------------------------------------------------------------------------- bàn giao: DUNG lạc hộp
RELAY_VERB = "DUNG_CHUYEN"            # dòng COMMAND: thư DUNG cho sản phẩm máy này ĐÃ BÀN GIAO → đã chuyển lên sổ khoá
HANDOVER_NOTICE_KIND = "HANDOVER_NOTICE"   # dòng NOTIFIED (mail_kind) của thư báo đổi hộp sau khi nhập sổ máy khác


def handed_over_products(code: str) -> dict:
    """{mã: {"label": nơi đang chạy (nhãn hộp + máy — KHÔNG email), "mail": như trên kèm địa chỉ (chỉ cho thư trả lời)}}
    các sản phẩm ASA máy này ĐÃ BÀN GIAO: có sổ cục bộ (máy từng chạy) và khoá (ASA, mã) ACTIVE đang ở máy KHÁC (ref
    đã fetch — không mạng). Thư DUNG nhắm các mã này vào hộp máy này → chuyển tiếp (MAIL-ACTIVATION-2), không bỏ im.
    Đọc lỗi → {}."""
    try:
        st = claims_mod().status(CLAIM_NETWORK, None, fetch=False, root=paths.repo_root())
        view = list(getattr(st, "claims", None) or [])
    except Exception:  # noqa: BLE001
        return {}
    me = _my_machine_id()
    out: dict = {}
    for c in view:
        try:
            pc = str(c.get("product") or "").upper()
            if not pc or pc in (str(code).upper(), "LOOP") or c.get("status") != "ACTIVE" or c.get("_mine"):
                continue
            h = c.get("holder") if isinstance(c.get("holder"), dict) else {}
            if me and str(h.get("machine_id") or "") == me:
                continue
            ldir = paths.ledger_dir(pc)
            if not (Path(ldir).is_dir() and any(Path(ldir).glob("*.jsonl"))):
                continue
            mb = c.get("mailbox") if isinstance(c.get("mailbox"), dict) else {}
            who = f"máy {h.get('host') or '?'}/{h.get('user') or '?'}"
            lab = str(mb.get("label") or "").strip()
            addr = str(mb.get("address") or "").strip()
            out[pc] = {"label": (f"hộp {lab} ({who})" if lab else who),
                       "mail": (f"hộp {addr or lab} ({who})" if (addr or lab) else who)}
        except Exception:  # noqa: BLE001 — một khoá đọc lỗi: bỏ khoá đó
            continue
    return out


def relay_stop(target: str, *, by: str, reason: str) -> dict:
    """Ghi yêu cầu DỪNG (ASA, `target`) lên nhánh khoá (autopilot_core.claims.request_stop — máy đang giữ khoá đọc ở
    đầu lượt kế: apply_stop_requests). → {"ok", "why"}. Không bao giờ ném."""
    try:
        cl = claims_mod()
        fn = getattr(cl, "request_stop", None)
        if fn is None:
            return {"ok": False, "why": "lõi sổ khoá chưa có request_stop"}
        r = fn(CLAIM_NETWORK, target, **_kw_accepted(fn, reason=reason, by=by, via="mail", root=paths.repo_root()))
        ok = bool(getattr(r, "ok", False))
        return {"ok": ok, "why": "" if ok else _no_email(str(getattr(r, "message", "") or "?"))[:160]}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "why": f"{type(e).__name__}"}


def _relay_reply(code: str, target: str, m: Any, where: dict, *, relayed: bool, mailer: Optional[Callable],
                 send: bool) -> dict:
    """Thư trả lời NGƯỜI GỬI thư DUNG lạc hộp (trong luồng của họ): sản phẩm đã chuyển máy, hộp mới, đã / chưa chuyển
    yêu cầu dừng. Thư (không phải sổ) nên được ghi địa chỉ hộp mới."""
    from email.utils import parseaddr
    to = [a for a in [parseaddr(str(getattr(m, "from_addr", "") or ""))[1]] if a]
    subject = f"[{M.SUBJECT_TAG}-BAN-GIAO] {target} — thư DUNG gửi vào hộp của máy đã bàn giao"
    text = "\n".join([
        f"ASA Autopilot {target} KHÔNG còn chạy trên máy {machine_label()} — sản phẩm đã chuyển sang {where['mail']}.",
        ("Máy này đã chuyển yêu cầu DỪNG lên sổ khoá chung; máy đang giữ dừng sản phẩm ở lượt kế (thường trong 30 phút)."
         if relayed else "Máy này CHƯA chuyển được yêu cầu DỪNG lên sổ khoá chung — sản phẩm CHƯA dừng."),
        f"Để chắc chắn: trả lời DUNG {target} vào hộp của máy đang giữ ở trên (hoặc chạy trên máy bất kỳ có repo: python "
        f"scripts/autopilot_core/claims.py stop --network ASA --product {target} --reason \"…\" --yes).",
        "Thư cũ từ hộp của máy này KHÔNG còn hiệu lực cho sản phẩm đó."])
    out = {"subject": subject, "sent": False, "error": None}
    if send and to:
        try:
            msg = build_mail(code, to=to, subject=subject, text=text)
            err, _sent = _deliver(code, msg, mailer=mailer, thread_id=str(getattr(m, "thread_id", "") or "") or None)
            out["sent"], out["error"] = err is None, err
        except Exception as e:  # noqa: BLE001 — trả lời lỗi không làm hỏng lượt (cảnh báo P1 vẫn đi)
            out["error"] = f"{type(e).__name__}: {e}"[:200]
    return out


def apply_stop_requests(code: str, *, ledger_dir: Path, keys: dict, now: datetime,
                        vkey: Optional[bytes] = None) -> list[dict]:
    """MAIL-ACTIVATION-2 (c) — máy GIỮ khoá: yêu cầu DỪNG trên nhánh khoá (claims.stop_requests — stops/ASA/<MÃ>.json,
    ghi bởi máy cũ nhận thư DUNG lạc hộp hoặc `claims.py stop`) chưa áp (relay_id trên sổ) và chưa bị TIEPTUC sau đó →
    dòng KILL (source relay). Đọc ref đã fetch (không mạng). KILL luôn thắng. → [{relay_id, reason}] đã ghi."""
    try:
        fn = getattr(claims_mod(), "stop_requests", None)
        reqs = list(fn(CLAIM_NETWORK, code, **_kw_accepted(fn, fetch=False, root=paths.repo_root())) or []) \
            if fn is not None else []
    except Exception:  # noqa: BLE001 — đọc lỗi: lượt sau đọc lại
        return []
    if not reqs:
        return []
    lines, _st = load_state(ledger_dir, now, vkey)
    applied = {str(ln.get("relay_id") or "") for ln in lines
               if ln.get("event") == M.LedgerEvent.KILL.value and ln.get("source") == "relay"}
    resumes = [_parse_ts(ln.get("ts")) for ln in lines if ln.get("event") == M.LedgerEvent.RESUME.value]
    last_resume = max((t for t in resumes if t is not None), default=None)
    ents: list[dict] = []
    done: list[dict] = []
    for r in reqs:
        r = r if isinstance(r, dict) else {"raw": str(r)}
        rid = str(r.get("id") or hashlib.sha256(json.dumps(r, sort_keys=True, default=str).encode()).hexdigest()[:24])
        if rid in applied:
            continue
        at = _parse_ts(r.get("at"))
        if last_resume is not None and at is not None and at <= last_resume:
            continue                                    # TIEPTUC sau yêu cầu dừng thì TIEPTUC thắng
        src = r.get("source") if isinstance(r.get("source"), dict) else {}
        by = _no_email(str(r.get("by") or "?"))[:60]
        why = _no_email(f"Yêu cầu DỪNG {code} chuyển qua sổ khoá chung (từ máy {src.get('host') or '?'}, người yêu cầu "
                        f"{by}, kênh {r.get('via') or '?'}{', lúc ' + str(r.get('at')) if r.get('at') else ''}) — "
                        f"{str(r.get('reason') or '').strip()}")[:300]
        ents.append(L.entry(M.LedgerEvent.KILL, product=code, source="relay", relay_id=rid, reason=why))
        done.append({"relay_id": rid, "reason": why})
        applied.add(rid)
    if ents:
        append(ledger_dir, keys, ents, now)
    return done


def send_handover_notice(code: str, *, ledger_dir: Path, keys: dict, now: datetime, vkey: Optional[bytes],
                         ctl: Optional[dict], mailer: Optional[Callable] = None) -> Optional[dict]:
    """MAIL-ACTIVATION-2 (a) — máy NHẬN khoá: sau dòng IMPORT (nhập sổ của máy KHÁC, có dòng) → MỘT thư tới người nhận
    báo cáo (+ always_cc ở điểm gửi): từ nay trả lời DUNG / duyệt vào hộp của máy này; thư cũ từ hộp máy trước hết hiệu
    lực. Một lần cho mỗi dòng IMPORT (NOTIFIED mail_kind HANDOVER_NOTICE mang import_seq). Gửi lỗi → lượt sau gửi lại.
    → {"sent", "error", "import_seq"} | None (không cần gửi)."""
    lines, _st = load_state(ledger_dir, now, vkey)
    imps = [ln for ln in lines if ln.get("event") == "IMPORT" and int(ln.get("source_lines") or 0) > 0]
    if not imps:
        return None
    last = imps[-1]
    src = last.get("source") if isinstance(last.get("source"), dict) else {}
    me = _my_machine_id()
    if me and str(src.get("machine_id") or "") == me:
        return None
    seq = last.get("seq")
    if any(ln.get("event") == M.LedgerEvent.NOTIFIED.value and ln.get("mail_kind") == HANDOVER_NOTICE_KIND
           and ln.get("import_seq") == seq for ln in lines):
        return None
    mb = mailbox_info(code)
    box = bot_address(code) or str(mb.get("address") or mb.get("label") or "?")
    old = f"{src.get('host') or '?'}/{src.get('user') or '?'}"
    text = "\n".join([
        f"ASA Autopilot {code} đã chuyển sang máy {machine_label()} (nhập sổ của máy trước lúc "
        f"{str(last.get('ts') or '')[:16]} UTC).",
        f"Từ nay muốn DỪNG / duyệt {code}: trả lời vào hộp {box} (thư từ máy này).",
        f"Thư cũ gửi từ hộp của máy trước ({old}) KHÔNG còn hiệu lực — mã do máy đó cấp đã huỷ; trả lời vào hộp cũ thì "
        "chỉ được chuyển tiếp khi máy cũ còn chạy sản phẩm ASA khác dùng chung hộp đó (chậm hơn).",
        "", f"Dừng ngay: trả lời DUNG {code} vào hộp {box}."])
    subject = f"[{M.SUBJECT_TAG}-BAN-GIAO] {product_name(code)} ({code}) — đổi hộp thư nhận lệnh"
    out: dict = {"sent": False, "error": None, "import_seq": seq}
    try:
        msg = build_kind_mail(code, ctl, "REPORT", subject=subject, text=text)
        err, sent = _deliver(code, msg, mailer=mailer)
    except Exception as e:  # noqa: BLE001
        err, sent = f"{type(e).__name__}: {e}"[:200], None
    out["error"] = err
    if err is None:
        out["sent"] = True
        rec = record_mail(code, ledger_dir=ledger_dir, keys=keys, now=now, mail_kind=HANDOVER_NOTICE_KIND, sent=sent,
                          expires_at=now + timedelta(days=7), import_seq=seq)
        if rec is None:      # không có Message-ID → vẫn đánh dấu đã gửi (không gửi lặp mỗi lượt)
            append(ledger_dir, keys, [L.entry(M.LedgerEvent.NOTIFIED, product=code, kind="MAIL",
                                              mail_kind=HANDOVER_NOTICE_KIND, import_seq=seq,
                                              expires_at=(now + timedelta(days=7)).isoformat())], now)
    return out


def process_commands(code: str, mails: list, *, now: datetime, ledger_dir: Path, keys: dict,
                     client: Any = None, approvers: Optional[dict] = None, fake: bool = False,
                     worktree_ok: Optional[bool] = None, sleep: Any = None, verify: bool = True,
                     classifier: Any = "auto", mailer: Optional[Callable] = None,
                     send: Optional[bool] = None) -> list[dict]:
    """Xử lý thư lệnh (DUNG HOAN rồi DUNG trước tiên). Trả danh sách kết quả {verb, ok, detail}. Ghi sổ COMMAND
    (không lưu email). `verify`: kiểm chuỗi băm sổ bằng khoá sổ (sai → coi như dừng, không tin duyệt/kích hoạt).

    Trả lời NGÔN NGỮ TỰ NHIÊN (SPEC v2 §D, rep_36 §3, DESIGN v5 N — BẬT mặc định): thư KHÔNG có dòng cú pháp cứng
    nào mà trả lời một thư bot còn hạn trong sổ (In-Reply-To/References; thiếu header → luồng Gmail + thẻ tiêu đề + mã
    đề xuất trong trích dẫn) → [A] lọc DỪNG tất định (luôn chạy) → luật cụm từ tất định → LLM (chỉ khi có `claude`) →
    vẫn mơ hồ thì HỎI LẠI bằng lựa chọn đánh số (không làm gì). TIẾP TỤC rõ ràng chạy thẳng (mã ngầm, vẫn kiểm bậc +
    control); KÍCH HOẠT chỉ khi đồng ý ngay trên thư cấp mã KICHHOAT hiện hành của chính máy. Máy báo lại "Đã hiểu: … —
    đã làm: …" trong cùng luồng. `classifier`: "auto" = bộ thật khi có lệnh `claude` (không có → bỏ bước LLM + cảnh báo
    không khẩn NL_TAT); tiêm FakeClassifier ở selftest; None = không gọi LLM.
    `mailer`: bộ gửi giả; `send` None = gửi thư trả lời khi là runner thật (không --fake) hoặc có mailer."""
    from asa_autopilot import config
    from asa_autopilot import nlmail as NM
    from asa_autopilot.core import commands as C
    from asa_autopilot.core import kill as K
    from autopilot_core import networks as NET
    from autopilot_core import nl_intent as NL
    from autopilot_core import receipts as RCPT
    vkey = keys.get("ledger") if verify else None
    lines, state = load_state(ledger_dir, now, vkey)
    done = {c.get("mail_hash") for c in state.commands} | NM.handled_mail_hashes(lines, code)
    reply_send = (mailer is not None or (is_runner(code) and not fake)) if send is None else bool(send)
    # MAIL-ACTIVATION-2 (b): DUNG nhắm sản phẩm máy này ĐÃ BÀN GIAO (sổ cục bộ có, khoá ở máy khác) không bỏ im lặng —
    # chuyển yêu cầu dừng lên nhánh khoá (claims.request_stop) + trả lời người gửi hộp của máy đang giữ
    handed = handed_over_products(code)
    nl_cls, nl_warn, nl_set = NM.runtime(code, classifier)
    budget = NL.poll_budget(nl_set.get("policy"))    # trần số lần gọi + số GIÂY gọi LLM cho cả lượt (N-e)
    records = NM.bot_records(lines, code)
    jobs: list[dict] = []
    pg = policy_global()
    domains = list(pg.get("company_domains") or [])
    # MUST-1 (15/11/2026): người gửi xác minh trên danh bạ HỢP NHẤT (file chung ∪ cục bộ, gộp email theo handle); bậc
    # theo danh bạ cục bộ, thiếu thì theo control hiệu lực + super_approvers (sender_book) — máy mới chưa có
    # approvers.json vẫn nhận KICHHOAT / DUNG của người duyệt toàn cục từ mọi địa chỉ đã ghi của họ.
    appr = sender_book(code, approvers)
    # ĐỊA CHỈ hộp thư bot (không phải nhãn token) cho verify_sender / is_receipt. Không tra được địa chỉ → giữ nhãn
    # (không khớp người gửi nào): không thư nào bị coi là biên nhận của bot → thư DUNG không bao giờ bị bỏ im lặng.
    bot = bot_address(code) or bot_mailbox(code)
    parsed: list[tuple[Any, Any]] = []
    near: list[tuple[Any, str, str]] = []
    veto: dict[str, str] = {}             # băm thư → lý do KHÔNG áp lệnh tăng/chạy tiếp (thư có ý dừng / không tăng)
    try:   # mã sản phẩm trong sổ: tên network trùng mã thật thì là MÃ (cùng cách đọc với UAC — networks.parse_stop_args)
        known = set(_registry().project_codes())
    except Exception:  # noqa: BLE001
        known = None
    for m in mails or []:
        mh = _mail_hash(m)
        if mh in done:
            continue
        # biên nhận máy-đọc của runner cho máy canh (tiêu đề MỞ ĐẦU bằng TAG + gửi từ chính hộp thư bot) — không phải
        # thư lệnh; cùng phép thử với UAC (approvals.process_inbox) để hai engine đọc hộp thư chung như nhau
        if RCPT.is_receipt(getattr(m, "subject", ""), sender=getattr(m, "from_addr", ""), bot_addrs=bot):
            continue
        body = C.strip_quoted(m.text or "", getattr(m, "html", "") or "")
        cmds_m = C.parse_commands(body, known_codes=known)
        stops_m = any(c.verb in ("DUNG", "DUNG HOAN") and (c.args[0] if c.args else "").upper() in (code, "ALL")
                      and (not c.network or c.network == config.CORE_NETWORK) for c in cmds_m)
        job = None
        # Có dòng cú pháp cứng THẬT (của bất kỳ network nào: "DUNG ZZ GG" chỉ dừng UAC) thì đường cũ thắng — không đọc
        # tự nhiên. "Dừng lại" đọc thành DUNG ['LAI'] (đích không phải mã sản phẩm) KHÔNG tính là lệnh cứng.
        targets_ok = {code, "ALL"} | {str(c).upper() for c in (known or ())}
        grammar = [c for c in cmds_m if c.verb not in ("DUNG", "DUNG HOAN")
                   or (c.args[0] if c.args else "").upper() in targets_ok]
        if not grammar:
            job = _nl_scan(code, m, body, lines=lines, state=state, now=now, records=records, nl_set=nl_set,
                           classifier=nl_cls, budget=budget, known=known, appr=appr, domains=domains, bot=bot)
        elif any(_cmd_mine(c, code, subject=getattr(m, "subject", "")) for c in grammar):
            # Thư có dòng cú pháp cứng CỦA SẢN PHẨM NÀY (đúng network ASA) vẫn qua bộ lọc DỪNG tất định trên PHẦN CHỮ
            # NGOÀI các dòng lệnh (bất biến 5: "dừng" luôn dừng): HARD → DỪNG sản phẩm + KHÔNG áp DUYET/TIEPTUC/
            # KICHHOAT cùng thư; SOFT ("đừng tăng") cạnh DUYET → không áp DUYET (ý mâu thuẫn — không tăng chi khi ý
            # chưa rõ), báo người trả lời lại một ý. Chính dòng lệnh ("DUNG ZZ GG") không bị đọc lại thành câu dừng.
            free = "\n".join(ln for ln in body.splitlines() if not C.parse_commands(ln, known_codes=known))
            sig = NL.stop_prepass(free, known_codes=known) if free.strip() else None
            if sig is not None and sig.kind == "HARD":
                if not stops_m:
                    parsed.append((m, _NLCmd("DUNG", [code], nl_verb="DUNG", source="lexicon_mixed")))
                    stops_m = True
                veto[mh] = (f"cùng thư có ý DỪNG ('{sig.quote[:40]}') — máy dừng sản phẩm, KHÔNG áp lệnh tăng chi / "
                            "chạy tiếp / kích hoạt trong thư này")
            elif sig is not None and sig.kind == "SOFT":
                veto[mh] = (f"cùng thư có ý KHÔNG TĂNG ('{sig.quote[:40]}') mâu thuẫn với dòng lệnh — máy CHƯA làm; "
                            "trả lời lại MỘT ý: dòng DUYET <mã đề xuất> <mã> hoặc TUCHOI <mã đề xuất>")
        if job is not None:
            jobs.append(job)
            for cmd in job["cmds"]:
                parsed.append((m, cmd))
            if job.get("bound"):
                continue        # máy trả lời "Đã hiểu: …" / hỏi lại trong luồng — không báo thêm dòng gần đúng
            stops_m = stops_m or bool(job.get("kill"))
        # dừng chỉ do câu tự nhiên (không có dòng DUNG HOAN hợp lệ): dòng "DUNG HOAN …" sai cú pháp vẫn được báo —
        # máy ĐÃ DỪNG (chiều an toàn, N-d) nhưng phần HOÀN (ghi lên Apple) chỉ nhận cú pháp chặt
        nl_stop_only = bool(job is not None and job.get("kill")) and not any(c.verb == "DUNG HOAN" for c in cmds_m)
        for nm in near_miss_lines(body, code, known_codes=known):
            if stops_m and nm.split()[0] == "DUNG":
                if nl_stop_only and nm.split()[1:2] == ["HOAN"]:
                    near.append((m, nm, "STOPPED_NO_ROLLBACK"))
                continue                      # cùng thư đã có lệnh dừng hợp lệ — không báo "máy CHƯA dừng" sai
            near.append((m, nm, ""))
        for cmd in cmds_m:
            # Hộp thư có thể dùng chung với UAC Autopilot (autopilot_core.networks): DUNG <MÃ> GG không dừng ASA;
            # lệnh mã GA-… / luồng [UAC-…] là của UAC → bỏ im lặng (UAC tự xử lý trong sổ của nó).
            if cmd.verb in ("DUNG", "DUNG HOAN") and cmd.network and cmd.network != config.CORE_NETWORK:
                continue
            if not NET.command_for(config.CORE_NETWORK, cmd.verb, target=(cmd.args[0] if cmd.args else None),
                                   subject=getattr(m, "subject", "")):
                continue
            parsed.append((m, cmd))
    # DUNG HOAN trước DUNG: hoàn phải chạy khi sản phẩm CHƯA bị dòng KILL của chính thư này chặn
    order = {"DUNG HOAN": 0, "DUNG": 1, "TUCHOI": 2, "HOAN": 2, "DUYET": 3, "TIEPTUC": 4, "KICHHOAT": 5, "TEST": 6}
    parsed.sort(key=lambda mc: order.get(mc[1].verb, 9))
    out: list[dict] = []
    for m, cmd in parsed:
        target = (cmd.args[0] if cmd.args else "").upper()
        res = {"verb": cmd.verb, "ok": False, "detail": "", "mail_hash": _mail_hash(m)}
        lines, state = load_state(ledger_dir, now, vkey)
        if (res["mail_hash"] in veto and cmd.verb in VETO_VERBS
                and _cmd_mine(cmd, code, subject=getattr(m, "subject", ""))):
            res["detail"] = veto[res["mail_hash"]]
            if cmd.verb == "DUYET":
                res["proposal_id"] = cmd.args[0] if cmd.args else ""
        elif cmd.verb in ("DUNG", "DUNG HOAN") and target not in (code, "ALL"):
            if target not in handed:
                continue                     # sản phẩm khác không phải máy này đã bàn giao: lượt của sản phẩm đó đọc
            ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier=None, product=target, bot_mailbox=bot)
            res.update(verb=RELAY_VERB, relay=target, handle=handle, record_verb=RELAY_VERB)
            if not ok:
                res["detail"] = why
            else:
                rs = relay_stop(target, by=handle or "người trong domain công ty",
                                reason=f"{cmd.verb} {target} gửi vào hộp của máy đã bàn giao ({machine_label()})")
                res["ok"] = bool(rs.get("ok"))
                res["detail"] = _no_email(f"{target} đã chuyển sang {handed[target]['label']} — "
                                          + ("đã chuyển yêu cầu dừng lên sổ khoá, máy đang giữ dừng ở lượt kế"
                                             if res["ok"] else f"CHƯA chuyển được yêu cầu dừng ({rs.get('why')})")
                                          + "; gửi DUNG vào hộp của máy đó")[:300]
                res["reply"] = _relay_reply(code, target, m, handed[target], relayed=res["ok"], mailer=mailer,
                                            send=reply_send)
        elif cmd.verb in ("DUNG", "DUNG HOAN"):
            ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier=None, product=code, bot_mailbox=bot)
            res["handle"] = handle
            if not ok:
                res["detail"] = why
            else:
                missing = 0
                if cmd.verb == "DUNG HOAN":
                    need = revertable_ups(state, now=now)
                    # SPEC v3 (I8, Z.4): hoàn lệnh tăng như cũ (kể cả lệnh bật thực thể máy tạo) + tạm dừng MỌI thực thể
                    # test đang mở bất kể tuổi (testing_asa.stop_all)
                    res["reverted"] = cmd_revert(code, now=now, ledger_dir=ledger_dir, keys=keys, client=client,
                                                 fake=fake, worktree_ok=worktree_ok, sleep=sleep, verify=verify,
                                                 stop_tests=True)
                    done_ids = {r.get("parent") for r in res["reverted"]
                                if r.get("state") in (M.ActionState.EXECUTED.value, M.ActionState.ALREADY_APPLIED.value)}
                    missing = len([a for a in need if a.get("action_id") not in done_ids])
                    stop_bad = [r for r in res["reverted"] if r.get("state") == "STOP_TESTS_ERROR"]
                    # lệnh tạm dừng test đã lập mà guard/writer chặn (vd G10) → test còn tiêu tiền: báo, không báo xong
                    stop_left = [r for r in res["reverted"] if r.get("stop_test") and r.get("state") not in
                                 (M.ActionState.EXECUTED.value, M.ActionState.ALREADY_APPLIED.value)]
                    if stop_bad:
                        res["stop_tests_error"] = stop_bad[0].get("detail")
                    elif stop_left:
                        res["stop_tests_error"] = (f"{len(stop_left)} lệnh tạm dừng test chưa áp: " + ", ".join(
                            sorted({str(r.get("state")) for r in stop_left})))
                via = " (trả lời tự nhiên)" if isinstance(cmd, _NLCmd) else ""
                append(ledger_dir, keys, [L.entry(M.LedgerEvent.KILL, product=code, source="email",
                                                  reason=f"{cmd.verb}{via} từ "
                                                         f"{handle or 'người trong domain công ty'}")],
                       now)
                if missing:
                    res["ok"] = False
                    res["revert_missing"] = missing
                    res["detail"] = (f"đã dừng sản phẩm nhưng CHƯA hoàn được {missing} lần tăng chi"
                                     + (" (sản phẩm đã dừng từ trước — máy không ghi khi đang dừng)"
                                        if state.killed else " (guard/writer chặn — xem báo cáo)"))
                else:
                    res["ok"], res["detail"] = True, "đã dừng sản phẩm" + (" và hoàn mọi lần tăng 7 ngày"
                                                                          if cmd.verb == "DUNG HOAN" else "")
                if res.get("stop_tests_error"):
                    res["ok"] = False
                    res["detail"] += ("; CHƯA tạm dừng được thực thể thử nghiệm đang mở — tắt tay trên giao diện "
                                      f"Apple Ads ({res['stop_tests_error'][:120]})")
        elif _is_test_cmd(cmd, lines, code):
            # SPEC v3 §D.2: TEST / DUYET <test_id> / TUCHOI <test_id> / HOAN <test_id> → testing_asa.handle_command.
            # Người gửi xác minh ở đây (approvers bậc LEADER trở lên, domain công ty, không phải hộp thư bot); kết quả
            # có khoá "ledger" (danh sách {event, …trường}) → ghi sổ bằng khoá runner (testing_asa không cầm khoá).
            if cmd.verb == "TEST" and ((cmd.network and cmd.network != config.CORE_NETWORK) or target != code):
                continue                                   # TEST … GG: của UAC; TEST mã khác: không phải của mình
            if cmd.verb != "TEST" and not _cmd_mine(cmd, code, subject=getattr(m, "subject", "")):
                continue                                   # mã test của sản phẩm / network khác
            ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier="LEADER", product=code,
                                              bot_mailbox=bot)
            res["handle"] = handle
            if cmd.verb != "TEST":
                res["proposal_id"] = cmd.args[0] if cmd.args else ""
            if not ok:
                res["detail"] = why
            else:
                from asa_autopilot import testing_asa as TA
                try:
                    tb = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
                    if cmd.verb in ("TEST", "DUYET") and handle not in command_verb_approvers(tb.control, "TIEPTUC"):
                        # bản gộp 14/11/2026: lệnh MỞ test (TEST, DUYET <mã test>) — sau xác nhận không guard nào kiểm
                        # lại NGƯỜI (khác DUYET đề xuất — G22) ⇒ như TIEPTUC: người gửi phải nằm trong control.approvers
                        # HIỆU LỰC (owner ∪ leader, đã gộp super_approvers); bậc trong danh bạ runner thôi chưa đủ.
                        # TUCHOI / HOAN <mã test> (không mở / dừng test) giữ như cũ.
                        tr = {"ok": False, "detail": f"{handle} không có trong control.approvers (owner/leader) của "
                                                     f"{code} — bậc trong danh bạ runner thôi chưa đủ; bỏ lệnh "
                                                     f"{cmd.verb} thử nghiệm"}
                    else:
                        # khoá runner: thiếu → DUYET <test_id> bị từ chối (đọc lỗi = từ chối) — bàn giao A4 → Z
                        tr = TA.handle_command(cmd, handle, product=code, lines=lines, now=now, bundle=tb,
                                               keys=keys) or {}
                    res["ok"], res["detail"] = bool(tr.get("ok")), str(tr.get("detail") or "")
                    for k in ("test_id", "reply"):
                        if tr.get(k) is not None:
                            res[k] = tr[k]
                    ents = []
                    for e in tr.get("ledger") or []:
                        e = dict(e)
                        ev = e.pop("event")
                        e.pop("product", None)
                        ents.append(L.entry(ev, product=code, **e))
                    append(ledger_dir, keys, ents, now)
                    if tr.get("reply"):
                        res["ticket_mail"] = _test_reply_mail(code, m, tr, keys=keys, tb=tb, mailer=mailer,
                                                              send=reply_send)
                except Exception as e:  # noqa: BLE001 — đọc / ghi lỗi = không làm gì, báo người
                    res["ok"], res["detail"] = False, f"lệnh thử nghiệm lỗi ({type(e).__name__}: {e})"[:200]
        elif cmd.verb in ("DUYET", "TUCHOI"):
            pid = cmd.args[0] if cmd.args else ""
            note = next((ln for ln in reversed(lines) if ln.get("event") == M.LedgerEvent.NOTIFIED.value
                         and ln.get("proposal_id") == pid and ln.get("product") == code), None)
            if note is None and not isinstance(cmd, _NLCmd):
                continue
            scope = (note or {}).get("scope") or {}
            from asa_autopilot import feasible as FE
            if isinstance(cmd, _NLCmd) and cmd.verb == "DUYET" and note is not None and keys.get("approval"):
                cmd.args = [pid, C.issue_token(scope, keys["approval"])]      # mã ngầm: tính từ phạm vi trong sổ
            if note is None:
                res["detail"] = "đề xuất không còn trong sổ"
            elif any(c.get("verb") == "DUYET" and c.get("proposal_id") == pid and c.get("ok") for c in state.commands):
                res["detail"] = "đề xuất đã được duyệt trước đó (mã dùng một lần)"
            elif scope.get("kind") == FE.REVIEW_KIND and cmd.verb == "DUYET":
                res.update(_kpi_review_approve(code, m, cmd, scope, lines=lines, ledger_dir=ledger_dir, keys=keys,
                                               now=now, appr=appr, domains=domains, bot=bot))
            elif cmd.verb == "TUCHOI":
                ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier="LEADER", product=code,
                                                  bot_mailbox=bot)
                res["handle"] = handle
                if ok:
                    append(ledger_dir, keys, [L.entry(M.LedgerEvent.REJECTED, product=code, action_id=aid, handle=handle,
                                                      reason=" ".join(cmd.args[1:])[:200])
                                              for aid in scope.get("actions", [])], now)
                    res["ok"], res["detail"] = True, "đã từ chối đề xuất"
                else:
                    res["detail"] = why
            else:
                tok = cmd.args[1] if len(cmd.args) > 1 else ""
                if not C.verify_token(tok, scope, keys.get("approval", b""), now=now):
                    res["detail"] = "mã duyệt sai, hết hạn hoặc không khớp đề xuất"
                else:
                    ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier=scope.get("tier"),
                                                      product=code, bot_mailbox=bot)
                    res["handle"] = handle
                    if not ok:
                        res["detail"] = why
                    else:
                        ceil = scope.get("ceiling_pct")
                        amend = getattr(cmd, "amend_pct", None)
                        if amend is not None:
                            # chỉ HẠ trần (is_safer đã kiểm ở tầng tự nhiên; kiểm lại ở đây — đọc lỗi = giữ trần gốc)
                            try:
                                a_c = round(float(amend) / 100.0, 4)
                                if 0 < a_c < float(ceil):
                                    ceil = a_c
                            except (TypeError, ValueError):
                                pass
                        ents = []
                        for aid in list(scope.get("actions", [])) + list(scope.get("groups", [])):
                            ents.append(L.entry(M.LedgerEvent.APPROVED, product=code, action_id=aid, handle=handle,
                                                tier=scope.get("tier"), ceiling_pct=ceil,
                                                expires_at=scope.get("expires_at"), proposal_id=pid,
                                                **({"via": cmd.via} if isinstance(cmd, _NLCmd) else {})))
                        append(ledger_dir, keys, ents, now)
                        res["ok"], res["detail"] = True, f"đã duyệt tới {RP_pct(ceil)}"
                        if ceil != scope.get("ceiling_pct"):
                            res["detail"] += f" (người duyệt hạ từ {RP_pct(scope.get('ceiling_pct'))})"
            res["proposal_id"] = pid
        elif cmd.verb in ("TIEPTUC", "KICHHOAT"):
            if target != code:
                continue
            tok = cmd.args[1] if len(cmd.args) > 1 else ""
            bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
            need = "OWNER" if cmd.verb == "KICHHOAT" else "LEADER"
            fresh = False
            if isinstance(cmd, _NLCmd):
                # câu tự nhiên (DESIGN v5 N-d): MÃ NGẦM tính từ lượt cấp còn hiệu lực trong sổ (không đến từ thư) rồi
                # kiểm như dòng cú pháp cứng; người gửi vẫn phải đủ bậc + nằm trong control.approvers bên dưới
                issue, why_tok, fresh = _nl_command_issue(cmd, code, lines=lines, state=state, bundle=bundle, keys=keys,
                                                          now=now)
            else:
                issue, why_tok = match_command_token(cmd.verb, code, tok, lines=lines, state=state, bundle=bundle,
                                                     key=keys.get("approval", b""), now=now)
            if issue is None and not fresh:
                res["detail"] = why_tok
            else:
                res["issue_id"] = issue
                ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier=need, product=code,
                                                  bot_mailbox=bot)
                res["handle"] = handle
                if not ok:
                    res["detail"] = why
                elif handle not in command_verb_approvers(bundle.control, cmd.verb):
                    # bậc trong danh bạ runner thôi CHƯA đủ: sau TIEPTUC/KICHHOAT không guard nào kiểm lại người (khác
                    # DUYET — G22) ⇒ người gửi phải nằm trong control.approvers hiệu lực. Mã không bị tiêu (ok=False).
                    res["detail"] = (f"{handle} không có trong control.approvers "
                                     f"({'owner' if cmd.verb == 'KICHHOAT' else 'owner/leader'}) của {code} — bậc "
                                     f"trong danh bạ runner thôi chưa đủ; bỏ lệnh {cmd.verb}")
                else:
                    if fresh:
                        # TIẾP TỤC bằng câu tự nhiên khi máy CHƯA cấp mã (thư mã chưa gửi): cấp + ghi lượt cấp SAU khi
                        # người gửi đã đạt — dùng ngay (mã chỉ trong bộ nhớ, không gửi thư)
                        _tok, _sc = issue_command_token("TIEPTUC", code, now=now, ledger_dir=ledger_dir, keys=keys,
                                                        state=state, bundle=bundle)
                        res["issue_id"] = _sc.get("nonce")
                    ents = []
                    if cmd.verb == "TIEPTUC":
                        ents.append(L.entry(M.LedgerEvent.RESUME, product=code, source="email", reason=f"TIEPTUC {handle}"))
                    prev_act = (state.activations or [None])[-1] if state.activations else None
                    # D5: TIEPTUC ghi lại ACTIVATE khi mã KHOÁ còn khớp lần kích hoạt trước (dòng vẫn mang đủ 4 mã)
                    if cmd.verb == "KICHHOAT" or (prev_act and config.lock_matches(prev_act.get("hashes") or {},
                                                                                     bundle)):
                        ents.append(L.entry(M.LedgerEvent.ACTIVATE, product=code, hashes=dict(bundle.hashes),
                                            handle=handle, source="email",
                                            people=activation_people(bundle.control)))
                    append(ledger_dir, keys, ents, now)
                    if cmd.verb == "TIEPTUC":
                        with contextlib.suppress(Exception):
                            K.clear_kill_file(paths.kill_file(code))
                        res["ok"], res["detail"] = True, "đã chạy tiếp"
                    elif state.killed:
                        # KICHHOAT chỉ chốt cấu hình; KHÔNG gỡ dừng (kể cả dừng tự động do đọc lại/đối soát lệch)
                        res["ok"], res["detail"] = True, "đã kích hoạt cấu hình; sản phẩm vẫn DỪNG — cần TIEPTUC"
                    else:
                        res["ok"], res["detail"] = True, "đã kích hoạt"
        else:
            continue
        if isinstance(cmd, _NLCmd):
            res.update({"via": "nl", "nl_via": cmd.via, "nl_verb": cmd.nl_verb, "nl_source": cmd.source})
        append(ledger_dir, keys, [L.entry(M.LedgerEvent.COMMAND, product=code, verb=res.get("record_verb") or cmd.verb,
                                          ok=res["ok"], **({"relay": res["relay"]} if res.get("relay") else {}),
                                          detail=res["detail"][:200], handle=res.get("handle"),
                                          mail_hash=res["mail_hash"], proposal_id=res.get("proposal_id"),
                                          issue_id=res.get("issue_id") if res["ok"] else None,
                                          **({"via": cmd.via, "excerpt": cmd.excerpt} if isinstance(cmd, _NLCmd)
                                             else {"via": "syntax"}))], now)
        out.append(res)
    for m, line, flag in near:
        ok_s, handle, _why = _verify_sender(m, appr, domains=domains, need_tier=None, product=code, bot_mailbox=bot)
        if not ok_s:
            continue                          # người ngoài domain / không xác thực: không phản hồi
        stop = line.split()[0] == "DUNG"
        res = {"verb": "LENH_SAI", "ok": False, "near_miss": True, "stop": stop, "handle": handle,
               "mail_hash": _mail_hash(m), "line": line[:80],
               "detail": (f"dòng '{line[:80]}' giống lệnh nhưng sai cú pháp — máy CHƯA "
                          + ("dừng" if stop else "làm gì") + "; gõ đúng: "
                          + (f"DUNG {code} (hoặc DUNG {code} ASA)" if stop else
                             f"TIEPTUC {code} <mã> / KICHHOAT {code} <mã> / DUYET <id> <mã>"))}
        if flag == "STOPPED_NO_ROLLBACK":
            res["detail"] = (f"dòng '{line[:80]}' giống DUNG HOAN nhưng sai cú pháp — máy ĐÃ DỪNG (đọc được ý dừng) "
                             f"nhưng CHƯA HOÀN các lần tăng chi; muốn hoàn: gõ đúng DUNG HOAN {code}")
        append(ledger_dir, keys, [L.entry(M.LedgerEvent.COMMAND, product=code, verb="LENH_SAI", ok=False,
                                          detail=res["detail"][:200], handle=handle, mail_hash=res["mail_hash"])], now)
        out.append(res)
    for job in jobs:
        out.extend(_nl_finish(code, job, results=[r for r in out if r.get("mail_hash") == job["mh"]
                                                  and r.get("via") == "nl"],
                              now=now, ledger_dir=ledger_dir, keys=keys, nl_set=nl_set, mailer=mailer,
                              send=reply_send))
    if nl_warn and nl_set.get("enabled"):
        out.append({"verb": "NL_TAT", "ok": False, "warning": True, "mail_hash": "", "detail": nl_warn})
    return out


def _test_reply_mail(code: str, m: Any, tr: dict, *, keys: dict, tb: Any, mailer: Optional[Callable],
                     send: bool) -> dict:
    """Thư trả lời lệnh thử nghiệm (SPEC v3 §D.2): phiếu / lý do từ chối / kết quả xác nhận, trong luồng thư của người
    yêu cầu, CC bậc LEADER / OWNER. Phiếu chờ xác nhận: mã DUYET (HMAC "test", gắn plan_sha256) cấp bằng khoá duyệt
    của runner và CHỈ nằm trong thư (không vào sổ, không vào kết quả trả về). KHÔNG ghi NOTIFIED (mã test ≠ mã đề xuất)."""
    from email.utils import parseaddr
    from asa_autopilot.core import commands as C
    text = str(tr.get("reply") or "")
    scope = tr.get("confirm_scope")
    issued = False
    if scope:
        if keys.get("approval"):
            text = text.replace("<mã>", C.issue_token(scope, keys["approval"]))
            issued = True
        else:
            text += "\n(Máy chưa cấp được mã xác nhận — thiếu khoá duyệt của runner; phiếu chưa xác nhận được.)"
    to = [a for a in [parseaddr(str(getattr(m, "from_addr", "") or ""))[1]] if a]
    appr = (getattr(tb, "control", None) or {}).get("approvers") or {}
    cc = [e for e in _emails_for(list(appr.get("leader") or []) + list(appr.get("owner") or []))
          if e.lower() not in {x.lower() for x in to}]
    subject = f"[ASA-TEST] {code} — thử nghiệm nội dung {tr.get('test_id') or ''}".strip()
    try:
        import send_email as SE
        msg = SE.build_autopilot_message(to=to or ["chua-khai-nguoi-nhan@invalid.invalid"], cc=cc or None,
                                         subject=subject, product=code, text=text)
    except BaseException:  # noqa: BLE001 — dựng lỗi: nháp không gửi được
        msg = build_mail(code, to=to, subject=subject, text=text)
    out = {"subject": subject, "to_n": len(to), "cc_n": len(cc), "token_issued": issued, "sent": False, "error": None}
    if send and to:
        err, _sent = _deliver(code, msg, mailer=mailer, thread_id=str(getattr(m, "thread_id", "") or "") or None)
        out["sent"], out["error"] = err is None, err
    return out


def RP_pct(v: Any) -> str:
    """Trần chi (% ngân sách) cho chữ người đọc — số kiểu Việt qua report.pct."""
    from asa_autopilot import report as RP
    try:
        return RP.pct(float(v))
    except (TypeError, ValueError):
        return str(v)


def _nl_scan(code: str, m: Any, body: str, *, lines: list[dict], state: Any, now: datetime, records: list[dict],
             nl_set: dict, classifier: Optional[Callable], budget: Any, known: Optional[set], appr: dict,
             domains: list, bot: Any) -> Optional[dict]:
    """Một thư KHÔNG có dòng cú pháp cứng → việc của tầng tự nhiên (hoặc None = để đường cũ / LENH_SAI xử lý).
    DESIGN v5: đích từ LUỒNG (nl_intent.infer_target: header → luồng Gmail + thẻ tiêu đề + mã đề xuất AS- trong phần
    trích dẫn) → luật tất định → LLM (`classifier`, chỉ khi có `claude`) → hỏi lại đánh số. TIẾP TỤC rõ ràng chạy
    thẳng (mã ngầm); KÍCH HOẠT chỉ khi đồng ý ngay trên thư cấp mã KICHHOAT hiện hành của chính máy. Thư không xác minh
    được người gửi: không đọc câu, không phản hồi (như LENH_SAI)."""
    from asa_autopilot import nlmail as NM
    from asa_autopilot.core import commands as C
    from autopilot_core import nl_intent as NL
    from autopilot_core import nl_rules as NR
    if not str(body or "").strip():
        return None
    mh = _mail_hash(m)
    try:
        quoted = C.split_quoted(str(getattr(m, "text", "") or ""), str(getattr(m, "html", "") or ""))[1]
    except Exception:  # noqa: BLE001
        quoted = ""
    # subject="": tiêu đề ASA đặt TÊN sản phẩm ngay sau thẻ ("[ASA-DUYET] <tên> đề xuất scale") — nl_intent.subject_tag
    # đọc nhầm tên thành mã; lọc sản phẩm / network của đường lùi theo luồng đã có product= / network=
    binding, why = NL.infer_target(m, records, now, quoted=quoted, subject="", product=code, network=NM.NETWORK)
    if binding is not None and (binding.product not in (None, code) or binding.network not in (None, NM.NETWORK)):
        binding, why = None, "OTHER_PRODUCT"
    on = bool(nl_set.get("enabled"))
    if binding is None:
        # Không ràng buộc được luồng: chỉ lọc DỪNG khi tầng tự nhiên BẬT và thư gọi đúng MÃ sản phẩm (rep_36 §3.2).
        if not on:
            return None
        sig = NL.stop_prepass(body, known_codes=known)
        if sig is None or sig.kind != "HARD" or (code not in sig.codes and sig.scope != "ALL"):
            return None
        ok, _h, _w = _verify_sender(m, appr, domains=domains, need_tier=None, product=code, bot_mailbox=bot)
        if not ok:
            return None
        interp = NL.Interpretation(path="lexicon", stop=sig, kill=True, kill_scope=sig.scope, confidence=1.0,
                                   excerpt=NL.excerpt(body))
        return {"mh": mh, "m": m, "bound": False, "binding": None, "interp": interp, "kill": True,
                "cmds": _nl_cmds(code, kill=True, intents=[], product_verbs=[], source="lexicon",
                                 excerpt=interp.excerpt),
                "bind_why": why}
    ok, _h, _w = _verify_sender(m, appr, domains=domains, need_tier=None, product=code, bot_mailbox=bot)
    if not ok:
        return None
    reread_of = None
    if binding.kind == NM.CONFIRM_KIND:
        status, its, sig = NL.confirmation_step(body, binding.record, now, known_codes=known)
        clarify = bool(binding.record.get("clarify"))
        if status == "UNCLEAR" and clarify and on:
            # trả lời thư HỎI LẠI bằng một CÂU (không phải số): đọc lại câu đó như thư mới trên đúng các mục của thư
            # gốc; bản ghi hỏi lại chỉ ĐÓNG khi chính người viết thư gốc trả lời
            reread_of = binding.message_id_sha256 if _confirm_author_ok(binding.record, _h) else None
            rec = dict(binding.record)
            binding = NL.Binding(record=rec, message_id_sha256=binding.message_id_sha256, kind="CLARIFY_REREAD",
                                 product=code, network=NM.NETWORK, thread_id=binding.thread_id,
                                 display_items=[dict(x) for x in rec.get("display_items") or [] if isinstance(x, dict)],
                                 via=binding.via)
        else:
            kill = status == "KILL"
            if not kill and not _confirm_author_ok(binding.record, _h):
                # chỉ NGƯỜI VIẾT thư gốc xác nhận / chọn / bỏ được hiểu của máy (đồng nghiệp được CC, người bậc thấp
                # hơn không phá / tiêu được bản ghi của người đủ bậc) — không tiêu bản ghi (không confirm_sha), không lệnh
                return {"mh": mh, "m": m, "bound": True, "binding": binding, "confirm_status": "NOT_AUTHOR",
                        "clarify": clarify, "kill": False, "stop": sig, "cmds": [], "by": _h}
            ivs = [x for x in its if x.get("verb") in ("DUYET", "TUCHOI")] if status == "APPLY" else []
            pvs = [x for x in its if x.get("verb") == "DUNG_HOAN"] if status == "APPLY" else []
            cmds = _nl_cmds(code, kill=kill, intents=ivs, product_verbs=pvs, source="confirm",
                            excerpt=NL.excerpt(body))
            if status == "APPLY" and any(x.get("verb") == "TIEPTUC" for x in its):
                # TIẾP TỤC đã xác nhận chỉ gỡ ĐÚNG lần dừng lúc người viết (kill_seq trong bản ghi); dừng mới hơn → bỏ
                fresh = state.killed and binding.record.get("kill_seq") is not None \
                    and int(binding.record.get("kill_seq") or -1) == _last_kill_seq(state)
                cmds.append(_NLCmd("TIEPTUC", [code, ""], nl_verb="TIEPTUC", source="confirm" if fresh else "stale",
                                   excerpt=NL.excerpt(body)))
            return {"mh": mh, "m": m, "bound": True, "binding": binding, "confirm_status": status, "clarify": clarify,
                    "kill": kill, "stop": sig, "cmds": cmds, "by": _h, "excerpt": NL.excerpt(body)}
    killed = bool(state.killed)
    act_ok, act_why, act_kind = _nl_activation(code, binding, lines=lines, state=state, now=now) if on \
        else (False, "", False)
    items = NL.build_items(binding, NM.engine_items(binding, lines, state, code, now),
                           max_items=nl_set["pol"]["max_items_per_mail"]) if on else []
    rep = NL.interpret_reply(body, items, classifier=classifier if on else None, network=NM.NETWORK,
                             policy=nl_set.get("policy") if on else None, verb_state=NM.VERB_STATE, budget=budget,
                             known_codes=known, activation=act_ok, killed=killed, rules=None if on else False)
    interp = rep.interp
    if not on and not interp.kill:
        return None             # tầng tự nhiên TẮT tường minh: không dừng thì để đường cũ (LENH_SAI) như trước
    if act_kind and not act_ok and not interp.kill:
        # trả lời thư cấp mã KICHHOAT cũ / không trỏ thẳng: câu đồng ý / "kích hoạt" → chỉ dẫn, KHÔNG kích hoạt
        try:
            agree = bool(NR.read(NL.scrub_text(body), [], activation=True).activation)
        except Exception:  # noqa: BLE001
            agree = False
        if not (agree or interp.needs_clarify):
            return None
        note = (f"Máy CHƯA KÍCH HOẠT: {act_why}. Muốn kích hoạt: bấm Trả lời ngay trên thư cấp mã KICHHOAT mới nhất "
                "và viết 'đồng ý' (người owner), hoặc dùng dòng KICHHOAT trong thư đó.")
        stub = NL.Interpretation(path="activation_refused", confidence=interp.confidence, excerpt=interp.excerpt)
        return {"mh": mh, "m": m, "bound": True, "binding": binding, "interp": stub, "items": [], "kill": False,
                "cmds": [], "needs_confirm": False, "by": _h, "note": note, "activation_refused": act_why}
    if not interp.kill and not items and interp.path in ("no_items", "disabled") and not interp.needs_clarify:
        return None             # trả lời thư không có mục (báo cáo/cảnh báo) mà không có ý gì: không làm phiền
    res = interp.resolved
    if res is not None and not killed and any(p.get("verb") == "TIEPTUC" for p in res.product_verbs):
        # sản phẩm đang KHÔNG dừng: TIẾP TỤC vô nghĩa → bỏ (không xin "đúng" cho việc không làm)
        res.product_verbs = [p for p in res.product_verbs if p.get("verb") != "TIEPTUC"]
        res.notes.append("sản phẩm đang chạy (không dừng) — bỏ ý TIẾP TỤC")
        interp.confirm_reasons = [x for x in interp.confirm_reasons if "TIẾP TỤC" not in x]
        if not interp.needs_clarify:
            NM.recompute_needs_confirm(interp)
    # Ý an toàn (Interpretation.actionable: từ chối…) áp NGAY kể cả khi thư mơ hồ / cần xác nhận; ý còn lại chờ "đúng"
    acts = interp.actionable
    pvs = interp.product_actions
    via = interp.via or "rules"
    cmds = _nl_cmds(code, kill=interp.kill, intents=acts, product_verbs=pvs, source=interp.path, via=via,
                    excerpt=interp.excerpt)
    if interp.activation and act_ok and not interp.kill:
        cmds.append(_NLCmd("KICHHOAT", [code, ""], nl_verb="KICHHOAT", source="activation", via=via,
                           excerpt=interp.excerpt, issue_id=str(binding.record.get("issue_id") or "")))
    # thư không có việc gì (cảm ơn / "để mai" / ý trên mục đã xong) → ghi sổ đã đọc nhưng KHÔNG gửi thư báo lại (đỡ ồn —
    # tầng tự nhiên bật mặc định cho mọi thư trên luồng bot)
    quiet = (res is not None and res.ok and not res.ambiguous and not res.has_effect() and not res.notes
             and not interp.kill and not interp.needs_confirm and not interp.activation and not cmds)
    needs_confirm = bool(interp.needs_confirm and res is not None)
    hint = None
    if str(binding.record.get("mail_kind") or "") == "UNDERSTOOD" and not cmds and not interp.kill             and not interp.activation:
        # NL-SAFETY-4 (như UAC): thư "Đã hiểu" chỉ mang mục máy ĐÃ làm. "ok" / "đúng rồi" / "ok cảm ơn" lên nó = lời đã
        # đọc → không làm gì, không gửi thư, không bản ghi hỏi lại; câu khác không có việc → chỉ đường về thư đề xuất
        if _ack_only(body):
            quiet, needs_confirm = True, False
        elif not needs_confirm:
            hint = ("Thư 'Đã hiểu' này chỉ áp cho mục máy vừa làm. Mục khác của thư đề xuất: bấm Trả lời ngay trên "
                    "thư đề xuất đó.")
    return {"mh": mh, "m": m, "bound": True, "binding": binding, "interp": interp, "items": items,
            "kill": interp.kill, "cmds": cmds, "needs_confirm": needs_confirm, "hint": hint,
            "by": _h, "kill_seq": _last_kill_seq(state) if killed else None, "reread_of": reread_of, "quiet": quiet}


def _ack_only(text: str) -> bool:
    """Câu chỉ là lời ừ / ok / đúng rồi / cảm ơn (không chọn mục, không ý khác) — cùng phép thử với UAC
    approvals._ack_only: trả lời như vậy lên thư báo "Đã hiểu" là lời đã đọc."""
    from autopilot_core import nl_intent as NL
    from autopilot_core import nl_rules as NR
    try:
        rd = NR.read(NL.scrub_text(text), [])
    except Exception:  # noqa: BLE001
        return False
    return rd.status == "MATCH" and bool(rd.cats) and set(rd.cats) <= {"APPROVE_W", "YES_SOLO"}


def _confirm_author_ok(record: dict, handle: Optional[str]) -> bool:
    """Thư trả lời thư xin xác nhận chỉ tính khi từ ĐÚNG người viết thư gốc (bản ghi `by`). Bản ghi cũ không có `by`
    → người gửi phải có trong danh sách người duyệt (có handle)."""
    by = str((record or {}).get("by") or "").strip().lower()
    me = str(handle or "").strip().lower()
    return (bool(me) and me == by) if by else bool(me)


def _nl_finish(code: str, job: dict, *, results: list[dict], now: datetime, ledger_dir: Path, keys: dict,
               nl_set: dict, mailer: Optional[Callable], send: bool) -> list[dict]:
    """Sau khi áp: thư trả lời trong cùng luồng ("Đã hiểu: … — đã làm: …", thư HỎI LẠI lựa chọn đánh số hoặc xin xác
    nhận) + dòng NL_INTENT (nguồn hiểu via + câu gốc rút gọn đã lọc — N-f) (+ NL_CONFIRM_PENDING). Trả thêm một kết quả
    tóm tắt {verb: "NL", …} cho báo cáo/CLI. Lỗi gửi không làm hỏng lượt."""
    from email.utils import parseaddr
    from asa_autopilot import nlmail as NM
    from autopilot_core import nl_intent as NL
    m, binding = job["m"], job.get("binding")
    pol = nl_set.get("pol") or NL.nl_policy(None)
    name = product_name(code)
    to = [a for a in [parseaddr(str(getattr(m, "from_addr", "") or ""))[1]] if a]
    detail: dict = {}
    confirm_sha = None
    if "confirm_status" in job:
        st = job["confirm_status"]
        interp = NL.Interpretation(path="confirm", kill=bool(job.get("kill")), stop=job.get("stop"))
        if job.get("clarify"):
            head = {"APPLY": "Đã hiểu lựa chọn của bạn — máy làm theo lựa chọn đó.",
                    "DROP": "Đã hiểu: bạn chọn KHÔNG LÀM GÌ — máy bỏ các lựa chọn đang chờ.",
                    "UNCLEAR": "Máy chưa hiểu câu trả lời nên CHƯA LÀM GÌ. Trả lời MỘT số trong thư hỏi lại, hoặc "
                               "viết lại rõ hơn.",
                    "NOT_AUTHOR": "Chỉ người đã trả lời thư gốc mới chọn được — máy CHƯA LÀM GÌ, các lựa chọn vẫn chờ "
                                  "người đó trả lời.",
                    "KILL": "Đã hiểu: DỪNG sản phẩm của luồng này (mọi lựa chọn đang chờ bị bỏ)."}.get(st, "")
        else:
            head = {"APPLY": "Đã hiểu: bạn XÁC NHẬN — máy làm các lệnh đã hỏi.",
                    "DROP": "Đã hiểu: bạn KHÔNG xác nhận — máy BỎ các lệnh đã hỏi, chưa làm gì.",
                    "UNCLEAR": "Máy chưa hiểu câu xác nhận nên CHƯA LÀM GÌ. Trả lời 'đúng' để làm, hoặc 'không' để bỏ.",
                    "NOT_AUTHOR": "Chỉ người đã trả lời thư gốc mới xác nhận hoặc bỏ được — máy CHƯA LÀM GÌ, lệnh vẫn "
                                  "chờ người đó trả lời.",
                    "KILL": "Đã hiểu: DỪNG sản phẩm của luồng này (mọi lệnh chờ xác nhận bị bỏ)."}.get(st, "")
        text = NM.reply_text(code, name, interp, results, head=head)
        detail = {"schema": NL.NL_SCHEMA, "path": "confirm", "via": "rules", "confirm_status": st,
                  "clarify": bool(job.get("clarify")), "message_id_sha256": NL.msgid_sha(getattr(m, "message_id", "")),
                  "excerpt": str(job.get("excerpt") or "") if st != "NOT_AUTHOR" else ""}
        if st in ("APPLY", "DROP", "KILL"):
            confirm_sha = binding.message_id_sha256 if binding is not None else None
        summary = head
    else:
        interp = job["interp"]
        exp_vi = None
        if job.get("needs_confirm"):
            exp_dt = now + timedelta(hours=int(pol["confirm_ttl_hours"]))
            exp_vi = exp_dt.strftime("%d/%m %H:%M UTC")
        text = NM.reply_text(code, name, interp, results, confirm_expires_vi=exp_vi, head=job.get("note"),
                             note=job.get("hint"))
        detail = NM.scrub_detail(NL.ledger_detail(interp, message_id=getattr(m, "message_id", "")))
        if job.get("activation_refused"):
            detail["activation_refused"] = str(job["activation_refused"])[:200]
        summary = job.get("note") or NL.understood_vi(interp, confirm_expires_vi=exp_vi, lead="Đã hiểu")
        if job.get("reread_of"):
            confirm_sha = job["reread_of"]          # thư hỏi lại đã được trả lời bằng câu mới — đóng bản ghi đó
            detail["reread_of"] = job["reread_of"]
    detail.update({"bound": bool(job.get("bound")), "bind_kind": (binding.record.get("mail_kind") or binding.kind)
                   if binding is not None else None, "bind_via": binding.via if binding is not None else None,
                   "bind_sha": binding.message_id_sha256 if binding is not None else None})
    if confirm_sha:
        detail["confirm_sha"] = confirm_sha
    sent_info: Optional[dict] = None
    err = None
    msg = NM.reply_message(code, m, to=to, text=text) if (job.get("bound") and to and not job.get("quiet")) else None
    if msg is not None and send:
        err, sent_info = _deliver(code, msg, mailer=mailer, thread_id=(binding.thread_id if binding else None)
                                  or str(getattr(m, "thread_id", "") or "") or None)
    elif msg is not None:
        err = "không gửi (máy không giữ khoá / lượt khô)"
    ents = [L.entry(M.LedgerEvent.NL_INTENT, product=code, mail_hash=job["mh"], nl=detail,
                    results=[{"verb": r.get("verb"), "ok": r.get("ok"), "proposal_id": r.get("proposal_id")}
                             for r in results],
                    reply_sent=bool(sent_info) and err is None, reply_error=(err or "")[:200] or None)]
    if job.get("needs_confirm"):
        mid = (sent_info or {}).get("message_id") or (str(msg.get("Message-ID") or "") if msg is not None else "")
        tok_exp = None                       # hạn xác nhận ≤ hạn mã gốc của mọi đề xuất BỊ GIỮ (ý an toàn đã áp)
        ids = NM.held_ids(interp)
        for ln in L.read(ledger_dir):
            if ln.get("event") == M.LedgerEvent.NOTIFIED.value and ln.get("proposal_id") in ids:
                e = clock.parse_ts((ln.get("scope") or {}).get("expires_at"))
                if e is not None and (tok_exp is None or e < tok_exp):
                    tok_exp = e
        rec = NL.confirm_record(interp, message_id=mid, now=now, ttl_hours=int(pol["confirm_ttl_hours"]),
                                token_expires_at=tok_exp, thread_id=(sent_info or {}).get("thread_id")
                                or (binding.thread_id if binding else None), product=code, network=NM.NETWORK)
        rec["by"] = job.get("by")           # chỉ người viết thư gốc xác nhận / chọn được (_confirm_author_ok)
        if "TIEPTUC" in NL.record_verbs(rec) and job.get("kill_seq") is not None:
            rec["kill_seq"] = int(job["kill_seq"])     # TIẾP TỤC chỉ gỡ ĐÚNG lần dừng lúc người viết
        if rec.get("message_id_sha256"):
            ents.append(L.entry(M.LedgerEvent.NL_CONFIRM_PENDING, product=code, mail_hash=job["mh"],
                                sent=bool(sent_info) and err is None, **NM.scrub_record(rec)))
    elif sent_info and err is None and binding is not None:
        # thư "Đã hiểu" cũng là thư bot: trả lời tiếp vào nó ('dừng lại', 'hoàn lại', 'chạy lại') vẫn ràng buộc được.
        # NL-SAFETY-4 (16/11/2026, đồng bộ UAC approvals._ack_scope): CHỈ mang các mục thư này báo ĐÃ LÀM (giữ số [n]
        # như thư gốc) — "ok" / "đúng rồi" trả lời lên thư báo không còn đọc lại trên các mục người viết cố ý chưa
        # duyệt; không làm mục nào (DỪNG, TIẾP TỤC, chỉ có ghi chú) → không mục, hạn theo reply_ttl.
        done_ids = {str(r.get("proposal_id") or "") for r in results if r.get("ok")} - {""}
        acted = [dict(x) for x in binding.display_items if str(x.get("action_id") or "") in done_ids]
        rexp = binding.record.get("expires_at") if acted else None
        rec = NM.mail_record(mail_kind="UNDERSTOOD", sent=sent_info,
                             expires_at=rexp or NM.expiry(now, NM.reply_ttl_hours(nl_set.get("policy"))),
                             display_items=acted)
        if rec is not None:
            ents.append(L.entry(M.LedgerEvent.NOTIFIED, product=code, **rec))
    if keys.get("ledger"):
        append(ledger_dir, keys, ents, now)
    return [{"verb": "NL", "ok": err is None and not job.get("needs_confirm"), "via": "nl",
             "nl_via": detail.get("via") or None, "mail_hash": job["mh"],
             "needs_confirm": bool(job.get("needs_confirm")), "detail": summary[:300], "reply_text": text,
             "reply_message_id": str(msg.get("Message-ID") or "") if msg is not None else None,
             "reply_in_reply_to": str(msg.get("In-Reply-To") or "") if msg is not None else None, "reply_error": err,
             "confirm_status": job.get("confirm_status")}]


def _kpi_review_approve(code: str, m: Any, cmd: Any, scope: dict, *, lines: list[dict], ledger_dir: Path,
                        keys: dict, now: datetime, appr: dict, domains: list, bot: Any) -> dict:
    """DUYET một phương án của thư xem lại KPI: mã HMAC đúng scope + còn hạn, người gửi đủ bậc (nâng KPI: OWNER),
    phương án khác của CÙNG lần xem lại chưa được duyệt, đúng tháng của đề xuất → dòng KPI_OVERRIDE / KPI_DECISION
    (chuỗi băm HMAC của sổ). Máy không bao giờ tự nâng KPI — chỉ dòng này đổi KPI máy nhắm."""
    from asa_autopilot import config
    from asa_autopilot import feasible as FE
    from asa_autopilot.core import commands as C
    out: dict = {"ok": False, "detail": ""}
    tok = cmd.args[1] if len(cmd.args) > 1 else ""
    try:
        tz = config.load_control(code).get("org_timezone") or "UTC"
    except M.ConfigError:
        tz = "UTC"
    from asa_autopilot import handover as HO
    if FE.review_decided(lines, code, scope.get("review_id")):
        out["detail"] = "lần xem lại KPI này đã có phương án được duyệt — mã còn lại không còn hiệu lực"
    elif str(scope.get("proposal_id") or "") in set(HO.import_info(lines).get("revoked_reviews") or []):
        # MAIL-ACTIVATION-3: phiếu do máy giữ khoá TRƯỚC phát (mã ký khoá máy cũ) — báo rõ thay vì "mã sai"
        out["detail"] = ("phiếu xem lại KPI này do máy giữ khoá trước phát — hết hiệu lực khi bàn giao máy; dùng phiếu "
                         "mới máy này gửi (mã mới)")
    elif str(scope.get("month") or "") != local_today(now, tz).strftime("%Y-%m"):
        out["detail"] = "đề xuất xem lại KPI của tháng trước — không áp sang tháng này"
    elif not C.verify_token(tok, scope, keys.get("approval", b""), now=now):
        out["detail"] = "mã duyệt sai, hết hạn hoặc không khớp đề xuất"
    else:
        ok, handle, why = _verify_sender(m, appr, domains=domains, need_tier=scope.get("tier"), product=code,
                                          bot_mailbox=bot)
        out["handle"] = handle
        if not ok:
            out["detail"] = why
        else:
            ev, fields = FE.decision_entry(scope, handle=handle, now=now, tz=tz)
            append(ledger_dir, keys, [L.entry(ev, product=code, **fields)], now)
            out["ok"] = True
            out["detail"] = (f"đã duyệt phương án {scope.get('option')} xem lại KPI {scope.get('market')} "
                             f"(hiệu lực tới hết tháng {scope.get('month')})")
    return out


_NEAR_VERBS = ("DUNG", "TIEPTUC", "KICHHOAT", "DUYET", "TUCHOI")


def near_miss_lines(body: str, code: str, *, known_codes: Optional[set] = None) -> list[str]:
    """Dòng MỞ ĐẦU bằng động từ lệnh (không dấu/không phân biệt hoa thường: "Dừng", "dung", "TIEP TUC"…) nhắm đúng
    sản phẩm này (hoặc ALL) mà lõi đọc lệnh chung KHÔNG nhận thành lệnh (vd "DUNG HOAN MA vì CPI cao", "TIEPTUC MA" thiếu
    mã). Lõi chung bỏ qua im lặng ⇒ người tưởng máy đã dừng. ASA báo lại (cảnh báo khẩn với lệnh dừng) — KHÔNG tự
    dừng theo dòng sai cú pháp (ngữ pháp dùng chung với UAC; đổi nghĩa phải sửa ở lõi chung)."""
    from asa_autopilot.core import commands as C
    out: list[str] = []
    for raw in str(body or "").replace("\r\n", "\n").split("\n"):
        clean = C._LINE_PREFIX.sub("", C.clean_text(raw)).strip()
        if not clean:
            continue
        toks = [C.fold(t).strip(".,;:!?()[]") for t in clean.split()]
        if len(toks) >= 2 and toks[0] in ("TIEP", "KICH", "TU") and toks[1] in ("TUC", "HOAT", "CHOI"):
            toks = [toks[0] + toks[1]] + toks[2:]
        if not toks or toks[0] not in _NEAR_VERBS:
            continue
        if C._parse_line(raw, {str(c).upper() for c in known_codes} if known_codes else None) is not None:
            continue
        rest = toks[1:]
        if rest and rest[0] == "HOAN":
            rest = rest[1:]
        target = rest[0] if rest else ""
        if toks[0] in ("DUYET", "TUCHOI"):
            if target.startswith(f"{M.ACTION_PREFIX}-{code}-"):
                out.append(" ".join(toks))
            continue
        if target in (code, "ALL") or (toks[0] == "DUNG" and not target):
            out.append(" ".join(toks))
    return out


def revertable_ups(state: L.LedgerState, *, now: datetime, since: Optional[datetime] = None) -> list[dict]:
    """Lần TĂNG chi (SET) máy đã áp trong 7 ngày và chưa hoàn — đúng tập DUNG HOAN phải trả lại."""
    since = since or (now - timedelta(days=CMD_REVERT_DAYS))
    out = []
    for a in L.executed_since(state, since=since):
        if str(a.get("direction")) != M.Direction.UP.value or str(a.get("op")) != M.Op.SET.value:
            continue
        if a.get("rolled_back_by") or str(a.get("state")) == M.ActionState.ROLLED_BACK.value:
            continue
        try:
            if M.RuleId(a.get("rule_id")) in M.ROLLBACK_RULES:
                continue
        except ValueError:
            pass
        out.append(a)
    return out


def cmd_revert(code: str, *, now: datetime, ledger_dir: Path, keys: dict, client: Any = None, fake: bool = False,
               since: Optional[datetime] = None, action_ids: Optional[set] = None,
               rule: M.RuleId = M.RuleId.CMD_REVERT, worktree_ok: Optional[bool] = None,
               sleep: Any = None, verify: bool = True, stop_tests: bool = False) -> list[dict]:
    """Hoàn các lần TĂNG chi đã áp (mặc định 7 ngày qua) — dùng cho DUNG HOAN và `rollback`. Chạy qua executor + guard.
    Sản phẩm đang DỪNG → không ghi gì, trả []: bên gọi (DUNG HOAN) tự đếm số lần tăng chưa hoàn để báo đúng.
    `stop_tests` (DUNG HOAN, SPEC v3 I8 / Z.4): cộng lệnh tạm dừng MỌI thực thể test đang mở bất kể tuổi
    (testing_asa.stop_all); đọc lỗi → trả thêm một dòng {"state": "STOP_TESTS_ERROR", …} để bên gọi báo thiếu. Mỗi dòng
    trả về mang "stop_test" (True = lệnh tạm dừng test, không phải lệnh hoàn) — dòng đó chưa EXECUTED / ALREADY_APPLIED
    (guard / writer chặn) thì bên gọi cũng báo CHƯA tạm dừng được test."""
    from asa_autopilot import config, facts as F, watch as W
    vkey = keys.get("ledger") if verify else None
    lines, state = load_state(ledger_dir, now, vkey)
    since = since or (now - timedelta(days=CMD_REVERT_DAYS))
    bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
    if bundle.mode == M.Mode.OFF:
        return []                      # đang dừng: không ghi gì (hoàn phải chạy TRƯỚC khi ghi KILL)
    if fake:
        bundle = replace(bundle, mode=M.Mode.LIVE, activated=True)
    tz = bundle.timezone
    today = local_today(now, tz)
    as_of = clock.data_as_of(now, tz, int(bundle.p("global.data_lag_days", 2) or 2))
    facts = F.load_facts(bundle, as_of=as_of, ledger_lines=lines)
    acts: list[M.Action] = []
    for a in L.executed_since(state, since=since):
        aid = a.get("action_id")
        if action_ids is not None and aid not in action_ids:
            continue
        if action_ids is None and str(a.get("direction")) != M.Direction.UP.value:
            continue
        if a.get("rolled_back_by") or str(a.get("state")) == M.ActionState.ROLLED_BACK.value:
            continue
        if M.RuleId(a.get("rule_id")) in M.ROLLBACK_RULES or str(a.get("op")) != M.Op.SET.value:
            continue
        field = M.Field(a.get("field"))
        ref = W.effective_ref(a)
        if ref is None:
            continue
        before, after = a.get("after"), a.get("before")
        direction = W.spend_direction(field, before, after)
        step = round((float(after) - float(before)) / float(before), 4) if field in M.MONEY_FIELDS and before else None
        acts.append(M.Action(action_id=f"PENDING-{len(acts) + 1}", product=code, rule_id=rule, entity=ref, field=field,
                             op=M.Op.SET, before=before, after=after, direction=direction, cell=a.get("cell"),
                             step_pct=step, reason_vi=f"Hoàn {aid} theo lệnh người: đặt lại {field.value} = {after}",
                             parent_action_id=aid))
    n_revert = len(acts)                # lệnh hoàn (ghi ROLLED_BACK); phần sau là lệnh dừng test (không hoàn gì)
    stop_err: list[dict] = []
    if stop_tests:
        busy = {(a.entity.key(), a.field.value) for a in acts}
        try:
            from asa_autopilot import testing_asa as TA
            for x in TA.stop_all(lines, now=now, facts=facts, bundle=bundle) or []:
                if (x.entity.key(), x.field.value) not in busy:
                    x.action_id = f"PENDING-{len(acts) + 1}"
                    acts.append(x)
                    busy.add((x.entity.key(), x.field.value))
        except Exception as e:  # noqa: BLE001 — không lập được lệnh dừng test: báo để người tắt tay
            stop_err.append({"action_id": None, "state": "STOP_TESTS_ERROR", "parent": None,
                             "detail": f"không lập được lệnh tạm dừng thực thể test: {type(e).__name__}: {e}"[:300]})
    if not acts:
        return stop_err
    _assign_ids(acts, state, code, today)
    for a in acts:
        a.cls, a.state = M.ActionClass.AUTO, M.ActionState.PROPOSED
    from asa_autopilot import allocate, memory as MEM, quality as Q
    is_r = is_runner(code)
    ctx = M.RunContext(product=code, now=now, as_of=as_of, slot=M.Slot.POLL, mode=bundle.mode, is_runner=is_r,
                       fake_client=fake, commit=_git_head(), host=R.identity().get("host", ""))
    run = Run(product=code, now=now, today=today, as_of=as_of, slot=M.Slot.POLL, bundle=bundle, ctx=ctx, state=state,
              lines=lines, ledger_dir=ledger_dir, facts=facts, actions=acts, ledger_key=vkey)
    run.memory = MEM.derive(state, bundle)
    run.quality = Q.for_run(facts, state, bundle, today)
    run.alloc = allocate.allocate(facts, bundle, run.memory, state, now=now, quality=run.quality, lines=lines)
    run.gctx = _guard_context(run, runner_ok=is_r or fake, worktree_ok=True)
    guard_plan(run, run.gctx)
    if client is None and not (is_r or fake):
        return [{"action_id": a.action_id, "state": "SHADOW_ONLY", "parent": a.parent_action_id,
                 "stop_test": i >= n_revert} for i, a in enumerate(acts)] + stop_err
    record_plan(run, keys)
    run.lines, run.state = load_state(ledger_dir, now, vkey)
    execute_run(run, keys=keys, client=client, fake=fake, record=False, worktree_ok=worktree_ok, sleep=sleep)
    ents = [L.entry(M.LedgerEvent.ROLLED_BACK, product=code, action_id=a.parent_action_id, rolled_back_by=a.action_id)
            for a in acts[:n_revert] if a.parent_action_id
            and a.state in (M.ActionState.EXECUTED, M.ActionState.ALREADY_APPLIED)]
    append(ledger_dir, keys, ents, now)
    # "stop_test": dòng là lệnh tạm dừng test của DUNG HOAN (không hoàn gì) — bên gọi đếm dòng chưa áp để báo thiếu
    return [{"action_id": a.action_id, "state": a.state.value, "parent": a.parent_action_id,
             "stop_test": i >= n_revert} for i, a in enumerate(acts)] + stop_err


# ----------------------------------------------------------------------------------------------- tóm tắt cho báo cáo
def _data_end(df: Any, as_of: date) -> date:
    try:
        d = df[(df["level"] == "campaign") & (df["date"] <= as_of)]
        m = d["date"].max() if len(d) else None
        return m if isinstance(m, date) else as_of
    except Exception:  # noqa: BLE001
        return as_of


def _sum_daily(df: Any, lo: date, hi: date) -> dict:
    try:
        d = df[(df["level"] == "campaign") & (df["date"] >= lo) & (df["date"] <= hi)]
        sp, ins = float(d["spend"].sum()), float(d["installs"].sum())
    except Exception:  # noqa: BLE001
        sp, ins = 0.0, 0.0
    return {"spend": round(sp, 2), "installs": round(ins, 1), "cpi": round(sp / ins, 2) if ins > 0 else None}


def summarize(run: Run) -> dict:
    """Dict JSON được — đầu vào duy nhất của report.build_daily()."""
    al, b, f = run.alloc, run.bundle, run.facts
    daily = getattr(f, "daily", None)
    month_start = run.today.replace(day=1)
    end = _data_end(daily, run.as_of)       # ngày cuối CÓ dữ liệu camp (≤ as_of) — không in "0 install" cho ngày vắng
    cards = {
        "last_day": {"label": end.isoformat(), **_sum_daily(daily, end, end)},
        "d7": {"label": f"{(end - timedelta(days=6)).isoformat()}..{end.isoformat()}",
               **_sum_daily(daily, end - timedelta(days=6), end)},
        "mtd": {"label": f"{month_start.isoformat()}..{end.isoformat()}",
                **_sum_daily(daily, month_start, end)},
    }
    if end < run.as_of:
        cards["data_gap"] = {"label": f"chưa có dữ liệu {(end + timedelta(days=1)).isoformat()}..{run.as_of.isoformat()}",
                             "expected_as_of": run.as_of.isoformat(), "data_end": end.isoformat()}
    cells = []
    try:
        d = daily[(daily["level"] == "campaign") & (daily["date"] >= month_start) & (daily["date"] <= run.as_of)]
        from asa_autopilot import facts as F
        src_of = dict(getattr(f, "ctype_source", None) or {})
        for (mkt, ct), g in d.groupby(["market", "ctype"]):
            sp, ins = float(g["spend"].sum()), float(g["installs"].sum())
            key = f"{mkt}|{ct}"
            # nguồn loại camp của ô (SPEC v3 §C.3): có camp nào chỉ ĐOÁN loại (theo tên, hoặc suy cấu trúc snapshot) →
            # "name" / "structure" (báo cáo đánh dấu). Mục ctype_source là dict {source, …} → đọc qua ctype_source_value.
            # Khai ở control.campaign_types theo id cũng là người khai → cùng nhóm "declared".
            srcs = {F.ctype_source_value(src_of.get(str(c))) for c in g["campaign_id"].astype(str).unique()} \
                if "campaign_id" in g.columns else set()
            csrc = ("name" if "name" in srcs else "structure" if "structure" in srcs
                    else "none" if "none" in srcs or not srcs
                    else "declared" if srcs <= {"declared", "control"} else "created" if srcs == {"created"}
                    else "mixed")
            cells.append({"cell": key, "market": mkt, "ctype": ct, "ctype_source": csrc,
                          "spend": round(sp, 2), "installs": round(ins, 1),
                          "cpi": round(sp / ins, 2) if ins > 0 else None,
                          "kpi": (al.cell_kpi or {}).get(key) if al else None,
                          "marginal_cpi": (al.cell_marginal_cpi or {}).get(key) if al else None})
    except Exception:  # noqa: BLE001
        pass
    res_by = {r.action_id: r for r in run.results}
    acts = []
    for a in run.actions:
        j = _jsonable(a.to_json())
        r = res_by.get(a.action_id)
        j["exec_state"] = r.state.value if r else None
        j["exec_detail"] = (r.detail if r else "")[:300]
        j["blocked_by"] = [{"gid": g.gid.value, "outcome": g.outcome.value, "detail": g.detail} for g in a.blocked_by()]
        acts.append(j)
    watch = []
    for wr in run.watch:
        old = run.state.actions.get(wr.action_id) or {}
        watch.append({"action_id": wr.action_id, "verdict": wr.verdict.value, "note_vi": wr.note_vi,
                      "metrics": _jsonable(wr.metrics), "rollback_id": wr.rollback.action_id if wr.rollback else None,
                      "entity_key": old.get("entity_key"), "field": old.get("field"),
                      "before": old.get("before"), "after": old.get("after")})
    head = run.state.head_hash if run.state else L.GENESIS
    return _jsonable({
        "product": run.product, "name": product_name(run.product), "today": run.today, "now": run.now,
        "as_of": run.as_of, "slot": run.slot.value, "mode": run.bundle.mode.value, "simulated": run.simulated,
        "is_runner": run.ctx.is_runner, "fake_client": run.ctx.fake_client,
        "kpi_cpi": b.kpi_cpi, "budget_month": b.budget_month, "currency": b.currency,
        "alloc": {k: getattr(al, k) for k in ("month", "budget_month", "kpi_cpi", "kpi_target", "spend_mtd",
                                               "installs_mtd",
                                               "cpi_mtd", "projection_month", "projection_pct", "auto_ceiling_pct",
                                               "approved_ceiling_pct", "hard_ceiling_pct", "experiment_spend_mtd",
                                               "experiment_cap", "notes", "value_factor", "value_k",
                                               "value_block")} | {"regime": al.regime.value,
                                                                              "allowed_ceiling_pct": al.allowed_ceiling_pct}
        if al else None,
        "cards": cards, "cells": cells,
        "campaign_types": [{"campaign_id": cid, **v} for cid, v in sorted((getattr(f, "ctype_source", None)
                                                                             or {}).items())],
        "actions": acts, "skipped": run.skipped, "watch": watch,
        "proposal": run.proposal, "alerts": run.alerts, "memory_changes": run.memory_changes,
        "reconcile": {k: (len(v) if isinstance(v, list) else v) for k, v in (run.reconcile or {}).items()},
        "integrity": {k: v for k, v in (getattr(f, "integrity", {}) or {}).items()},
        "quality": {m: getattr(q.get("state") if isinstance(q, dict) else q, "value", None)
                    for m, q in (run.quality or {}).items()},
        "quality_week": {k: (run.state.quality_week or {}).get(k) for k in ("week", "cohort_start", "cohort_end",
                                                                             "assessed_at")}
        if run.state and run.state.quality_week else None,
        "funnel_check": run.funnel,
        "feasibility": _feas_public(run),
        "product_core": run.core,
        "value": _value_public(run),
        "kpi_reviews":[{k: v for k, v in rv.items() if k != "proposals"}
                        | {"proposals": [{k: v for k, v in pr.items() if k != "scope"} for pr in rv.get("proposals") or []]}
                        for rv in (run.kpi_reviews or [])],
        "kpi_decisions": {k: v for k, v in (run.kpi_decisions or {}).items() if k in ("kpi", "accept", "budget", "invalid")},
        "commands": run.commands, "ledger_head": head, "ledger_seq": run.state.last_seq if run.state else 0,
        "kill_reason": run.state.kill_reason if run.state else "",
        "sources": _sources(run),
        # SPEC v3 §D.8 / §C.4.2: mục "Thử nghiệm nội dung" + "Khung camp" (thực thể máy tạo 30 ngày)
        "tests": run.test_rows,
        "created": _created_rows(run),
        # nhiều máy (14/11/2026): khoá sản phẩm, năng lực ghi, hộp thư hiệu lực, P1 thư, kiểm toán mã, G05, bàn giao
        "hold": _hold_public(run.hold, run.ctx.is_runner),
        "write_capability": cap_public(run.write_cap),
        "report_only": report_only_reason(run),
        "mailbox": run.mailbox,
        "stop_hint": _stop_hint(run),                    # bản THƯ (có địa chỉ hộp khi máy giữ khoá)
        "stop_hint_md": _stop_hint(run, for_md=True),    # bản .md — không email (MAIL-ACTIVATION-6)
        "mail_problems": list(run.mail_problems or []),
        "audit": list(run.audit or []),
        "worktree": run.worktree,
        "former_bot": [x for x in ((run.reconcile or {}).get("former_bot") or []) if isinstance(x, dict)][:20],
        "notes": list(run.notes or []),
    })


def _hold_public(hold: Any, is_r: bool) -> dict:
    c = getattr(hold, "claim", None)
    return {"ok": bool(is_r), "reason": str(getattr(hold, "reason", "") or ""),
            "offline": bool(getattr(hold, "offline", False)),
            "lease_until": (c or {}).get("lease_until") if isinstance(c, dict) else None,
            "holder": holder_text(c) if isinstance(c, dict) and not is_r else ""}


def report_only_reason(run: Run) -> Optional[str]:
    """Lý do lượt này CHỈ BÁO CÁO (máy chưa ghi gì lên Apple) — dòng đầu thư ngày (D6). None = máy ghi được (LIVE, giữ
    khoá, năng lực WRITE_OK) hoặc chạy khô bằng client giả (báo cáo tự ghi rõ 'client GIẢ')."""
    if run.ctx.fake_client or run.simulated:
        return None
    if not run.ctx.is_runner:
        why = str(getattr(run.hold, "reason", "") or "").strip()
        return f"máy này không giữ khoá ASA {run.product}" + (f" ({why})" if why else "")
    cap = run.write_cap or {}
    if cap and cap.get("status") != WRITE_OK:
        return str(cap.get("line") or cap.get("status"))
    if run.bundle.mode == M.Mode.OFF:
        return "sản phẩm đang DỪNG"
    if run.bundle.mode != M.Mode.LIVE:
        return ("chưa KICHHOAT cấu hình hiện hành" if not run.bundle.activated else
                "Mode SHADOW (chưa đủ điều kiện chạy thật — xem mục Chốt)")
    return None


def _holder_box_label(run: Run) -> str:
    """NHÃN hộp thư của máy ĐANG giữ khoá (file khoá → mailbox.label) — không bao giờ địa chỉ email."""
    c = getattr(getattr(run, "hold", None), "claim", None)
    mb = (c or {}).get("mailbox") if isinstance(c, dict) else None
    return str((mb or {}).get("label") or "").strip() if isinstance(mb, dict) else ""


def _stop_hint(run: Run, *, for_md: bool = False) -> str:
    """Dòng 'Muốn dừng…' (D6). Máy GIỮ khoá: hộp thư máy này ĐANG đọc — bản THƯ (`for_md` False) ghi địa chỉ hộp; bản
    .md (báo cáo lưu trong products/<MÃ>/Reports/UA, có thể lên git) chỉ ghi NHÃN hộp + "địa chỉ ở cuối thư ngày" —
    không bao giờ lộ email (MAIL-ACTIVATION-6). Máy KHÔNG giữ khoá: máy này không đọc DUNG cho sản phẩm → KHÔNG bao giờ
    chỉ hộp của máy này; nêu nhãn hộp của máy đang giữ (file khoá) hoặc `claims.py status` (MAIL-ACTIVATION-7)."""
    try:
        from autopilot_core import networks as NET
        code = str(run.product).upper()
        if not run.ctx.is_runner and not run.ctx.fake_client and not run.simulated:
            lab = _holder_box_label(run)
            where = (f"hộp thư của máy đang giữ khoá (nhãn {lab})" if lab else
                     f"hộp thư của máy đang giữ khoá (xem: {R.py_cmd()} scripts/autopilot_core/claims.py status --network "
                     f"{CLAIM_NETWORK} --product {code})")
            return (f"Máy này KHÔNG giữ khoá {CLAIM_NETWORK} {code} nên không đọc lệnh DUNG cho sản phẩm — muốn dừng: "
                    f"trả lời DUNG {code} vào {where}, hoặc trả lời thư báo cáo ngày của máy đó.")
        label = str((run.mailbox or {}).get("label") or "").strip()
        if for_md:
            box = (f"hộp thư bot của máy đang giữ khoá (nhãn {label}; địa chỉ ở cuối thư báo cáo ngày)" if label else
                   "hộp thư bot của máy đang giữ khoá (địa chỉ ở cuối thư báo cáo ngày)")
            return (f"Muốn dừng: trả lời DUNG {code} vào {box} — chỉ dừng ASA: DUNG {code} {CLAIM_NETWORK}. Thư gửi hộp "
                    "khác không tới máy đang chạy.")
        addr = (run.mailbox or {}).get("address") or ""
        if not addr and run.ctx.is_runner and not run.ctx.fake_client:
            addr = bot_address(run.product) or ""
        return NET.stop_hint(run.product, addr or label, CLAIM_NETWORK)
    except Exception:  # noqa: BLE001
        return ""


def _created_rows(run: Run, days: int = 30) -> list[dict]:
    """Thực thể máy tạo (camp) trong `days` ngày theo sổ (STRUCT_CREATED đã kiểm): mã lệnh tạo, tên, mục đích, trạng
    thái live, hạn Apple tự dừng. Đọc lỗi → rỗng (chỉ mất dòng báo cáo)."""
    try:
        f = run.facts
        reg = dict(getattr(f, "created", None) or {})
        ents = getattr(f, "entities", None) or {}
        cut = run.now - timedelta(days=days)
        out = []
        for rec in reg.values():
            if rec.get("kind") not in ("campaign_create", "campaign_clone"):
                continue
            ts = _parse_ts(rec.get("created_at") or rec.get("ts"))
            if ts is not None and ts < cut:
                continue
            cid = str(rec.get("campaign_id") or "")
            es = ents.get(M.EntityRef(M.EntityKind.CAMPAIGN, cid).key()) if cid else None
            out.append({"action_id": rec.get("action_id"), "campaign_id": cid, "name": rec.get("name"),
                        "purpose": rec.get("purpose"), "status": getattr(es, "status", None),
                        "end_date": rec.get("end_date") or getattr(es, "end_time", None)})
        return out
    except Exception:  # noqa: BLE001
        return []


def _parse_ts(v: Any) -> Optional[datetime]:
    if not v:
        return None
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _feas_public(run: Run) -> Optional[dict]:
    from asa_autopilot import feasible as FE
    try:
        return FE.public(run.feasibility)
    except Exception as e:  # noqa: BLE001
        return {"enabled": False, "error": f"{type(e).__name__}: {e}"[:200], "markets": {}}


def _value_public(run: Run) -> Optional[dict]:
    from asa_autopilot import valueguard as VG
    try:
        v = _value_view(run.value)
        return VG.public({k: x for k, x in v.items() if k != "preview"}) if v else v
    except Exception as e:  # noqa: BLE001
        return {"configured": True, "error": f"{type(e).__name__}: {e}"[:200], "markets": {}}


def _sources(run: Run) -> list[str]:
    root = paths.repo_root()
    out = []
    for p in (paths.cleaned_dir(run.product), paths.asa_raw_dir(run.product), paths.portfolio_raw_dir(),
              paths.perf_dir(run.product, run.as_of.year), paths.busmetrics_dir(run.product, run.as_of.year)):
        try:
            out.append(str(Path(p).resolve().relative_to(root.resolve())).replace("\\", "/"))
        except Exception:  # noqa: BLE001
            out.append(Path(p).name)
    return out


# ----------------------------------------------------------------------------------------------- thư
def directory(approvers: Optional[dict] = None) -> Any:
    """Danh bạ EMAIL HỢP NHẤT của máy (D6, MUST-1 15/11/2026): config/autopilot_people.json (chung, commit) ∪ danh bạ
    cục bộ .secrets/asa-autopilot/approvers.json — GỘP email theo handle (cục bộ ∪ chung, bỏ trùng), KHÔNG thay thế:
    người có 2 địa chỉ trong file chung luôn có đủ 2 dù danh bạ cục bộ chỉ ghi 1 (autopilot_core.people.load_directory;
    phần gộp lặp lại ở đây để engine không phụ thuộc cách lõi xử lý handle trùng). Dùng cho MỌI việc: người nhận mọi
    thư (đề xuất, cảnh báo, KICHHOAT, mã lệnh tay, tổng tuần, thư ngày) và địa chỉ người gửi lệnh (sender_book)."""
    from autopilot_core import people as PE
    raw = approvers if approvers is not None else _approvers_file()
    try:
        d = PE.load_directory(paths.repo_root(), local_raw=raw if isinstance(raw, dict) and raw else None)
    except Exception:  # noqa: BLE001 — file chung hỏng / thiếu: chỉ danh bạ cục bộ
        return PE.merge_directories({}, PE.local_emails(raw if isinstance(raw, dict) else None))
    try:
        shared, _errs = PE.load_shared_directory(paths.repo_root())
    except Exception:  # noqa: BLE001
        shared = {}
    for h, es in (shared or {}).items():
        have = list(d.emails.get(h) or [])
        low = {str(x).strip().lower() for x in have}
        add = [e for e in (es or []) if str(e).strip().lower() not in low]
        if add:
            d.emails[h] = have + add
            d.source.setdefault(h, "shared")
    return d


def sender_book(code: Optional[str], approvers: Optional[dict] = None) -> dict:
    """Bảng xác minh NGƯỜI GỬI lệnh thư (DUNG/DUYET/TUCHOI/HOAN/TIEPTUC/KICHHOAT/TEST) — MUST-1 15/11/2026:
    {"approvers": {handle: {emails, tier, products}}} với EMAIL = danh bạ HỢP NHẤT (directory: chung ∪ cục bộ) và BẬC:
      • handle có trong danh bạ cục bộ → bậc / sản phẩm của danh bạ cục bộ (giữ nguyên — thuộc mã khoá approvers);
      • không có trong danh bạ cục bộ (máy mới chưa có approvers.json) → bậc theo control HIỆU LỰC + super_approvers:
        approval_people.super_approvers → OWNER / ALL; control.approvers.owner (đã gộp super) → OWNER / sản phẩm này;
        control.approvers.leader → LEADER / sản phẩm này;
      • handle chỉ có email trong file chung, không bậc → NONE (nhận ra người gửi cho DUNG, không duyệt được gì).
    Lệnh TIEPTUC/KICHHOAT/TEST vẫn đòi người gửi thuộc control.approvers (command_verb_approvers), DUYET qua G22 —
    bảng này không nới quyền vượt control. Đọc control lỗi → chỉ danh bạ cục bộ + super_approvers."""
    raw = approvers if approvers is not None else _approvers_file()
    if isinstance(raw, dict) and isinstance(raw.get("approvers"), dict):
        table = raw["approvers"]
    elif isinstance(raw, dict):
        table = {h: v for h, v in raw.items() if isinstance(v, dict) and not str(h).startswith("_")}
    else:
        table = {}
    dirx = directory(raw if isinstance(raw, dict) else {})
    out: dict[str, dict] = {}

    def _emails(*groups: Iterable[Any]) -> list[str]:
        seen: list[str] = []
        for g in groups:
            for e in g or []:
                s = str(e).strip().lower()
                if "@" in s and s not in seen:
                    seen.append(s)
        return seen
    for h, v in table.items():
        if str(h).startswith("_") or not isinstance(v, dict):
            continue
        ent = dict(v)
        ent["emails"] = _emails(v.get("emails") or [], dirx.get(str(h)))
        out[str(h)] = ent
    try:
        from asa_autopilot import config
        ppl = config.approval_people() or {}
    except Exception:  # noqa: BLE001
        ppl = {}
    sup = _handles(list(ppl.get("super_approvers") or []))
    owners: list[str] = []
    leaders: list[str] = []
    if code:
        try:
            from asa_autopilot import config
            ctl = config.load_control(str(code).upper())
            ap = ctl.get("approvers") if isinstance(ctl.get("approvers"), dict) else {}
            owners, leaders = _handles(ap.get("owner")), _handles(ap.get("leader"))
        except Exception:  # noqa: BLE001 — control lỗi: chỉ danh bạ cục bộ + super_approvers
            owners, leaders = [], []
    derived = [(h, "OWNER", ["ALL"]) for h in sup]
    derived += [(h, "OWNER", [str(code).upper()]) for h in owners]
    derived += [(h, "LEADER", [str(code).upper()]) for h in leaders]
    for h, tier, prods in derived:
        if h in out:
            continue
        es = _emails(dirx.get(h))
        if es:
            out[h] = {"emails": es, "tier": tier, "products": prods, "source": "control"}
    for h in sorted(getattr(dirx, "emails", {}) or {}):
        if h not in out:
            es = _emails(dirx.get(h))
            if es:
                out[h] = {"emails": es, "tier": "NONE", "products": [], "source": "directory"}
    return {"approvers": out}


def _book_addresses(appr: Any) -> set:
    table = appr.get("approvers") if isinstance(appr, dict) and isinstance(appr.get("approvers"), dict) else \
        (appr if isinstance(appr, dict) else {})
    return {str(e).strip().lower() for v in table.values() if isinstance(v, dict) for e in (v.get("emails") or [])
            if "@" in str(e)}


def _verify_sender(m: Any, appr: Any, *, domains: list, need_tier: Optional[str], product: Optional[str],
                   bot_mailbox: Any) -> tuple:
    """autopilot_core.commands.verify_sender với danh bạ HỢP NHẤT (MUST-1): địa chỉ người gửi ĐƯỢC GHI TƯỜNG MINH
    trong danh bạ (file chung đã review / danh bạ cục bộ — vd hộp cá nhân của người duyệt toàn cục) được nhận dù domain
    ngoài company_domains — CHỈ địa chỉ đó (không mở cả domain); Authentication-Results (dmarc/dkim căn chỉnh domain
    người gửi), header máy dựng, hộp bot, bậc + sản phẩm vẫn kiểm như cũ."""
    from email.utils import parseaddr
    from asa_autopilot.core import commands as C
    addr = parseaddr(str(getattr(m, "from_addr", "") or ""))[1].strip().lower()
    doms = list(domains or [])
    if addr and "@" in addr and addr in _book_addresses(appr):
        dom = addr.rsplit("@", 1)[1]
        if dom not in {str(d).strip().lower().lstrip("@") for d in doms}:
            doms.append(dom)
    return C.verify_sender(m, appr, domains=doms, need_tier=need_tier, product=product, bot_mailbox=bot_mailbox)


def _emails_for(handles: Iterable[str], *, approvers: Optional[dict] = None) -> list[str]:
    """Email của các handle theo danh bạ hiệu lực (directory) — không còn chỉ máy runner mới phân giải được."""
    return list(directory(approvers).emails_for([str(h) for h in (handles or [])]))


def always_cc_problems(approvers: Optional[dict] = None) -> list[str]:
    """P1 (D6): handle always_cc KHÔNG có email trong danh bạ hiệu lực → thư vẫn gửi nhưng chưa Cc được người đó.
    Chữ = autopilot_core.people.missing_cc_problem (preflight + báo cáo ngày)."""
    from autopilot_core import people as PE
    try:
        _emails, missing = PE.always_cc_status(always_cc_handles(), directory(approvers))
    except Exception as e:  # noqa: BLE001
        return [f"không kiểm được email của người luôn Cc: {type(e).__name__}: {e}"[:200]]
    return [PE.missing_cc_problem(h) for h in missing]


def schedule_health_problems() -> list[dict]:
    """E2E-REAL-5 / GIT-CLAIMS-4: sức khoẻ lịch đã cài của MÁY NÀY (autopilot_core.autoupdate.health — không mạng): lần tự
    cập nhật lịch sau pull lỗi (P1), lịch đã cài (Task Scheduler / launchd) lệch code / policy / múi giờ (P2 — reset /
    rebase không qua hook), python đã ghi lúc cài mất (P1). Máy chưa cài → []. Preflight + dòng đầu báo cáo ngày. Không bao giờ ném."""
    try:
        from autopilot_core import autoupdate as AU
        hh = AU.health(Path(paths.repo_root()))
    except Exception as e:  # noqa: BLE001
        return [{"severity": "P2", "text": f"không kiểm được lịch đã cài trên máy: {type(e).__name__}: {e}"[:240]}]
    return [{"severity": str(p.get("severity") or "P2"), "text": _no_email(str(p.get("text") or ""))}
            for p in (hh.get("problems") or []) if isinstance(p, dict) and p.get("text")]


def schedule_label() -> str:
    """MAC-REAL-10 (như UAC run.schedule_label): tiền tố dòng sức khoẻ lịch theo NỀN đã ghi lúc cài (installed.json →
    taskreg.scheduler_name) — Windows "Lịch Task Scheduler của máy", macOS "Lịch launchd (LaunchAgent) của máy". Nhiều
    nền / chưa cài → nền đang chạy; lỗi → "Lịch của máy". Không bao giờ ném."""
    try:
        from autopilot_core import taskreg as TR
        inst = TR.load_installed(Path(paths.repo_root()))
        plats = {str(e.get("platform") or "") for e in (inst.get("entries") or {}).values()
                 if isinstance(e, dict)} - {""}
        return f"Lịch {TR.scheduler_name(next(iter(plats)) if len(plats) == 1 else None)} của máy"
    except Exception:  # noqa: BLE001 — chữ in, không bao giờ làm hỏng lượt
        return "Lịch của máy"


# Loại thư → người nhận (mail_recipients). Thư cần người DUYỆT: người duyệt (control.approvers hiệu lực) không có trong
# khối recipients vẫn được thêm vào Cc — thư cấp mã/đề xuất không bao giờ thiếu người có quyền duyệt.
MAIL_KINDS = ("REPORT", "PROPOSAL", "KPI_REVIEW", "ALERT", "TIEPTUC", "KICHHOAT")
APPROVAL_MAIL_KINDS = ("PROPOSAL", "KPI_REVIEW", "TIEPTUC")


def _handles(v: Any) -> list[str]:
    out: list[str] = []
    for h in (v if isinstance(v, list) else []):
        if isinstance(h, str) and h.strip() and h not in out:
            out.append(h)
    return out


def command_verb_approvers(ctl: Optional[dict], verb: str) -> list[str]:
    """Handle được DÙNG mã TIEPTUC / KICHHOAT theo control HIỆU LỰC (approvers đã gộp super_approvers vào owner):
    KICHHOAT = owner; TIEPTUC = owner ∪ leader. Thư cấp mã chỉ tới những người này (+ always_cc chỉ khi chính họ nằm
    trong tập) và lúc nhận lệnh, người gửi phải thuộc tập này NGOÀI bậc trong danh bạ runner (verify_sender) — danh
    bạ rộng hơn control không mở được quyền chạy tiếp/kích hoạt (cùng phép với UAC approvals.control_tier)."""
    ctl = ctl if isinstance(ctl, dict) else {}
    appr = ctl.get("approvers") if isinstance(ctl.get("approvers"), dict) else {}
    owners, leaders = _handles(appr.get("owner")), _handles(appr.get("leader"))
    if verb == "KICHHOAT":
        return owners
    if verb == "TIEPTUC":
        return list(dict.fromkeys(owners + leaders))
    raise ValueError(f"không có tập người dùng mã cho {verb!r}")


def mail_recipients(ctl: Optional[dict], kind: str) -> tuple[list[str], list[str]]:
    """(To, Cc) dạng HANDLE của một loại thư theo control (owner decision 11/11/2026: To = người phụ trách UA + Leader
    MKT, Cc = người theo dõi — khai ở control.recipients {to, cc}). always_cc toàn cục KHÔNG ở đây: _deliver thêm ở
    điểm gửi duy nhất. Thư MANG MÃ chạy tiếp/kích hoạt chỉ tới người được dùng mã (command_verb_approvers): KICHHOAT =
    chủ sở hữu (approvers.owner hiệu lực — gồm super_approvers); TIEPTUC = owner + leader — với khối recipients thì giữ
    vị trí To/Cc của họ trong khối, bỏ người không có quyền, thêm người duyệt còn thiếu vào Cc. Chưa khai `recipients`
    → khai báo cũ: REPORT = report_recipients; PROPOSAL/KPI_REVIEW = mọi người duyệt; TIEPTUC = owner + leader; ALERT =
    report_recipients ∪ người duyệt (như trước 11/11/2026)."""
    if kind not in MAIL_KINDS:
        raise ValueError(f"loại thư lạ {kind!r}")
    ctl = ctl if isinstance(ctl, dict) else {}
    appr = ctl.get("approvers") if isinstance(ctl.get("approvers"), dict) else {}
    owners, leaders = _handles(appr.get("owner")), _handles(appr.get("leader"))
    if kind == "KICHHOAT":
        return owners, []
    rec = ctl.get("recipients")
    if kind == "TIEPTUC" and isinstance(rec, dict):
        allowed = command_verb_approvers(ctl, "TIEPTUC")
        to = [h for h in _handles(rec.get("to")) if h in allowed]
        cc = [h for h in _handles(rec.get("cc")) if h in allowed and h not in to]
        cc += [h for h in leaders + owners if h not in to and h not in cc]
        return (to, cc) if to else (cc, [])
    if isinstance(rec, dict):
        to = _handles(rec.get("to"))
        cc = [h for h in _handles(rec.get("cc")) if h not in to]
        if kind in APPROVAL_MAIL_KINDS:
            cc += [h for h in leaders + owners if h not in to and h not in cc]
        return to, cc
    approvers_all = list(dict.fromkeys(leaders + owners))
    if kind == "REPORT":
        return _handles(ctl.get("report_recipients")), []
    if kind in ("PROPOSAL", "KPI_REVIEW"):
        return approvers_all, []
    if kind == "TIEPTUC":
        return list(dict.fromkeys(owners + leaders)), []
    return list(dict.fromkeys(_handles(ctl.get("report_recipients")) + approvers_all)), []


def always_cc_handles() -> list[str]:
    """Handle luôn được Cc MỌI thư autopilot (approval_people.always_cc của config/autopilot_core.json)."""
    try:
        from asa_autopilot import config
        ppl = config.approval_people() or {}
    except Exception:  # noqa: BLE001 — không đọc được file chung: không Cc ai (file hỏng đã dừng mọi network)
        ppl = {}
    return list(ppl.get("always_cc") or [])


def add_always_cc(msg: Any, only: Optional[Iterable[str]] = None) -> list[str]:
    """Thêm email của always_cc (danh bạ người duyệt của runner) vào Cc của thư — bỏ trùng với To/Cc (autopilot_core.
    people.add_cc). Địa chỉ hỏng trong danh bạ bị bỏ qua (preflight báo). Trả các địa chỉ đã thêm. `only` (thư mang
    mã TIEPTUC/KICHHOAT): chỉ Cc người luôn-Cc NẰM TRONG tập này (người được dùng mã đó)."""
    from autopilot_core import people as PEOPLE
    added: list[str] = []
    hs = always_cc_handles()
    if only is not None:
        allow = set(only)
        hs = [x for x in hs if x in allow]
    for e in _emails_for(hs):
        try:
            added += PEOPLE.add_cc(msg, [e])
        except (ValueError, TypeError, AttributeError, KeyError):
            continue
    return added


def build_mail(code: str, *, to: list[str], subject: str, text: str, cc: Optional[list[str]] = None) -> Any:
    """Thư autopilot (hộp thư bot) qua send_email.build_autopilot_message; không dựng được → EmailMessage nháp."""
    from email.message import EmailMessage
    rcpt = to or ["chua-khai-nguoi-nhan@invalid.invalid"]
    cc = [c for c in (cc or []) if c not in rcpt]
    try:
        import send_email as SE
        return SE.build_autopilot_message(to=rcpt, subject=subject, product=code, text=text, cc=cc or None)
    except BaseException:  # noqa: BLE001 — SystemExit/SendRefused: vẫn dựng nháp để xem
        msg = EmailMessage()
        msg["To"] = ", ".join(rcpt)
        if cc:
            msg["Cc"] = ", ".join(cc)
        msg["Subject"] = subject
        msg["X-Draft"] = "nhap-khong-gui"
        msg.set_content(text)
        return msg


def build_kind_mail(code: str, ctl: Optional[dict], kind: str, *, subject: str, text: str) -> Any:
    """build_mail với người nhận theo loại thư (mail_recipients → email ở danh bạ runner)."""
    to_h, cc_h = mail_recipients(ctl, kind)
    return build_mail(code, to=_emails_for(to_h), cc=_emails_for(cc_h), subject=subject, text=text)


def send_mail(code: str, msg: Any, *, thread_id: Optional[str] = None) -> tuple[Optional[str], Optional[dict]]:
    """Gửi thật — CHỈ máy GIỮ khoá (ASA, MÃ) (D3/D6), qua hộp thư HIỆU LỰC của máy (bot_mailbox: machine.json →
    projects.json). Trả (lỗi, sent): lỗi = chuỗi hoặc None; sent = {id, thread_id, message_id, source} của thư đã đi.
    Message-ID ĐỌC LẠI từ Gmail sau khi gửi (không giả định Gmail giữ Message-ID máy tự đặt); đọc lại hỏng → dùng
    Message-ID máy đặt (`source`="built"). `thread_id`: trả lời trong luồng Gmail đó (thư "Đã hiểu")."""
    if not is_runner(code):
        return f"máy này không giữ khoá ASA {code} — không gửi", None
    try:
        import send_email as SE
        mailbox = bot_mailbox(code)
        if not mailbox:
            return ("chưa có hộp thư bot (install --yes --mailbox <nhãn>, hoặc asa_autopilot_mailbox trong "
                    "config/projects.json) — không gửi"), None
        if mail_backend(mailbox) == "imap":
            # mail nội bộ: always_cc đã thêm ở _deliver (điểm gửi duy nhất) → private=True để lớp gửi KHÔNG thêm lần nữa
            r = _imap_box(mailbox).send(msg, thread_id=thread_id or None, private=True)
            return None, {"id": r.get("id"), "thread_id": r.get("thread_id"), "message_id": r.get("message_id"),
                          "source": r.get("source") or "built"}
        resp = SE.send_built_message(msg, account=mailbox, thread_id=thread_id or None) or {}
    except BaseException as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}", None
    sent = {"id": resp.get("id"), "thread_id": resp.get("threadId"), "message_id": None, "source": "readback"}
    prev = SE._ACCOUNT
    try:
        SE._ACCOUNT = mailbox
        if resp.get("id"):
            meta = SE._api("GET", f"messages/{resp['id']}",
                           params={"format": "metadata", "metadataHeaders": "Message-ID"})
            sent["message_id"] = SE._header(meta, "Message-ID") or None
    except BaseException:  # noqa: BLE001 — đọc lại hỏng không làm hỏng việc gửi
        pass
    finally:
        SE._ACCOUNT = prev
    if not sent["message_id"]:
        sent["message_id"], sent["source"] = (str(msg.get("Message-ID") or "") or None), "built"
    return None, sent


def _deliver(code: str, msg: Any, *, mailer: Optional[Callable] = None,
             thread_id: Optional[str] = None, private: bool = False,
             always_cc_only: Optional[Iterable[str]] = None) -> tuple[Optional[str], Optional[dict]]:
    """ĐIỂM GỬI DUY NHẤT của mọi thư ASA Autopilot (báo cáo, đề xuất, xem lại KPI, cảnh báo, thư cấp mã, "Đã hiểu",
    biên nhận, cảnh báo khai báo): thêm always_cc toàn cục vào Cc (owner decision 11/11/2026) rồi gửi qua `mailer`
    (giả, selftest) hoặc send_mail. `private=True` = thư mang bí mật riêng một người (mã xác nhận 6 số kiểu UAC — ASA
    hiện không có loại thư này): không Cc; bên gọi tự gửi thư báo KHÔNG có bí mật cho always_cc. `always_cc_only`
    (thư mang mã TIEPTUC/KICHHOAT): chỉ Cc người luôn-Cc nằm trong tập người được dùng mã đó.
    Chuẩn hoá về (lỗi, sent): bộ gửi chỉ trả lỗi|None (giả cũ) → sent lấy Message-ID máy đặt (`source`="built")."""
    import inspect
    if not private:
        add_always_cc(msg, only=always_cc_only)
    fn = mailer or send_mail
    try:
        kw = {"thread_id": thread_id} if thread_id and "thread_id" in inspect.signature(fn).parameters else {}
    except (TypeError, ValueError):
        kw = {}
    r = fn(code, msg, **kw)
    if isinstance(r, tuple):
        err, sent = (r + (None, None))[:2]
    else:
        err, sent = r, None
    if err is None and not (sent or {}).get("message_id"):
        mid = str(msg.get("Message-ID") or "") if hasattr(msg, "get") else ""
        sent = {**(sent or {}), "message_id": mid or None, "source": "built", "thread_id": (sent or {}).get("thread_id")
                or thread_id}
    return err, (sent if err is None else None)


def record_mail(code: str, *, ledger_dir: Path, keys: dict, now: datetime, mail_kind: str, sent: Optional[dict],
                expires_at: Any, display_items: Optional[list] = None, **extra: Any) -> Optional[dict]:
    """Dòng NOTIFIED kind=MAIL cho một thư bot ĐÃ GỬI (băm Message-ID, luồng, hạn trả lời, mục theo thứ tự in) — để
    câu trả lời tự nhiên ràng buộc được đúng thư. Không có Message-ID / không có khoá sổ → không ghi."""
    from asa_autopilot import nlmail as NM
    rec = NM.mail_record(mail_kind=mail_kind, sent=sent, expires_at=expires_at, display_items=display_items, **extra)
    if rec is None or not keys.get("ledger"):
        return None
    append(ledger_dir, keys, [L.entry(M.LedgerEvent.NOTIFIED, product=code, **rec)], now)
    return rec


def send_receipt(code: str, kind: str, day: date, *, sender: Any = None) -> Optional[str]:
    """Biên nhận máy-đọc (autopilot_core.receipts) tới CHÍNH hộp thư bot sau lượt không có thư người đọc (QUALITY) —
    máy canh trên máy dev đọc nó. `sender(code, msg) -> lỗi|None` (selftest: giả); mặc định send_mail (chỉ runner).
    Trả lỗi (chuỗi) hoặc None. Lỗi gửi không làm hỏng lượt."""
    from autopilot_core import receipts as RC
    from asa_autopilot import config
    if not bot_mailbox(code):
        return "chưa khai hộp thư bot (asa_autopilot_mailbox) — không gửi biên nhận"
    why: list = []
    addr = bot_address(code, why=why)      # gửi TỚI địa chỉ thật của hộp bot (trước 11/11/2026: tới NHÃN token)
    if not addr:
        return "không gửi biên nhận: " + ("; ".join(why) or "không xác định được địa chỉ hộp thư bot")
    subject, text = RC.receipt(config.CORE_NETWORK, code, kind, day)
    try:
        return _deliver(code, build_mail(code, to=[addr], subject=subject, text=text), mailer=sender)[0]
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"


NL_HINT = ("Hoặc trả lời bằng lời của bạn trong thư này, không cần đúng cú pháp (vd 'ok duyệt', 'duyệt 1 và 3', "
           "'không', 'chỉ tăng tới 130%', 'dừng lại'): máy báo lại 'Đã hiểu: … — đã làm: …' và chỉ làm khi hiểu chắc "
           "chắn; câu chưa rõ thì máy hỏi lại bằng lựa chọn đánh số và chưa làm gì.")


def proposal_mail(code: str, summary: dict, token: Optional[str], *, nl: bool = False) -> tuple[str, str]:
    p = summary.get("proposal") or {}
    from asa_autopilot import report as RP
    ddmm = date.fromisoformat(summary["today"]).strftime("%d%m")
    subject = f"[{M.SUBJECT_TAG}-DUYET] {summary['name']} đề xuất scale [{ddmm}]"
    lines = [
        f"{summary['name']} — đề xuất đưa spend tháng dự phóng lên {RP.pct(p.get('projection_pct_after'))} "
        f"ngân sách (bậc duyệt {p.get('tier')}).",
        f"Tiền thêm trong tháng: {RP.usd(p.get('usd'))}; install thêm dự kiến: {RP.num(p.get('installs'), 0)}; "
        f"CPI biên ước tính {RP.usd(p.get('marginal_cpi'))}"
        + (f" (dải theo ô {RP.usd(p['marginal_cpi_range'][0])}–{RP.usd(p['marginal_cpi_range'][1])})"
           if p.get("marginal_cpi_range") else "") + ".",
        f"Các lệnh: {', '.join(p.get('actions') or [])}. Mã hết hạn {p.get('expires_at')}.",
        *([f"Trần chi tháng: máy tự vượt tới {RP.pct(p.get('auto_ceiling_pct'))} ngân sách; đề xuất xin duyệt tới "
           f"{RP.pct(p.get('ceiling_pct'))}. Muốn duyệt thấp hơn: ghi mức tuyệt đối, vd 'chỉ tới N%'."]
          if p.get("ceiling_pct") is not None and p.get("auto_ceiling_pct") is not None else []),
        "",
        f"[1] Đề xuất {p.get('proposal_id')} (cả gói lệnh trên).",
        "Đồng ý: trả lời thư này, dòng đầu tiên ghi đúng:",
        f"DUYET {p.get('proposal_id')} {token or '<mã do máy cấp>'}",
        "Không đồng ý: TUCHOI " + str(p.get("proposal_id")) + " <lý do>",
        "Không ai trả lời trong 24 giờ = máy không vượt mức tự vượt.",
    ]
    if nl:
        lines.append(NL_HINT)
    return subject, "\n".join(lines)


def kpi_review_mail(code: str, summary: dict, reviews: list[dict], tokens: dict, *,
                    nl: bool = False) -> tuple[str, str]:
    """[ASA-DUYET] xem lại KPI — mỗi phương án một dòng DUYET <mã> <mã HMAC>. Số do máy tính (feasible.reviews)."""
    from asa_autopilot import report as RP
    ddmm = date.fromisoformat(summary["today"]).strftime("%d%m")
    mk = ", ".join(rv["market"] for rv in reviews)
    subject = f"[{M.SUBJECT_TAG}-DUYET] {summary['name']} xem lại KPI {mk} [{ddmm}]"
    lines = [f"{summary['name']} — máy đề xuất XEM LẠI KPI CPI (máy không bao giờ tự đổi KPI; chọn MỘT phương án).", ""]
    n = 0
    for rv in reviews:
        lines += RP.kpi_review_lines(rv)
        lines.append("Chọn phương án — trả lời thư này, dòng đầu tiên chép đúng MỘT dòng DUYET dưới đây:")
        for pr in rv.get("proposals") or []:
            n += 1               # số thứ tự [n] = đúng thứ tự in, khớp display_items lưu trong sổ (nlmail)
            lines.append(f"[{n}] Phương án ({pr['option']}), người duyệt bậc {pr['tier']}:")
            lines.append(f"DUYET {pr['proposal_id']} {tokens.get(pr['proposal_id']) or '<mã do máy cấp>'}")
        lines.append(f"Hạn trả lời: {rv.get('expires_at')}. Không trả lời: máy giữ ở sàn volume, không siết thêm, "
                     "nhắc lại sau 7 ngày nếu vẫn như vậy.")
        lines.append("")
    lines.append("Không đồng ý phương án nào: TUCHOI <mã> <lý do>.")
    if nl:
        lines.append(NL_HINT)
    return subject, "\n".join(lines)


# ----------------------------------------------------------------------------------------------- cảnh báo khẩn
ALERT_KIND_VI = {"DUNG": "DỪNG", "DOC_LAI": "đọc lại lệch", "DOI_SOAT": "đối soát lệch", "CHAT_LUONG": "chất lượng ĐỎ",
                 "BAO_CAO_LOI": "báo cáo ngày lỗi", "MAT_PHANH": "mất phanh",
                 "DOI_SOAT_SO": "đối soát số lệch (chặn tăng chi)",
                 "LENH_SAI": "lệnh thư sai cú pháp (máy CHƯA làm theo)",
                 "KHAI_BAO": "lỗi khai báo — máy không chạy lượt này",
                 "VOLUME_SUP": "volume sụp (P1)", "KPI_KHA_THI": "KPI không khả thi (P1)",
                 "SAN_VOLUME": "giữ sàn volume (P1)", "CHONG_DOT_TIEN": "siết chống đốt tiền (P1)",
                 "THIEU_TIEU": "thiếu tiêu ngân sách (P1)",
                 "CORE_MISSING": "thiếu đặc tính cốt lõi sản phẩm (chỉ SHADOW)",
                 "CORE_UNFUNDABLE": "keyword cốt lõi không có tiền chạy (P1)",
                 "NL_TAT": "thiếu trợ lý đọc thư — chỉ hiểu câu thường gặp, câu lạ thì hỏi lại",
                 "HOP_THU": "hộp thư bot không đọc được — chỉ phanh/giảm (P1)",
                 "CHUA_PHAN_LOAI": "camp chưa phân loại — máy không đụng, cần người xử lý",
                 "CHO_CHIA_GHI": "giữ thư kích hoạt — chìa ghi chưa dùng được cho org",
                 "HOP_THU_TRUNG": "hộp thư bot trùng hộp thư người duyệt — thư DUNG của họ bị bỏ, chỉ phanh/giảm (P1)"}
_STOP_KINDS = ("DUNG", "DOC_LAI", "DOI_SOAT")


_ALERT_NUM = re.compile(r"(?<![\w:/·|-])\d+(?:[.,]\d+)*(?:\s?%|\s?USD)?")


def _kill_subject(state: Any) -> str:
    """Chủ thể ổn định của một lần DỪNG = `kill:<sự kiện>:<số dòng>` của dòng dừng mới nhất còn hiệu lực trên sổ (KILL,
    sự kiện tự dừng của executor…). Dòng không có số (sổ hỏng/sai chuỗi) → `kill:<sự kiện>:<8 ký tự băm lý do>`.
    `kill:switch` CHỈ khi sổ không có dòng dừng nào còn hiệu lực (dòng mới nhất là RESUME hoặc chưa có) — tức dừng
    đến từ công tắc / file dừng khẩn. Hai lần dừng khác nhau trong cùng ngày ⇒ hai khoá khác nhau."""
    kills = list(getattr(state, "kills", None) or [])
    last = (kills[-1] or {}) if kills else {}
    if not last or str(last.get("event") or "") == "RESUME":
        return "kill:switch"
    event = str(last.get("event") or "KILL")
    seq = last.get("seq")
    if seq is None:
        seq = hashlib.sha256(str(last.get("reason") or "").encode("utf-8")).hexdigest()[:8]
    return f"kill:{event}:{seq}"


def _readback_subject(results: list) -> str:
    """Chủ thể của DOC_LAI = các action_id đọc lại lệch / không xác định của lượt (mỗi sự cố một khoá riêng)."""
    ids = sorted({str(r.action_id) for r in results or []
                  if r.state in (M.ActionState.UNKNOWN, M.ActionState.READBACK_MISMATCH)})
    return "readback:" + ",".join(ids)


def _reconcile_subject(state: Any, rec: dict) -> str:
    """Chủ thể của DOI_SOAT = số dòng KILL đối soát vừa ghi (`reconcile:<seq>`); chưa đọc được dòng đó thì băm các
    khoản lệch (bot_without_ledger + ledger_without_apple) — lần lệch khác ⇒ khoá khác."""
    for k in reversed(list(getattr(state, "kills", None) or [])):
        if k.get("event") == "KILL" and k.get("source") == "reconcile" and k.get("seq") is not None:
            return f"reconcile:{k.get('seq')}"
        if k.get("event") == "RESUME":
            break
    blob = json.dumps({"b": rec.get("bot_without_ledger") or [], "l": rec.get("ledger_without_apple") or []},
                      sort_keys=True, ensure_ascii=False, default=str)
    return "reconcile:" + hashlib.sha256(blob.encode("utf-8")).hexdigest()[:12]


def alert_key(a: dict) -> str:
    """Khoá khử trùng cảnh báo khẩn = loại + CHỦ THỂ ổn định (ô / thực thể / số dòng dừng — trường `subject`), KHÔNG
    phải nguyên văn: chữ cảnh báo nhúng số thay đổi theo lượt (spend, số lệnh…) ⇒ cùng một sự cố không gửi lại trong
    ngày. Cảnh báo chưa khai `subject` → nguyên văn đã bỏ các con số đứng riêng (giữ mã/id dính chữ như M1, C:123)."""
    subj = a.get("subject")
    if subj is None:
        subj = _ALERT_NUM.sub("#", str(a.get("text") or ""))
    return hashlib.sha256(f"{a.get('kind')}|{subj}".encode("utf-8")).hexdigest()[:16]


def alert_mail(code: str, alerts: list[dict], *, today: date) -> tuple[str, str]:
    """[ASA-CANH-BAO] — thư riêng cho cảnh báo khẩn (không chờ báo cáo ngày). Không chứa mã duyệt/kích hoạt."""
    kinds: list[str] = []
    for a in alerts:
        k = ALERT_KIND_VI.get(str(a.get("kind")), str(a.get("kind")))
        if k not in kinds:
            kinds.append(k)
    subject = f"[{M.SUBJECT_TAG}-CANH-BAO] {product_name(code)} {', '.join(kinds)} [{today.strftime('%d%m')}]"
    lines = [f"Cảnh báo khẩn ASA Autopilot — {product_name(code)} ({code}), {today.strftime('%d/%m/%Y')}.", ""]
    for a in alerts:
        lines.append(f"- {ALERT_KIND_VI.get(str(a.get('kind')), a.get('kind'))}: {a.get('text')}")
    stopped = any(str(a.get("kind")) in _STOP_KINDS for a in alerts)
    lines += ["", ("Máy đã dừng ở trạng thái an toàn (không ghi sửa). Báo cáo ngày ghi chi tiết." if stopped else
                   "Máy KHÔNG tự dừng vì cảnh báo này — cần người xem. Báo cáo ngày ghi chi tiết (nếu dựng được)."),
              f"Dừng toàn bộ sản phẩm (nếu chưa dừng): trả lời thư này, dòng đầu ghi DUNG {code}."]
    return subject, "\n".join(lines)


def send_urgent_alerts(code: str, run: Run, *, keys: dict, ldir: Path, vkey: Optional[bytes], send: bool,
                       mailer: Optional[Callable[[str, Any], Optional[str]]] = None) -> Optional[dict]:
    """Cảnh báo urgent=True (DỪNG, đọc lại lệch, đối soát lệch, chất lượng ĐỎ) → MỘT thư [ASA-CANH-BAO] ngay, qua hộp
    thư bot (runner; `mailer` giả trong selftest). Khử trùng: cảnh báo đã có dòng ALERT gửi được trong ngày (múi giờ
    org) thì không gửi lại. Ghi dòng ALERT (khoá cảnh báo, loại, đã gửi chưa — không ghi địa chỉ email)."""
    urgent = [a for a in run.alerts if a.get("urgent")]
    if not urgent:
        return None
    lines, _st = load_state(ldir, run.now, vkey)
    sent_today: set = set()
    for rec in lines:
        if rec.get("event") != M.LedgerEvent.ALERT.value or not rec.get("sent"):
            continue
        t = clock.parse_ts(rec.get("ts"))
        if t is not None and local_today(t, run.bundle.timezone) == run.today:
            sent_today.update(rec.get("alert_keys") or [])
    fresh = [a for a in urgent if alert_key(a) not in sent_today]
    # DUNG theo sau DOC_LAI/DOI_SOAT: chỉ nén khi cảnh báo che nó nằm trong thư NÀY (khoá mới); DOC_LAI/DOI_SOAT đã gửi
    # trước đó trong ngày (khoá cũ) thì DUNG vẫn đi. Khoá DUNG bị nén KHÔNG ghi vào dòng ALERT — lượt sau (chế độ OFF)
    # vẫn gửi đúng một thư DỪNG nhắc trạng thái như trước.
    fresh_keys = {alert_key(a) for a in fresh}
    covered = [a for a in fresh if set(a.get("covered_by") or ()) & (fresh_keys - {alert_key(a)})]
    fresh = [a for a in fresh if a not in covered]
    if not fresh:
        return {"skipped": "đã gửi các cảnh báo này hôm nay", "alerts": urgent, "sent": False}
    subj, text = alert_mail(code, fresh, today=run.today)
    msg = build_kind_mail(code, run.bundle.control or {}, "ALERT", subject=subj, text=text)
    err, sent = _deliver(code, msg, mailer=mailer) if send else (None, None)
    if keys.get("ledger"):
        append(ldir, keys, [L.entry(M.LedgerEvent.ALERT, product=code, alert_keys=[alert_key(a) for a in fresh],
                                    kinds=[a.get("kind") for a in fresh], sent=bool(send and err is None),
                                    error=(err or "")[:200])], run.now)
        if send and err is None:          # trả lời thư cảnh báo ('dừng lại') ràng buộc được với đúng thư này
            from asa_autopilot import nlmail as NM
            record_mail(code, ledger_dir=ldir, keys=keys, now=run.now, mail_kind="ALERT", sent=sent,
                        expires_at=NM.expiry(run.now, NM.reply_ttl_hours(run.bundle.policy)))
    return {"subject": subj, "text": text, "msg": msg, "sent": bool(send and err is None), "error": err,
            "alerts": fresh}


# ----------------------------------------------------------------------------------------------- báo cáo
def write_report(summary: dict, *, out_dir: Optional[Path] = None, write_md: bool = True,
                 narrate: bool = False, narrative_runner: Any = None) -> dict:
    """Dựng .md (qua report_lint) + .eml nháp. Trả {"md_path","eml_path","subject","lint","narrative"}.
    `narrate`: thêm mục 5b diễn giải của Claude (`claude -p` không công cụ, dữ liệu qua stdin); LLM lỗi →
    ghi chú lý do, bản số vẫn đi. Bản .md có diễn giải trượt report_lint → dựng lại bản KHÔNG diễn giải."""
    from asa_autopilot import report as RP
    narr, note = None, None
    if narrate:
        narr = RP.narrative(summary, runner=narrative_runner)
        note = None if narr else (RP.last_narrative_error or "không rõ lý do")
    rep = RP.build_daily(summary, narrative_md=narr, narrative_note=note)
    code = summary["product"]
    today = date.fromisoformat(summary["today"])
    name = RP.report_filename(summary)
    md_dir = Path(out_dir) if out_dir else paths.reports_dir(code, ensure=True)
    md_dir.mkdir(parents=True, exist_ok=True)
    md_path = md_dir / name
    lint = None
    if write_md:
        md_path.write_text(rep["md"], encoding="utf-8")
        lint = lint_report(md_path)
        if narr and not (lint or {}).get("ok"):
            note = "bản có diễn giải trượt report_lint — đã bỏ diễn giải"
            narr = None
            rep = RP.build_daily(summary, narrative_md=None, narrative_note=note)
            md_path.write_text(rep["md"], encoding="utf-8")
            lint = lint_report(md_path)
    eml_dir = Path(out_dir) if out_dir else Path(tempfile.mkdtemp(prefix="asa_autopilot_mail_"))
    to = _emails_for((summary.get("_control_recipients") or []))
    cc = _emails_for((summary.get("_control_cc") or []))
    msg = build_mail(code, to=to, cc=cc, subject=rep["subject"], text=rep["text"])
    eml_path = eml_dir / f"{code}_asa-autopilot_{today.isoformat()}.eml"
    eml_path.write_bytes(bytes(msg))
    return {"md_path": str(md_path), "eml_path": str(eml_path), "subject": rep["subject"], "lint": lint, "msg": msg,
            "narrative": narr, "narrative_note": note}


def lint_report(md_path: Path) -> dict:
    """Chạy scripts/report_lint.py trên file (tiến trình con, cùng gốc repo). {"ok": bool, "out": str}."""
    env = dict(os.environ)
    env.setdefault("CLAUDE_PROJECT_DIR", str(paths.repo_root()))
    try:
        p = subprocess.run([sys.executable, str(_SCRIPTS / "report_lint.py"), str(md_path)], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", env=env, timeout=120)
        out = (p.stdout or "") + (p.stderr or "")
        import re as _re
        m = _re.search(r"Tổng finding FAIL:\s*(\d+)", out)
        return {"ok": p.returncode == 0 and m is not None and int(m.group(1)) == 0, "out": out[-3000:],
                "code": p.returncode}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "out": f"không chạy được report_lint: {e}", "code": -1}


# ----------------------------------------------------------------------------------------------- lượt trọn vòng
def _same_dir(a: Any, b: Any) -> bool:
    try:
        return Path(a).resolve() == Path(b).resolve()
    except Exception:  # noqa: BLE001
        return str(a) == str(b)


def cycle(code: str, *, now: Optional[datetime] = None, slot: M.Slot = M.Slot.MAIN, fake: bool = False,
          ledger_dir: Optional[Path] = None, **kw: Any) -> dict:
    """Một lượt theo lịch (_cycle) rồi — MUST-3 (15/11/2026) — lượt có dòng sổ GHI MỚI (EXECUTED / KILL / ACTIVATE /
    STRUCT_CREATED / HUMAN_EDIT / TEST_* … — MIRROR_EVENTS) hoặc file KILL đổi trên máy GIỮ khoá → ĐẨY bản sao sổ ngay
    (claims.heartbeat force), ở MỌI slot — không chờ nhịp tim 6 giờ của lượt MAIN. Lỗi mạng không làm hỏng lượt: ghi
    dấu chờ đẩy (.autopilot-runtime/asa/mirror_pending/<MÃ>.json), lượt sau đẩy lại; kết quả ở out["mirror_push"]."""
    now = now or utcnow()
    real = not fake and (ledger_dir is None or _same_dir(ledger_dir, paths.ledger_dir(code)))
    mark = _ledger_mark(code) if real else None
    out: Optional[dict] = None
    try:
        out = _cycle(code, now=now, slot=slot, fake=fake, ledger_dir=ledger_dir, **kw)
    finally:
        # cả khi lượt nổ giữa chừng: dòng đã ghi (KILL, EXECUTED…) vẫn phải tới bản sao
        if real:
            try:
                mp = push_mirror_if_written(code, mark, now=now, why=f"lượt {slot.value}")
            except Exception as e:  # noqa: BLE001 — đẩy bản sao lỗi không bao giờ làm hỏng lượt
                mp = {"ok": False, "action": "error", "message": f"{type(e).__name__}: {e}"[:300]}
            if isinstance(out, dict):
                out["mirror_push"] = mp
    return out


def _cycle(code: str, *, now: Optional[datetime] = None, slot: M.Slot = M.Slot.MAIN, fake: bool = False,
           ledger_dir: Optional[Path] = None, client: Any = None, keys: Optional[dict] = None,
           mails: Optional[list] = None, out_dir: Optional[Path] = None, send: bool = True,
           approvers: Optional[dict] = None, force: bool = False, write_md: bool = True,
           worktree_ok: Optional[bool] = None, sleep: Any = None, report: bool = True,
           pull: Optional[bool] = None, pull_fn: Any = None, mailer: Any = None,
           narrate: Optional[bool] = None, narrative_runner: Any = None,
           extra_alerts: Optional[list] = None, classifier: Any = "auto",
           client_factory: Any = None) -> dict:
    """Một lượt theo lịch: (MAIN) nhịp tim khoá + đẩy bản sao sổ → đọc lệnh thư (DUNG HOAN/DUNG trước tiên) → kéo số
    (lượt chính, chỉ đọc) → năng lực ghi (D7) → kế hoạch → ghi → watch/đối soát/bộ nhớ → báo cáo + thư cấp mã
    KICHHOAT/TIEPTUC khi cần. Máy KHÔNG giữ khoá (ASA, MÃ) và không --fake: chỉ lập kế hoạch + báo cáo (không sổ,
    không thư, không ghi). Máy giữ khoá GỬI báo cáo ngày MỌI chế độ (SHADOW / thiếu chìa: dòng đầu "CHỈ BÁO CÁO"),
    luôn Cc always_cc. `pull` None = tự kéo ở lượt MAIN trên máy giữ khoá. `client_factory` (selftest): thay
    HttpAsaClient khi kiểm năng lực ghi."""
    now = now or utcnow()
    ldir = Path(ledger_dir) if ledger_dir else paths.ledger_dir(code)
    real_ledger = ledger_dir is None or _same_dir(ledger_dir, paths.ledger_dir(code))
    hb = None
    hold = None
    gate: Optional[dict] = None
    if not fake:
        if slot == M.Slot.MAIN and real_ledger:
            # đầu lượt MAIN: fetch sổ khoá → nhịp tim (D2) — nhập bản sao của máy khác TRƯỚC (D4), chỉ đẩy bản của máy này
            # khi bản trên nhánh đã nhập (SAFETY-1) — rồi đọc lại khoá (ref vừa cập nhật)
            hold0 = claim_hold(code, fetch=True)
            hb = claim_heartbeat(code, now=now, hold=hold0)
            gate = getattr(hb, "gate", None)
            hold = claim_hold(code, fetch=False) if getattr(hb, "written", False) else hold0
        else:
            # SAFETY-4: slot ngoài MAIN không fetch mỗi lượt — ref cục bộ cũ hơn 15 phút thì fetch lại (khoá máy này quá
            # hạn rồi bị máy khác takeover thì lượt này biết ngay, không ghi tiếp bằng khoá đã mất)
            hold = claim_hold(code, fetch=False, max_age_s=HOLD_MAX_AGE_S)
        if getattr(hold, "ok", False) and real_ledger and gate is None:
            # SAFETY-1 (d): MỌI slot — bản sao do máy khác đẩy (vd sau `claims.py takeover`) mà sổ chưa nhập → thử nhập
            # ngay; không được → lượt chỉ phanh/giảm + P1
            gate = handover_gate(code, hold, now=now)
    is_r = bool(getattr(hold, "ok", False))
    if fake and ledger_dir is not None and _same_dir(ledger_dir, paths.ledger_dir(code)):
        raise M.ConfigError("execute --fake không được ghi vào sổ THẬT của sản phẩm (khoá ngẫu nhiên sẽ làm hỏng "
                            "chuỗi băm) — bỏ --ledger-dir hoặc trỏ tới thư mục tạm")
    if fake and ledger_dir is None:
        ldir = Path(tempfile.mkdtemp(prefix="asa_autopilot_fake_ledger_"))
        real = paths.ledger_dir(code)
        if real.exists():
            for p in real.glob("*.jsonl"):
                shutil.copyfile(p, ldir / p.name)
    writable = is_r or fake
    # Chạy khô với khoá NGẪU NHIÊN (không truyền keys) thì không kiểm chuỗi băm: sổ chép/sổ tạm ký bằng khoá khác.
    verify = writable and not (fake and keys is None)
    if writable and keys is None:
        keys = ephemeral_keys() if fake else load_keys()
    keys = keys or {}
    if writable and not keys.get("ledger"):
        writable = verify = False
    vkey = keys.get("ledger") if verify else None
    out: dict = {"ledger_dir": str(ldir), "commands": [], "results": [], "command_mails": [],
                 "hold": {"ok": is_r, "reason": str(getattr(hold, "reason", "") or ""),
                          "offline": bool(getattr(hold, "offline", False))} if hold is not None else None,
                 "heartbeat": hb, "handover_gate": _gate_public(gate)}
    mailbox_problem: Optional[str] = None
    handover_problem = (str(gate.get("why") or "bản sao sổ của máy trước chưa nhập")
                        if is_r and isinstance(gate, dict) and not gate.get("ok") else None)
    lock = R.run_lock(paths.audit_dir(code, ensure=True)) if is_r and not fake else contextlib.nullcontext()
    with lock:
        if writable and is_r and not fake and real_ledger:
            # MAIL-ACTIVATION-2 (c): yêu cầu DỪNG chuyển qua nhánh khoá (thư DUNG lạc vào hộp máy cũ / claims.py stop)
            # → KILL TRƯỚC mọi việc của lượt (KILL luôn thắng)
            try:
                out["stop_relayed"] = apply_stop_requests(code, ledger_dir=ldir, keys=keys, now=now, vkey=vkey)
            except Exception as exc:  # noqa: BLE001 — đọc lỗi: lượt sau đọc lại
                out["stop_relay_error"] = f"{type(exc).__name__}: {exc}"[:200]
        if writable:
            if mails is None and is_r and not fake:
                why: list = []
                mails = fetch_mail(code, why=why)
                if mails is None:
                    # Hộp thư hỏng (token hết hạn, nhãn chưa gắn, chưa khai…) KHÔNG làm lượt dừng ngang (phanh vẫn chạy)
                    # và KHÔNG mở cửa tăng chi khi thư DUNG có thể không tới: lượt này CHỈ phanh/giảm + cảnh báo P1
                    # (owner decision 11/11/2026, đồng bộ UAC).
                    mailbox_problem = "; ".join(why) or "không rõ lý do"
                    out["mail_note"] = (f"chưa đọc được hộp thư bot ({mailbox_problem}) — lệnh DUNG qua thư chưa nhận; "
                                        "lượt này chỉ phanh/giảm")
            if mails:
                out["commands"] = process_commands(code, mails, now=now, ledger_dir=ldir, keys=keys, client=client,
                                                   approvers=approvers, fake=fake, worktree_ok=worktree_ok,
                                                   sleep=sleep, verify=verify, classifier=classifier, mailer=mailer)
        _l, st0 = load_state(ldir, now, vkey)
        if writable and not force and L.run_done(st0, local_today(now, _tz_of(code)), slot.value):
            out["skipped"] = "lượt này đã chạy hôm nay"
            return out
        # Mặc định chỉ kéo khi chạy thật trên runner (client HTTP thật, không truyền client giả) ở lượt MAIN
        do_pull = (is_r and not fake and slot == M.Slot.MAIN and client is None) if pull is None else bool(pull)
        pulled: list = []
        if do_pull:
            pulled = (pull_fn or run_pull)(code, now=now)
            out["pull"] = pulled
        approved_ids = {r.get("proposal_id") for r in out["commands"] if r.get("verb") == "DUYET" and r.get("ok")}
        # hộp thư bot trùng hộp thư người duyệt → DUNG của người đó bị bỏ như thư của bot: không im lặng
        bot_conflict: Optional[str] = None
        if writable and is_r and not fake:
            try:
                bot_conflict = bot_approver_conflict(code, approvers)
            except Exception:  # noqa: BLE001 — không tra được: preflight/HOP_THU đã báo phần hộp thư
                bot_conflict = None
            if bot_conflict:
                out["bot_conflict"] = bot_conflict
        # D7: năng lực ghi TRƯỚC kế hoạch — khác WRITE_OK ⇒ chế độ hiệu lực tối đa SHADOW (chỉ báo cáo, mã thoát 0,
        # không MAT_PHANH hằng ngày vì không lệnh nào tới writer)
        wcap = None if fake else write_capability(code, hold=hold, keys=keys, client=client,
                                                  client_factory=client_factory, record_me=slot == M.Slot.MAIN)
        out["write_cap"] = cap_public(wcap)
        def _mk_run() -> "Run":
            return build_run(code, now=now, slot=slot, ledger_dir=ldir, simulate_live=fake, runner=is_r,
                             fake_client=fake, reuse_approved=True, ledger_key=vkey, mailbox_problem=mailbox_problem,
                             bot_conflict=bot_conflict, write_cap=wcap if is_r else None, hold=hold,
                             handover_problem=handover_problem)
        run = _mk_run()
        if writable and is_r and not fake:
            # tự kích hoạt bởi máy giữ khoá (policy activation.auto_by_holder) — TRƯỚC thư cấp mã KICHHOAT: ACTIVE → không cấp
            try:
                out["auto_activation"] = auto_activate(
                    code, run, keys=keys, ledger_dir=ldir, now=now, wcap=wcap, hold=hold,
                    wt=None if worktree_ok is None else {"ok": bool(worktree_ok), "dirty": []})   # như execute_run
                if out["auto_activation"].get("done"):
                    run = _mk_run()          # dựng lại: sổ vừa có dòng ACTIVATE → chế độ LIVE ngay trong lượt
                    run.notes.append("Máy giữ khoá tự kích hoạt cấu hình hiện hành (không qua thư KICHHOAT).")
            except Exception as exc:  # noqa: BLE001 — lỗi ở đây không chặn lượt; đường thư KICHHOAT vẫn nguyên
                out["auto_activation"] = {"enabled": True, "done": False, "why": f"lỗi {type(exc).__name__}: {exc}"[:200]}
        run.write_cap = wcap
        run.mailbox = {k: v for k, v in mailbox_info(code).items() if k in ("label", "source", "address", "warning")}
        if is_r and not fake:
            try:
                run.mail_problems = always_cc_problems(approvers)
            except Exception:  # noqa: BLE001
                run.mail_problems = []
            # E2E-REAL-5: lịch đã cài lệch / tự cập nhật lịch lỗi → P1 đầu báo cáo, P2 thành dòng thông tin
            sch_label = None
            for sh in schedule_health_problems():
                sch_label = sch_label or schedule_label()
                if sh["severity"] == "P1":
                    run.mail_problems.append(f"{sch_label}: " + sh["text"])
                else:
                    run.audit.append({"event": "SCHEDULE", "text": f"{sch_label}: " + sh["text"]})
            if writable:
                try:
                    # D5: ENGINE_UPDATE / POLICY_UPDATE (không chặn) — GIỮ dòng thông tin đã có (bàn giao sổ của
                    # build_run, lịch máy ở trên): trước 15/11/2026 phép gán đè làm mất chúng ở lượt thật
                    run.audit = record_audit_updates(run, keys) + list(run.audit or [])
                except Exception as exc:  # noqa: BLE001 — ghi kiểm toán lỗi không chặn lượt
                    run.notes.append(f"không ghi được dòng kiểm toán mã engine/policy: {type(exc).__name__}: {exc}")
        if hb is not None and not getattr(hb, "ok", True) and getattr(hb, "action", "") not in ("lost", ""):
            run.audit.append({"event": "HEARTBEAT", "text": f"Nhịp tim khoá ASA {code} chưa ghi được lên sổ khoá chung "
                              f"({getattr(hb, 'action', '?')}: {str(getattr(hb, 'message', ''))[:200]}) — khoá đã lưu "
                              "còn hạn thì máy vẫn chạy; lượt MAIN sau thử lại"})
        if getattr(hold, "offline", False) and is_r:
            run.audit.append({"event": "OFFLINE", "text": f"Không tới được sổ khoá chung — dùng khoá đã lưu (còn hạn tới "
                              f"{((getattr(hold, 'claim', None) or {}).get('lease_until'))})"})
        run.commands = out["commands"]
        run.pull = pulled
        run.alerts.extend(list(extra_alerts or []))
        for x in out.get("stop_relayed") or []:
            run.alerts.append({"kind": "STOP_RELAYED", "urgent": True, "priority": "P1",
                               "subject": f"stop_relay:{x.get('relay_id')}", "text": x.get("reason")})
        for r in out["commands"]:
            if r.get("relay"):
                run.alerts.append({"kind": "DUNG_CHUYEN", "urgent": True, "priority": "P1",
                                   "subject": f"relay:{r.get('mail_hash', '')[:12]}",
                                   "text": f"Thư DUNG {r.get('relay')} của {r.get('handle') or 'người trong domain'} "
                                           f"gửi vào hộp máy này (sản phẩm đã bàn giao): {r.get('detail')}"})
            elif r.get("near_miss"):
                run.alerts.append({"kind": "LENH_SAI", "urgent": bool(r.get("stop")),
                                   "subject": f"cmd:{r.get('mail_hash', '')[:12]}",
                                   "text": f"Thư của {r.get('handle') or 'người trong domain'}: {r.get('detail')}"})
            elif r.get("verb") == "NL_TAT":
                run.alerts.append({"kind": "NL_TAT", "urgent": False, "subject": "nl_unavailable",
                                   "text": "máy chạy chưa có trợ lý đọc thư (lệnh `claude` / model ghim) nên chỉ "
                                           "hiểu dòng lệnh đúng cú pháp, câu dừng và các câu thường gặp (đồng ý, từ "
                                           "chối, duyệt 1 và 3, chạy lại…); câu lạ thì máy hỏi lại bằng lựa chọn đánh "
                                           "số, không làm gì theo câu đó"})
        for p in pulled:
            if p.get("rc") != 0:
                run.alerts.append({"kind": "KEO_SO", "text": f"Kéo số lỗi ở bước {p.get('cmd')} — dữ liệu có thể cũ "
                                                             "(cổng toàn vẹn quyết, thiếu/cũ thì chỉ phanh/giảm)"})
        if writable:
            execute_run(run, keys=keys, client=client, fake=fake, worktree_ok=worktree_ok, sleep=sleep)
        else:
            reconcile_run(run)
        out.update({"run": run, "results": run.results, "approved": approved_ids})
        alert_send = (send and is_r and not fake) or mailer is not None

        def urgent_now() -> None:
            # A4: cảnh báo khẩn đi NGAY thành thư riêng (kể cả khi SHADOW/OFF — đó là lúc cần người), TRƯỚC báo cáo
            # ngày (LLM + lint có thể chậm vài phút hoặc nổ; RUN_DONE đã ghi nên lượt thử lại +20/+60 không cứu được)
            if not writable:
                return
            try:
                res = send_urgent_alerts(code, run, keys=keys, ldir=ldir, vkey=vkey, send=alert_send, mailer=mailer)
                if res is not None:
                    out["alert_mail"] = res if out.get("alert_mail") is None else out["alert_mail"]
                    out.setdefault("alert_mails", []).append(res)
            except Exception as exc:  # noqa: BLE001 — không để lỗi gửi cảnh báo chặn báo cáo ngày
                out["alert_error"] = f"{type(exc).__name__}: {exc}"
        urgent_now()

        # chìa ghi chưa đạt → giữ thư cấp mã KICHHOAT; báo cáo ngày nói rõ vì sao chưa có thư kích hoạt
        kh_hold: Optional[str] = None
        if (writable and keys.get("approval") and "KICHHOAT" in command_needs(run.state, run.bundle)
                and live_issue("KICHHOAT", code, lines=run.lines, state=run.state, bundle=run.bundle, now=now) is None):
            if wcap is not None and wcap.get("status") in (WRITE_OK, *KEY_CAPS):
                kh_hold = None if wcap.get("status") == WRITE_OK else str(wcap.get("detail") or wcap.get("status"))
            else:
                kh_hold = kichhoat_key_hold(code, client=client, fake=fake)
            if kh_hold:
                out["kichhoat_held"] = kh_hold
                run.alerts.append({"kind": "CHO_CHIA_GHI", "urgent": False, "subject": "kichhoat_key_hold",
                                   "text": "Chưa gửi thư cấp mã KICHHOAT vì chìa ghi của bot chưa dùng được cho org "
                                           f"của sản phẩm ({kh_hold}) — kích hoạt lúc này mọi lệnh ghi (kể cả phanh) "
                                           "sẽ bị từ chối. Cấp/sửa chìa rồi chạy preflight; máy tự gửi thư kích hoạt "
                                           "ở lượt sau"})

        # D6 (14/11/2026): báo cáo ngày đi MỌI chế độ trên máy giữ khoá (SHADOW / thiếu chìa / OFF — dòng đầu ghi rõ
        # "CHỈ BÁO CÁO"), luôn Cc always_cc; thư ĐỀ XUẤT scale vẫn chỉ khi LIVE (đề xuất không ghi được thì vô nghĩa)
        report_send = send and is_r and not fake
        live_send = report_send and run.bundle.mode == M.Mode.LIVE
        cmd_send = send and is_r and not fake           # thư cấp mã đi cả khi SHADOW/OFF (đó là lúc cần người)
        out["sent"] = []
        report_sent = False
        try:
            summary = summarize(run)
            summary["_control_recipients"], summary["_control_cc"] = mail_recipients(run.bundle.control, "REPORT")
            out["summary"] = summary
            if report and (slot == M.Slot.MAIN or run.alerts):
                do_narr = (is_r and not fake and slot == M.Slot.MAIN) if narrate is None else bool(narrate)
                rep = write_report(summary, out_dir=out_dir, write_md=write_md, narrate=do_narr,
                                   narrative_runner=narrative_runner)
                out["report"] = rep
                from asa_autopilot import nlmail as NM
                nl_on = NM.settings(code)["enabled"]
                if run.proposal:
                    tok = proposal_token(run.proposal, keys) if writable else None
                    subj, text = proposal_mail(code, summary, tok, nl=nl_on)
                    pm = build_kind_mail(code, run.bundle.control, "PROPOSAL", subject=subj, text=text)
                    out["proposal_mail"] = {"subject": subj, "text": text, "token": tok, "msg": pm}
                if run.kpi_reviews:
                    from asa_autopilot.core import commands as C
                    toks = {pr["proposal_id"]: (C.issue_token(pr["scope"], keys["approval"])
                                                if writable and keys.get("approval") else None)
                            for rv in run.kpi_reviews for pr in rv.get("proposals") or []}
                    subj, text = kpi_review_mail(code, summary, run.kpi_reviews, toks, nl=nl_on)
                    km = build_kind_mail(code, run.bundle.control, "KPI_REVIEW", subject=subj, text=text)
                    out["kpi_review_mail"] = {"subject": subj, "text": text, "tokens": toks, "msg": km}
                    if cmd_send:
                        err, sent = _deliver(code, km)
                        out["sent"].append(err)
                        if err is None and writable:
                            exp = max((rv.get("expires_at") or "" for rv in run.kpi_reviews), default="") or None
                            record_mail(code, ledger_dir=ldir, keys=keys, now=now, mail_kind="KPI_REVIEW", sent=sent,
                                        expires_at=exp, display_items=NM.review_display_items(run.kpi_reviews))
                if report_send:
                    ttl = NM.reply_ttl_hours(run.bundle.policy)
                    sends = [("REPORT", rep["msg"], NM.expiry(now, ttl), [])]
                    if live_send and out.get("proposal_mail"):
                        sends.append(("PROPOSAL", out["proposal_mail"]["msg"], run.proposal.get("expires_at"),
                                      NM.proposal_display_items(run.proposal,
                                                                auto_ceiling_pct=getattr(run.alloc, "auto_ceiling_pct",
                                                                                         None))))
                    for kind, m, exp, items in sends:
                        err, sent = _deliver(code, m)
                        out["sent"].append(err)
                        if kind == "REPORT" and err is None:
                            report_sent = True
                        if err is None and writable:
                            record_mail(code, ledger_dir=ldir, keys=keys, now=now, mail_kind=kind, sent=sent,
                                        expires_at=exp, display_items=items)
        except Exception as exc:  # noqa: BLE001 — báo cáo nổ: cảnh báo khẩn đã đi; báo thêm việc báo cáo hỏng
            out["report_error"] = f"{type(exc).__name__}: {exc}"
            run.alerts.append({"kind": "BAO_CAO_LOI", "urgent": True, "subject": "daily_report",
                               "text": f"Không dựng/gửi được báo cáo ngày ({type(exc).__name__}: {str(exc)[:200]}) — "
                                       "kết quả lượt ghi đã nằm trong sổ máy"})
            urgent_now()
        if writable and keys.get("approval"):
            out["command_mails"] = _issue_command_mails(code, run, keys=keys, now=now, ldir=ldir, vkey=vkey,
                                                        send=cmd_send, kichhoat_hold=kh_hold)
        # biên nhận MAIN (autopilot_core.receipts) — máy canh (watchdog) thấy lượt chính đã chạy dù báo cáo ngày không
        # đi được (dựng lỗi / gửi lỗi). Báo cáo đã đi thì không cần (thư ngày đã Cc always_cc).
        # MAIL-ACTIVATION-2 (a): vừa nhập sổ của máy khác → MỘT thư báo đổi hộp nhận lệnh (cả khi SHADOW / OFF)
        if writable and is_r and keys.get("ledger") and (cmd_send or mailer is not None):
            try:
                hn = send_handover_notice(code, ledger_dir=ldir, keys=keys, now=now, vkey=vkey,
                                          ctl=run.bundle.control, mailer=mailer)
                if hn is not None:
                    out["handover_notice"] = hn
            except Exception as exc:  # noqa: BLE001 — lượt sau gửi lại
                out["handover_notice"] = {"sent": False, "error": f"{type(exc).__name__}: {exc}"[:200]}
        if report_send and slot == M.Slot.MAIN and not report_sent:
            out["receipt_error"] = send_receipt(code, "MAIN", run.today)
    return out


def _my_machine_id(hold: Any = None) -> str:
    """machine_id của máy này (.autopilot-runtime/machine.json); không đọc được → holder của khoá nếu khoá là của máy
    này (hold.ok)."""
    try:
        from autopilot_core import machine as MC
        mid = MC.machine_id(paths.repo_root())
    except Exception:  # noqa: BLE001
        mid = ""
    if not mid and getattr(hold, "ok", False):
        c = getattr(hold, "claim", None)
        mid = str(((c or {}).get("holder") or {}).get("machine_id") or "") if isinstance(c, dict) else ""
    return mid or ""


def _gate_public(gate: Optional[dict]) -> Optional[dict]:
    if not isinstance(gate, dict):
        return None
    return {"ok": bool(gate.get("ok")), "source": gate.get("source"), "why": _no_email(str(gate.get("why") or "")),
            "import": gate.get("import")}


def _imported_from(claim: Any, src: Optional[str]) -> Any:
    """Tham số imported_from cho claims.heartbeat / release: None khi bản sao trên nhánh là của máy này / không có; còn
    lại {machine_id, at, commit} của ĐÚNG bản sao đã kiểm là đã nhập (lõi so chặt — bản sao vừa bị máy kia đẩy lại giữa
    lúc kiểm và lúc ghi thì lõi không đè)."""
    if not src:
        return None
    man = (claim or {}).get("mirror") if isinstance(claim, dict) else None
    out = {"machine_id": str(src)}
    if isinstance(man, dict):
        for k in ("at", "commit"):
            if man.get(k):
                out[k] = str(man[k])
    return out


def _pushed(r: Any) -> bool:
    """Lệnh ghi sổ khoá có ĐẨY được bản sao không (lõi: ok nhưng mirror_refused = giữ bản sao cũ, chưa đẩy)."""
    return bool(getattr(r, "ok", False)) and not str(getattr(r, "mirror_refused", "") or "")


def handover_gate(code: str, hold: Any, *, now: Optional[datetime] = None, attempt_import: bool = True) -> dict:
    """SAFETY-1 (15/11/2026) — {ok, source, why, import}: bản sao sổ đang ở nhánh khoá (file khoá["mirror"]) đã được sổ
    máy này NHẬP chưa (handover.mirror_import_status). Bản do máy KHÁC đẩy mà chưa nhập → (attempt_import) thử
    handover.receive ngay (mọi slot, không chỉ MAIN — vd máy nhận khoá bằng `claims.py takeover`) rồi xét lại.
    ok=False ⇒ lượt chỉ phanh/giảm + P1 (build_run handover_problem) và KHÔNG đẩy bản sao của máy này đè lên.
    Máy không giữ khoá → ok (không ghi gì nên không cần cổng)."""
    from asa_autopilot import handover as HO
    if not getattr(hold, "ok", False):
        return {"ok": True, "source": None, "why": "máy không giữ khoá", "import": None, "imported_from": None}
    claim = getattr(hold, "claim", None)
    mid = _my_machine_id(hold)
    ldir = paths.ledger_dir(code)
    lines = read_lines(ldir)
    ok, src, why = HO.mirror_import_status(code, claim, lines, my_machine_id=mid, ledger_dir=ldir)
    if ok or not attempt_import:
        return {"ok": ok, "source": src, "why": why, "import": None, "imported_from": _imported_from(claim, src)}
    imp_pub: Optional[dict] = None
    try:
        k = load_keys().get("ledger")
        if not k:
            return {"ok": False, "source": src, "why": f"{why}; thiếu khoá sổ của máy (install --yes tự sinh)",
                    "import": None, "imported_from": None}
        cl = claims_mod()
        imp = HO.receive(code, key=k, now=now or utcnow(), root=paths.repo_root(),
                         download=lambda net, cc, dest, **kw: cl.download_mirror(net, cc, dest, **kw))
        imp_pub = {"ok": bool(getattr(imp, "ok", False)), "action": str(getattr(imp, "action", "")),
                   "message": _no_email(str(getattr(imp, "message", "") or ""))[:300],
                   "killed": bool(getattr(imp, "killed", False))}
    except Exception as e:  # noqa: BLE001 — nhập lỗi: cổng vẫn trượt
        imp_pub = {"ok": False, "action": "error", "message": f"{type(e).__name__}: {e}"[:300], "killed": False}
    lines = read_lines(ldir)
    ok, src2, why2 = HO.mirror_import_status(code, claim, lines, my_machine_id=mid, ledger_dir=ldir)
    if not ok and imp_pub:
        why2 = f"{why2} — nhập lại: {imp_pub.get('action')}: {imp_pub.get('message')}"
    return {"ok": ok, "source": src2 or src, "why": why2, "import": imp_pub,
            "imported_from": _imported_from(claim, src2 or src)}


def _claims_call(fn: Callable[..., Any], *args: Any, imported_from: Optional[str] = None, **kw: Any) -> Any:
    """Gọi claims.heartbeat / release kèm `imported_from` (máy này KHẲNG ĐỊNH đã nhập bản sao do máy đó đẩy — lõi từ
    chối đè bản sao của máy khác khi thiếu) — chỉ truyền khi hàm nhận tham số này (sổ khoá giả / lõi cũ)."""
    import inspect
    try:
        sig = inspect.signature(fn)
        accepts = "imported_from" in sig.parameters or any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in sig.parameters.values())
    except (TypeError, ValueError):
        accepts = True
    if accepts:
        kw["imported_from"] = imported_from
    return fn(*args, **kw)


def claim_heartbeat(code: str, *, now: Optional[datetime] = None, hold: Any = None, force: bool = False) -> Any:
    """Đầu lượt MAIN (D2/D4): gia hạn khoá (ASA, MÃ) của MÁY NÀY + đẩy bản sao sổ (handover.mirror_files + bản sổ tuần
    đã làm sạch cho learning loop) — chỉ khi khoá là của máy này (máy chưa từng giữ không đẩy gì lên nhánh khoá).
    `hold`: kết quả claim_hold đã fetch (None → đọc ref đã fetch). Bản sao trên nhánh do máy KHÁC đẩy → NHẬP trước
    (handover_gate); nhập không được (SAFETY-1) → KHÔNG đẩy bản sao của máy này đè lên, chỉ gia hạn khoá; trả
    action='import_error' (cycle hạ lượt xuống chỉ phanh/giảm + P1). Kết quả mang `.gate`. None = không thử."""
    cur = hold if hold is not None else claim_hold(code)
    c = getattr(cur, "claim", None)
    mid = _my_machine_id(cur)
    mine = bool(getattr(cur, "ok", False))
    if not mine and isinstance(c, dict):
        mine = bool(mid) and str((c.get("holder") or {}).get("machine_id") or "") == mid
    if not mine:
        return None
    gate = handover_gate(code, cur if getattr(cur, "ok", False) else SimpleNamespace(ok=True, claim=c), now=now)
    if not gate.get("ok"):
        try:
            lease = _claims_call(claims_mod().heartbeat, CLAIM_NETWORK, code, mirror_files=None, root=paths.repo_root(),
                                 now=now, imported_from=None)
        except Exception as e:  # noqa: BLE001
            lease = SimpleNamespace(ok=False, action="error", message=f"{type(e).__name__}: {e}"[:300])
        return SimpleNamespace(ok=False, action="import_error", offline=False, gate=gate, lease=lease,
                               written=bool(getattr(lease, "written", False)),
                               message=f"chưa nhập được bản sao sổ của máy trước: {gate.get('why')}"[:400])
    try:
        files = mirror_files(code)
    except Exception:  # noqa: BLE001 — không dựng được danh sách: vẫn gia hạn, giữ bản sao cũ trên nhánh
        files = None
    try:
        res = _claims_call(claims_mod().heartbeat, CLAIM_NETWORK, code, force=force, mirror_files=files,
                           root=paths.repo_root(), now=now, imported_from=gate.get("imported_from"))
    except Exception as e:  # noqa: BLE001
        res = SimpleNamespace(ok=False, action="error", message=f"{type(e).__name__}: {e}"[:300], offline=False)
    if files and getattr(res, "written", False) and _pushed(res):
        _mark_pushed(code, now)                     # MUST-3: mốc "đã tới bản sao" cho push_mirror_if_written
    try:
        res.gate = gate
    except Exception:  # noqa: BLE001 — đối tượng không gắn thuộc tính được
        res = SimpleNamespace(**{k: getattr(res, k, None) for k in ("ok", "action", "message", "offline", "written",
                                                                     "claim", "mirror", "commit")}, gate=gate)
    return res


# ----------------------------------------------------------------------------------------------- MUST-3: đẩy bản sao
# Dòng sổ làm đổi TRẠNG THÁI máy nhận khoá cần biết (KILL thắng, cooldown/thang ngân sách/trần luỹ kế, kích hoạt,
# thực thể máy tạo, test, quyết định KPI, tự kiểm writer, bàn giao) → lượt có dòng này đẩy bản sao ngay.
MIRROR_EVENTS = frozenset({
    "INTENT", "EXECUTED", "ALREADY_APPLIED", "UNKNOWN", "READBACK_MISMATCH", "FAILED", "ROLLED_BACK", "HUMAN_EDIT",
    "KILL", "RESUME", "ACTIVATE", "APPROVED", "REJECTED", "STRUCT_CREATED", "KPI_OVERRIDE", "KPI_DECISION",
    "SELFCHECK", "IMPORT", "TEST_REQUEST", "TEST_PLAN", "TEST_CONFIRM", "TEST_OPEN", "TEST_CHECK",
    "TEST_RESULT", "TEST_CLOSE", "TEST_ABORT"})
MIRROR_STATE_REL = (".autopilot-runtime", "asa", "mirror_state")   # gitignore — đầu chuỗi sổ đã đẩy lần cuối / sp


def _mirror_state_path(code: str) -> Path:
    return paths.repo_root().joinpath(*MIRROR_STATE_REL, f"{str(code).upper()}.json")


def _mirror_state(code: str) -> dict:
    try:
        d = json.loads(_mirror_state_path(code).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_mirror_state(code: str, **kw: Any) -> None:
    try:
        sp = _mirror_state_path(code)
        sp.parent.mkdir(parents=True, exist_ok=True)
        cur = _mirror_state(code)
        cur.update(kw)
        tmp = sp.with_name(sp.name + ".tmp")
        tmp.write_text(json.dumps(cur, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, sp)
    except OSError:
        pass


def _ledger_mark(code: str) -> dict:
    """Dấu trước lượt: số dòng + băm đầu chuỗi sổ + file KILL có không (để biết lượt có ghi gì mới)."""
    try:
        lines = read_lines(paths.ledger_dir(code))
    except Exception:  # noqa: BLE001
        lines = []
    head = (lines[-1].get("hash") if lines and isinstance(lines[-1], dict) else "") or ""
    return {"n": len(lines), "head": head, "kill": paths.kill_file(code).exists()}


def _mark_pushed(code: str, now: Optional[datetime] = None) -> None:
    """Ghi lại đầu chuỗi sổ + file KILL ĐÃ tới bản sao trên nhánh (sau một lần đẩy thành công)."""
    m = _ledger_mark(code)
    _save_mirror_state(code, pushed_head=m["head"], pushed_kill=m["kill"], pushed_at=(now or utcnow()).isoformat(),
                       pending=False, last_error="")


def _new_mirror_events(code: str, mark: Optional[dict]) -> list[str]:
    """Sự kiện MIRROR_EVENTS trong các dòng sổ CHƯA tới bản sao: tính từ đầu chuỗi đã đẩy lần cuối (mirror_state —
    bắt cả dòng của lượt trước bị ngắt giữa chừng: mất điện / tiến trình bị giết sau khi ghi mà chưa đẩy); chưa có thì
    từ dấu đầu lượt `mark`. File KILL khác lần đẩy cuối (hoặc khác đầu lượt) → "KILL_FILE"."""
    lines = read_lines(paths.ledger_dir(code))
    st = _mirror_state(code)
    mark = mark or {"n": 0, "head": "", "kill": False}
    base = str(st.get("pushed_head") or "") if "pushed_head" in st else str(mark.get("head") or "")
    idx = None
    if base:
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].get("hash") == base:
                idx = i
                break
    # đầu chuỗi gốc còn trong sổ → các dòng sau nó; không còn (sổ vừa nhập / ghi lại) hoặc chưa có → mọi dòng
    new = lines[idx + 1:] if idx is not None else lines
    evs = sorted({str(x.get("event")) for x in new if str(x.get("event")) in MIRROR_EVENTS})
    kill_base = bool(st.get("pushed_kill")) if "pushed_kill" in st else bool(mark.get("kill"))
    if paths.kill_file(code).exists() != kill_base:
        evs.append("KILL_FILE")
    return evs


def push_mirror_if_written(code: str, mark: Optional[dict], *, now: Optional[datetime] = None,
                           why: str = "") -> dict:
    """MUST-3: máy GIỮ khoá có dòng sổ CHƯA tới bản sao mang sự kiện MIRROR_EVENTS / file KILL đổi (tính từ lần đẩy
    thành công cuối — mirror_state; chưa có thì từ dấu đầu lượt `mark`) → claims.heartbeat(force=True,
    mirror_files=…) — chỉ khi bản sao trên nhánh đã được sổ này nhập (không đè bản của máy khác — SAFETY-1).
    Không bao giờ ném: lỗi (mạng, lõi giữ bản sao cũ) → ok=False, mirror_state.pending — lượt KẾ (lịch kế tiếp: POLL
    mỗi 30 phút 10:40–17:40, AFTERNOON, EVENING, MAIN sáng hôm sau) đẩy bù."""
    try:
        evs = _new_mirror_events(code, mark)
    except Exception as e:  # noqa: BLE001
        evs = [f"?:{type(e).__name__}"]
    if not evs:
        return {"ok": True, "action": "none", "events": [], "message": "không có dòng sổ cần đẩy"}
    hold = claim_hold(code, fetch=False)
    if not getattr(hold, "ok", False):
        return {"ok": False, "action": "not_holder", "events": evs,
                "message": "máy không còn giữ khoá — không đẩy bản sao (lượt MAIN / máy giữ khoá xử lý)"}
    gate = handover_gate(code, hold, now=now, attempt_import=False)
    res: dict = {"ok": False, "action": "", "events": evs, "message": ""}
    if not gate.get("ok"):
        res.update(action="import_pending", message=f"không đẩy: {gate.get('why')}"[:300])
    else:
        try:
            files = mirror_files(code)
            r = _claims_call(claims_mod().heartbeat, CLAIM_NETWORK, code, force=True, mirror_files=files,
                             root=paths.repo_root(), now=now, imported_from=gate.get("imported_from"))
            refused = str(getattr(r, "mirror_refused", "") or "")
            res.update(ok=_pushed(r) and bool(files), action=("mirror_refused" if refused else
                                                              str(getattr(r, "action", "") or "")),
                       message=_no_email(refused or str(getattr(r, "message", "") or ""))[:300],
                       offline=bool(getattr(r, "offline", False)), files=len(files or []))
        except Exception as e:  # noqa: BLE001
            res.update(action="error", message=f"{type(e).__name__}: {e}"[:300])
    if res["ok"]:
        _mark_pushed(code, now)
    else:
        if "pushed_head" not in _mirror_state(code) and mark is not None:
            # lần đầu: giữ mốc đầu lượt để lượt sau còn biết phần nào chưa đẩy
            _save_mirror_state(code, pushed_head=str(mark.get("head") or ""), pushed_kill=bool(mark.get("kill")))
        _save_mirror_state(code, pending=True, last_error=str(res["message"])[:300], why=why,
                           since=(now or utcnow()).isoformat())
    return res


def mirror_files(code: str) -> list:
    """File đẩy lên mirror/ASA/<MÃ>/ (D4): sổ máy + _handover.json (bot hiệu lực của máy) + KILL + sổ writer
    (handover.mirror_files) + bản sổ tuần ĐÃ LÀM SẠCH (knowledge-base, cho learning loop D9). Sổ rỗng → [] (giữ bản sao
    của máy trước)."""
    from asa_autopilot import handover as HO
    bots: list = []
    try:
        from asa_autopilot import config
        org, _adam = config.product_ids(code)
        bots = config.cached_bot_user_ids(org)
        raw = json.loads(paths.control_path(code).read_text(encoding="utf-8-sig"))
        bots = sorted(set(bots) | {str(x) for x in (raw.get("bot_user_ids") or [])})
    except Exception:  # noqa: BLE001
        bots = bots or []
    try:
        from autopilot_core import machine as MC
        mid = MC.machine_id(paths.repo_root())
    except Exception:  # noqa: BLE001
        mid = ""
    files = list(HO.mirror_files(code, bot_user_ids=bots or None, machine_id=mid or None))
    if not files:
        return []
    try:
        files += sorted(paths.export_dir(code).glob(f"{code}_asa-autopilot-ledger_*.jsonl"))
    except Exception:  # noqa: BLE001
        pass
    return files


# ----------------------------------------------------------------------------------------------- D5: kiểm toán mã
POLICY_SNAPSHOT_REL = (".autopilot-runtime", "asa", "policy_seen")      # gitignore — ảnh chụp policy lần trước / sp
_POLICY_DYNAMIC = ("global.handover", "global.bot_user_ids", "global.org_write_cap", "global.max_writes_per_org_day",
                   "global.api_quota_reserve_for_safety", "global.kill_switch", "global.kill_reason_core")


def _flat(d: Any, pre: str = "") -> dict:
    out: dict = {}
    if isinstance(d, dict):
        for k, v in d.items():
            if str(k).startswith("_"):
                continue
            key = f"{pre}.{k}" if pre else str(k)
            if isinstance(v, dict):
                out.update(_flat(v, key))
            else:
                out[key] = v
    return out


def policy_change_summary(old: Optional[dict], new: dict) -> dict:
    """{loosened, tightened, changed} — khoá policy đổi so với ảnh chụp lần trước, phân loại theo chiều SIẾT đã đăng
    ký (config.TIGHTEN / _mode_for): đổi theo đúng chiều siết → tightened; ngược lại (có chiều đăng ký) → loosened;
    khoá không đăng ký chiều → changed. old None → chưa có ảnh chụp để so."""
    from asa_autopilot import config
    if old is None:
        return {"loosened": [], "tightened": [], "changed": [], "baseline": False}
    a, b = _flat(old), _flat(new)
    out = {"loosened": [], "tightened": [], "changed": [], "baseline": True}
    for k in sorted(set(a) | set(b)):
        if any(k == d or k.startswith(d + ".") for d in _POLICY_DYNAMIC) or a.get(k) == b.get(k):
            continue
        mode = config._mode_for(k)
        if mode == "eq" or k not in a or k not in b:
            out["changed"].append(k)
        elif config._tight_ok(mode, b.get(k), a.get(k)):
            out["tightened"].append(k)
        else:
            out["loosened"].append(k)
    return out


def _policy_snapshot_path(code: str) -> Path:
    return Path(paths.repo_root()).joinpath(*POLICY_SNAPSHOT_REL, f"{code}.json")


def audit_marks(lines: Iterable[dict]) -> dict:
    """Mốc kiểm toán gần nhất trong sổ: {"engine": mã, "policy": mã} theo ACTIVATE (đủ 4 mã) rồi ENGINE_UPDATE /
    POLICY_UPDATE (trường `to`). Chưa kích hoạt lần nào → {} (chưa có gì để so)."""
    rec: dict = {}
    for ln in lines or []:
        ev = ln.get("event") if isinstance(ln, dict) else None
        if ev == M.LedgerEvent.ACTIVATE.value:
            h = ln.get("hashes") or {}
            for k in ("engine", "policy"):
                if h.get(k):
                    rec[k] = h.get(k)
        elif ev == "ENGINE_UPDATE" and ln.get("to"):
            rec["engine"] = ln.get("to")
        elif ev == "POLICY_UPDATE" and ln.get("to"):
            rec["policy"] = ln.get("to")
    return rec


def record_audit_updates(run: Run, keys: dict) -> list[dict]:
    """D5: mã engine / policy đổi so với mốc gần nhất trong sổ → ghi ENGINE_UPDATE {from, to, commit} / POLICY_UPDATE
    {from, to, commit, loosened, tightened, changed}. KHÔNG chặn, KHÔNG về SHADOW: mã mới áp ngay; ở LIVE lượt ghi đầu
    với mã engine mới tự kiểm writer (executor A6 — SELFCHECK theo engine_hash) trước mọi lệnh tăng chi. Trả các dòng
    đã ghi (cho báo cáo)."""
    from autopilot_core import activation as CA
    from asa_autopilot import config
    rec = audit_marks(run.lines)
    drift = CA.audit_drift(rec, run.bundle.hashes) if rec else {}
    ents: list[dict] = []
    commit = run.ctx.commit or ""
    snap_p = _policy_snapshot_path(run.product)
    try:
        new_pol = config.load_policy(run.product)
    except Exception:  # noqa: BLE001
        new_pol = None
    if "engine" in drift:
        old, new = drift["engine"]
        ents.append(L.entry("ENGINE_UPDATE", product=run.product, **{"from": old, "to": new}, commit=commit,
                            selfcheck="lượt ghi đầu ở LIVE tự kiểm writer (A6) trước lệnh tăng chi"))
    if "policy" in drift:
        old, new = drift["policy"]
        try:
            prev = json.loads(snap_p.read_text(encoding="utf-8")) if snap_p.is_file() else None
        except Exception:  # noqa: BLE001
            prev = None
        summ = policy_change_summary(prev if isinstance(prev, dict) else None, new_pol or {})
        ents.append(L.entry("POLICY_UPDATE", product=run.product, **{"from": old, "to": new}, commit=commit,
                            loosened=summ["loosened"][:40], tightened=summ["tightened"][:40],
                            changed=summ["changed"][:40], baseline=summ["baseline"]))
    if ents:
        append(run.ledger_dir, keys, ents, run.now)
        run.lines, run.state = load_state(run.ledger_dir, run.now, run.ledger_key)
    if new_pol is not None:
        try:
            snap_p.parent.mkdir(parents=True, exist_ok=True)
            body = json.dumps(_jsonable(new_pol), ensure_ascii=False, sort_keys=True)
            if not snap_p.is_file() or snap_p.read_text(encoding="utf-8") != body:
                tmp = snap_p.with_name(snap_p.name + ".tmp")
                tmp.write_text(body, encoding="utf-8")
                os.replace(tmp, snap_p)
        except Exception:  # noqa: BLE001 — ảnh chụp chỉ để tóm tắt lần sau
            pass
    out = []
    for e in ents:
        if e["event"] == "ENGINE_UPDATE":
            out.append({"event": "ENGINE_UPDATE", "text": f"Mã engine mới ({str(e.get('from') or '')[:12]} → "
                        f"{str(e.get('to') or '')[:12]}, commit {commit[:10] or '?'}) áp NGAY, không cần KICHHOAT; "
                        "ở LIVE lượt ghi đầu tự kiểm writer (một lệnh giảm đọc lại khớp) trước mọi lệnh tăng chi"})
        else:
            parts = []
            for k, lab in (("loosened", "NỚI"), ("tightened", "siết"), ("changed", "đổi")):
                if e.get(k):
                    parts.append(f"{lab}: " + ", ".join(e[k][:8]) + (f" (+{len(e[k]) - 8})" if len(e[k]) > 8 else ""))
            if not e.get("baseline"):
                parts.append("máy chưa có ảnh chụp policy trước để so từng khoá")
            out.append({"event": "POLICY_UPDATE", "loosened": e.get("loosened") or [],
                        "text": f"Policy mới ({str(e.get('from') or '')[:12]} → {str(e.get('to') or '')[:12]}) áp "
                                "NGAY, không cần KICHHOAT" + (" — " + "; ".join(parts) if parts else "")})
    return out


def kichhoat_key_hold(code: str, *, client: Any = None, fake: bool = False,
                      client_factory: Any = None) -> Optional[str]:
    """Lý do GIỮ thư cấp mã KICHHOAT (None = chìa ghi đạt, được cấp mã). Kích hoạt khi chìa ghi chưa dùng được cho org
    (thiếu file, chìa không thấy org, không kiểm được) thì LIVE không ghi được gì — mọi phanh bị từ chối, MAT_PHANH mỗi
    ngày — nên máy không mời người KICHHOAT tới khi chìa đạt (fail-closed: kiểm lỗi = giữ thư). Client tiêm vào / chạy
    khô (--fake): phép kiểm của chính client đó (client giả khai is_fake không có phép kiểm = đạt); còn lại
    write_key_status như preflight (runner: GET /acls thật qua đúng đường đọc của writer)."""
    if client is not None or fake:
        if client is None:
            return None                       # --fake không tiêm client → FakeAsaClient (không ghi Apple)
        verify = getattr(client, "verify_org_access", None)
        if not callable(verify):
            return None if getattr(client, "is_fake", False) is True else \
                f"client {type(client).__name__} không có phép kiểm chìa thấy org"
        try:
            verify()
        except Exception as e:  # noqa: BLE001 — không kiểm được = chưa đạt
            return f"chìa ghi không thấy org / không kiểm được: {type(e).__name__}: {getattr(e, 'body', '') or e}"
        return None
    try:
        _ok, miss = write_key_status(code, runner=is_runner(code), client_factory=client_factory)
    except Exception as e:  # noqa: BLE001
        return f"không kiểm được chìa ghi: {type(e).__name__}: {e}"
    return "; ".join(miss) or None


def _issue_command_mails(code: str, run: Run, *, keys: dict, now: datetime, ldir: Path, vkey: Optional[bytes],
                         send: bool, kichhoat_hold: Optional[str] = None) -> list[dict]:
    """Cấp mã KICHHOAT (4 mã băm khác lần kích hoạt trước) / TIEPTUC (đang dừng) qua thư riêng tới người được dùng mã
    (command_verb_approvers; always_cc chỉ khi chính họ thuộc tập đó). Mỗi trạng thái một lượt cấp còn hạn: đã có mã
    còn hiệu lực thì không cấp lại. Dòng NOTIFIED chỉ ghi khi thư đã đi (hoặc lượt khô/không gửi) — gửi lỗi thì lượt
    sau cấp lại. `kichhoat_hold` (kichhoat_key_hold): chìa ghi chưa đạt → KHÔNG cấp/gửi mã KICHHOAT (cycle ghi cảnh
    báo vào báo cáo ngày); TIEPTUC không bị giữ."""
    lines, st = load_state(ldir, now, vkey)
    try:
        from asa_autopilot import config
        bundle = config.load_bundle(code, now=now, ledger_state=st, ledger_lines=lines)
    except M.ConfigError:
        return []
    out: list[dict] = []
    for verb in command_needs(st, bundle):
        if live_issue(verb, code, lines=lines, state=st, bundle=bundle, now=now) is not None:
            continue
        if verb == "KICHHOAT" and kichhoat_hold:
            continue
        tok, scope = prepare_command_token(verb, code, now=now, state=st, bundle=bundle, keys=keys)
        try:
            from asa_autopilot import nlmail as NM
            nl_on = bool(NM.settings(code)["enabled"])
        except Exception:  # noqa: BLE001
            nl_on = False
        subj, text = command_mail(code, verb, tok, scope, state=st, bundle=bundle, nl=nl_on)
        # chỉ người được dùng mã: KICHHOAT = owner (gồm super_approvers); TIEPTUC = owner + leader
        ctl = run.bundle.control
        msg = build_kind_mail(code, ctl, verb, subject=subj, text=text)
        err, sent = _deliver(code, msg, always_cc_only=command_verb_approvers(ctl, verb)) if send else (None, None)
        if err is None:
            record_command_issue(code, scope, ledger_dir=ldir, keys=keys, now=now)
            if send:
                # issue_id = nonce lượt cấp: trả lời 'đồng ý' / 'chạy lại' NGAY trên thư này tìm đúng lượt cấp (mã ngầm)
                record_mail(code, ledger_dir=ldir, keys=keys, now=now, mail_kind=f"COMMAND_{verb}", sent=sent,
                            expires_at=scope.get("expires_at"), issue_id=scope.get("nonce"))
        out.append({"verb": verb, "subject": subj, "text": text, "token": tok, "scope": scope, "error": err,
                    "sent": bool(send and err is None)})
    return out


def _tz_of(code: str) -> str:
    try:
        from asa_autopilot import config
        return config.load_control(code).get("org_timezone") or "UTC"
    except Exception:  # noqa: BLE001
        return "UTC"


# ----------------------------------------------------------------------------------------------- lệnh CLI
def cmd_preflight(code: str) -> int:
    from asa_autopilot import config
    now = utcnow()
    missing: list[str] = []
    ok_lines: list[str] = []
    warns: list[str] = []
    try:
        pf_lines = read_lines(paths.ledger_dir(code))
        st = L.derive_state(pf_lines, now=now)
        b = config.load_bundle(code, now=now, ledger_state=st, ledger_lines=pf_lines)
        ok_lines.append(f"Khai báo đủ: org/adamId qua registry, KPI CPI {b.kpi_cpi} USD, ngân sách {b.budget_month} USD, "
                        f"múi giờ {b.timezone}, Mode {b.mode.value}")
        if not b.activated:
            from asa_autopilot.core import activation as A
            act = A.latest_activation(st)
            missing.append("Chưa KICHHOAT (khoá = control + người duyệt; engine/policy không cần): "
                           + A.lock_diff((act or {}).get("hashes") if act else None, b.hashes)
                           + " — máy giữ khoá tự gửi thư KICHHOAT")
    except M.ConfigError as e:
        missing.append(f"Khai báo thiếu/sai: {e}")
    pg = policy_global()
    # D3: quyền chạy = máy GIỮ khoá (ASA, MÃ) trong sổ khoá chung — không còn runner cố định
    hold = claim_hold(code, fetch=True)
    is_r = bool(getattr(hold, "ok", False))
    if is_r:
        ok_lines.append(f"Khoá ASA {code}: {getattr(hold, 'reason', '')}")
    else:
        c = getattr(hold, "claim", None)
        who = holder_text(c) if isinstance(c, dict) and str(c.get("status")) == "ACTIVE" else ""
        missing.append(f"Máy này ({machine_label()}) không giữ khoá ASA {code}: {getattr(hold, 'reason', '')}"
                       + (f" — đang giữ: {who}" if who else "")
                       + f". Nhận khoá: {R.py_cmd()} scripts/asa_autopilot/run.py --product {code} install --yes")
    sd = paths.secrets_dir()
    miss_keys = [n for n in M.SECRET_KEY_NAMES if not (sd / f"{n}-hmac.key").exists()]
    if miss_keys:
        missing.append(f"Thiếu khoá HMAC của máy ({', '.join(miss_keys)}) — `install --yes` tự sinh (không in nội dung)")
    if not (sd / M.APPROVERS_FILE).exists():
        warns.append("Chưa có danh bạ người duyệt cục bộ (.secrets/asa-autopilot/approvers.json) — email lấy từ "
                     "config/autopilot_people.json, bậc duyệt theo control.approvers + super_approvers (không giới hạn "
                     "riêng theo máy)")
    # D7: năng lực ghi TRƯỚC kế hoạch (một dòng rõ; khác WRITE_OK = chỉ báo cáo, mã thoát 0 khi chạy lịch)
    try:
        cap = write_capability(code, hold=hold, record_me=is_r)
    except Exception as e:  # noqa: BLE001
        cap = {"status": "?", "line": f"không tính được năng lực ghi: {type(e).__name__}: {e}"}
    (ok_lines if cap.get("status") == WRITE_OK else missing).append(f"Năng lực ghi {cap.get('status')}: "
                                                                    f"{cap.get('line')}")
    wk_ok, wk_missing = write_key_status(code, runner=is_r)   # chìa ghi theo org (+ thấy org khi giữ khoá)
    ok_lines += wk_ok
    missing += [x for x in wk_missing if x not in missing]
    if not pg.get("company_domains"):
        missing.append("policy.global.company_domains rỗng — lệnh thư bị từ chối hết")
    mb = mailbox_info(code)
    if not mb.get("label"):
        missing.append(f"Chưa có hộp thư bot cho máy này (install --yes --mailbox <nhãn> sau khi `{R.py_cmd()} scripts/"
                       "gmail_oauth.py --account <nhãn>`; hoặc projects.<MÃ>.asa_autopilot_mailbox) — máy không đọc "
                       "được DUNG qua thư và không gửi được báo cáo/cảnh báo/thư cấp mã")
    else:
        ok_lines.append(f"Hộp thư hiệu lực của máy: {mb.get('label')} (nguồn "
                        f"{'machine.json' if mb.get('source') == 'machine' else 'config/projects.json'})")
    if mb.get("warning"):
        warns.append(str(mb["warning"]))
    mb_conflict = config.mailbox_conflict(code)
    if mb_conflict:
        warns.append(mb_conflict)            # D6: chỉ THÔNG TIN — không hạ SHADOW, không chặn
    pp_ok, pp_missing = people_preflight(code, runner=is_r)
    ok_lines += pp_ok
    missing += pp_missing
    if is_r:      # hộp thư NỘI BỘ: máy chủ phải ghi Authentication-Results, không thì mọi lệnh qua thư bị từ chối
        _blk, _info = imap_auth_problems(code)
        missing += _blk
        warns += [f"[P2] {x}" for x in _info]
    for p1 in always_cc_problems():
        warns.append(f"[P1] {p1} — thư vẫn gửi")
    for sh in schedule_health_problems():
        warns.append(f"[{sh['severity']}] {schedule_label()}: {sh['text']}")
    if wk_missing:
        warns.append("Thư cấp mã KICHHOAT bị GIỮ (máy không gửi) tới khi chìa ghi của org đạt — kích hoạt khi chìa chưa "
                     "đạt thì mọi lệnh ghi, kể cả phanh, bị từ chối")
    try:
        from asa_autopilot import config as _cfg
        ctl = _cfg.load_control(code)
        org_id, _adam = _cfg.product_ids(code)
        if not [x for x in (ctl.get("bot_user_ids") or []) if str(x).strip()] and not _cfg.cached_bot_user_ids(org_id):
            missing.append("Chưa biết userId bot của chìa ghi (control.bot_user_ids rỗng, chưa có cache GET /me) — đối "
                           "soát không tách được máy ↔ người; máy giữ khoá có chìa ghi tự điền ở lượt đầu")
        tz_ok, tz_why = _cfg.org_timezone_verified(ctl)
        if not tz_ok:
            missing.append(f"Múi giờ org chưa đối chiếu: {tz_why} — máy chỉ SHADOW tới khi có bằng chứng")
        else:
            ok_lines.append(f"Múi giờ org {ctl.get('org_timezone')}: {tz_why}")
        from asa_autopilot import facts as _F
        if ctl.get("install_metric") not in _F.SUPPORTED_INSTALL_METRICS:
            missing.append(f"control.install_metric chưa chốt / chưa hỗ trợ ({ctl.get('install_metric')!r}) — cột "
                           "`installs` của Apple gồm view-through + tải lại; chưa chốt thì máy chỉ phanh/giảm")
        warns += preflight_data_warnings(code)
        from asa_autopilot import nlmail as NM
        nls = NM.settings(code)
        if nls["enabled"]:
            from autopilot_core import nl_intent as NL
            ok_nl, why_nl = NL.available()
            if ok_nl:
                ok_lines.append(f"Hiểu câu trả lời tự nhiên: BẬT (model {nls['pol']['model']}, lệnh claude: {why_nl})")
            else:
                warns.append(f"Hiểu câu trả lời tự nhiên đang bật nhưng {why_nl}")
        else:
            ok_lines.append(f"Hiểu câu trả lời tự nhiên: TẮT ({nls['reason'] or 'không bật'}) — chỉ cú pháp cứng + "
                            "lọc DỪNG trên thư trả lời đúng luồng của máy")
    except M.ConfigError:
        pass
    except Exception as e:  # noqa: BLE001
        warns.append(f"không kiểm được dữ liệu cho cảnh báo: {type(e).__name__}: {e}")
    for w in warns:
        print(f"[CẢNH BÁO] {w}")
    try:
        with R.run_lock(paths.audit_dir(code, ensure=False) if paths.audit_dir(code).exists()
                        else Path(tempfile.mkdtemp()), timeout=2):
            ok_lines.append("Khoá độc quyền lấy được")
    except Exception as e:  # noqa: BLE001
        missing.append(f"Không lấy được khoá độc quyền: {e}")
    ws = write_path_state(code)
    if not ws.get("ok"):
        files = list(ws.get("dirty") or [])
        warns_late = ("File đường ghi đang sửa dở / chưa commit (G05): " + (", ".join(files[:8]) if files else
                                                                          (ws.get("error") or "không đọc được git"))
                      + " — lượt chạy chỉ giảm/phanh/DUNG tới khi sạch")
        print(f"[CẢNH BÁO] {warns_late}")
    try:
        from asa_autopilot import selftest as ST
        res = ST.run(["core", "guards", "writer"])
        bad = {a: r for a, r in res.items() if r["passed"] != r["total"]}
        (missing if bad else ok_lines).append(
            "Selftest nhanh (core, guards, writer): " + ("ĐỎ " + ", ".join(bad) if bad else "xanh"))
    except Exception as e:  # noqa: BLE001
        missing.append(f"Selftest nhanh không chạy được: {e}")
    for s in ok_lines:
        print(f"[OK]   {s}")
    for s in missing:
        print(f"[THIẾU] {s}")
    print("PREFLIGHT:", "XANH" if not missing else f"{len(missing)} việc còn thiếu")
    return 0 if not missing else 1


def people_preflight(code: str, *, runner: bool, approvers: Optional[dict] = None,  # runner = máy giữ khoá ASA MÃ
                     address_of: Optional[Callable[[str], Optional[str]]] = None) -> tuple[list[str], list[str]]:
    """Preflight NGƯỜI DUYỆT / NGƯỜI NHẬN / HỘP THƯ BOT → (dòng OK, dòng THIẾU):
    - nhãn hộp thư bot là token cá nhân ('personal') → thiếu;
    - mọi handle của control (approvers, report_recipients, recipients) + approval_people (super_approvers, always_cc)
      phải có email trong danh bạ người duyệt của runner — handle gõ sai = thư không tới ai (trước 11/11/2026 rơi im
      lặng: _emails_for bỏ qua handle lạ);
    - super_approvers phải là OWNER, sản phẩm ALL/mã này trong danh bạ (không thì không duyệt được qua thư);
    - trên runner: địa chỉ thật của hộp thư bot tra được và KHÔNG là email của người duyệt nào (hộp thư người duyệt
      làm bot = người đó không duyệt qua thư được, máy giữ chìa gửi thư thay họ, mã KICHHOAT rơi vào chính hộp đó).
    Danh bạ = HỢP NHẤT config/autopilot_people.json ∪ danh bạ cục bộ (MUST-1): máy chưa có danh bạ cục bộ vẫn đối
    chiếu; người chỉ có trong file chung không bị báo thiếu. `approvers` / `address_of(nhãn)`: selftest tiêm danh bạ + hàm tra địa chỉ giả (không mạng)."""
    from asa_autopilot import config
    ok: list[str] = []
    miss: list[str] = []
    label = bot_mailbox(code)
    try:
        import send_email as SE
        reserved = {str(x).lower() for x in (getattr(SE, "RESERVED_MAILBOX_LABELS", None) or ("personal",))}
    except Exception:  # noqa: BLE001
        reserved = {"personal"}
    if label and label.strip().lower() in reserved:
        miss.append(f"Hộp thư bot đang khai nhãn '{label}' — đó là token CÁ NHÂN, không phải hộp thư bot; khai hộp thư "
                    "riêng của bot (projects.<MÃ>.asa_autopilot_mailbox)")
    try:
        ctl: Optional[dict] = config.load_control(code)
    except M.ConfigError:
        ctl = None                       # đã báo ở dòng "Khai báo thiếu/sai"
    ppl = config.approval_people() or {}
    sup, acc = list(ppl.get("super_approvers") or []), list(ppl.get("always_cc") or [])
    if sup or acc:
        ok.append(f"Người duyệt toàn cục: {', '.join(sup) or '—'}; luôn Cc mọi thư: {', '.join(acc) or '—'} "
                  "(config/autopilot_core.json · approval_people)")
    if approvers is None:
        approvers = _approvers_file() if (paths.secrets_dir() / M.APPROVERS_FILE).exists() else None
    # MUST-1 (15/11/2026): đối chiếu trên danh bạ HỢP NHẤT (file chung ∪ cục bộ) — người always_cc / người duyệt chỉ có
    # trong config/autopilot_people.json KHÔNG bị báo thiếu; máy chưa có danh bạ cục bộ vẫn được đối chiếu.
    local = approvers.get("approvers") if isinstance(approvers, dict) else None
    local = local if isinstance(local, dict) else {}
    dirx = directory(approvers if isinstance(approvers, dict) else {})   # D6: email = file chung ∪ danh bạ cục bộ
    book = sender_book(code, approvers if isinstance(approvers, dict) else {})["approvers"]
    where: dict[str, list[str]] = {}

    def add(hs: Iterable[str], w: str) -> None:
        for h in hs:
            if w not in where.setdefault(h, []):
                where[h].append(w)
    if ctl is not None:
        appr = ctl.get("approvers") if isinstance(ctl.get("approvers"), dict) else {}
        add(_handles(appr.get("leader")), "control.approvers.leader")
        add(_handles(appr.get("owner")), "control.approvers.owner")
        add(_handles(ctl.get("report_recipients")), "control.report_recipients")
        rec = ctl.get("recipients") if isinstance(ctl.get("recipients"), dict) else {}
        add(_handles(rec.get("to")), "control.recipients.to")
        add(_handles(rec.get("cc")), "control.recipients.cc")
    add(sup, "approval_people.super_approvers")
    add(acc, "approval_people.always_cc")
    bad = []
    for h, ws in sorted(where.items()):
        ent = book.get(h) if isinstance(book.get(h), dict) else {}
        emails = [e for e in (ent.get("emails") or []) if "@" in str(e)] or list(dirx.get(h))
        if not emails:
            bad.append(h)
            miss.append(f"Handle `{h}` ({', '.join(ws)}) không có email trong danh bạ (config/autopilot_people.json "
                        "hoặc danh bạ người duyệt của máy) — "
                        "thư không tới người này và người này không duyệt được qua thư (gõ sai handle?)")
    for h in sup:
        # bậc trong danh bạ CỤC BỘ (thuộc mã khoá) thấp hơn OWNER/ALL → báo; không có trong danh bạ cục bộ → bậc theo
        # super_approvers (OWNER/ALL — sender_book), không thiếu gì
        ent = local.get(h) if isinstance(local.get(h), dict) else None
        if ent is None or h in bad:
            continue
        prods = {str(p).strip().upper() for p in (ent.get("products") or [])}
        if str(ent.get("tier") or "").upper() != "OWNER" or not ({"ALL", code.upper()} & prods):
            miss.append(f"`{h}` là người duyệt toàn cục (approval_people.super_approvers) nhưng danh bạ của máy ghi "
                        f"bậc {ent.get('tier') or 'NONE'} / sản phẩm {sorted(prods) or '—'} — cần OWNER + ALL để "
                        "duyệt mọi thứ qua thư")
    if where and not bad:
        ok.append(f"Người nhận / người duyệt: {len(where)} handle đều có email trong danh bạ")
    if runner or address_of is not None:
        why: list = []
        if address_of is not None:
            try:
                addr = (address_of(label) if label else None) or None
            except BaseException as e:  # noqa: BLE001
                addr, why = None, [f"{type(e).__name__}: {e}"]
        else:
            addr = bot_address(code, why=why)
        if label and not addr:
            miss.append(f"Không tra được địa chỉ hộp thư bot '{label}' ({'; '.join(why) or 'không rõ lý do'}) — kiểm "
                        f"token Gmail trên máy này ({R.py_cmd()} scripts/gmail_oauth.py --account <nhãn>)")
        elif addr:
            owners = sorted(h for h, v in (book or {}).items() if isinstance(v, dict)
                            and str(v.get("tier") or "NONE").upper() != "NONE"
                            and addr.lower() in {str(e).strip().lower() for e in (v.get("emails") or [])})
            if owners:
                miss.append(f"[P2 — cảnh báo, không chặn] Hộp thư bot {addr} là hộp thư của người duyệt "
                            f"{', '.join(owners)} — người đó không duyệt / dừng qua thư được trên máy này; dùng hộp thư "
                            "riêng cho máy (install --yes --mailbox <nhãn>)")
            else:
                ok.append(f"Hộp thư bot: {addr} (nhãn {label}) — không phải hộp thư của người duyệt nào")
    return ok, miss


def preflight_data_warnings(code: str, *, now: Optional[datetime] = None) -> list[str]:
    """Cảnh báo (không chặn preflight) về độ khớp giữa tài khoản thật và trần cứng/phân loại của máy."""
    from asa_autopilot import config, facts as F
    import asa_update as W
    now = now or utcnow()
    b = config.load_bundle(code, now=now)
    as_of = clock.data_as_of(now, b.timezone, int(b.p("global.data_lag_days", 2) or 2))
    f = F.load_facts(b, as_of=as_of)
    out: list[str] = []
    by_mkt = (b.control or {}).get("kpi_cpi_by_market") or {}

    def kpi(es: M.EntityState) -> float:
        return float(by_mkt.get(es.market or "", b.kpi_cpi))

    kws = [e for e in f.entities.values() if e.ref.kind == M.EntityKind.KEYWORD and not e.deleted
           and (e.status or "ENABLED") == "ENABLED" and e.bid is not None]
    over = [e for e in kws if float(e.bid) > W.HARD_BID_MAX_X_KPI * kpi(e) + 1e-9]
    if kws and over:
        out.append(f"{len(over)}/{len(kws)} từ khoá đang bật có bid > trần cứng {W.HARD_BID_MAX_X_KPI:g}×KPI — máy chỉ "
                   "được HẠ bid các từ khoá này (mọi lệnh tăng bị từ chối); hạ bid xa trên CPT thường không đổi CPT")
    ags = [e for e in f.entities.values() if e.ref.kind == M.EntityKind.ADGROUP and not e.deleted
           and e.cpa_goal is not None]
    cpa_over = [e for e in ags if float(e.cpa_goal) > W.HARD_CPA_MAX_X_KPI * kpi(e) + 1e-9]
    if ags and cpa_over:
        out.append(f"{len(cpa_over)}/{len(ags)} ad group có CPA goal > trần cứng {W.HARD_CPA_MAX_X_KPI:g}×KPI")
    d = f.daily
    try:
        c = d[(d["level"] == "campaign") & (d["date"] > as_of - timedelta(days=28)) & (d["date"] <= as_of)]
        tot = float(c["spend"].sum())
        unk = float(c.loc[c["ctype"] == M.CampaignType.UNKNOWN.value, "spend"].sum())
        if tot > 0 and unk > 0:
            out.append(f"{unk / tot:.0%} chi 28 ngày ({unk:.2f}/{tot:.2f} USD) nằm ở camp chưa phân loại loại camp "
                       "(UNKNOWN) — máy KHÔNG đụng các camp này (không tăng, không giảm, không dừng, không đổi khung; "
                       "chỉ hoàn lệnh cũ của chính máy); khai control.campaign_types theo campaign id (hoặc tên theo "
                       "taxonomy config/paid_ads_engines.json) rồi KICHHOAT")
    except Exception:  # noqa: BLE001
        pass
    out += classification_warnings(f, b.control)
    nm = next_month_gap(code, now=now, control=b.control)
    if nm:
        out.append(nm)
    return out


def classification_warnings(f: Any, control: Optional[dict]) -> list[str]:
    """Dòng preflight về LOẠI CAMP (facts.ctype_source): camp suy theo CẤU TRÚC snapshot (người soát từng suy luận),
    camp người khai ở control.campaign_types, camp còn UNKNOWN kèm lý do, id khai ở control mà không thấy trong dữ liệu."""
    from asa_autopilot import facts as F
    src = getattr(f, "ctype_source", None) or {}
    out: list[str] = []

    def lbl(cid: str, v: dict) -> str:
        return f"{v.get('name') or cid} ({cid})"

    st = [(c, v) for c, v in sorted(src.items()) if v.get("source") == "structure"]
    if st:
        out.append(f"{len(st)} camp phân loại theo CẤU TRÚC snapshot {st[0][1].get('snapshot')}: "
                   + "; ".join(f"{lbl(c, v)} → {v.get('ctype')} ({F.structure_basis(v)})" for c, v in st[:10])
                   + (f"; … +{len(st) - 10}" if len(st) > 10 else "")
                   + " — sai loại thì khai control.campaign_types theo campaign id rồi KICHHOAT")
    ctl = [(c, v) for c, v in sorted(src.items()) if v.get("source") == "control"]
    if ctl:
        out.append(f"{len(ctl)} camp theo control.campaign_types: "
                   + "; ".join(f"{lbl(c, v)} → {v.get('ctype')}" for c, v in ctl[:10])
                   + (f"; … +{len(ctl) - 10}" if len(ctl) > 10 else ""))
    none = [(c, v) for c, v in sorted(src.items()) if v.get("source") == "none"]
    if none:
        out.append(f"{len(none)} camp chưa phân loại (UNKNOWN — máy không đụng): "
                   + "; ".join(f"{lbl(c, v)}: {v.get('detail') or '—'}" for c, v in none[:10])
                   + (f"; … +{len(none) - 10}" if len(none) > 10 else ""))
    miss = sorted(set(F.control_campaign_types(control)) - set(src))
    if miss:
        out.append(f"control.campaign_types khai {len(miss)} camp không có trong dữ liệu của sản phẩm: "
                   f"{', '.join(miss[:10])} — kiểm lại campaign id")
    return out


NEXT_MONTH_WARN_DAY = 20


def next_month_gap(code: str, *, now: datetime, control: Optional[dict] = None) -> Optional[str]:
    """Từ ngày NEXT_MONTH_WARN_DAY: ngân sách tháng SAU chưa khai (budget_month theo tháng, không có "default") ⇒ ngày 1
    tháng sau máy không chạy được (ConfigError). Báo trước để người khai + KICHHOAT kịp."""
    from asa_autopilot import config
    tz = _tz_of(code)
    d = local_today(now, tz)
    if d.day < NEXT_MONTH_WARN_DAY:
        return None
    nxt = (d.replace(day=28) + timedelta(days=4)).replace(day=1).strftime("%Y-%m")
    try:
        ctl = control if control is not None else config.load_control(code)
        config.resolve_budget(ctl, nxt)
    except M.ConfigError as e:
        return (f"Ngân sách tháng {nxt} chưa khai ({e}) — từ ngày 1 máy KHÔNG chạy; khai budget_month[\"{nxt}\"] "
                "(hoặc \"default\") trong control rồi KICHHOAT")
    return None


def declaration_alert(code: str, err: BaseException, *, now: Optional[datetime] = None,
                      sender: Optional[Callable[[str, Any], Optional[str]]] = None) -> Optional[str]:
    """Lượt theo lịch trên runner nổ vì LỖI KHAI BÁO (thiếu ngân sách tháng, control/policy hỏng…) ⇒ máy không chạy
    gì cả, kể cả phanh. Trước đây chỉ in ra màn hình runner (không ai thấy tới khi máy canh báo thiếu báo cáo ngày).
    Gửi [ASA-CANH-BAO] ngay. Người nhận đọc thô từ control (control có thể chính là thứ hỏng) — không có thì bỏ.
    Trả lỗi gửi (None = đã gửi)."""
    now = now or utcnow()
    to_h: list[str] = []
    cc_h: list[str] = []
    try:
        raw = json.loads(paths.control_path(code).read_text(encoding="utf-8"))
        to_h, cc_h = mail_recipients(raw if isinstance(raw, dict) else {}, "ALERT")
    except Exception:  # noqa: BLE001
        pass
    to, cc = _emails_for(to_h), _emails_for(cc_h)
    if not to:
        # control hỏng / không có người nhận: vẫn tới người luôn được Cc (approval_people.always_cc) nếu có
        to, cc = _emails_for(always_cc_handles()), []
    if not to:
        return "không đọc được người nhận từ control"
    alert = {"kind": "KHAI_BAO", "urgent": True, "subject": "khai_bao",
             "text": f"{str(err)[:300]} — lượt theo lịch KHÔNG chạy (không đọc số, không phanh, không ghi). Sửa khai "
                     "báo rồi KICHHOAT nếu đổi control/policy."}
    subj, text = alert_mail(code, [alert], today=local_today(now, _tz_of(code)))
    msg = build_mail(code, to=to, cc=cc, subject=subj, text=text)
    return _deliver(code, msg, mailer=sender)[0]


def pull_commands(code: str, *, now: Optional[datetime] = None) -> list[list[str]]:
    from asa_autopilot import account_state, config
    now = now or utcnow()
    b_tz = _tz_of(code)
    today = local_today(now, b_tz)
    end = (today - timedelta(days=1)).isoformat()
    start7 = (today - timedelta(days=7)).isoformat()
    start35 = (today - timedelta(days=35)).isoformat()
    org, _adam = config.product_ids(code)
    apps = [code] + [c for c in account_state.org_products(org, exclude_code=code)]
    py = sys.executable
    s = str(_SCRIPTS)
    return [
        [py, f"{s}/asa_pull.py", "--product", code, "--project", code, "--campaign-daily", "--start", start35,
         "--end", end, "--strict-coverage"],
        [py, f"{s}/asa_pull.py", "--product", code, "--project", code, "--adgroup-daily", "--start", start35,
         "--end", end, "--strict-coverage"],
        [py, f"{s}/asa_pull.py", "--product", code, "--project", code, "--start", start7, "--end", end],
        [py, f"{s}/asa_settings_snapshot.py", "--product", code],
        [py, f"{s}/asa_change_history_pull.py", "--orgs", org],
        [py, f"{s}/asa_portfolio_pull.py", "--product", code, "--apps", ",".join(apps), "--start", start7, "--end", end,
         "--stages", "searchterms,sov", "--granularity", "DAILY"],
    ]


def run_pull(code: str, *, now: Optional[datetime] = None, timeout: float = 1800.0) -> list[dict]:
    """Kéo số (chỉ đọc) cho lượt chính trên runner. Lỗi một bước không dừng cả mẻ — cổng toàn vẹn của facts quyết
    dữ liệu có đủ tươi để tăng chi hay không (thiếu/cũ → chỉ phanh/giảm)."""
    out: list[dict] = []
    try:
        cmds = pull_commands(code, now=now)
    except Exception as e:  # noqa: BLE001
        return [{"cmd": "pull_commands", "rc": None, "error": f"{type(e).__name__}: {e}"}]
    # Khoá KÉO chung cấp runner (autopilot_core.runner.pull_lock): chờ mẻ kéo của UAC Autopilot trên cùng runner xong
    # rồi mới kéo (chung file _pull_coverage.json của cây Paid Ads + băng thông). Không lấy được → mọi bước coi như hỏng.
    try:
        lock = R.pull_lock(paths.repo_root(), owner=f"ASA {code}")
        lock.__enter__()
    except Exception as e:  # noqa: BLE001
        return [{"cmd": "pull_lock", "rc": None, "error": f"không lấy được khoá kéo chung: {type(e).__name__}: {e}"}]
    try:
        for c in cmds:
            out.append(_run_pull_one(c, timeout))
    finally:
        lock.__exit__(None, None, None)
    return out


def _run_pull_one(c: list[str], timeout: float) -> dict:
    rec: dict = {"cmd": " ".join(Path(x).name if i == 1 else x for i, x in enumerate(c[:3]))}
    try:
        p = subprocess.run(c, cwd=str(paths.repo_root()), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        rec["rc"] = p.returncode
        if p.returncode:
            rec["error"] = ((p.stderr or "") + (p.stdout or ""))[-400:]
    except Exception as e:  # noqa: BLE001
        rec["rc"], rec["error"] = None, f"{type(e).__name__}: {e}"
    return rec


def cmd_pull(code: str, *, dry_run: bool) -> int:
    cmds = pull_commands(code)
    rc = 0
    for c in cmds:
        print("$ " + " ".join(c))
        if dry_run:
            continue
        p = subprocess.run(c, cwd=str(paths.repo_root()))
        rc = rc or p.returncode
    if dry_run:
        print("(--dry-run: chỉ in lệnh đọc, không chạy)")
    return rc


# ----------------------------------------------------------------------------------------------- cài / gỡ (D8)
def install_specs(code: str, *, python: Optional[str] = None, root: Optional[Path] = None) -> list:
    """Các task lịch của (ASA, MÃ) — autopilot_core.taskreg.plan: sổ lịch CHUNG scripts/autopilot_core/schedule.py
    (giờ QUALITY theo policy trên đĩa — cùng nguồn với autoupdate), chạy dưới NGƯỜI DÙNG HIỆN TẠI (Windows: Task
    Scheduler Interactive, không mật khẩu, không admin; macOS: LaunchAgent launchd, không sudo), thư mục chạy = gốc repo.
    Trùng phút với engine khác → ConfigError (không đăng ký: hai engine cùng kéo / cùng gửi thư một lúc)."""
    from autopilot_core import settings as CS, taskreg as TR
    root = Path(root or paths.repo_root())
    clash = TR.collisions(root, CLAIM_NETWORK, code)
    if clash:
        raise M.ConfigError("Lịch trùng phút với engine khác (scripts/autopilot_core/schedule.py): "
                            + "; ".join(clash[:6]))
    return TR.plan(root, CLAIM_NETWORK, code, python=python or sys.executable or "python",
                   workdir=CS.install_root(root))


def install_commands(code: str) -> list[str]:
    """Mô tả từng task (một dòng / task: tên, thứ, giờ, lệnh) — để in kế hoạch. Đăng ký thật: cmd_install --yes."""
    from autopilot_core import taskreg as TR
    return TR.describe(install_specs(code))


def _mailbox_address_of(label: str) -> Optional[str]:
    """Địa chỉ thật của hộp `label` (Gmail users/me/profile) — sau khi máy đã nhận khoá. Lỗi → None (không chặn cài)."""
    if not label:
        return None
    try:
        if mail_backend(label) == "imap":
            a = _imap_box(label).address()
            return str(a).strip().lower() if a and "@" in str(a) else None
        import send_email as SE
        a = SE.mailbox_address(label)
        return str(a).strip().lower() if a and "@" in str(a) else None
    except BaseException:  # noqa: BLE001 — token chưa có / chưa gắn sản phẩm: cài vẫn tiếp
        return None


def _installed_codes(network: str) -> list[str]:
    from autopilot_core import taskreg as TR
    try:
        ents = TR.load_installed(paths.repo_root()).get("entries") or {}
    except Exception:  # noqa: BLE001
        return []
    out = []
    for k, v in ents.items():
        net = str((v or {}).get("network") or str(k).split("/")[0].split(":")[0]).upper()
        code = str((v or {}).get("code") or (v or {}).get("product") or "").upper()
        if net == network and code:
            out.append(code)
    return sorted(set(out))


def cmd_install(code: str, *, yes: bool = False, mailbox: Optional[str] = None, handle: Optional[str] = None,
                takeover: bool = False, reason: Optional[str] = None, now: Optional[datetime] = None,
                runner: Any = None, platform: Optional[str] = None, git_hooks: bool = True,
                address_of: Optional[Callable[[str], Optional[str]]] = None,
                out: Callable[[str], Any] = print) -> int:
    """`install` (D8). Không `--yes` → chỉ in kế hoạch. `--yes`: (1) machine.json (machine_id, handle, nhãn hộp thư
    của máy) → (2) TỰ SINH khoá HMAC còn thiếu → (3) xin khoá (ASA, MÃ) trong sổ khoá chung (thua → dừng, nêu ai giữ;
    `--takeover --reason` chỉ với khoá đã QUÁ HẠN) → (4) nhập bản sao sổ của máy trước (D4, KILL thắng) → (5) đăng
    ký lịch cho người dùng hiện tại (Windows: Task Scheduler; macOS: LaunchAgent launchd) + ghi installed.json +
    core.hooksPath → (6) xin khoá LOOP nếu còn trống (không giành). Nền không cài được lịch (Linux), Python < 3.10, repo
    Mac trong thư mục TCC chặn → từ chối TRƯỚC khi xin khoá (mã 2). Đây là cài LỊCH trên máy — không ghi gì lên Apple.
    Mã thoát 0 = cài xong."""
    from autopilot_core import loop_job as LJ, machine as MC, taskreg as TR
    from asa_autopilot import handover as HO
    root = Path(paths.repo_root())
    now = now or utcnow()
    cl = claims_mod()
    try:
        specs = install_specs(code)
    except M.ConfigError as e:
        out(f"[LỊCH] {e}")
        return 3
    sup, why_unsup = TR.platform_supported(platform, root=root, network=CLAIM_NETWORK)
    plat = platform or sys.platform
    pyc = TR.py_cmd(plat)
    if not yes:
        cfg = MC.machine_config(root)
        sd = paths.secrets_dir()
        miss = [n for n in M.SECRET_KEY_NAMES if not (sd / f"{n}-hmac.key").exists()]
        try:
            st = cl.status(CLAIM_NETWORK, code, fetch=True, root=root)
            cur = next((c for c in (st.claims or []) if c.get("product") == code), None)
        except Exception as e:  # noqa: BLE001
            cur, st = None, SimpleNamespace(message=f"{type(e).__name__}: {e}")
        out(f"KẾ HOẠCH cài ASA Autopilot {code} trên máy {machine_label()} (chưa làm gì — thêm --yes để cài):")
        out(f"  1. machine.json: {'đã có (machine_id ' + cfg['machine_id'][:8] + '…)' if cfg else 'TẠO MỚI'}"
            + (f"; người vận hành → {handle}" if handle else "") + (f"; hộp thư máy → {mailbox}" if mailbox else ""))
        out(f"  2. khoá HMAC của máy: {'đủ' if not miss else 'tự sinh ' + ', '.join(miss)} (không in nội dung)")
        if cur and cur.get("status") == "ACTIVE" and not cur.get("_mine"):
            out(f"  3. xin khoá ASA {code}: ĐANG do {holder_text(cur)} giữ tới {cur.get('lease_until')}"
                + (" (ĐÃ QUÁ HẠN — nhận lại cần --takeover --reason \"...\")" if cur.get("_expired") else
                   " — sẽ bị TỪ CHỐI"))
        else:
            out(f"  3. xin khoá ASA {code}: {'làm mới khoá của máy này' if cur and cur.get('_mine') else 'khoá trống'}"
                + (f" ({getattr(st, 'message', '')})" if getattr(st, "message", "") else ""))
        out("  4. nhập bản sao sổ của máy trước (nếu có) — KILL / kích hoạt / cooldown / test giữ nguyên")
        if plat == "darwin":
            out(f"  5. đăng ký {len(specs)} lịch launchd (LaunchAgent, ~/Library/LaunchAgents) cho người dùng hiện tại "
                "(không sudo; máy ngủ / tắt máy lỡ giờ → chạy bù khi thức / đăng nhập lại trong ngày):")
        else:
            out(f"  5. đăng ký {len(specs)} task Task Scheduler cho người dùng hiện tại (Interactive, không mật khẩu):")
        for line in TR.describe(specs):
            out(line)
        out("  6. khoá learning loop (ASA, LOOP): xin nếu còn trống, không giành của máy khác")
        if not sup:
            out(f"KHÔNG HỖ TRỢ: {why_unsup}.")
        elif plat == "darwin":
            out("Mac: chạy lệnh này trong ứng dụng Terminal (không qua SSH); nếu macOS hỏi \"Allow in the Background\" "
                "cho Python thì bấm cho phép (System Settings › General › Login Items).")
        return 0
    if not sup:
        # E2E-REAL-6: máy không chạy được lịch thì KHÔNG xin khoá (kiểm TRƯỚC claim — không giữ khoá rồi mới báo lỗi)
        out(f"[0/6] {why_unsup} (ASA {code}).")
        return 2
    # (1) machine.json
    try:
        cfg = MC.ensure_machine_config(handle=handle, mailbox=mailbox, root=root)
    except ValueError as e:
        out(f"[MÁY] {e}")
        return 2
    out(f"[1/6] machine.json: machine_id {cfg['machine_id'][:8]}…, người vận hành {cfg.get('handle') or '—'}, hộp thư "
        f"máy {cfg.get('mailbox') or '— (dùng config/projects.json)'}")
    # (2) khoá HMAC
    kres = ensure_keys()
    if kres["errors"]:
        out("[2/6] khoá HMAC LỖI: " + "; ".join(kres["errors"]) + " — dừng cài (không ghi đè khoá cũ)")
        return 2
    out(f"[2/6] khoá HMAC: tạo mới {', '.join(kres['created']) or 'không'}; giữ {', '.join(kres['kept']) or 'không'} "
        "(không in nội dung)")
    keys = load_keys()
    # (3) xin khoá sản phẩm
    try:
        cr = cl.claim(CLAIM_NETWORK, code, takeover=takeover, reason=reason, root=root, now=now)
    except Exception as e:  # noqa: BLE001
        out(f"[3/6] xin khoá ASA {code} lỗi: {type(e).__name__}: {e} — dừng cài")
        return 2
    if not getattr(cr, "ok", False):
        out(f"[3/6] {getattr(cr, 'message', 'không nhận được khoá')}")
        c = getattr(cr, "claim", None)
        if isinstance(c, dict) and c.get("status") == "ACTIVE":
            out(f"      Đang giữ: {holder_text(c)} — tới {c.get('lease_until')} (UTC). Máy này KHÔNG cài lịch.")
        if getattr(cr, "retry_cmd", ""):
            out(f"      Thử lại: {cr.retry_cmd}")
        return 4
    out(f"[3/6] {getattr(cr, 'message', 'đã nhận khoá')}")
    if mailbox or cfg.get("mailbox"):
        addr = (address_of or _mailbox_address_of)(cfg.get("mailbox") or "")
        if addr and addr != cfg.get("mailbox_address"):
            with contextlib.suppress(Exception):
                MC.ensure_machine_config(mailbox_address=addr, root=root)
                out(f"      hộp thư của máy: {addr} (ghi vào khoá ở nhịp tim kế)")
    # (4) nhập bản sao sổ — SAFETY-1 (15/11/2026): nhập KHÔNG thành công (lỗi, hoặc kết quả ngoài imported / noop /
    # nothing — vd sổ cục bộ mới hơn bản sao) → DỪNG TRƯỚC khi đăng ký lịch (như UAC): máy chưa biết KILL / cooldown /
    # lịch sử của máy trước thì không được chạy theo lịch. Khoá vẫn của máy này — sửa rồi chạy lại, hoặc uninstall.
    try:
        imp = HO.receive(code, key=keys["ledger"], now=now, root=root,
                         download=lambda net, c, dest, **kw: cl.download_mirror(net, c, dest, **kw))
    except Exception as e:  # noqa: BLE001
        imp = SimpleNamespace(ok=False, action="error", message=f"{type(e).__name__}: {e}"[:300], warnings=[],
                              aborted_tests=[], revoked_reviews=[], killed=False, kill_file_created=False)
    out(f"[4/6] bản sao sổ: {imp.action} — {_no_email(str(imp.message))}")
    for w in list(getattr(imp, "warnings", None) or [])[:8]:
        out(f"      cảnh báo: {w}")
    for t in list(getattr(imp, "aborted_tests", None) or getattr(imp, "pending_tests", None) or [])[:8]:
        out(f"      phiếu test chờ xác nhận của máy cũ ĐÃ HUỶ (mã ký khoá máy cũ): {t} — người yêu cầu gửi lại TEST "
            "vào hộp thư của máy này")
    if getattr(imp, "revoked_reviews", None):
        out(f"      {len(imp.revoked_reviews)} phiếu xem lại KPI của máy cũ hết hiệu lực — máy này gửi phiếu mới nếu "
            "còn cần")
    if getattr(imp, "killed", False):
        out("      SẢN PHẨM ĐANG DỪNG theo sổ nhận về (KILL thắng) — cần TIEPTUC qua thư trước khi chạy thật")
    if not getattr(imp, "ok", False) or str(getattr(imp, "action", "")) not in ("imported", "noop", "nothing"):
        out(f"[4/6] DỪNG CÀI: đã nhận khoá ASA {code} nhưng CHƯA nhập được bản sao sổ của máy trước — CHƯA đăng ký "
            "lịch (máy chưa biết DỪNG / cooldown / lịch sử của máy trước)"
            + (" ; đã tạo file KILL cục bộ (KILL thắng)" if getattr(imp, "kill_file_created", False) else "")
            + f". Sửa (kiểm bản sao trên nhánh autopilot-claims, máy trước còn chạy không) rồi chạy lại install "
              f"--yes, hoặc nhả khoá: run.py --product {code} uninstall --yes")
        return 7
    # (5) lịch
    from autopilot_core import settings as CS
    res = TR.install(root, CLAIM_NETWORK, code, specs=specs, runner=runner, platform=platform, git_hooks=git_hooks,
                     workdir=CS.install_root(root))
    if res.get("skipped") or res.get("unsupported"):
        out("[5/6] máy này không cài được lịch tự động: "
            + "; ".join(res.get("errors") or ["nền không hỗ trợ (chỉ Windows / macOS)"])
            + f" — khoá vẫn giữ; nhả: run.py --product {code} uninstall --yes")
        return 5
    elif not res.get("ok"):
        out("[5/6] đăng ký lịch LỖI: " + "; ".join(res.get("errors") or ["không rõ"]) + " — khoá vẫn giữ; sửa rồi "
            f"chạy lại install --yes, hoặc gỡ: run.py --product {code} uninstall --yes")
        return 5
    else:
        out(f"[5/6] đã đăng ký {len(res.get('registered') or [])} task {TR.scheduler_name(plat)} (người dùng hiện tại"
            + (", Interactive)" if plat == "win32" else ")")
            + (f"; gỡ task cũ không còn trong lịch: {', '.join(res['removed_stale'])}" if res.get("removed_stale") else "")
            + (f"; core.hooksPath: {res.get('hooks_path')}" if res.get("hooks_path") else ""))
        if res.get("tz_note"):
            out(f"      múi giờ: {res['tz_note']}")
        for n_ in res.get("notes") or []:
            out(f"      lưu ý: {n_}")
    # (6) khoá LOOP
    ok_loop, why_loop = LJ.ensure_loop_claim(CLAIM_NETWORK, claims_mod=cl, root=root)
    out(f"[6/6] khoá learning loop (ASA, LOOP): {why_loop}")
    out(f"XONG: máy này chạy ASA Autopilot {code}. Kiểm: {pyc} scripts/asa_autopilot/run.py --product {code} preflight")
    return 0


def cmd_uninstall(code: str, *, yes: bool = False, reason: Optional[str] = None, now: Optional[datetime] = None,
                  runner: Any = None, platform: Optional[str] = None, out: Callable[[str], Any] = print) -> int:
    """`uninstall` (MỚI, D8): gỡ ĐÚNG các task đã ghi trong installed.json (Windows: Unregister-ScheduledTask; macOS:
    launchctl bootout + xoá đúng plist của mình, lượt đang chạy thì chờ — gỡ LỊCH trên máy, không đụng thực thể quảng
    cáo) → đẩy bản sao sổ cuối + NHẢ khoá (ASA, MÃ) để máy khác nhận → máy không còn sản phẩm ASA nào thì nhả cả khoá
    LOOP. Nhả lỗi mạng → task vẫn gỡ, in lệnh thử lại. Không `--yes` → chỉ in kế hoạch."""
    from autopilot_core import loop_job as LJ, taskreg as TR
    root = Path(paths.repo_root())
    now = now or utcnow()
    cl = claims_mod()
    why = (reason or "").strip() or f"uninstall trên máy {machine_label()}: gỡ lịch ASA Autopilot {code}"
    entry = (TR.load_installed(root).get("entries") or {}).get(TR._key(CLAIM_NETWORK, code)) or {}
    names = list(entry.get("tasks") or [])
    if not yes:
        out(f"KẾ HOẠCH gỡ ASA Autopilot {code} trên máy {machine_label()} (chưa làm gì — thêm --yes để gỡ):")
        out(f"  1. gỡ {len(names) or 'các'} task {TR.scheduler_name(platform)}: "
            f"{', '.join(names) or '(theo lịch hiện tại)'}")
        out(f"  2. đẩy bản sao sổ cuối + NHẢ khoá ASA {code} (lý do: {why})")
        out("  3. máy không còn sản phẩm ASA nào → nhả khoá (ASA, LOOP)")
        return 0
    res = TR.uninstall(root, CLAIM_NETWORK, code, runner=runner, platform=platform)
    if res.get("skipped"):
        out("[1/3] máy này không có lịch tự động (chỉ Windows / macOS) — nếu đã tự thêm dòng crontab của sản phẩm này "
            "thì gỡ bằng tay")
    elif not res.get("ok"):
        out("[1/3] gỡ task LỖI: " + "; ".join(res.get("errors") or ["không rõ"]) + " — CHƯA nhả khoá (lịch còn chạy "
            "thì máy vẫn phải giữ khoá); sửa rồi chạy lại uninstall --yes")
        return 5
    else:
        out(f"[1/3] đã gỡ {len(res.get('removed') or [])} task" + (f"; không có sẵn: {', '.join(res['absent'])}"
                                                                  if res.get("absent") else ""))
    imp_from: Any = None
    try:
        # bản sao trên nhánh do máy khác đẩy: chỉ khẳng định đã nhập (imported_from) khi sổ này ĐÃ nhập đúng bản đó —
        # chưa nhập mà sổ này có dòng riêng → lõi TỪ CHỐI nhả (không mất KILL / cooldown của bên nào — MUST-2)
        gate = handover_gate(code, claim_hold(code), now=now, attempt_import=False)
        imp_from = gate.get("imported_from") if gate.get("ok") else None
        if not gate.get("ok"):
            out(f"      bản sao sổ trên nhánh chưa được nhập vào sổ máy này: {_no_email(str(gate.get('why')))}")
    except Exception:  # noqa: BLE001
        imp_from = None
    try:
        files = mirror_files(code)
    except Exception:  # noqa: BLE001
        files = None
    try:
        rr = _claims_call(cl.release, CLAIM_NETWORK, code, reason=why, mirror_files=files, root=root, now=now,
                          imported_from=imp_from)
    except Exception as e:  # noqa: BLE001
        try:      # E2E-REAL-1: thử lại = `uninstall --yes` của engine (đẩy bản sao cuối rồi nhả) — claims.py release
            retry = str(cl.retry_command("release", CLAIM_NETWORK, code, why[:60]))   # từ chối sản phẩm thật
        except Exception:  # noqa: BLE001 — sổ khoá giả / lõi cũ
            retry = (f'{R.py_cmd()} scripts/asa_autopilot/run.py --product {code} uninstall --yes '
                     f'--reason "{why[:60]}"')
        rr = SimpleNamespace(ok=False, offline=True, message=f"{type(e).__name__}: {e}", retry_cmd=retry)
    if getattr(rr, "ok", False):
        out(f"[2/3] {getattr(rr, 'message', 'đã nhả khoá')}")
    else:
        out(f"[2/3] CHƯA nhả được khoá ASA {code}: {getattr(rr, 'message', '')}")
        if getattr(rr, "retry_cmd", ""):
            out(f"      Thử lại khi có mạng: {rr.retry_cmd}")
    if res.get("ok") and code not in _installed_codes(CLAIM_NETWORK) and not _installed_codes(CLAIM_NETWORK):
        ok_l, why_l = LJ.release_loop_claim(CLAIM_NETWORK, reason=f"gỡ sản phẩm ASA cuối cùng ({code}) trên máy",
                                            claims_mod=cl, root=root)
        out(f"[3/3] khoá learning loop: {why_l}")
    else:
        out("[3/3] máy còn sản phẩm ASA khác — giữ khoá learning loop (nếu có)")
    return 0 if getattr(rr, "ok", False) else 6


# ----------------------------------------------------------------------------------------------- xuất sổ tuần (A5)
_CMD_TOKEN_IN_TEXT = re.compile(r"\b(DUYET|TUCHOI|TIEPTUC|KICHHOAT)(\s+\S+)?\s+[A-Z2-7]{10}\b")
_TOKEN_KEYS = ("token", "token_sha256", "permit", "header_sha256", "message_id_sha256", "mail_hash", "issue")


def _deep_scrub(v: Any) -> Any:
    if isinstance(v, dict):
        return {k: _deep_scrub(x) for k, x in v.items() if str(k).lower() not in _TOKEN_KEYS}
    if isinstance(v, list):
        return [_deep_scrub(x) for x in v]
    if isinstance(v, str):
        return _CMD_TOKEN_IN_TEXT.sub(lambda m: f"{m.group(1)} <mã đã ẩn>", L._EMAIL_RE.sub("<email>", v))
    return v


def iso_week_bounds(week: str) -> tuple[date, date]:
    """'YYYY-Www' → (thứ Hai, Chủ nhật)."""
    import re as _re
    m = _re.fullmatch(r"(\d{4})-W(\d{2})", str(week or ""))
    if not m:
        raise M.ConfigError(f"--week phải dạng YYYY-Www (vd 2026-W45), nhận {week!r}")
    monday = date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
    return monday, monday + timedelta(days=6)


def export_path(code: str, week: str) -> Path:
    import product as _product
    p = paths.export_dir(code) / f"{code}_asa-autopilot-ledger_{week}.jsonl"
    return _product.assert_owner(p, code)


def export_week(code: str, *, now: Optional[datetime] = None, week: Optional[str] = None,
                keys: Optional[dict] = None, runner: Optional[bool] = None, ledger_dir: Optional[Path] = None) -> dict:
    """Bản sổ ĐÃ LÀM SẠCH của một tuần (mặc định: tuần T2–CN vừa xong theo múi giờ org) → knowledge-base/actions/
    asa-autopilot/<MÃ>_asa-autopilot-ledger_<YYYY-Www>.jsonl. Chỉ runner (cần khoá sổ để kiểm chuỗi băm trước khi
    xuất). Bỏ email, địa chỉ, token/mã lệnh, giấy phép, chữ thư; giữ hành động + phán quyết + kết quả cho learning loop.
    Còn sót chuỗi giống email/mã lệnh → KHÔNG ghi (fail-closed)."""
    from asa_autopilot import config
    now = now or utcnow()
    is_r = is_runner(code) if runner is None else bool(runner)
    if not is_r:
        raise M.ConfigError(f"Chỉ máy giữ khoá ASA {code} xuất sổ (cần khoá sổ của máy để kiểm chuỗi băm).")
    keys = keys if keys is not None else load_keys()
    if not keys.get("ledger"):
        raise M.ConfigError("Máy thiếu khoá sổ (install --yes tự sinh) — không xuất.")
    ldir = Path(ledger_dir) if ledger_dir else paths.ledger_dir(code)
    lines = read_lines(ldir)
    ok, bad, why = L.verify(lines, keys["ledger"])
    if not ok:
        raise M.ConfigError(f"Chuỗi băm sổ {code} hỏng ở seq {bad}: {why} — không xuất.")
    tz = config.load_control(code).get("org_timezone") or "UTC"
    if week is None:
        last = local_today(now, tz) - timedelta(days=local_today(now, tz).isoweekday())   # CN tuần trước
        y, w, _ = last.isocalendar()
        week = f"{y}-W{w:02d}"
    lo, hi = iso_week_bounds(week)
    sel = []
    for rec in lines:
        t = clock.parse_ts(rec.get("ts"))
        if t is not None and lo <= local_today(t, tz) <= hi:
            sel.append(rec)
    out = [_deep_scrub(x) for x in L.export_sanitized(sel)]
    # phong bì chung mọi engine (autopilot_core.export): export_schema + network; scrub lần hai + kiểm sạch
    from asa_autopilot import config as _cfg
    from autopilot_core import export as CE
    try:
        out = CE.envelope(out, _cfg.CORE_NETWORK)
    except ValueError as e:
        raise M.ConfigError(f"Bản xuất chưa sạch: {e}") from e
    blob = json.dumps(out, ensure_ascii=False)
    if L._EMAIL_RE.search(blob) or _CMD_TOKEN_IN_TEXT.search(blob):
        raise M.ConfigError("Bản xuất còn chuỗi giống email / mã lệnh — không ghi.")
    path = export_path(code, week)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".jsonl.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        for x in out:
            fh.write(json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n")
    os.replace(tmp, path)
    return {"path": str(path), "week": week, "from": lo.isoformat(), "to": hi.isoformat(), "lines": len(out),
            "events": sorted({str(x.get("event")) for x in out})}


# ----------------------------------------------------------------------------------------------- chất lượng tuần
def quality_pull_command(code: str, start: date, end: date) -> list[str]:
    """Lệnh đọc productPerf (Power BI, chỉ đọc) cho cửa sổ của job tuần — CHỈ job tuần gọi."""
    return [sys.executable, f"{_SCRIPTS}/powerbi_api_productperf.py", "--product", code, "--start", start.isoformat(),
            "--end", end.isoformat()]


def _run_cmd(cmd: list[str], *, timeout: float = 1800.0) -> dict:
    rec: dict = {"cmd": " ".join(Path(x).name if i == 1 else x for i, x in enumerate(cmd[:3]))}
    try:
        p = subprocess.run(cmd, cwd=str(paths.repo_root()), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        rec["rc"] = p.returncode
        if p.returncode:
            rec["error"] = ((p.stderr or "") + (p.stdout or ""))[-400:]
    except Exception as e:  # noqa: BLE001
        rec["rc"], rec["error"] = None, f"{type(e).__name__}: {e}"
    return rec


def quality_weekly(code: str, *, now: Optional[datetime] = None, dry_run: bool = False,
                   out_dir: Optional[Path] = None, runner: Optional[bool] = None, ledger_dir: Optional[Path] = None,
                   keys: Optional[dict] = None, pull: Optional[bool] = None, pull_fn: Any = None,
                   force: bool = False, mail_sender: Any = None) -> dict:
    """Job chất lượng TUẦN: (runner) kéo productPerf cửa sổ [T2 tuần nền đầu, CN+cohort_mature_days] → chấm tuần cohort
    T2–CN vừa xong → ghi dòng sổ QUALITY_WEEK + file <audit>/quality/<YYYY-Www>.json. Không phải runner: không kéo,
    không ghi sổ — chỉ ghi file vào --out (hoặc thư mục tạm). --dry-run: in lệnh kéo + chấm từ đĩa, không ghi gì.
    Tuần đã chấm đủ (không thị trường nào DATA_MISSING) thì bỏ qua, trừ --force."""
    from asa_autopilot import config, facts as F, quality as Q
    now = now or utcnow()
    is_r = is_runner(code) if runner is None else bool(runner)
    writable = is_r and not dry_run
    ldir = Path(ledger_dir) if ledger_dir else paths.ledger_dir(code)
    if writable and keys is None:
        keys = load_keys()
    keys = keys or {}
    vkey = keys.get("ledger") if writable else None
    _lines, state = load_state(ldir, now, vkey)
    bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=_lines)
    tz = bundle.timezone
    today = local_today(now, tz)
    sched = Q.schedule(bundle)
    weeks = Q.baseline_weeks(bundle)
    monday = Q.scoring_week(today, sched)
    wid = Q.week_id(monday)
    p_start, p_end = Q.pull_window(monday, sched, weeks)
    cmd = quality_pull_command(code, p_start, p_end)
    out: dict = {"product": code, "week": wid, "cohort": [monday.isoformat(), (monday + timedelta(days=6)).isoformat()],
                 "pull_window": [p_start.isoformat(), p_end.isoformat()], "cmd": cmd, "dry_run": dry_run,
                 "is_runner": is_r, "pull": None, "ledger": None, "file": None, "record": None}
    prev = state.quality_week
    if writable and not force and isinstance(prev, dict) and prev.get("week") == wid and not any(
            str((r or {}).get("state")) == M.QualityState.DATA_MISSING.value
            for r in (prev.get("markets") or {}).values()):
        out["skipped"] = f"tuần cohort {wid} đã chấm lúc {prev.get('assessed_at')} (chấm lại: --force)"
        out["record"] = prev
        return out
    lock = R.run_lock(paths.audit_dir(code, ensure=True)) if writable else contextlib.nullcontext()
    with lock:
        do_pull = writable if pull is None else (bool(pull) and not dry_run)
        if do_pull and pull_fn is None:
            # khoá KÉO chung cấp runner (autopilot_core.runner.pull_lock) — lượt QUALITY của UAC cùng buổi chiều thứ Năm
            try:
                with R.pull_lock(paths.repo_root(), owner=f"ASA {code} QUALITY"):
                    out["pull"] = _run_cmd(cmd)
            except R.LockTimeout as e:
                out["pull"] = {"rc": None, "error": f"không lấy được khoá kéo chung: {e}"}
        elif do_pull:
            out["pull"] = pull_fn(cmd)
        lag = int(bundle.p("global.data_lag_days", 2) or 2)
        facts = F.load_facts(bundle, as_of=clock.data_as_of(now, tz, lag))
        perf = F.load_perf(code, p_start, p_end)
        try:
            perf_and = F.load_perf(code, p_start, p_end, platform="Android")
        except Exception:  # noqa: BLE001 — đối chứng thiếu thì phép thử ghi "chưa thử", không chặn chấm iOS
            perf_and = None
        assessed = Q.assess_week(facts, bundle, monday, perf=perf, perf_android=perf_and)
        rec = Q.week_record(code, assessed, monday, bundle, now=now)
        if out["pull"] is not None:
            rec["pull_rc"] = out["pull"].get("rc")
        out["record"] = rec
        if dry_run:
            return out
        if writable:
            if keys.get("ledger"):
                append(ldir, keys, [L.entry(M.LedgerEvent.QUALITY_WEEK, product=code,
                                            **{k: v for k, v in rec.items() if k != "product"})], now)
                out["ledger"] = str(ldir)
                out["receipt"] = send_receipt(code, "QUALITY", today, sender=mail_sender)
            else:
                out["error"] = ("thiếu khoá sổ — kết quả tuần CHƯA vào sổ (lượt hằng ngày sẽ coi như thiếu: chỉ "
                                "phanh/giảm)")
        qdir = Path(out_dir) if out_dir else (paths.audit_dir(code, ensure=True) / "quality" if writable
                                              else Path(tempfile.mkdtemp(prefix="asa_quality_week_")))
        qdir.mkdir(parents=True, exist_ok=True)
        fp = qdir / f"{wid}.json"
        fp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        out["file"] = str(fp)
    return out


# ----------------------------------------------------------------------------------------------- LTV/CAC tuần (SPEC v2 §C)
def value_pull_command(code: str, as_of: date) -> list[str]:
    """Lệnh kéo BusMetrics (Power BI, chỉ đọc) cho job tuần — lõi autopilot_core.value.build_pull_command
    (`powerbi_api_pull.py --product <MÃ> --start as_of−35 --end as_of−1`). CHỈ job tuần trên runner chạy."""
    from autopilot_core import value as V
    return V.build_pull_command(code, as_of, python=sys.executable)


def value_weekly(code: str, *, now: Optional[datetime] = None, dry_run: bool = False,
                 runner: Optional[bool] = None, ledger_dir: Optional[Path] = None, keys: Optional[dict] = None,
                 pull: Optional[bool] = None, pull_fn: Any = None, force: bool = False) -> dict:
    """Job LTV/CAC TUẦN (chạy cùng `quality-weekly`): (runner) kéo BusMetrics [as_of−35, as_of−1] → tính LTV/CAC 28
    ngày kết thúc D−3, mục tiêu tháng, hệ số k_m cho mọi thị trường khai trong control.value_guard → ghi MỘT dòng sổ
    VALUE_WEEK (k trước / số tuần dưới ngưỡng / độ cũ đọc lại từ sổ). Không phải runner hoặc --dry-run: không kéo,
    không ghi sổ — chỉ tính từ đĩa để in. Control không có value_guard → bỏ qua. Tuần đã tính đủ (cùng khối control,
    mọi thị trường đọc được) → bỏ qua, trừ --force."""
    from asa_autopilot import config, valueguard as VG
    now = now or utcnow()
    is_r = is_runner(code) if runner is None else bool(runner)
    writable = is_r and not dry_run
    ldir = Path(ledger_dir) if ledger_dir else paths.ledger_dir(code)
    if writable and keys is None:
        keys = load_keys()
    keys = keys or {}
    vkey = keys.get("ledger") if writable else None
    lines, state = load_state(ldir, now, vkey)
    bundle = config.load_bundle(code, now=now, ledger_state=state, ledger_lines=lines)
    today = local_today(now, bundle.timezone)
    out: dict = {"product": code, "as_of": today.isoformat(), "week": VG.week_id(today), "dry_run": dry_run,
                 "is_runner": is_r, "cmd": None, "pull": None, "ledger": None, "record": None}
    vg = VG.cfg(bundle)
    if vg is None:
        out["skipped"] = "control chưa khai value_guard — không tính LTV/CAC"
        return out
    out["cmd"] = value_pull_command(code, today)
    sha = VG.cfg_sha(vg)
    done = VG.week_done(lines, code, out["week"], sha) if writable and not force else None
    if done is not None:
        out["skipped"] = f"tuần {out['week']} đã tính lúc {done.get('ts')} (tính lại: --force)"
        out["record"] = done
        return out
    do_pull = writable if pull is None else (bool(pull) and not dry_run)
    if do_pull and pull_fn is None:
        try:
            with R.pull_lock(paths.repo_root(), owner=f"ASA {code} VALUE"):
                out["pull"] = _run_cmd(out["cmd"])
        except R.LockTimeout as e:
            out["pull"] = {"rc": None, "error": f"không lấy được khoá kéo chung: {e}"}
    elif do_pull:
        out["pull"] = pull_fn(out["cmd"])
    rec = VG.assess_all(code, bundle, lines, today)
    if out["pull"] is not None:
        rec["pull_rc"] = out["pull"].get("rc")
    out["record"] = rec
    if not writable:
        return out
    if not keys.get("ledger"):
        out["error"] = "thiếu khoá sổ — hệ số LTV/CAC tuần CHƯA vào sổ (lượt hằng ngày: không áp, chặn nới)"
        return out
    lock = R.run_lock(paths.audit_dir(code, ensure=True))
    with lock:
        append(ldir, keys, [L.entry(VG.EVENT, product=code, **VG.record_fields(rec))], now)
    out["ledger"] = str(ldir)
    return out


def _print_value(res: dict) -> None:
    from asa_autopilot import report as RP
    if res.get("skipped") and not res.get("record"):
        print(res["skipped"])
        return
    if res.get("cmd"):
        print("$ " + " ".join(res["cmd"]))
    if res.get("dry_run"):
        print("(--dry-run: chỉ in lệnh kéo BusMetrics, không kéo, không ghi sổ — tính thử từ dữ liệu trên đĩa)")
    elif res.get("pull") is None and not res.get("skipped"):
        print("(không kéo: máy này không giữ khoá sản phẩm — tính từ dữ liệu đang có trên đĩa, không ghi sổ)")
    elif res.get("pull") and res["pull"].get("rc") != 0:
        print(f"[KÉO LỖI] {res['pull'].get('error', '')}")
    if res.get("skipped"):
        print(res["skipped"])
    rec = res.get("record") or {}
    print(f"LTV/CAC tuần {rec.get('week')} (cửa sổ {RP.num((rec.get('params') or {}).get('window_days'), 0)} ngày, "
          f"{'ĐANG ÁP' if rec.get('enabled') else 'chỉ tính, chưa áp (enabled=false)'})")
    for m, r in sorted((rec.get("markets") or {}).items()):
        print(f"  {m}: LTV/CAC {RP.num(r.get('ltv_cac') if r.get('ltv_cac') is not None else r.get('ltv_cac_raw'))}"
              f" / mục tiêu {RP.num(r.get('target'))} → hệ số {RP.num(r.get('k'))} ({r.get('action')})"
              + ("" if r.get("data_ok") else f" — dữ liệu: {'; '.join(r.get('data_reasons') or [])}"))
    if res.get("ledger"):
        print(f"Sổ: {res['ledger']} (dòng VALUE_WEEK)")
    if res.get("error"):
        print(f"[CHƯA GHI SỔ] {res['error']}")


def _print_quality(res: dict) -> None:
    from asa_autopilot import report as RP
    print("$ " + " ".join(res["cmd"]))
    if res.get("dry_run"):
        print("(--dry-run: chỉ in lệnh đọc productPerf, không kéo, không ghi — chấm thử từ dữ liệu đang có trên đĩa)")
    elif res.get("pull") is None:
        print("(không kéo: máy này không giữ khoá sản phẩm — chấm từ dữ liệu đang có trên đĩa)")
    elif res["pull"].get("rc") != 0:
        print(f"[KÉO LỖI] {res['pull'].get('error', '')}")
    if res.get("skipped"):
        print(res["skipped"])
    rec = res.get("record") or {}
    print(f"Tuần cohort {res['week']} ({res['cohort'][0]}..{res['cohort'][1]}); nền "
          f"{rec.get('baseline_start')}..{rec.get('baseline_end')}")
    for m, r in (rec.get("markets") or {}).items():
        d = r.get("detail") or {}
        nums = (f"R1 tuần {RP.pct(d.get('r1_recent'))} vs nền {RP.pct(d.get('r1_base'))}, z {d.get('z')}, "
                f"New User {RP.num(d.get('new_user_recent'), 0)}/{RP.num(d.get('new_user_base'), 0)}"
                if d.get("r1_recent") is not None else "")
        why = d.get("reason") or ""
        print(f"  {m}: {r.get('state')}" + (f" — {nums}" if nums else "") + (f" — {why}" if why else ""))
    if res.get("ledger"):
        print(f"Sổ: {res['ledger']} (dòng QUALITY_WEEK)")
    if res.get("file"):
        print(f"File: {res['file']}")
    if res.get("error"):
        print(f"[CHƯA GHI SỔ] {res['error']}")


def cmd_status(code: str) -> int:
    from asa_autopilot import config
    from asa_autopilot.core import activation as A
    now = utcnow()
    lines, st = load_state(paths.ledger_dir(code), now)
    b = config.load_bundle(code, now=now, ledger_state=st, ledger_lines=lines)
    print(f"{product_name(code)} ({code}) — Mode {b.mode.value}; kích hoạt: {'có' if b.activated else 'chưa'}")
    print("  " + A.lock_diff((A.latest_activation(st) or {}).get("hashes") if A.latest_activation(st) else None, b.hashes))
    print(f"  Sổ: {len(lines)} dòng, mã đầu chuỗi {st.head_hash[:16]}; dừng: {st.kill_reason or 'không'}")
    hold = claim_hold(code)
    c = getattr(hold, "claim", None)
    who = "máy này" if hold.ok else (holder_text(c) if isinstance(c, dict) and c.get("status") == "ACTIVE" else "chưa ai")
    print(f"  Khoá ASA {code}: {who} — {getattr(hold, 'reason', '')}; duyệt còn hiệu lực: {len(st.approvals)}")
    mb = mailbox_info(code)
    print(f"  Hộp thư của máy: {mb.get('label') or '—'} ({mb.get('source') or 'chưa có'})")
    ex = L.executed(st)
    print(f"  Đã áp: {len(ex)} lệnh; lần cuối: {ex[-1].get('executed_at') if ex else '—'}")
    return 0


def cmd_replay(code: str, *, ledger_dir: Optional[Path] = None) -> dict:
    from asa_autopilot import config, memory as MEM
    now = utcnow()
    _lines, st = load_state(Path(ledger_dir) if ledger_dir else paths.ledger_dir(code), now)
    b = config.load_bundle(code, now=now, ledger_state=st, ledger_lines=_lines)
    mem = MEM.derive(st, b)
    return _jsonable(mem)


def cmd_selftest() -> int:
    from asa_autopilot import selftest as ST
    return ST.main([])


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True, help="mã sản phẩm (config/projects.json)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("preflight")
    p = sub.add_parser("pull")
    p.add_argument("--dry-run", action="store_true")
    for name in ("plan", "watch", "reconcile", "report"):
        p = sub.add_parser(name)
        p.add_argument("--out")
        p.add_argument("--slot", default="MAIN", choices=[s.value for s in M.DAILY_SLOTS])
        p.add_argument("--dry-run", action="store_true",
                       help="chỉ đọc (mặc định của bước này — không sổ, không thư, không ghi Apple)")
    p = sub.add_parser("execute")
    p.add_argument("--fake", action="store_true")
    p.add_argument("--ledger-dir")
    p.add_argument("--out")
    p.add_argument("--slot", default="MAIN", choices=[s.value for s in M.DAILY_SLOTS])
    p.add_argument("--force", action="store_true")
    p.add_argument("--sim-days", type=int, help="mô phỏng N ngày (backtest, CHỈ client giả — đòi --fake)")
    p.add_argument("--sim-start", help="as_of ngày đầu mô phỏng YYYY-MM-DD (mặc định: lùi N ngày từ dữ liệu cuối)")
    p.add_argument("--sim-approve", action="store_true", help="nhánh có duyệt giả (mọi đề xuất scale được duyệt)")
    p.add_argument("--sim-kpi", type=float, help="KPI CPI thay cho control (vd nhánh CPI xấu)")
    p.add_argument("--sim-budget", type=float, help="ngân sách tháng (USD) thay cho control")
    p.add_argument("--sim-assume-gates", action="store_true",
                   help="GIẢ ĐỊNH cổng toàn vẹn đạt + chất lượng XANH + install_metric=installs")
    p.add_argument("--sim-snapshot", help="ảnh chụp cài đặt dùng cho mọi ngày mô phỏng")
    p.add_argument("--sim-out", help="ghi kết quả (.json; kèm .md cùng tên)")
    p = sub.add_parser("quality-weekly")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--out")
    p.add_argument("--force", action="store_true")
    p = sub.add_parser("value-weekly", help="LTV/CAC tuần (cũng chạy kèm quality-weekly)")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true")
    sub.add_parser("poll")
    p = sub.add_parser("rollback")
    p.add_argument("--action")
    p.add_argument("--since")
    p = sub.add_parser("kill")
    p.add_argument("--reason", default="dừng tay qua run.py kill")
    p = sub.add_parser("resume")
    p.add_argument("--reason", default="chạy tiếp qua run.py resume")
    sub.add_parser("status")
    p = sub.add_parser("replay")
    p.add_argument("--ledger-dir")
    p = sub.add_parser("install", help="cài lịch trên MÁY NÀY (không --yes: chỉ in kế hoạch)")
    p.add_argument("--yes", action="store_true", help="cài thật: machine.json + khoá HMAC + khoá sản phẩm + lịch")
    p.add_argument("--mailbox", help="nhãn hộp thư của máy (config/gmail-<nhãn>-credentials.json; không 'personal')")
    p.add_argument("--handle", help="handle người vận hành máy (như config/team-roster.md)")
    p.add_argument("--takeover", action="store_true", help="nhận lại khoá ĐÃ QUÁ HẠN của máy khác (cần --reason)")
    p.add_argument("--reason", help="lý do (takeover)")
    p = sub.add_parser("uninstall", help="gỡ lịch trên MÁY NÀY + nhả khoá (không --yes: chỉ in kế hoạch)")
    p.add_argument("--yes", action="store_true")
    p.add_argument("--reason", help="lý do nhả khoá (ghi vào sổ khoá)")
    p = sub.add_parser("export")
    p.add_argument("--week", help="tuần ISO YYYY-Www (mặc định: tuần T2–CN vừa xong theo múi giờ org)")
    sub.add_parser("selftest")
    return ap


def _print_plan(summary: dict) -> None:
    acts = summary.get("actions") or []
    print(f"{summary['name']} ({summary['product']}) — Mode {summary['mode']}{' (mô phỏng LIVE)' if summary.get('simulated') else ''}"
          f"; dữ liệu tới {summary['as_of']}; {len(acts)} lệnh")
    cts = summary.get("campaign_types") or []
    if cts:
        print("  Loại camp: " + "; ".join(f"{c['campaign_id']} {c.get('ctype')} ({c.get('source')})" for c in cts))
    for a in acts:
        bb = ", ".join(g["gid"] for g in a.get("blocked_by") or [])
        print(f"  {a['action_id']:<22} {a['rule_id']:<16} {a['entity_key']:<40} {a['field']:<12} "
              f"{a.get('before')} → {a.get('after') if a['op'] == 'SET' else 'TẠO'}  [{a['state']}"
              f"{'→' + a['exec_state'] if a.get('exec_state') else ''}]{' ' + bb if bb else ''}")


def main(argv: Optional[list[str]] = None) -> int:
    a = build_parser().parse_args(argv)
    code = a.product.strip().upper()
    now = utcnow()
    try:
        if a.cmd == "preflight":
            return cmd_preflight(code)
        if a.cmd == "pull":
            return cmd_pull(code, dry_run=a.dry_run)
        if a.cmd == "install":
            if a.takeover and not (a.reason or "").strip():
                print("--takeover cần --reason \"...\" (ghi vào sổ khoá).")
                return 2
            return cmd_install(code, yes=a.yes, mailbox=a.mailbox, handle=a.handle, takeover=a.takeover,
                               reason=a.reason, now=now)
        if a.cmd == "uninstall":
            return cmd_uninstall(code, yes=a.yes, reason=a.reason, now=now)
        if a.cmd == "export":
            if not is_runner(code):
                print(f"Máy này không giữ khoá ASA {code} — chỉ máy giữ khoá xuất sổ (cần khoá sổ để kiểm chuỗi băm).")
                return 2
            res = export_week(code, now=now, week=a.week)
            print(f"Đã xuất {res['lines']} dòng sổ tuần {res['week']} ({res['from']}..{res['to']}) → {res['path']}")
            return 0
        if a.cmd == "selftest":
            return cmd_selftest()
        if a.cmd == "quality-weekly":
            res = quality_weekly(code, now=now, dry_run=a.dry_run, out_dir=Path(a.out) if a.out else None,
                                 force=a.force)
            _print_quality(res)
            # LTV/CAC tuần chạy cùng job (lịch chung không thêm job mới); lỗi khai báo → in, không che kết quả chất lượng
            try:
                vres = value_weekly(code, now=now, dry_run=a.dry_run, force=a.force)
                _print_value(vres)
            except M.ConfigError as e:
                vres = {"error": f"value_guard: {e}"}
                print(f"[LTV/CAC] {e}")
            return 0 if not res.get("error") and not vres.get("error") else 1
        if a.cmd == "value-weekly":
            vres = value_weekly(code, now=now, dry_run=a.dry_run, force=a.force)
            _print_value(vres)
            return 0 if not vres.get("error") else 1
        if a.cmd == "status":
            return cmd_status(code)
        if a.cmd == "replay":
            print(json.dumps(cmd_replay(code, ledger_dir=a.ledger_dir), ensure_ascii=False, indent=1))
            return 0
        if a.cmd in ("plan", "watch", "reconcile"):
            run = build_run(code, now=now, slot=M.Slot(a.slot))
            if a.cmd == "reconcile":
                reconcile_run(run)
            s = summarize(run)
            if a.cmd == "plan":
                _print_plan(s)
            elif a.cmd == "watch":
                for w in s["watch"]:
                    print(f"  {w['action_id']}: {w['verdict']} — {w['note_vi']}")
                print(f"{len(s['watch'])} phán quyết")
            else:
                print(json.dumps(s["reconcile"], ensure_ascii=False, indent=1))
            if a.out:
                Path(a.out).write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8")
                print(f"→ {a.out}")
            return 0
        if a.cmd == "report":
            res = cycle(code, now=now, out_dir=Path(a.out) if a.out else None, send=False) if not is_runner(code) else \
                None
            if res is None:   # máy giữ khoá: báo cáo không ghi sổ
                run = build_run(code, now=now)
                reconcile_run(run)
                s = summarize(run)
                s["_control_recipients"], s["_control_cc"] = mail_recipients(run.bundle.control, "REPORT")
                rep = write_report(s, out_dir=Path(a.out) if a.out else None)
            else:
                rep = res["report"]
            print(f"Báo cáo: {rep['md_path']}\nThư nháp: {rep['eml_path']}\nTiêu đề: {rep['subject']}")
            if rep.get("lint") and not rep["lint"]["ok"]:
                print(rep["lint"]["out"])
            return 0
        if a.cmd == "execute":
            if a.sim_days:
                if not a.fake:
                    print("Mô phỏng chỉ chạy với --fake (client ASA giả).")
                    return 2
                from asa_autopilot import simulate as SIM
                res = SIM.simulate(code, days=int(a.sim_days),
                                   start=date.fromisoformat(a.sim_start) if a.sim_start else None,
                                   approve=a.sim_approve, kpi=a.sim_kpi, budget=a.sim_budget,
                                   assume_gates=a.sim_assume_gates,
                                   snapshot=Path(a.sim_snapshot) if a.sim_snapshot else None,
                                   log=lambda r: print(f"  ngày {r['day']:>2} {r['as_of']} {r['regime']:<6} dự phóng "
                                                       f"{r['proj_pct']:.1%} → {r['after_pct']:.1%} (được phép "
                                                       f"{float(r['allowed_pct']):.0%}) tăng {r['ups']} giảm {r['downs']}"
                                                       + (f" · duyệt {r['approved_ceiling']:.0%} → {r['approved_after_pct']:.1%}"
                                                          if r.get("approved_after_pct") is not None else ""),
                                                       flush=True))
                if a.sim_out:
                    outp = Path(a.sim_out)
                    outp.parent.mkdir(parents=True, exist_ok=True)
                    outp.write_text(json.dumps(_jsonable(res), ensure_ascii=False, indent=1), encoding="utf-8")
                    outp.with_suffix(".md").write_text(SIM.summary_md({"mô phỏng": res}, code=code), encoding="utf-8")
                    print(f"→ {outp}")
                print(f"Vi phạm: {len(res['violations'])}" + ("" if not res["violations"] else
                                                                " — " + "; ".join(res["violations"][:5])))
                return 0 if not res["violations"] else 1
            if not a.fake and not is_runner(code):
                print(f"Máy này không giữ khoá ASA {code} — không ghi. Chạy khô: thêm --fake. Nhận khoá: install --yes.")
                return 2
            res = cycle(code, now=now, slot=M.Slot(a.slot), fake=a.fake,
                        ledger_dir=Path(a.ledger_dir) if a.ledger_dir else None,
                        out_dir=Path(a.out) if a.out else None, force=a.force)
            if res.get("skipped"):
                print(res["skipped"])
                return 0
            if res.get("summary"):
                _print_plan(res["summary"])
            print(f"Sổ: {res['ledger_dir']}")
            if res.get("report"):
                print(f"Báo cáo: {res['report']['md_path']}\nThư nháp: {res['report']['eml_path']}")
            if res.get("report_error"):
                print(f"Báo cáo ngày lỗi: {res['report_error']} (cảnh báo khẩn đã xử lý trước báo cáo)")
                return 1
            return 0
        if a.cmd == "poll":
            if not is_runner(code):
                print(f"Máy này không giữ khoá ASA {code} — không đọc hộp thư bot, không ghi sổ.")
                return 0
            keys = load_keys()
            mark = _ledger_mark(code)
            why_mb: list = []
            mails = fetch_mail(code, why=why_mb)
            if mails is None:
                print("Chưa đọc được hộp thư bot (" + ("; ".join(why_mb) or "thiếu quyền Gmail hoặc chưa khai hộp thư")
                      + ") — không có lệnh nào được xử lý.")
                return 1
            with R.run_lock(paths.audit_dir(code, ensure=True)):
                res = process_commands(code, mails, now=now, ledger_dir=paths.ledger_dir(code, ensure=True), keys=keys)
            for r in res:
                print(f"  {r['verb']}: {'OK' if r['ok'] else 'TỪ CHỐI'} — {r['detail']}")
            pushed = False
            if any(r["verb"] == "DUYET" and r["ok"] for r in res):
                out = cycle(code, now=now, slot=M.Slot.POLL, keys=keys, mails=[], force=True)
                pushed = bool((out.get("mirror_push") or {}).get("ok"))
                print(f"Đã chạy việc đã duyệt: {len(out.get('results') or [])} lệnh")
            nm = [r for r in res if r.get("near_miss")]
            if nm:
                out = cycle(code, now=now, slot=M.Slot.POLL, keys=keys, mails=[], force=True, extra_alerts=[
                    {"kind": "LENH_SAI", "urgent": bool(r.get("stop")), "subject": f"cmd:{r.get('mail_hash', '')[:12]}",
                     "text": f"Thư của {r.get('handle') or 'người trong domain'}: {r.get('detail')}"} for r in nm])
                pushed = pushed or bool((out.get("mirror_push") or {}).get("ok"))
                print(f"Đã báo lại {len(nm)} dòng lệnh sai cú pháp")
            if not pushed:
                # MUST-3: DUNG / TIEPTUC / KICHHOAT qua thư ghi sổ ngoài cycle → đẩy bản sao ngay (lượt cycle ở trên đã
                # đẩy trọn sổ thì thôi)
                mp = push_mirror_if_written(code, mark, now=now, why="poll")
                if mp.get("action") != "none" and not mp.get("ok"):
                    print(f"Bản sao sổ chưa đẩy được ({mp.get('action')}: {mp.get('message')}) — lượt sau thử lại")
            return 0
        if a.cmd in ("kill", "resume", "rollback"):
            if not is_runner(code):
                if a.cmd == "kill":
                    # File dừng khẩn nằm trong thư mục gitignore của MÁY NÀY — không bao giờ tới máy đang giữ khoá.
                    # Tạo nó ở đây chỉ khiến người tưởng máy đã dừng trong khi máy kia vẫn tiêu tiền.
                    c = getattr(claim_hold(code), "claim", None)
                    who = holder_text(c) if isinstance(c, dict) else "máy đang giữ khoá"
                    print(f"CHƯA DỪNG: máy này không giữ khoá ASA {code} — lệnh kill ở đây KHÔNG có tác dụng tới {who}.\n"
                          f"Dừng bằng thư: trả lời thư báo cáo của bot, dòng đầu ghi `DUNG {code}` "
                          f"(hoặc `DUNG HOAN {code}` để hoàn các lần tăng 7 ngày); dừng MỌI máy: bật công tắc dừng "
                          "chung (kill_networks: [\"ASA\"]) trong config/autopilot_core.json, commit + push.")
                    return 2
                print(f"Máy này không giữ khoá ASA {code} — không ghi sổ.")
                return 2
            keys = load_keys()
            ldir = paths.ledger_dir(code, ensure=True)
            mark = _ledger_mark(code)
            if a.cmd == "kill":
                from asa_autopilot.core import kill as K
                K.touch_kill_file(paths.kill_file(code), a.reason, now=now)
                append(ldir, keys, [L.entry(M.LedgerEvent.KILL, product=code, source="run.py", reason=a.reason)], now)
                print("Đã dừng (file dừng khẩn + dòng KILL).")
                mp = push_mirror_if_written(code, mark, now=now, why="kill")     # MUST-3
                if not mp.get("ok"):
                    print(f"Bản sao sổ chưa đẩy được ({mp.get('action')}) — lượt sau thử lại")
                return 0
            if a.cmd == "resume":
                print("Chạy tiếp chỉ qua thư TIEPTUC <MÃ> <mã> (xác minh người gửi + mã HMAC). Lệnh này chỉ in hướng dẫn.")
                return 0
            since = clock.parse_ts(a.since) if a.since else None
            res = cmd_revert(code, now=now, ledger_dir=ldir, keys=keys, since=since,
                             action_ids={a.action} if a.action else None, rule=M.RuleId.CMD_REVERT)
            for r in res:
                print(f"  {r['action_id']} (hoàn {r['parent']}): {r['state']}")
            push_mirror_if_written(code, mark, now=now, why="rollback")          # MUST-3
            return 0
    except M.ConfigError as e:
        print(f"[KHAI BÁO] {e}")
        if a.cmd == "execute" and not getattr(a, "fake", False) and not getattr(a, "sim_days", None) and is_runner(code):
            with contextlib.suppress(Exception):
                err = declaration_alert(code, e, now=now)
                print("Đã gửi cảnh báo khai báo" if err is None else f"Không gửi được cảnh báo khai báo: {err}")
        return 3
    except Exception as e:  # noqa: BLE001 — lỗi khai báo của registry/product (vd mã sản phẩm gõ sai)
        if _is_declaration_error(e):
            print(f"[KHAI BÁO] {e}")
            return 3
        raise
    return 1


def _is_declaration_error(e: BaseException) -> bool:
    try:
        reg = _registry()
        if isinstance(e, getattr(reg, "RegistryError", ())):
            return True
    except Exception:  # noqa: BLE001
        pass
    return any(c.__name__ in ("RegistryError", "ProductError", "ProductNotDeclared", "ProductAmbiguous")
               for c in type(e).__mro__)


if __name__ == "__main__":
    sys.exit(main())
