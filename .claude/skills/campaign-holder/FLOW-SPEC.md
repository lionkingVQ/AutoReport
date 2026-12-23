# Campaign Holder — Flow Specification (chi tiết vận hành)

> **BLUEPRINT GỐC — đọc khi cần tra flow chi tiết arrow-by-arrow.** Bản đang chạy của skill là `SKILL.md` + `references/` trong cùng thư mục; §11 và §12 là câu hỏi ở thời điểm dựng skill, giữ để tra lịch sử.
>
> **Loại:** Skill Design Spec
> **Cập nhật:** 19/07/2026 (v2, sau feedback chị AnhBTN) | **Nguồn:** Canva `DAHN2Kku7ew` + ảnh chi tiết + feedback chị AnhBTN 19/07
> **Trạng thái:** Đọc-hiểu (chưa phải bản build) — dùng làm blueprint để dựng `SKILL.md` sau khi chị duyệt.

---

## 0. Vai trò skill

Skill `campaign-holder` là **Orchestrator/PM cấp campaign** — tổng hợp thông tin, điều phối dự án đa kênh từ **Brief → IMC Plan → KPI Tracking → Báo cáo vận hành**. Skill **KHÔNG tự làm chuyên môn**: research đi qua `research-leader` + `researcher-1..5`, sáng tạo đi qua `copywriter`, hoạch định phase đi qua `planner`, kế hoạch kênh đi qua 4 leader (`social-media-leader`, `ua-leader`, `performance-leader`, `social-booking-specialist`).

**Nguyên tắc bất di bất dịch:**

1. **Mọi Output (box trắng viền xanh) = 1 gate user duyệt.** Skill dùng `AskUserQuestion` tại từng chốt với 3 option: `Approve → chạy tiếp`, `Review → nhận feedback → sửa`, `Reject → đề xuất mới`.
2. **Trước mỗi bước đề xuất, đọc đủ Input (box xanh dương đặc) liên quan.** Ví dụ: Planner + Copywriter (khi viết key message theo phase) phải đọc Communication Playbook + Channel Playbook + Campaign Blueprint TRƯỚC khi ra output.
3. **Skill hồng chỉ điều phối, không viết chuyên môn.** Big Idea là của copywriter; research là của researcher; plan kênh là của leader tương ứng.
4. **Skill cấp Leader (cam) điều phối skill cấp Nhân viên (xanh lá).** Ví dụ `research-leader` gọi `researcher-1` trước, chờ output, gọi song song `researcher-2` + `researcher-3`, rồi tổng hợp.
5. **Bắt buộc hỏi lại nếu user không nêu Mục đích campaign.** User bảo "làm kế hoạch luôn" mà thiếu mục đích → skill dừng, dùng `AskUserQuestion` yêu cầu mục đích trước, KHÔNG được tự bịa.
6. **Anti-bias trong Research painpoint (BẮT BUỘC).** Khi researcher nghiên cứu **painpoint thực sự của users** → **TUYỆT ĐỐI KHÔNG đọc KB** để tránh bias theo insight có sẵn. KB chỉ được đọc khi researcher nghiên cứu **hành vi in-app** (vì hành vi in-app là data-driven, KB là nguồn dữ liệu hợp lệ).

---

## 1. Legend màu (theo Description của Canva)

