# Mazii Android - Phan tich Hanh vi Nguoi dung (Du lieu da lam sach)

> **Ngay bao cao:** 06/04/2026
> **Du lieu:** Android - Da loai bo nguoi dung go cai lai (reinstaller)
> **Segment 1 (S1):** Nguoi dung 1 lan - 162,228 events | 1,863 first_open
> **Segment 2 (S2):** Nguoi dung lan dau se quay lai - 53,954 events | 279 first_open
> **Ty le retention thuc:** 13.0% (279 / 2,142) - giam tu 14.5% o bo du lieu cu

---

## 1. So sanh Bo cu vs Bo moi: Tac dong cua viec loai Reinstaller

### 1.1. Tong quan thay doi

| Chi so | Bo cu | Bo moi | Thay doi | Nhan xet |
|--------|-------|--------|----------|----------|
| S1 total events | 171,844 | 162,228 | -5.6% | It anh huong - reinstaller chu yeu roi vao S2 |
| S2 total events | 65,512 | 53,954 | **-17.6%** | Giam manh - ~18% event S2 cu la reinstaller |
| S1/S2 ratio | 2.62x | 3.01x | +14.9% | Khoang cach lon hon - retention that su te hon tuong |
| first_open S1 | 1,896 | 1,863 | -1.7% | Gan nhu khong doi |
| first_open S2 | 321 | 279 | **-13.1%** | 42 nguoi "quay lai" that ra la cai lai |
| Retention rate | 14.5% | **13.0%** | -1.5pp | Retention thuc te thap hon 10% so voi tuong |

**Phat hien quan trong #1:** Khoang 1/6 nhung nguoi "quay lai" trong du lieu cu khong phai la nguoi dung retained that su - ho la nguoi go app roi cai lai. Dieu nay co nghia tinh hinh retention con nghiem trong hon chung ta nghi.
> **Sản phẩm:** Mazii (MA)

### 1.2. Cac event thay doi dang ke nhat

| Event | S1 cu | S1 moi | S2 cu | S2 moi | S2 giam | Nhan xet |
|-------|-------|--------|-------|--------|---------|----------|
| NotebookDetailScr_Search_Submit | 378 | 1 | 378 | 1 | **-99.7%** | Gan nhu TOAN BO la reinstaller |
| app_exception | 91 | 51 | 232 | 25 | **-89.2%** | Reinstaller tao nhieu loi |
| page_view | 147 | 146 | 243 | 146 | **-39.9%** | Reinstaller duyet nhieu page |
| NotebookDetailScr_Back_Clicked | 180 | 59 | 184 | 21 | **-88.6%** | Reinstaller dung Notebook nhieu |
| FlashCardScr_Card_Flip | 1,316 | 832 | 740 | 372 | **-49.7%** | Nua S2 flashcard la reinstaller |
| app_remove | - | 406 | - | 28 | - | Ty le go app S1 cao gap 14x S2 |

**Phat hien quan trong #2:** Reinstaller co hanh vi dac trung:
- Ho dung Notebook/Flashcard NHIEU HON nguoi dung moi that su (vi ho da co du lieu tu lan cai truoc)
- Ho tao nhieu app_exception hon (co the do conflict du lieu)
- NotebookDetailScr_Search_Submit giam tu 378 xuong 1 - nghia la hanh vi "tim kiem trong notebook" gan nhu HOAN TOAN la cua reinstaller, khong phai tin hieu retention that su

---

## 2. Cap nhat "Aha Moment" Hypothesis

### 2.1. Tinh toan Normalized Ratio (S2_prop / S1_prop)

> S1_prop = count / 162,228
> S2_prop = count / 53,954
> Ratio = S2_prop / S1_prop (>1 = S2 dung nhieu hon tuong doi, tin hieu retention)

#### TIER 1: Retention Signal CUC MANH (Ratio > 3.0)

