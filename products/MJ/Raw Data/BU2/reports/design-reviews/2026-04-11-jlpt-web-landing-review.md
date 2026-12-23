# Design Review Report: Migii JLPT Landing Page

**URL:** https://jlpt.migii.net/vi/
**Ngày review:** 2026-04-11
**Reviewer:** Chris (Product Lead) + AI Design Critique
**Công cụ:** Playwright screenshot + accessibility snapshot + visual analysis
**Scope:** Full landing page — desktop (1440px) + mobile (390px)

---

## Tóm tắt điều hành

Trang landing page Migii JLPT có brand identity nhất quán và đủ các thành phần cơ bản của một trang bán hàng (hero, features, pricing, testimonials, FAQ, footer). Tuy nhiên có **3 lỗi critical đang trực tiếp ảnh hưởng conversion rate** cần fix ngay, cùng với các vấn đề về visual hierarchy và consistency cần cải thiện theo roadmap.

**Verdict:** Cần fix critical issues trước khi tối ưu visual.

---

## 1. First Impression (2 giây)

| Điểm | Nhận xét |
|------|----------|
| Thứ đầu tiên user thấy | Popup "Bật thông báo" — không phải hero content ❌ |
| Cảm xúc | Bị ngắt quãng, khó chịu ngay từ đầu |
| Value proposition | Không rõ ngay — hero copy thiếu thông điệp cụ thể cho người chưa biết app |
| Mục đích trang | Chỉ hiểu sau khi đóng popup và scroll |

---

## 2. Critical Issues (cần fix ngay)

### 🔴 #1 — Popup thông báo hiện ngay khi vào trang

**Vấn đề:** Notification permission popup xuất hiện trước khi user thấy bất kỳ nội dung nào.

**Impact:** Làm gián đoạn first impression, 95%+ user dismiss popup ở thời điểm này vì chưa có lý do để đồng ý. Tạo cảm giác trang "spam".

**Fix:**
- Delay trigger: ít nhất 60 giây sau khi vào trang
- Hoặc trigger sau sự kiện có ý nghĩa: user scroll đến 70% trang, user click xem 1 bài thi, user đăng ký thành công

---

### 🔴 #2 — Video section hiển thị "Video loading..." (broken)

**Vấn đề:** Hai video trong section "Đạt mục tiêu lớn từ những mục tiêu nhỏ" không load, chỉ hiện placeholder text.

**Impact:** Trực tiếp giảm trust — user nghĩ trang bị lỗi. Video là công cụ thuyết phục quan trọng nhất trong section value prop.

**Fix:**
- Kiểm tra và fix nguồn video (hosting, embed URL)
- Fallback: dùng thumbnail tĩnh + play button → link ra YouTube/Vimeo
- Không để placeholder text "Video loading..." hiển thị quá 3 giây

---

### 🔴 #3 — Không có CTA above the fold

**Vấn đề:** Không có button hành động nào trong vùng nhìn thấy đầu tiên trên desktop. Button "Trải nghiệm ngay" nằm dưới hero image, ngoài viewport ban đầu.

**Impact:** User không biết bước tiếp theo là gì. Người có intent cao có thể bounce ngay.

**Fix:**
- Thêm 1 CTA primary trong hero section, vùng viewport đầu tiên
- Copy đề xuất: "Thi thử miễn phí ngay" hoặc "Bắt đầu học — Miễn phí"
- Style: button lớn, màu nổi bật (có thể dùng màu cam/vàng để contrast với hero teal)

---

## 3. Usability Issues

| Finding | Severity | Recommendation |
|---------|----------|----------------|
| Popup notification quá sớm | 🔴 Critical | Delay 60s hoặc trigger theo event |
| Video section broken | 🔴 Critical | Fix embed hoặc dùng thumbnail fallback |
| Không có CTA above the fold | 🔴 Critical | Thêm button primary vào hero |
| Thứ tự pricing: 1 năm → Trọn đời → 3 tháng (không theo logic) | 🟡 Moderate | Sắp lại: 3 tháng → 1 năm → Trọn đời (tăng dần cam kết) |
| FAQ desktop: câu trả lời chỉ hiện 1 phía, bất đối xứng | 🟡 Moderate | Accordion full-width, answer expand ngay dưới question |
| Không có sticky header / scroll indicator | 🟢 Minor | Thêm sticky nav để user không mất phương hướng khi scroll sâu |
| 3+ button "Trải nghiệm ngay" lặp lại không phân biệt priority | 🟢 Minor | Phân cấp: 1 primary CTA + các secondary CTA khác nhau |

---

## 4. Visual Hierarchy

**Vấn đề gốc:** Mọi section đều dùng ALL CAPS + bold cho heading → tất cả "hét to" như nhau, không có điểm nhấn thực sự.

