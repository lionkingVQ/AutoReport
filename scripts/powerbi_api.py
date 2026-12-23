#!/usr/bin/env python3
"""powerbi_api.py — Đọc số Business Metrics THẲNG từ endpoint dữ liệu của Power BI.

Vì sao có file này (25/08/2026): `powerbi_pull.py` lái giao diện Power BI bằng Playwright
rồi bấm nút Export. Đường đó chậm (mỗi kỳ một lượt bấm), gãy mỗi khi report đổi bố cục/slicer,
và bản xuất ra cột nào phụ thuộc trang report đang mở (sự cố #12). Endpoint mà chính trang
report gọi (`/explore/querydata`) nhận Bearer token thường — không cần trình duyệt, trả JSON
đúng hạt dữ liệu mình khai, nên kéo cả danh mục 13 sản phẩm × 15 tháng chỉ còn vài phút.

Chuỗi xác thực (không có bước thủ công nào sau lần đăng nhập đầu):
    phiên đã lưu (.secrets/pbi_session_state.json)
      -> refresh token MSAL  -> access token AAD  -> /explore/querydata

Token + metadata report được cache trong `.secrets/` (đã gitignore) và TỰ dựng lại được:
mất cache thì module mở lại phiên Playwright đúng một lần rồi tự lấy đủ.

Dùng như thư viện (tên dự án lấy từ registry, KHÔNG gõ cứng):
    from powerbi_api import query_busmetrics, powerbi_name_of
    rows = query_busmetrics(["Total rev"], "2026-07-01", "2026-07-31",
                            project=powerbi_name_of(code))  # agnostic-ok: ví dụ minh hoạ

Tự kiểm nhanh:
    python scripts/powerbi_api.py --selftest
"""

from __future__ import annotations

import csv
import http.client
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
SECRETS_DIR = REPO_ROOT / ".secrets"
STATE_FILE = SECRETS_DIR / "pbi_session_state.json"
TOKEN_CACHE = SECRETS_DIR / "pbi_api_token.json"
META_CACHE = SECRETS_DIR / "pbi_api_meta.json"

# SỔ ĐĂNG KÝ REPORT — mỗi report là một MODEL RIÊNG trên Power BI, tên bảng và tên đo
# không dùng chung được. Thêm nguồn mới = thêm một mục ở đây, không sửa hàm nào.
#   · `group` = id workspace, để None nếu report nằm trong workspace cá nhân của tài khoản
#     (URL hiện `groups/me`) — khi đó metadata đọc qua `/v1.0/myorg/reports/{id}`.
REPORTS = {
    "busmetrics": {
        "group": "e7b91dae-f0e2-4403-b529-43df8e5f8809",
        "report": "7601a839-22b5-4cde-8fc9-c2b8c919f15a",
        "ten": "MKT — Business Metrics",
    },
    "product_perf": {
        "group": None,
        "report": "f2cfd767-6168-4bd2-a0f5-a4922f34a16b",
        "ten": "Product Performance - New Ver (retention, engagement, chi phí sản phẩm)",
    },
}
DEFAULT_REPORT = "busmetrics"

# Khai báo model đọc lúc chạy (config/powerbi_models.json). Report của MỘT sản phẩm không
# được nằm trong file này: mã engine mang tên sản phẩm là thứ cổng agnostic đếm, và một
# report riêng thì sản phẩm khác không dùng tới.
MODELS_CONFIG = REPO_ROOT / "config" / "powerbi_models.json"

# Hình dạng model MẶC ĐỊNH = model dùng chung (busmetrics). Model nào không khai gì thì
# rơi về đây, nên thêm một report cùng hình dạng chỉ tốn 3 dòng config.
_MODEL_FALLBACK = {
    "dims": {"date": ["dim_date", "Date"],
             "country": ["dim_country", "country_name"],
             "platform": ["dim_platform", "Platform"]},
    "measure_entity": "measure_bang_so",
    "platform_aliases": {}, "exclude_platform": [], "measures": {}, "grain": {},
}


def _models_cfg() -> dict:
    if not MODELS_CONFIG.exists():
        return {}
    try:
        return (json.loads(MODELS_CONFIG.read_text(encoding="utf-8-sig")).get("models") or {})
    except Exception as exc:  # khai báo hỏng thì báo ngay, đừng lặng lẽ kéo bằng model khác
        raise PowerBIApiError(f"Không đọc được {MODELS_CONFIG}: {exc}")


def _merge_config_reports() -> None:
    """Report khai trong config được nạp vào sổ REPORTS như thể viết thẳng ở đây."""
    for key, spec in _models_cfg().items():
        rep = (spec or {}).get("report")
        if not rep or key in REPORTS:
            continue
        REPORTS[key] = {"group": rep.get("group"), "report": rep["id"],
                        "ten": rep.get("ten", key)}


