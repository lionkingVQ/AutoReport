# Insights — Thuê bao: gia hạn, huỷ và thanh toán lỗi

> **Cập nhật:** 28/10/2026 | **Nguồn:** App Store Connect báo cáo Subscriber, Subscription và Subscription Event của AA (iOS, 06/04–03/10/2026, `Raw Data/Business Metrics/ASC Sales/`); Play Sales GCS (`Raw Data/Business Metrics/Play Sales/`); thông báo giao dịch của store trong DB admin (25/08–05/10/2026) và GA4, theo các phiên phân tích 02–20/10/2026; số ghi "tính lại 28/10" là đọc lại CSV trong repo | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần biết người mua AA trả lần hai bao nhiêu phần trăm, tắt tự gia hạn lúc nào trong chu kỳ, mất bao nhiêu vì thanh toán lỗi, và gia hạn gói năm đã đo được chưa. Định nghĩa "Tỉ lệ renew": `data-notes/metric-definitions.md`.

---

## Tóm tắt

Phạm vi: iOS là chính vì ASC có dữ liệu cấp người đăng ký từ 06/04/2026; Android chỉ có đơn hàng (Play Sales GCS). Mỗi mục bên dưới ghi số, kỳ, nguồn, độ tin và cỡ mẫu n.

| # | Phát hiện | Số chính | Độ tin | n |
|---|---|---|---|---|
| 1 | Người mua gói tháng lần đầu trả lần hai (iOS) | 43% (khoảng tin cậy 95% 37–49%) | ✅ Verified | 251 |
| 2 | Người mua gói tuần lần đầu trả lần hai (iOS) | 54% (44–64%) | 🟡 Likely | 96 |
| 3 | Gia hạn gói năm | Chưa đo được: 2–3 người gia hạn trong khoảng 17 người đủ 1 năm | 🟡 Likely | khoảng 17 |
| 4 | Người mua mới tắt tự gia hạn trong 24 giờ đầu | khoảng 10% | ✅ Verified | 365 |
| 5 | Người tắt tự gia hạn dùng app ít hơn người chưa tắt; độ gần đây không khác | Phút tô trong 7 ngày trước: 26,6 so với 52,6 | 🟡 Likely | 188 ca, 1.311 đối chứng |
| 6 | Billing Retry 06/04–30/09 | 212 lần vào, 160 phục hồi, 51 mất hẳn | ✅ Verified | 212 |
| 7 | Billing Grace Period tắt, 0 ưu đãi win-back | `Grace Period` = 0 và ba cột Win-back = 0 mọi ngày | ✅ Verified | 181 ngày báo cáo |
| 8 | Tiền Apple trả trong 90 ngày đầu của mỗi người mua mới (US iOS) | Gói tuần $19,8; gói tháng $16,4 | 🟡 Likely | 28; 82 |

---

## 1. Người mua lần đầu trả lần hai

**Loại:** Observation | **Độ tin:** ✅ Verified (gói tháng iOS) · 🟡 Likely (gói tuần iOS, gói tháng Android)

Cứ 100 người mua gói tháng lần đầu trên iOS thì 43 người trả lần thứ hai cho cùng gói (108 trên 251, khoảng tin cậy 95% 37–49%). Gói tuần là 54 trên 100 (52 trên 96, khoảng 44–64%). Đây là tỉ lệ theo lứa người mua lần đầu, không phải đơn gia hạn chia tổng đơn.

| Lứa (tháng trả lần đầu) | Gói tháng iOS: trả lần hai / lứa | Tỉ lệ |
|---|---|---|
| 05/2026 (từ 08/05) | 33 / 70 | 47% |
| 06/2026 | 31 / 78 | 40% |
| 07/2026 | 22 / 52 | 42% |
| 08/2026 (đến 17/08) | 22 / 51 | 43% |
| Gộp | 108 / 251 | 43% |

