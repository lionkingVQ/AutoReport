#!/usr/bin/env python3
"""Google Ads Transparency Center FAQ (trang chính thức): mở rộng từng câu hỏi liên quan phạm vi/bỏ sót và lưu câu trả lời nguyên văn."""
import json, re
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "gat_filters"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
QS = ["What ads and advertisers are included?", "Why am I not able to find a particular advertiser?",
      "Why am I not able to find a particular ad?", "Why are some ads unavailable to see?",
      "When does information about an ad appear?", "Why can’t I see an ad’s total impressions (i.e. number of times it was shown)?"]

def main():
    answers = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/faq?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(7000)
        for q in QS:
            try:
                before = pg.inner_text("body")
                pg.get_by_text(q, exact=True).first.click(timeout=6000)
                pg.wait_for_timeout(1200)
                after = pg.inner_text("body")
                # lấy đoạn văn bản nằm giữa câu hỏi q và câu hỏi kế tiếp
                i = after.find(q)
                seg = after[i + len(q): i + len(q) + 1800]
                # cắt tại câu hỏi kế (chứa 'expand_less' lần thứ hai)
                parts = re.split(r"expand_less", seg)
                answers[q] = parts[1].strip() if len(parts) > 1 else parts[0].strip()
                # đóng lại để không lẫn
                pg.get_by_text(q, exact=True).first.click(timeout=6000)
                pg.wait_for_timeout(500)
            except Exception as e:
                answers[q] = f"<<không mở được: {str(e)[:150]}>>"
        (OUT / "faq_answers.json").write_text(json.dumps(answers, ensure_ascii=False, indent=1), encoding="utf-8")
        for q, a in answers.items():
            print("Q:", q); print("A:", a[:1100].replace("\n", " ")); print("---")
        br.close()
if __name__ == "__main__":
    main()
