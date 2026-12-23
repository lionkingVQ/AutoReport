# Composition & Layout Frameworks — Lượng hóa bố cục

> Reference dùng CHUNG cho **art-director** (chấm R7 — hierarchy/composition/finish) và **designer** (DỰNG layout giàu, không phẳng/khuôn). Khoa học bố cục công khai + cách ĐO được + calibrate theo creative thật của brand. Cùng triết lý `color-frameworks.md`: không "đẹp/xấu" cảm tính.

---

## 0. Nguyên tắc

1. **Đơn vị = output hoàn chỉnh** (đã ghép chữ+mascot+hero).
2. **Đo được → số; còn lại → vision có lý lẽ.** Đo được: vùng trống trung tâm, cân bằng theo quadrant, safe-zone, kích thước focal lớn nhất, số "tầng". Vision: chiều sâu thật, breakout, dynamic, độ "đáng tiền".
3. **Calibrate theo creative THẬT** (§9). Mẫu sale Mazii giàu vì có **depth/layering + breakout + focal động** — đây là thứ HTML phẳng thiếu.

---

## 1. Focal Hierarchy (thứ bậc điểm nhìn) — quan trọng nhất

Mắt phải biết nhìn ĐÂU TRƯỚC. Một **focal trội duy nhất**, các phần tử khác phục vụ nó. Tạo focal bằng: **kích thước** (lớn áp đảo), **tương phản** (màu/sáng), **cô lập** (khoảng trống quanh), **vị trí** (điểm mạnh), **hướng dẫn** (mascot/mũi tên chỉ vào).
- Sale → focal = **con số ưu đãi** ("60%"). Event → hero/quà. Mọi thứ khác nhỏ hơn rõ rệt.
- Đo: tỉ lệ kích thước phần tử lớn nhất vs phần tử lớn thứ 2 (focal nên trội ≥1.5–2×); có đúng 1 cụm hút mắt không.

## 2. Grid · Rule of Thirds · Golden Ratio

Chia khung 3×3; đặt focal/CTA gần **đường & giao điểm 1/3** thay vì dồn chính giữa cứng nhắc (trừ khi cố ý đối xứng). Golden ratio (1.618) cho tỉ lệ band/khối dễ chịu. CTA thường ở **1/3 dưới**; hook/badge ở **1/3 trên**.

## 3. Visual Balance (cân bằng thị giác)

Phân bố "sức nặng thị giác" (kích thước × độ đậm/bão hoà × độ đặc) đều quanh trục. **Đối xứng** = trang trọng/tĩnh; **bất đối xứng cân** (asymmetric balance) = sống động mà vẫn vững (vd focal lệch trái cân bởi mascot nhỏ + sparkle phải). Tránh dồn nặng 1 góc → lệch.
- Đo: chia 4 quadrant, so "mật độ mực" (ink density) — chênh lệch lớn = mất cân.

## 4. DEPTH & LAYERING (đòn bẩy "giàu" — thứ phẳng thiếu nhất)

Đây là khác biệt lớn nhất giữa creative thật (giàu) và HTML phẳng. Tạo chiều sâu bằng:
- **3 tầng:** background (nền+sunburst+halftone) · midground (hero 3D: số, hộp quà, maneki) · foreground (mascot, confetti tràn lên trên).
- **Overlap có chủ đích:** phần tử che nhau nhẹ → cảm giác lớp lang (vd mascot đứng TRƯỚC khung/số).
- **Scale variation:** vật gần to, vật xa nhỏ.
- **Shadow + gloss:** đổ bóng mềm nhất quán 1 hướng + highlight bóng → vật "nổi khối", không bẹt.
- **Breakout:** phần tử tràn khỏi khung/đè mép card → phá phẳng, tạo động (vd maneki tràn khỏi hexagon, mascot thò khỏi mép dưới).
> HTML/CSS làm được PHẦN NÀO depth (overlap, shadow, scale, breakout, gradient) nhưng KHÔNG ra hero 3D bóng thật → đó là lúc cần lớp AI gen (prompt-gen bridge) hoặc asset 3D dán.

## 5. Gestalt (cách mắt nhóm phần tử)

