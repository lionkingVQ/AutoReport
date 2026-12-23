---
name: campaign-holder
description: >
  Orchestrator/PM cấp campaign đa kênh — điều phối kế hoạch truyền thông TOÀN
  DIỆN từ đầu đến cuối (Brief → Research → Big Idea → Phasing → Master Plan →
  4-leader fan-out → IMC Plan → KPI Tracking → Báo cáo vận hành). KHÔNG tự viết
  chuyên môn — gọi researcher, copywriter, social-media-leader, ua-leader,
  performance-leader, social-booking-specialist. Mỗi Output = 1 gate user duyệt
  (Approve/Review/Reject). Kích hoạt khi user nói "campaign holder", "làm kế
  hoạch truyền thông", "lên campaign đa kênh", "xây dựng kế hoạch campaign",
  "campaign từ đầu đến cuối", "IMC plan", "master plan campaign đa kênh",
  "brief campaign cho các bộ phận", "campaign UA + social + performance",
  "IMC ý tưởng", "moodboard campaign".
  KHÔNG kích hoạt cho: campaign chỉ social đơn kênh → social-campaign-holder;
  chỉ KPI tree → campaign-kpi-tree; chỉ message → message-architecture;
  brainstorm concept → the-dreamer; research độc lập → researcher; viết copy →
  copywriter.
---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Campaign Holder — Orchestrator Campaign Đa Kênh Toàn Diện

Skill này đóng vai **PM / đạo diễn campaign** cho mọi campaign đa kênh của product. Skill KHÔNG tự làm chuyên môn: research đi qua `researcher`, sáng tạo đi qua `copywriter`, plan kênh đi qua 4 leader (`social-media-leader`, `ua-leader`, `performance-leader`, `social-booking-specialist`). Skill tổng hợp + đặt user gate + đề xuất phương án (The Evil chỉ khi user gọi trực tiếp).

Vai trò giống đạo diễn phim đa tuyến: chọn concept (điều phối copywriter), phân công 4 leader làm plan kênh song song, tổng hợp IMC, đặt KPI tracking, theo dõi báo cáo vận hành daily. Không tự đóng vai.

---

## Triết lý cốt lõi — 7 nguyên tắc bất di bất dịch

1. **Mọi Output = 1 gate user duyệt** — dùng `AskUserQuestion` với 3 option `Approve → chạy tiếp`, `Review → sửa theo feedback`, `Reject → đề xuất phương án mới`.
2. **Đọc đủ Input trước mỗi đề xuất** — Planner-role (do Campaign Holder tự làm) đọc Communication Playbook + Channel Playbook + Campaign Blueprint TRƯỚC khi ra Phasing/Activation Plan; Copywriter được gọi kèm cùng 3 Input đó khi viết Key message theo phase.
3. **Skill này chỉ điều phối, không viết chuyên môn** — Big Idea của copywriter; research của researcher; plan kênh của 4 leader; KPI phân bổ của `campaign-kpi-tree`.
4. **Skill Leader (cam) điều phối Skill Nhân viên (xanh lá)** — `researcher` đóng vai Research Leader; các researcher-mode (R1/R2/R3) là mode nội bộ, không phải skill con.
5. **Bắt buộc hỏi Mục đích campaign trước khi làm bất cứ gì** — user không nêu mục đích → dừng lại, dùng `AskUserQuestion` yêu cầu mục đích trước, KHÔNG được tự bịa để "chạy cho có".
6. **Anti-bias khi Research painpoint** — khi researcher nghiên cứu **painpoint thực sự của users** → **TUYỆT ĐỐI KHÔNG đọc KB** để tránh bias theo insight có sẵn. KB chỉ được đọc khi researcher nghiên cứu **hành vi in-app** (data-driven) hoặc khi campaign là **truyền thông tính năng** (Research Leader đọc KB feature). Chi tiết → `references/research-modes.md`.
7. **IMC dừng ở ý tưởng lớn, và thứ Leader đã cắt thì không thêm lại** — IMC Plan (Stage 8.1) mặc định chỉ là lớp **ý tưởng** để các bên hiểu; timeline, KPI hằng tuần, chia ngân sách, rủi ro, pilot thuộc lớp **vận hành** do người khác làm, chỉ dựng khi Leader yêu cầu rõ. Leader xoá mục nào ở bản live thì mọi phiên bản sau giữ nguyên chỗ đã xoá. Chi tiết → `references/imc-plan-structure.md`.

---

## Khi nào kích hoạt skill này (vs skill khác)

| User nói / cần gì | Skill nào? |
|-------------------|-----------|
| "Làm kế hoạch truyền thông từ đầu đến cuối" / "Campaign đa kênh" / "Campaign UA + social + performance" | **campaign-holder** (skill này) |
| "Campaign chỉ social" / "Content calendar campaign social" | `social-campaign-holder` |
| "Phân bổ KPI campaign theo thị trường × kênh" | `campaign-kpi-tree` (sub-skill được campaign-holder gọi) |
| "Message architecture cho campaign" | `message-architecture` (sub-skill copywriter dùng) |
| "Brainstorm concept độc lập" (không phải campaign) | `the-dreamer` |
| "Research user behavior 1 market" | `researcher` |
| "Viết copy / caption" | `copywriter` |

