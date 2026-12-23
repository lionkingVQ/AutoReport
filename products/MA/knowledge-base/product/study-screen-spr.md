# Product — Màn Học tập mới (Study Screen + SPR)

> **Cập nhật:** 21/04/2026 | **Nguồn:** Campaign Holder - AnhBTN (bổ sung context cho campaign "Người trong cộng đồng" JLPT T7/2026)
> Tính năng học tập được redesign: giao diện mới + hệ thống Spaced Repetition (SPR/SRS). Đọc khi cần context product cho campaign T5/2026, ASO creative, social content, hoặc brief booking/copy liên quan đến "học".
> **Valid until:** Cần update sau khi Dev chốt spec chi tiết + release date

---

## Tổng quan

Tính năng **học tập** (Study Screen) được nâng cấp trong Q2/2026 với 2 thay đổi lớn:

1. **Giao diện mới** — redesign toàn bộ màn Học tập
2. **SPR (Spaced Repetition)** — hệ thống ôn từ vựng/Kanji theo chu kỳ quên

### Định vị trong sản phẩm
- Một trong những màn chính của app (bên cạnh Tra từ, Dịch, Đọc báo, Cộng đồng)
- Metric tracking: `StudyScr_Show` (đang là KPI chính của campaign T5/2026: target 120.806 lượt/tháng, +15% vs baseline)

---

## Tại sao có update này

Bám sát insight từ research JLPT (người còn 2 tháng trước kỳ thi):

| Rào cản | Tính năng giải quyết |
|---------|----------------------|
| Quên nhanh hơn học (pain point #1 — "vocabulary retention") | **SPR** — nhắc ôn đúng lúc theo chu kỳ quên |
| Không biết ưu tiên gì | Giao diện mới đẩy study plan / lộ trình lên rõ |
| Cần mock test, grammar, listening riêng cho JLPT | (cần confirm) Màn mới có tập trung JLPT-specific không? |

---

## Timing ra mắt

- **Phase Booming của campaign (09 – 22/05/2026)** — Key Hook đầu tiên
- **Release date chính xác:** TBD (phụ thuộc Dev team). Cần chốt trước 05/05 để chuẩn bị KV, ads creative, ASO SS, in-app banner.
- **Cập nhật gián tiếp (11/07/2026):** Theo [`event-tracking.md`](./event-tracking.md) (cập nhật 26/06/2026, đối chiếu GA4 BigQuery cửa sổ 27/05–25/06/2026), event `StudyScr_ItemDiscovery_Clicked` đã có data thật trong cửa sổ này (event-tracking.md mục 6 ghi event này thiếu bản ghi ở Android, tức có volume ở iOS). Đây là bằng chứng gián tiếp cho thấy màn Học tập mới nhiều khả năng **đã ra mắt trước hoặc trong giai đoạn 27/05–25/06/2026** — không còn ở trạng thái "TBD" như ghi trước đó. Đây là suy luận từ việc event có data thật, **chưa có xác nhận trực tiếp từ Dev/Product về ngày release chính xác**, và chưa rõ đây là bản đầy đủ (giao diện mới + SPR) hay chỉ một phần tính năng đã launch. Cần Product xác nhận cả 2 điểm này.

---

## Vai trò trong campaign "Người trong cộng đồng"

- **Owned Media / Store:** Event ra mắt màn Học tập mới
- **ASO:** Screenshot đẩy thông điệp JLPT (teasing) → SS ra mắt màn Học tập mới (booming)
- **Paid Ads:** Creative màn Học tập mới (teasing launch)
- **In-app:**
  - Noti plan phase Booming: "Màn Học tập mới"
  - Banner: Sale + Màn Học tập mới
- **Thiết kế:** KV ra mắt StudyScr (deadline 22-24/04, PIC: Cường + Đức + A Trung)
- **Social:** Content tăng nhận diện, kéo active users

---

## Thông tin cần bổ sung (gaps)

Các thông tin sau **chưa có** trong context hiện tại, cần Product Owner hoặc Dev bổ sung trước khi brief chi tiết:

- [ ] Release date chính xác
- [ ] Screenshot / mockup giao diện mới
- [ ] Chi tiết thuật toán SPR (Leitner? SM-2? interval cụ thể?)
- [ ] SPR áp dụng cho nội dung nào (từ vựng? Kanji? grammar? tất cả?)
- [ ] Có free tier vs premium tier không?
- [ ] Có tracking streak/gamification không?
- [ ] Có đồng bộ giữa iOS/Android/Web không?
- [ ] JLPT-specific features (mock test, N-level plan) có tích hợp trong màn mới không?

---

## Liên kết
- Campaign master plan: [`strategy/campaign-nguoi-trong-cong-dong-jlpt-t7-2026.md`](../strategy/campaign-nguoi-trong-cong-dong-jlpt-t7-2026.md)
- Product tổng quan: [`global.md`](./global.md)
- Event tracking (StudyScr_Show, CommScr_Show): [`event-tracking.md`](./event-tracking.md)
