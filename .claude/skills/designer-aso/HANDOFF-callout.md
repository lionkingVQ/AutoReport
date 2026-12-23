# Designer-ASO — Handoff nâng cấp CALLOUT

> **Loại:** Handoff kỹ thuật | **Cập nhật:** 31/07/2026 | **Nguồn:** LuongTD (Leader MKT) + Claude + Codex
> Bàn giao để **tiếp tục trên máy khác**. CALLOUT ĐÃ BUILD XONG qua 3 vòng (build → vá detector → chủ-thể/lề) + Figma priors, verify độc lập từng vòng. Đọc §0 (nhật ký trạng thái) + **§0.5 (kiến trúc hiện tại — nguồn sự thật vận hành)** + §8 (bắt tay lại) là đủ làm việc; §1–§7 là spec/lịch sử trước build. Handoff nền tảng của cả skill: `HANDOFF.md` (Phase 1/2/3). File này là nhánh riêng cho callout.

---

## 0. TL;DR — trạng thái (29/07/2026): ✅ ĐÃ BUILD + VERIFY END-TO-END

- **Toàn bộ DETECT + PLACE + wiring ĐÃ XONG 29/07** (Codex build scripts, Claude sửa `.claude/**` + nghiệm thu). Verify 2 tầng: script-level (detect vi/en đúng khối UI, conf 0.70/0.965; probe overlay khớp pixel cả CSS-phone lẫn realistic bezel; 2 case gate cố tình fail bắt đúng) + end-to-end qua workflow fan-out (6 frame vi+en, 0 fail, callout áp đúng 2 frame opt-in, 7/7 checks pass, gallery nhúng debug DETECT + badge confidence).
- **Cơ chế mới:** callout = **OPT-IN per-frame** (frame không khai `callout` → pipeline y hệt cũ, zero chi phí) + **AUTO-SELECT** (user chỉ nói "làm callout" → orchestrator tự chọn frame [ưu tiên differentiation/depth] + phần tử UI [vision + message frame], tự viết `anchor_text` per-locale + `region_hint`; user chỉ đích danh → dùng đúng chỉ định). Rubric: SKILL.md §Callout.
- **3 điểm spec ĐỔI so với bản chốt 20/07** (phát hiện khi khảo sát/build):
  1. **Geometry qua DOM-probe** (`probe_frame_geometry.py` đo rect thật từ HTML đã render), KHÔNG giữ `compute_geometry` cũ — công thức Python mô phỏng CSS đã drift với engine bezel thật 18-20/07, mọi bản mô phỏng sẽ drift tiếp.
  2. **"Card tràn NỬA ngoài bezel" bất khả thi** với safe-zone 5% (khe bên ~190px < nửa card 245px trên iphone69) → rule chốt: **mép ngoài card neo tại biên safe-zone**, card cắt qua mép bezel (đo `breakout_out_px`, flag `callout_slot_tight` khi khe hẹp).
  3. **Khe (slot) ở BASIC = field cấp bộ `callout_slot`** trong manifest (orchestrator chốt — builder song song không nhìn được cả bộ); `validate_store_image.py` GIỮ NGUYÊN mode-agnostic — check chồng-lấn do `callout_compose --report` emit, GATE-IMG map FAIL(basic)/FLAG(creative) theo AC-12 mới.
