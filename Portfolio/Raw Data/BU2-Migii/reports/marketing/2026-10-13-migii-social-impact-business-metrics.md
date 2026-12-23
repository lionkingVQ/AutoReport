# Social organic ảnh hưởng thế nào tới chỉ số kinh doanh — dòng Migii (v1.1)

**Ngày:** 13/10/2026 · **Phạm vi:** Migii JLPT, Migii TOPIK, Migii HSK
**Kỳ dữ liệu:** ngắn hạn theo tuần 05/2025 – 10/2026 · dài hạn theo tháng/quý/năm **01/2023 – 09/2026** (social cấp trang từ 10/2024; JLPT EN có lịch sử bài đăng từ 2020)
**Người thực hiện:** Claude (theo yêu cầu Brian) · **Đối chiếu chiến lược:** [[STRATEGY_4M_2026-2028]] · **Bối cảnh:** [[2026-10-12-review-social-analytics-dashboard]]
**File số liệu đi kèm:** `2026-10-13-migii-social-impact-business-metrics.xlsx` (cùng thư mục) · **Script:** `scripts/social_impact_migii_fetch.py`, `scripts/social_impact_migii_analysis.py`, `scripts/social_impact_migii_longrun.py`

> **v1.1 (13/10/2026):** thêm **mục 3B, đánh giá dài hạn 2023→2026**, để trả lời câu hỏi "năm 2025 social tăng thì kinh doanh có tăng theo không". Tóm tắt lãnh đạo đã viết lại dựa trên cả hai góc nhìn ngắn hạn và dài hạn.

> Nhãn: `[DATA]` số đo được · `[INSIGHT]` diễn giải · `[ĐỀ XUẤT]` việc cần làm.
> Đây là **phân tích quan sát**, không phải thí nghiệm. "Có liên hệ" ≠ "gây ra". Mục 7 nêu cách chuyển sang đo nhân quả.

---

## 0. Tóm tắt lãnh đạo

**Câu trả lời ngắn cho câu hỏi "năm 2025 social tăng thì kinh doanh có tăng theo không": KHÔNG theo tỷ lệ tương ứng.** Hai fanpage tăng social mạnh nhất năm 2025 (TOPIK VN, HSK VN) lại giảm lượt cài. Fanpage giảm social mạnh nhất năm 2026 (HSK VN) lại tăng lượt cài. Xu hướng kinh doanh theo năm và theo quý được giải thích bởi **chi phí ads/KOL, mùa thi và nhu cầu theo brand**, không phải bởi social. Tác động thật của social chỉ ở mức **nhỏ và ngắn hạn**.

| # | Kết luận | Độ tin cậy |
|---|---|---|
| 1 | **Dài hạn (2024→2025→2026), social tăng hay giảm đều không kéo xu hướng acquisition theo.** Năm 2025, impressions organic trung bình mỗi quý của TOPIK VN tăng **×2,5** và HSK VN **×3,1** so với Q4/2024, follower tăng ×2,2–2,7. Nhưng lượt cài Play 9 tháng ở VN **giảm**: TOPIK **−16%**, HSK **−39%**. Năm 2026, social HSK VN giảm **−78%** mà lượt cài lại **+27%**. Qua 8 quý (Q4/2024–Q3/2026), tương quan gộp giữa social và lượt cài là **−0,19 (không có ý nghĩa)**. | Cao: 3 cách nhìn (năm, quý, tháng YoY) cho cùng kết quả |
| 2 | **Phần tăng trưởng năm 2025 ở VN đi theo chi phí trả tiền, không đi theo social.** Ads + booking của JLPT VN tăng **×4,6** (54 → 248 triệu đồng, 9 tháng), TOPIK VN **×2,8** (232 → 651 triệu). Booking KOL TOPIK giảm **−80%** năm 2026, cùng lúc lượt cài TOPIK VN giảm **−36%**. | Trung bình–cao |
| 3 | **Ngắn hạn (theo tuần) có tác động nhỏ:** reach tăng gấp đôi thì user organic tăng khoảng **0–7%**, chủ yếu trong cùng tuần. Rõ nhất là **JLPT-VN** (+6,8%, CI95 +0,7% đến +13,3%, khoảng 960 user cho mỗi 1 triệu reach). TOPIK-VN, HSK-VN, JLPT-ID không đo được tác động. | Trung bình |
| 4 | **JLPT EN là trường hợp duy nhất có tín hiệu dài hạn nhất quán.** Kênh EN gần như không hoạt động tới Q3/2024 (reach 9 tháng 2024 chỉ ~39K), rồi "bật" từ Q4/2024 (9 tháng 2025: 14,4 triệu). Tỷ lệ lượt cài ở nhóm nước ngoài 5 thị trường lõi so với Nhật tăng từ **2,0 (2024) lên 3,1 (2025)**. YoY theo tháng, sau khi kiểm soát chi phí: độ co giãn **0,04 (p=0,002)**. Theo hệ số này, social giải thích được khoảng **một nửa** mức tăng tương đối. Nửa còn lại đến từ nhu cầu brand toàn cầu: lượt tìm "migii" tăng ×2 năm 2025 và tiếp tục ×2 năm 2026. | Trung bình |
| 5 | **Số NU 2024 và 2025 trong Power BI không so sánh được với nhau.** NU năm 2024 **trùng khớp tuyệt đối với lượt cài Play Android** (ví dụ JLPT VN 9 tháng: 19.738 ở cả hai nguồn), còn từ 2025 mới gồm cả iOS. Mọi con số "NU 2025 tăng +50% đến +265%" đều bị **thổi phồng do đổi cách đếm**. User organic VN năm 2024 có quý ra số âm. NU và user Power BI năm 2023 bằng 0. | Cao |
| 6 | Social **đi cùng số giao dịch trong cùng tuần** (ρ ≈ 0,26–0,31), nhưng liên hệ này biến mất khi kiểm soát giao dịch ở thị trường khác cùng sản phẩm. Nhiều khả năng đây là **các đợt sale chung** được đăng lên fanpage. Social đang làm **kênh loa cho khuyến mãi**, không tự tạo ra đơn hàng. | Trung bình (giả thuyết, cần lịch sale để xác nhận) |
| 7 | **Đường đi trực tiếp từ social sang app không đo được:** GA4 chỉ có NU từ social organic trên web (0,4–1,2% tổng NU). **Không có NU app nào** gắn nguồn social, vì link chưa gắn UTM/deeplink. | Cao |

