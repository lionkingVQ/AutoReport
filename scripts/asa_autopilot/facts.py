"""facts — dựng model.Facts từ CSV đã có trên đĩa (CSV-first, KHÔNG gọi API).

Nguồn (đường dẫn qua paths.py, tên file theo mã sản phẩm):
  Cleaned/asa_campaign_daily_usd_<MÃ>_*.csv · asa_adgroup_daily_usd_<MÃ>_*.csv · asa_api_keywords_<MÃ>_*.csv
     (asa_pull.py; nhiều file chồng ngày → khử trùng (ngày, id), file có ngày cuối muộn hơn thắng)
  ASA/asa_settings_<MÃ>_<ngày>.csv (asa_settings_snapshot.py) — thiếu thì dựng tạm từ Portfolio asa_pf_bids_*
  ASA/asa_change_history_<adAccountId>_<MÃ>_*.csv (asa_change_history_pull.py) + Portfolio
     asa_change_history_coverage.json (sổ độ phủ — cổng change_history, xem change_history_coverage)
  Portfolio asa_pf_searchterms_* · asa_pf_sov_* · asa_pf_bids_* (asa_portfolio_pull.py; chỉ file có mã trong tên)
  <prefix>busMetrics_<MKT>_iOS_Q*_<năm>.csv (cột `User Ads`)
  <prefix>productPerf_daily_<năm>.csv (iOS) — CHỈ job chất lượng tuần đọc (load_perf); lượt hằng ngày không đọc
  _pull_coverage.json (mục asa)

LỌC CHẶT adamId: campaign daily theo cột adamId; mọi bảng khác theo tập campaignId của adamId sản phẩm.
Campaign từng xuất hiện với adamId khác → loại hẳn + cổng toàn vẹn "adam" trượt. Không một dòng app khác lọt vào.

LOẠI CAMP (ô = thị trường × loại; _classify_camps): khai báo control.campaigns[] (SPEC v3 §C.3) → control.campaign_types
(người sửa theo id) → camp máy tạo (STRUCT_CREATED trên sổ) → tên (nhãn loai_campaign / taxonomy
config/paid_ads_engines.json / cột ctype snapshot) → suy từ CẤU TRÚC snapshot có ngày (infer_ctype_structural) → UNKNOWN
(máy không đụng). control.type_inference = declared_only bỏ hai bậc đoán (tên, cấu trúc). Nguồn từng camp ghi ở
Facts.ctype_source = {campaign_id: {name, ctype, source, detail, …}} (CtypeSource; reconcile.funnel_check đọc lại để
phía funnel cùng ô) và EntityState.ctype_source; Facts.campaign_ctype = loại đã phân giải."""
from __future__ import annotations

import json
import math
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

WINDOW_DAYS = 60
# budget BUD-1: chuỗi DÀI riêng cho cổng tiền lệ CPI biên (lõi: cửa sổ 365 ngày + 14 ngày trước lần đổi + 1, cộng
# dư độ trễ dữ liệu) — chỉ cấp camp, chỉ (chi, install); lịch sử đổi ngân sách cấp camp cùng độ dài.
PRECEDENT_LOOKBACK_DAYS = 365 + 14 + 1 + 7
# Định nghĩa install engine đọc được ở MỌI cấp (camp / ad group / keyword / search term). Cột khác (tapInstalls,
# tapNewDownloads…) mới có ở file camp/ad group gần đây — thêm vào đây chỉ khi facts đọc đúng cột đó ở mọi cấp.
SUPPORTED_INSTALL_METRICS = ("installs",)
SEARCHTERM_MAX_LAG_DAYS = 1
SNAPSHOT_COLUMNS = ["level", "campaign_id", "adgroup_id", "keyword_id", "name", "status", "serving_status", "bid",
                    "default_bid", "cpa_goal", "daily_budget", "search_match", "currency", "adam_id", "countries",
                    "keyword", "match_type", "market", "ctype", "modified_at", "deleted",
                    # A6: ad (CPP gắn vào ad group) + đối tượng ad group (JSON targeting) — snapshot cũ thiếu = rỗng
                    "product_page_id", "creative_type", "targeting"]
CPP_COLUMNS = ["cpp_id", "name", "state", "market", "locales", "source", "signal"]
AUDIENCE_COLUMNS = ["campaign_id", "adgroup_id", "market", "ctype", "app_downloader_include",
                    "app_downloader_exclude", "device", "split"]
PRODUCT_PAGE_COLUMNS = ["cpp_id", "name", "state", "adam_id"]
DAILY_COLUMNS = ["date", "level", "entity_key", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type",
                 "market", "ctype", "impressions", "taps", "installs", "spend"]
ST_COLUMNS = ["date", "period_start", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type",
              "search_term", "source", "market", "ctype", "impressions", "taps", "installs", "spend"]
SOV_COLUMNS = ["date", "market", "search_term", "popularity", "share_low", "share_high", "share_mid"]
CHANGE_COLUMNS = ["ts", "date", "entity_type", "entity_key", "campaign_id", "adgroup_id", "entity_id", "field",
                  "field_raw", "old_value", "new_value", "user_type", "modified_by", "is_bot"]
PERF_COLUMNS = ["date", "market", "r1", "new_user"]
USER_ADS_COLUMNS = ["date", "market", "user_ads"]
SIBLING_COLUMNS = ["market", "keyword", "app_code", "campaign_id", "bid"]

# Nhãn loai_campaign / taxonomy → loại camp của máy. Nhãn khác có giá trị → GENERIC; "Other" = bộ phân loại
# không khớp gì → coi như rỗng (phân loại lại theo taxonomy; vẫn không khớp → UNKNOWN, máy không đụng).
# SPEC v3 §A.6.3: "category" → GENERIC (tên hiển thị Category), "advantage" → ADVANTAGE (cụm `advantage` đứng TRƯỚC
# `categor` trong config/paid_ads_engines.json).
_LABEL_MAP = {"brand": M.CampaignType.BRAND, "competitor": M.CampaignType.COMPETITOR,
              "discovery": M.CampaignType.DISCOVERY, "category": M.CampaignType.GENERIC,
              "advantage": M.CampaignType.ADVANTAGE}
_UNCLASSIFIED = {"", "other", "unknown", "nan", "none"}
# Token loại trong tên camp máy tạo (MACHINE_CAMPAIGN_NAME_RE của writer: <MKT>_<MÃ>_<TYPE>[_<kc>]_ap<intent8>)
_MACHINE_TYPE_RE = re.compile(r"_(BRAND|COMPETITOR|CATEGORY|ADVANTAGE|DISCOVERY)(?:_[a-z_]{1,16})?_ap[0-9a-f]{8}$")

# Trường change history (Ads Platform v1) → Field của máy
CHANGE_FIELD_MAP = {"bid.amount": M.Field.BID.value, "bidAmount.amount": M.Field.BID.value,
                    "defaultBidAmount.amount": M.Field.DEFAULT_BID.value,
                    "bidStrategy.bidAmount": M.Field.DEFAULT_BID.value,
                    "cpaGoal.amount": M.Field.CPA_GOAL.value, "dailyBudget.value.amount": M.Field.DAILY_BUDGET.value,
                    "dailyBudgetAmount.amount": M.Field.DAILY_BUDGET.value, "status": M.Field.STATUS.value,
                    "automatedKeywordsOptIn": M.Field.SEARCH_MATCH.value, "(tạo mới)": M.Field.EXISTENCE.value,
                    "(xoá)": "deleted"}


# ----------------------------------------------------------------------------------------------- tiện ích
def _registry():
    import registry
    return registry


def norm_text(s: Any) -> str:
    return " ".join(str(s or "").strip().lower().split())


def _sid(v: Any) -> str:
    """ID về chuỗi số sạch ('2144.0' → '2144'); rỗng → ''."""
    if v is None:
        return ""
    try:
        if pd.isna(v):
            return ""
    except (TypeError, ValueError):
        pass
    s = str(v).strip()
    if re.fullmatch(r"-?\d+\.0+", s):
        s = s.split(".")[0]
    return "" if s.lower() in ("nan", "none") else s


def _f(v: Any) -> Optional[float]:
    try:
        if v is None or (isinstance(v, str) and not v.strip()):
            return None
        x = float(v)
        return None if pd.isna(x) else x
    except (TypeError, ValueError):
        return None


def _status(v: Any) -> Optional[str]:
    s = str(v or "").strip().upper()
    if not s or s == "NAN":
        return None
    return {"ACTIVE": "ENABLED", "ENABLED": "ENABLED", "PAUSED": "PAUSED", "PAUSE": "PAUSED"}.get(s, s)


def _bool(v: Any) -> Optional[bool]:
    s = str(v).strip().lower()
    if s in ("true", "1", "yes"):
        return True
    if s in ("false", "0", "no"):
        return False
    return None


def file_end_date(p: Path) -> date:
    """Ngày cuối ghi trong tên file (YYYY-MM-DD lớn nhất; YYYY-MM → cuối tháng); không có → ngày sửa file."""
    name = p.stem
    days = [date.fromisoformat(x) for x in re.findall(r"\d{4}-\d{2}-\d{2}", name)]
    if days:
        return max(days)
    months = re.findall(r"(?<!\d)(\d{4})-(\d{2})(?!-\d)", name)
    if months:
        y, m = max((int(a), int(b)) for a, b in months)
        nxt = date(y + (m == 12), 1 if m == 12 else m + 1, 1)
        return nxt - timedelta(days=1)
    return datetime.fromtimestamp(p.stat().st_mtime, tz=timezone.utc).date()


def name_has_code(p: Path, code: str) -> bool:
    """Tên file portfolio có mã sản phẩm như một token (tách theo '_')."""
    return code in p.stem.split("_")


CH_PREFIX = "asa_change_history_"
# = asa_change_history_pull.UNRECONCILED_TAG: file của lượt kéo CHƯA đối chiếu khớp — dòng vẫn đọc (thay đổi thật),
# nhưng ngày trong tên KHÔNG được làm bằng chứng độ phủ.
CH_UNRECONCILED_TAG = "unreconciled"


def ch_account(p: Path) -> str:
    """adAccountId trong tên file asa_change_history_<adAccountId>_<MÃ>_<từ>_<đến>[_…].csv; sai khuôn → ''."""
    stem = p.stem
    return stem[len(CH_PREFIX):].split("_", 1)[0] if stem.startswith(CH_PREFIX) else ""


def _ch_ledger_end(entry: Any, org: str) -> tuple[Optional[date], str]:
    """covered_to của MỘT mục sổ độ phủ nếu mục đáng tin: org_id = org, status OK, ngày hợp lệ
    (covered_from ≤ covered_to ≤ ngày last_run theo UTC). Không tin → (None, lý do)."""
    if not isinstance(entry, dict):
        return None, "chưa có mục trong sổ"
    if _sid(entry.get("org_id")) != org:
        return None, "mục chưa mang org_id (lượt kéo cũ — chạy lại asa_change_history_pull.py)"
    if str(entry.get("status") or "").strip().upper() != "OK":
        return None, f"status={entry.get('status')!r} (chỉ tin mục đã đối chiếu khớp)"
    try:
        cf = date.fromisoformat(str(entry.get("covered_from")))
        ct = date.fromisoformat(str(entry.get("covered_to")))
        lr = datetime.fromisoformat(str(entry.get("last_run")))
        lr_day = (lr if lr.tzinfo else lr.replace(tzinfo=timezone.utc)).astimezone(timezone.utc).date()
    except (TypeError, ValueError):
        return None, "covered_from/covered_to/last_run không hợp lệ"
    if not cf <= ct <= lr_day:
        return None, f"ngày vô lý (covered_from {cf}, covered_to {ct}, last_run {lr_day})"
    return ct, ""


