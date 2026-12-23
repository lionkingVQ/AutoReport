# Cross-Channel Framework — Paid ↔ Organic Coordination Protocol

> Reference cho UA Leader khi thực hiện Mode 2 (Cross-Channel Analysis) hoặc Bước 5 (Cross-Skill Coordination) trong bất kỳ mode nào.

---

## Mục đích

Định nghĩa cách 2 specialist (ua-paid-ads-specialist & ua-aso-specialist) chia sẻ insight
cho nhau thông qua UA Leader. Mỗi insight phải có signal cụ thể (có số liệu) và action
cụ thể (có thể thực thi ngay).

---

## Direction A — Paid Ads → ASO

Paid Ads Specialist phát hiện signal → UA Leader chuyển đến ASO Specialist/Producer.

| # | Signal từ Paid Ads | Điều kiện trigger | Action cho ASO | Expected metric impact |
|---|-------------------|-------------------|---------------|----------------------|
| A1 | Creative với hook X có IPM top 20% | IPM > 2× median, spend > $100, > 7 ngày | ASO Producer: test hook tương tự trong 3 screenshot đầu | Store CTR (search results) |
| A2 | Keyword Y spend cao + CVR cao trên ASA | CVR > benchmark 1.5×, spend > $200/tuần | ASO Specialist: đảm bảo keyword Y trong metadata; tạo CPP nếu chưa có | Organic ranking keyword Y + paid CVR qua CPP |
| A3 | Nhóm keywords cùng intent có total spend cao | Tổng spend nhóm > $500/tuần | ASO Specialist: tạo CPP chung cho nhóm keyword đó | Paid CVR trên nhóm + organic discoverability |
| A4 | Audience segment Z convert tốt nhất | CR segment Z > 1.3× average segment | ASO Specialist: review listing messaging — align với pain points segment Z | Store CR overall |
| A5 | Video ad format demo outperform static | IPM video > 1.5× IPM static, > 14 ngày | ASO Producer: tạo app preview video với approach tương tự | Store CR + time on page |
| A6 | Seasonal creative "X" hiệu quả | CTR seasonal > CTR evergreen 1.2×, in-season | ASO Specialist: update seasonal metadata + In-App Events | Organic impressions seasonal keywords |
| A7 | Creative angle A thất bại | CTR < 50% benchmark, spend > $100, > 7 ngày | ASO: **TRÁNH** angle tương tự trong screenshot/metadata | Avoid wasted A/B test |
| A8 | CTA copy "X" outperform | CTR variant A > B by 15%+, stat sig | ASO Producer: test CTA tương tự trong screenshot captions | Store CTR |
| A9 | Market X có CPI giảm (audience chưa saturated) | CPI giảm >10% MoM, impression share < 80% | ASO Specialist: optimize listing market X (opportunity) | Organic + paid volume market X |
| A10 | Retargeting creative highlight feature F hiệu quả | Re-engagement rate > benchmark | ASO: ensure feature F visible trong screenshots | Store CR from browse/referral |

---

## Direction B — ASO → Paid Ads

ASO Specialist phát hiện signal → UA Leader chuyển đến Paid Ads Specialist.

| # | Signal từ ASO | Điều kiện trigger | Action cho Paid Ads | Expected metric impact |
|---|--------------|-------------------|--------------------|-----------------------|
| B1 | Store CR cải thiện sau metadata change angle X | CR Δ > +5%, > 7 ngày, A/B test hoặc before/after | Paid Ads: test creative với hook/angle tương tự | Ad CTR + IPM |
| B2 | Keyword Z organic rank cao, không có paid presence | Rank top 10, monthly search > 100 | Paid Ads: defensive bid keyword Z (brand protection) | Giữ market share keyword Z |
| B3 | Competitor launch CPP targeting keyword W | Phát hiện qua search result monitoring | Paid Ads: tăng bid keyword W, test counter-creative | Giữ impression share keyword W |
| B4 | Store A/B test: screenshot format B thắng | Statistical significance reached | Paid Ads: align ad end-card/landing creative với format B | Post-click CR consistency |
| B5 | Reviews highlight tích cực feature F | Sentiment score feature F > 4.0, > 20 mentions | Paid Ads: tạo creative nhấn mạnh feature F | CTR + IPM (social proof) |
| B6 | Content angle tương tự KHÔNG convert trên store | Store A/B test rejected, hoặc CR drop khi thay đổi | Paid Ads: **PUSHBACK** — không scale creative angle đó | Avoid wasted spend |
| B7 | CTR đến Product Page tăng sau đổi icon/short desc | CTR Δ > +5%, > 14 ngày | Paid Ads: review hook creative, cân nhắc hook tương tự | Ad CTR |
| B8 | Rating drop < 4.0 ở market | Rating giảm > 0.3 stars, hoặc xuống dưới 4.0 | Paid Ads: **GIẢM spend tạm** market đó (store CR sẽ giảm) | Avoid CPI spike |
| B9 | Organic keyword "X" trending (search volume tăng) | Volume tăng > 30% MoM | Paid Ads: bid keyword X nếu chưa có, ride trend | Capture trending demand |
| B10 | ASO phát hiện competitor thay đổi metadata aggressively | Competitor update title/subtitle/keyword field | Paid Ads: monitor CPI impact, tăng bid nếu cần | Defend ranking |
| B11 | In-App Event/Promotional Content live | ASO deploy event trên store | Paid Ads: align campaign timing + messaging | Cross-channel consistency |