| Event | S1 | S2 | S1_prop | S2_prop | Ratio | Thay doi vs cu |
|-------|----|----|---------|---------|-------|----------------|
| **LockScr_Show** | 168 | 164 | 0.00104 | 0.00304 | **2.94** | TANG (cu: ~2.5) |
| **LockScr_Audio_Clicked** | 78 | 78 | 0.00048 | 0.00145 | **3.01** | MOI - cung ratio |
| **LockScr_Previous_Clicked** | 59 | 59 | 0.00036 | 0.00109 | **3.01** | MOI - cung ratio |
| **LockScr_Next_Clicked** | 37 | 37 | 0.00023 | 0.00069 | **3.01** | MOI - cung ratio |
| **PreOrderScr_ApplyPromotion_Clicked** | 38 | 35 | 0.00023 | 0.00065 | **2.77** | TANG |
| **PreOrderScr_Show** | 57 | 38 | 0.00035 | 0.00070 | **2.01** | TANG |
| **OrderScr_Show** | 21 | 16 | 0.00013 | 0.00030 | **2.29** | TANG |
| **purchased** | 3 | 3 | 0.000018 | 0.000056 | **3.01** | ON DINH |

**Phat hien dac biet ve LockScr:** Trong du lieu moi, LockScr co cac con so GAN NHU BANG NHAU giua S1 va S2 (168/164, 78/78, 59/59, 37/37). Dieu nay co nghia:
- Gan nhu **100% nguoi dung LockScr la nhung nguoi se quay lai** (hoac da retained)
- LockScr khong chi la tin hieu tuong quan - no gan nhu la **dieu kien du** de retention
- Day la ung cu vien Aha Moment manh nhat trong toan bo du lieu

#### TIER 2: Retention Signal MANH (Ratio 1.5 - 3.0)

| Event | S1 | S2 | S1_prop | S2_prop | Ratio | Thay doi vs cu |
|-------|----|----|---------|---------|-------|----------------|
| **AddToNotebookScr_Item_Clicked** | 126 | 117 | 0.00078 | 0.00217 | **2.79** | TANG manh (reinstaller lam nhieu ratio cu) |
| **AddEntryScr_Done_Clicked** | 57 | 51 | 0.00035 | 0.00095 | **2.69** | TANG |
| **AddEntryScr_Show** | 88 | 61 | 0.00054 | 0.00113 | **2.09** | TANG |
| **premium_package_click** | 71 | 51 | 0.00044 | 0.00095 | **2.16** | TANG |
| **upgrade_navbar_click** | 21 | 21 | 0.00013 | 0.00039 | **3.01** | MOI |
| **premium_scr_scroll** | 1,803 | 784 | 0.01111 | 0.01453 | **1.31** | ON DINH |
| **notification_shown** | 763 | 444 | 0.00470 | 0.00823 | **1.75** | TANG |
| **DictScr_Word_AddToNotebook_Clicked** | 286 | 163 | 0.00176 | 0.00302 | **1.71** | TANG |
| **NotebookDetailScr_Add_Clicked** | 85 | 61 | 0.00052 | 0.00113 | **2.16** | TANG manh (cu bi nhieu boi reinstaller) |
| **HomeScr_TodayQuiz_Answer_Selected** | 149 | 96 | 0.00092 | 0.00178 | **1.94** | TANG |
| **QuickSearchScr_Show** | 106 | 67 | 0.00065 | 0.00124 | **1.90** | MOI |
| **QuickSearchScr_Query_Submit** | 45 | 37 | 0.00028 | 0.00069 | **2.47** | MOI |
| **ProfileScr_Info_Show** | 117 | 76 | 0.00072 | 0.00141 | **1.95** | MOI |
| **page_view** | 146 | 146 | 0.00090 | 0.00271 | **3.01** | TANG CUC MANH (cu: 1.49, reinstaller lam loang) |
| **Upg_Scr_Show** | 340 | 139 | 0.00210 | 0.00258 | **1.23** | TANG |
| **HomeScr_NotiDialog_Show** | 478 | 224 | 0.00295 | 0.00415 | **1.41** | TANG |
| **HomeScr_NotiDialog_Save_Clicked** | 255 | 110 | 0.00157 | 0.00204 | **1.30** | TANG |
| **JLPTScr_Item_Clicked** | 177 | 82 | 0.00109 | 0.00152 | **1.39** | MOI |
| **OrderScr_Guide_Show** | 38 | 37 | 0.00023 | 0.00069 | **2.93** | MOI |
| **DictScr_Kanji_Item_Clicked** | 119 | 86 | 0.00073 | 0.00159 | **2.17** | MOI |
| **HomeScr_LearnTab_Clicked** | 18 | 16 | 0.00011 | 0.00030 | **2.67** | MOI |
| **HomeScr_Banner_Show** | 13 | 23 | 0.00008 | 0.00043 | **5.32** | MOI - rat cao |

