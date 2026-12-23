# Designer-ASO — Handoff triển khai

> **Loại:** Handoff kỹ thuật | **Cập nhật:** 26/06/2026 | **Nguồn:** LuongTD (Leader MKT) + Claude+Codex
> Tài liệu bàn giao để tiếp tục triển khai skill `designer-aso` (render Screenshot ASO). Đọc file này là nắm: đã làm gì, chạy thế nào, hợp đồng dữ liệu, và Phase 2/3 còn lại (có sẵn task contract để giao Codex).

---

## 0. TL;DR — trạng thái

- **Phase 1 (MVP render) ĐÃ XONG + VERIFY chạy thật.** Biến screenshot brief → bộ PNG đúng spec store.
- **Engine:** HTML/CSS + `scripts/render_html.py` (Playwright, offline, no-key). AI gen chỉ dành cho lớp nền (Phase 2, tùy chọn). Chữ/UI KHÔNG bao giờ giao AI.
- **Đã verify:** Apple iPhone 6.9" (1290×2796) + Google Play phone (1080×1920, no-alpha) render PASS validate; tiếng Việt có dấu + chữ Nhật (MPLUS) sắc nét; **product-agnostic** (đổi brand pack → output đổi, không sửa skill).
- **Pending:** Phase 2 (Concept mode + đa locale + A/B + batch CPP/listing), Phase 3 (web localhost duyệt + đẩy Drive + chỉnh field ASO + Upload).
- **Cần user cấp:** ảnh chụp UI app thật → `products/<MÃ>/product-info/app-ui/`. Thiếu → chỉ ra layout-proof (placeholder ô xám).
- **CHƯA commit** (giữ rule). Bản preview demo nằm ở `scratchpad/designer-aso-preview/` (gitignored, không phải Finalized).

---

## 1. Kiến trúc

```
ua-aso-specialist  Mode A (audit) → Mode B (BRIEF chữ: vai trò frame, caption, mô tả màn hình, layout, màu)
   └─→ designer-aso (RENDER ảnh)   ◄── skill này
                 skill (orchestrator)
                   → resolve_brand_pack.py → brand.json (product-agnostic)
                   → dựng manifest (theo brief)
                   → workflow aso-screenshot-fanout.js  (fan-out per frame×locale×variant)
                        → agent aso-screenshot-builder (1 ảnh/đơn vị):
                             frame_compose.py → render_html.py → flatten_play.py(Play) → validate_store_image.py → tự soi ảnh
                   → GATE-IMG + USER duyệt → Finalized/aso/...
```

**3 trụ thiết kế (trả lời 3 câu hỏi gốc của anh):**
1. **Product-agnostic:** mọi token brand (màu/font/app_slug/market/style/voice) đọc từ **brand pack** (`products/<MÃ>/product-info/` + `knowledge-base/brand/`) qua `resolve_brand_pack.py` → `brand.json`. SKILL/agent/template/script **không chứa literal brand**. Đổi sản phẩm = trỏ brand pack khác (hoặc thêm `products/<MÃ>/product-info/brand-tokens.json` để override). Store dims tách riêng ở `templates/store-spec.json` (policy nền tảng, không phải brand).
2. **Mô hình agents:** đúng pattern project (orchestrator → workflow fan-out → subagent), giống `ua-specialist-fanout.js`.
3. **Thẩm mỹ/sáng tạo:** Mode 1 Template (nhanh, nhất quán) vs Mode 2 Concept (creative-direction: reference scan đối thủ + the-dreamer + Claude author HTML bespoke + brand-auditor taste gate). Xem `references/creative-direction.md`.

---

## 2. Bản đồ file

