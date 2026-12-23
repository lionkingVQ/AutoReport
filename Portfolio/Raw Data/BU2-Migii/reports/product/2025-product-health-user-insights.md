# Product Health & User Insights Analysis
## Migii Product Suite - FY 2025 Data Review

> **Ngay phan tich:** 2026-04-03
> **Nguon du lieu:** Power BI metrics (Android/iOS/Web), Roadmap 2026, 4,986 competitor App Store reviews, 70,015 CSAT entries, User interviews (JLPT + TOPIK), Learning Cycle research
> **Tac gia:** Head of Product, Migii (eUp Group)

---

## 1. Product Metrics Dashboard

### 1.1 MAU & Engagement theo Platform (FY 2025 trung binh)

| Metric | Android | iOS | Web |
|--------|---------|-----|-----|
| **MAU** | 195,356 (T12) | 147,048 (T12) | 97,162 (T12) |
| **DAU** | 10,861 (T12) | 9,259 (T12) | 3,754 (T12) |
| **DAU/MAU (Stickiness)** | 5.56% - 7.05% | 6.30% - 8.06% | 3.86% - 9.01% |
| **DAU/WAU** | 19.16% - 20.79% | 20.17% - 22.56% | 15.78% - 19.69% |
| **Session duration (phut)** | 9.38 - 12.42 | 12.60 - 16.65 | 2.23 - 5.57 |
| **Crash-Free Rate** | 99.74% - 99.98% | 98.68% - 99.90% | 100% |
| **Rating** | ~4.60 | ~4.68 | N/A |

**Nhan xet:**
- iOS vuot troi ve engagement: session dai hon 42% so voi Android (trung binh 14.9 vs 10.5 phut), stickiness cao hon
- Web retention cuc thap (D1 chi 3.7-4.3%), session chi 4 phut - chua du chat luong de giu user
- MAU peak vao thang 6-7 (mua thi JLPT/TOPIK), sut manh thang 12 (sau ky thi)

### 1.2 Retention theo Platform

| Metric | Android | iOS | Web |
|--------|---------|-----|-----|
| **D1 Retention** | 16.34% - 20.24% | 21.50% - 23.47% | 3.40% - 7.27% |
| **D7 Retention** | 3.98% - 5.29% | 5.67% - 6.82% | 0.97% - 3.87% |
| **D30 Retention** | 1.33% - 2.00% | 1.90% - 3.04% | 0.32% - 0.89% |

- Android D30 trung binh **1.65%** (thap nhat: 1.33% thang 12, cao nhat: 2.00% thang 6)
- iOS D30 trung binh **2.33%** (thap nhat: 1.90% thang 8, cao nhat: 3.04% thang 6)
- Web D30 chi **0.48%** trung binh - gan nhu khong giu duoc user

### 1.3 Conversion Rate & Revenue

| Metric | Android | iOS | Web |
|--------|---------|-----|-----|
| **CR tong** | 0.69% - 1.64% | 1.65% - 3.77% | N/A |
| **CR NU** | 0.96% - 2.33% | 2.09% - 5.09% | N/A |
| **CR FO** | 0.82% - 1.96% | 1.84% - 4.10% | 0.36% - 2.02% |
| **ARPU** | 483K - 787K VND | 527K - 807K VND | 510K - 912K VND |
| **LTV/CAC** | 1.47 - 3.53 | 2.05 - 3.77 | 0.86 - 2.49 |
| **Total Rev (T12)** | 701M VND | 1.01 ty VND | 209M VND |

**Revenue theo Product (FY 2025 tong):**

| Product | Android Rev | iOS Rev | % Tong |
|---------|------------|---------|--------|
| Migii JLPT | 5.85 ty | 7.44 ty | **65.5%** |
| Migii TOPIK | 1.04 ty | 2.70 ty | **18.4%** |
| Migii HSK | 1.10 ty | 1.68 ty | **13.7%** |
| Migii TOEIC | 217M | 270M | **2.4%** |

### 1.4 Metrics theo Product (FY 2025)