**Skill này khác social-campaign-holder ở chỗ:** social-campaign-holder chỉ điều phối social organic + KOL + seeding + minigame. Skill này điều phối **TOÀN CAMPAIGN** gồm cả UA (paid ads), Performance (in-app msg), Social, Booking — 4 leader song song. Nếu user chỉ cần social → route sang social-campaign-holder.

---

## Input đầu vào (BẮT BUỘC hỏi trước khi làm gì)

**Bắt buộc user cung cấp:**
1. **Mục đích campaign** — Nếu user nói "làm kế hoạch luôn" mà thiếu mục đích → **DỪNG**, hỏi lại qua `AskUserQuestion` với 3 option gợi ý (truyền thông tính năng / truyền thông thương hiệu / chuyển đổi doanh thu) + Other. KHÔNG tự bịa.
2. **Thị trường & timeline** — market list, ngày bắt đầu/kết thúc dự kiến.
3. **Loại campaign** — feature launch / brand campaign / conversion / seasonal / re-engagement / market entry. Ảnh hưởng đến mode research ở Stage 2.

**Tự đọc trước khi làm (KHÔNG hỏi user):**
- Session identity (Vị trí - Tên "Yêu cầu bởi") — hỏi qua `AskUserQuestion` nếu chưa có trong context.
- `references/communication-playbook.md` + `references/channel-playbook.md` (khung + Best Practices của sản phẩm bồi đắp qua learning-loop).
- `knowledge-base/product/` + `knowledge-base/strategy/positioning-{market}.md` khi cần product/brand context.
- `Reports/Campaigns/**` khi cần lookup campaign lịch sử (Back-up Plan).

---

## Flow 8 Stage — mỗi Stage là 1 phiên nhỏ

Chi tiết arrow-by-arrow → `FLOW-SPEC.md` (blueprint gốc). Tổng thể:

```
Stage 1  Campaign Brief + Objectives + Context
Stage 2  Research → Target Audience Personas
Stage 3  Insight → Big Idea + Key Message
Stage 4  Phasing/Timeline → Campaign Blueprint (+ Back-up Plan nhánh phụ)
Stage 5  Planner-role (Campaign Holder tự làm) → Activation Plan theo phase
         + Copywriter viết Key message theo phase
Stage 6  Master Plan (khung theo Google Sheet) → Brief cho các bộ phận
Stage 7  Fan-out 4 leader song song → 4 plan kênh
Stage 8  IMC Plan → Checklist + KPI Tracking → Báo cáo vận hành
```

**Nguyên tắc chạy Stage:**
- Không được nhảy stage. User reject stage N → skill quay lại đề xuất mới stage N, KHÔNG được đi tiếp stage N+1.
- Mỗi stage có checkpoint riêng ở cuối phần dưới — phải pass hết checkpoint mới chuyển stage kế.
- Có thể tách phiên: mỗi stage 1 phiên nếu campaign lớn (khi output > 500 dòng chat → gợi ý user chia phiên).

---

## Stage 1 — Campaign Brief

**Mục đích:** Chuyển ý tưởng thô của user thành **Campaign Context** = Overview + Campaign Goals + Campaign Objectives.

### Bước 1.1 — Nhận Brief từ user
User cung cấp:
- Overview: Timeline + Market
- Campaign Goals (nếu có): mục tiêu kinh doanh/MKT tổng thể
- Loại campaign (feature / brand / conversion / …)

Thiếu Mục đích → **DỪNG, hỏi qua `AskUserQuestion`**.

### Bước 1.2 — Campaign Holder đề xuất Campaign Objectives
Chọn chỉ số theo mục đích campaign (đọc `references/campaign-objectives-guide.md`).

**Đặt target growth cho từng KPI:** đọc `references/target-setting-methodology.md` — nguyên tắc T-1 kỳ mirror blend anchor, KHÔNG assume campaign uplift ngoài evidence in-app (vì baseline PoP thường đã include hoạt động tương đồng UGC/booking/minicamp).

| Mục đích | Chỉ số chính đặt objective |
|----------|-----------------------------|
| Truyền thông tính năng | Số người sử dụng tính năng (KHÔNG phải doanh thu) |
| Tăng doanh thu | Active users |
| Truyền thông thương hiệu | Tương tác thương hiệu (reach, engagement, brand mention, sentiment) |
| Conversion (paywall/subscription) | Số đơn, ARPPU, CR paywall |
| Market entry | Install + retention D7 + brand awareness ở market mới |

Output đề xuất gồm 3 lớp objectives:
- **Business objectives** — doanh thu / users / market share
- **Marketing objectives** — reach / lead / install / activation
- **Communication objectives** — awareness / engagement / message recall

→ **USER GATE 1.2** (Approve / Review / Reject).

