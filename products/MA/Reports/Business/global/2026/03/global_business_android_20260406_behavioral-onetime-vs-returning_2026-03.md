# Phan tich hanh vi nguoi dung: Mot lan vs. Quay lai - Android (2026-03-09)

**Tac gia**: Alex (PM)
**Ngay**: 2026-04-06
**Du lieu**: Path Exploration - 2026-03-09
**Segments**: Nguoi dung 1 lan (S1: 171,844 events) vs. Nguoi dung lan dau se quay lai (S2: 65,512 events)

---

## 1. Tong quan hai nhom nguoi dung

### Boi canh du lieu

| Chi so | S1 (Mot lan) | S2 (Quay lai) | Ty le S1/S2 |
|--------|-------------|---------------|-------------|
| Tong events | 171,844 | 65,512 | 2.62x |
| session_start | 2,315 | 885 | 2.62x |
| first_open | 1,896 | 321 | 5.91x |
| daily_active | 1,483 | 375 | 3.95x |

**Nhan dinh quan trong**: S1 co 1,896 first_open so voi S2 chi co 321 -- nghia la trong ngay 09/03, co khoang 2,217 nguoi dung moi tren Android. Trong so do, chi khoang **14.5% (321/2,217)** se quay lai app. Noi cach khac, **85.5% nguoi dung moi bo app sau lan dung dau tien**. Day la van de retention nghiem trong.
**Sản phẩm:** Mazii (MA)

Tuy nhien, nhom quay lai (S2) tuy it nguoi hon nhung co cuong do su dung cao hon ro ret: trung binh moi phien cua ho tao ra nhieu event hon, dac biet o cac tinh nang cot loi.

### Dac diem chinh cua tung nhom

**Nguoi dung 1 lan (S1)**:
- "Luot qua" nhieu man hinh nhung khong di sau
- Tuong tac nhieu voi quang cao (ad_impression chiem 6.26% tong events)
- Thoat nhanh o cac buoc onboarding
- Go app voi ty le cao bat thuong

**Nguoi dung quay lai (S2)**:
- Di sau vao tinh nang cot loi (tu dien, flashcard, notebook)
- Tuong tac nhieu chieu voi noi dung (nghe audio, xem vi du, dich)
- Thiet lap cac hook nhu notification, notebook
- Hoan thanh cac flow dai hon (onboarding, test, study)

---

## 2. Phan tich hanh vi theo Funnel

### 2.1 Onboarding Funnel

De phan tich funnel, toi tinh ty le tung buoc so voi first_open cua moi segment:

| Buoc Onboarding | S1 | S1 % first_open | S2 | S2 % first_open | Gap |
|-----------------|-----|-----------------|-----|-----------------|-----|
| first_open | 1,896 | 100% | 321 | 100% | -- |
| SplashScr_Show | 2,753 | 145%* | 1,156 | 360%* | +215pp |
| OnboardingScr_Show | 1,928 | 101.7% | 378 | 117.8% | +16pp |
| OnboardingScr_Continue_Clicked | 18 | **0.95%** | 30 | **9.35%** | **+8.4pp** |
| LanguageScr_Show | 2,007 | -- | 386 | -- | -- |
| LanguageScr_Continue_Clicked | 1,656 | 82.5%** | 359 | 93.0%** | +10.5pp |
| LevelScr_Show | 1,574 | -- | 351 | -- | -- |
| LevelScr_Continue_Clicked | 1,466 | 93.1%*** | 296 | 84.3%*** | -8.8pp |
| HomeScr_Show | 8,710 | -- | 3,241 | -- | -- |

*Splash co the hien nhieu lan/phien. **Tinh theo LanguageScr_Show. ***Tinh theo LevelScr_Show.

**Phat hien quan trong nhat**: OnboardingScr_Continue_Clicked -- chi 0.95% nguoi dung 1 lan bam Continue o man hinh onboarding, so voi 9.35% nguoi dung quay lai. Day la diem nga cuc ky nghiem trong. Tuy nhien, can kiem tra lai flow vi LanguageScr_Show van co so cao, co the OnboardingScr la mot buoc rieng biet khong bat buoc.

Ngoai ra, du lieu OnboardingScr_Back_Clicked: S1 = 65, S2 = 10 -- nguoi dung 1 lan bam Back o onboarding gap 6.5x so voi nguoi quay lai (nhung proportionally chi gap ~2.5x). Dieu nay cho thay nguoi dung 1 lan co xu huong bo qua hoac quay lai khi gap man hinh onboarding.

