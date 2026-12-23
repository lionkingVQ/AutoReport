# Review trang Social Analytics (social.eup.ai/analytics): đủ chưa, thiếu gì, lỗi UX/UI

**Ngày review:** 12/10/2026 · **Người review:** Claude (theo yêu cầu Brian) · **Khung đánh giá:** skill `social-channel-audit` (D1–D10) + `social-content-strategy` (Objective → Research → Insight → Content System → Tracking)
**Phạm vi đã xem:** Tổng quan · Nội dung & Định dạng · Thời điểm & Nhịp đăng · Vòng đời & Tốc độ · Insight & Bình luận · Tăng trưởng & Hiệu quả · Quảng cáo vs Organic · Nhóm theo dõi (cửa sổ 30 ngày, bộ lọc mặc định)
**Đối chiếu chiến lược:** [[STRATEGY_4M_2026-2028]] — JLPT là Cash Cow (giữ vững), TOPIK là Growth (scale), HSK là Depth Pilot; ngân sách theo thị trường TW 22% · KR 22% · JP 23%; NSM leading là DAU/MAU.

> Nhãn nguồn: `[DATA]` = số đọc từ dashboard ngày 12/10/2026 · `[INSIGHT]` = nhận định của reviewer · `[ĐỀ XUẤT]` = việc cần làm

---

## 0. Kết luận nhanh

| Câu hỏi | Trả lời ngắn |
|---|---|
| Đủ để **mô tả** thị trường social chưa? | **Gần đủ.** 877 tài khoản, 105 nhóm, 5 nền tảng; có share of voice, nhịp đăng, vòng đời bài, bình luận, quảng cáo. Độ phủ dữ liệu tốt hơn mặt bằng chung. |
| Đủ để **ra quyết định chiến lược** chưa? | **Chưa.** Thiếu 4 lớp: (1) taxonomy nội dung (pillar/angle/format/hook), (2) trục **sản phẩm eUp** và **thị trường khán giả** để nối vào chiến lược 4M, (3) so sánh giữa các kỳ, (4) liên kết với kết quả kinh doanh (install/sub). |
| Số liệu có tin được không? | **Một phần.** Có 5 lỗi phương pháp/dữ liệu làm sai kết luận, nghiêm trọng nhất là **công thức ER trung bình** và **tập đối thủ bị lẫn app không liên quan** (mục 2). |
| UX/UI | Dashboard dạng "kho bảng số": thiếu lớp "so what", disclaimer dài lặp ở mọi trang, hai bảng eUp/đối thủ đặt cạnh nhau khó so, bộ lọc không nhất quán giữa các trang, có widget hỏng (mục 4). |

**Scorecard theo 10 chiều audit (khả năng trang trả lời được chiều đó):**

| Chiều | Điểm | Trạng thái | Ghi chú |
|---|---|---|---|
| D1. Content Mix (pillar) | 1/10 | ❌ | Không có tag pillar/topic |
| D2. Engagement Performance | 5/10 | ⚠️ | Có, nhưng ER trung bình bị kênh nhỏ thổi phồng |
| D3. Format Performance | 6/10 | ⚠️ | Có theo post.type, độ dài video, độ dài caption; taxonomy format chưa chuẩn hoá giữa nền tảng |
| D4. Angle Analysis | 0/10 | ❌ | Không có. Đây là chiều quan trọng nhất của audit |
| D5. Top/Bottom Performer | 4/10 | ⚠️ | Có top tài khoản và top bài; không có bottom; widget "nổ view" hỏng |
| D6. Posting Cadence & Timing | 7/10 | ✅ | Tốt; thiếu múi giờ theo thị trường khán giả |
| D7. Content Quality (hook/CTA) | 0/10 | ❌ | Không có |
| D8. Brand Voice | 0/10 | ❌ | Không có |
| D9. Competitive Benchmark | 6/10 | ⚠️ | Điểm mạnh nhất của trang, nhưng tập đối thủ lẫn tạp và chưa phân tầng |
| D10. Growth Trend MoM/QoQ | 1/10 | ❌ | Lịch sử follower mới 8 ngày; không có so sánh kỳ trước |