- **DETECT v2 (30/07, theo yêu cầu LuongTD "từng bước 1"):** stress-test 18 case thật (4 màn hình vi/en/ja, harness `batch_crop_options.py` trong thư mục tạm `tmp/aso-callout-acceptance/v3-crops/`, không commit) lộ 4 pattern trượt (chữ trắng trên nút màu; CJK trên màn đa ngữ; chữ xám nhạt/chuỗi dài; box nở nguyên hàng khi nhiều chip cùng line) → Codex vá: OCR đa biến thể tiền xử lý (invert/binarize/component-inner), match word-window (box = union từ khớp, không lấy cả line), CJK matcher riêng, + **crop theo CHỦ THỂ**: subject bbox tight + lề min/max (`crop_pad_min_ratio = 0.12` / `crop_pad_max_ratio = 0.45` × cạnh ngắn subject, trần thực = dừng trước phần tử hàng xóm/mép màn — flag `crop_pad_clamped_by_neighbor/edge`; output thêm `subject` + `pad_ratio_applied`; debug PNG 3 lớp OCR/subject/crop). **Kết quả 10/18 → 18/18** (Claude tự chạy lại harness + soi mắt 6 case khó + chạy chuỗi tích hợp detect→probe→compose trên frame thật: pass, không double-padding). 2 điểm nhỏ đã biết: crop `日語` ăn nhẹ sang badge kế bên; tab bar subject mới ôm chữ chưa gộp icon.
- **FIGMA PRIORS (30/07, yêu cầu LuongTD):** dùng file design handover Figma làm THƯỚC ĐO (không lấy nội dung). `scripts/aso-screenshot/figma_ui_metrics.py` (MỚI, Claude build) trích bảng số đo qua Figma REST API (token đọc từ file cục bộ `figma-token.local` trong `config/` — không commit, máy LuongTD) → `products/<MÃ>/product-info/figma-ui-metrics.json` (COMMIT — người không token vẫn dùng): 120+ component (Button Primary 36pt r8, Button/Brand/Fill 32pt, Search Input 44pt r12, Tab menu item 40pt, **Nav item đáy 48pt** — họ `nav_item` riêng, Navigation bar 94pt), spacing scale 4/8/12/16, radius scale 8/12. `callout_detect.py` (Codex + Claude vá bottom-nav-lock) nhận `--ui-metrics` (default tự dùng file trên, `none` để tắt) làm **CHUẨN-MỀM**: match subject → component (`figma_match` + tolerance `figma_size_tolerance = 0.15` trong guideline §6), normalize subject khi edge-map ủng hộ (tab đáy: chữ 28.5pt → nở đúng khối icon+label 48pt, flag `subject_normalized:nav_item`), lề theo spacing scale, `ring_radius_px` = radius component × scale (compose dùng nếu có). Lệch design-vs-app → tin ảnh thật + flag `figma_mismatch`. **Verify: harness 18/18 giữ vững; đối chiếu 5 phần tử đều ≤6% vs spec (nút 0–0.9%, chip 3.1%, input 6.1%, tab 0%); soft-fallback `--ui-metrics none` = hành vi cũ nguyên vẹn.** Screens đã lấy mẫu: 2 màn Tra cứu + 1 màn Home full (id trong `_meta.screens_sampled` — design đổi thì chạy lại extractor).
- **VÒNG 3 (31/07, từ 4 góp ý soi mắt của LuongTD — "chủ thể trọn nghĩa + lề cân"):** Codex sửa `callout_detect.py` (chỉ file này): (1) **vệ tinh gộp vào chủ thể** — tick verified/badge/chấm đỏ dính sát (≤~8pt) được merge, flag `satellite_merged:<n>` (crop 日語 giờ trọn tick xanh); (2) **crop cấm chứa ≥2 phần tử ngang hàng** — word-box OCR ngoài anchor cũng là hàng xóm → clamp trước text lạ, flag `subject_clamped_by_word_neighbor` (crop "Chế độ AI" hết dính "Từ vựng"); (3) **căn tâm theo khối visual** icon∪label, flag `subject_centered_visual` (tab Cộng đồng hết lệch tâm, delta 0px); (4) **lề đối xứng per-axis** — 1 phía kẹp thì phía kia co theo, flag `crop_pad_symmetric_clamped` ("Yêu cầu thêm bài thi" lề trên/dưới 27.2/27.2px). Verify độc lập: harness 18/18 giữ vững, conf delta 0.0, soi mắt crop thật 4 case. LuongTD chấm nhận diện ~90% trước vòng này — 4 lỗi cuối đã xử.
- Còn mở: **5 tham số §9 + 2 tham số lề + tolerance Figma** (duyệt trên bản thử thật) + curate ảnh `app-ui/vi/` + chưa có ảnh `ja/`/`zh-TW/` (DETECT sẵn sàng, tessdata đủ) + `render_batch.py` chưa gọi callout (known gap, đường workflow agent là chính).
- Bộ thử: **harness 18 case ĐÃ COMMIT** `scripts/aso-screenshot/callout_detect_harness.py` (output đổ `tmp/aso-callout-acceptance/v3-crops/` — gitignored, tự tạo; gồm `crop_options.html` bảng soi crop). Artifacts e2e cũ (`v2/` gallery, `v4-integration/`) chỉ sống local máy LuongTD — máy khác tự tái tạo theo §8.

---

## 0.5 KIẾN TRÚC HIỆN TẠI (nguồn sự thật vận hành — sau 3 vòng build)

**Nguyên tắc:** callout OPT-IN per-frame (không khai → pipeline y cũ, zero chi phí) + AUTO-SELECT (rubric SKILL.md §Callout — user không cần chỉ phần tử). Mode BASIC khoá khe cả bộ (`callout_slot` cấp bộ) + ≤1 callout/frame.