### 2.2 Core Feature Usage

Toi chuan hoa bang cach tinh % cua tung event so voi tong events cua moi segment (proportion):

#### Tu dien (Dictionary) -- Tinh nang cot loi

| Event | S1 % | S2 % | Ty le S2/S1 | Nhan dinh |
|-------|------|------|-------------|-----------|
| DictScr_Word_Show | 2.58% | 3.11% | **1.21x** | S2 dung tu dien nhieu hon 21% |
| DictScr_Word_Result_Success | 2.10% | 3.11% | **1.48x** | S2 tra tu thanh cong nhieu hon 48% |
| DictScr_Query_Submit | 1.74% | 2.56% | **1.48x** | S2 chu dong tra tu nhieu hon 48% |
| DictScr_Word_Audio_Clicked | 1.28% | 1.70% | **1.33x** | S2 nghe phat am nhieu hon 33% |
| DictScr_ItemSug_Clicked | 0.69% | 1.06% | **1.54x** | S2 bam goi y nhieu hon 54% |
| DictScr_Word_Trans_Result | 0.52% | 0.77% | **1.48x** | S2 xem ket qua dich nhieu hon 48% |
| DictScr_Kanji_Show | 0.62% | 0.79% | **1.28x** | |
| DictScr_Kanji_Result | 0.41% | 0.54% | **1.30x** | |
| DictScr_WriteTrans_Clicked | 0.34% | 0.52% | **1.54x** | S2 dung viet de tra nhieu hon 54% |
| DictScr_Word_Selected | 0.27% | 0.36% | **1.34x** | |
| DictScr_Word_AI_Clicked | 0.0017% | 0.0168% | **9.6x** | S2 dung AI trong tu dien gap gan 10 lan! |

**Insight**: Nhom quay lai khong chi tra tu nhieu hon ma con **khai thac sau hon** -- ho nghe audio, xem vi du, dung AI suggest, bam vao goi y. Day la dau hieu cua nguoi dung thuc su hoc, khong chi "thu xem".

#### Flashcard

| Event | S1 % | S2 % | Ty le S2/S1 |
|-------|------|------|-------------|
| FlashCardScr_Card_Swiped | 0.85% | 1.27% | **1.48x** |
| FlashCardScr_Card_Flip | 0.77% | 1.13% | **1.48x** |
| FlashCardScr_Show | 0.063% | 0.069% | 1.08x |
| FlashCardScr_Filter_Selected | 0.077% | 0.047% | 0.62x |

**Insight**: Nhom quay lai tuong tac voi flashcard nhieu hon ~48% ve proportional. Ho lat the va vuot the nhieu hon. Dac biet, so card_flip va card_swiped cua S2 rat cao, cho thay ho thuc su hoc chu khong chi mo xem.

#### Notebook (So tay tu vung)

| Event | S1 % | S2 % | Ty le S2/S1 |
|-------|------|------|-------------|
| NoteScr_Show | 0.32% | 0.48% | **1.48x** |
| NoteScr_ChoseItem_Clicked | 0.13% | 0.31% | **2.42x** |
| NotebookDetailScr_Search_Submit | 0.22% | 0.58% | **2.62x** |
| NotebookDetailScr_Show | 0.22% | 0.41% | **1.87x** |
| NotebookDetailScr_Back_Clicked | 0.10% | 0.28% | **2.68x** |
| DictScr_Word_AddToNotebook_Clicked | 0.17% | 0.27% | **1.59x** |
| AddToNotebookScr_Item_Clicked | 0.075% | 0.20% | **2.68x** |
| AddEntryScr_Show | 0.087% | 0.19% | **2.19x** |
| AddEntryScr_Done_Clicked | 0.063% | 0.16% | **2.51x** |

**Day la phat hien quan trong nhat cua toan bo phan tich.**

Notebook la tinh nang co **su khac biet lon nhat** giua hai nhom. Nguoi dung quay lai tuong tac voi notebook gap 1.5x den 2.7x so voi nguoi dung 1 lan. Ho khong chi mo xem ma con:
- Chon item trong notebook (2.42x)
- Tim kiem trong notebook (2.62x)
- Them tu moi vao notebook (1.59x - 2.68x)
- Hoan thanh viec them tu (AddEntryScr_Done_Clicked: 2.51x)

