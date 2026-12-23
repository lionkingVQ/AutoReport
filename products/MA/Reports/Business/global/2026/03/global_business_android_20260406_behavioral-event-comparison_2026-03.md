# Mazii Android - Phan tich So sanh Du lieu Sach vs Du lieu Cu: Loai bo Reinstaller

> **Ngay bao cao:** 06/04/2026 | **Du lieu:** Path Exploration ngay 2026-03-09 (cleaned)
> **Nen tang:** Android
> **Phuong phap:** Normalized Index Analysis - So sanh OLD (co reinstaller) vs NEW (da loai reinstaller)
> **Tac gia:** Analytics Reporter

---

## 1. So sanh thong ke co ban OLD vs NEW

### 1.1 Tong quan thay doi du lieu

| Chi so | OLD S1 | NEW S1 | Thay doi S1 | OLD S2 | NEW S2 | Thay doi S2 |
|--------|--------|--------|-------------|--------|--------|-------------|
| **Tong events** | 171,844 | 162,228 | -5.6% (-9,616) | 65,512 | 53,954 | **-17.6%** (-11,558) |
| **first_open** | 1,896 | 1,863 | -1.7% (-33) | 321 | 279 | **-13.1%** (-42) |
| **Ty le S1/S2** | 2.62x | 3.01x | +14.9% | -- | -- | -- |
| **Retention rate** | 14.5% | 13.0% | **-1.5pp** | -- | -- | -- |

### 1.2 Phan tich y nghia

**Phat hien quan trong nhat:** Seg2 mat 17.6% events khi loai reinstaller, trong khi Seg1 chi mat 5.6%. Dieu nay co nghia:
> **Sản phẩm:** Mazii (MA)

1. **Trong nhom "nguoi dung quay lai" cu, ~18% hanh vi thuc chat la tu nguoi go app roi cai lai** -- khong phai retention thuc su.
2. **Retention rate thuc te la 13.0%, khong phai 14.5%** -- giam 1.5 diem phan tram.
3. **Ty le tong events S1/S2 tang tu 2.62x len 3.01x** -- nguoi dung quay lai "thuc" it hon, nhung cuong do su dung cua ho the nao?

### 1.3 Cuong do su dung (NEW)

| Chi so | NEW S1 | NEW S2 | Ket luan |
|--------|--------|--------|----------|
| Events/user (est.) | 162,228/1,863 = **87.1** | 53,954/279 = **193.4** | S2 van **2.22x** su dung nhieu hon |
| session_start/user | 2,202/1,863 = **1.18** | 710/279 = **2.54** | S2 van **2.15x** nhieu session hon |
| screen_view/user | 25,751/1,863 = **13.82** | 8,337/279 = **29.88** | S2 van **2.16x** nhieu man hinh hon |

**Ket luan:** Cuong do su dung cua nhom quay lai "thuc" van cao tuong duong du lieu cu (OLD: 2.25x events/user, NEW: 2.22x). Reinstaller khong lam sai lech chi so cuong do nhieu.

---

## 2. Tinh lai Index cho tat ca nhom tinh nang chinh

### Cong thuc:
- **Proportion S1** = event_count / 162,228
- **Proportion S2** = event_count / 53,954
- **Index** = (Prop S2 / Prop S1) x 100
- Index > 100: Nguoi dung quay lai tuong tac nhieu hon tuong doi
- Index < 100: Nguoi dung 1 lan tuong tac nhieu hon tuong doi

---

### 2.1 Tu dien (Dictionary)

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| DictScr_Show | 1226 | 459 | 0.7558% | 0.8507% | **112.6** | 117.0 | -4.4 |
| DictScr_Query_Submit | 2794 | 1455 | 1.7223% | 2.6967% | **156.6** | 147.7 | **+8.9** |
| DictScr_Word_Show | 4259 | 1877 | 2.6253% | 3.4788% | **132.5** | 120.8 | **+11.7** |
| DictScr_Word_Result_Success | 3340 | 1737 | 2.0589% | 3.2194% | **156.4** | 147.8 | **+8.6** |
| DictScr_Word_Audio_Clicked | 2140 | 1081 | 1.3191% | 2.0036% | **151.9** | 132.8 | **+19.1** |
| DictScr_Word_Trans_Result | 831 | 409 | 0.5122% | 0.7581% | **148.0** | 147.4 | +0.6 |
| DictScr_Word_AddToNotebook | 286 | 163 | 0.1763% | 0.3021% | **171.4** | 158.8 | **+12.6** |
| DictScr_Word_Selected | 454 | 226 | 0.2798% | 0.4189% | **149.7** | 134.0 | **+15.7** |
| DictScr_Word_Refresh | 234 | 140 | 0.1442% | 0.2595% | **179.9** | 164.8 | **+15.1** |
| DictScr_ItemSug_Clicked | 1165 | 661 | 0.7182% | 1.2251% | **170.6** | 153.3 | **+17.3** |
| DictScr_Kanji_Show | 1039 | 500 | 0.6405% | 0.9268% | **144.7** | 128.3 | **+16.4** |
| DictScr_Kanji_Result | 685 | 328 | 0.4223% | 0.6079% | **143.9** | 130.1 | **+13.8** |
| DictScr_Kanji_Selected | 535 | 256 | 0.3298% | 0.4745% | **143.9** | 127.8 | **+16.1** |
| DictScr_Kanji_Item_Clicked | 119 | 86 | 0.0733% | 0.1594% | **217.4** | 189.6 | **+27.8** |
| DictScr_WriteTrans_Clicked | 531 | 282 | 0.3273% | 0.5227% | **159.7** | 153.7 | +6.0 |
| DictScr_Gram_Result | 201 | 133 | 0.1239% | 0.2465% | **199.0** | 172.2 | **+26.8** |
| DictScr_Gram_Show | 246 | 79 | 0.1517% | 0.1464% | **96.5** | 88.1 | +8.4 |
| DictScr_Back_Clicked | 201 | 64 | 0.1239% | 0.1186% | **95.7** | 78.1 | **+17.6** |
| DictScr_Banner_Show | 1226 | 427 | 0.7558% | 0.7914% | **104.7** | 92.6 | **+12.1** |
| DictScr_Word_Tips_Show | 446 | 122 | 0.2749% | 0.2262% | **82.3** | 72.9 | +9.4 |
| DictScr_Word_Tips_Clicked | 146 | 35 | 0.0900% | 0.0649% | **72.1** | 62.9 | +9.2 |
| DictScr_Ex_Show | 358 | 136 | 0.2207% | 0.2521% | **114.2** | 102.1 | **+12.1** |
| DictScr_Ex_Selected | 259 | 108 | 0.1596% | 0.2002% | **125.4** | 110.9 | **+14.5** |
| DictScr_Ex_Result | 252 | 113 | 0.1554% | 0.2094% | **134.8** | 119.9 | **+14.9** |
| DictScr_JaJa_Show | 143 | 47 | 0.0882% | 0.0871% | **98.8** | 91.0 | +7.8 |
| DetailSearchScr_Query_Submit | 1930 | 879 | 1.1896% | 1.6291% | **136.9** | 124.3 | **+12.6** |
| DetailSearchScr_Show | 1084 | 508 | 0.6683% | 0.9415% | **140.9** | 133.7 | +7.2 |
| DetailSearchScr_Close_Clicked | 224 | 132 | 0.1381% | 0.2447% | **177.2** | 186.7 | -9.5 |
| DetailSearchScr_Previous_Clicked | 89 | 68 | 0.0549% | 0.1260% | **229.7** | 200.4 | **+29.3** |
| DetailSearchScr_Kanji_Selected | 132 | 57 | 0.0814% | 0.1056% | **129.8** | 115.5 | **+14.3** |
| DetailSearchScr_Word_Selected | 122 | 50 | 0.0752% | 0.0927% | **123.2** | 109.1 | **+14.1** |
| DictScr_KanjiRadicals_Clicked | 140 | 42 | 0.0863% | 0.0778% | **90.2** | 83.1 | +7.1 |

