# Banner Daily — Chọn tính năng push theo 8 vị trí (App + Web)

> **Report Date:** 30/06/2026
> **Period (data):** 2026-01 → 2026-04 (snapshot scatter 202605)
> **Nguồn dữ liệu:** `Reports/Visual/global_visual_all-features_202605_scatter_2026-01_04.html` (feature × reach × frequency × CR × purchases) · `knowledge-base/product/banner-system.md` · campaigns daily đang chạy `scripts/banner/data/campaigns/`
> **Phân tích bởi:** Claude (Product MKT support)
> **Yêu cầu bởi:** Product Marketing - TrangTTQ

---

## 1. TL;DR — Đề xuất nhanh theo vị trí

Nguyên tắc nền: **banner daily = công cụ tăng REACH** → số đơn tăng thêm ≈ **Δreach × CR**. Vì vậy:
- **Vị trí DISCOVERY** (Home, tra cứu, trang chủ): push tính năng **Neglected có CR cao + reach còn thấp** (đúng hướng chị chọn).
- **Vị trí CONVERSION** (màn nâng cấp, popup): push tính năng **CR cao / số đơn đã chứng minh** — kể cả ngoài nhóm Neglected (user ở đó đã có ý định mua, không cần "khám phá").

| Platform | Vị trí | Mục tiêu vị trí | Feature đề xuất | Cơ sở |
|----------|--------|-----------------|-----------------|-------|
| App | Top 1 — Home dưới tiện ích | Discovery (reach rộng nhất) | **Chế độ dịch AI** (A) | CR 1.95%, reach mới 27k → còn headroom lớn; +10k reach ≈ +195 đơn; AI = điểm khác biệt thương hiệu |
| App | Top 2 — Màn tra cứu | Discovery + contextual | **Trò chuyện tự do AI** (A) | Đang tra từ → mời "hỏi sâu với AI"; CR 0.97%, đúng ngữ cảnh tra cứu |
| App | Top 3 — Logo dưới Home | Habit / nhắc nhẹ | **Widget** (F) | CR 1.80% bất ngờ cao, reach chỉ 6k; cài widget = touchpoint hằng ngày |
| App | Popup — vào app | Conversion (1 banner) | **Đổi giọng đọc** (P) | CR 2.31% — cao nhất Neglected; popup attention cao → upsell premium tập trung |
| Web | Top 1 — Trang chủ + search | Discovery | **Chế độ dịch AI** (A) | Web cũng dịch nhiều; CR 1.95% + headroom. Alt theo ngữ cảnh web: **Luyện đọc báo** |
| Web | Top 2 — Cộng đồng web | Engagement cộng đồng | **Hội thoại chủ đề AI** (A) | Hợp vibe cộng đồng/luyện nói; CR 0.55%, reach 42k còn room |
| Web | Top 4 — Màn nâng cấp | **Conversion** | **Cộng đồng + JLPT đề thi + Đổi giọng đọc** | Đây là surface bán hàng → lấy CR/đơn đã chứng minh: Cộng đồng CR 1.47% (2.071 đơn), JLPT 0.88% (1.558 đơn), Đổi giọng đọc CR 2.31% |
| Web | Popup — vào web | Conversion (1 banner) | **Chế độ dịch AI** (A) | Hook đơn lẻ mạnh; CR 1.95% + reach còn thấp |

> 2 vị trí **màn nâng cấp + popup** em cố ý không giới hạn trong Neglected — chi tiết lý do ở mục 3.

---

## 2. Cách đọc 4 cột số (đã verify từ mã nguồn biểu đồ)

Đọc thẳng từ tooltip của scatter (`d.users · d.avg · d.cr · d.purchases`), nên đây là định nghĩa chắc chắn, không suy đoán:

| Cột | Tên | Ý nghĩa |
|-----|-----|---------|
| 1 | **reach** (RU) | Số user tiếp cận/dùng tính năng trong kỳ |
| 2 | **frequency** (events/RU) | Số lần dùng trung bình / user — đo độ "dính" (habit) |
| 3 | **CR** (%) | Tỷ lệ user của tính năng → **mua gói** (conversion rate) |
| 4 | **purchases** (p) | **Số đơn thực** đến từ tính năng = **reach × CR** |