---

## 1. Trang đang làm tốt

1. **Minh bạch phương pháp:** mỗi khối đều ghi công thức, cỡ mẫu ("Bài ER"), ngưỡng loại kênh nhỏ, độ tin cậy ("độ tin THẤP"). Hiếm dashboard nội bộ làm được.
2. **Tách quảng cáo khỏi organic** theo mặc định, giúp ER và views không bị bài boost làm loãng.
3. **Chuẩn hoá công bằng ở vài chỗ:** "Bài/tuần/kênh" (so eUp ít kênh với đối thủ nhiều kênh), xếp hạng giờ/thứ theo **trung vị**, ngưỡng ≥1K follower cho bảng tăng trưởng.
4. **Tín hiệu viral so với baseline của chính kênh** (Vòng đời, khối 3): ý tưởng đúng, vì kênh nhỏ bứt phá vẫn lên bảng.
5. **Phân tích bình luận bằng LLM** có cụm chủ đề, câu hỏi lặp lại (ứng viên FAQ), cảnh báo tiêu cực vượt mức nền.

---

## 2. Lỗi phương pháp và dữ liệu (cần sửa trước khi dùng để ra quyết định)

| # | Vấn đề | Bằng chứng `[DATA]` | Hệ quả | `[ĐỀ XUẤT]` |
|---|---|---|---|---|
| 2.1 | **ER = trung bình của tỷ lệ (eng ÷ follower) từng bài** nên kênh vài chục/vài trăm follower kéo vọt trung bình | eUp: ER TB loại "text" 26.74%, "carousel" 25.70%; Thứ 7: ER TB 30.60% nhưng trung vị chỉ 0.031%; ô heatmap cao nhất 205.01% | Kết luận "text/carousel hiệu quả nhất", "caption 0–50 ký tự ER 10.86%" có thể chỉ là hiệu ứng kênh nhỏ | Mặc định dùng **ER có trọng số** (Σ engagement ÷ Σ follower) + **trung vị**; bỏ ER TB khỏi bảng chính. Với TikTok/YouTube/Reels thêm **ER theo view** (đúng chuẩn skill audit) |
| 2.2 | **Tập đối thủ lẫn app/kênh ngoài ngành** | Nhóm "đối thủ trực tiếp" có Happy Color, ibis Paint X, ArtWorkout, Simply Draw, Fabulous, Finch, Mindvalley, RiseGuide; top kênh/bài có Khánh Vy, VTV24; bình luận nhiều nhất là bài của **Happy Color** (465 cmt) | Tổng "Đối thủ 8.5M engagement / 176.7M views", sentiment, top bài đều bị nhiễu | Phân **tầng đối thủ** (mục 3.3); bộ lọc mặc định chỉ lấy ngành học ngôn ngữ; các app ngoài ngành tách thành nhóm "Benchmark sáng tạo" |
| 2.3 | **Tập eUp cũng lẫn** | Hashtag top của eUp là #meup, #dailygrowthtrainer, #phattrienbanthan (app phát triển bản thân); "Anonymous participant" (FB, 75 bài, 0 follower) được tính là eUp và còn kích hoạt cảnh báo tiêu cực 68.3% | ER và hashtag của eUp không phản ánh dòng ngôn ngữ/Migii | Gắn mỗi kênh eUp vào **brand × sản phẩm** (Migii JLPT/TOPIK/HSK, Mazii, HeyJapan, HeyKorea, Hanzii, Todaii, MeUp…); loại hoặc tách "Anonymous participant" (nhiều khả năng là bài trong group bị gán nhầm) |
| 2.4 | **Engagement Facebook bị thiếu do crawl** | Trang Ads: 1.9K/2.5K bài eUp (76%) rơi vào "Không áp dụng", vì "crawl Facebook thường chỉ lấy views, không lấy reaction"; eUp FB 1.2K bài chỉ có 63.3K engagement (~53/bài) | Kết luận "Facebook eUp yếu" có thể sai do thiếu dữ liệu, không phải do hiệu quả kém | Hiện **% bài có đủ engagement** cạnh mỗi số; với kênh của eUp nên kéo bằng **Meta Graph API** (có reach, save, share thật) thay vì crawl |
| 2.5 | **Nhãn quảng cáo bắt nhầm bài thiếu dữ liệu** | 8 bài NHK WORLD (YouTube) bị gắn "quảng cáo" với engagement = 0, nhiều khả năng do crawler không lấy được engagement | Loại nhầm bài organic khỏi số mặc định | Bài có engagement = 0 đúng bằng 0 → đưa vào "Không áp dụng"; đối chiếu thêm Meta Ad Library / TikTok Creative Center |
| 2.6 | **Widget "Nội dung đang nổ view" hỏng** | Cột Δ gần đây = 0 ở toàn bộ 20 dòng; bảng thực chất xếp theo engagement tích luỹ, nên Duolingo chiếm gần hết | Người xem tưởng đây là trend mới, thực ra là bảng top tổng | Sửa Δ, xếp theo Δ hoặc bội số so với baseline; đổi tên cho khớp (đang ghi "view" nhưng đo engagement) |
| 2.7 | **Dữ liệu chuỗi thời gian còn mỏng** | Follower có 8 ngày lịch sử (TikTok 1 ngày); khoảng một nửa số bài chưa có ngày đăng; vòng đời mới có ~4 ngày đo | Chưa có xu hướng; cửa sổ 7/30/90 ngày gần như trùng nhau | Chạy backfill; cho đến khi đủ 30 ngày thì ẩn hoặc làm mờ lựa chọn 90 ngày |
| 2.8 | **Độ phủ nền tảng bất cân xứng** | eUp **không có kênh YouTube** nào được theo dõi; đối thủ chỉ có 7 kênh IG và 3 kênh Threads | Bảng "Hoạt động theo nền tảng" so hai tập khác nhau. Ví dụ "eUp thắng ở Threads" một phần là do gần như không theo dõi Threads của đối thủ | Hiện số kênh được theo dõi theo nền tảng × bên; bổ sung IG/Threads của đối thủ chính; xác nhận eUp có YouTube hay không |
| 2.9 | **Phân loại ý định bình luận theo từ khoá còn thô** | "where is 5 member" (fan K-pop) bị xếp vào "Ở đâu / địa điểm"; một comment xuất hiện ở 3 cụm (giá, thời gian, khoá học) | Khối pain point chưa dùng được làm insight | Dùng LLM phân loại toàn bộ bình luận (hiện mới chấm 60.7%); mỗi comment một intent chính |
| 2.10 | **Sentiment gộp eUp với đối thủ** | Khối 1 Insight: 17.4% tích cực / 9.4% tiêu cực trên 9,580 comment, không tách bên | Không biết người dùng nghĩ gì về eUp so với đối thủ | Tách eUp và đối thủ, rồi tách tiếp theo brand |