**Ba việc nên làm ngay:**
1. Gắn **UTM/deeplink** cho mọi link social → store. Play Console đã có sẵn cột `UTM source` để đọc kết quả.
2. Đổi KPI social từ **reach** sang **intent** (click link, cài có UTM, lượt tìm "migii"), kèm vai trò kênh **hỗ trợ chuyển đổi khuyến mãi**.
3. Chạy **1 thí nghiệm bật/tắt** theo thị trường (mục 7) trước khi tăng nguồn lực social cho TOPIK (Scale) hoặc HSK (Pilot).

---

## 1. Câu hỏi và logic phân tích

**Câu hỏi:** Khi chỉ số social của một sản phẩm × thị trường tăng, chỉ số kinh doanh ở đúng thị trường đó có tăng theo không, sau bao lâu, và tăng bao nhiêu?

**Chuỗi tác động 4 tầng:**

```
[A] Đầu vào social   →  [B] Phản hồi social      →  [C] Cầu nối                 →  [D] Kinh doanh
Số bài                  Reach organic, engagement,   NU có nguồn social (GA4),     User organic, NU tổng,
                        follower mới                 cài từ tìm "migii" (Play)     số giao dịch, doanh thu IAP+Transfer
```

**Cặp phân tích** (kênh social ↔ thị trường kinh doanh mà kênh nhắm tới; đối chứng là thị trường cùng sản phẩm không có kênh social riêng):

| Cặp | Kênh social | Thị trường KD | Đối chứng | Số tuần có social |
|---|---|---|---|---|
| JLPT-VN | FB Migii JLPT VN | Vietnam | Japan | 75 |
| JLPT-ID | IG Migii JLPT ID | Indonesia | Japan | 89 |
| JLPT-EN | FB + IG Migii JLPT EN | Ngoài 5 nước lõi (OTHER) | Japan | 90 |
| JLPT-TW | IG + Threads Migii JLPT TW | Taiwan | Japan | 35 (từ 02/2026) |
| TOPIK-VN | FB Migii TOPIK VN | Vietnam | Ngoài VN | 75 |
| HSK-VN | FB Migii HSK VN | Vietnam | Ngoài VN | 75 |

**Bốn lớp phương pháp:**
- **L1. Mô tả:** so 13 tuần gần nhất với cùng kỳ năm trước.
- **L2. Tương quan có độ trễ:** dùng % thay đổi tuần (Δlog) để khử xu hướng và mùa thi; Spearman với độ trễ −1 đến +3 tuần. Độ trễ −1 là phép thử chiều ngược.
- **L3. Event study:** xét các ngày reach bùng nổ (≥3× trung vị 28 ngày trước và thuộc top 5% số ngày). So user organic 7 ngày sau với 14 ngày trước, trừ đi biến động cùng kỳ ở thị trường đối chứng (DiD). Kèm bootstrap CI và phép thử placebo bằng ngày ngẫu nhiên.
- **L4. Hồi quy kiểm soát nhiễu:** (a) Δlog tuần, kiểm soát user ads và thị trường đối chứng; (b) hồi quy mức log, có xu hướng, dummy tháng, user ads và đối chứng. Từ (b) ra **độ co giãn** của user organic theo reach.

