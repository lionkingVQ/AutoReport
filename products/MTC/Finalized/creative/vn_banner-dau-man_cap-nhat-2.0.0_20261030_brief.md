# Creative Brief — Banner đầu màn thông báo bản cập nhật 2.0.0

> **Sản phẩm:** Migii TOEIC (MTC) | **Loại:** Creative — banner đầu màn (ô A1 trong [`banner-nang-cap-spec.md`](../../product-info/banner-nang-cap-spec.md)) | **Thị trường:** VN (tiếng Việt)
> **Trạng thái:** ✅ FINAL — user duyệt bản draft ngày 30/10/2026 | **Yêu cầu bởi:** User Acquisition - HuongLNQ
> **Cách dựng:** HTML-only (không dùng ảnh nền AI) — nền phẳng + mascot dán từ file gốc, render bằng `scripts/render_html.py`

---

## 1. Mục đích

Báo người dùng hiện tại: bản **2.0.0** ra mắt ngày **20/11/2026** và sẽ **thay thế toàn bộ dữ liệu hiện tại** bằng dữ liệu mới.

## 2. Nội dung chữ đã chốt

| Vai trò | Chữ trên ảnh |
|---|---|
| Nhãn | THÔNG BÁO CẬP NHẬT |
| Headline | Bản cập nhật 2.0.0 ra mắt |
| Thời gian | Cập nhật vào ngày **20/11** |
| Ghi chú nhỏ | Thay thế toàn bộ dữ liệu hiện tại |

- **Ngày:** user ghi "20/10"; ngày viết brief là 30/10/2026 nên đã hiểu là **20/11**. Điều này đã nêu rõ khi trình bản nháp và user duyệt không đổi.
- **Không có** nút kêu gọi hành động và nút đóng ✕ trong ảnh (user chỉ yêu cầu 3 nội dung trên; spec ô A1 ghi nút ✕ do app tự vẽ).
- **Không đặt logo** (banner nằm trong app, như hai banner TOEIC mẫu trên Drive đã đối chiếu).

## 3. File giao

| File | Khổ | Dùng |
|---|---|---|
| `vn_banner-dau-man_cap-nhat-2.0.0_670x220_20261030.png` | 670 × 220 | Khổ banner trong app theo thư viện TOEIC trên Drive (tỉ lệ 67:22, đúng ô A1) |
| `vn_banner-dau-man_cap-nhat-2.0.0_1340x440_20261030.png` | 1340 × 440 (@2x) | Bản gốc dựng, dùng khi cần nét hơn hoặc để sửa tiếp |

Log kỹ thuật: [`vn_banner-dau-man_cap-nhat-2.0.0_20261030_log.json`](vn_banner-dau-man_cap-nhat-2.0.0_20261030_log.json).

## 4. Thông số dựng

**Bố cục** (tham khảo hai banner TOEIC trên Drive: nền xanh nhạt, chữ lớn bên trái, mascot bên phải): nhãn → headline → ticket ngày (điểm nhìn đầu tiên, cỡ chữ lớn nhất) → ghi chú dạng viên thuốc trắng; mascot phải, đè lên cánh nền trang trí.

**Mascot:** `product-info/brand-assets/mascot/Artboard 1 copy 8.png` (ninja Migii TOEIC cầm hộp quà). Trùng từng byte (md5 `5162808e33178ae2de75034ddd74cac2`) với file gốc trong thư mục Drive Migii TOEIC / Linh vật. Không dùng AI vẽ.

**Phông chữ (tạm):**

| Chỗ dùng | Phông |
|---|---|
| Headline, ngày | Baloo 2 ExtraBold |
| Nhãn, "Cập nhật vào ngày", ghi chú | Be Vietnam Pro Bold / SemiBold |

Cả hai nằm trong `product-info/brand-assets/fonts/` (giấy phép SIL OFL). Phông chính thức theo [`brand-guideline.md`](../../product-info/brand-guideline.md) là **SVN-Avo** và **Migii Serif** nhưng chưa có file trong repo nên dùng tạm hai phông trên. Khi có file chính thức thì dựng lại.

**Màu:**

| Vai trò | Mã | Nguồn |
|---|---|---|
| Nền | `#D3EEE8` | Token app `primarySurface` ([`brand-guideline.md`](../../product-info/brand-guideline.md)) |
| Xanh brand | `#00B2A5` | Brand Guideline PDF, trang "Màu sắc logo" — icon tròn và 2 sao nhỏ |
| Vàng brand | `#FFD251` | Brand Guideline PDF, trang "Màu sắc logo" — ticket ngày và sao |
| Mực chữ | `#10201E` | Token app `textPrimary` |
| Trắng | `#FFFFFF` | Token app `surface` — viên ghi chú |
| Xanh đậm (nhãn, "2.0.0", chữ phụ) | `#0B6B63` | **Dẫn xuất** từ `#00B2A5`, giảm sáng để chữ đạt tương phản ≥ 5,2:1 |
| Cánh nền trang trí | `#BFE6DE` | **Dẫn xuất**, đậm hơn nền một nấc |

