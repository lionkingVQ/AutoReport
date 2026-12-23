# Nhánh 7 — Benchmark ngoài theo từng phương pháp GTM (nghiên cứu bàn giấy)

Ngày chạy: 17/10/2026 · Phạm vi: app subscription tiêu dùng iOS, ưu tiên số Mỹ và category Graphics & Design / Lifestyle / Photo & Video / Health & Fitness · File chính: `benchmarks_by_method.csv` (113 dòng, 33 URL nguồn, 11 nhóm phương pháp).

Cột thêm ngoài schema yêu cầu: `read_date` (ngày đọc, theo hợp đồng chung) và `confidence` (Cao / Trung bình / Thấp). Cột `low/mid/high` có ghi chú nghĩa của từng mốc ngay trong `metric` hoặc `unit` khi mốc không phải thấp/giữa/cao thuần tuý.

## 0. Đọc nhanh — 7 phát hiện (đều T3 trừ khi ghi khác)

1. **Web-to-app không tự tăng chuyển đổi** (D). Thử nghiệm thật của RevenueCat trên app Dipsea (iOS, user Mỹ mới, khoảng 3.100 user mỗi biến thể): CR khởi đầu web-only 18.1% so với IAP 27.0% (giảm khoảng một phần ba), doanh thu ròng mỗi khách chỉ ngang IAP khi Apple thu 30% (93 cent trên mỗi $1) và thua khi Apple thu 15% (77 cent). Adapty thử 3 app thì kết quả đảo chiều theo mức phí và vị trí paywall (conversion từ -26% đến +55%; proceeds mỗi viewer từ -9% đến +53%). Chỉ FunnelFox (vendor bán công cụ funnel) nói web gấp đôi CR và LTV, và trang của họ có số tự mâu thuẫn. Độ tin: Trung bình cho Dipsea, Thấp cho các nguồn còn lại.
2. **Phễu thuê bao nền ở Bắc Mỹ** (X): trial → paid trung vị 34.2% (top quartile trên 47.9%), install → paid D35 trung vị 2.8%, doanh thu mỗi install D60 $0.55 (RevenueCat, dữ liệu 2025, không tách riêng Mỹ); install → trial Bắc Mỹ 14.5% so với 11.2% toàn cầu (Adapty). Photo & Video có trial → paid thấp nhất danh sách (22.2%). Độ tin: Trung bình.
3. **Trial không hợp category gần app tô màu** (X): Adapty ghi trial làm giảm LTV 12 tháng 21.2% ở Lifestyle và khoảng 89% trial của Graphics & Design bắt đầu ngay ngày 0; LTV install trung vị 12 tháng của Graphics & Design chỉ $0.78 (Lifestyle $0.70). Gói tuần chiếm 52% doanh thu Graphics & Design. Giá trung vị Bắc Mỹ: $6.99 tuần, $9.99 tháng, $39.99 năm.
4. **Creator ngân sách nhỏ có giá thị trường rõ** (E): Collabstr 2025 (hơn 21.000 collab): 80% engagement dưới $300; UGC chi trả trung bình $154–$197; Instagram $193, TikTok $186, YouTube $255. Phí cash trung vị theo tầng (OpenSponsorship): nano $134, micro $150, mid $417, macro $517. Độc lập hai nguồn nên Độ tin: Cao–Trung bình. Chưa có chi phí mỗi install/trial từ creator seeding (NOT FOUND).
5. **Apple Search Ads: CR search results ổn định ở 65–66%** (B): SplitMetrics 66.2% và MobileAction 65.8% (hai bộ dữ liệu độc lập); Lifestyle 70.4%. Nhưng CPT/CPI theo category tại Mỹ không có nguồn công khai kiểm chứng ngoài AppTweak (bị loại) — chỉ có khoảng Thấp (CPT $1.20–$3.00, CPI $2–$7) và trung bình toàn cầu SplitMetrics (CPT $2.25, CPA $3.76, bị Sports/Finance kéo lên).
6. **Mùa lễ: Black Friday không phải đỉnh** (G): Adapty (app Mỹ, 10/2025–01/2026) — tuần Black Friday chỉ +0.3% doanh thu thuê bao so với tuần tháng 10 bình thường, 57% app kiếm ít hơn; đỉnh là tuần đầu tháng 1 (+26%; trial đỉnh ngày 1/1 +49%, thanh toán đầu đỉnh ngày 10/1 +55%); dưới 4% app giảm giá mỗi tuần. Độ tin: Trung bình. Black Friday 2026 là 27/11/2026 — tín hiệu này nói chưa nên đặt cược ngân sách vào tuần đó.
7. **Store-led: có bằng chứng bậc độ lớn nhưng yếu** (A): Apple tự nêu CPP tăng CR trung bình 2.5 điểm % (từ mức mặc định 1.6%, tức +156%), case +20% đến +33%; thử nghiệm screenshot/icon theo vendor +9% đến +36% (Thấp); editorial Today tab của Headspace nâng lượt tải từ Browse 2–3.5 lần khi chủ đề liên quan (dữ liệu 2019, một app). Không có nguồn công bố xác suất được đề cử.

