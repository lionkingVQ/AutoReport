# Campaign Objectives Guide — Chọn chỉ số theo mục đích campaign

> Reference cho `campaign-holder` Stage 1.2 — Campaign Holder đề xuất Campaign Objectives dựa trên mục đích campaign.

---

## Nguyên tắc: Chỉ số theo MỤC ĐÍCH, không one-size-fits-all

Không phải campaign nào cũng đo bằng doanh thu. Phải chọn chỉ số **align với mục đích chính** của campaign — nếu chọn sai, KPI sẽ đo đúng thứ campaign không nhắm tới, và team sẽ tối ưu sai hướng.

## Bảng ánh xạ Mục đích → Chỉ số (3 lớp)

Mỗi campaign đều có 3 lớp objectives — chọn chỉ số cho **cả 3 lớp** dựa trên mục đích chính:

| Mục đích campaign | Business Objectives (kinh doanh) | Marketing Objectives (marketing) | Communication Objectives (truyền thông) |
|-------------------|----------------------------------|----------------------------------|------------------------------------------|
| **Truyền thông tính năng mới** | Số người **sử dụng tính năng** (feature adoption rate) | Số install có touch tính năng trong D7 | Feature awareness (recall %, mentions), engagement với post feature |
| **Tăng doanh thu** | Revenue (Transfer), ARPPU, Số đơn | **Active users** (paid+free), New Paid Users | Engagement paywall, click paywall, banner in-app CTR |
| **Truyền thông thương hiệu** | Brand equity (long-term, indirect) | Brand search volume, brand recall %, positioning shift | **Tương tác thương hiệu** (reach, engagement, brand mention, sentiment) |
| **Conversion / Subscription** | Số đơn, CR paywall, ARPPU | New Paid Users, D7 payer rate | Paywall CTR, campaign landing CTR, offer awareness |
| **Market entry (thị trường mới)** | Install (raw + qualified), Retention D7 | Brand awareness ở market mới (aided/unaided), Cost per install | Reach ở market, engagement với content localized |
| **Re-engagement (win-back)** | Returning User revive → Paid | Reactivation rate, DAU dormant → active | Push open rate, email CTR, banner in-app CTR cho dormant segment |
| **Seasonal / Event-based** | Depend on primary intent (revenue / awareness / adoption) | Event participation, campaign hashtag reach | Peak reach trong event window, share of voice |
| **Community building** | LTV subscribers active in community, retention D30 | Community size growth, active member ratio | UGC volume, community engagement rate |

## Cách dùng bảng này (Stage 1.2)

1. **Xác định mục đích chính** từ Brief (Stage 1.1). Nếu user chưa nêu rõ → DỪNG, hỏi qua `AskUserQuestion` với 8 mục đích trên làm option + Other.
2. **Chọn chỉ số PRIMARY** cho lớp Business Objectives từ cột tương ứng.
3. **Đặt số target** dựa trên:
   - **Baseline** — mean/median 3-6 tháng gần nhất từ Business Metrics + Social Data
   - **YoY** — cùng period năm trước (loại seasonality)
   - **PoP** — period liền kỳ (momentum)
   - **Stretch factor** — target thường cao hơn baseline 10-30%; >30% cần justification (feature mới / budget mới / market entry / …)
4. **Set Failure threshold** — dưới mức nào thì camp FAIL (thường = baseline hoặc baseline × 0.9).
5. **Set Activation signal + Retention signal** — sớm bao lâu biết camp đang thất bại/thành công? (thường 1-3 ngày đầu = activation signal, cuối phase 1 = retention signal).

## Ví dụ thực tế

### Ví dụ 1 — Campaign truyền thông tính năng "AI Grammar Check"
- **Mục đích chính:** Truyền thông tính năng mới
- **Primary Business Objective:** Số người sử dụng AI Grammar Check tuần đầu = 5,000 users (baseline: chưa có, target = 10% MAU của segment target)
- **Marketing Objective:** 20% installs T7-T8/2026 có ≥1 touch AI Grammar
- **Communication Objective:** Post feature launch có ≥50k reach + ≥5% ER trên FB VN

### Ví dụ 2 — Campaign chuyển đổi Sale Black Friday
- **Mục đích chính:** Tăng doanh thu
- **Primary Business Objective:** Revenue Transfer = 500M VND trong 5 ngày sale (baseline: 100M/ngày × 1.5 stretch)
- **Marketing Objective:** 50k Active users chạm paywall trong campaign window
- **Communication Objective:** Banner in-app CTR = 15%, email offer CTR = 25%

### Ví dụ 3 — Campaign thương hiệu (dùng định vị đang khai trong `knowledge-base/strategy/positioning-global.md` + `positioning-{market}.md`)
- **Mục đích chính:** Truyền thông thương hiệu
- **Primary Business Objective:** Brand recall unaided VN tăng từ 45% → 55% sau 3 tháng
- **Marketing Objective:** Brand search tên sản phẩm tăng 30% MoM
- **Communication Objective:** Reach organic + booking = 5M / tháng, sentiment positive ≥ 70%

## Anti-pattern (KHÔNG làm)

- ❌ Chọn Revenue làm primary cho campaign feature launch mới → team sẽ push paywall thay vì drive adoption.
- ❌ Chọn Install làm primary cho campaign brand → team đo cost per install, không đo brand shift.
- ❌ Set target 3× baseline mà không có justification → team đuổi số không kịp, camp fail.
- ❌ Không set Failure threshold → khi camp fail giữa chừng không biết khi nào kill.
- ❌ Chỉ đặt Business Objective, bỏ Communication Objective → không có early signal, phải đợi hết camp mới biết.
