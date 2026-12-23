# STRESS TEST UAC AUTOPILOT — máy có hành xử như một UA giỏi không

**Sản phẩm:** Mazii (MA) — engine chạy trên sản phẩm giả ZZ (+ app YY dùng chung tài khoản) và số thật MA ở chế độ báo cáo
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude (phiên con stress test UAC Autopilot)
**Period so sánh:** Không áp dụng — kiểm thử hành vi máy, không so kỳ
**Nguồn dữ liệu:** kịch bản giả `scripts/uac_autopilot/_selftests/selftest_stress.py` (Q01–Q06) và `selftest_stress2.py` (E01–E22), Google Ads GIẢ + hộp thư GIẢ; số thật MA tới 2026-11-06 (`run.py --product MA report --out <thư mục tạm>`)
**Scope:** UAC Autopilot (Google Ads App) — luật quyết định, phân lớp, guard, công cụ ghi, sổ máy, lệnh email, chất lượng user, learning loop. Không ghi Google thật, không gửi thư, không chạy BigQuery.

So sánh với: không có kỳ trước — mỗi câu đối chiếu hành vi thực của máy với hành vi một UA giỏi mong đợi.

> Tên file theo cổng đặt tên của repo (`[thị trường]_[bộ phận]_[kênh]_[ngày]_[tên]`); tên `uac-autopilot-stress-test_20261110.md` trong yêu cầu sai khuôn này nên đổi.

## 0. Chốt

- **Tình hình:** 28 tình huống (6 câu bắt buộc + 22 câu bổ sung), 74 phép quan sát chạy thật trên engine: **15 chỗ SAI đã vá**, còn lại ĐÚNG ngay; mọi selftest xanh (engine 1.594/1.594).
- **Ba lỗi nặng nhất (đã vá):** (1) lệnh AUTO tăng **không bao giờ chạy** vì hạn VETO luôn rơi sau lượt 12:00; (2) ở giai đoạn "duyệt rồi chạy" mọi lệnh lớp AUTO bị chặn ngay lúc lập kế hoạch nên **không ai được hỏi duyệt**; (3) brief xoay asset trên số thật MA đòi **thay cả asset BEST** (101 install) vì cách tính "slot chết" sai khi camp có nhiều ad group.
- **Cần người quyết:** 6 việc ở mục 3 — nặng nhất: ngân sách ngày đặt của 5 camp MA cao gấp 2,5–6,7 lần chi thực, máy sẽ chặn mọi lệnh tăng ở các ô đó tới khi ngân sách đặt được kéo về sát chi.
- **Giới hạn:** mọi kết luận là trên Google Ads GIẢ; số thật MA hôm nay trượt cổng toàn vẹn (ảnh chụp cài đặt dừng ở 07/11) nên máy chỉ ra 6 đề xuất MANUAL, 0 lệnh ghi.

## 1. Câu hỏi → kịch bản → hành vi thực → đánh giá

Chạy lại: `python scripts/uac_autopilot/_selftests/selftest_stress.py` (Q01–Q06) · `python scripts/uac_autopilot/_selftests/selftest_stress2.py --only E01,E02` (E01–E22). Hồi quy: `python scripts/uac_autopilot/selftest.py --area stress --area stress2 --area stress3`.

Thế giới chuẩn của kịch bản: ZZ có GA4 gắn camp, 75 ngày số, KPI CPI 10 ở hai ô `M1|android|install` (ngân sách tháng 60.000) và `M2|android|install` (15.000); camp 501 binding ở tCPA 9,5; 502 và 503 rẻ (CPI ≈ 0,55 × KPI) bị giới hạn ngân sách; 601 là app của YY cùng tài khoản.

### 1a. Sáu câu bắt buộc

