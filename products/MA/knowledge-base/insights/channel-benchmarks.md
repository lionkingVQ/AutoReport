# Insights — Benchmark kênh truyền thông theo thị trường (organic social + KOL)

> **Cập nhật:** 20/08/2026 | **Nguồn:** chép lại từ tài liệu skill `campaign-holder` (`references/channel-playbook.md` §4.2 và `channel-selection-framework.md` Bước 6, bản trước 20/08/2026). **Không rõ nguồn gốc ban đầu của các con số** — chưa đối chiếu được với `Reports/` hay data trong repo.
> Mốc so dùng cho bước chọn kênh của campaign. Đọc khi cần mốc ER / dải reach / giờ đăng cho một cặp kênh × thị trường.
> **Toàn bộ số dưới đây ở mức ⚠️ Assumption.** Trước khi dùng làm mốc chấm hoặc target, bắt buộc cross-check `Reports/Social/` + `knowledge-base/insights/social-media-*.md`. Nâng Confidence chỉ theo 3 cổng ở `knowledge-base/frameworks/hypothesis-building.md` Phần IV.

---

## 1. Benchmark ngành theo thị trường × kênh

| Thị trường | Kênh | Chỉ số | Mốc | Type · Confidence |
|---|---|---|---|---|
| VN | Facebook Page (app học ngôn ngữ) | Engagement Rate | 5–8% | Observation · ⚠️ Assumption |
| VN | Facebook Page (app học ngôn ngữ) | Reach organic | dip khoảng -30% YoY trong 2025 | Observation · ⚠️ Assumption |
| JP | TikTok | Giờ peak đăng bài | 19–22h theo giờ Nhật (JST), buổi tối | Observation · ⚠️ Assumption |
| JP | TikTok | Mức saturation của vertical từ điển / học ngôn ngữ | Cao — nhiều kênh cùng dạng nội dung, content generic khó breakthrough | Observation · ⚠️ Assumption |

Cách dùng:
- Lấy mốc của đúng cặp kênh × thị trường đang xét. Chưa có mốc cho cặp đó → ghi "chưa có benchmark", KHÔNG lấy con số của thị trường khác thay thế.
- Giờ peak quy chiếu theo **múi giờ của thị trường đích**, không đổi sang giờ VN khi lên lịch đăng.
- Mức saturation cao của một vertical = tín hiệu phải khác biệt hoá format/angle, không phải tín hiệu loại kênh.

---

## 2. Dải hiệu suất historical của kênh owned/KOL (cấp phase campaign)

**Chưa có entry nào verify được.** Các số dải reach organic/phase và ER KOL xuất hiện trong ví dụ của skill `campaign-holder` thuộc **case giả định** (xem `channel-selection-cases.md` — "Context giả định"), nên **KHÔNG dùng làm mốc chấm hay target**.

Đây là đích ghi khi có số thật: sau mỗi campaign wrap-up, lấy reach organic/phase, ER, lead time thực tế từ `Reports/Campaigns/` + `Reports/Social/` + `Reports/Booking/` rồi thêm dòng vào đây kèm kỳ, thị trường, kênh, nguồn report và Type · Confidence.

---

## 3. Ngưỡng vận hành khi chọn kênh

Ghi lại từ kinh nghiệm vận hành trong tài liệu skill, **chưa re-verify bằng data**:

- **Lead time booking KOL: ≥3 tuần** kể từ lúc chốt danh sách tới ngày bài lên — đủ cho chốt rate + brief + sản xuất + duyệt. Đặt phase booking sát hơn 3 tuần → rủi ro trượt lịch hoặc phải hạ tiêu chuẩn chọn KOL. Type: Decision · ⚠️ Assumption.
- **Test nhỏ trước khi scale kênh chưa có tiền lệ: 5–10 content trong 1 tuần**, đọc kết quả rồi mới commit budget lớn. Type: Recommendation · ⚠️ Assumption.
- **Hedge khi book KOL micro: 5–7 KOL** thay vì dồn vào 1–2 KOL — phân tán rủi ro một KOL underperform. Type: Recommendation · ⚠️ Assumption.

---

## 4. Cập nhật file này

- Sau mỗi campaign wrap-up: thêm dòng có số thật vào mục 2, ghi rõ kỳ + nguồn report.
- Researcher scan competitor / industry data: cập nhật mục 1, ghi rõ nguồn + ngày.
- Nâng Confidence chỉ khi đủ data point + đã loại confounder — theo `knowledge-base/frameworks/hypothesis-building.md` Phần IV.
