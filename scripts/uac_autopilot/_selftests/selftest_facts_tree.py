"""Selftest nhóm `facts_tree` — cây live + camp máy tạo trong facts (SPEC v3 §A.5.3-d). Chủ: gói U2.

Phủ: load_tree đọc đúng file / cột của preset mới (ad_groups, ad_group_ad_media) + ảnh chụp campaign_settings (kể cả
camp PAUSED, tên, ngân sách, hạn); lọc app sản phẩm khác (KHÔNG MƯỢN); bỏ ad group / ad REMOVED; bản chụp cũ /
thiếu → cảnh báo, không đoán; ad_group_key_content (khai báo → máy tạo → mixed → suy từ tên chỉ để báo cáo);
camp máy tạo qua effective_control thành camp được quản trong load_facts (ngày vào ô của nó); change_event mang
resource_name; network_cpi (cấp camp có install, lùi về cấp ad group); product_media; load_facts(with_tree=True).
Quy ước: `run(tmp) -> types.SelftestResult`; gốc giả `fakes.fake_root`; bọc `fakes.no_network()`; < 60 giây.

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_facts_tree.py
"""
from __future__ import annotations

import csv
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = F.FAKE_AS_OF
NEW_CAMP = "70001"
ASSET = "customers/1110000001/assets/"


def _specs() -> list[F.CampaignSpec]:
    from autopilot_core import structops as S
    specs = F.default_campaign_specs()
    rec = F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"], ad_ids=["90001"])
    specs.append(F.CampaignSpec(NEW_CAMP, rec["name"], cell=F.CELL_M1_KC, installs_per_day=10, cpi=9.0, tcpa=9.0,
                                budget=500.0, status="PAUSED"))
    assert S.name_intent(rec["name"]) == rec["intent_key"][:8]
    return specs


def _client(specs: list[F.CampaignSpec]) -> F.FakeGoogleAdsClient:
    fc = F.FakeGoogleAdsClient.from_specs(specs)
    fc.camps[NEW_CAMP]["end_date"] = "2026-12-06"
    fc.add_ad_group("7011", "501", name="EN quiz")
    fc.add_ad_group("7012", "501", name="EN best")
    fc.add_ad_group("7013", "501", name="glyph_en_apdeadbeef")       # chưa khai, tên mang chủ đề glyph
    fc.add_ad_group("7014", "501", name="EN misc")                   # chưa khai, tên không mang chủ đề nào
    fc.add_ad_group("7019", "501", name="cũ đã xoá tay", status="REMOVED")
    fc.add_ad_group("80001", NEW_CAMP, name="quiz_en_ap00000000", status="ENABLED")
    fc.add_ad_group("7601", "601", name="YY ad group")
    fc.add_media_ad("9101", "501", "7011", images=[ASSET + "5001"], videos=[ASSET + "5002"],
                    headlines=["Quiz | mỗi ngày", "h2"])
    fc.add_media_ad("9102", "501", "7012", images=[ASSET + "5003"], status="PAUSED", approval="DISAPPROVED")
    fc.add_media_ad("9601", "601", "7601", images=[ASSET + "5009"])  # asset của sản phẩm khác (cùng tài khoản)
    return fc


def _setup(fr: F.FakeRoot) -> tuple[F.FakeGoogleAdsClient, list[dict]]:
    fr.write_control(F.sample_control_v2())
    fr.write_core(F.sample_product_core_v2())
    specs = _specs()
    F.make_scenario(fr, as_of=AS_OF, days=30, specs=specs, settings_days=3, with_ga4=False, with_productperf=False)
    fc = _client(specs)
    F.write_tree_snapshot(fr, fc, AS_OF, with_settings=True)     # ảnh chụp cài đặt hôm nay theo client (có hạn)
    rec = F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"], ad_ids=["90001"])
    lines = [{"seq": 1, "ts": "2026-11-01T03:00:00+00:00", "event": "STRUCT_CREATED", "product": "ZZ",
              "detail": rec}]
    return fc, lines


