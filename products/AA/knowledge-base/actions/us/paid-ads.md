# Hành động — Paid Ads, thị trường US

> **Cập nhật:** 28/10/2026 | **Nguồn:** thao tác trực tiếp trên tài khoản quảng cáo (TikTok 21/09/2026, Meta 20/10/2026), có bản ghi API; số theo ngày đọc từ `Raw Data/UA/Paid Ads/`
> Sổ các thay đổi cài đặt quảng cáo trả phí ở thị trường US. Đọc trước khi giải thích biến động chi tiêu hoặc lượt cài — mỗi mục ở đây là bằng chứng mức cài đặt, không phải suy từ chỉ số.

---

## Tắt campaign cài đặt TikTok `US_AA_ios_anhdm_16/9`

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 21/09/2026, 09:21:51 (giờ tài khoản TikTok) chuyển campaign `US_AA_ios_anhdm_16/9` (mã 1876460021587137, nhà quảng cáo eUp_Art001 — 7491946626748170248) từ ENABLE sang DISABLE theo chỉ đạo của Leader MKT - LuongTD. Nhóm quảng cáo `Creative test` (ngân sách 6.250.000 đ mỗi ngày) dừng phân phối theo campaign.

- **Bằng chứng:** phản hồi của TikTok cho lệnh đổi trạng thái (mã 0, OK, request 20260921172151ECA0F7CCB1CD45235C63); đọc lại trạng thái sau khi đổi cho `operation_status: DISABLE`, `secondary_status: CAMPAIGN_STATUS_DISABLE`, `modify_time 2026-09-21 09:21:51`; nhóm quảng cáo trả `ADGROUP_STATUS_CAMPAIGN_DISABLE`.
- **Bối cảnh lúc quyết:** campaign chạy 5 ngày (16–20/09), chi 31.262.160 đ, 217 lượt cài. Giá mỗi lượt cài đi từ 261.569 đ ngày đầu xuống 113.857 đ ngày thứ năm; CPM giảm 23,6%; tần suất giảm 1,63 → 1,36. Phân tích trước đó khuyến nghị giảm ngân sách thay vì tắt; Leader MKT chốt tắt hẳn.
- **Yếu tố gây nhiễu đã loại:** ngân sách nhóm không đổi suốt 5 ngày nên biến động của giá mỗi lượt cài không đến từ quy mô chi; số liệu đọc từ bản xuất breakdown của TikTok, đối chiếu khớp với báo cáo cấp nhà quảng cáo.
- **Hệ quả hành động:** chi TikTok của sản phẩm giảm từ 6.750.000 đ xuống 500.000 đ mỗi ngày — chỉ còn campaign tiếp cận `Global_AA_anhdm_17/9`. Từ 21/09 không còn campaign cài đặt nào chạy trên TikTok. Bật lại campaign này sẽ vào vòng học mới, giá mỗi lượt cài dự kiến quay về vùng cao của ngày đầu chứ không nối tiếp mức 113.857 đ.
- **Cần theo dõi:** lượt tải iOS ở US những ngày tới, để tách phần hụt do tắt quảng cáo với phần hụt do nguyên nhân khác.

---

## Chuyển hai ad set của campaign Test creative sang chỉ hiển thị trên Instagram

**Loại:** Decision | **Độ tin:** ✅ Verified

Ngày 20/10/2026, khoảng 09:31, theo chỉ đạo của Leader MKT - LuongTD, hai ad set `US_New` (mã 120249683570880372) và `Naomii` (mã 120249683364550372) của campaign `Test creative_AA_ios_huonglnq_15/10` (tài khoản Artasy `act_2284374015311688`, iOS, US) chuyển từ vị trí tự động (Advantage+) sang chỉ Instagram: `publisher_platforms = ["instagram"]`, đủ 7 vị trí Instagram. Ad set thứ ba đang chạy (nhóm `Naomii` của campaign `US_AA_ios_anhdm_22/9`) vốn đã chỉ Instagram nên không đụng. Khoảng 91 ad set đang tạm dừng cũng không đụng: bật lại một campaign cũ thì có thể vẫn mang vị trí Facebook.

