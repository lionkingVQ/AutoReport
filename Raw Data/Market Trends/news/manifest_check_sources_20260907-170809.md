# Manifest — news_pull.py --check-sources

- Chạy lúc: `2026-09-07T17:08:09Z`
- Lệnh tái lập: `python scripts/news_pull.py --check-sources`
- Thị trường: JP, VN, TW, ID, US, KR, TH, DE, CN

## Bản đồ năng lực lần chạy này

| Thị trường | Nguồn | Trạng thái | Số dòng | Ghi chú / lỗi nguyên văn |
|---|---|---|---|---|
| JP | google_news top | OK | 30 |  |
| JP | news_outlet NHK | OK | 7 |  |
| JP | news_outlet Yahoo! News JP | OK | 8 |  |
| JP | news_outlet ITmedia | OK | 50 |  |
| VN | google_news top | OK | 26 |  |
| VN | news_outlet VnExpress | OK | 55 |  |
| VN | news_outlet Tuoi Tre | OK | 50 |  |
| VN | news_outlet Thanh Nien | OK | 60 |  |
| VN | news_outlet Dan Tri | OK | 100 |  |
| VN | news_outlet VietnamNet | OK | 1000 |  |
| TW | google_news top | OK | 34 |  |
| TW | news_outlet CNA 中央社 | OK | 20 |  |
| TW | news_outlet 自由時報 | OK | 40 |  |
| TW | news_outlet ETtoday | OK | 50 |  |
| ID | google_news top | OK | 38 |  |
| ID | news_outlet Detik | OK | 100 |  |
| ID | news_outlet Antara | OK | 50 |  |
| ID | news_outlet CNN Indonesia | OK | 100 |  |
| US | google_news top | OK | 38 |  |
| US | news_outlet NPR | OK | 10 |  |
| US | news_outlet BBC News | OK | 33 |  |
| US | news_outlet The Guardian US | OK | 33 |  |
| KR | google_news top | OK | 34 |  |
| KR | news_outlet Yonhap | OK | 120 |  |
| KR | news_outlet Hankyoreh | OK | 30 |  |
| KR | news_outlet The Korea Herald | OK | 50 |  |
| TH | google_news top | OK | 38 |  |
| TH | news_outlet Bangkok Post | OK | 10 |  |
| TH | news_outlet Thairath | OK | 20 |  |
| TH | news_outlet Matichon | OK | 50 |  |
| DE | google_news top | OK | 34 |  |
| DE | news_outlet tagesschau | OK | 85 |  |
| DE | news_outlet FAZ | OK | 163 |  |
| DE | news_outlet Spiegel | OK | 19 |  |
| DE | news_outlet Die Zeit | OK | 15 |  |
| CN | google_news top | OK | 26 |  |
| CN | news_outlet 中国新闻网 | OK | 30 |  |
| CN | news_outlet 人民网 时政 | OK | 100 |  |
| CN | news_outlet 人民网 社会 | OK | 100 |  |
| CN | news_outlet 人民网 国际 | OK | 100 |  |
| CN | news_outlet IT之家 | OK | 60 |  |

## Cảnh báo phương pháp

- Trần 100 bài/truy vấn tìm-theo-từ-khoá: lát nào `volume_type=censored` thì số đếm để trống, chỉ đọc được là ">=100, không đo được". Chỉ cộng các lát có `volume_type=articles`.
- `rank` = thứ tự Google/feed trả về, KHÔNG phải mức quan tâm hay lượt đọc.
- Số mục mỗi lượt không cố định (25-70 với đường Google, 7-1.000 với feed toà soạn) → tỷ trọng chủ đề phải tính theo NGÀY và luôn in kèm mẫu số tuyệt đối.
- Cấm so số bài giữa hai toà soạn: feed là trang 'mới nhất' của báo đó, độ dài do báo tự chọn.
- Tên toà soạn ở đường Google là nhãn Google gán, có thể khác cách viết giữa các thị trường.
- date_utc = ngày xuất bản theo feed, quy về UTC (lệch tới ±1 ngày so với giờ địa phương).
- 0 dòng = LỖI của phép đo, KHÔNG phải 'thị trường không có tin'.
- Chế độ --check-sources KHÔNG ghi dòng dữ liệu nào.
- BỘ LUẬT CHỦ ĐỀ PHỦ MỎNG: TH (th) đang ở mức `partial` trong config/topic_taxonomy_universal.json — mức `partial` do cổng đo `taxonomy_script_coverage()` chấm (số nhánh từ khoá trên mỗi nhóm quá thưa). Bảng tỷ trọng chủ đề của các ô này nói về ĐỘ MỎNG CỦA TỪ ĐIỂN nhiều hơn nói về thị trường; tỷ lệ `OTHER` THẬT do bước gộp tự tính và in ngay trong báo cáo — đọc số đó, đừng đoán. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` rồi mới dùng số.
- BỘ LUẬT CHỦ ĐỀ CHƯA PHỦ NGÔN NGỮ: DE (de) — config/topic_taxonomy_universal.json chỉ khai từ khoá cho en, id, ja, ko, th, vi, zh. Các ô này sẽ có tỷ lệ `OTHER` rất cao; đó là THIẾU TỪ KHOÁ, KHÔNG phải 'thị trường không quan tâm gì'. Bổ sung nhánh ngôn ngữ vào `topics[].pattern` (và thêm mã vào `languages`) trước khi đọc bảng tỷ trọng chủ đề.
