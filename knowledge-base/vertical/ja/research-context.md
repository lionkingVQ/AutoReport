# Bối cảnh nghiên cứu — Ngành học tiếng Nhật (`ja`)

> **Cập nhật:** 25/09/2026 | **Nguồn:** dời nguyên văn từ `.claude/skills/researcher/SKILL.md`, `.claude/agents/research-scout.md`, `.claude/skills/per-monet-specialist/SKILL.md`, `.claude/skills/strategic-consultant/SKILL.md` (bản trước 25/09/2026) khi tách phần riêng ngành ra khỏi skill | **Yêu cầu bởi:** Leader MKT - LuongTD
> Phần riêng NGÀNH học tiếng Nhật mà các skill nghiên cứu / định giá / chiến lược đọc lúc chạy. Skill giữ PHƯƠNG PHÁP; file này giữ truy vấn, segment, công thức sizing, benchmark, mùa vụ, file tiếng nói người dùng, playbook, neo định vị. Đọc khi sản phẩm đang xét có `taxonomy.language = ja` trong `config/projects.json`.

---

## Phạm vi áp dụng

- Sản phẩm khai `taxonomy.language = ja` tại 25/09/2026 (`config/projects.json`): Mazii (`MA`), Migii JLPT (`MJ`), Hey Japan (`HJ`), Todaii Japanese (`TJ`), Mazii Kanji (`MK`).
- Nội dung dưới đây là **nguyên văn** từ skill trước khi dời — không thêm, không bớt ý. Chỗ nào đổi chữ thì chỉ là để nói nó từng nằm ở đâu.
- Các file cùng ngành đọc kèm: `competitors.md`, `english-speaking-learners.md`, `foreigners-in-japan.md`, `market-learner-source-catalog.md` (cùng thư mục này).

## Playbook nghiên cứu thị trường

Nguyên văn dòng định tuyến mode của researcher:

| User nói gì | Mode |
|------------|------|
| "Market-Learner Deep-Dive", "nghiên cứu thị trường & người học [ngôn ngữ đích] cho [market]", "nghiên cứu thâm nhập thị trường [X]", "làm bản nghiên cứu [X] **như Nepal / Myanmar / Bangladesh**" | → **Mode B + playbook `references/market-learner-deep-dive.md`** (định dạng cố định: 7 câu hỏi + report `.md` rigor + editorial HTML) |

- Playbook (phương pháp): `.claude/skills/researcher/references/market-learner-deep-dive.md`.
- Danh mục nguồn gốc theo 7 câu hỏi của playbook: `knowledge-base/vertical/ja/market-learner-source-catalog.md` — đọc cùng lúc với playbook.

## Segment

Nguyên văn câu hỏi thu thập của researcher Mode A:

```
2. Segment cụ thể? (JLPT taker / career learner / anime fan / all users)
```

## Bộ truy vấn

**Academic papers** (researcher Mode A, Bước 2):

```
1. Academic papers: "[topic] mobile language learning" / "[topic] MALL" / "[topic] L2 motivation"
```

**Industry reports** (researcher Mode A, Bước 2):

```
2. Industry reports: "[topic] language learning app" / "[topic] edtech subscription"
```

**Sizing, benchmark, hành vi** (researcher Mode B, Bước 2 — nguyên văn ba dòng đã dời):

```
1. Market sizing: "[country] language learning market size", "[country] edtech market", "[country] mobile app spending"
2. Benchmarks: "language learning app retention benchmark", "subscription app CAC LTV [country]"
4. Cultural: "[country] digital payment adoption", "[country] mobile learning behavior"
```

**Thứ tự nguồn web của research-scout** (nguyên văn, gồm cả câu proxy):

```
   - **Secondary — web:** academic papers (MALL/L2 motivation) → industry reports (Statista/Sensor Tower/edtech) → public data (App Store/Reddit/forum). Proxy transparency: thiếu data niche → mở rộng "language learning" nhưng GHI RÕ "proxy + khoảng cách có thể lớn".
```

## Nhóm proxy

Nguyên văn ba chỗ từng nằm trong skill/agent:

- researcher Mode A, Bước 2: `4. Proxy research: nếu không có data cho niche hẹp của sản phẩm → mở rộng sang "language learning apps" hoặc "education apps" nhưng **ghi rõ đây là proxy**`
- researcher Mode B, Bước 3: `> **Nếu niche hẹp của sản phẩm không có data** → mở rộng sang "language learning apps" hoặc "education apps" nhưng PHẢI ghi rõ đây là proxy và khoảng cách có thể lớn.`
- research-scout: câu proxy nằm cuối dòng "Secondary — web" ở mục Bộ truy vấn phía trên.
- Quality Gate của researcher: `Proxy transparency: Nếu dùng proxy data (language learning chung thay vì niche cụ thể), ghi rõ`

## Sizing

Nguyên văn công thức bottom-up của researcher Mode B:

