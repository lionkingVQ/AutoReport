# Manifest — gdelt_pull.py --check-sources

- Chạy lúc: `2026-08-21T17:06:07Z`
- Lệnh tái lập: `python scripts/gdelt_pull.py --check-sources --markets JP,VN`
- Thị trường: JP, VN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | artlist · country:JA | OK | 5 | khớp bảng GDELT: JA Japan · 5 bài · nintendoworldreport.com, pushsquare.com, zdnet.com |
| VN | artlist · country:VM | OK | 5 | khớp bảng GDELT: VM Vietnam, Democratic Republic of · 5 bài · baochinhphu.vn, baomoi.com, thethaovanhoa.vn, tienphong.vn |

## Cảnh báo phương pháp

- GDELT đo báo chí ĐƯỢC SỐ HOÁ VÀ ĐƯỢC GDELT THU — độ phủ lệch theo nước và theo ngôn ngữ. Mọi % ở đây là % TRONG KHO GDELT, KHÔNG phải % báo chí của nước đó.
- sourcecountry = nước của TRANG BÁO, không phải nước của sự kiện.
- Truy vấn tiếng Anh VẪN chạm tới báo bản địa (GDELT khớp trên bản dịch máy) — đo 21/08/2026: `typhoon sourcecountry:JA` trả 20/20 bài có `language` = ngôn ngữ bản địa (mã `jpn`). Ngược lại, truy vấn chữ bản địa thì hoặc bị từ chối vì quá ngắn, hoặc thưa tới mức không đo được.
- MẪU SỐ của timelinevol là TOÀN CẦU, không phải của nước đang cắt (đo: `norm` giống nhau ở `typhoon` và `typhoon sourcecountry:JA`) → CẤM so con số này giữa hai nước; xếp hạng chủ đề trong CÙNG một thị trường thì vẫn đúng. Muốn '% báo nước đó' thì bật --with-raw (cột share_in_country_pct trong extra_json).
- volume_type=share_pct gộp mốc→ngày bằng TRUNG BÌNH KHÔNG TRỌNG SỐ (xấp xỉ, đo lệch ~30% so với tỷ lệ đúng ở JP/typhoon 19/08). Muốn tỷ lệ ngày đúng nghĩa thì bật --with-raw.
- Không so % giữa hai truy vấn có độ rộng từ khoá khác nhau; bảng quét chủ đề chỉ đọc theo thời gian và theo thứ hạng tương đối.
- GDELT đếm BÀI BÁO, không đếm NGƯỜI. Không diễn giải thành 'bao nhiêu người quan tâm'.
- rank chỉ có nghĩa ở chế độ quét chủ đề (hạng nhóm trong cùng thị trường/cửa sổ).
- artlist là MẪU (trần 250 bài/truy vấn, sắp theo hybridrel) — cấm cộng số dòng artlist để nói 'có bao nhiêu bài'; việc đếm là của --mode timeline --with-raw.
- Mốc thời gian là UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'báo chí không nói gì'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
- Đã dùng 14 lượt gọi.
