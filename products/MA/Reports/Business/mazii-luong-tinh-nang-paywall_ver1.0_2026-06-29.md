# Mazii — 7 luồng tính năng → Paywall

> **Report Date:** 30/06/2026 · **Phân tích bởi:** Claude · **Yêu cầu bởi:** Product Marketing - TrangTTQ
> **Nguồn:** `Mazii_ver1.0.json` — trang **"Mazii_ver3.0_040626" (tên event)** là nguồn chuẩn cho tên event.

---

## 📌 Quy ước

- 🔒 = điểm chạm **paywall**, dẫn sang **Luồng a (Thanh toán)**.
- Tên event lấy **đúng theo trang "tên event" ver3.0** của sơ đồ gốc.
- Paywall trong sơ đồ gốc ghi là **`Upg_Scr_Show` / `Upg_New_Scr_Show`**. Để track ngược theo tính năng, event này cần mang param **`type`** (= tính năng bị giới hạn) — tương đương `PaywallScr_Show[type]` bên CR2.
- ⚠️ = sơ đồ gốc ghi "chưa có event / chưa rõ event".

**Mở app vào Home (chung mọi luồng):**

```
First_open → Splash → Onboarding (OnboardingScr_Show) → Home (HomeScr_Show)
   trước đó: LanguageScr_Show
```

> 🔻 Điểm rò rỉ lớn nhất: **Download data (88,8%) → Home (43,2%)** — khoảng 50% người dùng mới bỏ qua onboarding/sign-in.

---

## a · Luồng Thanh toán *(đích chung của 6 luồng còn lại)*

**Mô tả:** Luồng thanh toán bắt đầu từ **màn nâng cấp (UpgradeScr_Show)** — vào được từ **banner**, **tiện ích nâng cấp**, hoặc **các điểm chạm khoá 🔒** ở mọi luồng. Từ màn nâng cấp → màn thanh toán, rồi chọn **3 hình thức**: QR, Chuyển khoản, hoặc IAP.

```
Màn nâng cấp (UpgradeScr_Show)
   │  (vào từ: banner / tiện ích nâng cấp / 🔒 điểm chạm khoá ở các luồng)
   └─► Màn thanh toán (PreOrderScr_Show)
         ├─ QR           → Màn thanh toán QR → Thanh toán thành công
         ├─ Chuyển khoản → Điền form (tên, email, SĐT) → Màn chuyển khoản (có mã QR)
         │                   → Chuyển khoản thành công → Nhập mã kích hoạt nâng cấp
         └─ IAP (Apple Store / CH Play) → Kích hoạt như các app khác (trừ vào thẻ)
```

---

## b · Luồng Tra cứu (Dict)

**Mô tả:** Từ Home mở Tra cứu, vào bằng Search / Bộ thủ / Handwrite / Camera / Voice / Lịch sử. Kết quả hiện theo tab (Từ vựng, Kanji, Ngữ pháp, Nhật–Nhật, Nhật–Anh, Video); từ chi tiết từ vựng có nghe, thêm sổ tay, kết hợp từ, AI.

```
Home → Tra cứu (DictScr_Show)
   ├─ Cách vào: Voice (DictScr_VoiceTrans_Clicked) · Bộ thủ (DictScr_KanjiRadicals_Clicked) · Handwrite (DictScr_WriteTrans_Clicked) · Lịch sử (DictScr_History_Clicked)
   └─► Search → Kết quả theo tab:
         ├─ Từ vựng    → DictScr_Word_Result_Success
         ├─ Mẫu câu    → DictScr_Ex_Result
         ├─ Kanji      → DictScr_Kanji_Result
         ├─ Ngữ pháp   → DictScr_Gram_Result
         ├─ Nhật–Nhật  → DictScr_JaJa_Result_Success
         ├─ Nhật–Anh   → DictScr_JaEn_Result_Success
         └─ Video      → DictScr_Video_Result_Success
   🔒 chạm tính năng khoá → Upg_Scr_Show → (luồng a)
```

---

## c · Luồng Học tập (Study)

**Mô tả:** Từ Home vào Học tập / Danh sách sổ tay. Gồm Khám phá, Chi tiết Sổ tay, và 3 hình thức luyện tập (Flashcard / Mini test / Practice) — các hình thức luyện tập này bị khoá khi free.

```
Home → Học tập / Danh sách sổ tay (StudyScr_Show / NoteScr_Show)
   ├─ Khám phá
   ├─ Chi tiết Sổ tay (NotebookDetailScr_Show)
   └─ Luyện tập:
        ├─ Flashcard → FlashCard_Scr_Show
        ├─ Mini test → MinitestScr_Show
        └─ Practice  → PracticeScr_Show
   🔒 "3 hình thức luyện tập này khóa" (PracticeDia_Show) → Upg_Scr_Show → (luồng a)
```

---

## d · Luồng Thi thử JLPT

**Mô tả:** Từ Home vào Thi thử → chọn đề → **Làm bài** (có **[ads] banner** và nút **xem giải thích** quay lại) → **Kết quả** → từ kết quả có thể **Sửa tên** hoặc **Chia sẻ** (nhánh Android). Có 🔒 ở bước vào Thi thử và ở màn Kết quả.

