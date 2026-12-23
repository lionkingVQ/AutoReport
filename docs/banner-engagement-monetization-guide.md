# 📘 Engagement & Monetization Agent — Hướng dẫn chung

> **Loại:** Hướng dẫn dùng chung (áp dụng cho mọi sản phẩm cùng mô hình)
> **Cập nhật:** 11/06/2026 · **Nguồn:** Trang TTQ
> **Vị trí:** dời từ `engagement-monetization-agent/` ở gốc repo ngày 13/11/2026. Công cụ chạy: `scripts/banner/` (`generate.py`, `HUONG-DAN.md`); hai file mẫu cấu hình: `scripts/banner/data/templates/template_banners.json` · `template_campaign.json`.

---

## ⚡ Tóm tắt nhanh

Agent này lo **2 việc** hiển thị tới người dùng trong app/web:

1. **Banner / Popup Setup** — đặt banner & popup đúng chỗ, đúng thời gian, đúng thị trường.
2. **Sale Configuration** — cấu hình đợt sale: ngày, % giảm, giờ chạy, thị trường.

Điểm cốt lõi: **mọi thứ chạy bằng file cấu hình** (không sửa code). Đổi banner = sửa file config → xuất ra file CSV → import lên hệ thống quảng cáo in-house.

---

## 🧭 Ai làm gì — đọc trước khi bắt đầu

Có **2 vai** khác nhau. Đừng nhầm:

| Vai | Làm gì | Cần biết kỹ thuật? |
|-----|--------|--------------------|
| **Người marketing** (người ra quyết định) | **Chỉ cần MÔ TẢ yêu cầu** bằng lời cho trợ lý. Không đụng file, không gõ lệnh. | ❌ Không |
| **Trợ lý / người setup** (Claude hoặc người kỹ thuật) | Sửa file config, chạy lệnh, xuất CSV, kiểm tra trước khi đưa lên. | ✅ Có |

### 👉 Nếu bạn là người marketing — chỉ cần nói

Mô tả việc cần làm, ví dụ:

> "Set sale 60% cho lifetime và gói năm, 1 ngày 17/6, tất cả thị trường."
> "Đổi banner JP: đưa AI lên đầu, bỏ handwrite."
> "Nạp giúp file CSV banner này vào tool."
> "Thị trường US không sale đợt này."

→ Trợ lý lo toàn bộ phần kỹ thuật và đưa lại **file CSV để import**. Bạn chỉ duyệt kết quả.

### 👉 Các bước kỹ thuật bên dưới (Task 1, Task 2, Phụ lục) là việc của **trợ lý/người setup** — không phải việc người marketing phải tự làm.

---

## 🟦 Task 1 — Banner / Popup Setup

### Làm gì?
Quyết định **banner nào hiện ở đâu, lúc nào, cho thị trường nào**, và bấm vào thì đi đâu.

### Hệ thống hoạt động ra sao?

Có 3 phần, tách bạch rõ ràng:

| Phần | Là gì | Ví dụ dễ hiểu |
|------|-------|---------------|
| 🗂️ **Kho banner** (`banners.json`) | Danh mục tất cả banner đã định nghĩa sẵn | Như "tủ chứa" mọi mẫu banner |
| 📅 **Campaign** (`campaigns/<tên>.json`) | 1 đợt cụ thể: chạy ngày nào, thị trường nào, banner xếp theo thứ tự nào | Như "thực đơn" chọn món từ tủ ra |
| ⚙️ **Generate** (`generate.py`) | Công cụ đọc 2 phần trên → xuất file CSV | Như "máy in" ra file để nộp |

### Mỗi banner gồm những gì?

| Thông tin | Nghĩa |
|-----------|-------|
| **Placement** | Vị trí: top1 / top2 / top3 / top4 / popup — trên app (iOS, Android) và web |
| **Thời gian** | Ngày bắt đầu – kết thúc (riêng cho iOS, Android, web) |
| **Segment** | Thị trường = **quốc gia + ngôn ngữ** |
| **CTA / Action** | Bấm vào thì làm gì: mở link, mở trang premium, mở bài test... |
| **Deeplink / Link** | Địa chỉ đích khi bấm banner |
| **Ảnh** | Tên ảnh theo ngôn ngữ; app đuôi `.png`, web đuôi `.webp` |

