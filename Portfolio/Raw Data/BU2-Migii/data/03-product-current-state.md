# Sản phẩm - Hiện trạng

> Data source: Migii Product BI (Power BI), Product Roadmap 2026, Báo cáo vận hành Product x Marketing. Period: FY 2025.

## Tính năng hiện có

### Migii JLPT (Star - 65.5% revenue)
| Tính năng | Mô tả ngắn | Usage | Feedback |
|-----------|------------|-------|----------|
| Bộ đề thi JLPT N1-N5 | Đề thi thực hành theo format JLPT | Core feature | Tốt |
| Lộ trình ôn thi | Study plan theo level và thời gian | Cao | Tốt |
| Từ vựng & Ngữ pháp | Flashcard, bài tập | Cao | Trung bình |
| Thi thử | Mock test có chấm điểm | Cao | Tốt |
| Tracking Dashboard | Theo dõi tiến độ học | Đang phát triển (Q1 2026) | Chưa có |

### Migii TOPIK (Question Mark - 19.7% revenue)
| Tính năng | Mô tả ngắn | Usage | Feedback |
|-----------|------------|-------|----------|
| Bộ đề TOPIK I-II | Đề thi thực hành | Core feature | Tốt |
| EPS TOPIK | Module cho lao động XKLĐ | Đang mở rộng | Trung bình |
| Từ vựng tiếng Hàn | Flashcard theo chủ đề | Trung bình | Trung bình |

### Migii HSK (Question Mark - 12.5% revenue)
| Tính năng | Mô tả ngắn | Usage | Feedback |
|-----------|------------|-------|----------|
| Bộ đề HSK 1-6 | Đề thi theo format HSK | Core feature | Trung bình |
| HSK 3.0 | Format mới HSK (đang phát triển Q1 2026) | Chưa launch | N/A |
| AI Chatbot + HSKK | AI luyện speaking (đang phát triển) | Chưa launch | N/A |

### Migii TOEIC (Dog - 2.3% revenue)
| Tính năng | Mô tả ngắn | Usage | Feedback |
|-----------|------------|-------|----------|
| Bộ đề TOEIC | Đề thi Listening & Reading | Thấp | Trung bình |

## Product Metrics (FY 2025 trung bình)

### Theo Platform
| Metric | Android | iOS | Web |
|--------|---------|-----|-----|
| MAU | 195K | 147K | 97K |
| DAU/MAU | 6.4% | 7.2% | N/A |
| Retention D1 | 18.1% | 22.4% | 3.9% |
| Retention D7 | 4.8% | 6.5% | 1.2% |
| Retention D30 | **1.6%** | **2.4%** | N/A |
| Session duration (avg) | 10.5 phút | **14.9 phút** | 4.3 phút |
| CR (Free → Paid) | 0.93% | **2.40%** | N/A |
| ARPU | 640K | 693K | **710K** |
| App store rating | ~4.5 | ~4.6 | N/A |

### Theo Sản phẩm (Android)
| Metric | JLPT | TOPIK | HSK | TOEIC |
|--------|------|-------|-----|-------|
| CR tổng | 1.02% | 0.80% | 0.76% | 0.45% |
| ARPU | 604K | **797K** | 676K | 639K |
| LTV/CAC | 3.21 | 1.36 | 1.58 | N/A |
| ME/RE | ~14% | 55% | **94.5%** | N/A |

### Theo Sản phẩm (iOS)
| Metric | JLPT | TOPIK | HSK | TOEIC |
|--------|------|-------|-----|-------|
| CR tổng | **3.50%** | 1.80% | 1.19% | 1.54% |
| ARPU | 693K | **830K** | 676K | 686K |
| LTV/CAC | 3.29 | 2.20 | 1.89 | N/A |

## PMF Signals (Product-Market Fit)

- **Người dùng có quay lại không?** D1 Retention 18-22% (OK cho education app). D30 chỉ 1.6-2.4% (thấp, cần cải thiện).
- **Có ai nói "tôi sẽ rất thất vọng nếu không dùng được nữa"?** Chưa có data survey chính thức. Nhưng rating 4.5-4.6 sao cho thấy satisfaction cao.
- **Có word-of-mouth không?** Organic chiếm 60% users Android. Affiliate bùng nổ (0 → 200M/tháng). Cho thấy WoM tốt.
- **Người dùng có dùng đúng cách mình thiết kế?** Session 10-15 phút phù hợp cho luyện thi. iOS users engaged hơn (14.9 phút).

