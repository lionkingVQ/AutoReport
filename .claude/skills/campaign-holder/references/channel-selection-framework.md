# Channel Selection Framework — 6 bước phân tích chọn kênh

> Reference cho `campaign-holder` Stage 5.1 — thay 2 ví dụ hardcode (Minicamp JLPT / Workshop Xuyên đá) bằng framework phân tích lặp lại được cho mọi campaign.
>
> Đọc CÙNG với `channel-playbook.md`. Playbook = kiến thức, framework = quy trình áp dụng.

---

## Nguyên tắc

Chọn kênh KHÔNG dựa vào ví dụ có sẵn hay "thường ta dùng kênh này". Chạy 6 bước phân tích **cho MỖI phase** riêng biệt, output Key + Supporting channels **kèm Explain why trace được về 6 bước**.

Nếu Explain why chỉ là "vì historical hiệu quả" hoặc "vì kênh mạnh" → chưa qua framework. Phải trace ngược đến objective + audience + format + reach mode + budget + benchmark.

---

## 6 Bước

### Bước 1 — Phase Objective Decomposition
**Câu hỏi:** Objective của phase này là gì? User cần cảm/nghĩ/làm gì sau phase?

Phân giải objective thành 1 trong 6 Channel Role (từ `channel-playbook.md` mục 1):
- Reach — chạm nhiều mắt
- Education — dạy user hiểu / dùng
- Engagement — tương tác 2 chiều
- Community — xây bond
- Conversion — chuyển đổi hành động
- Retention — giữ quay lại

Nếu 1 phase có 2 role → chấp nhận, nhưng phải xác định role primary vs secondary.

**Ví dụ:** Phase teasing của campaign feature launch → primary = Reach (broad awareness feature exists), secondary = Engagement (user tương tác với brand, tạo sự tò mò).

---

### Bước 2 — TA Presence Mapping
**Câu hỏi:** TA (từ Personas Stage 2) đang tập trung ở kênh nào?

Data source:
- Persona R2 Behavioral output — "Kênh truyền thông yêu thích"
- KB `knowledge-base/insights/{market}.md` — phần media consumption per segment
- Lịch sử của sản phẩm: kênh nào đã reach TA này hiệu quả trong past campaigns cùng segment — đọc `knowledge-base/strategy/channel-evolution-lessons.md` + `Reports/Campaigns/`

**Rule:** Kênh không có TA xuất hiện tự nhiên → **LOẠI**, không dùng bất kể budget hay format.

**Ví dụ:** TA = học sinh 16-22 tuổi VN chuẩn bị JLPT. TA presence:
- TikTok: cao (85% dùng daily)
- FB: trung bình (60% dùng, giảm dần)
- YouTube: cao cho long-form (learning content)
- X (Twitter): thấp (5%)
→ Loại X. Shortlist: TikTok / FB / YouTube.

---

### Bước 3 — Message-Format Fit
**Câu hỏi:** Key message + Key Hook của phase cần format gì?

Format options:
- Long-form (>2 phút) — video / blog / podcast
- Short-form video — reel / tiktok / shorts (15-60s)
- Static + caption — feed post
- Interactive — poll / quiz / minigame
- Live — livestream
- Text-heavy — thread / carousel
- Audio-only — podcast / voice message

Match format với capability của mỗi kênh trong shortlist Bước 2.

**Rule:** Kênh không hỗ trợ format phù hợp → **rớt xuống supporting** (dùng cho amplify, không phải key), hoặc loại nếu format quan trọng.

**Ví dụ tiếp:** Key Hook phase teasing = "tuyến bài khoe điểm JLPT của mentor" (video ngắn, storytelling first-person).
- TikTok: format khớp 100% (short-form video, storytelling native)
- FB: khớp 70% (video 60s work, nhưng ER thấp hơn)
- YouTube: khớp 60% (short-form OK, nhưng ecosystem nghiêng long-form)
→ TikTok = key candidate; FB + YouTube = supporting.

---

### Bước 4 — Reach Mode Selection
**Câu hỏi:** Phase này cần reach organic / earned / paid / borrowed?

- **Organic (owned):** Brand-controlled, không tốn budget ads, giới hạn bởi follower có sẵn. Phù hợp khi brand có audience owned lớn + không urgent scale.
- **Earned (viral / PR):** Không control được, tốn ít nếu content viral thật. Rủi ro cao (không predict được).
- **Paid (ads / boost):** Scale nhanh, control audience, tốn budget. Phù hợp Reach + Conversion phase khẩn.
- **Borrowed (partner / KOL / lobby / community bên khác):** Tiếp cận audience của partner, trust chuyển giao. Phù hợp khi TA khó reach organic + brand chưa có trust ở segment mới.

Quyết định dựa trên:
- **Urgency phase** — phase khẩn (peak sale, launch day) → nghiêng paid + borrowed.
- **Trust required** — cần trust cao (rebranding, sensitive topic) → nghiêng earned + borrowed (đáng tin hơn brand tự nói).
- **Audience-owned by ai** — nếu TA đã ở owned channel → organic first; nếu ở partner channel → borrowed.

