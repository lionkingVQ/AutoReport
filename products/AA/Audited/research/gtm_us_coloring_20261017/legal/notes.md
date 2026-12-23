# Nhánh 8 — Ràng buộc nền tảng và pháp lý Mỹ cho app tô màu thuê bao (tình trạng 17/10/2026)

**Lưu ý bắt buộc:** đây là nghiên cứu thông tin bàn giấy từ nguồn công khai, **KHÔNG phải tư vấn pháp lý**. Các mục Vàng/Đỏ và đặc biệt luồng web-to-app, giveaway, SMS, tuyên bố sức khoẻ cần luật sư Mỹ rà soát trước khi chạy.

- Ngày đọc nguồn: 17/10/2026. Cửa sổ quan sát: 18/07–17/10/2026.
- File dữ liệu: `legal_platform_constraints.csv` (31 hàng, 12 cột; cột `date_read` thêm ở cuối để đáp ứng luật "nguồn + ngày đọc" của hợp đồng chung).
- Quy ước màu: **Xanh** = làm được, ít rủi ro · **Vàng** = làm được có điều kiện · **Đỏ** = vùng cấm cứng/rủi ro cao (tránh hoàn toàn; không có nghĩa cả phương pháp bị cấm). Hai hàng Đỏ: (a) mua/seeding review và chỉ báo mạng xã hội giả; (b) hứa trị liệu/giảm triệu chứng bệnh lý.
- Tầng: T1 = bản ghi/trang chính thức của nền tảng, cơ quan, tòa · T3 = bình luận hãng luật, tin báo · T4 = suy luận của tôi (gắn nhãn trong ô). Một số hàng ghi hai tầng (ví dụ `T1+T4`).

## 1. Kết luận theo 6 mục

| Mục | Kết luận (1–2 câu) | Màu | Phương pháp GTM bị ảnh hưởng |
|---|---|---|---|
| (1) FTC: Endorsement Guides, Consumer Reviews Rule, thực thi | Creator/KOL/affiliate làm được nếu có nhãn rõ, hợp đồng, duyệt trước và giám sát; vùng cấm cứng là mua/seeding review, review nội bộ không công bố, mua follower/view (phạt tới $53,088/vi phạm). Thực thi công khai mới dừng ở cảnh báo 10 công ty (22/12/2025), chưa thấy vụ phạt 2026. | Vàng (vùng cấm cứng: Đỏ) | C · E · F · H · J · K (+ A, D ở phần review/bằng chứng xã hội) |
| (2) Tự động gia hạn/huỷ | Quy tắc liên bang click-to-cancel đã bị huỷ (vòng 8, 07/2025) và FTC mới ở bước ANPRM (03/2026), nhưng ROSCA đang được thực thi mạnh kể cả với app nhỏ (Genesis Tech, 06/2026) và luật bang/thành phố dày lên (CA, NY, NYC từ 01/10/2026, Louisiana 2027). Thiết kế một luồng huỷ một bước, cùng kênh, theo chuẩn nghiêm nhất. | Vàng | D (chính) · C · E · G · K; paywall store: A · B |
| (3) Thanh toán ngoài App Store/Play | Ở Mỹ nay hợp lệ: iOS cho nút/link ra web không cần entitlement, hoa hồng link-out hiện thực tế 0% (mức cuối do tòa quận định; Tối cao pháp viện xét kết luận khinh thường tòa); Android có chương trình external content links (thuê bao 10%). Điều kiện cốt lõi: người mua trên web dùng trong app thì app phải có cùng gói IAP (3.1.3(b)). | Vàng | D (chính) · A · K |
| (4) Trẻ em/tuổi | COPPA sửa đổi bắt buộc từ 22/04/2026 và app tô màu dễ bị xem là hút trẻ em, nên giữ định vị người lớn, neutral age screen, không remarketing trẻ dưới 13. Texas SB 2420 đã áp cho tài khoản Apple mới từ 04/06/2026; Utah/Louisiana dời sang 2027, California AB 1043 từ 01/01/2027. | Vàng | A · B · C · E · F · G · H |
| (5) Nền tảng quảng cáo | TikTok Mỹ ổn định về sở hữu (JV 22/01/2026) nhưng hiệu suất có thể dao động và không có nguồn mới 07–10/2026; Apple Ads thêm vị trí trong kết quả tìm kiếm, rủi ro thấp. Copy wellness: không gọi trúng tình trạng người xem (Meta), không định vị trị liệu (TikTok từ 31/08/2026), không hứa kết quả y khoa (FTC). | Vàng (Apple Ads: Xanh; tuyên bố trị liệu: Đỏ) | B (Xanh) · C · E · F · H |
| (6) Giveaway, affiliate, email/SMS | Làm được: giveaway tổng giải không quá $5.000 kèm nhãn và luật chơi, affiliate với nhãn 'Paid link', email theo CAN-SPAM. SMS cần opt-in và vừa có quy tắc thu hồi mới (FCC 26-67, 30/09/2026) nên ưu tiên email/push. | Vàng (email: Xanh) | K · E · H · I · J · D |

