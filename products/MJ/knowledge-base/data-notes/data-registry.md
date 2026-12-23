# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 16/11/2026 | **Sản phẩm:** MJ | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/MJ/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `Brand Guideline/` | 50 | 2.3 MB | png (46), md (4) | — | 2026-10-30 |
| `BU2/` | 242 | 10.8 MB | md (185), xlsx (26), html (15), csv (12) | 2025, 2026 | 2026-10-30 |
| `Business Metrics/` | 299 | 5.1 MB | csv (297), json (2) | 2025, 2026 | 2026-11-12 |
| `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/` | 7 | 12.8 MB | csv (6), md (1) | 2024, 2026 | 2026-10-01 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 150 | 112.3 MB | csv (150) | 2025, 2026 | 2026-11-16 |
| `Product Performance Metrics/` | 5 | 6.2 MB | csv (4), json (1) | 2025, 2026 | 2026-09-15 |
| `Raw Data/FX/` | 16 | 257 KB | csv (16) | — | 2026-11-16 |
| `Raw Data/Market Metrics/ja/` | 2383 | 349.7 MB | json (2015), csv (322), md (37), pdf (6) | 2005, 2019, 2023, 2024, 2025, 2026, 2033, 2080 | 2026-11-04 |
| `Raw Data/Market Trends/` | 93 | 29.2 MB | md (61), csv (30), txt (2) | 2026 | 2026-11-05 |
| `Raw Data/Social Data/google_trends/` | 3 | 924 KB | csv (3) | — | 2026-11-13 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/research_voice/ja/` | 158 | 283.4 MB | txt (78), md (43), csv (31), json (6) | 2019, 2023, 2026 | 2026-11-13 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `Reviews/` | 2 | 45 KB | csv (2) | 2025, 2026 | 2026-11-12 |
| `UA/` | 399 | 332.6 MB | csv (396), json (2), lock (1) | 2024, 2025, 2026 | 2026-11-13 |

## File rời ở gốc `Raw Data/`

- `.gitkeep` (0 KB)

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`BU2/`** — mẫu `BU2/Data_review_2026/01-Product/JLPT/action-scorecard.csv`: Tháng, Action, Trục, KPI, Kết quả, Trạng thái, 🚦, Nguồn
- **`Business Metrics/`** — mẫu `Business Metrics/2025/MJ_busMetrics_CN_Adr_Q2_2025.csv`: Date, Re, IAP, Admob, Mobile, Web, Số đơn, ARPU … (+22 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/asa_adgroup_daily_usd_MA_2026-06-01_2026-07-04.csv`: date, campaignId, campaignName, adGroupId, adGroupName, market, loai_campaign, impressions … (+4 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Product Performance Metrics/`** — mẫu `Product Performance Metrics/2025/MJ_productPerf_daily_2025.csv`: Date, Market, Platform, R1 Rate1, R7 Rate1, R30 Rate1, New User1, DAU1 … (+8 cột)
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/audusd_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Metrics/ja/`** — mẫu `Raw Data/Market Metrics/ja/2023/SensorTower/st_channels_monthly_20230101_20260731.csv`: unified_app_id, app_name, country, date, organic_abs, organic_browse_abs, organic_search_abs, browser_abs … (+8 cột)
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/research_voice/ja/`** — mẫu `Raw Data/Social Data/research_voice/ja/bangladesh/bd_jlpt_dhaka_2019-2025.csv`: sitting, site, N1_app, N1_exam, N2_app, N2_exam, N3_app, N3_exam … (+6 cột)
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count
- **`Reviews/`** — mẫu `Reviews/asc_reviews_MJ_2025-09-01_2026-09-13.csv`: ma_san_pham, review_id, territory, rating, tieu_de, noi_dung, nguoi_viet, ngay
- **`UA/`** — mẫu `UA/ASO/App Store Connect/Impression/Impression_iOS_Browse_api_ongoing_2025-06-01_2026-07-31.csv`: Date, JP, VN, TW, ID, US

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
