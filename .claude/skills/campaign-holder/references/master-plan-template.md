# Master Plan Template — Khung 8 cột theo Google Sheet

> Reference cho `campaign-holder` Stage 6.1 — schema Master Plan skill dùng khi build campaign mới.
>
> **Nguồn khung:** [Google Sheet template chị AnhBTN](https://docs.google.com/spreadsheets/d/1XNYb2dDpMYmJeBTbsiDwrk1vDQSJNHyatvdwcgjyNCY/edit?gid=1785199690#gid=1785199690).
>
> **Quy tắc:** Skill CHỈ lấy khung (schema cột). Mỗi campaign mới → điền vào **1 sheet Google mới** (skill KHÔNG edit sheet template gốc). Song song với sheet, skill tạo bản Markdown parallel ở `projects/{campaign-slug}/master-plan.md`.

---

## Schema 8 cột per phase

Mỗi Phase trong Master Plan có 8 cột (từ Canva flow + feedback chị bổ sung cột 8):

| # | Cột | Nội dung | Ai điền |
|---|------|---------|---------|
| 1 | **Timeline** | Ngày bắt đầu — ngày kết thúc phase (DD/MM/YYYY - DD/MM/YYYY) | Campaign Holder (từ Stage 4.1a Phasing) |
| 2 | **Objective** | Mục tiêu MONG MUỐN đạt được của phase (từ Phase Objectives Stage 4.1b). Format: động từ + object + số | Campaign Holder |
| 3 | **Key message theo phase** | Message chính phase này truyền tải (từ Stage 5.2 copywriter) | Copywriter đề xuất, Campaign Holder tổng hợp |
| 4 | **Key Hook** | Hoạt động thu hút / tương tác chính của phase (từ Stage 5.1a) | Campaign Holder (Planner-role) |
| 5 | **Key Channels – Key actions** | Kênh chính + hành động cụ thể trên mỗi kênh (từ Stage 5.1b, framework 6 bước) | Campaign Holder |
| 6 | **Supporting Channels – Supporting tactics** | Kênh phụ + tactics amplify (từ Stage 5.1c) | Campaign Holder |
| 7 | **KPI** | KPI của phase (không phải campaign) — từ Phase Objective + KPI Tracking Stage 8 | Campaign Holder |
| 8 | **Rủi ro & Phương án dự phòng** | Điều gì xảy ra cho thấy phase này FAIL / toàn camp FAIL? + Phương án backup nếu fail | Campaign Holder (BẮT BUỘC — hỏi user điền nếu skill không suy ra được) |

---

## Cách điền cột 8 — Rủi ro & Phương án dự phòng

Đây là cột **BỔ SUNG** so với Canva gốc — feedback chị AnhBTN. Không được để trống.

**Câu hỏi bắt buộc trả lời cho mỗi phase:**

> "Điều gì xảy ra ở phase này cho thấy TOÀN CAMP fail?"

Ví dụ (từ chị AnhBTN):

| Loại campaign | Yếu tố quyết định fail |
|---------------|-------------------------|
| Camp rebranding | Post thông báo tạm biệt KHÔNG viral (fail early signal ở phase teasing) |
| Challenge UGC | KHÔNG có người tham gia (fail ở phase kick-off, ngày 1-3) |
| Camp công bố kết quả kỳ thi | Tuyến bài theo mùa vụ kỳ thi KHÔNG đảm bảo reach (fail ở phase teasing → phase booming) |
| Camp chuyển đổi (sale) | Lỗi crash app → paywall broken → payment failed. Cần Product & MKT phối hợp: nếu Product update app → tránh ngày sale (crash risk cao); nếu đăng bản mới lên store → tắt chuyển khoản chờ store duyệt, chỉ thanh toán qua thẻ (ảnh hưởng thị trường không quen dùng thẻ như VN/ID) |

**Format cột 8:**
```
Rủi ro:
  - [Rủi ro 1: cụ thể, có thể quan sát được]
  - [Rủi ro 2]
Phương án dự phòng:
  - Nếu [rủi ro 1] xảy ra → [action]
  - Nếu [rủi ro 2] xảy ra → [action]
Signal sớm:
  - Đo bằng chỉ số [X] trong ngày [N] đầu phase
```

**Skill BẮT BUỘC hỏi user điền cột 8** nếu không có Back-up Plan Stage 4.3 tham chiếu được. Không được để trống hoặc "TBD".

---

## Bản Markdown parallel — Template

File `projects/{campaign-slug}/master-plan.md`:

```markdown
# Master Plan — [Campaign Name]

> **Sheet:** [link Google Sheet mới cho campaign này]
> **Campaign:** [Campaign Name]
> **Period:** DD/MM/YYYY - DD/MM/YYYY
> **Markets:** [VN / JP / TW / ID / …]
> **Yêu cầu bởi:** [Vị trí - Tên]
> **Approved date:** DD/MM/YYYY

---

## Executive Summary
- Mục đích campaign: [từ Stage 1]
- Big Idea: [từ Stage 3]
- Key Message: [từ Stage 3]
- Số phase: N
- Budget tổng: X VND
- KPI tổng: [primary business objective]

---

## Phase 1 — [Tên phase]

| Cột | Nội dung |
|-----|---------|
| 1. Timeline | DD/MM - DD/MM |
| 2. Objective | [action verb + object + số] |
| 3. Key message | [message phase 1] |
| 4. Key Hook | [hoạt động chính] |
| 5. Key Channels – Key actions | Kênh 1 (action) / Kênh 2 (action) / … |
| 6. Supporting Channels – Supporting tactics | Kênh 3 (tactic) / Kênh 4 (tactic) / … |
| 7. KPI | Chỉ số 1: target / Chỉ số 2: target |
| 8. Rủi ro & Phương án dự phòng | Rủi ro: … / Phương án: … / Signal sớm: … |

## Phase 2 — [Tên phase]
[same 8-column format]

## Phase n — [Tên phase]
[same 8-column format]

---

## Cross-Phase Notes
- Dependencies giữa các phase (phase 2 chỉ chạy nếu phase 1 đạt X)
- Handoff giữa các phase (message evolution, hook evolution)

---

## Back-up Plan Reference
Link → `back-up-plan.md` trong cùng project folder
```

---

## Việc tạo sheet Google mới cho từng campaign

Skill KHÔNG tự tạo sheet Google (cần workspace MCP + user permission). Skill hỏi user:
- Chị đã tạo sheet mới cho campaign này chưa? (Yes → paste link vào Master Plan header / No → tạo trước rồi paste)
- Skill CHỈ đảm bảo bản Markdown parallel đầy đủ 8 cột.

Nếu tương lai workspace MCP có tool `sheets_create_from_template` → skill có thể auto-copy template sheet gốc thành sheet mới cho campaign. Hiện tại: manual.
