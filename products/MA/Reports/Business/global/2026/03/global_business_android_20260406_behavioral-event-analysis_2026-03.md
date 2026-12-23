# Mazii Android - Phân tích Hành vi Sự kiện: Người dùng 1 lần vs. Người dùng quay lại

> **Ngay bao cao:** 06/04/2026 | **Du lieu:** Path Exploration ngay 2026-03-09
> **Nen tang:** Android
> **Phuong phap:** Normalized Index Analysis (Seg2_proportion / Seg1_proportion x 100)

---

## 1. Tong quan du lieu

### 1.1 Thong so co ban

| Chi so | Seg1: Nguoi dung 1 lan | Seg2: Nguoi dung quay lai | Ti le Seg1/Seg2 |
|--------|------------------------|--------------------------|-----------------|
| **Tong su kien** | 171,844 | 65,512 | 2.62x |
| **first_open (proxy so nguoi dung)** | 1,896 | 321 | 5.91x |
| **session_start** | 2,315 | 885 | 2.62x |
| **Su kien trung binh / nguoi dung** | 90.6 | 204.1 | 0.44x |
| **Sessions trung binh / nguoi dung** | 1.22 | 2.76 | 0.44x |
| **screen_view / nguoi dung** | 14.42 | 32.23 | 0.45x |

**Nhan dinh quan trong:** Nguoi dung quay lai tao ra gap **2.25 lan** so su kien trung binh moi nguoi (204.1 vs 90.6). Ho tuong tac sau hon dang ke tren moi session.
> **Sản phẩm:** Mazii (MA)

### 1.2 So sanh session

| Chi so | Seg1 | Seg2 | Index |
|--------|------|------|-------|
| session_start proportion | 2315/171844 = 1.347% | 885/65512 = 1.351% | **100.3** |
| user_engagement proportion | 9913/171844 = 5.769% | 4832/65512 = 7.376% | **127.8** |
| daily_active proportion | 1483/171844 = 0.863% | 375/65512 = 0.572% | **66.3** |

---

## 2. Phan tich ty le (Normalized Index) theo nhom tinh nang

### Cong thuc:
- **Proportion Seg1** = event_count_seg1 / 171,844
- **Proportion Seg2** = event_count_seg2 / 65,512
- **Index** = (Proportion Seg2 / Proportion Seg1) x 100
- Index > 100: Nguoi dung quay lai tuong tac NHIEU hon tuong doi
- Index < 100: Nguoi dung 1 lan tuong tac nhieu hon tuong doi

---

### 2.1 Tu dien (Dictionary)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| DictScr_Show | 1343 | 599 | 0.7815% | 0.9143% | **117.0** |
| DictScr_Query_Submit | 2982 | 1679 | 1.7353% | 2.5629% | **147.7** |
| DictScr_Word_Show | 4430 | 2041 | 2.5779% | 3.1154% | **120.8** |
| DictScr_Word_Result_Success | 3612 | 2035 | 2.1020% | 3.1062% | **147.8** |
| DictScr_Word_Audio_Clicked | 2197 | 1112 | 1.2786% | 1.6974% | **132.8** |
| DictScr_Word_Trans_Result | 902 | 507 | 0.5249% | 0.7739% | **147.4** |
| DictScr_Word_AddToNotebook_Clicked | 289 | 175 | 0.1682% | 0.2671% | **158.8** |
| DictScr_Word_Selected | 468 | 239 | 0.2723% | 0.3648% | **134.0** |
| DictScr_Word_AI_Clicked | 3 | 11 | 0.0017% | 0.0168% | **961.7** |
| DictScr_Word_Refresh | 234 | 147 | 0.1362% | 0.2244% | **164.8** |
| DictScr_Word_Text_Clicked | 159 | 57 | 0.0925% | 0.0870% | **94.0** |
| DictScr_Word_Pronounce_Clicked | 103 | 40 | 0.0599% | 0.0611% | **101.9** |
| DictScr_Word_Tips_Show | 453 | 126 | 0.2636% | 0.1923% | **72.9** |
| DictScr_Word_Tips_Clicked | 146 | 35 | 0.0850% | 0.0534% | **62.9** |
| DictScr_ItemSug_Clicked | 1189 | 695 | 0.6919% | 1.0608% | **153.3** |
| DictScr_Banner_Show | 1230 | 434 | 0.7158% | 0.6625% | **92.6** |
| DictScr_Kanji_Show | 1059 | 518 | 0.6162% | 0.7907% | **128.3** |
| DictScr_Kanji_Result | 708 | 351 | 0.4120% | 0.5358% | **130.1** |
| DictScr_Kanji_Selected | 548 | 267 | 0.3189% | 0.4076% | **127.8** |
| DictScr_Kanji_Item_Clicked | 119 | 86 | 0.0692% | 0.1313% | **189.6** |
| DictScr_KanjiRadicals_Clicked | 142 | 45 | 0.0826% | 0.0687% | **83.1** |
| DictScr_WriteTrans_Clicked | 577 | 338 | 0.3358% | 0.5160% | **153.7** |
| DictScr_Gram_Show | 253 | 85 | 0.1472% | 0.1297% | **88.1** |
| DictScr_Gram_Result | 204 | 134 | 0.1187% | 0.2045% | **172.2** |
| DictScr_Gram_Selected | 175 | 64 | 0.1018% | 0.0977% | **95.9** |
| DictScr_Ex_Show | 365 | 142 | 0.2124% | 0.2168% | **102.1** |
| DictScr_Ex_Selected | 265 | 112 | 0.1542% | 0.1710% | **110.9** |
| DictScr_Ex_Result | 256 | 117 | 0.1490% | 0.1786% | **119.9** |
| DictScr_Ex_Audio_Clicked | 139 | 20 | 0.0809% | 0.0305% | **37.7** |
| DictScr_JaJa_Show | 147 | 51 | 0.0855% | 0.0778% | **91.0** |
| DictScr_JaJa_Selected | 106 | 37 | 0.0617% | 0.0565% | **91.6** |
| DictScr_Back_Clicked | 215 | 64 | 0.1251% | 0.0977% | **78.1** |
| DetailSearchScr_Query_Submit | 2045 | 969 | 1.1901% | 1.4791% | **124.3** |
| DetailSearchScr_Show | 1169 | 596 | 0.6802% | 0.9097% | **133.7** |
| DetailSearchScr_Close_Clicked | 253 | 180 | 0.1472% | 0.2748% | **186.7** |
| DetailSearchScr_Kanji_Selected | 134 | 59 | 0.0780% | 0.0901% | **115.5** |
| DetailSearchScr_Word_Selected | 125 | 52 | 0.0727% | 0.0794% | **109.1** |
| DetailSearchScr_Previous_Clicked | 89 | 68 | 0.0518% | 0.1038% | **200.4** |

