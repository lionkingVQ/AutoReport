# Compliance Matrix — Brand Auditor Integration

> Reference cho Brand Auditor khi xác định skill nào gọi audit, payload cần gì, và output format cho từng integration point.

---

## Tổng Quan

`brand-auditor` hoạt động như một **quality gate** trong ecosystem 9 skills. Tương tự cách `the-evil` phản biện logic, `brand-auditor` bảo vệ thương hiệu.

```
Analytical Skills → The Evil (logic check) → Brand Auditor (brand check) → Publish
```

---

## Matrix Chi Tiết

### 1. social-media-specialist → brand-auditor

| | |
|---|---|
| **Khi nào** | Trước khi finalize social media report + content recommendations |
| **Mode** | MODE C — Compliance Gate |
| **Payload** | Draft content samples, caption examples, creative briefs |
| **Check focus** | Brand voice (tone, personality, banned patterns), hashtag strategy alignment, visual brief compliance |
| **Expected output** | Section `## ✅ Brand Compliance Check` gắn vào cuối report |
| **Hành động nếu FAIL** | social-media-specialist revise content recommendations trước khi present |

**Ví dụ payload:**
```
@brand-auditor MODE C
Content type: Social media caption + creative brief
Market: VN
Draft:
[Caption: "Học tiếng Nhật SIÊU DỄ với Mazii! 🔥 Download ngay kẻo lỡ!!!"]
[Visual: Ảnh background tối với text màu đỏ rực]
```

---

### 2. ua-aso-specialist (Mode B) → brand-auditor

| | |
|---|---|
| **Khi nào** | Trước khi finalize ASO proposal (metadata + screenshot brief) |
| **Mode** | MODE C — Compliance Gate |
| **Payload** | App title, subtitle, description, keyword set, screenshot brief |
| **Check focus** | Brand messaging hierarchy (tagline/key message), tone of voice trong description, visual identity trong screenshot brief (màu, typography, logo usage) |
| **Expected output** | Section `## ✅ Brand Compliance Check` gắn vào proposal |
| **Hành động nếu FAIL** | ua-aso-specialist (Mode B) revise copy/brief trước khi submit proposal |

**Ví dụ payload:**
```
@brand-auditor MODE C
Content type: ASO metadata + screenshot brief
Market: JP
Draft:
[Title: "Mazii - 日本語辞書"]
[Subtitle: "最高の辞書アプリ - 全機能無料"]
[Screenshot brief: Dark theme, red accent colors, aggressive CTA]
```

---

### 3. ua-paid-ads-specialist → brand-auditor

| | |
|---|---|
| **Khi nào** | Trước khi finalize ad creative brief hoặc copy framework |
| **Mode** | MODE C — Compliance Gate |
| **Payload** | Ad headlines, descriptions, visual creative brief, landing page copy |
| **Check focus** | CTA style, urgency level, brand personality trong ad copy, visual identity trong creative brief |
| **Expected output** | Section `## ✅ Brand Compliance Check` gắn vào creative brief |
| **Hành động nếu FAIL** | ua-paid-ads-specialist revise creative direction |

**Đặc biệt lưu ý cho ads:**
- Ads có xu hướng push urgency cao → kiểm tra có vượt ngưỡng brand cho phép không
- Fear-based copy ("Đừng bỏ lỡ!", "Cơ hội cuối cùng!") → check brand personality
- Before/after claims → risk với cả platform policy lẫn brand promise

---

### 4. visualizer → **KHÔNG qua brand-auditor** (đã bỏ 06/08/2026)

Output của `visualizer` (HTML dashboard / editorial report) là **bản xem nội bộ**, không phát hành ra ngoài → **không cần brand compliance**. Đừng gọi Mode C cho visualizer, đừng đề xuất thêm lại.

| | |
|---|---|
| **Lý do bỏ** | Bản visual chỉ team đọc; tiêu chí là người xem thấy đẹp + đọc hiểu nhanh + số không bị bóp méo |
| **Thay bằng** | `scripts/visual_lint.py` (craft + a11y) → nhìn screenshot 3 khổ → `art-director` Gate (taste) |
| **Vẫn qua brand-auditor** | Nếu bản visual sẽ đưa ra ngoài (đối tác/khách/store/social) → đó là việc của `designer`, và brand gate áp ở đó |

---

### 5. em-thu-ky → brand-auditor

| | |
|---|---|
| **Khi nào** | Khi ghi nhận brand-related decision hoặc brand context vào KB |
| **Mode** | MODE C — nhẹ hơn, chỉ flag nếu có inconsistency rõ ràng |
| **Payload** | Brand decision/context cần lưu vào KB |
| **Check focus** | Decision có align với existing brand guideline không? Có mâu thuẫn với brand decisions trước không? |
| **Expected output** | Note ngắn về brand compliance của decision. Nếu conflict → flag để user review. |

---

### 6. User → brand-auditor (Direct)

| Yêu cầu | Mode |
|---|---|
| "audit brand Mazii" / "kiểm tra brand của mình" | MODE A |
| "brand của mình đang như thế nào?" | MODE A |
| "xây dựng brand guideline" / "chưa có guideline" | MODE B |
| "kiểm tra content này có đúng brand không" | MODE C |
| "tính năng mới này có align với brand không?" | MODE D |
| "user đang nói gì về brand mình?" / cung cấp review data | MODE E |
| "so sánh brand mình vs đối thủ" | MODE A + Competitive Benchmarking |

---

## Quy Tắc Gọi Brand Auditor

### Cho calling skills:
1. **Luôn include context**: market, content type, và draft payload
2. **Đừng gọi khi thiếu data**: nếu chưa có brand guideline, brand-auditor sẽ trigger MODE B thay vì MODE C
3. **Gắn output vào report của mình**: không tách thành file riêng cho MODE C
4. **FAIL = mandatory fix**: không bypass, không "sẽ sửa sau"

### Cho brand-auditor:
1. **Không audit cái không thể đánh giá**: nếu không có guideline, không có chuẩn → không chấm điểm võ đoán
2. **Evidence-based verdicts**: mọi FAIL/FLAG phải kèm quote/reference cụ thể
3. **Ghi log**: mọi MODE C check đều ghi vào `knowledge-base/brand/compliance-log.md`
4. **Pattern detection**: nếu cùng một loại vi phạm xuất hiện 3+ lần từ cùng một skill → escalate lên user

---

## Compliance Log Format

File: `knowledge-base/brand/compliance-log.md`

```markdown
## [Date] — [Calling Skill] — [Market] — [Content Type]
- Verdict: PASS/FLAG/FAIL
- Score: X/100
- Issues: [tóm tắt ngắn]
- Action taken: [sửa gì, hoặc "published as-is" nếu FLAG]
```

---

## Brand Guideline Location Convention

```
knowledge-base/
└── brand/
    ├── brand-guideline-[project].md      ← Main guideline (từ MODE B)
    ├── localization-jp.md                 ← Per-market rules
    ├── localization-vn.md
    ├── localization-tw.md
    ├── localization-id.md
    ├── product-alignment-log.md           ← MODE D history
    ├── compliance-log.md                  ← MODE C history
    └── health-log.md                      ← Brand health trend
```

---

## Upgrade Path — Khi Có Thêm Skills

Nếu team tạo skill mới trong tương lai (ví dụ: email-marketer, influencer-manager), để tích hợp với brand-auditor:

1. Thêm dòng vào matrix này
2. Trong SKILL.md của skill mới, thêm đoạn gọi brand-auditor trước finalize
3. Template gọi:
```
@brand-auditor MODE C
Content type: [loại content]
Market: [market]
Draft: [payload]
```
