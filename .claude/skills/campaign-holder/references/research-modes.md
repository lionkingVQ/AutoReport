# Research Modes — Chọn mode research theo loại campaign

> Reference cho `campaign-holder` Stage 2 — chọn mode gọi `researcher` (Research Leader role) dựa trên Loại campaign xác định ở Stage 1.

---

## Nguyên tắc quan trọng: Anti-bias khi research painpoint

**TUYỆT ĐỐI KHÔNG đọc KB khi nghiên cứu painpoint thực sự của users.**

Lý do: KB `knowledge-base/insights/{market}.md` chứa insight đã có (từ research trước, từ brand team, từ social media specialist). Nếu researcher đọc KB trước khi nghiên cứu → sẽ **bias theo insight có sẵn**, không tìm ra painpoint mới. Insight có sẵn có thể đã stale hoặc chỉ đúng cho segment cũ.

**Khi nào ĐƯỢC đọc KB:**
- Nghiên cứu **hành vi in-app** (retention, funnel, feature usage) — data-driven, KB là nguồn dữ liệu hợp lệ.
- Nghiên cứu **feature spec** (Camp truyền thông tính năng) — cần hiểu feature làm gì, target ai, USP là gì.
- Nghiên cứu **market intelligence** (competitor, market size, ecosystem info) — external, không phải painpoint user.

**Khi nào KHÔNG được đọc KB:**
- Nghiên cứu **painpoint / driver / barrier** — cần fresh eye.
- Nghiên cứu **psychographic / motivation** — cần primary research (interview / survey / review data).
- Nghiên cứu **cultural insight** cho market mới — cần external research (secondary + primary), KHÔNG đọc KB Mazii đã ghi.

---

## Rule alignment Campaign Context — BẮT BUỘC check MỖI Driver/Barrier trace về campaign purpose

**Bối cảnh sự cố:** Workflow gen Persona 2 (Hùng SSW/TITP) + Persona 3 (Linh BrSE/IT) đưa driver/barrier daily workplace (OCR biển hiệu, khẩu lệnh nhà máy, luyện nói phỏng vấn SSW-2, business Japanese/keigo daily, IT jargon, ChatGPT dịch mail công ty daily, Textbook Minna không match workplace) — TRỘN với JLPT test prep context. Kết quả: driver/barrier không align campaign JLPT T12/2026 (campaign về CHỨNG CHỈ, không phải daily workplace communication).

**Rule alignment (áp cho MỌI Persona gen ra):**

1. **Mỗi Driver/Barrier PHẢI trace về campaign purpose:**
   - Campaign = **JLPT test prep** → Driver/Barrier phải là: mock test, Sổ tay tag JLPT level, kanji/từ vựng ôn JLPT, ngữ pháp JLPT bunpou, sự an tâm pre-exam, ROI cert cho visa/lương/thăng tiến, competitive threat Migii JLPT
   - Campaign = **feature promotion** → Driver/Barrier phải là: adoption gap feature đó, discovery barrier, use case matching feature, competitive threat cho use case đó
   - Campaign = **brand campaign** → Driver/Barrier phải là: brand awareness, positioning, emotional connection, values alignment
   - Campaign = **conversion sale** → Driver/Barrier phải là: WTP, offer, payment friction, decision moment

2. **Daily workplace / adjacent use cases KHÔNG PHẢI campaign driver** (trừ khi campaign purpose = daily use case đó):
   - Nếu campaign JLPT test prep → OCR biển hiệu nhà máy, business Japanese daily, keigo meeting = **adjacent use cases** (lý do user đã cài app), KHÔNG driver
   - Move sang section riêng "Adjacent use cases (why they installed originally)" ở cuối Driver — không mix

3. **Test alignment cho mỗi Driver/Barrier:** trước khi ghi, hỏi câu: *"Nếu campaign purpose thay đổi (vd JLPT test prep → daily workplace training), driver/barrier này có thay đổi không?"*
   - Có thay đổi → **align OK** (context-specific)
   - Không thay đổi → **misalign** (đây là driver chung cho việc dùng Mazii, không campaign-specific — cân nhắc move sang adjacent hoặc bỏ)

4. **Workflow prompt BẮT BUỘC có `campaign_context_alignment` check:**
   - Field output schema: `campaign_context_alignment: true/false` per driver/barrier
   - Nếu false → move sang adjacent section hoặc bỏ
   - Prompt include: "Rule alignment: mỗi Driver/Barrier phải trace về campaign purpose {X}. Daily workplace / adjacent use cases KHÔNG campaign driver — move sang 'Adjacent use cases' section riêng."

5. **Painpoint trace ngược Driver + Barrier ĐÃ ALIGN:** không giữ painpoint có nguồn từ daily workplace nếu campaign = JLPT test prep.

