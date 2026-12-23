# Ảnh giao diện app — nguyên liệu cho ảnh cửa hàng

> **Loại:** Product Info
> **Cập nhật:** 09/09/2026 | **Nguồn:** ảnh chụp bản đang bán iOS 2.10.4, ngày 23/08 và 26/08/2026; bộ Đài Loan ngày 04/09 (`zh-TW/`, `vi/cpp-tw/`) và 05/09/2026 (`en/tw/`)
> **Yêu cầu bởi:** Leader MKT - Lương Thân
> Bộ dựng ảnh cửa hàng ghép ảnh trong đây vào khung điện thoại. Tên file là hợp đồng — sai tên là bộ dựng **dừng**, không bốc ảnh khác thay.

---

## Quy ước tên

```
app-ui/<ngôn ngữ>/<NN>-<tên-màn-hình>.png
```

- `<NN>` — hai chữ số, là **vị trí** trong bộ ảnh. Vai trò kể chuyện (mở đầu, làm rõ, khác biệt, chiều sâu, chuyển hoá, tin cậy, hành động) gắn vào **vị trí**, không gắn vào màn hình. Vì vậy tên file **không** chứa tên vai trò.
- `<tên-màn-hình>` — chữ thường, gạch nối, nói **chức năng**, không phụ thuộc ngôn ngữ. Cùng một màn thì cùng một tên ở mọi ngôn ngữ.
- Số phải **liên tục từ 01**. Đứt ở đâu, bộ ảnh dừng ở đó — không dồn ảnh lên lấp chỗ trống.
- `shared/` là đường lùi khi một ngôn ngữ thiếu ảnh. **Đang cố ý để trống**: một ảnh sai ngôn ngữ lọt lên cửa hàng còn tệ hơn thiếu ảnh.
- `_pending/` **không** được bộ dựng đọc. Đây là chỗ để ảnh chưa dùng được, kèm lý do trong tên file.

---

## Đang có gì

### `vi/` — 5 màn sạch, đủ dựng một bộ

| File | Màn hình | Vai trò theo vị trí |
|---|---|---|
| `01-translate-result.png` | Dịch xong, có bản dịch + từ vựng đề xuất + "Lưu tất cả" | mở đầu |
| `02-save-one-tap.png` | Bảng "Lưu vào bộ thẻ" | làm rõ |
| `03-read-paste.png` | "Đọc & Học" — dán bài rồi chạm từ để tra | khác biệt |
| `04-how-it-works.png` | "Sẵn sàng rồi! / Panji hoạt động thế này" — Dịch → Lưu → Ghi nhớ | chiều sâu |
| `05-daily-reminder.png` | "Panji nhắc bạn thế nào" — chọn giờ nhắc | chuyển hoá |

### `en/` — 1 màn sạch ở cấp gốc, CHƯA đủ dựng bộ tiếng Anh toàn cầu

| File | Màn hình |
|---|---|
| `01-translate-result.png` | Translate xong, `你好 → Chào bạn` + Suggested vocabulary |

### `zh-TW/` — 6 màn + 2 bản phụ, dựng được nhưng CHƯA xuất bản được

Chụp 04/09/2026, kéo về từ Drive (bản gốc giữ ở `Raw Data/UA/ASO/tw-app-ui-2026-09/`).

| File | Màn hình |
|---|---|
| `01-how-it-works.png` | `準備好了！` — 翻譯 → 收藏 → 複習 |
| `02-translate-result.png` | Dịch Nhật → Trung + 推薦詞彙 |
| `03-word-detail.png` | Chi tiết từ `よっ` — đọc âm, nghĩa, ví dụ |
| `04-deck-list.png` | Sổ từ `我的日語詞彙量` |
| `05-flashcard.png` | Thẻ ôn `続けれ` |
| `06-read-paste.png` | Đọc và học một đoạn tiếng Nhật |
| `03-word-detail-alt1.png` · `04-deck-list-alt1.png` | Bản phụ cho bộ chữ trung tính |