Guideline mascot ghi vàng là `#ffd150`, trang màu logo ghi `#FFD251` (lệch 1 đơn vị kênh G/B, mắt không phân biệt được). Chọn `#FFD251` theo Brand Guideline chính.

## 5. Kết quả cổng duyệt (30/10/2026)

### 5.1 Tuân thủ thương hiệu — 7 tiêu chí của designer

**Verdict: PASS, kèm 2 FLAG** (không chấm điểm số).

| Tiêu chí | Kết quả | Ghi chú |
|---|---|---|
| AC-1 Chữ có dấu | PASS | 5 chuỗi chữ đều do lớp HTML vẽ, soi trên ảnh cuối: 0 lỗi dấu |
| AC-2 Màu brand | PASS | Màu chủ đạo trong bảng màu mục 4; engine đo 0,0% diện tích lệch palette. **FLAG nhẹ:** xanh đậm `#0B6B63` và `#BFE6DE` là màu dẫn xuất, chưa có trong guideline |
| AC-3 Mascot | PASS | Đúng file gốc; không bị cắt (mép dưới art cách mép ảnh 21px, mép phải 78px ở khổ @2x) |
| AC-4 Bố cục | PASS | Chữ dài nhất kết thúc ≈ x 830, mascot bắt đầu ≈ x 862 (khổ @2x) → không đè nhau; không tràn mép |
| AC-5 Đúng khổ | PASS | 670×220 và @2x 1340×440 |
| AC-6 Brand DNA | PASS | Mascot ninja teal, cặp xanh ngọc + vàng của logo, nền xanh nhạt; không đổ bóng, không viền (đúng luật UI trong guideline) |
| AC-7 Brand safety | PASS | Không có tôn giáo, LGBTQ+, hôn nhân |

**FLAG về thông điệp (Messaging):** câu "Thay thế toàn bộ dữ liệu hiện tại" có thể bị hiểu là mất lịch sử học hoặc Premium. Spec ô A3 ghi rõ đây là "nỗi sợ mất dữ liệu" của người dùng cũ. Tài liệu trong `products/MTC/product-info/` chưa có thông tin bản 2.0.0 xử lý dữ liệu người dùng ra sao. Cần Product xác nhận; nếu lịch sử học và Premium giữ nguyên thì nên thêm vế đó vào ghi chú.

### 5.2 Thẩm mỹ — art-director (đo từ pixel, khổ @2x)

**Verdict: 🟢 PASS** (engine không bật cờ nào).

| Lăng kính | Số đo | Kết luận |
|---|---|---|
| R1 Hài hoà màu | Nền 73,1% · nhóm vàng/nâu/da (ticket + mascot) 13,7% · nhóm xanh 13,2%. Engine gắn nhãn "clash" với độ tin cậy thấp | 🟢 Cặp xanh ngọc + vàng là cặp màu của chính logo và mascot, diện tích vàng nhỏ → không phạt |
| R2 Kỷ luật accent | Accent 13,2% (ngưỡng phạt 15%); không vi phạm quy tắc mở rộng màu | 🟢 |
| R3 Rung mắt | Không cặp màu nào có nguy cơ rung | 🟢 |
| R4 Độ chói / phẳng tông | Garish 13,6 (ngưỡng 90); dải sáng tối 69,0 (ngưỡng phẳng 12) | 🟢 |
| R5 Trung thành palette | 0,0% diện tích lệch palette (ngưỡng 10%) | 🟢 |
| R6 Tương phản chữ | Headline 13,8:1 · "2.0.0" và nhãn 5,2:1 · chữ trắng trên viên nhãn 6,4:1 · ngày 11,7:1 · ghi chú 16,8:1 | 🟢 Tất cả ≥ 4,5:1 (tính tay từ mã màu, vì mục WCAG của engine chỉ so cụm màu lớn nhất) |
| R7 Bố cục / depth / finish | Điểm nhìn đầu là ticket ngày vàng; 3 lớp (nền → cánh và sao → mascot); lề trái 56, trên 40, dưới 52 | 🟢 (đánh giá bằng mắt, không phải số đo) |

## 6. Điểm cần lưu ý trước khi dùng ra ngoài

1. **Câu ghi chú** cần Product xác nhận (mục 5.1).
2. **Phông tạm** (mục 4) — khác phông chính thức của app.
3. **Cỡ chữ ghi chú nhỏ:** cao ≈ 12,5px ở khổ 670. Nếu banner hiển thị rộng 320–360dp thì chữ này chỉ ≈ 6–7dp, nhỏ hơn mức tối thiểu 12dp của chữ trong app. Cần chữ rõ hơn thì tăng cỡ hoặc để app vẽ chữ native.
4. **Chữ nung vào ảnh:** ảnh chỉ dùng cho thị trường VN. App có 12 ngôn ngữ nên bản ngôn ngữ khác cần dựng riêng (thư viện TOEIC trên Drive đang làm theo kiểu này: en, fr, jp, ko, th, tw, vie).