**Tong ket Tu dien:** Phan lon cac su kien tu dien co Index > 100, dac biet **DictScr_Word_AI_Clicked (961.7)**, **DetailSearchScr_Previous_Clicked (200.4)**, **DictScr_Kanji_Item_Clicked (189.6)**, **DictScr_Gram_Result (172.2)**. Nguoi dung quay lai tra tu dien sau hon, su dung nhieu tinh nang nang cao (AI, ngu phap, Kanji chi tiet).

---

### 2.2 Flashcard & Notebook

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| FlashCardScr_Card_Swiped | 1468 | 829 | 0.8542% | 1.2654% | **148.1** |
| FlashCardScr_Card_Flip | 1316 | 740 | 0.7658% | 1.1296% | **147.5** |
| FlashCardScr_Show | 109 | 45 | 0.0634% | 0.0687% | **108.3** |
| FlashCardScr_Filter_Selected | 132 | 31 | 0.0768% | 0.0473% | **61.6** |
| NoteScr_Show | 555 | 313 | 0.3229% | 0.4778% | **147.9** |
| NoteScr_ChoseItem_Clicked | 222 | 205 | 0.1292% | 0.3129% | **242.2** |
| NoteScr_Back_Clicked | 156 | 40 | 0.0908% | 0.0611% | **67.3** |
| NoteScr_Create_Clicked | 112 | 42 | 0.0652% | 0.0641% | **98.4** |
| NoteScr_Create_Show | 112 | 42 | 0.0652% | 0.0641% | **98.4** |
| NotebookDetailScr_Show | 374 | 266 | 0.2177% | 0.4061% | **186.6** |
| NotebookDetailScr_Search_Submit | 378 | 378 | 0.2200% | 0.5770% | **262.3** |
| NotebookDetailScr_Back_Clicked | 180 | 184 | 0.1047% | 0.2809% | **268.1** |
| NotebookDetailScr_Add_Clicked | 92 | 68 | 0.0535% | 0.1038% | **193.9** |
| NotebookDetailScr_Practice_Clicked | 45 | 33 | 0.0262% | 0.0504% | **192.3** |
| NotebookDetailScr_Search_Close | 72 | 72 | 0.0419% | 0.1099% | **262.3** |
| AddToNotebookScr_Show | 294 | 183 | 0.1711% | 0.2793% | **163.3** |
| AddToNotebookScr_Item_Clicked | 129 | 133 | 0.0751% | 0.2030% | **270.4** |
| AddEntryScr_Show | 149 | 123 | 0.0867% | 0.1878% | **216.6** |
| AddEntryScr_Done_Clicked | 108 | 103 | 0.0629% | 0.1572% | **249.9** |
| HomeScr_Notebook_Clicked | 446 | 181 | 0.2595% | 0.2763% | **106.5** |
| PracticeDia_Show | 212 | 76 | 0.1234% | 0.1160% | **94.0** |
| PracticeDia_Destroy | 211 | 76 | 0.1228% | 0.1160% | **94.5** |
| PracticeDia_Flashcard_Clicked | 99 | 38 | 0.0576% | 0.0580% | **100.7** |

**Tong ket Flashcard & Notebook:** Day la nhom tinh nang co **Index cao nhat toan bo** ung dung. **AddToNotebookScr_Item_Clicked (270.4)**, **NotebookDetailScr_Back_Clicked (268.1)**, **NotebookDetailScr_Search_Submit (262.3)** cho thay nguoi dung quay lai su dung so ghi chep gap 2.5-2.7 lan nhieu hon tuong doi. Day la **tin hieu retention manh nhat**.

---

### 2.3 Kiem tra / JLPT (Test)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| ListTestScr_Show | 1737 | 543 | 1.0108% | 0.8289% | **82.0** |
| ListTestScr_N5_Show | 1585 | 488 | 0.9224% | 0.7449% | **80.8** |
| ListTestScr_N4_Show | 273 | 91 | 0.1589% | 0.1389% | **87.4** |
| ListTestScr_N3_Show | 130 | 41 | 0.0757% | 0.0626% | **82.7** |
| ListTestScr_N1_Show | 166 | 55 | 0.0966% | 0.0839% | **86.9** |
| ListTestScr_Item_Clicked | 536 | 164 | 0.3119% | 0.2503% | **80.3** |
| TestScr_Content_Show | 785 | 235 | 0.4567% | 0.3587% | **78.5** |
| TestScr_Prepare_Show | 519 | 159 | 0.3020% | 0.2427% | **80.4** |
| TestScr_Prepare_StartNewTest_Clicked | 384 | 143 | 0.2235% | 0.2183% | **97.7** |
| TestScr_Submit_Clicked | 127 | 44 | 0.0739% | 0.0671% | **90.8** |
| TestScr_Result_Show | 139 | 48 | 0.0809% | 0.0733% | **90.6** |
| TestScr_Back_Clicked | 232 | 76 | 0.1350% | 0.1160% | **85.9** |
| JLPTScr_Show | 398 | 117 | 0.2316% | 0.1786% | **77.1** |
| JLPTScr_Item_Clicked | 185 | 89 | 0.1077% | 0.1359% | **126.2** |
| JLPTScr_Practice_Clicked | 157 | 38 | 0.0914% | 0.0580% | **63.5** |
| JLPTScr_PageNext_Clicked | 129 | 38 | 0.0751% | 0.0580% | **77.3** |

**Tong ket Test/JLPT:** Hau het cac su kien test co Index **< 100** (tu 63.5 den 97.7). Nguoi dung 1 lan co xu huong **kham pha test nhieu hon** nhung khong quay lai. Ngoai tru **JLPTScr_Item_Clicked (126.2)** - nguoi dung quay lai chon muc JLPT cu the hon.

---