---

## 2. Nguồn dữ liệu

| Tầng | Nguồn | Ghi chú |
|---|---|---|
| A, B | Power BI **"Dashboard Social"** (workspace Marketing Metrics). Bảng `all_reach`, `all_engagement`, `all_new_follower`, `all_post`, map trang qua `dim_page (2)` | Dữ liệu **API của chính kênh**, không phải crawl. 24 kênh gắn project Migii. |
| C | GA4 (`firstUserSource`, 3 property Migii) · GCS Play Console `store_performance_*_traffic_source` (cột Search term) | Play: cài từ tìm kiếm có chứa "migi" = proxy nhu cầu theo brand (toàn cầu, không tách nước) |
| D | Power BI **"MKT — Business Metrics"** (`measure_bang_so`) theo ngày × nước | User organic, User ads, NU tổng, giao dịch, IAP/Transfer/Admob (đã tách Admob), chi phí ads |

**Hạn chế dữ liệu `[DATA]`:**
- Reach FB trả **0 trước 04/2025** ở cả 4 fanpage. Chuỗi phân tích thực tế bắt đầu từ T5/2025 (khoảng 75 tuần), IG EN từ T1/2025.
- **TikTok** Migii mới có 6 ngày dữ liệu trong Power BI. **Threads** không có engagement. **IG TOPIK** có reach = 0. Các kênh này chưa phân tích được.
- `User Organic` của Power BI không bằng `NU tổng − User Ads` (ví dụ JLPT T9/2026: ads 1.513 + organic 1.656 > NU 2.306). JLPT-ID T6/2025 có user organic **âm** (−403). Báo cáo dùng đúng định nghĩa của Power BI; mục 6 đề xuất làm rõ.
- Fanpage VN có thể có người xem ở nước khác. Trang EN được gán vào nhóm "ngoài 5 nước lõi".

---

## 3. Bức tranh: social giảm mạnh, organic giảm nhẹ (L1)

Trung bình mỗi tuần, 13 tuần gần nhất (06/07–04/10/2026) so với cùng 13 tuần năm 2025 `[DATA]`:

| Cặp | Reach organic/tuần | Δ YoY | User organic/tuần | Δ YoY | User ads/tuần | Giao dịch/tuần |
|---|---|---|---|---|---|---|
| JLPT-VN | 85.581 | **−35%** | 859 | **−17%** | 1.377 (+8%) | 28 (40 năm trước) |
| JLPT-ID | 118.363 | **−45%** | 3.756 | **−16%** | 5.620 (+41%) | 111 (66) |
| JLPT-EN | 148.031 | **−81%** | 5.927 | **−14%** | 744 (+9%) | 137 (141) |
| TOPIK-VN | 162.758 | **−68%** | 1.584 | **−16%** | 2.172 (−29%) | 73 (74) |
| HSK-VN | 360.433 | **−30%** | 3.927 | **−12%** | 3.742 (+31%) | 85 (88) |
| JLPT-TW | 97.947 | — (bắt đầu 02/2026) | 666 | — | 730 | 62 |

**Hiệu quả nội dung** (cả kỳ): reach/bài cao nhất ở JLPT-EN (33,8K) và HSK-VN (29,5K), thấp nhất ở JLPT-TW (7,5K). Engagement/reach của FB VN khoảng 8–11,5%.

`[INSIGHT]` Ở mọi cặp, reach giảm mạnh hơn nhiều so với user organic. Nếu social là động lực chính của organic, user organic phải giảm gần tương ứng. Điều đó không xảy ra.

---

## 3B. Nhìn dài hạn 2023 → 2026: năm social tăng thì kinh doanh có tăng không?

### 3B.1 Dữ liệu dùng được cho giai đoạn dài `[DATA]`

| Nguồn | Có từ | Dùng được để so năm? |
|---|---|---|
| **Lượt cài Play theo nước** (GCS `stats/installs`) | 01/2023 | ✅ **Chuỗi acquisition chính**: một nguồn, một định nghĩa suốt 4 năm. Lưu ý: chỉ Android, gồm cả cài từ ads. |
| Lượt cài từ tìm "migi…" (Play, toàn cầu) | 01/2023 | ✅ Proxy nhu cầu theo brand |
| Chi phí ads install + booking (Power BI) | 2023 | ✅ Biến kiểm soát |
| Giao dịch, doanh thu (Power BI) | 2023 (2023 thiếu nhiều) | ⚠️ Chỉ so được từ 2024 |
| NU tổng, User Ads, User Organic (Power BI) | Q1/2024 | ❌ **Không so 2024 với 2025 được**: NU 2024 = lượt cài Play Android, từ 2025 mới gồm iOS; User Organic VN 2024 có quý âm (TOPIK Q3–Q4, HSK Q3–Q4) |
| Social cấp trang FB: impressions, engagement, follow, page views | 30/09/2024 | ✅ Từ Q4/2024. Impressions organic = tổng − paid (quảng cáo cài app chạy dưới tên fanpage bị tính là paid, chiếm 0–90% tuỳ quý) |
| Reach cấp trang FB | 05/2025 (T1–T4/2025 lấy từ file BI xuất tay) | ⚠️ Không có cho 2024 |
| Social cấp bài (reach trọn đời theo ngày đăng) | FB JLPT EN từ 2020, IG JLPT EN từ 2022 | ✅ Chuỗi dài duy nhất. Trang VN chỉ có bài từ 2025 trong dữ liệu |
| Follower | 30/09/2024 | ✅ Mốc đầu kỳ |

