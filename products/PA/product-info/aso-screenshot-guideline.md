# Panji — Quy chuẩn ảnh cửa hàng: bố cục, cỡ chữ, tương phản

> **Loại:** Product Info
> **Cập nhật:** 27/08/2026 | **Nguồn:** đo pixel trên 5 khung ảnh cửa hàng mẫu của chính Panji, lưu tại [`aso-screenshot-examples/`](aso-screenshot-examples/)
> **Yêu cầu bởi:** Leader MKT - Lương Thân
> Engine đọc file này để dựng phần `screenshot_layout` của bộ nhận diện. **File chỉ được tồn tại ở trạng thái hoàn chỉnh** — thiếu một số là cả bộ nhận diện không giải được, không phải chỉ mất một trường.

---

## §1 Bố cục

`band_h` là phần chiều cao khung dành cho chữ (tiêu đề + phụ đề), phần còn lại là điện thoại.

| role | band_h |
|---|---|
| hook | 0.30 |
| clarity | 0.30 |
| differentiation | 0.30 |
| depth | 0.30 |
| transformation | 0.30 |
| trust | 0.30 |
| action | 0.30 |
| (mặc định, role khác) | 0.30 |

**Đo được:** trên khung mẫu, mép trên thẻ ở y≈387, mép trên điện thoại ở y≈934, thẻ rộng 834 px ⇒ chiều cao suy ra 1808 px ⇒ tỉ lệ **0,303**. Khai 0.30.

Bản cơ bản dùng **một giá trị đồng đều cho cả bộ** — bảng theo role ở trên để cùng một con số, cố ý: đồng đều chính là thứ bản cơ bản bán.

**Máy tràn mép dưới hay nằm trọn trong khung — hai chế độ, đo từ đâu.** Khung mẫu của Panji để điện thoại **tràn khỏi mép dưới**; đó là gốc của `band_h = 0.30` + bề rộng máy 81,7%. Nhưng hai con số đó đo trên khung App Store 6.9" (1290×2796, tỉ lệ 0,461): phần tràn ở đó là 202 px, 9,4% chiều cao máy. Cùng hai con số ấy trên khung Play (1080×1920, tỉ lệ 0,563) cho phần tràn **571 px — gần một phần ba cái máy**. Vì vậy `aso-flow/build.py` mặc định chạy `--layout fit`: giữ dải chữ đủ chỗ cho hai dòng tiêu đề + vạch + phụ đề rồi cho máy to nhất còn vừa khung, và tự tính lại theo từng tỉ lệ khung. `--layout bleed` dựng lại đúng bố cục mẫu cũ.

Số đo bố cục đầy đủ (lề chữ, vạch vàng, bề rộng máy) nằm trong chính template: [`aso-flow/template/frame.css`](aso-flow/template/frame.css).

Nền **luôn** đến từ bộ nền hoặc mã màu khai trong khung; engine không tự vẽ nền, thiếu nền là báo lỗi chứ không đoán.

---

## §2 Cỡ chữ — cố định, không co theo từng ảnh

Đo trên tiêu đề khung mẫu: chiều cao chữ hoa 50 px ở thẻ rộng 834 px, quy về khung thật 1290 px thì chữ hoa cao 77 px, tức cỡ phông ≈ 107 px trên khung cao 2796 px.

- `headline_size_ratio = 0.038`
- `sub_size_ratio = 0.020`

**Quy tắc bắt buộc:**

- Cả bộ dùng **đúng một** cỡ tiêu đề và **đúng một** cỡ phụ đề, không co giãn theo độ dài từng câu. Engine **không có** cơ chế tự co chữ: chữ dài quá là tự xuống dòng ở chỗ không ai chọn, làm lệch vị trí vạch vàng và phụ đề của khung đó so với các khung khác.
- Không viền chữ. Chữ có bóng mềm rất nhẹ, không bóng cứng.
- Chữ tràn không được xử lý bằng cách hạ cỡ chữ — phải rút ngắn câu.

---

## §3 Giới hạn chữ

- **Headline: ≤ 8 từ**, tối đa **2 dòng**, mỗi dòng ≤ 20 ký tự.
- **Subcaption: ≤ 6 từ**, luôn 1 dòng, ≤ 38 ký tự.

Số từ là thứ cổng kiểm đếm, nhưng thứ thật sự làm chữ xuống dòng ngoài ý muốn là **số ký tự mỗi dòng**. Bề rộng dùng được của dải chữ là **1.073 px** — tính bằng 1.290 × (1 − 2 × 8,4%), lề đọc từ `--panji-margin` trong `aso-flow/template/frame.css`; ở cỡ tiêu đề 106 px, phông Mulish ExtraBold trung bình ~0,55 em mỗi ký tự ⇒ **mỗi dòng tiêu đề ≤ 20 ký tự**. Ở cỡ phụ đề 56 px ⇒ **phụ đề ≤ 38 ký tự**.

Ngắt dòng phải **ghi thẳng bằng ký tự xuống dòng** trong file chữ, ở đúng chỗ muốn ngắt — không để engine tự ngắt. Bộ dựng [`aso-flow/build.py`](aso-flow/build.py) **đo bề rộng thật** bằng chính phông của locale rồi **DỪNG** khi có dòng tràn (`--allow-overflow` để cố ý dựng thử).

