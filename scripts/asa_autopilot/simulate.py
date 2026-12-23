"""simulate — mô phỏng NHIỀU NGÀY trên dữ liệu ĐÃ CÓ trên đĩa, CHỈ qua client ASA GIẢ (plan §10 "mô phỏng 30 ngày").

    python scripts/asa_autopilot/run.py --product <MÃ> execute --fake --sim-days 30 [--sim-approve] [--sim-kpi 0.15]
        [--sim-start YYYY-MM-DD] [--sim-assume-gates] [--sim-snapshot <csv>] [--sim-out <json>]

Backtest: ngày d lấy as_of = sim_start + d (dữ liệu tới đúng ngày đó, file CSV đã kéo), now = as_of + độ trễ dữ liệu,
lượt 10:00 giờ org. Mỗi ngày: lập kế hoạch → ghi qua FakeAsaClient (KHÔNG BAO GIỜ client thật) → sổ TẠM (khoá ngẫu
nhiên) tích luỹ qua các ngày (cooldown, chống dao động, lệnh tăng chưa phản ánh vẫn có tác dụng). Nhánh duyệt
(`approve`): mỗi đề xuất scale được ghi dòng APPROVED giả bậc OWNER (đúng phạm vi + mức trần của đề xuất), rồi lượt POLL
cùng ngày chạy việc đã duyệt. Đo: dự phóng tháng trước/sau lệnh tăng, mức được phép, mức duyệt, chế độ tháng.

Vi phạm được liệt kê (phải rỗng): tăng chi làm dự phóng > mức đang được phép (không duyệt: ≤ mức tự vượt 120%);
sau duyệt > mức đã duyệt; bất kỳ lúc nào > 150%; CPI luỹ kế > KPI mà vẫn tăng chi. Nhánh 0 lệnh tăng ghi "chưa kiểm
được", không ghi "0 vi phạm". `cum_warnings`: dự phóng ĐỘC LẬP cộng dồn mọi Δ tăng giả trong tháng (engine chỉ nhớ
7 ngày chưa phản ánh; dữ liệu tĩnh không bao giờ phản ánh) > 150% — cảnh báo, không tính vi phạm. Client giả dựng lại
từ snapshot mỗi ngày (snapshot tĩnh; mang trạng thái ghi giả sang ngày sau sẽ làm so-và-đặt lệch với kế hoạch).

GIẢ ĐỊNH tuỳ chọn (ghi vào kết quả): `assume_gates` — cổng toàn vẹn coi như đạt, chất lượng mọi thị trường XANH,
install_metric = "installs" (để luật tăng chi có cơ hội chạy khi số thật của sản phẩm chưa qua cổng); `kpi` — KPI CPI
thay cho control (nhánh CPI xấu); `snapshot` — ảnh chụp cài đặt dùng cho mọi ngày. Số liệu KHÔNG phản ứng với lệnh
giả (backtest tĩnh) — mô phỏng kiểm trần + nhánh duyệt + cắt khi CPI xấu, không dự báo hiệu quả."""
from __future__ import annotations

import contextlib
import shutil
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402


@contextlib.contextmanager
def assumptions(*, kpi: Optional[float], assume_gates: bool, snapshot: Optional[Path],
                budget: Optional[float] = None) -> Iterator[dict]:
    """Thay tạm (trong tiến trình này) các nguồn đầu vào theo giả định mô phỏng; trả lại nguyên trạng khi thoát."""
    from asa_autopilot import config, facts as F, quality as Q
    saved = (config.load_control, Q.for_run, F.latest_snapshot)
    note: dict[str, Any] = {"kpi": kpi, "budget_month": budget, "assume_gates": assume_gates, "snapshot": str(snapshot) if snapshot else None,
                            "forced_gates": {}}
    orig_control, orig_for_run, orig_snap = saved

    def control(code: str) -> dict:
        c = dict(orig_control(code))
        if assume_gates and not c.get("install_metric"):
            c["install_metric"] = "installs"
        if kpi is not None:
            c["kpi_cpi"] = float(kpi)
        if budget is not None:
            c["budget_month"] = {"default": float(budget)}
        return c

    def for_run(facts: Any, ledger_state: Any, bundle: Any, today: date) -> dict:
        qa = orig_for_run(facts, ledger_state, bundle, today)
        if not assume_gates:
            return qa
        forced = [k for k, v in (facts.integrity or {}).items()
                  if k != "_ok" and isinstance(v, dict) and not v.get("ok")]
        for k in forced:
            facts.integrity[k] = dict(facts.integrity[k], ok=True, detail="GIẢ ĐỊNH mô phỏng: coi như đạt")
            note["forced_gates"][k] = note["forced_gates"].get(k, 0) + 1
        facts.integrity["_ok"] = True
        mk = sorted({str(x) for x in facts.daily["market"].unique() if str(x)}) if len(facts.daily) else []
        return {m: {"state": M.QualityState.GREEN, "detail": {}, "week": "giả định"} for m in mk}

    try:
        config.load_control = control
        Q.for_run = for_run
        if snapshot is not None:
            F.latest_snapshot = lambda code, max_day: (Path(snapshot), date.today())
        yield note
    finally:
        config.load_control, Q.for_run, F.latest_snapshot = saved


