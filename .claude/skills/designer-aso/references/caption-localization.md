# Caption Localization — Đa ngôn ngữ cho Screenshot ASO

> Reference cho **designer-aso**: viết lại (không dịch) caption theo thị trường, xử lý giãn chữ, ngắt dòng, chọn font per locale. PHƯƠNG PHÁP — danh sách market/locale + voice cụ thể đọc từ `brand.json` + `knowledge-base/brand/`.

---

## Nguyên tắc

- **Caption = VIẾT LẠI theo thị trường, KHÔNG dịch máy.** Tone + cultural reference đổi theo market (đọc voice per market từ brand pack). Cùng layout, đổi lớp chữ.
- **Ảnh UI app lý tưởng đúng ngôn ngữ market** (UI tiếng Nhật cho JP, không phải UI Anh + caption Nhật). Thiếu → flag (intake-ui-assets.md).
- Mỗi caption: 1 ý chính, ≤ 5–7 từ, benefit-focused (không feature label). Action verb. Power word khi hợp.

---

## Locale → font + đặc tính (giá trị chốt đọc từ brand.json)

| Market | locale code | Font headline | Giãn chữ vs EN | Lưu ý ngắt dòng |
|--------|-------------|---------------|----------------|-----------------|
| US/Global | `en` | font chủ đạo brand | baseline | từ dài → ưu tiên 2 dòng |
| VN | `vi` | font chủ đạo brand (phủ đủ dấu) | **+15–30%** dài hơn | dấu phụ làm dòng cao hơn → giảm số dòng |
| JP | `ja` | **font phủ glyph Nhật** (brand.json `headline_cjk`) | ngắn ký tự nhưng đặc | KHÔNG có dấu cách giữa từ → **ngắt dòng thủ công** trong manifest (`\n` hợp lý) |
| TW | `zh-TW` | **font phủ glyph Nhật/Hán** | đặc, ít glyph | ngắt theo cụm nghĩa |
| ID | `id` | font chủ đạo brand | +10% | từ ghép dài → kiểm tràn |

- `caption-localization` KHÔNG hardcode market list — đọc `brand.json.markets` + `brand.json.locales`. Bảng trên là khung tham chiếu; market mới → thêm locale + font mapping vào brand pack.

## Xử lý giãn chữ (chống tràn band) — GATE SỐ TỪ, không auto-scale

1. Font size headline/subcaption **CỐ ĐỊNH** (từ brand.json `screenshot_layout.headline_size_ratio`/`sub_size_ratio`, đồng nhất mọi frame/locale) — KHÔNG hạ cỡ theo độ dài chữ nữa. *(Luật BASIC; CREATIVE cho `font_scale` per-frame — nhưng guard chống tràn/tofu bên dưới vẫn giữ CẢ 2 mode.)*
2. Vì mỗi locale giãn chữ khác nhau (bảng trên: vi +15-30%, id +10%...) ở CÙNG 1 cỡ chữ cố định, `frame_compose.py` ước lượng độ tràn và trả **cờ `word_count_exceeded`** nếu vượt ngưỡng từ cho locale đó → route `copywriter` rút ngắn/viết lại NGẮN HƠN cho locale dài chữ (KHÔNG tự cắt chữ giữa từ, KHÔNG tự co cỡ chữ để né).
3. CJK ngắt dòng: nhập sẵn điểm ngắt trong manifest `headline` (vì không có dấu cách) — ví dụ tách theo mệnh đề; lưu ý CJK vốn ít ký tự hơn nên ngưỡng số từ có thể khác locale Latin, kiểm bằng cách đếm ký tự thực tế thay vì số từ khi ngôn ngữ không có dấu cách.
4. **Ngôn ngữ CÓ dấu cách (vi, id, en…): tiêu đề dài ngắt dòng THỦ CÔNG theo CỤM NGHĨA, KHÔNG để auto-wrap.** Khi tiêu đề đã phải ≥ 2 dòng, đặt `\n` trong `headline` của manifest đúng ranh giới cụm — renderer tự cuộn sẽ cắt lẻ một từ khỏi cụm của nó, đọc cụt và thiếu chuyên nghiệp. Sai: `theo ngành / nghề` · `tài liệu / Nhật` · `từ / vựng N5–N1`. Đúng: `Chắc nền tảng\ntừ vựng N5–N1` · `Từ vựng\ntheo ngành nghề` · `Học cùng\ncộng đồng`. Frame đã tách sẵn dòng dẫn (`headline_pre`) khỏi cụm nhấn (`headline`) thì đã ngắt theo cụm, thường không cần chèn; `headline` gộp một chuỗi thì phải chèn. Áp cho CẢ iOS lẫn Android; render xong nhìn bằng mắt mọi frame có tiêu đề dài. Mục này chỉ quyết ĐIỂM NGẮT, không nới giới hạn số từ/số dòng của guideline sản phẩm (`aso-screenshot-guideline.md` §3 — vượt thì vẫn rút chữ qua `copywriter`). Ngôn ngữ không có dấu cách: mục 3 + bảng trên; bộ đồ hoạ showcase ngắt bằng `<br>` cùng nguyên tắc (`creative-showcase-playbook.md` §8). *Nguồn: Leader MKT (LuongTD) bác một bộ Basic + Navy ngày 23/07/2026 vì tiêu đề dài bị auto-wrap cắt cụm vô nghĩa — theo ghi chú phiên, chưa có bản ghi trong repo.*

