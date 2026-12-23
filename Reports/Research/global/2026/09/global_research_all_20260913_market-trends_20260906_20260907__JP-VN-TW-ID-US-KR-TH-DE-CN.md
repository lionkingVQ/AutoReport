# Xu hướng thị trường — tổng hợp 9 thị trường (2026-09-06 → 2026-09-07)

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

> Đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào. Tỷ trọng tính riêng theo từng nguồn rồi lấy tổng số mục theo chủ đề để xếp hạng — con số dưới đây là **số mục quan sát được**, không phải số người.

## Nhóm chủ đề dẫn đầu theo thị trường

| Thị trường | Tổng tín hiệu | Chưa phân loại | Top 1 | Top 2 | Top 3 | Cờ hoãn lịch |
|---|---|---|---|---|---|---|
| JP | 909 | 436/909 (48%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (195) | Công nghệ · AI · sản phẩm số (59) | Thể thao (41) | 49 |
| VN | 1093 | 405/1093 (37%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (199) | Tội phạm · pháp lý · điều tra (71) | Chính trị · chính quyền · bầu cử (55) | 80 |
| TW | 564 | 167/564 (30%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (136) | Chính trị · chính quyền · bầu cử (44) | Kinh tế · tài chính · giá cả · việc làm (36) | 35 |
| ID | 904 | 322/904 (36%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (163) | Thiên tai · thời tiết · tai nạn diện rộng (140) | Chính trị · chính quyền · bầu cử (64) | 154 |
| US | 949 | 500/949 (53%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (193) | Công nghệ · AI · sản phẩm số (44) | Chính trị · chính quyền · bầu cử (32) | 41 |
| KR | 923 | 382/923 (41%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (192) | Chính trị · chính quyền · bầu cử (70) | Kinh tế · tài chính · giá cả · việc làm (43) | 62 |
| TH | 738 | 315/738 (43%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (208) | Công nghệ · AI · sản phẩm số (35) | Kinh tế · tài chính · giá cả · việc làm (29) | 39 |
| DE | 937 | 362/937 (39%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (188) | Chính trị · chính quyền · bầu cử (133) | Chiến tranh · xung đột · an ninh quốc tế (43) | 58 |
| CN | 540 | 138/540 (26%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (174) | Công nghệ · AI · sản phẩm số (62) | Kinh tế · tài chính · giá cả · việc làm (29) | 12 |

## Độ phủ nguồn theo thị trường

| Thị trường | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| JP | 371 | 10 | 22 | 21 | 314 | 171 |
| VN | 406 | 10 | 328 | 21 | 152 | 177 |
| TW | 304 | 10 | 110 | 12 | — | 129 |
| ID | 304 | 10 | 250 | 21 | 164 | 155 |
| US | 432 | 10 | 62 | 23 | 251 | 172 |
| KR | 339 | 10 | 180 | 12 | 214 | 168 |
| TH | 243 | 10 | 80 | 24 | 205 | 176 |
| DE | 420 | 10 | 136 | 12 | 183 | 180 |
| CN | 301 | — | 90 | — | — | 149 |

> Ô trống nghĩa là **nguồn đó không phát hành cho thị trường này** hoặc **lần kéo gần nhất chưa phủ tới** — hai thứ khác nhau, xem manifest của từng nguồn trong `Raw Data/Market Trends/<nguồn>/` để biết là cái nào.
