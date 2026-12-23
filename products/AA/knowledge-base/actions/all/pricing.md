# Hành động — Giá gói, mọi thị trường

> **Cập nhật:** 28/10/2026 | **Nguồn:** thao tác trực tiếp trên App Store Connect (nhà Apple apple-4) và Google Play Console (app `com.eup.artasy`), có đọc lại sau khi ghi (trừ chỗ ghi rõ là chưa); nhật ký chi tiết ở `Finalized/pricing/_logs/`; quyết định gói tuần 29/09/2026 theo lịch sử git (commit `0f69438c`) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Sổ các thay đổi giá gói áp cho nhiều thị trường cùng lúc, kèm quyết định bật hoặc ẩn gói tuần. Đọc trước khi giải thích giá intro offer của gói `artasy_sub_yearly_offer` ở bất kỳ nước nào. Riêng US còn có sổ riêng ở `actions/us/pricing.md`.

---

## Intro offer gói 1Y ưu đãi sai logic ở 17 nước iOS trước ngày 21/10/2026

**Loại:** Observation | **Độ tin:** ✅ Verified

Trước khi sửa, ở 17 trong 175 nước iOS, giá intro offer (năm đầu) của gói `artasy_sub_yearly_offer` cao hơn chính giá 1 năm của gói đó, tức năm đầu đắt hơn năm gia hạn. 14 trong 17 nước còn cao hơn cả giá gói 1Y thường (`artasy_sub_yearly`). Ví dụ VN: intro 209.000đ so với giá 1Y gói Offer 165.000đ.

| Nước | Intro trước | Giá 1Y gói Offer | Giá gói 1Y thường |
|---|---|---|---|
| VN | 209.000đ | 165.000đ | 390.000đ |
| ID | 489.000 | 162.000 | 270.000 |
| ES | 40,49 € | 21,99 € | 21,99 € |
| FR | 41,99 € | 34,99 € | 34,99 € |
| BR | 199,9 | 76,9 | 76,9 |
| TH | 999 | 839 | 839 |

- **Bằng chứng:** đọc trực tiếp qua API Apple ngày 21/10/2026: 175 nước có intro offer (kiểu trả theo năm, 1 năm, 1 kỳ), 170 nước bắt đầu từ 02/07/2026, GB và 3 nước khác từ 22/09, US từ 07/10. So từng nước giữa giá intro, giá 1Y gói Offer và giá gói 1Y thường: 17 nước intro cao hơn giá 1Y gói Offer, 157 nước thấp hơn, 1 nước bằng.
- **Nguyên nhân đã xác định (VN):** ngày 24/09/2026 giá gói Offer ở VN hạ từ 390.000đ xuống 165.000đ (`Finalized/pricing/_logs/vn_price_change_20260923.json`), còn intro iOS là giá tuyệt đối đặt từ 02/07 nên không đổi theo. Android không bị vì offer Android giảm theo phần trăm.
- **Chưa xác định:** nguyên nhân ở 16 nước còn lại. Lịch sử giá gói Offer ở các nước này chỉ có một bản ghi giá gốc, nghĩa là giá gốc không đổi sau 02/07 mà intro vẫn đặt cao hơn. Riêng ID, nhật ký đổi giá chỉ có VN nên chưa có tài liệu giải thích vì sao giá gói Offer ở ID thấp hơn gói 1Y thường.
- **Hệ quả hành động:** đã sửa trong mục dưới.

---

## Đặt intro offer bằng 50% giá 1Y của gói Offer ở mọi nước (iOS và Android)

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 21/10/2026, theo chỉ đạo của Leader MKT - LuongTD, đưa giá intro offer của gói `artasy_sub_yearly_offer` (mã subscription 6786588966) về bằng 50% giá 1 năm của chính gói đó ở từng nước, trên cả hai store. US là mốc tham chiếu vì đã đặt theo quy tắc này từ 07/10 ($27,99 trên giá gốc $55,99).

