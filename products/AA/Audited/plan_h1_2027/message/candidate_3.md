# Phương án thông điệp C — "Tô thật bằng tay, trên iPad" (góc chỉ số trước)

> Một số số liệu trong file này đã được đính chính ở message_final.md mục 7.3 (F1–F8); không trích số từ file này.

**Sản phẩm:** Artasy (AA), ưu tiên US · **Yêu cầu bởi:** Leader MKT - LuongTD · **Ngày:** 04/11/2026
**Vai trò file:** một trong ba phương án thông điệp để vòng chấm so sánh (phase Thông điệp, kế hoạch H1/2027). Chỉ đề xuất ý tưởng + bằng chứng; không ghi store, giá, offer; không thực thi.
**Cách đọc mức tin:** T1 bản ghi nền tảng/sổ catalog/GA4 · T2 quan sát từ chỉ số (đếm, mã hoá tay) · T3 nguồn ngoài, Reddit, lời Leader/roadmap · T4 suy diễn có nhãn (kể cả phép tính của file này). Tương quan không là nhân quả. Số ghi kiểu Việt.

**Bảng mã nguồn** (đường dẫn tính từ `products/AA/`; "đọc trực tiếp" = tôi mở file gốc lượt này, "qua X" = lấy lại từ báo cáo nền X):

| Mã | Đường dẫn | Cách dùng |
|---|---|---|
| NUM | `Audited/plan_h1_2027/numbers_summary.json` (+ `kpi_h1_2027.csv`, `feasibility.csv`) | đọc trực tiếp |
| AUD · COMP · RTB | `Audited/plan_h1_2027/research/audience_insight.md` · `competitors.md` · `rtb_positioning.md` | đọc trực tiếp; các mã R4, R5, ONB, GTM, S1–S12 trong ngoặc là mã nguồn gốc của chính các file này |
| GA4T | `Raw Data/GA4/adhoc/ga4_event_param_values_AA_2026-09-01_2026-09-30.csv` | đọc trực tiếp, tôi tính tỉ lệ |
| EVD | `product-info/aso-showcase/evidence/01_bang-chung-tinh-nang.md` | đọc trực tiếp |
| ART | `product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md` | đọc trực tiếp |
| MP7 | `Reports/Business/all/2026/09/all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md` | đọc trực tiếp (mục chuyển đổi iPhone/iPad) |
| UAM | `Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md` | đọc trực tiếp (§1.1, bảng việc) |
| UAC | `Reports/UA/all/2026/10/all_ua_all_20261026_creative-performance-3-platform_2026-10-17_2026-10-23.md` | đọc trực tiếp (mục d, e) |
| ONB | `Reports/Research/all/2026/10/all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md` | đọc trực tiếp (bảng 3 nhóm màn trả tiền + phần phản biện) |
| BO · OPC · BV | `knowledge-base/strategy/blue-ocean-2026-10.md` · `product-info/onboarding-product-communication.md` · `knowledge-base/brand/brand-voice.md` | đọc trực tiếp |
| S4 | `Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md` | đọc trực tiếp (dòng ERRC), phần còn lại qua COMP |
| ROAD | Roadmap 2027 (`04-Artasy-product-roadmap-2027.xlsx`) | không có trên đĩa; lấy từ bối cảnh Leader giao (T3), như RTB §G7 |

---

## 0. Chốt

1. **C khớp tệp nhất, không phải khoảng trắng nhất, và hai điều này đòi hai thứ khác nhau.** Khớp tệp: iPad mang 94,6% đơn mới, chuyển đổi 2,34% so với 0,77% trên iPhone (T1, AUD A1). Khoảng trắng: ba trong ba chữ then chốt của lãnh thổ C (iPad + Pencil, "No AI", nghệ sĩ) đã có chủ; KB của AA ghi sẵn "iPad + Apple Pencil" là vùng Pigment dẫn đầu tìm kiếm và kết luận ngành là đại dương đỏ (T3, OPC, BO).
2. **Ba chữ trong tên lãnh thổ phải hạ cấp trước khi dùng.** "Không AI": chưa nói được (chưa có bản ghi nguồn gốc kho tranh; AA có 691 dòng `log_gen_picture_by_ai` và nhóm sự kiện `ai_*` chỉ Android; Leader chưa chốt lập trường về AI). "Artist độc quyền": chưa nói được (repo chưa có văn bản đồng ý của artist nào). "Apple Pencil" làm lời hứa: không đo được ai dùng Pencil, nên chỉ là điều kiện vào cuộc, không phải khác biệt.
3. **Phần còn lại, nói được ngay, và có số:** người dùng AA tô bằng nét cọ: 84,5% lượt dùng công cụ 09/2026 là cọ, 13,0% là xô sơn, 2,5% là tẩy (n = 15.598.982, T1, GA4T). Kèm "không có màu nào sai" (đã có trên ảnh store, EVD khung 1) và hoàn tác (128.841 lượt, 2.549 người, 63% mẫu, T1, EVD khung 7). Từ đó lõi: **"Tô bằng chính nét tay bạn. Không có màu nào sai."**
4. **Vai trò theo chỉ số của C là "lớp lọc tệp + lời hứa nhất quán", không phải cần gạt kéo User.** Tôi tính hiệu ứng lọc: đẩy thêm 10 điểm phần trăm lượt cài trả phí từ iPhone sang iPad chỉ cộng khoảng +6,7 đơn mới/tháng (T4, mục 6.1), so với khoảng cách +673 đơn mới/tháng cần có ở T6 (395 → 1.068, NUM). Giá trị thật của lọc là bớt lãng phí quảng cáo (quảng cáo kéo 71–100% phần tăng thêm về iPhone, chuyển đổi ≈ 1,0%, T1/T4, MP7), không phải tạo tăng trưởng.
5. **Độ chắc tổng: THẤP–TRUNG BÌNH** (bằng chứng T2–T4, chưa test). Tách ra: khớp tệp TRUNG BÌNH; khoảng trắng THẤP; RTB THẤP–TRUNG BÌNH và phụ thuộc Product; tác động lên chỉ số THẤP–TRUNG BÌNH và không đọc được trong T1 vì cỡ mẫu (mục 10).
6. **Chỗ tay thật có số nhiều nhất không phải artist mà là cọ và bảng màu:** 77% mẫu mở màn bảng màu, 13% chạm bộ sưu tập artist, 0,3% mở hồ sơ artist (T1, EVD khung 2, 5). Vì vậy với đòn bẩy CR, "tay thật" nên gắn vào cọ/bảng màu trước, artist sau (T4: số trên là mức chạm, chưa phải mức mua; chưa biết bao nhiêu cọ/bảng màu là premium).