def model_of(report: str | None = None) -> dict:
    """Bản đồ tên bảng/cột + hạt của MỘT model. Khoá thiếu thì lấy của model dùng chung."""
    _merge_config_reports()
    spec = _models_cfg().get(report or DEFAULT_REPORT) or {}
    out = {k: (spec.get(k) if spec.get(k) is not None else v)
           for k, v in _MODEL_FALLBACK.items()}
    out["dims"] = {**_MODEL_FALLBACK["dims"], **(spec.get("dims") or {})}
    return out


def field_of(name: str, report: str | None = None) -> tuple | None:
    """Tên đo CHUNG -> (bảng, cột) trong model đang xét. None = model không có đo này."""
    model = model_of(report)
    table = model.get("measures") or {}
    if name in table:
        pair = table[name]
        return tuple(pair) if pair else None
    return (model["measure_entity"], name)

# Giữ ba hằng cũ cho code đang gọi thẳng (powerbi_api_pull, powerbi_api_pkgmix).
GROUP_ID = REPORTS["busmetrics"]["group"]
REPORT_ID = REPORTS["busmetrics"]["report"]
REPORT_URL = f"https://app.powerbi.com/groups/{GROUP_ID}/reports/{REPORT_ID}"


def report_of(key: str | None) -> dict:
    """Tra sổ đăng ký. Sai khoá thì báo ngay, đừng lặng lẽ rơi về report mặc định —
    kéo nhầm report nghĩa là kéo nhầm model, và mọi tên đo sẽ báo 'không tồn tại'."""
    key = key or DEFAULT_REPORT
    if key not in REPORTS:
        _merge_config_reports()
    if key not in REPORTS:
        raise PowerBIApiError(
            f"Report '{key}' chưa khai trong REPORTS. Đang có: {', '.join(sorted(REPORTS))}.")
    return {"key": key, **REPORTS[key]}

# client_id của Power BI Web App (public client của Microsoft, không phải bí mật của team).
MSAL_CLIENT_ID = "871c010f-5e61-4fb1-83ac-98610a7e9110"
MSAL_SCOPE = "https://analysis.windows.net/powerbi/api/.default openid profile offline_access"
MSAL_TOKEN_URL = "https://login.microsoftonline.com/common/oauth2/v2.0/token"
API_ROOT = "https://api.powerbi.com"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36")

# Bảng đo trong bảng `measure_bang_so` của model MKT.
# CỘNG ĐƯỢC: cộng qua country x platform x ngày ra đúng tổng cấp dự án (đã đối chiếu 16/16 chỉ số).
MEASURES_ADDITIVE = [
    "Total rev", "IAP", "Admob", "Transfer", "Purchase Mobile", "Purchase Web",
    "Number transaction", "Total User", "New User Tổng", "Returning User",
    "User Ads", "User Organic", "ME Ads Install", "ME Ads Non-Install", "Thue", "FO",
]
# KHÔNG CỘNG ĐƯỢC qua platform: model phát cùng một giá trị cho mọi platform của một
# (ngày x country) — cộng 3 platform là nhân ba chi phí chung. Lấy MỘT lần mỗi (ngày, country).
MEASURES_OVERHEAD = ["ME Booking", "ME Branding", "ME Tool", "Luong NS"]


class PowerBIApiError(RuntimeError):
    pass


def _ssl_context():  # -> ssl.SSLContext | None
    """macOS: Python cài từ python.org chưa chạy "Install Certificates.command" → urllib báo CERTIFICATE_VERIFY_FAILED.
    Có certifi (google-auth / requests kéo theo) → dùng kho chứng chỉ của certifi; không có / nền khác → None (kho mặc
    định của hệ thống — Windows giữ nguyên hành vi cũ)."""
    if sys.platform != "darwin":
        return None
    try:
        import ssl
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:  # noqa: BLE001
        return None


# --------------------------------------------------------------------------- token
def _post_form(url: str, form: dict) -> tuple[int, dict]:
    req = urllib.request.Request(
        url, data=urllib.parse.urlencode(form).encode(), method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded",
                 "Origin": "https://app.powerbi.com", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60, context=_ssl_context()) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        return exc.code, {"raw": exc.read().decode("utf-8", "replace")[:500]}


def _read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")


