# Artasy (AA) — checklist quyền dùng nội dung bên thứ ba trên ảnh store

> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Ngày:** 22/10/2026
> **Cập nhật 22/10 tối:** Leader MKT chỉ đạo "ảnh artist có thể dùng hình artist thật" → bộ chính (`final/`) giữ chân dung + chữ ký + bìa artist ở khung 5, không dùng bản `05_artists_NOFACES_fallback`. Đây là chỉ đạo của Leader, **không phải văn bản đồng ý của artist** — repo vẫn chưa có xác nhận bằng chữ từ Nan và các artist có bìa trên ảnh; bộ an toàn 7 khung (`final_safe7/`) KHÔNG còn khớp bộ chính sau vòng sửa 22/10 tối nên không dùng nữa, dựng lại khi cần.
> **Trạng thái:** **chưa có xác nhận quyền nào trong repo** cho bất kỳ nội dung bên thứ ba nào dưới đây. Catalog tranh (AdminDB 02/10/2026) không có cột chủ sở hữu hay giấy phép, nên không suy ra được quyền từ dữ liệu có sẵn.
> **Việc cần Product/đối tác xác nhận:** từng dòng dưới đây có nằm trong thoả thuận cho phép dùng trong ảnh quảng bá trên App Store hay không.

## 1. Tầng rủi ro

| Tầng | Nội dung | Tình trạng |
|---|---|---|
| 0 | UI của chính app (Figma), icon app | Tài sản của sản phẩm; không cần xác nhận riêng |
| 1 | Trang tô trong kho tranh của app (capybara, gấu ôm bí, thỏ nướng marshmallow, khinh khí cầu, làng ven hồ, sư tử, tiên rừng...). Catalog 02/10/2026 xếp đều vào danh mục "premium"; ba trang (làng ven hồ, lâu đài, kasbah) thuộc bộ "Wander & Wonder" | Chưa xác nhận chủ sở hữu từng tranh |
| 2 | Bìa và tên các bộ sưu tập artist (Joocee, Kuro, Sweet KiKi, Garden Dream, Boomie Cat, Polala's Day, Naomi, She in Bloom...) | Cần quyền từng artist |
| 3 | Chân dung, chữ ký và tên của artist Nan | Cần đồng ý của Nan (nhạy cảm nhất: ảnh người thật) |

## 2. Từng nội dung trên ảnh

| Nội dung | Khung / thiết bị | Tầng | Nguồn trong bộ dựng | Cần xác nhận | Phương án thay |
|---|---|---|---|---|---|
| Chân dung artist Nan | 5 / iPad + iPhone | 3 | Figma popup hồ sơ (`nan_avatar_circle.png`) | Đồng ý của Nan cho ảnh khuôn mặt | Bản `05_artists_NOFACES_fallback.png`: **chỉ bỏ khuôn mặt**, vẫn dùng chữ ký, tên và bìa |
| Chữ ký tay và tên "Nan" | 5 (cả bản dự phòng) | 3 | Figma (`nan_signature.png`) | Đồng ý của Nan | Bỏ chữ ký, giữ pill "Artist Profile" (cần dựng lại) |
| Bìa "Boomie Cat" (Nan) | 5 | 2 | Figma | Quyền của Nan | Bỏ bìa |
| Bìa Joocee, Kuro, Sweet KiKi, Garden Dream | 5 | 2 | Figma bìa gốc | Quyền từng artist | Bỏ bìa chưa xác nhận |
| Các bìa nhỏ trong màn Collection (Sweet KiKi, Polala's Day, Naomi, Joocee, She in Bloom, Garden Dream, Kuro...) | 6 iPad | 2 | Figma màn Collection | Như trên | Dùng màn Home có mục "5-minute Colorings" (không bìa artist), như bản iPhone |
| Thẻ tham chiếu Color Peek + tranh trống trên canvas = trang "cô gái nghỉ chiều" (từ 22/10 chiều thay cho toà nhà + mặt trời của Figma và vịt ở tiệm bánh) | 3 | 1 | Kho playable AA (bản tô do bộ dựng) | Chủ sở hữu trang tranh cho quảng bá store | Đổi sang một tranh đã xác nhận (đổi một tên tệp trong `build_s4_3r.py`) |
| Các trang tô trong kho (từ 22/10 tối mỗi trang chỉ xuất hiện 1 lần: tiên rừng · làng ven hồ ×3 bảng màu · cô gái nghỉ chiều · bánh waffle · cốc ca cao · thỏ nướng marshmallow · gấu ôm bí · lâu đài · kasbah · capybara · khinh khí cầu · sư tử) | 1, 2, 3, 6, 7, 8 | 1 | Kho playable AA; tranh đã dùng làm tư liệu trong bộ playable nháp | Chủ sở hữu từng tranh cho quảng bá store | Giữ tranh đã xác nhận, bỏ phần còn lại |
| Icon app Artasy | — | 0 | Đã gỡ khỏi khung 8 (22/10 chiều) | Không | — |

## 3. Bộ thay thế đã dựng và phần còn phụ thuộc

- `05_artists_NOFACES_fallback.png` chỉ gỡ rủi ro khuôn mặt (Tầng 3 phần ảnh). Nó **không** gỡ chữ ký, tên, các bìa artist (Tầng 2, 3).
- **Bộ an toàn 7 khung** (`set4/final_safe7/ipad` và `…/iphone`): bỏ khung 5; khung 6 iPad dùng bản `6_five-minutes_safe` (danh sách bìa trong màn Collection bị làm mờ nên không còn tác phẩm artist nhận ra được; iPhone vốn không có bìa artist); các khung còn lại không chứa bìa, tên hay ảnh artist. Bộ này **không còn Tầng 2 và Tầng 3**.
- **Bộ an toàn vẫn còn Tầng 1:** các trang tô trong kho tranh (khung 1, 2, 3, 6, 7, 8) và thẻ tham chiếu Color Peek ở khung 3 (nay là bản tô của một trang trong kho, không còn là minh hoạ của Figma). Không thể thay hết các trang tô bằng nội dung "không cần xác nhận" vì chính sản phẩm là các trang tô. Phần này cần Product xác nhận bằng **một dòng**: quyền của công ty đối với kho tranh có bao gồm dùng trong ảnh quảng bá store hay không.
- Bộ thay thế nào cũng chưa được coi là sẵn sàng đưa lên store cho đến khi có xác nhận Tầng 1; không có bộ nào "không cần xác nhận".
- Từng thẻ bìa/trang tô trong bộ dựng tháo thay độc lập (mỗi thẻ là một lời gọi riêng trong `build_s4_5.py`, `build_s4_6r.py`), nên thay theo kết quả xác nhận từng artist là việc nửa giờ mỗi khung, không phải dựng lại cả bộ.

Ghi chú: bộ này KHÔNG chứa tên, ảnh đại diện hay bài đăng của người dùng cộng đồng thật.