### 3B.2 Quỹ đạo social: không phải kênh nào cũng "tăng năm 2025"

| Kênh | Q4/2024 (impr. organic) | 2025 (trung bình/quý) | 9T/2026 vs 9T/2025 | Follower 09/2024 → 09/2025 → 09/2026 |
|---|---|---|---|---|
| FB TOPIK VN | 2,5 triệu | 6,3 triệu (**×2,5**) | −20% | 9,9K → 22,1K → 33,3K |
| FB HSK VN | 3,0 triệu | 9,4 triệu (**×3,1**) | **−78%** | 13,0K → 34,8K → 39,6K |
| FB JLPT VN | **17,8 triệu** (đỉnh) | 4,0 triệu (**÷4,4**) | −59% | 14,0K → 24,3K → 25,7K |
| JLPT EN (FB + IG, reach cấp bài) | 5,2 triệu (**bật từ ~0**) | 9T/2025: 14,4 triệu vs 9T/2024: 39K | −20% | 5,8K → 20,0K → 29,2K |

`[INSIGHT]` Đây là ba **thí nghiệm tự nhiên** khác nhau: TOPIK/HSK VN **tăng mạnh** năm 2025, JLPT VN **giảm** từ đỉnh Q4/2024, JLPT EN **bật từ 0**. Năm 2026 thì HSK VN và JLPT VN **giảm mạnh**.

### 3B.3 So 9 tháng đầu năm (T1–T9): lượt cài Play so với thị trường đối chứng và chi phí trả tiền `[DATA]`

| Cặp | Lượt cài 2023 → 2024 → 2025 → 2026 | Δ 2024→25 | Đối chứng Δ 2024→25 | Ads + booking 2024 → 2025 → 2026 (triệu đồng) | Social 2025 | Lượt cài phản ứng đúng chiều social? |
|---|---|---|---|---|---|---|
| TOPIK-VN | 69.560 → 68.148 → 57.040 → 36.431 | **−16%** | ngoài VN −51% | 232 → **651** → 425 | ↑ ×2,5 | ❌ Lượt cài giảm. Mức hơn đối chứng đi kèm chi phí ×2,8. Năm 2026 lượt cài −36% khi booking −80%, social chỉ −20% |
| HSK-VN | 148.333 → 133.309 → 80.718 → 102.760 | **−39%** | ngoài VN −31% | 420 → 407 → 328 | ↑ ×3,1 | ❌ Social tăng mạnh nhất nhưng lượt cài giảm mạnh nhất. Năm 2026 social −78% nhưng lượt cài **+27%** |
| JLPT-VN | 20.759 → 19.738 → 37.637 → 32.633 | **+91%** | JP −1% | 54 → **248** → 166 | ↓ từ đỉnh | ❌ Lượt cài tăng khi social giảm và chi phí ×4,6 → do kênh trả tiền |
| JLPT-EN (ngoài 5 nước lõi) | 79.178 → 106.184 → 161.605 → 140.470 | **+52%** | JP −1% | 205 → 287 → 353 | ↑ bật từ 0 | ✅ Cùng chiều. Chi phí tăng chậm hơn đối chứng (+40% so với ×1,9 ở JP) |

*Giai đoạn 2023→2024 làm phép thử song song (trước khi social bật): JLPT-EN +34% so với JP +46% (chênh −9%), tức hai thị trường đi gần như song song trước khi kênh EN hoạt động.*

### 3B.4 Theo quý: social và lượt cài không đi cùng nhau (Q4/2024–Q3/2026, 8 quý)

| Cặp | ρ impressions organic ↔ lượt cài | ρ ↔ lượt cài/đối chứng | ρ ↔ tìm "migii" |
|---|---|---|---|
| HSK-VN | **−0,71 (p=0,047)** | −0,43 | −0,33 |
| JLPT-VN | −0,24 | **−0,76 (p=0,03)** | −0,74 |
| JLPT-EN | −0,10 | −0,02 | −0,05 |
| TOPIK-VN | 0,17 | 0,31 | 0,33 |
| **Gộp 4 cặp (khử trung bình từng cặp)** | **−0,19 (p=0,30)** | −0,22 (p=0,22) | — |

