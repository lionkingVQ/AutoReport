# Điểm chạm khóa và paywall cho event Giáng sinh — AA, US, dự kiến 01–25/12/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-09 (bản sửa 3: ba phần Tổng quan, Chi tiết, Ghi chú)
**Yêu cầu bởi:** User Acquisition - HuongLNQ (suy từ git user của phiên; chưa hỏi identity)
**Phân tích bởi:** research (thủ công) — bản nháp để duyệt, chưa qua The Evil
**Period so sánh:** hành vi paywall iOS 23/08–29/09/2026 (lượt xem tới 22/09 để đủ cửa sổ 7 ngày); mùa lễ 2025 (BusMetrics 12/2025)
**Nguồn dữ liệu:** flow.html của team Design (`https://artasy-68fd4--xmas-design-hkencvht.web.app/flow.html`, đọc 09/11/2026) · `Raw Data/GA4/adhoc/paywall_prepath_features_AA_2026-08-23_2026-09-29.csv.gz` · `Raw Data/GA4/adhoc/ga4_event_inventory_AA_2026-10-01_2026-11-03.csv` · `Reports/Research/all/2026/10/all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md` · `Reports/Research/all/2026/all_research_inapp_20260915_gu-tranh-hanh-vi-mua_2026-08.md` · `Reports/Research/all/2026/all_research_inapp_20260915_audit-in-app-full_2026-08.md` · `knowledge-base/insights/paywall-conversion.md` · `knowledge-base/insights/christmas-season-evidence.md` · `Reports/Brand/us_brand_inapp_20261022_paywall-big-idea-christmas-black-friday_2026-11_2026-12.md`
**Scope:** event chưa chạy (xác nhận của người yêu cầu 09/11/2026), nên không có số của paywall event; lý do và vị trí đặt dựa trên hành vi người dùng ở các điểm chạm tương đồng. Số chính là US iOS; số iOS toàn thị trường đặt cạnh để kiểm chiều

---

## 1. Tổng quan

### 1.1 Chốt các điểm chạm khóa

Flow có 4 loại khóa. Cột "Paywall" là quyết định đặt paywall tại điểm đó.

| Loại khóa | Điểm chạm (flow.html) | Paywall | Lý do ngắn |
|---|---|---|---|
| Trả phí | Chạm tranh khóa trong Bộ sưu tập | **Đặt, bắt buộc** (`event_collection_strip`) | Người dùng đã chọn một bức, ý định rõ nhất |
| Trả phí | Dải đầu Bộ sưu tập | Thẻ, không popup | Tránh thành paywall tự bật, loại chuyển đổi thấp nhất |
| Trả phí | Màn cây: chip Premium | **Đặt, chỉ khi người dùng bấm** (`event_tree_chip`) | Tự bấm là ý định chủ động |
| Trả phí | Dùng hết tranh miễn phí | **Không đặt** (bỏ `event_after_free` khỏi vòng 1) | Paywall ngay lúc xong phiên tô gần như không ra đơn |
| Thời gian | Đợt 2 "mở sau N ngày" | Thẻ khóa, không popup (`event_wave2`) | Dùng chung paywall tranh khóa |
| Thời gian | Banner Home "Mở sau N ngày", ngôi sao 18:00 24/12, đóng băng sau 25/12, Trang lưu trữ | **Không đặt** | Vai trò là lý do quay lại, không phải lúc mua |
| Đăng nhập | Sheet treo tranh: khách chỉ chọn lời ước sẵn | **Không đặt** (không phải paywall) | Khóa tài khoản, không khóa trả phí |
| Tần suất | 1 popup sự kiện mỗi ngày, 2 push mỗi ngày | **Không đặt** | Là hạn mức bảo vệ người dùng, giữ nguyên |
| Thành tựu | Popup huy hiệu, thẻ chia sẻ | **Không đặt**, bỏ khỏi vòng 1 | Khoảnh khắc chia sẻ, dễ xếp chồng popup |

### 1.2 Chốt màn đặt paywall (chỉ phần A và B của flow)