---

## 3. Các góc nhìn còn thiếu để ra quyết định chiến lược

Một dashboard social cạnh tranh phục vụ chiến lược cần trả lời được 5 câu hỏi. Hiện trạng:

| Câu hỏi chiến lược | Hiện trang trả lời được? | Thiếu gì |
|---|---|---|
| **Chơi ở đâu?** (nền tảng × thị trường × sản phẩm) | ⚠️ Nền tảng: có. Thị trường và sản phẩm: không | Trục **thị trường khán giả** và **sản phẩm eUp** |
| **Thắng bằng cách nào?** (pillar/angle/format/hook) | ❌ | **Taxonomy nội dung** |
| **Đầu tư bao nhiêu?** (cadence, số kênh, nguồn lực) | ✅ một phần | Hiệu quả biên: thêm 1 bài/1 kênh được thêm bao nhiêu? |
| **Đối đầu với ai?** | ⚠️ | **Phân tầng đối thủ** và playbook từng tầng |
| **Có hiệu quả không?** (ra install/sub/DAU) | ❌ | **Liên kết funnel** với kết quả kinh doanh |

### 3.1 Trục Sản phẩm eUp (ưu tiên cao nhất, nối thẳng vào chiến lược 4M)
- Bộ lọc **Brand/Sản phẩm eUp**: Migii JLPT · Migii TOPIK · Migii HSK · Mazii · HeyJapan · HeyKorea · Hanzii · Todaii · Khác.
- Lý do: chiến lược tách rõ JLPT = Protect, TOPIK = Scale, HSK = Pilot. Hiện dashboard gộp mọi kênh eUp nên không trả lời được những câu như "social của TOPIK có đang được scale không?" hay "HSK pilot có tín hiệu social không?".
- `[INSIGHT]` Trong top hiệu quả của eUp, kênh Migii TOPIK Threads (6.48%) và Migii JLPT Threads TW (4.86%) đứng cạnh nhiều kênh Todaii. Khi tách được theo sản phẩm, tách luôn **Migii và các app nội bộ cạnh tranh gián tiếp** (Mazii, Todaii), giống cách báo cáo thị phần đang làm.

