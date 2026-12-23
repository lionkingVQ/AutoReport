# Bamii / Panji — Sản phẩm là gì, làm việc gì, core feature, painpoint

> **Report Date:** 21/08/2026 · **Period:** tài liệu tới 17/08/2026 · trạng thái store kiểm trực tiếp ngày 21/08/2026
> **Scope:** Sản phẩm mới thuộc hệ eUp — nhận diện sản phẩm: là gì · làm việc gì · core feature · painpoint. Đa nền tảng (iOS + Android), đa thị trường.
> **Nguồn:** (1) Google Drive `docs/` của dự án — 63 file .md (prd/ 18 file, product/ + research/, features/ 16 dossier, release/, design/, engineering/, vendor/); (2) Google Sheet "Bamii | Weekly Report" — tab Weekly Plan, Test 1908, Test 2108; (3) **đối chiếu ngoài tài liệu:** trang App Store + Google Play của chính app, danh mục app trong tài khoản App Store Connect của eUp.
> **Sản phẩm:** Panji / Bamii (PA)
> **Phân tích bởi:** Claude
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Đính chính 24/08/2026 — một kết luận đã bị lật:** kết luận "app đứng tên nhà phát hành ngoài eUp, Marketing không có quyền truy cập số liệu" là **SAI cho iOS**. Ngày 21/08 repo chỉ nối MỘT nhà Apple (nhà 22 app Mazii/Todaii), nên phép tra danh mục không thể thấy Panji; nhà Apple thứ hai và thứ ba được nối ngày 22/08 — một ngày sau báo cáo này. Kiểm lại trực tiếp ngày 24/08: iOS nằm trong nhà Apple thứ hai của eUp. Android vẫn đúng là chưa nối được. Ba chỗ đã sửa: §0 điểm 4 · §2 bảng nhà phát hành · §8.2 dòng 1 · §10.1. Xem bản đồ quyền ở §8.2.

---

## 0. Chốt (TL;DR — đọc 30 giây)

1. **Sản phẩm là app dịch Nhật/Trung → Việt/Anh gắn liền với học từ vựng.** Một câu dịch xong lưu được thành thẻ, rồi thuật toán nhắc-lại-ngắt-quãng đưa từ đó quay lại đúng lúc sắp quên. Flutter, iOS + Android, 17-18 ngôn ngữ giao diện, bundle `com.eup.bamii`, dùng từ điển Mazii (Nhật) + Hanzii (Trung) của eUp.
2. **App ĐÃ phát hành công khai trên cả hai store** — không phải "sắp ra mắt" như tài liệu nội bộ ghi. iOS live từ **12/08/2026**, bản hiện tại **2.10.4 cập nhật đúng sáng 21/08/2026**. Android live, cập nhật **14/08/2026**, **10+ lượt tải**.
3. **Tên sản phẩm KHÔNG thống nhất giữa hai store.** iOS bán dưới tên **"Panji - Japanese & Chinese"**; Android vẫn là **"Bamii — Dịch & Học" / "Bamii — Translate & Learn"**; toàn bộ 63 file tài liệu vẫn viết "Bamii". Lý do đổi tên trên iOS có thể suy được: tên "Bamii" đã bị một app khác chiếm trên App Store (*Bamii: CBT AI Thought Journal*, live 20/04/2026) và domain `bamii.app` thuộc công ty khác.
4. **iOS nằm TRONG nhà Apple thứ hai của eUp; chỉ Android là chưa nối được.** *(sửa 24/08 — bản 21/08 kết luận ngược, xem dòng đính chính ở đầu file)* App `Panji - Japanese & Chinese` (id `6793432787`, bundle `com.eup.bamii`) nằm trong nhà Apple thứ hai, cùng nhà với **HeyWrite** — chính codebase Panji được dựng lại từ đó — và 19 app eUp khác (Migii, Hanzii, HeyJapan, HeyKorea, HeyChina, Janki, Jaemy, Dunno, Faztaa, e-Speak…). Tên **"Linh Nguyen"** trên listing là tên hiển thị của tài khoản đó, không phải bằng chứng app ở ngoài eUp. Android đứng tên **"Language Skills Studio"**: `com.eup.bamii` không có file báo cáo nào trong cả ba kho Play của eUp, trong khi app cùng gốc `com.eup.heywrite` có dữ liệu tới tháng 8/2026 — tức bản Android ở một nhà phát hành thứ tư chưa nối. Hệ quả thật: iOS thiếu **quyền analytics trên chìa khoá**, không thiếu quyền sở hữu — đó là việc xin trong nhà.
5. **Vòng lặp cốt lõi = Dịch → Lưu thẻ → Ôn SRS**, với 4 cửa vào cho bước "Dịch" (gõ/dán, ảnh OCR, giọng nói, camera trực tiếp) và 2 tầng chiều sâu (Chế độ đọc bài dài / Read Pro, Từ điển sâu JLPT/HSK + Hán tự).
6. **Bản live có 3 tính năng mà tài liệu nội bộ ghi là "chưa có / bị khoá":** cặp **Nhật → Trung** (kèm nghĩa giản thể + phồn thể), **hệ thống Level JLPT/HSK + danh hiệu khoa bảng**, và **chế độ ôn bằng nghe**. Tài liệu (bản mới nhất 17/08) đang lạc hậu so với bản đang bán.
7. **Painpoint tuyên bố thì rõ, bằng chứng người dùng thì chưa có.** Trong 63 file không có một dòng nào từ người dùng thật (0 phỏng vấn, 0 khảo sát đã chạy). Con số đỡ toàn bộ lý do tồn tại của sản phẩm — *"90% bỏ cuộc ở bước copy từ → thẻ"* — không nguồn, không định nghĩa, không phương pháp. Tin tốt: **con số này KHÔNG đi ra store** (bản mô tả đang bán đã được viết lại hoàn toàn, không còn "90%").
8. **Số liệu vận hành thì tồn tại, chỉ là chưa ai lấy.** Tài liệu kết luận "không có số" vì Firebase chưa nối BigQuery — nhưng đó chỉ chặn phân tích event tự định nghĩa, không chặn báo cáo người dùng của Firebase/GA4, cũng không chặn số của App Store Connect / Play Console. App đã live 9 ngày, có lượt tải, có chat trong app. **Đây là "chưa xuất ra", không phải "không có".**

