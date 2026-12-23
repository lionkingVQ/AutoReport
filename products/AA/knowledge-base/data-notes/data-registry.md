# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 16/11/2026 | **Sản phẩm:** AA | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/AA/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `AdminDB/` | 12 | 173 KB | csv (12) | 2026 | 2026-11-05 |
| `Business Metrics/` | 471 | 26.7 MB | csv (468), json (3) | 2025, 2026 | 2026-11-12 |
| `GA4/` | 221 | 86.4 MB | csv (218), gz (3) | 2025, 2026 | 2026-11-13 |
| `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/` | 7 | 12.8 MB | csv (6), md (1) | 2024, 2026 | 2026-10-01 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 150 | 112.3 MB | csv (150) | 2025, 2026 | 2026-11-16 |
| `Product Performance Metrics/` | 5 | 3.0 MB | csv (4), json (1) | 2025, 2026 | 2026-11-12 |
| `Raw Data/FX/` | 16 | 257 KB | csv (16) | — | 2026-11-16 |
| `Raw Data/Market Metrics/art/` | 1131 | 122.7 MB | json (813), csv (318) | 2005, 2006, 2017, 2025, 2026 | 2026-11-13 |
| `Raw Data/Market Trends/` | 93 | 29.2 MB | md (61), csv (30), txt (2) | 2026 | 2026-11-05 |
| `Raw Data/Social Data/google_trends/` | 3 | 924 KB | csv (3) | — | 2026-11-13 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/research_voice/art/` | 11 | 17.1 MB | csv (8), json (3) | — | 2026-10-17 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `Reviews/` | 3 | 35 KB | csv (3) | 2025, 2026 | 2026-11-12 |
| `Social Data/` | 6 | 126 KB | csv (4), json (2) | 2026 | 2026-11-13 |
| `Stores/` | 2 | 2 KB | csv (2) | 2026 | 2026-10-01 |
| `UA/` | 773 | 1257.9 MB | csv (475), mp4 (292), json (3), pdf (1) | 2007, 2008, 2009, 2013, 2017, 2023, 2024, 2025, 2026, 2027, 2034, 2036, 2038, 2041, 2053, 2056, 2058, 2065, 2073, 2074, 2075, 2077, 2084, 2088, 2091, 2093, 2094 | 2026-11-16 |

## File rời ở gốc `Raw Data/`

- `.gitkeep` (0 KB)
- `README.md` (2 KB)

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`AdminDB/`** — mẫu `AdminDB/AA_admin_picture_plays_by_animal_20261104.csv`: scope, keyword_in_title_or_description, pictures, started_users_sum, share_started_pct, share_pictures_pct, avg_started_per_picture, ratio_vs_scope_average
- **`Business Metrics/`** — mẫu `Business Metrics/2025/AA_busMetrics_CN_Adr_Q2_2025.csv`: Date, Re, IAP, Admob, Mobile, Web, Số đơn, ARPU … (+22 cột)
- **`GA4/`** — mẫu `GA4/id_daily_events_20260915_20260917.csv`: event_date, platform, event_name, users, events
- **`Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/asa_adgroup_daily_usd_MA_2026-06-01_2026-07-04.csv`: date, campaignId, campaignName, adGroupId, adGroupName, market, loai_campaign, impressions … (+4 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Product Performance Metrics/`** — mẫu `Product Performance Metrics/2025/AA_productPerf_daily_2025.csv`: Date, Market, Platform, R1 Rate1, R7 Rate1, R30 Rate1, New User1, DAU1 … (+8 cột)
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/audusd_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Metrics/art/`** — mẫu `Raw Data/Market Metrics/art/2025/AppTweak/at_iaps_6744361460-1183717726_us-gb-ca_2025-09-01_2026-09-24.csv`: application_id, store, country, language, iap_rank, store_iap_id, name, subscription_family … (+11 cột)
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/research_voice/art/`** — mẫu `Raw Data/Social Data/research_voice/art/art_coloring_voice_20260925/crawl_stats_by_query.csv`: language, subreddit, query, pages, raw_posts, http_errors
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count
- **`Reviews/`** — mẫu `Reviews/asc_reviews_AA_2025-04-01_2026-09-21.csv`: ma_san_pham, review_id, territory, rating, tieu_de, noi_dung, nguoi_viet, ngay
- **`Social Data/`** — mẫu `Social Data/Graph Voice/competitor_media_20261103.csv`: competitor, ig_username, media_id, created_time, media_type, media_product_type, permalink, caption … (+4 cột)
- **`Stores/`** — mẫu `Stores/asc_lowstar_review_themes_20260916.csv`: rating, territory, date, theme, quote_excerpt
- **`UA/`** — mẫu `UA/ASO/App Store Connect/AppInfoLocalizations_iOS_ASC_2026-09-18.csv`: appinfo_state, locale, name, name_len, subtitle, subtitle_len

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
