"""Selftest nhóm `loops` — chủ: loops (scripts/loops/adapter_uac_autopilot.py + verifier delta-v1 + nguồn API/sổ của
adapter_google_ads_changes).

Hợp đồng: contract.md §6. Phủ: collect từ bản xuất sổ đã làm sạch (file JSONL giả đúng schema LedgerLine) +
campaign_daily/conv_action/uac_quality của fakes.make_scenario (đã cấy hiệu ứng thật quanh từng hành động); unit đúng
family_change.UNIT_COLS; delta-v1 chấm ε / CPR3 / đối chứng organic; placebo ≈ 0; delta-v0 giữ nguyên kết quả (băm
lưới unit đo TRƯỚC khi thêm v1); đăng ký context; vòng loop.py run → audit → apply trong gốc giả; selftest cũ của hai
adapter change vẫn đạt. scripts/loops/core.py chốt sản phẩm LÚC IMPORT → mọi module loops được nạp lại trong
`fakes.fake_root(..., project_env="ZZ")` và gỡ khỏi sys.modules khi xong.
Quy ước: `run(tmp) -> types.SelftestResult`; bọc `fakes.no_network()`; < 60 giây.
"""
from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import importlib
import io
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
_LOOPS = _SCRIPTS / "loops"
for _p in (str(_SCRIPTS), str(_LOOPS)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from uac_autopilot import fakes  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

LOOP_MODS = ("core", "context_registry", "loop", "family_change", "verifier_delta", "verifier_delta_v1",
             "adapter_uac_autopilot", "adapter_google_ads_changes", "adapter_asa_changes")
# Băm kết quả delta-v0 trên lưới unit tất định — đo bằng verifier_delta.py TRƯỚC khi thêm v1 (06/11/2026).
GOLDEN_V0 = {"n": 3072, "score": "eae23a9b69788d953ef6664bdbe9bd604cd40deebc4029a262f306d7975bf38e",
             "agg": "f54df67b00e936600e4a26a5f2aceca484527ce24c05f1d8d1104a19eea360d5"}
CODE, ACCT = fakes.FAKE_CODE, fakes.FAKE_ACCOUNT
DAYS = 120


def _purge():
    for m in LOOP_MODS:
        sys.modules.pop(m, None)


def _digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def _v0_grid():
    vals = [None, -0.6, -0.3, -0.12, -0.1, -0.06, -0.05, -0.02, 0.0, 0.03, 0.05, 0.1, 0.12, 0.26, 0.4, 0.9]
    noises = [(None, None), (0.15, 0.3), ("", "")]
    out, i = [], 0
    for st in ("OK", "CONFOUNDED", "INSUFFICIENT", ""):
        for a in vals:
            for b in vals:
                for nc, nv in noises:
                    i += 1
                    out.append({"unit_id": f"g{i}", "status": st, "market": "M" + str(i % 3),
                                "field_type": ("budget_up", "tcpa_down", "creative_swap")[i % 3],
                                "net_cpa_delta": "" if a is None else a, "net_conv_pd_delta": "" if b is None else b,
                                "noise_cpa": nc, "noise_vol": nv})
    return out


# ------------------------------------------------------------------ kịch bản
class Sc:
    """Ngày i của kịch bản = start + i. Hiệu ứng cấy theo (campaign, ngày): (nhân install, nhân chi, nhân R3)."""

    def __init__(self, sc):
        self.sc = sc
        self.start = sc.start

    def day(self, i):
        return self.start + timedelta(days=i)

    def idx(self, d):
        return (date.fromisoformat(str(d)[:10]) - self.start).days

    def effect(self, cid, d):
        i = self.idx(d)
        inst = cost = r3 = 1.0
        if cid == "501":                       # thang ép tCPA −5% (ngày 30) rồi −5% (ngày 37): lượng −3% rồi −6%, CPA −3%
            if i >= 37:
                inst, cost = 0.94, 0.94 * 0.97
            elif i >= 30:
                inst, cost = 0.97, 0.97 * 0.985
        elif cid == "502" and i >= 65:         # ngân sách +40% (ngày 65): lượng +30%, chi +40%, R3 −20% → CPR3 +35%
            inst, cost, r3 = 1.3, 1.4, 0.8
        elif cid == "503" and i >= 95:         # tCPA −10% (ngày 95): lượng −45% → ε 4,5 → HOÀN
            inst, cost = 0.55, 0.55 * 0.95
        return inst, cost, r3


def _rewrite(path, fn):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return
    header = list(rows[0].keys())
    rows = [fn(r) for r in rows]
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def _inject(s: Sc):
    def daily(r):
        i, c, _ = s.effect(r["campaign.id"], r["segments.date"])
        r["metrics.conversions"] = round(float(r["metrics.conversions"] or 0) * i, 2)
        r["metrics.costMicros"] = round(float(r["metrics.costMicros"] or 0) * c, 2)
        return r

    def conv(r):
        if r["segments.conversionActionCategory"] == "DOWNLOAD":
            i, _, _ = s.effect(r["campaign.id"], r["segments.date"])
            r["metrics.conversions"] = float(round(float(r["metrics.conversions"] or 0) * i))
        return r

    def qual(r):
        if r["traffic_group"] == "uac":
            i, _, k = s.effect(r["campaign_id"], r["cohort_date"])
            n = max(1, int(round(int(r["n"]) * i)))
            r["r3_users"] = int(round(int(r["r3_users"]) * i * k))
            r["r1_users"] = int(round(int(r["r1_users"]) * i))
            r["n"] = n
        return r
    for p in s.sc.files["campaign_daily"]:
        _rewrite(p, daily)
    for p in s.sc.files["campaign_conv_action_daily"]:
        _rewrite(p, conv)
    for p in s.sc.files["uac_quality"]:
        _rewrite(p, qual)


def _line(seq, d, event, aid, cid, field, before, after, rule, *, product=CODE, cell=None, **extra):
    ts = datetime.combine(d, datetime.min.time()).replace(hour=3, tzinfo=timezone.utc).isoformat()
    base = {"seq": seq, "ts": ts, "event": event, "run_id": f"run-{d:%Y%m%d}", "action_id": aid, "parent_id": None,
            "product": product, "customer_id": ACCT, "campaign_id": cid, "app_id": fakes.FAKE_APP,
            "cell": cell or (fakes.CELL_M2 if cid == "503" else fakes.CELL_M1), "rule_id": rule,
            "policy_sha": "p", "control_sha": "c", "engine_sha": "e", "approvers_sha": "a", "class": "T1",
            "tier": "T1", "state": event, "field": field, "before": before, "after": after,
            "step_pct": round((after / before - 1) * 100, 2) if isinstance(before, (int, float)) and before else None,
            "currency": fakes.FAKE_CURRENCY, "evidence": {"cpi14": 9.0}, "expected": None, "revert_if": None,
            "actor": T.BOT_ACTOR_PREFIX + "runner-test", "approval": {"verb": "DUYET", "by": "ZzLead1"},
            "google": {"outcome": "APPLIED"}, "readback": {"ok": True, "value": after}, "guards": [], "note": "",
            "detail": {}}
    base.update(extra)
    return base


def _write_export(adapter, s: Sc):
    D = s.day
    aid = lambda i, n=1: f"GA-{CODE}-{D(i):%Y%m%d}-{n:02d}"  # noqa: E731
    lines = [
        _line(1, D(20), "EXECUTED", aid(20), "509", "status", "ENABLED", "PAUSED", "R3_PAUSE", cell=fakes.CELL_M1),
        _line(2, D(30), "EXECUTED", aid(30), "501", "target_cpa", 9.5, 9.03, "R6_PRESSURE",
              expected={"metric": "CPI7", "lo": 8.0, "hi": 9.6, "eval_dates": [], "review_date": D(51).isoformat()}),
        _line(3, D(37), "EXECUTED", aid(37), "501", "target_cpa", 9.03, 8.58, "R6_PRESSURE",
              expected={"metric": "CPI7", "lo": 8.0, "hi": 9.6, "eval_dates": [], "review_date": D(58).isoformat()}),
        _line(4, D(55), "WATCH_RESULT", aid(37), "501", None, None, None, "R6_PRESSURE",
              detail={"verdict": "KEEP", "eval_day": 14, "eps": 0.6}),
        _line(5, D(65), "EXECUTED", aid(65), "502", "daily_budget", 250.0, 350.0, "R4_SCALE_BUDGET",
              expected={"metric": "installs_per_day", "lo": 45, "hi": 70, "eval_dates": [], "review_date": ""}),
        _line(6, D(95), "EXECUTED", aid(95), "503", "target_cpa", 12.0, 10.8, "R6_PRESSURE"),
        _line(7, D(100), "ALREADY_APPLIED", aid(100), "501", "daily_budget", 1500.0, 1800.0, "R4_SCALE_BUDGET"),
        _line(8, D(115), "EXECUTED", aid(115), "502", "daily_budget", 350.0, 420.0, "R4_SCALE_BUDGET"),
        _line(9, D(40), "PROPOSED", aid(40), "502", "daily_budget", 250.0, 300.0, "R4_SCALE_BUDGET"),
        _line(10, D(41), "EXECUTED", f"GA-{fakes.FAKE_OTHER_CODE}-{D(41):%Y%m%d}-01", "601", "daily_budget", 300.0,
              400.0, "R4_SCALE_BUDGET", product=fakes.FAKE_OTHER_CODE),
    ]
    by_month = {}
    for ln in lines:
        by_month.setdefault(ln["ts"][:7], []).append(json.dumps(ln, ensure_ascii=False))
    first = True
    for month, ls in by_month.items():
        p = adapter.export_file(CODE, month)
        p.parent.mkdir(parents=True, exist_ok=True)
        if first:
            ls = ls + ["{không phải json"]
            first = False
        p.write_text("\n".join(ls) + "\n", encoding="utf-8")
    # bản xuất của sản phẩm KHÁC trong nhà của nó — không bao giờ được đọc khi chạy ZZ
    py = adapter.export_file(fakes.FAKE_OTHER_CODE, D(41).strftime("%Y-%m"))
    py.parent.mkdir(parents=True, exist_ok=True)
    py.write_text(json.dumps(lines[-1], ensure_ascii=False) + "\n", encoding="utf-8")
    return lines


def _write_changes(fr, s: Sc):
    spec = {x.campaign_id: x for x in fakes.default_campaign_specs()}
    at = lambda i, h: datetime.combine(s.day(i), datetime.min.time()).replace(hour=h)  # noqa: E731
    rows = [
        fakes.change_row(spec["501"], at(105, 9), "CAMPAIGN", client_type="GOOGLE_ADS_WEB_CLIENT",
                         user=fakes.FAKE_HUMAN, old_tcpa=8.58, new_tcpa=9.2),
        fakes.change_row(spec["502"], at(65, 10), "CAMPAIGN_BUDGET", client_type="GOOGLE_ADS_API",
                         user=fakes.FAKE_BOT, old_budget=250.0, new_budget=350.0),
        fakes.change_row(spec["503"], at(100, 11), "AD_GROUP_AD", client_type="GOOGLE_ADS_WEB_CLIENT",
                         user=fakes.FAKE_HUMAN, operation="CREATE", changed_fields="ad"),
    ]
    p = fakes.gads_file(fr, "change_events", f"{s.start}_{s.sc.as_of}")
    fakes._write_csv(p, rows, fakes.CHANGE_HEADER)


# ------------------------------------------------------------------ các phép thử
def _check_v0(h):
    import verifier_delta as vd
    units = vd.score(_v0_grid())
    h.check("delta-v0: lưới unit chấm ra ĐÚNG băm cũ (v0 không đổi)",
            len(units) == GOLDEN_V0["n"] and _digest([(u["unit_id"], u["tier"], u["composite"], u["has_control"],
                                                       u["clickbait"]) for u in units]) == GOLDEN_V0["score"])
    h.check("delta-v0: tổng hợp ra ĐÚNG băm cũ", _digest(vd.build_aggregates(units)) == GOLDEN_V0["agg"])
    h.check("delta-v0: VERSION/CONFIG giữ nguyên", vd.VERSION == "delta-v0" and vd.CONFIG["win_eff"] == 0.10
            and vd.CONFIG["cut_vol_loss"] == -0.30)


def _check_v1_pure(h):
    import verifier_delta as vd
    import verifier_delta_v1 as v1
    h.check("vỏ delta_v1: VERSION delta-v1, chờ duyệt", v1.VERSION == "delta-v1" and v1.APPROVED_DATE is None
            and "chờ duyệt" in v1.APPROVED_BY)
    base = {"status": "OK", "market": "M1", "noise_cpa": None, "noise_vol": None, "features": {}}
    u_keep = {**base, "field_type": "tcpa_down", "change_type": "tcpa", "direction": "down", "ratio": 0.95,
              "cpa_delta": -0.12, "conv_pd_delta": -0.05, "net_cpa_delta": -0.12, "net_conv_pd_delta": -0.04,
              "org_conv_pd_delta": 0.0}
    u_rev = {**base, "field_type": "tcpa_down", "change_type": "tcpa", "direction": "down", "ratio": 0.9,
             "cpa_delta": -0.15, "conv_pd_delta": -0.4, "net_cpa_delta": -0.15, "net_conv_pd_delta": -0.4,
             "org_conv_pd_delta": 0.0}
    u_cpr3 = {**base, "field_type": "budget_up", "change_type": "budget", "direction": "up", "ratio": 1.4,
              "cpa_delta": -0.12, "conv_pd_delta": 0.5, "net_cpa_delta": -0.12, "net_conv_pd_delta": 0.5,
              "cpr3_delta": 0.2}
    u_org = {**base, "field_type": "budget_up", "change_type": "budget", "direction": "up", "ratio": 1.2,
             "cpa_delta": -0.2, "conv_pd_delta": 0.3, "org_conv_pd_delta": 0.25}
    u_none = {**base, "field_type": "budget_up", "change_type": "budget", "direction": "up", "ratio": 1.2,
              "cpa_delta": -0.2, "conv_pd_delta": 0.3}
    out = v1.score([dict(x) for x in (u_keep, u_rev, u_cpr3, u_org, u_none)])
    f = [u["features"] for u in out]
    h.check("v1: ε = Δ lượng ròng(organic) ÷ Δ tCPA, bước giảm mất lượng → ε dương",
            abs(f[0]["eps"] - 1.0) < 1e-6 and f[0]["ctrl_kind"] == "organic+paid", str(f[0]))
    h.check("v1: ε ≤ 2 → GIỮ; CPA ròng −12% → WIN", f[0]["verdict"] == "KEEP" and out[0]["tier"] == "WIN",
            f"{out[0]['tier']} {f[0]}")
    h.check("v1: ε > 3,5 → HOÀN → CUT dù giá rẻ hơn", f[1]["verdict"] == "REVERT" and out[1]["tier"] == "CUT",
            f"{out[1]['tier']} {f[1]}")
    h.check("v1: CPR3 xấu > 10% → CUT dù v0 sẽ WIN", out[2]["tier"] == "CUT" and vd.tier_of(0.12, 0.5) == "WIN",
            out[2]["tier"])
    h.check("v1: chỉ có đối chứng organic → giá chưa bóc → trần MID",
            out[3]["tier"] == "MID" and f[3]["ctrl_kind"] == "organic" and abs(out[3]["net_conv_pd_delta"] - 0.04) < 1e-3,
            f"{out[3]['tier']} {f[3]}")
    h.check("v1: không đối chứng nào → NO_CONTROL", out[4]["tier"] == "NO_CONTROL" and not out[4]["has_control"])
    again = v1.score([{**u, "features": json.dumps(u["features"])} for u in json.loads(json.dumps(out))])
    h.check("v1: chấm lại dòng ledger (features dạng chuỗi) ra cùng bậc + cùng ε",
            [u["tier"] for u in again] == [u["tier"] for u in out]
            and [u["features"]["eps"] for u in again] == [u["features"]["eps"] for u in out])
    agg = v1.build_aggregates(out)
    h.check("v1: tổng hợp có ε/CPR3/phán quyết + giữ khoá v0",
            agg["_all"]["eps_n"] >= 3 and "verdicts" in agg["_all"] and "win_pct" in agg["_all"]
            and agg["tcpa_down"]["verdicts"].get("REVERT") == 1, json.dumps(agg["_all"], ensure_ascii=False)[:300])


def _check_api_classify(h):
    import adapter_google_ads_changes as ga
    spec = fakes.default_campaign_specs()[0]
    at = datetime(2026, 9, 1, 9)
    c = lambda **k: ga.classify_api_change(fakes.change_row(spec, at, client_type="X", user="u", **k))  # noqa: E731
    h.check("API: CAMPAIGN_BUDGET → budget_up với tiền đúng",
            c(resource_type="CAMPAIGN_BUDGET", old_budget=100.0, new_budget=150.0)
            == [{"type": "budget", "direction": "up", "old": 100.0, "new": 150.0}])
    h.check("API: tCPA giảm → tcpa_down", c(resource_type="CAMPAIGN", old_tcpa=10.0, new_tcpa=9.0)[0]["type"] == "tcpa")
    row = fakes.change_row(spec, at, "CAMPAIGN", client_type="X", user="u", changed_fields="status")
    row.update({"old_resource": json.dumps({"status": "ENABLED"}), "new_resource": json.dumps({"status": "PAUSED"})})
    h.check("API: status ENABLED→PAUSED → pause", ga.classify_api_change(row)[0]["type"] == "pause")
    h.check("API: AD_GROUP_AD CREATE → creative add",
            c(resource_type="AD_GROUP_AD", operation="CREATE")[0]["direction"] == "add")
    old = {"change_date_time": "2026-10-21 14:07:20.1", "campaign.name": "X", "user_email": "u",
           "changed_fields": "targetCpa.targetCpaMicros", "old_tcpa": "2000.0", "new_tcpa": "1000.0",
           "old_resource": "{}", "new_resource": "{}"}
    h.check("API: bản change_history cũ (không cột loại tài nguyên) vẫn đọc tCPA",
            ga.classify_api_change(old) == [{"type": "tcpa", "direction": "down", "old": 2000.0, "new": 1000.0}])


def _check_legacy_selftests(h):
    import adapter_asa_changes as asa
    import adapter_google_ads_changes as ga
    for name, fn in (("adapter_google_ads_changes", ga._selftest), ("adapter_asa_changes", asa._selftest)):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                fn()
            ok = "selftest OK" in buf.getvalue()
        except (AssertionError, SystemExit) as e:
            ok = False
            buf.write(str(e))
        h.check(f"selftest cũ {name} vẫn đạt", ok, buf.getvalue()[-200:])


def _check_autopilot(h, tmp):
    with fakes.fake_root(tmp / "r_loops", project_env=CODE) as fr:
        _purge()
        import adapter_uac_autopilot as ap
        import family_change as fam
        import verifier_delta as vd
        sc = Sc(fakes.make_scenario(fr, days=DAYS, ga4_n_from_installs=False))
        _inject(sc)
        lines = _write_export(ap, sc)
        _write_changes(fr, sc)

        # --- bản xuất
        ex = ap.load_export(CODE, sc.start.isoformat(), sc.sc.as_of.isoformat())
        st = ap.LAST_STATS["export"]
        h.check("bản xuất: đọc đúng dòng của sản phẩm, bỏ PROPOSED", len(ex) == 8 and st["ignored_events"] == 1,
                f"{len(ex)} {st}")
        h.check("bản xuất: dòng sản phẩm khác bị bỏ + dòng hỏng được đếm",
                st["foreign_lines"] == 1 and st["bad_lines"] == 1, str(st))
        h.check("bản xuất: ngày = ngày tài khoản (UTC → múi giờ control)",
                ex[0]["_local"].date() == sc.day(20) and ex[0]["_local"].utcoffset() == timedelta(hours=7))
        try:
            from uac_autopilot import ledger as _ledger
            h.check("export_file khớp ledger.export_path", _ledger.export_path(CODE, "2026-09")
                    == ap.export_file(CODE, "2026-09"))
        except NotImplementedError:
            pass

        # --- collect
        raw = ap.collect(CODE, sc.start.isoformat(), sc.sc.as_of.isoformat())
        LS = dict(ap.LAST_STATS)
        units = vd.score_v1(fam.build_units(raw))
        by = {(u["campaign_id"], u["change_type"], u["date"]): u for u in units}
        u501 = by.get(("501", "tcpa", sc.day(30).isoformat()))
        u502 = by.get(("502", "budget", sc.day(65).isoformat()))
        u503 = by.get(("503", "tcpa", sc.day(95).isoformat()))
        u501b = by.get(("501", "budget", sc.day(100).isoformat()))
        u509 = by.get(("509", "status", sc.day(20).isoformat()))
        h.check("collect: đủ 5 unit (thang gộp, đợt chờ cửa sổ SAU bị hoãn)",
                len(units) == 5 and None not in (u501, u502, u503, u501b, u509)
                and LS["episodes_pending_post_window"] == 1, f"{len(units)} {sorted(by)} {LS.get('episodes_pending_post_window')}")
        need = {"unit_id", "source", "account", "campaign_id", "campaign", "market", "platform", "field_type",
                "change_type", "direction", "ts", "date", "date_end", "n_steps", "user", "old_value", "new_value",
                "ratio", "status", "tier", "features", "text"}
        h.check("unit: mang đủ cột chính của family_change.UNIT_COLS",
                all(need <= set(u) and need <= set(fam.UNIT_COLS) for u in units)
                and all(u["source"] == ap.SOURCE and u["user"] == "bot" for u in units))
        if u501:
            src = u501["features"].get("src") or {}
            h.check("thang ép tCPA 2 bước = MỘT unit luỹ kế (old đầu thang, new cuối thang)",
                    u501["n_steps"] == 2 and u501["old_value"] == 9.5 and u501["new_value"] == 8.58
                    and u501["date_end"] == sc.day(37).isoformat() and len(src.get("action_ids", [])) == 2, str(u501)[:300])
            h.check("unit: T1 — rule/actor/bằng chứng/kỳ vọng/phán quyết watch đi vào features.src",
                    src.get("rule_ids") == ["R6_PRESSURE"] and str(src.get("actor", "")).startswith(T.BOT_ACTOR_PREFIX)
                    and src.get("evidence") == {"cpi14": 9.0} and (src.get("expected") or {}).get("metric") == "CPI7"
                    and any(w.get("verdict") == "KEEP" for w in (src.get("watch") or {}).values()), str(src)[:300])
            f = u501["features"]
            h.check("501 thang −9,7%: lượng cấy −6% (+ nhiễu mẫu) → ε < 2, GIỮ, đối chứng organic+paid",
                    u501["status"] == "OK" and f.get("eps") is not None and 0.2 <= f["eps"] <= 1.8
                    and f.get("verdict") == "KEEP" and f.get("ctrl_kind") == "organic+paid", f"{u501['status']} {f}")
            h.check("501: thị trường/nền tảng lấy từ ô", u501["market"] == "M1" and u501["platform"] == "Android")
            h.check("501: kỳ vọng CPI7 được so với CPA sau", f.get("expect_hit") in (True, False), str(f))
        if u502:
            f = u502["features"]
            h.check("502 ngân sách +40%: CPR3 xấu ≥ 20% → CUT", u502["tier"] == "CUT"
                    and (f.get("cpr3_delta") or 0) > 0.2, f"{u502['tier']} {f}")
            h.check("502: ε ngân sách dương, < 1 (cấy 0,75 + nhiễu mẫu)", f.get("eps") is not None and 0.2 <= f["eps"] <= 1.0, str(f.get("eps")))
            h.check("502: change_event API của CHÍNH bot không bị tính là nhiễu chồng",
                    u502["status"] == "OK" and LS["change_events"]["own_bot"] >= 1, f"{u502['status']} {LS['change_events']}")
        if u503:
            f = u503["features"]
            h.check("503 tCPA −10%: lượng −45% → ε > 3,5 → HOÀN → CUT",
                    f.get("verdict") == "REVERT" and u503["tier"] == "CUT" and (f.get("eps") or 0) > 3.5, f"{u503['tier']} {f}")
            h.check("503: ô không có organic → đối chứng camp trả phí", f.get("ctrl_kind") == "paid", str(f.get("ctrl_kind")))
        if u501b:
            h.check("501 ngân sách ngày 100: người đổi tCPA ngày 105 → CONFOUNDED",
                    u501b["tier"] == "CONFOUNDED" and "khác:tcpa_up" in u501b.get("confounders", ""), u501b.get("confounders"))
        if u509:
            h.check("đổi trạng thái = REGIME, không chấm", u509["status"] == "REGIME" and u509["tier"] == "INSUFFICIENT")
        h.check("không mượn số: camp app sản phẩm khác không vào dữ liệu",
                all(u["campaign_id"] != "601" for u in units) and not any(k[1] == "601" for k in ap._bundle(CODE, ap.CONFIG)["series"]))
        h.check("conv_action: lượng đo bằng install (DOWNLOAD), không phải conversions tổng", LS["install_series"] >= 4,
                str(LS.get("install_series")))

        # --- placebo + nền nhiễu
        ph = ap.placebo_units(CODE, sc.start.isoformat())
        ok = [u for u in ph if u.get("status") == "OK"]
        axes = [vd.v1_axes(u) for u in ok]
        axes = [a for a in axes if a[2] is not None]
        med = lambda v: sorted(v)[len(v) // 2] if v else None  # noqa: E731
        me, mv = med([a[0] for a in axes]), med([a[1] for a in axes])
        h.check("placebo: đủ ngày giả có đối chứng (≥ 20)", len(axes) >= 20, str(len(axes)))
        h.check("placebo: hiệu ứng ≈ 0 (trung vị |trục giá|, |trục lượng| < 3%)",
                me is not None and abs(me) < 0.03 and abs(mv) < 0.03, f"{me} {mv}")
        p80 = lambda v: sorted(abs(x) for x in v)[int(0.8 * (len(v) - 1))] if v else None  # noqa: E731
        te, tv = p80([a[0] for a in axes]), p80([a[1] for a in axes])
        scored_ph = vd.score_v1(fam.build_units([{**u, "old_value": None, "new_value": None, "n_steps": 1,
                                                  "noise_cpa": te, "noise_vol": tv} for u in ph]))
        wc = sum(1 for u in scored_ph if u["tier"] in ("WIN", "CUT"))
        h.check("placebo: với ngưỡng = nhiễu nền (p80), WIN+CUT do nhiễu ≤ 25%", wc <= 0.25 * max(1, len(axes)),
                f"{wc}/{len(axes)} ngưỡng {te} {tv}")
        nf = LS["noise_floor"]
        h.check("nền nhiễu: đo từ ngày giả bằng trục v1, dưới sàn cứng",
                nf["n"] == len(axes) and (nf["cpa_p80"] is None or nf["cpa_p80"] < 0.10), str(nf))

        # --- measure: window/lag có hiệu lực
        cfg = ap.measure_config(7, 2)
        h.check("measure_config: window/lag ghi đè mọi loại", cfg["window_days"] == 7
                and set(cfg["lag_days"].values()) == {2} and ap.CONFIG["window_days"] == 14)
        with contextlib.redirect_stdout(io.StringIO()):
            mu = ap.measure(CODE, sc.day(90).isoformat(), window=7, lag=2)
        h.check("measure autopilot: cửa sổ 7 ngày thật sự dùng (pre_days ≤ 7) + có chấm v1",
                mu and all((u.get("pre_days") or 0) <= 7 for u in mu) and all("v" in u["features"] for u in mu),
                str([(u["campaign_id"], u.get("pre_days")) for u in (mu or [])]))

        # --- nguồn API + sổ cho context người
        import adapter_google_ads_changes as ga
        graw = ga.collect(CODE, sc.start.isoformat(), sc.sc.as_of.isoformat())
        GS = dict(ga.LAST_STATS)
        h.check("change--google-ads: đọc sổ bot (T1) + change_events API",
                GS["events_ledger"] == 7 and GS["events_api"] >= 4, str({k: GS.get(k) for k in ("events_ledger", "events_api", "events_ui")}))
        h.check("change--google-ads: bước bot KHÔNG thành unit ở context người; API trùng bot bị khử",
                all(u["user"] != "bot" for u in graw) and GS["events_dup_dropped"].get("api", 0) >= 1, str(GS["events_dup_dropped"]))
        g7 = ga.collect(CODE, sc.start.isoformat(), sc.sc.as_of.isoformat(), ga.measure_config(7, 2))
        h7 = [u for u in g7 if u["campaign_id"] == "501" and u["change_type"] == "tcpa"]
        h14 = [u for u in graw if u["campaign_id"] == "501" and u["change_type"] == "tcpa"]
        h.check("change--google-ads: window/lag có hiệu lực (14 ngày: chờ SAU; 7 ngày: đo được, nhiễu bởi bước bot)",
                not h14 and len(h7) == 1 and h7[0]["pre_days"] <= 7 and h7[0]["status"] == "CONFOUNDED"
                and "budget_up" in h7[0]["confounders"], str(h7)[:300])

        # --- lỗi rõ khi thiếu khai báo
        def _no_ctl():
            ap.load_export(fakes.FAKE_OTHER_CODE, "2026-01-01", "2026-12-31")
        h.raises("sản phẩm chưa có control → dừng rõ, không mượn", SystemExit, _no_ctl)
        _purge()


def _check_registry_and_loop(h, tmp):
    with fakes.fake_root(tmp / "r_reg", project_env=CODE) as fr:
        _purge()
        import adapter_uac_autopilot as ap
        sc = Sc(fakes.make_scenario(fr, days=DAYS, ga4_n_from_installs=False))
        _inject(sc)
        _write_export(ap, sc)
        _write_changes(fr, sc)
        reg = ap.registry_path(CODE)
        reg.parent.mkdir(parents=True, exist_ok=True)
        reg.write_text(json.dumps([{"id": "change--google-ads--all", "family": "change", "verifier": "delta",
                                    "adapter": "google_ads_changes", "project": CODE, "gate_level": "yellow"}],
                                  ensure_ascii=False, indent=2), encoding="utf-8")
        r1 = ap.register_context(CODE)
        data = json.loads(reg.read_text(encoding="utf-8"))
        e = next((x for x in data if x["id"] == ap.CONTEXT_ID), {})
        h.check("đăng ký: thêm context autopilot, giữ context cũ", r1["changed"] and len(data) == 2
                and data[0]["id"] == "change--google-ads--all")
        h.check("đăng ký: family change · verifier delta_v1 · adapter uac_autopilot · playbook theo sản phẩm · gate vàng",
                e.get("family") == "change" and e.get("verifier") == "delta_v1" and e.get("adapter") == "uac_autopilot"
                and e.get("playbook_scope") == "product" and e.get("gate_level") == "yellow" and e.get("project") == CODE)
        h.check("đăng ký: chạy lại không đổi gì (idempotent)", not ap.register_context(CODE)["changed"])
        data[1]["gate_level"] = "green"
        data[1]["verifier"] = "delta"
        reg.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        r3 = ap.register_context(CODE)
        e3 = r3["entry"]
        h.check("đăng ký: cài lại sửa khoá kỹ thuật nhưng GIỮ gate người đã đặt",
                r3["changed"] and e3["verifier"] == "delta_v1" and e3["gate_level"] == "green")
        h.raises("đăng ký: sản phẩm chưa bật autopilot → lỗi", T.ConfigError, ap.register_context,
                 fakes.FAKE_OTHER_CODE)
        h.raises("đăng ký: mã chưa khai → lỗi", T.ConfigError, ap.register_context, "QQ")
        data = json.loads(reg.read_text(encoding="utf-8"))
        data[1]["gate_level"] = "yellow"
        reg.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

        # --- vòng loop.py trong gốc giả
        import context_registry
        import core
        import loop
        e, fam, ver, ad, paths = context_registry.resolve(ap.CONTEXT_ID)
        h.check("context_registry: resolve ra family_change + verifier_delta_v1 + adapter_uac_autopilot",
                fam.__name__ == "family_change" and ver.__name__ == "verifier_delta_v1" and ad.__name__ == "adapter_uac_autopilot"
                and ver.VERSION == "delta-v1")
        h.check("core: thư mục + playbook nằm trong nhà sản phẩm giả",
                str(paths["dir"].resolve()).startswith(str(Path(fr.root).resolve()))
                and paths["playbook"].parent == paths["dir"])
        ns = argparse.Namespace(context=ap.CONTEXT_ID, project=None, start=sc.start.isoformat(),
                                end=sc.sc.as_of.isoformat(), market=None, language=None, top=15)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            loop.cmd_run(ns)
            # cmd_audit / cmd_apply in đường dẫn tương đối theo gốc repo THẬT (core.ROOT) → trong gốc giả gọi đúng
            # phần lõi của hai lệnh (family.audit / family.apply_worksheet) rồi ghi như lệnh làm.
            rows0 = core.read_ledger(paths)
            paths["verifier_health"].write_text(fam.audit(ap.CONTEXT_ID, rows0, ver, ad, paths, CODE), encoding="utf-8")
            md, _ncut, _ngrp = fam.apply_worksheet(rows0, ap.CONTEXT_ID, "playbook.md")
            (paths["dir"] / "apply_worksheet.md").write_text(md, encoding="utf-8")
        rows = core.read_ledger(paths)
        tiers = {r["tier"] for r in rows}
        h.check("loop run: ledger có unit autopilot đã chấm v1 (features.eps)",
                len(rows) == 5 and {"CUT", "CONFOUNDED"} <= tiers
                and any(json.loads(r["features"]).get("eps") is not None for r in rows), f"{len(rows)} {tiers}")
        agg = json.loads(paths["agg"].read_text(encoding="utf-8"))
        h.check("loop run: aggregates v1 + thống kê thu thập", agg.get("_all", {}).get("verifier") == "delta-v1"
                and "rule|R6_PRESSURE" in agg and agg.get("_collect", {}).get("source") == ap.SOURCE)
        again = ver.score([dict(r) for r in rows])
        h.check("loop run: chấm lại ledger ra cùng bậc (tái lập)", [u["tier"] for u in again] == [r["tier"] for r in rows])
        vh = paths["verifier_health"].read_text(encoding="utf-8") if paths["verifier_health"].exists() else ""
        h.check("loop audit: verifier_health có phần nhiễu nền ngày giả, ghi delta-v1",
                "delta-v1" in vh and "Ngày giả chấm được" in vh, vh[:200])
        h.check("loop apply: phiếu gợi ý ghi được", (paths["dir"] / "apply_worksheet.md").exists())
        _purge()


def _check_real_export(h, tmp):
    """Khớp giao diện với ledger thật: ledger.append → ledger.export_sanitized → adapter đọc ra đúng bước + phán quyết."""
    with fakes.fake_root(tmp / "r_export", project_env=CODE):
        _purge()
        from uac_autopilot import ledger
        import adapter_uac_autopilot as ap
        key = fakes.FAKE_SECRET_KEYS["ledger"]
        now = datetime(2026, 10, 1, 3, tzinfo=timezone.utc)
        step = {k: v for k, v in _line(0, now.date(), "EXECUTED", f"GA-{CODE}-20261001-01", "501", "target_cpa",
                                        9.5, 9.03, "R6_PRESSURE").items() if k not in ("seq", "ts")}
        try:
            ledger.append(CODE, step, key=key, now=now)
            ledger.append(CODE, {"event": "WATCH_RESULT", "action_id": step["action_id"], "actor": "system",
                                 "detail": {"verdict": "MARGINAL", "eval_day": 7, "eps": 2.4}},
                          key=key, now=now + timedelta(days=8))
            path = ledger.export_sanitized(CODE, "2026-10", key=key)
        except NotImplementedError:
            _purge()
            return
        h.check("bản xuất thật: đúng đường dẫn adapter đọc", path == ap.export_file(CODE, "2026-10"))
        ex = ap.load_export(CODE, "2026-09-01", "2026-10-31")
        steps, watch, _rolled, _sk = ap._bot_events(ex)
        h.check("bản xuất thật: adapter đọc ra 1 bước tCPA giảm + phán quyết BIÊN của watch",
                len(steps) == 1 and steps[0]["type"] == "tcpa" and steps[0]["direction"] == "down"
                and steps[0]["old"] == 9.5 and watch.get(step["action_id"], [{}])[-1].get("verdict") == "MARGINAL",
                f"{steps} {dict(watch)}")
        _purge()


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("loops")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        _purge()
        h.guarded("delta-v0 hồi quy", lambda: _check_v0(h))
        h.guarded("delta-v1 hàm thuần", lambda: _check_v1_pure(h))
        h.guarded("phân loại change_event API", lambda: _check_api_classify(h))
        h.guarded("selftest cũ của adapter change", lambda: _check_legacy_selftests(h))
        h.guarded("adapter autopilot trên sản phẩm giả", lambda: _check_autopilot(h, tmp))
        h.guarded("đăng ký context + vòng loop.py", lambda: _check_registry_and_loop(h, tmp))
        h.guarded("khớp bản xuất ledger thật", lambda: _check_real_export(h, tmp))
        _purge()
    return h.result()


if __name__ == "__main__":
    import shutil
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    _t = Path(tempfile.mkdtemp(prefix="uac_selftest_loops_"))
    try:
        _r = run(_t)
    finally:
        shutil.rmtree(_t, ignore_errors=True)
    for _f in _r.failures:
        print("  ✗", _f)
    print(f"loops: {_r.passed}/{_r.total}")
    sys.exit(0 if _r.passed == _r.total else 1)
