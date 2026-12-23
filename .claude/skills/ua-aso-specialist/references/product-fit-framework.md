# ASO-Product Fit Framework & UA Store Funnel

> Reference cho UA ASO Specialist khi phân tích store funnel (impression → install) và đánh giá mức độ product-market fit qua ASO signals.

---

## Phan 1: UA Store Funnel — Hanh trinh user tren Store

### Funnel tong the

```
NGUON TRAFFIC
├── Search (user go keyword)
├── Browse/Explore (category, featured, editorial, tags)
├── Referral (external link, social, web, deep link)
└── Paid (Apple Search Ads, Google Ads, UA campaigns)
        │
        ▼
IMPRESSION — User nhin thay app trong ket qua
  Chi so: Impressions
  Yeu to: Keyword ranking, category ranking, editorial selection, tags
        │
        ▼
PRODUCT PAGE VIEW — User tap vao app, xem listing chi tiet
  Chi so: Product Page Views, CTR (= Page Views / Impressions)
  Yeu to: Icon, Title, FIRST 3 SCREENSHOTS (iOS), Rating stars, Subtitle
        │
        ▼
INSTALL — User quyet dinh cai
  Chi so: Installs, CR (= Installs / Page Views)
  Yeu to: Full screenshots, Description, Reviews, Video, Price, App size
        │
        ▼
POST-INSTALL — User dung app
  Chi so: D1/D7/D30 Retention, Uninstall rate, Session duration
  Yeu to: Product quality, Onboarding, Feature-promise match, Performance

  ⚡ FEEDBACK LOOP: Retention xau → Store giam ranking → Impression giam → Vong xoay di xuong
```

### Cach chan doan khi chi so giam

**Downloads giam:** Phan tach Downloads = Impressions x CTR x CR

| Trieu chung | Chan doan | Yeu to can check |
|-------------|-----------|------------------|
| **Impression giam** | Van de RANKING | Keyword nao mat rank? Metadata thay doi? Doi thu len? Algorithm update? Post-install signals xau? |
| **CTR giam** (Impression on, Page View giam) | Van de FIRST IMPRESSION | **3 screenshot dau** (iOS — day la nguyen nhan PHO BIEN NHAT), icon, rating stars hien thi, title |
| **CR giam** (Page View on, Install giam) | Van de THUYET PHUC | Full screenshots, description, reviews (dac biet negative gan day), video, price, app size |
| **Downloads tang nhung Retention giam** | Van de PRODUCT FIT | Expectation mismatch, thu hut sai user, keyword relevance thap |

### Phan tach theo nguon traffic

```
Δ Downloads = Δ Search + Δ Browse + Δ Referral + Δ Paid

Search funnel:   Keyword Rank → Search Impression → CTR → CR → Install
Browse funnel:   Category Rank → Browse Impression → CTR → CR → Install
Referral funnel: External Click → Store Page View → CR → Install
Paid funnel:     Ad Impression → Ad CTR → Store Page View → Store CR → Install
```

**Moi nguon co yeu to tac dong rieng:**

| Nguon | Impression driver | CTR driver | CR driver |
|-------|-------------------|------------|-----------|
| Search | Keyword ranking | Icon + Title + First 3 screenshots + Rating | Full listing |
| Browse | Category ranking, editorial, tags | Icon + Title + Rating | Full listing |
| Referral | External traffic volume | Store page appearance | Full listing + context tu source |
| Paid | Budget + bid + targeting | Ad creative + store listing | Ad-to-listing consistency |

---

## Phan 2: ASO-Product Fit

### Van de cot loi

```
ASO toi uu cho CR Install cao
  → Nhung user cai xong thay KHAC ky vong
  → Uninstall nhanh / Retention thap
  → Store phat hien "expectation mismatch"
  → Giam ranking → it organic → phai chi nhieu paid hon
  → VONG XOAY DI XUONG
```

**Day la van de QUAN TRONG NHAT trong ASO 2025-2026.** Store da chuyen tu thuong "nhieu install" sang thuong "dung install".

### Post-install Quality Signals