def change_history_coverage(org: str, ch_files: Iterable[Path], *,
                            need_from: Optional[date] = None) -> tuple[Optional[date], str]:
    """Ngày change history ĐÃ CHỨNG MINH phủ tới cho org của sản phẩm (registry asa_org_id) → (ngày | None, diễn giải).

    Với từng tài khoản Apple Ads của org lấy bằng chứng MUỘN hơn trong hai:
      • ngày cuối trong tên file của CHÍNH tài khoản đó (puller đặt tên theo ngày của thay đổi cuối; file lượt chưa khớp
        mang nhãn CH_UNRECONCILED_TAG → không tính);
      • covered_to của sổ độ phủ (paths.change_history_ledger) — chỉ khi mục đáng tin (_ch_ledger_end). Tài khoản yên ắng
        không sinh file mới; chỉ sổ chứng minh được lượt kéo hôm nay đã phủ tới hôm nay.
    Tài khoản của org = mục sổ mang org_id = org. Sổ chưa mục nào mang org_id (lượt kéo cũ) → chỉ tài khoản trùng số org,
    trừ khi sổ khai nó thuộc org KHÁC. File của tài khoản khác KHÔNG bao giờ tính. Nhiều tài khoản → tài khoản phủ ngắn
    nhất quyết định. Sổ hỏng/sai khuôn → None (đọc lỗi = từ chối).
    `need_from`: độ phủ phải LIỀN MẠCH từ ngày này (cửa sổ đóng băng vì người sửa). Puller chỉ nối covered_from qua các
    lượt liền nhau — lượt bỏ cách (lỗ) bắt đầu lại covered_from ở đầu cửa sổ của nó. Mục đáng tin mà covered_from >
    need_from ⇒ lỗ còn trong cửa sổ người sửa có thể đã sửa ⇒ tài khoản đó None, tên file không cứu (file không chứng
    minh liền mạch)."""
    org = _sid(org)
    p = paths.change_history_ledger()
    led: Any = {}
    if p.exists():
        try:
            led = json.loads(p.read_text(encoding="utf-8-sig"))
        except Exception as e:  # noqa: BLE001
            return None, f"không đọc được sổ độ phủ change history: {type(e).__name__}"
        if not isinstance(led, dict):
            return None, "sổ độ phủ change history sai khuôn"
    entries = {str(k): v for k, v in led.items() if isinstance(v, dict)}
    declared = {k: _sid(v.get("org_id")) for k, v in entries.items()}
    own = {k for k, o in declared.items() if org and o == org}
    if not own and org and declared.get(org) in (None, ""):
        own = {org}
    if not own:
        return None, (f"không có tài khoản Apple Ads nào của org {org or '?'} (sổ khai tài khoản trùng số thuộc org "
                      f"{declared.get(org)})" if declared.get(org) else f"thiếu org của sản phẩm ({org or '?'})")
    file_end: dict[str, date] = {}
    for f in ch_files:
        acct = ch_account(f)
        if acct in own and CH_UNRECONCILED_TAG not in f.stem.split("_"):
            d = file_end_date(f)
            file_end[acct] = max(d, file_end.get(acct, d))
    per: dict[str, Optional[date]] = {}
    parts: list[str] = []
    for acct in sorted(own):
        led_end, why = _ch_ledger_end(entries.get(acct), org)
        fe = file_end.get(acct)
        if led_end is not None and need_from is not None:
            cf = date.fromisoformat(str(entries[acct].get("covered_from")))      # _ch_ledger_end đã kiểm hợp lệ
            if cf > need_from:
                per[acct] = None
                parts.append(f"tài khoản {acct}: sổ chỉ phủ LIỀN MẠCH từ {cf} tới {led_end} — cần từ {need_from} (lỗ độ "
                             "phủ trong cửa sổ đóng băng vì người sửa; chạy lại asa_change_history_pull.py --days N "
                             f"đủ sâu để lấp) · file {fe or '—'}")
                continue
        cands = [x for x in (led_end, fe) if x is not None]
        per[acct] = max(cands) if cands else None
        parts.append(f"tài khoản {acct}: sổ {led_end or '—'}" + (f" ({why})" if why else "")
                     + f" · file {fe or '—'}")
    if not p.exists():
        parts.append("thiếu sổ độ phủ change history")
    end = None if any(v is None for v in per.values()) else min(v for v in per.values() if v is not None)
    return end, "; ".join(parts)


def _read_csv(p: Path) -> pd.DataFrame:
    try:
        return pd.read_csv(p, encoding="utf-8-sig", dtype=str, keep_default_na=False)
    except Exception:  # noqa: BLE001
        return pd.DataFrame()


def _read_many(files: Iterable[Path]) -> pd.DataFrame:
    frames = []
    for p in files:
        df = _read_csv(p)
        if df.empty:
            continue
        df["__end"] = file_end_date(p).isoformat()
        df["__file"] = p.name
        frames.append(df)
    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)


def dedupe_spend_col(columns: Iterable[str]) -> Optional[str]:
    """Cột chi dùng làm trọng tài khi hai bản kéo cùng ngày cuối (dùng chung cho _dedupe và reconcile.funnel_check)."""
    cols = set(columns) if columns is not None else set()
    return next((c for c in ("spend", "localSpend") if c in cols), None)


def dedupe_tie(v: Any) -> float:
    """Giá trị trọng tài của một ô chi: số → số; rỗng / không đọc được / NaN → -inf (thua mọi dòng có số)."""
    try:
        x = float(str(v).strip()) if v is not None else float("nan")
    except (TypeError, ValueError):
        return float("-inf")
    return float("-inf") if math.isnan(x) else x


def dedupe_rank(end: str, spend: Any, file: str) -> tuple[str, float, str]:
    """MỘT luật khử trùng giữa các bản kéo, dùng chung cho facts._dedupe và reconcile.funnel_check: hạng lớn hơn
    thắng — (ngày cuối trong tên file, chi của dòng, tên file); bằng hạng → dòng đọc sau thắng."""
    return (str(end), dedupe_tie(spend), str(file))


def _dedupe(df: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    """Khử trùng theo khoá; dòng từ file có ngày cuối muộn hơn thắng. Hai file CÙNG ngày cuối: dòng có chi lớn hơn
    thắng (số trong ngày chỉ cộng dồn — bản kéo giữa ngày luôn ≤ bản kéo đủ ngày), rồi mới tới tên file. Không dùng
    tên file làm trọng tài chính: `_2025-06-01_2026-10-05` xếp trước `_2026-09-28_2026-10-05` dù có thể là bản đủ.
    Thứ tự sắp = dedupe_rank (reconcile.funnel_check khử trùng phía funnel bằng đúng hàm đó)."""
    if df.empty:
        return df
    spend_col = dedupe_spend_col(df.columns)
    if spend_col is not None:
        df = df.assign(__tie=df[spend_col].map(dedupe_tie).astype(float))
        df = df.sort_values(["__end", "__tie", "__file"], kind="stable")
        return df.drop_duplicates(subset=keys, keep="last").drop(columns="__tie")
    df = df.sort_values(["__end", "__file"], kind="stable")
    return df.drop_duplicates(subset=keys, keep="last")


def _num_cols(df: pd.DataFrame, cols: Iterable[str]) -> pd.DataFrame:
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0.0)
        else:
            df[c] = 0.0
    return df


def _col(df: pd.DataFrame, name: str) -> pd.Series:
    """Cột `name` (chuỗi) hoặc cột rỗng cùng chỉ mục khi file không có cột đó."""
    if name in df.columns:
        return df[name].astype(str)
    return pd.Series([""] * len(df), index=df.index, dtype=str)


def _to_date(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, errors="coerce").dt.date


# ----------------------------------------------------------------------------------------------- phân loại camp
def taxonomy_for(code: str) -> list:
    """Bảng campaign_taxonomy của sản phẩm (khối mã, không có → _default) từ config/paid_ads_engines.json."""
    p = _registry().repo_root() / "config" / "paid_ads_engines.json"
    try:
        cfg = json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return []
    tax = cfg.get("campaign_taxonomy") or {}
    return list(tax.get(code) or tax.get("_default") or [])


def label_from_name(name: str, taxonomy: list) -> str:
    text = str(name or "").lower()
    for tier, marker in taxonomy:
        if str(marker).lower() in text:
            return str(tier)
    return ""


def ctype_of(label: Any, name: str, taxonomy: list) -> M.CampaignType:
    """Loại suy từ NHÃN file / cụm trong tên (bậc "name" của resolve_ctype). Không xét khai báo / sổ."""
    lab = str(label or "").strip()
    if lab.lower() in _UNCLASSIFIED:
        lab = label_from_name(name, taxonomy)
    if not lab or lab.lower() in _UNCLASSIFIED:
        return M.CampaignType.UNKNOWN
    return _LABEL_MAP.get(lab.lower(), M.CampaignType.GENERIC)


def resolve_ctype(cid: str, *, label: Any = "", name: str = "", taxonomy: Optional[list] = None,
                  declared: Optional[dict] = None, created: Optional[dict] = None,
                  inference: str = "declared_then_name",
                  name_ctype: Optional[M.CampaignType] = None,
                  control_types: Optional[dict] = None) -> tuple[M.CampaignType, str]:
    """(loại camp, nguồn) theo thứ tự SPEC v3 §C.3 + bản vá 11/11/2026: khai báo (control.campaigns) → người sửa loại
    theo id (control.campaign_types — cũng là khai báo) → máy tạo (STRUCT_CREATED) → tên (nhãn file / cụm taxonomy —
    báo cáo đánh dấu "loại suy từ tên") → UNKNOWN. Bậc suy CẤU TRÚC snapshot (infer_ctype_structural) chạy SAU hàm này
    cho camp ra "none" (_classify_camps — cần snapshot có ngày + brand nên không nằm ở đây).
    `declared`: config.campaign_decls(control); `control_types`: control_campaign_types(control); `created`:
    created_campaigns(...) (campaign_id → {ctype…}); `inference` "declared_only" bỏ bậc tên (và bậc cấu trúc);
    `name_ctype` cho sẵn kết quả bậc tên (bỏ qua label/name/taxonomy)."""
    c = str(cid or "")
    d = (declared or {}).get(c)
    if d is not None:
        return d["ctype"], M.CtypeSource.DECLARED.value
    ov = (control_types or {}).get(c)
    if ov is not None and ov != M.CampaignType.UNKNOWN:
        return ov, M.CtypeSource.CONTROL.value
    cr = (created or {}).get(c)
    if cr is not None and cr.get("ctype") is not None:
        return cr["ctype"], M.CtypeSource.CREATED.value
    if inference == "declared_only":
        return M.CampaignType.UNKNOWN, M.CtypeSource.NONE.value
    ct = name_ctype if name_ctype is not None else ctype_of(label, name, taxonomy or [])
    if ct == M.CampaignType.UNKNOWN:
        return ct, M.CtypeSource.NONE.value
    return ct, M.CtypeSource.NAME.value


