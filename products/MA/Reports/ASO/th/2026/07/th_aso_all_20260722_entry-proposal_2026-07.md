# Đề xuất ASO Entry — Thái Lan (TH) [th]

> **Report Date:** 22/07/2026 | **Period:** Entry (baseline iOS 2025→03/2026 + Android T4-T6/2026)
> **Nguồn:** Research (JTBD/SDT + PMF/HVU) + ASO landscape + audit listing Play live 12/07
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** ua-aso-specialist + researcher (workflow aso-entry-4mkt, 16 agents song song)
> **Yêu cầu bởi:** Leader MKT - LuongTD

> ⚠️ **Trạng thái: DRAFT — chờ Leader duyệt trước khi design/ghi lên store.** Đây là market-entry (listing Play đã live nhưng chưa tối ưu, data mỏng).

---

## A. Baseline & Landscape (hiện trạng)

- ASO score hiện tại: 6/100 — Listing th đã live với 8 screenshot localize tiếng Thái + UI/nghĩa từ điển tiếng Thái hiện rõ trong ảnh (điểm nền tốt cho market-entry). Trừ điểm: (1) JLPT — intent mạnh nhất của user TH đi Nhật (SSW cần N4, JLPT là yêu cầu tuyển dụng) — gần như VẮNG khỏi bộ screenshot, chỉ xuất hiện như filter N5–N1 ở ảnh tin tức (08); (2) hero (ảnh 01) định vị chung chung 'từ điển + học từ + dịch + phát âm', chưa khác biệt vs incumbent từ điển Nhật-Thái nội địa (J-Doradic/JTDic); (3) ảnh 03 lỗi caption trùng (headline = subheadline 'แปลภาษาแม่นยำ'); (4) OCR camera đặt ở vị trí 3 (khá cao) trong khi nội bộ JP cho thấy OCR views thấp → nên là angle phụ; (5) text title/short-description tiếng Thái không có trong file được cấp → phần audit metadata chưa đủ.
- Store CR: iOS 4-source Inst/Impr = 5,86% (15 tháng). Android organic Search CR = 61,26% (T6/2026, ~peer p50 65,55%), Explore 17,84%, Ads/UAC 7,77%. Android Apr–May/2026 (2 tháng): Search 369v/191i CR 51,76%, Explore 930v/87i CR 9,35%, Ads 427v/78i CR 18,27%. TOÀN BỘ số Android là baseline TRƯỚC khi listing tiếng Thái go-live (12/07/2026) → chưa đo được tác động của listing mới.

| Traffic source | Impr | PPV | Install | PPV rate | Install CR |
|--|--|--|--|--|--|
| iOS StoreSearch (15 tháng, 01/2025–03/2026) | 99132 | 4177 | 4552 | 4,21% | 4,59% (Inst/Impr — chuẩn KB). Inst/PPV = 108,98% >100% → bỏ qua PPV làm mẫu số (re-download bỏ PPV, KB §2.1) |
| iOS Browse (15 tháng) | 34386 | 2829 | 432 | 8,23% | 1,26% (Inst/Impr); Inst/PPV 15,27% |
| iOS AppReferrer (15 tháng) | 8372 | 8372 | 3285 | 100% (ASC đếm Impr = PPV cho AppReferrer — artifact, không phải rate thật) | 39,24% (Inst/PPV = Inst/Impr). Spike T9/2025 = 1.081 install (đợt spillover H2/2025) |
| iOS WebReferrer (15 tháng) | 62 | 62 | 56 | 100% (Impr = PPV, volume rất nhỏ 53 ngày có data) | 90,32% — volume quá nhỏ, không diễn giải |
| iOS 4-source TỔNG (15 tháng) | 141952 | 15440 | 8325 | 10,88% | 5,86% (Inst/Impr tổng — khớp brief 8.325 install) |
| Android Search (T6/2026, pre-listing TH) | 0 | 111 | 68 | n/a (Play Console crosstab byCountry không xuất impression; PPV = visitors) | 61,26% (CR visitor→install; peer p50 = 65,55% → sát p50). Cao nhất trong 3 nguồn Android |
| Android Explore (T6/2026, pre-listing TH) | 0 | 213 | 38 | n/a | 17,84% (CR visitor→install; peer p50 = 33,33%) |
| Android Ads/UAC — PAID (T6/2026, pre-listing TH) | 0 | 103 | 8 | n/a | 7,77% (paid UAC, không phải organic — để tách khỏi funnel organic) |

**Keyword strategy:** TOP KEYWORDS + INTENT + GAP (tiếng Thái + English, cho phase viết metadata th — nguồn: WebSearch, directional, CHƯA có search-volume nội bộ):

A. INTENT TRA CỨU / TỪ ĐIỂN (high-intent, incumbent-owned):
- พจนานุกรมญี่ปุ่น · พจนานุกรมญี่ปุ่นไทย · พจนานุกรมญี่ปุ่น-ไทย · ดิกญี่ปุ่น · ดิกญี่ปุ่นไทย ("từ điển Nhật / Nhật-Thái, 'dik' colloquial"). English-in-Thai: "Japanese dictionary". → GAP: J-Doradic + JTDic đang sở hữu; chỉ từ điển, cũ. Mazii chen vào NẾU JA→TH quality verified + thêm value all-in-one.
- แปลภาษาญี่ปุ่น · แปลญี่ปุ่นเป็นไทย · แปลภาษาญี่ปุ่นเป็นไทย ("dịch Nhật→Thái"). English: "translate Japanese". → relevance OCR camera + dịch text.

B. INTENT HỌC (mid-funnel):
- เรียนภาษาญี่ปุ่น · แอพเรียนภาษาญี่ปุ่น · แอปเรียนภาษาญี่ปุ่น ("học/app học tiếng Nhật"). English: "learn Japanese". Đối thủ: Duolingo, MaruMori, LingoDeer.
- คันจิ · ฝึกเขียนคันจิ ("kanji / luyện viết kanji"). → khớp feature luyện viết kanji + bộ thủ.

C. INTENT LUYỆN THI JLPT (MẠNH NHẤT cho TH, under-served ở app localize Thái — ƯU TIÊN):
- JLPT (English acronym dùng phổ biến ở TH) · สอบวัดระดับภาษาญี่ปุ่น ("thi năng lực tiếng Nhật").
- ข้อสอบ JLPT · ข้อสอบเก่า JLPT · ติว JLPT · แนวข้อสอบ JLPT ("đề JLPT / đề cũ / luyện thi") → khớp trực tiếp 100 đề + mock exam N5→N1 của Mazii.
- N5 · N4 · N3 · N2 · N1 (level terms; N4 đặc biệt quan trọng — ngưỡng SSW).
- Driver verify: SSW cần JLPT N4/JFT-Basic; JLPT là yêu cầu tuyển dụng (jobsdb 'JLPT N3 jobs'); du học/XKLĐ Nhật.