---

## Direction C — Shared Intelligence

Signal ảnh hưởng CẢ HAI bên → UA Leader broadcast đến cả 2 specialist.

| # | Signal chung | Điều kiện | Action ASO | Action Paid Ads |
|---|-------------|-----------|-----------|----------------|
| C1 | Seasonal spike search volume market X | Volume tăng > 50% vs 4-week avg | Update metadata seasonal keywords + In-App Events | Tăng budget market X, create seasonal creatives |
| C2 | Competitor Y launch aggressive campaign | CPI market tăng > 15% hoặc organic ranking giảm | Monitor ranking impact, strengthen metadata | Monitor CPM/CPI increase, adjust bidding |
| C3 | Product update feature mới | Release notes confirm new feature | Update screenshots + description feature mới | Create feature-specific creative |
| C4 | Pricing change (trial, discount, promotion) | Product team confirm pricing change | Update promotional text + In-App Events | Align ad copy với new pricing/offer |
| C5 | Rating recovery > 4.3 sau period thấp | Rating tăng > 0.3 stars, stable > 2 tuần | Highlight rating improvement trong listing | Resume/scale spend market đó |
| C6 | New market launch | Team decision mở market mới | Full ASO localization + listing setup | Test campaigns market mới, low budget |
| C7 | Algorithm update (Apple/Google store) | Industry reports hoặc ranking anomalies | Review metadata compliance, test impact | Monitor store CR impact on paid traffic |
| C8 | Market Position = Dominant (share > 50%) | Bước 1.5 Market Position Assessment | Chuyển sang maintenance mode — defend metadata, monitor rankings | **GIẢM budget** — chỉ defense bids. Shift budget sang market Challenger |
| C9 | Competitor bid war detected (xem Mode 3B) | CPI tăng >20% + competitor new/aggressive | Strengthen metadata defensively, monitor keyword displacement | Quyết định fight/retreat/pivot (xem Competitor Bid War framework) |

---

## Format chuẩn cho mỗi insight

```
[CROSS-CHANNEL INSIGHT — ID: {A/B/C}{number} | Direction: Paid→ASO / ASO→Paid / Shared]
Date: [dd/mm/yyyy]
Source: [skill + data cụ thể đã phát hiện signal]
Market: [market code]
Signal: [mô tả quan sát, BẮT BUỘC có số liệu + period]
Trigger condition: [tham chiếu bảng — điều kiện nào matched]
Recommended action: [action cụ thể cho bên nhận]
Expected impact: [metric nào + ước lượng mức cải thiện]
Priority: P0 (action ngay) / P1 (sprint này) / P2 (backlog)
Status: PENDING → ACKNOWLEDGED → IMPLEMENTED → TESTED → CONCLUDED
Evidence after implementation: [cập nhật khi có kết quả]
```

---

## Format Pushback

Khi bên nhận có data NGƯỢC lại signal → bắt buộc pushback thông qua UA Leader:

```
[PUSHBACK — Response to: {insight ID}]
Date: [dd/mm/yyyy]
From: [skill pushback]
Reason: [data/evidence cho thấy action đề xuất không phù hợp]
Counter-evidence: [số liệu cụ thể, period, source]
Alternative: [đề xuất thay thế nếu có]
Decision: BLOCK (không thực hiện) / MODIFY (thay đổi scope) / ESCALATE TO SẾP
```

**Quy tắc xử lý pushback:**
- UA Leader nhận pushback → review counter-evidence
- Nếu counter-evidence thuyết phục → BLOCK hoặc MODIFY action
- Nếu cả 2 bên có evidence ngang nhau → ESCALATE TO SẾP
- UA Leader KHÔNG tự override pushback khi không có data vượt trội hơn

