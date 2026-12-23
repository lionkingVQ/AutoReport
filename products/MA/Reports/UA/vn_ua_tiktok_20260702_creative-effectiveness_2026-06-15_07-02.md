# Phân tích Creative — Campaign TikTok `VN_MA_All_LuongTD_15062026`

> **Report Date:** 02/07/2026
> **Period:** 15/06/2026 – 02/07/2026 (17 ngày, campaign đang chạy)
> **Nguồn:** TikTok Ads API (report/integrated, data_level = AUCTION_AD + AUCTION_CAMPAIGN), pull live 02/07/2026
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** ua-paid-ads-specialist (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **QC:** Đã qua The Evil (Sharp) — verdict lần 1 Weak 3/10; report này là **bản đã sửa** sau phản biện (xem §7).

---

## ⚠️ Đọc trước: giới hạn nền tảng của phân tích này

Ba ràng buộc khiến report này **KHÔNG thể xếp hạng "creative nào tốt nhất"**, chỉ có thể **mô tả thuật toán đã làm gì** + đặt giả thuyết cần test:

1. **Đây là campaign Smart+ (thuật toán tự phân bổ ngân sách + audience).** Creative nào được nhiều tiền → tự nhiên có nhiều conversion và CPA thấp. Dùng CPA để nói "creative này thuyết phục hơn" là **suy luận vòng** (được scale ⇒ CPA thấp, không phải CPA thấp ⇒ đáng scale). Muốn so creative công bằng phải tách ad group ngân sách cố định per creative — campaign này không làm vậy.
2. **"Conversion" = phiên tương tác landing page** (goal ENGAGEMENT_SESSION), **KHÔNG phải install/đơn/doanh thu.** Placement gồm cả Pangle + App Bundle (dễ tạo phiên rác/mis-click). Chưa có dữ liệu chất lượng phiên (bounce, time-on-page) → không biết "phiên" là người thật vào đọc hay auto-play bounce.
3. **Các creative chạy số ngày rất khác nhau** (17 ngày vs 3 ngày) và **cỡ mẫu lệch tới 60 lần** (C1 8.885 conv vs C9 133 conv) → so CPA trực tiếp giữa chúng không sạch.

→ Vì vậy report tách bạch: **§1–§2 = số liệu quan sát (cứng)**; **§3 = mô tả thuật toán phân bổ**; **§4 = giả thuyết + confound chưa loại**; **§5 = hành động (kèm điều kiện falsify)**.

---

## 0. Bối cảnh campaign

| Thuộc tính | Giá trị | Ý nghĩa |
|---|---|---|
| Objective | WEB_CONVERSIONS / Landing Page | Dẫn traffic về landing page, không phải App Install |
| Loại | **Smart+ (SMART_PLUS)** | Thuật toán tự chia ngân sách + audience giữa creative |
| Optimization goal | **ENGAGEMENT_SESSION** | "Conversion" = phiên tương tác LP, không phải đơn |
| Ngân sách | 300.000đ/ngày (dynamic), thực chi ~260k/ngày | Chưa chạm trần |
| Target | VN, 18–24 & 25–34 | |
| Placement | Tự động: **TikTok + Pangle + Global App Bundle** | Pangle/App Bundle = rủi ro phiên chất lượng thấp |
| Creative | 13 video (Spark/UGC), 1 ad group | |

---

## 1. Tổng quan campaign (17 ngày)

| Chỉ số | Giá trị |
|---|---|
| Chi tiêu | **4.424.396đ** |
| Impressions | 568.687 |
| Clicks | 26.411 |
| CTR trung bình | 4,64% |
| CPC trung bình | 168đ |
| CPM trung bình | 7.780đ |
| Conversions (phiên LP) | 13.086 |
| CPA trung bình | 338đ / phiên |

---

## 2. Số liệu quan sát từng creative (sắp theo chi tiêu)

Số học đã tính lại 100% khớp (The Evil xác nhận). Cột **"Đủ mẫu?"** đánh dấu creative có ≥400 conversion — dưới ngưỡng thì CPA nhiễu, KHÔNG dùng để xếp hạng.

| # | Góc creative | Ngày chạy | Chi tiêu | %NS | CTR | CPC | CPM | Conv | CPA | CVR | Watch/user | Đủ mẫu? |
|---|---|---|---|---|---|---|---|---|---|---|---|:---:|
| C1 | "Mazii theo tớ 3 năm" — testimonial (Spark, tag @Từ điển Mazii) | 17 | 2.649.219 | 59,9% | 5,10% | 187 | **9.587** | 8.885 | 298 | 63,0% | 8,9s | ✅ |
| C2 | "tuần sau thi rùi mng ơiii" — urgency (nạp 29/06, dark post) | **~3** | 679.037 | 15,3% | 3,82% | 86 | **3.288** | 1.955 | 347 | 24,8% | 30,5s | ✅ |
| C3 | "Hành trình sống chung P26" — series | 17 | 267.609 | 6,0% | 3,19% | 382 | 12.212 | 488 | 548 | 69,7% | 10,3s | ✅ |
| C4 | "nhả vía đỗ đạt — mã NHAVIA 50%" — offer | 17 | 245.335 | 5,5% | **9,30%** | 157 | 14.610 | 586 | 418 | 37,5% | 25,2s | ✅ |
| C5 | "Cả công ty chăm chỉ" — BTS | 17 | 118.763 | 2,7% | 4,37% | 340 | 14.860 | 234 | 507 | 67,1% | 9,7s | ⚠️ nhỏ |
| C6 | "Tra cứu từ vựng mọi lúc mọi nơi" — feature | 17 | 100.928 | 2,3% | 7,21% | 288 | 20.779 | 192 | 525 | 54,9% | 23,2s | ⚠️ nhỏ |
| C7 | "JLPT gì chưa người đẹp" — hook | 17 | 87.480 | 2,0% | 5,41% | 299 | 16.194 | 173 | 505 | 59,3% | 12,1s | ⚠️ nhỏ |
| C8 | "Mẹo học kanji, từ vựng, ngữ pháp" — tips | 17 | 86.784 | 2,0% | 5,64% | 355 | 20.042 | 144 | 602 | 59,0% | 14,2s | ⚠️ nhỏ |
| C9 | "Chuẩn bị kì thi jplt tháng 7" — exam prep | 17 | 81.651 | 1,8% | 6,71% | 331 | 22.284 | 133 | 613 | 54,1% | 17,9s | ⚠️ nhỏ |
| C10 | "Sắp thi jlpt... học gì chưa" — urgency (nạp 18/06) | 14 | 67.279 | 1,5% | 2,79% | 200 | 5.586 | 186 | 361 | 55,4% | 6,3s | ⚠️ nhỏ |
| C11 | "học thui mng oii (mã MK1012)" — promo | 17 | 40.097 | 0,9% | 3,87% | 117 | 4.545 | 110 | 364 | 32,3% | 34,9s | ⚠️ nhỏ |
| C12 | "Cần làm gì chuẩn bị kì thi JLPT" | 17 | 214 | 0,0% | — | — | — | 0 | — | — | — | ❌ ~0 impr |
| C13 | "Nhập mã TAN198" (nạp 02/07) | 0 | 0 | 0,0% | — | — | — | 0 | — | — | — | ❌ mới lên |

> **Chỉ 4/13 creative (C1–C4) đủ mẫu để bàn CPA.** C5–C11 dưới 250 conv → chênh lệch CPA giữa chúng (vd C8 602 vs C7 505) nằm trong khoảng nhiễu, KHÔNG kết luận "cái nào kém hơn". C12/C13 không có dữ liệu.

---

## 3. Thuật toán đã phân bổ thế nào (mô tả, không phải xếp hạng chất lượng)

### 3.1. Smart+ dồn ~75% ngân sách vào 2 creative
- **C1 ăn 59,9% ngân sách** và tạo 67,9% tổng phiên; **C2 (nạp 29/06) ăn 15,3% chỉ trong ~3 ngày.** Còn lại 11 creative chia nhau ~25%.
- C1 có **CPA thấp nhất (298đ) trên metric được tối ưu** → hợp lý là thuật toán dồn tiền vào nó. Nhưng lưu ý: **C1 KHÔNG rẻ về CPM** — CPM 9.587đ, gấp ~2,9 lần C2 (3.288đ). C1 nhận impression *đắt* (nhiều khả năng in-feed TikTok premium) nhưng chuyển đổi tốt (CVR 63%) nên CPA thấp. Nói "thuật toán dồn tiền vào creative rẻ" là **sai** — nó dồn vào creative có CPA-trên-phiên thấp, không phải CPM thấp.

### 3.2. Điều KHÔNG suy ra được từ việc C1 được scale
C1 khác toàn bộ creative còn lại ở **ít nhất 3 biến chưa tách được** — nên **không quy CPA thấp của C1 cho riêng góc "testimonial/Peer Voice"**:

| Biến confound | C1 | Phần còn lại | Vì sao quan trọng |
|---|---|---|---|
| Social proof sẵn có | **3.981 like + 2.116 profile visit** (Spark trên post organic đã có traction) | C2 like=0 (dark post); còn lại 1–123 like | TikTok ưu tiên post có engagement organic sẵn → lợi thế phân phối độc lập với nội dung |
| Số ngày chạy | 17 ngày (đã ổn định) | C2 chỉ ~3 ngày (còn learning, đo ở cửa sổ sát kỳ thi urgency mạnh) | So CPA 17 ngày với 3 ngày = so táo với cam |
| Audience pocket | Do thuật toán gán (không quan sát được) | Khác nhau | CPA thấp có thể do audience/placement, không do creative |

→ **"Peer Voice thắng" là prior áp ngược, không phải mechanism chứng minh từ campaign này.** Cần A/B test có kiểm soát mới tách được (§5).

### 3.3. Tín hiệu hook/hold (đọc riêng, KHÔNG nối với CVR)
- **Watch time là hành vi TRƯỚC click; CVR là phiên SAU click** — hai phễu ở hai phía đối diện cú click, không có cơ chế trực tiếp để độ dài xem video làm tăng/giảm tỉ lệ phiên-sau-click. (Bản trước em nối sai "giữ chân giỏi ≠ chuyển đổi giỏi" — đã gỡ.)
- Quan sát đúng phễu trước-click: **C4 (offer 50%) CTR cao nhất 9,30%** — lời mời giảm giá rõ ràng kích click mạnh nhất. **C10 hook yếu** (watch 6,3s, CTR 2,79% thấp nhất). **C2/C11 giữ người xem lâu** (30–35s) — tín hiệu video giữ chân tốt, nhưng đây là tín hiệu *chất lượng xem*, không tự động thành *chuyển đổi*.

---

## 4. Giả thuyết cần test + cờ rủi ro

**Giả thuyết (chưa chứng minh):**
- **GT1 — Social proof Spark là driver phân phối (không phải angle):** C1 được scale phần lớn nhờ post đã có 3.981 like organic. *Cách test:* chạy Spark một post feature/urgency đã có traction organic tương đương → nếu cũng được scale, driver là social proof chứ không phải "testimonial".
- **GT2 — C4 hút "deal-seeker" nông, không phải "click chất lượng cao":** C4 CTR 9,30% cao nhất NHƯNG CVR sau click chỉ 37,5% (thấp hơn C1 63%, C3 69,7%). CTR cao + CVR thấp = người bấm vì thấy "giảm 50%" rồi bỏ. *Phải giải thích tín hiệu ngược này TRƯỚC khi coi C4 là traffic tốt.*

**Cờ rủi ro:**
1. **Concentration risk:** 60% ngân sách + 68% conversion dồn vào C1 (freq mới 1,36). Khi C1 fatigue (freq tăng, pool cạn) mà chưa có creative thay thế được nuôi đủ mẫu → campaign mất trụ đột ngột.
2. **C2 freq 3,60 chỉ trong ~3 ngày** → bão hòa nhanh; nhưng vì mới 3 ngày nên chưa kết luận được C2 tốt hay xấu.
3. **C12 KHÔNG bị từ chối nội dung:** trạng thái `AD_STATUS_DELIVERY_OK` + ENABLE từ 15/06 (đã verify) → được duyệt bình thường, chỉ là thuật toán không explore (winner-take-all dồn cho C1). Đừng loại góc creative này vì tưởng "bị reject".
4. **C13 (TAN198)** mới lên 02/07, chưa có data.

---

## 5. Hành động (mỗi mục kèm điều kiện thành công + falsify + rollback)

> **Ràng buộc timeline cứng:** JLPT tháng 7/2026 rơi **Chủ nhật 05/07** — còn ~3 ngày. Creative mới cần 3–4 ngày learning (chính C13 minh chứng). **⇒ KHÔNG kịp sản xuất creative mới cho kỳ tháng 7.** Chỉ điều chỉnh creative đang chạy là kịp; sản xuất mới → nhắm kỳ JLPT tháng 12/2026.

| # | Hành động | Kịp 05/07? | Ngưỡng thành công / review | Điều kiện falsify / rollback |
|---|---|:---:|---|---|
| 1 | **Để nguyên Smart+ tiếp tục phân phối** (KHÔNG can thiệp tay sát kỳ thi — tránh kích re-learning cả ad group) | ✅ | Theo dõi freq C1 & CVR hằng ngày tới 05/07 | Nếu freq C1 > 2,5 **và** CVR C1 tụt >10% tuần-qua-tuần → bơm biến thể / mở audience |
| 2 | **Đặt exit rule: tắt các creative urgency mùa thi (C2, C10, "tuần sau thi") ngày 06/07** | ✅ | Sau kỳ thi urgency = 0, tránh chạy vô nghĩa | — (rule cứng theo lịch) |
| 3 | **Sản xuất 2–3 biến thể testimonial + urgency cho kỳ JLPT 12/2026** (KHÔNG kỳ vọng tác động tháng 7). Ưu tiên dạng **Spark trên post đã seed organic** (để test GT1) | ❌ (nhắm T12) | Biến thể mới đạt CPA ≤ ~1,2× CPA C1 sau ≥N ngày & ≥400 conv | Nếu biến thể testimonial **dạng dark post** (chưa seed organic) CPA cao hơn hẳn C1 → **GT1 đúng** (driver là social proof, không phải angle) → chuyển chiến lược sang "seed organic trước, boost sau" |
| 4 | **Kiểm chứng GT2 về C4 trước khi tách campaign:** verify (a) landing page đã gắn pixel purchase/attribution? (b) volume đơn thật/tuần từ TikTok ≥ ~50? | ✅ (chỉ verify) | Nếu đủ 2 điều kiện → mới tạo campaign tối ưu purchase test C4 | Nếu đơn thật < 50/tuần → **KHÔNG tách** (campaign purchase sẽ kẹt learning, tệ hơn hiện tại) |
| 5 | **Đối chiếu mã KM ↔ đơn thật — cần định nghĩa phương pháp, không làm sơ sài:** attribution window cố định (vd 7 ngày), baseline pre-campaign, phân bổ theo tỷ trọng khi mã dùng đa kênh (organic/email/push/KOL) | Sau kỳ thi | Biết creative nào ra đơn thật | **Lưu ý:** C1 (creative scale nhất) KHÔNG gắn mã → nhánh "C1 ra tiền" không đo được bằng cách này. Muốn đo C1 → gắn UTM/param riêng vào landing URL |

**Đã BỎ đề xuất "cắt nhóm feature-tips C6/C8/C9"** (bản trước): nhóm này chỉ chiếm 6,1% ngân sách (~16k/ngày) mà thuật toán ĐÃ tự bóp — can thiệp tay để giành lại phần nhỏ đó = công sức > kết quả, lại làm nghèo pool explore của Smart+. Để nguyên.

---

## 6. Giới hạn dữ liệu (để không over-claim)
- **Suy luận vòng đã tránh:** không dùng CPA-per-session của campaign Smart+ để xếp hạng chất lượng creative (chỉ mô tả phân bổ). Xếp hạng thật cần A/B test ad group ngân sách cố định.
- **Metric = phiên tương tác, không phải đơn/doanh thu.** Chưa reconcile được ra tiền.
- **Chất lượng phiên chưa đo được:** placement gồm Pangle + App Bundle (dễ tạo phiên rác). API không trả breakdown theo placement (`dimensions: placement` bị từ chối) → **cần pull GA4/web analytics** (bounce rate, time-on-page, scroll depth, tỷ trọng Pangle vs TikTok in-feed) để biết phiên của C1 là người thật hay bounce. Nếu Pangle chiếm lớn → xếp hạng có thể đảo.
- **Cỡ mẫu + số ngày lệch lớn:** chỉ C1–C4 đủ mẫu; C1 (17 ngày) vs C2 (3 ngày) không so trực tiếp được.
- **Chưa phân tích nội dung video** (khung hình/thoại/OCR theo đường cong giữ chân): creative Spark/UGC chưa tải được file qua API. Cần link post để chạy bóc tách frame-level nếu muốn biết *tại sao giây thứ N rớt*.

---

## 7. Vết QC — sửa gì sau The Evil (lần 1: Weak 3/10)
6 lỗi Critical đã xử lý:
1. **Suy luận vòng** (CPA Smart+ → chất lượng creative): reframe §3 thành mô tả phân bổ; tách creative đủ mẫu/không.
2. **Lỗi số học "C1 rẻ":** sửa — C1 CPM 9.587đ, ĐẮT gấp ~3× C2, không phải creative rẻ.
3. **Attribution confound C1:** thêm bảng 3 biến chưa tách (Spark social proof / 17 ngày / audience pocket).
4. **Timeline bất khả thi:** JLPT 05/07 còn ~3 ngày → tách action kịp (chỉnh creative đang chạy) vs không kịp (sản xuất mới → nhắm T12).
5. **Mẫu nhỏ + survivorship:** thêm cột "Đủ mẫu?", chỉ C1–C4 bàn CPA; gỡ nhãn "C12 nội dung bị từ chối" (đã verify là DELIVERY_OK).
6. **Thiếu exit criteria/falsify/alternatives:** §5 mỗi action thêm ngưỡng thành công + điều kiện falsify + rollback; bỏ đề xuất cắt feature-tips (opportunity cost âm).

Ngoài ra: gỡ liên kết nhân quả sai watch-time → CVR (§3.3); thêm cờ chất lượng phiên Pangle (§6).