**Tong ket Tu dien NEW vs OLD:**
- **Trung binh Index tang khoang +12 diem** khi loai reinstaller
- Hau het events tu dien deu **tang Index**, cho thay reinstaller "pha loang" tin hieu tu dien cua nhom quay lai thuc
- **DictScr_Kanji_Item_Clicked: 189.6 -> 217.4 (+27.8)** va **DictScr_Gram_Result: 172.2 -> 199.0 (+26.8)** tang manh nhat
- **DetailSearchScr_Previous_Clicked: 200.4 -> 229.7 (+29.3)** -- tim kiem truoc do la tin hieu retention manh hon tu tuong

---

### 2.2 Flashcard & Notebook

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| FlashCardScr_Card_Swiped | 1127 | 367 | 0.6948% | 0.6802% | **97.9** | 148.1 | **-50.2** |
| FlashCardScr_Card_Flip | 832 | 372 | 0.5129% | 0.6894% | **134.4** | 147.5 | **-13.1** |
| NoteScr_Show | 419 | 117 | 0.2583% | 0.2169% | **84.0** | 147.9 | **-63.9** |
| NoteScr_ChoseItem_Clicked | 110 | 57 | 0.0678% | 0.1056% | **155.8** | 242.2 | **-86.4** |
| NoteScr_Back_Clicked | 154 | 40 | 0.0949% | 0.0741% | **78.1** | 67.3 | +10.8 |
| NotebookDetailScr_Show | 246 | 91 | 0.1517% | 0.1686% | **111.2** | 186.6 | **-75.4** |
| NotebookDetailScr_Search_Submit | 1 | 1 | 0.0006% | 0.0019% | **300.6** | 262.3 | +38.3 |
| NotebookDetailScr_Back_Clicked | 59 | 21 | 0.0364% | 0.0389% | **107.0** | 268.1 | **-161.1** |
| NotebookDetailScr_Add_Clicked | 85 | 61 | 0.0524% | 0.1131% | **215.7** | 193.9 | **+21.8** |
| AddToNotebookScr_Show | 292 | 166 | 0.1800% | 0.3077% | **170.9** | 163.3 | +7.6 |
| AddToNotebookScr_Item_Clicked | 126 | 117 | 0.0777% | 0.2169% | **279.2** | 270.4 | +8.8 |
| AddEntryScr_Show | 88 | 61 | 0.0542% | 0.1131% | **208.5** | 216.6 | -8.1 |
| AddEntryScr_Done_Clicked | 57 | 51 | 0.0351% | 0.0945% | **269.1** | 249.9 | **+19.2** |
| HomeScr_Notebook_Clicked | 409 | 117 | 0.2521% | 0.2169% | **86.0** | 106.5 | **-20.5** |
| PracticeDia_Show | 198 | 51 | 0.1221% | 0.0945% | **77.4** | 94.0 | **-16.6** |
| PracticeDia_Destroy | 197 | 51 | 0.1214% | 0.0945% | **77.8** | 94.5 | **-16.7** |

**Tong ket Flashcard & Notebook NEW vs OLD -- THAY DOI LON NHAT:**

**A. Cac su kien giam Index manh (reinstaller la "nguoi dung notebook gia"):**
- **NotebookDetailScr_Back_Clicked: 268.1 -> 107.0 (-161.1)** -- THAY DOI LON NHAT toan bo bao cao. Du lieu cu co 180/184, du lieu sach co 59/21. Reinstaller chiem 121/163 events cu = 74% events!
- **NoteScr_ChoseItem_Clicked: 242.2 -> 155.8 (-86.4)** -- van tich cuc nhung giam manh
- **NotebookDetailScr_Show: 186.6 -> 111.2 (-75.4)** -- giam hon 75 diem
- **NoteScr_Show: 147.9 -> 84.0 (-63.9)** -- CHUYEN TU TICH CUC SANG AM! Nguoi dung quay lai thuc it mo NoteScr hon

**B. Cac su kien van manh hoac manh hon:**
- **AddToNotebookScr_Item_Clicked: 270.4 -> 279.2 (+8.8)** -- them tu vao notebook van la tin hieu retention CUC MANH
- **AddEntryScr_Done_Clicked: 249.9 -> 269.1 (+19.2)** -- hoan thanh them tu van MANH
- **NotebookDetailScr_Add_Clicked: 193.9 -> 215.7 (+21.8)** -- them tu trong notebook van MANH

**C. Flashcard giam dang ke:**
- **FlashCardScr_Card_Swiped: 148.1 -> 97.9 (-50.2)** -- CHUYEN TU TICH CUC SANG TRUNG TINH! Reinstaller dung flashcard nhieu
- **FlashCardScr_Card_Flip: 147.5 -> 134.4 (-13.1)** -- giam nhung van tich cuc

**KET LUAN QUAN TRONG cho Notebook & Flashcard:**
Reinstaller la nhom dung Notebook (xem, duyet, quay lai) va Flashcard (vuot the) nhieu. Khi loai ho:
- **HANH VI "TAO" notebook van manh** (Add, Done, Item_Clicked: 210-280)
- **HANH VI "DUYET" notebook giam manh** (Show, Back, ChoseItem giam 60-160 diem)
- Flashcard Swipe mat tin hieu retention, chi Flip con tich cuc

=> **Tin hieu retention thuc su la TAO NOI DUNG trong notebook, khong phai chi DUYET notebook**

---

### 2.3 Kiem tra / JLPT (Test)

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| ListTestScr_Show | 1696 | 514 | 1.0455% | 0.9529% | **91.1** | 82.0 | +9.1 |
| ListTestScr_N5_Show | 1547 | 480 | 0.9536% | 0.8897% | **93.3** | 80.8 | **+12.5** |
| ListTestScr_N4_Show | 272 | 82 | 0.1677% | 0.1520% | **90.6** | 87.4 | +3.2 |
| ListTestScr_N3_Show | 125 | 41 | 0.0771% | 0.0760% | **98.6** | 82.7 | **+15.9** |
| ListTestScr_N1_Show | 166 | 55 | 0.1023% | 0.1019% | **99.6** | 86.9 | **+12.7** |
| ListTestScr_Item_Clicked | 536 | 161 | 0.3304% | 0.2984% | **90.3** | 80.3 | +10.0 |
| TestScr_Content_Show | 785 | 234 | 0.4839% | 0.4337% | **89.6** | 78.5 | **+11.1** |
| TestScr_Prepare_Show | 519 | 156 | 0.3199% | 0.2892% | **90.4** | 80.4 | +10.0 |
| TestScr_Prepare_StartNewTest | 384 | 142 | 0.2367% | 0.2632% | **111.2** | 97.7 | **+13.5** |
| TestScr_Submit_Clicked | 127 | 44 | 0.0783% | 0.0816% | **104.2** | 90.8 | **+13.4** |
| TestScr_Result_Show | 139 | 48 | 0.0857% | 0.0890% | **103.9** | 90.6 | **+13.3** |
| TestScr_Back_Clicked | 232 | 74 | 0.1430% | 0.1372% | **95.9** | 85.9 | +10.0 |
| JLPTScr_Show | 381 | 108 | 0.2349% | 0.2002% | **85.2** | 77.1 | +8.1 |
| JLPTScr_Item_Clicked | 177 | 82 | 0.1091% | 0.1520% | **139.3** | 126.2 | **+13.1** |
| JLPTScr_Practice_Clicked | 149 | 37 | 0.0919% | 0.0686% | **74.6** | 63.5 | **+11.1** |