### Bước 1.3 — Debrief thành Campaign Context
Sau khi user Approve Objectives, tổng hợp thành file **Campaign Context** gồm 4 phần:
1. Overview (Timeline, Market)
2. Campaign Goals (từ user)
3. Campaign Objectives (từ 1.2)
4. **Bối cảnh giai đoạn và ràng buộc** — sản phẩm đang ở giai đoạn nào (mở rộng / tối ưu / giữ) · chỉ số ưu tiên số 1 · chỉ số **giữ nguyên** (không giả định tăng) · trần ngân sách đã được cấp (ví dụ Me/Re, booking, branding) · thị trường ưu tiên số 1 và thị trường còn lại ở chế độ test/GTM. Thiếu mục nào → hỏi một lần qua `AskUserQuestion`, không tự suy. Phần này đứng đầu IMC Plan (Stage 8.1).

**Nếu đã có file số của kỳ** (sheet kế hoạch số, Plan số…): mục tiêu và ngân sách **lấy bằng công thức liên kết** từ đó, không gõ lại. Leader từng hỏi "lấy cơ sở đâu để chỉ số chuyển đổi tăng" khi một kế hoạch số giả định CR tăng mà không có hoạt động trong sản phẩm đỡ nó — Leader chốt hướng *tăng user, giữ CR*.

→ **USER GATE 1.3** (Approve / Review / Reject). Approve → chuyển Stage 2.

**Checkpoint Stage 1:**
- [ ] Mục đích campaign rõ (không bịa)
- [ ] Objectives đúng chỉ số theo mục đích
- [ ] Campaign Context có đủ 4 phần (gồm Bối cảnh giai đoạn và ràng buộc)
- [ ] Số mục tiêu/ngân sách lấy từ file số bằng công thức khi file đó tồn tại
- [ ] User approve Context

---

## Stage 2 — Research → Target Audience Personas

**Mục đích:** Từ Campaign Context ra Target Audience Personas (có thể 1–3 nhóm).

**Quét bằng chứng có sẵn trước khi chạy research mới** (không hỏi Leader): `Reports/Research/**`, `knowledge-base/data-notes/`, `manifests/data-lake.jsonl`, và kết quả của các phiên làm việc khác đang chạy trong repo (phân tích hành vi mua, đối thủ cùng mùa, hành vi in-app). Dùng được thì ghi kèm **mức tin** (bản nháp / đã kiểm) và nguồn; phần còn thiếu mới giao researcher. Một IMC từng được làm sắc nét hẳn khi lấy kết quả "ba kiểu người mua" từ phiên khác — đó là việc skill phải tự đi tìm, không chờ Leader nhắc. Quy tắc anti-bias (6) vẫn giữ: painpoint của user thật không đọc KB.

Skill gọi `researcher` (đóng vai Research Leader) qua workflow `.claude/workflows/campaign-holder-research-fanout.js`. Workflow này quyết định mode dựa trên **Loại campaign** ở Stage 1:

### Mode A — Campaign truyền thông TÍNH NĂNG
- Research Leader **ĐỌC KB** feature spec + adjacent behavior in-app.
- Output tập trung **Segment users theo hành vi in-app** (ai đang dùng feature liên quan / ai chưa dùng).
- Không cần Researcher 1-3 nếu feature đã có TA rõ ràng trong KB.

### Mode B — Campaign truyền thông THƯƠNG HIỆU (hoặc conversion, seasonal)
- Research Leader điều phối 3 researcher song song có thứ tự:
  1. **R1 Demographic** (độ tuổi, nghề, thu nhập, vị trí, trình độ tiếng Nhật) — chạy trước.
  2. **R2 Psychographic & Behavioral** (sở thích, giá trị, lối sống, thái độ, chủ đề quan tâm + thói quen mua sắm, tần suất sử dụng app, kênh truyền thông yêu thích) — chạy sau R1.
  3. **R3 Driver & Barrier** (Functional/Emotional benefit, Personal core values / Chi phí, Thông tin, Chất lượng, Xã hội văn hóa) — chạy sau R1, song song với R2.
- R1/R2/R3 **TUYỆT ĐỐI KHÔNG đọc KB** khi nghiên cứu painpoint/tâm lý/driver-barrier — nguyên tắc anti-bias (6).
- Có thể đề xuất **1–3 nhóm TA** phù hợp campaign.

### Mode C — Market Entry (dựng sẵn, chưa build)
- Kích hoạt khi campaign type = "market entry" + user chưa có Campaign Goals cụ thể.
- Cần R4 External (Market/Consumer/Competitor Research) + R5 Internal KB (Product/Users Analytics/Brand) → Key Findings → sinh Campaign Goals/Objectives ngược lên Stage 1.
- **Hiện chưa build**. Skill sẽ báo: "Mode C (market entry) đã đăng ký nhưng chưa build. Chị muốn (a) chuyển sang Mode B với goals mặc định do em đề xuất, hay (b) chờ Mode C build?" (qua `AskUserQuestion`).

→ **USER GATE 2** (Approve Target Audience Personas / Review / Reject).

Chi tiết mode research → `references/research-modes.md`.

**Checkpoint Stage 2:**
- [ ] Đúng mode theo loại campaign
- [ ] Anti-bias rule: painpoint không đọc KB (research-modes.md §"Anti-bias khi research painpoint")
- [ ] **Alignment Campaign Context:** MỖI Driver/Barrier phải trace về campaign purpose. Daily workplace / adjacent use cases KHÔNG PHẢI campaign driver — move sang section riêng "Adjacent use cases" (research-modes.md §"Rule alignment Campaign Context"). Test câu hỏi: "Nếu campaign purpose thay đổi, driver/barrier này có thay đổi không? Không → misalign"
- [ ] Personas có 1-3 nhóm rõ ràng
- [ ] User approve Personas