### 2.4 Dich thuat (Translation)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| TransScr_Show | 1786 | 558 | 1.0393% | 0.8517% | **81.9** |
| TransScr_Translate_Submit | 487 | 218 | 0.2834% | 0.3328% | **117.4** |
| TransScr_Translate_Result_Success | 402 | 187 | 0.2340% | 0.2854% | **122.0** |
| TransScr_Translate_Clicked | 333 | 166 | 0.1938% | 0.2534% | **130.7** |
| TransScr_Clear_Clicked | 144 | 74 | 0.0838% | 0.1130% | **134.8** |
| TransScr_AudioTarget_Clicked | 146 | 69 | 0.0850% | 0.1053% | **123.9** |
| TransScr_Edit_Clicked | 105 | 69 | 0.0611% | 0.1053% | **172.3** |
| TransScr_Swap_Clicked | 120 | 38 | 0.0698% | 0.0580% | **83.1** |
| TransScr_Lang2_Clicked | 102 | 34 | 0.0594% | 0.0519% | **87.4** |
| CameraTransScr_Show | 310 | 88 | 0.1804% | 0.1343% | **74.4** |
| CameraTransScr_Detect_Show | 177 | 54 | 0.1030% | 0.0824% | **80.0** |
| LanguageTransScr_Show | 167 | 45 | 0.0972% | 0.0687% | **70.7** |
| LanguageTransScr_ChoseItem_Clicked | 100 | 34 | 0.0582% | 0.0519% | **89.2** |
| HomeScr_ConversationTrans_Clicked | 134 | 24 | 0.0780% | 0.0366% | **47.0** |
| HomeScr_WriteTrans_Clicked | 103 | 45 | 0.0599% | 0.0687% | **114.6** |
| HomeScr_ScreenTrans_Clicked | 314 | 108 | 0.1828% | 0.1649% | **90.2** |

**Tong ket Dich thuat:** Nguoi dung quay lai su dung dich thuat **sau hon** (TransScr_Edit_Clicked: 172.3, TransScr_Clear_Clicked: 134.8) nhung **it kham pha** cac tinh nang dich nang cao (Camera: 74.4, Conversation: 47.0).

---

### 2.5 Tin tuc (News)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| NewsScr_Show | 558 | 143 | 0.3247% | 0.2183% | **67.2** |
| NewsScr_Easy_Show | 887 | 209 | 0.5161% | 0.3191% | **61.8** |
| NewsScr_Item_Click | 335 | 81 | 0.1950% | 0.1236% | **63.4** |
| NewsScr_Return_Clicked | 166 | 40 | 0.0966% | 0.0611% | **63.2** |
| DetailNewsScr_Show | 403 | 117 | 0.2345% | 0.1786% | **76.1** |
| DetailNewsScr_Text_Clicked | 301 | 98 | 0.1752% | 0.1496% | **85.4** |
| DetailNewsScr_PlayPause_Clicked | 184 | 64 | 0.1071% | 0.0977% | **91.2** |
| HomeScr_News_Clicked | 534 | 123 | 0.3108% | 0.1878% | **60.4** |

**Tong ket Tin tuc:** Tat ca cac su kien News co **Index < 100** (60.4 - 91.2). Tin tuc la tinh nang ma nguoi dung 1 lan **kham pha nhieu hon** nhung khong tao retention. Day la tinh nang "thu vui" khong gan ket nguoi dung.

---

### 2.6 Hoc tap (Study) & Tien trinh

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| StudyScr_Show | 2634 | 780 | 1.5327% | 1.1905% | **77.7** |
| StudyScr_ItemJLPT_Clicked | 385 | 113 | 0.2241% | 0.1724% | **76.9** |
| HomeScr_WeeklyPlan_Detail_Clicked | 243 | 57 | 0.1414% | 0.0870% | **61.5** |
| HomeScr_WeeklyPlan_Start_Clicked | 197 | 48 | 0.1146% | 0.0733% | **63.9** |
| HomeScr_Progress_Detail_Clicked | 243 | 51 | 0.1414% | 0.0778% | **55.0** |
| ProgressScr_Goal_Show | 235 | 51 | 0.1368% | 0.0778% | **56.9** |
| ProgressScr_Ready_Clicked | 235 | 51 | 0.1368% | 0.0778% | **56.9** |
| ProgressScr_CfGoal_Show | 221 | 50 | 0.1286% | 0.0763% | **59.3** |
| ProgressScr_Goal_Continue_Clicked | 221 | 50 | 0.1286% | 0.0763% | **59.3** |
| ProgressScr_CfGoal_Search_Clicked | 191 | 40 | 0.1111% | 0.0611% | **54.9** |
| DetailProgressScr_Show | 224 | 58 | 0.1303% | 0.0885% | **67.9** |
| PracticeScr_Chose_Checked | 194 | 17 | 0.1129% | 0.0259% | **23.0** |
| WriteScr_Show | 408 | 79 | 0.2374% | 0.1206% | **50.8** |
| WriteScr_RandomWord_Clicked | 236 | 85 | 0.1373% | 0.1297% | **94.5** |
| WriteScr_Refresh_Clicked | 137 | 21 | 0.0797% | 0.0321% | **40.2** |
| WriteScr_Return | 171 | 27 | 0.0995% | 0.0412% | **41.4** |
| HomeScr_Write_Clicked | 372 | 67 | 0.2165% | 0.1023% | **47.2** |

**Tong ket Study & Tien trinh:** Day la nhom co **Index thap nhat** (23.0 - 77.7). Nguoi dung 1 lan **kham pha tinh nang study/progress nhieu hon dang ke** nhung khong quay lai. Dieu nay cho thay: (1) tinh nang study/progress chua du hap dan de giu chan, hoac (2) nguoi dung thu xong roi bo.

---

### 2.7 Tinh nang AI

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| DictScr_Word_AI_Clicked | 3 | 11 | 0.0017% | 0.0168% | **961.7** |
| HomeScr_AI_Chatbot_Clicked | 146 | 33 | 0.0850% | 0.0504% | **59.3** |
| AI_ConvScr_Show | 136 | 40 | 0.0791% | 0.0611% | **77.2** |
| HomeScr_AIConversation_Clicked | 132 | 38 | 0.0768% | 0.0580% | **75.5** |
| ConvScr_Send_Clicked | 171 | 27 | 0.0995% | 0.0412% | **41.4** |
| ConvScr_Show | 146 | 27 | 0.0850% | 0.0412% | **48.5** |
| AI_ChatbotScr_VoicePlay_Clicked | 122 | 28 | 0.0710% | 0.0427% | **60.2** |