GAP TỔNG HỢP (định hướng metadata):
- Metadata th nên phủ ĐỒNG THỜI (1) cụm từ điển incumbent (พจนานุกรมญี่ปุ่นไทย/ดิกญี่ปุ่น) để cạnh tranh J-Doradic/JTDic, VÀ (2) cụm JLPT test-prep (JLPT, ข้อสอบ JLPT, สอบวัดระดับ, N5–N1) — cụm under-served nhất, không incumbent Thái nào sở hữu.
- Neo định vị th = "Từ điển Nhật-Thái + luyện thi JLPT + học tập trong 1 app" (giao điểm trống). Lead JLPT (intent đi-Nhật), từ điển JP-Thai làm anchor thứ 2, OCR/AI làm PHỤ.
- Người dùng TH trộn nhiều English acronym (JLPT, N4, kanji) → dùng cả tiếng Thái + English trong keyword field.
- CẢNH BÁO metadata: claim phụ thuộc chất lượng nghĩa từ điển JA→TH → gắn [CẦN verify Product] trước khi over-promise "từ điển Nhật-Thái đầy đủ nhất".

**Keyword / audit findings:**
- Listing hiện trạng (th, 8 phone screenshots, live 12/07/2026) — narrative đọc từ ảnh: 01 hero 'mazii — พจนานุกรม เรียนคำศัพท์ / แปลภาษา และฝึกอ่านออกเสียง' (từ điển + học từ + dịch + luyện phát âm); 02 'ค้นหาคำศัพท์ ใช้งานออฟไลน์' (tra từ + offline); 03 'แปลภาษาแม่นยำ' (dịch OCR camera — CAPTION TRÙNG headline=subheadline); 04 'รู้จำลายมือ' (viết tay); 05 'บันทึกคำศัพท์ + flashcard/quiz'; 06 'จำคันจิได้ง่าย' (kanji, bộ thủ, luyện viết); 07 'ฝึกสนทนากับ AI' (hội thoại AI); 08 'อ่านข่าวล่าสุด ค้นศัพท์ N5–N1'. UI trong ảnh + nghĩa từ điển hiển thị tiếng Thái → app CÓ localize tiếng Thái (nhưng ảnh marketing ≠ xác nhận độ phủ/chất lượng JA→TH; gắn [CẦN verify Product]).
- GAP lớn nhất của listing: JLPT (100 đề, mock exam N5→N1) — angle mạnh nhất cho user TH hướng đi Nhật (XKLĐ/SSW/du học) — KHÔNG được thể hiện trong hero/screenshot. Verify ngoài: SSW yêu cầu JLPT N4 hoặc JFT-Basic (Đại sứ quán Nhật tại TH); JLPT tổ chức đều đặn ở Bangkok (OJSAT/JEIC); jobsdb TH có category 'JLPT N3 jobs' → JLPT = tiêu chí tuyển dụng. Intent test-prep đang under-served ở app localize tiếng Thái.
- Incumbent từ điển Nhật-Thái nội địa: J-Doradic (được xếp #1 app từ điển Nhật-Thái ở TH, có iOS/Android/web, tra Thái-Nhật-Romaji + dịch câu + phát âm 3 ngôn ngữ) và JTDic (com.jtdic.jtdicapp) — cả hai là SINGLE-PURPOSE (chỉ từ điển), cũ, không có JLPT test-prep / không phải learning suite. Đây là đối thủ trực tiếp cho keyword 'พจนานุกรมญี่ปุ่นไทย / ดิกญี่ปุ่น'.
- Đối thủ learning/JLPT: MaruMori (N5–N1 grammar/kanji/2000 kanji+8000 vocab, tăng qua TikTok UGC ở TH, UI tiếng Anh — KHÔNG localize tiếng Thái), Sottaku (JLPT-focus, có landing tiếng Thái /th), Duolingo (beginner, cap ~N5–N3, không có UI tiếng Thái cho khoá Nhật), Migii JLPT (cùng eUp, JLPT-focus). → Không app nào localize tiếng Thái phủ đủ Dictionary + JLPT + Learning.
- White space cho Mazii (execution-based, không bịa feature gap): giao điểm 'Từ điển Nhật-Thái + luyện thi JLPT + học tập' trong 1 app localize tiếng Thái hiện chưa ai chiếm. Incumbent (J-Doradic/JTDic) = chỉ từ điển; MaruMori/Sottaku = learning/JLPT nhưng UI tiếng Anh. Mazii có thể chiếm giao điểm này NẾU chất lượng từ điển JA→TH cạnh tranh được [CẦN verify Product] + neo mạnh vào JLPT (intent under-served nhất).
- iOS spillover có đợt sóng organic H2/2025 (T8–T12): StoreSearch install nhảy từ ~130/tháng (T1–T7) lên 658 (T8), 725 (T9); AppReferrer spike T9/2025 = 1.081 install (từ baseline ~40–50). Nguồn đợt sóng KHÔNG xác nhận được trong file được cấp — quan sát pattern, không kết luận nguyên nhân.

## B. Positioning angle (đề xuất)

"Trợ thủ chinh phục tiếng Nhật & luyện thi JLPT trong 1 app" — lead bằng JLPT-systematic (hero angle an toàn + đúng nơi WTP), all-in-one convenience làm pillar, từ điển làm anchor NGÔN NGỮ-TRUNG-TÍNH, OCR/du lịch + AI làm angle phụ.

Lý do (research-driven):
1) JLPT là intent mạnh nhất & under-served ở app localize tiếng Thái: ASO landscape keyword_findings xác nhận KHÔNG app nào localize Thái phủ Dictionary+JLPT+Learning; J-Doradic/JTDic/Shirabe là single-purpose dictionary (không có test-prep). Driver verify: SSW yêu cầu JLPT N4/JFT-Basic (ĐSQ Nhật tại TH), jobsdb TH có category "JLPT N3 jobs" → JLPT = tiêu chí tuyển dụng. HVU rank 1 (người đi Nhật làm việc/du học, N3-N1, WTP cao) + rank 2 (SV chuyên ngành + học sinh luyện JLPT N5-N2) cùng nằm ở cụm JLPT.
2) JLPT là mảng Mazii lead được NGAY mà KHÔNG phụ thuộc nghĩa tiếng Thái ([CẦN verify Product] về JP→Thai dictionary) — Mode B PMF opportunity "JLPT có hệ thống là wedge mạnh nhất": đề thi/mock dùng khung Nhật/Anh, an toàn về ngôn ngữ.
3) Differentiation = EXECUTION không phải feature gap: JTDic thực tế đã phủ dict+JLPT+kanji+grammar tiếng Thái nhưng rating thấp (2,8 iOS / 3,5 Android — Mode B C5). Khe hở thật = UX/độ tin cậy/no-ads/đa nền tảng+đồng bộ, KHÔNG phải "app duy nhất có đủ tính năng". AI = feature-parity (đối thủ mạnh cũng có) → không dùng làm điểm khác biệt.
4) Anime/văn hóa (rank 3) là phễu đầu (SDT Autonomy, đọc báo/nội dung Nhật) nuôi qua TikTok UGC — đặt SAU JLPT/all-in-one về ưu tiên metadata.
Brand-safety: angle chỉ xoay quanh mục tiêu học/thi/nghề/sở thích văn hóa — KHÔNG chạm hoàng gia/luật khi quân, Phật giáo, chính trị (áo vàng/đỏ), tôn giáo/LGBTQ+/hôn nhân.

