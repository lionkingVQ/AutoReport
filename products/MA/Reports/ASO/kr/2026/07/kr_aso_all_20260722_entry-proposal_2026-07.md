# Đề xuất ASO Entry — Hàn Quốc (KR) [ko-KR]

> **Report Date:** 22/07/2026 | **Period:** Entry (baseline iOS 2025→03/2026 + Android T4-T6/2026)
> **Nguồn:** Research (JTBD/SDT + PMF/HVU) + ASO landscape + audit listing Play live 12/07
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** ua-aso-specialist + researcher (workflow aso-entry-4mkt, 16 agents song song)
> **Yêu cầu bởi:** Leader MKT - LuongTD

> ⚠️ **Trạng thái: DRAFT — chờ Leader duyệt trước khi design/ghi lên store.** Đây là market-entry (listing Play đã live nhưng chưa tối ưu, data mỏng).

---

## A. Baseline & Landscape (hiện trạng)

- ASO score hiện tại: 42/100 — PARTIAL / observable-only (thang 100, biên rộng ±15). Chỉ chấm được Tầng 2 Visual (screenshot ko-KR đọc trực tiếp) + phần Title (từ WebSearch). Tầng 1 metadata text (short desc / keyword field / description) + Tầng 3 Health (rating, review, review sentiment, update frequency) KHÔNG đọc được trong fan-out (không pull được) → chưa chấm. Visual: đã localize tiếng Hàn (+) nhưng trùng caption + caption-screen mismatch + thiếu hero JLPT + 7/8 screenshot + 0 tablet (−). Title lead bằng 사전/dictionary, thiếu keyword JLPT/학습 (−).
- Store CR: iOS 15 tháng: 2,94% (Install/Impression) · 38,6% (Install/PPV). Android organic (Search+Explore) T6/2026: 24,0% (Install/PPV = store CR); T4-T5/2026: 18,4%. Benchmark peer Sách & tài liệu tham khảo: p25 ~20-25%, median ~37-44% → KR organic quanh/dưới p25.

| Traffic source | Impr | PPV | Install | PPV rate | Install CR |
|--|--|--|--|--|--|
| iOS StoreSearch (15 tháng, spillover) | 42941 | 1388 | 1167 | 3,2% (PPV/Impr — tap-through thấp) | 2,72% (Install/Impr) · 84,1% (Install/PPV) |
| iOS Browse (15 tháng) | 19940 | 1740 | 237 | 8,7% (PPV/Impr) | 1,19% (Install/Impr) · 13,6% (Install/PPV) |
| iOS AppReferrer (15 tháng) | 1660 | 1660 | 367 | 100% (Apple đếm Impr=PPV cho referral) | 22,1% (Install/PPV) |
| iOS WebReferrer (15 tháng) | 145 | 145 | 131 | 100% (Impr=PPV) | 90,3% (Install/PPV) |
| Android Search organic (T6/2026) |  | 21 | 14 | n/a (Play không có tầng Impression) | 66,67% (Install/PPV store CR) — volume near-zero, app chưa rank keyword KR |
| Android Explore organic (T6/2026) |  | 500 | 111 | n/a (Play không có tầng Impression) | 22,2% (Install/PPV store CR) — nguồn organic chính KR (recommendation/browse) |

**Keyword strategy:** KEYWORD STRATEGY ARTIFACT — KR (định tính, từ WebSearch; CHƯA có volume/difficulty số nội bộ cho KR).

NHÓM THEO INTENT + ĐÁNH GIÁ CHIẾN LƯỢC:
1) EXAM / GOAL (Japan-bound — giá trị chiến lược CAO NHẤT, khớp angle JLPT của brief):
   - JLPT · JLPT 앱 · JLPT 공부 · 일본어능력시험 · JLPT N2 / N3 / N5
   - Intent: chuẩn bị thi để đi Nhật (취업 việc làm / 워킹홀리데이 워홀 / 유학 du học). JLPT.or.kr cho thấy hệ sinh thái thi JLPT KR hoạt động mạnh.
   - Đối thủ: 일단공부 / JELPT chỉ phủ JLPT VOCAB (không từ điển/OCR/mock exam đầy đủ) → dư địa cho Mazii "JLPT hệ thống + mock exam N5→N1 + 100 đề".
2) LEARNING (generic, volume cao):
   - 일본어 공부 · 일본어 공부 앱 · 일본어 단어 · 일본어 단어 공부 · 일본어 회화 · 히라가나 · 가타카나 · 일본어 한자(kanji)
   - Intent: học tiếng Nhật tổng quát/từ vựng/hội thoại/bảng chữ. Đối thủ: Duolingo, HeyJapan(nội bộ eUp), Sottaku.
3) UTILITY / DICTIONARY (volume cao NHƯNG bị incumbent chiếm):
   - 일본어 사전 · 일본어 번역 · 사진 번역(OCR) · 일본어 사진 번역
   - Naver/Daum thống trị 일본어 사전; Papago thống trị 번역/OCR → dùng làm keyword PHỤ, KHÔNG lead. Chỉ đẩy "사전" khi Product xác nhận coverage nghĩa tiếng Hàn đủ ([CẦN verify Product]).
4) BRANDED / COMPETITOR: 네이버 일본어사전, 파파고(Papago), 듀오링고 — không target trực tiếp.

TOP KEYWORDS ĐỀ XUẤT (thứ tự ưu tiên cho metadata phase sau):
   P-lead: 일본어 공부 · JLPT · 일본어능력시험 · 일본어 단어
   P-secondary: 일본어 회화 · 일본어 한자 · 히라가나 · 일본어 사전(có điều kiện Product) · 일본어 번역
   Long-tail: JLPT N3 공부 · 일본어 단어 암기 · 일본어 사진 번역 · JLPT 모의고사(mock exam)

GAP / WHITE-SPACE:
   - Không app nào ở KR phủ trọn "JLPT hệ thống + từ điển + learning + OCR" trong 1 app → all-in-one là điểm bán nếu trải nghiệm tiếng Hàn tốt (execution-based, không phải fake feature gap).
   - Category 'từ điển' đã bị Naver/Daum khoá → Mazii nên dịch chuyển positioning KR từ "사전/dictionary" sang "học + luyện thi JLPT" (nơi incumbent từ điển không chơi).
   - Keyword search KR gần như trống với Mazii (organic hiện gần 100% từ Explore, không phải Search) → dư địa metadata/keyword lớn, đầu tư sớm ít cạnh tranh nội bộ.

