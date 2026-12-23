"""Selftest nhóm text_swap — máy TỰ THAY chữ quảng cáo (SPEC v2 §E, rep_35 §6), offline, ZZ giả, client Google giả.

TS1 cấu hình: allowed_levers mặc định KHÔNG có text_assets (thêm enum không tự bật đòn mới); text_assets thiếu
    text_languages → control sai; control_write_terms chữ đòi text_languages; luật siết text_swap (class chỉ nâng,
    enabled chỉ tắt, khoá lạ bị từ chối); bộ từ brand safety băm vào control_sha của sản phẩm có camp bật chữ.
TS2 copy_gate: chặn URL · ký tự đổi chiều/vô hình · xuống dòng · emoji · @ · số điện thoại · !! · chữ HOA · số ngoài
    whitelist · sai ngôn ngữ · thiếu thuật ngữ cốt lõi · bộ từ brand safety · banned của sản phẩm · chữ cấm product_core
    · tên đối thủ · trùng dòng anh em / dòng gỡ · dòng từng bị hoàn · quá độ rộng (CJK tính 2); chọn ứng viên ĐẦU TIÊN
    qua cổng; thiếu bộ từ / product_core / copy_policy → không dựng được (không ghi chữ).
TS3 dữ liệu + chọn chỗ (D12T): facts.load_ad_text nối chữ ↔ asset ↔ số theo ad; chọn dòng LOW suốt 14 ngày có phần
    hiển thị thấp; không bao giờ BEST/GOOD; DISAPPROVED ưu tiên; learning / ít conversion / người vừa sửa / ad vừa thay
    / bản chụp cũ → không chọn; bộ sinh None → không đề xuất; ứng viên đều trượt → không đề xuất; gói gửi LLM có
    thuật ngữ cốt lõi, không có bộ từ.
TS4 phân lớp: AUTO → PENDING_VETO + hạn phủ quyết (như lệnh tăng); APPROVE → PENDING_APPROVAL; class T1 → T1;
    hoàn chữ → AUTO, APPROVED kể cả chế độ APPROVE; camp không khai text_languages → CẤM.
TS5 guard G27: đủ bộ guard chữ, PLAN qua; hình dạng sai / bộ kiểm chữ từ chối / ad vừa thay / người sửa (change_event)
    / danh sách live lệch / ad đang duyệt → chặn; hoàn chữ bỏ bộ kiểm chữ nhưng vẫn so-và-đặt.
TS6 thực thi end-to-end (gốc giả, kích hoạt AUTO, client giả): action đã duyệt → validateOnly → writer --text-swap →
    ads:mutate đúng 1 lần → đọc lại khớp → EXECUTED; G22 nhờ đề xuất "mang theo"; đối soát nhận change_event AD của
    bot (không DỪNG); thư đề xuất/biên nhận in cũ → mới.
TS7 theo dõi: dòng mới DISAPPROVED → tự hoàn ngay (AUTO, không cần duyệt) → writer --text-restore → chữ cũ trở lại,
    lệnh cha ROLLED_BACK; người sửa ad → KHÔNG hoàn; chấm +14 ngày: hiển thị thấp → hoàn, đạt → GIỮ.
TS8 báo cáo + kéo dữ liệu: mục "Chữ quảng cáo đã thay" (cũ → mới, lý do, hạn chấm); preset ad_text chỉ kéo khi có camp
    bật đòn chữ; kết quả cho loop content.
"""
from __future__ import annotations

import copy
import json
import dataclasses
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
TERM = fakes.FAKE_CORE_TERM                     # thuật ngữ cốt lõi GIẢ (en)
H = ["Glossary for every day", "Learn new words fast", "Look up any term", "Study smarter today", "Weak line here"]
D = ["Your wordbook in one app", "Daily practice made simple", "Search words offline anytime",
     "Build vocabulary step by step", "Notes and lists in one place"]
GOOD = "Glossary practice in minutes"
COPY_POLICY = {"anchor_terms": {}, "banned_terms": {"*": ["zebra"]}, "number_whitelist": ["N5"], "brand_terms": []}


def _cg():
    from uac_autopilot import copy_gate
    return copy_gate


def _ts():
    from uac_autopilot import text_swap
    return text_swap


def _core():
    from autopilot_core import product_core as PC
    return PC.ProductCore(fakes.sample_product_core(), fakes.sample_portfolio(), CODE)


def _text_raw(mode: str = "AUTO", *, cid: str = "501", langs=("en",), copy_policy: Any = "default") -> dict:
    raw = fakes.sample_control(mode=mode)
    for c in raw["campaigns"]:
        if c["campaign_id"] == cid:
            c["allowed_levers"] = list(c["allowed_levers"]) + ["text_assets"]
            c["text_languages"] = list(langs)
    if copy_policy is not None:
        raw["copy_policy"] = copy.deepcopy(COPY_POLICY if copy_policy == "default" else copy_policy)
    return raw


def _text_control(mode: str = "AUTO", cid: str = "502") -> T.ControlFile:
    """ControlFile dựng tay (không gốc giả) — camp `cid` bật đòn chữ, có product_core + copy_policy."""
    from uac_autopilot._selftests import selftest_guards as SG
    ctl = SG._control(mode)
    mc = ctl.campaigns[cid]
    mc.allowed_levers = list(mc.allowed_levers) + [T.Field.TEXT_ASSETS]
    mc.text_languages = ["en"]
    ctl.product_core = _core()
    ctl.copy_policy = copy.deepcopy(COPY_POLICY)
    return ctl


def _text_prop(cid: str = "502", *, before=None, after=None, rule: T.RuleId = T.RuleId.TEXT_SWAP,
               ad_id: str = "801", ft: str = "HEADLINE", parent: Any = None) -> T.Proposal:
    before = list(before or H)
    after = list(after or (H[:4] + [GOOD]))
    return T.Proposal(product=CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, app_id=fakes.FAKE_APP,
                      cell=fakes.CELL_M1, rule_id=rule, field=T.Field.TEXT_ASSETS,
                      before={"ad_id": ad_id, "field_type": ft, "texts": before},
                      after={"ad_id": ad_id, "field_type": ft, "texts": after}, step_pct=None,
                      direction=T.Direction.NONE, currency=fakes.FAKE_CURRENCY,
                      evidence={"ad_id": ad_id, "field_type": ft, "position": 4, "reason": "LOW",
                                "removed_text": before[4], "added_text": after[4], "old_share": 0.01,
                                "eval_days": 14},
                      expectation=None, rollback_condition=None, review_date=None, parent_id=parent,
                      campaign_name=f"{CODE}_M1_and_{cid}")