| Màu | Ý nghĩa | Ví dụ trong flow |
|-----|---------|------------------|
| 🔵 Xanh dương đặc | Input / Thing to do (skill phải đọc/làm) | Campaign Brief, Campaign Goals, Demographic, Communication Playbook, Channel Playbook, Campaign Blueprint, Brief cho các bộ phận |
| ⬜ Trắng viền xanh | Output — cần user duyệt | Campaign Objectives, Campaign Context, Target Audience Personas, Target audience's insight, Big Idea, Key message, Phasing/Timeline, Phase Objectives, Customer journey, Key Hook, Key channels, Supporting channels, Activation Plan theo phase, **Master Plan**, IMC Plan, Checklist, KPI Tracking, Báo cáo vận hành, Back-up Plan |
| 🟣 Tím | User (thao tác trực tiếp) | USER submit brief, USER accept/kích hoạt Back-up |
| 🩷 Hồng | Skill Campaign Holder (orchestrator) | Campaign Holder tại mọi chốt tổng hợp/đề xuất |
| 🟠 Cam | Skill cấp Leader | research-leader, planner, social-media-leader, ua-leader, performance-leader, social-booking-specialist |
| 🟢 Xanh lá | Skill cấp Nhân viên | Researcher 1-5, Copywriter |

**Icon avatar 🔴** trên cạnh box **KHÔNG PHẢI USER GATE** — đó là **ghi chú/comment** (chị AnhBTN để lại trên Canva để giải thích thêm cho từng box). USER GATE được xác định bằng **màu box (trắng viền xanh)**, không phải bằng icon avatar.

**Chú ý quan trọng về Master Plan:** trong Canva, khối Master Plan là **box trắng viền xanh (Output)**, không phải Input. Nghĩa là Master Plan là **output cần user duyệt**, không phải tài liệu skill đọc.

---

## 2. Flow tổng thể (chronological)

### Stage 1 — Campaign Brief

```
USER submit → Campaign Brief (Input)
    ├─► Overview (Timeline + Market) — Output
    └─► Campaign Goals — Input
              │
              ▼
        Campaign Holder
              │ đề xuất
              ▼
   Campaign Objectives — Output [USER GATE]
      • Business objectives
      • Marketing objectives
      • Communication objectives
              │ debrief
              ▼
   Campaign Context — Output [USER GATE]
      = Overview + Campaign Goals + Campaign Objectives
```

**Quan trọng — Campaign Objectives chọn chỉ số theo MỤC ĐÍCH campaign** (không one-size-fits-all):

| Mục đích campaign | Chỉ số chính đặt objective |
|-------------------|------------------------------|
| Truyền thông tính năng mới | Số người sử dụng tính năng (KHÔNG phải doanh thu) |
| Tăng doanh thu | Active users |
| Truyền thông thương hiệu | Chỉ số tương tác với thương hiệu (reach, engagement, brand mention, sentiment) |

Campaign Holder phải hỏi rõ **mục đích campaign** trước khi đề xuất objectives — nếu user không nêu → BẮT BUỘC hỏi lại (nguyên tắc 5).

### Stage 2 — Research (tìm Target Audience)

```
Campaign Context → Research Leader
                        │
     ┌──────────────────┼───────────────────┐
     │ Call             │ Call              │ Call
     ▼                  ▼                   ▼
Đọc research      Researcher 1          (chờ R1 xong)
từ Product KB     Demographic
(CHỈ khi hành     • Độ tuổi
vi in-app —       • Nghề nghiệp
KHÔNG đọc         • Thu nhập
cho painpoint)    • Vị trí địa lý
     │            • Trình độ theo lĩnh vực sản phẩm
     │                   │
     │            [USER GATE]
     │                   │
     │            ┌──────┴──────┐
     │            ▼             ▼
     │      Researcher 2   Researcher 3
     │      Psychographic  Driver & Barrier
     │      & Behavioral   (KHÔNG đọc KB —
     │      (KHÔNG đọc KB   research độc lập
     │      — research      để tránh bias)
     │      độc lập)
     │            │             │
     │      [USER GATE]  [USER GATE]
     │            │             │
     └────────────┴──────┬──────┘
                         ▼
              Research Leader tổng hợp
                         │
                         ▼
          Target Audience Personas — Output [USER GATE]
          (có thể đề xuất 1–3 nhóm TA phù hợp)
```