### Tên ảnh đặt thế nào?

Dùng "khuôn" có chữ `{lang}` — hệ thống tự thay bằng mã ngôn ngữ.

> Ví dụ khuôn `{lang}_camp` → tự sinh ra `vi_camp.png`, `en_camp.png`, `zh-TW_camp.webp`...
> Chỉ cần khai báo **1 lần**, áp cho mọi ngôn ngữ. Bên thiết kế đặt tên ảnh khớp khuôn là xong.

- Banner và popup nếu cần ảnh khác nhau → tách riêng (vd banner `{lang}_camp`, popup `{lang}_popup_camp`).
- Popup chỉ nên hiện **1 cái duy nhất**.

### 🔄 Quy trình làm việc (quan trọng)

1. Nhận yêu cầu setup/đổi banner.
2. Banner mới → thêm vào kho. **Chỉ thêm, không xoá banner cũ** (trừ khi được bảo xoá cụ thể).
3. Tạo / sửa file campaign theo yêu cầu.
4. **Mỗi lần sửa → tạo file mới** (đặt tên có ngày ở cuối, giữ nguyên bản cũ — không ghi đè).
5. Xuất CSV → import lên hệ thống quảng cáo in-house.
6. Ảnh upload trực tiếp trên hệ thống đó (không để trong dự án).

### 📌 2 nguyên tắc nhớ kỹ

- **Banner daily** để ngày quá khứ → là banner "nền" luôn bật. **Đợt sale** có ngày cụ thể sẽ đè lên trong thời gian sale. *(Giả thuyết vận hành — kiểm chứng theo từng hệ thống.)*
- **"Thêm" = giữ cái cũ + thêm cái mới.** Chỉ xoá khi được nêu tên cụ thể.

---

## 🟩 Task 2 — Sale Configuration

### Làm gì?
Cấu hình **đợt giảm giá**: chạy khi nào, giảm bao nhiêu, cho thị trường nào.

### ⚠️ Quan trọng: chung 1 file với Task 1
**Một file CSV chứa data cho cả 2 task.** Mỗi dòng = 1 thị trường, trên dòng đó có cả:
- Cột **banner** (Task 1): `top1_*`, `top2_*`, `top3_*`, `top4_*`, `popup_*`
- Cột **sale** (Task 2): `sales_ios/android/web`, `sub_ios/android/web`, cùng `start/end`

→ **Flow của Task 2 y hệt Task 1** (sửa config → generate → CSV → import), chỉ khác là điền vào **các cột sale** thay vì cột banner.

### Khai báo 1 lần, áp cho mọi thị trường

Không cần gõ tay `sales_*` vào từng dòng market. Khai **1 khối `sale`** ở cấp ngoài cùng của file campaign → generate tự điền 6 cột sale cho tất cả market. Không có khối `sale` (hoặc `enabled: false`) → 6 cột để trống (campaign banner thuần). **Schema chi tiết + ví dụ ở mục C.1.**

### Cần khai báo gì? (map sang cột CSV)

| Tham số | Nghĩa | Khai ở đâu | Cột trong CSV |
|---------|-------|-----------|---------------|
| **Đợt sale** | **Ngày** diễn ra sale | `dates` của campaign | `start_*` / `end_*` (phần ngày) |
| **Thời gian** | **Giờ bắt đầu & kết thúc** | `dates` của campaign | `start_*` / `end_*` (phần giờ) |
| **Giá ưu đãi** | **% giảm giá** theo gói | khối `sale` → `packages` | `sales_ios` / `sales_android` / `sales_web` |
| **Gói áp dụng** | Cấu hình gói subscription | khối `sale` → `sub` | `sub_ios` / `sub_android` / `sub_web` |
| **Segment** | Theo **ngôn ngữ + quốc gia** | `markets[]` (thị trường nào có trong campaign thì có sale) | `quoc_gia` + `ngon_ngu` (mỗi dòng) |

---

## 🚀 Hướng dẫn sử dụng — 3 bước khởi động cho 1 dự án

Dành cho người mới bắt đầu dùng tool cho **một dự án** (mới hoặc đang chạy). Làm theo 3 bước. Phần lớn là **prompt cho AI**, không cần tự dựng tay.

### Bước 1 — Hiểu hệ thống (đọc trước, làm 1 lần)