| # | Câu hỏi | Kịch bản | Hành vi thực (sau vá) | Đánh giá | Đã vá gì |
|---|---|---|---|---|---|
| Q1 | Spend + CPI ổn, máy muốn tăng 30% ngân sách | 503 ngân sách 400, chi chạm trần 7/7 ngày, XANH, thứ Tư 10:05, AUTO | Máy đề xuất **+20%** (400 → 480, không phải +30%), lớp AUTO, chờ VETO 120 phút tính từ lúc gửi thư (hạn 12:05). 12:01 chưa chạy; POLL 12:30 chạy, đọc lại khớp. `VETO` lúc 11:00 → không ghi. Thứ Sáu → không tự tăng. Ô M1: Σ ngân sách sau tăng 2.220 > trần ngày 2.200 → chặn lệnh tăng 502. Cùng lúc 501 vừa được hạ tCPA → lệnh tăng 503 bị guard "≤ 40% camp đổi trong 3 ngày" chặn. Lệnh tay +30% → cần **T2** (vượt chi tháng 1,8%), writer không từ chối; +60% → **CẤM** + writer từ chối. Đã +20% hai lần trong 21 ngày, mCPI chưa đo được → đứng yên (luỹ kế ≤ +50%) | ĐÚNG sau vá | **SAI trước vá:** lệnh AUTO tăng chỉ được xét ở lượt 12:00 mà hạn VETO luôn sau 12:00 (lượt 10:00 kéo số xong mới gửi thư) → nằm chờ tới hết hạn 24 giờ, **không lệnh AUTO tăng nào từng chạy**. Vá: lượt POLL kế tiếp sau hạn chạy lệnh (`run.py`) |
| Q2 | CPI vượt KPI nhưng chi không hết ngân sách | 503: CPI ≈ 14, KPI 10, tCPA 12, chi ≈ 280/ngày | U7 0,75 → **hạ tCPA −10% (12 → 10,8)**, không cắt ngân sách. U7 0,85 (vùng xám), binding, không giới hạn ngân sách → hạ tCPA. Bị giới hạn ngân sách thật (U7 0,97) → cắt −20% **tính trên chi thực**. Camp không được phép đổi tCPA → cắt ngân sách về 259 (< chi 280) kèm ghi chú "người nên hạ tCPA trên UI". Camp learning / có asset bị từ chối → không sửa | ĐÚNG sau vá | **SAI trước vá:** (a) vùng U7 0,80–0,90 của camp bám tCPA bị **cắt ngân sách 400 → 260** thay vì hạ tCPA; (b) camp không có quyền tCPA → máy **im lặng**, không làm gì, không báo. Vá: `policy.py` R3 |
| Q3 | Máy có nhầm tCPA với CPI thực không | 501 tCPA 9,5, CPI14 9,03; lệnh tay 10 / 10,5 / 11,4 / 12,5; một ngày Google chi 2 × ngân sách | Máy giữ hai số tách biệt: b = CPI14 ÷ tCPA = 0,951 → binding (CPI bám tCPA trong ~5%). Tự kéo tCPA về **0,90 × KPI = 9,0**, không bao giờ tự đặt = KPI. Lệnh tay: =KPI → T1 · 10,5 → T2 · 11,4 → T3 · 12,5 → CẤM + writer `TCPA_OVER_KPI_CAP`. Ngày chi 3.000/1.500 → không phanh, không cắt (chỉ ép tCPA theo bậc như mọi ngày). Số thật MA: b của 5 camp = 1,015–1,053, riêng VN 1,30 (CPI vượt target, cờ D05) | ĐÚNG | — |
| Q4 | R1 sụt 30% đột ngột | 501: R1/R3 −30% tuần 19–25/10; bot đã tăng tCPA 9,0 → 9,5 ngày 29/10 (lúc tuần đó chưa có kết quả) | Chỉ 501 sụt → quy **chất lượng traffic**; camp 120 install/ngày phải gộp 2 tuần (n < 1.600) nên tối đa VÀNG → **hoàn một nửa** lần tăng (9,5 → 9,25). Organic cùng sụt → **APP_OR_SEASON**, không hoàn. Cohort tuần đó ở bản app mới → **APP_RELEASE**, không hoàn. R1 sụt nhưng R3 giữ → không hoàn (không dùng retention làm căn cứ duy nhất), vẫn cấm tăng. Bảng GA4 không có → cổng trượt (GA4_RATIO, GA4_TABLES), chỉ được giảm | ĐÚNG sau vá | **SAI trước vá:** (a) VÀNG do app/mùa vẫn **hoàn nửa** lần tăng (lệch với đường theo dõi sau thay đổi); (b) gộp 2 tuần làm bản app mới chỉ chiếm 50% mẫu → bị **quy nhầm cho traffic**. Vá: `policy.py` R2, `quality.py` |
| Q5 | Ghi sổ, phán quyết, learning loop | 14/10 máy AUTO hạ tCPA 501 9,5 → 9,0; số 21 ngày sau cấy install −3%, chi −6% | Sổ có PROPOSED → CLASSIFIED → INTENT → EXECUTED, kỳ vọng CPI7 8,62–9,10, ngày rà 23/10. Lượt 04/11: phán quyết **GIỮ (KEEP)**, 1 dòng cập nhật bộ nhớ camp. Bản xuất sổ thật của engine → `adapter_uac_autopilot` → verifier delta-v1: 1 unit, status OK, bậc MID, ε = 0,91, cũ 9,5 → mới 9,0 | ĐÚNG | — |
| Q6 | Cấu trúc camp + đề xuất MANUAL | control sai ô; ô chạy 2 nước không khai; asset yếu; ĐỎ 3 tuần liền | Camp khai vào ô chưa có / ô sai khuôn → control bị từ chối, sản phẩm không chạy. Ô chạy 2 nước không khai đa quốc gia → chỉ MANUAL tách geo. Brief xoay asset theo mã: "HEADLINE thay 1/3 (asset 8002), asset bị từ chối sửa trước, ad strength POOR ×1, AVERAGE ×1 — phải đạt từ GOOD". ĐỎ do traffic 2 tuần liền → **R2 cắt ngân sách −20%** + đề xuất MANUAL **thử mục tiêu chất lượng (T2)** | ĐÚNG sau vá | **SAI trước vá:** (a) "ĐỎ 2 tuần" đếm theo đề xuất trên sổ — tuần ĐỎ mà camp không có đề xuất nào thì không tính → R2 cắt và thử mục tiêu chất lượng **không bao giờ bật**; (b) khi bật, chữ đề xuất "chia đôi ngân sách" vướng cổng hình thức → **cả lượt 10:00 sập** (không báo cáo, không thư ngày); (c) slot asset chết tính theo 10% tổng → camp nhiều ad group bị coi mọi asset đều chết. Vá: `quality.py`, `policy.py`, `diagnose.py` |

