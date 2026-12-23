# Hypothesis Methodology — Confidence calibration & format

> Reference cho Leader MKT khi đặt hypothesis ở Giai đoạn 1, 1.5, 3. Dùng chung cho mọi loại hypothesis (indirect, cross-dept, journey).

---

## Confidence calibration

Confidence tính cả **negative cases** (kỳ pattern KHÔNG xuất hiện dù điều kiện tương tự). Ghi rõ hit rate: pattern xuất hiện X/N kỳ (không chỉ ghi X kỳ).

| Mức | Tiêu chí tối thiểu |
|-----|-------------------|
| **Cao / ✅ Verified** | Hit rate ≥ 75% trên ≥4 kỳ độc lập + không có confounding event rõ ràng |
| **Trung bình / 🟡 Likely** | Hit rate ≥ 60% trên ≥3 kỳ, hoặc hit rate cao nhưng chỉ 2 kỳ, hoặc 1 kỳ với magnitude >20% |
| **Thấp / ⚠️ Assumption** | Hit rate < 60%, hoặc ≤2 kỳ với magnitude nhỏ, hoặc có confounding event cùng kỳ |

**Anti-confirmation bias:** Khi đếm kỳ pattern xuất hiện, BẮT BUỘC kiểm tra kỳ có cùng điều kiện nhưng pattern KHÔNG xuất hiện. Ví dụ: "Reach Fun cao → User tăng" 3 kỳ, nhưng 2 kỳ khác Reach Fun cao mà User không tăng → hit rate 3/5 = 60% → max Trung bình.

Hypothesis Confidence Thấp vẫn ghi vào `knowledge-base/insights/` để tracking cross-session.

---

## Data points → terminology

Khi overlay timeline cross-dept (UA metrics × Business metrics):

| Data points | Gọi là | Confidence max | Leader-MKT làm |
|-------------|--------|----------------|----------------|
| < 6 | **Observation** | ⚠️ Assumption | Ghi timing trùng. KHÔNG gọi "correlation". KHÔNG đề xuất action |
| 6-12 | **Pattern** | 🟡 Likely | Nhìn trend, route UA Leader deep-dive weekly tại anomaly period |
| > 12 (weekly) | **Correlation** | ✅ Verified (nếu r > 0.5) | UA Leader tính Pearson r. Leader-MKT interpret |

---

## Format chuẩn

### Indirect hypothesis (Giai đoạn 1 — từ KB + data hiện có)

```
[HYPOTHESIS — Confidence: Cao/Trung bình/Thấp]
Quan sát: [signals đã thấy, ghi rõ số kỳ quan sát]
Logic liên kết: [tại sao A có thể dẫn đến B]
Bằng chứng còn thiếu: [cần thêm gì để confirm]
Đề xuất test: [action cụ thể để verify]
```

### Cross-dept hypothesis (Giai đoạn 1.5 — sau khi có dept leader output)

```
[CROSS-DEPT HYPOTHESIS]
Type: Observation / Pattern / Correlation
Observation: [timing trùng giữa UA action và BusMetric change]
Reverse check: [khi action dừng → metric có đảo ngược? hit rate X/Y]
Confounders: [list yếu tố khác cùng giai đoạn: seasonal, product, pricing, competitor]
Confidence: [✅/🟡/⚠️]
```

### Journey hypothesis (Giai đoạn 3 — từ handoff metrics)

```
[HYPOTHESIS — Confidence: Cao/Trung bình/Thấp]
Transition: T1.X leak — [metric] giảm [X%]
Signal: [data point cụ thể — VD: "D1 ret từ Google Ads giảm 15% trong khi Meta stable"]
Hypothesis: [nguyên nhân có thể]
Action tạm:
  → [Dept A]: [action cụ thể]
  → [Dept B]: [action cụ thể]
Confirm bởi: [dept leader drill-down để verify trước khi execute]
```

Confidence max cho journey hypothesis (chưa qua dept confirm) = **Trung bình**.

---

## Reverse check & robustness

Với mỗi observation/pattern, BẮT BUỘC kiểm tra:

1. **Reverse check:** Action X DỪNG → metric Y có đảo ngược không?
2. **Hit rate:** Pattern xuất hiện X / tổng N lần cùng điều kiện
3. **Confounders:** Cùng giai đoạn có yếu tố khác thay đổi (seasonal, product update, pricing, competitor campaign)?
4. **Lag check:** In-app metrics có thể phản ứng trễ 1 tháng so với UA changes

Nếu confounder không loại trừ được → confidence tối đa = 🟡 Likely, require test trước action.

---

## Action từ hypothesis (decision tree)

```
Confidence ✅ Verified:
  → Action trực tiếp + feasibility check + plan B

Confidence 🟡 Likely:
  → TEST trước (controlled experiment)
  → Define: test gì, bao lâu, metric nào, ngưỡng thành công
  → Confirm → action / Reject → loại bỏ hypothesis

Confidence ⚠️ Assumption:
  → KHÔNG đề xuất action
  → Ghi vào KB tracking
  → Yêu cầu data bổ sung

  NGOẠI TRỪ khi cost-of-inaction cao:
  (Me/Re > 80% target HOẶC revenue giảm >20% MoM liên tục 2+ tháng)
  → Action defensive tạm + ghi "Validate within [X tuần]. Reject → rollback"
```

Mỗi đề xuất action trả lời 3 câu hỏi:
1. **Làm gì cụ thể?** (thay đổi gì ở level creative/keyword/channel/flow — không phải "tăng/giảm budget")
2. **Feasible không?** (channel/keyword target có ceiling? resource đủ? Me/Re impact?)
3. **Nếu không work?** (plan B — luôn có)