Hệ số âm ở HSK và JLPT VN **không có nghĩa social làm giảm lượt cài**. Social đi xuống đúng lúc lượt cài đi lên vì các lý do khác: tăng chi phí, ASO, nhu cầu brand. Điều này cho thấy xu hướng theo quý **không do social quyết định**.

### 3B.5 YoY theo tháng (10/2025–09/2026 so với 12 tháng trước, đã trừ đối chứng)
- **Gộp 4 cặp** (41 điểm, có hiệu ứng cố định từng cặp, kiểm soát chi phí ads+booking YoY): hệ số social lên lượt cài là **+0,056 (p=0,15)**, lên user organic **−0,002 (p=0,97)**. Không có ý nghĩa.
- **JLPT EN chuỗi dài** (25 tháng YoY, 2024-01 → 2026-09, dùng reach cấp bài): ρ = **0,55 (p=0,004)**. Hồi quy kiểm soát chi phí: độ co giãn **0,040 (p=0,002)**. Con số này khớp với kết quả theo tuần ở v1 (0,054).
- Quy đổi cho JLPT EN: reach tăng khoảng ×370 (từ 39K lên 14,4 triệu) × độ co giãn 0,04 ≈ **+27% lượt cài**, so với mức tăng tương đối thực tế +54% (tỷ lệ so với JP: 1,99 → 3,07). Như vậy social giải thích được **khoảng một nửa** bước nhảy năm 2025 ở nhóm nước này.
- Q3/2026, social EN gần bằng 0 nhưng tỷ lệ lượt cài so với JP vẫn ở mức cao (3,83). Phần còn lại nhiều khả năng đến từ **nhu cầu brand toàn cầu**: lượt cài từ tìm "migii jlpt" 9 tháng tăng 22.882 → 46.795 → 91.429.

### 3B.6 Ghép ngắn hạn và dài hạn

| Góc nhìn | Kết quả | Hàm ý |
|---|---|---|
| Tuần (v1, mục 4–5) | Tác động nhỏ, trong cùng tuần, rõ nhất ở JLPT-VN (co giãn 0,095) | Social kéo một lượng user nhỏ ngay sau khi bài lên |
| Tháng YoY | Gộp 4 cặp không có ý nghĩa. JLPT EN co giãn 0,04 | Tác động không cộng dồn thành xu hướng |
| Quý | Gộp −0,19, không có ý nghĩa | Xu hướng quý do chi phí, mùa thi, brand quyết định |
| Năm | 2/4 cặp ngược chiều (TOPIK, HSK); JLPT VN bị chi phí ×4,6 làm nhiễu; chỉ JLPT EN cùng chiều | **Tăng social năm 2025 không chuyển thành tăng acquisition tương ứng** |

**Kết luận chung:** độ co giãn thực của acquisition theo social organic ở Migii nằm trong khoảng **0 đến 0,1**, tốt nhất khoảng 0,04–0,05. Tăng gấp đôi social chỉ thêm khoảng **0–7%** lượt cài, và chỉ ở thị trường/kênh có nhu cầu thi phù hợp (JLPT VN, JLPT EN). Ở TOPIK VN và HSK VN, tăng social năm 2025 **không tạo ra acquisition đo được**.

---

## 4. Social có đi cùng kinh doanh không? (L2 + L4)

### 4.1 Tương quan thô bị thổi phồng
Ở JLPT-VN, tương quan mức thô giữa reach và user organic theo tuần là ρ = **0,54**. Sau khi khử xu hướng (Δlog), con số còn **0,37**. Phần chênh lệch là do **mùa thi và xu hướng chung** cùng kéo cả hai chuỗi. Vì vậy mọi kết luận dưới đây chỉ dựa trên chuỗi đã khử xu hướng.

### 4.2 Tương quan có độ trễ: reach organic → user organic (Δlog tuần, Spearman)

| Cặp | Trễ −1 (chiều ngược) | **Cùng tuần** | Trễ 1 tuần | Trễ 2 tuần |
|---|---|---|---|---|
| JLPT-VN | 0,02 | **0,37 (p=0,001)** | 0,03 | −0,12 |
| JLPT-ID | 0,20 (p=0,07) | −0,15 | −0,07 | 0,13 |
| JLPT-EN | 0,08 | 0,14 | −0,09 | −0,17 |
| JLPT-TW | −0,11 | 0,16 | 0,01 | −0,07 |
| TOPIK-VN | −0,06 | 0,03 | 0,01 | −0,04 |
| HSK-VN | −0,02 | 0,00 | −0,03 | 0,02 |

