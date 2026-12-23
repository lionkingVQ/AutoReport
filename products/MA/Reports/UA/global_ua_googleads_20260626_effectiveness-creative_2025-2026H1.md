# Google Ads Mazii — Đánh giá hiệu quả & Creative (text asset) | JP/VN/ID/TW, Android

> **Report Date:** 26/06/2026
> **Period:** 01/01/2025 → 26/06/2026 (so sánh PoP theo quý + YoY 2025 vs 2026H1)
> **Nguồn dữ liệu:** Google Ads API (account Eup.Mazii `637-038-7918`, kéo trực tiếp, read-only) — file trong `Raw Data/UA/Paid Ads/Google Ads/`. Lịch sử thay đổi: export UI (full 2025→6/2026).
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Claude (UA Paid Ads)
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Phạm vi & phương pháp (đọc trước khi dùng số)

**Scope:** chỉ project **MA (Mazii)** — đã lọc khỏi account chung (account còn chứa MH, BK, phần mềm macOS). Thị trường **JP, VN, ID, TW**. Platform **Android** (iOS chỉ 67 install toàn kỳ → bỏ). Network giữ những nguồn ≥5% tổng spend: **Search, Display, YouTube** (loại Search Partners <1%).

**Nền đo lường đã verify (Bước 0):**
- **"Conversions" = 100% "First open" = INSTALL thật** → CPI = cost/install đúng nghĩa.
- **`paid_ads_gg_cleaned.csv` bị nhân bản dòng ~7×** (cùng campaign, mọi ngày gg/API = đúng 7.00) → số tuyệt đối trong gg_cleaned SAI (phồng 7×); CPI/CTR thì đúng vì tử-mẫu phồng đều. **Báo cáo này dùng API account 637 làm nguồn chuẩn.** (Đã ghi cảnh báo cho team.)

**Caveat số liệu:**
- **Spend/CPI theo từng asset/theme là số Google PHÂN BỔ ước lượng** (App campaign nhiều asset chia nhau 1 impression). Vì vậy "ngân sách theo theme" trong report = **phân bổ tổng spend sạch theo tỉ trọng impression** (reconcile đúng tổng), mang tính **định hướng**, không phải con số kế toán.
- **CTR (clicks/impr) là chỉ số asset-level đáng tin nhất**; CPI-asset chỉ định hướng.
- **KHÔNG dùng performanceLabel của Google** (hộp đen) — mọi đánh giá tốt/kém tính từ chỉ số.
- `"(khác)"` = 18–45% copy chưa phân loại được bằng keyword → bức tranh theme chưa sạch hẳn (xem §7 Open items).

---

## 1. Tóm tắt điều hành

**Tổng spend MA (JP/VN/ID/TW, Android, 2025→6/2026): ~1,38 tỷ VND.** JP chiếm phần lớn (819tr), kế ID, TW, VN.

**Phát hiện chính:**
1. **CPI tăng ở 3/4 market (YoY):** JP +25%, ID +21%, VN +15%; TW gần như đi ngang (−3%). JP tăng đều **mọi quý, +51%** (5.497 → 8.309).
2. **JP — nguyên nhân CPI tăng (đã phân rã + loại nhánh):** **CPM +27%** (đấu giá đắt lên) + **dịch chuyển mix sang Display** (Search 47%→35%, Display 53%→62%; Display CPI ~9.100 đắt gấp ~1,6× Search ~5.800). **KHÔNG phải creative mệt** — CTR trong Search giữ phẳng ~4,5% suốt kỳ.
3. **Creative theme (text):** hero **"Từ điển"** là theme #1 toàn MA (28% impr) + CTR cao; nhưng **ở JP đã bị thay bằng JLPT** (Từ điển 26%→4,7%, JLPT 12%→33% impr share). **"Đọc/Tin tức" là theme dở** (CTR 0,2%, dồn ở TW) — đã được cắt trong 2026. *(Shift theme KHÔNG phải nguyên nhân CPI — xem #2; là quyết định phân bổ đáng test lại.)*
4. **Theme hiệu quả khác nhau rõ theo market:** JP → Dịch; ID → Từ điển + JLPT (CTR 7–8%); VN → Từ điển (CTR 11%); TW → mọi theme đều yếu.
5. **Quản trị:** công sức lệch khỏi tiền — VN bị chỉnh creative 160 lần dù spend nhỏ; JP (spend lớn nhất) ít thay đổi cấp campaign.

**Khuyến nghị trọng tâm (chi tiết §6):** App campaign **không ép được network/theme** → điều khiển theme bằng **bộ asset trong CHÍNH campaign** (giữ consolidate, tránh cannibalization khi tách camp); test lại "Từ điển" ở JP bằng cách cấp thêm asset từ điển; song song soi tCPA (đang đẩy volume sang Display) + CPM.

