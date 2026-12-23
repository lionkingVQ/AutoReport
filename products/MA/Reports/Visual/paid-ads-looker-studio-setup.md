# Looker Studio Setup — Paid Ads W1+W2 Apr 2026

Hướng dẫn build Looker Studio dashboard từ data source đã chuẩn bị sẵn.

> **Lưu ý:** Claude không thể tự publish lên Looker Studio. File này cung cấp (1) data source CSV sạch đã aggregate, (2) schema documentation, (3) step-by-step build guide. Anh Trung làm theo để build dashboard rồi paste link vào mục **"Dashboard URL"** ở cuối file.

---

## 📎 Dashboard URL

> **Paste link Looker Studio vào đây sau khi build xong:**

```
[ CHƯA CÓ — PENDING BUILD ]
```

---

## 1. Data Source

| Field | Value |
|---|---|
| File | [paid-ads-looker-datasource.csv](paid-ads-looker-datasource.csv) |
| Rows | 659 |
| Date range | 2025-04-01 → 2026-04-12 |
| Granularity | Daily × Market × Platform × Channel × ASA_Bucket |
| Encoding | UTF-8 |
| Size | ~60 KB |

### Schema

| Column | Type | Description | Example |
|---|---|---|---|
| `Date` | Date | YYYY-MM-DD | 2026-04-01 |
| `Period` | Text | Period tag | `Apr_2026_Current` · `Mar_2026_PoP` · `Apr_2025_YoY` |
| `Week` | Text | Tuần (chỉ cho period current) | `W1` · `W2` · `None` |
| `Market` | Text | ISO-2 country code | JP, TW, VN, ID, US, HK, KR, TH, PH, GLOBAL... |
| `Platform` | Text | App platform | iOS · Android |
| `Channel` | Text | Paid ads channel | apple search ads · google ads · facebook ads · tiktok ads |
| `ASA_Bucket` | Text | Keyword bucket (chỉ cho ASA) | Brand · Category · Competitor · JLPT · Discovery · Other · N/A |
| `Spend_VND` | Number | Chi tiêu (VND) | 506872 |
| `Installs` | Number | Conversions | 111 |
| `Impressions` | Number | Lượt hiển thị | 181 |
| `Clicks` | Number | Lượt click | 110 |
| `CPI_VND` | Number | Cost per install (pre-calculated) | 4566 |
| `CTR` | Number | Click-through rate (decimal) | 0.6077 |
| `CPC_VND` | Number | Cost per click | 4608 |

> **Lưu ý:** CPI/CTR/CPC là daily values. Khi aggregate trong Looker, **tạo calculated field**:
> - `CPI_agg = SUM(Spend_VND) / SUM(Installs)`
> - `CTR_agg = SUM(Clicks) / SUM(Impressions)`
> - Không dùng AVG(CPI_VND) vì sẽ bias — daily CPI được weight sai khi average.

---

## 2. Upload Data Source vào Looker Studio

### Bước 1: Tạo Data Source
1. Mở https://lookerstudio.google.com/
2. Click **Create** → **Data source**
3. Chọn connector **File Upload** (hoặc **Google Sheets** nếu upload lên Drive trước)
4. Upload file `paid-ads-looker-datasource.csv`

### Bước 2: Configure Fields
Sau khi upload, check field types:

| Field | Type phải set | Ghi chú |
|---|---|---|
| Date | **Date** (YYYY-MM-DD) | Click icon 123 → Date |
| Period, Week, Market, Platform, Channel, ASA_Bucket | **Text** | Mặc định OK |
| Spend_VND, Installs, Impressions, Clicks, CPI_VND, CPC_VND | **Number** | Aggregation: SUM (trừ CPI/CPC) |
| CTR | **Number → Percent** | Aggregation: AVG (hoặc tạo calc field) |

### Bước 3: Tạo Calculated Fields (bắt buộc)

Click **Add a field** và tạo các calc field sau:

```
CPI_Calc = SUM(Spend_VND) / SUM(Installs)
CTR_Calc = SUM(Clicks) / SUM(Impressions)
CPC_Calc = SUM(Spend_VND) / SUM(Clicks)
Installs_Share = SUM(Installs) / SUM(Installs) OVER (ALL)
Spend_Share = SUM(Spend_VND) / SUM(Spend_VND) OVER (ALL)
```

### Bước 4: Lưu Data Source
Đặt tên: **`Mazii Paid Ads — Apr 2026`**. Click **Connect** → **Create Report**.

---

## 3. Dashboard Layout đề xuất

### Page 1: Overview

**Row 1 — Filter bar (Date range + Period + Market + Channel)**
- Date range control: default Apr 1-12, 2026
- Dropdown Period: default Apr_2026_Current
- Dropdown Market: multi-select (default all)
- Dropdown Channel: multi-select

**Row 2 — Scorecards (3 cards)**
| Scorecard | Metric | Comparison |
|---|---|---|
| Total Spend | SUM(Spend_VND) | vs Previous Period |
| Total Installs | SUM(Installs) | vs Previous Period |
| Blended CPI | CPI_Calc | vs Previous Period |

**Row 3 — Time series chart**
- Chart type: Combo chart
- X-axis: Date
- Y-axis 1 (bar): SUM(Spend_VND)
- Y-axis 2 (line): SUM(Installs)
- Filter: Period = Apr_2026_Current

**Row 4 — 2 columns**
- Left: **Pie chart** — Spend by Market (Dimension: Market, Metric: Spend_VND)
- Right: **Bar chart** — CPI by Market (Dimension: Market, Metric: CPI_Calc, Sort ASC)

**Row 5 — Stacked bar**
- Chart: 100% stacked bar
- Dimension: Period
- Breakdown: Channel
- Metric: SUM(Spend_VND)
- Shows channel mix evolution: Current vs PoP vs YoY