Thay reach bằng engagement, follower mới hay số bài đều cho kết quả tương tự: không có chỉ số social nào báo trước kinh doanh 1–3 tuần một cách nhất quán. Toàn bộ bảng có trong sheet `Tuong quan tre`.

`[INSIGHT]` Tác động (nếu có) diễn ra **ngay trong tuần** và không tích luỹ. Kiểu tác động này giống "người xem bài → tải app ngay" hơn là xây dựng nhận biết thương hiệu dài hạn.

> Lưu ý thống kê: tổng cộng khoảng 600 phép thử (6 cặp × 4 chỉ số social × 5 chỉ số kinh doanh × 5 độ trễ). Ở ngưỡng p<0,05, khoảng 30 kết quả "có ý nghĩa" sẽ xuất hiện do ngẫu nhiên. Vì vậy báo cáo **chỉ tin những tín hiệu lặp lại qua nhiều phương pháp**, không tin từng ô p<0,05 riêng lẻ.

### 4.3 Độ co giãn: reach tăng gấp đôi thì user organic tăng bao nhiêu? (hồi quy mức log, kiểm soát xu hướng, tháng, user ads, đối chứng)

| Cặp | Độ co giãn | p | **Reach ×2 → user organic** | CI95 | User organic thêm / 1 triệu reach |
|---|---|---|---|---|---|
| JLPT-VN | 0,095 | 0,03 | **+6,8%** | +0,7% … +13,3% | ~960 |
| JLPT-EN | 0,054 | <0,001 | **+3,8%** | +1,9% … +5,8% | ~2.170 |
| TOPIK-VN | 0,096 | 0,09 | +6,9% (chưa chắc) | −0,9% … +15,3% | ~940 |
| JLPT-TW | 0,035 | 0,08 | +2,5% (chưa chắc) | −0,3% … +5,3% | ~240 |
| JLPT-ID | 0,000 | 1,00 | 0% | −2,8% … +2,9% | — |
| HSK-VN | −0,046 | 0,15 | không có tác động | −7,3% … +1,2% | — |

Hồi quy Δlog tuần cho kết quả cùng chiều: JLPT-VN +0,10 (p=0,03) và JLPT-TW +0,10 (p=0,02, chỉ 35 tuần) có ý nghĩa; TOPIK-VN và HSK-VN không có ý nghĩa.

### 4.4 Thí nghiệm tự nhiên JLPT-EN (kiểm chứng độ co giãn)
T8–T9/2026, reach FB+IG Migii JLPT EN rơi từ khoảng 2,7 triệu/tháng (T6) xuống khoảng 0,37 triệu/tháng (số bài FB EN T8 chỉ còn 3). So T8+T9/2026 với T8+T9/2025 `[DATA]`:

| | 2025 | 2026 | Δ |
|---|---|---|---|
| Reach organic JLPT EN | 8,08 triệu | 0,75 triệu | **−91%** |
| User organic ngoài 5 nước lõi | 62.989 | 50.256 | **−20,2%** |
| User organic Japan (đối chứng) | 18.445 | 18.975 | +2,9% |

Mức chênh DiD khoảng −23% ứng với reach giảm khoảng 2,4 đơn vị log, tức độ co giãn **≈ 0,1**. Con số này khớp với khoảng 0,05–0,1 ở mục 4.3.

`[INSIGHT]` Ngay cả khi coi toàn bộ phần chênh −23% là do social (có thể là ước tính cao), mất 90% reach chỉ làm mất khoảng 1/5 user organic ở nhóm nước này.

---

## 5. Bài viral có kéo user không? (L3, event study)

| Cặp | Số sự kiện | User organic 7 ngày sau (thô) | **DiD so với đối chứng** | CI95 | Placebo p |
|---|---|---|---|---|---|
| JLPT-VN | 9 | +19% | **+8%** | −7% … +23% | 0,23 |
| TOPIK-VN | 9 | −4% | +3% | −13% … +18% | 0,31 |
| HSK-VN | 10 | −3% | −7,5% | −13% … −2% | 0,80 |
| JLPT-TW | 7 | +5% | +0,5% | −20% … +23% | 0,45 |
| JLPT-EN | 4 | −17% | −11% | −20% … −4% | 0,76 |
| JLPT-ID | 4 | +18% | +1% | −22% … +24% | 0,41 |

`[INSIGHT]` Không cặp nào vượt được phép thử placebo. Ngày reach bùng nổ không kéo user tốt hơn một ngày ngẫu nhiên. JLPT-VN có xu hướng dương (6/9 sự kiện tăng) nhưng chưa đủ chắc chắn. Với HSK, bài viral về reach **không** kéo user, gợi ý nội dung viral đang chạm sai tệp người xem (không phải người có nhu cầu thi).

---