| Hạng mục | Trước | Sau |
|---|---|---|
| iOS, số nước đổi | — | 171 nước |
| iOS, số nước giữ nguyên | — | 2 nước (US và SG, đã đúng 50%) |
| iOS, số nước chưa đổi | — | 2 nước (NG, TZ, xem mục theo dõi) |
| iOS, tỉ lệ intro trên giá 1Y gói Offer (173 nước, không tính NG và TZ) | trung vị 70%, từ 50% đến 302% tuỳ nước | 49,2% đến 50,5% |
| Android (offer `welcome-offer-30`) | 169 vùng giảm 30%, 4 vùng giảm 50%, US giảm 30,194% | cả 174 vùng và nhóm vùng còn lại giảm 50% |

Ví dụ iOS sau khi sửa: VN 209.000đ xuống 82.000đ; ID 489.000 xuống 81.000; DE 34,99 € xuống 17,49 €; FR 41,99 € xuống 17,49 €; ES 40,49 € xuống 10,99 €; GB 15,99 xuống 14,99; JP 4.500 xuống 3.280; TH 999 xuống 419.

- **Bằng chứng:** iOS: xoá intro offer cũ rồi tạo lại cùng cấu hình (1 năm, trả theo năm, 1 kỳ) với mốc giá Apple gần nhất so với 50%; Apple trả thành công cho 171 nước; đọc lại toàn bộ 175 nước thấy mỗi nước đúng 1 intro offer, 173 nước trong khoảng 49,2% đến 50,5%, không nước nào còn intro cao hơn giá 1Y gói Offer ngoài NG và TZ. Android: sửa mức giảm của pha 1 năm trong offer `welcome-offer-30`, Google trả thành công; đọc lại thấy 174 vùng đều 0,5, offer vẫn đang bật, 1 năm 1 kỳ, không vùng nào bị tắt với người đăng ký mới.
- **Giới hạn:** mốc giá Apple rời rạc nên iOS lệch tối đa khoảng 0,9 điểm phần trăm so với 50% đúng (ví dụ JP 50,5%, CZ 49,2%). Android tính phần trăm trên giá gốc nên giá hiển thị phụ thuộc làm tròn của Google.
- **Mã offer Android:** vẫn là `welcome-offer-30` vì Google Play không cho đổi mã. Mức giảm thật là 50%; muốn mã khớp phải tạo offer mới và tắt offer cũ.
- **Người đã đăng ký:** người đã hưởng offer cũ giữ nguyên điều khoản; mức mới chỉ áp cho người đăng ký mới.
- **Cách ghi:** MCP App Store Connect và Play không có lệnh sửa intro offer nên ghi trực tiếp qua API Apple và API Google Play bằng script một lần.
- **Hệ quả hành động:** hoàn tác iOS bằng cách xoá intro offer mới và tạo lại theo mã mốc giá cũ ghi trong `ios_intro_offer_fix_20261021.json`; hoàn tác Android bằng cách đặt lại mức giảm theo `android_intro_offer_fix_20261021.json`. Từ nay đổi giá niêm yết gói Offer ở nước nào phải đổi intro iOS của nước đó cùng lúc, vì intro iOS là giá tuyệt đối không tự đổi theo.

---

## Còn tồn đọng sau ngày 21/10/2026: NG, TZ và lệch giá giữa hai store

**Loại:** Observation | **Độ tin:** ✅ Verified

