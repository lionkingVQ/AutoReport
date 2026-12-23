# BÁO CÁO UA HEALTH REVIEW — iOS (JP / VN / TW) — 90 ngày gần nhất (Q2/2026)

**Ngày báo cáo:** 2026-07-09
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** UA Leader (Mode 1 — UA Health Review)
**Platform scope:** iOS only (không mix Android)
**Period so sánh:** Current = Q2/2026 (01/04–30/06, 91 ngày) | PoP = Q1/2026 (01/01–31/03, 90 ngày) | YoY = Q2/2025 (01/04–30/06, 91 ngày)
**Nguồn dữ liệu:** Business Metrics iOS (MMP, Q1 daily + Q2 monthly), ASA campaign daily (Apple Ads API, USD), Meta/TikTok spine (VND), Google Ads API (iOS split qua device map), ASO iOS funnel App Store Connect (organic-only, API), Sensor Tower keyword ranking iOS. Tất cả kéo mới 09/07/2026.
**Scope:** UA iOS only (User + Cost Ads), 3 market JP/VN/TW. Loại Android, loại Web. Không phân tích Re/Net Profit/Me-Re (thuộc Leader MKT) — chỉ nêu ME Ads Install + CPI blended.

---

## 0. Vì sao "90 ngày" = Q2/2026 + caveat data (đọc trước)

- **Cửa sổ:** "90 ngày gần nhất" được chuẩn hoá về **Q2/2026 (01/04–30/06)** — block 91 ngày gần nhất có **đủ dữ liệu đồng bộ cả 5 nguồn**. Lý do: Business Metrics từ ~T6/2026 chuyển sang xuất **theo tháng** (không còn daily), nên không cắt được cửa sổ trượt 10/04–09/07 cho split User Ads/Organic. PoP = Q1/2026, YoY = Q2/2025 để loại seasonality.
- **Paid daily** đã kéo tới 08/07; không thấy đảo chiều momentum nào ở 08 ngày đầu T7 → dùng Q2 làm đại diện là hợp lý.
- **Caveat bắt buộc khi đọc số:**
  1. **BM (MMP) = nguồn chuẩn cho volume + CPI blended.** Số install theo từng kênh (ASA/Meta/TikTok) là **platform tự báo (self-reported)** → **phồng so với MMP**, rõ nhất ở Meta TW Q2 (tổng install self-report các kênh > BM User Ads +62%). ⇒ **Channel install chỉ dùng để đọc CƠ CẤU/xu hướng, không dùng làm số tuyệt đối.** CPI blended lấy từ BM.
  2. **ASA spend = USD** (giữ nguyên gốc). Quy đổi tham chiếu ~24.700 VND/USD chỉ để đối chiếu, không dùng cho kết luận.
  3. **ASO organic funnel** = subset "App Store discovery" (StoreSearch/Browse/AppReferrer/WebReferrer), **organic-only** (không gồm ASA). Luôn thấp hơn BM User Organic (phần Institutional/Direct/Unavailable không nằm trong funnel). Snapshot Apple **giới hạn tới 23/06/2026** → cửa sổ ASO YoY đã cắt **cả 2 năm về 01/04–23/06** để so công bằng.
  4. **Google Ads trên iOS ≈ 0** (Google UAC chạy chủ yếu Android) → Google gần như ngoài scope iOS; chỉ còn dấu vết campaign YouTube tagged-iOS ở kỳ trước.
  5. **BM Q2/2026 = dữ liệu tháng** (format mới), khác Q1 daily. Q1 & 2025 reconcile ~100% với channel; **Q2 lệch +12%~+62%** — quy phần lớn cho self-report (điểm 1), nhưng **anomaly "chỉ lệch ở kỳ đổi format" chưa giải thích trọn** → có thể lẫn thay đổi attribution/format (xem §2.0-B). Monthly Q2 cũng làm institutional spike vô hình (không anomaly-scan daily được).

---

## 1. Bảng số tổng (Headline Metrics)

### 1.1 Volume & cấu trúc acquisition (BM iOS — MMP)

| Market | Metric | Current (Q2/26) | Δ PoP | Δ YoY | Trọng số Δ YoY User Tổng |
|---|---|---:|---:|---:|---:|
| **JP** | User Tổng | 30.160 | −21% | −20% | 20,5% |
| | User Ads | 18.617 | +1% | +10% | |
| | User Organic | 11.543 | −41% | −44% | |
| | Organic Share | 38,3% | −13,5 ppt | −16,7 ppt | |
| **VN** | User Tổng | 32.133 | −17% | −39% | 55,5% |
| | User Ads | 11.152 | +6% | −40% | |
| | User Organic | 20.981 | −25% | −38% | |
| | Organic Share | 65,3% | −7,3 ppt | +0,9 ppt | |
| **TW** | User Tổng | 8.988 | −28% | −49% | 24,0% |
| | User Ads | 5.356 | −23% | −44% | |
| | User Organic | 3.632 | −33% | −56% | |
| | Organic Share | 40,4% | −3,6 ppt | −5,8 ppt | |

*User Tổng iOS 3 market giảm YoY ở cả 3; VN đóng góp 55,5% mức giảm tuyệt đối (−20.179 users). Điểm chung: **organic giảm sâu hơn paid** ở mọi market.*

