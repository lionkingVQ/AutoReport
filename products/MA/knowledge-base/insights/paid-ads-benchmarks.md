# Insights — Benchmark paid ads (tự sinh)

> **Cập nhật:** 02/08/2026 | **Nguồn:** `python scripts/paid_benchmarks_build.py --period 2026-01-01:2026-07-22`
> **TỰ SINH — sửa tay sẽ bị ghi đè.** Playbook trong `.claude/skills/ua-paid-ads-specialist/references/` chỉ mô tả PHƯƠNG PHÁP và trỏ về đây; số của từng dự án sống ở file này.
> Dự án: `MA` · kỳ đo: `2026-01-01:2026-07-22`

**Cách đọc:** dòng có `low_volume: true` là nhóm ít dữ liệu (dưới 2,000 impression hoặc dưới 7 ngày) — in cho đủ, KHÔNG dùng làm chuẩn chấm.

---

## Apple Search Ads (USD) — `asa_campaign_daily_usd_MA_2025-01-01_2026-07-22.csv`

| Nhóm campaign | Spend share | TTR | Install/Impr | CPA | Ngày | Ít dữ liệu |
|---|---:|---:|---:|---:|---:|:--:|
| Brand | 35.1% | 39.2% | 57.3% | 0.17 | 203 |  |
| Category | 25.2% | 8.5% | 5.6% | 0.73 | 203 |  |
| Other | 13.9% | 12.9% | 12.6% | 0.28 | 203 |  |
| Discovery | 13.1% | 11.4% | 9.4% | 0.45 | 203 |  |
| JLPT | 12.5% | 10.2% | 9.8% | 0.46 | 203 |  |
| Search | 0.1% | 12.5% | 20.5% | 0.10 | 203 | ⚠️ |

## Meta Ads (VND) — `paid_ads_fb_cleaned.csv`

| Thị trường × Nền tảng | Spend share | CPM | IPM | CPI | CTR | Ngày | Ít dữ liệu |
|---|---:|---:|---:|---:|---:|---:|:--:|
| TW × iOS | 47.4% | 64,553 | 5.74 | 11,247 | 1.96% | 203 |  |
| TW × Android | 28.9% | 46,458 | 7.73 | 6,013 | 1.00% | 203 |  |
| JP × iOS | 11.3% | 52,481 | 4.47 | 11,739 | 5.33% | 203 |  |
| ID × Android | 4.7% | 4,944 | 2.98 | 1,657 | 0.40% | 203 |  |
| JP × Android | 4.7% | 39,403 | 4.62 | 8,533 | 0.72% | 203 |  |
| VN × iOS | 3.1% | 19,293 | 2.92 | 6,609 | 5.25% | 203 |  |

## TikTok Ads

Chưa dựng bảng tự động cho TikTok: engine tách install / non-install theo objective và số hook/hold nằm ở file breakdown riêng. Chạy trực tiếp `python scripts/tiktok_ads_funnel_decomp.py --period <kỳ> --by-placement --by-objective` để lấy số cho kỳ cần, rồi cập nhật mục này.

## Google Ads

Kênh này CHƯA TỪNG có bảng đo thật — playbook chỉ có số ngành mượn. Dựng benchmark cho nó là việc PHÂN TÍCH MỚI (chọn chiều cắt, chốt định nghĩa install, đối chiếu số tài chính), không phải việc trích xuất. Chạy `python scripts/google_ads_funnel_decomp.py --period <kỳ> --by-network` và quyết định chiều cắt trước khi đưa vào đây.

---

*Mã kiểm: `fda6ee14fc02`. Sinh bởi `scripts/paid_benchmarks_build.py`.*
