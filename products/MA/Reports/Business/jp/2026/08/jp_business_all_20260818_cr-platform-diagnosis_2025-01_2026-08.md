# JP — Chẩn đoán CR tách riêng Android và iOS (2025-01 → 2026-08-16)

**Ngày báo cáo:** 2026-08-18
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt (Claude)
**Period so sánh:** Liền kỳ T5–T7/2026 vs T2–T4/2026 · Cùng kỳ T5–T7/2026 vs T5–T7/2025 · Nền toàn kỳ Jan–Jul YoY · Phễu hành vi 01–16/08/2026 (16 ngày, GA4) · Phần ghép với sổ BM: 01–08/08/2026
**Nguồn dữ liệu:** `Raw Data/Business Metrics/2026/MA_busMetrics_JP_{Adr,iOS}_2025-01_2026-08-08.csv` (585 ngày/nền) · `Raw Data/GA4/funnels/{monetization_feature,path_to_paywall,activation_onboarding}_202608*.csv` (kéo mới 18/08, 4 thị trường × 2 nền) · `Raw Data/Business Metrics/Sales Package Structure/` · BM 5 thị trường Q1–Q3/2026 · SRS sản phẩm DOC-0086 (Paywall v2, 10/08/2026), DOC-0688 (Dialog tra cứu nhanh v8, 14/08/2026), DOC-0676 (Token/ngày cho AI)
**Scope:** Đề bài là **CR**, không phải doanh thu. Re = Transfer (IAP + Purchase Mobile). iOS đã loại ngày dữ liệu bất thường 2025-03-04 (10.389 lượt cài organic ảo) ở mọi phép so sánh YoY.
**Quan hệ với báo cáo trước:** Bổ sung và **sửa 3 kết luận** của `jp_business_all_20260817_cr-diagnosis-nu-offer_2025-01_2026-07.md` — chi tiết §3.5.

---

## 0. Chốt (đọc 30 giây)

- **Phép thử của Leader là phép thử đúng, và nó cho kết quả bất lợi.** Nếu phần người dùng mất đi là người dùng rác thì CR phải tự bật lên. Đo trực tiếp: nhóm người dùng Android biến mất trong Jan–Jul mang theo 644 đơn, tức chuyển đổi ở mức **1,388% — bằng 87% mức bình quân kỳ gốc**. Riêng **T2–T4/2026 nhóm mất đi còn chuyển đổi cao hơn bình quân (136%)** → CR Android giai đoạn đó **giảm thật −15,4% YoY**.
- **Kết luận "Android CR +6% là artifact mẫu số" của báo cáo 17/08 không đứng vững.** Nếu mất rác thật thì CR phải lên +48,6%; mẫu số co lại không sinh ra được +6% đó. Nhưng chiều ngược lại cũng sai: trên mẫu số First Open, CR Android **đi ngang +1,5%** cả kỳ. Android là **CR đứng yên ở mức thấp suốt 19 tháng**.
- **Khoảng cách CR Android/iOS KHÔNG nằm ở paywall.** Phân rã 4 tầng trên mẫu số đúng (lượt mở app, không phải lượt cài), JP 01–08/08: `CR = độ sâu tệp × mật độ bung paywall × CR ý định × tỷ lệ ghi đơn`. Khoảng cách 5,76× tách ra thành **6,03× do độ sâu tệp** × **0,51× do mật độ bung (Android bung paywall nhiều gần gấp đôi iOS)** × 0,95× ý định (bằng nhau) × 1,84× tỷ lệ ghi đơn.
- ⇒ **Android đang bung paywall dày hơn iOS trên mỗi lượt mở app (3,96% so với 2,04%). Vấn đề là số lượt mở app: cùng 8 ngày, iOS cho 260.336 lượt còn Android chỉ 53.378 — gấp 4,9 lần, trên nền lượt cài còn thấp hơn Android.** Kiểm chứng độc lập bằng doanh thu quảng cáo trên mỗi lượt cài (6.853 VND Android so với 24.946 VND iOS) cho cùng chiều và cùng bậc độ lớn.
- **Nhóm paywall AI là chỗ rò sạch nhất và sửa được ngay:** 16 ngày, Android 1.757 lượt bung chuyển đổi **1,94%**, iOS 6.278 lượt chuyển đổi **1,58%** — trong khi mọi điểm bung khác đạt **8,09% (Android) và 8,06% (iOS)**, tức bằng nhau tuyệt đối. Nhóm AI chiếm **34,2% lượt paywall Android** và **45,1% lượt paywall iOS**.
- **Trần hợp lý của các đòn bẩy phía paywall trên Android là +20% đến +40%, không phải gấp 3.** Muốn Android chạm mức CR của iOS thì phải qua tầng độ sâu tệp — tầng đó nằm ngoài phạm vi paywall.
- **Ba giả thuyết bị loại bằng dữ liệu:** (a) **tăng giá 21/01/2026 không để lại dấu trên CR** (cửa sổ cân xứng, cả hai nền đều tăng sau mốc; phần sụt T2–T3 tập trung ở Lifetime — gói gần như không đổi giá); (b) **không phải cơ cấu gói** (Lifetime giữ 68–69% số đơn, cả hai năm, cả hai nền); (c) **không kết luận được "người dùng từ quảng cáo chuyển đổi kém hơn"** (sổ BM không gắn đơn với nguồn; hồi quy cho R² ≈ 0 và đảo dấu giữa hai năm).
- **iOS là bài toán khác hẳn:** lượt cài gần như đứng yên (−1,1% YoY) nhưng số đơn −20,7% → **sụt tỷ lệ thuần −19,9%**. Nguồn rò đo được: 45,1% lượt paywall rơi vào nhóm AI chuyển đổi 1,58%.
- **Cảnh báo kỳ gần nhất:** 28 ngày 12/07–08/08 CR giảm liền kỳ ở cả hai nền (Android −29,2%, iOS −21,5%), trùng hậu kỳ thi JLPT 05/07. So cùng kỳ 2025: Android +12,1%, iOS −12,2%.