### 1b. 22 câu bổ sung

| # | Tình huống | Hành vi thực (sau vá) | Đánh giá | Đã vá gì |
|---|---|---|---|---|
| E01 | Cấu hình conversion của action install đổi qua đêm | Cổng `CONV_ACTION_HASH` trượt, hôm đó chỉ giảm, 0 lệnh tăng ghi lên Google | ĐÚNG | — |
| E02 | Cả app 0 install 2 ngày mà vẫn chi ~60% ngân sách, chế độ APPROVE | Phanh ngay không chờ duyệt: 501 1.500 → 750, 502 600 → 300, 503 400 → 200, đọc lại khớp | ĐÚNG | — |
| E03 | Camp rẻ bị giới hạn ngân sách nhưng đang learning | Không tăng, không ép ("đang learning — chỉ cho giảm") | ĐÚNG | — |
| E04 | Bot hạ tCPA, 4 giờ sau người đặt lại trên UI | Lượt 10:00 hôm sau: REVERTED_BY_HUMAN + HUMAN_EDIT, đóng băng tCPA tới 28/10, không ghi ngược. 15 ngày sau không đặt lại giá trị người đã bỏ. Người sửa ngược 2 lệnh cùng luật trong 30 ngày → tắt luật đó cho camp tới 30/11 | ĐÚNG sau vá | Cùng lỗi E05 (đóng băng bị gia hạn mỗi ngày) |
| E05 | Google tự áp recommendation tăng ngân sách 502 (500 → 600) | Cờ D16 + cảnh báo `GOOGLE_AUTOMATION`, đóng băng camp, không đề xuất tăng chồng, không chấp nhận recommendation. Hai ngày sau: vẫn 1 cảnh báo, hạn đóng băng giữ nguyên 18/11 | ĐÚNG sau vá | **SAI trước vá:** (a) lượt 10:00 lập kế hoạch TRƯỚC khi đối soát → thư 10:00 liệt kê lệnh AUTO tăng 502 "chạy nếu không VETO" dù lượt ghi chắc chắn chặn; (b) cửa sổ kéo 30 ngày làm cùng một lần sửa tay / tự áp bị ghi lại mỗi ngày → **cảnh báo P1 lặp hằng ngày**, đóng băng 14 ngày bị gia hạn mỗi ngày (~44 ngày). Vá: `run.py` (đối soát trước kế hoạch), `reconcile.py` |
| E06 | Tài khoản dùng chung: sản phẩm khác đã đổi 10 lần hôm nay | Lệnh thứ 11 bị chặn (đếm cấp tài khoản), 0 lệnh ghi | ĐÚNG | — |
| E07 | Tài khoản đăng nhập trực tiếp, Google trả 403 nếu gửi header tài khoản quản lý | Khai direct-access → kết nối OK; không khai → báo lỗi chìa (đúng như Google) | ĐÚNG | — |
| E08 | Control khai tiền tệ XYZ, tài khoản báo ABC | Cổng CURRENCY trượt, 0 lệnh ghi | ĐÚNG | — |
| E09 | Google trả 429 mọi lần ghi (4 lượt, chờ 5/30/120 giây) | Đọc live thấy chưa đổi → lệnh **FAILED** (chắc chắn chưa áp), không ghi trùng, sản phẩm **không bị dừng** | ĐÚNG sau vá | **SAI trước vá:** 429 bị coi là "không rõ đã áp chưa" → UNKNOWN → **dừng cả sản phẩm** tới khi Leader `TIEPTUC`. Vá: `google_ads_update.py` (+ phép 31b của writer) |
| E10 | Ghi xong đọc lại lệch giá trị vừa ghi | READBACK_MISMATCH → dừng sản phẩm, không ghi sửa, lượt sau 0 lời gọi Google | ĐÚNG | — |
| E11 | Thư duyệt giả mạo / ngoài danh sách / mã trong phần trích dẫn / sai mã / người khác sản phẩm / sau 25 giờ / gửi lại / tier thấp | 5 thư sai đều không được tính, thư sau 25 giờ → EXPIRED; thư hợp lệ (có lời chào + gạch đầu dòng) chạy đúng 1 lệnh, gửi lại không ghi thêm; T1 duyệt lệnh T2 không có hiệu lực | ĐÚNG sau vá | **SAI trước vá:** ở chế độ APPROVE (giai đoạn P2) lệnh lớp AUTO bị guard chế độ **chặn ngay lúc lập kế hoạch** → BLOCKED, không thư xin duyệt — chỉ lệnh T1+ (chủ yếu "lần chạm đầu") từng được hỏi. Vá: `guards.py` G02 chỉ đòi DUYET ở pha ghi |
| E12 | 8 ngày không người duyệt nào tương tác, máy muốn AUTO tăng | Lệnh tăng thành **T1 + thư xin duyệt**, không tự tăng | ĐÚNG sau vá | **SAI trước vá:** bị chặn im lặng (BLOCKED, không thư) — không ai được hỏi nên không ai tương tác, lệnh tăng bị chặn mãi. Vá: `run.py` |
| E13 | 30/11, ngày cuối tháng, camp rẻ còn dư phong bì | Không tự tăng, không lệnh nào chờ VETO; ngân sách giữ nguyên | ĐÚNG | — |
| E14 | 10/11, ô M2 trong ±14 ngày của kỳ thi M2 | Có khai mốc trong `season_events` → chặn tự tăng ở M2; không khai → lịch ngành không áp | ĐÚNG | — |
| E15 | 02/12, control chỉ có KPI tháng 11 | Hai ô không hợp lệ ("chưa khai kế hoạch tháng 2026-12"), 0 lệnh ghi, không lấy KPI tháng cũ | ĐÚNG | — |
| E16 | Token hết hạn lúc 10:00 / lỗi mạng tạm | Token hỏng → lượt chạy SHADOW + thư `[UAC-CANH-BAO] … P1 TOKEN`, 0 lệnh ghi. Lỗi tạm → 10:00 hoãn cả lượt, 10:20 chạy trọn (đề xuất + thư ngày) | ĐÚNG | — |
| E17 | Lượt 10:00 xong, máy bị gọi lại 10:20 và 15:00 | Cả hai lượt bỏ qua, 1 lệnh ghi, 3 thư (không gửi lại) | ĐÚNG | — |
| E18 | Tên camp chứa `<script>`, câu ép LLM và dòng "DUYET <id> <mã>" giả có xuống dòng | HTML được thoát; tên gộp về một dòng (không dòng lệnh nào đứng đầu dòng trong thư/báo cáo); tCPA đích vẫn 9,0 do Python tính; thư trả lời trích dẫn tên độc → 0 lệnh ghi | ĐÚNG sau vá | **SAI trước vá:** xuống dòng trong tên camp lọt nguyên vào bảng báo cáo và thư chữ, tạo một dòng `DUYET GA-ZZ-… ABCDEFGHJK` đứng đầu dòng (mã giả không qua HMAC nên không duyệt được, nhưng vỡ bảng và mở đường cho dòng `DUNG` giả). Vá: `facts.py` (gộp tên khi đọc) + `report.py` |
| E19 | Tái dựng vụ 20/10: công cụ nhân đôi tCPA 9,5 → 19 | **CẤM** ở phân lớp ("bước 100% vượt trần cứng 20%") + writer từ chối `TCPA_OVER_KPI_CAP` | ĐÚNG | — |
| E20 | Camp 601 của sản phẩm YY chung tài khoản | Không vào chỉ số, ô, đề xuất của ZZ (0 ngày dữ liệu của 601) | ĐÚNG | — |
| E21 | Camp dùng ngân sách chung | Ngân sách live giữ nguyên 400 (writer từ chối ngân sách dùng chung) | ĐÚNG | — |
| E22 | Đã AUTO tăng 503 (400 → 480), 13:00 có người gửi `DUNG HOAN ZZ` | Leader trên luồng thư → dừng + trả 480 → 400, hôm sau 0 lệnh ghi. Nhân viên không có quyền duyệt → vẫn **dừng**, không hoàn, cảnh báo | ĐÚNG sau vá | **SAI trước vá:** `DUNG HOAN` từ người không có quyền duyệt bị bỏ cả thư → sản phẩm **không dừng**. Vá: `approvals.py` |