**Chuỗi per-frame trong agent `aso-screenshot-builder` (CHỈ khi frame khai `callout`):**
```
[1.5 DETECT]   python scripts/aso-screenshot/callout_detect.py
                 --app-image <ảnh UI locale> --anchor-text '<json locale→text>' [--region-hint "x,y,w,h"]
                 --locale <l> [--ui-metrics <json>|none] [--brand-json <brand.json>]
                 --out-region <json> --debug-png <out_dir>/<stem>.callout_detect.png
               → {region, subject, confidence, method, flags, figma_match?, ring_radius_px?, pad_ratio_applied}
               Fallback: anchor miss → region_hint → region tay → fail: flag callout_detect_failed,
               frame VẪN render bình thường không callout (không chặn frame).
[compose + render như frame thường]
[3.5a PROBE]   python scripts/aso-screenshot/probe_frame_geometry.py --html <html> --width W --height H
                 --out <png>.geometry.json     (DOM-probe Playwright — screen/band/device rect THẬT,
                 cover cả 2 nhánh CSS-phone lẫn realistic bezel; KHÔNG còn công thức Python mô phỏng CSS)
[3.5b PLACE]   python scripts/aso-screenshot/callout_compose.py --frame-png <png> --app-image <ảnh UI>
                 --callout '<entry manifest đã merge region/confidence/method từ detect>'
                 --geometry-json <sidecar> --brand-json <brand.json> --mode basic|creative
                 [--slot-override left|right] --out <png> --report <out_dir>/<stem>.callout.json
               → breakout card khe bên + ring + connector + dim/vignette; report checks{} + flags[]
[flatten (Play) → validate → GATE-IMG đọc report, map AC-12: safe-zone/đè-ring = FAIL cả 2 mode;
 đè-band/connector-cắt-band/conf thấp/zoom thấp/multi-callout = BASIC FAIL / CREATIVE FLAG]
```

**Thuật toán DETECT tích luỹ qua 3 vòng:**
- *Tìm chữ:* OCR Tesseract đa biến thể tiền xử lý (gốc / autocontrast / invert / binarize / component-inner-crop — bắt được cả chữ trắng trên nút màu, chữ xám nhạt); match word-window fuzzy ≥0.8 (box = union CHỈ các từ khớp, không lấy cả line); CJK matcher riêng (ghép không space, confidence theo diện tích).
- *Nở ra chủ thể:* snap-to-component numpy/PIL (edge-map); **Figma priors chuẩn-mềm** — match subject → component trong `products/<MÃ>/product-info/figma-ui-metrics.json` (tolerance `figma_size_tolerance=0.15`), normalize khi edge ủng hộ (đáy màn khoá họ `nav_item` 48pt — icon+label), lệch quá → tin ảnh thật + flag `figma_mismatch`.
- *Trọn nghĩa + lề cân (vòng 3):* vệ tinh (tick/badge/chấm đỏ dính ≤~8pt) GỘP vào chủ thể; word-box lạ trong vùng lề = hàng xóm → clamp; căn tâm theo khối visual icon∪label; **lề đối xứng per-axis** (min 12% / max 45% cạnh ngắn subject, theo spacing scale Figma khi có; 1 phía kẹp → phía kia co theo).

**Flags chính (tra khi soi kết quả):** `anchor_ambiguous:<n>` (anchor trùng — producer nên kèm region_hint) · `ocr_variant:<v>` (biến thể nào bắt được chữ) · `snap_component|snap_expanded_to_ocr|snap_text_subject` (cách nở chủ thể) · `subject_normalized:<family>` / `figma_mismatch:<pct>` (Figma priors) · `satellite_merged:<n>` · `subject_clamped_by_word_neighbor` · `subject_centered_visual` · `crop_pad_clamped_by_neighbor/edge` · `crop_pad_symmetric_clamped` · `tessdata_missing:<locale>` · `callout_detect_failed` (degraded, frame vẫn chạy). PLACE: `callout_slot_tight` · `slot_flipped` · `zoom_capped_native:<x>` · `basic_ignored_override:callout_multi`.