**Target segments:** Rank 1 — Người học hướng công việc/đi Nhật (JLPT N3-N1): ứng viên SSW/TITP, nhân viên công ty Nhật, du học/việc làm. WTP cao (đã quen trả 800-1.000 baht/lượt thi), retention theo chu kỳ 2 kỳ thi/năm. Reach cao qua keyword JLPT (không phụ thuộc nghĩa tiếng Thái)., Rank 2 — Sinh viên chuyên ngành tiếng Nhật + học sinh luyện JLPT nghiêm túc (N5-N2). Nền institutional 194K nằm phần lớn ở đây. Exam-driven, nhạy giá gói tháng; SDT Competence (thấy tiến bộ điểm) + Relatedness (bạn cùng lớp/cộng đồng)., Rank 3 (phễu đầu) — Người tự học vì anime/manga/văn hóa Nhật (trẻ, N5-N4, casual). WTP/retention thấp, reach rẻ qua TikTok UGC (MaruMori là bằng chứng kênh chạy ở TH). Nuôi để chuyển hóa dần sang job JLPT., ANTI-PERSONA (không target làm doanh thu): user free-only thay Google Translate (đẩy rating xuống vì paywall); power-user immersion khóa vào hệ EN (WaniKani) — high WTP nhưng impossible to reach qua kênh Thái.

**Quyết định ngôn ngữ metadata:** Tiếng Thái (native-rewrite, mix English acronym JLPT/N5-N1/kanji). Chọn vì listing th đã live (12/07/2026) + UI/nghĩa hiển thị tiếng Thái trong screenshot + pricing ฿ → metadata phải đồng bộ trải nghiệm in-app và cách search của user TH. CẢNH BÁO: độ phủ/chất lượng nghĩa JA→Thai CHƯA verify → giữ claim từ điển trung tính ('พจนานุกรม', KHÔNG 'ญี่ปุ่น-ไทย đầy đủ') cho tới [CẦN verify Product]; nếu app thực tế thiếu nghĩa Thái, chuyển lead sang thuần JLPT + kanji + OCR.

> ⚠️ **Cần người bản địa soát tiếng Thái trước khi ship.**


## C. Metadata đề xuất

### iOS (App Store)

**Title** (27/30 ký tự)
- Đề xuất A: `Mazii เรียนญี่ปุ่น สอบ JLPT`  
  *EN:* Mazii — learn Japanese, take/prep JLPT
- Keywords: เรียนญี่ปุ่น (learn Japanese), JLPT, สอบ (test/exam)
- Lý do: Algorithm: iOS index nặng title → nhét 2 keyword volume cao nhất non-overlapping (เรียนญี่ปุ่น mid-funnel + JLPT high-intent). User: brand-awareness TH ~0 (Mode B C11) nên vẫn để brand 'Mazii' đầu để nhất quán spillover iOS (~8.325 install/15 tháng đã tồn tại), keyword theo sau. Evidence: JLPT là cụm under-served nhất ở app localize Thái (ASO keyword_strategy_artifact cụm C) + HVU rank 1-2 đều exam-driven.
- Đề xuất B (A/B): `Mazii พจนานุกรมญี่ปุ่น JLPT (gloss: Mazii — Japanese dictionary, JLPT; 27 ký tự) — test cụm từ điển incumbent-owned (พจนานุกรมญี่ปุ่น) cho cohort tra cứu. LƯU Ý [CẦN verify Product]: chỉ là keyword ranking, KHÔNG hàm ý full nghĩa tiếng Thái.`

**Subtitle** (28/30 ký tự)
- Đề xuất A: `ข้อสอบ JLPT N5-N1 + ฝึกคันจิ`  
  *EN:* JLPT tests N5-N1 + kanji practice
- Keywords: ข้อสอบ JLPT (JLPT tests), N5-N1, ฝึกคันจิ (kanji practice)
- Lý do: Algorithm: subtitle cũng được index iOS → bổ sung keyword không lặp title (ข้อสอบ, N5-N1, คันจิ). User: cụ thể hóa lời hứa JLPT bằng cấp độ N5-N1 (khớp intent 100 đề + mock của Mazii). Evidence: N4 là ngưỡng SSW (verify ĐSQ Nhật TH) → N-levels là từ khóa user TH dùng trực tiếp (keyword_strategy_artifact cụm C).
- Đề xuất B (A/B): `ติวสอบ JLPT + พจนานุกรม ออฟไลน์ (gloss: JLPT exam prep + dictionary, offline; ~30 ký tự). LƯU Ý: 'ออฟไลน์/offline' là feature Premium — verify billing trước khi amplify (painpoint Mode A C7).`

**Keyword field (iOS, 100)** (89/100 ký tự)
- Đề xuất A: `พจนานุกรมญี่ปุ่นไทย,ดิกญี่ปุ่น,แปลญี่ปุ่น,สอบวัดระดับ,ข้อสอบ,คันจิ,ญี่ปุ่น,N5,N4,N3,N2,N1`  
  *EN:* JP-Thai dictionary, jp-dict(colloquial), translate Japanese, proficiency test, exam papers, kanji, Japanese, N5-N1