**Tong ket Test/JLPT NEW vs OLD:**
- **Tat ca Index deu tang khoang 8-16 diem** khi loai reinstaller
- **TestScr_Prepare_StartNewTest: 97.7 -> 111.2** -- CHUYEN TU TRUNG TINH SANG TICH CUC! Nguoi dung quay lai thuc bat dau lam test nhieu hon
- **TestScr_Submit_Clicked: 90.8 -> 104.2** va **TestScr_Result_Show: 90.6 -> 103.9** -- cung chuyen tich cuc
- **JLPTScr_Item_Clicked: 126.2 -> 139.3** -- tang manh, chon JLPT cu the la tin hieu retention ro rang hon
- **KET LUAN:** Voi du lieu sach, Test KHONG con la nhom am toan bo. Cac buoc "lam test" va "xem ket qua" bay gio tich cuc. Chi "kham pha/browse test" moi am.

---

### 2.4 Dich thuat (Translation)

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| TransScr_Show | 1725 | 504 | 1.0633% | 0.9341% | **87.9** | 81.9 | +6.0 |
| TransScr_Translate_Submit | 468 | 180 | 0.2885% | 0.3336% | **115.6** | 117.4 | -1.8 |
| TransScr_Translate_Result | 385 | 150 | 0.2374% | 0.2780% | **117.1** | 122.0 | -4.9 |
| TransScr_Translate_Clicked | 317 | 129 | 0.1954% | 0.2391% | **122.4** | 130.7 | -8.3 |
| TransScr_Clear_Clicked | 136 | 54 | 0.0839% | 0.1001% | **119.3** | 134.8 | **-15.5** |
| TransScr_AudioTarget_Clicked | 146 | 69 | 0.0900% | 0.1279% | **142.1** | 123.9 | **+18.2** |
| TransScr_Edit_Clicked | 96 | 51 | 0.0592% | 0.0945% | **159.7** | 172.3 | -12.6 |
| CameraTransScr_Show | 292 | 69 | 0.1800% | 0.1279% | **71.0** | 74.4 | -3.4 |
| CameraTransScr_Detect_Show | 163 | 40 | 0.1005% | 0.0741% | **73.8** | 80.0 | -6.2 |
| LanguageTransScr_Show | 163 | 42 | 0.1005% | 0.0778% | **77.5** | 70.7 | +6.8 |

**Tong ket Translation NEW vs OLD:**
- Phan lon thay doi nho (+-10 diem)
- **TransScr_AudioTarget_Clicked: 123.9 -> 142.1 (+18.2)** -- nghe phat am dich la tin hieu retention manh hon tu tuong
- **TransScr_Edit_Clicked: 172.3 -> 159.7** -- van manh, giam nhe
- Cac tinh nang dich nang cao (Camera, Language) van am

---

### 2.5 Tin tuc (News)

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| NewsScr_Show | 552 | 136 | 0.3403% | 0.2521% | **74.1** | 67.2 | +6.9 |
| NewsScr_Easy_Show | 880 | 209 | 0.5424% | 0.3874% | **71.4** | 61.8 | +9.6 |
| NewsScr_Item_Click | 333 | 81 | 0.2053% | 0.1501% | **73.1** | 63.4 | +9.7 |
| NewsScr_Return_Clicked | 164 | 40 | 0.1011% | 0.0741% | **73.3** | 63.2 | +10.1 |
| DetailNewsScr_Show | 395 | 110 | 0.2435% | 0.2039% | **83.7** | 76.1 | +7.6 |
| DetailNewsScr_Text_Clicked | 290 | 96 | 0.1788% | 0.1780% | **99.5** | 85.4 | **+14.1** |
| DetailNewsScr_PlayPause_Clicked | 178 | 61 | 0.1097% | 0.1131% | **103.1** | 91.2 | **+11.9** |
| HomeScr_News_Clicked | 529 | 119 | 0.3261% | 0.2206% | **67.6** | 60.4 | +7.2 |

**Tong ket News NEW vs OLD:**
- Tat ca Index tang 7-14 diem
- **DetailNewsScr_Text_Clicked: 85.4 -> 99.5** va **PlayPause: 91.2 -> 103.1** -- tuong tac sau voi noi dung tin bay gio gan trung tinh/tich cuc nhe
- Tuy nhien, **vao/browse News van am** (67-74)
- **KET LUAN:** Reinstaller "browse" News nhieu. Khi loai, gap tu "browse" van am nhung "doc/nghe" tin chuyen gan trung tinh.

---

### 2.6 Hoc tap (Study) & Tien trinh

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| StudyScr_Show | 2565 | 725 | 1.5811% | 1.3437% | **85.0** | 77.7 | +7.3 |
| StudyScr_ItemJLPT_Clicked | 371 | 102 | 0.2287% | 0.1890% | **82.7** | 76.9 | +5.8 |
| HomeScr_WeeklyPlan_Detail | 242 | 51 | 0.1492% | 0.0945% | **63.3** | 61.5 | +1.8 |
| HomeScr_WeeklyPlan_Start | 194 | 47 | 0.1196% | 0.0871% | **72.8** | 63.9 | +8.9 |
| HomeScr_Progress_Detail | 242 | 50 | 0.1492% | 0.0927% | **62.1** | 55.0 | +7.1 |
| ProgressScr_Goal_Show | 234 | 50 | 0.1442% | 0.0927% | **64.3** | 56.9 | +7.4 |
| ProgressScr_Ready_Clicked | 234 | 50 | 0.1442% | 0.0927% | **64.3** | 56.9 | +7.4 |
| ProgressScr_CfGoal_Show | 221 | 50 | 0.1362% | 0.0927% | **68.0** | 59.3 | +8.7 |
| ProgressScr_Goal_Continue | 221 | 50 | 0.1362% | 0.0927% | **68.0** | 59.3 | +8.7 |
| ProgressScr_CfGoal_Search | 191 | 40 | 0.1177% | 0.0741% | **62.9** | 54.9 | +8.0 |
| DetailProgressScr_Show | 222 | 58 | 0.1369% | 0.1075% | **78.5** | 67.9 | **+10.6** |
| WriteScr_Show | 403 | 78 | 0.2484% | 0.1446% | **58.2** | 50.8 | +7.4 |
| WriteScr_RandomWord_Clicked | 228 | 85 | 0.1405% | 0.1575% | **112.1** | 94.5 | **+17.6** |
| WriteScr_Return | 168 | 27 | 0.1036% | 0.0500% | **48.3** | 41.4 | +6.9 |
| HomeScr_Write_Clicked | 369 | 65 | 0.2274% | 0.1205% | **53.0** | 47.2 | +5.8 |
| PracticeScr_Chose_Checked | 194 | 0 | 0.1196% | 0.0000% | **0.0** | 23.0 | **-23.0** |

**Tong ket Study NEW vs OLD:**
- Index tang nhe (5-10 diem) nhung VAN LA NHOM AM NHAT
- **PracticeScr_Chose_Checked: 23.0 -> 0.0** -- KHONG CON BAT KY event nao tu nhom quay lai thuc! Reinstaller la 100% nguoi dung Practice cu
- **WriteScr_RandomWord_Clicked: 94.5 -> 112.1 (+17.6)** -- chuyen sang tich cuc! Nguoi dung quay lai thuc co dung Random Word
- **KET LUAN:** Study/Progress van am, nhung mot so hanh vi cu the (Random Word) tich cuc. Practice hoan toan la reinstaller behavior.

