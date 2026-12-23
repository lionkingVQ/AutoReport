# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 16/11/2026 | **Sản phẩm:** 4U | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/4U/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `Business Metrics/` | 113 | 573 KB | csv (111), json (2) | 2026 | 2026-11-12 |
| `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/` | 7 | 12.8 MB | csv (6), md (1) | 2024, 2026 | 2026-10-01 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 150 | 112.3 MB | csv (150) | 2025, 2026 | 2026-11-16 |
| `Product Performance Metrics/` | 1 | 2 KB | json (1) | — | 2026-09-15 |
| `Raw Data/FX/` | 16 | 257 KB | csv (16) | — | 2026-11-16 |
| `Raw Data/Market Metrics/multi/` | 115 | 68.0 MB | md (80), json (23), csv (8), tsv (2) | 2024, 2025, 2026 | 2026-10-30 |
| `Raw Data/Market Trends/` | 93 | 29.2 MB | md (61), csv (30), txt (2) | 2026 | 2026-11-05 |
| `Raw Data/Social Data/google_trends/` | 3 | 924 KB | csv (3) | — | 2026-11-13 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `UA/` | 39 | 1.7 MB | csv (37), json (2) | 2024, 2025, 2026 | 2026-11-16 |

## File rời ở gốc `Raw Data/`

- `.gitkeep` (0 KB)
- `README.md` (2 KB)

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`Business Metrics/`** — mẫu `Business Metrics/2026/4U_busMetrics_CN_Adr_Q2_2026.csv`: Date, Re, IAP, Admob, Mobile, Web, Số đơn, ARPU … (+22 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/_archive_allorg/asa_adgroup_daily_usd_MA_2026-06-01_2026-07-04.csv`: date, campaignId, campaignName, adGroupId, adGroupName, market, loai_campaign, impressions … (+4 cột)
- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/audusd_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Metrics/multi/`** — mẫu `Raw Data/Market Metrics/multi/2026/AppTweak/at_aso_score_6793432787_tw_2026-09-05.csv`: application_id, country, language, pulled_at, metadata.description, metadata.title, metadata.subtitle, metadata.screenshots … (+22 cột)
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count
- **`UA/`** — mẫu `UA/Paid Ads/ASA/asa_change_history_19340890_4U_2026-05-28_2026-06-01.csv`: event_ts_utc, event_date, ad_account_id, product, map_basis, user_type, modified_by, transaction_id … (+15 cột)

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
