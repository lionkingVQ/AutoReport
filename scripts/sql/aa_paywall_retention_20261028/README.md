# Tái lập số của hai KB AA: chuyển đổi mua theo paywall, giữ chân và hoạt động

**Hai script ở đây là mã dựng lại ngày 28/10/2026 để tái lập.** Các đoạn Python đọc CSV mà phiên phân tích ngày 28/10/2026
dùng để dựng số của `products/AA/knowledge-base/insights/paywall-conversion.md` và `retention-and-activity.md` không được lưu.
Mỗi script viết lại đúng các phép tính đó: chỉ đọc CSV đã trích sẵn (không truy vấn BigQuery), tự so với số KB (bảng `EXPECT`
đầu file; "khớp" = bằng nhau sau khi làm tròn đúng số chữ số thập phân KB ghi) rồi in bảng `mục KB | chỉ tiêu | tính lại | KB | khớp?`.
Thoát mã 1 nếu có số lệch. Python 3, chỉ thư viện chuẩn.

## Chạy script (từ gốc repo)
```
python -X utf8 scripts/sql/aa_paywall_retention_20261028/recalc_paywall_conversion.py
python -X utf8 scripts/sql/aa_paywall_retention_20261028/recalc_retention_activity.py --bi-git-ref cc69dc9f
```
`--bi-git-ref`: KB đối chiếu Power BI bằng bản commit `cc69dc9f` của `AA_productPerf_daily_2026.csv`; bỏ cờ thì đọc file trên đĩa (đã được kéo mới hơn).

## Con số trong KB → SQL → CSV → hàm tính lại
CSV nằm trong `products/AA/Raw Data/GA4/adhoc/` (gọi tắt `adhoc/`) trừ khi ghi khác.

| Con số trong KB | SQL sinh CSV | CSV đầu ra | Hàm tính lại |
|---|---|---|---|
| paywall: CR theo `paywall_source` (204.672 lượt xem, 577 mua, 0,28%), theo `type` | `scripts/sql/aa_paywall_cr_by_source.sql` | `adhoc/paywall_cr_by_source_AA_2026-08-06_2026-10-04.csv` | `recalc_paywall_conversion.py`: `tinh_cr_theo_nguon`, `tinh_theo_type` |
| paywall: lượt mua không nguồn (61/610; gán lại 28, giữ 33; 549/549) | `scripts/sql/aa_paywall_unsourced_payments.sql` | `adhoc/paywall_unsourced_payments_AA_2026-08-06_2026-10-04.csv` | `tinh_mua_khong_nguon` (luật gán lại còn dùng trong `tinh_cr_theo_nguon`) |
| paywall: lượt xem trước khi mua lần đầu (561 người; 2,0; 5,6) | `scripts/sql/aa_paywall_views_before_purchase.sql` | `adhoc/paywall_views_before_purchase_AA_2026-08-06_2026-10-04.csv` | `tinh_luot_xem_truoc_khi_mua` |
| paywall `app_bar`: mở lại ≤1 giây 41,4%, phần còn lại 58,6%, `o_pay_7d` | `scripts/sql/aa_paywall_prepath_features.sql` | `adhoc/paywall_prepath_features_AA_2026-08-23_2026-09-29.csv.gz` | `doc_prepath`, `tinh_appbar_mo_lai_nhanh`, `tinh_appbar_phan_con_lai`, `tinh_appbar_ket_qua_7_ngay` |
| paywall `app_bar`: theo loại máy (iPad 37,8%…) và bản app | `scripts/sql/aa_paywall_appbar_device.sql` | `adhoc/paywall_appbar_device_AA_2026-08-23_2026-09-29.csv.gz` | `doc_thiet_bi` + `tinh_appbar_mo_lai_nhanh` |
| paywall: `paywall_exit_click` mang `unknown` (1.997/97.999) | `scripts/sql/aa_event_param_values.sql` (registry `aa_ga4_event_param_values`) | `adhoc/ga4_event_param_values_AA_2026-09-01_2026-09-30.csv` | `tinh_exit_unknown` |
| retention: D1 iOS cohort 23/09–17/10 (9.626; 23,9%), lát cắt, z, kiểm kỳ chồng | `scripts/sql/aa_retention_d1_ios_daily.sql` (registry `aa_ga4_retention_d1_ios_daily`) | `adhoc/ga4_retention_d1_ios_daily_AA_2026-09-23_2026-10-18.csv`; cohort 15–22/09 từ `adhoc/…_2026-09-15_2026-10-12.csv` (cùng SQL, kỳ cũ) | `recalc_retention_activity.py`: `tinh_retention_d1_ios`, `tinh_kiem_chong` |
| retention: đối chiếu Power BI `R1 Rate1` (24,6% so 23,9%) | không có SQL (file Power BI) | `Product Performance Metrics/2026/AA_productPerf_daily_2026.csv` | `tinh_doi_chieu_power_bi` |
| WAU/DAU 09–10/2026 (WAU đỉnh 10.455 → 8.463), user mới Indonesia | `scripts/sql/aa_active_users_by_country.sql` (registry `aa_ga4_active_users_by_country`) | `adhoc/ga4_active_users_by_country_AA_2026-09-01_2026-10-12.csv` | `tinh_wau_dau` |
| Google Ads Indonesia (chi 3,12 triệu, 3.757 lượt cài; chiến dịch 19/10) | không có SQL (file chi tiêu quảng cáo) | `UA/Paid Ads/Cleaned/paid_ads_AA_gg_cleaned.csv`; `UA/Paid Ads/Google Ads/google_ads_adgroup_network_daily_*_AA_2026-10-01_2026-10-25.csv` | `tinh_chien_dich_google_ads` |