"Phần A và B" hiểu theo flow.html: **A** là "Vào sự kiện, tô và treo tranh" (11 bước), **B** là "Trong màn cây". Phần C (Chia sẻ và quay lại) không đặt paywall. Paywall mở bằng Trang IAP có sẵn, gắn `paywall_source` của event.

**Phần A**

| Bước | Màn | Paywall | Kích hoạt | `paywall_source` |
|---|---|---|---|---|
| 1 | Home (banner cây, "Tô ngay", "Xem cây") | Không | — | — |
| 2 | Màn cây, lần đầu | Không | — | — |
| 3 | Sheet giới thiệu lần đầu | Không | — | — |
| 4 | **Bộ sưu tập Giáng sinh** | **Có, 3 chỗ** | (a) chạm một tranh khóa: mở paywall ngay; (b) chạm dải khóa ở đầu màn: mở paywall; (c) chạm thẻ đợt 2: mở paywall | (a) và (b) `event_collection_strip`; (c) `event_wave2` |
| 5 | Thẻ tranh (Home, Bộ sưu tập) | Chưa chốt | Cùng luật bước 4(a) nếu thẻ là tranh khóa; flow không nêu | `event_collection_strip` |
| 6 | Màn tô (chip "Tranh sự kiện") | Không | — | — |
| 7 | Popup tô xong ("Treo lên cây") | Không; bỏ `event_after_free` khỏi vòng 1 | — | — |
| 8 | Tác phẩm của tôi (menu "Treo lên cây") | Không | — | — |
| 9 | Sheet treo tranh | Không (khóa đăng nhập, không phải paywall) | — | — |
| 10 | Khoảnh khắc của tôi | Không | — | — |
| 11 | Popup huy hiệu | Không; flow hiện dẫn tới Trang IAP, đề xuất bỏ liên kết này | — | — |

**Phần B**

| Thành phần | Paywall | Kích hoạt | `paywall_source` |
|---|---|---|---|
| **Màn cây: chip Premium** | **Có** | Chỉ khi người dùng chạm chip; không hiện tự động; không mở lại trong 24 giờ cùng phiên kể từ lúc thoát | `event_tree_chip` |
| Tab "Cây thông" / "Nổi bật" / "Mới nhất" | Không | — | — |
| Mốc thời gian, Thanh bậc, Bảng các bậc | Không | — | — |
| Quả châu, Thẻ quả châu ("Mọi cách tô bức này" mở Màn tô) | Không; nếu bức đó là tranh khóa thì áp luật bước 4(a) ở Bộ sưu tập | — | — |
| Tranh của tôi, Top quốc gia, Trang lưu trữ | Không | — | — |

**Đường đi qua paywall (đề xuất)**

1. Bộ sưu tập → chạm tranh khóa → paywall tranh khóa → mua: vào Màn tô của chính bức vừa chạm; đóng: về Bộ sưu tập, không mở lại paywall cho bức đó trong cùng phiên.
2. Bộ sưu tập → chạm dải khóa hoặc thẻ đợt 2 → paywall (cùng nội dung với tranh khóa, đổi dòng đầu) → mua hoặc đóng: về Bộ sưu tập.
3. Màn cây → chạm chip Premium → paywall → mua hoặc đóng: về Màn cây.

Tổng cộng 4 chỗ kích hoạt trên 2 màn (Bộ sưu tập, Màn cây) và 3 giá trị `paywall_source`; mọi màn còn lại của A và B không có paywall.

### 1.3 Chốt paywall

| Điểm chạm | Hiện khi | Nội dung đề xuất (EN, VN trong ngoặc) | Thử |
|---|---|---|---|
| Chạm tranh khóa (`event_collection_strip`) | Người dùng chạm một tranh khóa; không hiện khi cuộn | Hero là ảnh tranh vừa chạm, mờ khóa. "Unlock this one — and hang it on the tree" (Mở bức này và treo lên cây). Dòng thu thật ở cỡ rõ | A: tiêu đề gắn bức tranh. B: tiêu đề chung "Hustle off. Cozy on." |
| Chip Premium (`event_tree_chip`) | Chạm chip; không hiện tự động; không mở lại trong 24 giờ cùng phiên kể từ lúc thoát | Bản đầy đủ kèm so sánh gói | Không A/B (lượng nhỏ) |
| Đợt 2 (`event_wave2`) | Chạm thẻ khóa | "Wave 2 is open — 8 new pictures" (Đợt 2 đã mở — 8 tranh mới) | Gộp vào paywall tranh khóa |
| Paywall onboarding (người cài mới từ IMC) | Như hiện nay, 1,5 giây sau onboarding | Bản Giáng sinh "Hustle off. Cozy on." | A/B giao diện thường và Giáng sinh |

