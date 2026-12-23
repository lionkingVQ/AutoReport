# Back-up Plan Rules — Cách dựng nhánh Back-up

> Reference cho `campaign-holder` Stage 4.3 — dựng Back-up Plan song song với Campaign Blueprint.
>
> **Nguyên tắc chị AnhBTN chốt:** Back-up Plan **BẮT NGUỒN TỪ CAMPAIGN LỊCH SỬ ĐÃ THÀNH CÔNG** — không phải giả thuyết chưa test.

---

## Nguyên tắc

Back-up Plan KHÔNG phải "phương án B thay đổi tự do". Back-up Plan phải:
- Dựa trên campaign đã chạy trong lịch sử có evidence thành công
- Match campaign hiện tại ở **cùng mục đích** + **cùng Target Audience**
- Có thể triển khai được với resource đang có

Nếu KB campaign không có match → **KHÔNG được tự sáng tạo Back-up từ giả thuyết**. Phải flag "chưa có campaign tương tự trong KB, Back-up cần test giả thuyết nhỏ trước khi commit".

---

## Quy trình dựng Back-up (Stage 4.3)

### Bước 1 — Query campaign lịch sử

Skill scan các nguồn sau:
1. `Reports/Campaigns/**` — campaign đã chạy + recap
2. `knowledge-base/insights/social-media-{market}.md` — social campaign insights per market
3. `Reports/Social/{market}/**` — social campaign historical performance

Filter:
- **Cùng mục đích** với campaign hiện tại (từ Stage 1.2 Campaign Objectives): feature / brand / conversion / seasonal / re-engagement / community / market entry
- **Cùng Target Audience** với campaign hiện tại (từ Stage 2 Personas): match theo demographic + psychographic segment

### Bước 2 — Đánh giá match độ

| Match độ | Số campaign match | Handling |
|----------|-------------------|----------|
| **Strong** | ≥2 campaign đã success ở cùng mục đích + cùng TA + cùng market | Refactor 1-2 campaign này thành Back-up Plan concrete. High confidence. |
| **Medium** | 1 campaign match | Dùng làm Back-up nhưng flag "single data point"; đề xuất test nhỏ trước khi scale. |
| **Weak** | 1-2 campaign chỉ match 1 chiều (cùng mục đích khác TA, hoặc ngược lại) | Adapt với caveat rõ; đề xuất test giả thuyết trước. |
| **None** | Không có campaign match | Flag "chưa có precedent". Back-up = phương án phân bổ nguồn lực VỪA PHẢI để test giả thuyết nhỏ, KHÔNG scale camp. |

### Bước 3 — Refactor thành Back-up Plan

Match strong / medium → skill viết Back-up Plan gồm:

```markdown
## Back-up Plan — [Campaign Name]

### Reference: [Campaign lịch sử X đã thành công]
- Period: DD/MM/YYYY (X tháng trước)
- Mục đích: [match campaign hiện tại]
- Target Audience: [match campaign hiện tại]
- Key Hook: [hook đã work]
- Key Channels: [kênh đã work]
- Result: [số cụ thể — reach, engagement, conversion]
- Nguồn: `Reports/Campaigns/[link]`

### Adaptation cho campaign hiện tại
| Thành phần | Campaign lịch sử X | Adapt cho camp hiện tại | Lý do adapt |
|-----------|-------------------|-------------------------|-------------|
| Key Hook | [hook cũ] | [hook adapt] | [context khác gì] |
| Kênh | [kênh cũ] | [kênh adapt] | [thị trường / audience shift] |
| Timeline | [timeline cũ] | [timeline adapt] | [seasonal / event context] |

### Điều kiện kích hoạt Back-up
Back-up Plan này kích hoạt khi:
- [Rủi ro 1 xảy ra — từ cột 8 Master Plan]
- Chỉ số [X] không đạt [threshold] sau [N ngày]
- User quyết định "Kích hoạt Back-up Plan" ở Stage 8.4

### Resource cần cho Back-up
- Budget: [X VND — thường thấp hơn plan chính vì confidence lower]
- Team: [team members / partners cần]
- Timeline: [thời gian chuyển đổi từ plan chính sang Back-up]
```

Match none → skill viết:

```markdown
## Back-up Plan — [Campaign Name]

⚠️ **KHÔNG CÓ CAMPAIGN TƯƠNG TỰ TRONG KB.**

### Handling: Phân bổ nguồn lực vừa phải để test giả thuyết

Vì không có precedent, Back-up Plan KHÔNG scale camp lớn. Nguyên tắc chị AnhBTN chốt:

> "Data yếu → phân bổ nguồn lực vừa phải, KHÔNG đánh camp lớn.
> Test giả thuyết trước bằng:
> (a) Research có sẵn — đã ai phát hiện chưa?
> (b) Tự kiểm tra — khảo sát/phỏng vấn (quy mô lớn) hoặc post social/ads nhỏ (quy mô nhỏ)."

### Test giả thuyết đề xuất
- **Giả thuyết cần test:** [giả thuyết trung tâm của campaign hiện tại]
- **Cách test:** [Post social nhỏ 3-5 bài / Ads test $50-100 3 ngày / Survey 20-30 users]
- **Metric đánh giá:** [reach + ER cho social test / CTR + CR cho ads test / % positive response cho survey]
- **Threshold pass:** [nếu ≥X% pass → có evidence để scale camp; nếu không → không đủ evidence, giữ camp scale nhỏ]

### Nếu test pass
Refactor Back-up Plan thành scale-up plan phù hợp evidence từ test.

### Nếu test fail
Reject campaign hoặc pivot mục đích campaign.
```

---

## Khi nào bật Back-up Plan (Stage 8.4)

User có 2 lựa chọn cuối campaign:
- **Accept đề xuất và tiếp tục triển khai** — campaign chạy plan chính đến end.
- **Kích hoạt Back-up Plan** — chuyển sang nhánh Back-up.

Skill gợi ý user Kích hoạt Back-up khi:
- Phase 1 KPI đạt < 50% target (theo daily report Stage 8.3)
- Xuất hiện rủi ro đã liệt kê ở cột 8 Master Plan
- External event bất thường (crisis, competitor big move, algorithm change)

Skill KHÔNG tự bật Back-up — quyết định thuộc user.

---

## Anti-pattern (KHÔNG làm)

- ❌ Sáng tạo Back-up Plan từ giả thuyết chưa test (không có KB reference)
- ❌ Copy Back-up Plan y chang campaign lịch sử mà không adapt
- ❌ Back-up Plan scale lớn hơn hoặc bằng plan chính (Back-up = safety net, thường ít resource hơn)
- ❌ Không nêu điều kiện kích hoạt Back-up (Back-up mà không có trigger = không bao giờ dùng)
- ❌ Bật Back-up quá sớm (Phase 1 chưa xong đã bật) — cần chờ ít nhất 3-5 ngày dữ liệu để judge

---

## KB nguồn (skill tự query)

Ưu tiên đọc:
- `Reports/Campaigns/all/` — campaign multi-market
- `Reports/Campaigns/{market}/` — campaign per-market
- `Reports/Social/{market}/` — social campaign performance
- `knowledge-base/insights/social-media-{market}.md` — insight per market
- `knowledge-base/frameworks/seeding-architecture.md` — nếu campaign có seeding

**Trạng thái hiện tại:** `Reports/Campaigns/` chỉ có 2 file (JP KPI tree + VN UGC recap T5-T7/2026). Skill cần chị bổ sung thêm campaign lịch sử để Back-up query hiệu quả. Trong lúc chờ: chấp nhận nhiều campaign fall vào "match none" mode.