---

### 2.7 Monetization

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| PaywallScr_Show | 1356 | 334 | 0.8359% | 0.6191% | **74.1** | 65.0 | +9.1 |
| PaywallScr_Image_Swipe | 1291 | 337 | 0.7958% | 0.6247% | **78.5** | 68.7 | +9.8 |
| PaywallScr_Close_Clicked | 811 | 212 | 0.5000% | 0.3929% | **78.6** | 68.7 | +9.9 |
| PaywallScr_RewardAds_Click | 160 | 35 | 0.0986% | 0.0649% | **65.8** | 57.4 | +8.4 |
| premium_scr_scroll | 1803 | 784 | 1.1114% | 1.4531% | **130.7** | 105.4 | **+25.3** |
| premium_package_click | 71 | 51 | 0.0438% | 0.0945% | **215.8** | 196.8 | **+19.0** |
| Upg_Scr_Show | 340 | 139 | 0.2096% | 0.2577% | **122.9** | 118.8 | +4.1 |
| HomeScr_Upgrade_Clicked | 146 | 47 | 0.0900% | 0.0871% | **96.8** | 90.9 | +5.9 |
| ad_impression | 10538 | 3091 | 0.6496% | 5.7288% | **881.7**\* | 79.8 | -- |
| ad_click | 150 | 30 | 0.0925% | 0.0556% | **60.1** | 52.5 | +7.6 |
| show_iaa | 316 | 88 | 0.1948% | 0.1631% | **83.8** | 79.4 | +4.4 |
| click_iaa | 246 | 51 | 0.1517% | 0.0945% | **62.3** | 54.4 | +7.9 |
| purchased | 3 | 3 | 0.0018% | 0.0056% | **300.6** | 262.4 | **+38.2** |
| upgrade_navbar_click | 21 | 21 | 0.0129% | 0.0389% | **300.6** | N/A | NEW |

\*Ghi chu: ad_impression proportion tinh lai voi denominator moi, gia tri cu dung denominator khac.

**Tong ket Monetization NEW vs OLD:**
- **premium_scr_scroll: 105.4 -> 130.7 (+25.3)** -- nguoi dung quay lai thuc cuon xem premium NHIEU HON dang ke
- **premium_package_click: 196.8 -> 215.8 (+19.0)** -- click goi premium MANH HON
- **purchased: 262.4 -> 300.6 (+38.2)** -- ty le mua hang tang MANH. Nguoi dung quay lai thuc la nhom mua hang gia tri nhat
- **Paywall van am** nhung bot am hon (65->74)
- **KET LUAN:** Reinstaller "lam nhieu" ad impression nhung it mua premium. Khi loai, nhom quay lai thuc hien la nhom **cao gia tri hon** voi conversion rate cao hon 3x.

---

### 2.8 Notification

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| notification_shown | 763 | 444 | 0.4703% | 0.8229% | **175.0** | 156.3 | **+18.7** |
| notification_receive | 501 | 150 | 0.3088% | 0.2780% | **90.0** | 90.4 | -0.4 |
| Noti_permission | 333 | 151 | 0.2053% | 0.2798% | **136.3** | 128.9 | +7.4 |
| HomeScr_NotiDialog_Show | 478 | 224 | 0.2947% | 0.4152% | **140.9** | 131.2 | +9.7 |
| HomeScr_NotiDialog_Save | 255 | 110 | 0.1572% | 0.2039% | **129.7** | 123.7 | +6.0 |
| HomeScr_NotiDialog_Dismiss | 467 | 215 | 0.2879% | 0.3985% | **138.4** | 127.4 | +11.0 |
| HomeScr_NotiDialog_VocabReview_On | 188 | 81 | 0.1159% | 0.1501% | **129.5** | 115.7 | **+13.8** |
| HomeScr_NotiDialog_AppNoti_On | 187 | 76 | 0.1153% | 0.1409% | **122.2** | 112.6 | +9.6 |
| HomeScr_NotiDialog_Study_On | 174 | 74 | 0.1073% | 0.1372% | **127.9** | 116.4 | +11.5 |
| HomeScr_NotiDialog_Sale_On | 171 | 71 | 0.1054% | 0.1316% | **124.9** | 111.6 | **+13.3** |
| HomeScr_NotiDialog_Job_On | 167 | 72 | 0.1030% | 0.1335% | **129.6** | 116.6 | **+13.0** |

**Tong ket Notification NEW vs OLD:**
- **notification_shown: 156.3 -> 175.0 (+18.7)** -- TANG MANH. Nguoi dung quay lai thuc nhan thong bao nhieu hon rat dang ke
- Tat ca cac NotiDialog options deu tang 6-14 diem
- **KET LUAN:** Notification la tin hieu retention MANH HON khi nhin du lieu sach. Reinstaller it tuong tac voi notification.

---

### 2.9 Lock Screen

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| LockScr_Show | 168 | 164 | 0.1036% | 0.3040% | **293.5** | 257.2 | **+36.3** |
| LockScr_Audio_Clicked | 78 | 78 | 0.0481% | 0.1446% | **300.6** | 262.3 | **+38.3** |
| LockScr_Previous_Clicked | 59 | 59 | 0.0364% | 0.1094% | **300.6** | 262.3 | **+38.3** |
| HomeScr_LockScreen_Clicked | 267 | 78 | 0.1646% | 0.1446% | **87.8** | 78.2 | +9.6 |

**Tong ket Lock Screen NEW vs OLD:**
- **LockScr_Show: 257.2 -> 293.5 (+36.3)** -- TANG RAT MANH
- **LockScr_Audio va Previous: 262.3 -> 300.6 (+38.3)** -- tang manh nhat trong nhom
- **KET LUAN:** Lock Screen la tin hieu retention MANH NHAT khi dung du lieu sach. Reinstaller KHONG dung Lock Screen -> khi loai, Index tang dang ke.

---

### 2.10 Home Screen & System

| Su kien | S1 | S2 | Prop S1 | Prop S2 | NEW Index | OLD Index | Thay doi |
|---------|-----|-----|---------|---------|-----------|-----------|----------|
| HomeScr_Show | 8311 | 2606 | 5.1231% | 4.8301% | **94.3** | 97.6 | -3.3 |
| HomeScr_Search_Clicked | 757 | 289 | 0.4667% | 0.5356% | **114.8** | 118.0 | -3.2 |
| HomeScr_SwipeEnd | 3091 | 961 | 1.9053% | 1.7811% | **93.5** | 86.6 | +6.9 |
| HomeScr_TodayQuiz_Answer | 149 | 96 | 0.0919% | 0.1780% | **193.7** | 193.0 | +0.7 |
| HomeScr_Banner_Show | 13 | 23 | 0.0080% | 0.0426% | **532.4** | 577.8 | -45.4 |
| HomeScr_ExamTab_Clicked | 21 | 13 | 0.0129% | 0.0241% | **186.2** | 376.2 | **-190.0** |
| HomeScr_LearnTab_Clicked | 18 | 16 | 0.0111% | 0.0296% | **267.2** | 459.1 | **-191.9** |
| page_view | 146 | 146 | 0.0900% | 0.2706% | **300.6** | 433.8 | **-133.2** |
| app_exception | 51 | 25 | 0.0314% | 0.0463% | **147.4** | 668.6 | **-521.2** |
| app_remove | 406 | 28 | 0.2503% | 0.0519% | **20.7** | 21.7 | -1.0 |
| QuickSearchScr_Show | 106 | 67 | 0.0653% | 0.1242% | **190.1** | 179.2 | +10.9 |
| QuickSearchScr_Query_Submit | 45 | 37 | 0.0277% | 0.0686% | **247.3** | 281.7 | **-34.4** |
| daily_active | 1431 | 296 | 0.8822% | 0.5486% | **62.2** | 66.3 | -4.1 |
| aud_enter_resurrected_30d | 1376 | 241 | 0.8483% | 0.4467% | **52.7** | 46.3 | +6.4 |