---

## 1. Sản phẩm là gì

| Hạng mục | Nội dung |
|---|---|
| Tên nội bộ | **Bamii** — nghĩa tự khai là "bánh mì ký ức" (memory bread) |
| Tên đang bán | **Panji** (iOS) · **Bamii** (Android) — chưa thống nhất |
| One-liner nội bộ | "Biến việc *dịch* tiếng Nhật/Trung thành việc *học từ vựng*" |
| One-liner đang bán (iOS) | "Biến tiếng Nhật/Trung bạn gặp ngoài đời thành từ vựng bạn thật sự nhớ được" |
| Định vị tuyên bố | Người bạn đồng hành khi dịch, biến lượt tra thành từ vựng lâu dài — không phải trình dịch thuần, không phải flashcard thuần |
| Nền tảng | Flutter, iOS (tối thiểu iOS 15.5) + Android · bundle `com.eup.bamii` · Firebase `bamii-d8ed4` · dung lượng ~142 MB |
| Cặp dịch | Nhật ↔ Việt · Nhật ↔ Anh · Trung ↔ Việt · Trung ↔ Anh · **Nhật → Trung** (bản live) |
| Giao diện | 17 ngôn ngữ trên listing iOS (tài liệu ghi 18) |
| Từ điển | Mazii (Nhật) + Hanzii (Trung) — hạ tầng nội bộ eUp |
| Mô hình | Freemium. Free: 20 lượt dịch/ngày · 1 bộ thẻ · 50 thẻ/bộ. Premium: tháng / năm / vĩnh viễn |
| Xếp hạng nội dung | 4+ · danh mục Education |
| Gốc gác | Dựng bằng cách xoá sạch và làm lại từ codebase **HeyWrite** (app luyện chữ, hiện vẫn đang bán: iOS *HeyWrite: Master Handwriting* v3.2.2, Android *HeyWrite: Learn to write* 1K+ lượt tải, cùng nhà phát hành) |

**Chỉ số Bắc Đẩu sản phẩm tự đặt:** Số lần dịch · Số từ học được (thẻ đã lưu + đã ôn ≥1 lần). Đếm phụ: Sessions/tuần. Bổ sung cho giai đoạn sau: "Chất lượng học" = tỷ lệ dịch→học, để chống tình trạng dịch nhiều nhưng không học.

---

## 2. Trạng thái phát hành thật (kiểm trực tiếp 21/08/2026)

Phần này đối chiếu ngoài tài liệu, vì tài liệu nội bộ và Sheet kế hoạch đều mô tả sản phẩm ở trạng thái *chờ duyệt*.

| | iOS — App Store | Android — Google Play |
|---|---|---|
| Đang bán công khai | **Có**, từ 12/08/2026 | **Có** |
| Tên hiển thị | Panji - Japanese & Chinese *(TW: Panji - 日語和中文)* | Bamii — Dịch & Học / Bamii — Translate & Learn |
| Bản hiện tại | **2.10.4**, cập nhật 21/08/2026 | 2.9.1, cập nhật 14/08/2026 |
| Nhà phát hành trên listing | Linh Nguyen (cá nhân) — *sửa 24/08:* đây là tên hiển thị của **nhà Apple thứ hai của eUp**, không phải tài khoản ngoài | Language Skills Studio — *sửa 24/08:* nhà phát hành Play chưa nối vào repo, xác nhận bằng việc quét cả ba kho Play của eUp |
| Giá | Miễn phí | Miễn phí |
| Lượt tải / đánh giá | 0 đánh giá | **10+ lượt tải** |
| Thị trường đã kiểm | VN · US · JP · TW (đều có mặt) | US · VN |

Ba điều rút ra:

- **Tài liệu nội bộ lạc hậu hơn bản đang bán.** ROADMAP 15/08 ghi "2.9.1 đã submit (chờ duyệt)"; bản tổng hợp dành cho handover/nhà đầu tư còn ghi 2.4.5 và "1.0 chờ resubmit". Thực tế đã bán 2.10.4. Sheet kế hoạch tuần 31/08-06/09 vẫn để việc "chốt có submit 2.10.4 công khai không" ở trạng thái *To Do* — trong khi bản đó đã lên store sáng 21/08.
- **Hai store hai tên** là vấn đề thương hiệu cần xử lý ngay, không phải sau: keyword, icon, mọi bài truyền thông, mọi link dẫn đều phụ thuộc chốt được một tên.
- **App đã live 9 ngày** ⇒ mọi phát biểu "chưa ra mắt" trong tài liệu (và mọi kế hoạch dựa trên đó) cần đọc lại.