| Metric | JLPT (Android) | JLPT (iOS) | TOPIK (Android) | HSK (Android) |
|--------|----------------|-------------|-----------------|---------------|
| MAU | 132,577 | 63,996 | 24,885 | 29,743 |
| DAU | 8,652 | 4,833 | 1,602 | 1,794 |
| D1 Retention | 18.69% | 23.68% | 15.60% | 17.84% |
| D7 Retention | 4.93% | 7.06% | 4.07% | 4.32% |
| D30 Retention | 1.76% | 2.52% | 1.44% | 1.51% |
| CR tong | 1.02% | 3.50% | 0.80% | 0.76% |
| LTV/CAC | 3.21 | 3.29 | 1.36 | 1.58 |

---

## 2. Retention Deep Dive - Tai sao D30 chi 1.6%?

### 2.1 Van de cot loi: "Leaky Bucket" - User chay ra nhanh hon moi nap vao

**Tu D1 den D30, mat 91% user tren Android:**
- D1: 18.1% (cu 100 user, 18 quay lai ngay 2)
- D7: 4.8% (chi 5 user con lai sau 1 tuan)
- D30: 1.6% (chi 1.6 user con lai sau 1 thang)

**Drop lon nhat xay ra giua D1 va D7**: mat 73% user (tu 18 con 5). Day la "activation gap" - user da cai app, da dung 1 lan, nhung khong thay du gia tri de quay lai trong tuan dau.

### 2.2 Nguyen nhan tu data

**a) Learning Cycle bi ho o giua va cuoi (tu Learning Cycle Analysis):**
- Migii MANH o Buoc 2 (Assess) va Buoc 5 (Practice) - content de thi phong phu
- Migii YEU o Buoc 4 (Prioritize) - khong co logic "hoc gi tang diem nhanh nhat luc nay"
- Migii KHONG CO Buoc 6 (Reinforce) - khong co notebook loi sai, spaced repetition
- Migii KHONG CO Buoc 7-8 (Reassess + Readiness) - khong co predicted score, pass probability

=> User lam de, thay diem, nhung **khong biet lam gi tiep theo** va **khong thay tien bo theo thoi gian**

**b) Seasonal dependency (tu monthly data):**
- D30 cao nhat thang 6 (2.00% Android, 3.04% iOS) = sat ky thi JLPT thang 7
- D30 thap nhat thang 12 (1.33% Android, 1.97% iOS) = sau ky thi
- Chung to: user chi quay lai khi co ap luc thi, khong co ly do quay lai ngoai mua thi

**c) Onboarding CR bien dong manh:**
- Android Onboarding CR dao dong tu 0.47% (T3) den 78.50% (T12)
- iOS Onboarding CR dao dong tu 33.38% den 90.23%
- Khong on dinh = chua tim duoc onboarding formula chuan

**d) Payment funnel bi nut co chai (Android):**
- Success Payment CR giam lien tuc: 4.49% (T1) -> 1.90% (T12)
- Nghia la: user den man payment nhung KHONG HOAN THANH thanh toan - co van de ve UX payment hoac pricing

**e) Du lieu phong van user xac nhan:**
- User Quang Tung (JLPT): "Lo trinh tung ngay rat hay nhung chi voi nhung nguoi lam tuan tu... den ngay 10 ma quen dang cu thi sao?"
- User Hoang Anh (JLPT): "Minitest, cau sai luot qua luon nen ko biet" - feedback loop khong du manh
- User Tuyet Chinh (TOPIK): "Phan tich ngu phap: thien ve phan tich tu, chua thay giup ich"

### 2.3 Benchmark

| App | D30 Retention (benchmark) | So sanh |
|-----|---------------------------|---------|
| Duolingo | ~14% (industry leader) | Gap 8.7x |
| Education app trung binh | 4-6% | Gap 2.5-3.7x |
| **Migii Android** | **1.6%** | -- |
| **Migii iOS** | **2.4%** | -- |

Migii dang DUOI ca muc trung binh nganh education 2.5-3.7 lan. Day la van de KHANG CAP.

---

## 3. User Feedback Synthesis

### 3.1 Tu 4,986 Competitor App Store Reviews

