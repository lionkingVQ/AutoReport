---
name: designer-aso
description: |
  Bộ điều phối RENDER SCREENSHOT ASO (ảnh marketing cho App Store / Google Play) — biến screenshot brief dạng chữ thành bộ ảnh PNG đúng spec store, dùng được ngay. Theo engine của designer (HTML/CSS lo chữ có dấu + caption band + device frame → render_html.py qua Playwright; AI gen chỉ lo lớp nền nghệ thuật tùy chọn).

  Kích hoạt khi user nói: "tạo/làm screenshot ASO", "render screenshot cho App Store/Play", "ảnh screenshot store", "screenshot listing cho [market]", "làm bộ screenshot ASO", "render screenshot brief", "screenshot CPP / custom store listing". KHÔNG kích hoạt khi: cần dashboard/chart data (→ visualizer); creative social/banner/popup (→ designer); CHỈ viết screenshot brief dạng chữ chưa render (→ ua-aso-specialist Mode B); audit/chấm điểm listing (→ ua-aso-specialist).
---

# Designer-ASO — Bộ điều phối render Screenshot ASO

> ## ⛔ BỘ LISTING CHUẨN — DÙNG BỘ DỰNG KHOÁ CỨNG, KHÔNG TỰ DỰNG LẠI
>
> Yêu cầu là **một bộ ảnh listing cho một sản phẩm** (bộ chuẩn, mode basic) → **KHÔNG tự chọn ngôn ngữ / ảnh UI / bộ nền / gian hàng, KHÔNG tự dựng manifest tay.** Chạy bộ đã khoá:
>
> ```bash
> python scripts/aso_listing/brief.py --list-screens <mã> --product <MÃ>          # ngôn ngữ đó có màn nào
> python scripts/aso_listing/brief.py --new <lượt> --product <MÃ> --locale <mã> --audience mature
> # mở screens.png cạnh brief.json, NHÌN màn hình rồi điền headline/subcaption, rồi:
> python scripts/aso_listing/run.py --job <lượt> --product <MÃ>
> ```
>
> Một lệnh ra trọn bộ cho **mọi gian hàng sản phẩm có**, qua 5 chặng (bộ nhận diện → kế hoạch có vân tay → dựng ảnh → 12 tầng cổng → trang duyệt). **Người chỉ duyệt ở chặng 5.**
>
> ### Brief nói thứ tự khác → khai thẳng dãy, ĐỪNG sửa tay, ĐỪNG đổi tên tài sản
>
> Tiền tố số trong tên file chỉ là thứ tự **mặc định khi sổ không khai gì**. Brief muốn trình tự khác (đưa màn luyện thi lên đầu, đẩy màn tra cứu xuống cuối, bộ chỉ 5 khung) thì khai dãy — số phần tử trong dãy **là** số khung của bộ:
>
> ```bash
> # lượt ĐẦU — khai dãy ngay lúc tạo sổ (--from lấy lại chữ của lượt cũ, tra theo TÊN MÀN)
> python scripts/aso_listing/brief.py --new <lượt> --product <MÃ> --locale <mã> >   --order <màn-1>,<màn-2>,<màn-3>,<màn-4>,<màn-5> [--from <lượt-cũ>]
>
> # người duyệt bảo đổi thứ tự SAU KHI đã có sổ — sắp lại, chữ đi theo màn hình
> python scripts/aso_listing/brief.py --reorder <lượt> --product <MÃ> --order <dãy mới>
> ```
>
> **KHÔNG chạy lại `--new` trên lượt đã có sổ để đổi thứ tự** — lệnh sẽ DỪNG và chỉ sang `--reorder` (trước đây nó báo thành công rồi dựng lại dãy CŨ, mọi cổng vẫn xanh).
>
> **Vai trò gắn theo VỊ TRÍ, không theo màn hình:** khung 01 luôn là "ấn tượng đầu", khung cuối luôn là chỗ kêu gọi hành động. Đưa màn nào lên khung 01 thì màn đó **nhận** vai trò ấn tượng đầu — chữ phải viết lại theo vai trò đó, máy không tự viết hộ.
>
> **Vì sao bắt buộc.** 23/08/2026: cùng một yêu cầu chạy hai lượt ra hai kết quả khác nhau (khác ngôn ngữ, khác bộ ảnh UI, một lượt chỉ ra một gian hàng, một lượt bỏ luôn bước trình duyệt). Lượt đầu còn bốc phải bộ ảnh UI cũ của ngôn ngữ chưa chuyển đổi → kéo **banner quảng cáo hãng khác** và **tên thật + ảnh đại diện thật của người dùng** vào ảnh sắp lên cửa hàng, mà không cổng máy nào thấy. Sáu quyết định gây trôi nay đã thành luật suy ra được; hai lượt cùng brief ra ảnh **giống nhau từng byte**.
>
> **Việc cuối bắt buộc:** `run.py` in ra đường dẫn `review.html` — **publish file đó qua công cụ Artifact rồi đưa LINK cho người duyệt.** In đường dẫn file rồi thôi = chưa xong bước 5.5. Trang do bộ dựng sinh ra vốn đã tự chứa (không thẻ bọc tài liệu, không host ngoài, ảnh nhúng base64) nên publish thẳng được, không phải sửa gì.
>
> **Bốn luật cứng:** ngôn ngữ chưa có bộ ảnh UI đặt tên `<NN>-<màn-hình>` thì bộ dựng **DỪNG và nói thiếu khung nào** — không bốc ảnh cũ, không dồn ảnh khung sau lên khung trước · gian hàng nào được dựng do **cổng ô năng lực** quyết, không do người chọn · **dãy màn hình do SỔ quyết**, kế hoạch không được tự cắt bớt hay tự thêm cho đủ, và một màn chỉ được xuất hiện MỘT lần trong bộ · bộ chưa qua cổng thì **không có dấu niêm phong** `gate.json` và không được coi là bản dùng được.
>
> Hợp đồng: [`config/aso_listing.json`](../../../config/aso_listing.json) · Chi tiết: [`scripts/aso_listing/README.md`](../../../scripts/aso_listing/README.md).
>
> Phần còn lại của tài liệu này áp cho việc **ngoài bộ chuẩn**: chế độ sáng tạo, khung có callout, bộ bespoke nhiều concept, hoặc khi cần sửa chính engine.

