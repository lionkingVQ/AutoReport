# Color & Composition Frameworks — Lượng hóa thẩm mỹ

> Reference cho **art-director** khi chấm thẩm mỹ creative. Đây là KIẾN THỨC CHUYÊN MÔN ĐÃ CÔNG KHAI (color science) + cách biến mỗi framework thành SỐ ĐO từ pixel (engine `scripts/analyze_image_palette.py`) + NGƯỠNG calibrate theo creative thật của brand. Mục tiêu: chấm bằng bằng chứng, KHÔNG theo cảm tính cá nhân (cảm giác 1 người ≠ cảm nhận tập thể).

---

## 0. Nguyên tắc nền tảng (đọc trước)

1. **ĐƠN VỊ ĐÁNH GIÁ = OUTPUT HOÀN CHỈNH** (đã ghép chữ + mascot + hero), KHÔNG phải nền trần. Nền trần vốn đơn sắc + chừa giữa cho overlay → sơ đồ màu chỉ hiện ra SAU khi ghép. Chấm nền trần như creative hoàn chỉnh = **sai đơn vị**. → Engine chạy `--context creative` cho ảnh cuối, `--context plate` cho nền trần (bộ cờ rút gọn).
2. **Calibrate theo creative THẬT của brand**, không theo lý tưởng trừu tượng và không theo cảm giác 1 người. Ngưỡng dưới = đo từ 6 creative chuẩn 2026.
3. **Số liệu lượng hóa cái ĐO ĐƯỢC** (màu, tương phản, tỉ lệ). Cái KHÔNG đo được bằng pixel (hierarchy, chiều sâu 3D, độ "đáng tiền", chất lượng mascot) → vision của art-director phán, nhưng vẫn nêu lý do thị giác cụ thể, không "đẹp/xấu" chung chung.

---

## 1. Color Harmony Schemes (sơ đồ phối màu trên bánh xe màu)

Quan hệ giữa các hue chủ đạo, phân loại theo **góc hue**:

| Sơ đồ | Góc giữa các hue | Cảm giác |
|------|------------------|----------|
| Monochromatic | ~0° (1 hue, đổi sắc độ) | tĩnh, sạch — **OK cho NỀN trần**, hơi phẳng cho creative hoàn chỉnh |
| Analogous | trong ~30–40° | êm, hài hoà, ấm/lạnh đồng nhất |
| Complementary | ~180° | tương phản mạnh, năng lượng cao (cần kiểm soát diện tích) |
| Split-complementary | 1 màu + 2 màu cạnh bù (~150°/210°) | tương phản mà bớt gắt — **phổ biến nhất ở creative Mazii** |
| Triadic | ~120° | sống động, cân bằng |
| Tetradic | 2 cặp bù | giàu màu, khó cân |

→ Engine: `harmony_scheme`. Creative hoàn chỉnh Mazii thường **split_complementary / analogous / "clash" có chủ đích**. Monochromatic + `dominant_pct>85` ở **context=creative** = cờ `missing_color_scheme` (thiếu sơ đồ màu). Ở **context=plate** → KHÔNG phạt (bình thường).

## 2. Itten — 7 Tương phản màu

Hue, Light-Dark, Saturation, **Complementary**, **Simultaneous**, **Extension**, Temperature. 3 cái quan trọng cho gác:

- **Complementary contrast** = cặp màu bù (vàng–tím, đỏ–lục, xanh–cam). Đây là **CÔNG CỤ, không phải lỗi.** Brand Mazii dùng đúng kỹ thuật này: **CTA/accent vàng kim trên nền xanh** (đo được ở creative thật: accent vàng ~5% diện tích, hue cách ~179°). → accent bù màu **diện tích nhỏ, có kiểm soát = TỐT**. Chỉ thành lỗi khi vi phạm Extension (xem dưới).
- **Simultaneous contrast** = biên giữa 2 màu "rung" mắt. Xảy ra khi **hai mảng bão hoà cao, hue gần-bù, diện tích lớn ngang nhau**. → Engine: `accent_clashes` (đo hue distance + saturation + area). Lưu ý đã verify: accent **nhỏ + bão hoà vừa** (vd sét hồng 0.5% S=0.58 ở sale_blue) **KHÔNG** gây rung đo được → đừng phạt oan.
- **Contrast of Extension (Goethe)** = cân bằng theo DIỆN TÍCH theo "sức nặng thị giác". Đây là kỷ luật accent có công thức (mục 3).

## 3. Goethe / Itten — Contrast of Extension (kỷ luật accent ĐỊNH LƯỢNG)

"Light values" (sức nặng thị giác) của hue thuần: **Vàng 9 · Cam 8 · Đỏ 6 · Lục 6 · Xanh 4 · Tím 3**. Màu càng "nặng" phải chiếm càng ÍT diện tích để cân. Tỉ lệ diện tích **hài hoà** giữa cặp bù = nghịch đảo light value:

| Cặp bù | Tỉ lệ diện tích hài hoà |
|--------|------------------------|
| Vàng : Tím | 1 : 3 (vàng chỉ ~25%) |
| Cam : Xanh | 1 : 2 |
| Đỏ : Lục | 1 : 1 |