**Tong ket Home & System NEW vs OLD:**
- **app_exception: 668.6 -> 147.4 (-521.2)** -- THAY DOI LON NHAT TOAN BO BAO CAO. Reinstaller gap loi nhieu. Khi loai, app_exception van > 100 (nguoi dung quay lai van gap loi nhieu hon) nhung khong con cuc doan.
- **page_view: 433.8 -> 300.6 (-133.2)** -- giam manh nhung van rat cao. Reinstaller tao nhieu page_view.
- **HomeScr_ExamTab: 376.2 -> 186.2** va **LearnTab: 459.1 -> 267.2** -- giam manh, reinstaller dung cac Tab nay nhieu
- **HomeScr_TodayQuiz: 193.0 -> 193.7** -- KHONG DOI. Today Quiz la tin hieu retention on dinh, khong bi anh huong boi reinstaller.

---

## 3. Top 15 events voi Index CAO nhat (NEW data)

*Loai bo outlier co sample < 10 events o ca 2 segment*

| # | Su kien | S1 | S2 | NEW Index | OLD Index | Y nghia |
|---|---------|-----|-----|-----------|-----------|---------|
| 1 | **NotebookDetailScr_Search_Submit** | 1 | 1 | **300.6** | 262.3 | Sample cuc nho, khong tin cay |
| 2 | **LockScr_Audio_Clicked** | 78 | 78 | **300.6** | 262.3 | Lock Screen audio = retention S-tier |
| 3 | **LockScr_Previous_Clicked** | 59 | 59 | **300.6** | 262.3 | Lock Screen navigation = S-tier |
| 4 | **purchased** | 3 | 3 | **300.6** | 262.4 | Mua hang = retention cao nhat (sample nho) |
| 5 | **upgrade_navbar_click** | 21 | 21 | **300.6** | N/A | Click upgrade tu navbar |
| 6 | **page_view** | 146 | 146 | **300.6** | 433.8 | Nhieu page view hon |
| 7 | **LockScr_Show** | 168 | 164 | **293.5** | 257.2 | Dung Lock Screen = retention S-tier |
| 8 | **AddToNotebookScr_Item_Clicked** | 126 | 117 | **279.2** | 270.4 | Them tu vao notebook = S-tier |
| 9 | **AddEntryScr_Done_Clicked** | 57 | 51 | **269.1** | 249.9 | Hoan thanh them tu = S-tier |
| 10 | **HomeScr_LearnTab_Clicked** | 18 | 16 | **267.2** | 459.1 | Sample nho |
| 11 | **QuickSearchScr_Query_Submit** | 45 | 37 | **247.3** | 281.7 | Tim kiem nhanh = A-tier |
| 12 | **DictScr_Word_Audio via DetailSearch** | 89 | 68 | **229.7** | 200.4 | DetailSearch Previous = A-tier |
| 13 | **DictScr_Kanji_Item_Clicked** | 119 | 86 | **217.4** | 189.6 | Click Kanji chi tiet = A-tier |
| 14 | **NotebookDetailScr_Add_Clicked** | 85 | 61 | **215.7** | 193.9 | Them tu trong notebook = A-tier |
| 15 | **premium_package_click** | 71 | 51 | **215.8** | 196.8 | Click goi premium = A-tier |

**Nhan dinh:** Khi loai reinstaller, **Lock Screen** vuon len vi tri so 1 (tu ~260 len ~300). **Notebook "tao noi dung"** van S-tier. **Premium conversion** tang manh.

---

## 4. Top 15 events voi Index THAP nhat (NEW data)

| # | Su kien | S1 | S2 | NEW Index | OLD Index | Y nghia |
|---|---------|-----|-----|-----------|-----------|---------|
| 1 | **PracticeScr_Chose_Checked** | 194 | 0 | **0.0** | 23.0 | 100% la reinstaller - toan bo bien mat |
| 2 | **app_remove** | 406 | 28 | **20.7** | 21.7 | Go app - dung nhien |
| 3 | **WriteScr_Return** | 168 | 27 | **48.3** | 41.4 | Thoat man hinh viet |
| 4 | **aud_enter_resurrected_30d** | 1376 | 241 | **52.7** | 46.3 | Segment flag |
| 5 | **HomeScr_Write_Clicked** | 369 | 65 | **53.0** | 47.2 | Mo tinh nang viet |
| 6 | **WriteScr_Show** | 403 | 78 | **58.2** | 50.8 | Man hinh viet |
| 7 | **ad_click** | 150 | 30 | **60.1** | 52.5 | Click quang cao |
| 8 | **daily_active** | 1431 | 296 | **62.2** | 66.3 | Flag hoat dong |
| 9 | **click_iaa** | 246 | 51 | **62.3** | 54.4 | Click quang cao noi bo |
| 10 | **HomeScr_Progress_Detail** | 242 | 50 | **62.1** | 55.0 | Xem tien trinh |
| 11 | **ProgressScr_CfGoal_Search** | 191 | 40 | **62.9** | 54.9 | Tim kiem muc tieu |
| 12 | **HomeScr_WeeklyPlan_Detail** | 242 | 51 | **63.3** | 61.5 | Xem ke hoach tuan |
| 13 | **ProgressScr_Goal_Show** | 234 | 50 | **64.3** | 56.9 | Man hinh muc tieu |
| 14 | **PaywallScr_RewardAds_Click** | 160 | 35 | **65.8** | 57.4 | Click quang cao de nhan thuong |
| 15 | **HomeScr_News_Clicked** | 529 | 119 | **67.6** | 60.4 | Mo tin tuc tu Home |

**Nhan dinh:** Cac nhom tinh nang am nhat van la: **Write (48-58)**, **Progress/Goal (62-68)**, **Ad click (60-62)**, **News (67)**. Tuy nhien, muc do am GIAM khi loai reinstaller (tang 5-10 diem).

---

## 5. Cac chi so thay doi NHIEU NHAT khi loai reinstaller

### 5.1 Events giam Index nhieu nhat (>50 diem)

| # | Su kien | OLD Index | NEW Index | Thay doi | Giai thich |
|---|---------|-----------|-----------|----------|-----------|
| 1 | **app_exception** | 668.6 | 147.4 | **-521.2** | Reinstaller gay loi APP cuc nhieu. S2 cu: 232, S2 moi: 25. Tuc reinstaller chiem 207/232 = **89% app_exception**. Reinstaller la nguon loi chinh. |
| 2 | **HomeScr_LearnTab_Clicked** | 459.1 | 267.2 | **-191.9** | Reinstaller click Learn Tab nhieu |
| 3 | **HomeScr_ExamTab_Clicked** | 376.2 | 186.2 | **-190.0** | Reinstaller click Exam Tab nhieu |
| 4 | **NotebookDetailScr_Back_Clicked** | 268.1 | 107.0 | **-161.1** | Reinstaller: 163/184 = 88.6% events. Reinstaller DUYET notebook nhung khong TAO noi dung |
| 5 | **page_view** | 433.8 | 300.6 | **-133.2** | Reinstaller tao nhieu page_view (243 -> 146, mat 97 events = 40%) |
| 6 | **NoteScr_ChoseItem_Clicked** | 242.2 | 155.8 | **-86.4** | Reinstaller chon item trong NoteScr nhieu |
| 7 | **NotebookDetailScr_Show** | 186.6 | 111.2 | **-75.4** | Reinstaller xem NotebookDetail nhieu |
| 8 | **NoteScr_Show** | 147.9 | 84.0 | **-63.9** | CHUYEN AM: reinstaller mo NoteScr nhieu, khong phai nguoi quay lai thuc |
| 9 | **FlashCardScr_Card_Swiped** | 148.1 | 97.9 | **-50.2** | CHUYEN TRUNG TINH: reinstaller vuot flashcard nhieu |

