# Hiệu quả Creative — Campaign JP_MA_All_LuongTD_15062026 (TikTok)

**Ngày báo cáo:** 2026-07-02
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude (UA) — đã qua phản biện The Evil (Flawed 3/10 → sửa lại toàn bộ, bản này là v2)
**Period:** 15/06–02/07/2026 (toàn vòng đời campaign, 18 ngày; 02/07 là ngày dở dang)
**Đối tượng thực tế:** **Người Việt tại Nhật** (du học sinh / thực tập sinh / tokutei) — caption tiếng Việt, geo Nhật. KHÔNG phải người Nhật bản địa.
**Nguồn dữ liệu:** TikTok Ads API — advertiser 6997597981692133377, campaign_id 1868035296104641; snapshot đã land: `Raw Data/UA/Paid Ads/tiktok_creative_snapshot_JP_MA_All_LuongTD_20260702.csv` (pull 02/07/2026). Đơn vị VND, timezone Asia/Ho_Chi_Minh.

---

## 0. Bốn giới hạn phải đọc TRƯỚC (nếu bỏ qua sẽ kết luận sai)

1. **"Chuyển đổi" = engaged session (phiên tương tác trên đích), CHƯA validate.** Không phải install/mua gói/doanh thu. CPA 360–539đ là chi phí đầu phễu. **Dấu hiệu proxy lỏng:** ngày 01/07 CTR sụp còn 6,95% nhưng tỷ lệ session/click vẫn giữ 45,9% (ngày thường ~57–60%) — session ít nhạy với chất lượng click hơn kỳ vọng. → **Mọi quyết định scale/kill phải hoãn tới khi cross-ref session→install per creative** (BM install JP + GA4, route Leader MKT). Nếu session không tương quan install, thứ hạng creative bên dưới có thể đảo.

2. **Không xếp hạng creative theo CPA.** CPA chính là **hàm mục tiêu** thuật toán đang tối ưu → nó chủ động làm phẳng CPA giữa các creative. Top 6 creative CPA chỉ trải 360→411đ (spread 14%) = nằm trong nhiễu, không phân biệt được thắng/thua. Trục đọc creative ở đây là **các chỉ số thuật toán KHÔNG tối ưu trực tiếp**: hook 2s, hold 6s, CTR — và luôn so **trên cùng cửa sổ ngày**.

3. **Đây là Smart+ / dynamic creative — đòn bẩy bị giới hạn.** Ngân sách + phân phối do thuật toán tự quyết. **Làm được:** thêm/gỡ 1 creative khỏi pool (mỗi ad bật/tắt riêng được — đã verify 13 ad đều ENABLE), đổi mục tiêu tối ưu, siết targeting/ngân sách ở cấp campaign/adgroup. **KHÔNG làm được:** cap tần suất per-creative, tách ngân sách per-creative, "dồn tiền" sang 1 creative cụ thể. (Bản v1 đề xuất cap-freq per-creative — **bất khả thi**, đã bỏ.)

4. **Cửa sổ sống của các creative KHÁC nhau → không so CTR lifetime trực tiếp.** Ví dụ điển hình ở Phần 1.

---

## 1. Phát hiện lớn nhất: sự cố phân phối 30/06–01/07 (không phải "1 creative kém")

Bảng ngày toàn campaign (rút gọn các cột chính):

| Ngày | Chi tiêu | Impression | CTR | CPM | Freq | Session | Sess/Click |
|---|---:|---:|---:|---:|---:|---:|---:|
| 20–28/06 (cửa sổ nóng) | ~460–620K/ngày | 5.500–11.800 | **21–28%** | 46–61K | 1,5–1,7 | cao | 55–60% |
| 29/06 | 441K | 9.306 | 23,0% | 47K | 1,6 | 1.073 | 50% |
| **30/06** | 529K | **25.287** | **10,0%** | **20,9K** | 2,75 | 1.174 | 46% |
| **01/07** | 516K | **35.030** | **6,95%** | **14,7K** | **4,39** | 1.118 | 46% |
| 02/07 (dở dang) | 175K | 7.198 | 11,8% | 24K | 6,59 | 395 | 46% |