#### TIER 3: Dictionary Engagement (Ratio 1.0 - 1.5)

| Event | S1 | S2 | S1_prop | S2_prop | Ratio |
|-------|----|----|---------|---------|-------|
| DictScr_Show | 1,226 | 459 | 0.00756 | 0.00851 | 1.13 |
| DictScr_Query_Submit | 2,794 | 1,455 | 0.01722 | 0.02697 | 1.57 |
| DictScr_Word_Show | 4,259 | 1,877 | 0.02625 | 0.03479 | 1.33 |
| DictScr_Word_Result_Success | 3,340 | 1,737 | 0.02059 | 0.03219 | 1.56 |
| DictScr_Word_Audio_Clicked | 2,140 | 1,081 | 0.01319 | 0.02003 | 1.52 |
| DictScr_ItemSug_Clicked | 1,165 | 661 | 0.00718 | 0.01225 | 1.71 |
| DictScr_Word_Refresh | 234 | 140 | 0.00144 | 0.00259 | 1.80 |
| DictScr_WriteTrans_Clicked | 531 | 282 | 0.00327 | 0.00523 | 1.60 |
| DictScr_Kanji_Show | 1,039 | 500 | 0.00640 | 0.00927 | 1.45 |
| DictScr_Kanji_Result | 685 | 328 | 0.00422 | 0.00608 | 1.44 |
| DictScr_Kanji_Selected | 535 | 256 | 0.00330 | 0.00474 | 1.44 |
| DictScr_Gram_Result | 201 | 133 | 0.00124 | 0.00247 | 1.99 |
| DictScr_Ex_Selected | 259 | 108 | 0.00160 | 0.00200 | 1.25 |
| DetailSearchScr_Query_Submit | 1,930 | 879 | 0.01190 | 0.01629 | 1.37 |
| DetailSearchScr_Show | 1,084 | 508 | 0.00668 | 0.00941 | 1.41 |

#### TIER 4: Weak/Negative Signal (Ratio < 1.0)

| Event | S1 | S2 | S1_prop | S2_prop | Ratio | Nhan xet |
|-------|----|----|---------|---------|-------|----------|
| **PracticeScr_Chose_Checked** | 194 | **0** | 0.00120 | 0.00000 | **0.00** | S2 KHONG dung Practice! |
| **PracticeScr_Next_Clicked** | 103 | **0** | 0.00063 | 0.00000 | **0.00** | Xac nhan Practice = anti-pattern |
| OnboardingScr_Continue_Clicked | 7 | 7 | 0.00004 | 0.00013 | 3.01 | Qua it de ket luan |
| HomeScr_Write_Clicked | 369 | 65 | 0.00227 | 0.00120 | **0.53** | Write KHONG giup retention |
| WriteScr_Show | 403 | 78 | 0.00248 | 0.00145 | **0.58** | Xac nhan Write la weak signal |
| ConvScr_Send_Clicked | 171 | 27 | 0.00105 | 0.00050 | **0.48** | AI Chat KHONG giup retention |
| ConvScr_Show | 144 | 27 | 0.00089 | 0.00050 | **0.56** | Xac nhan |
| ad_click | 150 | 30 | 0.00092 | 0.00056 | **0.60** | Nguoi retained it click quang cao |
| click_iaa | 246 | 51 | 0.00152 | 0.00095 | **0.62** | Tuong tu |

### 2.2. Tong hop: Aha Moment Hypothesis (Cap nhat)

**Ket luan tu du lieu sach:**