---

## 1. Executive Summary — Vấn đề / Gốc / Giải pháp

### JP Android

| Ưu tiên | Vấn đề | Gốc (mức tin cậy) | Giải pháp | Metric mục tiêu |
|:---:|---|---|---|---|
| P1 | Nhóm paywall AI chiếm 34,2% lượt bung nhưng chuyển đổi 1,94% so với 8,09% của phần còn lại | Chào sai thứ tại điểm chạm AI — bán gói AI cho người vừa chạm giới hạn AI. ✅ Verified trên 2 cửa sổ độc lập | Đổi nội dung paywall tại điểm chạm AI sang gói hero; theo dõi tác động của mô hình token/ngày (DOC-0676) | CR ý định nhóm AI 1,94% → ≥4%; CR Android +12% |
| P2 | Tỷ lệ ghi đơn trên mỗi lượt bấm mua chỉ 18,7% (iOS JP 34,5%, Android VN 30,8%) | **Chưa đo được sạch** — chỉ số này trộn lẫn đơn mua mới với đơn gia hạn, nên tệp càng dày càng đẹp. Đã loại giả thuyết phương thức thanh toán (chuyển khoản Android 59,4% ≈ iOS 58,8%). ⚠️ Assumption | Tách đơn mua mới khỏi đơn gia hạn, dựng phễu sau `Buy_Click` | Có con số sạch trước khi đặt mục tiêu |
| P3 | Mật độ bung paywall của JP thấp nhất trong 4 thị trường đo được (Android 3,96% so với 8,79% của VN) | Sản phẩm ở JP khoá ít hơn. ✅ Verified | Tăng thận trọng lên ~5%, kèm hàng rào retention. Đòn bẩy sẵn có: giới hạn lượt tra cứu nhanh/ngày (DOC-0688, tham số chưa chốt) | CR Android +26%, retention D7 không giảm |
| — | Trần CR Android bị chặn bởi độ sâu tệp (18,9 lượt mở app/lượt cài so với 113,8 của iOS) | Hệ quả tích luỹ của lượt cài giảm 32,7% YoY + tỷ lệ cài lại 59% | **Ngoài phạm vi đề bài CR.** Ghi nhận để không đặt mục tiêu CR bất khả thi | — |

### JP iOS

| Ưu tiên | Vấn đề | Gốc (mức tin cậy) | Giải pháp | Metric mục tiêu |
|:---:|---|---|---|---|
| P1 | CR −19,9% YoY trong khi lượt cài chỉ −1,1% | **45,1% lượt paywall rơi vào nhóm AI chuyển đổi 1,58%** — gần một nửa lượng hiển thị paywall đang chạy vào nhóm gần như không ra đơn. ✅ Verified | Cắt hoặc đổi nội dung chào tại điểm chạm AI; trả lượt hiển thị về nhóm 8,06% | CR ý định blended 5,14% → ≥7% |
| P2 | Mật độ bung paywall 2,04% — thấp nhất trong 8 cặp thị trường × nền tảng đo được | Khoá ít. ✅ Verified | Đây là nơi lever giới hạn tra cứu nhanh (DOC-0688) an toàn hơn Android, vì tệp iOS dày | Mật độ bung 2,04% → 3% |
| P3 | Hai giả thuyết còn treo từ báo cáo 17/08: regression v6.8.0, thay thế bằng ChatGPT | ⚠️ Vẫn ở mức Hypothesis | Route Product/QA verify bằng crash/ANR + phân bố phiên bản | — |

### Nguyên tắc phân vai

Đề bài lần này là **CR**, nên mọi hành động ở trên nằm trong tầng paywall / điểm bung / phễu thanh toán — không có hành động traffic. Bài toán lượt cài Android (−32,7% YoY) vẫn tồn tại, vẫn thuộc UA/ASO, và **không được dùng để thay thế đề bài CR**. Điều duy nhất phải ghi nhận là: tầng độ sâu tệp chặn trần CR Android, nên mục tiêu CR đặt cho Android phải là **+20% đến +40%**, không phải "bằng iOS".

---

## 2. Bảng số tổng

### 2.1 Chỉ số chính — có cả liền kỳ (PoP) và cùng kỳ (YoY)

Chuẩn hoá theo ngày (T2–T4 có 89 ngày, T5–T7 có 92 ngày).

**Android**