## 6. Social và doanh thu: kênh loa cho khuyến mãi?

| Cặp | ρ reach → giao dịch, cùng tuần (Δlog) | Hệ số Δlog sau khi kiểm soát giao dịch ở thị trường đối chứng |
|---|---|---|
| JLPT-VN | 0,29 (p=0,01) | 0,01 (p=0,92) |
| JLPT-EN | 0,31 (p=0,004) | 0,03 (p=0,48) |
| TOPIK-VN | 0,26 (p=0,03); engagement 0,30 (p=0,009) | 0,08 (p=0,11); doanh thu IAP+Transfer **0,10 (p=0,02)** |
| JLPT-ID | engagement 0,31 (p=0,01) | 0,02 (p=0,18) |
| HSK-VN | 0,15 (không ý nghĩa) | 0,05 (p=0,57) |

`[INSIGHT]` Tương quan với giao dịch chỉ xuất hiện **trong cùng tuần** và hầu như biến mất khi kiểm soát giao dịch ở thị trường khác cùng sản phẩm. Lời giải thích hợp lý nhất: **các đợt sale toàn sản phẩm** vừa làm bài đăng khuyến mãi có reach cao, vừa đẩy đơn ở mọi thị trường. TOPIK-VN là ngoại lệ còn lại một phần (doanh thu +0,10, p=0,02), đáng kiểm tra tiếp với lịch sale TOPIK.

`[ĐỀ XUẤT]` Ghép **lịch sale** (đã có parser cho JLPT: `scripts/parse_jlpt_sale_calendar.py`) và **mã khuyến mãi theo kênh** để tách phần đơn hàng do social đóng góp khi có sale.

---

## 7. Tầng cầu nối: vì sao không thấy được đường đi trực tiếp

**GA4, 12 tháng (01/10/2025–10/10/2026), NU có `firstUserSource` là social organic** (m.facebook.com, l.facebook.com, l.threads.com, ig_text_*, tiktok.com, youtube.com…) `[DATA]`:

| Sản phẩm | NU từ referral social organic | Nền tảng | % tổng NU GA4 |
|---|---|---|---|
| JLPT | ~9.000 | 100% web | 0,4% |
| TOPIK | ~2.900 | 100% web | 0,8% |
| HSK | ~5.000 | 100% web | 1,2% |

- Nguồn `apps.facebook.com` / `apps.instagram.com` trên Android (JLPT 47,9K, HSK 21,5K) là **quảng cáo Meta**, không phải organic.
- **Không có NU app nào** gắn nguồn social organic. Người xem fanpage bấm link vào store rồi cài app sẽ bị ghi thành "direct" hoặc "google-play organic".

**Play Console, 12 tháng:** cài từ tìm kiếm có chữ "migii" chiếm khoảng **17% (JLPT) · 10% (TOPIK) · 15% (HSK)** lượt cài từ trang store. Chuỗi này **không** đi cùng reach social ở bất kỳ cặp nào (mục 4.2, sheet `Tuong quan tre`).

`[ĐỀ XUẤT]` Gắn `utm_source=fb|ig|threads|tiktok&utm_campaign=<sản phẩm>-<thị trường>` vào link Play và dùng deeplink/OneLink cho iOS ở **bio và từng bài**. Play `store_performance_*_traffic_source.csv` đã có cột `UTM source` nên đo được ngay, không cần thêm công cụ.

---

## 8. Đối chiếu chiến lược [[STRATEGY_4M_2026-2028]]

| Hướng chiến lược | Phát hiện | Hệ quả |
|---|---|---|
| **TOPIK: Growth, Scale** | Fanpage TOPIK VN có reach lớn thứ hai (23,6 triệu kể từ 04/2025) nhưng **không đo được tác động lên acquisition**. Năm 2025 social ×2,5 mà lượt cài VN −16%. Biến động lượt cài đi theo ads/booking KOL. | ⚠️ **Không nên dùng social organic làm đòn bẩy scale TOPIK** khi chưa có bằng chứng. Đòn bẩy scale nên đặt vào UA/ASA/ASO. Social TOPIK nên đóng vai chuyển đổi (khuyến mãi, cộng đồng). |
| **JLPT: Cash Cow, Protect** | JLPT-VN là cặp duy nhất có tác động rõ (+6,8% khi reach ×2). JLPT-EN có tác động nhỏ nhưng chắc chắn. | Giữ cadence FB JLPT VN. Đây là kênh "bảo vệ" chi phí thấp. |
| **HSK: Depth Pilot (Gate 1 Q4/2026)** | Reach cao nhất (29,7 triệu) nhưng **không có tác động**. Bài viral không kéo user. Năm 2025 social ×3,1 mà lượt cài −39%. Năm 2026 social −78% mà lượt cài +27%. | Social HSK nên được chấm theo **intent** (cài có UTM, tìm "migii hsk") trong Gate 1, không chấm theo reach. |
| **TW: tăng ngân sách lên 22%; KR4: dẫn đầu TW** | Social TW mới có 35 tuần, tín hiệu dương nhưng chưa chắc (+2,5% khi reach ×2). | Chưa đủ dữ liệu. Chạy lại v2 vào Q1/2027. |
| **Đà giảm organic install** | Đà giảm organic không xuất phát từ social (mục 3, 4.4). | Ưu tiên tìm nguyên nhân ở ASO, store, mùa thi. |
| **NSM: DAU/MAU ≥ 10%** | v1 chưa đo tác động của social lên retention hay DAU/MAU. | Đưa vào v2 (mục 10). |

