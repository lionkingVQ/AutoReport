# Data Notes — Audit Data Quality

> **Cập nhật:** 04/2026 | **Nguồn:** Phát hiện bởi The Evil review, xác nhận bằng raw CSV, phiên 04/2026
> Ghi chép các lỗi data quality đã phát hiện. Đọc trước khi phân tích bất kỳ data nào để tránh lặp lại lỗi.

---

## Lỗi nghiêm trọng: Rate bị sai 1000x (phát hiện 04/2026)

### Mô tả
- Khi tính comment rate / share rate từ raw data, agent trước đó chia cho reach ĐÃ CHIA 1000 (reach hiển thị dạng "12.2K" = 12,200) thay vì chia cho giá trị thực
- Dẫn đến rate bị phóng đại ~1000 lần
- **Ví dụ sai:** JLPT comment rate = 4.56%, share rate = 19.1%
- **Giá trị thực:** JLPT comment rate = 0.025%, share rate = 0.104%

### Tác động
- JLPT comment rate thực sự THẤP HƠN page average (0.63x, không phải 157x cao hơn)
- JLPT share rate vẫn cao hơn page average (2.27x) nhưng ở mức 0.104%, không phải 19.1%
- Toàn bộ chiến lược JLPT phải viết lại dựa trên data đúng

### Bài học
- Luôn verify rate bằng cách tính thủ công từ raw numbers: rate = (metric / reach) * 100
- Kiểm tra reach column: nếu giá trị < 100 cho một page có hàng nghìn followers → khả năng cao đã bị chia 1000
- **Nguồn:** Phát hiện bởi The Evil review, xác nhận bằng raw CSV, phiên 04/2026

## Footer pattern gây nhầm phân loại (ID IG)

### Mô tả
- 352/380 bài ID IG có footer "Mazii: Pengetahuan Tanpa Batas untuk Pecinta Bahasa Jepang"
- Footer chứa từ "Jepang" (Japanese) → keyword classifier nhầm thành JLPT content
- Kết quả sai: 52.9% Useful (JLPT) | Kết quả đúng: 21.1% Useful

### Giải pháp
- Strip footer trước khi classify: regex match `_{5,}` hoặc `Mazii:\s*Pengetahuan`
- Áp dụng cho mọi file ID trong tương lai
- **Nguồn:** Phân tích reclassification, phiên 04/2026

## EN FB: 30% bài không có caption

### Mô tả
- 53/178 bài EN FB có content NULL — đây là image-only posts (quiz kanji)
- Facebook export không capture text trong hình ảnh
- Web scan xác nhận: đa số là quiz format (hiển thị kanji + đáp án)

### Giải pháp
- Classify dựa trên page pattern (63.5% là quiz) → gắn Engage > quiz > image quiz, Confidence = Medium
- Nếu cần chính xác hơn: cần OCR hoặc manual review
- **Nguồn:** Web scan + pattern analysis, phiên 04/2026

## Duplicate captions trên Instagram

### EN IG: 92/275 bài (33.5%) có boilerplate caption — CRITICAL misclassification risk
- **"Learn Vocabs with Mazii"**: 57 bài, **"Learn Japanese with Mazii"**: 35 bài
- **Visual-first re-audit phát hiện:** 89/92 bài boilerplate KHÔNG phải Product
  - Chỉ 3/92 bài thực sự show Mazii app interface (idx=155, 156, 228)
  - 52 bài visual = Japan culture facts (gaijin seat, signboards, onsen, etc.)
  - 24 bài visual = anime troll / viral TV clips / memes
  - 13 bài visual = vocab infographics with Mazii branding
- **Impact trước khi fix:** Product inflated from 6.5% (thực) lên 32% (sai)
- **Giải pháp:** Visual-first audit với thumbnail inspection. KHÔNG bao giờ classify boilerplate caption as Product without visual verification.
- **Pattern chung:** EN IG dùng boilerplate CTA trên tất cả content — caption = marketing CTA, KHÔNG phải content descriptor

### TW IG: 7/424 bài duplicate — mức chấp nhận được
### EN FB: 10/178 bài duplicate — mức chấp nhận được

**Nguồn:** Visual-first audit (140 thumbnails inspected), phiên 04/2026
