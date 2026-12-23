"""selftest_ctype — LOẠI CAMP (gọi từ nhóm data): suy theo CẤU TRÚC snapshot, control.campaign_types, mã băm phân loại.

Quy ước chủ sở hữu 11/11/2026: tên (taxonomy) không cho ra loại → suy TẤT ĐỊNH từ cấu trúc snapshot cài đặt có ngày
(brand chủ, đối thủ/app anh em, kiểu khớp, Search Match); loại suy được dùng như loại khai; người sửa theo campaign id ở
control.campaign_types (băm cùng control, thắng cả tên lẫn suy cấu trúc). Taxonomy tên + brand_tokens nằm trong mã
băm control. Snapshot thiếu/cũ → UNKNOWN (fail-closed). Đối soát funnel (A7) theo đúng loại facts đã ghi.
Sản phẩm giả ZZ (brand 'zzapp'), app anh em YY ('yyapp'), đối thủ 'rivalco', thị trường M1/M2 — offline."""
from __future__ import annotations

import csv
import json
import random
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

from asa_autopilot import fakes, fake_data
from asa_autopilot import model as M
from asa_autopilot._selftests import Harness

UTC = timezone.utc
AS_OF = date(2026, 6, 20)
NOW = datetime(2026, 6, 22, 10, 0, tzinfo=UTC)
CODE, SIB = fakes.FAKE_CODE, fakes.FAKE_SIBLING
CT = M.CampaignType
STRUCT_KEYS = ("enabled", "snapshot_max_age_days", "min_keywords", "brand_min_share", "owner_mix_max_share",
               "competitor_min_share", "discovery_min_share", "generic_min_share")


def checks(h: Harness, tmp: Path) -> None:
    _pure(h, tmp)
    _policy_control(h, tmp)
    _facts(h, tmp)
    _funnel_unit(h)
    _hash(h, tmp)
    _surface(h, tmp)


# ----------------------------------------------------------------------------------------------- tiện ích
def _ag(agid: str, *, status: str = "ENABLED", sm: bool = False, deleted: bool = False) -> dict:
    return {"level": "adgroup", "campaign_id": "9", "adgroup_id": agid, "status": status, "search_match": str(sm),
            "deleted": str(deleted)}


def _kw(agid: str, text: str, mt: str = "EXACT", *, status: str = "ENABLED", deleted: bool = False,
        level: str = "keyword") -> dict:
    return {"level": level, "campaign_id": "9", "adgroup_id": agid, "keyword": text, "name": text, "match_type": mt,
            "status": status, "deleted": str(deleted)}


def _load(fr, **knobs):
    from asa_autopilot import config, facts
    sc = fake_data.make_scenario(fr, as_of=AS_OF, **knobs)
    b = config.load_bundle(CODE, now=NOW)
    return sc, b, facts.load_facts(b, as_of=AS_OF)


def _add_keywords(sc: dict, rows: list[tuple[str, str, str]], cid: str = "2003", agid: str = "20031") -> None:
    """Thêm dòng từ khoá vào snapshot giả của kịch bản (chỉ cấu trúc — không đổi số chi)."""
    p = Path(sc["files"]["snapshot"])
    with p.open(encoding="utf-8-sig", newline="") as fh:
        data = list(csv.DictReader(fh))
    for kid, text, mt in rows:
        data.append({"level": "keyword", "campaign_id": cid, "adgroup_id": agid, "keyword_id": kid, "name": text,
                     "keyword": text, "match_type": mt, "status": "ENABLED", "bid": "0.8", "currency": "USD",
                     "market": "M2", "deleted": "False"})
    from asa_autopilot import facts as F
    with p.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=F.SNAPSHOT_COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in data:
            w.writerow({k: r.get(k, "") for k in F.SNAPSHOT_COLUMNS})


EXTRA_EXACT = [("300091", "xx sentences", "EXACT"), ("300092", "xx listening", "EXACT")]


def _reload(b):
    from asa_autopilot import facts
    return facts.load_facts(b, as_of=AS_OF)


