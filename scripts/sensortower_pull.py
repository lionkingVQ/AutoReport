#!/usr/bin/env python3
"""Kéo data Sensor Tower (app mình + đối thủ) qua phiên web đã đăng nhập.

12 nhóm data (tất cả đều chạy được cho app ĐỐI THỦ, đã verify bằng data thật 31/07/2026):

  entities     tên app / publisher / unified id / ngày ra mắt   → st_entities_*.csv
  metrics      DL, Revenue, RPD, ARPDAU, DAU/WAU/MAU,
               time spent, session duration, session count      → st_metrics_*.csv
  retention    Retention D1..D7, D14, D30, D60, D90, D180, D365  → st_retention_*.csv
  channels     nguồn install: organic browse / search / paid     → st_channels_*.csv
  overlap      % user app mình cũng dùng app khác               → st_overlap_*.csv
  installbase  install base, penetration, open rate             → st_installbase_*.csv
  keywords     ASO keyword: rank, traffic, difficulty,
               opportunity, downloads, ai bid paid search       → st_keywords_*.csv
  creatives    creative quảng cáo đang chạy, network, ngày       → st_creatives_*.csv
  impression   ad impression share theo network/ngày            → st_impression_*.csv
  sdk          SDK đối thủ đang nhúng + ngày cài                → st_sdk_*.csv
  ranks        rank category theo ngày (+ mốc update)           → st_ranks_*.csv
  topapps      top app của 1 thị trường (để TÌM đối thủ mới)    → st_topapps_*.csv
  updates      timeline thay đổi listing (version/icon/IAP...)  → st_update_changes_*.csv + JSON

Chọn app: --apps (id trực tiếp) | --names "Migii JLPT,Takoboto" (tự tra id) |
          --from-kb (lấy danh sách đối thủ trong knowledge-base + app của mình)

Phiên đăng nhập, thử theo thứ tự:
  1. cookie đã lưu config/sensortower-session.json  → KHÔNG cần đóng Brave
  2. profile Brave đang login (mặc định tên "eUp")   → phải đóng Brave, tự lưu cookie cho lần sau
  3. phiên riêng config/.sensortower-state (scripts/sensortower_login.py)

Ví dụ:
    # tất cả những gì kéo được, cho Mazii + đối thủ trong KB, 2 thị trường
    python scripts/sensortower_pull.py --from-kb --countries JP,VN \
        --start 2026-06-01 --end 2026-06-30 --pull all

    # chỉ chỉ số + retention
    python scripts/sensortower_pull.py --apps <package>,<app_id> --countries JP \
        --start 2026-06-01 --end 2026-06-30 --pull metrics,retention

    # ASO keyword (bắt buộc có --keywords)
    python scripts/sensortower_pull.py --apps <app_id> --countries VN --start 2026-07-01 --end 2026-07-30 \
        --pull keywords --keywords "mazii,học tiếng nhật,jlpt" --os ios --device iphone

    # tìm đối thủ mới trong 1 thị trường
    python scripts/sensortower_pull.py --countries JP --start 2026-06-01 --end 2026-06-30 \
        --pull topapps --category 6017
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any
from urllib.parse import quote

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir, vertical_kb_dir  # noqa: E402
from registry import project_field  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = REPO_ROOT / "config"
SESSION_FILE = CONFIG_DIR / "sensortower-session.json"
APPS_CACHE = CONFIG_DIR / "sensortower-apps.json"
OWN_STATE = CONFIG_DIR / ".sensortower-state"
MCP_JSON = REPO_ROOT / ".mcp.json"
# Bảng đối thủ thuộc tầng DỌC NGÀNH (knowledge-base/vertical/<ngành>/), không thuộc thư mục
# sản phẩm: hai app cùng ngành soi cùng một danh sách đối thủ. Ngành lấy từ chiều
# `language` của sản phẩm — chưa khai thì báo lỗi rõ, không đoán.
KB_COMPETITORS = vertical_kb_dir("competitors.md", code=PROJECT)
OUT_ROOT = raw_dir("Market Metrics", code=PROJECT)

APP_HOST = "https://app.sensortower.com"
API = f"{APP_HOST}/api"
AUTH_PROBE = f"{APP_HOST}/users/edit"
WARMUP = f"{APP_HOST}/top-charts"

MODULES = ["entities", "metrics", "retention", "channels", "overlap", "installbase",
           "keywords", "creatives", "impression", "sdk", "ranks", "topapps", "updates"]

TS_ALL = ["units", "revenue", "rpd", "arpdau", "dau", "wau", "mau",
          "time_spent", "total_time_spent", "session_duration", "session_count", "total_session_count"]
TS_PRESETS = {
    "core": ["units", "revenue", "dau"],
    "usage": ["time_spent", "session_duration", "session_count", "total_session_count", "total_time_spent"],
    "monetization": ["revenue", "rpd", "arpdau"],
    "all": TS_ALL,
}
GRAN_ONLY = {"dau": "daily", "arpdau": "daily", "wau": "weekly", "mau": "monthly"}
RETENTION_DAYS = [1, 2, 3, 4, 5, 6, 7, 14, 30, 60, 90, 180, 365]

# 24 network ST theo dõi (creative + impression share bắt buộc truyền danh sách này)
NETWORKS = ["Admob", "Apple Search Ads", "Applovin", "BidMachine", "Chartboost", "Digital Turbine",
            "Facebook", "InMobi", "Instagram", "Line", "Meta Audience Network", "Mintegral", "Moloco",
            "Pangle", "Pinterest", "Smaato", "Snapchat", "Supersonic", "TikTok", "Twitter", "Unity",
            "Verve", "Vungle", "Youtube"]


class STError(RuntimeError):
    pass


# ================================================================ session


def find_brave(profile_name: str) -> tuple[Path, str] | None:
    local = os.environ.get("LOCALAPPDATA")
    if not local:
        return None
    root = Path(local) / "BraveSoftware" / "Brave-Browser" / "User Data"
    state = root / "Local State"
    if not state.exists():
        return None
    try:
        info = json.loads(state.read_text(encoding="utf-8")).get("profile", {}).get("info_cache", {})
    except Exception:  # noqa: BLE001
        return None
    for pdir, meta in info.items():
        if str(meta.get("name", "")).strip().lower() == profile_name.strip().lower():
            return root, pdir
    return None


def brave_exe() -> Path | None:
    for p in (Path(r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"),
              Path(r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe"),
              Path("/Applications/Brave Browser.app/Contents/MacOS/Brave Browser")):
        if p.exists():
            return p
    return None


COOKIE_KEYS = ("name", "value", "domain", "path", "expires", "httpOnly", "secure", "sameSite")


class Session:
    """Phiên Sensor Tower + CSRF token (Playwright)."""

    def __init__(self, profile_name: str = "eUp", headless: bool = True, source: str = "auto") -> None:
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        self._browser = None
        self.csrf = ""
        self.mode = ""

        if source in ("auto", "cookies") and SESSION_FILE.exists() and self._try_cookies(headless):
            return
        if source == "cookies":
            raise STError(f"Cookie trong {SESSION_FILE.name} không dùng được — chạy lại với "
                          "--session-source brave (đóng Brave trước).")

        attempts: list[tuple[str, dict]] = []
        found, exe = find_brave(profile_name), brave_exe()
        if found and exe and source in ("auto", "brave"):
            root, pdir = found
            attempts.append((f"Brave profile {profile_name!r}", {
                "user_data_dir": str(root), "executable_path": str(exe),
                "args": ["--disable-blink-features=AutomationControlled", f"--profile-directory={pdir}"]}))
        if source in ("auto", "own"):
            attempts.append(("phiên riêng config/.sensortower-state", {
                "user_data_dir": str(OWN_STATE),
                "args": ["--disable-blink-features=AutomationControlled"]}))

        last = "không có nguồn phiên nào khả dụng"
        for label, kwargs in attempts:
            try:
                ctx = self._pw.chromium.launch_persistent_context(
                    headless=headless, viewport={"width": 1440, "height": 950},
                    locale="en-US", accept_downloads=True, **kwargs)
            except Exception as exc:  # noqa: BLE001
                last = f"{label}: {str(exc)[:150]}"
                continue
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.set_default_navigation_timeout(150_000)
            try:
                page.goto(AUTH_PROBE, wait_until="domcontentloaded", timeout=150_000)
            except Exception as exc:  # noqa: BLE001
                last = f"{label}: {str(exc)[:150]}"
                ctx.close()
                continue
            if "users/sign_in" in page.url or "too-many-devices" in page.url:
                last = f"{label}: chưa đăng nhập ({page.url.rsplit('/', 1)[-1]})"
                ctx.close()
                continue
            self.ctx, self.page, self.mode = ctx, page, label
            self._load_csrf()
            self._save_cookies()
            return
        raise STError("Không mượn được phiên Sensor Tower.\n"
                      f"  Lý do gần nhất: {last}\n"
                      "  → Đóng hẳn Brave rồi chạy lại (--session-source brave), "
                      "hoặc: python scripts/sensortower_login.py --login")

    # ---------------------------------------------------------- internals

    def _try_cookies(self, headless: bool) -> bool:
        try:
            saved = json.loads(SESSION_FILE.read_text(encoding="utf-8")).get("cookies") or []
        except Exception:  # noqa: BLE001
            return False
        if not saved:
            return False
        browser = self._pw.chromium.launch(headless=headless,
                                           args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(viewport={"width": 1440, "height": 950}, locale="en-US")
        ctx.add_cookies([{k: v for k, v in c.items() if k in COOKIE_KEYS} for c in saved])
        page = ctx.new_page()
        page.set_default_navigation_timeout(150_000)
        try:
            page.goto(AUTH_PROBE, wait_until="domcontentloaded", timeout=150_000)
        except Exception:  # noqa: BLE001
            ctx.close()
            browser.close()
            return False
        if "users/sign_in" in page.url or "too-many-devices" in page.url:
            ctx.close()
            browser.close()
            return False
        self._browser = browser
        self.ctx, self.page, self.mode = ctx, page, f"cookie đã lưu ({SESSION_FILE.name})"
        self._load_csrf()
        return True

    def _save_cookies(self) -> None:
        try:
            cookies = [c for c in self.ctx.cookies() if "sensortower" in (c.get("domain") or "")]
            if cookies:
                SESSION_FILE.write_text(json.dumps(
                    {"saved_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "cookies": cookies},
                    ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

    def _load_csrf(self) -> None:
        try:
            self.page.goto(WARMUP, wait_until="domcontentloaded", timeout=150_000)
            self.csrf = self.page.eval_on_selector("meta[name=csrf-token]", "e => e.content") or ""
        except Exception:  # noqa: BLE001
            self.csrf = ""

    # ---------------------------------------------------------- requests

    def get(self, url: str) -> Any:
        r = self.page.request.get(url, timeout=180_000, headers={
            "accept": "application/json, text/plain, */*", "referer": APP_HOST + "/"})
        return self._json(r, url)

    def post(self, url: str, body: dict) -> Any:
        headers = {"content-type": "application/json", "accept": "application/json, text/plain, */*",
                   "referer": APP_HOST + "/", "x-requested-with": "XMLHttpRequest"}
        if self.csrf:
            headers["x-csrf-token"] = self.csrf
        r = self.page.request.post(url, data=json.dumps(body), headers=headers, timeout=180_000)
        return self._json(r, url)

    def facets(self, ident: str, body: dict) -> Any:
        return self.post(f"{API}/v2/apps/facets?query_identifier={ident}", body)

    @staticmethod
    def _json(resp, url: str) -> Any:
        if resp.status == 429:
            raise STError("Sensor Tower trả 429 (gọi quá nhanh) — chờ vài phút rồi chạy lại.")
        txt = resp.text()
        if "application/json" not in (resp.headers.get("content-type") or ""):
            raise STError(f"Phiên hết hạn / bị chặn khi gọi {url.split('?')[0]} (HTTP {resp.status}).")
        data = json.loads(txt)
        if isinstance(data, dict) and data.get("errors"):
            raise STError(f"{url.split('?')[0]} → {json.dumps(data['errors'], ensure_ascii=False)[:350]}")
        return data

    def close(self) -> None:
        try:
            self.ctx.close()
            if self._browser:
                self._browser.close()
        finally:
            self._pw.stop()


# ================================================================ app resolve


def is_ios(app_id: Any) -> bool:
    return isinstance(app_id, int) or str(app_id).isdigit()


def os_of(app_id: Any) -> str:
    return "ios" if is_ios(app_id) else "android"


def split_ids(raw: str) -> list[Any]:
    out: list[Any] = []
    for tok in (raw or "").split(","):
        tok = tok.strip()
        if tok:
            out.append(int(tok) if tok.isdigit() else tok)
    return out


class AppBook:
    """Sổ tay app: id ↔ tên ↔ unified_app_id, cache ra config/sensortower-apps.json."""

    def __init__(self, sess: Session) -> None:
        self.sess = sess
        self.entries: list[dict] = []
        self.cache: dict[str, dict] = {}
        if APPS_CACHE.exists():
            try:
                self.cache = json.loads(APPS_CACHE.read_text(encoding="utf-8")).get("apps", {})
            except Exception:  # noqa: BLE001
                self.cache = {}

    # ---- tra theo TÊN
    def by_name(self, name: str) -> dict | None:
        key = f"name::{name.lower()}"
        if key in self.cache:
            return self.cache[key]
        url = f"{API}/autocomplete_search?term={quote(name)}&entity_type=app&os=unified&limit=5"
        try:
            data = self.sess.get(url)
        except STError:
            return None
        for ent in (data.get("data") or {}).get("entities") or []:
            if not ent.get("is_unified") or not ent.get("app_id"):
                continue
            hit = {
                "name": ent.get("name") or ent.get("humanized_name") or "",
                "unified_app_id": ent.get("app_id"),
                "publisher": ent.get("publisher_name"),
                "release_date": (ent.get("release_date") or "")[:10],
                "ios_ids": [a.get("app_id") for a in ent.get("itunes_apps") or []],
                "android_ids": [a.get("app_id") for a in ent.get("android_apps") or []],
                "query": name,
            }
            # luôn mở rộng qua unified id để lấy ĐỦ cả iOS và Android
            ios, adr = self.expand_unified(hit["unified_app_id"])
            hit["ios_ids"] = list(dict.fromkeys([*hit["ios_ids"], *ios]))
            hit["android_ids"] = list(dict.fromkeys([*hit["android_ids"], *adr]))
            self.cache[key] = hit
            return hit
        return None

    def expand_unified(self, uai: str) -> tuple[list, list]:
        """unified_app_id → danh sách id iOS + Android của cùng app."""
        try:
            data = self.sess.get(f"{API}/unified/apps?app_id_type=unified&app_ids={quote(uai)}")
        except STError:
            return [], []
        for app in data.get("apps") or []:
            return ([a.get("app_id") for a in app.get("itunes_apps") or []],
                    [a.get("app_id") for a in app.get("android_apps") or []])
        return [], []

    # ---- 1 lần gọi: tên + unified id cho danh sách app id
    def resolve(self, app_ids: list[Any]) -> tuple[dict[str, str], dict[str, str]]:
        names: dict[str, str] = {}
        uai: dict[str, str] = {}
        if not app_ids:
            return names, uai
        ios = [int(a) for a in app_ids if is_ios(a)]
        adr = [str(a) for a in app_ids if not is_ios(a)]
        try:
            data = self.sess.post(f"{API}/unified/internal_entities", {
                "ios_app_ids": ios, "android_app_ids": adr, "load_launch_date": True})
        except STError:
            return names, uai
        wanted = {str(a) for a in app_ids}
        for entry in data.get("apps") or []:
            u = entry.get("app_id") or entry.get("id")
            nm = entry.get("name") or entry.get("humanized_name") or ""
            own = {str(entry.get("bundle_id") or "")}
            for k in ("itunes_apps", "android_apps", "apps"):
                for sub in entry.get(k) or []:
                    if isinstance(sub, dict) and sub.get("app_id") is not None:
                        own.add(str(sub["app_id"]))
            for a in wanted & own:
                names.setdefault(a, nm)
                if u:
                    uai.setdefault(a, u)
                    self.cache[f"uai::{a}"] = {"unified_app_id": u, "name": nm}
        # app nào chưa ra unified id → tra bằng tên app
        for a in wanted - set(uai):
            hit = self.by_name(names.get(a, "")) if names.get(a) else None
            if hit and hit.get("unified_app_id"):
                uai[a] = hit["unified_app_id"]
            time.sleep(0.8)
        return names, uai

    def save(self) -> None:
        try:
            APPS_CACHE.write_text(json.dumps({"updated": time.strftime("%Y-%m-%d"), "apps": self.cache},
                                             ensure_ascii=False, indent=1), encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass


def name_matches(query: str, found: str) -> bool:
    """Khớp theo biên từ để tránh trùng ngẫu nhiên (vd 'MARU' lọt vào 'DramaRush')."""
    f = (found or "").lower()
    for tok in re.split(r"[^0-9a-zA-ZÀ-￿]+", (query or "").lower()):
        if len(tok) < 2:
            continue
        if re.search(r"(?<![0-9a-z])" + re.escape(tok) + r"(?![0-9a-z])", f):
            return True
    return False


def own_app_ids() -> list[Any]:
    """App của mình: package Android của SẢN PHẨM ĐANG XÉT, lấy từ registry.

    Trước 21/08/2026 hàm này dò chuỗi `PLAY_PACKAGE_NAME` trong `.mcp.json`. Env đó đã bị bỏ
    (MCP Play nay đọc tên gói từ registry lúc chạy), nên bản cũ trả về RỖNG mà không báo gì:
    mọi bảng "app mình vs đối thủ" lặng lẽ thiếu chính app mình. Nguồn đúng là registry —
    cùng một nguồn với MCP và với mọi script khác.

    Env `PLAY_PACKAGE_NAME` vẫn được tôn trọng như bản ghi đè cho một lượt chạy lẻ.
    """
    out: list[Any] = []
    env = (os.environ.get("PLAY_PACKAGE_NAME") or "").strip()
    if env:
        out.append(env)
        return out
    try:
        out.append(project_field("play_package", PROJECT))
    except Exception as exc:  # noqa: BLE001
        print(f"[sensortower] Không lấy được package của sản phẩm {PROJECT}: {exc}", file=sys.stderr)
    return out


def kb_competitor_names() -> list[str]:
    """Đọc bảng đối thủ trong knowledge-base/vertical/competitors.md."""
    if not KB_COMPETITORS.exists():
        return []
    names: list[str] = []
    for line in KB_COMPETITORS.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or not cells[0].isdigit():
            continue
        cell = re.sub(r"\*\*|\[.*?\]|\(↗.*?\)", "", cells[1]).strip()
        alt = re.findall(r"\((.*?)\)", cell)
        main = re.sub(r"\(.*?\)", "", cell).strip()
        variants = [v for v in [main, *[x.strip() for x in alt]] if v]
        if variants:
            names.append("|".join(dict.fromkeys(variants)))
    return names


# ================================================================ output


def write_csv(path: Path, rows: list[dict], cols: list[str] | None = None) -> None:
    if not rows:
        print(f"  (không có dòng nào cho {path.name})")
        return
    if cols is None:
        cols = list(dict.fromkeys(k for r in rows for k in r))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c) for c in cols})
    print(f"  → {path.relative_to(REPO_ROOT)} ({len(rows)} dòng)")


# ================================================================ modules


def m_entities(sess, book, apps, uai, names, a) -> None:
    rows = []
    for app in apps:
        rows.append({"app_id": app, "app_name": names.get(str(app), ""), "os": os_of(app),
                     "unified_app_id": uai.get(str(app), "")})
    write_csv(a.outdir / f"st_entities_{a.stamp}.csv", rows,
              ["app_id", "app_name", "os", "unified_app_id"])


def m_metrics(sess, book, apps, uai, names, a) -> None:
    metrics = a.metrics_list
    if not metrics:
        print("  (bỏ metrics — không có metric nào hợp lệ với granularity này)")
        return
    period = {"daily": "day", "weekly": "week", "monthly": "month"}[a.granularity]
    chunks = year_slices(a.start, a.end) if a.granularity == "daily" else [(a.start, a.end)]
    for unified in ([False, True] if a.unified else [False]):
        rows = []
        endpoint = f"{API}/apps/timeseries/{'unified_apps' if unified else 'apps'}"
        for country in a.countries:
            for c_start, c_end in chunks:
                data = sess.post(endpoint, {
                    "start_date": c_start, "end_date": c_end, "date_granularity": a.granularity,
                    "time_period": period, "timeseries": ["date", *metrics],
                    "entities": {"app_ids": apps},
                    "filters": {"regions": [country], "devices": a.devices},
                    "fields": ["min_date", "max_date"], "compact": False, "unix_dates": False})
                key = "unified_apps" if unified else "apps"
                for app in data.get(key, []):
                    aid = app.get("unified_app_id") if unified else app.get("app_id")
                    for pt in app.get("timeseries", []):
                        row = {"app_id": aid, "app_name": names.get(str(aid), ""),
                               "os": "unified" if unified else os_of(aid), "country": country,
                               "granularity": a.granularity, "date": pt.get("date")}
                        row.update({m: pt.get(m) for m in metrics})
                        rows.append(row)
                time.sleep(2)
        suffix = "_unified" if unified else ""
        write_csv(a.outdir / f"st_metrics{suffix}_{a.granularity}_{a.stamp}.csv", rows,
                  ["app_id", "app_name", "os", "country", "granularity", "date", *metrics])


def m_retention(sess, book, apps, uai, names, a) -> None:
    days = a.retention_days
    from datetime import date
    if a.end[:7] == date.today().isoformat()[:7]:
        print("  (lưu ý: kỳ còn nằm trong tháng hiện tại — ST thường chưa có retention, "
              "chọn kỳ đã chốt tháng để có số)")
    facets = [{"facet": "unified_app_id", "alias": "unifiedAppId"}, {"facet": "app_id", "alias": "appId"}]
    facets += [{"facet": "est_retention", "time_period": "day", "value": str(d),
                "alias": f"retention_d{d}", "measure": "absolute"} for d in days]
    rows = []
    windows = month_slices(a.start, a.end) if a.split_months else [(a.start, a.end)]
    for country in a.countries:
        for w_start, w_end in windows:
            try:
                data = sess.facets("pull_retention", {
                    "breakdowns": [["unifiedAppId", "appId"]], "facets": facets,
                    "filters": {"start_date": w_start, "end_date": w_end, "regions": [country],
                                "app_ids": apps}})
            except STError as exc:
                print(f"  ({country} {w_start[:7]}: {str(exc)[:90]})")
                continue
            for it in data.get("data", []):
                aid = it.get("appId") or it.get("unifiedAppId")
                row = {"app_id": aid, "app_name": names.get(str(aid), ""),
                       "unified_app_id": it.get("unifiedAppId"),
                       "os": os_of(aid) if it.get("appId") else "unified", "country": country,
                       "month": w_start[:7], "start_date": w_start, "end_date": w_end}
                row.update({f"retention_d{d}": it.get(f"retention_d{d}") for d in days})
                rows.append(row)
            time.sleep(2)
    write_csv(a.outdir / f"st_retention_{a.stamp}.csv", rows,
              ["app_id", "app_name", "unified_app_id", "os", "country", "month",
               "start_date", "end_date", *[f"retention_d{d}" for d in days]])


def m_channels(sess, book, apps, uai, names, a) -> None:
    uais = sorted({v for v in uai.values() if v})
    rows = []
    for u in uais:
        for country in a.countries:
            url = (f"{API}/unified/downloads_by_sources?app_ids[]={u}&countries[]={country}"
                   f"&date_granularity={a.granularity}&start_date={a.start}&end_date={a.end}")
            data = sess.get(url)
            for item in data.get("data", []):
                for pt in item.get("breakdown", []):
                    rows.append({"unified_app_id": item.get("app_id"),
                                 "app_name": a.uai_names.get(item.get("app_id"), ""),
                                 "country": country, **pt})
            time.sleep(2)
    write_csv(a.outdir / f"st_channels_{a.granularity}_{a.stamp}.csv", rows)


def month_slices(start: str, end: str) -> list[tuple[str, str]]:
    """Chia kỳ thành từng tháng (đầu tháng → cuối tháng, cắt theo start/end)."""
    import calendar
    from datetime import date

    s, e = date.fromisoformat(start), date.fromisoformat(end)
    out: list[tuple[str, str]] = []
    y, m = s.year, s.month
    while (y, m) <= (e.year, e.month):
        first = date(y, m, 1)
        last = date(y, m, calendar.monthrange(y, m)[1])
        out.append((max(first, s).isoformat(), min(last, e).isoformat()))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def year_slices(start: str, end: str) -> list[tuple[str, str]]:
    """Chia kỳ theo năm để payload daily không quá lớn."""
    from datetime import date

    s, e = date.fromisoformat(start), date.fromisoformat(end)
    out: list[tuple[str, str]] = []
    for y in range(s.year, e.year + 1):
        a, b = date(y, 1, 1), date(y, 12, 31)
        out.append((max(a, s).isoformat(), min(b, e).isoformat()))
    return out


def month_bounds(start: str, end: str) -> tuple[str, str]:
    """App Overlap chỉ nhận kỳ tròn tháng → snap về đầu tháng / cuối tháng."""
    import calendar
    from datetime import date, timedelta

    s, e = date.fromisoformat(start), date.fromisoformat(end)
    today = date.today()
    if (e.year, e.month) == (today.year, today.month):
        # tháng hiện tại chưa chốt → lùi về hết tháng trước
        e = e.replace(day=1) - timedelta(days=1)
        if s > e:
            s = e.replace(day=1)
    return (s.replace(day=1).isoformat(),
            e.replace(day=calendar.monthrange(e.year, e.month)[1]).isoformat())


def m_overlap(sess, book, apps, uai, names, a) -> None:
    uais = sorted({v for v in uai.values() if v})
    ov_start, ov_end = month_bounds(a.start, a.end)
    if (ov_start, ov_end) != (a.start, a.end):
        print(f"  (App Overlap chỉ nhận kỳ tròn tháng → dùng {ov_start} → {ov_end})")
    rows = []
    for u in uais:
        for country in a.countries:
            url = (f"{API}/unified/app_overlap?app_id={u}&countries[]={country}"
                   f"&start_date={ov_start}&end_date={ov_end}")
            try:
                data = sess.get(url)
            except Exception as exc:  # noqa: BLE001 — app không có data usage thì bỏ, không chết cả lượt
                print(f"  [!] bỏ {a.uai_names.get(u, u)} × {country}: {str(exc)[:90]}")
                time.sleep(2)
                continue
            others = [x.get("app_id") for x in data.get("data", []) if x.get("app_id")]
            other_names = a.resolve_uai_names(others)
            for x in data.get("data", []):
                rows.append({
                    "app_unified_id": u, "app_name": a.uai_names.get(u, ""), "country": country,
                    "other_unified_id": x.get("app_id"),
                    "other_app_name": other_names.get(str(x.get("app_id")), ""),
                    "share_users_also_using": x.get("app_a_users_using_app_b_share"),
                    "share_previous_period": x.get("app_a_users_using_app_b_share_previous_period"),
                    "share_diff": x.get("app_a_users_using_app_b_share_previous_period_diff"),
                    "likelihood_multiplier": x.get("app_a_users_likelihood_multiplier"),
                    "start_date": ov_start, "end_date": ov_end})
            time.sleep(2)
    write_csv(a.outdir / f"st_overlap_{a.stamp}.csv", rows)


def m_installbase(sess, book, apps, uai, names, a) -> None:
    facets = [{"facet": "unified_app_id", "alias": "unifiedAppId"},
              {"facet": "app_id", "alias": "appId"},
              {"facet": "date", "alias": "date", "granularity": "day"},
              {"facet": "est_install_base", "time_period": "day", "measure": "absolute",
               "alias": "install_base", "aggregation": "avg_for_date"},
              {"facet": "est_install_penetration", "time_period": "day", "measure": "absolute",
               "alias": "install_penetration", "aggregation": "avg"},
              {"facet": "est_usage_penetration", "time_period": "day", "measure": "absolute",
               "alias": "usage_penetration", "aggregation": "avg"},
              {"facet": "est_open_rate", "time_period": "day", "measure": "absolute",
               "alias": "open_rate", "aggregation": "avg"},
              {"facet": "est_active_users", "time_period": "day", "measure": "absolute",
               "alias": "active_users"}]
    rows = []
    for country in a.countries:
        data = sess.facets("pull_installbase", {
            "breakdowns": [["unifiedAppId", "appId", "date"]], "facets": facets,
            "filters": {"start_date": a.start, "end_date": a.end, "regions": [country], "app_ids": apps}})
        for it in data.get("data", []):
            aid = it.get("appId") or it.get("unifiedAppId")
            rows.append({"app_id": aid, "app_name": names.get(str(aid), ""),
                         "unified_app_id": it.get("unifiedAppId"), "country": country, **{
                             k: v for k, v in it.items() if k not in ("appId", "unifiedAppId")}})
        time.sleep(2)
    write_csv(a.outdir / f"st_installbase_{a.stamp}.csv", rows)


def m_keywords(sess, book, apps, uai, names, a) -> None:
    if not a.keywords:
        print("  (bỏ keywords — cần --keywords \"kw1,kw2\")")
        return
    facets = [{"facet": "keyword", "alias": "keyword"},
              {"facet": "keyword_rank", "alias": "rank"},
              {"facet": "keyword_rank", "measure": "comparison", "alias": "rank_previous"},
              {"facet": "keyword_rank", "measure": "delta", "alias": "rank_delta"},
              {"facet": "keyword_traffic", "alias": "traffic"},
              {"facet": "keyword_difficulty_score", "alias": "difficulty"},
              {"facet": "keyword_opportunity_score", "alias": "opportunity"},
              {"facet": "est_keyword_downloads", "alias": "kw_downloads"},
              {"facet": "est_keyword_downloads_share", "alias": "kw_downloads_share"},
              {"facet": "keyword_app_count", "alias": "app_count"},
              {"facet": "keyword_top_ranking_app_ids", "alias": "top_ranking_app_ids"},
              {"facet": "keyword_paid_search_state", "alias": "paid_search_state"},
              {"facet": "keyword_top_paid_search_bidder_app_ids", "alias": "top_bidder_app_ids"},
              {"facet": "keyword_top_paid_search_bidder_sov", "alias": "top_bidder_sov"}]
    rows = []
    for app in apps:
        plat = os_of(app)
        devices = ["iphone"] if plat == "ios" else ["android"]
        for country in a.countries:
            data = sess.facets(f"pull_keywords_{app}", {
                "breakdowns": [["keyword"]], "facets": facets,
                "filters": {"app_ids": [app], "regions": [country], "devices": devices, "os": plat,
                            "start_date": a.start, "end_date": a.end,
                            "comparison_start_date": a.cmp_start, "comparison_end_date": a.cmp_end,
                            "keywords": a.keywords},
                "limit": max(len(a.keywords), 25), "offset": 0,
                "order_by": [{"rank": "asc"}, {"traffic": "desc"}]})
            for it in data.get("data", []):
                rows.append({"app_id": app, "app_name": names.get(str(app), ""), "os": plat,
                             "country": country, "start_date": a.start, "end_date": a.end, **it})
            time.sleep(2)
    write_csv(a.outdir / f"st_keywords_{a.stamp}.csv", rows)


def m_creatives(sess, book, apps, uai, names, a) -> None:
    uais = sorted({v for v in uai.values() if v})
    if not uais:
        print("  (bỏ creatives — không tra được unified app id)")
        return
    facets = [{"facet": "unified_app_id"}, {"facet": "grouped_creative_id"}, {"facet": "creative_ids"},
              {"facet": "grouped_creative_share"}, {"facet": "network"},
              {"facet": "grouped_creative_first_seen_at"}, {"facet": "grouped_creative_last_seen_at"}]
    rows = []
    for u in uais:
        data = sess.post(f"{API}/creatives/facets?query_identifier=pull_creatives", {
            "breakdowns": [["unified_app_id", "grouped_creative_id", "network"]], "facets": facets,
            "filters": {"unified_app_ids": [u], "regions": a.countries, "networks": NETWORKS,
                        "start_date": a.start, "end_date": a.end,
                        "new_creatives_only": False, "creatives_with_impressions_only": False},
            "limit": a.limit, "offset": 0, "order_by": [{"grouped_creative_share": "desc"}]})
        for it in data.get("data", []):
            rows.append({"unified_app_id": it.get("unified_app_id"),
                         "app_name": a.uai_names.get(it.get("unified_app_id"), ""),
                         "countries": ",".join(a.countries), **{
                             k: (",".join(v) if isinstance(v, list) else v)
                             for k, v in it.items() if k != "unified_app_id"}})
        time.sleep(2)
    write_csv(a.outdir / f"st_creatives_{a.stamp}.csv", rows)


def m_impression(sess, book, apps, uai, names, a) -> None:
    uais = sorted({v for v in uai.values() if v})
    if not uais:
        print("  (bỏ impression — không tra được unified app id)")
        return
    rows = []
    for country in a.countries:
        data = sess.facets("pull_impression_share", {
            "breakdowns": [["unifiedAppId", "date"]],
            "facets": [{"facet": "unified_app_id", "alias": "unifiedAppId"},
                       {"facet": "date", "granularity": "day", "alias": "date"},
                       {"facet": "impression_share", "measure": "absolute",
                        "alias": "impression_share", "relative_to": "all"}],
            "filters": {"start_date": a.start, "end_date": a.end, "regions": [country],
                        "unified_app_ids": uais, "networks": NETWORKS},
            "order_by": [{"date": "asc"}]})
        for it in data.get("data", []):
            rows.append({"unified_app_id": it.get("unifiedAppId"),
                         "app_name": a.uai_names.get(it.get("unifiedAppId"), ""),
                         "country": country, "date": it.get("date"),
                         "impression_share": it.get("impression_share")})
        time.sleep(2)
    write_csv(a.outdir / f"st_impression_{a.stamp}.csv", rows)


def m_sdk(sess, book, apps, uai, names, a) -> None:
    rows = []
    for app in apps:
        data = sess.facets(f"pull_sdk_{app}", {
            "breakdowns": [["sdk_id"]],
            "facets": [{"facet": "sdk_id"}, {"facet": "sdk_name"}, {"facet": "sdk_company_name"},
                       {"facet": "sdk_install_date"}],
            "filters": {"app_ids": [app], "sdk_install_status": "installed"}, "limit": 200})
        for it in data.get("data", []):
            rows.append({"app_id": app, "app_name": names.get(str(app), ""), "os": os_of(app), **it})
        time.sleep(2)
    write_csv(a.outdir / f"st_sdk_{a.stamp}.csv", rows)


def m_ranks(sess, book, apps, uai, names, a) -> None:
    rows = []
    for app in apps:
        plat = os_of(app)
        try:
            summary = sess.get(f"{API}/{plat}/category/app_category_ranking_summary?app_ids[]={quote(str(app))}")
        except STError as exc:
            print(f"  ({app}: {exc})")
            continue
        cats = [c for c in (summary.get("categories") or []) if str(c) not in ("all", "0")]
        charts = summary.get("chart_types") or []
        valid_countries = {str(c).upper() for c in (summary.get("countries") or [])}
        cats = cats[: a.rank_cats]
        charts = charts[: a.rank_charts]
        if not cats or not charts:
            print(f"  ({app}: ST không có category/chart nào)")
            continue
        for country in a.countries:
            if valid_countries and country not in valid_countries:
                continue
            q = "&".join([f"app_ids[]={quote(str(app))}",
                          *[f"categories[]={quote(str(c))}" for c in cats],
                          *[f"chart_type_ids[]={quote(str(ct))}" for ct in charts],
                          f"countries[]={country}", f"start_date={a.start}", f"end_date={a.end}",
                          "is_hourly=false"])
            data = sess.get(f"{API}/{plat}/category/category_history?{q}")
            for app_key, by_country in (data or {}).items():
                if not isinstance(by_country, dict):
                    continue
                for cc, by_cat in by_country.items():
                    for cat, by_chart in (by_cat or {}).items():
                        for chart, payload in (by_chart or {}).items():
                            for point in (payload or {}).get("graphData") or []:
                                if not isinstance(point, list) or len(point) < 2:
                                    continue
                                ts, rank = point[0], point[1]
                                note = point[2].get("type") if len(point) > 2 and isinstance(point[2], dict) else ""
                                rows.append({
                                    "app_id": app_key, "app_name": names.get(str(app), ""), "os": plat,
                                    "country": cc, "category": cat, "chart_type": chart,
                                    "date": time.strftime("%Y-%m-%d", time.gmtime(ts)) if isinstance(ts, (int, float)) else ts,
                                    "rank": rank, "annotation": note})
            time.sleep(2)
    write_csv(a.outdir / f"st_ranks_{a.stamp}.csv", rows)


def m_topapps(sess, book, apps, uai, names, a) -> None:
    """Top app 1 thị trường theo downloads + revenue — dùng để TÌM đối thủ mới."""
    rows = []
    for country in a.countries:
        filters: dict[str, Any] = {"start_date": a.start, "end_date": a.end, "regions": [country],
                                   "os": "unified"}
        if a.category:
            filters["categories"] = [str(a.category)]
        data = sess.facets("pull_topapps", {
            "breakdowns": [["unified_app_id"]],
            "facets": [{"facet": "unified_app_id"},
                       {"facet": "downloads", "measure": "absolute", "alias": "downloads"},
                       {"facet": "revenue", "measure": "absolute", "alias": "revenue"}],
            "filters": filters, "limit": a.limit, "offset": 0,
            "order_by": [{"downloads": "desc"}]})
        found = [it.get("unified_app_id") for it in data.get("data", []) if it.get("unified_app_id")]
        uai_names = a.resolve_uai_names(found)
        for it in data.get("data", []):
            rows.append({"country": country, "unified_app_id": it.get("unified_app_id"),
                         "app_name": uai_names.get(str(it.get("unified_app_id")), ""),
                         "downloads": it.get("downloads"), "revenue": it.get("revenue"),
                         "start_date": a.start, "end_date": a.end})
        time.sleep(2)
    write_csv(a.outdir / f"st_topapps_{a.stamp}.csv", rows)


def m_updates(sess, book, apps, uai, names, a) -> None:
    flat: list[dict] = []
    for app in apps:
        plat = os_of(app)
        for country in a.countries:
            data = sess.get(f"{API}/{plat}/app_update/get_app_update_history"
                            f"?app_id={quote(str(app))}&country={country}")
            info = data.get("app_info") or {}
            raw = a.outdir / "update_history" / f"st_update_history_{plat}_{str(app).replace('.', '_')}_{country}.json"
            raw.parent.mkdir(parents=True, exist_ok=True)
            raw.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            print(f"  → {raw.relative_to(REPO_ROOT)} ({len(data.get('update_data') or [])} ngày có thay đổi)")
            for entry in data.get("update_data") or []:
                if not isinstance(entry, list) or len(entry) != 2:
                    continue
                date, changes = entry
                day = (date or "")[:10]
                if a.start and not (a.start <= day <= a.end):
                    continue
                for field, val in (changes or {}).items():
                    if val is None:
                        continue
                    flat.append({
                        "date": day, "app_id": app, "app_name": info.get("name", ""),
                        "publisher": info.get("publisher_name", ""), "os": plat, "country": country,
                        "change_type": field,
                        "before": json.dumps(val.get("before"), ensure_ascii=False)[:1200] if isinstance(val, dict) else "",
                        "after": json.dumps(val.get("after"), ensure_ascii=False)[:1200] if isinstance(val, dict) else json.dumps(val, ensure_ascii=False)[:1200],
                        "summary": (val.get("version_summary") or "")[:800] if isinstance(val, dict) else ""})
            time.sleep(2)
    write_csv(a.outdir / f"st_update_changes_{a.stamp}.csv", flat,
              ["date", "app_id", "app_name", "publisher", "os", "country", "change_type",
               "before", "after", "summary"])


RUNNERS = {"entities": m_entities, "metrics": m_metrics, "retention": m_retention,
           "channels": m_channels, "overlap": m_overlap, "installbase": m_installbase,
           "keywords": m_keywords, "creatives": m_creatives, "impression": m_impression,
           "sdk": m_sdk, "ranks": m_ranks, "topapps": m_topapps, "updates": m_updates}
NEEDS_DATES = set(RUNNERS) - {"entities", "updates"}
NEEDS_APPS = set(RUNNERS) - {"topapps"}
NEEDS_UAI = {"channels", "overlap", "creatives", "impression"}


# ================================================================ CLI


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Kéo data Sensor Tower (app mình + đối thủ).")
    p.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    p.add_argument("--apps", default="", help="App id, phẩy: iOS = số, Android = package.")
    p.add_argument("--names", default="", help="Tên app, phẩy — tự tra ra id (vd \"Migii JLPT,Takoboto\").")
    p.add_argument("--from-kb", action="store_true",
                   help="Lấy đối thủ từ knowledge-base/vertical/competitors.md + app của mình.")
    p.add_argument("--countries", default="JP", help="Mã nước ISO-2, phẩy (JP,VN,TW,ID,US...).")
    p.add_argument("--start", help="YYYY-MM-DD")
    p.add_argument("--end", help="YYYY-MM-DD")
    p.add_argument("--granularity", default="daily", choices=["daily", "weekly", "monthly"])
    p.add_argument("--pull", default="metrics",
                   help=f"Nhóm data: all | {' | '.join(MODULES)} (phẩy để chọn nhiều).")
    p.add_argument("--metrics", default="core",
                   help=f"Cho nhóm metrics: preset ({'|'.join(TS_PRESETS)}) hoặc list {','.join(TS_ALL)}")
    p.add_argument("--retention", default="1,7,30", help="Mốc retention, phẩy (tối đa: %s)." % RETENTION_DAYS)
    p.add_argument("--keywords", default="", help="Cho nhóm keywords: danh sách keyword, phẩy.")
    p.add_argument("--category", default="", help="Cho topapps: id/slug category (vd 6017).")
    p.add_argument("--limit", type=int, default=100, help="Giới hạn dòng cho creatives/topapps (mặc định 100).")
    p.add_argument("--rank-cats", type=int, default=8,
                   help="Số category tối đa khi pull ranks (mặc định 8 = quét hết).")
    p.add_argument("--rank-charts", type=int, default=4,
                   help="Số chart type tối đa khi pull ranks (mặc định 4 = quét hết).")
    p.add_argument("--split-months", action="store_true",
                   help="Tách retention theo TỪNG THÁNG (để vẽ xu hướng thay vì 1 số cho cả kỳ).")
    p.add_argument("--unified", action="store_true", help="Thêm bảng gộp iOS+Android cho metrics.")
    p.add_argument("--devices", default="iphone,ipad,android", help="Thiết bị cho metrics.")
    p.add_argument("--profile", default="eUp", help="Tên profile Brave đã đăng nhập Sensor Tower.")
    p.add_argument("--tag", default="",
                   help="Nhãn phạm vi thêm vào tên file (mặc định n<số app>) — tránh lượt kéo ít app "
                        "ghi đè lượt kéo nhiều app cùng kỳ.")
    p.add_argument("--session-source", default="auto", choices=["auto", "cookies", "brave", "own"])
    p.add_argument("--headed", action="store_true", help="Hiện trình duyệt (debug).")
    return p.parse_args()


def expand_metrics(raw: str, granularity: str) -> list[str]:
    picked: list[str] = []
    for tok in (raw or "").split(","):
        tok = tok.strip()
        if not tok:
            continue
        picked.extend(TS_PRESETS[tok]) if tok in TS_PRESETS else picked.append(tok)
    bad = [m for m in picked if m not in TS_ALL]
    if bad:
        raise STError(f"Metric không hợp lệ: {bad}. Hợp lệ: {TS_ALL}")
    drop = [m for m in picked if m in GRAN_ONLY and GRAN_ONLY[m] != granularity]
    if drop:
        print(f"  (bỏ {drop} — chỉ hợp lệ với granularity {[GRAN_ONLY[m] for m in drop]})")
    return [m for m in dict.fromkeys(picked) if m not in drop]


def shift_period(start: str, end: str) -> tuple[str, str]:
    """Kỳ so sánh = kỳ liền trước, cùng độ dài."""
    from datetime import date, timedelta

    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    span = (e - s).days + 1
    return (s - timedelta(days=span)).isoformat(), (s - timedelta(days=1)).isoformat()


def main() -> int:
    args = parse_args()
    wanted = MODULES if args.pull.strip() == "all" else [m.strip() for m in args.pull.split(",") if m.strip()]
    bad = [m for m in wanted if m not in RUNNERS]
    if bad:
        raise STError(f"Nhóm data không có: {bad}. Hợp lệ: all | {', '.join(MODULES)}")

    args.countries = [c.strip().upper() for c in args.countries.split(",") if c.strip()]
    args.devices = [d.strip() for d in args.devices.split(",") if d.strip()]
    args.metrics_list = expand_metrics(args.metrics, args.granularity)
    args.retention_days = [int(x) for x in args.retention.split(",") if x.strip().isdigit()]
    args.keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]

    if set(wanted) & NEEDS_DATES and not (args.start and args.end):
        raise STError("Cần --start và --end cho nhóm: " + ", ".join(sorted(set(wanted) & NEEDS_DATES)))
    if args.start and args.end:
        args.cmp_start, args.cmp_end = shift_period(args.start, args.end)
    else:
        args.cmp_start = args.cmp_end = None
    args.stamp = f"{(args.start or '').replace('-', '')}_{(args.end or '').replace('-', '')}".strip("_") \
        or time.strftime("%Y%m%d")
    year = (args.start or time.strftime("%Y-%m-%d"))[:4]
    args.outdir = OUT_ROOT / year / "SensorTower"

    sess = Session(args.profile, headless=not args.headed, source=args.session_source)
    print(f"[phiên] {sess.mode}")
    book = AppBook(sess)
    try:
        # --- gom danh sách app
        apps: list[Any] = split_ids(args.apps)
        names_wanted = [n.strip() for n in args.names.split(",") if n.strip()]
        if args.from_kb:
            apps += own_app_ids()
            names_wanted += kb_competitor_names()
        resolved_names: dict[str, str] = {}
        for raw in dict.fromkeys(names_wanted):
            variants = [v.strip() for v in raw.split("|") if v.strip()]
            hit = None
            for v in variants:
                cand = book.by_name(v)
                time.sleep(1.2)
                if not cand:
                    continue
                if name_matches(v, cand["name"]):
                    hit = cand
                    break
                hit = hit or cand
            if not hit:
                print(f"  [!] không tra được app theo tên: {raw}")
                continue
            got = [x for x in (hit["ios_ids"] + hit["android_ids"]) if x]
            apps += got
            for g in got:
                resolved_names[str(g)] = hit["name"]
            ok = any(name_matches(v, hit["name"]) for v in variants)
            print(f"  [app] {variants[0]} → {hit['name']} ({len(got)} id)"
                  + ("" if ok else "   [?] TÊN LỆCH — kiểm tra lại, có thể sai app"))
        apps = list(dict.fromkeys(apps))

        if set(wanted) & NEEDS_APPS and not apps:
            raise STError("Chưa có app nào: dùng --apps, --names hoặc --from-kb.")

        names = dict(resolved_names)
        uai: dict[str, str] = {}
        if apps:
            got_names, uai = book.resolve(apps)
            names.update({k: v for k, v in got_names.items() if k not in names})
        args.uai_names = {}
        for app_id, u in uai.items():
            args.uai_names.setdefault(u, names.get(app_id, ""))

        def resolve_uai_names(uai_list: list[str]) -> dict[str, str]:
            out: dict[str, str] = {}
            todo = [u for u in dict.fromkeys(uai_list) if u]
            for i in range(0, len(todo), 40):
                chunk = todo[i:i + 40]
                try:
                    data = sess.post(f"{API}/unified/internal_entities",
                                     {"app_ids": chunk, "load_launch_date": False})
                except STError:
                    continue

                def walk(node: Any) -> None:
                    if isinstance(node, dict):
                        aid = node.get("app_id")
                        nm = node.get("name") or node.get("humanized_name")
                        if aid is not None and nm and not node.get("is_publisher"):
                            out.setdefault(str(aid), str(nm))
                        for v in node.values():
                            walk(v)
                    elif isinstance(node, list):
                        for v in node:
                            walk(v)

                walk(data)
                time.sleep(1.5)
            return out

        args.resolve_uai_names = resolve_uai_names

        tag = args.tag or (f"n{len(apps)}" if apps else "market")
        args.stamp = f"{tag}_{args.stamp}"
        if apps:
            print(f"[app] {len(apps)} app: " + "; ".join(f"{a}={names.get(str(a), '?')}" for a in apps[:8])
                  + (" …" if len(apps) > 8 else ""))

        # --- chạy từng nhóm
        for mod in wanted:
            print(f"\n[{mod}]")
            try:
                RUNNERS[mod](sess, book, apps, uai, names, args)
            except STError as exc:
                print(f"  [!] {mod} lỗi: {exc}")
    finally:
        book.save()
        sess.close()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except STError as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(1)