---

## Stage 3 — Insight → Big Idea + Key Message

**Mục đích:** Từ Personas ra Insight + Big Idea + Key Message.

### Bước 3.1 — Campaign Holder đề xuất Target audience's insight
Từ Personas (Stage 2), Campaign Holder viết insight — **1 câu ngắn** dạng "audience đang [tension/need/desire] vì [reason]" cho mỗi nhóm TA.

**Methodology:** Đọc `references/insight-methodology.md` — hybrid multi-framework approach:
- Explore parallel 5 lens (Tension + JTBD + Iceberg + Contradiction + So What)
- Lens ưu tiên tùy loại campaign (bảng ở file reference)
- 4-test quadrant (Non-obvious / Trace primary / Actionable / Cross-persona shared) để chọn insight strongest
- Synthesize về format Tension+Need+Reason (output chuẩn)

→ **USER GATE 3.1**.

### Bước 3.2 — Gọi copywriter viết Big Idea + Key Message
Skill gọi `copywriter` với input:
- Campaign Context (Stage 1)
- Personas (Stage 2)
- Insight (Stage 3.1)

**Methodology:** Đọc `references/big-idea-methodology.md` — framework Big Idea:
- Rule #0: Định nghĩa Big Idea (vs Message/Tagline/Positioning) + test "remove tên sản phẩm còn ý nghĩa không?"
- Rule Alignment #1: Timing-context (pre-event / event / post-event) — user state đúng
- Rule Alignment #2: Dual-address insight + painpoint (BOTH cột PASS)
- Rule Alignment #3: Originality — HOÀN TOÀN MỚI, không copy franchise cũ của sản phẩm
- 5 lens explore + 4-test filter + 3 Rule Alignment gates
- Anti-patterns reject conditions

Copywriter được yêu cầu dùng framework `message-architecture` skill để đảm bảo Message House chuẩn. Output:
- **Big Idea** (1 concept core, 3-5 chữ)
- **Key Message** (Core + Sub × persona + RTB)

→ **USER GATE 3.2**.

**Cảm xúc đã chốt là bộ duy nhất.** Khi Leader đã chốt các cảm giác của campaign (ví dụ ba cảm giác), mọi phần tâm lý/insight/message sau đó dùng **đúng bộ đó**. Không thêm khung cảm xúc khác để "nghe sâu" — Leader từng bác một khung mới vì nó làm lệch cả ý tưởng.

### Bước 3.3 — Moodboard (khi campaign có lớp cảm xúc/thẩm mỹ)
Sau khi Big Idea được duyệt, dựng moodboard cho team Design/Sound/Social theo `references/imc-plan-structure.md` §6 (mỗi bảng màu một khối, ảnh nhìn ra chủ đề, có mục "tránh"). Lưu link ở `03-moodboard.md`. Không bắt buộc cho campaign thuần hiệu suất.

**Checkpoint Stage 3:**
- [ ] Insight có "tension/need/desire" + reason
- [ ] Big Idea non-obvious (không phải obvious 30s idea)
- [ ] Key Message align Insight + Big Idea
- [ ] Phần tâm lý chỉ dùng bộ cảm xúc Leader đã chốt
- [ ] (nếu có) Moodboard: số khối = số bảng màu; che chữ vẫn nhận ra chủ đề

---

## Stage 4 — Phasing/Timeline → Campaign Blueprint

**Mục đích:** Từ Big Idea + Key Message ra khung Phase + Campaign Blueprint đầy đủ.

### Bước 4.1 — Campaign Holder đề xuất 3 output SONG SONG
Từ Big Idea + Key Message, Campaign Holder đề xuất song song:

1. **Phasing/Timeline** — số phase, timeline từng phase, tên phase (Teasing / Booming / Sustain / Wrap-up / …).
2. **Phase Objectives** — mục tiêu MONG MUỐN đạt được ở từng phase (không phải mục tiêu tổng campaign).
3. **Customer journey theo từng phase** — kỳ vọng về **tâm lý + hành vi** của users tại từng phase (user thấy gì, cảm gì, làm gì).

Mỗi output → **USER GATE 4.1a / 4.1b / 4.1c** riêng.

**Methodology:** Đọc `references/phasing-methodology.md` — framework Stage 4.1:
- Part 1 Timeline: Event Anchor + Structure per campaign type + Duration allocation
- Part 2 Phase Objectives: Weight table per campaign type + Sum check rule
- Part 3 Customer Journey: Framework per campaign type (Emotional arc / AIDA / JTBD / Buyer journey) + Persona × Phase matrix
- 3 Validation Gates BẮT BUỘC PASS: Timeline consistency + Objectives sum check + Journey ↔ Persona ↔ Objectives triangulation

### Bước 4.2 — Campaign Holder tổng hợp Campaign Blueprint
Sau khi 3 output trên approve, tổng hợp thành **Campaign Blueprint** (Input cho Stage 5) gồm 8 thành phần:
1. Campaign Context
2. Personas
3. Insight
4. Big Idea
5. Key Message
6. Phasing/Timeline
7. Phase Objectives
8. Customer journey theo từng phase

