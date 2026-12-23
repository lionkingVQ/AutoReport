"""Selftest nhóm product_core — đặc tính cốt lõi theo sản phẩm (SPEC v2 §A) nối vào UAC Autopilot, offline, ZZ giả.

PC1 nạp + băm: load_control nạp product_core (FINAL/DRAFT dùng được), băm CHUNG vào control_sha (sửa core = đổi
    control_sha); thiếu / JSON hỏng / sai mã / mẫu bảo vệ trúng đối thủ → KHÔNG ném, core_reason có lý do,
    effective_mode tối đa SHADOW kể cả ACTIVE + runner; open_session ghi chú lý do.
PC2 facts: load_assets giữ chữ asset (cột theo app `asset.textAsset.text` và cột preset `asset.text_asset.text`);
    file thiếu cột chữ → không có khoá asset_texts (không đếm thành độ phủ 0).
PC3 độ phủ (core_text.coverage): đếm dòng đang chạy, bỏ dòng bị từ chối / tắt; dòng thiếu chủ đề.
PC4 chọn gỡ (core_text.split_candidates): dòng mang chủ đề duy nhất → GIỮ; dòng không mang chủ đề / có dòng mang
    chủ đề khác → gỡ được; asset bị từ chối luôn gỡ được; chữ chưa đọc được + camp đang thiếu → GIỮ; product_core
    không dùng được hoặc không có chữ → không gỡ dòng chữ nào; ảnh/video không bị ảnh hưởng.
PC5 guard ghi chữ (core_text.text_write_check): fail-closed (core thiếu, thiếu danh sách hiện tại, dòng gỡ không có
    thật, sai loại trường, dòng rỗng); độ phủ sau < min và không tăng → chặn; thay dòng mang chủ đề bằng dòng mang
    chủ đề → qua; tăng độ phủ từ 0 → qua; chữ cấm → chặn; require_final với DRAFT → chặn.
PC6 qua analyze: D12 đánh dấu asset mang chủ đề; D21 (P2) khi camp thiếu chủ đề; brief R9 GIỮ dòng mang chủ đề duy
    nhất + dòng "Thiếu chủ đề cốt lõi" kèm thuật ngữ; camp có hai dòng mang chủ đề → được thay dòng yếu.
PC7 báo cáo: mục "Chủ đề cốt lõi trong chữ quảng cáo", JSON quyết định KHÔNG chứa chữ asset; core thiếu → lý do
    SHADOW trong chế độ + khoảng trống dữ liệu.
"""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
AS_OF = date(2026, 11, 4)
NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)
TERM = fakes.FAKE_CORE_TERM
THEME = fakes.FAKE_CORE_THEME
SECRET_LINE = "Zed quokka marmalade"          # chữ asset riêng để dò rò rỉ vào JSON quyết định


def _C():
    from uac_autopilot import config
    return config


def _CT():
    from uac_autopilot import core_text
    return core_text


def _active(ctl: T.ControlFile) -> T.Activation:
    return T.Activation(T.ActivationStatus.ACTIVE, {}, {}, {}, mismatched=[])


def _texts_rows(rows: list[tuple[str, str, str, str]], *, col: str = "asset.textAsset.text",
                cid: str = "501") -> list[dict]:
    """[(asset_id, field_type, text, approval_status)] → dòng asset_content."""
    return [{"asset.id": aid, "asset.type": "TEXT", col: txt, "campaign.id": cid, "field_type": ft,
             "approval_status": st, "enabled": "True", "app_id": fakes.FAKE_APP} for aid, ft, txt, st in rows]


def _asset_files(fr, as_of: date, content: list[dict], perf: list[tuple[str, str, int, float, str]]) -> None:
    """asset_performance 7 ngày (camp 501) + asset_content bản chụp — cùng khuôn selftest_ops."""
    end = as_of - timedelta(days=1)
    start = end - timedelta(days=6)
    rows = []
    for i in range(7):
        d = (start + timedelta(days=i)).isoformat()
        for aid, ft, impr, conv, label in perf:
            rows.append({"campaign.resourceName": f"customers/{fakes.FAKE_ACCOUNT}/campaigns/501",
                         "campaign.name": "x", "campaign.id": "501", "metrics.impressions": impr,
                         "metrics.conversions": conv, "metrics.costMicros": impr / 100.0, "segments.date": d,
                         "asset.id": aid, "asset.type": "TEXT", "adGroupAdAssetView.fieldType": ft,
                         "adGroupAdAssetView.performanceLabel": label, "app_id": fakes.FAKE_APP})
    fakes._write_csv(fakes.gads_file(fr, "asset_performance", f"{start}_{end}"), rows)
    fakes._write_csv(fakes.gads_file(fr, "asset_content", (as_of - timedelta(days=2)).isoformat()), content)


