#!/usr/bin/env python3
"""Google Ads — keo data (read-only) ra CSV. PRODUCT-AGNOSTIC.

Doc creds tu config/google-ads-credentials.json (developer_token, client_id/secret,
refresh_token, login_customer_id = MCC, customer_id = account chay ads).

Tach ten campaign theo convention chung: country _ project _ platform _ owner _ date
-> them cot camp_country / camp_project / camp_platform / camp_date.
Filter qua THAM SO (--project / --country / --platform) — KHONG hardcode san pham nao.

Vi du:
  python scripts/google_ads_pull.py --preset all --start 2025-01-01 --end 2026-07-22 --project <MÃ>
  python scripts/google_ads_pull.py --preset campaign_daily --start 2025-01-01 --end 2026-06-26 --project <MÃ>
  python scripts/google_ads_pull.py --preset change_history --project <MÃ>          # 30 ngay gan nhat (tran cung cua API)
  python scripts/google_ads_pull.py --product <MÃ> --preset change_events --by-app  # moi loai tai nguyen
  python scripts/google_ads_pull.py --preset conversion_action                    # config, khong can date
  python scripts/google_ads_pull.py --product <MÃ> --preset campaign_settings --by-app   # anh chup cai dat hom nay
  python scripts/google_ads_pull.py --product <MÃ> --preset campaign_conv_action_daily --start ... --end ...
  python scripts/google_ads_pull.py --list-accounts

Presets (kind):
  metric  : campaign_daily, geo_daily, device_daily, keyword, search_terms,
            ad_performance, asset_performance, age_range, gender,
            campaign_conv_action_daily (KHONG co chi phi: Google cam cost_micros khi cat
            theo conversion_action; doi chieu do phu theo conversions) (can --start/--end)
  change  : change_events  (change_event MOI loai tai nguyen + client_type, old/new tCPA + ngan sach)
            change_history (CUNG luot hoi, chi dong CAMPAIGN — luoc do ho file cu, ua_weekly doc)
            CHI 30 ngay gan nhat; cham LIMIT thi chia doi cua so, cua so 1 gio van cham ->
            ghi complete=false vao so _pull_coverage.json + exit khac 0 (--allow-incomplete de bo)
  `--preset all` KHONG gom preset autopilot (campaign_settings, campaign_conv_action_daily,
  change_events, ad_strength, recommendation, ad_text, ad_groups, ad_group_ad_media) — goi rieng tung preset.
  config  : conversion_action, asset_content (snapshot, khong date, khong filter project);
            ad_strength (ad_group_ad: ad_strength + duyet + trang thai ad group), recommendation (CHI DOC);
            ad_groups (cay ad group: id, ten, trang thai, loai, camp) va ad_group_ad_media (ad App + anh/video
            theo resource name + chu + duyet) — cay live cua UAC Autopilot (SPEC v3), CHI DOC
            Voi --by-app: ten file mang NGAY chay; conversion_action gan san pham theo app_id cua action,
            asset_content theo campaign dang dung asset (kem field_type + trang thai duyet).
  --token-check: chi kiem chia doc (1 truy van re/tai khoan), exit 0 OK / 3 token hong / 4 loi khac.
  settings: campaign_settings (1 dong/campaign chua REMOVED, kem snapshot_date; ten file
            mang ngay chay nen moi ngay mot file = lich su cai dat/ngan sach)
  planner : keyword_ideas (Google Search market-level Keyword Planner ideas)

Kiem offline (API gia, chi ghi vao thu muc tam):  python scripts/google_ads_pull.py --selftest

Output: Raw Data/UA/Paid Ads/Google Ads/google_ads_{preset}_{account}[_{filter}]_{range}.csv
  --out <file>; voi --by-app thi --out la THU MUC (moi san pham mot file trong do).
Zero-setup: chi can requests (da co trong requirements.txt).
"""
import sys, json, csv, re, argparse, datetime
from decimal import Decimal
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

import requests

ROOT = Path(__file__).resolve().parent.parent
CRED = ROOT / "config" / "google-ads-credentials.json"

# CAY DU LIEU CUA REPO NAY LA DA-SAN-PHAM: moi thu rieng cua mot san pham song duoi
# products/<MÃ>/. Go cung "Raw Data/..." o goc repo nghia la san pham thu hai ghi de len
# cho cua san pham thu nhat, va so cua A se nam trong bao cao cua B ma khong ai thay bang mat.
# Vi vay duong dan di qua bo giai pham vi san pham (scripts/product.py), giong asa_pull.py.
sys.path.insert(0, str(ROOT / "scripts"))
from product import file_prefix, focus, raw_dir  # noqa: E402

try:
    PROJECT = focus()
except Exception:
    # --selftest chay offline va chi ghi vao thu muc tam (tu kiem): can MOT ma da khai de
    # dung duong dan, khong doc/ghi gi cua san pham do. Moi lenh khac van bao loi doi ma.
    # Chi khi CHAY TRUC TIEP: module bi import (adapter loops) thi khong duoc lang le chon ma.
    # (Khong dung ma gia: raw_dir() kiem ma voi registry, ma chua khai -> loi.)
    # `--help` cung vay: argparse in tro giup roi thoat TRUOC moi buoc doc/ghi — khong can ma that.
    if not ({"--selftest", "--help", "-h"} & set(sys.argv)) or __name__ != "__main__":
        raise
    from registry import project_codes as _pc  # noqa: E402
    PROJECT = sorted(_pc())[0]
from paid_coverage import check_day_coverage, write_ledger  # noqa: E402

OUTDIR = raw_dir("UA", "Paid Ads", "Google Ads", code=PROJECT)
KW_OUTDIR = raw_dir("Market Metrics", "2026", "kw Volume", code=PROJECT)
# Tiền tố tên file lấy theo sản phẩm đang chạy, KHÔNG gõ cứng một mã.
FP = file_prefix(PROJECT)

# Mọi mã sản phẩm ĐÃ KHAI — dùng cho lưới chặn lây nhiễm trong `filter_campaign_records`.
# Chỉ loại dòng có chủ là một mã ĐÃ KHAI: chuỗi lạ trong tên campaign không phải mã sản phẩm,
# loại nhầm là mất dữ liệu thật.
try:
    from registry import project_codes as _project_codes  # noqa: E402
    DECLARED_CODES = set(_project_codes())
except Exception:  # fail-open: không đọc được registry thì giữ nguyên hành vi cũ
    DECLARED_CODES = set()

# Bảng vùng đọc từ config/google_geo_targets.json (bảng ĐẦY ĐỦ của Google, 125+ mã)
# thay vì gõ cứng vài mã trong file này. Gõ cứng gây hai chuyện: `--geo` chỉ nhận đúng
# 5 thị trường, và mỗi lần mở thị trường mới lại phải sửa script.
def _load_geo_table():
    path = Path(__file__).resolve().parents[1] / "config" / "google_geo_targets.json"
    try:
        raw = json.loads(path.read_text(encoding="utf-8")).get("countries", {})
    except (OSError, json.JSONDecodeError):
        return set(), {}
    iso_set, by_iso = set(), {}
    for criterion_id, value in raw.items():
        iso = str(value).split("|", 1)[0].strip().upper()
        if not iso:
            continue
        iso_set.add(iso)
        by_iso.setdefault(iso, str(criterion_id))
    return iso_set, by_iso


COUNTRIES, GEO_TARGET_IDS = _load_geo_table()
# id tieu chi vung -> ma ISO, dung TRUOC khi them bi danh ten campaign ben duoi (bi danh
# khong phai ISO, khong duoc thanh gia tri nguoc).
GEO_ID_TO_ISO = {v: k for k, v in GEO_TARGET_IDS.items()}
# `UK` không phải mã ISO (Google dùng `GB`) nhưng tên campaign của team vẫn viết UK.
if "GB" in GEO_TARGET_IDS:
    COUNTRIES.add("UK")
    GEO_TARGET_IDS.setdefault("UK", GEO_TARGET_IDS["GB"])
PLATFORM_MAP = {"and": "Android", "android": "Android", "adr": "Android",
                "ios": "iOS", "iphone": "iOS"}
LANGUAGE_IDS = {
    "ENGLISH": "1000", "EN": "1000",
    "JAPANESE": "1005", "JA": "1005",  # agnostic-ok: bảng mã ngôn ngữ của Google, không phải dữ liệu sản phẩm
    "CHINESE_TRADITIONAL": "1018", "CHINESE (TRADITIONAL)": "1018", "ZH_TW": "1018",
    "VIETNAMESE": "1040", "VI": "1040",
    "INDONESIAN": "1025", "ID": "1025",
}
MONTH_NUM = {
    "JANUARY": 1, "FEBRUARY": 2, "MARCH": 3, "APRIL": 4,
    "MAY": 5, "JUNE": 6, "JULY": 7, "AUGUST": 8,
    "SEPTEMBER": 9, "OCTOBER": 10, "NOVEMBER": 11, "DECEMBER": 12,
}

_MET = ["metrics.impressions", "metrics.clicks", "metrics.cost_micros",
        "metrics.conversions", "metrics.conversions_value"]
_CHANGE_FIELDS = [
    "change_event.resource_name", "change_event.change_date_time",
    "change_event.change_resource_type", "change_event.change_resource_name",
    "change_event.resource_change_operation", "change_event.client_type",
    "change_event.user_email", "change_event.changed_fields",
    "change_event.old_resource", "change_event.new_resource",
    "change_event.ad_group", "change_event.asset",
    "campaign.id", "campaign.name"]

PRESETS = {
    "campaign_daily": {"kind": "metric", "from": "campaign", "fields": [
        "segments.date", "campaign.id", "campaign.name",
        "campaign.advertising_channel_type", "campaign.status",
        "metrics.impressions", "metrics.clicks", "metrics.cost_micros",
        "metrics.conversions", "metrics.conversions_value", "metrics.ctr", "metrics.average_cpc"]},
    "campaign_network_daily": {"kind": "metric", "from": "campaign", "fields": [
        "segments.date", "segments.ad_network_type", "campaign.id", "campaign.name",
        "campaign.advertising_channel_type", "campaign.status",
        "metrics.impressions", "metrics.clicks", "metrics.cost_micros",
        "metrics.conversions", "metrics.conversions_value", "metrics.ctr", "metrics.average_cpc"]},
    "adgroup_network_daily": {"kind": "metric", "from": "ad_group", "fields": [
        "segments.date", "segments.ad_network_type",
        "campaign.id", "campaign.name", "campaign.advertising_channel_type",
        "ad_group.id", "ad_group.name",
        "metrics.impressions", "metrics.clicks", "metrics.cost_micros",
        "metrics.conversions", "metrics.conversions_value"]},
    "asset_content": {"kind": "config", "from": "asset", "fields": [
        "asset.id", "asset.type", "asset.name",
        "asset.text_asset.text",
        "asset.youtube_video_asset.youtube_video_id",
        "asset.youtube_video_asset.youtube_video_title",
        "asset.image_asset.full_size.url"]},
    # location_type: LOCATION_OF_PRESENCE / AREA_OF_INTEREST. Hai loai la hai phan RIENG cua
    # cung mot khoan chi, KHONG dem trung (do 05/11/2026, 1 tai khoan, 01/10-03/11: presence
    # 118.103.869 + interest 16.480 = dung bang chi FROM campaign 118.120.348). Vi vay mac dinh
    # GIU ca hai + them cot de loc; `--geo-presence-only` chi giu presence (hut phan interest).
    "geo_daily": {"kind": "metric", "from": "geographic_view", "fields": [
        "segments.date", "campaign.name", "geographic_view.country_criterion_id",
        "geographic_view.location_type"] + _MET},
    "device_daily": {"kind": "metric", "from": "campaign", "fields": [
        "segments.date", "segments.device", "campaign.name"] + _MET},
    "keyword": {"kind": "metric", "from": "keyword_view", "fields": [
        "segments.date", "campaign.name", "ad_group.name",
        "ad_group_criterion.keyword.text", "ad_group_criterion.keyword.match_type"] + _MET},
    "search_terms": {"kind": "metric", "from": "search_term_view", "fields": [
        "segments.date", "campaign.name", "search_term_view.search_term",
        "search_term_view.status"] + _MET},
    "ad_performance": {"kind": "metric", "from": "ad_group_ad", "fields": [
        "segments.date", "campaign.name", "ad_group.name",
        "ad_group_ad.ad.id", "ad_group_ad.ad.name", "ad_group_ad.ad.type"] + _MET},
    "asset_performance": {"kind": "metric", "from": "ad_group_ad_asset_view", "fields": [
        "segments.date", "campaign.name", "asset.id", "asset.type",
        "ad_group_ad_asset_view.field_type", "ad_group_ad_asset_view.performance_label"] + _MET[:4]},
    "age_range": {"kind": "metric", "from": "age_range_view", "fields": [
        "segments.date", "campaign.name", "ad_group_criterion.age_range.type"] + _MET},
    "gender": {"kind": "metric", "from": "gender_view", "fields": [
        "segments.date", "campaign.name", "ad_group_criterion.gender.type"] + _MET},
    # include_in_conversions_metric / primary_for_goal / lookback: ba truong quyet dinh "conversion" trong CPI la gi.
    # Autopilot bam cau hinh nay moi ngay (cong toan ven CONV_ACTION_HASH). app_id: tai khoan dung chung nhieu app ->
    # `--by-app` tach action ve dung san pham theo app_id cua chinh Google (khong theo ten).
    "conversion_action": {"kind": "config", "from": "conversion_action", "fields": [
        "conversion_action.id", "conversion_action.name", "conversion_action.category",
        "conversion_action.type", "conversion_action.status", "conversion_action.counting_type",
        "conversion_action.value_settings.default_value",
        "conversion_action.attribution_model_settings.attribution_model",
        "conversion_action.click_through_lookback_window_days",
        "conversion_action.view_through_lookback_window_days",
        "conversion_action.include_in_conversions_metric", "conversion_action.primary_for_goal",
        "conversion_action.app_id"]},
    # Ad strength cua quang cao App (moi ad group mot quang cao) + trang thai duyet — chi doc, hang tuan.
    "ad_strength": {"kind": "config", "from": "ad_group_ad", "where": "ad_group_ad.status != 'REMOVED'",
                    "fields": [
        "campaign.id", "campaign.name", "ad_group.id", "ad_group.name", "ad_group.status", "ad_group_ad.ad.id",
        "ad_group_ad.ad.type", "ad_group_ad.status", "ad_group_ad.ad_strength",
        "ad_group_ad.policy_summary.approval_status"]},
    # Cay ad group cua camp (UAC Autopilot SPEC v3 §A.5.3-h: may tao / tam dung ad group, KHONG bao gio xoa) — chi doc,
    # moi ngay mot ban chup co ngay (--by-app). Ad group REMOVED khong keo (khong bao gio dung lai).
    "ad_groups": {"kind": "config", "from": "ad_group", "where": "ad_group.status != 'REMOVED'", "fields": [
        "campaign.id", "campaign.name", "campaign.status", "ad_group.id", "ad_group.name", "ad_group.status",
        "ad_group.type"]},
    # Ad App + asset anh / video (resource name) + chu + duyet + ad strength — nguon media tai dung (I15) va cay doc
    # lai. ad_media_rows: moi ad MOT dong (anh/video noi bang "|", chu la danh sach JSON).
    "ad_group_ad_media": {"kind": "config", "from": "ad_group_ad", "where": "ad_group_ad.status != 'REMOVED'",
                          "fields": [
        "campaign.id", "ad_group.id", "ad_group_ad.ad.id", "ad_group_ad.status",
        "ad_group_ad.policy_summary.approval_status", "ad_group_ad.ad_strength", "ad_group_ad.ad.app_ad.images",
        "ad_group_ad.ad.app_ad.youtube_videos", "ad_group_ad.ad.app_ad.headlines",
        "ad_group_ad.ad.app_ad.descriptions"]},
    # Goi y cua Google (CHI DOC — autopilot khong bao gio chap nhan recommendation). campaign.id tach tu
    # recommendation.campaign de --by-app gan duoc san pham.
    # Chu quang cao THEO TUNG AD (UAC Autopilot tu thay chu, SPEC v2 §E / rep_35 §6 buoc 1) — chi doc. Moi dong ra
    # = (camp, ad group, ad, loai dong, vi tri) + chu nguyen van + trang thai duyet cua dong + nhan hieu qua; ad_text_rows
    # tach danh sach headlines/descriptions cua AppAd thanh tung dong.
    "ad_text": {"kind": "config", "from": "ad_group_ad", "where": "ad_group_ad.status = 'ENABLED'", "fields": [
        "campaign.id", "ad_group.id", "ad_group_ad.ad.id", "ad_group_ad.status",
        "ad_group_ad.ad.app_ad.headlines", "ad_group_ad.ad.app_ad.descriptions",
        "ad_group_ad.policy_summary.approval_status", "ad_group_ad.policy_summary.review_status"]},
    "recommendation": {"kind": "config", "from": "recommendation", "fields": [
        "recommendation.resource_name", "recommendation.type", "recommendation.campaign",
        "recommendation.dismissed"]},
    # change_events: MOI loai tai nguyen (nguoi sua asset/ad group/ngan sach cung la tin hieu
    # dong bang); client_type tach nguoi (GOOGLE_ADS_WEB_CLIENT) khoi API/script/INTERNAL_TOOL.
    # change_history: CUNG mot luot hoi (dung chung bo nho dem), chi giu dong CAMPAIGN — ho file
    # `google_ads_change_history_*` co nguoi doc gan nhan theo changed_fields ma khong xet loai
    # tai nguyen (ua_weekly/ops_paid.py); dua loai khac vao la dong ad group thanh "Tao campaign".
    "change_events": {"kind": "change", "fields": _CHANGE_FIELDS},
    "change_history": {"kind": "change", "fields": _CHANGE_FIELDS, "resource_types": ["CAMPAIGN"]},
    "keyword_ideas": {"kind": "keyword_ideas"},
    # Ngay x campaign x conversion_action x network. Google CAM metrics.cost_micros (va moi chi
    # so chi phi) khi chon segments.conversion_action* — loi PROHIBITED_SEGMENT_WITH_METRIC_IN_
    # SELECT_OR_WHERE_CLAUSE (do 05/11/2026, API v24). Chi phi lay o campaign_daily, ghep theo
    # (ngay, campaign.id). Khong co chi -> doi chieu do phu theo CONVERSIONS: tong cac action
    # moi ngay phai bang metrics.conversions FROM campaign (do 05/11/2026: khop dung).
    "campaign_conv_action_daily": {"kind": "metric", "from": "campaign",
                                   "coverage_metric": "conversions", "fields": [
        "segments.date", "campaign.id", "campaign.name", "campaign.advertising_channel_type",
        "segments.conversion_action", "segments.conversion_action_name",
        "segments.conversion_action_category", "segments.ad_network_type",
        "metrics.conversions", "metrics.all_conversions",
        "metrics.conversions_value", "metrics.all_conversions_value",
        "metrics.view_through_conversions"]},
    # Anh chup cai dat campaign hom nay. `campaign.start_date` KHONG con o v24 (UNRECOGNIZED_FIELD)
    # -> `start_date_time`. tCPA nam o `target_cpa` (TARGET_CPA) hoac `maximize_conversions`.
    "campaign_settings": {"kind": "settings", "from": "campaign", "fields": [
        "campaign.id", "campaign.name", "campaign.status", "campaign.serving_status",
        "campaign.primary_status", "campaign.primary_status_reasons",
        "campaign.bidding_strategy_type", "campaign.bidding_strategy_system_status",
        "campaign.target_cpa.target_cpa_micros", "campaign.maximize_conversions.target_cpa_micros",
        "campaign.labels", "campaign.start_date_time", "campaign.end_date_time",
        "campaign.advertising_channel_type", "campaign.advertising_channel_sub_type",
        "campaign.app_campaign_setting.app_id", "campaign.app_campaign_setting.app_store",
        "campaign.app_campaign_setting.bidding_strategy_goal_type",
        "campaign.selective_optimization.conversion_actions",
        "campaign_budget.amount_micros", "campaign_budget.explicitly_shared",
        "campaign_budget.resource_name",
        "customer.currency_code", "customer.time_zone"]},
}