**Cái gì vừa đổi (delta):** 30/06 & 01/07, impression vọt gấp 3 lần (25K–35K vs ~8–12K ngày thường), CPM sập một nửa (15–21K vs 46–61K), CTR sập từ 27% → 7%. Kiểm tra ad-level: **30/06 impression campaign = 25.287 = đúng bằng riêng creative "tuần sau thi" (25.287); 01/07 = 35.030 = đúng riêng "tuần sau thi" (35.030)**. Các creative khác về **0 impression** 2 ngày đó (Sắp thi = 0, Mẹo học = 0, Chuẩn bị thi = 0).

**Đọc đúng:** 2 ngày này thuật toán dồn ~**100% phân phối vào MỘT creative** trên **inventory rẻ** (CPM 15–21K, freq lên 4,4). Đây là **sự cố đa dạng creative + mua inventory rẻ**, KHÔNG phải bằng chứng "tuần sau thi là creative dở". CTR lifetime 8,7% của nó bị **nhiễm** bởi chính 2 ngày này (nó gánh gần như một mình).

- **Cần làm (P1):** kiểm tra placement mix ngày 30/06–01/07 (Pangle/audience network vs TikTok chính). Nếu là inventory rẻ ngoài TikTok → cân nhắc loại Pangle + đảm bảo pool luôn có ≥3 creative active để thuật toán không "sập" về 1.
- **Điều kiện bác bỏ:** nếu placement 2 ngày đó vẫn là TikTok premium và session vẫn ra install downstream → cú dump không hại, bỏ qua.
- **Cách đo:** số creative có impression >0 mỗi ngày (mục tiêu ≥3); CPM không sập quá 40% dưới trung vị 7 ngày.

---

## 2. Đọc creative — theo tín hiệu KHÔNG bị thuật toán làm phẳng, so cùng cửa sổ

### 2a. Ý định click (CTR) — so head-to-head trong cửa sổ nóng 20–28/06 (nhiều creative chạy song song)

| Creative | Concept | CTR cửa sổ 20–28/06 | CTR lifetime | Đọc |
|---|---|---:|---:|---|
| Sắp thi jlpt — học gì chưa | JLPT-urgency (hỏi mở) | **40–46%** | 27,1% | Tín hiệu THẬT: giữ 40%+ khi chạy chung ngày với các creative khác → dẫn đầu click-intent, không phải nhờ timing riêng |
| Chuẩn bị kì thi tháng 7 | JLPT-urgency (dài) | 20–30% | 23,6% | Ổn định cao |
| Mẹo học kanji/từ vựng/ngữ pháp | How-to (workhorse) | 20–30% | 23,0% | Ổn định suốt 18 ngày, khối lượng lớn nhất |
| Hành trình sống chung p26 | Series/story | (ít ngày) | 24,4% | Cao nhưng cửa sổ ngắn |
| nhả vía NHAVIA 50% | Hard-sell offer | ~15% | 15,4% | Thấp hơn nhóm urgency/how-to rõ rệt |
| tuần sau thi | JLPT nhắc lịch (ngắn) | 14,8% (chỉ 29/06) | 8,7% | Ngày chạy chung (29/06) đạt 14,8% khi campaign ở 23% → **dưới trung bình** về click-intent; nhưng 8,7% lifetime là do gánh 2 ngày inventory rẻ, ĐỪNG đọc là "creative rác" |
| Mazii 3 năm / Tra cứu từ vựng | Testimonial / feature | 5–7% | 7,0% / 5,3% | Hook yếu (xem 2b), click-intent thấp nhất |

**Insight bền:** hook ≠ ý định. "tuần sau thi" hook 2s = 86% (rất dính) nhưng CTR thấp → giữ mắt nhưng không tạo click. "Sắp thi" hook 74% (thấp hơn) nhưng CTR 40%+ → nội dung/thông điệp mới là thứ đẩy click.

