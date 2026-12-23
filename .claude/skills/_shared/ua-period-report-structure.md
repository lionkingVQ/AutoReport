# Khung báo cáo UA theo kỳ — daily · weekly · monthly dùng CHUNG một cấu trúc

> **BÁO CÁO THÁNG ĐÃ KHOÁ RIÊNG (03/11/2026):** khuôn tháng là [`ua-monthly-report/FORMAT.md`](ua-monthly-report/FORMAT.md) (4 mục), KHÔNG theo cột monthly bên dưới. Cột monthly chỉ còn giá trị lịch sử.

> **Trạng thái: DRAFT.** HuongLNQ (02/11/2026): khung này sẽ được chính họ sửa; **sau khi họ sửa xong thì bản đã sửa là chuẩn** và lặp lại ở cả ba loại báo cáo. Khi họ sửa: cập nhật file này + `scripts/email_report/ua_daily.py` (thân email) + `prompt()` trong `scripts/meta_claude_daily_report.py` (báo cáo .md) trong CÙNG một lượt — để daily, weekly, monthly đổi theo cùng lúc. Không tự chốt, không thêm/bớt mục khi họ chưa nói.
> Đọc khi: sửa/dựng báo cáo UA định kỳ gửi email (3 network Meta · TikTok · AppLovin). Luật gửi email nói chung: `.claude/rules/email-report.md` (§5 là phần này).

## 1. Hai lớp của mỗi báo cáo

| Lớp | Ai đọc | Nội dung |
|---|---|---|
| **Thân email (dạng hình)** | Người nhận — không đọc bảng số | Dựng bằng `scripts/email_report/ua_daily.py` từ số đã kéo + file nhận định ngắn `insights.json` |
| **File `.md` đầy đủ** | Hồ sơ lưu + đính kèm email | Claude viết trong `Reports/UA/…`, qua `report_lint` |

## 2. Thân email — thứ tự CỐ ĐỊNH (mọi loại kỳ)

1. **Câu kết luận** (`headline`): 1–2 câu verdict của kỳ.
2. **3 thẻ KPI**: Tổng Spend · Tổng Install · CPI tổng (VNĐ), mỗi thẻ có Δ so với kỳ liền trước (xanh = tốt lên, đỏ = xấu đi; CPI thấp hơn là tốt).
3. **Mỗi network một dòng**: Meta · TikTok · AppLovin — Spend, Install, CPI + Δ + 1 câu nhận định.
4. **3 biểu đồ paid ads**: tỷ trọng Spend vs Install theo network · CPI từng network (kỳ này vs kỳ trước) · camp theo Spend (màu = CPI so mốc của chính camp).
5. **Hành vi người dùng sau cài (GA4)**: bảng kỳ này vs kỳ trước (US · iOS và Toàn app) + biểu đồ xu hướng.
6. **Vấn đề cần chú ý** (≤ 5 dòng, P1 trước) → 7. **Đề xuất — chờ duyệt** (≤ 5 dòng; priority, lý do, metric kỳ vọng) → 8. **Ghi chú** (nguồn, tỷ giá, caveat).

## 3. File `.md` — đúng 3 mục

Header lint (Sản phẩm · Ngày báo cáo · Yêu cầu bởi · Phân tích bởi · Period so sánh · Nguồn dữ liệu · Scope) → `## 1. Tổng quan` (bảng từng network + khối Tổng 3 network) → `## 2. Chi tiết` (2.1 so sánh với kỳ liền trước, có tiểu mục từng network + hành vi người dùng GA4 · 2.2 Vấn đề + yếu tố kéo CPI = CPM ÷ ipm · 2.3 Đề xuất tách Campaign / Creative asset) → `## 3. Tổng kết` → `Note`.

## 4. Khác nhau theo kỳ (chỉ phần dưới đây được khác)

| | Daily | Weekly | Monthly |
|---|---|---|---|
| Gửi | hằng ngày 09:30 | Thứ 2 09:30 | **chưa dựng** — theo cùng khung |
| Kỳ so sánh | hôm qua vs ngày liền trước | Thứ 2–Chủ nhật vs tuần liền trước | tháng dương lịch vs tháng liền trước |
| Hành vi in-app | bảng 2 ngày + biểu đồ 4 đường 7 ngày (D1/D3 theo ngày quan sát) | bảng 11 chỉ số + **biểu đồ 6 đường xu hướng 8 tuần** (D1, D3, event/user, phút/user, lượt tô xong/user, mua/thấy paywall) | cùng bảng; xu hướng theo tháng — GA4 BigQuery chỉ giữ 60 ngày nên cần CSV GA4 đã lưu từ các lần chạy trước |
| Khai báo | `daily_report.json` | `weekly_report.json` | (sẽ là `monthly_report.json`) |
| Chạy | `meta_claude_daily_report.py` | `… --kind weekly` | `… --kind monthly` (chưa có) |

## 5. Luật bất biến (mọi kỳ)

- Mọi số tiền **quy VNĐ**: AppLovin gốc USD đổi theo tỷ giá hiện nay (`scripts/fx_rate.py`), ghi tỷ giá + nguồn trong ghi chú. **Install của mọi network chỉ lấy SỐ TỔNG, không lấy/không cộng riêng số SKAN** (HuongLNQ yêu cầu 02/11/2026): TikTok = cột `conversion` của spine (đã gồm SKAdNetwork; `skan_install` chỉ là phần nhớ, KHÔNG cộng thêm); khi dựng từ API thô thì `conversion` + `skan_app_install` gộp MỘT lần thành số tổng.
- **Quyền đề xuất theo nhóm camp (HuongLNQ 03/11/2026):** AppLovin: creative và cách giảm CPI/CPM, tăng ngân sách khi số tốt, giảm chỉ khi ngân sách đang > $10/ngày (sàn nền tảng $10/ngày); Meta `_claude_` theo mục 4 như cũ; camp `_anhdm_` (Meta) chỉ tăng/giảm ngân sách và bật/tắt; còn lại thêm cải thiện creative. Chi tiết + sổ điều chỉnh ở `ua-paid-ads-specialist`.
- **Không tự thay đổi trên network quảng cáo** — chỉ đề xuất; chuẩn đề xuất ở `ua-paid-ads-specialist` (mục "Đề xuất tối ưu hằng ngày + quyền thay đổi trên network").
- Mỗi chỉ số so với CHÍNH NÓ ở kỳ liền trước; n nhỏ ghi "chưa đủ mẫu"; kỳ trước chưa có số → "chưa có kỳ so sánh", không bịa Δ%.
- Retention chỉ dùng cohort đã đủ ngày quan sát; điểm chưa đủ vẽ rỗng và ghi chú.
- Network/GA4 lỗi → email vẫn gửi, ghi chú nêu thiếu gì.