**Nhánh Product KB (Researcher đọc KB Product):**
- Chỉ dùng cho **Camp truyền thông tính năng** — Research Leader đọc toàn bộ thông tin tính năng cần truyền thông trong KB.
- Output nhánh này: Segment users theo hành vi in-app + Painpoint của users (nhưng Painpoint ở đây là painpoint suy ra từ hành vi in-app, KHÔNG phải painpoint user tự khai — painpoint tự khai là việc của R2/R3 và KHÔNG được đọc KB).

**Nhánh Researcher 1-3 (research độc lập, không KB):**
- Dùng cho **Camp truyền thông thương hiệu** — nghiên cứu TA dưới tiếp cận MKT (nhân khẩu, tâm lý, hành vi).
- **R1 chạy trước** (Demographic là nền tảng cho R2/R3 phân khúc).
- **R2 + R3 chạy song song** sau khi R1 có output.
- Cả 3 R **TUYỆT ĐỐI KHÔNG đọc KB** khi nghiên cứu painpoint/tâm lý/driver-barrier — để tránh bias theo insight có sẵn.

**Research Leader tổng hợp** thành Target Audience Personas. Có thể đề xuất **1–3 nhóm TA** phù hợp với campaign.

### Stage 3 — Insight + Big Idea + Key Message

```
Target Audience Personas → Campaign Holder
                                 │ đề xuất
                                 ▼
                Target audience's insight — Output [USER GATE]
                                 │ tổng hợp
                                 ▼
                Campaign Context + Personas + Insight (Input)
                                 │
                                 ▼
                            Copywriter
                                 │
                         ┌───────┴───────┐
                         ▼               ▼
                     Big Idea       Key message
                     Output         Output
                     [USER GATE]    [USER GATE]
```

### Stage 4 — Phasing / Timeline + Campaign Blueprint

```
Big Idea + Key message → Campaign Holder
                              │ đề xuất
        ┌─────────────────────┼──────────────────────┐
        ▼                     ▼                      ▼
  Phasing/Timeline     Phase Objectives     Customer journey
  Output               Output               theo từng phase
  [USER GATE]          [USER GATE]          Output [USER GATE]
        └─────────────────────┼──────────────────────┘
                              ▼
                    Campaign Holder tổng hợp
                              │
                              ▼
              Campaign Blueprint (Input) — bao gồm:
                • Campaign Context
                • Personas
                • Insight
                • Big Idea
                • Key message
                • Phasing/Timeline
                • Phase Objectives
                • Customer journey theo từng phase
                              │
                    ┌─────────┴──────────┐
                    │ đề xuất            │
                    ▼                    ▼
              Back-up Plan          (tiếp Stage 5 — Planner)
              Output [USER GATE]
```

**Định nghĩa quan trọng (chị chốt):**
- **Phase Objectives:** Mục tiêu mong muốn đạt được ở TỪNG PHASE.
- **Customer journey theo từng phase:** Kỳ vọng về **tâm lý + hành vi** của users tại từng phase (không phải touchpoint list — mà là user thấy gì, cảm gì, làm gì).
- **Campaign Blueprint** không phải output mà là **tổng hợp đầu vào cho Stage 5** — bao gồm 8 thành phần liệt kê trên.

### Stage 5 — Planner + Copywriter (Activation Plan theo phase)