_GRAB_TOKENS_JS = """() => {
  const out = {};
  try {
    for (const k of Object.keys(sessionStorage)) {
      if (k.includes('refreshtoken')) out.rt = sessionStorage.getItem(k);
      if (k.includes('accesstoken') && k.includes('analysis.windows.net/powerbi'))
        out.at = sessionStorage.getItem(k);
    }
  } catch (e) {}
  return out;
}"""


def _tokens_from_browser() -> dict:
    """Mở lại phiên Power BI đã lưu để lấy refresh token MSAL. Chỉ chạy khi cache hỏng/hết hạn."""
    if not STATE_FILE.exists():
        raise PowerBIApiError(
            "Chưa có phiên Power BI (.secrets/pbi_session_state.json). "
            "Chạy `python scripts/powerbi_pull.py --login` một lần để đăng nhập.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:  # pragma: no cover
        raise PowerBIApiError("Thiếu playwright — chạy `python setup.py`.") from exc

    grabbed: dict = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx = browser.new_context(storage_state=str(STATE_FILE), locale="vi-VN",
                                  timezone_id="Asia/Ho_Chi_Minh",
                                  viewport={"width": 1440, "height": 1000})
        page = ctx.new_page()
        page.set_default_timeout(60_000)
        page.goto(REPORT_URL, wait_until="domcontentloaded", timeout=120_000)
        for _ in range(20):
            time.sleep(2)
            grabbed = page.evaluate(_GRAB_TOKENS_JS)
            if grabbed.get("rt"):
                break
        try:
            ctx.storage_state(path=str(STATE_FILE))  # gia hạn cookie phiên
        except Exception:
            pass
        ctx.close()
        browser.close()

    if not grabbed.get("rt"):
        raise PowerBIApiError(
            "Phiên Power BI đã lưu không còn đăng nhập được. "
            "Chạy `python scripts/powerbi_pull.py --login` để đăng nhập lại.")
    payload = {"refresh_token": json.loads(grabbed["rt"])["secret"]}
    if grabbed.get("at"):
        access = json.loads(grabbed["at"])
        payload["access_token"] = access["secret"]
        payload["expires_at"] = int(access.get("expiresOn") or 0)
    _write_json(TOKEN_CACHE, payload)
    return payload


def get_token(force: bool = False) -> str:
    cache = _read_json(TOKEN_CACHE)
    if not force and cache.get("access_token") and cache.get("expires_at", 0) > time.time() + 300:
        return cache["access_token"]
    if cache.get("refresh_token"):
        status, body = _post_form(MSAL_TOKEN_URL, {
            "client_id": MSAL_CLIENT_ID, "grant_type": "refresh_token",
            "refresh_token": cache["refresh_token"], "scope": MSAL_SCOPE})
        if status == 200 and body.get("access_token"):
            _write_json(TOKEN_CACHE, {
                "refresh_token": body.get("refresh_token", cache["refresh_token"]),
                "access_token": body["access_token"],
                "expires_at": int(time.time()) + int(body.get("expires_in", 3600))})
            return body["access_token"]
    cache = _tokens_from_browser()
    if cache.get("access_token") and cache.get("expires_at", 0) > time.time() + 60:
        return cache["access_token"]
    status, body = _post_form(MSAL_TOKEN_URL, {
        "client_id": MSAL_CLIENT_ID, "grant_type": "refresh_token",
        "refresh_token": cache["refresh_token"], "scope": MSAL_SCOPE})
    if status != 200 or not body.get("access_token"):
        raise PowerBIApiError(f"Không đổi được refresh token thành access token: {body}")
    _write_json(TOKEN_CACHE, {
        "refresh_token": body.get("refresh_token", cache["refresh_token"]),
        "access_token": body["access_token"],
        "expires_at": int(time.time()) + int(body.get("expires_in", 3600))})
    return body["access_token"]


# --------------------------------------------------------------------------- http
def call(url: str, payload: Any = None, method: str | None = None,
         retry: bool = True) -> tuple[int, str]:
    token = get_token()
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        url, data=data, method=method or ("POST" if payload is not None else "GET"),
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/json;charset=UTF-8",
                 "Accept": "application/json, text/plain, */*",
                 "Referer": "https://app.powerbi.com/", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=300, context=_ssl_context()) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        if exc.code in (401, 403) and retry:
            get_token(force=True)
            return call(url, payload, method, retry=False)
        return exc.code, body
    except urllib.error.URLError as exc:
        if retry:
            time.sleep(3)
            return call(url, payload, method, retry=False)
        raise PowerBIApiError(f"Không gọi được {url}: {exc}") from exc
    except (TimeoutError, ConnectionError, OSError, http.client.HTTPException) as exc:
        # Đứt giữa chừng khi ĐANG ĐỌC body (không phải lúc bắt tay) nên `URLError` không bắt
        # được. Mẻ kéo dài hàng chục phút thì kiểu đứt này gần như chắc chắn xảy ra một lần —
        # không thử lại thì cả sản phẩm hỏng ở tháng thứ tư và phải kéo lại từ đầu.
        if retry:
            time.sleep(5)
            return call(url, payload, method, retry=False)
        raise PowerBIApiError(f"Đứt kết nối khi đọc {url}: {exc}") from exc


