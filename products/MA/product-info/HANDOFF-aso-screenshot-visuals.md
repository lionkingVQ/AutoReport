# HANDOFF — ASO Screenshot Visuals (Background bank + Device frames)

> **Loại:** Product Info / Handoff
> **Cập nhật:** 17/07/2026 | **Người làm:** Leader MKT - LuongTD (phiên Claude+Codex)
> Tài liệu bàn giao toàn bộ việc "đa dạng hóa nền + khung máy" cho screenshot ASO của skill `designer-aso`.
> Đọc file này để nối tiếp việc, biết cái gì đã xong / đang proof / còn mở.

---

## 0. TL;DR trạng thái

| Phần | Trạng thái | Commit |
|------|-----------|--------|
| **A. Background bank — 4 BỘ ×8** (mono_blue, mono_navy, paper_pro, pastel) | ✅ Xong, đã push | `2ae12e6` (branch luongtd) |
| **B. Device frame THẬT — khung iPhone thẳng** (`device_style=realistic`, Apple official) | ✅ Xong, push cùng handoff này | commit này |
| **C. Device generic — nghiêng 2D / 3D 3/4 / đứng thẳng** | 🔸 PROOF (chưa wire vào engine) | không (source ở §C) |
| **D. Angled bằng khung Apple** | ❌ KHÔNG làm — Apple cấm tilt/3D hình sản phẩm (dùng generic thay) | — |

Gallery review (artifact, private): khung máy → `claude.ai/code/artifact/6d876639-c90b-4375-9a91-6662453cb3fc`; bộ nền → `claude.ai/code/artifact/055db97f-0e21-403b-837b-ef20aab8d71f`.

---

## A. BACKGROUND BANK — 4 bộ ×8 (đã xong)

Thay mô hình "1 nền dùng cho cả 8 screenshot" bằng **các BỘ, mỗi bộ 8 frame**, mỗi frame một nền (có nhịp màu). Cơ chế cũ `auto_background_for_frame` cycle bank theo `order` → khớp mô hình bộ-8 sẵn.

**Cấu trúc (data-driven, auto-discovery):**
```
references/product-info/aso-backgrounds/
  01/                      # bank đơn cũ (legacy) → brand.json.background_bank
  sets/
    <name>/ 01.png..08.png + registry.json + meta.json
    index.json
```
`resolve_brand_pack.py` QUÉT `sets/*/` → `brand.json.background_sets` = `[{name,label,audience,energy,default_text_theme,note,frames:[{file,text_theme_recommended}×8]}]`.

**4 bộ chốt:** mono_blue / mono_navy / paper_pro (audience=mature, nhóm 25–40 đi làm/định cư JP) · pastel (audience=young, nhóm 18–24). Style: nền PHẲNG màu brand, mono có watermark chữ Nhật; KHÔNG 3D/gradient nặng/ảnh minh hoạ.

**Dùng khi build listing:** chọn 1 bộ theo audience → mỗi frame `order` set `bg_ai = frames[order-1].file` + `text_theme = frames[order-1].text_theme_recommended` trong manifest (frame_compose đã honor `bg_ai`+`text_theme`; nền phủ cover).

**Thêm bộ mới = ZERO-CODE:**
- Bộ code-gen: thêm 1 entry vào `OFFICIAL_SETS` trong `scripts/aso-screenshot/make_backgrounds.py` → `python scripts/aso-screenshot/make_backgrounds.py --install`.
- Bộ designer export tay: thả 8 PNG `01.png..08.png` vào folder mới trong `sets/` → `python scripts/aso-screenshot/build_bg_sets.py` (tự đo luminance→text_theme + registry/meta/index). Loader tự nhận.

Chi tiết: `references/product-info/aso-backgrounds/README.md`.

---

## B. DEVICE FRAME THẬT — khung iPhone thẳng (đã xong, push cùng commit này)

Thay viền đen CSS (`.device-frame`) bằng **khung iPhone official Apple** cho shot THẲNG.

**Kích hoạt:** manifest frame đặt `device_style: "realistic"`. `frame_compose.py`:
- Có asset → `DEVICE_CLASS=realistic`, chèn `<img class="device-bezel">` sau `.app-image` (qua slot `{{APP_IMAGE_HTML}}`), thêm ROOT_VARS `--screen-x/y/w/h/radius` (% theo khung) từ meta.json. Flag `realistic_frame:<key>`.
- **Thiếu asset → FALLBACK về bezel CSS** (flag `realistic_frame_fallback_css`), KHÔNG vỡ render.