Nguyên tắc chung: chỉ gói năm (offer) và gói tháng theo `packages-pricing.md`; gói tuần iOS giữ ẩn (quyết định 29/09/2026); dòng thu thật hiển thị rõ (rủi ro Apple 3.1.2, báo cáo 22/10 mục 5 #1); thiết kế iPad trước, ngang và dọc.

### 1.4 Cần quyết

1. Logic tranh miễn phí và tranh khóa của Bộ sưu tập (flow.html không nêu).
2. Cho thử giao diện Giáng sinh ở paywall onboarding không.
3. Giá gốc $55.99 chưa khớp sổ giá US (ghi 52,99 từ 30/09).

## 2. Chi tiết

### 2.1 Vì sao có từng loại điểm chạm khóa

Flow.html mô tả khóa nhưng không ghi lý do. Phần "Mục đích" dưới đây là suy ra từ flow; phần "Số liệu user" là bằng chứng.

**A. Khóa trả phí (tranh khóa, chip Premium)**

- **Mục đích:** đây là chỗ event kiếm doanh thu; AA bán thuê bao qua khóa tranh và khóa bảng màu.
- **Số liệu user:**
  - Tranh premium hút lượt ngang tranh miễn phí: 39.501 lượt bắt đầu (11.040 user) so với 36.826 (10.929 user), 08/2026.
  - Tranh miễn phí chỉ 30 trên 1.383 tranh (2,2%) nhưng hút 48% lượt tô.
  - Khóa theo vật chiếm 30,5% lượt xem paywall iOS (`premium_pic` 13.074 và `premium_palette` 7.240 trên 66.502 lượt, 23/08–22/09).
  - Người mua quyết định sớm: 70,7% chưa tô bức nào trước khi mua; 63,1% mua ngày tạo tài khoản; 84,0% mua trong 24 giờ đầu.
- **Kết luận:** khóa trả phí hợp lý ở chỗ người dùng chạm vào thứ bị khóa. Không cần chờ họ tô xong.

**B. Khóa thời gian (đợt 2, ngôi sao 24/12, đóng băng 25/12, banner "Mở sau N ngày")**

- **Mục đích:** tạo lý do quay lại theo mốc, không phải để thu tiền.
- **Số liệu user:**
  - 65,3% user cài không có phiên nào trong ngày 1–7; quay lại ngày 1 là 22,9%, ngày 7 là 4,3%.
  - 53,2% user chỉ tô đúng 1 bức rồi dừng.
  - 30,5% hoàn thành 1 tranh trong 24 giờ đầu.
  - Mùa lễ 2025: 71,2% đơn tháng 12 rơi vào 20–31/12 (59 đơn cả tháng, cỡ mẫu nhỏ, 🟡); US iOS `New User Tổng` mỗi ngày từ 14,9 (01–19/12) lên 47,3 (26–31/12).
  - Google Trends US: "christmas coloring pages" đỉnh tuần 10–15/12 và giảm 77–81% trong 25–27/12; "coloring book" đỉnh cuối tháng 12 (🟡, `christmas-season-evidence.md`).
- **Kết luận:** khóa thời gian đúng với vấn đề giữ chân (rời sớm, tô ít). Rủi ro: đóng băng 25/12 xảy ra đúng lúc người mới đến nhiều nhất (mục 2.4).

**C. Khóa đăng nhập (khách chỉ chọn lời ước sẵn)**

- **Mục đích:** viết lời ước tự do là nội dung do người dùng tạo, cần tài khoản để kiểm duyệt và báo cáo; khách vẫn treo được tranh bằng lời có sẵn.
- **Số liệu user:**
  - Tạo nội dung tự do hiện rất ít: ở cộng đồng iOS (30 ngày tới 01/10/2026), 465 user mở màn đăng bài nhưng chỉ 36 user đăng (`community_newpost_scr_view`, `community_newpost_upload`).
  - Tài khoản gắn với mua: 50,0% đơn P2 rơi vào ≤1 giờ kể từ lúc tạo tài khoản.
- **Kết luận:** khóa đăng nhập chạm ít người (chỉ phần muốn tự viết) nên chi phí thấp. Thiếu số: tỷ lệ khách trong người dùng event chưa đo được (cột trạng thái đăng nhập không có trong file hành vi; cần event đăng nhập từ dev).

**D. Khóa tần suất (1 popup sự kiện mỗi ngày, 2 push mỗi ngày)**

- **Mục đích:** tránh làm phiền, vì paywall và popup đã dày.
- **Số liệu user:**
  - iOS, 23/08–29/09: trong 31.108 ngày-user có xem paywall, trung vị 2 lượt; 36,2% có từ 3 lượt trở lên, 14,3% từ 5 lượt trở lên (tối đa 58). User cài 1–6 ngày: 38,2% ngày-user có từ 3 lượt.
  - 41,4% lượt `app_bar` là mở lại trong 1 giây kể từ lúc thoát paywall khác (23/08–29/09).
  - Push: chỉ 1,1% user iOS đã cho phép thông báo và chưa mua mở thông báo trong 7 ngày đầu (n = 4.974).
- **Kết luận:** người dùng đã gặp paywall dày; hạn mức 1 popup mỗi ngày đúng chiều. Hạn mức 2 push mỗi ngày là phù hợp, vì tỷ lệ mở thấp nên không nên tăng tần suất.

### 2.2 Vì sao đặt paywall ở từng điểm

**Bằng chứng nền 1 — người cài mới mua nhiều hơn hẳn người đã dùng** (iOS, lượt xem 23/08–22/09; "mua 7 ngày" là tỷ lệ lượt xem mà cùng user có một lần mua bất kỳ trong 7 ngày kế tiếp)

| Nhóm theo số ngày từ lúc cài | US iOS: lượt xem | US iOS: mua 7 ngày | iOS toàn thị trường: lượt xem | iOS toàn thị trường: mua 7 ngày |
|---|--:|--:|--:|--:|
| Ngày 0 | 6.329 | 6,68% | 19.242 | 4,40% |
| Ngày 1–6 | 9.193 | 9,26% | 30.058 | 5,79% |
| Ngày 7–29 | 2.242 | 1,78% | 7.910 | 1,95% |
| Ngày 30 trở lên | 2.963 | 1,62% | 9.292 | 1,39% |
| Tất cả | 20.727 | 6,57% | 66.502 | 4,32% |

**Bằng chứng nền 2 — khóa theo vật cho kết quả tốt hơn paywall tự bật; xong phiên tô thì gần như không ra đơn**

| `paywall_source` | Lượt xem iOS (US) | Mua 7 ngày iOS (US) | Hành trình lúc xem |
|---|--:|--:|---|
| `premium_pic` (chạm tranh khóa) | 13.074 (4.024) | 4,59% (7,08%) | 68,8% là ngày 0; 33,8% đã tô trong phiên; trung vị 162 giây |
| `premium_palette` (bảng màu khóa) | 7.240 (2.138) | 5,01% (7,58%) | 88,0% đã tô trong phiên; trung vị 459 giây |
| `premium_collection` (khóa ở Bộ sưu tập) | 359 (90) | 8,36% (22,22%) | 98,7% đang ở Bộ sưu tập; mẫu nhỏ (20/90 ở US); 0 mua trong 82 lượt của user cài từ 7 ngày |
| `app_bar` | 2.024 (615) | 13,74% (19,51%) | trung vị 216 giây; nhiều lượt là mở lại trong 1 giây |
| `onboarding` | 10.645 (3.707) | 4,57% (7,26%) | 99,9% chưa tô bao giờ; trung vị 77 giây |
| `app_launch` | 21.358 (6.443) | 2,60% (3,74%) | trung vị 7 giây |
| `after_fm_session` (xong phiên tô) | 343 (70) | 1 mua / 343 (0 / 70) | KB: 1 mua trên 1.306 lượt xem (06/08–04/10, mọi nền tảng) |

Thêm cho `premium_pic`: mua 7 ngày 2,32% khi phiên ≤60 giây (2.672 lượt), 4,06% ở 60–300 giây (5.740), 6,23% ở 300–900 giây (2.055), 6,79% trên 900 giây (2.607). Xem lặp lần 1 đến 5+ cho 4,3% → 4,9% → 4,9% → 6,5% → 5,3%, không thấy giảm nhưng đó là người còn quay lại xem (chọn lọc).

**Quyết định từng điểm và lý do**

| Điểm chạm | Quyết định | Lý do (kèm số) |
|---|---|---|
| Chạm tranh khóa | Đặt, bắt buộc | `premium_pic` 4,59% (US 7,08%), `premium_collection` 8,36% (mẫu nhỏ) cao hơn `app_launch` 1,8–2 lần. Người cài mới mua ở đây nhiều: 4,1% ngày 0, 6,8% ngày 1–6; người cài ≥7 ngày chỉ 0,6–1,2% |
| Chip Premium | Đặt, chỉ khi bấm | Tự bấm cho xác suất mua cao (`app_bar` 13,74%), nhưng 41,4% lượt `app_bar` là mở lại trong 1 giây nên không dùng làm mục tiêu; đặt hạn mức mở lại |
| Dải đầu Bộ sưu tập | Thẻ, không popup | Paywall tự bật (`app_launch`) có 2,60%, thấp nhất nhóm |
| Hết tranh miễn phí / tô xong | Không đặt | `after_fm_session` 1 mua trên 343 lượt; 70,7% mua trước khi tô nên xong phiên không phải lúc mua; đây là lúc thành tựu (treo tranh, chia sẻ) |
| Banner Home, Sheet giới thiệu | Không đặt | Chưa có ý định; Sheet giới thiệu chặn việc bắt đầu tô trong khi 53,2% chỉ tô 1 bức |
| Màn tô | Không đặt | Không làm gãy lúc tô; bảng màu khóa đã có `premium_palette` |
| Popup huy hiệu, thẻ chia sẻ | Không đặt, bỏ khỏi vòng 1 | Khoảnh khắc chia sẻ; popup huy hiệu không tính vào hạn mức 1 popup mỗi ngày nên dễ xếp chồng khi 36,2% ngày-user đã có từ 3 lượt paywall |
| Đợt 2 | Thẻ khóa, không popup | Chạm thẻ dẫn tới cùng paywall tranh khóa |

### 2.3 Người cài mới từ IMC: thử ở nơi có lượt xem

Paywall sau onboarding phủ 90,5% user cài (từ 11/08), hiện sau 1,5 giây và có 10.645 lượt xem iOS trong 23/08–22/09 (khoảng 350 lượt mỗi ngày). Người cài mới là nhóm mua nhiều nhất (bảng nền 1), và 28,2% đơn đầu xảy ra khi chưa có phiên tô nào. Vì vậy đề xuất thử giao diện Giáng sinh ("Hustle off. Cozy on.", dựng 22/10) ở paywall này thay vì chia nhỏ lượt xem cho các điểm chạm event. Cỡ mẫu: để thấy 4,6% → 6,1% cần khoảng 3.500 lượt mỗi nhánh (power 80%, mức ý nghĩa 5%), tức khoảng 20 ngày ở nhịp hiện tại cho hai nhánh; cài mới từ IMC sẽ rút ngắn.

### 2.4 Cuối mùa: người mới đến khi event đã đóng

Mùa lễ 2025: `New User Tổng` US iOS mỗi ngày tăng từ 14,9 lên 47,3 trong 26–31/12, `User Organic` gấp 4,0 lần (🟡, 59 đơn cả tháng). Event đóng băng từ 25/12 đúng lúc người mới đến nhiều nhất. Người mới đi theo luồng cài mới nên paywall onboarding là nơi chốt đơn; giữ giao diện Giáng sinh ở đó tới hết tháng nếu mục 2.3 cho kết quả tốt. Trang lưu trữ dùng paywall thường.

## 3. Ghi chú

**Cách đọc số**
- "Mua 7 ngày" gồm mọi lần mua của user trong 7 ngày, không riêng sản phẩm hay nguồn của lượt xem. Dùng để so các nhóm, không phải CR của một paywall; khác cách tính của `paywall-conversion.md` (lượt mua trên lượt xem theo nguồn; US iOS 06/08–04/10: `premium_pic` 0,43%, `onboarding` 0,56%).
- Mọi số theo nguồn là quan sát: người tới từ mỗi nguồn là nhóm khác nhau, nên không chứng minh paywall tốt hơn mà chỉ cho biết ở đâu người dùng sẵn sàng mua.
- Số hành vi hành trình (65,3%, 22,9%, 4,3%, 70,7%, 63,1%, 84,0%, 28,2%, 1,1%) trích nguyên văn từ báo cáo onboarding-segment (đã qua The Evil) và báo cáo gu tranh (chưa qua phản biện); không tính lại. Các số theo tenure, theo nguồn, theo độ sâu phiên và ngày-user tính lại từ file `paywall_prepath_features`.
- Số mùa lễ 2025 chỉ có 59 đơn; số khảo sát và Google Trends ở `christmas-season-evidence.md` là 🟡.
- Số cộng đồng (465 và 36 user) từ bảng `ga4_event_inventory` 30 ngày tới 01/10/2026; là analog của "tạo nội dung", không phải số của event.

**Giới hạn**
- Chưa có số của paywall event nào; spec ở mục 1.3 là đề xuất chưa kiểm bằng dữ liệu event.
- Chưa đo được tỷ lệ khách (chưa đăng nhập) trong người dùng event, và tỷ trọng người cài ≥7 ngày trong người chạm event.
- Không có skill `paywall-upgrade-cro` trên đĩa và không có `feature-gating.md` của AA; bản đồ khóa ghép từ flow.html và `event-tracking.md`.

**Tracking cần thêm (cho dev):** 3 giá trị `paywall_source` event đã nêu ở mục 1.2 và 1.3; gửi `event_id` và `locked_picture_id` trong `paywall_scr_view`; gửi `days_since_install` hoặc nhóm tenure; event đăng nhập từ Sheet treo tranh.

**Việc trước khi chốt:** (1) lấy logic tranh miễn phí và tranh khóa từ Product để đếm số tranh khóa người dùng sẽ thấy; (2) đối chiếu nhóm "đã dùng ≥7 ngày" với số người dùng hoạt động tháng 11 (retention theo tuần ở `Raw Data/GA4/weekly/`).

**Khi event chạy:** đọc 3 ngày đầu để kiểm tracking (3 giá trị `event_*` xuất hiện, tách được theo nhóm tenure); đến ngày thứ 7 so mua 7 ngày của người chạm tranh khóa event với `premium_pic` cùng kỳ, theo từng nhóm tenure; mẫu nhỏ hơn mục 2.3 thì chỉ đọc chiều.

**Câu hỏi mở**

| # | Câu hỏi | Cần từ ai / nguồn nào |
|---|---|---|
| 1 | Bộ sưu tập: số tranh miễn phí, tranh khóa trong 2 bộ × 8 tranh | Product / Design |
| 2 | Được thử giao diện Giáng sinh ở paywall onboarding không | Leader MKT - LuongTD, Product |
| 3 | $55.99 có phải giá thật năm thứ hai ở US (sổ giá ghi 52,99) | Xác nhận trên App Store Connect |
| 4 | Event có hiện ngoài US không (hiện giả định chỉ US) | Leader MKT |
| 5 | Mốc hết hạn offer theo giờ thiết bị hay giờ cố định | Dev |
| 6 | Ngày bắt đầu chạy event và nội dung IMC trong `plan_q4_2026` (Sheet live, chưa đọc) | Sheet `10O_b3GFU3CrbavyQqKfM05CmYGmGQoC-zTJbw7Z0xIk` |
