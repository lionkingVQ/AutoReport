# Đánh giá tự động hóa — File điều hành campaign "Sống tốt ở Nhật"

> **Report Date:** 24/07/2026
> **Period phân tích:** Campaign 15/07 – 31/08/2026 (file `[Mazii] Campaign Sống tốt ở Nhật_0726`)
> **Scope:** 24 sheet của file điều hành campaign; trọng tâm KPI Tracking + các sheet Tracking + Báo cáo vận hành (khả năng tự động điền/tổng hợp)
> **Nguồn:** Google Sheet `1U43nTHeYWiH4rz82DfHLs2Bn_79Sj0KBLmtUZveS1k4` (đọc toàn bộ 24 sheet)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Leader MKT (Claude hỗ trợ)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Loại:** Feasibility assessment (tự động hóa) — chưa build, chờ chốt tier ưu tiên

---

## 0. TL;DR

- File có **3 tầng dữ liệu**: **Tracking (từng post/KOL)** → **KPI Tracking (lưới daily, ĐÃ có công thức)** → **Báo cáo vận hành (snapshot theo kỳ)**. 17 sheet còn lại là kế hoạch / nghiên cứu / nháp.
- **Tin tốt:** tầng tính toán (Me/Re, ARPPU, CR, %, và cột "Thực đạt" = SUM daily) trong **KPI Tracking đã là công thức sẵn** — chỉ đang `#DIV/0!`/`#REF!` vì **chưa có số nguồn**. Nghĩa là tự động hóa **không phải dựng lại công thức**, chỉ cần **bơm số thô vào đúng ô daily** rồi mọi thứ tự chảy lên.
- **Nhóm kéo được tự động NGAY (công cụ đã có sẵn):** RE, Số đơn (Power BI) · Active users + màn tính năng (GA4) · Reach/tương tác/chi phí **ads** (Meta/TikTok/Google/ASA). → khoảng **40% số ô cần điền hàng ngày**.
- **Nút thắt lớn nhất:** chỉ số **organic** của bài Owned/Booking/Seeding (reach/engagement từng post FB Page, IG, TikTok KOL). Bộ MCP hiện có chỉ phủ **ads (trả phí)**, **chưa** phủ **post organic** → cần **1 connector Graph API mới (Codex build) + token trang/IG** (phải xin quyền).
- **Việc làm được ngay, không cần data ngoài:** vá `#REF!`, công thức `Total Engagement = tổng breakdown`, `Reach/post`, nối `Báo cáo vận hành` bằng công thức tham chiếu, quy đổi rate USD/JPY→VND, tô Gantt Checklist. Và bắt đầu **điền tay-hỗ-trợ kỳ 21–24/07** từ nguồn kéo được.

---

## 1. Kiến trúc dữ liệu (đường đi của số)

```
TẦNG 1 — NGUỒN (mỗi dòng 1 item, người log + số đo)
  Tracking VN/EN/ID _Owned      (bài trên kênh sở hữu: FB Page VN, IG EN/ID)
  Tracking VN/EN/ID _Seeding    (bài seeding: Group/Threads/Reddit/cộng đồng mazii.net)
  VN_Booking / EN_Booking       (kết quả từng KOL: View/EGM/Order)
        │  (đếm post + cộng reach/engagement + view KOL)
        ▼
TẦNG 2 — TỔNG HỢP (KPI Tracking) — LƯỚI metric × ngày × thị trường × phase
  Dòng = metric (6 nhóm: Kinh doanh / Marketing / Truyền thông / In-app / Digital / CSKH)
  Cột  = ngày (21/07–21/08) theo phase (Teasing/Booming/Sustain), + cụm "Kế hoạch | Thực đạt | %"
  → ĐÃ có công thức: Thực đạt = SUM(daily); Me/Re, ARPPU, CR, %, CPI = tỉ lệ/thương
        │  (rút số kỳ)
        ▼
TẦNG 3 — BÁO CÁO (Báo cáo vận hành) — snapshot "BÁO CÁO SỐ" theo từng kỳ
  Nhãn dọc (Kinh doanh / Marketing / Truyền thông) × cột = mỗi kỳ (vd 21–24/07)
```

**Song song 3 tầng trên là các sheet KHÔNG chảy số:**
- **Kế hoạch/execution:** Master Plan, Checklist, Order Banner, Kế hoạch design, Plan EN_Seeding, Plan IND_Owned, PFM (email/noti).
- **Ideation:** Idea, Idea game In-app, Nháp.
- **Nghiên cứu/tham khảo:** Persona story, TA Research, Knowledge base, Something (user-voice scratch).