---

## 2. Hiệu quả tổng theo thị trường (YoY)

| Market | 2025 CPI | 2026H1 CPI | Δ | Vai trò |
|---|---:|---:|---:|---|
| JP | 6.047 | 7.538 | **+25%** | Spend lớn nhất, đắt & đang đắt thêm |
| TW | 8.140 | 7.855 | −3% | Đắt nhất, khó (CTR thấp mọi theme) |
| ID | 744 | 903 | +21% | Cỗ máy install giá rẻ, volume lớn |
| VN | 916 | 1.051 | +15% | Nhỏ, creative hiệu quả nhất |

So sánh liền kỳ (PoP) chi tiết của JP ở §4.

---

## 3. Phân tích theo Network

Spend toàn kỳ: **Search 64,5% · Display 25,1% · YouTube 9,7%** (Search Partners 0,8% — loại).

CPI & CTR theo market × network (toàn kỳ):

| Market | Search CPI / CTR | Display CPI / CTR | YouTube CPI / CTR |
|---|---|---|---|
| JP | 5.776 / 4,37% | 9.102 / 1,36% | 8.787 / 0,83% |
| TW | 6.490 / 3,82% | 9.333 / 1,53% | 10.432 / 1,48% |
| ID | 691 / 8,03% | 1.090 / 2,44% | 1.008 / 2,19% |
| VN | 864 / 8,99% | 1.385 / 1,97% | 1.028 / 1,55% |

**Đọc:** Search là nguồn hiệu quả nhất ở MỌI market (CTR cao + CPI thấp). Display/YouTube đắt gấp 1,5–2×. → Tỷ trọng spend dịch sang Display là bất lợi về CPI.

---

## 4. JP — Đào sâu theo quý

### 4.1 Tổng & xu hướng
| Quý | Spend (tr) | Installs | CPI | Search/Display/YouTube %spend |
|---|---:|---:|---:|---|
| 25Q1 | 106 | 19.360 | 5.497 | 74/25/0 |
| 25Q2 | 148 | 24.368 | 6.077 | 72/26/2 |
| 25Q3 | 155 | 25.138 | 6.146 | 66/30/4 |
| 25Q4 | 150 | 23.613 | 6.363 | 68/24/8 |
| 26Q1 | 132 | 19.147 | 6.919 | 76/19/5 |
| 26Q2 | 128 | 15.373 | **8.309** | 73/24/3 |

Spend đỉnh giữa 2025 (~155tr) → rút còn 128tr; installs 25k → 15k; **CPI tăng đều mọi quý**.

### 4.2 CPI tăng vì đâu — phân rã `CPI = CPM ÷ (CTR × CVR)` theo QUÝ (đẳng thức → fact)
| Quý | CPM | CTR (blended) | CVR (conv/click) | CPI |
|---|---:|---:|---:|---:|
| 25Q1 | 64.810 | 2,81% | 42,0% | 5.497 |
| 25Q2 | 74.654 | 2,84% | 43,3% | 6.077 |
| 25Q3 | 76.126 | 2,88% | 43,0% | 6.146 |
| 25Q4 | 68.614 | 2,39% | 45,1% | 6.363 |
| 26Q1 | 80.567 | 2,45% | 47,5% | 6.919 |
| 26Q2 | 82.197 | 2,24% | 44,1% | 8.309 |

- **CPM** tăng dần 64.810 → 82.197 (**+27%**) — đấu giá đắt lên (~nửa thiệt hại).
- **CTR blended** xuống bậc từ **25Q4** (2,88% → 2,39%) rồi 2,24% — nhưng KHÔNG do creative (xem 4.3).
- **CVR** ổn định 42–47% — sau click → install vẫn tốt, không phải vấn đề.

### 4.3 Root-cause CTR giảm — đã loại nhánh bằng test giữ-network-cố-định
CTR **trong từng network** (JP):
| Network | 25Q1 → 26Q2 |
|---|---|
| Search | 4,37% → **4,56%** (phẳng) |
| Display | 1,45% → 1,02% (−30%) |
| YouTube | 0,66% → 1,02% (tăng) |

Mix impression: **Search 47%→35%, Display 53%→62%**.

→ **Kết luận:** CTR blended giảm vì **spend dồn sang Display (CTR thấp cơ cấu)**, KHÔNG phải creative Search mệt (Search CTR phẳng). Nhánh "creative fatigue" bị falsify cho Search; nhánh "mix shift" được xác nhận. Display CTR mềm −30% là yếu tố phụ (chưa tách được creative vs placement).

### 4.4 Dịch chuyển theme creative theo QUÝ (impression share — text asset; residual "(khác)" ~5%, riêng 26Q2 ~18%)