- Keywords: พจนานุกรมญี่ปุ่นไทย, ดิกญี่ปุ่น, แปลญี่ปุ่น, สอบวัดระดับ, ข้อสอบ, คันจิ, N5/N4/N3/N2/N1
- Lý do: Algorithm: iOS keyword field ẩn, không lặp title/subtitle → gom cụm từ điển incumbent-owned (พจนานุกรมญี่ปุ่นไทย/ดิกญี่ปุ่น — cạnh tranh J-Doradic/JTDic) + cụm proficiency/N-levels. User TH trộn English acronym (JLPT/N4) → để cả Thái + Latin. Evidence: keyword_strategy_artifact cụm A (dictionary) + C (JLPT/N-levels). Không dùng space (iOS đếm space là ký tự), phân tách bằng dấu phẩy. [CẦN verify Product] cho cụm từ điển Nhật-Thái: đây là ranking keyword, phần copy hiển thị vẫn giữ neutral.

**Promotional text (170)** (124/170 ký tự)
- Đề xuất A: `ครบในแอปเดียว: ติวสอบ JLPT N5-N1 ข้อสอบจริง 100 ชุด + สอบจำลอง, พจนานุกรม, ฝึกเขียนคันจิ, อ่านข่าวญี่ปุ่น เรียนได้แม้ออฟไลน์`  
  *EN:* All in one app: JLPT prep N5-N1, 100 real test sets + mock exam, dictionary, kanji writing practice, read Japanese news, learn even offline
- Keywords: JLPT, ข้อสอบจริง, สอบจำลอง (mock exam), พจนานุกรม, คันจิ
- Lý do: Algorithm: promo_text KHÔNG index iOS nhưng cập nhật được không cần review → dùng để đẩy JLPT prep theo mùa thi. User: lead con số cụ thể (100 ชุด/mock) làm reason-to-pay cho exam-driven cohort. Evidence: USP #2 (100 đề free 15, mock N5-N1) + Mode B 'framing giá theo chi phí thi'. CHỦ Ý KHÔNG dùng 'no ads' trong promo (painpoint billing Mode A C7); 'ออฟไลน์' giữ nhưng flag verify billing.

**Description outline:**
1) Hook (JLPT + mission): 'พิชิตภาษาญี่ปุ่นและเตรียมสอบ JLPT ไปกับ Mazii' — dẫn bằng JLPT prep (intent mạnh nhất TH). 2) All-in-one bullets: ติวสอบ JLPT N5-N1 (ข้อสอบจริง 100 ชุด free 15 + สอบจำลองเสมือนจริง); พจนานุกรม (neutral — KHÔNG hứa 'ญี่ปุ่น-ไทย đầy đủ' cho tới [CẦN verify Product]); ฝึกเขียนคันจิ; อ่านข่าวญี่ปุ่น; ถ่ายรูปแปล OCR (đặt PHỤ). 3) Vì sao cần: N4 cho SSW/tuyển dụng đi Nhật. 4) Trải nghiệm: ใช้ได้หลายอุปกรณ์ + ซิงก์ข้อมูล (multi-device — điểm yếu incumbent); KHÔNG lead 'ไม่มีโฆษณา' tới khi Product xác nhận billing. 5) CTA: เริ่มฟรีวันนี้. Keyword weave (mật độ vừa): JLPT, ข้อสอบ JLPT, สอบวัดระดับ, เรียนภาษาญี่ปุ่น, คันจิ, N5-N1.


### Android (Google Play)

**Title** (27/30 ký tự)
- Đề xuất A: `Mazii เรียนญี่ปุ่น สอบ JLPT`  
  *EN:* Mazii — learn Japanese, take/prep JLPT
- Keywords: เรียนญี่ปุ่น, JLPT, สอบ
- Lý do: Algorithm: Play title CÓ index (trọng số cao) → 2 keyword volume cao nhất. GIỚI HẠN THẬT = 30 ký tự (KB reference_mazii_aso_copy_facts: 'Play title=30 không 50') — brief ghi 50 là cũ, đã thiết kế cho 30. User: giống iOS để nhất quán brand cross-store. Evidence: keyword_strategy_artifact + HVU exam-driven.
- Đề xuất B (A/B): `Mazii พจนานุกรมญี่ปุ่น JLPT (Japanese dictionary + JLPT; 27 ký tự) — test cụm từ điển incumbent-owned. [CẦN verify Product] nếu muốn nâng 'ญี่ปุ่น-ไทย'.`

**Short description (80, indexed)** (75/80 ký tự)
- Đề xuất A: `ติวสอบ JLPT N5-N1 ข้อสอบจริง + พจนานุกรม ฝึกคันจิ เรียนญี่ปุ่นครบในแอปเดียว`  
  *EN:* JLPT prep N5-N1 real tests + dictionary, kanji practice, learn Japanese all in one app
- Keywords: ติวสอบ JLPT, N5-N1, ข้อสอบจริง, พจนานุกรม, คันจิ, เรียนญี่ปุ่น
- Lý do: Algorithm: Play short_desc (80 ký tự) ĐƯỢC INDEX mạnh → nhồi cụm JLPT (lead) + dictionary neutral + kanji + learn-Japanese trong 1 dòng, không lãng phí ký tự. User: 'ครบในแอปเดียว' truyền all-in-one (differentiation vs single-purpose dict). Evidence: white space giao điểm dict+JLPT+learning (keyword_findings); 'พจนานุกรม' generic (app CÓ dictionary) — KHÔNG dùng 'ญี่ปุ่น-ไทย' để tránh over-promise nghĩa Thái [CẦN verify Product].
- Đề xuất B (A/B): `พจนานุกรมญี่ปุ่น-ไทย + ติวสอบ JLPT N5-N1 ฝึกคันจิ เรียนญี่ปุ่นในแอปเดียว (73 ký tự) — dictionary-forward cho cohort tra cứu. CHỈ dùng SAU khi Product xác nhận độ phủ/chất lượng nghĩa JA→Thai (không thì rủi ro review 1 sao 'không có nghĩa tiếng Thái').`

**Long description outline (density 2-3%):**
Mật độ keyword mục tiêu 2-3% (đừng nhồi). Cấu trúc: [Mở] 1-2 câu mission + JLPT hero ('พิชิตภาษาญี่ปุ่น เตรียมสอบ JLPT อย่างเป็นระบบ'). [Khối 1 — JLPT] ข้อสอบจริง 100 ชุด (free 15) + สอบจำลองเสมือนสอบจริง N5→N1; nêu N4 cho SSW/du học/việc làm ở Nhật. [Khối 2 — all-in-one] พจนานุกรม (neutral) + ฝึกเขียนคันจิ ทีละขีด + บันทึกศัพท์/flashcard + อ่านข่าวญี่ปุ่น + ถ่ายรูปแปล (OCR — 1 dòng phụ, KHÔNG hero). [Khối 3 — trải nghiệm] ใช้ได้ทั้ง Android/iOS/เว็บ, ซิงก์หลายอุปกรณ์ (điểm yếu incumbent); 'ไม่มีโฆษณา/ออฟไลน์' CHỈ đưa vào sau khi Product xác nhận billing (painpoint Mode A/B). [Đóng] CTA เริ่มฟรี + mời cộng đồng học chung (SDT Relatedness cho rank 2). Keyword tự nhiên: JLPT, ข้อสอบ JLPT, สอบวัดระดับภาษาญี่ปุ่น, เรียนภาษาญี่ปุ่น, แอปเรียนภาษาญี่ปุ่น, คันจิ, N5-N1, พจนานุกรม. Rải cụm dictionary incumbent (พจนานุกรมญี่ปุ่นไทย/ดิกญี่ปุ่น) 1-2 lần ở dạng ranking, KHÔNG headline.