### 2b. Hook & giữ chân (chỉ số thuần creative, thuật toán không tối ưu)

| Creative | Hook 2s | Hold 6s | Base-rate tới 25% (p25/plays) | Xem hết trong nhóm tới-25% (compQ) |
|---|---:|---:|---:|---:|
| Mẹo học | 93% | 91% | 47% | 22% |
| nhả vía NHAVIA | 89% | 83% | 39% | 33% |
| tuần sau thi | 86% | 62% | 22% | 22% |
| Chuẩn bị kì thi tháng 7 | 81% | 80% | **12%** | 98% |
| Sắp thi học gì chưa | 74% | 68% | 17% | 65% |
| Hành trình sống chung | 70% | 64% | **12%** | 85% |
| Cả công ty chăm chỉ | 69% | 63% | 16% | 72% |
| Mazii 3 năm | 54% | 46% | 7% | 35% |

**Cảnh báo đọc (survivorship):** compQ cao của video dài (Chuẩn bị thi 98%, Hành trình 85%) đứng trên **mẫu số rất nhỏ** — chỉ 12% số lượt xem chạm mốc 25% (mốc 25% của video dài nằm sau giây thứ 12, đã lọc sẵn nhóm siêu cam kết). **KHÔNG so compQ giữa video dài và ngắn** — không cùng thước đo (và report chưa có độ dài video thật, chỉ suy từ avg-watch). Chỉ kết luận trong cùng nhóm độ dài. Vì vậy **chưa đủ cơ sở** để nói "video dài giữ chân tốt hơn nên sản xuất thêm series dài" — cần độ dài video thật để chuẩn hóa.

### 2c. Sửa lỗi bản v1 — profile visit (affinity)

Profile visit cao nhất: **"Cả công ty chăm chỉ" (45)** → **"Mazii 3 năm" (37)** → "Hành trình sống chung" chỉ 25. (Bản v1 gán nhầm 45 cho "Hành trình sống chung" → **sai**.) Nếu affinity/profile-visit là mục tiêu, hai format dẫn đầu là **văn hóa công ty + testimonial**, không phải series.

---

## 3. Khuyến nghị (đòn bẩy khả thi trên Smart+ + điều kiện bác bỏ)

| P | Hành động | Cơ chế (đòn bẩy Smart+ thật) | Kỳ vọng (range) + cách đo | Điều kiện bác bỏ (nếu thấy X → sai, dừng) |
|:--:|---|---|---|---|
| P1 | **Validate proxy trước khi scale.** Cross-ref session→install per creative (BM install JP + GA4). | Route Leader MKT / attribution. | So tỷ lệ session→install giữa nhóm urgency vs brand; xong trước khi tăng ngân sách. | Nếu urgency có session→install KHÔNG cao hơn phần còn lại → không scale theo CPA-session. |
| P1 | **Xử lý sự cố diversity 30/06–01/07.** Giữ ≥3 creative active/ngày; kiểm placement, cân nhắc loại Pangle. | Thêm creative vào pool + placement control cấp adgroup. | Số creative impression>0/ngày ≥3; CPM không sập >40% dưới trung vị. Theo dõi daily. | Nếu 2 ngày đó là TikTok premium + session ra install tốt → dump vô hại, bỏ qua. |
| P2 | **Giữ trong pool + nhân biến thể "hook hỏi-mở + đúng kỳ thi"** (Sắp thi học gì chưa, Chuẩn bị thi, Mẹo học). | Thêm creative cùng dạng vào pool. | CTR biến thể mới ≥20% trong cửa sổ chạy chung; đo 7 ngày sau launch. | Nếu CTR "Sắp thi" tụt <20% sau kỳ thi (sau 07/07) → thắng do timing, không do creative → không coi là template bền. |
| P2 | **"tuần sau thi": 2 lựa chọn có evidence** — (a) GIỮ làm lớp reach top-funnel (CPM rẻ nhất 18,6K); hoặc (b) tắt để buộc pool sạch hơn. | Bật/tắt ad riêng (khả thi). | Nếu tắt: theo dõi CPA + CTR campaign 3 ngày. | Nếu tắt mà CPA campaign KHÔNG giảm (thuật toán chỉ chuyển sang inventory rẻ khác) → creative không phải nguyên nhân, khôi phục. |
| P2 | **Offer: nhúng vào narrative, không dẫn bằng "giảm 50%".** | Sản xuất biến thể offer kiểu kể chuyện. | A/B: CTR biến thể offer mới vs NHAVIA (15,4%); mục tiêu ≥20%. | Nếu biến thể narrative-offer CTR ≤ NHAVIA → offer không phải vấn đề, là intent audience. |
| P3 | **Creative under-served (KHÔNG bị ngắt — đều DELIVERY_OK):** "Cần làm gì" (31 imp), "Tra cứu từ vựng" (CTR 5,3%, caption lỗi "Trả cứu"). | Cho thêm thời gian học HOẶC gỡ để dọn pool. | Nếu gỡ: pool gọn hơn, đo diversity. | — |
| P3 | **Check rò rỉ targeting:** adgroup KHÔNG giới hạn ngôn ngữ (languages=[]) + geo JP → creative tiếng Việt có thể phân phối tới người Nhật (impression phí, đội CPM). | Thêm targeting ngôn ngữ Việt cấp adgroup. | CPM + CTR trước/sau khi thêm; đo 7 ngày. | Nếu thêm ngôn ngữ Việt mà CPM không giảm / CTR không tăng → rò rỉ không đáng kể. |