**Asset (data-driven, licence-safe):**
```
references/product-info/device-frames/<store>_<device>/
  frame.png    # bezel Apple, TRONG SUỐT vùng màn hình — GITIGNORED (không commit)
  meta.json    # commit: {frame_size, screen_bbox, screen_radius_pct, source_url, license}
```
- `<key>` khớp store-spec, vd `apple_iphone69`.
- **Zero-setup:** `setup.py` tự gọi `fetch_device_frames.py` tải bezel khi thiếu `frame.png`. Nguồn public (KHÔNG login): `https://devimages-cdn.apple.com/design/resources/download/Bezel-iPhone-17.dmg`.
- **Licence:** Apple Product Bezels — dùng cho App Store marketing (as-is). Asset KHÔNG commit (gitignore); chỉ commit meta.json + script tải.

**CSS đã thêm (frame.css):** `.device-frame.realistic` + `.device-bezel` (UI dưới z0, bezel phủ z1 trong suốt chỗ màn hình).

**Thêm thiết bị (iPad/Android):** thêm entry device vào `fetch_device_frames.py` (nguồn + model) → chạy fetch → meta.json sinh ra → loader/compose tự dùng. Android/generic không bị ràng buộc Apple.

---

## C. DEVICE GENERIC — nghiêng / 3D 3/4 (PROOF, chưa wire)

Vì Apple cấm tilt khung Apple (§D), muốn NGHIÊNG/3D phải dùng **device generic tự vẽ (SVG/CSS)** — không logo Apple → xoay thoải mái, licence-sạch. Đã proof, LuongTD đang review; **CHƯA wire vào engine** (chờ chốt bản cuối rồi mới thêm `device_style` mới).

**Render proof lại:** `python scripts/render_html.py --html <file.html> --out <out.png> --width 1290 --height 2796`. Các file source proof ở scratchpad phiên (tmp, không commit); tái tạo bằng snippet dưới. Ảnh proof mẫu: `tmp/generic_frame/gen_edge_straight.png`, `gen_edge_tilt.png`, `gen_3d_quarter_v2.png`.

**Kỹ thuật 1 — độ dày cạnh kiểu 2.5D (bản đứng thẳng / nghiêng 2D):** 2 lớp bezel offset CÙNG bo góc (khớp góc, không gai) đặt sau mặt trước:
```css
.edge {position:absolute;inset:0;border-radius:98px;transform:translate(15px,17px);
  background:linear-gradient(130deg,#6b7488,#2b3038 34%,#4a5261 58%,#191d24)}   /* cạnh kim loại */
.edge2{position:absolute;inset:0;border-radius:98px;transform:translate(7px,8px);
  background:linear-gradient(130deg,#3a4150,#14171e)}
.front{/* bezel + màn hình, nằm trên */ box-shadow:inset 3px 3px 7px rgba(255,255,255,.16),inset -3px -3px 7px rgba(0,0,0,.5)}
/* .phone: rotate(0deg) = đứng thẳng | rotate(-5deg) = nghiêng nhẹ 2D */
```

**Kỹ thuật 2 — 3D xoay 3/4 đứng thẳng (preserve-3d):** front/back theo trục Z + 1 rim PHẢI inset khỏi góc (bo mềm đầu, tránh gai):
```css
.zone{perspective:2700px;perspective-origin:50% 46%}
.phone{transform-style:preserve-3d;transform:rotateY(-22deg)}      /* đứng thẳng, KHÔNG rotateX/rotateZ */
.front{transform:translateZ(34px)}  .back{transform:translateZ(-34px);background:#0d1015}
.rim-r{position:absolute;right:0;top:52px;height:calc(100% - 104px);width:68px;border-radius:12px;
  transform-origin:right center;transform:rotateY(90deg);
  background:linear-gradient(180deg,#6b7488,#333944 24%,#525b6c 50%,#282d36 78%,#454d5c)}
/* CHỈ rim phải (bên hướng ra); KHÔNG thêm rim trái (bị "giả"); KHÔNG rim trên/dưới (gây gai góc) */
```
**Bài học đã sửa (đừng lặp):** (1) fake edge bằng `::after` có transform 3D riêng → lệch/gãy khi xoay → BỎ. (2) 4 rim phẳng full-height + góc bo → GAI ở góc → chỉ 1 rim, inset khỏi góc, bo đầu. (3) rotateX làm máy "cúi xuống" → bỏ, chỉ rotateY để đứng thẳng. (4) depth mỏng (23) nhìn thiếu dày → tăng ~34, rim ~68.

