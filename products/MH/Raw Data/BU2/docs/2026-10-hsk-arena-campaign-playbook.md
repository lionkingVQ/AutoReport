---
title: Playbook triển khai campaign Đấu trường HSK — action phía Sản phẩm (trước · trong · sau) + bài học kỳ HSK30-2610
date: 2026-10-22
role: product
product: migii-hsk
owner: Thắng ND (PO)
áp dụng cho: mọi kỳ Đấu trường HSK (app + web), kỳ tới gần nhất là Đấu trường HSK 3.0 đợt 2 — 23–29/11/2026 (C4 "Tổng duyệt trước 13/12")
---

# Playbook triển khai campaign Đấu trường HSK — phía Sản phẩm

**Mục đích:** gom toàn bộ việc Product phải làm cho một kỳ Đấu trường thành checklist theo 3 giai đoạn, kèm danh sách vấn đề đã gặp ở kỳ **HSK30-2610** (Đấu trường HSK 3.0 × Học Bá, thi 12–18/10/2026) để kỳ sau không lặp lại.
**Phạm vi:** chỉ action của Product (PO/BA/Design/Data, phối hợp Tech, Content, đối tác). Việc truyền thông, ngân sách, KOC thuộc Marketing — xem [[2026-10-marketing-migii-hsk]] mục 5.2 và [[2026-Q4-HSK-marketing]].
**Nguồn tổng hợp:** [[2026-09-dau-truong-hsk-3.0-PRD-draft]] · [[2026-10-admin-cham-viet-dau-truong-PRD-draft]] · [[2026-10-tong-ket-dau-truong-hsk-PRD-draft]] · [[2026-10-13-hsk-arena-result-dashboard-data-inventory]] · [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]] · [[2026-10-14-hsk-arena-participation-by-source-platform]] · [[2026-10-16-hsk-arena-knowledge-tags-qc]] · [[2026-10-20-hsk-arena-full-flow-funnel-spin]] · [[2026-10-22-hsk-van-de-trai-nghiem-cho-marketing]] · [[hsk-arena-recap-data-spec]]

**Phù hợp chiến lược:** Đấu trường là kênh "biết mình đang ở đâu với HSK 3.0" (first-mover) trong [[migii-hsk-strategy-2026]] và là nguồn CR phụ từ liên kết B2B Học Bá trong [[2026-Q4-HSK-plan]]. ⚠️ Hai điểm đang lệch chiến lược, cần BO/Marketing để ý: (1) mã vòng quay `ARENA60` phát cho ~1.000 thiết bị, có thể xung đột luật sale T10 (không phát mã sâu ±2 ngày quanh mốc sale, không sale 16–18/10); (2) Đấu trường chưa nối được vào việc học hằng ngày (người thi chỉ 22–23% quay lại sau 2 ngày), trái với hướng "daily companion" và Retention của chiến lược.

---

## 1. Kỳ HSK30-2610 trong 10 dòng

| Chỉ số | Kết quả | So KPI |
|---|---|---|
| Người vào thi | **3.991 thiết bị** (~3.880 người) · app 2.614 · web 1.377 | Khả thi 4.000 / Mục tiêu 5.000 → sát Khả thi |
| Migii / Học Bá (toàn kỳ 12–19/10, theo nguồn chọn cuối) | **2.606 / 1.178** (207 thiết bị không chọn nguồn) | Migii 109% Khả thi 2.400 (87% Mục tiêu 3.000) · **Học Bá 74% Khả thi 1.600** (59% Mục tiêu 2.000); 74% người thi Học Bá đi qua web |
| Sảnh → bấm tham gia | app 42% · web 47% | App: 98% lượt vào sảnh do popup tự mở |
| Làm đủ bài / vào thi | **app 49%** · web 82% | KPI hoàn thành 70% chỉ đạt nếu tính thô |
| Bỏ dở dừng ở phần Nghe | app 88% · web 70% | "Vào xem thử", không phải bỏ vì khó |
| Mở vòng quay / có kết quả | **app 30%** · web 54% | App chỉ có lối vào qua nút nổi |
| Trúng `ARENA60` | ~1.000 thiết bị, có event mua 0,5–1,7% | Chưa đối chiếu purchase-history |
| Đậu HSK1 / HSK2 | 86% / 93% (giữa kỳ) | Đề H1–H2 "dễ đậu" → yếu thông điệp upsell |
| Premium trong người quay | app 21–25% · web 8% | Vòng premium 65% "may mắn lần sau" |
| Quay lại sau 2 ngày | 22–23% (người không thi 14–17%) | Không giữ chân sau kỳ |

---

## 2. Timeline chuẩn một kỳ (T = ngày mở thi)