→ Hệ quả thực dụng: **màu light-value cao (vàng/cam/đỏ-magenta) làm ACCENT diện tích nhỏ**, không làm field lớn. Engine: `contrast_of_extension` / `extension_violation` khi màu "nặng" chiếm diện tích vượt mức hài hoà. (Đây là lý do "magenta đừng làm cả nền".)

## 4. Tỉ lệ diện tích — 60-30-10 / brand 6:3:1

Quy ước design: nền ~60% : phụ ~30% : accent ~10%. Brand guideline Mazii ghi **6:3:1**. → Engine: `proportion` (dominant/secondary/accent %). Cờ `accent_too_large` nếu accent vượt ~15%; `no_clear_dominant` nếu dominant <45% (loãng).

## 5. WCAG — Tương phản & độ đọc

Contrast ratio (theo luminance): **≥4.5:1** chữ thường, **≥3:1** chữ lớn (≥18pt / 14pt đậm) & UI/đồ hoạ. → Engine: `wcag_contrast`. Áp cho chữ/hero vs nền ở creative hoàn chỉnh (quan trọng nhất khi có chữ).

## 6. CIEDE2000 ΔE — Trung thành với hex brand

ΔE đo khác biệt màu cảm nhận: **≤1** không thấy khác (JND) · **1–2** chỉ thấy khi soi kỹ · **2–3** lệch nhẹ · **3–5** lệch rõ · **>5** sai màu. → Engine: `palette_fidelity` (ΔE màu render vs hex brand gần nhất). Cờ `off_palette` CHỈ khi vùng đủ lớn (≥10% diện tích) lệch ΔE>5 với MỌI màu brand (đã thêm dung sai gradient để không phạt shade trung gian).

## 7. Độ bão hoà & độ phẳng tông

- `garish_index` = % diện tích saturation cao (S>0.6). "Chói".
- `lightness_range` = biên độ sáng-tối giữa các cluster. Thấp = phẳng, thiếu chiều sâu.

---

## 8. NGƯỠNG CALIBRATE (đo 26/06/2026 từ 6 creative thật + verify)

> Đây là baseline THỰC của brand — KHÔNG bịa. Dùng làm chuẩn pass/flag.

| Metric | Dải "khoẻ mạnh" (creative thật) | Cờ |
|--------|-------------------------------|-----|
| `garish_index` | 45 – 87% | **>90** = tường bão hoà (vd sale_blue 97.8) |
| `mean_s` | 51 – 81% | tham chiếu (không phạt đơn lẻ — brand vốn bão hoà cao) |
| `lightness_range` | ~38 – 60 (creative) | thấp bất thường (vd plate <~25) = phẳng tông |
| `dominant_pct` | 47 – 81% (creative) | >85 + monochromatic ở **creative** = thiếu sơ đồ màu (KHÔNG áp cho plate) |
| `harmony_scheme` (creative) | split-complementary / analogous / clash-có-chủ-đích | monochromatic ở creative = nghèo |
| `off_palette` | 0 ở mọi creative thật | ≥10% area ΔE>5 = lệch palette thật |
| accent bù màu | ~5% diện tích, S~0.8 (CTA vàng/xanh) = **TỐT** | chỉ phạt khi `extension_violation` (accent quá khổ) |

**Bài học calibrate (đã verify):**
1. Brand VỐN bão hoà cao → đừng phạt "chói" trừ khi >90.
2. Accent bù màu (vàng trên xanh) là **kỹ thuật brand**, bật `accent_field_clash` cũng KHÔNG = lỗi → coi là trung tính, chỉ đọc kèm Extension.
3. Nền trần đơn sắc là BÌNH THƯỜNG (context=plate) → lỗi thật của nền = garish>90 hoặc lightness phẳng, KHÔNG phải "thiếu sơ đồ màu".

---

## 9. Cách dùng (art-director đọc số → kết luận)

1. Chạy: `python scripts/analyze_image_palette.py --image <ảnh> --brand-json <brand.json> --context {creative|plate}`.
2. Đọc JSON → map mỗi metric về framework mục 1–7, đối chiếu ngưỡng mục 8.
3. Verdict = tổng hợp **số (màu/tương phản/tỉ lệ)** + **vision (hierarchy/finish/3D/mascot)**. Mỗi 🟡/🔴 kèm fix CỤ THỂ (hex / % diện tích / saturation / vị trí).
4. KHÔNG kết luận "đẹp/xấu" cảm tính — luôn dẫn số hoặc lý do thị giác.

---

## Nguồn (color science công khai)

- Johannes Itten, *The Elements of Color* — 7 contrasts, extension. [worqx.com/color/itten](https://www.worqx.com/color/itten.htm) · [watercoloracademy](https://watercoloracademy.com/watercolor-academy-news/color-theory-contrasts-of-colors)
- Goethe light values & harmonious proportions — [nickfancher](https://www.nickfancher.com/blog/2019/3/8/) · [Gutenberg: Goethe's Theory of Colours](https://www.gutenberg.org/files/50572/50572-h/50572-h.htm)
- CIEDE2000 ΔE thresholds — [colorfyi.com/blog/what-is-delta-e](https://colorfyi.com/blog/what-is-delta-e/) · [skychemi](https://skychemi.com/color-difference-formula-delta-e/)
- WCAG 2 contrast — W3C WCAG 2.1 (1.4.3 / 1.4.11).
</content>
