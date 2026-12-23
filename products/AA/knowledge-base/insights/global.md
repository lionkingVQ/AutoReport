# Insights — Toàn cục

> **Cập nhật:** 28/10/2026 | **Nguồn:** Leader MKT - LuongTD (02/10/2026); báo cáo bán hàng Apple, Business Metrics và chi tiêu quảng cáo của AA (đọc lại ngày 28/10/2026); ghi chú phiên 02/10/2026
> Những mẫu hình lặp lại đã quan sát được: mùa vụ, hành vi người dùng, đánh đổi giữa các kênh. Skill đọc file này trước khi phân tích để không kết luận lại thứ đã biết.

---

## Điền gì vào đây

Mỗi mục là một **quan sát đã kiểm**, không phải phỏng đoán. Viết theo dạng:

> **[Tên mẫu hình]** — mô tả · **Bằng chứng:** số liệu + kỳ + nguồn · **Độ tin:** ✅ đã kiểm / 🟡 nhiều khả năng / ⚠️ giả định · **Cập nhật:** dd/mm/yyyy

Cái gì chưa có bằng chứng thì để ⚠️ và ghi rõ cần data nào để kiểm. Đừng nâng độ tin vì thấy hợp lý.

## Mùa vụ

*(Nghỉ lễ, kỳ thi, mùa tuyển sinh — thứ làm lượng người dùng hoạt động lên xuống theo lịch. **Verify theo từng thị trường**, đừng suy từ thị trường này sang thị trường khác.)*

## Hành vi người dùng

- Chuyển đổi mua theo loại paywall (`paywall_source`) và hành vi trước paywall `app_bar`: xem [paywall-conversion.md](paywall-conversion.md).
- Retention D1 iOS, WAU/DAU tháng 09–10/2026 và mức tập trung hoạt động của người trả tiền: xem [retention-and-activity.md](retention-and-activity.md).

## Đánh đổi giữa các kênh

*(Ví dụ loại: tăng chi quảng cáo thì organic giảm bao nhiêu — thứ chỉ thấy khi nhìn hai kênh cùng lúc.)*

**Quảng cáo xem trên điện thoại, cài trên iPad: CPI quy gán có thể cao hơn chi phí thật; halo chưa được chứng minh** — Leader MKT - LuongTD (02/10/2026): AA là app tô màu chỉ dùng thoải mái trên iPad, còn người dùng lướt mạng xã hội trên điện thoại. Giả thuyết: họ thấy quảng cáo Meta/TikTok trên điện thoại, rồi mở App Store trên iPad và cài; lượt cài đó không quy về quảng cáo mà vào `User Organic`. Hệ quả Leader nêu: (1) CPI quy gán và `User Ads` có thể cao hơn chi phí thật cho mỗi user, chi quảng cáo có thể kéo `User Organic` lên; (2) nhắm quảng cáo riêng cho iPad bị giới hạn nguồn cung và bỏ lỡ lượt xem trên điện thoại.

**Loại:** Hypothesis (halo từ điện thoại sang iPad) · Observation (khe hở ghi nhận lượt cài iPhone) | **Độ tin:** ⚠️ Assumption (halo: chưa chứng minh, chưa bác bỏ) · 🟡 Likely (khe hở ghi nhận) | **Cập nhật:** 28/10/2026

