# Xu hướng thị trường — tổng hợp 7 thị trường (2026-08-17 → 2026-08-21)

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** gdelt, google_news, google_trends, news_outlet, reddit, tiktok, wikipedia, x_trends, youtube  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

> ĐÃ LOẠI 895 dòng truy vấn từ khoá — mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra.

> Đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào. Tỷ trọng tính riêng theo từng nguồn rồi lấy tổng số mục theo chủ đề để xếp hạng — con số dưới đây là **số mục quan sát được**, không phải số người.

## Nhóm chủ đề dẫn đầu theo thị trường

| Thị trường | Tổng tín hiệu | Chưa phân loại | Top 1 | Top 2 | Top 3 | Cờ hoãn lịch |
|---|---|---|---|---|---|---|
| BR | 199 | 131/199 (66%) | Thể thao (43) | Chính trị · chính quyền · bầu cử (9) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (8) | 5 |
| ID | 948 | 730/948 (77%) | Thiên tai · thời tiết · tai nạn diện rộng (54) | Tội phạm · pháp lý · điều tra (43) | Chính trị · chính quyền · bầu cử (41) | 57 |
| JP | 1344 | 1036/1344 (77%) | Thể thao (71) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (67) | Thiên tai · thời tiết · tai nạn diện rộng (26) | 39 |
| TH | 38 | 31/38 (82%) | Thiên tai · thời tiết · tai nạn diện rộng (2) | Kinh tế · tài chính · giá cả · việc làm (2) | Công nghệ · AI · sản phẩm số (1) | 3 |
| TW | 560 | 415/560 (74%) | Chính trị · chính quyền · bầu cử (39) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (32) | Thiên tai · thời tiết · tai nạn diện rộng (15) | 24 |
| US | 1043 | 800/1043 (77%) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (72) | Thể thao (34) | Chính trị · chính quyền · bầu cử (33) | 28 |
| VN | 1368 | 836/1368 (61%) | Thể thao (122) | Tội phạm · pháp lý · điều tra (83) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình (49) | 55 |

## Độ phủ nguồn theo thị trường

| Thị trường | gdelt | google_news | google_trends | news_outlet | reddit | tiktok | wikipedia | x_trends | youtube |
|---|---|---|---|---|---|---|---|---|---|
| BR | — | — | — | — | — | — | 200 | — | — |
| ID | — | 74 | — | 250 | — | — | 200 | 249 | 183 |
| JP | 31 | 197 | 10 | 58 | 83 | 24 | 238 | 529 | 186 |
| TH | — | 38 | — | — | — | — | — | — | — |
| TW | 5 | 69 | 10 | 110 | 26 | — | 200 | — | 144 |
| US | 10 | 193 | — | 78 | 16 | 24 | 220 | 341 | 182 |
| VN | 68 | 259 | 10 | 369 | 49 | 19 | 233 | 182 | 190 |

> Ô trống nghĩa là **nguồn đó không phát hành cho thị trường này** hoặc **lần kéo gần nhất chưa phủ tới** — hai thứ khác nhau, xem manifest của từng nguồn trong `Raw Data/Market Trends/<nguồn>/` để biết là cái nào.