---

## 1. Chỉ số đòi gì ở một thông điệp

Mốc T10/2026 trọn tháng (ASC + Play + GA4, Re 206.143.362, lệch báo cáo UA 0,006%); mục tiêu = KPI 2027 chia 70/30, ARPPU giữ phẳng 300.501 (NUM, T4 cho phần kế hoạch):

| Chỉ số | Mốc T10 | T1/2027 | T6/2027 | Nhân T6/mốc |
|---|---:|---:|---:|---:|
| User tổng | 17.990 | 22.933 | 29.503 | ×1,64 |
| User đúng tệp (US+GB+CA+AU, iOS) | 5.950 | 7.585 | 9.758 | ×1,64 |
| — User Ads (tỉ trọng file KPI) | 4.265 | 5.250 | 6.622 | ×1,55 |
| — User Organic | 13.725 | 17.683 | 22.881 | ×1,67 |
| CR_Tổng | 3,81% | 4,23% | 4,71% | ×1,24 |
| CR đơn mới (đơn mới ÷ User tổng) | 2,20% | 2,88% | 3,62% | ×1,65 |
| Đơn mới/tháng (gia hạn năm 30%) | 395 | 660 | 1.068 | ×2,70 |
| Re | 206,1 triệu | 291,6 triệu | 417,9 triệu | ×2,03 |

Ba điều số này nói về thông điệp (đều T2/T4, từ NUM, MP7, AUD):

- **Mục tiêu vượt xa lịch sử:** 9/10 chỉ số kiểm khả thi ở T6 vượt mức cao nhất T4–T10; sàn ARPPU phẳng theo đà H1 chỉ 1.341 triệu so với KPI 2.110 triệu. Khoảng cách phải đến từ đơn mới vượt đà, không từ ARPPU.
- **Thêm user chưa chứng minh kéo thêm đơn:** độ co giãn đơn mới theo New User trên 28 tuần là −0,29 (toàn app, KTC95% −0,71 đến 0,13), −0,27 (US iOS), không hệ số nào có ý nghĩa thống kê (T2, NUM). Nghĩa là thông điệp được chấm bằng chất lượng người đến, không bằng số người đến.
- **Người mua quyết định trước khi tô nhiều:** 70,7% người mua chưa tô bức nào trước khi mua; 63,1% mua ngay ngày tạo tài khoản (T2, AUD A6). Với phần lớn người mua, thứ họ mua là lời hứa, không phải trải nghiệm đã nếm. Hệ quả cho C: "tay thật" phải được nói đúng và nhất quán từ quảng cáo đến paywall, vì chưa có trải nghiệm nào đứng ra bảo chứng thay.

---

## 2. Đối tượng

**Chính:** người lớn (từ 18 tuổi) ở US/UK/CA/AU, dùng iPad (thường có Pencil), tô vào buổi tối, trả tiền sau quyết định sớm.

| Chiều | Số | Nguồn · tầng |
|---|---|---|
| Thiết bị | iPad 592/626 đơn mới (94,6%); tải đầu → đơn mới 2,34% (iPad) so với 0,77% (iPhone); chênh +1,57 điểm [1,25; 1,88]. Người tự chọn máy nên là tương quan | AUD A1 (R5 Bảng 1) · T1 |
| Thị trường | US 62,41% tiền nhận về T6–T8/2026; US+GB+CA+AU 74,24% | AUD A5 (CUR 2.3) · T1/T2 |
| Quy mô tệp | User đúng tệp 5.950 ở mốc T10; cần 7.585 (T1) đến 9.758 (T6) | NUM · T4 |
| Giờ | 42,5% user có hoạt động đầu tiên của ngày 0 vào 18–23 giờ địa phương (n = 27.267); 45,8% đơn US rơi vào chiều muộn–đêm theo giờ US (n = 922, quy đổi từ giờ VN) | AUD §1.2 (ONB, DB-GIO) · T2/T4 |
| Chiều sâu | 659 user premium 09/2026: 56% tô 1–3 ngày, 33% tô 4–9 ngày, 10% tô từ 10 ngày | AUD A8 (KB-RET) · T2 |
| **Nhóm con riêng của C** | Khoảng một người trong sáu người tìm app trên Reddit muốn "tô thật" bằng bút/cọ: 18/107 (R4 J5, 🟡) và 23/125 thread muốn nét tay, không chạm-để-đổ-màu (GTM). Hai kho khác nhau, không cộng. Là mẫu tự chọn, không phải tỉ trọng thị trường | AUD T-d · T3 |

**Không nhắm:** người dưới 18 (luật brand + pháp lý; lưu ý iPad + Pencil cũng là công cụ của học sinh, xem rủi ro X5); người chỉ muốn tô miễn phí (16/22 review iOS 1–3★ của AA nhắc trả tiền/khoá, AUD AP1); người chuộng tô theo số/chịu quảng cáo (giả thuyết AP3, chưa kiểm). **Người dùng bằng bạn bao nhiêu với người trả: chưa đo** (T4), không viết thành sự thật.

**Điều C đòi mà dữ liệu chưa trả lời:** (a) bao nhiêu người mua iPad thật sự dùng Pencil: GA4 không có sự kiện hay tham số Pencil (RTB G2); (b) tuổi/giới người mua: chỉ 5/439 người mua iOS có câu trả lời tuổi, persona "nữ US 18–35" vẫn là giả thuyết (AUD §1.5). Cả hai ghi vào mục 11.

---

## 3. Insight

**Căng thẳng đề xuất (dựa câu 2 của AUD §2.3, siết lại cho C):**

> *Tôi muốn tô bằng chính nét tay mình trên iPad, không phải chạm cho nó tự đổ màu. Nhưng tôi sợ làm hỏng một trang đẹp, và tay tôi không khéo.*