## 2. Ma trận phương pháp GTM (A–L) × ràng buộc (màu tổng hợp là suy luận T4 từ các hàng CSV)

| Phương pháp | Ràng buộc chính (hàng CSV) | Màu |
|---|---|---|
| A Store-led | [2] Apple 3.1.2 · [4] xếp hạng tuổi · [4] Kids Category/5.1.4 · [4] Texas · [1] Consumer Reviews Rule (review trên store) | Xanh |
| B Apple Search Ads | [5] Apple Ads · [4] xếp hạng tuổi/Kids Category · [4] Texas | Xanh |
| C Paid creative-led | [5] Meta, TikTok, FTC health claims · [1] Endorsement (partnership/Spark) · [4] COPPA · [2] ROSCA (quảng cáo dùng thử) | Vàng |
| D Web-to-app | [2] ROSCA + luật bang/NYC · [3] Epic v. Apple, 3.1.3(b), chương trình Google · [6] CAN-SPAM | Vàng (cơ hội lớn nhất nhưng nhiều điều kiện nhất) |
| E Creator/UGC | [1] Endorsement, Consumer Reviews · [5] TikTok Branded Content · [4] YouTube MFK, COPPA · [5] health claims | Vàng |
| F IP/cộng tác | [1] Endorsement (nếu trả tiền/đổi quà) · [4] COPPA nếu IP hướng trẻ em · [5] claims | Vàng |
| G Mùa vụ (Black Friday 27/11/2026) | [2] dùng thử/gia hạn tự động, nhắc nhở · chưa kiểm luật giá tham chiếu/khuyến mại | Vàng |
| H Cộng đồng/lan toả | [1] Consumer Reviews · [6] giveaway · [4] COPPA | Vàng |
| I Đối tác hệ sinh thái | [6] affiliate · CAN-SPAM (chịu trách nhiệm khi bên thứ ba gửi thay) | Vàng |
| J PR/earned | [1] Endorsement (hàng/quà tặng cho người review là quan hệ vật chất; phạm vi báo chí độc lập chưa kiểm riêng) · [5] claims | Xanh |
| K Giới thiệu/quà tặng | [6] giveaway NY/FL, Apple 3.1.2/3.2.2, CAN-SPAM, TCPA · [1] Consumer Reviews | Vàng |
| L B2B2C | **Chưa đánh giá** (COPPA trong bối cảnh trường học, luật dữ liệu học sinh chưa kiểm) | n/a |

## 3. Lịch mốc (trong cửa sổ 90 ngày và sắp tới)

| Ngày | Sự kiện |
|---|---|
| 22/07/2026 | Google: chia sẻ danh mục và cửa hàng bên thứ ba ở Mỹ bắt đầu |
| 04/08/2026 | TikTok đăng Branded Content Policy mới (hiệu lực 31/08/2026) |
| 11/08/2026 | Tòa quận bác đề nghị hoãn, sẽ ấn định hoa hồng link-out của Apple (tin báo) |
| 13/08/2026 | Thẩm phán Kagan bác đơn hoãn 26A194 của Apple (docket) |
| 14/09/2026 | Apple nộp brief ở Tối cao pháp viện (docket) |
| 09/2026 | Apple: câu hỏi xếp hạng tuổi về mạng xã hội bắt buộc · TikTok Ads policy Healthcare ghi cập nhật 09/2026 |
| 30/09–01/10/2026 | FCC thông qua/công bố FCC 26-67 · NYC click-to-cancel hiệu lực · Google bắt đầu thu phí giao dịch link-out |
| 13/11/2026 | Hạn brief của Epic ở Tối cao pháp viện (chưa có ngày tranh luận) |
| 27/11/2026 | Black Friday |
| 01/12/2026 | Google: hạn báo cáo lượt tải và nộp phí tải (link-out) |
| 01/01/2027 | Louisiana Click-to-Cancel · California AB 1043 · Alabama (dự kiến, chưa kiểm) |
| 31/01/2027 | Ngày hoãn cũ của điều khoản thu hồi đồng ý TCPA 64.1200(a)(10); lệnh FCC 26-67 nói phần sửa đổi sẽ thay ngày này khi có hiệu lực (riêng 'revoke-all' còn nằm trong FNPRM) |
| 06/05/2027 · 01/07/2027 | Utah · Louisiana App Store Accountability (đã bị dời) |

