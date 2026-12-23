# Bộ khung ảnh cửa hàng của Panji

> **Loại:** Product Info | **Cập nhật:** 27/08/2026
> **Yêu cầu bởi:** Leader MKT - Lương Thân

Bố cục cố định, chữ thay được. Đổi chữ là sửa **một file JSON** rồi chạy **một lệnh**.

---

## Đổi nội dung rồi dựng lại

```bash
# 1. sửa chữ
#    products/PA/product-info/aso-flow/copy/vi.json

# 2. dựng lại (ra cả hai biến thể nền + trang duyệt)
python products/PA/product-info/aso-flow/build.py --locale vi
```

Ra ở `products/PA/Reports/ASO/_jobs/<năm-tháng>-<ngôn ngữ>/`:

| | |
|---|---|
| `out/*.png` | ảnh đúng kích thước gian hàng (App Store iPhone 6.9": 1290×2796) |
| `review.html` | mở file này để xem cả bộ trong một trang |
| `scratch/` | manifest + template đã chốt của lượt đó, để dựng lại y hệt |

Tham số hay dùng:

```bash
--locale vi|en|ja|zh-TW     ngôn ngữ (phải có ảnh giao diện trong app-ui/<ngôn ngữ>/)
--copy zh-TW-neutral.json   bộ chữ cụ thể — dùng khi MỘT ngôn ngữ có NHIỀU bộ
--variant A|B|both          A nền kem · B nền tối · mặc định cả hai
--align left|right|center    canh lề dải chữ · mặc định lấy từ file chữ
--job 2026-09-vi            tên lượt dựng
--store play --device phone  dựng cho Google Play thay vì App Store
--layout fit|bleed          fit (mặc định) = cả cái máy nằm trong khung · bleed = máy tràn mép dưới
```

**`--layout` có vì một con số phần trăm không đúng cho hai tỉ lệ khung.** Bố cục gốc để máy rộng 81,7% và tràn khỏi mép dưới — đo từ 5 khung mẫu của chính Panji, khung App Store 6.9". Trên khung đó phần tràn là 202 px (9,4% chiều cao máy). Đưa cùng con số sang khung Play 1080×1920 thì phần tràn thành **571 px — gần một phần ba cái máy**. `fit` giải ngược: giữ dải chữ đủ chỗ cho hai dòng tiêu đề + vạch + phụ đề, rồi cho máy to nhất còn vừa khung. Ra: App Store dải chữ 21,6% · máy 81,7% (giữ nguyên bề rộng, chỉ hạ dải chữ); Play dải chữ 21,2% · máy 63,5%.

`--copy` có vì một gian hàng có thể cần hai bộ ảnh cùng ngôn ngữ (bộ mặc định + bộ cho trang sản phẩm riêng). Mặc định vẫn là `copy/<ngôn ngữ>.json`; `--locale` chọn thư mục ảnh giao diện, `--copy` chọn câu chữ:

```bash
python products/PA/product-info/aso-flow/build.py --locale zh-TW --copy zh-TW-neutral.json
python products/PA/product-info/aso-flow/build.py --locale vi     --copy vi-tw.json
```

---

## Bố cục — đo từ khung mẫu của chính Panji

| Thành phần | Vị trí |
|---|---|
| Lề chữ | 8,4% bề rộng |
| Đỉnh tiêu đề | 7,1% chiều cao |
| Vạch hổ phách | 15,0% chiều cao · rộng 11,4% bề rộng · dày 0,5% chiều cao |
| Phụ đề | ~17% chiều cao |
| Đỉnh điện thoại | 30,3% chiều cao |
| Bề rộng điện thoại | 81,7% bề rộng, **tràn khỏi mép dưới** — cố ý, đúng khung mẫu |

Tất cả tính theo phần trăm khung nên đúng ở mọi kích thước gian hàng. Màu và phông không nằm ở đây — chúng đến từ bộ nhận diện ([`../brand-guideline.md`](../brand-guideline.md), [`../brand-tokens.json`](../brand-tokens.json)).

---

## Luật viết chữ

- Tiêu đề **tối đa 2 dòng**. Ngắt dòng tự ghi bằng `\n` đúng chỗ muốn ngắt.
- Phụ đề **1 dòng**.
- **Trần độ dài khác nhau theo bộ chữ**, vì bề rộng ký tự khác nhau: chữ Latin ≈ 0,55 em nên tiêu đề ≤ **20 ký tự** mỗi dòng, phụ đề ≤ **38**; chữ Hán rộng 1,0 em nên tiêu đề chỉ ≤ **10 chữ** mỗi dòng, phụ đề ≤ **19**.
- Engine **không tự co chữ**. Dài quá là nó tự xuống dòng ở chỗ không ai chọn, làm vạch vàng và phụ đề của khung đó lệch so với các khung khác. Bộ dựng **đo bề rộng thật** bằng chính phông sẽ dựng và **DỪNG** khi có dòng tràn (`[panji-aso] DỪNG — n dòng tràn dải chữ`). Cố ý dựng thử để xem chữ dài trông thế nào: thêm `--allow-overflow`. Dựng xong vẫn **mở ảnh ra xem** trước khi dùng.
- **Chữ riêng theo gian hàng.** Khung Play thấp và rộng hơn khung App Store, nên cùng một chỗ ngắt dòng ra hai bố cục khác nhau. Khai thêm `headline_play` (và `sub_play` nếu cần) trong từng khung để bộ dựng dùng khi `--store play`; không khai thì dùng bản chung. Bộ chữ toàn một dòng thì `--layout fit` tự hạ dải chữ và cho máy to lên.
- Câu cấm (tên thuật toán, đếm nợ thẻ, ngôn ngữ lớp học, tên cũ Bamii…): [`../../knowledge-base/brand/brand-voice-panji.md`](../../knowledge-base/brand/brand-voice-panji.md).

---

## Trong thư mục có gì

| | |
|---|---|
| `build.py` | bộ dựng — giải bộ nhận diện, chốt template, dựng ảnh, kiểm kích thước, dựng trang duyệt |
| `template/frame.html.tmpl` | khung HTML (giữ nguyên bộ chỗ trống mà engine điền) |
| `template/frame.css` | **bố cục của Panji** — canh lề, vạch hổ phách, máy tràn mép dưới |
| `copy/vi.json` · `copy/en.json` | chữ từng khung theo ngôn ngữ |

---

## Hai điều cần biết trước khi sửa

**1. Không sửa engine.** Engine (`scripts/`, `.claude/`) dùng chung cho cả danh mục. Bố cục riêng của Panji đi qua cửa `--template-dir` mà engine mở sẵn. Sửa `.claude/skills/designer-aso/templates/` là đổi bố cục của **mọi** sản phẩm.

**2. Bộ dựng khoá cứng dùng chung chưa dùng được cho Panji.** `scripts/aso_listing/` đòi hai thứ Panji chưa có: (a) dữ liệu ASO iOS trên đĩa để mở cổng ô năng lực — hiện chìa khoá Apple bị chặn quyền đọc; (b) tiêu đề **1 dòng**, còn bố cục Panji là 2 dòng. Khi nào mở được cổng đó thì cân nhắc lại; tới lúc ấy bộ dựng này là đường chính.