---

## 2. Bản đồ 24 sheet

| # | Sheet | Vai trò | Tình trạng điền | Tự động hóa |
|---|-------|---------|-----------------|-------------|
| 1 | **KPI Tracking** | Tổng hợp (hub) | Kế hoạch có; thực đạt campaign hiện tại **trống** | **Cao** (bơm số thô, công thức có sẵn) |
| 2 | **Báo cáo vận hành** | Báo cáo | **Trống** (mới có khung VN, kỳ "21–24/" gõ dở) | **Cao** (nối công thức về KPI Tracking) |
| 3 | Tracking VN_Owned | Nguồn (FB Page Mazii VN) | Metadata 3 bài; **6 cột chỉ số trống** | Trung bình (Graph API organic) |
| 4 | Tracking VN_Seeding | Nguồn (Group/Threads/Reddit) | 5 bài; chỉ số trống | Thấp–TB (đa nền tảng) |
| 5 | Tracking EN_Owned | Nguồn (Instagram) | 4 bài caption+link; chỉ số trống | Trung bình (IG Graph) |
| 6 | Tracking EN_Seeding | Nguồn (Reddit 100%) | 15 bài; chỉ số trống | Thấp–TB (Reddit) |
| 7 | Tracking ID_Owned | Nguồn (FB/IG ID) | Gần trống | Trung bình |
| 8 | Tracking ID_Seeding | Nguồn (Group ID) | 15 câu hỏi; chỉ số trống | Thấp (Group) |
| 9 | VN_Booking | Nguồn (KOL VN) | ~19 KOL; **kết quả trống** (bài lên từ 24/07) | Trung bình |
| 10 | EN_Booking | Nguồn (KOL EN) | ~21 KOL; chưa gán code; kết quả trống | Trung bình |
| 11 | Master Plan | Kế hoạch | Định tính đầy, số target 1 phần | Cao (nối actual vào) |
| 12 | Checklist | Execution | Phase 1 xong, 2 mixed, 3–4 chưa | TB (Gantt tự tô) |
| 13 | Order Banner | Brief creative | Đầy | Thấp (formula tên file) |
| 14 | Kế hoạch design | Lịch sản xuất | 1 phần | Thấp (đồng bộ Calendar) |
| 15 | Plan EN_Seeding | Kế hoạch seeding | Đầy (15 bài) | Thấp (chưa cột đo) |
| 16 | Plan IND_Owned | Lịch content IG ID | 1 phần (18 post) | Thấp (chưa cột đo) |
| 17 | PFM | Kế hoạch email/noti | 1 phần | TB (kéo open rate) |
| 18 | Idea / Idea game In-app | Ideation | 1 phần | Không (sáng tạo) |
| 19 | Persona story / TA Research / Knowledge base | Nghiên cứu | Đầy | Không |
| 20 | Something / Nháp | Nháp | 1 phần | Không |

---

## 3. Phân tích tự động hóa theo tầng

### 3.1 KPI Tracking — trái tim, và là nơi ROI cao nhất

**Cấu trúc:** 210 cột × ~55 dòng metric thực. Metric ở cột A theo 6 nhóm; cột daily 21/07–21/08 lặp cho **JP → VN → EN → ID → TW → Others**, mỗi thị trường có cụm "Kế hoạch | Thực đạt | %" đứng trước dải ngày.

