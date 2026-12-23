# Screenshot Android Store — Ý Tưởng Màn 2–4 (Ngữ Pháp)

> **Cập nhật:** 20/04/2026 | **Yêu cầu bởi:** Leader MKT
> Bản ý tưởng thay thế màn 2–4 screenshot Android Store, tập trung đẩy mạnh tính năng học ngữ pháp & cấu trúc câu.

---

## Phân Tích Màn Hiện Tại

| Màn | Tiêu đề | Tính năng | Nền | Tình trạng |
|-----|---------|-----------|-----|-----------|
| 1 | mazii / Siêu ứng dụng học tiếng Nhật | Tổng quan app | Xanh | Giữ nguyên |
| 2 | Học từ vựng / Qua Sổ Tay Cá Nhân | Notebook từ vựng | Trắng | **Thay thế** |
| 3 | Ghi nhớ kanji / Bằng hình ảnh minh họa | Kanji visual | Xanh | **Thay thế** |
| 4 | Tra cứu kanji / Qua viết tay | Handwriting lookup | Trắng | **Thay thế** |
| 5 | Ghi nhớ từ vựng / Ngữ pháp | Ngữ pháp (partial) | Xanh | Giữ nguyên |

**Vấn đề hiện tại:** Màn 2–4 đang tập trung vào từ vựng và kanji — chưa kể đến ngữ pháp và cấu trúc câu, vốn là thế mạnh phân biệt Mazii với đối thủ.

**Narrative arc mới (màn 2–4):**
> 🔍 Tra cứu → 📖 Học hiểu → 🧠 Luyện nhớ

---

## Nguyên Tắc Thiết Kế (Giữ Nguyên Từ Màn Hiện Có)

