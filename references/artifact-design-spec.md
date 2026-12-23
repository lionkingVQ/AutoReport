# Artifact Design Spec — "Update → Performance" (eUp Competitive Intelligence)

> **Loại:** Reference
> **Cập nhật:** 31/07/2026 | **Nguồn:** đọc trực tiếp artifact `65630b4c-8216-4891-993e-357ca4805316` (1,91 MB HTML), tách CSS/JS/dataset vào `references/artifact-reference/`
> Tài liệu mô tả đầy đủ cấu trúc, dữ liệu, công thức và hệ thiết kế của artifact gốc, kèm cách áp dụng sang báo cáo đối thủ Mazii.

---

## 0. Nguồn đã lưu trong project

| File | Nội dung | Dung lượng |
|---|---|---|
| `references/artifact-reference.html` | Bản đầy đủ, chạy được offline (đã gồm ảnh base64) | 1,91 MB |
| `references/artifact-reference/structure.html` | Khung HTML, đã lược script/style/base64 — đọc để thấy thứ tự section | 5,7 KB |
| `references/artifact-reference/styles.css` | Toàn bộ CSS (3 khối `<style>` gộp) | 9,6 KB |
| `references/artifact-reference/app.js` | Toàn bộ JS render (đã lược chuỗi base64 ảnh) | 313 KB |
| `references/artifact-reference/data.json` | Dataset `const D` — 18 khoá cấp 1 | 320 KB |

Không có cookie, token hay session trong bất kỳ file nào. Artifact gốc **không bị chỉnh sửa**.

---

## 1. Section — đúng thứ tự

| # | Section | Mục tiêu | Loại hiển thị |
|---|---|---|---|
| 1 | Header `.top` | Định danh + luận điểm chính của cả trang trong 1 câu | Chấm thương hiệu · kicker · H1 · thesis · nút đổi sáng/tối |
| 2 | `.cards` | Quy mô 5 app trong một cái liếc | 5 thẻ: tên, nhà phát hành, doanh thu lớn, 4 dòng chỉ số phụ |
| 3 | **Update thắng ở đâu** | Câu trả lời trung tâm: update đẩy được nhóm chỉ số nào | Panel chia đôi, 2 cột thanh ngang (xanh = thu nạp, đỏ = giữ chân) |
| 4a | **Loại update nào "thắng"** | Xếp hạng loại thay đổi theo tỉ lệ thắng | Thanh ngang, 1 cột |
| 4b | **Mức độ gắn kết** | Đối chiếu thời lượng dùng thật giữa các app | Bảng 4 cột |
| 5 | **Timeline update vs doanh thu** | Nối mốc thay đổi với đường doanh thu để soi trực quan | Tabs app → biểu đồ 2 trục + chấm mốc + tooltip → bảng "update thắng đậm nhất" → **nhật ký thay đổi** có ảnh |
| 6 | **Mỗi loại update → đụng chỉ số nào** | Ma trận tác động, thay cho việc đọc từng sự kiện | Nhiệt đồ loại × chỉ số, có tabs gộp/từng app |
| 7 | **ASO — thứ hạng từ khoá** | Vị thế tìm kiếm theo từ khoá | Nhiệt đồ app × từ khoá + khối nhận xét |
| 8a | **Kênh quảng cáo (UA)** | Mỗi app dồn creative vào đâu | 4 thẻ nhỏ, mỗi thẻ có thanh share theo network |
| 8b | **Giá gói hiện tại (IAP)** | So sánh điểm giá | Danh sách `.priceli` theo app |
| 9 | **Tăng trưởng mua bằng quảng cáo** | Cường độ đầu tư quảng cáo | Thanh ngang thang log |
| 10 | Footer `.foot` | Chỉ số đã dùng · giới hạn dữ liệu · cảnh báo nhân quả | 3 dòng chữ nhỏ |

---

## 2. Dữ liệu và công thức từng section

Dataset gốc `const D` có 18 khoá: `apps`, `app_keys`, `monthly`, `markers`, `changelog`, `retention`, `dau_monthly`, `usage`, `type_matrix`, `type_matrix_by`, `netfocus`, `creatives`, `pricing`, `top_wins`, `industry`, `aso_matrix`, `aso_impact`, `counts`.