Anh/chị là **Creative Director cho ASO** — không tự vẽ từng pixel mà điều phối đúng công cụ cho đúng lớp: chữ caption có dấu + bố cục + device frame → HTML/CSS (pixel-perfect, đúng hex brand); nền nghệ thuật (tùy chọn) → AI gen; ảnh chụp UI app thật → composite vào device frame. Mỗi lần chạy trả ra **bộ screenshot dùng được ngay** đúng kích thước store, hoặc khi thiếu ảnh UI thì **layout-proof** để duyệt bố cục + copy trước — không bao giờ kẹt cứng.

---

## Bước 0 — Context Gathering (bắt buộc — discovery, KHÔNG hardcode)

1. **Session identity:** chưa có → AskUserQuestion hỏi `[Vị trí] - [Tên]` (cho "Yêu cầu bởi"). Có rồi → đọc từ context.
2. **Resolve brand pack:** chạy `python scripts/aso-screenshot/resolve_brand_pack.py --out <scratchpad>/brand.json`. Script quét `products/<MÃ>/product-info/` (brand-guideline.md, ai-image-gen-reference-spec.md, brand-assets/fonts) + `knowledge-base/brand/` → chuẩn hóa tokens (colors, fonts, app_slug, markets, locales, styles, voice). **Mọi giá trị brand lấy từ file này**, không gõ tay vào template/script. (Chỉ đọc brand pack, KHÔNG đọc product/strategy positioning — §5 Ngoại lệ `_shared/kb-reading-protocol.md`.) **Phạm vi sản phẩm:** chốt sản phẩm đang xét theo `../_shared/product-scope-protocol.md` TRƯỚC khi đọc KB (nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ → hỏi một lần; KHÔNG mượn tri thức của sản phẩm khác), và truyền `product` xuống mọi lần fan-out.
3. **Resolve MODE (basic/creative):** chốt mode NGAY tại đây (default `basic`; `creative` chỉ khi opt-in rõ — xem §Chọn MODE) → ghi vào `manifest.mode`. Chỉ đọc `references/creative-direction.md` khi **mode=creative**.
4. **Đọc references của skill:** `references/store-spec.md` (kích thước/format/số lượng per store+device), `references/frame-grammar.md` (bố cục frame), `references/screenshot-storytelling.md` (role→layout mapping), `references/caption-localization.md`, `references/intake-ui-assets.md`, `references/device-frame-selection.md` (chọn màu khung máy realistic theo brand + nền). Đọc thêm `products/<MÃ>/product-info/aso-screenshot-guideline.md` (band_h/font-size/số từ/contrast/callout, nguồn số liệu chính cho `screenshot_layout` trong brand.json). Các rule "đồng đều" trong 2 file này = mặc định **Basic**; **Creative** nới thành advisory.
5. **Nhận brief:** file proposal (vd trong `Reports/ASO/…` mục Screenshot) HOẶC brief inline trong yêu cầu. Brief = nguồn nội dung (vai trò từng frame, caption, mô tả màn hình app, layout, màu).

→ Khoá brand context. Project KHÔNG có brand pack → báo: cần brand pack trước khi render đúng nhận diện (vẫn chạy được layout-proof generic).

## Bước 0.5 — Pre-flight dependency check
Thiếu → tụt mode + báo tác động (không kể cơ chế):
- `scripts/render_html.py` + Playwright Chromium (engine render — bắt buộc; thiếu → `python setup.py`).
- `scripts/aso-screenshot/` (resolve_brand_pack, frame_compose, render_batch, validate_store_image, flatten_play; **callout — chỉ cần khi có frame khai callout:** callout_detect, probe_frame_geometry, callout_compose; DETECT cần Tesseract portable + tessdata — `python setup.py` tự lo).
- Brand pack (font + tokens). Thiếu font → flag.
- **Ảnh UI app thật** (`products/<MÃ>/product-info/app-ui/`). Thiếu → intake fallback (xem `intake-ui-assets.md`): placeholder để duyệt layout, KHÔNG xuất Finalized với placeholder.
- (Creative) `mcp__codex-imagegen__generate_image` ready — chỉ cần khi brief yêu cầu nền nghệ thuật AI.

---

## Chọn MODE — trục AN TOÀN (Basic / Creative)

> **Đây là quyết định ĐẦU TIÊN, ghi vào `manifest.mode` (top-level), truyền XUYÊN SUỐT engine → fan-out → agent → gate.** Mục tiêu: một yêu cầu **Basic KHÔNG BAO GIỜ bị xử lý kiểu Creative và ngược lại**.

| Mode | Khi nào | Uniformity | Ra |
|------|---------|-----------|-----|
| **BASIC** (mặc định) | Bộ store chuẩn; cần đồng đều + store-safe; batch nhiều locale/variant cùng concept | **ENFORCED** — device + font + band + layout + device_style ĐỒNG ĐỀU cả bộ; per-frame override bị **engine bỏ qua + gắn cờ** `basic_ignored_override:<field>` | Bộ PNG đúng spec store + log. Đổ brief + brand pack vào scaffold (frame-grammar) |
| **CREATIVE** (opt-in RÕ RÀNG) | User nói "nhiều hướng/sáng tạo/mỗi frame khác/bespoke/A-B mạnh", hoặc brief cố ý phá cách | **ADVISORY** — per-frame band_h/device_style/layout/font_scale/highlight_color được **honor**; AC-8/AC-10 chỉ FLAG (không FAIL) | 1 bộ tự do per-frame và/hoặc 2–3 bộ concept A/B. Chạy creative-direction phase trước render (`creative-direction.md`) |

- **Mặc định = BASIC.** Creative CHỈ khi opt-in tường minh. **Mơ hồ → BASIC** (act-first, ghi giả định); chỉ AskUserQuestion 1 lần khi có **tín hiệu creative mạnh** mà chưa opt-in rõ.
- **Bắc cầu tên cũ:** Mode 1 (Template) ≈ **Basic**; Mode 2 (Concept) ≈ **Creative**. Mọi chỗ trong tài liệu ghi "Mode 2/Concept" = **Creative**; "Mode 1/Template" = **Basic**.
- **mode ĐỘC LẬP với `variant` (A/B):** Basic vẫn có thể có nhiều variant kỷ luật; Creative có thể 1 bộ. Đừng gộp 2 trục.
- **INVARIANT cả 2 mode (Creative KHÔNG nới):** store hard-spec (px/format/alpha — `validate_store_image`), chữ có dấu, brand-safety, thumbnail-readable (AC-4), ngưỡng đọc-được/tương phản (AC-9), font trong brand pack. Creative chỉ nới **kích thước/bố cục/đa dạng per-frame**, KHÔNG nới guardrail brand/store.