---

## 3. Làm việc gì — vòng lặp cốt lõi

```
Gặp từ/câu Nhật-Trung  →  DỊCH (gõ/dán · ảnh · nói · camera)  →  bản dịch < 2 giây
                                       │
                          LƯU THẺ 1 chạm (giữ nguyên câu gốc)
                                       │
                     Nhắc mỗi ngày nếu có thẻ tới hạn  →  ÔN theo SRS 4 nút
                                       │
                          gặp lại từ ngoài đời  →  dịch tiếp (vòng lặp)
```

Sản phẩm đo vòng lặp này bằng 5 phễu đã chốt: **F0 Activation** (mở app → dịch thành công → lưu thẻ → xong 1 phiên ôn), F1 Dịch, F2 Lưu thẻ, F3 Ôn tập, F4 Onboarding. Ba điểm rơi mà tài liệu chỉ ra là quan trọng nhất:

| Điểm rơi | Nghĩa |
|---|---|
| Mở app → dịch thành công | User có hiểu giá trị lõi không |
| Dịch thành công → lưu thẻ | User coi đây là app học, hay chỉ là trình dịch dùng-một-lần |
| Lưu thẻ → ôn xong 1 phiên | Thói quen ôn — rủi ro giữ chân lớn nhất |

**Chưa có số cho điểm nào — nhưng số lấy được ngay.** Tài liệu quy nguyên nhân cho việc Firebase chưa nối BigQuery; thực tế BigQuery chỉ cần cho phân tích event tự định nghĩa. Bốn nguồn đang có số mà chưa ai quét: báo cáo người dùng của Firebase/GA4 trên dự án `bamii-d8ed4`; App Store Connect (lượt tải, phiên, crash, giữ chân từ 12/08); Play Console (10+ lượt tải, luồng cài đặt); và collection chat trong app. Điều kiện chặn duy nhất là **quyền truy cập** (xem §0.4), không phải hạ tầng đo. *(sửa 24/08:* trong bốn nguồn đó, App Store Connect đã đọc được phần thông tin app + đánh giá — kết quả là 0 đánh giá có nội dung — nhưng lượt tải/phiên/giữ chân thì chìa khoá hiện có chưa được cấp quyền; Play Console chưa nối được nhà phát hành của bản Android.*)*

---

## 4. Core feature

Trạng thái dưới đây lấy theo bản **đang bán** (mô tả + release notes trên store) đối chiếu với ROADMAP 15/08 — **không** lấy theo trường Status trong từng PRD, vì các PRD không được cập nhật sau khi ship (PRD Read Pro vẫn ghi "Draft" dù đã bán).

### Nhóm 1 — Vòng lặp lõi (miễn phí)

| Feature | Làm gì |
|---|---|
| **Dịch văn bản** | Gõ/dán Nhật-Trung → Việt/Anh; tự dịch sau 600ms ngừng gõ; lịch sử lượt dịch |
| **Nhập bằng giọng nói** | Nói để dịch, nhận diện trên máy (không cần server) |
| **Lưu vào bộ thẻ** | 1 chạm biến bản dịch thành thẻ; giữ cả câu gốc; lưu hàng loạt từ một bài |
| **Ôn tập SRS** | Thuật toán FSRS (thế hệ sau SM-2 của Anki); **4 hình thức**: thẻ lật · chọn đáp án · điền nghĩa · **nghe**. Kèm streak, lịch ôn dạng heatmap, danh sách từ khó nhất |
| **Luyện nói** | Nói lại từ đã học, chấm bằng nhận diện giọng |
| **Hệ thống Level** | Đặt trình JLPT (N5-N1) hoặc HSK (1-6); app chỉ ra từ nào đúng trình, từ nào là bước kế tiếp; **danh hiệu khoa bảng** theo tiến độ học |
| **Từ điển sâu** | Nhãn JLPT/HSK, câu ví dụ, phân tích Hán tự từng chữ, độ phổ biến của từ |
| **Nghĩa theo ngữ cảnh** | Một từ nhiều nghĩa → hiện các nghĩa khác nhau, chọn nghĩa đúng lúc lưu thẻ |
| **Câu ví dụ cá nhân** | Ví dụ cho mỗi từ lấy từ chính các câu người dùng đã dịch |
| **Mục tiêu + huy hiệu** | Mục tiêu mỗi ngày, huy hiệu theo cột mốc, nhắc lại theo lịch |
| **Chat trong app** | Người dùng nói chuyện trực tiếp với đội sản phẩm |
| **Nền tảng** | Chế độ tối · 17 ngôn ngữ giao diện · đăng nhập Apple/Google/Email |

### Nhóm 2 — Chiều sâu / Premium

| Feature | Làm gì |
|---|---|
| **Chụp ảnh dịch (OCR)** | Ảnh → nhận chữ → dịch. Quét menu, biển hiệu, sách, ảnh chụp màn hình |
| **Camera trực tiếp** | Chĩa máy vào chữ, đọc ngay tại chỗ, lưu từ |
| **Chế độ đọc + Read Pro** | Dán bài báo/lời hát/đoạn chat → thành bài đọc: furigana/pinyin cả bài (ẩn được để tự kiểm tra), dịch cả đoạn, nghe có tô sáng từng câu, thư viện bài đọc đã lưu, trích hàng loạt từ mới vào bộ thẻ |
| **Nhật → Trung** | Dịch Nhật sang Trung kèm nghĩa **cả giản thể và phồn thể** — tài liệu nội bộ ghi việc này còn bị khoá, nhưng bản live đã có |