| Mốc | Thời điểm | Việc chính của Product | Điều kiện qua mốc |
|---|---|---|---|
| **K0 — Kick-off** | T-30 | Chốt scope R1/R2, lịch kỳ, thể lệ, KPI, owner | PRD có lịch + scope đã ký; Tech xác nhận kịp |
| **K1 — Gửi format đề mẫu** | T-28 | Product gửi đối tác format đề mẫu (template import theo kind, quy cách audio tổng, ảnh, điểm từng câu) | Đối tác xác nhận hiểu format |
| **K2 — Đối tác soạn đề, Product QC** | T-28 → T-16 | Đối tác làm đề theo format; Product QC từng level, yêu cầu sửa nếu cần | Mỗi level qua QC (mục 3.2) |
| **K3 — Đủ đề 6 level, nhập database** | T-15 → T-14 | Product đẩy đề lên database; validate; chốt tracking spec trước khi build | Đủ câu/dạng theo blueprint, mọi kind có renderer |
| **K4 — Product test bản build test** | T-13 → T-11 | Tech build bản test; Product test nội bộ đề + luồng làm bài + tracking (mục 3.7) | 0 lỗi blocker |
| **K5 — Đối tác test bản test** | T-10 → T-7 | Product gửi bản test cho đối tác qua **Firebase App Distribution** (Android) và **TestFlight internal testing** (iOS) + web staging; đối tác test chất lượng đề và luồng làm bài; sửa và nhập lại | Đối tác xác nhận OK bằng văn bản |
| **K6 — Đẩy store bản chính thức** | T-7 | Nộp bản chính thức lên store (iOS cần thời gian review); khoá đề; chạy `/scoring/v3-batch/prepare` | Build đã duyệt trước T-4 |
| **K7 — Phát hành "Sắp diễn ra"** | T-3 | Event lên trạng thái Sắp diễn ra; dashboard + bộ lọc test chạy thử | Dashboard có số dry-run đúng |
| **K8 — Rà soát cuối (go/no-go)** | T-1 | Rà checklist mục 3.9, quyết mở thi đúng giờ hay dùng phương án dự phòng | Mọi mục ✅ hoặc có phương án |
| **Diễn ra** | T → T+6 | Runbook ngày (mục 4) | — |
| **Đánh giá giữa kỳ** | T+2 | Báo cáo giữa kỳ, kích hoạt nhánh tăng traffic nếu < 50% KPI | — |
| **Chốt kết quả** | T+7 09:00 | Công bố lô cuối + BXH chung cuộc | Mọi lượt đã có điểm Viết |
| **Tổng kết + đáp án** | T+7 → T+10 | Dashboard Tổng kết chung + cá nhân: hướng kỳ sau là tự đồng bộ khi có full kết quả, mở bằng Remote Config; kỳ HSK30-2610 phải phát hành lại app (mục 5.1) | Snapshot `published` |
| **Sự kiện tự ẩn** | Hết thời gian hiển thị theo cấu hình admin | Hệ thống tự ẩn; Product kiểm tra đã ẩn, điểm Viết đã khoá | — |
| **Đo đơn tăng thêm + retro** | T+14 → T+16 | Báo cáo 2 bên có nhóm đối chứng; retro; cập nhật playbook | — |

> Kỳ HSK30-2610: kick-off 29/09 cho mở thi 12/10 → chỉ còn **4 ngày làm việc** tới pre-test. Nhiều lỗi ở mục 6 (tracking web vá trong lúc chạy, GA4 custom definition đăng ký đúng ngày mở) bắt nguồn từ timeline này. **Kỳ đợt 2 (23–29/11): kick-off muộn nhất 24/10.**

---

## 3. TRƯỚC khi triển khai (T-30 → T-1)

### 3.1 Scope, thể lệ, quy tắc
- [ ] PRD kỳ mới kế thừa [[2026-09-dau-truong-hsk-3.0-PRD-draft]]; ghi rõ cái gì thay đổi so với kỳ trước.
- [ ] **Đồng bộ thể lệ với cấu hình thật.** Kỳ HSK30-2610: PRD ghi Free 1 lượt / Premium 2 lượt, thực tế mặc định 3 lượt và vòng quay tặng thêm lượt (không giới hạn). Thể lệ, PRD, admin phải cùng một con số.
- [ ] Chốt **quy tắc thi lại** trước khi mở (mục 7, Q1): cùng đề hay đổi đề, lượt nào tính BXH.
- [ ] Chốt **`back_exit` có trừ lượt không** và có tính là "đã thi" không (mục 7, Q2).
- [ ] Chốt lịch chấm Viết theo lô (gom 00:00–23:59, chấm 00:30/03:00/06:00, công bố 09:00) và giờ đóng/nhận bài muộn.
- [ ] Chốt luật xếp hạng: điểm → thời lượng → giờ nộp; tài khoản pre-test/test loại khỏi BXH.
- [ ] Chốt phạm vi ngôn ngữ (kỳ trước chỉ `vi`).

### 3.2 Nội dung & đối tác

**Luồng đề thi (K1 → K6):**

```
Product gửi format đề mẫu → Đối tác soạn đề theo format → Product QC từng level
   → cần sửa? → Đối tác sửa → Product QC lại (lặp tới khi đạt)
→ Đủ đề 6 level → Product đẩy lên database
→ Tech build bản test → Product test nội bộ (đề + luồng làm bài + tracking)
   → lỗi? → Tech/Product sửa, test lại
→ Product gửi bản test cho đối tác: Android qua Firebase App Distribution, iOS qua TestFlight internal testing, + web staging
→ Đối tác test chất lượng đề + luồng làm bài
   → lỗi? → sửa, nhập lại database, đối tác test lại
→ Đối tác xác nhận OK → đẩy store bản chính thức
```

| Bước | Product làm gì | Đầu ra |
|---|---|---|
| Gửi format | Gửi template import theo kind + 1 đề mẫu đã điền đủ; quy cách audio tổng phần Nghe, ảnh, điểm từng câu Viết, thời gian từng phần | Đối tác xác nhận format, hạn nộp từng level |
| QC đề | Soát: đủ số câu/dạng theo blueprint; đáp án khớp giải thích; audio khớp lời thoại và đúng độ dài; ảnh đủ; độ khó hợp level (H1–H2 kỳ trước đậu 86–93%); gắn tag kiến thức | File QC ghi lỗi từng câu, mức độ, yêu cầu sửa |
| Nhập database | Import đủ 6 level; kiểm tra mọi kind có renderer, đủ file media | Đề trên môi trường test |
| Test nội bộ | Làm đủ 6 level trên app + web theo ma trận mục 3.7; kiểm tra chấm điểm, chấm Viết, event | Danh sách lỗi đã đóng |
| Gửi đối tác test | Cấp tài khoản pre-test; gửi bản test qua Firebase App Distribution (Android) / TestFlight internal testing (iOS) — Product tự cài thử trước khi gửi; link web staging; kênh báo lỗi chung | Đối tác xác nhận OK |

- [ ] Gửi format đề mẫu ngay sau kick-off (T-28); hạn đối tác nộp đủ 6 level ≤ T-16 để còn thời gian QC và sửa.
- [ ] Mỗi level 1 file audio tổng phần Nghe (đã gồm hướng dẫn, lặp, khoảng nghỉ); thời gian từng phần theo sheet.
- [ ] Nhập điểm tối đa từng câu Viết theo [[2026-10-01-hsk30-chia-diem-phan-viet]].
- [ ] **Gắn tag đơn vị kiến thức ngay khi nhập đề** (ngữ pháp / từ vựng / kỹ năng con), GV duyệt trước T-5. Kỳ trước tag làm sau khi thi bằng AI, QC phải sửa 55/371 ý (HSK 5–6 sai nhiều nhất) → màn Tổng kết bị trễ.
- [ ] **Kiểm tra độ khó H1–H2 với đối tác** trước khi khoá đề (kỳ trước đậu 86–93%).
- [ ] Chốt với đối tác: giải thưởng, chia chi phí, quyền dữ liệu (SĐT chia sẻ hay không — cần consent), link có UTM riêng cho kênh của đối tác.

