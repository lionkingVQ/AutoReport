"""selftest_ch_gate — cổng toàn vẹn change_history (gọi từ nhóm data).

Sự cố 11/11/2026: cổng đọc ngày trong TÊN file change history, mà puller đặt tên theo ngày của thay đổi CUỐI → tài khoản
yên > 2 ngày là cổng trượt mãi, kể cả ngay sau lượt kéo đã đối chiếu khớp. Nay cổng = độ phủ ĐÃ CHỨNG MINH của đúng org
sản phẩm: max(ngày cuối trong tên file của chính tài khoản, covered_to của sổ độ phủ khi mục đáng tin).
fake_data đặt tên file như puller thật (ngày sự kiện, thay đổi cuối ở as_of-3 → yên 5 ngày tới hôm nay)."""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from asa_autopilot import fakes
from asa_autopilot._selftests import Harness

CODE, ORG = fakes.FAKE_CODE, fakes.FAKE_ORG
D = date(2026, 6, 22)


def _entry(covered_to: date, *, org: str | None = ORG, status: str | None = "OK", last_run: str | None = None) -> dict:
    e: dict = {"covered_from": (covered_to - timedelta(days=180)).isoformat(), "covered_to": covered_to.isoformat(),
               "last_run": last_run or f"{covered_to.isoformat()}T05:00:00+00:00"}
    if org is not None:
        e["org_id"] = org
    if status is not None:
        e["status"] = status
    return e


def _f(acct: str, a: date, b: date, tag: str = "") -> Path:
    from asa_autopilot import paths
    return paths.asa_raw_dir(CODE) / f"asa_change_history_{acct}_{CODE}_{a.isoformat()}_{b.isoformat()}{tag}.csv"


def _cov(ledger, files: list[Path], **kw):
    from asa_autopilot import facts, paths
    lp = paths.change_history_ledger()
    lp.parent.mkdir(parents=True, exist_ok=True)
    if ledger is None:
        if lp.exists():
            lp.unlink()
    else:
        lp.write_text(ledger if isinstance(ledger, str) else json.dumps(ledger), encoding="utf-8")
    return facts.change_history_coverage(ORG, files, **kw)