### 3.2 Trục Thị trường khán giả (country / ngôn ngữ viết)
- Bộ lọc "Ngôn ngữ" hiện là **ngôn ngữ được dạy** (tiếng Nhật, tiếng Hàn…), **không phải thị trường khán giả**. Chiến lược lại phân bổ ngân sách theo TW/KR/JP/ID/TH/VN.
- Cần thêm: thị trường/ngôn ngữ viết của kênh (VN, 繁中-TW, 日本語, 한국어, Bahasa…), và **giờ đăng theo múi giờ thị trường** (hiện tất cả quy về UTC+7). Ví dụ: "khung giờ tốt nhất của đối thủ là 2h–3h" thực chất là giờ US/EU.
- Cho phép xem share of voice theo cặp **thị trường × ngành** (ví dụ "tiếng Nhật tại Đài Loan").

### 3.3 Phân tầng đối thủ
| Tầng | Ví dụ trong dữ liệu | Vai trò khi phân tích |
|---|---|---|
| T1 · App luyện thi cùng ngách | MOJiTest, SuperTest HSK, My TOPIK, TOPIK Writing, 일본어 JLPT 일단공부, Bunpo… (nhiều nhóm mới có 0–1 tài khoản được crawl) | Đối thủ trực tiếp của Migii, cần phủ đủ |
| T2 · App học ngôn ngữ đại trà | Duolingo, HelloChinese, LingoDeer, Teuida, Busuu | Benchmark sáng tạo và format |
| T3 · Creator/KOL dạy ngôn ngữ | Real Real Japan, Nihongo Mantappu, Korean Hamin, Deer Education | Đang chiếm share of voice lớn nhất; là đối tượng để hợp tác (KOL), không chỉ để so sánh |
| T4 · Trung tâm offline/online | Riki, Dũng Mori, Kosei, Zhong Ruan, DOL, ZIM | Đối thủ về ngân sách quảng cáo và mùa thi |
| Ngoài ngành | Happy Color, ibis Paint… | Tách khỏi số tổng |

Thêm **"Đối thủ chính"**: cho phép chọn 3–5 đối thủ để so 1:1 trên cùng chỉ số (dạng radar hoặc bảng), thay vì gộp "eUp vs 877 tài khoản".

### 3.4 Taxonomy nội dung: pillar · topic · angle · format · hook (D1, D4, D7)
- Dùng LLM tag mỗi bài theo bộ nhãn cố định (Learning / Fun-Meme / Culture / Exam-tips / Product / Motivation / Sale; angle: Pain, Relatable, Curiosity, Shock, Transformation, Demo, Trend), kèm **hook dòng đầu/3 giây đầu** và **CTA**.
- Khi có tag sẽ ra được các bảng: pillar mix eUp so với đối thủ, ER theo angle, và "angle đối thủ đang thắng mà eUp chưa làm". Đây là phần biến dữ liệu thành content plan.
- Chuẩn hoá format liên nền tảng: reel (IG/FB), short (YT) và video ngắn (TikTok) gộp thành "Video ngắn <60s". Hiện bảng ER theo loại bài đang trộn nhiều nền tảng.