## 4. Checklist tối thiểu trước khi chạy thử (T4 — tổng hợp của tôi, không phải lời khuyên pháp lý)

1. Paywall/checkout web: nêu giá, gia hạn tự động và ngày tính phí đầu tiên trước nút trả tiền; ghi lại bằng chứng đồng ý.
2. Huỷ một bước, cùng kênh với lúc đăng ký (không bắt gọi/chat/giải thích lý do); gửi nhắc gia hạn và biên nhận.
3. Nếu bán trên web: giữ cùng gói dưới dạng IAP trong app (3.1.3(b)); chuẩn bị kịch bản hoa hồng link-out 0% đến mức tòa duyệt.
4. Brief creator: nhãn rõ ngay đầu, bật toggle thương mại TikTok, cấm từ 'chữa/trị', duyệt trước và giám sát; không đổi quà lấy review tích cực.
5. Định vị người lớn ở listing/ASO/creative; trả lời đúng bộ câu hỏi xếp hạng tuổi; age screen trung lập; không remarketing trẻ dưới 13.
6. Copy wellness theo lợi ích trải nghiệm (thư giãn, sáng tạo); không gọi trúng tình trạng người xem; không số liệu y khoa.
7. Giveaway: tổng giải không quá $5.000, luật chơi công khai, nhãn nhà tài trợ, không bắt mua để dự thưởng.
8. Email theo CAN-SPAM; tránh SMS khi chưa có opt-in rõ và nhà cung cấp A2P tuân thủ.

## 5. Phương pháp, nguồn, tầng

- Quy trình: WebSearch để định vị trang chính thức → WebFetch mở trang gốc, trích có chủ đích (ngày, trạng thái, điều kiện) → ghi hàng CSV với tầng và độ tin. Số liệu pháp lý chỉ lấy từ nguồn đã mở; chỗ không mở được ghi rõ "đọc qua trích đoạn tìm kiếm".
- **Đã mở trang gốc (T1):** FTC (FAQ Endorsement Guides; thông cáo 22/12/2025; thông cáo ANPRM 11/03/2026; thông cáo Genesis Tech 17/06/2026; blog Chegg; CAN-SPAM guide; COPPA FAQ; thông cáo COPPA 16/01/2025; Health Products Compliance Guidance); Apple Developer (App Review Guidelines; danh sách tin 2026; thông báo Texas 03/06/2026; thông báo xếp hạng tuổi 24/07/2025); Apple Ads (News, Help 'Search Results'); Google (Play Console Help 16470497, 15582165, 9900533, 9858738; Android Developers Blog 24/06/2026); Meta Transparency Center (Health and Wellness; Personal Attributes); TikTok (Branded Content Policy; Ads Healthcare policy); YouTube Help (Made for Kids); docket Tối cao pháp viện 25-1311; hồ sơ tòa N.D. Cal. (Notice of Withdrawal, Dkt. 824); FCC 26-67 (đọc nội dung PDF).
- **Đọc qua trích đoạn tìm kiếm (chưa mở trang gốc; độ tin tối đa Trung bình):** vụ Amazon $2,5 tỷ và JustAnswer (chỉ tiêu đề/tóm tắt); Connecticut click-to-cancel; California ARL (KTS Law); New York ARL (Ashurst Perkins Coie); Utah HB 498 (JD Supra); California AB 1043 (Hunton, TrueVault); bài đăng TikTok Newsroom và tin AP/WTOP về JV; Meta Pages policy (giveaway); luật NY GBL 369-e và Florida 849.094; phán quyết vòng 8 (07/2025) và vòng 11 (01/2025); ngày hiệu lực Endorsement Guides (26/07/2023, theo trang FTC legal library); dòng ngày tuân thủ COPPA (trích Federal Register).
- **Nguồn thứ cấp đã mở (T3):** Fenwick, MacRumors, Courthouse News, Pearl Cohen, Alston & Bird, Kelley Drye, PPC Land, openclassactions.com (chỉ đối chiếu).
- Tôi không dùng Sensor Tower/AppTweak và không đọc dữ liệu AA; nhánh này không cần.