def _unit(h: Harness, tmp: Path) -> None:
    from asa_autopilot import facts
    with fakes.fake_root(tmp / "ch_unit"):
        end, why = _cov({ORG: _entry(D)}, [])
        h.check("ch: sổ khớp, không file (tài khoản chưa từng sửa) → phủ tới covered_to", end == D, why)
        end, why = _cov({ORG: _entry(D - timedelta(days=4))}, [_f(ORG, D - timedelta(days=30), D - timedelta(days=1))])
        h.check("ch: lấy bằng chứng MUỘN hơn giữa sổ và tên file của chính tài khoản", end == D - timedelta(days=1), why)
        end, why = _cov({ORG: _entry(D, org="999999")}, [_f(ORG, D, D)])
        h.check("ch: mục sổ trùng số orgId nhưng khai org KHÁC → không tài khoản nào của org (file tươi không cứu)",
                end is None and "999999" in why, why)
        end, why = _cov({ORG: _entry(D - timedelta(days=5))}, [_f("173", D, D)])
        h.check("ch: file tươi của tài khoản Apple Ads KHÁC không tính", end == D - timedelta(days=5), why)
        end, why = _cov({ORG: _entry(D), "7" + ORG: _entry(D - timedelta(days=4))}, [])
        h.check("ch: hai tài khoản cùng org, một cũ → tài khoản phủ ngắn nhất quyết định", end == D - timedelta(days=4),
                why)
        end, why = _cov({"7" + ORG: _entry(D - timedelta(days=5))}, [_f(ORG, D, D)])
        h.check("ch: sổ nối tài khoản ≠ orgId bằng org_id → chỉ tài khoản đó tính (file tài khoản trùng số bị bỏ)",
                end == D - timedelta(days=5), why)
        end, why = _cov({ORG: _entry(D, org=None, status=None)}, [_f(ORG, D - timedelta(days=9), D - timedelta(days=1))])
        h.check("ch: sổ cũ chưa org_id/status → sổ không tính, file của tài khoản trùng số org vẫn tính",
                end == D - timedelta(days=1) and "org_id" in why, why)
        end, why = _cov({"7" + ORG: _entry(D, org=None, status=None)}, [])
        h.check("ch: mục sổ cũ của tài khoản ≠ orgId (không org_id) → không chứng minh gì", end is None, why)
        end, why = _cov({ORG: _entry(D - timedelta(days=5))},
                        [_f(ORG, D, D, f"_{facts.CH_UNRECONCILED_TAG}")])
        h.check("ch: file của lượt CHƯA khớp (nhãn) không làm bằng chứng", end == D - timedelta(days=5), why)
        end, why = _cov({ORG: _entry(D, status="GAP")}, [])
        h.check("ch: mục status ≠ OK → không tin", end is None and "status" in why, why)
        end, why = _cov({ORG: _entry(D, last_run=f"{(D - timedelta(days=2)).isoformat()}T05:00:00+00:00")}, [])
        h.check("ch: covered_to sau ngày last_run (vô lý) → không tin", end is None and "vô lý" in why, why)
        end, why = _cov({ORG: {**_entry(D), "covered_to": "hôm nay"}}, [])
        h.check("ch: covered_to không phải ngày → không tin", end is None, why)
        end, why = _cov("{hỏng", [_f(ORG, D, D)])
        h.check("ch: sổ hỏng → None (đọc lỗi = từ chối), kể cả có file tươi", end is None and "không đọc được" in why,
                why)
        end, why = _cov(None, [])
        h.check("ch: không sổ, không file → None", end is None and "thiếu sổ" in why, why)
        end, why = _cov(None, [_f(ORG, D - timedelta(days=9), D)])
        h.check("ch: không sổ → file của tài khoản trùng số org vẫn tính (như trước)", end == D, why)
        # ASA-5: độ phủ phải LIỀN MẠCH qua cửa sổ đóng băng vì người sửa (need_from)
        need = D - timedelta(days=14)
        end, why = _cov({ORG: _entry(D)}, [], need_from=need)
        h.check("ch: lượt kéo hằng ngày (covered_from sâu 180 ngày) + need_from 14 ngày → vẫn ĐẠT", end == D, why)
        end, why = _cov({ORG: {**_entry(D), "covered_from": need.isoformat()}}, [], need_from=need)
        h.check("ch: covered_from đúng bằng need_from → ĐẠT (biên)", end == D, why)
        gap = {**_entry(D), "covered_from": (D - timedelta(days=2)).isoformat()}
        end, why = _cov({ORG: gap}, [_f(ORG, D, D)], need_from=need)
        h.check("ch: sổ bắt đầu lại sau lỗ (covered_from 2 ngày trước) → None, tên file tươi KHÔNG cứu, nói rõ lỗ",
                end is None and "LIỀN MẠCH" in why and need.isoformat() in why, why)
        end, why = _cov({ORG: gap}, [], need_from=None)
        h.check("ch: không đòi need_from → hành vi cũ (chỉ covered_to)", end == D, why)
        end, why = _cov({ORG: _entry(D), "7" + ORG: gap}, [], need_from=need)
        h.check("ch: hai tài khoản cùng org, một có lỗ → cả org trượt", end is None, why)


