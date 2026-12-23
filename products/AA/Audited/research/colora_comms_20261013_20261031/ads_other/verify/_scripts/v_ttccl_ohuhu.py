#!/usr/bin/env python3
"""VERIFY ads_other — TikTok CCL (EU/EEA+GB+CH+TR): đối tác Ohuhu có quảng cáo/nội dung thương mại nào nhắc Colora / 'palette generator' / Didi Plums trong cửa sổ 13–31/10/2026?
Lấy tối đa ~96 bản ghi/truy vấn ('Ohuhu', 'Ohuhu palette', 'Ohuhu app'), lọc chữ trong tiêu đề. Tên nhà QC KHÔNG lưu (chỉ đếm)."""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import ttccl_session as S  # noqa: E402
RAW = HERE.parent / "_raw" / "ttccl"
sys.stdout.reconfigure(encoding="utf-8")
PAT = re.compile(r"colora(?!d)|palette|generator|didi|plums|app\b|\bapp\s|coloring app|colouring app", re.I)
def main():
    s, e = S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)
    out = {}
    with sync_playwright() as pw:
        ses = S.Session(pw, seed_query="Ohuhu")
        for q in ["Ohuhu", "Ohuhu palette", "Ohuhu app", "Ohuhu Honolulu", "Ohuhu markers"]:
            recs, total, errs = ses.search_all("all", q, s, e, ad_status=0, query_type="1", max_pages=8)
            hits = [r for r in recs if PAT.search(r.get("title") or "")]
            advs = {r.get("name") for r in recs}
            out[q] = {"total": total, "n": len(recs), "n_adv": len(advs), "title_hits": [{"title": (r.get("title") or "")[:160], "first": S.day(r["first_shown_date"]), "last": S.day(r["last_shown_date"])} for r in hits[:15]], "errs": errs}
            print(f"[{q!r}] total={total} lấy={len(recs)} nhà QC={len(advs)} tiêu-đề-khớp(palette/app/colora/didi)={len(hits)} lỗi={errs}", flush=True)
            for r in hits[:8]:
                print("     >", (r.get("title") or "")[:150].replace("\n", " "), "|", S.day(r["first_shown_date"]), S.day(r["last_shown_date"]), flush=True)
        ses.close()
    (RAW / "v_ttccl_ohuhu.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    main()
