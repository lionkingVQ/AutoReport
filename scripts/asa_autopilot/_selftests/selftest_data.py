"""selftest_data — nhóm dữ liệu: config (gộp + chỉ siết + ConfigError + mode), facts (lọc adamId, ctype, khử trùng,
cổng toàn vẹn), quality, allocate (regime, trần tự vượt, duyệt, KPI ô), stats, account_state, snapshot.
Offline trên gốc repo giả (fakes.fake_root) + CSV giả (fake_data.make_scenario) — sản phẩm ZZ, app anh em YY."""
from __future__ import annotations

import json
import math
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

from asa_autopilot import fakes, fake_data
from asa_autopilot import model as M
from asa_autopilot._selftests import Harness

UTC = timezone.utc
AS_OF = date(2026, 6, 20)
NOW = datetime(2026, 6, 22, 10, 0, tzinfo=UTC)
CODE, SIB = fakes.FAKE_CODE, fakes.FAKE_SIBLING


def _clear() -> None:
    fakes._clear_caches()


def _load(fr, **knobs):
    from asa_autopilot import config, facts
    sc = fake_data.make_scenario(fr, as_of=AS_OF, **knobs)
    b = config.load_bundle(CODE, now=NOW)
    f = facts.load_facts(b, as_of=AS_OF)
    return sc, b, f


def _qweek(f, b):
    """Chấm tuần cohort như job tuần (đọc productPerf qua facts.load_perf) — tuần chín mới nhất tính từ NOW."""
    from asa_autopilot import facts, quality
    sched = quality.schedule(b)
    mon = quality.scoring_week(NOW.date(), sched)
    lo, hi = quality.pull_window(mon, sched, quality.baseline_weeks(b))
    return quality.assess_week(f, b, mon, perf=facts.load_perf(CODE, lo, hi))


def _alloc(f, b, ledger_state=None, quality=None):
    from asa_autopilot import allocate
    return allocate.allocate(f, b, None, ledger_state, now=NOW, quality=quality if quality is not None else _qweek(f, b))


def _with(tmp: Path, name: str, fn, **knobs) -> None:
    base = tmp / name
    with fakes.fake_root(base) as fr:
        sc, b, f = _load(fr, **knobs)
        fn(fr, sc, b, f)


# ----------------------------------------------------------------------------------------------- facts
def _t_facts_normal(h: Harness, tmp: Path) -> None:
    def fn(fr, sc, b, f):
        d = f.daily
        yy = sc["yy_campaign"]
        h.check("facts: không một dòng YY trong daily", yy not in set(d["campaign_id"]) and float(d["spend"].max()) < 700)
        h.check("facts: không thực thể YY trong snapshot", all(es.ref.campaign_id != yy for es in f.entities.values()))
        h.check("facts: search term/SOV/change history không có YY",
                yy not in set(f.searchterms["campaign_id"]) and "yyapp" not in set(f.sov["search_term"])
                and yy not in set(f.changes["campaign_id"]) and float(f.searchterms["spend"].max()) < 500)
        ct = {es.ref.campaign_id: es.ctype.value for es in f.entities.values() if es.ref.kind == M.EntityKind.CAMPAIGN}
        exp = {cid: c["ctype"] for cid, c in sc["campaigns"].items()}
        h.check("facts: ctype đúng (Brand/Generic/Competitor/Discovery, nhãn rỗng → taxonomy, Other → UNKNOWN)",
                ct == exp, f"{ct} vs {exp}")
        dct = d[d["level"] == "campaign"].groupby("campaign_id")["ctype"].first().to_dict()
        h.check("facts: ctype trong bảng daily khớp", dct == exp, str(dct))
        dup = d.duplicated(["date", "level", "entity_key"]).sum()
        old_day = sc["start"]
        c1 = d[(d["level"] == "campaign") & (d["campaign_id"] == "1001") & (d["date"] == old_day)]["spend"].sum()
        h.check("facts: khử trùng (ngày, id) — file ngày cuối muộn hơn thắng, không còn số ×10",
                dup == 0 and 0 < c1 < 10, f"dup={dup} spend={c1}")
        rk = sc["keyword_keys"][sc["keywords"]["repair"]]
        h.check("facts: từ khoá daily mang keyword_id từ snapshot (entity_key ổn định)",
                rk in set(d["entity_key"]) and rk in f.entities)
        h.check("facts: cổng toàn vẹn đạt ở kịch bản thường", f.integrity_ok, json.dumps(f.integrity, ensure_ascii=False,
                                                                                        default=str)[:400])
        he = sc["human_edit"]
        hrow = f.changes[f.changes["entity_key"] == he["entity_key"]]
        brow = f.changes[f.changes["modified_by"] == sc["bot_user"]]
        h.check("facts: change history tách người (is_bot False) và bot (is_bot True)",
                len(hrow) == 1 and not bool(hrow["is_bot"].iloc[0]) and hrow["field"].iloc[0] == "bid"
                and len(brow) == 1 and bool(brow["is_bot"].iloc[0]))
        from asa_autopilot import facts as F
        pf = F.load_perf(CODE, AS_OF - timedelta(days=90), AS_OF)
        h.check("facts: load_perf (job tuần) đọc productPerf chỉ iOS", len(pf) > 0 and float(pf["r1"].min()) > 0.2)
        h.check("facts: lượt hằng ngày KHÔNG đọc productPerf (perf rỗng, không còn cổng perf)",
                len(f.perf) == 0 and "perf" not in f.integrity)
        h.check("facts: User Ads iOS theo thị trường", set(f.user_ads["market"]) == set(fakes.MARKETS))
        sib = f.sibling_kw
        h.check("facts: sibling_kw thấy từ khoá ENABLED của YY, bỏ PAUSED",
                ("M1", "learn xx", SIB) in set(zip(sib["market"], sib["keyword"], sib["app_code"]))
                and "xx words" not in set(sib["keyword"]))
        st = f.searchterms
        h.check("facts: search term có harvest + negative + brand anh em",
                {sc["search_terms"]["harvest"], sc["search_terms"]["negative"],
                 sc["search_terms"]["sibling_brand"]} <= set(st["search_term"]))
    _with(tmp, "normal_facts", fn)


def _t_facts_precedent_long(h: Harness, tmp: Path) -> None:
    """budget BUD-1 (vòng chốt): load_facts giữ chuỗi DÀI cho cổng tiền lệ (chi / install cấp camp + đổi ngân sách cấp
    camp ~365 + 14 ngày), trong khi `daily` / `changes` vẫn cắt cửa sổ 60 ngày như cũ."""
    from asa_autopilot import config, facts, paths
    with fakes.fake_root(tmp / "prec_long") as fr:
        fake_data.make_scenario(fr, as_of=AS_OF)
        old = [AS_OF - timedelta(days=300 - i) for i in range(5)]
        hdr = ["date", "campaignId", "campaignName", "adamId", "market", "loai_campaign", "impressions", "taps",
               "installs", "spend", "currency"]
        fake_data._w(paths.cleaned_dir(CODE) / f"asa_campaign_daily_usd_{CODE}_{old[0]}_{old[-1]}.csv", hdr,
                     [{"date": d.isoformat(), "campaignId": "1002", "campaignName": "M1_ZZ_Category",
                       "adamId": fake_data.ADAM, "market": "M1", "loai_campaign": "Category", "impressions": 1000,
                       "taps": 100, "installs": 40, "spend": 50.0, "currency": "USD"} for d in old])
        ts = datetime.combine(old[2], datetime.min.time(), tzinfo=UTC) + timedelta(hours=5)
        ch_h = ["event_ts_utc", "event_date", "ad_account_id", "product", "map_basis", "user_type", "modified_by",
                "transaction_id", "event_type", "entity_type", "entity_id", "campaign_id", "campaign_name",
                "ad_group_id", "adam_id", "entity_name", "match_type", "field", "old_value", "new_value", "detail_id"]
        fake_data._w(paths.asa_raw_dir(CODE) / f"asa_change_history_{fake_data.ORG}_{CODE}_{old[0]}_{old[-1]}.csv",
                     ch_h, [{"event_ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%S.000"), "event_date": old[2].isoformat(),
                             "ad_account_id": fake_data.ORG, "product": CODE, "map_basis": "adam",
                             "user_type": "CUSTOMER", "modified_by": fake_data.HUMAN_USER, "transaction_id": "tx-old",
                             "event_type": "UPDATE", "entity_type": "Campaign", "entity_id": "1002",
                             "campaign_id": "1002", "campaign_name": "M1_ZZ_Category", "ad_group_id": "",
                             "adam_id": fake_data.ADAM, "entity_name": "M1_ZZ_Category", "match_type": "",
                             "field": "dailyBudget.value.amount", "old_value": "50", "new_value": "60",
                             "detail_id": "Campaign.1002.tx-old"}])
        b = config.load_bundle(CODE, now=NOW)
        f = facts.load_facts(b, as_of=AS_OF)
        pdd = f.precedent_daily
        h.check("BUD-1 ASA facts: chuỗi dài precedent_daily có ngày cách as_of 300 ngày (daily vẫn cắt 60 ngày)",
                pdd is not None and old[0] in set(pdd["date"]) and old[0] not in set(f.daily["date"])
                and min(f.daily["date"]) >= AS_OF - timedelta(days=facts.WINDOW_DAYS - 1), str(None if pdd is None
                                                                                               else len(pdd)))
        pc = f.precedent_changes
        h.check("BUD-1 ASA facts: lần người đổi ngân sách 298 ngày trước có trong precedent_changes, không trong changes",
                pc is not None and "tx-old" not in set(f.changes.get("field_raw", [])) and len(pc) >= 1
                and old[2] in set(pc["date"]) and old[2] not in set(f.changes["date"]), str(None if pc is None
                                                                                            else len(pc)))


def _t_facts_integrity(h: Harness, tmp: Path) -> None:
    def no_snap(fr, sc, b, f):
        h.check("integrity: thiếu snapshot → cổng snapshot trượt, _ok False",
                not f.integrity["snapshot"]["ok"] and not f.integrity_ok)
        rk = sc["keyword_keys"][sc["keywords"]["repair"]]
        h.check("integrity: thiếu snapshot vẫn dựng thực thể từ asa_pf_bids (lọc adamId)",
                rk in f.entities and all(es.ref.campaign_id != sc["yy_campaign"] for es in f.entities.values()))
    _with(tmp, "no_snapshot", no_snap, drop_snapshot=True)

    _with(tmp, "old_snapshot", lambda fr, sc, b, f: h.check(
        "integrity: snapshot quá tuổi → trượt", not f.integrity["snapshot"]["ok"]), snapshot_age_days=3)

    def no_perf(fr, sc, b, f):
        qa = _qweek(f, b)
        h.check("quality tuần: thiếu productPerf → DATA_MISSING",
                qa["M1"]["state"] == M.QualityState.DATA_MISSING and qa["M2"]["state"] == M.QualityState.DATA_MISSING)
        h.check("integrity: lượt hằng ngày không phụ thuộc productPerf (thiếu file vẫn qua cổng ngày)", f.integrity_ok)
    _with(tmp, "no_perf", no_perf, drop_perf=True)

    _with(tmp, "eur", lambda fr, sc, b, f: h.check(
        "integrity: lệch tiền tệ → cổng currency trượt", not f.integrity["currency"]["ok"]), currency="EUR")
    _with(tmp, "cov_gap", lambda fr, sc, b, f: h.check(
        "integrity: sổ độ phủ báo thiếu → cổng coverage trượt", not f.integrity["coverage"]["ok"]), coverage_ok=False)
    _with(tmp, "no_ch", lambda fr, sc, b, f: h.check(
        "integrity: thiếu change history → trượt", not f.integrity["change_history"]["ok"]), drop_change_history=True)


# ----------------------------------------------------------------------------------------------- quality + allocate
def _cell_installs(f, as_of: date) -> dict[str, float]:
    d = f.daily
    c = d[(d["level"] == "campaign") & (d["date"] > as_of - timedelta(days=28)) & (d["ctype"] != "UNKNOWN")]
    out: dict[str, float] = {}
    for (m, t), g in c.groupby(["market", "ctype"]):
        out[f"{m}|{t}"] = float(g["installs"].sum())
    return out


