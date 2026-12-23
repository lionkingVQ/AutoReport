# Actions — US / ASO (English default listing)

> **Cập nhật:** 10/07/2026 | **Nguồn:** Report ASO default listing English + quyết định Leader MKT - Lương Thân (LuongTD).
> **Report chi tiết:** [`en_aso_all_20260710_dictionary-first-default-listing.md`](../../../Reports/ASO/en_aso_all_20260710_dictionary-first-default-listing.md)
> **Ghi chú:** Đợt này KHÔNG tạo execution proposal (theo yêu cầu Leader MKT) — actions bẻ trực tiếp từ report + quyết định đã chốt.

---

## Quyết định đã chốt (10/07/2026)

### Tên app: GIỮ "Mazii: Japanese Dictionary" (không đổi)
> Type: Decision | Confidence: ✅ | Source: Lương Thân (LuongTD) duyệt 10/07/2026, sau đánh giá 3 phương án (§3.2 report)

- Chấm điểm: A "Mazii: Japanese Dictionary" (35/50) > C "Japanese Dictionary - Mazii" (34) > B "Mazii: AI Japanese Dictionary" (24).
- **B loại:** đưa "AI" vào tên dính rủi ro Apple/Play siết review AI + "AI" trùng token với "AI Translator" ở Subtitle (Apple không index trùng) + đi đúng pattern JAccent (app nhồi AI, traction thấp nhất nhóm).
- **C không đổi ngay:** giữ làm ứng viên A/B test **sequential** sau (App Name không A/B concurrent được trên App Store) — validate bằng đo thật rồi mới quyết.

### Gate AI: Product xác nhận hết bug dịch
> Type: Decision | Confidence: ✅ | Source: Lương Thân (LuongTD) xác nhận từ Product, 10/07/2026

- Bug dịch AI "gibberish/ký tự lạ" (từng ghi nhận trong review) đã được Product fix → gate mở, được đẩy AI mạnh ở Subtitle + Screenshot + Description.
- Vẫn giữ framing §2.2 (AI dùng cụm cụ thể "AI Translate", gắn hành vi đo được, KHÔNG claim "100% chính xác") như good copy practice.

### Community: số cộng đồng thật >1 triệu user
> Type: Decision | Confidence: ✅ | Source: Lương Thân (LuongTD) xác nhận, 10/07/2026

- Xác nhận cộng đồng Mazii >1 triệu user thật → "1M+ Learners" (SS8) + "over a million" (Description) hợp lệ, khoá dùng. Lưu ý: "1 triệu" là số USER, không phải số mục từ điển (kho ~170K JA→EN).

### Footer chuẩn cuối MỌI long description (luôn có)
> Type: Decision | Confidence: ✅ | Source: Lương Thân (LuongTD) chốt 10/07/2026

- MỌI long description (iOS + Android, mọi market/locale) BẮT BUỘC kết bằng đúng khối:
  ```
  Privacy Policy: https://mazii.net/privacy-policy.html
  Terms of user: https://mazii.net/terms-of-user.html

  Support: support@mazii.net
  ```
- Label "Terms of user" + URL "terms-of-user.html" là ĐÚNG — KHÔNG sửa thành "terms-of-use". Đã thêm vào iOS + Android trong report.

---

## Actions (task tracking)

### #1 — iOS Subtitle: refine sang dictionary + AI dịch | P0 | 🔄 Chờ chốt A/B
- **Hiện tại:** `1M+ Words, Grammar, JLPT & AI` (AI tag rời cuối chuỗi)
- **Khuyến nghị (A):** `Words, Grammar & AI Translator` (30/30) | **Variant B:** `170K+ Words & AI Translator` (27/30)
- **Chờ:** Leader MKT chốt A hay B. Cần app review khi submit.

### #2 — iOS Description: viết lại readability-first | P0 | 🔄 Chờ publish
- **Mới:** 3.393/4.000 ký tự — mở bằng "moment", dictionary → 4 cách tra (Handwrite+Camera đầu) → AI Translate → AI luyện nói (gói AI) → Notebook → JLPT → community. Copy đầy đủ §3.6 report.
- **Chờ:** app review khi submit.

### #3 — iOS Promotional Text: evergreen ngay, seasonal-Dec sau | P1 | 🔄 Đang dùng evergreen
- **Dùng ngay (evergreen):** "Look up any Japanese word by text, camera, or handwriting. AI Translate handles full sentences in context..." (164/170).
- **Swap ~T10–11:** bản seasonal neo kỳ JLPT tháng 12. Không cần review, đổi bất cứ lúc nào.

### #4 — Android Title: GIỮ "Mazii - Japanese Dictionary" | P1 | ✅ Chốt giữ
- AI KHÔNG nhét vào Title (Play Title chỉ 30 ký tự) → dời "AI Translator" sang Short Desc. Tùy chọn đổi separator `-`→`:` đồng bộ iOS (cosmetic).

### #5 — Android Short Desc: refine (gánh AI thay Title) | P0 | 🔄 Chờ chốt A/B
- **Khuyến nghị (B):** `Japanese Dictionary & AI Translator. Translate sentences & study for JLPT.` (74/80)
- **Variant A:** `Japanese Dictionary & AI Translator. Look up by text, camera, or handwriting.` (77/80)
- **Chờ:** Leader MKT chốt A hay B.

### #6 — Android Long Desc: viết lại SEO + readable | P0 | 🔄 Chờ publish
- **Mới:** 3.266/4.000 ký tự — above-fold front-load keyword; AI luyện nói gắn "(AI plan)"; sửa typo dòng ngôn ngữ; keyword density đều (japanese 3.98%, không keyword nào >5%). Copy đầy đủ §4.4 report.

### #7 — Screenshot: bộ 8 ảnh cấu trúc mới | P0 | ⏳ Chờ giao designer-aso
- SS1 Từ điển (hook) · SS2 Handwrite · SS3 Camera · SS4 Voice+Text · SS5 AI Translate · SS6 AI luyện nói · SS7 Notebook · SS8 Community+CTA. Caption + screen spec §5 report.
- **Chờ:** giao `designer-aso` dựng (Google Play hiện 7/8 → cần thêm 1 ảnh). Guard: màn hình không show "unlimited free"; SS1 badge chỉ số từ điển.

### #8 — Setup baseline keyword-rank US/EN | P1 | ⏳ Pending
- Chưa có tracking rank US/EN (chỉ JP/VN/TW/ID). Cần setup trước publish để đo delta.

---

### #9 — Setup baseline keyword-rank tracking US/EN (bổ sung lý do UA attribution, 21/10/2026) | P1 | ⏳ Pending
- **Phát hiện:** 10/07/2026 (gốc), bổ sung 21/10/2026
- **Lý do mới:** `Reports/UA/all_ua_all_20261021_attribution-cannibalization-diagnosis_2025-01_2026-09.md` — Organic US -42,7% YoY Jan-Sep 2026, giảm ĐỀU suốt 91 tuần, KHÔNG gãy theo bất kỳ đợt đổi paid spend nào (kể cả cắt Facebook về 0, giảm 72% tổng paid). Cannibalization loại trừ (tier Minimal). US là thị trường DUY NHẤT trong 5 market chính không có keyword-rank tracking lịch sử → không tự kiểm được nguyên nhân organic.
- **Cần làm:** Setup tracking trước khi điều tra tiếp organic decline; cross-ref VoC "AI thay thế" như đã làm ở JP/TW.
- **Owner:** ua-aso-specialist

## Chờ Product verify (không chặn copy)
- 4 cặp ngôn ngữ CN/KR/FR/FIL–JA trong Long Desc Android có thật app dịch không → cặp nào không thì xoá dòng.
- Mazii có tính năng pitch accent không (nếu có → thêm keyword).
- ~~URL "terms-of-user.html"~~ → ✅ Leader MKT xác nhận ĐÚNG (10/07), không phải lỗi gõ.

## Lưu ý dữ liệu (để không lặp lỗi) — chi tiết [`../../data-notes/`]
> Type: Observation | Confidence: ✅ | Source: vòng verify report 10/07/2026

- **Google Play App Title = 30 ký tự** (không phải 50) — bản đầu report ghi nhầm 50, đề xuất title 42 ký tự vượt giới hạn.
- **"1 triệu" = số USER cộng đồng, KHÔNG phải số mục từ điển.** Kho từ thật ~170K JA→EN, 140K EN→JA, 12K kanji, 500 grammar. CẤM viết "1M+ Words".
- **JLPT tệp US chỉ có kỳ tháng 12** (không có kỳ tháng 7). Seasonal copy cho US phải neo December.
- **Offline = tính năng gói Premium** (không ngụ ý free). AI chấm phát âm/sửa ngữ pháp = gói AI (tier cao nhất).
