# Mazii Android Japan — Deep Dive: Q1/2025 vs Q1/2026

| Metadata | |
|---|---|
| **Report Date** | 2026-04-13 |
| **Period** | Q1/2025 (Jan–Mar 2025) vs Q1/2026 (Jan–Mar 2026) |
| **Scope** | Mazii · Android · Japan market |
| **Nguon du lieu** | Play Console (Store JP, Keyword JP, TrafficType, UTM), Paid Ads cleaned |
| **Phan tich boi** | ua-aso-specialist (Claude) |
| **Yeu cau boi** | UA - TrungDT |

---

## MUC LUC

1. [Tong quan KPI](#1-tong-quan-kpi)
2. [Store JP — Monthly Breakdown](#2-store-jp--monthly-breakdown)
3. [TrafficType — Search / Explore / Ads](#3-traffictype--search--explore--ads)
4. [Keyword JP — Root Cause Organic](#4-keyword-jp--root-cause-organic)
5. [Paid Ads JP Android](#5-paid-ads-jp-android)
6. [UTM Sources](#6-utm-sources)
7. [Root Cause Hierarchy](#7-root-cause-hierarchy)
8. [Counter-signals — Brand Health](#8-counter-signals--brand-health)
9. [Action Plan](#9-action-plan)
10. [Phu luc — KB Context](#10-phu-luc--kb-context)

---

## 1. Tong quan KPI

### Store JP (country-level) — Q1/2025 vs Q1/2026

| Chi so | Q1/2025 (90 ngay) | Q1/2026 (90 ngay) | Delta |
|---|---|---|---|
| **Visitors** | 721,182 | 607,897 | **-15.7%** |
| **Installs** | 18,925 | 15,114 | **-20.1%** |
| **Conversion Rate** | 2.6% | 2.5% | -0.1pp |
| Visitors/ngay | 8,013 | 6,754 | -15.7% |
| Installs/ngay | 210 | 168 | -20.1% |

**Nhan xet:** Visitors giam 15.7%, Installs giam 20.1%. CR giam nhe 0.1pp — cho thay van de chinh nam o LUONG TRAFFIC (visitors) chur khong phai kha nang chuyen doi cua store listing.

---

## 2. Store JP — Monthly Breakdown

| Thang | V (Q1/25) | I (Q1/25) | CR (25) | V (Q1/26) | I (Q1/26) | CR (26) | Delta V | Delta I |
|---|---|---|---|---|---|---|---|---|
| T1 (Jan) | 249,620 | 6,250 | 2.5% | 168,070 | 4,351 | 2.6% | **-32.7%** | **-30.4%** |
| T2 (Feb) | 238,470 | 6,163 | 2.6% | 207,827 | 5,433 | 2.6% | -12.8% | -11.8% |
| T3 (Mar) | 233,092 | 6,512 | 2.8% | 232,000 | 5,330 | 2.3% | -0.5% | **-18.2%** |

**Nhan xet theo thang:**

- **T1/2026**: Giam nang nhat (-32.7% V, -30.4% I). Co yeu to Tet Nguyen Dan 2026 (17/02) — cong dong nguoi Viet tai Nhat giam su dung trong dip nay, anh huong tu cuoi T1. Dong thoi paid ads T1/2026 chi con 41M vs 243M (-83%).
- **T2/2026**: Phuc hoi mot phan (-12.8% V, -11.8% I). Tet da qua, paid ads tang nhe len 49M.
- **T3/2026**: Visitors gan bang (-0.5%) nhung Installs van giam -18.2%. CR giam tu 2.8% xuong 2.3% (-0.5pp). Dac biet, Google Play thay doi methodology ngay 13/03/2026 co the anh huong den cach tinh CR va traffic attribution.

---

## 3. TrafficType — Search / Explore / Ads (GLOBAL, tat ca market)

> **Luu y:** Du lieu TrafficType la GLOBAL (toan bo market), khong chi rieng JP.

| Kenh | V (Q1/25) | I (Q1/25) | CR (25) | V (Q1/26) | I (Q1/26) | CR (26) | Delta V | Delta I |
|---|---|---|---|---|---|---|---|---|
| **Search** | 646,942 | 343,087 | 53.0% | 525,746 | 223,140 | 42.4% | -18.7% | **-35.0%** |
| **Explore** | 139,156 | 36,114 | 26.0% | 608,945 | 19,020 | 3.1% | **+337.6%** | **-47.3%** |
| **Ads** | 451,844 | 125,090 | 27.7% | 287,310 | 529,691 | 184% | -36.4% | **+323%** |

### 3.1 Giai thich tung kenh

**Search (Organic Discovery):**
- Visitors giam 18.7%, Installs giam 35.0%.
- CR giam tu 53.0% xuong 42.4% (-10.6pp) — nhung traffic search kem chat luong hon, hoac cac keyword generic mat ranking dan den su pha loang.
- Monthly trend: T1 -29.3%V/-12.3%I, T2 -6.8%V/-41.2%I, T3 -17.6%V/-48.4%I. Xu huong Install giam tang toc theo thoi gian — nghiem trong nhat o T3.

**Explore (Google Algo Surfacing):**
- Visitors tang 337.6% nhung Installs giam 47.3%.
- CR sap tu 26.0% xuong 3.1% — Google dang hien thi Mazii cho nhom doi tuong khong phu hop (wrong audience).
- Monthly: T1 +239%V/-40.4%I, T2 +337%V/-51.8%I, T3 +442%V/-50.4%I. Visitor tang gia toc nhung Install giam deu — rong rai nhung vo ich.
- **Ket luan:** Explore tao illusion tang truong (impression) nhung thuc te la NET NEGATIVE vi giam install tuyet doi.

**Ads (Google UAC + Paid):**
- Visitors giam 36.4% nhung Installs tang 323%.
- CR >100% (184%) — do Google UAC ghi nhan direct install (khong qua store page), nen install > visitor.
- Day la hieu ung cua Google tu dong toi uu UAC campaign, khong phan anh organic health.

### 3.2 Search — Monthly Detail

| Thang | Delta Visitors | Delta Installs |
|---|---|---|
| T1 | -29.3% | -12.3% |
| T2 | -6.8% | -41.2% |
| T3 | -17.6% | **-48.4%** |

Search install giam tang toc — T3 gan mat 1/2 install tu search. Day la tin hieu ranking organic dang suy giam lien tuc.

### 3.3 Explore — Monthly Detail

| Thang | Delta Visitors | Delta Installs |
|---|---|---|
| T1 | +239% | -40.4% |
| T2 | +337% | -51.8% |
| T3 | +442% | -50.4% |

---

## 4. Keyword JP — Root Cause #1 cho suy giam Organic

> **Day la phan quan trong nhat cua bao cao.** Keyword data giai thich tai sao organic discovery sap.

### 4.1 Tong quan

| Chi so | Q1/2025 | Q1/2026 | Delta |
|---|---|---|---|
| Tat ca cum tu — Visitors | (baseline) | 68,823 (total period) | **-85.13%** |
| Tat ca cum tu — Installs | (baseline) | 19,863 (total period) | **-27.94%** |

### 4.2 Chi tiet theo keyword — Xep theo muc do anh huong

| Keyword | Loai | V (total Q1/26) | Delta V | I (total Q1/26) | Delta I |
|---|---|---|---|---|---|
| **Tat ca cum tu** | ALL | 68,823 | **-85.13%** | 19,863 | -27.94% |
| mazii | Brand | 26,954 | **+11.05%** | 7,910 | +13.18% |
| Khac (Other generic) | Generic | 16,965 | **-93.46%** | 4,954 | -46.73% |
| mazi | Brand typo | 4,222 | -10.4% | 1,147 | -16.76% |
| mazii app | Brand | 2,587 | -19.78% | 760 | -5.71% |
| maji | Brand typo | 1,997 | -50.85% | 776 | -55.09% |
| mazzi | Brand typo | 1,845 | +14.81% | 533 | +47.24% |
| 辞書 (dictionary) | Generic | 1,740 | **-91.95%** | 279 | -51.48% |
| mazii tu dien | Brand | 1,668 | -22.53% | 413 | -37.89% |
| mazii japanese | Brand | 995 | +101.01% | 205 | +69.42% |
| 国語辞典 (JP dict) | Generic | 917 | **-80.6%** | 146 | -49.31% |
| japanese dictionary | Generic | 639 | **-91.61%** | 252 | -16.28% |
| 国語辞典 無料 (free JP dict) | Generic | 401 | **-95.37%** | 77 | -71.59% |
| 辞書アプリ 無料 (free dict app) | Generic | 372 | **-95.19%** | 60 | -75.41% |
| 日語 (Japanese lang) | Generic | 280 | **-84.07%** | 47 | -65.19% |

### 4.3 Phan loai Brand vs Generic

| Nhom | Xu huong Visitors | Xu huong Installs |
|---|---|---|
| **Brand** (mazii, mazii app, mazii japanese, mazii tu dien) | Tang hoac giam nhe | Tuong doi on dinh |
| **Brand typo** (mazi, maji, mazzi) | Hon hop | Hon hop |
| **Generic** (辞書, 国語辞典, japanese dictionary, 辞書アプリ 無料, 国語辞典 無料, 日語, Khac) | **Giam 80-95%** | **Giam 46-75%** |

### 4.4 INSIGHT CHINH

**Brand search TANG (+11%), Generic search CHET (-85% den -95%).**

Nguoi dung da biet Mazii van tim va cai — brand awareness khong phai van de. Van de la **ORGANIC DISCOVERY**: nhung nguoi chua biet Mazii, tim "辞書", "japanese dictionary", "国語辞典" khong con thay Mazii nua.

Mazii da **mat kha nang tiep can nguoi dung moi qua organic search** tren Google Play tai Nhat.

---

## 5. Paid Ads JP Android

### 5.1 Tong quan

| Chi so | Q1/2025 | Q1/2026 | Delta |
|---|---|---|---|
| **Spend** | 763,023,762 VND | 142,916,724 VND | **-81.3%** |
| **Installs** | 137,100 | 20,289 | **-85.2%** |
| **CPI** | 5,565 VND | 7,044 VND | +26.6% |
| Channels | Google + FB | Google + FB | — |

### 5.2 Global Android (tat ca market khac)

| Chi so | Q1/2025 | Q1/2026 | Delta |
|---|---|---|---|
| Spend | 369,146,877 VND | **0** | **-100%** |
| Installs | 199,297 | **0** | **-100%** |

**Global Android paid ads da dung hoan toan trong Q1/2026.**

### 5.3 Monthly — JP Android

| Thang | Spend Q1/25 | Inst Q1/25 | Spend Q1/26 | Inst Q1/26 | Delta Spend | Delta Inst |
|---|---|---|---|---|---|---|
| T1 | 243M | 44,499 | 41M | 6,462 | -83% | -85.5% |
| T2 | 233M | 44,196 | 49M | 6,927 | -79% | -84% |
| T3 | 287M | 48,405 | 53M | 6,900 | -82% | -86% |

**Nhan xet:** Muc cat budget deu dan qua 3 thang (~80-83%). Khong co thang nao hoi phuc. CPI tang 26.6% (5,565 → 7,044) — chi phi mua 1 install dat hon khi budget thap, co the do mat economy of scale hoac do competitive bidding landscape thay doi.

### 5.4 Ty trong Paid trong tong Install

- Q1/2025: Paid JP = 137,100 / (137,100 + 18,925) = **87.9%** tong install JP Android.
- Q1/2026: Paid JP = 20,289 / (20,289 + 15,114) = **57.3%** tong install JP Android.

Paid van chiem da so nhung ty trong giam do budget cut. Organic khong bu dap duoc phan mat tu paid.

---

## 6. UTM Sources (GLOBAL)

| Source | V (Q1/25) | I (Q1/25) | V (Q1/26) | I (Q1/26) | Delta V | Delta I |
|---|---|---|---|---|---|---|
| Google | 2,205 | 993 | 1,463 | 621 | -33.7% | -37.5% |
| FB | 8,636 | 4,757 | 8,017 | 3,700 | -7.2% | -22.2% |
| Instagram | 8,581 | 5,781 | 6,951 | 3,939 | -19.0% | -31.9% |
| Other | 261 | 156 | 261 | 147 | 0% | -5.8% |

**Nhan xet:** Tat ca kenh UTM deu giam install. Instagram giam nhieu nhat (-31.9%), Google giam -37.5%. CR tu UTM cung giam — traffic tu social/referral dan den it cai dat hon. Day la yeu to phu nhung gop phan vao buc tranh tong the.

---

## 7. Root Cause Hierarchy

### 7.1 Primary — Cat ngan sach Paid Ads (-85% install tu paid)

| Factor | Chi tiet |
|---|---|
| **Muc do anh huong** | Paid chiem 87.9% install Q1/25. Cat 81.3% budget → mat 85.2% paid install (116,811 install mat) |
| **Pham vi** | JP Android: 763M → 143M. GLOBAL Android: 369M → 0. |
| **Hau qua phu** | It paid install hon → it engagement signal cho Google Play algo → co the gian tiep lam giam organic ranking |

### 7.2 Secondary — Mat Organic Discovery qua Generic Keywords (-85% den -95%)

| Factor | Chi tiet |
|---|---|
| **Muc do** | Generic keyword visitors giam 85-95%. "辞書" -91.95%, "japanese dictionary" -91.61%, "国語辞典 無料" -95.37% |
| **Y nghia** | Nguoi dung moi khong the tim thay Mazii qua organic search. Chi nguoi da biet brand moi cai dat |
| **Nguyen nhan con (sub-causes)** | Xem muc 7.2.1 |

#### 7.2.1 Sub-causes cho Generic Keyword Collapse

1. **Google Play algo change** (13/03/2026 methodology update ghi nhan trong raw data) — co the thay doi cach tinh ranking/visibility
2. **ASO quality thap** — Score 52/100: description chi dung 18% quota, What's New TRONG, Short description chi 44% quota
3. **Doi thu tang truong** — JLPT Test AI Sensei scaling 60x trong 10 thang, co the chiem ranking cac keyword generic
4. **Hieu ung domino tu paid ads** — Giam volume paid → giam engagement signal → Google algo deprioritize Mazii cho generic keywords
5. **"Contains ads" pain point** — 44% negative reviews lien quan den quang cao trong app → quality signal xau

### 7.3 Tertiary — Explore Channel Bat thuong

| Factor | Chi tiet |
|---|---|
| **Hien tuong** | Visitors +337.6%, Installs -47.3%, CR: 26% → 3.1% |
| **Giai thich** | Google hien thi Mazii cho nhom doi tuong khong phu hop trong Explore |
| **Ket qua** | Net negative — nhieu impression nhung it install hon. Khong bu dap duoc cho Search decline |

### 7.4 Quaternary — Social/UTM Decline

| Factor | Chi tiet |
|---|---|
| **Instagram** | -19% V, -31.9% I |
| **Google referral** | -33.7% V, -37.5% I |
| **Facebook** | -7.2% V, -22.2% I |
| **Anh huong** | Nho so voi paid va organic, nhung gop phan vao xu huong giam chung |

---

## 8. Counter-signals — Brand Health

| Tin hieu | Chi so |
|---|---|
| "mazii" brand search | Visitors +11.05%, Installs +13.18% |
| "mazii japanese" | Visitors +101.01%, Installs +69.42% |
| "mazzi" (typo) | Visitors +14.81%, Installs +47.24% |

**Ket luan:** Brand awareness dang TANG. Nhieu nguoi biet den Mazii hon va chu dong tim kiem. Van de KHONG PHAI la brand awareness — ma la **kha nang tiep can nguoi dung moi chua biet brand** (organic discovery).

Day la tin hieu tich cuc: nen tang brand van tot, chi can khoi phuc organic discovery la co the phuc hoi.

---

## 9. Action Plan

### P0 — Khoi phuc Organic Discovery (Lam ngay)

| # | Action | Muc tieu | Owner | Deadline |
|---|---|---|---|---|
| P0-1 | **ASO overhaul JP Android**: Viet lai description (hien 18% → muc tieu 80%+ quota), them What's New (hien TRONG), toi uu Short description (44% → 80%+) | Nang ASO score tu 52 → 75+ | ua-aso-producer | 1 tuan |
| P0-2 | **Generic keyword targeting**: Nhung "辞書", "国語辞典", "japanese dictionary", "辞書アプリ" vao description va metadata | Phuc hoi ranking cho top 5 generic keywords | ua-aso-producer | Cung P0-1 |
| P0-3 | **What's New update** moi lan release, ghi changelog bang tieng Nhat, co keyword | Tang freshness signal cho Google Play | Dev team | Moi release |

### P1 — Toi uu Paid Ads ROI (1-2 tuan)

| # | Action | Muc tieu | Owner | Deadline |
|---|---|---|---|---|
| P1-1 | **Review CPI tang 26.6%**: Phan tich bidding strategy, audience targeting, creative performance | Giam CPI ve <6,000 VND | ua-paid-ads | 1 tuan |
| P1-2 | **Xac dinh budget toi thieu** de duy tri engagement signal cho organic ranking | Tim diem can bang paid/organic | ua-leader | 2 tuan |
| P1-3 | **Xem xet khoi phuc Global Android** it nhat o muc toi thieu | Tranh mat hoan toan organic signal o cac market khac | ua-leader | 2 tuan |

### P2 — Giai quyet Structural Issues (2-4 tuan)

| # | Action | Muc tieu | Owner | Deadline |
|---|---|---|---|---|
| P2-1 | **Xu ly "Contains ads" pain point**: Review chinh sach quang cao trong app, giam intrusiveness | Cai thien rating va review quality signal | Product | 4 tuan |
| P2-2 | **Competitor analysis JLPT Test AI Sensei**: Nghien cuu keyword strategy, feature set, positioning | Hieu doi thu dang lam gi de chiem ranking | ua-aso-specialist | 2 tuan |
| P2-3 | **Explore channel optimization**: Review store listing assets (icon, screenshots, description) de tang CR tu Explore traffic | Nang CR Explore tu 3.1% len 10%+ | ua-aso-specialist | 3 tuan |
| P2-4 | **UTM/Social content review**: Tai sao traffic tu social giam install? Landing experience? Deep link? | Cai thien social → install CR | Social team | 3 tuan |

---

## 10. Phu luc — KB Context

| Yeu to | Chi tiet |
|---|---|
| JLPT T7 peak prep | T4-T6 (khong anh huong Q1 comparison) |
| JP Golden Week | Cuoi T4 (khong nam trong Q1) |
| Tet 2025 | 29/01/2025 — anh huong T1/2025 |
| Tet 2026 | 17/02/2026 — anh huong T1-T2/2026 (cong dong VN tai JP) |
| Google Play methodology change | 13/03/2026 — ghi nhan trong raw data |
| JP Android ASO Score | 52/100 (description 18%, What's New TRONG, Short desc 44%) |
| JLPT Test AI Sensei | Doi thu dang scaling 60x trong 10 thang |
| "Contains ads" | 44% negative reviews lien quan den quang cao trong app |

---

*Bao cao nay chua qua kiem tra phan bien (The Evil). Can review truoc khi trinh leadership.*
