#!/usr/bin/env python3
"""X Ads Repository: gọi POST /ads-repository/api/user-search {"screenName": "<handle>"} (API do chính trang dùng) cho các handle có
thể thuộc Colora/Didi Plums, để biết X có tài khoản tương ứng hay không (kèm đối chứng duolingo, tài khoản có thật).
Kết quả chỉ ghi: handle, tồn tại hay không, tên hiển thị, mã id (tài khoản công khai của tổ chức/người nổi tiếng; không lưu ảnh).

Chạy:  python x_user_search.py
"""
import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "x_repo"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
HANDLES = ["colora", "getcolora", "colora_app", "coloraapp", "coloraofficial", "colora_official", "colora_community",
           "coloracommunity", "colora_coloring", "didiplums", "didi_plums", "umelabs", "ume_labs", "af10srl", "af10_srl",
           "ohuhu", "duolingo"]
JS = """
async (name) => {
  const r = await fetch('/ads-repository/api/user-search', {method: 'POST', headers: {'content-type': 'application/json'},
                         body: JSON.stringify({screenName: name}), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    res = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        for h in HANDLES:
            r = pg.evaluate(JS, h)
            try:
                j = json.loads(r["text"])
            except Exception:  # noqa: BLE001
                j = {"raw": r["text"][:200]}
            slim = {k: j.get(k) for k in ("id_str", "name", "screen_name", "verified", "error")} if isinstance(j, dict) else j
            res[h] = {"http": r["status"], **slim}
            print(f"[{h}] HTTP {r['status']} {slim}")
            time.sleep(1.2)
        (OUT / "user_search.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
