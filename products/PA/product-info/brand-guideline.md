# Panji — Bộ nhận diện thương hiệu

> **Loại:** Product Info
> **Cập nhật:** 27/08/2026 | **Nguồn:** đo pixel trực tiếp trên bản đang bán (iOS 2.10.4) — 14 ảnh giao diện thật + 5 khung ảnh cửa hàng mẫu, lưu tại [`app-ui/`](app-ui/) và [`aso-screenshot-examples/`](aso-screenshot-examples/) + ba báo cáo nghiên cứu 21–24/08/2026 trong `Reports/Research/global/2026/`
> **Yêu cầu bởi:** Leader MKT - Lương Thân
> Bản do Marketing dựng từ sản phẩm đang bán. Mâu thuẫn với tri thức trong `knowledge-base/` thì **file này đúng**. Giá trị máy đọc nằm ở [`brand-tokens.json`](brand-tokens.json) — hai bên lệch nhau thì engine lấy JSON.

---

## 0. Trạng thái bộ nhận diện — đọc trước khi dùng

| Hạng mục | Trạng thái | Nguồn | Hệ quả nếu dùng ngay |
|---|---|---|---|
| Màu sắc | ✅ **Đo được** | pixel của app đang bán | dùng được, không cần hỏi thêm |
| Phông chữ | 🟡 **Đã chọn, chưa phải phông gốc của app** | chọn bằng phép đo khớp nét chữ | dùng cho ảnh cửa hàng và ấn phẩm; xem §5 |
| Logo | ⬜ **Chưa có file** | — | không dựng wordmark bằng phông tuỳ ý |
| Linh vật | ⛔ **Panji KHÔNG có linh vật** | — | cấm dán mascot của sản phẩm khác |
| Ảnh mẫu sáng tạo | ⬜ **Chưa có** | — | `art-director` chấm không có mốc đối chiếu |
| Màu cảnh báo | 🟡 **Tạm đặt** | engine buộc phải có một mã | xem §4.2 |

---

## 1. Thương hiệu này là gì

- **Sản phẩm:** Panji
- **Tên hiển thị App Store:** Panji - Japanese & Chinese *(Đài Loan: Panji - 日語和中文)*
- **Tên cũ:** Bamii — xem §2
- **Câu bán đang chạy:** biến tiếng Nhật/Trung bạn gặp ngoài đời thành từ vựng bạn thật sự nhớ được
- **Vòng lặp cốt lõi:** gặp từ → **dịch** (gõ/dán · ảnh · giọng nói · camera) → **lưu thẻ một chạm** → **ôn lại đúng lúc sắp quên**
- **Mô hình:** freemium — bản miễn phí 20 lượt dịch/ngày, 1 bộ thẻ, 50 thẻ/bộ
- **Nền tảng:** iOS + Android · 17 ngôn ngữ giao diện · từ điển Mazii (Nhật) + Hanzii (Trung)
- **Người ở trung tâm 90 ngày:** người Việt tự học tại Việt Nam, học từ nội dung của chính mình — truyện, anime, lời bài hát, bài báo (báo cáo chân dung 21/08/2026, mục 2.A)

---

## 2. Tên chính thức và tên cũ

**Panji là tên chính thức duy nhất.** "Bamii" là **tên cũ**, chỉ được xuất hiện trong tài liệu lịch sử và luôn kèm nhãn "(tên cũ)". Không dùng "Panji / Bamii" làm tên hiển thị ở bất kỳ đâu.

Lý do rời tên, ghi lại để đời sau không đề xuất lại: tên "Bamii" đã bị một app khác chiếm trên App Store từ 20/04/2026, và tên miền `bamii.app` thuộc công ty khác.

**Tàn dư tên cũ — đã kiểm ngày 27/08/2026:**