Đọc **file này (HDSD chung)** + **file hướng dẫn MD riêng của dự án** (nếu có). Chỉ cần nắm 3 ý:
- **Kho banner** = tủ chứa mọi mẫu banner của dự án.
- **Campaign** = 1 đợt cụ thể (ngày, thị trường, banner nào, sale bao nhiêu %).
- **Generate** = bấm nút ra file CSV để up lên Adsinhouse.

### Bước 2 — Tạo kho banner (làm 1 lần cho mỗi dự án)

Không phải copy thư mục cũ, cũng không gõ tay — **tạo mới bằng cách nạp CSV có sẵn**. Dự án nào cũng đã có banner trên Adsinhouse → tải file CSV đó ra, rồi prompt AI:

> 🗣️ *"Nạp file CSV banner này vào tool, tạo kho cho dự án [TÊN DỰ ÁN]."* — (đính kèm file CSV)

→ AI chạy `ingest.py`, kho banner sẵn sàng. *(Trường hợp chưa có CSV nào: prompt AI dựng kho từ mô tả banner của dự án — tên, action, link, ảnh.)*

### Bước 3 — Thực hành: chạy 1 đợt → ra CSV up thẳng

Prompt AI mô tả đợt cần chạy bằng lời thường. AI sẽ **hỏi lại nếu cần chỉnh gì** (ngày, thị trường nào loại trừ, có banner kèm không), rồi xuất file.

> 🗣️ *"Tạo đợt sale 60% ngày 17/6 cho tất cả thị trường: lifetime + gói năm giảm 60%, gói 3 tháng giữ 10%."*
>
> 🗣️ *"Đổi banner JP: đưa AI lên đầu top1, bỏ handwrite. Các thị trường khác giữ nguyên."*

**Output: 1 file CSV hoàn chỉnh** → tải ảnh (nếu có banner mới) lên Adsinhouse → **import thẳng file CSV**. Xong.

> 📌 Muốn 1 thị trường **không** sale đợt đó → chỉ cần nói *"bỏ thị trường [X] khỏi đợt này"* (tool bỏ dòng đó, đúng như xoá dòng trên Adsinhouse).

---

# 📚 PHỤ LỤC KỸ THUẬT — để tự setup & tự chạy

> Phần dưới đây đủ chi tiết để một người/agent chưa có context cầm về là dựng được hệ thống và sinh ra CSV.

## A. Cấu trúc thư mục

```
banner/
├── generate.py                     # Script đọc config → xuất CSV
├── ingest.py                       # Nạp CSV có sẵn → campaign JSON (chiều ngược)
├── output/                         # CSV kết quả (import lên ad in-house)
└── data/
    ├── banners.json                # KHO: định nghĩa mọi banner + map ngôn ngữ
    └── campaigns/
        ├── <ten_campaign_1>.json   # 1 đợt: ngày, thị trường, thứ tự banner, sale
        └── <ten_campaign_2>.json
```

## B. Schema `banners.json`

### B.1 Bảng map ngôn ngữ
```json
{
  "locale_map": { "vi": "vi-VN", "en": "en-US", "id": "id-ID", "zh-TW": "zh-TW" },
  "kanji_target_map": { "vi": "vi", "en": "en", "zh-TW": "tw" }
}
```
- `locale_map`: mã ngôn ngữ → locale dùng dựng link web (`vi` → `vi-VN`).
- `kanji_target_map`: chỉ cần nếu link phụ thuộc ngôn ngữ đích (tùy sản phẩm, có thể bỏ).

### B.2 Các nhóm banner
| Nhóm | Dùng cho | Vị trí |
|------|----------|--------|
| `features` | Banner tính năng (app) | top1, top2, popup |
| `web_features` | Banner tính năng (web) | top1, top2, popup |
| `cross_apps_top1` | Quảng bá app khác — chỉ top1 | top1 |
| `cross_promos` | Quảng bá app khác (có title/desc/button) | top3 |
| `top4_web_features` | Banner web top4 (chỉ ảnh) | top4 web |

