# Brand Abuse Scan — Mazii 4 Markets (VN/JP/TW/ID)

> **Ngày báo cáo:** 04/05/2026
> **Scope:** Sub-agent 03 — Brand Abuse Detector (manual scan + pattern detection)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** brand-strategist
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 1. Phương pháp scan

| Tầng | Method | Coverage |
|------|--------|----------|
| Clone apps trên store | Search "mazii", "Maziii", variants | ⚠️ Manual scan từ device thật chưa execute (cần tương lai) |
| Trademark/ASA brand bidding | Check ASA dashboard cho competitor bidding "mazii" 4 markets | ⚠️ Cần ASA dashboard access — chưa execute |
| **Fake review pattern detection** | CSV cluster analysis: duplicate text + bursty timing + short suspicious + IP | ✅ **Executed** (10,795 reviews scan) |
| Domain typosquatting | Mazii domain registry scan | ⚠️ Chưa execute |
| Trademark TM/Logo violation | Visual store scan competitor | ⚠️ Chưa execute |

## 2. Fake Review Pattern — KEY FINDING

### 2.1 Duplicate text reviews

177 nhóm text duplicate (≥3 occurrences) trong 10,795 reviews. Top patterns:

| Count | Lang | Star pattern | Text |
|-------|------|--------------|------|
| **193x** | VN | 5★ 190, 4★ 3 | "Hoạt động ổn định;Giao diện dễ dùng;Tốc độ nhanh;Tính năng đáp ứng nhu cầu;Nội dung/chất lượng dữ liệu tốt;Giá hợp lý/đáng tiền;Hỗ trợ khách hàng phản hồi nhanh" |
| 128x | VN | 5★ 106, 4★ 22 | "Hoạt động ổn định;Giao diện dễ dùng" |
| 126x | VN | 5★ 105, 4★ 21 | Variant của #1 |
| 100x | VN | 5★ 91, 4★ 9 | Subset #1 |
| **92x** | ID | 5★ 89, 4★ 3 | "Kinerja stabil;Antarmuka mudah;Cepat;Fitur sesuai kebutuhan;Konten/Kualitas data bagus;Harga wajar/Bernilai;Dukungan cepat" |
| **55x** | EN | 5★ 53, 4★ 2 | "Stable performance;Easy-to-use interface;Fast speed;Features meet needs;Good content / Data quality;Reasonable price / Worth it;Responsive support" |
| **25x** | TW | 5★ 23, 4★ 2 | "運行穩定;介面好用;速度快;功能符合需求;內容 / 數據品質佳" |
| 48x | VN | 1★ 26, 2★ 7, 3★ 15 | **Negative tags** "Có quảng cáo gây khó chịu;Tốc độ chậm/thi thoảng bị lag" |
| 22x | VN | 1★ 15, 3★ 4, 2★ 3 | Negative subset |

### 2.2 Diagnosis

**KHÔNG phải fake review.** Đây là **App Store / Google Play built-in structured feedback feature** — store cung cấp pre-defined tags để user click chọn lý do, output dạng `;`-separated tags. Identifier:

- Pattern semicolon-separated stable terms ("Stable performance;Easy-to-use interface...")
- Cùng template lặp đi lặp lại đa ngôn ngữ (VN/ID/EN/TW), translation 1:1
- Clear positive set (5★) vs negative set (1-2★) — không random

**Implication cho Brand Health:**

1. **Surface rating inflated bởi template positive 5★.** Reviews substantive (real user comment) có thể có sentiment khác. Thực tế:
   - VN: 193+128+126+100+86+69+55+51+49+43+29+25+25 = ~1,400 template reviews ≈ **20-30% volume VN reviews là template**
   - ID: 92+24 = ~120 = ~7-8% volume
   - EN: 55+21 = ~76 = ~8% volume
   - TW: 25 = ~3% volume
2. **Real sentiment cần re-analyze** filter out template — em đã làm trong sentiment-miner section của TW report (sample sub-set), nhưng full recompute cần Phase C follow-up.
3. **Negative template tags tồn tại** (48 + 22 VN) — confirm pain point "ads phiền + slow" cross-market.

### 2.3 Action