| Theme | 25Q1 | 25Q2 | 25Q3 | 25Q4 | 26Q1 | 26Q2 |
|---|---:|---:|---:|---:|---:|---:|
| **Từ điển (hero)** | 26,4 | 28,3 | **30,6** | 17,7 | 7,8 | **1,3** |
| **JLPT/Thi** | 8,7 | 20,6 | 13,1 | 2,1 | 21,2 | **46,6** |
| **Dịch** | 21,0 | 14,7 | 23,9 | **45,8** | 18,6 | 8,9 |
| Kanji/Từ vựng/Sổ tay | 17,5 | 18,5 | 4,5 | 2,1 | 23,6 | 14,7 |
| Học chung/Tiện lợi | 15,3 | 8,1 | 19,9 | 29,7 | 20,2 | 9,6 |
| (khác) | 8,3 | 9,2 | 7,5 | 2,5 | 6,0 | 18,1 |

**Đọc theo quý (số cả-năm giấu các diễn biến này):**
- **Từ điển GIẢM DẦN từ 25Q4** (30,6% → 17,7 → 7,8 → 1,3%) — bỏ hero qua 3 quý, KHÔNG phải đổi đột ngột giữa 2 năm.
- **25Q4 = pha "Dịch + Học chung"** (Dịch 45,8%, Học chung 29,7%, JLPT chỉ 2,1%).
- **2026 = pha ramp JLPT** (21% → 47%), ăn vào chỗ Từ điển.
- Theme **đảo liên tục theo quý** → thử nghiệm nhiều, chưa có chiến lược theme ổn định.

**Quan trọng — đừng quy kết sai:** within-network CTR ổn (§4.3) → **shift theme này KHÔNG phải nguyên nhân CPI tăng** (nguyên nhân = mix Display + CPM). Đây là **quyết định phân bổ creative đáng TEST lại** (Từ điển là hero + chạy tốt ở ID/VN), KHÔNG phải lỗi đã chứng minh.

### 4.5 Cấu trúc tài khoản JP (fact)
- **Mỗi App campaign = 1 ad group** (Google cố định cho App campaign).
- Số text asset rất chênh: campaign chính `JP_MA_Trungdt_T4 (English)` đã cycle **209 headline / 201 description** (test rất nhiều); vài campaign JLPT chỉ **5 headline / 5 description** (tối thiểu).

---

## 5. Creative theme toàn MA (text asset, đánh giá bằng chỉ số)

Theme tốt/kém theo CTR + install/1k-impr (toàn kỳ):
- **Từ điển:** 28% impr, CTR 5,48%, install/1k 23,4 → theme lớn nhất & hiệu quả tốt.
- **Học chung/Tiện lợi:** CTR 4,32% (cao), volume nhỏ → tiềm năng mở rộng.
- **Kanji/Từ vựng** 3,79% · **Dịch** 3,35% · **JLPT** 3,41% — trung bình.
- **Đọc/Tin tức:** CTR 0,20%, install/1k 2,2 → **dở rõ rệt**, dồn ở TW, đã cắt 2026.

Theme hiệu quả **theo market** (CTR):
- **ID:** Từ điển 7,30% + JLPT 8,48% (mạnh nhất).
- **VN:** Từ điển **11,25%**, Kanji 7,30%, Học chung 7,71%.
- **JP:** Dịch 4,13% > Từ điển 2,38% (apportioned) — JP nghiêng Dịch.
- **TW:** mọi theme <2,5% — thị trường khó, cần nghĩ lại cách tiếp cận.

YoY 2025→2026H1: CTR cải thiện đều; JLPT tăng share 15%→23%; News bị cắt.

---

## 6. Phương án cải thiện

> **Ràng buộc nền tảng (quan trọng):** App campaign (UAC) **KHÔNG** cho: chọn network (Search/Display/YouTube), đặt keyword, hay rót budget cho 1 theme bên trong campaign — Google tự quyết. Đòn bẩy thật chỉ có: **(1) asset cấp cho campaign, (2) cấu trúc tách campaign, (3) tCPA/budget, (4) geo/ngôn ngữ.** Mọi khuyến nghị dưới đây nằm trong các đòn bẩy này.

### 6.1 Test lại theme "Từ điển" ở JP — bằng ASSET, KHÔNG tách campaign

> **Cảnh báo cannibalization (đã sửa khuyến nghị):** tách nhiều App campaign cùng app + cùng geo + cùng mục tiêu → **đấu nhau trong cùng auction + chia nhỏ learning** (mỗi camp cần đủ conversion/ngày mới thoát learning). Google khuyến nghị **CONSOLIDATE** cho App campaign. → **KHÔNG tách campaign chỉ để đo/re-fund 1 theme** — lợi đo lường không bù được hại performance.