- **Nền luân phiên:** Màn 2 = Trắng · Màn 3 = Xanh (#1371E2) · Màn 4 = Trắng
- **Header 2 dòng:** Dòng 1 to đậm (tính năng) · Dòng 2 nhỏ hơn (cách thực hiện)
- **Màn trắng:** Chữ xanh (#1371E2) + xanh đậm
- **Màn xanh:** Chữ trắng toàn bộ
- **Mascot Maziiko:** Xuất hiện ở màn xanh (góc phải dưới hoặc bên cạnh mockup)
- **Sparkles/stars:** Trang trí góc màn hình — giữ phong cách hiện tại

---

## MÀN 2 — Thay Thế

### Concept
**Tính năng đẩy:** Tra cứu ngữ pháp — từ điển ngữ pháp N5→N1 đầy đủ nhất, có ví dụ câu + audio

### Header Copy (text ngoài mockup)
```
Tra cứu ngữ pháp
Cấu trúc N5 → N1, đầy đủ nhất
```

- Dòng 1 **"Tra cứu ngữ pháp"** — font to, đậm, màu xanh (#1371E2)
- Dòng 2 **"Cấu trúc N5 → N1, đầy đủ nhất"** — font nhỏ hơn, xanh nhạt hơn

### Layout Mockup
Màn hình app hiển thị trang chi tiết một điểm ngữ pháp. Đây là giao diện người dùng thấy sau khi chọn một mục ngữ pháp từ danh sách.

---

### Nội Dung Bên Trong Màn Hình (UI Content)

```
┌─────────────────────────────────────┐
│  [←]  〜ために          [🔖] [⋯]   │
│  ─────────────────────────────────  │
│                                     │
│  〜ために                           │
│  (tame ni)              [JLPT N3]  │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ Cấu trúc                    │   │
│  │ 動詞辞書形 ＋ ために         │   │
│  │ Danh từ ＋ の ＋ ために      │   │
│  └─────────────────────────────┘   │
│                                     │
│  Ý nghĩa                           │
│  "Để... / Nhằm mục đích..."        │
│  Diễn đạt mục đích của hành động   │
│                                     │
│  📖 Ví dụ                          │
│  日本語が上手になるために、         │
│  毎日練習しています。              │
│  → Để giỏi tiếng Nhật, tôi luyện  │
│    tập mỗi ngày.        [🔊]       │
│                                     │
│  家族のために、一生懸命働きます。   │
│  → Tôi làm việc chăm chỉ vì       │
│    gia đình.             [🔊]      │
│                                     │
│  [  Xem thêm 24 ví dụ  ]          │
│                                     │
│  💬 Cộng đồng góp ý (8)           │
└─────────────────────────────────────┘
```

### Design Notes
- Highlight nhẹ ô "Cấu trúc" bằng nền xanh nhạt (#E7F1FC)
- Badge JLPT N3 màu xanh đậm (#0B54C0), bo tròn
- Ví dụ câu: chữ Nhật in đậm, chữ Việt in thường màu xám
- Biểu tượng loa 🔊 gợi ý có audio — điểm phân biệt với app khác
- Phần "Cộng đồng góp ý" cho thấy tính cộng đồng — social proof

---

## MÀN 3 — Thay Thế

### Concept
**Tính năng đẩy:** Phân tích ngữ pháp câu — dán/nhập câu tiếng Nhật bất kỳ, Mazii tự động phát hiện và giải thích từng điểm ngữ pháp trong câu đó

### Header Copy (text ngoài mockup)
```
Hiểu sâu cấu trúc câu
Phân tích ngữ pháp tự động
```

- Dòng 1 **"Hiểu sâu cấu trúc câu"** — font to, đậm, màu **trắng**
- Dòng 2 **"Phân tích ngữ pháp tự động"** — font nhỏ hơn, trắng nhạt
- Nền: Xanh (#1371E2) + sparkles + Maziiko góc phải

### Layout Mockup
Màn hình hiển thị câu tiếng Nhật được phân tích với từng thành phần được highlight màu khác nhau, bên dưới là danh sách các điểm ngữ pháp tìm thấy. Trông như "X-ray" câu tiếng Nhật.

---

### Nội Dung Bên Trong Màn Hình (UI Content)

```
┌─────────────────────────────────────┐
│  [←]  Phân tích câu      [AI✨]    │
│  ─────────────────────────────────  │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ 試験に合格するために、      │   │
│  │ 毎日3時間[勉強しています]。 │   │
│  │      ↑ tap để xem ngữ pháp │   │
│  └─────────────────────────────┘   │
│                                     │
│  🔍 2 ngữ pháp được phát hiện      │
│  ─────────────────────────────────  │
│                                     │
│  ┌── 〜ために ─────── [JLPT N3] ─┐ │
│  │ Mục đích: "Để..., Nhằm..."    │ │
│  │ 動詞辞書形 ＋ ために          │ │
│  │ [Xem chi tiết →]              │ │
│  └───────────────────────────────┘ │
│                                     │
│  ┌── 〜ています ──── [JLPT N5] ─┐  │
│  │ Hành động đang diễn ra/thói  │  │
│  │ quen "đang..., vẫn đang..."  │  │
│  │ [Xem chi tiết →]             │  │
│  └──────────────────────────────┘  │
│                                     │
│  [🔖 Lưu tất cả vào sổ tay]       │
└─────────────────────────────────────┘
```

### Design Notes
- Câu tiếng Nhật được highlight: "するために" màu xanh đậm, "勉強しています" màu vàng (#FFB700) → phân biệt 2 ngữ pháp bằng màu
- Mỗi card ngữ pháp phát hiện: bo tròn nhẹ, shadow, có badge JLPT level
- Dòng "2 ngữ pháp được phát hiện" với icon kính lúp — gợi cảm giác AI/thông minh
- Icon AI✨ ở header — nhấn mạnh tính năng AI
- Mascot Maziiko xuất hiện góc phải với bong bóng "Tôi giải thích cho bạn nha!" hoặc biểu cảm thông minh

---

## MÀN 4 — Thay Thế

### Concept
**Tính năng đẩy:** Flashcard ngữ pháp trong Sổ Tay — lưu các điểm ngữ pháp quan trọng, ôn tập bằng flashcard theo phương pháp lặp lại cách quãng (spaced repetition)

### Header Copy (text ngoài mockup)
```
Ghi nhớ ngữ pháp
Bằng flashcard thông minh
```

- Dòng 1 **"Ghi nhớ ngữ pháp"** — font to, đậm, màu xanh (#1371E2)
- Dòng 2 **"Bằng flashcard thông minh"** — font nhỏ hơn, xanh nhạt
- Nền: Trắng

### Layout Mockup
Màn hình Sổ Tay Ngữ Pháp đang hiển thị một flashcard lật — mặt trước thấy câu Nhật, mặt sau thấy cấu trúc + nghĩa. Bên dưới có thanh tiến độ ôn tập.

---

### Nội Dung Bên Trong Màn Hình (UI Content)

```
┌─────────────────────────────────────┐
│  Sổ Tay Ngữ Pháp        [⚙️] [+]  │
│  [Tất cả] [N5] [N4] [N3] [N2] [N1] │
│  ─────────────────────────────────  │
│                                     │
│  📚 Đang ôn: JLPT N3  (14/45)     │
│  ████████░░░░░░░░░░░░  31%         │
│                                     │
│  ┌───────────────────────────────┐ │
│  │                               │ │
│  │    〜にもかかわらず            │ │
│  │                               │ │
│  │    ─────────────────────      │ │
│  │    Dù... vẫn / Mặc dù...     │ │
│  │    vẫn (ý nhượng bộ mạnh)    │ │
│  │                               │ │
│  │  雨にもかかわらず、試合は      │ │
│  │  予定通りに行われた。          │ │
│  │  → Dù mưa, trận đấu vẫn     │ │
│  │    diễn ra đúng kế hoạch.    │ │
│  │                               │ │
│  │  [😓 Chưa nhớ]  [😊 Nhớ rồi]│ │
│  └───────────────────────────────┘ │
│                                     │
│  Gần đây:                          │
│  ✅ 〜ために   ✅ 〜として          │
│  ❌ 〜ものの   ✅ 〜に比べて        │
└─────────────────────────────────────┘
```

### Design Notes
- Card flashcard: shadow đẹp, góc bo tròn lớn — cảm giác vật lý như thẻ giấy thật
- Thanh tiến độ màu xanh Mazii (#1371E2) — gợi cảm giác tiến bộ rõ ràng
- Nút "Chưa nhớ" màu đỏ nhạt, "Nhớ rồi" màu xanh lá — UX quen thuộc
- Row "Gần đây" với ✅/❌ — gợi cảm giác hệ thống đang track việc học
- Tab [N5][N4][N3]... ở trên — cho thấy độ đầy đủ theo cấp JLPT
- Có thể thêm icon ngôi sao ⭐ bên cạnh điểm ngữ pháp đã thuộc

---

## Bảng Tổng Hợp 3 Màn

| | Màn 2 | Màn 3 | Màn 4 |
|---|---|---|---|
| **Tiêu đề dòng 1** | Tra cứu ngữ pháp | Hiểu sâu cấu trúc câu | Ghi nhớ ngữ pháp |
| **Tiêu đề dòng 2** | Cấu trúc N5 → N1, đầy đủ nhất | Phân tích ngữ pháp tự động | Bằng flashcard thông minh |
| **Tính năng** | Grammar lookup | Sentence analysis | Grammar flashcard |
| **Nền** | Trắng | Xanh (#1371E2) | Trắng |
| **Màu chữ header** | Xanh | Trắng | Xanh |
| **Mascot** | Không | Có (góc phải) | Không |
| **Điểm ngữ pháp mẫu** | 〜ために (N3) | 〜ために + 〜ています | 〜にもかかわらず (N2) |
| **Narrative role** | Tra cứu (Discovery) | Hiểu sâu (Understanding) | Ghi nhớ (Retention) |

---

## Lý Do Chọn Narrative Arc Này

**Vấn đề của người học tiếng Nhật khi tìm app:**
1. "Tôi không biết tìm ngữ pháp ở đâu" → Màn 2 giải quyết: **tra cứu đủ N5–N1**
2. "Tôi đọc câu mà không hiểu ngữ pháp trong đó" → Màn 3 giải quyết: **phân tích tự động**
3. "Tôi học xong lại quên" → Màn 4 giải quyết: **flashcard + spaced repetition**

**Lý do chọn 〜ために làm ví dụ mẫu:**
- N3 — đủ quen thuộc với người đã học nhưng không quá dễ (N5) để tạo ấn tượng về độ sâu
- Cấu trúc rõ ràng, ví dụ câu tự nhiên và dễ đọc trong ảnh nhỏ
- JLPT N3 là level nhiều người học JP nhắm tới → relevant với target audience

**Lý do chọn 〜にもかかわらず cho màn 4:**
- Cấu trúc dài, nhìn qua đã thấy "khó" → tạo cảm giác "app này dạy ngữ pháp nâng cao"
- N2 — phù hợp người học nghiêm túc, target chính của Mazii JP

---

## Ghi Chú Sản Xuất

**Kích thước:** Android feature graphic chuẩn Play Store — 1024×500px (banner) + screenshot 1080×1920px
**Format xuất:** PNG, không có text được flatten (giữ layer text để chỉnh sau)
**Font header:** Neulis Cursive (như brand guideline) hoặc fallback Montserrat Bold
**Mockup device:** Android phone frame — giữ nhất quán với màn hiện tại (màn 1 đang dùng iPhone-style frame nhưng nên chuyển sang Android frame thuần)

**Cần từ dev/design:**
- [ ] Export UI screenshot thực của màn tra cứu ngữ pháp (với entry 〜ために)
- [ ] Export UI screenshot màn phân tích câu với 2 grammar highlights
- [ ] Export UI screenshot màn flashcard ngữ pháp sổ tay
- [ ] Confirm Maziiko pose cho màn xanh (màn 3) — pose "đang giải thích" hay "aha moment"?