| Chỗ | Trạng thái | Ai sửa được |
|---|---|---|
| Tiêu đề gian hàng Android vẫn là "Bamii — Dịch & Học" | chưa sửa | chủ tài khoản nhà phát hành Android, **không phải Marketing** |
| Onboarding tiếng Anh trong app in "Here's how Bamii works" | chưa sửa | đội sản phẩm |
| Onboarding tiếng Anh in "Review daily with FSRS spaced repetition" | chưa sửa | đội sản phẩm — phạm luật §5 của bộ giọng |
| Mã gói `com.eup.bamii`, Firebase `bamii-d8ed4` | **KHÔNG đổi** | đổi mã gói là mất app — đây là tên cũ đã đông cứng ở tầng kỹ thuật, không phải lỗi cần sửa |
| Trường `name` trong `config/projects.json` | đang là "Panji / Bamii" | Marketing |
| Trường `brand_tokens` chứa cả `bamii` | **giữ nguyên cả hai** | cổng kiểm dùng danh sách này để bắt tên thương hiệu bị gõ cứng trong engine — bỏ `bamii` là mất khả năng bắt tàn dư |

---

## 3. Logo — chưa có file

Panji chưa có file logo. Icon trên gian hàng là thứ duy nhất đang tồn tại.

**Cấm:** dựng wordmark "Panji" bằng phông tuỳ ý rồi coi là logo · dùng logo của Mazii, Hanzii hay HeyWrite (HeyWrite là codebase gốc mà Panji dựng lại từ đó, rất dễ bị lấy nhầm).

---

## 4. Màu sắc thương hiệu

### 4.1 Tám ô màu của engine

| Tên màu | Ô engine | Mã màu | Dùng ở đâu |
|---|---|---|---|
| **Teal Deep** | primary | `#0A5B54` | chữ tiêu đề đặt trên nền sáng |
| **Panji Amber** | secondary | `#E2A53E` | gạch chân, tô sáng, viền ô icon — chỉ trang trí |
| **Teal CTA** | accent | `#0E766D` | nút hành động, con trỏ nhập, chip đang chọn |
| **Panji Charcoal** | ink | `#1D1815` | nền tối gốc; chữ đặt trên nền sáng rất nhạt |
| **Panji Cream** | paper | `#F2ECDC` | chữ tiêu đề đặt trên nền tối; nền nhãn tròn |
| **Panji Success** | green | `#18A34A` | trạng thái đã lưu — **lệch hệ**, xem §4.6 |
| **Panji Alert** | red | `#C0452F` | trạng thái lỗi — **tạm đặt**, chưa đo được trong app |
| **Panji Reserved** | purple | `#352B21` | Panji không có tím. Ô này trỏ về một bề mặt tối để nếu ai gọi tới thì vẫn ra màu đúng hệ. **Không dùng chủ động** |

> Hai ô `primary` và `paper` không phải màu trang trí — engine dựng ảnh cửa hàng lấy `primary` làm màu chữ khi nền sáng và `paper` làm màu chữ khi nền tối. Đổi hai mã này là đổi màu chữ của cả bộ ảnh.

### 4.2 Bề mặt nền sáng

| Tên màu | Mã màu | Dùng ở đâu |
|---|---|---|
| **Panji Ivory** | `#FAF5EF` | nền sáng chuẩn của ảnh cửa hàng |
| **Ivory Mờ** | `#F6F6EE` | lớp chuyển nhẹ phía dưới nền sáng |
| **Mint Chip** | `#DFEFEC` | chip cặp ngôn ngữ |
| **Mint Ô** | `#E2EDE7` | ô icon trên nền sáng |

### 4.3 Bề mặt nền tối — giao diện thật của app

| Tên màu | Mã màu | Dùng ở đâu |
|---|---|---|
| **Panji Night** | `#1D1815` | nền gốc |
| **Panji Surface** | `#2A231B` | thẻ, khối nhập, thanh tab |
| **Panji Raised** | `#352B21` | chip, mục đang chọn |
| **Panji Tile** | `#433626` | ô icon nhuốm hổ phách |

### 4.4 Sắc độ

| Nhóm | Nhạt → Đậm |
|---|---|
| teal | `#DFEFEC` `#0E766D` `#0A5B54` |
| amber | `#E8C076` `#E2A53E` `#433626` |
| neutral | `#FAF5EF` `#F2ECDC` `#352B21` `#2A231B` `#1D1815` |

### 4.5 Tương phản đã đo (WCAG)

Bảng này viết bằng tên màu, không viết mã, để công cụ đọc màu không nhặt nhầm.