| Category | JLPT apps (1,809) | HSK apps (2,358) | TOPIK apps (819) |
|----------|-------------------|-------------------|-------------------|
| Service (chat luong chung) | Top #1 theme | Top #1 theme | Top #1 theme |
| Content (noi dung) | Top #2 | Top #2 | Top #2 |
| Performance & Bugs | Top #3 | Top #7 | Top #3 (Migii Android) |
| Feature Requests | Top #4 | Top #3 | Top #4 |
| Design | Top #5 | Top #5 | Top #5 |
| Monetization/Pricing | Co mat | Top #4 & #6 (Chinesimple) | Co mat |

**Themes noi bat tu competitor reviews:**
- **Monetization frustration** la pattern lon: Laoshi HSK (2.5 sao, 60 unhappy), MOJiTest (3.7 sao, 130 unhappy) - user phan nan qua nhieu quang cao hoac gia cao
- **Content depth** la yeu to quyet dinh: apps co nhieu de thi duoc danh gia cao hon
- **Bugs & Performance** gay moi 1 sao: FunPik TOPIK "keeps lagging", SinhalaSensei JLPT (3.0 sao, 35 unhappy)
- **Localization** la nhu cau that: "Please install more Vietnamese" (TOPIK app), nhieu request dich sang tieng dia phuong

### 3.2 Migii App Reviews (tu TOPIK data)

**Migii TOPIK Android: 152 reviews, 4.0 sao**
- Happy: 92, Unhappy: 40 (26% unhappy - cao)
- Top themes: Service (41), Content (32), **Performance & Bugs (24)**, Feature Requests (16), Pricing (8)
- Review tieu cuc: "tai ap de lam de ma de lam thu con chua co da bat mua goi", "app lo trinh ban khac on nhung mic van con hay loi nhieu lam"

**Migii TOPIK iOS: 139 reviews, 4.71 sao**
- Happy: 106, Unhappy: 10 (7% unhappy - tot)
- iOS experience tot hon han Android

**Insight quan trong:** Android experience kem hon iOS ro rang (4.0 vs 4.71 sao, 26% vs 7% unhappy). Performance & Bugs la van de #3 tren Android.

### 3.3 Tu 70,015 CSAT entries (62,892 entries 2025 + 7,123 entries Q1/2026)

- CSAT data cho thay cac feature duoc danh gia:
  - **exam** (thi thu): feature duoc rate nhieu nhat
  - **practice_word_grammar_read**: feature duoc dung nhieu nhat
  - **roadmap**: co nhieu rating 2-3 sao - can cai thien
  - **takenote**: rating thap (2 sao tu user noi "not user friendly")
  - **theory**: trung binh 4 sao
  - **listen_practice**: it feedback

- Rating thap thuong di kem voi cac van de cu the: "Mot so cau giai thich chua ro rang" (roadmap, 2 sao), "audio nho/khong co" (exam, TW user)

### 3.4 Tu User Interviews

**JLPT Users (3 nguoi phong van: Lo Ky, Quang Tung, Hoang Anh):**

| Pain Point | Tan suat | Muc do nghiem trong |
|------------|----------|---------------------|
| Thieu spaced repetition / lap lai ngat quang | 3/3 | Cao |
| Audio chat luong kem (sot soat, am luong khong deu) | 2/3 | Cao |
| Giai thich ngu phap nong, khong sau | 2/3 | Trung binh |
| Lo trinh chua ca nhan hoa du (khong tinh thoi gian con lai) | 2/3 | Cao |
| Thieu du doan de thi chat luong | 2/3 | Trung binh |
| Thieu moi truong giao tiep/luyen noi | 2/3 | Trung binh |
| Du doan diem/level khong du hap dan | 2/3 | Thap |

**TOPIK Users (5 nguoi phong van: Dung, Sam, Chinh, Ngan, Linh):**

| Pain Point | Tan suat | Muc do nghiem trong |
|------------|----------|---------------------|
| Khong co tinh nang luyen noi tot | 3/5 | Cao |
| Content cao cap chua du (chuyen nganh, bien phien dich) | 2/5 | Trung binh |
| Giao dien hoi roi mat tren dien thoai | 2/5 | Trung binh |
| Thieu localization tot cho thi truong Han | 2/5 | Cao (cho KR market) |
| Payment kho khan cho user nuoc ngoai | 2/5 | Cao (cho international users) |

---

## 4. Competitor Product Gaps

### 4.1 Migii MANH hon doi thu