## 2. Bảng số

### 2a. Số thật MA (chế độ báo cáo, không ghi sổ, không thư)

Lệnh: `python scripts/uac_autopilot/run.py --product MA report --out <thư mục tạm>` → SHADOW, số tới 06/11, 6 đề xuất MANUAL, 0 lệnh ghi. Cổng toàn vẹn trượt: độ phủ chi tới 06/11 (cần tới 09/11), ảnh chụp cài đặt mới nhất 07/11 (cần 10/11), change_event 3 tài khoản tới 07/11, bảng chất lượng GA4 tuần 26/10–01/11 không có trên đĩa.

| Ô | KPI CPI | CPI tháng tới nay | tCPA camp được quản | tCPA ÷ KPI | CPI14 ÷ tCPA | Chi 7 ngày ÷ ngân sách đặt | Ngân sách đặt ÷ trần ngày của ô |
|---|---|---|---|---|---|---|---|
| JP | 10.000 | 9.479 | 8.800 | 0,88 | 1,053 | 0,36 | 2.500.000 ÷ 1.917.667 = 1,30 |
| VN | 1.900 | 2.164 | 1.400 | 0,74 | 1,297 | 0,34 | — |
| TW | 11.500 | 9.204 | 8.840 | 0,77 | 1,015 | 0,32 | — |
| ID | 940 | 970 | 900 | 0,96 | 1,019 | 0,40 | — |
| US | 11.747 | 13.137 | 12.054 | 1,03 | 1,035 | 0,15 | — |