### Claude viết — `.claude/` (Claude-only, KHÔNG để Codex sửa)
| File | Vai trò |
|------|---------|
| `.claude/skills/designer-aso/SKILL.md` | Orchestrator: Bước 0 context, Input Gate, 2 mode, pipeline 9 bước, 7 AC, degraded modes |
| `.claude/skills/designer-aso/references/store-spec.md` | Spec người đọc (kích thước/format/count/auto-scale) |
| `.claude/skills/designer-aso/references/frame-grammar.md` | Bố cục frame + **CONTRACT template ↔ frame_compose** (CSS vars + placeholder) |
| `.claude/skills/designer-aso/references/caption-localization.md` | Viết lại caption + giãn chữ + font theo locale |
| `.claude/skills/designer-aso/references/intake-ui-assets.md` | Nguồn ảnh UI + folder quy ước + 3 fallback |
| `.claude/skills/designer-aso/references/creative-direction.md` | Quy trình Mode 2 (5 nguồn thẩm mỹ) |
| `.claude/skills/designer-aso/templates/frame.html.tmpl` | Skeleton HTML (đủ `{{PLACEHOLDER}}`) |
| `.claude/skills/designer-aso/templates/frame.css` | Layout dùng `var(--...)`, không literal brand |
| `.claude/skills/designer-aso/templates/manifest.schema.json` | Schema 1 bộ (store×device×locale×variant + frames) |
| `.claude/skills/designer-aso/templates/store-spec.json` | **MÁY đọc**: dims/format/alpha/count per store+device (scripts đọc file này) |
| `.claude/agents/aso-screenshot-builder.md` | Fan-out unit: dựng 1 frame×locale×variant |
| `.claude/workflows/aso-screenshot-fanout.js` | Workflow fan-out (parallel per frame), JS syntax đã check OK |

### Codex build — `scripts/aso-screenshot/`
| File | CLI / vai trò |
|------|---------------|
| `resolve_brand_pack.py` | `--out brand.json [--brand-pack products/<MÃ>/product-info] [--kb knowledge-base/brand]` → parse brand pack → brand.json. Override bằng `products/<MÃ>/product-info/brand-tokens.json` nếu có. |
| `frame_compose.py` | `--brand-json --template-dir --store --device --locale --style --frame <json> --ui-dir --out-html [--placeholder-ok]` → fill template, auto-scale font, resolve ảnh UI → HTML. In JSON {html_path, width, height, headline_size, caption_overflow, app_status, font_headline}. |
| `render_batch.py` | `--manifest --brand-json --template-dir [--ui-dir] --out-dir [--scratch] [--validate] [--no-flatten]` → driver chạy nguyên manifest (compose→render_html→flatten Play→validate). |
| `validate_store_image.py` | `--in <png> --store --device [--report json]` → kiểm px/format/alpha/ratio. Exit 0/1. |
| `flatten_play.py` | `--in --out [--jpeg] [--bg "#FFFFFF"]` → bỏ alpha cho Play. |
| `aso_utils.py` | helper dùng chung. |
| `README.md` | index CLI + ví dụ. |

### Tái dùng nguyên trạng (KHÔNG sửa)
- `scripts/render_html.py` — engine render (Playwright). `device_scale_factor=1` → CSS px = px ảnh.
- `products/<MÃ>/product-info/brand-assets/fonts/` (Neulis, MPLUS, Montserrat).
- `.claude/skills/ua-aso-specialist/scripts/fetch_itunes.py` / `fetch_playstore.py` — fallback lấy ảnh store hiện tại (xem Gotcha §8).

### Thay đổi khác
- `requirements.txt`: thêm `Pillow`.
- `products/<MÃ>/product-info/app-ui/README.md` + `app-ui/shared/.gitkeep` — folder ảnh UI (anh cấp).

---

## 3. Cách chạy (Phase 1)