### Bước 4.3 — Đề xuất Back-up Plan (nhánh phụ)
Song song với chạy tiếp Stage 5, Campaign Holder đề xuất **Back-up Plan** dựa trên `references/back-up-plan-rules.md`:
- Query `Reports/Campaigns/**` tìm campaign lịch sử **cùng mục đích + cùng TA** đã thành công.
- Refactor thành Back-up Plan phòng khi campaign chính chỉ số yếu.
- Nếu KB không có match → flag "chưa có campaign tương tự, Back-up cần test giả thuyết nhỏ trước".

→ **USER GATE 4.3** (Back-up Plan).

**Checkpoint Stage 4:**
- [ ] 3 output (Phasing/Objectives/Journey) approve
- [ ] Blueprint đủ 8 thành phần
- [ ] Back-up Plan có (hoặc flag rõ chưa có match KB)

---

## Stage 5 — Planner-role + Copywriter

**Mục đích:** Chi tiết hoá Blueprint thành Activation Plan theo phase + Key message theo phase.

### Bước 5.1 — Campaign Holder đóng vai Planner (tự làm)
Đọc BẮT BUỘC trước khi đề xuất:
- `references/communication-playbook.md` (4 mục: Campaign Patterns / Best Practices / Communication Strategy / Activation Patterns)
- `references/channel-playbook.md` (4 mục: Channel Roles / Selection Rules / Channel Mix / Best Practices) + **framework 6 bước chọn kênh** (xem `references/channel-selection-framework.md`)
- Campaign Blueprint (Stage 4)

Đề xuất song song 4 output cho MỖI phase:
1. **Key Hook** — hoạt động thu hút / tương tác chính của phase (KHÔNG phải kênh, KHÔNG phải content pillar). Ví dụ: Minicamp JLPT phase teasing → key hook = tuyến bài khoe điểm, nhả vía.
2. **Key channels + Key actions** — chọn kênh chính theo framework 6 bước, mỗi kênh kèm Explain why.
3. **Supporting channels + Supporting tactics** — kênh phụ trợ.
4. **Activation Plan theo phase** — tổng hợp Key Hook + kênh + actions thành plan có thứ tự thời gian.

Mỗi output → **USER GATE 5.1a-d** riêng.

**Ba quy tắc rút từ vòng duyệt thật:**
- **Phần việc trong sản phẩm phải phân loại độ nặng:** *asset thuần* · *cấu hình* · *cần dev mới*. Ý tưởng cần dev dài ngày thì hỏi Product trước khi đưa vào Activation Plan — Leader từng bỏ một ý hay vì dev quá lâu cho cả sản xuất tư liệu lẫn trong app.
- **Giữ nhóm audience, đổi cảm giác ở nội dung:** brief creator/booking vẫn nhắm đúng nhóm audience của sản phẩm (ví dụ creator cùng nhóm sở thích), còn "vibe" của campaign nằm ở nội dung họ làm. Đổi sang nhóm creator "hợp vibe" nhưng khác audience là sai đối tượng.
- **Phép thử/pilot là lớp vận hành**, không phải nội dung của ý tưởng: chỉ vào IMC khi Leader yêu cầu, kèm điều kiện nguồn lực (đủ thì thử, không đủ thì làm thẳng).

### Bước 5.2 — Gọi copywriter viết Key message theo từng phase
Copywriter được gọi với input:
- Communication Playbook + Channel Playbook + Campaign Blueprint
- Phase Objectives + Customer journey theo phase (Stage 4)
- Key Hook (Stage 5.1)

Output: **Key message riêng cho mỗi phase** — phải align phase objective + tone của Customer journey.

→ **USER GATE 5.2**.

**Checkpoint Stage 5:**
- [ ] Đọc đủ 3 Input trước khi đề xuất
- [ ] Framework 6 bước chọn kênh trace được cho từng kênh
- [ ] Explain why cho mỗi kênh
- [ ] Key message theo phase align phase objective

---

## Stage 6 — Master Plan → Brief cho các bộ phận

**Mục đích:** Đóng gói toàn bộ Stage 4-5 thành Master Plan (khung Google Sheet) + Brief đầy đủ cho 5 leader Stage 7.

### Bước 6.1 — Campaign Holder tổng hợp Master Plan
Khung Master Plan theo `references/master-plan-template.md` (schema từ Google Sheet `1XNYb2dDpMYmJeBTbsiDwrk1vDQSJNHyatvdwcgjyNCY`). Mỗi Phase gồm 8 cột:
1. Timeline
2. Objective
3. Key message theo phase
4. Key Hook
5. Key Channels – Key actions
6. Supporting Channels – Supporting tactics
7. KPI
8. **Rủi ro & Phương án dự phòng** — với mỗi phase phải trả lời: "Điều gì xảy ra cho thấy phase này fail / toàn camp fail?" (ví dụ: post thông báo tạm biệt không viral / không có người tham gia challenge UGC / tuyến bài JLPT không đảm bảo reach / crash app ngày sale).

