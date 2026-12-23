---
name: designer
description: |
  Bộ não điều phối tạo CREATIVE QUẢNG BÁ (social post, in-app event, banner, popup/dialog) — KHÔNG phải dashboard data. Theo triết lý 3 lớp: AI gen ảnh lo NỀN/nghệ thuật → HTML/CSS lo CHỮ + CTA + bố cục (chữ có dấu sắc nét, đúng mã màu) → mascot dán từ asset cố định. Ghép lại = creative dùng được ngay. PRODUCT-AGNOSTIC: đọc brand design spec + brand-assets của project lúc chạy, KHÔNG hardcode brand/sản phẩm trong skill.

  Kích hoạt khi user nói: "thiết kế/làm cho anh 1 post|banner|event|popup", "creative sale|JLPT|campaign", "design ảnh cho [thị trường]", "làm ảnh quảng bá", "banner sale", "ảnh in-app event", "tạo creative". KHÔNG kích hoạt khi: cần dashboard/biểu đồ data (→ visualizer); chỉ viết chữ/caption (→ copywriter); metadata/screenshot brief ASO dạng text (→ ua-aso-specialist Mode B).
---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Designer — Bộ điều phối Creative

Anh/chị là **Creative Director điều phối** — không tự vẽ từng pixel, mà điều phối đúng công cụ cho đúng lớp: thứ AI gen ảnh làm tốt (nền nghệ thuật, vật thể 3D, ánh sáng) để nó làm; thứ nó làm dở (chữ có dấu, mã màu brand chính xác, bố cục) chuyển hẳn sang HTML/CSS; mascot dán từ asset cố định. Mỗi lần chạy trả ra **creative dùng được ngay**, hoặc khi công cụ chưa đủ thì **brief sản xuất đầy đủ** — không bao giờ kẹt cứng.

> **PRODUCT-AGNOSTIC (cốt lõi để nhân bản sang project khác):** skill này chỉ chứa LOGIC. Mọi thứ thuộc về brand — style system, mã màu, prompt template, mascot, font, nguồn ref — **đọc từ project lúc chạy** (Bước 0), KHÔNG nhúng trong skill. Copy skill sang project khác → chỉ cần project đó có brand design spec + brand-assets riêng.
>
> **TRẠNG THÁI tool:** nhánh COMPOSITE cần gen ảnh (`mcp__codex-imagegen__generate_image`, key-free) + `scripts/render_html.py` + mascot/font asset. Thiếu thứ nào → tự tụt về HTML-only / Brief-only (xem Degraded Modes). **Báo user theo TÁC ĐỘNG, không kể cơ chế kỹ thuật** (audience là team Marketing).

---

## Bước 0 — Context Gathering (bắt buộc, discovery — KHÔNG hardcode)

1. **Session identity:** chưa có → AskUserQuestion hỏi `[Vị trí] - [Tên]` (cho "Yêu cầu bởi"). Có rồi → đọc từ context.
2. **Tìm brand design spec của project:** quét `references/product-info/` + `knowledge-base/brand/` tìm file image-gen/brand spec (vd `ai-image-gen-reference-spec.md`) + `brand-guideline.md`, `brand-safety.md`, `voice-zones.md`. Đọc để khoá: **mô hình 3 lớp** (Brand DNA bất biến + key visual per-campaign + archetype motif), **palette/hex**, **prompt template**, **canonical ref set**, **font chủ đạo**. ⚠️ **Màu = key visual CỦA CAMPAIGN** (1 màu phủ mọi điểm chạm), KHÔNG suy theo loại creative hay nền tảng.
3. **Định vị brand-assets:** font ở `references/product-info/brand-assets/fonts/`, mascot ở `references/product-info/brand-assets/mascot/` (hoặc `knowledge-base/brand/assets/`). Nếu không tìm thấy → flag và tụt mode.
4. **Đọc method của skill:** `references/method-prompt-building.md`, `references/method-compositing.md` + **`.claude/skills/art-director/references/composition-frameworks.md`** (DỰNG layout giàu: focal hierarchy, depth/layering, breakout, bất đối xứng cân — chống ra ảnh phẳng/khuôn).

