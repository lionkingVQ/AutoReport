# Global — Mazii iOS Store Performance Analysis

> **Report Date:** 19/05/2026
> **Period:** May 10–16 vs May 1–9/2026 | PoP: vs April 10–16 và April 1–9 | YoY: tham chiếu cùng kỳ tháng 4–5/2025
> **Nguồn dữ liệu:** ASC Sales Reports API (iOS 1F new downloads, Apr–May 2026), ASC Export Files (Impression + Install BySource Apr 1–11, PPV + Install Q1 2026 per market), KB insights
> **Phân tích bởi:** Claude Code (UA analysis session)
> **Yêu cầu bởi:** UA - TrungDT

---

## ⚠️ Giới hạn dữ liệu — đọc trước khi đọc số

| Metric | Khả dụng | Không có |
|--------|----------|----------|
| iOS new downloads (1F) | Apr 1–May 16 per market ✓ | — |
| iOS Impression (global) | Apr 1–11 ✓ | Apr 12+ và toàn bộ May |
| iOS PPV | Đến hết Mar 2026 per market ✓ | Apr/May 2026 |
| iOS Install (store-attributed) | Apr 1–11 tất cả market ✓ | Apr 12+ và May |
| Android (Play Console) | Đến hết Mar 2026 ✓ | Apr/May 2026 — DATA GAP |
| Analytics API (impressions/PPV chi tiết) | — | 403 Forbidden — key không có permission |

YoY note: Số 2025 lấy từ store-attributed install (4 nguồn, gồm cả re-download qua product page). Số 2026 lấy từ 1F sales report (chỉ new downloads). Hai metrics không so sánh trực tiếp được. Dùng để đánh giá hướng, không dùng để tính % YoY chính xác.

---

## 1. iOS New Downloads (1F) — Tổng hợp 4 kỳ

### Bảng tuyệt đối (total cả kỳ)

| Thị trường | Apr 1–9 (9 ngày) | Apr 10–16 (7 ngày) | May 1–9 (9 ngày) | May 10–16 (7 ngày) |
|------------|----------------:|------------------:|----------------:|------------------:|
| JP | 1,936 | 1,510 | 1,234 | 1,108 |
| TW | 1,027 | 689 | 656 | 502 |
| VN | 2,126 | 1,481 | 1,487 | 1,297 |
| ID | 756 | 575 | 508 | 435 |
| US | 179 | 99 | 166 | 100 |
| **Tổng 5 thị trường** | **6,024** | **4,354** | **4,051** | **3,442** |
| **Tổng tất cả market** | **6,497** | **4,668** | **4,472** | **3,800** |

### Daily average (chuẩn hóa theo độ dài kỳ)

| Thị trường | Apr W1 /ngày | Apr W2 /ngày | May W1 /ngày | May W2 /ngày |
|------------|-------------:|-------------:|-------------:|-------------:|
| JP | 215 | 216 | 137 | 158 |
| TW | 114 | 98 | 73 | 72 |
| VN | 236 | 212 | 165 | 185 |
| ID | 84 | 82 | 56 | 62 |
| US | 20 | 14 | 18 | 14 |
| **Tổng** | **722** | **667** | **497** | **543** |

### So sánh PoP (daily avg)

| Chiều so sánh | Tổng | JP | TW | VN | ID |
|---------------|-----:|---:|---:|---:|---:|
| May W1 vs Apr W1 | **−31%** | −36% | −36% | −30% | −33% |
| May W2 vs Apr W2 | **−19%** | −27% | −27% | −13% | −24% |
| May W2 vs May W1 | **+9%** | +16% | −1% | +12% | +11% |

**Quan sát chính:**
- Mức giảm lớn nhất xảy ra ở Apr → May, không phải trong nội bộ tháng 5.
- May W2 phục hồi nhẹ so với May W1 trên tất cả thị trường ngoại trừ TW.
- VN giảm ít nhất trong cả 2 kỳ (−30%, −13%), JP và TW giảm nhiều nhất (−36%, −27%).

---

## 2. iOS Impression & Conversion Rate — Dữ liệu khả dụng

### Funnel tháng 3/2026 (baseline, per market, 4 nguồn)

| Thị trường | Impression | PPV | Install (store) | Imp→PPV% | Imp→Install% |
|------------|----------:|----:|----------------:|---------:|-------------:|
| JP | 173,645 | 7,502 | 11,299 | 4.3% | 6.5% |
| TW | 84,775 | 8,203 | 4,798 | 9.7% | 5.7% |
| VN | 149,549 | 8,397 | 15,074 | 5.6% | 10.1% |
| ID | 23,993 | 3,059 | 3,334 | 12.7% | 13.9% |
| US | 19,069 | 870 | 797 | 4.6% | 4.2% |

*Lưu ý: Install > PPV ở một số market là hành vi bình thường — trên iOS user có thể nhấn "Get" trực tiếp từ kết quả tìm kiếm mà không vào product page.*