```
Communication Playbook (Input) ─────┐
  1. Campaign Patterns              │
     • Engagement                   │
     • Feature Adoption             │  Đọc TRƯỚC khi
     • Brand Awareness              │  đề xuất
     • Seasonal (mùa vụ ngành)      │
  2. Best Practices                 │
     • Campaign nội bộ thành công   │
     • Industry Case Studies        │
     • Lessons Learned              │
  3. Communication Strategy         │
     • Communication Objectives     │
     • Audience Journey             │
     • Messaging Strategy           │
     • Phase Strategy               ▼
  4. Activation Patterns    ┌──► Planner (cam)
     • Challenge            │        │
     • Tutorial             │        ├─► Key Hook theo từng phase — [USER GATE]
     • Storytelling         │        │
     • UGC                  │        ├─► Key channels + Key actions — [USER GATE]
     • Community Activation │        │
                            │        ├─► Supporting channels + Supporting tactics — [USER GATE]
Channel Playbook (Input) ───┤        │
  1. Channel Roles          │        └─► Activation Plan theo phase — [USER GATE]
     • Reach                │
     • Education            │
     • Engagement           └──► Copywriter (xanh lá)
     • Community                     │  (đọc CÙNG 3 Input: Communication
     • Conversion                    │   Playbook + Channel Playbook +
     • Retention                     │   Campaign Blueprint TRƯỚC khi viết)
  2. Selection Rules                 │
     • Campaign Objectives           ▼
     • Audience Behavior         Key message theo từng phase — [USER GATE]
     • Content Format
     • Budget & Resources
  3. Channel Mix
     • Key Channels
     • Supporting Channels
     • Channel Sequencing
     • Cross-channel Integration
  4. Best Practices
     • Hiệu suất kênh nội bộ
     • Industry Benchmarks
     • Lessons Learned

Campaign Blueprint (Input) ────► cả Planner & Copywriter
```

**Định nghĩa Key Hook (chị chốt):** Hoạt động **thu hút / tương tác chính** trong phase.
- Ví dụ minicamp mùa kỳ thi (phase teasing, quanh ngày biết điểm) → Key hook = **tuyến bài khoe điểm, nhả vía** (không phải kênh, không phải content pillar — là **hoạt động**).

**Nguyên tắc chọn channel (theo Channel Playbook + ví dụ chị đưa):**

| Ví dụ campaign / phase | Mục đích phase | Kênh chọn |
|-------------------------|----------------|-----------|
| Minicamp mùa kỳ thi — phase teasing | Tạo sự lo lắng (users tương tác với brand) | Kênh owned (kênh có TA xuất hiện tự nhiên, brand-controlled) |
| Workshop Xuyên đá — phase teasing | Tăng nhận diện workshop (đảm bảo số lượng tham gia tối thiểu) | Kênh partner (kênh lobby của partner để tiếp cận audience họ đang có) |

Rule chung: **Mục đích phase → chọn kênh đạt mục đích tốt nhất VÀ có sự xuất hiện của TA**. Kênh owned khi cần brand-controlled engagement; kênh partner/lobby khi cần tiếp cận audience mới nhanh.

### Stage 6 — Master Plan + Brief cho các bộ phận

```
Campaign Holder tổng hợp toàn bộ Stage 4-5 →

Master Plan (Output — trắng viền xanh, cần USER GATE)
   Khung theo Google Sheet template của campaign
   (workbook + tab khai trong config/campaign-workbook-registry.json)

   Cấu trúc từng Phase (Phase 1..n):
     • Timeline
     • Objective
     • Key message theo phase
     • Key Hook
     • Key Channels – Key actions
     • Supporting Channels – Supporting tactics
     • KPI
     • Rủi ro & Phương án dự phòng  ← BỔ SUNG (feedback chị)
                    │
                    ▼
             [USER GATE]
                    │
                    ▼
       Brief cho các bộ phận (Input — đề xuất)
         Contract khi giao việc BẮT BUỘC gồm:
           1. Input:
              • Campaign Context
              • Target Audience (Personas, Painpoint, Insight)
              • Masterplan
              • User journey ← BẮT BUỘC
              • Mục đích cần đạt được của TỪNG LEADER TẠI ĐIỂM CHẠM
                LEADER PHỤ TRÁCH ← BẮT BUỘC
                Ví dụ: "social cần tập trung vào reach/awareness,
                content hướng đến đối tượng xyz, phải truyền tải
                được message của phase abc"
           2. Requirements:
              • Leader đánh giá + đề xuất channel phù hợp
              • Định hướng triển khai trên từng kênh
```