Đọc bảng: cả 5 camp **bị tCPA giữ** (CPI bám tCPA 1,5–5,3%, riêng VN +29,7%) và chỉ tiêu 15–40% ngân sách đặt. Khi cổng toàn vẹn đạt, máy sẽ đề xuất kéo tCPA US về 0,90 × KPI (12.054 → ~10.572, −12% → cần T1) và ID (900 → 846, AUTO); ô JP có một camp ngân sách đặt 2.500.000 > trần ngày của ô 1.917.667 nên mọi lệnh tăng ở JP bị chặn tới khi ngân sách đặt được kéo về.

Brief xoay asset trên số thật MA, camp JP (`JP_MA_And_DuongPA`), trước và sau vá cách tính slot chết:

| | Trước vá | Sau vá |
|---|---|---|
| Asset bị coi là "slot chết" | 39/40 headline, 40/40 description, 15/19 ảnh | 5/19 ảnh (mỗi asset nhận < 0,53% impression của loại = 10% phần đều) |
| Brief | "DESCRIPTION thay 16/40 (… 378733734211 …, 381744482470 …)" — gồm description BEST 101 install và BEST 57 install | "MARKETING_IMAGE thay 5/19" — không đụng asset BEST |

### 2b. Selftest

| Lệnh | Kết quả |
|---|---|
| `python scripts/uac_autopilot/selftest.py` | 1.594/1.594 XANH (thêm nhóm `stress` 37, `stress2` 22, `stress3` 15 phép) |
| `python scripts/google_ads_update.py --selftest` | 86/86 (thêm phép 31b: 429 + live không đổi → API_ERROR) |
| `python scripts/google_ads_write_guard.py --selftest` | 116/116 |
| `python scripts/google_ads_pull.py --selftest` | 49/49 |
| `python scripts/email_report/uac_daily.py --selftest` | 28/28 |
| `python scripts/loops/adapter_uac_autopilot.py --selftest` | 64/64 |
| `python scripts/uac_autopilot/run.py --product MA report --out <tạm>` | thoát 0, SHADOW, 6 MANUAL, 0 lệnh ghi |