def created_campaigns(lines: Optional[list], *, adam_id: str, org_id: str) -> tuple[dict[str, dict], dict[str, dict]]:
    """Từ dòng sổ ĐÃ kiểm chuỗi băm: (campaign_id → {ctype, market, purpose, test_id, intent_key, key_content, rec},
    id thực thể → bản ghi STRUCT_CREATED). Chỉ nhận bản ghi hợp lệ (structops.validate_struct_record), network ASA,
    đúng adamId (app_id) và org (account) của sản phẩm — bản ghi sai / app khác bị bỏ (camp đó rơi về bậc tên).
    Loại camp lấy từ ô `<MKT>|<TYPE>` của bản ghi, không có thì từ token loại trong tên máy dựng."""
    from autopilot_core import structops as SO
    good: list[dict] = []
    for ln in lines or []:
        if not isinstance(ln, dict) or ln.get("event") != M.LedgerEvent.STRUCT_CREATED.value:
            continue
        rec = next(iter(SO.registry([ln]).values()), None)     # bản ghi của dòng (detail lồng hoặc trường phẳng)
        if rec is None or SO.validate_struct_record(rec):
            continue
        if str(rec.get("network")) != "ASA" or str(rec.get("app_id")) != str(adam_id) \
                or str(rec.get("account")) != str(org_id):
            continue
        good.append(ln)
    reg = SO.registry(good)
    camps: dict[str, dict] = {}
    for rec in reg.values():
        if rec.get("kind") not in SO.CAMPAIGN_KINDS:
            continue
        cid = str(rec.get("campaign_id"))
        ct: Optional[M.CampaignType] = None
        mkt = None
        cell = str(rec.get("cell") or "")
        if "|" in cell:
            try:
                ck = M.CellKey.parse(cell)
                ct, mkt = ck.ctype, ck.market
            except ValueError:
                ct = None
        if ct is None:
            m = _MACHINE_TYPE_RE.search(str(rec.get("name") or ""))
            ct = M.DECLARED_CTYPE.get(m.group(1)) if m else None
        if ct is None or ct == M.CampaignType.UNKNOWN:
            continue
        kc = rec.get("key_content") or []
        camps[cid] = {"ctype": ct, "market": mkt, "purpose": rec.get("purpose"), "test_id": rec.get("test_id"),
                      "intent_key": rec.get("intent_key"), "key_content": kc[0] if len(kc) == 1 else None, "rec": rec}
    return camps, reg


def name_basis(label: Any, name: str, taxonomy: list) -> str:
    """Căn cứ của loại camp khai theo tên (cho người đọc): nhãn loai_campaign của file, hoặc marker taxonomy khớp tên."""
    lab = str(label or "").strip()
    if lab.lower() not in _UNCLASSIFIED:
        return f"nhãn loai_campaign '{lab}'"
    text = str(name or "").lower()
    for tier, marker in taxonomy:
        if str(marker).lower() in text:
            return f"tên chứa '{marker}' (taxonomy {tier})"
    return ""


# Loại người khai được ở control.campaign_types (config.load_control kiểm) — UNKNOWN không khai được; ADVANTAGE chỉ khai
# ở control.campaigns[] (bắt buộc kèm `market` để đối chiếu keyword bảo vệ của product_core — config.check_control_core;
# ADVANTAGE mở ngoại lệ C6 nên không được vào bằng đường khai rút gọn không có thị trường).
CONTROL_CTYPES = tuple(t.value for t in M.CampaignType
                       if t not in (M.CampaignType.UNKNOWN, M.CampaignType.ADVANTAGE))
# Ngưỡng suy loại camp theo CẤU TRÚC — mặc định khi policy thiếu khoá; giá trị thật ở config/asa_autopilot.json
# _default.classification.structural (băm cùng policy; khối sản phẩm chỉ được siết — config.TIGHTEN).
STRUCT_DEFAULTS: dict[str, Any] = {"enabled": False, "snapshot_max_age_days": 7, "min_keywords": 3,
                                   "brand_min_share": 0.80, "owner_mix_max_share": 0.20, "competitor_min_share": 0.60,
                                   "discovery_min_share": 0.60, "generic_min_share": 0.60}


def infer_ctype_structural(rows: list[dict], brands: Any, cfg: Optional[dict] = None
                           ) -> tuple[M.CampaignType, dict]:
    """Loại camp suy từ CẤU TRÚC snapshot cài đặt của MỘT camp — tất định, không dùng số chi/install (không lật theo
    hiệu suất), không hằng số sản phẩm, không LLM. Trả (loại, chi tiết {adgroups, keywords, basis,
    search_match_adgroups, shares, why}).

    Đơn vị đếm = CHỈ từ khoá đang bật (ENABLED) của ad group đang bật (không ad group nào bật → mọi ad group chưa xoá)
    + 1 đơn vị cho mỗi ad group bật Search Match mà không có từ khoá đang bật. Từ khoá tạm dừng KHÔNG BAO GIỜ tính:
    camp phải được phân loại theo thứ đang chạy — từ khoá tạm dừng không được kéo một camp chỉ còn brand chủ/đối thủ
    đang chạy thành GENERIC (rồi bị tăng bid). Negative không tính. Mỗi đơn vị vào ĐÚNG MỘT lớp theo thứ tự cố định:
    brand chủ → đối thủ/app anh em → khám phá (BROAD hoặc ở ad group bật Search Match) → exact. Loại theo thứ tự: brand
    chủ ≥ brand_min_share → BRAND; brand chủ ≥ owner_mix_max_share → UNKNOWN (lẫn brand chủ); đối thủ ≥
    competitor_min_share → COMPETITOR; khám phá ≥ discovery_min_share → DISCOVERY; exact ≥ generic_min_share → GENERIC;
    còn lại UNKNOWN (cấu trúc lẫn). Tỉ phần cộng bằng 1 nên với mọi ngưỡng ≥ 0,5 nhiều nhất một loại đạt. Dưới
    min_keywords từ khoá đang bật → UNKNOWN (trừ camp chỉ có ad group Search Match không từ khoá đang bật = Discovery
    chuẩn của Apple). `brands` None → UNKNOWN."""
    c = {**STRUCT_DEFAULTS, **(cfg or {})}
    min_kw = int(c["min_keywords"])

    def dele(r: dict) -> bool:
        return bool(_bool(r.get("deleted")))

    def on(r: dict) -> bool:
        return _status(r.get("status")) == "ENABLED"

    ags = [r for r in rows if str(r.get("level") or "").strip().lower() == "adgroup" and not dele(r)]
    pop = [a for a in ags if on(a)] or ags
    ids = {_sid(a.get("adgroup_id")) for a in pop}
    sm = {_sid(a.get("adgroup_id")): _bool(a.get("search_match")) is True for a in pop}
    allk = [r for r in rows if str(r.get("level") or "").strip().lower() == "keyword" and not dele(r)
            and _sid(r.get("adgroup_id")) in ids]
    kws = [k for k in allk if on(k)]           # từ khoá tạm dừng không tính — kể cả khi đang bật ít hơn min_keywords
    with_kw = {_sid(k.get("adgroup_id")) for k in kws}
    sm_empty = sorted(g for g, v in sm.items() if v and g not in with_kw)
    n, units = len(kws), len(kws) + len(sm_empty)
    det: dict[str, Any] = {"adgroups": len(pop), "keywords": n, "basis": "enabled",
                           "paused_keywords": len(allk) - n,
                           "search_match_adgroups": sum(1 for v in sm.values() if v)}
    if brands is None:
        return M.CampaignType.UNKNOWN, {**det, "why": "không nạp được brand chủ/đối thủ"}
    if not rows:
        return M.CampaignType.UNKNOWN, {**det, "why": "snapshot không có camp này"}
    if units == 0 or (n < min_kw and (n > 0 or not sm_empty)):
        return M.CampaignType.UNKNOWN, {**det, "why": f"< {min_kw} từ khoá đang bật — quá ít để suy (từ khoá tạm dừng "
                                                     "không tính)"}
    cnt = {"owner": 0, "foreign": 0, "discovery": len(sm_empty), "exact": 0}
    for k in kws:
        t = norm_text(k.get("keyword") or k.get("name"))
        mt = str(k.get("match_type") or "").strip().upper()
        if brands.is_owner(t):
            cnt["owner"] += 1
        elif brands.is_rival(t) or brands.is_sibling(t):
            cnt["foreign"] += 1
        elif mt == "BROAD" or sm.get(_sid(k.get("adgroup_id"))):
            cnt["discovery"] += 1
        else:
            cnt["exact"] += 1
    sh = {k: v / units for k, v in cnt.items()}
    det["shares"] = {k: round(v, 4) for k, v in sh.items()}
    if sh["owner"] >= float(c["brand_min_share"]):
        return M.CampaignType.BRAND, det
    if sh["owner"] >= float(c["owner_mix_max_share"]):
        return M.CampaignType.UNKNOWN, {**det, "why": "lẫn brand chủ với từ khoá khác"}
    if sh["foreign"] >= float(c["competitor_min_share"]):
        return M.CampaignType.COMPETITOR, det
    if sh["discovery"] >= float(c["discovery_min_share"]):
        return M.CampaignType.DISCOVERY, det
    if sh["exact"] >= float(c["generic_min_share"]):
        return M.CampaignType.GENERIC, det
    return M.CampaignType.UNKNOWN, {**det, "why": "cấu trúc lẫn (không loại nào đủ ngưỡng)"}


def structure_basis(src: dict) -> str:
    """Căn cứ đọc được của một kết quả suy cấu trúc (ctype_source): 'N từ khoá; brand chủ a% · …'."""
    sh = src.get("shares") or {}
    parts = [f"{lbl} {round(100 * float(sh.get(k, 0.0)))}%" for k, lbl in
             (("owner", "brand chủ"), ("foreign", "đối thủ/app anh em"), ("discovery", "khám phá"), ("exact", "exact"))]
    head = f"{src.get('keywords', 0)} từ khoá đang bật" + (f" (bỏ {src['paused_keywords']} từ khoá tạm dừng)"
                                                           if src.get("paused_keywords") else "")
    if src.get("search_match_adgroups"):
        head += f", {src['search_match_adgroups']} ad group bật Search Match"
    return head + ("; " + " · ".join(parts) if sh else "")


def market_from_name(name: str) -> str:
    tok = str(name or "").split("_", 1)[0].strip().upper()
    return tok if re.fullmatch(r"[A-Z0-9]{2}", tok) else ""


# ----------------------------------------------------------------------------------------------- snapshot
def latest_snapshot(code: str, max_day: date) -> tuple[Optional[Path], Optional[date]]:
    d = paths.asa_raw_dir(code)
    best: tuple[Optional[Path], Optional[date]] = (None, None)
    if not d.exists():
        return best
    pat = re.compile(rf"^{re.escape(M.SNAPSHOT_PREFIX)}{re.escape(code)}_(\d{{4}}-\d{{2}}-\d{{2}})\.csv$")
    for p in d.iterdir():
        m = pat.match(p.name)
        if not m:
            continue
        day = date.fromisoformat(m.group(1))
        if day <= max_day and (best[1] is None or day > best[1]):
            best = (p, day)
    return best