### Page 2: JP Deep Dive

**Row 1 — Filter:** Market = JP

**Row 2 — Scorecards JP**
- JP Spend, JP Installs, JP CPI (filtered to JP only)

**Row 3 — 2 columns**
- Left: **Bar chart** — JP Spend by Platform × Channel
  - Dimension: Channel, Breakdown: Platform
- Right: **Bar chart** — JP ASA by Bucket
  - Filter: Channel = apple search ads
  - Dimension: ASA_Bucket
  - Metric 1: Spend_VND (bar)
  - Metric 2: CPI_Calc (line on secondary axis)

**Row 4 — Table**
- Columns: Campaign bucket, Platform, Spend, Installs, CPI, CTR
- Filter: Market = JP
- Sort: Spend DESC

### Page 3: W1 vs W2 Comparison

**Row 1 — Filter:** Period = Apr_2026_Current

**Row 2 — Table**
- Rows: Market
- Pivot columns: Week (W1 vs W2)
- Metrics: Spend_VND, Installs, CPI_Calc
- Tính thêm calculated fields:
  - `Spend_Daily_W1 = SUM(Spend_VND WHERE Week='W1') / 7`
  - `Spend_Daily_W2 = SUM(Spend_VND WHERE Week='W2') / 5`
  - `Delta_Daily = (Spend_Daily_W2 - Spend_Daily_W1) / Spend_Daily_W1`

**Row 3 — Chart**
- Grouped bar chart: W1 daily avg vs W2 daily avg, split by Market

---

## 4. Brand Colors (copy vào Looker Theme)

Mazii brand palette — áp vào **Theme & Layout → Customize → Colors**:

| Element | Hex |
|---|---|
| Primary | `#1371E2` (Mazii Blue) |
| Secondary | `#D9362A` (Mazii Red) |
| Accent 1 | `#31CC66` (Green — positive) |
| Accent 2 | `#FFB700` (Yellow — warn) |
| Accent 3 | `#A252D5` (Purple) |
| Accent 4 | `#FF9BCB` (Pink) |
| Text | `#1B1B1A` |
| Background | `#FAFBFC` |

Font: **Montserrat** (có sẵn trong Looker font picker).

---

## 5. Filters & Controls cần thêm

Ở mỗi page, thêm các control sau trong **Insert → Control**:

- **Date range control** — default: Last 12 days
- **Drop-down list — Period** (values: Apr_2026_Current, Mar_2026_PoP, Apr_2025_YoY)
- **Drop-down list — Market** (multi-select)
- **Drop-down list — Channel** (multi-select)
- **Drop-down list — Platform** (iOS / Android)

---

## 6. Sharing

Sau khi build xong:

1. Click **Share** (góc phải trên)
2. Chọn **Anyone with the link** → **Viewer** (nếu share ra ngoài team)
3. Copy link → paste vào mục **"Dashboard URL"** ở đầu file này
4. Commit file vào git:
   ```bash
   git add Reports/Visual/paid-ads-looker-studio-setup.md
   git commit -m "Add Looker Studio link for paid ads W1-W2 Apr 2026"
   ```

---

## 7. Data Refresh Strategy

CSV là snapshot ngày **13/04/2026**. Để cập nhật dashboard hàng tuần:

**Option A — Manual refresh:**
1. Rerun filter script:
   ```bash
   python3 scripts/filter_data.py paid_ads 2026-04-01:2026-04-30
   python3 /tmp/looker_export.py  # re-export CSV
   ```
2. Upload CSV mới lên Looker → **Resource → Manage added data sources → Edit → Re-upload**

**Option B — Google Sheets live connect (recommended):**
1. Upload CSV lên Google Drive → Open with Google Sheets
2. Trong Looker, chuyển Data Source sang **Google Sheets connector** trỏ vào sheet đó
3. Update data bằng cách update sheet → Looker auto refresh (12h cache)

**Option C — BigQuery (nếu team có):**
- Push daily data vào BigQuery
- Looker query trực tiếp → real-time

---

## 8. Checklist trước khi submit

- [ ] Data source upload thành công, schema đúng types
- [ ] 3 calculated fields (CPI_Calc, CTR_Calc, CPC_Calc) đã tạo
- [ ] 3 pages (Overview / JP Deep Dive / W1 vs W2) đã build
- [ ] Brand colors + Montserrat font đã apply
- [ ] Filters + Date range control đã thêm mỗi page
- [ ] Share link đã generate (Viewer access)
- [ ] Link đã paste vào mục "Dashboard URL" ở đầu file
- [ ] Test dashboard trên mobile (Looker responsive)
- [ ] Commit file + share link cho Sếp

---

## Nguồn data & contact

- **Raw:** [Raw Data/UA/Paid Ads/Cleaned/paid_ads_all_cleaned.csv](../../Raw%20Data/UA/Paid%20Ads/Cleaned/paid_ads_all_cleaned.csv)
- **Filtered:** [Raw Data/_filtered/](../../Raw%20Data/_filtered/)
- **Clean data source (this dashboard):** [paid-ads-looker-datasource.csv](paid-ads-looker-datasource.csv)
- **Báo cáo gốc:** [Reports/UA/paid-ads-report-all-markets-w1w2-apr-2026.md](../UA/paid-ads-report-all-markets-w1w2-apr-2026.md)
- **HTML dashboard (standalone):** [paid-ads-w1w2-apr-2026.html](paid-ads-w1w2-apr-2026.html)
- **Yêu cầu bởi:** UA - TrungDT
- **Generated:** 2026-04-13

---

*Sau khi build xong Looker dashboard và paste link, file này coi như finalized và có thể nộp cho Sếp.*