## 7. Sửa nhanh

Đổi ngày, đổi câu chữ hoặc làm bản ngôn ngữ khác: báo Claude, mã nguồn dựng nằm ở phụ lục dưới. Lưu đoạn HTML thành `banner.html` ngay trong thư mục này rồi chạy:

```bash
python scripts/render_html.py --html products/MTC/Finalized/creative/banner.html --out <đường dẫn PNG> --width 1340 --height 440
```

---

## Phụ lục — mã nguồn dựng (khổ @2x 1340×440)

```html
<!doctype html><html lang="vi"><head><meta charset="utf-8">
<style>
@font-face{font-family:"Baloo2";src:url("../../product-info/brand-assets/fonts/baloo-2/Baloo2[wght].ttf");font-weight:400 800}
@font-face{font-family:"BVP";font-weight:600;src:url("../../product-info/brand-assets/fonts/be-vietnam-pro/BeVietnamPro-SemiBold.ttf")}
@font-face{font-family:"BVP";font-weight:700;src:url("../../product-info/brand-assets/fonts/be-vietnam-pro/BeVietnamPro-Bold.ttf")}
:root{--teal:#00B2A5;--teal-dk:#0B6B63;--yellow:#FFD251;--ink:#10201E;--bg:#D3EEE8;--bg2:#BFE6DE}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1340px;height:440px;position:relative;overflow:hidden;background:var(--bg);font-family:"Baloo2",sans-serif;color:var(--ink)}
.petal{position:absolute;background:var(--bg2);border-radius:60px 60px 60px 10px}
.p1{width:300px;height:300px;right:-60px;top:-110px;transform:rotate(45deg);border-radius:70px}
.p2{width:220px;height:220px;left:-90px;bottom:-120px;transform:rotate(45deg);border-radius:60px;opacity:.7}
.star{position:absolute;width:34px;height:34px;background:var(--yellow);clip-path:polygon(50% 0,60% 40%,100% 50%,60% 60%,50% 100%,40% 60%,0 50%,40% 40%)}
.pill{position:absolute;left:56px;top:40px;height:44px;padding:0 24px;border-radius:22px;background:var(--teal-dk);color:#fff;font:700 22px/44px "BVP";letter-spacing:1px}
h1{position:absolute;left:56px;top:92px;font-weight:800;font-size:68px;line-height:76px;white-space:nowrap}
h1 em{font-style:normal;color:var(--teal-dk)}
.date{position:absolute;left:56px;top:176px;display:flex;align-items:center;gap:22px}
.lbl{font:700 26px/32px "BVP";color:var(--teal-dk);width:150px}
.ticket{position:relative;height:112px;padding:0 40px;border-radius:28px;background:var(--yellow);font-weight:800;font-size:96px;line-height:112px;color:var(--ink);letter-spacing:1px}
.ticket:before,.ticket:after{content:"";position:absolute;top:50%;width:28px;height:28px;margin-top:-14px;border-radius:50%;background:var(--bg)}
.ticket:before{left:-14px}.ticket:after{right:-14px}
.note{position:absolute;left:56px;top:332px;height:56px;padding:0 26px 0 14px;border-radius:28px;background:#fff;display:flex;align-items:center;gap:14px;font:600 25px/1 "BVP";color:var(--ink)}
.note i{width:36px;height:36px;display:block}
.mascot{position:absolute;right:56px;bottom:-34px;width:440px;height:440px}
</style></head><body>
<div class="petal p1"></div><div class="petal p2"></div>
<div class="star" style="left:858px;top:46px"></div>
<div class="star" style="left:1250px;top:150px;width:24px;height:24px;background:var(--teal)"></div>
<div class="star" style="left:790px;top:330px;width:22px;height:22px;background:var(--teal)"></div>
<div class="pill">THÔNG BÁO CẬP NHẬT</div>
<h1>Bản cập nhật <em>2.0.0</em> ra mắt</h1>
<div class="date"><div class="lbl">Cập nhật vào ngày</div><div class="ticket">20/11</div></div>
<div class="note"><i><svg viewBox="0 0 36 36" width="36" height="36"><circle cx="18" cy="18" r="18" fill="#00B2A5"/><path d="M26 18a8 8 0 1 1-2.6-5.9" fill="none" stroke="#10201E" stroke-width="3.2" stroke-linecap="round"/><path d="M27 8v7h-7z" fill="#10201E"/></svg></i>Thay thế toàn bộ dữ liệu hiện tại</div>
<img class="mascot" src="../../product-info/brand-assets/mascot/Artboard 1 copy 8.png">
</body></html>
```