Cách đúng (giữ 1 campaign):
- **Đẩy theme "Từ điển" bằng cách cấp thêm asset từ điển mạnh** (headline/description xoay quanh tra từ/tra nghĩa) vào CHÍNH campaign JP hiện tại — Google sẽ phục vụ asset nào chạy tốt. Hero bị cắt 26%→5% là do bộ asset hiện tại nghèo theme từ điển.
- **Đo theme bằng A/B THEO THỜI GIAN** (đổi bộ asset, đo before/after) hoặc chấp nhận số apportioned — KHÔNG chạy campaign song song cạnh tranh.
- **Chỉ tách campaign khi có lý do CẤU TRÚC thật, cannibalization thấp:** khác mục tiêu (Install vs in-app-action), khác geo, hoặc theme đủ lớn để nuôi riêng (đủ conversion thoát learning). KHÔNG tách thuần để đo.

### 6.2 Xử lý CPI tăng ở JP (đúng nguyên nhân: mix Display + CPM)
- Vì không ép được Search, đòn bẩy gián tiếp: **nuôi text asset mạnh + theme-coherent** (Search inventory chạy bằng text; Search CTR đang khoẻ 4,5%). Các campaign chỉ có 5 headline → **bổ sung thêm biến thể text chất lượng** để Google có nhiều "đạn" phục vụ trên Search.
- **Rà tCPA:** CPI tăng + Google đẩy Display ⇒ giả thuyết **tCPA đặt cao khiến Google gom volume rẻ trên Display**. **Test hạ tCPA từng nấc** (vd −10–15%) trên campaign JP, theo dõi 1–2 tuần: nếu install rời về Search/intent cao hơn + CPI hạ → đúng hướng. (Giả thuyết — phải đo, không chốt trước.)
- **CPM +27%** phần lớn ngoài tầm (cạnh tranh) — không "sửa" trực tiếp được; bù bằng CTR/CVR và cấu trúc.

### 6.3 Cách set Campaign / Ad group / Ad (App campaign)
- **Campaign — CONSOLIDATE là mặc định:** tách theo **market** (đang đúng). **KHÔNG tách thêm theo theme trong cùng market+mục tiêu** (cannibalization + chia learning). Chỉ tách thêm khi khác **mục tiêu** (Install vs in-app-action) hoặc cần **tCPA tier** riêng — và mỗi camp phải đủ conversion/ngày để thoát learning.
- **Ad group:** App campaign **chỉ 1 ad group/campaign** — không điều khiển được; bỏ qua.
- **Ad/asset (đây là nơi điều khiển theme):** nạp **đủ & đa dạng asset**, điều chỉnh **TỶ LỆ theme bằng số lượng/chất lượng asset** (muốn nhiều "Từ điển" → cấp nhiều headline/description từ điển mạnh). Giữ winner, thay loser định kỳ.
- **Đo theme:** A/B **theo thời gian** (đổi bộ asset → so before/after) hoặc chấp nhận số apportioned. Tách campaign để "đo sạch" KHÔNG đáng (hại performance > lợi đo).

### 6.4 Theo từng market
- **JP:** test lại Từ điển **bằng cách cấp thêm asset từ điển trong campaign hiện tại** (không tách camp) + rà tCPA + giữ Dịch (theme khoẻ ở JP). Mục tiêu: chặn đà CPI +51%.
- **ID:** cỗ máy rẻ — Từ điển + JLPT đang ăn; cân nhắc tăng budget nếu LTV cho phép (ngoài scope report này).
- **TW:** đắt + CTR thấp mọi theme + News dở → **rethink cách tiếp cận** (creative/messaging mới), không đổ thêm tiền vào cấu trúc hiện tại.
- **VN:** creative hiệu quả nhất (Từ điển CTR 11%) nhưng spend nhỏ — dư địa scale; giảm tần suất "vọc" thủ công (160 lần đổi) để Google ổn định learning.

---

## 7. Open items
- **Verify giả thuyết tCPA→Display** bằng lịch sử đổi tCPA (Bước 4) + CPM theo placement.
- Mở rộng deep-dive cho VN/ID/TW theo cùng khung JP (nếu cần).
- Theo dõi kết quả test "thêm asset Từ điển ở JP" (§6.4) sau 4–6 tuần.

*(Đã xong: phân loại text-creative theme — residual "(khác)" còn ~5% toàn MA.)*

---

## 8. So sánh kỳ (ghi chú phương pháp)
- **YoY:** 2025 (12 tháng) vs 2026H1 (6 tháng) — dùng CPI/tỷ lệ (chuẩn hoá), không so tổng tuyệt đối.
- **PoP (JP):** theo quý liền kề (§4.1) — momentum gần nhất cho thấy CPI 26Q2 (8.309) xấu hơn 26Q1 (6.919) rõ.

*Báo cáo dùng dữ liệu read-only; mọi đề xuất hành động cần A/B test có kiểm soát trước khi scale.*
