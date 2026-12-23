# Data Notes — Data Registry (sinh tự động)

> **Cập nhật:** 09/09/2026 | **Sản phẩm:** PA | **Nguồn:** `python scripts/data_registry_scan.py` quét thẳng `products/PA/Raw Data/`
> Bảng này **sinh ra từ đĩa**, không viết tay. CLAUDE.md §Data Registry chỉ giữ câu mệnh lệnh và trỏ về đây — bảng viết tay từng lệch thực tế và đẻ ra "Data Gap" giả (skill kết luận không-có-data cho thứ đang nằm sẵn).
> Chạy lại sau mỗi lần nhận data mới. Kiểm lệch: `python scripts/data_registry_scan.py --check`.
> `--check` **cố ý bỏ qua** cột *Dung lượng* và *File mới nhất*: hai cột đó đổi theo MÁY (dung lượng theo CRLF↔LF, file mới nhất theo `mtime` mà git không giữ) nên so nguyên văn sẽ đỏ sau mỗi lượt `git pull`. Cổng chỉ gác phần tái lập được: thư mục, số file, định dạng, năm có data.

---

## Thư mục dữ liệu

| Thư mục | File | Dung lượng | Định dạng | Năm có data | File mới nhất |
|---|---:|---:|---|---|---|
| `docs/` | 77 | 1.2 MB | md (73), html (3), js (1) | 2026 | 2026-08-25 |
| `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/` | 118 | 103.2 MB | csv (118) | 2025, 2026 | 2026-09-07 |
| `Raw Data/FX/` | 5 | 141 KB | csv (5) | — | 2026-09-07 |
| `Raw Data/Market Metrics/multi/` | 8 | 47 KB | csv (4), json (4) | 2026 | 2026-09-05 |
| `Raw Data/Market Trends/` | 68 | 9.6 MB | md (54), csv (12), txt (2) | 2026 | 2026-09-09 |
| `Raw Data/Social Data/google_trends/` | 3 | 74 KB | csv (3) | — | 2026-09-08 |
| `Raw Data/Social Data/reddit/` | 18 | 9.0 MB | csv (13), md (5) | 2025 | 2026-08-24 |
| `Raw Data/Social Data/x_trends/` | 2 | 1.6 MB | csv (2) | — | 2026-09-08 |
| `UA/` | 24 | 4.6 MB | png (17), (không đuôi) (7) | — | 2026-09-09 |

## File rời ở gốc `Raw Data/`

- `.gitkeep` (0 KB)

## Cột của file mẫu (để biết data có gì trước khi kết luận thiếu)

- **`Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/`** — mẫu `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_HA_MH_HC.csv`: app_code, adamId, market, campaignId, campaignName, campaignStatus, dailyBudget, adGroupId … (+14 cột)
- **`Raw Data/FX/`** — mẫu `Raw Data/FX/jpyidr_daily.csv`: date, base, quote, rate, source, fetched_at
- **`Raw Data/Market Metrics/multi/`** — mẫu `Raw Data/Market Metrics/multi/2026/AppTweak/at_aso_score_6793432787_tw_2026-09-05.csv`: application_id, country, language, pulled_at, metadata.description, metadata.title, metadata.subtitle, metadata.screenshots … (+22 cột)
- **`Raw Data/Market Trends/`** — mẫu `Raw Data/Market Trends/gdelt/gdelt_articles_20260821.csv`: market, source, source_detail, observed_at, date_utc, rank, item_raw, item_norm … (+12 cột)
- **`Raw Data/Social Data/google_trends/`** — mẫu `Raw Data/Social Data/google_trends/gt_interest_over_time.csv`: market, keyword, window, resolution, period_start, value, is_partial, scale_note … (+1 cột)
- **`Raw Data/Social Data/reddit/`** — mẫu `Raw Data/Social Data/reddit/reddit_anki_2025-10_2026-04.csv`: id, created_utc, created_date_utc, title, selftext, score, upvote_ratio, upvotes … (+12 cột)
- **`Raw Data/Social Data/x_trends/`** — mẫu `Raw Data/Social Data/x_trends/x_trends_daily.csv`: market, date_utc, trend_name, best_rank, hours_on_board, first_seen_utc, last_seen_utc, max_tweet_count

---

*Sinh bởi `scripts/data_registry_scan.py`. Sửa tay sẽ bị ghi đè ở lần chạy sau.*
