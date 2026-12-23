#!/usr/bin/env python3
"""Đọc lại sheet event tracking của sản phẩm TRƯỚC khi làm báo cáo, so với bản chụp lần trước, báo cái gì đổi.

Sheet do đội sản phẩm cập nhật liên tục (event mới, đổi nghĩa, ngừng bắn, tham số mới). Báo cáo phễu dựa trên nghĩa của
event, nên mỗi lần dựng báo cáo phải đọc lại. Công cụ:
  1. đọc mọi tab của sheet (Sheets API, quyền chỉ đọc) + thời điểm sửa cuối / số phiên bản (Drive API);
  2. nếu sheet đã đổi so với lần chụp trước thì lưu bản chụp mới (mỗi tab một CSV) ở
     products/<MÃ>/product-info/event-tracking/sheet-snapshot-<ngày>-v<phiên bản>/;
  3. so tab `event` với bản chụp trước: event thêm/bỏ, đổi mô tả, tham số, nền tảng đã triển khai, ghi chú mới
     (chỉ các event liên quan phễu theo `watch_regex`), kèm các ghi chú có ngày trong `recent_days` ngày gần đây.

  python scripts/event_tracking_check.py --product <MÃ>            # đọc, lưu bản chụp nếu có đổi, in tóm tắt
  python scripts/event_tracking_check.py --product <MÃ> --no-save  # chỉ đọc và so, không ghi gì
  python scripts/event_tracking_check.py --product <MÃ> --json     # đầu ra máy đọc

Khai báo sheet/khoá: config/event_tracking_sources.json (theo sản phẩm). Thiếu khối thì báo lỗi, không mượn của sản phẩm khác.
Dùng như thư viện: `from event_tracking_check import check; res = check(code)` — không bao giờ ném lỗi, lỗi nằm ở res["error"].
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
import urllib.parse
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import product  # noqa: E402
import registry  # noqa: E402

VN = timezone(timedelta(hours=7))
SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly", "https://www.googleapis.com/auth/drive.metadata.readonly"]
DATE_RX = re.compile(r"(\d{4})-(\d{2})-(\d{2})|(\d{2})/(\d{2})/(\d{4})")


def source_cfg(code: str) -> dict:
    path = ROOT / "config" / "event_tracking_sources.json"
    block = json.loads(path.read_text(encoding="utf-8")).get(code)
    if not block:
        raise SystemExit(f"Chưa khai sheet event tracking của {code} trong config/event_tracking_sources.json.")
    return block


def _session(cfg: dict):
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2.service_account import Credentials

    cred = Credentials.from_service_account_file(str(ROOT / cfg["key"]), scopes=SCOPES)
    return AuthorizedSession(cred)


def fetch(cfg: dict) -> dict:
    """{version, modified, modified_by, tabs: {tên: [[ô…]…]}}."""
    s, sid = _session(cfg), cfg["sheet_id"]
    meta = s.get(f"https://www.googleapis.com/drive/v3/files/{sid}?fields=name,modifiedTime,version,lastModifyingUser(displayName)&supportsAllDrives=true")
    meta.raise_for_status()
    m = meta.json()
    head = s.get(f"https://sheets.googleapis.com/v4/spreadsheets/{sid}?fields=sheets.properties.title")
    head.raise_for_status()
    tabs = {}
    for sh in head.json()["sheets"]:
        title = sh["properties"]["title"]
        r = s.get(f"https://sheets.googleapis.com/v4/spreadsheets/{sid}/values/{urllib.parse.quote(title)}?valueRenderOption=FORMATTED_VALUE")
        r.raise_for_status()
        tabs[title] = r.json().get("values", [])
    return {"version": str(m.get("version", "")), "modified": m.get("modifiedTime", ""),
            "modified_by": (m.get("lastModifyingUser") or {}).get("displayName", ""), "tabs": tabs}


def parse_events(rows: list[list[str]]) -> dict[str, dict]:
    """Tab `event`: dòng đầu của event mang tên event, các dòng sau là tham số của nó."""
    hdr_i = next((i for i, r in enumerate(rows) if "Event" in r and "Parameter" in r), None)
    if hdr_i is None:
        return {}
    ix = {h.strip(): i for i, h in enumerate(rows[hdr_i]) if h.strip()}
    cell = lambda r, k: (r[ix[k]].strip() if k in ix and ix[k] < len(r) else "")
    events: dict[str, dict] = {}
    cur = None
    for n, r in enumerate(rows[hdr_i + 1:], hdr_i + 2):
        name = cell(r, "Event")
        if name:
            cur = name if name != "screen_view" else f"screen_view#{n}"
            events[cur] = {"row": n, "name": name, "trigger": cell(r, "Trigger"), "impl": [cell(r, "ADR"), cell(r, "IOS"), cell(r, "WEB")],
                           "params": [], "notes": []}
        if cur is None:
            continue
        e = events[cur]
        p = cell(r, "Parameter")
        if p:
            e["params"].append(p + (f" = {cell(r, 'Parameter value')}" if cell(r, "Parameter value") else ""))
        for k in ("Note", "Note 2"):
            t = cell(r, k)
            if t and t not in e["notes"]:
                e["notes"].append(t)
    # screen_view: gộp theo giá trị màn để so (mỗi dòng một màn)
    return events


def _latest_date(text: str) -> date | None:
    best = None
    for m in DATE_RX.finditer(text):
        try:
            d = date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m.group(1) else date(int(m.group(6)), int(m.group(5)), int(m.group(4)))
        except ValueError:
            continue
        if best is None or d > best:
            best = d
    return best


def _watched(e: dict, rx: re.Pattern) -> bool:
    return bool(rx.search(e["name"]) or any(rx.search(p) for p in e["params"][:12]))


def _short(text: str, n: int = 170) -> str:
    text = " ".join(text.split())
    return text if len(text) <= n else text[: n - 1] + "…"


def snapshot_root(code: str) -> Path:
    return product.product_info_dir("event-tracking", code=code, ensure=True)


def _snapshots(code: str) -> list[Path]:
    return sorted(p for p in snapshot_root(code).glob("sheet-snapshot-*") if p.is_dir())


def _load_events(snap: Path, tab: str) -> dict[str, dict]:
    fn = snap / (re.sub(r"[^0-9A-Za-zÀ-ỹ]+", "_", tab) + ".csv")
    if not fn.exists():
        return {}
    with fn.open(encoding="utf-8", newline="") as f:
        return parse_events(list(csv.reader(f)))


def _save(code: str, data: dict, keep: int) -> Path:
    stamp = datetime.now(VN).strftime("%Y-%m-%d")
    snap = snapshot_root(code) / f"sheet-snapshot-{stamp}-v{data['version']}"
    snap.mkdir(parents=True, exist_ok=True)
    for title, rows in data["tabs"].items():
        with (snap / (re.sub(r"[^0-9A-Za-zÀ-ỹ]+", "_", title) + ".csv")).open("w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(rows)
    (snap / "_meta.json").write_text(json.dumps({"version": data["version"], "modified": data["modified"], "modified_by": data["modified_by"],
                                                  "checked_at": datetime.now(VN).isoformat(timespec="minutes")}, ensure_ascii=False), encoding="utf-8")
    for old in _snapshots(code)[:-keep]:
        shutil.rmtree(old, ignore_errors=True)
    return snap


def diff_events(old: dict[str, dict], new: dict[str, dict], rx: re.Pattern) -> list[str]:
    out: list[str] = []
    key = lambda d: {e["name"]: e for e in d.values() if e["name"] != "screen_view"}
    o, n = key(old), key(new)
    for name in sorted(set(n) - set(o)):
        if _watched(n[name], rx):
            out.append(f"Thêm event `{name}`: {_short(n[name]['trigger'])}")
    for name in sorted(set(o) - set(n)):
        if _watched(o[name], rx):
            out.append(f"Bỏ khỏi sheet event `{name}`")
    for name in sorted(set(o) & set(n)):
        a, b = o[name], n[name]
        if not _watched(b, rx):
            continue
        parts = []
        if a["trigger"] != b["trigger"]:
            parts.append(f"đổi mô tả: {_short(b['trigger'], 120)}")
        if a["impl"] != b["impl"]:
            parts.append(f"triển khai ADR/IOS/WEB {'/'.join(a['impl'])} → {'/'.join(b['impl'])}")
        added, removed = [p for p in b["params"] if p not in a["params"]], [p for p in a["params"] if p not in b["params"]]
        if added:
            parts.append("thêm tham số " + ", ".join(_short(p, 60) for p in added[:4]))
        if removed:
            parts.append("bỏ tham số " + ", ".join(_short(p, 60) for p in removed[:4]))
        new_notes = [t for t in b["notes"] if t not in a["notes"]]
        if new_notes:
            parts.append("ghi chú mới: " + _short(new_notes[0], 200))
        if parts:
            out.append(f"`{name}`: " + "; ".join(parts))
    # screen_view: so theo tập (màn, ghi chú)
    sv = lambda d: {p for e in d.values() if e["name"] == "screen_view" for p in e["params"]}
    for p in sorted(sv(new) - sv(old)):
        if rx.search(p):
            out.append(f"Thêm màn screen_view `{p}`")
    return out


def recent_notes(events: dict[str, dict], rx: re.Pattern, since: date) -> list[str]:
    """Ghi chú có ngày từ `since`; cùng một ghi chú gắn nhiều event thì gộp thành một dòng, mới nhất trước."""
    by_text: dict[str, tuple[date, list[str]]] = {}
    for e in events.values():
        if not _watched(e, rx):
            continue
        for t in e["notes"]:
            d = _latest_date(t)
            if d and d >= since:
                by_text.setdefault(t, (d, []))[1].append(e["name"])
    rows = sorted(by_text.items(), key=lambda kv: kv[1][0], reverse=True)
    return [f"{', '.join('`' + n + '`' for n in dict.fromkeys(names))} ({d:%d/%m}): {_short(t, 230)}" for t, (d, names) in rows]


def check(code: str, save: bool = True) -> dict:
    """Không ném lỗi: res = {ok, error, version, modified, modified_by, changed, first, snapshot, lines, recent, other_changed_tabs}."""
    res = {"ok": False, "error": None, "version": None, "modified": None, "modified_by": None, "changed": False, "first": False,
           "snapshot": None, "lines": [], "recent": [], "other_changed_tabs": []}
    try:
        cfg = source_cfg(code)
        rx = re.compile(cfg["watch_regex"], re.I)
        data = fetch(cfg)
        res.update(version=data["version"], modified=data["modified"], modified_by=data["modified_by"])
        events = parse_events(data["tabs"].get(cfg["event_tab"], []))
        snaps = _snapshots(code)
        prev = snaps[-1] if snaps else None
        prev_meta = json.loads((prev / "_meta.json").read_text(encoding="utf-8")) if prev and (prev / "_meta.json").exists() else {}
        res["first"] = prev is None
        res["changed"] = prev is None or prev_meta.get("version") != data["version"]
        res["prev_version"], res["prev_checked"] = prev_meta.get("version"), prev_meta.get("checked_at")
        if prev is not None and res["changed"]:
            res["lines"] = diff_events(_load_events(prev, cfg["event_tab"]), events, rx)
            for title, rows in data["tabs"].items():
                if title == cfg["event_tab"]:
                    continue
                fn = prev / (re.sub(r"[^0-9A-Za-zÀ-ỹ]+", "_", title) + ".csv")
                old_rows = list(csv.reader(fn.open(encoding="utf-8", newline=""))) if fn.exists() else None
                if old_rows != [list(map(str, r)) for r in rows]:
                    res["other_changed_tabs"].append(title)
        since = datetime.now(VN).date() - timedelta(days=int(cfg.get("recent_days", 8)))
        res["recent"] = recent_notes(events, rx, since)
        if save and res["changed"]:
            res["snapshot"] = str(_save(code, data, int(cfg.get("keep_snapshots", 8))).relative_to(ROOT))
        res["ok"] = True
    except SystemExit as e:
        res["error"] = str(e)
    except Exception as e:  # mạng, quyền, định dạng sheet — báo cáo vẫn phải dựng được
        res["error"] = f"{type(e).__name__}: {str(e)[:200]}"
    return res


def summary_lines(res: dict, brief: bool = False) -> list[str]:
    """Các dòng tóm tắt cho báo cáo/email. brief=True: gọn hơn (≤4 thay đổi, ≤4 ghi chú, mỗi ghi chú ≤150 ký tự)."""
    if not res["ok"]:
        return [f"Không đọc được sheet event tracking ({res['error']}); báo cáo dùng nghĩa event của lần đọc trước."]
    mod = datetime.fromisoformat(res["modified"].replace("Z", "+00:00")).astimezone(VN)
    head = f"Sheet event tracking sửa lần cuối {mod:%d/%m/%Y %H:%M} (phiên bản {res['version']})"
    if res["first"]:
        head += "; đây là lần chụp đầu tiên nên chưa có bản trước để so."
    elif res["changed"]:
        head += f"; đã đổi so với lần đọc trước (phiên bản {res['prev_version']})."
    else:
        head += "; không đổi so với lần đọc trước."
    out = [head]
    if res["changed"] and not res["first"]:
        out += res["lines"][:6] or ["Không có event liên quan phễu paywall thay đổi."]
        if len(res["lines"]) > 6:
            out.append(f"… và {len(res['lines']) - 6} thay đổi khác liên quan phễu.")
        if res["other_changed_tabs"]:
            out.append("Tab khác có đổi: " + ", ".join(res["other_changed_tabs"][:6]) + ".")
    if res["recent"]:
        out.append("Ghi chú trong sheet từ vài ngày gần đây (event liên quan phễu):")
        out += [f"  {_short(l, 150) if brief else l}" for l in res["recent"][: 4 if brief else 8]]
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Đọc lại sheet event tracking của sản phẩm và báo thay đổi.")
    ap.add_argument("--product", "-P", required=True, help="Mã sản phẩm")
    ap.add_argument("--no-save", action="store_true", help="Không ghi bản chụp")
    ap.add_argument("--json", action="store_true", help="In JSON")
    args = ap.parse_args()
    code = registry.argv_product(["--product", args.product]) or args.product
    res = check(code, save=not args.no_save)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        print("\n".join(summary_lines(res)))
        if res["snapshot"]:
            print(f"Đã lưu bản chụp: {res['snapshot']}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