| Thu hang | Aha Moment ung cu vien | Ratio | Do tin cay | Thay doi vs cu |
|----------|----------------------|-------|------------|----------------|
| **#1** | **Bat LockScreen (hoc tu tu man hinh khoa)** | 2.94-3.01 | **RAT CAO** | TANG - manh hon sau khi loai reinstaller |
| **#2** | **Them tu vao Notebook tu Dictionary** | 1.71-2.79 | **CAO** | TANG - du lieu cu bi nhieu boi reinstaller notebook |
| **#3** | **Tuong tac Mua hang / Premium** | 2.01-3.01 | TRUNG BINH | TANG - tin hieu ro rang hon |
| **#4** | **Bat Notification + TodayQuiz** | 1.41-1.94 | CAO | TANG |
| **#5** | **Tim kiem tu dien sau (Kanji, Grammar)** | 1.44-1.99 | CAO | ON DINH |
| Cu #1 | ~~NotebookDetailScr_Search_Submit~~ | ~~Cu: cao~~ | **BI LOAI** | **Da xac nhan la reinstaller** |

**Thay doi quan trong nhat:** NotebookDetailScr_Search_Submit - truoc day la tin hieu retention hang dau - nay da bi chung minh la hoan toan do reinstaller. Dieu nay thay doi cach ta hieu ve Notebook: **Viec TAO va THEM tu vao notebook van la tin hieu retention, nhung viec TIM KIEM trong notebook thi khong.**

---

## 3. Cap nhat De xuat San pham

### 3.1. Funnel Onboarding (Cap nhat)

| Buoc | S1 | S2 | S1 rate | S2 rate | Nhan xet |
|------|----|----|---------|---------|----------|
| first_open | 1,863 | 279 | 100% | 100% | |
| LanguageScr_Show | 1,973 | 344 | - | - | Splash co the tao nhieu session |
| LanguageScr_Continue_Clicked | 1,622 | 318 | 87.1% | **114.0%** | S2 completion rate cao hon |
| LevelScr_Show | 1,527 | 287 | 82.0% | 102.9% | |
| LevelScr_Continue_Clicked | 1,444 | 276 | 77.5% | **98.9%** | S2 gan nhu ai cung hoan thanh |
| HomeScr_Tutorial_Show | 1,415 | 269 | 76.0% | 96.4% | |
| HomeScr_Show | 8,311 | 2,606 | - | - | Nhieu phien/nguoi |

**Nhan xet:** Khoang cach onboarding completion giua S1 va S2 **KHONG thay doi dang ke** so voi du lieu cu. Van xac nhan: nhung nguoi hoan thanh onboarding day du co kha nang retention cao hon.

**Diem mat moi trong Onboarding:**
- first_open den LanguageScr_Continue: S1 mat 13%, S2 chi mat ~0% => **241 nguoi (S1) bo di truoc khi chon ngon ngu**
- LanguageScr den LevelScr: S1 mat them ~5%, S2 mat ~12% => Diem roi nho

### 3.2. De xuat P0 - P1 (Cap nhat tu du lieu sach)

#### P0: KHONG THAY DOI - Van la nhung gi quan trong nhat

| # | De xuat | Ly do | Metric | Thay doi vs cu |
|---|---------|-------|--------|----------------|
| P0-1 | **Toi uu hoa LockScreen Activation** | Ratio 2.94-3.01, gan nhu moi nguoi dung LockScreen deu retained. Hien chi ~9% (168/1863 S1) kich hoat. | LockScreen activation rate: 9% -> 30% | **MANH HON** - du lieu sach xac nhan LockScr la #1 |
| P0-2 | **Day som hanh vi "Them tu vao Notebook" tu Dictionary** | Ratio 1.71-2.79 cho cac hanh vi them tu. Pipeline: Tim tu -> Xem ket qua -> Them vao Notebook | Notebook add rate trong 1st session: baseline -> 2x | **MANH HON** - loai reinstaller lam ratio TANG, xac nhan gia tri that |
| P0-3 | **Sua Onboarding: Giam 13% drop truoc Language Screen** | 241 nguoi roi di truoc khi chon ngon ngu. Co the do man hinh Splash/Onboarding gay nham chan | Onboarding completion: 76% -> 90% | ON DINH |