- **Bằng chứng:** ASC báo cáo Subscriber (`Raw Data/Business Metrics/ASC Sales/subscriber`, 06/04–03/10/2026; mỗi dòng là một lần trả của một `Subscriber ID`). Lứa là `Subscriber ID` có lần trả đầu tiên từ 08/05/2026; bỏ dòng hoàn tiền; lứa đủ chín khi lần trả đầu cách ngày chốt 30/09 ít nhất thời hạn gói cộng 14 ngày (gói tháng: đến 17/08; gói tuần: đến 09/09). Tính lại 28/10/2026 từ CSV cho cùng kết quả với các lần tính ngày 02/10 và 05/10 (chênh tối đa 2 người ở mẫu số). Nếu tính trả lần hai ở bất kỳ gói nào thì gói tháng 113/251 (45%) và gói tuần 55/96 (57%).
- **Yếu tố gây nhiễu đã loại:** người đã gia hạn từ trước khi dữ liệu bắt đầu. Cho lứa bắt đầu 13/04 thay vì 08/05, gói tháng ra 207/408 (51%) và gói tuần 94/154 (61%): phồng vì người đã gia hạn từ trước dữ liệu bị tính là người mới. Dòng hoàn tiền và lứa chưa đủ thời gian đã bỏ.
- **Kiểm chiều ngược:** báo cáo Subscription Event cho 202 trên 390 người đăng ký gói tháng (lượt `Subscribe` đến 02/09) tắt tự gia hạn trong kỳ đầu (52%), cùng chiều với 43% trả lần hai.
- **Hạn chế:** chỉ iOS, vì Play không có dữ liệu cấp người dùng. Gói tuần không còn người mua mới từ cuối 07/2026 nên số này không cập nhật thêm được. iOS 01–04/2026 không có nguồn chính xác: ASC chỉ có từ 06/04/2026 (sổ độ phủ `_pull_coverage.json` ghi các ngày trước đó là `no_data`, Apple trả 404).

**Android (Play Sales GCS)** · **Loại:** Observation | **Độ tin:** 🟡 Likely

Lứa là đơn gốc gói tháng (`SKU ID` = `artasy_sub_monthly`, `Order Number` không có hậu tố `..N`); trả lần hai là có đơn cùng chuỗi mang hậu tố `..0`. Ô theo tháng nhỏ (8–35 đơn) nên chỉ đọc số gộp: 59 trên 127, tức 46% (khoảng tin cậy 95% 38–55%) cho lứa 01/01–17/08/2026.

| Lứa (tháng đơn gốc) | 01/2026 | 02 | 03 | 04 | 05 | 06 | 07 | 08 (đến 17/08) |
|---|---|---|---|---|---|---|---|---|
| Trả lần hai / lứa | 10/17 | 4/8 | 18/35 | 9/19 | 4/11 | 5/13 | 4/8 | 5/16 |
| Tỉ lệ | 59% | 50% | 51% | 47% | 36% | 38% | 50% | 31% |

Số trên tính cả 4 đơn gia hạn đến muộn hơn 45 ngày kể từ đơn gốc (một đơn ở mỗi lứa 01, 04, 06 và 08, có đơn đến 126 ngày sau). Bỏ các đơn đó thì gộp còn 55 trên 127 (43%); lứa 06 là 4/13 (31%), lứa 08 là 4/16 (25%).

**Cách tính khác: theo đơn** · **Loại:** Observation | **Độ tin:** ✅ Verified (iOS)

Tỉ lệ đơn gói tháng được nối tiếp bởi một lần trả gói tháng của cùng người trong 20–45 ngày: iOS 04/2026 62% (102/165) · 05 54% (109/201) · 06 57% (112/195) · 07 55% (98/178) · 08 (đơn đến 16/08) 55% (56/101); gộp 05–08 là 55,6% (375/675). Số này cao hơn 43% vì người đã trả nhiều lần giữ chân tốt hơn người mới. Android (đơn đến 16/08, 240 đơn): 48% nếu nối tiếp trong 20–45 ngày (115/240), 53% nếu tính mọi đơn nối tiếp muộn hơn (128/240). Không dùng số này để trả lời "tỉ lệ renew" theo cách Leader MKT hỏi (xem `data-notes/metric-definitions.md`).

---

## 2. Gia hạn gói năm: chưa đo được

**Loại:** Observation | **Độ tin:** 🟡 Likely (số người đủ hạn, đếm từ DB admin; mã ở `scripts/sql/aa_admindb_subscription_20261018/`, chạy lại 28/10/2026 trên DB: 17 số khớp, 1 số thiếu đầu vào) · không có tỉ lệ nào dùng được

Chưa có tỉ lệ gia hạn gói 1 năm đáng tin. Đến 19/10/2026 chỉ khoảng 17 người mua gói năm thật đã đủ 1 năm: iOS 14 người mua 06–19/10/2025 (gồm 8 người gói dùng thử `trial_yearly` và 2 người gói sale50), Android 3 người, đã bỏ các dòng thử nghiệm tăng tốc (hết hạn sau vài phút). DB còn thiếu ít nhất 1 người iOS mà ASC có (Original Start 29/07/2025), nên mẫu số là 17–18 hoặc hơn. Có 2 đến 3 người gia hạn, tức 11–17%, khoảng tin cậy 95% 3–39%. Nhóm này là người mua giai đoạn ra mắt (gói dùng thử 3 ngày, giá khác), không đại diện cho 838 người mua gói năm hiện tại (859 dòng mua từ 20/10/2025 chưa đến hạn): chỉ khoảng 2% người mua gói năm đã đến hạn.