```bash
# 0. (lần đầu / khi đổi brand) resolve brand pack → brand.json
python scripts/aso-screenshot/resolve_brand_pack.py --out <scratch>/brand.json

# 1. Dựng manifest theo templates/manifest.schema.json (1 file / store×device×locale×variant)
#    (xem ví dụ trong scratchpad/designer-aso-preview/manifest_vn_story.json)

# 2. Render cả bộ + validate
python scripts/aso-screenshot/render_batch.py \
  --manifest <manifest.json> \
  --brand-json <scratch>/brand.json \
  --template-dir .claude/skills/designer-aso/templates \
  --out-dir <out_dir> --scratch <scratch> --validate
```

- Qua **skill**: nói _"tạo screenshot ASO cho [market] trên [App Store/Play] từ brief [path]"_ → skill chạy cả pipeline + trình duyệt.
- Qua **workflow** (đa frame/locale/variant): `Workflow({ scriptPath: '.claude/workflows/aso-screenshot-fanout.js', args: { manifests:[...], brand_json_path, template_dir, ui_dir, out_dir, scratch_dir, requested_by } })`.
- **Setup:** `python setup.py` đảm bảo Playwright Chromium + Pillow. Render khổ lớn (2796/2752px) ~vài giây/ảnh; batch lớn nên chạy tuần tự + cảnh báo thời gian.

---

## 4. Hợp đồng dữ liệu (để 2 phía script + template khớp)

- **brand.json** (output resolve_brand_pack, input frame_compose): xem schema đầy đủ trong `scripts/aso-screenshot/README.md` + comment trong `resolve_brand_pack.py`. Khối chính: `app{name,slug}`, `markets[]`, `locales{}`, `colors{}`, `styles{A,B}`, `fonts{headline,headline_cjk,body}`, `mascot_dir`.
- **manifest** (input frame_compose/render_batch): `templates/manifest.schema.json`. Per frame: `order, role(hook|clarity|differentiation|depth|transformation|trust|action), headline (\n + [[accent]]…[[/accent]]), subcaption, app_image (logical name|null), layout, band_pos, band_h, device_style, bg_ai, decor[]`.
- **store-spec.json** (dims/format/alpha/count): `templates/store-spec.json`. **Đồng bộ với `references/store-spec.md` khi đổi.**
- **template CSS-var contract**: `references/frame-grammar.md` mục "Contract template ↔ frame_compose" + comment đầu `templates/frame.css` và `frame.html.tmpl`.

---

## 5. Đã verify (Phase 1)