#### P1: MOT SO THAY DOI

| # | De xuat | Ly do | Metric | Thay doi vs cu |
|---|---------|-------|--------|----------------|
| P1-1 | **TodayQuiz nudge vao HomeScreen** | Ratio 1.94, chi 149 S1 dung (~8%). Day la micro-engagement de thuc hien | TodayQuiz participation: 8% -> 25% | **TANG** - ratio cao hon sau lam sach |
| P1-2 | **Notification Opt-in UX** | 478 S1 thay dialog, 255 save (53%). Co the tang. Notification_shown ratio = 1.75 | Noti opt-in: 53% -> 70% | ON DINH |
| P1-3 | **QuickSearch feature expansion** | Ratio 1.90-2.47, nhung dung luong thap (106/67). Can tang visibility | QuickSearch usage: 5.7% -> 15% | **MOI** - khong nhan thay ro trong du lieu cu |
| P1-4 | **Kanji deep-dive experience** | DictScr_Kanji_Item_Clicked ratio = 2.17. Nguoi dung di sau vao Kanji co retention cao | Kanji drill engagement | **MOI** |

#### DE-PRIORITIZE (Ha uu tien so voi du lieu cu)

| # | De xuat | Ly do | Thay doi |
|---|---------|-------|----------|
| DP-1 | **NotebookDetailScr_Search** | Cu tuong la retention signal #1. Nay xac nhan la 99.7% reinstaller. KHONG phai feature can dau tu cho new user retention | **BI LOAI KHOI P0** |
| DP-2 | **Practice Screen** | S2 = 0 event. Nguoi retained KHONG dung Practice. Co the la feature thiet ke sai hoac khong phu hop | **ANTI-PATTERN xac nhan** |
| DP-3 | **WriteScreen** | Ratio 0.53-0.58. Nguoi retained it dung Write hon tuong doi. Khong nen dau tu them cho retention | **GIAM uu tien** |
| DP-4 | **AI Chat (ConvScr)** | Ratio 0.48-0.56. Nguoi retained it dung AI chat. Dau tu AI chat KHONG giup retention | **GIAM uu tien** |

#### MONETIZATION INSIGHT (Cap nhat)

| Event | S1 | S2 | Ratio | Nhan xet |
|-------|----|----|-------|----------|
| PaywallScr_Show | 1,356 | 334 | 0.74 | Thay paywall KHONG lien quan retention |
| PaywallScr_Buy_Click | 40 | 17 | 1.28 | Nhe, nhung nguoi retained co xu huong mua hon |
| premium_package_click | 71 | 51 | **2.16** | MANH - nguoi retained tuong tac premium nhieu |
| PreOrderScr_ApplyPromotion_Clicked | 38 | 35 | **2.77** | RAT MANH - nhung nguoi dung promotion se retained |
| OrderScr_Guide_Show | 38 | 37 | **2.93** | Tuong tu LockScr - gan 1:1 |
| purchased | 3 | 3 | 3.01 | 100% nguoi mua deu retained (du mau nho) |

**Ket luan monetization:** Funnel mua hang ro rang la retention signal. Nhung nguoi di sau vao flow mua (PreOrder, Order) gan nhu chac chan se quay lai. Dieu nay goi y: **chuong trinh khuyen mai som co the vua tang revenue vua tang retention.**

---

## 4. Phat hien Moi tu Du lieu Sach

### 4.1. "Reinstaller Profile" - Ai la nguoi go cai lai?

Du lieu cho thay reinstaller co dac diem:
- **Dung Notebook Search cuc nhieu** (378 -> 1 sau khi loai) - ho quay lai tim du lieu cu
- **Tao nhieu app_exception** (232 -> 25) - ho gap loi khi cai lai
- **Dung FlashCard nhieu** (740 -> 372, giam 50%) - ho co flashcard data tu truoc

**De xuat:** Thay vi de ho go-cai-lai, nen co **sync mechanism** hoac **account-based data backup** de ho khong mat du lieu khi doi dien thoai/reset. Dieu nay co the **chuyen reinstaller thanh true retained user**.