| Chỉ số | T5–T7/2026 | T2–T4/2026 | T5–T7/2025 | PoP | YoY |
|---|--:|--:|--:|--:|--:|
| Lượt cài/ngày | 378 | 477 | 673 | −20,8% | −43,8% |
| Đơn/ngày | 9,3 | 6,5 | 12,0 | +42,4% | −22,7% |
| **CR = Đơn/Lượt cài** | **2,451%** | 1,363% | 1,781% | **+79,8%** | **+37,6%** |
| CR_FO = Đơn/First Open | 3,030% | 2,112% | 2,573% | +43,5% | +17,8% |
| ARPPU (VND) | 434.901 | 457.652 | 399.673 | −5,0% | +8,8% |
| Admob/Lượt cài (VND) | 6.853 | 5.981 | 10.554 | +14,6% | −35,1% |
| Tỷ trọng từ quảng cáo | 49,9% | 45,2% | 40,9% | +10,5% | +22,1% |
| Tỷ trọng cài lại | 58,9% | 59,6% | 52,8% | −1,2% | +11,6% |

**iOS**

| Chỉ số | T5–T7/2026 | T2–T4/2026 | T5–T7/2025 | PoP | YoY |
|---|--:|--:|--:|--:|--:|
| Lượt cài/ngày | 365 | 393 | 395 | −7,1% | −7,6% |
| Đơn/ngày | 27,5 | 23,6 | 36,6 | +16,4% | −24,8% |
| **CR = Đơn/Lượt cài** | **7,530%** | 6,014% | 9,252% | **+25,2%** | **−18,6%** |
| CR_FO = Đơn/First Open | 4,342% | 4,489% | 7,229% | −3,3% | −39,9% |
| ARPPU (VND) | 447.643 | 466.494 | 436.717 | −4,0% | +2,5% |
| Admob/Lượt cài (VND) | 24.946 | 17.333 | 27.594 | +43,9% | −9,6% |
| Tỷ trọng từ quảng cáo | 61,2% | 54,2% | 43,9% | +13,0% | +39,4% |
| Tỷ trọng cài lại | 48,2% | 51,3% | 47,7% | −6,0% | +1,2% |

**28 ngày mới nhất (12/07–08/08/2026)**

| Nền | CR | Liền kỳ (14/06–11/07) | Cùng kỳ 2025 | Lượt cài/ngày 2026 vs 2025 |
|---|--:|--:|--:|--:|
| Android | 1,836% | 2,593% (−29,2%) | 1,637% (+12,1%) | 364 vs 624 |
| iOS | 6,345% | 8,082% (−21,5%) | 7,230% (−12,2%) | 316 vs 316 |

### 2.2 Phép thử "mất người dùng rác" — chỉ số quyết định

Hệ số co giãn = %Δđơn ÷ %Δlượt cài. Bằng **0** nghĩa là chỉ mất người không mua (CR bật lên tối đa). Bằng **1** nghĩa là mất đều cả hai nhóm (CR đứng yên). **Lớn hơn 1** nghĩa là mất chủ yếu người mua (CR giảm).

| Cửa sổ | Nền | ΔLượt cài | ΔĐơn | **Hệ số co giãn** | ΔCR | CR của nhóm mất đi | So với bình quân |
|---|---|--:|--:|--:|--:|--:|--:|
| Jan–Jul YoY | Android | −32,7% | −28,6% | **0,87** | +6,1% | 1,388% | **87%** |
| T2–T4/2026 YoY | Android | −29,9% | −40,7% | **1,36** | **−15,4%** | 2,196% | **136%** |
| T5–T7/2026 YoY | Android | −43,8% | −22,7% | 0,52 | +37,6% | 0,922% | 52% |
| 28 ngày 12/07–08/08 YoY | Android | −41,7% | −34,6% | **0,83** | +12,1% | 1,359% | **83%** |
| Jan–Jul YoY | iOS | −1,1% | −20,7% | 19,45 | −19,9% | — | mất đơn mà không mất người dùng |
| T5–T7/2026 YoY | iOS | −7,6% | −24,8% | 3,26 | −18,6% | — | mất đơn mà không mất người dùng |

### 2.3 Phân rã 4 tầng — JP, 01–08/08/2026 (GA4 ghép sổ BM cùng 8 ngày)

| Tầng | Android | iOS | iOS/Android |
|---|--:|--:|--:|
| Lượt cài (BM) | 2.829 | 2.287 | 0,81× |
| Lượt mở app — HomeScr_Show (GA4) | 53.378 | 260.336 | 4,88× |
| **① Độ sâu tệp** = lượt mở app ÷ lượt cài | **18,9** | **113,8** | **6,03×** |
| Người gặp paywall sau khi mở app | 2.115 | 5.300 | 2,51× |
| **② Mật độ bung** = paywall ÷ lượt mở app | **3,96%** | **2,04%** | **0,51×** |
| Người bấm mua | 171 | 432 | 2,53× |
| **③ CR ý định** = bấm mua ÷ gặp paywall | **5,50%** | **5,20%** | **0,95×** |
| Đơn ghi sổ (BM) | 32 | 149 | 4,66× |
| **④ Tỷ lệ ghi đơn** = đơn ÷ bấm mua | **18,7%** | **34,5%** | **1,84×** |
| **CR cuối** = đơn ÷ lượt cài | **1,131%** | **6,515%** | **5,76×** |

Tích bốn hệ số: `6,03 × 0,51 × 0,95 × 1,84 = 5,40×`, so với khoảng cách CR thực tế 5,76×. Chênh 6% đến từ việc hai phễu đếm lượt paywall theo hai mốc neo khác nhau (xem §6).

**Đọc bảng:** toàn bộ khoảng cách CR đến từ **tầng ①** (và một phần tầng ④). Tầng ② đi **ngược chiều** — Android bung paywall dày gần gấp đôi iOS trên mỗi lượt mở app. Tầng ③ bằng nhau.