# headline 8101 mang chủ đề + yếu (IPM thấp); 8102/8103 không mang chủ đề; description 8104 không mang chủ đề
PERF = [("8101", "HEADLINE", 9000, 2.0, "LOW"), ("8102", "HEADLINE", 9000, 30.0, "GOOD"),
        ("8103", "HEADLINE", 9000, 28.0, "GOOD"), ("8104", "DESCRIPTION", 5000, 10.0, "GOOD"),
        ("8105", "MARKETING_IMAGE", 3000, 5.0, "GOOD")]


def _content(*, second_carrier: bool = False) -> list[dict]:
    return _texts_rows([
        ("8101", "HEADLINE", f"Zed {TERM} app", "APPROVED"),
        ("8102", "HEADLINE", f"Fast {TERM} search" if second_carrier else "Fast and simple", "APPROVED"),
        ("8103", "HEADLINE", "Learn every day", "APPROVED"),
        ("8104", "DESCRIPTION", SECRET_LINE, "APPROVED")])


# ----------------------------------------------------------------------------- PC1
def _t_load(h: Harness, tmp: Path) -> None:
    C = _C()
    with fakes.fake_root(tmp / "pc1", control_mode="AUTO") as fr:
        cf = C.load_control(CODE)
        h.check("PC1 core FINAL nạp được, không lý do", cf.product_core is not None and cf.core_reason == ""
                and cf.core_status == "FINAL" and bool(cf.core_sha), cf.core_reason)
        kill0 = T.KillState()
        h.check("PC1 core dùng được + ACTIVE + runner → AUTO",
                C.effective_mode(cf, _active(cf), kill0, is_runner=True) is T.Mode.AUTO)
        raw = C.load_control_raw(CODE)
        sha0 = cf.sha
        h.check("PC1 control_sha băm chung product_core", sha0 == C.control_sha(raw, core_sha=cf.core_sha)
                and sha0 != C.control_sha(raw))
        core2 = fakes.sample_product_core(CODE)
        core2["core_themes"][0]["uac"]["min_text_assets"]["DESCRIPTION"] = 2
        fr.write_core(core2)
        cf2 = C.load_control(CODE)
        h.check("PC1 sửa product_core → đổi control_sha (về SHADOW tới khi KICHHOAT lại)",
                cf2.sha != sha0 and cf2.core_reason == "")
        fr.write_core(fakes.sample_product_core(CODE, status="DRAFT"))
        cfd = C.load_control(CODE)
        h.check("PC1 DRAFT vẫn dùng được (chỉ thêm ràng buộc) + cảnh báo",
                cfd.product_core is not None and cfd.core_status == "DRAFT"
                and any("DRAFT" in w for w in cfd.core_warnings), str(cfd.core_warnings))

        bad_cases = {
            "thiếu file": None,
            "JSON hỏng": "{not json",
            "sai mã sản phẩm": {**fakes.sample_product_core(CODE), "product": fakes.FAKE_OTHER_CODE},
            "mẫu bảo vệ trúng brand chủ": {**fakes.sample_product_core(CODE), "protected_keywords": [
                {**fakes.sample_product_core(CODE)["protected_keywords"][0], "pattern": "zeebrand"}]},
            "không có chủ đề": {**fakes.sample_product_core(CODE), "core_themes": []},
        }
        for label, data in bad_cases.items():
            fr.write_core(data)
            try:
                cfx = C.load_control(CODE)
            except Exception as e:  # noqa: BLE001
                h.check(f"PC1 {label}: load_control không ném", False, f"{type(e).__name__}: {e}")
                continue
            h.check(f"PC1 {label}: core None + lý do", cfx.product_core is None and bool(cfx.core_reason),
                    cfx.core_reason)
            h.check(f"PC1 {label}: ACTIVE + runner vẫn tối đa SHADOW",
                    C.effective_mode(cfx, _active(cfx), kill0, is_runner=True) is T.Mode.SHADOW)
        # phản biện v2 (agnostic F4): mẫu bảo vệ cũng khớp tên đối thủ → chỉ CẢNH BÁO (lúc chạy tên đối thủ tự bị trừ
        # trước khi khớp) — keyword cốt lõi là chuỗi con của tên đối thủ vẫn khai được, sản phẩm không kẹt SHADOW
        fr.write_core({**fakes.sample_product_core(CODE), "protected_keywords": [
            {**fakes.sample_product_core(CODE)["protected_keywords"][0], "pattern": "rivalapp"}]})
        cfr = C.load_control(CODE)
        h.check("PC1 mẫu bảo vệ khớp tên đối thủ: core vẫn nạp + cảnh báo (không chặn)",
                cfr.product_core is not None and cfr.core_reason == ""
                and any("đối thủ" in w for w in cfr.core_warnings), f"{cfr.core_reason} | {cfr.core_warnings}")
        fr.write_core(None)
        from uac_autopilot import run as R
        sess = R.open_session(CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False)
        h.check("PC1 open_session: ghi chú lý do product_core", any("product_core" in n for n in sess.notes),
                str(sess.notes)[:300])
        fr.write_core(fakes.sample_product_core(CODE))