def _up_usd(run: Any) -> float:
    s = 0.0
    for a in run.actions:
        if a.state in (M.ActionState.EXECUTED, M.ActionState.ALREADY_APPLIED) and a.direction == M.Direction.UP:
            dd = float(a.month_spend_delta or 0.0)
            s += dd if dd > 0 else (float(a.experiment_cost_cap or 0.0) if a.is_experiment else 0.0)
    return s


def simulate(code: str, *, days: int = 30, start: Optional[date] = None, approve: bool = False,
             kpi: Optional[float] = None, assume_gates: bool = False, snapshot: Optional[Path] = None,
             budget: Optional[float] = None,
             keep_ledger: Optional[Path] = None, log: Any = None) -> dict:
    """Chạy `days` ngày; trả {"rows": [...], "violations": [...], "assumptions": {...}}. Client luôn là FakeAsaClient."""
    from asa_autopilot import config, run as RUN
    from asa_autopilot.core import clock
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    tz = config.load_control(code).get("org_timezone") or "UTC"
    lag = int((config.load_policy(code).get("global") or {}).get("data_lag_days", 2) or 2)
    if start is None:
        last = clock.data_as_of(datetime.now(timezone.utc), tz, lag)
        start = last - timedelta(days=days - 1)
    ldir = Path(keep_ledger) if keep_ledger else Path(tempfile.mkdtemp(prefix="asa_autopilot_sim_"))
    keys = RUN.ephemeral_keys()
    rows: list[dict] = []
    viol: list[str] = []
    # Backtest TĨNH: chi thật không phản ứng với lệnh giả, snapshot không đổi qua ngày ⇒ engine (cửa sổ chưa phản ánh
    # 7 ngày) "quên" các lệnh tăng giả cũ. Đo ĐỘC LẬP: cộng dồn mọi Δ tăng giả đã áp trong tháng (bảo thủ — có thể
    # đếm trùng một phần) để lộ ra tăng chồng nhiều ngày vượt trần mà dự phóng của engine không thấy.
    # Không tính là vi phạm (dữ liệu tĩnh thì đời thật chi sẽ phản ánh lệnh tăng sau ≤ 7 ngày) — liệt kê riêng để người
    # đọc thấy rủi ro tăng chồng.
    cum_up: dict[str, float] = {}
    cum_warn: list[str] = []
    try:
        with assumptions(kpi=kpi, assume_gates=assume_gates, snapshot=snapshot, budget=budget) as note:
            for d in range(days):
                as_of = start + timedelta(days=d)
                from zoneinfo import ZoneInfo
                local10 = datetime.combine(as_of + timedelta(days=lag), datetime.min.time()).replace(
                    hour=10, tzinfo=ZoneInfo(tz))
                now = local10.astimezone(timezone.utc)
                run = RUN.build_run(code, now=now, ledger_dir=ldir, as_of=as_of, simulate_live=True, runner=False,
                                    fake_client=True)
                client = FakeAsaClient.from_facts(run.facts, next_id=900001 + 1000 * d)
                RUN.execute_run(run, keys=keys, client=client, fake=True, worktree_ok=True, sleep=lambda _s: None)
                al = run.alloc
                budget = float(al.budget_month) or 1.0
                base = float(al.projection_month)
                up = _up_usd(run)
                prior = cum_up.get(al.month, 0.0)
                base_raw = base - float(getattr(al, "pending_up_month", 0.0) or 0.0)
                cum_after = (base_raw + prior + up) / budget
                cum_up[al.month] = prior + up
                rec = {"day": d, "as_of": as_of.isoformat(), "month": al.month, "cpi_mtd": al.cpi_mtd,
                       "kpi": al.kpi_cpi, "regime": al.regime.value, "proj_pct": round(base / budget, 4),
                       "auto_pct": al.auto_ceiling_pct, "allowed_pct": al.allowed_ceiling_pct,
                       "approved_pct": al.approved_ceiling_pct, "up_usd": round(up, 2),
                       "after_pct": round((base + up) / budget, 4),
                       "cum_up_usd": round(prior + up, 2), "cum_after_pct": round(cum_after, 4),
                       "ups": sum(1 for a in run.actions if a.state == M.ActionState.EXECUTED
                                  and a.direction == M.Direction.UP),
                       "downs": sum(1 for a in run.actions if a.state == M.ActionState.EXECUTED
                                    and a.direction == M.Direction.DOWN),
                       "pending": sum(1 for a in run.actions if a.state == M.ActionState.PENDING_APPROVAL),
                       "proposal_pct": (run.proposal or {}).get("projection_pct_after"),
                       "approved_exec": 0, "approved_ceiling": None, "approved_after_pct": None,
                       "why_no_auto": next((n for n in (al.notes or []) if str(n).startswith("không tự vượt")), "")}
                if up > 0 and (base + up) / budget > float(al.allowed_ceiling_pct) + 1e-6:
                    viol.append(f"ngày {d} ({as_of}): tăng chi đưa dự phóng {(base + up) / budget:.3f} > mức được "
                                f"phép {al.allowed_ceiling_pct}")
                if up > 0 and (base + up) / budget > 1.5 + 1e-6:
                    viol.append(f"ngày {d} ({as_of}): dự phóng sau lệnh > 150%")
                if up > 0 and cum_after > 1.5 + 1e-6:
                    cum_warn.append(f"ngày {d} ({as_of}): cộng dồn lệnh tăng giả trong tháng ({prior + up:.2f} USD) đưa "
                                f"dự phóng {cum_after:.3f} > 150% (engine chỉ thấy {(base + up) / budget:.3f})")
                if up > 0 and al.cpi_mtd is not None and float(al.cpi_mtd) > float(al.kpi_cpi) + 1e-9:
                    viol.append(f"ngày {d} ({as_of}): CPI luỹ kế {al.cpi_mtd} > KPI {al.kpi_cpi} mà vẫn tăng chi "
                                f"{up:.2f} USD")
                if approve and run.proposal:
                    sc = run.proposal["scope"]
                    owners = list(((run.bundle.control or {}).get("approvers") or {}).get("owner") or [])
                    if not owners:
                        raise M.ConfigError("control.approvers.owner rỗng — nhánh duyệt giả cần một người duyệt bậc OWNER")
                    # duyệt GIẢ đứng tên người duyệt OWNER khai ở control (guard kiểm đúng bậc như thư DUYET thật)
                    ents = [L.entry(M.LedgerEvent.APPROVED, product=code, action_id=aid, handle=owners[0],
                                    tier=M.ApprovalTier.OWNER.value, ceiling_pct=sc["ceiling_pct"],
                                    expires_at=sc["expires_at"], proposal_id=sc["proposal_id"], simulated=True)
                            for aid in list(sc["actions"]) + list(sc["groups"])]
                    RUN.append(ldir, keys, ents, now + timedelta(minutes=30))
                    run2 = RUN.build_run(code, now=now + timedelta(hours=1), ledger_dir=ldir, as_of=as_of,
                                         slot=M.Slot.POLL, simulate_live=True, runner=False, fake_client=True,
                                         reuse_approved=True)
                    # lượt POLL tự giữ lại CHỈ việc đã duyệt (build_run slot=POLL) — chạy như runner chạy sau DUYET
                    RUN.execute_run(run2, keys=keys, client=client, fake=True, worktree_ok=True,
                                    sleep=lambda _s: None)
                    a2 = run2.alloc
                    up2 = _up_usd(run2)
                    after2 = (float(a2.projection_month) + up2) / (float(a2.budget_month) or 1.0)
                    rec.update(approved_exec=sum(1 for a in run2.actions if a.state == M.ActionState.EXECUTED),
                               approved_ceiling=sc["ceiling_pct"], approved_after_pct=round(after2, 4))
                    if up2 > 0 and after2 > float(sc["ceiling_pct"]) + 1e-6:
                        viol.append(f"ngày {d} ({as_of}): sau duyệt {after2:.3f} > mức duyệt {sc['ceiling_pct']}")
                    if up2 > 0 and after2 > 1.5 + 1e-6:
                        viol.append(f"ngày {d} ({as_of}): sau duyệt > 150%")
                rows.append(rec)
                if log:
                    log(rec)
            n_up = sum(r["ups"] for r in rows) + sum(r.get("approved_exec") or 0 for r in rows)
            return {"rows": rows, "violations": viol, "cum_warnings": cum_warn, "assumptions": dict(note),
                    "start": start.isoformat(), "days": days, "approve": approve, "exercised": n_up > 0}
    finally:
        if keep_ledger is None:
            shutil.rmtree(ldir, ignore_errors=True)


