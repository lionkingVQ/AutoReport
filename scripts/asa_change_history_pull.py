#!/usr/bin/env python3
"""Kéo NHẬT KÝ THAY ĐỔI của Apple Search Ads (Change History) cho mọi org đã nối chìa.

Nguồn: Apple Ads Platform API (`https://api.ads.apple.com/v1/change-history/*`) — API mới thay cho
Campaign Management API v5 (Apple tắt v5 ngày 26/01/2027). Cùng chìa `config/asa-api-credentials*.json`,
quyền `API Read Only` là đủ.

Mỗi dòng ra = MỘT thay đổi của MỘT đối tượng (campaign / ad group / từ khoá / từ khoá phủ định / ad /
creative): ai sửa (mã số người dùng + loại: giao diện hay API), lúc nào, sửa trường nào, giá trị cũ → mới.
  • SỬA (UPDATE)  : một dòng cho MỖI trường đổi, có cả giá trị cũ và mới (bid.amount, dailyBudget, status…).
  • TẠO / XOÁ     : một dòng; trạng thái + bid tại thời điểm sự kiện nằm ở `snap_status` / `snap_bid`.

GIỚI HẠN CỦA APPLE (đã đo ngày 05/11/2026): chỉ lùi tối đa 183 ngày
("eventTime start is beyond lookback window of 183 days"). Quá hạn đó KHÔNG lấy lại được qua API →
phải kéo định kỳ để dựng lịch sử dài. Lần đầu kéo 180 ngày; các lần sau chỉ kéo phần mới (sổ độ phủ
`Portfolio/Raw Data/UA/Paid Ads/ASA/asa_change_history_coverage.json`).

Gán sản phẩm: campaign → mã app Apple (`promotedObjectId`) → `asa_adam_id` trong config/projects.json.
Không gán được → `Portfolio/Raw Data/UA/Paid Ads/ASA/` (nhóm other-apps / unmapped / account-level),
KHÔNG đẩy vào sản phẩm nào theo đoán.

Ghi:
  products/<MÃ>/Raw Data/UA/Paid Ads/ASA/asa_change_history_<adAccountId>_<MÃ>_<từ>_<đến>.csv
  Portfolio/Raw Data/UA/Paid Ads/ASA/asa_change_history_<adAccountId>_<nhóm>_<từ>_<đến>.csv
File raw bất biến: mỗi lượt chạy chỉ THÊM file mới chứa các thay đổi chưa có. <từ>_<đến> = khoảng NGÀY SỰ KIỆN của các
dòng (không phải cửa sổ đã kéo); cửa sổ không có thay đổi → không file. Lượt CHƯA đối chiếu khớp vẫn ghi dòng đã có nhưng
tên file thêm hậu tố `_unreconciled` (không làm bằng chứng độ phủ).
Sổ độ phủ (khoá adAccountId) chỉ cập nhật khi lượt kéo khớp; mỗi mục mang `org_id` (adAccount.orgId của GET /v1/acls) +
`status: OK` — cổng change_history của ASA Autopilot đọc sổ này theo asa_org_id của sản phẩm.

CLI:
  python scripts/asa_change_history_pull.py --dry-run          # chỉ đếm + đối chiếu, không ghi, không gọi chi tiết
  python scripts/asa_change_history_pull.py                    # kéo phần mới (lần đầu = 180 ngày)
  python scripts/asa_change_history_pull.py --orgs 19340890    # chỉ một org (chỉ dựng chìa của org đó)
  python scripts/asa_change_history_pull.py --days 60          # ép cửa sổ (tối đa 180)
  python scripts/asa_change_history_pull.py --selftest         # tự kiểm offline (API giả, không mạng)
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import jwt
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from product import portfolio_dir, raw_dir  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

API_BASE = "https://api.ads.apple.com/v1"
TOKEN_URL = "https://appleid.apple.com/auth/oauth2/token"
TOKEN_AUDIENCE = "https://appleid.apple.com"
DEFAULT_CREDENTIALS = "config/asa-api-credentials.json"
ENTITY_TYPES = ("Campaign", "AdGroup", "Keyword", "NegativeKeyword", "Ad", "Creative", "AdAccount")
MAX_LOOKBACK_DAYS = 180          # Apple cho 183; chừa 3 ngày để không chạm biên
OVERLAP_DAYS = 2                 # lượt sau lùi 2 ngày để không sót giao dịch sát mốc
PAGE_SIZE = 1000
LEDGER_FILE = "asa_change_history_coverage.json"   # = asa_autopilot/paths.CHANGE_HISTORY_LEDGER (cổng change_history đọc)
# Lượt CHƯA đối chiếu khớp vẫn ghi các dòng đã có (thay đổi thật — máy cần biết người đã sửa gì) nhưng tên file mang
# nhãn này: ngày trong tên KHÔNG được dùng làm bằng chứng độ phủ (= asa_autopilot/facts.CH_UNRECONCILED_TAG).
UNRECONCILED_TAG = "unreconciled"
PORTFOLIO_GROUPS = ("other-apps", "unmapped", "account-level")
COLUMNS = [
    "event_ts_utc", "event_date", "ad_account_id", "product", "map_basis", "user_type", "modified_by",
    "transaction_id", "event_type", "entity_type", "entity_id", "campaign_id", "campaign_name",
    "ad_group_id", "adam_id", "entity_name", "match_type", "field", "old_value", "new_value",
    "snap_status", "snap_bid", "detail_id",
]


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------- cấu hình sản phẩm
def load_projects() -> dict:
    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    return cfg.get("projects") or {}


def build_registry(projects: dict):
    """adamId -> mã sản phẩm; chìa -> danh sách mã sản phẩm dùng chìa đó."""
    adam_to_code, by_cred = {}, collections.defaultdict(list)
    for code, p in projects.items():
        adam = str((p or {}).get("asa_adam_id") or "").strip()
        if not adam:
            continue
        adam_to_code[adam] = code
        by_cred[str(p.get("asa_credentials") or DEFAULT_CREDENTIALS)].append(code)
    return adam_to_code, by_cred


# --------------------------------------------------------------------------- khách hàng API
class Platform:
    """Gọi Apple Ads Platform API — token OAuth (client credentials) + thử lại + giữ nhịp theo RateLimit-*."""

    def __init__(self, cred_rel: str):
        path = ROOT / cred_rel
        raw = json.loads(path.read_text(encoding="utf-8"))
        miss = [k for k in ("clientId", "teamId", "keyId", "private_key_path") if not raw.get(k)]
        if miss:
            raise SystemExit(f"{cred_rel}: thiếu trường {', '.join(miss)}")
        key_path = Path(raw["private_key_path"])
        key_path = key_path if key_path.is_absolute() else ROOT / key_path
        if not key_path.exists():
            raise SystemExit(f"{cred_rel}: không thấy file khoá riêng {key_path.name}")
        self.client_id, self.team_id, self.key_id = str(raw["clientId"]), str(raw["teamId"]), str(raw["keyId"])
        self.private_key = key_path.read_text(encoding="utf-8")
        self._tok, self._exp, self._lock = "", 0.0, threading.Lock()
        self._local = threading.local()

    def _session(self) -> requests.Session:
        if not hasattr(self._local, "s"):
            self._local.s = requests.Session()
        return self._local.s

    def token(self, force: bool = False) -> str:
        with self._lock:
            if force or not self._tok or time.time() >= self._exp:
                now = int(time.time())
                secret = jwt.encode(
                    {"sub": self.client_id, "aud": TOKEN_AUDIENCE, "iss": self.team_id, "iat": now, "exp": now + 86400},
                    self.private_key, algorithm="ES256", headers={"alg": "ES256", "kid": self.key_id, "typ": "JWT"})
                r = requests.post(TOKEN_URL, data={"grant_type": "client_credentials", "client_id": self.client_id,
                                                   "client_secret": secret, "scope": "searchadsorg"},
                                  headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=60)
                if r.status_code >= 400:
                    raise SystemExit(f"Lấy token Apple Ads thất bại: HTTP {r.status_code} {r.text[:300]}")
                j = r.json()
                self._tok = j["access_token"]
                self._exp = time.time() + max(60, int(j.get("expires_in") or 3600) - 180)
            return self._tok

    def call(self, method: str, path: str, ad_account: int | str | None = None, body: dict | None = None):
        """-> (http_status, json|text). Tự thử lại 429/5xx; 401 thì xin token mới."""
        for attempt in range(7):
            headers = {"Authorization": f"Bearer {self.token()}", "Accept": "application/json"}
            if ad_account:
                headers["X-AP-Context"] = f"adAccountId={ad_account}"
            try:
                r = self._session().request(method, API_BASE + path, headers=headers, json=body, timeout=90)
            except requests.RequestException as exc:  # lỗi mạng thoáng qua
                time.sleep(2 + 3 * attempt)
                if attempt == 6:
                    return 0, str(exc)
                continue
            if r.status_code == 401:
                self.token(force=True)
                continue
            if r.status_code in (429, 500, 502, 503, 504):
                reset = float(r.headers.get("RateLimit-Reset") or 0)
                time.sleep(max(reset + 1, 5.0 * (attempt + 1)) if r.status_code == 429 else 3.0 * (attempt + 1))
                continue
            try:
                rem, reset = int(r.headers.get("RateLimit-Remaining", "999999")), float(r.headers.get("RateLimit-Reset", "1"))
                if rem < 40:                       # gần cạn hạn mức → chờ sang cửa sổ mới
                    time.sleep(reset + 0.5)
            except ValueError:
                pass
            try:
                return r.status_code, r.json()
            except ValueError:
                return r.status_code, r.text[:400]
        return 0, "hết lượt thử lại"


# --------------------------------------------------------------------------- kéo dữ liệu
def list_campaigns(api: Platform, ad_account) -> dict:
    """campaignId -> {name, adam}. Gồm cả campaign đã xoá (để gán sản phẩm cho sự kiện cũ)."""
    out = {}
    for deleted in (False, True):
        off = 0
        while True:
            body = {"pagination": {"offset": off, "pageSize": PAGE_SIZE}}
            if deleted:
                body["filters"] = [{"field": "deleted", "operator": "EQUALS", "value": True}]
            st, j = api.call("POST", "/campaigns/query", ad_account, body)
            if st != 200 or not isinstance(j, dict):
                log(f"  ⚠ không liệt kê được campaign (deleted={deleted}): HTTP {st} {str(j)[:160]}")
                break
            res = j.get("result") or []
            for c in res:
                out[str(c.get("id"))] = {"name": c.get("name") or "", "adam": str(c.get("promotedObjectId") or "")}
            if len(res) < PAGE_SIZE:
                break
            off += PAGE_SIZE
    return out


def query_summaries(api: Platform, ad_account, entity_type: str, d0: str, d1: str) -> list:
    rows, off = [], 0
    while True:
        body = {"filters": [{"field": "eventTime", "operator": "BETWEEN", "value": [d0, d1]},
                            {"field": "entityType", "operator": "IN", "value": [entity_type]}],
                "sorting": [{"field": "eventTime", "order": "ASC"}],
                "pagination": {"offset": off, "pageSize": PAGE_SIZE},
                "options": {"needTotals": "false", "metadata": "snapshot"}}
        st, j = api.call("POST", "/change-history/query", ad_account, body)
        if st != 200 or not isinstance(j, dict):
            raise SystemExit(f"change-history/query {entity_type} lỗi: HTTP {st} {str(j)[:300]}")
        res = j.get("result") or []
        rows.extend(res)
        if len(res) < PAGE_SIZE:
            return rows
        off += PAGE_SIZE


def fetch_detail(api: Platform, ad_account, detail_id: str):
    st, j = api.call("GET", f"/change-history/{detail_id}", ad_account)
    if st != 200 or not isinstance(j, dict):
        return detail_id, None, f"HTTP {st} {str(j)[:120]}"
    res = (j.get("result") or [None])[0]
    return detail_id, res, ""


def entity_id_of(entity_type: str, m: dict) -> str:
    v = m.get(entity_type)
    if v:
        return str(v)
    parts = str(m.get("detailId") or "").split(".", 2)
    return parts[1] if len(parts) == 3 else ""


def existing_keys(ad_account) -> set:
    """Khoá (transaction, loại, id đối tượng) đã có trên đĩa cho tài khoản này → không ghi trùng."""
    keys = set()
    pats = [(ROOT / "products").glob(f"*/Raw Data/UA/Paid Ads/ASA/asa_change_history_{ad_account}_*.csv"),
            portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA").glob(f"asa_change_history_{ad_account}_*.csv")]  # agnostic-ok: tên file theo tài khoản Apple Ads (một tài khoản chạy nhiều app), không theo sản phẩm; quét mọi sản phẩm để gộp sổ thay đổi
    for it in pats:
        for f in it:
            with open(f, encoding="utf-8-sig", newline="") as fh:
                for r in csv.DictReader(fh):
                    keys.add((r["transaction_id"], r["entity_type"], r["entity_id"]))
    return keys


def next_path(folder: Path, stem: str) -> Path:
    p = folder / f"{stem}.csv"
    n = 2
    while p.exists():
        p = folder / f"{stem}_v{n}.csv"
        n += 1
    return p


def process_account(api: Platform, ad_account, org_codes, adam_to_code, projects, args, ledger,
                    org_id: str = "") -> dict:
    """org_id = adAccount.orgId từ GET /v1/acls — ghi vào mục sổ để cổng change_history nối sản phẩm (asa_org_id) với
    mục này; khoá sổ là adAccountId, KHÔNG đoán = orgId. Thiếu org_id → cổng không tin mục (an toàn)."""
    today = datetime.now(timezone.utc).date()
    led = ledger.get(str(ad_account)) or {}
    if args.days:
        start = today - timedelta(days=min(args.days, MAX_LOOKBACK_DAYS))
    elif led.get("covered_to"):
        start = max(today - timedelta(days=MAX_LOOKBACK_DAYS), date.fromisoformat(led["covered_to"]) - timedelta(days=OVERLAP_DAYS))
    else:
        start = today - timedelta(days=MAX_LOOKBACK_DAYS)
    d0, d1 = start.isoformat(), (today + timedelta(days=1)).isoformat()
    log(f"\n== adAccount {ad_account} · cửa sổ {d0} → {today.isoformat()} ==")

    campaigns = list_campaigns(api, ad_account)
    log(f"  campaign đã biết: {len(campaigns)}")
    have = set() if args.dry_run else existing_keys(ad_account)

    # 1) gom mọi sự kiện (tóm tắt + snapshot)
    events, totals = [], collections.Counter()
    for et in ENTITY_TYPES:
        sums = query_summaries(api, ad_account, et, d0, d1)
        n_changes = sum(int(s.get("count") or 0) for s in sums)
        n_metas = 0
        for s in sums:
            for m in (s.get("metas") or []):
                n_metas += 1
                events.append((et, s, m))
        totals[(et, "summary_rows")] = len(sums)
        totals[(et, "entity_changes")] = n_changes
        totals[(et, "metas")] = n_metas
        log(f"  {et:16} tóm tắt {len(sums):5} · thay đổi {n_changes:6} · có snapshot {n_metas:6}"
            f"{'' if n_changes == n_metas else '  ⚠ LỆCH'}")
    meta_gap = sum(totals[(et, 'entity_changes')] - totals[(et, 'metas')] for et in ENTITY_TYPES)

    # campaign xuất hiện trong sự kiện nhưng không có trong danh sách (đã xoá từ lâu) → lấy từ snapshot
    for et, s, m in events:
        if et == "Campaign":
            cid = entity_id_of(et, m)
            meta = m.get("meta") or {}
            if cid and cid not in campaigns:
                campaigns[cid] = {"name": meta.get("name") or "", "adam": str(meta.get("promotedObjectId") or "")}

    # 2) chi tiết cho SỬA (giá trị cũ → mới)
    upd = [(et, s, m) for et, s, m in events if s.get("eventType") == "UPDATE" and m.get("detailId")]
    todo = [m["detailId"] for et, s, m in upd if (s.get("transactionId"), et, entity_id_of(et, m)) not in have]
    details, fails = {}, []
    if args.dry_run:
        log(f"  [dry-run] sẽ cần {len(todo)} lượt gọi chi tiết cho các thay đổi SỬA chưa có trên đĩa")
    elif todo:
        log(f"  kéo chi tiết {len(todo)} thay đổi SỬA …")
        done = 0
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            for did, res, err in ex.map(lambda d: fetch_detail(api, ad_account, d), todo):
                done += 1
                if res is None:
                    fails.append((did, err))
                else:
                    details[did] = res
                if done % 500 == 0:
                    log(f"    … {done}/{len(todo)}")

    # 3) dựng dòng + gán sản phẩm
    out_rows = collections.defaultdict(list)
    basis_counter, stats = collections.Counter(), collections.Counter()
    for et, s, m in events:
        meta = m.get("meta") or {}
        eid = entity_id_of(et, m)
        key = (s.get("transactionId"), et, eid)
        if key in have:
            stats["đã có trên đĩa"] += 1
            continue
        cid = str(eid if et == "Campaign" else (meta.get("campaignId") or ""))
        camp = campaigns.get(cid) or {}
        adam = camp.get("adam") or str(meta.get("promotedObjectId") or "")
        if et in ("AdAccount", "Creative"):          # creative thuộc cấp tài khoản, dùng chung nhiều campaign/app
            group, basis = "account-level", "account"
        elif adam and adam in adam_to_code:
            group, basis = adam_to_code[adam], "adam"
        elif adam:
            group, basis = "other-apps", "adam-ngoài-danh-mục"
        else:
            nm = (camp.get("name") or "").lower()
            hit = [c for c, p in projects.items() if c in org_codes and any(sub.lower() in nm for sub in (p.get("campaign_name_substrings") or []))] if nm else []
            if len(hit) == 1:
                group, basis = hit[0], "tên-campaign"
            else:
                group, basis = "unmapped", "không-rõ"
        basis_counter[(group if group in PORTFOLIO_GROUPS else "SẢN PHẨM", basis)] += 1
        ts = str(s.get("eventTime") or "")
        base = [ts, ts[:10], ad_account, "" if group in PORTFOLIO_GROUPS else group, basis, s.get("userType") or "",
                s.get("modifiedBy") or "", s.get("transactionId") or "", s.get("eventType") or "", et, eid, cid,
                camp.get("name") or (meta.get("name") if et == "Campaign" else ""), meta.get("adGroupId") or "", adam,
                meta.get("name") or meta.get("text") or "", meta.get("matchType") or ""]
        snap = [meta.get("status") or "", "" if meta.get("bidAmount") is None else meta.get("bidAmount"), m.get("detailId") or ""]
        if s.get("eventType") == "UPDATE":
            det = details.get(m.get("detailId"))
            if det is None:
                stats["SỬA (chưa gọi chi tiết — dry-run)" if args.dry_run else "SỬA thiếu chi tiết"] += 1
                continue
            changes = [c for d in (det.get("details") or []) for c in (d.get("changes") or [])]
            real = [c for c in changes if c.get("field") != "modificationTime"] or changes
            for c in real:
                out_rows[group].append(base + [c.get("field") or "", " | ".join(map(str, c.get("oldValues") or [])),
                                              " | ".join(map(str, c.get("newValues") or []))] + snap)
                stats["dòng SỬA"] += 1
        else:
            label = "(tạo mới)" if s.get("eventType") == "CREATE" else "(xoá)"
            out_rows[group].append(base + [label, "", ""] + snap)
            stats["dòng " + ("TẠO" if s.get("eventType") == "CREATE" else "XOÁ")] += 1

    # 4) đối chiếu TRƯỚC khi ghi: lượt chưa khớp vẫn ghi dòng đã có nhưng tên file mang nhãn UNRECONCILED_TAG
    status_ok = (meta_gap == 0 and not fails and stats["SỬA thiếu chi tiết"] == 0)

    # 5) ghi file
    written = []
    for group, rows in sorted(out_rows.items()):
        rows.sort(key=lambda r: (r[0], r[7], r[10]))
        dates = [r[1] for r in rows if r[1]]
        a, b = (min(dates), max(dates)) if dates else (d0, today.isoformat())
        folder = (portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA") if group in PORTFOLIO_GROUPS
                  else raw_dir("UA", "Paid Ads", "ASA", code=group))
        stem = f"asa_change_history_{ad_account}_{group}_{a}_{b}"  # agnostic-ok: {group} = mã sản phẩm hoặc nhóm Portfolio
        if not status_ok:
            stem += f"_{UNRECONCILED_TAG}"
        if args.dry_run:
            written.append((group, len(rows), f"[dry-run] {stem}.csv"))
            continue
        folder.mkdir(parents=True, exist_ok=True)
        path = next_path(folder, stem)
        with open(path, "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(COLUMNS)
            w.writerows(rows)
        written.append((group, len(rows), str(path.relative_to(ROOT)).replace("\\", "/")))

    log("  — kết quả —")
    for g, n, p in written:
        log(f"    {g:14} {n:6} dòng → {p}")
    log(f"  gán sản phẩm: {dict((f'{g}/{b}', n) for (g, b), n in sorted(basis_counter.items()))}")
    log(f"  thống kê: {dict(stats)}")
    if fails:
        log(f"  ⚠ {len(fails)} lượt gọi chi tiết thất bại, ví dụ: {fails[:3]}")

    # Độ phủ LIỀN MẠCH: cửa sổ lượt này bắt đầu SAU covered_to cũ + 1 ngày (vd `--days 2` sau nhiều ngày không kéo) thì
    # các ngày giữa hai mốc CHƯA kéo — covered_from bắt đầu lại từ đầu cửa sổ này (không nối qua lỗ). Cổng change_history
    # của ASA Autopilot đòi covered_from phủ trọn cửa sổ đóng băng vì người sửa, nên lỗ còn trong cửa sổ đó ⇒ cổng trượt
    # (chỉ phanh/giảm) tới khi kéo lại đủ sâu (`--days N` phủ qua lỗ) hoặc lỗ trôi ra ngoài cửa sổ.
    cf_new, hole = d0, None
    try:
        old_ct = date.fromisoformat(str(led.get("covered_to"))) if led.get("covered_to") else None
        old_cf = date.fromisoformat(str(led.get("covered_from"))) if led.get("covered_from") else None
    except ValueError:
        old_ct = old_cf = None
    if old_ct is not None and old_cf is not None and old_cf <= old_ct:
        if start <= old_ct + timedelta(days=1):
            cf_new = min(d0, old_cf.isoformat())
        else:
            hole = (old_ct + timedelta(days=1), start - timedelta(days=1))
    if not args.dry_run and status_ok:
        if hole is not None:
            log(f"  ⚠ LỖ độ phủ {hole[0]} → {hole[1]} (covered_to cũ {old_ct}, cửa sổ lượt này từ {d0}): sổ ghi "
                f"covered_from = {d0}, không nối qua lỗ — kéo lại `--days {(today - hole[0]).days}` để lấp.")
        ledger[str(ad_account)] = {
            # status chỉ có thể là "OK": mục chỉ được ghi khi lượt kéo đối chiếu khớp
            "org_id": str(org_id or ""), "status": "OK",
            "covered_from": cf_new, "covered_to": today.isoformat(),
            "last_run": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "entity_changes_in_window": {et: totals[(et, "entity_changes")] for et in ENTITY_TYPES},
            "rows_written": {g: n for g, n, _ in written},
            "note": "Apple chỉ cho lùi tối đa 183 ngày — kéo định kỳ để giữ lịch sử.",
        }
    elif not args.dry_run:
        log("  ⚠ KHÔNG cập nhật sổ độ phủ vì đối chiếu chưa khớp (lượt sau sẽ kéo lại cửa sổ này); file đã ghi mang "
            f"nhãn _{UNRECONCILED_TAG} — không dùng làm bằng chứng độ phủ.")
    return {"ad_account": str(ad_account), "ok": status_ok, "written": written, "meta_gap": meta_gap, "fails": len(fails)}


def select_credentials(by_cred: dict, projects: dict, want: set) -> tuple[dict, bool]:
    """-> ({chìa: [mã]}, strict). Có --orgs: chỉ dựng chìa của sản phẩm có asa_org_id nằm trong danh sách — chìa không
    liên quan (thiếu file, hết hạn) không được làm hỏng lượt kéo. Mã trong --orgs không khớp asa_org_id nào (vd
    adAccountId) → dò mọi chìa nhưng chìa hỏng chỉ cảnh báo (strict=False). Không --orgs → mọi chìa, chìa hỏng = lỗi."""
    if not want:
        return dict(by_cred), True
    picked = {cred: codes for cred, codes in by_cred.items()
              if any(str((projects.get(c) or {}).get("asa_org_id") or "").strip() in want for c in codes)}
    return (picked, True) if picked else (dict(by_cred), False)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Kéo nhật ký thay đổi Apple Search Ads (Change History).")
    ap.add_argument("--orgs", default="", help="lọc theo mã org/ad account, cách nhau bằng dấu phẩy (mặc định: mọi org đã nối chìa)")
    ap.add_argument("--days", type=int, default=0, help="ép cửa sổ N ngày gần nhất (tối đa 180); mặc định: kéo phần mới")
    ap.add_argument("--workers", type=int, default=6, help="số luồng gọi chi tiết (mặc định 6)")
    ap.add_argument("--dry-run", action="store_true", help="chỉ đếm + đối chiếu, không ghi file, không gọi chi tiết")
    ap.add_argument("--selftest", action="store_true", help="tự kiểm offline (API giả, thư mục tạm — không mạng, không chạm dữ liệu thật)")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()

    projects = load_projects()
    adam_to_code, by_cred = build_registry(projects)
    ledger_path = portfolio_dir("Raw Data", "UA", "Paid Ads", "ASA") / LEDGER_FILE
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.exists() else {}
    want = {x.strip() for x in args.orgs.split(",") if x.strip()}
    creds, strict = select_credentials(by_cred, projects, want)

    results, seen = [], set()
    for cred_rel, codes in sorted(creds.items()):
        try:
            api = Platform(cred_rel)
            st, j = api.call("GET", "/acls")
        except (Exception, SystemExit) as e:  # noqa: BLE001 — thiếu file chìa / khoá riêng / token: không làm sập lượt
            st, j = 0, f"{type(e).__name__}: {e}"
        if st != 200 or not isinstance(j, dict):
            log(f"⚠ {cred_rel}: không đọc được danh sách tài khoản ({'HTTP ' + str(st) if st else 'lỗi chìa/mạng'} {str(j)[:200]})"
                + ("" if strict else " — bỏ qua chìa này (không thuộc org được yêu cầu theo danh mục)"))
            if strict:
                results.append({"ad_account": cred_rel, "ok": False, "written": [], "meta_gap": 0, "fails": 0})
            continue
        for acl in (j.get("result") or {}).get("acls") or []:
            acct = (acl.get("adAccount") or {}).get("id")
            acct_org = str((acl.get("adAccount") or {}).get("orgId") or "")
            if want and str(acct) not in want and acct_org not in want:
                continue
            seen |= {str(acct), acct_org}
            log(f"\n[{cred_rel}] tài khoản {acct} · {(acl.get('adAccount') or {}).get('name')} · quyền {acl.get('roles')} · sản phẩm dùng chìa: {', '.join(sorted(codes))}")
            results.append(process_account(api, acct, set(codes), adam_to_code, projects, args, ledger, org_id=acct_org))
    for miss in sorted(want - seen):
        log(f"⚠ không thấy tài khoản/org {miss} trong danh sách tài khoản của các chìa đã dò")
        results.append({"ad_account": miss, "ok": False, "written": [], "meta_gap": 0, "fails": 0})

    if not args.dry_run:
        ledger_path.parent.mkdir(parents=True, exist_ok=True)
        ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
    bad = [r for r in results if not r["ok"]]
    log(f"\n== TỔNG: {len(results)} tài khoản · {'TẤT CẢ KHỚP' if not bad else str(len(bad)) + ' CHƯA KHỚP — xem cảnh báo ở trên'} ==")
    return 0 if not bad else 1


# --------------------------------------------------------------------------- tự kiểm offline
class _FakeApi:
    """API Apple Ads giả cho selftest: tóm tắt change history theo loại đối tượng, chi tiết theo detailId (thiếu → 500)."""

    def __init__(self, summaries: dict | None = None, details: dict | None = None, campaigns: list | None = None,
                 acls: list | None = None):
        self.summaries, self.details = summaries or {}, details or {}
        self.campaigns, self.acls = campaigns or [], acls or []

    def call(self, method: str, path: str, ad_account=None, body: dict | None = None):
        if path == "/acls":
            return 200, {"result": {"acls": self.acls}}
        if path == "/campaigns/query":
            return 200, {"result": [] if (body or {}).get("filters") else self.campaigns}
        if path == "/change-history/query":
            return 200, {"result": self.summaries.get(body["filters"][1]["value"][0], [])}
        if path.startswith("/change-history/"):
            d = self.details.get(path.rsplit("/", 1)[1])
            return (200, {"result": [d]}) if d is not None else (500, "lỗi giả")
        return 404, "không có trong API giả"


def selftest_checks() -> tuple[int, int, list[str]]:
    """(đạt, tổng, lỗi) — API giả + thư mục tạm; các biến toàn cục của module được trả lại nguyên trạng."""
    import copy
    import shutil
    import tempfile
    from types import SimpleNamespace

    g = globals()
    saved = {k: g[k] for k in ("ROOT", "portfolio_dir", "raw_dir", "Platform", "load_projects", "log")}
    tmp = Path(tempfile.mkdtemp(prefix="asa_ch_pull_selftest_"))
    res: list = [0, 0, []]

    def check(label: str, cond, detail: str = "") -> None:
        res[1] += 1
        if cond:
            res[0] += 1
        else:
            res[2].append(label + (f" — {detail}" if detail else ""))

    org, adam, today = "900001", "900000001", datetime.now(timezone.utc).date().isoformat()
    projects = {"ZZ": {"asa_adam_id": adam, "asa_org_id": org, "asa_credentials": "config/zz.json"},
                "QQ": {"asa_adam_id": "900000009", "asa_org_id": "900009", "asa_credentials": "config/missing.json"}}
    adam_to_code, by_cred = build_registry(projects)
    args = SimpleNamespace(days=0, dry_run=False, workers=2)
    camp = [{"id": 1001, "name": "ZZ camp", "promotedObjectId": int(adam)}]

    def create(tx: str, day: str) -> dict:
        return {"count": 1, "eventType": "CREATE", "eventTime": f"{day}T01:02:03.000", "transactionId": tx,
                "userType": "UI", "modifiedBy": "1",
                "metas": [{"Campaign": 1001, "meta": {"name": "ZZ camp", "promotedObjectId": int(adam)},
                           "detailId": f"Campaign.1001.{tx}"}]}

    def asa_files() -> list[Path]:
        return sorted((tmp / "products" / "ZZ" / "Raw Data" / "UA" / "Paid Ads" / "ASA").glob("*.csv"))

    try:
        g["ROOT"] = tmp
        g["portfolio_dir"] = lambda kind="", *parts, ensure=False: tmp.joinpath("Portfolio", kind, *parts)
        g["raw_dir"] = lambda *parts, code=None, ensure=False: tmp.joinpath("products", str(code), "Raw Data", *parts)
        g["log"] = lambda msg: None

        # (a) cửa sổ không có thay đổi nào: khớp, không file, sổ ghi org_id + status OK
        ledger: dict = {}
        r = process_account(_FakeApi(campaigns=camp), org, {"ZZ"}, adam_to_code, projects, args, ledger, org_id=org)
        e = ledger.get(org) or {}
        check("0 thay đổi → khớp, không ghi file", r["ok"] and r["written"] == [] and not asa_files(), str(r))
        check("0 thay đổi → sổ có org_id + status OK + covered_to hôm nay",
              e.get("org_id") == org and e.get("status") == "OK" and e.get("covered_to") == today
              and e.get("rows_written") == {}, str(e))

        # (b) lệch snapshot (meta gap) → không khớp, sổ giữ nguyên
        before = copy.deepcopy(ledger)
        gap = {"Keyword": [{"count": 1, "eventType": "UPDATE", "eventTime": f"{today}T00:00:00.000", "metas": []}]}
        r = process_account(_FakeApi(gap, campaigns=camp), org, {"ZZ"}, adam_to_code, projects, args, ledger, org_id=org)
        check("meta gap → không khớp, sổ giữ nguyên", not r["ok"] and r["meta_gap"] == 1 and ledger == before)

        # (c) lượt khớp có 1 thay đổi → file theo ngày sự kiện, KHÔNG nhãn
        r = process_account(_FakeApi({"Campaign": [create("tx1", "2026-06-15")]}, campaigns=camp), org, {"ZZ"},
                            adam_to_code, projects, args, ledger, org_id=org)
        names = [p.name for p in asa_files()]
        check("lượt khớp → file asa_change_history_<tài khoản>_<MÃ>_<từ>_<đến>.csv không nhãn",
              r["ok"] and names == [f"asa_change_history_{org}_ZZ_2026-06-15_2026-06-15.csv"], str(names))

        # (d) chi tiết SỬA lỗi → không khớp: dòng đã có vẫn ghi nhưng file mang nhãn, sổ giữ nguyên
        before = copy.deepcopy(ledger)
        upd = {"count": 1, "eventType": "UPDATE", "eventTime": "2026-06-17T00:00:00.000", "transactionId": "tx3",
               "metas": [{"Keyword": 5, "meta": {"campaignId": 1001}, "detailId": "Keyword.5.tx3"}]}
        r = process_account(_FakeApi({"Campaign": [create("tx1", "2026-06-15"), create("tx2", "2026-06-16")],
                                      "Keyword": [upd]}, campaigns=camp), org, {"ZZ"}, adam_to_code, projects, args,
                            ledger, org_id=org)
        tagged = [p for p in asa_files() if p.stem.endswith(f"_{UNRECONCILED_TAG}")]
        rows: list = []
        if len(tagged) == 1:
            with tagged[0].open(encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh))
        check("chi tiết lỗi → không khớp, sổ giữ nguyên", not r["ok"] and r["fails"] == 1 and ledger == before, str(r))
        check("lượt chưa khớp → file mang nhãn _unreconciled, chỉ dòng mới (không ghi trùng tx1)",
              len(tagged) == 1 and [x["transaction_id"] for x in rows] == ["tx2"], str([p.name for p in asa_files()]))

        # (d2) độ phủ LIỀN MẠCH: lượt `--days 2` sau 30 ngày không kéo → covered_from bắt đầu lại ở đầu cửa sổ (không nối
        #      qua lỗ); lượt hằng ngày nối tiếp giữ covered_from; lượt `--days N` phủ qua lỗ nối lại được
        d = datetime.now(timezone.utc).date()

        def entry(cf: int, ct: int) -> dict:
            return {"org_id": org, "status": "OK", "covered_from": (d - timedelta(days=cf)).isoformat(),
                    "covered_to": (d - timedelta(days=ct)).isoformat(),
                    "last_run": f"{(d - timedelta(days=ct)).isoformat()}T05:00:00+00:00"}
        api0 = _FakeApi(campaigns=camp)
        led_gap = {org: entry(180, 30)}
        r = process_account(api0, org, {"ZZ"}, adam_to_code, projects, SimpleNamespace(days=2, dry_run=False, workers=2),
                            led_gap, org_id=org)
        e = led_gap.get(org) or {}
        check("lỗ: covered_to cũ 30 ngày trước + `--days 2` → covered_from bắt đầu lại từ đầu cửa sổ (không nối qua lỗ)",
              r["ok"] and e.get("covered_from") == (d - timedelta(days=2)).isoformat()
              and e.get("covered_to") == today and e.get("status") == "OK", str(e))
        r = process_account(api0, org, {"ZZ"}, adam_to_code, projects, args, led_gap, org_id=org)
        check("lỗ: lượt mặc định sau đó nối tiếp → covered_from vẫn là mốc bắt đầu lại (lỗ không tự biến mất)",
              (led_gap.get(org) or {}).get("covered_from") == (d - timedelta(days=2)).isoformat(), str(led_gap.get(org)))
        r = process_account(api0, org, {"ZZ"}, adam_to_code, projects,
                            SimpleNamespace(days=40, dry_run=False, workers=2), led_gap, org_id=org)
        check("lỗ: kéo lại `--days 40` phủ qua lỗ → covered_from lùi về đầu cửa sổ 40 ngày",
              (led_gap.get(org) or {}).get("covered_from") == (d - timedelta(days=40)).isoformat(), str(led_gap.get(org)))
        led_ok = {org: entry(180, 1)}
        process_account(api0, org, {"ZZ"}, adam_to_code, projects, args, led_ok, org_id=org)
        check("liền mạch: lượt hằng ngày (covered_to hôm qua) → covered_from giữ nguyên 180 ngày, covered_to hôm nay",
              (led_ok.get(org) or {}).get("covered_from") == (d - timedelta(days=180)).isoformat()
              and (led_ok.get(org) or {}).get("covered_to") == today, str(led_ok.get(org)))
        led_ok = {org: entry(180, 3)}
        process_account(api0, org, {"ZZ"}, adam_to_code, projects, SimpleNamespace(days=4, dry_run=False, workers=2),
                        led_ok, org_id=org)
        check("liền mạch: `--days 4` mà covered_to cũ 3 ngày trước (cửa sổ chạm mốc cũ) → giữ covered_from 180 ngày",
              (led_ok.get(org) or {}).get("covered_from") == (d - timedelta(days=180)).isoformat(), str(led_ok.get(org)))

        # (e) chọn chìa theo --orgs
        c1, s1 = select_credentials(by_cred, projects, {org})
        c2, s2 = select_credentials(by_cred, projects, {"424242"})
        c3, s3 = select_credentials(by_cred, projects, set())
        check("--orgs khớp asa_org_id → chỉ chìa của org đó (strict)", list(c1) == ["config/zz.json"] and s1, str(c1))
        check("--orgs không khớp danh mục → dò mọi chìa, chìa hỏng chỉ cảnh báo", len(c2) == 2 and not s2)
        check("không --orgs → mọi chìa (strict)", len(c3) == 2 and s3)

        # (f) main: chìa không liên quan thiếu file không làm hỏng/sập lượt --orgs
        made: list[str] = []
        acl = {"adAccount": {"id": int(org), "orgId": int(org), "name": "ZZ"}, "roles": ["API Read Only"]}

        def fake_platform(cred_rel: str):
            made.append(cred_rel)
            if cred_rel == "config/missing.json":
                raise FileNotFoundError(cred_rel)
            return _FakeApi(campaigns=camp, acls=[acl])
        g["Platform"], g["load_projects"] = fake_platform, (lambda: projects)
        lp = tmp / "Portfolio" / "Raw Data" / "UA" / "Paid Ads" / "ASA" / LEDGER_FILE
        if lp.exists():
            lp.unlink()
        rc = main(["--orgs", org])
        led = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else {}
        check("main --orgs: chỉ dựng chìa của org, thoát 0, sổ có org_id",
              rc == 0 and made == ["config/zz.json"] and (led.get(org) or {}).get("org_id") == org, f"rc={rc} {made}")
        made.clear()
        try:
            rc = main([])
            check("main không --orgs: chìa thiếu file → lượt báo lỗi (thoát 1) nhưng không sập",
                  rc == 1 and sorted(made) == ["config/missing.json", "config/zz.json"], f"rc={rc} {made}")
        except BaseException as ex:  # noqa: BLE001
            check("main không --orgs: chìa thiếu file → lượt báo lỗi (thoát 1) nhưng không sập", False, repr(ex))
        made.clear()
        try:
            rc = main(["--orgs", "424242"])
            check("main --orgs lạ: không sập, không thấy tài khoản → thoát 1", rc == 1, f"rc={rc}")
        except BaseException as ex:  # noqa: BLE001
            check("main --orgs lạ: không sập, không thấy tài khoản → thoát 1", False, repr(ex))
    except Exception as ex:  # noqa: BLE001
        check("selftest chạy hết", False, f"{type(ex).__name__}: {ex}")
    finally:
        g.update(saved)
        shutil.rmtree(tmp, ignore_errors=True)
    return res[0], res[1], res[2]


def selftest() -> int:
    p, t, fails = selftest_checks()
    for f in fails:
        print(f"  FAIL {f}")
    ok = p == t and t > 0
    print(f"asa_change_history_pull selftest: {p}/{t} — {'XANH' if ok else 'ĐỎ'}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