**Rủi ro & Phương án dự phòng cho Master Plan (BỔ SUNG mới)** — mỗi Phase phải có 1 mục "Điều gì xảy ra cho thấy phase đó fail / toàn camp fail":

| Ví dụ campaign | Yếu tố quyết định fail |
|----------------|-------------------------|
| Camp rebranding | Post thông báo tạm biệt KHÔNG viral |
| Challenge UGC | Không có người tham gia |
| Camp ngày biết điểm kỳ thi | Tuyến bài chủ đề kỳ thi không đảm bảo reach |
| Camp chuyển đổi | Lỗi crash app → product & MKT phối hợp: nếu product update app thì tránh ngày sale (tăng rào cản thanh toán); nếu đăng bản mới lên store → tắt chuyển khoản (chỉ thanh toán qua thẻ, ảnh hưởng thị trường không quen dùng thẻ như VN/ID) |

Skill BẮT BUỘC hỏi chị/Campaign Holder điền cột "Rủi ro" cho từng phase khi build Master Plan.

### Stage 7 — 5 Leader fan-out song song → IMC Plan

```
Brief cho các bộ phận (Contract đầy đủ) → fan-out song song

  ┌─► social-media-leader ──► Social media plan (Đề xuất + KPI)
  │       • Đề xuất kênh social — Explain why
  │       • Content pillar
  │       • Calendar
  │       • KPI
  │
  ├─► ua-leader ────────────► UA Plan (Đề xuất + KPI)
  │       • Channel ads đề xuất — Explain why
  │       • Creative strategy
  │       • Budget
  │       • KPI
  │
  ├─► performance-leader ──► Performance Plan (Đề xuất + KPI)
  │       • Đề xuất kênh in-app message — Explain why
  │         (noti, banner, popup, paywall, email MKT)
  │       • KPI (tần suất, số lượng, vị trí hiển thị)
  │
  ├─► social-booking-specialist ──► Booking Plan (Đề xuất + KPI)
  │       • Đề xuất kênh booking — Explain why
  │       • Nội dung booking
  │       • Kế hoạch booking (số lượng, tiêu chí lựa chọn, thời gian)
  │       • KPI
  │       • Budget
  │
  └─► blank ────────────────► Plan trên kênh chưa có leader phụ trách
          • Pending nhưng sẵn sàng scaleable
                          │
                          ▼
               Campaign Holder tổng hợp
                          │
                          ▼
           IMC Plan — Output [USER GATE ← DUY NHẤT]
```

**LƯU Ý QUAN TRỌNG (chị sửa):** USER **KHÔNG duyệt từng plan riêng lẻ** của 5 leader. Chỉ có **1 USER GATE cuối** ở IMC Plan (sau khi Campaign Holder tổng hợp 5 plan). Nếu user reject/review IMC → skill trace ngược đến plan leader nào có vấn đề và yêu cầu leader đó sửa.

> **Cập nhật cấu trúc output IMC (rút từ vòng duyệt thật):** blueprint gốc ở trên mô tả IMC gộp đủ phase/ngân sách/rủi ro. Bản chạy thật mặc định chỉ dựng **lớp A — IMC Ý tưởng** (bối cảnh · câu chuyện · đối thủ cùng mùa · trong app · nguồn); timeline/KPI tuần/ngân sách/rủi ro là **lớp B**, chỉ dựng khi Leader yêu cầu. Hợp đồng đầy đủ: `references/imc-plan-structure.md`.

### Stage 8 — Checklist + KPI Tracking + Báo cáo vận hành