### 5.2 Events tang Index nhieu nhat (>20 diem)

| # | Su kien | OLD Index | NEW Index | Thay doi | Giai thich |
|---|---------|-----------|-----------|----------|-----------|
| 1 | **purchased** | 262.4 | 300.6 | **+38.2** | Reinstaller KHONG mua hang. Nguoi quay lai thuc co conversion cao hon |
| 2 | **LockScr_Audio_Clicked** | 262.3 | 300.6 | **+38.3** | Reinstaller KHONG dung Lock Screen |
| 3 | **LockScr_Previous_Clicked** | 262.3 | 300.6 | **+38.3** | Reinstaller KHONG dung Lock Screen |
| 4 | **LockScr_Show** | 257.2 | 293.5 | **+36.3** | Lock Screen la tinh nang cua nguoi dung committed |
| 5 | **DetailSearchScr_Previous_Clicked** | 200.4 | 229.7 | **+29.3** | Tim kiem truoc do la hanh vi committed |
| 6 | **DictScr_Kanji_Item_Clicked** | 189.6 | 217.4 | **+27.8** | Click Kanji chi tiet la hanh vi hoc sau |
| 7 | **DictScr_Gram_Result** | 172.2 | 199.0 | **+26.8** | Xem ket qua ngu phap la hanh vi hoc sau |
| 8 | **premium_scr_scroll** | 105.4 | 130.7 | **+25.3** | Nguoi quay lai thuc cuon xem premium nhieu hon |
| 9 | **NotebookDetailScr_Add_Clicked** | 193.9 | 215.7 | **+21.8** | Them tu vao notebook = hanh vi committed |
| 10 | **AddEntryScr_Done_Clicked** | 249.9 | 269.1 | **+19.2** | Hoan thanh them tu = committed |
| 11 | **DictScr_Word_Audio_Clicked** | 132.8 | 151.9 | **+19.1** | Nghe audio = committed |
| 12 | **premium_package_click** | 196.8 | 215.8 | **+19.0** | Click mua premium = committed |
| 13 | **notification_shown** | 156.3 | 175.0 | **+18.7** | Notification = keo nguoi committed quay lai |

### 5.3 Nhan dien hanh vi reinstaller

Tu du lieu thay doi, ta co the dung lai chan dung reinstaller:

**Reinstaller la nguoi:**
1. **Gay loi app nhieu** (89% app_exception) -- co the loi lien quan den migration du lieu
2. **Duyet Notebook/NoteScr nhieu** nhung khong them noi dung moi -- co the dang kiem tra xem du lieu cu con khong
3. **Vuot Flashcard nhieu** -- tuong tu, kiem tra flashcard cu
4. **Click Learn Tab va Exam Tab nhieu** -- kham pha lai app
5. **Xem Paywall/ads nhieu** nhung KHONG mua premium
6. **KHONG dung Lock Screen** -- tinh nang nay can thiet lap, reinstaller chua thiet lap lai
7. **KHONG nhan notification** -- chua cap lai quyen

**=> Reinstaller co hanh vi "kiem tra lai app" khong phai "hoc tap thuc su"**

---

## 6. Cap nhat Retention Signal Ranking voi du lieu sach

### 6.1 Bang xep hang moi: Retention Signal Tiers

| Tier | Tinh nang | Su kien dai dien | NEW Index | OLD Index | Thay doi | Ghi chu |
|------|----------|------------------|-----------|-----------|----------|---------|
| **S+** | Lock Screen | LockScr_Show/Audio/Previous | **293-301** | 257-262 | +36-38 | TANG HANG. Tin hieu retention manh nhat |
| **S** | Notebook TAO | AddToNotebookScr_Item_Clicked | **279.2** | 270.4 | +8.8 | Van cuc manh |
| **S** | Notebook TAO | AddEntryScr_Done_Clicked | **269.1** | 249.9 | +19.2 | Hoan thanh them tu |
| **S** | Notebook TAO | NotebookDetailScr_Add_Clicked | **215.7** | 193.9 | +21.8 | Them tu trong notebook |
| **A** | Quick Search | QuickSearchScr_Query_Submit | **247.3** | 281.7 | -34.4 | Giam nhung van rat manh |
| **A** | Dict Deep | DetailSearchScr_Previous_Clicked | **229.7** | 200.4 | +29.3 | Tim kiem truoc do |
| **A** | Dict Deep | DictScr_Kanji_Item_Clicked | **217.4** | 189.6 | +27.8 | Kanji chi tiet |
| **A** | Premium conversion | premium_package_click | **215.8** | 196.8 | +19.0 | Click goi premium |
| **A** | Dict Deep | DictScr_Gram_Result | **199.0** | 172.2 | +26.8 | Xem ngu phap |
| **A** | Home Quiz | HomeScr_TodayQuiz_Answer | **193.7** | 193.0 | +0.7 | On dinh nhat |
| **A** | Quick Search | QuickSearchScr_Show | **190.1** | 179.2 | +10.9 | Mo quick search |
| **B+** | Notification | notification_shown | **175.0** | 156.3 | +18.7 | TANG HANG tu B len B+ |
| **B+** | Dict Core | DictScr_Word_AddToNotebook | **171.4** | 158.8 | +12.6 | Luu tu = sticky |
| **B+** | Dict Core | DictScr_ItemSug_Clicked | **170.6** | 153.3 | +17.3 | Click goi y tu |
| **B** | Translate Deep | TransScr_Edit_Clicked | **159.7** | 172.3 | -12.6 | Giam nhe |
| **B** | Dict Core | DictScr_Query_Submit | **156.6** | 147.7 | +8.9 | Tra tu |
| **B** | Notebook DUYET | NoteScr_ChoseItem_Clicked | **155.8** | 242.2 | -86.4 | HA HANG tu S xuong B. Reinstaller bop meo |
| **B** | Dict Core | DictScr_Word_Audio_Clicked | **151.9** | 132.8 | +19.1 | Nghe audio |
| **B** | Dict Core | DictScr_Word_Result_Success | **156.4** | 147.8 | +8.6 | Ket qua tra tu |
| **B** | Translate | TransScr_AudioTarget_Clicked | **142.1** | 123.9 | +18.2 | Nghe phat am dich |
| **B** | Notification | NotiDialog cac options | **122-140** | 112-131 | +10 | Thiet lap thong bao |
| **B** | Flashcard | FlashCardScr_Card_Flip | **134.4** | 147.5 | -13.1 | Giam, van tich cuc |
| **B** | Test Active | TestScr_StartNewTest/Submit/Result | **104-111** | 91-98 | +13 | TANG HANG tu C len B |
| **C** | Flashcard | FlashCardScr_Card_Swiped | **97.9** | 148.1 | -50.2 | HA HANG tu B xuong C |
| **C** | Test Browse | ListTestScr_Show | **91.1** | 82.0 | +9.1 | Kham pha test |
| **C** | Notebook DUYET | NoteScr_Show | **84.0** | 147.9 | -63.9 | HA HANG tu B xuong C |
| **C** | Notebook DUYET | NotebookDetailScr_Back | **107.0** | 268.1 | -161.1 | HA HANG tu S xuong C |
| **D** | Study/Progress | Tat ca | **58-85** | 50-78 | +7 | Van la nhom am nhat |
| **D** | Write | WriteScr_Show/Return | **48-58** | 41-51 | +7 | Tinh nang viet am |
| **D** | News Browse | NewsScr_Show/Clicked | **67-74** | 60-67 | +7 | Tin tuc browse am |
| **D** | Ad Click | ad_click, click_iaa | **60-62** | 52-54 | +7 | Click quang cao am |
| **F** | Practice | PracticeScr_Chose_Checked | **0.0** | 23.0 | -23 | 100% reinstaller |