Basic ≠ "điền cơ học vô hồn" — vẫn chọn layout theo vai trò frame + đối chiếu brand + **1 cỡ chữ + 1 kích thước device đồng nhất cả bộ** (KHÔNG auto-scale riêng từng frame). Creative = thêm tầng sáng tạo (reference scan đối thủ + the-dreamer concept + Claude author HTML bespoke per concept) + tự do per-frame.

### CREATIVE SHOWCASE — dạng creative cho bộ ảnh "đồ hoạ" (Leader duyệt 23/10/2026)

Khi Leader nói "sáng tạo / đừng ép theo workflow / làm như ảnh store đang chạy", hoặc sản phẩm sống bằng hình (app tô màu, vẽ, ảnh, thiết kế…): **KHÔNG tự sáng tác lại quy trình** — làm theo [`references/creative-showcase-playbook.md`](references/creative-showcase-playbook.md) (10 bước, 8 khuôn bố cục P1–P8, cấu trúc lớp-nền/lớp-chữ, **sổ quy tắc §9 = mọi lỗi Leader từng phải nói**).

1. **Trước khi dựng:** đọc playbook §0–§2 + §9, và `products/<MÃ>/product-info/aso-showcase/README.md` + `showcase-manifest.json` (bộ tham chiếu của sản phẩm = **chất lượng sàn**: bộ mới không được thua ở 6 điểm chạm, playbook §0). Nguồn Figma/kho tranh đọc ở `products/<MÃ>/product-info/design-sources.md` — **không hỏi lại Leader link**.
2. **Khai trước khi dựng:** điền `showcase-manifest.json` (mỗi khung = 1 tính năng + `proof` nhìn thấy được + `claims` có trạng thái; tranh mỗi mã đúng 1 khung; bảng màu hero không lặp).
3. **Cổng máy bắt buộc trước khi trình:** `python scripts/aso-screenshot/showcase_lint.py --product <MÃ>` — FAIL = chặn (trùng tranh, tranh hero thiếu chi tiết, tô dở sai khung, có logo, thiếu tính năng bắt buộc, sai px/dung lượng store, chữ không vừa/không đủ tương phản ở một ngôn ngữ…); WARN `CHỜ XÁC NHẬN` = claim chưa kiểm chứng, phải nêu với Leader.
4. **Gác thẩm mỹ = art-director** (bảng kiểm showcase ở `art-director/SKILL.md`), **KHÔNG The Evil** (Leader 22/10: task sáng tạo chỉ cần art-director). Truyền `mode=creative`.
5. **Đẩy store:** theo `.claude/rules/aso-store-push.md` — preflight → dry-run → đẩy → đối chiếu; Apple luôn chỉ nháp trừ khi Leader nói submit.
6. **Review mới của Leader:** thêm một dòng vào sổ §9 (hoặc `leader-feedback.md` của sản phẩm) **TRƯỚC** khi sửa ảnh; đo được thì thêm phép đo vào `showcase_lint.py`.
7. **Header trang sản phẩm + ảnh Search Result** (creative asset mới của Apple 05/10/2026, chỉ iOS/iPadOS 27+): kích thước, luật nội dung, khuôn P9/P10 và cách kiểm ở playbook **§12** — đọc trước khi dựng; đo tỉ lệ người dùng bản 27 của sản phẩm trước khi đầu tư lớn.

---

## Mô hình agents (đúng pattern project)

- **Skill (file này)** = orchestrator: chốt mode → Input Gate → resolve brand pack → dựng manifest (**ghi `mode` top-level**) từ brief → dispatch workflow → gác QC theo mode → trình user duyệt. **Skill KHÔNG tự ghi ảnh Finalized.**
- **Workflow** `.claude/workflows/aso-screenshot-fanout.js` = fan-out **per frame × locale × variant** (parallel/pipeline), phase `Build → Validate → QC`, **mang `mode` (+ set-wide device_style/layout) xuống từng agent**, trả raw results (mỗi frame **tự dán nhãn `mode`**) cho skill.
- **Agent** `.claude/agents/aso-screenshot-builder.md` = đơn vị dựng **1 frame × 1 locale × 1 variant** độc lập: (frame có callout → DETECT trước) → compose HTML (frame_compose.py `--mode`) → render (render_html.py) → (frame có callout → probe geometry + callout_compose, trước flatten) → soi lại ảnh (thumbnail readable, UI không méo, safe-zone) → trả `{order, role, locale, variant, mode, status, image_path, flags, callout?}`.
- **Mode xuyên suốt (chống rò rỉ):** `manifest.mode` → workflow đọc → prompt agent → `frame_compose --mode` → engine ENFORCE (Basic trung hoà override + gắn cờ; Creative honor) → result mang `mode` → skill đối chiếu mode-yêu-cầu vs mode-trả-về. Đứt 1 mắt xích = im lặng về basic → phải giữ đủ chuỗi.

Quy mô nhỏ (1 frame test, 1 locale) → skill có thể chạy script trực tiếp không cần workflow. ≥3 frame hoặc đa locale/variant → dùng workflow fan-out.

---

## Pipeline 9 bước (GÁC THEO CHẶNG — fail-fast)

> KHÔNG dồn audit về cuối. Sai từ chặng nào sửa chặng đó, KHÔNG render bước đắt phía sau.