BRAND-SAFETY: giữ tông trung tính/functional; tránh nhạy cảm lịch sử Nhật-Hàn, không framing 'Nhật hoá', không so sánh tiêu cực Hàn↔Nhật (đã tuân trong toàn bộ keyword/angle: exam + utility + learning).

**Keyword / audit findings:**
- AUDIT LISTING LIVE (manifest.json, ko-KR): 7 phone screenshots (thiếu 1 so với 8 của core locale en-US/vi/zh-TW/ja-JP), 0 tablet (sevenInch=0, tenInch=0). Caption toàn bộ bằng tiếng Hàn (đã localize, không phải dịch máy lộ liễu).
- LỖI CAPTION (execution, không phụ thuộc Product — fix được ngay): trùng caption 2 lần — '플래시카드로 오래 기억하세요!' xuất hiện ở SS2 VÀ SS7; '손글씨로 바로 찾기!' xuất hiện ở SS5 VÀ SS6. Caption-screen mismatch: SS4 caption '사진 찍으면 바로 번역!' (chụp ảnh dịch) nhưng màn hình là VIẾT TAY; SS5 caption viết tay nhưng màn hình là OCR CHỤP ẢNH (SS4/SS5 bị hoán caption); SS6 màn hình AI hội thoại và SS7 màn hình gamification/mascot đều KHÔNG khớp caption đang gắn.
- NỘI DUNG NGÔN NGỮ (verify một phần): SS1 tra từ điển 得る hiển thị nghĩa TIẾNG HÀN (JP→KO có thật). NHƯNG SS2 flashcard (早合点) và SS3 topic vocab (Economics) hiển thị nghĩa TIẾNG ANH → coverage nghĩa tiếng Hàn CHƯA đồng nhất giữa các tính năng. Marketing web ghi kho 170K JA→EN (không phải JA→KO) → [CẦN verify Product] mức phủ từ điển Nhật-Hàn trước khi hứa 'từ điển Nhật-Hàn lớn'.
- GAP HERO: bộ 7 screenshot hiện tại phủ tra từ điển / flashcard / topic vocab / viết tay / OCR / AI hội thoại / gamification — KHÔNG có screenshot JLPT (mock exam N5→N1, 100 đề). Đây là angle mạnh nhất cho user KR hướng đi Nhật (취업/워홀/유학) theo brief → đang thiếu hoàn toàn.
- TITLE hiện tại (WebSearch App Store/Play KR): 'Mazii 사전: 일본어를 더 쉽게 배우기'. Lead bằng 사전 (từ điển) → đối đầu trực tiếp category từ điển nơi Naver/Daum thống trị; không chứa keyword JLPT / 공부(học) / 학습.
- LANDSCAPE đối thủ KR: từ điển Nhật-Hàn incumbent = Naver 사전 (Korea's largest dictionary, ~50M mục, 67 ngôn ngữ) + Daum 일본어사전 — thống trị '일본어 사전', KHÔNG nên đối đầu head-on. Dịch/OCR = Papago (mạnh photo-translate) → OCR KHÔNG phải điểm khác biệt (khớp brief: OCR là angle phụ). Learning = Duolingo. JLPT vocab = 일단공부 (4.8★) / 제이엘PT(JELPT) / Sottaku. Không đối thủ nào phủ trọn 'từ điển + JLPT hệ thống + learning + OCR' trong 1 app cho user KR → white-space execution-based (nếu trải nghiệm tiếng Hàn đủ tốt).
- PORTFOLIO nội bộ [Tier B — suy từ package name]: HeyJapan (com.eup.heyjapan) và Todaii Easy Japanese xuất hiện cùng nhà phát hành eUp (cùng công ty Mazii) → là portfolio overlap, KHÔNG phải đối thủ ngoại; cân nhắc keyword cannibalization nội bộ khi chọn keyword learning/JLPT.
- PHÂN BỔ ORGANIC KR (data-backed): Android organic KR gần như toàn bộ đến từ Explore (recommendation/browse), KHÔNG từ Search — T6/2026 Search chỉ 21 visitor vs Explore 500 visitor; T4-T5 Search 144 vs Explore 2.264. → App CHƯA rank keyword tiếng Hàn → keyword ASO KR là greenfield (đầu tư metadata/keyword có dư địa lớn, chưa bị cạnh tranh nội bộ traffic).
- iOS spillover funnel (15 tháng): StoreSearch chiếm 61% install (1.167/1.902) nhưng tap-through PPV/Impr chỉ 3,2% (42.941 impr → 1.388 PPV) → xuất hiện trong search results nhưng ít người tap vào; Browse Install/PPV 13,6% thấp; AppReferrer/WebReferrer volume nhỏ nhưng Install/PPV cao (22-90%).

## B. Positioning angle (đề xuất)

KR = "JLPT 학습 + 일본어 올인원 앱" (app HỌC + luyện thi JLPT có kèm từ điển) — KHÔNG phải "từ điển tốt hơn". Lý do (research-driven): job "tra từ Nhật-Hàn" đã bị Naver 사전 (50M mục, miễn phí, nghĩa tiếng Hàn bản địa, tích hợp hệ sinh thái) + Daum 일본어사전 chiếm giữ gần như bất khả xâm phạm (Mode A C9, Mode B C7) → Mazii KHÔNG có cửa thắng ở dictionary thuần. Cửa thắng execution-based hẹp và rõ: (1) ALL-IN-ONE gap — không app KR nào gộp dictionary + JLPT + learning + community trong 1 app (verified qua store landscape, Mode B opportunities); (2) JLPT CÓ HỆ THỐNG (100 đề, free 15 + mock exam N5→N1) cho segment Japan-bound: JLPT KR kỳ 12/2023 = 38.359 thí sinh, N1 10.952 + N2 10.638 = 56% ở cấp cao (Mode A C4) → job "đậu JLPT để đi làm/du học Nhật" (취업/워홀/유학) là job giá trị cao nhất. HOOK cảm xúc KR-specific = KANJI: người Hàn tiến rất nhanh ở ngữ pháp (SOV, trợ từ, kính ngữ giống Hàn) + từ vựng (50-60% từ Hán chung) nhưng KẸT ở đọc/viết kanji vì Hangul biểu âm, giới trẻ không dùng Hán tự (Mode A C8) → "한자 읽기·쓰기" là differentiator sát nhất so với một từ điển thuần. Du lịch Nhật (8.81M lượt/2024, Mode A C6) = hook awareness đầu phễu nhưng WTP/retention thấp → dùng để bắt volume, KHÔNG lead paywall (anti-persona travel-phrase). OCR/camera = angle PHỤ (Papago đã mạnh photo-translate, nội bộ thấy OCR views thấp). AI KHÔNG dùng làm khác biệt (feature-parity). Tông copy: trung tính/functional, tách học tiếng Nhật khỏi mọi hàm ý lịch sử/chính trị Nhật-Hàn.

**Target segments:** #1 Người luyện thi JLPT cho việc làm/du học Nhật (취준생·예비 유학생, mục tiêu N2/N1) — WTP cao nhất, khớp trực tiếp USP #2 (100 đề + mock exam), #2 Sinh viên chuyên ngành tiếng Nhật / ngoại ngữ 2 (đại học, trung học) — bulk của 555K learner chính thức, WTP vừa, cần thắng thói quen Naver, #3 Người lớn tự học vì anime/manga/J-pop/sở thích — volume lớn cho top-funnel awareness nhưng conversion/retention thấp, chủ yếu free-tier, ANTI-PERSONA (KHÔNG target): travel-phrase (Papago/Naver chiếm), người học TIẾNG HÀN (ngược chiều), user trung thành Naver chỉ tra từ lẻ

**Quyết định ngôn ngữ metadata:** Chọn TIẾNG HÀN (ko-KR) cho toàn bộ metadata. Lý do: (1) KR ưu tiên tiếng Hàn cao (brief) + Play listing đã localize ko-KR (live ~12/07/2026) → cần metadata bản địa chuẩn, không dịch máy; (2) Play organic KR gần 100% từ Explore, ~0 từ Search → keyword ranking greenfield, metadata tiếng Hàn đầu tư sớm có dư địa lớn. RÀNG BUỘC QUAN TRỌNG (hard gate): app CHƯA verify có nghĩa/UI từ điển JP→KO đồng nhất (SS1 hiện nghĩa tiếng Hàn nhưng SS2/SS3 hiện tiếng Anh; kho marketing ~170K là JA→EN không phải JA→KO) → metadata viết tiếng Hàn NHƯNG mọi claim hiển thị chỉ dùng tính năng KHÔNG phụ thuộc ngôn ngữ bản địa (JLPT mock exam, luyện nét kanji, OCR/handwriting, offline/no-ads/sync). KHÔNG hứa 'từ điển Nhật-Hàn lớn' cho tới khi [CẦN verify Product]. '사전' chỉ ở keyword_field (search residual, rủi ro thấp) + variant_b title/short_desc (chờ Product bật). Nếu Product xác nhận coverage KO đủ → nâng '올인원 사전+JLPT' làm lead.

> ⚠️ **Cần người bản địa soát tiếng Hàn trước khi ship.**


## C. Metadata đề xuất

### iOS (App Store)

**Title** (24/30 ký tự)
- Đề xuất A: `Mazii 일본어 공부: JLPT·단어·한자`  
  *EN:* Mazii Japanese study: JLPT · vocabulary · kanji
- Keywords: 일본어 공부, JLPT, 일본어 단어, 일본어 한자
- Lý do: Front-load '일본어 공부' (learning keyword volume cao nhất theo keyword_strategy_artifact nhóm 2) + JLPT (giá trị chiến lược cao nhất, nhóm 1) thay vì '사전' của title hiện tại ('Mazii 사전: 일본어를 더 쉽게 배우기'). Lý do: title hiện lead bằng 사전 = đối đầu trực diện Naver/Daum nơi Mazii không thắng (Mode A C9) VÀ '사전' là claim phụ thuộc ngôn ngữ chưa verify (coverage nghĩa tiếng Hàn không đồng nhất — SS1 hiện KO nhưng SS2/SS3 hiện EN, landscape caveat). Title mới chỉ dùng claim KHÔNG phụ thuộc ngôn ngữ bản địa (JLPT/단어/한자 = nội dung có cấu trúc). Apple index từng token + ghép cụm với keyword_field → phủ '일본어 공부', 'JLPT', '일본어 단어', '일본어 한자'. variant_b hoán vị lead JLPT lên trước cho segment #1 exam-intent.
- Đề xuất B (A/B): `Mazii JLPT 일본어 공부: 단어·한자`

**Subtitle** (22/30 ký tự)
- Đề xuất A: `N5~N1 모의고사·단어 암기·한자 쓰기`  
  *EN:* N5-N1 mock exams · vocab memorization · kanji writing
- Keywords: 모의고사, JLPT 모의고사, 일본어 단어 암기, 일본어 한자
- Lý do: Subtitle bổ sung keyword KHÔNG lặp title: 모의고사 (mock exam, long-tail nhóm 1), 암기 (memorization, long-tail '일본어 단어 암기'), 한자 쓰기 (kanji writing — differentiator KR-specific painpoint kanji wall, Mode A C8). Tất cả là feature language-independent → an toàn với hard gate localization. variant_b test angle '100제' (bằng chứng số đề thực) + offline (Premium value cảm nhận ngay, Mode A finding USP #4).
- Đề xuất B (A/B): `JLPT 100제·모의고사·오프라인 학습`

**Keyword field (iOS, 100)** (77/100 ký tự)
- Đề xuất A: `일본어능력시험,모의고사,회화,히라가나,가타카나,번역,사진,후리가나,발음,암기,읽기,N1,N2,N3,N5,오프라인,사전,유학,워홀,취업,학습`  
  *EN:* JLPT(full name), mock exam, conversation, hiragana, katakana, translation, photo, furigana, pronunciation, memorize, reading, N1-N5, offline, dictionary, study-abroad, working-holiday, employment, learning
- Keywords: 일본어능력시험, 모의고사, 일본어 회화, 히라가나, 가타카나, 일본어 번역, 일본어 사진 번역, 후리가나
- Lý do: iOS-only field, KHÔNG lặp token đã có ở title (일본어/공부/JLPT/단어/한자) — Apple ghép cụm nên chỉ cần token đơn. Ưu tiên: 일본어능력시험 (tên đầy đủ JLPT, nhóm exam), N1-N5 (level tokens), 모의고사, 회화/히라가나/가타카나 (learning nhóm 2), 번역/사진 (utility — ghép '일본어 번역'/'사진 번역' = OCR, để PHỤ vì Papago mạnh), intent Japan-bound 유학/워홀/취업 (segment #1). '사전' đặt trong keyword_field (không phải title) vì đây là token search residual không phải claim hiển thị → rủi ro thấp; [CẦN verify Product] nếu coverage KO quá mỏng thì bỏ. Còn ~23 ký tự dư nếu muốn thêm.

**Promotional text (170)** (98/170 ký tự)
- Đề xuất A: `N5부터 N1까지, 실전 JLPT 모의고사 100세트로 시험을 대비하세요. 단어 암기·한자 쓰기·손글씨 검색을 한 앱에서. 광고 없이 오프라인으로 학습하고 기기 간 동기화까지.`  
  *EN:* Prepare for the exam with 100 real JLPT mock-exam sets from N5 to N1. Vocab memorization, kanji writing and handwriting search in one app. Study offline without ads, with cross-device sync.
- Keywords: JLPT 모의고사, 한자 쓰기, 오프라인, 기기 동기화
- Lý do: promo_text cập nhật được KHÔNG cần review Apple → dùng làm đòn seasonal bám 2 mùa thi JLPT (7 & 12, Mode B C4). Lead JLPT mock exam (segment #1) + kanji writing (painpoint KR) + Premium value (no-ads/offline/sync — USP #4, khớp review KR 3★ 'quảng cáo nhiều'). KHÔNG hứa 'từ điển Nhật-Hàn lớn' (hard gate). Đổi câu đầu theo mùa: cận kỳ thi → nhấn 모의고사/카운트다운; giữa kỳ → nhấn 단어 암기/학습 습관.

**Description outline:**
1) HOOK (2-3 dòng): 일본 취업·워홀·유학을 위한 일본어 학습, Mazii 하나로 — lead JLPT + goal Japan-bound (segment #1). 2) JLPT SECTION: N5→N1 실전 모의고사 + 100세트(무료 15) + 문제 유형별 학습 (USP #2, angle mạnh nhất). 3) 학습 SECTION: 단어 암기(플래시카드) · 한자 읽기·쓰기 연습 · 히라가나/가타카나 · 회화 — nhấn kanji reading/writing (painpoint C8). 4) 도구 SECTION: 단어 검색 · 사진(카메라)·손글씨로 검색 · 후리가나 — OCR để phụ, KHÔNG hứa 'từ điển tiếng Hàn lớn' cho tới khi [CẦN verify Product]. 5) PREMIUM: 광고 없이 · 오프라인 · 여러 기기 동기화 (message monetization). 6) 신뢰/규모: [CẦN verify con số user ~5.5M/555K trước khi đưa — 1M=users không phải số mục từ]. 7) CTA: 지금 무료로 시작. Tông trung tính/functional, không framing lịch sử Nhật-Hàn.


### Android (Google Play)

**Title** (20/30 ký tự)
- Đề xuất A: `Mazii 일본어 공부·JLPT 학습`  
  *EN:* Mazii Japanese study · JLPT learning
- Keywords: 일본어 공부, JLPT, 일본어 학습
- Lý do: LƯU Ý GIỚI HẠN: Google Play title thực tế = 30 ký tự (không phải 50 như template task ghi — verified fact, ref memory 'reference_mazii_aso_copy_facts'); thiết kế theo 30 để an toàn. Play title ĐƯỢC index mạnh → front-load '일본어 공부' + 'JLPT'. proposed (A) = bản AN TOÀN không claim '사전' (vì coverage KO chưa verify + đối đầu Naver). variant_b (B) thêm '사전' cuối để test volume dictionary — CHỈ dùng khi Product xác nhận coverage nghĩa tiếng Hàn ([CẦN verify Product]). App organic KR hiện gần 100% từ Explore, ~0 từ Search (Search T6 chỉ 21 visitor) → keyword ranking là greenfield, đầu tư title/short_desc sớm ít cạnh tranh nội bộ.
- Đề xuất B (A/B): `Mazii 일본어 공부·JLPT·사전`

**Short description (80, indexed)** (66/80 ký tự)
- Đề xuất A: `일본어 공부부터 JLPT N5~N1 모의고사까지! 단어 암기, 한자 쓰기, 사진·손글씨 검색을 광고 없이 오프라인으로.`  
  *EN:* From Japanese study to JLPT N5-N1 mock exams! Vocab memorization, kanji writing, photo & handwriting search — offline and ad-free.
- Keywords: 일본어 공부, JLPT, 모의고사, 일본어 한자, 오프라인
- Lý do: short_desc là field ĐƯỢC index mạnh nhất của Play → nhồi keyword P-lead (일본어 공부, JLPT, 모의고사) + differentiator (한자 쓰기) + Premium (오프라인/광고 없이). proposed (A) = feature-led, mọi claim language-independent (an toàn hard gate). variant_b (B) = goal-led (일본 취업·유학) test resonance với segment #1 Japan-bound + framing all-in-one 'một app'. KHÔNG hứa từ điển KO.
- Đề xuất B (A/B): `일본 취업·유학 준비, JLPT 공부는 Mazii! N5~N1 모의고사·단어·한자·회화를 한 앱에서.`

**Long description outline (density 2-3%):**
Density keyword mục tiêu 2-3% cho các cụm: '일본어 공부' / 'JLPT' / '일본어능력시험' / '일본어 단어' / '일본어 한자' (mỗi cụm xuất hiện ~2-3 lần/1000 từ, tự nhiên không nhồi). Cấu trúc: (a) Đoạn mở — nêu Mazii là app học tiếng Nhật + luyện thi JLPT all-in-one cho người đi Nhật (취업/워홀/유학), chèn 일본어 공부/JLPT sớm. (b) ■ JLPT 시험 준비: N5→N1 실전 모의고사, 100세트(무료 15), 급수별 학습. (c) ■ 일본어 학습: 단어 암기(플래시카드), 한자 읽기·쓰기, 히라가나·가타카나, 회화. (d) ■ 편리한 도구: 단어 검색, 카메라·손글씨 검색, 후리가나 (OCR phụ, không hứa 'từ điển tiếng Hàn lớn' — [CẦN verify Product]). (e) ■ 프리미엄: 광고 없이, 오프라인, 여러 기기 동기화. (f) 신뢰 지표 [CẦN verify số user]. (g) CTA 지금 시작. Brand-safety: tông functional, không so sánh Hàn↔Nhật, không hàm ý lịch sử.


## D. Screenshot brief (chưa render — chờ duyệt)


**Frame 1 — CTR Hook**  
- Caption: “N5~N1 실전 JLPT 모의고사” (*EN:* N5-N1 real JLPT mock exams)  
- Màn hình: Màn JLPT: chọn cấp độ N5→N1 + giao diện mock exam (đề + đồng hồ) — hero đang THIẾU hoàn toàn trong bộ 7 screenshot hiện tại  
- Painpoint/lý do: Job giá trị cao nhất của KR: đậu JLPT để đi làm/du học Nhật (취업/워홀/유학); JLPT KR 56% ở N1/N2 — Lead bằng USP #2 (angle mạnh nhất cho user KR đi Nhật, Mode A C4). Bộ hiện tại KHÔNG có screenshot JLPT (gap hero landscape) → đây là fix P0 quan trọng nhất. JTBD functional (đậu JLPT) + social (chứng minh năng lực). [CẦN verify: UI JLPT có bản tiếng Hàn — khả năng cao vì là nội dung đề thi có cấu trúc]  
- Ghi chú thiết kế: Visual tiến trình N5→N1 rõ; giao diện Korean UI; tông trung tính/functional (KHÔNG otaku/anime nặng vì anime là driver yếu ở KR, Mode A C7); accent màu brand; badge '실전 모의고사' nổi bật ở first 3.

**Frame 2 — Clarity**  
- Caption: “일본어 공부, 이 앱 하나로” (*EN:* Japanese study, all in one app)  
- Màn hình: Màn home/dashboard hiển thị các mảng chức năng (JLPT · 단어 · 한자 · 사전 · 회화 · 커뮤니티) dạng tile  
- Painpoint/lý do: User KR phải nhảy giữa Naver (tra từ) + app JLPT nội địa (đơn năng) → phân mảnh — Clarity screenshot làm rõ Mazii là gì = ALL-IN-ONE gap (không app KR nào gộp cả, Mode B opportunity #1). Định vị 'app học' chứ không 'từ điển tốt hơn' (né Naver). JTBD competing-alternatives.  
- Ghi chú thiết kế: Layout tile gọn, nhãn tiếng Hàn; nhấn breadth (nhiều chức năng 1 app) không nhấn depth từng cái; tránh over-claim 'từ điển lớn'.

**Frame 3 — Differentiation**  
- Caption: “한자, 읽고 쓰며 정복하기” (*EN:* Conquer kanji by reading and writing)  
- Màn hình: Màn luyện viết kanji (thứ tự nét/stroke order) + chi tiết kanji kèm âm đọc/furigana  
- Painpoint/lý do: KR-specific: người Hàn nhanh ở ngữ pháp/từ vựng nhưng KẸT ở đọc/viết kanji (Hangul biểu âm, không dùng Hán tự hằng ngày) — Mode A C8 — Differentiator sát nhất vs từ điển thuần Naver (Naver không dạy viết kanji). Đánh trúng bức tường cảm xúc KR (SDT competence — kanji chặn cảm giác tiến bộ). Là angle KHÔNG phụ thuộc coverage nghĩa tiếng Hàn (an toàn hard gate).  
- Ghi chú thiết kế: Animation nét bút / ô luyện viết; hiển thị furigana; tông học thuật sạch; màu brand accent cho nét đang viết.

**Frame 4 — Feature depth**  
- Caption: “일본어 단어를 바로 검색” (*EN:* Search Japanese words instantly)  
- Màn hình: Màn tra từ điển JP→KO (tái dùng SS1 hiện tại: 得る hiển thị NGHĨA TIẾNG HÀN — đã verify JP→KO có thật)  
- Painpoint/lý do: Nhu cầu tra từ khi học/đọc; user KR kỳ vọng nghĩa tiếng Hàn — Dùng đúng màn ĐÃ verify hiển thị nghĩa tiếng Hàn (landscape: SS1 하 nghĩa KO có thật). KHÔNG dùng màn flashcard/topic vocab (SS2/SS3 hiện nghĩa TIẾNG ANH → expectation mismatch nếu feature). Caption trung tính 'tra từ' không hứa 'kho từ điển lớn'. [CẦN verify Product coverage JP→KO trước khi nâng vai trò dictionary]  
- Ghi chú thiết kế: Chọn entry hiển thị nghĩa tiếng Hàn rõ ràng; KHÔNG chọn entry hiện nghĩa tiếng Anh; hiển thị furigana + âm đọc.

**Frame 5 — Feature depth**  
- Caption: “모르는 한자, 카메라로 검색” (*EN:* Snap unknown kanji with your camera)  
- Màn hình: Màn OCR camera / tra bằng chụp ảnh (angle phụ) + hỗ trợ tra bằng viết tay (손글씨)  
- Painpoint/lý do: Gặp kanji không đọc được khi đi/đọc → cần tra nhanh không cần gõ — OCR/handwriting là angle PHỤ (đúng brief + landscape: Papago mạnh photo-translate, nội bộ OCR views thấp) → đặt slot 5, KHÔNG lead hero. Hỗ trợ painpoint kanji (không đọc được → chụp/viết). LƯU Ý fix caption-screen: landscape phát hiện SS4↔SS5 hiện tại bị HOÁN caption (ảnh OCR gắn caption viết tay và ngược lại) → phải gắn đúng.  
- Ghi chú thiết kế: Hiển thị camera bắt kanji + kết quả; nếu ghép cả손글씨 thì tách rõ 2 chế độ; đảm bảo caption khớp đúng màn (fix lỗi hoán SS4/SS5).

**Frame 6 — Feature depth**  
- Caption: “플래시카드로 단어 암기” (*EN:* Memorize words with flashcards)  
- Màn hình: Màn flashcard / học từ vựng theo chủ đề (spaced repetition)  
- Painpoint/lý do: Học từ vựng JLPT có hệ thống + ghi nhớ lâu — Feature learning cốt lõi hỗ trợ segment #1 và #2. LƯU Ý fix trùng caption: landscape phát hiện '플래시카드로 오래 기억하세요!' bị trùng ở SS2 VÀ SS7 hiện tại → bản mới chỉ dùng 1 lần tại slot này. [CẦN verify: nghĩa flashcard đang hiện tiếng Anh (SS2 hiện tại) → nếu chưa localize KO thì caption tránh nhấn 'nghĩa tiếng Hàn'; ưu tiên khung 'ôn từ JLPT']  
- Ghi chú thiết kế: Nếu nghĩa vẫn tiếng Anh, chọn khung nhấn cơ chế ôn tập (spaced repetition) thay vì nội dung nghĩa; hoặc dùng từ đã có nghĩa KO.

**Frame 7 — Feature depth / Premium value**  
- Caption: “광고 없이 오프라인 학습” (*EN:* Study offline, ad-free)  
- Màn hình: Màn value Premium: 광고 없이 + 오프라인 + 여러 기기 동기화 (settings/premium hoặc màn compose)  
- Painpoint/lý do: Review KR 3★ 'quảng cáo quá nhiều nhưng dùng được' → ma sát ads là chi phí cảm nhận thật (Mode A/B C11) — USP #4 (offline/no-ads/sync) — value prop Premium cảm nhận ngay, verify được. Đặt cuối chuỗi feature như thông điệp monetization (không phải hook acquisition, theo Mode A finding). Loss-framing bỏ quảng cáo.  
- Ghi chú thiết kế: 3 icon rõ (no-ads / offline / multi-device sync); tông tin cậy, sạch; màu brand; không phóng đại.

**Frame 8 — Social proof + CTA**  
- Caption: “지금 무료로 시작하세요” (*EN:* Start free today)  
- Màn hình: Màn compose CTA + chỉ số tin cậy (rating/quy mô user) + logo  
- Painpoint/lý do: Brand awareness KR ~0, chưa có social proof tiếng Hàn → cần tín hiệu tin cậy tối thiểu — CTA đóng chuỗi. Social proof: iOS 4.7★ là mầm (Mode B). [CẦN verify con số quy mô user ~5.5M/năm hoặc 555K learner TRƯỚC khi đưa vào — 1M=users KHÔNG phải số mục từ, ref memory]. Nếu chưa verify số → chỉ dùng CTA 'bắt đầu miễn phí' + rating, KHÔNG bịa số.  
- Ghi chú thiết kế: CTA nút nổi bật; nếu có số đã verify thì hiển thị dạng '누적 사용자'/'평점'; tuyệt đối không con số chưa verify; parity 8 screenshot với core locale + bổ sung bộ tablet (hiện 0).

## E. A/B test đề xuất

| Test | Variant A | Variant B | Metric | Priority |
|--|--|--|--|--|
| iOS/Play Title — thứ tự lead keyword | Lead '일본어 공부' rồi JLPT (Mazii 일본어 공부·JLPT…) | Lead 'JLPT' rồi 일본어 공부 (Mazii JLPT 일본어 공부…) | Keyword ranking (일본어 공부 vs JLPT) + Install/PPV store CR | P1 |
| Play short_desc — feature-led vs goal-led | Feature list: 일본어 공부→JLPT N5~N1 모의고사→단어/한자/검색 | Goal-led: 일본 취업·유학 준비, JLPT 공부는 Mazii | Install/PPV (store CR) qua Store Listing Experiments — hiện Explore CR ~22%, mục tiêu về median peer ~37-44% | P1 |
| First-3 screenshots — hero angle | SS1 = JLPT mock exam hero (exam-intent) | SS1 = All-in-one/kanji hero (breadth/differentiation) | Install/PPV + tap-through; tách per-segment nếu tạo Custom Store Listing JLPT (일본 취업·워홀·유학) | P0 |
| iOS Subtitle — feature vs Premium value | N5~N1 모의고사·단어 암기·한자 쓰기 | JLPT 100제·모의고사·오프라인 학습 (nhấn no-ads/offline) | Install/Impression (spillover iOS) + CR | P2 |

## F. Recommendations nâng cấp listing (từ landscape)

| Priority | Action | Target metric | Timeline |
|--|--|--|--|
| P0 | Sửa lỗi caption bộ screenshot ko-KR: (a) hoán lại caption SS4↔SS5 cho khớp màn hình (SS ảnh OCR ↔ caption 사진 번역; SS viết tay ↔ caption 손글씨); (b) thay 2 caption trùng ở SS6 (màn AI hội thoại) và SS7 (màn gamification) bằng caption mô tả đúng tính năng; (c) bỏ trùng '플래시카드' và '손글씨'. Đây là lỗi execution thuần, không phụ thuộc Product. | Store CR (Install/PPV) — hiện Explore CR 22,2%, đưa về gần median peer ~37-44% | 1 tuần |
| P0 | Đưa 1 screenshot JLPT hệ thống (mock exam N5→N1 + 100 đề) vào bộ, ưu tiên chèn vào 3 slot đầu (hero). Đây là angle mạnh nhất cho user KR đi Nhật (취업/워홀/유학) và đang thiếu hoàn toàn. Giữ OCR là angle phụ (không lead hero, đúng brief). [Verify nhẹ: UI JLPT có bản tiếng Hàn — khả năng cao vì là nội dung đề thi cấu trúc]. | CR + relevance cho traffic intent JLPT; CR store organic từ ~24% (T6) → mục tiêu +5-8ppt | 1-2 tuần |
| P1 | Rework Title Play ko-KR: dịch chuyển khỏi lead '사전/dictionary' (đối đầu Naver/Daum incumbent + coverage KR mỏng) sang cụm học+thi. Gợi ý khung: '[Brand] 일본어 공부·JLPT·사전' — front-load 일본어 공부/JLPT. Áp cùng cho Short description (front-load JLPT + all-in-one + giá trị tiếng Hàn). [CẦN verify Product: mức phủ nghĩa từ điển Nhật-Hàn trước khi giữ '사전' làm claim mạnh]. | Search visibility KR (hiện Search organic ~14-21 install/tháng = near-zero; keyword ranking greenfield) | Sprint này (1-2 tuần) |
| P1 | Bổ sung screenshot thứ 8 (đạt parity với core locale 8 screenshot) + bộ tablet screenshot ko-KR (hiện 0 sevenInch + 0 tenInch). Sequence đề xuất: Hero JLPT → Từ điển JP→KO → Learning/topic vocab → OCR/Voice → All-in-one/community → Offline·no-ads (Premium value) → Social proof/quy mô (CẦN verify con số user trước khi đưa) → CTA. | CR product page + eligibility featuring; phủ tablet surface | Sprint này (2 tuần) |
| P2 | Localize nghĩa tiếng Hàn cho flashcard + topic vocab (SS2/SS3 hiện hiển thị nghĩa tiếng ANH) để khớp kỳ vọng user KR. Đây là Product dependency → FLAG CROSS-TEAM Product (ngoài ASO lever nhưng block ASO impact: expectation mismatch làm giảm CR/rating KR). ASO chỉ điều chỉnh claim metadata theo mức coverage Product xác nhận. | Expectation match → rating KR + CR downstream (chỉ ghi context, cần Product) | Backlog (phụ thuộc Product) |
| P2 | Tạo Custom Store Listing (Google Play) cho segment JLPT/Japan-bound (일본 취업·워홀·유학) tách khỏi general learner; A/B test hero JLPT vs hero từ điển bằng Store Listing Experiments khi volume KR đủ lớn (sau go-live localized listing tích luỹ data). | CR per-segment; tách intent exam vs learner | Backlog (sau khi có data post-localization) |

## G. Rủi ro & dependency

- [CẦN verify Product] HARD GATE: coverage nghĩa từ điển JP→KO không đồng nhất — SS1 hiện tiếng Hàn nhưng flashcard(SS2)/topic vocab(SS3) hiện TIẾNG ANH; kho ~170K là JA→EN. Mitigation: metadata KHÔNG hứa 'từ điển Nhật-Hàn lớn'; giữ '사전' ngoài title lead (chỉ keyword_field + variant_b); mọi claim hiển thị dùng feature language-independent (JLPT/kanji/OCR/offline). Verify TRƯỚC khi bật variant có '사전'.
- [CẦN verify Product] UI ko-KR đã localize đầy đủ chưa + màn JLPT có bản tiếng Hàn không (SS1 hero giả định có — khả năng cao vì đề thi có cấu trúc, nhưng cần xác nhận). Mitigation: nếu JLPT UI chưa có KO, dùng ảnh giao diện tối giản chữ + caption tiếng Hàn.
- [RỦI RO] Product regression 'AI overhaul + paywall + ads' (khớp v6.8, review KR 3★ 'quảng cáo nhiều') → first-impression xấu ở market kỳ vọng UX cao. Mitigation: ổn định trải nghiệm free (giảm ma sát ads/paywall onboarding) TRƯỚC khi đẩy reach — điều kiện tiên quyết, FLAG cross-team Product/QA. ASO tốt mà trải nghiệm churn = lãng phí.
- [CẦN verify] Con số quy mô user cho social-proof screenshot (~5.5M/năm hoặc 555K learner) — 1M=users KHÔNG phải số mục từ (ref memory). Mitigation: SS8 chỉ dùng CTA + rating iOS 4.7★ nếu số chưa verify; tuyệt đối không bịa số vào copy/screenshot.
- [HYPOTHESIS ⚠️ Tier C] 'Anime là driver yếu ở KR' dựa proxy cũ (Joi Ito 2005 + nghiên cứu thanh niên Montreal), KHÔNG phải data KR. Mitigation: KHÔNG build ASO quanh anime (đã theo), nhưng KHÔNG loại hẳn văn hoá — coi là giả thuyết cần test; giữ 1 slot văn hoá phụ nếu A/B cho tín hiệu.
- [HYPOTHESIS 🟡] 'Kanji là hook cảm xúc' dựa đồng thuận ngôn ngữ học (blog/aggregator C8), CHƯA phải user voice Mazii-KR. Mitigation: test qua A/B first-3 (kanji-differentiation hero); nếu CR không nhích thì hạ ưu tiên.
- [CẦN verify Product] JPT content: JPT là bài thi việc làm KR-specific nhưng Mazii có nội dung JLPT — KHÔNG hứa JPT trong metadata trừ khi Product xác nhận. Mitigation: đã loại JPT khỏi mọi copy; chỉ dùng JLPT.
- [RỦI RO brand-safety] Nhạy cảm lịch sử Nhật-Hàn. Mitigation: mọi copy/caption/angle giữ tông functional/trung tính, không 'Nhật hoá'/chính trị/so sánh tiêu cực; needs_native_review=true để người bản địa soát tông trước khi publish.
- [LƯU Ý execution — fix P0 ngay, không phụ thuộc Product] Bộ screenshot ko-KR hiện tại: trùng caption 2 cặp (플래시카드 ở SS2&SS7; 손글씨 ở SS5&SS6), hoán caption SS4↔SS5 (ảnh OCR↔caption viết tay), thiếu hero JLPT, 7/8 phone + 0 tablet. Mitigation: bộ 8-frame đề xuất đã sửa toàn bộ + parity core locale + bổ sung tablet.
- [DATA GAP] Chưa có keyword volume/difficulty số cho ko-KR (chỉ định tính từ WebSearch) + không có Sensor Tower KR. Mitigation: bổ sung volume Keyword Planner ko-KR ở phase chốt metadata để xếp lại ưu tiên; không kết luận priority tuyệt đối bây giờ.
- [DATA GAP] KHÔNG có user voice Mazii-KR (chỉ 2 review iOS tiếng Hàn/2 năm) → toàn bộ finding hành vi là PROXY macro + cross-market. Mitigation: đề xuất primary study KR nhẹ (survey n≈150-300 + 6-8 phỏng vấn) trước khi đầu tư nặng; giữ ASO ở chi phí thấp (tối ưu listing + gom review) trước paid UA.

## H. Localization notes

KEYWORD BẢN ĐỊA (từ keyword_strategy_artifact, nhóm theo intent): P-lead = 일본어 공부 · JLPT · 일본어능력시험 · 일본어 단어. P-secondary = 일본어 회화 · 일본어 한자 · 히라가나 · 가타카나 · 일본어 사전(có điều kiện Product) · 일본어 번역. Long-tail = JLPT N3 공부 · 일본어 단어 암기 · 일본어 사진 번역 · JLPT 모의고사. Intent Japan-bound: 일본 취업 · 워킹홀리데이(워홀) · 유학. KHÔNG target branded competitor (네이버 일본어사전/파파고/듀오링고). TONE: 존댓말 lịch sự (-하세요/-까지), trung tính/functional, hướng mục tiêu (thi đậu, đi Nhật) — KHÔNG cảm xúc otaku, KHÔNG dùng anime làm wedge (driver yếu ở KR). VĂN HOÁ: (1) HARD brand-safety — tách học tiếng Nhật khỏi mọi hàm ý lịch sử thời thuộc địa / chính trị Nhật-Hàn; KHÔNG framing 'Nhật hoá'; KHÔNG so sánh tiêu cực Hàn↔Nhật; giữ khung "kỹ năng/công cụ". (2) Exam-driven culture: KR coi điểm số = tín hiệu năng lực (JLPT/JPT gắn xin việc) → nhấn 'thi đậu' hợp lý; NHƯNG KHÔNG hứa JPT trong metadata (nội dung Mazii là JLPT, [CẦN verify Product] nếu muốn nói JPT). (3) Kanji là hook cảm xúc bản địa (người Hàn kẹt ở đọc/viết kanji dù ngữ pháp/từ vựng thuận) — khai thác được mà vẫn functional. Global bans (tôn giáo/LGBTQ+/hôn nhân) đã tuân.


## I. Evidence map

Positioning 'app HỌC + JLPT, không phải từ điển tốt hơn' ← Mode A C9 + Mode B C7 (Naver/Daum 일본어사전 miễn phí, nghĩa KO bản địa, 50M mục — incumbent bất khả xâm phạm ở dictionary thuần) + Mode B opportunity #1 (all-in-one gap verified qua store landscape). | Lead JLPT (title/SS1/short_desc) ← Mode A C4 (JLPT KR 12/2023 = 38.359 thí sinh, 56% N1/N2) + Mode B C4/hvu_segments rank#1 (WTP cao nhất, khớp USP #2 100 đề+mock exam) + ASO landscape 'gap hero JLPT'. | Kanji làm differentiator (SS3, subtitle 한자 쓰기) ← Mode A C8 (người Hàn thuận ngữ pháp/từ vựng Hán-Hàn nhưng kẹt đọc/viết kanji + pitch accent; SDT competence). | Travel là hook awareness KHÔNG lead paywall ← Mode A C6 + Mode B C5 (8.81M lượt/2024) + hvu anti-persona travel-phrase (WTP/retention thấp). | OCR để phụ (SS5 slot 5) ← brief USP #3 + landscape (Papago mạnh photo-translate, nội bộ OCR views thấp). | AI không dùng làm khác biệt ← brief USP #6 + Mode B competitive_reality (feature-parity). | Offline/no-ads/sync là message Premium (SS7, promo_text) ← brief USP #4 + Mode A finding review KR 3★ 'quảng cáo nhiều' (C2/C11). | HARD GATE không hứa từ điển KO ← Mode A 'HARD GATE/PMF RISK' + Mode B C9 (170K nghi là kho JA→EN) + landscape (SS1 KO nhưng SS2/SS3 EN). | Play title = 30 ký tự (không 50) ← memory 'reference_mazii_aso_copy_facts'. | Keyword greenfield (đầu tư metadata sớm) ← landscape (organic KR ~100% Explore, Search T6 chỉ 21 visitor). | Fix screenshot P0 (trùng/hoán caption, thiếu hero, tablet) ← landscape keyword_findings + recommendations P0. | Product regression risk ← Mode B product-state finding (C11) + memory 'project_mazii_v68_regression'. | Con số user cần verify ← brief USP #5 + memory 'reference_mazii_aso_copy_facts' (1M=users). | Brand-safety tông trung tính ← brief BRAND-SAFETY (nhạy cảm lịch sử Nhật-Hàn) + global bans. | needs_native_review=true ← brand-safety historical sensitivity + honorific register + metadata rewrite chưa qua người Hàn soát.


## J. Caveats data (landscape)

- MARKET-ENTRY, data rất mỏng: iOS spillover 15 tháng chỉ 1.902 install; Android organic (Search+Explore) T6/2026 chỉ 125 install (Search 14 + Explore 111), T4-T5 443 install. KHÔNG đủ cơ sở kết luận PoP/YoY ổn định — chỉ trình baseline (theo yêu cầu task).
- TIMING QUAN TRỌNG: toàn bộ data Android (T4-T5 + T6/2026) là TRƯỚC khi listing ko-KR localized go-live (~12/07/2026) → baseline phản ánh spillover với listing CHƯA localize per-market, KHÔNG phản ánh listing hiện tại. Data sau go-live chưa có trong file được cấp.
- iOS dùng file Pháp cũ (*_2025_Q1-2026.csv) GỒM ASA. KR không có file/chi tiết ASA spend trong scope; framing market-entry = spillover → giả định ASA≈0 nên ASC≈organic (nếu có ASA nhỏ chỉ nằm ở StoreSearch). Không trừ được ASA vì không có data ASA cho KR → con số StoreSearch iOS có thể GỒM một phần paid nếu thực tế có ASA (khả năng thấp).
- Android Search T6 (21 visitor) thấp hơn trung bình tháng T4-T5 (~72) — chênh lệch ở mức volume rất thấp, KHÔNG kết luận trend (nhiễu low-volume).
- Android 'Ads' (UAC paid) ĐÃ LOẠI khỏi organic theo scope ASO: T6 160 visitor/31 install; T4-T5 648/104. Đây là paid, ngoài scope — chỉ ghi context.
- Play KHÔNG có tầng Impression → funnel Android chỉ PPV→Install (không có PPV rate). iOS: install_cr ưu tiên đọc Install/Impression (per KB asc-methodology §2.1); AppReferrer & WebReferrer có Impr=PPV (Apple đếm referral impression = page view) nên PPV/Impr=100% là bản chất, không phải lỗi.
- Metadata TEXT ko-KR (short description, keyword field, full description), rating, số review, review sentiment, update frequency KHÔNG đọc trực tiếp được trong fan-out (agent không pull MCP/store). Chỉ có: screenshot counts (manifest.json), nội dung 7 screenshot (đọc PNG), và Title (WebSearch). → ASO score chỉ verified một phần (observable-only), biên rộng.
- [CẦN verify Product] mức phủ nghĩa TIẾNG HÀN của từ điển: SS1 hiện nghĩa tiếng Hàn nhưng SS2/SS3 hiện nghĩa tiếng Anh; kho marketing ghi 170K JA→EN (không phải JA→KO). Metadata KHÔNG được hứa 'từ điển Nhật-Hàn lớn' tới khi Product xác nhận coverage.
- Đối thủ portfolio nội bộ [Tier B, suy từ package com.eup.heyjapan]: HeyJapan + Todaii cùng nhà eUp → không phải đối thủ ngoại; cần Product/Leader xác nhận để tránh sai landscape và cân nhắc cannibalization keyword nội bộ.
- Keyword landscape từ WebSearch = ĐỊNH TÍNH (intent + đối thủ), CHƯA có keyword volume/difficulty số cho KR (không có kw Volume/Ranking nội bộ cho thị trường này). Cần bổ sung volume (Keyword Planner ko-KR) ở phase metadata để chốt ưu tiên.
- Brand-safety: đã tuân — mọi keyword/angle giữ tông trung tính, functional (exam/JLPT + utility + learning); KHÔNG framing 'Nhật hoá', KHÔNG so sánh tiêu cực Hàn↔Nhật, KHÔNG đụng tôn giáo/LGBTQ+/hôn nhân.
- Con số quy mô user (~5.5M/năm, ~555K người học tiếng Nhật KR) CHƯA verify trong scope — nếu dùng trong screenshot social-proof/metadata phải verify trước (1M=users, không phải số mục từ).