def _t_allocate(h: Harness, tmp: Path) -> None:
    def normal(fr, sc, b, f):
        a = _alloc(f, b)
        h.check("allocate: kịch bản thường → SCALE", a.regime == M.Regime.SCALE, f"{a.regime} {a.notes}")
        h.check("allocate: đủ điều kiện tự vượt → auto ceiling 1,20",
                abs(a.auto_ceiling_pct - 1.20) < 1e-9 and abs(a.approved_ceiling_pct - 1.20) < 1e-9, str(a.notes))
        ins = _cell_installs(f, AS_OF)
        tot = sum(ins[k] for k in a.cell_kpi)
        wavg = sum(ins[k] * v for k, v in a.cell_kpi.items()) / tot
        h.check("allocate: KPI ô bình quân theo install ≤ 0,95 × KPI", wavg <= 0.95 * b.kpi_cpi + 1e-9, f"{wavg:.4f}")
        h.check("allocate: KPI ô giữ thứ hạng (Brand < Competitor) và nằm trong [0,4; 1,6]×KPI",
                a.cell_kpi["M1|BRAND"] < a.cell_kpi["M1|COMPETITOR"]
                and all(0.4 * b.kpi_cpi - 1e-9 <= v <= 1.6 * b.kpi_cpi + 1e-9 for v in a.cell_kpi.values())
                and not any(k.endswith("UNKNOWN") for k in a.cell_kpi))
        cap = 1.5 * a.allowed_ceiling_pct * b.budget_month / 30
        h.check("allocate: Σ trần ngân sách ngày theo ô = 1,5 × trần tháng ÷ số ngày",
                abs(sum(a.cell_daily_cap.values()) - cap) < 0.1, f"{sum(a.cell_daily_cap.values())} vs {cap}")
        d = f.daily
        mtd = d[(d["level"] == "campaign") & (d["date"] >= date(2026, 6, 1))]["spend"].sum()
        h.check("allocate: spend MTD = Σ chi camp từ mùng 1 tới as_of; dự phóng > MTD",
                abs(a.spend_mtd - mtd) < 0.01 and a.projection_month > a.spend_mtd)
        appr = SimpleNamespace(approvals={
            "AS-ZZ-20260622-01": {"handle": "ZzLead", "tier": "LEADER", "ts": (NOW - timedelta(hours=1)).isoformat(),
                                  "ceiling_pct": 1.40}}, actions={})
        a2 = _alloc(f, b, appr)
        h.check("allocate: duyệt LEADER còn hạn → trần duyệt kẹp ở 1,35", abs(a2.approved_ceiling_pct - 1.35) < 1e-9,
                str(a2.approved_ceiling_pct))
        appr.approvals["AS-ZZ-20260622-02"] = {"handle": "ZzOwner", "tier": "OWNER",
                                               "ts": (NOW - timedelta(hours=2)).isoformat(), "ceiling_pct": 1.70}
        h.check("allocate: duyệt OWNER kẹp ở trần chủ 1,50", abs(_alloc(f, b, appr).approved_ceiling_pct - 1.5) < 1e-9)
        old = SimpleNamespace(approvals={"x": {"tier": "OWNER", "ts": (NOW - timedelta(hours=30)).isoformat(),
                                               "ceiling_pct": 1.5}}, actions={})
        h.check("allocate: duyệt hết hạn (> 24 giờ) không tính", abs(_alloc(f, b, old).approved_ceiling_pct - 1.2) < 1e-9)
        kid = sc["keyword_keys"][sc["keywords"]["scale"]]
        ex_at = datetime.combine(AS_OF - timedelta(days=5), datetime.min.time(), tzinfo=UTC)
        ls = SimpleNamespace(approvals={}, actions={"AS-ZZ-1": {
            "action_id": "AS-ZZ-1", "entity_key": kid, "is_experiment": True, "executed_at": ex_at.isoformat(),
            "state": "EXECUTED", "entity": {"kind": "KEYWORD"}}})
        exp = d[(d["entity_key"] == kid) & (d["date"] >= ex_at.date())]["spend"].sum()
        a3 = _alloc(f, b, ls)
        h.check("allocate: chi thử nghiệm MTD từ action is_experiment đã chạy",
                exp > 0 and abs(a3.experiment_spend_mtd - exp) < 0.01 and abs(a3.experiment_cap - 300) < 1e-6,
                f"{a3.experiment_spend_mtd} vs {exp}")
    _with(tmp, "alloc_normal", normal)

    def over(fr, sc, b, f):
        a = _alloc(f, b)
        h.check("allocate: overspend → CUT (dự phóng > trần được phép)",
                a.regime == M.Regime.CUT and a.projection_pct > a.allowed_ceiling_pct, f"{a.projection_pct:.2f}")
    _with(tmp, "alloc_over", over, overspend=True)

    def bad(fr, sc, b, f):
        a = _alloc(f, b)
        h.check("allocate: CPI xấu → CUT và không tự vượt (auto 1,00)",
                a.regime == M.Regime.CUT and a.cpi_mtd > b.kpi_cpi and a.auto_ceiling_pct == 1.0, str(a.notes))
    _with(tmp, "alloc_bad", bad, bad_cpi=True)

    def red(fr, sc, b, f):
        qa = _qweek(f, b)
        a = _alloc(f, b, quality=qa)
        h.check("quality tuần: R1 tụt mạnh → RED", qa["M1"]["state"] == M.QualityState.RED
                and qa["M2"]["state"] == M.QualityState.GREEN, str(qa["M1"]["detail"]))
        h.check("allocate: chất lượng RED → auto ceiling 1,00", a.auto_ceiling_pct == 1.0, str(a.notes))
    _with(tmp, "q_red", red, quality_drop_market="M1", quality_drop="red")

    def amber(fr, sc, b, f):
        qa = _qweek(f, b)
        h.check("quality tuần: R1 tụt vừa → AMBER", qa["M2"]["state"] == M.QualityState.AMBER, str(qa["M2"]["detail"]))
    _with(tmp, "q_amber", amber, quality_drop_market="M2", quality_drop="amber")

    def low(fr, sc, b, f):
        from asa_autopilot import quality
        qa = _qweek(f, b)
        h.check("quality tuần: New User ít → INSUFFICIENT", qa["M2"]["state"] == M.QualityState.INSUFFICIENT)
        h.check("quality: up_blocked ở ô INSUFFICIENT, không chặn ô GREEN",
                quality.up_blocked(qa, "M2") and not quality.up_blocked(qa, "M1"))
    _with(tmp, "q_low", low, quality_low_volume_market="M2")

    def gap(fr, sc, b, f):
        qa = _qweek(f, b)
        a = _alloc(f, b, quality=qa)
        h.check("quality tuần: lệch install ASA ↔ User Ads > 5% → cờ user_ads_gap, không tự vượt",
                qa["M1"]["detail"]["user_ads_gap"]["flag"] and a.auto_ceiling_pct == 1.0)
    _with(tmp, "q_gap", gap, user_ads_factor=0.5)


# ----------------------------------------------------------------------------------------------- stats
def _t_stats(h: Harness) -> None:
    from asa_autopilot import stats
    cpi, lo, hi = stats.cpi_ci(100.0, 50)
    _, lo2, hi2 = stats.cpi_ci(100.0, 50, phi=3.0)
    h.check("stats: CI CPI bao CPI, φ lớn → CI rộng hơn", lo < cpi == 2.0 < hi and lo2 < lo and hi2 > hi)
    c0, l0, h0 = stats.cpi_ci(30.0, 0)
    h.check("stats: 0 install → CPI None, cận trên vô cực", c0 is None and h0 == math.inf and l0 > 0)
    h.check("stats: CPI biên — Δinstall nhiễu → None; Δinstall ≤ 0 → None",
            stats.marginal_cpi(100, 50, 110, 53) is None and stats.marginal_cpi(100, 50, 150, 45) is None)
    m = stats.marginal_cpi(1000, 500, 1400, 640)
    h.check("stats: CPI biên rõ → Δspend/Δinstall kèm CI", m is not None and abs(m["cpi"] - 400 / 140) < 1e-9
            and m["lo"] < m["cpi"] < m["hi"] and m["z"] >= 2)
    h.check("stats: MDE giảm khi mẫu tăng", stats.mde(100) > stats.mde(1000) > 0 and stats.mde(0) is None)
    p, plo, phi_ = stats.prop_ci(30, 100)
    h.check("stats: CI tỉ lệ Wilson", plo < p == 0.3 < phi_ and stats.prop_ci(0, 0) == (None, None, None))


# --------------------------------------------------------------- stats không scipy + phụ thuộc khai đủ (MAC-REAL-1)
# Giá trị chuẩn tính ngày 16/11/2026 bằng scipy 1.18.1 theo ĐÚNG công thức cũ của stats._poisson_ci:
#   α = 2·(1 − norm.cdf(z)); lo = 0,5·chi2.ppf(α/2, 2k); hi = 0,5·chi2.ppf(1 − α/2, 2k + 2).
# (count, z, lo, hi) — phủ k = 0, k < 1, k nhỏ, hai bên ngưỡng cầu phương 200, k lớn.
_GARWOOD_SCIPY_REF = (
    (0, 1.28, 0.0, 2.2998631213778933),
    (0.3, 1.28, 0.0003266759596449339, 2.802683005208558),
    (1, 1.28, 0.10566341480985647, 3.8862981042803106),
    (2, 1.96, 0.24219820648427978, 7.224798399620252),
    (5, 1.28, 2.4347170746886895, 9.269597042585039),
    (12.5, 1.645, 7.305344236593859, 20.05733469926428),
    (50, 1.28, 41.18870342893235, 60.32704902182136),
    (50, 1.96, 37.11075537559116, 65.91907146459724),
    (199, 1.28, 181.1696696149546, 218.30123200785968),
    (201, 1.28, 183.07909248464512, 220.39158363893736),
    (1000, 1.645, 948.5553810190214, 1053.6079138146226),
    (25000, 1.28, 24797.828235254707, 25203.601412096494),
    (100000, 1.96, 99381.1413217017, 100621.7561759633),
    (7, 0.0, 6.66963707454977, 7.669249442500804),
    (3, 2.576, 0.3378027661652662, 10.978132877309264),
)
# Tên import ≠ tên gói pip; gói kéo theo bởi gói đã khai (requests → certifi/urllib3/idna/charset_normalizer,
# pandas → dateutil/pytz/numpy) coi như đã khai.
_IMPORT_TO_DIST = {"jwt": "pyjwt", "PIL": "pillow", "googleapiclient": "google-api-python-client", "google": "google-auth",
                   "docx": "python-docx", "yaml": "pyyaml", "dateutil": "python-dateutil", "pymysql": "pymysql"}
_TRANSITIVE_OK = {"certifi", "urllib3", "idna", "charset_normalizer", "dateutil", "pytz", "numpy"}
_OPTIONAL_EXC = {"ImportError", "ModuleNotFoundError", "Exception", "BaseException"}


def _ast_imports(path: Path) -> list[tuple[str, bool, int]]:
    """(module, optional, line) của MỌI lệnh import (cả import trễ trong hàm). optional = nằm trong khối try có
    except ImportError/ModuleNotFoundError/Exception/BaseException/trần (thiếu gói thì tự lùi, không làm hỏng lượt)."""
    import ast

    def opt_try(t: "ast.Try") -> bool:
        for hd in t.handlers:
            if hd.type is None:
                return True
            for n in (hd.type.elts if isinstance(hd.type, ast.Tuple) else [hd.type]):
                if (isinstance(n, ast.Name) and n.id in _OPTIONAL_EXC) or (
                        isinstance(n, ast.Attribute) and n.attr in _OPTIONAL_EXC):
                    return True
        return False

    out: list[tuple[str, bool, int]] = []

    def visit(node, opt: bool) -> None:
        if isinstance(node, ast.Import):
            out.extend((a.name, opt, node.lineno) for a in node.names)
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
            out.append((node.module, opt, node.lineno))
            out.extend((f"{node.module}.{a.name}", opt, node.lineno) for a in node.names)
        if isinstance(node, ast.Try) or type(node).__name__ == "TryStar":
            o2 = opt or opt_try(node)
            for b in node.body:
                visit(b, o2)
            for part in (node.handlers, node.orelse, node.finalbody):
                for b in part:
                    visit(b, opt)
            return
        for ch in ast.iter_child_nodes(node):
            visit(ch, opt)

    visit(ast.parse(path.read_text(encoding="utf-8"), filename=str(path)), False)
    return out


def _undeclared_imports(entries: list[Path], scripts: Path, declared: set[str]) -> dict[str, set[str]]:
    """Đi theo import nội bộ (scripts/<mod>.py, gói, gói không __init__ như lib/) từ các file vào; trả {gói bên thứ ba
    KHÔNG tuỳ chọn mà requirements.txt không khai: {file:dòng}}."""
    import sys as _sys
    std = set(getattr(_sys, "stdlib_module_names", ()))

    def local(mod: str):
        p = scripts.joinpath(*mod.split("."))
        if p.with_suffix(".py").is_file():
            return [p.with_suffix(".py")]
        if (p / "__init__.py").is_file():
            return [p / "__init__.py"]
        return None

    seen: set[Path] = set()
    queue = list(entries)
    bad: dict[str, set[str]] = {}
    while queue:
        f = queue.pop()
        if f in seen or not f.is_file():
            continue
        seen.add(f)
        for mod, opt, ln in _ast_imports(f):
            top = mod.split(".")[0]
            if top in std or top == "__future__":
                continue
            lf = local(mod)
            if lf is not None:
                queue.extend(x for x in lf if "_selftests" not in x.parts)
                continue
            if local(top) is not None or (scripts / top).is_dir():
                continue                                  # "from gói import tên" (tên không phải module) / gói lib/
            if opt or top in _TRANSITIVE_OK:
                continue
            if _IMPORT_TO_DIST.get(top, top).lower().replace("_", "-") in declared:
                continue
            try:
                where = f.relative_to(scripts.parent).as_posix()
            except ValueError:
                where = f.name
            bad.setdefault(top, set()).add(f"{where}:{ln}")
    return bad


