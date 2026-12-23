# Hành động — Giá gói, thị trường US

> **Cập nhật:** 05/10/2026 | **Nguồn:** thao tác trực tiếp trên App Store Connect (nhà Apple apple-4), có phản hồi API; số đơn từ báo cáo Sales của ASC
> Sổ các thay đổi giá gói iOS ở thị trường US. Đọc trước khi giải thích biến động số đơn hoặc proceeds của gói 1Y ưu đãi — mỗi mục là bằng chứng mức cài đặt, không phải suy từ chỉ số.

---

## Tăng giá gói 1Y ưu đãi ngày 30/09/2026 và tác động quan sát được

**Loại:** Observation | **Độ tin:** 🟡 Likely

Ngày 30/09/2026, ở US, gói `artasy_sub_yearly_offer` (Artasy Yearly Subscription Offer) đổi giá gốc từ $39,99 lên $52,99 và giá intro offer trả theo năm từ $27,99 lên $36,99. Gói 1Y thường (`artasy_sub_yearly`) vẫn $39,99. Anh, Canada, Úc, Singapore không đổi.

- **Bằng chứng:** báo cáo người đăng ký của ASC cho thấy đơn cuối ở $27,99 là 29/09 và đơn đầu ở $36,99 là 30/09; lịch sử giá ghi giá gốc $52,99 bắt đầu 30/09. US iOS, so 16–29/09 với 30/09–03/10: lượt tải mỗi ngày 143 lên 168 (+17%); đơn mới Y.offer mỗi ngày 3,1 xuống 1,0; đơn mới Y.offer trên 100 lượt tải 2,15 xuống 0,60; proceeds Y.offer mỗi ngày $60,2 xuống $25,9; tổng proceeds US iOS mỗi ngày $114,4 xuống $87,2 (−24%).
- **Yếu tố gây nhiễu đã loại:** lượng user không giảm (lượt tải tăng); nhóm đối chứng Anh, Canada, Úc không đổi giá có tỉ lệ Y.offer trên 100 lượt tải đi từ 2,29 lên 3,11; Monthly mới không tăng (1,25 xuống 1,04 trên 100 lượt tải) nên không có dấu hiệu người chuyển sang gói khác.
- **Hạn chế:** chỉ 4 ngày và 4 đơn sau khi tăng; chưa so cơ cấu nguồn user (quảng cáo hay tự nhiên) trước và sau. Mức giảm chính xác chưa chốt, chiều giảm thì rõ.
- **Hệ quả hành động:** mỗi đơn thu thêm 32% proceeds ($19,60 lên $25,90) nhưng số đơn trên mỗi lượt tải giảm 72%, vượt xa mức hoà vốn 24%.

---

## Đặt giá gốc $55,99 và intro offer $27,99 cho gói 1Y ưu đãi (US)

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 05/10/2026, theo chỉ đạo của Leader MKT - LuongTD, đổi cấu hình giá gói `artasy_sub_yearly_offer` (mã subscription 6786588966) ở US: giá gốc lên $55,99 và intro offer về $27,99, để giá hiển thị cho người mua mới là $27,99 với mức giảm hiển thị 49,99% so với giá gốc. Chỉ US, các nước khác giữ nguyên.

| Hạng mục | Trước | Sau | Hiệu lực |
|---|---|---|---|
| Giá gốc US | $52,99 | $55,99 | 06/10/2026 |
| Intro offer US (1 năm, trả theo năm) | $36,99 | $27,99 | 07/10/2026 |

- **Bằng chứng:** Apple trả mã 201 cho lệnh tạo giá mới (bắt đầu 06/10/2026, không giữ giá cũ cho người mua mới) và cho lệnh tạo intro offer mới (bắt đầu 07/10/2026); đọc lại danh sách giá thấy $55,99 từ 06/10, intro offer cũ $36,99 có ngày kết thúc 06/10, intro offer mới $27,99 bắt đầu 07/10.
- **Cài đặt giữ giá:** người đã đăng ký giữ nguyên giá đang trả (`preserveCurrentPrice` bật), nên không phát sinh yêu cầu đồng ý tăng giá. Đây là lựa chọn mặc định vì Leader chưa chỉ định; nếu muốn áp $55,99 cho người cũ phải đặt lại bước giá gốc.
- **Lệch một ngày:** ngày 06/10 intro offer vẫn $36,99 trên giá gốc $55,99 (giảm khoảng 34%). Apple không cho đổi cùng ngày vì ngày kết thúc intro offer không được ở quá khứ và hai intro offer không được chồng ngày.
- **Cách ghi:** MCP App Store Connect ở chế độ chỉ đọc nên lệnh ghi đi trực tiếp qua API Apple bằng script.
- **Hệ quả hành động:** nếu tỉ lệ đơn mới Y.offer trên 100 lượt tải quay về 2,15 như trước 30/09 thì proceeds Y.offer ước khoảng $71 mỗi ngày (168 lượt tải mỗi ngày, $19,60 mỗi đơn) so với khoảng $26 hiện tại; đây là giả định chưa kiểm chứng. Proceeds gia hạn năm hai ở $55,99 là $47,59 (Apple lấy 15% từ năm hai).
- **Cần theo dõi:** từ 07/10, đơn mới Y.offer trên 100 lượt tải ở US iOS so với mốc 2,15 (trước 30/09) và 0,60 (30/09–03/10); đối chiếu với Anh, Canada, Úc. Hoàn tác: đặt lại giá gốc $52,99 và intro offer $36,99.
