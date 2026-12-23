# Cập nhật Chiến lược Q2/2026 — Addendum

| | |
|---|---|
| **Report Date** | 14/04/2026 |
| **Base report** | [global_business_all_20260412_strategic-direction_2026-Q2.md](global_business_all_20260412_strategic-direction_2026-Q2.md) (12/04/2026) |
| **Bổ sung từ** | [JP Strategic Channel Analysis](jp_business_all_20260413_strategic-channel-analysis_2026-Q2.md) (13/04), [JP Organic Diagnostic Refactored](../UA/jp_ua_all_20260414_organic-diagnostic_2026-03_refactored.md) (14/04), [KOL Discovery EN](../Booking/en_social_all_20260414_kol-discovery_2026.md) (14/04), [Foreigner Research JP](../Research/jp_research_all_20260413_foreigners-in-japan.md) (13/04), [VN Learner Behavior](../Research/vn_research_all_20260413_japanese-learner-behavior.md) (13/04) |
| **Phân tích bởi** | Strategic Consultant (AI) |
| **Yêu cầu bởi** | Leader MKT - LuongTD |

> **Đọc cùng base report.** File này chứa: (1) Sửa lỗi The Evil flagged, (2) Cập nhật narrative từ data mới 13–14/04, (3) Đề xuất mới, (4) Cross-market Channel Role Matrix, (5) Master Action List cập nhật.
> **Sản phẩm:** Mazii (MA)

---

## 1. SỬA LỖI TỪ THE EVIL REVIEW

### 1.1 [CRITICAL] Gap Analysis bổ sung Web revenue ước tính

Base report so sánh Re iOS+Adr actual vs KPI total (bao gồm Web). Bảng dưới bổ sung cột adjusted:

| Market | Q1 iOS+Adr | Web % Re (ước tính) | Q1 Estimated Total | Q1 KPI | **Adjusted Gap** | Gap cũ (report 12/04) |
|--------|-----------|---------------------|--------------------|---------|-----------------|-----------------------|
| JP | 2.090M | ~4% | ~2.177M | 3.407M | **-36,1%** | -39% |
| VN | 855M | ~15% | ~1.006M | 1.024M | **-1,8%** | -17% |
| TW | 343M | ~3% | ~354M | 500M | **-29,2%** | -31% |
| ID | 211M | ~5% | ~222M | 356M | **-37,6%** | -41% |
| US | 77M | ~0% | ~77M | 88M | **-12,5%** | -13% |
| **Tổng** | **3.576M** | | **~3.836M** | **5.375M** | **-28,6%** | -33% |

**Thay đổi narrative:**
- **VN gap thực tế chỉ -1,8% (gần on-track)** — không phải -17%. VN Q2 urgency thay đổi: từ "fix gap" → "protect momentum + tận dụng JLPT season để vượt target"
- JP vẫn là market có gap lớn nhất (-36%), root cause vẫn là Admob structural decline
- TW, ID gap giảm nhẹ nhưng vẫn đáng kể

### 1.2 [MAJOR] JP iOS organic thực sự giảm — không phải attribution leakage

**Base report 12/04 ghi:** "ASC StoreSearch installs T3/2026 = 10.241 (+5,6% YoY). Organic iOS KHÔNG giảm thực sự. BusMetrics ghi nhận giảm do attribution leakage."

**Sửa (13/04 chiều — reconciliation 3-way confirm):** ASC raw data **BAO GỒM** ASA paid traffic. ASC StoreSearch "stable" vì ASA scale (+39% YoY conv) đẩy tổng tăng, che lấp organic real giảm.

| Metric | T3/2025 adj | T3/2026 | YoY |
|--------|------------|---------|-----|
| ASC StoreSearch raw | 9.696 | 10.241 | +5,6% (misleading) |
| ASC StoreSearch − ASA = **organic real** | 5.232 | 4.037 | **-22,8%** |
| BM User Organic | 214/d | 175/d | **-18,3%** |

**Kết luận:** iOS organic JP giảm thật ~22% YoY. Đây là vấn đề **ranking/visibility** (CR Impression→Install stable 3,44%), KHÔNG phải conversion listing.