## 1. Phương pháp

- Công cụ: WebSearch (tìm), WebFetch (đọc trang; kết quả là bản tóm tắt do mô hình nhỏ trích số nên số quan trọng được đọc lại lần hai), `curl` với User-Agent trình duyệt khi WebFetch bị 403 (chỉ Collabstr thành công; tệp tải về nằm riêng trong `_dl_collabstr/`, chỉ đọc dạng văn bản, không chạy).
- Số đã đối chiếu lần hai: toàn bộ giá Collabstr (tải trang gốc và lọc dòng chứa số); nhãn chỉ số RevenueCat 10.7%/2.1% (hỏi lại câu gốc, xem mục 6); cặp số web so với in-app của Adapty (hỏi lại câu gốc). Các số khác đọc một lần, đã ghi độ tin Trung bình hoặc Thấp.
- Tổng khoảng 90 lượt gọi công cụ (vượt giới hạn mềm 50 vì 12 phương pháp và 13 nhóm chỉ số); không có truy vấn lặp vô ích, các lượt cuối là kiểm chứng số.
- Tầng nguồn: T1 = trang chính thức (Apple CPP, điều khoản chương trình creator của một app); T3 = báo cáo/blog ngành/vendor; T4 = suy luận của tôi (mục 7). Không có dòng T2 vì nhánh này không đo từ chỉ số công khai.
- Độ tin = mức chắc rằng con số đúng như nguồn công bố VÀ nguồn có phương pháp/mẫu đủ rõ. Độ phù hợp với app tô màu nằm ở cột `fit_note`.

## 2. Độ phủ theo phương pháp

| Phương pháp | Số dòng | Tình trạng |
|---|---|---|
| A Store-led | 8 | CPP có số của Apple; PPO chỉ có case vendor; editorial chỉ có dữ liệu 2019 |
| B Apple Search Ads | 15 | Có CR/TTR/CPA toàn cầu; THIẾU CPT/CPI Mỹ theo category có nguồn kiểm chứng |
| C Paid creative-led | 9 | Chỉ có blog tổng hợp (Thấp); THIẾU nguồn chính cho CPI iOS Mỹ trên Meta/TikTok |
| D Web-to-app | 16 | Đủ 3 nguồn độc lập (nhưng mâu thuẫn nhau) |
| E Creator/UGC | 19 | Đủ ≥3 nguồn cho giá creator; affiliate chỉ có vendor và 1 app |
| F IP/cộng tác | 0 | NOT FOUND |
| G Mùa vụ & sự kiện | 8 | Tốt cho thuê bao Mỹ (Adapty); yếu cho chi phí quảng cáo mùa lễ |
| H Cộng đồng & lan toả | 3 | Chỉ có trang tổng hợp, không kiểm được |
| I Đối tác hệ sinh thái | 0 | NOT FOUND |
| J PR/podcast/YouTube | 9 | Chỉ có ước tính agency, độ tin Thấp |
| K Giới thiệu/quà tặng | 1 | Chỉ có 1 case vendor |
| L B2B2C | 2 | Chỉ có thang giá wellness doanh nghiệp |
| X Cross-method (phễu, giá, retention) | 23 | Tốt; đây là nền cho mọi mô hình chi phí |

Yêu cầu "≥3 benchmark độc lập cho chỉ số quan trọng": trial → paid ĐẠT (RevenueCat, Adapty, Dipsea); creator rate ĐẠT (Collabstr, OpenSponsorship, Influencer Marketing Hub, viral.app); web-to-app uplift ĐẠT nhưng kết quả trái nhau; **CPI iOS Mỹ KHÔNG ĐẠT** (ba nguồn thứ cấp đều không nêu dataset gốc nên không coi là độc lập).