**Ví dụ tiếp:** Phase teasing JLPT — urgency thấp (còn 6 tuần đến JLPT), trust cần cao (student trust mentor thật hơn brand), TA owned by brand (FB Page + TikTok của sản phẩm có follower JLPT-focused).
→ Reach mode: **Organic (owned) primary + Borrowed (KOL micro mentor)** secondary. Không dùng paid ads phase này.

---

### Bước 5 — Budget & Resource Feasibility
**Câu hỏi:** Kênh feasible với budget campaign + capacity team trong timeframe không?

Check:
- Ngân sách đủ chạy kênh đó **đủ lâu** để build data + optimization? (paid ads dưới 7 ngày thường không đủ để algorithm học)
- Team có capacity produce content native cho kênh đó? (TikTok cần dedicated creator, không dùng lại content FB)
- Lead time đủ? (KOL macro cần ≥3 tuần booking; production video 60s cần ≥1 tuần)

**Rule:** Kênh không feasible → rớt xuống supporting hoặc bỏ. KHÔNG cố "chọn kênh hay nhưng chạy nửa vời" — dilute effect, không phase objective nào đạt.

**Ví dụ tiếp:** Phase teasing JLPT, budget 50M, team có 1 content creator TikTok, timeline 2 tuần.
- TikTok organic: feasible (owned + content creator có sẵn)
- FB organic: feasible (post lại content TikTok + adaptation caption)
- YouTube long-form: KHÔNG feasible (cần scriptwriter + edit long-form, không có capacity trong 2 tuần)
- KOL micro borrowed: feasible nếu book trong 1-2 tuần (5-10 KOL nhỏ, budget ~20M)
→ Final: TikTok owned + FB supporting + KOL micro borrowed. Bỏ YouTube.

---

### Bước 6 — Historical Performance Benchmark
**Câu hỏi:** Sản phẩm đã chạy kênh này với phase objective tương tự chưa? Hiệu suất ra sao?

Data source:
- `channel-playbook.md` mục 4.1 (Hiệu suất kênh của sản phẩm — trỏ tiếp sang `knowledge-base/` + `Reports/`)
- Reports/Social/{market}/, Reports/UA/, Reports/ASO/
- `Reports/Campaigns/**` — campaign lịch sử cùng archetype

Đánh giá:
- **Kênh đã chạy tốt** cho objective + segment tương tự → confidence cao, commit budget đủ.
- **Kênh chưa chạy** hoặc chạy kém → flag "cần test nhỏ trước khi commit lớn" (aligned với nguyên tắc Back-up Plan: data yếu → phân bổ nguồn lực vừa phải).
- **Kênh có thay đổi thuật toán / trend gần đây** → discount historical, chấp nhận uncertainty.

**Ví dụ tiếp** — tiếp tục case giả định ở `channel-selection-cases.md` Case 1, **số trong ví dụ là số minh hoạ, không phải benchmark**. Dải hiệu suất thật của kênh đọc từ `Reports/Campaigns/` + `Reports/Social/` lúc chạy:
- TikTok owned: chưa có campaign JLPT-focused chuyên biệt → flag test nhỏ trước, chạy **5-10 content thử 1 tuần** rồi mới scale.
- FB Page owned: đã chạy 3 camp JLPT ở các kỳ trước, reach organic mỗi phase nằm trong dải historical của kênh (dải thật lấy từ `Reports/Social/{market}/` của các kỳ đó) → confidence cao, commit budget đủ.
- KOL micro mentor JLPT: 2 KOL đã book kỳ trước, **ER 8-12%**, conversion trung bình → confidence trung bình, **book 5-7 KOL để hedge**.

---

## Output cuối 6 bước

Bảng ranking cho MỖI phase:

| Kênh | Role primary | TA presence | Format fit | Reach mode | Feasibility | Historical | Verdict | Explain why |
|------|--------------|-------------|-----------|-----------|-------------|-----------|---------|-------------|
| TikTok owned | Reach | Cao | 100% | Organic | Feasible | Test nhỏ trước | **Key** | Owned + TA cao + format khớp; flag test 1 tuần trước scale |
| FB Page owned | Reach + Engagement | Trung | 70% | Organic | Feasible | Cao | **Supporting** | Amplify TikTok content; benchmark ổn định |
| KOL micro | Borrowed reach | Cao (TA follow KOL) | 90% | Borrowed | Feasible | Trung | **Key** (secondary) | Trust chuyển giao mạnh cho JLPT audience |
| YouTube long-form | Education | Cao | 60% (không match key hook) | Organic | KHÔNG feasible (capacity) | — | **Loại** | Không có capacity produce long-form trong 2 tuần |

**Explain why** bắt buộc trace về 6 bước. Không được viết "vì hay" hoặc "vì historical".

---

## Cases minh hoạ (chị đưa)

Chi tiết 2 ví dụ chị đưa được refactor theo 6 bước → `channel-selection-cases.md`:
- Minicamp JLPT phase teasing → Owned (kênh có sự xuất hiện của TA)
- Workshop Xuyên đá phase teasing → Partner/Lobby (kênh của partner để tiếp cận audience họ đang có)

2 ví dụ này là **case study minh hoạ 6 bước**, không phải rule cứng. Rule = 6 bước, ví dụ = illustration.