| Signal | Benchmark | Tac dong ranking |
|--------|-----------|-----------------|
| D1 Retention | >=30% | Duoi → canh bao |
| D7 Retention | >=10% | Duoi → giam ranking ro ret |
| D30 Retention | >=5% | Anh huong long-term visibility |
| Uninstall rate | <50% trong 7 ngay | Cao hon → penalty nang hon ca rating thap |
| Session duration | Phu thuoc category | Qua ngan → user khong tim duoc gia tri |
| Crash rate | <1% | Cao → giam ranking + bad reviews |
| Update frequency | <30 ngay | >90 ngay = risk, >180 ngay = penalty ro |

### CR vs In-app Health Matrix

```
                    In-app Health TOT           In-app Health XAU
Store CR CAO     ✅ IDEAL                     ⚠️ NGUY HIEM
                 (dung user, dung ky vong)     (CR cao nhung sai user → se bi phat)

Store CR THAP    🔧 CAN TOI UU LISTING        ❌ VAN DE SAN PHAM
                 (product tot, listing chua)    (ca listing lan product can sua)
```

### Cach danh gia Product Fit

#### 1. Expectation Audit
So sanh nhung gi metadata hua vs app thuc te:
- Screenshots highlight tinh nang nao? → Tinh nang do co on? (check reviews)
- Description noi "AI Translation" → Review co keu "translation sai"?
- Title noi "Free" → Co paywall ngay?
- Price model co ro rang trong listing?

#### 2. Install-to-Retention Ratio
- Downloads tang + retention on dinh = tot
- Downloads tang + retention giam = dang thu hut SAI user
- Downloads giam + retention tang = listing chua tot nhung product tot → toi uu listing
- Ca 2 giam = van de product

#### 3. Review Mismatch Detection
Scan reviews tim pattern:
- "not what I expected"
- "misleading", "khong nhu mo ta"
- "doesn't work like described"
- "thought it was free", "tuong la mien phi"
- "sao khac voi hinh"
- Phan nhom theo tinh nang → doi chieu voi screenshots/description

#### 4. Keyword-Product Relevance Score
Cham moi keyword:
- 10/10: Core feature (app lam chinh viec nay)
- 7-9/10: Strong feature (app co, dang tin cay)
- 4-6/10: Tangential (app ho tro nhung khong chuyen)
- 1-3/10: Irrelevant (chi de lay traffic)

**Trung binh <6 = canh bao mismatch risk**

Keyword relevance thap + rank cao = rui ro lon nhat — thu hut user co ky vong SAI

#### 5. Review Prompt Strategy (de xuat)
- Thoi diem tot: Sau khi user hoan thanh action co gia tri (tra xong tu, pass quiz, save flashcard)
- Thoi diem xau: Ngay khi mo app, khi dang lam viec, sau crash
- Review tot = rating velocity tang = ranking tang

---

## Phan 3: Advanced Features anh huong Product Fit

### Custom Product Pages (CPP) / Custom Store Listings
- Tao listing rieng cho tung segment → giam mismatch
- Vi du: CPP cho "JLPT students" co screenshot tap trung JLPT → dung user, dung ky vong
- Tu 2025: CPP xuat hien organic search (iOS)
- Toi da 70 CPP (iOS), Custom Store Listings (Android)

### In-App Events / Promotional Content
- Seasonal events tang engagement + re-engagement
- Duoc indexed → rank cho event-specific keyword
- Tang fresh signal cho algorithm

### A/B Testing
- Google Play: Store Listing Experiments (native)
- Apple: Product Page Optimization (PPO)
- Test 1 variable moi lan: icon, screenshots (first 3), short description
- Do CR thay doi → chon winner

### Store Featuring Eligibility
- Apple feature criteria: accessibility, privacy, design excellence, innovative APIs
- Google feature criteria: Android Vitals tot, target SDK moi, adaptive icons, large screen
- Duoc feature = massive organic boost

### Deep Link & Attribution
- Track nguon install: UTM links, deep links tu bio/web/social
- Biet nguon nao co retention tot nhat → dau tu them
- Nguon co retention xau → review messaging hoac ngung

### Seasonality
- Seasonal chung: New Year resolutions, Back-to-School (T8-T9), holiday sales
- Seasonal rieng app: tu KB insights hoac hoi user
- Truoc mua peak: refresh keywords + screenshots + tao In-App Event