**Điểm LuongTD đã chốt trên proof:** cạnh không quá mỏng, không có viền trái giả, góc dưới-phải phải đủ dày; nghiêng nhẹ 2D + đứng thẳng đều OK. Bản 3D 3/4 v2 là mới nhất.

**Khi wire production (việc còn mở):** thêm `device_style` mới (vd `generic`, `generic_angled`, `generic_3d`) vào `frame_compose.py` + `.device-frame.*` trong frame.css, theo cùng contract slot `{{APP_IMAGE_HTML}}`. Device generic tự vẽ → không cần asset ngoài, không licence.

---

## D. LƯU Ý BẢN QUYỀN Apple (quan trọng)

Apple Marketing/Design guidelines: hình sản phẩm Apple (bezel) phải dùng **as-is** — **KHÔNG nghiêng, xoay, 3D, crop, lật**. Do đó:
- Khung Apple official: CHỈ dùng THẲNG trực diện (§B).
- Mọi nhu cầu NGHIÊNG/3D → dùng **device generic tự vẽ** (§C), KHÔNG tilt khung Apple.
- Apple chỉ phát hành bezel THẲNG (không có asset nghiêng).

---

## E. FILE MAP + REPRODUCE

**Scripts:** `scripts/aso-screenshot/make_backgrounds.py` (generator + `--install`), `build_bg_sets.py` (scan sets), `resolve_brand_pack.py` (background_sets + background_bank), `fetch_device_frames.py` (tải bezel Apple), `frame_compose.py` (device_style realistic + bg_ai), `render_html.py` (renderer Playwright).
**Assets:** `references/product-info/aso-backgrounds/sets/**` (commit) · `device-frames/<key>/meta.json` (commit) + `frame.png` (gitignored, auto-fetch).
**Template/CSS:** `.claude/skills/designer-aso/templates/frame.{html.tmpl,css}`.
**Docs:** `aso-backgrounds/README.md`, `designer-aso/SKILL.md` §Đọc từ project, `references/frame-grammar.md` z0/z1.

**Reproduce nhanh:**
```
python scripts/aso-screenshot/make_backgrounds.py --install         # dựng lại 4 bộ nền + registry/index
python scripts/aso-screenshot/fetch_device_frames.py --device apple_iphone69   # tải khung iPhone
python scripts/aso-screenshot/resolve_brand_pack.py --out tmp/brand.json       # → background_sets + device
```
Deps: Playwright + Pillow (đã trong requirements.txt / setup.py). Không thêm dep mới.

---

## F. VIỆC CÒN MỞ (next steps)

1. **Wire device generic vào engine** (§C) khi LuongTD chốt bản 3D 3/4 / nghiêng cuối cùng → thêm `device_style` mới + CSS, giữ CSS bezel fallback.
2. **Chốt commit device generic**: hiện chỉ proof (tmp). Khi wire xong → commit source generic (portable, không hardcode path D:/).
3. **A/B mature vs playful** (nền + khung): hướng mature (mono, khung thẳng, tiết chế) cho nhóm 25–40 là **giả thuyết Tier B**, chưa test — nên A/B trước khi coi là chuẩn brand.
4. **Thêm thiết bị khung thật**: iPad / Android generic nếu cần listing đa nền tảng.

---

## G. BỐI CẢNH CHIẾN LƯỢC (audience)

2 nhóm user Mazii (GA4 + `references/discovery/04-user-insights-personas.md`): **trẻ 18–24** (học sinh/anime/XKLĐ ôn — playful: pastel/confetti) và **trưởng thành 25–40** (đi làm/định cư JP, engagement + WTP cao nhất — mature: mono/tiết chế/khung thẳng chuyên nghiệp). "Style hiện tại quá trẻ con cho nhóm 25–40" = giả thuyết Tier B, để data quyết. Style brand: nền phẳng màu brand, KHÔNG 3D/gradient nặng/ảnh minh hoạ (LuongTD đã bác nền AI kiểu Phú Sĩ/mesh).
