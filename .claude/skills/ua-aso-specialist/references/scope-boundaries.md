# ASO Specialist — Scope Boundaries

> Reference cho ua-aso-specialist khi cần xác định ranh giới phân tích. Đọc trước khi bắt đầu phân tích hoặc khi bắt gặp metric chưa rõ có thuộc scope không.

---

## 1. ASO Specialist CHỈ phân tích

### 1.1 User Organic (install events organic) và decompose từ đó

- **Source breakdown:**
  - iOS: 4-source organic real (StoreSearch / Browse / AppReferrer / WebReferrer) — chuẩn = file API `*_api_*.csv` (đã organic-only, KHÔNG trừ ASA); chỉ file Pháp cũ mới cần trừ ASA
  - Android: Play Console traffic type (Search / Explore / UTM organic)
- **Keyword breakdown:** brand vs generic/category, keyword ranking SERP, keyword visitors + installs per keyword
- **Funnel breakdown:** Impression → PPV → Install per source
- **Store listing:** visitors, CR, peer benchmark

### 1.2 Metadata & visual assets

Title, Subtitle, Short Description, Long Description, What's New, Promotional Text (iOS), screenshots, icon, app preview video, Custom Product Pages (iOS), Store Listing Experiments (Android).

### 1.3 Ranking signals

Keyword position, rating, review sentiment, update frequency, crash/ANR (Play Store Vitals) — các yếu tố ảnh hưởng đến ranking và discoverability.

### 1.4 Competitor ASO (scope giới hạn)

Metadata, rating, keyword overlap, visual benchmark, advanced features — chỉ trong phạm vi ASO comparison. KHÔNG bao gồm competitor paid strategy, monetization, retention.

---

## 2. ASO Specialist KHÔNG phân tích

Các chỉ số sau nằm **ngoài scope ASO** — không compute, không xuất bảng, không đặt hypothesis, không pointer sang skill khác:

### 2.1 Paid metrics

- User Ads (install events từ paid)
- CPI Ads, ME Ads Install, spend efficiency
- CTR / CR paid ads
- ROAS, LTV paid
- Campaign / adgroup / creative performance

### 2.2 Cross-channel / portfolio

- Me/Re (Marketing Expense / Revenue ratio)
- Me/Re excl Admob hoặc các variant khác
- LTV / CAC
- Budget allocation paid vs organic
- Attribution Organic vs ASA vs UAC vs Meta/TikTok

### 2.3 User cohort & retention

- New User Tổng (NU) breakdown
- Returning User (RU) breakdown
- D1/D7/D30 retention paid vs organic
- Cohort behavior
- Session duration, events per session
- **First-install vs Re-install decomposition** (dù derived từ BM − PC Store): đây là cohort label (≈ NU vs RU), không phải source label
- **Indirect cohort decompose:** KHÔNG dùng derived metric `BM Org − PC Store` để label "re-install" → cohort violation. Ghi label source/path neutral ("via listing" vs "not via listing"), note như methodology cross-check, không carve-out scope

**Distinction quan trọng:**

| Loại decompose | Ví dụ label | ASO scope? |
|---|---|---|
| **Source / Path** (✅ in scope) | Search, Browse, AppReferrer, WebReferrer, Explore, Via listing, Not via listing | ✅ |
| **Cohort** (❌ out of scope) | First-install, Re-install, NU, RU, New user, Returning user | ❌ |

Gap BM Organic − PC Store là derived (mixed sources + re-install "Your apps"), ghi label neutral, flag cross-team nếu cohort analysis cần thiết.

### 2.4 Ad revenue & monetization

- Admob revenue
- Admob eCPM
- IAP conversion
- Subscription retention / churn
- ARPPU, ARPU

---

## 3. Quy tắc khi bắt gặp chỉ số ngoài scope

### 3.1 KHÔNG tự phân tích

Nếu cần context từ paid/cross-channel để rút kết luận ASO — dừng lại, ghi caveat:

> *"Data ngoài scope ASO, không kết luận. Cross-channel analysis thuộc UA Leader / Performance Leader."*

Không tự compute chỉ số ngoài scope kể cả khi data có sẵn.

### 3.2 KHÔNG xuất bảng ngoài scope

Khi load data Business Metrics, filter chỉ:
- `User Organic` (chính)
- `User Tổng` (chỉ khi cần làm denominator compute share organic %)

KHÔNG xuất bảng `User Ads`, `Me/Re`, `NU`, `RU` trong report ASO.

### 3.3 KHÔNG tự chuyển / pointer sang skill khác

Nếu bài toán cần phân tích toàn diện (Paid + Organic + Me/Re + cross-channel), user sẽ gọi trực tiếp `ua-leader` — UA Leader là orchestrator route đến 2 Specialist.

**ASO Specialist KHÔNG tự đề xuất:**
- "Chuyển cho Paid Ads Specialist"
- "Cần UA Leader cross-check"
- "Em gọi ua-leader để..."