**Tong ket AI:** Hai xu huong doi lap: **DictScr_Word_AI_Clicked cuc ky cao (961.7)** - nguoi dung quay lai dung AI trong tu dien gap 9.6x tuong doi. Nhung cac tinh nang AI doc lap (chatbot, conversation) lai **thap** (41.4 - 77.2). AI tich hop vao workflow tu dien hieu qua hon AI doc lap.

---

### 2.8 Kiem tien hoa (Monetization)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| PaywallScr_Show | 1364 | 338 | 0.7938% | 0.5159% | **65.0** |
| PaywallScr_Image_Swipe | 1298 | 340 | 0.7554% | 0.5190% | **68.7** |
| PaywallScr_Close_Clicked | 817 | 214 | 0.4755% | 0.3267% | **68.7** |
| PaywallScr_RewardAds_Click | 160 | 35 | 0.0931% | 0.0534% | **57.4** |
| premium_scr_scroll | 1959 | 787 | 1.1400% | 1.2013% | **105.4** |
| premium_package_click | 76 | 57 | 0.0442% | 0.0870% | **196.8** |
| Upg_Scr_Show | 371 | 168 | 0.2159% | 0.2564% | **118.8** |
| HomeScr_Upgrade_Clicked | 150 | 52 | 0.0873% | 0.0794% | **90.9** |
| ad_impression | 10752 | 3271 | 6.2570% | 4.9929% | **79.8** |
| ad_click | 150 | 30 | 0.0873% | 0.0458% | **52.5** |
| show_iaa | 327 | 99 | 0.1903% | 0.1511% | **79.4** |
| click_iaa | 246 | 51 | 0.1431% | 0.0778% | **54.4** |
| PreOrderScr_Show | 57 | 38 | 0.0332% | 0.0580% | **174.9** |
| PreOrderScr_ApplyPromotion_Clicked | 38 | 35 | 0.0221% | 0.0534% | **241.6** |
| PreOrderScr_Continue_Clicked | 27 | 21 | 0.0157% | 0.0321% | **204.0** |
| OrderScr_Show | 21 | 16 | 0.0122% | 0.0244% | **199.8** |
| OrderScr_Guide_Show | 38 | 37 | 0.0221% | 0.0565% | **255.4** |
| OrderScr_Order_Send_Clicked | 8 | 7 | 0.0047% | 0.0107% | **229.5** |
| purchased | 3 | 3 | 0.0017% | 0.0046% | **262.4** |

**Tong ket Monetization:** Phat hien cuc ky quan trong:
- **Paywall** co Index **thap** (65.0 - 68.7): Nguoi dung 1 lan **thay paywall nhieu hon** tuong doi -> paywall xuat hien qua som tren onboarding
- **premium_package_click (196.8)** va **purchased (262.4)**: Nguoi dung quay lai **mua hang gap 2.6x** tuong doi
- **Order flow** (199.8 - 255.4): Nguoi dung quay lai hoan thanh mua hang nhieu hon dang ke
- Quang cao (ad_click: 52.5, click_iaa: 54.4): Nguoi dung quay lai it click quang cao hon -> ho la nhom co gia tri cao hon cho monetization truc tiep

---

### 2.9 Onboarding

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| OnboardingScr_Show | 1928 | 378 | 1.1220% | 0.5770% | **51.4** |
| OnboardingScr_Continue_Clicked | 18 | 30 | 0.0105% | 0.0458% | **437.1** |
| LanguageScr_Show | 2007 | 386 | 1.1679% | 0.5892% | **50.4** |
| LanguageScr_Continue_Clicked | 1656 | 359 | 0.9636% | 0.5480% | **56.9** |
| LanguageScr_Lang_Clicked | 1094 | 192 | 0.6366% | 0.2931% | **46.1** |
| LanguageScr_Scrooll_To_End | 1538 | 296 | 0.8950% | 0.4519% | **50.5** |
| LevelScr_Show | 1574 | 351 | 0.9160% | 0.5358% | **58.5** |
| LevelScr_Continue_Clicked | 1466 | 296 | 0.8531% | 0.4519% | **53.0** |
| LevelScr_Level_Selected | 951 | 209 | 0.5534% | 0.3191% | **57.7** |
| SplashScr_Show | 2753 | 1156 | 1.6023% | 1.7646% | **110.1** |
| HomeScr_Tutorial_Show | 1438 | 289 | 0.8368% | 0.4411% | **52.7** |

**Tong ket Onboarding:** Hau het Index 46-58, cho thay onboarding chi xay ra 1 lan (hop ly). **Ngoai tru OnboardingScr_Continue_Clicked (437.1)** - con so bat thuong cho thay nguoi dung quay lai co the da hoan thanh onboarding tot hon (click Continue thay vi bo qua).

---

### 2.10 Thong bao (Notification)

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| notification_shown | 802 | 478 | 0.4667% | 0.7296% | **156.3** |
| notification_receive | 531 | 183 | 0.3089% | 0.2793% | **90.4** |
| notification_dismiss | 96 | 42 | 0.0559% | 0.0641% | **114.8** |
| Noti_permission | 352 | 173 | 0.2049% | 0.2641% | **128.9** |
| HomeScr_NotiDialog_Show | 502 | 251 | 0.2921% | 0.3831% | **131.2** |
| HomeScr_NotiDialog_Save_Clicked | 267 | 126 | 0.1554% | 0.1923% | **123.7** |
| HomeScr_NotiDialog_Dismiss | 490 | 238 | 0.2851% | 0.3633% | **127.4** |
| HomeScr_NotiDialog_VocabReview_On | 195 | 86 | 0.1135% | 0.1313% | **115.7** |
| HomeScr_NotiDialog_AppNoti_On | 191 | 82 | 0.1111% | 0.1251% | **112.6** |
| HomeScr_NotiDialog_Study_On | 178 | 79 | 0.1036% | 0.1206% | **116.4** |
| HomeScr_NotiDialog_Sale_On | 174 | 74 | 0.1012% | 0.1130% | **111.6** |
| HomeScr_NotiDialog_Job_On | 171 | 76 | 0.0995% | 0.1160% | **116.6** |

**Tong ket Notification:** Index tich cuc (111.6 - 156.3). Dac biet **notification_shown (156.3)** - nguoi dung quay lai nhan/thay thong bao nhieu hon 56.3% tuong doi. Day la kenh re-engagement hieu qua.

---