| Mảnh | Bằng chứng | Nguồn · tầng | Điều chưa nói được |
|---|---|---|---|
| Muốn nét tay thật | 18/107 muốn "tô thật" bằng bút/cọ; 23/125 thread muốn nét tay không tap-to-fill, 0/23 nhắc marker; một thread r/ipad (02/08/2025) hỏi app nào cho dùng Apple Pencil tô như sách tô thật, không theo số, người hỏi nói tìm mãi không ra | AUD T-d (R4 J5, Q19; GTM) · T3 | Hai kho Reddit khác nhau, mẫu lệch theo truy vấn (36/36 lượt nhắc iPad đến từ truy vấn "ipad" hoặc r/ipad); chưa có dữ liệu mua |
| Hành vi khớp | 84,5% lượt dùng công cụ 09/2026 là cọ (n = 15.598.982); xô sơn 13,0%; chế độ tô theo số khoảng 2% mẫu (81 người/4.035) | GA4T; EVD mục C · T1 | Đếm lượt sự kiện, không tách theo thiết bị hay theo người; chưa biết bao nhiêu người dùng cả hai |
| Sợ làm hỏng, tay không khéo | Review khen tô gọn trong nét cho người tay không vững (R4 Q5 khen AA, Q15 khen một app khác); hoàn tác 128.841 lượt/2.549 người (63% mẫu) | AUD T-d (R4 J2, 🟡); EVD khung 7 · T3/T1 | Chưa có lời user nói "tôi sợ làm hỏng" riêng cho AA; nỗi sợ này một đối thủ đã đánh vào bằng một hook riêng (COMP §1.4) nên là giả thuyết của họ, không phải bằng chứng của ta |

**Độ mạnh: TRUNG BÌNH–THẤP** (T3 cho mong muốn, T1 cho hành vi, T4 cho nỗi sợ). Mảnh vững nhất là hành vi (cọ là chính); mảnh yếu nhất là lý do.

**Điều kiện bác:** nếu nhánh creative nhấn "nét tay thật" không hơn nhánh đối chứng ở CPI đúng tệp hoặc đơn mới/1.000 lượt cài trong phase test T1/2027 (AUD §2.3 Câu 2) thì insight này không phải đòn bẩy; nếu số người dùng Pencil đo được thấp, "tay thật" nên bỏ chữ Pencil.

---

## 4. Thông điệp

### 4.1 Lõi

| | Câu | Vai |
|---|---|---|
| **VI (nội bộ)** | **Tô bằng chính nét tay bạn. Không có màu nào sai.** | Lõi |
| **EN (dùng cho US)** | **Every stroke is yours. There are no wrong colors.** | Lõi, giọng trung tính (quảng cáo, CPP, màn paywall) |
| EN, giọng người kể (mạng xã hội; câu mẫu để test, không phải lời người dùng thật) | "every stroke is mine, no wrong colors" · "undo is doing so much heavy lifting for this page" · "no plan, no pressure, just color for a bit" (câu thứ ba là mẫu đúng giọng sẵn có trong BV) | Peer Voice |
| Gắn cụ thể (CPP iPad, creator) | "Color by hand on iPad." | Lọc tệp |

Vì sao câu này và không câu khác:
- "Nét tay" nói về hành động của người dùng, không phải nguồn gốc tranh. Nhờ đó không cần bản ghi nguồn gốc kho tranh.
- "Không có màu nào sai" đã có trên ảnh store (EVD khung 1) và khớp "không phán xét" (BV). Nó cũng là câu trả lời trung thực cho nỗi sợ làm hỏng.
- Không "calm", không "therapy", không số phút, không "hoàn thành": tránh ba chỗ đông và các mẫu SAI giọng trong BV.

### 4.2 Thang claim: nói gì được, khi nào

| Câu muốn nói | Trạng thái | Vì sao | Điều kiện mở |
|---|---|---|---|
| "Tô bằng nét tay trên iPad" | **Nói được ngay** (về hành động tô của người dùng) | 84,5% lượt dùng công cụ là cọ (T1); Pencil hỗ trợ từ bản 1.1.17/1.2.4 (T1, RTB R-B) | Product xác nhận chế độ tô tự do là mặc định (xem mục 11) |
| "Không có màu nào sai" | **Nói được ngay** | Đã có trên listing (T1, EVD) | — |
| "Hoàn tác thoải mái" | **Nói được ngay** | 128.841 lượt, 2.549 người (T1) | — |
| "Free to start, Premium optional" | **Nói được**; là câu duy nhất về giá | R5 §3.6 (qua AUD §1.3) | Giữ nguyên; không thêm hứa về giá |
| "Nhiều loại cọ" (không kèm số) | **Nói được, không kèm số** | GA4 có 29 giá trị `brush_type` trong 09/2026, nhưng S4 đếm AA có 4 cọ: lệch chưa đối soát | Product đếm cọ người dùng thấy được |
| "Bộ sưu tập từ artist" | **Chờ** | Catalog không có cột chủ sở hữu/giấy phép; chưa có văn bản đồng ý (T1, ART) | Xác nhận bằng chữ từng artist/bộ (việc P7) |
| "Artist độc quyền" | **Cấm tới khi có hợp đồng** | Roadmap nêu độc quyền (T3) nhưng repo chưa có văn bản (ART) | Hợp đồng ghi độc quyền |
| "Người thật vẽ / tranh vẽ tay" | **Cấm** | Nguồn gốc kho chưa xác minh; 2 review nghi AI; `log_gen_picture_by_ai` 691 dòng (T1/T3, RTB §2.2) | P7 + Leader chốt lập trường về AI (BO) |
| "Không AI" / "Never AI" | **Cấm; kể cả khi mở cũng chỉ là bằng chứng phụ** | 3/4 hãng đã nói; một đối thủ nói "không AI" nhưng bị 4 cáo buộc (COMP §1.7); gợi ý màu on-device ở roadmap (Foundation Models) là yếu tố AI | Như trên, và tách "kho tranh" khỏi "tính năng" |
| "Không chạm-để-đổ-màu" | **Cấm** | Xô sơn là công cụ có thật, 13,0% lượt dùng, 14,1% lượt bấm công cụ (T1, GA4T) | — |
| "Chỉ Artasy…" | **Cấm** | Luật brand (BV) | — |
| "Apple Pencil" làm lời hứa | **Chỉ làm điều kiện vào cuộc** | Mọi app tầng A đều hỗ trợ; không đo được người dùng Pencil (RTB R-B, G2) | GA4 có sự kiện/tham số Pencil |
| "Được Apple giới thiệu" | **Cấm** | Chưa có bản ghi AA từng được Apple feature (COMP §4) | Apple thật sự feature |
| Nhắc iPad Pro/Pencil mới trước khi Apple công bố | **Cấm** | Ngày đều 🟡; mã B582 là tin roadmap nội bộ | Apple công bố + bản app hỗ trợ thật |