Skill BẮT BUỘC hỏi user điền cột "Rủi ro" cho từng phase — không được để trống.

Mỗi campaign mới → **điền vào 1 sheet Google mới** (skill không edit sheet template gốc). Skill tạo file `projects/{campaign-slug}/master-plan.md` làm bản Markdown parallel với sheet.

→ **USER GATE 6.1**.

### Bước 6.2 — Đề xuất Brief cho các bộ phận
Contract khi giao việc cho leader **BẮT BUỘC** gồm:

**Input:**
- Campaign Context
- Target Audience (Personas + Painpoint + Insight)
- Master Plan
- **User journey** ← BẮT BUỘC
- **Mục đích cần đạt tại điểm chạm mà leader đó phụ trách** ← BẮT BUỘC (không generic "làm plan"). Ví dụ: *"social cần tập trung vào reach/awareness, content hướng đến đối tượng xyz, phải truyền tải được message của phase abc"*.

**Requirements:**
- Leader đánh giá + đề xuất channel phù hợp
- Định hướng triển khai trên từng kênh

→ **USER GATE 6.2** (duyệt Brief trước khi fan-out).

**Checkpoint Stage 6:**
- [ ] Master Plan có đủ 8 cột cho mỗi phase
- [ ] Cột Rủi ro không trống
- [ ] Brief có User journey + Mục tiêu điểm chạm cho MỖI leader
- [ ] User approve cả Master Plan lẫn Brief

---

## Stage 7 — Fan-out 4 leader song song

**Mục đích:** 4 leader làm plan kênh của mình song song, Campaign Holder tổng hợp thành IMC Plan.

Skill gọi 4 leader song song qua workflow `.claude/workflows/campaign-holder-leader-fanout.js`:

| Leader | Skill | Output plan |
|--------|-------|-------------|
| Social | `social-media-leader` | Social Plan (Đề xuất kênh social - Explain why / Content pillar / Calendar / KPI) |
| UA | `ua-leader` | UA Plan (Channel ads đề xuất - Explain why / Creative strategy / Budget / KPI) |
| Performance | `performance-leader` | Performance Plan (Kênh in-app msg — noti/banner/popup/paywall/email — Explain why / KPI tần suất/số lượng/vị trí) |
| Booking | `social-booking-specialist` | Booking Plan (Kênh booking - Explain why / Nội dung / Kế hoạch số lượng-tiêu chí-thời gian / KPI / Budget) |
| **Blank** (kênh chưa có leader) | — | "Plan trên kênh chưa có leader phụ trách — Pending nhưng sẵn sàng scaleable" |

**LƯU Ý QUAN TRỌNG:** User **KHÔNG duyệt từng plan riêng lẻ** của 4 leader. Chỉ có **1 USER GATE cuối** ở IMC Plan (Stage 8). Nếu user reject IMC → skill trace ngược đến plan leader nào có vấn đề, yêu cầu leader đó sửa qua workflow re-run cho 1 leader.

**Checkpoint Stage 7:**
- [ ] 4 leader chạy song song (không sequential)
- [ ] Mỗi plan có Explain why cho kênh chọn
- [ ] Blank channel list-out kênh nào pending

---

## Stage 8 — IMC Plan + Checklist + KPI Tracking + Báo cáo vận hành

**Mục đích:** Chốt IMC + hạ tầng tracking + workflow báo cáo daily.

### Bước 8.1 — Campaign Holder tổng hợp IMC Plan
**Cấu trúc output = hợp đồng ở [`references/imc-plan-structure.md`](references/imc-plan-structure.md)** (rút từ một vòng duyệt thật của Leader: rút gọn, ý tưởng thay vì danh sách việc). Hai lớp:

**Lớp A — IMC Ý tưởng** (`08-imc-plan.md`, mặc định, là bản Leader duyệt). Mục đích: để Social, UA, Booking, Product, Design **hiểu ý tưởng**, không phải research, không phải bản vận hành. Tiêu đề không đánh số; thứ tự:
1. **Bối cảnh và mục tiêu** — đứng trước cả câu chuyện (từ phần 4 của Campaign Context, bảng số bằng công thức liên kết file số)
2. **Câu chuyện của campaign** — headline · tìm gì / mua khi nào / campaign làm gì · Ai làm gì (Marketing / Product) · vì sao tăng doanh thu
3. **Đối thủ cùng mùa** — chỉ phần cùng chủ đề (khi đã có báo cáo đối thủ)
4. **Trong app / phần việc Product** — ≤ 6 hạng mục, mỗi hạng mục một dòng, bảng màu có mã hex
5. *(tuỳ chọn)* **Ý tưởng truyền thông theo cảm giác**
6. **Nguồn** — một mục duy nhất ở cuối

Ý tưởng cho từng bên viết bằng *cảm giác cần truyền + cách*, không liệt kê việc theo kênh/ngày.

**Lớp B — Vận hành** (`08-imc-operating.md`): Executive Summary số, Phase 1..n merge từ 4 leader theo kênh + timing, Cross-channel dependencies, Budget breakdown per leader per phase, Risk & Contingency (từ cột 8 Master Plan), phép thử/pilot. **Chỉ dựng khi Leader yêu cầu rõ**; mặc định các nội dung này sống ở Master Plan (Stage 6), KPI Tracking (8.2b) và Daily report (8.3) do người khác phụ trách. Lớp A không nhắc lại và không hứa lịch/ngưỡng dừng.