## 6. Bản đồ năng lực

**Chạy được:** WebSearch/WebFetch trên các trang chính thức kể trên; đọc PDF nén bằng thư viện `pypdf` có sẵn (`python -I`) khi WebFetch không đọc được (FCC 26-67, Notice of Withdrawal).

**Chặn vì (lỗi nguyên văn rút gọn) — đã đi đường khác:**
- eCFR và Federal Register: WebFetch nhận `302 Found` sang `unblock.federalregister.gov` (cổng chống bot). Không theo vì URL do máy chủ cấp, chưa xác minh. Đường khác: trang FTC legal library, thông cáo FTC, trích đoạn tìm kiếm.
- WebSearch với `reuters.com`/`apnews.com`: "The following domains are not accessible to our user agent" → bỏ hai domain này.
- `help.instagram.com/179379842258130` (Instagram Promotion Guidelines): chỉ trả khung "Help Center" trống (nội dung dựng bằng JS); đã thử thêm một tìm kiếm Meta policy → chỉ ra chính sách Pages. Hàng giveaway ghi rõ giới hạn này.
- `wiley.law` alert: "Command failed with no output" → thay bằng Alston & Bird.
- WebFetch cắt nội dung ở ~100.000 ký tự: Apple Guidelines (đọc 100.000/112.273), tin Apple Developer (100.000/168.709, mục 2026 nằm ở đầu), FTC FAQ (100.000/108.508; phần AI/virtual influencer chưa đọc), FTC Health guidance (100.000/128.229), TikTok Ads policy (100.000/119.196; mục riêng cho Mỹ có thể nằm ở phần chưa đọc).

**Chưa thử vì:** trình duyệt tự động (Instagram/TikTok policy, Federal Register) vì đã có nguồn thay thế đủ cho kết luận; công cụ trong `scripts/` và `tools/` vì brief nhánh này là nghiên cứu bàn giấy và sổ công cụ không có công cụ pháp lý.

## 7. Caveat, mâu thuẫn nguồn, giới hạn

1. **Epic v. Google:** trang Play Console Help còn nêu thoả thuận 04/03/2026 mà không ghi việc rút; hồ sơ tòa (Dkt. 824, 14/07/2026) xác nhận hai bên đã rút đề nghị sửa lệnh và Google tiếp tục tuân thủ lệnh vĩnh viễn → dùng hồ sơ tòa (T1).
2. **Apple hoa hồng link-out hiện tại:** không có văn bản chính thức ghi "hiện 0%". Kết luận dựa trên lệnh 2025 + Guidelines hiện hành (không cần entitlement) + Apple Developer News 2026 không có thông báo thu phí ở Mỹ + tin Courthouse News (T3/T4). Mức cuối do tòa quận định, chưa có.
3. **Utah:** hai ngày (06/05/2027 và 07/05/2027) xuất hiện trong cùng một bài; ghi 06/05/2027, chưa kiểm văn bản luật.
4. **Louisiana có hai luật khác nhau:** HB 977 (dời App Store Accountability Act sang 01/07/2027) và HB 750 (Click-to-Cancel Act, tuân thủ 01/01/2027); một nguồn gọi nhầm số HB 570. Chưa mở văn bản luật.
5. **Apple Ads:** ngày triển khai cho thị trường Mỹ chưa được nguồn Apple nêu; PPC Land chỉ nêu UK 03/03/2026, Japan sau đó, các thị trường còn lại tới cuối 03/2026 và yêu cầu iOS/iPadOS 26.2+.
6. **Phí Google:** bảng phí trên trang Help lệch cột; các con số dùng đã đối chiếu với blog 24/06/2026 (thuê bao 10%).
7. **Mức phạt:** $53,088 là con số FTC nêu tháng 12/2025 và trên trang CAN-SPAM; mức điều chỉnh lạm phát 2026 chưa tìm thấy.
8. **NY ARL, CA ARL, CT, CA AB 1043, Utah:** chỉ nguồn thứ cấp, chưa mở văn bản luật; cần luật sư xác nhận ngày hiệu lực và phạm vi áp dụng theo nơi cư trú của người tiêu dùng.
9. **Không thấy ≠ không có:** NPRM click-to-cancel sau ANPRM, vụ phạt Consumer Review Rule 2026, thay đổi TikTok 07–10/2026 là các kết quả "không tìm thấy" trong lượt tìm này.
10. **Courthouse News (11/08/2026):** phần đầu trang hiển thị ngày cache 23/04/2025; dùng ngày ghi ở byline.
11. **Tiêu chí COPPA:** FAQ của FTC cho biết app đối tượng chung có nghệ thuật dễ thương vẫn có thể không bị coi là nhắm trẻ em, nhưng không yếu tố nào quyết định; đây là đánh giá theo tổng thể, nên mức Vàng giữ nguyên và chuyển Đỏ nếu bị coi là nhắm trẻ em.