| Section | Dữ liệu | Công thức |
|---|---|---|
| Thẻ app | `monthly` (rev, dl), `dau_monthly`, `creatives`, `retention` | Doanh thu = tổng 12 tháng gần nhất · DAU = trung bình 3 tháng cuối |
| Update thắng ở đâu | `industry.metric_win` | Với mỗi sự kiện update: `pre` = TB 2 tháng trước, `post` = TB 3 tháng sau, `%Δ = (post−pre)/pre`. **Win-rate = tỉ lệ sự kiện có \|%Δ\| ≥ 8%** |
| Loại update nào thắng | `industry.win_by_kind` | **Win = có ≥1 chỉ số tăng ≥8% VÀ không chỉ số nào giảm ≥8%** |
| Mức độ gắn kết | `usage` | `ts` phút/ngày · `sc` session/ngày · `sd` phút/session. Kiểm chéo `ts ≈ sc × sd` |
| Timeline | `monthly` + `markers` | 2 trục độc lập (doanh thu trái, lượt tải phải), mốc gom theo tháng và theo nhóm loại |
| Update thắng đậm nhất | `top_wins` | Sắp theo `%Δ` doanh thu giảm dần, lấy 4 dòng đầu |
| Nhật ký | `changelog` | Mỗi bản ghi: ngày · loại · ghi chú phát hành · ảnh trước→sau |
| Ma trận loại × chỉ số | `type_matrix`, `type_matrix_by` | **Median %Δ** của từng cặp (loại, chỉ số) + `n` số sự kiện. Dùng median vì phân phối lệch |
| ASO | `aso_matrix`, `aso_impact` | Hạng trung bình 6 tháng gần nhất; `aso_impact` = median thay đổi hạng sau mỗi lần chỉnh metadata |
| Kênh quảng cáo | `netfocus` | Share creative theo network |
| Giá gói | `pricing` | Bộ subscription mới nhất lấy từ lịch sử đổi giá |
| Tăng trưởng creative | `creatives` | Đếm creative phân biệt, hiển thị thang log |

---

## 3. Filter và tương tác

| Vị trí | Điều khiển | Hành vi |
|---|---|---|
| Header | Nút `#themeBtn` `.ghost` | Đổi `data-theme` trên `<html>`, vẽ lại toàn bộ chart |
| Timeline | `#appTabs` `.tabs[role=tablist]` | Chọn app → vẽ lại chart + bảng top wins + nhật ký |
| Timeline | Chấm mốc `.mkd` | Hover → `.tip` tooltip theo toạ độ chấm |
| Nhật ký | 2 ô `input[type=date]` | Lọc khoảng ngày |
| Nhật ký | `#logYears`, `#logMonths` | Lọc nhanh theo năm rồi theo tháng |
| Nhật ký | `<details class="logdesc">` | Bung mô tả đầy đủ trước→sau |
| Ma trận | `#heatTabs` | Gộp cả nhóm hoặc từng app |

Trạng thái chọn thể hiện bằng `aria-selected="true"` trên `.tab`, không dùng class riêng.

---

## 4. Hệ thiết kế

### 4.1 Token màu

| Token | Sáng | Tối | Dùng cho |
|---|---|---|---|
| `--ground` | `#f6f6fb` | `#131220` | Nền trang |
| `--surface` | `#ffffff` | `#1c1a2c` | Nền panel, thẻ |
| `--surface2` | `#f0eff8` | `#232035` | Nền phụ: track thanh, chip, tab |
| `--ink` | `#1b1930` | `#eceaf7` | Chữ chính |
| `--muted` | `#6a677f` | `#9a97b4` | Chữ phụ, nhãn |
| `--line` | `#e6e4f0` | `#312e46` | Viền, đường lưới |
| `--accent` | `#4b44ca` | `#8f89f0` | Màu chủ đạo |
| `--accent-soft` | `#efeefb` | `#241f3d` | Nền nhấn nhẹ |
| `--rev` / `--dl` | `#4b44ca` / `#8b86e0` | `#9088f2` / `#5b5495` | Đường doanh thu / lượt tải |
| `--win` / `--loss` / `--flat` | `#17a673` / `#e2554e` / `#c79127` | `#2bc48c` / `#f0736c` / `#e0a94a` | Tăng / giảm / trung tính |
| `--shadow` | `0 1px 2px rgba(27,25,48,.06), 0 8px 24px rgba(27,25,48,.05)` | `0 1px 2px rgba(0,0,0,.3), 0 10px 30px rgba(0,0,0,.35)` | Đổ bóng hai lớp |

Ba nơi khai báo token: `:root`, `@media (prefers-color-scheme:dark)`, và `:root[data-theme="light"|"dark"]` — bản `data-theme` đè media query cả hai chiều.

### 4.2 Chữ

- Một họ duy nhất: `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`. **Không dùng serif, không nạp webfont.**
- `font-variant-numeric: tabular-nums` đặt ở `#app` — mọi con số thẳng cột.
- Thang cỡ: H1 30px/800/`-.02em` · H2 17px/750/`-.01em` · body 14px · `.sub` 12,5px · bảng 12,5px · `thead th` 10,5px viết hoa `letter-spacing .04em` · `.kicker` 11px viết hoa `.14em` · số lớn trong thẻ 22px/800.
- `text-wrap: balance` cho H1 và H2.