**`features` (app):**
```json
"features": {
  "jlpt": { "display_name": "JLPT", "action": "test", "image_template": "{lang}_JLPT" },
  "app2web": { "display_name": "app2web", "action": "link", "link": "https://example.com/", "image_template": "{lang}_web" },
  "campaign_banner": { "display_name": "campbaohiem", "action": "premium", "image_template": "{lang}_camp" }
}
```
| Field | Bắt buộc | Nghĩa |
|-------|----------|-------|
| `display_name` | ✅ | Tên hiển thị trong tên banner (xem mục D) |
| `action` | ✅ | `link`, `test`, `camera`, `conversation`, `package`, `premium`... (tùy sản phẩm) |
| `image_template` | ✅ | Khuôn tên ảnh có `{lang}`. App tự thêm `.png` |
| `link` | nếu action=link | Link cố định mọi ngôn ngữ |
| `links` | tùy | Link riêng theo ngôn ngữ `{"vi": "...", "id": "..."}` (ưu tiên hơn `link`) |
| `images` | tùy | Ảnh cố định theo ngôn ngữ (thay template) `{"zh-TW": "abc.png"}` |

**`web_features` (web):** giống trên nhưng `image_template` **ghi sẵn `.webp`**, link web tự dựng theo `path`:
```json
"web_features": {
  "news": { "display_name": "news", "path": "/news", "image_template": "{lang}_news.webp" },
  "campaign_banner": { "display_name": "campbaohiem", "action": "premium", "image_template": "{lang}_camp.webp" }
}
```
- `path` → link `{web_base_url}/{locale}{path}`. `path_template` nếu cần biến. `url` nếu link cố định. Không khai `action` → mặc định `link`.

**`cross_promos` (top3):**
```json
"cross_promos": {
  "other_app": {
    "name_suffix": "OtherApp", "ios_id": "id123", "android_id": "com.example.other",
    "image_file": "OtherApp.png",
    "localization": { "vi": {"button":"Tải ngay!","description":"Mô tả","title":"Tên App"} }
  }
}
```

**Biến thể popup** (ảnh popup khác ảnh banner): tạo **ID riêng** hậu tố `_popup`, giữ `display_name` gốc:
```json
"campaign_banner_popup": { "display_name": "campbaohiem", "action": "premium", "image_template": "{lang}_popup_camp" }
```

## C. Schema `campaign.json`

```json
{
  "campaign_name": "Product_Daily_Example_1106",
  "project": "Product 1",
  "status": "active",
  "type": "daily",
  "dates": {
    "start_ios": "01/01/2020 00:00:00", "end_ios": "02/01/2020 23:59:59",
    "start_android": "01/01/2020 00:00:00", "end_android": "02/01/2020 23:59:59",
    "start_web": "01/01/2020 00:00:00", "end_web": "02/01/2020 23:59:59"
  },
  "dates_inactive": { "...": "ngày cho market legacy (active_dates:false)" },
  "image_overrides": {},
  "markets": [
    {
      "country": "vn", "language": "vi",
      "active_dates": true, "has_event": false,
      "top1_app":  ["campaign_banner", "jlpt", "app2web"],
      "top2_app":  ["jlpt", "imagetrans"],
      "top3_app":  ["other_app"],
      "top1_web":  ["campaign_banner", "news"],
      "top2_web":  ["jlpt", "news"],
      "top4_web":  ["payment"],
      "popup_web": ["campaign_banner_popup"]
    }
  ]
}
```
| Field | Nghĩa |
|-------|-------|
| `campaign_name` / `project` | → cột `ten_chien_dich` / `ten_du_an` (chỉ điền dòng đầu CSV) |
| `dates` | Ngày+giờ cho market `active_dates:true` |
| `dates_inactive` | Ngày cho market `active_dates:false` (legacy) |
| `markets[]` | Mỗi phần tử = 1 thị trường = **country + language** |
| `top1_app`…`popup_web` | **Danh sách banner ID** (trỏ tới `banners.json`), theo thứ tự hiển thị |

Quy tắc: banner ID phải tồn tại đúng nhóm (app list → `features`/`cross_*`; web list → `web_features`/`top4_web_features`; top1 dùng được `cross_apps_top1`; top3 dùng `cross_promos`).

### C.1 Khối `sale` (Task 2 — điền cột `sales_*` / `sub_*`)

Thêm ở cấp ngoài cùng campaign (ngang hàng `markets`). **Không bắt buộc** — không có khối này thì 6 cột sale để trống.

