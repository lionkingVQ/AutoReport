#!/usr/bin/env python3
"""VERIFY ads_other — Pinterest Ads Repository (EU/BR/NO/TR): dùng lại hàm của agent thu thập (import pinterest_repo_query, chỉ đọc) để
 (1) chạy lại 'colora' ở 30 nước cho cửa sổ 13–31/10/2026 và đọc lại ngày bắt đầu/kết thúc từng pin (kiểm mục ads-04);
 (2) gợi ý tên nhà QC với tiền tố MỚI (đường khác: các biến thể 'Colora:', 'Colora App' ..., 'Get Colora', 'Didi', 'AF10 ...') + đối chứng;
 (3) đối chứng cửa sổ hẹp Temu.France; (4) quét thêm các tên gợi ý có chữ 'colora' (không phải colorado) ở cửa sổ 13–31/10.
Đầu ra: ../_raw/pinterest_v/*.json + in tóm tắt."""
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

RAW = HERE.parent / "_raw" / "pinterest_v"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
PREFIXES = ["Colora:", "Colora -", "Colora App", "Colora Coloring", "Colora Labs", "Colora Studio", "Colora Community", "Colora Adult", "Colora Inc", "Colora Social",
            "Get Colora", "Try Colora", "Colora Coloring Book", "Colora: Adult", "Didi", "Didi Plums Studio", "Plums", "AF10 S", "Ume Labs", "Ume L", "getcolora", "Ohuhu", "Calm"]
NEAR = re.compile(r"colora(?!d)|ume labs|af10|didi", re.I)


def main():
    out = {"suggest": {}, "scan_w0": {}, "pins": {}, "control": None}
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
        print("x-app-version:", P.HDRS["x-app-version"])
        # (2) gợi ý
        for t in PREFIXES:
            st, names = P.suggest(pg, t)
            near = [n for n in names if NEAR.search(n)] if isinstance(names, list) else names
            out["suggest"][t] = {"http": st, "n": len(names) if isinstance(names, list) else None, "near": near}
            print(f"[suggest {t!r}] HTTP {st} n={len(names) if isinstance(names, list) else '-'} khớp={near}", flush=True)
            time.sleep(1.2)
        # (1) quét colora ở 30 nước, cửa sổ 13–31/10
        pins_by = {}
        for cc in P.COUNTRIES:
            st, data = None, None
            for attempt in range(4):
                st, data = P.ads(pg, cc, "colora", start="2026-10-13", end="2026-10-31")
                if st == 200:
                    break
                time.sleep(20 * (attempt + 1))
            pins = ((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else []
            out["scan_w0"][cc] = {"http": st, "n": len(pins)}
            if pins:
                pins_by[cc] = pins
                print(f"[colora {cc} 13-31/10] HTTP {st} n={len(pins)}", flush=True)
                for p in pins:
                    ad = p.get("ad_details") or {}
                    print("     pin", p.get("pin_id"), ad.get("start_date"), ad.get("end_date"), ad.get("countries"), ad.get("age_buckets"), "|", (p.get("title") or "")[:60], "|", p.get("link"))
            time.sleep(1.4)
        print("tổng nước HTTP 200:", sum(1 for v in out["scan_w0"].values() if v["http"] == 200), "/", len(P.COUNTRIES))
        out["pins"] = {cc: [{"pin_id": p.get("pin_id"), "start": (p.get("ad_details") or {}).get("start_date"), "end": (p.get("ad_details") or {}).get("end_date"),
                             "title": p.get("title"), "link": p.get("link"), "domain": p.get("domain")} for p in ps] for cc, ps in pins_by.items()}
        # (3) đối chứng
        st, data = P.ads(pg, "FR", "Temu.France", start="2026-10-29", end="2026-11-03")
        out["control"] = {"http": st, "n": len((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else None}
        print("[control Temu.France FR 29/10-03/11]", out["control"])
        # (4) các tên gợi ý có 'colora' khác ở 13–31/10 (nếu có)
        extra = set()
        for t in ("Colora", "colora"):
            st, names = P.suggest(pg, t)
            if isinstance(names, list):
                extra |= {n for n in names if re.search(r"colora(?!d)", n, re.I) and n.lower() != "colora"}
            time.sleep(1.0)
        out["extra_names"] = sorted(extra)
        print("tên gợi ý khác có 'colora':", sorted(extra))
        br.close()
    (RAW / "v_pinterest_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
