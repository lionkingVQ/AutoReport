# Hướng dẫn hệ thống Banner Daily

> Dành cho Marketing — không cần biết code.

---

## Hệ thống này làm gì?

**Trước đây:** Mỗi lần đổi campaign, phải sửa tay file CSV khổng lồ (22 dòng × 30 cột, mỗi ô là 1 khối text dài). Dễ sai, mất thời gian.

**Bây giờ:** Mở trang web trên máy → kéo thả chỉnh banner → bấm nút → ra CSV.

```
Mở Banner Editor → Chỉnh sửa trực quan → Save & Generate CSV → Upload Adsinhouse → Lên app
```

---

## Cấu trúc file

```
scripts/banner/
├── server.py                     ← Bật server (chạy 1 lần)
├── editor.html                   ← Giao diện web (không cần mở trực tiếp)
├── generate.py                   ← Script tạo CSV (không cần mở)
├── data/
│   ├── banners.json              ← Kho banner (features, cross-app, localization)
│   └── campaigns/
│       └── <tên_campaign>.json   ← Config từng campaign
└── output/                       ← CSV + HTML output
```

---

## Cách dùng — Banner Editor (Khuyến nghị)

### Bước 1 — Bật server

Mở **Terminal** trong VSCode (menu: **Terminal → New Terminal**), gõ:

```
python3 scripts/banner/server.py
```

Trình duyệt tự mở tại `http://localhost:5111`. Nếu không tự mở, copy link paste vào Chrome.

### Bước 2 — Chọn campaign

Trang chủ hiện danh sách campaigns. Click vào campaign muốn chỉnh sửa.

- **+ Tạo campaign mới** — tự copy toàn bộ settings từ campaign gần nhất, chỉ đổi tên
- **✕** — xóa campaign (có xác nhận)

### Bước 3 — Chỉnh sửa trên Editor

Editor có **2 tab**:

#### Tab Campaign — chỉnh market priorities

| Thao tác | Cách làm |
|----------|----------|
| Đổi thứ tự banner | Kéo thả badge sang vị trí mới |
| Bỏ banner | Click **×** trên badge |
| Thêm banner | Click **+** → chọn từ danh sách |
| Bật/tắt event 1 market | Toggle checkbox **Event** bên phải |
| Chọn event platform | Checkbox **iOS / Android / Web** ở phần Event Banner |
| Đổi ngày campaign | Sửa trực tiếp ô Start / End |

Mỗi market hiện 2 dòng riêng cho **iOS** và **Android** — banner event bị gạch ngang ở platform nào bị tắt.

#### Tab Banner Catalog — chỉnh kho banner

| Thao tác | Cách làm |
|----------|----------|
| Sửa thông tin banner | Sửa trực tiếp các ô (Display, Action, Image, Package ID...) |
| Sửa localization cross-promo | Click "Localization (X ngôn ngữ)" → sửa title/description/button per language |
| Thêm banner mới | Click **+ Thêm** ở cuối mỗi section → tự thêm vào tất cả markets |
| Xóa banner | Click **Xóa** → tự xóa khỏi tất cả markets |

### Bước 4 — Save & Generate

| Nút | Tác dụng |
|-----|---------|
| **Save** | Ghi banners.json + campaign.json vào máy |
| **Save & Generate CSV** | Save + tạo CSV vào `scripts/banner/output/` |
| **Download CSV** | Tải CSV về máy qua browser (không cần save trước) |
| **JSON** | Tải campaign JSON về (backup) |
| **Save Banners** (tab Catalog) | Ghi banners.json vào máy |

### Bước 5 — Tắt server

`Ctrl+C` trong Terminal.

---

## Cách dùng — Nhờ Claude

Nói trực tiếp trong chat:

> "Setup banner cho campaign Golden Week Sale, từ 1/7 đến 5/7, markets VN JP TW ID có sale"

> "Đổi thứ tự banner JP: đưa AI lên đầu, bỏ handwrite"

> "Thêm banner tính năng Mazii Quiz vào tất cả markets"

Claude sửa config và generate CSV giúp.

---

## Cách dùng — Chạy lệnh Terminal

Nếu chỉ cần generate CSV (đã sửa config xong):

```
python3 scripts/banner/generate.py                                    # Campaign mặc định
python3 scripts/banner/generate.py campaigns/daily_golden_week.json   # Chỉ định campaign
```

CSV xuất ra `scripts/banner/output/`.

---

## Các banner ID có sẵn

### Feature banners (dùng trong top1, top2)