# ----------------------------------------------------------------------------- PC2 + PC3
def _t_facts(h: Harness, tmp: Path) -> None:
    from uac_autopilot import facts
    C, CT = _C(), _CT()
    with fakes.fake_root(tmp / "pc2") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        content = _content() + _texts_rows([("8106", "DESCRIPTION", f"Your {TERM} offline", "DISAPPROVED"),
                                            ("8105", "MARKETING_IMAGE", "", "APPROVED")])
        content[-1]["asset.type"] = "IMAGE"
        _asset_files(fr, AS_OF, content, PERF)
        ctx = C.product_ctx(CODE)
        ctl = C.load_control(CODE, ctx)
        got = facts.load_assets(ctx, ctl, as_of=AS_OF).get("501") or {}
        tx = {(r["asset_id"], r["field_type"]): r for r in got.get("asset_texts") or []}
        h.check("PC2 load_assets giữ chữ HEADLINE/DESCRIPTION nguyên văn, không giữ ảnh",
                tx.get(("8101", "HEADLINE"), {}).get("text") == f"Zed {TERM} app"
                and ("8105", "MARKETING_IMAGE") not in tx and len(tx) == 5, str(tx)[:300])
        h.check("PC2 trạng thái duyệt đi kèm chữ", tx.get(("8106", "DESCRIPTION"), {}).get("approval_status")
                == "DISAPPROVED")
        cov = CT.coverage(ctl, got)
        h.check("PC3 độ phủ: 1 headline mang chủ đề; description bị từ chối không tính → thiếu DESCRIPTION",
                cov is not None and cov["themes"][THEME] == {"HEADLINE": 1, "DESCRIPTION": 0}
                and [g["field"] for g in cov["gaps"]] == ["DESCRIPTION"], str(cov))
        off = dict(got)
        off["asset_texts"] = [dict(r, enabled="False") if r["asset_id"] == "8101" else r for r in got["asset_texts"]]
        cov_off = CT.coverage(ctl, off)
        h.check("PC3 dòng đang tắt không tính", cov_off["themes"][THEME]["HEADLINE"] == 0)
        # cột chữ theo preset gốc (asset.text_asset.text)
        _asset_files(fr, AS_OF, _texts_rows([("8101", "HEADLINE", f"A {TERM}", "APPROVED")],
                                            col="asset.text_asset.text"), PERF)
        g2 = facts.load_assets(ctx, ctl, as_of=AS_OF).get("501") or {}
        h.check("PC2 đọc được cột preset asset.text_asset.text",
                [r["text"] for r in g2.get("asset_texts") or []] == [f"A {TERM}"], str(g2.get("asset_texts")))
        # file thiếu cột chữ → không có khoá (không đếm thành 0)
        rows = _texts_rows([("8101", "HEADLINE", "x", "APPROVED")])
        for r in rows:
            r.pop("asset.textAsset.text")
        _asset_files(fr, AS_OF, rows, PERF)
        g3 = facts.load_assets(ctx, ctl, as_of=AS_OF).get("501") or {}
        h.check("PC2 thiếu cột chữ → không có asset_texts, coverage None (không báo thiếu giả)",
                "asset_texts" not in g3 and g3.get("asset_texts_unreadable") == 1 and CT.coverage(ctl, g3) is None,
                str(g3)[:200])