### 2.4 Benchmark 4 tầng chéo thị trường — 01–08/08/2026

| Thị trường | Nền | Lượt cài | Lượt mở app | ① Độ sâu | ② Bung/mở | ③ Ý định | ④ Ghi đơn | CR cuối |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| **JP** | Android | 2.829 | 53.378 | **18,9** | **3,96%** | 5,50% | 18,7% | 1,131% |
| **JP** | iOS | 2.287 | 260.336 | **113,8** | **2,04%** | 5,20% | 34,5% | 6,515% |
| VN | Android | 2.978 | 19.574 | 6,6 | 8,79% | 3,06% | 30,8% | 0,806% |
| VN | iOS | 3.142 | 60.463 | 19,2 | 4,10% | 2,99% | 48,7% | 1,750% |
| TW | Android | 1.054 | 5.037 | 4,8 | 6,13% | 1,84% | *225%* | 1,708% |
| TW | iOS | 1.034 | 8.064 | 7,8 | 4,27% | 2,68% | *215%* | 2,708% |
| ID | Android | 11.180 | 23.325 | 2,1 | 24,77% | 7,44% | 4,1% | 0,206% |
| ID | iOS | 816 | 4.122 | 5,1 | 8,66% | 5,41% | 34,6% | 1,103% |

Ba điều rút ra từ bảng này:

1. **Độ sâu tệp Android của JP (18,9) là cao nhất trong 4 thị trường** — gấp 2,9 lần VN, 3,9 lần TW, 9 lần ID. Android JP không "hỏng" so với các thị trường khác; iOS JP mới là trường hợp đặc biệt (113,8 so với 19,2 của iOS VN).
2. **JP có mật độ bung paywall thấp nhất trong tất cả các cặp đo được**, trên cả hai nền. Đây là dư địa thật, và nó lớn hơn ở iOS.
3. **Tỷ lệ ghi đơn của Android thấp hơn iOS ở mọi thị trường** (JP 0,54×, VN 0,63×, ID 0,12×). Nhưng chỉ số TW vượt 200% chứng minh chỉ số này **không phải tỷ lệ hoàn tất thuần** — nó có lẫn đơn gia hạn, xem §3.4.

---

## 3. Chi tiết

### 3.1 Trả lời trực tiếp câu hỏi của Leader

Mệnh đề gốc: *người dùng giảm thì theo toán học CR phải tăng, nhưng ở đây CR cũng giảm theo.*

Mệnh đề này chính xác về mặt cấu tạo. `CR₂/CR₁ = (Đơn₂/Đơn₁) ÷ (Người dùng₂/Người dùng₁)`. Để CR tăng đúng bằng mức mẫu số co lại thì số đơn phải giữ nguyên. Trên Android, lượt cài Jan–Jul giảm 32,7%; nếu phần mất đi là người không bao giờ mua thì số đơn phải đứng yên và CR phải lên 2,359% (+48,6%). Thực tế 1,685%.

Phần chênh đó có tên cụ thể: **nhóm người dùng mất đi đã mang theo 644 đơn**, tức chuyển đổi ở mức 1,388% — bằng 87% mức bình quân kỳ gốc.

Nhìn theo từng cửa sổ (§2.2):

- **T2–T4/2026 là giai đoạn xấu nhất và bị bỏ sót trong báo cáo trước.** Hệ số co giãn 1,36: số đơn rơi nhanh hơn số người dùng. CR Android giai đoạn này **giảm thật −15,4% YoY**, và nhóm mất đi chuyển đổi **cao hơn** bình quân 36% — tức phần traffic Android mất trong Feb–Apr là phần **tốt hơn trung bình**.
- **T5–T7/2026** là quý duy nhất có hệ số co giãn thấp (0,52). Cả kỳ Jan–Jul bị chính quý này kéo lên; bỏ T5–T7 ra thì Android không còn con số dương nào.
- **28 ngày mới nhất** quay lại 0,83 — trạng thái hiện hành vẫn là "mất đều", không phải "lọc rác".

Trên mẫu số **First Open** (người mở app lần đầu, sạch hơn lượt cài vì không đếm cài lại): CR_FO Android Jan–Jul đi từ 2,395% lên 2,431%, tức **+1,5%**. Trong 19 tháng, tỷ lệ chuyển đổi trên mỗi người mở app mới của Android **không nhúc nhích**.

**Kết luận:** Android không có "CR cải thiện". Android có **CR đứng yên ở mức thấp**, và giảm thật trong T2–T4. Đề bài CR trên Android là chính đáng.

### 3.2 Khoảng cách CR Android/iOS nằm ở đâu — và không nằm ở đâu

Phép đo quyết định là chọn đúng mẫu số. Nếu lấy **lượt cài** làm mẫu số cho lượt paywall thì Android trông như bung paywall ít hơn iOS 3 lần. Nhưng lượt paywall phát sinh từ **tệp đang hoạt động**, không phát sinh từ lượt cài trong kỳ. Lấy **lượt mở app** làm mẫu số thì kết quả đảo ngược: **Android bung paywall 3,96% mỗi lượt mở app, iOS 2,04% — Android dày gần gấp đôi.**

Cái thực sự chênh là quy mô tệp: cùng 8 ngày, iOS cho **260.336** lượt mở app còn Android **53.378** — gấp 4,9 lần, trên nền lượt cài của iOS còn **thấp hơn** Android (2.287 so với 2.829).