**Tham số data-driven (đổi gu KHÔNG đụng code):** guideline §6 (`products/<MÃ>/product-info/aso-screenshot-guideline.md`, bảng `key = value`) → `resolve_brand_pack.py` → `brand.json.screenshot_layout.callout`: `max_width_ratio 0.38 · zoom_default 1.35 · ring_padding_ratio 0.02 · dim_opacity 0.35 · vignette 1 · connector_width_px 3 · slot_default auto · y_snap auto · max_per_frame_basic 1 · min_breakout_ratio 0.08 · snap_area_cap 6 · confidence_min 0.6 · zoom_min_effective 1.15 · crop_pad_min_ratio 0.12 · crop_pad_max_ratio 0.45 · figma_size_tolerance 0.15`.

**Figma UI metrics (thước đo, KHÔNG lấy nội dung):** `python scripts/aso-screenshot/figma_ui_metrics.py --file-key <key> --nodes "<id1,id2,...>" --out products/<MÃ>/product-info/figma-ui-metrics.json`. Token đọc từ file cục bộ `figma-token.local` trong `config/` (gitignored, không commit — hiện chỉ máy LuongTD); **JSON output ĐÃ COMMIT nên máy khác dùng số đo không cần token**. File design: `[Mazii re-brand] 02A.App Design_Handover (New)` key `Nk5L22h5xSC09Or0GeNXDw`; screens đã lấy mẫu trong `_meta.screens_sampled` (2 màn Tra cứu + 1 màn Home full — có bottom nav). Design đổi → chạy lại 1 lệnh. Quy đổi: px = pt × (rộng ảnh / base_frame_width_pt); detector tự ước scale @2x/@3x.

**File map thực tế (đã build):**
| File | Vai trò |
|---|---|
| `scripts/aso-screenshot/callout_detect.py` | DETECT (OCR đa biến thể + snap + Figma priors + vệ tinh/lề) |
| `scripts/aso-screenshot/probe_frame_geometry.py` | DOM-probe geometry sidecar `<png>.geometry.json` |
| `scripts/aso-screenshot/callout_compose.py` | PLACE breakout + ring + connector + dim; emit checks/flags cho GATE-IMG |
| `scripts/aso-screenshot/figma_ui_metrics.py` | Trích bảng số đo Figma → `figma-ui-metrics.json` |
| `scripts/aso-screenshot/callout_detect_harness.py` | **Thước đo hồi quy 18 case** — chạy sau MỌI lần sửa detector, kỳ vọng 18/18 |
| `scripts/aso-screenshot/resolve_brand_pack.py` | Parser guideline §6 → `screenshot_layout.callout` (+ `figma_size_tolerance`) |
| `scripts/aso-screenshot/build_review_gallery.py` | Gallery duyệt: tự nhặt `<stem>.callout_detect.png` + `<stem>.callout.json` → thumbnail debug + badge conf |
| `products/<MÃ>/product-info/figma-ui-metrics.json` | Bảng số đo design system (120+ component, spacing/radius scale) — COMMIT |
| `.claude/skills/designer-aso/SKILL.md` | Bước [2.5] CALLOUT-SELECT (AUTO-SELECT rubric §Callout) + [4.2] + AC-12 + degraded |
| `.claude/skills/designer-aso/templates/manifest.schema.json` | `$defs.calloutEntry` (anchor_text/region_hint/region/zoom/slot/y_snap) + set-level `callout_slot` |
| `.claude/workflows/aso-screenshot-fanout.js` + `.claude/agents/aso-screenshot-builder.md` | Wire chuỗi detect→probe→compose (điều kiện có callout) + result block `callout` |
| `references/frame-grammar.md` (z5) · `screenshot-storytelling.md` (role ưu tiên) | Bố cục + rubric chọn frame |

---

> **Các mục §1–§7 dưới đây là spec/bối cảnh TRƯỚC build (20/07) — giữ làm lịch sử quyết định.** Chỗ nào lệch với §0/§0.5 → §0/§0.5 thắng (3 điểm lệch chính đã liệt kê ở §0).

## 1. Callout hiện tại làm gì (điểm xuất phát)

**Script:** `scripts/aso-screenshot/callout_compose.py` (chạy SAU render, trên frame PNG đã dựng).

Luồng `composite_callout()`:
1. Nhận `--region x,y,w,h` (phân số 0–1 **trong ảnh app gốc**, nhập tay) + `--zoom` (mặc định 1.35) + `--glow-color` (mặc định `brand.colors.accent`).
2. `compute_geometry()` tính vị trí device-frame trong khung store (theo `band_h` + `store-spec.json`) → vùng `inner` (màn hình trong bezel) + hệ số `cover` (scale/offset của ảnh app).
3. `map_region_to_frame()` ánh xạ region (toạ độ ảnh gốc) → hộp trên frame đã render.
4. `blur_inner()` — **blur GaussianBlur cả vùng `inner`** (toàn bộ màn hình trong bezel).
5. `make_card()` — crop vùng region từ ảnh gốc (sắc) → resize ×zoom → viền trắng + bo góc.
6. Ghép: shadow mềm + glow (accent) + card, đặt **tại tâm vùng nguồn** (`mapped.center`), `clamp_axis()` kẹp cho cách mép ≥3%. Lệch kẹp >5% → warning `large_clamp_shift`.