# --------------------------------------------------------------------------- metadata
def _discover_meta(rep: dict) -> dict:
    """Tìm cluster + dataset + id nội bộ của MỘT report. Không gõ cứng gì ngoài id report.

    Chuỗi tra: REST cho cluster + datasetId → `/metadata/recent/` cho id NỘI BỘ (số) →
    `/explore/reports/{id}/exploration` cho `modelId`. Không có đường REST nào đi thẳng từ
    datasetId sang modelId (đã thử `/metadata/models`, `/metadata/datasets/{id}`: cùng 404),
    mà `querydata` thì bắt buộc có `modelId`.
    """
    path = (f"/v1.0/myorg/groups/{rep['group']}/reports/{rep['report']}" if rep.get("group")
            else f"/v1.0/myorg/reports/{rep['report']}")
    status, body = call(API_ROOT + path)
    if status != 200:
        raise PowerBIApiError(
            f"Không đọc được metadata report '{rep['key']}' (HTTP {status}): {body[:300]}")
    info = json.loads(body)
    cluster = info["@odata.context"].split("/v1.0/")[0]
    dataset_id = info["datasetId"]

    status, body = call(f"{cluster}/metadata/recent/")
    artifact_id = None
    if status == 200:
        for item in json.loads(body):
            if str(item.get("objectId", "")).lower() == rep["report"].lower():
                artifact_id = item.get("artifactId")
                break
    if artifact_id is None:
        raise PowerBIApiError(
            f"Report '{rep['key']}' chưa có trong danh sách gần đây của tài khoản nên không tra "
            "được id nội bộ. Mở report đó một lần trên trình duyệt rồi chạy lại.")

    status, body = call(f"{cluster}/explore/reports/{artifact_id}/exploration")
    if status != 200:
        raise PowerBIApiError(
            f"Không đọc được định nghĩa report '{rep['key']}' (HTTP {status}).")
    parsed = json.loads(body)
    model_id = (parsed.get("report") or {}).get("modelId") or parsed.get("modelId")
    if not model_id:
        raise PowerBIApiError(f"Định nghĩa report '{rep['key']}' không khai modelId.")
    meta = {"cluster": cluster, "dataset_id": dataset_id,
            "artifact_id": artifact_id, "model_id": int(model_id)}
    cache = _read_json(META_CACHE)
    if "cluster" in cache and "by_report" not in cache:
        cache = {"by_report": {REPORTS[DEFAULT_REPORT]["report"]: cache}}  # nâng cấp cache cũ
    cache.setdefault("by_report", {})[rep["report"]] = meta
    _write_json(META_CACHE, cache)
    return meta


def get_meta(report: str | None = None, force: bool = False) -> dict:
    rep = report_of(report)
    cache = _read_json(META_CACHE)
    if "cluster" in cache and "by_report" not in cache:  # cache một-report của bản trước
        cache = {"by_report": {REPORTS[DEFAULT_REPORT]["report"]: cache}}
    cached = (cache.get("by_report") or {}).get(rep["report"]) or {}
    if not force and all(cached.get(k) for k in ("cluster", "dataset_id", "model_id")):
        return cached
    return _discover_meta(rep)


# --------------------------------------------------------------------------- query
# ComparisonKind của Power BI: 0 =, 1 >, 2 >=, 3 <, 4 <=.
# Dùng 3 cho vế phải là CẮT MẤT NGÀY CUỐI mà không báo lỗi — đúng lớp lỗi "thiếu im lặng".
_CMP_GE, _CMP_LE = 2, 4


def _col(source: str, prop: str, name: str) -> dict:
    return {"Column": {"Expression": {"SourceRef": {"Source": source}}, "Property": prop},
            "Name": name}


# Một chiều/một chỉ số được mô tả bằng (bí danh, tên bảng, tên cột). Bí danh là chữ ngắn
# dùng lại trong cùng câu truy vấn — hai chỉ số cùng bảng thì dùng chung một bí danh.
Field = tuple


