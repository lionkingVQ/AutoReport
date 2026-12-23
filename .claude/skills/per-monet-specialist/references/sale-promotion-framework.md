# Sale Promotion Framework — SOP cho Mini Camp Sale Mazii

> Reference cho Mode 1 (Sale Planning) của Monetization Specialist.
> Áp dụng cho cả sale lịch khung cố định và sale ad hoc.

---

## Anatomy của 1 Mini Camp Sale

```
1 Camp Sale = Offer + Segment + Timeline + Channel + Message + Metric
```

| Element | Mô tả | Ai quyết định |
|---------|-------|--------------|
| **Offer** | % discount / gift / bundle / bonus | Monetization Specialist + anh |
| **Segment** | Ai nhận offer | Monetization Specialist |
| **Timeline** | Bắt đầu, kéo dài, kết thúc | Anh xác định (từ lịch khung hoặc ad hoc) |
| **Channel** | Push / Banner / Popup / Email | In-App-Marketing Specialist |
| **Message** | Copy, tone, CTA | Copywriter |
| **Metric** | Đo bằng gì, target là gì | Monetization Specialist |

---

## Loại sale thường gặp ở Mazii

### 1. Seasonal Sale (theo mùa)

| Sự kiện | Thị trường | Timing | Offer type phổ biến |
|---------|-----------|--------|-------------------|
| **JLPT season** | JP, VN, TW, ID | Tháng 11, 6 (trước kỳ thi 2-4 tuần) | % off Premium/AI + urgency cao |
| **Tết Nguyên Đán** | VN | Tháng 1-2 | Bundle + gift, festive messaging |
| **Back-to-school** | VN, TW | Tháng 8-9 | % off với framing "học mùa mới" |
| **Golden Week** | JP | Tháng 4-5 | Gift campaign, không quá hard-sell |
| **Year-end / 12.12** | VN, ID | Tháng 12 | Discount mạnh nhất năm |
| **Black Friday** | US, Global | Tháng 11 | Discount lớn, limited time |

### 2. Monthly Revenue Push

Khi cần push revenue cuối tháng hoặc cuối quarter:
- Offer nhẹ hơn seasonal (15-20% vs 30-50%)
- Target: free users đã dùng lâu (warm lead)
- Framing: value-focused, không dùng "FLASH SALE" vì giảm brand

### 3. Win-back Campaign

Target: Expired subscribers (đã từng trả tiền, đã cancel/expire):
- Offer mạnh hơn new user (họ đã biết value, cần reason để quay lại)
- Framing: "Chúng tôi nhớ bạn" / "Offer dành riêng cho bạn"
- Timing: 30 ngày, 60 ngày, 90 ngày sau expire

### 4. Ad Hoc / Opportunity Sale

Khi có trigger: app milestone, competitor price drop, PR event:
- Phải ra quyết định nhanh → dùng template sẵn
- Validate nhanh: không conflict với sale gần nhất (tránh cannibalization)

---

## Offer Design Framework

### % Discount — Khi nào dùng bao nhiêu?

| Mức discount | Khi nào phù hợp | Risk |
|-------------|----------------|------|
| **10-20%** | Monthly push, non-seasonal | Quá nhỏ → user không action |
| **30-40%** | Mid-tier seasonal (back-to-school) | Balance urgency vs margin |
| **50%** | Peak seasonal (JLPT, year-end) | Cao nhất nên dùng, còn buffer |
| **> 50%** | Tránh dùng thường xuyên | Train user chờ sale sâu |
| **"Vĩnh viễn với giá 1 năm"** | Special milestone | Mạnh nhưng dùng thưa |

### Gift / Bonus — Alternatives to % off

Đôi khi gift compelling hơn % off:
- Bonus tháng (mua 1 năm tặng 1-2 tháng)
- Free upgrade tier (mua Premium tặng 1 tháng AI)
- Virtual gift (sticker pack, exclusive content)
- Real gift (cho VN market — merchandise, voucher)

**Khi nào gift tốt hơn % off:**
- Không muốn train user focus vào giá
- Muốn tạo differentiation (đối thủ cũng đang sale %)
- User research cho thấy user VN prefer "được thêm" hơn "bớt giá"

### Bundle