### 3.5 So sánh theo thời gian và mùa thi (D10)
- Mỗi KPI có **Δ so với kỳ trước** (WoW/MoM), sparkline xu hướng.
- **Lịch thi** đè lên chuỗi thời gian (JLPT T7/T12, TOPIK, HSK, EPS). `[DATA]` Các trung tâm (Riki, Zhong Ruan, ZIM, DOL) đang chiếm phần lớn bài nghi quảng cáo, với thông điệp đếm ngược JLPT 12/2026. Đây là cửa sổ cạnh tranh theo mùa mà dashboard nên làm nổi bật.
- Theo dõi content fatigue theo pillar khi đã có tag.

### 3.6 Liên kết social với kết quả kinh doanh
- Với kênh của eUp: reach, save, share, profile visit, link click lấy qua API (Meta Graph, TikTok Business, YouTube Analytics), không qua crawl.
- UTM/deeplink theo kênh, nối sang GA4/MMP để có **install và trial từ social**. Nếu không có lớp này, mọi quyết định chỉ dừng ở vanity metric.
- `[DATA]` Cụm "Tài khoản / đăng ký / link / tải app" chỉ chiếm 4.1% bình luận, nghĩa là CTA về app trên social đang rất mờ. Đây là KPI nên theo dõi.

### 3.7 Phân rã engagement theo loại
- Hiện engagement = reaction + like + comment + share, **không có save**. Với EdTech, **save** là tín hiệu giá trị học tập, **share** là tín hiệu acquire. Cần tách thành 4 cột.

### 3.8 Lớp insight và đề xuất
- Trang "Executive summary" ở đầu: 3–5 insight tự động (ví dụ "TikTok eUp: views/bài thấp hơn đối thủ 10 lần"), cảnh báo, và đề xuất hành động Scale / Fix / Cut / Test.

---

## 4. UX/UI

