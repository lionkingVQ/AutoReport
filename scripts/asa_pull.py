#!/usr/bin/env python3
"""Pull keyword-level Apple Ads (Apple Search Ads) reports via API v5.

OAuth / auth source:
  config/asa-api-credentials.json
  config/asa-api-private-key.pem

CLI:
  python scripts/asa_pull.py --fetch-orgid
  python scripts/asa_pull.py --period 2026-05
  python scripts/asa_pull.py --start 2026-05-31 --end 2026-06-29 --out scratch.csv
  python scripts/asa_pull.py --campaign-daily --start 2026-06-01 --end 2026-07-04
  python scripts/asa_pull.py --adgroup-daily --start 2026-06-01 --end 2026-07-04 --project MA
  python scripts/asa_pull.py --impression-share --start 2026-05-01 --end 2026-06-28 --out scratch.csv

Default production output:
  Raw Data/UA/Paid Ads/Cleaned/asa_api_keywords_<period>.csv

Notes:
  - The script never prints the private key or full bearer token.
  - API errors include HTTP status and response body for reproducible debugging.
  - CSV rows are flattened to one row per date x campaign x ad group x keyword.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import io
import json
import re
import sys
import time
import zipfile
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable, Sequence

import jwt
import requests

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field, project_field_or_none, project_code  # noqa: E402
from paid_coverage import check_day_coverage, daily_from_rows  # noqa: E402
from product import file_prefix, focus, product_info_dir, raw_dir  # noqa: E402

UTC = timezone.utc   # = datetime.UTC (chỉ có từ 3.11) — chạy được cả Python 3.10 (MAC-REAL-3)



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]


def _default_config_for(code: str) -> Path:
    """Chìa Apple Ads của SẢN PHẨM đang xét — `asa_credentials` trong config/projects.json.

    Không khai = dùng chìa chung của danh mục. Sản phẩm có TÀI KHOẢN Apple Ads riêng (org
    khác) bắt buộc phải khai, vì mỗi tài khoản là một cặp khoá riêng: lấy nhầm chìa thì
    token ký được nhưng `X-AP-Context` trỏ org không thuộc chìa đó -> API trả rỗng, và
    "rỗng" trông y hệt "tài khoản không chi đồng nào".
    """
    from registry import project  # noqa: PLC0415

    rel = (project(code) or {}).get("asa_credentials")
    return (ROOT / str(rel)) if rel else (ROOT / "config" / "asa-api-credentials.json")


def credentials_for_codes(codes: Iterable[str]) -> Path:
    """Chìa Apple Ads ĐỌC chung cho một NHÓM mã sản phẩm (vd `--apps` của asa_portfolio_pull.py).

    Mỗi mã giải đúng như `_default_config_for` (`asa_credentials` trong config/projects.json, không khai = chìa
    chung). Một lượt gọi API chỉ mang một chìa, nên các mã trỏ chìa KHÁC nhau → SystemExit nêu rõ từng chìa ← mã
    (không đoán, không lấy chìa của mã đầu): chìa sai org vẫn ký được token nhưng Apple trả 403 hoặc rỗng."""
    by: dict[Path, list[str]] = {}
    for c in codes:
        by.setdefault(_default_config_for(c), []).append(c)
    if not by:
        raise SystemExit("Chưa có mã sản phẩm nào để chọn chìa Apple Ads.")
    if len(by) > 1:
        def _rel(p: Path) -> str:
            try:
                return p.relative_to(ROOT).as_posix()
            except ValueError:
                return str(p)
        raise SystemExit("Các app đã chọn dùng chìa Apple Ads khác nhau: "
                         + "; ".join(f"{_rel(p)} ← {','.join(cs)}" for p, cs in sorted(by.items(), key=lambda kv: str(kv[0])))
                         + ". Chạy riêng từng nhóm chìa (mỗi tài khoản Apple Ads một lượt) hoặc truyền --config.")
    return next(iter(by))


DEFAULT_CONFIG = _default_config_for(PROJECT)
DATA_CLEANED_DIR = raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT)
ASO_APPLE_ADS_DIR = raw_dir("UA", "ASO", "Apple Ads", code=PROJECT)
BASE_URL = "https://api.searchads.apple.com/api/v5"
TOKEN_URL = "https://appleid.apple.com/auth/oauth2/token"
TOKEN_AUDIENCE = "https://appleid.apple.com"
TOKEN_SCOPE = "searchadsorg"
DEFAULT_KEYWORD_RECOMMENDATION_ADAM_ID = project_field("asa_adam_id")
DEFAULT_KEYWORD_RECOMMENDATION_STOREFRONT = "NP"
DEFAULT_KEYWORD_RECOMMENDATION_SEED_FILE = product_info_dir("aso-keyword-seed-np.txt", code=PROJECT)
DEFAULT_IMPRESSION_SHARE_ADAM_ID = project_field("asa_adam_id")
# Nước mặc định cho --impression-share = thị trường ĐẦU TIÊN khai trong `markets` của sản phẩm
# (bản cũ gõ cứng "JP" — sản phẩm không chạy ở JP gọi thiếu --country là kéo nhầm nước).
DEFAULT_IMPRESSION_SHARE_COUNTRY = str((project_field_or_none("markets") or ["US"])[0]).upper()
DEFAULT_IMPRESSION_SHARE_ORG_ID = project_field("asa_org_id")


def _project_name_substrings() -> dict:
    """Chuỗi nhận diện tên campaign theo dự án — đọc config/projects.json."""
    import json as _json

    try:
        cfg = _json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    return {
        code: {s.lower() for s in (p.get("campaign_name_substrings") or [])}
        for code, p in (cfg.get("projects") or {}).items()
    }


PROJECT_NAME_SUBSTRINGS = _project_name_substrings()


def _project_adam_ids() -> dict:
    """Mã sản phẩm -> mã app Apple (adamId) — đọc config/projects.json.

    Tên campaign là quy ước của người đặt, adamId là sự thật của Apple. Lọc chỉ theo tên thì
    campaign không theo quy ước sẽ bị bỏ im lặng (đã mắc với HKR: file rỗng dù có chi tiêu).
    """
    import json as _json

    try:
        cfg = _json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return {}
    out = {}
    for code, prj in (cfg.get("projects") or {}).items():
        adam = (prj or {}).get("asa_adam_id")
        if adam:
            out[code] = str(adam)
    return out


PROJECT_ADAM_IDS = _project_adam_ids()


def project_adam_id_set(projects) -> set:
    """Tập adamId của các mã sản phẩm đang lọc (rỗng nếu không mã nào khai adamId)."""
    if not projects:
        return set()
    return {PROJECT_ADAM_IDS[c] for c in projects if c in PROJECT_ADAM_IDS}

IMPRESSION_SHARE_FIELDS = [
    "period_start",
    "countryOrRegion",
    "adamId",
    "appName",
    "searchTerm",
    "searchPopularity",
    "lowImpressionShare",
    "highImpressionShare",
    "rank",
    "impressions",
    "taps",
    "installs",
]
STOREFRONT_FIELDS = [
    "pulled_at",
    "countryOrRegion",
    "name",
    "supportedLanguageCodes",
    "supportedLanguages",
    "raw_json_field_names",
    "raw_json",
]
KEYWORD_RECOMMENDATION_FIELDS = [
    "pulled_at",
    "storefront",
    "seed_keyword",
    "suggested_keyword",
    "popularity_or_volume",
    "matchtype",
    "raw_json_field_names",
    "endpoint",
    "raw_json",
]
CSV_FIELDS = [
    "date",
    "orgId",
    "campaignId",
    "campaignName",
    "adGroupId",
    "keyword",
    "matchType",
    "impressions",
    "taps",
    "installs",
    "spend",
    "currency",
    "avgCPT",
    "avgCPA",
    "ttr",
    "conversionRate",
]
INSTALL_SPLIT_FIELDS = [
    "tapInstalls",
    "viewInstalls",
    "tapNewDownloads",
    "tapRedownloads",
    "totalNewDownloads",
    "totalRedownloads",
]
CAMPAIGN_DAILY_FIELDS = [
    "date",
    "campaignId",
    "campaignName",
    "adamId",
    "market",
    "loai_campaign",
    "impressions",
    "taps",
    "installs",
    "spend",
    "currency",
    *INSTALL_SPLIT_FIELDS,
]
ADGROUP_DAILY_FIELDS = [
    "date",
    "campaignId",
    "campaignName",
    "adGroupId",
    "adGroupName",
    "market",
    "loai_campaign",
    "impressions",
    "taps",
    "installs",
    "spend",
    "currency",
    *INSTALL_SPLIT_FIELDS,
]
CAMPAIGN_CONFIG_FIELDS = [
    "id",
    "name",
    "dailyBudgetAmount",
    "budgetAmount",
    "biddingStrategy",
    "billingEvent",
    "status",
    "servingStatus",
    "displayStatus",
    "countriesOrRegions",
    "supplySources",
    "creationTime",
    "modificationTime",
    "startTime",
    "endTime",
]
DEEP_ADGROUP_FIELDS = [
    "adGroupId",
    "adGroupName",
    "status",
    "servingStatus",
    "defaultBidAmount",
    "cpaGoal",
    "biddingStrategy",
    "pricingModel",
    "automatedKeywordsOptIn",
    "startTime",
    "modificationTime",
]
DEEP_KEYWORD_CONFIG_FIELDS = [
    "adGroupId",
    "adGroupName",
    "keywordId",
    "text",
    "matchType",
    "status",
    "bidAmount",
    "modificationTime",
    "creationTime",
]
DEEP_METRIC_FIELDS = [
    "impressions",
    "taps",
    "ttr",
    "localSpend",
    "avgCPT",
    "tapInstalls",
    "totalInstalls",
    "viewInstalls",
    "tapNewDownloads",
    "tapRedownloads",
    "totalNewDownloads",
    "totalRedownloads",
    "tapInstallRate",
    "totalInstallRate",
    "tapInstallCPI",
    "totalAvgCPI",
]
DEEP_CAMPAIGN_DAILY_FIELDS = ["date", *DEEP_METRIC_FIELDS]
DEEP_ADGROUP_DAILY_FIELDS = ["date", "adGroupId", "adGroupName", *DEEP_METRIC_FIELDS]
DEEP_KEYWORD_DAILY_FIELDS = [
    "date",
    "adGroupId",
    "keyword",
    "matchType",
    "metadata.bidAmount",
    *DEEP_METRIC_FIELDS,
]
DEEP_OUTPUT_NAMES = {
    "config": "jp_cat_config.json",
    "adgroups": "jp_cat_adgroups.csv",
    "keywords": "jp_cat_keywords.csv",
    "daily_campaign": "jp_cat_daily_campaign.csv",
    "daily_adgroup": "jp_cat_daily_adgroup.csv",
    "daily_keyword": "jp_cat_daily_keyword.csv",
}


class AsaApiError(RuntimeError):
    """HTTP/API error with enough context for a Claude handoff."""

    def __init__(self, step: str, method: str, url: str, status_code: int, body: str):
        self.step = step
        self.method = method
        self.url = url
        self.status_code = status_code
        self.body = body
        super().__init__(
            f"{step} failed: HTTP {status_code} for {method} {url}\n"
            f"Response body:\n{body}"
        )


@dataclass
class AsaConfig:
    client_id: str
    team_id: str
    key_id: str
    org_id: str
    private_key_path: Path
    config_path: Path


@dataclass
class AccessToken:
    value: str
    expires_at: float


def log(message: str) -> None:
    print(message, flush=True)


def load_config(config_path: Path) -> AsaConfig:
    config_path = config_path.resolve()
    raw = json.loads(config_path.read_text(encoding="utf-8"))
    missing = [
        key
        for key in ("clientId", "teamId", "keyId", "private_key_path")
        if not raw.get(key)
    ]
    if missing:
        raise SystemExit(f"Missing required config field(s): {', '.join(missing)}")

    private_key_path = Path(raw["private_key_path"])
    if not private_key_path.is_absolute():
        private_key_path = ROOT / private_key_path
    if not private_key_path.exists():
        raise SystemExit(f"Private key file not found: {private_key_path}")

    return AsaConfig(
        client_id=str(raw["clientId"]),
        team_id=str(raw["teamId"]),
        key_id=str(raw["keyId"]),
        org_id=str(raw.get("orgId") or ""),
        private_key_path=private_key_path,
        config_path=config_path,
    )


def write_org_id(config_path: Path, org_id: str) -> None:
    """Write only the orgId value back to the JSON config when the key exists."""
    text = config_path.read_text(encoding="utf-8")
    pattern = r'("orgId"\s*:\s*")([^"]*)(")'
    replacement = rf"\g<1>{org_id}\g<3>"
    new_text, count = re.subn(pattern, replacement, text, count=1)
    if count == 0:
        raw = json.loads(text)
        raw["orgId"] = org_id
        new_text = json.dumps(raw, indent=2, ensure_ascii=False) + "\n"
    if new_text != text:
        config_path.write_text(new_text, encoding="utf-8")


def make_client_secret(config: AsaConfig) -> str:
    now = int(time.time())
    headers = {"alg": "ES256", "kid": config.key_id, "typ": "JWT"}
    payload = {
        "sub": config.client_id,
        "aud": TOKEN_AUDIENCE,
        "iss": config.team_id,
        "iat": now,
        "exp": now + 86400,
    }
    private_key = config.private_key_path.read_text(encoding="utf-8")
    return jwt.encode(payload, private_key, algorithm="ES256", headers=headers)


def compact_body(response: requests.Response) -> str:
    text = response.text or ""
    if len(text) > 5000:
        return text[:5000] + "\n...[truncated]"
    return text


def parse_json_response(response: requests.Response, step: str) -> Any:
    try:
        return response.json()
    except ValueError as exc:
        raise AsaApiError(
            step,
            response.request.method,
            response.url,
            response.status_code,
            compact_body(response),
        ) from exc


class AppleAdsClient:
    def __init__(self, config: AsaConfig, timeout: int = 90):
        self.config = config
        self.timeout = timeout
        self.session = requests.Session()
        self.token: AccessToken | None = None

    def obtain_token(self) -> AccessToken:
        client_secret = make_client_secret(self.config)
        response = self.session.post(
            TOKEN_URL,
            data={
                "grant_type": "client_credentials",
                "client_id": self.config.client_id,
                "client_secret": client_secret,
                "scope": TOKEN_SCOPE,
            },
            headers={
                "Host": "appleid.apple.com",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            timeout=self.timeout,
        )
        if response.status_code >= 400:
            raise AsaApiError(
                "oauth_token",
                "POST",
                TOKEN_URL,
                response.status_code,
                compact_body(response),
            )
        data = parse_json_response(response, "oauth_token")
        access_token = data.get("access_token")
        if not access_token:
            raise RuntimeError(f"oauth_token response missing access_token: {data}")
        expires_in = int(data.get("expires_in") or 3600)
        # Refresh early so long campaign loops do not hit expiry mid-page.
        self.token = AccessToken(access_token, time.time() + max(60, expires_in - 120))
        log(f"Token OK (expires_in={expires_in}s)")
        return self.token

    def ensure_token(self) -> str:
        if self.token is None or time.time() >= self.token.expires_at:
            self.obtain_token()
        assert self.token is not None
        return self.token.value

    def request_json(
        self,
        method: str,
        path: str,
        *,
        step: str,
        org_id: str | None = None,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
        retry_unauthorized: bool = True,
        retries: int = 6,
        context: str | None = None,
    ) -> Any:
        url = path if path.startswith("http") else f"{BASE_URL}{path}"
        token = self.ensure_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        }
        if context:
            headers["X-AP-Context"] = context          # v1: "adAccountId=<id>"
        elif org_id:
            headers["X-AP-Context"] = f"orgId={org_id}"

        response = self.session.request(
            method,
            url,
            params=params,
            json=json_body,
            headers=headers,
            timeout=self.timeout,
        )
        # Apple CHẶN NHỊP thật ở endpoint báo cáo tuỳ biến: lượt kéo 25/08/2026 ăn 15 lần
        # HTTP 429 và mỗi lần script bỏ luôn chunk đó rồi ghi file RỖNG mà vẫn thoát 0 — thị phần
        # hiển thị của ba nhóm ngôn ngữ biến mất mà không ai biết. Chờ rồi thử lại là đủ: cùng
        # tham số đó chạy lại sau vài chục giây thì trả đủ dòng.
        if response.status_code in (429, 500, 502, 503, 504) and retries > 0:
            # 429 ở đây là HẠN MỨC THEO GIỜ của Apple (đã đo: xoá bớt báo cáo cũ không giải toả,
            # endpoint DELETE không tồn tại) → thang chờ phải tính bằng PHÚT mới có tác dụng.
            ladder = [60.0, 180.0, 420.0, 900.0, 900.0, 900.0]
            wait = float(response.headers.get("Retry-After") or 0)
            if not wait:
                wait = (ladder[min(len(ladder) - 1, max(0, 6 - retries))]
                        if response.status_code == 429 else min(60.0, 5.0 * (7 - retries)))
            log(f"  ↳ {response.status_code} ở {step} — chờ {wait:.0f}s rồi thử lại "
                f"(còn {retries} lượt)")
            time.sleep(wait)
            return self.request_json(
                method, path, step=step, org_id=org_id, params=params, json_body=json_body,
                retry_unauthorized=retry_unauthorized, retries=retries - 1, context=context,
            )
        if response.status_code == 401 and retry_unauthorized:
            self.obtain_token()
            return self.request_json(
                method,
                path,
                step=step,
                org_id=org_id,
                params=params,
                json_body=json_body,
                retry_unauthorized=False,
                retries=retries,
                context=context,
            )
        if response.status_code >= 400:
            raise AsaApiError(
                step,
                method,
                response.url,
                response.status_code,
                compact_body(response),
            )
        return parse_json_response(response, step)


# --------------------------------------------------------------------------------------------- Ads Platform API v1
# Apple tắt Campaign Management API v5 ngày 26/01/2027 (changelog chính thức, kiểm 09/11/2026:
# https://developer.apple.com/documentation/apple-ads-platform-api/changelog-apple-ads-platform-api).
# AppleAdsV1Client giữ NGUYÊN giao diện request_json(v5-path) của AppleAdsClient: mọi lệnh ĐỌC mà các script ASA dùng
# được dịch sang v1 rồi trả về đúng hình dạng payload v5, nên phần xử lý phía sau (flatten, lọc adamId, đối soát
# độ phủ) không đổi. Đường dẫn chưa dịch → gọi v5 (chỉ trước ngày tắt). Đã gọi thật từng đường dịch với chìa
# Read Only của org thí điểm (09/11/2026) — xem docs/asa-autopilot.md mục "Chuyển sang v1".
V1_BASE_URL = "https://api.ads.apple.com/v1"
V5_SUNSET = date(2027, 1, 26)
API_CHOICES = ("auto", "v1", "v5")
V1_PAGE = 1000


class V1NotTranslated(Exception):
    """Đường dẫn v5 này chưa có bản dịch v1 đã kiểm."""


class V1Inconsistent(V1NotTranslated):
    """v1 trả payload/phân trang không tin được (hình dạng lạ, 200 kèm error, tổng không khớp, id lặp, trang bị cắt
    mà không có totalCount). Cùng họ V1NotTranslated: auto rơi về v5, --api v1 báo lỗi rõ — không trả số thiếu."""


def _v1_rows_of(payload: Any, *, report: bool, where: str) -> list[dict[str, Any]]:
    """Danh sách dòng của MỘT trang v1, kiểm hình dạng: payload phải là dict, không mang 'error', `result`
    (báo cáo: `result.rows`) phải là list và mọi phần tử là dict. Khác đi → V1Inconsistent (không coi là rỗng)."""
    if not isinstance(payload, dict):
        raise V1Inconsistent(f"{where}: payload v1 không phải object ({type(payload).__name__})")
    if payload.get("error") not in (None, {}, []):
        raise V1Inconsistent(f"{where}: v1 trả 200 kèm error: {str(payload.get('error'))[:200]}")
    res = payload.get("result")
    if report:
        if not isinstance(res, dict):
            raise V1Inconsistent(f"{where}: báo cáo v1 thiếu object result ({type(res).__name__})")
        if res.get("rows") is None:
            # Thiếu khoá rows chỉ được coi là "báo cáo rỗng" khi chính v1 nói tổng = 0 (thân báo cáo xin
            # fetchTotalCount) và result không mang khoá lạ nào — phong bì đổi tên (vd result.data) hoặc result {}
            # trơn không có tổng là hình dạng lạ, không phải 0 chi / 0 lượt cài.
            extra = sorted(set(res) - {"rows", "grandTotals"})
            if extra or _v1_total_of(payload, where) != 0:
                raise V1Inconsistent(f"{where}: báo cáo v1 thiếu result.rows (khoá có: {sorted(res)}, "
                                     f"totalCount={_v1_total_of(payload, where)!r}) — không coi là rỗng")
            return []
        res = res.get("rows")
    if not isinstance(res, list):
        raise V1Inconsistent(f"{where}: result{'.rows' if report else ''} v1 không phải list ({type(res).__name__})")
    if any(not isinstance(r, dict) for r in res):
        raise V1Inconsistent(f"{where}: result v1 có phần tử không phải object")
    return res


def _v1_obj(payload: Any, where: str) -> dict[str, Any]:
    """`result` của MỘT lệnh GET thực thể v1 (creative, ad account, campaign theo id), kiểm hình dạng: payload phải là
    dict, không mang 'error', `result` là object không rỗng. Khác đi → V1Inconsistent (auto rơi v5, --api v1 lỗi rõ)
    — không trả trường None lặng lẽ (creative CPP trông như trang mặc định, tiền tệ/múi giờ trống)."""
    if not isinstance(payload, dict):
        raise V1Inconsistent(f"{where}: payload v1 không phải object ({type(payload).__name__})")
    if payload.get("error") not in (None, {}, []):
        raise V1Inconsistent(f"{where}: v1 trả 200 kèm error: {str(payload.get('error'))[:200]}")
    res = payload.get("result")
    if not isinstance(res, dict) or not res:
        raise V1Inconsistent(f"{where}: payload v1 không có object result ({type(res).__name__})")
    return res


def _v1_total_of(payload: dict[str, Any], where: str) -> int | None:
    pag = payload.get("pagination")
    if pag is None:
        return None
    if not isinstance(pag, dict):
        raise V1Inconsistent(f"{where}: pagination v1 không phải object")
    total = pag.get("totalCount")
    if total is None:
        return None
    try:
        n = int(total)
    except (TypeError, ValueError):
        raise V1Inconsistent(f"{where}: totalCount v1 không phải số ({total!r})") from None
    if n < 0:
        raise V1Inconsistent(f"{where}: totalCount v1 âm ({n})")
    return n


def _v1_row_key(row: dict[str, Any], *, report: bool) -> str:
    """Định danh một dòng để bắt trang lặp: thực thể = id; báo cáo = toàn bộ metadata (search term không có id)."""
    if not report and row.get("id") is not None:
        return f"id:{row.get('id')}"
    src = row.get("metadata") if report and isinstance(row.get("metadata"), dict) else row
    return json.dumps(src, sort_keys=True, default=str)


def v5_available(today: date | None = None) -> bool:
    return (today or datetime.now(UTC).date()) < V5_SUNSET


def _v1_status(v: Any) -> str:
    return "ACTIVE" if str(v or "").upper() == "ENABLED" else str(v or "")


def _v1_money(v: Any) -> Any:
    return v if isinstance(v, dict) else None


def _v1_display_status(status: Any, display: Any) -> Any:
    """displayStatus v1 → từ vựng v5. v1 ghi ON_HOLD cho thực thể người dùng tạm dừng, v5 ghi PAUSED (đối chiếu thật
    MA 09/11/2026: 78/78 camp status=PAUSED → v5 PAUSED, v1 ON_HOLD; camp ENABLED trùng nhau). ON_HOLD của thực thể
    đang ENABLED (bị giữ vì lý do khác) giữ nguyên."""
    if str(status or "").upper() == "PAUSED" and str(display or "").upper() == "ON_HOLD":
        return "PAUSED"
    return display


def _v1_channel_type(supply: list[Any]) -> str | None:
    """adChannelType v5 suy từ supplyPlacement v1: kết quả tìm kiếm → SEARCH; vị trí khác (tab Tìm kiếm, Today,
    trang sản phẩm) → DISPLAY (đối chiếu thật MA: 84 camp APPSTORE_SEARCH_RESULTS = SEARCH, 5 camp APPSTORE_SEARCH_TAB
    = DISPLAY ở v5). Không có vị trí nào → để trống, không đoán."""
    vals = {str(x or "").upper() for x in supply or []}
    if not vals:
        return None
    return "SEARCH" if "APPSTORE_SEARCH_RESULTS" in vals else "DISPLAY"


def _v1_pricing_model(v: Any) -> Any:
    """pricingModel v1 'CPT' = v5 'CPC' (cùng trả theo lượt chạm; đối chiếu thật 588/588 dòng bid MA)."""
    return "CPC" if str(v or "").upper() == "CPT" else v


def v1_campaign_as_v5(c: dict[str, Any]) -> dict[str, Any]:
    """Campaign v1 → hình dạng v5 (chỉ các trường script ASA đọc). Cột/từ vựng giữ như v5: biddingStrategy,
    adChannelType, startTime/endTime (POST /campaigns/query trả cùng mốc giờ với v5 — creationTime trùng 89/89),
    displayStatus PAUSED."""
    tg = c.get("targeting") if isinstance(c.get("targeting"), dict) else {}
    budget = (c.get("dailyBudget") or {}).get("value") if isinstance(c.get("dailyBudget"), dict) else None
    adam = c.get("promotedObjectId") if str(c.get("promotedObjectType") or "APPSTORE_APP") == "APPSTORE_APP" else None
    bs = c.get("bidStrategy") if isinstance(c.get("bidStrategy"), dict) else {}
    supply = list(((tg.get("supplyPlacement") or {}).get("include")) or [])
    return {
        "id": c.get("id"), "name": c.get("name"), "adamId": int(adam) if str(adam or "").isdigit() else adam,
        "status": c.get("status"), "servingStatus": c.get("systemStatus"),
        "displayStatus": _v1_display_status(c.get("status"), c.get("displayStatus")),
        "dailyBudgetAmount": _v1_money(budget),
        "countriesOrRegions": list(((tg.get("countryOrRegion") or {}).get("include")) or []),
        "supplySources": supply, "adChannelType": _v1_channel_type(supply),
        "billingEvent": c.get("billingEvent"), "deleted": bool(c.get("deleted")),
        "startTime": c.get("startTime"), "endTime": c.get("endTime"),
        "modificationTime": c.get("modificationTime"), "creationTime": c.get("creationTime"),
        "biddingStrategy": bs.get("bidStrategyType"), "bidStrategy": c.get("bidStrategy"), "_api": "v1",
    }


def v1_adgroup_as_v5(a: dict[str, Any]) -> dict[str, Any]:
    bs = a.get("bidStrategy") if isinstance(a.get("bidStrategy"), dict) else {}
    manual = str(bs.get("bidStrategyType") or "MANUAL_CPT") == "MANUAL_CPT"
    cap = a.get("cpaCap") if isinstance(a.get("cpaCap"), dict) else None
    return {
        "id": a.get("id"), "campaignId": a.get("campaignId"), "name": a.get("name"), "status": a.get("status"),
        "servingStatus": a.get("systemStatus"), "displayStatus": _v1_display_status(a.get("status"), a.get("displayStatus")),
        "defaultBidAmount": _v1_money(bs.get("bid")) if manual else None,
        "cpaGoal": _v1_money((cap or {}).get("value")),
        "automatedKeywordsOptIn": a.get("automatedKeywordsOptIn"), "pricingModel": _v1_pricing_model(a.get("pricingModel")),
        "deleted": bool(a.get("deleted")), "modificationTime": a.get("modificationTime"),
        "startTime": a.get("startTime"), "endTime": a.get("endTime"),
        "targetingDimensions": a.get("targeting"), "bidStrategy": a.get("bidStrategy"),
        "biddingStrategy": bs.get("bidStrategyType"), "_api": "v1",
    }


def v1_keyword_as_v5(k: dict[str, Any]) -> dict[str, Any]:
    return {
        "id": k.get("id"), "campaignId": k.get("campaignId"), "adGroupId": k.get("adGroupId"), "text": k.get("text"),
        "matchType": k.get("matchType"), "status": _v1_status(k.get("status")), "bidAmount": _v1_money(k.get("bid")),
        "deleted": bool(k.get("deleted")), "modificationTime": k.get("modificationTime"), "_api": "v1",
    }


def v1_report_rows_as_v5(rows: list[dict[str, Any]], *, level: str) -> list[dict[str, Any]]:
    """Dòng báo cáo v1 (metadata + totalMetrics + granularMetrics) → dòng v5 (metadata + granularity).
    Ngày không có số (v1 trả {"date": ...} trơn) bị bỏ — v5 không trả ngày trống khi returnRecordsWithNoMetrics=false.
    Thực thể không có ngày nào có số bị bỏ cả dòng."""
    out: list[dict[str, Any]] = []
    for r in rows:
        m = r.get("metadata") if isinstance(r.get("metadata"), dict) else {}
        gran = [g for g in (r.get("granularMetrics") or []) if isinstance(g, dict) and len(set(g) - {"date"}) > 0]
        if not gran:
            continue
        # tên chỉ số v1 khác v5 ở hai cột trung bình: cpt → avgCPT, cpm → avgCPM (cùng nghĩa, cùng tiền tệ)
        gran = [{**g, **({"avgCPT": g["cpt"]} if "cpt" in g and "avgCPT" not in g else {}),
                 **({"avgCPM": g["cpm"]} if "cpm" in g and "avgCPM" not in g else {})} for g in gran]
        if level == "campaign":
            adam = m.get("promotedObjectId")
            meta = {"campaignId": m.get("id"), "campaignName": m.get("name"), "adamId": adam,
                    "campaignStatus": m.get("status"), "deleted": m.get("deleted")}
        elif level == "adgroup":
            meta = {"campaignId": m.get("campaignId"), "adGroupId": m.get("id"), "adGroupName": m.get("name"),
                    "adGroupStatus": m.get("status"), "deleted": m.get("deleted"),
                    "defaultBidAmount": (m.get("bidStrategy") or {}).get("bid") if isinstance(m.get("bidStrategy"), dict) else None,
                    "cpaGoal": ((m.get("cpaCap") or {}).get("value")) if isinstance(m.get("cpaCap"), dict) else None}
        elif level == "keyword":
            meta = {"campaignId": m.get("campaignId"), "adGroupId": m.get("adGroupId"), "keywordId": m.get("id"),
                    "keyword": m.get("text"), "matchType": m.get("matchType"), "bidAmount": m.get("bid"),
                    "keywordStatus": _v1_status(m.get("status")), "keywordDisplayStatus": m.get("displayStatus"),
                    "deleted": m.get("deleted"),
                    "adGroupName": (m.get("adGroup") or {}).get("name") if isinstance(m.get("adGroup"), dict) else None}
        else:  # searchterm
            kw = m.get("keyword") if isinstance(m.get("keyword"), dict) else {}
            meta = {"campaignId": m.get("campaignId"), "adGroupId": m.get("adGroupId"),
                    "searchTermText": m.get("searchTermText"), "searchTermSource": m.get("searchTermSource"),
                    "keywordId": kw.get("id"), "keyword": kw.get("text"), "matchType": kw.get("matchType"),
                    "bidAmount": kw.get("bid"), "keywordDisplayStatus": kw.get("displayStatus"),
                    "keywordStatus": _v1_status(kw.get("status")),
                    "adGroupName": (m.get("adGroup") or {}).get("name") if isinstance(m.get("adGroup"), dict) else None}
        out.append({"metadata": meta, "granularity": gran, "total": r.get("totalMetrics")})
    return out


def _seq_offset(params: dict | None, json_body: dict | None) -> int:
    """offset của một trang: GET ở params.offset, báo cáo ở selector.pagination.offset."""
    if params and params.get("offset") is not None:
        return int(params.get("offset") or 0)
    sel = json_body.get("selector") if isinstance(json_body, dict) else None
    return int((((sel or {}).get("pagination") or {}).get("offset")) or 0)


def _seq_key(method: str, path: str, org_id: str | None, params: dict | None, json_body: dict | None) -> str:
    """Khoá một chuỗi phân trang: mọi thứ trừ offset."""
    p = {k: v for k, v in (params or {}).items() if k != "offset"}
    body = json.loads(json.dumps(json_body, default=str)) if isinstance(json_body, dict) else json_body
    sel = body.get("selector") if isinstance(body, dict) else None
    if isinstance(sel, dict) and isinstance(sel.get("pagination"), dict):
        sel["pagination"].pop("offset", None)
    return json.dumps([method.upper(), path.split("?")[0].rstrip("/"), str(org_id or ""), p, body],
                      sort_keys=True, default=str)


def _seq_empty_page(path: str, total: Any) -> dict[str, Any]:
    if path.strip("/").startswith("reports"):
        return {"data": {"reportingDataResponse": {"row": []}}, "pagination": {"totalResults": total}, "_api": "v1"}
    return {"data": [], "pagination": {"totalResults": total}, "_api": "v1"}


class AppleAdsV1Client(AppleAdsClient):
    """Đọc Apple Ads qua Ads Platform API v1 nhưng trả payload hình dạng v5 (xem khối chú thích phía trên).

    api="v1": chỉ v1 (đường chưa dịch → lỗi). api="auto": v1 trước; v1 lỗi hoặc đường chưa dịch → v5 (chỉ trước
    26/01/2027). Mọi lệnh gọi đều là ĐỌC (GET hoặc POST */query)."""

    def __init__(self, config: AsaConfig, timeout: int = 90, *, api: str = "auto", today: date | None = None):
        super().__init__(config, timeout=timeout)
        if api not in ("auto", "v1"):
            raise ValueError(f"api lạ cho AppleAdsV1Client: {api}")
        self.api = api
        self.today = today or datetime.now(UTC).date()
        self._acct: dict[str, str] = {}
        self.calls: dict[str, int] = {"v1": 0, "v5_fallback": 0}
        self.fallbacks: list[str] = []
        self._v1_seq: dict[str, Any] = {}     # chuỗi phân trang đã trả trọn bằng v1 → tổng của trang đầu
        self._v5_seq: set[str] = set()        # chuỗi phân trang có trang đầu rơi về v5 → mọi trang sau đọc v5
        self.v1_last_total: int | None = None # tổng thật v1 (đã kiểm khớp totalCount) của lần đọc trang gần nhất

    # ---- tài khoản
    def ad_account_for(self, org_id: str | None) -> str:
        """adAccountId v1 của org (GET /v1/acls: mỗi adAccount mang orgId). Không thấy → lỗi rõ."""
        key = str(org_id or self.config.org_id or "")
        if key in self._acct:
            return self._acct[key]
        payload = self.request_json("GET", f"{V1_BASE_URL}/acls", step="v1_acls")
        res = (payload or {}).get("result") if isinstance(payload, dict) else None
        acls = (res.get("acls") if isinstance(res, dict) else None) or []
        # Chỉ khớp orgId (như writer HttpAsaClient.ad_account_id): id của adAccount org KHÁC có thể trùng số với orgId
        # của ta — khớp cả id là đọc nhầm tài khoản. Không thấy → lỗi rõ, không đoán.
        for a in acls:
            acc = (a or {}).get("adAccount") if isinstance(a, dict) else None
            if not isinstance(acc, dict):
                continue
            if str(acc.get("orgId")) == key and acc.get("id") not in (None, ""):
                self._acct[key] = str(acc.get("id"))
                return self._acct[key]
        raise V1NotTranslated(f"chìa không thấy ad account nào thuộc org {key} trong GET /v1/acls")

    def v1(self, method: str, path: str, *, org_id: str | None, step: str, body: Any = None) -> Any:
        ctx = None if path in ("/acls", "/me") else f"adAccountId={self.ad_account_for(org_id)}"
        self.calls["v1"] += 1
        return self.request_json(method, f"{V1_BASE_URL}{path}", step=f"v1 {step}", json_body=body, context=ctx)

    def _v1_paged(self, path: str, make_body: Any, *, org_id: str | None, step: str,
                  report: bool) -> list[dict[str, Any]]:
        """Đọc trọn một danh sách v1 theo trang, KIỂM nhất quán trước khi trả:
        - hình dạng mỗi trang (_v1_rows_of) và totalCount là số (_v1_total_of);
        - totalCount đổi giữa các trang, trang rỗng khi offset < totalCount, tổng dòng ≠ totalCount → V1Inconsistent;
        - trang sau chứa dòng đã gặp ở trang trước (server bỏ qua offset) → V1Inconsistent;
        - thiếu totalCount mà trang ngắn hơn pageSize: hỏi thêm MỘT trang ở offset kế; còn dòng = server cắt trang
          (pageSize thật nhỏ hơn) → V1Inconsistent, không lặng lẽ trả phần đầu.
        Tổng thật của v1 (trước khi lọc ngày trống ở báo cáo) ghi vào self.v1_last_total."""
        out: list[dict[str, Any]] = []
        seen: set[str] = set()
        total_seen: int | None = None
        offset = 0
        probing_end = False
        while True:
            where = f"POST {path} offset={offset}"
            payload = self.v1("POST", path, org_id=org_id, step=step, body=make_body(offset))
            rows = _v1_rows_of(payload, report=report, where=where)
            total = _v1_total_of(payload, where)
            if total is not None:
                if total_seen is not None and total != total_seen:
                    raise V1Inconsistent(f"{where}: totalCount đổi giữa các trang ({total_seen} → {total})")
                total_seen = total
            if probing_end:
                if rows:
                    raise V1Inconsistent(f"{where}: thiếu totalCount và trang trước ngắn hơn pageSize {V1_PAGE} nhưng "
                                         f"vẫn còn dòng — server cắt cỡ trang, không biết tổng thật")
                break
            keys = {_v1_row_key(r, report=report) for r in rows}
            dup = keys & seen
            if dup:
                raise V1Inconsistent(f"{where}: dòng lặp lại giữa các trang ({next(iter(dup))[:80]}) — v1 bỏ qua offset?")
            seen |= keys
            out.extend(rows)
            offset += len(rows)
            if not rows:
                if total_seen is not None and offset < total_seen:
                    raise V1Inconsistent(f"{where}: trang rỗng khi mới đọc {offset}/{total_seen} dòng")
                break
            if total_seen is not None:
                if offset >= total_seen:
                    break
                continue
            if len(rows) < V1_PAGE:
                probing_end = True   # thiếu tổng: xác nhận hết thật bằng một trang nữa
        if total_seen is not None and len(out) != total_seen:
            raise V1Inconsistent(f"POST {path}: đọc {len(out)} dòng nhưng totalCount={total_seen}")
        self.v1_last_total = len(out)
        return out

    def v1_query_all(self, path: str, filters: list[dict[str, Any]] | None, *, org_id: str | None,
                     step: str) -> list[dict[str, Any]]:
        def body(offset: int) -> dict[str, Any]:
            b: dict[str, Any] = {"pagination": {"offset": offset, "pageSize": V1_PAGE, "fetchTotalCount": True}}
            if filters:
                b["filters"] = filters
            return b
        return self._v1_paged(path, body, org_id=org_id, step=step, report=False)

    def v1_report_all(self, entity: str, body: dict[str, Any], *, org_id: str | None, step: str) -> list[dict[str, Any]]:
        return self._v1_paged(f"/reports/apps/{entity}/query",
                              lambda offset: dict(body, pagination={"offset": offset, "pageSize": V1_PAGE,
                                                                    "fetchTotalCount": True}),
                              org_id=org_id, step=step, report=True)

    # ---- dịch đường dẫn v5 → v1
    def translate(self, method: str, path: str, *, org_id: str | None, params: dict | None,
                  json_body: dict | None, step: str) -> Any:
        m = method.upper()
        p = path.split("?")[0].rstrip("/")
        if p.startswith("http"):
            raise V1NotTranslated(p)
        if _seq_offset(params, json_body) > 0:
            # v1 trả TRỌN danh sách ở trang đầu; trang sau chỉ hợp lệ trong một chuỗi request_json đã mở (xem đó).
            # Gọi lẻ một trang sau không có chuỗi → không bịa trang rỗng.
            raise V1NotTranslated(f"{m} {p}: trang offset>0 ngoài chuỗi đã mở")
        seg = [s for s in p.split("/") if s]
        if m == "GET" and seg == ["acls"]:
            acls = _v1_obj(self.v1("GET", "/acls", org_id=None, step=step), "GET /acls").get("acls")
            if not isinstance(acls, list):
                raise V1Inconsistent(f"GET /acls: result.acls v1 không phải list ({type(acls).__name__})")
            data = []
            for a in acls:
                acc = a.get("adAccount") if isinstance(a, dict) else None
                if not isinstance(acc, dict) or acc.get("id") in (None, ""):
                    raise V1Inconsistent(f"GET /acls: phần tử acl không có object adAccount mang id ({str(a)[:120]})")
                where = f"GET /ad-accounts/{acc.get('id')}"
                info = _v1_obj(self.v1("GET", f"/ad-accounts/{acc.get('id')}", org_id=str(acc.get("orgId")),
                                       step=step), where)
                data.append({"orgId": acc.get("orgId"), "orgName": acc.get("name"), "adAccountId": acc.get("id"),
                             "currency": info.get("currency"), "timeZone": info.get("timezone"),
                             "paymentModel": info.get("paymentModel"), "roleNames": a.get("roles")})
            return {"data": data, "_api": "v1"}
        if m == "GET" and seg == ["campaigns"]:
            # v5 GET /campaigns không trả camp đã xoá; v1 query cũng mặc định bỏ camp đã xoá — giữ đúng tập đó
            # (đối chiếu thật 09/11/2026: thêm camp đã xoá làm lệch 5 camp so với v5).
            rows = self.v1_query_all("/campaigns/query", None, org_id=org_id, step=step)
            seen: set = set()
            data = []
            for c in rows:
                if c.get("id") in seen:
                    continue
                seen.add(c.get("id"))
                data.append(v1_campaign_as_v5(c))
            return {"data": data, "pagination": {"totalResults": len(data), "v1TotalCount": self.v1_last_total}, "_api": "v1"}
        if m == "GET" and len(seg) == 2 and seg[0] == "campaigns":
            res = _v1_obj(self.v1("GET", f"/campaigns/{seg[1]}", org_id=org_id, step=step), f"GET /campaigns/{seg[1]}")
            return {"data": v1_campaign_as_v5(res), "_api": "v1"}
        if m == "GET" and len(seg) == 3 and seg[0] == "campaigns" and seg[2] in ("adgroups", "negativekeywords"):
            cid = int(seg[1])
            if seg[2] == "adgroups":
                rows = self.v1_query_all("/adgroups/query", [{"field": "campaignId", "operator": "EQUALS", "value": cid}],
                                         org_id=org_id, step=step)
                data = [v1_adgroup_as_v5(a) for a in rows]
            else:
                # negative cấp camp: v1 đòi điều kiện adGroupId — dùng IS_NULL (gọi thật 09/11/2026 trả đúng negative camp)
                rows = self.v1_query_all("/negative-keywords/query",
                                         [{"field": "campaignId", "operator": "EQUALS", "value": cid},
                                          {"field": "adGroupId", "operator": "IS_NULL"}], org_id=org_id, step=step)
                data = [v1_keyword_as_v5(n) for n in rows]
            return {"data": data, "pagination": {"totalResults": len(data), "v1TotalCount": self.v1_last_total}, "_api": "v1"}
        if m == "GET" and len(seg) == 5 and seg[0] == "campaigns" and seg[2] == "adgroups" and seg[4] in (
                "targetingkeywords", "negativekeywords", "ads"):
            agid = int(seg[3])
            f = [{"field": "adGroupId", "operator": "EQUALS", "value": agid}]
            if seg[4] == "targetingkeywords":
                data = [v1_keyword_as_v5(k) for k in self.v1_query_all("/keywords/query", f, org_id=org_id, step=step)]
            elif seg[4] == "negativekeywords":
                data = [v1_keyword_as_v5(k) for k in self.v1_query_all("/negative-keywords/query", f, org_id=org_id,
                                                                       step=step)]
            else:
                data = []
                for ad in self.v1_query_all("/ads/query", f, org_id=org_id, step=step):
                    cr: dict[str, Any] = {}
                    if ad.get("creativeId") is not None:
                        where = f"GET /creatives/{ad['creativeId']}"
                        cr = _v1_obj(self.v1("GET", f"/creatives/{ad['creativeId']}", org_id=org_id, step=step), where)
                    dest = cr.get("destination")
                    if dest is not None and not isinstance(dest, dict):
                        raise V1Inconsistent(f"GET /creatives/{ad.get('creativeId')}: destination v1 không phải object")
                    params_ = (dest or {}).get("parameters")
                    if params_ is not None and not isinstance(params_, dict):
                        raise V1Inconsistent(f"GET /creatives/{ad.get('creativeId')}: destination.parameters v1 "
                                             f"không phải object")
                    params_ = params_ or {}
                    data.append({"id": ad.get("id"), "campaignId": ad.get("campaignId"), "adGroupId": ad.get("adGroupId"),
                                 "name": ad.get("name"), "status": ad.get("status"),
                                 "servingStatus": ad.get("systemStatus"), "creativeId": ad.get("creativeId"),
                                 "creativeType": cr.get("creativeType"), "productPageId": params_.get("productPageId"),
                                 "deleted": bool(ad.get("deleted")), "modificationTime": ad.get("modificationTime"),
                                 "_api": "v1"})
            return {"data": data, "pagination": {"totalResults": len(data), "v1TotalCount": self.v1_last_total}, "_api": "v1"}
        if m == "POST" and seg and seg[0] == "reports" and json_body is not None:
            return self._translate_report(seg, json_body, org_id=org_id, step=step)
        raise V1NotTranslated(f"{m} {p}")

    def _translate_report(self, seg: list[str], body: dict, *, org_id: str | None, step: str) -> Any:
        sel = body.get("selector") or {}
        gran = body.get("granularity") or "DAILY"
        if gran not in ("DAILY", "WEEKLY", "MONTHLY") or body.get("groupBy"):
            raise V1NotTranslated(f"báo cáo v5 granularity={gran} / groupBy chưa dịch")
        req: dict[str, Any] = {"timeRange": {"start": body["startTime"], "end": body["endTime"],
                                             "timeZone": body.get("timeZone") or "ORTZ", "granularity": gran}}
        filters: list[dict[str, Any]] = []
        for c in sel.get("conditions") or []:
            if c.get("field") == "campaignId" and c.get("operator") == "IN":
                filters.append({"field": "id", "operator": "IN", "value": [int(x) for x in c.get("values") or []]})
            else:
                raise V1NotTranslated(f"điều kiện báo cáo chưa dịch: {c}")
        if seg == ["reports", "campaigns"]:
            entity, level = "campaigns", "campaign"
        elif len(seg) == 4 and seg[:2] == ["reports", "campaigns"] and seg[3] in ("adgroups", "keywords", "searchterms"):
            entity, level = {"adgroups": ("adgroups", "adgroup"), "keywords": ("keywords", "keyword"),
                             "searchterms": ("searchterms", "searchterm")}[seg[3]]
            if filters:
                raise V1NotTranslated("lọc campaignId kèm báo cáo cấp con")
            filters = [{"field": "campaignId", "operator": "EQUALS", "value": int(seg[2])}]
        else:
            raise V1NotTranslated("/".join(seg))
        if filters:
            req["filters"] = filters
        rows = self.v1_report_all(entity, req, org_id=org_id, step=step)
        v5rows = v1_report_rows_as_v5(rows, level=level)
        if level == "adgroup":
            for r in v5rows:
                r["metadata"].setdefault("campaignId", int(seg[2]))
        # totalResults = số dòng v5 thật trả ra (đã bỏ ngày/thực thể trống) để vòng phân trang của caller đúng;
        # v1TotalCount = tổng thô của v1 đã kiểm khớp totalCount trong _v1_paged.
        return {"data": {"reportingDataResponse": {"row": v5rows}},
                "pagination": {"totalResults": len(v5rows), "v1TotalCount": self.v1_last_total}, "_api": "v1"}

    def request_json(self, method: str, path: str, *, step: str, org_id: str | None = None,
                     params: dict[str, Any] | None = None, json_body: dict[str, Any] | None = None,
                     retry_unauthorized: bool = True, retries: int = 6, context: str | None = None) -> Any:
        """Một chuỗi phân trang (cùng method + đường dẫn + org + tham số, chỉ khác offset) đi TRỌN một nguồn:
        trang đầu v1 → v1 đã trả hết, trang sau là trang rỗng mang đúng tổng của trang đầu; trang đầu rơi về v5 →
        mọi trang sau cũng đọc v5 (dính dự phòng theo chuỗi). Không bao giờ bịa trang rỗng cho chuỗi đang đọc v5;
        trang sau của chuỗi chưa mở: auto → đọc v5, v1 → lỗi rõ."""
        if path.startswith("http") or context:
            return super().request_json(method, path, step=step, org_id=org_id, params=params, json_body=json_body,
                                        retry_unauthorized=retry_unauthorized, retries=retries, context=context)
        key = _seq_key(method, path, org_id, params, json_body)
        off = _seq_offset(params, json_body)
        if off > 0 and key in self._v1_seq:
            return _seq_empty_page(path, self._v1_seq[key])
        if off > 0 and key in self._v5_seq:
            self.calls["v5_fallback"] += 1
            return super().request_json(method, path, step=step, org_id=org_id, params=params, json_body=json_body,
                                        retry_unauthorized=retry_unauthorized, retries=retries)
        try:
            try:
                out = self.translate(method, path, org_id=org_id, params=params, json_body=json_body, step=step)
            except (AttributeError, TypeError, KeyError, ValueError) as exc:
                # payload v1 hình dạng lạ lọt qua các phép kiểm → cùng họ V1Inconsistent (auto rơi v5, --api v1 lỗi
                # rõ kèm nguyên nhân), không để vỡ ngang cả lượt kéo
                raise V1Inconsistent(f"{method} {path.split('?')[0]}: payload v1 hình dạng lạ "
                                     f"({type(exc).__name__}: {str(exc)[:160]})") from exc
            if off == 0:
                self._v1_seq[key] = (out.get("pagination") or {}).get("totalResults") if isinstance(out, dict) else None
                self._v5_seq.discard(key)
            return out
        except (V1NotTranslated, AsaApiError) as exc:
            if self.api == "v1" or not v5_available(self.today):
                raise
            self.calls["v5_fallback"] += 1
            self._v5_seq.add(key)
            self._v1_seq.pop(key, None)
            why = f"{method} {path.split('?')[0]}: {str(exc).splitlines()[0][:160]}"
            if why not in self.fallbacks:
                self.fallbacks.append(why)
                log(f"  ↳ v1 chưa dùng được cho {why} — đọc bằng v5 (tới {V5_SUNSET:%d/%m/%Y})")
            return super().request_json(method, path, step=step, org_id=org_id, params=params, json_body=json_body,
                                        retry_unauthorized=retry_unauthorized, retries=retries)


def make_client(config: AsaConfig, *, api: str = "auto", timeout: int = 90, today: date | None = None) -> AppleAdsClient:
    """Client đọc Apple Ads theo --api. auto = v1 trước, v5 dự phòng tới ngày tắt; v5 = chỉ v5 (từ chối sau ngày
    tắt); v1 = chỉ v1."""
    today = today or datetime.now(UTC).date()
    if api == "v5":
        if not v5_available(today):
            raise SystemExit(f"--api v5: Apple đã tắt Campaign Management API v5 từ {V5_SUNSET:%d/%m/%Y} — dùng --api v1.")
        return AppleAdsClient(config, timeout=timeout)
    return AppleAdsV1Client(config, timeout=timeout, api=api, today=today)


def v1_selftest() -> int:
    """Kiểm offline lớp dịch v1 → v5 (payload giả theo hình dạng tài liệu + lần gọi thật 09/11/2026)."""
    ok = total = 0

    def chk(label: str, cond: Any) -> None:
        nonlocal ok, total
        total += 1
        ok += bool(cond)
        print(f"  {'ok  ' if cond else 'FAIL'} {label}")

    c = v1_campaign_as_v5({"id": 1, "name": "M1_ZZ_Brand", "promotedObjectType": "APPSTORE_APP",
                           "promotedObjectId": "900000001", "status": "ENABLED",
                           "dailyBudget": {"value": {"amount": "70", "currency": "USD"}},
                           "targeting": {"countryOrRegion": {"include": ["M1"]}}})
    chk("campaign v1→v5: adamId, ngân sách, storefront", c["adamId"] == 900000001 and c["dailyBudgetAmount"]["amount"] == "70"
        and c["countriesOrRegions"] == ["M1"])
    a = v1_adgroup_as_v5({"id": 2, "campaignId": 1, "bidStrategy": {"bidStrategyType": "MAX_CONVERSIONS",
                                                                    "bid": {"amount": "3", "currency": "USD"}}})
    chk("ad group MAX_CONVERSIONS: không coi bid là default bid", a["defaultBidAmount"] is None)
    k = v1_keyword_as_v5({"id": 3, "status": "ENABLED", "bid": {"amount": "1.1", "currency": "USD"}})
    chk("keyword ENABLED → ACTIVE (dạng v5), bid → bidAmount", k["status"] == "ACTIVE" and k["bidAmount"]["amount"] == "1.1")
    rows = v1_report_rows_as_v5([
        {"metadata": {"id": 1, "name": "M1_ZZ_Brand", "promotedObjectId": "900000001"},
         "granularMetrics": [{"date": "2026-11-01"}, {"date": "2026-11-02", "localSpend": {"amount": "4.1", "currency": "USD"},
                                                     "impressions": 10, "taps": 2, "totalInstalls": 1}]},
        {"metadata": {"id": 9, "name": "empty"}, "granularMetrics": [{"date": "2026-11-01"}]}], level="campaign")
    chk("báo cáo: bỏ ngày trống + dòng không có số", len(rows) == 1 and len(rows[0]["granularity"]) == 1)
    r2 = v1_report_rows_as_v5([{"metadata": {"campaignId": 1, "adAccountId": 1, "searchTermText": "x y",
                                             "keyword": {"id": 7, "text": "x", "status": "ENABLED",
                                                         "displayStatus": "RUNNING", "matchType": "BROAD"}},
                                "granularMetrics": [{"date": "2026-11-01", "cpt": {"amount": "0.3"},
                                                     "cpm": {"amount": "9"}, "taps": 1}]}], level="searchterm")
    chk("search term v1: cpt/cpm → avgCPT/avgCPM, trạng thái hiển thị từ khoá → keywordDisplayStatus",
        r2[0]["granularity"][0]["avgCPT"] == {"amount": "0.3"} and r2[0]["granularity"][0]["avgCPM"] == {"amount": "9"}
        and r2[0]["metadata"]["keywordDisplayStatus"] == "RUNNING" and r2[0]["metadata"]["searchTermText"] == "x y")
    flat = flatten_daily_report_rows(rows, level="campaign")
    chk("dòng dịch chạy qua flatten v5: campaignId, ngày, chi", flat and flat[0]["campaignId"] == "1"
        and flat[0]["date"] == "2026-11-02" and str(flat[0].get("localSpend") or flat[0].get("spend") or "") != "")
    chk("v5 còn dùng được trước 26/01/2027, hết từ 26/01/2027",
        v5_available(date(2027, 1, 25)) and not v5_available(date(2027, 1, 26)))
    try:
        make_client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api="v5", today=date(2027, 2, 1))
        refused = False
    except SystemExit:
        refused = True
    chk("--api v5 sau ngày tắt → từ chối", refused)
    cli = make_client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api="auto", today=date(2026, 11, 9))
    chk("--api auto → client v1 (v5 dự phòng)", isinstance(cli, AppleAdsV1Client) and cli.api == "auto")
    seen: list = []

    def fake_v1(method, path, *, org_id, step, body=None):
        seen.append((method, path, body))
        if path == "/reports/apps/campaigns/query":
            return {"result": {"rows": [{"metadata": {"id": 5, "name": "x", "promotedObjectId": "9"},
                                         "granularMetrics": [{"date": "2026-11-01", "localSpend": {"amount": "1", "currency": "USD"},
                                                              "impressions": 1, "taps": 1, "totalInstalls": 1}]}]},
                    "pagination": {"totalCount": 1}}
        return {"result": []}
    cli.v1 = fake_v1
    out = cli.translate("POST", "/reports/campaigns", org_id="1", params=None, step="t", json_body={
        "startTime": "2026-11-01", "endTime": "2026-11-07", "granularity": "DAILY", "timeZone": "ORTZ",
        "selector": {"conditions": [{"field": "campaignId", "operator": "IN", "values": ["5"]}],
                     "pagination": {"offset": 0, "limit": 1000}}})
    chk("báo cáo camp: lọc campaignId IN → id IN (v1 không nhận campaignId), ORTZ, DAILY",
        seen and seen[0][2]["filters"] == [{"field": "id", "operator": "IN", "value": [5]}]
        and seen[0][2]["timeRange"]["timeZone"] == "ORTZ" and payload_rows(out)[0]["metadata"]["campaignId"] == 5)
    try:
        cli.translate("POST", "/custom-reports", org_id="1", params=None, step="t", json_body={})
        nt = False
    except V1NotTranslated:
        nt = True
    chk("đường chưa dịch (custom-reports SOV) → V1NotTranslated (auto rơi về v5)", nt)
    chk("độ phủ qua client v1: nhãn nguồn đối chiếu ghi KHÔNG độc lập (F10)",
        "không độc lập" in coverage_truth_label(cli)
        and "không độc lập" not in coverage_truth_label(object()))

    # ---- R1: chuỗi phân trang rơi về v5 ở trang đầu → các trang sau cũng đọc v5 (không bịa trang rỗng)
    v5_all = [{"id": i, "text": f"k{i}", "status": "ACTIVE"} for i in range(2500)]
    v5_rep = [{"metadata": {"keywordId": i}, "granularity": [{"date": "2026-11-01"}]} for i in range(2500)]
    v5_hits: list = []

    def fake_v5(self, method, path, *, step, org_id=None, params=None, json_body=None,
                retry_unauthorized=True, retries=6, context=None):
        if path.startswith("http"):
            raise AsaApiError(step, method, path, 500, "v1 lỗi tạm")
        v5_hits.append(path)
        if json_body is not None:
            pg = (json_body.get("selector") or {}).get("pagination") or {}
            off, lim = int(pg.get("offset") or 0), int(pg.get("limit") or 1000)
            return {"data": {"reportingDataResponse": {"row": v5_rep[off:off + lim]}},
                    "pagination": {"totalResults": len(v5_rep)}}
        off, lim = int((params or {}).get("offset") or 0), int((params or {}).get("limit") or 1000)
        return {"data": v5_all[off:off + lim], "pagination": {"totalResults": len(v5_all)}}

    def drain_get(c, path):
        rows, off = [], 0
        while True:
            pl = c.request_json("GET", path, step="t", org_id="1", params={"offset": off, "limit": 1000})
            got = pl.get("data") or []
            rows += got
            off += len(got)
            tot = (pl.get("pagination") or {}).get("totalResults")
            if not got or (tot is not None and off >= int(tot)):
                return rows

    def drain_report(c, path):
        rows, off = [], 0
        while True:
            body = build_daily_report_body(start=date(2026, 11, 1), end=date(2026, 11, 7), offset=off, limit=1000)
            pl = c.request_json("POST", path, step="t", org_id="1", json_body=body)
            got = payload_rows(pl)
            rows += got
            off += len(got)
            tot = pagination_total(pl)
            if not got or (tot is not None and off >= int(tot)):
                return rows

    orig_rj = AppleAdsClient.request_json
    AppleAdsClient.request_json = fake_v5
    try:
        c1 = AppleAdsV1Client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api="auto", today=date(2026, 11, 9))
        c1._acct["1"] = "99"
        got_kw = drain_get(c1, "/campaigns/1/adgroups/2/targetingkeywords")
        chk("R1 GET: v1 lỗi 500 ở trang đầu, v5 có 2.500 dòng (limit 1000) → đủ 2.500, không mất trang sau",
            len(got_kw) == 2500 and len({r["id"] for r in got_kw}) == 2500)
        got_rep = drain_report(c1, "/reports/campaigns/1/keywords")
        chk("R1 báo cáo (selector.pagination.offset>0): rơi v5 ở trang đầu → đủ 2.500 dòng", len(got_rep) == 2500)
        c2 = AppleAdsV1Client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api="v1", today=date(2026, 11, 9))
        try:
            c2.request_json("GET", "/campaigns/1/adgroups", step="t", org_id="1", params={"offset": 1000, "limit": 1000})
            loud = False
        except (V1NotTranslated, AsaApiError):
            loud = True
        chk("R1 --api v1: trang offset>0 không thuộc chuỗi đã mở → lỗi rõ, không trang rỗng giả", loud)
    finally:
        AppleAdsClient.request_json = orig_rj
    c3 = AppleAdsV1Client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api="v1", today=date(2026, 11, 9))
    c3._acct["1"] = "99"
    v1_all = [{"id": i, "text": f"k{i}", "status": "ENABLED"} for i in range(1500)]

    def fake_v1_q(method, path, *, org_id, step, body=None):
        off = int(((body or {}).get("pagination") or {}).get("offset") or 0)
        return {"result": v1_all[off:off + V1_PAGE], "pagination": {"totalCount": len(v1_all)}}
    c3.v1 = fake_v1_q
    p1 = c3.request_json("GET", "/campaigns/1/adgroups/2/targetingkeywords", step="t", org_id="1",
                         params={"offset": 0, "limit": 1000})
    p2 = c3.request_json("GET", "/campaigns/1/adgroups/2/targetingkeywords", step="t", org_id="1",
                         params={"offset": 1500, "limit": 1000})
    chk("R1 chuỗi v1: trang đầu trả trọn 1.500, trang sau rỗng mang đúng tổng 1.500",
        len(p1["data"]) == 1500 and p2["data"] == [] and p2["pagination"]["totalResults"] == 1500)

    # ---- R6: v1 → cột/từ vựng v5 (đối chiếu thật MA 09/11/2026)
    cv = v1_campaign_as_v5({"id": 1, "status": "PAUSED", "displayStatus": "ON_HOLD", "startTime": "2026-10-16T03:54:18.596",
                            "endTime": "2026-12-31T00:00:00.000",
                            "bidStrategy": {"bidStrategyType": "MAX_CONVERSIONS"},
                            "targeting": {"supplyPlacement": {"include": ["APPSTORE_SEARCH_TAB"]}}})
    chk("R6 camp: biddingStrategy, adChannelType (tab Tìm kiếm → DISPLAY), startTime/endTime, PAUSED+ON_HOLD → PAUSED",
        cv["biddingStrategy"] == "MAX_CONVERSIONS" and cv["adChannelType"] == "DISPLAY"
        and cv["startTime"] == "2026-10-16T03:54:18.596" and cv["endTime"] == "2026-12-31T00:00:00.000"
        and cv["displayStatus"] == "PAUSED")
    cs = v1_campaign_as_v5({"id": 2, "status": "ENABLED", "displayStatus": "ON_HOLD",
                            "targeting": {"supplyPlacement": {"include": ["APPSTORE_SEARCH_RESULTS"]}}})
    chk("R6 camp: kết quả tìm kiếm → SEARCH; ON_HOLD của camp ENABLED giữ nguyên",
        cs["adChannelType"] == "SEARCH" and cs["displayStatus"] == "ON_HOLD" and cs["biddingStrategy"] is None)
    av = v1_adgroup_as_v5({"id": 3, "status": "PAUSED", "displayStatus": "ON_HOLD", "pricingModel": "CPT",
                           "bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bid": {"amount": "1", "currency": "USD"}}})
    chk("R6 ad group: pricingModel CPT → CPC, biddingStrategy, displayStatus PAUSED",
        av["pricingModel"] == "CPC" and av["biddingStrategy"] == "MANUAL_CPT" and av["displayStatus"] == "PAUSED")
    kr = v1_report_rows_as_v5([{"metadata": {"id": 7, "text": "x", "adGroupId": 2, "matchType": "BROAD",
                                             "bid": {"amount": "1", "currency": "USD"}, "status": "ENABLED"},
                                "granularMetrics": [{"date": "2026-11-01", "localSpend": {"amount": "0.38", "currency": "USD"},
                                                     "impressions": 25, "taps": 1, "totalInstalls": 0,
                                                     "cpt": {"amount": "0.38", "currency": "USD"}}]}], level="keyword")
    fk = flatten_keyword_report_row(kr[0], org_id="1", campaign_id="9", campaign_name="c")
    chk("R6 báo cáo từ khoá v1 → CSV v5: avgCPT không mất (cpt → avgCPT)",
        fk and fk[0]["avgCPT"] == "0.38" and fk[0]["spend"] == "0.38" and fk[0]["keyword"] == "x")

    # ---- R7: phân trang v1 không nhất quán / payload lạ → auto rơi v5, --api v1 lỗi rõ (không trả số thiếu)
    def pager(n_rows: int, *, total: Any = "auto", cap: int | None = None, ignore_offset: bool = False,
              report: bool = False, raw: Any = None):
        rows_all = ([{"metadata": {"id": i, "adGroupId": 2}, "granularMetrics": [{"date": "2026-11-01", "taps": 1}]}
                     for i in range(n_rows)] if report else
                    [{"id": i, "adGroupId": 2, "text": f"k{i}", "status": "ENABLED"} for i in range(n_rows)])
        hits: list = []

        def f(method, path, *, org_id, step, body=None):
            pg = (body or {}).get("pagination") or {}
            off = 0 if ignore_offset else int(pg.get("offset") or 0)
            hits.append(off)
            if raw is not None:
                return raw
            chunk = rows_all[off:off + min(int(pg.get("pageSize") or V1_PAGE), cap or 10 ** 9)]
            pag = {} if total is None else {"totalCount": n_rows if total == "auto" else total}
            return {"result": {"rows": chunk}, "pagination": pag} if report else {"result": chunk, "pagination": pag}
        return f, hits

    def v1_outcome(fake, *, api: str, path: str = "/campaigns/1/adgroups/2/targetingkeywords",
                   body: dict | None = None) -> tuple[str, int, Any]:
        cl = AppleAdsV1Client(AsaConfig("a", "b", "c", "1", Path("k"), Path("c")), api=api, today=date(2026, 11, 9))
        cl._acct["1"] = "99"
        cl.v1 = fake
        try:
            pl = cl.request_json("POST" if body else "GET", path, step="t", org_id="1",
                                 params=None if body else {"offset": 0, "limit": 1000}, json_body=body)
        except V1Inconsistent:
            return "loud", 0, None
        except (V1NotTranslated, AsaApiError):
            return "loud-other", 0, None
        return str(pl.get("_api") or "v5"), len(payload_rows(pl)), pl

    rep_body = build_daily_report_body(start=date(2026, 11, 1), end=date(2026, 11, 7), offset=0, limit=1000)
    AppleAdsClient.request_json = fake_v5
    try:
        cases = {
            "totalCount 3.000 nhưng chỉ có 1.500 dòng (trang rỗng khi offset < tổng)": pager(1500, total=3000)[0],
            "server cắt trang 500, không có totalCount": pager(1700, total=None, cap=500)[0],
            "server bỏ qua offset (trang 2 lặp id trang 1)": pager(2500, ignore_offset=True)[0],
            "payload không phải object": pager(0, raw=["x"])[0],
            "200 kèm error": pager(0, raw={"error": {"errors": [{"message": "boom"}]}, "result": []})[0],
            "result không phải list": pager(0, raw={"result": "not-a-list", "pagination": {"totalCount": "abc"}})[0],
            "totalCount không phải số": pager(0, raw={"result": [], "pagination": {"totalCount": "abc"}})[0],
        }
        for label, fake in cases.items():
            v1_res = v1_outcome(fake, api="v1")[0]
            via, n, _ = v1_outcome(fake, api="auto")
            chk(f"R7 {label}: --api v1 lỗi rõ, auto rơi v5 (trang đầu v5 đủ 1.000 dòng)",
                v1_res == "loud" and via == "v5" and n == 1000)
        rep_cases = {
            "báo cáo: result.rows không phải list": pager(0, report=True, raw={"result": {"rows": "x"}})[0],
            "báo cáo: result không phải object": pager(0, report=True, raw={"result": []})[0],
            "báo cáo: totalCount 2.000 nhưng 1.200 dòng": pager(1200, total=2000, report=True)[0],
            "báo cáo: phong bì đổi tên (result.data, không rows, không totalCount)":
                pager(0, report=True, raw={"result": {"data": [{"metadata": {"id": 1}}]}})[0],
            "báo cáo: result {} không rows, không totalCount": pager(0, report=True, raw={"result": {}})[0],
            "báo cáo: thiếu rows, totalCount 0 nhưng result mang khoá lạ":
                pager(0, report=True, raw={"result": {"data": []}, "pagination": {"totalCount": 0}})[0],
        }
        for label, fake in rep_cases.items():
            v1_res = v1_outcome(fake, api="v1", path="/reports/campaigns/1/keywords", body=rep_body)[0]
            via, n, _ = v1_outcome(fake, api="auto", path="/reports/campaigns/1/keywords", body=rep_body)
            chk(f"R7 {label}: --api v1 lỗi rõ, auto rơi v5", v1_res == "loud" and via == "v5" and n == 1000)
        f_cap, _ = pager(1700, cap=500)
        via, n, pl = v1_outcome(f_cap, api="v1")
        chk("R7 server cắt trang 500 nhưng có totalCount → đọc tiếp đủ 1.700, mang tổng thật v1TotalCount",
            via == "v1" and n == 1700 and pl["pagination"]["v1TotalCount"] == 1700)
        f_short, hits = pager(700, total=None)
        via, n, _ = v1_outcome(f_short, api="v1")
        chk("R7 thiếu totalCount, 700 dòng thật → hỏi thêm 1 trang xác nhận hết, trả đủ 700",
            via == "v1" and n == 700 and hits == [0, 700])
        f_rep, _ = pager(1500, report=True)
        via, n, pl = v1_outcome(f_rep, api="v1", path="/reports/campaigns/1/keywords", body=rep_body)
        chk("R7 báo cáo 1.500 dòng qua 2 trang v1 → đủ 1.500, v1TotalCount 1.500",
            via == "v1" and n == 1500 and pl["pagination"]["v1TotalCount"] == 1500)
        rep_bodies: list = []

        def f_empty(method, path, *, org_id, step, body=None):
            rep_bodies.append(body)
            return {"result": {"grandTotals": {}}, "pagination": {"totalCount": 0}}
        via, n, _ = v1_outcome(f_empty, api="v1", path="/reports/campaigns/1/keywords", body=rep_body)
        chk("R7 báo cáo rỗng thật (thiếu rows, totalCount 0) → v1 trả 0 dòng; thân báo cáo xin fetchTotalCount",
            via == "v1" and n == 0 and rep_bodies and rep_bodies[0]["pagination"].get("fetchTotalCount") is True)

        # creative / ad account / acls: GET thực thể v1 hình dạng lạ → lỗi rõ ở v1, auto rơi v5 (không None lặng lẽ)
        def ads_fake(cr: Any):
            def f(method, path, *, org_id, step, body=None):
                if path == "/ads/query":
                    return {"result": [{"id": 5, "adGroupId": 2, "campaignId": 1, "creativeId": 77}],
                            "pagination": {"totalCount": 1}}
                return cr
            return f
        ads_path = "/campaigns/1/adgroups/2/ads"
        obj_cases = {
            "creative 200 kèm error": (ads_fake({"error": {"errors": [{"message": "x"}]}}), ads_path),
            "creative result là list": (ads_fake({"result": ["x"]}), ads_path),
            "creative payload là list": (ads_fake(["x"]), ads_path),
            "creative destination là list": (ads_fake({"result": {"creativeType": "X", "destination": ["x"]}}), ads_path),
        }
        acl_ok = {"result": {"acls": [{"adAccount": {"id": 99, "orgId": 1}}]}}
        obj_cases["acls: phần tử acl rác"] = (
            lambda method, path, *, org_id, step, body=None: (
                {"result": {"acls": ["junk", {"adAccount": {"id": 99, "orgId": 1}}]}} if path == "/acls"
                else {"result": {"currency": "USD", "timezone": "UTC"}}), "/acls")
        obj_cases["ad account 200 kèm error"] = (
            lambda method, path, *, org_id, step, body=None: (
                acl_ok if path == "/acls" else {"error": {"errors": [{"message": "x"}]}}), "/acls")
        for label, (fake, pth) in obj_cases.items():
            v1_res = v1_outcome(fake, api="v1", path=pth)[0]
            via, n, _ = v1_outcome(fake, api="auto", path=pth)
            chk(f"R7 {label}: --api v1 lỗi rõ, auto rơi v5", v1_res == "loud" and via == "v5" and n == 1000)
        via, n, pl = v1_outcome(ads_fake({"result": {"creativeType": "CUSTOM_PRODUCT_PAGE",
                                                     "destination": {"parameters": {"productPageId": "pp1"}}}}),
                                api="v1", path=ads_path)
        chk("R7 creative hợp lệ → v1 giữ creativeType + productPageId",
            via == "v1" and n == 1 and pl["data"][0]["productPageId"] == "pp1"
            and pl["data"][0]["creativeType"] == "CUSTOM_PRODUCT_PAGE")
        via, n, pl = v1_outcome(lambda method, path, *, org_id, step, body=None: (
            acl_ok if path == "/acls" else {"result": {"currency": "USD", "timezone": "UTC"}}), api="v1", path="/acls")
        chk("R7 acls hợp lệ → v1 mang currency + timeZone của ad account",
            via == "v1" and n == 1 and pl["data"][0]["currency"] == "USD" and pl["data"][0]["timeZone"] == "UTC")
    finally:
        AppleAdsClient.request_json = orig_rj

    # ---- R8: adAccountId chỉ tra theo orgId (không lấy adAccount có id trùng số orgId của ta)
    def fake_acls(self, method, path, **kw):
        return {"result": {"acls": [{"adAccount": {"id": 1000, "orgId": 555}},
                                    {"adAccount": {"id": 2000, "orgId": 1000}}]}}
    AppleAdsClient.request_json = fake_acls
    try:
        ca = AppleAdsV1Client(AsaConfig("a", "b", "c", "1000", Path("k"), Path("c")), api="v1", today=date(2026, 11, 9))
        acc_ok = ca.ad_account_for("1000")
        cb = AppleAdsV1Client(AsaConfig("a", "b", "c", "777", Path("k"), Path("c")), api="v1", today=date(2026, 11, 9))
        try:
            cb.ad_account_for("2000")   # 2000 chỉ là id adAccount, không phải orgId nào → không đoán
            miss_loud = False
        except V1NotTranslated:
            miss_loud = True
    finally:
        AppleAdsClient.request_json = orig_rj
    chk("R8 acls: org 1000 → adAccount 2000 (không lấy adAccount id=1000 của org 555); id không phải orgId → lỗi rõ",
        acc_ok == "2000" and miss_loud)
    print(f"{ok}/{total}")
    return 0 if ok == total else 1


def dict_get_any(dct: dict[str, Any], keys: Iterable[str]) -> Any:
    for key in keys:
        if key in dct and dct[key] is not None:
            return dct[key]
    return None


def extract_orgs(acls_payload: Any) -> list[dict[str, Any]]:
    data = acls_payload.get("data", acls_payload) if isinstance(acls_payload, dict) else acls_payload
    if not isinstance(data, list):
        return []
    orgs: list[dict[str, Any]] = []
    for item in data:
        if not isinstance(item, dict):
            continue
        attrs = item.get("attributes") if isinstance(item.get("attributes"), dict) else {}
        org_id = dict_get_any(item, ("orgId", "org_id", "id"))
        org_id = org_id if org_id is not None else dict_get_any(attrs, ("orgId", "org_id", "id"))
        org_name = dict_get_any(item, ("orgName", "org_name", "name"))
        org_name = org_name if org_name is not None else dict_get_any(attrs, ("orgName", "org_name", "name"))
        currency = dict_get_any(item, ("currency", "currencyCode"))
        currency = currency if currency is not None else dict_get_any(attrs, ("currency", "currencyCode"))
        if org_id is not None:
            orgs.append({"orgId": str(org_id), "orgName": org_name or "", "currency": currency or ""})
    return orgs


def fetch_and_store_org_id(client: AppleAdsClient, config: AsaConfig) -> str:
    payload = client.request_json("GET", "/acls", step="fetch_orgid_acls")
    orgs = extract_orgs(payload)
    if not orgs:
        raise RuntimeError(f"No orgs found in /acls response: {json.dumps(payload)[:1000]}")
    log("Accessible orgs:")
    for idx, org in enumerate(orgs, start=1):
        suffix = f", currency={org['currency']}" if org.get("currency") else ""
        log(f"  {idx}. orgId={org['orgId']}, orgName={org.get('orgName', '')}{suffix}")
    org_id = orgs[0]["orgId"]
    write_org_id(config.config_path, org_id)
    log(f"Using orgId={org_id}")
    return org_id


def parse_period(period: str) -> tuple[date, date, str]:
    match = re.fullmatch(r"(\d{4})-(\d{2})", period)
    if not match:
        raise SystemExit("--period must use YYYY-MM")
    year = int(match.group(1))
    month = int(match.group(2))
    start = date(year, month, 1)
    if month == 12:
        end = date(year + 1, 1, 1) - timedelta(days=1)
    else:
        end = date(year, month + 1, 1) - timedelta(days=1)
    return start, end, period


def parse_date(value: str, flag: str) -> date:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} must use YYYY-MM-DD") from exc


def resolve_date_range(args: argparse.Namespace) -> tuple[date, date, str]:
    if args.period:
        if args.start or args.end:
            raise SystemExit("Use either --period or --start/--end, not both.")
        return parse_period(args.period)
    if not args.start or not args.end:
        raise SystemExit("Provide --period YYYY-MM or both --start YYYY-MM-DD --end YYYY-MM-DD.")
    start = parse_date(args.start, "--start")
    end = parse_date(args.end, "--end")
    if end < start:
        raise SystemExit("--end must be on or after --start")
    return start, end, f"{start.isoformat()}_to_{end.isoformat()}"


def project_filename_token(projects: tuple[str, ...] | None) -> str:
    return "_".join(projects or ())


def default_output_path(
    period_token: str,
    *,
    projects: tuple[str, ...] | None = None,
    start: date | None = None,
    end: date | None = None,
) -> Path:
    project_token = project_filename_token(projects)
    if project_token:
        if start is None or end is None:
            raise ValueError("project-scoped keyword output requires start and end dates")
        filename = f"asa_api_keywords_{project_token}_{start.isoformat()}_{end.isoformat()}.csv"
    else:
        filename = f"asa_api_keywords_{period_token}.csv"
    return raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT) / filename


def default_campaign_daily_output_path(
    start: date,
    end: date,
    *,
    projects: tuple[str, ...] | None = None,
) -> Path:
    project_token = project_filename_token(projects)
    filename = (
        f"asa_campaign_daily_usd_{project_token}_{start.isoformat()}_{end.isoformat()}.csv"
        if project_token
        else f"asa_campaign_daily_usd_{start.isoformat()}_{end.isoformat()}.csv"
    )
    return (
        raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT)
        / filename
    )


def default_adgroup_daily_output_path(
    start: date,
    end: date,
    *,
    projects: tuple[str, ...] | None = None,
) -> Path:
    project_token = project_filename_token(projects)
    filename = (
        f"asa_adgroup_daily_usd_{project_token}_{start.isoformat()}_{end.isoformat()}.csv"
        if project_token
        else f"asa_adgroup_daily_usd_{start.isoformat()}_{end.isoformat()}.csv"
    )
    return (
        raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT)
        / filename
    )


def resolve_output_path(
    raw_path: str | None,
    period_token: str,
    *,
    projects: tuple[str, ...] | None = None,
    start: date | None = None,
    end: date | None = None,
) -> Path:
    if raw_path:
        out = Path(raw_path)
        if not out.is_absolute():
            out = ROOT / out
        return out
    return default_output_path(period_token, projects=projects, start=start, end=end)


def resolve_campaign_daily_output_path(
    raw_path: str | None,
    start: date,
    end: date,
    *,
    projects: tuple[str, ...] | None = None,
) -> Path:
    if raw_path:
        out = Path(raw_path)
        if not out.is_absolute():
            out = ROOT / out
        return out
    return default_campaign_daily_output_path(start, end, projects=projects)


def resolve_adgroup_daily_output_path(
    raw_path: str | None,
    start: date,
    end: date,
    *,
    projects: tuple[str, ...] | None = None,
) -> Path:
    if raw_path:
        out = Path(raw_path)
        if not out.is_absolute():
            out = ROOT / out
        return out
    return default_adgroup_daily_output_path(start, end, projects=projects)


def parse_projects(raw_projects: str | None) -> tuple[str, ...] | None:
    if not raw_projects:
        return None
    projects: list[str] = []
    seen: set[str] = set()
    for token in raw_projects.split(","):
        project = token.strip().upper()
        if not project:
            continue
        if not re.fullmatch(r"[A-Z0-9]+", project):
            raise SystemExit("--project must be a comma-separated list of app codes, e.g. MA or MA,MH.")
        if project not in seen:
            projects.append(project)
            seen.add(project)
    if not projects:
        raise SystemExit("--project must include at least one app code.")
    return tuple(projects)


def campaign_app_token(name: str) -> str:
    tokens = [token.strip() for token in re.split(r"[_-]+", str(name or "")) if token.strip()]
    if len(tokens) < 2:
        return ""
    return tokens[1].upper()


def campaign_matches_project(
    name: str,
    projects: tuple[str, ...] | set[str] | None,
    adam_id: str | None = None,
) -> bool:
    """Khớp theo adamId TRƯỚC (sự thật của Apple), rồi mới tới quy ước tên campaign."""
    if not projects:
        return True
    project_set = set(projects)
    if adam_id:
        if str(adam_id) in project_adam_id_set(project_set):
            return True
        # adamId CÓ và thuộc về một sản phẩm KHÁC trong danh mục ⇒ loại thẳng, KHÔNG hạ xuống
        # đối chiếu tên. Tên campaign mở đầu bằng MÃ THỊ TRƯỜNG, nên dấu hiệu tên của sản phẩm
        # này có thể trùng mã thị trường của sản phẩm khác: `PROJECT_NAME_SUBSTRINGS['HKR']`
        # chứa "hk", mà "hk" cũng là Hồng Kông, nên campaign `HK_<mã sản phẩm khác>_search`
        # (một sản phẩm khác chạy ở Hồng Kông) lọt vào file của HKR. Đo 16/09/2026 trên cửa
        # sổ 01/06/2025–15/09/2026: file HKR nhận
        # 1.468 dòng / 7.745 USD của MA, MJ, TJ — 43% số dòng là của sản phẩm khác, và không
        # cột nào trong file báo điều đó. Apple đã nói rõ campaign thuộc app nào thì lấy lời
        # Apple; đối chiếu tên chỉ còn là đường lui cho campaign KHÔNG có adamId.
        if str(adam_id) in PROJECT_ADAM_IDS.values():
            return False
    app_token = campaign_app_token(name)
    if app_token in project_set:
        return True
    text = str(name or "").lower()
    for project in project_set:
        for marker in PROJECT_NAME_SUBSTRINGS.get(project, set()):
            if marker in text:
                return True
    return False


def filter_campaigns_by_project(
    campaigns: list[dict[str, str]],
    projects: tuple[str, ...] | None,
) -> list[dict[str, str]]:
    if not projects:
        return campaigns
    return [
        campaign
        for campaign in campaigns
        if campaign_matches_project(campaign.get("campaignName", ""), projects,
                                    adam_id=campaign.get("adamId"))
    ]


def campaign_id_values(campaign_id_filter: str | Iterable[str] | None) -> list[str]:
    if campaign_id_filter is None:
        return []
    if isinstance(campaign_id_filter, str):
        values = [campaign_id_filter]
    else:
        values = [str(campaign_id) for campaign_id in campaign_id_filter]
    return [value for value in values if value]


def campaign_market(name: str) -> str:
    token = str(name or "").split("_", 1)[0].strip().upper()
    if re.fullmatch(r"[A-Z]{2}", token):
        return token
    return "Other"


def _campaign_taxonomy() -> list:
    """Bảng phân loại campaign của dự án đang chạy — đọc config/paid_ads_engines.json.

    Bảng cũ nằm cứng trong file và có một tier riêng của lĩnh vực sản phẩm hiện tại;
    dự án khác không có tier đó nhưng vẫn bị chấm theo nó.
    """
    import json as _json

    try:
        cfg = _json.loads((ROOT / "config" / "paid_ads_engines.json").read_text(encoding="utf-8-sig"))
    except Exception:
        cfg = {}
    tax = cfg.get("campaign_taxonomy") or {}
    return tax.get(project_code()) or tax.get("_default") or []


_CAMPAIGN_TAXONOMY = _campaign_taxonomy()


def classify_campaign(name: str) -> str:
    text = str(name or "").lower()
    for tier, marker in _CAMPAIGN_TAXONOMY:
        if str(marker).lower() in text:
            return tier
    return "Other"


def decimal_value(value: Any) -> Decimal:
    if isinstance(value, dict):
        value = dict_get_any(value, ("amount", "value"))
    if value in ("", None):
        return Decimal("0")
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return Decimal("0")


def int_value(value: Any) -> int:
    try:
        return int(decimal_value(value).to_integral_value())
    except (InvalidOperation, ValueError):
        return 0


def pagination_total(payload: Any) -> int | None:
    candidates: list[Any] = []
    if isinstance(payload, dict):
        candidates.extend([payload.get("pagination")])
        data = payload.get("data")
        if isinstance(data, dict):
            candidates.extend([data.get("pagination")])
            response = data.get("reportingDataResponse")
            if isinstance(response, dict):
                candidates.extend([response.get("pagination")])
        response = payload.get("reportingDataResponse")
        if isinstance(response, dict):
            candidates.extend([response.get("pagination")])
    for candidate in candidates:
        if isinstance(candidate, dict):
            total = dict_get_any(candidate, ("totalResults", "total", "totalRecords"))
            if total is not None:
                try:
                    return int(total)
                except (TypeError, ValueError):
                    pass
    return None


def payload_rows(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, dict):
        data = payload.get("data")
        if isinstance(data, list):
            return [row for row in data if isinstance(row, dict)]
        if isinstance(data, dict):
            reporting = data.get("reportingDataResponse")
            if isinstance(reporting, dict):
                rows = reporting.get("row") or reporting.get("rows")
                if isinstance(rows, list):
                    return [row for row in rows if isinstance(row, dict)]
            rows = data.get("row") or data.get("rows")
            if isinstance(rows, list):
                return [row for row in rows if isinstance(row, dict)]
        reporting = payload.get("reportingDataResponse")
        if isinstance(reporting, dict):
            rows = reporting.get("row") or reporting.get("rows")
            if isinstance(rows, list):
                return [row for row in rows if isinstance(row, dict)]
        rows = payload.get("row") or payload.get("rows")
        if isinstance(rows, list):
            return [row for row in rows if isinstance(row, dict)]
    return []


def list_campaigns(client: AppleAdsClient, org_id: str, limit: int = 1000) -> list[dict[str, str]]:
    campaigns: list[dict[str, str]] = []
    offset = 0
    while True:
        payload = client.request_json(
            "GET",
            "/campaigns",
            step="list_campaigns",
            org_id=org_id,
            params={"offset": offset, "limit": limit},
        )
        rows = payload_rows(payload)
        for item in rows:
            attrs = item.get("attributes") if isinstance(item.get("attributes"), dict) else {}
            campaign_id = dict_get_any(item, ("id", "campaignId"))
            campaign_id = campaign_id if campaign_id is not None else dict_get_any(attrs, ("id", "campaignId"))
            name = dict_get_any(item, ("name", "campaignName"))
            name = name if name is not None else dict_get_any(attrs, ("name", "campaignName"))
            adam = dict_get_any(item, ("adamId",))
            adam = adam if adam is not None else dict_get_any(attrs, ("adamId",))
            if adam is None:
                app = item.get("app") if isinstance(item.get("app"), dict) else attrs.get("app")
                if isinstance(app, dict):
                    adam = dict_get_any(app, ("adamId", "id"))
            if campaign_id is not None:
                campaigns.append({
                    "campaignId": str(campaign_id),
                    "campaignName": str(name or ""),
                    "adamId": str(adam) if adam is not None else "",
                })
        total = pagination_total(payload)
        offset += len(rows)
        if not rows:
            break
        if total is not None and offset >= total:
            break
        if len(rows) < limit and total is None:
            break
    return campaigns


def extra_sources_for(
    projects: tuple[str, ...] | None,
    *,
    config_path: str | Path,
    primary_org: str,
    api: str = "auto",
) -> list[tuple[Any, str]]:
    """Tài khoản Apple Ads PHỤ của sản phẩm — `asa_extra_credentials` (danh sách file chìa) trong config/projects.json.

    Có sản phẩm chạy ở HAI tài khoản Apple Ads (vd HJ/TJ: org 173550 + org 8496940) mà mọi file đọc phía sau chỉ nhận MỘT
    file theo sản phẩm → số tài khoản phụ phải vào CHUNG file đó. Trả [(client, orgId)] của các tài khoản phụ (khác org
    chính); mỗi chìa vẫn là chìa của chính tài khoản đó — không dùng chéo. Chỉ gắn thêm khi `--config` là chìa MẶC ĐỊNH
    của sản phẩm: truyền chìa khác bằng tay = muốn đọc đúng tài khoản đó, không kéo thêm tài khoản khác vào."""
    if not projects:
        return []
    try:
        is_default = Path(config_path).resolve() == DEFAULT_CONFIG.resolve()
    except OSError:
        is_default = False
    if not is_default:
        return []
    from registry import project  # noqa: PLC0415

    out: list[tuple[Any, str]] = []
    seen = {str(primary_org)}
    for code in projects:
        for rel in (project(code) or {}).get("asa_extra_credentials") or []:
            cfg = load_config(ROOT / str(rel))
            if not cfg.org_id:
                raise SystemExit(f"asa_extra_credentials của {code}: {rel} chưa có orgId — điền orgId vào file chìa "
                                 "(không đoán).")
            if str(cfg.org_id) in seen:
                continue
            seen.add(str(cfg.org_id))
            out.append((make_client(cfg, api=api), str(cfg.org_id)))
            log(f"Tài khoản Apple Ads phụ của {code}: orgId={cfg.org_id} ({rel})")
    return out


def collect_campaign_work(
    client: AppleAdsClient,
    org_id: str,
    extra_sources: Sequence[tuple[Any, str]],
    projects: tuple[str, ...] | None,
) -> list[tuple[Any, str, dict[str, str]]]:
    """Chiến dịch (đã gạn theo sản phẩm) của tài khoản chính + các tài khoản phụ, mỗi chiến dịch kèm đúng (client, orgId)
    của tài khoản chứa nó. Không có tài khoản phụ → hành vi và log y như cũ. Một campaignId xuất hiện ở hai tài khoản
    = dừng (không biết tính bên nào, gộp là đếm đôi)."""
    work: list[tuple[Any, str, dict[str, str]]] = []
    owner: dict[str, str] = {}
    multi = bool(extra_sources)
    for cl, org in [(client, org_id), *extra_sources]:
        suffix = f" (org {org})" if multi else ""
        found = list_campaigns(cl, org)
        log(f"Campaigns found: {len(found)}{suffix}")
        found = filter_campaigns_by_project(found, projects)
        if projects:
            log(f"Campaigns after project filter ({project_filename_token(projects)}): {len(found)}{suffix}")
        for camp in found:
            cid = camp["campaignId"]
            if cid in owner:
                raise SystemExit(f"campaignId {cid} có ở cả org {owner[cid]} và org {org} — không gộp được hai tài khoản "
                                 "(sẽ đếm đôi); kiểm lại chìa của từng tài khoản.")
            owner[cid] = org
            work.append((cl, org, camp))
    return work


def money_amount(value: Any) -> str:
    if isinstance(value, dict):
        amount = dict_get_any(value, ("amount", "value"))
        return "" if amount is None else str(amount)
    if value is None:
        return ""
    return str(value)


def money_currency(value: Any) -> str:
    if isinstance(value, dict):
        currency = dict_get_any(value, ("currency", "currencyCode"))
        return "" if currency is None else str(currency)
    return ""


def numeric_or_blank(value: Any) -> Decimal | int | float | str:
    """Return CSV-friendly numeric values while preserving blanks."""
    if isinstance(value, dict):
        value = dict_get_any(value, ("amount", "value"))
    if value is None:
        return ""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, (int, float, Decimal)):
        return value
    text = str(value).strip()
    if not text or text.lower() == "null":
        return ""
    try:
        return Decimal(text)
    except (InvalidOperation, ValueError):
        return text


def json_number_or_none(value: Any) -> int | float | None:
    numeric = numeric_or_blank(value)
    if numeric == "":
        return None
    if isinstance(numeric, Decimal):
        if numeric == numeric.to_integral_value():
            return int(numeric)
        return float(numeric)
    if isinstance(numeric, (int, float)):
        return numeric
    return None


def metric_csv_value(record: dict[str, Any], field: str) -> Decimal | int | float | str:
    return numeric_or_blank(record.get(field))


def no_keyword_error(exc: AsaApiError) -> bool:
    body = exc.body.upper()
    return exc.status_code in (400, 404) and "DOES NOT CONTAIN" in body and "KEYWORD" in body


def iso_datetime_date(value: Any) -> date | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    # Apple Ads timestamps are usually timezone-less ISO strings with milliseconds.
    match = re.match(r"^(\d{4}-\d{2}-\d{2})", text)
    if not match:
        return None
    try:
        return parse_date(match.group(1), "campaign timestamp")
    except SystemExit:
        return None


def metric_value(record: dict[str, Any], keys: Iterable[str]) -> str:
    value = dict_get_any(record, keys)
    if value is None:
        return ""
    return str(value)


def report_granularity_rows(row: dict[str, Any]) -> list[dict[str, Any]]:
    granularity = (
        row.get("granularity")
        or row.get("granularityData")
        or row.get("granularityRows")
        or row.get("daily")
    )
    if isinstance(granularity, list):
        return [entry for entry in granularity if isinstance(entry, dict)]
    if "date" in row or "startTime" in row:
        return [row]
    return []


def flatten_keyword_report_row(
    row: dict[str, Any],
    *,
    org_id: str,
    campaign_id: str,
    campaign_name: str,
) -> list[dict[str, str]]:
    metadata = row.get("metadata") if isinstance(row.get("metadata"), dict) else {}
    ad_group_id = dict_get_any(metadata, ("adGroupId", "adgroupId", "adGroupID"))
    keyword = dict_get_any(metadata, ("keyword", "keywordText", "text"))
    match_type = dict_get_any(metadata, ("matchType", "keywordMatchType"))

    flattened: list[dict[str, str]] = []
    for record in report_granularity_rows(row):
        local_spend = record.get("localSpend")
        avg_cpt = record.get("avgCPT")
        avg_cpa = record.get("avgCPA")
        currency = (
            money_currency(local_spend)
            or money_currency(avg_cpt)
            or money_currency(avg_cpa)
            or str(dict_get_any(record, ("currency", "currencyCode")) or "")
        )
        date_value = dict_get_any(record, ("date", "startTime"))
        flattened.append(
            {
                "date": "" if date_value is None else str(date_value),
                "orgId": org_id,
                "campaignId": campaign_id,
                "campaignName": campaign_name,
                "adGroupId": "" if ad_group_id is None else str(ad_group_id),
                "keyword": "" if keyword is None else str(keyword),
                "matchType": "" if match_type is None else str(match_type),
                "impressions": metric_value(record, ("impressions",)),
                "taps": metric_value(record, ("taps",)),
                "installs": metric_value(record, ("totalInstalls", "tapInstalls", "installs")),
                "spend": money_amount(local_spend),
                "currency": currency,
                "avgCPT": money_amount(avg_cpt),
                "avgCPA": money_amount(avg_cpa),
                "ttr": metric_value(record, ("ttr",)),
                "conversionRate": metric_value(record, ("conversionRate",)),
            }
        )
    return flattened


def fetch_keyword_rows_for_campaign(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaign_id: str,
    campaign_name: str,
    start: date,
    end: date,
    limit: int = 1000,
) -> list[dict[str, str]]:
    output_rows: list[dict[str, str]] = []
    offset = 0
    while True:
        body = {
            "startTime": start.isoformat(),
            "endTime": end.isoformat(),
            "granularity": "DAILY",
            "selector": {
                "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
                "pagination": {"offset": offset, "limit": limit},
            },
            "returnRowTotals": False,
            "returnRecordsWithNoMetrics": False,
        }
        try:
            payload = client.request_json(
                "POST",
                f"/reports/campaigns/{campaign_id}/keywords",
                step=f"keyword_report_campaign_{campaign_id}",
                org_id=org_id,
                json_body=body,
            )
        except AsaApiError as exc:
            if exc.status_code == 400 and "DOES NOT CONTAIN KEYWORD" in exc.body.upper():
                log(f"  skipped: campaign has no keyword report ({exc.body})")
                return output_rows
            raise
        rows = payload_rows(payload)
        for row in rows:
            output_rows.extend(
                flatten_keyword_report_row(
                    row,
                    org_id=org_id,
                    campaign_id=campaign_id,
                    campaign_name=campaign_name,
                )
            )
        total = pagination_total(payload)
        offset += len(rows)
        if not rows:
            break
        if total is not None and offset >= total:
            break
        if len(rows) < limit and total is None:
            break
    return output_rows


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_csv_sample(path: Path, n: int = 5) -> list[dict[str, str]]:
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [row for _, row in zip(range(n), reader)]


def pull_keywords(
    client: AppleAdsClient,
    *,
    org_id: str,
    start: date,
    end: date,
    out_path: Path,
    projects: tuple[str, ...] | None = None,
    extra_sources: Sequence[tuple[Any, str]] = (),
) -> tuple[int, int]:
    work = collect_campaign_work(client, org_id, extra_sources, projects)
    campaigns = [c for _, _, c in work]
    all_rows: list[dict[str, str]] = []
    for idx, (client, org_id, campaign) in enumerate(work, start=1):
        campaign_id = campaign["campaignId"]
        campaign_name = campaign["campaignName"]
        log(f"[{idx}/{len(campaigns)}] Keyword report campaignId={campaign_id} name={campaign_name}")
        # Apple từ chối cửa sổ dài với granularity DAILY ("Date range ... is not valid for
        # granularity DAILY") → cắt lát 30 ngày như các stage khác trong file này. Tổng cả
        # cửa sổ không đổi: granularity chỉ quyết định cách chia thời gian.
        rows: list[dict[str, str]] = []
        for chunk_start, chunk_end in date_chunks(start, end, max_days=30):
            rows.extend(
                fetch_keyword_rows_for_campaign(
                    client,
                    org_id=org_id,
                    campaign_id=campaign_id,
                    campaign_name=campaign_name,
                    start=chunk_start,
                    end=chunk_end,
                )
            )
        log(f"  rows={len(rows)}")
        all_rows.extend(rows)
    write_csv(out_path, all_rows)
    log(f"Keyword rows written: {len(all_rows)}")
    log(f"CSV path: {out_path}")
    return len(campaigns), len(all_rows)


def install_split_columns(row: dict[str, Any]) -> dict[str, str]:
    """Tap-through vs view-through install split (Apple tra ve trong cung record)."""
    return {field: str(int_value(row.get(field))) for field in INSTALL_SPLIT_FIELDS}


def campaign_daily_output_row(
    row: dict[str, Any],
    campaign_lookup: dict[str, str],
    adam_lookup: dict[str, str] | None = None,
) -> dict[str, str]:
    campaign_id = str(row.get("campaignId") or "")
    campaign_name = str(row.get("campaignName") or campaign_lookup.get(campaign_id) or "")
    if not campaign_name:
        campaign_name = "(Unknown campaign)"
    spend = decimal_value(row.get("localSpend"))
    installs = int_value(row.get("totalInstalls") if row.get("totalInstalls") not in ("", None) else row.get("tapInstalls"))
    return {
        "date": str(row.get("date") or "")[:10],
        "campaignId": campaign_id,
        "campaignName": campaign_name,
        "adamId": str((adam_lookup or {}).get(campaign_id) or row.get("adamId") or ""),
        "market": campaign_market(campaign_name),
        "loai_campaign": classify_campaign(campaign_name),
        "impressions": str(int_value(row.get("impressions"))),
        "taps": str(int_value(row.get("taps"))),
        "installs": str(installs),
        "spend": format_decimal(spend, "0.0001"),
        "currency": str(row.get("currency") or "USD"),
        **install_split_columns(row),
    }


def write_campaign_daily_csv(path: Path, rows: list[dict[str, str]]) -> None:
    write_csv_with_fields(path, CAMPAIGN_DAILY_FIELDS, rows)


def summarize_campaign_daily(rows: list[dict[str, str]]) -> tuple[int, int, Decimal]:
    campaigns = {row.get("campaignId") or row.get("campaignName") or "" for row in rows}
    campaigns.discard("")
    total_spend = Decimal("0")
    for row in rows:
        total_spend += decimal_value(row.get("spend"))
    return len(campaigns), len(rows), total_spend


def adgroup_daily_output_row(
    row: dict[str, Any],
    *,
    campaign_id: str,
    campaign_name: str,
    adgroup_lookup: dict[str, str],
) -> dict[str, str]:
    adgroup_id = str(row.get("adGroupId") or "")
    adgroup_name = str(row.get("adGroupName") or adgroup_lookup.get(adgroup_id) or "")
    spend = decimal_value(row.get("localSpend"))
    installs = int_value(row.get("totalInstalls") if row.get("totalInstalls") not in ("", None) else row.get("tapInstalls"))
    return {
        "date": str(row.get("date") or "")[:10],
        "campaignId": campaign_id,
        "campaignName": campaign_name,
        "adGroupId": adgroup_id,
        "adGroupName": adgroup_name,
        "market": campaign_market(campaign_name),
        "loai_campaign": classify_campaign(campaign_name),
        "impressions": str(int_value(row.get("impressions"))),
        "taps": str(int_value(row.get("taps"))),
        "installs": str(installs),
        "spend": format_decimal(spend, "0.0001"),
        "currency": str(row.get("currency") or "USD"),
        **install_split_columns(row),
    }


def write_adgroup_daily_csv(path: Path, rows: list[dict[str, str]]) -> None:
    write_csv_with_fields(path, ADGROUP_DAILY_FIELDS, rows)


def summarize_adgroup_daily(rows: list[dict[str, str]]) -> tuple[int, int, int, Decimal]:
    campaigns = {row.get("campaignId") or row.get("campaignName") or "" for row in rows}
    adgroups = {row.get("adGroupId") or row.get("adGroupName") or "" for row in rows}
    campaigns.discard("")
    adgroups.discard("")
    total_spend = Decimal("0")
    for row in rows:
        total_spend += decimal_value(row.get("spend"))
    return len(campaigns), len(adgroups), len(rows), total_spend


def assert_adgroup_daily_rows(
    rows: list[dict[str, str]],
    *,
    projects: tuple[str, ...] | None,
    adam_lookup: dict[str, str] | None = None,
) -> None:
    """`adam_lookup` = campaignId -> adamId, lấy từ chính danh sách campaign đã lọc.

    Dòng cấp ad group KHÔNG mang cột adamId, nên nếu chỉ soi tên campaign thì sản phẩm có quy
    ước đặt tên khác mã sản phẩm sẽ bị coi là "ngoài dự án" và cả lượt kéo dừng — dù campaign
    đã được lọc đúng app ở bước trước.
    """
    if projects:
        mismatches = [
            row
            for row in rows
            if not campaign_matches_project(
                row.get("campaignName", ""), projects,
                adam_id=row.get("adamId") or (adam_lookup or {}).get(str(row.get("campaignId") or "")))
        ]
        if mismatches:
            sample = "; ".join(row.get("campaignName", "") for row in mismatches[:5])
            raise RuntimeError(
                f"one-product assertion failed: {len(mismatches)} rows outside project "
                f"{project_filename_token(projects)}. Sample: {sample}"
            )
        log(f"one-product assertion: OK ({len(rows)} rows, project={project_filename_token(projects)})")

    missing_names = [row for row in rows if not str(row.get("adGroupName") or "").strip()]
    if missing_names:
        sample = "; ".join(
            f"{row.get('campaignId')}/{row.get('adGroupId')}" for row in missing_names[:5]
        )
        raise RuntimeError(
            f"adGroupName assertion failed: {len(missing_names)} rows have blank adGroupName. "
            f"Sample: {sample}"
        )
    log("adGroupName assertion: OK (0 blank)")


def campaign_daily_spend_for_window(
    *,
    start: date,
    end: date,
    projects: tuple[str, ...] | None,
) -> tuple[Decimal | None, Path | None]:
    exact_path = default_campaign_daily_output_path(start, end, projects=projects)
    project_token = project_filename_token(projects)
    pattern = (
        f"asa_campaign_daily_usd_{project_token}_*.csv"
        if project_token
        else "asa_campaign_daily_usd_*.csv"
    )
    candidates = [exact_path] if exact_path.is_file() else []
    candidates.extend(
        path
        for path in sorted(DATA_CLEANED_DIR.glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
        if path not in candidates
    )
    for path in candidates:
        total = Decimal("0")
        row_count = 0
        with path.open("r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                day_text = str(row.get("date") or "")[:10]
                if not day_text:
                    continue
                try:
                    day = parse_date(day_text, "campaign daily date")
                except SystemExit:
                    continue
                if day < start or day > end:
                    continue
                if projects and not campaign_matches_project(row.get("campaignName", ""), projects,
                                                             adam_id=row.get("adamId")):
                    continue
                total += decimal_value(row.get("spend"))
                row_count += 1
        if row_count:
            return total, path
    return None, None


def log_adgroup_campaign_spend_check(
    *,
    adgroup_spend: Decimal,
    start: date,
    end: date,
    projects: tuple[str, ...] | None,
) -> None:
    campaign_spend, path = campaign_daily_spend_for_window(start=start, end=end, projects=projects)
    if campaign_spend is None or path is None:
        log("Adgroup/campaign-daily spend check: SKIP | no campaign-daily file covering the same window")
        return
    diff = adgroup_spend - campaign_spend
    diff_abs = abs(diff)
    diff_pct = Decimal("0") if campaign_spend == 0 else (diff_abs / abs(campaign_spend) * Decimal("100"))
    ok = diff_abs <= Decimal("0.01") or diff_pct <= Decimal("0.1")
    log(
        "Adgroup/campaign-daily spend check: "
        f"{'YES' if ok else 'NO'} | "
        f"adgroup={format_decimal(adgroup_spend, '0.01')} | "
        f"campaign={format_decimal(campaign_spend, '0.01')} | "
        f"diff={format_decimal(diff, '0.01')} | "
        f"diff_pct={format_decimal(diff_pct, '0.0001')}% | "
        f"source={path}"
    )


def pull_campaign_daily_from_keywords(
    client: AppleAdsClient,
    *,
    org_id: str,
    start: date,
    end: date,
    out_path: Path,
    projects: tuple[str, ...] | None = None,
    coverage_check: bool = True,
) -> tuple[int, int, Decimal]:
    campaigns = list_campaigns(client, org_id)
    log(f"Campaigns found: {len(campaigns)}")
    campaigns = filter_campaigns_by_project(campaigns, projects)
    if projects:
        log(f"Campaigns after project filter ({project_filename_token(projects)}): {len(campaigns)}")
    agg: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    for idx, campaign in enumerate(campaigns, start=1):
        campaign_id = campaign["campaignId"]
        campaign_name = campaign["campaignName"]
        log(f"[{idx}/{len(campaigns)}] Fallback keyword aggregate campaignId={campaign_id} name={campaign_name}")
        rows: list[dict[str, str]] = []
        chunks = date_chunks(start, end, max_days=30)
        for chunk_start, chunk_end in chunks:
            rows.extend(
                fetch_keyword_rows_for_campaign(
                    client,
                    org_id=org_id,
                    campaign_id=campaign_id,
                    campaign_name=campaign_name,
                    start=chunk_start,
                    end=chunk_end,
                )
            )
        for row in rows:
            day = str(row.get("date") or "")[:10]
            if not day:
                continue
            currency = str(row.get("currency") or "USD")
            key = (day, campaign_id, campaign_name, currency)
            if key not in agg:
                agg[key] = {"impressions": 0, "taps": 0, "installs": 0, "spend": Decimal("0")}
            slot = agg[key]
            slot["impressions"] += int_value(row.get("impressions"))
            slot["taps"] += int_value(row.get("taps"))
            slot["installs"] += int_value(row.get("installs"))
            slot["spend"] += decimal_value(row.get("spend"))
        log(f"  keyword_rows={len(rows)}")

    output_rows: list[dict[str, str]] = []
    for (day, campaign_id, campaign_name, currency), values in sorted(agg.items()):
        output_rows.append(
            {
                "date": day,
                "campaignId": campaign_id,
                "campaignName": campaign_name,
                "market": campaign_market(campaign_name),
                "loai_campaign": classify_campaign(campaign_name),
                "impressions": str(values["impressions"]),
                "taps": str(values["taps"]),
                "installs": str(values["installs"]),
                "spend": format_decimal(values["spend"], "0.0001"),
                "currency": currency,
            }
        )
    write_campaign_daily_csv(out_path, output_rows)
    campaign_count, row_count, total_spend = summarize_campaign_daily(output_rows)
    log(f"Campaign daily fallback rows written: {row_count}")
    log(f"CSV path: {out_path}")
    return campaign_count, row_count, total_spend


def campaign_daily_truth(
    client: AppleAdsClient,
    *,
    org_id: str,
    start: date,
    end: date,
    projects: tuple[str, ...] | None,
    campaigns: list[dict[str, Any]],
) -> tuple[dict[str, Decimal], list[str]]:
    """Chi theo NGÀY hỏi lại bằng đường KHÔNG lọc — mốc để soi lượt kéo vừa rồi.

    Lượt kéo chính gửi kèm `campaignId` vào bộ lọc phía Apple. Bộ lọc kiểu này đã được
    đo là làm Meta âm thầm bỏ sót dòng (14/09/2026: lọc đúng một mã campaign đang chi
    203.681 VND vẫn trả 0 dòng), nên không thể vừa lọc vừa tự nhận là đủ. Ở đây hỏi
    TOÀN TÀI KHOẢN rồi mới gạn về sản phẩm ở phía mình — cùng một nguồn nhưng khác
    đường, đủ để lộ ra phần bộ lọc nuốt mất.

    Gạn theo MÃ APP (`adamId`) trước, tên campaign chỉ là đường lui: đổi quy ước đặt
    tên một lần là gán sai hàng loạt mà không có gì báo.
    """
    adam_lookup = {
        str(c.get("campaignId")): str(c.get("adamId") or "")
        for c in campaigns
        if c.get("adamId")
    }
    name_lookup = {str(c.get("campaignId")): str(c.get("campaignName") or "") for c in campaigns}
    truth: dict[str, Decimal] = {}
    notes: list[str] = []
    for chunk_start, chunk_end in date_chunks(start, end, max_days=30):
        try:
            rows, _ = fetch_daily_report(
                client,
                org_id=org_id,
                path="/reports/campaigns",
                level="campaign",
                label=f"coverage_truth_{chunk_start.isoformat()}_{chunk_end.isoformat()}",
                start=chunk_start,
                end=chunk_end,
                campaign_id_filter=None,
            )
        except AsaApiError as exc:
            notes.append(f"{chunk_start.isoformat()}..{chunk_end.isoformat()}: HTTP {exc.status_code}")
            continue
        for row in rows:
            day = str(row.get("date") or "")[:10]
            if not day:
                continue
            cid = str(row.get("campaignId") or "")
            if not campaign_matches_project(
                name_lookup.get(cid, str(row.get("campaignName") or "")),
                projects,
                adam_id=adam_lookup.get(cid),
            ):
                continue
            truth[day] = truth.get(day, Decimal("0")) + Decimal(str(row.get("localSpend") or 0))
    return truth, notes


def pull_campaign_daily(
    client: AppleAdsClient,
    *,
    org_id: str,
    start: date,
    end: date,
    out_path: Path,
    projects: tuple[str, ...] | None = None,
    coverage_check: bool = True,
    extra_sources: Sequence[tuple[Any, str]] = (),
) -> tuple[int, int, Decimal]:
    if extra_sources:
        return pull_campaign_daily_multi(
            client, org_id=org_id, extra_sources=extra_sources, start=start, end=end,
            out_path=out_path, projects=projects, coverage_check=coverage_check,
        )
    campaigns = list_campaigns(client, org_id)
    log(f"Campaigns found: {len(campaigns)}")
    campaigns = filter_campaigns_by_project(campaigns, projects)
    if projects:
        log(f"Campaigns after project filter ({project_filename_token(projects)}): {len(campaigns)}")
    if not campaigns:
        write_campaign_daily_csv(out_path, [])
        log("Campaign daily rows written: 0")
        log(f"CSV path: {out_path}")
        return 0, 0, Decimal("0")
    campaign_lookup = {campaign["campaignId"]: campaign["campaignName"] for campaign in campaigns}
    adam_lookup = {
        str(c.get("campaignId")): str(c.get("adamId") or "")
        for c in campaigns
        if c.get("adamId")
    }
    campaign_id_filter = [campaign["campaignId"] for campaign in campaigns] if projects else None
    chunks = date_chunks(start, end, max_days=30)
    if len(chunks) > 1:
        log(f"Campaign daily chunks: {len(chunks)} x <=30 days")
    if campaign_id_filter:
        log(f"Campaign daily server-side campaignId filter values: {len(campaign_id_filter)}")
    try:
        report_rows: list[dict[str, Any]] = []
        for chunk_index, (chunk_start, chunk_end) in enumerate(chunks, start=1):
            log(f"  chunk {chunk_index}/{len(chunks)}: {chunk_start.isoformat()} to {chunk_end.isoformat()}")
            chunk_rows, _ = fetch_daily_report(
                client,
                org_id=org_id,
                path="/reports/campaigns",
                level="campaign",
                label=f"campaign_daily_report_all_{chunk_start.isoformat()}_{chunk_end.isoformat()}",
                start=chunk_start,
                end=chunk_end,
                campaign_id_filter=campaign_id_filter,
            )
            report_rows.extend(chunk_rows)
    except AsaApiError as exc:
        log(
            "Campaign-level daily report unavailable; falling back to keyword-level aggregation. "
            f"Reason: HTTP {exc.status_code}"
        )
        return pull_campaign_daily_from_keywords(
            client,
            org_id=org_id,
            start=start,
            end=end,
            out_path=out_path,
            projects=projects,
        )

    output_rows = [
        output_row
        for row in report_rows
        for output_row in [campaign_daily_output_row(row, campaign_lookup, adam_lookup)]
        if str(row.get("date") or "")[:10]
        and campaign_matches_project(output_row["campaignName"], projects,
                                     adam_id=output_row.get("adamId"))
    ]
    output_rows.sort(key=lambda row: (row["date"], row["campaignName"], row["campaignId"]))
    write_campaign_daily_csv(out_path, output_rows)
    campaign_count, row_count, total_spend = summarize_campaign_daily(output_rows)
    log(f"Campaign daily rows written: {row_count}")
    log(f"CSV path: {out_path}")
    if coverage_check:
        truth, notes = campaign_daily_truth(
            client, org_id=org_id, start=start, end=end, projects=projects, campaigns=campaigns
        )
        check_day_coverage(
            channel="asa",
            project=PROJECT,
            start=start,
            end=end,
            landed=daily_from_rows(output_rows, spend_key="spend", start=start, end=end),
            truth=truth,
            ledger_path=out_path.parent.parent / "_pull_coverage.json",
            currency="USD",
            notes=notes,
            log=log,
            truth_source=coverage_truth_label(client),
        )
    return campaign_count, row_count, total_spend


def pull_campaign_daily_multi(
    client: AppleAdsClient,
    *,
    org_id: str,
    extra_sources: Sequence[tuple[Any, str]],
    start: date,
    end: date,
    out_path: Path,
    projects: tuple[str, ...] | None,
    coverage_check: bool,
) -> tuple[int, int, Decimal]:
    """Như pull_campaign_daily nhưng cho sản phẩm chạy ở NHIỀU tài khoản Apple Ads: mỗi tài khoản kéo bằng chìa của nó,
    dòng gộp vào MỘT file, độ phủ đối chiếu trên TỔNG các tài khoản.

    Khác bản một tài khoản ở đúng một chỗ: báo cáo cấp campaign của BẤT KỲ tài khoản nào lỗi thì DỪNG, không rơi về
    đường tổng-hợp-từ-keyword — đường lui đó chỉ biết một tài khoản, dùng nó là lặng lẽ thiếu số của tài khoản kia."""
    output_rows: list[dict[str, str]] = []
    truth_total: dict[str, Decimal] = {}
    truth_notes: list[str] = []
    owner: dict[str, str] = {}
    chunks = date_chunks(start, end, max_days=30)
    for cl, org in [(client, org_id), *extra_sources]:
        found = list_campaigns(cl, org)
        log(f"Campaigns found: {len(found)} (org {org})")
        campaigns = filter_campaigns_by_project(found, projects)
        if projects:
            log(f"Campaigns after project filter ({project_filename_token(projects)}): {len(campaigns)} (org {org})")
        for camp in campaigns:
            cid = camp["campaignId"]
            if cid in owner:
                raise SystemExit(f"campaignId {cid} có ở cả org {owner[cid]} và org {org} — không gộp được hai tài khoản "
                                 "(sẽ đếm đôi); kiểm lại chìa của từng tài khoản.")
            owner[cid] = org
        if not campaigns:
            continue
        campaign_lookup = {c["campaignId"]: c["campaignName"] for c in campaigns}
        adam_lookup = {str(c.get("campaignId")): str(c.get("adamId") or "") for c in campaigns if c.get("adamId")}
        campaign_id_filter = [c["campaignId"] for c in campaigns] if projects else None
        report_rows: list[dict[str, Any]] = []
        for chunk_index, (chunk_start, chunk_end) in enumerate(chunks, start=1):
            log(f"  org {org} chunk {chunk_index}/{len(chunks)}: {chunk_start.isoformat()} to {chunk_end.isoformat()}")
            chunk_rows, _ = fetch_daily_report(
                cl,
                org_id=org,
                path="/reports/campaigns",
                level="campaign",
                label=f"campaign_daily_report_all_{org}_{chunk_start.isoformat()}_{chunk_end.isoformat()}",
                start=chunk_start,
                end=chunk_end,
                campaign_id_filter=campaign_id_filter,
            )
            report_rows.extend(chunk_rows)
        rows_org = [
            output_row
            for row in report_rows
            for output_row in [campaign_daily_output_row(row, campaign_lookup, adam_lookup)]
            if str(row.get("date") or "")[:10]
            and campaign_matches_project(output_row["campaignName"], projects, adam_id=output_row.get("adamId"))
        ]
        log(f"  org {org}: {len(rows_org)} dòng campaign-ngày")
        output_rows.extend(rows_org)
        if coverage_check:
            truth, notes = campaign_daily_truth(
                cl, org_id=org, start=start, end=end, projects=projects, campaigns=campaigns
            )
            for day, val in truth.items():
                truth_total[day] = truth_total.get(day, Decimal("0")) + val
            truth_notes.extend(f"org {org}: {n}" for n in notes)
    output_rows.sort(key=lambda row: (row["date"], row["campaignName"], row["campaignId"]))
    write_campaign_daily_csv(out_path, output_rows)
    campaign_count, row_count, total_spend = summarize_campaign_daily(output_rows)
    log(f"Campaign daily rows written: {row_count}")
    log(f"CSV path: {out_path}")
    if coverage_check:
        check_day_coverage(
            channel="asa",
            project=PROJECT,
            start=start,
            end=end,
            landed=daily_from_rows(output_rows, spend_key="spend", start=start, end=end),
            truth=truth_total,
            ledger_path=out_path.parent.parent / "_pull_coverage.json",
            currency="USD",
            notes=truth_notes,
            log=log,
            truth_source=coverage_truth_label(client) + f" — cộng {1 + len(extra_sources)} tài khoản Apple Ads",
        )
    return campaign_count, row_count, total_spend


def coverage_truth_label(client: Any) -> str:
    """Nhãn nguồn đối chiếu độ phủ. Qua client v1 thì nguồn đối chiếu cũng đọc bằng v1 ⇒ KHÔNG độc lập: một chỗ v1
    bỏ sót sẽ thiếu ở CẢ HAI phía (khớp vẫn ghi OK) — ghi rõ để không dùng làm bằng chứng v1 ngang v5."""
    base = "/reports/campaigns KHÔNG lọc campaignId, gạn theo adamId ở phía mình"
    if isinstance(client, AppleAdsV1Client):
        return (f"{base} — đọc qua API {getattr(client, 'api', 'v1')} (v1 trước): CÙNG API với dữ liệu đã kéo, "
                "không độc lập để chứng minh v1 không bỏ sót")
    return base


def list_adgroups_for_campaign(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaign_id: str,
) -> list[dict[str, Any]]:
    rows = fetch_paginated_get(
        client,
        org_id=org_id,
        path=f"/campaigns/{campaign_id}/adgroups",
        step=f"list_adgroups_{campaign_id}",
    )
    return [adgroup_for_output(row) for row in rows]


def pull_adgroup_daily(
    client: AppleAdsClient,
    *,
    org_id: str,
    start: date,
    end: date,
    out_path: Path,
    projects: tuple[str, ...] | None = None,
    extra_sources: Sequence[tuple[Any, str]] = (),
) -> tuple[int, int, int, Decimal]:
    work = collect_campaign_work(client, org_id, extra_sources, projects)
    campaigns = [c for _, _, c in work]
    if not campaigns:
        write_adgroup_daily_csv(out_path, [])
        log("Adgroup daily rows written: 0")
        log(f"CSV path: {out_path}")
        return 0, 0, 0, Decimal("0")

    chunks = date_chunks(start, end, max_days=30)
    if len(chunks) > 1:
        log(f"Adgroup daily chunks: {len(chunks)} x <=30 days")

    output_rows: list[dict[str, str]] = []
    for idx, (client, org_id, campaign) in enumerate(work, start=1):
        campaign_id = campaign["campaignId"]
        campaign_name = campaign["campaignName"]
        log(f"[{idx}/{len(campaigns)}] Adgroup daily campaignId={campaign_id} name={campaign_name}")
        adgroups = list_adgroups_for_campaign(client, org_id=org_id, campaign_id=campaign_id)
        adgroup_lookup = {
            str(row.get("adGroupId") or ""): str(row.get("adGroupName") or "")
            for row in adgroups
            if row.get("adGroupId")
        }
        log(f"  adgroups_config={len(adgroups)}")
        campaign_row_count = 0
        for chunk_index, (chunk_start, chunk_end) in enumerate(chunks, start=1):
            log(f"  chunk {chunk_index}/{len(chunks)}: {chunk_start.isoformat()} to {chunk_end.isoformat()}")
            chunk_rows, _ = fetch_daily_report(
                client,
                org_id=org_id,
                path=f"/reports/campaigns/{campaign_id}/adgroups",
                level="adgroup",
                label=f"adgroup_daily_report_{campaign_id}_{chunk_start.isoformat()}_{chunk_end.isoformat()}",
                start=chunk_start,
                end=chunk_end,
            )
            campaign_row_count += len(chunk_rows)
            for row in chunk_rows:
                output_row = adgroup_daily_output_row(
                    row,
                    campaign_id=campaign_id,
                    campaign_name=campaign_name,
                    adgroup_lookup=adgroup_lookup,
                )
                if output_row["date"]:
                    output_rows.append(output_row)
        log(f"  adgroup_daily_rows={campaign_row_count}")

    output_rows.sort(key=lambda row: (row["date"], row["campaignName"], row["adGroupName"], row["adGroupId"]))
    assert_adgroup_daily_rows(
        output_rows, projects=projects,
        adam_lookup={str(c.get("campaignId")): str(c.get("adamId") or "")
                     for c in campaigns if c.get("adamId")})
    write_adgroup_daily_csv(out_path, output_rows)
    campaign_count, adgroup_count, row_count, total_spend = summarize_adgroup_daily(output_rows)
    log(f"Adgroup daily rows written: {row_count}")
    log(f"CSV path: {out_path}")
    log_adgroup_campaign_spend_check(
        adgroup_spend=total_spend,
        start=start,
        end=end,
        projects=projects,
    )
    return campaign_count, adgroup_count, row_count, total_spend


def date_chunks(start: date, end: date, max_days: int = 30) -> list[tuple[date, date]]:
    chunks: list[tuple[date, date]] = []
    cursor = start
    while cursor <= end:
        chunk_end = min(end, cursor + timedelta(days=max_days - 1))
        chunks.append((cursor, chunk_end))
        cursor = chunk_end + timedelta(days=1)
    return chunks


def build_impression_share_body(
    *,
    report_name: str,
    country: str,
    adam_id: str,
    start: date | None = None,
    end: date | None = None,
    granularity: str = "DAILY",
    date_range: str | None = None,
) -> dict[str, Any]:
    adam_id_value: int | str = int(adam_id) if str(adam_id).isdigit() else str(adam_id)
    body: dict[str, Any] = {
        "name": report_name,
        "granularity": granularity,
        "selector": {
            "conditions": [
                {"field": "adamId", "operator": "IN", "values": [adam_id_value]},
                {"field": "countryOrRegion", "operator": "IN", "values": [country]},
            ]
        },
    }
    if date_range:
        body["dateRange"] = date_range
    else:
        if start is None or end is None:
            raise SystemExit("--impression-share requires --start/--end unless --date-range is provided.")
        body["startTime"] = start.isoformat()
        body["endTime"] = end.isoformat()
    return body


def response_data(payload: Any, step: str) -> Any:
    if isinstance(payload, dict) and "data" in payload:
        return payload["data"]
    raise RuntimeError(f"{step} response missing data: {json.dumps(payload, ensure_ascii=False)[:1000]}")


def response_data_list(payload: Any, step: str) -> list[dict[str, Any]]:
    data = response_data(payload, step)
    if isinstance(data, list):
        return [row for row in data if isinstance(row, dict)]
    if isinstance(data, dict):
        return [data]
    raise RuntimeError(f"{step} response data has unsupported shape: {json.dumps(payload)[:1000]}")


def create_impression_share_report(
    client: AppleAdsClient,
    *,
    org_id: str,
    body: dict[str, Any],
) -> dict[str, Any]:
    payload = client.request_json(
        "POST",
        "/custom-reports",
        step="create_impression_share_report",
        org_id=org_id,
        json_body=body,
    )
    rows = response_data_list(payload, "create_impression_share_report")
    if not rows:
        raise RuntimeError(f"create_impression_share_report returned empty data: {json.dumps(payload)[:1000]}")
    return rows[0]


def get_impression_share_report(client: AppleAdsClient, *, org_id: str, report_id: str) -> dict[str, Any]:
    payload = client.request_json(
        "GET",
        f"/custom-reports/{report_id}",
        step=f"get_impression_share_report_{report_id}",
        org_id=org_id,
    )
    rows = response_data_list(payload, f"get_impression_share_report_{report_id}")
    if not rows:
        raise RuntimeError(f"get_impression_share_report_{report_id} returned empty data: {json.dumps(payload)[:1000]}")
    return rows[0]


def poll_impression_share_report(
    client: AppleAdsClient,
    *,
    org_id: str,
    report_id: str,
    max_polls: int,
    poll_interval: float,
) -> dict[str, Any]:
    latest: dict[str, Any] | None = None
    for attempt in range(1, max_polls + 1):
        latest = get_impression_share_report(client, org_id=org_id, report_id=report_id)
        state = str(latest.get("state") or "").upper()
        log(f"  poll {attempt}/{max_polls}: reportId={report_id} state={state or 'UNKNOWN'}")
        if state == "COMPLETED":
            return latest
        if state == "FAILED":
            raise RuntimeError(
                "Impression Share report failed:\n"
                + json.dumps(latest, ensure_ascii=False, indent=2)
            )
        if attempt < max_polls:
            time.sleep(poll_interval)
    raise RuntimeError(
        f"Impression Share report did not complete after {max_polls} polls:\n"
        + json.dumps(latest or {}, ensure_ascii=False, indent=2)
    )


def decode_download_content(content: bytes, content_type: str = "") -> str:
    if content[:2] == b"\x1f\x8b" or "gzip" in content_type.lower():
        content = gzip.decompress(content)
    elif content[:4] == b"PK\x03\x04":
        with zipfile.ZipFile(io.BytesIO(content)) as zf:
            names = [name for name in zf.namelist() if not name.endswith("/")]
            if not names:
                return ""
            preferred = next((name for name in names if name.lower().endswith((".csv", ".json"))), names[0])
            content = zf.read(preferred)
    for encoding in ("utf-8-sig", "utf-8", "cp932"):
        try:
            return content.decode(encoding)
        except UnicodeDecodeError:
            continue
    return content.decode("utf-8", errors="replace")


def download_report_text(client: AppleAdsClient, *, uri: str) -> str:
    response = client.session.get(uri, headers={"Accept": "text/csv,application/json,*/*"}, timeout=client.timeout)
    if response.status_code in (401, 403) and "api.searchads.apple.com" in uri:
        token = client.ensure_token()
        response = client.session.get(
            uri,
            headers={"Authorization": f"Bearer {token}", "Accept": "text/csv,application/json,*/*"},
            timeout=client.timeout,
        )
    if response.status_code in (401, 403):
        token = client.ensure_token()
        authed = client.session.get(
            uri,
            headers={"Authorization": f"Bearer {token}", "Accept": "text/csv,application/json,*/*"},
            timeout=client.timeout,
        )
        if authed.status_code < 400:
            response = authed
    if response.status_code >= 400:
        raise AsaApiError("download_impression_share_report", "GET", uri, response.status_code, compact_body(response))
    return decode_download_content(response.content, response.headers.get("Content-Type", ""))


def parse_downloaded_report(text: str) -> list[dict[str, Any]]:
    stripped = text.lstrip()
    if not stripped:
        return []
    if stripped[0] in "[{":
        payload = json.loads(stripped)
        if isinstance(payload, list):
            return [row for row in payload if isinstance(row, dict)]
        if isinstance(payload, dict):
            for key in ("data", "rows", "reports", "reportingDataResponse"):
                value = payload.get(key)
                if isinstance(value, list):
                    return [row for row in value if isinstance(row, dict)]
                if isinstance(value, dict):
                    nested_rows = payload_rows(value)
                    if nested_rows:
                        return nested_rows
            return payload_rows(payload) or [payload]
    reader = csv.DictReader(io.StringIO(text))
    return [dict(row) for row in reader]


CANONICAL_IMPRESSION_SHARE_KEYS = {
    "periodstart": "period_start",
    "period start": "period_start",
    "date": "period_start",
    "day": "period_start",
    "starttime": "period_start",
    "start time": "period_start",
    "countryorregion": "countryOrRegion",
    "country or region": "countryOrRegion",
    "country/region": "countryOrRegion",
    "country": "countryOrRegion",
    "adamid": "adamId",
    "adam id": "adamId",
    "appname": "appName",
    "app name": "appName",
    "searchterm": "searchTerm",
    "search term": "searchTerm",
    "keyword": "searchTerm",
    "searchpopularity": "searchPopularity",
    "search popularity": "searchPopularity",
    "lowimpressionshare": "lowImpressionShare",
    "low impression share": "lowImpressionShare",
    "highimpressionshare": "highImpressionShare",
    "high impression share": "highImpressionShare",
    "rank": "rank",
    "impressions": "impressions",
    "taps": "taps",
    "installs": "installs",
    "totalinstalls": "installs",
    "total installs": "installs",
    "tapinstalls": "installs",
    "tap installs": "installs",
}


def canonical_key(key: str) -> str:
    normalized = re.sub(r"[_\-.]+", " ", key).strip().lower()
    compact = normalized.replace(" ", "")
    return CANONICAL_IMPRESSION_SHARE_KEYS.get(compact) or CANONICAL_IMPRESSION_SHARE_KEYS.get(normalized) or key


def normalize_impression_share_row(
    row: dict[str, Any],
    *,
    fallback_period_start: str,
) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    for raw_key, value in row.items():
        if raw_key is None:
            continue
        key = canonical_key(str(raw_key))
        if key not in normalized or normalized[key] in ("", None):
            normalized[key] = value
    if not normalized.get("period_start"):
        normalized["period_start"] = fallback_period_start
    return normalized


def row_country(row: dict[str, Any]) -> str:
    return str(row.get("countryOrRegion") or row.get("country") or "").strip().upper()


def row_decimal(row: dict[str, Any], field: str) -> Decimal | None:
    value = row.get(field)
    if value in ("", None):
        return None
    text = str(value).strip().replace("%", "")
    if not text:
        return None
    try:
        number = Decimal(text)
    except InvalidOperation:
        return None
    if "%" in str(value):
        return number / Decimal("100")
    return number


def row_int(row: dict[str, Any], field: str) -> int:
    value = row_decimal(row, field)
    return int(value) if value is not None else 0


def impression_share_fieldnames(rows: list[dict[str, Any]]) -> list[str]:
    seen: list[str] = []
    for field in IMPRESSION_SHARE_FIELDS:
        if any(field in row for row in rows):
            seen.append(field)
    for row in rows:
        for field in row:
            if field not in seen:
                seen.append(field)
    return seen or IMPRESSION_SHARE_FIELDS


def write_impression_share_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = impression_share_fieldnames(rows)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def term_group_summary(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[str, dict[str, Any]] = {}
    for row in rows:
        term = str(row.get("searchTerm") or "").strip()
        if not term:
            continue
        group = groups.setdefault(
            term,
            {
                "searchTerm": term,
                "periods": set(),
                "max_searchPopularity": Decimal("-1"),
                "min_highImpressionShare": None,
                "max_lowImpressionShare": None,
                "rank": "",
                "impressions": 0,
                "taps": 0,
                "installs": 0,
            },
        )
        period = str(row.get("period_start") or "")
        if period:
            group["periods"].add(period)
        popularity = row_decimal(row, "searchPopularity")
        if popularity is not None and popularity > group["max_searchPopularity"]:
            group["max_searchPopularity"] = popularity
        high = row_decimal(row, "highImpressionShare")
        if high is not None and (group["min_highImpressionShare"] is None or high < group["min_highImpressionShare"]):
            group["min_highImpressionShare"] = high
        low = row_decimal(row, "lowImpressionShare")
        if low is not None and (group["max_lowImpressionShare"] is None or low > group["max_lowImpressionShare"]):
            group["max_lowImpressionShare"] = low
        if row.get("rank") and not group["rank"]:
            group["rank"] = row.get("rank")
        group["impressions"] += row_int(row, "impressions")
        group["taps"] += row_int(row, "taps")
        group["installs"] += row_int(row, "installs")
    summaries: list[dict[str, Any]] = []
    for group in groups.values():
        periods = sorted(group["periods"])
        group["period_count"] = len(periods)
        group["coverage"] = f"{periods[0]} to {periods[-1]}" if periods else ""
        if group["max_searchPopularity"] == Decimal("-1"):
            group["max_searchPopularity"] = None
        del group["periods"]
        summaries.append(group)
    return summaries


def format_share(value: Decimal | None) -> str:
    if value is None:
        return ""
    return format_decimal(value, "0.01")


def print_term_table(title: str, rows: list[dict[str, Any]], limit: int) -> None:
    log(title)
    if not rows:
        log("  (none)")
        return
    for idx, row in enumerate(rows[:limit], start=1):
        popularity = row.get("max_searchPopularity")
        popularity_text = "" if popularity is None else format_decimal(popularity, "0.1")
        log(
            "  "
            f"{idx}. searchTerm={row.get('searchTerm')} "
            f"searchPopularity={popularity_text} "
            f"low={format_share(row.get('max_lowImpressionShare'))} "
            f"high={format_share(row.get('min_highImpressionShare'))} "
            f"rank={row.get('rank') or ''} "
            f"impressions={row.get('impressions', 0)} "
            f"taps={row.get('taps', 0)} "
            f"installs={row.get('installs', 0)} "
            f"coverage={row.get('coverage') or ''}"
        )


def summarize_impression_share(rows: list[dict[str, Any]], *, requested_start: date | None, requested_end: date | None) -> None:
    terms = {str(row.get("searchTerm") or "").strip() for row in rows if str(row.get("searchTerm") or "").strip()}
    periods = sorted({str(row.get("period_start") or "") for row in rows if row.get("period_start")})
    coverage = f"{periods[0]} to {periods[-1]}" if periods else "no dated rows"
    if requested_start and requested_end:
        coverage += f" (requested {requested_start.isoformat()} to {requested_end.isoformat()})"
    log("Impression Share summary:")
    log(f"  total_rows={len(rows)} distinct_search_terms={len(terms)} period_coverage={coverage}")

    groups = term_group_summary(rows)
    losing = [
        row
        for row in groups
        if row.get("min_highImpressionShare") is not None and row["min_highImpressionShare"] < Decimal("0.5")
    ]
    losing.sort(
        key=lambda row: (
            row.get("max_searchPopularity") if row.get("max_searchPopularity") is not None else Decimal("-1"),
            -(row.get("min_highImpressionShare") or Decimal("0")),
        ),
        reverse=True,
    )
    winning = [
        row
        for row in groups
        if row.get("max_lowImpressionShare") is not None and row["max_lowImpressionShare"] >= Decimal("0.7")
    ]
    winning.sort(
        key=lambda row: (
            row.get("max_searchPopularity") if row.get("max_searchPopularity") is not None else Decimal("-1"),
            row.get("max_lowImpressionShare") or Decimal("0"),
        ),
        reverse=True,
    )
    print_term_table("TOP 15 popular terms where highImpressionShare < 0.5 (losing/outbid candidates):", losing, 15)
    print_term_table("TOP 10 terms where lowImpressionShare >= 0.7 (little bid headroom):", winning, 10)
    if not rows:
        log(
            "  No rows were returned for this country. Apple docs state search terms need more than 10 impressions "
            "per day for inclusion in a daily Impression Share report."
        )


def pull_impression_share(
    client: AppleAdsClient,
    *,
    org_id: str,
    adam_id: str,
    country: str,
    start: date | None,
    end: date | None,
    out_path: Path,
    granularity: str,
    date_range: str | None,
    max_polls: int,
    poll_interval: float,
    report_name_prefix: str,
) -> tuple[int, int, list[dict[str, Any]]]:
    country = country.upper()
    created_bodies: list[dict[str, Any]] = []
    report_windows: list[tuple[date | None, date | None]]
    if date_range:
        report_windows = [(None, None)]
    else:
        if start is None or end is None:
            raise SystemExit("--impression-share requires --start/--end unless --date-range is provided.")
        if granularity == "WEEKLY":
            raise SystemExit("Apple requires --date-range, not custom --start/--end, when granularity is WEEKLY.")
        report_windows = date_chunks(start, end, max_days=30)

    all_rows: list[dict[str, Any]] = []
    unix_ts = int(time.time())
    for idx, (window_start, window_end) in enumerate(report_windows, start=1):
        suffix = f"_{idx}" if len(report_windows) > 1 else ""
        report_name = f"{report_name_prefix}_{unix_ts}{suffix}"[:50]
        body = build_impression_share_body(
            report_name=report_name,
            country=country,
            adam_id=adam_id,
            start=window_start,
            end=window_end,
            granularity=granularity,
            date_range=date_range,
        )
        created_bodies.append(body)
        log(f"Creating Impression Share report {idx}/{len(report_windows)}:")
        log(json.dumps(body, ensure_ascii=False))
        created = create_impression_share_report(client, org_id=org_id, body=body)
        report_id = str(created.get("id") or "")
        if not report_id:
            raise RuntimeError("create_impression_share_report response missing id:\n" + json.dumps(created, ensure_ascii=False, indent=2))
        completed = poll_impression_share_report(
            client,
            org_id=org_id,
            report_id=report_id,
            max_polls=max_polls,
            poll_interval=poll_interval,
        )
        download_uri = str(completed.get("downloadUri") or "")
        if not download_uri:
            raise RuntimeError(
                "Completed Impression Share report missing downloadUri:\n"
                + json.dumps(completed, ensure_ascii=False, indent=2)
            )
        downloaded_rows = parse_downloaded_report(download_report_text(client, uri=download_uri))
        fallback_period = (
            window_start.isoformat()
            if window_start is not None
            else str(completed.get("startTime") or completed.get("dateRange") or "")
        )
        normalized_rows = [
            normalize_impression_share_row(row, fallback_period_start=fallback_period)
            for row in downloaded_rows
        ]
        for row in normalized_rows:
            if not row.get("countryOrRegion"):
                row["countryOrRegion"] = country
        jp_rows = [row for row in normalized_rows if row_country(row) == country]
        log(f"  downloaded_rows={len(downloaded_rows)} kept_{country}_rows={len(jp_rows)}")
        all_rows.extend(jp_rows)

    write_impression_share_csv(out_path, all_rows)
    log(f"Impression Share CSV path: {out_path}")
    log("Working request body/bodies:")
    for body in created_bodies:
        log(json.dumps(body, ensure_ascii=False))
    summarize_impression_share(rows=all_rows, requested_start=start, requested_end=end)
    return len(report_windows), len(all_rows), created_bodies


def utc_now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def today_token() -> str:
    return date.today().isoformat()


def default_storefronts_output_path() -> Path:
    return ASO_APPLE_ADS_DIR / f"asa_storefronts_{today_token()}.csv"


def default_keyword_recommendations_output_path(storefront: str) -> Path:
    return ASO_APPLE_ADS_DIR / f"asa_kw_recommendations_{storefront.upper()}_{today_token()}.csv"


def resolve_path(raw_path: str | None, default_path: Path) -> Path:
    if raw_path:
        out = Path(raw_path)
        if not out.is_absolute():
            out = ROOT / out
        return out
    return default_path


def raw_json_field_names(record: dict[str, Any]) -> str:
    fields: list[str] = []
    for key, value in record.items():
        fields.append(str(key))
        if isinstance(value, dict):
            fields.extend(f"{key}.{child_key}" for child_key in value.keys())
    return "|".join(sorted(dict.fromkeys(fields)))


def compact_json(payload: Any, limit: int = 5000) -> str:
    text = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    if len(text) > limit:
        return text[:limit] + "\n...[truncated]"
    return text


def get_nested_value(record: dict[str, Any], keys: Iterable[str]) -> Any:
    candidates: list[dict[str, Any]] = [record]
    for nested_key in ("attributes", "metadata"):
        nested = record.get(nested_key)
        if isinstance(nested, dict):
            candidates.append(nested)
    for candidate in candidates:
        value = dict_get_any(candidate, keys)
        if value is not None:
            return value
    return None


def flatten_storefront(record: dict[str, Any], pulled_at: str) -> dict[str, Any]:
    code = get_nested_value(
        record,
        ("countryOrRegion", "countryCode", "code", "id"),
    )
    name = get_nested_value(
        record,
        ("name", "displayName", "countryOrRegionName"),
    )
    supported_language_codes = get_nested_value(
        record,
        ("supportedLanguageCodes", "languageCodes", "languages"),
    )
    supported_languages = get_nested_value(
        record,
        ("supportedLanguages", "languageDetails", "localizedLanguages"),
    )
    return {
        "pulled_at": pulled_at,
        "countryOrRegion": "" if code is None else str(code),
        "name": "" if name is None else str(name),
        "supportedLanguageCodes": (
            json.dumps(supported_language_codes, ensure_ascii=False, sort_keys=True)
            if isinstance(supported_language_codes, (dict, list))
            else ("" if supported_language_codes is None else str(supported_language_codes))
        ),
        "supportedLanguages": (
            json.dumps(supported_languages, ensure_ascii=False, sort_keys=True)
            if isinstance(supported_languages, (dict, list))
            else ("" if supported_languages is None else str(supported_languages))
        ),
        "raw_json_field_names": raw_json_field_names(record),
        "raw_json": compact_json(record),
    }


def pull_storefronts(
    client: AppleAdsClient,
    *,
    org_id: str | None,
    out_path: Path,
) -> tuple[int, bool, Path, dict[str, Any] | None]:
    pulled_at = utc_now_iso()
    payload = client.request_json(
        "GET",
        "/countries-or-regions",
        step="storefronts_countries_or_regions",
        org_id=org_id,
    )
    records = payload_rows(payload)
    if not records and isinstance(payload, dict):
        data = payload.get("data")
        if isinstance(data, dict):
            for key in ("countriesOrRegions", "countries", "regions"):
                rows = data.get(key)
                if isinstance(rows, list):
                    records = [row for row in rows if isinstance(row, dict)]
                    break
    rows = [flatten_storefront(record, pulled_at) for record in records]
    write_csv_with_fields(out_path, STOREFRONT_FIELDS, rows)
    np_row = next((row for row in rows if row.get("countryOrRegion") == "NP"), None)
    np_raw: dict[str, Any] | None = None
    if np_row:
        try:
            np_raw = json.loads(str(np_row.get("raw_json") or "{}"))
        except ValueError:
            np_raw = None
    return len(rows), bool(np_row), out_path, np_raw


def read_seed_keywords(seed_file: Path) -> list[str]:
    if not seed_file.exists():
        raise SystemExit(f"Seed file not found: {seed_file}")
    seeds: list[str] = []
    seen: set[str] = set()
    for raw_line in seed_file.read_text(encoding="utf-8-sig").splitlines():
        keyword = raw_line.strip()
        if not keyword or keyword.startswith("#"):
            continue
        if keyword not in seen:
            seeds.append(keyword)
            seen.add(keyword)
    if not seeds:
        raise SystemExit(f"Seed file has no keywords after filtering comments/blanks: {seed_file}")
    return seeds


def keyword_recommendation_probe_specs(
    *,
    adam_id: str,
    storefront: str,
    seed: str,
) -> list[dict[str, Any]]:
    storefront = storefront.upper()
    return [
        {
            "label": "v5_POST_/keywords/recommendations_keywords",
            "method": "POST",
            "path": "/keywords/recommendations",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "keywords": [seed]},
        },
        {
            "label": "v5_POST_/keywords/recommendations_text",
            "method": "POST",
            "path": "/keywords/recommendations",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/keywords/recommendations_searchTerm",
            "method": "POST",
            "path": "/keywords/recommendations",
            "json_body": {"adamId": adam_id, "countryOrRegions": [storefront], "searchTerm": seed},
        },
        {
            "label": "v5_POST_/search-terms",
            "method": "POST",
            "path": "/search-terms",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/apps/{adamId}/keywords/recommendations",
            "method": "POST",
            "path": f"/apps/{adam_id}/keywords/recommendations",
            "json_body": {"countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/keywords/recommendation",
            "method": "GET",
            "path": "/keywords/recommendation",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/recommendations",
            "method": "GET",
            "path": "/recommendations",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/recommendations/keywords",
            "method": "GET",
            "path": "/recommendations/keywords",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/recommendations/keywords",
            "method": "POST",
            "path": "/recommendations/keywords",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/keyword-recommendations",
            "method": "GET",
            "path": "/keyword-recommendations",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/keyword-recommendations",
            "method": "POST",
            "path": "/keyword-recommendations",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/apps/{adamId}/recommendations",
            "method": "GET",
            "path": f"/apps/{adam_id}/recommendations",
            "params": {"countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/apps/{adamId}/keyword-recommendations",
            "method": "GET",
            "path": f"/apps/{adam_id}/keyword-recommendations",
            "params": {"countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/apps/{adamId}/keyword-recommendations",
            "method": "POST",
            "path": f"/apps/{adam_id}/keyword-recommendations",
            "json_body": {"countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_GET_/insights/search-terms",
            "method": "GET",
            "path": "/insights/search-terms",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "v5_POST_/insights/search-terms",
            "method": "POST",
            "path": "/insights/search-terms",
            "json_body": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
        {
            "label": "legacy_GET_app.searchads/cm/api/v2/keywords/recommendation",
            "method": "GET",
            "path": "https://app.searchads.apple.com/cm/api/v2/keywords/recommendation",
            "params": {"adamId": adam_id, "countryOrRegion": storefront, "text": seed},
        },
    ]


KEYWORD_TEXT_KEYS = (
    "suggestedKeyword",
    "keywordText",
    "keyword",
    "text",
    "searchTerm",
    "term",
)
POPULARITY_KEYS = (
    "searchPopularity",
    "popularity",
    "popularityScore",
    "searchVolume",
    "volume",
    "traffic",
    "trafficScore",
)
MATCHTYPE_KEYS = ("matchType", "keywordMatchType", "matchtype")


def recommendation_value(record: dict[str, Any], keys: Iterable[str]) -> Any:
    value = get_nested_value(record, keys)
    if isinstance(value, dict):
        nested = dict_get_any(value, ("text", "keyword", "amount", "value"))
        if nested is not None:
            return nested
    return value


def walk_json(value: Any) -> Iterable[Any]:
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from walk_json(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_json(child)


def extract_keyword_recommendation_records(payload: Any) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    for value in walk_json(payload):
        if isinstance(value, dict):
            keyword = recommendation_value(value, KEYWORD_TEXT_KEYS)
            popularity = recommendation_value(value, POPULARITY_KEYS)
            if keyword is None and popularity is None:
                continue
            key = compact_json(value, limit=1000)
            if key in seen:
                continue
            records.append(value)
            seen.add(key)
    return records


def flatten_keyword_recommendation_record(
    record: dict[str, Any],
    *,
    pulled_at: str,
    storefront: str,
    seed_keyword: str,
    endpoint: str,
) -> dict[str, Any]:
    keyword = recommendation_value(record, KEYWORD_TEXT_KEYS)
    popularity = recommendation_value(record, POPULARITY_KEYS)
    matchtype = recommendation_value(record, MATCHTYPE_KEYS)
    return {
        "pulled_at": pulled_at,
        "storefront": storefront.upper(),
        "seed_keyword": seed_keyword,
        "suggested_keyword": "" if keyword is None else str(keyword),
        "popularity_or_volume": "" if popularity is None else str(popularity),
        "matchtype": "" if matchtype is None else str(matchtype),
        "raw_json_field_names": raw_json_field_names(record),
        "endpoint": endpoint,
        "raw_json": compact_json(record),
    }


def try_keyword_recommendation_spec(
    client: AppleAdsClient,
    *,
    org_id: str | None,
    spec: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    label = str(spec["label"])
    method = str(spec["method"])
    path_value = str(spec["path"])
    try:
        payload = client.request_json(
            method,
            path_value,
            step=label,
            org_id=org_id,
            params=spec.get("params"),
            json_body=spec.get("json_body"),
        )
    except AsaApiError as exc:
        return [], {
            "label": label,
            "method": method,
            "path": path_value,
            "status": exc.status_code,
            "body": exc.body,
            "ok": False,
        }
    records = extract_keyword_recommendation_records(payload)
    if not records:
        return [], {
            "label": label,
            "method": method,
            "path": path_value,
            "status": 200,
            "body": compact_json(payload),
            "ok": False,
        }
    return records, {
        "label": label,
        "method": method,
        "path": path_value,
        "status": 200,
        "body": f"rows={len(records)}",
        "ok": True,
    }


def pull_keyword_recommendations(
    client: AppleAdsClient,
    *,
    org_id: str | None,
    storefront: str,
    adam_id: str,
    seed_file: Path,
    out_path: Path,
) -> tuple[Path, int, str | None, list[dict[str, Any]], list[dict[str, Any]]]:
    storefront = storefront.upper()
    seeds = read_seed_keywords(seed_file)
    pulled_at = utc_now_iso()
    probe_seed = seeds[0]
    endpoint_results: list[dict[str, Any]] = []
    winning_label: str | None = None

    log(f"Keyword recommendation probe seed={probe_seed!r} endpoints={len(keyword_recommendation_probe_specs(adam_id=adam_id, storefront=storefront, seed=probe_seed))}")
    for spec in keyword_recommendation_probe_specs(adam_id=adam_id, storefront=storefront, seed=probe_seed):
        records, result = try_keyword_recommendation_spec(client, org_id=org_id, spec=spec)
        endpoint_results.append(result)
        if result["ok"]:
            log(f"  {result['label']}: HTTP {result['status']} rows={len(records)}")
            if winning_label is None:
                winning_label = str(result["label"])
        else:
            log(f"  {result['label']}: HTTP {result['status']}")
            log(f"    body: {result['body']}")

    output_rows: list[dict[str, Any]] = []
    if winning_label is not None:
        log(f"Keyword recommendation endpoint selected: {winning_label}")
        for idx, seed in enumerate(seeds, start=1):
            winning_spec = next(
                spec
                for spec in keyword_recommendation_probe_specs(
                    adam_id=adam_id,
                    storefront=storefront,
                    seed=seed,
                )
                if spec["label"] == winning_label
            )
            records, result = try_keyword_recommendation_spec(
                client,
                org_id=org_id,
                spec=winning_spec,
            )
            if not result["ok"]:
                endpoint_results.append({**result, "seed_keyword": seed})
                log(f"  seed {idx}/{len(seeds)} {seed!r}: HTTP {result['status']} {result['body']}")
                continue
            log(f"  seed {idx}/{len(seeds)} {seed!r}: rows={len(records)}")
            output_rows.extend(
                flatten_keyword_recommendation_record(
                    record,
                    pulled_at=pulled_at,
                    storefront=storefront,
                    seed_keyword=seed,
                    endpoint=winning_label,
                )
                for record in records
            )
    else:
        log("No keyword recommendation endpoint returned extractable recommendation rows.")

    write_csv_with_fields(out_path, KEYWORD_RECOMMENDATION_FIELDS, output_rows)
    return out_path, len(output_rows), winning_label, endpoint_results, output_rows


def response_data_dict(payload: Any, step: str) -> dict[str, Any]:
    if isinstance(payload, dict) and isinstance(payload.get("data"), dict):
        return payload["data"]
    raise RuntimeError(f"{step} response missing object data: {json.dumps(payload)[:1000]}")


def write_csv_with_fields(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def fetch_campaign_config(client: AppleAdsClient, org_id: str, campaign_id: str) -> dict[str, Any]:
    payload = client.request_json(
        "GET",
        f"/campaigns/{campaign_id}",
        step=f"campaign_config_{campaign_id}",
        org_id=org_id,
    )
    return response_data_dict(payload, f"campaign_config_{campaign_id}")


def campaign_config_for_output(campaign: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {field: campaign.get(field) for field in CAMPAIGN_CONFIG_FIELDS}
    output["dailyBudgetAmount"] = json_number_or_none(campaign.get("dailyBudgetAmount"))
    output["budgetAmount"] = json_number_or_none(campaign.get("budgetAmount"))
    output["currency"] = (
        money_currency(campaign.get("dailyBudgetAmount"))
        or money_currency(campaign.get("budgetAmount"))
        or ""
    )
    return output


def fetch_paginated_get(
    client: AppleAdsClient,
    *,
    org_id: str,
    path: str,
    step: str,
    limit: int = 1000,
) -> list[dict[str, Any]]:
    all_rows: list[dict[str, Any]] = []
    offset = 0
    while True:
        payload = client.request_json(
            "GET",
            path,
            step=step,
            org_id=org_id,
            params={"offset": offset, "limit": limit},
        )
        rows = payload_rows(payload)
        all_rows.extend(rows)
        total = pagination_total(payload)
        offset += len(rows)
        if not rows:
            break
        if total is not None and offset >= total:
            break
        if len(rows) < limit and total is None:
            break
    return all_rows


def adgroup_for_output(adgroup: dict[str, Any]) -> dict[str, Any]:
    adgroup_id = dict_get_any(adgroup, ("id", "adGroupId", "adgroupId"))
    adgroup_name = dict_get_any(adgroup, ("name", "adGroupName", "adgroupName"))
    return {
        "adGroupId": "" if adgroup_id is None else str(adgroup_id),
        "adGroupName": "" if adgroup_name is None else str(adgroup_name),
        "status": adgroup.get("status") or "",
        "servingStatus": adgroup.get("servingStatus") or "",
        "defaultBidAmount": numeric_or_blank(adgroup.get("defaultBidAmount")),
        "cpaGoal": numeric_or_blank(adgroup.get("cpaGoal")),
        "biddingStrategy": adgroup.get("biddingStrategy") or "",
        "pricingModel": adgroup.get("pricingModel") or "",
        "automatedKeywordsOptIn": adgroup.get("automatedKeywordsOptIn"),
        "startTime": adgroup.get("startTime") or "",
        "modificationTime": adgroup.get("modificationTime") or "",
    }


def keyword_config_for_output(keyword: dict[str, Any], adgroup_name: str) -> dict[str, Any]:
    adgroup_id = dict_get_any(keyword, ("adGroupId", "adgroupId"))
    keyword_id = dict_get_any(keyword, ("id", "keywordId", "targetingKeywordId"))
    return {
        "adGroupId": "" if adgroup_id is None else str(adgroup_id),
        "adGroupName": adgroup_name,
        "keywordId": "" if keyword_id is None else str(keyword_id),
        "text": keyword.get("text") or "",
        "matchType": keyword.get("matchType") or "",
        "status": keyword.get("status") or "",
        "bidAmount": numeric_or_blank(keyword.get("bidAmount")),
        "modificationTime": keyword.get("modificationTime") or "",
        "creationTime": keyword.get("creationTime") or "",
    }


def fetch_targeting_keywords(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaign_id: str,
    adgroups: list[dict[str, Any]],
    limit: int = 1000,
) -> list[dict[str, Any]]:
    keyword_rows: list[dict[str, Any]] = []
    for adgroup in adgroups:
        adgroup_id_raw = dict_get_any(adgroup, ("id", "adGroupId", "adgroupId"))
        if adgroup_id_raw is None:
            continue
        adgroup_id = str(adgroup_id_raw)
        adgroup_name = str(dict_get_any(adgroup, ("name", "adGroupName", "adgroupName")) or "")
        offset = 0
        while True:
            try:
                payload = client.request_json(
                    "GET",
                    f"/campaigns/{campaign_id}/adgroups/{adgroup_id}/targetingkeywords",
                    step=f"targeting_keywords_adgroup_{adgroup_id}",
                    org_id=org_id,
                    params={"offset": offset, "limit": limit},
                )
            except AsaApiError as exc:
                if no_keyword_error(exc):
                    log(f"  skipped targeting keywords for adGroupId={adgroup_id}: {exc.body}")
                    break
                raise
            rows = payload_rows(payload)
            keyword_rows.extend(keyword_config_for_output(row, adgroup_name) for row in rows)
            total = pagination_total(payload)
            offset += len(rows)
            if not rows:
                break
            if total is not None and offset >= total:
                break
            if len(rows) < limit and total is None:
                break
    return keyword_rows


def build_daily_report_body(
    *,
    start: date,
    end: date,
    offset: int,
    limit: int,
    campaign_id_filter: str | Iterable[str] | None = None,
) -> dict[str, Any]:
    selector: dict[str, Any] = {
        "orderBy": [{"field": "localSpend", "sortOrder": "DESCENDING"}],
        "pagination": {"offset": offset, "limit": limit},
    }
    campaign_ids = campaign_id_values(campaign_id_filter)
    if campaign_ids:
        selector["conditions"] = [
            {"field": "campaignId", "operator": "IN", "values": campaign_ids}
        ]
    return {
        "startTime": start.isoformat(),
        "endTime": end.isoformat(),
        "granularity": "DAILY",
        "timeZone": "ORTZ",
        "returnRowTotals": False,
        "returnRecordsWithNoMetrics": False,
        "selector": selector,
    }


def flatten_metric_record(record: dict[str, Any]) -> dict[str, Any]:
    return {field: metric_csv_value(record, field) for field in DEEP_METRIC_FIELDS}


def flatten_daily_report_rows(
    rows: list[dict[str, Any]],
    *,
    level: str,
) -> list[dict[str, Any]]:
    flattened: list[dict[str, Any]] = []
    for row in rows:
        metadata = row.get("metadata") if isinstance(row.get("metadata"), dict) else {}
        for record in report_granularity_rows(row):
            date_value = dict_get_any(record, ("date", "startTime"))
            out: dict[str, Any] = {"date": "" if date_value is None else str(date_value)}
            if level == "campaign":
                out.update(
                    {
                        "campaignId": str(dict_get_any(metadata, ("campaignId", "campaignID", "id")) or ""),
                        "campaignName": str(
                            dict_get_any(metadata, ("campaignName", "campaign", "name")) or ""
                        ),
                        "currency": (
                            money_currency(record.get("localSpend"))
                            or money_currency(record.get("avgCPT"))
                            or money_currency(record.get("avgCPA"))
                            or str(dict_get_any(record, ("currency", "currencyCode")) or "")
                        ),
                    }
                )
            elif level == "adgroup":
                out.update(
                    {
                        "adGroupId": str(dict_get_any(metadata, ("adGroupId", "adgroupId", "adGroupID", "id")) or ""),
                        "adGroupName": str(dict_get_any(metadata, ("adGroupName", "adgroupName", "name")) or ""),
                        "currency": (
                            money_currency(record.get("localSpend"))
                            or money_currency(record.get("avgCPT"))
                            or money_currency(record.get("avgCPA"))
                            or str(dict_get_any(record, ("currency", "currencyCode")) or "")
                        ),
                    }
                )
            elif level == "keyword":
                out.update(
                    {
                        "adGroupId": str(dict_get_any(metadata, ("adGroupId", "adgroupId")) or ""),
                        "keyword": str(dict_get_any(metadata, ("keyword", "keywordText", "text")) or ""),
                        "matchType": str(dict_get_any(metadata, ("matchType", "keywordMatchType")) or ""),
                        "metadata.bidAmount": numeric_or_blank(metadata.get("bidAmount")),
                    }
                )
            out.update(flatten_metric_record(record))
            flattened.append(out)
    return flattened


def fetch_daily_report(
    client: AppleAdsClient,
    *,
    org_id: str,
    path: str,
    level: str,
    label: str,
    start: date,
    end: date,
    campaign_id_filter: str | Iterable[str] | None = None,
    limit: int = 1000,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    all_rows: list[dict[str, Any]] = []
    first_body: dict[str, Any] | None = None
    offset = 0
    while True:
        body = build_daily_report_body(
            start=start,
            end=end,
            offset=offset,
            limit=limit,
            campaign_id_filter=campaign_id_filter,
        )
        if first_body is None:
            first_body = body
        try:
            payload = client.request_json(
                "POST",
                path,
                step=label,
                org_id=org_id,
                json_body=body,
            )
        except AsaApiError as exc:
            if no_keyword_error(exc):
                log(f"{label}: 0 rows; skipped known no-keyword response: {exc.body}")
                assert first_body is not None
                log(f"{label} request body: {json.dumps(first_body, ensure_ascii=False)}")
                return [], first_body
            raise
        rows = payload_rows(payload)
        all_rows.extend(flatten_daily_report_rows(rows, level=level))
        total = pagination_total(payload)
        offset += len(rows)
        if not rows:
            break
        if total is not None and offset >= total:
            break
        if len(rows) < limit and total is None:
            break
    assert first_body is not None
    if not all_rows:
        log(f"{label}: 0 rows")
        log(f"{label} request body: {json.dumps(first_body, ensure_ascii=False)}")
    return all_rows, first_body


def sort_daily_rows(rows: list[dict[str, Any]], fields: tuple[str, ...]) -> list[dict[str, Any]]:
    return sorted(rows, key=lambda row: tuple(str(row.get(field, "")) for field in fields))


def decimal_sum(rows: list[dict[str, Any]], field: str) -> Decimal:
    total = Decimal("0")
    for row in rows:
        value = row.get(field)
        if value in ("", None):
            continue
        try:
            total += Decimal(str(value))
        except InvalidOperation:
            continue
    return total


def int_sum(rows: list[dict[str, Any]], field: str) -> int:
    total = 0
    for row in rows:
        value = row.get(field)
        if value in ("", None):
            continue
        try:
            total += int(Decimal(str(value)))
        except (InvalidOperation, ValueError):
            continue
    return total


def format_decimal(value: Decimal, places: str = "0.0001") -> str:
    quantized = value.quantize(Decimal(places))
    text = format(quantized, "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def ratio_or_blank(numerator: Decimal, denominator: int) -> str:
    if denominator <= 0:
        return ""
    return format_decimal(numerator / Decimal(denominator))


def summarize_deep_campaign(
    *,
    campaign: dict[str, Any],
    requested_start: date,
    effective_start: date,
    end: date,
    adgroup_rows: list[dict[str, Any]],
    keyword_rows: list[dict[str, Any]],
    daily_campaign_rows: list[dict[str, Any]],
    daily_adgroup_rows: list[dict[str, Any]],
    daily_keyword_rows: list[dict[str, Any]],
) -> None:
    dates = sorted({str(row.get("date", "")) for row in daily_campaign_rows if row.get("date")})
    coverage = f"{dates[0]} to {dates[-1]}" if dates else "no campaign daily rows"
    spend = decimal_sum(daily_campaign_rows, "localSpend")
    taps = int_sum(daily_campaign_rows, "taps")
    tap_installs = int_sum(daily_campaign_rows, "tapInstalls")
    total_installs = int_sum(daily_campaign_rows, "totalInstalls")
    daily_budget = json_number_or_none(campaign.get("dailyBudgetAmount"))
    currency = (
        money_currency(campaign.get("dailyBudgetAmount"))
        or money_currency(campaign.get("budgetAmount"))
        or ""
    )
    clamp_note = ""
    if effective_start != requested_start:
        clamp_note = f" (requested start {requested_start.isoformat()} clamped to campaign creationTime)"

    log("Deep campaign summary:")
    log(
        "  "
        f"campaignId={campaign.get('id')} "
        f"dailyBudgetAmount={daily_budget} "
        f"biddingStrategy={campaign.get('biddingStrategy') or ''} "
        f"currency={currency} "
        f"effective_window={effective_start.isoformat()} to {end.isoformat()}{clamp_note}; "
        f"daily_data_coverage={coverage}"
    )
    log(f"  ad_groups={len(adgroup_rows)} keywords={len(keyword_rows)}")
    log(
        "  "
        f"daily_campaign_rows={len(daily_campaign_rows)} "
        f"daily_adgroup_rows={len(daily_adgroup_rows)} "
        f"daily_keyword_rows={len(daily_keyword_rows)}"
    )
    log(
        "  "
        f"sanity: sum(localSpend)={format_decimal(spend)} "
        f"sum(taps)={taps} "
        f"sum(tapInstalls)={tap_installs} "
        f"sum(totalInstalls)={total_installs} "
        f"blended_tap_CPI={ratio_or_blank(spend, tap_installs)} "
        f"total_CPI={ratio_or_blank(spend, total_installs)}"
    )


def pull_campaign_deep(
    client: AppleAdsClient,
    *,
    org_id: str,
    campaign_id: str,
    start: date,
    end: date,
    outdir: Path,
) -> dict[str, Path]:
    outdir.mkdir(parents=True, exist_ok=True)
    output_paths = {key: outdir / name for key, name in DEEP_OUTPUT_NAMES.items()}

    campaign = fetch_campaign_config(client, org_id, campaign_id)
    effective_start = start
    creation_date = iso_datetime_date(campaign.get("creationTime"))
    if creation_date is not None and start < creation_date:
        effective_start = creation_date
        log(f"Effective start clamped to campaign creationTime date: {effective_start.isoformat()}")
    if end < effective_start:
        raise SystemExit(
            f"Requested end {end.isoformat()} is before effective start {effective_start.isoformat()}"
        )

    write_json(output_paths["config"], campaign_config_for_output(campaign))
    log(f"Campaign config written: {output_paths['config']}")

    adgroups_raw = fetch_paginated_get(
        client,
        org_id=org_id,
        path=f"/campaigns/{campaign_id}/adgroups",
        step=f"adgroups_campaign_{campaign_id}",
    )
    adgroup_rows = [adgroup_for_output(row) for row in adgroups_raw]
    write_csv_with_fields(output_paths["adgroups"], DEEP_ADGROUP_FIELDS, adgroup_rows)
    log(f"Ad groups written: {len(adgroup_rows)} rows -> {output_paths['adgroups']}")

    keyword_rows = fetch_targeting_keywords(
        client,
        org_id=org_id,
        campaign_id=campaign_id,
        adgroups=adgroups_raw,
    )
    write_csv_with_fields(output_paths["keywords"], DEEP_KEYWORD_CONFIG_FIELDS, keyword_rows)
    log(f"Targeting keywords written: {len(keyword_rows)} rows -> {output_paths['keywords']}")

    daily_campaign_rows, _ = fetch_daily_report(
        client,
        org_id=org_id,
        path="/reports/campaigns",
        level="campaign",
        label=f"daily_campaign_report_{campaign_id}",
        start=effective_start,
        end=end,
        campaign_id_filter=campaign_id,
    )
    daily_campaign_rows = sort_daily_rows(daily_campaign_rows, ("date",))
    write_csv_with_fields(
        output_paths["daily_campaign"],
        DEEP_CAMPAIGN_DAILY_FIELDS,
        daily_campaign_rows,
    )
    log(f"Daily campaign report written: {len(daily_campaign_rows)} rows -> {output_paths['daily_campaign']}")

    daily_adgroup_rows, _ = fetch_daily_report(
        client,
        org_id=org_id,
        path=f"/reports/campaigns/{campaign_id}/adgroups",
        level="adgroup",
        label=f"daily_adgroup_report_{campaign_id}",
        start=effective_start,
        end=end,
    )
    daily_adgroup_rows = sort_daily_rows(daily_adgroup_rows, ("date", "adGroupId"))
    write_csv_with_fields(
        output_paths["daily_adgroup"],
        DEEP_ADGROUP_DAILY_FIELDS,
        daily_adgroup_rows,
    )
    log(f"Daily adgroup report written: {len(daily_adgroup_rows)} rows -> {output_paths['daily_adgroup']}")

    daily_keyword_rows, _ = fetch_daily_report(
        client,
        org_id=org_id,
        path=f"/reports/campaigns/{campaign_id}/keywords",
        level="keyword",
        label=f"daily_keyword_report_{campaign_id}",
        start=effective_start,
        end=end,
    )
    daily_keyword_rows = sort_daily_rows(daily_keyword_rows, ("date", "adGroupId", "keyword", "matchType"))
    write_csv_with_fields(
        output_paths["daily_keyword"],
        DEEP_KEYWORD_DAILY_FIELDS,
        daily_keyword_rows,
    )
    log(f"Daily keyword report written: {len(daily_keyword_rows)} rows -> {output_paths['daily_keyword']}")

    summarize_deep_campaign(
        campaign=campaign,
        requested_start=start,
        effective_start=effective_start,
        end=end,
        adgroup_rows=adgroup_rows,
        keyword_rows=keyword_rows,
        daily_campaign_rows=daily_campaign_rows,
        daily_adgroup_rows=daily_adgroup_rows,
        daily_keyword_rows=daily_keyword_rows,
    )
    return output_paths


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pull Apple Ads keyword-level reports.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Path to asa-api-credentials.json")
    parser.add_argument("--fetch-orgid", action="store_true", help="Only fetch /acls and write orgId to config.")
    parser.add_argument(
        "--no-coverage-check",
        action="store_true",
        help="Bỏ bước đối chiếu độ phủ theo ngày (mặc định LUÔN chạy). Chỉ dùng khi đang gỡ lỗi.",
    )
    parser.add_argument(
        "--strict-coverage",
        action="store_true",
        help="Thoát mã 2 nếu độ phủ THIẾU hoặc không đối chiếu được — dùng cho lượt kéo tự động.",
    )
    parser.add_argument("--campaign-daily", action="store_true", help="Pull campaign-level daily USD report for the whole org.")
    parser.add_argument("--adgroup-daily", action="store_true", help="Pull ad-group-level daily USD report for the whole org.")
    parser.add_argument("--campaign-deep", help="Pull config, ad groups, keywords, and daily reports for one campaign ID.")
    parser.add_argument("--impression-share", action="store_true", help="Pull async Apple Ads Impression Share custom reports.")
    parser.add_argument("--storefronts", action="store_true", help="Pull Apple Ads supported countries/regions.")
    parser.add_argument("--keyword-recommendations", action="store_true", help="Probe read-only keyword recommendation/popularity endpoints.")
    parser.add_argument("--adam-id", default=DEFAULT_IMPRESSION_SHARE_ADAM_ID, help="App Store adamId for --impression-share.")
    parser.add_argument("--country", default=DEFAULT_IMPRESSION_SHARE_COUNTRY, help="Alpha-2 country code for --impression-share.")
    parser.add_argument("--storefront", default=DEFAULT_KEYWORD_RECOMMENDATION_STOREFRONT, help="Alpha-2 storefront for --keyword-recommendations.")
    parser.add_argument("--seed-file", default=str(DEFAULT_KEYWORD_RECOMMENDATION_SEED_FILE), help="Seed keyword file for --keyword-recommendations.")
    parser.add_argument("--granularity", choices=["DAILY", "WEEKLY"], default="DAILY", help="Impression Share granularity.")
    parser.add_argument("--date-range", choices=["LAST_WEEK", "LAST_2_WEEKS", "LAST_4_WEEKS"], help="Apple dateRange enum, required for WEEKLY custom reports.")
    parser.add_argument("--polls", type=int, default=20, help="Max custom-report polling attempts.")
    parser.add_argument("--poll-interval", type=float, default=5.0, help="Seconds between custom-report polls.")
    parser.add_argument("--report-name-prefix", default=None,
                        help="Prefix for created custom report names (mặc định <mã sản phẩm>_<nước>_imprshare).")
    parser.add_argument("--period", help="Month to pull, format YYYY-MM.")
    parser.add_argument("--start", help="Start date, format YYYY-MM-DD.")
    parser.add_argument("--end", help="End date, format YYYY-MM-DD.")
    parser.add_argument("--project", help="Comma-separated app project code(s) to keep, e.g. MA or MA,MH.")
    parser.add_argument("--out", help="Output CSV path. Defaults under Raw Data for production runs.")
    parser.add_argument("--outdir", help="Output directory for --campaign-deep artifacts.")
    parser.add_argument("--api", choices=API_CHOICES, default="auto",
                        help="auto (mặc định): Ads Platform API v1 trước, v5 dự phòng tới 25/01/2027 · v1: chỉ v1 · "
                             "v5: chỉ v5 (bị từ chối từ 26/01/2027 — ngày Apple tắt v5)")
    parser.add_argument("--v1-selftest", action="store_true", help="Kiểm offline lớp dịch v1 → v5 rồi thoát.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.v1_selftest:
        return v1_selftest()
    projects = parse_projects(args.project)
    if projects is None:
        projects = (PROJECT,)
        log(f"--project không truyền → mặc định gạn về sản phẩm đang xét: {PROJECT}")
    modes = [
        args.campaign_daily,
        args.adgroup_daily,
        bool(args.campaign_deep),
        args.impression_share,
        args.storefronts,
        args.keyword_recommendations,
    ]
    if sum(1 for mode in modes if mode) > 1:
        raise SystemExit("Use only one mode among --campaign-daily, --adgroup-daily, --campaign-deep, --impression-share, --storefronts, and --keyword-recommendations.")
    config = load_config(Path(args.config))
    client = make_client(config, api=args.api)
    log(f"API Apple Ads: {args.api}" + (" (v1 trước, v5 dự phòng)" if args.api == "auto" else ""))

    if args.fetch_orgid:
        org_id = fetch_and_store_org_id(client, config)
        log(f"Fetch orgId completed: orgId={org_id}")
        return 0

    if args.storefronts:
        if args.outdir:
            raise SystemExit("Use --out, not --outdir, with --storefronts.")
        org_id = config.org_id or None
        out_path = resolve_path(args.out, default_storefronts_output_path())
        if org_id:
            log(f"Using configured orgId={org_id}")
        total, has_np, written_path, np_raw = pull_storefronts(
            client,
            org_id=org_id,
            out_path=out_path,
        )
        log(f"Storefronts written: {total} rows -> {written_path}")
        log(f"NP in Apple Ads supported countries/regions: {'YES' if has_np else 'NO'}")
        if np_raw is not None:
            log(f"NP evidence row: {json.dumps(np_raw, ensure_ascii=False, sort_keys=True)}")
        log(f"Summary: token_ok=true storefront_rows={total} np_supported={str(has_np).lower()}")
        return 0

    if args.keyword_recommendations:
        if args.outdir:
            raise SystemExit("Use --out, not --outdir, with --keyword-recommendations.")
        if not args.storefront:
            raise SystemExit("--keyword-recommendations requires --storefront.")
        storefront = str(args.storefront).upper()
        seed_file = Path(args.seed_file)
        if not seed_file.is_absolute():
            seed_file = ROOT / seed_file
        out_path = resolve_path(args.out, default_keyword_recommendations_output_path(storefront))
        org_id = config.org_id or None
        if org_id:
            log(f"Using configured orgId={org_id}")
        else:
            log("Config orgId is empty; probing without X-AP-Context.")
        log(
            "Keyword recommendations pull: "
            f"adamId={DEFAULT_KEYWORD_RECOMMENDATION_ADAM_ID} storefront={storefront} "
            f"seed_file={seed_file} out={out_path}"
        )
        written_path, row_count, winning_label, endpoint_results, output_rows = pull_keyword_recommendations(
            client,
            org_id=org_id,
            storefront=storefront,
            adam_id=DEFAULT_KEYWORD_RECOMMENDATION_ADAM_ID,
            seed_file=seed_file,
            out_path=out_path,
        )
        log(f"Keyword recommendations written: {row_count} rows -> {written_path}")
        if output_rows:
            log("Top 20 by popularity_or_volume:")
            top_rows = sorted(
                output_rows,
                key=lambda row: decimal_value(row.get("popularity_or_volume")),
                reverse=True,
            )[:20]
            for row in top_rows:
                log(json.dumps(row, ensure_ascii=False))
        log(
            "Endpoint probe summary: "
            + json.dumps(endpoint_results, ensure_ascii=False, sort_keys=True)
        )
        log(
            "Summary: "
            f"token_ok=true storefront={storefront} "
            f"selected_endpoint={winning_label or ''} rows={row_count}"
        )
        return 0

    if args.adgroup_daily:
        if args.period:
            raise SystemExit("Use --adgroup-daily with --start/--end, not --period.")
        if args.outdir:
            raise SystemExit("Use --out, not --outdir, with --adgroup-daily.")
        if not args.start or not args.end:
            raise SystemExit("--adgroup-daily requires --start and --end.")
        start = parse_date(args.start, "--start")
        end = parse_date(args.end, "--end")
        if end < start:
            raise SystemExit("--end must be on or after --start")
        out_path = resolve_adgroup_daily_output_path(args.out, start, end, projects=projects)

        org_id = config.org_id
        if not org_id:
            log("Config orgId is empty; fetching orgId first.")
            org_id = fetch_and_store_org_id(client, config)
        else:
            client.obtain_token()
            log(f"Using configured orgId={org_id}")

        project_note = f" project={project_filename_token(projects)}" if projects else ""
        log(f"Adgroup daily pull: {start.isoformat()} to {end.isoformat()}{project_note} out={out_path}")
        extra_sources = extra_sources_for(projects, config_path=args.config, primary_org=org_id, api=args.api)
        campaign_count, adgroup_count, row_count, total_spend = pull_adgroup_daily(
            client,
            org_id=org_id,
            start=start,
            end=end,
            out_path=out_path,
            projects=projects,
            extra_sources=extra_sources,
        )
        if row_count:
            log("First CSV rows:")
            for row in read_csv_sample(out_path):
                log(json.dumps(row, ensure_ascii=False))
        log(
            "Summary: "
            f"token_ok=true orgId={org_id} "
            f"campaigns={campaign_count} adgroups={adgroup_count} "
            f"adgroup_daily_rows={row_count} "
            f"spend_usd={format_decimal(total_spend, '0.01')}"
        )
        return 0

    if args.campaign_daily:
        if args.period:
            raise SystemExit("Use --campaign-daily with --start/--end, not --period.")
        if args.outdir:
            raise SystemExit("Use --out, not --outdir, with --campaign-daily.")
        if not args.start or not args.end:
            raise SystemExit("--campaign-daily requires --start and --end.")
        start = parse_date(args.start, "--start")
        end = parse_date(args.end, "--end")
        if end < start:
            raise SystemExit("--end must be on or after --start")
        out_path = resolve_campaign_daily_output_path(args.out, start, end, projects=projects)

        org_id = config.org_id
        if not org_id:
            log("Config orgId is empty; fetching orgId first.")
            org_id = fetch_and_store_org_id(client, config)
        else:
            client.obtain_token()
            log(f"Using configured orgId={org_id}")

        project_note = f" project={project_filename_token(projects)}" if projects else ""
        log(f"Campaign daily pull: {start.isoformat()} to {end.isoformat()}{project_note} out={out_path}")
        extra_sources = extra_sources_for(projects, config_path=args.config, primary_org=org_id, api=args.api)
        campaign_count, row_count, total_spend = pull_campaign_daily(
            client,
            org_id=org_id,
            start=start,
            end=end,
            out_path=out_path,
            projects=projects,
            coverage_check=not args.no_coverage_check,
            extra_sources=extra_sources,
        )
        if row_count:
            log("First CSV rows:")
            for row in read_csv_sample(out_path):
                log(json.dumps(row, ensure_ascii=False))
        log(
            "Summary: "
            f"token_ok=true orgId={org_id} "
            f"campaigns={campaign_count} campaign_daily_rows={row_count} "
            f"spend_usd={format_decimal(total_spend, '0.01')}"
        )
        return 0

    if args.impression_share:
        if args.period:
            raise SystemExit("Use --impression-share with --start/--end or --date-range, not --period.")
        if args.outdir:
            raise SystemExit("Use --out, not --outdir, with --impression-share.")
        if not args.out:
            raise SystemExit("--impression-share requires --out to avoid writing under Raw Data by default.")
        if args.polls < 1:
            raise SystemExit("--polls must be >= 1")
        if args.poll_interval < 0:
            raise SystemExit("--poll-interval must be >= 0")
        start = parse_date(args.start, "--start") if args.start else None
        end = parse_date(args.end, "--end") if args.end else None
        if bool(start) != bool(end):
            raise SystemExit("Provide both --start and --end, or neither when using --date-range.")
        if start is not None and end is not None and end < start:
            raise SystemExit("--end must be on or after --start")
        if args.date_range and (start or end):
            raise SystemExit("Use either --date-range or --start/--end, not both.")
        if args.granularity == "WEEKLY" and not args.date_range:
            raise SystemExit("Apple requires --date-range with --granularity WEEKLY.")
        out_path = Path(args.out)
        if not out_path.is_absolute():
            out_path = ROOT / out_path

        org_id = config.org_id or DEFAULT_IMPRESSION_SHARE_ORG_ID
        client.obtain_token()
        if config.org_id:
            log(f"Using configured orgId={org_id}")
        else:
            log(f"Using default Impression Share orgId={org_id}")

        log(
            "Impression Share pull: "
            f"adamId={args.adam_id} country={args.country.upper()} "
            f"granularity={args.granularity} "
            f"window={(start.isoformat() if start else args.date_range)}"
            f"{(' to ' + end.isoformat()) if end else ''} "
            f"out={out_path}"
        )
        report_count, row_count, _ = pull_impression_share(
            client,
            org_id=org_id,
            adam_id=str(args.adam_id),
            country=str(args.country).upper(),
            start=start,
            end=end,
            out_path=out_path,
            granularity=args.granularity,
            date_range=args.date_range,
            max_polls=args.polls,
            poll_interval=args.poll_interval,
            report_name_prefix=args.report_name_prefix or f"{PROJECT.lower()}_{str(args.country).lower()}_imprshare",
        )
        log(f"Summary: token_ok=true orgId={org_id} impression_share_reports={report_count} rows={row_count}")
        return 0

    if args.campaign_deep:
        if args.period:
            raise SystemExit("Use --campaign-deep with --start/--end, not --period.")
        if args.out:
            raise SystemExit("Use --outdir, not --out, with --campaign-deep.")
        if not args.start or not args.end or not args.outdir:
            raise SystemExit("--campaign-deep requires --start, --end, and --outdir.")
        start = parse_date(args.start, "--start")
        end = parse_date(args.end, "--end")
        if end < start:
            raise SystemExit("--end must be on or after --start")
        outdir = Path(args.outdir)
        if not outdir.is_absolute():
            outdir = ROOT / outdir

        org_id = config.org_id
        if not org_id:
            log("Config orgId is empty; fetching orgId first.")
            org_id = fetch_and_store_org_id(client, config)
        else:
            client.obtain_token()
            log(f"Using configured orgId={org_id}")

        log(
            f"Deep campaign pull: campaignId={args.campaign_deep} "
            f"window={start.isoformat()} to {end.isoformat()} outdir={outdir}"
        )
        pull_campaign_deep(
            client,
            org_id=org_id,
            campaign_id=str(args.campaign_deep),
            start=start,
            end=end,
            outdir=outdir,
        )
        return 0

    start, end, period_token = resolve_date_range(args)
    out_path = resolve_output_path(args.out, period_token, projects=projects, start=start, end=end)
    org_id = config.org_id
    if not org_id:
        log("Config orgId is empty; fetching orgId first.")
        org_id = fetch_and_store_org_id(client, config)
    else:
        client.obtain_token()
        log(f"Using configured orgId={org_id}")

    project_note = f" project={project_filename_token(projects)}" if projects else ""
    log(f"Pull window: {start.isoformat()} to {end.isoformat()}{project_note}")
    extra_sources = extra_sources_for(projects, config_path=args.config, primary_org=org_id, api=args.api)
    campaign_count, row_count = pull_keywords(
        client,
        org_id=org_id,
        start=start,
        end=end,
        out_path=out_path,
        projects=projects,
        extra_sources=extra_sources,
    )
    if row_count:
        log("First CSV rows:")
        for row in read_csv_sample(out_path):
            log(json.dumps(row, ensure_ascii=False))
    log(f"Summary: token_ok=true orgId={org_id} campaigns={campaign_count} keyword_rows={row_count}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AsaApiError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2) from exc