```
IMC Plan → Campaign Holder đề xuất song song 2 output:

  ┌─► Checklist — Output [USER GATE]
  │      • Tasklist
  │      • PIC (user điền)
  │      • Deadline (ước tính cho các task do user thực hiện)
  │
  └─► KPI Tracking — Output [USER GATE]
         • Phân bổ mục tiêu kinh doanh, mục tiêu MKT theo thị trường
         • Phân bổ mục tiêu truyền thông theo từng kênh của từng thị trường
         • Bảng KPI Tracking của TỪNG KÊNH ← BỔ SUNG (feedback chị)

              │
              ▼
     Báo cáo vận hành — Output [USER GATE]
     (daily report — chi tiết ở mục 8 dưới)
              │
              ▼
           USER
              │
      ┌───────┴────────┐
      ▼                ▼
  Accept đề xuất   Kích hoạt Back-up Plan
  và tiếp tục      (dùng nhánh Back-up đã dựng ở Stage 4)
  triển khai
```

---

## 3. Chi tiết Research theo LOẠI CAMPAIGN

Chị chốt 2 mode research theo loại campaign:

### Mode A — Campaign truyền thông TÍNH NĂNG

- **Research Leader ĐỌC KB** toàn bộ thông tin tính năng cần truyền thông (feature spec, USP, target user của feature, adjacent behavior in-app).
- Researcher 1-3 vẫn KHÔNG đọc KB (nếu chạy nhánh nghiên cứu painpoint) — chỉ Research Leader đọc để hiểu feature context.
- Output có thể tập trung vào **Segment users theo hành vi in-app** (ai đang dùng feature liên quan / ai chưa dùng).

### Mode B — Campaign truyền thông THƯƠNG HIỆU

- Research Leader ĐIỀU PHỐI Researcher 1-3 nghiên cứu TA dưới tiếp cận MKT (**nhân khẩu, tâm lý, hành vi**).
- **KHÔNG đọc KB** ở nhánh painpoint/driver/barrier — tránh bias theo brand-perception có sẵn.
- Có thể đề xuất **1–3 nhóm TA** phù hợp với campaign (không nhất thiết 1 nhóm duy nhất).

Skill BẮT BUỘC hỏi loại campaign (feature/brand/conversion/…) ở Stage 1 để chọn đúng mode research ở Stage 2.

---

## 4. Định nghĩa các khái niệm (chị chốt)

| Khái niệm | Định nghĩa |
|-----------|-----------|
| **Phase Objectives** | Mục tiêu mong muốn đạt được ở TỪNG PHASE (không phải mục tiêu tổng campaign) |
| **Customer journey theo từng phase** | Kỳ vọng về **tâm lý + hành vi** của users tại từng phase — user thấy gì, cảm gì, làm gì |
| **Key Hook** | Hoạt động **thu hút / tương tác chính** trong phase. Ví dụ: minicamp mùa kỳ thi, phase teasing → key hook = tuyến bài khoe điểm, nhả vía |
| **Back-up Plan** | Phương án dự phòng dựng dựa trên **campaign đã thành công trong quá khứ** có: (a) **cùng mục đích** + (b) **cùng Target Audience**. KHÔNG dựng Back-up từ giả thuyết chưa test |

---

## 5. USER GATE — luật chung

Tại mọi output trắng viền xanh, skill dừng lại và dùng `AskUserQuestion` với 3 option:

| Option | Hành động skill |
|--------|-----------------|
| **Approve** | Chuyển sang bước kế tiếp trong flow |
| **Review** | Nhận feedback text từ user → sửa output → hỏi lại |
| **Reject** | Skill đề xuất **phương án mới** (không phải sửa cùng phương án cũ) |

**Ngoại lệ Stage 7:** 5 plan leader KHÔNG duyệt riêng; chỉ IMC Plan có gate.

Với USER GATE ở stage cuối (Báo cáo vận hành), có thêm nhánh:
- **Accept đề xuất và tiếp tục triển khai** → campaign đi vào vận hành thực tế.
- **Kích hoạt Back-up Plan** → dùng nhánh Back-up Plan đã dựng ở Stage 4.

**Icon avatar 🔴 KHÔNG PHẢI USER GATE** — đó là ghi chú/comment chị AnhBTN để lại trong Canva.

---

