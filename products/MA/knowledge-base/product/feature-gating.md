# Feature Gating — Mazii

> **Cập nhật:** 24/04/2026 | **Nguồn:** Paywall comparison + Firebase event list nội bộ
> Nguồn sự thật cho: tính năng nào bị khóa theo tier, event nào fire khi user chạm lock, CR theo event hàng tháng (FO vs RU).
> Đọc khi: per-funnel-specialist xác định aha moment candidates + paywall touchpoints; per-monet-specialist map offer theo behavior; per-iam-specialist thiết kế trigger rule.

---

## Tính năng cốt lõi — Gating theo Tier (Premium gate)

| Tính năng | Free | Premium | AI | Ghi chú |
|-----------|------|---------|-----|---------|
| Tra cứu văn bản | ✅ ∞ | ✅ ∞ | ✅ ∞ | — |
| Tra cứu viết tay | ✅ ∞ | ✅ ∞ | ✅ ∞ | Đã mở free hoàn toàn (update mới) |
| Dịch bằng hình ảnh (OCR) | 3 lần/ngày | ✅ ∞ | ✅ ∞ | — |
| Luyện đọc báo | 3 lượt/ngày | ✅ ∞ | ✅ ∞ | — |
| Tra cứu Video | 2 vé/ngày | ✅ ∞ | ✅ ∞ | — |
| Dịch hội thoại | ❌ | ✅ | ✅ | — |
| Luyện viết & tips phân tích Kanji | ❌ | ✅ | ✅ | — |
| Luyện thi JLPT (số đề) | 15 đề (3/level) | 100 đề | 100 đề | — |
| Hội thoại chủ đề AI | 4 chủ đề | 25 chủ đề | 25 chủ đề | — |
| Xóa quảng cáo | ❌ | ✅ | ✅ | — |
| Số từ/sổ tay | 500 từ | ✅ ∞ | ✅ ∞ | — |
| Số thiết bị đồng thời | 1 | 3 | 3 | — |
| Tra cứu offline | ❌ | ✅ | ✅ | — |
| Sổ tay Premium | ❌ | ✅ | ✅ | — |
| Tải audio | ❌ | ✅ | ✅ | — |
| Bàn phím dịch | ❌ | ✅ | ✅ | iOS only |
| Dịch màn hình | ❌ | ✅ | ✅ | Android only |
| Đổi giọng | ❌ | ✅ | ✅ | — |
| Ôn lịch sử Flashcard | ❌ | ✅ | ✅ | — |
| Học tập - Khám phá | ❌ | ✅ (sổ tay Premium) | ✅ | — |
| Practice: Quiz / Test / Luyện nói viết | ❌ | ✅ | ✅ | Xem PracticeDia trong product-features.md |

## Tính năng AI-exclusive (chỉ gói AI)

| Tính năng | Free | Premium | AI | Ghi chú |
|-----------|------|---------|-----|---------|
| Sửa ngữ pháp AI | ❌ | ❌ | ✅ | — |
| Chấm điểm phát âm AI | ❌ | ❌ | ✅ | — |
| Giọng đọc AI | 1 giọng | 4 giọng | 9 giọng | Premium được thêm nhưng AI nhiều hơn |
| Model dịch AI | 1 model | 1 model | 3 models | — |
| Giải nghĩa từ AI (tra cứu chuyên sâu) | 3 lần/ngày | 3 lần/ngày | ✅ ∞ | — |
| Trò chuyện tự do AI | 3 lần/ngày | 3 lần/ngày | ✅ ∞ | — |
| Tra cứu chuyên sâu AI | 3 lần/ngày | 3 lần/ngày | ✅ ∞ | — |

---

## Insight cho Monetization

**Aha moment theo tier:**
- **Free → Premium:** Trigger khi user hit giới hạn OCR (3 lần/ngày), cần thêm đề JLPT (15→100), hoặc muốn offline
- **Premium → AI:** Trigger khi user muốn luyện nói nghiêm túc (chấm phát âm), cần nhiều model dịch, hoặc dùng hết 3 lần AI/ngày

**Hook mạnh nhất của từng tier:**
- Premium: Xóa quảng cáo + OCR không giới hạn + offline → value rõ ràng, cảm nhận ngay
- AI: Chấm điểm phát âm + sửa ngữ pháp → differentiated, không ai khác có

---

## Paywall Trigger