def _ref_for(level: str, cid: str, agid: str, kid: str, text: str, match: str) -> Optional[M.EntityRef]:
    lvl = level.strip().lower()
    if lvl == "campaign":
        return M.EntityRef(M.EntityKind.CAMPAIGN, cid)
    if lvl == "adgroup":
        return M.EntityRef(M.EntityKind.ADGROUP, cid, agid or None)
    kind = {"keyword": M.EntityKind.KEYWORD, "negative": M.EntityKind.NEGATIVE, "ad": M.EntityKind.AD}.get(lvl)
    if kind is None:
        return None
    return M.EntityRef(kind, cid, agid or None, kid or None, norm_text(text) or None,
                       (match or "").upper() or None)


def entities_from_snapshot(df: pd.DataFrame) -> dict[str, M.EntityState]:
    out: dict[str, M.EntityState] = {}
    for r in df.to_dict("records"):
        ref = _ref_for(str(r.get("level", "")), _sid(r.get("campaign_id")), _sid(r.get("adgroup_id")),
                       _sid(r.get("keyword_id")), str(r.get("keyword", "") or ""), str(r.get("match_type", "") or ""))
        if ref is None:
            continue
        try:
            ct = M.CampaignType(str(r.get("ctype") or "UNKNOWN").upper())
        except ValueError:
            ct = M.CampaignType.UNKNOWN
        countries = tuple(x for x in re.split(r"[;,| ]+", str(r.get("countries") or "")) if x)
        out[ref.key()] = M.EntityState(
            ref=ref, name=str(r.get("name") or ""), status=_status(r.get("status")),
            serving_status=(str(r.get("serving_status") or "") or None), bid=_f(r.get("bid")),
            default_bid=_f(r.get("default_bid")), cpa_goal=_f(r.get("cpa_goal")),
            daily_budget=_f(r.get("daily_budget")), search_match=_bool(r.get("search_match")),
            currency=(str(r.get("currency") or "") or None), adam_id=(_sid(r.get("adam_id")) or None),
            countries=countries, market=(str(r.get("market") or "") or None), ctype=ct,
            modified_at=(str(r.get("modified_at") or "") or None), deleted=bool(_bool(r.get("deleted"))))
    return out


def snapshot_from_bids(bids: pd.DataFrame, code: str, taxonomy: list) -> pd.DataFrame:
    """Dựng tạm bảng snapshot từ asa_pf_bids_* (không có lịch sử, không có tiền tệ/countries)."""
    rows: list[dict] = []
    seen: set = set()
    for r in bids.to_dict("records"):
        cid, agid, kid = _sid(r.get("campaignId")), _sid(r.get("adGroupId")), _sid(r.get("keywordId"))
        name = str(r.get("campaignName") or "")
        ct = ctype_of("", name, taxonomy).value
        mkt = str(r.get("market") or "") or market_from_name(name)
        base = {c: "" for c in SNAPSHOT_COLUMNS}
        if cid and ("c", cid) not in seen:
            seen.add(("c", cid))
            rows.append({**base, "level": "campaign", "campaign_id": cid, "name": name,
                         "status": r.get("campaignStatus", ""), "daily_budget": r.get("dailyBudget", ""),
                         "adam_id": _sid(r.get("adamId")), "market": mkt, "ctype": ct})
        if agid and ("a", agid) not in seen:
            seen.add(("a", agid))
            rows.append({**base, "level": "adgroup", "campaign_id": cid, "adgroup_id": agid,
                         "name": r.get("adGroupName", ""), "status": r.get("adGroupStatus", ""),
                         "serving_status": r.get("adGroupServingStatus", ""), "default_bid": r.get("defaultBid", ""),
                         "cpa_goal": r.get("cpaGoal", ""), "search_match": r.get("automatedKeywordsOptIn", ""),
                         "market": mkt, "ctype": ct})
        if kid and ("k", kid) not in seen:
            seen.add(("k", kid))
            rows.append({**base, "level": "keyword", "campaign_id": cid, "adgroup_id": agid, "keyword_id": kid,
                         "name": r.get("keyword", ""), "keyword": r.get("keyword", ""),
                         "match_type": r.get("matchType", ""), "status": r.get("keywordStatus", ""),
                         "bid": r.get("keywordBid", ""), "modified_at": r.get("keywordModified", ""),
                         "market": mkt, "ctype": ct})
    return pd.DataFrame(rows, columns=SNAPSHOT_COLUMNS)


def _pf_files(kind: str, code: str) -> list[Path]:
    d = paths.portfolio_raw_dir()
    if not d.exists():
        return []
    return sorted(p for p in d.glob(f"asa_pf_{kind}_*.csv") if name_has_code(p, code))  # agnostic-ok: mỗi file lọc tiếp bằng name_has_code(p, code) — chỉ lấy file có mã sản phẩm này trong tên


def load_pf_bids(code: str, adam: str) -> pd.DataFrame:
    df = _read_many(_pf_files("bids", code))
    if df.empty:
        return df
    if "adamId" in df.columns:
        df = df[df["adamId"].map(_sid) == adam]
    if "app_code" in df.columns:
        df = df[(df["app_code"] == code) | (df["app_code"] == "")]
    return _dedupe(df, ["campaignId", "adGroupId", "keywordId"])


# ----------------------------------------------------------------------------------------------- nạp chính
def _empty(cols: list[str]) -> pd.DataFrame:
    return pd.DataFrame(columns=cols)


def _gate(ok: bool, detail: str) -> dict:
    return {"ok": bool(ok), "detail": detail}


def load_perf(code: str, start: date, end: date, *, platform: str = "iOS") -> pd.DataFrame:
    """productPerf của sản phẩm trong [start, end] (date, market, r1, new_user) — đầu vào job chất lượng tuần.
    `platform`: iOS (mặc định — nền tảng của ASA) hoặc Android (đối chứng: R1 tụt cả Android cùng thị trường ⇒ lỗi
    app / bản phát hành / mùa vụ chung, không riêng traffic ASA)."""
    fp = paths.file_prefix(code)
    pframes = []
    for y in range(start.year, end.year + 1):
        p = paths.perf_dir(code, y) / f"{fp}productPerf_daily_{y}.csv"
        if p.exists():
            pframes.append(_read_csv(p))
    perf = _empty(PERF_COLUMNS)
    if pframes:
        pf = pd.concat(pframes, ignore_index=True)
        if "Platform" in pf.columns:
            pf = pf[pf["Platform"].astype(str).str.lower() == str(platform).lower()]
        if len(pf):
            pf = pf.drop_duplicates(subset=["Date", "Market"], keep="last")
            perf = pd.DataFrame({"date": _to_date(pf["Date"]), "market": pf["Market"].astype(str).str.upper(),
                                 "r1": pd.to_numeric(pf.get("R1 Rate1"), errors="coerce"),
                                 "new_user": pd.to_numeric(pf.get("New User1"), errors="coerce").fillna(0.0)})
            perf = perf[(perf["date"].notna()) & (perf["date"] >= start) & (perf["date"] <= end)]
            perf = perf.sort_values(["market", "date"]).reset_index(drop=True)
    return perf


# ----------------------------------------------------------------------------------------------- A6: CPP + đối tượng
_ZH_SCRIPT = {"zh-tw": "hant", "zh-hk": "hant", "zh-mo": "hant", "zh-cn": "hans", "zh-sg": "hans"}


def locale_matches(market_locale: str, cpp_locale: str) -> bool:
    """CPP có bản ngôn ngữ dùng được ở thị trường không. So ngôn ngữ chính; mã ngôn ngữ có hai bộ chữ (zh) so thêm bộ chữ (Hant/Hans)."""
    m, c = str(market_locale or "").lower(), str(cpp_locale or "").lower()
    if not m or not c:
        return False
    if m == c:
        return True
    ml, cl = m.split("-")[0], c.split("-")[0]
    if ml != cl:
        return False
    if ml != "zh":
        return True
    ms = _ZH_SCRIPT.get(m, m.split("-")[1] if "-" in m else "")
    cs = _ZH_SCRIPT.get(c, c.split("-")[1] if "-" in c else "")
    return bool(ms) and ms == cs


# Mẫu mặc định nhận mã thị trường trong TÊN CPP: một token 2 ký tự viết hoa đứng riêng (ngăn bởi khoảng trắng, "_",
# "-", …). Chỉ token trùng mã thị trường đã khai mới tính. Ghi đè ở policy structure.cpp.name_market_regex.
# Biên chữ theo Unicode ([^\W_] = chữ/số mọi bộ chữ, "_" vẫn là dấu ngăn): chữ hoa có dấu ("THỬ", "PHẦN") không cắt
# token nên hai chữ cái đầu của một từ tiếng Việt viết hoa có dấu không thành mã thị trường.
CPP_NAME_MARKET_REGEX = r"(?<![^\W_])([A-Z][A-Z0-9])(?![^\W_])"


def cpp_base_locales(locale_sets: list[list[str]]) -> set[str]:
    """Locale gốc của app trong bộ CPP: locale có mặt ở MỌI CPP (Apple buộc mọi CPP mang locale chính của app — nó
    không nói CPP dành cho thị trường nào). Chỉ một CPP có locale → không tách được gốc → coi mọi locale của nó là
    gốc (chỉ còn tín hiệu tên)."""
    sets = [{str(x).lower() for x in ls if str(x)} for ls in locale_sets if ls]
    if not sets:
        return set()
    return set.intersection(*sets)


def cpp_locale_markets(cpp_locale: str, markets: dict[str, str]) -> set[str]:
    """Thị trường mà MỘT locale (không phải locale gốc) chỉ ra RÕ: locale có vùng (en-GB, pt-BR) → đúng thị trường
    trùng vùng (ngôn ngữ phải khớp); locale chỉ ngôn ngữ/bộ chữ (vi, ja, zh-Hant) → chỉ khi đúng MỘT thị trường
    dùng ngôn ngữ đó (nhiều thị trường cùng ngôn ngữ = không rõ → không gán)."""
    lc = str(cpp_locale or "")
    parts = lc.split("-")
    region = parts[-1].upper() if len(parts) >= 2 and len(parts[-1]) == 2 and parts[-1].isalnum() else ""
    lang = parts[0].lower()
    if region and not lang == "zh":
        return {mk for mk, ml in markets.items()
                if mk.upper() == region and str(ml or "").lower().split("-")[0] == lang}
    cands = {mk for mk, ml in markets.items() if locale_matches(ml, lc)}
    if region:                                   # zh-TW / zh-HK: vùng là tín hiệu thật, ưu tiên đúng vùng
        exact = {mk for mk in cands if mk.upper() == region}
        return exact or (cands if len(cands) == 1 else set())
    return cands if len(cands) == 1 else set()