**Điều quan trọng:** phần "Thực đạt" và mọi tỉ lệ **đã là công thức**. `#DIV/0!` chỉ vì mẫu số trống; `#REF!` ở *Tổng traffic*/*Tổng EGM* là **công thức gãy cần vá**. → Tự động hóa = **điền các dòng SỐ THÔ**, không phải dựng công thức.

**Phân loại nguồn của các dòng số thô cần điền hàng ngày:**

| Nhóm dòng | Nguồn kéo | Công cụ đã có? | Feasibility |
|-----------|-----------|----------------|-------------|
| RE (IAP+Pur), Số đơn → (ARPPU, CR tự tính) | Power BI BusMetrics (project Mazii, per-market) | ✅ `powerbi_pull.py` | **Cao** |
| Active users, StudyScr/MyNoteScr/ComScr, AU tính năng, tần suất | GA4 (BigQuery) | ✅ `ga4_bq_query.py` | **Cao** (ask-first chi phí BQ; cần map tính năng→event) |
| ME ads, Reach ads, Tương tác ads (+ bản Sale) | Meta/TikTok/Google/ASA | ✅ MCP meta-ads, tiktok-ads; `google_ads_pull.py`, `asa_pull.py` | **Cao** |
| Owned Reach & EGM | Rút từ Tracking Owned (organic) | ⚠️ cần connector mới | Trung bình |
| Booking View & Engage | Rút từ VN/EN_Booking (post KOL) | ⚠️ scrape public | Trung bình |
| Noti, Noti open | Firebase FCM / GA4 | ⚠️ cần quyền FCM (Product) | Trung bình |
| Seeding Reach & EGM | Group/Reddit/Threads/mazii.net | ✗ phân tán/không public | **Thấp** |
| CSKH (tổng đơn, đơn thành công) | Team CSKH | ✗ người nhập | Thủ công |
| ME truyền thông, Booking chi phí, Số post | Team nhập / rút từ Booking, Tracking | phần tự đếm được | TB |

> Chỉ riêng **3 dòng đầu (Power BI + GA4 + Ads)** đã tự động hóa được ~40% khối lượng nhập tay hàng ngày, và tất cả đều dùng công cụ **đã có sẵn**.

### 3.2 Các sheet Tracking — nút thắt "chỉ số organic"

Cả 6 sheet Tracking cùng khuôn: `Content | Creation Date | Time to check | (Platform) | Link to Post | Total Reach | Total Engagement | Like | Comment | Share | Save`. **Toàn bộ cột chỉ số đang trống** — quy trình là "đăng xong, 3 ngày sau (`Time to check` = ngày đăng +3, đã là công thức) vào đo tay".

Đây là phần **tốn công tay nhất** và cũng là phần **khó tự động nhất**, vì:

- Bộ MCP hiện có (`meta-ads`, `tiktok-ads`) phục vụ **quảng cáo trả phí**, **không** trả insight **bài organic** trên Page/IG.
- Để kéo organic cần **connector Meta Graph API mới** + **token trang / tài khoản IG business** (chưa có trong repo) → **Codex build + xin quyền**.

**Khả thi theo kênh:**

| Kênh | Sheet | Kéo được gì | Feasibility | Chặn |
|------|-------|-------------|-------------|------|
| FB Page "Mazii VN" | VN_Owned | Reach, reactions, comment, share | Trung bình | Cần Page token + resolve link `share/p/...`→post id |
| Instagram (EN, ID) | EN/ID_Owned | Reach, like, comment, share, save | Trung bình | Cần IG business account + media id |
| Threads | VN_Seeding | like/comment/repost | Trung bình | Threads API + token |
| Reddit | EN/VN_Seeding | upvote + comment (KHÔNG reach/save) | Thấp–TB | Reddit JSON/PullPush (đã có tiền lệ `research_voice_extract.py`) |
| FB Group / mazii.net QA | ID/VN_Seeding | rất hạn chế | **Thấp** | API group giới hạn / backend nội bộ (Product) |

**Làm được ngay không cần data ngoài (in-sheet formula):**
- `Total Engagement = Like + Comment + Share + Save` (nếu định nghĩa engagement = tổng breakdown).
- Bọc `Time to check` bằng `IF(Creation trống → "")` để **hết artifact `02/01/1900`**.

### 3.3 Booking VN/EN — kết quả KOL

- **View / EGM:** kéo public qua `Link air` (post id TikTok/YT/IG/FB). EN_Booking đã có sẵn nhiều URL kênh → map dễ hơn VN. Feasibility **trung bình**.
- **Order (đơn qua code):** export đơn/redemption khớp promo `Code` từ hệ thống order / Power BI, join theo cột Code. VN đã có code (PBT50, HANH50…) → **TB**; EN **chưa gán code** → phải gán trước.
- **FL (follower):** scrape profile public theo handle → **TB**.
- **Rate/báo giá:** EN ghi lẫn USD/JPY dạng text → **formula quy đổi VND** dùng `fx_rate.py` (đã có). Feasibility **cao**.

### 3.4 Báo cáo vận hành — chỉ cần "nối dây"

Hiện là khung trống, mới dựng block **VN** (thiếu EN/ID), kỳ "21–24/" gõ dở, **chưa có tham chiếu nào**. Khuyến nghị: **wiring bằng công thức** trỏ thẳng sang KPI Tracking (RE/Orders/Active users/AU/tần suất/Post/Reach), `Reach/post = Reach/Post`. Khi KPI Tracking được bơm số → Báo cáo vận hành **tự đầy**. Feasibility **cao**, thuần in-sheet.

---

## 4. Lộ trình tự động hóa (4 tier)

### Tier 0 — Vá & nối công thức trong sheet (0 phụ thuộc ngoài, làm ngay)
- Vá `#REF!` ở *Tổng traffic* / *Tổng EGM* (KPI Tracking).
- `Total Engagement = SUM(Like..Save)` ở 6 sheet Tracking.
- `Time to check` bọc `IF` (hết `02/01/1900`).
- `Reach/post` + wiring `Báo cáo vận hành` → KPI Tracking; thêm block EN/ID.
- Quy đổi rate EN_Booking → VND; tên file Order Banner bằng `CONCAT`; Gantt Checklist tô tự động (conditional formatting).
- **Người làm:** Claude (trực tiếp trên sheet). **Rủi ro:** thấp, reversible.

### Tier 1 — Auto-pull từ nền tảng ĐÃ có công cụ (ROI cao nhất)
- **RE, Số đơn** ← Power BI · **Active users + màn tính năng + tần suất** ← GA4 · **Reach/tương tác/chi phí ads** ← Meta/TikTok/Google/ASA.
- Cơ chế: 1 script chạy theo ngày × thị trường → **ghi thẳng vào ô daily KPI Tracking** (dùng `sheets_write`/gspread). Công thức tầng trên tự chảy.
- **Người build:** Codex (script bền, Claude-runnable). **Chặn:** GA4 tốn tiền → ask-first; cần map tính năng (Tra cứu/Dịch/Sổ tay) ↔ tên event GA4.

### Tier 2 — Connector organic social (nút thắt, giá trị lớn nhưng cần quyền)
- Meta Graph API cho **FB Page (VN) + IG (EN/ID)** → tự điền cột chỉ số 6 sheet Tracking, match theo `Link to Post`.
- **Người build:** Codex. **Chặn cứng:** cần **Page access token / IG business account** (LuongTD hoặc Product cấp) — nằm ngoài tầm tool hiện tại.

### Tier 3 — Booking results
- View/EGM KOL (scrape public theo `Link air`) · Order (join Power BI theo Code) · refresh FL.
- **Người build:** Codex. **Chặn:** EN chưa gán Code; scrape phụ thuộc nền tảng.

### Tier 4 — Giữ thủ công (không đáng/không thể tự động)
- Seeding reach (Reddit/Group/Threads/mazii.net community) · Noti/Banner (cần quyền FCM từ Product) · trạng thái task · toàn bộ nội dung kế hoạch/nghiên cứu/ideation.

---

## 5. Làm được NGAY

1. **Tier 0** (vá + nối công thức) — Claude làm trực tiếp, ~15–20 phút.
2. **Điền hỗ trợ kỳ 21–24/07** (đúng kỳ báo cáo đang mở): kéo RE/Số đơn (Power BI) + Active users (GA4) + reach/chi phí ads (Meta/TikTok/Google/ASA) cho các thị trường → bơm vào KPI Tracking → nghiệm ra Báo cáo vận hành. Các bài Owned đã qua "time to check" (15/07, 21/07) đo tay-hỗ-trợ trong lúc chờ Tier 2.

---

## 6. Cần từ người khác (chặn thật, ngoài tầm tool)

- **Token FB Page + tài khoản IG business** → mở khóa Tier 2 (organic reach/engagement) — đây là phần tốn tay nhất hiện nay.
- **Quyền FCM analytics** (role từ Product/DucND) → Noti/Noti open.
- **Gán promo Code cho KOL EN** → mở khóa Order tracking bản EN.

---

## 7. Cảnh báo dữ liệu (flag — chưa tự sửa, chờ anh quyết)

1. **KPI Tracking:** *Tổng traffic* / *Tổng EGM* đang `#REF!` (công thức gãy) — cần vá tham chiếu.
2. **KPI Tracking:** khối **TW/Others** dùng ngày placeholder **05/01–20/01** (nghi sót template cũ, không khớp lịch campaign 07–08).
3. **Tracking ID_Seeding:** 15 câu seeding đang viết **tiếng Việt** dù gắn nhãn thị trường Indonesia (nghi chưa localize) — *ghi nhận, không kết luận*.
4. **Checklist:** dải ngày header lẫn 2 nhóm (tháng 1 vs tháng 7) và mục "4. Phase Sustain" nhưng sub đánh số "3.1/3.2" (lệch số).
5. **EN_Booking:** rate để lẫn USD/JPY dạng text → chưa so sánh/tính tổng được cho tới khi chuẩn hóa.

*(Theo nguyên tắc Surgical Edits: các mục trên chỉ flag; chỉ sửa khi anh yêu cầu.)*