| Loi the | Chi tiet | Evidence |
|---------|----------|----------|
| **Content depth** | Bao phu 4 chung chi (JLPT, TOPIK, HSK, TOEIC) - khong doi thu nao co ecosystem nay | Duy nhat tren thi truong |
| **De thi sat format that** | User xac nhan: "Bo de thi phong phu, sat format thi that" | Rating 4.5-4.6 sao |
| **Gia canh tranh** | Re hon SuperTest HSK va lop hoc offline | Organic 60% = WoM manh |
| **Multi-market** | Co mat tai VN, ID, JP, TW, KR | FO data cho thay user da dang |
| **Assessment manh** | Mock test, de thi, kho bai tap lon | Learning Cycle: Buoc 2 va 5 = MANH |

### 4.2 Doi thu MANH hon Migii

| Doi thu | Loi the | Migii thieu gi |
|---------|---------|----------------|
| **abceed** (TOEIC) | AI Score Prediction sai so 6%, priority categories, forgetting curve | Predicted score, smart prioritization |
| **Duolingo** | 20%+ DAU co streak > 1 nam, gamification sieu manh | Habit loop, streak, gamification |
| **Speak** | AI feedback speaking trong 2-3 giay | AI speaking (dang trong roadmap) |
| **ELSA** | CEFR prediction, progress visibility -> 2x lesson completion | Progress dashboard, confidence loop |
| **MOJiTest** (JLPT) | Tu dien tich hop, ecosystem cho user TQ | Ecosystem ho tro hoc tap (tu dien, ghi chu) |
| **Chinesimple** (HSK) | 4.6 sao, 758 reviews, gamification tot | UX/gamification cho HSK |
| **SuperTest** (HSK) | UX dep, HSK 3.0 content som | HSK 3.0 (dang phat trien) |
| **FunPik** (TOPIK) | Gamification 22 tag mentions, video interactive | Video content, gamification |

### 4.3 Ma tran Gap theo Learning Cycle

| Layer | Migii | abceed | Duolingo | ELSA |
|-------|-------|--------|----------|------|
| A. Outcome (Goal, deadline) | YEU | MANH | KHONG | MANH |
| B. Diagnosis (Level, gap) | CO BAN | SAU | CO BAN | SAU |
| C. Learning (Practice, reinforce) | MANH (practice) / YEU (reinforce) | MANH | MANH | MANH |
| D. Confidence (Progress, readiness) | **KHONG CO** | MANH | KHONG | MANH |

**Migii thieu hoan toan Confidence Layer** - day la ly do chinh D30 thap. User khong thay tien bo => khong co ly do quay lai.

---

## 5. Roadmap Assessment - Roadmap 2026 co align voi user needs?

### 5.1 Roadmap 2026 Summary

**JLPT (65.5% revenue):**
- Q1: AI du doan diem + Tracking Dashboard + Free Trial US + JLCT + Audio/dich TW & KR
- Q2: Nang cao premium + Thi thu online canh tranh + De du doan + Lo trinh cap toc ca nhan hoa
- Q3: Engagement (Micro Learning, Mini Test, Daily Mission) + Retention improvements
- Q4: Premium quality + Event cuoi nam + Theme App

**TOPIK (18.4% revenue):**
- Tinh nang hoc qua video Youtube (MVP da launch)
- Ly thuyet tung dang bai
- Test khoa bot cau hoi luyen tap (tang CR)
- Hoc qua video v2 + Cau truc lai goi gia ban

**HSK (13.7% revenue):**
- Main Job 1: Content toan dien HSK 3.0 (bat buoc do chinh sach moi)
- Main Job 2: AI Companion (chatbot, cham noi, nhan nho)
- Main Job 3: Gamification + cong dong (BXH, nhiem vu, goi y lo trinh)

### 5.2 Danh gia Alignment