**Manifest field** (`templates/manifest.schema.json`, per frame):
```json
"callout": { "region": [x,y,w,h] (0-1), "zoom": 1.35, "glow_color": "#hex|null" }
```
- **1 callout/frame** (object đơn, không phải array).
- `decor.type=callout` (chip chữ) đã **DEPRECATED** cho mục đích zoom UI thật — dùng field `callout`.

**Guideline §6** (`products/<MÃ>/product-info/aso-screenshot-guideline.md`): callout = crop vùng THẬT + phóng tại chỗ + blur quanh + viền trắng + glow accent; KHÔNG phải chip chữ trôi nổi; vị trí tính bằng geometry (không dò pixel bằng mắt); zoom 1.3–1.4×.

---

## 2. Hai vấn đề cần sửa (LuongTD nêu 20/07)

1. **Khoanh UI thiếu chính xác.** `region` là 4 số nhập tay áng chừng → cắt cụt phần tử hoặc dư nền. Nặng hơn: **cùng một bộ số áp cho ảnh nhiều locale** (`app-ui/ja/`, `vi/`, `zh-TW/`…) mà cùng tính năng nằm ở toạ độ khác nhau → callout **lệch chỗ ở bản dịch**.
2. **Bố cục hỗn loạn.** (a) Card đè lên chính vùng nó phóng to → mất ngữ cảnh; (b) blur cả màn → mất giá trị "show app thật", nhìn như app bị mờ; (c) vị trí thả theo tâm vùng nguồn + kẹp mép → mỗi frame một chỗ, không ăn với band caption, có thể chạm bezel.

---

## 3. Hướng đã chốt — tách 2 tầng: DETECT + PLACE

### 3A. DETECT — khoanh đúng vùng UI (giải vấn đề 1)

Thay "nhập region tay" bằng **định danh theo nội dung**, tận dụng hạ tầng **đã có sẵn trong repo** (Tesseract portable + PIL — zero-setup, không phát sinh cài cho người pull về):

1. Producer khai callout bằng **tên phần tử** = chữ hiển thị trên nút/thẻ đó, **theo từng locale** (vd `{"anchor_text": {"ja": "検索", "vi": "Tra cứu", "en": "Search"}}`). Có thể kèm `region_hint` (region tay áng chừng) để thu hẹp vùng OCR.
2. **Tesseract OCR** tìm bounding-box của chuỗi đó trên ảnh app gốc (dùng lang theo locale: `jpn`, `vie`, `eng`, `chi_tra`).
3. **CV snap-to-component** (OpenCV hoặc PIL thuần: edge + vùng fill đồng màu + rounded-rect) **nở ô chữ ra khối UI trọn vẹn** (thẻ/row/nút bao quanh) + padding cố định theo tỉ lệ. Tránh crop sát mỗi chữ.
4. Xuất **ảnh debug khoanh hộp** (vẽ box detect lên ảnh gốc) + `confidence` → nhúng vào review gallery cho LuongTD **duyệt trước** bước render/composite nặng.
5. **Fallback chain:** anchor_text miss → dùng `region_hint` → không có hint → dùng `region` tay như cũ. Confidence thấp → flag, không tự tin dùng.

> Lợi ích: crop bám mép thật, **tự đúng mọi locale** (tìm theo chữ, không theo toạ độ cứng), bỏ việc căn số bằng mắt.

**Cân nhắc kỹ thuật:** KHÔNG dùng model ML nặng (screen-recognition) — vi phạm zero-setup (tải model lớn). Ưu tiên OCR + CV cổ điển. Nếu CV snap không đủ ổn với UI nhiều text → giữ mức "OCR box + padding cố định" làm sàn, coi snap-to-component là lớp cải thiện.

### 3B. PLACE — breakout card khe bên (giải vấn đề 2)

**Kiểu đã chốt:** card zoom **tràn nửa ra ngoài bezel ở khe cùng phía** với phần tử nguồn; nối bằng đường dẫn mảnh tới **vòng highlight** trên phần tử; **UI giữ sắc**, chỉ **dim + vignette nhẹ** phần ngoài vòng (bỏ hẳn blur toàn màn hiện tại).