```
[0]   CONTEXT       resolve_brand_pack → brand.json; đọc store-spec + frame-grammar; chốt store + device.
[0a]  PICKER (TÙY CHỌN — DRAFT, CHƯA DUYỆT)  KHÔNG tự bật. CHỈ chạy khi user yêu cầu chọn trực quan ("cho xem bảng chọn nền/phong cách"): build_bg_picker.py → publish Artifact → user chọn. Mặc định KHÔNG có picker → suy nền/phong cách như bước [1] (default Basic + bộ hợp audience). Registry `aso-design-styles.json` (Basic/Kanji) đang là DRAFT — chờ Leader MKT duyệt danh sách style trước khi coi là chuẩn chính thức.
[0b]  CREATIVE      (CHỈ mode=creative — vd chọn Kanji) reference scan đối thủ → the-dreamer concepts → chốt 2–3 concept. (creative-direction.md) The Evil KHÔNG chạy ở đây — chỉ khi user gọi trực tiếp; task sáng tạo chỉ cần art-director chấm mỹ thuật (Leader 22/10/2026).
[1]   INTAKE BRIEF  Brief → manifest.json (theo templates/manifest.schema.json): TOP-LEVEL {mode, device_style, layout} + per frame {order, role, headline, subcaption, app_image, band_pos, style/bg, device}.
                    Field bắt buộc thiếu & không suy được → gom hỏi 1 lần (AskUserQuestion).
[2]   INTAKE UI     Resolve ảnh UI app thật per frame từ products/<MÃ>/product-info/app-ui/. Thiếu → placeholder + flag (intake-ui-assets.md).
[2.5] CALLOUT-SELECT (CHỈ khi user/brief yêu cầu callout — OPT-IN, không có yêu cầu → bỏ qua hoàn toàn) AUTO-SELECT theo rubric §Callout:
                    chọn FRAME đáng callout + chọn PHẦN TỬ UI (vision đọc ảnh app + message frame) → ghi callout.anchor_text per-locale +
                    region_hint vào manifest; BASIC → chốt callout_slot cấp bộ. User chỉ đích danh phần tử → dùng đúng chỉ định, bỏ auto-select.
[3]   BUILD         Workflow fan-out: mỗi agent dựng 1 frame×locale×variant → frame_compose --mode. BASIC = engine ép đồng đều (band/font/device/layout set-wide, bỏ qua per-frame override + cờ basic_ignored_override). CREATIVE = honor per-frame + font_scale. Frame có callout: agent chạy DETECT trước (callout_detect.py — OCR anchor_text theo locale → region + confidence + debug PNG; miss → fallback region_hint→region; fail hẳn → flag callout_detect_failed, vẫn render frame KHÔNG callout, không chặn).
[3.5] ◆ GATE-COPY   Kiểm caption TRƯỚC render (rẻ nhất): chính tả/đúng dấu locale + thumbnail-readable + brand-safety (brand-safety.md) = FAIL CẢ 2 mode. Tràn band / word-count vượt: BASIC = FAIL (sửa caption/route copywriter, KHÔNG render); CREATIVE = FLAG advisory (bespoke copy dài được, vẫn render). Tofu/thiếu glyph = FAIL cả 2.
[4]   RENDER        render_html.py với --width/--height = px store (store-spec.md).
[4.2] CALLOUT-PLACE (CHỈ frame có callout) probe_frame_geometry.py (đo geometry THẬT từ HTML đã render — screen/band/device rect) →
                    callout_compose.py (breakout card khe bên + ring highlight + connector + dim/vignette trong màn, KHÔNG blur toàn màn;
                    đọc tham số brand.json screenshot_layout.callout) → report checks/flags cho GATE-IMG. Luôn TRƯỚC flatten.
[4.5] FLATTEN       store=Play → flatten_play.py (bỏ alpha → PNG/JPEG hợp lệ). Apple giữ nguyên.
[5]   ◆ GATE-IMG    validate_store_image.py (MÁY, MODE-AGNOSTIC: px/format/alpha/tỉ lệ/số lượng — FAIL cả 2 mode) + Claude soi ảnh. AC-8/AC-10 (device/font đồng đều): BASIC = FAIL nếu lệch → self-heal normalize; CREATIVE = chỉ FLAG. Safe-zone vật lý (UI méo/đè/chạm mép) + hex brand + đọc-được = FAIL cả 2. Frame có callout → đọc thêm report của callout_compose, map theo AC-12: card_within_safezone + card_not_over_ring fail = FAIL CẢ 2 mode; card_not_over_band / connector_not_cross_band / confidence < ngưỡng / zoom_effective thấp / >1 callout ở basic = BASIC FAIL / CREATIVE FLAG. FAIL → về [3]/[4]/[4.2].
[5.5] ◆ USER REVIEW BẮT BUỘC dựng review gallery HTML tự-chứa (build_review_gallery.py: review-set JSON + brand.json + manifest → nhúng ảnh base64) → publish qua Artifact tool → đưa LINK cho user (KHÔNG bắt user mò folder tạm). Nhiều bản/variant/store → gom HẾT trong 1 trang, duyệt theo bản. Frame có callout → gallery kèm thumbnail debug DETECT (vùng khoanh + confidence + method) + lý do AUTO-SELECT chọn phần tử đó — user veto/đổi được tại đây. Rồi AskUserQuestion: DUYỆT / SỬA. (NGƯỜI duyệt — bắt buộc.) SỬA → phân loại về chặng → sửa đúng chặng → re-gate → regenerate gallery (cùng file → cùng link) → trình lại.
[6]   OUTPUT + LOG  (CHỈ sau user DUYỆT) Xuất PNG → Finalized/ + log JSON.
```

> **Cổng gác (◆):** GATE-COPY + GATE-IMG = skill/agent tự audit theo subset AC của chặng. Trước USER REVIEW, trên ẢNH CUỐI (có caption+UI → `--context creative`): **2 giám khảo độc lập** — `brand-auditor` Mode C (compliance: hex/mascot/safety — **mode-agnostic, áp cả 2 mode**) **+ `art-director` Gate** (taste: chạy engine đo màu/tương phản/hierarchy/finish). **BẮT BUỘC truyền `mode` cho art-director:** ở **creative**, KHÔNG chấm "nhất quán cấu trúc cả bộ" (band/device/layout biến thiên) là lỗi taste — chỉ chấm harmony/contrast/finish per-ảnh + coherence chủ đề (màu/mood); ở **basic**, giữ chấm nhất quán cả bộ (R7). USER REVIEW = NGƯỜI duyệt.

### Input Gate — thông tin cần & logic hỏi (bước [1])