- Combo gói: "AI 1 năm + flashcard pack premium"
- Cross-product: Ít phổ biến hơn với single-app

---

## Segment Targeting

### Priority order cho sale

```
Tier 1 — Warmest lead (convert cao nhất):
├── Expired trial users (đã từng muốn trả, chưa pull trigger)
└── Expired subscribers (đã trả tiền, đã cancel)

Tier 2 — Warm lead:
├── Free users dùng > 30 ngày (đã có habit)
└── Free users đã hit paywall nhưng không convert

Tier 3 — Cold lead (volume lớn, CR thấp hơn):
└── All free users
```

**Nguyên tắc:** Không cần target tất cả mọi sale. Seasonal sale lớn → all users ok. Monthly push → target Tier 1-2 để tiết kiệm notification budget và tránh fatigue.

---

## Anti-patterns cần tránh

### 1. Cannibalization — Sale sát nhau
```
❌ Sai: Sale 50% ngày 1/11 → sale 40% ngày 15/11
     → User thứ 2 thấy "mình mua hớ" → complaint + trust drop

✅ Đúng: Giữ minimum 3-4 tuần giữa 2 sale đáng kể
        Hoặc target different segment (sale 1: all users, sale 2: win-back only)
```

### 2. Fake urgency
```
❌ Sai: Countdown timer reset sau khi hết
❌ Sai: "Chỉ hôm nay" nhưng extension thêm 3 ngày

✅ Đúng: Deadline THẬT. Kết thúc đúng giờ.
        Nếu cần extend → communicate thẳng: "Do phản hồi tích cực, gia hạn thêm 24h"
```

### 3. Training user chờ sale
```
❌ Risk: Sale quá thường xuyên hoặc quá sâu → user biết "cứ chờ sale"
✅ Mitigation:
   - Vary timing (không đều đặn quá)
   - Vary offer type (không phải lúc nào cũng % off)
   - Một số window không sale để show normal price is "normal"
```

### 4. Offer không match segment
```
❌ Sai: Win-back offer cho new users (they don't know what they lost)
❌ Sai: New user offer cho loyal users (họ cảm thấy bị unfair)

✅ Đúng: Segment first → offer phù hợp với lifecycle stage
```

---

## Content Calendar Template

```markdown
# Sale Camp: [Tên Camp]
**Market:** [VN / JP / TW / ID / All]
**Timeline:** [Ngày X] → [Ngày Y]
**Offer:** [Chi tiết offer]
**Primary segment:** [...]
**Campaign goal:** [KPI target nếu có]

## Calendar

| Ngày | Channel | Segment | Offer | Message Direction | Brief | Status |
|------|---------|---------|-------|------------------|-------|--------|
| [D-1] | — | — | — | Pre-hype (nếu cần) | — | — |
| [D0 9h] | Push | Tier 1 | [Offer] | [Direction] | → Copywriter | Draft |
| [D0] | Banner | All free | [Offer] | [Direction] | → Copywriter | Draft |
| [D0] | Popup | Tier 1 | [Offer] | [Direction] | → Copywriter | Draft |
| [D+1 sáng] | Push | Tier 2 | [Offer] | Reminder | → Copywriter | Draft |
| [D+N-1] | Push | Chưa convert | [Offer] | Last chance | → Copywriter | Draft |

## Brief cho In-App-Marketing Specialist
[Fill theo format chuẩn trong SKILL.md]

## Brief cho Copywriter
[Fill theo format chuẩn trong SKILL.md]

## Success Metric
- Primary: [...]
- Secondary: [...]
- Review sau: [ngày X sau khi kết thúc]
```

---

## Sale Performance Tracking

Sau mỗi camp, ghi lại vào `knowledge-base/product/packages-pricing.md` (sale history):

| Field | Ghi gì |
|-------|--------|
| Camp name | Tên ngắn gọn |
| Timeline | DD/MM → DD/MM/YYYY |
| Offer | % hoặc mô tả |
| Market | [market code] |
| Segment | [segment description] |
| Channel | Push / Banner / Popup |
| Result | Revenue impact (nếu biết), CTR, conversion (nếu có data) |
| Learnings | 1-2 dòng: làm tốt gì, cần cải thiện gì |