> ⚠️ **Product logic quan trọng (cập nhật 11/05/2026):** Có **2 surface khác nhau** thường bị nhầm lẫn:
>
> | Event | Cơ chế fire | Semantic | Dùng cho analysis nào |
> |-------|-------------|----------|------------------------|
> | `Upg_Scr_Show / UpgScr_Show / premium_scr_view` | **Tự động fire mỗi session entry** (ngày thường, mỗi lần vào app = 1 lần). Ngày sale → hiện popup riêng. | Màn nâng cấp tự bật khi mở app — KHÔNG phải intent-based | Đo session frequency, "% FO mua trong kỳ" (broad funnel). **KHÔNG đo paywall design.** |
> | `PaywallScr_Show` | Fire khi user **hit locked feature** (OCR cap, JLPT đề 16, AI cap 3 lần/ngày, click feature locked) | Paywall do feature-gate trigger — intent-driven | **Đo hiệu quả paywall design + offer**. CR phản ánh paywall convert tốt không. |
>
> **Hệ quả phân tích:**
> - `Upg_Scr_Show CR` cao = user mở app nhiều + intent cao. Không cho biết paywall thiết kế tốt hay tệ.
> - `PaywallScr_Show CR` cao = paywall thiết kế convert tốt khi user hit lock.
> - `Total Event/User` của `Upg_Scr_Show` ≈ **proxy session count**, không phải paywall exposure.
> - Cross-market comparison phải dùng `PaywallScr_Show` (vì `Upg` confounded bởi session habit khác nhau per market).

Paywall xuất hiện khi user gặp **một trong hai tình huống**:

### 1. Chạm vào điểm chạm khóa (Locked Feature)

| Tính năng | Event | Gate | Trigger mạnh? |
|-----------|-------|------|--------------|
| Dịch bằng hình ảnh (sau 3 lần/ngày) | `CameraTransScr_Show` | Premium | ✅ Cao — dùng thường xuyên |
| Luyện viết & tips Kanji | `WriteScr_Show` | Premium | ✅ Cao — học viên cần |
| Luyện thi JLPT (sau đề thứ 15) | `ListTestScr_Show` | Premium | ✅ Rất cao — gần kỳ thi |
| Xóa quảng cáo | — | Premium | ✅ Cao — friction rõ ràng |
| Tra cứu offline | — | Premium | Trung bình |
| Dịch hội thoại | `ConvScr_Show` | Premium | Trung bình |
| Luyện đọc (sau 3 lượt/ngày) | `NewsScr_Show` | Premium | Trung bình |
| Tra cứu Video (sau 2 vé/ngày) | `DictScr_Video_Result_Success` | Premium | Trung bình |
| Đổi giọng | `SettingScr_Voice_Clicked` | Premium | Thấp |
| Sửa ngữ pháp AI | `DictScr/TransScr_DetailGramCheck_Clicked` | AI | ✅ Cao — differentiator |
| Chấm điểm phát âm AI | `DictScr_Word_Pronounce_Clicked` | AI | ✅ Cao — differentiator |
| Giải nghĩa từ AI (sau 3 lần/ngày) | `DictScr_Word_AI_Clicked` | AI | ✅ Cao |
| Trò chuyện tự do AI (sau 3 lần/ngày) | `AI_ChatbotScr_Show` | AI | Cao |
| Tra cứu chuyên sâu AI (sau 3 lần/ngày) | `DictScr_AIMode_Show` | AI | Cao |
| Hội thoại chủ đề AI | `AI_ConvScr_Show` | AI | Trung bình |
| Chế độ dịch AI | `TransScr_AITransModel_Clicked` | AI | Trung bình |

### 2. Hết lượt dùng thử (Usage Limit)

| Tính năng | Event | Limit Free | Trigger |
|-----------|-------|-----------|---------|
| Dịch bằng hình ảnh | `CameraTransScr_Show` | 3 lần/ngày | Lần thứ 4 → paywall |
| Luyện đọc báo | `NewsScr_Show` | 3 lượt/ngày | Lần thứ 4 → paywall |
| Tra cứu Video | `DictScr_Video_Result_Success` | 2 vé/ngày | Lần thứ 3 → paywall |
| Giải nghĩa từ AI | `DictScr_Word_AI_Clicked` | 3 lần/ngày | Lần thứ 4 → paywall |
| Trò chuyện tự do AI | `AI_ChatbotScr_Show` | 3 lần/ngày | Lần thứ 4 → paywall |
| Tra cứu chuyên sâu AI | `DictScr_AIMode_Show` | 3 lần/ngày | Lần thứ 4 → paywall |
| Đề thi JLPT | `ListTestScr_Show` | 15 đề | Đề thứ 16 → paywall |
| Sổ tay | — | 500 từ | Khi đầy → paywall |
| Hội thoại chủ đề AI | `AI_ConvScr_Show` | 4 chủ đề | Chủ đề thứ 5 → paywall |