Tham số đã chốt (mặc định — đổi được):
| Tham số | Giá trị mặc định | Ghi chú |
|---|---|---|
| Chọn khe | **cùng phía nguồn** (nguồn nửa trái → khe trái; nửa phải → khe phải) | đường dẫn ngắn nhất, không cắt ngang UI |
| Khoá khe ở BASIC | 1 bên cố định cho cả bộ (bên có nhiều nguồn nhất) | đồng đều; CREATIVE tự do per-frame |
| Snap vị trí y | hít vào 1 trong **3 mức cố định** (trên/giữa/dưới) | tránh mỗi frame một chỗ |
| `callout_max_width_ratio` | **0.38** × bề rộng frame | nửa card tràn ra ngoài bezel |
| Safe-zone | card **không chạm mép frame ≥5%** | INVARIANT cả 2 mode |
| Zoom | 1.3–1.4×, **chặn trần theo độ phân giải ảnh** | không upscale > native (chống mờ) |
| Highlight | vòng bo quanh phần tử, **bo góc khớp radius UI** | thay việc blur cả màn |
| Nền ngoài vòng | **dim + vignette nhẹ** (không blur toàn bộ) | giữ "app thật" đọc được |
| Đường dẫn | mảnh 2–3px màu `accent` + notch ở card | đọc rõ "zoom của CHỖ KIA" |
| Số callout | BASIC **tối đa 1/frame**; CREATIVE nhiều | theo trục MODE |

---

## 4. Thay đổi cụ thể theo file (khi build)

| File | Thay đổi |
|---|---|
| `scripts/aso-screenshot/callout_detect.py` **(MỚI)** | DETECT: `--app-image --anchor-text <json locale→text> [--region-hint] --locale --out-region <json> --debug-png <png>`. Chạy Tesseract + CV snap → in `{region[4], confidence, method}` + ảnh debug. Fallback về region-hint/region tay. |
| `scripts/aso-screenshot/callout_compose.py` **(SỬA LỚN)** | PLACE: bỏ `blur_inner` toàn màn → dim+vignette ngoài ring; thêm chọn khe cùng-phía + snap y 3 mức + breakout ngoài bezel + ring highlight + connector; đọc tham số từ `brand.json.screenshot_layout.callout`; enforce safe-zone; trần zoom theo res. Giữ `compute_geometry`/`map_region_to_frame` (tái dùng). |
| `templates/manifest.schema.json` | Field `callout`: thêm `anchor_text` (object locale→string), `region_hint` (giữ `region` làm fallback), `slot` (auto\|left\|right, mặc định auto), `y_snap` (top\|mid\|bottom\|auto). Cho phép `callout` là **array** khi mode=creative (giữ tương thích object đơn cho basic). |
| `products/<MÃ>/product-info/aso-screenshot-guideline.md` §6 | Viết lại §6 theo cơ chế breakout + DETECT; thêm bảng tham số callout (nguồn số liệu cho brand.json). |
| `scripts/aso-screenshot/resolve_brand_pack.py` | Đọc §6 → thêm khối `screenshot_layout.callout` vào `brand.json`. |
| `scripts/aso-screenshot/validate_store_image.py` **(hoặc GATE-IMG trong skill)** | Thêm kiểm chồng lấn callout (xem §7). |
| `.claude/skills/designer-aso/SKILL.md` + `references/frame-grammar.md` | Cập nhật mô tả callout (breakout + DETECT + gate). Frame-grammar z4 DECOR: nêu callout breakout + ring. |
| `.claude/skills/designer-aso/references/screenshot-storytelling.md` | (tùy) role nào nên dùng callout (differentiation/depth). |

**Vùng ghi cho Codex:** `scripts/aso-screenshot/**` + `products/<MÃ>/product-info/aso-screenshot-guideline.md`. Skill/agent/workflow `.claude/**` = Claude tự sửa (không giao Codex).

---

## 5. brand.json — khối data-driven mới (đọc từ guideline §6)

```json
"screenshot_layout": {
  "callout": {
    "max_width_ratio": 0.38,
    "zoom_default": 1.35,
    "ring_padding_ratio": 0.02,
    "dim_opacity": 0.35,
    "vignette": true,
    "connector_width_px": 3,
    "slot_default": "auto",
    "y_snap_levels": ["top", "mid", "bottom"],
    "max_per_frame_basic": 1
  }
}
```
Sửa gu về sau = sửa guideline §6 → resolve lại, **không đụng code** (đúng nếp `band_h`/font-size).

