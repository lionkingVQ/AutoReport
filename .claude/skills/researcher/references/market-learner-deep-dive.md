# Market-Learner Deep-Dive — Playbook định dạng nghiên cứu thị trường thâm nhập

> Reference cho `researcher` khi được yêu cầu nghiên cứu MỘT thị trường ứng viên theo định dạng "Thị trường & người học" (như các bản Nepal, Myanmar, Bangladesh 2026).
>
> **Tên loại nghiên cứu (canonical):** **Market-Learner Deep-Dive** — tiếng Việt: **"Nghiên cứu chuyên sâu Thị trường & Người học"**. Slug file: `market-learner-deep-dive`.

---

## 0. Loại nghiên cứu này là gì — và khi nào chạy

**Định nghĩa:** một bản chân dung ĐẦY ĐỦ về **thị trường người học ngôn ngữ đích của sản phẩm tại một quốc gia ứng viên** (thị trường sản phẩm đang cân nhắc thâm nhập hoặc mới thâm nhập), trả lời một **bộ câu hỏi cố định** về quy mô cầu, nghề nghiệp của người di cư tại nước nhận, động lực, hành vi học, rào cản, kênh tiếp cận và khả năng chi trả — rồi chốt bằng chân dung người dùng + hàm ý hành động + sổ nguồn + sổ gap. Mục tiêu: đủ để **quyết định có/không thâm nhập và thâm nhập thế nào**, KHÔNG phải audit ASO, KHÔNG phải phân rã doanh thu.

**Đặc trưng phân biệt loại này với Mode B (Market Intelligence) thường:**
- **Bộ 7 câu hỏi cố định** (§2) — luôn trả lời đủ, đúng thứ tự, để các thị trường **so sánh ngang được với nhau**.
- **Trục "di cư lao động sang nước nhận"** là xương sống: nghề tại nước nhận quyết định app nên dạy "đỗ thi" hay "nói được việc".
- **Nguồn gốc chính thống của nước nhận lao động** (cơ quan văn hoá–ngôn ngữ, ban tổ chức kỳ thi năng lực, cơ quan xuất nhập cảnh/lưu trú, bộ lao động, tổ chức giám sát thực tập) là bắt buộc — không dừng ở nguồn thứ cấp/tóm tắt. Danh mục nguồn cụ thể của dọc ngành hiện tại: §4.
- **Hai đầu ra song song:** (1) report `.md` rigor-đầy-đủ, (2) editorial HTML để trình leadership.

**Trigger — chạy playbook này khi user nói bất kỳ câu nào dưới đây:**
- "nghiên cứu thị trường & người học [ngôn ngữ đích] cho [market]"
- "market-learner deep-dive cho [market]" / "nghiên cứu chuyên sâu thị trường [market]"
- "làm bản nghiên cứu [market] **như Nepal / Myanmar / Bangladesh**" (tham chiếu tới các bản đã có)
- "nghiên cứu thâm nhập thị trường [market]" / "đánh giá thị trường [market] có nên vào không" *(kết hợp strategic-consultant Mode A nếu cần quyết định vào/không, nhưng phần chân dung thị trường-người học dùng playbook này)*

**KHÔNG dùng playbook này khi:** chỉ cần 1 lát cắt (chỉ pricing, chỉ competitor, chỉ 1 segment) → Mode A/B thường; cần quyết định business (vào/pricing/roadmap) thuần → strategic-consultant.

---

## 1. Hai đầu ra bắt buộc