- **Nền sản phẩm:** iPad chiếm 94,6% đơn mới của AA (báo cáo bán hàng Apple 14/05–17/09/2026, xem [positioning-global.md](../strategy/positioning-global.md)). US iOS, 05/04–24/09/2026: iPad 2,86% đơn mới trên lượt tải đầu so với iPhone 0,87%; Meta và TikTok mang về chủ yếu iPhone (Meta 65–72% phần lượt tải tăng thêm, TikTok 100%) — báo cáo `all_research_all_20260925_user-behavior-money-map_2025-09_2026-08.md`, mục 3.2. Trong cohort iOS cài 23/09–17/10, 74,2% user mới là máy tính bảng ([retention-and-activity.md](retention-and-activity.md)).
- **Đã kiểm lại 28/10/2026, hai đợt chi dồn ở US tháng 09/2026:** lượt tải lần đầu (`Product Type Identifier` = `1F`) ở US theo thiết bị trong báo cáo bán hàng Apple `products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-09.csv`, đặt cạnh chi tiêu US theo ngày trong `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv`:
  - Đợt Meta US 08–11/09 (chi 9,77 triệu đồng, CPI báo cáo 58.855 đồng): iPhone 125 · 100 · 75 · 20 lượt mỗi ngày, iPad 116 · 143 · 114 · 99.
  - Đợt TikTok US 16–21/09 (chi 36,05 triệu đồng, CPI báo cáo 138.112 đồng): iPhone 81 · 65 · 69 · 128 · 129 · 16, iPad 77 · 68 · 92 · 110 · 143 · 83.
  - Nền (16 ngày không dồn chi: 01–07/09, 13–15/09, 22–27/09): iPhone 10–27 lượt mỗi ngày (trung bình 18), iPad 78–138 (trung bình 98). Phần dư so với nền: iPhone ≈ +247 (Meta) và ≈ +378 (TikTok), iPad ≈ +78 và ≈ −17. Ghi chú phiên 02/10/2026 (nền tính khác): iPhone +255 và +386, iPad +98 và −56; iPad cũng không tăng trong 7 ngày kế tiếp. Cùng hướng: phần dư là iPhone, iPad không tăng.
  - Đợt Meta: `User Ads` của US iOS (Business Metrics) là 35 · 18 · 36 · 30 trong 4 ngày (28–50 mỗi ngày ở 01–07/09), trong khi `User Organic` là 187 · 196 · 223 · 131 (82–95 ở 01–04/09). Nhiều khả năng lượt cài iPhone do quảng cáo kéo về đã được ghi vào `User Organic`: đây là khe hở ghi nhận, không phải bằng chứng halo từ điện thoại sang iPad.
  - Nếu coi toàn bộ phần dư là do quảng cáo (cận trên của hiệu ứng), chi phí cho mỗi lượt tải Apple tăng thêm là ≈27,7 nghìn đồng (Meta) và ≈109 nghìn đồng (TikTok) theo ghi chú phiên 02/10/2026 (≈30 nghìn và ≈100 nghìn khi tính lại với nền trên), so với CPI báo cáo 58,9 nghìn và 138 nghìn đồng. Nếu chỉ một phần dư do quảng cáo thì chi phí thật cao hơn các số này.
- **Tương quan:** chi tiêu US Meta + TikTok theo ngày so với `User tổng` US iOS (Business Metrics), 01–29/09/2026 (ngày 30/09 của Business Metrics chưa đủ dữ liệu): r = +0,56 (ghi chú phiên 02/10: +0,57). Bỏ hai khoảng dồn chi 08–11/09 và 16–21/09 thì còn r = +0,18 (19 ngày): tương quan do hai đợt dồn chi tạo ra.
- **Chưa chứng minh** (theo ghi chú của phiên phân tích ngày 02/10/2026, chưa kiểm lại bằng file trong repo): (1) so sánh khác-biệt-trong-khác-biệt (DiD) lượt tải iPad Apple ở CA, GB, AU, SG, NZ (Meta + TikTok bắt đầu 22/09) với các nước không chạy: nhóm chạy ×1,62 so với ×0,97 của nhóm đối chứng, DiD ×1,43 (khoảng 0,84–2,43; p = 0,19); bỏ SG còn ×1,18; chỉ CA + GB ×1,19 (p = 0,35); 21% bộ 5 nước ngẫu nhiên cũng tăng ngang; nhóm chạy đã trôi xuống so với đối chứng trước 22/09 (placebo ×0,75–0,81): không chứng minh, không bác bỏ. (2) Hồi quy theo ngày của organic theo chi tiêu không qua kiểm placebo dẫn trước (chi tiêu của ngày tương lai "dự đoán" hôm nay), nên không phải bằng chứng. (3) Quy mô halo: chưa có số; hiệu ứng lên đơn mới cũng chưa đọc được (đơn mới mỗi ngày ở US: nền 4,1, hai đợt 5,0 và 4,2, mẫu quá nhỏ).
- **Cách chốt:** thử nghiệm bật/tắt hoặc bật theo đợt theo vùng địa lý và đo lượt tải Apple theo thiết bị theo nước; hoặc dùng Apple Analytics theo loại nguồn (Search/Browse/Referrer) × thiết bị. Báo cáo `all_research_inapp_20260915_audit-in-app-full_2026-08.md` (mục 8, Q5 halo, mức 🔴) đề xuất geo-holdout: tắt paid ở một cụm bang US tương đương và đo chênh lệch organic.
- **Hệ quả hành động:** khi xếp hạng dòng Meta/TikTok theo CPI quy gán hoặc "giá trị ÷ CPI" (trần US: iPad 15.751, iPhone 3.990 đồng, báo cáo money-map nói trên), ghi rõ số đó bỏ qua tác động chéo thiết bị và khe hở ghi nhận, nên có thể đánh giá thấp giá trị của Meta/TikTok. Không nêu độ lớn halo như sự thật.

## Mẫu hình đã bị bác bỏ

*(Giữ lại những thứ từng tin là đúng rồi hoá ra sai, kèm bằng chứng bác bỏ. Đây là mục dễ bỏ qua nhất và cũng tiết kiệm thời gian nhất về sau.)*