---

## 6. GATE-IMG — kiểm chồng lấn callout (chống hỗn loạn bằng cơ chế)

Thêm các assert (trên ảnh cuối có callout):
- Card **không đè caption band**.
- Card **không che vòng highlight** / phần tử nguồn.
- Card + breakout **không tràn safe-zone ≥5%** mép frame.
- Đường dẫn **không cắt qua chữ headline**.
- Ảnh debug detect có `confidence ≥ ngưỡng` (nếu dùng DETECT).

**Verdict:** FAIL ở **BASIC**, FLAG ở **CREATIVE** (đúng phân loại AC-8/AC-10). Ring/connector/safe-zone = kiểm cứng cả 2 mode phần safe-zone vật lý.

---

## 7. Codex task-contract (paste vào codex MCP — sandbox `danger-full-access`)

```
objective: Nâng cấp callout cho designer-aso — tách DETECT (khoanh đúng UI) + PLACE (breakout card khe bên).
context: đọc scripts/aso-screenshot/callout_compose.py (logic hiện tại), aso_utils.py, templates/store-spec.json,
         products/<MÃ>/product-info/aso-screenshot-guideline.md §6, và HANDOFF-callout.md §3-§6 (spec + tham số đã chốt).
deliverables:
 1) callout_detect.py (MỚI): dùng Tesseract (tools/bin portable, langs jpn/vie/eng/chi_tra) + OpenCV/PIL.
    CLI: --app-image <png> --anchor-text '<json locale→text>' [--region-hint "x,y,w,h"] --locale <l>
         --out-region <json> --debug-png <png>. In {region:[x,y,w,h] 0-1, confidence, method}.
    Fallback: anchor miss → region-hint → lỗi rõ nếu cả hai vắng. Vẽ box detect lên debug-png.
 2) callout_compose.py (SỬA): 
    - Bỏ blur_inner toàn màn → dim (dim_opacity) + vignette phần ngoài ring; ring bo góc khớp UI.
    - Chọn khe cùng-phía nguồn (slot auto|left|right), snap y vào 3 mức (top/mid/bottom), breakout nửa card ngoài bezel.
    - Connector mảnh (connector_width_px) màu accent + notch nối card↔ring.
    - Kích thước card = max_width_ratio × frame_w; zoom chặn trần theo res ảnh gốc (không upscale).
    - Enforce card+breakout cách mép frame ≥5% (safe-zone). Trả warnings có cấu trúc.
    - Đọc mọi tham số từ brand.json screenshot_layout.callout (KHÔNG hardcode).
 3) resolve_brand_pack.py (SỬA): parse §6 guideline → ghi screenshot_layout.callout (xem HANDOFF §5).
 4) validate_store_image.py (SỬA) hoặc trả cờ để skill gate: kiểm chồng lấn callout (HANDOFF §6).
 5) Cập nhật guideline §6 (breakout + DETECT + bảng tham số) và scripts/aso-screenshot/README.md.
allowed_write_paths: scripts/aso-screenshot/**, products/<MÃ>/product-info/aso-screenshot-guideline.md
constraints: product-agnostic (không literal brand/hex/app trong code — đọc brand.json); zero-setup (chỉ deps đã có:
             Pillow + Tesseract portable; nếu cần OpenCV → thêm vào requirements.txt và verify setup.py tự cài);
             cross-platform (UTF-8 stdout trên Windows); KHÔNG sửa .claude/**.
acceptance:
 - DETECT: 1 ảnh UI thật (app-ui/) + anchor_text "Tra cứu"/"検索" → region bám khối nút, confidence>0.6, debug-png đúng box; đổi locale ja/vi cùng feature → 2 region khác nhau, mỗi cái đúng vị trí.
 - PLACE: render 1 frame + callout → card ở khe cùng phía, tràn nửa ngoài bezel, UI vẫn sắc (không blur toàn màn), có ring+connector, cách mép ≥5%.
 - GATE: 1 case cố tình để card đè band → validate FAIL (basic).
 - Chạy lại được bằng Claude (CLI rõ, deps khai trong requirements.txt).
report: bản đồ năng lực (chạy được/chặn-vì/chưa-thử) + liệt kê tool đang có, nếu vướng.
```

---

## 8. Cách tiếp tục trên MÁY KHÁC (build ĐÃ XONG — đây là cách vận hành + việc còn lại)