## D. Screenshot brief (chưa render — chờ duyệt)


**Frame 1 — CTR Hook (First-3)**  
- Caption: “พิชิตญี่ปุ่น สอบผ่าน JLPT ในแอปเดียว” (*EN:* Conquer Japanese, pass JLPT, all in one app)  
- Màn hình: Home/dashboard tổng: hiển thị các module (ติว JLPT, พจนานุกรม, คันจิ, ข่าว) trong 1 màn  
- Painpoint/lý do: Công cụ phân mảnh (1 app dict + 1 app JLPT + flashcard) — MALL: bundle có perceived value cao hơn — JTBD bundled value + mission 'chinh phục tiếng Nhật'. Lead JLPT (intent mạnh nhất, không phụ thuộc nghĩa Thái) + tín hiệu all-in-one để differentiate vs single-purpose dict incumbent. Là biến của AB test hero (variant B = all-in-one-forward).  
- Ghi chú thiết kế: Headline Thái đậm, sắc nét (render HTML/CSS không dịch máy). Mascot Mazii. Nền phẳng theo brand (grid/comic phẳng, KHÔNG gradient nặng/3D). TUYỆT ĐỐI không hình hoàng gia/chùa/nhà sư/biểu tượng chính trị.

**Frame 2 — Clarity (First-3)**  
- Caption: “ข้อสอบ JLPT จริง N5-N1 กว่า 100 ชุด” (*EN:* Real JLPT tests N5-N1, over 100 sets)  
- Màn hình: Danh sách ngân hàng đề JLPT theo cấp N5→N1 (đề free 15 + khóa)  
- Painpoint/lý do: Cohort đi Nhật cần bằng chứng luyện thi hệ thống; incumbent dict TH không có test-prep — JTBD functional (đậu JLPT → việc/đi Nhật) + SDT Competence (lộ trình N5-N1 rõ). Đây là GAP lớn nhất của listing hiện tại (JLPT gần như vắng khỏi 8 screenshot — ASO aso_score note). P0 recommendation: thêm frame JLPT gần hero.  
- Ghi chú thiết kế: Show rõ badge cấp N5/N4/N3/N2/N1 + con số '100 ชุด'. Số liệu là feature core (không cần verify locale).

**Frame 3 — Differentiation (First-3)**  
- Caption: “สอบจำลอง เสมือนห้องสอบจริง” (*EN:* Mock exam, like a real exam room)  
- Màn hình: Giao diện mock exam: đồng hồ đếm giờ + chấm điểm tự động  
- Painpoint/lý do: User exam-driven cần 'đầu tư cho kết quả' — quen trả 800-1.000 baht/lượt thi thật — Reason-to-pay khác biệt cho HVU rank 1-2; single-purpose dict (J-Doradic/JTDic) KHÔNG có mock exam. Neo tâm lý 'rẻ hơn 1 lượt thi' (Mode B monetization).  
- Ghi chú thiết kế: Nhấn timer + màn kết quả/điểm số để tạo cảm giác 'thi thật'. Không dùng hình ảnh nhạy cảm.

**Frame 4 — Feature depth**  
- Caption: “ค้นศัพท์ญี่ปุ่นเร็ว มีตัวอย่างประโยค” (*EN:* Fast Japanese word lookup with example sentences)  
- Màn hình: Kết quả tra từ điển: từ + cách đọc + ví dụ câu  
- Painpoint/lý do: Job tra cứu đã có incumbent phục vụ bằng nghĩa Thái — Mazii phải chứng minh tốc độ/ví dụ — JTBD functional (tra cứu) — anchor #2. GIỮ NGÔN NGỮ-TRUNG-TÍNH: show tra nhanh + ví dụ, KHÔNG khẳng định 'nghĩa tiếng Thái đầy đủ'. [CẦN verify Product] độ phủ JA→Thai.  
- Ghi chú thiết kế: Nếu ảnh hiển thị nghĩa tiếng Thái → phải là nội dung THẬT trong app đã verify; chưa verify thì show layout tra cứu neutral. Đọc caption bằng mắt có thể lệch nhỏ → native review.

**Frame 5 — Feature depth**  
- Caption: “ฝึกเขียนคันจิ ทีละขีด” (*EN:* Practice writing kanji stroke by stroke)  
- Màn hình: Màn luyện viết kanji: thứ tự nét + bộ thủ  
- Painpoint/lý do: Người học cần nhớ kanji có hệ thống (SDT Competence — thấy tiến bộ) — Khớp keyword คันจิ/ฝึกเขียนคันจิ (cụm B). Feature core không phụ thuộc ngôn ngữ bản địa → an toàn.  
- Ghi chú thiết kế: Animation thứ tự nét (tĩnh trong ảnh). Màu accent theo brand, kỷ luật accent.

**Frame 6 — Feature depth**  
- Caption: “อ่านข่าวญี่ปุ่น เก็บศัพท์ N5-N1” (*EN:* Read Japanese news, collect N5-N1 vocab)  
- Màn hình: Trình đọc báo/tin Nhật + bộ lọc cấp N5-N1 + nút lưu từ  
- Painpoint/lý do: Cohort sở thích/văn hóa muốn 'học thứ mình yêu' (SDT Autonomy) — Điểm tựa cho segment rank 3 (anime/văn hóa) + USP #1 đọc báo. Emotional/social job là điểm vào. Đặt SAU JLPT.  
- Ghi chú thiết kế: Nội dung tin trung tính về văn hóa; TRÁNH chủ đề hoàng gia/chính trị/tôn giáo trong ảnh mẫu.

**Frame 7 — Feature depth (phụ)**  
- Caption: “ถ่ายรูปแปลได้ ตอนไปเที่ยวญี่ปุ่น” (*EN:* Snap to translate when traveling in Japan)  
- Màn hình: Camera OCR quét bảng hiệu/thực đơn → nghĩa  
- Painpoint/lý do: Driver du lịch (khách Thái đi Nhật đông) — đọc bảng hiệu/thực đơn — OCR là angle PHỤ (nội bộ JP: OCR views thấp) → hạ từ vị trí 3 hiện tại xuống đây, KHÔNG hero. JTBD situational.  
- Ghi chú thiết kế: Mẫu quét menu/bảng hiệu generic. TUYỆT ĐỐI không quét biển hiệu đền chùa/hoàng cung/khẩu hiệu chính trị.

