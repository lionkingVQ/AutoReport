# Handling Bias — Tránh Sai Lầm Phân Tích

> Reference cho UA Paid Ads Specialist khi review campaign để tránh cognitive bias và data bias trong phân tích.

---

## 1. Cognitive Bias (sai lệch nhận thức)

### Confirmation Bias — Chỉ tìm dữ liệu ủng hộ niềm tin sẵn có

- ❌ "Caption ngắn hiệu quả hơn" → chỉ test 3 bản ngắn, bỏ qua storytelling
- ✅ Kiểm tra cohort, A/B test đa dạng, phân khúc user
- ✅ Không hỏi dẫn dắt ("Icon này đẹp đúng không?"), mà hỏi mở ("Có data so sánh nào?")

### Anchoring Bias — Quá phụ thuộc vào con số ban đầu

- ❌ "Ad A từng CTR 5% tuần đầu" → tiếp tục scale dù CTR đã giảm
- ✅ Luôn so sánh với data tổng thể, không chỉ con số ban đầu
- ✅ Hỏi: "Nếu không biết con số đầu tiên, tôi sẽ đánh giá thế nào?"

### Availability/Recency Bias — Đánh giá dựa trên sự kiện gần nhất

- ❌ Install tăng 3 ngày sau đổi icon → kết luận icon mới hiệu quả (bỏ qua seasonality)
- ✅ Phân tích dài hạn (3-6 tháng), xác định tất cả yếu tố ảnh hưởng
- ✅ Dùng cohort analysis và A/B testing thay vì data tổng hợp

---

## 2. Statistical Bias (sai lệch thống kê)

### Survivorship Bias — Chỉ nhìn nhóm thành công

- ❌ Đối thủ chỉ chạy UGC Review → mình cũng chỉ chạy UGC Review
- ✅ Hỏi: "Tại sao đối thủ KHÔNG chạy format khác?"
- ✅ A/B test các format, phân tích cả điểm yếu

### Sampling Bias — Mẫu dữ liệu không đại diện

- ❌ Nghiên cứu keyword VN → áp dụng cho Thái Lan, Indonesia
- ✅ Nghiên cứu riêng từng thị trường (nhân khẩu học, văn hóa, ngôn ngữ)
- ✅ Stratified sampling: phân tầng theo quốc gia/segment

### Outlier Bias — Bị điểm bất thường dẫn dắt

- ❌ 1 ad group CPI 1.000đ (vs avg 15.000đ) → đổ hết budget vào
- ✅ Kiểm tra: chạy bao lâu? Audience quality? Volume?
- ✅ So sánh median vs mean, visualize phân phối

### Simpson's Paradox — Xu hướng đảo ngược khi gộp data

- ❌ Meta tổng thể tốt hơn TikTok → dừng TikTok
- ✅ TikTok user có thể chất lượng hơn (retention, ROAS cao hơn)
- ✅ Breakdown rõ từng subset, không chỉ nhìn số tổng

---

## 3. Checklist chống bias — Chạy trước MỌI kết luận

- [ ] Mình có đang chỉ nhìn data ủng hộ ý kiến sẵn có? (Confirmation)
- [ ] Mình có đang bám vào 1 con số cũ để đánh giá? (Anchoring)
- [ ] Mình có đang bị sự kiện gần nhất ảnh hưởng? (Recency)
- [ ] Mình có đang bỏ qua nhóm thất bại/churn? (Survivorship)
- [ ] Data này có đại diện cho thị trường/segment đang phân tích? (Sampling)
- [ ] Có outlier nào đang kéo lệch trung bình? (Outlier)
- [ ] Kết luận tổng có thay đổi khi breakdown theo segment? (Simpson's)

Nếu trả lời "có" cho bất kỳ câu nào → dừng lại, xem xét lại kết luận trước khi tiếp tục.