def cpp_name_markets(name: str, markets: dict[str, str], regex: str = CPP_NAME_MARKET_REGEX) -> set[str]:
    """Mã thị trường ghi trong tên CPP (token khớp `regex` VÀ là mã thị trường đã khai).
    Tên quy về NFC trước khi khớp (áp cho cả mẫu ghi đè ở policy): ở dạng NFD (gõ trên macOS) dấu tách thành ký tự
    kết hợp — không phải chữ cho biên `[^\\W_]` — nên một từ viết hoa có dấu bị cắt thành 2 chữ cái + dấu và nhận
    nhầm thành mã thị trường."""
    try:
        pat = re.compile(regex)
    except re.error:
        return set()
    known = {mk.upper(): mk for mk in markets}
    text = unicodedata.normalize("NFC", str(name or ""))
    return {known[t.upper()] for t in pat.findall(text) if t.upper() in known}


def latest_product_pages(code: str, max_day: date) -> tuple[Optional[Path], Optional[date]]:
    d = paths.asa_raw_dir(code)
    best: tuple[Optional[Path], Optional[date]] = (None, None)
    if not d.exists():
        return best
    pat = re.compile(rf"^{re.escape(M.PRODUCT_PAGES_PREFIX)}{re.escape(code)}_(\d{{4}}-\d{{2}}-\d{{2}})\.csv$")
    for p in d.iterdir():
        m = pat.match(p.name)
        if m:
            day = date.fromisoformat(m.group(1))
            if day <= max_day and (best[1] is None or day > best[1]):
                best = (p, day)
    return best