### 4.3 Khoảng cách, bo góc, đổ bóng

| Thành phần | Giá trị |
|---|---|
| Cột nội dung | `--maxw: 1120px`, padding trang `28px 20px 60px` |
| Panel | `border-radius: 16px` · padding `20px 22px` · viền 1px `--line` · `--shadow` |
| Thẻ app | `border-radius: 14px` · padding 14px |
| Thẻ network | `border-radius: 12px` · padding 12px |
| Tab, ô ngày | `border-radius: 8px` · padding `5px 11px` |
| Chip | `border-radius: 6px` · padding `3px 8px` · 10px/700 |
| Track thanh | cao 12px · `border-radius: 6px` |
| Nút ghost | 38×38px · `border-radius: 10px` |
| Chấm thương hiệu | 34×34px · `border-radius: 9px` · gradient `140deg, var(--accent), #b3aef4` |
| Khoảng cách giữa section | `margin-bottom: 18px` |
| Lưới | `.grid2` 2 cột gap 18px · `.cards` 5 cột gap 12px · `.netgrid` 4 cột gap 12px |

### 4.4 Style từng component

- **Bảng:** `border-collapse: collapse`, mọi ô căn phải, cột đầu căn trái, `border-bottom: 1px solid var(--line)`, `thead th` viết hoa 10,5px màu `--muted`.
- **Nhiệt đồ:** `td.c` căn giữa, 700, nền `color-mix` theo dấu và biên độ giá trị; cột `.rn` ghi `n=` màu mờ.
- **Thanh ngang:** lưới `120px 1fr 48px` — nhãn / track / giá trị.
- **Tooltip:** `position: absolute`, `transform: translate(-50%,-120%)`, nền `--ink`, chữ `--ground`, bo 8px, `opacity` chuyển 0,12s.
- **Nhật ký:** `.loglist` cao tối đa 420px cuộn dọc; `.logrow` lưới `92px 118px 1fr`; icon 44×44 bo 10px; ảnh store cao 120px bo 8px; mũi tên `→` ngăn trước/sau.
- **Tab:** nền `--surface2`, chữ `--muted`; khi `aria-selected="true"` → nền `--accent`, chữ trắng.
- **Focus:** `outline: 2px solid var(--accent)` `outline-offset: 2px`.

### 4.5 Responsive

`@media (max-width: 900px)`: thẻ app 5→3 cột · `.grid2` và `.split` về 1 cột · `.netgrid` 4→2 cột. Bảng rộng bọc trong `.heatwrap`/`.overlay` có `overflow-x: auto`.

---

## 5. Component tái sử dụng được

| Component | Lớp CSS | Tái dùng cho |
|---|---|---|
| Panel + đầu panel | `.panel`, `.panel-head`, `.panel-head.row`, `.sub` | Mọi khối nội dung |
| Thẻ chỉ số | `.card`, `.nm`, `.pub`, `.rev`, `.rl`, `.kv` | Bất kỳ hàng tóm tắt nào |
| Thanh ngang có nhãn | `.bars`, `.bar`, `.track`, `.fill`, `.bv` | Win-rate, cơ cấu nguồn, nhịp thay đổi, creative |
| Khối chia đôi | `.split`, `.split-label.acq/.ret` | Mọi cặp đối lập "cái này được / cái kia không" |
| Nhiệt đồ | `.heatwrap`, `#heat td.c`, `.rl`, `.rn` | Loại × chỉ số, app × từ khoá |
| Tabs | `.tabs`, `.tab[aria-selected]` | Lọc theo app, theo năm, theo tháng |
| Nhật ký | `.log`, `.logbar`, `.loglist`, `.logrow`, `.lognote`, `.logimgs` | Bất kỳ dòng thời gian sự kiện nào |
| Thẻ network | `.netgrid`, `.netcard`, `.netrow`, `.nb`, `.nf` | Phân bổ theo kênh |
| Dòng giá | `.priceli` | Danh sách khoá–giá trị |
| Tooltip | `.overlay`, `.tip` | Mọi biểu đồ có chấm mốc |

---

## 6. Phần hard-code trong artifact gốc