- **Bằng chứng:** Graph API đọc lại khớp ngay lúc ghi xong (ghi trong thông điệp commit `bd21c1a3` ngày 20/10/2026). File vị trí hiển thị `Raw Data/UA/Paid Ads/Meta/meta_placement_daily_AA_2026-04-01_2026-10-22.csv` (kéo 25/10/2026): campaign này có chi Facebook mỗi ngày 15–20/10 (1.951 · 40.407 · 111.255 · 135.382 · 174.749 · 90.130 đ) và một khoản nhỏ ở Threads trong cùng các ngày; từ 21/10 chỉ còn Instagram (21/10: 298.003 đ, 22/10: 394.316 đ). Mọi campaign có mặt trong file ngày 21–22/10 không còn chi Facebook, Threads hay Audience Network. Mã ad set, chi tiết "đủ 7 vị trí" và con số "khoảng 91 ad set đang tạm dừng" lấy từ nhật ký ngày 20/10, chưa đối chiếu lại vì file dữ liệu không có các thông tin này.
- **Bối cảnh lúc quyết:** Leader chốt ngay khi có phép so sánh vị trí hiển thị ngày 20/10/2026: CPI Instagram thấp hơn Facebook khoảng 26% trên cùng campaign (p = 0,03), 91% chi đã ở Instagram, chi Facebook chỉ 8% (theo ghi nhận phiên 20/10). Đã kiểm lại 28/10/2026 trên file vị trí: 01–19/10 Instagram chiếm 90,9% chi và Facebook 8,1% (khớp); từ 06/10 đến 20/10 mọi khoản chi Facebook của tài khoản (chỉ có ở 15–20/10) đều thuộc campaign Test creative. Con số 26% thì chưa dựng lại được: gộp cả tài khoản 01–19/10 cho Instagram 31.564 đ mỗi lượt cài so với Facebook 30.638 đ; ghép theo campaign và ngày thì tỉ lệ CPI Instagram trên Facebook nằm giữa 0,66 và 1,17 tuỳ cửa sổ, không cửa sổ nào đạt p < 0,05 trong các cách thử nhanh. Chưa có script tái lập phép so sánh, nên đừng trích 26% làm căn cứ ở nơi khác.
- **Yếu tố gây nhiễu chưa loại:** ở lần sửa này quảng cáo vào trạng thái duyệt lại (IN_PROCESS) và Meta không ghi nhận thêm lần sửa lớn (`last_sig_edit_ts` vẫn là 19/10), theo ghi nhận ngày 20/10, chưa kiểm lại. Lượt cài iOS còn được Meta cập nhật muộn nên số 21–24/10 chưa ổn định.
- **Hệ quả hành động:** từ 21/10 các ad set của campaign Test creative chỉ chạy Instagram. Hoàn tác từng ad set bằng `python scripts/meta_ads_update.py --adset-id <mã> --platforms auto` (hoặc `--platforms instagram,facebook`); mặc định chạy thử, `--apply` mới ghi thật. Cách dùng đầy đủ ở `scripts/README.md`.
- **Cần theo dõi:** (1) CPI của hai ad set kể từ lúc chuyển. Theo `Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` (kéo 25/10/2026), `US_New` cộng `Naomii` giai đoạn 17–20/10 (còn Facebook) chi 834.001 đ cho 30 lượt cài (CPI 27.800 đ); giai đoạn 21–24/10 (chỉ Instagram) chi 1.208.408 đ cho 15 lượt cài (CPI 80.561 đ). Campaign chỉ-Instagram từ trước, `US_AA_ios_anhdm_22/9`, đi từ 46.180 đ xuống 40.702 đ cùng hai giai đoạn. Mẫu nhỏ và lượt cài còn được cập nhật, nên chưa kết luận do đổi vị trí hiển thị hay do nguyên nhân khác (ví dụ ad set còn mới); kéo lại khi số ổn định. (2) Ba campaign Meta mới có chi từ 22–23/10 (`US_AA_ios_huonglnq_22/10`, `AU_AA_ios_huonglnq_22/10`, `CA_AA_ios_huonglnq_23/10`) không thuộc lần chuyển này, và file vị trí hiển thị mới tới 22/10 nên chưa biết chúng có chi Facebook hay không; kéo lại `meta_ads_pull.py --extras placement` để kiểm.
