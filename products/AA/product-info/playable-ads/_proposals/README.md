# Sáu format playable ĐỀ XUẤT — bản chạy thử

> **Cập nhật:** 27/10/2026 · **Trạng thái:** ĐỀ XUẤT, **chưa duyệt, chưa chạy thật**
> **Yêu cầu bởi:** User Acquisition - HuongLNQ
> Sáu ý tưởng playable ngày 27/10/2026 được dựng thành file HTML bấm chơi được, để xem cơ chế chạy ra sao trước khi quyết có làm thật hay không.

---

## Mở thế nào

Bấm đúp vào file `.html` bất kỳ trong thư mục này — mở bằng trình duyệt là chơi được ngay, không cần cài gì. Thu hẹp cửa sổ cho giống màn điện thoại thì đúng tỉ lệ hơn (khung 9:16).

## Sáu bản

| File | Ý tưởng | Chạm vào đâu để thấy cơ chế |
|---|---|---|
| `aa_applovin_brush-cute-3190030001_vP-brand-9x16.html` | **Tô bằng ngón tay** — kéo chứ không chạm-đổ-cả-vùng | Kéo ngón tay (giữ chuột rồi rê) qua người thỏ: màu ăn theo vệt tay, nét giữ màu lại. Phủ ~2/3 một vùng thì vùng đó tự khép kín. |
| `aa_applovin_almostdone-landscapes-1710140001_vP-brand-9x16.html` | **Tô nốt chỗ còn trắng** — tranh mở ra đã gần xong | Ba vòng tím đang thở = ba chỗ còn trắng. Chạm đủ ba là bức xong và ra endcard. |
| `aa_applovin_onipad-cute-1940440001_vP-brand-9x16.html` | **Tô trên iPad** — khung máy + đầu bút | Cơ chế y hệt bản gốc; khác ở chỗ tranh nằm trong khung iPad và có đầu bút chạy theo tay. |
| `aa_applovin_livepage-fairy-1260100001_vP-brand-9x16.html` | **Tô xong thì tranh động** | Chạm khoảng 8 vùng cho tới khi tranh tự hoàn thiện: tranh thở nhẹ và vài đốm sáng trôi lên, rồi mới tới endcard. |
| `aa_applovin_wallpaper-landscapes-1810310001_vP-brand-9x16.html` | **Bức của bạn trên màn khoá** | Tô tới khi xong: endcard đặt đúng bức vừa tô lên màn khoá một chiếc điện thoại, kèm giờ. |
| `aa_applovin_pickpage-cute-3190010001_vP-brand-9x16.html` | **Chọn trang của bạn** — ba tranh để chọn | Màn đầu là ba tranh nét trắng; chạm một bức là vào tô đúng bức đó. |
| `aa_applovin_fill90-cute-3190100001_vP-brand-9x16.html` | **Chạm một lần, tranh lên màu ~90%** (chó chibi chụp ảnh) | Chọn bút (Marker/Brush/Pencil) + màu trên bánh xe, chạm một lần bất kỳ: cả tranh nở màu, chừa 2 ô trống nhấp nháy ở giữa (đo được ~88% đã tô). Chạm ô trống → tô nốt và mở store. |
| `aa_applovin_gap85-cute-3190170001_vP-brand-9x16.html` | **Tranh đã ~92%, còn ô trống ở điểm hút mắt** (gấu chibi chơi ukulele) | Mở ra đã gần xong, ô trống là mặt gấu giữa tranh. Chạm ô trống → mở store; chạm chỗ khác không có tác dụng. |
| `aa_applovin_gallery-cute-3190100001_vP-brand-9x16.html` | **Collection dạng lưới 2 cột** (12 tranh, gồm 5 tranh phong cảnh) | Vuốt dọc để lướt lưới tranh; chạm một tranh để vào tô. Tô thử 3 vùng thì mở store. |
| `aa_applovin_dice-cute-3190100001_vP-brand-9x16.html` | **Pick for me** — xúc xắc chọn tranh ngẫu nhiên | Chạm xúc xắc: xáo tranh rồi ra một tranh ngẫu nhiên (9 tranh trong bộ). Chọn màu trên bánh xe, chạm vùng nào chỉ vùng đó lên đúng màu đã chọn. Tô 3 vùng thì mở store. |
| `aa_applovin_paint-landscapes-1710140001_vP-brand-9x16.html` | **Tô bằng cọ** — bố cục như bản onepage landscapes | Chọn cọ (Marker / Brush mềm / Pencil mảnh) và màu, kéo tay để tô nét — màu dừng ở nét viền, không tự đổ cả vùng. Thanh tiến độ chạy theo diện tích đã tô; đủ ~22% diện tích tranh thì mở store. |

> Hai bản `fill90` và `gap85` dựng 27/10/2026. Chọn bút hiện chỉ đổi tốc độ sóng màu (Marker vừa · Brush chậm · Pencil nhanh), chưa đổi nét tô.

## Cần biết trước khi quyết

- **Chưa bản nào chạy thật.** Chưa thử trên AppLovin Playable Preview, chưa có số. Mọi ưu/nhược ở đây là giả thuyết.
- **Đo lường đang hỏng.** Trên 9 bản playable đang chạy (16–25/10, 4.356 lượt hiển thị), mọi cột sự kiện của AppLovin — `html_displayed`, `challenge_started`, `challenge_solved`, `endcard_shown`, `cta_clicked` — đều bằng 0, trong khi `total_interactions` là 21.055 và `unique_redirects` là 54. Chưa sửa chỗ này thì không chấm được format nào hơn format nào.
- **`wallpaper` hứa một thứ cần Product xác nhận:** bức tranh có thật sự lấy ra làm hình nền được trong app hiện hành không. Chưa xác nhận thì đừng chạy thật (cùng loại rủi ro với `peek` và Color Peek).
- **`brush` đụng vào định vị:** bản `coloring` đang chạy là chạm-đổ-vùng, đọc như tô theo số; định vị của sản phẩm lại là tô **tự do**. Đây là lý do nên thử bản này trước.
- **`livepage` đổi tranh so với đề xuất ban đầu** (magic 2820160001 → fairy 1260100001) vì tranh magic có dải cầu vồng bảy màu, lệch hướng creative đã chốt.

## Dựng lại / dựng với tranh khác

```
python products/AA/product-info/playable-ads/applovin/_src/build.py --svg <mã tranh>.svg --format brush --out products/AA/product-info/playable-ads/_proposals/<tên file>.html
```

`--format` nhận: `brush` · `almostdone` · `onipad` · `livepage` · `wallpaper` · `pickpage`. Riêng `pickpage` cần thêm hai tranh nữa: `--arts <mã>,<mã>`.

Sáu format này **chưa khai trong `arts.json`**, nên `build.py --all` (dựng bộ đang chạy) không đụng tới chúng. Nếu được duyệt thì mới khai vào `arts.json`, cập nhật bảng §6 của [`playable-guideline.md`](../playable-guideline.md) và chạy qua cổng nghiệm thu §5.