---

## 9. Khuyến nghị

**Đo lường (làm ngay, chi phí gần 0):**
1. Gắn UTM/deeplink cho toàn bộ link social → store (bio, bài ghim, CTA). Đọc kết quả qua Play `UTM source` và GA4 `firstUserSource`.
2. Đưa **TikTok** vào Power BI đầy đủ (hiện mới 6 ngày dữ liệu Migii), bổ sung engagement **Threads** và reach **IG TOPIK**. Kiểm tra vì sao reach FB trước 04/2025 bằng 0.
3. Làm rõ định nghĩa `User Organic` trong Business Metrics (tổng ads + organic > NU; có tháng ra số âm). **Gắn nhãn "không so sánh được" cho NU 2024 so với 2025** (2024 = lượt cài Play Android, 2025 gồm iOS), và rà lại các báo cáo/kế hoạch đã dùng mức tăng NU 2025 so với 2024.

**Đổi KPI social:**
4. KPI chính chuyển từ reach/follower sang: **cài có UTM**, **click link**, **lượt tìm "migii <sản phẩm>"**, cùng **đơn hàng dùng mã khuyến mãi theo kênh** khi có sale.
5. Nội dung: giảm tỷ trọng bài chạy reach chung chung, tăng bài theo **ý định thi** (lịch thi, đề, mẹo theo cấp độ) có CTA tải app. Chấm từng bài theo click/cài, không chấm theo reach.

**Thí nghiệm nhân quả (trước khi tăng nguồn lực social cho TOPIK hoặc HSK):**
6. **Thí nghiệm bật/tắt 4+4 tuần:** chọn một fanpage (đề xuất TOPIK-VN, vì có reach lớn và đang được giao vai Scale). Tuần A giữ nhịp đăng bình thường, tuần B tăng gấp đôi nhịp đăng hoặc tạm dừng đăng. Thị trường đối chứng là TOPIK ngoài VN. Với độ co giãn khoảng 0,1, cần thay đổi lớn (×2 hoặc ×0) mới phát hiện được. Thay đổi ±20% sẽ không đo được.
7. Tận dụng các lần kênh tạm dừng tự nhiên (như JLPT EN T8/2026) làm điểm đo. Ghi lại ngày dừng/đổi nhân sự kênh.

---

## 10. Bước tiếp theo (v2)

- Mở rộng ra toàn eUp: Mazii, HeyJapan, HeyKorea, Hanzii, Todaii… Dashboard Social đã có map project cho 152 kênh. Cần BO chốt định vị các brand ngoài Migii.
- Thêm biến: lịch sale, lịch thi theo thị trường, chi phí ads theo kênh (Meta/TikTok), DAU/MAU và D1/D30 của user mới theo tuần.
- Chạy lại khi UTM đã gắn được ≥8 tuần, để đo tầng C trực tiếp thay cho suy luận gián tiếp.

---

## Phụ lục: cách chạy lại

```bash
# 1) Kéo dữ liệu (Power BI Dashboard Social + Business Metrics + GCS Play)
mcp-servers/mcp-playstore/.venv/bin/python scripts/social_impact_migii_fetch.py <thư-mục-data> --end YYYY-MM-DD
# 2) Phân tích (cần pandas, scipy, statsmodels)
python scripts/social_impact_migii_analysis.py <thư-mục-data> <thư-mục-out>
# 3) Dài hạn 2023→2026 (cần thêm các file liệt kê trong docstring của script)
python scripts/social_impact_migii_longrun.py <thư-mục-data> <thư-mục-out-dài-hạn>
```

Sheet trong file xlsx: `Tom tat` (bảng kết quả từng cặp) · `Theo thang` · `Theo tuan` (panel đầy đủ) · `Tuong quan tre` (toàn bộ ρ, p) · `Su kien bung reach` · `Play nguon cai 12T` · **v1.1:** `DH Theo quy` (social × lượt cài × chi phí theo quý, 2023–2026) · `DH 9 thang` (so 9 tháng theo năm và DiD) · `DH YoY thang` · `DH JLPT EN dai han`.
