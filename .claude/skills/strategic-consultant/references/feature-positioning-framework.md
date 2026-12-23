# Feature Positioning Framework — Hero Feature Per Market

> Reference cho Strategic Consultant khi đánh giá feature-level positioning. Đọc trong Mode B (Bước 1 — Current Positioning Audit) và Mode C (Bước 3 — khi hero feature cần feed vào channel messaging).

---

## Vấn đề cần giải quyết

Market positioning ("Dictionary app" vs "Learn Japanese app") là abstract — user thực tế không bị attract bởi category mà bởi **1-2 features cụ thể** giải quyết pain point của họ.

Feature nào là hero phụ thuộc vào:
- Market maturity (mới vào hay đã dominate?)
- Segment dominant (ai là target chính, pain point gì?)
- Competitive landscape (đối thủ đã chiếm feature positioning nào?)
- Product readiness (app có feature đó tốt thật không?)

**Bài toán chiến lược:** Khi đã dominate 1 positioning → growth stall → cần mở rộng sang ngách khác. Nhưng shift hero feature là high-stakes — làm sai có thể mất identity mà không gain segment mới.

---

## Feature Positioning Lifecycle

Mô tả **evolution tự nhiên** của feature positioning theo market maturity. KHÔNG phải phases bắt buộc — là mô tả pattern thường thấy, dùng để assess "đang ở đâu".

| Stage | Đặc điểm market | Hero strategy | Dấu hiệu nhận biết |
|-------|----------------|---------------|-------------------|
| **Entry** | Chưa ai biết app, cần foot-in-the-door | **1 hero feature duy nhất** = strongest differentiator. Đừng list features — user cần 1 lý do rõ ràng để thử | Share thấp, brand awareness thấp, mỗi impression quý giá |
| **Growth** | Đã có base users từ hero feature, đang scale | **Giữ hero + bắt đầu expose secondary features.** Hero vẫn là front door, secondary features tăng retention/ARPU | Share tăng, hero feature organic bắt đầu plateau, users khám phá thêm features sau install |
| **Dominance** | Đã dominate positioning của hero feature trong category | **Explore adjacent niches.** Hero cũ thành "given" (ai cũng biết), cần hero mới làm growth vector | Share cao trong hero niche (>30%), organic từ hero keyword đã plateau, growth stall dù execution tốt |
| **Multi-niche** | Nhiều features đều có audience riêng, brand đủ lớn | **Segment-specific hero:** mỗi segment thấy feature phù hợp nhất. Không 1 hero cho tất cả | Có data per-segment, có capability personalize messaging (CPP, custom store listings, segment-specific ads) |

**Lưu ý:** Không phải market nào cũng đi qua đủ 4 stages. Có market dừng ở Growth vĩnh viễn. Có market nhảy từ Entry → Multi-niche nếu product/data cho phép.

---

## Decision Framework: Khi nào consider shift hero feature?

### Trigger Signals

Cần **≥2 signals** cùng xuất hiện mới nên consider shift. 1 signal đơn lẻ có thể là noise:

| # | Signal | Cách detect | Ví dụ |
|---|--------|------------|-------|
| 1 | **Hero keyword organic đã plateau** | Impressions stable nhưng installs không tăng dù ASO tối ưu | "Japanese dictionary" impressions flat 6 tháng |
| 2 | **Market share cao trong hero niche** | Share >30% trong segment hero feature phục vụ | Dominate "dictionary" nhưng "learn Japanese" segment chưa chạm |
| 3 | **Adjacent niche có search volume lớn** | Keyword research cho thấy niche liên quan có volume mà app chưa capture | "JLPT practice" có volume gấp 3x "Japanese dictionary" ở market X |
| 4 | **Competitor đang chiếm adjacent niche** | Đối thủ grow nhanh ở niche mà app có feature nhưng không marketing | App B grow 60x trong 10 tháng ở "JLPT" niche |
| 5 | **Usage data ≠ marketing message** | Users thực tế dùng feature B nhiều nhưng marketing nói feature A | Analytics cho thấy 40% sessions dùng feature X nhưng marketing chưa mention |
| 6 | **Paid acquisition diminishing returns** | CPI tăng dù optimize, vì đã exhausted audience quan tâm hero feature | CPI +87% khi scale — có thể đã reach ceiling audience "dictionary seekers" |

### Assessment Questions (BẮT BUỘC trước khi commit shift)

1. **Hero hiện tại đã dominate chưa?** Evidence? Nếu chưa → **đừng shift**, double down. Shift sớm = bỏ cuộc trước khi thắng
2. **Adjacent niche nào lớn nhất?** Evidence từ keyword data, competitor downloads, user research? Không assume — phải có data
3. **Product ready cho niche đó chưa?** App đã có feature tốt cho niche mới? Nếu feature chưa đủ chất lượng → shift messaging sẽ disappoint user → ratings giảm → net negative
4. **Risk mất identity?** User hiện tại biết app là X. Đột nhiên nói app là Y → confusion. Cách giảm risk: mở rộng positioning (X + Y) thay vì thay thế (bỏ X, chỉ nói Y)
5. **A/B test được không?** Bất kỳ shift nào cũng PHẢI test trước khi full commit. Ví dụ: A/B test ASO title/subtitle 2 tuần, hoặc ad creative test, hoặc CPP/Custom Store Listing cho segment mới