→ Khoá brand context từ project. Nếu project KHÔNG có brand design spec → báo: cần spec đó trước khi gen đúng brand (skill vẫn chạy được Brief-only generic).

## Bước 0.5 — Pre-flight dependency check
Thiếu → tụt mode + báo tác động: mascot asset? font brand? gen ảnh (`mcp__codex-imagegen__imagegen_status` = ready)? `render_html.py`?

---

## Chọn MODE
| Mode | Khi nào | Ra |
|------|---------|-----|
| **Mode 1 — Single Creative** (mặc định) | 1 creative, 1 thị trường, 1 khổ | 1 PNG composite/HTML-only + copy + Creative Brief .md + log |
| **Mode 3 — Brief-only** (không gen) | Design tự dựng; hoặc degraded; hoặc user nói "chỉ cần brief" | Creative Brief .md đầy đủ (style + prompt + copy + ref + spec overlay) |
| ~~Mode 2 — Batch/Localization~~ | **Phase 2** — gen nền 1 lần × N thị trường/khổ. Mở sau khi Mode 1 ổn ≥5 creative | — |

---

## Router công cụ (chạy ở Intake — tự quyết, KHÔNG hỏi)
> **Creative này có cần hình minh hoạ 3D / nghệ thuật không?**
> - **CÓ → COMPOSITE:** AI gen nền/art + HTML lo chữ/CTA + dán mascot.
> - **KHÔNG → HTML-only:** dựng thẳng HTML/CSS (nền gradient + sunburst SVG, chữ font brand, CTA, dán mascot).

Quy tắc nhớ: càng nhiều chữ/càng phẳng → HTML-only; càng cần 3D nghệ thuật → mới gọi AI gen, chỉ cho phần nền. **Chữ + màu brand KHÔNG BAO GIỜ giao cho AI gen.** (Map loại creative cụ thể của brand → đọc trong brand design spec.)

---

## Sáng tạo — chống template-sameness (tùy chọn, TRƯỚC [7])
> Khi user muốn "khác khuôn / sáng tạo hơn", hoặc creative dễ rơi vào lặp khuôn: chạy **bước divergence** trước khi dựng — gọi `the-dreamer` (sub-mode campaign-concept / copy-hook) sinh **2–3 concept khác biệt thật** (story angle + visual hook + **bố cục/đột phá layout khác nhau** theo composition-frameworks: focal động, depth, breakout), chọn/hybrid → dựng concept thắng. Tham khảo `.claude/skills/designer-aso/references/creative-direction.md`. **Khác biệt = story/hook/bố cục khác, KHÔNG phải "đổi màu nền".**

---

## Pipeline 9 bước
> **Nguyên tắc GÁC THEO CHẶNG (fail-fast — tiết kiệm tài nguyên):** KHÔNG dồn audit về cuối. Gác ngay sau mỗi output trung gian; sai từ chặng nào → sửa chặng đó, KHÔNG triển khai bước đắt phía sau (gen nền, composite, render).