**Gia thuyet ve "Aha Moment"**: Viec tao va su dung notebook ca nhan co the la diem "aha moment" -- khi nguoi dung cam thay app la cong cu hoc tap CUA HO chu khong chi la mot tu dien chung chung.

#### Study & Test

| Event | S1 % | S2 % | Ty le S2/S1 |
|-------|------|------|-------------|
| StudyScr_Show | 1.53% | 1.19% | **0.78x** (S1 cao hon!) |
| TestScr_Content_Show | 0.46% | 0.36% | 0.79x |
| TestScr_Prepare_Show | 0.30% | 0.24% | 0.80x |
| ListTestScr_Show | 1.01% | 0.83% | 0.82x |
| ListTestScr_N5_Show | 0.92% | 0.74% | 0.81x |

**Bat ngo**: Man hinh Study va Test thuc te co proportion CAO HON o nhom 1 lan. Dieu nay goi y rang nhieu nguoi dung 1 lan den app vi muc dich "on thi" nhung khong tim thay gia tri du de quay lai. Ho mo Study, mo Test nhung khong chuyen hoa thanh hanh vi hoc thuong xuyen.

#### Tin tuc & Cong dong (News & Community)

| Event | S1 % | S2 % | Ty le S2/S1 |
|-------|------|------|-------------|
| NewsScr_Show | 0.32% | 0.22% | 0.67x |
| HomeScr_News_Clicked | 0.31% | 0.19% | 0.61x |
| ComScr_Show | 1.19% | 0.78% | 0.65x |
| HomeScr_CommunityTab_Clicked | 0.0093% | 0.037% | **3.93x** |

**Insight**: Nguoi dung 1 lan mo man hinh tin tuc va cong dong nhieu hon (proportionally), nhung nguoi quay lai lai chu dong bam vao tab Community gap ~4x. Dieu nay goi y nguoi quay lai da kham pha va quay lai vi cong dong, con nguoi 1 lan chi luot qua.

### 2.3 Retention Hooks

| Event | S1 % | S2 % | Ty le S2/S1 | Y nghia |
|-------|------|------|-------------|---------|
| notification_shown | 0.47% | 0.73% | **1.56x** | S2 nhan notification nhieu hon |
| notification_receive | 0.31% | 0.28% | 0.91x | Tuong duong |
| HomeScr_NotiDialog_Show | 0.29% | 0.38% | **1.31x** | S2 thay dialog notification nhieu hon |
| HomeScr_NotiDialog_Save_Clicked | 0.16% | 0.19% | **1.24x** | S2 luu cai dat noti nhieu hon |
| HomeScr_NotiDialog_VocabReview_On | 0.11% | 0.13% | **1.16x** | |
| HomeScr_NotiDialog_AppNoti_On | 0.11% | 0.13% | **1.13x** | |
| HomeScr_NotiDialog_Study_On | 0.10% | 0.12% | **1.16x** | |
| LockScr_Show | 0.12% | 0.31% | **2.57x** | S2 dung Lock Screen gap 2.6x! |
| LockScr_Audio_Clicked | 0.052% | 0.14% | **2.62x** | |
| Noti_permission | 0.20% | 0.26% | **1.29x** | S2 cap quyen noti nhieu hon |
| Notification_Local_Clicked | 0.015% | 0.035% | **2.41x** | S2 bam vao local noti nhieu hon |

**Insight**: Lock Screen (man hinh khoa hien tu vung) la retention hook manh nhat. Nguoi quay lai dung tinh nang nay gap 2.6x. Day cung la ung cu vien "aha moment" -- khi nguoi dung cai dat hoc tu vung tren man hinh khoa, ho da cam ket viec hoc vao cuoc song hang ngay.

---

## 3. Cac hanh vi khac biet noi bat nhat

### 3.1 Events ma nguoi QUAY LAI engagement cao hon dang ke (S2/S1 ratio > 1.5x)