### 3.3 Build & phát hành
- [ ] App lên store trước T-5; ghi rõ version tối thiểu có Đấu trường.
- [ ] **Kế hoạch cho user bản cũ:** kỳ trước 19% user app active (1.739 người) còn ở bản cũ, không thấy Đấu trường → push "cập nhật để tham gia" từ T-3, cân nhắc soft update prompt.
- [ ] Web deploy prod; landing riêng cho traffic Meta/đối tác.
- [ ] **Database dev và production phải đồng bộ cấu trúc** trước khi test (kỳ trước Viết chạy được trên dev nhưng production không nộp được bài). System xác nhận đồng bộ trước K4.
- [ ] **Backup bài nộp lỗi:** khi nộp bài lỗi, backend lưu lại body request của user, giữ 2 tuần, để khôi phục bài và điểm.
- [ ] Tạo sự kiện qua trang admin (không đẩy thẳng vào DB); thử sửa thông tin sự kiện trên admin trước K7.
- [ ] **Luồng web trên điện thoại / trình duyệt nhúng (FB, Messenger, Zalo, Android Webview):** cho chọn nguồn trước khi bắt đăng nhập, hoặc nút "Mở bằng trình duyệt / Mở app". Đây là điểm rơi lớn nhất của web kỳ trước (bấm tham gia → chọn nguồn mất 42%, nhúng 64%).
- [ ] Web: đồng hồ chạy cả màn tải audio, có nút "Làm bài tiếp" (đã sửa ở nhánh `fix/KB-17137-arena-listening-stuck` — xác nhận đã merge prod).

### 3.4 Điểm chạm & lịch popup
- [ ] Lịch popup cả kỳ: **1 popup/phiên** — Đấu trường, đề dự đoán, sale, ưu đãi người mới không chồng nhau. Kỳ trước 84–86% user mới gặp popup trước bài học đầu tiên; 25–30% lượt bấm popup đề dự đoán lại dẫn sang Đấu trường.
- [ ] Auto-open app: tối đa 2 lần/kỳ, cách ≥12h, không mở cho người hết lượt; web 1 lần/phiên.
- [ ] **Kiểm tra độ phủ popup + nút nổi trên Android** (kỳ trước Android 40% user active thấy nút nổi, iOS 69%).
- [ ] Lên lịch push theo level cho user chưa thi (đặc biệt HSK2–6) để dùng khi giữa kỳ thấp KPI.
- [ ] App: **vòng quay tự mở sau màn kết quả** hoặc nút "Quay ngay" cố định trong màn kết quả (kỳ trước chỉ 30% mở).
- [ ] Màn chuẩn bị nói rõ thời lượng + cấu trúc đề; cân nhắc 2–3 câu mẫu không tốn lượt để giảm "vào xem thử".
- [ ] **Chứng chỉ trên app có điểm** (kỳ trước chỉ web có), thiết kế lại đẹp hơn và có nút chia sẻ trực tiếp từ app.

### 3.5 Vòng quay & offer
- [ ] Đối chiếu bảng giải với **luật sale tháng** cùng Marketing Lead (mức giảm `ARENA60`/`ARENA50`, ngày hiệu lực, ±2 ngày quanh mốc sale, ngày không sale).
- [ ] Vòng premium: gỡ món tỷ lệ 0% khỏi giao diện (`ARENA_HSK_BOOK`, `ARENA_MONEY_200K` — code ép 200K thành "may mắn lần sau"), giảm ô trượt 65%, thay bằng quyền lợi có giá trị với người đã có gói.
- [ ] Xác nhận cấu hình thật trong DB (seed `json/lucky-spin.json` có thể khác DB); hiểu cơ chế rơi về món tỷ lệ cao nhất khi hết quota.
- [ ] Mã giảm giá phải ghi được vào event mua / purchase để đo đơn dùng mã.
- [ ] **Tặng mã chuyển đổi ngay khi user kết thúc bài thi** (màn kết quả), không chỉ qua vòng quay; chốt mức giảm, hạn dùng, đối tượng với Marketing Lead.

### 3.6 Tracking & dữ liệu (chốt trước K3, trước khi Tech build bản test)
- [ ] **Một event dictionary chung app + web**: cùng tên event, cùng định dạng `level` (`HSK3` vs `3`), `section` thống nhất hoa/thường, `submit_type` (`manual` vs `click`), cùng có `round_code` trên mọi event.
- [ ] Bổ sung kỳ trước còn thiếu: app gửi `wheel` trên `arena_spin_result` và giữ `ARENA_CHANCE_1/2`; `is_premium` trên mọi event `arena_*`; web thêm `arena_spin_open`, `arena_voucher_use`, event thoát giữa bài (`pagehide`), `arena_section_complete`; web set `user_id` từ đầu; `arena_exam_submit` có `duration_sec` + `submit_type` ngay từ ngày 1.
- [ ] **Đăng ký GA4 custom definition trước T-7** (kỳ trước đăng ký đúng 12/10 → không có dữ liệu trước đó): `round_code`, `entry_source`, `section`, `submit_type`, `pass`, `placement`, `channel`, `score`, `duration_sec`.
- [ ] **UTM bắt buộc** cho mọi link Meta, KOC, đối tác, email, SMS (kỳ trước `manual_source` trống 100% → không tách được kênh).
- [ ] Danh sách tài khoản/thiết bị test + round test đặt tên chuẩn (`*-DEV-TEST*`) → bộ lọc test trong [[scripts/hsk-arena-dashboard.sql]] cập nhật trước K7. Nhớ: quét từ trước ngày mở, lọc theo thiết bị lẫn userId (chỉ lọc cùng ngày sót ~8%).
- [ ] Chốt **định nghĩa chỉ số** trước kỳ: "vào thi", "hoàn thành thô", "bài nghiêm túc" (≥50% câu, ≥5 giây × số câu, ≥10 giây/câu đã làm), nguồn = `source_select` cuối. Báo cáo luôn có cả thô và nghiêm túc.
- [ ] Dựng **nhóm đối chứng** (active cùng level, cùng nền tảng, không vào sảnh) ngay từ T-1 để đo đơn tăng thêm.
- [ ] Dashboard funnel chạy dry-run trên dữ liệu test ở K7; scheduled task refresh 08:00 + script check nhất quán sẵn sàng.
- [ ] Yêu cầu Tech chuẩn bị export (không PII): `event_turn` (is_premium, lượt), `lucky_spin_prize`, `purchase` của người thi; trang admin xem/xuất SĐT `event_arena_result_contact`.

