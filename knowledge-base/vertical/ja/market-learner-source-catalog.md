# Data Note — Danh mục nguồn chính thống cho nghiên cứu "Thị trường & Người học"

> **Cập nhật:** 20/08/2026 | **Nguồn:** Playbook Market-Learner Deep-Dive (`.claude/skills/researcher/references/market-learner-deep-dive.md`) + 3 bản đã chạy: Nepal 07/08/2026, Myanmar 06/08/2026, Bangladesh 19/08/2026
> Địa chỉ nguồn GỐC theo từng câu hỏi của loại nghiên cứu **Market-Learner Deep-Dive**, cho dọc ngành hiện tại: người học **tiếng Nhật** + di cư lao động sang **Nhật Bản**. Playbook bên skill giữ PHƯƠNG PHÁP (bộ 7 câu hỏi, cấu trúc report, luật rigor, spec editorial HTML); file này giữ DANH MỤC NGUỒN + cách kiểm chéo.
>
> **Đọc khi:** chạy Market-Learner Deep-Dive cho một thị trường ứng viên, hoặc cần biết một con số vĩ mô về người học / lao động di cư phải truy về bảng gốc nào.
>
> **Lưu ý nhân bản:** đổi dọc ngành (ngôn ngữ khác, nước nhận lao động khác) → **viết lại file này**, KHÔNG sửa playbook trong skill.

---

## 1. Nguồn theo từng câu hỏi — bắt buộc mở tận gốc, không dừng ở tóm tắt

