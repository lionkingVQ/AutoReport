#!/usr/bin/env python3
"""Kéo data AppTweak qua PHIÊN WEB đã đăng nhập (không cần API token trả phí).

Cùng mô hình sensortower_pull.py: đăng nhập 1 lần bằng trình duyệt
(`scripts/apptweak_login.py --login`) → phiên được lưu → script gọi thẳng API nội bộ
`app.apptweak.com/api/v3/...` bằng phiên đó. Chạy được cho app mình LẪN đối thủ.

Toàn bộ nhóm data lấy được đều đã khai sẵn trong REGISTRY bên dưới — cần nhóm nào
thì gọi tên nhóm đó, KHÔNG phải sửa script. Endpoint lạ chưa khai → dùng `--raw`.

Chọn app: --apps (gõ trực tiếp id) | --from-registry (app của dự án đang chạy, đọc
config/projects.json) | --from-followed (app + thị trường đang theo dõi trong workspace).
Trong ví dụ dưới đây, <app-id-ios> là id số trên App Store và <package-android> là tên
package trên Google Play.

    python scripts/apptweak_pull.py --list                     # xem tất cả nhóm data
    python scripts/apptweak_pull.py --pull all --from-followed --start 2026-07-01 --end 2026-07-31
    python scripts/apptweak_pull.py --from-registry --countries jp --pull experiments,cpps,app_events \
        --start 2026-05-01 --end 2026-08-14
    python scripts/apptweak_pull.py --apps <package-android> --countries vn --pull keywords \
        --keywords "<từ khoá 1>,<từ khoá 2>" --start 2026-07-01 --end 2026-07-31
    python scripts/apptweak_pull.py --raw "ios/applications/<app-id-ios>/metadata.json" \
        --param country=jp --param language=ja --param device=iphone

Mỗi lần chạy: CSV vào Raw Data/Market Metrics/<năm>/AppTweak/, kèm bản JSON gốc
trong _raw/ (không mất thông tin khi bảng phẳng hoá làm rơi trường lồng nhau).

Phiên hết hạn → chạy lại: python scripts/apptweak_login.py --login
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Callable
from urllib.parse import quote, urlencode

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from registry import RegistryError, project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = REPO_ROOT / "config" / ".apptweak-state"
STORAGE_STATE = REPO_ROOT / "config" / ".apptweak-auth.json"  # storage_state có cookie SESSION
OUT_ROOT = raw_dir("Market Metrics", code=PROJECT)

HOST = "https://app.apptweak.com"
API = f"{HOST}/api/v3"
WARMUP = f"{HOST}/aso-intelligence"

# Ngôn ngữ mặc định theo mã quốc gia store (ISO — không gắn với sản phẩm nào).
COUNTRY_LANG = {
    "jp": "ja", "vn": "vi", "tw": "zh", "cn": "zh", "id": "id", "us": "en", "gb": "en",
    "kr": "ko", "th": "th", "mm": "my", "np": "ne", "in": "en", "ph": "en", "my": "ms",
    "fr": "fr", "de": "de", "es": "es", "br": "pt", "ru": "ru", "it": "it", "tr": "tr",
}

# Danh sách thị trường mặc định cho các nhóm Market Intelligence (toàn bộ store AppTweak phủ).
MI_COUNTRIES = ("ae,ar,at,au,be,bg,br,by,ca,ch,cl,cn,co,cz,de,dk,dz,ec,ee,eg,es,fi,fr,gb,gr,hk,"
                "hr,hu,id,ie,il,in,it,jo,jp,kr,kw,kz,lb,lt,lv,mo,mx,my,ng,nl,no,nz,om,pe,ph,pk,"
                "pl,pt,qa,ro,ru,sa,se,sg,si,sk,th,tn,tr,tw,ua,us,uy,ve,vn,za")


class AppTweakPullError(RuntimeError):
    pass


# ============================================================ tiện ích chung
def registry_apps() -> list[str]:
    """Định danh app của dự án đang chạy, đọc từ config/projects.json lúc chạy.

    Không có tầng mặc định: thiếu khai báo thì báo lỗi rõ kèm tên trường phải khai,
    TUYỆT ĐỐI không âm thầm dùng định danh của dự án khác — kéo về data của app khác
    mà bảng vẫn ra bình thường là lỗi khó phát hiện nhất.
    """
    ids: list[str] = []
    missing: list[str] = []
    for field in ("asc_app_id", "play_package"):
        try:
            ids.append(project_field(field))
        except RegistryError as exc:
            missing.append(str(exc))
    if not ids:
        raise AppTweakPullError(
            "--from-registry: chưa khai định danh app cho dự án đang chạy trong "
            "config/projects.json. " + " | ".join(missing))
    return ids


def display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def is_ios(app_id: str) -> bool:
    return str(app_id).strip().isdigit()


def store_of(app_id: str) -> str:
    return "ios" if is_ios(app_id) else "android"


def device_of(app_id: str) -> str:
    return "iphone" if is_ios(app_id) else "android"


def store_param(app_id: str) -> str:
    """Tên store theo cách AppTweak gọi trong query (khác tiền tố đường dẫn)."""
    return "itunes" if is_ios(app_id) else "google"


def lang_of(country: str, override: str | None) -> str:
    return override or COUNTRY_LANG.get(str(country).lower(), "en")


def daterange(start: str, end: str) -> list[str]:
    d0 = datetime.strptime(start, "%Y-%m-%d").date()
    d1 = datetime.strptime(end, "%Y-%m-%d").date()
    if d1 < d0:
        raise AppTweakPullError("--end phải >= --start")
    return [(d0 + timedelta(days=i)).isoformat() for i in range((d1 - d0).days + 1)]


def kw_param(keywords: list[str]) -> str:
    return ",".join(quote(k.strip().replace(" ", "+"), safe="+") for k in keywords)


def _joined(value: Any) -> str:
    """Nối list bất kể phần tử là chuỗi, số hay dict {id, name}."""
    if value in (None, ""):
        return ""
    if isinstance(value, (str, int, float)):
        return str(value)
    if isinstance(value, dict):
        return str(value.get("name") or value.get("id") or "")
    parts = []
    for item in value:
        if isinstance(item, dict):
            parts.append(str(item.get("name") or item.get("id") or ""))
        else:
            parts.append(str(item))
    return ",".join(p for p in parts if p)


# ============================================================ phiên đăng nhập
def _inject_saved_cookies(ctx) -> None:
    """Nạp lại cookie từ storage_state (.apptweak-auth.json) vào persistent context.

    Cookie phiên `_apptweak_production_session` có expires=-1 (session cookie) nên
    chromium KHÔNG ghi nó vào profile trên đĩa khi đóng — mở persistent context lần
    sau là mất, bị đá về users/sign_in. storage_state lúc đăng nhập có giữ cookie này
    (kể cả loại session), nên nạp lại đây để phiên còn dùng được các lần sau.
    """
    if not STORAGE_STATE.exists():
        return
    try:
        data = json.loads(STORAGE_STATE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return
    cookies = data.get("cookies") or []
    if cookies:
        try:
            ctx.add_cookies(cookies)
        except Exception:  # noqa: BLE001 — cookie hỏng không được làm chết phiên
            pass


class Session:
    """Phiên trình duyệt đã đăng nhập AppTweak; gọi API nội bộ bằng cookie của phiên."""

    def __init__(self) -> None:
        from playwright.sync_api import sync_playwright

        if not STATE_DIR.exists():
            raise AppTweakPullError(
                f"Chưa có phiên AppTweak ({display(STATE_DIR)}). "
                "Chạy: python scripts/apptweak_login.py --login")
        self._pw = sync_playwright().start()
        self.ctx = self._pw.chromium.launch_persistent_context(
            user_data_dir=str(STATE_DIR), headless=True, locale="en-US",
            viewport={"width": 1500, "height": 1000},
            args=["--disable-blink-features=AutomationControlled"])
        _inject_saved_cookies(self.ctx)
        self.page = self.ctx.pages[0] if self.ctx.pages else self.ctx.new_page()
        self.page.set_default_navigation_timeout(90_000)
        self.page.goto(WARMUP, wait_until="domcontentloaded", timeout=90_000)
        self.page.wait_for_timeout(2_500)
        if "users/sign_in" in self.page.url:
            self.close()
            raise AppTweakPullError(
                "Phiên AppTweak đã hết hạn. Chạy lại: python scripts/apptweak_login.py --login")
        self._ws: str | None = None
        self._account: str | None = None

    def close(self) -> None:
        try:
            self.ctx.close()
        finally:
            self._pw.stop()

    def get(self, url: str, *, retries: int = 3) -> Any:
        last = ""
        for attempt in range(retries):
            r = self.page.request.get(url, timeout=180_000, headers={
                "accept": "application/json",
                "x-requested-with": "XMLHttpRequest",
                "referer": HOST + "/",
            })
            body = r.text()
            if r.status == 200:
                try:
                    return json.loads(body)
                except json.JSONDecodeError:
                    last = f"phản hồi không phải JSON ({len(body)} bytes)"
            else:
                last = f"HTTP {r.status}: {body[:180]}"
                if r.status in (401, 403) and "sign_in" in body:
                    raise AppTweakPullError("Phiên hết hạn — chạy lại apptweak_login.py --login")
                if r.status < 500 and r.status != 429:
                    break
            time.sleep(2 + attempt * 3)
        raise AppTweakPullError(last or "gọi thất bại")

    def post(self, url: str, payload: dict) -> Any:
        r = self.page.request.post(url, data=json.dumps(payload), timeout=180_000, headers={
            "content-type": "application/json", "accept": "application/json",
            "x-requested-with": "XMLHttpRequest", "referer": HOST + "/"})
        body = r.text()
        if r.status not in (200, 201):
            raise AppTweakPullError(f"HTTP {r.status}: {body[:180]}")
        return json.loads(body)

    # --- định danh lấy 1 lần rồi nhớ
    def workspace_id(self) -> str:
        if self._ws is None:
            items = (self.get(f"{API}/user/workspaces") or {}).get("data") or []
            if not items:
                raise AppTweakPullError("Tài khoản không có workspace nào.")
            self._ws = str(items[0]["id"])
        return self._ws

    def account_id(self) -> str:
        """UUID account dùng cho endpoint benchmark; suy từ user/settings."""
        if self._account is None:
            data = self.get(f"{API}/user/settings") or {}
            attrs = (data.get("data") or {}).get("attributes", {})
            self._account = str(attrs.get("account_id") or attrs.get("uuid") or "")
        return self._account


# ============================================================ ghi file
def write_csv(path: Path, rows: list[dict], header: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cols = header or list(dict.fromkeys(k for r in rows for k in r))
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_raw(module: str, tag: str, payload: Any) -> None:
    p = OUT_ROOT / str(date.today().year) / "AppTweak" / "_raw" / f"{module}__{tag}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def out_path(module: str, tag: str, start: str | None, end: str | None) -> Path:
    year = (start or "")[:4] or str(date.today().year)
    span = f"{start}_{end}" if start and end else date.today().isoformat()
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in tag)[:70]
    return OUT_ROOT / year / "AppTweak" / f"at_{module}_{safe}_{span}.csv"


# ============================================================ parser
def flatten(obj: Any, prefix: str = "", depth: int = 0) -> dict:
    """Ép 1 dict lồng nhau thành 1 dòng phẳng (khoá nối bằng dấu chấm)."""
    out: dict[str, Any] = {}
    if depth > 4:
        out[prefix.rstrip(".")] = json.dumps(obj, ensure_ascii=False)[:2000]
        return out
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten(v, f"{prefix}{k}.", depth + 1))
    elif isinstance(obj, list):
        if obj and all(isinstance(x, (str, int, float, type(None))) for x in obj):
            out[prefix.rstrip(".")] = ",".join("" if x is None else str(x) for x in obj)
        else:
            out[prefix.rstrip(".")] = json.dumps(obj, ensure_ascii=False)[:2000]
    else:
        out[prefix.rstrip(".")] = obj
    return out


def _largest_dict_list(obj: Any, depth: int = 0) -> list | None:
    """Tìm mảng-các-dict lớn nhất trong payload — thường là bảng dữ liệu chính."""
    best: list | None = None
    if depth > 5:
        return None
    if isinstance(obj, list):
        if obj and isinstance(obj[0], dict):
            best = obj
        for item in obj[:20]:
            cand = _largest_dict_list(item, depth + 1)
            if cand and (best is None or len(cand) > len(best)):
                best = cand
    elif isinstance(obj, dict):
        for v in obj.values():
            cand = _largest_dict_list(v, depth + 1)
            if cand and (best is None or len(cand) > len(best)):
                best = cand
    return best


def parse_auto(payload: Any, ctx: dict) -> list[dict]:
    """Bộ phân tích chung: mảng-dict → nhiều dòng; dict → 1 dòng phẳng.

    Trường hợp `{"content": {"<key>": {...}}}` với key là keyword/app id → 1 dòng mỗi key.
    """
    body = payload.get("content", payload) if isinstance(payload, dict) else payload
    if isinstance(body, dict) and "data" in body and isinstance(body["data"], (list, dict)):
        body = body["data"]

    base = {k: v for k, v in ctx.items() if v not in (None, "") and not isinstance(v, (list, dict))}

    if isinstance(body, list) and body and isinstance(body[0], dict):
        return [{**base, **flatten(item)} for item in body]

    if isinstance(body, dict):
        values = list(body.values())
        if values and all(isinstance(v, dict) for v in values) and len(body) > 1:
            # `keyword` trong ctx là MỘT từ của yêu cầu, còn payload này trả NHIỀU
            # từ — mỗi key là một từ. Giữ cả hai thì CSV có cột `keyword` lặp lại
            # một giá trị trên mọi dòng trong khi `volume` khác nhau từng dòng, và
            # người đọc lấy đúng cái cột tên dễ hiểu nhất rồi kết luận sai. Bỏ cột
            # scalar, và ghi key ra CẢ `key` lẫn `keyword` để không phải đoán.
            per_key_base = {k: v for k, v in base.items() if k != "keyword"}
            return [{**per_key_base, "key": k, "keyword": k, **flatten(v)} for k, v in body.items()]
        big = _largest_dict_list(body)
        if big and len(big) > 1:
            return [{**base, **flatten(item)} for item in big]
        return [{**base, **flatten(body)}]

    if isinstance(body, list):
        return [{**base, "index": i, "value": v} for i, v in enumerate(body)]
    return [{**base, "value": body}]


def parse_daily_estimate(payload: Any, ctx: dict, root: str, name: str) -> list[dict]:
    content = (payload or {}).get("content", {}) or {}
    app, country, dev = ctx["application_id"], ctx["country"], ctx["device"]
    series = (((content.get(root) or {}).get(country) or {}).get(app) or {}).get(dev) or []
    dates = daterange(ctx["start"], ctx["end"])
    return [{"date": d, "country": country, "application_id": app, "device": dev, name: series[i]}
            for i, d in enumerate(dates) if i < len(series)]


def parse_rankings(payload: Any, ctx: dict) -> list[dict]:
    content = (payload or {}).get("content", {}) or {}
    app, country, dev = ctx["application_id"], ctx["country"], ctx["device"]
    dates = daterange(ctx["start"], ctx["end"])
    rows = []
    branch = ((content.get("rankings") or {}).get(country) or {})
    for rank_type, per_app in branch.items():
        per_cat = ((per_app or {}).get(app) or {}).get(dev) or {}
        for cat, series in per_cat.items():
            for i, d in enumerate(dates):
                if i >= len(series):
                    break
                rows.append({"date": d, "country": country, "application_id": app, "device": dev,
                             "type": rank_type, "category_id": cat, "rank": series[i]})
    return rows


def parse_ratings(payload: Any, ctx: dict) -> list[dict]:
    series = ((payload or {}).get("content", {}) or {}).get("ratings") or []
    dates = daterange(ctx["start"], ctx["end"])
    rows = []
    for i, item in enumerate(series):
        if i >= len(dates):
            break
        if not isinstance(item, dict):
            # Ngày không có snapshot rating trả về null — BỎ QUA ngày đó, đừng dừng cả chuỗi.
            # (Bản cũ `break` ở đây làm cả năm chỉ lấy được 4 ngày đầu, 120 tổ hợp còn 45 dòng.)
            continue
        rows.append({"date": dates[i], "country": ctx["country"], "application_id": ctx["application_id"],
                     "device": ctx["device"], "star_1": item.get("1"), "star_2": item.get("2"),
                     "star_3": item.get("3"), "star_4": item.get("4"), "star_5": item.get("5"),
                     "total": item.get("total"), "avg": item.get("avg")})
    return rows


def _latest_version(content: dict) -> dict:
    versions = content.get("versions")
    if not isinstance(versions, list) or not versions:
        return {}
    last = versions[-1]
    if not isinstance(last, dict):
        return {"number": str(last)}
    return {"number": str(last.get("version") or last.get("number") or ""),
            "date": str(last.get("release_date") or last.get("date") or last.get("updated") or "")}


def parse_metadata(payload: Any, ctx: dict) -> list[dict]:
    c = (payload or {}).get("content", {}) or {}
    ver = _latest_version(c)
    rating = c.get("rating")
    return [{
        "application_id": ctx["application_id"], "store": ctx["store"], "country": ctx["country"],
        "language": ctx["language"], "title": c.get("title"), "subtitle": c.get("subtitle"),
        "developer": _joined(c.get("developer")), "version": ver.get("number", ""),
        "release_date": c.get("release_date"), "last_update": ver.get("date", ""),
        "price": c.get("price"),
        "rating": rating.get("average") if isinstance(rating, dict) else rating,
        "rating_count": rating.get("count") if isinstance(rating, dict) else None,
        "categories": _joined(c.get("genres") or c.get("categories")),
        "screenshots_count": len(c.get("screenshots") or []),
        "videos_count": len(c.get("videos") or []),
        "iap_count": len(c.get("app_iaps") or []),
        "promotional_text": (c.get("promotionalText") or "")[:600],
        "short_description": (c.get("short_description") or "")[:800],
        "description": (c.get("description") or "").replace("\r", " ").replace("\n", " ")[:4000],
        "store_link": c.get("store_link"),
        "pulled_at": datetime.now().isoformat(timespec="seconds"),
    }]


def parse_iaps(payload: Any, ctx: dict) -> list[dict]:
    """Bảng giá gói trong app (top IAP cửa hàng hiển thị) — 1 dòng mỗi gói.

    `metadata` chỉ ghi `iap_count`, trong khi payload có sẵn `app_iaps[]` với giá, chu kỳ
    thuê bao và ưu đãi mở đầu (`discounts[].modeType`: FreeTrial / PayAsYouGo / PayUpFront).
    Đó là nguồn duy nhất trong kho cho giá gói của app KHÔNG thuộc nhà mình. Giữ nguyên tiền
    tệ của cửa hàng — không quy đổi ở đây.
    """
    c = (payload or {}).get("content", {}) or {}
    rows = []
    for item in c.get("app_iaps") or []:
        if not isinstance(item, dict):
            continue
        price = item.get("price") if isinstance(item.get("price"), dict) else {}
        intro = next((d for d in item.get("discounts") or [] if isinstance(d, dict)), {})
        rows.append({
            "application_id": ctx["application_id"], "store": ctx["store"], "country": ctx["country"],
            "language": ctx["language"], "iap_rank": item.get("rank"),
            "store_iap_id": item.get("fetched_iap_id"), "name": item.get("name"),
            "subscription_family": item.get("subscription_family_name"),
            "is_subscription": item.get("is_subscription"),
            "period": item.get("recurring_subscription_period"),
            "price": price.get("value", item.get("price") if not isinstance(item.get("price"), dict) else None),
            "currency": price.get("currency") or price.get("currency_code"),
            "intro_mode": intro.get("modeType"), "intro_period": intro.get("recurringSubscriptionPeriod")
            or intro.get("period"), "intro_price": (intro.get("price") or {}).get("value")
            if isinstance(intro.get("price"), dict) else intro.get("price"),
            "intro_num_periods": intro.get("numOfPeriods"),
            "first_seen_at": item.get("first_seen_at"), "last_seen_at": item.get("last_seen_at"),
            "pulled_at": datetime.now().isoformat(timespec="seconds"),
        })
    return rows


def parse_aso_score(payload: Any, ctx: dict) -> list[dict]:
    attrs = ((payload or {}).get("data") or {}).get("attributes", {}) or {}
    row = {"application_id": ctx["application_id"], "country": ctx["country"],
           "language": ctx["language"], "pulled_at": datetime.now().isoformat(timespec="seconds")}
    row.update(flatten(attrs))
    return [row]


def parse_contributions(payload: Any, ctx: dict) -> list[dict]:
    """`contributions_v2` trả TỪ ĐIỂN keyword -> {contribution, is_typo, volume}.

    Bộ đọc chung tìm "danh sách dict lớn nhất" nên với dạng này nó trả rỗng — mất trắng
    dữ liệu mà không báo lỗi. Phải bung tay thành từng dòng.
    """
    content = (payload or {}).get("content") if isinstance(payload, dict) else None
    if not isinstance(content, dict):
        return parse_auto(payload, ctx)
    rows = []
    for keyword, info in content.items():
        info = info if isinstance(info, dict) else {}
        rows.append({
            "application_id": ctx.get("application_id"),
            "country": ctx.get("country"),
            "device": ctx.get("device"),
            "keyword": keyword,
            "contribution_pct": info.get("contribution"),
            "volume": info.get("volume"),
            "is_typo": info.get("is_typo"),
        })
    rows.sort(key=lambda r: -(r["contribution_pct"] or 0))
    return rows


PARSERS: dict[str, Callable[[Any, dict], list[dict]]] = {
    "auto": parse_auto,
    "contributions": parse_contributions,
    "metadata": parse_metadata,
    "iaps": parse_iaps,
    "rankings": parse_rankings,
    "ratings": parse_ratings,
    "aso_score": parse_aso_score,
    "downloads": lambda p, c: parse_daily_estimate(p, c, "downloads", "downloads"),
    "revenues": lambda p, c: parse_daily_estimate(p, c, "revenues", "revenue_usd"),
}


# ============================================================ REGISTRY
# scope:  app | app_kw | kw | country | cat | story | ws | global
# stores: nhóm chỉ chạy cho store nào (None = cả hai)
# path:   template, thay {store} {app} {cat} {id}
# params: hàm (ctx) -> dict tham số query
def R(group: str, desc: str, path: str, scope: str, params, *,
      stores: tuple[str, ...] | None = None, parser: str = "auto", needs: tuple[str, ...] = (),
      method: str = "GET", body=None) -> dict:
    return {"group": group, "desc": desc, "path": path, "scope": scope, "params": params,
            "stores": stores, "parser": parser, "needs": needs, "method": method, "body": body}


def _dates(ctx: dict) -> dict:
    return {"start_date": ctx["start"], "end_date": ctx["end"]}


REGISTRY: dict[str, dict] = {
    # ---------------------------------------------------------------- App
    "metadata": R("App", "Metadata listing: title/subtitle/mô tả/screenshot/phiên bản/IAP",
                  "{store}/applications/{app}/metadata.json", "app",
                  lambda c: {"country": c["country"], "language": c["language"], "device": c["device"]},
                  parser="metadata"),
    "iaps": R("App", "Bảng giá gói trong app (top IAP): giá, chu kỳ, ưu đãi mở đầu/dùng thử — cùng endpoint metadata",
              "{store}/applications/{app}/metadata.json", "app",
              lambda c: {"country": c["country"], "language": c["language"], "device": c["device"]},
              parser="iaps"),
    "downloads": R("App", "Lượt tải ước tính theo ngày",
                   "{store}/applications/estimates/downloads.json", "app",
                   lambda c: {"device": c["device"], "countries": c["country"],
                              "applications": c["application_id"], **_dates(c)},
                   parser="downloads", needs=("dates",)),
    "revenues": R("App", "Doanh thu ước tính theo ngày (USD)",
                  "{store}/applications/estimates/revenues.json", "app",
                  lambda c: {"applications": c["application_id"], "countries": c["country"],
                             "device": c["device"], **_dates(c)},
                  parser="revenues", needs=("dates",)),
    "rankings": R("App", "Thứ hạng category theo ngày",
                  "{store}/applications/rankings.json", "app",
                  lambda c: {"type": c["rank_type"], "device": c["device"], "countries": c["country"],
                             "applications": c["application_id"], "include_estimates": "true", **_dates(c)},
                  parser="rankings", needs=("dates",)),
    "ratings": R("App", "Phân bố rating 1-5 sao theo ngày",
                 "{store}/applications/{app}/ratings-history.json", "app",
                 lambda c: {"device": c["device"], "country": c["country"],
                            "language": c["language"], **_dates(c)},
                 parser="ratings", needs=("dates",)),
    "power": R("App", "App Power theo ngày (sức mạnh ASO tổng hợp)",
               "{store}/applications/{app}/power.json", "app",
               lambda c: {"country": c["country"], "language": c["language"],
                          "device": c["device"], **_dates(c)}, needs=("dates",)),
    "current_power": R("App", "App Power hiện tại",
                       "ios/applications/collection/current_power.json", "app",
                       lambda c: {"applications": c["application_id"], "country": c["country"],
                                  "device": c["device"]}, stores=("ios",)),
    "experiments": R("App", "A/B test store đang/đã chạy",
                     "{store}/applications/{app}/experiments.json", "app",
                     lambda c: {"country": c["country"], "language": c["language"],
                                "device": c["device"], **_dates(c)}, needs=("dates",)),
    "icon": R("App", "Icon + lịch sử đổi icon",
              "{store}/applications/{app}/icon.json", "app",
              lambda c: {"country": c["country"], "language": c["language"]}),
    "liveops": R("App", "LiveOps / Promotional Content (Google Play)",
                 "android/applications/{app}/live-ops.json", "app",
                 lambda c: {"country": c["country"], "language": c["language"], **_dates(c)},
                 stores=("android",), needs=("dates",)),
    "metadata_changes": R("App", "Đổi metadata không do A/B test (Google Play)",
                          "android/applications/{app}/metadata/non-ab-test-changes.json", "app",
                          lambda c: {"device": c["device"], "country": c["country"],
                                     "language": c["language"], **_dates(c)},
                          stores=("android",), needs=("dates",)),
    "app_events": R("App", "In-App Events trên App Store",
                    "ios/applications/{app}/app-events.json", "app",
                    lambda c: {"country": c["country"], "language": c["language"], **_dates(c)},
                    stores=("ios",), needs=("dates",)),
    "cpps": R("App", "Custom Product Pages của app",
              "ios/applications/{app}/cpps.json", "app",
              lambda c: {"store": "itunes", "country": c["country"], "language": c["language"],
                         "device": c["device"], **_dates(c)}, stores=("ios",), needs=("dates",)),
    "cpp_keywords": R("App", "Keyword gắn với từng Custom Product Page",
                      "ios/applications/{app}/keywords/cpps.json", "app",
                      lambda c: {"store": "itunes", "country": c["country"], "language": c["language"],
                                 "device": c["device"], **_dates(c)}, stores=("ios",), needs=("dates",)),
    "similar_apps": R("App", "App tương tự theo thời gian",
                      "ios/applications/{app}/similar-apps-history.json", "app",
                      lambda c: {"country": c["country"], "language": c["language"], **_dates(c)},
                      stores=("ios",), needs=("dates",)),
    "taxonomy": R("App", "Phân loại taxonomy của app",
                  "compute/{store}/applications/{app}/taxonomy", "app",
                  lambda c: {"country": c["country"]}),
    "taxonomy_games": R("App", "Taxonomy nhánh game",
                        "compute/ios/applications/{app}/taxonomy_games", "app",
                        lambda c: {"country": c["country"]}, stores=("ios",)),
    "twin": R("App", "App song sinh ở store còn lại",
              "compute/{store}/applications/{app}/twin", "app",
              lambda c: {"country": c["country"]}),
    "aso_score": R("App", "Điểm ASO + chấm từng hạng mục",
                   "utils/aso_score", "app",
                   lambda c: {"country_code": c["country"], "application_id": c["application_id"],
                              "store": c["store_param"], "language": c["language"], "device": c["device"]},
                   parser="aso_score"),
    "icon_benchmark": R("App", "So màu icon với benchmark ngành",
                        "{store}/icon_color_benchmark.json", "app",
                        lambda c: {"country": c["country"], "category": c["category"],
                                   "device": c["device"], "store": c["store_param"],
                                   "language": c["language"], "applicationId": c["application_id"],
                                   "type": c["rank_type"]}, needs=("category",)),
    "featured_ios": R("App", "Lịch sử được Apple featured",
                      "ios/featured-contents/filter.json", "app",
                      lambda c: {"application_id": c["application_id"], "types": "apps",
                                 "countries": c["country"], **_dates(c)},
                      stores=("ios",), needs=("dates",)),
    "featured_android": R("App", "Lịch sử được Google Play featured",
                          "android/featured-contents/localized-filter.json", "app",
                          lambda c: {"section": "apps", "language": c["language"], "compact": "true",
                                     "country": c["country"], "application_id": c["application_id"],
                                     **_dates(c)}, stores=("android",), needs=("dates",)),
    "lite_metadata": R("App", "Metadata rút gọn nhiều app một lượt (Google Play)",
                       "android/lite_metadata/lite_metadata.json", "app",
                       lambda c: {"application_ids": c["application_id"], "country": c["country"],
                                  "language": c["language"]}, stores=("android",)),

    # ---------------------------------------------------------------- Keyword
    # Hai nhóm ĐẢO CHIỀU: không cần biết trước bộ keyword, hỏi thẳng "app này đang rank
    # trên những keyword nào" và "keyword nào mang install cho nó". Dò ra 14/08/2026 bằng
    # cách bắt lời gọi khi bấm tab "Top Ranked" / "Top Installs" trên trang Keywords —
    # bản đồ endpoint trước đó bỏ sót. Chạy được cho app KHÔNG theo dõi (đã kiểm).
    "kw_top": R("Keyword", "Keyword mà app ĐANG có ranking (Top Ranked) — đảo chiều, không cần bộ keyword",
                "{store}/applications/{app}/keywords/top", "app",
                lambda c: {"country": c["country"], "language": c["language"],
                           "device": c["device"]}),
    "kw_contributions": R("Keyword", "Keyword mang install cho app, theo % đóng góp (Top Installs)",
                          "{store}/applications/{app}/keywords/contributions_v2", "app",
                          lambda c: {"country": c["country"], "language": c["language"],
                                     "device": c["device"]}, parser="contributions"),
    "cat_kw_top": R("Store", "Keyword top của cả category (bộ keyword không thiên vị)",
                    "{store}/categories/{cat}/keywords/top", "market",
                    lambda c: {"country": c["country"], "language": c["language"],
                               "device": c["device"]}, needs=("category",)),
    "keywords": R("Keyword", "Volume + độ khó + thứ hạng app trên keyword (gộp 2 nguồn)",
                  "", "special", lambda c: {}),
    "kw_stats": R("Keyword", "Volume, difficulty, lượt tìm/tải theo tháng",
                  "{store}/keywords/stats_v2.json", "app_kw",
                  lambda c: {"country": c["country"], "language": c["language"],
                             "device": c["device"], "keywords": c["kw_joined"]}),
    "kw_app_rankings": R("Keyword", "Thứ hạng app trên keyword theo ngày",
                         "{store}/keywords/app-rankings.json", "app_kw",
                         lambda c: {"country": c["country"], "device": c["device"],
                                    "language": c["language"], "applications": c["application_id"],
                                    "keywords": c["kw_joined"], **_dates(c)}, needs=("dates",)),
    "kw_volume_history": R("Keyword", "Lịch sử volume keyword theo ngày",
                           "ios/keywords/volume-history", "kw",
                           lambda c: {"country": c["country"], "language": c["language"],
                                      "device": c["device"], "monthly_searches": "true",
                                      "keywords": c["kw_joined"], **_dates(c)},
                           stores=("ios",), needs=("dates",)),
    "kw_typo": R("Keyword", "Phát hiện keyword viết sai chính tả",
                 "{store}/keywords/typo_detection.json", "app_kw",
                 lambda c: {"country": c["country"], "language": c["language"],
                            "store": c["store_param"], "keywords": c["kw_joined"]}),
    "kw_similarity": R("Keyword", "Điểm liên quan giữa app và từng keyword",
                       "compute/{store}/similarity/mixed/scores.json", "app_kw",
                       lambda c: {"country": c["country"], "language": c["language"],
                                  "keywords": c["kw_joined"], "applications": c["application_id"]}),
    "kw_semantic": R("Keyword", "Keyword gần nghĩa (mở rộng bộ từ khoá)",
                     "compute/ios/similarity/semantic_keywords.json", "kw",
                     lambda c: {"country": c["country"], "language": c["language"],
                                "keywords": c["kw_joined"], "version": "2", "size": "20",
                                "return_similarities": "false"}, stores=("ios",)),
    "kw_clusters": R("Keyword", "Cụm ngữ nghĩa quanh 1 keyword",
                     "compute/ios/clusters", "kw",
                     lambda c: {"country": c["country"], "language": c["language"],
                                "keyword": c["keyword"]}, stores=("ios",)),
    "kw_cluster_keywords": R("Keyword", "Keyword trong 1 cụm",
                             "compute/ios/cluster-keywords", "kw",
                             lambda c: {"country": c["country"], "language": c["language"],
                                        "keyword": c["keyword"], "cluster": c["cluster"]},
                             stores=("ios",), needs=("cluster",)),
    "kw_extract": R("Keyword", "Tách keyword từ một đoạn text (dùng khi soạn metadata)",
                    "utils/keywords_extractor/full_extract_keywords", "country",
                    lambda c: {"text": c["text"], "language": c["language"],
                               "country_code": c["country"], "store": c["store_param"],
                               "phrase_length": "1", "should_remove_stopwords": "true"},
                    needs=("text",)),
    "followed_keywords": R("Keyword", "Keyword đang theo dõi trong workspace (mọi nhóm)",
                           "", "special", lambda c: {}),
    "keyword_categories": R("Keyword", "Nhóm keyword đã lưu",
                            "workspaces/{ws}/user/keyword_categories.json", "ws", lambda c: {}),

    # ---------------------------------------------------------------- Store & benchmark
    "top_charts": R("Store", "Top charts theo ngày (mỗi category)",
                    "{store}/categories/{cat}/top-history", "cat",
                    lambda c: {"num": c["num"], "country": c["country"], "device": c["device"],
                               "type": c["rank_type"], **_dates(c)}, needs=("dates", "category")),
    "trending_keywords": R("Store", "Keyword đang lên theo category",
                           "ios/categories/{cat}/keywords/trending", "cat",
                           lambda c: {"category": c["category"], "country": c["country"],
                                      "language": c["language"], "store": "itunes",
                                      "window_size": "20", **_dates(c)},
                           stores=("ios",), needs=("dates", "category")),
    "algo_update": R("Store", "Mốc thuật toán store thay đổi",
                     "ios/keywords/algorithm-update.json", "country",
                     lambda c: {"country": c["country"], "language": c["language"],
                                "device": c["device"], **_dates(c)}, stores=("ios",), needs=("dates",)),
    "exact_searches": R("Store", "Kết quả tìm kiếm thật trên store cho 1 cụm từ",
                        "ios/exact_searches.json", "country",
                        lambda c: {"country": c["country"], "language": c["language"],
                                   "device": c["device"], "term": c["term"]},
                        stores=("ios",), needs=("term",)),
    "ratings_benchmarks": R("Store", "Benchmark rating theo category/năm",
                            "ios/metadata-benchmarks/ratings_benchmarks.json", "cat",
                            lambda c: {"device": c["device"], "country": c["country"],
                                       "category": c["category"], "year": c["year"],
                                       "type": c["rank_type"]}, stores=("ios",), needs=("category",)),
    "category_benchmarks": R("Store", "Conversion benchmark theo ngành",
                             "accounts/{store}/v2/category-benchmarks.json", "country",
                             lambda c: {"country": c["country"], "type": c["rank_type"],
                                        "property": "global", "channels": "all", "channel": "all",
                                        **_dates(c)}, needs=("dates",)),
    "taxonomy_keywords": R("Store", "Keyword theo nhánh taxonomy",
                           "compute/taxonomy-keywords", "country",
                           lambda c: {"subclass_id": c["subclass_id"], "country": c["country"],
                                      "language": c["language"]}, needs=("subclass_id",)),
    "stories": R("Store", "Today Stories của App Store trong kỳ",
                 "ios/stories/filter.json", "country",
                 lambda c: {"countries": c["country"], **_dates(c)}, stores=("ios",), needs=("dates",)),
    "story_details": R("Store", "Chi tiết 1 Today Story",
                       "ios/stories/details.json", "story",
                       lambda c: {"country": c["country"], "story_ids": c["story_ids"]},
                       stores=("ios",), needs=("story_ids",)),
    "story_keywords": R("Store", "Keyword của 1 Today Story",
                        "ios/stories/{id}/keywords.json", "story",
                        lambda c: {"country": c["country"], **_dates(c)},
                        stores=("ios",), needs=("story_ids", "dates")),
    "story_reach": R("Store", "Reach theo keyword của Today Story",
                     "ios/stories/keywords-reach.json", "story",
                     lambda c: {"country": c["country"], "story_ids": c["story_ids"], **_dates(c)},
                     stores=("ios",), needs=("story_ids", "dates")),
    "country_languages": R("Store", "Nước + ngôn ngữ store hỗ trợ cho app",
                           "{store}/available-country-languages.json", "app",
                           lambda c: {"application_ids": c["application_id"]}),

    # ---------------------------------------------------------------- AI Visibility
    "ai_intents": R("AI Visibility", "Câu hỏi người dùng hỏi trợ lý AI liên quan tới app",
                    "app-geo/intents", "app",
                    lambda c: {f"{'ios' if c['store'] == 'ios' else 'android'}_app_ids": c["application_id"],
                               "country": c["ai_country"], "language": c["ai_country"],
                               "provider": c["provider"]}),
    "ai_performance": R("AI Visibility", "App xuất hiện thế nào trong câu trả lời AI (theo thời gian)",
                        "app-geo/performance/history", "app",
                        lambda c: {f"{'ios' if c['store'] == 'ios' else 'android'}_app_ids": c["application_id"],
                                   "country": c["ai_country"], "language": c["ai_country"],
                                   "provider": c["provider"]}),

    # ---------------------------------------------------------------- Market Intelligence
    "mi_products": R("Market Intel", "Danh mục app trong Market Intelligence",
                     "market-intelligence/v2/products", "global",
                     lambda c: {"countries": c["mi_countries"], "devices": c["mi_devices"]}),
    "mi_publishers_metrics": R("Market Intel", "Chỉ số theo nhà phát hành",
                               "market-intelligence/v2/publishers_metrics", "global",
                               lambda c: {"countries": c["mi_countries"], "devices": c["mi_devices"],
                                          **_dates(c)}, needs=("dates",)),
    "mi_metrics_over_time": R("Market Intel", "Chỉ số thị trường theo thời gian",
                              "market-intelligence/v2/metrics_over_time", "global",
                              lambda c: {"countries": c["mi_countries"], "devices": c["mi_devices"],
                                         "metric": c["mi_metric"], **_dates(c)}, needs=("dates",)),
    "mi_recent_market_metrics": R("Market Intel", "Chỉ số kỳ gần nhất cho nhóm app đã chọn",
                                  "market-intelligence/v2/recent_market_metrics", "global",
                                  lambda c: {"countries": c["mi_countries"], "devices": c["mi_devices"],
                                             "group": "country", "products": c["mi_product_ids"],
                                             **_dates(c)}, needs=("dates", "mi_product_ids")),
    "mi_recent_metrics_over_time": R("Market Intel", "Chỉ số theo thời gian cho nhóm app đã chọn",
                                     "market-intelligence/v2/recent_metrics_over_time", "global",
                                     lambda c: {"countries": c["mi_countries"], "devices": c["mi_devices"],
                                                "metric": c["mi_metric"], "products": c["mi_product_ids"]},
                                     needs=("mi_product_ids",)),
    "mi_market_share": R("Market Intel", "Thị phần theo category",
                         "market-intelligence/market-data/{store}/market-share.json", "cat",
                         lambda c: {"device": c["device"], "type": c["rank_type"], "rank_limit": "200",
                                    "categories": c["category"], "market_content_type": "downloads",
                                    **_dates(c)}, needs=("dates", "category")),
    "mi_seasonality": R("Market Intel", "Mùa vụ theo thị trường",
                        "market-intelligence/market-data/{store}/seasonality.json", "cat",
                        lambda c: {"device": c["device"], "type": c["rank_type"],
                                   "countries": c["mi_countries"], "categories": c["category"],
                                   "data_type": c["data_type"]}, needs=("category", "data_type")),
    "mi_downloads_top": R("Market Intel", "Ngưỡng lượt tải theo hạng trong category",
                          "market-intelligence/market-data/{store}/downloads-top.json", "cat",
                          lambda c: {"countries": c["mi_countries"], "categories": c["category"],
                                     "ranks": c["mi_ranks"], "device": c["device"],
                                     "type": c["rank_type"]}, needs=("category",)),
    "mi_date_range": R("Market Intel", "Khoảng ngày Market Intelligence đang phủ",
                       "market-intelligence/v2/date_range", "global", lambda c: {}),
    "mi_publisher_groups": R("Market Intel", "Nhóm nhà phát hành đã lưu",
                             "workspaces/{ws}/user/market_intelligence_publishers_groups", "ws", lambda c: {}),
    "mi_product_groups": R("Market Intel", "Nhóm app đã lưu",
                           "workspaces/{ws}/user/market_intelligence_products_groups", "ws", lambda c: {}),

    # ---------------------------------------------------------------- Workspace & tài khoản
    "followed": R("Workspace", "App đang theo dõi trong workspace",
                  "workspaces/{ws}/user/followed_apps", "ws",
                  lambda c: {"load_metadata": "true"}, parser="followed"),
    "followed_cross": R("Workspace", "App theo dõi ở mọi workspace",
                        "workspaces/{ws}/user/followed_apps/cross_workspace_followed_apps.json", "ws",
                        lambda c: {"load_metadata": "true"}),
    "tags": R("Workspace", "Tag đã gắn cho app/keyword",
              "workspaces/{ws}/user/tags", "ws", lambda c: {}),
    "tag_groups": R("Workspace", "Nhóm tag", "workspaces/{ws}/user/tag_groups", "ws", lambda c: {}),
    "custom_markets": R("Workspace", "Thị trường tự định nghĩa",
                        "workspaces/{ws}/user/custom_markets", "ws", lambda c: {}),
    "annotations": R("Workspace", "Ghi chú mốc thời gian trên biểu đồ",
                     "workspaces/{ws}/user/annotations", "app",
                     lambda c: {"application_id": c["application_id"], "country_code": c["country"],
                                "store": c["store_param"], "device": c["device"],
                                "language": c["language"],
                                "filter[start_date]": c["start"], "filter[end_date]": c["end"]},
                     needs=("dates",)),
    "saved_creatives": R("Workspace", "Creative đã lưu",
                         "workspaces/{ws}/user/saved_creatives", "ws", lambda c: {}),
    "external_accounts": R("Workspace", "Tài khoản store đã kết nối (ASC / Play Console)",
                           "workspaces/{ws}/user/external_accounts", "ws", lambda c: {}),
    "smart_insights": R("Workspace", "Smart Insights AppTweak tự sinh",
                        "user/smart_insights", "global", _dates, needs=("dates",)),
    "reports": R("Workspace", "Báo cáo đã lưu", "reports", "global", lambda c: {}),
    "dashboards": R("Workspace", "Dashboard Reporting Studio",
                    "reporting_dashboards", "global", lambda c: {}),
    "account": R("Tài khoản", "Thông tin user + gói + hạn mức",
                 "user/settings", "global", lambda c: {}),
    "subscriptions": R("Tài khoản", "Gói đang dùng + ngày hết hạn",
                       "company/subscriptions", "global", lambda c: {}),
    "usage": R("Tài khoản", "Mức dùng hiện tại (app, keyword, seat)",
               "company/usage", "global", lambda c: {}),

    # ---------------------------------------------------------------- bổ sung: app & keyword
    "app_lookup": R("App", "Tra nhanh 1 app (dùng trong app browser)",
                    "android/applications/{app}", "app",
                    lambda c: {"country": c["country"], "language": c["language"]},
                    stores=("android",)),
    "kw_volume_bulk": R("Keyword", "Volume hàng loạt (1 lượt gọi cho cả bộ keyword)",
                        "{store}/keywords/volume", "app_kw",
                        lambda c: {}, method="POST",
                        body=lambda c: {"country": c["country"], "language": c["language"],
                                        "device": c["device"], "keywords": ",".join(c["kw_list"])}),
    "aso_score_preview": R("App", "Chấm thử điểm ASO cho metadata nháp (cần --payload)",
                           "utils/aso_score/preview", "app",
                           lambda c: {}, method="POST",
                           body=lambda c: json.loads(c["payload"]), needs=("payload",)),

    # ---------------------------------------------------------------- bổ sung: AI Visibility
    "ai_intent_performance": R("AI Visibility", "Hiệu suất từng câu hỏi AI (tự lấy danh sách intent trước)",
                               "", "special", lambda c: {}),

    # ---------------------------------------------------------------- bổ sung: Market Intel
    "mi_product_details": R("Market Intel", "Chi tiết từng app trong Market Intelligence",
                            "", "special", lambda c: {}),
    "mi_publisher_details": R("Market Intel", "Chi tiết từng nhà phát hành",
                              "", "special", lambda c: {}),
    "mi_search_products": R("Market Intel", "Tra app trong Market Intelligence theo UUID",
                            "market-intelligence/v2/search/products", "global",
                            lambda c: {"products": c["mi_product_ids"]}, needs=("mi_product_ids",)),
    "mi_hq_locations": R("Market Intel", "Danh sách quốc gia trụ sở nhà phát hành",
                         "market-intelligence/v2/publishers/hq/locations", "global", lambda c: {}),

    # ---------------------------------------------------------------- bổ sung: báo cáo
    "report_details": R("Workspace", "Nội dung từng báo cáo đã lưu (chuỗi + ghi chú + ASO impact)",
                        "", "special", lambda c: {}),
    "dashboard_details": R("Workspace", "Nội dung từng dashboard + insight tự sinh",
                           "", "special", lambda c: {}),
    "smart_insight_apps": R("Workspace", "App có Smart Insights",
                            "user/smart_insight_apps", "global", lambda c: {}),
    "top_charts_config": R("Workspace", "Cấu hình top charts đã lưu",
                           "user/top_charts_configurations", "global", lambda c: {}),
    "workspace_preferences": R("Workspace", "Thiết lập của workspace",
                               "workspaces/{ws}/user/preferences", "ws", lambda c: {}),
    "tags_bulk": R("Workspace", "Chi tiết tag theo lô", "", "special", lambda c: {}),
    "generate_insights": R("Workspace", "YÊU CẦU AppTweak sinh insight mới cho dashboard "
                                        "(ghi lên hệ thống — chỉ chạy khi gọi đích danh)",
                           "", "special", lambda c: {}),

    # ---------------------------------------------------------------- bổ sung: hệ thống & gói
    "workspaces": R("Hệ thống", "Danh sách workspace", "user/workspaces", "global", lambda c: {}),
    "user_preferences": R("Hệ thống", "Thiết lập cá nhân", "user/preferences", "global", lambda c: {}),
    "feature_flags": R("Hệ thống", "Tính năng đang bật cho tài khoản",
                       "user/feature_flags", "global", lambda c: {}),
    "slack_channels": R("Hệ thống", "Kênh Slack đã nối", "user/slack_channels", "global", lambda c: {}),
    "learning_progress": R("Hệ thống", "Tiến độ khoá học AppTweak Academy",
                           "user/learnworld/progress", "global", lambda c: {}),
    "company_users": R("Hệ thống", "Người dùng trong công ty", "company/users", "global", lambda c: {}),
    "company_info": R("Hệ thống", "Thông tin công ty", "companies/{id}", "special", lambda c: {}),
    "ai_agents": R("Hệ thống", "Trợ lý AI của AppTweak đang bật", "ai_agents", "global", lambda c: {}),
    "currency_rates": R("Hệ thống", "Tỷ giá AppTweak dùng để quy đổi",
                        "utils/conversions", "global", lambda c: {"currency": c["currency"]}),
    "store_account_status": R("Hệ thống", "Trạng thái kết nối tài khoản store (ASC/Play)",
                              "", "special", lambda c: {}),
    "store_account_products": R("Hệ thống", "App trong tài khoản store đã kết nối",
                                "", "special", lambda c: {}),
    "plans": R("Hệ thống", "Bảng gói ASO", "apptweak/plans", "global", lambda c: {}),
    "plans_api": R("Hệ thống", "Bảng gói API", "apptweak/api_plans", "global", lambda c: {}),
    "plans_mi": R("Hệ thống", "Bảng gói Market Intelligence",
                  "apptweak/market_intelligence_plans", "global", lambda c: {}),
    "plans_search_ads": R("Hệ thống", "Bảng gói Search Ads",
                          "apptweak/search_ads_plans", "global", lambda c: {}),
    "plans_reviews": R("Hệ thống", "Bảng gói Reviews Management",
                       "apptweak/reviews_management_plans", "global", lambda c: {}),
    "plans_exports": R("Hệ thống", "Bảng gói Automated Exports",
                       "apptweak/automated_exports_plans", "global", lambda c: {}),
    "pricing_zones": R("Hệ thống", "Vùng giá AppTweak", "apptweak/pricing_zones", "global", lambda c: {}),
}


# ============================================================ keywords (gộp)
def pull_keywords_combined(s: Session, app: str, country: str, language: str, keywords: list[str],
                           start: str | None, end: str | None, batch: int = 3) -> list[dict]:
    store, dev = store_of(app), device_of(app)
    span = f"&start_date={start}&end_date={end}" if start and end else ""
    rows: dict[str, dict] = {kw: {"keyword": kw, "application_id": app, "country": country,
                                  "language": language, "device": dev} for kw in keywords}

    def fetch_stats(chunk: list[str]) -> dict:
        url = (f"{API}/{store}/keywords/stats_v2.json?country={country}&language={language}"
               f"&device={dev}&keywords={kw_param(chunk)}")
        return (s.get(url) or {}).get("content", {}) or {}

    for i in range(0, len(keywords), batch):
        chunk = keywords[i:i + batch]
        try:
            stats = fetch_stats(chunk)
        except AppTweakPullError:
            stats = {}
            for kw in chunk:
                try:
                    stats.update(fetch_stats([kw]))
                except AppTweakPullError as exc:
                    print(f"  [bỏ volume] {kw}: {exc}", file=sys.stderr)
        for kw, st in stats.items():
            row = rows.setdefault(kw, {"keyword": kw, "application_id": app, "country": country,
                                       "language": language, "device": dev})
            if not isinstance(st, dict):
                continue
            row["volume"] = st.get("volume")
            row["difficulty"] = st.get("difficulty")
            row["is_branded"] = st.get("is_branded")
            det = st.get("volume_details") or {}
            row["monthly_searches"] = det.get("total_monthly_searches")
            row["monthly_downloads"] = det.get("total_monthly_downloads")
            row["competitors_count"] = (st.get("difficulty_details") or {}).get("total_size")
        time.sleep(0.8)

    for i in range(0, len(keywords), batch):
        chunk = keywords[i:i + batch]
        url = (f"{API}/{store}/keywords/app-rankings.json?country={country}&device={dev}"
               f"&language={language}&applications={quote(app, safe='')}&keywords={kw_param(chunk)}{span}")
        try:
            content = (s.get(url) or {}).get("content", {}) or {}
        except AppTweakPullError as exc:
            print(f"  [bỏ rank] {chunk}: {exc}", file=sys.stderr)
            continue
        for kw, payload in content.items():
            row = rows.setdefault(kw, {"keyword": kw, "application_id": app, "country": country,
                                       "language": language, "device": dev})
            series = ((payload or {}).get("ranks") or {}).get(app) or []
            clean = [r for r in series if isinstance(r, (int, float))]
            row["rank_latest"] = clean[-1] if clean else None
            row["rank_best"] = min(clean) if clean else None
            row["rank_avg"] = round(sum(clean) / len(clean), 1) if clean else None
            row["rank_days"] = len(clean)
        time.sleep(0.8)
    return list(rows.values())


def parse_followed(payload: Any, ctx: dict) -> list[dict]:
    rows = []
    for item in (payload or {}).get("data", []):
        a = item.get("attributes", {})
        m = item.get("meta", {}) or {}
        rows.append({"followed_id": item.get("id"), "store": a.get("store"),
                     "application_id": a.get("application_id"), "country": a.get("country_code"),
                     "language": a.get("language"), "device": a.get("device"),
                     "title": m.get("title"), "developer": m.get("developer"),
                     "genres": _joined(m.get("genres")),
                     "rating": (m.get("rating") or {}).get("average"),
                     "latest_release": m.get("latest_known_release_date")})
    return rows


PARSERS["followed"] = parse_followed


# ============================================================ chạy 1 module
def build_url(spec: dict, ctx: dict) -> str:
    path = (spec["path"]
            .replace("{store}", ctx.get("store", ""))
            .replace("{app}", quote(str(ctx.get("application_id", "")), safe=""))
            .replace("{cat}", str(ctx.get("category", "")))
            .replace("{id}", str(ctx.get("story_ids", "")))
            .replace("{ws}", str(ctx.get("workspace", ""))))
    params = {k: v for k, v in spec["params"](ctx).items() if v not in (None, "")}
    qs = urlencode(params, safe="+,")
    return f"{API}/{path}" + (f"?{qs}" if qs else "")


def category_of(s: Session, app: str, country: str, language: str) -> str:
    """Category chính của app (cần cho benchmark icon/rating)."""
    url = (f"{API}/{store_of(app)}/applications/{quote(app, safe='')}/metadata.json"
           f"?country={country}&language={language}&device={device_of(app)}")
    c = (s.get(url) or {}).get("content", {}) or {}
    genres = c.get("genres") or c.get("categories") or []
    if isinstance(genres, list) and genres:
        first = genres[0]
        return str(first.get("id") if isinstance(first, dict) else first)
    return ""


def iter_contexts(module: str, spec: dict, args: argparse.Namespace,
                  apps: list[str], countries: list[str], keywords: list[str],
                  sess: Session) -> list[dict]:
    """Sinh danh sách context (mỗi context = 1 lời gọi)."""
    scope = spec["scope"]
    base = {
        "start": args.start, "end": args.end, "rank_type": args.rank_type,
        "provider": args.provider, "num": str(args.num), "year": str(args.year),
        "mi_countries": args.mi_countries or MI_COUNTRIES, "mi_devices": args.mi_devices,
        "subclass_id": args.subclass_id, "text": args.text, "cluster": args.cluster,
        "story_ids": args.story_ids, "workspace": sess.workspace_id(),
        "ai_country": args.ai_country, "mi_metric": args.mi_metric, "mi_ranks": str(args.mi_ranks),
        "data_type": args.data_type, "term": args.term, "mi_product_ids": args.mi_product_ids,
        "payload": args.payload, "currency": args.currency, "kw_list": keywords,
    }
    base.update(dict(item.split("=", 1) for item in args.extra if "=" in item))
    out: list[dict] = []

    if scope == "global":
        for store in (spec["stores"] or ("ios",)):
            ctx = dict(base, store=store, store_param="itunes" if store == "ios" else "google",
                       device="iphone" if store == "ios" else "android",
                       country=(countries[0] if countries else "us"))
            ctx["language"] = lang_of(ctx["country"], args.language)
            out.append(ctx)
        return out

    if scope == "ws":
        return [dict(base, store="ios", store_param="itunes", device="iphone",
                     country=(countries[0] if countries else "us"),
                     language=lang_of(countries[0] if countries else "us", args.language))]

    if scope in ("country", "cat", "story"):
        stores = spec["stores"] or ("ios", "android")
        for store in stores:
            for country in countries:
                cat = args.category
                # Nhóm bắt buộc có category thật (Market Intel) → tra từ app CÙNG store
                # (mã category iOS và Android khác nhau, dùng chéo là lỗi tham số).
                if not cat and "category" in spec["needs"]:
                    same_store = [a for a in apps if store_of(a) == store]
                    if same_store:
                        cat = category_of(sess, same_store[0], country, lang_of(country, args.language))
                if not cat:  # còn lại: mã "tất cả category" theo cách mỗi store đánh
                    cat = "0" if store == "ios" else "ALL"
                ctx = dict(base, store=store, store_param="itunes" if store == "ios" else "google",
                           device="iphone" if store == "ios" else "android", country=country,
                           language=lang_of(country, args.language), category=cat)
                out.append(ctx)
        return out

    if scope == "kw":
        stores = spec["stores"] or ("ios", "android")
        for store in stores:
            for country in countries:
                ctx = dict(base, store=store, store_param="itunes" if store == "ios" else "google",
                           device="iphone" if store == "ios" else "android", country=country,
                           language=lang_of(country, args.language),
                           kw_joined=kw_param(keywords), keyword=(keywords[0] if keywords else ""))
                out.append(ctx)
        return out

    # scope app / app_kw
    for app in apps:
        store = store_of(app)
        if spec["stores"] and store not in spec["stores"]:
            continue
        for country in countries:
            ctx = dict(base, application_id=app, store=store, store_param=store_param(app),
                       device=device_of(app), country=country,
                       language=lang_of(country, args.language),
                       category=args.category, kw_joined=kw_param(keywords),
                       keyword=(keywords[0] if keywords else ""))
            if "category" in spec["needs"] and not ctx["category"]:
                ctx["category"] = category_of(sess, app, country, ctx["language"])
            out.append(ctx)
    return out


def run_module(sess: Session, module: str, args: argparse.Namespace,
               apps: list[str], countries: list[str], keywords: list[str]) -> list[dict]:
    spec = REGISTRY[module]

    if module == "keywords":
        rows = []
        for app in apps:
            for country in countries:
                rows += pull_keywords_combined(sess, app, country, lang_of(country, args.language),
                                               keywords, args.start, args.end)
        return rows

    if REGISTRY[module]["scope"] == "special" and module not in ("keywords", "followed_keywords"):
        return run_special(sess, module, args, apps, countries)

    if module == "followed_keywords":
        ws = sess.workspace_id()
        cats = (sess.get(f"{API}/workspaces/{ws}/user/keyword_categories.json") or {}).get("data") or []
        rows = []
        for cat in cats:
            cid = cat.get("id")
            name = (cat.get("attributes") or {}).get("name")
            try:
                payload = sess.get(f"{API}/workspaces/{ws}/user/followed_keywords.json"
                                   f"?keyword_category_id={cid}")
            except AppTweakPullError as exc:
                print(f"  [lỗi] followed_keywords nhóm {name}: {exc}", file=sys.stderr)
                continue
            for item in payload.get("data", []):
                a = item.get("attributes", {})
                rows.append({"keyword_category_id": cid, "keyword_category": name,
                             "followed_id": item.get("id"), **flatten(a)})
            time.sleep(0.4)
        return rows

    if spec["scope"] == "special":
        return run_special(sess, module, args, apps, countries)

    parser = PARSERS.get(spec["parser"], parse_auto)
    rows: list[dict] = []
    for ctx in iter_contexts(module, spec, args, apps, countries, keywords, sess):
        url = build_url(spec, ctx)
        try:
            payload = sess.post(url, spec["body"](ctx)) if spec["method"] == "POST" else sess.get(url)
        except AppTweakPullError as exc:
            label = f"{ctx.get('application_id', '')} {ctx.get('country', '')}".strip()
            print(f"  [lỗi] {module} {label}: {exc}", file=sys.stderr)
            continue
        if args.raw_json:
            tag = f"{ctx.get('application_id', ctx.get('store', ''))}_{ctx.get('country', '')}"
            write_raw(module, tag, payload)
        try:
            rows += parser(payload, ctx)
        except Exception as exc:  # noqa: BLE001 — parser phụ nào lỗi thì rơi về bộ chung
            print(f"  [phẳng hoá lỗi, dùng bộ chung] {module}: {exc}", file=sys.stderr)
            rows += parse_auto(payload, ctx)
        time.sleep(0.5)
    return rows


def _ids_of_type(payload: Any, type_name: str, depth: int = 0) -> list[str]:
    """Nhặt mọi id có `type` khớp trong payload kiểu JSON:API."""
    found: list[str] = []
    if depth > 6 or payload is None:
        return found
    if isinstance(payload, dict):
        if str(payload.get("type", "")).rstrip("s") == type_name.rstrip("s") and payload.get("id"):
            found.append(str(payload["id"]))
        for v in payload.values():
            found += _ids_of_type(v, type_name, depth + 1)
    elif isinstance(payload, list):
        for v in payload:
            found += _ids_of_type(v, type_name, depth + 1)
    return list(dict.fromkeys(found))


def run_special(sess: Session, module: str, args: argparse.Namespace,
                apps: list[str], countries: list[str]) -> list[dict]:
    """Nhóm phải lấy danh sách ID trước rồi mới gọi được chi tiết."""
    rows: list[dict] = []
    ws = sess.workspace_id()

    def safe(url: str) -> Any:
        try:
            return sess.get(url)
        except AppTweakPullError as exc:
            print(f"  [lỗi] {module}: {exc}", file=sys.stderr)
            return None

    if module in ("store_account_status", "store_account_products"):
        suffix = "status.json" if module == "store_account_status" else "products.json"
        listing = safe(f"{API}/workspaces/{ws}/user/external_accounts") or {}
        for item in listing.get("data", []):
            a = item.get("attributes", {}) or {}
            api_id = a.get("api_account_id")
            if not api_id:
                continue
            payload = safe(f"{API}/accounts/{api_id}/{suffix}")
            if payload:
                rows += parse_auto(payload, {"external_account_id": item.get("id"),
                                             "account_type": a.get("external_account_type"),
                                             "login": a.get("login")})
            time.sleep(0.3)
        return rows

    if module == "company_info":
        data = safe(f"{API}/user/settings") or {}
        cid = (((data.get("data") or {}).get("relationships") or {})
               .get("company", {}).get("data", {}) or {}).get("id")
        if not cid:
            return []
        payload = safe(f"{API}/companies/{cid}")
        return parse_auto(payload, {"company_id": cid}) if payload else []

    if module == "ai_intent_performance":
        for app in apps:
            key = "ios_app_ids" if store_of(app) == "ios" else "android_app_ids"
            listing = safe(f"{API}/app-geo/intents?{key}={quote(app, safe='')}"
                           f"&country={args.ai_country}&language={args.ai_country}"
                           f"&provider={args.provider}") or {}
            intents = (((listing.get("content") or {}).get(app) or {}).get("intents") or [])
            for intent in intents:
                iid = intent.get("id")
                payload = safe(f"{API}/app-geo/intents/{iid}/performance?intent_id={iid}"
                               f"&country={args.ai_country}&language={args.ai_country}"
                               f"&{key}={quote(app, safe='')}&nb_top_apps=10&provider={args.provider}")
                if payload:
                    rows += parse_auto(payload, {"application_id": app, "intent_id": iid,
                                                 "intent_name": intent.get("name")})
                time.sleep(0.5)
        return rows

    if module in ("mi_product_details", "mi_publisher_details"):
        kind = "products" if module == "mi_product_details" else "publishers"
        mi_c = args.mi_countries or MI_COUNTRIES
        if kind == "products":
            listing = safe(f"{API}/market-intelligence/v2/products"
                           f"?countries={mi_c}&devices={args.mi_devices}") or {}
        else:
            # Danh sách nhà phát hành chỉ có ở endpoint chỉ số (cần khoảng ngày).
            if not (args.start and args.end):
                print("  [bỏ] mi_publisher_details cần --start/--end", file=sys.stderr)
                return rows
            listing = safe(f"{API}/market-intelligence/v2/publishers_metrics"
                           f"?countries={mi_c}&devices={args.mi_devices}"
                           f"&start_date={args.start}&end_date={args.end}") or {}
        items = listing.get("data") or listing.get(kind) or (
            listing if isinstance(listing, list) else [])
        ids = []
        for item in (items or [])[:args.detail_limit]:
            if isinstance(item, dict):
                ids.append(item.get("id") or item.get("uuid") or
                           (item.get("publisher") or {}).get("id"))
        for uid in [i for i in ids if i]:
            payload = safe(f"{API}/market-intelligence/v2/{kind}/{uid}")
            if payload:
                rows += parse_auto(payload, {"id": uid})
            time.sleep(0.4)
        return rows

    if module == "report_details":
        listing = safe(f"{API}/reports") or {}
        for item in (listing.get("data") or [])[:args.detail_limit]:
            rid = item.get("id")
            name = (item.get("attributes") or {}).get("name")
            detail = None
            for suffix, label in (("", "detail"), ("/aso_impact", "aso_impact"),
                                  ("/report_chart_notes", "chart_notes")):
                payload = safe(f"{API}/reports/{rid}{suffix}")
                if suffix == "":
                    detail = payload
                if payload:
                    rows += parse_auto(payload, {"report_id": rid, "report_name": name,
                                                 "part": label})
                time.sleep(0.3)
            # Chuỗi số liệu bên trong báo cáo (mỗi biểu đồ là 1 report_series).
            # ID dùng được nằm ở khối `included` (dạng uuid) — khối `relationships`
            # chỉ có id số nội bộ, gọi bằng nó sẽ trả 404.
            series_ids = [i.get("id") for i in ((detail or {}).get("included") or [])
                          if i.get("type") == "report_series" and i.get("id")]
            for sid in series_ids[:args.detail_limit]:
                for suffix, label in (("", "series"), ("/metadata.json", "series_metadata")):
                    payload = safe(f"{API}/reports/{rid}/report_series/{sid}{suffix}")
                    if payload:
                        rows += parse_auto(payload, {"report_id": rid, "report_name": name,
                                                     "series_id": sid, "part": label})
                    time.sleep(0.3)
        return rows

    if module == "tags_bulk":
        listing = safe(f"{API}/workspaces/{ws}/user/tags") or {}
        ids = [t.get("id") for t in (listing.get("data") or []) if t.get("id")]
        for i in range(0, len(ids), 25):
            payload = safe(f"{API}/workspaces/{ws}/user/tags/bulk?ids={','.join(ids[i:i + 25])}")
            if payload:
                rows += parse_auto(payload, {})
            time.sleep(0.3)
        return rows

    if module == "dashboard_details":
        listing = safe(f"{API}/reporting_dashboards") or {}
        for item in (listing.get("data") or [])[:args.detail_limit]:
            did = item.get("id")
            name = (item.get("attributes") or {}).get("name")
            current = None
            for suffix, label in (("", "detail"), ("/report_positions", "positions"),
                                  ("/generate/insights/current", "insights")):
                payload = safe(f"{API}/reporting_dashboards/{did}{suffix}")
                if label == "insights":
                    current = payload
                if payload:
                    rows += parse_auto(payload, {"dashboard_id": did, "dashboard_name": name,
                                                 "part": label})
                time.sleep(0.3)
            for iid in _ids_of_type(current, "insight")[:args.detail_limit]:
                payload = safe(f"{API}/reporting_dashboards/{did}/generate/insights/{iid}")
                if payload:
                    rows += parse_auto(payload, {"dashboard_id": did, "dashboard_name": name,
                                                 "insight_id": iid, "part": "insight_detail"})
                time.sleep(0.3)
        return rows

    if module == "generate_insights":
        listing = safe(f"{API}/reporting_dashboards") or {}
        for item in (listing.get("data") or [])[:args.detail_limit]:
            did = item.get("id")
            try:
                payload = sess.post(f"{API}/reporting_dashboards/{did}/generate/insights", {})
            except AppTweakPullError as exc:
                print(f"  [lỗi] generate_insights {did}: {exc}", file=sys.stderr)
                continue
            rows += parse_auto(payload, {"dashboard_id": did})
            time.sleep(1)
        return rows

    print(f"  [chưa hỗ trợ] {module}", file=sys.stderr)
    return rows


# ============================================================ CLI
def print_registry() -> None:
    groups: dict[str, list[str]] = {}
    for name, spec in REGISTRY.items():
        groups.setdefault(spec["group"], []).append(name)
    print(f"{len(REGISTRY)} nhóm data — dùng: --pull <tên>[,<tên>...] hoặc --pull all\n")
    for g in ("App", "Keyword", "Store", "AI Visibility", "Market Intel", "Workspace",
              "Tài khoản", "Hệ thống"):
        if g not in groups:
            continue
        print(f"[{g}]")
        for name in sorted(groups[g]):
            spec = REGISTRY[name]
            flags = []
            if spec["stores"]:
                flags.append("/".join(spec["stores"]))
            if "dates" in spec["needs"]:
                flags.append("cần --start/--end")
            if "category" in spec["needs"]:
                flags.append("tự tra category")
            suffix = f"  ({', '.join(flags)})" if flags else ""
            print(f"  {name:<24} {spec['desc']}{suffix}")
        print()


def run(args: argparse.Namespace) -> int:
    if args.list:
        print_registry()
        return 0

    sess = Session()
    try:
        # --- gọi thẳng 1 endpoint bất kỳ
        if args.raw:
            params = {}
            for item in args.param:
                if "=" not in item:
                    raise AppTweakPullError(f"--param phải dạng key=value, nhận: {item}")
                k, v = item.split("=", 1)
                params[k] = v
            path = args.raw.lstrip("/")
            url = f"{API}/{path}" + (f"?{urlencode(params, safe='+,')}" if params else "")
            payload = sess.get(url)
            tag = path.replace("/", "-").replace(".json", "")
            write_raw("raw", tag, payload)
            rows = parse_auto(payload, {})
            p = out_path("raw", tag, args.start, args.end)
            write_csv(p, rows)
            print(f"raw       → {display(p)}  ({len(rows)} dòng) + bản JSON gốc trong _raw/")
            return 0

        # `all` bỏ qua nhóm GHI LÊN hệ thống AppTweak — chỉ chạy khi gọi đích danh.
        WRITE_ONLY = {"generate_insights"}
        modules = ([m for m in REGISTRY if m not in WRITE_ONLY] if args.pull == "all"
                   else [m.strip() for m in args.pull.split(",") if m.strip()])
        bad = [m for m in modules if m not in REGISTRY]
        if bad:
            raise AppTweakPullError(
                f"Nhóm data không có: {', '.join(bad)}. Xem danh sách: --list")

        apps = [a.strip() for a in (args.apps or "").split(",") if a.strip()]
        countries = [c.strip().lower() for c in (args.countries or "").split(",") if c.strip()]
        keywords = [k.strip() for k in (args.keywords or "").split(",") if k.strip()]

        if args.from_registry:
            apps = list(dict.fromkeys(apps + registry_apps()))

        if args.from_followed:
            followed = parse_followed(
                sess.get(f"{API}/workspaces/{sess.workspace_id()}/user/followed_apps?load_metadata=true"), {})
            if not apps:
                apps = sorted({r["application_id"] for r in followed if r.get("application_id")})
            if not countries:
                countries = sorted({r["country"] for r in followed if r.get("country")})

        if not countries:
            countries = ["us"]

        done, skipped = 0, []
        for module in modules:
            spec = REGISTRY[module]
            if "dates" in spec["needs"] and not (args.start and args.end):
                skipped.append(f"{module} (thiếu --start/--end)")
                continue
            if spec["scope"] in ("app", "app_kw") and not apps:
                skipped.append(f"{module} (thiếu --apps)")
                continue
            if spec["scope"] in ("app_kw", "kw") and not keywords:
                skipped.append(f"{module} (thiếu --keywords)")
                continue
            if module == "keywords" and not (apps and keywords):
                skipped.append("keywords (thiếu --apps/--keywords)")
                continue
            missing = [(n, flag) for n, flag in (
                ("story_ids", "--story-ids"), ("text", "--text"), ("subclass_id", "--subclass-id"),
                ("term", "--term"), ("data_type", "--data-type"),
                ("mi_product_ids", "--mi-product-ids"), ("cluster", "--cluster"),
                ("payload", "--payload"),
            ) if n in spec["needs"] and not getattr(args, n, None)]
            if missing:
                skipped.append(f"{module} (thiếu {', '.join(f for _, f in missing)})")
                continue
            if "category" in spec["needs"] and spec["scope"] == "cat" and not (args.category or apps):
                skipped.append(f"{module} (thiếu --category hoặc --apps để tự tra)")
                continue

            rows = run_module(sess, module, args, apps, countries, keywords)
            if not rows:
                skipped.append(f"{module} (không có dòng nào)")
                continue
            tag = f"{'-'.join(apps[:2]) if apps else 'all'}_{'-'.join(countries[:3])}"
            # Bảng xếp hạng miễn phí / trả phí / grossing cùng app + nước + ngày thì trùng tên file:
            # lượt sau GHI ĐÈ lượt trước mà không báo (đo 25/09/2026: free đè grossing).
            if module == "top_charts" and getattr(args, "rank_type", None):
                tag += f"_{args.rank_type}"
            p = out_path(module, tag, args.start, args.end)
            write_csv(p, rows)
            print(f"{module:<24}→ {display(p)}  ({len(rows)} dòng)")
            done += 1

        if skipped:
            print(f"\nBỏ qua {len(skipped)} nhóm: " + "; ".join(skipped), file=sys.stderr)
        print(f"\nXong: {done} nhóm có data.")
        return 0
    finally:
        sess.close()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Kéo data AppTweak qua phiên web đã đăng nhập.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    p.add_argument("--list", action="store_true", help="Liệt kê toàn bộ nhóm data đã khai")
    p.add_argument("--pull", default="all", help="Nhóm data: all | tên,tên,... (xem --list)")
    p.add_argument("--apps", help="App ID cách nhau bằng dấu phẩy (iOS = số, Android = package)")
    p.add_argument("--from-registry", action="store_true",
                   help="Lấy định danh app của dự án đang chạy từ config/projects.json")
    p.add_argument("--from-followed", action="store_true", help="Lấy app + thị trường từ workspace")
    p.add_argument("--countries", help="Mã thị trường, vd jp,vn,id")
    p.add_argument("--language", help="Ép ngôn ngữ (mặc định suy từ country)")
    p.add_argument("--start", help="Ngày bắt đầu YYYY-MM-DD")
    p.add_argument("--end", help="Ngày kết thúc YYYY-MM-DD")
    p.add_argument("--keywords", help="Keyword cách nhau bằng dấu phẩy")
    p.add_argument("--category", help="Mã category (iOS số, Android chữ) — mặc định tự tra từ app")
    p.add_argument("--rank-type", default="free", choices=["free", "paid", "grossing"],
                   help="Loại bảng xếp hạng (mặc định free)")
    p.add_argument("--num", type=int, default=250, help="Số app lấy trong top charts")
    p.add_argument("--year", type=int, default=date.today().year - 1, help="Năm cho benchmark rating")
    p.add_argument("--provider", default="openai", help="Trợ lý AI cho nhóm AI Visibility")
    p.add_argument("--story-ids", help="ID Today Story (cho nhóm story_*)")
    p.add_argument("--text", help="Đoạn text cho kw_extract")
    p.add_argument("--cluster", help="Tên cụm cho kw_cluster_keywords")
    p.add_argument("--subclass-id", help="Mã nhánh taxonomy cho taxonomy_keywords")
    p.add_argument("--term", help="Cụm từ tìm kiếm cho exact_searches")
    p.add_argument("--ai-country", default="us", help="Thị trường cho nhóm AI Visibility (mặc định us)")
    p.add_argument("--mi-countries", help="Danh sách thị trường cho nhóm Market Intel")
    p.add_argument("--mi-devices", default="android,iphone,ipad", help="Thiết bị cho nhóm Market Intel")
    p.add_argument("--mi-metric", default="downloads", help="Chỉ số cho nhóm Market Intel (downloads/revenues)")
    p.add_argument("--mi-ranks", type=int, default=200, help="Mốc hạng cho mi_downloads_top")
    p.add_argument("--mi-product-ids", help="UUID app trong Market Intelligence (mi_recent_*)")
    p.add_argument("--data-type", help="data_type cho mi_seasonality")
    p.add_argument("--payload", help="JSON body cho nhóm gửi dữ liệu lên (aso_score_preview)")
    p.add_argument("--currency", default="USD", help="Đơn vị tiền cho currency_rates")
    p.add_argument("--detail-limit", type=int, default=10,
                   help="Số mục lấy chi tiết ở nhóm *_details (mặc định 10)")
    p.add_argument("--extra", action="append", default=[], metavar="k=v",
                   help="Thêm/ghi đè tham số cho MỌI nhóm (lặp lại được) — dùng khi AppTweak đổi tham số")
    p.add_argument("--raw", help="Gọi thẳng 1 đường dẫn API bất kỳ, vd ios/applications/123/metadata.json")
    p.add_argument("--param", action="append", default=[], metavar="k=v",
                   help="Tham số cho --raw (lặp lại được)")
    p.add_argument("--raw-json", action="store_true", default=True,
                   help="Lưu kèm JSON gốc vào _raw/ (mặc định bật)")
    p.add_argument("--no-raw-json", dest="raw_json", action="store_false",
                   help="Không lưu JSON gốc")
    return p.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except AppTweakPullError as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(1)