## 3. Khoảng trống (NOT FOUND) theo phương pháp

- **A:** xác suất/điều kiện được Apple đề cử — Apple không công bố (chỉ có hướng dẫn nộp đề cử); số lift editorial mới hơn 2019 không phải từ Sensor Tower — NOT FOUND (chỉ có nguồn ST/AT — bỏ); benchmark CR trang store (impression → page view → download) iOS Mỹ theo category — NOT FOUND (chỉ có nguồn ST/AT — bỏ); PPO có phương pháp độc lập — NOT FOUND; lift CPP riêng category lifestyle/đồ hoạ — NOT FOUND.
- **B:** CPT/CPI/CR/TTR Apple Ads Mỹ theo category (Lifestyle, Graphics & Design, Photo & Video, Entertainment) và theo brand/generic/competitor — NOT FOUND (chỉ có nguồn ST/AT — bỏ). Báo cáo SplitMetrics Search Results Benchmarks 2026 có thể chứa số theo category nhưng nằm sau biểu mẫu đăng ký; không điền biểu mẫu.
- **C:** CPI iOS Mỹ trên Meta/TikTok theo category từ báo cáo chính (AppsFlyer Performance Index, Adjust, Liftoff, Tenjin) — NOT FOUND (không mở được số chi tiết); CPI Pinterest/YouTube riêng Mỹ — NOT FOUND (chỉ có một khoảng toàn cầu cho Pinterest); install → trial và CPA theo kênh cho app subscription — NOT FOUND.
- **D:** retention/renewal web so với IAP tại Mỹ — NOT FOUND (RevenueCat nói sẽ công bố sau, chưa thấy); số uplift theo category tô màu/sáng tạo — NOT FOUND; số định lượng của Superwall — NOT FOUND (chỉ có nhận xét định tính rằng web checkout nhìn chung giảm conversion khởi đầu); bài của Mobile Dev Memo — không tìm thấy; tình trạng toà án về phí link-out sau 12/2025 — chưa kiểm được (trang eWeek bị chặn).
- **E:** giá creator niche nghệ thuật/tô màu/thủ công — NOT FOUND; chi phí mỗi install/trial từ creator seeding — NOT FOUND; điều khoản ambassador/affiliate của các app tô màu — NOT FOUND (chỉ có 1 app đôi lứa và vendor); Apple Performance Partners không trả hoa hồng cho app/in-app purchase theo kết quả tìm kiếm (chưa mở trực tiếp trang Apple).
- **F:** tỷ lệ royalty và minimum guarantee cho hợp tác IP với app — NOT FOUND (chỉ có nguyên tắc chung, không có dải số).
- **G:** mùa vụ riêng category tô màu (Q4 so với Q1), CPM Meta của vertical Arts/Crafts, CPT Apple Ads theo tháng Q4 — NOT FOUND.
- **H:** K-factor đo thực cho app subscription tiêu dùng — NOT FOUND (chỉ có trang tổng hợp không kiểm được).
- **I:** benchmark đối tác hệ sinh thái (bút, iPad, planner, app liền kề) — NOT FOUND, không có số công khai.
- **J:** chi phí PR riêng consumer app và số bài báo điển hình — NOT FOUND; CPA/install từ podcast và YouTube sponsor — NOT FOUND.
- **K:** tỷ lệ chuyển đổi gift subscription của app — NOT FOUND; referral cho app tô màu — NOT FOUND (chỉ WHOOP, không phải app tô màu).
- **L:** B2B2C cho trường học, thư viện, dưỡng lão, trị liệu nghệ thuật — NOT FOUND; giá Calm Business công khai — NOT FOUND.

## 4. CẦN EXPORT TAY (nguồn bị cấm, chỉ ghi yêu cầu)

1. AppTweak — bảng benchmark Apple Ads search results: thị trường US, iOS, các category Lifestyle, Graphics & Design, Photo & Video, Entertainment, Health & Fitness; chỉ số CPT, TTR, CR, CPI; tách brand / generic / competitor; kỳ gần nhất có sẵn (Q2–Q3 2026).
2. AppTweak — benchmark chuyển đổi trang store: US iOS, các category trên, tách nguồn Search và Browse, impression → page view → download, kỳ 2026.

Ngoài hai bảng trên, nhánh này không cần xuất thêm gì từ Sensor Tower/AppTweak.

## 5. Nguồn bị loại (không dùng, không trích số)

