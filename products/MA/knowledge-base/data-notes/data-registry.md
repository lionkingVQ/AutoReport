# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 16/11/2026 | **Sản phẩm:** MA | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/MA/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `_figma_resized/` | 13 | 7.5 MB | png (13) | — | 2026-11-05 |
| `Brand Guideline/` | 4 | 15.3 MB | md (2), xlsx (1), pdf (1) | — | 2026-08-24 |
| `Business Metrics/` | 715 | 26.2 MB | csv (614), xlsx (98), json (2), md (1) | 2025, 2026 | 2026-11-16 |
| `Campaign/` | 5 | 53.4 MB | xlsx (4), csv (1) | 2026 | 2026-11-04 |
| `GA4/` | 79 | 4.7 MB | csv (76), json (3) | 2026 | 2026-11-13 |
| `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/` | 7 | 12.8 MB | csv (6), md (1) | 2024, 2026 | 2026-10-01 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 150 | 112.3 MB | csv (150) | 2025, 2026 | 2026-11-16 |
| `Product Performance Metrics/` | 39 | 53.2 MB | csv (25), xlsx (6), tsv (5), pdf (1) | 2025, 2026 | 2026-11-12 |
| `Raw Data/FX/` | 16 | 257 KB | csv (16) | — | 2026-11-16 |
| `Raw Data/Market Metrics/ja/` | 2383 | 349.7 MB | json (2015), csv (322), md (37), pdf (6) | 2005, 2019, 2023, 2024, 2025, 2026, 2033, 2080 | 2026-11-04 |
| `Raw Data/Market Trends/` | 93 | 29.2 MB | md (61), csv (30), txt (2) | 2026 | 2026-11-05 |
| `Raw Data/Social Data/google_trends/` | 3 | 924 KB | csv (3) | — | 2026-11-13 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/research_voice/ja/` | 158 | 283.4 MB | txt (78), md (43), csv (31), json (6) | 2019, 2023, 2026 | 2026-11-13 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `Research/` | 4 | 8.7 MB | xlsx (3), csv (1) | — | 2026-08-24 |
| `Reviews/` | 2 | 136 KB | csv (2) | 2025, 2026 | 2026-11-13 |
| `Social Data/` | 116 | 61.7 MB | csv (76), json (19), xlsx (9), tsv (7) | 2025, 2026 | 2026-11-05 |
| `UA/` | 1291 | 740.3 MB | csv (728), png (547), json (9), xlsx (6) | 2024, 2025, 2026 | 2026-11-16 |

## File rời ở gốc `Raw Data/`

- `inapp_survey_from_2025.csv` (1597 KB)
- `KPI 2026.xlsx` (1004 KB)
- `mau-import-kpi-690-20260520.xlsx` (46 KB)
- `Mazii - Nghiên cứu Định vị.xlsx` (18 KB)
- `post_from_2025(in)_part1.csv` (100162 KB)
- `post_from_2025(in)_part2.csv` (94844 KB)
- `post_from_2025(in)_part3.csv` (1551 KB)
- `Tong-hop-nghien-cuu-noi-bo-Mazii.md` (14 KB)
- `Traffic từ khoá.xlsx` (192 KB)

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`Business Metrics/`** — mẫu `Business Metrics/2025/MA_busMetrics_CN_Adr_2025.csv`: Date, Re, IAP, Admob, Mobile, Web, Số đơn, ARPU … (+22 cột)
- **`Campaign/`** — mẫu `Campaign/UGC-camp-may-jul-2026/VN_AFF.csv`: Timestamp, Tên của bạn là gì?, Mã Affiliate của bạn là gì?, Số điện thoại của bạn là gì?, Email của bạn là gì?, Link video tiktok của bạn, Thông tin chuyển khoản của bạn (Ngân hàng - STK - Tên chủ tài khoản), Số Căn cước công dân của bạn (Bắt buộc với những bạn gửi video lần đầu) … (+7 cột)
- **`GA4/`** — mẫu `GA4/_raw_camp_2607.csv`: event_date, country, event_name, event_count, users
- **`Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/asa_adgroup_daily_usd_MA_2026-06-01_2026-07-04.csv`: date, campaignId, campaignName, adGroupId, adGroupName, market, loai_campaign, impressions … (+4 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Product Performance Metrics/`** — mẫu `Product Performance Metrics/0204_Data Export.csv`: # ----------------------------------------
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/audusd_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Metrics/ja/`** — mẫu `Raw Data/Market Metrics/ja/2023/SensorTower/st_channels_monthly_20230101_20260731.csv`: unified_app_id, app_name, country, date, organic_abs, organic_browse_abs, organic_search_abs, browser_abs … (+8 cột)
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/research_voice/ja/`** — mẫu `Raw Data/Social Data/research_voice/ja/bangladesh/bd_jlpt_dhaka_2019-2025.csv`: sitting, site, N1_app, N1_exam, N2_app, N2_exam, N3_app, N3_exam … (+6 cột)
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count
- **`Research/`** — mẫu `Research/Mazii - Nghiên cứu Định vị.csv`: Unnamed: 0, Unnamed: 1, Unnamed: 2, Unnamed: 3, Unnamed: 4, Unnamed: 5, Unnamed: 6, Unnamed: 7 … (+1 cột)
- **`Reviews/`** — mẫu `Reviews/asc_reviews_MA_2025-09-01_2026-09-13.csv`: ma_san_pham, review_id, territory, rating, tieu_de, noi_dung, nguoi_viet, ngay
- **`Social Data/`** — mẫu `Social Data/mazii_owned_daily_reach_2026-07-01_2026-07-20.csv`: date, channel_key, channel_name, post_count, reach_sum, reach_available
- **`UA/`** — mẫu `UA/ASO/aso_actions.csv`: date, market, source, action, detail

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