```json
"sale": {
  "enabled": true,
  "platforms": ["ios", "android", "web"],
  "packages": { "preforevermonths": 60, "pre12months": 60, "pre3months": 10 },
  "sub": {}
}
```

| Field | Bắt buộc | Nghĩa |
|-------|----------|-------|
| `enabled` | ✅ | `true` = bật. `false` hoặc thiếu khối `sale` → 6 cột sale trống. |
| `platforms` | tùy | Nền tảng áp sale. Mặc định `["ios","android","web"]`. Bỏ bớt nếu chỉ sale 1 nền tảng. |
| `packages` | ✅ | **% giảm theo gói.** Key = mã gói (dev định nghĩa), value = % giảm. Giữ thứ tự khai báo. → đổ vào `sales_*`. |
| `sub` | tùy | Cấu hình cột `sub_*`. Thường `{}`. |

> Sale áp **đồng đều cho mọi thị trường** trong campaign. Muốn 1 thị trường **không** sale → **bỏ thị trường đó khỏi danh sách `markets`** (đúng như Adsinhouse: không set sale thì xoá dòng đó). Không có cơ chế loại trừ riêng — vì hệ thống thật cũng không có.

**Mã gói** (key trong `packages` — tùy hệ thống, ví dụ phổ biến): `preforevermonths` (vĩnh viễn), `pre12months` (1 năm), `pre3months` (3 tháng), `pre1month` (1 tháng).

> Một ô `sales_*` được sinh dạng `key: value` mỗi dòng, ví dụ:
> ```
> preforevermonths: 60
> pre12months: 60
> pre3months: 10
> ```
> Quy ước theo data thực tế: đợt headline (50/60%...) áp cho lifetime + năm; gói ngắn (3 tháng) thường giữ mức nhẹ. Mức % cụ thể là **quyết định kinh doanh** — verify trước khi chạy.

## D. Chạy `generate.py` & quy ước sinh

**Cách chạy:**
```bash
python3 generate.py                                  # campaign đầu tiên trong data/campaigns/
python3 generate.py campaigns/<tên>.json             # chỉ định campaign
python3 generate.py campaigns/<tên>.json output.csv  # chỉ định cả output
```

**Tên banner tự sinh:**
```
daily_{position}_{PLATFORM}_{[country_]}{lang}_{DisplayName}
```
- `PLATFORM` = `IOS` / `Android` / `web`.
- `[country_]` chỉ xuất hiện khi country ≠ `vn` và ≠ `all` (vd `jp_vi`).
- VD: `daily_top1_IOS_vi_JLPT`, `daily_top1_Android_jp_id_campbaohiem`.

**Ảnh:** app = template + `.png`; web = template (đã có `.webp`). `{lang}` thay bằng mã ngôn ngữ.

**Link web:** `{web_base_url}/{locale}{path}` — đổi `web_base_url` trong `generate.py` cho đúng domain sản phẩm.

**Định dạng 1 ô banner** (nhiều banner nối bằng `#`):
```
name: daily_top1_IOS_vi_campbaohiem
package: 
link: https://example.com/upgrade
button: 
image: vi_camp.png
action: premium
description: 
title: 
```

## E. CSV xuất ra — 39 cột

| Nhóm | Cột | Task | Ghi chú |
|------|-----|------|---------|
| Định danh | `ten_chien_dich`, `ten_du_an` | — | Chỉ điền dòng đầu |
| Thị trường | `quoc_gia`, `ngon_ngu` | cả 2 | Segment |
| Thời gian | `start_ios/android/web`, `end_*` | cả 2 | Ngày + giờ |
| Meta | `status`, `daily` | cả 2 | |
| **Sale** | `sales_ios/android/web` | 2 | **% giảm giá** |
| **Sale** | `sub_ios/android/web` | 2 | **Gói subscription** |
| top1 | `top1_ios_list`, `top1_android_list`, `top1_web_list` | 1 | top1 đẩy vào cột **_list** (cột `top1_ios/android/web` trống) |
| top2 | `top2_ios`, `top2_android`, `top2_web` | 1 | |
| top3 | `top3_ios`, `top3_android` | 1 | Chỉ app |
| top4 | `top4_web` | 1 | Chỉ web |
| popup | `popup_ios`, `popup_android`, `popup_web` | 1 | |
| version | `version_ios/android/web` | — | Thường trống |