def _tree(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import facts
    with F.fake_root(tmp / "tree") as fr:
        fc, lines = _setup(fr)
        ctx = C.product_ctx("ZZ")
        ctl = C.load_control("ZZ", ctx)
        h.check("control v2 + product_core v2 nạp được (validate_control v2 không lỗi)",
                ctl.cells[F.CELL_M1_KC].role == "thematic" and ctl.campaigns["501"].ad_group("7011") is not None)
        eff = C.effective_control(ctl, lines)
        tree = facts.load_tree(ctx, eff, as_of=AS_OF)
        h.check("cây có camp của sản phẩm, kể cả camp PAUSED (camp máy tạo)",
                {"501", "502", "503", "509", NEW_CAMP} <= set(tree.campaigns)
                and tree.campaigns[NEW_CAMP].status == "PAUSED", str(sorted(tree.campaigns)))
        h.check("KHÔNG MƯỢN: camp / ad group / asset của app sản phẩm khác không vào cây",
                "601" not in tree.campaigns and tree.ad_group("7601") is None)
        h.check("camp máy tạo: registered + managed + ô của bản ghi; hạn + ngân sách đọc từ ảnh chụp",
                tree.campaigns[NEW_CAMP].registered and tree.campaigns[NEW_CAMP].managed
                and tree.campaigns[NEW_CAMP].cell == F.CELL_M1_KC and tree.campaigns[NEW_CAMP].end_date == "2026-12-06"
                and tree.campaigns[NEW_CAMP].budget == 500.0, str(tree.campaigns[NEW_CAMP]))
        h.check("camp không hạn (2037-12-30) → end_date None", tree.campaigns["501"].end_date is None)
        h.check("camp người quản trong unmanaged_assign đánh dấu ô gánh tải, không managed",
                tree.campaigns["509"].unmanaged_cell == F.CELL_M1 and not tree.campaigns["509"].managed)
        ags = tree.campaigns["501"].ad_groups
        h.check("ad group REMOVED bị bỏ; ENABLED / PAUSED giữ", "7019" not in ags and {"7011", "7012", "7013"} <= set(ags))
        h.check("key content: khai báo (declared) trước", ags["7011"].key_content == (F.FAKE_KC_THEME,)
                and ags["7011"].kc_source == "declared" and ags["7011"].language == "en")
        h.check("key content: mixed → chủ đề cốt lõi (hành vi v2)",
                ags["7012"].key_content == (F.FAKE_CORE_THEME,) and ags["7012"].kc_source == "mixed")
        h.check("key content: chưa khai → suy từ tên, đánh dấu kc_source = name (chỉ báo cáo)",
                ags["7013"].key_content == (F.FAKE_KC_THEME2,) and ags["7013"].kc_source == "name", str(ags["7013"]))
        h.check("key content: tên không mang chủ đề → rỗng", ags["7014"].key_content == () and ags["7014"].kc_source == "")
        h.check("key content: ad group máy tạo (bản ghi STRUCT_CREATED) → registered",
                tree.campaigns[NEW_CAMP].ad_groups["80001"].kc_source == "registered"
                and tree.campaigns[NEW_CAMP].ad_groups["80001"].key_content == (F.FAKE_KC_THEME,))
        ad = ags["7011"].ads[0]
        h.check("ad: ảnh / video theo resource name + chữ JSON nguyên văn (kể cả dấu |)",
                ad.images == (ASSET + "5001",) and ad.videos == (ASSET + "5002",)
                and ad.headlines == ("Quiz | mỗi ngày", "h2"), str(ad))
        h.check("ad: trạng thái + duyệt", ags["7012"].ads[0].status == "PAUSED"
                and ags["7012"].ads[0].approval_status == "DISAPPROVED")
        med = facts.product_media(tree)
        h.check("product_media: chỉ asset của sản phẩm (không có asset của app khác)",
                med["images"] == {ASSET + "5001", ASSET + "5003"} and med["videos"] == {ASSET + "5002"}
                and ASSET + "5009" not in med["images"], str(med))
        h.check("enabled_ad_groups chỉ ENABLED", {g.ad_group_id for g in tree.enabled_ad_groups("501")}
                == {"7011", "7012", "7013", "7014"})
        h.check("camp không bật thay chữ → không cảnh báo ad group chưa khai",
                facts.undeclared_text_ad_groups(eff, tree) == [])
        eff.campaigns["501"].allowed_levers = list(eff.campaigns["501"].allowed_levers) + [T.Field.TEXT_ASSETS]
        tree.campaigns["501"].ad_groups["7014"].ads.append(T.LiveAd(ad_id="9104", ad_group_id="7014",
                                                                    campaign_id="501", status="ENABLED"))
        warn = facts.undeclared_text_ad_groups(eff, tree)
        h.check("camp bật thay chữ: ad group có ad ENABLED chưa khai → CẢNH BÁO (không lỗi), ad group khai không tính",
                len(warn) == 1 and "7014" in warn[0] and "7011" not in warn[0], str(warn))
        h.check("ngày bản chụp cây", tree.ad_groups_date == AS_OF and tree.ads_date == AS_OF and not tree.warnings,
                str(tree.warnings))
        # bản chụp cũ hơn max_age_days → không dùng + cảnh báo (không đoán từ số cũ)
        old = facts.load_tree(ctx, eff, as_of=AS_OF + timedelta(days=5))
        h.check("bản chụp cây cũ → không có ad group + cảnh báo",
                not any(c.ad_groups for c in old.campaigns.values()) and len(old.warnings) == 2, str(old.warnings))
        for p in fr.gads_dir().glob("google_ads_ad_group*_*.csv"):
            p.unlink()
        none = facts.load_tree(ctx, eff, as_of=AS_OF)
        h.check("thiếu preset cây → cảnh báo 'chưa có bản chụp', camp vẫn có (từ ảnh chụp cài đặt)",
                any("chưa có bản chụp" in w for w in none.warnings) and "501" in none.campaigns)


def _facts(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import facts
    with F.fake_root(tmp / "facts") as fr:
        fc, lines = _setup(fr)
        # change_event của bot tạo ad group trong camp máy tạo: resource_name phải được map
        s = next(x for x in _specs() if x.campaign_id == NEW_CAMP)
        row = F.change_row(s, datetime.combine(AS_OF - timedelta(days=2), datetime.min.time()).replace(hour=10),
                           "AD_GROUP", client_type="GOOGLE_ADS_API", user=F.FAKE_BOT, operation="CREATE",
                           changed_fields="name,status")
        row["change_resource_name"] = f"customers/{F.FAKE_ACCOUNT}/adGroups/80001"
        ce = sorted(fr.gads_dir().glob("google_ads_change_events_*.csv"))[0]
        with open(ce, encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        F._write_csv(ce, rows + [row], F.CHANGE_HEADER)
        ctx = C.product_ctx("ZZ")
        ctl = C.load_control("ZZ", ctx)
        pol = C.load_policy("ZZ")
        eff = C.effective_control(ctl, lines)
        plain = facts.load_facts(ctx, ctl, pol, as_of=AS_OF, bot_identities=[F.FAKE_BOT])
        b = facts.load_facts(ctx, eff, pol, as_of=AS_OF, bot_identities=[F.FAKE_BOT], with_tree=True)
        nd = [d for d in b.days if d.campaign_id == NEW_CAMP]
        nd0 = [d for d in plain.days if d.campaign_id == NEW_CAMP]
        h.check("control gốc: camp máy tạo = camp không quản (cell None)", nd0 and all(not d.managed and d.cell is None
                                                                                     for d in nd0))
        h.check("bản hiệu lực (I19): camp máy tạo là camp được quản, ngày vào ô của nó",
                nd and all(d.managed and d.cell == F.CELL_M1_KC for d in nd))
        h.check("bản hiệu lực: _managed_ids có camp máy tạo", NEW_CAMP in getattr(b, "_managed_ids", set()))
        ev = [e for e in b.change_events if e.resource_type == "AD_GROUP" and e.campaign_id == NEW_CAMP]
        h.check("change_event mang resource_name (change_resource_name của pull)",
                ev and ev[0].resource_name == f"customers/{F.FAKE_ACCOUNT}/adGroups/80001" and ev[0].is_bot
                and ev[0].operation == "CREATE", str(ev))
        h.check("dòng change_event cũ: resource_name là tên tài nguyên camp",
                all(e.resource_name for e in b.change_events), str([e.resource_name for e in b.change_events]))
        h.check("load_facts(with_tree=True) gắn cây; mặc định không", isinstance(b.tree, T.LiveTree)
                and plain.tree is None and NEW_CAMP in b.tree.campaigns)
        start, end = AS_OF - timedelta(days=14), AS_OF - timedelta(days=1)
        nc = facts.network_cpi(b, "501", start=start, end=end, networks=("SEARCH",))
        srch = [n for n in b.network if n.campaign_id == "501" and n.ad_group_id is None and n.network == "SEARCH"
                and start <= n.date <= end]
        exp = sum(n.cost for n in srch) / sum(n.installs or 0 for n in srch)
        h.check("network_cpi: cấp camp có install (DOWNLOAD) phủ đủ ngày → CPI Search = chi Search ÷ install Search",
                nc["source"] == "campaign_installs" and abs(nc["cpi"] - exp) < 1e-9 and nc["days"] == 14, str(nc))
        no = facts.network_cpi(b, "501", start=start, end=end, networks=("YOUTUBE_WATCH",))
        h.check("network_cpi: network không có số → cpi None (không đoán)", no["cpi"] is None)
        # lùi về cấp ad group khi dòng cấp camp không có install
        b2 = T.FactsBundle(product="ZZ", as_of=AS_OF, data_through=end, account_tz=None, currency=None, days=[],
                           network=[T.NetworkDay(date=end, campaign_id="501", network="SEARCH", cost=90.0,
                                                 impressions=1, clicks=1, conversions=9.0, ad_group_id="7011"),
                                    T.NetworkDay(date=end, campaign_id="501", network="SEARCH", cost=10.0,
                                                 impressions=1, clicks=1, conversions=1.0, ad_group_id="7012")],
                           conv_actions=[], settings_latest={}, settings_snapshot_date=None, timeline=[],
                           change_events=[], lineage={}, coverage={}, sources={})
        n2 = facts.network_cpi(b2, "501", start=end, end=end)
        h.check("network_cpi: lùi về adgroup_network_daily (ghi nguồn)", n2["source"] == "ad_group_conversions"
                and abs(n2["cpi"] - 10.0) < 1e-9, str(n2))
        kc, src = facts.ad_group_key_content(ctl, "501", "7011")
        kc2, src2 = facts.ad_group_key_content(ctl, "999", "1", name=f"{F.FAKE_KC_THEME} EN")
        h.check("ad_group_key_content: khai báo / camp lạ suy theo tên", (kc, src) == ((F.FAKE_KC_THEME,), "declared")
                and (kc2, src2) == ((F.FAKE_KC_THEME,), "name"), f"{kc} {src} {kc2} {src2}")


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("facts_tree")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with F.no_network():
        h.guarded("cây live", lambda: _tree(h, tmp))
        h.guarded("facts + camp máy tạo", lambda: _facts(h, tmp))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    r = run(Path(tempfile.mkdtemp(prefix="uac_selftest_facts_tree_")))
    for f in r.failures:
        print("✗", f)
    print(f"facts_tree: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
