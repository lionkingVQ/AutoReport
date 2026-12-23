# Analytical Discipline — Các pattern sai cần tránh

> **Cập nhật:** 28/10/2026 | **Nguồn:** MKT Leader review trực tiếp, phiên 13/04/2026 (§1-13); báo cáo nhu cầu từ khoá 10/07/2026 sau hai vòng phản biện The Evil (§14)
> Các lỗi phân tích đã xảy ra và được chỉnh sửa. Áp dụng cho TẤT CẢ skills khi phân tích data, viết report, đề xuất actions.
> Đọc trước khi finalize bất kỳ report/proposal nào.

---

## 1. Không project behavior cross-market

**Sai:** "VN thành công với X → market Y cũng nên làm X"

**Đúng:** Mỗi market có context riêng (payment infrastructure, purchasing power, cultural behavior, competitive landscape). Kiểm tra data market đó TRƯỚC khi recommend.

**Ví dụ thực tế:** VN Transfer chiếm 60% revenue (sinh viên VN không có thẻ tín dụng) → KHÔNG có nghĩa TW cần Transfer (TW credit card penetration cao, IAP bình thường, CR TW 3.26% iOS — cao hơn ID và US).

**Check:** Trước khi nói "market X thiếu Y" → pull CR, ARPPU, payment mix data cho market X. Nếu metric bình thường → bottleneck không phải ở đó.

## 2. So sánh cùng trạng thái thị trường

**Sai:** "TW CR thấp hơn VN → TW có vấn đề CR"

**Đúng:** VN là Dominant (50% share, mature brand). TW là Growth (19.7% share). So sánh phải cùng trạng thái: TW vs ID vs US (cùng Growth/GTM).

**Kết quả khi so đúng:** TW iOS CR 3.26% > ID 1.59% > US 1.48%. TW KHÔNG có vấn đề CR.

**Check:** Khi so sánh cross-market → luôn ghi rõ trạng thái mỗi market. Không so Dominant với Growth.

## 3. Correlation ≠ Causation — Luôn list confounders

**Sai:** "Partnership bắt đầu T9, CR tăng 61% → Partnership drive CR"

**Đúng:** Cùng kỳ có: giảm ads (T8-9), surviving user bias, product improvement. Partnership proven KHÔNG convert trực tiếp (mã giảm giá → gần zero đơn). CR tăng do yếu tố khác.

**Check:** Khi metric thay đổi cùng lúc với action → list TẤT CẢ confounders trước khi attribute. Chỉ attribute khi có per-source data hoặc controlled test.

## 4. Check data TRƯỚC khi recommend

**Sai:** Recommend "Transfer là cơ hội lớn nhất TW" mà chưa check CR TW.

**Đúng:** 5 phút pull BusMetrics → CR TW bình thường → recommendation sai hoàn toàn.

**Check:** Trước mọi recommendation → verify bottleneck tồn tại bằng data. Data có sẵn trong `Raw Data/Business Metrics/` — đừng assume.

## 5. Cross-market content reach là đặc tính cấu trúc

**Sai:** "JP channel mix hẹp vì chỉ có Paid Ads + ASO"

**Đúng:** Content tiếng Nhật trên bất kỳ social nào đều reach cả source market + foreigners tại JP (40% reach FB VN → JP). JP thực tế được serve bởi social ALL source markets.

**Check:** Khi assess channel mix per market → check cross-market reach. Đặc biệt content niche (language learning) — audience không bị giới hạn bởi geography.

## 6. Lịch sử = case study, không phải playbook

**Sai:** Biến chuỗi Seeding→Ads→Social→KOL→Partnership thành "5 phase framework" cố định.

**Đúng:** Lịch sử xảy ra trong context cụ thể. Khi recommend → bắt đầu từ assessment hiện tại (tâm lý market, capability, mechanism), không phải từ template.

## 7. Skill generic — không embed product-specific frames

**Sai:** User Journey lens viết sẵn "Pre-departure → First weeks → Settled" (chỉ đúng cho 1 segment).

**Đúng:** Skill dạy CÁCH TƯ DUY, không embed journey cụ thể. Mỗi product/segment có journey riêng — skill tự phân tích per context.

---

## 8. Seasonal events — Verify hành vi CỤ THỂ, không assume từ label

