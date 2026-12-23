# Panji — User Personas cho thị trường Nhật Bản & Đài Loan

**Ngày:** 2026-08-12 · **Loại:** Research + Personas (nền cho quyết định định vị/roadmap)
**Câu hỏi:** Khi mở hướng sang thị trường **Nhật & Đài Loan**, ai là người dùng thật, họ có **nhu cầu dịch** gì, và Panji hiện tại phục vụ được đến đâu?

> **Nguồn chân lý code (feature reality):** `lib/data/providers/translate_providers.dart` (8 cặp dịch `ja/zh ↔ vi/en`), `lib/core/i18n/app_strings.dart` (18 UI locale, study lang = JA + ZH), `lib/data/services/mazii_service.dart` / `hanzii_service.dart` (dictionary), `lib/core/tokenizer/stub_zh_tokenizer.dart:22` + `lib/data/services/tts_service.dart:31` + `voice_input_service.dart:27` (ZH mặc định Simplified/`zh-CN`). Personas hiện có (thin): `docs/PRD_Bamii_Product.md:39-44`.

---

## 0. Tóm tắt điều hành (đọc cái này trước)

1. **Hai nhóm user hoàn toàn khác nhau về JTBD** — đừng gộp:
   - **Nhóm A — Người Việt xa xứ** (du học sinh + lao động ở Nhật/Đài). Base **rất lớn** (~634K người Việt ở Nhật, ~300K ở Đài), dùng cặp `ja↔vi` / `zh↔vi` → **KHỚP product hiện tại**. Đây là quả ngọt gần nhất.
   - **Nhóm B — Người bản xứ Nhật/Đài học ngoại ngữ**. Cần cặp Nhật↔Trung (hoặc pivot EN) → **KHÔNG khớp product hiện tại** + rào ngôn ngữ hiển thị (UI, phồn thể/Zhuyin). Là bài toán trung–dài hạn.