- **Figure–ground:** focal tách rõ khỏi nền (đủ tương phản — nối với WCAG ở color-frameworks).
- **Proximity:** nhóm liên quan đặt gần (headline+sub+CTA thành 1 cụm).
- **Closure / Continuity:** mắt nối hình & đường dẫn → dẫn nhìn mượt.
- **Common region:** dùng pill/card gom thông tin (vd ribbon urgency, CTA pill).

## 6. Dynamic Tension (động vs tĩnh)

Đường chéo, góc nghiêng nhẹ của số/badge, hướng nhìn/cử chỉ mascot chỉ vào focal → năng lượng (hợp sale/urgency). Mọi thứ thẳng hàng cứng = tĩnh (hợp trust/premium). Sale Mazii thật thường **số nghiêng + tia chéo**.

## 7. Negative Space & Safe Zone

- **Khoảng thở:** đừng nhồi kín; vùng trống quanh focal làm nó nổi. Cũng đừng trống vô hồn.
- **Safe-zone ≥5% mỗi mép** (crop/bo góc nền tảng). Chữ + focal không chạm mép.
- Decor dồn ra **rìa**, chừa trung tâm cho focal.

## 8. Format-aware

1:1 social (cân đối, focal giữa-trên) · 9:16 story (xếp tầng dọc, focal 1/3 trên) · 4:1 banner (hero trái/giữa, CTA phải) · vuông in-app. Bố cục đổi theo khung, KHÔNG bê nguyên.

## 9. Calibrate theo creative THẬT (checklist "giàu")

Mẫu sale Mazii thật (creative-refs) đạt "giàu" nhờ: **depth 3 tầng** (nền tia → maneki/số 3D → mascot/confetti foreground), **breakout** (maneki tràn hexagon, nhân vật xuyên cửa), **focal số % to nghiêng** viền 2–3 lớp, **CTA pill 1/3 dưới**, **bất đối xứng cân**, **bóng+gloss nhất quán**. → Khi dựng/chấm, đối chiếu checklist này; HTML phẳng thiếu depth/gloss = điểm trừ "finish".

## 10. Lượng hóa được (engine có thể bổ sung — hiện một phần vision)

| Metric | Ý nghĩa | Ngưỡng/đọc |
|--------|---------|-----------|
| `center_occupancy` | vùng trung tâm có focal/đủ trống đúng vai | sale: trung tâm nên có focal; nền plate: trung tâm trống |
| `quadrant_balance` | chênh mật độ 4 góc | chênh quá lớn = lệch |
| `largest_focal_ratio` | focal trội vs phần tử kế | ≥1.5–2× = có hierarchy |
| `edge_safe` | chữ/focal cách mép ≥5% | vi phạm = tràn mép |
| `layer_proxy` | số tầng/đa dạng độ sâu (đếm cụm + shadow) | thấp = phẳng |
> Các metric depth/breakout/finish thật vẫn cần **vision** (engine khó đo gloss/3D). Bổ sung metric trên vào `analyze_image_palette.py` là việc Codex (tùy chọn, sau).

## 11. Cách dùng

- **designer (DỰNG):** trước [7] Composite, đối chiếu §1–§9 → dựng có focal rõ + depth/layering + breakout + bất đối xứng cân + safe-zone. HTML thiếu hero 3D → dùng prompt-gen bridge / asset 3D.
- **art-director (CHẤM R7):** đọc số đo được (§10) + vision (depth/breakout/dynamic/finish) → đối chiếu checklist §9. Mỗi 🟡/🔴 kèm fix bố cục cụ thể (dời focal về 1/3, thêm tầng, breakout mascot, tăng khoảng thở...).

---

## Nguồn (composition science công khai)

- Gestalt principles (figure-ground, proximity, closure, continuity, common region) — Gestalt psychology, ứng dụng design.
- Rule of thirds & golden ratio — nguyên lý nhiếp ảnh/đồ hoạ kinh điển.
- Rudolf Arnheim, *Art and Visual Perception* — visual weight & balance.
- Visual hierarchy & layering — nguyên lý graphic design (foreground/midground/background, breakout).
</content>