```
bottom-up có công thức: dân số × %smartphone × %học ngôn ngữ target × %sẵn sàng trả × giá; ghi nguồn từng thừa số + dải sensitivity, KHÔNG chỉ 1 con số
```

## Benchmark

Nguyên văn: `Industry benchmarking (CAC/LTV/retention benchmarks cho language learning apps)`.

## Mùa vụ

- Nguyên văn quy tắc chọn offer của per-monet-specialist (Mode 1, Bước 1): `Phù hợp tệp sự kiện? (JLPT → urgency cao → % off mạnh hơn thường)`.
- Mốc kỳ thi JLPT (2 lần/năm, tháng 7 và tháng 12; phân biệt tháng thi với tháng cao điểm ôn) đã ghi ở tầng sản phẩm, không chép sang đây: `products/MA/knowledge-base/insights/global.md` mục "Kỳ thi JLPT" (nguồn gốc: phỏng vấn chủ sản phẩm 04/2026). Sản phẩm `ja` khác muốn dùng thì kiểm lại lịch chính thức ở jlpt.jp rồi ghi vào KB của chính mình.

## Nguồn tiếng nói người dùng (peer-voice)

Nguyên văn hai dòng trong bảng tài liệu tham khảo của researcher:

| File | Mục đích |
|------|----------|
| `references/peer-voice-en-reddit-examples.md` **(⚠ ở repo-root `references/`, KHÔNG trong skill folder)** | **Khi research EN/US JP-learner audience** — extract user voice từ Reddit raw data (4 subs, 1873 voice samples + 357 comments). Voice signature, slang/jargon, pain expressions, opening hooks, anti-patterns. Reference khi build persona / extract pain point / phân tích cách audience tự diễn đạt vấn đề. |
| `references/peer-voice-vn-mazii-community-examples.md` **(⚠ ở repo-root `references/`, KHÔNG trong skill folder)** | **Khi research Việt Kiều Nhật cohort** — extract user voice từ 25k Mazii In-App Community posts 2025. Age core 27-35 confirmed (triangulation 5 chiều: slang generation + self-identification + life stage + work profile + explicit age). Voice signature, code-switch JP-Việt jargon (seishain/tenshoku/nenshuu), millennial slang dictionary, anti-patterns. Reference khi build persona JP-resident user, audit Community engagement, hoặc challenge giả định "Mazii VN audience = sinh viên học JP" (subset 27-35 Việt Kiều Nhật rất khác). |

Nguyên văn dòng của research-scout:

```
   - **Primary — forum/community:** đọc raw có sẵn (`references/peer-voice-en-reddit-examples.md` cho EN/US JP-learner; `references/peer-voice-vn-mazii-community-examples.md` cho Việt Kiều Nhật; raw gốc `Raw Data/Social Data/reddit/`) khi khớp segment. Nếu workflow cấp `raw_paths` → đọc.
```

- Trước 25/09/2026 researcher còn trỏ chung `references/peer-voice-*.md` ở hai chỗ (Mode A — phân loại năng lực và Bước 2). Hai file trên là toàn bộ những gì glob đó khớp tại 25/09/2026.
- Raw theo ngành: `Raw Data/Social Data/research_voice/ja/` (bangladesh, japan_migration_2026-09, myanmar, nepal, reddit) · raw Reddit: `Raw Data/Social Data/reddit/`.

## Định vị (strategic-consultant)

Nguyên văn các dòng riêng ngành đã dời khỏi strategic-consultant:

- Câu kích hoạt Mode B1: `"Dict hay Learn Japanese?"`.
- Thị trường mẫu ở Mode A: `(JP / VN / TW / ID / US / tất cả)` — đây là danh sách thị trường của một sản phẩm, nguồn đúng là `config/projects.json` → `markets` của sản phẩm đang xét.
- Cách map listing ↔ thị trường nguồn (ngành này có khái niệm listing theo ngôn ngữ phục vụ người nước ngoài sống ở Nhật):

```
- **Message vary per source market position:** Với mỗi language listing, check vị thế SẢN PHẨM ở source market tương ứng:
  - Source market **Dominant** (>30% share) → audience expat đã biết sản phẩm → dùng **emotional message** (life-level, không cần giải thích app làm gì). VD: VN listing cho JP.
  - Source market **Contender/Growth** (<30%) → audience expat có thể chưa biết sản phẩm → dùng **functional-emotional message** (anchor vào "Japanese language" để user hiểu ngay app category). VD: EN/ID listing cho JP.
  - Đọc `knowledge-base/strategy/positioning-global.md` để check position per market.
```

- Cụm category neo: `"Japanese language"`.
- Ví dụ feature hero từng liệt kê — nguyên văn: `KHÔNG default 1 feature nào (OCR, Dictionary, JLPT, AI) làm hero trong message.` (vẫn là biến A/B test, không phải mặc định).