## Chạy lại SQL (BigQuery tính tiền theo byte quét; chỉ khi cần kéo lại CSV)
Hai câu đã khai trong `config/bq_query_registry.json` (cửa sổ ngày nằm cứng trong SQL; thêm `--dry-run` để chỉ ước dung lượng):
```
python scripts/bq_extract.py --product AA --only aa_ga4_retention_d1_ios_daily --period 2026-09-23:2026-10-18    # ≈2,2 GiB
python scripts/bq_extract.py --product AA --only aa_ga4_active_users_by_country --period 2026-09-01:2026-10-12   # ≈4,3 GiB
```
Năm SQL paywall là truy vấn một lần, chưa khai registry: chạy thẳng `ga4_bq_query.py` (cổng chi phí sẽ hỏi duyệt vì không qua registry):
```
python scripts/ga4_bq_query.py --product AA --sql-file scripts/sql/aa_paywall_cr_by_source.sql --dry-run
python scripts/ga4_bq_query.py --product AA --sql-file scripts/sql/aa_paywall_cr_by_source.sql --max-gb 20 --max-rows 200 --out "products/AA/Raw Data/GA4/adhoc/paywall_cr_by_source_AA_2026-08-06_2026-10-04.csv"
```
Hai câu CR (`aa_paywall_cr_by_source`, `aa_paywall_unsourced_payments`) quét ≈16 GiB mỗi câu (≈0,10 USD) nên cần `--max-gb 20`. Ba câu còn lại KB không ghi
dung lượng: `--dry-run` trước, `--max-rows` đủ lớn (views_before_purchase 610 dòng; appbar_device 4.970; prepath 133.548), rồi nén `.csv` thành `.csv.gz`
bằng `python -m gzip <file>` (script đọc cả hai dạng). **Hạn 60 ngày:** bảng GA4 trên BigQuery chỉ giữ 60 ngày (chú thích đầu `aa_active_users_by_country.sql`),
nên tới 28/10/2026 các ngày trước ≈29/08 có thể đã mất: CSV trong repo là bản duy nhất của kỳ 06/08–04/10 và 23/08–29/09, đừng ghi đè bằng bản kéo hụt đầu kỳ.

## Nằm ngoài phạm vi (không dựng ở đây)
- Mục "Người trả tiền dùng app nhiều hay ít (`user_type = premium`, GA4 09/2026)" của retention-and-activity.md: cần dữ liệu cấp user của GA4, chưa có bản trích trong repo.
- Số "theo ghi chú phiên" về DB admin trong paywall-conversion.md (698 dòng mua; iOS 627, Android 71; 552 lần mua đầu): cần DB admin, không có trong CSV.
- "7,1 nghìn" của giao diện GA4 (WAU 7 ngày) và chuỗi `screen_view` trước `app_bar` theo ghi chú 01/10/2026 (file `prepath` không có event `screen_view`).
- 40,0% và 95,1% của báo cáo onboarding 02/10 (tập lượt khác); dung lượng quét BigQuery (≈2,2 / 4,3 / 16 GiB) chỉ tái lập bằng `--dry-run`.

## Lệch giữa mã và KB khi dựng lại (28/10/2026; script in lại mỗi lần chạy)
- `o_pay_7d` Android: KB 0,9% (10/1.179) và 1,3% (17/1.363); tính lại 0,8% và 1,2% (số KB chỉ ra nếu làm tròn hai bước: 0,85→0,9 và 1,25→1,3).
- Chiến dịch Indonesia 19/10: KB ghi 407 lượt cài ngày 20/10; đó là ID 242 + VN 165 (lọc theo hậu tố `huonglnq_19/10` dính cả `VN_AA_and_huonglnq_19/10`).
- Power BI: file trên đĩa đã kéo tới 25/10 nên cohort BI 9.637 (KB 9.636) và lệch tối đa 6 user/ngày (KB 5); khớp khi dùng `--bi-git-ref cc69dc9f`.
- `paid_ads_AA_gg_cleaned.csv` có khối ký tự hỏng giữa file (64 dòng không đọc được); script bỏ khối đó, các dòng Indonesia 09–10/2026 không bị ảnh hưởng.