| Cặp màu | Tỉ lệ | Kết luận |
|---|---|---|
| Teal Deep trên Panji Ivory | 7,35:1 | AAA — đây là cặp chuẩn cho tiêu đề nền sáng |
| Panji Cream trên Panji Night | 14,92:1 | AAA — cặp chuẩn cho tiêu đề nền tối |
| Panji Cream trên Panji Surface | 13,14:1 | AAA |
| Chữ trắng trên Teal CTA | 5,48:1 | AA — nút hành động |
| Teal CTA trên Panji Ivory | 5,06:1 | AA |
| Teal Deep trên Mint Chip | 6,71:1 | AA+ |
| Panji Amber trên Panji Night | 8,11:1 | AAA |
| Panji Amber trên Panji Ivory | **2,00:1** | **KHÔNG ĐẠT — hổ phách không bao giờ làm chữ trên nền sáng** |
| Teal CTA trên Panji Night | 3,21:1 | chỉ đủ cho chữ rất lớn — không dùng làm chữ thân |
| Panji Success trên Panji Ivory | 3,04:1 | không làm chữ trên nền sáng |

### 4.6 Ba điều cấm

1. **Hổ phách không làm chữ.** Trên nền sáng nó chỉ đạt 2,00:1. Vai trò của nó là gạch chân, viền, tô sáng.
2. **Hổ phách không làm màu nền của khung ảnh cửa hàng.** Độ sáng của nó là 171,5 — vượt ngưỡng 160 mà engine dùng để đoán "nền sáng", nên engine sẽ tự chọn màu chữ là Teal Deep, ra tỉ lệ 2,53:1, không đọc được. Không đặt hổ phách vào `bg` hay `key_color`.
3. **Không trộn hai chế độ trong một ấn phẩm.** Một ảnh đi nền sáng thì toàn bộ bề mặt và chữ theo hệ sáng; đi nền tối thì theo hệ tối. Trộn là mất nhận diện và làm sai phép chấm trung thành màu.

### 4.7 Lệch hệ đã biết, cần sửa trong app

Thông báo "đã lưu từ" đang dùng màu Panji Success — một sắc xanh lá không thuộc hệ teal/hổ phách của Panji, và chỉ đạt 3,04:1 trên nền sáng. Đề xuất đổi sang màu Teal CTA. Đây là điểm lệch nhận diện rõ nhất còn sót trong bản đang bán. Đã đo trên một điểm chạm; chưa quét hết các màu trạng thái khác.

### 4.8 Từ vựng màu của engine — bảng dịch

Engine dựng ảnh có một bộ tên màu cố định, không đổi được. Với Panji nó ánh xạ thành:

| Gọi trong engine | Thực ra là màu |
|---|---|
| `blue`, `primary` | Teal Deep |
| `yellow` | Panji Amber |
| `pink`, `magenta` | Teal CTA |
| `green` | Panji Success |
| `red` | Panji Alert |
| `purple` | Panji Reserved |

Ai viết `key_color: yellow` sẽ ra hổ phách, `key_color: pink` sẽ ra teal. Đây là từ vựng của công cụ, không phải tên màu của Panji.

---

## 5. Phông chữ

**Mulish** cho cả tiêu đề và nội dung — tiêu đề dùng nét ExtraBold (800), nội dung dùng Regular đến SemiBold.

| Vai trò | Phông | File |
|---|---|---|
| Tiêu đề | Mulish ExtraBold | `brand-assets/fonts/mulish/Mulish[wght].ttf` |
| Nội dung | Mulish | `brand-assets/fonts/mulish/Mulish[wght].ttf` |
| Tiếng Nhật | Noto Sans JP | `brand-assets/fonts/noto-sans-jp/NotoSansJP[wght].ttf` |
| Tiếng Trung phồn thể | Noto Sans TC | `brand-assets/fonts/noto-sans-tc/NotoSansTC[wght].ttf` |