**Hai con số 20/38 chỉ đúng cho chữ Latin.** Chúng suy từ bề rộng ký tự trung bình của Mulish (~0,55 em). Một chữ Hán rộng 1,0 em, nên cùng dải chữ 1.073 px chỉ chứa **10 chữ Hán** mỗi dòng tiêu đề và **19 chữ** ở phụ đề — đo 04/09/2026 bằng Noto Sans TC ở đúng cỡ dựng: 11 chữ Hán đã là 1148 px, tràn. Vì vậy `build.py` không đếm ký tự nữa mà **đo bề rộng thật** bằng chính phông của locale (`measure_copy`), và bỏ qua trần ký tự với dòng có chữ Hán/kana. Trần 20/38 giữ lại ở đây vì vẫn là mức cảnh báo sớm hữu ích cho tiếng Việt và tiếng Anh.

> **Lệch với bộ dựng khoá cứng dùng chung:** hợp đồng `config/aso_listing.json` chốt tiêu đề **1 dòng** cho mọi sản phẩm, và cổng G9 đo dòng thật. Bố cục của Panji là **2 dòng** theo đúng khung mẫu đang có. Vì vậy bộ ảnh của Panji dựng bằng `aso-flow/build.py`; muốn chạy bộ dựng khoá cứng thì phải hoặc rút tiêu đề về 1 dòng, hoặc mở hợp đồng cho phép khai số dòng theo sản phẩm.

Cách làm: viết chữ cho **một khung** trước, dựng thử, mở ảnh ra xem, rồi mới viết bảy khung còn lại. Viết cả bộ trước khi dựng thử là cách chắc chắn nhất để phải làm lại.

---

## §4 Tương phản

- `contrast_luminance_threshold = 160`

Con số này phải là 160 vì đó là ngưỡng mà bộ quét ảnh nền dùng để chấm một ảnh nền là sáng hay tối, từ đó quyết định màu chữ. Đặt khác đi là tạo ra hai ý kiến khác nhau trong cùng một dây chuyền.

Hệ quả cho Panji (đã kiểm ở [`brand-guideline.md`](brand-guideline.md) §4.5):

| Nền | Màu chữ engine chọn | Tỉ lệ |
|---|---|---|
| Kem sáng | Teal Deep | 7,35:1 (AAA) |
| Nâu than tối | Panji Cream | 14,92:1 (AAA) |

**Cấm đặt hổ phách làm nền khung:** độ sáng của nó là 171,5 — vượt 160, nên engine sẽ coi là nền sáng và chọn chữ Teal Deep, ra 2,53:1, không đọc được.

---

## §5 Ảnh giao diện đưa vào khung

Quy ước tên file và điều kiện chụp nằm ở [`app-ui/README.md`](app-ui/README.md). Ba điều tuyệt đối:

1. Không có dữ liệu gõ bừa trong app (tên bộ thẻ vô nghĩa, bộ thẻ 0 thẻ, một từ lặp hai lần).
2. Không có lớp hướng dẫn, không bàn phím, không thông báo đỏ, không toast.
3. Không tên người thật, không ảnh đại diện thật, không banner quảng cáo của hãng khác.

---

## §7 Chỗ nào là đo, chỗ nào là suy

| Số | Nguồn |
|---|---|
| `band_h = 0.30` | **đo** trên khung mẫu (đỉnh điện thoại ở 30,3% chiều cao) |
| `headline_size_ratio = 0.038` | **đo** (chiều cao chữ hoa 50 px trên thẻ 834 px) |
| `sub_size_ratio = 0.020` | **suy** — phụ đề trên khung mẫu nhỏ hơn mức này, đọc trên ảnh thu nhỏ của cửa hàng thì không rõ; 0.020 giữ được thứ bậc ~1,9:1 so với tiêu đề |
| `≤ 8 từ` / `≤ 6 từ` · 2 dòng | **đo** trên khung mẫu (tiêu đề hai dòng) + **suy** giới hạn ký tự theo bề rộng dải chữ ở §3 |
| `contrast_luminance_threshold = 160` | **ràng buộc của engine**, không phải lựa chọn |
| Giới hạn ký tự 20/38 | **suy** từ bề rộng dải chữ và bề rộng ký tự trung bình của Mulish — phải xác nhận bằng một lượt dựng thử |

---

## §8 Bố cục riêng của Panji

Bố cục dùng chung của engine canh giữa, một dòng, không có vạch nhấn. Khung mẫu của Panji thì **canh lề, tiêu đề hai dòng, có vạch hổ phách ngắn dưới tiêu đề, điện thoại tràn mép dưới**. Đã dựng đúng bố cục đó thành template riêng:

| | Ở đâu |
|---|---|
| Template (HTML + CSS) | [`aso-flow/template/`](aso-flow/template/) |
| Chữ từng khung | [`aso-flow/copy/<ngôn ngữ>.json`](aso-flow/copy/) |
| Lệnh dựng | [`aso-flow/build.py`](aso-flow/build.py) |

Không sửa gì trong `scripts/` hay `.claude/` — engine cho trỏ `--template-dir` vào thư mục riêng của sản phẩm, và bộ dựng dùng đúng cửa đó.

Canh lề đổi được bằng một tham số: `--align left|right|center`. Mặc định đọc từ file chữ.