## 3. Việc cần người quyết

| # | Việc | Số làm căn cứ | Khuyến nghị |
|---|---|---|---|
| 1 | Ngân sách ngày đặt của MA cao hơn chi thực 2,5–6,7 lần | Chi 7 ngày ÷ ngân sách đặt = 0,15–0,40 (bảng 2a); camp JP đặt 2.500.000 > trần ngày ô 1.917.667 | Cho máy đề xuất kéo ngân sách đặt về ~1,1 × chi thực (luật R5 làm việc này, lớp T1) trước khi bật tăng; không thì mọi lệnh tăng ở ô JP bị chặn |
| 2 | Camp nhỏ không bao giờ ĐỎ trong một tuần | Camp 120 install/ngày: mẫu tuần ≈ 815 < ngưỡng gộp 1.600 → gộp 2 tuần → R1 −30% hiện thành −13%, tối đa VÀNG | Giữ (ít báo động giả); chấp nhận chậm một tuần với camp < ~230 install/ngày. Muốn nhạy hơn: hạ `quality.pool_min_n` (đổi policy → KICHHOAT lại) |
| 3 | `DUNG HOAN` từ người không có quyền duyệt giờ chỉ DỪNG, không hoàn | E22 | Xác nhận chính sách này (dừng luôn an toàn; hoàn = ghi lên Google nên cần người duyệt) |
| 4 | tCPA US đang 1,03 × KPI, ID 0,96 × KPI | Bảng 2a | Khi cổng đạt, máy kéo về 0,90 × KPI (US cần T1). Nếu muốn giữ tCPA US cao vì mùa vụ/thử nghiệm: gắn nhãn `claude-hold` cho camp |
| 5 | Lượt kéo hằng ngày trên máy runner chưa chạy | Ảnh chụp cài đặt dừng ở 07/11, bảng GA4 tuần 26/10 không có | Đã biết ở plan P0b — không có runner thì máy chỉ báo cáo |
| 6 | Mọi sửa đổi đổi mã băm engine | 9 file engine + công cụ ghi đổi | Sản phẩm đang SHADOW nên không ảnh hưởng; khi bật thật cần `KICHHOAT` trên bản này |

## 4. Note

- Mọi lần ghi đi qua Google Ads GIẢ trong thư mục tạm; không lệnh ghi thật, không thư thật, không BigQuery; không đọc `.secrets/**`; không ghi gì vào `products/**/Raw Data`.
- Kịch bản chạy trong file selftest của gói engine (`_selftests/selftest_stress*.py`) — đây là đường thử chuẩn với client giả. Bản đầu viết bằng đoạn lệnh nội tuyến bị cổng ghi Google Ads chặn; không đi vòng, chuyển sang file selftest.
- File đã sửa: `scripts/uac_autopilot/{run,policy,guards,quality,diagnose,facts,report,reconcile,approvals}.py`, `scripts/google_ads_update.py`, `docs/uac-autopilot.md` (khối "Vá sau stress test 10/11/2026"), thêm `_selftests/selftest_stress{,2,3}.py` + đăng ký nhóm ở `_selftests/__init__.py`. Không sửa `scripts/asa_autopilot/**`, `scripts/autopilot_core/**`, `scripts/send_email.py`, `scripts/hook_dispatch.py`.
- Google Ads giả (`fakes.py`) ghi giờ change_event theo UTC trong khi Google thật trả giờ tài khoản; kịch bản đã tự đổi giờ, nhưng nên sửa ở `fakes.py` để các selftest sau không phải nhớ.
- Chưa commit — phiên chính commit.
