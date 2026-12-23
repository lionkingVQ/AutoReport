# Đề xuất ASO Entry — Myanmar (MM) [my-MM]

> **Report Date:** 22/07/2026 | **Period:** Entry (baseline iOS 2025→03/2026 + Android T4-T6/2026)
> **Nguồn:** Research (JTBD/SDT + PMF/HVU) + ASO landscape + audit listing Play live 12/07
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** ua-aso-specialist + researcher (workflow aso-entry-4mkt, 16 agents song song)
> **Yêu cầu bởi:** Leader MKT - LuongTD

> ⚠️ **Trạng thái: DRAFT — chờ Leader duyệt trước khi design/ghi lên store.** Đây là market-entry (listing Play đã live nhưng chưa tối ưu, data mỏng).

---

## A. Baseline & Landscape (hiện trạng)

- ASO score hiện tại: 60/100 — Ước tính biên RỘNG 55-68/100, độ tin cậy THẤP — market-entry, thiếu data. CHỈ Tầng 2 Visual chấm được (~17/25): localization tiếng Miến đầy đủ 8/8 screenshot = mạnh; nhưng sequencing đặt JLPT ở vị trí 8 + first-3 chỉ Dictionary + chưa chạm segment 'đi Nhật' = trừ điểm; slot video/8-frame chưa tận dụng. Tầng 1 (metadata text: title/short/long desc) KHÔNG có trong file cấp → không chấm. Tầng 3 (rating/review/health/product-fit) không pull data → không chấm. Số 60 = midpoint giả định, KHÔNG dùng để kết luận, cần data metadata text + rating để chốt.
- Store CR: Android organic (Search+Explore) blended 54,8% (Apr-Jun 2026), tách: Search 67,0% · Explore 34,1% — chênh lệch lớn nên đọc theo source, không blend. iOS organic (Impr→Install) tổng 8,6%, StoreSearch 11,6%. Android footprint >> iOS (organic install Apr-Jun: Android 4.311 vs iOS ~118/tháng). Peer benchmark Play (Sách & tài liệu tham khảo) P50 CR ~58-66% → Search MM ngang/trên peer; Explore MM dưới peer.

| Traffic source | Impr | PPV | Install | PPV rate | Install CR |
|--|--|--|--|--|--|
| iOS StoreSearch (organic, 2025-01→2026-03) | 14326 | 822 | 1659 | 5,7% | 11,6% (Impr→Install). CR/PPV = 201,8% >100% = artifact PPV undercount → KHÔNG dùng |
| iOS Browse (organic) | 5941 | 155 | 36 | 2,6% | 0,6% (Impr→Install) |
| iOS AppReferrer (organic) | 182 | 182 | 63 | 100% (referrer: Impr=PPV, quirk) | 34,6% (Impr→Install) |
| iOS WebReferrer (organic) | 13 | 13 | 8 | 100% (referrer: Impr=PPV, quirk) | 61,5% (Impr→Install) |
| iOS TỔNG 4-source (organic) | 20462 | 1172 | 1766 | 5,7% | 8,6% (Impr→Install). StoreSearch = 70% impr / 94% install → iOS MM gần như chỉ StoreSearch |
| Android Search (organic, Apr-Jun 2026) |  | 4953 | 3318 | n/a (Play không có tầng Impression) | 67,0% (visitor→install) |
| Android Explore (organic, Apr-Jun 2026) |  | 2916 | 993 | n/a (Play không có tầng Impression) | 34,1% (visitor→install) |
| Android organic TỔNG (Search+Explore, Apr-Jun 2026) |  | 7869 | 4311 | n/a | 54,8% blended — mix-driven (Search 67% vs Explore 34%), KHÔNG đọc 1 chỉ số blend |
| Android Ads/UAC (paid — LOẠI khỏi organic, chỉ context) |  | 1005 | 351 | n/a | 34,9% — paid, không tính vào ASO organic |

**Keyword strategy:** ## Keyword Strategy Artifact — Myanmar (my-MM), Google Play (chính)

**Nguyên tắc:** VIẾT LẠI bản ngữ, KHÔNG dịch. User MM độ thạo EN thấp → ưu tiên tiếng Miến (Burmese, Unicode — KHÔNG Zawgyi); giữ song song thuật ngữ Latin high-recognition (JLPT, N5, Kanji) vì user gõ trực tiếp.

### Top keywords theo cụm intent

| # | Keyword (Burmese) | Latin/EN song hành | Cụm intent | Ưu tiên field | Relevance |
|---|---|---|---|---|---|
| 1 | ဂျပန်စာ | Japanese / Nihongo | Learn-general (volume cao) | Title/Short | 10/10 |
| 2 | ဂျပန် အဘိဓာန် / ဂျပန်-မြန်မာ အဘိဓာန် | Japanese Myanmar dictionary | Dictionary (core Mazii) | Title/Short | 10/10 |
| 3 | JLPT | JLPT N5 N4 N3 N2 N1 | Exam (intent thương mại cao nhất) | Title/Short/Long | 10/10 |
| 4 | ဂျပန်စာမေးပွဲ | JLPT test/exam | Exam | Short/Long | 9/10 |
| 5 | Kanji / ခန်းဂျီး | kanji, stroke | Learn/dictionary | Long | 8/10 |
| 6 | ဂျပန်လို ဘာသာပြန် | Japanese translate | Dictionary/translation | Long | 8/10 |
| 7 | ဂျပန်စာ လေ့လာ / သင် | learn Japanese | Learn-general | Long | 8/10 |
| 8 | ဂျပန်သွား / အလုပ် | work in Japan, SSW, TITP | Work-adjacent (long-tail high-intent) | Long/Screenshot | 8/10 |
| 9 | offline အဘိဓာန် | offline dictionary | Value-prop (Premium) | Long | 7/10 |

