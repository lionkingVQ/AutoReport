#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — Pinterest Ads Repository:
 (1) 'colora' ở BE: start/end từng pin theo các cửa sổ (13-31/10, 28/10-04/11, 01-04/11) -> ngày kết thúc hôm nay là ngày nào?
 (2) gợi ý tên nhà QC cho Colora / Ume Labs / AF10 / getcolora / Didi Plums / Colora App (đọc lại hôm nay)
 (3) quét 30 nước 'colora' + 'Colora App' cho cửa sổ 13-31/10 (đọc lại)
 (4) đối chứng Temu.France (FR) cửa sổ 29/10-04/11.
Tái dùng hàm của agent thu thập (import pinterest_repo_query, chỉ đọc). Đầu ra: ../_raw/v2/pinterest_recheck_20261104.json"""
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import pinterest_repo_query as P  # noqa: E402

RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
NEAR = re.compile(r"colora(?!d)|ume labs|af10|didi", re.I)


def rows(data):
    pins = ((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else []
    return pins, sorted({((p.get("ad_details") or {}).get("start_date"), (p.get("ad_details") or {}).get("end_date")) for p in pins})


def main():
    out = {"enddate": {}, "suggest": {}, "scan": {}, "control": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()

        def on_req(r):
            if "ads_repository" in urllib.parse.unquote(r.url) and not P.HDRS["x-app-version"]:
                v = r.headers.get("x-app-version")
                if v:
                    P.HDRS["x-app-version"] = v

        pg.on("request", on_req)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        # (1) ngày kết thúc theo cửa sổ
        for s, e in (("2026-10-13", "2026-10-31"), ("2026-10-28", "2026-11-04"), ("2026-11-01", "2026-11-04"), ("2026-11-03", "2026-11-04")):
            st, data = P.ads(pg, "BE", "colora", start=s, end=e)
            pins, se = rows(data)
            out["enddate"][f"colora|BE|{s}..{e}"] = {"http": st, "n": len(pins), "start_end": se, "pins": [(p.get("pin_id"), (p.get("ad_details") or {}).get("start_date"), (p.get("ad_details") or {}).get("end_date")) for p in pins]}
            print(f"[colora BE {s}..{e}] HTTP {st} n={len(pins)}", flush=True)
            for p in pins:
                ad = p.get("ad_details") or {}
                print("     pin", p.get("pin_id"), ad.get("start_date"), ad.get("end_date"), flush=True)
            time.sleep(1.5)
        # (2) gợi ý
        for t in ("Colora", "colora", "Colora App", "Colora Coloring", "Ume Labs", "AF10", "AF10 S.r.l.", "getcolora", "Didi Plums", "Didi Plums Art", "Ohuhu"):
            st, names = P.suggest(pg, t)
            near = [n for n in names if NEAR.search(n)] if isinstance(names, list) else names
            out["suggest"][t] = {"http": st, "n": len(names) if isinstance(names, list) else None, "near": near}
            print(f"[suggest {t!r}] HTTP {st} n={len(names) if isinstance(names, list) else '-'} khớp={near}", flush=True)
            time.sleep(1.2)
        # (3) quét 30 nước
        for nm in ("colora", "Colora App"):
            hits = {}
            for cc in P.COUNTRIES:
                st, data = None, None
                for attempt in range(3):
                    st, data = P.ads(pg, cc, nm, start="2026-10-13", end="2026-10-31")
                    if st == 200:
                        break
                    time.sleep(15 * (attempt + 1))
                pins, _ = rows(data)
                out["scan"][f"{nm}|{cc}"] = {"http": st, "n": len(pins)}
                if pins:
                    hits[cc] = len(pins)
                time.sleep(1.2)
            ok = sum(1 for k, v in out["scan"].items() if k.startswith(nm + "|") and v["http"] == 200)
            print(f"[scan {nm!r} 13-31/10] nước HTTP200={ok}/{len(P.COUNTRIES)} có kết quả={hits}", flush=True)
        # (4) đối chứng
        st, data = P.ads(pg, "FR", "Temu.France", start="2026-10-29", end="2026-11-04")
        pins, se = rows(data)
        out["control"]["Temu.France|FR|2026-10-29..2026-11-04"] = {"http": st, "n": len(pins), "start_end_sample": se[:4]}
        print("[control Temu.France FR 29/10-04/11]", st, len(pins), se[:4], flush=True)
        br.close()
    (RAW / "pinterest_recheck_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
