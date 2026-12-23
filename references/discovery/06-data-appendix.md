# 6. PHỤ LỤC DỮ LIỆU

> **Loại:** Discovery
> **Cập nhật:** 05/04/2026 | **Nguồn:** Dữ liệu nội bộ Mazii

---

## 6.1 Nguồn dữ liệu sử dụng

### Dữ liệu nội bộ Mazii

| Nguồn | Đường dẫn | Mô tả |
|-------|-----------|-------|
| Business Metrics 2025 | `Raw Data/Business Metrics/2025/` | 19 files Excel: Revenue, Users, Marketing, CPI, CAC, LTV, ARPU theo country × platform |
| Market Share 2025 | `Raw Data/Market Metrics/2025/Market Share/` | 10 CSV files: Downloads, revenue by app, market share cho 5 markets × 2 platforms |
| Keyword Ranking 2025 | `Raw Data/Market Metrics/2025/kw Ranking/` | 4 CSV files: App Store keyword rankings cho ID, JP, TW, VN |
| Keyword Volume 2025 | `Raw Data/Market Metrics/2025/kw Volume/` | 5 CSV files: Monthly search volumes cho ID, JP, TW, US, VN |
| Traffic Keywords | `Raw Data/Traffic từ khoá.xlsx` | Dữ liệu traffic từ khóa |
| Competitor Data | `Raw Data/Mazii - Đối thủ cạnh tranh.xlsx` | Phân tích chi tiết đối thủ cạnh tranh |
| User Interviews TW&VN | `Raw Data/Mazii - Dữ liệu phỏng vấn - TW&VN.xlsx` | Phỏng vấn định tính người dùng Đài Loan & Việt Nam |
| User Interviews Indonesia | `Raw Data/Phỏng vấn user Indonesia.xlsx` | Phỏng vấn định tính người dùng Indonesia |
| Qualitative Interview - Search | `Raw Data/Mazii_Phỏng vấn định tính_Tính năng tra cứu.xlsx` | Deep dive tính năng tra cứu |
| In-app Survey | `Raw Data/inapp_survey_from_2025.csv` | 10,795 responses từ in-app survey |
| Retention Data | `Raw Data/Product Performance Metrics/Retention_*.csv/.xlsx` | Retention D1/D7/D30 theo country, platform |
| Demographics | `Raw Data/Product Performance Metrics/Thông_tin_chi_tiết_về_nhân_khẩu_học_*.csv` | Tuổi, giới tính, quốc gia |
| Events Data | `Raw Data/Product Performance Metrics/Events_Event_name_by_platform.csv` | Feature usage analytics |
| IAP Data | `Raw Data/Product Performance Metrics/In-app_purchases_Product_ID.csv` | In-app purchase transactions |
| App Reviews | `Raw Data/Product Performance Metrics/app-reviews.xlsx` | App store reviews analysis |
| Industry Research | `Raw Data/Product Performance Metrics/Nghiên cứu ngành tiếng Nhật.xlsx` | Japanese language industry research |
| 2026 Plan | `Raw Data/Product Performance Metrics/Kế hoạch 2026 - SanDK.xlsx` | Strategic plan for 2026 |
| Brand Guidelines | `references/product-info/brand-guideline.md` | Brand identity, mascot, features list, **định vị chiến lược theo thị trường (cập nhật 04/2026)** |
| Event Tracking Plan | `Raw Data/Product Performance Metrics/[Mazii] Event Tracking.xlsx` | **~112 events, 23 sheets. Ưu tiên sheet "Event (Update UIUX - CR2)" — bản mới nhất theo UI/UX redesign. Bao gồm: Onboarding, Home, Paywall, Profile, Settings, Campaign flows. Naming: `{Screen}Scr_{Action}_{Detail}`** |
| Knowledge Base | `knowledge-base/` | Existing insights, strategy, data notes. Bao gồm `product/event-tracking.md` (index event tracking) |
| Brand Positioning Report | `Reports/brand-positioning-evaluation-2025.md` | Comprehensive positioning analysis |