## 6. Back-up Plan (nhánh phụ)

Sinh ra ở **Stage 4 — Campaign Blueprint đề xuất**, song song với việc chạy tiếp Planner.

**Nguyên tắc dựng Back-up (chị chốt):** Dựa trên **campaign đã thành công trong quá khứ** có:
- Cùng mục đích với campaign hiện tại.
- Cùng Target Audience với campaign hiện tại.

Skill phải tra KB `Reports/Campaigns/` + `knowledge-base/` tìm campaign lịch sử match 2 tiêu chí trên, rồi refactor thành Back-up Plan cho campaign hiện tại.

**Bổ sung nguyên tắc test giả thuyết** (ghi chú riêng của chị trong Canva):
- Data yếu → phân bổ nguồn lực **vừa phải**, KHÔNG scale camp lớn.
- Test giả thuyết trước bằng: (a) research có sẵn — đã ai phát hiện chưa, hoặc (b) tự kiểm tra — khảo sát/phỏng vấn (quy mô lớn) hoặc post social/ads nhỏ (quy mô nhỏ).
- Phân biệt data support **mạnh** vs **yếu**.

---

## 7. Master Plan — khung Google Sheet

Nguồn: Google Sheet template Master Plan của campaign — workbook + tab Master Plan khai trong [`config/campaign-workbook-registry.json`](../../../config/campaign-workbook-registry.json) (khoá `master_plan_schema_source`). Skill đọc id/gid từ đó, không nhúng cứng trong spec hay trong SKILL.

Skill sẽ pull schema (tên cột, structure) về `.claude/skills/campaign-holder/references/master-plan-template.md` để sinh output đúng khung. **Trước khi pull phải XIN PHÉP chủ sheet** — skill dùng `AskUserQuestion`, chưa có confirm thì KHÔNG mở sheet. Hai đường lấy khung khác nhau ở chỗ AI có được đọc sheet hay không:

- **(a) Skill tự pull:** chủ sheet cấp quyền xem cho email service account Workspace (khai trong `config/credentials-registry.md`) → skill pull khung qua Google Workspace MCP. Khung luôn khớp sheet gốc, sheet đổi thì pull lại được.
- **(b) Người vận hành export tay:** chủ sheet chỉ share cho account vận hành của team (KHÔNG cấp quyền cho service account) → người đó export khung ra rồi skill dựng lại từ bản export. Sheet giữ kín với AI, nhưng khung đổi thì phải export lại tay.

Mỗi Phase trong Master Plan gồm 8 cột (không phải 7 như v1):
1. Timeline
2. Objective
3. Key message theo phase
4. Key Hook
5. Key Channels – Key actions
6. Supporting Channels – Supporting tactics
7. KPI
8. **Rủi ro & Phương án dự phòng** ← BỔ SUNG

---

## 8. KPI Tracking — cấu trúc chi tiết

**Output KPI Tracking phải bao gồm:**

1. **Bảng phân bổ mục tiêu theo THỊ TRƯỜNG** — dựa trên data quá khứ, tỉ trọng đóng góp doanh thu/user của từng thị trường.
2. **Bảng phân bổ mục tiêu truyền thông theo KÊNH × THỊ TRƯỜNG** — tỉ trọng đóng góp, key vs supporting, hiệu suất từng kênh.
3. **Bảng KPI tracking chi tiết TỪNG KÊNH** ← BỔ SUNG (feedback chị) — mục tiêu daily/weekly per kênh, KPI check daily.

**Ví dụ phân bổ mục tiêu (chị đưa):**

**Ví dụ 1 — Camp 3 thị trường:**
- Mục tiêu kinh doanh: 1 tỷ.
- Kiểm tra data quá khứ → tỉ trọng đóng góp: VN 30% / JP 60% / ID 10%.
- Phân bổ: VN 300M / JP 600M / ID 100M.