---

## Event Tracking Map — Mobile App

> Cập nhật: 04/2026 | Nguồn: Firebase event list nội bộ (230426_Mazii_Event)
> Cập nhật hàng tháng — thêm data vào section Monthly Performance bên dưới.

### Tracking gaps đã biết

| Event | Tính năng | Platform thiếu | Ảnh hưởng phân tích |
|-------|-----------|---------------|---------------------|
| `DictScr_AIMode_Show` | Tra cứu chuyên sâu AI | Android | Số liệu Android = 0/thiếu — không phản ánh usage thực |
| `DictScr_Word_AI_Clicked` | Giải nghĩa từ AI | iOS | Số liệu iOS = 0/thiếu — không phản ánh usage thực |
| `StudyScr_ItemDiscovery_Clicked` | Học tập - Khám phá | Android | Số liệu Android = 0/thiếu — không phản ánh usage thực |

### Chuỗi event Monetization (cập nhật)

> Nguồn: `knowledge-base/product/event-tracking.md` (cập nhật 26/06/2026, đối chiếu GA4 BigQuery thật) — thay cho chuỗi event cũ (`Upg_Scr_Show`/`UpgScr_Show`/`premium_scr_view`) ghi trong bảng Full event map bên dưới.

Chuỗi event đúng hiện nay cho funnel monetization:

```
PaywallScr_Buy_Click → PaywallScr_Package_Select → PreOrderScr_Show → OrderScr_Show → purchased
```

⚠️ **`premium_package_click` KHÔNG đáng tin** để đo bước "chọn mua": Android bắn thiếu dữ liệu, iOS chỉ ghi nhận kiểu impression chứ không phải click thật. Dùng `PaywallScr_Buy_Click` / `PaywallScr_Package_Select` thay thế khi phân tích funnel.

### Full event map