Ngưỡng chia quadrant (từ file): trục X (reach) = **100k RU**, trục Y (frequency) = **10 events/RU**.

**Hệ quả quan trọng:** CR là "hiệu suất ra đơn trên mỗi user". Banner daily kéo thêm reach → mỗi 1.000 user kéo vào tính năng sinh thêm `1.000 × CR` đơn. Đó là lý do **CR là tiêu chí số 1** khi chọn feature cho discovery banner, không phải số đơn tuyệt đối (số đơn cao thường vì reach đã lớn = ít room để banner đẩy thêm).

---

## 3. Phản hồi 4 lập luận của chị (đồng ý phần lớn, tinh chỉnh 1 điểm)

| Lập luận của chị | Đánh giá | Ghi chú |
|------------------|----------|---------|
| (1) High reach × High freq (free, đã có habit) → **không cần đẩy** | ✅ Đồng ý | Đây là feature "chứng minh giá trị" của app — banner đẩy thêm gần như không sinh reach mới. Để dành banner. |
| (2) Low reach × High freq = **hợp lý nhất**, nhưng chỉ 4 feature, 2 đã có banner, còn lại là tiện ích màn hình | ✅ Đồng ý, có lưu ý | Nhóm này dính nhất (freq cao) nên ROI cao — nếu feature un-bannered còn lại **không phải** widget thì vẫn ưu tiên hơn Neglected. Daily hiện đã chạy Cộng đồng/JLPT, Tra viết tay, Challenge UGC. |
| (3) High reach × Low freq → **không hợp lý** vì cần tạo engagement | ⚠️ Đồng ý có điều kiện | Đúng cho **discovery** (banner không sửa được frequency). **Nhưng** ở **vị trí conversion** (màn nâng cấp/popup), nhóm này có **Cộng đồng (2.071 đơn)** và **JLPT đề thi (1.558 đơn)** — 2 feature ra đơn nhiều nhất app. Ở surface bán hàng, mục tiêu là *chuyển đổi ý định*, không phải tạo habit → 2 feature này lại là lựa chọn mạnh. |
| (4) Khai phá Neglected + đề xuất có cơ sở | ✅ Đây là phần chính bên dưới | |

**Điểm tinh chỉnh duy nhất:** "feature nào để push" phụ thuộc **mục tiêu của từng vị trí**, không phải 1 nhóm cho tất cả. Discovery → Neglected CR-cao (hướng của chị). Conversion → CR/đơn đã chứng minh (kể cả ngoài Neglected).

---

## 4. Shortlist nhóm Neglected — xếp theo CR (cơ sở chọn)

Lọc nhóm Low reach × Low freq, xếp theo CR giảm dần. Cột "Đơn thêm / +10k reach" = `10.000 × CR` = giá trị banner tạo ra nếu kéo thêm 10k user:

| # | Feature | Tag | reach | freq | CR | Đơn thêm / +10k reach | Vì sao chọn / bỏ |
|---|---------|-----|-------|------|-----|----------------------|------------------|
| 1 | **Đổi giọng đọc** | P | 5k | 1.4 | **2.31%** | +231 | CR cao nhất; reach 5k = headroom rất lớn. Hạn chế: feature ngách → trần tuyệt đối nhỏ. → Popup/upsell. |
| 2 | **Chế độ dịch AI** | A | 27k | 1.7 | **1.95%** | +195 | ⭐ Ứng viên hero: CR cao + reach 27k còn room + AI marquee. |
| 3 | **Widget** | F | 6k | 1.6 | 1.80% | +180 | Free nhưng CR cao; cài widget = habit anchor. → Top 3 logo. |
| 4 | **Đặt mục tiêu** | F | 31k | 1.4 | 1.00% | +100 | Free, kéo retention/streak. Dự bị engagement. |
| 5 | Trò chuyện tự do AI | A | 80k | 2.0 | 0.97% | +97 | CR khá nhưng reach đã 80k → ít headroom. Dùng cross-sell theo ngữ cảnh (màn tra cứu). |
| 6 | Ôn lịch sử Flashcard | P | 24k | 1.6 | 0.88% | +88 | Premium, CR trung bình. |
| 7 | Practice Quiz | P | 20k | 3.0 | 0.77% | +77 | freq 3.0 — dính nhất nhóm; tiềm năng thành habit nếu kéo reach. |
| 8 | Flashcard FREE | F | 39k | 6.8 | 0.74% | +74 | freq 6.8 ≈ ngưỡng habit → kéo reach dễ chuyển thành Niche Power. |
| — | Luyện đọc báo | P | 100k | 3.3 | 0.46% | +46 | reach đã sát ngưỡng + CR thấp → ưu tiên thấp (trừ ngữ cảnh web-reading). |
| — | Luyện viết Kanji | P | 90k | 2.3 | 0.45% | +45 | Như trên. |

