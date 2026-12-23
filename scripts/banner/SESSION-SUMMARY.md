# Banner Daily — Hệ thống tự động hóa

> **Ngày:** 16-17/04/2026 | **Thực hiện:** ducnd + Claude Code
> **Mục tiêu:** Giảm effort setup banner daily từ ~210 ô CSV thủ công xuống còn sửa 1 file config + chạy 1 lệnh.

---

## Vấn đề trước đây

| Pain point | Chi tiết |
|---|---|
| Quá nhiều ngôn ngữ/quốc gia | 18 ngôn ngữ × custom markets (jp_vi, jp_id, jp_zh-TW...) = 22 dòng CSV |
| Nhiều vị trí banner | top1, top2, top3, top4, popup × 3 platform (iOS, Android, Web) |
| Mỗi banner nhiều trường | name, package, link, button, image, action, description, title — mỗi trường có rule riêng |
| Dễ sai khi edit thủ công | Copy-paste text block dài, khó review, sai naming convention |
| Mất thời gian khi đổi campaign | Phải sửa ~210 ô mỗi lần |

## Giải pháp

Tách CSV khổng lồ thành **2 file JSON config dễ đọc** + **1 script Python** tự generate CSV.

```
Trước:  Edit CSV thủ công (22 dòng × 30 cột)  →  Upload Adsinhouse
Sau:    Sửa JSON config  →  Chạy 1 lệnh  →  CSV sẵn sàng  →  Upload Adsinhouse
```

## Files đã tạo

```
scripts/banner/
├── generate.py                           # Script generate CSV
├── HUONG-DAN.md                          # Hướng dẫn cho Marketing (không cần biết code)
├── SESSION-SUMMARY.md                    # File tóm tắt này
├── data/
│   ├── banners.json                      # Kho banner: 4 features, 6 cross-apps, 5 web features
│   └── campaigns/
│       ├── daily_buy1get1.json           # Campaign Buy1Get1 (mẫu gốc)
│       └── daily_golden_week.json        # Campaign GoldenWeek (test)
└── output/
    └── Mazii_Daily_GoldenWeek.csv        # CSV output mẫu
```

## Files đã sửa

- `.claude/skills/per-iam-specialist/SKILL.md` — Thêm **Mode 4: Banner Setup** vào In-App Marketing Specialist skill

## Quy tắc hệ thống

### Naming convention
```
iOS:     daily_{vị_trí}_IOS_{[quốc_gia_]}{ngôn_ngữ}_{tên}
Android: daily_{vị_trí}_Android_{[quốc_gia_]}{ngôn_ngữ}_{tên}
Web:     daily_{vị_trí}_web_{[quốc_gia_]}{ngôn_ngữ}_{tên}
```
- Quốc gia prefix chỉ khi ≠ "vn" và ≠ "all" (VD: `daily_top1_IOS_jp_vi_handwrite`)

### Image convention
| Loại | Pattern | Ví dụ |
|---|---|---|
| Feature app | `{lang}_{feature}.png` | `vi_handwrite.png` |
| Feature web | `{lang}_{feature}.webp` | `vi_handwrite.webp` |
| Event app | `{lang}_{event}.png` | `vi_goldenweek.png` |
| Event web | `{lang}_{event}.webp` | `vi_goldenweek.webp` |
| Cross-app top1 | `{lang}_{app}.png` | `vi_Ezami.png` |
| Cross-promo top3 | `{AppName}.png` (logo, không theo lang) | `MaziiKanji.png` |

### CSV columns
- `top1_ios_list`, `top1_android_list`, `top1_web_list` = cột chứa danh sách banner (phân cách bằng `#`)
- `top1_ios`, `top1_android`, `top1_web` = để trống
- `popup_app/web` = hỗ trợ, cấu hình trong campaign JSON
- `sales`, `sub`, `version` = để trống (dự phòng tương lai)

## Cách dùng

### Cách 1: Nhờ Claude
> "Setup banner cho campaign X, ngày Y-Z, markets VN/JP có sale"

### Cách 2: Tự sửa
1. Mở `scripts/banner/data/campaigns/<tên>.json`
2. Sửa dates, event banner, market priorities
3. Chạy: `python3 scripts/banner/generate.py campaigns/<tên>.json`
4. Lấy CSV ở `scripts/banner/output/`

### So sánh effort

| Task | Trước | Sau |
|---|---|---|
| Đổi campaign | ~210 ô | Sửa tên + ngày + ảnh trong JSON |
| Đổi thứ tự banner 1 market | Tìm dòng, sắp lại text block | Sửa 1 dòng `"top1_app": [...]` |
| Bật/tắt sale 1 market | Thêm/xóa banner trong text block | `"has_event": true/false` |
| Thêm ngôn ngữ mới | Thêm 1 dòng 30 cột | Vài dòng localization + 1 market entry |

## Cross-app có sẵn trong catalog

| ID | App | Dùng ở |
|---|---|---|
| `mazii_kanji` | Mazii Kanji | top3 |
| `heyjapan` | HeyJapan | top3 |
| `migii_jlpt` | Migii JLPT | top3 |
| `todaii_japanese` | Todaii Japanese | top3 |
| `hanzii` | Hanzii | top3 |
| `ezami` | Ezami | top1 (cross-app link) |
| `todaii_super` | Todaii Super | top1 (cross-app package) |