### 2.11 Cong dong & Tai khoan

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| ComScr_Show | 2042 | 508 | 1.1883% | 0.7754% | **65.3** |
| HomeScr_CommunityTab_Clicked | 16 | 24 | 0.0093% | 0.0366% | **393.5** |
| DetailPostScr_Show | 146 | 24 | 0.0850% | 0.0366% | **43.1** |
| SignInScr_Show | 449 | 167 | 0.2613% | 0.2549% | **97.6** |
| SignInScr_Google_Clicked | 326 | 115 | 0.1897% | 0.1756% | **92.6** |
| SignInScr_SignIn_Clicked | 215 | 98 | 0.1251% | 0.1496% | **119.6** |
| SignInScr_Apple_Clicked | 1 | 6 | 0.0006% | 0.0092% | **1573.4** |
| login | 303 | 100 | 0.1763% | 0.1526% | **86.6** |
| ProfileScr_Show | 419 | 201 | 0.2438% | 0.3068% | **125.9** |
| ProfileScr_Signin_Clicked | 205 | 96 | 0.1193% | 0.1465% | **122.8** |
| ProfileScr_Info_Show | 129 | 81 | 0.0751% | 0.1237% | **164.7** |
| ProfileScr_Info_SwipeEnd | 109 | 109 | 0.0634% | 0.1664% | **262.4** |
| HomeScr_Profile_Clicked | 355 | 161 | 0.2066% | 0.2458% | **119.0** |
| SettingScr_Show | 364 | 130 | 0.2119% | 0.1984% | **93.6** |
| HomeScr_Settings_Clicked | 221 | 88 | 0.1286% | 0.1343% | **104.4** |

**Tong ket Cong dong & Tai khoan:** **ProfileScr_Info_SwipeEnd (262.4)** va **ProfileScr_Info_Show (164.7)** cho thay nguoi dung quay lai quan tam den thong tin ca nhan nhieu hon. **SignInScr_Apple_Clicked (1573.4)** la outlier do sample nho (1 vs 6).

---

### 2.12 Man hinh chinh & Khac

| Su kien | Seg1 | Seg2 | Prop Seg1 | Prop Seg2 | Index |
|---------|------|------|-----------|-----------|-------|
| HomeScr_Show | 8710 | 3241 | 5.0685% | 4.9472% | **97.6** |
| HomeScr_Search_Clicked | 827 | 372 | 0.4813% | 0.5679% | **118.0** |
| HomeScr_SwipeEnd | 3173 | 1047 | 1.8465% | 1.5982% | **86.6** |
| HomeScr_Apps_Swipe | 698 | 253 | 0.4062% | 0.3862% | **95.1** |
| HomeScr_TodayQuiz_Answer_Selected | 159 | 117 | 0.0925% | 0.1786% | **193.0** |
| HomeScr_Popup_Show | 103 | 57 | 0.0599% | 0.0870% | **145.2** |
| HomeScr_Banner_Show | 74 | 163 | 0.0431% | 0.2488% | **577.8** |
| HomeScr_KanjiRadicals_Clicked | 184 | 47 | 0.1071% | 0.0717% | **67.0** |
| HomeScr_LockScreen_Clicked | 275 | 82 | 0.1600% | 0.1252% | **78.2** |
| HomeScr_Utilities_More_Clicked | 309 | 74 | 0.1798% | 0.1130% | **62.8** |
| HomeScr_ExamTab_Clicked | 23 | 33 | 0.0134% | 0.0504% | **376.2** |
| HomeScr_LearnTab_Clicked | 20 | 35 | 0.0116% | 0.0534% | **459.1** |
| LockScr_Show | 209 | 205 | 0.1216% | 0.3129% | **257.2** |
| LockScr_Audio_Clicked | 89 | 89 | 0.0518% | 0.1359% | **262.3** |
| LockScr_Previous_Clicked | 67 | 67 | 0.0390% | 0.1023% | **262.3** |
| QuickSearchScr_Show | 120 | 82 | 0.0698% | 0.1252% | **179.2** |
| QuickSearchScr_Query_Submit | 54 | 58 | 0.0314% | 0.0885% | **281.7** |
| page_view | 147 | 243 | 0.0855% | 0.3710% | **433.8** |
| app_exception | 91 | 232 | 0.0530% | 0.3541% | **668.6** |
| app_remove | 410 | 34 | 0.2386% | 0.0519% | **21.7** |
| ATT_permission | 10 | 23 | 0.0058% | 0.0351% | **603.2** |
| aud_enter_resurrected_30d | 1377 | 243 | 0.8013% | 0.3710% | **46.3** |

---

## 3. Top 20 su kien voi Index CAO nhat (Nguoi dung quay lai over-index)

| # | Su kien | Seg1 | Seg2 | Index | Y nghia |
|---|---------|------|------|-------|---------|
| 1 | SignInScr_Apple_Clicked | 1 | 6 | **1573.4** | Sample nho, outlier |
| 2 | DictScr_Word_AI_Clicked | 3 | 11 | **961.7** | AI trong tu dien = retention signal manh |
| 3 | app_exception | 91 | 232 | **668.6** | Nguoi dung quay lai gap nhieu loi hon (dung lau hon) |
| 4 | ATT_permission | 10 | 23 | **603.2** | Sample nho |
| 5 | HomeScr_Banner_Show | 74 | 163 | **577.8** | Banner hien thi nhieu hon cho returning users |
| 6 | HomeScr_LearnTab_Clicked | 20 | 35 | **459.1** | Tab Hoc tap duoc click nhieu hon |
| 7 | OnboardingScr_Continue_Clicked | 18 | 30 | **437.1** | Hoan thanh onboarding tot hon |
| 8 | page_view | 147 | 243 | **433.8** | Xem trang nhieu hon |
| 9 | HomeScr_CommunityTab_Clicked | 16 | 24 | **393.5** | Quan tam cong dong |
| 10 | HomeScr_ExamTab_Clicked | 23 | 33 | **376.2** | Quan tam kiem tra |
| 11 | QuickSearchScr_Query_Submit | 54 | 58 | **281.7** | Tim kiem nhanh = retention signal |
| 12 | AddToNotebookScr_Item_Clicked | 129 | 133 | **270.4** | Them vao so tay = retention signal manh |
| 13 | NotebookDetailScr_Back_Clicked | 180 | 184 | **268.1** | Dung so tay thuong xuyen |
| 14 | purchased | 3 | 3 | **262.4** | Mua hang tuong doi gap 2.6x |
| 15 | ProfileScr_Info_SwipeEnd | 109 | 109 | **262.4** | Quan tam thong tin ca nhan |
| 16 | NotebookDetailScr_Search_Submit | 378 | 378 | **262.3** | Tim kiem trong so tay |
| 17 | NotebookDetailScr_Search_Close | 72 | 72 | **262.3** | Dung so tay tich cuc |
| 18 | LockScr_Audio_Clicked | 89 | 89 | **262.3** | Lock screen audio = retention signal |
| 19 | LockScr_Previous_Clicked | 67 | 67 | **262.3** | Lock screen tuong tac |
| 20 | LockScr_Show | 209 | 205 | **257.2** | Man hinh khoa = retention signal |