### Nguồn dữ liệu bên ngoài

| Nguồn | URL | Dữ liệu lấy |
|-------|-----|-------------|
| Japan Foundation Survey 2024 | jpf.go.jp/e/project/japanese/survey/result/ | Số người học tiếng Nhật toàn cầu, phân bổ theo quốc gia |
| JLPT Statistics | jlpt.jp/e/statistics/ | Số thí sinh JLPT, phân bổ địa lý |
| Japan Immigration Services Agency | nippon.com, japantimes.co.jp | Foreign residents in Japan, foreign workers statistics |
| 360iResearch | 360iresearch.com | Online Japanese Learning Platform Market Size |
| Business of Apps | businessofapps.com | Language Learning Revenue & Usage Statistics |
| Preply Language Report | preply.com | Global language learning trends |
| Duolingo Language Report 2025 | blog.duolingo.com | Popular languages, growth trends |
| JICA Research | amro-asia.org | Japan labor shortage projections |
| Statista | statista.com | Language learning apps market data |
| Various market research firms | gminsights.com, mordorintelligence.com | Market size forecasts, CAGR projections |

---

## 6.2 Bảng số liệu tổng hợp

### Revenue by Market (2025 Annual)

| Market | Revenue (VND) | % Total | Revenue (USD est.) |
|--------|-------------|---------|-------------------|
| Japan | 13.57B | 60.1% | ~$540K |
| Vietnam | 3.93B | 17.4% | ~$157K |
| Taiwan | 2.07B | 9.2% | ~$83K |
| Other | 1.36B | 6.0% | ~$54K |
| Indonesia | 1.14B | 5.1% | ~$46K |
| USA | 508M | 2.2% | ~$20K |
| **Total** | **22.58B** | **100%** | **~$900K** |

### Revenue by Platform (2025 Annual)

| Platform | Revenue (VND) | % Total | Users | % Users |
|----------|-------------|---------|-------|---------|
| iOS | 13.64B | 60.4% | 333K | 29.5% |
| Android | 7.56B | 33.5% | 799K | 70.5% |
| Web | 1.38B | 6.1% | N/A | N/A |

### Revenue by Source (2025 Annual)

| Source | % Revenue |
|--------|----------|
| IAP (In-App Purchase) | 28.5% |
| Ads (AdMob) | 35.5% |
| Other (Transfer, Web, etc.) | 36.0% |

### Keyword Search Volume (Monthly Average 2025)

| Keyword | VN | ID | JP | TW | US |
|---------|----|----|----|----|-----|
| "Mazii" (brand) | 49,500 | 3,600 | - | - | - |
| "Từ điển tiếng Nhật" / equivalent | 1,600 | 33,100 | - | - | - |
| "JLPT" / equivalent | - | 9,900 | - | - | - |

### IAP Revenue by Country (03-04/2026)

| Country | Revenue | Avg/Purchase | Transactions |
|---------|---------|-------------|-------------|
| Japan | $6,243 | $22.06 | 283 |
| Taiwan | $4,242 | $26.85 | 158 |
| USA | $636 | $28.89 | 22 |
| Vietnam | $635 | $18.13 | 35 |
| Hong Kong | $439 | $19.09 | 23 |
| Thailand | $347 | $20.39 | 17 |
| South Korea | $294 | $18.35 | 16 |
| Indonesia | $196 | $9.33 | 21 |
| **Total** | **$13,372** | | **589** |

### Retention Benchmarks by Market & Platform

| Market | Platform | D1 | D7 | D30 |
|--------|----------|-----|-----|------|
| Japan | Android | 28.1% | 11.9% | 11.3% |
| Japan | iOS | High | High | ~15% |
| Vietnam | Android | 26.1% | 14.1% | 9.4% |
| Indonesia | Android | 18.4% | 3.8% | 2.9% |
| Taiwan | Android | 16.8% | 5.2% | 2.8% |
| USA | All | ~18% | ~10% | 15.4% |
| South Korea | Android | 38.9% | 10.0% | - |