def build_semantic_query(dims: Iterable[Field], measures: Iterable[Field], start: str, end: str,
                         *, project: str | None = None,
                         filters: Iterable[tuple] | None = None,
                         not_filters: Iterable[tuple] | None = None,
                         report: str | None = None) -> dict:
    """Dựng câu truy vấn cho BẤT KỲ bảng nào trong model, không riêng `measure_bang_so`.

    dims/measures: (bí danh, bảng, cột). filters: (bí danh, bảng, cột, giá trị | list giá trị).
    not_filters: cùng dạng nhưng là LOẠI TRỪ — cần cho rổ "phần còn lại" của một chiều mà
    giá trị là TỈ LỆ: tỉ lệ không cộng được, nên rổ đó phải để chính Power BI tính trên tập
    "mọi nước trừ nhóm lõi", không phải cộng tay từ các nước lẻ.
    Luôn có bộ lọc ngày `>= start` và `<= end` (INCLUSIVE hai đầu).
    """
    rep = report_of(report)
    meta = get_meta(rep["key"])
    dims, measures = list(dims), list(measures)
    frm: list[dict] = []
    seen: set[str] = set()

    def use(alias: str, entity: str) -> None:
        if alias not in seen:
            frm.append({"Name": alias, "Entity": entity, "Type": 0})
            seen.add(alias)

    for alias, entity, _ in dims + measures:
        use(alias, entity)
    use("d", "dim_date")

    select: list[dict] = [_col(a, p, f"{e}.{p}") for a, e, p in dims]
    select += [{"Measure": {"Expression": {"SourceRef": {"Source": a}}, "Property": p},
                "Name": f"{e}.{p}"} for a, e, p in measures]

    date_col = {"Column": {"Expression": {"SourceRef": {"Source": "d"}}, "Property": "Date"}}
    where = [{"Condition": {"And": {
        "Left": {"Comparison": {"ComparisonKind": _CMP_GE, "Left": date_col,
                                "Right": {"Literal": {"Value": f"datetime'{start}T00:00:00'"}}}},
        "Right": {"Comparison": {"ComparisonKind": _CMP_LE, "Left": date_col,
                                 "Right": {"Literal": {"Value": f"datetime'{end}T00:00:00'"}}}}}}}]

    def add_in(alias: str, entity: str, prop: str, values) -> None:
        use(alias, entity)
        if isinstance(values, (str, int, float)):
            values = [values]
        literals = [[{"Literal": {"Value": "'" + str(v).replace("'", "''") + "'"}}] for v in values]
        where.append({"Condition": {"In": {
            "Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": alias}},
                                        "Property": prop}}],
            "Values": literals}}})

    def add_not_in(alias: str, entity: str, prop: str, values) -> None:
        use(alias, entity)
        if isinstance(values, (str, int, float)):
            values = [values]
        literals = [[{"Literal": {"Value": "'" + str(v).replace("'", "''") + "'"}}] for v in values]
        where.append({"Condition": {"Not": {"Expression": {"In": {
            "Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": alias}},
                                        "Property": prop}}],
            "Values": literals}}}}})

    if project:
        add_in("pr", "dim_project", "project", project)
    for alias, entity, prop, values in (filters or []):
        add_in(alias, entity, prop, values)
    for alias, entity, prop, values in (not_filters or []):
        add_not_in(alias, entity, prop, values)

    query = {"Version": 2, "From": frm, "Select": select, "Where": where}
    if any(p == "Date" and e == "dim_date" for _, e, p in dims):
        query["OrderBy"] = [{"Direction": 1, "Expression": date_col}]
    command = {"SemanticQueryDataShapeCommand": {
        "Query": query,
        "Binding": {"Primary": {"Groupings": [{"Projections": list(range(len(select)))}]},
                    "DataReduction": {"DataVolume": 3,
                                      "Primary": {"Window": {"Count": 500_000}}},
                    "Version": 1},
        "ExecutionMetricsKind": 1}}
    return {"version": "1.0.0",
            "queries": [{"Query": {"Commands": [command]}, "QueryId": "",
                         "ApplicationContext": {"DatasetId": meta["dataset_id"],
                                                "Sources": [{"ReportId": rep["report"]}]}}],
            "cancelQueries": [], "modelId": meta["model_id"],
            "userPreferredLocale": "vi-VN", "allowLongRunningQueries": True,
            "_report": rep["key"]}