| Event | S1 Prop | S2 Prop | S2/S1 | Giai thich |
|-------|---------|---------|-------|------------|
| DictScr_Word_AI_Clicked | 0.0017% | 0.017% | **9.60x** | AI trong tu dien |
| app_exception | 0.053% | 0.354% | **6.69x** | S2 gap loi nhieu hon? Hoac dung lau hon nen gap nhieu loi |
| page_view | 0.086% | 0.371% | **4.34x** | Web view / noi dung sau |
| HomeScr_CommunityTab_Clicked | 0.0093% | 0.037% | **3.93x** | Cong dong |
| HomeScr_Banner_Show | 0.043% | 0.249% | **5.78x** | Banner tren Home |
| HomeScr_LearnTab_Clicked | 0.012% | 0.053% | **4.59x** | Tab Hoc |
| HomeScr_ExamTab_Clicked | 0.013% | 0.050% | **3.76x** | Tab Thi |
| OnboardingScr_Continue_Clicked | 0.010% | 0.046% | **4.37x** | Hoan thanh onboarding |
| NotebookDetailScr_Search_Submit | 0.22% | 0.58% | **2.62x** | Tim trong notebook |
| LockScr_Show | 0.12% | 0.31% | **2.57x** | Man hinh khoa |
| AddToNotebookScr_Item_Clicked | 0.075% | 0.20% | **2.68x** | Them vao notebook |
| NoteScr_ChoseItem_Clicked | 0.13% | 0.31% | **2.42x** | Chon item notebook |
| ATT_permission | 0.0058% | 0.035% | **6.03x** | Cap quyen tracking |

### 3.2 Events ma nguoi MOT LAN engagement cao hon dang ke (S1/S2 ratio > 1.5x)

| Event | S1 Prop | S2 Prop | S1/S2 | Giai thich |
|-------|---------|---------|-------|------------|
| app_remove | 0.239% | 0.052% | **4.59x** | Go app! |
| aud_enter_resurrected_30d | 0.801% | 0.371% | **2.16x** | Nguoi quay lai sau 30 ngay roi bo |
| first_open | 1.103% | 0.490% | **2.25x** | Tu nhien -- S1 la nguoi moi |
| ad_impression | 6.26% | 4.99% | **1.25x** | Xem quang cao |
| click_iaa | 0.143% | 0.078% | **1.84x** | Bam quang cao |
| ad_click | 0.087% | 0.046% | **1.91x** | Bam quang cao |
| HomeScr_SwipeEnd | 1.85% | 1.60% | **1.15x** | Vuot het Home |
| LanguageScr_Scrooll_To_End | 0.895% | 0.452% | **1.98x** | Scroll het trang ngon ngu |
| premium_scr_scroll | 1.14% | 1.20% | 1.05x | Tuong duong |
| WriteScr_Show | 0.237% | 0.121% | **1.97x** | Mo viet |
| HomeScr_Write_Clicked | 0.216% | 0.102% | **2.12x** | Bam viet |
| PracticeScr_Chose_Checked | 0.113% | 0.026% | **4.34x** | Lam bai tap |
| PracticeScr_Next_Clicked | 0.060% | 0.000% | Inf | S2 = 0! |
| ConvScr_Send_Clicked | 0.100% | 0.041% | **2.41x** | Gui tin nhan conversation |
| ConvScr_Mic1_Clicked | 0.024% | 0.0015% | **15.6x** | Dung mic hoi thoai |
| HomeScr_Progress_Detail_Clicked | 0.141% | 0.078% | **1.82x** | Xem tien do |
| HomeScr_WeeklyPlan_Detail_Clicked | 0.141% | 0.087% | **1.63x** | Ke hoach tuan |
| ProgressScr_Goal_Show | 0.137% | 0.078% | **1.76x** | Thiet lap muc tieu |

### 3.3 Giai thich: "Aha Moment" la gi?

Dua tren du lieu, co **3 ung cu vien chinh cho "Aha Moment"**:

**1. Them tu vao Notebook ca nhan (Confidence: Cao)**
- Moi chi so lien quan den notebook deu cho thay nguoi quay lai engagement gap 1.5-2.7x
- Hanh vi "AddEntryScr_Done_Clicked" (hoan thanh them tu) la 2.51x -- ho khong chi mo xem ma thuc su TAO noi dung
- Day la diem chuyen tu "dung thu" sang "so huu" -- app tro thanh cong cu ca nhan

**2. Su dung Lock Screen de hoc (Confidence: Trung binh - Cao)**
- LockScr_Show: 2.57x, LockScr_Audio_Clicked: 2.62x
- Khi nguoi dung cai dat tu vung tren man hinh khoa, ho da tich hop viec hoc vao cuoc song hang ngay
- Day la dau hieu cam ket (commitment device)