**Ví dụ áp dụng — Minicamp JLPT T12/2026 (fix v4):**
- ✅ Driver: Thi thử JLPT N3/N2 (align — campaign về JLPT cert)
- ✅ Driver: Ngữ pháp JLPT bunpou (align)
- ❌ Driver cũ: OCR biển hiệu nhà máy → **move sang Adjacent** (không JLPT test prep)
- ❌ Driver cũ: Luyện nói AI phỏng vấn SSW-2 → **move sang Adjacent** (daily workplace)
- ❌ Barrier cũ: ChatGPT dịch mail công ty daily → **move sang Adjacent** (daily workplace, không cản JLPT prep)
- ❌ Barrier cũ: App Minna không match workplace → **move sang Adjacent** (daily workplace)

---

## Rule cho workflow prompt — BẮT BUỘC limit KB scope explicit

**Bối cảnh sự cố:** Workflow rewrite personas T10/2026 (wy3rvwyn6) instruct agent đọc `knowledge-base/insights/vn.md` mà KHÔNG limit scope. Đây là vi phạm rule anti-bias ở LEVEL INSTRUCTION — dù output cuối chỉ pull competitor intelligence (không pull painpoint), risk agent bị bias vẫn có.

**Rule khi viết workflow prompt sinh personas / painpoint / driver / barrier:**

1. **KHÔNG list `knowledge-base/insights/{market}.md` như source generic** ("VN market insights"). Ngôn ngữ này khiến agent tự do đọc cả file, gồm painpoint section.

2. **NẾU thực sự cần KB cho competitor/market intelligence** — phải chỉ định rõ **FILE + SECTION**:
   ```
   ✅ ĐÚNG: "knowledge-base/insights/vn.md — CHỈ đọc section competitor/ecosystem/market intelligence (vd sở hữu/quan hệ với đối thủ trực tiếp, cross-promo cross-app). TUYỆT ĐỐI KHÔNG đọc section painpoint/psychographic/driver-barrier"
   
   ❌ SAI:  "knowledge-base/insights/vn.md (VN market insights)"
   ```
   Danh sách đối thủ trực tiếp per market (kèm feature-parity) nằm ở `knowledge-base/vertical/competitors.md` — con trỏ này dành cho **người viết prompt** tra trước khi soạn, KHÔNG dán vào prompt agent.

3. **NẾU nghi ngờ scope cần đọc bao trùm cả painpoint** → loại KB khỏi sources hoàn toàn, chỉ dùng primary research + Reports/Research/.

4. **Prompt phải include câu chỉ thị anti-bias explicit:**
   ```
   Rule anti-bias: Painpoint/driver/barrier/psychographic phải trace về primary source (interview N=7 VN, survey N=173, external research). KHÔNG derive từ knowledge-base/insights/*.md. Nếu cần cross-check ecosystem info (đối thủ trực tiếp: sở hữu/quan hệ, cross-promo cross-app) — chỉ đọc section market intelligence, KHÔNG painpoint section.
   ```

5. **Output schema phải có field `bias_check`:**
   - Mode B agent output: `anti_bias_confirmed: true/false` + list painpoint sources (phải là primary, không KB path)
   - Audit workflow output: `kb_sections_read: [list section names]` để verify không đọc painpoint

**Nguyên tắc gốc:** Rule anti-bias apply cho MỌI workflow chạm painpoint/personas, không riêng workflow research-fanout gốc. Audit/rewrite/fix workflow đều phải tuân.

---

## Mode A — Campaign truyền thông TÍNH NĂNG

**Kích hoạt khi:** Loại campaign (Stage 1) = "feature launch" / "feature promo" / "product update".

**Research Leader (`researcher` skill) làm gì:**
1. ĐỌC KB feature spec: `knowledge-base/product/{feature}.md` (nếu có) hoặc `references/product-info/`.
2. ĐỌC KB behavior in-app: `knowledge-base/insights/{market}.md` **CHỈ phần hành vi in-app** (retention, funnel, feature adjacent usage). KHÔNG đọc phần painpoint tự khai.
3. Segment users theo hành vi in-app:
   - Ai đang dùng feature liên quan (adjacent feature)?
   - Ai chưa dùng nhưng thuộc segment target (retention D7+ / paid user / …)?
   - Ai đã từng dùng feature này (nếu là re-launch) và bỏ?
4. Đề xuất painpoint suy ra từ hành vi in-app (KHÔNG phải painpoint tự khai). Ví dụ: "Users retention D30+ ít dùng feature dictionary translate câu dài → có thể do speed hoặc do UX phức tạp → painpoint 'cần translate nhanh & không cần nhập nhiều'".

**Output:**
- Segment users mục tiêu (1-2 nhóm)
- Painpoint suy ra từ behavior
- Feature-fit hypothesis (feature giải quyết painpoint nào cho segment nào)