**Sai:** "Ramadan ở ID → seasonal factor → user giảm" (treat Ramadan giống Tết/holiday)

**Thực tế:** Ramadan = nhịn ăn, KHÔNG phải nghỉ lễ. Người Indonesia vẫn đi học, đi làm bình thường trong Ramadan. Chỉ Eid/Lebaran (vài ngày cuối) mới là holiday thực sự. User decline T2-T3/2026 ID có thể KHÔNG phải do Ramadan mà do nguyên nhân khác (tăng giá, competition...).

**Pattern lặp lại:** Đây là lần thứ 3 mắc lỗi "project behavior" trong cùng phiên (Transfer TW, Partnership attribution, Ramadan). Rule abstract "don't project" KHÔNG ĐỦ — cần rules cụ thể hơn.

**How to apply:** Trước khi cite BẤT KỲ seasonal event nào làm factor:
1. Mô tả hành vi CỤ THỂ trong event đó tại market đó (người dân LÀM GÌ trong thời gian đó?)
2. Hành vi đó có giảm nhu cầu dùng education app không? Cụ thể: họ có nghỉ học/nghỉ làm không?
3. Nếu không nghỉ → event đó KHÔNG phải seasonal factor cho AU decline
4. Phân biệt: holiday (nghỉ thật) vs cultural event (thay đổi hành vi nhưng vẫn làm việc/học tập)

---

## STOP-AND-CHECK Protocol — Áp dụng mỗi lần phân tích

**Vấn đề:** Rules abstract ("don't project") bị bỏ qua trong thực tế. Cần trigger cụ thể.

### Trigger 1: Khi sắp nói "market X giống market Y"
**STOP.** Hỏi: Đã check data market X chưa? Hay đang dùng data market Y?
- Nếu chưa check data X → pull data trước, recommend sau
- Nếu đang dùng pattern Y → ghi rõ "hypothesis dựa trên pattern Y, chưa verify cho X"

### Trigger 2: Khi sắp cite seasonal event
**STOP.** Hỏi: Mô tả HÀNH VI CỤ THỂ trong event đó tại market đó:
- Người dân có nghỉ học/nghỉ làm không?
- Nếu không → event này KHÔNG giảm AU
- Nếu có → bao nhiêu ngày? (Tết ~7-10 ngày, Eid ~3-5 ngày, Ramadan 30 ngày nhưng KHÔNG nghỉ)

### Trigger 3: Khi metric thay đổi cùng lúc với action
**STOP.** List TẤT CẢ confounders trước khi attribute:
- Có action nào khác cùng kỳ không?
- Có seasonal factor nào không? (verify bằng Trigger 2)
- Có external factor nào không? (competitor, market trend)
- Nếu ≥2 confounders → KHÔNG attribute, ghi "correlation"

### Trigger 4: Khi recommend bottleneck cho 1 market
**STOP.** Pull data verify bottleneck TỒN TẠI:
- CR thấp hơn peer markets cùng stage? (check data)
- Payment conversion có vấn đề? (check data)
- User decline có abnormal vs market trend? (check data)
- Nếu data cho thấy metric bình thường → bottleneck đó KHÔNG tồn tại

---

## 9. Đọc definition file TRƯỚC khi analyze metric (phát hiện 13/04/2026)

**Sai:** Giả định nghĩa metric dựa trên tên cột. Ví dụ: nghĩ `User Organic` = DAU organic (user active hằng ngày từ organic) → diagnosis "83% sụt là retention drop" — sai cả hướng.

**Đúng:** `User Organic` = install events organic (NU + RU re-install). Retention là metric khác.

**Check:** Mọi phân tích User / install / acquisition → đọc trước:
- `knowledge-base/data-notes/metric-definitions.md` — BM column definitions
- `knowledge-base/data-notes/asc-data-methodology.md` — ASC/Play Console methodology
- Nếu không chắc → hỏi user, KHÔNG đoán.

## 10. Không double-process data đã clean (phát hiện 13/04/2026, sửa lại cùng ngày — REVISION 2)

**Sai (bản đầu, đã bị lật lại buổi chiều 13/04):** Cho rằng "ASC 4-source raw data đã là organic-only" nên compute "Organic = ASC − ASA" bị coi là double-subtract → kết luận "StoreSearch Organic JP iOS YoY +5,6%".