**Frame 8 — Social proof + CTA**  
- Caption: “เรียนต่อได้ทุกอุปกรณ์ เริ่มฟรีวันนี้” (*EN:* Continue on any device, start free today)  
- Màn hình: Minh họa đồng bộ đa thiết bị (điện thoại + máy tính + web) + nút CTA + rating/cộng đồng  
- Painpoint/lý do: Incumbent yếu ở đa nền tảng/đồng bộ (JTDic 2,8/3,5); user muốn học liền mạch — Differentiation = execution (đa nền tảng + đồng bộ) — USP #4. CTA 'เริ่มฟรี'. CHỦ Ý: KHÔNG claim 'ไม่มีโฆษณา' ở đây tới khi Product verify billing (painpoint 1-sao 'trả tiền vẫn có ads'). Social proof dùng thận trọng vì base review Thái mỏng (~0).  
- Ghi chú thiết kế: Mockup 3 thiết bị. Nếu chèn rating → chỉ khi có review Thái thật; hiện chưa có → dùng 'community/đồng bộ' thay vì con số rating giả.

## E. A/B test đề xuất

| Test | Variant A | Variant B | Metric | Priority |
|--|--|--|--|--|
| iOS/Android Title — keyword lead | Mazii เรียนญี่ปุ่น สอบ JLPT (learn-Japanese + JLPT forward) | Mazii พจนานุกรมญี่ปุ่น JLPT (dictionary keyword forward) | Ranking cụm keyword (JLPT vs พจนานุกรม) + tap-through/impression→PPV + install CR | P0 |
| iOS Subtitle / Android short_desc — angle chính | JLPT tests N5-N1 + kanji (ข้อสอบ JLPT N5-N1 + ฝึกคันจิ) | JLPT prep + dictionary offline (ติวสอบ JLPT + พจนานุกรม ออฟไลน์) | PPV→Install CR (Play Store Listing Experiment; iOS PPO). Variant B chỉ chạy sau khi verify billing (offline=Premium) | P1 |
| First screenshot (hero) — hook chính | JLPT-forward: 'พิชิตญี่ปุ่น สอบผ่าน JLPT ในแอปเดียว' | All-in-one-forward: 'ทุกอย่างเพื่อเรียนญี่ปุ่น ในแอปเดียว' (everything to learn Japanese in one app) | Tap-through + PPV→Install CR (iOS Product Page Optimization / Play Store Listing Experiment) | P0 |

## F. Recommendations nâng cấp listing (từ landscape)

| Priority | Action | Target metric | Timeline |
|--|--|--|--|
| P0 | Thêm 1 screenshot JLPT ở vị trí gần hero (pos 2–3): 'ติวสอบ JLPT N5–N1 / ข้อสอบจริง + mock exam' — angle mạnh nhất cho user TH đi Nhật (SSW cần N4, JLPT = yêu cầu tuyển dụng). Hiện JLPT gần như vắng khỏi bộ 8 screenshot. Claim '100 đề / mock N5–N1' là feature core đã có (không cần verify locale). | StoreSearch/Android Search install CR + ranking keyword 'JLPT / สอบวัดระดับ / ข้อสอบ JLPT' | Tuần 1–2 (P0) |
| P0 | Sửa lỗi caption trùng ở screenshot 03 (headline = subheadline đều 'แปลภาษาแม่นยำ'). Viết lại subheadline bổ sung thông tin (vd 'ถ่ายรูป/ลายมือ ก็แปลได้' — OCR camera + viết tay) để không phí 1 dòng caption. | PPV→Install CR (Play organic Search) | Tuần 1 (P0) |
| P0 | Rà + bổ sung keyword vào Play title/short description/long description tiếng Thái: phủ ĐỒNG THỜI cụm từ điển incumbent (พจนานุกรมญี่ปุ่นไทย, ดิกญี่ปุ่น) + cụm JLPT test-prep (JLPT, ข้อสอบ JLPT, N5–N1). [CẦN verify metadata] — text title/short-desc th KHÔNG có trong file được cấp, cần lấy bản live trước khi sửa. | Search visitors (organic) + keyword coverage | Tuần 1–2 (P0, sau khi lấy metadata live) |
| P1 | Re-order screenshots: đưa Từ điển Nhật-Thái + JLPT + học-tập lên trước; hạ OCR camera (hiện pos 3) xuống angle PHỤ (nội bộ JP cho thấy OCR views thấp). Không nâng AI hội thoại (pos 7) làm điểm khác biệt (AI = feature-parity, đối thủ mạnh cũng có). | PPV→Install CR tổng | Tuần 2–3 (P1) |
| P1 | Sharpen hero (screenshot 01) để khác biệt vs incumbent từ điển Nhật-Thái nội địa (J-Doradic/JTDic — chỉ từ điển): định vị 'Từ điển + luyện thi JLPT + học tập trong 1 app' thay vì 'từ điển + dịch' chung chung. Khác biệt bằng độ phủ all-in-one (execution), không bịa feature gap của đối thủ. | Install CR organic + brand/category search | Tuần 2–3 (P1) |
| P1 | Thiết lập tracking ASO tiếng Thái (Search visitors/CR theo tháng) để ĐO tác động của listing th sau go-live 12/07/2026 — hiện chưa có data post-listing nào (baseline Android chỉ tới T6/2026, pre-listing). Cần snapshot T7–T8/2026 để so PoP đầu tiên. | Delta Search visitors + CR (post- vs pre-listing) | Tuần 3–4 (P1) |
| P2 | Đưa claim 'từ điển Nhật-Thái' lên vị trí nổi bật CHỈ SAU khi Product xác nhận độ phủ/chất lượng nghĩa JA→TH cạnh tranh được J-Doradic. [CẦN verify Product] — ảnh screenshot có hiển thị nghĩa tiếng Thái nhưng chưa đủ để khẳng định độ phủ/chất lượng full. | Install CR (cụm keyword từ điển) — sau verify | Tuần 4+ (P2, chờ Product) |
| P2 | Flag cho UA/Social Leader: MaruMori tăng ở TH qua TikTok UGC organic (UI tiếng Anh, chưa localize Thái) → cơ hội execution cho Mazii (listing đã localize Thái + TikTok UGC) — ngoài scope ASO listing, chuyển Leader synthesize. | Top-of-funnel (AppReferrer/Explore install) — cross-dept | P2 (route Leader) |