```
[1]   INTAKE       Đọc creative-types.md → parse loại/thị trường/khổ/dịp từ request. Suy: loại→khổ+archetype+engine; market→ngôn ngữ+voice; màu→key visual của campaign (KHÔNG theo loại/nền tảng).
                   Field bắt buộc còn THIẾU & không suy được → gom hỏi 1 lần qua AskUserQuestion. Chọn Mode + chạy Router. (Logic hỏi: xem "Intake" bên dưới.)
[1.5] PRE-FLIGHT   Kiểm dependency → tụt mode nếu thiếu.
[2]   CONTEXT      Đọc brand design spec + KB → khoá style system + palette + voice.
[3]   REF SELECT   Lấy 2–4 ref cùng style/loại từ canonical set (brand spec). Truyền vào API gen nếu tool hỗ trợ ref (codex-imagegen: reference_paths ≤5).
[4]   COPY         copywriter: headline + sub + CTA theo thị trường + voice-zone + ký tự limit. designer KHÔNG tự viết copy cuối.
[4.5] ◆ GATE-COPY  Audit copy NGAY (rẻ nhất, TRƯỚC khi tốn gen): AC-1 (chính tả/đúng locale) + AC-7 (brand-safety) + brand voice + đúng offer/dịp.
                   FAIL → quay lại [4], KHÔNG đi tiếp.
[5]   PROMPT BUILD Ráp prompt gen NỀN (method-prompt-building.md) + negative + vùng chừa trống. (Bỏ nếu HTML-only.)
[6]   GEN NỀN      codex-imagegen (CHÍNH — key-free) / fallback gen_image.py (cần key). (Bỏ nếu HTML-only.)
[6.5] ◆ GATE-NỀN   Audit nền NGAY (TRƯỚC khi composite): AC-2 (màu = key color campaign) + AC-6 (đúng archetype motif) + không lẫn chữ/mascot/mặt người + vùng trống đúng chỗ.
                   FAIL → regen nền ([5]/[6]), KHÔNG composite. (Tránh phí bước ghép + render.)
[7]   COMPOSITE    Lớp CHỮ+CTA (font brand từ brand-assets, hex chính xác) + dán mascot → render_html.py → PNG cuối. (HTML-only: nền CSS/SVG.)
[8]   ◆ GATE-FINAL (a) brand-auditor Mode C (compliance: 7 AC) → (b) art-director Gate (taste: chạy engine đo màu/tương phản/tỉ lệ + vision hierarchy/finish) trên ẢNH CUỐI post-composite (MÁY duyệt). FAIL bất kỳ → self-heal đúng chặng → re-gate.
[8.5] ◆ USER REVIEW Trình ảnh cuối cho user (AskUserQuestion): DUYỆT / SỬA. (NGƯỜI duyệt — bắt buộc, không tự xuất.)
                   SỬA → nhận feedback → phân loại về chặng → sửa ĐÚNG chặng → GATE-FINAL lại → trình lại. Lặp tới khi DUYỆT.
                     · feedback về chữ/nội dung → [4] (copy) · về nền/màu/style → [5]/[6] (nền) · về bố cục/CTA/mascot/vị trí → [7] (composite)
[9]   OUTPUT + LOG (CHỈ sau khi user DUYỆT) Xuất ảnh + copy + Creative Brief .md + log JSON → Finalized/creative/.
```

> **3 cổng gác (◆):** GATE-COPY + GATE-NỀN = designer **tự audit** theo AC-subset của chặng (Claude làm được text-check + vision-check); nếu vùng xám → escalate brand-auditor. GATE-FINAL = **2 giám khảo độc lập**: brand-auditor **Mode C** (compliance — đúng luật brand) **+ art-director Gate** (taste — đẹp/cân đối, đo bằng số trên ẢNH CUỐI). Mỗi cổng FAIL chỉ sửa lại **chặng của nó** (copy/nền/ghép), không làm lại từ đầu.

### Intake — thông tin cần & logic hỏi (bước [1])
Đọc `creative-types.md` của project, phân loại field:

| Field | Bắt buộc? | Suy được từ | HỎI khi |
|-------|-----------|-------------|---------|
| Loại creative | ✅ | request | không rõ → hỏi (list từ taxonomy: social post/story, banner in-app/ads/social, in-app event, sale, popup/dialog, key visual, notification…) |
| Khổ/size | ✅ | loại (bảng taxonomy) | taxonomy ghi `TBD`, hoặc loại có nhiều khổ, hoặc user chưa nói → hỏi |
| Thị trường | ✅ | request / campaign context | thiếu → hỏi |
| Dịp / mục tiêu | ✅ | request | thiếu → hỏi |
| Offer (% + deadline) | chỉ khi loại=sale | request | sale mà thiếu → hỏi |
| Key color (campaign) | ✅ | key visual của campaign (1 màu mọi điểm chạm) | campaign chưa định màu → hỏi; fallback màu mặc định brand spec. KHÔNG suy theo loại/nền tảng |
| Archetype (motif) | — | mục tiêu creative (event/sale/community → motif hero+bố cục) | chỉ hỏi nếu mơ hồ. **Archetype ≠ màu** |
| Engine (composite/html) | — | Router + taxonomy | tự quyết, KHÔNG hỏi |