**3. Kham pha AI trong tu dien (Confidence: Trung binh - Thap, mau nho)**
- DictScr_Word_AI_Clicked: 9.6x -- nhung raw count rat thap (3 vs 11)
- Can them du lieu de xac nhan, nhung day la tin hieu som ve gia tri cua AI feature

**Nhung gi KHONG phai la aha moment** (du tuong nhu vay):
- Study/Test screens: Nguoi 1 lan thuc ra MO cac man hinh nay nhieu hon proportionally. Viec mo Study khong du -- can co gia tri cu the de giu nguoi dung.
- Write (Viet): Nguoi 1 lan bam vao tinh nang Viet nhieu hon gap 2x. Co the tinh nang nay hap dan ban dau nhung khong du "sticky".
- Progress/Goal: Nguoi 1 lan thiet lap muc tieu nhieu hon -- nhung khong quay lai de theo duoi. Day la "empty goal setting".

---

## 4. Insight ve Monetization

### Paywall & Premium Behavior

| Event | S1 % | S2 % | S2/S1 | Nhan dinh |
|-------|------|------|-------|-----------|
| PaywallScr_Show | 0.794% | 0.516% | **0.65x** | S1 THAY paywall nhieu hon! |
| PaywallScr_Image_Swipe | 0.755% | 0.519% | 0.69x | S1 vuot anh paywall nhieu hon |
| PaywallScr_Close_Clicked | 0.476% | 0.327% | 0.69x | S1 dong paywall nhieu hon |
| PaywallScr_Buy_Click | 0.023% | 0.026% | 1.12x | Tuong duong |
| PaywallScr_RewardAds_Click | 0.093% | 0.053% | 0.57x | S1 xem ads de mo khoa nhieu hon |
| premium_scr_scroll | 1.14% | 1.20% | 1.05x | Tuong duong |
| premium_package_click | 0.044% | 0.087% | **1.97x** | S2 bam chon goi premium nhieu gap 2x! |
| Upg_Scr_Show | 0.216% | 0.256% | 1.19x | |
| HomeScr_Upgrade_Clicked | 0.087% | 0.079% | 0.91x | |
| ProfileScr_Upgrade_Clicked | 0.023% | 0.032% | 1.38x | |
| upgrade_navbar_click | 0.012% | 0.032% | **2.62x** | S2 bam nang cap tu navbar nhieu hon |
| UpgScr_PremiumAI_Clicked | 0.016% | 0.015% | 0.97x | |
| PreOrderScr_Show | 0.033% | 0.058% | **1.75x** | S2 xem pre-order nhieu hon |
| PreOrderScr_Continue_Clicked | 0.016% | 0.032% | **2.04x** | S2 tiep tuc mua nhieu hon |
| PreOrderScr_ApplyPromotion_Clicked | 0.022% | 0.053% | **2.42x** | S2 ap dung khuyen mai nhieu hon |
| OrderScr_Show | 0.012% | 0.024% | **2.00x** | S2 den man hinh dat hang nhieu hon |

**Phat hien monetization cuc ky quan trong:**

1. **Nguoi dung 1 lan THAY paywall nhieu hon nhung KHONG mua.** Ho gap paywall (0.794% vs 0.516%), vuot xem anh, roi DONG (close 0.476% vs 0.327%). Day la "paywall fatigue" -- ho bi chan boi paywall truoc khi cam nhan gia tri.

2. **Nguoi quay lai tuy thay paywall it hon nhung CHUYEN DOI tot hon.** premium_package_click cua S2 gap 1.97x. upgrade_navbar_click gap 2.62x. PreOrderScr flow cua S2 deu cao hon 1.75-2.42x. Ho da cam nhan gia tri nen san sang tra tien.

3. **Paywall dang xuat hien QUA SOM trong hanh trinh nguoi dung moi.** Khi nguoi dung chua cam nhan gia tri, paywall chi tao ma sat va gop phan vao viec bo app. Nguoi dung 1 lan co app_remove proportion gap 4.59x nguoi quay lai -- va paywall la mot yeu to gop phan.

4. **Reward ads la "cua thoat" cho nguoi 1 lan.** PaywallScr_RewardAds_Click cua S1 gap 1.63x -- ho chon xem quang cao de tranh tra tien. Day la dau hieu ho chua san sang mua.

### Ty le chuyen doi paywall rough estimate:

- S1: PaywallScr_Buy_Click / PaywallScr_Show = 40/1364 = **2.93%**
- S2: PaywallScr_Buy_Click / PaywallScr_Show = 17/338 = **5.03%**

Nguoi quay lai co ty le bam mua gap **1.72x** khi ho thay paywall. Nhung con so tuyet doi van thap -- can cai thien gia tri truoc paywall.

---

## 5. De xuat san pham cu the

Dua tren toan bo phan tich, toi de xuat 5 sang kien cu the, sap xep theo RICE:

### 5.1 [P0] Thiet ke lai Onboarding - Huong den "Aha Moment" nhanh hon

**Van de**: 85.5% nguoi dung moi khong quay lai. Onboarding hien tai tap trung vao cai dat (chon ngon ngu, chon trinh do) thay vi tao gia tri ngay lap tuc.

**De xuat**:
- Thay doi flow onboarding: Sau khi chon ngon ngu va trinh do, **bat nguoi dung tra 1 tu** (tu pho bien nhat cua trinh do ho chon) va **them ngay vao notebook dau tien** duoc tao tu dong
- Gioi thieu Lock Screen feature ngay trong onboarding voi 1 tap de bat
- Giam so buoc truoc khi nguoi dung thay gia tri tu 5-6 buoc xuong 3 buoc

**Chi so thanh cong**:
- Ty le hoan thanh onboarding: tu ~1% len 15%+ (dua tren OnboardingScr_Continue_Clicked)
- D1 retention: tang 14.5% len 20%+ trong 60 ngay

**Effort**: M (3-4 tuan, 2 engineers)
**RICE**: Reach: 2,200 users/ngay x Impact: 2 x Confidence: 70% x Effort: 1 = **3,080**

### 5.2 [P0] Tri hoan Paywall - Khong hien thi cho nguoi dung chua dat aha moment

**Van de**: Paywall xuat hien qua som, tao ma sat va gop phan vao ty le go app 4.59x.

**De xuat**:
- Khong hien thi bat ky paywall nao cho den khi nguoi dung da:
  (a) Tra thanh cong it nhat 3 tu, HOAC
  (b) Them 1 tu vao notebook, HOAC
  (c) Hoan thanh 1 phien flashcard (5+ card flips)
- Thay paywall bang "soft upgrade nudge" (nhu banner nho) sau khi dat dieu kien tren
- Chi hien full paywall khi nguoi dung bam vao tinh nang premium cu the

**Chi so thanh cong**:
- Giam app_remove trong 24h dau: tu 0.239% xuong < 0.10%
- Tang paywall conversion rate: tu 2.93% len 5%+
- D1 retention: tang 2-3pp

**Effort**: S (1-2 tuan, 1 engineer -- chu yeu la logic dieu kien)
**RICE**: Reach: 2,200 x Impact: 2 x Confidence: 80% / Effort: 0.5 = **7,040**

### 5.3 [P1] "Notebook dau tien" - Tao notebook tu dong va huong dan them tu

**Van de**: Notebook la retention hook manh nhat (2.4-2.7x gap) nhung nguoi dung moi khong biet no ton tai hoac khong biet cach dung.

**De xuat**:
- Tu dong tao 1 notebook "Tu vung cua toi" khi nguoi dung lan dau tra tu
- Sau khi tra tu thanh cong, hien thi tooltip/nudge: "Them vao so tay de on lai sau?" voi 1 tap
- Sau khi them 3 tu, hien thi: "Ban da co 3 tu moi! On tap bang Flashcard?" -- lien ket truc tiep den flashcard cua notebook do
- Tao "streak" nho: "Ban da hoc 3 tu moi hom nay" tren HomeScr

**Chi so thanh cong**:
- % nguoi dung moi them it nhat 1 tu vao notebook trong phien dau: tu ~8% (uoc tinh hien tai) len 25%
- D7 retention: tang 3-5pp
- Flashcard session sau khi them tu: 15%+ conversion

**Effort**: M (3 tuan, 2 engineers + 1 designer)
**RICE**: Reach: 2,200 x Impact: 3 x Confidence: 75% / Effort: 1 = **4,950**

### 5.4 [P1] Lock Screen Onboarding - Gioi thieu tinh nang nay som hon

**Van de**: Lock Screen la retention hook manh (2.6x gap) nhung bi "chon" sau trong app. Nguoi dung moi khong kham pha duoc.