## G. Rủi ro & dependency

- [CẦN verify Product] Nghĩa từ điển JP→Thai + độ phủ UI tiếng Thái CHƯA xác nhận (screenshot marketing ≠ bằng chứng độ phủ). Mitigation: giữ mọi claim từ điển ở mức 'พจนานุกรม' trung tính, KHÔNG 'ญี่ปุ่น-ไทย đầy đủ'; cụm từ điển Nhật-Thái chỉ để ở keyword field (ranking), không headline; chỉ nâng lên hero SAU khi Product xác nhận độ phủ/chất lượng cạnh tranh J-Doradic. Nếu thiếu → lead thuần JLPT+kanji+OCR.
- [CẦN verify metadata] Text Play title/short-desc tiếng Thái đang LIVE không có trong file được cấp. Mitigation: pull bản live (extractor/Play Console) trước khi ghi đè; coi các field đề xuất là draft thay thế, so khớp keyword đang có trước khi đổi.
- [RỦI RO] Billing/kích hoạt Premium lỗi trong review TH (đã trả nhưng không lên Premium/vẫn còn ads; restore fail — Mode A C7, Mode B C12). Amplify 'no ads/Premium/offline' khi billing chưa ổn → review 1 sao ở thị trường vừa giao dịch. Mitigation: route độ tin cậy billing/restore sang Product TRƯỚC; GIỮ 'ไม่มีโฆษณา' ra khỏi hero/promo tới khi verify; hiện chỉ mention offline/multi-device ở mức đo đếm được.
- [RỦI RO] Subscription fatigue + phản ứng 'AI overhaul → paywall' trên review đa thị trường hiển thị chung trên listing TH (Mode B C13), hạ niềm tin trước khi có review Thái tích cực. Mitigation: chủ động reply review + thu review tiếng Thái sớm để loãng; cân nhắc chào gói lifetime/dài (route Monetization); KHÔNG dồn tính năng học/tra lõi vào paywall AI.
- [HYPOTHESIS 🟡] JLPT là intent mạnh nhất cho TH — evidence: SSW yêu cầu N4 (ĐSQ Nhật TH), jobsdb 'JLPT N3 jobs', JLPT có điểm thi Bangkok/Chiang Mai/Songkhla; NHƯNG số thí sinh JLPT riêng TH chưa tách được (proxy SEA 164.419). Mitigation: track ranking + install CR cụm JLPT sau go-live; nếu data phản bác → rebalance sang cụm dictionary/learning.
- [HYPOTHESIS 🟡] 'All-in-one là điểm khác biệt' — thực tế JTDic đã phủ dict+JLPT+kanji+grammar tiếng Thái (Mode B C5). Differentiation THẬT = UX/độ tin cậy/no-ads/đa nền tảng+đồng bộ (JTDic rating 2,8/3,5), KHÔNG phải feature coverage. Mitigation: frame differentiation bằng 'mượt, tin cậy, học liền mạch đa thiết bị', tránh tuyên bố 'app duy nhất có đủ tính năng'.
- [CẦN native review] Metadata + caption tiếng Thái do AI viết; caption đọc bằng mắt từ ảnh PNG (có thể lệch nhỏ). TH là thị trường brand-safety nhạy (Điều 112/Phật giáo/chính trị). Mitigation: người bản địa Thái soát phrasing + tính tự nhiên keyword + brand-safety TRƯỚC khi publish (needs_native_review=true).
- [RỦI RO — giới hạn kỹ thuật] Play title limit thực tế = 30 ký tự (KB reference_mazii_aso_copy_facts), brief ghi 50 là cũ. Đã thiết kế title cho 30 để an toàn; nếu dùng >30 sẽ bị cắt.
- [Bối cảnh entry] Brand awareness TH ~0, review Thái organic ~0, data post-listing chưa có (baseline Android chỉ tới T6/2026 pre-listing). Mitigation: đo entry bằng install organic Thái + số review tiếng Thái + rating (KHÔNG kỳ vọng LTV ngắn hạn); set tracking Search visitors/CR theo tháng để có PoP đầu tiên T7-T8/2026.

## H. Localization notes

KEYWORD BẢN ĐỊA (từ keyword_strategy_artifact): Cụm dictionary incumbent-owned — พจนานุกรมญี่ปุ่น / พจนานุกรมญี่ปุ่นไทย / ดิกญี่ปุ่น / ดิกญี่ปุ่นไทย ('dik' là cách nói khẩu ngữ của dictionary). Cụm dịch — แปลภาษาญี่ปุ่น / แปลญี่ปุ่นเป็นไทย. Cụm học — เรียนภาษาญี่ปุ่น / แอพ(แอป)เรียนภาษาญี่ปุ่น / คันจิ / ฝึกเขียนคันจิ. Cụm JLPT (ưu tiên) — JLPT / สอบวัดระดับภาษาญี่ปุ่น / ข้อสอบ JLPT / ข้อสอบเก่า JLPT / ติว JLPT / แนวข้อสอบ JLPT / N5-N4-N3-N2-N1 (N4 = ngưỡng SSW).

TONE: Trực tiếp, mục tiêu-rõ (exam/career-driven), tránh sến. User TH TRỘN English acronym tự nhiên (JLPT, N4, kanji, mock) → giữ Latin cho các thuật ngữ này, phần còn lại tiếng Thái. 'แอป' (chuẩn Royal Institute) và 'แอพ' (phổ biến) — dùng 'แอป' trong copy chính, cân nhắc thêm 'แอพ' ở keyword field vì user search cả hai.

VĂN HÓA/BRAND-SAFETY (hard rule TH): TUYỆT ĐỐI không hình ảnh/ẩn dụ/đùa liên quan hoàng gia + luật khi quân (Điều 112); không hình Phật/nhà sư làm trang trí/hài; tránh chính trị (áo vàng/áo đỏ), không đùa cờ/biểu tượng quốc gia; global bans (tôn giáo/LGBTQ+/hôn nhân). Screenshot du lịch/tin tức phải dùng nội dung trung tính, KHÔNG quét/hiển thị đền chùa-hoàng cung-khẩu hiệu chính trị.