# ----------------------------------------------------------------------------- PC4 + PC5
def _t_core_text(h: Harness, tmp: Path) -> None:
    C, CT = _C(), _CT()
    with fakes.fake_root(tmp / "pc4") as fr:
        ctl = C.load_control(CODE)
        rows = [{"asset_id": a, "field_type": f, "text": t, "approval_status": s, "enabled": "True"}
                for a, f, t, s in (("1", "HEADLINE", f"Zed {TERM}", "APPROVED"), ("2", "HEADLINE", "Fast", "APPROVED"),
                                   ("3", "HEADLINE", "Daily", "APPROVED"), ("4", "HEADLINE", f"No {TERM}", "DISAPPROVED"),
                                   ("5", "DESCRIPTION", f"Best {TERM} ever", "APPROVED"))]
        ex = {"asset_texts": rows, "assets_disapproved": ["4"]}
        pick, kept = CT.split_candidates(ctl, ex, "HEADLINE", ["1", "2"], 2)
        h.check("PC4 dòng mang chủ đề duy nhất → GIỮ; dòng thường → gỡ",
                pick == ["2"] and [k["asset_id"] for k in kept] == ["1"] and kept[0]["themes"] == [THEME],
                f"{pick} {kept}")
        pick, kept = CT.split_candidates(ctl, ex, "HEADLINE", ["4", "2", "3"], 2)
        h.check("PC4 asset bị từ chối luôn gỡ được (không trong độ phủ); trần thay giữ nguyên",
                pick == ["4", "2"] and not kept, f"{pick} {kept}")
        ex2 = {"asset_texts": rows + [{"asset_id": "6", "field_type": "HEADLINE", "text": f"Big {TERM}",
                                       "approval_status": "APPROVED", "enabled": "True"}]}
        pick, kept = CT.split_candidates(ctl, ex2, "HEADLINE", ["1", "6"], 2)
        h.check("PC4 hai dòng mang chủ đề → gỡ được một, dòng còn lại GIỮ",
                pick == ["1"] and [k["asset_id"] for k in kept] == ["6"], f"{pick} {kept}")
        pick, kept = CT.split_candidates(ctl, ex, "HEADLINE", ["99"], 1)
        h.check("PC4 chữ chưa đọc được, camp đủ chủ đề → gỡ được", pick == ["99"] and not kept)
        ex_gap = {"asset_texts": [r for r in rows if r["asset_id"] != "1"]}
        pick, kept = CT.split_candidates(ctl, ex_gap, "HEADLINE", ["99"], 1)
        h.check("PC4 chữ chưa đọc được, camp thiếu chủ đề → GIỮ", pick == [] and kept and kept[0]["asset_id"] == "99")
        pick, kept = CT.split_candidates(ctl, {}, "HEADLINE", ["2"], 1)
        h.check("PC4 không có chữ camp → không đề xuất gỡ chữ (fail-closed)", pick == [] and len(kept) == 1)
        pick, _k = CT.split_candidates(ctl, {}, "MARKETING_IMAGE", ["9", "8"], 1)
        h.check("PC4 ảnh/video không bị ảnh hưởng", pick == ["9"])

        scope = [(r["field_type"], r["text"]) for r in rows if r["approval_status"] == "APPROVED"]
        chk = CT.text_write_check
        h.check("PC5 thay dòng mang chủ đề duy nhất bằng dòng thường → CHẶN",
                bool(chk(ctl, field_type="HEADLINE", scope_before=scope, removed=[f"Zed {TERM}"], added=["Quick"])))
        h.check("PC5 thay dòng mang chủ đề bằng dòng mang chủ đề → qua",
                chk(ctl, field_type="HEADLINE", scope_before=scope, removed=[f"Zed {TERM}"],
                    added=[f"New {TERM}"]) == [])
        h.check("PC5 thay dòng thường → qua",
                chk(ctl, field_type="HEADLINE", scope_before=scope, removed=["Fast"], added=["Faster"]) == [])
        scope0 = [x for x in scope if x[0] != "DESCRIPTION"]
        h.check("PC5 description 0 dòng chủ đề → thay để có 1 dòng (tăng) → qua",
                chk(ctl, field_type="DESCRIPTION", scope_before=scope0 + [("DESCRIPTION", "Plain")],
                    removed=["Plain"], added=[f"A {TERM} for you"]) == [])
        h.check("PC5 description đang thiếu, thay dòng thường bằng dòng thường (không tăng) → CHẶN",
                bool(chk(ctl, field_type="DESCRIPTION", scope_before=scope0 + [("DESCRIPTION", "Plain")],
                         removed=["Plain"], added=["Other plain"])))
        h.check("PC5 dòng mới trúng chữ cấm → CHẶN",
                any("cấm" in r for r in chk(ctl, field_type="HEADLINE", scope_before=scope, removed=["Fast"],
                                             added=[f"{fakes.FAKE_FORBIDDEN} deal"])))
        h.check("PC5 dòng gỡ không có thật → CHẶN",
                bool(chk(ctl, field_type="HEADLINE", scope_before=scope, removed=["Nope"], added=["X"])))
        h.check("PC5 thiếu danh sách chữ hiện tại → CHẶN",
                bool(chk(ctl, field_type="HEADLINE", scope_before=None, removed=["Fast"], added=["X"])))
        h.check("PC5 sai loại trường → CHẶN",
                bool(chk(ctl, field_type="MARKETING_IMAGE", scope_before=scope, removed=[], added=["X"])))
        h.check("PC5 dòng mới rỗng → CHẶN",
                bool(chk(ctl, field_type="HEADLINE", scope_before=scope, removed=["Fast"], added=["  "])))
        fr.write_core(fakes.sample_product_core(CODE, status="DRAFT"))
        ctl_d = C.load_control(CODE)
        h.check("PC5 require_final với DRAFT → CHẶN; không đòi FINAL → qua",
                bool(chk(ctl_d, field_type="HEADLINE", scope_before=scope, removed=["Fast"], added=["Faster"],
                         require_final=True))
                and chk(ctl_d, field_type="HEADLINE", scope_before=scope, removed=["Fast"], added=["Faster"]) == [])
        fr.write_core(None)
        ctl_n = C.load_control(CODE)
        r = chk(ctl_n, field_type="HEADLINE", scope_before=scope, removed=["Fast"], added=["Faster"])
        h.check("PC5 product_core thiếu → CHẶN mọi lệnh ghi chữ (fail-closed) kèm lý do",
                bool(r) and "product_core" in r[0], str(r))
        pick, kept = CT.split_candidates(ctl_n, ex, "HEADLINE", ["2"], 1)
        h.check("PC4 product_core thiếu → brief không đề xuất gỡ chữ", pick == [] and "chủ đề cốt lõi" in kept[0]["why"])