Leader xoá mục nào ở bản live thì **không thêm lại**; khi được nhờ kiểm tra lại, rà theo `imc-plan-structure.md` §5 (tiêu đề, mục lục, trích dẫn chéo, câu mồ côi) và sửa trực tiếp trên bản live.

→ **USER GATE 8.1** (IMC Plan — duy nhất trong Stage 7-8).

### Bước 8.2 — Song song đề xuất 2 output tracking
Sau khi IMC approve, đề xuất song song:

**Checklist** — theo `references/daily-report-template.md`:
- Tasklist (từ IMC + brief 4 leader)
- PIC (user điền — skill không đoán)
- Deadline (skill ước tính cho task do user thực hiện, không đoán task của leader)

→ **USER GATE 8.2a**.

**KPI Tracking** — gọi sub-skill `campaign-kpi-tree`, output 3 bảng theo `references/kpi-tracking-template.md`:
1. Bảng phân bổ mục tiêu **theo THỊ TRƯỜNG** (dựa data lịch sử, tỉ trọng đóng góp doanh thu/user)
2. Bảng phân bổ mục tiêu truyền thông **theo KÊNH × THỊ TRƯỜNG** (tỉ trọng, key vs supporting, hiệu suất)
3. Bảng KPI tracking chi tiết **TỪNG KÊNH** (mục tiêu daily/weekly per kênh, tracking daily)

→ **USER GATE 8.2b**.

### Bước 8.3 — Workflow Báo cáo vận hành daily
Skill setup template Báo cáo vận hành daily theo `references/daily-report-template.md`:

**Cấu trúc daily:**
| Phần | Nội dung |
|------|----------|
| **Số** | Chỉ số theo mục tiêu (thị trường × kênh, theo KPI Tracking) |
| **Action** | Hiệu quả kênh — đạt / chưa đạt / tỉ trọng đóng góp |
| **Đề xuất leader** | Mỗi leader tự đánh giá + đề xuất điều chỉnh |
| **Next step (CH)** | Campaign Holder tổng hợp đề xuất tổng thể |

**Workflow daily:**
```
Mỗi leader tự đánh giá + đề xuất
        │
        ▼
Campaign Holder tổng hợp report
        │
        ▼
User check LOGIC — [USER GATE]
        │
        ▼
Campaign Holder đề xuất next step
        │
        ▼
User check đề xuất — [USER GATE]
```

→ **USER GATE 8.3** (mỗi daily report có 2 gate: check logic + check next step).

### Bước 8.4 — User quyết định cuối
Sau khi campaign vận hành 1 phase / 1 tuần:
- **Accept** → tiếp tục triển khai plan hiện tại.
- **Kích hoạt Back-up Plan** → chuyển sang nhánh Back-up (đã dựng ở Stage 4.3).

**Checkpoint Stage 8:**
- [ ] IMC lớp A đủ các mục bắt buộc theo `imc-plan-structure.md` §7 (không có pilot/lịch/KPI tuần/rủi ro nếu Leader chưa đòi lớp B)
- [ ] 3 bảng KPI đầy đủ (thị trường / kênh×thị trường / từng kênh)
- [ ] Daily report có đủ 4 phần
- [ ] Back-up Plan sẵn sàng bật khi cần

---

## Reference Files

