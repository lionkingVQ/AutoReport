# Hướng dẫn: Kiểm soát kênh phân phối Google Ads (App Campaign)

> Cách "nắn" việc Google đẩy ngân sách vào Search / Display / YouTube — làm trực tiếp trong giao diện Google Ads.
>
> **Loại:** Training
> **Cập nhật:** 27/06/2026 | **Nguồn:** UA — phân tích tài khoản Mazii (637-038-7918) + Google Ads Help

---

## 0. Đọc trước khi làm — 3 điều cốt lõi

1. **App Campaign KHÔNG có nút bật/tắt network.** Không thể chọn "chỉ chạy Search" hay "tắt Display". Google tự quyết bằng máy học. Mình chỉ **nắn gián tiếp** qua 4 đòn bẩy bên dưới.
2. **Bỏ ảnh KHÔNG tắt được Display.** Google tự kéo ảnh/video từ trang store listing và tự sinh creative để lấp chỗ → đừng dùng cách này (chỉ làm chất lượng creative tệ đi mà không giảm Display).
3. **Mọi thao tác trong tài liệu này làm bằng tài khoản marketing@ trong giao diện Google Ads.** Đảo ngược được hết (bật/tắt lại bất kỳ lúc nào), nên cứ mạnh dạn làm — sai thì sửa.

---

## 1. Đánh đâu trước? (chẩn đoán tài khoản — 30 ngày gần nhất)

Display (Google gọi là **CONTENT**) đắt hơn Search ở **mọi** thị trường, nhưng chỉ đáng xử lý ở nơi vừa **nặng ngân sách** vừa **đắt**:

| Thị trường | Search CPI | Display CPI | YouTube CPI | Display % ngân sách | Display đắt hơn Search | Ưu tiên |
|---|--:|--:|--:|--:|--:|:--:|
| **TW** | 7,806 | 11,168 | 9,872 | 38% | +43% | 🔴 Cao nhất |
| **JP** | 8,102 | 12,118 | 9,669 | 25% | +50% | 🔴 Cao |
| **US** | 11,702 | 14,470 | **8,902** | 34% | +24% | 🟡 Đẩy YouTube |
| VN | 1,079 | 1,542 | 1,757 | 16% | +43% | ⚪ Bỏ qua |
| ID | 830 | 1,038 | 1,170 | 12% | +25% | ⚪ Bỏ qua |

**Kết luận hành động:**
- **TW + JP**: cắt Display rác + cân nhắc hạ tỉ trọng Display (Phần B + C).
- **US**: YouTube đang **rẻ hơn cả Search** → đẩy YouTube bằng cách thêm video (Phần D), không cần cắt mạnh.
- **VN + ID**: giữ nguyên. Display ở đây rẻ và sát Search, thị trường giá thấp — cắt không bõ công.

---

## 2. Bốn đòn bẩy (xếp theo mức kiểm soát)

| # | Đòn bẩy | Kiểm soát được gì | Phần hướng dẫn |
|---|---------|-------------------|----------------|
| ① | **Loại trừ vị trí cụ thể** (placement exclusions) | Chặn từng app / web / kênh YouTube rác. Mạnh & trực tiếp nhất. | Phần A + B |
| ② | **Tinh chỉnh target CPI** | Nắn Google mua inventory đắt (Search) hay rẻ (Display) | Phần C |
| ③ | **Chiến lược asset** | Thêm video → Google ưu tiên YouTube/Search | Phần D |
| ④ | **Xử lý Search Partners / web rác** | Chặn phần đối tác kém hiệu quả | Phần E |

---

## PHẦN A — Xem & tải báo cáo "ads hiển thị ở đâu"

> Mục tiêu: biết Google đang đặt quảng cáo của mình lên những app/web/video nào → tìm ra cái rác để chặn.

**Đường đi trong giao diện:**
1. Menu **Insights and reports** (Thông tin chi tiết và báo cáo) → **Report editor** (Trình chỉnh sửa báo cáo).
2. Bấm **Template gallery** (Thư viện mẫu) → chọn **App campaigns placement**.
   - *(Hoặc: **Create report** → trong mục Attributes gõ "App campaigns placement".)*