| # | Vấn đề | Đề xuất |
|---|---|---|
| 4.1 | **Thiếu lớp "so what"**: trang mở ra là bộ lọc, banner disclaimer dài, rồi 4 thẻ tổng; không có câu trả lời nào được viết sẵn | Thêm hàng insight card trên cùng; thẻ KPI kèm Δ kỳ trước và trạng thái so với benchmark |
| 4.2 | **Disclaimer quảng cáo (3–4 dòng) lặp ở mọi trang**; mô tả phương pháp chiếm nửa màn hình đầu | Thu thành chip "Đã loại 41 bài nghi QC ⓘ" + popover; phần phương pháp gập lại trong "Cách tính" |
| 4.3 | **Thẻ KPI so tổng eUp với tổng 877 tài khoản đối thủ** (672K vs 8.5M) không có ý nghĩa; thẻ Follower lại không có số của đối thủ | Đổi sang chỉ số chuẩn hoá: views/bài, engagement/bài, ER (trọng số), share of voice %, follower growth % |
| 4.4 | **Hai bảng eUp và đối thủ đặt cạnh nhau**, thứ tự dòng khác nhau (eUp xếp IG→Threads→FB→TT, đối thủ TT→YT→IG→FB→Threads), nên mắt phải dò chéo | Một bảng chung: hàng = nền tảng cố định; cột = eUp · Đối thủ · Chênh lệch (×); hoặc grouped bar |
| 4.5 | Khối "Hồ sơ đối thủ" chứa cả bảng eUp; khối thị phần vừa có bar vừa có pie **cho cùng dữ liệu** (pie 9 lát, khó đọc) | Đổi tên khối; bỏ pie, giữ bar ngang có highlight eUp và nhãn % |
| 4.6 | **Bộ lọc không nhất quán**: Tăng trưởng và Ads không có lọc Ngôn ngữ; khối thị phần có selector riêng và bỏ qua bộ lọc chung | Thanh lọc chung, sticky, áp cho mọi khối; khối nào không áp thì hiện rõ badge "không theo bộ lọc" |
| 4.7 | **Thiếu bộ lọc quan trọng**: Brand/Sản phẩm eUp, Thị trường, Tầng đối thủ, Chọn đối thủ cụ thể, so sánh kỳ | Bổ sung (xem mục 3) |
| 4.8 | **Heatmap mỗi bên dùng thang màu riêng** (P90 eUp 4.15% so với đối thủ 1.26%) nên không so trực quan được hai bên | Tuỳ chọn "thang chung"; hoặc heatmap chênh lệch eUp − đối thủ |
| 4.9 | Widget "nổ view" hiển thị Δ = 0 toàn bộ (lỗi), tiêu đề "view" nhưng đo engagement | Sửa hoặc ẩn cho tới khi đủ dữ liệu ngày |
| 4.10 | Bảng nhiều số, tên kênh bị cắt ("Todaii: Easy Japanese - 學…"), chưa thấy link mở bài/kênh gốc | Tooltip tên đầy đủ, icon mở bài gốc, cho xem thumbnail bài trong bảng top |
| 4.11 | Ngôn ngữ giao diện lẫn lộn (Run History, reel/short/link…), post.type để dạng thô | Việt hoá đồng bộ; map post.type sang nhãn format chuẩn |
| 4.12 | CTA "＋ Thêm trang" màu đen to nhất sidebar, nổi hơn cả điều hướng phân tích | Hạ cấp thành nút phụ; ưu tiên thị giác cho điều hướng |
| 4.13 | Badge "6 live · 16 cần kết nối" chưa cho biết thiếu nguồn nào, ảnh hưởng số nào | Click vào ra danh sách connector; gắn cảnh báo độ phủ vào khối bị ảnh hưởng |
| 4.14 | Chưa kiểm tra mobile/dark mode trong phiên này | Cần test riêng |

---

## 5. Insight sơ bộ đọc được từ dữ liệu hiện có (cần kiểm lại sau khi sửa mục 2)

> Mọi số là `[DATA]` cửa sổ 30 ngày tính đến 12/10/2026, mặc định loại bài nghi quảng cáo. Đọc như **giả thuyết**, chưa phải kết luận.

1. **Hai cách tiếp cận đối lập: eUp đi theo "volume × nhiều kênh nhỏ", đối thủ thắng nhờ "ít bài nhưng hit".** eUp có 91 kênh đăng, 2.5K bài, 6.37 bài/tuần/kênh; engagement/bài 279 so với 1.7K của đối thủ; ER_view organic (Σ) 2.87% so với 5.70%. Duolingo chỉ 21 video TikTok đã có 3.2M engagement. `[INSIGHT]` Cần cân nhắc dồn lực vào ít kênh hơn, đầu tư sản xuất nhiều hơn cho mỗi bài.
2. **Lỗ hổng nền tảng:** eUp **không có YouTube** được theo dõi, trong khi YouTube chiếm 85.2M/176.7M (~48%) views của đối thủ. TikTok eUp chỉ có 105 bài, ~4.1K views/video, so với ~40.8K của đối thủ (gấp ~10 lần). Đây là hai kênh mà creator tiếng Nhật/Hàn (Real Real Japan, Nihongo Mantappu, Korean Hamin) đang thống trị.
3. **Vùng trống tiềm năng là Threads**, đặc biệt ở Đài Loan: eUp có 339 bài, 9.4M views, 244K engagement; nhiều kênh Threads TW (Todaii, Migii JLPT TW) nằm trong top hiệu quả. Đối thủ gần như vắng mặt, dù một phần do theo dõi thiếu (mục 2.8). TW là thị trường được tăng ngân sách lên 22% trong chiến lược, nên phát hiện này khớp hướng chiến lược.
4. **Tiếng Nhật: eUp đứng #2 share of voice (21.2% views) chủ yếu nhờ volume** (1.2K bài, ~15K views/bài), trong khi Real Real Japan chiếm 52.1% chỉ với 14 video (~3.2M views/bài). Vị trí #2 này dễ mất nếu giảm volume.
5. **Vòng đời bài ngắn:** 57% engagement đến ngay trong ngày đăng, 95% trong 2 ngày, trung vị bão hoà là 2 ngày, giống nhau ở cả hai bên. Với short-form, cadence đều quan trọng hơn bài lẻ. Phần đuôi dài (evergreen) nằm ở YouTube/search, nơi eUp đang vắng.
6. **Kênh IG ngách theo chủ đề có hiệu quả cao:** Get ready for JLPT (13.57%), Real life Japanese (12.73%), Nihongo Lab (10.28%), đều dưới 2K follower. Đây là giả thuyết "micro-channel theo intent" đáng thử cho TOPIK/HSK.
7. **Mùa thi là cuộc chiến quảng cáo của các trung tâm:** Riki, Zhong Ruan, ZIM, DOL chiếm phần lớn bài nghi QC, thông điệp đếm ngược JLPT 12/2026 / IELTS. Migii có thể chen vào bằng organic "countdown + đề luyện" trong 8 tuần trước kỳ thi.
8. **Bài nhiều bình luận nhất đến từ "comment để nhận tài liệu"** (Ms Hoa, CTI HSK, IELTS Fighter) và giveaway (Duolingo VN). Đây là cơ chế lấy lead và tăng reach mà eUp có thể thử với tài liệu luyện thi.