### 6.2 Thay doi xep hang quan trong nhat

| Thay doi | Cu | Moi | Ly do |
|----------|-----|-----|-------|
| **Lock Screen: S -> S+** | S-Tier (257-262) | S+-Tier (293-301) | Reinstaller KHONG dung, nhu vay khi loai -> Index tang. Day la tin hieu "committed user" thuc su |
| **Notebook DUYET: S -> B/C** | S-Tier (242-268) | B/C-Tier (84-156) | Reinstaller duyet notebook nhieu (kiem tra du lieu cu). Du lieu cu bop meo qua muc |
| **Notebook TAO: S -> S** | S-Tier (250-270) | S-Tier (215-279) | Van manh. TAO noi dung la hanh vi thuc, khong bi anh huong |
| **Flashcard Swiped: B -> C** | B-Tier (148) | C-Tier (98) | Reinstaller vuot the nhieu. Chi Flip con tich cuc |
| **Test Active: C -> B** | C-Tier (91-98) | B-Tier (104-111) | Nguoi quay lai thuc LAM test, reinstaller chi BROWSE |
| **Notification: B -> B+** | B-Tier (112-156) | B+-Tier (122-175) | Tang dang ke, tin hieu on dinh |

---

## 7. Funnel Analysis voi du lieu sach

### 7.1 Dictionary Funnel

| Buoc | Su kien | S1 | S2 | Conv Rate S1 | Conv Rate S2 | NEW Index |
|------|---------|-----|-----|-------------|-------------|-----------|
| 1 | DictScr_Show | 1226 | 459 | 100% | 100% | 112.6 |
| 2 | DictScr_Query_Submit | 2794 | 1455 | 227.9%* | 317.0%* | 156.6 |
| 3 | DictScr_Word_Result_Success | 3340 | 1737 | 272.4%* | 378.4%* | 156.4 |
| 4 | DictScr_Word_Audio_Clicked | 2140 | 1081 | 64.1%** | 62.3%** | 151.9 |
| 5 | DictScr_Word_AddToNotebook | 286 | 163 | 8.6%*** | 9.4%*** | 171.4 |

\*Nhieu hon 100% vi nguoi dung tra nhieu tu moi session.
\*\*Tinh % so voi Result_Success.
\*\*\*Tinh % so voi Result_Success.

**So sanh OLD vs NEW:**
| Metric | OLD S1 | OLD S2 | NEW S1 | NEW S2 |
|--------|--------|--------|--------|--------|
| Audio/Result rate | N/A | N/A | 64.1% | 62.3% |
| AddToNotebook/Result rate | 8.0% | 8.6% | 8.6% | 9.4% |
| Result_Success/Query | 121.1% | 121.2% | 119.5% | 119.4% |

**Nhan dinh:** Ty le luu tu vao Notebook tang nhe cho ca hai nhom voi du lieu sach (S1: 8.0%->8.6%, S2: 8.6%->9.4%). Reinstaller lam giam ty le nay vi ho tra tu nhung khong luu.

### 7.2 Monetization Funnel

| Buoc | Su kien | S1 | S2 | Conv S1 | Conv S2 | NEW Index |
|------|---------|-----|-----|---------|---------|-----------|
| 1 | PaywallScr_Show | 1356 | 334 | 100% | 100% | 74.1 |
| 2 | premium_scr_scroll | 1803 | 784 | 133.0%* | 234.7%* | 130.7 |
| 3 | premium_package_click | 71 | 51 | 5.2% | 15.3% | 215.8 |
| 4 | purchased | 3 | 3 | 0.22% | 0.90% | 300.6 |

\*premium_scr_scroll > PaywallScr_Show vi co the truy cap tu nhieu noi.

**So sanh OLD vs NEW Monetization Funnel:**
| Metric | OLD S1 | OLD S2 | NEW S1 | NEW S2 | Thay doi |
|--------|--------|--------|--------|--------|---------|
| Package click rate | 5.6% | 16.9% | 5.2% | **15.3%** | S2 giam 1.6pp |
| Purchase rate | 0.22% | 0.89% | 0.22% | **0.90%** | S2 tang 0.01pp |
| S2/S1 package click | 3.0x | -- | **2.9x** | -- | Gan nhu khong doi |
| S2/S1 purchase | 4.0x | -- | **4.1x** | -- | TANG NHE |

**Nhan dinh:**
1. **Conversion rate mua hang cua nhom quay lai thuc van gap 4.1x** nhom 1 lan -- reinstaller KHONG anh huong conversion cuoi cung
2. **Premium package click giam nhe** (16.9% -> 15.3%) -- mot so reinstaller co click xem premium nhung khong mua
3. **KET LUAN:** Funnel monetization cua nhom quay lai thuc MANH HON du lieu cu o buoc cuoi (purchased), YEU HON o buoc browse (premium_scr_scroll). Nguoi quay lai thuc la nguoi mua hang thuc su.

### 7.3 Onboarding Funnel

| Buoc | Su kien | S1 | S2 | Conv S1 | Conv S2 | NEW Index |
|------|---------|-----|-----|---------|---------|-----------|
| 1 | first_open | 1863 | 279 | 100% | 100% | -- |
| 2 | OnboardingScr_Show | -- | -- | -- | -- | -- |
| 3 | LanguageScr_Show | 1973 | 344 | 105.9%* | 123.3%* | -- |
| 4 | LanguageScr_Continue | 1622 | 318 | 82.2%** | 92.4%** | -- |
| 5 | LevelScr_Show | 1527 | 287 | 77.4%*** | 83.4%*** | -- |
| 6 | LevelScr_Continue | 1444 | 276 | 94.6%**** | 96.2%**** | -- |
| 7 | HomeScr_Show | 8311 | 2606 | -- | -- | 94.3 |

\*> 100% vi co the hien lai. \*\*% so voi LanguageScr_Show. \*\*\*% so voi first_open. \*\*\*\*% so voi LevelScr_Show.

**So sanh OLD vs NEW Onboarding:**
| Metric | OLD S1 | OLD S2 | NEW S1 | NEW S2 | Thay doi |
|--------|--------|--------|--------|--------|---------|
| Language Continue rate | 82.5% | 93.0% | 82.2% | **92.4%** | S2 giam 0.6pp |
| Level Continue rate | 93.1%* | 84.3%* | 94.6% | **96.2%** | S2 TANG 11.9pp! |
| Gap Language Continue | +10.5pp | -- | **+10.2pp** | -- | On dinh |
| Gap Level Continue | -8.8pp | -- | **+1.6pp** | -- | CHUYEN DUONG! |

\*Du lieu cu tinh theo LevelScr_Show, gia tri khac vi denominator khac.