**Đúng (REVISION 2 — xem `asc-data-methodology.md` §2):** File ASC 4-source chuẩn "Pháp cũ" (export tay) **BAO GỒM cả ASA** — phải trừ ASA mới ra organic real; YoY thật là **−22,8%**, không phải +5,6%. Riêng chuẩn "API mới" (`asc_pull.py`, từ 26/06) đã organic-only sẵn — KHÔNG trừ ASA. Hai chuẩn file KHÔNG được xử lý giống nhau.

**Check:** Trước khi compute "= X − Y" cho metric từ ASC → xác định đang dùng chuẩn file nào (bảng ở `asc-data-methodology.md` §1.1) rồi mới quyết định có trừ ASA hay không. Đọc `asc-data-methodology.md` trước khi transform bất kỳ số nào từ ASC.

## 11. Anomaly scan bắt buộc cho baseline year (phát hiện 13/04/2026)

**Sai:** Dùng T3/2025 BM User Organic JP iOS = 16.809 làm baseline YoY mà không check daily data → báo cáo "JP iOS YoY −67,8%" trong khi thực tế chỉ −18,3% (1 ngày 2025-03-04 có institutional dump 10.389 install = 48× median).

**Đúng:** Scan daily baseline period trước mỗi YoY analysis. Anomaly >5× median = almost certainly artifact (institutional purchase, system spike, data bug).

**Check:** Mỗi YoY analysis → chạy anomaly scan theo `pre-analysis-checklist.md` Step 3. Anomaly đã biết trong project (13/04/2026):
- **JP iOS 2025-03-04:** User Organic 10.389 (48× median) = institutional dump → trừ ~10.176 khi so YoY T3
- US iOS 2025-03-31: nhỏ hơn, ~156 adj

## 12. Period length normalization (phát hiện 13/04/2026)

**Sai:** So T3/2026 (31 ngày) với T2/2026 (28 ngày) bằng raw sum → PoP drop bị underestimate vì T3 có thêm 3 ngày.

**Đúng:** Normalize daily avg HOẶC pro-rate (`T3_adjusted = T3_sum × 28/31`).

**Check:** Khi period không cùng độ dài → normalize ngay ở input, không để distort analysis downstream. Ghi methodology trong report header.

## 13. Không fabricate "data không có" khi chưa scan kỹ (phát hiện 13/04/2026)

**Sai:** User hỏi "data institutional có không?" → em reply "không có trong project" sau khi chỉ check tên file. Thực tế data có trong BM daily (dạng spike ngày 2025-03-04).

**Đúng:** "Data không có" = đã scan cả Raw Data tree, daily anomaly, cross-reference, và không phát hiện.

**Check:** Trước khi nói "cần export thêm" → đã daily scan chưa? Đã check anomaly chưa? Đã cross-ref với metric khác chưa?

## 14. Số cầu từ web (Keyword Planner) chỉ để MÔ TẢ — không xếp hạng, không định vị (phát hiện 10/07/2026)

**Sai:** Lấy volume tìm kiếm Google web theo từng thị trường rồi (a) xếp hạng thị trường bằng volume, (b) đặt volume tuyệt đối của hai thị trường cạnh nhau, (c) suy ra định vị hoặc hướng đầu tư từ tỷ trọng chủ đề ("cầu dịch lớn → đi hướng dịch"), (d) lấy Search Popularity của Apple Search Ads làm số cầu thay thế.

**Đúng:** Số cầu web chỉ đủ để mô tả cầu, ý định tìm kiếm và mùa vụ BÊN TRONG từng thị trường. Bốn ranh giới:

1. **Chỉ mô tả.** Xếp hạng thị trường, định vị, phân bổ ngân sách phải cross-ref install / CR / ARPPU thật (Business Metrics, App Store Connect, Play Console) — cầu web không phải install-intent. Mùa vụ đọc theo nhiều tháng: số tháng của Keyword Planner bị làm tròn theo bậc và có nhiễu, 12 tháng mới là một chu kỳ.
2. **Không xếp hạng, không so volume tuyệt đối giữa thị trường.** Seed, mức lọc, trần 10.000 từ khoá của API và dân số mỗi thị trường khác nhau nên thứ hạng chỉ là artifact của cách lấy mẫu. Chỉ dùng % trong cùng một thị trường, cùng bộ lọc cho mọi thị trường. (Khác §2: §2 so tỉ lệ có mẫu số giữa các thị trường cùng trạng thái.)
3. **Không dùng để định vị.** Phần cầu "dịch / tra một cụm" phần lớn ít addressable — người tìm chính công cụ dịch, tra một lần rồi đi. Đo trên bộ từ khoá ngành học/tra cứu tiếng Nhật (10/07/2026): loại này chiếm ≈35% cầu US và ≈12,5% cầu VN; vì vậy cầu dịch lớn không có nghĩa nên chuyển định vị sang dịch.
4. **Search Popularity của Apple Search Ads không phải số cầu.** Bậc 1–5, share trả theo khoảng decile — không phải lượt tìm (`config/asa-api-setup-HANDOFF.md` §7). Apple chỉ trả từ khoá app đã có hiển thị (lọc term dưới 10 impression/ngày), nên đây là mức chiếm hiển thị trên tập từ khoá của chính app, không phải danh sách cầu của thị trường. Báo cáo tạo ở cấp tổ chức Apple Ads, nơi nhiều app dùng chung một `asa_org_id` (`config/projects.json`): lần thử trong đợt nghiên cứu từ khoá 07/2026 trả từ khoá của app khác và rỗng ở JP/ID/US — theo ghi chú đợt đó, chưa kiểm lại được (không còn file đầu ra; bản kéo của một app khác ngày 25/09/2026 chỉ chứa `adamId` của chính app đó). Nếu dùng bậc 1–5 thì chỉ để phân tầng, không trộn thành trọng số lượt tìm (`.claude/rules/commands-cookbook.md`, mục `asa_category_sov.py`).

**Pipeline tái lập:** mọi con số của báo cáo cầu từ khoá chạy từ MỘT file bàn giao qua MỘT script xác định — `scripts/keyword_demand_classify.py` (bộ luật khai ở `config/keyword_taxonomy.json`, áp đồng đều mọi thị trường; mô tả ở `scripts/README.md`). Nguồn số: `scripts/google_ads_pull.py --preset keyword_ideas`. Không phân loại tay từng thị trường; không dùng số do agent lọc tay mà file bàn giao không có.

**Ví dụ thực tế:** Báo cáo nhu cầu từ khoá ngành tiếng Nhật 5 thị trường (JP/VN/TW/ID/US, 10/07/2026) bị phản biện The Evil chấm Flawed (3/10) hai vòng liền, vì suy thẳng từ % web sang xếp hạng đầu tư và định vị, và vì ba hệ số theme lệch nhau (thân báo cáo dùng số lọc tay, file bàn giao cho số khác). Bản sửa bỏ xếp hạng giữa thị trường và câu "focus VN", dùng một script cho cả thân báo cáo, CSV và dashboard, gắn mọi hàm ý còn lại với điều kiện kiểm chứng bằng install/CR in-store: `products/MA/Reports/ASO/global/2026/07/global_aso_all_20260710_keyword-market-demand.md` §0, §6.

**Check:** Trước khi viết một câu từ số Keyword Planner → câu đó đang MÔ TẢ cầu trong một thị trường, hay đang xếp hạng / so thị trường / định vị? Hai việc sau: cross-ref install, CR, ARPPU thật trước, hoặc bỏ câu. Mọi % tính trong cùng một thị trường; mọi số trong thân báo cáo phải có trong file CSV bàn giao.

## 15. Đường dẫn bằng chứng trong báo cáo phải tương đối gốc repo (phát hiện 24/10/2026)

**Sai:** Để agent ghi bằng chứng bằng đường dẫn tuyệt đối của máy đang chạy (có tên ổ đĩa, kiểu `D:/…/products/<MÃ>/…`) rồi đưa nguyên vào báo cáo hoặc trang chia sẻ. Máy khác pull về không có đường dẫn đó. Không cổng máy nào bắt: `report_lint` không kiểm đường dẫn, còn `scripts/agnostic_census.py` chỉ quét mã, cấu hình và tài liệu của skill, không quét `Reports/` hay `knowledge-base/` (kiểm 28–29/10/2026).