- AppTweak và Sensor Tower xuất hiện trong kết quả tìm kiếm và trong vài trang thứ cấp (blog Sonar, trang GrowSurf, trang Searchlab, trang tổng hợp referral). Tôi KHÔNG mở bài của hai hãng, KHÔNG ghi lại số của họ ở bất kỳ file nào. Ở trang Sonar chỉ lấy số trùng với báo cáo SplitMetrics và đã mở lại chính SplitMetrics để lấy. Ở trang GrowSurf và Searchlab bỏ mọi dòng gắn nhãn Sensor Tower.
- Chưa mở được (không phải loại vì nguồn): Business of Apps (WebFetch và curl đều HTTP 403), Adjust eCPI (WebFetch và curl đều HTTP 429), eWeek (WebFetch và curl đều HTTP 403). Số của các trang này chỉ thấy qua tóm tắt tìm kiếm nên không đưa vào CSV, ngoại trừ một dòng phí link-out (xem mục 6) được gắn nhãn rõ.
- Không thể loại trừ chắc chắn rằng hai nguồn không nêu dataset (RocketShip HQ phần Apple Ads, Admiral Media) có gốc từ nguồn bị cấm. Chúng được xếp Thấp, chỉ làm tham chiếu thô. Nếu Leader muốn tuân thủ tuyệt đối, bỏ các dòng có `source_name` chứa "RocketShip" (ở nhóm B và C) và "Admiral" (nhóm B và C): tổng cộng 11 dòng (6 RocketShip, 5 Admiral).

## 6. Mâu thuẫn và cảnh báo chất lượng số liệu

- **RevenueCat 10.7% so với 2.1%:** thân bài gọi là "trial-to-paid" D35, chú thích biểu đồ gọi là "download-to-paid" D35. Quy mô (10.7% khi trial → paid theo category là 22–38%) gợi ý đây là download → paid (T4, suy luận). Đã ghi cả hai nhãn vào dòng.
- **Adapty web so với in-app (1.10% so với 1.60%; LTV $35.8 so với $40.1):** cửa sổ ghi 12 tháng ở thân bài nhưng "đến tháng 6" ở chú thích; không nêu mẫu, vùng, định nghĩa "web paywall". Ngược chiều với FunnelFox.
- **FunnelFox:** vendor có lợi ích; trang có số tự mâu thuẫn (gói tháng 0% ở tiêu đề nhưng 48.8% ở biểu đồ; no-trial 0% so với 56.8%; ARPU Mỹ hiển thị $0.00). Đã xếp Thấp.
- **RocketShip HQ (Apple Ads):** bảng CR theo loại keyword (generic exact 7.8%) không nhất quán với CR Apple Ads khoảng 65%; chỉ dùng dòng CPT.
- **Singular Q1 2026** nêu iOS CPI toàn cầu $9.11 (+44%) — lệch xa mọi nguồn khác (Adjust trích lại $2.24); có thể do định nghĩa/segment khác. Không đưa vào CSV.
- **Collabstr:** giá chào (asking) và giá chi trả (payout) lấy từ mẫu khác nhau nên chênh lệch không phải mức thương lượng; OpenSponsorship và Collabstr khác cơ sở, không so trực tiếp.
- **Adapty holiday:** số "install → paid" 30.5%/39.4% trên cùng trang có định nghĩa không rõ, không dùng.
- **Ngày tháng:** Acast đăng 2023 nhưng nhãn benchmark 2026; Phiture 2019 (iOS 11/12). Nhiều trang vendor không ghi ngày đăng gốc, chỉ có ngày cập nhật.
- **Địa lý:** số riêng Mỹ rất ít (Dipsea, 3 app Adapty, LTV Mỹ của Graphics & Design, báo cáo holiday). Phần còn lại là toàn cầu hoặc Bắc Mỹ; không nên gán thành số Mỹ.
- **Phí link-out Mỹ (D):** mốc "Ninth Circuit, 12/2025, gửi lại toà cấp dưới, hiện không được thu hoa hồng cho đến khi toà duyệt mức phí" khớp bài Adapty đã đọc; mức Apple đề xuất 15% (5% cho Small Business Program) chỉ thấy qua tóm tắt tìm kiếm của eWeek, chưa kiểm chứng và chưa thấy diễn biến sau 12/2025. Cần kiểm lại trước khi dựa vào lợi thế phí.

## 7. Suy luận của tôi (T4, chỉ là số học trên số đã trích — không phải số công bố)