def build_query(measures: Iterable[str], start: str, end: str, *, project: str | None = None,
                by_date: bool = True, by_country: bool = True,
                by_platform: bool = True, report: str | None = None) -> dict:
    """Lối tắt cho bảng đo chính của MỘT model — vỏ mỏng của build_semantic_query.

    Tên bảng/cột KHÔNG gõ cứng ở đây: chúng đến từ config/powerbi_models.json qua
    `model_of()` / `field_of()`. Model dùng chung giữ nguyên hình dạng cũ.
    Đo mà model không có (`field_of` trả None) bị BỎ khỏi câu truy vấn — người gọi đọc lại
    bằng `measure()` sẽ ra 0, và puller biến 0 thành ô trống.
    Bí danh bảng sinh theo TÊN BẢNG nên nhiều bảng đo đứng chung một câu truy vấn được.
    """
    model = model_of(report)
    dims: list[Field] = []
    for want, flag in (("date", by_date), ("country", by_country), ("platform", by_platform)):
        if not flag:
            continue
        entity, prop = model["dims"][want]
        dims.append((want[0], entity, prop))
    fields: list[Field] = []
    seen_field: set = set()
    for name in measures:
        pair = field_of(name, report)
        if pair is None:
            continue
        entity, prop = pair
        # KHÔNG hỏi cùng một (bảng, cột) hai lần: hai tên đo chung có thể chiếu về cùng một
        # cột nguồn (vd Transfer và Purchase Web đều là `Purchase`), mà Power BI trả về
        # descriptor thiếu `Name` khi Select trùng — hỏng lúc giải nén, không lúc gửi.
        if (entity, prop) in seen_field:
            continue
        seen_field.add((entity, prop))
        fields.append(("m_" + entity, entity, prop))
    return build_semantic_query(dims, fields, start, end, project=project, report=report)


def _epoch_to_iso(ms: float) -> str:
    return (datetime(1970, 1, 1, tzinfo=timezone.utc)
            + timedelta(milliseconds=ms)).date().isoformat()


def decode_dsr(response: dict, date_cols: tuple[str, ...] = ("dim_date.Date",)) -> list[dict]:
    """Giải nén DSR: Power BI nén theo cột lặp (R), cột rỗng (Ø) và từ điển giá trị (ValueDicts)."""
    data = response["results"][0]["result"]["data"]
    descriptor = data["descriptor"]["Select"]
    name_of_slot = {s["Value"]: s["Name"] for s in descriptor}
    ds = data["dsr"]["DS"][0]
    dicts = ds.get("ValueDicts", {})
    out: list[dict] = []
    for ph in ds.get("PH", []):
        rows = ph.get("DM0") or ph.get("DM1") or []
        schema: list[dict] | None = None
        prev: list[Any] = []
        for row in rows:
            if "S" in row:
                schema = row["S"]
                prev = [None] * len(schema)
            if schema is None:
                continue
            if "C" not in row:
                # Truy vấn KHÔNG có chiều nhóm: Power BI trả thẳng {"M0": giá trị},
                # không nén thành mảng "C". Không xử riêng thì mọi tổng gộp về None.
                out.append({name_of_slot.get(slot.get("N"), slot.get("N")): row.get(slot.get("N"))
                            for slot in schema})
                continue
            packed = row.get("C", [])
            repeat = row.get("R", 0)
            null_mask = row.get("Ø", 0)
            values: list[Any] = []
            cursor = 0
            for idx, slot in enumerate(schema):
                if repeat & (1 << idx):
                    values.append(prev[idx] if idx < len(prev) else None)
                    continue
                if null_mask & (1 << idx):
                    values.append(None)
                    continue
                value = packed[cursor] if cursor < len(packed) else None
                cursor += 1
                if slot.get("DN") and isinstance(value, int):
                    table = dicts.get(slot["DN"], [])
                    value = table[value] if 0 <= value < len(table) else value
                values.append(value)
            prev = values
            record = {}
            for idx, slot in enumerate(schema):
                key = name_of_slot.get(slot.get("N"), slot.get("N"))
                value = values[idx]
                if key in date_cols and isinstance(value, (int, float)):
                    value = _epoch_to_iso(value)
                record[key] = value
            out.append(record)
    return out


def run_query(body: dict, report: str | None = None) -> list[dict]:
    """Gửi câu truy vấn. Khoá report đi kèm ngay trong body (`_report`) nên người gọi
    không phải nhớ truyền lại — truyền lệch thì cluster/model của hai report trộn nhau.
    """
    key = report or body.pop("_report", None)
    body.pop("_report", None)
    meta = get_meta(key)
    status, raw = call(f"{meta['cluster']}/explore/querydata?synchronous=true", body)
    if status != 200 and "odelId" in raw:
        meta = get_meta(key, force=True)
        status, raw = call(f"{meta['cluster']}/explore/querydata?synchronous=true", body)
    if status != 200:
        raise PowerBIApiError(
            f"querydata HTTP {status} (report '{key or DEFAULT_REPORT}'): {raw[:400]}")
    return decode_dsr(json.loads(raw.lstrip("﻿")))


