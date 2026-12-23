# UA Leader — Mode 4: Hypothesis Engine

> Reference cho UA Leader khi chạy Mode 4 — đặt, track, test cross-channel hypotheses.
> Mode này chủ yếu tracking/design, chạy sequential trong main loop (xem note parallel cuối file).

---

**Mục đích:** Đặt, track, và test cross-channel hypotheses — những giả thuyết mà không
skill nào tự mình test được vì cần data từ cả 2 phía.

> **Tiền điều kiện:** Bước 0 + Bước 0.5 đã hoàn thành ở SKILL.md.

## Loại hypothesis UA Leader xử lý

| Type | Ví dụ |
|------|-------|
| **Halo** | "Tăng Meta spend ở JP sẽ lift branded search volume trên store" |
| **Cannibalization** | "Scale ASA brand keywords ở VN đang cannibalize organic installs" |
| **Creative-to-Listing** | "Winning paid creative hook sẽ cải thiện store CTR nếu phản ánh trong screenshots" |
| **Quality** | "Paid users từ TikTok có D7 retention thấp hơn organic users" |
| **CPP** | "Tạo CPP matching top ASA keyword sẽ cải thiện paid CVR" |
| **Synergy** | "ASO thay đổi icon → CTR organic tăng → hook tương tự sẽ tăng CTR ads" |

## Format hypothesis

```
[UA HYPOTHESIS — Type: Halo/Cannibalization/Creative-Listing/Quality/CPP/Synergy]
[Confidence: Cao/Trung bình/Thấp]
Market: [market cụ thể]
Channels involved: [Paid channel] ↔ [Organic/Store metric]
Observation: [signals đã thấy, với số liệu và period]
Negative cases checked: [kỳ có cùng điều kiện nhưng effect không xảy ra — hit rate X/N]
Logic: [causal mechanism đề xuất]
Test design:
  - Action: [thay đổi gì]
  - Control: [giữ nguyên gì]
  - Metric: [đo gì]
  - Duration: [chạy bao lâu]
  - Success criteria: [ngưỡng cụ thể]
Handoff: [sub-skill nào thực thi test]
Status: PROPOSED → APPROVED → RUNNING → CONCLUDED (CONFIRMED/REJECTED)
```

## Confidence calibration

Dùng hệ thống giống leader-mkt:

| Mức | Tiêu chí |
|-----|---------|
| **Cao** | Hit rate ≥ 75% trên ≥4 kỳ độc lập + không có confounding event rõ |
| **Trung bình** | Hit rate ≥ 60% trên ≥3 kỳ, hoặc high hit rate nhưng chỉ 2 kỳ, hoặc 1 kỳ magnitude >20% |
| **Thấp** | Hit rate < 60%, hoặc ≤2 kỳ + magnitude nhỏ, hoặc confounding events cùng kỳ |

**Anti-confirmation-bias rule:** Khi đếm kỳ pattern xuất hiện, **bắt buộc** kiểm tra
các kỳ có cùng điều kiện nhưng pattern KHÔNG xuất hiện. Ghi hit rate X/N — không chỉ X.

## Hypothesis lifecycle

1. **PROPOSED** — UA Leader đặt hypothesis dựa trên data
2. **APPROVED** — Sếp duyệt (hoặc UA Leader tự duyệt nếu test cost thấp)
3. **RUNNING** — Sub-skill đang thực thi test
4. **CONCLUDED**:
   - CONFIRMED → ghi vào KB `insights/`, update cross-channel framework
   - REJECTED → ghi vào KB `insights/` (pattern không hold), cập nhật confidence

## Note về parallel (honest)

Mode 4 chủ yếu là **tracking + design**, không phải compute nặng → lợi ích parallel thấp.
Giữ sequential trong main loop.

**Ngoại lệ (optional, để ngỏ):** khi cần test/đánh giá **≥3 hypothesis độc lập cùng lúc**
(vd evaluate 3 halo hypotheses cho 3 market khác nhau), có thể dispatch parallel — mỗi
hypothesis 1 agent. Chưa build workflow riêng cho case này; nếu phát sinh → cân nhắc tạo
`ua-hypothesis-fanout.js` theo pattern `ua-attribution-fanout.js`.