### 3.7 QA — Product test bản build test (K4, T-13 → T-11; chạy lại sau mỗi lần sửa ở K5)
Ma trận tối thiểu, mỗi ô chạy đủ luồng sảnh → nộp → kết quả → vòng quay:

| Nền tảng | Trường hợp bắt buộc |
|---|---|
| App iOS / Android | Bản mới + bản cũ (không thấy Đấu trường, không crash); Guest → đăng nhập → quay lại đúng sảnh; kill app giữa phần Nghe → resume; bấm Back giữa bài (`back_exit`) → kiểm tra lượt |
| Web desktop Chrome/Edge | Đủ 6 level; hết giờ Nghe để tự chuyển (không bấm Tiếp); nộp tự động khi hết giờ |
| Web iOS Safari + Safari in-app (FB/Messenger) | Reload tab trong phần Nghe; mạng chậm khi tải audio tổng |
| Web Android Chrome + Android Webview (FB/Zalo) | Bấm tham gia khi chưa đăng nhập → popup nguồn có hiện không |
| Đa thiết bị | Cùng tài khoản app + web; chỉ 1 thiết bị active |
| Chấm Viết | Lô test chạy đủ prepare → grade → publish; câu lỗi lên admin; popup "Đã có điểm" |

- [ ] Kiểm tra event trên DebugView cho từng ô (đúng tên, đủ param, đúng `round_code`).
- [ ] **Nộp thử bài có phần Viết trên production** bằng tài khoản test (sự kiện test ẩn với user) — không chỉ test trên dev; kiểm tra bài được lưu, vào lô chấm và lên admin.
- [ ] Bản test cho đối tác: Product tự cài từ Firebase App Distribution / TestFlight và làm hết 1 đề trước khi gửi.
- [ ] Ảnh chụp popup/banner iOS, Android, Web ngày D-1, owner xác nhận trước 20h (luật của Marketing).

### 3.8 Chấm Viết & admin
- [ ] Chạy SQL migration trước khi deploy code chấm lô; bật `SCORING_V3_BATCH_EVENT_IDS` cho event mới.
- [ ] Trang admin chấm Viết sẵn sàng trước lần công bố đầu tiên (T+1 09:00). Product là người chấm và công bố mỗi sáng → xếp lịch trực **mọi ngày từ T+1 đến T+7, kể cả cuối tuần**, có 1 người dự phòng; người trực có tài khoản admin và đã chạy thử một lô test.
- [ ] Ước tính chi phí AI theo số người dự kiến.
- [ ] **Tự động hoá chấm Viết AI + công bố theo lịch** (kỳ trước Product thao tác tay). Nếu chưa kịp cho kỳ tới thì giữ quy trình tay ở mục 4.1 và xếp lịch trực.

### 3.9 Rà soát cuối trước giờ mở thi — go/no-go (T-1)

Đây là buổi rà soát ngắn (~30 phút) ngày trước khi mở thi, gồm PO, Tech Lead, Marketing, người trực admin chấm Viết. Mục đích: đi qua bảng dưới, trả lời **"ngày mai mở thi đúng giờ được không?"**
- **Go:** mọi mục đạt → mở thi theo lịch.
- **No-go:** có mục chưa đạt → chọn một trong hai: dùng phương án dự phòng đã ghi sẵn (vd web chỉ có sảnh + BXH + nút tải app; tắt vòng quay), hoặc dời giờ mở thi. Người quyết là PO, báo Marketing ngay để chỉnh truyền thông.

Khác với bước đối tác xác nhận đề (K5), bước này không chỉ xét đề mà xét mọi thứ ngày mai cần chạy được.

| Hạng mục | Tiêu chí |
|---|---|
| Đề | Đối tác đã ký; đề khoá; tag kiến thức đã duyệt |
| Build | App store đã duyệt; web prod; luồng in-app browser pass |
| Tracking | DebugView pass ma trận; custom definition đã đăng ký; UTM đã gắn |
| Dashboard | Dry-run có số; bộ lọc test cập nhật; nhóm đối chứng đã dựng |
| Offer | Vòng quay đã soát với luật sale; không còn món 0% hiển thị |
| Vận hành | Lịch popup 1/phiên; người trực Tech/admin chấm Viết 3 ngày đầu |
| Màn sau kỳ | Spec Tổng kết + Xem đáp án đã sẵn (không đợi sau kỳ mới làm) |

Không đạt mục nào → ghi phương án dự phòng (vd web chỉ sảnh + BXH + CTA tải app) và người quyết.

---

## 4. TRONG khi triển khai (T → T+6)

### 4.1 Runbook ngày
| Giờ | Việc | Owner |
|---|---|---|
| 07:30 → trước 09:00 | **Chấm Viết AI + công bố điểm trên admin** (chi tiết bên dưới) | **Product** (người trực) |
| 08:00 | Dashboard refresh tự động + script check nhất quán; đọc số hôm qua | Data/PO |
| 09:00 | Kiểm tra trên app/web: user lô hôm qua đã thấy điểm Viết, popup "Đã có điểm", giấy chứng nhận; push 09:00 đã gửi | Product |
| 10:00 | Họp nhanh 15 phút: số theo ngày so ngưỡng KPI, lỗi mới, quyết định kích hoạt | PO + Marketing + Tech |
| Cả ngày | Kênh báo lỗi chung (CS, group đối tác, review store) → triage theo mức blocker/major/minor | PO |
| 20:00 | Kiểm tra popup/banner cho ngày mai (nếu đổi lịch) | Marketing + Product |