- **Bằng chứng:** ASC `subscription_event` (06/04–03/10/2026, tính lại 28/10): gói năm có 1 dòng `Renew` (29/06/2026, `Artasy Yearly Subscription Special`, Original Start 26/06/2025, kỳ thứ 2, US iPad), 1 dòng `Renewal from Billing Retry` mơ hồ (15/08/2026, `Artasy Yearly Subscription`, Original Start 29/07/2025, 3 kỳ trả liên tiếp, nhiều khả năng là lịch sử đổi gói chứ không phải năm này nối năm trước) và 0 dòng `Cancel`. Có giả thuyết rằng ASC không báo `Cancel` cho người đăng ký từ trước khi app chuyển sang vendor ARTASY (từ 05/04/2026), chưa kiểm chứng, nên 0 dòng `Cancel` không có nghĩa là không ai huỷ. Play Sales GCS: đúng 1 lần thu gia hạn gói năm (21/06/2026, `artasy_sub_trial_yearly`, US $32,09). Thông báo giao dịch 25/08–05/10: 3 lần `EXPIRED/VOLUNTARY` của gói `yearly_sale50` trên iOS, trong đó hai người mua 09/2025 không gia hạn.
- **Cận trên gián tiếp:** trong 30 ngày đầu, người mua gói năm iOS (25/08–05/10) tắt tự gia hạn: `yearly` 31% (9/29), `yearly_offer` 17% (3/18). Nghĩa là tỉ lệ gia hạn tối đa khoảng 69% và 83% trước các lần tắt muộn hơn; đây không phải tỉ lệ đo được. Độ nhạy theo giả định gia hạn năm 2 nằm ở `Reports/Competitors/all/2026/09/all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md` mục 3.2 (giả định, không phải số đo).
- **Khi nào có mẫu đủ:** từ 02/2027 (người mua 02/2026: iOS 28 + Android 6 = 34; người mua 03/2026: 67 + 17 = 84; phần Android khớp số đơn gói năm của Play Sales GCS: 6 đơn tháng 02 và 17 đơn tháng 03, phần iOS theo DB admin). Người mua `yearly_offer` hưởng intro từ 31/07/2026 nên gia hạn năm hai của họ chỉ quan sát được từ 08/2027.
- **Hệ quả hành động:** không trích tỉ lệ gia hạn gói năm khi thiếu n; ghi rõ "chưa đo được".

---

## 3. Tắt tự gia hạn lúc nào trong chu kỳ

**Loại:** Observation | **Độ tin:** ✅ Verified (cụm tắt ngay lúc mua ở gói tháng: hai nguồn độc lập khớp nhau, 11,5% ngày trả trong nguồn 1 và 10,3% trong 24 giờ ở nguồn 2) · 🟡 Likely (tỉ trọng theo vị trí trong chu kỳ)

Khoảng 10% người mua mới tắt tự gia hạn trong 24 giờ đầu kể từ lần mua đầu; phần còn lại phân tán suốt chu kỳ, và hơn một nửa số lần huỷ xảy ra ở kỳ trả phí đầu tiên.

**Nguồn 1: ASC Subscription Event, dòng `Cancel` (06/04–03/10/2026).** 504 dòng (505 lượt theo cột `Quantity`), gồm 3 dòng `Billing issue`. Huỷ chủ động n = 499 lượt (bỏ 3 dòng có `Days Before Canceling` âm).

- 53% ở kỳ trả phí đầu tiên (263 trên 498 dòng). Theo vị trí trong chu kỳ: khoảng 31% trong 0–1 ngày kể từ một lần trả, 61% giữa chu kỳ, 9% trong 2 ngày cuối (tính lại 28/10: 30,5% · 60,9% · 8,6%).
- Gói tuần (n = 155): kỳ đầu 61 lượt, trong đó 69% trong 0–1 ngày (35 lượt ngay ngày trả). Gói tháng (n = 344): kỳ đầu 202 lượt, 28% trong 0–1 ngày.
- Trên 100 người mới trả: gói tuần (152 lượt `Subscribe` 04–07/2026) có 40 người huỷ trong tuần đầu, 23 người ngay ngày trả; gói tháng (390 lượt `Subscribe` đến 02/09) có 52 người huỷ trong tháng đầu, 11,5 người ngay ngày trả.