Con số này có một kiểm chứng độc lập không dùng GA4: **doanh thu quảng cáo trên mỗi lượt cài**. Nếu tệp Android mỏng thật thì tiền quảng cáo thu trên mỗi lượt cài cũng phải thấp tương ứng. Thực tế T5–T7: Android 6.853 VND, iOS 24.946 VND — chênh 3,6 lần, cùng chiều và cùng bậc độ lớn với chênh lệch 4,9 lần của lượt mở app. Hai phép đo độc lập cho cùng một kết luận.

**Hệ quả cho đề bài:** trên Android, "bung paywall nhiều hơn" không phải đòn bẩy còn nhiều dư địa như tưởng — nền tảng này đã bung dày hơn iOS rồi, chỉ là bung trên một tệp mỏng. Trần của các đòn bẩy phía paywall vì thế bị chặn: **+20% đến +40%**, không phải gấp 3.

### 3.3 Nhóm paywall AI — chỗ rò sạch nhất, đo trên 16 ngày

| Nền | Nhóm AI | Mọi điểm bung khác |
|---|---|---|
| Android | 1.757 lượt → 34 bấm mua = **1,94%** (34,2% tổng lượt) | 3.375 lượt → 273 bấm mua = **8,09%** |
| iOS | 6.278 lượt → 99 bấm mua = **1,58%** (45,1% tổng lượt) | 7.651 lượt → 617 bấm mua = **8,06%** |

Hai điều đáng chú ý:

1. **Ngoài nhóm AI, hai nền tảng chuyển đổi bằng nhau tuyệt đối: 8,09% và 8,06%.** Paywall của Android không hỏng.
2. **Gần một nửa lượng hiển thị paywall của iOS (45,1%) đang chạy vào nhóm gần như không ra đơn.** Đây là cơ chế đo được của phần CR iOS −19,9%, khác với hai giả thuyết còn treo từ báo cáo 17/08 (regression v6.8.0; thay thế bằng ChatGPT) — cả hai vẫn ở mức ⚠️ Hypothesis.

Chi tiết theo điểm bung, JP 16 ngày (gộp `dict`+`search` vì hai nền đặt tên khác nhau cho cùng luồng tra cứu):

| Điểm bung | Lượt Android | CR Android | Lượt iOS | CR iOS |
|---|--:|--:|--:|--:|
| AI (chat / ngữ pháp / phát âm / dịch) | 1.757 | 1,94% | 6.278 | 1,58% |
| `write` (luyện viết) | 987 | 6,69% | 1.754 | 5,82% |
| `notebook` (sổ tay) | 856 | 8,53% | 1.368 | 10,23% |
| Tra cứu (`dict` + `search`) | 408 | 1,96% | 1.353 | 3,77% |
| `offline` | 459 | **13,94%** | 1.142 | **12,87%** |
| `transimage` | 280 | **15,00%** | 708 | 6,64% |
| `test` (thi thử) | 116 | 4,31% | 284 | **17,96%** |
| **Tổng** | **4.992** | **5,97%** | **13.622** | **5,04%** |

`offline` và `transimage` là hai điểm bung mạnh nhất của Android (13,9% và 15,0%) nhưng lượt bung rất nhỏ. Ngược lại, điểm bung ở luồng **tra cứu chỉ chuyển đổi 1,96%** dù tra cứu là hành vi chiếm 43% lượt xem của người dùng JP (`knowledge-base/insights/jp.md`) — con số này là cảnh báo trực tiếp cho lever giới hạn tra cứu nhanh ở §3.6.

### 3.4 Tầng ④ chưa dùng được để đặt mục tiêu

Tỷ lệ `đơn ghi sổ ÷ lượt bấm mua` cho Android JP 18,7% và iOS JP 34,5%, nhưng **chỉ số này không phải tỷ lệ hoàn tất thanh toán thuần**. Bằng chứng: TW cho 215–225% ở cả hai nền — số đơn nhiều hơn số lượt bấm mua. Nguyên nhân là tử số (đơn ghi sổ BM) bao gồm **đơn gia hạn**, vốn không đi qua màn paywall. Tệp càng dày thì đơn gia hạn càng nhiều, nên chỉ số này tự động đẹp hơn ở nền tảng có tệp sâu — đúng bằng cái đang chênh giữa iOS và Android.

Ngoài ra, **59% doanh thu JP đi qua chuyển khoản ngoài store** nên một phần đơn hoàn tất trễ và ngoài ứng dụng.

Đã loại được một giả thuyết: **không phải do khác phương thức thanh toán** — tỷ trọng chuyển khoản Android 59,4% gần bằng iOS 58,8%.

⇒ Không đặt mục tiêu cho tầng này trước khi tách được đơn mua mới khỏi đơn gia hạn. Đây là hạng mục đo lường, không phải hạng mục hành động.

### 3.5 Ba giả thuyết bị loại — và ba đính chính với báo cáo 17/08

**(a) Tăng giá 21/01/2026 không để lại dấu trên CR.**

Cửa sổ cân xứng 20 ngày, cùng lịch hai năm (tránh dính CR cao bất thường của cuối tháng 12):

| Nền | Năm | CR 01–20/01 | CR 21/01–09/02 | Thay đổi |
|---|---|--:|--:|--:|
| Android | 2025 | 1,064% | 0,803% | −24,5% |
| Android | 2026 | 0,932% | 1,040% | **+11,5%** |
| iOS | 2025 | 3,957% | 3,814% | −3,6% |
| iOS | 2026 | 4,453% | 5,925% | **+33,1%** |