def _t_stats_noscipy(h: Harness, tmp: Path) -> None:
    """MAC-REAL-1 (16/11/2026): stats.py từng `from scipy import stats` ở cấp module nhưng requirements.txt không khai
    scipy → .venv mới trên Mac (setup.py chỉ cài requirements) hỏng MỌI lượt ASA (ModuleNotFoundError ngay khi
    build_run nạp allocate). Nay Garwood tính bằng thư viện chuẩn; phép thử khoá (1) tương đương scipy, (2) nạp
    được engine khi CHẶN scipy, (3) mọi import bên thứ ba trên đường chạy ASA đều khai trong requirements.txt."""
    import re
    import subprocess
    import sys as _sys
    import time
    from asa_autopilot import stats

    def rel(a: float, b: float) -> float:
        if a == b:
            return 0.0
        return abs(a - b) / max(abs(b), 1e-300)

    worst, where = 0.0, ""
    for c, z, lo_ref, hi_ref in _GARWOOD_SCIPY_REF:
        lo, hi = stats._poisson_ci(c, z)
        for got, ref in ((lo, lo_ref), (hi, hi_ref)):
            r = rel(got, ref)
            if r > worst:
                worst, where = r, f"count={c} z={z} got={got!r} ref={ref!r}"
    h.check("MAC-REAL-1 stats: Garwood thuần Python khớp bảng chuẩn scipy (≤ 1e-11 tương đối)", worst <= 1e-11,
            f"lệch {worst:.3g} ở {where}")
    inf, nan = math.inf, math.nan
    h.check("MAC-REAL-1 stats: biên như scipy (z=+∞ → (0, ∞); z=−∞ → (∞, 0); count NaN → như 0; z NaN → NaN)",
            stats._poisson_ci(5, inf) == (0.0, inf) and stats._poisson_ci(5, -inf) == (inf, 0.0)
            and stats._poisson_ci(nan, 1.28) == stats._poisson_ci(0, 1.28)
            and all(math.isnan(v) for v in stats._poisson_ci(5, nan)))
    t0 = time.perf_counter()
    big = stats._poisson_ci(1e9, 1.28)
    huge = stats._poisson_ci(1e300, 1.28)
    dt = time.perf_counter() - t0
    h.check("MAC-REAL-1 stats: k rất lớn (1e9, 1e300) không treo, khớp scipy",
            dt < 2.0 and rel(big[0], 999959523.0587559) < 1e-11 and rel(big[1], 1000040478.3668643) < 1e-11
            and rel(huge[0], 1e300) < 1e-9 and rel(huge[1], 1e300) < 1e-9, f"{big} {huge} {dt:.2f}s")
    ok_mono = all(stats._poisson_ci(k, 1.28)[0] < k < stats._poisson_ci(k, 1.28)[1]
                  and stats._poisson_ci(k, 1.96)[0] < stats._poisson_ci(k, 1.28)[0]
                  and stats._poisson_ci(k, 1.96)[1] > stats._poisson_ci(k, 1.28)[1]
                  for k in (0.5, 1, 3, 10, 150, 199.5, 200, 200.5, 5000))
    h.check("MAC-REAL-1 stats: lo < k < hi và z lớn → CI rộng hơn (cả hai phía ngưỡng cầu phương 200)", ok_mono)

    mods = {m.split(".")[0] for m, _o, _l in _ast_imports(Path(stats.__file__))}
    h.check("MAC-REAL-1 stats.py chỉ import thư viện chuẩn (không scipy/numpy/pandas)",
            bool(mods) and mods <= set(getattr(_sys, "stdlib_module_names", ())) | {"__future__"}, str(sorted(mods)))

    scripts = Path(stats.__file__).resolve().parents[1]
    code = ("import sys; sys.modules['scipy'] = None; sys.path.insert(0, sys.argv[1]); "
            "from asa_autopilot import stats, allocate, quality, feasible, diagnose, policy, run; "
            "print(repr(stats.cpi_ci(100.0, 50)))")
    env = dict(__import__("os").environ, PYTHONIOENCODING="utf-8", AUTOPILOT_NL_NO_CLAUDE="1")
    try:
        p = subprocess.run([_sys.executable, "-c", code, str(scripts)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180, env=env, cwd=str(tmp))
        out = (p.stdout or "").strip().splitlines()
        exp = repr(stats.cpi_ci(100.0, 50))
        ok = p.returncode == 0 and bool(out) and out[-1] == exp
        detail = f"rc={p.returncode} out={out[-1:] if out else ''} exp={exp} err={(p.stderr or '')[-400:]}"
    except Exception as e:  # noqa: BLE001
        ok, detail = False, f"{type(e).__name__}: {e}"
    h.check("MAC-REAL-1: CHẶN scipy (máy Mac mới chỉ có requirements) — engine ASA vẫn nạp (run/allocate/quality/"
            "feasible/diagnose/policy) và cpi_ci ra đúng số", ok, detail)

    # (3) mọi import bên thứ ba KHÔNG tuỳ chọn trên đường chạy ASA đều khai trong requirements.txt
    req = scripts.parent / "requirements.txt"
    declared = set()
    for line in req.read_text(encoding="utf-8").splitlines():
        s = line.split("#", 1)[0].strip()
        if s and not s.startswith("-"):
            declared.add(re.split(r"[<>=!~;\[\s]", s, maxsplit=1)[0].lower().replace("_", "-"))
    canary = tmp / "canary_imports.py"
    canary.write_text("from scipy import stats as _st\ntry:\n    import khong_co_goi_nay\nexcept ImportError:\n"
                      "    pass\nimport pandas\n\ndef f():\n    import jwt\n    import sklearn\n", encoding="utf-8")
    cb = _undeclared_imports([canary], scripts, declared)
    h.check("MAC-REAL-1 dò phụ thuộc: bắt được scipy/sklearn chưa khai (kể cả import trễ), bỏ qua import tuỳ chọn "
            "và gói đã khai", set(cb) == {"scipy", "sklearn"}, str(cb))
    run_src = (scripts / "asa_autopilot" / "run.py").read_text(encoding="utf-8")
    spawned = sorted({n for n in re.findall(r"\b([a-z][a-z0-9_]*\.py)\b", run_src) if (scripts / n).is_file()})
    entries = [f for f in sorted((scripts / "asa_autopilot").rglob("*.py")) if "_selftests" not in f.parts]
    entries += [scripts / n for n in spawned] + [scripts / "asa_update.py", scripts / "asa_write_guard.py"]
    launch = scripts / "autopilot_core" / "launch.py"
    if launch.is_file():
        entries.append(launch)
    bad = _undeclared_imports(entries, scripts, declared)
    h.check("MAC-REAL-1: mọi import bên thứ ba trên đường chạy ASA (engine + writer + script kéo số run.py gọi) đều "
            "khai trong requirements.txt", not bad and {"asa_pull.py", "asa_update.py"} <= set(spawned),
            json.dumps({k: sorted(v)[:3] for k, v in bad.items()}, ensure_ascii=False) + f" spawned={spawned}")


# ----------------------------------------------------------------------------------------------- config
def _t_config(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config
    ctl = fakes.sample_control()
    h.check("A3 múi giờ org: bằng chứng khớp → đã đối chiếu", config.org_timezone_verified(ctl)[0])
    bad = dict(ctl)
    bad.pop("org_timezone_evidence")
    h.check("A3 thiếu bằng chứng /acls → chưa đối chiếu", not config.org_timezone_verified(bad)[0])
    bad = dict(ctl, org_timezone_evidence=dict(ctl["org_timezone_evidence"], timezone="Etc/GMT+5"))
    h.check("A3 bằng chứng lệch org_timezone → chưa đối chiếu", not config.org_timezone_verified(bad)[0])
    bad = dict(ctl, org_timezone_evidence=dict(ctl["org_timezone_evidence"], checked_at=""))
    h.check("A3 thiếu ngày đối chiếu → chưa đối chiếu", not config.org_timezone_verified(bad)[0])
    with fakes.fake_root(tmp / "cfg_tz") as fr:
        from asa_autopilot.core import activation as A
        from asa_autopilot.core import ledger as LG
        b0 = config.load_bundle(CODE, now=NOW)
        st = SimpleNamespace(activations=[{"hashes": b0.hashes, "ts": NOW.isoformat()}], killed=False, kill_reason="",
                             memory={})
        orig = A.is_activated
        try:
            A.is_activated = lambda *_a, **_k: True          # giả lập đã KICHHOAT đúng 4 mã băm
            live = config.load_bundle(CODE, now=NOW, ledger_state=st)
            c2 = fakes.sample_control()
            c2.pop("org_timezone_evidence")
            fr.write_json(fr.control_path(), c2)
            shadow = config.load_bundle(CODE, now=NOW, ledger_state=st)
        finally:
            A.is_activated = orig
        h.check("A3 đã kích hoạt + múi giờ đã đối chiếu → LIVE; thiếu bằng chứng → SHADOW (không ghi)",
                live.mode == M.Mode.LIVE and live.timezone_verified and shadow.mode == M.Mode.SHADOW
                and not shadow.timezone_verified, f"{live.mode} {shadow.mode}")
        del LG
    with fakes.fake_root(tmp / "cfg") as fr:
        pol = fr.load_policy()
        merged = config.load_policy(CODE)
        h.check("config: không có khối sản phẩm → policy = _default + global",
                merged["budget"] == pol["_default"]["budget"] and merged["global"] == pol["global"])
        pol2 = json.loads(json.dumps(pol))
        pol2[CODE] = {"budget": {"auto_ceiling_pct": 1.10}, "rules": {"R5_scale": {"bid_step": 0.05}},
                      "cooldown_days": {"bid": 10}}
        fr.write_policy(pol2)
        m2 = config.load_policy(CODE)
        h.check("config: khối siết được nhận và gộp sâu", m2["budget"]["auto_ceiling_pct"] == 1.10
                and m2["rules"]["R5_scale"]["bid_step"] == 0.05 and m2["cooldown_days"]["bid"] == 10
                and m2["budget"]["leader_ceiling_pct"] == pol["_default"]["budget"]["leader_ceiling_pct"])
        for label, blk in (("trần tự vượt nới 1,30", {"budget": {"auto_ceiling_pct": 1.30}}),
                           ("bước bid nới 0,20", {"rules": {"R5_scale": {"bid_step": 0.20}}}),
                           ("cooldown ngắn hơn", {"cooldown_days": {"bid": 3}}),
                           ("khoá lạ", {"budget": {"new_knob": 1}}),
                           ("dải tuning rộng hơn", {"tuning": {"rules.R5_scale.bid_step": [0.05, 0.30]}})):
            pol3 = json.loads(json.dumps(pol))
            pol3[CODE] = blk
            fr.write_policy(pol3)
            h.raises(f"config: validator từ chối khối nới — {label}", M.ConfigError, config.load_policy, CODE)
        fr.write_policy(pol)
        t = config.load_policy(CODE, tuned={"rules.R5_scale.bid_step": 0.5, "rules.R6_squeeze.every_days": 3,
                                            "budget.auto_ceiling_pct": 1.5})
        h.check("config: tham số tự chỉnh kẹp trong dải tuning, khoá ngoài dải bị bỏ",
                t["rules"]["R5_scale"]["bid_step"] == 0.15 and t["rules"]["R6_squeeze"]["every_days"] == 7
                and t["budget"]["auto_ceiling_pct"] == pol["_default"]["budget"]["auto_ceiling_pct"])

        b = config.load_bundle(CODE, now=NOW)
        h.check("config: bundle định danh qua registry, SHADOW khi chưa có sổ",
                b.mode == M.Mode.SHADOW and b.org_id == fakes.FAKE_ORG and b.adam_id == fakes.FAKE_ADAM
                and b.budget_month == 3000.0 and set(b.hashes) == {"control", "policy", "engine", "approvers"})
        act = SimpleNamespace(activations=[{"seq": 1, "hashes": dict(b.hashes)}], kills=[], killed=False,
                              kill_reason="", memory={}, approvals={}, actions={})
        h.check("config: 4 mã băm khớp ACTIVATE → LIVE", config.load_bundle(CODE, now=NOW, ledger_state=act).mode
                == M.Mode.LIVE)
        ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
        ctl["notes"] = "đổi control"
        fr.write_control(ctl)
        h.check("config: đổi control → mã băm đổi → về SHADOW",
                config.load_bundle(CODE, now=NOW, ledger_state=act).mode == M.Mode.SHADOW)
        from asa_autopilot import paths
        kf = paths.kill_file(CODE)
        kf.parent.mkdir(parents=True, exist_ok=True)
        kf.write_text("dừng thử", encoding="utf-8")
        h.check("config: file dừng khẩn → OFF", config.load_bundle(CODE, now=NOW).mode == M.Mode.OFF)
        kf.unlink()
        ep = [p.name for p in config.engine_paths()]
        h.check("config: engine_paths gồm gói + writer + hook, bỏ fakes/fake_*/selftest con",
                "config.py" in ep and "asa_update.py" in ep and "asa_write_guard.py" in ep
                and "fakes.py" not in ep and "fake_data.py" not in ep and not any(n.startswith("selftest_") for n in ep))

        good = json.loads(fr.control_path().read_text(encoding="utf-8"))
        for label, sua in (("kpi_cpi = 0", lambda c: c.__setitem__("kpi_cpi", 0)),
                              ("currency EUR", lambda c: c.__setitem__("currency", "EUR")),
                              ("product sai", lambda c: c.__setitem__("product", SIB)),
                              ("budget_month âm", lambda c: c.__setitem__("budget_month", {"default": -1})),
                              ("thiếu org_timezone", lambda c: c.pop("org_timezone"))):
            c = json.loads(json.dumps(good))
            sua(c)
            fr.write_control(c)
            h.raises(f"config: control sai ({label}) → ConfigError", M.ConfigError, config.load_control, CODE)
        fr.write_control(good)
        fr.control_path().unlink()
        h.raises("config: thiếu control file → ConfigError", M.ConfigError, config.load_bundle, CODE, now=NOW)
        fr.write_control(good)
        pj = json.loads((fr.root / "config" / "projects.json").read_text(encoding="utf-8"))
        pj["projects"][CODE]["asa_autopilot"] = False
        fr.write_json(fr.root / "config" / "projects.json", pj)
        _clear()
        h.raises("config: projects.asa_autopilot không bật → ConfigError", M.ConfigError, config.load_bundle, CODE,
                 now=NOW)
        h.raises("config: sản phẩm chưa khai → ConfigError", M.ConfigError, config.load_bundle, "QQ", now=NOW)
        good_b = dict(good, budget_month={"2026-07": 4000, "default": 3000})
        pj["projects"][CODE]["asa_autopilot"] = True
        fr.write_json(fr.root / "config" / "projects.json", pj)
        fr.write_control(good_b)
        _clear()
        h.check("config: ngân sách theo tháng (YYYY-MM thắng default)",
                config.load_bundle(CODE, now=datetime(2026, 7, 3, tzinfo=UTC)).budget_month == 4000.0
                and config.load_bundle(CODE, now=NOW).budget_month == 3000.0)


# ----------------------------------------------------------------------------------------------- account_state + snapshot
def _t_account(h: Harness, tmp: Path) -> None:
    from asa_autopilot import account_state
    with fakes.fake_root(tmp / "acct") as fr:
        fake_data.make_scenario(fr, as_of=AS_OF)
        sib = account_state.sibling_keywords(fakes.FAKE_ORG, CODE)
        h.check("account_state: sibling_keywords thấy app YY cùng org, không thấy chính ZZ",
                set(sib["app_code"]) == {SIB} and "learn xx" in set(sib["keyword"]))
        h.check("account_state: org khác → rỗng", len(account_state.sibling_keywords("999999", CODE)) == 0)
        from asa_autopilot import paths
        snap = paths.snapshot_path(SIB, AS_OF + timedelta(days=2))
        snap.unlink()
        sib2 = account_state.sibling_keywords(fakes.FAKE_ORG, CODE)
        h.check("account_state: thiếu snapshot YY → lùi về asa_pf_bids có mã YY (chỉ ACTIVE)",
                set(sib2["keyword"]) == {"learn xx", "yyapp"} and set(sib2["app_code"]) == {SIB})
        h.check("account_state: org_write_count = 0 khi chưa có sổ",
                account_state.org_write_count(fakes.FAKE_ORG, AS_OF, "UTC", now=NOW) == 0)


def _t_snapshot_script(h: Harness) -> None:
    import asa_settings_snapshot as S
    camps = [{"id": 1, "name": "M1_ZZ_Brand", "adamId": fakes.FAKE_ADAM, "status": "ENABLED",
              "dailyBudgetAmount": {"amount": "9", "currency": "USD"}, "countriesOrRegions": ["M1"]},
             {"id": 2, "name": "M1_YY_Brand", "adamId": fakes.FAKE_SIBLING_ADAM, "status": "ENABLED",
              "dailyBudgetAmount": {"amount": "9", "currency": "USD"}}]
    rows = S.rows_from_payloads(camps, {"1": [{"id": 11, "status": "ENABLED"}], "2": [{"id": 21}]},
                                {("1", "11"): [{"id": 111, "text": "zzapp", "matchType": "EXACT", "status": "ACTIVE",
                                                "bidAmount": {"amount": "1", "currency": "USD"}}]}, {}, {},
                                adam_id=fakes.FAKE_ADAM, taxonomy=[["Brand", "brand"]])
    h.check("snapshot: payload GET → dòng CSV, lọc camp app khác",
            {r["campaign_id"] for r in rows} == {"1"} and {r["level"] for r in rows} == {"campaign", "adgroup", "keyword"}
            and next(r for r in rows if r["level"] == "campaign")["ctype"] == "BRAND")


def _t_cpp_audience(h: Harness, tmp: Path) -> None:
    """A6 — facts nạp CPP (danh sách Apple Ads ∩ manifest App Store Connect → thị trường theo locale) + đối tượng."""
    import pandas as pd
    from asa_autopilot import facts as F, paths
    h.check("locale: zh-TW ↔ zh-Hant, en ↔ en-US, ja ≠ ko, zh-CN ≠ zh-Hant",
            F.locale_matches("zh-TW", "zh-Hant") and F.locale_matches("en", "en-US")
            and not F.locale_matches("ja", "ko") and not F.locale_matches("zh-CN", "zh-Hant"))
    with fakes.fake_root(tmp / "cpp_root"):
        day = AS_OF
        pp = paths.product_pages_path(CODE, day)
        pp.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([{"cpp_id": "pp-a", "name": "A", "state": "VISIBLE", "adam_id": fakes.FAKE_ADAM},
                      {"cpp_id": "pp-b", "name": "B", "state": "HIDDEN", "adam_id": fakes.FAKE_ADAM},
                      {"cpp_id": "pp-c", "name": "C", "state": "VISIBLE", "adam_id": fakes.FAKE_ADAM}],
                     columns=F.PRODUCT_PAGE_COLUMNS).to_csv(pp, index=False)
        mf = paths.asc_cpp_manifest(CODE)
        mf.parent.mkdir(parents=True, exist_ok=True)
        mf.write_text(json.dumps({"appId": fakes.FAKE_ADAM, "pages": [
            {"id": "pp-a", "name": "A", "versions": [{"state": "APPROVED"}], "locales": ["en-US", "zh-Hant"]},
            {"id": "pp-b", "name": "B", "versions": [{"state": "APPROVED"}], "locales": ["en-US"]},
            {"id": "pp-c", "name": "C", "versions": [{"state": "APPROVED"}], "locales": []}]}), encoding="utf-8")
        cpp = F.load_cpp(CODE, fakes.FAKE_ADAM, max_day=day, markets={"M1": "en", "M2": "zh-TW", "M3": "ja"})
        h.check("A6 facts.cpp: CPP VISIBLE có locale riêng → đúng thị trường; locale gốc en-US (mọi CPP đều có) không "
                "gán M1; HIDDEN / không locale bị loại",
                sorted(zip(cpp["cpp_id"], cpp["market"])) == [("pp-a", "M2")], str(cpp.to_dict("records")))
        pp.unlink()
        cpp2 = F.load_cpp(CODE, fakes.FAKE_ADAM, max_day=day, markets={"M1": "en", "M2": "zh-TW"})
        h.check("A6 facts.cpp: thiếu danh sách Apple Ads → lùi về manifest App Store Connect (bản đã duyệt)",
                set(cpp2["cpp_id"]) == {"pp-a"} and set(cpp2["source"]) == {"asc"}, str(cpp2.to_dict("records")))
        # R2: mọi CPP mang locale gốc en-US (tình huống thật) → locale gốc không phải tín hiệu thị trường; chỉ tên CPP
        # (mã thị trường đứng riêng) hoặc locale riêng chỉ rõ MỘT thị trường mới gán
        mf.write_text(json.dumps({"appId": fakes.FAKE_ADAM, "pages": [
            {"id": "r2-1", "name": "M2 Tính năng học", "versions": [{"state": "APPROVED"}], "locales": ["en-US", "vi"]},
            {"id": "r2-2", "name": "CPP M3 Dịch - Ngôn ngữ EN", "versions": [{"state": "APPROVED"}], "locales": ["en-US"]},
            {"id": "r2-3", "name": "Claude test", "versions": [{"state": "APPROVED"}], "locales": ["en-US"]},
            {"id": "r2-4", "name": "Học chữ - bản riêng", "versions": [{"state": "APPROVED"}],
             "locales": ["en-US", "ja"]},
            {"id": "r2-5", "name": "UK page", "versions": [{"state": "APPROVED"}], "locales": ["en-US", "en-M4"]},
            {"id": "r2-6", "name": "Pháp", "versions": [{"state": "APPROVED"}], "locales": ["en-US", "fr"]}]}),
            encoding="utf-8")
        mk = {"M1": "en", "M2": "vi", "M3": "ja", "M4": "en", "M5": "fr", "M6": "fr"}
        cpp3 = F.load_cpp(CODE, fakes.FAKE_ADAM, max_day=day, markets=mk)
        got = sorted(zip(cpp3["cpp_id"], cpp3["market"], cpp3["signal"]))
        h.check("R2 facts.cpp: locale gốc en-US dùng chung KHÔNG gán CPP vào thị trường tiếng Anh M1",
                "M1" not in set(cpp3["market"]), str(got))
        h.check("R2 facts.cpp: tên ghi mã thị trường (M2/M3) → đúng thị trường đó, kể cả CPP chỉ có locale gốc",
                ("r2-1", "M2", "name") in got and ("r2-2", "M3", "name") in got
                and not any(c == "r2-1" and m != "M2" for c, m, _ in got), str(got))
        h.check("R2 facts.cpp: locale riêng chỉ rõ một thị trường (ja → M3; en-M4 → đúng vùng M4) → gán theo locale",
                ("r2-4", "M3", "locale") in got and ("r2-5", "M4", "locale") in got
                and not any(c == "r2-5" and m == "M1" for c, m, _ in got), str(got))
        h.check("R2 facts.cpp: không tín hiệu (chỉ locale gốc) hoặc locale nhiều thị trường dùng chung (fr → M5, M6) "
                "→ không vào thị trường nào",
                not any(c in ("r2-3", "r2-6") for c, _, _ in got), str(got))
        h.check("R2 facts.cpp: mẫu tên đọc từ policy (structure.cpp.name_market_regex) — mẫu không khớp → chỉ còn locale",
                set(F.load_cpp(CODE, fakes.FAKE_ADAM, max_day=day, markets=mk, name_regex=r"\bNEVER\b")["cpp_id"])
                == {"r2-1", "r2-4", "r2-5"})
    ents = {M.EntityRef(M.EntityKind.ADGROUP, "1", "11").key(): M.EntityState(
        ref=M.EntityRef(M.EntityKind.ADGROUP, "1", "11"), market="M1", ctype=M.CampaignType.GENERIC)}
    snap = pd.DataFrame([{"level": "adgroup", "campaign_id": "1", "adgroup_id": "11",
                          "targeting": json.dumps({"appDownloader": {"include": [fakes.FAKE_ADAM]},
                                                   "deviceClass": {"include": ["IPHONE"]}})},
                         {"level": "adgroup", "campaign_id": "1", "adgroup_id": "12",
                          "targeting": json.dumps({"appDownloaders": {"included": [], "excluded": []}})}])
    aud = F.audience_from_snapshot(ents, snap)
    r11 = aud[aud["adgroup_id"] == "11"].iloc[0]
    r12 = aud[aud["adgroup_id"] == "12"].iloc[0]
    h.check("A6 facts.audience: v1 include / v5 included đều đọc; split khi có include/exclude",
            bool(r11["split"]) and r11["app_downloader_include"] == fakes.FAKE_ADAM and r11["market"] == "M1"
            and r11["device"] == "IPHONE" and not bool(r12["split"]))


def _t_money_fixes(h: Harness, tmp: Path) -> None:
    """Khoá lỗi phản biện 07/11: dự phóng tháng bảo thủ (ngân sách vừa tăng, lệnh tăng chưa phản ánh, dữ liệu trễ),
    quỹ thử nghiệm giữ chỗ, cổng định nghĩa install / search term, khử trùng file cùng ngày cuối, đối soát khi
    bot_user_ids rỗng."""
    import pandas as pd
    from asa_autopilot import facts as F, reconcile as RC

    def fn(fr, sc, b, f):
        base = _alloc(f, b)
        camp = next(es for es in f.entities.values() if es.ref.kind == M.EntityKind.CAMPAIGN
                    and es.status == "ENABLED" and es.daily_budget)
        cid = camp.ref.campaign_id
        yday = datetime.combine(NOW.date() - timedelta(days=1), datetime.min.time(), tzinfo=UTC) + timedelta(hours=3)
        old_bud = camp.daily_budget
        camp.daily_budget = float(old_bud) * 20
        a_no = _alloc(f, b)
        raise_ls = SimpleNamespace(approvals={}, actions={"AS-ZZ-R": {
            "action_id": "AS-ZZ-R", "rule_id": "R5_SCALE", "entity_key": f"C:{cid}",
            "entity": {"kind": "CAMPAIGN", "campaign_id": cid}, "field": "daily_budget", "op": "SET",
            "before": old_bud, "after": camp.daily_budget, "direction": "UP", "state": "EXECUTED",
            "executed_at": yday.isoformat(), "month_spend_delta": 1.0}})
        a_raise = _alloc(f, b, raise_ls)
        h.check("allocate: ngân sách camp vừa tăng (máy, 1 ngày trước) → dự phóng dùng ngân sách ngày mới",
                a_raise.projection_month > a_no.projection_month + 0.5 * (camp.daily_budget - old_bud),
                f"{a_no.projection_month:.2f} → {a_raise.projection_month:.2f}")
        pause_ls = SimpleNamespace(approvals={}, actions={"AS-ZZ-P": dict(
            raise_ls.actions["AS-ZZ-R"], action_id="AS-ZZ-P", field="status", before="ENABLED", after="PAUSED",
            direction="DOWN")})
        h.check("allocate: camp vừa TẠM DỪNG / giảm ngân sách không bị coi là 'vừa tăng' (dự phóng không phình)",
                abs(_alloc(f, b, pause_ls).projection_month - a_no.projection_month) < 0.01)
        camp.daily_budget = old_bud
        kid = sc["keyword_keys"][sc["keywords"]["scale"]]
        up = {"action_id": "AS-ZZ-U", "rule_id": "R5_SCALE", "entity_key": kid,
              "entity": {"kind": "KEYWORD"}, "field": "bid", "op": "SET", "before": 1.0, "after": 1.1,
              "direction": "UP", "state": "EXECUTED", "executed_at": yday.isoformat(), "month_spend_delta": 100.0}
        a_up = _alloc(f, b, SimpleNamespace(approvals={}, actions={"AS-ZZ-U": dict(up)}))
        h.check("allocate: lệnh TĂNG đã áp mà dữ liệu chưa phản ánh → cộng Δ vào dự phóng (+100)",
                abs(a_up.projection_month - base.projection_month - 100.0) < 0.01,
                f"{base.projection_month:.2f} → {a_up.projection_month:.2f}")
        rb = dict(up, state="ROLLED_BACK", rolled_back_by="AS-ZZ-V")
        a_rb = _alloc(f, b, SimpleNamespace(approvals={}, actions={"AS-ZZ-U": rb}))
        h.check("allocate: lệnh tăng đã HOÀN không cộng vào dự phóng",
                abs(a_rb.projection_month - base.projection_month) < 0.01)
        exp = {"action_id": "AS-ZZ-E", "rule_id": "S1_HARVEST", "entity_key": "C:9/A:9/K:t=new|EXACT",
               "entity": {"kind": "KEYWORD"}, "is_experiment": True, "experiment_cost_cap": 250.0,
               "executed_at": yday.isoformat(), "state": "EXECUTED", "direction": "UP"}
        a_e = _alloc(f, b, SimpleNamespace(approvals={}, actions={"AS-ZZ-E": dict(exp)}))
        h.check("allocate: thứ mới còn sống chưa chấm → quỹ thử nghiệm giữ chỗ trọn trần tiêu (250)",
                a_e.experiment_spend_mtd >= 250.0 - 1e-6, str(a_e.experiment_spend_mtd))
        a_k = _alloc(f, b, SimpleNamespace(approvals={}, actions={"AS-ZZ-E": dict(
            exp, watch={"verdict": "KEEP"}, state="VERIFIED")}))
        h.check("allocate: thứ mới đã có phán quyết watch → chỉ tính chi thật", a_k.experiment_spend_mtd < 250.0,
                str(a_k.experiment_spend_mtd))
        d = f.daily
        last = d[d["level"] == "campaign"]["date"].max()
        last_sp = float(d[(d["level"] == "campaign") & (d["date"] == last)]["spend"].sum())
        f.daily = d[d["date"] < last]
        a_lag = _alloc(f, b)
        f.daily = d
        h.check("allocate: dữ liệu trễ thêm 1 ngày → ngày thiếu dự phóng theo nhịp (không tụt cả một ngày chi)",
                abs(a_lag.projection_month - base.projection_month) < 0.5 * last_sp,
                f"{base.projection_month:.2f} vs {a_lag.projection_month:.2f} (chi ngày cuối {last_sp:.2f})")
        h.check("facts: cổng install_metric đạt khi control chốt 'installs'", f.integrity["install_metric"]["ok"])
        h.check("facts: cổng search term có mặt (riêng, không vào _ok)", "searchterms" in f.integrity
                and f.integrity["searchterms"].get("advisory") is True)
    _with(tmp, "money_fixes", fn)

    def no_metric(fr, sc, b, f):
        h.check("facts: control chưa chốt install_metric → cổng trượt, _ok False (chỉ phanh/giảm)",
                not f.integrity["install_metric"]["ok"] and not f.integrity_ok)
    base = tmp / "no_metric"
    with fakes.fake_root(base, control={k: v for k, v in fakes.sample_control().items() if k != "install_metric"}) as fr:
        sc, b, f = _load(fr)
        no_metric(fr, sc, b, f)

    # khử trùng: hai file CÙNG ngày cuối — bản kéo giữa ngày (chi nhỏ hơn) không được thắng chỉ vì tên file xếp sau
    df = pd.DataFrame([
        {"date": "2026-10-05", "campaignId": "1", "spend": "110.06", "__end": "2026-10-05",
         "__file": "asa_campaign_daily_usd_ZZ_2025-06-01_2026-10-05.csv"},
        {"date": "2026-10-05", "campaignId": "1", "spend": "43.28", "__end": "2026-10-05",
         "__file": "asa_campaign_daily_usd_ZZ_2026-09-28_2026-10-05.csv"}])
    kept = F._dedupe(df, ["date", "campaignId"])
    h.check("facts: hai file cùng ngày cuối → giữ dòng chi lớn hơn (bản đủ ngày), không theo tên file",
            len(kept) == 1 and str(kept.iloc[0]["spend"]) == "110.06", kept.to_dict("records").__repr__())

    # đối soát khi bot_user_ids rỗng: thay đổi của chính máy (khớp sổ) không thành 'người sửa' / 'sổ không có trên Apple'
    t_ex = datetime(2026, 6, 20, 3, 0, tzinfo=UTC)
    act = {"action_id": "AS-ZZ-B", "rule_id": "R3_REPAIR", "entity_key": "C:1/A:2/K:3",
           "entity": {"kind": "KEYWORD", "campaign_id": "1", "adgroup_id": "2", "keyword_id": "3"}, "field": "bid",
           "op": "SET", "before": 1.0, "after": 0.9, "direction": "DOWN", "state": "EXECUTED",
           "executed_at": t_ex.isoformat(), "history": [{"event": "EXECUTED", "ts": t_ex.isoformat()}]}
    ls = SimpleNamespace(actions={"AS-ZZ-B": act}, human_edits=[])
    ch = pd.DataFrame([
        {"ts": t_ex + timedelta(minutes=1), "date": t_ex.date(), "entity_type": "Keyword", "entity_key": "C:1/A:2/K:3",
         "campaign_id": "1", "adgroup_id": "2", "entity_id": "3", "field": "bid", "field_raw": "bidAmount.amount",
         "old_value": "1.0", "new_value": "0.9", "user_type": "CUSTOMER", "modified_by": "999", "is_bot": False},
        {"ts": t_ex + timedelta(hours=30), "date": (t_ex + timedelta(hours=30)).date(), "entity_type": "Keyword",
         "entity_key": "C:1/A:2/K:3", "campaign_id": "1", "adgroup_id": "2", "entity_id": "3", "field": "bid",
         "field_raw": "bidAmount.amount", "old_value": "0.9", "new_value": "1.4", "user_type": "CUSTOMER",
         "modified_by": "999", "is_bot": False}])
    res = RC.reconcile(SimpleNamespace(changes=ch, coverage={}), ls, SimpleNamespace(timezone="UTC"))
    h.check("reconcile: bot_user_ids rỗng — dòng khớp lệnh máy không thành lệch/người sửa; người sửa thật vẫn bắt",
            res["ok"] and not res["ledger_without_apple"] and len(res["human_edits"]) == 1
            and str(res["human_edits"][0]["new"]) == "1.4", json.dumps(res, ensure_ascii=False, default=str)[:400])


def _t_quality_week(h: Harness, tmp: Path) -> None:
    """Chất lượng chấm 1 lần/tuần: lịch tuần cohort, cổng 'quality_week' của lượt hằng ngày, trạng thái tuần dùng nguyên
    cho các ngày sau, chỉ siết lịch ở khối sản phẩm."""
    from asa_autopilot import config, quality as Q
    sched = dict(Q.DEFAULT_SCHEDULE)
    thu, wed, mon_next = date(2026, 11, 5), date(2026, 11, 4), date(2026, 11, 9)
    h.check("lịch tuần: T5 chấm tuần cohort T2–CN vừa xong; T4 vẫn là tuần trước đó",
            Q.scoring_week(thu, sched) == date(2026, 10, 26) and Q.scoring_week(wed, sched) == date(2026, 10, 19))
    h.check("lịch tuần: tuần đáng lẽ đã có = tuần có CN+4 ≤ hôm nay (T5 trở đi là tuần vừa xong)",
            Q.due_week(thu, sched) == date(2026, 10, 26) and Q.due_week(wed, sched) == date(2026, 10, 19)
            and Q.due_week(mon_next, sched) == date(2026, 10, 26))
    h.check("lịch tuần: mã tuần ISO + cửa sổ kéo productPerf = T2 tuần nền đầu → CN+3",
            Q.week_id(date(2026, 10, 26)) == "2026-W44"
            and Q.pull_window(date(2026, 10, 26), sched, 8) == (date(2026, 8, 31), date(2026, 11, 4)))
    h.raises("lịch tuần: khai sai (weekday 7) → ConfigError", M.ConfigError, Q.schedule,
             {"quality": {"schedule": {"weekday": 7}}})
    with fakes.fake_root(tmp / "qcfg") as fr:
        pol = fr.load_policy()
        h.check("lịch tuần: policy mặc định T5 (3) 13:35, chín CN+3, đến hạn CN+5 (lượt 10:05 thứ Năm không trượt trước job 13:35)",
                Q.schedule(config.load_policy(CODE)) == {"weekday": 3, "time_local": "13:35", "cohort_mature_days": 3,
                                                          "gate_due_days": 5})
        for label, blk, ok in (("siết hạn cổng 3 ngày", {"gate_due_days": 3}, True),
                               ("nới hạn cổng 6 ngày", {"gate_due_days": 6}, False),
                               ("đổi thứ chạy", {"weekday": 4}, False)):
            pol2 = json.loads(json.dumps(pol))
            pol2[CODE] = {"quality": {"schedule": blk}}
            fr.write_policy(pol2)
            if ok:
                h.check(f"lịch tuần: khối sản phẩm {label} → nhận", Q.schedule(config.load_policy(CODE))["gate_due_days"]
                        == 3)
            else:
                h.raises(f"lịch tuần: khối sản phẩm {label} → từ chối", M.ConfigError, config.load_policy, CODE)
        fr.write_policy(pol)

    def fn(fr, sc, b, f):
        mon = Q.scoring_week(NOW.date(), Q.schedule(b))
        qa = _qweek(f, b)
        rec = Q.week_record(CODE, qa, mon, b, now=NOW)
        q0 = Q.for_run(f, None, b, NOW.date())
        g0 = f.integrity.get(Q.GATE) or {}
        h.check("cổng quality_week: chưa có kết quả tuần trong sổ → trượt (_ok False, chỉ phanh/giảm)",
                q0 == {} and not g0.get("ok") and not f.integrity_ok, str(g0))
        q1 = Q.for_run(f, SimpleNamespace(quality_week=rec), b, NOW.date())
        h.check("cổng quality_week: có kết quả của tuần đáng lẽ đã có → qua", f.integrity_ok
                and q1["M1"]["state"] == M.QualityState.RED and q1["M1"]["week"] == rec["week"],
                str(f.integrity.get(Q.GATE)))
        old = Q.week_record(CODE, qa, mon - timedelta(days=7), b, now=NOW - timedelta(days=7))
        Q.for_run(f, SimpleNamespace(quality_week=old), b, NOW.date())
        h.check("cổng quality_week: kết quả cũ hơn tuần đáng lẽ đã có → trượt", not f.integrity_ok
                and not f.integrity[Q.GATE]["ok"], str(f.integrity.get(Q.GATE)))
        sun = mon + timedelta(days=6)
        days_ok = [sun + timedelta(days=k) for k in range(5, 12)]          # CN+5 … CN+11 (T6 → T5 tuần sau, hạn mặc định CN+5)
        same = []
        for d in days_ok:
            qd = Q.for_run(f, SimpleNamespace(quality_week=rec), b, d)
            same.append(f.integrity_ok and qd["M1"]["state"] == M.QualityState.RED
                        and qd["M2"]["state"] == q1["M2"]["state"] and qd["M1"]["week"] == rec["week"])
        h.check("trạng thái tuần dùng nguyên cho mọi ngày tới lần chấm sau (CN+5 … CN+11)", all(same), str(same))
        Q.for_run(f, SimpleNamespace(quality_week=rec), b, sun + timedelta(days=12))
        h.check("tới hạn tuần kế (CN+12) mà chưa chấm → cổng trượt", not f.integrity_ok)
        a = _alloc(f, b, None, quality=q1)
        h.check("allocate dùng trạng thái tuần: ĐỎ → không tự vượt (auto 1,00)", a.auto_ceiling_pct == 1.0, str(a.notes))
        a_none = _alloc(f, b, SimpleNamespace(approvals={}, actions={}, quality_week=None), quality={})
        h.check("allocate: thị trường có chi mà chưa có kết quả tuần → không tự vượt", a_none.auto_ceiling_pct == 1.0,
                str(a_none.notes))
        from asa_autopilot import allocate
        a_led = allocate.allocate(f, b, None, SimpleNamespace(approvals={}, actions={}, quality_week=rec), now=NOW)
        h.check("allocate không truyền quality → tự đọc tuần mới nhất trong sổ (không chấm lại)",
                a_led.auto_ceiling_pct == 1.0 and any("chất lượng" in n for n in a_led.notes), str(a_led.notes))
    _with(tmp, "q_week", fn, quality_drop_market="M1", quality_drop="red")


def _t_cpp_funnel_fixes(h: Harness, tmp: Path) -> None:
    """Khoá lỗi phản biện nhóm asa-cpp-funnel: mẫu tên CPP biên chữ Unicode; A7 funnel_check — khử trùng chung một
    luật với facts, ID chuẩn _sid, camp đổi nhãn, cửa sổ trống, SystemExit của bộ khử trùng; đọc lỗi = cổng 'funnel'
    trượt; 'funnel' không bị báo lần hai ở vòng DU_LIEU."""
    import csv
    import pandas as pd
    from asa_autopilot import facts as F, reconcile as RC, run as RUN

    # --- mẫu tên CPP: chữ hoa CÓ DẤU không cắt token (từ viết hoa có dấu không thành mã thị trường)
    mk = {"M1": "en", "M2": "vi"}
    h.check("cpp regex: 'CPP M1 M2Ử NGHIỆM' → chỉ M1 (M2 dính chữ hoa có dấu không phải token)",
            F.cpp_name_markets("CPP M1 M2Ử NGHIỆM", mk) == {"M1"}, str(F.cpp_name_markets("CPP M1 M2Ử NGHIỆM", mk)))
    h.check("cpp regex: '_' vẫn là dấu ngăn ('M2_Dịch', 'CPP M1_JLPT 2/2'), Đ/Ư dính sau mã thì không tính",
            F.cpp_name_markets("M2_Dịch", mk) == {"M2"} and F.cpp_name_markets("CPP M1_JLPT 2/2", mk) == {"M1"}
            and F.cpp_name_markets("XM1Đ M2Ư", mk) == set())
    # tên ở dạng NFD (gõ trên macOS): dấu là ký tự kết hợp, không phải chữ → "XẢ" thành "XA"+dấu nếu không quy NFC
    import unicodedata
    mk3 = {"M1": "en", "XA": "en"}
    nfd = unicodedata.normalize("NFD", "CPP M1 XẢ KHO")
    h.check("cpp regex: tên NFD 'CPP M1 XẢ KHO' → chỉ M1 (quy NFC trước khi khớp; cả mẫu ghi đè ở policy)",
            nfd != unicodedata.normalize("NFC", nfd) and F.cpp_name_markets(nfd, mk3) == {"M1"}
            and F.cpp_name_markets(nfd, mk3, r"(?<![^\W_])([A-Z][A-Z0-9])(?![^\W_])") == {"M1"},
            str(F.cpp_name_markets(nfd, mk3)))
    cfg = json.loads((fakes.REAL_ROOT / "config" / "asa_autopilot.json").read_text(encoding="utf-8"))
    pol = (cfg.get("_default") or {}).get("structure", {}).get("cpp", {}).get("name_market_regex")
    h.check("cpp regex: policy structure.cpp.name_market_regex = hằng mặc định của facts (biên Unicode)",
            pol == F.CPP_NAME_MARKET_REGEX and F.cpp_name_markets("CPP M1 M2Ử", mk, pol) == {"M1"}, str(pol))

    # --- funnel_check
    as_of = date(2026, 11, 5)

    def facts(camps, excluded=()):
        rows = [{"level": "campaign", "date": d or as_of, "campaign_id": cid, "market": mkt, "ctype": ct,
                 "spend": sp, "installs": ins} for cid, mkt, ct, sp, ins, d in camps]
        df = pd.DataFrame(rows, columns=["level", "date", "campaign_id", "market", "ctype", "spend", "installs"])
        return SimpleNamespace(as_of=as_of, daily=df, entities={}, product=CODE, adam_id=fakes.FAKE_ADAM,
                               integrity={"_ok": True, "adam": {"ok": True, "detail": "", "excluded": list(excluded)}})

    def fd(rows=None, boom=None):
        """asa_funnel_decomp giả: rows=None → đọc thật từng file CSV như bản thật (khử trùng trong file: dòng sau
        thắng, đếm res.dupe_rows); rows≠None → trả đúng các dòng đó (ngày None = as_of)."""
        def dedupe(files, res):
            if boom is not None:
                raise boom
            if rows is not None:
                return [{"date": (r[5] or as_of).isoformat(), "campaignId": r[0], "campaignName": "c" + r[0],
                         "market": r[1], "loai_campaign": r[2], "spend": str(r[3]), "installs": str(r[4]),
                         "adamId": fakes.FAKE_ADAM} for r in rows]
            out: dict = {}
            res.dupe_rows = 0
            for p in files:
                with open(p, encoding="utf-8-sig", newline="") as fh:
                    for raw in csv.DictReader(fh):
                        k = (raw["date"], raw["campaignId"])
                        res.dupe_rows += k in out
                        out[k] = raw
            return list(out.values())
        return SimpleNamespace(LoadResult=lambda **k: SimpleNamespace(**k), _dedupe_rows=dedupe,
                               to_float=lambda v: float(v or 0))

    orig = RC._funnel_module
    try:
        # khử trùng: hai bản kéo CÙNG ngày cuối — bản đủ (chi lớn) ghi trước, bản giữa ngày (chi nhỏ) ghi sau
        d = tmp / "funnel_tie"
        d.mkdir(parents=True, exist_ok=True)
        hdr = ["date", "campaignId", "campaignName", "adamId", "market", "loai_campaign", "installs", "spend"]
        fa = d / f"asa_campaign_daily_usd_{CODE}_2026-10-01_2026-11-05.csv"
        fb = d / f"asa_campaign_daily_usd_{CODE}_2026-11-05_2026-11-05.csv"
        for p, sp, ins in ((fa, "40.0", "9"), (fb, "15.0", "4")):
            with open(p, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(hdr)
                w.writerow(["2026-11-05", "1", "M1_Generic", fakes.FAKE_ADAM, "M1", "Generic", ins, sp])
        eng = F._dedupe(F._read_many([fa, fb]), ["date", "campaignId"])
        RC._funnel_module = lambda _c: fd()
        r = RC.funnel_check(facts([("1", "M1", "GENERIC", float(eng.iloc[0]["spend"]),
                                    float(eng.iloc[0]["installs"]), None)]), SimpleNamespace(product=CODE),
                            files=[fb, fa])
        h.check("funnel: hai bản kéo cùng ngày cuối → phía funnel chọn ĐÚNG dòng facts chọn (dedupe_rank chung) → khớp",
                str(eng.iloc[0]["spend"]) == "40.0" and r["ok"] is True and r["cells"][0]["decomp_spend"] == 40.0,
                str(r.get("cells")))
        h.check("funnel: dedupe_rank — ngày cuối → chi → tên file; chi rỗng thua chi có số",
                F.dedupe_rank("2026-11-05", "40", "a") > F.dedupe_rank("2026-11-05", "15", "b")
                and F.dedupe_rank("2026-11-05", "", "z") < F.dedupe_rank("2026-11-05", "0", "a")
                and F.dedupe_rank("2026-11-06", "1", "a") > F.dedupe_rank("2026-11-05", "99", "z"))

        # trùng khoá TRONG MỘT file (chi 40 rồi 15, và ngược lại): phía funnel chọn đúng dòng facts chọn (chi lớn)
        for tag, order in (("40→15", (("40.0", "9"), ("15.0", "4"))), ("15→40", (("15.0", "4"), ("40.0", "9")))):
            d1 = tmp / f"funnel_in_file_{tag.replace('→', '_')}"
            d1.mkdir(parents=True, exist_ok=True)
            f1 = d1 / f"asa_campaign_daily_usd_{CODE}_2026-10-01_2026-11-05.csv"
            with open(f1, "w", encoding="utf-8", newline="") as fh:
                w = csv.writer(fh)
                w.writerow(hdr)
                for sp, ins in order:
                    w.writerow(["2026-11-05", "1", "M1_Generic", fakes.FAKE_ADAM, "M1", "Generic", ins, sp])
            eng = F._dedupe(F._read_many([f1]), ["date", "campaignId"])
            RC._funnel_module = lambda _c: fd()
            r = RC.funnel_check(facts([("1", "M1", "GENERIC", float(eng.iloc[0]["spend"]),
                                        float(eng.iloc[0]["installs"]), None)]), SimpleNamespace(product=CODE),
                                files=[f1])
            h.check(f"funnel: trùng khoá trong MỘT file ({tag}) → cùng dòng facts chọn (chi 40) → khớp, không lệch giả",
                    str(eng.iloc[0]["spend"]) == "40.0" and r["ok"] is True and r["cells"][0]["decomp_spend"] == 40.0,
                    str(r.get("cells")) + str(r.get("error")))

        # ID chuẩn _sid: '123.0' trong file = '123' ở engine
        RC._funnel_module = lambda _c: fd([("123.0", "M1", "Generic", 50.0, 10.0, None)])
        r = RC.funnel_check(facts([("123", "M1", "GENERIC", 50.0, 10.0, None)]), SimpleNamespace(product=CODE),
                            files=[Path("khong-co.csv")])
        h.check("funnel: campaignId '123.0' (file) = '123' (engine) → khớp, không thành camp thiếu",
                r["ok"] is True and not r["unexplained"], str(r.get("unexplained")))

        # camp đổi nhãn trong cửa sổ: file Generic hôm trước, Brand hôm nay; engine dùng nhãn mới nhất cho mọi ngày
        d3 = as_of - timedelta(days=3)
        RC._funnel_module = lambda _c: fd([("1", "M1", "Generic", 30.0, 5.0, d3), ("1", "M1", "Brand", 20.0, 5.0, None)])
        r = RC.funnel_check(facts([("1", "M1", "BRAND", 30.0, 5.0, d3), ("1", "M1", "BRAND", 20.0, 5.0, None)]),
                            SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        h.check("funnel: camp đổi nhãn (cùng ID, khác ô theo ngày, tổng khớp) → khớp + 'explained' kèm lý do",
                r["ok"] is True and [x["campaign_id"] for x in r["explained"]] == ["1"]
                and r["explained"][0]["to_cell"] == "M1|BRAND" and "đổi nhãn" in r["explained"][0]["why"],
                str(r))
        r = RC.funnel_check(facts([("1", "M1", "BRAND", 30.0, 5.0, d3), ("1", "M1", "BRAND", 25.0, 5.0, None)]),
                            SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        h.check("funnel: đổi nhãn nhưng tổng camp KHÔNG khớp → vẫn LỆCH (không nuốt lệch thật)",
                r["ok"] is False and not r["explained"], str(r.get("mismatch_cells")))
        r = RC.funnel_check(facts([("1", "M1", "GENERIC", 30.0, 5.0, d3), ("1", "M1", "GENERIC", 20.0, 5.0, None)]),
                            SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        h.check("funnel: engine ở ô CŨ (không phải ô ngày mới nhất của file) → vẫn LỆCH",
                r["ok"] is False and not r["explained"], str(r.get("mismatch_cells")))

        # đổi nhãn lần đầu xuất hiện ở ngày TRỄ DỮ LIỆU (as_of+1, ngoài cửa sổ): facts lấy ô từ dòng mới nhất của mọi
        # file → engine ở ô mới cho cả cửa sổ; funnel phải dùng cùng ô mới nhất đó → khớp + 'explained'
        RC._funnel_module = lambda _c: fd([("1", "M1", "Generic", 30.0, 5.0, d3), ("1", "M1", "Generic", 20.0, 5.0, None),
                                           ("1", "M1", "Brand", 7.0, 1.0, as_of + timedelta(days=1))])
        fx = facts([("1", "M1", "BRAND", 30.0, 5.0, d3), ("1", "M1", "BRAND", 20.0, 5.0, None)])
        r = RC.funnel_check(fx, SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        run2 = SimpleNamespace(facts=fx, alerts=[], funnel=None)
        RUN.apply_funnel_check(run2, r)
        h.check("funnel: đổi nhãn ở ngày as_of+1 (ngoài cửa sổ) → khớp + 'explained', không DOI_SOAT_SO, cổng không trượt",
                r["ok"] is True and [x.get("to_cell") for x in r["explained"]] == ["M1|BRAND"]
                and not run2.alerts and fx.integrity["_ok"] is True, str(r))

        # đổi THỊ TRƯỜNG (M1 → M2) trong cửa sổ: tổng camp khớp nhưng engine dồn spend M1 sang M2 → KHÔNG giải thích
        RC._funnel_module = lambda _c: fd([("1", "M1", "Generic", 30.0, 5.0, d3), ("1", "M2", "Generic", 20.0, 5.0, None)])
        fx = facts([("1", "M2", "GENERIC", 30.0, 5.0, d3), ("1", "M2", "GENERIC", 20.0, 5.0, None)])
        r = RC.funnel_check(fx, SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        run3 = SimpleNamespace(facts=fx, alerts=[], funnel=None)
        RUN.apply_funnel_check(run3, r)
        mc = [x for x in r["unexplained"] if x.get("market_change")]
        h.check("funnel: camp đổi THỊ TRƯỜNG → LỆCH (không vào 'explained'), ghi spend bị dời 30 USD M1|GENERIC → M2|GENERIC",
                r["ok"] is False and not r["explained"] and r["mismatch_cells"] == ["M1|GENERIC", "M2|GENERIC"]
                and len(mc) == 1 and mc[0]["moved_spend"] == 30.0 and mc[0]["to_cell"] == "M2|GENERIC"
                and "THỊ TRƯỜNG" in mc[0]["why"], str(r))
        h.check("funnel: đổi thị trường → DOI_SOAT_SO khẩn nêu 'đổi thị trường' + 30 USD; cổng 'funnel' trượt",
                [a["kind"] for a in run3.alerts] == ["DOI_SOAT_SO"] and run3.alerts[0].get("urgent") is True
                and "đổi thị trường" in fx.integrity["funnel"]["detail"] and "30.0 USD" in fx.integrity["funnel"]["detail"]
                and "engine không có số" not in fx.integrity["funnel"]["detail"] and fx.integrity["_ok"] is False,
                str(fx.integrity.get("funnel")))
        # đổi thị trường hai chiều bù trừ nhau (A: M1→M2, B: M2→M1 cùng số) → ô vẫn bằng nhau, vẫn phải LỆCH
        RC._funnel_module = lambda _c: fd([("1", "M1", "Generic", 30.0, 5.0, d3), ("1", "M2", "Generic", 20.0, 5.0, None),
                                           ("2", "M2", "Generic", 30.0, 5.0, d3), ("2", "M1", "Generic", 20.0, 5.0, None)])
        fx = facts([("1", "M2", "GENERIC", 30.0, 5.0, d3), ("1", "M2", "GENERIC", 20.0, 5.0, None),
                    ("2", "M1", "GENERIC", 30.0, 5.0, d3), ("2", "M1", "GENERIC", 20.0, 5.0, None)])
        r = RC.funnel_check(fx, SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        h.check("funnel: hai camp đổi thị trường bù trừ (ô bằng nhau) → vẫn LỆCH, không im lặng",
                r["ok"] is False and len([x for x in r["unexplained"] if x.get("market_change")]) == 2, str(r))

        # cửa sổ trống cả hai bên → khớp kèm ghi chú, không cảnh báo khẩn
        RC._funnel_module = lambda _c: fd([("1", "M1", "Generic", 5.0, 1.0, as_of - timedelta(days=40))])
        fx = facts([])
        r = RC.funnel_check(fx, SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        run0 = SimpleNamespace(facts=fx, alerts=[], funnel=None)
        RUN.apply_funnel_check(run0, r)
        h.check("funnel: không có số trong cửa sổ ở cả hai bên → ok + note, không cảnh báo, cổng không trượt",
                r["ok"] is True and r.get("note") and not run0.alerts and "funnel" not in fx.integrity
                and fx.integrity["_ok"] is True, str(r))

        # SystemExit của bộ khử trùng → error (không làm sập lượt) → cổng 'funnel' trượt, SO_LIEU không khẩn
        RC._funnel_module = lambda _c: fd(boom=SystemExit("khu trung hong: 1 dong / 2 khoa"))
        fx = facts([("1", "M1", "GENERIC", 50.0, 10.0, None)])
        r = RC.funnel_check(fx, SimpleNamespace(product=CODE), files=[Path("khong-co.csv")])
        run1 = SimpleNamespace(facts=fx, alerts=[], funnel=None)
        RUN.apply_funnel_check(run1, r)
        h.check("funnel: SystemExit của _dedupe_rows → error, không làm sập lượt",
                r["ok"] is False and "SystemExit" in str(r.get("error")), str(r.get("error")))
        h.check("funnel: ĐỌC LỖI → cổng 'funnel' trượt, _ok=False (chặn tăng chi) + đúng một SO_LIEU không khẩn",
                fx.integrity["_ok"] is False and fx.integrity["funnel"]["ok"] is False
                and "không đối soát được" in fx.integrity["funnel"]["detail"]
                and [a["kind"] for a in run1.alerts] == ["SO_LIEU"] and not run1.alerts[0].get("urgent"),
                str(run1.alerts))
    finally:
        RC._funnel_module = orig

    # vòng DU_LIEU không báo lại cổng 'funnel' (đã có DOI_SOAT_SO riêng)
    orig_fc = RC.funnel_check
    try:
        RC.funnel_check = lambda *_a, **_k: {"ok": False, "cells": [], "mismatch_cells": ["M1|GENERIC"],
                                             "unexplained": [{"cell": "M1|GENERIC"}]}
        with fakes.fake_root(tmp / "funnel_dup") as fr:
            fake_data.make_scenario(fr, as_of=AS_OF)
            rr = RUN.build_run(CODE, now=NOW)
        kinds = [(a.get("kind"), a.get("text", "")) for a in rr.alerts]
        h.check("run: cổng 'funnel' trượt → một DOI_SOAT_SO khẩn, KHÔNG thêm DU_LIEU \"Cổng toàn vẹn 'funnel'\"",
                sum(k == "DOI_SOAT_SO" for k, _ in kinds) == 1
                and not any(k == "DU_LIEU" and "'funnel'" in t for k, t in kinds)
                and rr.facts.integrity.get("funnel", {}).get("ok") is False, str(kinds))
    finally:
        RC.funnel_check = orig_fc
        _clear()


# ----------------------------------------------------------------------------------------------- SPEC v3 (gói A2)
def _t_v3_control(h: Harness, tmp: Path) -> None:
    """Control v2 (SPEC v3 §C.3): campaigns[] khai loại / mixed / type_override, type_inference, khối structure."""
    from asa_autopilot import config
    CT = M.CampaignType
    with fakes.fake_root(tmp / "v3_ctl", control=fakes.sample_control_v2()) as fr:
        c = config.load_control(CODE)
        d = config.campaign_decls(c)
        h.check("v3 control: campaigns[] khai CATEGORY → GENERIC, mixed, ad group type_override ADVANTAGE + key_content",
                d["1002"]["ctype"] == CT.GENERIC and d["1002"]["type"] == "CATEGORY" and d["1002"]["mixed"] is True
                and d["1002"]["ad_groups"]["10021"] == {"type_override": CT.ADVANTAGE, "key_content": "dictionary",
                                                       "mixed": False}
                and d["2002"]["ctype"] == CT.COMPETITOR and d["2002"]["market"] == "M2", str(d))
        sm = config.structure_markets(c)
        h.check("v3 control: structure.markets — M1 đủ cờ, M2 chỉ khai allow_create false (cờ vắng = false)",
                sm == {"M1": {"allow_create": True, "allow_split": True, "allow_cross_negative": True},
                       "M2": {"allow_create": False, "allow_split": False, "allow_cross_negative": False}}, str(sm))
        h.check("v3 control: khuôn theo thị trường (template_by_market đè template_default); competitor_markets auto; "
                "allow_test; type_inference",
                config.template_for(c, "M2")["COMPETITOR"] == "required"
                and config.template_for(c, "M1")["COMPETITOR"] == "optional"
                and config.template_for(c, "M1")["DISCOVERY"] == "required"
                and config.competitor_markets(c) == "auto" and config.allow_test(c) is True
                and config.type_inference(c) == "declared_then_name")
        v1 = fakes.sample_control()
        h.check("v3 control: control v1 (không khối mới) vẫn hợp lệ — không khai báo, không opt-in, không test",
                config.campaign_decls(v1) == {} and config.structure_markets(v1) == {} and config.allow_test(v1) is False
                and config.template_for(v1, "M1") == config.TEMPLATE_DEFAULT and config.type_inference(v1)
                == "declared_then_name")
        nomk = dict(v1, structure={"allow_test": False}, new_campaign_markets=["M2"])
        h.check("v3 control: có structure mà thiếu markets → mặc định new_campaign_markets, chỉ allow_create (tương thích)",
                config.structure_markets(nomk) == {"M2": {"allow_create": True, "allow_split": False,
                                                          "allow_cross_negative": False}})
        good = fakes.sample_control_v2()
        ann = json.loads(json.dumps(good))
        ann["campaigns"][0].update({"name_hint": "M1_ZZ_Category", "_type_why": "x", "machine_type_today": "GENERIC",
                                    "in_market_scope": True})
        ann["campaigns"][0]["ad_groups"][0].update({"name_hint": "Exact", "search_match": False})
        ann["campaigns"].append({"campaign_id": "1004", "type": "DISCOVERY", "key_content": None,
                                 "ad_groups": [{"ad_group_id": "10041", "type_override": None, "key_content": None}]})
        ann["structure"]["markets"]["_out_of_scope"] = {"M9": "ghi chú"}
        fr.write_control(ann)
        h.check("v3 control: khoá chú thích (name_hint, _why, …), key_content / type_override null, mục '_' → vẫn nạp",
                config.campaign_decls(config.load_control(CODE))["1004"]["ctype"] == CT.DISCOVERY)
        bad_cases = (
            ("type GENERIC (không phải tên khai)", lambda x: x["campaigns"][0].__setitem__("type", "GENERIC")),
            ("type UNKNOWN", lambda x: x["campaigns"][0].__setitem__("type", "UNKNOWN")),
            ("thiếu type", lambda x: x["campaigns"][0].pop("type")),
            ("campaign_id không phải số", lambda x: x["campaigns"][0].__setitem__("campaign_id", "M1_ZZ")),
            ("campaign_id khai hai lần", lambda x: x["campaigns"][1].__setitem__("campaign_id", "1002")),
            ("ad_group_id trùng giữa hai camp", lambda x: x["campaigns"][1].__setitem__(
                "ad_groups", [{"ad_group_id": "10021"}])),
            ("type_override lạ", lambda x: x["campaigns"][0]["ad_groups"][0].__setitem__("type_override", "FOO")),
            ("mixed không phải bool", lambda x: x["campaigns"][0].__setitem__("mixed", "yes")),
            ("key_content sai dạng", lambda x: x["campaigns"][0].__setitem__("key_content", "Từ Điển")),
            ("ADVANTAGE thiếu market", lambda x: x["campaigns"][0].pop("market")),
            ("campaigns không phải danh sách", lambda x: x.__setitem__("campaigns", {"1002": "CATEGORY"})),
            ("type_inference lạ", lambda x: x.__setitem__("type_inference", "name_only")),
            ("structure.markets ngoài phạm vi quản", lambda x: x["structure"]["markets"].__setitem__(
                "M9", {"allow_create": True})),
            ("cờ thị trường không phải bool", lambda x: x["structure"]["markets"]["M1"].__setitem__(
                "allow_split", "true")),
            ("giá trị khuôn lạ", lambda x: x["structure"]["template_default"].__setitem__("BRAND", "maybe")),
            ("loại khuôn lạ", lambda x: x["structure"]["template_by_market"]["M2"].__setitem__("FOO", "off")),
            ("competitor_markets sai kiểu", lambda x: x["structure"].__setitem__("competitor_markets", 5)),
            ("allow_test chuỗi", lambda x: x["structure"].__setitem__("allow_test", "true")),
            ("structure không phải object", lambda x: x.__setitem__("structure", ["M1"])),
        )
        for label, mut in bad_cases:
            x = json.loads(json.dumps(good))
            mut(x)
            fr.write_control(x)
            h.raises(f"v3 control: {label} → ConfigError", M.ConfigError, config.load_control, CODE)
        sc = json.loads(json.dumps(good))
        sc["scope"]["markets"] = []
        fr.write_control(sc)
        h.check("v3 control: scope.markets rỗng → structure.markets so với markets của sản phẩm trong registry",
                set(config.structure_markets(config.load_control(CODE))) == {"M1", "M2"})
        sc["structure"]["markets"]["M3"] = {"allow_create": True}
        fr.write_control(sc)
        h.raises("v3 control: scope rỗng + thị trường ngoài markets registry → ConfigError", M.ConfigError,
                 config.load_control, CODE)
        fr.write_control(good)
        b = config.load_bundle(CODE, now=NOW)
        h.check("v3 control: ADVANTAGE ở thị trường có keyword bảo vệ (M1) → bundle nạp được (SHADOW)",
                b.mode == M.Mode.SHADOW and b.core is not None)
        adv = json.loads(json.dumps(good))
        adv["campaigns"][1].update({"type": "ADVANTAGE", "market": "M3"})
        fr.write_control(adv)
        h.raises("v3 control: khai ADVANTAGE ở thị trường product_core không có luật bảo vệ → ConfigError (load_bundle)",
                 M.ConfigError, config.load_bundle, CODE, now=NOW)
        fr.write_control(good)


def _t_v3_tighten(h: Harness, tmp: Path) -> None:
    """Khoá policy mới (§B.4, §C.4.3, §D.10): giá trị mặc định, mọi khoá có chiều siết tường minh, khối sản phẩm chỉ
    được siết."""
    from asa_autopilot import config
    from autopilot_core import testing as TS
    cfg = json.loads((fakes.REAL_ROOT / "config" / "asa_autopilot.json").read_text(encoding="utf-8"))
    dflt = cfg["_default"]
    t = {k: v for k, v in dflt["testing"].items() if not k.startswith("_")}
    h.check("v3 policy: _default.testing = autopilot_core.testing.ASA_DEFAULTS (không camp_min_budget_x_tcpa; có "
            "min_daily_x_kpi_cell, asa_exact_only)", t == TS.ASA_DEFAULTS, str(set(t) ^ set(TS.ASA_DEFAULTS)))
    conv = {"up": "ge", "down": "le", "true_only": "true", "true_to_false": "off_ok"}
    want = {f"testing.{k}": ("true" if k == "asa_exact_only" else conv[m]) for k, m in TS.TIGHTEN.items()
            if k in TS.ASA_DEFAULTS}
    h.check("v3 policy: chiều siết testing.* theo lõi testing.TIGHTEN; asa_exact_only khối sản phẩm không tắt được",
            all(config.TIGHTEN_RULES.get(k) == m for k, m in want.items()) and set(want) == {f"testing.{k}" for k in t},
            str({k: (config.TIGHTEN_RULES.get(k), m) for k, m in want.items() if config.TIGHTEN_RULES.get(k) != m}))

    def leaves(d: dict, pre: str) -> list[str]:
        out = []
        for k, v in d.items():
            if str(k).startswith("_"):
                continue
            p = f"{pre}.{k}"
            out += leaves(v, p) if isinstance(v, dict) else [p]
        return out
    st = dflt["structure"]
    new_keys = (leaves({k: st[k] for k in ("template", "split", "cross_negative", "dedupe")}, "structure")
                + ["structure.enabled", "structure.audience.enabled", "structure.regen_max_generations",
                   "structure.regen_relock_days"]
                + [f"rules.R5_scale.{k}" for k in dflt["rules"]["R5_scale"]
                   if k.startswith("budget_") and k not in ("budget_step", "budget_capped_days")]
                + ["rules.R5_scale.brand_max_impr_share", "rules.R5_scale.allow_modes",
                   "rules.R5_scale.quality_missing_max_step"])
    h.check("v3 policy: mọi khoá mới §B.4 / §C.4.3 có trong _default và có luật siết tường minh (không rơi về 'eq')",
            len(new_keys) >= 38 and all(k in config.TIGHTEN_RULES for k in new_keys),
            str([k for k in new_keys if k not in config.TIGHTEN_RULES]))
    r5 = dflt["rules"]["R5_scale"]
    h.check("v3 policy: giá trị §B.4 (0,95 · 4/7 · 6 · 5 · +10% / +20% · thang 30% · luỹ kế 1,5 / 2,0 · r_max 5–15% · "
            "Brand 0,80 · SCALE+HOLD) + bí danh cũ giữ",
            (r5["budget_hit_ratio"], r5["budget_hit_days_min"], r5["budget_hit_days_strong"], r5["budget_min_data_days"],
             r5["budget_step_small"], r5["budget_step_strong"], r5["budget_ladder_max"], r5["budget_cum28_auto_x"],
             r5["budget_cum28_approve_x"], r5["budget_revert_rise_floor"], r5["budget_revert_rise_cap"],
             r5["brand_max_impr_share"], r5["allow_modes"], r5["budget_step"], r5["budget_capped_days"])
            == (0.95, 4, 6, 5, 0.10, 0.20, 0.30, 1.5, 2.0, 0.05, 0.15, 0.80, ["SCALE", "HOLD"], 0.20, 4))
    h.check("v3 policy: §C.4.3 — min_seeds 1/1/3/3, Discovery Broad ≤ 200, S10 3/tuần · 1/thị trường · 100 kw, S11 50/ngày "
            "gỡ sau 7 ngày, S12 10/ngày, S8 tắt, dựng lại ≤ 3 thế hệ / khoá 90 ngày",
            st["template"]["min_seeds"] == {"BRAND": 1, "ADVANTAGE": 1, "CATEGORY": 3, "COMPETITOR": 3}
            and st["template"]["discovery_broad_max"] == 200 and st["split"]["max_campaigns_week"] == 3
            and st["split"]["max_per_market_week"] == 1 and st["split"]["max_keywords_day"] == 100
            and st["cross_negative"] == {"max_per_day": 50, "unblock_after_days": 7}
            and st["dedupe"]["max_per_day"] == 10 and st["audience"]["enabled"] is False and st["enabled"] is True
            and st["regen_max_generations"] == 3 and st["regen_relock_days"] == 90)
    with fakes.fake_root(tmp / "v3_tight") as fr:
        pol = fr.load_policy()
        ok_blk = {"testing": {"max_share_month": 0.15, "burn_in_days": 10, "asa_exact_only": True, "enabled": False},
                  "rules": {"R5_scale": {"budget_cum28_auto_x": 1.4, "budget_hit_ratio": 0.97,
                                         "allow_modes": ["SCALE"], "budget_step_small": 0.05}},
                  "structure": {"enabled": False, "split": {"max_campaigns_week": 2},
                                "cross_negative": {"unblock_after_days": 14}, "regen_max_generations": 2,
                                "template": {"min_seeds": {"CATEGORY": 5}}}}
        p2 = json.loads(json.dumps(pol))
        p2[CODE] = ok_blk
        fr.write_policy(p2)
        m = config.load_policy(CODE)
        h.check("v3 policy: khối sản phẩm SIẾT khoá mới → nhận và gộp sâu",
                m["testing"]["max_share_month"] == 0.15 and m["testing"]["enabled"] is False
                and m["rules"]["R5_scale"]["budget_cum28_auto_x"] == 1.4 and m["structure"]["enabled"] is False
                and m["structure"]["template"]["min_seeds"]["CATEGORY"] == 5
                and m["structure"]["template"]["min_seeds"]["BRAND"] == 1)
        for label, blk in (("test > 20% tháng", {"testing": {"max_share_month": 0.25}}),
                           ("tắt asa_exact_only (mở Broad)", {"testing": {"asa_exact_only": False}}),
                           ("bỏ bắt buộc media", {"testing": {"require_media": False}}),
                           ("giai đoạn học ngắn hơn", {"testing": {"burn_in_days": 5}}),
                           ("luỹ kế AUTO × 1,6", {"rules": {"R5_scale": {"budget_cum28_auto_x": 1.6}}}),
                           ("bước mạnh +25%", {"rules": {"R5_scale": {"budget_step_strong": 0.25}}}),
                           ("thêm chế độ CUT", {"rules": {"R5_scale": {"allow_modes": ["SCALE", "HOLD", "CUT"]}}}),
                           ("S10 4 camp/tuần", {"structure": {"split": {"max_campaigns_week": 4}}}),
                           ("gỡ negative sau 3 ngày", {"structure": {"cross_negative": {"unblock_after_days": 3}}}),
                           ("bật S8", {"structure": {"audience": {"enabled": True}}}),
                           ("dựng lại 4 thế hệ", {"structure": {"regen_max_generations": 4}}),
                           ("khoá dựng lại 30 ngày", {"structure": {"regen_relock_days": 30}})):
            p3 = json.loads(json.dumps(pol))
            p3[CODE] = blk
            fr.write_policy(p3)
            h.raises(f"v3 policy: khối sản phẩm nới — {label} → ConfigError", M.ConfigError, config.load_policy, CODE)
        fr.write_policy(pol)


def _t_v3_facts(h: Harness, tmp: Path) -> None:
    """facts (SPEC v3 §C.3): nhãn category / advantage, thứ tự loại khai báo → máy tạo → tên → UNKNOWN (ctype_source),
    type_override ad group, camp máy tạo nhận từ sổ (đúng adamId / org / network, bản ghi hợp lệ)."""
    from asa_autopilot import facts as F
    from asa_autopilot.core import ledger
    CT = M.CampaignType
    tax = fakes.sample_paid_ads_engines()["campaign_taxonomy"]["_default"]
    h.check("v3 facts: nhãn 'Advantage' → ADVANTAGE, 'Category' → GENERIC; cụm advantage trong tên đứng trước categor",
            F.ctype_of("Advantage", "", tax) == CT.ADVANTAGE and F.ctype_of("Category", "", tax) == CT.GENERIC
            and F.ctype_of("", "M1_ZZ_advantage_category", tax) == CT.ADVANTAGE
            and F.ctype_of("Other", "M1_ZZ_misc", tax) == CT.UNKNOWN)
    dec = {"7": {"ctype": CT.BRAND}}
    cre = {"7": {"ctype": CT.DISCOVERY}, "8": {"ctype": CT.DISCOVERY}}
    h.check("v3 facts: resolve_ctype — khai báo thắng máy tạo thắng tên; tên không suy được → UNKNOWN / none",
            F.resolve_ctype("7", label="Category", declared=dec, created=cre, taxonomy=tax) == (CT.BRAND, "declared")
            and F.resolve_ctype("8", label="Category", declared=dec, created=cre, taxonomy=tax)
            == (CT.DISCOVERY, "created")
            and F.resolve_ctype("9", label="Category", declared=dec, created=cre, taxonomy=tax) == (CT.GENERIC, "name")
            and F.resolve_ctype("9", label="Other", name="M1_x", taxonomy=tax) == (CT.UNKNOWN, "none"))
    h.check("v3 facts: type_inference declared_only — chưa khai, không do máy tạo → UNKNOWN (không suy theo tên)",
            F.resolve_ctype("9", label="Brand", inference="declared_only") == (CT.UNKNOWN, "none")
            and F.resolve_ctype("8", created=cre, inference="declared_only") == (CT.DISCOVERY, "created"))
    good = fakes.struct_created(campaign_id="2003", ctype="DISCOVERY", market="M2", ad_group_ids=("20031",))
    other_app = fakes.struct_created(campaign_id="1001", ctype="DISCOVERY", adam_id=fakes.FAKE_SIBLING_ADAM,
                                     action_id="AS-ZZ-20261111-02")
    broken = {k: v for k, v in fakes.struct_created(campaign_id="1003", ctype="DISCOVERY",
                                                     action_id="AS-ZZ-20261111-03").items() if k != "generation"}
    gg = dict(fakes.struct_created(campaign_id="1004", ctype="BRAND", action_id="AS-ZZ-20261111-04"), network="GG")
    nocell = dict(fakes.struct_created(campaign_id="2001", ctype="ADVANTAGE", market="M2",
                                       action_id="AS-ZZ-20261111-05"), cell=None)
    lines = [ledger.entry("STRUCT_CREATED", product=CODE, **r) for r in (good, other_app, broken, gg, nocell)]
    camps, reg = F.created_campaigns(lines, adam_id=fakes.FAKE_ADAM, org_id=fakes.FAKE_ORG)
    h.check("v3 facts: created_campaigns — chỉ bản ghi hợp lệ, network ASA, đúng adamId + org; ô thiếu → loại từ tên máy",
            set(camps) == {"2003", "2001"} and camps["2003"]["ctype"] == CT.DISCOVERY
            and camps["2003"]["market"] == "M2" and camps["2001"]["ctype"] == CT.ADVANTAGE
            and set(reg) == {"2003", "20031", "2001"}, f"{sorted(camps)} {sorted(reg)}")
    with fakes.fake_root(tmp / "v3_facts", control=fakes.sample_control_v2()) as fr:
        from asa_autopilot import config
        fake_data.make_scenario(fr, as_of=AS_OF)
        b = config.load_bundle(CODE, now=NOW)
        f = F.load_facts(b, as_of=AS_OF, ledger_lines=lines)
        ent = f.entities
        c1002 = ent[M.EntityRef(M.EntityKind.CAMPAIGN, "1002").key()]
        c2002 = ent[M.EntityRef(M.EntityKind.CAMPAIGN, "2002").key()]
        ag = ent[M.EntityRef(M.EntityKind.ADGROUP, "1002", "10021").key()]
        ag2 = ent[M.EntityRef(M.EntityKind.ADGROUP, "1002", "10022").key()]
        h.check("v3 facts: camp khai CATEGORY (tên Category) → GENERIC 'declared', mixed; ad group mang type_override "
                "ADVANTAGE + key_content, ad group chưa khai kế thừa loại camp",
                c1002.ctype == CT.GENERIC and c1002.ctype_source == "declared" and c1002.mixed
                and ag.ctype == CT.GENERIC and ag.type_override == CT.ADVANTAGE and ag.key_content == "dictionary"
                and ag2.type_override is None and ag2.ctype == CT.GENERIC and ag2.ctype_source == "declared")
        d = f.daily
        dct = d[d["level"] == "campaign"].groupby("campaign_id")["ctype"].first().to_dict()
        kct = d[(d["level"] == "keyword") & (d["campaign_id"] == "2002")]["ctype"].unique().tolist()
        h.check("v3 facts: khai báo THẮNG tên — camp 'M2_ZZ_Category' khai COMPETITOR → entity, daily, keyword đều "
                "COMPETITOR", c2002.ctype == CT.COMPETITOR and c2002.ctype_source == "declared"
                and dct.get("2002") == "COMPETITOR" and kct == ["COMPETITOR"], f"{dct} {kct}")
        c2003 = ent[M.EntityRef(M.EntityKind.CAMPAIGN, "2003").key()]
        h.check("v3 facts: camp tên không suy được nhưng có STRUCT_CREATED → loại từ sổ 'created' + purpose / intent_key",
                c2003.ctype == CT.DISCOVERY and c2003.ctype_source == "created" and c2003.purpose == "template"
                and c2003.intent_key == good["intent_key"] and dct.get("2003") == "DISCOVERY"
                and "2003" in f.created and "20031" in f.created)
        c1001 = ent[M.EntityRef(M.EntityKind.CAMPAIGN, "1001").key()]
        h.check("v3 facts: camp chỉ suy từ tên → 'name'; bản ghi app khác không đổi loại camp; bảng campaign_ctype / "
                "ctype_source đầy đủ",
                c1001.ctype == CT.BRAND and c1001.ctype_source == "name" and f.campaign_ctype.get("1001") == "BRAND"
                # bản gộp 14/11/2026: mục Facts.ctype_source là dict {name, ctype, source, detail…} → so nguồn qua
                # facts.ctype_source_value
                and {cid: F.ctype_source_value(v) for cid, v in f.ctype_source.items()}
                == {cid: ent[M.EntityRef(M.EntityKind.CAMPAIGN, cid).key()].ctype_source for cid in f.ctype_source}
                and F.ctype_source_value(f.ctype_source.get("2001")) == "created", str(f.ctype_source))
        f0 = F.load_facts(b, as_of=AS_OF)
        h.check("v3 facts: không truyền sổ → không có camp máy tạo; camp 2003 về UNKNOWN / none (như v1)",
                f0.created == {} and f0.campaign_ctype.get("2003") == "UNKNOWN"
                and F.ctype_source_value(f0.ctype_source.get("2003")) == "none")
        ctl = fakes.sample_control_v2(type_inference="declared_only")
        fr.write_control(ctl)
        b2 = config.load_bundle(CODE, now=NOW)
        f2 = F.load_facts(b2, as_of=AS_OF)
        h.check("v3 facts: declared_only → camp chưa khai (Brand theo tên) thành UNKNOWN; camp khai giữ loại khai",
                f2.campaign_ctype.get("1001") == "UNKNOWN" and f2.campaign_ctype.get("1002") == "GENERIC"
                and f2.campaign_ctype.get("2002") == "COMPETITOR", str(f2.campaign_ctype))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("data")
    _t_v3_control(h, tmp)
    _t_v3_tighten(h, tmp)
    _t_v3_facts(h, tmp)
    _t_cpp_funnel_fixes(h, tmp)
    _t_stats(h)
    _t_stats_noscipy(h, tmp)
    _t_snapshot_script(h)
    _t_cpp_audience(h, tmp)
    _t_config(h, tmp)
    _t_facts_normal(h, tmp)
    _t_facts_precedent_long(h, tmp)
    _t_facts_integrity(h, tmp)
    from asa_autopilot._selftests import selftest_ch_gate
    selftest_ch_gate.checks(h, tmp)
    from asa_autopilot._selftests import selftest_ctype
    selftest_ctype.checks(h, tmp)
    from asa_autopilot._selftests import selftest_pf_pull      # chìa Apple Ads của lệnh kéo search term/SOV (11/11)
    selftest_pf_pull.checks(h, tmp)
    _t_allocate(h, tmp)
    _t_quality_week(h, tmp)
    _t_money_fixes(h, tmp)
    _t_account(h, tmp)
    return h.result()