| # | Đầu ra | Đường dẫn | Ai tạo |
|---|---|---|---|
| 1 | **Report `.md`** (rigor đầy đủ, bản gốc chân lý) | `Reports/Research/[mkt]/[YYYY]/[MM]/[mkt]_research_all_[YYYYMMDD]_market-learner-deep-dive_[period].md` | researcher |
| 2 | **Editorial HTML** (bản trình leadership) | `Reports/Visual/[mkt]/[YYYY]/[mkt]_visual_all_[YYYYMM]_editorial_[period].html` + publish Artifact | visualizer (từ report #1) |

- `[mkt]` = mã thị trường 2 ký tự (đọc từ `config/markets.json` qua `scripts/registry.py`; ví dụ đã có: `np`, `mm`, `bd`).
- Report `.md` là **nguồn chân lý**; HTML chỉ trực quan hoá, KHÔNG được thêm số không có trong report.
- Bản đã có để tham chiếu format: `Reports/Research/mm/2026/08/mm_research_all_20260806_market-learner-deep-dive_2026-08.md` (canonical, đã qua 2 vòng The Evil) và bản Nepal cùng thư mục `np/`.

---

## 2. Bộ 7 câu hỏi cố định (LUÔN trả lời đủ, đúng thứ tự)

| # | Câu hỏi | Cốt lõi phải trả lời |
|---|---|---|
| **Q1** | **Thị trường có đang tăng trưởng không?** | Nhiều đường cong: người học (khảo sát định kỳ của cơ quan ngôn ngữ nước nhận, ≥5 kỳ), thi cử (kỳ thi năng lực chính + các kỳ thi phụ dùng cho visa lao động), lao động sang nước nhận (visa lao động kỹ năng + chương trình thực tập). Đọc TÁCH từng đường — chúng thường lệch pha. |
| **Q2** | **Sang nước nhận làm nghề gì?** | Lao động theo ngành (visa lao động kỹ năng) + **% nghề giao tiếp trực tiếp** (điều dưỡng/ăn uống/lưu trú) so mặt bằng mọi quốc tịch. Đây là phát hiện quyết định trục nội dung (thi vs nói-được-việc). |
| **Q3** | **Vì sao sang nước đó?** | Chênh lệch thu nhập (×lần), kiều hối, GNI; vì sao chọn nước nhận này thay điểm đến khác → hàm ý thông điệp (bán KẾT QUẢ, không bán niềm vui học). |
| **Q4** | **Động lực & mong muốn?** | Tiếng nói người dùng thật (review/comment bản ngữ + in-app survey). Cụm động lực, từ khoá khen, tâm thế tự học. Confidence 🟡 vì mẫu tự chọn. |
| **Q5** | **Họ học như thế nào?** | Cấu trúc thị trường (% ngoài trường phổ thông), 3 lộ trình (bootcamp phái cử / trường tư / đại học), học ngoài giờ (kênh + định dạng), giáo trình, thiết bị/nền tảng, nhân khẩu. |
| **Q6** | **Rào cản khi học?** | Rào cản NGÔN NGỮ xếp theo bằng chứng (kiểm huyền thoại "ngữ pháp ngược" theo loại hình tiếng bản ngữ) + rào cản HẠ TẦNG (điện, data, máy, font, tiếng Anh, mạng) → mỗi cái map sang tính năng app bắt buộc. |
| **Q7** | **Kênh tiếp cận + khả năng trả tiền?** | Bản đồ kênh (nền tảng #1 — kiểm, đừng giả định Facebook), kênh B2B (cơ quan phái cử), từng rail thanh toán (có chạy tại thị trường?), giá hiện tại vs sức mua, doanh thu đến từ đâu (dải + độ nhạy). |

**Sau 7 câu:** **Chân dung người dùng** (thường 3, xây từ data định lượng + tiếng nói thật, KHÔNG bịa tên/thu nhập), **Hàm ý hành động** (kèm điều kiện bác bỏ), **Sổ nguồn**, **Sổ gap**, **Caveat phương pháp**.

---

## 3. Cấu trúc report `.md` — mục theo mục

**Header block:**
1. H1: `Research — Thị trường & người học [ngôn ngữ đích] [Market]: quy mô, nghề nghiệp, động lực, hành vi, rào cản`
2. Blockquote metadata: **Report Date** · **Period** · **Market × Platform** · **Scope** (nói rõ LÀ gì / KHÔNG phải gì) · **Nguồn** (liệt kê nguồn gốc) · **Phân tích bởi** / **Yêu cầu bởi** `[Vị trí] - [Tên]`. *(KHÔNG ghi "v1/v2/đã qua The Evil/Weak x/10" — provenance phiên bản sống ở git, không ở report reader-facing.)*
3. Blockquote **Bối cảnh chốt bởi Leader** (quyết định khung: ai là đối thủ, app đã hỗ trợ ngôn ngữ bản ngữ chưa…).
4. Blockquote **Brand safety** (mô tả kinh tế–lao động ở mức trung lập kỹ thuật; KHÔNG chính trị/quân sự/tôn giáo; động lực di cư diễn đạt theo hướng **cơ hội việc làm & học tập**).

> **BÁO CÁO LÀ BẢN FINAL ĐỘC LẬP (luật cứng — LuongTD chốt 19/08/2026).** Thân báo cáo KHÔNG chứa: (a) lịch sử sửa lỗi / "The Evil bắt" / "v1 sai → v2 sửa" / mục Changelog — The Evil vẫn CHẠY nhưng kết quả đổ vào **sửa nội dung**, không viết vào body; (b) **so sánh cross-market** ("khác/giống/ngược Nepal/Myanmar…") — mỗi báo cáo phân tích thị trường đó **trên chính nó**. Neo so sánh sibling chỉ để analyst sanity-check số vô lý (§8), GIỮ NGOÀI deliverable. GIỮ confidence markers ✅🟡⚠️ (đó là thông tin). Ngoại lệ so sánh: chỉ khi user hỏi thẳng.

**Thân:**
- **TL;DR — trả lời trực tiếp 7 câu hỏi**: bảng `# | Câu hỏi | Trả lời một dòng | Conf.` + đoạn **Kết luận chiến lược** (mô tả theo chiều ĐO ĐƯỢC, không gán nhãn) + **bảng nguồn doanh thu / điểm quyết định go-no-go** (mỗi nguồn: ước tính + "đã đo được chưa?"). Nếu có mắt xích chưa khớp (vd không tầng nào vừa-dùng-vừa-trả) → nêu thẳng ở đây.
- **§1 Q1** — Bảng tăng trưởng đa chỉ báo (người học + rank + cơ sở + giáo viên; hồ sơ/dự thi kỳ thi năng lực; lao động kỹ năng time-series; lao động/người cư trú tại nước nhận). "Đọc số". Confidence. **+ ĐỊNH CỠ TUYỆT ĐỐI (bắt buộc):** bảng benchmark quy mô market vs **toàn nhóm nước gửi lao động** — người cư trú tại nước nhận theo quốc tịch (thống kê cư trú của cơ quan xuất nhập cảnh, top ~10) + lao động visa kỹ năng theo quốc tịch — để trả lời "market này lớn/nhỏ cỡ nào so mặt bằng, đủ lớn để vào chưa". % tăng cao KHÔNG đủ quyết định; phải đặt cạnh tuyệt đối. Đây là benchmark SIZING (dùng universe ngoại bộ), KHÔNG phải so sánh sibling-narrative.
- **§2 Q2** — Lao động kỹ năng theo ngành (số + % trong nước + % ngành đó toàn nước nhận); **phát hiện % nghề giao tiếp**; chương trình thực tập; toàn cảnh theo tư cách lưu trú; trình độ theo lộ trình; phân bố cấp năng lực thực thi.
- **§3 Q3** — Bằng chứng định lượng (income gap/kiều hối/GNI/khảo sát nguyện vọng); vì sao chọn nước nhận này; hàm ý thông điệp.
- **§4 Q4** — Tiếng nói thật (trích dẫn + dịch + nguồn); cụm động lực; từ khoá khen; caveat lấy mẫu. Confidence 🟡.
- **§5 Q5** — Cấu trúc thị trường học; 3 lộ trình; học ngoài giờ (kênh + định dạng thắng); giáo trình; thiết bị/nền tảng; nhân khẩu (địa lý, ngôn ngữ máy, gap giới/tuổi).
- **§6 Q6** — Rào cản ngôn ngữ xếp hạng (mở đầu bằng callout "loại bỏ giả định sai" theo loại hình tiếng bản ngữ) + rào cản hạ tầng B1–B6 (mỗi cái → tính năng app bắt buộc) + "điều người dùng thật sự phàn nàn".
- **§7 Q7** — Bản đồ kênh; kênh B2B; bảng từng rail thanh toán; giá hiện tại vs sức mua (kèm 2–3 cảnh báo đọc-trước-bảng-giá); doanh thu đến từ đâu (phép suy đầy đủ + phân tích độ nhạy dải min–max).
- **§8** — Chân dung người dùng (≈3): quy mô, bối cảnh, mục tiêu tiếng, nhu cầu thật, dùng app khi nào, rào cản, giá trị lâu dài.
- **§9** — Hàm ý hành động: nguyên tắc đo + baseline "không làm gì" + **hai hướng loại trừ nhau (A vs B)** + **Đợt 1 (vài việc chi phí≈0, đảo ngược được)** + phần còn lại ĐÓNG BĂNG chờ số + action theo Product/Content/Marketing/Business + vị thế cạnh tranh + **điều kiện bác bỏ ("sai nếu thấy")** cho mọi luận điểm nặng.
- **§10** — Sổ nguồn (Citation ledger): `ID | Nội dung | Nguồn | Ngày | Tier A/B/C`. Nội bộ = first-party đánh dấu riêng.
- **§11** — Sổ gap: `G# | Gap | Vì sao quan trọng | Ai xử lý | Ưu tiên P0/P1/P2`.
- **§12** — Caveat phương pháp (locale≠quốc gia, không dùng rating trung bình, dịch máy, mẫu tự chọn, nhạy tỉ giá, cross-check số kỳ thi…).

---

## 4. Bản đồ nguồn dữ liệu — mỗi câu hỏi lấy ở đâu

> **Danh mục nguồn CỤ THỂ của dọc ngành hiện tại** (tên từng cơ quan, từng bảng số, đường vào, cách kiểm chéo, neo sanity-check) → **`knowledge-base/vertical/market-learner-source-catalog.md`**. Mở file đó cùng lúc với playbook này. Đổi dọc ngành (ngôn ngữ khác, nước nhận lao động khác) = viết lại file đó, KHÔNG sửa playbook.
>
> Bảng dưới là **loại nguồn** phải mở cho từng câu — dùng để kiểm đã đủ chưa, và để dựng danh mục cho một dọc ngành mới.

| Câu | Loại nguồn phải mở (bắt buộc tới gốc, không dừng ở tóm tắt) |
|---|---|
| Q1 người học | Cơ quan văn hoá–ngôn ngữ của nước nhận: khảo sát định kỳ về việc dạy-học ngôn ngữ đó ở nước ngoài (nhiều kỳ để dựng đường cong) + hồ sơ theo quốc gia → người học, rank, cơ sở, giáo viên, phân bố cấp học |
| Q1 thi cử | Ban tổ chức **kỳ thi năng lực ngôn ngữ chuẩn** của dọc ngành (hồ sơ/dự thi theo nước + thành phố + cấp; tỉ lệ đỗ) + các **kỳ thi phụ** được dùng làm điều kiện visa lao động (thiếu chúng là hụt phần cầu không đi qua kỳ thi chính) |
| Q1/Q2 lao động | Cơ quan xuất nhập cảnh/lưu trú của nước nhận (lao động visa kỹ năng theo ngành × quốc tịch + thống kê người cư trú); bộ lao động (lao động nước ngoài theo tư cách); tổ chức giám sát chương trình thực tập/đào tạo nghề |
| Q3 | Tổ chức phát triển quốc tế (GNI, thu nhập), khảo sát nguyện vọng thanh niên, ngân hàng trung ương / cơ quan quản lý lao động ngoài nước (kiều hối), nguồn tiền lương theo ngành |
| Q4 | **First-party:** in-app survey (`Raw Data/inapp_survey_from_2025.csv`, lọc locale bản ngữ) + store reviews (MCP, **cẩn trọng lỗi lọc-quốc-gia** — đọc CHỮ bản ngữ, không tin nhãn nước) + comment video bản ngữ |
| Q5 | Khảo sát giáo dục ngôn ngữ (cấu trúc học, giáo trình, môi trường); nền tảng video (kênh + định dạng); báo cáo digital thường niên (thiết bị); analytics property của sản phẩm (nhân khẩu, ngôn ngữ máy) |
| Q6 ngôn ngữ | Loại hình học đối chiếu tiếng bản ngữ ↔ ngôn ngữ đích (trật tự từ, hệ chữ viết, hình thái/trợ từ, thể lịch sự, ngữ âm) — nguồn học thuật/thực hành giảng dạy, ≥2 nguồn độc lập; **lời người học trực tiếp** cho rào cản #1 |
| Q6 hạ tầng | Báo cáo digital (internet/mobile), chỉ số năng lực tiếng Anh, thống kê thị phần OS, đo tốc độ mạng, giá data, tin điện lực/cắt điện luân phiên |
| Q7 kênh | Báo cáo digital (reach từng nền tảng — **kiểm, đừng giả định nền tảng #1**), trình quản lý quảng cáo của từng nền tảng (kiểm vùng target có mở không), danh sách kênh/group/creator xác minh URL; **cơ quan phái cử lao động** (danh sách đăng ký công khai) |
| Q7 payment/doanh thu | **Doanh thu consumer THẬT theo nước-người-mua có đường vào — đừng kết luận "blocked"**: kho báo cáo tài chính của store đọc bằng service account (đường vào + tên nhánh + tên cột: xem danh mục nguồn ở KB). Cộng thêm: định giá nội tệ + carrier billing + ví nội địa. Phần iOS cần vendor number, thường thiếu → ghi gap. |

> Product/market context (tên app, đối thủ, gói giá, positioning) đọc từ `knowledge-base/` + `config/` lúc chạy — KHÔNG hardcode.

---

## 5. Luật rigor (không thoả hiệp — đây là điều làm loại nghiên cứu này khác một bài blog thị trường)

1. **Mở tận gốc, không dừng ở tóm tắt.** Số vĩ mô phải truy về bảng gốc của cơ quan nước nhận + tự đối chiếu (kỳ thi năng lực: tổng theo cấp = tổng theo thành phố = tổng quốc gia). Bẫy đọc-sai-bảng của từng nguồn: §4 → danh mục nguồn ở KB.
2. **Confidence mỗi finding:** ✅ Verified (tier ≥ Authoritative + gần đây + đã claim-verify) / 🟡 Estimated / ⚠️ Speculative. Trần theo tier — Blog/Aggregator KHÔNG được ✅.
3. **So sánh HAI CHIỀU:** mọi bảng số theo thời gian có cả liền kỳ (PoP) và YoY; caveat độ phủ khảo sát áp **cả hai đầu** (đáy lẫn đỉnh), không chỉ đầu có lợi.
4. **Tách intent vs effect, correlation vs causation.** Không kết luận nhân quả từ một con số không tách được (ví dụ CR Search cao ≠ "truyền miệng chạy" nếu chưa tách brand/generic keyword).
5. **Kiểm loại hình tiếng bản ngữ (method-facing, không viết dạng so sánh trong report).** Nếu tiếng bản ngữ **cùng trật tự từ** với ngôn ngữ đích thì trật tự từ là **LỢI THẾ** (bác bỏ huyền thoại "ngữ pháp ngược"). Nhưng cẩn trọng: tương đồng **bề mặt** về hình thái (vd tiếng có hệ cách gặp hệ trợ từ) **không tự động** làm phần ngữ pháp đó của ngôn ngữ đích dễ hơn — nó hay gây **negative transfer**. Chưa có dữ liệu lỗi thật của học viên → không kết luận "phần đó dễ", không cắt module tương ứng. Ví dụ cặp ngôn ngữ cụ thể của dọc ngành hiện tại: danh mục nguồn ở KB (§4).
6. **Không gán nhãn cảm xúc** ở phần số liệu; mô tả theo chiều đo được ("+X ppt YoY"), để reader tự đánh giá.
7. **First-party trước web.** Tiếng nói người dùng (in-app survey + reviews bản ngữ + YouTube comment) là ground-truth — dùng TRƯỚC khi suy từ vĩ mô.
8. **Lỗi lọc review theo quốc gia:** `play_get_reviews` trả review toàn cầu rồi dán nhãn nước → đọc CHỮ bản ngữ, coi bộ lọc là **LOCALE** không phải quốc gia (gồm cả người bản ngữ đang ở nước nhận/nước thứ ba).
9. **Sổ gap + điều kiện bác bỏ:** mọi luận điểm nặng phải có "sai nếu thấy X"; mọi thứ chưa đo được → G# với người xử lý + ưu tiên. Doanh thu chưa đo → dải min–max + độ nhạy, KHÔNG một con số %.
10. **Brand safety:** trung lập chính trị/quân sự/tôn giáo; di cư = cơ hội việc làm & học tập.
11. **% tăng luôn đi kèm QUY MÔ TUYỆT ĐỐI + benchmark.** Không bao giờ trình "thị trường tăng X%" mà không đặt cạnh số tuyệt đối và vị trí trong nhóm nước gửi (người cư trú / lao động visa kỹ năng theo quốc tịch — thống kê của cơ quan xuất nhập cảnh nước nhận). Một thị trường +100%/năm từ nền nhỏ vẫn có thể chưa đáng tấn công — phải nói rõ giai đoạn (mới nổi sớm / đang lên / đã lớn) để quyết go/no-go.
12. **The Evil chỉ chạy khi user gọi trực tiếp** — không tự gọi sau khi lưu `.md`. Khi user gọi: **kết quả phản biện đổ vào SỬA NỘI DUNG báo cáo, KHÔNG viết "đã sửa gì / The Evil bắt gì" vào thân bài** — người đọc chỉ nhận bản final sạch (rule cứng ở §3).

---

## 6. Editorial HTML — spec trình bày (visualizer dựng từ report `.md`)

Chuẩn **high-end editorial** (kiểu NYT/FT/Pudding), KHÔNG phải dashboard B2B template. Bản xem nội bộ, không qua brand gate.

- **Layout:** cột trái mục lục sticky + cột nội dung `max-width` ~660px prose / ~1000px wide; typography serif; **theme sáng/tối** (token trên `:root` + `@media prefers-color-scheme` + `[data-theme]`).
- **Hero:** eyebrow (loại · market · ngày) + headline lớn kể phát hiện/câu hỏi quyết định đắt nhất + lead + 2–3 figure số lớn + chips (chuỗi thời gian, nguồn gốc…). KHÔNG chip "trạng thái phản biện/v2".
- **Chapters 01–1x** khớp 7 câu hỏi + personas + action + độ tin cậy. Mỗi chapter: số thứ tự mono + tiêu đề + lead + biểu đồ/bảng.
- **Charts = SVG viết tay** (bar/line/pyramid), toạ độ tính sẵn, trục từ 0, `figcaption` ghi nguồn + ngày. Không dùng thư viện ngoài (CSP artifact chặn external).
- **Chi tiết chữ ký** giữ nhất quán: đường ngưỡng, pull-quote band, stat row, callout "giả thuyết chưa kiểm", ô `cần kiểm thêm`.
- **Tab thứ 2 (tuỳ chọn):** "Kế hoạch test [N] tuần" khi report có §9 action đủ chín (như bản Myanmar).
- **Footer:** metadata (nguồn, ngày, người phân tích/yêu cầu).
- Self-contained: inline toàn bộ CSS/JS, không asset ngoài, ≤16MB.

---

## 7. Quy trình chạy (checklist)

1. **Session identity** (nếu chưa có) → AskUserQuestion `[Vị trí]-[Tên]` + chế độ Codex.
2. **Duplicate check:** scan `Reports/Research/[mkt]/` — đã có bản cùng market+topic chưa? Có → hỏi dùng lại/update/làm mới.
3. **Gather** (song song, mỗi cụm nguồn 1 agent — xem §4 + danh mục nguồn ở `knowledge-base/vertical/market-learner-source-catalog.md`). Luật: "cite hoặc ghi NOT FOUND, KHÔNG ước lượng". Neo so sánh với thị trường anh em chỉ để **analyst sanity-check** số vô lý — **KHÔNG đưa vào report** (report phân tích độc lập, §3).
4. **Verify** load-bearing numbers: tự mở lại nguồn gốc cho mọi con số chống đỡ luận điểm.
5. **Synthesize** report `.md` theo §3, đủ 7 câu + personas + action + sổ nguồn + sổ gap + caveat.
6. **Visualizer** dựng editorial HTML (§6) → publish Artifact → gửi link. (The Evil chỉ khi user gọi — §5.12.)
7. **Ghi KB:** brief vào `knowledge-base/insights/[mkt].md` hoặc `strategy/[mkt].md` + emit claim vào learning-loop.
9. Chạy `python scripts/gen_skill_readme.py` nếu có sửa skill.

---

## 8. Các bản đã có (chỉ để tham chiếu FORMAT — không phải nội dung để so sánh)

| Market | Report `.md` | Editorial HTML |
|---|---|---|
| Nepal (`np`) | `Reports/Research/np/2026/08/np_research_all_20260807_market-user-deep-dive_2026-08.md` | `Reports/Visual/np_visual_all_202608_editorial_2015-2026.html` |
| Myanmar (`mm`) | `Reports/Research/mm/2026/08/mm_research_all_20260806_market-learner-deep-dive_2026-08.md` | `Reports/Visual/mm/2026/mm_visual_all_202608_editorial_2026-08.html` |
| Bangladesh (`bd`) | `Reports/Research/bd/2026/08/bd_research_all_20260819_market-learner-deep-dive_2026-08.md` | `Reports/Visual/bd/2026/bd_visual_all_202608_editorial_2026-08.html` |

> **Mở các bản này để xem CẤU TRÚC/định dạng, không để so nội dung.** Neo sanity-check số (analyst-only, KHÔNG đưa vào report mới) nằm ở `knowledge-base/vertical/market-learner-source-catalog.md` §5. Con số của mỗi thị trường đứng độc lập trong báo cáo của nó.