**Chấm Viết AI + công bố điểm mỗi sáng (Product, xong trước 09:00, từ T+1 đến T+7):**
*Kỳ HSK30-2610 làm tay toàn bộ. Khi đã tự động hoá (F4), bước 2 và 5 do hệ thống chạy, Product chỉ kiểm tra kết quả và xử lý câu lỗi.*
1. Vào trang admin chấm Viết, lọc lô hôm qua (bài HSK 3–6 nộp 00:00–23:59).
2. Chạy chấm AI cho lô (hoặc kiểm tra lượt chấm tự động đã chạy xong), xem trạng thái từng câu: chưa chấm / đang chấm / đã chấm / lỗi.
3. Câu lỗi hoặc chưa có điểm: bấm chấm lại bằng AI; vẫn lỗi thì chấm tay. Không để lượt nào 0 điểm vì lỗi hệ thống.
4. Soát nhanh điểm bất thường (bài trống mà có điểm cao, bài dài mà 0 điểm, điểm vượt tối đa câu); sửa điểm thì ghi lý do.
5. Bấm công bố lô → kiểm tra số lượt đã công bố = số lượt của lô.
6. Nếu admin hoặc job chấm lỗi → báo Tech ngay; lượt chưa có điểm vẫn hiện "Đang chấm" và được công bố ngay khi chấm xong.
7. User báo không nộp được bài → Tech khôi phục từ backup body request (giữ 2 tuần), đưa vào lô chấm.
8. Ngày cuối (T+7): lô cuối gồm cả bài nộp muộn sau giờ đóng; chỉ chốt BXH chung cuộc khi mọi lượt đã có điểm.

### 4.2 Theo dõi & ngưỡng
- Người vào thi/ngày so ngưỡng KPI (kỳ trước: ≥750 xanh, 600–750 vàng, <600 đỏ).
- Tỷ trọng HSK2–6; Migii/Học Bá theo nguồn chọn; hoàn thành **thô và nghiêm túc**.
- Funnel theo nền tảng/trình duyệt — đặc biệt bước bấm tham gia → chọn nguồn trên web điện thoại.
- `arena_exam_resume` trên web (kỳ trước 14% người thi web) và lượt vào thi không nộp → dấu hiệu kẹt chuyển phần.
- Vòng quay: món trúng thực tế so cấu hình.
- **Data QA hằng ngày:** số lũy kế không được giảm giữa 2 lần chạy (kỳ trước lần chạy 20/10 bị check chặn vì s2–s5 giảm 3–5 người, và ngày 19/10 có 0 người vào thi nhưng 287 người hoàn thành do bài nộp muộn). Lỗi kiểu này → giữ bản cũ, điều tra, không đẩy số.

### 4.3 Quy tắc xử lý trong kỳ
- **T+2 đánh giá giữa kỳ** (mẫu: [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]]). Chưa đạt 50% KPI → kích hoạt theo thứ tự: (a) push/in-app cho user app chưa thi, ưu tiên HSK2–6 và Android; (b) push "cập nhật app" cho user bản cũ; (c) Meta traffic **chỉ khi** đã có UTM và luồng in-app browser đã sửa; (d) nhắc đối tác đẩy group/lớp.
- Không đổi đề, luật điểm, tỷ lệ vòng quay giữa kỳ. Ngoại lệ: giải không trúng được, mã vi phạm luật sale → PO + Marketing Lead quyết trong ngày, ghi vào `decisions/`.
- Sửa lỗi tracking giữa kỳ phải ghi lại mốc giờ có hiệu lực (kỳ trước: web `user_id` từ ~12h 12/10, `duration_sec`/`submit_type` từ ~13h 13/10) để báo cáo cuối kỳ biết đoạn dữ liệu nào thiếu.
- File raw backend có PII (email, tên, SĐT): xử lý ở máy local/private, **không commit, không đưa vào artifact**.

---

## 5. SAU khi triển khai (T+7 → T+16)

| # | Việc | Thời điểm | Owner |
|---|---|---|---|
| 1 | Chấm + công bố lô cuối (gồm bài nộp muộn) + BXH chung cuộc; chỉ chốt khi mọi lượt đã có điểm Viết | T+7 trước 09:00 | Product |
| 2 | Review bài Viết nhóm top; soát gian lận (lượt làm lại quá nhanh, rời tab trên web) trước trao giải | T+7 → T+8 | PO + đối tác |
| 3 | Trao giải, popup thông báo cho người đạt giải | T+8 | Marketing |
| 4 | Tắt scheduled task refresh dashboard; chốt bản dashboard dùng để báo cáo | T+7 | Data |
| 5 | Popup livestream bật/tắt bằng Remote Config đúng giờ live; mỗi user thấy 1 lần | Ngày live | Marketing |
| 6 | **Dashboard Tổng kết (chung + cá nhân) + phát hành lại app** — xem luồng 5.1 | T+7 → T+10 | Product + Tech |
| 7 | Trang kết quả chung cho học viên (số tổng quan, đã lọc bài làm chơi) | T+8 | Data |
| 8 | Bàn giao danh sách SĐT/kết quả theo thỏa thuận (có consent, không qua repo) | Theo hợp đồng | PO + Pháp chế |
| 9 | Chuỗi CRM theo level cho người đã thi: kết quả + điểm yếu → bài học/lộ trình 3.0 → offer (nối vào việc học, không chỉ bán) | T+8 → T+21 | Marketing + Product |
| 10 | Sự kiện **tự ẩn** khi hết thời gian hiển thị theo cấu hình admin (không cần thao tác). Product chỉ kiểm tra: thẻ sự kiện, nút nổi, banner, Tổng kết đã ẩn; deeplink cũ về Home; điểm Viết đã khoá sửa | Ngày hết hiển thị | Product |
| 11 | Đối chiếu purchase-history theo userId (gồm đơn chuyển khoản) cho người thi + người trúng mã; đo đơn tăng thêm so nhóm đối chứng sau 14 ngày | T+14 | Data |
| 12 | Báo cáo kỳ (2 bên) + retro; cập nhật mục 6 của playbook này | T+14 → T+16 | PO |

### 5.1 Dashboard Tổng kết chung + cá nhân