# ----------------------------------------------------------------------------- PC6 + PC7
def _analyze(fr, tmp: Path, *, second_carrier: bool = False, out: str = "out"):
    from uac_autopilot import run as R
    _asset_files(fr, AS_OF, _content(second_carrier=second_carrier), PERF)
    sess = R.open_session(CODE, slot=T.RunSlot.ADHOC, now=NOW, report_only=True, is_runner=False,
                          out_dir=tmp / out)
    return R, sess, R.analyze(sess)


def _t_pipeline(h: Harness, tmp: Path) -> None:
    with fakes.fake_root(tmp / "pc6") as fr:
        fakes.make_scenario(fr, as_of=AS_OF, days=40, with_ga4=False)
        R, sess, a = _analyze(fr, tmp)
        fl = [f for f in a.flags if f.campaign_id == "501"]
        d12 = next((f for f in fl if f.code is T.DiagCode.D12), None)
        weak = {w.get("asset_id"): w for w in ((d12.detail.get("weak") or []) if d12 else [])}
        h.check("PC6 D12: asset yếu mang chủ đề được đánh dấu core_themes",
                weak.get("8101", {}).get("core_themes") == [THEME], str(d12.detail if d12 else fl)[:300])
        d21 = next((f for f in fl if f.code is T.DiagCode.D21), None)
        h.check("PC6 D21 (P2) khi camp thiếu chủ đề ở DESCRIPTION",
                d21 is not None and d21.p is T.Priority.P2
                and [g["field"] for g in d21.detail.get("gaps") or []] == ["DESCRIPTION"],
                str([(f.code.value, f.detail) for f in fl])[:400])
        r9 = [x for x in a.actions if x.proposal.rule_id is T.RuleId.R9_ASSET and x.proposal.campaign_id == "501"]
        txt = r9[0].proposal.manual_text if r9 else ""
        h.check("PC6 brief R9 GIỮ headline mang chủ đề duy nhất (không đề xuất gỡ 8101)",
                "8101" in txt and "Giữ, không gỡ" in txt and "HEADLINE thay" not in txt, txt)
        h.check("PC6 brief R9 nêu thiếu chủ đề + thuật ngữ khai trong product_core",
                f"Thiếu chủ đề cốt lõi '{THEME}'" in txt and "DESCRIPTION có 0/1" in txt and TERM in txt, txt)
        h.check("PC6 R9 mang mã D21 trong chẩn đoán", r9 and T.DiagCode.D21 in (r9[0].proposal.diag_codes or []),
                str(r9[0].proposal.diag_codes if r9 else None))
        res = R.build_report(sess, a)
        doc = json.loads(Path(res["paths"]["decisions"]).read_text(encoding="utf-8"))
        md = Path(res["paths"]["report"]).read_text(encoding="utf-8")
        raw = json.dumps(doc, ensure_ascii=False)
        h.check("PC7 JSON quyết định không chứa chữ asset (chỉ số đếm)",
                SECRET_LINE not in raw and "asset_texts_n" in raw, raw[:200] if SECRET_LINE in raw else "")
        pc = doc.get("product_core") or {}
        row = next((r for r in pc.get("campaigns") or [] if r.get("campaign_id") == "501"), {})
        h.check("PC7 khối product_core của JSON: ok + độ phủ camp 501",
                pc.get("ok") is True and row.get("themes", {}).get(THEME) == {"HEADLINE": 1, "DESCRIPTION": 0},
                str(pc)[:300])
        h.check("PC7 báo cáo có mục chủ đề cốt lõi + dòng THIẾU",
                "Chủ đề cốt lõi trong chữ quảng cáo" in md and "THIẾU DESCRIPTION" in md and SECRET_LINE not in md)
        h.check("PC7 cổng hình thức báo cáo không chặn", str(res["paths"].get("lint_blocking")) == "0",
                str(res["paths"]))
        # hai dòng mang chủ đề → được đề xuất thay dòng yếu
        R2, sess2, a2 = _analyze(fr, tmp, second_carrier=True, out="out2")
        r9b = [x for x in a2.actions if x.proposal.rule_id is T.RuleId.R9_ASSET and x.proposal.campaign_id == "501"]
        tb = r9b[0].proposal.manual_text if r9b else ""
        h.check("PC6 camp có hai headline mang chủ đề → brief thay được dòng yếu 8101",
                "HEADLINE thay 1/3 (asset 8101)" in tb and "Giữ, không gỡ" not in tb, tb)
        # product_core thiếu → lý do SHADOW + khoảng trống dữ liệu; brief không đề xuất gỡ chữ
        fr.write_core(None)
        R3, sess3, a3 = _analyze(fr, tmp, out="out3")
        res3 = R3.build_report(sess3, a3)
        doc3 = json.loads(Path(res3["paths"]["decisions"]).read_text(encoding="utf-8"))
        md3 = Path(res3["paths"]["report"]).read_text(encoding="utf-8")
        h.check("PC7 core thiếu: lý do SHADOW trong chế độ + khoảng trống dữ liệu",
                any("product_core" in r for r in doc3["mode"]["reasons"])
                and any("product_core" in str(g.get("field")) for g in doc3.get("data_gaps") or []),
                str(doc3["mode"]["reasons"]))
        h.check("PC7 core thiếu: báo cáo vẫn ra (không sập), mục chủ đề nêu lý do",
                "không dùng được" in md3 and str(res3["paths"].get("lint_blocking")) == "0")
        r9c = [x for x in a3.actions if x.proposal.rule_id is T.RuleId.R9_ASSET and x.proposal.campaign_id == "501"]
        tc = r9c[0].proposal.manual_text if r9c else ""
        h.check("PC6 core thiếu: brief không đề xuất gỡ dòng chữ nào, không cờ D21",
                "HEADLINE thay" not in tc and not any(f.code is T.DiagCode.D21 for f in a3.flags), tc)
        fr.write_core(fakes.sample_product_core(CODE))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("product_core")
    with fakes.no_network():
        for name, fn in (("PC1", _t_load), ("PC2/PC3", _t_facts), ("PC4/PC5", _t_core_text),
                         ("PC6/PC7", _t_pipeline)):
            h.guarded(f"{name} chạy hết", lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(tempfile.mkdtemp(prefix="uac_pc_")))
    for f in r.failures:
        print("✗", f)
    print(f"{r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