**Không cần chạy Researcher 1-3** nếu feature đã có TA rõ ràng trong KB và campaign chỉ nhắm tới segment cũ.

---

## Mode B — Campaign truyền thông THƯƠNG HIỆU (hoặc conversion, seasonal, community, re-engagement)

**Kích hoạt khi:** Loại campaign = "brand campaign" / "conversion sale" / "seasonal" / "community" / "re-engagement".

**Research Leader điều phối 3 researcher-mode:**

### Researcher 1 — Demographic
Chạy trước (nền tảng cho R2/R3 phân khúc). KHÔNG đọc KB.

Output 5 trường:
- Độ tuổi
- Nghề nghiệp
- Thu nhập
- Vị trí địa lý
- Trình độ tiếng Nhật (JLPT N5 → N1 hoặc "chưa học")

Data source: external research (secondary: GA4 demographic, ASO store analytics, market report công khai) + inference từ user behavior (in-app).

### Researcher 2 — Psychographic & Behavioral (chạy sau R1)
KHÔNG đọc KB. Data source: primary (review data, forum, social listening) + secondary (research report).

**Psychographic:**
- Sở thích & thú vui
- Giá trị & niềm tin
- Lối sống
- Thái độ (với việc học, với brand, với công nghệ)
- Chủ đề quan tâm

**Behavioral:**
- Thói quen mua sắm (customer journey, thời điểm mua app)
- Tần suất sử dụng app
- Kênh truyền thông yêu thích

### Researcher 3 — Driver & Barrier (chạy sau R1, song song R2)
KHÔNG đọc KB. Data source: primary (interview, review), inference từ purchase behavior.

**Driver** (yếu tố thúc đẩy mua app):
- Functional benefit (chức năng giải quyết vấn đề gì)
- Emotional benefit (cảm xúc gì khi dùng)
- Personal core values (giá trị cá nhân được thoả mãn)

**Barrier** (yếu tố cản trở):
- Chi phí
- Thông tin (không biết app / không biết dùng)
- Chất lượng (không tin app)
- Xã hội văn hóa (định kiến, taboo)
- Khác (kỹ thuật, thời gian, …)

### Research Leader tổng hợp
Gộp output R1 + R2 + R3 thành **Target Audience Personas**. Có thể đề xuất **1–3 nhóm TA** phù hợp campaign (không nhất thiết 1 nhóm duy nhất — 1 campaign có thể nhắm 2-3 nhóm với message tailored).

---

## Mode C — Market Entry (dựng sẵn, chưa build)

**Kích hoạt khi:** Loại campaign = "market entry" + user chưa có Campaign Goals cụ thể ở Stage 1.

**Trạng thái hiện tại:** ĐÃ ĐĂNG KÝ nhưng CHƯA BUILD.

**Kế hoạch tương lai (v2):**
- **Researcher 4 — External Research** (Market + Consumer + Competitor):
  - Market: size, growth rate, trend, seasonality, category dynamics (giá / AI / community / content), PEST macro
  - Consumer: demographic, psychographic, behavior, needs, painpoints, JTBD, driver & barrier
  - Competitor: direct + indirect competitors, positioning, messaging, content strategy, campaign analysis, white space
- **Researcher 5 — Internal Research** (từ KB):
  - Product: USP, feature, roadmap
  - Users analytics: retention, conversion, funnel
  - Brand: positioning, voice, guideline
- **Key Findings** (Market opportunities/threats + Consumer insight/personas + Competitor advantage/white space + Internal constraints/opportunities) → sinh **Campaign Goals + Objectives** ngược lên Stage 1.

**Xử lý hiện tại (Mode C chưa build):**
Skill dùng `AskUserQuestion` báo:
> "Mode C (market entry) đã đăng ký nhưng chưa build. Chị muốn:
> (a) Chuyển sang Mode B với goals mặc định em đề xuất (dựa trên baseline installed base ở market này nếu có)
> (b) Chờ Mode C build (skill dừng chờ)"

---

## Cách gọi researcher từ campaign-holder

```
Skill campaign-holder → workflow `.claude/workflows/campaign-holder-research-fanout.js`
                          │
                          ▼
                    Detect Loại campaign từ Stage 1
                          │
              ┌───────────┼────────────┐
              ▼           ▼            ▼
           Mode A     Mode B       Mode C
              │           │            │
              ▼           ▼            ▼
        1 agent call  3 agent call  Not implemented
        (researcher   (researcher    → AskUserQuestion
        đọc KB        chạy R1 trước,   fallback
        feature)     R2+R3 song song
                     KHÔNG đọc KB)
```

Chi tiết workflow: `.claude/workflows/campaign-holder-research-fanout.js`.