**De xuat**:
- Them Lock Screen vao buoc cuoi cua onboarding: "Hoc tu vung moi khi mo dien thoai?" voi toggle bat/tat
- Tren HomeScr, them card gioi thieu Lock Screen cho nguoi dung chua bat (hien thi sau 2 phien)
- Pre-populate Lock Screen voi tu vung tu trinh do nguoi dung da chon

**Chi so thanh cong**:
- % nguoi dung moi bat Lock Screen: tu ~6% (uoc tinh) len 20%
- D7 retention cua nguoi bat Lock Screen vs. khong: do luong va so sanh

**Effort**: S-M (2 tuan)
**RICE**: Reach: 2,200 x Impact: 2 x Confidence: 65% / Effort: 0.75 = **3,813**

### 5.5 [P2] Cai thien Study/Test Flow - Tu "mo xem" thanh "hoc that"

**Van de**: Nguoi dung 1 lan MO Study va Test nhieu hon proportionally nhung khong quay lai. Ho den de on thi nhung khong tim thay gia tri du.

**De xuat**:
- Sau khi hoan thanh 1 bai test, hien thi: "Ban dung X/Y. Luu cac tu sai vao notebook de on lai?" (ket noi Test -> Notebook -> Flashcard loop)
- Them "mini quiz" 3 cau vao HomeScr (da co HomeScr_TodayQuiz nhung can lam noi bat hon)
- Goi y noi dung JLPT phu hop trinh do thay vi danh sach N5/N4/N3 chung chung

**Chi so thanh cong**:
- % nguoi hoan thanh test va them tu sai vao notebook: 20%+
- D7 retention cua nguoi dung den tu Study/Test flow: tang 5pp

**Effort**: M (3 tuan)
**RICE**: Reach: 1,000 x Impact: 1.5 x Confidence: 50% / Effort: 1 = **750**

---

## 6. Tom tat va Buoc tiep theo

### Buc tranh tong the

Mazii Android dang co **van de retention nghiem trong**: 85.5% nguoi dung moi bo app sau lan dau. Nguyen nhan goc re khong phai thieu tinh nang -- app da co nhieu tinh nang tot. Van de la **nguoi dung moi khong kham pha duoc gia tri nhanh du**.

### "Aha Moment" hypothesis (can validation them):

> **Khi nguoi dung them tu vung dau tien vao notebook ca nhan va/hoac bat hoc tu vung tren man hinh khoa, ho da chuyen tu "dung thu" sang "cam ket hoc" -- va kha nang quay lai tang dang ke.**

### Priority order (theo RICE):

| # | Sang kien | RICE | Effort | Timeline |
|---|-----------|------|--------|----------|
| 1 | Tri hoan Paywall | 7,040 | S | 2 tuan |
| 2 | Notebook dau tien + nudge | 4,950 | M | 3 tuan |
| 3 | Lock Screen onboarding | 3,813 | S-M | 2 tuan |
| 4 | Thiet ke lai Onboarding | 3,080 | M | 4 tuan |
| 5 | Cai thien Study/Test | 750 | M | 3 tuan |

### Buoc tiep theo ngay lap tuc:

1. **Tuan nay**: Chay phan tich cohort de xac nhan gia thuyet "Aha Moment" -- nhung nguoi dung da them tu vao notebook trong phien dau tien co D7 retention cao hon bao nhieu?
2. **Tuan nay**: Phong van 5-10 nguoi dung quay lai de hieu dong co va hanh vi cua ho
3. **Tuan toi**: Bat dau implement "Tri hoan Paywall" (P0, effort nho nhat, impact lon nhat)
4. **Sprint sau**: Design sprint cho "Notebook dau tien" + Lock Screen onboarding

---

## Phu luc: Phuong phap tinh toan

- **Normalization**: Moi event duoc tinh = (event count / total segment events) de tao ty le proportion
- **So sanh**: Ty le S2/S1 = (S2 proportion / S1 proportion). Gia tri > 1.0 nghia la nguoi quay lai engagement cao hon
- **Luu y**: Mot so event co raw count thap (< 30), ket qua co the khong co y nghia thong ke. Cac ket luan chinh deu dua tren events co raw count > 100
- **Han che**: Du lieu la path exploration 1 ngay (09/03/2026), can xac nhan xu huong voi du lieu nhieu ngay hon