## Auto-contrast (màu chữ theo nền — không cần khai báo tay)

- Khi frame có `bg_ai` và KHÔNG khai báo `text_theme` tường minh → `frame_compose.py` tự đo luminance vùng top band của ảnh nền, so ngưỡng `screenshot_layout.contrast_luminance_threshold` (mặc định 160) → tự chọn chữ trắng (nền tối) hoặc chữ `colors.primary` (nền sáng). Xem `aso-screenshot-guideline.md` §4.
- Muốn ép 1 màu cụ thể (bỏ qua auto) → khai báo `text_theme: "light"|"dark"` tường minh trong frame.

## Localize hàng loạt cho bộ đồ hoạ (CREATIVE SHOWCASE)

Bộ đồ hoạ KHÔNG dựng lại cảnh theo ngôn ngữ: dựng **lớp nền không chữ** một lần, rồi dán chữ từng ngôn ngữ (`copy_deck_i18n.json` → `i18n_compose.py`). Chi tiết: `creative-showcase-playbook.md` §3 + §8. Luật cho phần chữ:
- **Tự co cỡ chữ tới 74%**; dưới mức đó thì viết lại câu (ngôn ngữ dài như Đức/Pháp), đừng co thêm. Tiêu đề mỗi dòng ≲ 14 ký tự, phụ đề ≲ 38 ký tự.
- **Chữ do AI viết cho bản ngữ = chưa native review** → ghi vào danh sách xác nhận trước khi submit App Store. Chữ UI nằm sẵn trong ảnh (tên tính năng, tab) giữ ngôn ngữ app khi app chưa có bản dịch — nói rõ với Leader.
- **Ngôn ngữ không làm riêng** (Leader quyết) → `store_map` trỏ về bộ có sẵn (vd `vi → en-US`), không dịch bừa; biến thể vùng (en-GB/AU/CA) dùng chung bộ chữ Anh.
- Cổng máy đo **trên mọi ngôn ngữ**: chữ vừa khung + tương phản chữ/nền (`showcase_lint.py` R-TEXT-FIT / R-TEXT-CONTRAST) — trang trí nằm trong lớp nền không biết chữ dài bao nhiêu nên va chạm chỉ lộ ra ở ngôn ngữ dài.

## Checklist localization (mỗi locale)
```
[ ] Caption viết lại theo voice market (không dịch máy)
[ ] Font đúng locale (CJK → font phủ glyph Nhật) — render thử không có chữ vuông tofu
[ ] Headline ≤4 từ / Subcaption ≤6 từ, LUÔN 1 dòng, không tràn band (xem aso-screenshot-guideline.md §3)
[ ] Ảnh UI app đúng ngôn ngữ (lý tưởng) hoặc flag
[ ] Brand-safety theo market (brand-safety.md — nhóm cấm có thể khác market)
```