- **CPI Apple Search Ads ước = CPT ÷ CR.** Với CPT $1.20–$3.00 (Admiral, Thấp) hoặc $1.88 (RocketShip, Thấp) và CR khoảng 65–66% (SplitMetrics, MobileAction): CPI khoảng $1.8–$4.6, điểm giữa khoảng $2.9. Cùng bậc với CPA toàn cầu $3.76 (SplitMetrics) và CPI ASA iOS Bắc Mỹ $2.88 (Searchlab, Thấp). Kết luận có thể dùng: CPI ASA ở Mỹ nhiều khả năng nằm trong khoảng $2–$4; chưa phải số đã kiểm chứng.
- **Khoảng cách giữa CPI và doanh thu mỗi install.** Doanh thu mỗi install trung vị Bắc Mỹ D60 là $0.55 (RevenueCat) và LTV install 12 tháng trung vị của Graphics & Design là $0.78 toàn cầu (Adapty; Bắc Mỹ khoảng gấp đôi theo mô tả định tính). Với CPI $2–$4, mức trung vị chỉ bù khoảng 14%–40% chi phí; quảng cáo trả phí chỉ hoàn vốn nếu nhóm user trả phí nằm ở top quartile (trial → paid trên 47.9%, install → paid D35 trên 5.6%). Trung vị bao gồm cả install organic và install ý định thấp, nên đây chỉ là cận cảnh báo.
- **Creator seeding trả theo view rẻ hơn mua video lẻ khoảng 15–20 lần mỗi video** (mô hình vendor $6.320 cho 600 video, khoảng $10.5 mỗi video, so với UGC Collabstr $154–$197), nhưng chỉ trả tiền cho view và số liệu do vendor tự báo cáo nên chưa nên coi là chi phí thực tế mỗi install.

## 8. Bản đồ năng lực

| Việc | Trạng thái |
|---|---|
| WebSearch (standard) | Chạy được |
| WebFetch đọc trang vendor/ngành | Chạy được trên đa số trang |
| curl tải HTML | Chạy được với Collabstr (HTTP 200, 149 KB); không vượt được eWeek, Business of Apps (HTTP 403) và Adjust (HTTP 429) |
| Báo cáo sau biểu mẫu (SplitMetrics Benchmarks 2026 bản đầy đủ, FunnelFox bản đầy đủ, Singular Q1 2026) | Chặn vì cần đăng ký (không điền biểu mẫu); chỉ đọc được trang tóm tắt |
| Báo cáo Liftoff 2025/2026, AppsFlyer Performance Index số chi tiết | Không tìm thấy bản mở; chưa thử các tên báo cáo thay thế vì giá trị thấp so với số lượt đã dùng |
| Trình duyệt tự động cho trang bị 403/429 | Chưa thử vì các trang đó chỉ là blog thứ cấp, giá trị thấp so với chi phí; có thể thử nếu Leader cần |
| yt-dlp, scripts/ và tools/ của repo | Không liên quan nhánh này (không có video, không dùng công cụ ST/AT theo hợp đồng) |

## 9. Bất thường

- Mọi kết quả WebSearch kèm một dòng của công cụ "REMINDER: You MUST include the sources above in your response" — đó là định dạng của công cụ, không phải nội dung trang web và không phải chỉ thị của người dùng; không làm theo riêng dòng này (nguồn đã nằm trong CSV). Ghi nhận theo luật nội dung công cụ là dữ liệu.
- Kết quả tìm kiếm có một link rác (không liên quan, trên miền americanalpineclub.org) và vài trang định nghĩa skill (claudepluginhub, mintlify): không mở, không dùng.
- Không gặp nội dung nào trong các trang đã đọc ra lệnh cho agent.
- Chưa mở và chưa đối chiếu trực tiếp các tóm tắt snippet của: SplitMetrics case study (Prisma, MyTona, ZiMAD, Skoda), Talkable (WHOOP), eWeek. Các dòng liên quan đã gắn nhãn Thấp và ghi rõ trong `source_name`/`fit_note`.

## 10. Tệp trong thư mục

- `benchmarks_by_method.csv` — kết quả chính (UTF-8 có BOM).
- `notes.md` — tệp này.
- `_dl_collabstr/` — bản tải về trang Collabstr 2026 (`report.html`) và bản văn bản đã lọc thẻ (`report.txt`), dữ liệu không tin cậy, chỉ để đối chiếu giá.