**Implication cho JP actions:** Đề xuất JP-3 (Audit ASA Brand) quan trọng hơn — ASA scale vừa tốn tiền vừa che lấp organic decline signal. Đề xuất JP-4 (ASO monitor) cần đo đúng metric: **ASC − ASA** chứ không phải ASC raw.

### 1.3 [MAJOR] Creative fatigue — bổ sung JP + VN (không chỉ TW)

Base report chỉ address creative refresh cho TW (TW-5). KB ghi nhận creative chưa refresh 11+ tháng, cùng 1 bộ cho tất cả market.

**Evidence JP:** Google Ads CPI +9,6% PoP dù spend +15,6% nhưng conversions chỉ +5,5% → diminishing returns có thể do creative fatigue.

**Bổ sung đề xuất:** Xem JP-7 và VN-4 trong Section 3.

### 1.4 [MAJOR] JP Golden Week — caveat cho tuần cuối T4

Golden Week: ~29/04–05/05. Education app AU giảm khi nghỉ lễ (KB insight verified).

**Ảnh hưởng:**
- ASO impact measurement tuần cuối T4 sẽ misleading (organic depressed do holiday, không phải ASO thất bại)
- ASA CPI có thể tăng (search volume giảm → bid competition tương đối tăng)

**Điều chỉnh:**
- **Shift ASO JP measurement sang tuần 1–2 T5** (post-Golden Week)
- Ghi caveat: "Tuần 29/04–05/05 = Golden Week → metrics JP depressed, KHÔNG đánh giá ASO/campaign performance dựa trên data tuần này"

### 1.5 [MINOR] TW Transfer estimate — điều chỉnh conservative

Base report estimate Transfer TW capture 20–40% Re. VN case rất đặc thù (sinh viên quen chuyển khoản + ĐH promote). TW có thể prefer IAP/credit card.

**Điều chỉnh:** Estimate realistic 5–15% Re TW (conservative). 20%+ cần evidence từ user research TW.

---

## 2. CẬP NHẬT TỪ DATA MỚI 13–14/04

### 2.1 JP — Organic Diagnostic Refactored (14/04)

**Phát hiện chính:**

| Platform | Organic Drop YoY | Driver chính | % Platform Drop | ASO-addressable |
|----------|-----------------|-------------|-----------------|-----------------|
| iOS | -18,3% (BM), -22,6% (ASC) | StoreSearch -39/d (80%) + AppReferrer -10/d (21%) | 100% | ~80% (StoreSearch) |
| Android | -48,0% | **"Not via listing" -166/d (81%)** + Search listing -28/d (14%) | 100% | **~19% only** |

**Insight quan trọng cho strategy:**
1. **Adr organic decline 81% NGOÀI ASO scope** — "Not via listing" = re-install path + attribution variance. Cần Performance Leader / Growth Strategist investigate, không phải ASO fix
2. **Adr Store CR giảm -4,05pp YoY (gap vs peers -27pp)** → cần A/B test elements above-fold (icon, screenshots, title) thay vì chỉ metadata
3. **Decision gate P0:** Cần Sensor Tower Historical keyword data trước khi deploy metadata incremental — verify Mazii có reachable top 20 hay bị dominated

### 2.2 JP — Foreigner Research cập nhật (13/04)

Số liệu foreigners tại Nhật cập nhật chính xác hơn (Japan Immigration Bureau 2025):