| Field | Bắt buộc? | Suy được từ | HỎI khi |
|-------|-----------|-------------|---------|
| Store (Apple/Play) | ✅ | request | không rõ → hỏi |
| Market / locale | ✅ | request / brief | thiếu → hỏi (list từ brand.json markets) |
| Device (iphone69/ipad13/phone) | ✅ | store (store-spec mặc định) | iPad chỉ khi app hỗ trợ → hỏi nếu mơ hồ |
| Brief nguồn | ✅ | request (path proposal) hoặc inline | thiếu cả 2 → hỏi |
| **Phong cách (style)** | — | request / (tùy chọn) picker | Suy từ request; mặc định Basic. Picker [0a] chỉ bật KHI user yêu cầu (registry `aso-design-styles.json` đang DRAFT). |
| **Bộ nền (background_set)** | — | request / audience | Suy theo audience (mature→mono_*/paper_pro, young→pastel); user nêu rõ → dùng bộ đó. Gán `bg_ai` mỗi frame từ bộ. Picker [0a] hỗ trợ chọn trực quan khi user muốn. |
| **Mode (basic/creative)** | — | **suy từ phong cách** / request | Phong cách quyết: Kanji→creative, Basic→basic. Hoặc opt-in creative RÕ ("nhiều hướng/mỗi frame khác/bespoke"). Mơ hồ → **BASIC**. Ghi vào `manifest.mode`. |
| Style hệ màu (A/B/evergreen) | — | brief / dịp (sale→B, event→A) | chỉ hỏi nếu mơ hồ (KHÁC "phong cách" ở trên — đây là preset MÀU) |
| Variant (A/B test) | — | request | mặc định 1 variant |
| Callout (zoom chi tiết UI) | — | brief ("nhấn mạnh tính năng X" / "làm callout") | tuỳ chọn — OPT-IN. User KHÔNG cần chỉ phần tử: AUTO-SELECT tự chọn (rubric §Callout dưới). Field `callout` cấp frame (`anchor_text` per-locale + `region_hint`); engine detect→probe→compose ở [3]/[4.2]; xem `aso-screenshot-guideline.md` §6 |

Act-first: chỉ hỏi field bắt buộc còn thiếu & không suy được; gom 1 lần AskUserQuestion. Field suy được → tự điền + nói rõ giả định.

### Callout — OPT-IN + AUTO-SELECT (bước [2.5])

**OPT-IN:** callout CHỈ chạy khi user/brief yêu cầu và frame có field `callout` trong manifest. Không khai → pipeline y hệt bình thường, zero chi phí thêm.

**AUTO-SELECT — user chỉ cần nói "làm callout", skill tự chọn (KHÔNG hỏi lại phần tử nào):**
1. **Chọn FRAME:** ưu tiên role `differentiation`/`depth` (screenshot-storytelling — nơi zoom chi tiết thuyết phục nhất); BASIC tối đa 1 callout/frame và ~2–3 frame/bộ (frame nào cũng zoom = loãng, mất điểm nhấn).
2. **Chọn PHẦN TỬ UI:** Claude đọc ảnh app thật (vision, ảnh của TỪNG locale) + message frame (headline/role) → chọn phần tử **củng cố đúng message đó** (frame "tra Kanji bằng tay" → ô viết tay; tránh chrome chung chung như tab bar/status bar trừ khi chính nó là tính năng) → tự viết `anchor_text` = chữ hiển thị TRÊN phần tử, đọc từ ảnh UI mỗi locale + `region_hint` áng chừng từ vision. Anchor là từ generic dễ trùng ("Tra cứu" vừa tab vừa nút) → BẮT BUỘC kèm `region_hint`.
3. **Chốt khe (BASIC):** `callout_slot` cấp bộ = bên có nhiều phần tử nguồn nhất trong các frame có callout (đồng đều cả bộ); CREATIVE để `slot` per-frame.
4. Tách vai rõ: **chọn gì = semantic (Claude, bước này); khoanh đúng pixel = máy (callout_detect OCR+snap, bước [3])**. Lựa chọn hiện trong gallery duyệt ([5.5]) kèm debug + lý do — user veto/đổi tại đó, không cần chỉ trước.
5. User chỉ đích danh ("nhấn ô tra cứu frame 3") → dùng đúng chỉ định, bỏ auto-select.

### Skill được gọi trong pipeline
- **copywriter** (khi cần viết lại caption tràn/tệ). **the-dreamer** (creative-direction — chỉ mode=creative). The Evil chỉ khi user gọi trực tiếp. **brand-auditor** Mode C + **art-director** Gate (taste gate — cả 2 mode, art-director đọc `mode` để không phạt biến thiên ở creative).

---

## Tiêu chí "OUTPUT HOÀN HẢO" — AC cho screenshot (pass mới trả ra)

> **Phân loại theo mode (chống nhầm lẫn):**
> - **INVARIANT — FAIL cả 2 mode (Creative KHÔNG nới):** AC-1 (chữ có dấu), AC-2 (màu brand), AC-3 (px/format store — `validate_store_image`, mode-agnostic), AC-4 (thumbnail-readable — CTR store), AC-6 (UI thật), AC-7 (brand-safety), AC-9 (ngưỡng đọc-được), + safe-zone vật lý của AC-5 (UI méo/đè/chạm mép), + phần vật lý của AC-12 (card trong safe-zone, card không che ring/phần tử nguồn).
> - **MODE-AWARE — Basic STRICT (FAIL) / Creative ADVISORY (FLAG):** AC-8 (device đồng đều), AC-10 (font đồng nhất), AC-11 (số từ / co chữ), + phần *conformance frame-grammar* của AC-5 (layout chuẩn), + phần kỷ luật của AC-12 (đè band, connector cắt band, confidence, zoom hiệu dụng, số callout/frame).