---

## Quy trình áp dụng Direction tables

1. **Nhận output từ specialist** (report hoặc analysis)
2. **Scan output tìm signals** matching bảng A/B/C — check điều kiện trigger
3. **Với mỗi signal matched:**
   - Tạo entry `[CROSS-CHANNEL INSIGHT]` theo format
   - Gửi đến specialist bên nhận
4. **Specialist bên nhận** review → ACKNOWLEDGE hoặc PUSHBACK
5. **Nếu ACKNOWLEDGE** → chuyển sang IMPLEMENTED khi thực thi
6. **Nếu PUSHBACK** → UA Leader arbitrate
7. **Sau implementation** → đo impact, update status → TESTED → CONCLUDED

---

## Tracking & KB Integration

- Mọi insights ở status CONCLUDED (cả thành công và thất bại) → em-thu-ky ghi
  `knowledge-base/insights/` với tag `[cross-channel]`
- Patterns mới phát hiện ngoài bảng A/B/C → UA Leader đề xuất bổ sung vào reference
  này cho lần phân tích sau
- Insights PENDING > 2 tuần → UA Leader flag trong report tiếp theo

---

## Ví dụ real-world Mazii

### Ví dụ 1: Paid→ASO (A2 + A3)

```
[CROSS-CHANNEL INSIGHT — ID: A2 | Direction: Paid→ASO]
Date: 15/03/2026
Source: ua-paid-ads-specialist, ASA JP report T3/2026
Market: JP
Signal: Keyword "日本語辞書" có spend $450/tuần, CVR 45% (benchmark JP: 30%).
  Nhóm keyword liên quan "辞書アプリ", "漢字辞典" tổng spend $800/tuần.
Trigger condition: CVR > benchmark 1.5× (45/30 = 1.5), spend > $200/tuần
Recommended action: ASO Specialist kiểm tra keyword "日本語辞書" trong metadata.
  Nếu chưa có trong title/subtitle → bổ sung. Tạo CPP cho nhóm 辞書 keywords.
Expected impact: Organic ranking "日本語辞書" cải thiện → giảm dependency vào paid;
  CPP tăng CVR paid thêm 5-10%.
Priority: P1
Status: PENDING
```

### Ví dụ 2: ASO→Paid (B1)

```
[CROSS-CHANNEL INSIGHT — ID: B1 | Direction: ASO→Paid]
Date: 20/03/2026
Source: ua-aso-specialist, ASO audit JP Q1/2026
Market: JP
Signal: Sau khi đổi subtitle từ "Japanese Dictionary" sang "日本語辞書 & 漢字学習",
  store CTR tăng từ 8.2% → 10.5% (+28%) trong 14 ngày.
Trigger condition: CR Δ > +5%, > 7 ngày, before/after comparison
Recommended action: Paid Ads test ad copy/hook nhấn mạnh "漢字学習" (Kanji learning)
  — angle này đang resonate trên store.
Expected impact: Ad CTR cải thiện 10-15% cho campaigns JP targeting 漢字-related keywords.
Priority: P1
Status: PENDING
```

### Ví dụ 3: Pushback

```
[CROSS-CHANNEL INSIGHT — ID: A1-VN-20260325 | Direction: Paid→ASO]
Date: 25/03/2026
Source: ua-paid-ads-specialist, VN campaign report T3/2026
Market: VN
Signal: Creative "Học tiếng Nhật siêu tốc — 30 ngày N5" có IPM 8.5 (median: 3.2),
  spend $150, > 10 ngày. Trigger condition A1: IPM > 2× median (8.5/3.2 = 2.66×).
Recommended action: ASO Producer test hook "30 ngày N5" trong screenshot đầu.
Priority: P1
Status: PENDING

[PUSHBACK — Response to: A1-VN-20260325]
Date: 26/03/2026
From: ua-aso-specialist
Reason: Store A/B test Q4/2025 đã thử angle "X ngày đạt NX" trên screenshot VN.
  Kết quả: CTR giảm 12% (stat sig). User VN trên store phản ứng tiêu cực với
  "lời hứa quá mức" — reviews đề cập "misleading".
Counter-evidence: A/B test ID #VN-2025Q4-03, 14 ngày, 50K impressions.
Alternative: Thay vì "30 ngày N5" → dùng angle "Luyện Kanji mỗi ngày" (softer promise,
  vẫn giữ essence "học nhanh"). Phù hợp với store audience VN.
Decision: MODIFY — đổi angle từ hard promise sang soft progress.
```
