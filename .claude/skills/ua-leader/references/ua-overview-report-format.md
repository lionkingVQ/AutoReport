# UA Overview — báo cáo UA cấp leader gửi email

> **Cập nhật:** 28/10/2026 | **Nguồn:** phản hồi liên tiếp của Leader MKT (LuongTD) qua các lượt dựng báo cáo, chốt 27/10/2026; chuyển từ memory local vào repo 28/10/2026
> Đọc khi dựng báo cáo UA định kỳ cho cấp leader (gửi email), tiêu đề **"<dự án> UA Overview"**. Khác báo cáo tuần khoá cứng (`_shared/ua-weekly-report-structure.md`) và báo cáo danh mục UA (`scripts/ua_portfolio`). Số đã đo của từng sản phẩm nằm ở `products/<MÃ>/knowledge-base/data-notes/`, không nằm ở đây.

---

## 1. Luồng cố định

1. **Overview** đứng đầu = Re, CR, User tổng (kèm PoP, YoY, chỉ ghi số).
2. Khối **Vấn đề**, rồi khối **Recommendation** (đánh số P1/R1…). **Không còn mục "Cần quyết"**; chỉ liệt kê vấn đề THẬT.
3. Theo thị trường (đóng góp, lý do chính).
4. Từng market × platform.
5. Ghi chú.

**Mỗi market × platform tách tiếp thành 2 dòng: Organic và Ads.** Mỗi dòng có một chỉ số chính (tên, Δ% PoP, Δ user) + Vấn đề + Recommendation, hoặc ghi **"Không có vấn đề"** (kèm lý do ngắn nếu số xấu nhưng không thật).

Giọng nghiệp vụ trung tính, dùng "Overview". Kèm bản HTML (kiểu Signal) cạnh bản `.md` chuẩn repo.

## 2. Vì sao có các luật này (phản hồi của Leader MKT)

- Bảng liệt kê đủ số cho từng ô là "bừa bãi"; câu văn vẻ ("ăn hết…") là thừa và nghiêng chiều.
- Bỏ "Cần quyết": phải nêu **vấn đề** trước — xác định đúng vấn đề thì giải pháp mới đúng.
- Phân cấp thị giác chưa rõ khi chỉ đen trắng.
- Báo cáo thật 27/10/2026: một ô có User Organic giảm mà Recommendation lại là hạ trần chi Meta/ASA — "organic giảm thì phải tìm đúng vấn đề và cải thiện organic". Kèm yêu cầu tách Organic/Ads từng ô, phần Ads không vấn đề thì ghi "không có vấn đề", và phần Vấn đề chỉ cần thông tin chính (đang quá nhiều số, rất khó đọc).

## 3. Recommendation phải tác động đúng thành phần của vấn đề

- **Organic** giảm → ASO / hiện diện store / nhu cầu thương hiệu (hoặc kiểm chứng paid thay organic nếu có dấu hiệu — nói rõ là giả thuyết).
- **Spend** → ngân sách. **CPI** → creative / targeting / bid / từ khoá.
- Không viết giải pháp theo phía dữ liệu dễ lấy.
- Chỉ đề xuất hạ chi vì "paid lấn organic" khi hồi quy nhiều tuần cho hệ số rõ.
- Ô có phần số **ước lượng** mà phần giảm nằm ở ngày ước lượng → ghi **"Chưa xác nhận"** kèm đúng nguồn còn thiếu; Recommendation = chốt số thật; tiêu đề email đếm riêng "N chưa xác nhận".

## 4. Truy nguyên nhân trong ĐÚNG thành phần

- Organic iOS = phễu Impression → Tap → Install của nguồn App Store search trừ phần ASA, đối chiếu nhu cầu thương hiệu (ASA Brand), thử nghiệm PPO, In-App Event, phiên bản.
- Organic Android = phễu cửa hàng Play theo nguồn truy cập.

## 5. Khi nào mới là "vấn đề"

Chỉ khi cả ba cùng đúng: PoP xấu **≥15%**, tác động **≥100 user/tuần**, VÀ vẫn xấu **≥15% so với trung bình 3 tuần trước**. Loại ca "tuần liền kỳ cao bất thường" (liền kỳ bị một nguồn quảng cáo đẩy cao nên kỳ này trông như tụt) → ghi "Không có vấn đề".

## 6. Dòng Vấn đề

Tối đa ~1 câu, 2–3 số chính; bằng chứng phụ để ra ngoài.

## 7. Phân cấp thị giác

H1 42 · Overview 32 · mục 22 · bảng 14. Vạch 4px trên mục Overview. Nền xám trung tính cho dải KPI. Đỏ cho Vấn đề + teal cho Recommendation, chỉ ở chữ/vạch.

## 8. Số ước lượng

Đánh dấu **≈**, nêu phương pháp, kèm sai số thử ngược (ước lượng cho các ngày đã biết rồi so với số thật).

## 9. Trước khi giao

- `python scripts/visual_lint.py --html <file>` → 0 FAIL; `report_lint` → 0 phát hiện (tên file `all_ua_all_<YYYYMMDD>_ua-overview_<từ>_<đến>.md`).
- Quét từ drama/văn vẻ (kể cả "thắng").
- Chụp 3 khổ 1440/1024/390 và đọc từng lát; đo va chạm cột ở 390/360.
- Bản HTML phải đi qua skill `visualizer`.