### Chưa có

Không có chế độ **offline** (cả dịch lẫn từ điển đều phải gọi mạng — trong khi đây là điểm mạnh của Mazii) · **Zhuyin (Bopomofo)** cho thị trường Đài · đồng bộ đa thiết bị chỉ có chiều đẩy lên, chưa kiểm chứng chiều kéo về · chia sẻ streak, Share Extension, widget: chưa nối.

---

## 5. Painpoint — sản phẩm nói giải quyết gì

> ⚠️ **Toàn bộ mục này ở mức giả định.** Nguồn duy nhất là một file research nội bộ, mà chính file đó xác nhận chưa có phỏng vấn, chưa có khảo sát, chưa có analytics. Không dùng để phân bổ ngân sách trước khi kiểm.

### 5.1 Painpoint gốc (tuyên bố)

Người học liên tục gặp từ mới ngoài đời (đọc truyện, xem anime, menu, biển hiệu, tin nhắn). Hai việc họ cần: **hiểu ngay câu này**, và **nhớ được từ vừa gặp**. Ma sát mà sản phẩm nói mình xoá: phải nhảy giữa app dịch và app flashcard, và bước copy từ sang thẻ là chỗ người ta bỏ.

**Tiền đề này chưa được kiểm, và có bằng chứng ngược trong chính tài liệu.** Cùng file research ghi Mazii/Hanzii/Migii "đã làm đúng vòng lặp tra/dịch → lưu → SRS cho người Việt, đã có user base lớn", và gọi Pleco là "chuẩn vàng" dịch + SRS trong một app. Nếu vòng lặp này đã có người làm với tệp lớn mà vẫn còn chỗ trống, thì có hai cách đọc — chưa ai làm *tốt*, hoặc **ít người muốn làm bước lưu-và-ôn**. Cách đọc thứ hai chưa được xét ở đâu, dù chính tài liệu ghi nhóm người dùng đông nhất "cần hiểu ngay hơn học sâu".

**Cách kiểm rẻ nhất, không cần phỏng vấn:** lấy từ hệ đo của Mazii/Hanzii — trong 90 ngày, bao nhiêu % người tra từ có lưu vào sổ tay, và bao nhiêu % trong số đó quay lại ôn phiên thứ hai. Lưu ý: bộ funnel GA4 nội bộ hiện **chưa có** phễu tra-từ → lưu → ôn (chỉ có onboarding và thanh toán), nên phải thêm một entry vào registry trước khi kéo.

### 5.2 Painpoint theo nhóm người dùng

Nhãn quy mô trong cột đầu là **nhãn của tài liệu gốc**, chưa kiểm chéo với nguồn cấp một.

| Nhóm | Painpoint (giả định) | Khoảng cách với bản hiện tại |
|---|---|---|
| Du học sinh Việt ở Nhật | Tra Google Dịch xong quên ngay; không đọc được kanji; kính ngữ khó; tra lại cùng một từ nhiều lần | Sản phẩm đã phục vụ được |
| Thực tập sinh / kỹ năng đặc định ở Nhật | Không đọc được kanji hành chính (thuế, bảo hiểm, hợp đồng); thuật ngữ xưởng; mạng yếu; ít thời gian | Thiếu **offline**. Nhóm này nghiêng về "hiểu ngay" hơn "học sâu" — nếu đúng thì chỉ số "số từ học được" sẽ thấp ở đúng nhóm lớn nhất. *Câu kiểm được:* so tỷ lệ lưu thẻ của nhóm này với nhóm du học sinh trên tệp người dùng thật |
| Người Việt ở Đài Loan | App học tiếng Trung thường mặc định giản thể + Pinyin, lệch với môi trường Đài dùng phồn thể + Zhuyin; kỳ thi TOCFL ít được hỗ trợ | Bản live **đã có nghĩa phồn thể**; còn thiếu **Zhuyin** và luồng TOCFL |
| Người Đài học tiếng Nhật | Google/DeepL dịch được câu nhưng không giữ lại gì để học; từ điển mạnh tra-từ nhưng dịch câu không mượt; muốn nghĩa bằng phồn thể | Bản live **đã mở Nhật → Trung kèm phồn thể** — khoảng cách này đã hẹp lại nhiều so với tài liệu |
| Người Nhật học tiếng Trung | Cần nghĩa bằng tiếng Nhật | Chưa có hướng Trung → Nhật |

**Về con số Đài Loan:** tài liệu ghi du học sinh Việt tại Đài "+44%" và dùng như tốc độ tăng thường niên ở 3 chỗ. Con số gốc là mức tăng của **riêng năm 2024**; cùng file còn ghi một giá trị khác là +42% (lệch 2 điểm phần trăm) mà không đối chiếu. Nếu dùng để dự phóng cỡ thị trường thì phải nói rõ đang dùng mức một năm hay tốc độ gộp nhiều năm — hai cách cho hai kết quả khác nhau.

### 5.3 Painpoint của chính sản phẩm (QA 19/08 — 17 lỗi trên một phiên)

Tám lỗi rơi đúng vào các bước phễu (chín lỗi còn lại là UX/kỹ thuật ngoài phễu):