ALL_DAILY_METRIC_PRESETS = [
    "campaign_daily",
    "campaign_network_daily",
    "adgroup_network_daily",
    "geo_daily",
    "device_daily",
    "ad_performance",
    "asset_performance",
]
ALL_SNAPSHOT_PRESETS = [
    "conversion_action",
    "asset_content",
    "change_history",
]
ALL_PRESETS = ALL_DAILY_METRIC_PRESETS + ALL_SNAPSHOT_PRESETS
# Preset cua autopilot UAC KHONG nam trong `all`: refresh_data goi `--preset all --start 2025-01-01`
# ma ho file cua chung chua gitignore/khai data-lake (campaign_settings sinh 1 file/ngay,
# conv_action_daily mot file tu 2025). Runner autopilot goi tung preset rieng.
AUTOPILOT_PRESETS = ["campaign_settings", "campaign_conv_action_daily", "change_events", "ad_strength",
                     "recommendation", "ad_text", "ad_groups", "ad_group_ad_media"]
AD_TEXT_COLUMNS = ["campaign.id", "ad_group.id", "ad.id", "ad.status", "ad.approval_status", "ad.review_status",
                   "field_type", "position", "text", "approval_status", "review_status", "performance_label"]
AD_MEDIA_COLUMNS = ["campaign.id", "ad_group.id", "ad.id", "ad.status", "ad.approval_status", "ad.ad_strength",
                    "images", "youtube_videos", "headlines_json", "descriptions_json"]
# Preset cau hinh cap TAI KHOAN (khong co campaign.id): `--by-app` gan san pham theo cach rieng tung preset
# (conversion_action: app_id cua action; asset_content: asset dang gan vao campaign nao) va ten file mang NGAY
# chay thay cho "snapshot" -> moi ngay/tuan mot ban, lich su cau hinh doc lai duoc.
ACCOUNT_CONFIG_PRESETS = ("conversion_action", "asset_content")
# `--by-app` chi can bang app_id -> san pham (load_app_map), KHONG can map campaign -> app (fetch_campaign_apps).
APP_MAP_ONLY_PRESETS = ("conversion_action",)
ASSET_LINK_QUERY = ("SELECT campaign.id, ad_group.id, ad_group_ad.ad.id, asset.id, ad_group_ad_asset_view.field_type, "
                    "ad_group_ad_asset_view.enabled, ad_group_ad_asset_view.policy_summary FROM ad_group_ad_asset_view "
                    "WHERE ad_group_ad_asset_view.enabled = TRUE")
TOKEN_CHECK_QUERY = "SELECT customer.currency_code FROM customer LIMIT 1"

MICROS = ("costMicros", "averageCpc", "averageCpm", "costPerConversion",
          "defaultValue", "targetCpaMicros", "targetCpa", "amountMicros")
# change_event: tran LIMIT cua API cho change_event la 10.000 dong/truy van.
CHANGE_LIMIT = 10000
CHANGE_MIN_WINDOW = datetime.timedelta(hours=1)
PARSE_COLS = ["camp_country", "camp_project", "camp_platform", "camp_date"]
AUTH_ERROR_TOKENS = (
    "TWO_STEP_VERIFICATION",
    "UNAUTHENTICATED",
    "AUTHENTICATION",
    "AUTHORIZATION",
    "INVALID_GRANT",
    "INVALID_TOKEN",
    "PERMISSION_DENIED",
    "ACCESS_TOKEN",
    "REFRESH_TOKEN",
)


class AuthBlocked(RuntimeError):
    pass


def is_auth_error(status_code, text):
    body = (text or "").upper()
    if status_code in (401, 403):
        return True
    return status_code == 400 and any(token in body for token in AUTH_ERROR_TOKENS)


def parse_campaign_name(name):
    out = {c: "" for c in PARSE_COLS}
    if not name:
        return out
    toks = re.split(r"[_ ]+", name.strip())
    if toks and toks[0].upper() in COUNTRIES:
        out["camp_country"] = toks[0].upper()
        if len(toks) > 1:
            # Ma DA KHAI co the chua chu so (vd mot ma bat dau bang so): chi giu chu cai thi ma
            # do mat so va thanh ma khac. Khop nguyen token voi ma da khai truoc, roi moi lui ve
            # luat cu (chi chu cai) cho token kieu "MA2".
            alnum = re.sub(r"[^A-Za-z0-9]", "", toks[1]).upper()
            cand = alnum if alnum in DECLARED_CODES else re.sub(r"[^A-Za-z]", "", toks[1]).upper()
            if 1 <= len(cand) <= 4:
                out["camp_project"] = cand
    for t in toks:
        tl = re.sub(r"[^A-Za-z]", "", t).lower()
        if tl in PLATFORM_MAP:
            out["camp_platform"] = PLATFORM_MAP[tl]
            break
    for t in reversed(toks):
        if (re.fullmatch(r"\d{1,2}[/.]\d{1,2}([/.]\d{2,4})?", t)
                or re.fullmatch(r"\d{6,8}", t) or re.fullmatch(r"[Tt]\d{1,2}", t)):
            out["camp_date"] = t
            break
    return out


def campaign_owner(name):
    """Sản phẩm SỞ HỮU một campaign, suy từ tên — độc lập với việc đọc được nước hay không.

    Vì sao KHÔNG dùng lại `camp_project` của `parse_campaign_name`: hàm đó chỉ gán chủ khi
    token ĐẦU TIÊN là một mã nước đã biết. Campaign đặt tên kiểu `Global_<mã>_…`,
    `ĐNA_<mã>_…`, `EU_<mã>_…` rơi hết vào nhóm "không rõ chủ" — đo 21/09/2026 trên một
    tài khoản dùng chung:
    6 campaign kiểu đó mang 21,4 triệu VND, tức hơn 10% chi của sản phẩm. Lọc theo
    `camp_project` là XOÁ MẤT chỗ đó; không lọc gì thì campaign của sản phẩm khác tràn sang.
    Hàm này tìm mã sản phẩm ở BẤT KỲ token nào, và nhận cả định danh gói ứng dụng.

    Trả "" khi không chắc — chỗ gọi phải GIỮ dòng không rõ chủ, không được đoán.
    """
    if not name:
        return ""
    toks = [re.sub(r"[^A-Za-z0-9]", "", t).upper() for t in re.split(r"[_ ]+", name)]
    for t in toks:
        if t and t in DECLARED_CODES:
            return t
    low = name.lower()
    for code, pkg in PACKAGE_TO_CODE.items():
        if pkg and pkg in low:
            return code
    return ""


def _package_map():
    """Định danh gói/bundle → mã sản phẩm, đọc từ registry (không gõ cứng)."""
    out = {}
    try:
        from registry import project as _project
        for code in DECLARED_CODES:
            try:
                spec = _project(code) or {}
            except Exception:
                continue
            for field in ("play_package", "ios_bundle_id", "bundle_id"):
                val = str(spec.get(field) or "").strip().lower()
                if val:
                    out[code] = val
                    break
    except Exception:
        pass
    return out


PACKAGE_TO_CODE = _package_map()


def load_creds():
    # Lớp commit (config/google_ads_oauth_client.json) + lớp local của máy (CRED) — xem scripts/google_ads_creds.py
    from google_ads_creds import load as _load_creds  # noqa: PLC0415
    return _load_creds(local=CRED)


def access_token(c):
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": c["client_id"], "client_secret": c["client_secret"],
        "refresh_token": c["refresh_token"], "grant_type": "refresh_token"})
    if r.status_code != 200 and is_auth_error(r.status_code, r.text):
        raise AuthBlocked(f"HTTP {r.status_code}: {r.text}")
    r.raise_for_status()
    return r.json()["access_token"]


# Tài khoản được bật bằng cờ `--direct` cho RIÊNG lượt chạy này (không ghi vào config). Cùng một cơ
# chế với khai báo `google_ads_direct_access`: `headers()` chỉ hỏi MỘT nơi — tập tài khoản đăng nhập
# trực tiếp — nên không có cách thứ hai để quyết định có gửi header MCC hay không.
RUN_DIRECT_ACCOUNTS = set()
# Preset@tai khoan bi cat cut trong luot chay (change_history cham LIMIT) -> exit khac 0 cuoi luot.
RUN_INCOMPLETE = []


def direct_access_accounts():
    """Tập tài khoản đăng nhập TRỰC TIẾP — KHÔNG gửi `login-customer-id` của MCC.

    Hai nguồn cho CÙNG MỘT cơ chế: (1) sản phẩm khai `google_ads_direct_access: true` trong
    config/projects.json — mọi tài khoản của sản phẩm đó (`google_ads_customer_id` +
    `google_ads_accounts`); (2) cờ `--direct` của lượt chạy — chỉ tài khoản đang kéo.

    Đây là tài khoản user được cấp quyền THẲNG, không nằm dưới MCC trong chìa khoá. Gửi
    `login-customer-id` của MCC cho nó là 403 USER_PERMISSION_DENIED (đo 26/10/2026),
    nên header đó phải bỏ đúng cho các tài khoản này, không bỏ cho tài khoản khác. Quyết
    định theo TÀI KHOẢN, không theo sản phẩm hay cả lượt chạy: nhiều sản phẩm dùng chung một
    tài khoản độc lập thì khai ở MỘT sản phẩm là đủ — sản phẩm anh em khai thiếu vẫn kéo được.

    `--list-accounts` chỉ liệt kê con của MCC nên KHÔNG BAO GIỜ thấy tài khoản độc lập: quét hết
    MCC mà không thấy không có nghĩa là sản phẩm không chạy Google Ads (nhầm 27/10/2026).
    """
    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    projects = cfg.get("projects") or cfg
    out = set(RUN_DIRECT_ACCOUNTS)
    for meta in projects.values():
        if isinstance(meta, dict) and meta.get("google_ads_direct_access"):
            out.update(str(a).replace("-", "") for a in (meta.get("google_ads_accounts") or []))
            if meta.get("google_ads_customer_id"):
                out.add(str(meta["google_ads_customer_id"]).replace("-", ""))
    return out


def headers(c, at, account=None):
    h = {"Authorization": f"Bearer {at}", "developer-token": c["developer_token"]}
    direct = account is not None and str(account).replace("-", "") in direct_access_accounts()
    if c.get("login_customer_id") and not direct:
        h["login-customer-id"] = c["login_customer_id"]
    return h


def fmt_id(cid):
    cid = str(cid)
    return f"{cid[:3]}-{cid[3:6]}-{cid[6:]}" if len(cid) == 10 else cid