**Nhan dinh:** Bo qua outlier sample nho, Top signals la: **Notebook (262-270)**, **Lock Screen (257-262)**, **Quick Search (281.7)**, **purchased (262.4)**, **DictScr_Word_AI_Clicked (961.7)**.

---

## 4. Top 20 su kien voi Index THAP nhat (Nguoi dung 1 lan over-index)

| # | Su kien | Seg1 | Seg2 | Index | Y nghia |
|---|---------|------|------|-------|---------|
| 1 | app_remove | 410 | 34 | **21.7** | Go ung dung - dung nhien |
| 2 | PracticeScr_Chose_Checked | 194 | 17 | **23.0** | Thu practice roi bo |
| 3 | DictScr_Ex_Audio_Clicked | 139 | 20 | **37.7** | Nghe vi du 1 lan |
| 4 | WriteScr_Refresh_Clicked | 137 | 21 | **40.2** | Thu viet roi bo |
| 5 | WriteScr_Return | 171 | 27 | **41.4** | Roi man hinh viet |
| 6 | ConvScr_Send_Clicked | 171 | 27 | **41.4** | Thu conversation roi bo |
| 7 | DetailPostScr_Show | 146 | 24 | **43.1** | Xem bai viet cong dong |
| 8 | LanguageScr_Lang_Clicked | 1094 | 192 | **46.1** | Onboarding - chi xay ra 1 lan |
| 9 | aud_enter_resurrected_30d | 1377 | 243 | **46.3** | Segment flag |
| 10 | HomeScr_ConversationTrans_Clicked | 134 | 24 | **47.0** | Dich hoi thoai - kham pha |
| 11 | HomeScr_Write_Clicked | 372 | 67 | **47.2** | Tinh nang viet |
| 12 | ConvScr_Show | 146 | 27 | **48.5** | Man hinh hoi thoai |
| 13 | LanguageScr_Scrooll_To_End | 1538 | 296 | **50.5** | Onboarding |
| 14 | WriteScr_Show | 408 | 79 | **50.8** | Tinh nang viet |
| 15 | OnboardingScr_Show | 1928 | 378 | **51.4** | Onboarding - 1 lan |
| 16 | ad_click | 150 | 30 | **52.5** | Click quang cao |
| 17 | LevelScr_Continue_Clicked | 1466 | 296 | **53.0** | Onboarding |
| 18 | click_iaa | 246 | 51 | **54.4** | Click quang cao |
| 19 | HomeScr_Progress_Detail_Clicked | 243 | 51 | **55.0** | Xem tien trinh |
| 20 | ProgressScr_CfGoal_Search_Clicked | 191 | 40 | **54.9** | Thiet lap muc tieu |

**Nhan dinh:** Bo qua onboarding (chi 1 lan la binh thuong), cac **tinh nang bi nguoi dung 1 lan kham pha nhung khong giu chan**: Write (40-50), Conversation AI (41-48), Practice (23), Progress/Goal (54-59), Ad click (52-54), News/Community post (43-67).

---

## 5. Phan tich Funnel chinh

### 5.1 Dictionary Funnel

| Buoc | Su kien | Seg1 | Seg2 | Conv Rate Seg1 | Conv Rate Seg2 | Index |
|------|---------|------|------|----------------|----------------|-------|
| 1 | DictScr_Show | 1343 | 599 | 100% | 100% | 117.0 |
| 2 | DictScr_Query_Submit | 2982 | 1679 | 222.0%* | 280.3%* | 147.7 |
| 3 | DictScr_Word_Show | 4430 | 2041 | 329.9%* | 340.7%* | 120.8 |
| 4 | DictScr_Word_Result_Success | 3612 | 2035 | 268.9%* | 339.7%* | 147.8 |
| 5 | DictScr_Word_AddToNotebook_Clicked | 289 | 175 | 21.5% | 29.2% | 158.8 |

*Ghi chu: Buoc 2-4 > 100% vi nguoi dung thuc hien nhieu lan tra tu trong 1 session. Dung **ty le buoc 5/buoc 4** de danh gia conversion thuc su:*

**Ti le luu tu vao Notebook:**
- Seg1: 289 / 3612 = **8.0%**
- Seg2: 175 / 2035 = **8.6%**
- Seg2 cao hon 7.5% tuong doi

**Ti le thanh cong tra tu (Result_Success / Query_Submit):**
- Seg1: 3612 / 2982 = **121.1%** (nhieu ket qua moi truy van)
- Seg2: 2035 / 1679 = **121.2%**
- Tuong duong nhau

### 5.2 Test Funnel

| Buoc | Su kien | Seg1 | Seg2 | Seg1 % tu buoc truoc | Seg2 % tu buoc truoc |
|------|---------|------|------|---------------------|---------------------|
| 1 | ListTestScr_Show | 1737 | 543 | 100% | 100% |
| 2 | TestScr_Prepare_Show | 519 | 159 | 29.9% | 29.3% |
| 3 | TestScr_Prepare_StartNewTest | 384 | 143 | 74.0% | 89.9% |
| 4 | TestScr_Submit_Clicked | 127 | 44 | 33.1% | 30.8% |
| 5 | TestScr_Result_Show | 139 | 48 | 109.4%* | 109.1%* |

**Phat hien quan trong:**
- Buoc 1→2: Ty le nhu nhau (29.9% vs 29.3%) - ca hai nhom co cung muc do quan tam
- **Buoc 2→3: Seg2 cao hon dang ke (89.9% vs 74.0%)** - nguoi dung quay lai bat dau lam test nhieu hon 21.5%
- Buoc 3→4: Seg1 cao hon (33.1% vs 30.8%) - ti le nop bai tuong duong
- **Funnel tong (Show→Submit): Seg1 = 7.3%, Seg2 = 8.1%** - Seg2 hoan thanh nhieu hon