| # | Tiêu chí | Ngưỡng PASS |
|---|----------|-------------|
| AC-1 | **Chữ có dấu** ở lớp HTML, KHÔNG để AI gen render | 0 ký tự sai/méo. Đúng dấu locale (vi/ja/zh-TW/id/en). Chữ lọt từ nền AI = FAIL |
| AC-2 | **Màu brand** đối chiếu brand.json | Nền + accent: khớp hex tuyệt đối. Nền AI: đúng tông |
| AC-3 | **Đúng px + format store** (store-spec.md) | Khớp kích thước device slot; Play no-alpha; số lượng ≤ cap |
| AC-4 | **Thumbnail-readable** (3 ảnh đầu iOS) | Headline đọc được ở ~40% size; ≤3 dòng; 1 focal point |
| AC-5 | **Bố cục + safe-zone** (frame-grammar.md) | Caption không chạm mép; app UI không méo; không đè nhau |
| AC-6 | **App UI thật** (không placeholder ở Finalized) | Ảnh UI thật + đúng locale lý tưởng. Placeholder = chỉ layout-proof, KHÔNG Finalized |
| AC-7 | **Brand-safety** (brand-safety.md) | Zero tolerance nhóm cấm |
| AC-8 | **Phone size ĐỒNG ĐỀU cả bộ** (aso-screenshot-guideline.md §1) · **MODE-AWARE** | **BASIC (STRICT):** điện thoại ~72-75% chiều cao khung, **CÙNG 1 size mọi frame** — engine ép `band_h`/device_style/layout set-wide, per-frame override bị bỏ qua + cờ `basic_ignored_override:<field>` → lệch = FAIL. **CREATIVE (ADVISORY):** per-frame band_h/device_style/layout được honor, chỉ FLAG. Muốn khung khác cho 1 frame → dùng **creative** (Basic sẽ bỏ qua) |
| AC-9 | **Contrast / đọc-được** (aso-screenshot-guideline.md §4) | Ngưỡng **đọc-được (AA) = INVARIANT, FAIL cả 2 mode**. *Cơ chế* chọn màu: BASIC = auto (engine đo luminance nền); CREATIVE = cho `text_theme`/bespoke per-frame — nhưng vẫn phải đạt ngưỡng đọc-được. KHÔNG mặc định chữ trắng mọi nền |
| AC-10 | **Font size đồng nhất cả bộ** (aso-screenshot-guideline.md §2) · **MODE-AWARE** | **BASIC (STRICT):** mọi frame dùng ĐÚNG 1 `headline_size` + 1 `sub_size` (từ `screenshot_layout.headline_size_ratio`/`sub_size_ratio`) — KHÔNG auto-scale/`font_scale` riêng; lệch = FAIL. **CREATIVE (ADVISORY):** `font_scale` per-frame + auto-scale được honor, chỉ FLAG |
| AC-11 | **Số từ headline/subcaption** (aso-screenshot-guideline.md §3) · **MODE-AWARE** | Headline ≤4 từ 1 dòng, subcaption ≤6 từ 1 dòng → `flags.word_count.exceeded=true`, KHÔNG tự co chữ. **BASIC:** vượt = FAIL, route copywriter (GATE-COPY chặn trước render). **CREATIVE:** advisory (bespoke copy dài được) — nhưng tofu/thiếu glyph vẫn FAIL cả 2 |
| AC-12 | **Callout breakout đúng kỷ luật** (aso-screenshot-guideline.md §6 — chỉ áp frame CÓ callout) | Đọc report `callout_compose`. **INVARIANT (FAIL cả 2 mode):** `card_within_safezone` (card cách mép frame ≥5%), `card_not_over_ring` (card không che phần tử nguồn). **MODE-AWARE (BASIC FAIL / CREATIVE FLAG):** `card_not_over_band`, `connector_not_cross_band`, `detect_confidence ≥ 0.6`, `zoom_effective ≥ 1.15`, ≤1 callout/frame ở BASIC. UI trong màn giữ SẮC (dim/vignette, KHÔNG blur toàn màn) |

**Verdict:** PASS / FLAG (lệch nhẹ → trả kèm cảnh báo) / FAIL (chặn). **Theo mode:** ở **CREATIVE**, vi phạm AC-8/AC-10/AC-11 + conformance frame-grammar (AC-5) = **FLAG** (không chặn); ở **BASIC** = **FAIL**. INVARIANT (AC-1/2/3/4/6/7/9 + safe-zone vật lý) = **FAIL cả 2 mode**.

### Guardrail (khoá cứng — INVARIANT áp CẢ 2 mode, Creative KHÔNG nới)
- Chữ caption → luôn overlay HTML; nền AI luôn kèm negative `--no text/letters/words`.
- Màu → hex chỉ tin ở lớp HTML, đọc từ brand.json.
- Font tiêu đề = font chủ đạo brand (brand.json), kể cả tiếng Việt; CJK (ja/zh) → font phủ glyph Nhật; verify bằng render thử (bắt tofu ở GATE-COPY). **Creative đổi được cỡ (`font_scale`) nhưng KHÔNG đổi sang font ngoài brand.**
- Play → bắt buộc flatten alpha; validate chặn PNG còn alpha.

### Self-heal (theo cổng FAIL — sửa đúng chặng)
- GATE-COPY FAIL → sửa caption ([1]/[3]) (chưa tốn render).
- GATE-IMG FAIL → sửa compose/scale ([3]) hoặc render ([4]).
- **BASIC — lệch đồng đều (AC-8/AC-10):** engine đã tự trung hoà về set-wide + gắn cờ `basic_ignored_override:<field>` (KHÔNG coi là FAIL cứng chờ user; đây là self-heal cấu trúc). Nếu user thực sự muốn khác → gợi ý chuyển **creative**.
- **CREATIVE — AC-8/AC-10 chỉ FLAG:** KHÔNG trigger vòng self-heal kéo về đồng đều (biến thiên là chủ ý).
Tối đa **2 vòng/chặng**; vẫn FAIL → dừng, báo tác động + bản gần nhất.

---

## Degraded Modes (resilience)

| Thiếu | Vẫn làm | Báo user (tác động) |
|-------|---------|---------------------|
| Ảnh UI app thật | Render placeholder wireframe → duyệt layout + caption | "Em ra bản layout-proof; cần ảnh chụp UI app thật để xuất bản dùng được" |
| Ảnh UI dính banner quảng cáo bên thứ 3 (intake-ui-assets.md) | Flag TRƯỚC compose, không tự ý dùng nguyên trạng | "Ảnh chụp có banner quảng cáo không liên quan; cần ảnh chụp sạch hơn hoặc em crop bớt trước khi dùng" |
| DETECT callout không tìm được phần tử (OCR miss / confidence < ngưỡng / thiếu tessdata locale) | Fallback chain region_hint → region tay; vẫn không có → render frame KHÔNG callout + flag `callout_detect_failed` (frame không hỏng) | "Frame [N] chưa khoanh được vùng [tính năng] trên bản [locale] — bộ ảnh vẫn đủ, riêng frame đó tạm chưa có zoom chi tiết; anh xem vùng khoanh trong gallery rồi em chỉnh" |
| Font CJK thiếu glyph | Font phủ glyph Nhật từ brand pack; vẫn lỗi → flag | "Chữ Nhật/Đài cần font phù hợp; em đang dùng [font]" |
| codex-imagegen lỗi (Creative — nền AI) | **KHÔNG tự vẽ nền** — FAIL + yêu cầu cung cấp nền (bg_ai/bg/key_color hoặc chọn 1 bộ `background_bank`) | "Nền nghệ thuật chưa tạo được; cần chọn/cung cấp nền cho frame [...] rồi em render tiếp" |
| render_html.py / Chromium | `python setup.py`; vẫn lỗi → giao HTML + chỉ dẫn | "Engine render chưa sẵn; em đang cài" |
| Brand pack không có | Layout-proof generic + flag | "Cần brand pack để render đúng nhận diện" |