### Intent → mapping asset
- **Exam (JLPT/N4-N5/work):** cầu thương mại lớn nhất MM → PHẢI lên first-3 screenshot + Title/Short. Angle: "JLPT N5-N1 có hệ thống — chuẩn bị đi Nhật (SSW/TITP)".
- **Dictionary:** giữ làm frame hero (định vị lõi Mazii) + Title.
- **All-in-one:** đòn bẩy trong Long Desc + short desc — vì đối thủ MM đều single-purpose.

### Gap / white-space (execution-based, KHÔNG bịa feature gap)
- Đối thủ phân mảnh: dictionary-thuần vs vocab-JLPT-thuần vs course-gated. Mazii = **all-in-one localize tiếng Miến** (dictionary + JLPT hệ thống + luyện Kanji + ví dụ/ngữ pháp) → tuyên bố được trong title/short mà đối thủ không tuyên bố nổi.
- Migii mạnh JLPT nhưng (theo research) English UI → **"100% tiếng Miến"** là differentiator.
- Duolingo không có path Nhật-từ-Miến → **"học Nhật bằng tiếng Miến, không cần giỏi tiếng Anh"** là angle riêng.

### Flag [CẦN verify Product] cho metadata phụ thuộc ngôn ngữ bản địa
- Nghĩa từ điển Nhật→Miến (screenshot cho thấy CÓ, cần xác nhận coverage) · ngữ pháp/ví dụ có giải thích tiếng Miến · AI có hỗ trợ tiếng Miến · gói/pricing MM (chưa định nghĩa → claim "offline/no-ads Premium" phải chờ tier).

**Keyword / audit findings:**
- AUDIT LISTING LIVE (Play my-MM, 8/8 phone screenshots): TẤT CẢ đã localize tiếng Miến — caption tiếng Miến + UI app + nghĩa từ điển hiển thị tiếng Miến (không phải default English). Đây là bằng chứng app CÓ nghĩa từ điển Nhật→Miến + nhãn điều hướng tiếng Miến [CẦN verify Product: coverage thật trong app vs chỉ mockup screenshot].
- Story order hiện tại: [1-4] Dictionary (tra cứu + nghĩa + Kanji/stroke + ví dụ) → [5] Grammar → [6] Media/luyện phát âm → [7] AI hội thoại → [8] JLPT N5-N1 100 đề. Vấn đề: JLPT — angle mạnh nhất cho audience MM (SSW/TITP/du học đi Nhật) — nằm CUỐI (vị trí 8), KHÔNG vào first-3 (first-3 = CTR driver).
- First-3 screenshot toàn Dictionary; chưa frame nào chạm intent 'đi Nhật làm việc/du học' (SSW/TITP, JLPT N4-N5) dù đây là cầu chính ở MM (Myanmar ~10% nguồn SSW của Nhật; yêu cầu ngôn ngữ tối thiểu JLPT N4/JFT-Basic).
- AI ở vị trí 7 (không lead — khớp guidance feature-parity). OCR camera KHÔNG xuất hiện trong screenshot (khớp guidance: OCR là angle phụ) — giữ nguyên.
- Metadata TEXT (title / short desc / long desc tiếng Miến) KHÔNG có trong file được cấp (manifest chỉ chứa ảnh screenshot) → chỉ audit được visual, chưa audit được text.
- Keyword landscape MM = 3 cụm intent: (a) Dictionary/translation — ဂျပန် အဘိဓာန်, 'Japanese Myanmar dictionary', ဂျပန်လို ဘာသာပြန် (volume generic cao, nhiều đối thủ); (b) JLPT exam — 'JLPT', 'JLPT N5/N4', ဂျပန်စာမေးပွဲ (intent thương mại cao nhất cho lao động/du học); (c) Learn Japanese general — ဂျပန်စာ, ဂျပန်စာ လေ့လာ, Nihongo.
- Cụm long-tail high-intent chưa ai target trực tiếp: 'ဂျပန်သွား' (đi Nhật), SSW, TITP/ginou (thực tập kỹ năng) — gắn XKLĐ, đúng segment footprint Android MM.
- GAP/white-space: đối thủ MM phân mảnh theo 1 chức năng — dictionary thuần (Pasawahan 'Myanmar Japanese Dictionary', HMK JP-MM, Dict.land: offline, chỉ dịch, không JLPT/learning), vocab JLPT thuần (JLPT Vocab Myanmar/ATW, MJ Space, Shiraberukun), course gated activation-code (Nihongo Myanmar). KHÔNG có app all-in-one localize tiếng Miến → Mazii USP #1 (all-in-one) + #2 (JLPT hệ thống) = khác biệt execution-based, KHÔNG cần bịa feature gap.
- Migii JLPT (cùng eUp group, test bank JLPT mạnh) theo research CHƯA localize UI tiếng Miến (English UI) → 'toàn bộ tiếng Miến' là đòn bẩy execution của Mazii. Duolingo không có path học Nhật từ tiếng Miến (cần nền English) → yếu với user MM độ thạo EN thấp → củng cố ưu thế bản ngữ của Mazii.

## B. Positioning angle (đề xuất)

Định vị MM (research-driven): "Mazii — người bạn đồng hành luyện thi JLPT & tiếng Nhật thực dụng để đi Nhật", all-in-one bằng tiếng Miến bản ngữ. Trục chính = JLPT/kỳ thi làm cửa ngõ sinh kế-di cư (SSW/TITP/du học), KHÔNG phải hobby/anime. Bằng chứng: (a) JTBD functional+social job = đạt chứng chỉ mở khóa visa/việc làm, có deadline thật — JLPT 2 kỳ/năm (T7 & T12) tại Yangon/Mandalay, ~40.000 hồ sơ/kỳ (Mode B C6); (b) segment #1 = ứng viên SSW/TITP (SSW MM 19.059 tới 6/2024, +60,5% nửa năm — Mode B C2); pool learner ~100.315, hạng 9 toàn cầu (Mode B C1); (c) white-space: không app quốc tế nào localize tiếng Miến all-in-one dictionary+JLPT+learning (landscape/Mode B C7/C12); (d) khác biệt = EXECUTION (all-in-one + 100% tiếng Miến + cộng đồng/đọc báo), KHÔNG dùng AI làm differentiator vì feature-parity (USP #6, competitors.md C12); (e) footprint xác nhận kênh: Android organic ~3.032 install T4-T5/2026, có tháng vượt Nhật (landscape reconcile, Mode B C8). Dictionary (ဂျပန်စာ/အဘိဓာန်) giữ vai anchor keyword volume cao + core identity toàn cầu; JLPT nâng từ vị trí 8 (listing live) lên first-3. Toàn bộ framing TÍCH CỰC-TRUNG LẬP tuyệt đối (brand-safety MM: chính trị cực nhạy cảm).