- **NG và TZ iOS chưa đổi intro:** giá 1Y của gói Offer ở NG là 100 NGN và ở TZ là 500 TZS, trong khi gói 1Y thường là 69.900 NGN và 99.900 TZS (giá 1Y gói Offer trên Android: 52.500 NGN và 105.000 TZS). Đây gần như chắc chắn là chọn nhầm mốc giá, nên 50% của số đó sẽ cho giá năm đầu vài chục đồng. Intro hiện tại 49.900 NGN và 79.900 TZS vẫn cao hơn giá gốc. Cần chốt giá 1Y đúng cho hai nước này trước, sau đó đặt intro bằng 50%. **Cập nhật 28/10/2026:** Leader MKT chọn nâng niêm yết Offer lên bằng gói Yearly rồi đặt lại intro 50%, xem mục "Nâng giá niêm yết Yearly Offer ở NG, TZ" bên dưới.
- **Giá 1Y gói Offer lệch giữa iOS và Android:** trong 127 nước có cùng đơn vị tiền ở hai store, 94 nước giống nhau và 33 nước khác nhau (ví dụ US iOS $55,99, Android $52,99; CO 199.900 so với 146.000; PE 179,9 so với 134,99; ZA 799,99 so với 729,99; nhóm nước euro như BG, CY, EE, GR, HR, LT, LV, MT, SK, SI iOS 44,99 € nhưng Android từ 39,77 € đến 41,99 €). 30 nước không so được vì hai store tính khác đơn vị tiền. Vì intro bằng 50% giá gốc từng store, ở 33 nước này giá intro cũng lệch theo. VN, ID, JP, TW, KR, DE, GB, FR, AU, CA giống nhau ở hai store.
- **Hệ quả hành động:** chưa quyết định có đồng bộ giá 1Y gói Offer giữa hai store hay không; đây là việc đổi giá niêm yết, cần Leader chốt riêng.
- **Cần theo dõi:** đơn mới Y.offer trên 100 lượt tải sau 21/10, tách theo nước đã đổi lớn (VN, ID, ES, FR, BR, TH, DE); mốc so sánh ở US là 2,15 trước 30/09 và 0,60 sau 30/09 (xem `actions/us/pricing.md`). Chưa có số liệu sau 21/10 nên tác động lên số đơn và proceeds chưa đo được.

---

## Gói tuần giữ ẩn, không bật lại trong quý (Leader MKT chốt 29/09/2026)

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 29/09/2026 Leader MKT - LuongTD chốt phương án K1: giữ ẩn gói tuần `artasy_sub_weekly` (đã ẩn từ 24/07/2026, công tắc áp cho mọi nước), không bật lại trong quý. Hai phương án bị gác: K2 (bật lại 01–04/10, đọc kết quả đến 14/10 trên iPad, cố định cấu hình 15/10–15/11) và xen kẽ hai tuần bật, hai tuần ẩn từ 05/10 đến 29/11.

- **Bằng chứng:** quyết định được ghi vào bản đề xuất định vị ở commit `0f69438c` (29/09/2026; mô tả commit: "Gói tuần US iOS: giữ ẩn (K1), không bật lại trong quý"). Bản đề xuất đó bị gỡ khỏi repo cùng ngày theo yêu cầu của Leader (commit `ccc7c510`), nên quyết định chỉ còn trong lịch sử git. Hai phương án và chi phí nằm ở `Reports/Competitors/all/2026/09/all_competitors_all_20260926_pricing-paywall-benchmark_2026-09.md` (bản sửa lần 4 ngày 28/09; mục "Cần quyết" của báo cáo này vẫn ghi mở, chưa cập nhật theo quyết định).
- **Trạng thái đo được:** báo cáo Sales Apple (cột `Subscription` = `New`, SKU `artasy_sub_weekly`): đơn tuần mới cuối cùng là 29/07/2026; từ 30/07 đến 25/10/2026 (hết dữ liệu) có 0 đơn mới và 416 đơn gia hạn của người đăng ký gói tuần cũ (10 trong 07, 187 trong 08, 133 trong 09, 86 trong 10 đến ngày 25/10).
- **Cái giá đã nêu lúc chốt:** nếu gói tuần có ích thì bỏ lỡ khoảng 15–52 triệu VND cho 01/10–15/11 (0,3–1,1 triệu mỗi ngày; ước tính theo giả định của báo cáo trên, chưa kiểm chứng). Hai lần đổi trước đó cho kết quả trái nhau trong cửa sổ cùng bản app: ẩn 24/07 làm đơn mới trên lượt tải từ 2,89% xuống 1,35% (p = 0,014), bật 22/06 từ 1,93% lên 2,04% (p = 0,88), mỗi cửa sổ 12–36 đơn; nên giả thuyết gói tuần có ích chưa quyết được.
- **Hệ quả đã ghi lúc chốt:** bỏ cửa sổ đọc K2 (01–14/10) khỏi lịch đo US iOS; hành động "bật gói tuần K2" đánh dấu không làm.

---