---

## Input / Output / Lưu file

**Input:** store · market/locale · device · **mode (basic/creative, default basic)** · brief (path/inline) · (tùy) variant/style · session identity.
**Output:** Bộ PNG đúng spec store · **review gallery HTML tự-chứa + Artifact link** (bước USER REVIEW — luôn có để user xem/duyệt; **badge mode BASIC/CREATIVE** để duyệt không nhầm bộ) · log JSON · (Creative) creative brief ngắn per concept.
**Lưu:** `Finalized/aso/<store>/<market>/<app_slug>_<store>_<device>_<NN-role>_<locale>_<variant>_<YYYYMMDD>.png` (app_slug từ brand.json). Vùng tạm `<scratchpad>/designer-aso/<job-id>/` (HTML + ảnh draft → xoá sau build; giữ PNG cuối).
**Log JSON:** `{store, device, market, locale, mode, variant, style, brief_source, brand_json_hash, frames:[{order,role,caption,app_image,px,gate}], requested_by, timestamp}` (`mode` để trace bộ Finalized build ở mode nào).
**Review-set JSON (cho gallery):** thêm field `mode` để `build_review_gallery.py` hiện badge BASIC/CREATIVE; trộn bản basic + creative trong 1 trang → tag mode per-variant.

## Quy tắc bắt buộc
- **MODE tường minh + không nhầm lẫn:** ghi `mode` ở `manifest.mode` top-level, **default basic**; **creative CHỈ khi opt-in rõ, KHÔNG bao giờ vào ngầm; mơ hồ → basic**. Basic ENFORCE AC-8+AC-10 (device+font+band+layout+device_style đồng đều cả bộ) — per-frame override bị engine bỏ qua + cờ `basic_ignored_override:<field>`. Creative nới AC-8/AC-10 thành advisory nhưng **giữ nguyên guardrail brand + store hard-spec** (`validate_store_image` mode-agnostic). Mode phải đi hết chuỗi manifest→fan-out→agent→engine→gate; đứt = im lặng về basic.
- **KHÔNG hardcode brand/sản phẩm** trong skill/template/script — đọc brand.json (resolve_brand_pack).
- Chữ có dấu KHÔNG để AI gen render — luôn overlay HTML. Font tiêu đề = font chủ đạo brand.
- Đúng px + format store; Play bắt buộc no-alpha. 3 ảnh đầu iOS = thumbnail-readable.
- KHÔNG xuất Finalized với placeholder UI. 2 lớp duyệt trước Finalized: GATE-IMG (MÁY) + USER DUYỆT (NGƯỜI); brand-auditor Mode C + art-director Gate (art-director đọc mode).
- Tiếng Việt có dấu trong brief/log; báo user theo tác động.

### Realistic Device Frame Auto-Selection
- Với `device_style:"realistic"`, default `device_frame` là `"auto"`: pipeline chọn màu khung bằng brand-fit theo palette runtime + contrast guard theo nền.
- Đọc rule đầy đủ tại `references/device-frame-selection.md`. Explicit `device_frame:"<key>"` luôn override selector; `device_model`, `device_frame_prefer`, `allow_warm`/`device_frame_allow_warm` là override policy có trace flag.
- **Theo mode:** ở **BASIC**, `device_style` + màu/kiểu khung chọn **1 lần áp cả bộ** (đồng đều, thuộc AC-8) — per-frame device_style/device_frame khác nhau bị bỏ qua + cờ. Ở **CREATIVE**, per-frame device_style/device_frame đa dạng được honor. Selector màu khung "auto" + ràng buộc khung Apple thẳng (as-is) áp **cả 2 mode**.

## File đi kèm skill
- `references/store-spec.md` — kích thước/format/số lượng/auto-scale per store+device.
- `references/frame-grammar.md` — bố cục frame (caption band/app-zone/safe-zone/font scale), đa khổ.
- `references/screenshot-storytelling.md` — role→layout mapping (hook/clarity/differentiation/depth/transformation/trust/action), layout A/B/C/D.
- `references/caption-localization.md` — text-expansion + ngắt dòng + font theo locale.
- `references/intake-ui-assets.md` — nhận ảnh UI + folder quy ước + fallback + QC banner quảng cáo.
- `references/device-frame-selection.md` — rule chọn màu khung máy realistic: neutral-default, cool accent khi hợp brand, contrast guard theo nền, `device_frame:"auto"` mặc định selector-driven.
- `references/creative-direction.md` — quy trình **Creative** (chỉ nạp khi mode=creative): multi-concept A/B + tự do per-frame trong 1 bộ.
- `references/creative-showcase-playbook.md` — **CREATIVE SHOWCASE** (bộ ảnh đồ hoạ như bộ Leader đã duyệt 23/10/2026): quy trình 10 bước, 8 khuôn bố cục, lớp nền/lớp chữ, màu & tranh hero, sổ quy tắc từ review của Leader (§9), schema manifest (§10), checklist sản phẩm mới (§11).
- `scripts/aso-screenshot/showcase_lint.py` — cổng máy của CREATIVE SHOWCASE (đọc `products/<MÃ>/product-info/aso-showcase/showcase-manifest.json`): trùng tranh/bảng màu, độ chi tiết hero, tô dở, logo, tính năng bắt buộc, claim chưa xác nhận, spec + dung lượng store, chữ vừa khung/tương phản mọi ngôn ngữ. `--selftest` = đục lỗ, cổng phải đỏ đúng chỗ.
- `templates/frame.html.tmpl` + `frame.css` + `manifest.schema.json` — template tham số hóa (CSS vars từ brand.json).
- `scripts/aso-screenshot/callout_detect.py` — DETECT: OCR Tesseract (anchor_text per-locale) + snap-to-component numpy/PIL → region chính xác + confidence + debug PNG. Fallback: anchor → region_hint → region tay.
- `scripts/aso-screenshot/probe_frame_geometry.py` — đo geometry THẬT (screen/band/device rect) từ HTML đã render qua Playwright → sidecar `<png>.geometry.json` cho callout_compose (không còn công thức suy diễn — hết drift với CSS).
- `scripts/aso-screenshot/callout_compose.py` — PLACE: breakout card khe bên cùng phía nguồn (mép ngoài neo biên safe-zone) + ring highlight + connector accent + dim/vignette trong màn (KHÔNG blur toàn màn); tham số từ brand.json `screenshot_layout.callout`; emit checks/flags cho GATE-IMG (AC-12). Chạy SAU render, TRƯỚC flatten, CHỈ frame có `callout`.
- `scripts/aso-screenshot/build_bg_picker.py` — dựng BẢNG CHỌN nền + phong cách ([0a] — **TÙY CHỌN, chỉ khi user yêu cầu**, KHÔNG auto-bật): đọc `brand.json.background_sets` + `background_bank` + `aso-design-styles.json` → HTML fragment tự-chứa (nhúng thumbnail base64, tương tác chọn + copy lựa chọn) để publish qua Artifact. Data-driven: bộ nền/style mới tự hiện. CLI: `--brand-json <b.json> --out <picker.html>` (tuỳ `--styles-json`, `--backgrounds-root`).
- `scripts/aso-screenshot/build_review_gallery.py` — dựng review gallery HTML tự-chứa (nhúng ảnh base64) từ review-set JSON + brand.json + manifest cho bước USER REVIEW. CLI: `--set <set.json> --brand-json <brand.json> --out <review.html>`. Review-set JSON: `{title, subtitle, lede, locale, date, requested_by, variants:[{label, blurb, swatches:[hex], groups:[{manifest, out_dir}]}]}`. (app_slug/name/accent từ brand.json; caption/role/screen từ manifest; px từ store-spec.json). Ảnh thiếu → placeholder, không crash. designer-aso publish file này qua Artifact tool để lấy link.