```
Thi thử (ListTestScr_Show)  🔒
   └─► Làm bài
         ├─ [ads] banner
         ├─ Xem giải thích ──► Giải thích / Text  ⟲ quay lại Làm bài
         └─► Kết quả (TestScr_Show)  🔒
               ├─ Sửa tên → TestScr_EditName_Clicked
               └─ Chia sẻ (Android)
   🔒 → Upg_Scr_Show → (luồng a)
```

---

## e · Luồng Dịch (Translate)

**Mô tả:** Từ Home (hoặc Camera) vào Dịch. Có dịch văn bản, dịch viết tay, dịch giọng nói, dịch ảnh (Camera → Detect → Tương phản), và Hội thoại.

```
Home / Camera → Translate
   ├─ Dịch văn bản  → TransScr_Translate_Clicked → Kết quả dịch
   ├─ Dịch viết tay → TransScr_WriteTrans_Clicked
   ├─ Giọng nói     → Voice → VoiceReScr_Show
   ├─ Ngôn ngữ      → TransScr_Lang1_Show / TransScr_Lang2_Show
   ├─ Camera (ảnh)  → CameraTransScr_Show → Thư viện ảnh (CameraTransScr_Gallery_Clicked)
   │                     → Detect (CameraTransScr_Detect_Show) → Tương phản (ContrastScr_Show)
   └─ Hội thoại     → ConvScr_Show
   🔒 tính năng premium → Upg_Scr_Show → (luồng a)
```

> Ghi chú: Dịch bàn phím từ Home (HomeScr_Keyboard_Clicked) đi thẳng vào paywall (luồng a).

---

## f · Luồng Đọc báo / Luyện đọc (News)

**Mô tả:** Vào khu Luyện đọc / Quản lý audio → lọc theo mức độ (Khó / Dễ / Yêu thích) → Chi tiết báo → Dịch báo. Luyện viết là nhánh riêng.

```
Đọc báo (NewsScr_Show)
   └─► Luyện đọc / Quản lý audio
         ├─ Khó (NewScr_Hard_Show) · Dễ (NewScr_Easy_Show) · Yêu thích (NewScr_Favorite_Clicked)
         └─► Chi tiết báo (DetailNewsScr_Show)
               └─ Dịch báo (NewsTransScr_Show)
   🔒 quá lượt/ngày → Upg_Scr_Show → (luồng a)

Luyện viết (nhánh riêng): WriteScr_Show → 🔒 Upg_Scr_Show → (luồng a)
```

---

## g · Luồng Cộng đồng (Community)

**Mô tả:** Từ Home vào Cộng đồng, xem các tab (Cá nhân / Yêu thích / Đánh dấu / Bình luận / Bảng xếp hạng) → chi tiết bài viết. **Không có cửa paywall** — chỉ monetize bằng quảng cáo.

```
Home → Cộng đồng (ComScr_Show)
   ├─ Tab Cá nhân     → ComScr_TabPersonal_Selected
   ├─ Tab Yêu thích   → ComScr_TabFavorite_Selected
   ├─ Tab Đánh dấu    → ComScr_TabMark_Selected
   ├─ Tab Bình luận   → ComScr_TabComment_Selected
   ├─ Bảng xếp hạng   → ComScr_TableRank_Selected
   └─► Chi tiết bài viết (DetailPostScr_Show)
         └─ [ads] video full / native banner
   ❗ KHÔNG có cửa paywall.
```

---

## 🎯 Tổng hợp cho DA + Product

Để **track ngược doanh thu về từng tính năng**: event paywall (`Upg_Scr_Show` / tương đương CR2 `PaywallScr_Show`) cần mang param **`type`** = tính năng bị khoá. Mọi điểm 🔒 ở các luồng trên đều quy về event này.

| Luồng | Event chính (theo sơ đồ gốc ver3.0) |
|---|---|
| Tra cứu | `DictScr_Show`, `DictScr_Word_Result_Success`, `DictScr_Kanji_Result`, `DictScr_Gram_Result`, `DictScr_JaJa_Result_Success`, `DictScr_JaEn_Result_Success`, `DictScr_Video_Result_Success` |
| Học tập | `StudyScr_Show`, `NotebookDetailScr_Show`, `FlashCard_Scr_Show`, `MinitestScr_Show`, `PracticeScr_Show` |
| Thi thử | `ListTestScr_Show`, `TestScr_Show`, `TestScr_EditName_Clicked` |
| Dịch | `TransScr_Translate_Clicked`, `TransScr_WriteTrans_Clicked`, `CameraTransScr_Show`, `CameraTransScr_Detect_Show`, `ContrastScr_Show`, `ConvScr_Show` |
| Đọc báo | `NewsScr_Show`, `NewScr_Hard_Show`, `NewScr_Easy_Show`, `DetailNewsScr_Show`, `NewsTransScr_Show`, `WriteScr_Show` |
| Cộng đồng | `ComScr_Show`, `ComScr_Tab*_Selected`, `ComScr_TableRank_Selected`, `DetailPostScr_Show` |
| Paywall/Thanh toán | `Upg_Scr_Show` / `Upg_New_Scr_Show` |

> **Cần Product/DA xác nhận:** (1) event paywall đã gắn param `type` để tách nguồn theo tính năng chưa; (2) các điểm sơ đồ gốc ghi ⚠️ "chưa có event / chưa rõ event" (màn Video trong explore, một số nhánh) đã bắn thật chưa.