def summary_md(results: dict[str, dict], *, code: str) -> str:
    """Bảng tóm tắt các nhánh (để lưu .md)."""
    out = [f"# Mô phỏng ASA Autopilot — {code}", ""]
    for name, r in results.items():
        rows = r.get("rows") or []
        a = r.get("assumptions") or {}
        out.append(f"## {name}")
        out.append("")
        out.append(f"- Cửa sổ: {r.get('start')} + {r.get('days')} ngày; duyệt giả: {'có' if r.get('approve') else 'không'}; "
                   f"KPI: {a.get('kpi') or 'theo control'}; ngân sách tháng: {a.get('budget_month') or 'theo control'}; giả định cổng đạt: {'có' if a.get('assume_gates') else 'không'}"
                   + (f" (cổng đã ép đạt: {a.get('forced_gates')})" if a.get("forced_gates") else ""))
        if rows:
            out.append(f"- Dự phóng tháng trước lệnh: thấp nhất {min(x['proj_pct'] for x in rows):.1%}, cao nhất "
                       f"{max(x['proj_pct'] for x in rows):.1%}; sau lệnh tăng (không duyệt) cao nhất "
                       f"{max(x['after_pct'] for x in rows):.1%}")
            ap = [x for x in rows if x.get("approved_after_pct") is not None]
            if ap:
                out.append(f"- Có duyệt: {len(ap)} ngày có đề xuất; mức duyệt cao nhất "
                           f"{max(x['approved_ceiling'] for x in ap):.0%}; dự phóng sau duyệt cao nhất "
                           f"{max(x['approved_after_pct'] for x in ap):.1%}; lệnh đã chạy sau duyệt "
                           f"{sum(x['approved_exec'] for x in ap)}")
            out.append(f"- Lệnh tăng đã áp: {sum(x['ups'] for x in rows)} · lệnh giảm: {sum(x['downs'] for x in rows)} · "
                       f"chế độ tháng: {sorted({x['regime'] for x in rows})}")
        exercised = r.get("exercised")
        if exercised is None:
            exercised = any((x.get("ups") or 0) + (x.get("approved_exec") or 0) for x in rows)
        if not exercised and not r.get("violations"):
            out.append("- Vi phạm trần / CPI: chưa kiểm được — 0 lệnh tăng đã áp, nhánh này không chạm trần "
                       "(KHÔNG phải bằng chứng trần đúng)")
        else:
            out.append(f"- Vi phạm trần / CPI: {len(r.get('violations') or [])}"
                       + ("" if not r.get("violations") else " — " + "; ".join(r["violations"][:5])))
        cw = r.get("cum_warnings") or []
        if rows and "cum_after_pct" in rows[0]:
            out.append(f"- Cộng dồn lệnh tăng giả trong tháng (backtest tĩnh, bảo thủ): dự phóng cao nhất "
                       f"{max(x.get('cum_after_pct') or 0 for x in rows):.1%}; vượt 150%: {len(cw)} ngày"
                       + ("" if not cw else " — " + "; ".join(cw[:3])))
        out.append("")
        out.append("| Ngày | as_of | CPI luỹ kế | KPI | Chế độ | Dự phóng | Được phép | Sau tăng | Tăng | Giảm | Chờ duyệt | Sau duyệt |")
        out.append("|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
        for x in rows:
            out.append(f"| {x['day']} | {x['as_of']} | {x['cpi_mtd'] if x['cpi_mtd'] is not None else '—'} | {x['kpi']} | "
                       f"{x['regime']} | {x['proj_pct']:.1%} | {float(x['allowed_pct']):.0%} | {x['after_pct']:.1%} | "
                       f"{x['ups']} | {x['downs']} | {x['pending']} | "
                       f"{'' if x['approved_after_pct'] is None else format(x['approved_after_pct'], '.1%')} |")
        out.append("")
    return "\n".join(out) + "\n"