### 4.3 Tháng nào nói gì (chỉ về việc dùng được claim, không thay lịch sự kiện của agent lịch)

| Tháng | Claim dùng được | Phụ thuộc |
|---|---|---|
| T1 | Lõi (nét tay + không màu sai + hoàn tác); artist #1 chỉ nếu P7 xong | Chiến dịch "Color Your Calm" còn chạy đến 08/01/2027 (OPC §5): nhánh C chạy song song làm đối chiếu, không thay |
| T2 | Như T1. Mục "Trải nghiệm vẽ" của roadmap bắt đầu T2 nhưng chưa ship | Không hứa tính năng chưa có |
| T3 | Bộ sưu tập artist luỹ kế 3 (nếu P7) | Roadmap: 3 artist ở T3 (T3) |
| T4–T5 | Nội dung Apple Pencil/iPad mới, chỉ sau khi Apple công bố và bản app hỗ trợ | Hai bản Apple update ở Q2, đều 🟡 (ROAD) |
| T6 | Giữ lõi; mùa thấp nhất (chỉ số tìm kiếm nhóm "coloring" tháng 6 = 81, thấp nhất năm, T3, NUM) nên nghiêng về CR và giữ chân; WWDC 07/06/2027 🟡 | — |

---

## 5. Ba lý do để tin (RTB) mà H1/2027 thực sự có