## Đưa giá gói Yearly về bằng niêm yết gói Yearly Offer ở VN, ID và 6 vùng Google Play (28/10/2026)

**Loại:** Decision | **Độ tin:** ✅ Verified (lệnh của Leader MKT, giá trước và sau ghi trong nhật ký thao tác); hiệu lực iOS từ 29/10/2026 chưa đọc lại, hiệu lực migrate trên Google Play chưa xác nhận

Ngày 28/10/2026 Leader MKT - LuongTD hỏi nước nào gói 1Y thường (`artasy_sub_yearly`) cao hơn giá niêm yết 1Y của gói intro offer (`artasy_sub_yearly_offer`) và ra lệnh đổi giá gói 1Y thường về bằng giá niêm yết của gói Offer. Đọc trực tiếp cả hai store cùng ngày: Yearly cao hơn niêm yết Offer ở 4 nước iOS (VN, ID, NG, TZ) và 8 vùng Play (VN, ID, PY, CR, GH, NG, DZ, JO); ngược lại Yearly thấp hơn niêm yết Offer ở 4 nước iOS (US, ISL, NPL, UKR) và 13 vùng Play. Đã đổi như bảng dưới; NG và TZ iOS xử lý riêng ở mục kế tiếp.

| Store | Nước hoặc vùng | Yearly trước | Yearly sau | Hiệu lực |
|---|---|---|---|---|
| App Store | VN | 390.000 VND | 165.000 VND | 29/10/2026 |
| App Store | ID | 270.000 IDR | 162.000 IDR | 29/10/2026 |
| Google Play | VN | 390.000 VND | 165.000 VND | 28/10/2026 |
| Google Play | ID | 270.000 IDR | 162.000 IDR | 28/10/2026 |
| Google Play | PY | 250.000 PYG | 200.000 PYG | 28/10/2026 |
| Google Play | CR | 19.300 CRC | 16.700 CRC | 28/10/2026 |
| Google Play | GH | 530 GHS | 470 GHS | 28/10/2026 |
| Google Play | NG | 58.000 NGN | 52.500 NGN | 28/10/2026 |
| Google Play | DZ | 5.175 DZD | 5.125 DZD | 28/10/2026 |
| Google Play | JO | 28,35 JOD | 28,30 JOD | 28/10/2026 |

- **Bằng chứng:** nhật ký `Finalized/pricing/_logs/yearly_to_offer_price_20261028.json` (giá trước và sau, mã mốc giá, quy tắc áp dụng) và ảnh chụp cấu hình trước lúc ghi `yearly_to_offer_price_20261028_BEFORE.json`. Nhật ký này không có mục đọc lại từ store (khác nhật ký NG, TZ bên dưới).
- **Cách làm:** iOS tạo giá mới cho hai nước với `preserveCurrentPrice` tắt (người đang đăng ký trả theo giá mới, giống lần hạ giá VN 23/09); Apple chỉ nhận ngày hiệu lực từ ngày hôm sau nên đến hết 28/10 giá hiện hành vẫn là giá cũ. Play đổi giá base plan `base` của gói. Cách gọi API: `knowledge-base/methodology/store-pricing-operations.md`.
- **Không đụng:** nước Yearly thấp hơn niêm yết Offer (iOS: US, ISL, NPL, UKR; Play 13 vùng: BD, BO, CI, CM, GE, KE, LK, MA, MN, RS, SN, TZ, US), vì đặt Yearly bằng Offer là tăng giá gói chính (ví dụ US từ 39,99 lên 55,99 USD) và không nằm trong yêu cầu. Các gói 1Y khác (Special, Base, Free Trial, sale30, sale50) và gói Yearly Offer (niêm yết, intro 50%) giữ nguyên.
- **Người đang đăng ký Google Play:** giá mới chỉ áp cho người đang ở giá cũ khi chạy lệnh `basePlans:migratePrices`; Play chỉ migrate theo mốc thời gian, không chọn từng người. Leader chọn "Áp cho Play" cho 7 vùng ID, PY, CR, GH, NG, DZ, JO. Ở 6 vùng PY, CR, GH, NG, DZ, JO không có người đăng ký Yearly nào trong sổ bán hàng Play 09/2025–26/10/2026; ở ID người đăng ký đang ở giá cao hơn giá mới nên migrate chỉ giảm giá. Lệnh nhận HTTP 204 hai lần (mốc 03:30Z rồi mốc 03:00Z ngày 28/10); đến 04:48 UTC cùng ngày chưa thấy đổi giá ở 4 người đăng ký ID nên **hiệu lực chưa xác nhận**; theo dõi tiếp 3 giờ (tới 07:21 UTC) vẫn không thấy đổi giá, API Play không có lệnh huỷ `migratePrices` nên hai lệnh đã gửi không rút lại được, và Leader dừng mọi thao tác Play ngày 28/10/2026. Dấu hiệu thành công: `priceChangeDetails` loại `PRICE_DECREASE`, trạng thái `CONFIRMED`, giá mới 162.000, thời điểm đổi là kỳ gia hạn. Nhật ký lệnh migrate: `play_migrate_yearly_20261028.json`.
- **VN trên Google Play:** Leader chốt "Bỏ qua VN". Có 1 người đăng ký đang ở giá cũ 149.500 VND, thấp hơn giá mới 165.000 (migrate sẽ tăng giá người đó, phải đồng ý mới giữ gói), trong khi 2 người đang trả 299.000 sẽ được giảm; Play không cho chọn từng người. Người đang đăng ký ở VN giữ nguyên giá hiện tại; muốn đổi phải bàn lại. Đọc lại lúc 04:42 UTC ngày 28/10: 5 người đăng ký VN (3 còn hiệu lực), giá tái đăng ký không đổi.
- **Hoàn tác:** iOS tạo giá mới với mã mốc giá cũ ghi trong nhật ký (giá đã hạ cho người đang đăng ký không tự đảo lại được nếu không qua cơ chế đồng ý tăng giá của Apple); Play đặt lại `regionalConfigs` theo `yearly_to_offer_price_20261028_BEFORE.json`.