**Đúng:** Ghi tương đối gốc repo (`products/<MÃ>/…`, `Raw Data/…`). Bằng chứng nằm trong thư mục bị `.gitignore` chặn (như `scratchpad/`) thì nói rõ trong báo cáo là “chỉ có trên máy đã chạy nghiên cứu” — báo cáo MTC 24/10/2026 ghi câu này ở mục Caveat phương pháp.

**Check:** Trước khi ghi báo cáo hoặc trang do agent viết, quét chữ có dạng tên ổ đĩa theo sau là dấu hai chấm và dấu gạch (xuôi hoặc ngược), vd `D:/`, và đổi về tương đối. Bộ dựng MTC đổi ở đầu ra bằng regex gắn với tên thư mục gốc của đúng một máy, nên máy đặt repo ở thư mục khác sẽ không khớp; dặn agent ghi tương đối từ đầu thì bền hơn.

**Ví dụ thực tế:** đợt nghiên cứu TOEIC VN của MTC — `products/MTC/knowledge-base/data-notes/research-toeic-vn-20261024.md`.

## 16. Ảnh chụp trang mạng xã hội làm bằng chứng phải soi bằng mắt trước khi đăng (phát hiện 25/10/2026)

**Sai:** Đưa ảnh chụp hồ sơ TikTok/Facebook vào báo cáo hoặc trang mà không mở xem. Đợt nghiên cứu TOEIC VN của MTC, khi soi bằng mắt ngày 25/10/2026, loại 10 ảnh: hộp CAPTCHA của TikTok, hộp đăng nhập của Facebook, hộp cookie che nội dung, hoặc trang lỗi 404. Bước chụp vẫn báo thành công và file ảnh vẫn hợp lệ; chỗ hỏng nằm ở thứ người đọc nhìn thấy (Cổng 7 của `.claude/skills/_shared/analysis-integrity.md`).

**Đúng:** Xem từng ảnh (tờ ảnh thu nhỏ cho nhanh) trước khi đăng. Ảnh bị che thì loại khỏi bằng chứng và giữ số liệu bằng chữ lấy từ nguồn khác; không vượt CAPTCHA hay đăng nhập (`AGENTS.md`). Lưu danh sách ảnh đã loại trong mã dựng để lần dựng sau không đưa lại (MTC: `BLOCKED_IMG`).

**Check:** Cổng máy chỉ phủ một phần: `scripts/artifact_read_audit.py` chặn khi ảnh tải hoặc sinh trong phiên chưa được `Read`, nhưng không biết ảnh đã đọc có bị che hay không. Phần “ảnh đã mở có bị che không” do người dựng soi.

**Ví dụ thực tế:** `products/MTC/knowledge-base/data-notes/research-toeic-vn-20261024.md`.

---

## Quy tắc áp dụng

Trước khi finalize report/proposal, tự hỏi:
- [ ] Em có đang project pattern từ market khác không? Đã check data market này chưa?
- [ ] So sánh có cùng trạng thái thị trường không?
- [ ] Có assumption nào chưa verify bằng data không?
- [ ] Có attribute causation cho correlation không? Confounders đã list chưa?
- [ ] Có miss cross-market effects không?
- [ ] Seasonal events có verify hành vi cụ thể chưa? (holiday thật hay chỉ cultural event?)
- [ ] Đã chạy qua 4 STOP-AND-CHECK triggers chưa?
- [ ] **Đã đọc `metric-definitions.md` + `asc-data-methodology.md` trước khi analyze?** (phòng lỗi 9, 10)
- [ ] **Đã scan daily anomaly baseline period?** (phòng lỗi 11)
- [ ] **Period length đã normalize nếu khác độ dài?** (phòng lỗi 12)
- [ ] **"Data không có" đã verify bằng daily scan + anomaly check + cross-ref?** (phòng lỗi 13)
- [ ] **Số cầu từ web (Keyword Planner) chỉ đang MÔ TẢ cầu / mùa vụ trong từng thị trường?** Không xếp hạng, không so volume tuyệt đối giữa thị trường, không dùng để định vị, không lấy ASA Search Popularity làm số cầu? (phòng lỗi 14)
- [ ] **Đường dẫn bằng chứng đã tương đối gốc repo, và ảnh bằng chứng đã mở xem có bị che không?** (phòng lỗi 15, 16)
