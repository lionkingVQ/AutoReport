# Cross-Domain Framework — Funnel ↔ Retention ↔ Monetization

> Reference cho Performance Leader (Mode 2) khi phân tích tương tác giữa 3 domain post-install. Đây là bảng signal-to-action đầy đủ, mở rộng Bước 5 trong SKILL.md.

---

## Nguyên tắc

1. **Không skill nào đơn độc thấy cross-domain interaction.** Growth chỉ thấy funnel, In-App MKT chỉ thấy messaging, Monetization chỉ thấy paywall. Performance Leader là người duy nhất thấy cả 3.

2. **Mọi cross-domain action PHẢI có guardrail metric.** Nếu optimize CR paywall có thể phá D7 retention → đo cả 2. Không đo guardrail = không phát hiện trade-off.

3. **Shared segment definition.** per-funnel-specialist là **single source of truth** cho lifecycle stage definition. Monetization target theo segment này. In-App MKT send theo segment này. Nếu 2+ skill dùng định nghĩa khác nhau → Performance Leader escalate.

---

## Direction A — Growth → Monetization

| Signal từ Growth | Action cho Monetization | Guardrail |
|------------------|------------------------|-----------|
| Segment X hit aha moment trung bình D3 | Time paywall trigger D3-D5 cho segment X | D7 retention segment X (đảm bảo paywall không làm user leave sớm) |
| Activation rate giảm 10pts | Giảm paywall_shown/user (user chưa ready) | Re tổng (đảm bảo volume không sụt quá mức) |
| Lifecycle stage "Engaged" scope hẹp đi (threshold tăng) | Restrict sale targeting về "Engaged" core, loại "Casual" | Số đơn (đảm bảo targeting narrow không kill volume) |
| Aha moment confirmed = event "tra 5 từ" | Show paywall sau event "tra 5 từ", không theo session count | Paywall CR (phải tăng vì timing đúng) |
| D1→D7 funnel cải thiện (activation tốt hơn) | Cân nhắc scale paywall frequency (pool ready lớn hơn) | D30 retention (scale quá = push fatigue) |

## Direction B — Monetization → In-App MKT

| Signal từ Monetization | Action cho In-App MKT | Guardrail |
|------------------------|----------------------|-----------|
| Sale X có offer hấp dẫn, timeline 5 ngày | Build 3 noti/day + banner campaign theo brief Monetization | Push open rate ngày liền kỳ (đảm bảo frequency cap) |
| Paywall A variant thắng A/B test (price display mới) | Reference copy/price framing trong push dẫn về paywall | CR paywall từ push vs từ organic (phải align) |
| Offer segment "Expired subs" + "win-back" | In-App MKT: tạo win-back push sequence cho segment này | Opt-out rate segment này (quá push làm user rời) |
| Pricing change (tăng giá) | Adjust messaging — emphasize value, không emphasize discount | CR paywall (phải watch sụt ngay sau change) |
| CR paywall thấp nhất ở thời điểm 20h | In-App MKT: không push sale 20h, move sang 12h hoặc 8h | Số đơn theo slot giờ |

## Direction C — In-App MKT → Growth

| Signal từ In-App MKT | Action cho Growth | Guardrail |
|----------------------|-------------------|-----------|
| Push type X có open rate >20% cho segment Y | Growth: segment Y có strong intent → update lifecycle criteria (có thể là "near-activated") | Activation definition stability (không đổi definition liên tục) |
| Retention D7 tăng khi push D1-D3 tần suất giảm từ 2→1 | Growth: onboarding flow nên giãn push D1-D3, không đẩy nhanh | D1 activation rate (đảm bảo giãn không làm user quên) |
| Lapsed user segment reactivate rate cao với push feature X | Growth: feature X là re-engagement lever — đưa vào re-onboarding flow | D7 retention sau reactivate (sustainable?) |
| Push open rate giảm ở segment "Engaged 30+ ngày" | Growth: xem lại Engaged definition — có thể user đã ngán content | Session frequency (nếu vẫn mở app = vẫn Engaged) |

## Direction D — Shared / Cross-cutting