### Impression trend trong April 2026 (global, 11 ngày có dữ liệu)

| Ngày | Impression | Ngày trong tuần |
|------|----------:|----------------|
| 01/04 (Thứ 4) | 26,637 | — |
| 02/04 (Thứ 5) | 32,323 | |
| 03/04 (Thứ 6) | 30,106 | |
| 04/04 (Thứ 7) | 31,730 | |
| 05/04 (Chủ nhật) | 37,648 | ← Đỉnh tuần |
| 06/04 (Thứ 2) | 35,836 | |
| 07/04 (Thứ 3) | 28,361 | |
| 08/04 (Thứ 4) | 28,246 | |
| 09/04 (Thứ 5) | 26,823 | |
| 10/04 (Thứ 6) | 21,805 | ← Bắt đầu giảm |
| 11/04 (Thứ 7) | 18,444 | ← Tiếp tục giảm |

**Apr 1–9 daily avg: 30,857** | **Apr 10–11 daily avg: 20,125** (−35% so với tuần trước đó)

CR tổng Apr 1–9: Impression 277,710 → Install 11,845 = **4.27%**

So với tháng 3/2026: JP CR 6.5%, TW 5.7%, VN 10.1% → CR tổng April thấp hơn có thể do dilution từ thị trường nhỏ hơn hoặc giảm listing quality.

---

## 3. YoY — Tham chiếu cùng kỳ 2025

### iOS store-attributed install 2025 vs 2026 (JP + TW + VN)

| Period | JP 2025 | TW 2025 | VN 2025 | Tổng 3 TT 2025 | Tổng 3 TT 2026 (1F) |
|--------|--------:|--------:|--------:|---------------:|--------------------:|
| Apr 1–9 | 3,495 | 2,462 | 5,377 | 11,334 | 5,089 |
| Apr 10–16 | 3,151 | 2,046 | 4,581 | 9,778 | 3,680 |
| May 1–9 | 3,442 | 1,686 | 5,145 | 10,273 | 3,377 |
| May 10–16 | 3,023 | 1,314 | 4,494 | 8,831 | 2,907 |

*2025 = store-attributed (new + re-download qua product page). 2026 = 1F new downloads only. Không so % trực tiếp.*

**Quan sát:** Cả 2 metrics đồng thuận hướng giảm. Gap tuyệt đối giữa 2025 và 2026 duy trì hoặc mở rộng từ Apr sang May.

### iOS Impression 2025 per market (YoY context)

| Period | JP 2025 | VN 2025 | TW 2025 |
|--------|--------:|--------:|--------:|
| Apr 1–9 | 54,777 | 52,777 | 28,374 |
| Apr 10–16 | 38,896 | 36,128 | 19,881 |
| May 1–9 | 52,555 | 48,169 | 20,946 |
| May 10–16 | 45,997 | 45,505 | 20,572 |

*2026 impression per market: không có. Chỉ có global total Apr 1–11.*

---

## 4. Phân tích tình hình và giải thích nguyên nhân

### 4.1 Tình hình đang xảy ra

**Xác nhận:** Lượt tải mới iOS (1F) giảm rõ từ tháng 4 sang tháng 5. May W2 nhẹ hơn Apr W2 nhưng có dấu hiệu phục hồi so với May W1.

**Điểm nổi bật:**
- JP và TW giảm đồng loạt ~27% May W2 vs Apr W2.
- VN giảm ít hơn (−13%) và May W2 đang phục hồi (+12% vs May W1).
- Impression trong April đã giảm rõ trong nội bộ tháng (từ 30,857/ngày tuần 1 xuống 20,125/ngày tuần 2).

### 4.2 Tại sao giảm dù đang JLPT season?

Từ KB và data hiện có, có 3 nhóm giải thích cần phân biệt:

---

**Giả thuyết 1 — Bình thường hóa sau đỉnh đăng ký JLPT**
> Type: Hypothesis | Confidence: 🟡 Likely | Cần verify với search volume trend

- KB xác nhận: "T4–T6 là organic peak cho JLPT July prep, organic peaks T4–T6 trùng lúc paid moderate."
- Nhưng trong T4–T6, *đỉnh download* của apps thường xảy ra ngay khi người dùng đăng ký thi → tìm app mới. Đăng ký JLPT tại Nhật thường đóng tháng 4, tại VN đóng tháng 5–6.
- Bằng chứng hỗ trợ: VN (đăng ký JLPT muộn hơn) giảm ít nhất và đang phục hồi trong May W2. JP và TW (đăng ký sớm hơn) giảm nhiều nhất.
- Giải thích: Người đã đăng ký thi đã chọn app từ trước (tháng 3–4). Tháng 5 họ chuyển sang *học* thay vì *tìm app mới*. Lượt tải mới giảm nhưng đây là bình thường hóa seasonal, không phải crisis.
- Chưa verify: Search volume Google Trends cho "mazii" và "japanese dictionary" tháng 4–5; data từ kỳ thi December để xem pattern mùa đông có khớp không.