**Target segments:** #1 Ứng viên lao động chuẩn bị đi Nhật (SSW/TITP) — intent + tần suất + reachability cao, là cầu nối vào segment foreigners-in-japan (monetize khi ở Nhật), #2 Du học sinh tương lai (ryugaku) N5→N2 — retention dài nhất (ladder N5→N1), gia đình có thể chi, #3 Người tự học JLPT trong nước (nhân viên cty Nhật/định hướng nghề) — intent JLPT rõ, theo mùa thi T7/T12, ANTI-PERSONA: người học tài tử/hobby (anime, không mục tiêu thi/đi Nhật) — WTP ~0, retention thấp; KHÔNG thiết kế ASO quanh nhóm này, ANTI-PERSONA: người kỳ vọng thanh toán thẻ quốc tế / nền English — quy mô cực nhỏ ở MM, đã ở English bubble

**Quyết định ngôn ngữ metadata:** Chọn tiếng Miến (Burmese, Unicode — my-MM) cho CẢ iOS + Android. Lý do: (1) độ thạo EN của dân số 'very low' (EF EPI 2024 hạng 95, band 'very low' — Mode A/B C7) → bản ngữ quyết định khả năng hiểu & convert, KHÔNG dựa vào EN; (2) listing Play my-MM đã live ~12/07/2026 và 8/8 screenshot hiển thị caption + UI + nghĩa tiếng Miến = bằng chứng app HỖ TRỢ locale này (coverage in-app [CẦN verify Product]); (3) footprint organic MM chủ yếu Android tiếng Miến (Mode B C8). GIỮ NGUYÊN thuật ngữ Latin high-recognition (JLPT, N5–N1, Kanji, Mazii, Nihongo, NAT-TEST, SSW, offline, mock) vì user gõ trực tiếp bằng Latin. VIẾT LẠI bản địa, KHÔNG dịch máy → needs_native_review=true (soát người bản ngữ + test render Zawgyi/Unicode). QUAN TRỌNG: nếu Product xác nhận CHƯA đủ coverage nghĩa Nhật→Miến, VẪN giữ metadata tiếng Miến (UI/khung điều hướng có Miến) nhưng LOẠI claim 'ဂျပန်-မြန်မာ အဘိဓာန်', chuyển sang JLPT/luyện đề/Kanji/tra Nhật-Anh (không phụ thuộc ngôn ngữ bản địa) — dùng short_desc variant_b fallback.

> ⚠️ **Cần người bản địa soát tiếng Miến trước khi ship.**


## C. Metadata đề xuất

### iOS (App Store)

**Title** (27/30 ký tự)
- Đề xuất A: `Mazii: ဂျပန်စာ JLPT အဘိဓာန်`  
  *EN:* Mazii: Japanese, JLPT, Dictionary
- Keywords: ဂျပန်စာ (Japanese), JLPT, အဘိဓာန် (dictionary)
- Lý do: Algorithm: iOS index title mạnh nhất → nhồi 3 cụm keyword volume/intent cao nhất (ဂျပန်စာ + JLPT + အဘိဓာန်, đều 10/10 relevance trong keyword artifact). User: brand-first giữ nhận diện Mazii + 3 từ user gõ trực tiếp. Evidence: 3 cụm intent landscape (dictionary/JLPT/learn-general). iOS footprint MM rất nhỏ nhưng gần như chỉ StoreSearch (94% install) → title-keyword quyết định.
- Đề xuất B (A/B): `ဂျပန်စာ အဘိဓာန်: Mazii JLPT (keyword-first, front-load ဂျပန်စာ)`

**Subtitle** (30/30 ký tự)
- Đề xuất A: `N5–N1 လေ့ကျင့်၊ ဘာသာပြန် Kanji`  
  *EN:* N5–N1 practice, translate, Kanji
- Keywords: N5–N1, လေ့ကျင့် (practice), ဘာသာပြန် (translate), Kanji
- Lý do: Algorithm: subtitle iOS được index → dùng TỪ MỚI không lặp title (tránh phí keyword) — thêm N5-N1, luyện tập, dịch, Kanji. User: bổ nghĩa 'luyện thi + tra/dịch' cho hero JLPT ở title. Evidence: cụm exam + dictionary/translation (keyword artifact).
- Đề xuất B (A/B): `ဂျပန်လို လေ့လာ • N5–N1 အခမဲ့ (learn in Japanese • N5–N1 free)`

**Keyword field (iOS, 100)** (91/100 ký tự)
- Đề xuất A: `ဂျပန်စာမေးပွဲ,N5,N4,N3,N2,N1,ဂျပန်လို,လေ့လာ,Nihongo,ခန်းဂျီး,ဂျပန်သွား,NAT-TEST,SSW,offline`  
  *EN:* JLPT-exam, N5..N1, in-Japanese, learn, Nihongo, Kanji(Burmese), go-to-Japan, NAT-TEST, SSW, offline