**PMF mạnh nhất**: Migii JLPT (Star, LTV/CAC >3, organic 60%)
**PMF cần cải thiện**: Migii HSK (ME/RE 94.5%, LTV/CAC <2)
**Chưa có PMF**: Migii Skool (12 đơn cả năm)

## Vấn đề lớn nhất hiện tại

1. **D30 Retention cực thấp (1.6% Android, 2.4% iOS)**: Mất user sau 30 ngày. Impact: Revenue bị giới hạn bởi new user acquisition thay vì retained base.
2. **HSK unit economics rất yếu (ME/RE 94.5%)**: Marketing cost gần bằng revenue trên Android. Impact: HSK không thể scale profitable.
3. **Web platform lỗ (LTV/CAC 1.55, PE/RE >100%)**: Web có ARPU cao nhất nhưng chi phí vượt revenue. Impact: Kéo tổng margin xuống.
4. **Organic users giảm 30%**: Từ 80K xuống 56K/tháng trên Android. Impact: Tăng phụ thuộc vào paid acquisition.
5. **VN CR thấp nhất (0.67% Android)**: Thị trường lớn nhất nhưng conversion rate thấp nhất. Impact: Under-monetized.

## Tính năng đang yêu cầu nhiều nhất (từ review mining đối thủ + roadmap)

1. **AI-powered features** (AI dự đoán điểm, AI tutor, AI speaking partner): Gap lớn nhất trong niche, đối thủ đang tích hợp
2. **Speaking & Writing practice**: Thiếu hoàn toàn, users phải dùng app khác
3. **Gamification** (Leaderboard, daily mission, streak): Retention quá thấp, cần incentive quay lại
4. **Community features**: Biến học thành social experience
5. **Micro Learning** (bài học ngắn 5-10 phút): Phù hợp mobile, tăng frequency

## Product Roadmap 2026 (Tóm tắt)

### JLPT (Mục tiêu: +35% revenue, TW +160%, KR +300%)
- Q1: AI dự đoán điểm, Tracking Dashboard, Free Trial Mỹ, Bộ đề JLCT, Cải thiện audio/bản dịch TW & KR
- Q2: Nâng cao gói premium, Thi thử online cạnh tranh, Đề dự đoán
- Q3: Micro Learning, Mini Test + Daily Mission, Từ vựng theo chủ đề
- Q4: Thêm đề thi premium, Event cuối năm

### HSK (Mục tiêu: x2.7 revenue)
- Q1: HSK 3.0, HSKK, AI Chatbot + AI HSKK
- Q2: AI Companion, Đấu trường HSK
- Q3: Dashboard + phân tích đánh giá chuyên sâu
- Q4: Module cá nhân hóa vào AI Companion

### TOPIK (Mục tiêu: +30% revenue)
- Q1: Tối ưu lộ trình ôn và thi, Micro Learning cho EPS
- Q2: Gamification (Leaderboard), Đấu trường TOPIK
- Q3: Tính năng cộng đồng, AI biên phiên dịch + đề dự đoán
- Q4: Gắn nhãn + QC nội dung tiếng Anh

## Tech Stack hiện tại
- **Frontend**: Chưa có data chi tiết
- **Backend**: Chưa có data chi tiết
- **Database**: Chưa có data chi tiết
- **Infrastructure**: Multi-platform (Android native, iOS native, Web app)
- **Tech debt lớn**: Web retention cực thấp (D1: 3.9%) có thể do tech issues

## Ghi chú thêm
- iOS là platform hiệu quả nhất: CR gấp 2-3x Android, session dài hơn, retention tốt hơn
- Onboarding CR Android đã cải thiện mạnh (0.47% T3 → 78.5% T12) - momentum tốt
- Taiwan có CR iOS cao nhất (5.52%) - sản phẩm rất fit thị trường này
- South Korea có LTV/CAC Android cao nhất (5.54x) - unit economics xuất sắc
- Retention features (Micro Learning, Daily Mission) bị đặt quá muộn (Q3) trong roadmap - nên đẩy lên Q1

## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Strategy alignment
- [[reports/product/2025-product-health-user-insights.md]] — Product health & user insights
- [[data/05-customer-feedback.md]] — Customer feedback bổ sung product view
- [[data/02-market-and-competitors.md]] — Competitive context cho product decisions