| User Need (tu data) | Co trong Roadmap? | Muc do phu hop |
|----------------------|-------------------|----------------|
| Predicted Score / Pass Probability | CO (Q1 JLPT) | MANH - dung uu tien |
| Tracking Dashboard / Progress Visibility | CO (Q1 JLPT) | MANH |
| Spaced Repetition / Lam lai cau sai | **CHUA CO** | GAP LON - feature list ghi "Chua" |
| Smart Prioritization Engine | **CHUA CO** | GAP LON |
| Micro Learning (Mini Test, Daily Mission) | CO (Q3 JLPT) | OK nhung QUA MUON - can som hon |
| AI Speaking | CO (HSK - AI Companion) | TRUNG BINH - chi co HSK, chua co JLPT/TOPIK |
| Gamification (streak, BXH) | CO (HSK Q3) | TRUNG BINH - chi HSK, chua cross-product |
| Lo trinh ca nhan hoa sau | CO (Q2 JLPT, HSK Q4) | OK |
| Pre-exam Confidence Mode | **CHUA CO** | GAP |
| Cai thien audio | CO (KR, TW) | OK |
| Notebook / Take Note | CHUA (ghi "Chua" trong feature list) | GAP |

### 5.3 Nhan xet tong the

**Dung huong:** Roadmap 2026 DA nhan ra van de retention va DA dua AI + personalization vao ke hoach.

**Van de #1 - Phan manh:** Moi product (JLPT, TOPIK, HSK) co roadmap KHAC NHAU. JLPT co AI du doan diem, HSK co AI Companion, TOPIK co video - nhung **khong co chien luoc retention chung** ap dung cho tat ca.

**Van de #2 - Thieu cac feature core retention:** "Lam lai cau sai", "Spaced repetition", "Notebook loi sai" deu ghi "Chua" trong feature list. Day la EXACTLY nhung gi user yeu cau va learning cycle analysis chi ra.

**Van de #3 - Timeline Q3 cho Micro Learning qua tre:** D30 dang 1.6% va mua thi JLPT la thang 7. Micro Learning + Daily Mission can ship TRUOC mua thi (Q2), khong phai SAU mua thi (Q3).

**Van de #4 - TOPIK roadmap thieu tham vong:** Voi 18.4% revenue va LTV/CAC chi 1.36 (Android), TOPIK can nhieu hon la "hoc qua video" va "khoa bot cau hoi". Can AI + personalization tuong tu JLPT.

---

## 6. Learning Cycle Analysis - Migii bi dut o dau?

### 6.1 8-Step Learning Cycle

```
Goal -> Assess -> Diagnose -> Prioritize -> Practice -> Reinforce -> Reassess -> Build Readiness
[YEU]   [MANH]   [CO BAN]   [KHONG CO]   [MANH]     [KHONG CO]   [YEU]      [KHONG CO]
```

### 6.2 Chi tiet tung buoc

| Buoc | Trang thai Migii | Van de cu the | Impact len Retention |
|------|------------------|---------------|----------------------|
| 1. Set Goal | YEU | Chua hoi ky thi muc tieu, deadline, target score sau | User khong duoc guide dung huong |
| 2. Assess Level | MANH | Mock test phong phu, do trinh do tot | OK |
| 3. Diagnose Gaps | CO BAN | Biet diem yeu nhung chua chi ro dang cau nao, level nao | User biet "yeu Listening" nhung khong biet "yeu dang inference N3" |
| 4. Prioritize Impact | **KHONG CO** | Khong co logic "hoc gi tang diem nhanh nhat" | User hoc dan trai, khong thay ket qua nhanh -> bo cuoc |
| 5. Practice | MANH | Kho bai tap, de thi lon | OK |
| 6. Reinforce | **KHONG CO** | Khong co spaced repetition, khong co notebook loi sai | Loi sai bi "mat di", user sai lai cung cho |
| 7. Reassess | YEU | Khong co predicted score update sau moi phien | User khong thay tien bo -> mat dong luc |
| 8. Build Readiness | **KHONG CO** | Khong co "ban da san sang thi chua" | User lo lang truoc ky thi, khong biet minh o dau |

### 6.3 Hau qua truc tiep len metrics

- **Buoc 4 thieu** -> User lam bai random -> Session khong hieu qua -> Cam giac "hoc nhieu ma khong tien bo" -> **D7 drop 73%**
- **Buoc 6 thieu** -> Loi sai khong duoc on lai -> User gap lai cau sai da tung lam -> Frustration -> **D30 drop**
- **Buoc 7-8 thieu** -> Khong co progress signal -> Khong co ly do quay lai ngoai "con bai thi" -> **Seasonal churn**

### 6.4 So sanh voi doi thu