> **Hướng cho các kỳ sau (F5):** dashboard **tự đồng bộ khi có full kết quả**, không phát hành lại app. Màn Tổng kết có sẵn trong bản app phát hành trước kỳ (ẩn bằng Remote Config); backend tự tính snapshot sau khi công bố lô cuối; nội dung + UX writing chốt trước kỳ. Cần đánh giá lại nội dung và phương án dashboard trước kick-off kỳ tới.
>
> Luồng dưới đây là cách kỳ HSK30-2610 đã làm (phải phát hành lại app) — chỉ dùng khi chưa kịp làm phương án tự đồng bộ.

```
T+7  Chốt lô cuối + BXH → xuất raw backend (có PII, chỉ xử lý local)
T+7  Product tổng hợp số: lọc test + bài làm chơi → phần chung (điểm TB, tỷ lệ đậu, câu/dạng hay sai theo cấp)
     + phần cá nhân (từng lượt, điểm từng phần, câu sai, tiến bộ qua các lượt) — theo [[hsk-arena-recap-data-spec]]
T+8  Đẩy snapshot lên backend → Tech build bản app có màn Tổng kết → Product test với dữ liệu thật
     (đủ case: bỏ dở, chờ chấm, điểm tuyệt đối, nhiều lượt/nhiều cấp, HSK2 thang 80/80/40)
T+8  Nộp store (iOS cần thời gian review)
T+10 App lên store → đặt `publish_at` trên Remote Config → popup Home 1 lần, nút "Xem tổng quan" + "Xem đáp án"
```

- **Rủi ro thời gian:** Tổng kết chỉ hiện tới khi sự kiện tự ẩn. App lên store càng trễ thì user càng ít ngày xem. Cách giảm rủi ro: **làm màn Tổng kết ngay trong lúc sự kiện đang diễn ra** (spec + tag kiến thức đã có từ trước kỳ), để sau kỳ chỉ còn đổ số và build; hoặc đưa màn này vào bản app phát hành trước kỳ, ẩn bằng Remote Config, sau kỳ chỉ cần đẩy snapshot mà không cần phát hành lại.
- User bản cũ sẽ không thấy Tổng kết → kèm push "cập nhật app để xem tổng kết".
- Màn Tổng kết chỉ có trong app; lối vào từ web/SMS/push mở app qua deeplink.

---

## 6. Vấn đề phát sinh kỳ HSK30-2610

Trạng thái: ✅ đã xử lý trong kỳ · 🔧 có nhánh sửa, cần xác nhận lên prod · ⏳ còn mở · ❓ chưa xác nhận nguyên nhân.

### 6.1 Luồng tham gia
| # | Vấn đề | Số liệu | Nguyên nhân | Trạng thái | Action kỳ sau (giai đoạn) |
|---|---|---|---|---|---|
| A1 | Web điện thoại/trình duyệt nhúng rơi ở bấm tham gia → chọn nguồn | Mất 1.171 người (42%); điện thoại 43% đi tiếp, nhúng 36%, web Android 31%, Android Webview 4% sảnh → thi | Nghi luồng đăng nhập trong in-app browser | ❓ ⏳ | Sửa luồng + QA in-app (Trước) |
| A2 | App: 58% người xem sảnh không bấm tham gia | 5.474 người; 98% lượt vào sảnh từ popup tự mở | Auto-open "bắt" người không định thi | ⏳ | Màn chuẩn bị rõ thời lượng, câu mẫu (Trước) |
| A3 | App mất ~900 người giữa chọn nguồn và vào thi | 530 ở màn chuẩn bị, 382 ở kiểm tra thiết bị | Chưa rõ: bước kiểm tra loa/bàn phím là rào cản? | ❓ | Xem `audio_ok`/`ime_tested`, rút gọn bước (Trước) |
| A4 | Android: chỉ 40% user active thấy nút nổi (iOS 69%) | ~250 người thi tiềm năng | Chưa rõ điều kiện hiển thị | ❓ | Tech app kiểm tra (Trước) |
| A5 | 19% user app active ở bản cũ không thấy Đấu trường | 1.739 người | Không có nhắc cập nhật | ⏳ | Push cập nhật từ T-3 (Trước) |
| A6 | Nút nổi/banner gần như không đóng góp | Nút nổi hiện cho ~80% nhưng ~5–6% bấm | Popup tự mở chiếm hết | ⏳ | Push theo level giữa kỳ (Trong) |
| A7 | Popup chồng nhau | 84–86% user mới gặp popup trước bài đầu tiên; 25–30% lượt bấm popup đề dự đoán dẫn sang Đấu trường | Không có lịch popup chung | ⏳ | Lịch 1 popup/phiên (Trước) |

### 6.2 Trong bài thi
| # | Vấn đề | Số liệu | Nguyên nhân | Trạng thái | Action |
|---|---|---|---|---|---|
| B1 | Web kẹt chuyển Nghe → Đọc khi để hết giờ | ~23 lượt hết giờ Nghe 14/10: 3 không sang Đọc, 3 sang trễ 9–31 phút (đều iOS Safari/in-app) | Tab bị tải lại → màn "Đang tải bài nghe" chờ preload 3–6 phút, đồng hồ đứng | 🔧 nhánh `fix/KB-17137-arena-listening-stuck` | Xác nhận merge; thêm vào QA (Trước) |
| B2 | Desktop spinner ở màn Nghe lúc 00:00; ~6 lượt desktop sang Đọc rồi im lặng | — | Chưa giải thích; luồng "về 0 gọi server rồi chờ" có thể ở app | ❓ | Tech app + web điều tra |
| B3 | Backend `/event/session/advance` trả 200 no-op khi không advance được | — | Không báo lỗi cho client | ⏳ | Trả lỗi rõ để client xử lý |
| B4 | App: 31% người vào thi chỉ thoát ngang (`back_exit`), trung vị 2 câu | 803 thiết bị; 81% không bao giờ làm đủ | Vào xem thử từ popup | ⏳ | Chốt Q2 (mục 7); báo cáo tách thô/nghiêm túc |
| B5 | App HSK5–6 chỉ 25–33% lượt làm đủ (web 71–77%) | — | Bài 60–80 phút trên điện thoại | ⏳ | Gợi ý làm trên web cho H5–6 ở màn chuẩn bị |
| B6 | Thi lại cùng đề → lượt làm lại rất nhanh, điểm cao vẫn tính BXH | HSK3 289đ/11 phút; HSK1 190–195đ/3–4 phút; 99 (user, cấp) nộp 2 lượt, 23 nộp 3 | PRD giữ "lượt cao nhất" (TBD-25) | ⏳ chờ BTC | Chốt Q1 (Trước) |
| B7 | Web `exam_resume` 14% người thi | — | Có thể reload/mất phiên | ❓ | Theo dõi sau khi B1 lên prod |