metadata_lang_decision: CHỌN TIẾNG THÁI (mix English acronym). Lý do: (1) Play listing th ĐÃ live 12/07/2026 với 8 screenshot localize + UI/nghĩa từ điển hiển thị tiếng Thái trong ảnh + pricing ฿ + billing 6 tháng → thị trường đang giao dịch, metadata phải khớp trải nghiệm in-app. (2) User TH search chủ yếu bằng tiếng Thái nhưng trộn acronym JLPT/N-levels/kanji → để Latin các từ này. (3) CẢNH BÁO: app hiển thị UI Thái trong ảnh marketing NHƯNG độ phủ/chất lượng nghĩa JA→Thai CHƯA verify → metadata KHÔNG được hứa 'từ điển Nhật-Thái đầy đủ' cho tới [CẦN verify Product]; giữ claim từ điển ở mức 'พจนานุกรม' trung tính. Nếu Product xác nhận app KHÔNG có nghĩa Thái đủ → lead thuần JLPT + kanji + OCR, bỏ mọi claim dictionary tiếng Thái.


## I. Evidence map

Quyết định lớn ↔ finding/nguồn:
1) Lead JLPT-systematic làm hero → keyword_strategy_artifact cụm C (JLPT under-served ở app localize Thái) + ASO aso_score note (JLPT vắng khỏi 8 screenshot = GAP lớn nhất) + Mode B PMF opportunity 'JLPT là wedge mạnh nhất' + Mode A theme WHY-career (C3,C5) + HVU rank 1-2 exam-driven. Driver verify: SSW cần N4/JFT-Basic (ĐSQ Nhật TH), jobsdb 'JLPT N3 jobs'.
2) JLPT an toàn về ngôn ngữ (lead ngay không chờ verify) → Mode B 'đề/mock dùng khung Nhật/Anh' + USP #2 (100 đề free 15, mock N5-N1) là feature core.
3) Giữ dictionary claim NGÔN NGỮ-TRUNG-TÍNH ('พจนานุกรม' không 'ญี่ปุ่น-ไทย đầy đủ') → CẢNH BÁO CỨNG task + Mode A theme Competitive-reality (C6: JTDic/SHIRABE đã có nghĩa Thái) + Mode B C12 + ASO caveat 'ảnh marketing ≠ xác nhận độ phủ' → [CẦN verify Product].
4) Differentiation = execution (UX/no-ads/đa nền tảng+đồng bộ) KHÔNG feature gap → Mode B C5 (JTDic phủ đủ feature nhưng rating 2,8/3,5) + USP #4 + Rule 8 (feature-parity, AI không dùng làm khác biệt).
5) OCR đặt PHỤ (frame 7, không hero) → Mode A theme HOW/WHY-phụ (OCR views thấp nội bộ JP) + USP #3 + ASO recommendation P1 (hạ OCR khỏi pos 3).
6) News/anime frame + cộng đồng cho rank 3/2 → Mode A theme WHY-anime (C3,C4 Autonomy) + WHY-relatedness (cộng đồng) + USP #1 (đọc báo/community).
7) KHÔNG amplify 'no ads/Premium' ở hero/promo → Mode A theme PAINPOINT-billing (C7) + Mode B C12/C13 (billing lỗi + subscription fatigue) → route Product.
8) metadata tiếng Thái + mix acronym → Data context (listing th live 12/07/2026, screenshot localize, pricing ฿) + keyword_strategy_artifact ('user TH trộn English acronym JLPT/N4/kanji').
9) Title/short_desc chọn keyword được index → keyword_strategy_artifact cụm A+C + GAP tổng hợp (phủ đồng thời dictionary incumbent + JLPT test-prep).
10) Play title limit 30 (không 50) → KB reference_mazii_aso_copy_facts.
11) Target segment ranking → Mode B hvu_segments (rank 1 work/Japan; rank 2 SV/JLPT; rank 3 anime; anti-persona free-only + EN power-user).
12) needs_native_review=true + brand-safety captions → task hard rule TH (Điều 112/Phật giáo/chính trị) + ASO caveat 'caption đọc bằng mắt từ PNG'.
13) Đo entry bằng install organic Thái/review Thái/rating (không LTV) → Mode B product_reality (entry 0→1, brand awareness ~0) + market_sizing strategic_note.


## J. Caveats data (landscape)

- TOÀN BỘ số Android (Search/Explore/Ads) là baseline TRƯỚC khi listing tiếng Thái go-live (12/07/2026); data crosstab byCountry chỉ tới T6/2026 → CHƯA đo được tác động của listing mới, không có PoP/YoY post-listing. Đây là market-entry, data mỏng — baseline only.
- iOS: file lịch sử Pháp (2025_Q1-2026) GỒM ASA. TH KHÔNG phải thị trường Mazii chạy ASA (ASA tập trung JP/VN/TW theo KB) → ASC TH ≈ organic; nhưng KHÔNG có data ASA TH để trừ xác nhận. Xử lý như organic kèm caveat này.
- iOS data pin 01/2025–31/03/2026 (file Pháp lịch sử); không có iOS sau 31/03/2026 → không nối được tới thời điểm listing th go-live.
- Install/PPV > 100% ở iOS StoreSearch (108,98%) và AppReferrer (ASC đếm Impr = PPV = artifact) → theo KB asc-data-methodology §2.1, dùng CR Impr→Install tổng làm chuẩn, KHÔNG dùng PPV làm mẫu số tầng.
- Play Console crosstab byCountry KHÔNG xuất impression per-country → funnel Android chỉ có PPV(visitors)→Install, không có tầng Impression; ppv_rate Android = n/a.
- KHÔNG có Business Metrics / market-share / keyword search-volume nội bộ cho TH → keyword landscape + đối thủ lấy từ WebSearch (external, directional, KHÔNG phải volume xếp hạng cross-market).
- Text Play title / short description tiếng Thái KHÔNG có trong file được cấp (manifest.json chỉ có số lượng screenshot, không có caption/metadata text) → audit metadata chưa đầy đủ; recommendation chạm title gắn [CẦN verify metadata].
- App UI + nghĩa từ điển JA→TH hiện tiếng Thái trong screenshot marketing, nhưng ảnh marketing ≠ xác nhận độ phủ/chất lượng đầy đủ → mọi claim phụ thuộc chất lượng từ điển/tính năng bản địa gắn [CẦN verify Product], KHÔNG over-promise.
- Caption screenshot đọc bằng mắt từ ảnh PNG (không OCR máy) → diễn giải text tiếng Thái có thể sai lệch nhỏ.
- Đợt sóng organic iOS H2/2025 (spike AppReferrer T9/2025 = 1.081 install) là quan sát pattern; nguồn KHÔNG xác nhận được trong file được cấp — không kết luận nhân quả.
- BRAND-SAFETY TH đã áp: không dùng hoàng gia/luật khi quân (Điều 112), không hình Phật/nhà sư trang trí, tránh chính trị áo vàng-áo đỏ/cờ; global bans (tôn giáo/LGBTQ+/hôn nhân). Keyword + angle đề xuất không chạm các vùng này.