def query_busmetrics(measures: Iterable[str], start: str, end: str, *,
                     project: str | None = None, by_date: bool = True,
                     by_country: bool = True, by_platform: bool = True,
                     report: str | None = None) -> list[dict]:
    """Bản ghi trả về LUÔN mang khoá của model dùng chung (`measure_bang_so.<tên chung>`,
    `dim_country.country_name`, `dim_platform.Platform`) dù model nguồn đặt tên gì.

    VÌ SAO đổi khoá ở đây: người gọi đọc số bằng `measure(record, "<tên chung>")`. Trả về
    khoá thô của từng model nghĩa là mỗi puller phải biết tên bảng của từng nguồn — đúng thứ
    file khai báo này sinh ra để xoá. Đo model không có thì KHÔNG có khoá, `measure()` trả 0.
    """
    measures = list(measures)
    rows = run_query(build_query(measures, start, end, project=project, by_date=by_date,
                                 by_country=by_country, by_platform=by_platform,
                                 report=report))
    model = model_of(report)
    if (report or DEFAULT_REPORT) == DEFAULT_REPORT and not model.get("measures"):
        return rows
    src_measure: dict = {}
    for name in measures:
        pair = field_of(name, report)
        if pair:
            src_measure.setdefault(f"{pair[0]}.{pair[1]}", []).append(f"measure_bang_so.{name}")
    src_dim = {}
    for logical, (entity, prop) in (("dim_date.Date", model["dims"]["date"]),
                                    ("dim_country.country_name", model["dims"]["country"]),
                                    ("dim_platform.Platform", model["dims"]["platform"])):
        src_dim[f"{entity}.{prop}"] = logical
    out = []
    for row in rows:
        rec = {}
        for key, value in row.items():
            targets = src_measure.get(key)
            if targets:
                for target in targets:   # một cột nguồn có thể gánh nhiều tên đo chung
                    rec[target] = value
                continue
            rec[src_dim.get(key) or key] = value
        out.append(rec)
    return out