| Câu hỏi trong playbook | Nguồn gốc chính thống |
|---|---|
| **Q1 — người học** | **Japan Foundation** — Survey on Japanese-Language Education Abroad (5 kỳ: 2012 / 2015 / 2018 / 2021 / 2024) + hồ sơ theo quốc gia (国・地域別情報) → số người học, xếp hạng, số cơ sở, số giáo viên, phân bố cấp học |
| **Q1 — thi cử** | **JLPT** (jlpt.jp) — 実施国・地域別応募者数・受験者数 (hồ sơ / dự thi theo nước + thành phố + cấp) và 認定率 (tỉ lệ đỗ); **JFT-Basic** (Japan Foundation / Prometric); **NAT-TEST** |
| **Q1 + Q2 — lao động** | **ISA / MOJ** (Cơ quan Quản lý Xuất nhập cảnh & Lưu trú) — 特定技能在留外国人数 (SSW theo ngành × quốc tịch) + 在留外国人統計 (người cư trú theo quốc tịch); **MHLW** (Bộ Y tế – Lao động – Phúc lợi) — 外国人雇用状況 (lao động nước ngoài theo tư cách lưu trú); **OTIT** — 技能実習 (TITP, thực tập kỹ năng) |
| **Q3 — vì sao đi** | World Bank (GNI, thu nhập); khảo sát nguyện vọng thanh niên (UNDP hoặc viện nghiên cứu địa phương); kiều hối (ngân hàng trung ương của thị trường; Bangladesh có thêm BMET); mức lương theo ngành tại Nhật |
| **Q4 — động lực & mong muốn** | **First-party trước web:** in-app survey `Raw Data/inapp_survey_from_2025.csv` (lọc theo locale bản ngữ) + store reviews qua MCP (đọc CHỮ bản ngữ — bộ lọc quốc gia của `play_get_reviews` không đáng tin, xem §2) + comment YouTube bản ngữ |
| **Q5 — học thế nào** | Japan Foundation (cấu trúc thị trường học, giáo trình, môi trường); YouTube (kênh + định dạng thắng); DataReportal (thiết bị, nền tảng); GA4 property của sản phẩm (nhân khẩu, ngôn ngữ máy) |
| **Q6 — rào cản ngôn ngữ** | Loại hình học đối chiếu tiếng bản ngữ ↔ tiếng Nhật (trật tự từ, hệ chữ viết, trợ từ, kính ngữ, ngữ âm) — nguồn học thuật / thực hành giảng dạy tiếng Nhật, **≥2 nguồn độc lập**; **lời người học trực tiếp** cho rào cản #1. Bẫy đã biết: §4 |
| **Q6 — rào cản hạ tầng** | DataReportal (internet / mobile), EF EPI (năng lực tiếng Anh), StatCounter (thị phần Android / iOS), Ookla (tốc độ mạng), cable.co.uk (giá 1GB data), tin điện lực địa phương (cắt điện luân phiên) |
| **Q7 — kênh tiếp cận** | DataReportal (reach từng nền tảng — **kiểm, đừng giả định Facebook là #1**); trình quản lý quảng cáo TikTok / Meta (kiểm vùng target có mở hay không); danh sách kênh / group / creator đã xác minh URL; **cơ quan phái cử lao động** (danh sách đăng ký công khai của OTIT / ISA) |
| **Q7 — thanh toán & doanh thu** | Doanh thu consumer thật theo nước-người-mua → §3. Cộng thêm: định giá nội tệ, carrier billing, ví nội địa của từng thị trường |

---

## 2. Cách kiểm chéo từng nguồn (đã áp dụng trong 3 bản đã chạy)

> Type: Decision | Confidence: ✅ Verified | Nguồn: 3 bản Market-Learner Deep-Dive 2026, đã qua The Evil

- **JLPT — cross-check 3 chiều bắt buộc:** tổng theo cấp = tổng theo thành phố = tổng quốc gia. Lệch là dấu hiệu đọc sai bảng (nhầm hồ sơ với dự thi, hoặc trộn hai kỳ trong năm).
- **Japan Foundation — số người học là SÀN, không phải trần:** khảo sát chỉ tổng hợp cơ sở có phản hồi. Caveat độ phủ phải áp **cả hai đầu** (đáy lẫn đỉnh), không chỉ đầu có lợi cho luận điểm.
- **ISA vs MHLW vs OTIT — không cộng dồn chéo:** mỗi cơ quan đếm theo một lát cắt khác (tư cách lưu trú / quan hệ lao động / chương trình thực tập); một người có thể xuất hiện ở hai bảng. Dùng từng bảng cho đúng câu hỏi của nó.
- **JFT-Basic + NAT-TEST là phần không được bỏ:** hai kỳ này bắt phần cầu KHÔNG đi qua JLPT (thi để đủ điều kiện visa lao động). Thiếu chúng thì đường cong cầu bị hụt, và kết luận "thị trường nhỏ" có thể sai.
- **Store reviews — bộ lọc quốc gia hỏng:** `play_get_reviews` trả review toàn cầu rồi dán nhãn nước. Coi bộ lọc là **LOCALE**, không phải quốc gia (gồm cả người bản ngữ đang ở Nhật hoặc nước thứ ba), và đọc CHỮ bản ngữ để phân loại.
- **SSW time-series:** ISA công bố theo mốc quý / năm — luôn ghi rõ mốc (vd 12/2025) vì số tăng nhanh; so hai bản khác mốc sẽ ra kết luận sai.

---

## 3. Doanh thu consumer thật theo nước-người-mua — CÓ đường vào, đừng kết luận "blocked"

> Type: Observation | Confidence: ✅ Verified | Nguồn: bản Bangladesh 19/08/2026 (bài học: từng ghi Data Gap giả cho phần này)

**Android:** MCP `play-console` KHÔNG có tool doanh thu, nhưng service account Play (`config/svc-handy-platform.json`) đọc được bucket báo cáo tài chính `pubsite_prod_rev_…` (cùng bucket với dữ liệu install). Trong bucket có hai nhánh — **đây là đường dẫn nội bộ CỦA NGUỒN NGOÀI, không phải file trong repo**:

| Nhánh trong bucket | Nội dung |
|---|---|
| nhánh `earnings` | file `earnings_YYYYMM_*.zip` — payout ròng (sau chia sẻ doanh thu) |
| nhánh `sales` | file `salesreport_YYYYMM.zip` — gross |

Cách dùng: tải zip → giải nén → CSV có cột `Buyer Country` + `Amount (Merchant Currency)` → lọc theo mã nước cần.

**iOS:** `asc_get_sales_report` cần **vendor number** — thường không có trong `config/`, nên phần iOS là mảnh nhỏ → ghi vào sổ gap thay vì ước lượng.

---

## 4. Bẫy loại hình học đối chiếu (Q6) — tương đồng bề mặt không có nghĩa là dễ

> Type: Hypothesis | Confidence: 🟡 Likely | Nguồn: nguồn học thuật / thực hành giảng dạy tiếng Nhật, tổng hợp trong 3 bản 2026

- Tiếng bản ngữ **cùng trật tự SOV** với tiếng Nhật → trật tự từ là **lợi thế** (bác bỏ huyền thoại "ngữ pháp ngược" hay bị nhắc trong nội dung marketing).
- Nhưng tiếng **giàu trợ từ / có hệ cách (case-marking)** KHÔNG tự động làm trợ từ tiếng Nhật dễ hơn: tương đồng bề mặt hay gây **negative transfer**. Ví dụ hay sai nhất — は/が là **chủ đề / tiêu điểm**, không phải dấu cách chủ ngữ; người học có hệ cách trong tiếng mẹ đẻ dễ map sai sang cách.
- Vì vậy: chưa có dữ liệu lỗi thật của học viên thị trường đó → **không kết luận "trợ từ dễ"** và **không cắt module trợ từ** khỏi lộ trình.

---

## 5. Neo sanity-check (chỉ dành cho analyst — KHÔNG đưa vào thân report)

> Type: Observation | Confidence: ✅ Verified | Nguồn: Japan Foundation — khảo sát 2024 (số người học); ISA 特定技能 — **mốc ghi riêng từng dòng** (số SSW tăng nhanh, mỗi bản đã chạy trích ở mốc công bố mới nhất lúc đó)

Dùng để bắt số vô lý khi làm bản mới (trích sai đơn vị, lệch một chữ số). Báo cáo của mỗi thị trường phân tích **độc lập** — không so sánh cross-market trong thân bài.

| Thị trường | Người học 2024 | SSW loại 1 | Mốc của số SSW |
|---|---|---|---|
| Myanmar | 100.315 | 44.315 | 12/2025 |
| Nepal | 25.292 | 12.277 | 31/12/2025 |
| Bangladesh | — | 441 | 12/2024 |

**Chỉ so SSW khi cùng mốc.** Ba dòng trên KHÔNG cùng mốc: 441 của Bangladesh là mốc **12/2024**, còn 44.315 (Myanmar) và 12.277 (Nepal) là mốc **cuối 2025**. Muốn so ngang với Bangladesh thì lấy cùng mốc 12/2024: Myanmar khi đó là **27.337**. Đặt 441 (12/2024) cạnh 44.315 (12/2025) sẽ phóng đại khoảng cách. Cần số Bangladesh ở mốc cuối 2025 → mở lại bảng 特定技能 của ISA, chưa trích thì để trống, KHÔNG suy.

---

## 6. Bản đã chạy — dùng để tham chiếu ĐỊNH DẠNG

| Thị trường | Report `.md` | Editorial HTML |
|---|---|---|
| Nepal (`np`) | `Reports/Research/np/2026/08/np_research_all_20260807_market-user-deep-dive_2026-08.md` | `Reports/Visual/np_visual_all_202608_editorial_2015-2026.html` |
| Myanmar (`mm`) | `Reports/Research/mm/2026/08/mm_research_all_20260806_market-learner-deep-dive_2026-08.md` | `Reports/Visual/mm/2026/mm_visual_all_202608_editorial_2026-08.html` |
| Bangladesh (`bd`) | `Reports/Research/bd/2026/08/bd_research_all_20260819_market-learner-deep-dive_2026-08.md` | `Reports/Visual/bd/2026/bd_visual_all_202608_editorial_2026-08.html` |