**Nguồn 2: thông báo giao dịch của store trong DB admin (25/08–05/10/2026).** iOS có 199 sự kiện `AUTO_RENEW_DISABLED` (gói tháng 112, gói năm 43, `yearly_offer` 34, gói tuần 10; gói tuần không còn bán trong kỳ này) và chỉ 2 sự kiện `AUTO_RENEW_ENABLED`. Thời điểm tắt tính từ lần trả gần nhất (tính lại 28/10): dưới 1 giờ 14% · 1–24 giờ 9% · ngày 2–3 11% · giữa chu kỳ 60% · 48 giờ cuối 6%.

- Nhóm người mua lần đầu iOS 25/08–05/10 (365 người) tắt trong 1 giờ: 6,6%; trong 24 giờ: 9,9%; trong 7 ngày: 15,6%. Theo gói, 24 giờ đầu: gói tháng 10,3% (15/145), `yearly` 11,8% (4/34), `yearly_offer` 9,1% (17/186).
- Trong 301 người mua đến 28/09 (đủ 7 ngày quan sát), 7 ngày đầu: gói tháng 18,5% (22/119), `yearly` 18,2% (6/33), `yearly_offer` 14,1% (21/149).

**Yếu tố gây nhiễu và hạn chế:** dòng `Cancel` chỉ hiện ở `Event Date`, là ngày kỳ trả phí kết thúc, nên lần tắt của kỳ chưa kết thúc đến 03/10 chưa có trong nguồn 1. Một lần tắt rồi bật lại trước khi hết hạn không bao giờ xuất hiện. Nguồn 1 không có dòng `Cancel` nào của gói năm. Thông báo ngày 22/09 chỉ có 14 dòng và 0 lần tắt (trung vị 28 dòng mỗi ngày), có thể mất thông báo. DB admin dừng ở 05/10/2026 17:50 UTC (kiểm 13/10 và 20/10), nên không có người mua từ mốc đó trở đi.

---

## 4. Dùng app trước khi huỷ, và khác biệt giữa người huỷ và người không huỷ

**Loại:** Observation | **Độ tin:** 🟡 Likely (khác biệt về khối lượng dùng) · ⚠️ Assumption (mọi giải thích nguyên nhân)

Kết luận ngày 20/10/2026, cho yêu cầu của Leader MKT - LuongTD kiểm tra hành vi trong app của người huỷ trên iOS: người tắt tự gia hạn dùng app ít hơn người chưa tắt ở cùng gói, cùng thời điểm trong chu kỳ, nhưng không xa lần dùng cuối hơn. **Chưa có đối chứng cho câu "huỷ là dư âm muộn của việc bỏ app".** Câu đó (ghi chú 19/10) chỉ mô tả người huỷ mà không so với người chưa huỷ; trong nhóm đối chứng khoảng một nửa cũng không có hoạt động trong một cửa sổ 7 ngày bất kỳ. Khác biệt nằm ở khối lượng dùng, không phải ở việc vắng mặt hoàn toàn.

