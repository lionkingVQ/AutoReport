---
date: 2026-10-01
product: Migii HSK
topic: Chia điểm phần Viết HSK 3.0 (Đấu trường + chấm Viết AI)
decided_by: Thắng ND (PO)
status: chốt
related: "[[2026-09-dau-truong-hsk-3.0-PRD-draft]] (DOC-0842 — TBD-03, TBD-29)"
---

# Chia 100 điểm phần Viết HSK 3.0 theo từng câu

## Bối cảnh

- Đề chính thức HSK không công bố điểm từng câu Viết, chỉ có điểm phần (thang 100). HSK 3.0 còn chưa có văn bản thang điểm chính thức (TBD-03, tạm dùng HSK 3–6 tổng 300 = 3 phần × 100).
- App cộng thẳng điểm từng câu Viết (`scoreDetail` do AI chấm) vào điểm phần Viết, và điểm tối đa từng câu lấy từ trường `scores` trong dữ liệu đề (TBD-29: quy đổi điểm theo app hiện tại). Nếu không chốt điểm từng câu, tổng phần Viết sẽ không ra 100.

## Quyết định

Phần Viết mỗi cấp = **100 điểm**, chia như sau:

| Cấp | Part 1 | Part 2 | Tổng |
|---|---|---|---|
| HSK3 | 5 câu điền chữ theo pinyin (`V3_330001`, chấm tự động) × 8 = 40 | 5 câu đặt câu theo tranh (`V3_330002`) × 12 = 60 | 100 |
| HSK4 | 5 câu đặt câu theo tranh (`V3_430001`) × 10 = 50 | 1 bài ≥80 chữ (`V3_430002`) = 50 | 100 |
| HSK5 | 1 bài 4 tranh ≥100 chữ (`V3_530001`) = 40 | 1 bài theo chủ đề ≥200 chữ (`V3_530002`) = 60 | 100 |
| HSK6 | 1 văn bản ứng dụng ≥150 chữ (`V3_630001`) = 40 | 1 bài ≥300 chữ (`V3_630002`) = 60 | 100 |

Lý do chia: theo độ khó và thời gian làm của từng phần trong blueprint 3.0 (CTI 12/2025); dạng viết bài dài hơn được trọng số cao hơn.

## Áp dụng

- **Content:** khi import đề Học Bá HSK cho kỳ Đấu trường 12/10/2026, nhập đúng các giá trị trên vào trường `scores` của từng câu Viết.
- **Backend (`migii_hsk_api_v2`, branch `feature/hsk-v3-ai-writing-scoring`):** giá trị mặc định `defaultMaxScore` trong `src/modules/v1/scoring/v3/scoring-v3.config.ts` đã đổi theo bảng trên — dùng khi đề import thiếu `scores`.
- **PRD DOC-0842:** cần cập nhật TBD-03 / TBD-29 ghi nhận cách chia này.
- Khi CTI công bố thang điểm HSK 3.0 chính thức → xem lại quyết định này.
