#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, 04/11/2026) — TikTok CCL tab 'Other commercial content': ô tìm có khớp theo TÊN THƯƠNG HIỆU (brand_names) không, hay chỉ username?
Cách kiểm: lấy 36 bản ghi đầu của truy vấn rỗng (cửa sổ 13-31/10), lấy vài giá trị brand_names thật, tìm lại theo từng giá trị: nếu total > 0 và kết quả
có brand_names chứa giá trị đó mà username KHÁC giá trị tìm -> tìm theo thương hiệu hoạt động. KHÔNG lưu username: chỉ đếm."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import ttccl_session as S  # noqa: E402
import ttccl_other_search as O  # noqa: E402

RAW = HERE.parent / "_raw" / "v2"
sys.stdout.reconfigure(encoding="utf-8")


def main():
    s, e = S.epoch(2026, 10, 13), S.epoch(2026, 10, 31, 23, 59, 59)
    out = {}
    with sync_playwright() as pw:
        ses = S.Session(pw, "Colora")
        recs, total, errs = O.other_search(ses, "", s, e, max_pages=3)
        print(f"[truy vấn rỗng] total={total} lấy={len(recs)} lỗi={errs}", flush=True)
        keys = sorted(recs[0].keys()) if recs else []
        print("khoá bản ghi:", keys, flush=True)
        brands = {}
        for r in recs:
            for b in (r.get("brand_names") or []):
                brands[b] = brands.get(b, 0) + 1
        print("brand_names mẫu:", sorted(brands.items(), key=lambda x: -x[1])[:15], flush=True)
        out["empty"] = {"total": total, "n": len(recs), "keys": keys, "brand_sample": sorted(brands.items(), key=lambda x: -x[1])[:15]}
        for b in [b for b, _ in sorted(brands.items(), key=lambda x: -x[1])[:4]]:
            r2, t2, e2 = O.other_search(ses, b, s, e, max_pages=2)
            hit_brand = sum(1 for r in r2 if any(str(x).lower() == str(b).lower() for x in (r.get("brand_names") or [])))
            diff_user = sum(1 for r in r2 if str((r.get("creator") or {}).get("username", "")).lower() != str(b).lower())
            out[f"brand:{b}"] = {"total": t2, "n": len(r2), "n_with_brand_in_brand_names": hit_brand, "n_username_differs_from_query": diff_user, "errs": e2}
            print(f"[tìm theo brand {b!r}] total={t2} lấy={len(r2)} có-brand-trong-brand_names={hit_brand} username-khác-chuỗi-tìm={diff_user} lỗi={e2}", flush=True)
        for q in ["Colora", "colora", "coloring", "ohuhu", "Ohuhu"]:
            r3, t3, e3 = O.other_search(ses, q, s, e, max_pages=1)
            out[f"q:{q}"] = {"total": t3, "n": len(r3), "errs": e3}
            print(f"[tìm {q!r}] total={t3} lấy={len(r3)} lỗi={e3}", flush=True)
        ses.close()
    (RAW / "ttccl_other_probe_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