## F. Bắt đầu cho một dự án mới

Có **2 cách**. Dự án đã chạy banner trên hệ thống in-house thì **gần như luôn dùng Cách 1** (nhanh, không gõ tay).

### Cách 1 (khuyến nghị) — Nạp kho có sẵn từ CSV

Mỗi dự án đã có sẵn banner/sale trong hệ thống → **tải file CSV đó ra** rồi nạp vào tool. Không phải gõ tay từng banner.

```bash
python3 ingest.py <file-csv-tai-ve.csv>
```

→ Sinh ra file campaign JSON trong `data/campaigns/` (cờ `"_ingested": true`). File này **giữ nguyên** mọi banner + sale của CSV gốc, đã parse thành dạng dễ sửa.

Sau đó: **sửa trực tiếp** (đổi ngày, %, thêm/bớt banner...) → xuất lại CSV:

```bash
python3 generate.py campaigns/<file-vua-nap>.json output/<tên>_<ngày>.csv
```

> Cơ chế **passthrough**: nạp sao, xuất vậy (giữ nguyên URL ảnh, tên, action). Tool còn tự sửa lỗi data gốc thiếu dấu `#` ngăn cách giữa các banner. Không cần `banners.json` cho file đã nạp.

### Cách 2 — Dựng kho tay từ file mẫu (khi không có CSV sẵn)

Trong thư mục có 2 file mẫu làm **khung khởi đầu**. Đây **không phải điền 1 lần là xong** — bạn sẽ **add thêm nhiều banner & popup** vào, và **chỉnh các trường theo logic/quy ước sẵn có của dự án mình** (tên, action, link, ảnh... do dev định nghĩa).

| File mẫu | Dùng để làm gì |
|----------|----------------|
| `template_banners.json` | Khung kho banner — add dần **nhiều banner & popup** của dự án, chỉnh các trường (action, link, image...) theo quy ước dev |
| `template_campaign.json` | Khung 1 đợt chạy — điền ngày, thêm **nhiều thị trường**, và xếp các banner/popup vào từng vị trí theo logic của đợt |

### Làm theo 5 bước

1. Chép 2 file mẫu ra, đặt tên thật (ví dụ `banners.json` và `campaigns/dotsale_1106.json`).
2. Mở file kho, **add thêm từng banner & popup** của dự án (mỗi cái 1 khối như mẫu), chỉnh các trường (action, link, image...) theo quy ước dev. Banner mới thì thêm vào, **không xoá cái đã có**.
3. Mở file đợt chạy, điền **ngày chạy**, thêm **các thị trường** cần chạy, rồi xếp **banner/popup nào vào vị trí nào** theo logic của đợt.
4. Chạy câu lệnh sau để xuất ra file CSV:
   ```bash
   python3 generate.py campaigns/<tên-đợt>.json output/<tên-đợt>_<ngày>.csv
   ```
5. Mở CSV xem nhanh vài thị trường cho chắc → tải ảnh (đúng tên) lên hệ thống → import file CSV.

### Một banner trông thế nào khi ra 3 nền tảng

**Bạn khai báo trong kho** (1 banner cho app, 1 cho web — xem `template_banners.json`):
```json
"features":     { "vidu_banner": { "display_name": "ViduBanner", "action": "link",
                                    "link": "https://example.com/", "image_template": "{lang}_vidu" } },
"web_features": { "vidu_banner": { "display_name": "ViduBanner", "action": "link",
                                    "url": "https://example.com/", "image_template": "{lang}_vidu.webp" } }
```

**Khi chạy, banner đó tự sinh ra cho cả 3 nền tảng** (ví dụ thị trường `vn` + ngôn ngữ `vi`):

```
# iOS
name: daily_top1_IOS_vi_ViduBanner
image: vi_vidu.png          ← app dùng .png
action: link
link: https://example.com/

# Android
name: daily_top1_Android_vi_ViduBanner
image: vi_vidu.png          ← app dùng .png

# Web
name: daily_top1_web_vi_ViduBanner
image: vi_vidu.webp         ← web dùng .webp
```

> 👉 iOS và Android **dùng chung 1 khai báo** trong `features`. Web khai riêng trong `web_features`.
> Chỉ cần đặt khuôn ảnh 1 lần (`{lang}_vidu`), hệ thống tự điền tên ảnh cho mọi ngôn ngữ.