**Nói thẳng phông này đến từ đâu:** đây **không phải** phông gốc của app — đội sản phẩm chưa xác nhận app khai phông gì. Mulish được chọn bằng phép đo trên chính ảnh của app: tỉ lệ chiều cao chữ thường so với chữ hoa đo được trên tiêu đề là **0,760**, Mulish cho **0,745** (lệch 0,015 — sát nhất trong tám ứng viên đã thử; ứng viên kế tiếp lệch 0,050). Ba ứng viên có nét khớp hơn về hình dáng đều bị loại vì **thiếu dấu tiếng Việt** — Figtree thiếu 46/53, Poppins và Rubik thiếu tương tự, và thiếu dấu là ô vuông trống trên ảnh cửa hàng.

Mulish và cả hai phông Noto đều giấy phép OFL (bản quyền mở, dùng thương mại được), file giấy phép nằm cạnh file phông. Khi đội sản phẩm cho biết phông gốc, thay ở đây và ở `brand-tokens.json` là xong — không phải sửa engine.

**Cấm:** dùng Neulis Cursive hay MPLUS Rounded (phông của Mazii) cho ấn phẩm Panji.

---

## 6. Nhận diện thương hiệu

### Panji không có linh vật

Đây là **quyết định**, không phải thiếu file. Không có mascot nào được dán vào ấn phẩm Panji — đặc biệt **cấm Maziiko** (mèo xanh dương của Mazii) và mascot của mọi sản phẩm khác trong danh mục.

### Tín hiệu nhận diện thật đang có

Đo được từ app đang bán, đây là những thứ làm người ta nhận ra Panji:

- **Nền tối ấm** — không phải đen hay xám xanh, mà nâu than `#1D1815`, khác hẳn phần lớn app học ngôn ngữ.
- **Một điểm teal duy nhất trên mỗi màn** — nút hành động hoặc con trỏ nhập. Teal không rải khắp màn.
- **Chữ và icon màu kem**, không phải trắng.
- **Ô icon vuông bo tròn** ba tông: teal nhạt, kem, hổ phách nhuốm — mỗi tông ứng một bước của vòng lặp Dịch → Lưu → Ghi nhớ.
- **Chip cặp ngôn ngữ** dạng viên thuốc, chữ nhỏ (`zh → vi`).

---

## 7. Quy chuẩn ấn phẩm

Chỉ ghi phần đo được từ bản đang bán. Phần chưa có mốc thì để trống ở §8, không đặt số phỏng đoán.

- **Nút hành động:** viên thuốc bo tròn hết cạnh, nền Teal CTA, chữ trắng, chữ đậm vừa.
- **Thẻ nội dung:** bo góc lớn, nền Panji Surface trên nền tối / nền trắng ngà trên nền sáng, không viền.
- **Ảnh cửa hàng:** số liệu bố cục nằm ở [`aso-screenshot-guideline.md`](aso-screenshot-guideline.md).

---

## 8. Ô còn trống — ai phải cấp

| Thiếu gì | Chặn việc gì | Ai cấp |
|---|---|---|
| File logo | dựng wordmark, ảnh đầu bài, watermark | đội thiết kế |
| Phông gốc của app | khớp tuyệt đối giữa ấn phẩm và app | đội sản phẩm (một dòng khai phông trong mã nguồn) |
| Ảnh mẫu sáng tạo | `art-director` không có mốc đối chiếu thẩm mỹ | sinh ra sau đợt ảnh cửa hàng đầu tiên |
| Mã màu cảnh báo thật | màu lỗi hiện đang là màu tạm | đội sản phẩm hoặc thiết kế |
| Mục tiêu KPI | mọi kế hoạch có con số | Ban lãnh đạo — hiện chưa tồn tại mục tiêu doanh thu nào cho Panji |

---

## 9. Cách đo

Màu lấy bằng cách đếm pixel trên 19 ảnh chụp bản đang bán (14 ảnh giao diện + 5 khung ảnh cửa hàng mẫu), gom theo vùng chức năng rồi lấy màu chiếm nhiều nhất mỗi vùng. Tỉ lệ tương phản tính theo công thức WCAG 2.1. Tỉ lệ chiều cao chữ đo trên tiêu đề của khung ảnh mẫu. Ảnh gốc giữ trong [`app-ui/`](app-ui/) và [`aso-screenshot-examples/`](aso-screenshot-examples/) để kiểm lại được.
