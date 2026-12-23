# App UI Assets — ảnh chụp UI app thật (naming convention + danh sách screen)

Thư mục chứa ảnh chụp UI app thật để composite vào device frame trong screenshot ASO.
Ảnh UI là **đầu vào quyết định chất lượng** và là **blocker chính** nếu thiếu (xem `.claude/skills/designer-aso/references/intake-ui-assets.md`).

---

## 1. Naming convention (đầy đủ — 1 screen × nhiều ngôn ngữ)

```text
references/product-info/app-ui/<locale>/<NN>-<screen-id>[.<platform>][.<theme>].png
```

| Thành phần | Bắt buộc | Quy tắc | Ví dụ |
|--|--|--|--|
| `<locale>` | ✔ | Mã locale store (bảng §2). Cùng 1 screen ở nhiều ngôn ngữ = **cùng `<NN>-<screen-id>`, khác thư mục locale** | `th/`, `ko-KR/` |
| `<NN>` | ✔ | 2 chữ số = **thứ tự kể chuyện ASO** (01 = hero). Cố định theo screen-id, KHÔNG đổi giữa các locale | `01` |
| `<screen-id>` | ✔ | Tên logic **ổn định, KHÔNG phụ thuộc ngôn ngữ**, kebab-case, mô tả CHỨC NĂNG màn hình (không mô tả caption) | `dictionary-search` |
| `.<platform>` | tùy | Chỉ thêm khi UI iOS vs Android khác nhau đáng kể ở màn đó. Bỏ trống = dùng chung | `.ios` / `.android` |
| `.<theme>` | tùy | Chỉ khi có bản sáng/tối riêng | `.dark` |

**Nguyên tắc cốt lõi:** `<screen-id>` là **khóa bất biến** — 1 màn hình logic mang đúng 1 id ở mọi ngôn ngữ/nền tảng. Manifest chỉ tham chiếu **tên logic** (vd `01-dictionary-search.png`); intake resolve theo thứ tự: `app-ui/<locale>/<name>` → fallback `app-ui/shared/<name>`.

> Nhân bản đa ngôn ngữ = copy cây screen-id sang thư mục locale mới, chụp lại đúng các id đó. KHÔNG đặt tên theo caption/nội dung chữ (chữ đổi theo ngôn ngữ, id thì không).

## 2. Bảng mã locale

| Locale (thư mục) | Ngôn ngữ | Store dùng |
|--|--|--|
| `vi` `ja` `id` `en` | Việt / Nhật / Indonesia / English | (đã có) |
| `zh-TW` | Trung phồn thể (Đài) | (đã có) |
| `th` | Thái | **mới — cần bổ sung** |
| `ko-KR` | Hàn | **mới — cần bổ sung** |
| `my-MM` | Miến (Myanmar) | **mới — cần bổ sung** |
| `ne-NP` | Nepali | **mới — cần bổ sung** |
| `shared` | UI dùng chung (icon-led / không chữ) | fallback |

## 3. Bộ screen chuẩn — DICTIONARY-HERO (GTM)

> 4 thị trường TH/KR/MM/NP đang ở giai đoạn **GTM** → hero = **key feature = DICTIONARY** (tra từ), KHÔNG lead bằng angle ngách. JLPT/cộng đồng là bổ trợ. Thứ tự dưới = thứ tự kể chuyện listing.

**Bộ 8 screen bắt buộc** (dictionary-hero; 01–05 xoay quanh sức mạnh tra từ, 06–08 học tập/giá trị):

| NN | screen-id | Nội dung màn hình cần chụp | Vai trò |
|--|--|--|--|
| 01 | `dictionary-search` | **HERO** — màn tra từ: gõ 1 từ Nhật → ra nghĩa tức thì (list kết quả rõ ràng) | Key feature, ấn tượng đầu |
| 02 | `word-detail` | Chi tiết 1 từ: nghĩa, ví dụ câu, phát âm, cách dùng | Chiều sâu từ điển |
| 03 | `kanji-lookup` | Tra Hán tự: chi tiết kanji + bộ thủ | Chiều sâu (kanji) |
| 04 | `handwriting-voice` | Tra bằng **viết tay + giọng nói** (nhiều cách tra) | Củng cố hero: "cách nào cũng tra được" |
| 05 | `camera-ocr` | Quét camera/ảnh → tra & dịch (OCR) | Tiện ích tra nhanh |
| 06 | `notebook-flashcard` | Sổ tay lưu từ + flashcard ôn tập | Học tập / giữ chân |
| 07 | `jlpt` | Thi thử / thư viện JLPT N5–N1 | **Bổ trợ** (không lead) |
| 08 | `offline` | Dùng offline mọi lúc, không cần mạng | **Value prop closer** (GTM-safe, không phụ thuộc community) |

*Cả 8 screen 01–08 đều bắt buộc. **Đã bỏ `community`** — thị trường GTM chưa chắc có cộng đồng hoạt động, tránh show màn rỗng; thay bằng `offline` (giá trị cụ thể, dùng được ngày 1). Nếu muốn đổi 08 → có thể dùng `grammar` (ngữ pháp) hoặc `example-sentences` (mẫu câu). Bộ EN cũ (`en/01-hook-dictionary`…) chỉ dùng tham chiếu bố cục, KHÔNG copy màn community.*

## 4. Cần chụp gì cho 4 thị trường mới (để bổ sung)

Chụp **bộ 8 screen 01–08 ở trên, trong UI của TỪNG locale**, đặt vào đúng thư mục:

| Thị trường | Thư mục | Screens cần | Ghi chú |
|--|--|--|--|
| Thái Lan | `th/` | 01→08 | — |
| Hàn Quốc | `ko-KR/` | 01→08 | — |
| Myanmar | `my-MM/` | 01→08 | Font Miến trên ảnh chụp phải là **Unicode chuẩn** (không Zawgyi) |
| Nepal | `ne-NP/` | 01→08 | — |

**Quan trọng — phụ thuộc gate ngôn ngữ:** màn `01/02` (tra từ + chi tiết) thể hiện **nghĩa từ**. Nếu app chỉ có nghĩa Nhật→Anh (chưa có Nhật→bản ngữ) thì ảnh chụp sẽ hiện nghĩa tiếng Anh dù giao diện là bản ngữ → cần Product xác nhận app có nghĩa bản ngữ cho từng nước trước khi coi ảnh là "chuẩn để ship". Nếu 1 màn không đổi theo ngôn ngữ (vd viết tay) → có thể để `shared/`.

## 5. Yêu cầu ảnh (bắt buộc)

- **PNG**, độ phân giải **≥ vùng app-zone px** của khung render (tránh upscale mờ); tỉ lệ ≈ device-frame nội bộ (~0.45–0.46, cao ≈ 2.15–2.2× rộng) để `object-fit: cover` không cắt mất nội dung rìa (tab bar/CTA).
- **KHÔNG dính banner quảng cáo bên thứ 3** (chụp từ tài khoản Premium/tắt ads, hoặc crop bỏ 15–20% đáy nếu có banner).
- Placeholder wireframe chỉ để duyệt bố cục — **KHÔNG dùng cho bản Finalized**.