2. **Đài Loan hấp dẫn hơn Nhật ở cả 2 hướng** về mặt tăng trưởng: du học sinh Việt tại Đài tăng **+44%/năm** (nước gửi #1), và người Đài học tiếng Nhật là thị trường native lớn nhất-ổn nhất, per-capita cao nhất thế giới. Ngược lại, người Nhật học tiếng Trung đang **co lại**.
3. **Rào cản kỹ thuật lớn nhất cho Đài Loan = Traditional Chinese + Zhuyin (Bopomofo)**, mà code hiện mặc định Simplified/`zh-CN`. Không xử lý cái này thì mọi persona Đài Loan (cả Việt lẫn bản xứ) đều bị ma sát.
4. **Đối thủ nguy hiểm nhất không ở bên ngoài mà "trong nhà":** Panji mang bundle `com.eup.bamii`, cùng hệ eUp với **Mazii** (JP↔VI + SRS), **Hanzii** (ZH↔VI + SRS + TOCFL), **Migii** (luyện JLPT/HSK). 3 app này đã làm đúng vòng lặp "tra/dịch → lưu → SRS" cho người Việt, đã có user base lớn. → **Câu hỏi định vị #1 là ranh giới Panji vs Mazii/Hanzii**, quan trọng hơn phân tích Pleco/DeepL.

---

## 1. Phương pháp & cách đọc

- Số liệu lấy qua web research; ưu tiên nguồn **sơ cấp** (JASSO, MOJ ISA, MOE Đài Loan, MOL Đài Loan, Japan Foundation) và đánh dấu rõ khi là **thứ cấp** (báo/blog trích dẫn).
- Mỗi con số kèm **Nguồn** + **năm** + **Độ tin cậy**: `Cao` (nguồn chính phủ/hiệp hội trực tiếp) · `TB` (thứ cấp trích nguồn chính) · `Thấp` (claim tự công bố / khảo sát độc lập / suy luận).
- Số **chưa chốt** (có nguồn mâu thuẫn) được ghi kèm cảnh báo — cần đối chiếu PDF gốc trước khi đưa vào store listing/pitch.
- **Persona ≠ số liệu tuyệt đối.** Persona dưới đây là mô hình hành vi để ra quyết định sản phẩm; các con số chỉ để định cỡ (sizing), không phải nghiên cứu định lượng đã validate bằng phỏng vấn.

---

## 2. Bối cảnh thị trường (có nguồn)

### 2a. Người Việt tại Nhật — base lớn nhất, thực dụng nhất

| Chỉ số | Số liệu | Năm | Nguồn | Tin cậy |
|---|---|---|---|---|
| Tổng người Việt cư trú tại Nhật | **634,361** (#2 sau TQ, /tổng 3,768,977 người nước ngoài) | Cuối 2024 | MOJ ISA (令和6年末) · VIETJO tổng hợp | Cao |
| Thực tập kỹ năng (技能実習) người Việt | **212,141** | Cuối 2024 | MOJ ISA (qua VIETJO) | Cao |
| Kỹ năng đặc định (特定技能) người Việt | **133,478** | Cuối 2024 | MOJ ISA (qua VIETJO) | Cao |
| Kỹ sư/tri thức/nghiệp vụ QT (văn phòng) người Việt | **108,334** | Cuối 2024 | MOJ ISA (qua VIETJO) | Cao |
| Du học sinh Việt tại Nhật | **~40,323** (+11%); một nguồn ghi 43,366 | 2024 | JASSO Int'l Student Survey 2024 | TB (2 số chênh nhau, chưa chốt) |
| Việt Nam là nước gửi du học sinh #3 vào Nhật (sau TQ, Nepal) | — | 2023–24 | JASSO / ICEF Monitor | Cao |
| Tăng trưởng theo loại trường (toàn hệ, không tách VN) | Senmon (nghề) **+64.9%**, trường tiếng Nhật +18.2% | 2024 | JASSO | Cao (tổng thể) |

**Hàm ý:** đông nhất & khát nhu cầu thực dụng nhất là **lao động** (~345K interns + đặc định), không phải sinh viên. Nhóm này cần tiếng Nhật để **sống + làm việc + qua kỳ thi tiếng**, thường ở khu công nghiệp (sóng yếu → **offline** quan trọng), ít thời gian rảnh.

### 2b. Người Việt tại Đài Loan — tăng trưởng nhanh nhất

| Chỉ số | Số liệu | Năm | Nguồn | Tin cậy |
|---|---|---|---|---|
| Du học sinh Việt tại Đài (境外生) | **39,695** (+44% YoY; 32.2% tổng, **#1** nước gửi) | Năm học 2024 | MOE Đài Loan (教育部統計處) qua CNA/BusinessWeekly | Cao |
| % hệ chính quy (học vị) | 76% | 2024 | CNA/MOE | Cao |
| Tăng 8 năm (từ khi có chính sách Hướng Nam Mới) | 4,988 → ~40,000 (**~8×**) | 2016→2024 | CNA/MOE | Cao |
| Lao động di trú (移工) Việt tại Đài | **262,957** | Q1/2024 | MOL Đài Loan (勞動部) qua trung gian | TB–Cao |

**Hàm ý:** Đài Loan = **thị trường người Việt tăng nhanh nhất**, nhưng dùng **tiếng Trung phồn thể** (không phải giản thể như đại lục) và kỳ thi **TOCFL** (không phải/không chỉ HSK). Đây là điểm product hiện tại yếu nhất (xem §5).

### 2c. Thị trường bản xứ học ngoại ngữ (Nhóm B)

| Hướng | Quy mô | Xu hướng | Nguồn | Tin cậy |
|---|---|---|---|---|
| **Đài học tiếng Nhật** | JLPT **~78,048 ứng viên / 68,470 dự thi** (2023); ~62K người học ở bậc CĐ-ĐH (2021) | Ổn định, **per-capita cao nhất thế giới**; hơi giảm do dân số | Japan Foundation (国際交流基金) báo cáo Đài Loan 2023 | Cao (JLPT); TB (per-capita) |
| **Nhật học tiếng Trung** | HSK ~33,815 + Chuken ~17,589 (≈50K/năm) | **Co lại** từ đỉnh ~75K (2012) | Blog phân tích data thi (hskj.jp) | TB |
| Ước tính "biết/quan tâm" tiếng Nhật ở Đài | 1.75–2.4 triệu tuổi 18–64 | — | Khảo sát độc lập (Yasashii Nihongo) | **Thấp** — mô tả *affinity văn hoá*, KHÔNG dùng làm số "đang học" |

**Hàm ý:** nếu làm Nhóm B, **Đài học tiếng Nhật > Nhật học tiếng Trung** rõ rệt (lớn hơn, tăng ổn hơn, và — quan trọng — hướng này App **đã hỗ trợ được** vì học *tiếng Nhật* nằm trong study-lang JA; chỉ cần đổi ngôn ngữ *đích/UI* sang tiếng Trung phồn thể).

### 2d. Hành vi nền tảng

| Chỉ số | Số liệu | Nguồn | Tin cậy |
|---|---|---|---|
| Dùng LINE tại Nhật | ~79–83% dân số (MAU ~99 triệu, 2025) | LINE Yahoo | Cao |
| Dùng LINE tại Đài | **~91–94%** dân số (MAU ~22 triệu); gửi tin gấp ~3×, gửi ảnh gấp ~6.6× so với Nhật | LINE Yahoo | Cao |
| App phổ biến với người Việt ở Nhật | **Mazii** (offline dict là điểm mạnh cho công nhân vùng sóng yếu); Google Dịch, Weblio | Blog chuyên đề | Thấp–TB |

→ **LINE là kênh "nội dung cần dịch" số 1** (chat công việc/nhà trọ/bạn bè). Nhiều ảnh (menu, giấy tờ, biển báo) đặc biệt ở Đài → **OCR + dịch ảnh** rất quan trọng.

---

## 3. Bối cảnh cạnh tranh (rút gọn — chi tiết ở research của competitive-analyst)

| App | Vai trò | Điểm cần biết cho Panji |
|---|---|---|
| **Google Translate / Lens** | Dịch + OCR camera | Thống trị JP & TW; OCR kanji/hanzi rất mạnh; **không có SRS/học từ** |
| **DeepL** | Dịch văn bản | Chất lượng cao (mảng professional Nhật); **không SRS**, Traditional yếu |
| **Papago (Naver)** | Dịch | Hỗ trợ **Traditional Chinese** riêng cho TW/HK; kính ngữ Nhật tốt |
| **Mazii** (eUp) | Từ điển JP↔VI/EN + SRS | **Đối thủ trực tiếp** cho người Việt học Nhật; offline; đã có user base lớn |
| **Hanzii** (eUp) | Từ điển ZH↔VI/EN + SRS + **TOCFL** | **Đối thủ trực tiếp** cho người Việt học Trung; đã cover Traditional + TOCFL cho Đài |
| **Migii** (eUp) | Luyện JLPT/HSK + flashcard | Structured exam-prep; tích hợp Mazii |
| **Pleco** | Từ điển ZH + OCR + SRS | Chuẩn vàng **Traditional + Zhuyin + SRS**; không có tiếng Việt |
| **MOJi辞書** | Từ điển JP↔ZH | Phổ biến với **người Đài học tiếng Nhật** (nội dung Traditional) |

**Khoảng trống định vị:** chưa ai làm tốt loop "**dịch câu/đoạn tự do bất kỳ** (chat, sách, phụ đề, ảnh) → tự tách từ hữu ích → SRS" **hợp nhất JP + ZH trong 1 app, UX hiện đại** cho audience Việt. Mazii/Hanzii tách 2 app + UX cũ; Pleco thiếu tiếng Việt + thiên tra-từ-đơn; Google/DeepL không có học.

> ⚠️ **Câu hỏi định vị #1 (nội bộ eUp):** Panji là *bản hợp nhất thế hệ mới thay Mazii+Hanzii*, hay *sản phẩm song song nhắm phân khúc khác* (trẻ hơn, translate-first, quốc tế hoá)? Chưa trả lời được cái này thì mọi phân tích cạnh tranh bên ngoài kém giá trị hơn việc vạch ranh giới với "anh em trong nhà".

---

## 4. Personas chi tiết

Ký hiệu khớp product: **✓ khớp** (cặp/tính năng đã có) · **⚠ gap** (cần bổ sung).

### ⭐ P1 — Linh, du học sinh Việt ở Nhật (senmon / trường tiếng) — *quả ngọt #1*
- **Nhân khẩu & bối cảnh:** 20 tuổi, học trường tiếng Nhật năm 2 ở Osaka, mục tiêu lên senmon; làm baito konbini ~20h/tuần. iPhone cũ, data giới hạn.
- **JTBD:** "Khi đọc giáo trình / bảng phân ca / tin nhắn LINE của quản lý, giúp tôi hiểu nhanh **và** giữ lại từ mới để không phải tra lại lần sau."
- **Tình huống dịch:** giáo trình JLPT N3-N2; tin nhắn LINE baito (kính ngữ); giấy tờ trường/thành phố (thuế, bảo hiểm); menu/biển báo.
- **Pain:** tra Google Dịch xong **quên ngay**, không tích luỹ; kanji không biết đọc; kính ngữ khó; tra lại cùng một từ nhiều lần.
- **Nhu cầu dịch đặc thù:** `ja→vi` là chính; **furigana** cho kanji lạ; lưu từ **kèm câu gốc** để nhớ ngữ cảnh; badge JLPT để biết từ thuộc trình nào.
- **Thiết bị/hành vi:** mobile-first, session ngắn giữa ca làm; cần **offline** khi tàu điện/nhà máy.
- **Khớp Panji:** ✓ `ja↔vi`, ✓ Save→SRS, ✓ furigana (eUp API), ✓ JLPT badge, ✓ OCR. **⚠** offline mode (đối chiếu Mazii), ⚠ UI tiếng Việt đã có (locale vi ✓).

### ⭐ P2 — Tuấn, thực tập sinh / kỹ năng đặc định ở Nhật — *đông nhất*
- **Nhân khẩu & bối cảnh:** 26 tuổi, kỹ năng đặc định ngành chế biến thực phẩm ở Gunma; tiếng Nhật ~N4; ít thời gian, mệt sau ca; sống khu công nghiệp sóng yếu.
- **JTBD:** "Giúp tôi hiểu chỉ dẫn công việc, giấy tờ hành chính và giao tiếp cơ bản — càng nhanh, càng ít thao tác càng tốt."
- **Tình huống dịch:** bảng hướng dẫn an toàn/quy trình ở xưởng; giấy tờ thị/bảo hiểm/hợp đồng; tin nhắn quản lý; hội thoại khám bệnh.
- **Pain:** không đọc được kanji hành chính; thuật ngữ chuyên ngành; **mạng yếu** ở xưởng; không có thời gian "học bài bản".
- **Nhu cầu dịch đặc thù:** `ja→vi`; **dịch ảnh (OCR)** giấy tờ/biển báo; **voice** khi tay bận; **offline dictionary**; ưu tiên *hiểu ngay* hơn là *học sâu* — SRS là thứ yếu.
- **Thiết bị/hành vi:** Android phổ biến; micro-session; dùng khi cần gấp (reactive), không phải học đều đặn.
- **Khớp Panji:** ✓ `ja↔vi`, ✓ OCR (`ar_camera`/`ocr_service`), ✓ voice input, ✓ audio review (nghe khi tay bận). **⚠** offline; ⚠ retention thấp vì JTBD thiên "hiểu ngay" — cần cân nhắc nếu NSM là "số từ học".

### ⭐ P3 — Hương, du học sinh / lao động Việt ở Đài Loan — *tăng nhanh nhất, gap rõ nhất*
- **Nhân khẩu & bối cảnh:** 22 tuổi, du học hệ chính quy ở Đài Trung (chương trình Hướng Nam Mới), làm thêm; học tiếng Trung **phồn thể**, ôn **TOCFL**.
- **JTBD:** "Giúp tôi đọc tài liệu học/đời sống bằng **chữ phồn thể** và tích luỹ từ vựng theo cách người Đài thật sự dùng."
- **Tình huống dịch:** giáo trình + slide đại học (phồn thể); tin nhắn LINE (Đài dùng LINE cực nhiều + nhiều ảnh); menu/hoá đơn/biển báo; giấy tờ hành chính.
- **Pain:** hầu hết app học tiếng Trung mặc định **giản thể + Pinyin** (team đại lục làm) → chữ hiển thị/əcách đọc lệch với Đài; thiếu **Zhuyin (Bopomofo)** mà môi trường Đài dùng; TOCFL ít được hỗ trợ hơn HSK.
- **Nhu cầu dịch đặc thù:** `zh(phồn thể)→vi`; hiển thị **Traditional** đúng; **Zhuyin** (không chỉ Pinyin); từ vựng/cách dùng kiểu Đài; OCR ảnh (rất nhiều ảnh trên LINE).
- **Thiết bị/hành vi:** mobile-first; LINE-centric; nhiều nội dung ảnh.
- **Khớp Panji:** ✓ cặp `zh↔vi` tồn tại; ✓ Hanzii dict **hiển thị** biến thể phồn thể khi khác giản thể (`word_detail_sheet.dart:482`). **⚠ GAP thật:** tokenizer không phân biệt phồn/giản (`stub_zh_tokenizer.dart:22`), TTS + voice hardcode `zh-CN` (giọng đại lục), **không có Zhuyin**, không có luồng TOCFL. → Trải nghiệm Đài Loan hiện **dưới chuẩn Pleco/Hanzii**.

### P4 — Yi-Chen (怡君), người Đài Loan bản xứ học tiếng Nhật — *Nhóm B tốt nhất*
- **Nhân khẩu & bối cảnh:** 24 tuổi, nhân viên văn phòng Đài Bắc, mê anime/du lịch Nhật, ôn JLPT N3; tiếng mẹ đẻ = Trung phồn thể.
- **JTBD (dịch câu là trung tâm):** "Khi tôi gặp **một câu tiếng Nhật** — một dòng thoại anime/drama, một câu trong bài báo NHK, một biển chỉ dẫn khi đi du lịch Nhật — hãy **dịch cả câu** sang **tiếng Trung phồn thể** để tôi hiểu ngay *ý và sắc thái trong ngữ cảnh đó*; **sau đó** để tôi nhặt ra vài từ/cụm đáng nhớ *trong chính câu ấy* và lưu lại học dần, nghĩa + ví dụ giải thích bằng **phồn thể**."
- **Vì sao là dịch câu, không phải tra từ:** người học trung cấp (N3) gặp trở ngại ở **cả câu** (ngữ pháp, kính ngữ, sắc thái), không phải từ đơn; hiểu câu trước → mới học được từ *đúng nghĩa trong ngữ cảnh*. Đây khớp đúng wedge translate-first + episodic của Panji (ôn từ *trong đúng câu đã gặp*).
- **Tình huống dịch (câu/đoạn):** dán 1–2 câu phụ đề anime; 1 đoạn bài báo NHK; câu hội thoại du lịch (nhà ga, khách sạn, nhà hàng); câu ví dụ trong học liệu JLPT.
- **Pain:** Google/DeepL dịch được câu **nhưng không giữ lại gì để học**; app từ điển (MOJi辞書) mạnh tra-từ **nhưng không dịch câu tự do mượt**; muốn nghĩa + ví dụ bằng **phồn thể**, không phải Anh/Việt.
- **Nhu cầu dịch đặc thù:** **dịch câu `ja→zh(phồn thể)`** làm điểm vào chính; furigana trên câu; tách từ tappable *từ câu đã dịch* → lưu SRS; JLPT badge; ví dụ câu bằng phồn thể.
- **Khớp Panji:** **⚠** — luồng **dịch câu** là lõi app (`translate_screen` + eUp `/v1/translate`) và study-lang JA đã có; **nhưng hướng đích `ja→zh` KHÔNG tồn tại** (chỉ `ja↔vi/en`), và **nghĩa/UI tiếng Trung phồn thể** chưa phải ngôn ngữ đích. Cần: (a) thêm **đích dịch câu = tiếng Trung phồn thể**, (b) nghĩa từ + ví dụ ra phồn thể, (c) localize UI zh-Hant. Đối thủ: Google/DeepL (dịch câu, không học) + MOJi辞書 (tra từ, không dịch câu).

### P5 — Kenji, người Nhật bản xứ học tiếng Trung — *thị trường co lại, ưu tiên thấp*
- **Nhân khẩu & bối cảnh:** 35 tuổi, dân công sở Tokyo, học tiếng Trung vì công việc với đối tác TQ; ôn HSK/中国語検定; tiếng mẹ đẻ = tiếng Nhật.
- **JTBD (dịch câu là trung tâm):** "Khi tôi nhận **một câu/đoạn tiếng Trung** trong công việc — email, tin nhắn chat với đối tác TQ, một dòng trong hợp đồng/tài liệu — hãy **dịch cả câu** sang **tiếng Nhật** để tôi nắm ý ngay và trả lời được; **sau đó** để tôi lưu lại **từ + mẫu câu công việc** quan trọng trong câu ấy để học dần, giải thích bằng **tiếng Nhật**."
- **Vì sao là dịch câu:** bối cảnh công việc = câu/đoạn thật (email, chat), không phải từ rời; giá trị nằm ở *hiểu đúng cả câu* rồi mới tích luỹ mẫu câu/thuật ngữ ngành.
- **Tình huống dịch (câu/đoạn):** email/chat đối tác TQ; câu trong hợp đồng/báo giá; mẫu câu thương lượng; tin nhắn WeChat công việc.
- **Pain:** cần nghĩa + ví dụ bằng **tiếng Nhật**; phân biệt Hán tự Nhật vs Hán tự Trung; công cụ dịch câu không giữ lại từ để học.
- **Nhu cầu dịch đặc thù:** **dịch câu `zh→ja`** (giản thể, hướng đại lục) làm điểm vào; Pinyin; tách từ/mẫu câu từ câu đã dịch → SRS; HSK badge.
- **Khớp Panji:** **⚠⚠** — luồng dịch câu là lõi app, **nhưng hướng đích `zh→ja` KHÔNG tồn tại**; nghĩa/UI tiếng Nhật chưa phải ngôn ngữ đích; **thị trường đang co lại** (§2c). → **Ưu tiên thấp nhất**, không nên là mục tiêu gần.

> **Ghi chú chung P4/P5 (Nhóm B):** cả hai đều là **translate-first** (dịch cả câu → hiểu ngữ cảnh → nhặt từ trong câu để học) — trùng *đúng* wedge của Panji, khác nhóm A ở chỗ **ngôn ngữ đích là bản ngữ của họ** (phồn thể / tiếng Nhật). Rào cản chung không phải "luồng dịch câu" (đã có) mà là **hướng đích `ja↔zh` + nghĩa/ví dụ/UI ngôn ngữ đích mới** (gap G2+G3, §6).

> **Ghi chú segment phụ:** kỹ sư văn phòng Việt ở Nhật (~108K, diện gijinkoku) là biến thể "cao cấp" của P1/P2 — tiếng Nhật khá hơn, cần dịch **email/tài liệu công việc dài** và thuật ngữ chuyên ngành; hàm ý tính năng: Content Mode (dịch đoạn dài) + glossary.

---

## 5. Tổng hợp nhu cầu dịch (cross-persona)

| Loại nội dung cần dịch | Persona chính | Pain | Hàm ý tính năng Panji |
|---|---|---|---|
| Giấy tờ hành chính (thuế, bảo hiểm, hợp đồng) | P1, P2 | Kanji/thuật ngữ khó, dài | OCR + dịch đoạn dài (Content Mode); glossary hành chính |
| Tin nhắn LINE (công việc/đời sống) | P1, P2, P3 | Kính ngữ (JP), tiếng lóng, nhiều ảnh | Dịch nhanh + share-sheet từ LINE; OCR ảnh chat |
| Menu / biển báo / hoá đơn (ảnh) | P1, P2, P3 | Chữ trên ảnh, ngoài đời | OCR camera (AR Camera) + save từ |
| Giáo trình / slide / bài giảng | P1, P3, P4, P5 | Nhiều từ mới, cần tích luỹ | Dịch → Save→SRS + badge JLPT/HSK/**TOCFL** |
| Phụ đề anime / tin tức | P4 | Cần nghĩa tiếng mẹ đẻ (phồn thể) | Cặp `ja→zh` + UI zh-Hant (chưa có) |
| Email / tài liệu công việc dài | gijinkoku, P5 | Thuật ngữ chuyên ngành | Content Mode + glossary |
| **Phồn thể vs giản thể / Zhuyin** | P3, P4 | App mặc định giản thể + Pinyin | **Traditional + Zhuyin thực sự** (gap kỹ thuật) |

**Xuyên suốt:** (1) **OCR/ảnh** là nhu cầu chung mạnh (nhất là Đài — nhiều ảnh); (2) **offline** quan trọng cho lao động; (3) **nghĩa bằng đúng tiếng mẹ đẻ** là điều kiện cần cho Nhóm B; (4) **giữ lại từ đã tra** (SRS) là wedge phân biệt với Google/DeepL.

---

## 6. Product-fit & Gap analysis

| # | Gap | Ai cần | Trạng thái code | Mức độ |
|---|---|---|---|---|
| G1 | **Traditional Chinese + Zhuyin (Bopomofo)** đúng chuẩn Đài | P3, P4 | Tokenizer không phân biệt phồn/giản (`stub_zh_tokenizer.dart:22`); TTS/voice hardcode `zh-CN` (`tts_service.dart:31,149`, `voice_input_service.dart:27`); chỉ dict *hiển thị* trad | **Cao** — chặn cả Đài Việt lẫn Đài bản xứ |
| G2 | **Cặp Nhật↔Trung** (`ja↔zh`) | P4, P5 | Không tồn tại trong `enum LangPair` (chỉ `ja/zh↔vi/en`) | Cao cho Nhóm B; có thể pivot tạm qua EN nhưng chất lượng giảm |
| G3 | **UI/nghĩa theo ngôn ngữ đích bản xứ** (zh-Hant, ja) | P4, P5 | UI 18 locale ✓ nhưng *nghĩa dịch* chỉ ra vi/en | Cao cho Nhóm B |
| G4 | **Offline dictionary/dịch** | P2 (và P1/P3 vùng sóng yếu) | Cần xác minh mức offline hiện tại; Mazii lấy đây làm điểm mạnh | TB–Cao |
| G5 | **Luyện thi TOCFL** (không chỉ HSK) | P3 | HSK badge có; TOCFL chưa rõ | TB |
| G6 | **Dịch đoạn dài + glossary** (giấy tờ, email) | P2, gijinkoku | Content Mode có (Premium) — cần đánh giá đủ chưa | TB |
| G7 | **Localize onboarding/store cho JP/TW** | tất cả | Store listing hiện "for Vietnamese speakers" (`STORE_LISTING.md`) | TB (go-to-market) |

**Kết luận fit:**
- **Ship được gần như ngay:** P1, P2 (người Việt ở Nhật) — chỉ cần củng cố offline (G4) + go-to-market VN-ở-Nhật.
- **Ship được nếu vá G1 (+G5):** P3 (người Việt ở Đài) — **đây là đầu tư có ROI cao nhất** vì thị trường tăng +44%/năm và gap là kỹ thuật thuần (khả thi, học từ Pleco/Hanzii).
- **Trung–dài hạn (G2+G3):** P4 (Đài học Nhật) — thị trường native tốt nhất nhưng cần mở hướng dịch + UI mới.
- **Ưu tiên thấp:** P5 (Nhật học Trung) — thị trường co lại + gap lớn.

---

## 7. Khuyến nghị & câu hỏi mở

**Khuyến nghị ưu tiên (giả định NSM giữ "số lần dịch" + "số từ học"):**
1. **Chốt ranh giới với Mazii/Hanzii/Migii trước tiên** (câu hỏi định vị #1). Nếu Panji là "bản hợp nhất JP+ZH translate-first thế hệ mới" thì lợi thế hợp nhất + UX + OCR-to-SRS là câu chuyện bán hàng; nếu song song thì phải nêu phân khúc khác biệt rõ.
2. **Wave 1 — Người Việt ở Nhật (P1, P2):** khớp sẵn; đầu tư offline (G4) + kênh cộng đồng VN-ở-Nhật (Facebook group, nghiệp đoàn, trường tiếng).
3. **Wave 2 — Người Việt ở Đài (P3):** vá **Traditional + Zhuyin (G1)** + cân nhắc TOCFL (G5). Thị trường tăng nhanh nhất, gap khả thi. **Đây là đề xuất PRD tiếp theo đáng làm nhất.**
4. **Wave 3 (thăm dò) — Đài học Nhật (P4):** cần G2+G3; validate nhu cầu bằng phỏng vấn trước khi build.
5. **Hoãn — Nhật học Trung (P5).**

**Câu hỏi mở cần validate (phỏng vấn / số liệu thật) trước khi lên PRD:**
- Panji định vị thế nào so với Mazii/Hanzii/Migii (nội bộ eUp)? — *chặn mọi quyết định dưới*.
- Mức **offline** hiện tại của Panji tới đâu (dict? dịch? SRS)? (kiểm code `hanzii_service`/`mazii_service` + cache).
- Người Việt ở Đài thực sự ưu tiên **Zhuyin** hay chỉ cần **Traditional hiển thị đúng**? (định phạm vi G1).
- NSM có nên tách theo nhóm? P2 (lao động) thiên "hiểu ngay" → retention/SRS thấp, có thể bóp méo NSM "số từ học".
- Số JASSO du học sinh Việt (40,323 vs 43,366) và số 特定技能 toàn quốc 2024 — chốt từ PDF gốc trước khi dùng công khai.
- App dịch/từ điển #1 tại Đài Loan (chưa tìm được ranking đáng tin) — cần scan App Store TW.

---

## 8. Nguồn (tổng hợp)

- **Nhật — cư trú/lao động:** MOJ ISA 令和6年末 (bản in báo chí) · VIETJO tổng hợp · nippon.com.
- **Nhật — du học:** JASSO *Result of International Student Survey 2024* · ICEF Monitor.
- **Đài — du học:** MOE Đài Loan (教育部統計處) qua CNA, BusinessWeekly.
- **Đài — lao động:** MOL Đài Loan (勞動部 / statfy.mol.gov.tw) qua trung gian.
- **Bản xứ học ngoại ngữ:** Japan Foundation (国際交流基金) báo cáo Đài Loan 2023 (JLPT) · blog data thi HSK/Chuken (hskj.jp).
- **Nền tảng:** LINE Yahoo khảo sát 2025.
- **Cạnh tranh:** App Store / Play Store listings (Mazii, Hanzii, Pleco, Migii, MOJi辞書); Smartling/DeepL/Papago reviews; blog xếp hạng app học tiếng Nhật TW 2025.

> Toàn bộ con số gắn **Độ tin cậy** ở §2. Số `TB`/`Thấp` cần đối chiếu nguồn gốc trước khi đưa vào pitch/store. Persona là mô hình định hướng, **cần validate bằng phỏng vấn** (xem §7) trước khi cam kết roadmap.

---

# Phụ lục A — Du học sinh nước khác (non-Việt) tại Nhật & Đài Loan

**Ngày:** 2026-08-12 (research pass bổ sung) · **Câu hỏi:** Ngoài người Việt, các nhóm du học sinh quốc tịch khác ở Nhật/Đài có phải cơ hội cho Panji không, và product phục vụ được đến đâu?

## A0. Chốt nhanh (đọc trước)

- **Ràng buộc product quyết định tất cả:** app **chỉ xuất nghĩa ra `vi` hoặc `en`**. Non-Việt ⇒ **bắt buộc dùng pivot tiếng Anh** (`ja→en` / `zh→en`) — hướng English target app **đã có sẵn**. UI thì 18 locale phủ được nhiều nước, nhưng **nghĩa dịch vẫn chỉ vi/en**.
- **Cơ hội lớn nhất ở Nhật = cụm Nam Á/Đông Nam Á "không có công cụ tiếng mẹ đẻ":** Nepal + Myanmar + Sri Lanka + Bangladesh ≈ **101K du học sinh**, tăng **+40→113%/năm**, tập trung ở **trường tiếng Nhật** (ý chí học cao). Các nước này **không có** từ điển/SRS tiếng mẹ đẻ tốt → hiện phải xài tiếng Anh hoặc không có gì. **Nhưng** Panji cũng **không có UI locale** cho Nepali/Burmese/Sinhala/Bengali → trải nghiệm hiện tại của họ là **English-only hoàn toàn**.
- **Nhóm đã được phục vụ tốt bởi đối thủ (ưu tiên thấp):** Hàn Quốc (Papago JP↔KR thống trị, ~20.7M MAU), Trung Quốc ở Nhật (công cụ JP↔ZH nội địa sẵn). Đừng chen vào.
- **Cảnh báo segment "English-medium":** một phần đáng kể "du học sinh" học chương trình **dạy bằng tiếng Anh** (G30 Nhật, Bilingual 2030 Đài) → **không học tiếng bản địa nghiêm túc** ⇒ ý chí học từ vựng + WTP thấp. (Chưa có số % tách chính xác — *inference, tin cậy Thấp*.)

## A1. Nhật — du học sinh theo quốc tịch (JASSO 2024, 1/5/2024)

Tổng: **336,708** (+20.6%). Nguồn: JASSO *Result of Int'l Student Survey 2024* (Cao).

| # | Quốc tịch | SV 2024 | % | Tăng YoY | Ghi chú cho Panji |
|---|---|---|---|---|---|
| 1 | Trung Quốc | 123,485 | 36.7% | +6.9% | Chủ yếu ĐH/sau ĐH; có công cụ JP↔ZH nội địa → **ưu tiên thấp** |
| 2 | **Nepal** | 64,816 | 19.2% | **+71.1%** | Trường tiếng Nhật; **không có tool tiếng mẹ đẻ** → English bridge |
| 3 | Việt Nam | 40,323 | 12.0% | +11.0% | (đã cover ở P1/P2) |
| 4 | **Myanmar** | 16,596 | 4.9% | **+113.5%** | Trường tiếng; không tool bản ngữ → English bridge |
| 5 | Hàn Quốc | 14,579 | 4.3% | −2.5% | **Papago thống trị** → ưu tiên thấp |
| 6 | **Sri Lanka** | 12,269 | 3.6% | +80.0% | Không tool bản ngữ → English bridge |
| 7 | Đài Loan | 7,655 | 2.3% | +9.4% | (bản xứ Đài — xem P4/P5) |
| 8 | **Bangladesh** | 7,597 | 2.3% | +42.6% | Không tool bản ngữ → English bridge |
| 9 | Indonesia | 6,778 | 2.0% | +3.4% | UI có `id` ✓, nghĩa vẫn EN |
| 10 | Mongolia | 4,085 | 1.2% | +11.1% | UI có `mn` ✓, nghĩa EN/(Nga?) |

**Cụm cơ hội (Nepal+Myanmar+Sri Lanka+Bangladesh) ≈ 101,278 SV**, đang tăng nhanh nhất toàn hệ, học tiếng Nhật cường độ cao.

## A2. Đài Loan — du học sinh theo quốc tịch (MOE 2024)

Tổng: **123,188**. Nguồn: MOE Đài Loan qua CNA/商周 (Cao cho tổng & top; TB cho count từng nước).

| # | Quốc tịch | SV | % | Tăng YoY | Ghi chú |
|---|---|---|---|---|---|
| 1 | Việt Nam | 39,695 | 32.2% | +42% | (P3) |
| 2 | **Indonesia** | 16,212 | 13.2% | −1.4% | Southbound; UI `id` ✓, nghĩa EN; nhiều chương trình English-medium |
| 3 | **Malaysia** | 9,686 | 7.9% | −8.2% | UI `ms` ✓; nhiều người gốc Hoa → có thể tự đọc phồn/giản |
| 4 | Nhật Bản | 8,779 | 7.1% | −11.2% | Học tiếng Trung; công cụ JP-made sẵn → thấp |
| 5 | HK/Macau | 6,874 | 5.6% | +5.6% | Bản ngữ tiếng Trung → không phải target học |
| 6 | **Thái Lan** | 4,765 | 3.9% | −24.5% | UI `th` ✓, nghĩa EN |
| 7 | **Philippines** | 4,458 | 3.6% | +10.2% | UI `fil` ✓; tiếng Anh mạnh → English bridge tự nhiên |
| 8 | Ấn Độ | 2,524 | 2.0% | −0.9% | UI `hi` ✓; English-medium phổ biến |

Khối **Hướng Nam Mới ≈ 82,622 SV (67%)**. Lưu ý: nhóm gốc Hoa (Malaysia, HK/Macau) đọc được chữ Hán → nhu cầu "học tiếng Trung" khác hẳn nhóm Đông Nam Á không gốc Hoa.

## A3. Hành vi ngôn ngữ & phủ locale

- **English-medium đang mở rộng:** G30 (Nhật, 150+ chương trình degree tiếng Anh) + Bilingual 2030 (Đài) → một nhóm du học sinh **sống ở nước bản địa nhưng học + làm việc bằng tiếng Anh**, ít động lực học JA/ZH. (tin cậy TB; % tách: Thấp.)
- **Phủ UI locale của Panji (18) vs quốc tịch:** ✓ có = Indonesia `id`, Thái `th`, Malaysia `ms`, Philippines `fil`, Hàn `ko`, Mongolia `mn`, Ấn `hi`, TQ `zh`. ✗ **KHÔNG có** = **Nepali, Burmese, Sinhala, Bengali** — chính là cụm cơ hội lớn nhất ở Nhật. → Với họ, cả UI lẫn nghĩa đều phải English.
- **Nghĩa dịch:** dù UI có `id/th/ms/fil…`, **nghĩa từ vẫn chỉ ra `vi/en`** (Mazii/Hanzii route vi/en). Non-Việt = **English-bridge bắt buộc**.
- **Usage app theo quốc tịch: KHÔNG có số liệu đáng tin** (không hãng nào công bố) — mọi suy đoán về Jisho/Takoboto/Pleco/Papago theo quốc tịch là *inference, tin cậy Thấp*. Cần primary research (survey in-app / App Store).

## A4. Personas bổ sung

### P6 — Bishal, du học sinh Nepal học trường tiếng Nhật (Tokyo) — *cụm cơ hội lớn nhất, nhưng English-only*
- **Bối cảnh:** 21 tuổi, trường tiếng Nhật năm 1, mục tiêu lên senmon/ĐH; làm baito; tiếng mẹ đẻ Nepali (app **không có** locale), tiếng Anh mức khá.
- **JTBD:** "Hiểu + nhớ từ tiếng Nhật trong giáo trình/đời sống, giải thích bằng tiếng Anh (vì không có công cụ tiếng Nepali)."
- **Pain:** **bridge kép** (Nhật→Anh→tư duy tiếng mẹ đẻ) mệt; không có từ điển Nhật-Nepali tử tế; kanji khó; ít tiền (nhạy giá).
- **Nhu cầu dịch:** `ja→en`; furigana; JLPT badge; SRS; ví dụ câu **tiếng Anh đơn giản**.
- **Khớp Panji:** ✓ `ja→en` tồn tại, ✓ furigana/JLPT/SRS/OCR. **⚠** UI **không có Nepali/Burmese/Sinhala/Bengali** → trải nghiệm English-only; ⚠ chất lượng nghĩa EN của Hanzii/Mazii cần kiểm (đặc biệt ZH→EN mã hoá AES). Đại diện cho **~101K** cụm Nepal/Myanmar/Sri Lanka/Bangladesh.

### P7 — Putri, du học sinh Indonesia ở Đài Loan (degree-track) — *Southbound, UI phủ được*
- **Bối cảnh:** 20 tuổi, ĐH ở Đài (chương trình một phần English-medium), học thêm tiếng Trung phồn thể để sống; tiếng mẹ đẻ Indonesia (app **có** locale `id`), tiếng Anh tốt.
- **JTBD:** "Đọc/hiểu chữ phồn thể quanh mình + tích luỹ từ, giải thích bằng tiếng Anh."
- **Pain:** giống P3 (phồn thể + Zhuyin), cộng: nghĩa chỉ ra EN (không phải tiếng Indonesia); một số bạn học English-medium nên **động lực học tiếng Trung thấp**.
- **Nhu cầu dịch:** `zh→en` **phồn thể**; Zhuyin; OCR ảnh (LINE Đài nhiều ảnh); UI tiếng Indonesia.
- **Khớp Panji:** ✓ `zh→en`, ✓ UI `id`. **⚠** cùng gap Traditional+Zhuyin như P3 (G1); ⚠ nghĩa chỉ EN, chưa phải bản ngữ.

> **Nhóm ưu tiên thấp (nêu để loại):** Hàn (Papago mạnh), TQ ở Nhật (tool nội địa), Malaysia/HK gốc Hoa ở Đài (đọc được Hán tự — không phải "người học" điển hình), và mọi SV **English-medium track** (ý chí học bản ngữ thấp).

## A5. Hàm ý & câu hỏi mở (bổ sung)

- **Lợi thế "miễn phí" sẵn có:** vì English target đã build, Panji **đã phục vụ được** mọi non-Việt ở mức English-bridge **mà không tốn thêm gì** — chỉ cần go-to-market + đảm bảo **chất lượng nghĩa EN** (nhất là ZH→EN). Đây là "quả ngọt phụ" chi phí thấp.
- **Quyết định cần anh cân nhắc:** có mở **UI locale cho cụm Nhật lớn (Nepali/Burmese/Sinhala/Bengali)** không? Đây là cụm tăng nhanh nhất + không đối thủ bản ngữ, nhưng thêm 4 locale × parity 18→22 là chi phí i18n thật, và **nghĩa vẫn EN** (không giải quyết được gốc nếu tiếng Anh của họ yếu).
- **Câu hỏi validate (tin cậy hiện Thấp):** (1) tiếng Anh của cụm Nepal/Myanmar đủ để English-bridge hữu ích không, hay cần nghĩa bản ngữ? (2) tỷ lệ English-medium vs local-language-track thực tế? (3) non-Việt thực sự dùng app gì (survey in-app)? (4) chất lượng nghĩa `ja→en`/`zh→en` của Mazii/Hanzii có đủ tốt để bán cho người học bản ngữ tiếng Anh không?
- **Nguồn bổ sung:** JASSO Int'l Student Survey 2024; MOE Đài Loan (教育部統計處) 2024 qua CNA/商周; MEXT Global 30; MOE Bilingual 2030; Korea Times (Papago MAU 2024). Usage-theo-quốc-tịch: **không có nguồn** — đánh dấu Thấp/inference.

---

# Phụ lục B — JTBD × Function/Emotion → Gap phục vụ → Đề xuất feature

**Ngày:** 2026-08-12 · **Câu hỏi:** Mỗi JTBD có phần *chức năng* và *cảm xúc* nào; Panji hiện phục vụ tốt cái nào, thiếu feature ở cái nào; và nên thêm feature gì cho phần yếu?

> Trạng thái feature đã **verify trong code** (không đoán). Ký hiệu: ✅ phục vụ tốt · 🟡 một phần / có nhưng chưa tối ưu / bị khoá · ❌ thiếu.

## B0. Khung đọc

- **Functional job** = việc người dùng cần *làm được* (kết quả hữu hình).
- **Emotional job** = trạng thái cảm xúc họ muốn *đạt được* hoặc *tránh khỏi* — thường mới là lý do thật khiến họ trả tiền / quay lại.
- 10 JTBD dưới đây là **rút gọn xuyên personas** (P1–P7), không lặp từng người.

## B1. Bảng mapping JTBD → Function/Emotion → Mức phục vụ

| # | JTBD (persona) | Functional job | Emotional job | Feature Panji hiện tại | Mức |
|---|---|---|---|---|---|
| J1 | **Hiểu ngay** nội dung bản ngữ gặp bất chợt (menu, biển, tin nhắn ngắn) — P1,P2,P3 | Dịch nhanh, ngay tại chỗ, text/voice | Thoát cảm giác lạc lõng/bất lực → *tự tin xoay xở tức thì* | Realtime translate (debounce), voice input, smart pair picker | ✅ |
| J2 | **Dịch cả câu → hiểu ngữ cảnh → nhặt từ trong câu để học** — wedge, P1,P3,P4,P5 | Dịch câu → tách từ tappable → lưu kèm câu gốc | Học từ *đời thật*, có ý nghĩa, không vô hồn như app course | `translate_screen` + tokenizer + Save→Deck (giữ câu gốc) | ✅ (vi/en) · ❌ (ja↔zh) |
| J3 | **Không quên từ đã tra** (tích luỹ dài hạn) — P1,P3,P4,P5 | SRS nhắc đúng lúc, nhiều tier | Cảm giác *tiến bộ*; hết bực "tra hoài quên hoài"; an tâm đang xây vốn | FSRS-4.5, 3 tier, Audio Review, streak | ✅ |
| J4 | **Hiểu giấy tờ hành chính & tài liệu/công việc dài** — P2, gijinkoku, P5 | Dịch đoạn dài, OCR nhiều trang, giải nghĩa thuật ngữ ngành/hành chính | Giảm *lo âu/sợ sai* với thứ quan trọng (visa, hợp đồng, thuế) → *kiểm soát được cuộc sống* | Content Mode (paste dài) — **Premium**, không có glossary hành chính, không OCR đa trang | 🟡 |
| J5 | **Xử lý chữ trên ảnh** ngoài đời (menu/biển/giấy tờ) — P1,P2,P3 | Chụp/chọn ảnh → OCR → dịch → lưu từ | "Chỉ cần chụp là hiểu", giảm ngại hỏi người | OCR + AR Camera Live — **bị khoá Premium** (`translate_screen.dart:594`) | 🟡 |
| J6 | **Học/ôn khi ít thời gian, rảnh tay, mệt** — P1,P2 | Micro-session, nghe rảnh tay | Không *thấy tội lỗi* khi bận; giữ thói quen nhẹ nhàng | Audio Review Mode (hands-free) | ✅ |
| J7 | **Đọc đúng chữ theo chuẩn vùng** (furigana JA / Zhuyin+phồn thể Đài / pinyin) — P1,P3,P7 | Hiển thị cách đọc đúng chuẩn địa phương | *Tự tin phát âm đúng*, hoà nhập đúng kiểu bản địa | Furigana JA ✅, Pinyin ZH ✅; **Zhuyin + phồn thể chuẩn Đài ❌** (`stub_zh_tokenizer.dart:22`, TTS `zh-CN`) | 🟡 |
| J8 | **Nhận nghĩa bằng ngôn ngữ phù hợp** (bản ngữ cho Nhóm B; cầu nối EN cho non-Việt) — P4,P5,P6,P7 | Nghĩa + ví dụ ra đúng ngôn ngữ người dùng | Học *không mệt* vì bridge kép; cảm giác "app dành cho mình" | Nghĩa chỉ ra `vi/en`; **zh-Hant/ja làm đích ❌**; locale Nam Á ❌ | 🟡 |
| J9 | **Qua kỳ thi** (JLPT/HSK/TOCFL) — P1,P3,P4,P5 | Badge trình độ, gợi ý từ theo level, luyện dạng thi | Đúng lộ trình, *giảm lo thi*, có mục tiêu rõ | JLPT/HSK badge (passive); **TOCFL ❌**; luyện-dạng-thi ❌ (Migii làm) | 🟡 |
| J10 | **Dùng được khi sóng yếu** (nhà máy, tàu điện) — P2 | Từ điển/dịch offline | *An tâm* không mất công cụ đúng lúc cần | **KHÔNG offline** — dict cache chỉ in-memory, translate online-only (`translation_service.dart:172` trả `OFFLINE`) | ❌ |

## B2. Đọc bảng — mạnh/yếu

- **Panji mạnh ở lõi "dịch nhanh + học lại" cho người Việt (J1, J2 vi/en, J3, J6):** đây là wedge translate→save→SRS, phục vụ tốt phần lớn cảm xúc *tiến bộ / tự tin tức thì*. Không cần đầu tư thêm nhiều.
- **Yếu/thiếu tập trung ở 5 chỗ — đều gắn cảm xúc mạnh chưa được chạm:**
  - **J4 (giấy tờ hành chính):** cảm xúc *lo âu/bất lực* của lao động xa xứ — **mạnh nhất, chưa ai phục vụ tốt**. Content Mode có nhưng Premium + không tối ưu giấy tờ.
  - **J10 (offline) + J5 (OCR bị khoá):** đúng nhóm lao động (P2) đông nhất & nhạy giá — công cụ "biến mất" khi sóng yếu, và OCR (thứ họ cần nhất cho giấy tờ/biển báo) lại nằm sau paywall.
  - **J7 + J8 (Đài + Nhóm B):** thiếu Traditional/Zhuyin và ngôn ngữ đích bản ngữ → chặn cả thị trường Đài (tăng nhanh nhất) lẫn nhóm bản xứ.
  - **J9 (TOCFL/luyện thi):** cân nhắc kỹ vì đụng Migii "trong nhà".

## B3. Đề xuất feature cho JTBD yếu (mỗi feature nêu rõ Function + Emotion)

### ⭐ F1 — "Trợ lý Giấy tờ" (Document & Admin Assist) → J4 + J5
- **Function:** chụp **nhiều trang** giấy tờ (visa/thuế/bảo hiểm/hợp đồng/thông báo trường-thành phố) → OCR → dịch đoạn → **glossary hành chính** (giải nghĩa thuật ngữ 在留/年金/確定申告…) + tóm tắt "**việc cần làm / hạn chót**".
- **Emotion phục vụ:** biến *lo âu & bất lực* trước giấy tờ quan trọng → *kiểm soát, an tâm*. Đây là cảm xúc mạnh nhất & khác biệt nhất — Google/DeepL dịch được chữ nhưng không "giải thích thủ tục".
- **Tận dụng code:** `ocr_service` + Content Mode (dịch đoạn) + eUp `/v1/translate`; thêm glossary tĩnh + lớp tóm tắt.
- **Persona:** P2 (đông nhất), P1, gijinkoku. **Effort:** TB. **Ưu tiên: CAO (killer emotional job).**

### ⭐ F2 — "Gói Đài Loan" (Traditional + Zhuyin + TOCFL nhẹ) → J7 + J8 + J9
- **Function:** hiển thị **phồn thể chuẩn** + **Zhuyin (Bopomofo) ruby** song song Pinyin; TTS giọng **zh-TW**; badge/lộ trình **TOCFL**.
- **Emotion:** *tự tin đọc-nói đúng kiểu Đài*, cảm giác "app hiểu người học ở Đài" (không bị áp chuẩn đại lục).
- **Tận dụng:** Hanzii đã trả field `traditional` (`hanzii_result.dart:10`); cần tokenizer nhận phồn thể + bảng Zhuyin + TTS zh-TW.
- **Persona:** P3, P7 (người Việt/Indonesia ở Đài), nền cho P4. **Effort:** TB–Cao. **Ưu tiên: CAO chiến lược** (mở thị trường tăng +44%/năm).

### ⭐ F3 — "Ôn nhẹ từ lịch sử dịch" (Reactive → Retention hook) → J3 cho nhóm P2
- **Function:** người "dịch-để-hiểu-ngay" (P2) không lưu gì → gom **lịch sử dịch** thành *gợi ý ôn nhẹ*: noti "3 từ bạn tra hôm nay — ôn 30 giây?" (không ép lưu thủ công); 1 chạm nạp vào Audio Review.
- **Emotion:** *tiến bộ mà không tốn công* — gỡ đúng điểm yếu retention của nhóm reactive (JTBD "hiểu ngay" vốn không sinh thói quen học).
- **Tận dụng:** `translation_history` + SRS + Audio Review sẵn có. **Effort:** Thấp–TB. **Ưu tiên: CAO (rẻ, cứu retention nhóm đông nhất).**

### F4 — "Offline Essentials" → J10
- **Function:** tải gói từ điển + cụm câu cốt lõi offline (theo JLPT/HSK level) để tra khi mất mạng; **dịch câu offline bằng AI on-device** (fallback); queue dịch chất-lượng-cao khi có mạng lại.
- **Emotion:** *an tâm* — công cụ luôn còn đó ở nhà máy/tàu điện. (Mazii lấy chính điều này làm điểm mạnh.)
- **Lưu ý:** hiện **chưa có offline** (đã verify). **Effort:** TB (cần persist dict + gói asset). **Ưu tiên: TB** (đánh giá sau F1/F3). → **Feasibility on-device AI: xem Phụ lục C.**

### F5 — "Nhóm B: dịch câu ja↔zh + nghĩa bản ngữ" → J2 + J8 cho P4/P5
- **Function:** thêm **đích dịch câu** = tiếng Trung phồn thể (P4) / tiếng Nhật (P5) + nghĩa/ví dụ + UI ngôn ngữ đó; tạm pivot qua EN nếu chưa có MT trực tiếp `ja↔zh`.
- **Emotion:** học *translate-first bằng tiếng mẹ đẻ* — cảm giác "học từ đời thật, giải thích bằng tiếng của mình".
- **Effort:** Cao (MT + dict route + i18n zh-Hant/ja). **Ưu tiên: TB–thấp**, làm sau khi chốt định vị & sau F2 (đã có nền phồn thể).

### F6 — "Chất lượng cầu nối EN + locale Nam Á" → J8 cho non-Việt
- **Function:** đảm bảo nghĩa `ja→en`/`zh→en` đủ tốt để bán cho người học bản ngữ tiếng Anh (nhất là ZH→EN qua Hanzii AES); *cân nhắc* thêm UI Nepali/Burmese cho cụm Nhật ~101K.
- **Emotion:** "app dành cho mình" cho nhóm hiện English-only. **Effort:** Thấp (EN quality) → Cao (locale). **Ưu tiên: Thấp** (EN-quality làm trước, gần như free).

## B4. Ưu tiên (Impact × Effort) & gợi ý sequence

| Feature | Impact (số user × cường độ cảm xúc) | Effort | Ưu tiên |
|---|---|---|---|
| **F1 Trợ lý Giấy tờ** | Rất cao (lao động đông + cảm xúc mạnh nhất) | TB | **1** |
| **F3 Ôn nhẹ từ lịch sử** | Cao (cứu retention nhóm đông) | Thấp | **2** |
| **F2 Gói Đài Loan** | Cao (thị trường tăng nhanh nhất) | TB–Cao | **3** |
| F4 Offline | TB–Cao (an tâm lao động) | TB | 4 |
| F5 Nhóm B ja↔zh | TB (thị trường tốt, build lớn) | Cao | 5 |
| F6 EN quality + locale | Thấp–TB | Thấp→Cao | 6 (EN-quality kèm bất kỳ wave) |

**Gợi ý:** **Wave gần = F1 + F3** (đều đánh vào nhóm lao động Việt ở Nhật — đông nhất, khớp product, cảm xúc mạnh, effort thấp/vừa). **Wave sau = F2** (mở Đài Loan). **F5 (Nhóm B)** chỉ sau khi anh chốt định vị vs Mazii/Hanzii và đã có nền phồn thể từ F2.

> Mọi con số impact ở đây là **định tính** (dựa personas + số liệu §2/§A). Trước khi cam kết PRD, validate bằng phỏng vấn (đặc biệt: cảm xúc "giấy tờ hành chính" của P2, và tiếng Anh của cụm Nepal/Myanmar — xem §7 & §A5).

---

# Phụ lục C — Feasibility: dịch offline bằng AI on-device (F4 / J10)

**Ngày:** 2026-08-12 · **Câu hỏi:** Có dùng được Foundation Model của iOS / AI on-device Android để dịch offline không? · **Ưu tiên kiểm chứng:** `ja/zh → vi` (tiếng đích chính).

## C0. Kết luận nhanh (verdict)

**Khả thi — nhưng chỉ ở vai trò "fallback offline / chế độ máy bay", KHÔNG thay được API cloud làm đường dịch chính.** Ba lý do gắn thẳng với Panji:

1. **Chất lượng `ja/zh→vi` on-device kém đúng chỗ Panji cần nhất.** ML Kit **pivot qua tiếng Anh** (ja→en→vi, double-hop) → làm phẳng kính ngữ, sai đại từ/ngôi, vỡ lượng từ/trợ từ — mà đây chính là *giá trị sư phạm* (độ chính xác register/particle) của app học. Apple thì tự cảnh báo "chất lượng kém hơn cho ngôn ngữ ngoài tiếng Anh".
2. **Vietnam-first = Android tầm trung áp đảo** → Gemini Nano (chỉ Pixel 8+/S24+, và **không có API dịch**) loại thẳng; Apple Foundation Models cũng chỉ chạy máy A17 Pro+ (thiểu số).
3. **Dịch offline ≠ từ điển offline.** Ngay cả khi dịch câu chạy offline, **depth học vẫn online**: Mazii/Hanzii (nghĩa từ, JLPT/HSK badge, ví dụ) + furigana/pinyin (eUp API) đều cần mạng. → "offline mode" chỉ giúp *hiểu gist câu*, chưa *học sâu* được.

> **Điểm sáng đã có:** app **đã chạy on-device** phần tách từ — kuromoji (JA, cả 2 nền) + NLTokenizer qua MethodChannel (ZH iOS). Nên "chạm từ để xem mặt chữ/cách tách" offline là khả thi; chỉ *nghĩa* là thiếu.

## C1. Ràng buộc phía Panji (đã verify)

| Ràng buộc | Thực tế | Hệ quả |
|---|---|---|
| iOS deployment target | **15.5** (`project.pbxproj`) | Apple Translation (17.4+) & Foundation Models (26) chỉ chạy máy mới → phải `@available` + fallback; phủ **một phần** user |
| Tokenizer on-device | kuromoji JA + NLTokenizer ZH (MethodChannel) sẵn | Có tiền lệ Swift platform-channel → thêm Translation framework cùng pattern |
| Dịch hiện tại | eUp cloud, **online-only** (`translation_service.dart:172` trả `OFFLINE`) | Cần thêm lớp fallback, không có sẵn |
| Từ điển | Mazii/Hanzii cache **in-memory** (không persist) | Nghĩa từ **không** offline được bằng on-device translate — cần giải pháp riêng |

## C2. So sánh 4 lựa chọn (có nguồn)

| Lựa chọn | Hỗ trợ `vi`? | Nguồn `ja/zh`? | Đa nền tảng? | Flutter-ready? | Chất lượng | Hợp vai trò |
|---|---|---|---|---|---|---|
| **Apple Foundation Models** (LLM on-device, iOS 26) | Có, nhưng **rất mới** (cuối 2025), Apple cảnh báo kém cho non-EN | Có (trong 23 locale) | iOS-only, chỉ máy Apple Intelligence (A17 Pro+) | ❌ chưa có plugin → Swift channel | LLM tổng quát, **không tune dịch** | ❌ không hợp (rủi ro hallucination) |
| **Apple Translation framework** (`TranslationSession`, iOS 17.4+) | Có, thêm ~2025 (mới hơn ja/zh) | Có, ổn định | iOS-only | ❌ chưa có plugin → Swift channel | **NMT chuyên dịch** — tốt nhất phía Apple | 🟡 nâng cấp chất lượng offline *chỉ trên iOS mới* |
| **Google ML Kit On-Device Translation** | Có | Có | ✅ **iOS + Android** | ✅ `google_mlkit_translation` (community) | Phrase-level "casual", **pivot qua EN** | ✅ **lựa chọn fallback đa nền tảng thực tế nhất** |
| **Gemini Nano / AICore / ML Kit GenAI** | — không có API dịch | — | Android-only, máy hẹp | — không có surface | Không áp dụng | ❌ loại |

Nguồn: Apple ML Research (Foundation Models 2025), WWDC24 "Meet the Translation API", WWDC25 "Foundation Models framework", ML Kit translation language support (developers.google.com), pub.dev `google_mlkit_translation`, Android Developers blog (ML Kit GenAI 8/2025), SamMobile/Android Police (Gemini Nano devices). Chi tiết + confidence trong transcript research.

## C3. Vì sao chất lượng là rủi ro *đặc biệt* với Panji

- ML Kit tự định vị "casual and simple translations", Google khuyến nghị Cloud API khi cần độ chính xác. Với **pivot ja→en→vi**: kính ngữ Nhật bị phẳng, đại từ trung tính → sai ngôi tiếng Việt (bài toán khó cả với cloud MT), thành ngữ/lượng từ vỡ.
- Panji là app **học**, không phải "dịch cái menu cho xong" — sai register/particle làm **hỏng giá trị dạy**. Nên on-device chỉ nên dùng khi *không có lựa chọn* (mất mạng), và **phải gắn nhãn rõ** "bản dịch offline — chất lượng cơ bản".
- ⚠️ **Không có benchmark ja/zh→vi on-device công khai** (nghiên cứu không tìm ra) → **bắt buộc tự test** trước khi quyết.

## C4. Kiến trúc đề xuất (NẾU làm F4)

1. **Đường chính giữ nguyên:** eUp cloud (chất lượng cao) khi có mạng.
2. **Fallback offline = ML Kit** (`google_mlkit_translation`, iOS+Android) — tải pack `ja/zh/vi/en` theo nhu cầu; kích hoạt **chỉ khi** `translation_service` trả `OFFLINE`; UI gắn nhãn "offline · chất lượng cơ bản" + nút "dịch lại chất lượng cao khi có mạng".
3. **(Tùy chọn) Nâng cấp iOS:** trên máy iOS 17.4+ dùng **Apple Translation framework** (NMT tốt hơn ML Kit) qua Swift MethodChannel — cùng pattern NLTokenizer đã có; máy cũ + Android rơi về ML Kit.
4. **Depth offline (tách bài):** để "học sâu" hoạt động offline cần **persist một gói từ điển** (Mazii/Hanzii cache → SQLite theo JLPT/HSK level) — **việc riêng, tốn hơn**, không giải quyết được bằng on-device translate. Đây mới là thứ Mazii làm mạnh; cân nhắc tách thành sub-feature.

## C5. Phải làm trước khi build (go/no-go gate)

1. **Test chất lượng thật:** lấy ~50 câu thật từ deck SRS, chạy song song **ML Kit vs Apple Translation vs eUp API** cho `ja→vi` và `zh→vi`, chấm register/particle/lượng từ. Đây là gate quyết định.
2. **Verify tiếng Việt Apple Translation** trực tiếp trên `developer.apple.com/documentation/translation` (research không render được trang gốc — chỉ nguồn thứ cấp).
3. **Rủi ro plugin:** `google_mlkit_translation` là community-maintained (không phải Google chính chủ) → theo dõi maintenance; đo kích thước pack + tăng app size thật.
4. **Quyết định scope:** offline chỉ phục vụ **J1 "hiểu gist"** (P2 lao động sóng yếu), **KHÔNG** hứa "học sâu offline" trừ khi làm luôn depth-dict pack ở #4/C4.