### Stage 2 Readiness Matrix

| Criteria | Target | VN | ID | JP | TW | US |
|----------|--------|----|----|----|----|-----|
| Dict DL >80% | ✓ | 97.4% ✅ | 89.6% ✅ | 56.4% ❌ | 56.7% ❌ | 44.2% ❌ |
| Organic >60% | ✓ | 69.2% ✅ | 46.4% ❌ | 58.3% ❌ | 45.9% ❌ | 56.2% ❌ |
| Market DL >20% | ✓ | 29.3% ✅ | 18.5% ❌ | 18.8% ❌ | 19.1% ❌ | 2.8% ❌ |
| KW #1 >70% | ✓ | 89% ✅ | 50% ❌ | 33% ❌ | 40% ❌ | N/A |
| R1 >20% | ✓ | 23.5% ✅ | 21.6% ✅ | 25.3% ✅ | 15.3% ❌ | 18.2% ❌ |
| Rating >4.0 | ✓ | 4.19 ✅ | 4.57 ✅ | ~4.2 ✅ | 4.24 ✅ | 4.22 ✅ |
| **Score** | **6/6** | **6/6** | **3/6** | **2/6** | **1/6** | **1/6** |

---

## 6.3 Glossary — Thuật ngữ

| Thuật ngữ | Giải thích |
|-----------|-----------|
| **RPD** | Revenue Per Download — doanh thu trung bình trên mỗi lượt tải |
| **CPI** | Cost Per Install — chi phí cho mỗi lượt cài đặt |
| **CAC** | Customer Acquisition Cost — chi phí để có 1 khách hàng trả tiền |
| **CR** | Conversion Rate — tỷ lệ chuyển đổi từ free sang paid |
| **ARPU** | Average Revenue Per User — doanh thu trung bình trên mỗi user |
| **ARPPU** | Average Revenue Per Paying User — doanh thu trung bình trên mỗi user trả tiền |
| **Me/Re** | Marketing Spend / Revenue ratio — tỷ lệ chi marketing trên doanh thu |
| **D1/D7/D30** | Day 1/7/30 Retention — tỷ lệ users quay lại sau 1/7/30 ngày |
| **ASO** | App Store Optimization — tối ưu hóa xuất hiện trên App Store |
| **SSW** | Specified Skilled Worker — visa lao động kỹ năng đặc biệt tại Nhật |
| **ESD** | Employment for Skill Development — visa thay thế Technical Intern Training |
| **XKLĐ** | Xuất khẩu lao động — chương trình đưa lao động đi nước ngoài |
| **JLPT** | Japanese-Language Proficiency Test — kỳ thi năng lực tiếng Nhật |
| **Stage 1** | "Super Japanese Dictionary" positioning — phase penetration |
| **Stage 2** | "Trusted Japanese Language Companion" positioning — phase conversion |
| **JPC** | Japanese Popular Culture — văn hóa đại chúng Nhật Bản (anime, manga, etc.) |
| **CR2** | "Event (Update UIUX - CR2)" — sheet event tracking mới nhất trong file [Mazii] Event Tracking.xlsx, theo UI/UX redesign |
| **D0 Activation Rate** | % New Users có ≥3 tra cứu (`DictScr_Query_Submit`) tại ngày đầu tiên — North Star Metric 2026 |
| **Event Property** | Thuộc tính gắn với event, mô tả chi tiết hành vi (ví dụ: `type` = loại paywall, `language` = ngôn ngữ app) |

---

*Báo cáo này được tổng hợp vào ngày 05/04/2026, cập nhật lần cuối 15/04/2026 (bổ sung Event Tracking CR2 + Brand Guideline 04/2026). Dựa trên dữ liệu nội bộ Mazii và nghiên cứu thị trường bên ngoài. Các dự báo thị trường dựa trên báo cáo của các tổ chức nghiên cứu uy tín nhưng có thể thay đổi theo điều kiện thực tế.*