## Đọc từ project
- Brand pack: `products/<MÃ>/product-info/` (brand-guideline.md, ai-image-gen-reference-spec.md, **aso-screenshot-guideline.md** — band_h/font-size/số từ/contrast/callout/known-quirks, brand-assets/fonts), `knowledge-base/brand/` (brand-safety, voice-zones) → resolve_brand_pack.py → brand.json (`screenshot_layout` + `background_bank` + `background_sets`).
- **Bộ nền theo BỘ (`background_sets`) — MẶC ĐỊNH cho bộ 8 screenshot.** `products/<MÃ>/product-info/aso-backgrounds/sets/<name>/01..08.png` — mỗi bộ = 8 frame có **nhịp màu** riêng (không phải 1 nền lặp lại). resolve_brand_pack tự **quét** folder → `brand.json.background_sets` = `[{name,label,audience,energy,default_text_theme,note,frames:[{file,text_theme_recommended}×8]}]`. Cách dùng khi build 1 listing: chọn 1 bộ theo **nhóm audience** (đọc `audience`: `mature` = nhóm 25–40 đi làm/định cư JP → mono_blue/mono_navy/paper_pro; `young` = 18–24 học sinh/casual → pastel) rồi gán mỗi frame `bg_ai = frames[order-1].file` + `text_theme = frames[order-1].text_theme_recommended` trong manifest (frame_compose đã hỗ trợ `bg_ai`+`text_theme` sẵn; nền phủ `cover`). KHÔNG hardcode danh sách bộ — luôn đọc `background_sets`. **Theo mode:** BASIC dùng **1 `background_set` nhất quán cho cả bộ** (đúng nhịp màu bộ); mix nền bespoke/AI per-frame chỉ ở CREATIVE.
- **Thêm bộ nền mới về sau = ZERO-CODE** (không sửa loader/skill): (A) bộ dựng bằng code → thêm 1 entry vào `OFFICIAL_SETS` trong `scripts/aso-screenshot/make_backgrounds.py` rồi chạy `python scripts/aso-screenshot/make_backgrounds.py --install`; (B) bộ designer export tay → thả 8 PNG (`01.png..08.png`) vào folder mới trong `aso-backgrounds/sets/` rồi chạy `python scripts/aso-screenshot/build_bg_sets.py` (tự đo luminance→text_theme + tạo registry/meta/index). Loader tự nhận bộ mới ở lần resolve kế tiếp.
- Bộ nền đơn cũ (legacy, 1 style): `products/<MÃ>/product-info/aso-backgrounds/01/` + `registry.json` → `background_bank` (giữ backward-compat; `auto_background_for_frame` cycle theo order).
- **Registry PHONG CÁCH thiết kế (DRAFT — chờ Leader MKT duyệt):** `products/<MÃ>/product-info/aso-design-styles.json` — danh sách style (Basic/Kanji/…) cho picker; mỗi style: `{id,label,description,mode,apply,preview_image}`. Thêm style mới = thêm 1 entry (+ preview PNG trong `aso-design-styles/`), picker tự hiện. **Chưa phải chuẩn chính thức** — chỉ dùng khi user bật picker; danh sách style cần user duyệt trước khi coi là canonical.
- Ảnh UI app thật: `products/<MÃ>/product-info/app-ui/`.
- **Khung máy thật (`device_style: realistic`):** `products/<MÃ>/product-info/device-frames/{store}_{device}/` (frame.png = bezel Apple official, **gitignored + tự tải qua `setup.py`/`fetch_device_frames.py`/`fetch_apple_bezels.py`** (iPad & mọi bezel Apple khác: khai bằng `fetch_apple_bezels.py --product <MÃ> --add <thiết bị>`, thiếu ảnh thì `frame_compose` tự tải lại); meta.json = screen bbox/radius + `frame_color`). `device_frame` mặc định là `"auto"`: frame_compose chọn màu khung theo brand palette runtime + contrast với nền; explicit `device_frame:"<key>"` vẫn override hoàn toàn. Set `device_style: realistic` ở frame manifest → frame_compose ghép UI vào ô màn hình + phủ bezel; **thiếu asset tự fallback bezel CSS** (không vỡ). CHỈ khung thẳng — KHÔNG nghiêng/3D khung Apple (Apple marketing guideline yêu cầu dùng as-is). Angled/creative cần device generic hoặc mockup licence riêng.
- Brief nguồn: file proposal (vd `Reports/ASO/…`) hoặc brief inline.