### 6.3 Sau kết quả, vòng quay, offer
| # | Vấn đề | Số liệu | Trạng thái | Action |
|---|---|---|---|---|
| C1 | App chỉ 30% người có kết quả mở vòng quay (web 54%) | Mất ~1.650 lượt tiếp cận mã | ⏳ | Tự mở vòng quay sau kết quả (Trước) |
| C2 | `ARENA60` phát ~1.000 thiết bị, xung đột tiềm ẩn luật sale T10; có event mua thấp (app 1,7%, web 0,5%) | — | ⏳ | Soát với Marketing Lead; đối chiếu purchase-history (Sau) |
| C3 | Vòng premium 65% trượt; 2 món 0% có thể vẫn hiển thị | Premium ~1/4 người quay app | ⏳ | Gỡ món 0%, đổi quyền lợi (Trước) |
| C4 | Đề H1–H2 đậu 86–93% → không có "khoảng cách tới điểm đậu" để upsell | — | ⏳ | Đối tác xác nhận độ khó; CTA H1–H2 chuyển "lên level / sang 3.0" |
| C5 | Thẻ livestream ở màn kết quả chỉ ~8% bấm | 181/2.341 (app) | ⏳ | Xem lại vị trí/copy |
| C6 | HSK3+ chỉ có điểm Viết 9h hôm sau | — | ✅ đã có `score-notifications` | Bật push 09:00 |
| C7 | Không giữ chân sau kỳ | Quay lại sau 2 ngày 22–23%; 10–12% học tiếp | ⏳ | CRM theo level nối vào bài học (Sau) |
| C8 | Màn Tổng kết + tag kiến thức làm **sau** khi thi | Spec 13–16/10, tag QC sửa 55/371 ý | ⏳ | Làm spec + tag trước kỳ (Trước) |
| C9 | Người học HSK 2.0 vào gặp đề 3.0; "không hiểu luật chơi" | Phản hồi người dùng | ⏳ | Thể lệ ngắn ở sảnh, nói rõ format 3.0 |

### 6.4 Tracking & dữ liệu
| # | Vấn đề | Trạng thái | Action |
|---|---|---|---|
| D1 | Web thiếu `user_id` tới ~12h 12/10 → dữ liệu sáng 12/10 không nối được | ✅ vá giữa kỳ | Có từ đầu (Trước) |
| D2 | Web `arena_exam_submit` thiếu `duration_sec`/`submit_type` tới ~13h 13/10; web HSK3+ trả điểm 0 khi chờ chấm Viết | ✅ vá giữa kỳ | QA DebugView (Trước) |
| D3 | Lệch tên/định dạng app ↔ web (`level`, `section`, `submit_type`, event vòng quay, `round_code` chỉ có trên vài event web) | ⏳ | Event dictionary chung (Trước) |
| D4 | App không gửi `wheel`, ghi `ARENA_CHANCE` không hậu tố; không có `is_premium` dùng được (chỉ ~6%) → free/premium phải suy luận | ⏳ | Bổ sung param (Trước) |
| D5 | Web thiếu event mở vòng quay, dùng voucher, thoát giữa bài; 4/20 web hoàn thành chỉ có `result_view` không có `exam_submit` | ⏳ | Bổ sung event (Trước) |
| D6 | GA4 custom definition đăng ký đúng 12/10 | ✅ đã đăng ký | Đăng ký trước T-7 cho param mới |
| D7 | Không có UTM trên web → không tách Meta/KOC/Học Bá | ⏳ | UTM bắt buộc (Trước) |
| D8 | Traffic test lẫn vào prod (round TEST, web dev, máy ảo, build nội bộ 2.3.53, userId 503xxx/3261xx) | ✅ có bộ lọc | Danh sách test chuẩn hoá (Trước) |
| D9 | Event mua thiếu đơn chuyển khoản VietQR (~90% doanh thu VN) và không ghi mã giảm giá | ⏳ | Ghi mã vào purchase; đo bằng purchase-history (Sau) |
| D10 | Danh sách SĐT chỉ có trong DB, admin chưa có trang xem/xuất | ⏳ | Trang admin xuất (Trước) |
| D11 | Số lũy kế dashboard giảm giữa 2 lần chạy; ngày cuối 0 người vào thi nhưng 287 hoàn thành | ✅ giữ bản 19/10 | Check nhất quán + quy ước bài nộp muộn (Trong) |
| D12 | Câu Nghe/Đọc chưa có tag kiến thức trong DB (`questions.tag` không dùng) | ⏳ | Tag lúc nhập đề (Trước) |

### 6.5 Vận hành & quy trình
| # | Vấn đề | Action |
|---|---|---|
| E1 | Kick-off 29/09 cho mở thi 12/10 — 4 ngày làm việc tới pre-test | Kick-off ≥ T-30 |
| E2 | PRD và cấu hình thật lệch nhau (số lượt, popup SĐT app vs web) | Rà PRD ↔ admin ↔ thể lệ ở go/no-go |
| E3 | Nhiều TBD còn mở khi đã chạy (thi lại cùng đề, mở đáp án sau livestream, độ khó đề) | DoR: không còn TBD ảnh hưởng luật chơi trước K5 |
| E4 | File raw backend chứa PII | Quy ước xử lý PII (mục 4.3) |

### 6.6 Vấn đề team vận hành ghi nhận