# ----------------------------------------------------------------------------------------------- hàm thuần
def _pure(h: Harness, tmp: Path) -> None:
    from asa_autopilot import facts as F
    with fakes.fake_root(tmp / "ctype_pure"):
        from asa_autopilot import config, diagnose as D
        br = D.load_brands(CODE)
        sc = config.load_policy(CODE)["classification"]["structural"]

        def inf(rows, cfg=None):
            return F.infer_ctype_structural(rows, br, cfg if cfg is not None else sc)

        gen = [_ag("1"), _kw("1", "learn xx"), _kw("1", "xx words"), _kw("1", "xx grammar")]
        ct, det = inf(gen)
        h.check("cấu trúc: 3 từ khoá EXACT chung, Search Match tắt → GENERIC (exact 100%)",
                ct == CT.GENERIC and det["shares"]["exact"] == 1.0 and det["basis"] == "enabled", str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "xx", "BROAD"), _kw("1", "xx app", "BROAD"), _kw("1", "xx study", "BROAD")])
        h.check("cấu trúc: 3 từ khoá BROAD → DISCOVERY", ct == CT.DISCOVERY, str((ct, det)))
        ct, det = inf([_ag("1", sm=True)])
        h.check("cấu trúc: một ad group bật Search Match, 0 từ khoá (Discovery chuẩn của Apple) → DISCOVERY",
                ct == CT.DISCOVERY and det["shares"]["discovery"] == 1.0, str((ct, det)))
        ct, det = inf([_ag("1", sm=True), _kw("1", "xx a"), _kw("1", "xx b"), _kw("1", "xx c")])
        h.check("cấu trúc: từ khoá EXACT ở ad group bật Search Match tính là khám phá → DISCOVERY",
                ct == CT.DISCOVERY, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "zzapp"), _kw("1", "zzapp dictionary"), _kw("1", "zzapp xx")])
        h.check("cấu trúc: từ khoá brand chủ (brand_tokens/alias của ZZ) → BRAND", ct == CT.BRAND, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "zzapp"), _kw("1", "learn xx"), _kw("1", "xx words"), _kw("1", "xx test")])
        h.check("cấu trúc: 1/4 brand chủ lẫn từ khoá chung → UNKNOWN 'lẫn brand chủ'",
                ct == CT.UNKNOWN and "lẫn brand chủ" in det.get("why", ""), str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "rivalco"), _kw("1", "rivalco xx"), _kw("1", "yyapp"), _kw("1", "learn xx")])
        h.check("cấu trúc: đối thủ + app anh em 3/4 → COMPETITOR", ct == CT.COMPETITOR
                and det["shares"]["foreign"] == 0.75, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "xx a", "BROAD"), _kw("1", "xx b", "BROAD"), _kw("1", "xx c"),
                       _kw("1", "xx d")])
        h.check("cấu trúc: 2 BROAD + 2 EXACT → UNKNOWN 'cấu trúc lẫn'",
                ct == CT.UNKNOWN and "cấu trúc lẫn" in det.get("why", ""), str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "xx a"), _kw("1", "xx b")])
        h.check("cấu trúc: chỉ 2 từ khoá → UNKNOWN '< 3 từ khoá'",
                ct == CT.UNKNOWN and "< 3 từ khoá" in det.get("why", ""), str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "xx a"), _kw("1", "xx b"), _ag("2", sm=True)])
        h.check("cấu trúc: 2 từ khoá + ad group Search Match trống → vẫn UNKNOWN (dưới min_keywords, không phải "
                "Discovery thuần)", ct == CT.UNKNOWN, str((ct, det)))
        mixed = [_ag("1", status="PAUSED"), _kw("1", "xx p", "BROAD"), _kw("1", "xx q", "BROAD"),
                 _kw("1", "xx r", "BROAD"), _kw("1", "xx s", "BROAD"), _ag("2"), _kw("2", "learn xx"),
                 _kw("2", "xx words"), _kw("2", "xx grammar"), _kw("2", "xx del", "BROAD", deleted=True),
                 _kw("2", "xx neg", "BROAD", level="negative"), _kw("2", "xx neg2", "BROAD", level="negative")]
        ct, det = inf(mixed)
        h.check("cấu trúc: ad group TẠM DỪNG đầy BROAD bị bỏ; từ khoá đã xoá + negative không tính → GENERIC",
                ct == CT.GENERIC and det["keywords"] == 3 and det["adgroups"] == 1, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "xx a"), _kw("1", "xx b", status="PAUSED"), _kw("1", "xx c", status="PAUSED")])
        h.check("cấu trúc: < 3 từ khoá đang bật → UNKNOWN; từ khoá tạm dừng KHÔNG được đếm bù (ASA-3)",
                ct == CT.UNKNOWN and det["basis"] == "enabled" and det["keywords"] == 1 and det["paused_keywords"] == 2
                and "đang bật" in det.get("why", ""), str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "rivalco speak"), _kw("1", "xx a", status="PAUSED"),
                       _kw("1", "xx b", status="PAUSED")])
        h.check("cấu trúc: 1 từ khoá ĐỐI THỦ đang bật + 2 từ khoá chung tạm dừng → UNKNOWN (không thành GENERIC rồi bị "
                "tăng bid)", ct == CT.UNKNOWN and det["keywords"] == 1, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "zzapp learn")] + [_kw("1", f"xx p{i}", status="PAUSED") for i in range(6)])
        h.check("cấu trúc: 1 từ khoá BRAND CHỦ đang bật + 6 từ khoá chung tạm dừng → UNKNOWN (tỉ phần brand chủ không bị "
                "từ khoá tạm dừng pha loãng)", ct == CT.UNKNOWN and det["keywords"] == 1, str((ct, det)))
        ct, det = inf([_ag("1"), _kw("1", "learn xx"), _kw("1", "xx words"), _kw("1", "xx grammar"),
                       _kw("1", "rivalco", status="PAUSED"), _kw("1", "zzapp", status="PAUSED")])
        h.check("cấu trúc: 3 từ khoá chung đang bật + brand/đối thủ TẠM DỪNG → GENERIC theo đúng thứ đang chạy, tỉ phần "
                "chỉ trên từ khoá đang bật", ct == CT.GENERIC and det["shares"]["exact"] == 1.0
                and det["paused_keywords"] == 2, str((ct, det)))
        ct, det = inf([_ag("1", sm=True), _kw("1", "xx a", status="PAUSED"), _kw("1", "xx b", status="PAUSED")])
        h.check("cấu trúc: ad group bật Search Match chỉ còn từ khoá tạm dừng → Discovery thuần của Apple (DISCOVERY)",
                ct == CT.DISCOVERY and det["shares"]["discovery"] == 1.0, str((ct, det)))
        h.check("cấu trúc: căn cứ đọc được nói rõ số từ khoá đang bật + số tạm dừng bị bỏ",
                "3 từ khoá đang bật (bỏ 2 từ khoá tạm dừng)" in F.structure_basis(
                    inf([_ag("1"), _kw("1", "learn xx"), _kw("1", "xx words"), _kw("1", "xx grammar"),
                         _kw("1", "rivalco", status="PAUSED"), _kw("1", "zzapp", status="PAUSED")])[1]))
        ct, det = F.infer_ctype_structural(gen, None, sc)
        h.check("cấu trúc: không nạp được brand (None) → UNKNOWN", ct == CT.UNKNOWN and "brand" in det["why"])
        ct, det = inf([])
        h.check("cấu trúc: snapshot không có dòng của camp → UNKNOWN", ct == CT.UNKNOWN and "không có camp" in det["why"])
        big = mixed + [_ag("3", sm=True), _kw("2", "rivalco"), _kw("2", "zzapp")]
        base = inf(big)
        same = True
        rnd = random.Random(7)
        for _ in range(5):
            sh = list(big)
            rnd.shuffle(sh)
            same = same and inf(sh) == base
        h.check("cấu trúc: tất định — đảo thứ tự dòng 5 lần cho cùng (loại, tỉ phần)", same, str(base))
        tight = {**sc, "generic_min_share": 0.95}
        h.check("cấu trúc: ngưỡng generic siết 0,95 → camp 3/4 exact về UNKNOWN",
                inf([_ag("1"), _kw("1", "a xx"), _kw("1", "b xx"), _kw("1", "c xx"), _kw("1", "d xx", "BROAD")], tight)[0]
                == CT.UNKNOWN)
        h.check("cấu trúc: STRUCT_DEFAULTS đủ đúng bộ khoá của policy (không khoá thừa/thiếu)",
                set(F.STRUCT_DEFAULTS) == set(STRUCT_KEYS) == {k for k in sc if not k.startswith("_")}, str(sorted(sc)))