| Metric | Ước tính cũ (brainstorm 13/04) | Data chính thức |
|--------|-------------------------------|-----------------|
| Tổng foreign residents | không có | **4,13 triệu** (record, +9,5% YoY) |
| Chinese | ~780K | **930K** (#1) |
| Vietnamese | ~520K | **681K** (#2) |
| Korean | ~430K | **407K** (#3) |
| Filipino | không ghi | **356K** (#4) |
| Nepalese | không ghi | **300K** (#5) |

**HVU ranking mới:** VN all-visas #1 (defend) → **Nepalese students #2** (+71% YoY, segment mới chưa cover) → CN students+engineer #3 → ID TITP #4 → Filipino EPA #5

### 2.3 EN/JP — KOL Discovery (14/04)

50 KOL/KOC tiếng Anh đã được identify, phân loại:
- **Dạy tiếng Nhật (YouTube):** 17 creators — Sayaka 1.43M, Dogen 620K, Japanese Ammo 570K...
- **Dạy tiếng Nhật (TikTok/IG):** 11 creators — Kristine Fel 2.1M, Taka Nihongo Dojo 1.5M...
- **Life in Japan / Văn hóa (YouTube):** 10 creators — Paolo fromTOKYO 3.7M, Abroad in Japan 3.1M...
- **Life in Japan (TikTok/IG):** 5 creators
- **Podcast + Blog:** 7 creators

**Implication:** JP Channel Analysis Direction 1 ("Life in Japan" KOL) giờ có pipeline cụ thể — có thể chuyển từ "explore hypothesis" sang "pilot Q2".

### 2.4 VN — Japanese Learner Behavior Research (13/04)

| Insight | Số liệu | Implication Q2 |
|---------|---------|---------------|
| Market size VN | 164.495 người học (JF 2024, #6 thế giới) | Pool addressable rõ ràng |
| Du học sinh VN tại Nhật | 40.323 (+11% YoY, #2 sau TQ) | Segment cross-market VN↔JP growing |
| Lao động VN đi Nhật | ~44.000/8 tháng đầu 2025 | Pipeline lao động (JP Direction 2) có demand data |
| 3 JTBD | "Kiếm sống ở Nhật" / "Len lên nghề" / "Giải trí có chiều sâu" | Job 3 = TikTok organic (free reach), Job 1+2 = paid ads |
| Channel gap | TikTok = yếu (layer 1 discovery) | Cơ hội: mở TikTok organic content |
| Trigger calendar mới | XKLĐ pre-departure T7-T9, Tuyển dụng T3-T5 | 2 windows chưa tận dụng — T5 (tuyển dụng peak) overlap Q2 |
| Dungmori | Not competitor (course, not dictionary). Partner potential | Explore KOL collab |
| Lương ngành Nhật | Fresh grad 11-17M, BrSE 25M+ | ROI rõ ràng → willingness to pay premium |

---

## 3. ĐỀ XUẤT MỚI (bổ sung base report)

### JP-7: Creative refresh JP — Paid Ads + ASO screenshots

| | |
|---|---|
| **Tại sao làm** | Creative chạy từ đầu 2025 (~14 tháng). Google Ads CPI +9,6% PoP nhưng conversions chỉ +5,5% — dấu hiệu creative fatigue. Khi reallocate budget FB→Google/ASA (JP-1), creative cũ → CPI Google/ASA cũng sẽ tăng dần. Đồng thời, Adr Store CR gap vs peers -27pp → screenshots/icon là suspect #1. |
| **Làm gì** | (1) A/B test Google Ads creative mới: OCR-focused (Direction 4 từ JP Channel Analysis) vs generic. (2) Play Store Listing Experiment: test screenshots mới (OCR context: siêu thị, menu, tin nhắn). (3) Không commit full — test 2 tuần, so CPI + CTR + Store CR. |
| **Khi nào** | T5/2026 (sau Golden Week, đo kết hợp với ASO measurement) |
| **Ai** | UA Team + Copywriter |
| **Đo lường** | CPI Google Ads giảm >10% với creative mới. Store CR Adr tăng >1pp. |
| **Nếu sai** | Nếu creative mới không cải thiện CPI/CR sau 2 tuần → vấn đề không phải creative, có thể là market dynamics (competitive pressure). |
| **Confidence** | Trung bình — creative fatigue là hypothesis hợp lý nhưng chưa isolate từ other factors |

### JP-8: Pilot "Life in Japan" KOL (2–3 creators từ discovery list)

| | |
|---|---|
| **Tại sao làm** | 50 EN KOL/KOC đã identify (14/04). "Life in Japan" creators có audience = người đang ở hoặc chuẩn bị đến Nhật — đúng target JP. JP = 57% revenue nhưng channel mix hẹp nhất (chỉ Paid Ads + ASO + social spillover). KOL là channel mới chưa thử cho JP. |
| **Làm gì** | Pilot 2–3 creators: (1) 1 "Life in Japan" YouTube (VD: Paolo fromTOKYO 3.7M hoặc Abroad in Japan 3.1M — reach lớn, audience relevant). (2) 1 "Learn Japanese" teacher (VD: Sayaka 1.43M hoặc Japanese Ammo 570K — JLPT seasonal timing). (3) 1 micro-creator TikTok (VD: Ken Solo Japanese Style 399K — cost thấp, test mechanism). Nội dung: review/mention Mazii tự nhiên trong video (OCR demo, dictionary use case). UTM tracking per creator. |
| **Khi nào** | T5 outreach → T6 content live (trùng JLPT season peak) |
| **Ai** | Social Booking Specialist + UA Leader coordinate |
| **Đo lường** | Installs via UTM per creator. CPI per creator (budget ÷ installs). D7 retention KOL-acquired users (nếu tracking được). Target: CPI < ASA average (8.487). |
| **Nếu sai** | Nếu CPI per creator > 15.000 → KOL mechanism không cost-effective cho JP. Pivot sang content seeding (Direction 3: Pre-departure SEO). |
| **Confidence** | Thấp-Trung bình — chưa có benchmark cho KOL Mazii. Pilot budget nhỏ = risk thấp |

### JP-9: P0 — Sensor Tower Historical keyword data (prerequisite ASO)

| | |
|---|---|
| **Tại sao làm** | JP Organic Diagnostic (14/04) xác định decision gate: cần verify keyword ranking trajectory trước deploy metadata. Nếu Mazii đã bị dominated (ngoài top 50) trên generic keywords → metadata optimize sẽ không đủ, cần escalate UA Leader + UAC generic support. |
| **Làm gì** | (1) Export Sensor Tower Historical keyword data cho iOS + Android JP. (2) Verify: "辞書", "jlpt", "kanji", "japanese dictionary" — Mazii còn reachable top 20? (3) Leader MKT approve 1 trong 3 paths: (A) Reachable → proceed metadata, (B) Dominated → pause metadata, escalate UAC, (C) Mixed → selective. |
| **Khi nào** | T4 tuần 3 (trước ASO measurement tuần 1–2 T5) |
| **Ai** | UA Team (ASO) + Leader MKT approve |
| **Đo lường** | Data export hoàn thành. Path decision made. |
| **Confidence** | Cao — đây là prerequisite, không phải recommendation |

### VN-4: Creative refresh VN + test TikTok organic (Job 3)

| | |
|---|---|
| **Tại sao làm** | (1) Creative fatigue: bộ creative VN cũng ~14 tháng chưa refresh. (2) VN research 13/04 xác định TikTok là layer 1 discovery yếu nhất — người học VN discover tiếng Nhật qua TikTok trước (Nhật Ngữ Ohashi, Miki Chan, Hachang Mori) nhưng Mazii không có presence. Job 3 ("giải trí có chiều sâu" — anime/manga fan) phù hợp TikTok organic (free reach, không cần paid budget). |
| **Làm gì** | (1) **Creative refresh paid ads VN:** 3 creative sets mới theo 3 segments đã test (Expat OCR, JLPT "quên sạch", Job seeker "phỏng vấn đứng hình"). (2) **TikTok organic pilot VN:** 2–3 video/tuần edutainment (anime word-of-the-day, meme tiếng Nhật, "1 từ vựng từ [anime đang trending]"). Không cần budget — chỉ cần content creator + account. |
| **Khi nào** | Creative refresh: T5 (sau JLPT content T4). TikTok pilot: T5 bắt đầu |
| **Ai** | Copywriter (creative) + Social Media VN team (TikTok) |
| **Đo lường** | Creative: CPI VN giảm >15% với creative mới. TikTok: follower growth + video views + UTM installs (nếu link bio). |
| **Confidence** | Creative refresh: Trung bình-Cao (creative cũ → mới thường improve). TikTok: Thấp (chưa có benchmark, pilot) |

### VN-5: Explore Dungmori partnership/KOL collab

| | |
|---|---|
| **Tại sao làm** | Research 13/04 confirm: Dungmori = online course + JLPT prep ecosystem (Nihongo no Mori HN), KHÔNG phải đối thủ trực tiếp Mazii (khác vertical: course vs dictionary). Dũng Mori YouTube channel lớn, reach audience Job 2 ("len lên nghề"). Partnership cross-promote: Dungmori course + Mazii dictionary = complementary. |
| **Làm gì** | Q2 = explore: (1) Contact Dungmori team, đề xuất cross-promotion trial (Mazii mention trong video/khóa học, Dungmori feature trong Mazii community). (2) Nếu interest → pilot 1 video collab. |
| **Khi nào** | T5 contact → T6 trial (nếu agree) |
| **Ai** | Social Booking Specialist / Leadership |
| **Đo lường** | Response + agreement. Nếu pilot: UTM installs + engagement. |
| **Confidence** | Thấp — chưa contact, chưa biết willingness. Zero cost explore |

---

## 4. CROSS-MARKET CHANNEL ROLE MATRIX

> Bảng tổng hợp vai trò từng kênh per market. Mỗi ô có evidence. **Bảng này bổ sung cho base report (The Evil minor: thiếu Channel Role Matrix).**

### 4.1 Paid Channels

| Channel | JP | VN | TW | ID | US |
|---------|----|----|----|----|-----|
| **ASA (iOS)** | Acquisition #1 iOS. CPI 8.487, 48% budget. JLPT keywords CPI thấp nhất. Brand 47% budget — cannib risk | Nhỏ. CPI thấp ~1.700. Underspend vs KPI | Acquisition. CPI 13.422 (Max Conv overbid). Discovery CPI 6.268 historical | Mới start iOS. Volume nhỏ | GTM. CPI cao ~10K+ |
| **Google Ads (Adr)** | Acquisition #2. CPI 7.534, 45% budget. Conv +5,5% vs spend +15,6% → creative fatigue? | Nhỏ. Part of ME underspend | Residual 20% budget. CPI 6.924, still efficient | Main paid channel. CPI 1.104, volume driver | GTM. Budget nhỏ |
| **Facebook** | **Kill (JP-1)**. CPI 14.871, 70 iOS installs. Budget quá thấp cho algo | Nhỏ. 5 segments creative đã test | Main paid 51% budget. CPI improving -37% YoY | Không chạy | GTM |
| **TikTok** | Không chạy | Không chạy paid | Không chạy | Không chạy | Không chạy |

### 4.2 Organic Channels

| Channel | JP | VN | TW | ID | US |
|---------|----|----|----|----|-----|
| **ASO iOS** | Score 48/100. Deploy JP metadata 09/04. Organic real -22,8% YoY → ranking issue | VN organic ~73%. ASO adequate | PPV Rate -3,75pp. Metadata tiếng Anh → **P0 localize TW (TW-1)** | Chưa audit | Chưa audit |
| **ASO Android** | Score 52/100. Deploy 09/04. Generic kw mất 80-95%. Store CR gap -27pp vs peers | Organic ~65-75% user | Chưa localize Traditional Chinese | Organic -59% YoY. **P1 audit (ID-3)** | Chưa audit |
| **Social (own)** | **Không có social JP riêng** — dựa vào spillover | FB VN main. ER sụt 45% (2.62→1.45%). 7 proposals pending | IG TW 424 posts. **AppReferrer = 54% organic iOS** (social = acq #1) | IG ID 380 posts. Chưa audit | IG EN 275, FB EN 178 posts. Coverage hạn chế |
| **Social spillover → JP** | VN 40% reach đến JP. TW AppReferrer. ID/EN một phần | — | — | — | — |

### 4.3 New/Experimental Channels (Q2)

| Channel | JP | VN | TW | ID | US |
|---------|----|----|----|----|-----|
| **KOL** | **NEW: Pilot "Life in Japan" EN KOL (JP-8)**. 50 creators identified | **NEW: Explore Dungmori collab (VN-5)** | Chưa plan | Chưa plan | Dual benefit từ EN KOL pilot |
| **Partnership** | Pipeline lao động (Direction 2) — Q2 explore feasibility | Scale ĐH HCM/ĐN (VN-3) | Chưa plan | Chưa plan | Chưa plan |
| **SEO/Content** | Pre-departure SEO (Direction 3) — Q2 bắt đầu viết | Chưa plan | Chưa plan | Chưa plan | Chưa plan |
| **TikTok organic** | Không cần (spillover từ source markets) | **NEW: Pilot edutainment Job 3 (VN-4)** | Chưa plan | Chưa plan | Chưa plan |

---

## 5. MASTER ACTION LIST Q2/2026 — CẬP NHẬT

> Tổng hợp tất cả actions từ base report (12/04) + addendum (14/04). Actions mới đánh dấu **★**. Actions điều chỉnh đánh dấu **↻**.

### P0 — Làm ngay (Tuần 1–2 T4: 14–27/04)

| # | Action | Market | Ai | Ghi chú |
|---|--------|--------|----|----|
| JP-1 | Kill FB JP → reallocate 7,3M/tháng sang Google + ASA JLPT | JP | UA Team | — |
| JP-6 | Escalate KPI Admob gap cho Leadership | JP | Leader MKT | Reframe: "cần thêm ~575 FO/tháng subscription = bù Admob" |
| TW-1 | Localize metadata iOS + Android TW bằng Traditional Chinese | TW | UA Team + TW reviewer | — |
| ★ JP-9 | Sensor Tower Historical keyword data — prerequisite cho ASO decisions | JP | UA Team | Decision gate: Reachable / Dominated / Mixed |

### P1 — Tuần 3–4 T4 (28/04–11/05) — Lưu ý Golden Week 29/04–05/05

| # | Action | Market | Ai | Ghi chú |
|---|--------|--------|----|----|
| JP-2 | Tăng ASA JLPT budget 20→35% | JP | UA Team | Budget shift T5 (sau Golden Week) nếu CPI spike tuần GW |
| JP-3 | Audit ASA Brand keywords — tách defense vs overbidding | JP | UA Team | — |
| ↻ JP-4 | Monitor ASO JP impact — **đo ASC−ASA (organic real), KHÔNG đo ASC raw. Shift measurement sang tuần 1–2 T5 (post-Golden Week)** | JP | UA Leader | Corrected methodology + timing |
| TW-2 | Giảm ASA Max Conv 50%, restore Discovery campaign | TW | UA Team | — |
| TW-3 | Meeting alignment UA + Social: AppReferrer = 54% organic iOS TW | TW | UA Leader + Social Leader | Social TW = acquisition channel #1 |
| ID-1 | Wait T4 clean data (first clean month post-Ramadan) | ID | UA Leader | End of month review |
| ID-3 | ASO + Social audit ID (Play Store + App Store + IG 380 posts) | ID | ASO Specialist + Social Auditer | — |
| VN-1 | Duyệt Social VN proposals (Engage + JLPT + Sale giảm) | VN | Leader MKT approve | — |

### P1 — T5/2026: JLPT wave + creative + KOL

| # | Action | Market | Ai | Ghi chú |
|---|--------|--------|----|----|
| JP-5 | FO decline investigation → Growth Strategist + Monetization | JP | Growth + Monetization | — |
| ★ JP-7 | Creative refresh JP: A/B test OCR-focused creative + Play Store screenshot experiment | JP | UA Team + Copywriter | Post-Golden Week, combine with ASO measurement |
| ★ JP-8 | Pilot 2–3 "Life in Japan" EN KOL (outreach T5, content live T6) | JP/EN | Social Booking + UA Leader | Từ KOL Discovery list. UTM per creator |
| VN-2 | JLPT sale campaign + push notification (peak T6, 2–4 tuần trước thi 06/07) | VN | Monetization + In-App MKT + Copywriter | Nếu "Đề kiểm tra JLPT" launch cuối T5 → bundle |
| ★ VN-4 | Creative refresh VN (3 sets per segment) + TikTok organic pilot edutainment | VN | Copywriter + Social VN | Creative: 3 segments đã test. TikTok: 2-3 video/tuần |
| TW-5 | Refresh creative Facebook TW (localize Traditional Chinese) | TW | UA Team + Copywriter | — |
| ID-2 | Evaluate price increase 20% dựa T4 clean data | ID | Monetization + Leadership | Phased +10% → monitor → +10% |

### P2 — T5–T6/2026: Scale + explore

| # | Action | Market | Ai | Ghi chú |
|---|--------|--------|----|----|
| VN-3 | Explore university partnership scale (HCM + Đà Nẵng) | VN | Leadership | Q2 = research phase |
| ★ VN-5 | Explore Dungmori partnership/KOL collab | VN | Social Booking / Leadership | Contact T5, trial T6 nếu agree |
| TW-4 | Push Transfer payment development — target trước JLPT T7. **Estimate adjusted: 5–15% Re TW (không phải 20–40%)** | TW | Leader MKT → Product | — |

### P1 — T6/2026: Peak JLPT + optimize

| # | Action | Market | Ai | Ghi chú |
|---|--------|--------|----|----|
| JP-4b | Submit In-App Event JLPT iOS JP (event 06/06→06/07) | JP | UA Team + Dev | First-mover (Migii chưa dùng) |
| VN-2b | JLPT sale campaign VN peak (2–4 tuần trước thi) | VN | Monetization + In-App MKT | — |
| ID-2b | Execute price increase (nếu T4–T5 data OK) | ID | Product + Leadership | Rollback nếu CR giảm >20% |
| TW-3b | Đánh giá AppReferrer impact sau 2 tháng social coordination | TW | UA Leader + Social Leader | — |
| ALL | Q2 Strategic Review — prepare Q3 direction | All | Strategic Consultant | — |

---

## 6. TỔNG KẾT THAY ĐỔI SO VỚI BASE REPORT

| Mục | Base report 12/04 | Addendum 14/04 |
|-----|-------------------|---------------|
| VN gap KPI | -17% | **-1,8%** (include Web ước tính). Urgency: protect momentum, không phải fix gap |
| JP iOS organic | "Không giảm thực sự, attribution leakage" | **Giảm thật -22% YoY.** Vấn đề ranking/visibility |
| ASO JP measurement | Đo ASC raw, tuần 3-4 T4 | **Đo ASC−ASA, shift sang tuần 1-2 T5 (post-Golden Week)** |
| Creative refresh | Chỉ TW (TW-5, P2) | **Cross-market: JP-7 (P1 T5) + VN-4 (P1 T5) + TW-5** |
| KOL channel | "Direction 1: explore" (JP Channel Analysis) | **JP-8: Pilot 2-3 creators (P1 T5-T6)**. Pipeline 50 creators sẵn sàng |
| TW Transfer estimate | 20-40% Re | **5-15% Re** (conservative) |
| Channel Role Matrix | Không có | **Có** (Section 4) |
| Actions tổng | JP 6 + VN 3 + TW 5 + ID 3 + US 1 = 18 | JP **9** + VN **5** + TW 5 + ID 3 + US 1 = **23** |
| New actions | — | JP-7, JP-8, JP-9, VN-4, VN-5 = **5 actions mới** |

---

## 7. RISKS CẬP NHẬT

Bổ sung 2 risks mới:

| # | Risk | Probability | Impact | Mitigation |
|---|------|------------|--------|-----------|
| 7 | **JP organic decline là demand shrink (không phải ranking issue)** | Thấp-TB | Cao — ASO sẽ không fix | Cross-check: nếu competitor Migii/Todaii cũng giảm DL YoY → demand issue. Sensor Tower data (JP-9) sẽ clarify |
| 8 | **KOL pilot không có attribution rõ ràng** | TB | Thấp — budget pilot nhỏ | UTM mandatory. Track D7 retention. Nếu không attribute → mechanism unclear, defer scale |

---

*Quality gate: Anti-rationalization checklist passed. Mỗi recommendation mới có evidence chain + falsification condition. Corrections dựa trên data mới (13-14/04), không phải reinterpretation.*