| Test | Kết quả |
|------|---------|
| Apple iphone69 vi (2 frame) | 1290×2796 RGB, validate PASS |
| Play phone ja (1 frame) | 1080×1920 RGB **no-alpha**, validate PASS |
| Tiếng Việt có dấu | Sắc nét, accent hồng đúng ("siêu nhanh", "luyện JLPT") |
| Chữ Nhật (ja) | "日本語を楽しく学ぶ" đúng, font MPLUS, không tofu |
| Màu brand | Nền xanh `#1371E2` (B) / vàng `#FFB700` (A) khớp hex |
| Product-agnostic | brand-tokens giả (slug=acme, primary=#114488) → tên file + màu đổi, không sửa script |
| Workflow JS | `node --check` OK |

Preview demo (placeholder UI): `scratchpad/designer-aso-preview/out/` — bộ 3 frame VN + mẫu Play JP.

---

## 6. Dependency anh cần cấp
**Ảnh chụp UI app thật** → `products/<MÃ>/product-info/app-ui/<locale>|shared/<name>.png` (PNG, độ phân giải ≥ app-zone px, tỉ lệ gần khung). Manifest tham chiếu tên logic (vd `search-voice.png`); resolve theo `app-ui/<locale>/<name>` → fallback `app-ui/shared/<name>`. Thiếu → placeholder, **KHÔNG xuất Finalized**.

---

## 7. PHASE 2 — Concept mode + đa locale + A/B + batch

### 2.1 Việc Claude (skill)
- Bật **Mode 2** trong SKILL.md flow (đã mô tả, chỉ cần kích hoạt khi user xin "nhiều hướng"). Chạy creative-direction (`references/creative-direction.md`): reference scan đối thủ → the-dreamer ≥5 concept → 2–3 concept → author HTML bespoke per concept → brand-auditor Mode C taste gate.
- Đa locale: 1 brief → render nhiều locale (đổi caption + font CJK). A/B variant: thêm trường `variant` trong manifest, render song song.

### 2.2 Việc Codex (task contract sẵn — paste vào codex MCP, sandbox danger-full-access)
```
objective: Bổ sung Phase 2 cho scripts/aso-screenshot/.
deliverables:
 1) parse_brief.py — đọc brief .md của ua-aso-specialist Mode B (mục Screenshot: order/role/caption/màn hình/màu)
    → xuất manifest.json theo templates/manifest.schema.json. CLI: --brief <md> --store --device --locale[,locale...] --variant[,...] --out <manifest|dir>. Heuristic parse + để Claude review manifest.
 2) batch_runner.py (hoặc mở rộng render_batch) — nhận NHIỀU manifest (đa locale × variant) → gọi render_batch mỗi cái, gom report. CLI: --manifests <dir|glob> ...
 3) (tùy chọn) gen_bg.py — wrapper gen nền nghệ thuật cho Mode 2: gọi mcp__codex-imagegen (key-free) / fallback scripts/gen_image.py; lưu nền vào scratch; frame manifest.bg_ai trỏ tới. KHÔNG gen chữ/mascot.
allowed_write_paths: scripts/aso-screenshot/**
acceptance: parse 1 brief thật (Reports/ASO/...) → manifest hợp lệ schema; render đa locale (vi+ja) ra đúng font; A/B 2 variant ra 2 bộ; (nếu gen_bg) 1 frame có nền AI + chữ overlay HTML sắc nét.
```
- Batch CPP (Apple ≤70) / Custom Store Listing (Play ≤50): mỗi biến thể = 1 manifest (style/caption/UI khác) → batch_runner. Đặt tên thư mục theo CPP/listing key.

---

## 8. PHASE 3 — Web localhost duyệt & publish (hướng của anh — PENDING)

> Anh muốn: gen → đẩy Drive (workspace) → web localhost trả preview → anh check + **chỉnh field ASO trên web** → bấm **Upload**.

### 8.1 Kiến trúc đề xuất (theo mẫu `scripts/banner/server.py`)
```
scripts/aso-screenshot/server.py  (localhost, Python stdlib http.server)
  ├─ GET  /            → UI: lưới preview các bộ screenshot (đọc từ out_dir / Drive)
  ├─ POST /render      → chạy render_batch với manifest hiện tại → trả ảnh
  ├─ POST /fields      → lưu field ASO per locale (title/subtitle/keywords/promo) vào aso_fields.json
  ├─ POST /push-drive  → đẩy bộ ảnh lên Google Drive qua google-workspace (preview/chia sẻ)
  └─ POST /upload      → (RỦI RO) upload store — mặc định DRY-RUN
```
- **Đẩy Drive:** dùng `google-workspace` MCP / `config/sa-workspace.json` (đã có). Tạo folder per đợt, trả link preview.
- **Field ASO trên web:** form per locale, lưu JSON; (Phase 3b) ghi thẳng metadata qua ASC/Play API.

### 8.2 Upload lên store (rủi ro cao — ghi store LIVE)
- MCP hiện có (`app-store-connect`, `play-console`) **KHÔNG có tool upload screenshot** → phải build mới (vùng `tools/` hoặc script + API).
- Apple: ASC API `appScreenshotSets` + `appScreenshots/{id}/fileUploads` (multipart + checksum + poll). Ưu tiên ghi **CPP/draft version**, KHÔNG ghi listing live trực tiếp.
- Google Play: Developer API `edits.images.upload` + `edits.commit` (commit = live ngay, không có review stage).
- **Bắt buộc:** DRY-RUN mặc định + gate xác nhận 2 bước + log rõ. Học pattern an toàn từ `ad-composer` (default PAUSED) và google-ads (creds chỉ máy LuongTD).

### 8.3 Quyết định còn mở (cần anh chốt trước khi build Phase 3)
- [ ] Web chỉ **preview + chỉnh field** (an toàn) hay làm luôn **Upload store** (rủi ro)?
- [ ] Upload ưu tiên **CPP/draft** hay listing chính?
- [ ] Field ASO trên web: chỉ screenshot, hay cả metadata (title/subtitle/keywords/desc)?
- [ ] Creds upload store: ASC key đã có (`config/AuthKey_GU2LH86M24.p8`); Play cần service account có quyền `androidpublisher` — xác nhận có chưa.

---

## 9. Gotchas / known issues
- **fetch_itunes.py / fetch_playstore.py:** (a) `fetch_playstore.py` cần `google-play-scraper` (chưa cài) cho fallback ảnh Android; (b) `fetch_itunes.py` lỗi encoding cp1252 trên Windows khi print JSON có ký tự lạ → chạy với `PYTHONUTF8=1 PYTHONIOENCODING=utf-8`; (c) **App Store KHÔNG expose screenshotUrls của Mazii qua iTunes API** (app khác có) → fallback #2 cho iOS qua iTunes API không lấy được ảnh Mazii → scrape trang `apps.apple.com` lấy URL `mzstatic` (xem `references/intake-ui-assets.md`); chỉ khi scrape cũng không ra mới dựa vào ảnh anh cấp.
- **resolve_brand_pack.py** có vài fallback nghiêng-Mazii (regex "neulis", alias "mazii blue", default font path). Đây là parser brand pack (degrade gracefully cho brand khác qua alias chung + brand-tokens.json override). Nếu nhân bản sang sản phẩm khác mà parse sai → tạo `products/<MÃ>/product-info/brand-tokens.json` override.
- **Apple 6.9" 2 size:** chấp nhận cả 1290×2796 (mặc định) và 1320×2868. `validate_store_image` nhận cả 2.
- **Play no-alpha:** Chromium screenshot ra PNG có alpha → bắt buộc `flatten_play.py` (render_batch tự gọi khi store=play, trừ `--no-flatten`).
- **Render khổ lớn chậm:** tuần tự ~vài giây/ảnh; batch lớn → cân nhắc song song ở workflow.
- **Mascot:** `products/<MÃ>/product-info/brand-assets/mascot/` mới có README, chưa có PNG. ASO screenshot không bắt buộc mascot, nhưng nếu muốn dán mascot (Mode 2) thì cần Design export trước.

---

## 10. Backlog / nice-to-have
- Device-frame đẹp hơn (notch/Dynamic Island, bezel kim loại) — hiện bezel CSS đơn giản.
- Panoramic continuity (1 nền trải ngang nhiều frame).
- Landscape layout (nổi bật hơn trên iOS search) — store-spec đã ghi cách hoán W×H.
- Tự fetch + chấm điểm screenshot đối thủ làm thư viện reference (Mode 2).
- Caption A/B do copywriter sinh tự động per variant.

## 11. Pointers
- **Nâng cấp CALLOUT (✅ XONG 31/07/2026, 3 vòng + Figma priors):** `HANDOFF-callout.md` — DETECT (OCR đa biến thể + snap + số đo Figma làm chuẩn-mềm) + PLACE (breakout card khe bên + ring + dim) đã wire vào workflow/agent, harness hồi quy 18 case (`callout_detect_harness.py`). Còn mở: duyệt tham số gu §9 trên bộ e2e cuối.
- Skill liên quan: `designer` (engine gốc), `ua-aso-specialist` Mode B (nguồn brief) + Mode A (audit + fetch scripts), `the-dreamer` + `brand-auditor` (Mode 2).
- Convention naming agent: `scripts/agent_name_guard.py` (hook). Phân vai Claude↔Codex: `AGENTS.md`.