## 8. Bất thường (nội dung giống chỉ thị / đáng ngờ)

- Khi eCFR/Federal Register chuyển hướng, công cụ WebFetch in dòng yêu cầu "gọi lại WebFetch với URL chuyển hướng". Đó là thông báo của công cụ về chuyển hướng do máy chủ cấp, không phải chỉ thị từ người dùng; tôi không theo.
- Một loạt kết quả từ cùng một blog kế toán (beancount.io, nhiều bản ngôn ngữ) khẳng định FTC đã chuyển sang consent order cho creator mà không dẫn vụ nào; loại khỏi bằng chứng.
- Kết quả tìm kiếm ghi một mục tin Apple Ads là "682 ngày tuổi" mâu thuẫn với ngày 17/12/2025 trên chính trang Apple Ads; bỏ qua.
- Không thấy câu lệnh nào nhúng trong nội dung web nhắm vào tôi.

## 9. CẦN EXPORT TAY / việc cần kiểm tay

- **Export tay từ Sensor Tower/AppTweak: không có** (nhánh pháp lý không dùng hai nguồn này).
- Việc người hoặc luật sư cần kiểm trực tiếp ở nguồn gốc: (a) Federal Register/FTC có NPRM negative option sau ANPRM chưa; (b) docket N.D. Cal. Epic v. Apple về mức hoa hồng link-out; (c) docket Epic v. Google sau 16/07/2026; (d) ngày đăng Federal Register của FCC 26-67 (quyết định ngày hiệu lực); (e) văn bản luật gốc: California ARL, NY GBL 527/527-a, quy tắc NYC DCWP, Louisiana HB 750/HB 977, Utah HB 498, Alabama; (f) Fifth Circuit/N.D. Tex. về SB 2420; (g) Instagram Promotion Guidelines; (h) mục Mỹ của TikTok Ads Healthcare policy; (i) mức phạt dân sự điều chỉnh lạm phát 2026.

## 10. Chưa phủ (ngoài danh sách brief, chưa kiểm)

Luật quyền riêng tư bang (CCPA/CPRA, luật dữ liệu sức khoẻ như Washington MHMDA) và theo dõi pixel của luồng web-to-app; ATT/SKAN/AdAttributionKit; thuế bán hàng trên web checkout và hoàn tiền; Google Play Families policy; luật giá tham chiếu/khuyến mại cho Black Friday; COPPA/FERPA trong bối cảnh trường học (phương pháp L); luật khuyến mại cấp bang ngoài NY/FL/RI; quy định contest riêng của TikTok.

## 11. Số lệnh gọi

Khoảng 90 lệnh gọi công cụ trong khoảng 19 vòng song song, vượt mốc mềm ~50 vì brief yêu cầu kiểm 6 mục tại nguồn gốc (mỗi trang phải mở riêng, nhiều trang dài, nhiều nguồn mâu thuẫn). Không lặp truy vấn; các lệnh lặp lại cùng URL chỉ để đọc phần khác của trang hoặc đọc PDF nén.