- **P0 — Dịch:** gõ một câu 7 chữ bị trừ 3/20 lượt free. Trong ca đó, một ý-định-dịch bị đếm thành 3 lượt. Đội sản phẩm đặt mục tiêu sau khi sửa là số lượt dịch/người/ngày giảm 50-60% — nghĩa là chỉ số "số lần dịch" đang bị phồng, nhưng **hệ số phồng thật chưa được đo** (một ca QA, không có mẫu).
- **P0 — Ôn tập:** phần "Điền từ" chấm sai đáp án đúng (河内 → gõ "hà nội" vẫn bị đánh sai).
- **P0 — Từ điển:** 勉強する tra ra "học hành" (nghĩa danh từ), mất hẳn dạng động từ.
- **P0 — Từ điển:** chữ Trung có 2 cách đọc chỉ trả 1 nghĩa — đúng chỗ đã tuyên bố là điểm khác biệt.
- **P0 — Huy hiệu:** ôn xong phiên đầu tiên không nhận được huy hiệu (mất neo giữ chân của cả tính năng Mục tiêu).
- **P0 — Onboarding:** không cho chọn ngôn ngữ, lấy luôn ngôn ngữ máy.
- **P1 — Kiến trúc thông tin:** người dùng không phân biệt được khối "Dịch" và tính năng "Đọc & Học".
- **P1 — OCR:** "dịch toàn ảnh" treo, màn đứng yên, không có trạng thái lỗi.

**Cần chốt trước khi làm truyền thông:** phiên QA này chạy trên bản nào, và bản 2.10.4 đang bán còn bao nhiêu lỗi P0 ở ba bước phễu. Đổ traffic vào một bản còn P0 ở vòng lặp lõi là mất tiền hai lần.

---

## 6. Bối cảnh cạnh tranh

### 6.1 Bên ngoài

| Đối thủ | Mạnh | Sản phẩm nói mình thắng ở |
|---|---|---|
| Google Dịch / Lens | Độ chính xác + OCR, thống trị Nhật & Đài, miễn phí | Có học từ, không chỉ dịch |
| DeepL | Chất lượng dịch | Có SRS |
| Pleco | Chuẩn vàng phồn thể + Zhuyin + SRS | Có tiếng Việt |
| Anki | SRS mạnh | Không cần dựng thẻ tay |
| MOJi辞書 | Phổ biến với người Đài học tiếng Nhật | — |

**Ba lớp đối thủ chưa có trong tài liệu, cần bổ sung trước khi chốt định vị:**

1. **Trợ lý AI đa năng** (ChatGPT và tương đương) — làm được dịch câu, giải thích ngữ pháp, giải thích sắc thái, miễn phí. Trong hệ eUp đã có tiền lệ ghi nhận người dùng nói thẳng là chuyển sang dùng trợ lý AI thay app từ điển.
2. **Dịch ở tầng hệ điều hành** — dịch và camera dựng sẵn trong iOS/Android, mặc định và miễn phí, làm đúng phần cửa vào mà sản phẩm này gọi là khoảng trống.
3. **Chính Google Dịch cũng đã có lưu từ và luyện tập** — nên "dịch xong là hết" không còn đúng tuyệt đối.

### 6.2 Trong nhà — rộng hơn 3 app

Tài liệu khoanh câu hỏi nội bộ vào Mazii, Hanzii, Migii. Danh mục App Store Connect của eUp cho thấy phạm vi rộng hơn: ngoài **Mazii: Japanese Dictionary**, còn có **Japanese Translator - Mazii** (app dịch đứng riêng, cùng thương hiệu), **Mazii: Japanese Kanji Study** (học Hán tự riêng), **Translate 92 Languages** (app dịch đa ngôn ngữ), **Todaii Super: Learn Languages** (app học hợp nhất), cùng cả họ Todaii theo từng ngôn ngữ.

> Bài toán không phải "sản phẩm mới vs 3 app từ điển" mà là **vs một danh mục đã có app dịch riêng, app học từ riêng, và một app hợp nhất**. Câu hỏi định vị trong tài liệu — *đây là bản hợp nhất thế hệ mới thay Mazii+Hanzii, hay sản phẩm song song nhắm phân khúc khác?* — vẫn chưa ai trả lời, và phải trả lời ở kích cỡ danh mục này.

---

## 7. Độ tin cậy của bằng chứng

Báo cáo này dùng 11 lượt đọc trên **cùng một kho tài liệu** — nhiều lượt đọc đồng ý với nhau chỉ chứng minh tài liệu nói như vậy, không chứng minh nội dung đúng. Nên phần trạng thái phát hành (§2) đã được đối chiếu ra ngoài, và chính lần đối chiếu đó lật lại 3 kết luận lớn (đã live, đổi tên, khác nhà phát hành).

**Bài học ngày 24/08 — lần đối chiếu ra ngoài đó tự sinh một kết luận sai.** Phép tra "app có nằm trong danh mục eUp không" chỉ chạy trên **một** nhà Apple, vì hôm 21/08 repo mới nối một nhà; nhưng kết luận lại viết ở dạng phủ định tuyệt đối ("không nằm trong tài khoản eUp"). Phủ định rút từ một danh mục chưa đầy đủ thì không phải bằng chứng phủ định. Từ nay, mọi câu dạng "không có trong tài khoản/danh mục X" phải kèm **danh mục đó gồm những gì và có đủ chưa**.

| Lớp bằng chứng | Trích dẫn chính xác? | Nội dung đã đối chiếu? |
|---|---|---|
| Trạng thái phát hành, tên, phiên bản, nhà phát hành, lượt tải | Có | **Có** — kiểm trực tiếp trên store 21/08 |
| Tính năng đang có | Có | **Có** — đối chiếu mô tả + release notes bản đang bán |
| Số định cỡ thị trường (JASSO, Bộ Tư pháp Nhật, Bộ Giáo dục & Lao động Đài) | Có, kèm nguồn + năm + tự chấm độ tin cậy | **Chưa** — cần kiểm 2-3 số gốc trước khi dùng để phân bổ ngân sách |
| Trạng thái code / nợ kỹ thuật | Có, trích tới từng dòng | **Chưa** — chỉ chứng minh tài liệu viết gì |
| Hành vi / cảm xúc người dùng | — | **Không có nguồn nào**: 0 phỏng vấn, 0 khảo sát đã chạy, 0 review store, 0 feedback |

Các điểm cụ thể:

1. **"90% bỏ cuộc ở bước copy từ → thẻ"** — không citation, không định nghĩa "bỏ cuộc", không mẫu, không năm; nhưng lại là mệnh đề duy nhất biện minh cho sự tồn tại của sản phẩm. Con số này có trong bản nháp copy store, **nhưng bản mô tả đang bán đã viết lại hoàn toàn và không còn nó** — rủi ro claim công khai đã tự tiêu. Việc còn lại: đừng đưa nó vào bất kỳ bài truyền thông nào, và thay bằng số kéo từ hệ đo Mazii/Hanzii (§5.1).
2. **"Streak 7+ ngày giữ chân gấp 2,4 lần"** — nguồn là blog marketing thứ cấp viết về Duolingo, không phải về sản phẩm này.
3. **"Chưa ai phục vụ tốt nhu cầu giấy tờ hành chính"** — được xếp ưu tiên đầu của định hướng Nhật/Đài, nhưng không có lần quét đối thủ nào cho nhóm app hỗ trợ giấy tờ; và chính tác giả ghi ở cuối file: "mọi con số impact ở đây là **định tính**, cần validate bằng phỏng vấn".
4. Tài liệu tự thừa nhận **chưa quét được xếp hạng app dịch/từ điển ở Đài Loan**, nhưng vẫn tuyên bố "chưa ai làm tốt loop này" — tuyên bố kệ hàng trống trong khi thừa nhận chưa xem được kệ hàng.

**Phân biệt hai loại vấn đề:** tài liệu tự khai giới hạn (tự hạ độ tin cậy, tự ghi vùng chưa quét) không phải lỗi — chỉ cần chạy phần validate còn thiếu. Tài liệu phát biểu quá bằng chứng (annualize mức một năm, dùng nhãn xếp hạng khi chưa có dimension, tuyên bố khoảng trống thị trường khi chưa quét) mới là lỗi cần sửa.

---

## 8. Khoảng trống — chia theo "đã có chủ" và "không ai nhận"

### 8.1 Đang nằm trong kế hoạch tuần (đến 06/09) — không phải khoảng trống của Marketing

Nối BigQuery để chạy được báo cáo phễu · sửa 6 lỗi P0 ở vòng lặp lõi · kiểm cổng phát hành Play (app + keystore) · chốt việc submit công khai bản 2.10.4 (thực tế đã live 21/08) · viết lại kiến trúc trang chủ để tách vai "Dịch" và "Đọc & Học".

### 8.2 Không ai nhận — cần Marketing hoặc cấp danh mục

| # | Thiếu gì | Trạng thái |
|---|---|---|
| 1 | **Quyền truy cập + quyền quyết** | *(sửa 24/08 — thay kết luận "app đứng tên nhà phát hành khác")* Bản đồ quyền đo ngày 24/08: **iOS — thông tin app + listing + đánh giá đọc được** (đã đọc: 0 đánh giá có nội dung); **lượt tải/analytics iOS bị chặn** vì chìa khoá nhà Apple thứ hai chưa được cấp quyền phần đó — không phải vấn đề sở hữu; **doanh thu iOS** cần mã nhà bán của tài khoản đó; **toàn bộ số Android chưa nối** (nhà phát hành thứ tư). Việc số 0 co lại còn hai thứ: xin quyền analytics trên chìa khoá iOS (việc trong nhà) và nối kho báo cáo Play của nhà đang đứng tên bản Android. Quyền quyết giá/listing thì vẫn chưa có chủ rõ |
| 2 | **Một cái tên** | iOS "Panji", Android "Bamii", tài liệu "Bamii". Tên "Bamii" đã bị app khác chiếm trên App Store, domain `bamii.app` thuộc công ty khác. Cần tra tình trạng nhãn hiệu ở các thị trường mục tiêu rồi chốt một tên |
| 3 | **Giá bán** | App đang bán ở trạng thái miễn phí. Chỉ có giá USD "đề xuất" trong tài liệu (tháng 4,99 · năm 29,99 · vĩnh viễn 59,99) và chính file đó xếp vào "chưa quyết". Không có giá VND, không có bảng giá Play, chưa quyết có dùng thử miễn phí |
| 4 | **Chi phí mỗi lượt dịch** | Mọi lượt dịch gọi API tính theo token; phần "Cost & rate limit" trong tài liệu còn để nguyên "TBD". Chưa ai dựng được chi phí/người/tháng |
| 5 | **Mục tiêu kinh doanh** | Không có mục tiêu doanh thu, ARPU, LTV, hay tỷ lệ free→trả phí. Con số kinh doanh duy nhất trong cả bộ: "paywall→mua ≥3%" cho riêng tính năng Read Pro |
| 6 | **Kế hoạch marketing** | Không tồn tại. 63 file đều là product/engineering/release. Không kênh acquisition, không ngân sách, không ASO research (bộ keyword hiện tại tự ghi là "first draft từ memory") — trong khi app đã bán 9 ngày |
| 7 | **Thị trường ưu tiên** | Có research Nhật/Đài, chưa có quyết định. Listing đã có mặt ở VN/US/JP/TW nhưng copy vẫn viết cho người Việt |
| 8 | **Trang pháp lý mang đúng thương hiệu** | Privacy/Terms đang trỏ trang HeyWrite, nội dung mang thương hiệu HeyWrite, không nhắc sản phẩm này. Đây là dạng lỗi hay bị từ chối duyệt, và bản 1.0 đã từng bị từ chối vì lý do liên quan tới EULA |
| 9 | **Chăm sóc người dùng** | 3 email liên hệ khác nhau trong 3 file. Không SLA, không quy trình hoàn tiền |
| 10 | **Feature parity Android** | Android chậm hơn iOS một bản (2.9.1 vs 2.10.4) và tách từ tiếng Trung trên Android còn là bản tạm, chờ giấy phép một bộ dữ liệu không được nói ở đâu khác |