def measure(record: dict, name: str) -> float:
    value = record.get(f"measure_bang_so.{name}")
    if value in (None, ""):
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def measure_of(record: dict, entity: str, name: str) -> float:
    """Đọc một chỉ số của bảng bất kỳ. `measure()` là lối tắt cho `measure_bang_so`."""
    value = record.get(f"{entity}.{name}")
    if value in (None, ""):
        return 0.0
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def powerbi_name_of(code: str) -> str:
    """Mã sản phẩm -> tên dự án đúng như hiển thị trên report BusMetrics.

    Nguồn duy nhất là `config/projects.json` (`powerbi_name` nếu khai, không thì `name`).
    Gõ cứng tên ở đây nghĩa là sản phẩm thứ hai lặng lẽ kéo số của sản phẩm thứ nhất.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from registry import project_display_names  # noqa: PLC0415

    code = str(code).strip().upper()
    for name, mapped in project_display_names().items():
        if mapped == code:
            return name
    raise PowerBIApiError(
        f"Mã sản phẩm '{code}' chưa khai tên hiển thị trên Power BI trong config/projects.json.")


def list_projects(start: str, end: str) -> list[str]:
    """Danh sách dự án có mặt trên report BusMetrics trong khoảng ngày."""
    body = build_query(["Total rev"], start, end, project=None,
                       by_date=False, by_country=False, by_platform=False)
    command = body["queries"][0]["Query"]["Commands"][0]["SemanticQueryDataShapeCommand"]
    query = command["Query"]
    query["From"].append({"Name": "pr", "Entity": "dim_project", "Type": 0})
    query["Select"].insert(0, _col("pr", "project", "dim_project.project"))
    command["Binding"]["Primary"]["Groupings"][0]["Projections"] = list(range(len(query["Select"])))
    return sorted({str(r.get("dim_project.project")) for r in run_query(body)
                   if r.get("dim_project.project")})


# --------------------------------------------------------------------------- land: gộp theo cửa sổ
def merge_keep_outside(target: Path, new_rows: list[dict], key, lo: str, hi: str,
                       col: str = "Date") -> tuple[list[dict], set[str]]:
    """Gộp: giữ nguyên dòng NGOÀI `[lo, hi]` của file đích, chỉ thay phần TRONG khoảng.

    VÌ SAO: file đích phủ cả NĂM, còn một lượt kéo chỉ phủ đúng `--start..--end`. Ghi thẳng
    `new_rows` là xoá trắng mọi tháng ngoài cửa sổ mà không cổng nào kêu — `_pull_coverage.json`
    chỉ ghi tháng vừa kéo nên các tháng cũ vẫn mang `complete:true`. Đo trên đĩa: 02/10/2026 một
    nhịp refresh làm file cơ cấu gói AA từ 2.007 còn 253 dòng; 20/10/2026 file ngày product-perf
    AA 14.480 → 1.611, MA 17.856 → 3.519; 28/10/2026 file cơ cấu gói AA chỉ còn tháng 07–10
    (mất 1.224 dòng của 01–06). `powerbi_api_pull.py` có khuôn này từ 26/08/2026
    (`_merge_keep_outside`) nhưng `powerbi_api_pkgmix.py` / `powerbi_api_productperf.py` ra đời
    sau và không mang theo (process-incidents #15) — nên bản dùng chung đặt ở đây. Cùng một hành
    vi với bản của `powerbi_api_pull.py`: sửa bên nào thì rà bên kia.

    PHẢI gọi TRƯỚC khi cất/ghi đè `target`: hàm đọc file cũ từ đĩa, gọi sau `shutil.move` là
    đọc vào hư không và vẫn mất trắng. So sánh chuỗi ISO (`lo <= nhãn <= hi`) hợp lệ vì cột
    nhãn là YYYY-MM-DD.

    `col` = cột nhãn thời gian: `Date` (hạt ngày) hoặc `Month` (hạt tháng, nhãn là mùng 1). Hạt
    tháng thì người gọi truyền `lo` = mùng 1 của THÁNG ĐẦU cửa sổ, để nhãn của tháng đó nằm trong
    khoảng và bị THAY chứ không nằm lại thành dòng trùng.

    Trả về (dòng đã gộp, đã sắp theo `key`; tập nhãn phân biệt của file CŨ) — số thứ hai để cổng
    co file (`note_shrink`) so lại.
    """
    old: list[dict] = []
    old_days: set[str] = set()
    if target.exists():
        with target.open(encoding="utf-8-sig", newline="") as fh:   # file cũ có thể mang BOM
            for row in csv.DictReader(fh):
                day = (row.get(col) or "").strip()[:10]
                if day:
                    old_days.add(day)
                if not (lo <= day <= hi):
                    old.append(row)
    return sorted(old + new_rows, key=key), old_days


def note_shrink(summary: dict, root: Path, target: Path, merged: list[dict],
                old_days: set[str], col: str = "Date") -> None:
    """Cổng CO FILE: số nhãn thời gian trong file mới không được ít hơn file cũ.

    VÌ SAO cần cổng riêng: lớp lỗi "ghi đè mất phần ngoài khoảng" im lặng trọn vẹn — sổ độ phủ
    chỉ ghi tháng vừa kéo, và `refresh_data.py --check` còn LOẠI tháng bị đánh `complete:false`
    nên mốc phủ trước/sau khi mất data giống nhau từng chữ. Cần `summary["shrunk"]` là một list;
    mỗi phần tử là (đường dẫn tương đối so với `root`, số nhãn cũ, số nhãn mới).
    """
    new_days = {(r.get(col) or "").strip()[:10] for r in merged} - {""}
    if len(new_days) < len(old_days):
        summary["shrunk"].append(
            (str(target.relative_to(root)), len(old_days), len(new_days)))


# --------------------------------------------------------------------------- selftest
def _selftest() -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from product import focus  # noqa: PLC0415

    meta = get_meta()
    name = powerbi_name_of(focus())
    print(f"cluster : {meta['cluster']}")
    print(f"dataset : {meta['dataset_id']}   model: {meta['model_id']}")
    print(f"sản phẩm kiểm thử: {name}")
    fine = query_busmetrics(["Total rev"], "2026-07-01", "2026-07-31", project=name)
    coarse = query_busmetrics(["Total rev"], "2026-07-01", "2026-07-31", project=name,
                              by_date=False, by_country=False, by_platform=False)
    days = {r["dim_date.Date"] for r in fine}
    detail = sum(measure(r, "Total rev") for r in fine)
    total = measure(coarse[0], "Total rev") if coarse else 0.0
    print(f"T7/2026 gộp      : {total:,.0f}")
    print(f"T7/2026 chi tiết : {detail:,.0f}  ({len(fine)} dòng, {len(days)} ngày)")
    ok_sum = abs(detail - total) < max(1.0, abs(total) * 1e-9)
    ok_days = len(days) == 31
    print(f"[{'OK  ' if ok_sum else 'FAIL'}] cộng chi tiết = tổng gộp")
    print(f"[{'OK  ' if ok_days else 'FAIL'}] đủ 31 ngày (biên phải INCLUSIVE)")
    return 0 if (ok_sum and ok_days) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        raise SystemExit(_selftest())
    print(__doc__)