| ID | Tính năng | Action | Image pattern |
|----|-----------|--------|---------------|
| `imagetrans` | Dịch ảnh / Camera | camera | `{lang}_imagetrans.png` |
| `jlpt` | Luyện thi JLPT | test | `{lang}_JLPT.png` |
| `ai` | Mazii AI Chat | conversation | `{lang}_AI.png` |
| `handwrite` | Viết tay Kanji | handwrite | `{lang}_handwrite.png` |

### Cross-app banners (dùng trong top1)

| ID | App | Action | Image pattern |
|----|-----|--------|---------------|
| `ezami` | Ezami | link | `{lang}_Ezami.png` |
| `todaii_super` | Todaii Super | package | `{lang}_todaii_super.png` |

### Cross-promo banners (dùng trong top3)

| ID | App | Image |
|----|-----|-------|
| `mazii_kanji` | Mazii Kanji | `MaziiKanji.png` |
| `heyjapan` | HeyJapan | `HeyJapan.png` |
| `migii_jlpt` | Migii JLPT | `MigiiJLPT.png` |
| `todaii_japanese` | Todaii Japanese | `Todaii.png` |
| `ezami` | Ezami | `Ezami.png` |
| `hanzii` | Hanzii | `Hanzii.png` |

### Web features (dùng trong top1_web, top2_web)

| ID | Trang web | Image pattern |
|----|-----------|---------------|
| `news` | Trang tin tức | `{lang}_news.webp` |
| `jlpt` | Trang luyện thi | `{lang}_JLPT.webp` |
| `ai` | Trang AI chat | `{lang}_AI.webp` |
| `handwrite` | Trang viết tay | `{lang}_handwrite.webp` |
| `imagetrans` | Trang dịch | `{lang}_imagetrans.webp` |

### Từ khóa đặc biệt

| ID | Ý nghĩa |
|----|---------|
| `event` | Banner sự kiện hiện tại — lấy từ phần Event Banner |
| `event_static` | Banner sự kiện chỉ hiện hình, không action (web top4) |

---

## Quy tắc đặt tên

### Tên banner trong CSV

```
daily_{vị_trí}_{Platform}_{[quốc_gia_]}{ngôn_ngữ}_{tên_banner}
```

- **Platform:** `IOS`, `Android`, `web`
- **Quốc gia** chỉ xuất hiện khi là market cụ thể (VD: `jp`). Với `vn` và `all` — bỏ.

| Ví dụ | Kết quả |
|-------|---------|
| top1, iOS, JP, vi, handwrite | `daily_top1_IOS_jp_vi_handwrite` |
| top1, Android, JP, vi, handwrite | `daily_top1_Android_jp_vi_handwrite` |
| top2, iOS, VN, vi, JLPT | `daily_top2_IOS_vi_JLPT` |
| top3, iOS, all, en, MzKanji | `daily_top3_IOS_en_appcheoMzKanji` |

### Tên ảnh

| Loại | Pattern | Ví dụ |
|------|---------|-------|
| Feature app | `{lang}_{feature}.png` | `vi_handwrite.png` |
| Feature web | `{lang}_{feature}.webp` | `vi_handwrite.webp` |
| Event app | `{lang}_{event}.png` | `vi_goldenweek.png` |
| Event web | `{lang}_{event}.webp` | `vi_goldenweek.webp` |
| Cross-app top1 | `{lang}_{app}.png` | `vi_Ezami.png` |
| Cross-promo top3 | `{AppName}.png` (logo) | `MaziiKanji.png` |

---

## Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách sửa |
|-----|-------------|----------|
| `Address already in use` | Server đang chạy rồi | Tắt server cũ (`Ctrl+C`) hoặc đóng terminal cũ |
| Trang trắng | Chưa bật server | Chạy `python3 scripts/banner/server.py` trước |
| Banner không hiện trong CSV | ID chưa có trong banners.json | Thêm qua tab Banner Catalog |
| Ảnh trống | Ngôn ngữ chưa có image | Thêm ảnh cho ngôn ngữ đó |
| Save failed | Server đã tắt | Bật lại server |

---

## Tổng kết

| Task | Trước (CSV thủ công) | Bây giờ (Banner Editor) |
|------|---------------------|------------------------|
| Đổi campaign | Sửa ~210 ô | Tạo mới 1 click, chỉ đổi tên + ngày |
| Đổi thứ tự banner | Tìm dòng, sắp text block | Kéo thả trên web |
| Bật/tắt event | Thêm/xóa text block 6 markets | Toggle checkbox |
| Thêm banner mới | Chèn vào 22 dòng | Thêm 1 lần, tự fill tất cả markets |
| Generate CSV | Không có | Bấm 1 nút |
| Review trước khi upload | Đọc CSV thô | Nhìn trực quan trên editor |