# ----------------------------------------------------------------------------- TS1 cấu hình
def _t_config(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config
    with fakes.fake_root(tmp / "cfg") as fr:
        raw = fakes.sample_control()
        for c in raw["campaigns"]:
            c.pop("allowed_levers", None)
        fr.write_control(raw)
        ctl = config.load_control(CODE)
        h.check("TS1 camp không khai allowed_levers → mặc định 3 đòn cũ, KHÔNG có text_assets",
                all(T.Field.TEXT_ASSETS not in c.allowed_levers and len(c.allowed_levers) == 3
                    for c in ctl.campaigns.values()), str([c.allowed_levers for c in ctl.campaigns.values()]))
        h.check("TS1 DEFAULT_LEVERS không gồm text_assets", "text_assets" not in T.DEFAULT_LEVERS)
        bad = _text_raw(langs=())
        fr.write_control(bad)
        h.raises("TS1 text_assets mà text_languages rỗng → control sai (ConfigError)", T.ConfigError,
                 config.load_control, CODE)
        fr.write_control(_text_raw())
        ctl = config.load_control(CODE)
        h.check("TS1 control bật đòn chữ: text_languages + copy_policy nạp đúng",
                ctl.campaigns["501"].text_languages == ["en"] and (ctl.copy_policy or {}).get("number_whitelist")
                == ["N5"])
        t1 = config.control_write_terms(ctl, customer_id=fakes.FAKE_ACCOUNT, campaign_id="501",
                                        field="text_assets", month="2026-11")
        t2 = config.control_write_terms(ctl, customer_id=fakes.FAKE_ACCOUNT, campaign_id="502",
                                        field="text_assets", month="2026-11")
        h.check("TS1 control_write_terms: camp bật chữ → ok; camp không bật → từ chối", t1["ok"] and not t2["ok"],
                f"{t1} {t2}")
        sha_a = ctl.sha
        raw2 = _text_raw()
        raw2["copy_policy"]["banned_terms"]["*"].append("yak")
        fr.write_control(raw2)
        h.check("TS1 sửa copy_policy → đổi control_sha (về SHADOW)", config.load_control(CODE).sha != sha_a)
        pol = copy.deepcopy(fakes.SAMPLE_POLICY)
        pol[CODE] = {"text_swap": {"class": "T1", "enabled": False, "max_slots_per_run": 1}}
        fr.write_policy(pol)
        ok = True
        try:
            config.load_policy(CODE)
        except T.ConfigError:
            ok = False
        h.check("TS1 policy sản phẩm SIẾT text_swap (class T1, tắt) → hợp lệ", ok)
        for blk, why in (({"text_swap": {"enabled": True, "class": "AUTO", "max_slots_per_run": 3}}, "nới trần"),
                         ({"text_swap": {"eval_days": 7}}, "chấm sớm hơn"),
                         ({"text_swap": {"llm": {"model": "khac"}}}, "đổi model")):
            pol = copy.deepcopy(fakes.SAMPLE_POLICY)
            pol[CODE] = blk
            fr.write_policy(pol)
            h.raises(f"TS1 policy sản phẩm NỚI text_swap ({why}) → ConfigError", T.ConfigError, config.load_policy,
                     CODE)
        h.check("TS1 luật siết class: hạ T2→AUTO bị từ chối",
                config._check_rule("tier_ge", "text_swap.class", "T2", "AUTO") is not None
                and config._check_rule("tier_ge", "text_swap.class", "AUTO", "T3") is None)
        fr.write_policy(copy.deepcopy(fakes.SAMPLE_POLICY))
        fr.write_control(_text_raw())
        s1 = config.load_control(CODE).sha
        lex = fr.root / "config" / "brand_safety_lexicon.json"
        lex.write_text(lex.read_text(encoding="utf-8").replace('"cure"', '"cure", "miracle"'), encoding="utf-8")
        s2 = config.load_control(CODE).sha
        fr.write_control(fakes.sample_control())
        s3 = config.load_control(CODE).sha
        lex.write_text(lex.read_text(encoding="utf-8").replace(', "miracle"', ""), encoding="utf-8")
        h.check("TS1 sửa bộ từ brand safety → đổi control_sha của sản phẩm có camp bật chữ; không bật → không đổi",
                s1 != s2 and s3 == config.load_control(CODE).sha, f"{s1[:8]} {s2[:8]} {s3[:8]}")
        # phản biện v2 (A): danh sách tên đối thủ (asa_portfolio) cũng là luật chặn chữ → băm chung như bộ từ
        fr.write_control(_text_raw())
        pf = fr.root / "config" / "asa_portfolio.json"
        pf_raw = pf.read_text(encoding="utf-8")
        b1 = config.load_control(CODE).sha
        pf.write_text(json.dumps({**json.loads(pf_raw), "rival_brand_terms": "rivalapp|otherrival"}), encoding="utf-8")
        b2 = config.load_control(CODE).sha
        pf.write_text(json.dumps({**json.loads(pf_raw), "_doc": "chú thích khác"}), encoding="utf-8")
        b3 = config.load_control(CODE).sha
        pf.unlink()
        b4 = config.load_control(CODE).sha
        pf.write_text(pf_raw, encoding="utf-8")
        h.check("TS1 đổi/xoá danh sách tên đối thủ (asa_portfolio) → đổi control_sha camp bật chữ; khoá khác → không đổi",
                b1 != b2 and b1 == b3 and b4 not in (b1, b2) and b1 == config.load_control(CODE).sha,
                f"{b1[:8]} {b2[:8]} {b3[:8]} {b4[:8]}")
    names = {p.as_posix().rsplit("/", 1)[-1] for p in config.engine_files()}
    h.check("TS1 copy_gate/copygen/text_swap nằm trong engine_sha",
            {"copy_gate.py", "copygen.py", "text_swap.py"} <= names)


# ----------------------------------------------------------------------------- TS2 copy_gate
def _t_gate(h: Harness, tmp: Path) -> None:
    CG = _cg()
    n, total, fails = CG.selftest()
    h.check(f"TS2 phép thuần hàm của copy_gate ({n}/{total})", n == total, "; ".join(fails))
    ctl = _text_control()
    ctx, errs = CG.build_context(ctl, field_type="HEADLINE", language="en", siblings=H[:4], removed=H[4],
                                 blacklist=["Glossary was reverted"], scope_before=[("HEADLINE", x) for x in H]
                                 + [("DESCRIPTION", x) for x in D])
    h.check("TS2 dựng được ngữ cảnh kiểm (bộ từ + product_core + copy_policy)", ctx is not None, str(errs))
    if ctx is None:
        return
    h.check("TS2 thuật ngữ cốt lõi theo ngôn ngữ đích lấy từ product_core", TERM in ctx.anchors, str(ctx.anchors))
    h.check("TS2 dòng tốt qua cổng", CG.check(GOOD, ctx) == [], str(CG.check(GOOD, ctx)))
    bad = {"URL": "Glossary at www.zeebrand.com", "INVISIBLE_CHAR": "Glossary ‮trick", "NEWLINE": "Glossary\nnow",
           "EMOJI": "Glossary \U0001F600 fun", "AT_SIGN": "Glossary @home", "PHONE": "Glossary call 0912 345 678",
           "REPEAT_PUNCT": "Glossary now!!", "CAPS": "GLOSSARY PRACTICE NOW", "NUMBER": "Glossary in 3 days",
           "LANG": "Glossary từ điển nhanh", "NO_ANCHOR": "Practice in minutes",
           "LEXICON": "Glossary for your wedding", "BANNED": "Glossary zebra edition",
           "FORBIDDEN_CORE": f"Glossary {fakes.FAKE_FORBIDDEN}", "RIVAL": "Glossary like rivalapp",
           "DUP_SIBLING": "glossary FOR every day", "SAME_AS_REMOVED": "Weak line here glossary"[:0] + H[4],
           "BLACKLISTED": "Glossary was reverted", "TOO_WIDE": "Glossary " + "字" * 11}
    for code_, line in bad.items():
        why = CG.check(line, ctx)
        h.check(f"TS2 chặn {code_}", any(w.startswith(code_) for w in why), f"{line!r}: {why}")
    for line in ("Glossary fifty percent off", "Glossary at half price", "Glossary discount week"):
        why = CG.check(line, ctx)
        h.check(f"TS2 phần trăm / giảm giá viết bằng CHỮ bị chặn: {line!r}", any(w.startswith("LEXICON") for w in why),
                str(why))
    h.check("TS2 số trong whitelist được phép", CG.check("Glossary for N5 exam", ctx) == [],
            str(CG.check("Glossary for N5 exam", ctx)))
    chosen, rej = CG.pick(["Practice in minutes", 42, GOOD, "Glossary second ok"], ctx)
    h.check("TS2 chọn ứng viên ĐẦU TIÊN qua cổng (thứ tự đầu ra), ghi lý do loại, không chép chữ vào lý do",
            chosen == GOOD and [r["i"] for r in rej] == [0, 1] and all("Practice" not in " ".join(r["reasons"])
                                                                        for r in rej), f"{chosen} {rej}")
    h.check("TS2 đầu ra không phải danh sách → không chọn", CG.pick("abc", ctx)[0] is None)
    cov = CG.check("Learn glossary words", dataclasses.replace(ctx, removed=H[0], siblings=H[1:],
                                                               scope_before=[("HEADLINE", x) for x in H]))
    h.check("TS2 thay dòng mang chủ đề bằng dòng mang chủ đề → qua (độ phủ giữ)", cov == [], str(cov))
    for mut, why in ((lambda c: setattr(c, "product_core", None), "thiếu product_core"),
                     (lambda c: setattr(c, "copy_policy", None), "thiếu copy_policy")):
        c2 = _text_control()
        mut(c2)
        x, e = CG.build_context(c2, field_type="HEADLINE", language="en", siblings=H[:4], removed=H[4])
        h.check(f"TS2 {why} → không dựng được (không ghi chữ)", x is None and e, str(e))
    from autopilot_core import product_core as PC
    c_nopf = _text_control()
    c_nopf.product_core = PC.ProductCore(fakes.sample_product_core(), {}, CODE)
    x, e = CG.build_context(c_nopf, field_type="HEADLINE", language="en", siblings=H[:4], removed=H[4])
    h.check("TS2 product_core nạp KHÔNG có asa_portfolio (bộ trừ tên đối thủ rỗng) → không dựng được (không ghi chữ)",
            x is None and any("đối thủ" in s for s in e), str(e))
    h.check("TS2 writer_check cũng từ chối khi thiếu danh sách tên đối thủ",
            bool(CG.writer_check(c_nopf, campaign_id="502", field_type="HEADLINE", before=H, after=H[:4] + [GOOD])))
    with fakes.fake_root(tmp / "nolex") as fr:
        (fr.root / "config" / "brand_safety_lexicon.json").unlink()
        x, e = CG.build_context(_text_control(), field_type="HEADLINE", language="en", siblings=H[:4], removed=H[4])
        h.check("TS2 thiếu bộ từ brand safety → không dựng được (không lùi về danh sách khác)",
                x is None and any("bộ từ" in s for s in e), str(e))
    w = CG.writer_check(_text_control(), campaign_id="502", field_type="HEADLINE", before=H, after=H[:4] + [GOOD])
    w2 = CG.writer_check(_text_control(), campaign_id="502", field_type="HEADLINE", before=H, after=H[:3] + [GOOD, "x y"])
    w3 = CG.writer_check(_text_control(), campaign_id="501", field_type="HEADLINE", before=H, after=H[:4] + [GOOD])
    h.check("TS2 writer_check: lệnh hợp lệ qua; đổi 2 dòng / camp chưa khai text_languages → từ chối",
            w == [] and w2 and w3, f"{w} {w2} {w3}")
    from uac_autopilot import copygen
    import google_ads_update as gau
    h.check("TS2 độ rộng tối đa của bộ kiểm = hằng số writer", CG.TEXT_MAX_WIDTH == gau.TEXT_MAX_WIDTH
            and CG.TEXT_LIST_LEN == gau.TEXT_LIST_LEN)
    seen: list = []

    def runner(argv, *, cwd, input, timeout):  # noqa: A002
        seen.append((argv, cwd, input))
        return 0, '{"result": "{\\"candidates\\": [\\"a\\", 7, \\"b\\", \\"c\\", \\"d\\"]}"}', ""
    pk = copygen.build_packet(code=CODE, field_type="HEADLINE", language="en", max_width=30, removed=H[4],
                              siblings=H[:4], anchors=[TERM], number_whitelist=["N5"], n=3, docs={})
    cands, meta = copygen.generate(pk, model="fake-model", runner=runner)
    argv = seen[0][0] if seen else []
    h.check("TS2 copygen: claude -p KHÔNG công cụ, dữ liệu qua stdin, model ghim, cắt đúng số ứng viên",
            cands == ["a", "b", "c"] and "--tools" in argv and argv[argv.index("--tools") + 1] == ""
            and "--model" in argv and "fake-model" in argv and "Weak line here" in seen[0][2] and meta.get("prompt_sha"),
            f"{cands} {argv}")
    h.check("TS2 copygen: chưa ghim model → không gọi", copygen.generate(pk, model=None, runner=runner)[0] is None)
    with fakes.fake_root(tmp / "pb") as fr:
        import product as _PR
        shared_pb = _PR.shared_kb_dir("frameworks", "playbooks", ensure=True) / "content--google-uac--new.md"
        shared_pb.write_text("PLAYBOOK CUA SAN PHAM KHAC", encoding="utf-8")
        d0 = copygen.context_docs(CODE)
        own = _PR.kb_dir(*copygen.PLAYBOOK_REL, code=CODE)
        own.parent.mkdir(parents=True, exist_ok=True)
        own.write_text("playbook rieng ZZ", encoding="utf-8")
        d1 = copygen.context_docs(CODE)
        h.check("TS2 copygen: KHÔNG đọc playbook ở KB dùng chung (mượn sản phẩm khác); chỉ playbook loop của chính "
                "sản phẩm", "playbook" not in d0 and d1.get("playbook") == "playbook rieng ZZ",
                f"{d0.get('playbook')!r} {d1.get('playbook')!r}")
    h.check("TS2 copygen: đầu ra hỏng → None", copygen.generate(
        pk, model="m", runner=lambda *a, **k: (0, "không phải json", ""))[0] is None)


# ----------------------------------------------------------------------------- TS3 dữ liệu + chọn chỗ
def _metrics(cid: str = "501", *, learning: bool = False, conv28: float = 500.0) -> dict:
    from uac_autopilot._selftests import selftest_guards as SG
    m = SG._cm(cid, fakes.CELL_M1, 120, 9.0, 9.5, 1500.0)
    m.learning = learning
    m.extra["conv28"] = conv28
    return {cid: m}


def _imp(low_pos: int = 4, ft_low: str = "HEADLINE", low: float = 2.0):
    return lambda ad, ft, i, t, d: low if (ft == ft_low and i == low_pos) else 200.0


def _lab(low_pos: int = 4, ft_low: str = "HEADLINE", other: str = "GOOD"):
    return lambda ad, ft, i, t, d: "LOW" if (ft == ft_low and i == low_pos) else other


def _t_select(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config, copygen, facts
    TS, CG = _ts(), _cg()
    as_of = date(2026, 11, 4)
    with fakes.fake_root(tmp / "sel", control_mode="AUTO") as fr:
        fr.write_control(_text_raw())
        ctx, ctl, pol = config.product_ctx(CODE), config.load_control(CODE), config.load_policy(CODE)
        client = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
        client.add_ad("801", "501", H, D)
        fakes.write_text_scenario(fr, client, snap=as_of, perf_start=as_of - timedelta(days=30),
                                  perf_end=as_of - timedelta(days=1), impressions=_imp(), labels=_lab())
        at = facts.load_ad_text(ctx, ctl, as_of=as_of)
        ad = ((at.get("campaigns") or {}).get("501") or {}).get("801") or {}
        lines = (ad.get("lines") or {}).get("HEADLINE") or []
        h.check("TS3 load_ad_text: chữ theo ad, đúng thứ tự, nối asset_id + số theo ngày",
                [x["text"] for x in lines] == H and all(x["asset_id"] for x in lines)
                and at.get("perf_end") == (as_of - timedelta(days=1)).isoformat()
                and len(at["perf"]) == 10, f"{[x.get('text') for x in lines]} {len(at.get('perf') or {})}")
        led = T.LedgerState(product=CODE)
        slots, flags, notes = TS.select_slots(ctl, pol, at, _metrics(), led, as_of=as_of)
        h.check("TS3 chọn dòng LOW suốt 14 ngày, hiển thị thấp (headline số 5) + cờ D12T",
                [(s["ad_id"], s["field_type"], s["position"], s["reason"]) for s in slots]
                == [("801", "HEADLINE", 4, "LOW")] and flags and flags[0].code is T.DiagCode.D12T, f"{slots} {notes}")
        for label, kw, mets in (("học (learning)", {}, _metrics(learning=True)),
                                ("conversion 28 ngày < 100", {}, _metrics(conv28=50.0))):
            s2, _f, n2 = TS.select_slots(ctl, pol, at, mets, led, as_of=as_of)
            h.check(f"TS3 camp {label} → không chọn", not s2, str(n2))
        led_h = T.LedgerState(product=CODE, changes=[T.ChangeRecord(
            ts=(datetime(2026, 11, 1, tzinfo=timezone.utc)).isoformat(), campaign_id="501",
            field=T.Field.TARGET_CPA, before=9.0, after=9.5, actor_kind="human")])
        s3, _f, n3 = TS.select_slots(ctl, pol, at, _metrics(), led_h, as_of=as_of)
        h.check("TS3 người vừa sửa camp (< 14 ngày) → không thay chữ", not s3 and any("người" in x for x in n3), str(n3))
        led_f = T.LedgerState(product=CODE, lever_frozen_until={"501|text_assets": "2026-11-20T00:00:00+00:00"})
        h.check("TS3 đòn chữ đang đóng băng (người sửa asset) → không chọn",
                not TS.select_slots(ctl, pol, at, _metrics(), led_f, as_of=as_of)[0])
        stale = facts.load_ad_text(ctx, ctl, as_of=as_of + timedelta(days=5))
        h.check("TS3 bản chụp chữ cũ hơn 3 ngày → không có chỗ thay (đọc lỗi = không ghi chữ)",
                not TS.select_slots(ctl, pol, stale, _metrics(), led, as_of=as_of + timedelta(days=5))[0])
        # BEST/GOOD không bao giờ — dòng ít hiển thị nhưng nhãn GOOD
        fakes.write_text_scenario(fr, client, snap=as_of, perf_start=as_of - timedelta(days=30),
                                  perf_end=as_of - timedelta(days=1), impressions=_imp(),
                                  labels=_lab(other="GOOD", low_pos=9))
        at_g = facts.load_ad_text(ctx, ctl, as_of=as_of)
        h.check("TS3 dòng nhãn GOOD/BEST dù hiển thị thấp → không bao giờ chọn",
                not TS.select_slots(ctl, pol, at_g, _metrics(), led, as_of=as_of)[0])
        # DISAPPROVED ưu tiên (dù nhãn GOOD)
        client.ads["801"]["line_status"][D[1]] = "DISAPPROVED"
        fakes.write_text_scenario(fr, client, snap=as_of, perf_start=as_of - timedelta(days=30),
                                  perf_end=as_of - timedelta(days=1), impressions=_imp(), labels=_lab())
        at_d = facts.load_ad_text(ctx, ctl, as_of=as_of)
        sd = TS.select_slots(ctl, pol, at_d, _metrics(), led, as_of=as_of)[0]
        h.check("TS3 dòng bị Google từ chối được ưu tiên thay trước dòng LOW",
                sd and (sd[0]["field_type"], sd[0]["position"], sd[0]["reason"]) == ("DESCRIPTION", 1, "DISAPPROVED"),
                str(sd))
        # phản biện v2 (A/E): dòng bị từ chối không nằm trong phạm vi độ phủ của camp → trước đây mọi ứng viên trượt
        # "COVERAGE: dòng gỡ không có trong chữ đang chạy" và chỗ thay DISAPPROVED chiếm trọn lượt mà không bao giờ ra
        # đề xuất. Nay dòng gỡ không chạy được tính là không phủ gì → ứng viên tốt qua cổng.
        good_d = "Glossary practice in a few minutes daily"
        gen_d = copygen.FakeGenerator([[good_d, "Glossary search offline any time"]])
        res_d = TS.plan(ctx, ctl, pol, at_d, _metrics(), led, as_of=as_of, generator=gen_d)
        pd = res_d["proposals"][0] if res_d["proposals"] else None
        h.check("TS3 chỗ thay DISAPPROVED qua plan() → ra 1 đề xuất (dòng từ chối không chặn độ phủ)",
                pd is not None and pd.evidence.get("reason") == "DISAPPROVED"
                and pd.after["texts"] == D[:1] + [good_d] + D[2:], str(res_d["notes"]))
        sib_d = [t for i, t in enumerate(D) if i != 1]
        g_strict, _e = CG.build_context(ctl, field_type="DESCRIPTION", language="en", siblings=sib_d, removed=D[1],
                                        scope_before=TS._scope_before(at_d, "501"))
        h.check("TS3 dòng gỡ vắng khỏi phạm vi mà KHÔNG phải chỗ DISAPPROVED → vẫn từ chối (đọc lỗi = không ghi chữ)",
                g_strict is not None and any(x.startswith("COVERAGE") for x in CG.check(good_d, g_strict)),
                str(CG.check(good_d, g_strict) if g_strict else _e))
        client.ads["801"]["line_status"].clear()
        fakes.write_text_scenario(fr, client, snap=as_of, perf_start=as_of - timedelta(days=30),
                                  perf_end=as_of - timedelta(days=1), impressions=_imp(), labels=_lab())
        at = facts.load_ad_text(ctx, ctl, as_of=as_of)
        res0 = TS.plan(ctx, ctl, pol, at, _metrics(), led, as_of=as_of, generator=None)
        h.check("TS3 không có bộ sinh (lượt chỉ báo cáo) → báo chỗ thay, KHÔNG đề xuất",
                not res0["proposals"] and res0["slots"] and any("không sinh chữ" in x for x in res0["notes"]),
                str(res0["notes"]))
        gen_bad = copygen.FakeGenerator([["Practice in minutes", "Visit www.x.com glossary", "GLOSSARY NOW"]])
        res1 = TS.plan(ctx, ctl, pol, at, _metrics(), led, as_of=as_of, generator=gen_bad)
        h.check("TS3 mọi ứng viên trượt bộ kiểm → không đề xuất (P3, không ghi gì)",
                not res1["proposals"] and any("không qua bộ kiểm" in x for x in res1["notes"]), str(res1["notes"]))
        gen = copygen.FakeGenerator([["Practice in minutes", GOOD, "Glossary second ok"]])
        res = TS.plan(ctx, ctl, pol, at, _metrics(), led, as_of=as_of, generator=gen)
        p = res["proposals"][0] if res["proposals"] else None
        h.check("TS3 đề xuất TEXT_SWAP: đúng 1 dòng đổi, ứng viên đầu qua cổng, trường text_assets, NONE, D12T",
                p is not None and p.field is T.Field.TEXT_ASSETS and p.rule_id is T.RuleId.TEXT_SWAP
                and p.after["texts"] == H[:4] + [GOOD] and p.before["texts"] == H
                and p.direction is T.Direction.NONE and T.DiagCode.D12T in p.diag_codes
                and p.evidence["rejected"][0]["i"] == 0, str(p.after if p else res["notes"]))
        pk = gen.packets[0] if gen.packets else {}
        h.check("TS3 gói gửi bộ sinh: ngôn ngữ, ngân sách độ rộng, thuật ngữ cốt lõi, dòng anh em; không có bộ từ",
                pk.get("language") == "en" and pk.get("max_width") == 30 and TERM in pk.get("anchor_terms", [])
                and pk.get("siblings") == H[:4] and "wedding" not in str(pk), str(pk)[:300])
        old = T.Action(action_id="GA-ZZ-20261030-01", proposal=_text_prop("501"),
                       classification=T.Classification(T.ActionClass.AUTO), state=T.ActionState.VERIFIED,
                       run_id="r", created_at="2026-10-30T03:00:00+00:00", executed_at="2026-10-30T05:00:00+00:00")
        led_r = T.LedgerState(product=CODE, actions={old.action_id: old})
        h.check("TS3 ad vừa thay trong 14 ngày → không chọn lại",
                not TS.select_slots(ctl, pol, at, _metrics(), led_r, as_of=as_of)[0])
        live = dataclasses.replace(old, action_id="GA-ZZ-20261104-02", state=T.ActionState.PENDING_VETO,
                                   proposal=dataclasses.replace(_text_prop("501"), before={"ad_id": "801",
                                                                "field_type": "HEADLINE", "texts": list(H)}))
        gen2 = copygen.FakeGenerator([[GOOD]])
        res2 = TS.plan(ctx, ctl, pol, at, _metrics(), T.LedgerState(product=CODE, actions={live.action_id: live}),
                       as_of=as_of, generator=gen2)
        h.check("TS3 action chữ đang sống → mang đề xuất theo (G22), KHÔNG sinh chữ mới",
                not res2["proposals"] and len(res2["carry"]) == 1 and not gen2.packets, str(res2["notes"]))


# ----------------------------------------------------------------------------- TS4 phân lớp
def _t_classify(h: Harness, tmp: Path) -> None:
    from uac_autopilot import classify
    from uac_autopilot._selftests import selftest_guards as SG
    fx = SG._base()
    ctl = _text_control("AUTO")
    touched = T.LedgerState(product=CODE, changes=[SG._chg(10, T.Field.DAILY_BUDGET, 200.0, 250.0)])

    def cls(p, ctl_=ctl, led=touched, pol=fx.policy):
        return classify.classify(p, ctx=fx.ctx, control=ctl_, policy=pol, cells=fx.cells, quality=fx.quality,
                                 ledger=led, as_of=SG.AS_OF)
    c = cls(_text_prop())
    h.check("TS4 TEXT_SWAP lớp AUTO (policy) + hạn phủ quyết = auto_caps.veto_minutes",
            c.action_class is T.ActionClass.AUTO and c.veto_minutes == fx.policy.get("auto_caps.veto_minutes"),
            str(c))
    st = classify.initial_state(c, T.Mode.AUTO, T.GuardSummary(True, [], []), is_increase=True,
                                rule_id=T.RuleId.TEXT_SWAP)
    st2 = classify.initial_state(c, T.Mode.APPROVE, T.GuardSummary(True, [], []), is_increase=True,
                                 rule_id=T.RuleId.TEXT_SWAP)
    h.check("TS4 AUTO mode → PENDING_VETO (cửa sổ VETO như lệnh tăng); APPROVE → PENDING_APPROVAL",
            st is T.ActionState.PENDING_VETO and st2 is T.ActionState.PENDING_APPROVAL, f"{st} {st2}")
    h.check("TS4 lần đầu chạm camp → T1", cls(_text_prop(), led=T.LedgerState(product=CODE)).action_class
            is T.ActionClass.T1)
    pol = copy.deepcopy(fx.policy)
    pol.params["text_swap"]["class"] = "T2"
    h.check("TS4 text_swap.class = T2 → T2", cls(_text_prop(), pol=pol).action_class is T.ActionClass.T2)
    rb = _text_prop(before=H[:4] + [GOOD], after=H, rule=T.RuleId.WATCH_ROLLBACK, parent="GA-ZZ-20261101-01")
    cr = cls(rb)
    srb = classify.initial_state(cr, T.Mode.APPROVE, T.GuardSummary(True, [], []), is_increase=False,
                                 rule_id=T.RuleId.WATCH_ROLLBACK)
    h.check("TS4 hoàn chữ → AUTO, APPROVED ngay cả chế độ APPROVE (chiều an toàn)",
            cr.action_class is T.ActionClass.AUTO and srb is T.ActionState.APPROVED, f"{cr} {srb}")
    ctl2 = _text_control("AUTO")
    ctl2.campaigns["502"].text_languages = []
    h.check("TS4 camp không khai text_languages → CẤM", cls(_text_prop(), ctl_=ctl2).action_class
            is T.ActionClass.FORBIDDEN)
    ctl3 = _text_control("AUTO")
    ctl3.campaigns["502"].allowed_levers = [T.Field.DAILY_BUDGET]
    h.check("TS4 camp không có text_assets trong allowed_levers → CẤM",
            cls(_text_prop(), ctl_=ctl3).action_class is T.ActionClass.FORBIDDEN)
    from uac_autopilot import approvals
    blk = "\n".join(approvals._action_block(1, T.Action(action_id="GA-ZZ-20261104-05", proposal=_text_prop(),
                                                        classification=c, state=T.ActionState.PENDING_VETO,
                                                        run_id="r", created_at=SG.NOW.isoformat(),
                                                        veto_deadline=SG.NOW.isoformat()), None, None, SG.NOW))
    h.check("TS4 thư đề xuất in cũ → mới, không in số thô của danh sách", f"«{H[4]}» → «{GOOD}»" in blk
            and "Chữ quảng cáo" in blk and "{" not in blk, blk[:400])


# ----------------------------------------------------------------------------- TS5 guard G27
def _t_guard(h: Harness, tmp: Path) -> None:
    from uac_autopilot import guards as GU
    from uac_autopilot._selftests import selftest_guards as SG
    ad_live = {"ad_id": "801", "campaign_id": SG.CID, "ad_group_id": "701", "status": "ENABLED", "app_id": fakes.FAKE_APP,
               "currency": fakes.FAKE_CURRENCY, "approval_status": "APPROVED", "review_status": "REVIEWED",
               "headlines": list(H), "descriptions": list(D)}

    def base(fx):
        fx.control = _text_control("AUTO")
        fx.p = _text_prop()
        fx.live = dict(SG._live(), ad=copy.deepcopy(ad_live))
        fx.ledger.changes.append(SG._chg(10, T.Field.DAILY_BUDGET, 200.0, 250.0))

    def mk(extra=None, phase=T.Phase.EXECUTE):
        def f(fx):
            base(fx)
            if extra:
                extra(fx)
        return SG.build(f, phase=phase)

    act, g = mk(phase=T.Phase.PLAN)
    res = GU.evaluate(act, g, T.Phase.PLAN)
    h.check("TS5 lệnh chữ PLAN: bộ guard chữ (có G27, không G09/G13/G14/G18/G26), qua hết",
            [r.guard_id for r in res] == list(GU.TEXT_PLAN_GUARDS) and all(r.passed for r in res),
            "; ".join(f"{r.guard_id.value}:{r.reason}" for r in res if not r.passed))
    act, g = mk()
    res = GU.evaluate(act, g, T.Phase.EXECUTE)
    h.check("TS5 lệnh chữ EXECUTE: đủ bộ guard chữ, qua hết (G22 phủ quyết đã qua, G23 so danh sách)",
            [r.guard_id for r in res] == list(GU.TEXT_EXECUTE_GUARDS) and all(r.passed for r in res),
            "; ".join(f"{r.guard_id.value}:{r.reason}" for r in res if not r.passed))

    def g27(extra, phase=T.Phase.EXECUTE):
        a, gg = mk(extra, phase)
        return GU.g27_text(a, gg, phase)
    cases = {
        "đổi 2 dòng": lambda fx: setattr(fx, "p", _text_prop(after=H[:3] + [GOOD, "Glossary two"])),
        "khác ad trước/sau": lambda fx: setattr(fx, "p", dataclasses.replace(
            fx.p, after={"ad_id": "802", "field_type": "HEADLINE", "texts": H[:4] + [GOOD]})),
        "bộ kiểm chữ từ chối (URL)": lambda fx: setattr(fx, "p", _text_prop(after=H[:4] + ["Glossary www.x.com"])),
        "policy tắt": lambda fx: fx.policy.params["text_swap"].__setitem__("enabled", False),
        "cổng toàn vẹn trượt": lambda fx: setattr(fx.integrity, "passed", False),
        "người sửa camp (change_event live)": lambda fx: fx.events.append(T.ChangeEventRow(
            ts=SG.NOW - timedelta(days=2), customer_id=fakes.FAKE_ACCOUNT, campaign_id=SG.CID, resource_type="AD",
            operation="UPDATE", client_type="GOOGLE_ADS_WEB_CLIENT", user_hash="x", is_bot=False,
            changed_fields="app_ad.headlines")),
        "danh sách live lệch": lambda fx: fx.live["ad"].__setitem__("headlines", H[:4] + ["Someone else"]),
        "ad đang duyệt": lambda fx: fx.live["ad"].__setitem__("review_status", "REVIEW_IN_PROGRESS"),
        "ad tạm dừng": lambda fx: fx.live["ad"].__setitem__("status", "PAUSED"),
        "thiếu text_languages": lambda fx: setattr(fx.control.campaigns[SG.CID], "text_languages", []),
    }
    for name, mut in cases.items():
        r = g27(mut)
        h.check(f"TS5 G27 chặn: {name}", r.outcome is T.GuardOutcome.BLOCK, r.reason)
    other = T.Action(action_id="GA-ZZ-20261101-03", proposal=_text_prop(),
                     classification=T.Classification(T.ActionClass.AUTO), state=T.ActionState.EXECUTED,
                     run_id="r", created_at="2026-11-01T03:00:00+00:00", executed_at="2026-11-01T03:10:00+00:00")
    r = g27(lambda fx: fx.ledger.actions.__setitem__(other.action_id, other))
    h.check("TS5 G27 chặn: ad đã có lượt thay chữ trong 14 ngày", r.outcome is T.GuardOutcome.BLOCK, r.reason)

    def rb(fx):
        fx.p = _text_prop(before=H[:4] + [GOOD], after=H, rule=T.RuleId.WATCH_ROLLBACK, parent="GA-ZZ-20261101-03")
        fx.live["ad"]["headlines"] = H[:4] + [GOOD]
        fx.control.copy_policy = None            # bộ kiểm chữ không dựng được — hoàn vẫn phải chạy
        fx.ledger.actions[other.action_id] = other   # lệnh gốc trên sổ (giờ thực thi để xét người sửa SAU nó)
    r = g27(rb)
    h.check("TS5 G27 hoàn chữ: bỏ bộ kiểm chữ (khôi phục chữ cũ), so-và-đặt qua", r.passed, r.reason)
    r = g27(lambda fx: (rb(fx), fx.live["ad"].__setitem__("headlines", H)))
    h.check("TS5 G27 hoàn chữ khi live đã khác danh sách máy đặt (người sửa) → chặn", not r.passed, r.reason)
    # phản biện v2 (E): hoàn theo kết quả chấm phải tôn trọng người sửa ad SAU lệnh gốc (sổ hoặc change_event live)
    after_par = datetime(2026, 11, 2, 9, 0, tzinfo=timezone.utc).isoformat()
    r = g27(lambda fx: (rb(fx), fx.ledger.human_ad_edits.__setitem__(SG.CID, after_par)))
    h.check("TS5 G27 hoàn chữ theo chấm: người sửa ad sau lệnh gốc (sổ HUMAN_EDIT asset) → chặn", not r.passed,
            r.reason)
    r = g27(lambda fx: (rb(fx), fx.ledger.human_ad_edits.__setitem__(SG.CID, after_par)), phase=T.Phase.PLAN)
    h.check("TS5 G27 hoàn chữ theo chấm (pha PLAN): người sửa ad sau lệnh gốc → chặn", not r.passed, r.reason)
    r = g27(lambda fx: (rb(fx), fx.ledger.human_ad_edits.__setitem__(SG.CID, "2026-10-20T00:00:00+00:00")))
    h.check("TS5 G27 hoàn chữ: người sửa ad TRƯỚC lệnh gốc → không chặn", r.passed, r.reason)
    ev_ad = T.ChangeEventRow(ts=datetime(2026, 11, 2, 9, 0, tzinfo=timezone.utc), customer_id=fakes.FAKE_ACCOUNT,
                             campaign_id=SG.CID, resource_type="AD_GROUP_AD", operation="UPDATE",
                             client_type="GOOGLE_ADS_WEB_CLIENT", user_hash="x", is_bot=False,
                             changed_fields="ad.app_ad.descriptions")
    r = g27(lambda fx: (rb(fx), fx.events.append(ev_ad)))
    h.check("TS5 G27 hoàn chữ theo chấm: change_event live người sửa ad sau lệnh gốc → chặn", not r.passed, r.reason)
    ev_bud = dataclasses.replace(ev_ad, resource_type="CAMPAIGN_BUDGET", changed_fields="amount_micros")
    r = g27(lambda fx: (rb(fx), fx.events.append(ev_bud)))
    h.check("TS5 G27 hoàn chữ: người chỉ đổi ngân sách camp (không sửa ad) → không chặn", r.passed, r.reason)

    def rb_safe(fx):
        rb(fx)
        fx.p = dataclasses.replace(fx.p, evidence=dict(fx.p.evidence, safety=True, approval_status="DISAPPROVED"))
        fx.ledger.human_ad_edits[SG.CID] = after_par
        fx.events.append(ev_ad)
    r = g27(rb_safe)
    h.check("TS5 G27 hoàn chữ vì Google TỪ CHỐI dòng mới (an toàn) → không bị chặn bởi người sửa phần khác của ad",
            r.passed, r.reason)
    r = g27(lambda fx: (rb(fx), fx.ledger.actions.pop(other.action_id)))
    h.check("TS5 G27 hoàn chữ theo chấm mà sổ không có lệnh gốc → chặn (đọc lỗi = không hoàn)", not r.passed,
            r.reason)
    a, gg = mk(lambda fx: setattr(fx, "ledger", dataclasses.replace(fx.ledger, last_approver_activity=None)),
               T.Phase.PLAN)
    r21 = GU.g21_dead_man(a, gg, T.Phase.PLAN)
    h.check("TS5 G21: lâu không người duyệt → lệnh chữ AUTO phải chờ duyệt", not r21.passed, r21.reason)
    a, gg = mk(lambda fx: setattr(fx, "veto_deadline", SG.NOW + timedelta(minutes=30)))
    r22 = GU.g22_fresh(a, gg, T.Phase.EXECUTE)
    h.check("TS5 G22: lệnh chữ AUTO còn trong cửa sổ phủ quyết → chưa chạy", not r22.passed, r22.reason)


# ----------------------------------------------------------------------------- TS6–TS8 end-to-end
def _activate(fr: fakes.FakeRoot, raw: dict, E: Any) -> None:
    from uac_autopilot import config, ledger
    fr.write_control(raw)
    ctx = config.product_ctx(CODE)
    pol = config.load_policy(CODE)
    ctl = config.load_control(CODE, ctx)
    hs = config.computed_hashes(ctl, pol, config.load_approvers())
    raw["activation"].update(hs)
    raw["activation"].update(requested_by="ZzOwner", requested_at=E.NOW.isoformat())
    fr.write_control(raw)
    ledger.append(CODE, {"event": T.LedgerEvent.CONTROL_ACTIVATE.value, "product": CODE, "actor": "human:ZzOwner",
                         "approval": {"verb": "KICHHOAT", "by": "ZzOwner"}, **hs,
                         "detail": {"hashes": hs, "commit": E.COMMIT}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW - timedelta(days=30))


def _seed_touch(E: Any) -> None:
    """Một lần đổi ngân sách CŨ (20 ngày trước — hết cửa sổ theo dõi + cooldown) của bot trên 501: camp đã được máy
    chạm → lớp không bị nâng T1 vì 'lần đầu chạm'."""
    R = E._R()
    s0 = E._session(T.RunSlot.ADHOC, E.NOW - timedelta(days=20))
    E._seed_applied_increase(s0, "501", 1500.0, 1600.0, SEED_AID)
    R.reload_ledger(s0)
    # người duyệt vừa tương tác (dead-man G21 không nâng lệnh AUTO lên cần duyệt)
    from uac_autopilot import ledger
    ledger.append(CODE, {"event": T.LedgerEvent.ALERT.value, "product": CODE, "actor": "human:ZzLead1",
                         "note": "người duyệt tương tác (giả)", "detail": {"p": "P3", "code": "TEST", "text": "x"}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW - timedelta(days=1))


SEED_AID = f"GA-{CODE}-20261015-01"


def _t_e2e(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals, copygen, executor, ledger as L, reconcile, report
    from uac_autopilot._selftests import selftest_e2e as E
    TS = _ts()
    R = E._R()
    with fakes.fake_root(tmp / "e2e", control_mode="AUTO") as fr:
        E._scenario(fr, E.AS_OF)
        _activate(fr, _text_raw("AUTO"), E)
        _seed_touch(E)
        clk = {"now": E.NOW}
        client = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(), clock=lambda: clk["now"])
        client.add_ad("801", "501", H, D)
        fakes.write_text_scenario(fr, client, snap=E.AS_OF, perf_start=E.AS_OF - timedelta(days=30),
                                  perf_end=E.AS_OF - timedelta(days=1), impressions=_imp(), labels=_lab())
        sess = E._session(T.RunSlot.MAIN, E.NOW)
        h.check("TS6 kích hoạt giả AUTO có đòn chữ → ACTIVE", sess.activation.status is T.ActivationStatus.ACTIVE,
                f"{sess.activation.status.value} {sess.activation.mismatched}")
        sess.text_generator = copygen.FakeGenerator([["Practice in minutes", GOOD]])
        a = R.analyze(sess)
        tp = list(a.plan.text_swaps) if a.plan else []
        h.check("TS6 analyze: kế hoạch có TEXT_SWAP cho 501 + cờ D12T", len(tp) == 1 and tp[0].campaign_id == "501"
                and any(f.code is T.DiagCode.D12T for f in a.flags), str(sess.notes[-6:]))
        if not tp:
            return
        written = {str(p.campaign_id) for p in R._merge_proposals(a.plan, a.extra_proposals)
                   if p.field is not None and not T.is_text_field(p.field)}
        in_actions = [x for x in a.actions if x.proposal.rule_id is T.RuleId.TEXT_SWAP]
        h.check("TS6 một thay đổi/camp: camp có lệnh tiền/trạng thái lượt này thì KHÔNG kèm lệnh chữ",
                bool(in_actions) == ("501" not in written), f"{written} {[x.action_id for x in in_actions]}")
        aid = f"GA-{CODE}-{E.AS_OF:%Y%m%d}-90"
        gx = R.gctx_for(sess, a, todays_plan=[tp[0]])
        act = R.make_action(sess, a, tp[0], aid, gx)
        h.check("TS6 make_action: AUTO → PENDING_VETO với hạn phủ quyết (như lệnh tăng)",
                act.state is T.ActionState.PENDING_VETO and act.veto_deadline, f"{act.state} "
                f"{act.classification.reasons} {[(g.guard_id.value, g.reason) for g in act.guards if not g.passed]}")
        R.append_lines(sess, [L.action_entry(T.LedgerEvent.PROPOSED, act, sess.run, sess.hashes, actor="system",
                                             state=T.ActionState.PENDING_VETO.value)])
        R.append_lines(sess, [approvals.notified_line(CODE, [act], {})])
        clk["now"] = E.NOW + timedelta(hours=3)
        sp = E._session(T.RunSlot.POLL, clk["now"])
        R.promote_vetoed(sp)
        R.reload_ledger(sp)
        h.check("TS6 hết cửa sổ phủ quyết, không VETO → APPROVED", sp.ledger.actions[aid].state
                is T.ActionState.APPROVED, sp.ledger.actions[aid].state.value)
        a2 = R.analyze(sp)
        h.check("TS6 lượt sau: action chữ đang sống được mang theo (G22), không sinh chữ mới",
                len(a2.text_carry) == 1 and not (a2.plan and a2.plan.text_swaps), str(sp.notes[-4:]))
        n0 = len(client.calls)
        res = R.execute_stage(sp, a2, client)
        r = {x.action_id: x for x in res or []}.get(aid)
        reals = [c for c in client.calls[n0:] if c["kind"] == "real"]
        vals = [c for c in client.calls[n0:] if c["kind"] == "validate"]
        h.check("TS6 executor: validateOnly rồi ĐÚNG MỘT lệnh ads:mutate, chữ live = danh sách mới → EXECUTED",
                r is not None and r.state is T.ActionState.EXECUTED and len(reals) == 1
                and reals[0]["url"].rsplit("/", 1)[-1].startswith("ads") and vals
                and client.ads["801"]["headlines"] == H[:4] + [GOOD],
                f"{r.state.value if r else None} {r.message if r else ''} {client.kinds()[n0:]}")
        R.reload_ledger(sp)
        ex = [x for x in sp.lines if x.get("event") == "EXECUTED" and x.get("action_id") == aid]
        h.check("TS6 sổ: dòng EXECUTED của lệnh chữ, đọc lại = danh sách mới",
                ex and (ex[0].get("readback") or {}).get("value") == H[:4] + [GOOD], str(ex[:1])[:300])
        ces = executor._change_rows(client.read_change_events(fakes.FAKE_ACCOUNT, None, E.NOW - timedelta(days=1)),
                                    fakes.FAKE_ACCOUNT, fakes.FAKE_BOT)
        mine = [x for x in sp.lines if x.get("action_id") != SEED_AID]     # lệnh gieo không có change_event giả
        rc = reconcile.reconcile(CODE, mine, ces, bot_identities=[fakes.FAKE_BOT], control=sp.control,
                                 policy=sp.policy, now=clk["now"] + timedelta(days=2))
        h.check("TS6 đối soát: change_event AD của bot khớp dòng thực thi chữ → không DỪNG",
                not rc.kill, str(rc.mismatches)[:300])
        from uac_autopilot._selftests import selftest_approvals_exec as AX
        rcpt = approvals.build_receipt_email(sp.ctx, sp.ledger.actions[aid], r, "ABCDEFGHJK", "0" * 64,
                                             AX._directory(), sp.control)
        body = rcpt.get_body(preferencelist=("plain",)).get_content()
        h.check("TS6 biên nhận in cũ → mới", f"«{H[4]}» → «{GOOD}»" in body, body[:400])

        # ---- TS7 theo dõi: Google từ chối dòng mới → tự hoàn
        client.ads["801"]["line_status"][GOOD] = "DISAPPROVED"
        fakes.write_text_scenario(fr, client, snap=E.AS_OF2, perf_start=E.AS_OF - timedelta(days=30),
                                  perf_end=E.AS_OF2 - timedelta(days=1), impressions=_imp(), labels=_lab())
        clk["now"] = E.NOW2
        sw = E._session(T.RunSlot.REFRESH, clk["now"])
        aw = R.analyze(sw)
        wr = [w for w in aw.watch_results if w.action_id == aid]
        rbs = [x for x in aw.actions if x.proposal.parent_id == aid]
        h.check("TS7 dòng mới bị từ chối → phán HOÀN + lệnh hoàn chữ AUTO, APPROVED (không cần duyệt)",
                wr and wr[0].verdict is T.WatchVerdict.REVERT and rbs
                and rbs[0].proposal.rule_id is T.RuleId.WATCH_ROLLBACK and rbs[0].state is T.ActionState.APPROVED,
                f"{[(w.verdict.value, w.numbers.get('why')) for w in wr]} "
                f"{[(x.state.value, x.classification.reasons, [(g.guard_id.value, g.reason) for g in x.guards if not g.passed]) for x in rbs]}")
        R.record_plan(sw, aw, rules={T.RuleId.WATCH_ROLLBACK})
        R.reload_ledger(sw)
        n1 = len(client.calls)
        res2 = R.execute_stage(sw, aw, client)
        rr = [x for x in res2 or [] if rbs and x.action_id in {y.action_id for y in sw.ledger.actions.values()
                                                               if y.proposal.parent_id == aid}]
        R.reload_ledger(sw)
        h.check("TS7 lệnh hoàn chạy: writer --text-restore → chữ cũ trở lại, lệnh cha ROLLED_BACK",
                rr and rr[0].state is T.ActionState.EXECUTED and client.ads["801"]["headlines"] == H
                and sw.ledger.actions[aid].state is T.ActionState.ROLLED_BACK,
                f"{[(x.state.value, x.message) for x in rr]} {client.kinds()[n1:]} {sw.ledger.actions[aid].state}")
        h.check("TS7 dòng bị hoàn vào danh sách đen (không bao giờ đề xuất lại)",
                _cg().key(GOOD) in TS.blacklist(sw.ledger))
        doc = report.build_decisions(run=sw.run, ctx=sw.ctx, control=sw.control, policy=sw.policy,
                                     activation=sw.activation, kill=sw.kill, mode=sw.mode, integrity=aw.integrity,
                                     bundle=aw.bundle, metrics=aw.metrics, cells=aw.cells, quality=aw.quality,
                                     flags=aw.flags, plan=aw.plan, actions=aw.actions, ledger=sw.ledger,
                                     text_slots=aw.text_slots)
        md = report.render_markdown(doc)
        h.check("TS8 báo cáo: mục 'Chữ quảng cáo đã thay' có cũ → mới, lý do, lệnh hoàn",
                "Chữ quảng cáo đã thay" in md and f"«{H[4]}» → «{GOOD}»" in md and "hoàn của" in md, md[-1500:])
        errs = report.lint_markdown(report.report_path(CODE, sw.run.as_of), md)
        h.check("TS8 báo cáo có mục chữ vẫn qua cổng hình thức (scripts/report_lint.py, lỗi chặn = 0)", not errs,
                str(errs)[:400])
        rows = TS.loop_rows(sw.ledger)
        h.check("TS8 kết quả cho loop content: chữ máy viết + phán quyết HOÀN",
                rows and rows[0]["text"] == GOOD and rows[0]["verdict"] == "REVERT", str(rows))
        cmds = R.pull_commands(sw)
        h.check("TS8 MAIN kéo thêm preset ad_text khi có camp bật đòn chữ",
                any("ad_text" in c for c in cmds), str([c[c.index("--preset") + 1] for c in cmds if "--preset" in c]))
    with fakes.fake_root(tmp / "nopull", control_mode="SHADOW") as fr:
        E._scenario(fr, E.AS_OF)
        s0 = E._session(T.RunSlot.MAIN, E.NOW)
        h.check("TS8 không camp nào bật đòn chữ → KHÔNG kéo ad_text",
                not any("ad_text" in c for c in R.pull_commands(s0)))


def _t_watch(h: Harness, tmp: Path) -> None:
    """Phán quyết theo dõi thuần hàm: người sửa → không hoàn; chấm +14 ngày đạt / không đạt."""
    from uac_autopilot._selftests import selftest_guards as SG
    TS = _ts()
    pol = T.PolicyBundle(product=CODE, global_={}, params=copy.deepcopy(fakes.SAMPLE_POLICY["_default"]), sha="")
    t0 = datetime(2026, 10, 15, 4, 0, tzinfo=timezone.utc)
    after = H[:4] + [GOOD]
    act = T.Action(action_id="GA-ZZ-20261015-01", proposal=_text_prop("501"),
                   classification=T.Classification(T.ActionClass.AUTO), state=T.ActionState.EXECUTED, run_id="r",
                   created_at=t0.isoformat(), executed_at=t0.isoformat(), executed_after=after)
    led = T.LedgerState(product=CODE, actions={act.action_id: act})

    def ad_text(texts, *, new_share: float, label: str = "GOOD", status: str = "APPROVED", snap: str = "2026-10-31"):
        aids = {t: f"9{i}" for i, t in enumerate(texts)}
        lines = [{"position": i, "text": t, "approval_status": status if t == GOOD else "APPROVED",
                  "review_status": "REVIEWED", "label": label if t == GOOD else "GOOD", "asset_id": aids[t]}
                 for i, t in enumerate(texts)]
        perf = {}
        for t in texts:
            per_day = 100.0 * new_share / (1 - new_share) / 4 * 4 if t == GOOD else 25.0
            perf[("801", "HEADLINE", aids[t])] = {(date(2026, 10, 16) + timedelta(days=k)).isoformat():
                                                  {"impressions": per_day, "conversions": 0.0, "label": "GOOD"}
                                                  for k in range(15)}
        return {"snapshot_date": snap, "perf_end": "2026-10-30",
                "campaigns": {"501": {"801": {"status": "ENABLED", "review_status": "REVIEWED",
                                              "lines": {"HEADLINE": lines, "DESCRIPTION": []}}}}, "perf": perf}
    mets = _metrics("501")
    now = datetime(2026, 10, 31, 4, 0, tzinfo=timezone.utc)
    w = TS.watch(act, ad_text(after, new_share=0.2), mets, led, pol, now=now)
    h.check("TS7 chấm +14 ngày: phần hiển thị đạt, nhãn không LOW → GIỮ", w.verdict is T.WatchVerdict.KEEP
            and w.rollback is None, str(w.numbers))
    w = TS.watch(act, ad_text(after, new_share=0.001), mets, led, pol, now=now)
    h.check("TS7 chấm +14 ngày: phần hiển thị < ngưỡng so với dòng cũ → HOÀN (đề xuất hoàn chữ)",
            w.verdict is T.WatchVerdict.REVERT and w.rollback is not None
            and w.rollback.after["texts"] == H and w.rollback.before["texts"] == after, str(w.numbers))
    w = TS.watch(act, ad_text(after, new_share=0.2, label="LOW"), mets, led, pol, now=now)
    h.check("TS7 chấm +14 ngày: nhãn LOW → HOÀN", w.verdict is T.WatchVerdict.REVERT, str(w.numbers))
    w = TS.watch(act, ad_text(after, new_share=0.2), mets, led, pol, now=t0 + timedelta(days=3))
    h.check("TS7 trước hạn chấm, dòng mới được duyệt → CHỜ", w.verdict is T.WatchVerdict.PENDING, str(w.numbers))
    w = TS.watch(act, ad_text(after, new_share=0.2, status="APPROVED_LIMITED", snap="2026-10-16"), mets, led, pol,
                 now=t0 + timedelta(days=1))
    h.check("TS7 dòng mới bị GIỚI HẠN → tự hoàn ngay (không chờ hạn chấm)", w.verdict is T.WatchVerdict.REVERT
            and w.rollback is not None, str(w.numbers))
    w = TS.watch(act, ad_text(H[:4] + ["Human wrote this"], new_share=0.2), mets, led, pol, now=now)
    h.check("TS7 người đã sửa chữ ad (live khác danh sách máy đặt) → GIỮ, KHÔNG hoàn",
            w.verdict is T.WatchVerdict.KEEP and w.rollback is None and w.numbers.get("human"), str(w.numbers))
    led_h = T.LedgerState(product=CODE, actions=dict(led.actions), changes=[T.ChangeRecord(
        ts=(t0 + timedelta(days=2)).isoformat(), campaign_id="501", field=T.Field.TARGET_CPA, before=9.0, after=9.2,
        actor_kind="human")])
    w = TS.watch(act, ad_text(after, new_share=0.001), mets, led_h, pol, now=now)
    # phản biện v2 (E): người đổi tCPA/ngân sách camp KHÔNG phải "người sửa ad" → vẫn chấm và hoàn theo kết quả
    h.check("TS7 người chỉ đổi tCPA camp sau lệnh (không sửa ad) → vẫn chấm: chấm xấu → HOÀN",
            w.verdict is T.WatchVerdict.REVERT and w.rollback is not None and not w.numbers.get("human"),
            str(w.numbers))
    from uac_autopilot import ledger as L_
    led_a = T.LedgerState(product=CODE, actions=dict(led.actions))
    L_._apply_human_edit(led_a, {"campaign_id": "501", "ts": (t0 + timedelta(days=3)).isoformat(),
                                 "detail": {"lever": "asset", "ts": (t0 + timedelta(days=3)).isoformat()}},
                         t0 + timedelta(days=3), pol)
    w = TS.watch(act, ad_text(after, new_share=0.001), mets, led_a, pol, now=now)
    h.check("TS7 người sửa ad (HUMAN_EDIT asset) sau lệnh → GIỮ, không hoàn dù chấm xấu",
            w.verdict is T.WatchVerdict.KEEP and w.rollback is None and w.numbers.get("human"), str(w.numbers))
    led_g = T.LedgerState(product=CODE, actions=dict(led.actions))
    L_._apply_human_edit(led_g, {"campaign_id": "501", "ts": (t0 + timedelta(days=3)).isoformat(),
                                 "detail": {"lever": "asset", "actor_kind": "google_auto"}}, t0 + timedelta(days=3), pol)
    w = TS.watch(act, ad_text(after, new_share=0.001), mets, led_g, pol, now=now)
    h.check("TS7 tự động hoá Google đổi asset (không phải người) → vẫn chấm: chấm xấu → HOÀN",
            w.verdict is T.WatchVerdict.REVERT, str(w.numbers))
    led_b = T.LedgerState(product=CODE, actions=dict(led.actions), changes=[T.ChangeRecord(
        ts=(t0 + timedelta(hours=12)).isoformat(), campaign_id="501", field=T.Field.DAILY_BUDGET, before=100,
        after=90, actor_kind="human")])
    w = TS.watch(act, ad_text(after, new_share=0.2, status="DISAPPROVED", snap="2026-10-16"), mets, led_b, pol,
                 now=t0 + timedelta(days=1))
    h.check("TS7 người cắt ngân sách camp + dòng mới bị Google TỪ CHỐI → vẫn tự hoàn ngay (an toàn)",
            w.verdict is T.WatchVerdict.REVERT and w.rollback is not None
            and (w.rollback.evidence or {}).get("safety") is True, str(w.numbers))
    w = TS.watch(act, ad_text(after, new_share=0.2, status="DISAPPROVED", snap="2026-10-16"), mets, led_a, pol,
                 now=t0 + timedelta(days=4))
    h.check("TS7 người sửa phần khác của ad + dòng mới bị TỪ CHỐI → vẫn hoàn dòng bị từ chối (an toàn)",
            w.verdict is T.WatchVerdict.REVERT and w.rollback is not None, str(w.numbers))
    w = TS.watch(act, dict(ad_text(after, new_share=0.2), snapshot_date="2026-10-10"), mets, led, pol, now=now)
    h.check("TS7 chưa có bản chụp sau lệnh → CHỜ (đọc lỗi = không hoàn)", w.verdict is T.WatchVerdict.PENDING)
    h.check("TS7 hoàn qua thư (HOAN) dùng đúng đường hoàn chữ",
            __import__("uac_autopilot.watch", fromlist=["x"]).rollback_proposal(
                act, rule_id=T.RuleId.EMAIL_ROLLBACK).after["texts"] == H)
    from uac_autopilot import ledger as L
    st = T.LedgerState(product=CODE)
    pol2 = T.PolicyBundle(product=CODE, global_={}, params=copy.deepcopy(fakes.SAMPLE_POLICY["_default"]), sha="")
    L._apply_human_edit(st, {"campaign_id": "501", "ts": "2026-11-01T00:00:00+00:00",
                             "detail": {"lever": "asset"}}, datetime(2026, 11, 1, tzinfo=timezone.utc), pol2)
    h.check("TS7 người sửa asset/ad → đòn chữ của camp đóng băng human_quiet_days ngày",
            "501|text_assets" in st.lever_frozen_until, str(st.lever_frozen_until))
    _ = SG


# ----------------------------------------------------------------------------- TS9 thay chữ theo key content (SPEC v3)
KH = ["Quiz every single day", "Daily quiz practice", "Learn faster with a quiz", "Short quiz drills", "Weak line here"]
KD = ["Take a quiz in a few minutes each day", "Practice with a daily quiz and track progress",
      "Study smarter with short drills", "Build memory with spaced review", "Learn at your own pace offline"]


def _k_raw() -> dict:
    """Control v2 giả: camp 501 khai ad group 7011 (K = quiz, en) + 7012 (mixed, en), bật đòn chữ."""
    raw = fakes.sample_control_v2(mode="AUTO")
    raw["copy_policy"] = copy.deepcopy(COPY_POLICY)
    for c in raw["campaigns"]:
        if c["campaign_id"] == "501":
            c["allowed_levers"] = list(c["allowed_levers"]) + ["text_assets"]
    return raw


def _t_k(h: Harness, tmp: Path) -> None:
    """SPEC v3 §C.4.1 mục 6: ad group khai K → dòng mới KHÔNG bị ép thuật ngữ cốt lõi ("dictionary"), độ phủ K theo
    cả ad group, dòng mang chủ đề ngoài K bị loại, gói copygen có ad_group_name / key_content / required_terms /
    avoid_terms; ad group mixed → luật cốt lõi v2; ad group chưa khai → không thay; ad group test đang mở → không đụng."""
    from uac_autopilot import config, copygen, facts
    TS = _ts()
    as_of = date(2026, 11, 4)

    def scenario(fr, ads: list[tuple[str, str, list, list]], low_ad: Optional[str] = None) -> Any:
        """Ad của camp 501 theo ad group; chỉ `low_ad` (mặc định ad đầu) có dòng LOW / hiển thị thấp ở headline 5."""
        client = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs())
        for ad_id, ag, hs, ds in ads:
            client.add_ad(ad_id, "501", hs, ds, ad_group=ag)
        tgt = low_ad or ads[0][0]
        imp = (lambda ad, ft, i, t, d: 2.0 if (ad == tgt and ft == "HEADLINE" and i == 4) else 200.0)
        lab = (lambda ad, ft, i, t, d: "LOW" if (ad == tgt and ft == "HEADLINE" and i == 4) else "GOOD")
        fakes.write_text_scenario(fr, client, snap=as_of, perf_start=as_of - timedelta(days=30),
                                  perf_end=as_of - timedelta(days=1), impressions=imp, labels=lab)
        return facts.load_ad_text(config.product_ctx(CODE), config.load_control(CODE), as_of=as_of)

    with fakes.fake_root(tmp / "k", control_mode="AUTO") as fr:
        fr.write_control(_k_raw())
        fr.write_core(fakes.sample_product_core_v2())
        ctx, ctl, pol = config.product_ctx(CODE), config.load_control(CODE), config.load_policy(CODE)
        led = T.LedgerState(product=CODE)
        # camp 501 là camp role core: mức tối thiểu cốt lõi CẤP CAMP vẫn áp (6.6) — ad group mixed 7012 mang chủ đề
        # cốt lõi giữ mức đó; dòng thay trong ad group quiz không bị ép thuật ngữ cốt lõi
        at = scenario(fr, [("801", "7011", KH, KD), ("802", "7012", H, D)], low_ad="801")
        gen = copygen.FakeGenerator([["Glyph drills each day", "Practice made easy each day"]])
        res = TS.plan(ctx, ctl, pol, at, _metrics(), led, as_of=as_of, generator=gen)
        p = res["proposals"][0] if res["proposals"] else None
        h.check("TS9 ad group K (quiz): dòng mới KHÔNG mang thuật ngữ K / cốt lõi vẫn qua (độ phủ K tính trên cả ad "
                "group); dòng mang chủ đề ngoài K (glyph) bị loại",
                p is not None and p.after["texts"] == KH[:4] + ["Practice made easy each day"]
                and p.evidence.get("anchor_mode") == "k" and p.evidence.get("key_content") == [fakes.FAKE_KC_THEME]
                and p.evidence["rejected"] and p.evidence["rejected"][0]["i"] == 0, str(p.after if p else res["notes"]))
        pk = gen.packets[0] if gen.packets else {}
        h.check("TS9 gói copygen theo K: ad_group_name, key_content, required_terms (thuật ngữ K), avoid_terms (chủ đề "
                "ngoài K) — chỉ là dữ liệu", pk.get("key_content") == [fakes.FAKE_KC_THEME]
                and fakes.FAKE_KC_THEME in pk.get("required_terms", []) and fakes.FAKE_KC_THEME2 in pk.get("avoid_terms",
                                                                                                           [])
                and pk.get("ad_group_name") == "EN quiz" and pk.get("anchor_terms") == pk.get("required_terms")
                and TERM not in pk.get("anchor_terms", []), str(pk)[:300])
        h.check("TS9 prompt copygen theo K không ép mọi dòng chứa thuật ngữ",
                "không bắt buộc" in copygen.build_prompt(pk) and "Mỗi dòng phải chứa" not in copygen.build_prompt(pk))
        # mixed → luật cốt lõi v2 (dòng mới phải mang thuật ngữ cốt lõi)
        at_m = scenario(fr, [("802", "7012", H, D)])
        gen_m = copygen.FakeGenerator([["Practice made easy each day", GOOD]])
        res_m = TS.plan(ctx, ctl, pol, at_m, _metrics(), led, as_of=as_of, generator=gen_m)
        pm = res_m["proposals"][0] if res_m["proposals"] else None
        h.check("TS9 ad group mixed → luật cốt lõi v2: dòng không mang thuật ngữ cốt lõi bị loại, dòng có thì qua",
                pm is not None and pm.after["texts"][4] == GOOD and pm.evidence.get("anchor_mode") == "v2"
                and TERM in (gen_m.packets[0].get("anchor_terms") or []), str(res_m["notes"]))
        # ad group chưa khai (camp đã khai ad_groups) → không thay
        at_u = scenario(fr, [("803", "7099", KH, KD)])
        gen_u = copygen.FakeGenerator([["Practice made easy each day"]])
        res_u = TS.plan(ctx, ctl, pol, at_u, _metrics(), led, as_of=as_of, generator=gen_u)
        h.check("TS9 ad group chưa khai trong control → không thay chữ, không gọi bộ sinh",
                not res_u["proposals"] and not gen_u.packets and any("chưa khai" in x for x in res_u["notes"]),
                str(res_u["notes"]))
        # ad group test đang mở → luật thay chữ không đụng (§D.5)
        tid = "GA-ZZ-20261101-9001"
        rec = fakes.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="test", test_id=tid,
                                          cell=fakes.CELL_M1, key_content=(fakes.FAKE_KC_THEME,), ad_group_ids=["7011"],
                                          source_campaign_id=None, parent="501")
        led_t = T.LedgerState(product=CODE, struct_created=[{**rec, "_ts": "2026-11-01T03:00:00+00:00"}],
                              test_lines=[{"event": "TEST_REQUEST", "ts": "2026-11-01T01:00:00+00:00", "seq": 1,
                                           "detail": {"test_id": tid, "cell": fakes.CELL_M1, "market": "M1"}},
                                          {"event": "TEST_PLAN", "ts": "2026-11-01T01:00:00+00:00", "seq": 2,
                                           "detail": {"test_id": tid, "plan": {"split": "ADGROUP",
                                                                               "cell": fakes.CELL_M1},
                                                      "plan_sha256": "a" * 64,
                                                      "confirm_expires_at": "2026-11-04T01:00:00+00:00"}},
                                          {"event": "TEST_CONFIRM", "ts": "2026-11-01T02:00:00+00:00", "seq": 3,
                                           "detail": {"test_id": tid, "plan_sha256": "a" * 64}}])
        slots, _f, notes = TS.select_slots(ctl, pol, at, _metrics(), led_t, as_of=as_of)
        h.check("TS9 ad group test đang mở (frozen_entities) → không chọn chỗ thay chữ", not slots, str(notes))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("text_swap")
    with fakes.no_network():
        for name, fn in (("config", _t_config), ("gate", _t_gate), ("select", _t_select), ("classify", _t_classify),
                         ("guard", _t_guard), ("watch", _t_watch), ("e2e", _t_e2e), ("key_content", _t_k)):
            h.guarded(f"khối {name} chạy hết", lambda fn=fn, name=name: fn(h, tmp / name))
    return h.result()
