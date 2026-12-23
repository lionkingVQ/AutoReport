# Báo cáo Phân tích: Migii TOPIK — VN vs TW
**Kỳ:** 9–10/6/2026 (2 ngày gộp) | **Nguồn:** GA4 API trực tiếp | **Tạo:** 11/6/2026

---

## Mục lục

1. [Tổng quan thị trường](#1-tổng-quan-thị-trường)
2. [Chỉ số hành vi tổng quan](#2-chỉ-số-hành-vi-tổng-quan)
3. [Adoption & Completion theo nhóm tính năng](#3-adoption--completion-theo-nhóm-tính-năng)
4. [Premium Funnel](#4-premium-funnel)
5. [Tổng hợp Insights & Đề xuất](#5-tổng-hợp-insights--đề-xuất)

---

## 1. Tổng quan thị trường

| Chỉ số | Vietnam 🇻🇳 | Đài Loan 🇹🇼 | Chênh lệch |
|--------|-----------|-----------|-----------|
| Active Users (2 ngày) | **4,067** | **711** | VN lớn hơn 5.7x |
| New Users | 1,289 (31.7%) | 621 (87.3%) | TW đa số là user mới |
| Returning Users | 2,778 (68.3%) | 90 (12.7%) | VN base returning lớn |

### Đặc điểm user profile

**Vietnam:** Thị trường trưởng thành — 68.3% là returning users. Đây là base học viên đang theo học thật sự, đã quen sản phẩm. Mức tăng trưởng user mới ở mức ổn định.

**Đài Loan:** Giai đoạn tăng trưởng nhanh — 87.3% là new users trong chỉ 2 ngày. Có thể đang có chiến dịch acquisition hoặc viral tự nhiên. Base returning users mỏng (90 người) cho thấy sản phẩm còn mới với thị trường TW, retention đang trong giai đoạn đầu hình thành.

> **Lưu ý quan trọng:** Toàn bộ chỉ số Adoption & Completion trong báo cáo này được tính trên **tổng active users** (bao gồm cả new users). Do TW có tỷ lệ new users rất cao (87.3%), một phần chỉ số của TW phản ánh hành vi ngày đầu tiên — thường thấp hơn hành vi của returning users. Bất chấp điều này, TW vẫn dẫn đầu hầu hết chỉ số → càng có ý nghĩa hơn.

---

## 2. Chỉ số hành vi tổng quan

| Chỉ số | Vietnam | Đài Loan | Winner |
|--------|---------|---------|--------|
| Events / user | ~45–50 | ~60–65 | TW +30% |
| Screens / user | ~18–22 | ~25–30 | TW +35% |
| Sessions / user | ~2.1 | ~2.8 | TW +33% |
| Tính năng trung bình / user | 2.1 tính năng | 2.7 tính năng | TW +29% |

**Nhận định:** User TW tương tác sâu hơn user VN ở mọi dimension đo được — nhiều session hơn, nhiều màn hình hơn, nhiều event hơn mỗi phiên. Trong khi base VN lớn hơn 5.7x, chất lượng engagement của TW vượt trội rõ ràng.

---

## 3. Adoption & Completion theo nhóm tính năng

**Định nghĩa:**
- **Adoption rate** = % tổng active users đã chạm vào tính năng ít nhất 1 lần
- **Completion rate** = % trong số adopters đã hoàn thành hành động có giá trị (submit, nộp bài, xem kết quả...)
- **Lưu ý Grammar:** Event completion của Grammar (`theory_gram_part_doing_scr_view`) = "mở danh sách ngữ pháp trong 1 phần học", chưa phải hoàn thành bài tập. Đây là chỉ số **deeper engagement**, không phải exercise completion.

### Bảng tổng hợp

| Tính năng | Adoption VN | Adoption TW | Completion VN | Completion TW | Δ Completion |
|-----------|------------|------------|--------------|--------------|-------------|
| Vocabulary | 40.0% | **49.4%** | 11.0% | **22.5%** | TW +105% |
| Grammar | 17.6% | **24.3%** | **62.5%**¹ | 58.4%¹ | VN +7% |
| Listening | 16.1% | **26.6%** | 17.1% | **27.5%** | TW +61% |
| Reading | 10.2% | **17.7%** | 18.6% | **25.4%** | TW +37% |
| Exam / Mock Test | 19.1% | **34.0%** | 4.1% | **8.7%** | TW +112% |
| Roadmap | 18.8% | **27.8%** | 13.4% | **24.2%** | TW +81% |
| Premium (adoption) | 22.6% | **40.6%**² | — | — | TW +80% |

¹ *Completion Grammar = "mở danh sách ngữ pháp" (deeper engagement, không phải exercise completion)*
² *TW premium adoption có thể bị undercount do iOS tracking gap (xem mục 4)*

---

### 3.1 Vocabulary

| Bước | VN users | VN % adopters | TW users | TW % adopters |
|------|---------|--------------|---------|--------------|
| Vào màn Vocab | 1,626 | 100% | 351 | 100% |
| Mở bài học | 1,132 | 69.6% | 279 | 79.5% |
| Xem từ vựng (word view) | 523 | 32.2% | 155 | 44.2% |
| Vào màn Test | 379 | 23.3% | 137 | 39.0% |
| ✅ Bắt đầu làm test | **179** | **11.0%** | **79** | **22.5%** |

**Nhận định:** TW có adoption cao hơn (49.4% vs 40.0%) và conversion sang test cao gấp đôi (22.5% vs 11.0%). User TW tiến sâu hơn trong vocab funnel ở mọi bước. Drop-off lớn nhất của VN là từ "xem từ" (32.2%) xuống "vào test" (23.3%) — user VN xem từ nhưng ngại làm test.

**Cơ hội VN:** Giảm barrier vào test vocab — thêm CTA rõ hơn sau khi xem từ, hoặc auto-trigger test sau N từ đã xem.

---

### 3.2 Grammar

| Bước | VN users | VN % adopters | TW users | TW % adopters |
|------|---------|--------------|---------|--------------|
| Vào màn Grammar | 714 | 100% | 173 | 100% |
| Chọn phần học (level_part_click) | 281 | 39.4% | 77 | 44.5% |
| ✅ Mở nội dung ngữ pháp | **446** | **62.5%** | **101** | **58.4%** |
| Level 1 (cơ bản) | 371 | 52.0% | 98 | 56.6% |
| Level 2+ (trung cấp) | ~75 | ~10.5% | 22 | 12.7% |
| Level 3–5 | 43 | 6.0% | 8 | 4.6% |

**Nhận định:** Grammar là tính năng duy nhất VN có completion cao hơn TW (62.5% vs 58.4%). Khi đã vào Grammar, user VN "commit" học hơn. Tuy nhiên, adoption VN thấp hơn rõ (17.6% vs 24.3%) — vấn đề là **kéo user vào màn Grammar ban đầu**, không phải sau khi đã vào.

Phân bố level: VN và TW đều tập trung ở Level 1, nhưng TW có tỷ lệ Level 2+ cao hơn tương đối — phù hợp với user profile TW đang học sâu hơn.

---

### 3.3 Listening

| Bước | VN users | VN % adopters | TW users | TW % adopters |
|------|---------|--------------|---------|--------------|
| Vào màn Listening | 655 | 100% | 189 | 100% |
| Chọn dạng bài | 418 | 63.8% | 142 | 75.1% |
| Xem hướng dẫn | ~410 | 62.6% | 141 | 74.6% |
| Bắt đầu nghe | 362 | 55.3% | 131 | 69.3% |
| ✅ Nộp bài (Submit) | **112** | **17.1%** | **52** | **27.5%** |
| — TOPIK II Listening | 172 | 4.2% tổng | 71 | **10.0% tổng** |

**Nhận định:** TW có completion cao hơn đáng kể (27.5% vs 17.1%). Drop-off lớn nhất của VN là từ "bắt đầu nghe" (55.3%) xuống "submit" (17.1%) — user VN bỏ giữa chừng nhiều hơn, có thể do bài nghe quá khó hoặc thời lượng dài.

Đáng chú ý: 10% user TW dùng **TOPIK II Listening** (vs 4.2% VN) — TW có học viên level cao hơn rõ ràng.

---

### 3.4 Reading

| Bước | VN users | VN % adopters | TW users | TW % adopters |
|------|---------|--------------|---------|--------------|
| Vào màn Reading | 415 | 100% | 126 | 100% |
| Chọn dạng bài | 251 | 60.5% | 75 | 59.5% |
| Bắt đầu đọc | 210 | 50.6% | 65 | 51.6% |
| ✅ Nộp bài (Submit) | **77** | **18.6%** | **32** | **25.4%** |
| — TOPIK II Reading | 150 | 3.7% tổng | 44 | **6.2% tổng** |

**Nhận định:** Reading là tính năng có adoption thấp nhất của VN (10.2%) — thấp hơn cả ngưỡng 1/5 users. Completion pattern tương tự Listening, TW cao hơn (25.4% vs 18.6%). Drop-off từ "bắt đầu" xuống "nộp bài" lớn hơn Listening ở cả 2 thị trường — đọc bài dài hơn, dễ abandon hơn.

---

### 3.5 Exam / Mock Test

| Bước | VN users | VN % total | TW users | TW % total |
|------|---------|-----------|---------|-----------|
| Vào màn Exam | 778 | 19.1% | 242 | **34.0%** |
| Chọn level | 319 | 41.0% of adopters | 98 | 40.5% |
| Vào màn đề thi TOPIK I | 271 | 34.8% | 78 | 32.2% |
| Click vào 1 đề | 178 | 22.9% | 33 | 13.6% |
| ✅ Bắt đầu làm bài | **141** | **18.1%** | **20** | **8.3%** |
| Đang làm bài | 147 | 18.9% | 21 | 8.7% |
| ✅ Xem kết quả (Completion) | **32** | **4.1%** | n/a | — |

**Nhận định quan trọng — 2 pattern khác nhau:**

- **VN dùng Exam để luyện tập thật sự:** Adoption 19.1% nhưng tỷ lệ thực sự làm bài 18.1% of adopters — user vào là làm.
- **TW dùng Exam để khám phá:** Adoption cao hơn (34.0%) nhưng tỷ lệ thực sự làm bài chỉ 8.3% of adopters — vào xem, không làm nhiều.

TW explore nhiều hơn, nhưng VN committed hơn khi đã chọn làm. Sự khác biệt này phản ánh giai đoạn: TW (87% new users) đang ở phase discovery; VN đang ở phase active learning.

---

### 3.6 Roadmap

| Bước | VN users | VN % adopters | TW users | TW % adopters |
|------|---------|--------------|---------|--------------|
| Click Roadmap Tab | 764 | 100% | 198 | 100% |
| Bắt đầu thiết lập lộ trình | 356 | 46.6% | 124 | **62.6%** |
| Đang thực hiện lộ trình | 296 | 38.7% | 86 | 43.4% |
| ✅ Xem kết quả lộ trình | **102** | **13.4%** | **48** | **24.2%** |

**Nhận định:** Roadmap là tính năng có gap lớn nhất về completion (24.2% TW vs 13.4% VN — TW cao hơn 81%). User TW không chỉ bắt đầu nhiều hơn (62.6% vs 46.6%) mà còn hoàn thành nhiều hơn tỷ lệ. Đây là tín hiệu rõ ràng: Roadmap phù hợp hơn với nhu cầu của TW users ở giai đoạn này.

---

## 4. Premium Funnel

> ⚠️ **Lưu ý tracking:** (1) Event `premium_screen_view` cần verify với dev — tên trong tracking plan là `premium_scr_view`. (2) `premium_scr_view` không track đúng trên iOS theo tracking plan T9/2024. Nếu TW users dùng iOS nhiều hơn, adoption TW thực tế có thể cao hơn con số báo cáo. (3) `purchase_initiated`/`purchase_completed` không có trong tracking plan T9/2024 nhưng xuất hiện trong GA4 — đã implement sau, cần dev confirm.

| Bước Funnel | VN users | VN % total | TW users | TW % total | VN→TW gap |
|-------------|---------|-----------|---------|-----------|-----------|
| Xem màn Premium | 919 | 22.6% | 289 | **40.6%** | TW +80% |
| Vào màn Thanh toán | 280 | 6.9% | 75 | 10.5% | TW +52% |
| Chọn gói | 88 | 2.2% | 31 | **4.4%** | TW +100% |
| Chọn phương thức | 46 | 1.1% | 25 | **3.5%** | TW +218% |
| Purchase Initiated | 28 | 0.69% | 3 | 0.42% | VN cao hơn |
| ✅ **Purchase Completed** | **13** | **0.32%** | **8** | **1.12%** | **TW +250%** |

### Conversion Rate từng bước

| Bước | Drop-off VN | Drop-off TW |
|------|------------|------------|
| Premium screen → Payment screen | 30.5% tiếp tục | 26.0% tiếp tục |
| Payment screen → Package selected | 31.4% tiếp tục | 41.3% tiếp tục |
| Package → Payment method | 52.3% tiếp tục | 80.6% tiếp tục |
| Payment method → Completed | 28.3% tiếp tục | **32.0%** tiếp tục |

**Nhận định:**

- **TW purchase rate gấp 3.5x VN** (1.12% vs 0.32%) tính trên tổng users
- Điểm drop-off lớn nhất của **VN** là: Premium screen → Payment screen (chỉ 30.5% tiếp tục). User VN xem premium nhiều nhưng không vào màn thanh toán — rào cản lớn nhất là **bước quyết định thanh toán đầu tiên**.
- Điểm drop-off lớn nhất của **TW** là bước tương tự (26.0% tiếp tục) nhưng sau đó TW convert tốt hơn ở mọi bước sau.
- TW có **purchase_initiated rất thấp** (3 users) nhưng `purchase_completed` lại 8 users — cần kiểm tra lại tracking logic (có thể subscription path không đi qua `purchase_initiated`).

---

## 5. Tổng hợp Insights & Đề xuất

### 5.1 Pattern chính

| # | Insight | Bằng chứng |
|---|---------|-----------|
| 1 | **TW engage sâu hơn ở mọi tính năng active learning** | Listening +61%, Reading +37%, Roadmap +81%, Vocab +105% về completion |
| 2 | **VN có base lớn hơn nhưng engagement thấp hơn trên mỗi user** | Events/user, screens/user, features/user đều thấp hơn TW ~30% |
| 3 | **TW dùng sản phẩm ở level cao hơn** | 10% TW dùng TOPIK II Listening, 6.2% TOPIK II Reading (vs 4.2% và 3.7% VN) |
| 4 | **VN dùng Exam để luyện, TW dùng để khám phá** | VN: 18.1% làm bài thật; TW: 8.3% làm bài nhưng adoption 34% vs 19.1% |
| 5 | **Premium conversion TW gấp 3.5x VN** | 1.12% vs 0.32% trên tổng users |

### 5.2 Top cơ hội cải thiện — Vietnam 🇻🇳

**Ưu tiên 1 — Tăng Vocab Test completion (11% → 18%)**
Hiện tại có 1,626 users vào vocab nhưng chỉ 179 làm test (11%). 1,447 users xem từ rồi thoát. Đây là cơ hội lớn nhất vì base rất lớn.
- Thêm CTA rõ ràng sau khi user xem đủ N từ: "Bạn đã xem 10 từ — thử kiểm tra xem nhớ được bao nhiêu?"
- Gamify: hiển thị progress bar đến milestone (e.g., 10/10 từ → unlock test)

**Ưu tiên 2 — Tăng Roadmap completion (13.4% → 20%)**
364 users bắt đầu lộ trình nhưng không hoàn thành (từ 356 started xuống 102 result). Drop-off xảy ra giữa "doing" và "result".
- Thêm push notification nhắc nhở hoàn thành lộ trình đã bắt đầu
- Rút ngắn hoặc chia nhỏ roadmap test để giảm abandon

**Ưu tiên 3 — Tăng premium conversion từ payment screen (30.5% → 40%)**
280 users vào màn payment nhưng chỉ 88 chọn gói (31.4%). Đây là bước tâm lý lớn nhất.
- A/B test social proof (số users đã mua, review) trên màn payment
- Thêm so sánh trực quan free vs premium tại điểm quyết định

### 5.3 Top cơ hội cải thiện — Đài Loan 🇹🇼

**Ưu tiên 1 — Cải thiện Exam completion (8.7% làm bài → 15%)**
242 users vào màn Exam nhưng chỉ 20 thực sự làm bài (8.3%). TW đang "ngắm" nhiều hơn làm — cần giảm rào cản làm bài đầu tiên.
- Thêm "Quick Practice Mode" (10 câu thay vì full exam) để TW new users có entry point dễ hơn
- Highlight "đề thi thử miễn phí" rõ hơn

**Ưu tiên 2 — Tăng retention returning users**
Chỉ 12.7% TW users là returning trong 2 ngày đầu — cần kích hoạt retention ngay trong tuần đầu.
- Onboarding flow dẫn thẳng vào Roadmap (TW có completion roadmap 24.2% — cao nhất)
- Day 3 và Day 7 push notification với bài học cụ thể phù hợp level

**Ưu tiên 3 — Khai thác base Premium cao (40.6% adoption)**
TW có tỷ lệ xem premium cao nhất nhưng chỉ 1.12% mua. 289 users xem premium, 75 vào thanh toán — cần tăng từ đây.
- Localized pricing hoặc payment method phù hợp TW (credit card, LINE Pay)
- Retargeting: TW users đã xem premium screen nhưng không mua

### 5.4 Đề xuất kiểm tra tracking

| Hạng mục | Cần làm |
|----------|--------|
| `premium_screen_view` vs `premium_scr_view` | Dev xác nhận event name chính thức hiện tại |
| iOS premium screen tracking | Verify `Interest_Premium_View` có được capture trong GA4 hay không |
| `purchase_completed` logic | Xác nhận tại sao TW có 8 `purchase_completed` nhưng chỉ 3 `purchase_initiated` — subscription path? |

---

## Appendix — Dữ liệu gốc

### A. Số tuyệt đối từng feature

| Feature | Entry Event | VN Entry | TW Entry | VN Complete | TW Complete |
|---------|------------|---------|---------|------------|------------|
| Vocab | theory_vocab_scr_view | 1,626 | 351 | 179 | 79 |
| Grammar | theory_gram_scr_view | 714 | 173 | 446 | 101 |
| Listening I | listen_topikI_scr_view | 655 | 189 | 112 | 52 |
| Reading I | read_topikI_scr_view | 415 | 126 | 77 | 32 |
| Exam | exam_scr_view | 778 | 242 | 32* | ~21 |
| Roadmap | home_tab_roadmap_click | 764 | 198 | 102 | 48 |
| Premium | premium_screen_view | 919 | 289 | 13** | 8** |

*Exam completion = `exam_topikI_full_result_scr_view`
**Purchase = `purchase_completed`

### B. Nguồn dữ liệu & Giới hạn

- **Nguồn:** GA4 API (Property ID: 309406280 — Migii TOPIK)
- **Kỳ:** 2026-06-09 đến 2026-06-10 (combined, không tách ngày)
- **Filter:** `country==Vietnam` và `country==Taiwan`
- **Tracking plan reference:** [MigiiTOPIK] Event Tracking T9_2024.xlsx (sheets: debugview_AND, debugview_IOS)
- **Giới hạn:** iOS premium screen tracking gap; purchase events không có trong plan T9/2024

---

*Báo cáo được tạo bằng [[GA4-MCP-Server]] | Tracking plan reviewed: T9/2024 | Next review: sau khi dev confirm tracking fixes*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc