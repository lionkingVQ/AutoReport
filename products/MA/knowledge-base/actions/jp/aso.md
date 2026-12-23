# Actions — JP / ASO

> **Cập nhật:** 04/08/2026 | **Nguồn:** đề xuất execution đã chốt 05/04/2026 → thư ký bẻ nhỏ thành actions.
> **Report gốc:** [`jp_aso_all_20260405_audit_2025-Q3-Q4.md`](../../../Reports/ASO/jp/2025/jp_aso_all_20260405_audit_2025-Q3-Q4.md)
> **Lưu ý:** hệ thống proposal đã bỏ (04/08/2026) — 3 file đề xuất gốc `aso-{strategic,execution}-jp-20260405.md` đã triển khai xong, nội dung tra trong lịch sử git nếu cần.

---

## Execution Actions (approved 05/04/2026 bởi MKT Leader)

### #1 — Play Store Title JP: +翻訳 +オフライン対応 | P0 | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 09/04/2026 | **Deadline:** Tuần 1 (12/04/2026)
- **Hiện tại:** `Mazii（マジー）日本語辞書・漢字検索｜多機能辞書アプリ` (29/50 chars, 58%)
- **Đề xuất:** `Mazii（マジー）日本語辞書・漢字検索・翻訳｜オフライン対応辞書アプリ` (35/50 chars, 70%)
- **Lý do:** Thêm "翻訳" (evergreen high-volume keyword) + "オフライン対応" (decision factor cho expats). JLPT KHÔNG đặt trong Title — core identity là từ điển, JLPT để CPP riêng.
- **Variant B (A/B test):** `Mazii（マジー）日本語辞書・漢字検索・手書き＆音声｜翻訳対応`
- **Phụ thuộc:** Native JP review → submit qua Google Play Console.

### #2 — Play Store Short Desc JP: lead 100万語 + 4 input methods | P0 | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 09/04/2026 | **Deadline:** Tuần 1 (12/04/2026)
- **Hiện tại:** `漢字検索・OCR・音声・手書き対応｜外国人向け日本語辞書アプリ（無料）` (35/80 chars, 44%)
- **Đề xuất:** `100万語収録の日本語辞書｜カメラ・音声・手書きで漢字を瞬時に検索｜文法・単語帳・オフライン対応` (51/80 chars, 64%)
- **Lý do:** Lead "100万語収録" (social proof dictionary scale) → 3 input methods differentiator → grammar/vocab/offline. Bỏ "外国人向け" (JP store implicit) và "（無料）" (Play Store đã hiện Free).
- **Variant B:** `カメラで撮るだけ。漢字を瞬時に検索｜音声・手書き・OCR対応｜100万語の無料日本語辞書`
- **Phụ thuộc:** Native JP review.

### #3 — Play Store Long Desc JP: PASTOR+FAB, dictionary 60% | P0 | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 09/04/2026 | **Deadline:** Tuần 1-2 (19/04/2026)
- **Hiện tại:** 728/4,000 chars (18%)
- **Đề xuất:** ~2,700 chars (68%)
- **Cấu trúc:** PAS Hook (3 painpoints dictionary users) → 📖 辞書 100万語 (15%) → 🔍 4 input methods (22%) → 📚 文法検索 (13%) → 📶 オフライン (7%) → 🔄 SRS (11%) → 📝 JLPT 500回 (7%, cuối list) → Target users + CTA (13%)
- **Nguyên tắc cân đối:** Dictionary + Input methods = 60% | Learning = 25% | JLPT = 7%
- **Copy đầy đủ:** Section 4.3 của đề xuất execution 05/04/2026 (file đã bỏ cùng hệ thống proposal — tra lịch sử git)
- **Phụ thuộc:** Native JP review. Keyword density cần verify bằng native reader (JP tokenization khác English).

### #4 — iOS Description JP: +1,400 chars social proof + testimonials | P1 | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 09/04/2026 | **Deadline:** Tuần 2-3 (26/04/2026)
- **Hiện tại:** 1,162/4,000 chars (29%)
- **Đề xuất:** ~2,600 chars (65%). Giữ nguyên desc hiện tại + bổ sung:
  - なぜMaziiが選ばれるのか (550万人+, 47カ国, 100万語+)
  - ユーザーの声 (3 testimonials: expat camera, JLPT pass, all-in-one)
  - Mazii Premium section (set expectation pricing)
  - CTA mới
- **[HYPOTHESIS]:** Testimonials cần verify — nếu không có real quotes → đổi sang "こんな場面で活躍" (use case scenarios)
- **Copy đầy đủ:** Xem Section 4.4 trong ASO Proposal report.
- **Phụ thuộc:** Native JP review. Verify testimonials.

### #5 — iOS Rating Improvement: 4.31→4.5+ | P1 | ✅ Done
- **Bắt đầu:** 05/04/2026 | **Done:** 09/04/2026
- **Hiện tại:**
  - iOS JP rating: **4.31★** (7,871 ratings) vs Android **4.69★** (92,443 ratings) — chênh 0.38
  - Top negative reviews: ads 44%, translation errors 33%, content accuracy 11%
  - Reply rate: ~90% (27/30), không rõ reply speed
  - Chưa implement rating prompt (SKStoreReviewController)
- **Thay đổi:**
  1. **Rating prompt** (SKStoreReviewController) — trigger SAU: tra từ lần 10, hoàn thành JLPT quiz, flashcard streak 7 ngày, lưu từ thứ 50. KHÔNG trigger sau ads/error/crash. Max 3 lần/năm, chỉ user ≥3 ngày
  2. **Reply 100% reviews 1-2★ trong 24h** bằng tiếng Nhật
  3. **Fix translation errors** (33% negative) + content accuracy (11%)
- **Kỳ vọng:** 4.31→4.5 trong 3-6 tháng. Rating Health 5→6-7.
- **Phụ thuộc:** Dev (rating prompt 1 tuần), Content team (reply reviews ongoing), Dev (fix bugs).

### #6 — In-App Event: JLPTチャレンジ T7/2026 | P2 | ❌ Bỏ lỡ cửa sổ (cập nhật 11/07/2026)
- **Bắt đầu:** — | **Done:** — | **Deadline:** Trước 06/06/2026
- **Cập nhật 11/07/2026:** Kỳ thi JLPT 05/07/2026 đã diễn ra (6 ngày trước). Không tìm thấy report nào xác nhận event đã được tạo trên App Store Connect hoặc đã launch (scan `Reports/` không có bằng chứng). Cửa sổ hành động của action này đã đóng — không còn ý nghĩa triển khai cho kỳ thi đã qua. Trọng tâm chuyển sang mốc kế tiếp trong Calendar bên dưới (T8 夏休み).
- **Lý do hold (gốc):** Apple In-App Events chỉ cho phép tối đa 30 ngày. Triển khai gần event JLPT T7/2026 hơn (kỳ thi 05/07/2026) → submit khoảng đầu T6/2026.
- **Hiện tại:** Mazii chưa từng dùng In-App Events. Đối thủ Migii cũng chưa → cơ hội đi trước.
- **Thay đổi — Event content:**
  - **Name:** JLPTチャレンジ：7月の試験に向けて今すぐ対策！
  - **Short desc:** N5〜N1の模擬試験に挑戦。500回分の問題であなたの実力をチェック
  - **Long desc:** 2026年7月のJLPT試験まであと3ヶ月。Maziiの模擬試験で毎日練習して、合格を目指しましょう。
  - **Badge:** Challenge | **期間:** 01/05 → 05/07/2026
  - **Media:** Screenshot JLPT mock test + Maziiko mascot + "7月JLPT対策" text
- **Calendar tiếp theo:** T8 夏休み → T9-T11 JLPT T12 → T1 新年
- **Kỳ vọng:** Tăng Impressions từ Event cards + keyword coverage ("JLPT 7月", "模擬試験").
- **Phụ thuộc:** Tạo trong App Store Connect. Apple review 2-5 ngày. Chuẩn bị media.

---

## Rejected Execution (lưu tham khảo)

- ~~Video Script 30s cho cả 2 store~~ — "Chưa có resource/budget"

## Pending

- What's New cả 2 store JP — chưa quyết định (Strategic proposal chưa approved)