- Keywords: ဂျပန်စာမေးပွဲ (JLPT exam), N5/N4/N3/N2/N1, ခန်းဂျီး (Kanji), ဂျပန်သွား (go to Japan), NAT-TEST, SSW, Nihongo, offline
- Lý do: Algorithm: iOS-only, comma-separated không space (Apple bỏ qua space → tiết kiệm), KHÔNG lặp từ đã có ở title/subtitle. User: phủ long-tail high-intent chưa ai target (ဂျပန်သွား/SSW — Mode A/landscape), từng cấp N5..N1, kỳ NAT-TEST (MM dùng cả 2 kỳ). Evidence: keyword artifact cụm exam + work-adjacent; landscape 'long-tail chưa ai target'.
- Đề xuất B (A/B): `Thay 'SSW' bằng 'TITP' nếu Product xác nhận cụm TITP/ginou có volume cao hơn ở MM`

**Promotional text (170)** (127/170 ký tự)
- Đề xuất A: `ဂျပန်စာအခြေခံကနေ JLPT N1 အထိ တစ်အက်ပ်တည်း — အဘိဓာန်၊ N5–N1 လေ့ကျင့်ခန်း၊ mock စာမေးပွဲ၊ Kanji လေ့ကျင့်။ အခမဲ့ + အင်တာနက်မလိုဘဲ။`  
  *EN:* From Japanese basics to JLPT N1 in one app — dictionary, N5–N1 practice, mock exam, Kanji practice. Free + works without internet.
- Keywords: không index (iOS promo text KHÔNG index) — tối ưu đọc/thuyết phục
- Lý do: Algorithm: iOS promo_text KHÔNG index + cập nhật được không cần review → dùng cho message mùa thi/CTA. User: gói trọn 'từ cơ bản đến N1 trong 1 app' (all-in-one) + free + offline (value ngay). Evidence: USP #2/#4. Cập nhật đẩy mạnh trước kỳ T7/T12.
- Đề xuất B (A/B): `Biến thể mùa thi: 'JLPT ဇူလိုင်/ဒီဇင်ဘာ အတွက် အခုကတည်းက လေ့ကျင့်ပါ...' (chuẩn bị cho kỳ T7/T12)`