### 4.2. app_remove: Ty le go app cuc ky khac biet

- S1: 406 app_remove / 1,863 first_open = **21.8%** go app
- S2: 28 app_remove / 279 first_open = **10.0%** go app

Ratio = 0.46 - nguoi se quay lai co ty le go app thap hon **2.2 lan**. Dieu nay xac nhan du lieu sach dang hoat dong dung.

### 4.3. PracticeScr = 0 o S2 - Phat hien cuc ky quan trong

PracticeScr_Chose_Checked: S1 = 194, S2 = **0**
PracticeScr_Next_Clicked: S1 = 103, S2 = **0**

Day la **zero, khong phai thap** - nghia la KHONG CO bat ky nguoi dung retained nao su dung Practice Screen. Cac gia thuyet:
1. Practice Screen co UX te den muc nguoi dung tot (se retained) tranh xa
2. Practice Screen thu hut sai doi tuong - nhung nguoi chi muon "thu" roi bo di
3. Practice Screen dang o vi tri sai trong user journey - xuat hien qua som hoac qua muon

**De xuat:** Audit Practice Screen UX ngay lap tuc. Neu S2 = 0, co the feature nay dang **tich cuc lam hai retention** bang cach lam mat thoi gian cua new user vao mot trai nghiem khong co gia tri.

### 4.4. Dictionary Depth = Retention (Manh hon sau lam sach)

| Dictionary event | Ratio cu (uoc tinh) | Ratio moi | Thay doi |
|------------------|---------------------|-----------|----------|
| DictScr_Query_Submit | ~1.4 | 1.57 | TANG |
| DictScr_Word_Audio_Clicked | ~1.3 | 1.52 | TANG |
| DictScr_Gram_Result | ~1.7 | 1.99 | TANG |
| DictScr_Kanji_Item_Clicked | ~1.8 | 2.17 | TANG |
| DictScr_ItemSug_Clicked | ~1.5 | 1.71 | TANG |

Moi ratio dictionary deu TANG sau khi lam sach. Dieu nay xac nhan: **Dictionary depth la tin hieu retention that su, khong bi nhieu boi reinstaller.** Nguoi dung cang di sau vao dictionary (Kanji detail, Grammar, Audio) thi cang co kha nang quay lai.

### 4.5. AI Chatbot: Dau tu nhieu nhung KHONG giup retention

| Event | S1 | S2 | Ratio |
|-------|----|----|-------|
| AI_ConvScr_Show | 134 | 38 | 0.85 |
| ConvScr_Send_Clicked | 171 | 27 | **0.48** |
| ConvScr_Show | 144 | 27 | **0.56** |
| HomeScr_AI_Chatbot_Clicked | 144 | 33 | 0.69 |

Moi metric AI chat deu co ratio **duoi 1.0**. Nguoi dung retained KHONG dung AI chat nhieu hon. Thuc te ho dung IT HON. Day la red flag cho bat ky ke hoach dau tu lon nao vao AI chatbot nhu mot retention lever.

### 4.6. LockScreen: "Near-Perfect Retention Predictor"

So lieu LockScreen trong du lieu sach la dac biet:
- LockScr_Show: 168 (S1) vs 164 (S2) - **ty le 1:0.98**
- LockScr_Audio_Clicked: 78 vs 78 - **ty le 1:1 tuyet doi**
- LockScr_Previous_Clicked: 59 vs 59 - **ty le 1:1 tuyet doi**
- LockScr_Next_Clicked: 37 vs 37 - **ty le 1:1 tuyet doi**

Phan tich:
- 164 trong 168 nguoi dung LockScreen (97.6%) se quay lai su dung app
- Chi co 4 nguoi dung LockScreen ma khong quay lai
- **LockScreen activation gần nhu la "guarantee" cua retention**

Nhung van de: Chi 168/1,863 = **9.0% nguoi dung moi** kich hoat LockScreen. Neu ta tang duoc con so nay len 25-30%, retention co the tang tu 13% len **20-25%** (uoc tinh dua tren ty le LockScreen->Retained).