def load_cpp(code: str, adam: str, *, max_day: date, markets: Optional[dict[str, str]] = None,
             name_regex: Optional[str] = None) -> pd.DataFrame:
    """Bảng CPP CÓ SẴN dùng được: mỗi dòng (cpp_id, market). Nguồn: danh sách Apple Ads thấy được (v1 /product-pages,
    file asa_product_pages_*) giao với manifest App Store Connect (asc_cpp_pull.py: locale + bản duyệt). CPP Apple Ads
    không thấy (state ≠ VISIBLE) bị loại.

    Gán thị trường CHỈ theo tín hiệu thị trường thật (cột `signal`): (1) mã thị trường ghi trong tên CPP
    (`name_regex`, mặc định CPP_NAME_MARKET_REGEX) — có thì dùng đúng các thị trường đó; không có thì (2) locale
    KHÔNG phải locale gốc của app (cpp_base_locales) chỉ ra rõ một thị trường (cpp_locale_markets). Locale gốc dùng
    chung (vd en-US có ở mọi CPP) không bao giờ đủ để gán. Không có tín hiệu → CPP không vào thị trường nào (S7 báo
    thiếu dữ liệu, không gắn mù)."""
    if markets is None:
        markets = dict(_registry().locale_map())
    regex = name_regex or CPP_NAME_MARKET_REGEX
    ads_pages: dict[str, dict] = {}
    pp, _ = latest_product_pages(code, max_day)
    if pp is not None:
        for r in _read_csv(pp).to_dict("records"):
            if _sid(r.get("adam_id")) in ("", str(adam)) and str(r.get("cpp_id") or ""):
                ads_pages[str(r["cpp_id"])] = r
    asc: dict[str, dict] = {}
    mf = paths.asc_cpp_manifest(code)
    if mf.exists():
        try:
            man = json.loads(mf.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            man = {}
        if str(man.get("appId") or adam) == str(adam):
            for pg in man.get("pages") or []:
                approved = any(str(v.get("state") or "").upper() in ("APPROVED", "ACCEPTED", "READY_FOR_SALE")
                               for v in pg.get("versions") or []) or str(pg.get("state") or "").upper() == "VISIBLE"
                if pg.get("id") and approved:
                    asc[str(pg["id"])] = pg
    rows: list[dict] = []
    ids = set(ads_pages) | set(asc) if not ads_pages else set(ads_pages)
    usable = []
    for cid in sorted(ids):
        ap, ac = ads_pages.get(cid), asc.get(cid)
        if ap is not None and str(ap.get("state") or "").upper() not in ("VISIBLE", ""):
            continue
        usable.append((cid, ap, ac, [str(x) for x in ((ac or {}).get("locales") or [])]))
    # locale gốc tính trên TOÀN BỘ CPP của app trong manifest (không chỉ bản đang thấy) — nhiều mẫu hơn, ít nhầm hơn
    base = cpp_base_locales([[str(x) for x in (pg.get("locales") or [])] for pg in asc.values()]
                            or [u[3] for u in usable])
    for cid, ap, ac, locales in usable:
        source = "+".join(s for s, ok in (("apple_ads", ap is not None), ("asc", ac is not None)) if ok)
        name = str((ap or {}).get("name") or (ac or {}).get("name") or "")
        hit = cpp_name_markets(name, markets, regex)
        signal = "name"
        if not hit:
            hit = set().union(*[cpp_locale_markets(lc, markets) for lc in locales if lc.lower() not in base])
            signal = "locale"
        for mk in sorted(hit):
            rows.append({"cpp_id": cid, "name": name, "state": str((ap or {}).get("state") or "APPROVED"),
                         "market": mk, "locales": ";".join(locales), "source": source, "signal": signal})
    return pd.DataFrame(rows, columns=CPP_COLUMNS)


def _incl(d: Any, *keys: str) -> list[str]:
    """Danh sách include/included của một chiều targeting (v1 `include`, v5 `included`)."""
    if not isinstance(d, dict):
        return []
    for k in keys:
        v = d.get(k)
        if isinstance(v, dict):
            for kk in ("include", "included"):
                if isinstance(v.get(kk), list):
                    return [str(x) for x in v[kk]]
    return []


def _excl(d: Any, *keys: str) -> list[str]:
    if not isinstance(d, dict):
        return []
    for k in keys:
        v = d.get(k)
        if isinstance(v, dict):
            for kk in ("exclude", "excluded"):
                if isinstance(v.get(kk), list):
                    return [str(x) for x in v[kk]]
    return []


def audience_from_snapshot(entities: dict[str, M.EntityState], snap: pd.DataFrame) -> pd.DataFrame:
    """Đối tượng từng ad group (JSON targeting của snapshot): khách đã tải app (appDownloader) include/exclude,
    thiết bị; `split` = ad group đã tách khách cũ/mới (có include hoặc exclude appDownloader)."""
    rows: list[dict] = []
    if snap is None or snap.empty or "targeting" not in snap.columns:
        return pd.DataFrame(rows, columns=AUDIENCE_COLUMNS)
    for r in snap[snap["level"].astype(str).str.lower() == "adgroup"].to_dict("records"):
        raw = str(r.get("targeting") or "").strip()
        if not raw:
            continue
        try:
            tg = json.loads(raw)
        except ValueError:
            continue
        cid, agid = _sid(r.get("campaign_id")), _sid(r.get("adgroup_id"))
        es = entities.get(M.EntityRef(M.EntityKind.ADGROUP, cid, agid).key())
        inc = _incl(tg, "appDownloader", "appDownloaders")
        exc = _excl(tg, "appDownloader", "appDownloaders")
        rows.append({"campaign_id": cid, "adgroup_id": agid, "market": (es.market if es else "") or "",
                     "ctype": (es.ctype.value if es else M.CampaignType.UNKNOWN.value),
                     "app_downloader_include": ";".join(inc), "app_downloader_exclude": ";".join(exc),
                     "device": ";".join(_incl(tg, "deviceClass")), "split": bool(inc or exc)})
    return pd.DataFrame(rows, columns=AUDIENCE_COLUMNS)


def control_campaign_types(control: Any) -> dict[str, M.CampaignType]:
    """control.campaign_types → {campaign_id: CampaignType} (config.load_control đã kiểm; khoá '_…' là chú thích;
    giá trị lạ/UNKNOWN/ADVANTAGE bị bỏ — không bao giờ thành loại)."""
    raw = control.get("campaign_types") if isinstance(control, dict) else None
    out: dict[str, M.CampaignType] = {}
    for k, v in (raw.items() if isinstance(raw, dict) else []):
        if str(k).startswith("_") or str(v or "").strip().upper() not in CONTROL_CTYPES:
            continue
        out[_sid(k)] = M.CampaignType(str(v).strip().upper())
    return out


def ctype_source_value(v: Any) -> str:
    """Nguồn loại camp (CtypeSource.value) của MỘT mục Facts.ctype_source — mục là dict {source, …}; chuỗi trần (khuôn
    cũ) vẫn đọc được; thiếu → "none"."""
    if isinstance(v, dict):
        return str(v.get("source") or M.CtypeSource.NONE.value)
    return str(v or M.CtypeSource.NONE.value)


def _classify_camps(meta: dict[str, dict], bundle: M.Bundle, snap: pd.DataFrame, snap_day: Optional[date],
                    snap_source: str, today: date, *, declared: Optional[dict] = None,
                    created: Optional[dict] = None, inference: str = "declared_then_name") -> dict[str, dict]:
    """Phân giải loại từng camp — sửa meta[cid]['ctype'] + meta[cid]['source'] tại chỗ — và trả ctype_source từng camp
    (model.Facts.ctype_source: {name, ctype, source, detail, …}). Thứ tự, kết quả khác UNKNOWN đầu tiên thắng
    (resolve_ctype rồi bậc cấu trúc): khai báo control.campaigns[] (SPEC v3 §C.3) → control.campaign_types (người sửa
    theo id) → máy tạo (STRUCT_CREATED trên sổ) → tên (meta[cid]['ctype'] đã tính: nhãn file / taxonomy / cột ctype
    snapshot) → suy CẤU TRÚC snapshot → UNKNOWN. control.type_inference = "declared_only" dừng sau bậc máy tạo (không
    tên, không cấu trúc). Suy cấu trúc chỉ khi policy classification.structural.enabled, có snapshot CÓ NGÀY (không phải
    bản dựng tạm từ asa_pf_bids) không cũ hơn snapshot_max_age_days, và nạp được brand (diagnose.load_brands); thiếu một
    điều kiện → camp giữ UNKNOWN kèm lý do (fail-closed)."""
    U = M.CampaignType.UNKNOWN
    S = M.CtypeSource
    out: dict[str, dict] = {}
    over = control_campaign_types(getattr(bundle, "control", None))
    decl = declared or {}
    for cid, m in meta.items():
        prev = m["ctype"]                                  # bậc tên (nhãn file / taxonomy / cột ctype snapshot)
        ct, src = resolve_ctype(cid, declared=decl, control_types=over, created=created, inference=inference,
                                name_ctype=prev)
        m["ctype"], m["source"] = ct, src
        if src == S.NONE.value and inference != "declared_only":
            continue                                       # → bậc suy cấu trúc bên dưới
        renamed = f" (theo tên là {prev.value})" if prev not in (U, ct) else ""
        if src == S.DECLARED.value:
            detail = f"control.campaigns[].type = {decl[cid].get('type') or ct.value}" + renamed
        elif src == S.CONTROL.value:
            detail = f"control.campaign_types = {ct.value}" + renamed
        elif src == S.CREATED.value:
            detail = "camp máy tạo (STRUCT_CREATED trên sổ máy)" + renamed
        elif src == S.NAME.value:
            detail = m.get("basis") or ""
        else:
            detail = "chưa khai loại; control.type_inference = declared_only — không suy từ tên / cấu trúc"
        out[cid] = {"name": m["name"], "ctype": ct.value, "source": src, "detail": detail}
    todo = sorted(cid for cid, m in meta.items() if cid not in out)
    if not todo:
        return out
    sc = {**STRUCT_DEFAULTS, **(bundle.p("classification.structural", {}) or {})}
    off = ""
    if not sc.get("enabled"):
        off = "suy theo cấu trúc đang tắt (policy classification.structural.enabled)"
    elif snap_day is None:
        off = f"không có snapshot cài đặt có ngày ({snap_source})"
    elif (today - snap_day).days > int(sc["snapshot_max_age_days"]):
        off = f"snapshot {snap_day} cũ {(today - snap_day).days} ngày (trần {int(sc['snapshot_max_age_days'])})"
    brands = None
    if not off:
        try:
            from asa_autopilot import diagnose as D      # diagnose chỉ import model ở đầu file → không vòng import
            brands = D.load_brands(bundle.product)
        except Exception as e:  # noqa: BLE001 — không nạp được brand = không suy (UNKNOWN)
            off = f"không nạp được brand: {type(e).__name__}: {e}"[:200]
    by_cid: dict[str, list[dict]] = {}
    if not off and snap is not None and not snap.empty:
        for r in snap.to_dict("records"):
            by_cid.setdefault(_sid(r.get("campaign_id")), []).append(r)
    for cid in todo:
        base = {"name": meta[cid]["name"], "ctype": U.value, "source": S.NONE.value}
        if off:
            out[cid] = {**base, "detail": f"chưa phân loại theo tên; {off}"}
            continue
        ct, det = infer_ctype_structural(by_cid.get(cid, []), brands, sc)
        why = det.pop("why", "")
        src = {**base, "ctype": ct.value, "snapshot": snap_day.isoformat() if snap_day else None, **det}
        if ct != U:
            meta[cid]["ctype"], meta[cid]["source"] = ct, S.STRUCTURE.value
            src.update(source=S.STRUCTURE.value,
                       detail=f"suy từ cấu trúc snapshot {snap_day}: {structure_basis(src)}")
        else:
            src["detail"] = (f"chưa phân loại theo tên; cấu trúc snapshot {snap_day}: {why}"
                             + (f" ({structure_basis(src)})" if src.get("shares") else ""))
        out[cid] = src
    return out


def load_facts(bundle: M.Bundle, *, as_of: date, ledger_lines: Optional[list] = None) -> M.Facts:
    """`ledger_lines`: dòng sổ máy ĐÃ kiểm chuỗi băm (run.load_state) — để nhận camp máy tạo (STRUCT_CREATED, bậc
    "created" của loại camp). None = không có sổ (loại camp còn khai báo → control.campaign_types → tên → cấu trúc)."""
    code, adam, org = bundle.product, str(bundle.adam_id), str(bundle.org_id)
    lag = int(bundle.p("global.data_lag_days", 2) or 2)
    today = as_of + timedelta(days=lag)
    start = as_of - timedelta(days=WINDOW_DAYS - 1)
    taxonomy = taxonomy_for(code)
    integ = bundle.policy.get("integrity") or {}
    gates: dict[str, dict] = {}
    cdir = paths.cleaned_dir(code)

    # --- campaign daily: lọc adamId, phát hiện camp lẫn app
    camp = _read_many(sorted(cdir.glob(f"asa_campaign_daily_usd_{code}_*.csv")) if cdir.exists() else [])
    camp = _dedupe(camp, ["date", "campaignId"]) if not camp.empty else camp
    conflict: set[str] = set()
    owned: set[str] = set()
    foreign: set[str] = set()
    if not camp.empty:
        camp["campaignId"] = camp["campaignId"].map(_sid)
        camp["adamId"] = _col(camp, "adamId").map(_sid)
        owned = set(camp.loc[camp["adamId"] == adam, "campaignId"])
        foreign = set(camp.loc[(camp["adamId"] != adam) & (camp["adamId"] != ""), "campaignId"])
        unknown_adam = set(camp.loc[camp["adamId"] == "", "campaignId"])
        conflict = (owned & foreign) | (unknown_adam - owned - foreign)

    # --- snapshot settings
    snap_path, snap_day = latest_snapshot(code, today)
    if snap_path is not None:
        snap = _read_csv(snap_path)
        for c in SNAPSHOT_COLUMNS:
            if c not in snap.columns:
                snap[c] = ""
        snap["campaign_id"] = snap["campaign_id"].map(_sid)
        snap_source = f"snapshot {snap_path.name}"
    else:
        snap = snapshot_from_bids(load_pf_bids(code, adam), code, taxonomy)
        snap_source = "dựng tạm từ asa_pf_bids (không phải snapshot có ngày)"
    if not snap.empty:
        sc = snap[snap["level"].str.lower() == "campaign"]
        s_owned = set(sc.loc[sc["adam_id"].map(_sid) == adam, "campaign_id"])
        s_foreign = set(sc.loc[(sc["adam_id"].map(_sid) != adam) & (sc["adam_id"].map(_sid) != ""), "campaign_id"])
        conflict |= (owned & s_foreign) | (s_owned & foreign)
        owned |= s_owned
        foreign |= s_foreign
    owned -= conflict
    snap = snap[snap["campaign_id"].isin(owned)] if not snap.empty else snap
    entities = entities_from_snapshot(snap) if not snap.empty else {}

    # meta camp: market + ctype (daily trước, snapshot bổ sung). Loại camp — kết quả KHÁC UNKNOWN đầu tiên thắng:
    # control.campaign_types (người sửa, băm cùng control) → nhãn loai_campaign của file ngày → taxonomy tên → cột ctype
    # của snapshot → SUY TỪ CẤU TRÚC snapshot có ngày (infer_ctype_structural; policy classification.structural).
    meta: dict[str, dict] = {}
    if not camp.empty:
        last = camp[camp["campaignId"].isin(owned)].sort_values("date").drop_duplicates("campaignId", keep="last")
        for r in last.to_dict("records"):
            name = str(r.get("campaignName") or "")
            ct = ctype_of(r.get("loai_campaign"), name, taxonomy)
            meta[r["campaignId"]] = {"name": name, "market": str(r.get("market") or "") or market_from_name(name),
                                     "ctype": ct, "basis": name_basis(r.get("loai_campaign"), name, taxonomy)
                                     if ct != M.CampaignType.UNKNOWN else ""}
    for es in entities.values():
        if es.ref.kind == M.EntityKind.CAMPAIGN:
            cid = es.ref.campaign_id
            m = meta.setdefault(cid, {"name": es.name, "market": "", "ctype": M.CampaignType.UNKNOWN, "basis": ""})
            if not m["market"]:
                m["market"] = es.market or market_from_name(es.name) or (es.countries[0] if len(es.countries) == 1
                                                                          else "")
            if m["ctype"] == M.CampaignType.UNKNOWN:
                if es.ctype != M.CampaignType.UNKNOWN:
                    m["ctype"], m["basis"] = es.ctype, "cột ctype của snapshot"
                else:
                    m["ctype"] = ctype_of("", es.name, taxonomy)
                    m["basis"] = name_basis("", es.name, taxonomy) if m["ctype"] != M.CampaignType.UNKNOWN else ""
    # Loại camp (SPEC v3 §C.3 + bản vá 11/11/2026): khai báo control.campaigns[] → control.campaign_types → máy tạo (sổ)
    # → tên (bậc trên) → suy CẤU TRÚC snapshot có ngày → UNKNOWN (_classify_camps; nguồn từng camp ở ctype_source)
    from asa_autopilot import config as _CFG
    try:
        decls = _CFG.campaign_decls(bundle.control or {})
    except (KeyError, TypeError, ValueError) as e:
        raise M.ConfigError(f"control.campaigns không đọc được (chưa qua load_control?): {e}") from e
    infer = _CFG.type_inference(bundle.control or {})
    created_c, created_reg = created_campaigns(ledger_lines, adam_id=adam, org_id=org)
    ctype_source = _classify_camps(meta, bundle, snap, snap_day, snap_source, today, declared=decls,
                                   created=created_c, inference=infer)
    for cid, m in meta.items():
        d, cr = decls.get(cid), created_c.get(cid)
        if d is not None and d.get("market"):
            m["market"] = str(d["market"])                      # khai báo thắng thị trường suy từ tên / dữ liệu
        elif cr is not None and cr.get("market") and not m["market"]:
            m["market"] = str(cr["market"])
    # đồng bộ market/ctype vào entity (con kế thừa camp). Loại khai báo (campaigns[] / campaign_types), máy tạo hoặc suy
    # từ cấu trúc là loại của CẢ camp → đè cả cột ctype (theo tên) của snapshot ở mọi con; khai báo / máy tạo còn ghim
    # thị trường của camp.
    whole_camp = (M.CtypeSource.DECLARED.value, M.CtypeSource.CONTROL.value, M.CtypeSource.CREATED.value,
                  M.CtypeSource.STRUCTURE.value)
    market_pinned = (M.CtypeSource.DECLARED.value, M.CtypeSource.CREATED.value)
    for es in entities.values():
        cid = es.ref.campaign_id
        m = meta.get(cid)
        if m:
            if m["source"] in whole_camp:
                es.ctype = m["ctype"]
                es.market = (m["market"] or es.market or None) if m["source"] in market_pinned \
                    else (es.market or m["market"] or None)
            else:
                es.market = es.market or m["market"] or None
                if es.ctype == M.CampaignType.UNKNOWN:
                    es.ctype = m["ctype"]
            es.ctype_source = (m["source"] if es.ctype == m["ctype"] else
                               (M.CtypeSource.NAME.value if es.ctype != M.CampaignType.UNKNOWN
                                else M.CtypeSource.NONE.value))
        d = decls.get(cid)
        if d is not None:
            if es.ref.kind == M.EntityKind.CAMPAIGN:
                es.mixed, es.key_content = bool(d["mixed"]), d.get("key_content")
            elif es.ref.adgroup_id:
                ag = d["ad_groups"].get(str(es.ref.adgroup_id))
                if ag is not None and es.ref.kind == M.EntityKind.ADGROUP:
                    es.type_override, es.key_content, es.mixed = ag["type_override"], ag.get("key_content"), ag["mixed"]
        own = es.ref.keyword_id if es.ref.kind in (M.EntityKind.KEYWORD, M.EntityKind.NEGATIVE, M.EntityKind.AD) \
            else (es.ref.adgroup_id if es.ref.kind == M.EntityKind.ADGROUP else cid)
        rec = created_reg.get(str(own or ""))
        if rec is not None:
            es.purpose, es.test_id, es.intent_key = rec.get("purpose"), rec.get("test_id"), rec.get("intent_key")
            if es.ref.kind == M.EntityKind.CAMPAIGN and not es.key_content:
                kc = rec.get("key_content") or []
                es.key_content = kc[0] if len(kc) == 1 else None
    kw_index: dict[tuple, str] = {}
    for es in entities.values():
        if es.ref.kind == M.EntityKind.KEYWORD and es.ref.keyword_id:
            kw_index[(es.ref.campaign_id, es.ref.adgroup_id or "", es.ref.text or "",
                      (es.ref.match_type or "").upper())] = es.ref.keyword_id

    def mk(cid: str) -> tuple[str, str]:
        m = meta.get(cid) or {}
        return str(m.get("market") or ""), (m.get("ctype") or M.CampaignType.UNKNOWN).value

    # --- bảng daily dạng dài
    parts: list[pd.DataFrame] = []
    precedent_daily: Any = None
    max_dates: dict[str, Optional[date]] = {}
    currencies: set[str] = set()

    def _window(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df["date"] = _to_date(df["date"])
        return df[(df["date"] >= start) & (df["date"] <= as_of)]

    if not camp.empty:
        c = camp[camp["campaignId"].isin(owned)].copy()
        currencies |= set(x for x in _col(c, "currency") if x)
        c = _num_cols(c, ["impressions", "taps", "installs", "spend"])
        c["date_d"] = _to_date(c["date"])
        max_dates["campaign"] = c["date_d"].max() if len(c) else None
        lo_p = as_of - timedelta(days=PRECEDENT_LOOKBACK_DAYS)
        cp = c[(c["date_d"] >= lo_p) & (c["date_d"] <= as_of)]
        precedent_daily = pd.DataFrame({
            "date": cp["date_d"], "entity_key": cp["campaignId"].map(
                lambda x: M.EntityRef(M.EntityKind.CAMPAIGN, x).key()),
            "spend": cp["spend"], "installs": cp["installs"]}).reset_index(drop=True)
        c = _window(c)
        mt = c["campaignId"].map(mk)
        parts.append(pd.DataFrame({
            "date": c["date"], "level": "campaign",
            "entity_key": c["campaignId"].map(lambda x: M.EntityRef(M.EntityKind.CAMPAIGN, x).key()),
            "campaign_id": c["campaignId"], "adgroup_id": "", "keyword_id": "", "keyword": "", "match_type": "",
            "market": mt.map(lambda t: t[0]), "ctype": mt.map(lambda t: t[1]),
            "impressions": c["impressions"], "taps": c["taps"], "installs": c["installs"], "spend": c["spend"]}))
    else:
        max_dates["campaign"] = None

    ag = _read_many(sorted(cdir.glob(f"asa_adgroup_daily_usd_{code}_*.csv")) if cdir.exists() else [])
    if not ag.empty:
        ag["campaignId"] = ag["campaignId"].map(_sid)
        ag["adGroupId"] = ag["adGroupId"].map(_sid)
        ag = _dedupe(ag, ["date", "adGroupId"])
        ag = ag[ag["campaignId"].isin(owned)].copy()
        currencies |= set(x for x in _col(ag, "currency") if x)
        ag = _num_cols(ag, ["impressions", "taps", "installs", "spend"])
        max_dates["adgroup"] = _to_date(ag["date"]).max() if len(ag) else None
        ag = _window(ag)
        mt = ag["campaignId"].map(mk)
        parts.append(pd.DataFrame({
            "date": ag["date"], "level": "adgroup",
            "entity_key": [M.EntityRef(M.EntityKind.ADGROUP, c_, a_).key() for c_, a_ in
                           zip(ag["campaignId"], ag["adGroupId"])],
            "campaign_id": ag["campaignId"], "adgroup_id": ag["adGroupId"], "keyword_id": "", "keyword": "",
            "match_type": "", "market": mt.map(lambda t: t[0]), "ctype": mt.map(lambda t: t[1]),
            "impressions": ag["impressions"], "taps": ag["taps"], "installs": ag["installs"], "spend": ag["spend"]}))
    else:
        max_dates["adgroup"] = None

    kw = _read_many(sorted(cdir.glob(f"asa_api_keywords_{code}_*.csv")) if cdir.exists() else [])
    if not kw.empty:
        kw["campaignId"] = kw["campaignId"].map(_sid)
        kw["adGroupId"] = kw["adGroupId"].map(_sid)
        kw["kw_norm"] = kw["keyword"].map(norm_text)
        kw["matchType"] = _col(kw, "matchType").astype(str).str.upper()
        if "keywordId" not in kw.columns:
            kw["keywordId"] = ""
        kw["keywordId"] = kw["keywordId"].map(_sid)
        kw = _dedupe(kw, ["date", "campaignId", "adGroupId", "kw_norm", "matchType"])
        if "orgId" in kw.columns:
            kw = kw[(kw["orgId"].map(_sid) == org) | (kw["orgId"].map(_sid) == "")]
        kw = kw[kw["campaignId"].isin(owned)].copy()
        currencies |= set(x for x in _col(kw, "currency") if x)
        kw = _num_cols(kw, ["impressions", "taps", "installs", "spend"])
        max_dates["keyword"] = _to_date(kw["date"]).max() if len(kw) else None
        kw = _window(kw)
        kids = [k or kw_index.get((c_, a_, t_, m_), "") for k, c_, a_, t_, m_ in
                zip(kw["keywordId"], kw["campaignId"], kw["adGroupId"], kw["kw_norm"], kw["matchType"])]
        kw["keywordId"] = kids
        keys = [M.EntityRef(M.EntityKind.KEYWORD, c_, a_, k_ or None, t_, m_ or None).key() for c_, a_, k_, t_, m_ in
                zip(kw["campaignId"], kw["adGroupId"], kw["keywordId"], kw["kw_norm"], kw["matchType"])]
        mt = kw["campaignId"].map(mk)
        parts.append(pd.DataFrame({
            "date": kw["date"], "level": "keyword", "entity_key": keys, "campaign_id": kw["campaignId"],
            "adgroup_id": kw["adGroupId"], "keyword_id": kw["keywordId"], "keyword": kw["kw_norm"],
            "match_type": kw["matchType"], "market": mt.map(lambda t: t[0]), "ctype": mt.map(lambda t: t[1]),
            "impressions": kw["impressions"], "taps": kw["taps"], "installs": kw["installs"], "spend": kw["spend"]}))
    else:
        max_dates["keyword"] = None
    daily = pd.concat(parts, ignore_index=True) if parts else _empty(DAILY_COLUMNS)
    daily = daily[DAILY_COLUMNS].reset_index(drop=True) if len(daily) else _empty(DAILY_COLUMNS)

    # --- search term
    st = _read_many(_pf_files("searchterms", code))
    if not st.empty:
        if "adamId" in st.columns:
            st = st[st["adamId"].map(_sid) == adam]
        if "app_code" in st.columns:
            st = st[(st["app_code"] == code) | (st["app_code"] == "")]
        st = st.copy()
        st["campaignId"] = st["campaignId"].map(_sid)
        st = st[st["campaignId"].isin(owned)]
        for c in ("adGroupId", "keywordId"):
            st[c] = _col(st, c).map(_sid)
        st["searchTermText"] = _col(st, "searchTermText").map(norm_text)
        st = _dedupe(st, ["period_start", "adGroupId", "keywordId", "searchTermText",
                          "searchTermSource"] if "searchTermSource" in st.columns else
                     ["period_start", "adGroupId", "keywordId", "searchTermText"])
        st = _num_cols(st, ["impressions", "taps", "totalInstalls", "localSpend"])
        st["period_start"] = _to_date(st["period_start"])
        st = st[(st["period_start"] >= start) & (st["period_start"] <= as_of)]
        mt = st["campaignId"].map(mk)
        searchterms = pd.DataFrame({
            "date": st["period_start"], "period_start": st["period_start"], "campaign_id": st["campaignId"],
            "adgroup_id": st["adGroupId"], "keyword_id": st["keywordId"],
            "keyword": _col(st, "keyword").map(norm_text),
            "match_type": _col(st, "matchType").astype(str).str.upper(),
            "search_term": st["searchTermText"],
            "source": _col(st, "searchTermSource").astype(str).str.upper(),
            "market": [str(m_) or mk(c_)[0] for m_, c_ in zip(_col(st, "market"),
                                                              st["campaignId"])],
            "ctype": mt.map(lambda t: t[1]), "impressions": st["impressions"], "taps": st["taps"],
            "installs": st["totalInstalls"], "spend": st["localSpend"]}).reset_index(drop=True)
        currencies |= set(x for x in _col(st, "currency") if x)
    else:
        searchterms = _empty(ST_COLUMNS)

    # --- SOV
    sv = _read_many(_pf_files("sov", code))
    if not sv.empty:
        if "adamId" in sv.columns:
            sv = sv[sv["adamId"].map(_sid) == adam]
        if "app_code" in sv.columns:
            sv = sv[(sv["app_code"] == code) | (sv["app_code"] == "")]
        sv = sv.copy()
        sv["searchTerm"] = sv["searchTerm"].map(norm_text)
        sv = _dedupe(sv, ["date", "countryOrRegion", "searchTerm"])
        sv = _num_cols(sv, ["searchPopularity", "lowImpressionShare", "highImpressionShare"])
        sv["date"] = _to_date(sv["date"])
        sv = sv[(sv["date"] >= start) & (sv["date"] <= today)]
        sov = pd.DataFrame({"date": sv["date"], "market": sv["countryOrRegion"].astype(str).str.upper(),
                            "search_term": sv["searchTerm"], "popularity": sv["searchPopularity"],
                            "share_low": sv["lowImpressionShare"], "share_high": sv["highImpressionShare"],
                            "share_mid": (sv["lowImpressionShare"] + sv["highImpressionShare"]) / 2.0}
                           ).reset_index(drop=True)
    else:
        sov = _empty(SOV_COLUMNS)

    # --- change history
    bot_ids = {str(x) for x in (bundle.p("global.bot_user_ids", []) or [])}
    bot_ids |= {str(x) for x in (bundle.control.get("bot_user_ids", []) or [])}
    adir = paths.asa_raw_dir(code)
    ch_files = sorted(p for p in adir.glob(f"asa_change_history_*_{code}_*.csv")) if adir.exists() else []
    ch_files = [p for p in ch_files if name_has_code(p, code)]
    # Tên file = ngày của thay đổi CUỐI (không phải ngày đã kéo tới): chỉ để chẩn đoán. Cổng dùng độ phủ đã chứng minh.
    ch_last = max((file_end_date(p) for p in ch_files), default=None)
    # Độ phủ phải LIỀN MẠCH qua cửa sổ đóng băng vì người sửa (human_freeze_days dài nhất): lỗ trong cửa sổ đó = sửa
    # tay có thể bị bỏ sót → máy ghi đè quyết định người vừa đưa ra
    hf = bundle.p("human_freeze_days", {}) or {}
    depth = max([int(v) for v in (hf.values() if isinstance(hf, dict) else [])
                 if isinstance(v, (int, float)) and not isinstance(v, bool)] or [0])
    ch_end, ch_src = change_history_coverage(org, ch_files,
                                             need_from=(today - timedelta(days=depth)) if depth > 0 else None)
    ch = _read_many(ch_files)
    if not ch.empty:
        for c in ("campaign_id", "ad_group_id", "entity_id", "adam_id"):
            ch[c] = _col(ch, c).map(_sid)
        if "product" in ch.columns:
            ch = ch[(ch["product"] == code) | (ch["product"] == "")]
        ch = ch[((ch["adam_id"] == adam) | (ch["adam_id"] == "")) & ch["campaign_id"].isin(owned)]
        keys = ["detail_id", "field"] if "detail_id" in ch.columns else ["transaction_id", "entity_id", "field"]
        ch = _dedupe(ch, keys).copy()
        ts = pd.to_datetime(ch["event_ts_utc"], errors="coerce", utc=True)
        ch = ch.assign(_ts=ts)
        ch = ch[ch["_ts"].notna()]
        # budget BUD-1: giữ dài (PRECEDENT_LOOKBACK_DAYS) cho cổng tiền lệ; bảng `changes` vẫn cắt như cũ ở dưới
        ch = ch[ch["_ts"].dt.date >= min(start - timedelta(days=WINDOW_DAYS),
                                         as_of - timedelta(days=PRECEDENT_LOOKBACK_DAYS))]

        def ekey(r: dict) -> str:
            et = str(r.get("entity_type") or "")
            cid, agid, eid = r["campaign_id"], r["ad_group_id"], r["entity_id"]
            if et == "Campaign":
                return M.EntityRef(M.EntityKind.CAMPAIGN, cid).key()
            if et == "AdGroup":
                return M.EntityRef(M.EntityKind.ADGROUP, cid, eid or agid).key()
            kind = {"Keyword": M.EntityKind.KEYWORD, "NegativeKeyword": M.EntityKind.NEGATIVE,
                    "Ad": M.EntityKind.AD}.get(et)
            if kind is None:
                return f"C:{cid}" + (f"/A:{agid}" if agid else "") + f"/?:{eid}"
            return M.EntityRef(kind, cid, agid or None, eid or None).key()

        recs = ch.to_dict("records")
        changes = pd.DataFrame({
            "ts": [r["_ts"].to_pydatetime() for r in recs],
            "date": [r["_ts"].date() for r in recs],
            "entity_type": [str(r.get("entity_type") or "") for r in recs],
            "entity_key": [ekey(r) for r in recs],
            "campaign_id": [r["campaign_id"] for r in recs], "adgroup_id": [r["ad_group_id"] for r in recs],
            "entity_id": [r["entity_id"] for r in recs],
            "field": [CHANGE_FIELD_MAP.get(str(r.get("field") or ""), str(r.get("field") or "")) for r in recs],
            "field_raw": [str(r.get("field") or "") for r in recs],
            "old_value": [r.get("old_value", "") for r in recs], "new_value": [r.get("new_value", "") for r in recs],
            "user_type": [str(r.get("user_type") or "") for r in recs],
            "modified_by": [_sid(r.get("modified_by")) for r in recs],
            "is_bot": [_sid(r.get("modified_by")) in bot_ids for r in recs]},
            columns=CHANGE_COLUMNS).sort_values("ts").reset_index(drop=True)
        long_ch = changes
        precedent_changes = long_ch[long_ch["entity_type"].astype(str).str.lower() == "campaign"
                                    ].reset_index(drop=True)
        changes = long_ch[long_ch["date"] >= start - timedelta(days=WINDOW_DAYS)].reset_index(drop=True)
    else:
        changes = _empty(CHANGE_COLUMNS)
        precedent_changes = _empty(CHANGE_COLUMNS)

    # --- productPerf iOS: KHÔNG đọc ở lượt hằng ngày (chất lượng chấm 1 lần/tuần — quality.py + run.py quality-weekly;
    #     cổng "quality_week" do quality.for_run gắn vào integrity khi lập kế hoạch)
    perf = _empty(PERF_COLUMNS)
    fp = paths.file_prefix(code)

    # --- User Ads iOS
    uframes = []
    for y in range(start.year, today.year + 1):
        d = paths.busmetrics_dir(code, y)
        if not d.exists():
            continue
        pat = re.compile(rf"^{re.escape(fp)}busMetrics_([A-Za-z0-9]+)_iOS_Q\d_{y}\.csv$")
        for p in sorted(d.iterdir()):
            m = pat.match(p.name)
            if not m:
                continue
            df = _read_csv(p)
            if df.empty or "User Ads" not in df.columns or "Date" not in df.columns:
                continue
            uframes.append(pd.DataFrame({"date": _to_date(df["Date"]), "market": m.group(1).upper(),
                                         "user_ads": pd.to_numeric(df["User Ads"], errors="coerce")}))
    if uframes:
        user_ads = pd.concat(uframes, ignore_index=True)
        user_ads = user_ads[user_ads["date"].notna() & (user_ads["date"] >= start) & (user_ads["date"] <= today)]
        user_ads = user_ads.drop_duplicates(["date", "market"], keep="last").reset_index(drop=True)
    else:
        user_ads = _empty(USER_ADS_COLUMNS)

    # --- từ khoá app anh em cùng org
    sib_ok, sib_detail = True, "không có app khác cùng org"
    try:
        from asa_autopilot import account_state
        sibling_kw = account_state.sibling_keywords(org, code)
        if len(sibling_kw):
            sib_detail = f"{len(sibling_kw)} từ khoá app anh em"
    except Exception as e:  # noqa: BLE001 — thiếu bảng chồng lấn = không được tăng
        sibling_kw = _empty(SIBLING_COLUMNS)
        sib_ok, sib_detail = False, f"không đọc được từ khoá app anh em: {type(e).__name__}: {e}"

    # --- coverage
    coverage: dict[str, Any] = {}
    cov_ok, cov_detail = False, "thiếu sổ độ phủ _pull_coverage.json"
    cf = paths.coverage_file(code)
    if cf.exists():
        try:
            cv = (json.loads(cf.read_text(encoding="utf-8-sig")).get(code) or {}).get("asa")
        except Exception as e:  # noqa: BLE001
            cv, cov_detail = None, f"không đọc được sổ độ phủ: {e}"
        if isinstance(cv, dict):
            end = str((cv.get("window") or {}).get("end") or "")
            ok = (str(cv.get("status", "")).upper() == "OK" and int(_f(cv.get("days_missing")) or 0) == 0
                  and cv.get("reportable", True) is not False and end >= as_of.isoformat())
            coverage["asa"] = {"ok": ok, "last_date": end or None,
                               "detail": f"status={cv.get('status')} days_missing={cv.get('days_missing')} end={end}"}
            cov_ok, cov_detail = ok, coverage["asa"]["detail"]
        elif cv is None and cov_detail.startswith("thiếu"):
            cov_detail = "sổ độ phủ không có mục asa của sản phẩm"
    for k, v in max_dates.items():
        coverage[f"daily_{k}"] = {"ok": v is not None and v >= as_of, "last_date": v.isoformat() if v else None,
                                  "detail": ""}

    # --- cổng toàn vẹn
    lag_bad = [k for k, v in max_dates.items() if v is None or v < as_of]
    gates["daily"] = _gate(not lag_bad, "đủ tới " + as_of.isoformat() if not lag_bad
                           else "thiếu/chậm: " + ", ".join(f"{k}→{max_dates[k]}" for k in lag_bad))
    if integ.get("require_coverage_ok", True):
        gates["coverage"] = _gate(cov_ok, cov_detail)
    max_age = int(integ.get("snapshot_max_age_days", 1))
    if snap_day is None:
        gates["snapshot"] = _gate(False, "không có snapshot cài đặt có ngày; " + snap_source)
    else:
        age = (today - snap_day).days
        gates["snapshot"] = _gate(age <= max_age, f"snapshot {snap_day} ({age} ngày; trần {max_age})")
    ch_lag = int(integ.get("change_history_max_lag_days", 2))
    gates["change_history"] = _gate(ch_end is not None and (today - ch_end).days <= ch_lag,
                                    f"change history phủ tới {ch_end} (trần trễ {ch_lag} ngày) — {ch_src}; "
                                    f"thay đổi cuối trong tên file {ch_last}")
    gates["change_history"]["covered_to"] = ch_end.isoformat() if ch_end else None
    gates["change_history"]["last_change"] = ch_last.isoformat() if ch_last else None
    gates["adam"] = _gate(not conflict, "mọi camp thuộc adamId sản phẩm" if not conflict
                          else f"camp lẫn/không rõ adamId đã loại: {sorted(conflict)[:10]}")
    gates["adam"]["excluded"] = sorted(conflict)    # đủ danh sách — đối soát A7 chỉ coi camp TRONG đây là "đã giải thích"
    snap_cur = {es.currency for es in entities.values() if es.currency}
    bad_cur = sorted((currencies | snap_cur) - {bundle.currency})
    gates["currency"] = _gate(not bad_cur, f"tiền tệ {bundle.currency}" if not bad_cur
                              else f"lệch tiền tệ: {bad_cur}")
    gates["siblings"] = _gate(sib_ok, sib_detail)
    # Định nghĩa install của KPI phải được NGƯỜI chốt trong control (cột `installs` của Apple gồm view-through + tải
    # lại). Chưa chốt / chọn cột engine chưa đọc được ở mọi cấp → cổng trượt → chỉ phanh/giảm, không tăng chi.
    im = (bundle.control or {}).get("install_metric")
    gates["install_metric"] = _gate(im in SUPPORTED_INSTALL_METRICS,
                                    f"định nghĩa install = {im}" if im in SUPPORTED_INSTALL_METRICS else
                                    ("control.install_metric chưa chốt (installs | …) — cột `installs` gồm cả "
                                     "view-through và tải lại" if not im else
                                     f"install_metric={im!r} chưa được engine hỗ trợ ở mọi cấp "
                                     f"(hỗ trợ: {', '.join(SUPPORTED_INSTALL_METRICS)})"))
    integrity: dict[str, Any] = dict(gates)
    integrity["_ok"] = all(g["ok"] for g in gates.values())
    # Cổng RIÊNG cho luật đổi khung dựa search term (S1–S4): không vào _ok (luật số vẫn chạy), nhưng thiếu/cũ thì
    # structure bỏ các luật đó — "0 dòng" do thiếu dữ liệu không được đọc thành "0 search term".
    st_last = searchterms["date"].max() if len(searchterms) else None
    st_ok = st_last is not None and st_last >= as_of - timedelta(days=SEARCHTERM_MAX_LAG_DAYS)
    integrity["searchterms"] = _gate(st_ok, f"search term tới {st_last} (cần ≥ {as_of - timedelta(days=SEARCHTERM_MAX_LAG_DAYS)})")
    integrity["searchterms"]["advisory"] = True

    try:
        cpp = load_cpp(code, adam, max_day=today, name_regex=bundle.p("structure.cpp.name_market_regex", None))
    except Exception:  # noqa: BLE001 — thiếu CPP chỉ làm S7 bỏ qua (diag A13)
        cpp = pd.DataFrame(columns=CPP_COLUMNS)
    audience = audience_from_snapshot(entities, snap)
    return M.Facts(product=code, as_of=as_of, org_id=org, adam_id=adam, currency=bundle.currency,
                   entities=entities, daily=daily, searchterms=searchterms, sov=sov, changes=changes, perf=perf,
                   user_ads=user_ads, sibling_kw=sibling_kw, snapshot_date=snap_day, coverage=coverage,
                   integrity=integrity, cpp=cpp, audience=audience,
                   campaign_ctype={cid: m["ctype"].value for cid, m in meta.items()},
                   ctype_source=ctype_source, created=dict(created_reg),
                   precedent_daily=precedent_daily, precedent_changes=precedent_changes)
