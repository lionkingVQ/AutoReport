# Positioning — Global

> **Valid until:** 30/06/2026 (review mỗi quý)
> **Last analyzed:** 08/04/2026 | Nguồn: Market Share data (Sensor Tower) + Business Metrics (internal)
> **File này là source of truth** cho positioning của Mazii. Các skill đọc file này thay vì tự phân tích lại.

## Core Positioning

- **Sản phẩm:** Mazii — từ điển & app học tiếng Nhật
- **Sứ mệnh:** Giúp mọi người chinh phục tiếng Nhật
- **Tầm nhìn 2030:** Hệ sinh thái tiếng Nhật số 1 thế giới
- **Định vị VN:** Bạn đồng hành tiếng Nhật tin cậy
- **Định vị quốc tế:** Super Japanese Dictionary

## Tổng quan vị thế per market

| Market | DL Share (iOS 2025) | Position | DL Rank | Trạng thái | Ưu tiên chiến lược |
|--------|---------------------|----------|---------|------------|---------------------|
| VN | ~50.3% | **Dominant** | #1 | Mature | Defense + monetization |
| JP | ~19.3% | **Contender** | #2 | Mature | Tối ưu hiệu suất |
| TW | ~19.7% | **Contender** | #2 | Growth | Mở rộng kênh thanh toán + tối ưu CPI |
| ID | ~16.6% | **Contender** | #1 | Growth | Tăng giá + scale volume |
| US/EN | [TBD] | [TBD] | [TBD] | GTM | Xây dựng brand + tối ưu CPI |

## Position Definitions

| Position | Share | UA Strategy | Ngân sách |
|----------|-------|-------------|-----------|
| **Challenger** | < 10% | Aggressive acquisition — mở channel, test creative, scale | Me/Re cao chấp nhận được |
| **Contender** | 10-30% | Growth-focused — optimize channel mix, efficiency | Me/Re < 50-60% |
| **Leader** | 30-50% | Selective growth — defend + grow segments chưa reach | Me/Re < 30% |
| **Dominant** | > 50% | Defense only — brand bids, ASO maintenance, shift budget sang market khác | Me/Re < 30% |

## Methodology

**Nguồn data:**
- Competitor downloads: `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_{market}_iOS_2025.csv` (Sensor Tower, 45-53 apps tracked per market)
- Mazii actual installs: `Raw Data/Business Metrics/MA_busMetrics_{market}_iOS_2025.xlsx` (internal — chính xác hơn)
- Formula: `Adjusted DL Share = Mazii BusMetrics Installs / (Competitor DL từ MktShare + Mazii BusMetrics Installs)`

**Giới hạn:**
- iOS App Store only — Android share chưa tính (VN, JP có thể cao hơn nếu tính cả Android)
- Market = category cạnh tranh trực tiếp (Japanese dict/learning apps), KHÔNG phải toàn bộ "Education"

## Quy tắc cập nhật

- **Tần suất:** Mỗi quý (hoặc khi có sự kiện lớn: đối thủ mới, thay đổi policy, Mazii ra feature lớn)
- **Ai cập nhật:** UA Leader hoặc Leadership
- **Trigger cập nhật sớm:** Download share thay đổi >5% so với lần đo trước, đối thủ mới vào top 5, Mazii launch thị trường mới

## Lịch sử thay đổi

| Ngày | Thay đổi | Nguồn |
|------|----------|-------|
| 08/04/2026 | Initial — tính share từ data: VN 50.3%, JP 19.3%, TW 19.7%, ID 16.6% | UA Leader phân tích Market Share + BusMetrics |
| 08/04/2026 | JP điều chỉnh từ Leader (ước lượng 25%) → Contender (thực tế 19.3%) | Data-driven correction |