- **Mẫu và phương pháp:** 188 lần tắt tự gia hạn dùng được (194 lần, 6 bị loại) so với 1.311 đối chứng cùng gói, cùng lần trả đầu hoặc sau, cùng thời gian đã trôi qua trong chu kỳ (người chưa tắt tại thời điểm đó); 385 người mua mới có liên kết người dùng. Hành vi lấy từ GA4 (`user_id` khớp `user.id` của DB: 108/108 giao dịch khớp trong ±180 giây) và các bảng hành vi của DB admin cho 1.158 người trong mẫu. GA4 liên tục chỉ từ 21/08 đến 19/10/2026, cộng các mảnh 14/05–12/06, 17–26/06, 01–12/07. Mã dựng và kiểm nằm ở `scripts/sql/aa_cancel_behavior_20261020/` (README có bảng số trong KB và file sinh ra). Chạy lại 28/10/2026 bằng `core_checks.py` trên gói dữ liệu của phiên: 385 người mua, 188 ca, 1.311 đối chứng, các tỉ lệ tắt ở mục 3 và các số của mục này khớp (58 số), trừ số giờ từ sự kiện cuối ở dòng "Độ gần đây" (chưa dựng lại đúng số; sổ test của mô-đun cho 249 so với 235 giờ, p = 0,35) và đoạn "Mô tả theo ghi chú 19/10". Gói dữ liệu (có ID người dùng) không theo git; GA4 của AA xoá bảng sau 60 ngày nên phần GA4 chỉ kéo lại được trong 60 ngày.
- **Khối lượng:** phút tô trong 7 ngày trước khi tắt là 26,6 so với 52,6; số phiên tô 5,2 so với 9,2; hồi quy logit có điều kiện cho OR mỗi 1 độ lệch chuẩn 0,58 (khoảng tin cậy 95% 0,44–0,77). Kết quả lặp lại ở hai nửa thời gian, ở gói tháng và gói năm, ở kỳ đầu, khi bỏ 5% người dùng nhiều nhất và khi bỏ các lần tắt dưới 24 giờ. Riêng các kỳ sau kỳ đầu (n = 35) OR 0,79 (0,52–1,20), thiếu lực kiểm. Chênh nằm ở tuần cuối trước lần tắt (ngày 8–14: OR đã chỉnh 0,89, 0,69–1,15).
- **Độ gần đây không khác:** số giờ từ sự kiện cuối đến lần tắt là 173 so với 164 giờ (p = 0,33). Không tô lần nào trong 14 ngày: 45% so với 41% (OR Mantel–Haenszel 1,62, 1,02–2,58).
- **Không khác (đã chỉnh theo khối lượng):** tỉ lệ tranh premium, tỉ lệ hoàn thành tranh, số chủ đề, độ mới, tỉ lệ tô lại (OR mỗi độ lệch chuẩn 0,91–1,06); crash 1% so với 1%; vào màn Cài đặt 15% so với 15%; cập nhật bản app; xem paywall hoặc intro offer 32% so với 24% (chưa đủ để kết luận).
- **Ngay lượt mua:** trong 40 lần tắt trong 24 giờ đầu, 80% có sự kiện app trong 60 phút trước đó, so với 19,5% ở đối chứng khớp (OR 42); trung vị khoảng 1 phút sau sự kiện cuối (app thu xuống nền). Nghĩa là lần tắt xảy ra trong cùng phiên dùng với lần mua. Lần tắt giữa chu kỳ và ở kỳ sau xảy ra khi không mở app (0–7% có sự kiện trong 1 giờ trước). Lần tắt gói năm trải trên nhiều tháng (14/43 trong 30–90 ngày, 14/43 từ 90 ngày trở đi).
- **Mô tả theo ghi chú 19/10, không có đối chứng:** từ bảng lượt tô của DB admin, nhóm tắt trong 24 giờ kể từ lúc mua có 68–71% đã bắt đầu một tranh trong 24 giờ trước đó. Nhóm tắt giữa chu kỳ: 90% không có tranh nào trong 24 giờ trước, 65% không có tranh nào trong 7 ngày, khoảng cách trung vị từ tranh cuối là 280 giờ (khoảng 12 ngày). Nhóm tắt trong 48 giờ cuối trước kỳ trả: 92% không có tranh trong 7 ngày, trung vị 641 giờ (khoảng 27 ngày). 20% số lần tắt chưa từng có tranh bắt đầu trong bảng, có thể vì bảng không ghi chế độ tô tự do. Mã: `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_autorenew_off_usage.sql` và `.py` (chạy lại 28/10/2026 trên DB: 18 số khớp).
- **Giả thuyết, chưa hiệu chỉnh nhiều phép thử (⚠️ Assumption):** trong 19 lần tắt từ 24 giờ trở đi ở 282 người mua, người mua qua cổng `app_bar` có 9/46 (19,6%) tắt so với 4,2% ở nhóm còn lại (OR Mantel–Haenszel 5,0; 1,9–13,0); người mua cách lúc cài từ 24 giờ trở lên tắt 12,2% so với 4,2% (OR 3,2; 1,2–8,3). Không dùng để dẫn tới hành động.
- **Hạn chế:** phép ghép kỳ từ thông báo store làm phồng tỉ lệ huỷ ở kỳ đầu khi kỳ chỉ thấy qua sự kiện thoát, nên tỉ lệ huỷ ở kỳ đầu chỉ lấy từ nhóm người mua (mục 3), không lấy từ bảng kỳ. Chưa chạy xong: kiểm độc lập bởi nhóm phân tích khác, mô-đun lịch và ASC, mô hình dự báo, tiếng nói người dùng.

---

## 5. Lý do huỷ

**Loại:** Observation | **Độ tin:** ✅ Verified (Apple không cung cấp lý do; GA4 không có sự kiện huỷ) · 🟡 Likely (khảo sát Android, n nhỏ)

Apple không cho lý do huỷ: cột `Cancellation Reason` của dòng `Cancel` chỉ có `Canceled` (502 lượt) và `Billing issue` (3 lượt). Mọi nguyên nhân gán cho người huỷ trên iOS chỉ là giả thuyết.