| # | Giai đoạn | Vấn đề | Tác động | Phương án đã chốt / action kỳ sau | Trạng thái |
|---|---|---|---|---|---|
| F1 | Test tiền sự kiện | Cháy timeline; bản test trên app bị lỗi nên đối tác chưa test được | Đối tác không kiểm được đề + luồng làm bài trên app trước khi mở | Phát bản test qua **Firebase App Distribution** (Android) và **TestFlight internal testing** (iOS); Product cài thử trước khi gửi đối tác | ✅ đã chốt |
| F2 | Set up sự kiện | Backend nhờ System đẩy sự kiện thẳng vào DB, không đồng bộ với trang admin → sửa thông tin sự kiện trên admin bị lỗi | Lúc đầu không chỉnh được sự kiện qua admin | Lỗi do cấu trúc mới làm lại, kỳ sau không còn; vẫn kiểm tra tạo/sửa sự kiện trên admin ở bước test nội bộ | ✅ đã xử lý |
| F3 | Phần Viết | Database dev và production khác nhau: test Viết trên dev bình thường, lên production user **không nộp được bài** và hệ thống **không lưu data bài làm** | Mất bài của user, không khôi phục được | System đã đồng bộ database dev ↔ production. Kỳ sau **lưu backup body request khi nộp bài lỗi, giữ 2 tuần** để khôi phục | ✅ đồng bộ DB · ⏳ backup |
| F4 | Chấm Viết | Chấm Viết + công bố chưa tự động, Product phải thao tác tay mỗi sáng | Tốn công, dễ trễ giờ công bố đã báo user | Tự động hoá chấm Viết AI và công bố theo lịch; Product chỉ xử lý câu lỗi | ⏳ |
| F5 | Dashboard Tổng kết | Làm sau kỳ thi nên cấu trúc data, UX writing chưa tối ưu; phải phát hành lại app sau Đấu trường | Trễ, user bản cũ không thấy | Đánh giá lại nội dung + phương án để dashboard **tự đồng bộ khi có full kết quả, không cần phát hành lại app** | ⏳ |
| F6 | Chứng chỉ | Chứng chỉ trên app không có điểm (web có) | Ít giá trị để khoe/chia sẻ | Kỳ sau thêm điểm vào chứng chỉ app, làm đẹp lại để user chia sẻ trực tiếp từ app | ⏳ |
| F7 | Chuyển đổi | Chưa có chuyển đổi trực tiếp từ mã của Đấu trường | Khó ra đơn và khó đo đơn từ Đấu trường | Từ kỳ sau tặng mã chuyển đổi ngay khi user kết thúc bài thi (mức giảm soát với luật sale tháng, ghi mã vào đơn để đo) | ⏳ |

---

## 7. Quyết định cần chốt trước kỳ đợt 2 (23–29/11)

| # | Câu hỏi | Đề xuất của Product | Người quyết | Hạn |
|---|---|---|---|---|
| Q1 | Thi lại cùng đề, lượt nào tính BXH? | Đổi đề cho lượt 2+ **hoặc** BXH chỉ tính lượt đầu mỗi cấp; loại lượt dưới ngưỡng thời gian | PO + Marketing + đối tác | K0 |
| Q2 | `back_exit` < 2 phút có trừ lượt / tính "đã thi"? | Không trừ lượt, không tính vào số người hoàn thành | PO | K0 |
| Q3 | Auto-open giữ 2 lần/kỳ hay giảm? | Giữ 1 lần auto-open + push theo level; đo chất lượng bằng "sảnh → bài nghiêm túc" | PO + Marketing | K0 |
| Q4 | Vòng quay app tự mở sau kết quả? | Có | PO | K0 |
| Q5 | Bảng giải vòng free/premium và mức giảm mã | Mã không sâu hơn luật sale tháng; vòng premium bỏ món 0%, giảm trượt | Marketing Lead + PO | K3 |
| Q6 | Độ khó H1–H2 | Đối tác hiệu chỉnh để tỷ lệ đậu gần thi thật | Đối tác + Content | K2 |
| Q7 | Mở đáp án + nhận xét AI sau livestream? | Mở sau live: Free đúng/sai, Premium thêm giải thích | PO + đối tác | K3 |
| Q8 | Nội dung + phương án dashboard Tổng kết tự đồng bộ (F5) | Có sẵn trong app trước kỳ, backend tự tính snapshot, mở bằng Remote Config | PO + Tech | K0 |
| Q9 | Tự động hoá chấm Viết + công bố có kịp kỳ tới không (F4)? | Kịp thì Product chỉ kiểm tra; không kịp thì giữ quy trình tay + lịch trực | PO + Tech | K0 |
| Q10 | Mã chuyển đổi tặng sau khi thi (F7): mức giảm, hạn dùng, đối tượng | Không sâu hơn luật sale tháng; hạn ngắn (vd 72h) để tạo lý do mua ngay | Marketing Lead + PO | K3 |

---

## 8. Phân vai (RACI rút gọn)

| Việc | R | A | C | I |
|---|---|---|---|---|
| PRD, thể lệ, quy tắc | PO, BA | PO | Marketing, đối tác | Tech |
| Đề, audio, tag kiến thức | Đối tác, Content | PO | GV | Tech |
| Build app/web, job chấm Viết | Tech | Tech Lead | PO | Marketing |
| Chấm Viết AI + công bố điểm mỗi sáng | Product (người trực) | PO | Tech | Marketing |
| Dashboard Tổng kết + phát hành lại app | Product, Tech | PO | Data | Marketing |
| Tracking, dashboard, đối chứng | Data/BA | PO | Tech | Marketing |
| Vòng quay, offer | Marketing | Marketing Lead | PO | BO |
| Runbook trong kỳ | PO | PO | Tech, Marketing | BO |
| Báo cáo + retro | Data, PO | PO | Marketing, đối tác | BO |

---

## 9. Công cụ có sẵn để tái dùng
- Dashboard funnel: [[scripts/hsk-arena-dashboard.sql]] + `scripts/hsk-arena-dashboard-refresh.py` + `scripts/hsk-arena-dashboard-check.py` (đổi `round_code`, khung ngày, danh sách test).
- Trang kết quả học viên: [[scripts/hsk-arena-public-overview.sql]] (quy tắc lọc bài làm chơi).
- Funnel toàn hành trình + vòng quay + free/premium: `scripts/hsk-arena-full-flow.sql`, `-pull.py`, `-analyze.py`.
- Tổng kết từ raw backend: `scripts/hsk-arena-recap-from-raw.py` · spec [[hsk-arena-recap-data-spec]].
- Tag kiến thức: `scripts/hsk-arena-knowledge-units.py` + QC [[2026-10-16-hsk-arena-knowledge-tags-qc]].
- Mẫu báo cáo giữa kỳ: [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]].
