# Pricing Psychology — Framework tâm lý giá cho Subscription App

> Reference cho Monetization Specialist khi design pricing, packaging, và offer.

---

## 1. Anchoring — Neo giá

**Cơ chế:** Não người dùng số đầu tiên nhìn thấy làm điểm tham chiếu cho mọi đánh giá sau.

**Áp dụng cho Mazii:**
- Hiển thị gói **Vĩnh viễn** trước → gói 1 năm trông "rẻ hơn" dù thực ra vẫn tốn nhiều
- Nếu có 2 tier: hiển thị AI (cao hơn) trước → Premium trông affordable
- Trong sale: luôn show giá gốc rõ ràng trước khi show giá sale

**Checklist anchoring:**
- [ ] Gói đắt nhất có được hiển thị trước không?
- [ ] Giá gốc (trước discount) có hiển thị rõ không?
- [ ] Size/font giá gốc có lớn hơn hoặc bằng giá sale không?

---

## 2. Decoy Effect — Gói mồi nhử

**Cơ chế:** Thêm 1 option kém hấp dẫn để làm option target trở nên rõ ràng là lựa chọn tốt nhất.

**Cấu trúc chuẩn:**
```
Gói A (entry): Ít feature hoặc giá/value thấp → làm gói B trông tốt hơn
Gói B (target ★): Feature đủ dùng, value tốt nhất → đây là gói muốn user chọn
Gói C (premium): Feature thêm ít nhưng giá cao hơn nhiều → làm anchor, ít người chọn
```

**Áp dụng cho Mazii (billing cycles):**
```
3 tháng: [giá]  → Entry point, cost/tháng cao nhất → làm 1 năm trông "tiết kiệm hơn"
1 năm:   [giá] ★ → Target — cost/tháng thấp, đủ dùng lâu
Vĩnh viễn: [giá] → Premium anchor — one-time, ai muốn commitment cao nhất
```

**Lưu ý Mazii:** Vĩnh viễn là "best choice" → cần cân nhắc có muốn làm target hay anchor.

---

## 3. Charm Pricing — Định giá kỳ diệu

**Cơ chế:** Giá kết thúc bằng 9 → não đọc tầng đầu (99K đọc là "chín mươi mấy", không phải "gần một trăm").

**Rule of thumb:**
- VN: 99.000đ, 149.000đ, 499.000đ
- JP: ¥490, ¥980, ¥2.980
- TW: NT$89, NT$199, NT$599
- ID: Rp49.000, Rp99.000

**Khi nào KHÔNG dùng charm pricing:**
- Premium positioning: số tròn đôi khi trông "premium" hơn (¥1.000 thay ¥980)
- Khi giá quá phức tạp → đơn giản hóa ưu tiên hơn charm

---

## 4. Price-per-Day Framing — Quy đổi giá ngày

**Cơ chế:** Chia nhỏ giá → số nhỏ hơn → cảm giác "rẻ hơn" và dễ rationalize hơn.

**Công thức:**
```
Annual plan / 365 = giá/ngày
Ví dụ: 799K/năm → 799.000 / 365 ≈ 2.189đ/ngày → "Chỉ 2.200đ/ngày"
```

**Khi dùng:**
- So sánh với thứ everyday: "Ít hơn 1 ly trà sữa/tháng"
- Hiển thị song song: "799K/năm — chỉ 2.200đ/ngày"
- Trong ad copy và paywall headline

**Lưu ý:** Không dùng cho gói 3 tháng (cost/ngày cao hơn → phản tác dụng).

---

## 5. Loss Aversion — Sợ mất hơn muốn được

**Cơ chế:** Não người cảm thấy mất 100K đau gấp đôi so với niềm vui được 100K.

**Áp dụng:**
- Trial expiring: "Chỉ còn 2 ngày dùng Premium miễn phí" > "Bạn có 5 ngày dùng thử"
- Feature paywall: "Bạn sẽ mất [feature X] khi hết trial" > "Upgrade để giữ [feature X]"
- Upgrade prompt: "Đừng để streak học bị gián đoạn" > "Tiếp tục học không giới hạn"

**Framing công thức:** "Bạn sẽ MẤT [cái gì cụ thể]" thay vì "Bạn sẽ ĐƯỢC [cái gì cụ thể]"

---

## 6. Social Proof Pricing — Bằng chứng xã hội

**Cơ chế:** "Người khác chọn gói này" → giảm uncertainty → dễ quyết định hơn.

**Áp dụng:**
- Badge: "Phổ biến nhất" / "Được chọn nhiều nhất" trên gói target
- Counter: "[X] người học tiếng Nhật đang dùng Premium"
- Testimonial: Gắn user review ngay cạnh pricing

**Đặt badge đúng chỗ:** Badge "Phổ biến nhất" phải trên gói muốn upsell, không phải gói rẻ nhất.

---

## 7. Urgency & Scarcity — Tạo khan hiếm

**Cơ chế:** Deadline thực sự (không fake) tạo urgency → trigger action.

**Áp dụng trong sale promotion:**
- Countdown timer: "Kết thúc sau HH:MM:SS" (chỉ dùng khi sale THỰC SỰ kết thúc)
- Limited offer: "Chỉ áp dụng hôm nay" / "Trong 48 giờ"
- Stock/slot: Ít dùng cho digital, nhưng "Chỉ còn [X] mã ưu đãi" nếu dùng voucher

**Cảnh báo:** Fake urgency (countdown reset khi hết) làm hại trust dài hạn. Chỉ dùng urgency THẬT.

---

## 8. Introductory Offer — Offer mở đầu

**Cơ chế:** Giá thấp tháng đầu → lower barrier to try → user lock vào subscription habit.

**Structure:**
```
Tháng 1: [giá ưu đãi] → sau đó tự động [giá thường]/tháng
```

**Rủi ro:** User cancel sau tháng 1 nếu:
1. Không thấy đủ value trong tháng đầu
2. Bị surprise bởi price jump

**Mitigation:**
- Reminder trước khi charge giá thường (3 ngày trước)
- Onboarding tốt để user thấy value trong tháng đầu
- Làm mức giá jump không quá lớn (tối đa 2x)

---

## 9. Market Elasticity — Co giãn giá theo thị trường

**Nguyên tắc:** Giá optimal = giá cao nhất mà user target sẵn sàng trả.

| Market | Đặc điểm | Pricing approach |
|--------|---------|-----------------|
| **JP** | GDP cao, quality-focused, ít price-sensitive | Giá cao hơn, emphasize quality và exclusivity |
| **TW** | Middle market, value-conscious | Balance giữa giá và perceived value |
| **VN** | Price-sensitive, volume-oriented | Giá thấp hơn, emphasize value-for-money |
| **ID** | Very price-sensitive, mobile-first | Giá thấp nhất, có thể weekly billing |

**Không nên:** Để user VN thấy giá JP và ngược lại → perception issue.

---

## Checklist trước khi finalize pricing/offer

```
[ ] Anchoring đúng chưa? (gói đắt nhất show trước)
[ ] Charm pricing áp dụng chưa? (số kết thúc 9)
[ ] Price-per-day framing có trong copy không?
[ ] Loss aversion framing trong CTA không?
[ ] Social proof đặt đúng chỗ chưa?
[ ] Urgency có real deadline không? (không fake)
[ ] Market-specific pricing đúng không?
[ ] Trial length phù hợp time-to-value không?
```