**Nhịp hậu kỳ thi (sau 06/07):** nhóm JLPT-urgency phụ thuộc deadline thi. Không có bộ evergreen đã-có-số để thay → **rủi ro Cao** (pre-mortem The Evil): sản xuất + test evergreen NGAY để có số thật trước khi sóng tắt, không chờ.

---

## 4. Note

### Đã kiểm chứng bằng dữ liệu cứng (không chỉ suy luận)
- Pull daily campaign + daily ad-level (4 creative chính) → xác nhận 30/06 & 01/07 impression campaign = riêng "tuần sau thi" (diversity collapse).
- Xác nhận 13/13 ad = DELIVERY_OK + ENABLE (không ad nào bị "ngắt"; imp thấp = under-served).
- Xác nhận profile visit: Cả công ty 45 > Mazii 3 năm 37 > Hành trình 25.
- Reverse-check target: xóa hẳn "tuần sau thi" → blended CPA chỉ về 387 (không phải ~380 như v1) → **bỏ target 380**.
- Adgroup: languages=[] (không lọc ngôn ngữ), geo JP, custom audiences 194203055/194197031.

### Caveats còn lại
- **Proxy engaged-session chưa validate với install/Re** — giới hạn nền tảng của toàn báo cáo. Chưa kết luận creative nào ra doanh thu.
- **Chưa có độ dài video thật** → không so giữ-chân chéo độ dài; phân loại dài/ngắn suy từ avg-watch (có thể vòng lập luận).
- **Cơ chế cú dump 30/06–01/07 chưa rõ** (placement chưa pull) — mới xác định hiện tượng, chưa xác định nguyên nhân gốc.
- Creative volume thấp (Tra cứu, MK1012, người đẹp) đọc định hướng.
- Campaign 18 ngày, còn giai đoạn học → freq/CPA còn dịch chuyển; không chốt KPI cứng từ baseline chưa ổn định.

### Nguồn
- Snapshot: `Raw Data/UA/Paid Ads/tiktok_creative_snapshot_JP_MA_All_LuongTD_20260702.csv`.
- PoP anchor: `Reports/UA/global_ua_tiktok_20260625_tiktok-ads-status_2026-06-18_2026-06-24.md`.
- Phản biện: The Evil workflow run wf_c6c6e871-cd3 (Flawed 3/10) — báo cáo này đã sửa 5 Critical + 4 Major.
