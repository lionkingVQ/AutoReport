"""account_state — trạng thái cấp ORG Apple Ads (nhiều sản phẩm chung một org): chống tự đấu giá (A10) + bộ đếm ghi.

Script ĐA SẢN PHẨM có chủ đích (khai ở config/data_scopes.json → multi_product_scripts): đọc dữ liệu của các
sản phẩm KHÁC cùng `asa_org_id` — chỉ để biết họ đang bid từ khoá nào và máy đã ghi bao nhiêu lệnh trong ngày,
không bao giờ trộn số của họ vào báo cáo sản phẩm đang xét. Mọi đường dẫn truyền `code=` tường minh.

- sibling_keywords(org_id, exclude_code) → DataFrame[market, keyword, app_code, campaign_id, bid]:
  snapshot cài đặt mới nhất của từng app anh em (từ khoá ENABLED); thiếu snapshot → asa_pf_bids_* có mã họ.
- org_write_count(org_id, day, tz) → số hành động đã áp trong ngày (local) ở sổ của mọi sản phẩm cùng org TRÊN MÁY NÀY.
- org_holders(org_id) / org_cap(org_id, cap, reserve) (D7, 14/11/2026): nhiều máy cùng chạy các sản phẩm của MỘT org
  (mỗi máy giữ khoá (ASA, MÃ) riêng, chỉ thấy sổ của máy mình) → trần cấp org HIỆU LỰC của mỗi máy =
  max(1, floor(trần / số máy khác nhau đang giữ khoá ASA ACTIVE còn hạn trên các sản phẩm cùng org)) — đọc sổ khoá chung
  (autopilot_core.claims.active_holders, ref đã fetch). Phần chừa cho phanh/hoàn chia cùng tỉ lệ. Đọc sổ khoá lỗi →
  coi như một máy (máy không giữ khoá thì đằng nào cũng không ghi)."""
from __future__ import annotations

import math
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Optional, Union

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

COLUMNS = ["market", "keyword", "app_code", "campaign_id", "bid"]


def _registry():
    import registry
    return registry


def org_products(org_id: str, *, exclude_code: Optional[str] = None) -> list[str]:
    """Mã sản phẩm khai cùng `asa_org_id` (registry), bỏ `exclude_code`."""
    reg = _registry()
    out = []
    for c in reg.project_codes():
        if c == exclude_code:
            continue
        org = reg.project_field_or_none("asa_org_id", c)
        if org is not None and str(org) == str(org_id):
            out.append(c)
    return sorted(out)


def _from_snapshot(code: str) -> Optional[pd.DataFrame]:
    from asa_autopilot import facts as F
    d = paths.asa_raw_dir(code)
    if not d.exists():
        return None
    pat = re.compile(rf"^{re.escape(M.SNAPSHOT_PREFIX)}{re.escape(code)}_(\d{{4}}-\d{{2}}-\d{{2}})\.csv$")
    files = sorted((p for p in d.iterdir() if pat.match(p.name)), key=lambda p: pat.match(p.name).group(1))
    if not files:
        return None
    df = F._read_csv(files[-1])
    if df.empty or "level" not in df.columns:
        return pd.DataFrame(columns=COLUMNS)
    camps = df[df["level"].str.lower() == "campaign"]
    cmkt = {F._sid(r["campaign_id"]): (str(r.get("market") or "") or F.market_from_name(r.get("name", "")))
            for r in camps.to_dict("records")}
    kw = df[(df["level"].str.lower() == "keyword") & (df["status"].map(F._status) == "ENABLED")]
    rows = []
    for r in kw.to_dict("records"):
        cid = F._sid(r.get("campaign_id"))
        rows.append({"market": (str(r.get("market") or "") or cmkt.get(cid, "")).upper(),
                     "keyword": F.norm_text(r.get("keyword") or r.get("name")), "app_code": code,
                     "campaign_id": cid, "bid": F._f(r.get("bid"))})
    return pd.DataFrame(rows, columns=COLUMNS)


def _from_bids(code: str) -> pd.DataFrame:
    from asa_autopilot import facts as F
    adam = _registry().project_field_or_none("asa_adam_id", code)
    if not adam:
        return pd.DataFrame(columns=COLUMNS)
    df = F.load_pf_bids(code, str(adam))
    if df.empty:
        return pd.DataFrame(columns=COLUMNS)
    df = df[F._col(df, "keywordStatus").map(F._status) == "ENABLED"]
    rows = [{"market": (str(r.get("market") or "") or F.market_from_name(r.get("campaignName", ""))).upper(),
             "keyword": F.norm_text(r.get("keyword")), "app_code": code, "campaign_id": F._sid(r.get("campaignId")),
             "bid": F._f(r.get("keywordBid"))} for r in df.to_dict("records")]
    return pd.DataFrame(rows, columns=COLUMNS)