Cả hai nền đều **tăng** sau mốc giá, trong khi cùng cửa sổ năm 2025 đều giảm.

Kiểm chứng chéo bằng cơ cấu gói: phần sụt YoY của Android trong T2–T3/2026 tập trung ở **Lifetime** (T2: 179 → 108 đơn; T3: 233 → 122) — gói **gần như không đổi giá** (+3,5%). Gói bị tăng giá mạnh (1 năm, +50% ở bậc sale) lại có số đơn Android **tăng** +8,6% YoY cả kỳ. Cấu trúc này không khớp với một cú sốc giá.

→ **Đính chính 1:** kết luận "cú tăng giá 21/01/2026 CÓ bóp CR đầu 2026" (báo cáo 17/08 §0, §3.1, §3.3) không được dữ liệu ủng hộ. Con số −25% YoY của T2–T3 đến từ việc **nền so sánh 2025 đang trên đà tăng nhanh** (CR Android 2025 đi từ 0,903% tháng 1 lên 2,002% tháng 5), không phải từ một cú sập sau mốc giá.

**(b) Không phải bài toán cơ cấu gói.** Tỷ trọng Lifetime giữ 69,2% → 67,6% trên Android và 69,5% → 69,3% trên iOS. Mức sụt trải đều các nhóm gói.

**(c) Không kết luận được "người dùng từ quảng cáo chuyển đổi kém hơn".** Sổ BM không gắn đơn với nguồn. Hồi quy `Số đơn ~ Người dùng từ quảng cáo + Người dùng organic` trên 19 tháng:

| Nền | Mẫu | CR quảng cáo | CR organic | R² |
|---|---|--:|--:|--:|
| Android | Cả kỳ (n=19) | 3,08% | 0,60% | 0,150 |
| Android | Chỉ 2025 (n=12) | 2,43% | 1,12% | 0,213 |
| Android | Chỉ 2026 (n=7) | 3,64% | 0,00% | −0,715 |
| iOS | Cả kỳ (n=19) | 6,88% | 7,22% | −0,004 |
| iOS | Chỉ 2025 (n=12) | 1,60% | 12,16% | 0,078 |
| iOS | Chỉ 2026 (n=7) | 11,80% | 0,00% | 0,663 |

Trên iOS hệ số **đảo hoàn toàn** giữa hai năm. Trên Android hướng nhất quán hơn (bootstrap 300 lần: CR quảng cáo trung vị 3,15%, khoảng 5–95% là 1,90–4,15%; CR organic trung vị 0,55%, khoảng 0,00–1,51%) nhưng R² 0,15 vẫn quá thấp để làm căn cứ hành động.

→ **Đính chính 2:** luận điểm "mix shift Ads +25%/Org −22% → nhiều người dùng paid CR thấp hơn" (báo cáo 17/08 §1 iOS P1(a), §3.2) **không có dữ liệu chứng minh**. Nếu tín hiệu Android có thật thì nó chỉ **chiều ngược lại**.

→ **Đính chính 3:** "Android CR +6% phần lớn là artifact mẫu số" (§3.1 báo cáo 17/08) sai về cơ chế — §3.1 ở trên chứng minh mẫu số co lại **không** tạo ra được mức tăng đó. Kết luận thực tế nặng hơn: CR Android **đi ngang**, và giảm thật trong T2–T4.

### 3.6 Đòn bẩy và cỡ tác động

Nền tính: JP Android 01–08/08, CR 1,131%. Mỗi kịch bản chỉ đổi một tầng.

| # | Đòn bẩy | Hệ số | CR mô phỏng | Rủi ro |
|:---:|---|--:|--:|---|
| 1 | Paywall AI 1,94% → 4,04% (nửa mức ngoài AI) | 1,12× | **1,268%** (+12%) | Thấp nhất — chỉ đổi nội dung chào, không chạm giá, không chạm trải nghiệm miễn phí |
| 2 | Mật độ bung 3,96% → 5,00% (+26%, thận trọng) | 1,26× | **1,428%** (+26%) | Trung bình — siết trải nghiệm miễn phí, phải kèm hàng rào retention |
| 3 | Gộp (1) + (2) | 1,41× | **1,598%** (+41%) | — |
| — | Mật độ bung 3,96% → 8,79% (mức Android VN) | 2,22× | 2,510% (+122%) | **Không khuyến nghị** — Android đã bung dày gấp đôi iOS trên tệp mỏng; đẩy tiếp là đánh đổi retention |
| — | Tầng ④ 18,7% → 30,8% | 1,65× | 1,863% (+65%) | **Chưa dùng được** — chỉ số lẫn đơn gia hạn, xem §3.4 |

**Trần thực tế của phía paywall trên Android là kịch bản 3: khoảng +41%,** đưa CR từ 1,131% lên ~1,6% (và ở mùa cao T5–T7 là từ 2,451% lên ~3,4%). Không có đường nào từ phía paywall đưa Android chạm mức 6,5% của iOS.

