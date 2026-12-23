# Creative Direction — CREATIVE mode (sáng tạo, tự do)

> Reference cho **designer-aso** khi `manifest.mode = creative` (chỉ nạp ở mode này). Bao gồm CẢ HAI dạng tự do: (a) **multi-concept A/B** — sinh nhiều BỘ khác biệt để A/B; (b) **freeform per-frame** — 1 bộ mà từng frame có thể khác band_h/device_style/layout/`font_scale`/nền (AC-8/AC-10 chỉ advisory). PHƯƠNG PHÁP — không chứa data brand. (Tên cũ: "Mode 2/Concept" = **Creative**; "Mode 1/Template" = **Basic**.)

---

## Vì sao có Creative mode

**Basic** (Template) ra bộ ảnh đồng đều store-safe, nhanh — engine ép uniformity (device/font/band/layout cùng size cả bộ). Nhưng "cái đẹp / sáng tạo" không nên chỉ là điền chữ vào 1 khuôn. **Creative** chạy **creative-direction phase** trước render và cho phép tự do per-frame:
- **Multi-concept A/B:** sinh 2–3 **hướng visual khác biệt thật** (story angle + emotional tone + visual hook + màu nhấn + caption angle khác nhau) → render mỗi hướng → user chọn / A/B.
- **Freeform trong 1 bộ:** honor per-frame `band_h`/`device_style`/`layout`/`font_scale`/`highlight_color`/nền — biến thiên có chủ ý (AC-8/AC-10 chỉ FLAG, không FAIL).
- **INVARIANT vẫn giữ:** store hard-spec (px/format/alpha), chữ có dấu, brand-safety, thumbnail-readable, ngưỡng đọc-được, font trong brand pack — Creative KHÔNG nới các thứ này.

## Nguồn thẩm mỹ (5 lớp)

1. **Art-direction brand pack** — Brand DNA (mascot あ đỏ, radial sunburst, typography hero, CTA pill, palette) + archetype motif; màu = key color campaign (store: evergreen xanh/pastel) — đọc `ai-image-gen-reference-spec.md` §1 (mô hình 3 lớp). Brand DNA giữ mọi concept on-brand bất kể key color.
2. **Reference scan đối thủ** — `fetch_itunes.py`/`fetch_playstore.py` trên đối thủ cùng category/market → đọc pattern visual (màu dominant, urgency signal, hero element, có mascot không, typography tone) → tìm **khoảng trắng khác biệt** (làm khác đám đông).
3. **the-dreamer** (divergent) — sinh concept khác biệt. Sub-mode hợp:
   - `campaign-concept` → Big Idea / story angle cho cả bộ 8 screenshot.
   - `copy-hook` → caption angle / headline ≤ 15 từ, nhiều emotional state khác nhau.
   - `content-angle` → góc tiếp cận mới khi concept cũ fatigue.
   Force ≥5 raw options ≥3 hướng khác nhau (qua JTBD reframe / assumption reversal / analogical / white-space / first-principles). Beat "30s easy answer".
4. **Claude author HTML/CSS bespoke per concept** — KHÔNG copy-paste template: mỗi concept đổi layout (band top/bottom, full-bleed vs split), màu CTA/accent (trong palette), typography hierarchy, spacing theo tone. Đây là "design thật".
5. **AI gen nền nghệ thuật (tùy chọn)** — khi concept cần nền 3D/lễ hội: prompt nền riêng per concept (method từ `ai-image-gen-reference-spec.md` + `designer/references/method-prompt-building.md`), gate màu/tông trước composite. Chữ/UI KHÔNG bao giờ giao AI.

## Quy trình Mode 2

```
A. DIVERGE
   A.1 Reference scan đối thủ (fetch_itunes/fetch_playstore) → pattern + khoảng trắng.
   A.2 the-dreamer → ≥5 concept (story angle / visual hook / caption angle) khác biệt.
   A.3 Tự lọc concept (tương phản story/tone/hook, brand-safe) → chốt 2–3 concept promising.
B. AUTHOR (per concept)
   - Story angle + emotional tone + visual hook + màu nhấn (trong palette) + caption angle.
   - Claude viết HTML/CSS bespoke (layout/typography/spacing riêng) + (tùy) prompt nền AI.
C. RENDER (per concept) → frame_compose + render_html → PNG (qua các gate như Mode 1).
D. TASTE GATE → brand-auditor Mode C trên các bộ → loại bộ off-brand.
E. USER CHOICE → trình 2–3 bộ; user chọn 1 / chỉnh / hybrid → Finalize winner.
```

## Guardrail (sáng tạo KHÔNG đánh đổi rigor)
- Mọi concept vẫn qua đủ AC (chữ có dấu, hex brand, px store, thumbnail-readable, brand-safety).
- Concept khác biệt = **story/tone/hook khác**, KHÔNG phải "đổi màu nền". Test: user đọc 2 concept thấy 2 cảm xúc khác nhau, không phải "same same".
- The Evil KHÔNG tự chạy (chỉ khi user gọi trực tiếp) — task sáng tạo chỉ cần art-director chấm thẩm mỹ (Leader 22/10/2026, xem `creative-showcase-playbook.md`).
- Đối thủ làm gì → để **khác biệt** (white-space), KHÔNG để bắt chước.