### 1.2 Chi phí paid (BM iOS — MMP, VND)

| Market | ME Ads Install (Q2/26) | Δ PoP | Δ YoY | Blended CPI (VND) | Δ PoP | Δ YoY |
|---|---:|---:|---:|---:|---:|---:|
| **JP** | 203,4 tr | +16% | +41% | 10.923 | +15% | +28% |
| **VN** | 27,4 tr | +4% | −62% | 2.454 | −2% | −36% |
| **TW** | 75,5 tr | −16% | −45% | 14.093 | +9% | −3% |

*CPI đọc theo trend nội-market (không so cross-market — CPM mỗi thị trường khác nhau). JP: CPI tăng + chi tăng. VN: CPI rẻ đi + cắt chi mạnh. TW: CPI đứng nhưng absolute cao nhất + cắt chi.*

### 1.3 Funnel organic App Store (ASO iOS, organic-only, cửa sổ 01/04–23/06 cả 2 năm)

> **Lưu ý đo lường (đã verify):** KHÔNG dùng tỷ lệ *install/PPV* và *PPV-rate tổng* làm chỉ số funnel — cả hai bị méo: (a) Apple đếm install redownload không kèm PPV → install/PPV có thể >100% (JP 2025 = 94,7% là số ảo); (b) AppReferrer mang PPV nhưng ~0 impression → thổi phồng PPV-rate tổng; (c) TW: đổi category 26/03/2026 bơm Browse impression rác (82% impr, chỉ 21 install) → PPV-rate tổng TW sụt là artifact. Dưới đây dùng chỉ số **sạch**: install/impression tổng, StoreSearch impression (demand proxy, ranks ổn định), AppReferrer (social spillover proxy).

| Market | Organic install (funnel) | Δ YoY | Install/Impression | Δ YoY | StoreSearch impression | Δ YoY | AppReferrer (social) install | Δ YoY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **JP** | 10.821 | −23% | 1,32% | −43% | 384.100 | +40% | ≈0 (nguồn nhỏ ở JP) | — |
| **VN** | 12.756 | −42% | 2,52% | −40% | 201.689 | −24% | 71 (PPV −81%) | −96% |
| **TW** | 3.323 | −64% | 0,98%* | — | 60.149 | −6% | 2.160 | −59% |

*\*TW install/impression tổng méo vì Browse rác — chỉ số sạch của TW là **StoreSearch PPV-rate 5,95%→3,12%** và StoreSearch install −70% (impression chỉ −6%).*