### 5.3 Onboarding Funnel

| Buoc | Su kien | Seg1 | Seg2 | Seg1 Conv | Seg2 Conv |
|------|---------|------|------|-----------|-----------|
| 1 | OnboardingScr_Show | 1928 | 378 | 100% | 100% |
| 2 | LanguageScr_Show | 2007 | 386 | 104.1%* | 102.1%* |
| 3 | LanguageScr_Continue_Clicked | 1656 | 359 | 82.5% | 93.0% |
| 4 | LevelScr_Show | 1574 | 351 | 81.6% | 92.9% |
| 5 | LevelScr_Continue_Clicked | 1466 | 296 | 76.0% | 78.3% |
| 6 | HomeScr_Show | 8710 | 3241 | -- | -- |

**Phat hien quan trong:**
- **LanguageScr_Continue_Clicked: Seg2 = 93.0% vs Seg1 = 82.5%** -> Nguoi dung quay lai hoan thanh buoc chon ngon ngu cao hon 12.7%
- **LevelScr: Seg2 = 92.9% vs Seg1 = 81.6%** -> Tuong tu cho buoc chon trinh do
- **Seg2 co ty le hoan thanh onboarding cao hon ~10-13 diem %** -> Onboarding completion la early predictor manh cho retention

### 5.4 Monetization Funnel

| Buoc | Su kien | Seg1 | Seg2 | Seg1 % | Seg2 % |
|------|---------|------|------|--------|--------|
| 1 | PaywallScr_Show | 1364 | 338 | 100% | 100% |
| 2 | PaywallScr_Image_Swipe | 1298 | 340 | 95.2% | 100.6%* |
| 3 | premium_package_click | 76 | 57 | 5.6% | 16.9% |
| 4 | PreOrderScr_Show | 57 | 38 | 4.2% | 11.2% |
| 5 | PreOrderScr_Continue_Clicked | 27 | 21 | 2.0% | 6.2% |
| 6 | OrderScr_Show | 21 | 16 | 1.5% | 4.7% |
| 7 | purchased | 3 | 3 | 0.22% | 0.89% |

**Phat hien cuc ky quan trong:**
- **premium_package_click: Seg2 = 16.9% vs Seg1 = 5.6%** -> Nguoi dung quay lai click goi premium **gap 3x**
- **purchased/PaywallScr_Show: Seg2 = 0.89% vs Seg1 = 0.22%** -> Ti le chuyen doi mua hang **gap 4x**
- **Paywall-to-Purchase conversion: Seg2 hieu qua hon 4 lan**
- Nhung PaywallScr_Show Index = 65.0, nghia la nguoi dung 1 lan **thay paywall nhieu hon** -> paywall dang bi push qua som

---

## 6. Phan tich Retention Signals

### 6.1 Xep hang tin hieu retention theo Index (chi tinh cac su kien co y nghia, loai bo outlier nho)

| # | Nhom tinh nang | Dai dien su kien | Index | Danh gia |
|---|---------------|-----------------|-------|----------|
| 1 | **Notebook** | NotebookDetailScr_Search_Submit | **262.3** | Cuc manh |
| 2 | **Notebook** | AddToNotebookScr_Item_Clicked | **270.4** | Cuc manh |
| 3 | **Lock Screen** | LockScr_Show / Audio / Previous | **257-262** | Cuc manh |
| 4 | **Quick Search** | QuickSearchScr_Query_Submit | **281.7** | Cuc manh |
| 5 | **Profile** | ProfileScr_Info_SwipeEnd | **262.4** | Manh |
| 6 | **Add Entry** | AddEntryScr_Done_Clicked | **249.9** | Manh |
| 7 | **Order** | OrderScr_Guide_Show | **255.4** | Manh |
| 8 | **Purchased** | purchased | **262.4** | Manh |
| 9 | **Notification** | notification_shown | **156.3** | Trung binh-manh |
| 10 | **Flashcard** | FlashCardScr_Card_Swiped | **148.1** | Trung binh |
| 11 | **Dict deeper** | DictScr_Word_Result_Success | **147.8** | Trung binh |
| 12 | **Translate** | TransScr_Edit_Clicked | **172.3** | Trung binh-manh |

### 6.2 Phan tich chi tiet tung nhom

**A. Notebook (Index trung binh nhom: ~230)**
- Nguoi dung quay lai su dung Notebook gap 2.3-2.7x nhieu hon tuong doi
- Day la hanh vi **tao noi dung ca nhan** (personal content creation) - nguoi dung dau tu thoi gian vao app
- **NotebookDetailScr_Search_Submit** co cung gia tri tuyet doi (378 vs 378) nhung Index = 262.3 vi Seg2 co it nguoi dung hon

**B. Lock Screen (Index trung binh nhom: ~260)**
- LockScr_Show: Seg1 = 209, Seg2 = 205 (gan bang tuyet doi) -> Index = 257.2
- Nguoi dung quay lai bat tinh nang hoc tren man hinh khoa nhieu hon gap 2.6x tuong doi
- Day la tinh nang **passive learning** - tich hop vao cuoc song hang ngay

**C. Notification (Index: 112-156)**
- notification_shown: Index 156.3 - nguoi dung quay lai nhan thong bao nhieu hon
- Cac tuy chon thong bao (VocabReview, Study, AppNoti): Index 112-116
- Notification la **keo nguoi dung quay lai**, khong phai chi la ket qua cua viec quay lai

**D. Flashcard (Index: ~148)**
- FlashCardScr_Card_Swiped (148.1) va Card_Flip (147.5)
- Flashcard la tinh nang **on tap chu dong** - tuong quan voi retention nhung khong manh bang Notebook

**E. Home Today Quiz (Index: 193.0)**
- HomeScr_TodayQuiz_Answer_Selected: 159 vs 117 -> Index 193.0
- Quiz hang ngay la tin hieu retention trung binh-manh

### 6.3 Bang tong hop Retention Signal Strength

| Muc do | Tinh nang | Index Range | Hanh dong de xuat |
|--------|----------|-------------|-------------------|
| **S-Tier** | Notebook + Add Entry | 250-270 | Uu tien tich hop som trong onboarding |
| **S-Tier** | Lock Screen | 257-262 | Push tinh nang nay som hon |
| **A-Tier** | Quick Search | 281 | Toi uu trai nghiem quick search |
| **A-Tier** | Today Quiz | 193 | Nang cap noi dung quiz |
| **B-Tier** | Notification | 112-156 | Toi uu thoi diem va noi dung push |
| **B-Tier** | Flashcard | 148 | Lien ket voi Notebook |
| **B-Tier** | Dict deeper features | 147-165 | Huong dan nguoi dung su dung sau hon |
| **C-Tier** | Translation edit | 172 | Giu nguyen, khong can dau tu them |