**Ví dụ 2 — Camp đa kênh:**
- Mục tiêu tiếp cận: 1M.
- Kênh: owned (FB, IG) / seeding / booking.
- Xác định tỉ trọng đóng góp từng kênh + key vs supporting + hiệu suất từng kênh → phân bổ KPI cho từng kênh.

---

## 9. Báo cáo vận hành — cấu trúc daily

**Workflow báo cáo daily:**

```
Mỗi leader tự đánh giá + đề xuất
        │
        ▼
Campaign Holder tổng hợp thành report
        │
        ▼
User check LOGIC của báo cáo — [USER GATE]
        │
        ▼
Campaign Holder đề xuất next step
        │
        ▼
User check đề xuất — [USER GATE]
```

**Cấu trúc báo cáo daily:**

| Phần | Nội dung |
|------|---------|
| **Số** | Các chỉ số theo mục tiêu (từng thị trường × kênh, theo KPI Tracking đã set) |
| **Action** | Hiệu quả của từng kênh — kênh nào đang đạt / chưa đạt mục tiêu, tỉ trọng đóng góp vào mục tiêu chung |
| **Đề xuất leader** | Mỗi leader tự đánh giá kênh của mình + đề xuất điều chỉnh |
| **Next step (CH)** | Campaign Holder tổng hợp đề xuất tổng thể sau khi thấy toàn cảnh |

---

## 10. Mapping với 2 skill hiện có

| Skill hiện có (git untracked) | Vai trò trong campaign-holder | Đề xuất |
|--------------|--------------------------------|---------|
| `campaign-kpi-tree` | Stage 8 — KPI Tracking (phân bổ mục tiêu theo thị trường × kênh) | **Sub-skill** — campaign-holder gọi tại Stage 8 |
| `message-architecture` | Stage 3-5 — Key Message + Key Message theo phase | **Sub-skill** — copywriter dùng framework này |
| `social-campaign-holder` | Bao trùm hẹp hơn (chỉ social) | **Deprecate hoặc rename** thành `social-only-campaign` để tránh nhầm |

---

## 11. Điểm cần chị confirm trước khi build

1. **Flow B (Researcher 4 External + Researcher 5 Internal)** — em coi là mode phụ khi user chưa có Campaign Goals cụ thể (thâm nhập thị trường mới). Đúng ý chị?
2. **`planner`** — tạo skill mới hay reuse `strategic-consultant`?
3. **`research-leader`** — tạo skill mới hay reuse `researcher` hiện có?
4. **5 leader ở Stage 7** — em sẽ gọi các skill hiện có (`social-media-leader`, `ua-leader`, `performance-leader`, `social-booking-specialist`). Cần thêm skill nào không?
5. **Master Plan Google Sheet** — chị chốt đường nào ở §7: (a) cấp quyền xem cho email service account Workspace để em tự pull khung qua MCP, hay (b) chị share cho account vận hành của team rồi người đó export khung ra tay (sheet không mở cho AI)?
6. **KB tra Back-up Plan** — chị đã có folder chuẩn nào lưu campaign lịch sử để em query không? (`Reports/Campaigns/` hiện có gì?)

---

## 12. Sau khi chị duyệt spec này

Bước tiếp em sẽ:
1. Dựng `.claude/skills/campaign-holder/SKILL.md` (description ≤900 char, trigger phrase, hard rules, workflow references).
2. Dựng `references/` — flow-detail.md (spec này), master-plan-template.md, communication-playbook.md, channel-playbook.md, back-up-plan-rules.md, kpi-tracking-template.md, daily-report-template.md.
3. Dựng `agents/` cho các sub-role nếu cần (research-leader, researcher-1..3, planner).
4. Dựng workflow `.claude/workflows/campaign-holder-*.js` cho các đoạn fan-out (research-fanout, leader-fanout).
5. Test end-to-end với 1 campaign mẫu (đề xuất: minicamp mùa kỳ thi hoặc campaign rebranding — chị chọn).
