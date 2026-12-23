# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 16/11/2026 | **Sản phẩm:** HKR | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/HKR/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `Business Metrics/` | 180 | 2.2 MB | csv (178), json (2) | 2025, 2026 | 2026-09-15 |
| `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/` | 7 | 12.8 MB | csv (6), md (1) | 2024, 2026 | 2026-10-01 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 150 | 112.3 MB | csv (150) | 2025, 2026 | 2026-11-16 |
| `Product Performance Metrics/` | 5 | 4.5 MB | csv (4), json (1) | 2025, 2026 | 2026-09-15 |
| `Raw Data/FX/` | 16 | 257 KB | csv (16) | — | 2026-11-16 |
| `Raw Data/Market Metrics/ko/` | 18 | 17.2 MB | md (16), json (2) | 2026 | 2026-10-30 |
| `Raw Data/Market Trends/` | 93 | 29.2 MB | md (61), csv (30), txt (2) | 2026 | 2026-11-05 |
| `Raw Data/Social Data/google_trends/` | 3 | 924 KB | csv (3) | — | 2026-11-13 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `Reviews/` | 1 | 52 KB | csv (1) | 2025 | 2026-09-14 |
| `Social Data/` | 52 | 6.4 MB | csv (18), json (17), log (9), jpg (7) | 2026 | 2026-11-05 |
| `UA/` | 203 | 21.0 MB | csv (201), json (2) | 2024, 2025, 2026 | 2026-11-05 |

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`Business Metrics/`** — mẫu `Business Metrics/2025/HKR_busMetrics_CN_Adr_Q2_2025.csv`: Date, Re, IAP, Admob, Mobile, Web, Số đơn, ARPU … (+22 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/asa_adgroup_daily_usd_MA_2026-06-01_2026-07-04.csv`: date, campaignId, campaignName, adGroupId, adGroupName, market, loai_campaign, impressions … (+4 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Product Performance Metrics/`** — mẫu `Product Performance Metrics/2025/HKR_productPerf_daily_2025.csv`: Date, Market, Platform, R1 Rate1, R7 Rate1, R30 Rate1, New User1, DAU1 … (+8 cột)
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/audusd_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count
- **`Reviews/`** — mẫu `Reviews/asc_reviews_HKR_2025-09-01_2026-09-13.csv`: ma_san_pham, review_id, territory, rating, tieu_de, noi_dung, nguoi_viet, ngay
- **`Social Data/`** — mẫu `Social Data/research_comments/_fb_page_verification.csv`: source, platform, page_or_query, post_url, post_date, post_text, comment_author, comment_text … (+2 cột)
- **`UA/`** — mẫu `UA/ASO/App Store Connect/Impression/Impression_iOS_Browse_api_ongoing_2025-06-01_2026-07-31.csv`: Date, JP, VN, TW, ID, US

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