- **Android:** thông báo giao dịch của Google Play có khảo sát khi huỷ (`cancelSurveyResult.cancelSurveyReason`: 0 khác, 1 không dùng đủ, 2 kỹ thuật, 3 giá, 4 có app tốt hơn). Có 25 lần người dùng tự huỷ, 18 người trả lời (cộng 7 lần huỷ do hệ thống hoặc thanh toán): không dùng đủ 7, giá 7, kỹ thuật 2, khác 2, app tốt hơn 0. Các lần huỷ vì giá dồn quanh lần thu phí gia hạn (3/7 trong ±1 ngày quanh lần thu, 1 lần nữa 4 ngày sau hết hạn); "không dùng đủ" trải khắp chu kỳ; 2 lần kỹ thuật đều ở gói tháng. Android có 46 giao dịch mua trong kỳ này. Mã: `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_cancel_survey.sql` (chạy lại 28/10/2026 trên DB: 12 số khớp; quy tắc "trong ±1 ngày quanh lần thu" là bản dựng lại vì mã gốc đọc bằng mắt từ bảng in ra).
- **GA4 không ghi sự kiện huỷ hay gia hạn:** `subscription_cancelled`, `subscription_renewed`, `subscription_expired`, `subscription_failed` và màn khảo sát huỷ `payment_cancel_scr_view` có khai trong sheet tracking nhưng ở trạng thái "chưa thấy từ 14/05/2026", 0 lượt trong 09/2026 (`product-info/event-tracking/AA_event_catalog_spec-vs-ga4_20261002.csv`).
- **Tiếng nói người dùng:** 0 trên 288 đánh giá cửa hàng nhắc tới việc huỷ (ghi chú 19/10; mã dựng lại ở `scripts/sql/aa_admindb_subscription_20261018/aa_reviews_cancel_mentions.py` với bộ lọc từ khoá hẹp, 7 số khớp); bảng phản hồi trong app có 259 dòng, 4–5 sao, không có lý do huỷ (ghi chú 20/10; đó là phản hồi của user trong panel nghiên cứu huỷ, bảng `user_feedbacks`, mã `pull_db_user_tables.py` trong `scripts/sql/aa_cancel_behavior_20261020/`).

---

## 6. Thanh toán lỗi (Billing Retry) và Grace Period

**Loại:** Observation | **Độ tin:** ✅ Verified (số ASC) · 🟡 Likely (cấu hình Grace Period theo đọc trực tiếp 07/10, chưa kiểm lại)

Từ 06/04 đến 30/09/2026, ASC ghi 212 lần vào Billing Retry (`Billing Retry from Paid Subscription` 211 và `Billing Retry from Introductory Offer` 1), 160 lần gia hạn thành công từ Billing Retry (`Renewal from Billing Retry`) và 51 lần mất hẳn (`Canceled from Billing Retry`), thêm 10 lần đổi gói trong lúc thử lại. Đến 03/10 (hết dữ liệu): 216 · 162 · 52. Đây là đếm sự kiện trong cửa sổ chứ không phải một lứa: một phần sự kiện giải quyết các lần vào retry trước 06/04. Ghi chú 02/10 ghi 157 lần phục hồi ở cùng cửa sổ; số tính lại 28/10 là 160. Báo cáo `voice-of-customer-reviews` (mục VA62) đếm cùng nguồn đến 27/09: 211 lần vào, 155 cứu, 49 huỷ sau thử lại.

- **Tỉ trọng:** trong 06/04–03/10, tổng lần mất người đăng ký là 557 (505 lượt `Cancel` và 52 lượt `Canceled from Billing Retry`); 91% là huỷ chủ động.
- **Grace Period:** cột `Grace Period` của báo cáo Subscription bằng 0 ở mọi ngày 06/04–03/10/2026 (181 ngày báo cáo, tính lại 28/10), trong khi cột `Billing Retry` cộng 5.222 người-ngày, riêng tháng 09/2026 là 1.000. Đọc cấu hình trực tiếp ngày 07/10/2026: Billing Grace Period trên iOS `optIn = false` (tắt). Gói Android đã có grace 1–14 ngày và account hold mặc định (cùng lần đọc 07/10).

---

## 7. Ưu đãi quay lại (win-back) và tái kích hoạt

**Loại:** Observation | **Độ tin:** ✅ Verified (cột Win-back = 0, số lần tái kích hoạt) · 🟡 Likely (cấu hình theo đọc 07/10)

Không có ưu đãi win-back nào đang chạy: ba cột `Free Trial Win-back Offers`, `Pay Up Front Win-back Offers`, `Pay As You Go Win-back Offers` của báo cáo Subscription bằng 0 ở mọi ngày 06/04–03/10/2026 (tính lại 28/10). Đọc cấu hình trực tiếp 07/10/2026: 0 ưu đãi win-back trên mọi gói. Ba cột ưu đãi quảng bá (promotional) cũng bằng 0, nên không có người đăng ký nào đang hưởng loại ưu đãi này.