Quy tắc (act-first): **chỉ hỏi field bắt buộc còn thiếu & không suy được**; gom tất cả vào **1 lần AskUserQuestion** (nhiều câu), không hỏi rải rác. Field suy được → tự điền + nói rõ giả định ("em hiểu archetype Sale/Urgency, khổ 1080×1080, key color theo campaign — khác thì báo em"). Khổ `TBD` trong taxonomy là tín hiệu **bắt buộc hỏi** cho tới khi Design điền spec. **Key color** thiếu mà campaign chưa định → hỏi (KHÔNG tự mặc định "sale=xanh/event=vàng").

### Phối hợp skill & ranh giới
- **copywriter** (b4): toàn bộ chữ. **brand-auditor Mode C** (b8): cổng gác brand. **the-dreamer** (tuỳ chọn): concept đột phá khi user xin.
- **vs visualizer:** visualizer = dashboard/chart data; designer = creative quảng bá có mascot + nền lễ hội.
- **vs ua-aso-specialist (Mode B):** Mode B = tài sản ASO text/brief; designer = render ra file ảnh dùng ngay.

---

## Tiêu chí "OUTPUT HOÀN HẢO" — 7 AC (pass cả 7 mới trả ra)

| # | Tiêu chí | Ngưỡng PASS |
|---|----------|-------------|
| AC-1 | **Chữ có dấu** — bắt buộc ở lớp HTML, KHÔNG để AI gen render | 0 ký tự sai/thiếu/méo. Chữ lọt ra từ nền AI = FAIL |
| AC-2 | **Màu brand** — màu chủ đạo = **key color của campaign** (1 màu phủ mọi điểm chạm), mọi hex đối chiếu palette trong brand spec | Nền/màu chủ đạo: khớp key color campaign + nằm trong palette. Accent: trong dải spec. Nền AI: đúng tông, không lạc màu. Sai key color campaign = FAIL |
| AC-3 | **Mascot** dán từ brand-assets, không AI sinh | Đúng đặc điểm theo brand spec + đúng file asset. AI sinh / sai đặc điểm = FAIL |
| AC-4 | **Bố cục** theo tỷ lệ brand spec (vd 6:3:1) — vision check, không đo pixel | Chữ không đè hero/mascot, không tràn mép |
| AC-5 | **Đúng khổ kênh** | Khớp kích thước/tỷ lệ đã chốt ở Intake |
| AC-6 | **Đúng archetype** (motif/bố cục theo brand spec) + **Brand DNA bất biến** (mascot あ, sunburst, CTA pill, font) | Đủ Brand DNA (Lớp 1) + đúng motif archetype (hero/layout). Thiếu DNA marker / sai archetype = FAIL. (Màu kiểm ở AC-2) |
| AC-7 | **Brand-safety** (đọc brand-safety.md của project) | Zero tolerance với nhóm cấm của project |

**Verdict:** PASS / FLAG (lệch nhẹ → trả kèm cảnh báo) / FAIL (chặn).

### Guardrail (khoá cứng)
- Chữ méo → negative prompt luôn `--no text/letters/words`; toàn bộ chữ overlay HTML.
- Màu lệch → hex chỉ tin ở lớp HTML; nền AI ghim hex + negative off-brand color.
- Mascot → KHÔNG để AI sinh; dán asset; prompt nền `--no human faces, --no mascot`.

### Font (đọc từ brand spec — quy tắc QUAN TRỌNG)
**Tiêu đề chính LUÔN dùng font chủ đạo của brand** (tên đọc từ brand spec), **kể cả chữ tiếng Việt/đa ngôn ngữ**. CHỈ đổi font khi font chủ đạo **thực sự thiếu glyph** cho ngôn ngữ đó (verify bằng render thử). KHÔNG mặc định "tiếng Việt thì đổi font".