---

## 5. Tom tat va Ke hoach Hanh dong

### 5.1. Buc tranh tong the (Du lieu sach)

```
RETENTION THUC TE: 13.0% (te hon 14.5% tuong truoc)

TOP 3 RETENTION PREDICTORS (da xac nhan sau lam sach):
1. LockScreen activation    -> 97.6% retained rate | Chi 9% kich hoat
2. Notebook add from Dict   -> Ratio 1.71-2.79     | ~15% thuc hien
3. Notification + TodayQuiz -> Ratio 1.41-1.94     | ~25% opt-in

TOP 3 ANTI-PATTERNS (nguoi dung NAY se KHONG quay lai):
1. PracticeScreen usage     -> Ratio 0.00 (S2=0!)
2. AI Chat deep usage       -> Ratio 0.48
3. Write Screen             -> Ratio 0.53
```

### 5.2. So sanh uu tien: Cu vs Moi

| Uu tien | Bo cu | Bo moi (sach) | Thay doi |
|---------|-------|---------------|----------|
| P0-1 | LockScreen activation | LockScreen activation | **KHONG DOI - xac nhan manh hon** |
| P0-2 | Notebook ecosystem | Notebook ADD (khong phai Search) | **THU HEP** - chi tap trung vao hanh vi THEM tu |
| P0-3 | Onboarding fix | Onboarding fix | KHONG DOI |
| P1-1 | TodayQuiz | TodayQuiz | KHONG DOI - ratio tang |
| P1-2 | Notification | Notification | KHONG DOI |
| P1-3 | MOI | QuickSearch expansion | **MOI** |
| P1-4 | MOI | Kanji deep-dive | **MOI** |
| Cu P1 | Notebook Search UX | **BI LOAI** | Xac nhan la reinstaller behavior |
| Cu P1 | Practice improvement | **BI LOAI** | S2=0, anti-pattern |

### 5.3. Impact Estimate (Cap nhat)

| Hanh dong | Nguoi dung affected | Retention lift (uoc tinh) | Effort |
|-----------|--------------------|-----------------------------|--------|
| LockScreen activation 9% -> 25% | ~300 them/thang | +3-5pp retention (13% -> 16-18%) | M |
| Notebook add nudge in Dict | ~200 them/thang | +1-2pp retention | S |
| Practice Screen audit/remove | Tranh mat ~194 nguoi/thang vao anti-pattern | +0.5-1pp | S |
| TodayQuiz prominence | ~150 them/thang | +0.5-1pp | S |
| **Tong cong neu lam tat ca** | | **13% -> 18-22% retention** | |

### 5.4. Cau hoi mo can tra loi

1. **LockScreen: Causation hay Correlation?** Nguoi kich hoat LockScreen co retained vi LockScreen, hay vi ho da la nguoi dung committed san? Can A/B test: force-show LockScreen setup cho 50% new user va do retention.

2. **Practice Screen: Tai sao S2=0?** Can xem lai UX flow - nguoi dung den Practice Screen tu dau? Co phai tu Onboarding? Neu Practice la buoc trong Onboarding va no lam nguoi dung committed bo di, do la van de lon.

3. **Reinstaller: Bao nhieu nguoi?** ~42 nguoi trong 279 (15%) S2 cu la reinstaller. Dieu nay goi y co mot nhom nguoi dung THICH Mazii nhung mat du lieu. Data sync/backup co the la feature co ROI cao.

4. **AI Chat: Nen lam gi?** Ratio < 1.0 cho thay AI chat khong giup retention. Nhung neu no la selling point cho premium? Can tach rieng: AI chat co tang conversion-to-paid khong, du khong tang retention?

---

> **Ket luan cuoi:** Du lieu sach xac nhan va lam manh them cac gia thuyet tu du lieu cu. LockScreen la retention lever #1 khong the choi cai. Notebook ADD (khong phai Search) la #2. Cac "feature hao nhoang" nhu AI Chat, Write, Practice deu la anti-pattern cho retention. Tap trung vao nhung gi da duoc chung minh, khong phai nhung gi nghe hay.