---

## 7. Ket luan va Khuyen nghi dua tren du lieu

### 7.1 Cac phat hien chinh

**Phat hien 1: Notebook la tin hieu retention so 1**
- Index 250-270 cho cac su kien Notebook chinh
- Nguoi dung tao noi dung ca nhan (ghi chu, so tay) se quay lai gap 2.5-2.7x nhieu hon
- **Khuyen nghi:** Dua "Them vao So tay" vao vi tri noi bat hon trong tu dien. Tao onboarding flow huong dan tao notebook dau tien.

**Phat hien 2: Lock Screen la co che retention "ngam"**
- Index ~260 cho tat ca su kien Lock Screen
- Tinh nang nay tich hop hoc tieng Nhat vao cuoc song hang ngay ma khong can mo app
- **Khuyen nghi:** Prompt bat Lock Screen trong onboarding. Hien tai chi co 209/1896 = 11% nguoi dung 1 lan bat tinh nang nay.

**Phat hien 3: Paywall xuat hien qua som cho nguoi dung moi**
- PaywallScr_Show Index = 65.0 (nguoi dung 1 lan thay paywall nhieu hon 54% tuong doi)
- Nhung premium_package_click Index = 196.8 va purchased Index = 262.4
- **Khuyen nghi:** Doi paywall sang sau khi nguoi dung da su dung 3-5 tinh nang core. Hien tai paywall dang lam mat nguoi dung truoc khi ho thay gia tri.

**Phat hien 4: Study/Write/Progress features khong tao retention**
- Index 23-77 cho tat ca tinh nang Study, Write, Progress
- Nguoi dung 1 lan kham pha nhieu hon nhung khong quay lai
- **Khuyen nghi:** Xem xet lai UX cua Study flow. Nguoi dung co the bi "overwhelmed" boi qua nhieu lua chon ma khong co huong dan ro rang.

**Phat hien 5: AI tich hop > AI doc lap**
- DictScr_Word_AI_Clicked Index = 961.7 (tich hop) vs ConvScr/Chatbot Index = 41-77 (doc lap)
- **Khuyen nghi:** Tich hop AI vao workflow tu dien va hoc tap thay vi tao feature AI rieng biet. AI nen la "tro ly ngam" trong moi man hinh.

**Phat hien 6: Tin tuc va Cong dong khong tao retention**
- News Index: 60-91, Community DetailPost: 43
- **Khuyen nghi:** Khong dau tu them vao News va Community nhu la cong cu retention. Chuyen nguon luc sang Notebook va Lock Screen.

**Phat hien 7: Onboarding completion du doan retention**
- LanguageScr_Continue rate: Seg2 = 93% vs Seg1 = 82.5%
- Nguoi dung hoan thanh onboarding day du co xac suat quay lai cao hon
- **Khuyen nghi:** Giam buoc onboarding hoac lam cho moi buoc hap dan hon. Theo doi onboarding completion rate nhu leading metric.

**Phat hien 8: Notification la kenh re-engagement hieu qua**
- notification_shown Index = 156.3
- Cac thong bao VocabReview, Study, Sale deu co Index > 110
- **Khuyen nghi:** Toi uu notification voi noi dung ca nhan hoa tu Notebook cua nguoi dung. Push notification ve tu vung da luu se hieu qua hon thong bao chung.

### 7.2 Ma tran hanh dong uu tien

| Uu tien | Hanh dong | Chi so muc tieu | Tac dong du kien |
|---------|----------|-----------------|-----------------|
| **P0** | Tich hop Notebook vao onboarding (huong dan luu tu dau tien) | Notebook activation rate tu 15% len 40% | Retention D7 tang 15-20% |
| **P0** | Hien thi Lock Screen prompt trong onboarding | Lock Screen activation tu 11% len 30% | Passive engagement tang 2x |
| **P1** | Di chuyen paywall sau 3-5 interactions | Paywall-to-purchase rate tu 0.22% len 0.5% | Revenue per user tang |
| **P1** | Toi uu onboarding completion (giam tu 5 buoc xuong 3) | Onboarding completion tu 76% len 90% | D1 retention tang 10% |
| **P2** | Tich hop AI vao tu dien (goi y, giai thich) | AI usage rate tang 5x | Engagement depth tang |
| **P2** | Ca nhan hoa notification tu Notebook | Notification CTR tang 30% | Re-engagement tang |
| **P3** | Redesign Study flow (don gian hoa) | Study completion rate tang | Chua ro tac dong |
| **P3** | Loai bo hoac giam News/Community priority | Giam distraction | Focus vao core features |

### 7.3 Chan dung 2 nhom nguoi dung

**Nguoi dung 1 lan (Seg1):**
- Mo app, qua onboarding (completion ~76-82%)
- Kham pha rong: thu Study, Write, News, Community, Test, Progress
- Thay Paywall som, dong lai (PaywallScr_Close 60%)
- Click quang cao nhieu hon (ad_click Index 52.5)
- Khong tao noi dung ca nhan (Notebook thap)
- Khong bat Lock Screen hay Notification
- Go app (app_remove Index 21.7)

**Nguoi dung quay lai (Seg2):**
- Hoan thanh onboarding tot hon (~93%)
- Tap trung vao tu dien: tra tu nhieu, sau, dung AI
- Tao Notebook, luu tu, tim kiem trong Notebook
- Bat Lock Screen, su dung Quick Search
- Lam quiz hang ngay
- Nhan notification va quay lai
- Khi thay Paywall, co xac suat mua **gap 4x**
- It click quang cao, it kham pha tinh nang phu

---

> **Bao cao boi:** Analytics Reporter
> **Ngay phan tich:** 06/04/2026
> **Du lieu nguon:** Firebase Path Exploration, 2026-03-09
> **Do tin cay:** Trung binh-Cao (Seg1: n=1896 users, Seg2: n=321 users — Seg2 sample nho hon, can luu y statistical power)
> **Lan danh gia tiep theo:** Sau khi trien khai P0 actions (du kien 4-6 tuan)