Từ 06/04 đến 03/10/2026 có 62 lần người đã huỷ tự quay lại trả tiền (sự kiện `Reactivate` 43, `Reactivate with Crossgrade` 14, `Reactivate with Downgrade to Introductory Offer` 3, `Reactivate with Upgrade` 1, `Reactivate with Downgrade` 1), so với 557 lần mất người đăng ký trong cùng cửa sổ. Trong 44 lần có `Days Canceled`, 30 lần (68%, khoảng tin cậy 95% 53–80%) quay lại trong 30 ngày.

---

## 8. Tiền thu trong 90 ngày đầu của mỗi người mua mới (US iOS)

**Loại:** Observation | **Độ tin:** 🟡 Likely

Tiền Apple trả (`Developer Proceeds`, đã trừ phần chia của Apple, chưa trừ hoàn tiền) cộng dồn của mỗi người có lần trả đầu từ 08/05/2026 ở US, đủ số ngày quan sát tính đến ngày chốt 30/09/2026. Tính lại 28/10 từ `ASC Sales/subscriber`. Trong kỳ này tiền Apple trả bằng 0,70 giá khách trả; từ 09/10/2026 là 0,85 (xem `product/global.md`), nên số cho kỳ từ 09/10 cao hơn khoảng 21% trên cùng giá.

| Gói (US iOS) | 30 ngày | 60 ngày | 90 ngày | 120 ngày |
|---|---|---|---|---|
| Tuần `artasy_sub_weekly` | $13,0 (n = 55) | $17,2 (n = 55) | $19,8 (n = 28; 4,46 lần trả) | $18,8 (n = 11) |
| Tháng `artasy_sub_monthly` | $9,8 (n = 169) | $13,3 (n = 113) | $16,4 (n = 82; 1,84 lần trả) | $17,9 (n = 44) |

- **Gói năm chỉ có lần trả đầu:** `artasy_sub_yearly` $28,00 (188 trên 195 người mua đầu ở mức này); `artasy_sub_yearly_offer` với intro $27,99 là $19,60 (111 trên 115 người); 4 người ở $25,90 từ lúc intro đổi sang $36,99 ngày 30/09 (xem `actions/us/pricing.md`).
- **Hạn chế:** cột 120 ngày chỉ gồm lứa cũ và n nhỏ nên không đọc như giá trị giảm so với 90 ngày. Gói tuần chỉ có 28 người ở mốc 90 ngày vì lứa phải có lần trả đầu từ 08/05 đến 02/07 (đủ 90 ngày quan sát đến 30/09). Chưa trừ hoàn tiền. Lứa bắt đầu 13/04 cho gói tuần n = 65, $19,8, 4,95 lần trả; lứa này lẫn người đã gia hạn từ trước dữ liệu (xem mục 1).

---

## 9. Cách đọc và bẫy dữ liệu

**Loại:** Observation | **Độ tin:** ✅ Verified (trừ các mục ghi rõ "theo ghi chú")