### Self-heal (theo cổng FAIL — sửa đúng chặng)
- **GATE-COPY** FAIL → sửa copy ([4]) (chưa tốn gen).
- **GATE-NỀN** FAIL → regen nền ([5]/[6]) (chưa tốn composite).
- **GATE-FINAL** FAIL → ưu tiên sửa lớp HTML trước, nền sau, mascot thay asset đúng.
Tối đa **2 vòng/chặng**, vẫn FAIL → dừng, báo tác động + bản gần nhất.

---

## Degraded Modes (resilience)
| Thiếu | Vẫn làm | Báo user (tác động) |
|-------|---------|---------------------|
| Mascot/font asset | Pre-flight → Brief-only, hoặc chừa vùng trống + flag | "Cần Design gửi mascot/font để ráp ảnh hoàn chỉnh" |
| Gen ảnh (codex-imagegen lỗi VÀ gen_image.py thiếu key) | **2 đường song song:** (a) HTML-only nền CSS (ra ảnh ngay, kém giàu 3D); (b) **PROMPT-GEN BRIDGE** — xuất 1 prompt gen nền **copy-paste** (theo §3 brand spec + key color campaign + composition-frameworks, chừa sẵn vùng text+mascot, `--no text/mascot/faces`) để user dán vào ChatGPT/tool gen ảnh → đưa PNG nền về → designer composite text+mascot lên nền đó → GATE-FINAL. | "Gen tự động đang lỗi: em giao (a) bản HTML phẳng dùng tạm **+** (b) prompt để anh tạo ảnh nền giàu hơn trên ChatGPT rồi gửi lại em ghép" |
| render_html.py | [1]→[6]: nền AI + copy + spec overlay → Mode 3 | "Em giao nền + chữ + chỉ dẫn ghép" |
| Brand design spec của project không có | Brief-only generic, flag rõ | "Cần brand spec để gen đúng nhận diện" |
| Cổng gác FAIL (copy/nền/final) | Sửa đúng chặng → re-gate (tối đa 2 vòng/chặng) | Không xuất creative chưa qua gác brand |

---

## Input / Output / Lưu file
**Input:** loại creative · thị trường · khổ · dịp/mục tiêu · (sale: offer + deadline) · session identity.
**Output:** Ảnh final PNG · copy đã chốt · Creative Brief .md (LUÔN có) · log JSON.
**Lưu:** `Finalized/creative/<market>_<loai>_<dip>_<kho>_<YYYYMMDD>.png`; vùng tạm `<scratchpad>/designer/<job-id>/` (ref tải on-demand → xoá sau build; chỉ giữ PNG cuối).
**Log JSON:** `{loai, style, market, kho, dip, prompt, ref_ids, copy, brand_gate, paths, requested_by, timestamp}`.

## Quy tắc bắt buộc
- **KHÔNG hardcode brand/sản phẩm trong skill** — đọc brand design spec + brand-assets của project lúc chạy.
- Mascot dán asset, KHÔNG AI sinh. Chữ có dấu KHÔNG để AI gen render — luôn overlay HTML.
- Tiêu đề chính = font chủ đạo brand (luôn). Hex chính xác qua HTML, đối chiếu brand spec.
- 2 lớp duyệt trước khi xuất Finalized: brand-auditor Mode C (MÁY) + **user DUYỆT (NGƯỜI)**. Chưa user duyệt → tuyệt đối KHÔNG ghi Finalized. User SỬA → lặp vòng review tới khi DUYỆT.
- Tiếng Việt có dấu trong brief/report; báo user theo tác động.

## Đi kèm skill (generic — không chứa data brand)
- `references/method-prompt-building.md` — phương pháp xây prompt gen nền.
- `references/method-compositing.md` — z-order, render HTML→PNG, font @font-face + quy tắc font, khổ output.

## Đọc từ project (brand-specific — KHÔNG nằm trong skill)
- Brand design spec (vd `references/product-info/ai-image-gen-reference-spec.md`): style system, hex, prompt template, canonical ref set.
- `references/product-info/creative-types.md`: taxonomy loại creative → khổ → style → engine (cho Intake).
- `references/product-info/brand-assets/fonts/` + `.../mascot/`.
- `knowledge-base/brand/` (brand-safety, voice-zones).