def sibling_keywords(org_id: str, exclude_code: str) -> pd.DataFrame:
    frames = []
    for code in org_products(org_id, exclude_code=exclude_code):
        df = _from_snapshot(code)
        if df is None:
            df = _from_bids(code)
        if len(df):
            frames.append(df)
    if not frames:
        return pd.DataFrame(columns=COLUMNS)
    out = pd.concat(frames, ignore_index=True)
    out = out[out["keyword"] != ""]
    return out.drop_duplicates(["market", "keyword", "app_code", "campaign_id"]).reset_index(drop=True)


def org_write_count(org_id: str, day: date, tz: str, *, now: Optional[datetime] = None) -> int:
    """Σ hành động đã áp trong ngày `day` (local tz) ở sổ của mọi sản phẩm cùng org (kể cả sản phẩm đang xét).
    Sổ hỏng/không đọc được → ném lỗi (guard coi như vượt nhịp — đọc lỗi = từ chối)."""
    from asa_autopilot.core import ledger as L
    now = now or datetime.now(timezone.utc)
    total = 0
    for code in org_products(org_id):
        d = paths.ledger_dir(code)
        if not d.exists():
            continue
        lines = L.read(d)
        if not lines:
            continue
        st = L.derive_state(lines, now=now)
        total += int(L.count_on_day(st, day, tz).get("total", 0))
    return total


def org_holders(org_id: str, *, fetch: bool = False, root: Optional[Path] = None) -> set[str]:
    """machine_id các máy đang giữ khoá ASA ACTIVE còn hạn trên các sản phẩm khai cùng `asa_org_id` (registry). Đọc ref
    đã fetch (fetch=False — đầu lượt engine đã fetch). Lỗi → set()."""
    try:
        from autopilot_core import claims as CL, machine as MC
        r = Path(root or paths.repo_root())
        if not MC.machine_id(r):
            return set()           # máy chưa cài: không giữ khoá nào → không ghi, trần không quan trọng (khỏi gọi git)
        prods = org_products(org_id)
        if not prods:
            return set()
        return set(CL.active_holders("ASA", prods, fetch=fetch, root=r))
    except Exception:  # noqa: BLE001 — đọc lỗi: không biết số máy → 1 (máy không giữ khoá thì không ghi)
        return set()


def _holder_count(org_id: str, holders: Any) -> tuple[int, str]:
    if holders is None:
        hs = org_holders(org_id)
        return len(hs), "autopilot_core.claims.active_holders (ref đã fetch)"
    if callable(holders):
        hs = holders(org_id)
        return (int(hs) if isinstance(hs, int) and not isinstance(hs, bool) else len(set(hs or ()))), "hàm tiêm"
    if isinstance(holders, int) and not isinstance(holders, bool):
        return int(holders), "số tiêm"
    return len(set(holders or ())), "tập tiêm"


def org_cap(org_id: str, *, cap: Union[int, float], reserve: Union[int, float], holders: Any = None) -> dict:
    """{configured, reserve_configured, machines, effective, reserve_effective, source}. effective =
    max(1, floor(cap / max(1, số máy))); reserve_effective = min(floor(reserve / max(1, số máy)), effective − 1) (luôn còn
    ít nhất một lệnh không phải phanh khi effective > 1; phanh/hoàn được dùng trọn effective). `holders`: None = đọc sổ
    khoá; int / tập machine_id / hàm(org_id) → tập|int (selftest, run.py đã đọc sẵn)."""
    try:
        n, src = _holder_count(str(org_id), holders)
    except Exception as e:  # noqa: BLE001
        n, src = 0, f"lỗi đọc số máy: {type(e).__name__}"
    m = max(1, int(n))
    eff = max(1, int(math.floor(float(cap) / m)))
    res = min(int(math.floor(float(reserve) / m)), max(0, eff - 1))
    return {"configured": cap, "reserve_configured": reserve, "machines": int(n), "divisor": m, "effective": eff,
            "reserve_effective": max(0, res), "source": src}