---

## 9. Mâu thuẫn trong tài liệu

### 9.1 Có hậu quả ra ngoài đội — xử lý trước

| # | Mâu thuẫn | Vì sao gấp |
|---|---|---|
| A | **Hai store hai tên sản phẩm** (Panji vs Bamii) | Mọi keyword, icon, bài truyền thông, link dẫn đều phụ thuộc |
| B | **Trang Privacy/Terms mang thương hiệu sản phẩm khác** | Dạng lỗi bị từ chối duyệt, và app đang bán |
| C | **Hai file nhà cung cấp in nguyên văn khoá API**, kèm hai địa chỉ khác nhau (một cái là IP thô không mã hoá) | Rủi ro rò khoá — cần xoay khoá, không chỉ xoá file |
| D | Khai báo **quảng cáo / thu email / độ tuổi** khác nhau giữa hai store | Xem lưu ý bên dưới |

> **Lưu ý về D:** hai form khai báo **không hỏi cùng một câu** — nhãn quyền riêng tư của Apple xoay quanh "thu thập / liên kết danh tính / theo dõi" theo định nghĩa riêng của Apple, còn Data Safety của Google xoay quanh "thu thập / chia sẻ" với miễn trừ khác; "4+" là xếp hạng nội dung của Apple còn mức tuổi trên Play là target age theo chính sách Play. Cùng một app hoàn toàn có thể ra hai bản khai khác nhau mà **cả hai đều đúng**. Vì vậy việc cần làm KHÔNG phải "copy cho giống nhau" (dễ tự tạo vi phạm) mà là: xác nhận hành vi thật của app với Product/Engineering (có thành phần quảng cáo không, có thu email không), rồi khai lại từng store theo đúng taxonomy của store đó.

### 9.2 Lệch nội bộ — ảnh hưởng ai đọc tài liệu

| # | Mâu thuẫn |
|---|---|
| E | **Bản dựng "hiện tại" lệch ở 3 file** (2.4.4 / 2.4.5 / 2.10.0) và cả 3 đều cũ hơn bản đang bán (2.10.4). Bản dành cho handover/nhà đầu tư là bản cũ nhất, và bảng tính năng của nó thiếu 6 tính năng đã có |
| F | File tự nhận là "nguồn chân lý" về tính năng **dừng ở bản 2.4.4** — thiếu trọn 10 bản build sau đó |
| G | Bản roadmap truyền thông xếp **đồng bộ đa thiết bị** vào "Đã có" (nội bộ ghi chưa từng chạy thật) và xếp **Chế độ nghe / Mục tiêu & huy hiệu / Nghĩa theo ngữ cảnh** vào "Sắp ra mắt" (cả ba đã có) |
| H | Bản truyền thông hứa **"cột mốc JLPT/HSK"** dạng phần trăm — hạng mục này đã bị cắt khỏi phạm vi, dù bản live có hệ thống Level theo cách khác |
| I | **Số ngôn ngữ giao diện ghi 3 giá trị** (16 / 18 / danh sách 19 mã); listing iOS thực tế khai 17 |
| J | Điều kiện nghiệm thu của **Camera trực tiếp** trái với quyết định của founder (chặn ở cửa vs cho dùng 3 lần/ngày) |
| K | Trong cây tài liệu có một file thuộc **sản phẩm khác** ("Gramii"), và chuẩn tài liệu lại liệt kê nó như thành phần hợp lệ |

---

## 10. Ba việc cần chốt — kèm phương án, cách đo, điều kiện bác bỏ

### 10.1 Xác lập quyền trước khi làm gì khác

*(mục này viết lại ngày 24/08 — bản 21/08 đặt câu hỏi "app thuộc tài khoản nào", nay đã trả lời được)*