> **CHƯA dùng cho bản chốt — phải chụp lại BẢY ảnh.** `02`→`06` **cùng hai bản phụ** `03-word-detail-alt1` và `04-deck-list-alt1` (cùng phiên chụp nên cùng tình trạng) đang là **giao diện giản thể** (`翻译`, `读音`, `还没`/`记住了`, `阅读学习`, `提取词汇`). Phải đổi ngôn ngữ app sang `繁體中文` rồi chụp lại cả bảy.
>
> **Khung `01` là việc của Product, không phải việc chụp lại.** Onboarding in tên cơ chế ôn (`透過間隔複習法每天複習`) — `brand-voice-panji.md` cấm số 1. Chụp lại bao nhiêu lần cũng còn dòng đó; phải sửa chuỗi trong app, hoặc chọn màn khác làm khung mở.
>
> Chi tiết + ngưỡng phân định Chặn/Vết: `Reports/ASO/tw/2026/09/tw_aso_all_20260904_screenshot-review_2026-09.md`.

### `vi/cpp-tw/` — bộ tiếng Việt dành cho trang sản phẩm riêng ở Đài Loan

Cùng sáu màn như `zh-TW/` nhưng giao diện tiếng Việt, cho nhóm người Việt đang sống ở Đài. **Để riêng trong thư mục con** vì `vi/01..05` là bộ của gian hàng tiếng Việt toàn cầu đang dùng — hai bộ nằm chung một cấp là bộ dựng bốc sai ảnh. Bộ chữ trỏ tới bằng đường dẫn con (`"screen": "cpp-tw/01-how-it-works"`).

> **CHƯA dùng cho bản chốt.** Màn `03-word-detail.png` có câu ví dụ trả về **giản thể** trong khi ô ngôn ngữ đặt `Trung (Phồn thể)`.

### `en/tw/` — bộ tiếng Anh cho gian hàng Đài Loan (bộ SS4)

Chụp 05/09/2026, kéo về từ Drive thư mục `EN_TW (bộ SS4)` (bản gốc giữ ở `Raw Data/UA/ASO/tw-app-ui-2026-09/EN_TW (bộ SS4)/`). Sáu màn, ảnh gốc 1179×2556. Cùng sáu tên file như `zh-TW/`; **để riêng trong thư mục con** vì `en/01-translate-result.png` là ảnh của gian hàng tiếng Anh toàn cầu — hai bộ nằm chung một cấp là bộ dựng bốc sai ảnh. Bộ chữ trỏ tới bằng đường dẫn con (`"screen": "tw/01-how-it-works"`).

| File | Màn hình |
|---|---|
| `01-how-it-works.png` | `You're all set! / Here's how Panji works` — Translate → Save → Review |
| `02-translate-result.png` | `Chinese (Tradit… → English`, có Suggested vocabulary |
| `03-word-detail.png` | Chi tiết chữ Hán — Pinyin, Meaning, Examples, Character breakdown |
| `04-deck-list.png` | `Word List` |
| `05-flashcard.png` | Thẻ ôn `未 · wèi` — `Not yet` / `Got it` |
| `06-read-paste.png` | Dán bài rồi chạm từ để tra |

> **Giao diện đúng tiếng Anh** — menu, nhãn và nút đều tiếng Anh, không lẫn giản thể như bộ `zh-TW/`. Nội dung *trong* ảnh là tiếng Trung (khung 02 dịch `Chinese (Traditional) → English`, khung 03 tra thành ngữ, khung 05 là thẻ chữ Hán) — đúng với bộ chữ SS4, vốn nói về dịch và học tiếng Nhật – Trung.
>
> **CHƯA dùng cho bản chốt — ba chỗ trong nội dung ảnh.** Soi từng ảnh 09/09:
>
> | Khung | Đang có gì | Vì sao thành vấn đề |
> |---|---|---|
> | `04-deck-list` | Nghĩa của từ hiện **tiếng Việt**: `vị; chưa` · `đến; tới (từ chỗ khác đến chỗ người nói)` · `hợp tác` | Cả gian hàng là tiếng Anh; một khung hiện nghĩa tiếng Việt đọc như ảnh chụp sai máy |
> | `06-read-paste` | Đoạn văn phồn thể kết thúc bằng một từ tiếng Việt sót lại: `。Phiên` | Chữ sót của lần dán trước, thấy rõ ở cỡ ảnh cửa hàng |
> | `03-word-detail` | Câu ví dụ trả về **giản thể** (`别怕困难，勇敢迈步…`) dù đang tra thành ngữ phồn thể | Cùng lỗi với `zh-TW/` và `vi/cpp-tw/03`: đặt phồn thể mà trả giản thể |
>
> Chụp lại **hai** ảnh là xong hai chỗ đầu (`04` đổi ngôn ngữ nghĩa sang tiếng Anh, `06` dán lại đoạn sạch). Chỗ thứ ba là năng lực app, không chụp lại được.