3. Báo cáo hiện ra danh sách: tên app / website / kênh YouTube + **số lần hiển thị (impressions)**.
4. Bấm **Download** (Tải xuống) → chọn **.csv** hoặc **.xlsx**.

**⚠️ Giới hạn cần biết (Google quy định, không sửa được):**
- Báo cáo placement của App Campaign **chỉ có cột Impressions** — KHÔNG có chi phí và conversion theo từng vị trí. Nên không lọc được "vị trí nào tốn tiền mà 0 đơn"; phải quyết dựa trên **mức độ liên quan** (app/site có hợp đối tượng học tiếng Nhật không) + impressions cao.
- Vị trí ít hoạt động bị gộp vào dòng **"Total: other"** để bảo mật — nên tổng trong báo cáo này thường nhỏ hơn tổng thật. Bình thường.

👉 **Tải file này xong gửi lại cho em (Claude)** — em lọc ra danh sách app/web/kênh nên chặn để anh chỉ việc copy-paste ở Phần B.

---

## PHẦN B — Loại trừ vị trí ở cấp tài khoản ⭐ (đòn bẩy mạnh nhất)

> Tính năng mới (triển khai 14/01/2026). Chặn 1 lần ở cấp tài khoản → tự áp cho **tất cả** campaign, không cần set lại từng cái.

**Đường đi (cách khuyến nghị):**
1. Menu **Tools** (Công cụ) → **Content Suitability** (Mức độ phù hợp nội dung) → **Advanced Settings** → **Excluded Placements** (Vị trí bị loại trừ).
   - *(Cách 2: icon **Campaigns** → dropdown **Audiences, keywords, and content** → **Content** → tab **Exclusions** → **Edit exclusions** → chọn cấp **Account**.)*
2. Chọn **loại** muốn chặn: **YouTube Channels / YouTube Videos / Websites / Apps / App Categories**.
3. Nhập từng cái, hoặc bấm **Enter multiple placements** để **dán cả danh sách** một lần (đây là chỗ paste list em gửi).
4. Lưu.

**Mẹo dùng hiệu quả:**
- **Chặn cả nhóm app bằng App Categories** = đòn mạnh nhất cho App Campaign. Ví dụ install từ **Games** thường chất lượng kém (trẻ em bấm nhầm) → chặn category "Games" cắt được rất nhiều Display rác chỉ bằng 1 thao tác.
- Với website: **bỏ "www."** khi nhập để chặn luôn cả trang con (chặn `example.com` sẽ tự chặn `store.example.com`, `example.com/abc`...).
- Hiệu lực sau **~12 giờ**. Tối đa 20,000 vị trí/lần, 65,000 vị trí/tài khoản.

**Quy tắc quyết định nên chặn cái gì** (vì chỉ có impressions):
- ✅ Chặn: app game/trẻ em, app giải trí không liên quan, web nội dung rác/clickbait, kênh YouTube thiếu nhi — có impressions cao.
- ✅ Chặn cả category **Games** ở TW/JP nếu thấy nhiều app game trong báo cáo.
- ❌ Đừng chặn: app/web liên quan học tập, từ điển, tin tức Nhật, kênh dạy tiếng — đó là đúng đối tượng.

---

## PHẦN C — Tinh chỉnh Target CPI (cho TW + JP)

> Nguyên lý: **Target CPI thấp** ép Google đi mua chỗ rẻ (Display nhiều hơn). **Nâng Target CPI** kéo Google về Search/YouTube chất lượng hơn. Đây là cách hạ tỉ trọng Display mà không phá creative.

**Đường đi:**
1. Vào campaign cần chỉnh (vd `TW_MA_Trungdt_T4`) → **Settings** (Cài đặt) → mục **Bidding** (Đặt giá thầu).
2. Xem **Target CPA / Target CPI** hiện tại.
3. **Nâng nhẹ +10% đến +15%**, lưu.

