# Xu hướng thị trường — tổng hợp 9 thị trường (2026-09-07 → 2026-09-07)

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

> Đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào. Tỷ trọng tính riêng theo từng nguồn rồi lấy tổng số mục theo chủ đề để xếp hạng — con số dưới đây là **số mục quan sát được**, không phải số người.

## Nhóm chủ đề dẫn đầu theo thị trường

| Thị trường | Tổng tín hiệu | Chưa phân loại | Top 1 | Top 2 | Top 3 | Cờ hoãn lịch |
|---|---|---|---|---|---|---|
| JP | 525 | 443/525 (84%) | Công nghệ · AI · sản phẩm số (20) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (15) | Kinh tế · tài chính · giá cả · việc làm (9) | 9 |
| VN | 675 | 448/675 (66%) | Tội phạm · pháp lý · điều tra (43) | Chính trị · chính quyền · bầu cử (31) | Thể thao (29) | 27 |
| TW | 261 | 171/261 (66%) | Chính trị · chính quyền · bầu cử (19) | Công nghệ · AI · sản phẩm số (14) | Thể thao (12) | 12 |
| ID | 576 | 403/576 (70%) | Thiên tai · thời tiết · tai nạn diện rộng (60) | Chính trị · chính quyền · bầu cử (31) | Tội phạm · pháp lý · điều tra (29) | 56 |
| US | 556 | 465/556 (84%) | Chính trị · chính quyền · bầu cử (17) | Công nghệ · AI · sản phẩm số (15) | Tội phạm · pháp lý · điều tra (10) | 14 |
| KR | 558 | 429/558 (77%) | Chính trị · chính quyền · bầu cử (41) | Thể thao (20) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (11) | 15 |
| TH | 481 | 399/481 (83%) | Chính trị · chính quyền · bầu cử (14) | Kinh tế · tài chính · giá cả · việc làm (12) | Công nghệ · AI · sản phẩm số (12) | 8 |
| DE | 587 | 387/587 (66%) | Chính trị · chính quyền · bầu cử (102) | Thể thao (20) | Chiến tranh · xung đột · an ninh quốc tế (10) | 19 |
| CN | 276 | 205/276 (74%) | Công nghệ · AI · sản phẩm số (28) | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới (18) | Chính trị · chính quyền · bầu cử (8) | 1 |

## Độ phủ nguồn theo thị trường

| Thị trường | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| JP | 130 | 10 | 20 | 21 | 314 | 30 |
| VN | 160 | 10 | 303 | 21 | 152 | 30 |
| TW | 100 | 10 | 110 | 12 | — | 30 |
| ID | 113 | 10 | 238 | 21 | 164 | 30 |
| US | 196 | 10 | 46 | 23 | 251 | 30 |
| KR | 112 | 10 | 180 | 12 | 214 | 30 |
| TH | 132 | 10 | 80 | 24 | 205 | 30 |
| DE | 242 | 10 | 112 | 12 | 183 | 30 |
| CN | 186 | — | 90 | — | — | — |

> Ô trống nghĩa là **nguồn đó không phát hành cho thị trường này** hoặc **lần kéo gần nhất chưa phủ tới** — hai thứ khác nhau, xem manifest của từng nguồn trong `Raw Data/Market Trends/<nguồn>/` để biết là cái nào.