**Description outline:**
iOS description KHÔNG index keyword → tối ưu ĐỌC/THUYẾT PHỤC, không nhồi keyword. Bố cục: (1) Hook 2 dòng đầu (hiện trước 'more'): ဂျပန်စာ tra cứu + JLPT luyện thi trong 1 app, 100% tiếng Miến. (2) JLPT block: N5→N1, 100 đề + mock exam mô phỏng thi thật; framing 'chuẩn bị đi làm/học ở Nhật' TRUNG LẬP. (3) Dictionary block: nghĩa + ví dụ + Kanji [CẦN verify Product coverage nghĩa Miến]. (4) Value: offline + không quảng cáo + đồng bộ đa thiết bị Android/iOS/Web. (5) All-in-one recap + cộng đồng/đọc báo. (6) CTA 'အခမဲ့ စတင်ပါ'. KHÔNG con số user/tải chưa verify (USP #5).


### Android (Google Play)

**Title** (27/30 ký tự)
- Đề xuất A: `Mazii: ဂျပန်စာ JLPT အဘိဓာန်`  
  *EN:* Mazii: Japanese, JLPT, Dictionary
- Keywords: ဂျပန်စာ (Japanese), JLPT, အဘိဓာန် (dictionary)
- Lý do: Algorithm: Play title index MẠNH + limit THỰC = 30 ký tự (KHÔNG phải 50 như brief — đã điều chỉnh, xem risks). 3 cụm keyword cao nhất. User: brand + 3 từ gõ trực tiếp. Evidence: keyword artifact (ဂျပန်စာ/JLPT/အဘိဓာန် = 10/10).
- Đề xuất B (A/B): `ဂျပန်စာ အဘိဓာန်: Mazii JLPT N5 (keyword-first, front-load để Play index; 30 ký tự)`

**Short description (80, indexed)** (66/80 ký tự)
- Đề xuất A: `JLPT N5–N1 လေ့ကျင့် + mock စာမေးပွဲ၊ ဂျပန်-မြန်မာ အဘိဓာန်၊ offline`  
  *EN:* JLPT N5–N1 practice + mock exam, Japanese–Myanmar dictionary, offline
- Keywords: JLPT, N5–N1, စာမေးပွဲ (exam), mock, ဂျပန်-မြန်မာ အဘိဓာန် (JP-MM dictionary), offline
- Lý do: Algorithm: Play short_desc ĐƯỢC INDEX + hiển thị nổi → dồn cụm JLPT (intent thương mại cao nhất) lên đầu, kèm dictionary + offline. User: dẫn bằng hero MM (JLPT/đi-Nhật). Evidence: landscape P0 (đưa JLPT lên đầu, Explore CR 34,1% dưới peer P50 ~58% cần cải thiện). LƯU Ý: 'ဂျပန်-မြန်မာ အဘိဓာန်' là claim phụ thuộc ngôn ngữ → [CẦN verify Product]; nếu chưa đủ coverage dùng fallback ở variant_b.
- Đề xuất B (A/B): `Fallback an toàn (nếu chưa verify nghĩa Miến): 'JLPT N5–N1 လေ့ကျင့်၊ mock စာမေးပွဲ၊ ဂျပန်စာ အဘိဓာန်၊ ခန်းဂျီး၊ offline' | HOẶC biến thể A/B dictionary-led: 'ဂျပန်-မြန်မာ အဘိဓာန်၊ ခန်းဂျီး၊ JLPT N5–N1 လေ့ကျင့်၊ အခမဲ့ offline'`

**Long description outline (density 2-3%):**
Density mục tiêu 2-3% cho cụm: ဂျပန်စာ, ဂျပန် အဘိဓာန်/ဂျပန်-မြန်မာ အဘိဓာန်, JLPT (N5-N1), ဂျပန်စာမေးပွဲ, ခန်းဂျီး, ဂျပန်လို ဘာသာပြန်, ဂျပန်သွား/အလုပ်, offline. Bố cục: (1) Hook 1-2 câu: ဂျပန်စာ + JLPT all-in-one, 100% tiếng Miến, không cần giỏi tiếng Anh (đòn bẩy vs Migii English-UI & Duolingo cần nền EN). (2) JLPT prep: N5→N1, 100 đề, mock exam; 'chuẩn bị đi làm/học ở Nhật' TRUNG LẬP. (3) Dictionary + Kanji + ví dụ [CẦN verify Product coverage nghĩa Miến]. (4) All-in-one vs đối thủ single-purpose (execution differentiation, KHÔNG bịa feature gap). (5) Offline + no-ads + đa nền tảng. (6) Cộng đồng + đọc báo tiếng Nhật. (7) CTA. Rải keyword tự nhiên đầu+giữa (Play index long desc), TRÁNH keyword stuffing (Play phạt). Mọi feature phụ thuộc tiếng Miến gắn [CẦN verify Product]. KHÔNG con số user chưa verify.


## D. Screenshot brief (chưa render — chờ duyệt)


**Frame 1 — First-3 / CTR Hook (Clarity)**  
- Caption: “ဂျပန်စာ + JLPT — တစ်အက်ပ်တည်း” (*EN:* Japanese + JLPT — all in one app)  
- Màn hình: Màn Home/Search: ô tra cứu + entry JLPT + menu tính năng (all-in-one)  
- Painpoint/lý do: Đối thủ MM phân mảnh 1-chức-năng → user không rõ app nào lo trọn; frame này làm rõ 'all-in-one' — JTBD (định danh nhanh): app phủ cả tra cứu + luyện thi (USP #1 all-in-one, white-space landscape C7/C12); phủ 2 cụm keyword volume cao nhất (ဂျပန်စာ + JLPT). First-3 = CTR driver.  
- Ghi chú thiết kế: Unicode Burmese (KHÔNG Zawgyi), QA render trên máy Unicode & Zawgyi; mascot Mazii + màu brand; text lớn đọc được ở thumbnail; TUYỆT ĐỐI không quốc kỳ/biểu tượng chính trị-quân đội.

**Frame 2 — First-3 / Clarity → JLPT hero**  
- Caption: “JLPT N5–N1 လေ့ကျင့်ခန်း ၁၀၀+” (*EN:* 100+ JLPT N5–N1 practice sets)  
- Màn hình: Danh sách đề JLPT theo cấp (level selector N5→N1 + list 100 đề)  
- Painpoint/lý do: Job chức năng cốt lõi = đạt JLPT để mở visa/việc làm (deadline kỳ thi) — Mode A/B — Hero intent MM (Mode B C2/C6: SSW/TITP + ~40k hồ sơ/kỳ). USP #2 luyện thi hệ thống 100 đề. Đưa JLPT từ vị trí 8 (listing live) lên first-3 = fix P0 landscape (Explore CR dưới peer).  
- Ghi chú thiết kế: Hiện con số '100+ đề' + badge cấp N5..N1; có thể ghi '15 đề miễn phí' NẾU Product xác nhận gating hiện tại [CẦN verify pricing]; neutral; Unicode QA.

**Frame 3 — First-3 / Differentiation**  
- Caption: “တကယ့်စာမေးပွဲပုံစံ Mock Test” (*EN:* Mock test in the real-exam format)  
- Màn hình: Giao diện mock exam: đồng hồ đếm giờ + điểm số + mô phỏng đề thi thật  
- Painpoint/lý do: Chuẩn bị đi Nhật (SSW/TITP/du học) cần đo sẵn sàng như thi thật; ngưỡng N4-N5 — Differentiation execution (mô phỏng thi thật) + chạm job xã hội 'chứng minh năng lực để được tuyển đi Nhật' (Mode B). SDT competence: khoe điểm mock.  
- Ghi chú thiết kế: Dòng phụ trung lập 'ဂျပန်မှာ အလုပ်/ကျောင်း အတွက်' (work/study in Japan) — KHÔNG chính trị/quân sự; Unicode QA.

**Frame 4 — Feature depth**  
- Caption: “ဂျပန်-မြန်မာ အဓိပ္ပာယ် + ဥပမာ” (*EN:* Japanese–Myanmar meaning + examples)  
- Màn hình: Chi tiết từ: nghĩa tiếng Miến + ví dụ câu + cách đọc  
- Painpoint/lý do: PAINPOINT #1: EN 'very low' (EF EPI hạng 95) → cần giải nghĩa tiếng Miến (Mode A) — Giải painpoint lớn nhất + differentiator vs Migii (English UI) & Duolingo (cần nền EN). Screenshot live đã hiển thị nghĩa Miến = bằng chứng app hỗ trợ, nhưng coverage [CẦN verify Product].  
- Ghi chú thiết kế: PHỤ THUỘC verify Product coverage nghĩa Nhật→Miến. NẾU chưa đủ → đổi sang 'ဂျပန်-အင်္ဂလိပ် အဘိဓာန်' hoặc nhấn Kanji/ví dụ (không hứa nghĩa Miến). Frame nhiều chữ Miến → Unicode QA gắt nhất.

**Frame 5 — Feature depth**  
- Caption: “ခန်းဂျီး ရေးထုံး လေ့ကျင့်” (*EN:* Practice Kanji stroke order)  
- Màn hình: Màn luyện viết Kanji: thứ tự nét + animation viết tay  
- Painpoint/lý do: Học Kanji là rào cản lớn cho beginner; SDT competence qua tiến bộ nhìn thấy — USP #1 (luyện viết kanji) — feature depth; keyword ခန်းဂျီး/Kanji. KHÔNG phụ thuộc ngôn ngữ bản địa → claim an toàn không cần verify.  
- Ghi chú thiết kế: Animation nét vẽ; ít chữ → rủi ro font thấp; neutral.

**Frame 6 — Feature depth**  
- Caption: “အင်တာနက်မလို • ကြော်ငြာကင်း” (*EN:* No internet needed • ad-free)  
- Màn hình: Chỉ báo chế độ offline + trải nghiệm không quảng cáo  
- Painpoint/lý do: PAINPOINT #2: chi phí data/kết nối không ổn định (Mode A/B C6, hạ tầng mobile-first) — USP #4 offline + no-ads = value cảm nhận ngay, lý do tải; phù hợp hạ tầng MM. [CẦN verify] offline/no-ads thuộc Premium → KHÔNG hứa 'toàn bộ miễn phí' nếu core bị gate.  
- Ghi chú thiết kế: Icon offline/no-ads rõ; NẾU là Premium → ghi rõ 'Premium'; Unicode QA.

**Frame 7 — Feature depth (engagement / secondary hook)**  
- Caption: “ဂျပန်သတင်း ဖတ်ရှု လေ့လာ” (*EN:* Read & learn from Japanese news)  
- Màn hình: Mục đọc báo/nội dung tiếng Nhật (news feed + tra từ inline)  
- Painpoint/lý do: Duy trì động lực/tần suất; anime/nội dung là secondary hook (Mode A: cohort thứ yếu, không lead hero) — USP #1 (đọc báo trong app) + engagement; giữ anime/nội dung ở vai PHỤ (không lead hero — Mode A). Củng cố all-in-one.  
- Ghi chú thiết kế: Nội dung mẫu TRUNG LẬP (không chính trị/tôn giáo/sắc tộc); Unicode QA.

**Frame 8 — Social proof + CTA**  
- Caption: “အခမဲ့ စတင်ပါ — တိုးတက်မှု မြင်ရ” (*EN:* Start free — see your progress)  
- Màn hình: Dashboard tiến độ học (streak/level/điểm mock) + nút bắt đầu  
- Painpoint/lý do: SDT competence (thấy tiến bộ) + hạ rào cản dùng thử — CTA + competence loop (khoe tiến bộ mock/level — Mode A). Social proof định lượng GẮN CỜ: review MM mỏng + con số '5.5M/1M' chưa verify (USP #5) → KHÔNG in số user; dùng progress + free CTA.  
- Ghi chú thiết kế: KHÔNG hiển thị con số user/tải chưa verify; nếu dùng sao rating phải khớp store thực (~4,6 nhưng n nhỏ); neutral; Unicode QA.

## E. A/B test đề xuất

| Test | Variant A | Variant B | Metric | Priority |
|--|--|--|--|--|
| First-3 screenshots: thứ tự hero (Android ưu tiên, đo cả iOS StoreSearch) | Frame1 = All-in-one clarity → Frame2 JLPT N5–N1 → Frame3 Mock/đi-Nhật (đề xuất) | Frame1 = Dictionary (định vị lõi Mazii) → Frame2-3 JLPT (giữ core identity + keyword volume) | Play store-listing CR (đặc biệt Explore 34,1% đang dưới peer P50 ~58%) + install organic Search | P0 |
| short_desc (Android) / subtitle (iOS): góc dẫn | JLPT-led (proposed): 'JLPT N5–N1 လေ့ကျင့် + mock ...' | Dictionary-led: 'ဂျပန်-မြန်မာ အဘိဓာန်၊ ခန်းဂျီး၊ JLPT ...' | Search visitor→install (Android đang 67%) + keyword ranking JLPT vs အဘိဓာန် | P0 |
| Title: brand-first vs keyword-first | 'Mazii: ဂျပန်စာ JLPT အဘိဓာန်' (brand-first) | 'ဂျပန်စာ အဘိဓာန်: Mazii JLPT' (keyword-first, front-load ဂျပန်စာ để Play index) | Keyword ranking ဂျပန်စာ/အဘိဓာန် + impression→install CR | P1 |

## F. Recommendations nâng cấp listing (từ landscape)

| Priority | Action | Target metric | Timeline |
|--|--|--|--|
| P0 | Re-sequence 8 screenshot Play my-MM: đưa JLPT (đang ở vị trí 8) + angle 'ဂျပန်စာ thực dụng để đi Nhật (SSW/TITP, JLPT N4-N5)' vào first-3. Giữ frame 1 = Dictionary (định vị lõi), frame 2-3 = JLPT hệ thống + practical-for-Japan. Đây là cầu chính ở MM (Myanmar ~10% nguồn SSW của Nhật; ngưỡng ngôn ngữ N4). | Play store-listing CR (đặc biệt Explore CR 34,1% đang dưới peer P50 ~58%) + Install organic | Sprint này (1-2 tuần) |
| P0 | Audit + tối ưu metadata TEXT tiếng Miến (title/short desc) quanh cụm keyword ဂျပန်စာ + အဘိဓာန် + JLPT; tuyên bố 'all-in-one' (dictionary + JLPT + học) mà đối thủ single-purpose không tuyên bố được. LƯU Ý: text hiện tại không có trong file cấp → verify text đang live trước rồi mới sửa. | Keyword coverage/ranking cho ဂျပန်စာ, ဂျပန် အဘိဓာန်, JLPT; Search visitor→install (đang 67%) | Sprint này |
| P0 | Verify + test render font Burmese (Unicode vs Zawgyi) trên TẤT CẢ caption screenshot + metadata, trên nhiều thiết bị MM. Rủi ro kỹ thuật: caption vỡ chữ = mất CTR toàn bộ listing. | Tính đọc được caption (thumbnail/3-second test) → CTR | Trước khi đẩy bản re-sequence |
| P1 | Thêm 1 frame nhắm segment lao động/du học đi Nhật: 'ဂျပန်သွား + JLPT N5-N4' (execution differentiation vs đối thủ phân mảnh). Trung lập tuyệt đối — KHÔNG quốc kỳ/biểu tượng chính trị-quân đội, không nhắc sắc tộc-tôn giáo (brand-safety MM). | CR segment high-intent + Install organic Search | 2-4 tuần |
| P1 | Bổ sung/tối ưu Long Desc tiếng Miến nhấn: all-in-one + offline + '100% tiếng Miến, không cần giỏi tiếng Anh' (đòn bẩy vs Migii English-UI & Duolingo cần nền English). Gắn [CẦN verify Product] cho claim nghĩa từ điển/ngữ pháp/AI phụ thuộc tiếng Miến trước khi hứa. | Keyword density Long Desc (Android indexed) + CR product page | 2-4 tuần |
| P2 | Test Custom Store Listing tách 2 intent: 'Dictionary' vs 'JLPT/đi-Nhật' — đo cụm nào convert cao hơn ở MM (Store Listing Experiment). | CR per listing variant | Backlog (sau khi bản P0 chạy đủ data) |
| P2 | Localize listing iOS sang tiếng Miến NẾU iOS được ưu tiên (hiện footprint iOS rất nhỏ ~118 install/tháng, gần như chỉ StoreSearch) — ưu tiên thấp, dồn lực Android trước. | iOS organic install MM | Backlog |

## G. Rủi ro & dependency

- [CẦN verify Product] Coverage nghĩa từ điển Nhật→Miến + UI tiếng Miến: screenshot live cho thấy CÓ (bằng chứng visual), nhưng coverage in-app chưa xác nhận (mockup vs thật). Mitigation: verify trước publish; nếu chưa đủ → dùng short_desc variant_b fallback + đổi frame 4 (bỏ 'ဂျပန်-မြန်မာ အဘိဓာန်', chỉ hứa JLPT/luyện đề/Kanji/tra Nhật-Anh). ĐÂY LÀ BIẾN QUYẾT ĐỊNH LỚN NHẤT cho positioning.
- [RỦI RO] Font Zawgyi vs Unicode: caption/metadata tiếng Miến có thể vỡ chữ trên máy Zawgyi (còn phổ biến ở MM) → mất CTR toàn listing. Mitigation: chuẩn hóa Unicode + QA render trên cả máy Unicode & Zawgyi TRƯỚC publish; ưu tiên hero ít phụ thuộc text. (Mode A C8)
- [CẦN] Play title limit thực = 30 ký tự, KHÔNG phải 50 như brief yêu cầu — đã điều chỉnh mọi title ≤30 (memory reference_mazii_aso_copy_facts: 'Play title=30 không 50'). Verify limit hiện hành trước submit.
- [RỦI RO] Chồng lấn nội bộ eUp: Migii JLPT (sibling) đã localize tiếng Miến + tích hợp từ điển Mazii, đúng segment JLPT mạnh nhất. Mitigation: điều phối nội bộ làm rõ ranh giới Mazii (all-in-one) vs Migii (JLPT-thuần) TRƯỚC khi dồn lực ASO — đây là câu hỏi phối hợp, KHÔNG phải cạnh tranh ngoài. (landscape/Mode B C7/C12)
- [HYPOTHESIS] JLPT-led first-3 nâng CR (đặc biệt Explore 34,1% dưới peer P50 ~58%). Chưa có A/B MM → cần Store Listing Experiment xác nhận; giữ frame1 clarity all-in-one để không mất anchor keyword dictionary volume cao.
- [CẦN] Pricing/monetization tier MM chưa định nghĩa + rào cản payment rail (kinh tế tiền mặt, Google Pay hạn chế, chuyển tiền quốc tế hạn chế — Mode B C4/C5). Mitigation: metadata KHÔNG hứa 'miễn phí toàn bộ' nếu core JLPT bị gate (15/100 đề free); route Monetization định tier thấp. MM = thị trường ACQUISITION/VOLUME, KHÔNG đặt KPI doanh thu subscription in-market (verdict PMF: FIT LỆCH).
- [RỦI RO] Claim quy mô '5.5M user/năm' hay '1M' — chưa verify (1M có thể là users KHÔNG phải số mục từ — memory). Mitigation: KHÔNG đưa con số user/tải vào metadata/screenshot đến khi verify; frame social-proof dùng progress + free CTA thay con số.
- [BRAND-SAFETY cứng] MM chính trị CỰC nhạy cảm: mọi angle/caption/creative trung lập tuyệt đối — KHÔNG quốc kỳ/biểu tượng chính trị-quân đội, KHÔNG nhắc xung đột sắc tộc-tôn giáo; global bans (tôn giáo/LGBTQ+/hôn nhân). Động lực 'đi Nhật/đổi đời' chỉ framing TÍCH CỰC-TRUNG LẬP ('cơ hội việc làm & học tập ở Nhật').
- [DATA GAP] Keyword volume/ranking MM chưa định lượng (web-derived, directional — không có Sensor Tower/market-metrics MM). Metadata TEXT đang live chưa audit được (manifest chỉ có ảnh screenshot) → verify text live TRƯỚC khi sửa. Rating/review MM mỏng (không có review tiếng Miến) → cần primary research (interview 8-12 học viên JLPT Yangon/Mandalay) nâng confidence 🟡→✅.

## H. Localization notes

Keyword bản địa (Unicode): ဂျပန်စာ (Japanese, volume cao nhất), ဂျပန် အဘိဓာန်/ဂျပန်-မြန်မာ အဘိဓာန် (dictionary core), ဂျပန်စာမေးပွဲ (JLPT exam), ခန်းဂျီး (Kanji), ဂျပန်လို ဘာသာပြန် (translate), ဂျပန်စာ လေ့လာ/သင် (learn), ဂျပန်သွား/အလုပ် (work in Japan — long-tail high-intent), offline အဘိဓာန်. Song hành Latin high-recognition (user gõ trực tiếp): JLPT, N5-N1, Kanji, Nihongo, NAT-TEST, SSW, mock, Mazii. | Tone: thực dụng, khích lệ, tôn trọng nỗ lực tự học; nhấn 'tiến bộ nhìn thấy được' (SDT competence) + 'cơ hội việc làm & học tập ở Nhật' (TRUNG LẬP). Tránh giọng giải trí/anime làm chủ đạo (cohort thứ yếu, WTP thấp — Mode A). | Văn hoá: MM chính trị CỰC nhạy cảm → trung lập tuyệt đối, không quốc kỳ/biểu tượng chính trị-quân đội/xung đột sắc tộc-tôn giáo (Rohingya...); global bans (tôn giáo/LGBTQ+/hôn nhân). Địa lý học tập tập trung Yangon/Mandalay (trung tâm thi JLPT/NAT-TEST); nhịp mùa thi T7 & T12 → đẩy ASO/nội dung trước 2-3 tháng. | Kỹ thuật (BẮT BUỘC): chuẩn hóa Unicode (KHÔNG Zawgyi), test render caption/metadata trên cả máy Unicode & Zawgyi phổ biến ở MM TRƯỚC publish — caption vỡ chữ = mất CTR toàn listing.


## I. Evidence map

positioning JLPT/đi-Nhật ← Mode A (WHY functional/social job) + Mode B C1 (~100.315 learner, hạng 9) + C2 (SSW 19.059, +60,5%) + C6 (~40k JLPT/kỳ). | Hero JLPT vào first-3 ← landscape P0 (JLPT đang ở vị trí 8, first-3 toàn Dictionary) + Mode A synthesis. | Frame1 all-in-one/anchor dictionary ← USP #1 + keyword artifact (ဂျပန်စာ/အဘိဓာန် relevance 10/10) + white-space landscape/Mode B C7. | Metadata tiếng Miến bản ngữ ← Mode A/B EF EPI hạng 95 'very low' (C7) + listing live my-MM. | Unicode-not-Zawgyi + QA render ← Mode A rủi ro kỹ thuật C8. | Nghĩa Nhật→Miến [CẦN verify] ← landscape audit screenshot (hiển thị nghĩa Miến) + cảnh báo cứng brief. | Differentiator EXECUTION (KHÔNG AI) ← USP #6 + competitors.md C12 (feature-parity gồm AI). | Offline/no-ads ← USP #4 + Mode B C6 hạ tầng data hạn chế. | Android-first, bỏ qua iOS ← Mode B C3/C8 (footprint ~3.032, Android>>iOS, có tháng vượt Nhật). | OCR để phụ/ẩn khỏi screenshot ← USP #3 + landscape (OCR không xuất hiện, giữ nguyên). | KHÔNG con số user trong copy ← USP #5 (verify 1M=users). | Không hứa 'miễn phí toàn bộ' + tier thấp ← Mode B C4/C5 payment rail + income; brief pricing chưa định nghĩa. | Brand-safety trung lập tuyệt đối ← brief hard warning + Mode A emotional job (framing tích cực-trung lập). | Migii overlap nội bộ ← Mode B/landscape C7/C12. | Title limit 30 ← memory reference_mazii_aso_copy_facts. | Anti-persona anime/English-bubble ← Mode B hvu_segments rank 4-5. | Mùa thi T7/T12 đẩy ASO ← Mode B C6 + Mode A (JLPT 2 kỳ/năm).


## J. Caveats data (landscape)

- MARKET-ENTRY, data nội bộ MỎNG: không ép PoP/YoY. iOS = baseline full-period 2025-01→2026-03; Android = baseline Apr-Jun 2026. Play có cột 'so với kỳ trước' nhưng kỳ so sánh auto khác độ dài (2mo vs 2mo, 1mo vs 1mo) và không normalize → PoP chỉ directional, KHÔNG đưa vào funnel.
- iOS MM đọc từ file Pháp-cũ (*_2025_Q1-2026.csv, GỒM ASA theo KB §1.1). MM KHÔNG phải thị trường target ASA (paid chỉ chạy ID/JP/VN/TW) → coi iOS MM ≈ organic (ASA≈0), KHÔNG trừ ASA. Nếu Product xác nhận có ASA chạy MM thì phải trừ lại.
- iOS StoreSearch Install/PPV = 201,8% (>100%): PPV undercount (re-download bỏ qua PPV + quirk Suggested Search) → dùng CR Impression→Install làm mẫu số tầng, KHÔNG dùng PPV. Referrer sources Impr=PPV (quirk landing thẳng product page).
- Android KHÔNG có tầng Impression (Play chỉ visitor→install) → ppv_rate iOS-style không áp được cho Android. Android organic = Search + Explore; đã LOẠI Ads/UAC (paid, 351 install Apr-Jun) khỏi số organic.
- Reconcile OK: Apr-May total store install (Search 2.149 + Explore 645 + Ads 238) = 3.032 = con số footprint đề bài. MM Search install > Nhật (Apr-May 2.149 vs 1.056; Jun 1.169 vs 234) — khớp 'có tháng vượt Nhật'.
- Metadata TEXT (title/short/long desc my-MM) KHÔNG có trong file cấp (manifest chỉ ảnh) → audit chỉ phủ VISUAL; audit + đề xuất text ở mức directional, cần verify text đang live trước khi sửa.
- Screenshot my-MM hiển thị nghĩa từ điển + UI tiếng Miến = bằng chứng app CÓ hỗ trợ bản ngữ, NHƯNG chưa xác nhận đây là in-app thật (không phải mockup) + coverage → [CẦN verify Product]. Mọi claim phụ thuộc ngôn ngữ bản địa (nghĩa từ điển, ngữ pháp, AI tiếng Miến) đã gắn cờ verify.
- KHÔNG có Business Metrics / market-share / keyword-volume nội bộ cho MM → keyword landscape + đối thủ lấy từ WebSearch (App/Play store listings + bối cảnh SSW/TITP), directional, chưa có volume/ranking định lượng.
- Rating/review/health MM chưa pull → Tầng 3 ASO score không chấm; aso_score chỉ là ước tính biên rộng độ tin cậy thấp (chỉ Tầng 2 Visual verified).
- BRAND-SAFETY MM (chính trị cực nhạy cảm): mọi đề xuất giữ trung lập tuyệt đối — không quốc kỳ/biểu tượng chính trị-quân đội, không nhắc xung đột sắc tộc-tôn giáo; global bans (tôn giáo/LGBTQ+/hôn nhân) áp dụng.
- Đơn vị fan-out ĐỘC LẬP (chỉ Mode A). Số Android tính từ Crosstab VN-locale (dấu '.'=nghìn). Migii cùng eUp group — coi là landscape, KHÔNG kết luận cross-team.