---

## Nâng giá niêm yết Yearly Offer ở NG, TZ và đặt lại intro 50% (28/10/2026)

**Loại:** Decision | **Độ tin:** ✅ Verified

Xử lý hai ngoại lệ còn lại của lần sửa 21/10 (mục "Còn tồn đọng" ở trên). Leader MKT - LuongTD chọn phương án "Nâng Offer": niêm yết 1 năm của gói Yearly Offer ở NG và TZ nâng lên bằng gói Yearly cùng nước, rồi đặt lại intro bằng 50% niêm yết mới.

| Nước | Niêm yết Offer trước | Niêm yết Offer sau | Intro trước | Intro sau | Intro trên niêm yết mới |
|---|---|---|---|---|---|
| NG | 100 NGN | 69.900 NGN | 49.900 NGN | 34.900 NGN | 49,93% |
| TZ | 500 TZS | 99.900 TZS | 79.900 TZS | 49.900 TZS | 49,95% |

- **Bằng chứng:** nhật ký `Finalized/pricing/_logs/offer_nga_tza_fix_20261028.json`. Niêm yết mới đặt lịch hiệu lực 29/10/2026 với `preserveCurrentPrice` bật (như các lần tăng giá trước của team: người đang đăng ký giữ giá cũ); intro xoá rồi tạo lại (1 năm, 1 kỳ, trả theo năm, không ngày kết thúc). Đọc lại từ store lúc ghi xong: niêm yết Offer lên lịch 29/10 bằng Yearly, intro mới đúng cấu hình ở 49,9% niêm yết, 173 nước còn lại không đổi (175 nước vẫn đủ intro). Báo cáo Sales Apple 05/04–25/10/2026 có 0 giao dịch gói Offer ở NG và TZ.
- **Giới hạn:** đến hết 28/10 niêm yết cũ (100 NGN, 500 TZS) vẫn còn nên intro mới tạm cao hơn niêm yết trong ngày; hết từ 29/10.
- **Hoàn tác:** `offer_nga_tza_fix_20261028_BEFORE.json` (xoá intro mới và tạo lại intro với mã mốc giá cũ; tạo giá niêm yết mới với mã mốc giá cũ, ngày hiệu lực sau 29/10).