**Quy tắc an toàn (bắt buộc):**
- Đổi **từ từ**, mỗi lần tối đa ±15%. Đổi sốc làm Google "học lại" từ đầu, tụt hiệu suất 1-2 tuần.
- Sau khi đổi, **chờ ít nhất 1-2 tuần** rồi mới đánh giá — đừng chỉnh lại liên tục.
- Theo dõi: tỉ trọng Display có giảm không + tổng số đơn có giữ được không. Nếu số đơn tụt mạnh → trả lại mức cũ.

---

## PHẦN D — US: thêm video để đẩy YouTube

> Ở US, YouTube CPI (8,902) đang **rẻ hơn cả Search** (11,702). Cho Google thêm video chất lượng → nó tự dồn tiền sang YouTube.

**Đường đi:**
1. Vào campaign `US_MA_Trungdt_Install_1/4` → tab **Assets** (Tài sản) → **+ Add** → **Videos**.
2. Dán link **YouTube** của video quảng cáo (video phải up sẵn lên kênh YouTube).
3. Nên có video ở **nhiều tỉ lệ**: ngang (16:9), dọc (9:16), vuông (1:1) → phủ được nhiều vị trí.

*Nếu chưa có video sẵn:* báo em + team Design để lên brief sản xuất (em phối hợp skill designer).

---

## PHẦN E — Search Partners & web đối tác

- Trong tài khoản, **Search Partners** chiếm <1% ngân sách nhưng gần như **0 conversion** (ví dụ TW: 0 đơn) → phần kém nhất.
- App Campaign không có nút tắt riêng Search Partners. Cách xử lý: nếu trong báo cáo Phần A thấy **web đối tác cụ thể** ngốn hiển thị mà không liên quan → chặn nó ở **Phần B** (loại Websites).
- Lưu ý lịch Google: từ **10/02/2026**, dạng "Parked Domains" trong Search Partner Network bị Google gỡ → phần rác này sẽ tự giảm.

---

## 3. Trình tự thực hiện đề xuất

| Bước | Việc | Ai làm | Khi nào đo lại |
|------|------|--------|----------------|
| 1 | Tải báo cáo placement (Phần A) cho TW, JP, US | UA (Trung) | — |
| 2 | Gửi file cho em → em lọc danh sách chặn | Claude | — |
| 3 | Dán danh sách vào Excluded Placements + chặn category Games nếu cần (Phần B) | UA | sau 12h–3 ngày |
| 4 | Nâng Target CPI TW + JP +10-15% (Phần C) | UA | sau 1–2 tuần |
| 5 | Thêm video cho US (Phần D) | UA + Design | sau 1–2 tuần |
| 6 | Đo lại tỉ trọng network + CPI + tổng đơn | Claude | hằng tuần |

**Cách đo lại:** báo em "kiểm tra phân phối network Google Ads" — em kéo số mới và so trước/sau.

---

## 4. Việc em (Claude) làm được & không làm được

- ✅ **Làm được:** kéo & phân tích số phân phối network theo thị trường, lọc danh sách vị trí cần chặn từ file anh export, theo dõi trước/sau, kiểm tra lịch sử thay đổi bid.
- ❌ **Không làm được:** áp đổi trực tiếp trong tài khoản (quyền của em là **chỉ đọc**) + báo cáo placement chi tiết chỉ xem được trong giao diện (API không trả). → Các bước "bấm" trong tài liệu này cần người trong team thao tác.

---

**Nguồn tham khảo Google Ads Help:**
- [Find or create placement reports for App campaigns](https://support.google.com/google-ads/answer/9141542?hl=en)
- [Exclude placements at account level](https://support.google.com/google-ads/answer/7331110?hl=en-GB)
- [About App campaign network distribution](https://support.google.com/google-ads/answer/15400292?hl=en)
- [About assets and ads in App campaigns](https://support.google.com/google-ads/answer/6357595?hl=en)