**Về lever giới hạn lượt tra cứu nhanh/ngày (DOC-0688 v8, 14/08/2026):** đây là cách hiện thực hoá kịch bản (2). Tài liệu ghi rõ giá trị giới hạn cấu hình qua Remote Config và là *"tham số cần chốt"* — MKT nên giành quyền thiết kế A/B cho con số này. Hai điều kiện bắt buộc: (i) điểm bung ở luồng tra cứu hiện **chỉ chuyển đổi 1,96%**, thấp hơn nhiều mức 8,09% của phần còn lại, nên mỗi lượt bung thêm ra ít đơn hơn kỳ vọng; (ii) đây là lever duy nhất siết trực tiếp hành vi cốt lõi của 43% lượt xem, mà tệp Android vốn đã mỏng — **rủi ro retention là thật và phải đo song song**.

### 3.7 Hai bối cảnh phải giữ trong đầu khi đọc mọi con số CR của JP

**JP là thị trường sống bằng quảng cáo ở mức khác hẳn phần còn lại.** Jan–Jul 2026:

| Thị trường | CR Android | CR iOS | iOS/Android | Admob % doanh thu Android | Admob % doanh thu iOS |
|---|--:|--:|--:|--:|--:|
| **JP** | **1,685%** | **6,491%** | 3,85× | **45,8%** | **40,5%** |
| VN | 1,348% | 2,833% | 2,10× | 14,9% | 9,4% |
| TW | 1,395% | 3,374% | 2,42× | 14,9% | 7,6% |
| ID | 0,384% | 1,560% | 4,06× | 17,5% | 8,9% |
| US | 1,533% | 1,359% | 0,89× | 8,6% | 5,8% |

1. **CR Android của JP đang là mức cao nhất trong các thị trường Android.** Bài toán không phải "Android JP hỏng so với thị trường khác", mà là "Android JP thấp so với iOS JP ngay trong cùng thị trường, cùng sản phẩm" — và §3.2 cho thấy phần lớn khoảng cách đó là quy mô tệp, không phải chất lượng chuyển đổi.
2. **Mọi lever tăng CR ở JP đều lấy đi một phần Admob.** Với 45,8% doanh thu Android đến từ quảng cáo, chuyển một người xem quảng cáo thành người trả tiền là **đổi nguồn thu**, không phải cộng thêm thuần. Đề bài lần này là CR nên không hạch toán phần đó ở đây, nhưng khi trình phương án lên phải kèm ước tính Admob mất đi (route Finance).

---

## 4. Hành động

| # | Ưu tiên | Nền | Hành động | Điều kiện | Owner |
|---|:---:|---|---|---|---|
| 1 | P1 | Cả hai | **Đổi nội dung paywall tại điểm chạm AI** — không chào gói AI cho người vừa chạm giới hạn AI; thử chào gói hero. Tác động lớn nhất trên iOS (45,1% lượt hiển thị) | A/B nội dung, giữ nguyên giá | Monetization/Product |
| 2 | P1 | Cả hai | **Tách đơn mua mới khỏi đơn gia hạn** trong sổ BM, và dựng phễu sau `Buy_Click` | Không đặt mục tiêu cho tầng ④ trước khi có số sạch | Data/Product |
| 3 | P2 | iOS trước, Android sau | **Giành quyền thiết kế A/B cho giá trị "giới hạn lượt tra cứu nhanh/ngày"** (DOC-0688). Thử trên iOS trước vì tệp dày, rủi ro retention thấp hơn | Chốt trước khi Product đặt mặc định; hàng rào retention D7 + Admob/người dùng | MKT + Product |
| 4 | P2 | Android | Tăng lượt bung ở `offline` và `transimage` (chuyển đổi 13,9% và 15,0%, lượt hiện rất thấp) | Không đổi giá | Product |
| 5 | P3 | iOS | Kiểm tra vì sao `test` (thi thử) chuyển đổi 17,96% trên iOS nhưng chỉ 4,31% trên Android — chênh lệch bất thường giữa hai nền ở cùng một điểm bung | Đối chiếu nội dung paywall hai nền | Product |
| 6 | P3 | iOS | Verify hai giả thuyết còn treo: regression v6.8.0, thay thế bằng ChatGPT | Crash/ANR + phân bố phiên bản + đọc review theo phiên bản | Product/QA |

Bài toán lượt cài Android (−32,7% YoY) **không nằm trong đề bài này** và không được dùng để thay thế nó. Nó vẫn thuộc UA/ASO — chạy song song, đo riêng. Điều duy nhất phải mang sang: tầng ① chặn trần CR Android, nên KPI CR đặt cho Android trong quý tới nên là **+20% đến +40%**, không phải "bằng iOS".

---

## 5. Đo lường

- **Chỉ số chính của mọi can thiệp CR là bốn tầng, báo cáo đủ cả bốn:** `độ sâu tệp × mật độ bung × CR ý định × tỷ lệ ghi đơn`. Báo mỗi CR cuối là cách bài toán Android bị che suốt 19 tháng.
- **Mẫu số của mật độ bung phải là lượt mở app, không phải lượt cài.** Chính lỗi mẫu số này tạo ra kết luận ngược trong bản nháp đầu của báo cáo.
- **Hàng rào bắt buộc khi động vào giới hạn tra cứu:** giữ đồng thời retention D7 và Admob trên mỗi người dùng. Ngưỡng dừng: retention D7 giảm quá 5% tương đối, hoặc Admob/người dùng giảm nhanh hơn mức tăng Transfer/người dùng.
- **Cấm đo trước/sau.** Cả hai nền có mùa vụ JLPT rất mạnh (CR đỉnh T5–T6, đáy T1–T2 và hậu kỳ thi T7–T8). Mọi kết luận phải từ A/B đồng thời, chia nhóm ngẫu nhiên tại first-open, tách nhóm theo nền tảng trước khi gộp.
- **Cửa sổ đo tối thiểu:** với khoảng 9,3 đơn/ngày trên Android, một phép A/B chia đôi cần vài tuần để phát hiện mức chênh 20%. Tính MDE trước khi chạy; nếu thiếu power thì kết luận chỉ ở mức định hướng.
- **Kéo lại phễu GA4 định kỳ:** dữ liệu xuất thô GA4 chỉ giữ khoảng 60 ngày (bảng sớm nhất hiện có là 18/06/2026). Muốn có chuỗi thời gian cho bốn tầng thì phải kéo đều đặn, không thể truy hồi.