**Nhan dinh quan trong:**
1. **LanguageScr_Continue gap van on dinh (~10pp)** -- nguoi quay lai hoan thanh chon ngon ngu tot hon, khong bi anh huong boi reinstaller
2. **LevelScr_Continue: THAY DOI LON** -- du lieu cu: S2 THAP hon S1 (-8.8pp). Du lieu sach: S2 CAO hon S1 (+1.6pp). Reinstaller bo qua buoc chon level (da chon roi), lam sai lech. Nguoi quay lai thuc hoan thanh tat ca buoc onboarding tot hon.
3. **Retention rate thuc te: 279/(1863+279) = 13.0%** vs cu 14.5%

---

## 8. Ket luan: Ket luan cu duoc XAC NHAN vs BI BAC BO

### 8.1 KET LUAN DUOC XAC NHAN (voi du lieu sach)

| # | Ket luan tu bao cao cu | Xac nhan? | Muc do | Chi tiet |
|---|----------------------|-----------|--------|----------|
| 1 | **Notebook la tin hieu retention so 1** | XAC NHAN MOT PHAN | Can nuance | TAO notebook la S-tier (Index 215-279). Nhung DUYET notebook giam xuong B/C. |
| 2 | **Lock Screen la co che retention "ngam"** | **XAC NHAN MANH HON** | S+ tier | Index tang tu 257-262 len 293-301. Reinstaller khong dung Lock Screen. Day thuc su la tin hieu committed user. |
| 3 | **Paywall xuat hien qua som** | **XAC NHAN** | -- | Index van am (65 -> 74). Premium conversion van gap 4x. Ket luan khong thay doi. |
| 4 | **Study/Write/Progress khong tao retention** | **XAC NHAN** | -- | Van la nhom am nhat (Index 48-85). Giam nhe muc am khi loai reinstaller. |
| 5 | **AI tich hop > AI doc lap** | KHONG THE KIEM CHUNG | -- | DictScr_Word_AI_Clicked khong co trong du lieu moi. Can theo doi. |
| 6 | **News khong tao retention** | **XAC NHAN voi nuance** | -- | Browse News van am (67-74). Nhung doc/nghe tin chuyen gan trung tinh (99-103). |
| 7 | **Onboarding completion du doan retention** | **XAC NHAN MANH HON** | -- | Gap Language Continue on dinh +10pp. Gap Level Continue chuyen tu -8.8pp sang +1.6pp khi loai reinstaller. |
| 8 | **Notification la kenh re-engagement** | **XAC NHAN MANH HON** | B+ tier | notification_shown tang tu 156 len 175. Tin hieu manh hon. |

### 8.2 KET LUAN BI BAC BO hoac CAN DIEU CHINH

| # | Ket luan cu | Bi bac bo/dieu chinh | Chi tiet |
|---|------------|---------------------|----------|
| 1 | **"Notebook TOAN BO la S-tier"** | **DIEU CHINH LON** | Chi TAO notebook la S-tier. DUYET notebook (Show, Back, ChoseItem) giam 60-161 diem Index. Reinstaller bop meo nghiem trong. |
| 2 | **"Flashcard Swiped la tin hieu retention B-tier" (Index 148)** | **BAC BO** | Index giam tu 148 xuong 98 (trung tinh). Reinstaller vuot flashcard nhieu. Chi Flip con tich cuc (134). |
| 3 | **"Test la nhom am toan bo"** | **DIEU CHINH** | Test browse van am, nhung Test ACTIVE (StartNewTest, Submit, Result) bay gio TICH CUC (104-111). Nguoi quay lai thuc LAM test, khong chi browse. |
| 4 | **"Retention rate la 14.5%"** | **DIEU CHINH** | Retention rate thuc te la **13.0%** -- thap hon 1.5pp. 87% nguoi dung moi bo app. |
| 5 | **"NotebookDetailScr events la tin hieu cuc manh (262-268)"** | **BAC BO MOT PHAN** | NotebookDetailScr_Back giam tu 268 xuong 107. NotebookDetailScr_Search_Submit giam sample tu 378/378 xuong 1/1 (khong tin cay). Chi NotebookDetailScr_Add_Clicked con manh (216). |
| 6 | **"app_exception Index 668 cho thay nguoi quay lai gap loi nhieu"** | **DIEU CHINH LON** | Index giam tu 669 xuong 147. Reinstaller chiem 89% app_exception. Nguoi quay lai thuc chi gap loi nhieu hon 47%, khong phai 569%. |

### 8.3 Tong ket tac dong cua viec loai reinstaller

**1. Muc do anh huong len tung nhom:**

| Nhom tinh nang | Muc do anh huong | Huong thay doi |
|---------------|-----------------|----------------|
| Notebook (DUYET) | **RAT LON** | Index giam 60-161 diem |
| Flashcard Swiped | **LON** | Index giam 50 diem, mat tin hieu retention |
| app_exception | **RAT LON** | Index giam 521 diem |
| Lock Screen | **TRUNG BINH-LON** | Index TANG 36-38 diem |
| Notification | **TRUNG BINH** | Index tang 10-19 diem |
| Tu dien | **TRUNG BINH** | Index tang 8-29 diem |
| Test Active | **TRUNG BINH** | Index tang 13 diem, chuyen tich cuc |
| Monetization | **TRUNG BINH** | Index tang 19-38 diem (purchased) |
| Study/Progress | **NHO** | Index tang 5-10 diem |
| News | **NHO** | Index tang 7-14 diem |
| Onboarding | **NHO** | Thay doi khong dang ke |

**2. Thay doi chien luoc dua tren du lieu sach:**

| Uu tien | Hanh dong | Ly do dua tren du lieu sach |
|---------|----------|---------------------------|
| **P0** | Uu tien Lock Screen trong onboarding | S+ tier (Index 293-301), reinstaller khong dung = chi committed user |
| **P0** | Uu tien TAO notebook (Add to Notebook button noi bat hon) | S-tier (Index 215-279) cho hanh vi TAO |
| **P0** | Today Quiz va Quick Search | On dinh (193-247), khong bi reinstaller anh huong |
| **P1** | Toi uu Notification ca nhan hoa | Tang tu B len B+ (Index 175). Reinstaller it nhan notification |
| **P1** | Di chuyen paywall (khong thay doi) | Van am (Index 74), conversion van gap 4x |
| **P2** | Xem xet lai Test UX | Test Active chuyen tich cuc. Co the dau tu them |
| **P2 giam** | KHONG uu tien "duyet notebook" metrics | Du lieu cu bop meo. Theo doi TAO, khong phai DUYET |
| **P3 giam** | KHONG dung Flashcard Swiped lam retention metric | Giam tu 148 xuong 98. Dung Flip thay the |

---

> **Bao cao boi:** Analytics Reporter
> **Ngay phan tich:** 06/04/2026
> **Du lieu nguon:** Firebase Path Exploration, 2026-03-09 (Cleaned - loai bo reinstaller)
> **So sanh voi:** Bao cao cu ngay 06/04/2026 (chua loai reinstaller)
> **Do tin cay:** Trung binh-Cao. Seg1: n=1,863 users, Seg2: n=279 users. Seg2 sample nho hon bao cao cu (279 vs 321), can luu y statistical power giam.
> **Caveats:** (1) NotebookDetailScr_Search_Submit giam tu 378/378 xuong 1/1 - khong con y nghia thong ke; (2) PracticeScr_Chose_Checked = 0 o S2 moi - 100% la reinstaller; (3) purchased sample qua nho (3/3) - can theo doi them.