- **ASC `subscription_event`, dòng `Cancel`:** `Event Date` là ngày kỳ trả phí kết thúc, không phải ngày người dùng bấm tắt. `Days Before Canceling` đếm từ `Original Start Date` đến lần tắt (0 là cùng ngày trả phí), nên với kỳ thứ hai trở đi phải trừ các kỳ trước mới ra vị trí trong chu kỳ. `Cancellation Reason` chỉ có `Canceled` và `Billing issue`.
- **ASC `subscriber`:** mỗi dòng là một lần trả của một `Subscriber ID`; dòng `Refund` = `Yes` là hoàn tiền. Dữ liệu chỉ từ 06/04/2026 nên lứa phải bắt đầu cách ngày đầu ít nhất một tháng (xem mục 1).
- **ASC `subscription`:** số người đăng ký theo trạng thái từng ngày; `Billing Retry`, `Grace Period` là người-ngày. Người đang hưởng intro offer hiện ở cột `Active Pay Up Front Introductory Offer Subscriptions` (199 người ngày 03/10/2026, trong đó 196 ở `artasy_sub_yearly_offer`), không hiện ở cột `Active Pay As You Go Introductory Offer Subscriptions`.
- **Play Sales GCS:** `Order Number` có hậu tố `..N` là đơn gia hạn; đơn không hậu tố là đơn gốc; khoảng cách giữa hai đơn liền nhau có trung vị 31 ngày (gói tháng) và 7 ngày (gói tuần). 8 trên 319 chuỗi không có đơn gốc trong dữ liệu (đơn gốc nằm trước ngày đầu của dữ liệu).
- **DB admin `purchase` ghi gia hạn iOS không đủ** (gia hạn chỉ đồng bộ khi người dùng mở app): cùng lứa đọc khoảng 25% so với 43% của ASC (tỉ số 0,5–0,67); theo lứa tháng, DB iOS 01/2026 26% · 02 32% · 03 34% · 04 25% (n = 58/41/118/102). Chỉ dùng DB làm cận dưới. Mã: `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_sub_rows.sql` và `aa_admindb_ios_monthly_cohort_renewal.py` (chạy lại 28/10/2026 trên DB: 10 số khớp). Truy cập DB: `data-notes/admin-db.md`.
- **Power BI `renew_artasy` (model 453286) thiếu gia hạn:** khoảng 2.400 dòng từ 04/2025 đến 22/08/2026 (tháng 06/2026 chỉ 34 dòng so với khoảng 530 đơn), cho 9–36%, thấp xa số của App Store: không dùng làm nguồn tỉ lệ. Các measure trong `measure_renew` trả một hằng số (27.944) ở mọi chiều đã thử. Theo ghi chú phiên 02/10, chưa kiểm lại.
- **Thuê bao thử nghiệm:** thông báo Android `yearly_offer` "renewed" mỗi 30 phút ngày 28/08 là thuê bao tăng tốc của tài khoản kiểm thử giấy phép: loại khỏi mọi phép đếm. Câu truy vấn: `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_license_test_webhooks.sql` (chạy 28/10/2026 trên DB: 8 thông báo cách nhau 30 phút ngày 28/08/2026).
- **Khả năng dựng lại số:** mã dựng số nằm trong repo, mỗi thư mục có README ghi số nào do file nào sinh ra. Số ASC và Play ở mục 1, 3 (nguồn 1), 5 (cột `Cancellation Reason`), 6, 7, 8 và 9 (chuỗi đơn Play): `scripts/sql/aa_subscription_asc_play_20261028/` (đọc CSV trong repo theo các quy tắc lứa ghi ở từng mục, tự kiểm 208 chỉ số; mã dựng lại ngày 28/10/2026 từ các đoạn tính một lần). Thông báo giao dịch của store và hành vi trong app (mục 3 nguồn 2, mục 4): `scripts/sql/aa_cancel_behavior_20261020/`. DB admin (mục 2, mục 4 phần mô tả theo ghi chú 19/10, mục 5, mục 9): `scripts/sql/aa_admindb_subscription_20261018/`; các số lấy từ DB đã chạy lại 28/10/2026 trên DB thật cho cùng kết quả. Chưa dựng lại được: Power BI `renew_artasy` và `Renewal Rate` (mục 9, mẫu hình bị bác), số giờ từ sự kiện cuối đến lần tắt (mục 4), các lần đọc cấu hình cửa hàng ngày 07/10 (mục 6, 7). GA4 của AA xoá bảng sau 60 ngày nên phần GA4 của mục 4 chỉ chạy lại được từ gói dữ liệu đã dựng ở máy dựng (không theo git).

---

## Mẫu hình đã bị bác bỏ

**Loại:** Observation | **Độ tin:** ✅ Verified

- **"Huỷ là dư âm muộn của việc bỏ app" (ghi chú 19/10):** bác ngày 20/10/2026, chưa có đối chứng. So với người chưa huỷ, khác biệt là khối lượng dùng thấp hơn, không phải thời gian vắng mặt dài hơn (mục 4).
- **"Tỉ lệ renew là đơn gia hạn chia tổng đơn":** bác ngày 05/10/2026. Measure `Renewal Rate` của Power BI theo cách tính đó chạy từ 13% đến 70% trong 01–09/2026 vì số người tích luỹ lớn dần, không phải vì giữ chân tốt lên (theo ghi chú phiên 05/10, chưa kiểm lại; định nghĩa ở `data-notes/metric-definitions.md`).
- **Tỉ lệ trả lần hai của lứa bắt đầu 13/04 (gói tháng 51%, gói tuần 61%):** phồng vì lẫn người đã gia hạn từ trước dữ liệu; số dùng được là 43% và 54% (mục 1).
- **"`yearly_offer` không có introductory offer, gia hạn cùng giá −30%, không có bậc giá năm hai":** sai. Báo cáo `all_research_inapp_20260922_yearly-intro-offer-effect_2026-09.md` ghi vậy vì đọc catalog bằng công cụ không trả intro offer; báo cáo Subscription của Apple có 199 người đang hưởng intro offer ngày 03/10/2026 (mục 9). Chi tiết: `actions/all/pricing.md` và `product/packages-pricing.md`.