---

## Còn thiếu gì

Bộ dựng cần **tối thiểu 4 khung liên tục**. Danh sách phải chụp:

| Ngôn ngữ | Cần chụp | Vì sao chưa có |
|---|---|---|
| `en` (cấp gốc, cho gian hàng tiếng Anh toàn cầu) | 02 lưu thẻ · 03 đọc bài · 04 cách hoạt động · 05 nhắc học | ảnh hiện có có tên bộ thẻ gõ bừa (`fhjk`). Bộ `en/tw/` đủ sáu màn nhưng dành riêng cho gian hàng Đài Loan |
| `vi` | 06 danh sách bộ thẻ · 07 ôn tập · 08 chụp ảnh dịch | ảnh danh sách bộ thẻ có tên `asdgjdjs` và "0 thẻ" |
| `ja` | toàn bộ | chưa chụp |
| `zh-TW` | chụp lại **7 ảnh**: 02→06 + `03-word-detail-alt1` + `04-deck-list-alt1`, với giao diện app đặt `繁體中文` | bộ 04/09/2026 chụp khi app đang ở giản thể |
| `zh-TW` · `vi` · `vi/cpp-tw` | khung `01` — **Product sửa chuỗi trong app**, không chụp lại được | onboarding in tên cơ chế ôn, cấm số 1 |
| `vi/cpp-tw` | chụp lại 03 với câu ví dụ phồn thể | app trả nghĩa giản thể ở chiều Trung→Việt |
| `en/tw` | chụp lại **2 ảnh**: `04-deck-list` với nghĩa tiếng Anh, `06-read-paste` với đoạn văn sạch | bộ 05/09 chụp khi ngôn ngữ nghĩa còn đặt tiếng Việt, và đoạn dán còn sót chữ `Phiên` |

App có 17 ngôn ngữ giao diện nên chụp `ja` và `zh-TW` chỉ là đổi ngôn ngữ trong app rồi chụp lại đúng dãy màn.

---

## Điều kiện chụp

**Máy và kích thước.** iPhone 16 Pro Max hoặc 17 Pro Max — ảnh ra **1320×2868**. Ảnh hiện có là 1125×2436, vẫn dùng được (không bị cổng nào chặn, và khung hiển thị cuối chỉ ~909×1967 nên mắt không thấy mờ), nhưng chụp đúng 1320×2868 thì bỏ được một lần phóng ảnh không cần thiết.

**Dữ liệu trong app phải trông thật.** Đây là điều kiện làm hỏng nhiều ảnh nhất:

- Tên bộ thẻ phải là tên người thật đặt: `Tiếng Nhật hằng ngày`, `JLPT N3`, `Anime & Manga`, `Tiếng Trung thương mại`. Không `asdgjdjs`, không `fhjk`, không `asdf`.
- Bộ thẻ phải có thẻ — không có "0 thẻ".
- Một bộ thẻ không được chứa cùng một từ hai lần.
- Số thẻ tới hạn khác 0 và không tròn trịa.

**Màn hình phải sạch chrome.**

- Tắt hết lớp hướng dẫn ("1/6 Bắt đầu bằng một câu", "Bỏ qua").
- Bàn phím đóng.
- Không thông báo đỏ trên icon chat.
- Không toast đang hiện — riêng toast "đã lưu" còn đang dùng màu xanh lá lệch hệ nhận diện.

**Thanh trạng thái.** Giữ thanh trạng thái thật của iOS, nhưng để giờ và pin **giống nhau trên cả bộ**. Một bộ có ba ảnh `14:53 · 49%` và năm ảnh `23:15 · 64%` trông như bị chắp vá.

**Riêng tư.** Không tên người thật, không ảnh đại diện thật, không banner quảng cáo của hãng khác trong ảnh.

**Chế độ màu.** Chụp ở chế độ tối — đúng giao diện thật của app. Cả hai biến thể ảnh cửa hàng (nền kem và nền tối) đều dùng chung một bộ ảnh giao diện này; khác nhau chỉ ở dải chữ và nền phía sau điện thoại.