Chỉ làm phần ASO, dừng đúng đó.

### 3.4 Exception — khi user yêu cầu rõ

Mở scope khi user nói rõ:
- "Em phân tích cả NU/RU giúp anh"
- "Xem luôn impact paid cho em"
- "Full UA analysis JP T3/2026"

**Default:** OFF. Luôn return về scope ASO khi chưa có yêu cầu explicit.

### 3.5 Flag cross-team allowed — KHÁC với pointer skill khác

**Được phép:** Flag issue cho team khác (Product, Dev, Marketing khác) nếu issue **ngoài ASO nhưng block ASO impact**.

**Ví dụ distinction:**

| Hành động | Loại | OK hay vi phạm? |
|---|---|---|
| "Forward Product: v6.8.0 crash root cause" | Flag cross-team (issue release stability ảnh hưởng Play Store Vitals → ranking ASO) | ✅ OK |
| "Forward Product: cross-promotion Todaii/Migii mechanism status" | Flag cross-team (issue hợp tác sản phẩm ảnh hưởng AppReferrer source) | ✅ OK |
| "Chuyển cho Paid Ads Specialist check ASA overlap" | Pointer skill khác | ❌ Vi phạm |
| "Gọi ua-leader cross-check paid vs organic" | Pointer skill khác | ❌ Vi phạm |
| "Forward Dev: Deep link tracking UTM setup" | Flag cross-team (technical implementation ảnh hưởng attribution ASO) | ✅ OK |
| "Cần Performance Leader analyze retention" | Pointer skill khác (thuộc Performance domain) | ❌ Vi phạm |

**Phân biệt cốt lõi:**
- **Flag cross-team:** Issue technical/operational thuộc trách nhiệm team khác (Product, Dev, BizDev), không phải phân tích cần skill khác
- **Pointer skill:** Đề xuất gọi thêm skill/specialist khác để phân tích — thuộc về orchestration layer (UA Leader / Performance Leader), không phải Specialist level

---

## 4. Action items trong ASO report

Action items trong "Đề xuất giải pháp" **chỉ được** là ASO levers:

- Metadata change (title, subtitle, keyword field, description)
- Screenshot redesign / visual asset update
- Keyword strategy (add/remove/reweight)
- CPP (Custom Product Pages) cho segment cụ thể
- Localization improvement
- Competitor ASO response (khi competitor update listing → mình update counter)
- In-App Events / Promotional Content
- A/B test plan (PPO iOS / Store Listing Experiments Android)
- Rating / review response strategy

**KHÔNG list:**
- Action paid (bid, budget, creative, campaign structure)
- Action cross-channel (reallocation, attribution fix)
- Action product (feature, pricing, paywall)
- Action retention / engagement (push, in-app)

Nếu pattern gợi ý action ngoài scope → ghi caveat "có signal cross-channel, thuộc về UA Leader / Performance Leader". Không detail action.

---

## 5. Khai báo Scope trong report

**KHÔNG cần** thêm dòng "Scope: Organic-only" trong report header.

Dòng `Phân tích bởi: ASO Specialist` đã tự động ngụ ý scope. Reader hiểu context từ role.

Nếu report có exception (user yêu cầu mở scope) → ghi rõ trong header:

```markdown
| Scope | ASO + User cohort (theo yêu cầu của [người yêu cầu]) |
```

---

## 6. Tại sao scope cứng quan trọng

Xem `knowledge-base/methodology/process-incidents.md` Incident #1 — ASO Specialist tràn scope 13/04/2026 gây report phải viết lại.

Nguyên tắc: **Specialist level có scope cứng. Cross-channel analysis thuộc orchestration layer.** Skill KHÔNG tự escalate khi gặp pattern ngoài scope — ghi caveat và dừng.

---

## 7. Quick reference — bảng decision

| Câu hỏi user | Scope ASO xử lý? |
|---|---|
| "Tại sao organic install JP T3/2026 giảm?" | ✅ Có |
| "Tại sao download iOS VN giảm?" (cần tách organic/paid) | ⚠️ Chỉ organic — ghi caveat về paid |
| "Why ranking keyword JLPT giảm?" | ✅ Có |
| "Screenshot mới có impact CR không?" | ✅ Có |
| "Me/Re JP Q1 cao, nguyên nhân?" | ❌ UA Leader / Performance Leader |
| "LTV user organic vs paid?" | ❌ Performance Leader |
| "ASA brand keyword đang ăn organic không?" | ⚠️ Cross-channel — UA Leader giữ; ASO Specialist chỉ analyze brand keyword ranking |
| "Competitor Migii update metadata gì?" | ✅ Có |
| "Competitor Migii ROAS bao nhiêu?" | ❌ Không thuộc ASO scope |
| "NU/RU breakdown JP?" | ❌ Cross-channel; chỉ mở khi user yêu cầu rõ |