def flatten(row):
    out = {}
    def walk(o, pre=""):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, f"{pre}{k}.")
        else:
            leaf = pre[:-1].split(".")[-1]
            if leaf in MICROS:
                try:
                    o = round(float(o) / 1_000_000, 2)
                except Exception:
                    pass
            out[pre[:-1]] = o
    walk(row)
    return out


def run_query(c, at, account, query):
    url = f"https://googleads.googleapis.com/{c.get('api_version','v24')}/customers/{account}/googleAds:searchStream"
    r = requests.post(url, headers=headers(c, at, account), json={"query": query})
    if r.status_code != 200:
        print(f"HTTP {r.status_code}: {r.text[:500]}")
        if is_auth_error(r.status_code, r.text):
            raise AuthBlocked(f"HTTP {r.status_code}: {r.text}")
        r.raise_for_status()
    return [x for ch in r.json() for x in ch.get("results", [])]


def list_accounts(c, at):
    mcc = c.get("login_customer_id") or c["customer_id"]
    q = ("SELECT customer_client.id, customer_client.descriptive_name, customer_client.manager, "
         "customer_client.currency_code, customer_client.status FROM customer_client")
    for row in run_query(c, at, mcc, q):
        cc = row["customerClient"]
        print(f"  {fmt_id(cc.get('id'))} | {cc.get('descriptiveName')} | "
              f"MCC={cc.get('manager')} | {cc.get('currencyCode')} | {cc.get('status')}")


def split_csv_arg(value):
    return [x.strip() for x in value.split(",") if x.strip()] if value else []


def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


def resolve_geo(geo):
    key = geo.strip().upper()
    if key in GEO_TARGET_IDS:
        return key, f"geoTargetConstants/{GEO_TARGET_IDS[key]}"
    if key.isdigit():
        return key, f"geoTargetConstants/{key}"
    if key.startswith("GEOTARGETCONSTANTS/"):
        return key.rsplit("/", 1)[-1], geo
    raise ValueError(f"Unsupported --geo '{geo}'. Supported: {', '.join(sorted(GEO_TARGET_IDS))}")


def resolve_lang(lang):
    if not lang:
        return "", ""
    raw = lang.strip()
    if raw.isdigit():
        return raw, f"languageConstants/{raw}"
    if raw.lower().startswith("languageconstants/"):
        return raw.rsplit("/", 1)[-1], raw
    key = re.sub(r"[^A-Z0-9]+", "_", raw.upper()).strip("_")
    compact = re.sub(r"[^A-Z0-9]+", "", raw.upper())
    lang_id = LANGUAGE_IDS.get(key) or LANGUAGE_IDS.get(compact)
    if not lang_id:
        raise ValueError(f"Unsupported --lang '{lang}'. Use a language ID or one of: "
                         "English, Japanese, Chinese traditional, Vietnamese, Indonesian")  # agnostic-ok: liệt kê ngôn ngữ Google hỗ trợ
    return lang_id, f"languageConstants/{lang_id}"


def micros_to_unit(value):
    if value in (None, ""):
        return ""
    try:
        return round(float(value) / 1_000_000, 2)
    except Exception:
        return value


def seeds_for_geo(args, geo):
    seeds = split_csv_arg(args.seeds)
    if args.seeds_file:
        data = json.loads(Path(args.seeds_file).read_text(encoding="utf-8-sig"))
        seeds = data.get(geo.upper(), seeds)
    seen = set()
    out = []
    for seed in seeds:
        key = seed.strip().lower()
        if key and key not in seen:
            seen.add(key)
            out.append(seed.strip())
    if not out:
        raise ValueError(f"No seeds provided for geo {geo}. Use --seeds or --seeds-file.")
    return out


def fetch_keyword_ideas(c, at, account, geo_resource, lang_resource, seeds):
    url = f"https://googleads.googleapis.com/{c.get('api_version','v24')}/customers/{account}:generateKeywordIdeas"
    req_headers = headers(c, at, account)
    req_headers["Content-Type"] = "application/json"
    all_results = []
    for batch in chunks(seeds, 20):
        body = {
            "geoTargetConstants": [geo_resource],
            "keywordPlanNetwork": "GOOGLE_SEARCH",
            "keywordSeed": {"keywords": batch},
        }
        if lang_resource:
            body["language"] = lang_resource
        page_token = None
        while True:
            if page_token:
                body["pageToken"] = page_token
            else:
                body.pop("pageToken", None)
            r = requests.post(url, headers=req_headers, json=body)
            if r.status_code != 200:
                print(f"HTTP {r.status_code}: {r.text}")
                r.raise_for_status()
            payload = r.json()
            all_results.extend(payload.get("results", []))
            page_token = payload.get("nextPageToken")
            if not page_token:
                break
    return all_results


def keyword_idea_row(geo, lang_label, result):
    metrics = result.get("keywordIdeaMetrics", {}) or {}
    return {
        "geo": geo,
        "lang": lang_label,
        "keyword": result.get("text", ""),
        "avg_monthly_searches": int(metrics.get("avgMonthlySearches") or 0),
        "competition": metrics.get("competition", ""),
        "competition_index": metrics.get("competitionIndex", ""),
        "low_top_page_bid": micros_to_unit(metrics.get("lowTopOfPageBidMicros")),
        "high_top_page_bid": micros_to_unit(metrics.get("highTopOfPageBidMicros")),
    }


def keyword_idea_monthly_rows(summary_row, result):
    metrics = result.get("keywordIdeaMetrics", {}) or {}
    out = []
    for item in metrics.get("monthlySearchVolumes", []) or []:
        month_name = str(item.get("month", "")).upper()
        month_num = MONTH_NUM.get(month_name)
        year = int(item.get("year") or 0)
        if not (year and month_num):
            continue
        out.append({
            "geo": summary_row["geo"],
            "lang": summary_row["lang"],
            "keyword": summary_row["keyword"],
            "avg_monthly_searches": summary_row["avg_monthly_searches"],
            "competition": summary_row["competition"],
            "year": year,
            "month_num": month_num,
            "ym": f"{year:04d}-{month_num:02d}",
            "searches": int(item.get("monthlySearches") or 0),
        })
    return sorted(out, key=lambda r: r["ym"])


def keyword_idea_record(geo, lang_label, result):
    row = keyword_idea_row(geo, lang_label, result)
    return {
        "row": row,
        "monthly_rows": keyword_idea_monthly_rows(row, result),
    }


def dedupe_keyword_records(records):
    best = {}
    for record in records:
        row = record["row"]
        key = row["keyword"].strip().lower()
        if not key:
            continue
        prev = best.get(key)
        if prev is None or row["avg_monthly_searches"] > prev["row"]["avg_monthly_searches"]:
            best[key] = record
    return sorted(best.values(), key=lambda r: (-r["row"]["avg_monthly_searches"], r["row"]["keyword"].lower()))


def write_keyword_monthly(out, records):
    fieldnames = ["geo", "lang", "keyword", "avg_monthly_searches", "competition",
                  "year", "month_num", "ym", "searches"]
    count = 0
    skipped = 0
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for record in records:
            monthly_rows = record["monthly_rows"]
            if not monthly_rows:
                skipped += 1
                continue
            for row in monthly_rows:
                w.writerow(row)
                count += 1
    return count, skipped


def dedupe_keyword_rows(rows):
    records = [{"row": row, "monthly_rows": []} for row in rows]
    return [record["row"] for record in dedupe_keyword_records(records)]