- **Dữ kiện đã đo:** iOS nằm trong nhà Apple thứ hai của eUp (cùng nhà HeyWrite và 19 app khác); bản Android ở một nhà phát hành Play chưa nối. Thông tin app + listing + đánh giá iOS đọc được; lượt tải/analytics iOS bị chặn ở mức **quyền của chìa khoá**; doanh thu iOS cần mã nhà bán; số Android chưa có đường vào nào.
- **Còn phải trả lời:** ai quyết giá và listing của sản phẩm này · ai quyết việc nó ăn vào tệp người dùng của các app đang tạo doanh thu. Hai câu này KHÔNG được trả lời bởi việc app nằm trong nhà eUp.
- **Hai việc mở đường, cả hai đều là việc trong nhà:** xin cấp quyền analytics cho chìa khoá nhà Apple thứ hai · nối kho báo cáo Play của nhà đang đứng tên bản Android (khai `play_package` + kho báo cáo vào sổ dự án).
- **Cách đo:** đọc được lượt tải iOS theo ngày và theo thị trường, và đọc được lượt cài Android — trong tuần này.
- **Chừng nào chưa mở:** mọi kết luận về hiệu quả sản phẩm vẫn dừng ở mức giả thuyết, vì phần duy nhất đọc được (đánh giá) đang bằng 0.

### 10.2 Chốt một tên + ranh giới với danh mục trong nhà

Hai phương án, chọn bằng số chứ không bằng khẩu vị:

| | Phương án A — sản phẩm hợp nhất thế hệ mới | Phương án B — lớp thu nhận cho tệp chưa dùng app nào |
|---|---|---|
| Nội dung | Định vị là bản kế nhiệm Mazii+Hanzii, đầu tư offline + phồn thể/Zhuyin, chạy cả VN | Chỉ mở ở nơi Mazii/Hanzii yếu (thị trường ngoài VN, nhóm translate-first), không chạy VN giai đoạn đầu, dẫn tiếp sang app trong nhà khi người dùng chuyển sang học sâu |
| Ủng hộ | Bản live đã có Nhật→Trung + nghĩa phồn thể — đúng hướng thị trường Đài | Sản phẩm còn 6 lỗi P0 ở vòng lặp lõi và **không có offline**, trong khi offline là điểm mạnh của Mazii |
| Phản đối | Điều người dùng Mazii sang một app chưa có offline, đang lỗi P0 = rủi ro mất người dùng đang trả tiền | Chậm hơn, và cần chốt cơ chế chuyển tiếp giữa 2 app |

- **Hai số cần có trước khi quyết:** (a) mức chồng lấn keyword giữa sản phẩm này và các app trong nhà trên cụm "dịch tiếng Nhật" — nếu cao thì các app cùng nhà tự đẩy giá thầu của nhau; (b) tỷ lệ tra-từ → lưu → ôn phiên 2 trên tệp Mazii/Hanzii (§5.1).
- **Điều kiện bác bỏ:** nếu tỷ lệ lưu-và-ôn trên tệp Mazii/Hanzii thấp, thì vấn đề không phải ma sát giữa 2 app mà là ít người muốn làm bước lưu-và-ôn — lúc đó cả hai phương án trên đều sai đề, phải đổi wedge.
- **Song song, không chờ:** chốt một tên cho cả hai store và tra nhãn hiệu. Chi phí đổi tên hôm nay gần bằng 0 vì app mới bán 9 ngày, 0 đánh giá; sau khi có tệp người dùng và đánh giá thì đắt.

### 10.3 Chốt giá — và chặn rủi ro gói vĩnh viễn bằng số, không bằng cảm giác

- **Cần trước:** chi phí mỗi lượt dịch (lấy từ bảng giá nhà cung cấp trong 2 file đã có), rồi dựng chặn trên = chi phí/lượt × mức dùng thực tế × 36 tháng, cho ba mức dùng thấp/trung/cao.
- **Vì sao không nói "lỗ không giới hạn":** kết luận đó cần đồng thời chi phí biên > 0 kéo dài vô hạn, **không** có giới hạn lượt cho Premium, và người mua gói vĩnh viễn dùng cường độ cao — cả ba chưa kiểm. Tài liệu chỉ ghi giới hạn 20 lượt/ngày cho bậc Free.
- **Điều kiện bác bỏ:** nếu Premium cũng có giới hạn lượt thì rủi ro có chặn trên và cảnh báo này không còn đúng.
- **Các hướng đang bị bỏ, cần đặt cạnh nhau:** giữ gói vĩnh viễn nhưng có giới hạn lượt · bỏ gói vĩnh viễn · bán theo cụm lượt dịch.

---

## 11. Caveat

- Phần tính năng và trạng thái phát hành đã đối chiếu với bản đang bán trên hai store ngày 21/08/2026. Phần trạng thái code, nợ kỹ thuật và painpoint chỉ đọc từ tài liệu, **chưa đối chiếu code**.
- Trạng thái tính năng lấy theo bản đang bán + ROADMAP 15/08, **không** theo trường Status trong từng PRD.
- Vì chưa lấy được số liệu vận hành, mọi phát biểu về hành vi người dùng đều ở mức **giả định**. Bốn nguồn có số mà chưa quét đã liệt ở §3 — điều kiện chặn là quyền truy cập, không phải hạ tầng đo.
- Mọi phát biểu dạng "không có / không tồn tại" trong báo cáo này có phạm vi là **63 file tài liệu tại thời điểm 17/08 + Sheet kế hoạch**, không phải toàn bộ dự án.