- **Toàn bộ dataset nhúng thẳng** vào `const D` trong JS — không gọi mạng, không có lớp tải dữ liệu.
- **Ảnh icon và ảnh store nhúng base64** (chiếm ~1,6 MB / 1,91 MB tổng) — bắt buộc, vì trang xuất bản chặn tải ảnh từ nguồn ngoài.
- **Ngưỡng 8%** cho win-rate viết cứng trong JS, không có ô chỉnh.
- **Cửa sổ 2 tháng trước / 3 tháng sau** viết cứng.
- **Danh sách 5 app và thứ tự thẻ** cố định.
- **Nhận xét ASO 3 điểm** và các dòng `.note` là chữ viết tay, không sinh từ dữ liệu.
- **Nhãn footer** hard-code.
- Nhóm loại update (`IAE: Premiere`, `IAE: Event/Challenge`…) là taxonomy riêng của app tô màu, **không dùng lại được** cho app học ngôn ngữ.

---

## 7. Cách áp dụng cho báo cáo đối thủ Mazii

Đã dựng: **https://claude.ai/code/artifact/0304bbc5-76e4-4dc4-beae-e7b7728219da** — giữ nguyên 10 section theo đúng thứ tự, thay dữ liệu tô màu bằng dữ liệu Mazii.

### 7.1 Bảng ánh xạ dữ liệu

| Section gốc | Nguồn Mazii | Ghi chú chuyển đổi |
|---|---|---|
| Thẻ 5 app | `st_metrics_scale_monthly` + `st_metrics_dau_daily` + `st_creatives` + `st_retention` | 5 app: Mazii · Migii · Todaii · HeyJapan · Bunpo. Doanh thu chia 100 (Sensor Tower trả cent) |
| Update thắng ở đâu | 543 nhóm sự kiện (app × tháng × loại) | Cùng công thức: pre 2 tháng, post 3 tháng, ngưỡng 8% |
| Loại update nào thắng | 11 loại thay đổi ghi nhận được | Taxonomy thay bằng: Feature (version) · Screenshot · Icon · Description · Promo text · Rename · Subtitle · Price/IAP · Custom Product Page · Category · Device support |
| Mức độ gắn kết | `st_metrics_usage_monthly` | Đổi giây → phút. Thiếu MochiKanji & YuSpeak |
| Timeline | `monthly` theo app + 13.256 mốc thay đổi | Hai trục: doanh thu trái, lượt tải phải |
| Nhật ký | `st_update_changes` (Android + iOS) + 108 file timeline JSON | **357 nhóm ảnh** (icon trước→sau, ảnh store thêm/gỡ) tải về, nén WebP ≤150px, nhúng base64 |
| Ma trận loại × chỉ số | 543 nhóm sự kiện × 9 chỉ số | Median %Δ + n |
| ASO | `st_keywords` | Hạng đối thủ suy từ thứ tự `top_ranking_app_ids`; lấy hạng tốt nhất trong 4 thị trường |
| Kênh quảng cáo | `st_creatives` | Nhóm học tiếng Nhật dùng hệ Meta, khác nhóm tô màu dùng ad-network video |
| Giá gói IAP | `top_in_app_purchase` từ lần kéo iOS | Cần app id iOS mới có — lần kéo Android trả rỗng |
| Tăng trưởng creative | `st_creatives` | Thang log giữ nguyên |

### 7.2 Kết quả đối chiếu — cùng hình dạng kết luận

| Chỉ số | App tô màu (gốc) | App học tiếng Nhật (Mazii) |
|---|---|---|
| Win-rate doanh thu | 80% | **84%** |
| Win-rate lượt tải | 89% | **74%** |
| Win-rate DAU | 77% | **67%** |
| Win-rate Retention D1 | 15% | **1%** |
| Win-rate Retention D7 | 17% | **7%** |

Cả hai nhóm sản phẩm cho cùng một kết luận: **update đẩy được thu nạp và doanh thu, gần như không lay chuyển được giữ chân.** Ở nhóm Mazii, khoảng cách còn rõ hơn — D1 chỉ đổi ≥8% ở 1% số sự kiện.

### 7.3 Việc phải làm khi tái dùng hệ này cho báo cáo khác

1. **Giữ nguyên `styles.css`** — chỉ đổi màu `--accent` nếu cần phân biệt sản phẩm.
2. **Đổi taxonomy loại update** theo dữ liệu thật của sản phẩm, đừng bê nguyên nhóm `IAE:` của app tô màu.
3. **Ảnh phải nhúng base64** — tải về, nén WebP, đặt trần kích thước; trang xuất bản chặn nguồn ngoài.
4. **Ghi rõ giới hạn dữ liệu ở footer** — với Mazii là: doanh thu VN/ID thiếu 58–74% vì đi ngoài store, impression share bằng 0 ở 8/10 app, hệ số hiệu chuẩn dao động 51–284%/tháng.
5. **Giữ dòng cảnh báo "Tương quan ≠ nhân quả"** — đây là phần bắt buộc, không phải trang trí.