---

## 6. Note

### Phương pháp
- Đọc trực tiếp 585 ngày/nền từ BM JP. Mọi phép YoY của iOS đã trừ 10.389 lượt cài organic ảo ngày 2025-03-04.
- Phễu §2.3 ghép GA4 với BM **đúng 8 ngày 01–08/08/2026** (giới hạn bởi ngày cuối của sổ BM). Phễu §3.3 dùng đủ 16 ngày 01–16/08 vì không cần ghép BM.
- Đã kéo mới `path_to_paywall` (HomeScr_Show → PaywallScr_Show) và `activation_onboarding` có tách thị trường, 4 thị trường × 2 nền — đây là nguồn của mẫu số "lượt mở app". Chi phí quét: 27,5 GiB, nằm trong hạn mức miễn phí tháng.
- Kiểm định tỷ lệ bằng sai số chuẩn nhị thức. Hồi quy nguồn dùng bình phương nhỏ nhất có ràng buộc không âm + bootstrap 300 lần.
- Sự kiện giá dùng cửa sổ cân xứng 20 ngày trước/sau cùng lịch hai năm, thay vì YoY theo tháng (YoY theo tháng bị nền 2025 đang tăng nhanh làm nhiễu).

### Caveat
- **Hai phễu đếm lượt paywall theo hai mốc neo khác nhau:** `path_to_paywall` chỉ đếm lượt paywall xảy ra sau một lượt mở app trong cùng ngày (2.115 lượt Android), còn `monetization_feature` neo thẳng vào lượt paywall (3.110 lượt Android cùng 8 ngày). Tầng ② dùng phễu thứ nhất, tầng ③ dùng phễu thứ hai. Sai lệch này giải thích chênh 6% giữa tích bốn hệ số và khoảng cách CR thực tế.
- **Tầng ④ chưa sạch** — lẫn đơn gia hạn, xem §3.4. Không dùng để đặt mục tiêu.
- **Độ sâu tệp (①) không phải retention thuần:** nó là `lượt mở app ÷ lượt cài trong kỳ`, nên lượt cài giảm cũng làm chỉ số tăng. Android JP có lượt cài giảm 32,7% YoY nên một phần con số 18,9 đến từ mẫu số co lại. Kết luận "tệp iOS dày hơn 4,9 lần" dựa trên **số tuyệt đối** lượt mở app (260.336 so với 53.378), không phụ thuộc mẫu số này.
- **Nhãn điểm bung không đồng nhất giữa hai nền:** iOS ghi `search` còn Android ghi `dict` — đã gộp thành một dòng "Tra cứu" thay vì kết luận Android thiếu điểm bung.
- **Cửa sổ 01–16/08 là hậu kỳ thi JLPT 05/07**, giai đoạn CR thấp nhất năm trên cả hai nền. Tỷ lệ giữa các tầng ổn định hơn mức tuyệt đối, nhưng mức tuyệt đối trong §2.3 và §3.6 không đại diện cho cả năm.
- **Không có LTV theo nhóm nguồn**, nên mọi khuyến nghị ở đây tối ưu **tỷ lệ chuyển đổi**, không tối ưu lợi nhuận.
- **Chưa hạch toán phần Admob mất đi** khi CR tăng — xem §3.7.

### Nguồn
- `Raw Data/Business Metrics/2026/MA_busMetrics_JP_{Adr,iOS}_2025-01_2026-08-08.csv`
- `Raw Data/Business Metrics/2026/MA_busMetrics_{JP,VN,TW,ID,US}_{Adr,iOS}_Q{1,2,3}_2026.csv`
- `Raw Data/Business Metrics/Sales Package Structure/{2025,2026}/MA_salesPkgMix_byMarketPlatform_*.csv`
- `Raw Data/GA4/funnels/{monetization_feature,path_to_paywall,activation_onboarding}_{20260801_20260804,20260805_20260808,20260809_20260812,20260813_20260816}.csv`
- `Raw Data/GA4/funnels/monetization_feature_20260623_20260625.csv` (cửa sổ đối chiếu thứ hai)
- SRS sản phẩm (eUp Docs): DOC-0086 Paywall v2 (10/08/2026) · DOC-0688 Dialog tra cứu nhanh v8 (14/08/2026) · DOC-0676 Chuyển toàn app AI sang Token/ngày
- `knowledge-base/insights/jp.md` · `knowledge-base/product/packages-pricing.md` · `knowledge-base/data-notes/metric-definitions.md`
- Báo cáo tiền nhiệm: `Reports/Business/jp/2026/08/jp_business_all_20260817_cr-diagnosis-nu-offer_2025-01_2026-07.md`
