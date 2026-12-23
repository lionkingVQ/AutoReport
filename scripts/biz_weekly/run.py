#!/usr/bin/env python3
"""run.py — một lệnh cho báo cáo kinh doanh tuần của một NHÓM app.

Chặng:
  1. pull     — kéo Business Metrics + cơ cấu gói (Power BI, hạt ngày) cho mọi app của nhóm, phủ từ
                đầu tuần liền trước tới hôm qua (Extractor — công cụ kéo, không phải phân tích tự kéo).
                `--pull-ua` kéo thêm paid ads + ASO (chậm: Meta có thể mất ~40 phút/app).
  2. fresh    — cổng độ tươi: mọi ngày của 3 kỳ phải có `User tổng` (nguồn trễ ~1 tuần). Thiếu → dừng,
                KHÔNG dựng báo cáo nửa vời (mã thoát 3). Riêng `--ban-som`: tuần báo cáo thiếu user
                thì vẫn dựng, mọi chỉ số dựa trên user để trống (kỳ so sánh thiếu thì vẫn dừng).
  3. facts    — `facts.py` → `Portfolio/Audited/biz-weekly/<tuần>/<nhóm>_facts.json`
  4. audit    — `audit.py`: rà độc lập (cộng lại từ dòng ngày, tính lại chỉ số dẫn xuất, đối chiếu Power
                BI). Lệch → dừng, mã thoát 4.
  5. draft    — `render_md.py` → `<nhóm>_draft.md` (bảng số điền sẵn, phần diễn giải để skill viết)

Dùng:
    python scripts/biz_weekly/run.py --group <nhóm>                    # tuần ISO vừa xong
    python scripts/biz_weekly/run.py --group <nhóm> --week 2026-09-13 --no-pull
    python scripts/biz_weekly/run.py --group <nhóm> --pull-ua          # kèm paid ads + ASO
    python scripts/biz_weekly/run.py --group <nhóm> --ban-som --pull-ua   # lịch Thứ 2: bản sớm
    python scripts/biz_weekly/run.py --group <nhóm> --bo-sung          # lịch hằng sáng: đủ user thì dựng lại

Mã thoát: 0 xong (in "BẢN SỚM" nếu là bản sớm) · 2 kéo lỗi · 3 user chưa về đủ · 4 rà số lệch ·
10 (`--bo-sung`) tuần gần nhất không có bản sớm nào chờ bổ sung — không làm gì.

Viết phần diễn giải và lưu báo cáo: skill `business-weekly`.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

PY = sys.executable


def sh(args: list) -> int:
    print("  $", " ".join(str(a) for a in args))
    return subprocess.call([str(a) for a in args], cwd=ROOT)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--week", default=None,
                    help="ngày bắt đầu tuần YYYY-MM-DD / khoảng a:b / mã ISO (nhóm week_start=monday); "
                         "mặc định tuần gần nhất đã xong")
    ap.add_argument("--no-pull", action="store_true", help="bỏ chặng kéo, dùng dữ liệu trên đĩa")
    ap.add_argument("--pull-ua", action="store_true", help="kéo thêm paid ads + ASO (chậm)")
    ap.add_argument("--ban-som", action="store_true",
                    help="tuần báo cáo thiếu User tổng vẫn dựng, để trống chỉ số dựa trên user")
    ap.add_argument("--bo-sung", action="store_true",
                    help="chỉ chạy khi tuần gần nhất đang là bản sớm: kéo lại, đủ user thì dựng bản đủ")
    a = ap.parse_args(argv)

    grp, _ = F.load_group(a.group)
    products = list(grp["products"])
    F._bootstrap(products)
    import build_bus as bb  # noqa: E402
    from period import Period  # noqa: E402

    P = F.resolve_period(Period, a.week, str(grp.get("week_start", "monday")).lower(),
                         yoy_mode=str(grp.get("yoy_mode", "calendar")).lower())
    week = P.label
    spec = f"{P.cur[0].isoformat()}:{P.cur[1].isoformat()}" if P.is_range else week
    print(f"[biz_weekly] {grp.get('label')} · {week} {P.cur[0]} → {P.cur[1]}")
    if a.bo_sung:
        fp = F.out_dir(week) / f"{a.group}_facts.json"
        import json
        cur = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else None
        if not cur or not cur.get("_ban_som"):
            print(f"[biz_weekly] tuần {week}: {'chưa có bản nào' if not cur else 'đã là bản đủ'} "
                  f"— không có gì để bổ sung.")
            return 10
        a.ban_som = False

    if not a.no_pull:
        start = min(P.pop[0], P.cur[0]).isoformat()
        end = (date.today() - timedelta(days=1)).isoformat()
        codes = ",".join(products)
        each = [PY, "scripts/for_each_product.py", "--products", codes, "--keep-going", "--"]
        rc = sh(each + [PY, "scripts/powerbi_api_pull.py", "--start", start, "--end", end])
        rc |= sh(each + [PY, "scripts/powerbi_api_pkgmix.py", "--start", start, "--end", end])
        # Kéo lại cả CÙNG KỲ năm trước (8 tuần xu hướng + tuần sau): số của Power BI cho kỳ cũ có thể
        # được BỔ SUNG sau lần kéo đầu — đo 28/09/2026: `Lương NS` năm 2025 có trên Power BI (MJ
        # 06–12/2025: 259.236.035) nhưng file 2025 trên đĩa trống cả cột, nên mọi ô chi phí so cùng
        # kỳ in "—". Vài tháng mỗi app, vài giây mỗi tháng.
        n_tr = int(F.load_group(a.group)[1].get("trend_weeks", 8))
        y0 = (P.yoy[0] - timedelta(weeks=n_tr)).isoformat()
        y1 = (P.yoy[1] + timedelta(days=7)).isoformat()
        rc |= sh(each + [PY, "scripts/powerbi_api_pull.py", "--start", y0, "--end", y1])
        rc |= sh(each + [PY, "scripts/powerbi_api_pkgmix.py", "--start", y0, "--end", y1])
        if rc:
            print("[biz_weekly] kéo Business Metrics chưa trọn — xem dòng [ĐỎ] ở trên. DỪNG.")
            return 2

    # Cổng độ tươi trên CẢ BA kỳ: một ngày thủng ở tuần so sánh (kéo lúc nguồn chưa về đủ) làm
    # sai hướng phép phân rã y như ngày thủng ở tuần hiện tại (sự cố 25/09/2026: 31/08 thiếu user
    # Android ở cả 3 app → CR tuần trước bị thổi lên, "CR giảm" là ảo). Ngày thủng ở kỳ so sánh
    # → kéo lại đúng ngày đó một lần rồi soi lại; vẫn thủng thì dừng.
    def holes() -> dict:
        out = {}
        for code in products:
            for per in ("cur", "pop", "yoy"):
                fr = F.freshness(bb, code, *getattr(P, per))
                if not fr["du"]:
                    out.setdefault(code, {})[per] = fr["ngay_thieu_user"]
        return out

    bad = holes()
    past = sorted({d for v in bad.values() for per, ds in v.items() if per != "cur" for d in ds})
    if past and not a.no_pull:
        each = [PY, "scripts/for_each_product.py", "--products", ",".join(products), "--keep-going", "--"]
        print(f"[biz_weekly] kỳ so sánh thủng `User tổng` ở {past} — kéo lại")
        sh(each + [PY, "scripts/powerbi_api_pull.py", "--start", past[0], "--end", past[-1]])
        bad = holes()
    early = False
    if bad and a.ban_som and all(set(v) == {"cur"} for v in bad.values()):
        early = True
        print(f"[biz_weekly] BẢN SỚM — `User tổng` tuần báo cáo chưa về đủ: "
              f"{ {c: v['cur'] for c, v in bad.items()} }. Dựng với chỉ số dựa trên user để trống.")
    elif bad:
        print(f"[biz_weekly] `User tổng` chưa về đủ: {bad}. Kỳ hiện tại thủng = nguồn trễ ~1 tuần, "
              f"chạy lại sau; kỳ so sánh thủng = nguồn thiếu thật, báo BI. DỪNG.")
        return 3

    # Kéo paid ads + ASO SAU cổng độ tươi: chặng này mất hàng giờ (Meta ~40 phút/app), nên lượt
    # --bo-sung mà user vẫn chưa về thì dừng ở trên, không kéo quảng cáo vô ích.
    if a.pull_ua and not a.no_pull:
        end = (date.today() - timedelta(days=1)).isoformat()
        # Lượt cài iOS theo nguồn của CÙNG KỲ chỉ có trong báo cáo ảnh-chụp lịch sử của App Store
        # Connect (báo cáo ONGOING chỉ có số từ ngày tạo). App nào chưa có file ảnh-chụp phủ kỳ đó
        # thì thử kéo; Apple chưa sinh xong thì lệnh báo và bỏ qua, lượt sau thử lại.
        ym0, ym1 = P.yoy[0].strftime("%Y-%m"), P.yoy[1].strftime("%Y-%m")
        for code in products:
            import product as _prod
            d = _prod.raw_dir("UA", "ASO", "App Store Connect", "Install", code=code)
            have = [f for f in d.glob("Install_iOS_*_api_*.csv") if "_ongoing_" not in f.name
                    and f.stem.split("_api_")[-1].split("_")[0] <= ym0 <= f.stem.split("_")[-1]
                    and f.stem.split("_api_")[-1].split("_")[0] <= ym1 <= f.stem.split("_")[-1]]
            if not have:
                sh([PY, "scripts/asc_pull.py", "--product", code, "--access", "snapshot",
                    # kéo trọn năm của cùng kỳ một lần: bản ảnh-chụp trên Apple chỉ sống 35 ngày
                    "--start", f"{P.yoy[0].year}-01-01", "--end", f"{P.yoy[1].year}-12-31"])
        # Các app của nhóm chạy chung tài khoản Meta → dùng chung bộ đệm dòng thô: app thứ hai trở
        # đi đọc lại lượt hỏi của app đầu thay vì hỏi Meta lần nữa (meta_ads_pull.py, META_INSIGHTS_CACHE).
        import os
        import shutil
        import tempfile
        cache = tempfile.mkdtemp(prefix="meta_cache_")
        os.environ["META_INSIGHTS_CACHE"] = cache
        try:
            sh([PY, "scripts/for_each_product.py", "--products", ",".join(products), "--keep-going", "--",
                PY, "scripts/refresh_data.py", "--include", "paid_ads,aso_ios,aso_android", "--end", end,
                # Bỏ các bước báo cáo tuần không đọc (chỉ dùng file gộp kênh + ASO). Đo lượt chạy thử
                # 28/09/2026 trên MJ: ASA adgroup 1.258s, ASA keyword 125s, TikTok breakdown 55s,
                # Meta placement+engagement ~1.440s — chiếm quá nửa thời gian cả lượt.
                "--skip", "Meta — placement,ASA — adgroup,ASA — keyword,TikTok — placement"])
        finally:
            os.environ.pop("META_INSIGHTS_CACHE", None)
            shutil.rmtree(cache, ignore_errors=True)

    rc = sh([PY, "scripts/biz_weekly/facts.py", "--group", a.group, "--week", spec]
            + (["--ban-som"] if early else []))
    if rc:
        return rc
    # Rà độc lập trước khi dựng khung: cộng lại từ dòng ngày + tính lại chỉ số dẫn xuất + đối chiếu
    # tổng tháng với Power BI. Lệch là DỪNG — không viết báo cáo trên số chưa khớp nguồn.
    rc = sh([PY, "scripts/biz_weekly/audit.py", "--group", a.group, "--week", week, "--powerbi"])
    if rc:
        print("[biz_weekly] số chưa khớp khi rà độc lập — xem <nhóm>_audit.md. DỪNG.")
        return 4
    rc = sh([PY, "scripts/biz_weekly/render_md.py", "--group", a.group, "--week", week])
    if rc:
        return rc
    d = F.out_dir(week)
    print(f"[biz_weekly] XONG{' · BẢN SỚM' if early else ''} · số: {(d / f'{a.group}_facts.json').relative_to(ROOT)} · "
          f"khung: {(d / f'{a.group}_draft.md').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