**Kết luận chọn:** Top discovery = **Chế độ dịch AI** (cân bằng nhất). Hỗ trợ = **Đổi giọng đọc** (hiệu suất cao, dùng cho popup/upsell), **Widget** + **Đặt mục tiêu** (free, build habit/retention).

---

## 5. Mapping chi tiết 8 vị trí

### App
- **Top 1 (Home, dưới tiện ích) → Chế độ dịch AI.** Reach rộng nhất × CR 1.95% = đòn bẩy đơn lớn nhất. AI cũng củng cố định vị thương hiệu ở vị trí dễ thấy nhất.
- **Top 2 (màn tra cứu) → Trò chuyện tự do AI.** Ngữ cảnh: user đang tra từ → "hỏi AI sâu hơn". Cross-sell đúng intent; reach đã lớn nên mục tiêu là engagement/đơn theo ngữ cảnh.
- **Top 3 (logo, dưới Home) → Widget.** Format logo nhỏ → 1 thông điệp đơn giản. "Cài Widget Mazii" tạo touchpoint hằng ngày; CR 1.80%, reach 6k = nhiều room.
- **Popup (vào app, 400×468) → Đổi giọng đọc.** Popup chỉ nên 1 banner (theo banner-system). Dùng cho upsell premium CR cao nhất (2.31%).

### Web
- **Top 1 (trang chủ + search) → Chế độ dịch AI** (alt theo ngữ cảnh web-reading: **Luyện đọc báo**). Web nhiều thao tác dịch/đọc → khớp intent.
- **Top 2 (cộng đồng web) → Hội thoại chủ đề AI.** Hợp vibe cộng đồng/luyện nói; reach 42k còn room.
- **Top 4 (màn nâng cấp) → Cộng đồng + JLPT đề thi + Đổi giọng đọc** (conversion surface). Lấy feature ra đơn/CR đã chứng minh để "chốt" user đang cân nhắc mua. Đây là ngoại lệ có chủ đích so với hướng "chỉ Neglected".
- **Popup (vào web, 400×468) → Chế độ dịch AI.** Hook đơn lẻ mạnh, CR cao + headroom.

---

## 6. Đo lường & rotation (để xác minh giả thuyết)

- **CR là giả thuyết "hiện tại"**, không đảm bảo giữ nguyên khi reach tăng (user mới có thể CR thấp hơn user tự tìm đến). → Chạy **2–3 tuần/feature**, đo `CR sau khi banner` vs `CR baseline`. Nếu CR giảm >30% khi scale → reach mới không chất lượng, đổi feature.
- **Rotation:** mỗi vị trí 1 feature/đợt, không nhồi; popup giữ đúng 1 banner.
- **Metric chốt:** số đơn tăng thêm thực tế ≈ Δreach × CR_thực. So với "Đơn thêm / +10k reach" ở mục 4 để biết feature nào đáng giữ.

---

## 7. Bước tiếp theo

1. **Phản biện the-evil** trước khi chốt/trình (em chạy được ngay nếu chị đồng ý).
2. Sau khi chốt feature → **per-iam-specialist** dựng CSV Adsinhouse + asset cho từng vị trí (em điều phối).
3. Cần xác nhận từ chị: vị trí **màn nâng cấp** có muốn dùng feature ngoài Neglected (Cộng đồng/JLPT) như đề xuất không, hay giữ thuần Neglected.