---

**Giả thuyết 2 — Impression giảm (visibility/ranking bị ảnh hưởng)**
> Type: Hypothesis | Confidence: 🟡 Likely | Cần ASO audit keyword ranking

- Data: Impression toàn cầu giảm từ 30,857/ngày (Apr 1–9) xuống 20,125/ngày (Apr 10–11), sau đó không có data.
- Q1 trend đã cho thấy giảm dần: JP Jan 2026 (281,823) → Feb (187,444 −34%) → Mar (173,645 −7%).
- Nếu trend này tiếp tục sang tháng 5, impression hiện tại có thể đang ở mức thấp hơn cùng kỳ 2025.
- Nguyên nhân khả dĩ: keyword ranking trượt, App Store algorithm thay đổi sau update iOS 18.x, hoặc listing không được refresh.
- Cần kiểm tra: keyword ranking cho từ khóa JLPT core (mazii, japanese dictionary, jlpt n3, kanji, hiragana) bằng ASO tool (Sensor Tower / MobileAction).

---

**Giả thuyết 3 — Đối thủ mới chiếm JLPT keyword traffic**
> Type: Hypothesis | Confidence: ⚠️ Assumption | Chưa có data trực tiếp

- KB ghi nhận: "JLPT Test AI Sensei — new entrant scaling nhanh, cần theo dõi nếu app này optimize ASO aggressively hoặc bắt đầu chạy ASA."
- Nếu JLPT AI Sensei và các AI-based Japanese apps đang chiếm keyword ranking trên từ khóa JLPT → impression của Mazii giảm mà demand thực tế không giảm.
- Bằng chứng gián tiếp: CR tháng 4 (4.27%) thấp hơn baseline tháng 3 (JP 6.5%, VN 10.1%). Nếu app ranking đang thấp hơn → user tìm thấy ở vị trí thấp hơn → CR thấp hơn (vì nội dung listing chưa thay đổi).
- Cần kiểm tra: Competitor download ranking trên Sensor Tower cho tháng 4–5 (market share JP iOS).

---

### 4.3 Tổng hợp

| Nguyên nhân | Khả năng | Cần làm để verify |
|-------------|----------|------------------|
| Bình thường hóa post-registration JLPT | Cao — giải thích được JP/TW vs VN pattern | Google Trends "jlpt" + "mazii", so sánh kỳ thi July 2025 |
| Impression/ranking giảm | Cao — data Apr 10–11 đã cho thấy | Audit keyword ranking, export impressions từ ASC dashboard |
| Đối thủ AI mới (JLPT AI Sensei) | Trung bình — chưa verify | Sensor Tower competitor ranking tháng 4–5 |
| Listing quality (screenshot/metadata) | Chưa kiểm tra | CR audit nếu có impressions data tháng 5 |

**Đánh giá overall:** Nhiều khả năng là sự kết hợp của (1) + (2). VN đang giữ được tốt hơn vì vẫn đang trong giai đoạn đăng ký. JP/TW drop lớn hơn có thể bao gồm thêm yếu tố visibility giảm — cần xác nhận bằng keyword ranking.

---

## 5. Data gaps cần bổ sung

| Cần | Cách lấy | Ưu tiên |
|-----|---------|---------|
| iOS Impression/PPV tháng 5 | Export từ ASC dashboard → đặt vào Raw Data/ + thêm Analytics permission cho API key | Cao |
| Android Apr–May 2026 | Export từ Play Console | Cao |
| Keyword ranking Apr–May JP/TW | Sensor Tower hoặc MobileAction | Trung bình |
| Competitor download volume (JLPT AI Sensei) | Sensor Tower Market Share | Trung bình |
| JLPT search volume trend | Google Trends (từ khóa "jlpt", "mazii") | Thấp — proxy |

---

## 6. Khuyến nghị theo dõi

1. **Export ngay:** ASC → App Analytics → tháng 4 và tháng 5 → Impression, PPV, Installs → đặt vào Raw Data để có data đầy đủ.
2. **Keyword ranking audit:** Chạy kiểm tra ranking cho nhóm JLPT keywords (jlpt, japanese dictionary, kanji, hiragana, n3, n2) tại JP và TW.
3. **Nếu VN tiếp tục tăng May W3**: Xác nhận giả thuyết seasonality — VN JLPT registration peak đang xảy ra.
4. **Nếu May W3 JP không phục hồi**: Ưu tiên hypothesis (2) — impression/ranking issue, cần ASO audit.

---

*Báo cáo này sử dụng ASC Sales Report API (1F new downloads) cho Apr–May 2026 và ASC export files cho Q1 2026 + Apr 1–11. Android data không có cho kỳ phân tích.*