| Event Name | Tính năng | Khóa | Ghi chú |
|-----------|-----------|------|---------|
| `HomeScr_TodayQuiz_Clicked` | Thử thách mỗi ngày | ❌ | — |
| `DictScr_Word_Result_Success` | Tra cứu từ vựng | ❌ | — |
| `Home/Dict/TransScr_WriteTrans_Clicked` | Tra cứu/dịch viết tay | ❌ | — |
| `QuickSearchScr_Show` | Bubble Search / Tra cứu nhanh | ❌ | Android only |
| `AddToNotebookScr_Show` / `DictScr_Kanji_AddToNotebook_Clicked` / `DetailGrammarScr_AddtoNotebook_Clicked` | Thêm từ vào sổ tay | ❌ | — |
| `DetailSearchScr_Show` | Tra cứu chi tiết | ❌ | — |
| `TransScr_Show` | Dịch | ❌ | — |
| `CameraTransScr_Show` | Tra/dịch hình ảnh | 🔒 | 3 lượt/ngày khi free |
| `ListTestScr_Show` | Luyện thi JLPT | 🔒 | Free 15 bài, 3 bài/level |
| `DictScr_Kanji_Result` | Tra cứu Kanji | ❌ | — |
| `DictScr_Show` | Tra cứu chung | ❌ | — |
| `VoiceReScr_Show` | Tra/dịch voice | ❌ | — |
| `StudyScr_Show` | Học tập | ❌ | — |
| `Upg_Scr_Show` / `UpgScr_Show` / `premium_scr_view` | Màn nâng cấp | 🔒 | — |
| `PracticeDia_Flashcard_Clicked` | Luyện tập — Flashcard | ❌ | — |
| `DictScr_Ex_Result` | Tra cứu ví dụ | ❌ | — |
| `ComScr_Show` | Cộng Đồng | ❌ | — |
| `DictScr_Gram_Result` | Tra cứu ngữ pháp | ❌ | — |
| `NewsScr_Show` | Luyện đọc báo | 🔒 | 3 lượt/ngày khi free |
| `PracticeDia_Quiz_Clicked` | Luyện tập — Quiz | 🔒 | — |
| `DictScr_JaEn_Result_Success` | Tra cứu Nhật - Anh | ❌ | — |
| `WriteScr_Show` | Luyện viết Kanji | 🔒 | — |
| `DictScr_JaJa_Result_Success` | Tra cứu Nhật - Nhật | ❌ | — |
| `Home/DictScr_KanjiRadicals_Clicked` | Tra cứu Bộ thủ | ❌ | — |
| `AI_ConvScr_Show` | Hội thoại chủ đề AI | 🔒 | 4 chủ đề free |
| `DictScr_Video_Result_Success` | Tra cứu Video | 🔒 | 2 vé/ngày khi free |
| `PracticeDia_Test_Clicked` | Luyện tập — Test | 🔒 | — |
| `ConvScr_Show` | Dịch hội thoại | 🔒 | — |
| `PracticeDia_Speak_Write_Clicked` | Luyện tập — Luyện nói viết | 🔒 | — |
| `HomeScr_Keyboard_Clicked` | Bàn phím dịch | 🔒 | iOS only |
| `NotebookDetailScr_Show` | Chi tiết sổ tay | ❌ | Cá nhân / Khám phá / JLPT |
| `PaywallScr_Show` | Màn Paywall | 🔒 | Hiển thị tại các điểm chạm khóa |
| `HomeScr_WeeklyPlan_Start_Clicked` | Đặt mục tiêu | ❌ | — |
| `HomeScr_ScreenTrans_Clicked` | Dịch màn hình | 🔒 | Android only |
| `ad_impression` / `loadInter` / `loadBannerAd` | Quảng cáo | ❌ | Chỉ hiển thị với Free |
| `notification_receive` | Nhận notification | ❌ | — |
| `StudyScr_ItemJLPT_Clicked` | Học tập - JLPT | ❌ | — |
| `StudyScr_ItemSpecialized_Clicked` / `StudyScr_ItemSubCategory_Clicked` | Học tập - Chuyên ngành/Khác | ❌ | — |
| `DictScr_AIMode_Show` | Tra cứu chuyên sâu AI | 🔒 | ⚠️ Thiếu tracking Android |
| `HomeScr_History_Flashcard_Clicked` | Ôn lịch sử = Flashcard | 🔒 | — |
| `DictScr_Word_Trans_Result` | Tra cứu 1 câu dài | ❌ | — |
| `SignInScr_Show` | Màn Đăng nhập | ❌ | — |
| `HomeScr_LockScreen_Clicked` | Từ vựng màn hình khóa | 🔒 | Android only |
| `SettingScr_Widget_Clicked` | Widget | ❌ | — |
| `SettingScr_Voice_Clicked` | Đổi giọng | 🔒 | — |
| `TransScr_AITransModel_Clicked` / `DictScr_AITransModel_Clicked` | Chế độ dịch AI | 🔒 | — |
| `DictScr/TransScr_DetailGramCheck_Clicked` | Chữa ngữ pháp AI | 🔒 | — |
| `DictScr_Word_AI_Clicked` | Giải nghĩa từ AI | 🔒 | ⚠️ Event tracking iOS đang bị thiếu |
| `AI_ChatbotScr_Show` | Hội thoại tự do | 🔒 | — |
| `DictScr_Word_Pronounce_Clicked` | AI luyện phát âm | 🔒 | — |
| `StudyScr_ItemDiscovery_Clicked` | Học tập - Khám phá | 🔒 | ⚠️ Thiếu tracking Android; khóa ở sổ tay Premium |

---

## Monthly Performance — Event CR

> **FO** = First Open — new user chưa mua lần nào. **RU** = Returning User — đã install, quay lại.
> Cập nhật hàng tháng từ file export nội bộ (format: `YYMMDD_Mazii_Event + Feature_*.csv`).
> ⚠️ Tracking gaps (xem bên trên) làm số liệu một số event = 0/thấp trên 1 platform — đây là artifact, không phải usage thực.
> ⚠️ Bảng dưới đây CHƯA TỪNG được điền dù quy định cập nhật hàng tháng — hàng "—" nghĩa là chưa có ai nhập số, KHÔNG phải đã kiểm tra và không có dữ liệu. Cần Performance/growth-strategist điền khi có dữ liệu thật.

| Tháng | Event Name | Tính năng | Total FO | Purchase FO | %CR FO | Total Event | Avg Event/FO | Total RU | Purchase RU | %CR RU | Total Event (RU) | Avg Event/RU |
|-------|-----------|-----------|----------|------------|--------|-------------|-------------|----------|------------|--------|-----------------|-------------|
| — | — | — | — | — | — | — | — | — | — | — | — | — |