1. `git pull` nhánh `luongtd` → `python setup.py` (tự cài deps Python + Tesseract portable + tessdata vie/eng/jpn/chi_tra + Playwright Chromium — zero-setup).
2. **Smoke-test detector (2-3 phút):** `python scripts/aso-screenshot/callout_detect_harness.py` → kỳ vọng `summary: 18/18 OK`; mở `crop_options.html` trong `tmp/aso-callout-acceptance/v3-crops/` (harness tự sinh lúc chạy, không commit) soi crop từng case (ảnh ngữ cảnh + khung chọn + crop thật + confidence).
3. **Chạy callout trong bộ screenshot thật:** dùng skill `designer-aso` như thường — brief có yêu cầu callout ("nhấn mạnh tính năng X" / "làm callout") → orchestrator AUTO-SELECT ([2.5]) → workflow fan-out tự chạy chuỗi §0.5. Chạy tay 1 frame lẻ: 3 lệnh DETECT → PROBE → PLACE trong §0.5 (nhớ merge output detect vào entry `--callout` trước khi compose).
4. **Sửa detector về sau:** BẮT BUỘC chạy lại harness (bước 2) sau mọi thay đổi — 18/18 là điều kiện đỏ; thêm case mới vào `CASES` trong harness khi gặp pattern mới.
5. **Design Figma đổi:** máy có token (file cục bộ `figma-token.local` trong `config/`, không commit) chạy lại lệnh extractor ở §0.5 rồi commit `figma-ui-metrics.json`; máy không token vẫn dùng JSON cũ bình thường.
6. **Việc còn lại (theo thứ tự tự nhiên):**
   - [ ] Bộ thử END-TO-END cuối với detector hoàn chỉnh → gallery cho LuongTD **duyệt visual + chốt 7 tham số §9** (đổi = sửa guideline §6 → resolve lại).
   - [ ] Curate `app-ui/vi/` (27 file naming cũ, 1 ảnh dính annotation đỏ trong ảnh gốc — thay khi làm bộ chính thức) theo `intake-ui-assets.md`; bổ sung ảnh `ja/`, `zh-TW/` khi có (DETECT sẵn sàng, tessdata đủ).
   - [ ] (Tuỳ) wire callout vào `render_batch.py` (đường chạy không-workflow — hiện known gap, đường workflow agent là chính).

---

## 9. Tham số còn để mở (đã build với mặc định — duyệt trên bản thử `review_gallery.html` sinh trong `tmp/aso-callout-acceptance/v2/`, không commit, đổi = sửa guideline §6 rồi resolve lại, KHÔNG đụng code)
- [ ] Bên khe mặc định khi BASIC (đang: bên có nhiều nguồn nhất, orchestrator chốt `callout_slot`).
- [ ] `max_width_ratio` (đang 0.38) — to/nhỏ hơn?
- [ ] `dim_opacity` (đang 0.35) — đậm/nhạt?
- [ ] Có cho **≥2 callout/frame ở BASIC** không (đang: không, chỉ CREATIVE)?
- [ ] Ngưỡng `confidence_min` của DETECT (đang 0.6 — sau DETECT v2 cả 18 case đạt 0.75–0.97).
- [ ] `crop_pad_min_ratio` (đang 0.12) — lề thở tối thiểu quanh chủ thể.
- [ ] `crop_pad_max_ratio` (đang 0.45) — trần nở lề (trần thực tế vẫn dừng trước hàng xóm/mép màn).

## 10. Pointers
- Handoff nền: `.claude/skills/designer-aso/HANDOFF.md`
- Scripts callout (đầy đủ ở bảng §0.5): `callout_detect.py` · `probe_frame_geometry.py` · `callout_compose.py` · `figma_ui_metrics.py` · `callout_detect_harness.py` (thước đo hồi quy) · utils `aso_utils.py` · docs `scripts/aso-screenshot/README.md`
- Số đo design system: `products/<MÃ>/product-info/figma-ui-metrics.json` (+ token Figma: file cục bộ `figma-token.local` trong `config/`, không commit, máy LuongTD)
- Guideline (nguồn tham số): `products/<MÃ>/product-info/aso-screenshot-guideline.md` §6
- Bố cục: `references/frame-grammar.md` (z5 CALLOUT) · Intake ảnh UI: `references/intake-ui-assets.md` · Rubric chọn frame: `references/screenshot-storytelling.md`
- Phân vai Claude↔Codex + task-contract: `AGENTS.md` §6, §7.5
- Skill liên quan: `ua-aso-specialist` Mode B (nguồn brief), `art-director`/`brand-auditor` (gate), `the-dreamer` (creative).