Chi co **abceed** va **ELSA** da khep kin gan het 4 layer. Migii chi co 2/4 layer (Learning + Diagnosis co ban).

**Co hoi lon:** Trong phau khuc luyen thi ngon ngu chau A (JLPT, TOPIK, HSK), **CHUA AI khep kin duoc Learning Cycle**. Migii co the la nguoi dau tien neu hanh dong nhanh.

---

## 7. Top User Pain Points - Xep hang theo Frequency & Severity

| # | Pain Point | Frequency | Severity | Evidence |
|---|-----------|-----------|----------|----------|
| 1 | **Khong thay tien bo / Thieu progress visibility** | Rat cao | Rat cao | D30 1.6%, Learning Cycle gap buoc 7-8, user interview "khong biet minh o dau" |
| 2 | **Khong co spaced repetition / Lam lai cau sai** | Cao | Rat cao | 3/3 JLPT user yeu cau, feature list ghi "Chua", Learning Cycle gap buoc 6 |
| 3 | **Lo trinh chua ca nhan hoa theo thoi gian va muc tieu** | Cao | Cao | User "lo trinh tung ngay hay nhung quen dang cu thi sao?", CSAT roadmap 2-3 sao |
| 4 | **Audio chat luong khong deu** | Trung binh | Cao | 2/3 JLPT user, "tieng sot soat, am luong khong deu, giong deu gay buon ngu" |
| 5 | **Giai thich ngu phap nong** | Trung binh | Trung binh | "Liet ke don gian qua, khong phan tich goc re" - Mazii lam tot hon |
| 6 | **Thieu AI speaking/writing** | Trung binh | Trung binh | User TOPIK "chua co app nao giup luyen noi tot", doi thu dang tich hop AI |
| 7 | **Android performance issues** | Trung binh | Trung binh | 24 tags "Performance & Bugs" trong 152 reviews, rating 4.0 vs iOS 4.71 |
| 8 | **Gia goi ban chua linh hoat** | Thap-TB | Trung binh | User "ban goi theo tinh nang vi nhieu tinh nang khong co nhu cau", review "qua dat" |
| 9 | **Take note UX kem** | Thap | Thap | CSAT: "not user friendly" (2 sao), feature list ghi "Chua" |
| 10 | **Payment flow bi nut co chai** | Co | Cao | Success Payment CR Android giam tu 4.49% -> 1.90% suot 2025 |

---

## 8. Product Recommendations - Top 5 Actions

### Recommendation #1: Xay PREDICTED SCORE + PROGRESS DASHBOARD (Q1-Q2 2026)
**Impact: Cuc cao | Effort: Trung binh | Owner: Product JLPT -> roll out cross-product**

- **Lam gi:** AI model du doan diem dua tren performance data. Hien thi sau moi phien: "Predicted score: 135/180. Pass probability: 67%. Can +15 diem Reading de dat 80%."
- **Tai sao:** abceed chung minh: khi user thay predicted score tang, RPD dat $9.60. ELSA chung minh: user theo doi score hoan thanh gap 2 so lesson.
- **Metrics can dat:** D7 retention tang 30%, D30 retention tang tu 1.6% len 3%+
- **Da co trong roadmap JLPT Q1** - can DAM BAO ship dung han va roll out cho TOPIK/HSK ngay sau

### Recommendation #2: Xay REINFORCEMENT LOOP - Lam lai cau sai + Spaced Repetition (Q2 2026)
**Impact: Rat cao | Effort: Trung binh | Owner: Product (cross-product)**

- **Lam gi:**
  - Notebook loi sai: tu dong luu cau sai, cho phep review
  - Spaced repetition: cau sai quay lai theo forgetting curve
  - Hard question review: dang cau nhieu nguoi sai -> dang cau "an diem"
- **Tai sao:** 3/3 JLPT user yeu cau. Praktika ($1B valuation) bi reviewer chi ra "no spaced repetition, saved words never reappear" - day la loi MIGII cung dang mac.
- **Metrics can dat:** Session frequency tang (user co ly do quay lai), D30 tang
- **CHUA CO TRONG ROADMAP** - can bo sung NGAY

### Recommendation #3: Day som MICRO LEARNING len Q2 thay vi Q3 (truoc mua thi thang 7)
**Impact: Cao | Effort: Thap-TB | Owner: Product JLPT**