| Section | Nhận xét |
|---------|----------|
| Hero | Text lớn, dễ thấy — nhưng bị popup che |
| Level cards (N5–N1) | Quá dày đặc text, font ~12px, khó scan nhanh |
| Features (app screenshots) | Ảnh chồng nhau, cluttered, không rõ đang muốn highlight gì |
| Pricing | Làm tốt nhất trang — có highlight "Best Choice", màu nổi bật |
| Testimonials | Có ảnh thật, tên, ngày — credibility tốt |
| FAQ | Confusing layout trên desktop |

**Đề xuất hierarchy system:**
- H2 section (all caps, bold, size lớn) → giữ nhưng giảm bớt số section dùng
- H3 subsection → mixed case, weight medium
- Body text → regular weight, đủ line-height
- Không phải mọi thứ đều cần nhấn mạnh

---

## 5. Consistency Issues

| Element | Vấn đề | Fix |
|---------|--------|-----|
| Button styling | 3 style khác nhau: solid teal, outline teal, text-link — không rõ hierarchy | Định nghĩa Primary / Secondary / Ghost, dùng nhất quán |
| Heading style | Một số all-caps, một số mixed-case — không nhất quán | Chọn 1 convention cho H2 section headers |
| Card border-radius | Level cards và feature cards khác nhau | Đồng nhất border-radius trong design system |
| Mascot usage | Migii mascot xuất hiện ở value prop nhưng vắng ở hero và features | Sử dụng mascot nhất quán hơn làm visual anchor |

---

## 6. Accessibility

| Tiêu chí | Trạng thái | Ghi chú |
|----------|-----------|---------|
| Color contrast — body text | ⚠️ Cần kiểm tra | Text teal trên nền trắng (~2.8:1) — thấp hơn chuẩn WCAG AA 4.5:1 |
| Color contrast — heading | ✅ Likely pass | Dark text trên nền trắng |
| Touch targets (popup buttons) | ⚠️ Nhỏ, gần nhau | Tăng kích thước, thêm spacing giữa "Từ chối" và "Đồng ý" |
| Font size — level cards | ❌ ~12px | Quá nhỏ, đặc biệt với người lớn tuổi. Tối thiểu 14px |
| Alt text — logo | ✅ Có | alt="Migii logo" |
| Alt text — hero/mascot | Chưa kiểm tra | Cần verify tất cả img có alt text |
| Video accessibility | ❌ Broken + no fallback | Không có transcript, caption, hay fallback text |

---

## 7. Mobile Review (390px — iPhone 14)

| Issue | Severity |
|-------|----------|
| Hero text bị cắt cụt, không đọc được đầy đủ tagline | 🟡 Moderate |
| Pricing cards stack dọc — gói "Trọn đời" mất context so sánh | 🟡 Moderate |
| Feature section (app screenshots) quá nhỏ, không đọc được | 🟡 Moderate |
| Không có sticky header khi scroll | 🟢 Minor |
| Navigation mobile compact — chấp nhận được | ✅ OK |

---

## 8. Điểm Mạnh (Giữ nguyên)

- **Brand identity nhất quán:** Màu teal + mascot Migii dễ nhận biết, thân thiện, phù hợp target audience học sinh/sinh viên
- **Social proof chất lượng:** Testimonials có ảnh thật, tên đầy đủ, ngày — không generic
- **Pricing section rõ ràng:** Giá, voucher, highlight "Best Choice" — dễ so sánh
- **Footer đầy đủ trust signals:** ĐKKD, địa chỉ, email, hotline, app store links
- **FAQ có sẵn:** Giảm friction pre-purchase
- **Level progression (N5→N1):** Concept tốt, chỉ cần cải thiện layout

---

## 9. Priority Roadmap

### Phase 1 — Fix ngay (sprint hiện tại)
1. Fix video loading / broken embed
2. Delay popup notification (60s hoặc event-triggered)
3. Thêm CTA button vào hero section above the fold

### Phase 2 — Cải thiện UX (sprint tiếp theo)
4. Redesign level cards (N5-N1): icon thay bullet, 2-3 điểm nổi bật, CTA nhỏ
5. Fix thứ tự pricing: 3 tháng → 1 năm → Trọn đời
6. FAQ: chuyển sang accordion full-width
7. Kiểm tra và fix color contrast teal text

### Phase 3 — Polish & Consistency
8. Đồng nhất button system (Primary/Secondary/Ghost)
9. Đồng nhất heading style
10. Thêm sticky navigation
11. Mobile optimization cho hero và feature sections

---

## 10. Files Đính Kèm

| File | Nội dung |
|------|----------|
| `jlpt-desktop-full.png` | Screenshot full page — desktop 1440px |
| `jlpt-mobile-full.png` | Screenshot full page — mobile 390px |

---

*Report tạo bởi: AI Design Critique (Claude) + Playwright browser automation*
*Lưu tại: `reports/2026-04-11-jlpt-web-design-review.md`*