| Signal chung | Action cả 3 bên | Ai lead |
|--------------|-----------------|---------|
| Seasonal event (JLPT, Tết, BTS) | Growth: update lifecycle cho seasonal users; In-App MKT: seasonal content; Monetization: seasonal offer | Performance Leader |
| Feature mới launch | Growth: track activation per feature; In-App MKT: feature push; Monetization: feature gate/trial | Performance Leader + Product |
| Churn rate subscriber tăng >5pts | Growth: check Engaged→Paying transition có leak không; In-App MKT: subscriber retention push; Monetization: win-back offer | Monetization |
| App update lớn (UI/UX change) | Growth: reset activation baseline; In-App MKT: in-app announcement; Monetization: watch CR paywall (có thể reset) | Performance Leader |
| GA4 tracking event mới implement | Growth: redefine funnel với event mới; In-App MKT: add to push performance; Monetization: recompute CR | Performance Leader |

---

## Domain Trade-off Patterns (unique pattern Performance Leader)

Đây là patterns mà 1 skill isolate không thể phát hiện — chỉ Performance Leader thấy được.

| Trade-off | Pattern | Diagnosis | Mitigation |
|-----------|---------|-----------|------------|
| **Push ↔ Paywall** | Push tần suất ↑ → open rate ↑ NHƯNG CR paywall ↓ | Messaging fatigue đè intent | Throttle push, ưu tiên quality send |
| **Sale ↔ Sustainability** | Sale mạnh → Số đơn ↑ NHƯNG D30 ↓ sau sale | Sale hút churned users, không sustainable | Theo dõi renewal curve 30-90 ngày sau sale |
| **Early Paywall ↔ Retention** | Paywall show sớm → CR ↑ NHƯNG D7 ↓ | Early paywall làm user leave trước activation | Rebalance timing: paywall chỉ sau aha moment |
| **Narrow Targeting ↔ Volume** | Segment hẹp ("Engaged" only) → CR ↑ NHƯNG Re tổng ↓ | Targeting quá narrow | Cân nhắc expansion có kiểm soát |
| **Activation Speed ↔ Quality** | Force activation sớm (push D1 mạnh) → activation rate ↑ NHƯNG quality activation ↓ (user hit event nhưng không engaged sau) | Activation metric bị gaming | Redefine activation với quality signal (D3+ event chaining) |
| **Price Discount ↔ Training** | Sale frequency cao → CR tăng trong sale NHƯNG CR bình thường giảm (user train wait) | Discount addiction | Giãn sale 4+ tuần, test "evergreen offer" |

---

## Coordination Failure Patterns

Khi specialists không coordinate đúng → Performance Leader phát hiện và intervene:

| Pattern | Cách detect | Intervention |
|---------|-------------|--------------|
| **Segment definition mismatch** | Growth define "Engaged = ≥4 session/tuần 4 tuần"; Monetization target "Engaged = ≥2 session/tuần" | Performance Leader: enforce Growth definition, cập nhật KB `strategy/lifecycle-stages.md` |
| **Overlapping send** | In-App MKT push sale 8h + Monetization banner sale + popup cùng user | Performance Leader: enforce daily cap + priority queue từ `knowledge-base/product/noti-system.md` |
| **Offer-message incoherence** | Monetization launch "50% off annual"; In-App MKT push copy vẫn là "value học tiếng Nhật" (không mention offer) | Performance Leader: brief alignment check trước launch |
| **Funnel-offer misalignment** | Growth say "aha moment = tra 5 từ (D3+)"; Monetization show paywall from session 2 | Performance Leader: enforce paywall trigger sau aha event |

---

## Cross-Domain Signal Format

Format chuẩn khi Performance Leader ghi cross-domain finding:

```
[CROSS-DOMAIN INSIGHT — Direction: A/B/C/D]
ID: CD-{YYYYMMDD}-{NNN}
Source: [skill/data nào phát hiện]
Signal: [quan sát cụ thể, có số liệu, có period]
Domains involved: [Growth] / [In-App MKT] / [Monetization]
Recommended action: [action cụ thể cho bên nhận]
Guardrail metric: [metric nào phải watch để không phá domain khác]
Expected impact: [metric primary cải thiện, ước lượng]
Priority: P0/P1/P2
Confidence: Cao/Trung bình/Thấp
Status: PENDING → ACKNOWLEDGED → IMPLEMENTED → TESTED
Related hypotheses: [ID từ Mode 3 nếu có]
```