def _facts(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config, fake_data
    from asa_autopilot import facts as F
    as_of = date(2026, 6, 20)
    now_d = as_of + timedelta(days=2)

    def load(name: str, **knobs):
        from datetime import datetime, timezone
        with fakes.fake_root(tmp / name) as fr:
            sc = fake_data.make_scenario(fr, as_of=as_of, **knobs)
            b = config.load_bundle(CODE, now=datetime(2026, 6, 22, 10, 0, tzinfo=timezone.utc))
            return sc, F.load_facts(b, as_of=as_of)

    sc, f = load("ch_quiet")
    g = f.integrity["change_history"]
    last = date.fromisoformat(g.get("last_change") or "1900-01-01")
    h.check("ch facts: tài khoản yên 5 ngày + sổ khớp hôm nay → cổng ĐẠT (sự cố 11/11)",
            g["ok"] and g.get("covered_to") == now_d.isoformat() and f.integrity_ok, json.dumps(g, ensure_ascii=False))
    h.check("ch facts: kịch bản có tên file theo ngày sự kiện, cũ hơn trần trễ (cổng chỉ-tên-file sẽ trượt)",
            (now_d - last).days > 2 and Path(sc["files"]["change_history"]).name.endswith(f"_{last.isoformat()}.csv"),
            str(g.get("last_change")))
    hrow = f.changes[f.changes["modified_by"] == sc["human_edit"]["modified_by"]]
    brow = f.changes[f.changes["modified_by"] == sc["bot_user"]]
    h.check("ch facts: vẫn đọc đủ thay đổi người + bot", len(hrow) == 1 and len(brow) == 1, f"{len(hrow)}/{len(brow)}")

    _sc, f = load("ch_no_file", drop_change_history_file=True)
    h.check("ch facts: sổ khớp, không file thay đổi nào → cổng đạt, bảng thay đổi rỗng",
            f.integrity["change_history"]["ok"] and len(f.changes) == 0, f.integrity["change_history"]["detail"])
    for name, knobs, label in (
            ("ch_stale", {"change_history_ledger_age_days": 3}, "sổ phủ tới 3 ngày trước"),
            ("ch_legacy", {"change_history_ledger": "legacy"}, "sổ cũ chưa org_id/status"),
            ("ch_not_ok", {"change_history_ledger": "not_ok"}, "mục sổ chưa khớp"),
            ("ch_no_ledger", {"change_history_ledger": None}, "thiếu sổ, chỉ có file cũ"),
            ("ch_hole", {"change_history_ledger_depth_days": 2},
             "sổ chỉ phủ liền mạch 2 ngày (lượt `--days 2` sau lỗ) — lỗ trong cửa sổ đóng băng 14 ngày"),
            ("ch_none", {"drop_change_history": True}, "thiếu cả file lẫn sổ")):
        _sc, f = load(name, **knobs)
        h.check(f"ch facts: tài khoản yên + {label} → cổng TRƯỢT, _ok False",
                not f.integrity["change_history"]["ok"] and not f.integrity_ok,
                f.integrity["change_history"]["detail"])
    _sc, f = load("ch_hole_old", change_history_ledger_depth_days=20)
    h.check("ch facts: lỗ đã trôi ra ngoài cửa sổ đóng băng (sổ liền mạch 20 ngày ≥ 14) → cổng ĐẠT",
            f.integrity["change_history"]["ok"], f.integrity["change_history"]["detail"])


def _puller(h: Harness) -> None:
    import asa_change_history_pull as P
    from asa_autopilot import facts, paths
    h.check("ch: tên sổ độ phủ engine đọc = tên puller ghi", paths.CHANGE_HISTORY_LEDGER == P.LEDGER_FILE)
    h.check("ch: nhãn lượt chưa khớp engine bỏ = nhãn puller gắn", facts.CH_UNRECONCILED_TAG == P.UNRECONCILED_TAG)
    p, t, fails = P.selftest_checks()
    h.check(f"ch: puller tự kiểm offline ({p}/{t}: 0 thay đổi → sổ org_id+OK, lượt chưa khớp gắn nhãn, chỉ dựng chìa "
            "của org --orgs)", p == t and t > 0, "; ".join(fails))


def checks(h: Harness, tmp: Path) -> None:
    _unit(h, tmp)
    _facts(h, tmp)
    _puller(h)