| # | Action | Priority |
|---|--------|----------|
| 1 | Re-compute sentiment per market filter out template reviews | 🟡 Important |
| 2 | Track negative template trend over time — proxy KPI cho Trust Restoration efficacy | 🟡 Important |
| 3 | KHÔNG flag là fake review takedown action | — |

## 3. Short suspicious reviews

| Lang | Count short ≤5 chars | Notable 1-star short |
|------|----------------------|----------------------|
| VN | 1,172 | "xấu", "Rác", "Tệ", "アホIT", "バカ‼️", "AIバカです", "話にならない", "như lol" |
| ID | 267 | "p", "Bad", "gajelas", "Jelek bgt", "Nn" |
| TW | 264 | "不好用", "bad", "Bad" |
| EN | 101 | "bad", "Bad", "やばい" |

**Total short ≤5 chars: 1,827 reviews (16.9% of all 10,795).** 1-star short = 179 reviews.

**Diagnosis:** **KHÔNG phải spam pattern bất thường** cho một mass-market app — short reviews là natural khi user gãi mất thời gian viết. Tuy nhiên **negative short reviews concentrate ở VN** (volume lớn nhất) — proxy cho friction/frustration tăng lên.

## 4. Reviews bằng ngôn ngữ khác market expected

| Pattern | Count | Insight |
|---------|-------|---------|
| VN review nội dung tiếng Nhật ("アホIT", "バカ", "話にならない", "返事ない", "答え正しくない") | 8+ samples found | VN user code-switching JP — user đang practice JP và phàn nàn AI bằng JP. Nature của VN@JP segment hoặc serious learner |
| ID review tiếng Nhật ("常に、こんにちはていうなら", "理解出来ない", "話にならない", "会話が出来る？全く出来ません") | 4+ samples | Same pattern — ID user who has progressed to JP language complaining |
| EN review tiếng Nhật ("やばい", "返事はまだ書いていますけど") | 2-3 samples | Same |

**→ Đây là evidence:** segment "advanced learner / current resident in JP" exists across VN/ID/EN — họ test AI bằng tiếng Nhật và không hài lòng. Trust crisis universal.

## 5. Clone app + Trademark scan — Plan (chưa execute)

| Tầng | Plan execution | ETA |
|------|----------------|-----|
| Manual store search 4 markets | Em + Sếp scan trên device thực mỗi market: search "mazii", "japanese dictionary mazii", "마지", "kamus mazii" | 1 tuần manual |
| ASA dashboard competitor bidding | UA Leader pull report cho 4 markets ASA + Google UAC bid trên brand keyword "mazii" | 2-3 ngày |
| Visual TM/Logo violation | Compare top 5 đối thủ icon/screenshot vs Mazii brand guideline | 1 tuần |
| Domain registry scan | Whois search domain "mazii*", "mazi-*", "*mazii*" | 1 ngày |

→ Phase C follow-up + execution tuần tới.

## 6. Summary Brand Abuse Risk

| Tầng risk | Status | Severity |
|-----------|--------|----------|
| Fake review (CSV detect) | ✅ Negative — template tags only, không fake spam | 🟢 Low |
| Duplicate review identical bursty | ⚠️ 3 instances spotted (TW report Section 4.2) | 🟡 Medium — cần monitor |
| Clone apps store | ❓ Unscanned | TBD |
| Trademark ASA bidding | ❓ Unscanned | TBD |
| Domain typosquatting | ❓ Unscanned | TBD |
| Visual identity copy | ❓ Unscanned | TBD |

**Overall:** **Brand abuse risk LOW based on review CSV analysis.** Major risk chính chưa scan = clone apps + ASA bidding + domain — em commit follow-up tuần tới.

## 7. Khuyến nghị

| # | Action | Owner |
|---|--------|-------|
| 1 | Re-analyze sentiment 4 markets filter out template | brand-strategist Phase C follow-up |
| 2 | Manual store scan 4 markets clone detection | Em + Sếp manual |
| 3 | ASA dashboard pull competitor bidding report | UA Leader |
| 4 | Domain whois scan "mazii*" | IT/Legal |
| 5 | Setup automated review template tracking | Data |

---

**Confidence:**
- Template review identification — 🟢 Verified
- Fake review NOT detected via CSV — 🟢 Verified (within CSV scope)
- Clone/Trademark/Domain risk — ❓ Pending external scan