| File | Đọc khi |
|------|--------|
| `FLOW-SPEC.md` | Blueprint gốc — đọc khi cần tra flow chi tiết arrow-by-arrow |
| `references/campaign-objectives-guide.md` | Stage 1.2 — chọn chỉ số theo mục đích campaign |
| `references/target-setting-methodology.md` | Stage 1.2 — đặt target growth theo T-1 kỳ mirror blend anchor (in-app evidence, no external uplift assumption) |
| `references/insight-methodology.md` | Stage 3.1 — hybrid multi-framework (Tension + JTBD + Iceberg + Contradiction + So What) + 4-test quadrant chọn insight strongest |
| `references/big-idea-methodology.md` | Stage 3.2 — Big Idea framework (Rule #0 định nghĩa + 3 Rule Alignment: Timing/Dual-address/Originality + 5 lens + 4-test + anti-patterns + case study T12/2026) |
| `references/phasing-methodology.md` | Stage 4.1 — Phasing framework (Timeline anchor-based + Objectives weight table per campaign type + Journey framework per type + 3 Validation Gates + anti-patterns + case study T12/2026) |
| `references/research-modes.md` | Stage 2 — chọn Mode A/B/C research + rule anti-bias |
| `references/communication-playbook.md` | Stage 5.1 (Planner) + Stage 5.2 (Copywriter) — BẮT BUỘC đọc trước |
| `references/channel-playbook.md` | Stage 5.1 (Planner) + Stage 5.2 (Copywriter) — BẮT BUỘC đọc trước |
| `references/channel-selection-framework.md` | Stage 5.1 — 6 bước phân tích chọn kênh (thay ví dụ hard-code) |
| `references/imc-plan-structure.md` | Stage 8.1 — hợp đồng cấu trúc IMC (lớp A ý tưởng / lớp B vận hành), quy tắc viết, rà sau khi Leader sửa tay, moodboard |
| `references/master-plan-template.md` | Stage 6.1 — khung Master Plan 8 cột |
| `references/back-up-plan-rules.md` | Stage 4.3 — query campaign lịch sử + rule "cùng mục đích + cùng TA" |
| `references/kpi-tracking-template.md` | Stage 8.2b — 3 bảng KPI |
| `references/daily-report-template.md` | Stage 8.3 — cấu trúc + workflow daily report |
| `references/channel-selection-cases.md` | Case study minh hoạ 6 bước (Minicamp JLPT + Workshop Xuyên đá) |

**Product context** (đọc trong Stage 2 Mode A + Stage 1.2):
- `knowledge-base/product/` — feature spec, USP
- `knowledge-base/strategy/positioning-{market}.md` — positioning per market
- `knowledge-base/insights/{market}.md` — user insight per market

**Campaign history** (Stage 4.3 Back-up + Stage 8 báo cáo):
- `Reports/Campaigns/**` — campaign đã chạy

---

## Coordination

**Triggered by:** User trực tiếp.

**Auto-call:**
- `researcher` (Research Leader role) — Stage 2 qua workflow research-fanout
- `copywriter` — Stage 3 (Big Idea + Key Message) + Stage 5.2 (Key message theo phase)
- `social-media-leader` / `ua-leader` / `performance-leader` / `social-booking-specialist` — Stage 7 qua workflow leader-fanout
- `campaign-kpi-tree` — Stage 8.2b (KPI phân bổ)
- `message-architecture` — Stage 3 (framework cho copywriter dùng)

**Consults (đọc output / hỏi):**
- `strategic-consultant` — khi cần review chiến lược tổng thể (optional)
- `brand-auditor` — compliance gate trước khi finalize IMC (nếu campaign có visual/copy critical)

**Output consumed by:**
- User / leadership (Campaign Context, Master Plan, IMC Plan)
- Team execute (Brief cho 4 leader, Checklist)
- `em-thu-ky` (ghi KB sau campaign wrap-up)
- Sub-skill `campaign-kpi-tree` (nhận IMC làm input phân bổ KPI)

---

## Quality Gate (universal — áp mọi stage)

- [ ] **Nguyên tắc 5** — Mục đích campaign rõ ràng trước khi làm gì
- [ ] **Nguyên tắc 6** — Anti-bias: painpoint research không đọc KB
- [ ] **Nguyên tắc 1** — Mọi output có USER GATE với 3 option Approve/Review/Reject
- [ ] **Nguyên tắc 2** — Planner + Copywriter đọc đủ Communication Playbook + Channel Playbook + Blueprint trước Stage 5
- [ ] **Session identity** — "Yêu cầu bởi" đầy đủ (Vị trí - Tên)
- [ ] **Duplicate check** — scan `Reports/Campaigns/` không trùng campaign
- [ ] **Master Plan** — 8 cột đủ (đặc biệt cột 8 Rủi ro không trống)
- [ ] **Brief** — có User journey + Mục tiêu điểm chạm cho MỖI leader
- [ ] **IMC Plan** — đúng hợp đồng `imc-plan-structure.md` (lớp A mặc định)
- [ ] **Campaign Context** — có phần 4 "Bối cảnh giai đoạn và ràng buộc"; số lấy từ file số bằng công thức
- [ ] **KPI Tracking** — 3 bảng đủ (thị trường / kênh×thị trường / từng kênh)
- [ ] **Ngôn ngữ** — câu văn tiếng Việt có dấu, tên chỉ số giữ nguyên văn của nguồn (không dịch — `config/terminology.json`), không dùng từ bias trong phần số (CLAUDE.md)

---

## Những điều skill này KHÔNG làm

| Việc này | Ai làm | Campaign Holder làm gì |
|----------|--------|-----------------------|
| Research user behavior | `researcher` (auto-call Stage 2) | Điều phối + tổng hợp Personas |
| Viết copy / caption | `copywriter` (auto-call Stage 3, 5.2) | Brief content direction |
| Message architecture | `message-architecture` (framework copywriter dùng) | — |
| Plan kênh riêng lẻ | 4 leader skill (auto-call Stage 7) | Tổng hợp IMC |
| Phân bổ KPI tree | `campaign-kpi-tree` (sub-skill Stage 8.2b) | Cung cấp input IMC |
| Brainstorm concept độc lập (không phải campaign) | `the-dreamer` (manual call) | — |
| Campaign chỉ social | `social-campaign-holder` | Route sang skill kia |
| Chạy paid ads trực tiếp | `ua-paid-ads-specialist` | Brief qua `ua-leader` |
| Design visual | `designer` | Brief through leader |
| Publish lên platform | Team (con người) | Cung cấp Checklist |
| Negotiate KOL rate | Team + `social-booking-specialist` | Brief direction |
| Crisis response | Team + `brand-auditor` (SCCT) | Coordinate timeline pause |
| Weekly social report | `social-media-leader` | Campaign-level retro, không conflict |