### Strategies khi shift

| Strategy | Mô tả | Khi nào dùng | Risk |
|----------|-------|-------------|------|
| **Expand** | Giữ hero cũ + thêm hero mới song song. "X AND Y" | Khi hero cũ vẫn strong, adjacent niche là bonus | Messaging bị loãng nếu không segment rõ |
| **Layer** | Hero cũ thành foundation, hero mới thành front-facing | Khi hero cũ đã "given" (ai cũng biết rồi) | User mới có thể miss foundation feature |
| **Segment** | Hero khác nhau cho segments khác nhau (CPP, custom listings, targeted ads) | Khi có data per-segment + capability personalize | Cần infrastructure (CPP, custom store listings, segment targeting) |
| **Replace** | Bỏ hero cũ, full commit hero mới | Hiếm khi đúng. Chỉ khi hero cũ đã thua trận hoặc market shift fundamental | Mất existing user identity. High-stakes |

---

## Per-market Feature Positioning Template

Khi assess feature positioning cho 1 market, fill bảng sau:

```markdown
| Dimension | Assessment | Evidence |
|-----------|-----------|----------|
| Current hero feature | [Feature nào dominate messaging hiện tại?] | [ASO title, ad creative, social content — feature nào được nhắc nhiều nhất?] |
| Hero đã dominate? | [Share trong hero niche? Organic plateau chưa?] | [Keyword data, impression trend, market share] |
| User actual usage | [Users thực tế dùng feature nào nhiều nhất?] | [Analytics, session data, review sentiment] |
| Adjacent niches | [Niche nào liên quan có volume?] | [Keyword volume, competitor growth trong niche đó] |
| Product readiness | [App có feature tốt cho adjacent niche?] | [Feature completeness, user rating cho feature đó] |
| Competitor positioning | [Đối thủ nào đang chiếm niche nào?] | [Competitor ASO, messaging, download data] |
| Recommendation | [Giữ hero / Expand / Layer / Segment / Replace] | [Evidence chain cho recommendation] |
| Test design | [Cách validate trước khi commit] | [A/B test detail: variant, metric, timeline, success criteria] |
```

---

## Anti-patterns

| Anti-pattern | Mô tả | Tại sao sai |
|---|---|---|
| **Shift vì muốn đa dạng** | "Nên shift hero vì đã nói về Dictionary lâu rồi" | Không có evidence hero đã saturate. "Lâu" ≠ "saturate" |
| **List features thay vì chọn hero** | Marketing mention 10 features đều nhau | = Không có hero. User cần 1 lý do rõ ràng, không phải menu |
| **Shift đồng loạt all markets** | "Đổi hero toàn cầu" | Mỗi market ở stage khác nhau. VN có thể Dominance (cần shift), JP có thể Growth (cần giữ hero) |
| **Copy hero của đối thủ** | "Đối thủ dùng JLPT làm hero, mình cũng nên" | Đối thủ có context khác. Hero phải dựa trên OWN strength + market demand, không phải mimicry |
| **Shift messaging trước product** | Marketing nói "best JLPT app" nhưng JLPT feature chưa tốt | User thử → disappoint → bad reviews → net negative. Product readiness TRƯỚC messaging shift |
| **Đo hero mới bằng metric hero cũ** | Shift sang "Learn Japanese" hero nhưng vẫn đo bằng "dictionary" keyword ranking | Mỗi hero có keyword/metric riêng. Cần define success metrics cho hero mới |

---

## Integration với Mode B và Mode C

### Mode B — Positioning Strategy

**Bước 1 (Current Positioning Audit)** — thêm:
- Hero feature hiện tại per market là gì? Evidence?
- Hero đã saturate chưa? (trigger signals check)
- User actual usage có match hero message không?

**Bước 4 (Positioning Options)** — options có thể bao gồm:
- Option: Shift hero feature (nếu có trigger signals)
- Kèm: strategy nào (Expand / Layer / Segment / Replace), test design

### Mode C — Multi-channel Action Plan

**Bước 3 (Market Psychology Assessment)** — thêm:
- Per segment: hero feature nào match psychological barrier của segment đó?
- Channel messaging nên lead với hero feature nào per segment?
- Nếu segments khác nhau cần hero khác nhau → channel strategy phải segment-specific messaging

---

## Self-check

- [ ] Hero feature assessment có evidence (ASO data, usage analytics, keyword data), không phải assumption
- [ ] Adjacent niche assessment có data (search volume, competitor growth), không phải "nghe hợp lý"
- [ ] Product readiness đã verify trước khi recommend messaging shift
- [ ] Test design cụ thể (variant, metric, timeline, success criteria) cho mọi shift recommendation
- [ ] Không shift đồng loạt — per-market assessment riêng
- [ ] Messaging shift strategy rõ ràng (Expand / Layer / Segment / Replace) với rationale