### ✅ Xem lại trước khi import
- [ ] Mọi banner gọi trong file đợt chạy đều **đã có** trong file kho.
- [ ] Tên banner trong CSV đúng kiểu (mở xem vài thị trường).
- [ ] Đã có đủ ảnh theo khuôn `{lang}_...` (app `.png`, web `.webp`).
- [ ] Ngày/giờ đặt đúng ý (daily nền = ngày quá khứ; sale = đúng đợt).
- [ ] Cột sale (`sales_*`, `sub_*`) điền đúng nếu đợt có sale.
- [ ] File CSV đặt tên có ngày, **không ghi đè** bản cũ.

## G. 8 trường của 1 banner — & lưu ý "mỗi dự án 1 kiểu"

Mỗi banner trong CSV có 8 trường. **Giá trị hợp lệ của từng trường do dev mỗi dự án tự định nghĩa** — nên trước khi làm cho 1 dự án mới, phải biết quy ước riêng của dự án đó (đặc biệt là `action` và format `name`).

| Trường | Là gì | Phụ thuộc dự án? |
|--------|-------|------------------|
| `name` | Tên định danh banner | ✅ Format do dev quy định (vd `daily_{position}_{platform}_{lang}_{tên}`) |
| `package` | Package ID / app ID (khi mở app hoặc store) | ✅ Theo app dự án quảng bá |
| `link` | URL đích hoặc deeplink khi bấm | ✅ Domain + path theo dự án |
| `button` | Chữ trên nút CTA | Tùy banner (thường trống nếu không có nút) |
| `image` | Tên file ảnh | ✅ Quy ước đặt tên ảnh theo dự án |
| `action` | Loại hành động khi bấm | ✅ **Dev định nghĩa danh sách action** (vd `link`, `test`, `premium`, `package`, `event_rule`...) |
| `description` | Mô tả (chủ yếu cho banner cross-promo) | Tùy |
| `title` | Tiêu đề (chủ yếu cho cross-promo) | Tùy |

→ **Kết luận:** không có format chung cho mọi dự án. Khi bắt đầu 1 dự án mới, **input cho trợ lý phải kèm quy ước của dự án đó**. Dùng prompt mẫu ở mục H.

## H. Prompt mẫu — khởi tạo cho dự án mới

Copy prompt dưới, điền `[...]` theo quy ước dev cung cấp, rồi gửi cho trợ lý trước khi nhờ setup banner:

```
Mình bắt đầu dùng hệ thống banner/sale cho dự án [TÊN DỰ ÁN].
Quy ước của dự án này như sau:

1. Domain web (web_base_url): [vd https://example.com]
2. Ngôn ngữ hỗ trợ + locale: [vd vi→vi-VN, en→en-US, id→id-ID, zh-TW→zh-TW]
3. Danh sách thị trường (country + language): [vd vn-vi, jp-vi, jp-id, all-en]
4. Các ACTION hợp lệ (dev định nghĩa) + ý nghĩa:
   - [link] = mở URL
   - [test] = mở bài test
   - [premium]/[event_rule] = mở trang nâng cấp/sự kiện
   - [package] = mở app/store theo package id
   - [...thêm action khác nếu có]
5. Format tên banner (name): [vd daily_{position}_{PLATFORM}_{[country_]}{lang}_{DisplayName}]
6. Quy ước tên ảnh: [vd {lang}_{tên}; app đuôi .png, web đuôi .webp]
7. Placement có: [top1, top2, top3, top4, popup] — vị trí nào cho app, vị trí nào cho web
8. Cột sale: sales_* = [% giảm / giá / ...], sub_* = [gói subscription / ...]

Việc cần làm: [vd thêm banner X vào top1 cho thị trường vn-vi ...]
```

> **Lưu ý vận hành** (luôn áp dụng cho mọi dự án):
> - "Thêm" = giữ cái cũ + thêm mới; chỉ xoá khi nêu **tên cụ thể**.
> - Mỗi lần sửa → tạo **file CSV mới** có ngày ở cuối, không ghi đè.
> - Daily baseline để ngày quá khứ; sale để ngày cụ thể đè lên (verify theo từng hệ thống).