def run_keyword_ideas(c, at, account, args):
    geos = split_csv_arg(args.geo)
    if not geos:
        raise ValueError("Can --geo cho preset keyword_ideas.")
    if args.out and len(geos) > 1:
        raise ValueError("--out chi dung khi chay 1 geo.")

    lang_label, lang_resource = resolve_lang(args.lang)
    today = datetime.date.today().isoformat()
    outputs = []
    for geo_arg in geos:
        geo, geo_resource = resolve_geo(geo_arg)
        seeds = seeds_for_geo(args, geo)
        results = fetch_keyword_ideas(c, at, account, geo_resource, lang_resource, seeds)
        records = dedupe_keyword_records([keyword_idea_record(geo, lang_label, r) for r in results])
        rows = [record["row"] for record in records]

        KW_OUTDIR.mkdir(parents=True, exist_ok=True)
        out = Path(args.out) if args.out else KW_OUTDIR / f"{FP}_kwSearchVol_gkp_{geo}_{today}.csv"
        fieldnames = ["geo", "lang", "keyword", "avg_monthly_searches", "competition",
                      "competition_index", "low_top_page_bid", "high_top_page_bid"]
        with open(out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            for row in rows:
                w.writerow(row)
        outputs.append((geo, out, len(rows), rows[:5]))
        print(f"OK [keyword_ideas]: {len(rows)} dong ({geo}, seeds={len(seeds)}) -> {out.name}")
        if args.monthly:
            monthly_out = KW_OUTDIR / f"{FP}_kwTrend_gkp_{geo}_{today}.csv"
            monthly_count, skipped = write_keyword_monthly(monthly_out, records)
            print(f"OK [keyword_ideas monthly]: {monthly_count} dong ({geo}, skipped_empty={skipped}) -> {monthly_out.name}")
        for row in rows[:5]:
            print(f"   {row['keyword']} | {row['avg_monthly_searches']}")
    return outputs


def _unwrap_resource(res):
    """old/new_resource cua change_event boc trong MOT khoa theo loai ({"campaign": {...}},
    {"adGroup": {...}}...). Tra phan ruot — voi dong CAMPAIGN dung bang luoc do cu."""
    if isinstance(res, dict) and len(res) == 1:
        inner = next(iter(res.values()))
        if isinstance(inner, dict):
            return inner
    return res if isinstance(res, dict) else {}


def _micros(v):
    return round(float(v) / 1_000_000, 2) if v not in (None, "") else ""


def build_change_row(x):
    ce = x["changeEvent"]
    rtype = ce.get("changeResourceType", "")
    orr = _unwrap_resource(ce.get("oldResource", {}))
    nr = _unwrap_resource(ce.get("newResource", {}))
    camp = x.get("campaign", {}) or {}

    def tcpa(res):
        if rtype != "CAMPAIGN":
            return ""
        v = (res.get("targetCpa", {}) or {}).get("targetCpaMicros")
        if v in (None, ""):
            v = (res.get("maximizeConversions", {}) or {}).get("targetCpaMicros")
        return _micros(v)

    def budget(res):
        return _micros(res.get("amountMicros")) if rtype == "CAMPAIGN_BUDGET" else ""

    return {
        "change_date_time": ce.get("changeDateTime"),
        "change_resource_type": rtype,
        "resource_change_operation": ce.get("resourceChangeOperation", ""),
        "client_type": ce.get("clientType", ""),
        "user_email": ce.get("userEmail"),
        "campaign.id": camp.get("id", ""),
        "campaign.name": camp.get("name", ""),
        "change_resource_name": ce.get("changeResourceName", ""),
        "ad_group": ce.get("adGroup", ""),
        "asset": ce.get("asset", ""),
        "changed_fields": ce.get("changedFields", ""),
        "old_tcpa": tcpa(orr), "new_tcpa": tcpa(nr),
        "old_budget": budget(orr), "new_budget": budget(nr),
        "old_resource": json.dumps(orr, ensure_ascii=False),
        "new_resource": json.dumps(nr, ensure_ascii=False),
        "change_event": ce.get("resourceName", ""),
    }


def _ts(t):
    return t.strftime("%Y-%m-%d %H:%M:%S")


def fetch_change_events(c, at, account, fields, start, end):
    """change_event tu `start` toi het ngay `end`, MOI loai tai nguyen.

    Mot truy van cho ca cua so (nua mo [lo, hi) nen khong rot su kien o giay le). Cua so nao
    tra du CHANGE_LIMIT dong thi CHIA DOI va hoi lai tung nua, toi khi con 1 gio; 1 gio van
    cham tran -> phan do bi cat, ghi vao `truncated` de luot chay bao CHUA DU (thay vi im
    lang mat dong). Khong keo tung ngay: change_event cham (~4 giay/truy van, do 05/11/2026),
    30 truy van/tai khoan la hon 2 phut ma da so ngay chi vai chuc dong.
    Tra (rows, truncated_windows, n_queries).
    """
    rows, truncated, nq = [], [], 0

    def pull(lo, hi):
        nonlocal nq
        q = (f"SELECT {', '.join(fields)} FROM change_event "
             f"WHERE change_event.change_date_time >= '{_ts(lo)}' "
             f"AND change_event.change_date_time < '{_ts(hi)}' "
             f"ORDER BY change_event.change_date_time DESC LIMIT {CHANGE_LIMIT}")
        got = run_query(c, at, account, q)
        nq += 1
        if len(got) >= CHANGE_LIMIT:
            if hi - lo > CHANGE_MIN_WINDOW:
                mid = lo + (hi - lo) / 2
                mid = mid.replace(microsecond=0)
                pull(lo, mid)
                pull(mid, hi)
                return
            truncated.append(f"{_ts(lo)}..{_ts(hi)}")
        rows.extend(got)

    lo = datetime.datetime.combine(start, datetime.time())
    pull(lo, datetime.datetime.combine(end + datetime.timedelta(days=1), datetime.time()))
    rows.sort(key=lambda x: (x.get("changeEvent") or {}).get("changeDateTime", ""), reverse=True)
    return rows, truncated, nq


def account_today(tz_name):
    """Ngay hom nay theo mui gio cua tai khoan (customer.time_zone); doc khong duoc -> ngay may."""
    if tz_name:
        try:
            from zoneinfo import ZoneInfo
            return datetime.datetime.now(ZoneInfo(tz_name)).date()
        except Exception:  # thieu CSDL mui gio (Windows khong co tzdata) -> lui ve ngay may
            pass
    return datetime.date.today()


_ACCOUNT_TZ = {}


class NoAccountTz(RuntimeError):
    """Khong doc duoc customer.time_zone cua tai khoan -> khong dat ngay cho ban chup co ngay (khong lui ve ngay may)."""


def account_time_zone(c, at, account):
    """customer.time_zone cua tai khoan (mot truy van nhe, nho theo tai khoan trong mot lan chay); khong doc duoc
    -> "" (account_today lui ve ngay may)."""
    if account not in _ACCOUNT_TZ:
        rows = run_query(c, at, account, "SELECT customer.time_zone FROM customer")
        _ACCOUNT_TZ[account] = next((str((r.get("customer") or {}).get("timeZone") or "") for r in rows or []
                                     if (r.get("customer") or {}).get("timeZone")), "")
    return _ACCOUNT_TZ[account]


_CHANGE_CACHE = {}


def _join(values):
    return "|".join(str(v) for v in values if v not in (None, ""))


def _camel_key(field):
    """`campaign.target_cpa.target_cpa_micros` -> `campaign.targetCpa.targetCpaMicros` (khoa cua flatten)."""
    def camel(part):
        head, *rest = part.split("_")
        return head + "".join(x[:1].upper() + x[1:] for x in rest)
    return ".".join(camel(x) for x in field.split("."))


def fetch_campaign_settings(c, at, account, fields):
    """Anh chup cai dat: 1 dong/campaign (chua REMOVED) + tieu chi vung/ngon ngu gon thanh cot.

    Ba truy van phu (deu chi doc): campaign_criterion LOCATION/LANGUAGE, ten nhan
    (campaign_label), ten + loai conversion action dang toi uu. Gia tri danh sach noi bang "|".
    """
    q = (f"SELECT {', '.join(fields)} FROM campaign "
         "WHERE campaign.status != 'REMOVED'")
    # Cot co dinh theo `fields` (API bo han truong rong, vd labels) de luoc do khong troi theo ngay.
    keys = [_camel_key(f) for f in fields]
    recs = []
    for row in run_query(c, at, account, q):
        d = {k: "" for k in keys}
        d.update(flatten(row))
        recs.append({k: (_join(v) if isinstance(v, list) else v) for k, v in d.items()})

    crit = {}
    qc = ("SELECT campaign.id, campaign_criterion.type, campaign_criterion.negative, "
          "campaign_criterion.location.geo_target_constant, "
          "campaign_criterion.language.language_constant FROM campaign_criterion "
          "WHERE campaign_criterion.type IN ('LOCATION', 'LANGUAGE') "
          "AND campaign_criterion.status != 'REMOVED' AND campaign.status != 'REMOVED'")
    for row in run_query(c, at, account, qc):
        cid = str(row.get("campaign", {}).get("id") or "")
        cc = row.get("campaignCriterion", {}) or {}
        neg = "_negative" if cc.get("negative") else ""
        if cc.get("type") == "LOCATION":
            gid = str((cc.get("location") or {}).get("geoTargetConstant") or "").rsplit("/", 1)[-1]
            if gid:
                crit.setdefault(cid, {}).setdefault("geo_targets" + neg, []).append(gid)
        elif cc.get("type") == "LANGUAGE":
            lid = str((cc.get("language") or {}).get("languageConstant") or "").rsplit("/", 1)[-1]
            if lid:
                crit.setdefault(cid, {}).setdefault("languages" + neg, []).append(lid)

    labels = {}
    for row in run_query(c, at, account, "SELECT campaign.id, label.name FROM campaign_label"):
        cid = str(row.get("campaign", {}).get("id") or "")
        name = (row.get("label") or {}).get("name")
        if cid and name:
            labels.setdefault(cid, []).append(name)

    conv = {}
    qa = ("SELECT conversion_action.resource_name, conversion_action.name, "
          "conversion_action.category FROM conversion_action")
    for row in run_query(c, at, account, qa):
        ca = row.get("conversionAction") or {}
        conv[ca.get("resourceName", "")] = (ca.get("name", ""), ca.get("category", ""))

    tz = next((str(d.get("customer.timeZone") or "") for d in recs if d.get("customer.timeZone")), "")
    snap = account_today(tz).isoformat()
    out = []
    for d in recs:
        cid = str(d.get("campaign.id") or "")
        cr = crit.get(cid, {})
        geos = sorted(cr.get("geo_targets", []), key=str)
        # geo_countries chi ma ISO cap nuoc; id vung/thanh pho sang geo_targets_non_country.
        actions = [a for a in str(d.get("campaign.selectiveOptimization.conversionActions") or "").split("|") if a]
        out.append({
            "snapshot_date": snap,
            **d,
            "label_names": _join(sorted(labels.get(cid, []))),
            "conversion_action_names": _join(conv.get(a, ("", ""))[0] for a in actions),
            "conversion_action_categories": _join(conv.get(a, ("", ""))[1] for a in actions),
            "geo_targets": _join(geos),
            "geo_countries": _join(GEO_ID_TO_ISO[g] for g in geos if g in GEO_ID_TO_ISO),
            "geo_targets_non_country": _join(g for g in geos if g not in GEO_ID_TO_ISO),
            "geo_targets_negative": _join(sorted(cr.get("geo_targets_negative", []), key=str)),
            "languages": _join(sorted(cr.get("languages", []), key=str)),
            "languages_negative": _join(sorted(cr.get("languages_negative", []), key=str)),
        })
    return out


def change_row_app_id(r):
    """app_id ghi trong old/new_resource cua mot dong change (dong TAO campaign chi co cai nay)."""
    m = re.search(r'"appId": "([^"]+)"', f"{r.get('new_resource') or ''}{r.get('old_resource') or ''}")
    return m.group(1) if m else ""


def keep_change_rows_of_owner(recs, args):
    """Bỏ dòng lịch sử thay đổi không thuộc sản phẩm đang kéo (`--project`, mặc định PROJECT).

    Tài khoản dùng chung nhiều app thì change_event của app khác cũng về đây. Dòng TẠO
    campaign không mang tên campaign — chỉ có app_id trong tài nguyên mới — nên bộ lọc
    theo tên không thấy nó. Chủ suy từ tên campaign; không có tên thì suy từ app_id qua
    config/projects.json. Dòng có tên nhưng không đọc được chủ vẫn GIỮ (như `campaign_owner`
    dặn); dòng không tên mà app_id không quy được về sản phẩm nào thì bỏ, vì để lại là
    nhét dữ liệu của app lạ vào products/<MÃ>/ — vd asset cấp tài khoản (campaign.id "0")
    của app khác. Áp CẢ khi không có `--project` (trước đây không lọc -> dòng đó lọt vào nhà
    sản phẩm đang chạy); `--by-app` không qua đây mà đưa dòng vô chủ về Portfolio.
    """
    wanted = ({x.strip().upper() for x in args.project.split(",")} if args.project
              else {PROJECT})
    app_map = load_app_map()
    kept, dropped = [], 0
    for r in recs:
        name = r.get("campaign.name") or ""
        if name:
            owner = campaign_owner(name)
            ok = (not owner) or owner in wanted
        else:
            app_id = change_row_app_id(r)
            ok = bool(app_id) and app_map.get(app_id) in wanted
        if ok:
            kept.append(r)
        else:
            dropped += 1
    if dropped:
        print(f"[google-ads] Đã bỏ {dropped} dòng change_event không thuộc {','.join(sorted(wanted))} "
              f"(app khác hoặc không quy được chủ) khỏi cây {PROJECT}", file=sys.stderr)
    return kept


def campaign_daily_truth(c, at, account, args, metric="cost"):
    """Chi theo NGÀY hỏi từ tài nguyên `campaign` — mốc soi các lát breakdown.

    Mỗi preset breakdown (`geo_daily`, `device_daily`, `adgroup_network_daily`…) cắt
    CÙNG một khoản chi theo một chiều khác. Khi một chiều không xác định được giá trị
    (quốc gia lạ, thiết bị lạ), Google có thể BỎ HẲN dòng đó khỏi view thay vì trả về
    ô "unknown" — lát đó hụt tiền mà không có lỗi nào. `geo_daily` chính là nguồn của
    spine Google Ads trong bộ gộp, nên phần hụt đi thẳng vào báo cáo.

    Tài nguyên `campaign` không có chiều phụ nào để rơi, nên tổng của nó là mốc sạch.
    Áp ĐÚNG bộ lọc sản phẩm của lượt kéo để hai vế cùng phạm vi.
    """
    field, key = (("metrics.cost_micros", "metrics.costMicros") if metric == "cost"
                  else (f"metrics.{metric}", f"metrics.{metric}"))
    q = (f"SELECT segments.date, campaign.id, campaign.name, {field} "
         f"FROM campaign WHERE segments.date BETWEEN '{args.start}' AND '{args.end}'")
    rows = run_query(c, at, account, q)
    # --by-app giu dong cua moi san pham (tach theo app_id) -> moc cung phai la ca tai khoan.
    recs = filter_campaign_records([flatten(r) for r in rows], args,
                                   by_app=bool(getattr(args, "by_app", False)))
    return preset_daily_landed(recs, key=key)


def preset_daily_landed(records, key="metrics.costMicros"):
    """Tổng `key` theo NGÀY của chính lát vừa land. `flatten` đã quy micro về đơn vị tiền
    (trước đây chia thêm 1e6 lần nữa: tỷ lệ vẫn đúng nhưng sổ ghi chi nhỏ đi một triệu lần)."""
    out = {}
    for d in records:
        day = str(d.get("segments.date") or "")[:10]
        if not day:
            continue
        val = float(d.get(key, 0) or 0)
        out[day] = out.get(day, Decimal("0")) + Decimal(str(val))
    return out


def project_aliases(codes: set) -> set:
    """Mã sản phẩm + các mã NGẮN mà tên campaign thật dùng thay cho nó.

    Tên campaign đặt `<NƯỚC>_<mã>_...`, nhưng mã trong tên không phải lúc nào cũng là mã sản phẩm
    (bí danh trong tên có thể khác mã khai trong registry). Lọc `--project` thuần thì ra 0 dòng — sự cố
    25/09/2026: một sản phẩm khi đó còn mã `MT` mà campaign ghi `mtk` (đã đổi mã 29/10/2026), lượt refresh
    ghi file rỗng mà báo OK. Bí danh đọc từ `campaign_name_substrings` của sản phẩm
    trong config/projects.json (chỉ lấy chuỗi ngắn một từ, đúng dạng token thứ hai của tên)."""
    out = set(codes)
    try:
        from registry import project as _project
        for code in codes:
            for sub in (_project(code) or {}).get("campaign_name_substrings") or []:
                tok = re.sub(r"[^A-Za-z]", "", str(sub)).upper()
                if tok and " " not in str(sub).strip() and 1 <= len(tok) <= 4:
                    out.add(tok)
    except Exception:
        pass
    return out


def filter_campaign_records(records, args, by_app=False):
    proj_set = project_aliases({x.strip().upper() for x in args.project.split(",")}) if args.project else None
    ctry_set = {x.strip().upper() for x in args.country.split(",")} if args.country else None
    plat = args.platform.strip().lower() if args.platform else None
    out_recs = []
    foreign = {}
    for d in records:
        cname = d.get("campaign.name", "")
        parsed = parse_campaign_name(cname) if cname else {c2: "" for c2 in PARSE_COLS}
        if cname:
            owner = campaign_owner(cname)
            # LƯỚI CHẶN LÂY NHIỄM (thêm 21/09/2026). Ba tài khoản Google Ads dùng CHUNG cho
            # nhiều sản phẩm, trong khi file ra luôn nằm trong `products/<MÃ>/…` và mang mã
            # sản phẩm trong tên. Bộ lọc `--project` là TUỲ CHỌN, nên lượt kéo không kèm cờ
            # ghi trọn tài khoản vào nhà một sản phẩm. Đo 21/09/2026: 14 dòng campaign của
            # một sản phẩm khác nằm trong 3 file của MH — số nhỏ, không cột nào báo, và
            # không ai thấy bằng mắt. Nay: dòng có chủ RÕ RÀNG là sản phẩm KHÁC thì loại.
            # Dòng KHÔNG đọc được chủ (tên campaign không theo khuôn) vẫn giữ — bỏ chúng là
            # mất dữ liệu thật, đúng lớp lỗi ngược lại.
            # Voi --by-app, chu la app_id (gan sau buoc nay, moi san pham mot file rieng) nen
            # KHONG loai theo ten o day — loai theo ten la mat dong cua san pham anh em ma
            # --by-app le ra tach ve dung nha (do 05/11/2026: 189/612 campaign bi bo).
            if not by_app and owner and owner != PROJECT and owner in DECLARED_CODES and (
                    not proj_set or owner not in proj_set):
                foreign[owner] = foreign.get(owner, 0) + 1
                continue
            # `--project` = "chỉ campaign THUỘC sản phẩm này". Lọc theo `camp_project` là
            # lọc theo một trường chỉ điền được khi tên campaign mở đầu bằng mã nước — nên
            # nó vừa bỏ sót (campaign `Global_<mã>_…` bị xem là vô chủ rồi bị loại, mất
            # 21,4 triệu VND chi thật trong một lần đo) vừa không chặn được chỗ cần chặn.
            if proj_set and owner not in proj_set:
                continue
            # Điền chủ vào cột dữ liệu khi khuôn tên không cho đọc ra nước: cột trống làm
            # mọi phép cắt theo sản phẩm ở hạ nguồn bỏ rơi đúng nhóm campaign này.
            if owner and not parsed.get("camp_project"):
                parsed["camp_project"] = owner
            if ctry_set and parsed["camp_country"] not in ctry_set:
                continue
            if plat and parsed["camp_platform"].lower() != plat:
                continue
        out_recs.append({**parsed, **d} if cname else d)
    if foreign:
        detail = ", ".join(f"{k}={v}" for k, v in sorted(foreign.items()))
        print(f"[google-ads] Đã loại {sum(foreign.values())} dòng của sản phẩm khác khỏi "
              f"cây {PROJECT}: {detail}", file=sys.stderr)
    return out_recs



# ---------------------------------------------------------------------------
# GAN CAMPAIGN -> SAN PHAM BANG app_id (co --by-app)
#
# VI SAO KHONG GAN THEO TEN CAMPAIGN: mot tai khoan chay nhieu app va mot app xuat
# hien o nhieu tai khoan. Do tren 2.566 campaign: hang tram campaign dat ten theo TEN
# GOI, co san pham ma HKR nhung ten campaign ghi HK, co noi dung DIC/DICT/BRAND =>
# loc theo ten vua bo sot vua gan sai. `campaign.app_campaign_setting.app_id` la dinh
# danh do chinh Google giu, khop 1-1 voi play_package (Android) hoac asc_app_id (iOS).
PORTFOLIO_GA_DIR = ROOT / "Portfolio" / "Raw Data" / "UA" / "Paid Ads" / "Google Ads"


def load_app_map():
    """{app_id -> ma san pham} doc tu config/projects.json (khong go cung ma nao)."""
    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    projects = cfg.get("projects") or cfg
    out = {}
    for code, meta in projects.items():
        if not isinstance(meta, dict):
            continue
        for key in ("play_package", "asc_app_id", "asa_adam_id"):
            val = str(meta.get(key) or "").strip()
            if val:
                out[val] = code
    return out


def fetch_campaign_apps(c, at, account):
    """{campaign.id -> (app_id, app_store)} cho campaign App cua mot tai khoan.

    Campaign khong phai dang App khong co truong nay -> khong co mat trong map, va
    ban ghi cua chung se roi vao nhom 'chua gan' thay vi bi gan bua vao mot san pham.
    """
    q = ("SELECT campaign.id, campaign.app_campaign_setting.app_id, "
         "campaign.app_campaign_setting.app_store FROM campaign")
    out = {}
    for row in run_query(c, at, account, q):
        d = flatten(row)
        cid = str(d.get("campaign.id") or "")
        app_id = str(d.get("campaign.appCampaignSetting.appId")
                     or d.get("campaign.app_campaign_setting.app_id") or "")
        store = str(d.get("campaign.appCampaignSetting.appStore")
                    or d.get("campaign.app_campaign_setting.app_store") or "")
        if cid and app_id:
            out[cid] = (app_id, store)
    return out


def annotate_by_app(records, camp_apps, app_map):
    """Gan them 3 cot app_id / app_store / product vao tung ban ghi."""
    for d in records:
        cid = str(d.get("campaign.id") or "")
        app_id, store = camp_apps.get(cid, ("", ""))
        d["app_id"] = app_id
        d["app_store"] = store
        d["product"] = app_map.get(app_id, "")
    return records


def fixed_columns(records, fields):
    """Cot co dinh theo `fields`: API bo han truong rong/false (proto3) — khong lap thi cot vang mat theo ngay va moi
    phep so ban chup (bam cau hinh) doi chi vi luoc do troi."""
    keys = [_camel_key(f) for f in fields]
    out = []
    for d in records:
        row = {k: "" for k in keys}
        row.update(d)
        out.append({k: (_join(v) if isinstance(v, list) else v) for k, v in row.items()})
    return out


def annotate_conv_actions_by_app(records, app_map):
    """conversion_action la cau hinh cap tai khoan: gan san pham theo `conversionAction.appId` (dinh danh cua
    Google). Action khong co app_id (web, goi dien, import…) -> nhom 'chua gan' (Portfolio other-apps), KHONG
    vao nha san pham nao."""
    for d in records:
        app_id = str(d.get("conversionAction.appId") or "")
        d["app_id"] = app_id
        d["product"] = app_map.get(app_id, "")
    return records


def asset_content_by_campaign(c, at, account, assets):
    """Noi dung asset (cap tai khoan) x campaign dang dung no (ad_group_ad_asset_view, chi doc): moi dong =
    (campaign, asset, field_type) + trang thai duyet. Asset khong gan campaign nao -> khong co dong (thu vien thua)."""
    by_id = {str(a.get("asset.id") or ""): a for a in assets}
    seen, out = {}, []
    for row in run_query(c, at, account, ASSET_LINK_QUERY):
        d = flatten(row)
        cid, aid = str(d.get("campaign.id") or ""), str(d.get("asset.id") or "")
        ft = str(d.get("adGroupAdAssetView.fieldType") or "")
        key = (cid, aid, ft)
        ad_id = str(d.get("adGroupAd.ad.id") or "")
        if not cid or not aid:
            continue
        if key in seen:
            # cung asset gan nhieu ad: mot dong (camp, asset, loai) + danh sach ad dung no (`ad_ids`, ngan bang |)
            base = seen[key]
            if ad_id and ad_id not in base["ad_ids"].split("|"):
                base["ad_ids"] = "|".join(x for x in (base["ad_ids"], ad_id) if x)
            continue
        base = dict(by_id.get(aid) or {"asset.id": aid})
        base.update({"campaign.id": cid, "field_type": ft,
                     "approval_status": str(d.get("adGroupAdAssetView.policySummary.approvalStatus") or ""),
                     "enabled": d.get("adGroupAdAssetView.enabled", ""), "ad_ids": ad_id})
        seen[key] = base
        out.append(base)
    return out


def ad_text_rows(rows):
    """Preset ad_text: moi AppAd (headlines/descriptions la danh sach AdTextAsset) -> moi DONG chu mot ban ghi
    (AD_TEXT_COLUMNS). Chu nguyen van + trang thai duyet cua dong (policySummaryInfo) + nhan hieu qua cua Google."""
    out = []
    for r in rows:
        camp = r.get("campaign") or {}
        aga = r.get("adGroupAd") or {}
        ad = aga.get("ad") or {}
        app_ad = ad.get("appAd") or {}
        pol = aga.get("policySummary") or {}
        base = {"campaign.id": str(camp.get("id") or ""), "ad_group.id": str((r.get("adGroup") or {}).get("id") or ""),
                "ad.id": str(ad.get("id") or ""), "ad.status": str(aga.get("status") or ""),
                "ad.approval_status": str(pol.get("approvalStatus") or ""),
                "ad.review_status": str(pol.get("reviewStatus") or "")}
        for ft, key in (("HEADLINE", "headlines"), ("DESCRIPTION", "descriptions")):
            for i, item in enumerate(app_ad.get(key) or []):
                item = item if isinstance(item, dict) else {}
                psi = item.get("policySummaryInfo") or {}
                out.append({**base, "field_type": ft, "position": i, "text": str(item.get("text") or ""),
                            "approval_status": str(psi.get("approvalStatus") or ""),
                            "review_status": str(psi.get("reviewStatus") or ""),
                            "performance_label": str(item.get("assetPerformanceLabel") or "")})
    return out


def ad_media_rows(rows):
    """Preset ad_group_ad_media: moi AppAd MOT ban ghi (AD_MEDIA_COLUMNS) — asset anh / video la resource name noi
    bang "|" (ten tai nguyen khong chua "|"), chu headlines / descriptions la danh sach JSON nguyen van (chu co the
    chua "|"). Nguon media tai dung cua UAC Autopilot (chi doc)."""
    out = []
    for r in rows:
        camp = r.get("campaign") or {}
        aga = r.get("adGroupAd") or {}
        ad = aga.get("ad") or {}
        app_ad = ad.get("appAd") or {}
        pol = aga.get("policySummary") or {}

        def assets(key):
            return "|".join(str((x or {}).get("asset") or "") for x in app_ad.get(key) or []
                            if isinstance(x, dict) and x.get("asset"))

        def texts(key):
            return json.dumps([str((x or {}).get("text") or "") for x in app_ad.get(key) or [] if isinstance(x, dict)],
                              ensure_ascii=False)
        out.append({"campaign.id": str(camp.get("id") or ""), "ad_group.id": str((r.get("adGroup") or {}).get("id") or ""),
                    "ad.id": str(ad.get("id") or ""), "ad.status": str(aga.get("status") or ""),
                    "ad.approval_status": str(pol.get("approvalStatus") or ""),
                    "ad.ad_strength": str(aga.get("adStrength") or ""), "images": assets("images"),
                    "youtube_videos": assets("youtubeVideos"), "headlines_json": texts("headlines"),
                    "descriptions_json": texts("descriptions")})
    return out


def token_check(c, accounts):
    """Kiem chia doc (refresh token) bang MOT truy van re moi tai khoan (customer.currency_code). Tra danh sach
    {account, status OK|AUTH|ERROR, currency, why}. AUTH = invalid_grant / 401 / 403 (token het han, bi thu hoi,
    mat quyen) — can nguoi cap lai; ERROR = loi khac (mang, 5xx)."""
    def short(exc):
        return re.sub(r"\s+", " ", str(exc))[:240]
    if not c.get("refresh_token"):
        return [{"account": a, "status": "AUTH", "currency": "", "why": "chua co refresh_token"} for a in accounts]
    try:
        at = access_token(c)
    except AuthBlocked as exc:
        return [{"account": a, "status": "AUTH", "currency": "", "why": short(exc)} for a in accounts]
    except Exception as exc:  # noqa: BLE001
        return [{"account": a, "status": "ERROR", "currency": "", "why": f"{type(exc).__name__}: {short(exc)}"}
                for a in accounts]
    out = []
    for a in accounts:
        try:
            rows = run_query(c, at, a, TOKEN_CHECK_QUERY)
            cur = str(flatten(rows[0]).get("customer.currencyCode") or "") if rows else ""
            out.append({"account": a, "status": "OK", "currency": cur, "why": ""})
        except AuthBlocked as exc:
            out.append({"account": a, "status": "AUTH", "currency": "", "why": short(exc)})
        except Exception as exc:  # noqa: BLE001
            out.append({"account": a, "status": "ERROR", "currency": "", "why": f"{type(exc).__name__}: {short(exc)}"})
    return out


def token_check_exit(results):
    """0 = moi tai khoan OK · 3 = co tai khoan AUTH (token hong) · 4 = loi khac."""
    st = {r["status"] for r in results}
    return 3 if "AUTH" in st else (4 if st - {"OK"} or not results else 0)


def split_by_product(records):
    """{ma san pham -> [ban ghi]}; app ngoai danh muc gom vao khoa rong."""
    groups = {}
    for d in records:
        groups.setdefault(d.get("product") or "", []).append(d)
    return groups


def by_app_output_path(code, preset_name, account, rng, mkdir=True):
    if code:
        base = raw_dir("UA", "Paid Ads", "Google Ads", code=code)
        tag = code
    else:
        base = PORTFOLIO_GA_DIR
        tag = "other-apps"
    if mkdir:
        base.mkdir(parents=True, exist_ok=True)
    # agnostic-ok: `{tag}` CHÍNH LÀ mã sản phẩm (gán ở 6 dòng trên), hoặc "other-apps"
    # cho campaign chưa khai app — và nhánh đó ghi sang cây Portfolio, không vào nhà ai.
    return base / f"google_ads_{preset_name}_{account}_{tag}_{rng}.csv"


def output_path(args, preset_name, account, rng):
    """Duong ghi cua luot keo theo THAM SO DONG LENH.

    Hai rang buoc, deu la hau qua cua su co 17/08/2026:

    1. Ma san pham LUON co trong ten. Ten khong mang ma thi hai san pham keo cung mot
       preset se de len nhau, hoac file lac sang cay khac ma khong ai thay.
    2. Ban keo CAT THEO THI TRUONG (`--country`) ghi vao thu muc con `_adhoc/`. No khong
       phai ban day du cua san pham, ma moi ben doc deu glob MOT CAP trong `Google Ads/`
       (build_google_ads_dashboard, google_ads_funnel_decomp, clean_paid_ads, ua_weekly) —
       de chung cung cap la som muon cung co luot chay nham ban cat lam ban day du va bao
       cao thieu het cac thi truong con lai. Dat sau mot cap thu muc la rao chan re nhat.
    """
    code = (args.project or "").replace(",", "-") or PROJECT
    if args.country:
        d = OUTDIR / "_adhoc"
        d.mkdir(parents=True, exist_ok=True)
        country = args.country.replace(",", "-")
        return d / f"google_ads_{preset_name}_{account}_{code}_{rng}_{country}.csv"
    return OUTDIR / f"google_ads_{preset_name}_{account}_{code}_{rng}.csv"


def write_csv(out, records):
    keys = []
    for d in records:
        for k in d:
            if k not in keys:
                keys.append(k)
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for d in records:
            w.writerow(d)


def segment_date_range(records):
    dates = [d.get("segments.date") for d in records if d.get("segments.date")]
    return (min(dates), max(dates)) if dates else ("", "")


def summary_line(summary):
    if summary["status"] == "incomplete":
        return (f"SUMMARY [{summary['preset']}]: status=incomplete rows={summary['rows']} "
                f"file={summary['file'].name} error={summary.get('error', '')}")
    if summary["status"] != "ok":
        err = summary.get("error", "")
        return f"SUMMARY [{summary['preset']}]: status=error rows=0 dates=- file=- error={err}"
    date_min = summary.get("date_min") or ""
    date_max = summary.get("date_max") or ""
    dates = f"{date_min}->{date_max}" if date_min and date_max else "-"
    return (f"SUMMARY [{summary['preset']}]: status=ok rows={summary['rows']} "
            f"dates={dates} file={summary['file'].name}")


def run_preset(c, at, account, args, preset_name):
    p = PRESETS[preset_name]
    kind = p["kind"]

    if kind == "keyword_ideas":
        outputs = run_keyword_ideas(c, at, account, args)
        rows = sum(item[2] for item in outputs)
        return {"preset": preset_name, "kind": kind, "status": "ok",
                "rows": rows, "file": Path(outputs[0][1]) if outputs else Path(""),
                "date_min": "", "date_max": ""}
    truncated, change_window = [], None
    if kind == "change":
        end = datetime.date.fromisoformat(args.end) if args.end else datetime.date.today()
        api_floor = datetime.date.today() - datetime.timedelta(days=29)
        requested_start = datetime.date.fromisoformat(args.start) if args.start else api_floor
        start = max(api_floor, requested_start)
        # change_history + change_events dung chung MOT luot hoi (cung tai khoan + cua so).
        ckey = (account, start, end, tuple(p["fields"]))
        if ckey not in _CHANGE_CACHE:
            _CHANGE_CACHE[ckey] = fetch_change_events(c, at, account, p["fields"], start, end)
            rows, truncated, nq = _CHANGE_CACHE[ckey]
            print(f"   [change_event] {len(rows)} su kien / {nq} truy van ({start}->{end})")
        rows, truncated, _ = _CHANGE_CACHE[ckey]
        if truncated:
            print(f"!!! CANH BAO: {preset_name} CHUA DU — {len(truncated)} cua so 1 gio van cham "
                  f"tran {CHANGE_LIMIT} dong, phan vuot bi Google cat: {', '.join(truncated)}",
                  file=sys.stderr)
        recs = [build_change_row(x) for x in rows]
        if p.get("resource_types"):
            recs = [r for r in recs if r["change_resource_type"] in p["resource_types"]]
        if not args.by_app:
            recs = keep_change_rows_of_owner(recs, args)
        rng = f"{start}_{end}"
        change_window = (start, end)
    elif kind == "settings":
        recs = fetch_campaign_settings(c, at, account, p["fields"])
        # Ngay chup theo mui gio TAI KHOAN (snapshot_date), khong theo dong ho may chay.
        rng = (recs[0].get("snapshot_date") if recs else "") or datetime.date.today().isoformat()
    elif kind == "config":
        q = f"SELECT {', '.join(p['fields'])} FROM {p['from']}"
        if p.get("where"):
            q += f" WHERE {p['where']}"
        rows = run_query(c, at, account, q)
        if preset_name == "ad_text":
            recs = fixed_columns(ad_text_rows(rows), [])
        elif preset_name == "ad_group_ad_media":
            recs = ad_media_rows(rows)
        else:
            recs = fixed_columns([flatten(r) for r in rows], p["fields"])
        if preset_name == "recommendation":
            for d in recs:
                m = re.search(r"/campaigns/(\d+)", str(d.get("recommendation.campaign") or ""))
                d["campaign.id"] = m.group(1) if m else ""
        # --by-app: ban chup co NGAY trong ten (moi lan chay mot ban = lich su cau hinh); khong --by-app giu
        # ten "snapshot" cu (refresh_data / bao cao doc ho file do). Ngay = ngay theo mui gio TAI KHOAN
        # (customer.time_zone, giong campaign_settings), khong theo dong ho may chay: cong CONV_ACTION_HASH
        # cua autopilot doi ban chup co ngay == as_of (ngay tai khoan).
        # Khong doc duoc mui gio tai khoan -> DUNG (khong ghi file): lui ve ngay may co the dat ten file bang ngay
        # khac ngay tai khoan, va cong CONV_ACTION_HASH se bam nham ban chup.
        rng = "snapshot"
        if args.by_app:
            tz_name = account_time_zone(c, at, account)
            if not tz_name:
                print(f"!!! {preset_name}@{account}: khong doc duoc customer.time_zone — KHONG ghi ban chup co ngay "
                      "(khong lui ve ngay may)", file=sys.stderr)
                raise NoAccountTz(f"{preset_name}@{account}: khong doc duoc customer.time_zone")
            rng = account_today(tz_name).isoformat()
    else:
        if not (args.start and args.end):
            sys.exit("Can --start va --end (YYYY-MM-DD).")
        fields = list(p["fields"])
        # `--by-app` gan theo campaign.id. Vai preset (geo_daily, device_daily) chi chon
        # campaign.name -> khong co khoa de gan, va neu khong them thi MOI dong se roi vao
        # nhom 'chua gan' MA KHONG CO LOI NAO. Them khoa vao dung luot hoi nay.
        if args.by_app and "campaign.id" not in fields:
            fields.insert(1, "campaign.id")
        q = (f"SELECT {', '.join(fields)} FROM {p['from']} "
             f"WHERE segments.date BETWEEN '{args.start}' AND '{args.end}'")
        if preset_name == "geo_daily" and getattr(args, "geo_presence_only", False):
            q += " AND geographic_view.location_type = 'LOCATION_OF_PRESENCE'"
        rows = run_query(c, at, account, q)
        recs = [flatten(r) for r in rows]
        rng = f"{args.start}_{args.end}"

    if args.by_app:
        # Gan theo app_id: BO bo loc theo ten campaign de khong bo sot dong nao,
        # roi tach ket qua ra tung san pham.
        args_noname = argparse.Namespace(**{**vars(args), "project": None,
                                            "country": args.country, "platform": args.platform})
        # conversion_action gan san pham theo app_id cua CHINH action (khong qua campaign) -> khong can luot hoi
        # campaign.app_campaign_setting (mot truy van phi moi tai khoan moi ngay).
        camp_apps = {} if preset_name in APP_MAP_ONLY_PRESETS else fetch_campaign_apps(c, at, account)
        app_map = load_app_map()
        if preset_name == "conversion_action":
            out_recs = annotate_conv_actions_by_app(recs, app_map)
        elif preset_name == "asset_content":
            out_recs = annotate_by_app(asset_content_by_campaign(c, at, account, recs), camp_apps, app_map)
        else:
            out_recs = filter_campaign_records(recs, args_noname, by_app=True)
            out_recs = annotate_by_app(out_recs, camp_apps, app_map)
        if kind == "change":
            # Dong change khong gan duoc qua campaign.id (TAO campaign, asset cap tai khoan co
            # campaign.id "0"): lay app_id trong old/new_resource; khong co -> ve Portfolio
            # other-apps, KHONG vao nha san pham nao (cung luat voi keep_change_rows_of_owner).
            for d in out_recs:
                if not d.get("product"):
                    app_id = change_row_app_id(d)
                    if app_id:
                        d["app_id"], d["product"] = app_id, app_map.get(app_id, "")
        # Cong chong gan-sai-im-lang: neu KHONG dong nao co campaign.id thi viec gan da
        # hong, va ket qua se la "toan bo tien vao app ngoai danh muc" — trong y het mot
        # ket qua that. Dung han, dung ghi file.
        if preset_name != "conversion_action" and out_recs \
                and not any(str(d.get("campaign.id") or "") for d in out_recs):
            sys.exit(f"BLOCKED_BY_APP: preset {preset_name} khong tra campaign.id -> "
                     "khong gan duoc san pham. Them campaign.id vao fields cua preset nay.")
    else:
        out_recs = filter_campaign_records(recs, args)

    if not args.out:
        OUTDIR.mkdir(parents=True, exist_ok=True)
    if args.by_app:
        # --out voi --by-app = THU MUC dich (moi san pham mot file trong do), de keo thu
        # khong dung vao cay Raw Data that.
        out_dir = Path(args.out) if args.out else None
        if out_dir:
            out_dir.mkdir(parents=True, exist_ok=True)
        groups = split_by_product(out_recs)
        written = []
        for code in sorted(groups, key=lambda x: (x == "", x)):
            path = by_app_output_path(code, preset_name, account, rng, mkdir=out_dir is None)
            if out_dir:
                path = out_dir / path.name
            write_csv(path, groups[code])
            written.append((code or "other-apps", len(groups[code]), path))
        for code, n, path in written:
            print(f"   [by-app] {code:<12} {n:>6} dong -> {path.name}")
        out = written[0][2] if written else output_path(args, preset_name, account, rng)
    else:
        out = Path(args.out) if args.out else output_path(args, preset_name, account, rng)
        out.parent.mkdir(parents=True, exist_ok=True)
        write_csv(out, out_recs)

    # So do phu nam canh file da ghi: keo --out ra ngoai thi khong ghi vao so cua cay that.
    if args.out:
        ledger_path = (Path(args.out) if args.by_app else Path(args.out).parent) / "_pull_coverage.json"
    else:
        ledger_path = OUTDIR.parent / "_pull_coverage.json"
    if (kind == "metric" and args.start and args.end
            and not getattr(args, "no_coverage_check", False)):
        # Mac dinh doi chieu CHI; preset khong co chi (conv_action) doi chieu conversions.
        metric = p.get("coverage_metric", "cost")
        mkey = "metrics.costMicros" if metric == "cost" else f"metrics.{metric}"
        try:
            truth = campaign_daily_truth(c, at, account, args, metric=metric)
            notes = []
        except Exception as exc:                                  # noqa: BLE001
            truth, notes = {}, [f"{type(exc).__name__}: {exc}"]
        check_day_coverage(
            channel=f"google_ads:{preset_name}",
            project=PROJECT,
            start=datetime.date.fromisoformat(args.start),
            end=datetime.date.fromisoformat(args.end),
            landed=preset_daily_landed(out_recs, key=mkey),
            truth=truth,
            ledger_path=ledger_path,
            currency="" if metric == "cost" else metric,
            notes=notes,
            truth_source=f"FROM campaign, {mkey} (khong co chieu phu de rot dong)",
        )
    if kind == "change":
        # Cat cut phai de lai DAU VET doc duoc tu dia (cong toan ven doc so, khong doc stderr).
        # Khoa theo tai khoan: tai khoan sau OK khong duoc de mat dau cat cut cua tai khoan truoc.
        ch = f"google_ads:{preset_name}@{account}"
        write_ledger(ledger_path, channel=ch, project=PROJECT, report={
            "channel": ch, "project": PROJECT, "account": account,
            "window": {"start": change_window[0].isoformat(), "end": change_window[1].isoformat()},
            "checked_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "status": "CẮT CỤT" if truncated else "OK", "complete": not truncated,
            "truncated": truncated, "rows": len(out_recs),
            "resource_types": p.get("resource_types") or "ALL",
            "file": out.name,
        })

    date_min, date_max = segment_date_range(out_recs)
    msg = f"OK [{preset_name}]: {len(out_recs)} dong"
    if args.project:
        msg += f" (project={args.project})"
    print(msg + f" -> {out.name}")
    if kind == "metric" and out_recs and "metrics.costMicros" in out_recs[0]:
        tot = sum(float(d.get("metrics.costMicros", 0) or 0) for d in out_recs)
        if date_min and date_max:
            print(f"   {date_min}->{date_max} | cost {tot:,.0f} (tien te cua tai khoan)")

    summary = {"preset": preset_name, "kind": kind,
               "status": "incomplete" if truncated else "ok",
               "rows": len(out_recs), "file": out,
               "date_min": date_min, "date_max": date_max}
    if truncated:
        summary["error"] = f"{len(truncated)} cua so cham tran LIMIT"
        RUN_INCOMPLETE.append(f"{preset_name}@{account}")
    print(summary_line(summary))
    return summary


def product_accounts(args, c) -> list:
    """Tài khoản Google Ads cần kéo cho sản phẩm đang chạy.

    `--account` thắng. Không có thì đọc khai báo của sản phẩm trong config/projects.json
    (`google_ads_accounts`, rồi `google_ads_customer_id`) — sản phẩm chạy ở nhiều tài khoản
    phải kéo ĐỦ từng tài khoản. Trước đây lệnh không `--account` chỉ kéo tài khoản mặc định
    trong credentials: sự cố 25/09/2026, Google Ads của MJ/MTK/MH đứng ở 12/09 trong khi lượt
    refresh báo xong, vì tài khoản mặc định không chạy campaign nào của ba app đó.
    Cleaner (`clean_paid_ads._google_ads_api_files`) đã gộp mỗi tài khoản một file.

    Thứ tự chọn (gộp hai bản vá cùng đụng chỗ này, 29/10/2026):
      1. `--account`;
      2. `google_ads_customer_id` của chính sản phẩm — MỘT tài khoản (MA, AA…);
      3. `google_ads_accounts` — kéo ĐỦ từng tài khoản (nhóm MJ/MH/MTK dùng chung các tài khoản con);
      4. báo lỗi rõ — KHÔNG lùi về `customer_id` trong file chìa khoá: chìa khoá là của cả MCC nên
         `customer_id` ở đó là tài khoản của MỘT sản phẩm cụ thể, lùi về nó thì lượt kéo cho sản phẩm
         khác ghi số của sản phẩm kia vào products/<MÃ>/ mà không ai thấy bằng mắt (sự cố 21/09/2026:
         kéo cho AA ra file mang mã tài khoản của MA, các preset theo ngày ra rỗng, bước gộp
         clean_paid_ads.py chết vì "No columns to parse from file").
    """
    if args.account:
        return [args.account.replace("-", "")]
    from registry import project_field_or_none

    own = project_field_or_none("google_ads_customer_id", PROJECT)
    if own:
        return [str(own).replace("-", "")]
    accts = [str(a).replace("-", "") for a in (project_field_or_none("google_ads_accounts", PROJECT) or [])]
    if accts:
        return accts
    sys.exit(
        f"San pham {PROJECT} chua khai `google_ads_customer_id` (hoac `google_ads_accounts`) "
        f"trong config/projects.json — khai truoc, hoac truyen --account <ID>. "
        f"KHONG lui ve tai khoan mac dinh trong chia khoa vi do la tai khoan cua san pham khac."
    )


def run_all_presets(c, at, account, args):
    if args.out:
        sys.exit("Khong dung --out voi --preset all vi moi preset can ghi file rieng.")
    summaries = []
    for preset_name in ALL_PRESETS:
        try:
            summaries.append(run_preset(c, at, account, args, preset_name))
        except AuthBlocked:
            raise
        except Exception as exc:
            summary = {"preset": preset_name, "kind": PRESETS[preset_name]["kind"],
                       "status": "error", "error": f"{type(exc).__name__}: {exc}"}
            summaries.append(summary)
            print(summary_line(summary))
            continue
    print("SUMMARY [all]:")
    for summary in summaries:
        print("  " + summary_line(summary))
    return summaries


def _selftest():
    """Kiem offline: API Google gia (thay `run_query`), ma san pham gia, ghi vao thu muc tam.
    Exit 0 = dat. Khong goi mang, khong cham cay products/."""
    import tempfile
    global run_query, fetch_campaign_apps, load_app_map, DECLARED_CODES, CHANGE_LIMIT
    fails, n = [], 0

    def check(name, cond, detail=""):
        nonlocal n
        n += 1
        print(f"  [{'OK' if cond else 'FAIL'}] {name}" + (f" — {detail}" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    real_rq, real_apps, real_codes, real_limit = run_query, fetch_campaign_apps, DECLARED_CODES, CHANGE_LIMIT
    real_app_map = load_app_map
    # Mui gio gia chon LUC CHAY sao cho ngay cua no KHAC ngay may (UTC-12 va UTC+14 cach nhau 26 gio -> luon co mot
    # cai khac ngay may): hoan nguyen ve datetime.date.today() la phep thu do ngay, bat ke gio chay.
    off_tz = next(t for t in ("Etc/GMT+12", "Etc/GMT-14") if account_today(t) != datetime.date.today())
    off_day = account_today(off_tz).isoformat()
    try:
        check("mui gio gia cho ngay khac ngay may (phep thu ngay tai khoan phan biet duoc)",
              off_day != datetime.date.today().isoformat(), f"{off_tz} {off_day}")
        # 1. parse_campaign_name: ma da khai co chu so khong bi cat so.
        DECLARED_CODES = {"ZZ", "9Z"}
        country = sorted(COUNTRIES)[0]
        check("ma co chu so giu nguyen", parse_campaign_name(f"{country}_9Z_x")["camp_project"] == "9Z")
        check("ma chu cai van nhu cu", parse_campaign_name(f"{country}_ZZ_x")["camp_project"] == "ZZ")
        check("token chua khai lui ve luat cu (chi chu cai)",
              parse_campaign_name(f"{country}_ZZ2_x")["camp_project"] == "ZZ")
        check("campaign_owner nhan ma co so", campaign_owner(f"Global_9Z_x") == "9Z")

        # 2. build_change_row: tCPA, ngan sach, loai khac.
        ev = lambda t, o, nw: {"campaign": {"id": "1", "name": "c"}, "changeEvent": {  # noqa: E731
            "changeDateTime": "2026-01-01 10:00:00.1", "changeResourceType": t,
            "clientType": "GOOGLE_ADS_WEB_CLIENT", "resourceChangeOperation": "UPDATE",
            "oldResource": o, "newResource": nw}}
        r = build_change_row(ev("CAMPAIGN", {"campaign": {"targetCpa": {"targetCpaMicros": "1500000000"}}},
                                {"campaign": {"targetCpa": {"targetCpaMicros": "1800000000"}}}))
        check("tCPA cu/moi doi tu micros", (r["old_tcpa"], r["new_tcpa"]) == (1500.0, 1800.0), str(r))
        check("old_resource la phan ruot (luoc do cu)", r["old_resource"].startswith('{"targetCpa"'))
        r = build_change_row(ev("CAMPAIGN_BUDGET", {"campaignBudget": {"amountMicros": "200000000000"}},
                                {"campaignBudget": {"amountMicros": "400000000000"}}))
        check("ngan sach cu/moi tu CAMPAIGN_BUDGET", (r["old_budget"], r["new_budget"]) == (200000.0, 400000.0))
        check("dong ngan sach khong co tCPA", r["old_tcpa"] == r["new_tcpa"] == "")
        r = build_change_row(ev("AD_GROUP", {"adGroup": {"status": "ENABLED"}}, {"adGroup": {"status": "PAUSED"}}))
        check("loai AD_GROUP giu client_type + campaign.id",
              r["client_type"] == "GOOGLE_ADS_WEB_CLIENT" and r["campaign.id"] == "1" and r["old_budget"] == "")

        # 3. fetch_change_events: chia doi cua so khi cham LIMIT, khong ho/chong lan.
        windows = []

        def fake_rq_split(c, at, account, q):
            lo = datetime.datetime.fromisoformat(re.search(r">= '([^']+)'", q).group(1))
            hi = datetime.datetime.fromisoformat(re.search(r"< '([^']+)'", q).group(1))
            windows.append((lo, hi))
            k = CHANGE_LIMIT if hi - lo > datetime.timedelta(hours=6) else 2
            return [{"changeEvent": {"changeDateTime": f"{lo} x{i}"}} for i in range(k)]
        run_query = fake_rq_split
        d0 = datetime.date(2026, 1, 1)
        rows, trunc, nq = fetch_change_events(None, None, "0", ["change_event.change_date_time"], d0, d0)
        leaves = sorted(w for w in windows if w[1] - w[0] <= datetime.timedelta(hours=6))
        contiguous = all(a[1] == b[0] for a, b in zip(leaves, leaves[1:]))
        check("cham LIMIT -> chia doi, khong cat cut", not trunc and nq > 1, f"nq={nq} trunc={trunc}")
        check("cua so la phu kin 1 ngay, khong ho/chong",
              contiguous and leaves[0][0] == datetime.datetime(2026, 1, 1)
              and leaves[-1][1] == datetime.datetime(2026, 1, 2))
        check("dong cua cua so la khong bi giu", len(rows) == 2 * len(leaves))
        check("sap xep moi nhat truoc", rows == sorted(rows, key=lambda x: x["changeEvent"]["changeDateTime"], reverse=True))
        run_query = lambda c, at, a, q: [{"changeEvent": {"changeDateTime": "t"}}] * CHANGE_LIMIT  # noqa: E731
        rows, trunc, nq = fetch_change_events(None, None, "0", ["change_event.change_date_time"], d0, d0)
        spans = [tuple(datetime.datetime.fromisoformat(x) for x in w.split("..")) for w in trunc]
        check("cua so <=1 gio van cham tran -> bao truncated, phu kin ngay",
              trunc and all(b - a <= CHANGE_MIN_WINDOW for a, b in spans)
              and sum(((b - a) for a, b in spans), datetime.timedelta()) == datetime.timedelta(days=1),
              f"{len(trunc)} cua so")

        # 4. fetch_campaign_settings: gop tieu chi, nhan, conversion action; cot co dinh.
        geo_id = next(iter(GEO_ID_TO_ISO))

        def fake_rq_settings(c, at, account, q):
            if "FROM campaign_criterion" in q:
                return [
                    {"campaign": {"id": "11"}, "campaignCriterion": {"type": "LOCATION", "negative": False,
                                                                   "location": {"geoTargetConstant": f"geoTargetConstants/{geo_id}"}}},
                    {"campaign": {"id": "11"}, "campaignCriterion": {"type": "LOCATION", "negative": False,
                                                                   "location": {"geoTargetConstant": "geoTargetConstants/99999999"}}},
                    {"campaign": {"id": "11"}, "campaignCriterion": {"type": "LOCATION", "negative": True,
                                                                   "location": {"geoTargetConstant": "geoTargetConstants/99"}}},
                    {"campaign": {"id": "11"}, "campaignCriterion": {"type": "LANGUAGE", "negative": False,
                                                                   "language": {"languageConstant": "languageConstants/1000"}}}]
            if "FROM campaign_label" in q:
                return [{"campaign": {"id": "11"}, "label": {"name": "hold"}}]
            if "FROM conversion_action" in q:
                return [{"conversionAction": {"resourceName": "ca/1", "name": "first_open", "category": "DOWNLOAD"}}]
            return [{"campaign": {"id": "11", "name": "c11", "status": "ENABLED",
                                  "targetCpa": {"targetCpaMicros": "2400000000"},
                                  "primaryStatusReasons": ["A", "B"],
                                  "selectiveOptimization": {"conversionActions": ["ca/1"]}},
                     "campaignBudget": {"amountMicros": "400000000000", "explicitlyShared": False},
                     "customer": {"currencyCode": "XXX", "timeZone": off_tz}},
                    {"campaign": {"id": "12", "name": "c12", "status": "PAUSED"}}]
        run_query = fake_rq_settings
        st = fetch_campaign_settings(None, None, "0", PRESETS["campaign_settings"]["fields"])
        a, b = st
        check("tCPA + ngan sach doi tu micros", (a["campaign.targetCpa.targetCpaMicros"], a["campaignBudget.amountMicros"]) == (2400.0, 400000.0))
        check("danh sach noi bang |", a["campaign.primaryStatusReasons"] == "A|B")
        check("geo/ngon ngu/nhan/conv gop thanh cot",
              a["geo_targets"] == f"{geo_id}|99999999" and a["geo_countries"] == GEO_ID_TO_ISO[geo_id]
              and a["geo_targets_non_country"] == "99999999"
              and a["geo_targets_negative"] == "99" and a["languages"] == "1000"
              and a["label_names"] == "hold" and a["conversion_action_names"] == "first_open"
              and a["conversion_action_categories"] == "DOWNLOAD", str(a))
        check("cot co dinh ca khi API bo truong rong", list(a) == list(b) and "campaign.labels" in b)
        check("snapshot_date theo mui gio tai khoan (khac ngay may)",
              a["snapshot_date"] == b["snapshot_date"] == off_day
              and off_day != datetime.date.today().isoformat(), f"{a['snapshot_date']} {off_day}")
        check("bang nguoc vung chi chua ma ISO cua bang Google (khong bi danh)",
              set(GEO_ID_TO_ISO.values()) <= set(_load_geo_table()[1]))

        # 5. Preset: geo co location_type; conv_action khong co chi phi va khong doi chieu chi.
        check("geo_daily chon location_type", "geographic_view.location_type" in PRESETS["geo_daily"]["fields"])
        cad = PRESETS["campaign_conv_action_daily"]
        check("conv_action_daily khong chon chi phi, doi chieu theo conversions",
              not any("cost" in f for f in cad["fields"]) and cad.get("coverage_metric") == "conversions")
        check("preset autopilot KHONG nam trong --preset all (refresh_data), change_history van co",
              not set(AUTOPILOT_PRESETS) & set(ALL_PRESETS) and "change_history" in ALL_PRESETS
              and all(x in PRESETS for x in AUTOPILOT_PRESETS))
        check("change_history chi CAMPAIGN, change_events moi loai, cung truong",
              PRESETS["change_history"].get("resource_types") == ["CAMPAIGN"]
              and not PRESETS["change_events"].get("resource_types")
              and PRESETS["change_history"]["fields"] == PRESETS["change_events"]["fields"])

        # 6. run_preset end-to-end: --by-app + --out thu muc; change_history cut -> incomplete.
        with tempfile.TemporaryDirectory() as td:
            fetch_campaign_apps = lambda c, at, account: {"11": ("app.zz", "STORE")}  # noqa: E731
            run_query = fake_rq_settings
            base = dict(product=None, preset="campaign_settings", account=None, start=None, end=None,
                        project=None, country=None, platform=None, by_app=True, out=str(Path(td) / "o"),
                        no_coverage_check=False, geo_presence_only=False, direct=False)
            summ = run_preset(None, None, "0", argparse.Namespace(**base), "campaign_settings")
            files = sorted(x.name for x in (Path(td) / "o").iterdir())
            check("--by-app --out ghi vao thu muc tam", summ["status"] == "ok" and files
                  and all(f.startswith("google_ads_campaign_settings_0_") for f in files), str(files))
            CHANGE_LIMIT = 3
            run_query = lambda c, at, a, q: [{"changeEvent": {"changeDateTime": "t"}, "campaign": {"id": "11", "name": "c"}}] * CHANGE_LIMIT  # noqa: E731
            del RUN_INCOMPLETE[:]
            _CHANGE_CACHE.clear()
            args = argparse.Namespace(**{**base, "preset": "change_history", "by_app": False,
                                         "out": str(Path(td) / "ch.csv"),
                                         "start": datetime.date.today().isoformat(),
                                         "end": datetime.date.today().isoformat()})
            summ = run_preset(None, None, "0", args, "change_history")
            check("cham LIMIT -> status incomplete + danh dau luot chay",
                  summ["status"] == "incomplete" and RUN_INCOMPLETE == ["change_history@0"])
            led = json.loads((Path(td) / "_pull_coverage.json").read_text(encoding="utf-8"))
            ent = led.get(PROJECT, {}).get("google_ads:change_history@0", {})
            check("cat cut ghi complete=false + cua so vao so do phu",
                  ent.get("complete") is False and bool(ent.get("truncated")), str(ent)[:200])
            del RUN_INCOMPLETE[:]
            CHANGE_LIMIT = real_limit
            _CHANGE_CACHE.clear()

            # 6b. change_history (CAMPAIGN) + change_events (moi loai) dung chung 1 luot hoi;
            # dong vo chu (asset campaign.id 0) khong vao nha san pham nao.
            def cev(t, camp, new=None):
                return {"campaign": camp, "changeEvent": {
                    "changeDateTime": "2026-01-01 10:00:00", "changeResourceType": t,
                    "clientType": "GOOGLE_ADS_WEB_CLIENT", "oldResource": {}, "newResource": new or {}}}
            evs = [cev("CAMPAIGN", {"id": "11", "name": "c"}),
                   cev("AD_GROUP", {"id": "11", "name": "c"}),
                   cev("CAMPAIGN_BUDGET", {"id": "11", "name": "c"},
                       {"campaignBudget": {"amountMicros": "5000000"}}),
                   cev("ASSET", {"id": "0"}),
                   cev("CAMPAIGN", {}, {"campaign": {"appCampaignSetting": {"appId": "app.zz"}}})]
            nq = []

            def fake_rq_change(c, at, a, q):
                if "FROM change_event" in q:
                    nq.append(q)
                    return list(evs)
                return []
            run_query = fake_rq_change
            load_app_map = lambda: {"app.zz": PROJECT}  # noqa: E731
            cargs = {**base, "by_app": False, "start": datetime.date.today().isoformat(),
                     "end": datetime.date.today().isoformat()}
            run_preset(None, None, "0", argparse.Namespace(**{**cargs, "out": str(Path(td) / "h.csv")}),
                       "change_history")
            run_preset(None, None, "0", argparse.Namespace(**{**cargs, "out": str(Path(td) / "e.csv")}),
                       "change_events")
            with open(Path(td) / "h.csv", encoding="utf-8-sig") as fh:
                h = list(csv.DictReader(fh))
            with open(Path(td) / "e.csv", encoding="utf-8-sig") as fh:
                e = list(csv.DictReader(fh))
            check("hai preset change dung chung MOT truy van", len(nq) == 1, str(len(nq)))
            check("change_history chi dong CAMPAIGN (ho file cu cho ua_weekly)",
                  len(h) == 2 and {r["change_resource_type"] for r in h} == {"CAMPAIGN"}, str(len(h)))
            check("change_events moi loai, bo asset vo chu, giu dong TAO co app_id cua san pham",
                  sorted(r["change_resource_type"] for r in e) == ["AD_GROUP", "CAMPAIGN", "CAMPAIGN", "CAMPAIGN_BUDGET"]
                  and any(r["new_budget"] == "5.0" for r in e), str([r["change_resource_type"] for r in e]))
            run_preset(None, None, "0", argparse.Namespace(**{**cargs, "by_app": True, "out": str(Path(td) / "b")}),
                       "change_events")
            got = {}
            for f in (Path(td) / "b").glob("*.csv"):
                with open(f, encoding="utf-8-sig") as fh:
                    got[f.name.rsplit("_", 3)[1]] = [r["change_resource_type"] for r in csv.DictReader(fh)]
            check("--by-app: dong TAO theo app_id ve san pham, asset vo chu ve other-apps",
                  sorted(got.get(PROJECT, [])) == ["AD_GROUP", "CAMPAIGN", "CAMPAIGN", "CAMPAIGN_BUDGET"]
                  and got.get("other-apps") == ["ASSET"], str(got))

            # 6c. conv_action_daily doi chieu theo conversions: khop -> OK, hut -> THIEU.
            def fake_rq_conv(parts):
                def f(c, at, a, q):
                    if "conversion_action" in q:
                        return [{"segments": {"date": "2026-01-01"}, "campaign": {"id": "11", "name": "c"},
                                 "metrics": {"conversions": v}} for v in parts]
                    return [{"segments": {"date": "2026-01-01"}, "campaign": {"id": "11", "name": "c"},
                             "metrics": {"conversions": 10}}]
                return f
            vargs = argparse.Namespace(**{**base, "by_app": False, "start": "2026-01-01", "end": "2026-01-01",
                                          "out": str(Path(td) / "v" / "conv.csv")})
            status = []
            for parts in ([6, 4], [6]):
                run_query = fake_rq_conv(parts)
                run_preset(None, None, "0", vargs, "campaign_conv_action_daily")
                led = json.loads((Path(td) / "v" / "_pull_coverage.json").read_text(encoding="utf-8"))
                status.append(led[PROJECT]["google_ads:campaign_conv_action_daily"]["status"])
            check("conv_action_daily: tong action = conversions campaign -> OK; hut -> THIEU",
                  status[0] == "OK" and status[1] != "OK", str(status))

            # 6d. Preset cau hinh cap tai khoan voi --by-app (autopilot U1/U2).
            def fake_rq_cfg(c, at, a, q):
                if q.strip().endswith("FROM customer"):
                    return [{"customer": {"timeZone": off_tz}}]
                if "FROM conversion_action" in q:
                    return [{"conversionAction": {"id": "1", "category": "DOWNLOAD", "appId": "app.zz",
                                                  "includeInConversionsMetric": True}},
                            {"conversionAction": {"id": "2", "category": "DEFAULT", "appId": "app.other"}},
                            {"conversionAction": {"id": "3", "category": "PAGE_VIEW"}}]
                if "FROM ad_group_ad_asset_view" in q:
                    return [{"campaign": {"id": "11"}, "asset": {"id": "71"}, "adGroupAd": {"ad": {"id": "81"}},
                             "adGroupAdAssetView": {"fieldType": "HEADLINE", "enabled": True,
                                                    "policySummary": {"approvalStatus": "DISAPPROVED"}}},
                            {"campaign": {"id": "11"}, "asset": {"id": "71"}, "adGroupAd": {"ad": {"id": "82"}},
                             "adGroupAdAssetView": {"fieldType": "HEADLINE", "enabled": True}}]
                if "app_ad.images" in q:
                    return [{"campaign": {"id": "11"}, "adGroup": {"id": "61"},
                             "adGroupAd": {"status": "ENABLED", "adStrength": "GOOD",
                                           "policySummary": {"approvalStatus": "APPROVED"},
                                           "ad": {"id": "81", "appAd": {
                                               "images": [{"asset": "customers/0/assets/91"},
                                                          {"asset": "customers/0/assets/92"}],
                                               "youtubeVideos": [{"asset": "customers/0/assets/93"}],
                                               "headlines": [{"text": "h | one"}], "descriptions": []}}}}]
                if "FROM ad_group WHERE" in q:
                    return [{"campaign": {"id": "11", "name": "c", "status": "ENABLED"},
                             "adGroup": {"id": "61", "name": "kc_en_ap1a2b3c4d", "status": "PAUSED",
                                         "type": "APP"}}]
                if "app_ad.headlines" in q:
                    return [{"campaign": {"id": "11"}, "adGroup": {"id": "61"},
                             "adGroupAd": {"status": "ENABLED", "policySummary": {"approvalStatus": "APPROVED"},
                                           "ad": {"id": "81", "appAd": {
                                               "headlines": [{"text": "h one", "assetPerformanceLabel": "LOW",
                                                              "policySummaryInfo": {"approvalStatus": "APPROVED"}},
                                                             {"text": "h two"}],
                                               "descriptions": [{"text": "d one", "policySummaryInfo":
                                                                 {"approvalStatus": "DISAPPROVED"}}]}}}}]
                if "FROM asset" in q:
                    return [{"asset": {"id": "71", "type": "TEXT", "textAsset": {"text": "xin chao"}}},
                            {"asset": {"id": "72", "type": "TEXT"}}]
                if "FROM recommendation" in q:
                    return [{"recommendation": {"resourceName": "r/1", "type": "TARGET_CPA_OPT_IN",
                                                "campaign": "customers/0/campaigns/11"}}]
                if "FROM ad_group_ad" in q:
                    return [{"campaign": {"id": "11", "name": "c"}, "adGroupAd": {"adStrength": "GOOD"}}]
                return []
            run_query = fake_rq_cfg
            apps_calls = []

            def counting_apps(c, at, account):
                apps_calls.append(account)
                return {"11": ("app.zz", "STORE")}
            fetch_campaign_apps = counting_apps
            load_app_map = lambda: {"app.zz": PROJECT}  # noqa: E731
            cfg_args = {**base, "by_app": True, "out": str(Path(td) / "cfg")}
            _ACCOUNT_TZ.clear()
            got = {}
            apps_by_preset = {}
            for pre in ("conversion_action", "asset_content", "ad_strength", "recommendation", "ad_text",
                        "ad_groups", "ad_group_ad_media"):
                n0 = len(apps_calls)
                run_preset(None, None, "0", argparse.Namespace(**{**cfg_args, "preset": pre}), pre)
                apps_by_preset[pre] = len(apps_calls) - n0
            check("conversion_action --by-app: KHONG hoi map campaign -> app (chi can app_id cua action)",
                  apps_by_preset["conversion_action"] == 0
                  and all(apps_by_preset[p] == 1 for p in ("asset_content", "ad_strength", "recommendation",
                                                           "ad_text")),
                  str(apps_by_preset))
            today = off_day                  # ngay tai khoan (mui gio gia), khong phai ngay may
            for f in sorted((Path(td) / "cfg").glob("*.csv")):
                with open(f, encoding="utf-8-sig") as fh:
                    got[f.name] = list(csv.DictReader(fh))
            ca_own = got.get(f"google_ads_conversion_action_0_{PROJECT}_{today}.csv") or []
            ca_oth = got.get(f"google_ads_conversion_action_0_other-apps_{today}.csv") or []
            check("conversion_action --by-app: tach theo app_id cua action, ten file mang ngay",
                  [r["conversionAction.id"] for r in ca_own] == ["1"]
                  and sorted(r["conversionAction.id"] for r in ca_oth) == ["2", "3"], str(list(got)))
            check("conversion_action: cot co dinh (false/rong van co cot)",
                  ca_own and "conversionAction.primaryForGoal" in ca_own[0]
                  and "conversionAction.viewThroughLookbackWindowDays" in ca_own[0])
            ac = got.get(f"google_ads_asset_content_0_{PROJECT}_{today}.csv") or []
            check("asset_content --by-app: theo campaign dang dung asset + trang thai duyet, khong lap",
                  len(ac) == 1 and ac[0]["campaign.id"] == "11" and ac[0]["approval_status"] == "DISAPPROVED"
                  and ac[0]["asset.textAsset.text"] == "xin chao" and ac[0]["field_type"] == "HEADLINE", str(ac))
            rc = got.get(f"google_ads_recommendation_0_{PROJECT}_{today}.csv") or []
            check("recommendation: campaign.id tach tu recommendation.campaign",
                  len(rc) == 1 and rc[0]["campaign.id"] == "11", str(rc))
            ads = got.get(f"google_ads_ad_strength_0_{PROJECT}_{today}.csv") or []
            check("ad_strength --by-app ve san pham", len(ads) == 1 and ads[0]["adGroupAd.adStrength"] == "GOOD")
            at_rows = got.get(f"google_ads_ad_text_0_{PROJECT}_{today}.csv") or []
            check("ad_text --by-app: moi dong chu cua AppAd mot ban ghi (ad id, loai, vi tri, chu, trang thai duyet, nhan)",
                  [(r["ad.id"], r["field_type"], r["position"], r["text"], r["approval_status"],
                    r["performance_label"]) for r in at_rows]
                  == [("81", "HEADLINE", "0", "h one", "APPROVED", "LOW"), ("81", "HEADLINE", "1", "h two", "", ""),
                      ("81", "DESCRIPTION", "0", "d one", "DISAPPROVED", "")] and at_rows[0]["campaign.id"] == "11",
                  str(at_rows))
            check("asset_content: ad_ids gom moi ad dung asset (ASSET_LINK_QUERY chon ad_group_ad.ad.id)",
                  ac and ac[0].get("ad_ids") == "81|82" and "ad_group_ad.ad.id" in ASSET_LINK_QUERY, str(ac))
            check("ad_text la preset autopilot, ngoai --preset all",
                  "ad_text" in AUTOPILOT_PRESETS and "ad_text" not in ALL_PRESETS)
            ag_rows = got.get(f"google_ads_ad_groups_0_{PROJECT}_{today}.csv") or []
            check("ad_groups --by-app: cay ad group (id, ten, trang thai, loai, camp) ve san pham (SPEC v3 §A.5.3-h)",
                  [(r.get("campaign.id"), r.get("adGroup.id"), r.get("adGroup.name"), r.get("adGroup.status"),
                    r.get("adGroup.type"), r.get("app_id")) for r in ag_rows]
                  == [("11", "61", "kc_en_ap1a2b3c4d", "PAUSED", "APP", "app.zz")], str(ag_rows))
            md_rows = got.get(f"google_ads_ad_group_ad_media_0_{PROJECT}_{today}.csv") or []
            check("ad_group_ad_media --by-app: moi ad MOT dong, anh/video theo resource name, chu la JSON nguyen van",
                  len(md_rows) == 1 and md_rows[0]["images"] == "customers/0/assets/91|customers/0/assets/92"
                  and md_rows[0]["youtube_videos"] == "customers/0/assets/93"
                  and json.loads(md_rows[0]["headlines_json"]) == ["h | one"]
                  and json.loads(md_rows[0]["descriptions_json"]) == []
                  and md_rows[0]["ad.ad_strength"] == "GOOD" and md_rows[0]["ad.status"] == "ENABLED"
                  and list(md_rows[0])[:len(AD_MEDIA_COLUMNS)] == AD_MEDIA_COLUMNS, str(md_rows))
            check("ad_groups + ad_group_ad_media la preset autopilot, ngoai --preset all, khong keo REMOVED",
                  {"ad_groups", "ad_group_ad_media"} <= set(AUTOPILOT_PRESETS)
                  and not {"ad_groups", "ad_group_ad_media"} & set(ALL_PRESETS)
                  and all("!= 'REMOVED'" in PRESETS[p]["where"] for p in ("ad_groups", "ad_group_ad_media")))
            check("ad_strength keo them trang thai ad group", "ad_group.status" in PRESETS["ad_strength"]["fields"])
            check("ad_strength + recommendation ngoai --preset all",
                  {"ad_strength", "recommendation"} <= set(AUTOPILOT_PRESETS)
                  and not {"ad_strength", "recommendation"} & set(ALL_PRESETS))
            # Ban chup cau hinh co ngay: ten file theo NGAY TAI KHOAN (customer.time_zone), khong theo may chay.
            tz_q = []

            def fake_rq_cfg_tz(c, at, a, q):
                if q.strip().endswith("FROM customer"):
                    tz_q.append(a)
                    return [{"customer": {"timeZone": off_tz}}]
                return fake_rq_cfg(c, at, a, q)
            run_query = fake_rq_cfg_tz
            _ACCOUNT_TZ.clear()
            tz_out = Path(td) / "cfg_tz"
            for pre in ("conversion_action", "ad_strength"):
                run_preset(None, None, "0", argparse.Namespace(**{**cfg_args, "preset": pre, "out": str(tz_out)}), pre)
            acct_day = off_day
            names = sorted(f.name for f in tz_out.glob("*.csv"))
            check("ban chup cau hinh --by-app: ngay trong ten = ngay tai khoan (customer.time_zone)",
                  f"google_ads_conversion_action_0_{PROJECT}_{acct_day}.csv" in names
                  and f"google_ads_ad_strength_0_{PROJECT}_{acct_day}.csv" in names, f"{acct_day} {names}")
            check("mui gio tai khoan hoi MOT lan moi tai khoan (nho trong lan chay)", tz_q == ["0"], str(tz_q))
            # Khong doc duoc mui gio tai khoan -> tu choi, KHONG ghi file mang ngay may (khong lui im lang).
            _ACCOUNT_TZ.clear()
            run_query = lambda c, at, a, q: ([] if q.strip().endswith("FROM customer")  # noqa: E731
                                             else fake_rq_cfg(c, at, a, q))
            notz_out = Path(td) / "cfg_notz"
            refused = False
            try:
                run_preset(None, None, "0", argparse.Namespace(**{**cfg_args, "preset": "conversion_action",
                                                                  "out": str(notz_out)}), "conversion_action")
            except NoAccountTz:
                refused = True
            check("ban chup cau hinh --by-app: khong doc duoc customer.time_zone -> tu choi, khong ghi file",
                  refused and not list(notz_out.glob("*.csv")), str(list(notz_out.glob("*.csv"))))
            _ACCOUNT_TZ.clear()

        # 6e. --token-check: OK / AUTH (invalid_grant, 401) / ERROR.
        real_at = access_token
        try:
            globals()["access_token"] = lambda c: "tok"
            run_query = lambda c, at, a, q: [{"customer": {"currencyCode": "XXX"}}]  # noqa: E731
            r = token_check({"refresh_token": "x"}, ["1", "2"])
            check("token-check OK + doc tien te", token_check_exit(r) == 0 and r[0]["currency"] == "XXX", str(r))

            def rq_auth(c, at, a, q):
                if a == "2":
                    raise AuthBlocked("HTTP 401: UNAUTHENTICATED")
                return [{"customer": {"currencyCode": "XXX"}}]
            run_query = rq_auth
            r = token_check({"refresh_token": "x"}, ["1", "2"])
            check("token-check: 401 o mot tai khoan -> AUTH, exit 3",
                  [x["status"] for x in r] == ["OK", "AUTH"] and token_check_exit(r) == 3, str(r))

            def at_bad(c):
                raise AuthBlocked('HTTP 400: {"error": "invalid_grant"}')
            globals()["access_token"] = at_bad
            r = token_check({"refresh_token": "x"}, ["1"])
            check("token-check: invalid_grant -> AUTH moi tai khoan", r[0]["status"] == "AUTH"
                  and token_check_exit(r) == 3)
            r = token_check({}, ["1"])
            check("token-check: thieu refresh_token -> AUTH", r[0]["status"] == "AUTH")
            globals()["access_token"] = lambda c: "tok"

            def rq_boom(c, at, a, q):
                raise RuntimeError("mang hong")
            run_query = rq_boom
            r = token_check({"refresh_token": "x"}, ["1"])
            check("token-check: loi mang -> ERROR, exit 4", r[0]["status"] == "ERROR" and token_check_exit(r) == 4)
        finally:
            globals()["access_token"] = real_at

        # 7. Product-agnostic: ma nguon khong chua ID tai khoan / app_id cua san pham da khai.
        src = Path(__file__).read_text(encoding="utf-8")
        cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
        ids = set()
        for meta in (cfg.get("projects") or cfg).values():
            if isinstance(meta, dict):
                for k in ("google_ads_customer_id", "play_package", "asc_app_id", "asa_adam_id"):
                    if meta.get(k):
                        ids.add(str(meta[k]))
                ids.update(str(x) for x in (meta.get("google_ads_accounts") or []))
        hits = sorted(i for i in ids if len(i) >= 6 and i in src)
        check("khong go cung ID tai khoan/app", not hits, ", ".join(hits))
    finally:
        run_query, fetch_campaign_apps, DECLARED_CODES, CHANGE_LIMIT = real_rq, real_apps, real_codes, real_limit
        load_app_map = real_app_map
        _CHANGE_CACHE.clear()

    print(f"selftest google_ads_pull: {n - len(fails)}/{n} dat" + (f" — FAIL: {fails}" if fails else ""))
    return 1 if fails else 0


def main():
    if "--selftest" in sys.argv:
        sys.exit(_selftest())
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", "-P",
                    help="Ma san pham (mac dinh: san pham dang focus; xem config/projects.json). Tuong duong "
                         "bien moi truong PROJECT_CODE. KHAC --project: --project chi loc theo TEN campaign.")
    ap.add_argument("--preset", default="campaign_daily", choices=list(PRESETS) + ["all"])
    ap.add_argument("--all-presets", action="store_true")
    ap.add_argument("--account")
    ap.add_argument("--start"); ap.add_argument("--end")
    ap.add_argument("--project"); ap.add_argument("--country"); ap.add_argument("--platform")
    ap.add_argument("--geo")
    ap.add_argument("--lang")
    ap.add_argument("--seeds")
    ap.add_argument("--seeds-file")
    ap.add_argument("--monthly", action="store_true")
    ap.add_argument("--list-accounts", action="store_true")
    ap.add_argument("--direct", action="store_true",
                    help="Dang nhap TRUC TIEP vao tai khoan dang keo (tai khoan doc lap, khong qua MCC) "
                         "cho rieng luot chay nay. San pham khai `google_ads_direct_access: true` "
                         "trong config/projects.json thi tu bat, khong can co nay.")
    ap.add_argument("--no-coverage-check", action="store_true",
                    help="Bo buoc doi chieu do phu theo ngay (mac dinh LUON chay).")
    ap.add_argument("--allow-incomplete", action="store_true",
                    help="change_history/change_events cham tran LIMIT van exit 0 (van in canh bao "
                         "va ghi complete=false vao so _pull_coverage.json).")
    ap.add_argument("--geo-presence-only", action="store_true",
                    help="geo_daily: chi giu LOCATION_OF_PRESENCE (mac dinh giu ca AREA_OF_INTEREST "
                         "— hai loai khong dem trung, bo di la hut chi).")
    ap.add_argument("--by-app", action="store_true",
                    help="Gan campaign -> san pham bang app_id trong cau hinh campaign App "
                         "(khop play_package / asc_app_id), KHONG theo ten campaign. "
                         "Ghi MOI SAN PHAM MOT FILE vao products/<MA>/Raw Data/...; "
                         "app ngoai danh muc vao Portfolio/Raw Data/...")
    ap.add_argument("--out")
    ap.add_argument("--token-check", action="store_true",
                    help="Chi kiem chia doc: 1 truy van re (customer.currency_code) moi tai khoan cua san pham; in "
                         "dong TOKEN_CHECK {json}; exit 0 OK / 3 token hong (invalid_grant, 401, 403) / 4 loi khac. "
                         "Khong ghi file nao.")
    ap.add_argument("--selftest", action="store_true",
                    help="Kiem offline (API gia, thu muc tam), khong goi mang.")
    args = ap.parse_args()

    if args.all_presets:
        args.preset = "all"

    if args.token_check:
        c = load_creds()
        accts = product_accounts(args, c)
        res = (token_check(c, accts) if c.get("developer_token") else
               [{"account": a, "status": "AUTH", "currency": "", "why": "chua co developer_token"} for a in accts])
        for r in res:
            print("TOKEN_CHECK " + json.dumps(r, ensure_ascii=False))
        sys.exit(token_check_exit(res))

    try:
        c = load_creds()
        if not c.get("refresh_token"):
            sys.exit("Chua co refresh_token — chay scripts/google_ads_oauth.py truoc.")
        if not c.get("developer_token"):
            sys.exit("Chua co developer_token — nhan noi bo roi chay: python scripts/google_ads_oauth.py --developer-token <token>")
        at = access_token(c)
        if args.list_accounts:
            list_accounts(c, at)
            return

        errors = []
        for account in product_accounts(args, c):
            if args.direct:
                RUN_DIRECT_ACCOUNTS.add(account)
            if args.preset == "all":
                errors += [f"{s['preset']}@{account}" for s in run_all_presets(c, at, account, args)
                           if s.get("status") == "error"]
            else:
                try:
                    run_preset(c, at, account, args, args.preset)
                except NoAccountTz as exc:      # tai khoan khac van keo tiep, cuoi lenh van thoat ma loi
                    errors.append(f"NO_ACCOUNT_TZ {exc}")
        if RUN_INCOMPLETE and not args.allow_incomplete:
            sys.exit(f"INCOMPLETE_GADS: {', '.join(RUN_INCOMPLETE)} bi cat cut (cham LIMIT) — "
                     "du lieu thieu, khong dung cho cong toan ven.")
        if errors:
            # `--preset all` chay tiep khi mot preset loi, nhung KHONG duoc bao xanh.
            sys.exit(f"PRESET_ERROR_GADS: {', '.join(errors)} loi — xem dong SUMMARY phia tren.")
        return
    except AuthBlocked as exc:
        sys.exit(f"BLOCKED_GADS: {exc}")

if __name__ == "__main__":
    main()