# ----------------------------------------------------------------------------------------------- policy + control
def _policy_control(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config
    real = json.loads((fakes.REAL_ROOT / "config" / M.POLICY_FILE).read_text(encoding="utf-8-sig"))
    st = ((real.get("_default") or {}).get("classification") or {}).get("structural") or {}
    h.check("policy _default.classification.structural bật, ngưỡng mặc định (3 từ khoá, 0,8/0,2/0,6, snapshot ≤ 7 ngày)",
            st.get("enabled") is True and st.get("min_keywords") == 3 and st.get("brand_min_share") == 0.8
            and st.get("owner_mix_max_share") == 0.2 and st.get("snapshot_max_age_days") == 7
            and all(st.get(k) == 0.6 for k in ("competitor_min_share", "discovery_min_share", "generic_min_share")),
            str(st))
    keys = [k for k in st if not k.startswith("_")]
    h.check("mọi khoá classification.structural có luật siết đăng ký tường minh (TIGHTEN_RULES)",
            keys and all(f"classification.structural.{k}" in config.TIGHTEN_RULES for k in keys),
            str([k for k in keys if f"classification.structural.{k}" not in config.TIGHTEN_RULES]))
    with fakes.fake_root(tmp / "ctype_policy") as fr:
        pol = fr.load_policy()
        for label, blk, ok in (("tắt suy cấu trúc", {"enabled": False}, True),
                               ("generic_min_share 0,7 (siết)", {"generic_min_share": 0.7}, True),
                               ("snapshot_max_age_days 3 (siết)", {"snapshot_max_age_days": 3}, True),
                               ("min_keywords 1 (nới)", {"min_keywords": 1}, False),
                               ("owner_mix_max_share 0,5 (nới)", {"owner_mix_max_share": 0.5}, False),
                               ("brand_min_share 0,5 (nới)", {"brand_min_share": 0.5}, False),
                               ("snapshot_max_age_days 30 (nới)", {"snapshot_max_age_days": 30}, False),
                               ("khoá lạ", {"use_spend": True}, False)):
            p2 = json.loads(json.dumps(pol))
            p2[CODE] = {"classification": {"structural": blk}}
            fr.write_policy(p2)
            if ok:
                try:
                    m = config.load_policy(CODE)
                    good = all(m["classification"]["structural"][k] == v for k, v in blk.items())
                except M.ConfigError as e:
                    good = False
                    label += f" — ném {e}"
                h.check(f"policy ZZ: khối classification {label} → nhận", good)
            else:
                h.raises(f"policy ZZ: khối classification {label} → ConfigError", M.ConfigError, config.load_policy,
                         CODE)
        fr.write_policy(pol)
        base = fakes.sample_control()
        for label, val in (("không phải object", ["2003"]), ("giá trị UNKNOWN", {"2003": "UNKNOWN"}),
                           ("giá trị lạ", {"2003": "OTHER"}), ("khoá không phải campaign id", {"M2_ZZ_misc": "GENERIC"})):
            fr.write_control({**base, "campaign_types": val})
            h.raises(f"control.campaign_types {label} → ConfigError", M.ConfigError, config.load_control, CODE)
        fr.write_control({**base, "campaign_types": {"_note": "người sửa loại camp", "2003": "generic",
                                                     "1002": "BRAND"}})
        try:
            c = config.load_control(CODE)
            from asa_autopilot import facts as F
            got = F.control_campaign_types(c)
        except M.ConfigError as e:
            got = {"lỗi": str(e)}
        h.check("control.campaign_types hợp lệ (chú thích '_…', chữ thường) → {id: loại}",
                got == {"2003": CT.GENERIC, "1002": CT.BRAND}, str(got))


# ----------------------------------------------------------------------------------------------- facts (gốc giả)
def _facts(h: Harness, tmp: Path) -> None:
    from asa_autopilot import reconcile as RC

    def camp_ct(f, cid):
        es = f.entities.get(M.EntityRef(M.EntityKind.CAMPAIGN, cid).key())
        return es.ctype if es else None

    def daily_ct(f, cid):
        d = f.daily
        return set(d.loc[d["campaign_id"] == cid, "ctype"])

    with fakes.fake_root(tmp / "ctype_facts_base") as fr:
        sc, b, f = _load(fr)
        src = f.ctype_source
        h.check("facts mặc định: camp 2003 (1 từ khoá) vẫn UNKNOWN, nguồn 'none', lý do '< 3 từ khoá'",
                camp_ct(f, "2003") == CT.UNKNOWN and src.get("2003", {}).get("source") == "none"
                and "< 3 từ khoá" in src["2003"].get("detail", ""), str(src.get("2003")))
        h.check("facts mặc định: camp có nhãn/tên → nguồn 'name' kèm căn cứ (nhãn loai_campaign; nhãn rỗng → taxonomy)",
                all(src.get(c, {}).get("source") == "name" for c in ("1001", "1002", "1003", "1004", "2001", "2002"))
                and "loai_campaign 'Brand'" in src["1001"]["detail"] and "categor" in src["2002"]["detail"],
                json.dumps({k: v.get("detail") for k, v in src.items()}, ensure_ascii=False))
        fc = RC.funnel_check(f, b)
        h.check("facts mặc định: đối soát funnel khớp, không camp nào bị đổi loại phía funnel",
                fc["ok"] is True and not [x for x in fc["explained"] if x.get("ctype_source")],
                str(fc.get("unexplained"))[:300] + str(fc.get("error")))

        _add_keywords(sc, EXTRA_EXACT)
        f2 = _reload(b)
        s2 = f2.ctype_source.get("2003", {})
        kids = [es for es in f2.entities.values() if es.ref.campaign_id == "2003" and es.ref.kind != M.EntityKind.CAMPAIGN]
        h.check("facts: camp 2003 thêm 2 từ khoá EXACT → GENERIC suy từ cấu trúc (nguồn 'structure', tỉ phần, ngày snapshot)",
                camp_ct(f2, "2003") == CT.GENERIC and s2.get("source") == "structure"
                and (s2.get("shares") or {}).get("exact") == 1.0 and s2.get("keywords") == 3
                and s2.get("snapshot") == sc["snapshot_date"].isoformat() and "cấu trúc" in s2.get("detail", ""),
                str(s2))
        h.check("facts: con của camp (ad group, từ khoá) + bảng daily mang loại suy được (GENERIC)",
                kids and all(es.ctype == CT.GENERIC for es in kids) and daily_ct(f2, "2003") == {"GENERIC"},
                str([(es.ref.key(), es.ctype) for es in kids]) + str(daily_ct(f2, "2003")))
        h.check("facts: camp có nhãn khai vẫn theo tên (khai thắng cấu trúc) — 1003 Competitor không thành loại khác",
                f2.ctype_source["1003"]["source"] == "name" and camp_ct(f2, "1003") == CT.COMPETITOR)
        fc2 = RC.funnel_check(f2, b)
        ex = [x for x in fc2["explained"] if x.get("campaign_id") == "2003"]
        h.check("đối soát funnel: file ghi 'Other' (UNKNOWN), facts suy GENERIC → phía funnel theo loại facts đã ghi "
                "→ khớp + 1 dòng explained (spend 0)",
                fc2["ok"] is True and len(ex) == 1 and ex[0]["spend"] == 0.0 and ex[0]["to_ctype"] == "GENERIC"
                and "cấu trúc" in ex[0]["why"], str(fc2.get("unexplained"))[:300] + str(ex))
        f3 = _reload(b)
        f3.ctype_source = {}
        fc3 = RC.funnel_check(f3, b)
        h.check("đối soát funnel: cùng số nhưng facts KHÔNG ghi nguồn → LỆCH M2|GENERIC + M2|UNKNOWN (giữ mặc định chặt)",
                fc3["ok"] is False and {"M2|GENERIC", "M2|UNKNOWN"} <= set(fc3["mismatch_cells"]),
                str(fc3.get("mismatch_cells")))

        # control.campaign_types thắng tên + cấu trúc
        ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
        fr.write_control({**ctl, "campaign_types": {"2003": "DISCOVERY", "1002": "BRAND"}})
        from asa_autopilot import config
        b4 = config.load_bundle(CODE, now=NOW)
        f4 = _reload(b4)
        s4 = f4.ctype_source
        kids1002 = [es for es in f4.entities.values() if es.ref.campaign_id == "1002"]
        h.check("control.campaign_types: 2003 → DISCOVERY (thắng suy cấu trúc GENERIC), 1002 → BRAND (thắng nhãn "
                "Category), nguồn 'control'",
                camp_ct(f4, "2003") == CT.DISCOVERY and camp_ct(f4, "1002") == CT.BRAND
                and s4["2003"]["source"] == "control" and s4["1002"]["source"] == "control"
                and "theo tên là GENERIC" in s4["1002"]["detail"], str({k: s4[k] for k in ("1002", "2003")}))
        h.check("control.campaign_types: MỌI con của 1002 đổi theo (đè cột ctype theo tên của snapshot) + daily BRAND",
                kids1002 and all(es.ctype == CT.BRAND for es in kids1002) and daily_ct(f4, "1002") == {"BRAND"},
                str({es.ref.key(): es.ctype.value for es in kids1002}))
        fc4 = RC.funnel_check(f4, b4)
        ex4 = sorted(x["campaign_id"] for x in fc4["explained"] if x.get("ctype_source") == "control")
        h.check("đối soát funnel: camp do control đổi loại (kể cả file ghi nhãn khai 'Category') → khớp + explained",
                fc4["ok"] is True and ex4 == ["1002", "2003"], str(fc4.get("unexplained"))[:300] + str(ex4))
        fr.write_control(ctl)

        # tắt suy cấu trúc ở khối ZZ (siết) → camp 2003 (đủ từ khoá) vẫn UNKNOWN
        pol = fr.load_policy()
        p2 = json.loads(json.dumps(pol))
        p2[CODE] = {"classification": {"structural": {"enabled": False}}}
        fr.write_policy(p2)
        f5 = _reload(config.load_bundle(CODE, now=NOW))
        h.check("policy ZZ tắt suy cấu trúc → 2003 giữ UNKNOWN, lý do 'đang tắt'",
                camp_ct(f5, "2003") == CT.UNKNOWN and "đang tắt" in f5.ctype_source["2003"]["detail"],
                str(f5.ctype_source.get("2003")))
        fr.write_policy(pol)

    with fakes.fake_root(tmp / "ctype_facts_stale") as fr:
        sc, b, _f = _load(fr, snapshot_age_days=10)
        _add_keywords(sc, EXTRA_EXACT)
        f = _reload(b)
        h.check("snapshot cũ 10 ngày (> 7) → 2003 giữ UNKNOWN, lý do nêu 'cũ'",
                camp_ct(f, "2003") == CT.UNKNOWN and "cũ" in f.ctype_source["2003"]["detail"],
                str(f.ctype_source.get("2003")))
    with fakes.fake_root(tmp / "ctype_facts_nosnap") as fr:
        sc, b, f = _load(fr, drop_snapshot=True)
        h.check("không có snapshot có ngày (dựng tạm từ asa_pf_bids) → 2003 UNKNOWN, lý do 'không có snapshot'",
                f.ctype_source.get("2003", {}).get("source") == "none"
                and "không có snapshot cài đặt có ngày" in f.ctype_source["2003"]["detail"],
                str(f.ctype_source.get("2003")))
    with fakes.fake_root(tmp / "ctype_facts_nobrand") as fr:
        sc, b, _f = _load(fr)
        _add_keywords(sc, EXTRA_EXACT)
        fr.write_json(fr.root / "config" / "asa_portfolio.json", {"rival_brand_terms": "rivalco"})
        pj = json.loads((fr.root / "config" / "projects.json").read_text(encoding="utf-8"))
        pj["projects"][CODE].pop("brand_tokens", None)
        fr.write_json(fr.root / "config" / "projects.json", pj)
        fakes._clear_caches()
        f = _reload(b)
        h.check("không nạp được brand chủ (thiếu alias + brand_tokens) → 2003 UNKNOWN, lý do 'không nạp được brand'",
                camp_ct(f, "2003") == CT.UNKNOWN and "không nạp được brand" in f.ctype_source["2003"]["detail"],
                str(f.ctype_source.get("2003")))


# ----------------------------------------------------------------------------------------------- đối soát (đơn vị)
def _funnel_unit(h: Harness) -> None:
    import pandas as pd
    from asa_autopilot import reconcile as RC
    as_of = date(2026, 11, 5)

    def facts(camps, src=None):
        rows = [{"level": "campaign", "date": as_of, "campaign_id": cid, "market": mkt, "ctype": ct, "spend": sp,
                 "installs": ins} for cid, mkt, ct, sp, ins in camps]
        df = pd.DataFrame(rows, columns=["level", "date", "campaign_id", "market", "ctype", "spend", "installs"])
        ns = SimpleNamespace(as_of=as_of, daily=df, entities={}, product=CODE, adam_id=fakes.FAKE_ADAM,
                             integrity={"_ok": True, "adam": {"ok": True, "detail": "", "excluded": []}})
        if src is not None:
            ns.ctype_source = src
        return ns

    def fd(rows):
        def dedupe(files, res):
            return [{"date": as_of.isoformat(), "campaignId": r[0], "campaignName": "c" + r[0], "market": r[1],
                     "loai_campaign": r[2], "spend": str(r[3]), "installs": str(r[4]), "adamId": fakes.FAKE_ADAM}
                    for r in rows]
        return SimpleNamespace(LoadResult=lambda **k: SimpleNamespace(**k), _dedupe_rows=dedupe,
                               to_float=lambda v: float(v or 0))

    orig = RC._funnel_module
    try:
        def run(file_label, src):
            RC._funnel_module = lambda _c: fd([("9", "M1", file_label, 50.0, 10.0)])
            return RC.funnel_check(facts([("9", "M1", "GENERIC", 50.0, 10.0)], src), SimpleNamespace(product=CODE),
                                   files=[Path("khong-co.csv")])
        st = {"9": {"ctype": "GENERIC", "source": "structure", "snapshot": "2026-11-05"}}
        r = run("Other", st)
        h.check("funnel: file 'Other' + facts ghi GENERIC suy cấu trúc → khớp, explained nêu 'cấu trúc'",
                r["ok"] is True and [x["campaign_id"] for x in r["explained"]] == ["9"]
                and "cấu trúc" in r["explained"][0]["why"], str(r.get("unexplained")))
        r = run("Other", None)
        h.check("funnel: không có ctype_source → LỆCH M1|GENERIC/M1|UNKNOWN (mặc định chặt giữ nguyên)",
                r["ok"] is False and set(r["mismatch_cells"]) == {"M1|GENERIC", "M1|UNKNOWN"}, str(r["mismatch_cells"]))
        r = run("Other", {"9": {"ctype": "UNKNOWN", "source": "none"}})
        h.check("funnel: nguồn 'none' → không đổi loại phía funnel", r["ok"] is False and not r["explained"])
        r = run("Brand", st)
        h.check("funnel: file mang nhãn KHAI (Brand) mà facts ghi 'structure' → không đổi (cấu trúc chỉ lấp UNKNOWN)",
                r["ok"] is False and not r["explained"], str(r["mismatch_cells"]))
        r = run("Brand", {"9": {"ctype": "GENERIC", "source": "control"}})
        h.check("funnel: control.campaign_types đè cả nhãn khai của file → khớp + explained 'control'",
                r["ok"] is True and r["explained"] and r["explained"][0]["ctype_source"] == "control",
                str(r.get("unexplained")))
    finally:
        RC._funnel_module = orig


# ----------------------------------------------------------------------------------------------- mã băm
def _hash(h: Harness, tmp: Path) -> None:
    from asa_autopilot import config
    with fakes.fake_root(tmp / "ctype_hash") as fr:
        cfgd = fr.root / "config"

        def ctl_hash():
            fakes._clear_caches()
            return config.load_bundle(CODE, now=NOW).hashes

        h0 = ctl_hash()
        pae = json.loads((cfgd / "paid_ads_engines.json").read_text(encoding="utf-8"))
        p1 = json.loads(json.dumps(pae))
        p1[CODE]["asa"]["min_spend_abs"] = 99
        fr.write_json(cfgd / "paid_ads_engines.json", p1)
        h1 = ctl_hash()
        h.check("mã băm control: đổi khoá KHÁC của paid_ads_engines.json (không phải taxonomy) → không đổi",
                h1["control"] == h0["control"])
        p2 = json.loads(json.dumps(pae))
        p2["campaign_taxonomy"]["_default"].append(["Brand", "zz"])
        fr.write_json(cfgd / "paid_ads_engines.json", p2)
        h2 = ctl_hash()
        h.check("mã băm control: sửa campaign_taxonomy _default (ZZ không có khối riêng) → ĐỔI (về SHADOW)",
                h2["control"] != h0["control"] and h2["policy"] == h0["policy"] and h2["engine"] == h0["engine"])
        p3 = json.loads(json.dumps(pae))
        p3["campaign_taxonomy"][SIB] = [["Brand", "yy"]]
        fr.write_json(cfgd / "paid_ads_engines.json", p3)
        h.check("mã băm control: thêm khối taxonomy của sản phẩm KHÁC → ZZ không đổi",
                ctl_hash()["control"] == h0["control"])
        p4 = json.loads(json.dumps(pae))
        p4["campaign_taxonomy"][CODE] = [["Generic", "install"]]
        fr.write_json(cfgd / "paid_ads_engines.json", p4)
        h.check("mã băm control: thêm khối taxonomy riêng của ZZ → ĐỔI", ctl_hash()["control"] != h0["control"])
        fr.write_json(cfgd / "paid_ads_engines.json", pae)
        h.check("mã băm control: trả taxonomy về như cũ → về đúng mã cũ", ctl_hash()["control"] == h0["control"])
        pj = json.loads((cfgd / "projects.json").read_text(encoding="utf-8"))
        pj2 = json.loads(json.dumps(pj))
        pj2["projects"][SIB]["brand_tokens"] = ["yyapp", "yyy"]
        fr.write_json(cfgd / "projects.json", pj2)
        h.check("mã băm control: đổi brand_tokens của app anh em (đọc làm 'đối thủ/app anh em') → ĐỔI",
                ctl_hash()["control"] != h0["control"])
        fr.write_json(cfgd / "projects.json", pj)
        ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
        fr.write_control({**ctl, "campaign_types": {"2003": "GENERIC"}})
        h.check("mã băm control: thêm control.campaign_types → ĐỔI", ctl_hash()["control"] != h0["control"])
        fr.write_control(ctl)
        pol = fr.load_policy()
        p5 = json.loads(json.dumps(pol))
        p5["_default"]["classification"]["structural"]["generic_min_share"] = 0.65
        fr.write_policy(p5)
        hp = ctl_hash()
        h.check("mã băm policy: đổi ngưỡng classification.structural → ĐỔI mã policy",
                hp["policy"] != h0["policy"] and hp["control"] == h0["control"])
        fr.write_policy(pol)
        h.check("combine_control_hash: thêm phần phân loại → khác; None → cách băm cũ",
                config.combine_control_hash("x", "y", "z", "c") != config.combine_control_hash("x", "y", "z")
                and config.combine_control_hash("x", "y", "z", None) == config.combine_control_hash("x", "y", "z"))
        (cfgd / "paid_ads_engines.json").write_text("{hỏng", encoding="utf-8")
        h.check("classification_sha: paid_ads_engines.json hỏng → 'invalid' (vẫn băm, khác mã đã duyệt)",
                config.classification_sha(CODE) == "invalid" and ctl_hash()["control"] != h0["control"])
        fr.write_json(cfgd / "paid_ads_engines.json", pae)


# ----------------------------------------------------------------------------------------------- preflight + báo cáo
def _surface(h: Harness, tmp: Path) -> None:
    from asa_autopilot import report as RP, run as RUN
    with fakes.fake_root(tmp / "ctype_surface") as fr:
        sc, b, f = _load(fr)
        w0 = RUN.preflight_data_warnings(CODE, now=NOW)
        txt0 = "\n".join(w0)
        h.check("preflight: camp 2003 chưa phân loại có dòng riêng kèm lý do; câu UNKNOWN đúng quy ước 11/11 "
                "(không đổi khung, chỉ hoàn lệnh cũ) và trỏ control.campaign_types",
                "camp chưa phân loại (UNKNOWN — máy không đụng): M2_ZZ_misc (2003): " in txt0
                and "< 3 từ khoá" in txt0 and "chỉ hoàn lệnh cũ của chính máy" in txt0
                and "control.campaign_types" in txt0 and "kể cả cắt nhịp chi" not in txt0, txt0[:800])
        s0 = RUN.summarize(RUN.build_run(CODE, now=NOW))
        sk0 = [x for x in s0.get("skipped") or [] if str(x.get("entity_key", "")).startswith("C:2003")
               and "chưa phân loại" in str(x.get("reason_vi"))]
        h.check("plan đối chứng: camp 2003 UNKNOWN có dòng 'chưa phân loại — máy không đụng'", bool(sk0))
        _add_keywords(sc, EXTRA_EXACT)
        ctl = json.loads(fr.control_path().read_text(encoding="utf-8"))
        fr.write_control({**ctl, "campaign_types": {"1003": "COMPETITOR", "4242": "GENERIC"}})
        w1 = RUN.preflight_data_warnings(CODE, now=NOW)
        txt1 = "\n".join(w1)
        h.check("preflight: dòng 'phân loại theo CẤU TRÚC' liệt kê 2003 → GENERIC kèm căn cứ; dòng control; id control "
                "không thấy trong dữ liệu bị nêu; không còn dòng chưa phân loại",
                "1 camp phân loại theo CẤU TRÚC snapshot" in txt1 and "M2_ZZ_misc (2003) → GENERIC (3 từ khoá" in txt1
                and "1 camp theo control.campaign_types: M1_ZZ_Competitor (1003) → COMPETITOR" in txt1
                and "không có trong dữ liệu của sản phẩm: 4242" in txt1 and "chưa phân loại (UNKNOWN" not in txt1,
                txt1[:1200])
        fr.write_control(ctl)
        run = RUN.build_run(CODE, now=NOW)
        s = RUN.summarize(run)
        cts = {c["campaign_id"]: c for c in s.get("campaign_types") or []}
        h.check("plan/summarize: campaign_types từng camp (loại + nguồn) — 2003 GENERIC 'structure', 1001 'name'",
                cts.get("2003", {}).get("source") == "structure" and cts["2003"].get("ctype") == "GENERIC"
                and cts.get("1001", {}).get("source") == "name" and len(cts) == 7, str(list(cts.items())[:3]))
        acts2003 = [a for a in s.get("actions") or [] if str(a.get("entity_key", "")).startswith("C:2003")]
        sk2003 = [x for x in s.get("skipped") or [] if str(x.get("entity_key", "")).startswith("C:2003")
                  and "chưa phân loại" in str(x.get("reason_vi"))]
        h.check("plan: camp 2003 sau khi suy GENERIC không còn dòng 'chưa phân loại' (luật được xét như camp khai)",
                not sk2003, str(sk2003[:3]) + str(len(acts2003)))
        md = RP.build_daily(s)["md"]
        h.check("báo cáo: bảng 'Nguồn phân loại' có 2003 'suy từ cấu trúc' kèm căn cứ",
                # bản gộp 14/11/2026: nhãn hiển thị v3 của GENERIC là "Category" (model.CTYPE_LABEL)
                "| Camp | Loại camp | Nguồn phân loại | Căn cứ |" in md and "M2_ZZ_misc (2003) | Category | suy từ cấu trúc"
                in md, md[max(0, md.find("Nguồn phân loại") - 200): md.find("Nguồn phân loại") + 600])
    rows_name = [{"campaign_id": "1", "name": "a", "ctype": "BRAND", "source": "name", "detail": "x"}]
    h.check("báo cáo: mọi camp phân loại theo tên → không in bảng phân loại (không nhiễu)",
            RP.classification_table({"campaign_types": rows_name}) == [])
    t = RP.classification_table({"campaign_types": rows_name + [
        {"campaign_id": "2", "name": "b|c", "ctype": "UNKNOWN", "source": "none", "detail": "cấu trúc lẫn"}]})
    h.check("báo cáo: có camp chưa phân loại → bảng in nguồn 'chưa phân loại' + lý do; ký tự '|' trong tên được thoát",
            any("b/c (2) | Chưa phân loại | chưa phân loại | cấu trúc lẫn |" in x for x in t), str(t))