**Keyword ranking ổn định/cải thiện cả 3 market** (brand "mazii" #1; VN generic thậm chí lên hạng: median rank 4→3, số kw top-3 tăng 19→41) → organic giảm **KHÔNG do mất visibility/ranking**. Ba cơ chế thật (theo market):
- **Demand-side (search volume) giảm:** VN StoreSearch impression −24% dù rank cải thiện; TW StoreSearch impression phẳng nhưng PPV/install rơi.
- **Conversion-per-impression giảm (JP):** impression +40% nhưng install/impression −43% → hiển thị nhiều hơn nhưng chuyển đổi kém hơn.
- **Earned/social spillover (AppReferrer) sụp:** kênh organic từ app khác/social — VN install −96%, TW −59% (TW: AppReferrer = 65% organic iOS, chiếm ~53% mức giảm). Đây là tín hiệu **Social→Organic**, cross-dept.

### 1.4 Cơ cấu paid channel (self-reported — chỉ đọc cơ cấu, xem Caveat §0)

| Market | ASA (installs / spend) | ASA Brand share | Meta (installs / spend) | TikTok | Google iOS |
|---|---|---:|---|---|---|
| **JP** | 20.147 / $8.212 | 59% installs (Brand CPI $0,23) | 734 / 8,4 tr VND | 0 | ≈0 |
| **VN** | 12.321 / $1.036 | 75% installs (Brand CPI $0,05) | 508 / 5,4 tr VND | 104 (2025: 3.119) | ≈0 |
| **TW** | 3.283 / $1.377 | 52% installs (Brand CPI $0,16) | 5.406* / 48,6 tr VND | — (không chạy TW) | 0 (2025: 22 tr) |

*\*Meta TW self-report 5.406 installs vượt cả BM User Ads TW (5.356) → phồng attribution, số MMP thực thấp hơn nhiều. ASA-Brand chiếm tỷ trọng install rất cao ở cả 3 (JP 59%, VN 75%, TW 52%) — đây là **defense/re-capture**, không phải acquisition mới.*

---

## 2. Executive Summary — per Market

> **Trạng thái phân tích (đọc trước §2):** Đây là **chẩn đoán mức GIẢ THUYẾT**, chưa phải kết luận cứng. Số liệu (§1) đã đối chiếu extraction 3 market + reconcile — **đáng tin ở tầng SỐ**. Nhưng **chuỗi nhân quả (WHY) chưa được test cứng** (chưa chạy incrementality/kill-switch, chưa verify comparability của split Ads/Organic qua YoY, chưa loại các giả thuyết cạnh tranh ở §2.0). Mọi root-cause dưới đây ở tier 🟡 Likely / ⚠️ Assumption; hành động tương ứng là **verify-step (reversible)**, KHÔNG phải cắt chi vĩnh viễn.

**Quan sát trung tính (fact, không nhãn):**
- User Tổng iOS Q2/26 giảm **YoY** cả 3: JP −20%, VN −39%, TW −49%; và giảm dần theo tháng trong quý (T6 thấp nhất). YoY khử seasonality nhưng **KHÔNG khử** phần do **chủ động cắt chi paid** (VN ME −62%, TW ME −45%, Google iOS→0) — cần tách "intended (cắt) vs unintended (erosion)" trước khi gọi tên.
- Quan hệ organic-vs-paid **khác nhau theo market** (không đồng nhất): JP organic −44% trong khi paid +10%; **VN paid −40% ≈ organic −38%** (giảm ngang nhau, phần lớn là cắt paid chủ động); TW organic −56% sâu hơn paid −44%.
- Keyword ranking ổn định/cải thiện (brand #1; VN generic lên hạng) → mức giảm **không đến từ rớt hạng** những keyword đang track. (Chưa loại long-tail rơi khỏi tracking.)

### 2.0 Giả thuyết cạnh tranh CHƯA loại trừ (bắt buộc verify trước khi kết luận nguyên nhân)

> **🔎 PHÁT HIỆN DẪN DẮT (bổ sung 09/07 — có bằng chứng review iOS):** Phân tích review App Store 3 market cho thấy **cú regression sản phẩm quanh bản ~v6.8.0 (cuối 2025 → lặp ở T4/2026)** là ứng viên nguyên nhân CHUNG mạnh nhất, và **AI substitution được user nói thẳng**. Cả hai có thể giải thích ĐỒNG THỜI 3 "cơ chế organic" ở §2/§3 → **phần lớn vấn đề organic có gốc PRODUCT/Monetization, không phải UA/ASO/Social execution.** Bằng chứng (nguyên văn, có ngày):
> - **Mất dịch câu/đoạn** (cả 3 market): JP "không dịch được cả câu/đoạn" (cụm 18–20/01), "tra câu dài không được" (01/04); VN "cập nhật 6.8.0… tra câu dài cũng không được" (01/04); TW "越改越差，句子沒辦法翻譯" (19/01).
> - **UI redesign khó dùng** (chữ nhỏ, rối, "cải lùi") — nhiều review JP/VN + "UI design tệ, padding thừa" (VN 31/03). **OCR lỗi** (JP 26/06, VN 25/05). **Crash** (VN "vẽ kanji là crash" 03/04; TW "iOS一直閃退").
> - **Ép gói AI + quảng cáo cho cả user đã trả tiền** → mất niềm tin; TW billing/login lỗi nặng ("終身版不能登入", "charge me twice", "退款退不掉").
> - **AI substitution — user nói thẳng**: JP "dùng ChatGPT nha… khi nhiều app AI xuất hiện, Mazii không còn cần thiết"; TW "不如直接問ChatGPT 還比你們正確 且免費".
> ⇒ **UA/ASO/Social action (§2/§3) chỉ nên chạy SAU khi Product xác nhận/loại regression.**

Cả 3 market cùng giảm organic đồng thời 2025→2026 ⇒ theo Occam, ưu tiên **nguyên nhân chung** (F, A) trước khi kết luận 3 cơ chế riêng lẻ:

| # | Giả thuyết | Trạng thái | Nếu đúng → route |
|---|---|---|---|
| **F** | **Product regression v6.8.0** (mất dịch câu/OCR, UI khó dùng, crash, ép AI/ads) | **XÁC NHẬN qualitative** (review 3 market) — NHƯNG **rating tổng KHÔNG sụp** (Android cumulative ổn định 30d: JP 4,04→4,10, VN 4,41→4,39, TW 4,38→4,36; iOS agg 4,08). Là **dissatisfaction vocal + trust erosion nhóm trả phí**, không phải rating collapse | **Product/QA + Monetization**: fix regression + xem lại AI-gate/ads cho user trả phí. UA không đảo được |
| **A** | **AI substitution** (ChatGPT/Gemini thay app từ điển) | **Corroborated** (user nói thẳng JP+TW) | **Product/Strategy**: định vị + AI feature. So download/search-volume toàn category (Sensor Tower) đo mức macro |
| B | Attribution/format reclassify (MMP/SKAN/ASA self-attribute; BM daily→monthly Q2) | ⚠️ Chưa loại | "organic −44%/paid +10%" JP có thể relabel cơ học → pull config attribution 2 kỳ; BM Q2 daily |
| C | Cross-promo Migii/eUp dừng (AppReferrer = "từ app khác") | ⚠️ Chưa loại | Fix = bật lại placement → verify AppReferrer breakdown (ASC) + lịch cross-promo |
| D | Mean-reversion (base 2025 Q2 = đỉnh?) | ⚠️ Chưa loại | −44%/−56% có thể phóng đại → thêm ≥2 điểm YoY / baseline nhiều năm |
| E | Platform-shift sang Android (iOS-only scope) | ⚠️ Chưa loại | Pull install Android cùng kỳ, so tổng iOS+Android |

**Kill Question (Sếp cần trả lời trước khi hành động ngân sách):** *Trước khi gọi "organic −44% JP / −38% VN là suy giảm thật: (a) đã chạy incrementality kill-switch ASA Brand 48h trên STOCK (JP 11.796 / VN 9.265 installs) để đo leakage chưa; (b) đã xác nhận cấu hình attribution + tỷ lệ ASA self-attribute install branded giữ NGUYÊN suốt Q2/25→Q2/26 chưa? Nếu chưa — phần nào là mất user thật, phần nào là install branded bị reclassify organic→paid?*

**Cannibalization ASA→organic — UNCERTAIN (không phải "phụ"):** ASA Brand **KHÔNG phẳng YoY** (JP +13% lên 11.796; TW mới xuất hiện 1.703; chỉ VN phẳng −3%). Magnitude leakage **chưa chặn được** — nếu tính theo **STOCK** ASA Brand (JP 11.796, VN 9.265 — lớn hơn cả mức giảm organic) thay vì delta ròng, cannibalization có thể **không nhỏ** (TW: 1.703/4.560 = 37%). ⇒ **Chưa kết luận minor**; phải chạy incrementality test TRƯỚC.

### JP iOS — Contender/Mature

| Priority | Vấn đề (evidence) | Root cause (confidence) | Giải pháp | Metric mục tiêu |
|---|---|---|---|---|
| **P1** | Organic −44% YoY (BM); ASO discovery −23% dù **impression +40%** → install/impression 2,32%→1,32% (−43%). Phần ngoài discovery cũng giảm: NU −24%, RU −14% YoY | Nhiều nhánh chưa tách: (a) **conversion-per-impression giảm** (T4 overhaul mở reach → **mix-shift keyword intent thấp?** chưa đo per keyword-type); (b) demand co (AI substitution §2.0-A?); (c) **relabel organic→paid** do ASA Brand ↑ (§2.0-B). ⚠️ Assumption — chưa loại | (1) Đo install/impression **theo keyword-type** post-overhaul (tách mix-shift vs conversion thật) — **KHÔNG thu hẹp reach** cho tới khi biết install tuyệt đối; (2) verify attribution config comparability | install tuyệt đối discovery ngừng giảm (đo tử số, không chỉ ratio) |
| **P2** | ME Ads Install +41% YoY, CPI +28% YoY; ASA Brand 59% install paid, **+13% YoY** (10.443→11.796), $0,23 | Cannibalization/re-capture **UNCERTAIN** — stock ASA Brand (11.796) lớn hơn mức organic giảm; magnitude chưa chặn ⚠️ | **Incrementality kill-switch ASA Brand 48h để ĐO leakage** (reversible test, KHÔNG phải cắt) — nếu lift organic cao → giảm Brand; nếu thấp → giữ | True CPI Brand đo được (chưa kết luận trước test) |
| **P3** | Impression organic +40% nhưng install không theo | Reach tăng không kèm install — mix-shift hoặc conversion (P1) | Rà relevance keyword coverage post-overhaul (chờ kết quả P1) | install/impr per keyword-type |

### VN iOS — Dominant/Defense

| Priority | Vấn đề (evidence) | Root cause (confidence) | Giải pháp | Metric mục tiêu |
|---|---|---|---|---|
| **P1** | Organic −38% YoY **dù ranks cải thiện** (median 4→3, kw top-3 19→41); StoreSearch impression −24% | StoreSearch impression giảm — nhưng impression ≠ search-volume: chưa loại **(a) long-tail rơi khỏi tracking (coverage)**, **(b) đối thủ (MOJi) mua ASA chặn slot**, **(c) co cầu thật/AI (§2.0-A)** ⚠️ Assumption | Đo install/impression theo keyword-type + kiểm keyword rơi khỏi tracking + pull SERP branded/generic (đối thủ chặn slot?) **trước khi** kết luận "co cầu, đừng fix listing" | Phân định coverage/interception vs demand |
| **P2** | AppReferrer sụp: PPV −81%, install −96% YoY | AppReferrer = "refer từ app khác" — **giả thuyết social spillover** (KB tw/vn) **HOẶC cross-promo Migii/eUp dừng** (§2.0-C); chưa verify nguồn | Verify AppReferrer breakdown (app nào refer) qua ASC + lịch cross-promo Migii; **rồi** route đúng (Social nếu social, bật placement nếu cross-promo) | Xác định nguồn AppReferrer |
| **P3** | ME Ads Install −62% YoY; paid −40% ≈ organic −38% (giảm ngang) | Phần lớn User drop VN = **chủ động cắt paid** (intended); ASA Brand $0,05 chưa rõ incremental | Verify DL share iOS (còn Dominant?) để phân "cắt đúng" vs "mất share" — **chưa gọi "đúng vị thế" khi share chưa verify**; incrementality ASA Brand | DL share iOS verified |

### TW iOS — Contender/Growth (khủng hoảng Q1 tiếp diễn)

| Priority | Vấn đề (evidence) | Root cause (confidence) | Giải pháp | Metric mục tiêu |
|---|---|---|---|---|
| **P1** | Organic install −56% YoY; nhánh lớn nhất = **AppReferrer −59% YoY** (65% organic iOS TW, ~53% mức giảm) | AppReferrer = "refer từ app khác". KB tw.md ghi = social YouTube/FB/IG (Sếp xác nhận) 🟡 — NHƯNG chưa loại **cross-promo Migii/eUp dừng** (§2.0-C). Verify nguồn trước khi quy social | Verify AppReferrer breakdown (ASC) + lịch cross-promo → route đúng (Social nếu social; bật placement nếu cross-promo) | Xác định nguồn AppReferrer |
| **P2** | StoreSearch: impression phẳng (−6%) nhưng PPV-rate 5,95%→3,12%, install −70% | Chuyển đổi StoreSearch giảm — nghi listing appeal / MOJi, nhưng **chưa có bằng chứng MOJi đổi listing/ranking trong kỳ** (mimicry) ⚠️ Assumption; cũng chưa loại mix-keyword (như JP) | Đo PPV-rate theo keyword-type + pull MOJi listing/ranking/SERP head-to-head để xác nhận (không suy từ "đối thủ mạnh") | StoreSearch PPV-rate theo keyword-type |
| **P3** | Google iOS cắt về 0 (2025: 22tr VND/1.658); paid iOS còn ASA+Meta; Meta self-report 5.406 > cả BM User Ads 5.356 | Channel concentration + Meta over-attribution (incremental thật ≈2.000, không phải 5.406) | Đo lại Meta bằng MMP; cân nhắc khôi phục 1 kênh search-intent; **escalate Leader MKT** quyết chiến lược TW (monet + reposition vs MOJi) | True Meta CPI (MMP); ≥2 kênh hiệu quả |

> **TW — cảnh báo đọc số:** aggregate PPV-rate (7,54%→3,01%) và install-CR (46,2%→32,5%) trong bảng 1.3 gốc **bị méo** do đổi category App Store 26/03/2026 bơm Browse impression rác (82% impr, chỉ 21 install) — **KHÔNG đọc là "listing appeal sụp toàn diện"**. Tín hiệu sạch = StoreSearch PPV-rate 5,95%→3,12% (P2). Số lượng install giảm chủ yếu do AppReferrer + StoreSearch (P1+P2).

---

## 3. Detail Report — per Market

### 3.1 JP iOS

**Số liệu (Q2/26 | PoP Q1/26 | YoY Q2/25):**

| Metric | Q2/26 | Δ PoP | Δ YoY |
|---|---:|---:|---:|
| User Tổng | 30.160 | −21% | −20% |
| User Ads (MMP) | 18.617 | +1% | +10% |
| User Organic (MMP) | 11.543 | −41% | −44% |
| — trong đó NU / RU (organic + paid gộp) | 15.191 / 14.969 | — | −24% / −14% |
| ASO discovery install (hard) | 10.821 | −3% | −23% |
| Organic impression (discovery) | 817.563 | +34% | +35% |
| Install/Impression (sạch) | 1,32% | — | −43% |
| ME Ads Install (VND) | 203,4 tr | +16% | +41% |
| Blended CPI (VND, MMP) | 10.923 | +15% | +28% |

**Yếu tố chính (trọng số Paid vs Organic):** Organic là nhánh giảm chính của User Tổng JP (organic −44% vs paid +10%). Nhưng WHY còn nhiều nhánh chưa tách: conversion-per-impression giảm (install/impression 2,32%→1,32%) **có thể là mix-shift keyword** (T4 overhaul mở reach, chưa đo per keyword-type) chứ chưa chắc "listing kém đi"; phần "paid +10%/organic −44%" **có thể một phần là relabel organic→paid** khi ASA Brand +13% (§2.0-B); và demand-side/AI (§2.0-A) chưa loại. Cannibalization ASA Brand = **UNCERTAIN** (stock 11.796 > mức organic giảm), chưa kết luận minor.

**Actions đã triển khai (KB/change log):** T4/2026 ASO overhaul (metadata expansion) → impression +40% nhưng install/impression −43% (mix-shift hay conversion — chưa tách). ⚠️ Confound chưa kiểm: T4 cũng có Vocabulary upgrade → cần pull rating/crash quanh T4.

**Next Steps:**
| Action | Target | Timeline | Route |
|---|---|---|---|
| Đo install/impression **theo keyword-type** post-overhaul (tách mix-shift vs conversion) — KHÔNG thu hẹp reach cho tới khi biết install tuyệt đối | Phân định mix vs conversion | 2–3 tuần | ua-aso-specialist (Mode A) |
| Pull config attribution 2 kỳ (verify split Ads/Organic comparable) + rating/crash quanh T4 | Loại §2.0-B, §2.0-F | 1 tuần | Leader MKT / data-eng + Product |
| Incrementality kill-switch ASA Brand 48h (test ĐO, reversible) | Đo leakage (chưa kết luận trước) | 1–2 tuần | ua-paid-ads-specialist |

### 3.2 VN iOS

**Số liệu:**

| Metric | Q2/26 | Δ PoP | Δ YoY |
|---|---:|---:|---:|
| User Tổng | 32.133 | −17% | −39% |
| User Ads (MMP) | 11.152 | +6% | −40% |
| User Organic (MMP) | 20.981 | −25% | −38% |
| ASO discovery install (hard) | 12.756 | — | −42% |
| StoreSearch impression (demand proxy) | 201.689 | — | −24% |
| StoreSearch PPV-rate (sạch) | ~5,8% | — | **+14%** (tăng) |
| AppReferrer install (social spillover) | 71 | — | −96% |
| ME Ads Install (VND) | 27,4 tr | +4% | −62% |
| Blended CPI (VND, MMP) | 2.454 | −2% | −36% |

**Yếu tố chính:** VN paid −40% ≈ organic −38% → phần lớn User drop VN là **chủ động cắt paid** (ME −62%, TikTok/Meta cắt). Organic −38%: ranks cải thiện + StoreSearch PPV-rate còn tăng → **không phải lỗi listing conversion**, nhưng nguyên nhân StoreSearch impression −24% chưa chốt (co cầu / AI §2.0-A / coverage long-tail / đối thủ chặn slot — chưa loại). AppReferrer sụp −96% chưa rõ nguồn (social hay cross-promo §2.0-C). "Đúng vị thế Dominant" **chưa xác nhận** vì DL share iOS 2026 chưa refresh.

**Actions đã triển khai:** Vocabulary upgrade launch T4/2026 (Notebook/SRS/Flashcard); cắt gần hết paid social (TikTok 3.119→104).

**Next Steps:**
| Action | Target | Timeline | Route |
|---|---|---|---|
| Đo install/impression theo keyword-type + keyword rơi tracking + SERP (coverage/interception vs demand) | Phân định nguyên nhân StoreSearch −24% | 1–2 tuần | ua-aso-specialist |
| Verify AppReferrer breakdown (ASC) + lịch cross-promo Migii → route đúng | Xác định nguồn AppReferrer | 1 tuần | UA Leader + Social |
| Verify DL share iOS VN (Sensor Tower) — "cắt đúng" vs "mất share" | Share xác nhận | 1 tuần | UA Leader + data |

### 3.3 TW iOS

**Số liệu:**

| Metric | Q2/26 | Δ PoP | Δ YoY |
|---|---:|---:|---:|
| User Tổng | 8.988 | −28% | −49% |
| User Ads (MMP) | 5.356 | −23% | −44% |
| User Organic (MMP) | 3.632 | −33% | −56% |
| ASO discovery install (hard) | 3.323 | — | −64% |
| **AppReferrer (social) install** | 2.160 | — | **−59%** (≈65% organic, ≈53% mức giảm) |
| StoreSearch: impression / PPV-rate (sạch) / install | 60.149 / 3,12% / 1.142 | — | −6% / **−48%** / −70% |
| ME Ads Install (VND) | 75,5 tr | −16% | −45% |
| Blended CPI (VND, MMP) | 14.093 | +9% | −3% |

**Yếu tố chính:** Nhánh lớn nhất = **AppReferrer −59%** (65% organic iOS TW) — nhưng chưa verify nguồn (social YouTube/FB/IG theo KB, HAY cross-promo Migii/eUp §2.0-C). Thứ hai = StoreSearch downstream (impression phẳng −6% nhưng PPV-rate 5,95%→3,12%, install −70%) — nghi listing/MOJi nhưng **chưa có bằng chứng MOJi đổi listing trong kỳ**. Paid: Google iOS cắt về 0 (chủ động), Meta self-report phồng (incremental thật ≈2.000, không phải 5.406). **Aggregate PPV-rate/install-CR bảng 1.3 gốc bị méo do đổi category 26/03** (cảnh báo §2). PoP TW có ~60% là bước mùa vụ tự nhiên (2025 Q2-vs-Q1 organic −20%) → đọc YoY, không PoP. Khớp crisis KB (Re −39,6% YoY).

**Actions đã triển khai:** Google Ads cut 95%+ (nay iOS = 0); Google Ads TW ad-copy/effectiveness review 08/07 (Reports/UA/tw/).

**Next Steps:**
| Action | Target | Timeline | Route |
|---|---|---|---|
| Verify AppReferrer breakdown (ASC — app nào refer) + lịch cross-promo Migii → route đúng | Xác định nguồn (social vs cross-promo) | 1 tuần | UA Leader + Social |
| Pull MOJi listing/ranking/SERP head-to-head (verify mimicry) + PPV-rate theo keyword-type | Xác nhận/loại MOJi | 2–3 tuần | ua-aso-specialist |
| Đo lại Meta TW bằng MMP (bỏ self-report 5.406) | True Meta CPI | 1–2 tuần | ua-paid-ads-specialist |
| So download/search-volume TOÀN category TW (AI substitution §2.0-A?) + quyết chiến lược | Loại/xác nhận macro | — | **Leader MKT** (ngoài UA) |

---

## 4. Note — Methodology, Caveats & Scorecard

### 4.1 Methodology (1 dòng/mục)
- **Kiểm chứng:** số liệu **extraction** đã đối chiếu qua 3 luồng đọc-lại độc lập per-market (khớp về số học) + reconcile; **KHÔNG đồng nghĩa root-cause đã verified** — WHY vẫn ở tier 🟡/⚠️ tới khi chạy incrementality/attribution-config test. Báo cáo cũng đã qua phản biện The Evil (Brutal) — mọi finding hợp lệ đã tích hợp: hạ root-cause xuống giả thuyết + liệt kê §2.0 alternatives + Kill Question.
- **Reconciliation 3 chiều đã chạy:** BM User Ads ≈ Σ channel install (Q1 & 2025 khớp ~100%; Q2 lệch +12%~+62% do platform self-report — dùng BM MMP làm chuẩn). BM User Organic ≈ ASO funnel install + Institutional/Direct (ASO = subset discovery).
- **Anomaly scan 2025 Q2 daily (User Ads/Organic):** không có spike >5× median ở JP/VN/TW → baseline YoY sạch (anomaly JP 04/03/2025 institutional nằm ngoài Q2).
- **Period normalize:** Q2/26 (91d) vs Q1/26 (90d) vs Q2/25 (91d) — lệch ≤1 ngày, dùng tổng.
- **ASO organic-only:** dùng file API (đã loại ASA ở source), KHÔNG trừ ASA lần nữa; cửa sổ YoY cắt về 01/04–23/06 cả 2 năm (Apple snapshot cap 23/06).
- **Seasonality:** dùng YoY (cùng Q2) làm chuẩn khử mùa vụ. TW PoP có ~60% là bước mùa vụ tự nhiên (2025 Q2-vs-Q1 organic −20%); nhưng YoY vẫn xác nhận suy giảm cấu trúc cả 3 market.

### 4.2 Caveats & Data Gaps (gồm 3 hiệu chỉnh từ verification)
- **[Hiệu chỉnh 1] Không dùng tỷ lệ install/PPV làm "install CR":** Apple đếm install redownload không kèm PPV → tỷ lệ có thể >100% (JP 2025 StoreSearch install 13.906 > PPV 10.444). Bản nháp ban đầu ghi "install CR 94,7%→55,9%" là **số ảo** → đã thay bằng install/impression (sạch).
- **[Hiệu chỉnh 2] Không dùng PPV-rate/install-CR tổng cho VN & TW:** VN — AppReferrer mang PPV nhưng ~0 impression → thổi phồng PPV-rate tổng 2025 (StoreSearch PPV-rate thực TĂNG). TW — đổi category App Store 26/03/2026 bơm Browse impression rác (82% impr, 21 install) → PPV-rate tổng méo. Dùng chỉ số per-source StoreSearch.
- **[Hiệu chỉnh 3] Cannibalization ASA→organic = UNCERTAIN (chưa chặn magnitude):** ASA Brand KHÔNG phẳng YoY (JP +13%, TW mới xuất hiện); tính theo stock có thể không nhỏ (TW 37%) → phải chạy incrementality test trước khi kết luận (§2.0).
- **Install per-source không đáng tin** (Apple Suggested-Search quirk dồn ~99% install vào StoreSearch) → dùng PPV/impression để attribution nguồn, không dùng install per-source.
- **Post-install quality (retention D1/D7 theo nguồn, LTV:CAC theo kênh):** CHƯA có breakdown theo install-source cho iOS → Dimension 5 scorecard chấm với data thiếu (max 14/20). Cần: GA4 retention theo first_open source + ASC subscription theo cohort.
- **Meta/TikTok/ASA install self-report phồng** (rõ nhất TW: Meta 5.406 > cả BM User Ads) → cơ cấu channel install là chỉ báo, không tuyệt đối; dùng BM MMP.
- **BM Q2/2026 = tháng** (không daily); July chưa đủ tháng → không đưa vào.
- **ASA CPI theo USD** (native); blended CPI theo VND (BM). Không so CPI cross-market/cross-channel.
- **Google Ads iOS ≈ 0:** UAC chạy Android → Google gần như ngoài scope iOS.
- **Reach social theo kỳ (VN/TW) CHƯA pull** — cần cho giả thuyết AppReferrer (route Social). **AppReferrer breakdown nguồn (social vs cross-promo Migii/eUp) chưa verify** (§2.0-C).
- **DL share iOS 2026** chưa refresh (positioning KB tới 30/06/2026) — cần verify VN còn Dominant, TW share trend, trước khi dùng nhãn Market Position để đánh giá.
- **Comparability split Ads/Organic qua YoY chưa verify** (§2.0-B): cấu hình attribution + đổi BM daily→monthly Q2 có thể làm organic→paid relabel cơ học → mọi Organic-Share YoY ở tier ⚠️ Assumption tới khi xác nhận.
- **§2.0-F (product regression v6.8.0) + §2.0-A (AI substitution) = ĐÃ có bằng chứng review iOS** (leading, route Product/Monetization/Strategy). **Chưa loại: attribution reclassify (B), cross-promo (C), mean-reversion (D), platform-shift Android (E)** — data ngoài scope UA iOS, đã route ở §2.0.
- **Độ tin self-report theo mức lệch:** JP/VN reconcile ~+12% (dùng thận trọng được); TW +62% (chỉ đọc cơ cấu). Không dùng ca TW cực đoan làm chuẩn chung.

### 4.3 UA Health Scorecard iOS (per market — KHÔNG gộp thành 1 số)

> **Cảnh báo đọc scorecard (theo phản biện):** (a) **KHÔNG weighted-average thành 1 số /100** — 3 market chấm theo rubric Market-Position KHÁC nhau (Contender vs Dominant), cộng gộp là trộn thang khác đơn vị; (b) **Post-install Quality = N/A** (không có retention/LTV theo install-source cho iOS — không chấm mò); (c) chiều **VALUE (Re/LTV per user)** bị loại khỏi scope UA → điểm hiện thiên về VOLUME, không phản ánh "cắt chi mà giữ value" (đặc biệt VN); (d) điểm là **snapshot có điều kiện** — nếu §2.0 (attribution/AI/mean-reversion) đúng thì Organic Health không phải lỗi UA. Dùng để **so trend nội-market**, không xếp hạng cross-market.

| Dimension (max) | JP (Contender) | VN (Dominant) | TW (Contender/Growth) |
|---|---:|---:|---:|
| Install Volume (20) | 9 ↓ | 9 ↓ | 5 ↓↓ |
| CPI Efficiency (15) | 7 ↓ | 11 → | 9 → |
| Organic Health (20) — *có điều kiện §2.0* | 4 ↓↓ | 5 ↓ | 3 ↓↓ |
| Channel Balance (15) | 8 → | 12 → | 6 ↓ |
| Post-install Quality (20) | **N/A** (thiếu data) | **N/A** | **N/A** |
| Cross-channel Synergy (10) | 5 → | 6 → | 4 ↓ |
| **Điểm trên 80 (loại Post-install)** | **33/80** | **43/80** | **27/80** |

**Đọc:** cả 3 market trend ↓ (so Q1/26); nhánh yếu chung = Organic Health — **nhưng review iOS cho thấy nhánh này phần lớn do PRODUCT regression + AI substitution (§2.0-F/A), KHÔNG phải UA/ASO execution kém** → điểm Organic Health thấp không nên đọc là "UA làm chưa tốt". VN giữ CPI + Channel Balance (organic-led) tốt nhất trong 3; TW yếu nhất mọi chiều. **KHÔNG kết luận "khủng hoảng UA" từ scorecard** khi chiều value bị loại + gốc phần lớn nằm ở Product.

### 4.4 Nguồn dữ liệu chi tiết
- BM: `Raw Data/Business Metrics/2026/MA_busMetrics_{JP,VN,TW}_iOS_Q{1,2}_2026.csv` + `2025/..._iOS_2025.csv`
- Paid: `Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_MA_*.csv`, `paid_ads_fb_cleaned.csv`, `paid_ads_tiktok_cleaned.csv`; `Raw Data/UA/Paid Ads/Google Ads/google_ads_adgroup_network_daily_*_2026-07-08.csv`
- Organic: `Raw Data/UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/*_api_*.csv`
- Keyword: Sensor Tower `Raw Data/Market Metrics/2026/kw Ranking/MA_kwRanking_{market}_iOS_*.csv`
- Review/sentiment: App Store Connect `asc_get_reviews` + `asc_get_review_stats` (territory JPN/VNM/TWN, pull 09/07/2026)

### 4.5 Phụ lục — Phản biện The Evil (Brutal, verdict Weak 4/10) & cách xử lý

> Report đã qua The Evil phản biện gắt (6 Critical). Verdict Weak phản ánh: **bản nháp ban đầu over-conclude nhân quả** (nhãn "suy giảm cấu trúc", cannibalization "phụ <20%") khi bằng chứng chỉ đủ ở tier giả thuyết. Đã sửa toàn bộ finding hợp lệ + pull thêm review để đóng confound → report giờ là **chẩn đoán mức giả thuyết + verify-plan**, gốc phần lớn chỉ về Product. Bảng xử lý:

| # | Finding Critical của The Evil | Đã xử lý |
|---|---|---|
| 1 | Cannibalization "<20% phụ" sai (ASA Brand KHÔNG phẳng YoY; dùng delta thay stock; TW 37%) | Đổi thành **UNCERTAIN**, tính theo stock, per-market — §2.0 + §2 P2 |
| 2 | "Suy giảm cấu trúc" = nhãn dẫn dắt, che phần chủ động cắt chi; "organic>paid mọi market" sai (VN) | Bỏ nhãn → quan sát trung tính + tách intended/unintended; sửa thesis per-market — §2 |
| 3 | Split Ads/Organic có thể không comparable qua YoY (attribution/format) | Thêm §2.0-B + hạ Organic-Share YoY xuống Assumption — §4.2 |
| 4 | AI substitution toàn category chưa xét (Occam) | Thêm §2.0-A → **đã pull review, user nói thẳng chuyển ChatGPT (JP+TW)** → nâng thành nhánh dẫn dắt |
| Major (đã kiểm) | Product-quality confound T4 chưa pull | **ĐÃ pull review iOS 3 market → XÁC NHẬN regression v6.8.0** (mất dịch câu/OCR/crash + ép AI/ads) → §2.0-F dẫn dắt, route Product |
| 5 | "AppReferrer = social" chưa verify (có thể cross-promo Migii) | Hạ xuống giả thuyết + verify-step; §2.0-C + §2/§3 |
| 6 | VN "co cầu, đừng fix listing" under-supported (impression≠demand, coverage, đối thủ chặn slot) | Thêm alternatives + verify trước khi deprioritize ASO — §2 VN P1 |
| Major | Scorecard trộn rubric + Post-install chấm mò; test-vs-cut lẫn lộn; iOS-only blind spot | Post-install=N/A, bỏ điểm tổng /100 — §4.3; tách test(đo)/cut — §2/§3; §2.0-E Android |

*Full critique: `scratchpad/wntqr1tk2.output`. Điểm The Evil khen giữ: bóc artifact đo lường (redownload>PPV, self-report phồng, đổi category) = detective work đúng.*