- **Lam gi:** Mini Test hang ngay (5-10 phut), Daily Mission, streak counter neo vao ket qua ("Streak 7 ngay = xac suat do tang 3%")
- **Tai sao:** Mua thi JLPT thang 7 la co hoi lon nhat trong nam. Ship Micro Learning truoc thang 6 se catch duoc wave nhu cau cao nhat. Hien roadmap de Q3 (sau mua thi) = mat co hoi.
- **Metrics can dat:** DAU/MAU tang tu 6.4% len 10%+

### Recommendation #4: Fix PAYMENT FUNNEL tren Android (Q1-Q2 2026)
**Impact: Cao | Effort: Thap | Owner: Product + Dev**

- **Lam gi:**
  - Audit toan bo payment flow Android (Success Payment CR giam tu 4.49% -> 1.90%)
  - A/B test pricing: goi theo tinh nang (user yeu cau), goi ngan han re hon
  - Fix UX bug: user phan nan "chua biet app ntn co hop y k da bat mua goi"
- **Tai sao:** iOS CR 3.50% vs Android CR 1.02% (JLPT). Neu Android dat bang 50% iOS performance, revenue tang ~70%.
- **Metrics can dat:** Success Payment CR tang tu 1.90% len 3%+, CR tong Android tang

### Recommendation #5: Thong nhat RETENTION STRATEGY cross-product (Q2 2026)
**Impact: Cao | Effort: Trung binh | Owner: Head of Product**

- **Lam gi:**
  - Tao "Retention Platform Layer" dung chung cho JLPT, TOPIK, HSK: predicted score, spaced repetition, progress dashboard, micro learning
  - Khong de moi product tu lam rieng (nhu hien tai: JLPT co AI diem, HSK co AI Companion, TOPIK co video)
  - Uu tien: JLPT ship truoc (65.5% revenue) -> Roll out TOPIK -> HSK
- **Tai sao:** Hien tai 3 product co 3 roadmap khac nhau, khong leverage duoc nhau. TOPIK (LTV/CAC 1.36) dang rat yeu - can retention features ngay nhung roadmap chi co "hoc qua video".
- **Metrics can dat:** TOPIK D30 tang tu 1.44% len 2.5%+, HSK D30 tang tu 1.51% len 2%+

---

## Phu luc: Traffic Light Summary

| Metric | Trang thai | Ghi chu |
|--------|------------|---------|
| Revenue Growth FY2025 | 🟡 AT RISK | Tang nhung phu thuoc new user, khong co retained base |
| D30 Retention Android | 🔴 OFF TRACK | 1.6% - duoi benchmark nganh 2.5-3.7x |
| D30 Retention iOS | 🔴 OFF TRACK | 2.4% - duoi benchmark nganh |
| CR iOS | 🟢 ON TRACK | 3.50% JLPT - tot |
| CR Android | 🟡 AT RISK | 1.02% JLPT - can cai thien |
| LTV/CAC JLPT | 🟢 ON TRACK | 3.21-3.29 - healthy |
| LTV/CAC HSK | 🔴 OFF TRACK | 1.58 Android, ME/RE 94.5% |
| LTV/CAC TOPIK | 🔴 OFF TRACK | 1.36 Android |
| App Rating | 🟢 ON TRACK | 4.6-4.7 sao |
| Learning Cycle Completion | 🔴 OFF TRACK | Chi co 2/4 layer, 3/8 buoc manh |
| Roadmap Alignment | 🟡 AT RISK | Dung huong nhung thieu core retention features |

---

*Report nay su dung data tu FY 2025 (01/2025 - 12/2025) va Q1/2026 CSAT data. Tat ca so lieu giu nguyen tu nguon goc, khong lam tron.*

## Related Documents
- [[2025-FY-jlpt-csat-analysis]] — Phân tích CSAT chi tiết FY 2025 (62,438 entries)
- [[strategy/STRATEGY_4M_2026-2028.md]] — Strategy alignment
- [[data/03-product-current-state.md]] — Product data source
- [[data/05-customer-feedback.md]] — Customer feedback data
- ~~financial-health-unit-economics-2026-04~~ — Đã chuyển sang private zone (bảo mật tài chính)