| # | RTB | Có thật? | Từ khi nào | Bằng chứng | Phụ thuộc Product | Nói được / chưa |
|---|---|---|---|---|---|---|
| **R1** | **Tô bằng nét cọ trên iPad, không có màu sai, hoàn tác được** | **Có** | Ngay | Cọ 84,5% lượt dùng công cụ (T1); 29 giá trị `brush_type`; bảng màu 13.962 lượt mở/3.117 người (77% mẫu); hoàn tác 2.549 người (63% mẫu) (T1, GA4T, EVD) | Xác nhận tô tự do là mặc định; đếm cọ thấy được; đo Pencil (G2) | Nói được "nét tay trên iPad", "không màu sai". Chưa nói số người dùng Pencil, chưa nói số cọ |
| **R2** | **Một bộ sưu tập artist mới mỗi tháng** | **Một phần**: bộ có thật, quyền và "độc quyền" chưa xác nhận | T1 theo lịch (artist #1 tháng 1) | 33 bộ, 291 tranh (20,4% kho), trung bình 2,9 bộ mới/tháng trong 2026 (T1, RTB §3.2); chạm bộ sưu tập 746 lượt/537 người (13% mẫu); hồ sơ artist 20 lượt/13 người (T1, EVD khung 5) | **Cần Product/BD:** văn bản đồng ý từng artist, nội dung "độc quyền" trong hợp đồng, nguồn gốc tranh (P7) | Chưa nói "độc quyền", "người thật vẽ". Hồ sơ artist ít người xem nên chưa phải sức hút đã chứng minh |
| **R3** | **Trải nghiệm vẽ trên iPad/Pencil được cải tiến (roadmap T2–T9) + hai bản Apple update ở Q2** | **Chưa**: là lịch roadmap | Cải tiến từ T2–T9 theo mục tiêu rating ≥4,7; Apple update chỉ ở Q2 | Roadmap (T3, ROAD); iPad Pro 11"/13" M6/M7 xuân 2027, Pencil mới + Pencil Pro làm mới nửa đầu 2027, đều 🟡 | **Cần Product + Apple:** ngày ship thật, bản app hỗ trợ; nếu gợi ý màu on-device (Foundation Models) ra mắt thì phải tách khỏi mọi câu "không AI" | Không nói gì về Apple update trong T1–T3. Từ T4 chỉ nói khi đã có thật |

Không dùng làm RTB: "2.000+ tranh" (catalog 02/10/2026 chỉ có 1.426 tranh còn hiệu lực), "được Apple giới thiệu", "không AI" (xem bảng 4.2).

**Khoảng trắng có thể thành RTB thứ tư nếu Product có hoặc làm tính năng:** phát lại nét tô (timelapse do người dùng tạo). Đây là khoảng trắng U7 của COMP §3 (độ tin THẤP–TRUNG BÌNH) và là chỗ duy nhất tay thật có thể trở thành thứ chỉ AA có thể cho thấy. Tôi tìm "timelapse|replay" trong `knowledge-base/` và `product-info/` chỉ thấy quy ước đặt tên file creative và danh mục sự kiện, chưa thấy bản ghi nói AA có tính năng này (T1, kết quả tìm). Nên chưa đưa vào RTB.

---

## 6. Thông điệp theo đòn bẩy

### 6.1 USER: lọc tệp, đừng chạy theo số

**Nhiệm vụ của thông điệp:** làm người iPad (đúng tệp) tự nhận ra mình trong khung hình đầu tiên, và để người không đúng tệp tự bỏ qua.

**Số liệu dẫn đường:**
- Quảng cáo xã hội 08–27/09 kéo 71–100% phần tăng thêm về lượt tải iPhone; iPhone trả phí chuyển đổi ≈1,0% [0,25; 2,24] so với iPad 2,43%; CPI phần tăng thêm 29–91 nghìn so với trần iPad US 15.751 và iPhone US 3.990 (T1 đếm, T4 gán, MP7). Trần này tính từ dữ liệu đến 08/2026, trước đợt tăng ARPPU; cần tính lại trước khi dùng làm luật dừng.
- CPI tháng 10: 38.092 (3 network), 41.297 (US 3 network); CPI tổng 22.800 còn gồm lượt cài UAC rất rẻ (CPI 1.162–2.542) mà T10 đã giảm 1.667 lượt so với T9 (T1, UAM §1.1). File KPI dùng CPI 22.000 nên "ngân sách ngầm định" 115,5 triệu ở T1; với CPI 3 network T10 con số đó là ≈ 200 triệu (T4, phép nhân 5.250 × 38.092). C không giải quyết chênh này nhưng không được làm nó xấu đi.
- Hình thức "tay cầm Pencil tô iPad quay từ trên xuống" đã có ở 4/4 hãng và creator dùng chung cho hai hãng (T2, COMP). AA cũng đang chạy hình thức này (`Thỏ xem phim`, `Cat 2`, UAC mục d): C không có lợi thế về hình thức. Khác biệt phải nằm ở câu chữ và đường vào.

**Hiệu ứng lọc, tính tay (T4; giả định: cùng tỉ lệ chuyển đổi R5, không đổi CPI, mọi lượt cài đổi máy là từ iPhone sang iPad, nền 4.265 User Ads T10):**

| Đẩy thêm iPad trong lượt cài trả phí | Lượt cài đổi máy | Đơn mới cộng thêm/tháng | So với +673 đơn mới cần ở T6 |
|---|---:|---:|---:|
| +10 điểm | 427 | +6,7 | 1,0% |
| +20 điểm | 853 | +13,4 | 2,0% |
| +30 điểm | 1.280 | +20,1 | 3,0% |

Kết luận: lọc tệp không thể là lập luận chính cho mục tiêu User. Nó đáng làm vì (a) bớt tiền mua lượt cài iPhone chuyển đổi 1,0%, (b) làm sạch mẫu số CR_Tổng, (c) khớp việc U2 của kế hoạch (CPP "iPad + Apple Pencil" đã nháp cho en-GB/en-CA/en-AU, MP7 bảng việc hàng số 4 (ưu tiên P2), chủ TamKTM, không chạm trang US).

**Việc cho đòn bẩy USER (không thay việc U1–U4 của agent kế hoạch, chỉ nói thông điệp đi vào đâu):**
- **U1 Creator/booking:** brief theo lõi, kèm quy tắc "không hứa free kiểu lệch paywall" (đối thủ bị 1★ vì kỳ vọng miễn phí do creator tạo, COMP §1.2); kiểm tuổi người xem trước khi chọn creator (rủi ro X5, mục 9). Đo bằng mã theo nguồn.
- **U2 Cửa hàng (CPP, IAE):** CPP iPad theo lõi; từ khoá chứa "ipad", "apple pencil" (AA vắng ở hai từ "ipad", Pigment #1; COMP §2). Giữ nguyên chữ/ảnh trang mặc định.
- **U3 Owned:** series giọng người kể về một nét/một lần hoàn tác; không so sánh, không nêu tên hãng khác.
- **U4 Paid:** chỉ khuếch đại creative đã thắng ở nhánh organic/creator; tính lại trần CPI iPad trước khi đặt luật dừng.

**Chỉ số đo (USER):** tỉ trọng iPad trong lượt cài đầu theo nguồn; CPI đúng tệp (US+GB+CA+AU, iPad, iOS); User Organic (mốc 13.725 → 17.683 ở T1); tải đầu → đơn mới theo thiết bị (nền 2,34% iPad, R5).

### 6.2 CR: "tay thật" ở đúng khoảnh khắc mua, và nhất quán từ quảng cáo đến paywall

Các tỉ lệ dưới đây chia theo màn trả tiền ở lượt cuối của người mua cài 04/08–22/09, **không phải ba kiểu người**; người phản biện ONB chỉ ra chúng lấy từ 7 tuần, hai cấu hình paywall (nhóm kiểm lại P1r: cổng sau onboarding 15,6% so với 23,8%, nhóm G2+U3+O1 42,2% so với 37,4%), nên không dùng làm hằng số (T2, ONB bảng 3 nhóm + phần phản biện).

| Khoảnh khắc | Tỉ lệ người mua · tỉ lệ ra đơn | Vai của C | Độ chắc |
|---|---|---|---|
| **Màn khoá gắn với thứ cụ thể** (tranh, bộ sưu tập, bảng màu, cọ) | 36,1% người mua · tranh/bộ sưu tập 0,31%, bảng màu/công cụ 0,35% đơn trong 10 phút mỗi lượt xem | **Vai chính.** Nói rõ thứ đang bị khoá bằng ngôn ngữ nét tay: cọ, bảng màu trước (77% mẫu mở bảng màu); bộ sưu tập artist sau và chỉ khi P7 xong (13% mẫu chạm) | TRUNG BÌNH; chưa biết bao nhiêu cọ/bảng màu là premium (khoảng trống) |
| **Cổng sau onboarding** | 23,8% người mua · 0,39% mỗi lượt; trung vị 2,4 phút, 0,0% đã tô trước khi mua | Nhất quán lời hứa: câu của quảng cáo/CPP lặp lại ở cổng này. Người ở đây chưa chạm nét nào, họ mua lời hứa | THẤP–TRUNG BÌNH |
| **Nhiều phiên** (G2+U3+O1) | 37,4% người mua · trung vị 110,6 phút, chỉ 21,2% mua ≤ 10 phút | Lý do quay lại: bộ sưu tập artist mỗi tháng. **Mắt xích yếu nhất:** hồ sơ artist chỉ 13 người mở | THẤP |

Ba điều về CR mà số liệu chặn lại:
1. **"Tô xong → mua" chưa có bằng chứng** (OR 0,84–0,87, khoảng tin cậy chứa 1, ONB Q5, qua AUD T-b). C vì thế không hứa "tô xong"; vai của C là "nét tay", không phải "xong trang".
2. **Paywall A/B sớm nhất 04/01/2027** và US iOS bị khoá chữ/ảnh 19/10–15/11/2026 (RTB §1.2, T3). Mọi thử nghiệm màn khoá theo C bắt đầu từ T1, không trước.
3. **ARPPU giữ phẳng:** không dùng chữ giá/giảm giá. Quan sát 2026: đổi gói/giá làm CR và ARPPU di chuyển ngược chiều (ẩn gói tuần 24/07: đơn mới trên lượt tải 2,89% → 1,35%, p = 0,014, nhưng lần bật gói tuần 22/06 không đổi, p = 0,88; T1/T2, NUM). Hai kết quả trái nhau, nên không suy cơ chế.

**Chỉ số đo (CR):** đơn mới trên mỗi lượt xem màn khoá theo loại (nền 0,31% và 0,35% trong 10 phút); đơn mới ÷ User tổng (nền 2,20%, mục tiêu 2,88% ở T1); tỉ lệ 1–2★ nhắc "free"/"AI" (nền: AA 1–2★ chiếm 3,53% đánh giá mới, T3, COMP §4).

---

## 7. Định vị so với từng đối thủ chính

Trong tài liệu nội bộ được nêu tên; copy hướng ra ngoài không nêu tên (BV). Dữ kiện lấy từ COMP; mức tin theo COMP.

| Đối thủ | Họ giữ gì | C đụng ở đâu | AA làm | AA tránh |
|---|---|---|---|---|
| **Pigment** | "Công cụ thật nhất trên iPad", 10.000+ trang, 30+ công cụ; #1 doanh thu iPad Lifestyle; #1 hai từ tìm "ipad"; 1–2★ nhắc khoá/giá 65,9% (n = 132) | Chính diện ở nơi AA yếu nhất (kho 1.383 tranh so với 10.000+; strategy canvas AA thấp hơn cả bốn hãng ở "tối ưu iPad/Pencil") | Nói về **cảm giác không sợ hỏng**, không nói "nhiều công cụ hơn". Đưa "ipad" vào CPP/từ khoá như điều kiện vào cuộc | Đua kho lớn/công cụ; coi iPad + Pencil là khác biệt (BO ghi đại dương đỏ; S4 ERRC đặt "cuộc đua số cọ/màu" vào mục Giảm) |
| **Lake** | Tranh nghệ sĩ độc lập (1.500+ bản vẽ, 100+ nghệ sĩ), "No AI art", Apple Design Award 2017, Editors' Choice, bám máy Apple (teaser iPhone Duo 29/09/2026); 1–2★ nhắc khoá/giá 73,3% (n = 146) | Va chạm trực tiếp nhất ở nghệ sĩ + không AI + Apple | Không giành "nghệ sĩ/không AI". Nơi Lake lộ điểm yếu và AA có thể trung thực: kỳ vọng "miễn phí" do creator tạo gây 1★ (16/06/2026): AA nói "free to start, Premium optional" nhất quán | Tuyên bố provenance; đua nhịp bộ sách 21 ngày; ưu đãi theo mã của creator (làm lệch kỳ vọng) |
| **Colora** | "Marker thật, nghệ sĩ thật, Never AI" (từ 31/08/2026); creator-founder (IG 69.000); hook "sợ làm hỏng một trang đang yêu"; iPad Lifestyle #21 sau ≈7 tháng ra mắt, chỉ 158 đánh giá | **Gần với C nhất về lời và về nỗi sợ**; họ đã claim trước 2 tháng, có người dẫn và có phần "thật" là marker | Câu trả lời của AA cho cùng nỗi sợ là "không có màu nào sai" + hoàn tác, không phải "thật hơn". Học: hook đánh vào một nỗi đau cụ thể | Dùng từ "real", "Never AI" làm hook (AA đi sau, bằng chứng yếu hơn); tô cùng bạn (đã phát hành) |
| **Color Pop** | AI tạo trang theo ý; "mini therapy"; 759.579 đánh giá; 186 thẻ Meta, 79% một vỏ chữ; quay màn hình thật tốt hơn video AI dựng (1,53 so với 0,59 lần trung vị, n = 7 và 13) | **Đối cực rõ nhất** (tay so với AI), nhưng AA có lịch sử AI nên không thể đứng ở thế đối lập đạo đức | Học: quay màn hình thật. Dùng "nét tay" như một sự thật về cách tô, không như lời chê AI | "Mini therapy", "fix it in one click", đặt AA đối lập với AI |
| **Color Goods, Cozy Home** | Cozy/pastel; Cozy Home "không AI" nhưng bị 4 cáo buộc AI | Không trực tiếp | Cozy Home là bài học: claim "không AI" không bảo chứng được sẽ bị bắt | "Cozy" làm lõi |
| **Happy Color, Zen Color** | Tô theo số + IP, sống nhờ quảng cáo; 66,7% 1–2★ của Happy Color nhắc quảng cáo xen ngang (n = 484) | Đối cực khác | Không công kích; giữ "nét tay" như lựa chọn, tô theo số vẫn là chế độ hợp lệ | Nói "không quảng cáo" (cấm trong R5 §3.6) |

**Bản đồ lãnh thổ của "tay thật" (T2/T4, từ COMP §2):** công cụ thật/kho lớn thuộc Pigment; nghệ sĩ/không AI thuộc Lake, Colora và một phần Pigment (AA 2/5 ở "nghệ sĩ có tên"); AI thuộc Color Pop. **Không ai trong bốn hãng giữ trọn "tay thật + không cần kỹ năng + không sợ hỏng" như một lời hứa ở mức cảm giác.** Nhưng "không áp lực" thì 3/4 hãng đã chạm (Color Pop, Colora, Lake; COMP §2), và AA tự đã dùng cụm đó trên listing. Vì vậy khoảng trắng chỉ còn ở tổ hợp, không ở từng mảnh.

---

## 8. Vì sao có thể thắng, và độ chắc thật

**Lập luận (từ mạnh đến yếu):**
1. **Khớp tệp trả tiền.** C đặt iPad vào khung hình đầu tiên, đúng chỗ tiền nằm (94,6% đơn mới, T1). Là điểm mạnh nhất và đo được.
2. **Khớp hành vi thật.** "Nét tay" đúng với cách người dùng AA tô (cọ 84,5% lượt dùng công cụ, T1); không cần bịa nguồn gốc tranh.
3. **Câu trả lời trung thực cho một nỗi sợ có thật ở người mới:** "không màu sai + hoàn tác" là tính năng có số, không phải lời hứa suông.
4. **Có cầu ngoài kia:** hai kho Reddit cùng chiều và một thread r/ipad hỏi đúng thứ C nói (T3, n nhỏ).
5. **Đường mở rộng:** nếu P7 xong thì artist theo tháng thành nhịp nội dung; nếu Apple update ra thật thì có thêm nhịp Q2.

**Điều C không có, cần nói thẳng:**
- Không có khoảng trắng riêng: iPad + Pencil, "No AI", nghệ sĩ đều có chủ; KB của AA đã chốt "0/12 ứng viên còn trống" (OPC) và yêu cầu cạnh tranh bằng giọng kể và thực thi, không bằng "chỉ Artasy".
- Không có bằng chứng nhân quả rằng "nét tay thật" kéo người mua: mọi cầu là Reddit tự chọn hoặc hành vi mô tả.
- Không đo được người dùng Pencil, nên không biết lời hứa Pencil chạm bao nhiêu người mua.

| Thành phần | Độ chắc | Lý do (tầng) |
|---|---|---|
| Khớp tệp | **TRUNG BÌNH** | 94,6% đơn mới và 2,34% so với 0,77% (T1); là người tự chọn máy |
| Khoảng trắng | **THẤP** | Ba trong ba chữ then chốt đã có chủ (T2/T3); chỉ còn tổ hợp |
| RTB | **THẤP–TRUNG BÌNH** | R1 có (T1); R2 chờ P7; R3 là lịch roadmap 🟡 |
| Tác động lên chỉ số | **THẤP–TRUNG BÌNH** | Hiệu ứng lọc cỡ +7 đến +20 đơn/tháng (T4); đòn bẩy CR chưa test |
| **Tổng** | **THẤP–TRUNG BÌNH** | Nên test nhánh, không nên đặt toàn bộ H1 lên C |

**Điều C đóng góp được cho phương án khác (để vòng tổng hợp ghép):** (1) khung hình iPad ở mọi creative như lớp lọc; (2) câu "không có màu nào sai" + hoàn tác như câu trả lời cho nỗi sợ làm hỏng; (3) vị trí gắn lời hứa vào màn khoá theo cọ/bảng màu trước artist.

---

## 9. Rủi ro và điều kiện thất bại

| # | Rủi ro | Cơ chế | Dấu hiệu | Điều kiện dừng/bác |
|---|---|---|---|---|
| X1 | **Claim sai** ("không AI", "độc quyền", "tay thật" hiểu là tranh vẽ tay) | Chưa có bản ghi nguồn gốc/quyền; AA có `ai_*` Android và 691 dòng tạo tranh AI; 2 review nghi AI (T1/T3) | Review 1★ nhắc AI/"clearly ai generated"; artist phản đối | P7 chưa xong thì không đưa các chữ này vào copy; một review/artist khiếu nại là dừng nhánh |
| X2 | Thua ở khâu bằng chứng trong lãnh thổ đông | Colora đã claim "thật, nghệ sĩ, Never AI" từ 31/08; AA thấp hơn trung bình 4 hãng ở 16/16 yếu tố (T4) | CTR/IPM nhánh C không hơn đối chứng | Sau ≥50 lượt cài/nhánh (luật của UAC), CPI đúng tệp cao hơn đối chứng quá 25% mà đơn mới/1.000 lượt cài không cao hơn thì dừng (ngưỡng 25% là T4 của file này) |
| X3 | **Thu hẹp phễu** | Chỉ khoảng một trong sáu người tìm app (mẫu Reddit) nêu mong muốn tay thật; mục tiêu User đúng tệp ×1,64 | User đúng tệp/tháng không theo lộ trình 7.585 (T1) | Nếu nhánh C làm User đúng tệp giảm rõ so với đối chứng ở cùng ngân sách thì chuyển trọng số khỏi C |
| X4 | Hứa Pencil quá mức | Không đo được ai dùng Pencil (G2); iPad không Pencil vẫn mua | Review/hỏi đáp "cần Pencil không" | Lời hứa chính là "trên iPad"; Pencil chỉ xuất hiện trong hình |
| X5 | **Nhắm nhầm dưới 18** | iPad + Pencil cũng là công cụ của học sinh; nhóm 18–24 chiếm 48,6% và 54,2% lượt hiển thị Meta (UAMT 3.5.3 qua AUD §1.5) | Người xem dưới 18 trong báo cáo nền tảng; bối cảnh "giờ học" trong creator | Targeting từ 18+, bối cảnh người lớn, không góc học đường/ôn thi; rà tuổi (hạng mục #1 của báo cáo R5) trước khi nới |
| X6 | Nhầm "tay thật" với xô sơn | 13,0% lượt dùng công cụ là xô sơn; tô theo số ≈2% mẫu | Review nói "app này có đổ màu mà" | Không viết "không đổ màu"; nói "nét tay" như một cách tô |
| X7 | Hứa Apple chưa có | Ngày Apple 🟡; AA chưa từng được feature (chưa xác nhận); Lake đã bám máy mới | Nội dung nhắc sản phẩm chưa công bố | Chỉ nói sau khi Apple công bố và bản app hỗ trợ thật |
| X8 | Kỳ vọng "miễn phí" lệch paywall | Đối thủ bị 1★ vì creator nói lệch; AA chưa có gói dùng thử trong khi 13/14 đối thủ có (OPC) | 1–2★ nhắc "it said it was free" | Câu giá duy nhất: "free to start, Premium optional"; creator phải dùng |
| X9 | Chồng với Big Idea đang chạy | "Color Your Calm" tới 08/01/2027 | Thông điệp mâu thuẫn trong cùng kỳ | C chạy như nhánh test, không thay |
| X10 | **Đo không đủ lực** | Mục 10: cần ≈3.200–8.300 lượt cài mỗi nhánh để đọc đơn mới/1.000; User Ads T10 cả tháng chỉ 4.265 | Kết luận từ vài chục đơn | Chỉ ra quyết định bằng chỉ báo sớm; đơn/1.000 đọc chiều ở cổng 31/01 |
| X11 | Mâu thuẫn "không AI" với roadmap | Gợi ý màu on-device (Foundation Models, T2–T9) | Bản ra mắt tính năng | Tách "kho tranh" khỏi "tính năng"; không dùng "không AI" như câu chung |

**Điều kiện thất bại tổng (khi nào kết luận C sai):** (a) P7 không xong trước cuối T2: C mất vế artist và vế "không AI", chỉ còn lõi nét tay, độ chắc giảm về THẤP; (b) nhánh C không hơn đối chứng ở iPad share, CPI đúng tệp hay D1 iOS sau cỡ mẫu tối thiểu; (c) đo được tỉ lệ người mua dùng Pencil thấp: bỏ chữ Pencil khỏi mọi lời hứa; (d) Leader chốt lập trường AI theo hướng AA giữ tính năng AI: bỏ mọi câu đối lập AI.

---

## 10. Phép thử và luật chọn cho T1

**Nhánh C** (lõi + khung hình iPad + CPP iPad) so với **đối chiếu** (thông điệp hiện hành). Nhánh của các phương án khác do kế hoạch tổng định.

| Lớp chỉ số | Chỉ số | Nền | Đọc được trong T1? |
|---|---|---|---|
| Sớm | Tỉ trọng iPad trong lượt cài đầu từ nhánh | 85,2% lượt tải đầu (7 thị trường, R5; nền riêng cho paid cần tách) | Có |
| Sớm | CPI đúng tệp (US+GB+CA+AU, iPad, iOS) | CPI US 3 network T10 41.297 (UAM) | Có |
| Sớm | D1 iOS | D1 US iOS 20,2% T10, mục tiêu ≥22% (UAM) | Có, chiều |
| Sớm | 1–2★ nhắc "free"/"AI" | 1–2★ chiếm 3,53% đánh giá mới | Có, chiều |
| Muộn | Đơn mới/1.000 lượt cài đầu theo thiết bị | 23,4 (iPad), 7,7 (iPhone) (R5) | **Không** (cỡ mẫu) |

**Cỡ mẫu (T4, phép tính tay; 80% lực, 5% hai phía):** muốn phân biệt 2,34% với 3,04% (+30% tương đối) cần ≈8.300 lượt cài mỗi nhánh; với 3,51% (+50%) cần ≈3.200; với 4,68% (gấp đôi) cần ≈970. User Ads T10 cả tháng chỉ 4.265. Hệ quả: (1) quyết định chi tiêu T1 dựa chỉ báo sớm; (2) đơn mới/1.000 đọc cộng dồn tới cổng 31/01/2027, chỉ đọc chiều; (3) lượt cài organic/creator tính vào mẫu nếu gán được nhánh (hiện chưa chắc gán được: khoảng trống đo).

**Luật chọn (đề xuất, ghi trước khi chạy):** C thắng đối chiếu ở T1 nếu đồng thời: tỉ trọng iPad trong lượt cài đầu cao hơn ≥ 10 điểm; CPI đúng tệp không cao hơn quá 25%; D1 iOS không thấp hơn; không tăng 1–2★ nhắc "free"/"AI". Ngưỡng 10 điểm và 25% là T4 của file này, không phải số đã duyệt.

---

## 11. Việc phụ thuộc, dữ liệu thiếu, câu hỏi mở

Mỗi việc ghi nguồn cần lấy; không việc nào đổi chữ/ảnh store, giá hay offer.

| Mã | Việc / thiếu gì | Để làm gì | Chỗ lấy |
|---|---|---|---|
| P-C1 (= P7 của RTB) | Văn bản đồng ý từng artist/bộ; hợp đồng ghi "độc quyền"; bản ghi nguồn gốc kho tranh; ghi rõ vai trò của `ai_*` và `log_gen_picture_by_ai` | Mở vế artist và vế "không AI" | Product/BD; catalog không có cột chủ sở hữu (ART) |
| P-C2 | Chốt lập trường về AI của AA | Biết có được đứng đối lập AI không | Leader (BO đang chờ, repo chưa có ghi chép) |
| P-C3 | Xác nhận chế độ tô tự do là mặc định; số người dùng tô theo số | Giữ "nét tay" đúng | Product; GA4 (đã thấy 81 người/4.035 dùng tô theo số, EVD mục C) |
| P-C4 | Thêm sự kiện/tham số Apple Pencil | Biết bao nhiêu người mua dùng Pencil (G2) | Product thêm vào GA4 |
| P-C5 | Đếm cọ/bảng màu người dùng thấy, và cái nào premium | Chốt "nhiều loại cọ" và vai màn khoá theo cọ | Product; lệch 29 giá trị `brush_type` (GA4T) so với "4 cọ" (S4) chưa đối soát |
| P-C6 | `color_fm_tool_use` theo thiết bị (iPad/iPhone) và theo loại người dùng | Biết tỉ trọng cọ/xô sơn riêng ở iPad | `scripts/bq_extract.py` qua `config/bq_query_registry.json`; chưa kéo trong lượt này |
| P-C7 | Phát lại nét tô (timelapse) có hay không | Khoảng trắng U7 | Product (chưa thấy bản ghi) |
| P-C8 | Tuổi/giới người mua; rà pháp lý dữ liệu tuổi | Rủi ro X5 (mục 9); persona | R5 #1 chưa đóng (AUD §1.5) |
| P-C9 | Tính lại trần CPI iPad theo ARPPU mới | Luật dừng paid | Báo cáo MP7 tính đến 08/2026; cần số T10 |
| P-C10 | Ngày thật của iPad Pro/Pencil mới, WWDC, bản app hỗ trợ | Mở claim Apple | Apple công bố; Product |

**Nguồn không gọi lượt này:** AppTweak, Sensor Tower (theo luật repo); số đối thủ chỉ lấy từ báo cáo/CSV đã có trên đĩa (ví dụ 3,53% 1–2★ của AA trong COMP §4 là số có sẵn của báo cáo nền). **Số lệch giữa nguồn cần Leader biết:** "4 cọ" (S4) so với 29 giá trị `brush_type` (GA4T); "2.000+ tranh" (listing) so với 1.426 tranh còn hiệu lực (catalog); ba báo cáo gốc của COMP chưa qua phản biện.

---

## 12. Kiểm brand voice và brand safety

| Điều cấm | Kết quả với phương án C |
|---|---|
| Ngôn ngữ y khoa/trị liệu | Lõi không dùng "calm", "therapy", "chữa lành", "giảm stress". Tránh cả nội dung T4 (Stress Awareness) và T5 (Mental Health Awareness) mang chữ y khoa |
| Tôn giáo, LGBTQ+, hôn nhân | Không dùng; creative/paywall không dùng dải cầu vồng bảy màu (BV) |
| Nhắm/nhắc người dưới 18 | Rủi ro X5; mọi creator và targeting từ 18+, không góc học đường |
| Nêu tên đối thủ trong copy | Chỉ nêu tên ở tài liệu nội bộ này; copy mẫu ở mục 4.1 không có tên hãng nào |
| Nhấn kỹ năng, thành tích, "làm đẹp" | Lõi nhấn "không có màu nào sai", không nhấn tranh đẹp hay giỏi; không dùng "hoàn thành" |
| Không "chỉ Artasy…", không hứa free lệch | Đã đưa vào thang claim 4.2 |
| Không ép buộc, dạy đời | Không dùng "bạn xứng đáng", "đừng trì hoãn" |

**Lưu ý hiệu lực:** `brand-safety.md` ở gốc repo mà BV dẫn tới không tồn tại (RTB §1.2); hiệu lực thực nằm ở mục Cấm trong BV và CLAUDE.md. Câu định vị v1 hết hạn dùng 30/11/2026; chọn C là đề xuất đổi định vị, nằm trong quyền đề xuất của Leader ngày 16/10/2026 (T3, BO).