---

## 6. Lộ trình cải tiến (Priority Matrix)

**🟢 LÀM NGAY (1–2 tuần): sửa độ tin cậy**
1. Đổi ER mặc định sang Σ engagement ÷ Σ follower + trung vị; thêm ER theo view cho video (mục 2.1)
2. Dọn tập đối thủ: tách nhóm ngoài ngành, phân tầng T1–T4; gắn brand × sản phẩm cho kênh eUp; xử lý "Anonymous participant" (2.2, 2.3, 3.3)
3. Sửa widget "nổ view"; tách sentiment eUp và đối thủ; bài engagement = 0 không bị gắn nhãn QC (2.5, 2.6, 2.10)

**🟡 LÊN KẾ HOẠCH (trong tháng): thêm góc nhìn chiến lược**
4. Bộ lọc Sản phẩm eUp + Thị trường khán giả + giờ theo múi giờ thị trường (3.1, 3.2)
5. LLM tag pillar/angle/format/hook cho bài, kèm bảng mix eUp so với đối thủ và "angle đối thủ thắng mà eUp chưa làm" (3.4)
6. Trang Executive summary: KPI chuẩn hoá + Δ kỳ trước + insight cards; một bảng so sánh thống nhất (3.8, 4.1–4.4)

**🔵 QUICK WIN**
7. Gập disclaimer thành chip; bỏ pie; Việt hoá nhãn; tooltip tên đầy đủ + link bài gốc (4.2, 4.5, 4.10, 4.11)

**🟡 DÀI HẠN (quý)**
8. API cho kênh eUp (reach/save/share/watch time) + UTM/deeplink sang GA4/MMP (2.4, 3.6, 3.7)
9. Overlay lịch thi + content fatigue theo pillar khi có ≥3 kỳ (3.5)

**❌ HOÃN**
- Mở rộng thêm nền tảng hoặc thêm đối thủ trước khi dọn tập hiện tại: thêm dữ liệu khi tập còn nhiễu chỉ làm nhiễu thêm.

---

## 7. Câu hỏi cần team xác nhận
1. eUp có kênh YouTube không? Nếu có thì vì sao chưa được theo dõi?
2. Danh sách đối thủ T1 chính thức cho từng sản phẩm Migii (JLPT / TOPIK / HSK) là gì?
3. Mục tiêu chính của social theo từng sản phẩm: Acquire, Engage hay Convert? Câu trả lời quyết định KPI mặc định trên dashboard.
4. Có sẵn UTM/deeplink theo kênh social để nối sang GA4/AppsFlyer chưa?
