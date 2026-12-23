# ASO Organic Health Review — Mazii — JP (iOS + Android) — 01–15/07/2026

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 21/07/2026 (v2 — sửa sau The Evil) |
| Period | 01–15/07/2026 (15 ngày) |
| So sánh với | **PoP:** 16–30/06/2026 (15 ngày) · **YoY:** 01–15/07/2025 (15 ngày) · **+ chuỗi tháng 07/2025→07/2026** (định vị điểm gãy) |
| Data có đến | iOS (ASC organic-only): 18/07/2026 · Android (Play GCS, all-source): 14/07/2026 |
| Nguồn dữ liệu | iOS: ASC Install/Impression/PPV per-source (API organic-only) + ASC reviews JP (MCP) + ASA campaign daily (confounder). Android: Play `play_get_store_performance` (GCS, MCP) + Crosstab byCountry T4–T5 (mix tham chiếu) |
| Analyser | UA & ASO Specialist (Mode A) |
| Requested by | Leader MKT - LuongTD |
| Scope | **CHỈ User Organic** (organic-real). iOS = 4-source ASC organic-only. Android = Search + Explore. Loại User Ads/CPI/ROAS/Admob. ASA chỉ dùng làm **confounder cross-ref** (không phân tích paid). |
| Confounder đã tính | (1) **JLPT tháng 7** (kỳ thi ≈ 05/07/2026, 06/07/2025) — window CUR chứa ngày thi + hậu-thi, PoP là pre-exam. (2) **Điểm gãy T4/2026** (impression + ASA Category cùng nhảy). (3) Comparability mẫu số impression YoY (chưa chứng minh cùng thước đo). |
| Phương pháp | iOS 3 window đều 15 ngày → raw sum. Android CUR 14 ngày → daily-avg. Baseline 2025 anomaly-scan sạch (max/median 1,54×). |

---

## Executive Summary

- **JP iOS: User Organic install −7,6% PoP · −18,3% YoY.** Metric neo = **install tuyệt đối** (−18,3% YoY), KHÔNG phải "CR −45%". Con số CR −45% (5,36%→2,94%) **bị thổi bởi impression +47,5%**, mà impression này là **step-change tháng 4/2026** (không phải sự kiện tháng 7): organic StoreSearch impression nhảy +57% (94k→148k/tháng) **trùng đúng lúc ASA Category JP tăng 3×** (impr 9k→32k). → **Phần lớn CR drop là dilution cơ học (H2)**, không phải listing sụp trong tháng 7.
- **NHƯNG install vẫn giảm tuyệt đối −18,3%** → dilution không giải thích hết (dilution chỉ hạ CR, không hạ install). → **CÓ demand/conversion erosion thật** song song, nguyên nhân **chưa phân định** (H1 reputation drift · H3 AI substitution · H4 competitor SERP · JLPT seasonal). Đòn bẩy phụ thuộc H nào trội → **P0 = điều tra, chưa cam kết listing**.
- **Không có bằng chứng "cliff" tháng 7:** dip 10–14/07 nằm trong nhiễu + trùng hậu-JLPT (thi 05/07); **KHÔNG hồi phục** (15–18/07 CR agg 2,95%, 18/07=1,93%) nhưng cũng không xấu thêm — CR bám mức ~2,9% từ tháng 4.
- **Sản phẩm:** Mazii (MA)
- **JP Android: Store acquisitions all-source −1,6% PoP · −42,3% YoY (daily avg)** — **conditional, KHÔNG kết luận ASO organic**: không có mix kênh 07/2025 để tách organic vs paid trong delta YoY (data gap). ~79% lượt là Ads&referrals (per mix T4–T5) → cú −42% **có thể** nằm ở paid/referral, nhưng **không chứng minh được** cho tới khi có mix 2025.

---

## 1. JP iOS — User Organic install [−7,6% PoP · −18,3% YoY]

### 1.1 Journey tổng (Impression → Install)

| Stage | CUR (01–15/07) | PoP (16–30/06) | Δ PoP | YoY (01–15/07/25) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Impression (4-source) | 139.093 | 119.771 | +16,1% | 113.900 | +22,1% |
| **Install (organic)** | **2.050** | **2.219** | **−7,6%** | **2.510** | **−18,3%** |
| CR blended | *không đọc* | | | | |

*Metric neo = **Install** (−18,3% YoY).* KHÔNG đọc CR blended (Browse chiếm ~51% impression nhưng 0 install — attribution quirk); KHÔNG dùng PPV làm mẫu số (Install/PPV StoreSearch=109%>100%; AppReferrer PPV 225→37.406 = Apple đổi cách đếm referral). CR hợp lệ chỉ đọc StoreSearch Install/Impression (mục 1.2), **kèm caveat comparability mẫu số** (mục 1.3).

### 1.2 Theo Source Type

| Source | Install CUR | Δ PoP | Δ YoY | Impr CUR | CR (Inst/Impr) | Install-share |
|---|---:|---:|---:|---:|---:|---:|
| **StoreSearch** | **1.995** | **−6,2%** | **−19,2%** | 67.901 | **2,94%** | 97,3% |
| Browse | 0 | — | — | 71.192 | 0,00% | 0,0% |
| AppReferrer | 55 | −40% | +53% | 0 (referral) | *n/a* | 2,7% |
| WebReferrer | 0 | — | — | 0 (referral) | *n/a* | 0,0% |

Organic JP iOS = **StoreSearch** (97%). Browse impression lớn nhưng 0 install cả 3 kỳ. AppReferrer/WebReferrer rất nhỏ (55/0).

### 1.3 Điểm gãy là THÁNG 4/2026, không phải tháng 7 — impression step-change + ASA Category (bằng chứng H2)

Chuỗi tháng StoreSearch JP (impr / install / CR) — định vị khi CR gãy:

| Tháng | Impr | Install | CR | | Tháng | Impr | Install | CR |
|---|---:|---:|---:|---|---|---:|---:|---:|
| 2025-07 | 88.084 | 4.433 | **5,03%** | | 2026-01 | 104.959 | 4.045 | 3,85% |
| 2025-08 | 85.127 | 4.022 | 4,72% | | 2026-02 | 88.567 | 3.288 | 3,71% |
| 2025-09 | 95.303 | 4.479 | 4,70% | | 2026-03 | 94.129 | 3.445 | 3,66% |
| 2025-10 | 97.159 | 4.654 | 4,79% | | **2026-04** | **147.715** | 3.940 | **2,67%** |
| 2025-11 | 93.697 | 4.224 | 4,51% | | 2026-05 | 139.685 | 3.353 | 2,40% |
| 2025-12 | 91.967 | 3.788 | 4,12% | | 2026-06 | 130.020 | 4.442 | 3,42% |
| | | | | | 2026-07 (18d) | 77.472 | 2.271 | 2,93% |

**Hai hiện tượng tách bạch:**

1. **Step-change T4/2026 (bằng chứng cho H2 — dilution cơ học):** impression **nhảy +57%** (T3 94k → T4 148k) đúng tháng CR rớt 3,66%→2,67%. **Trùng đúng lúc ASA Category JP tăng 3×** (impr 9.391 → 32.106; tổng ASA impr JP 25k→57k). Impression tăng + CR giảm cùng một tháng, gắn với một hành động kinh doanh đã biết (mở rộng ASA Category / phơi-bày category) = **chữ ký traffic-mix dilution**: app xuất hiện cho tệp query category rộng/low-intent hơn → CR loãng cơ học. (Cơ chế chính xác — Apple đổi phơi-bày organic vs halo paid→organic — cần change-log T4; nhưng pattern favors dilution mạnh hơn "product sụp".)
2. **Drift từ từ trước T4 (bằng chứng yếu cho H1/H3):** CR trượt dần 5,03% (T7/25) → 3,66% (T3/26) ở impression ổn định (~90–105k) → phần này KHÔNG do dilution (impression chưa nhảy) → phù hợp reputation drift (H1) hoặc AI substitution (H3) ngấm dần. Đây là phần "thật" nhỏ hơn nhiều so với cú T4.

> **Hệ quả:** "CR −45% YoY" **KHÔNG phải sự kiện tháng 7** và **không nên đọc như listing sụp**. Nó = drift dần (H1/H3, T7/25→T3/26) **+ cú dilution T4/2026** (H2, gắn ASA Category).

**Vì sao install VẪN giảm dù phần lớn CR là dilution (dilution không tự hạ install):**

| Kịch bản | Kỳ vọng install 2026 | Thực tế |
|---|---|---|
| Nếu **thuần dilution** (impression thừa convert ~0, core query giữ CR 2025) | ~2.468 (≈ 2025) | **1.995** |
| → Chênh **−473** so với "thuần dilution" | | = **demand/conversion erosion thật** |

Ngay cả khi gán TOÀN BỘ impression thừa T4 cho dilution (convert 0%), CR trên "core intent-query" (46.020 impr) vẫn tụt 5,36% → **≤4,34%** (−19%) và install core giảm. → **Có erosion thật ~−18% install**, không chỉ optics. **Dilution chỉ giải thích KHOẢNG CÁCH giữa install −18% và CR headline −45%, KHÔNG giải thích cú giảm install.**

### 1.4 Hypothesis cho install −18,3% YoY — xếp theo sức mạnh bằng chứng (KHÔNG co-equal)

Cần giải thích **install giảm −18%** (không phải CR −45%, vì phần lớn CR là dilution). Xếp trọng số:

| # | Giả thuyết | Trọng số | Bằng chứng | Cách phân định (chưa chạy) | Đòn bẩy nếu đúng |
|---|---|---|---|---|---|
| **H2** | **Traffic-mix dilution** (phơi-bày category T4 → impression low-intent) | **Leading (🟡)** cho CR optic; **KHÔNG** giải thích install drop | Step T4: impr +57% + ASA Category 3× cùng tháng; CR gắn liền | Change-log T4 (metadata/category/ASA) + keyword-level organic impression | **Không phải listing** — review targeting/ASA Category (UA) |
| **H1** | **Reputation drift** (rating/review xấu ngấm) | Secondary (⚠️) | Drift CR từ từ T7/25→T3/26; cụm 1★ 18,4% (snapshot, **chưa chứng minh TỤT YoY** — mục 1.6) | Time-series rating hiển thị TỔNG theo tháng 2025↔2026 | Review mgmt + product fix (Product) |
| **H3** | **AI substitution** (ChatGPT thay tra từ) | Secondary (⚠️) | Review JP nêu thẳng nhiều lần; category-wide | Định tính (researcher) + trend search "japanese dictionary" vs AI | Ngoài ASO (Strategy/Product) |
| **H4** | **Competitor chiếm SERP** (đối thủ mới/đẹp lên trong cùng trang search) | Secondary (⚠️) — **chưa audit** | Chưa kiểm; đây là nguyên nhân kinh điển của "install↓ ở impression↑" | Competitor SERP audit keyword chính JP (rating/screenshot/ranking đối thủ 2025↔2026) | ASO competitive defense (screenshot/rating/keyword) |
| — | **JLPT seasonal** | Confounder cho PoP + within-window (mục 1.5) | — | So pha JLPT 2 năm | — |

> **KHÔNG kết luận "cả 3–4 dẫn về cùng đòn bẩy ASO".** H2 (nếu trội) → review targeting/ASA (UA), KHÔNG phải listing. H1/H3 → Product/Strategy. H4 → ASO competitive. **Phải phân định TRƯỚC khi cam kết đòn bẩy** — xem P0.

### 1.5 Within-window: JLPT confounder + dip 10–14/07 + KHÔNG hồi phục

- **JLPT (kỳ thi ≈ 05/07/2026):** app luyện JLPT → search-intent đỉnh **trước** kỳ thi, drop-off **sau**. Window **PoP (16–30/06) = pre-exam cramming (intent cao)**; **CUR (01–15/07) chứa ngày thi + hậu-thi (intent giảm)** → PoP −0,28pp CR **một phần là intent-shift mùa vụ**, KHÔNG thuần listing. Dip 10–14/07 **cân nhắc hậu-JLPT drop-off** trước khi quy "discrete product event". (Cần so pha JLPT 2 năm để tách — chưa chạy.)
- **Dip 10–14/07:** daily StoreSearch install 01–18/07: `169,206,139,178,188,127,137,144,137,66,95,95,102,100,112,119,94,63`. CR đáy 10/07 = 1,60% (impr phẳng 4.131) → CR-driven ngày đó, nhưng **trùng hậu-JLPT** + nhiễu mẫu nhỏ.
- **KHÔNG hồi phục (sửa claim sai bản v1):** CR 15/07=3,11% · 16/07=3,64% · 17/07=3,10% · **18/07=1,93%**; **15–18/07 agg = 2,95% ≈ trung bình kỳ (2,94%)** — bám mức tháng-4-trở-đi, KHÔNG về pre-dip (~3,6%) cũng không về 2025 (5,36%). 15/07 (impr thấp 3.599) **không** phải bằng chứng hồi — caveat "impression thấp bơm CR ảo" áp nhất quán (cả 06/07 lẫn 15/07).

### 1.6 Rating & Review Health (Tầng 3 — bằng chứng cho H1, nhưng là SNAPSHOT)

- **iOS JP — 500 review gần nhất CÓ NỘI DUNG:** avg 4,08; 1★ = 92 (**18,4%**). **Caveat (The Evil):** tệp review-có-nội-dung **tự-chọn thiên tiêu cực**; **không có time-window** → **KHÔNG chứng minh reputation TỤT YoY** (mà H1 đòi rating hiển thị phải tụt YoY). Tín hiệu ảnh hưởng CR ở search = **rating hiển thị TỔNG** (gồm review không text), không phải avg mẫu text-only. → H1 giữ **⚠️ Assumption** cho tới khi có time-series rating hiển thị tổng theo tháng.
- **Chủ đề cụm 1★ (định tính, không định lượng trọng số):** quảng cáo dày · UI mới khó dùng ("trả lại bản cũ") · mất/khoá tính năng sau paywall AI (dịch câu/đoạn, kiểm tra ngữ pháp) · crash/tự thoát · ép AI · **substitution ChatGPT** ("nên chuyển ChatGPT", "dịch không sát bằng gpt"). Userbase JP chủ yếu **người Việt tại Nhật** (review phần lớn tiếng Việt) + một phần tiếng Nhật (「広告多すぎ」). Cụm đang diễn ra (review 02/07, 17/06).

---

## 2. JP Android — Store Acquisitions [conditional — organic không tách được]

### 2.1 Tổng lượt thu nạp (ALL-source)

| Metric | CUR (01–14/07) | PoP (16–30/06) | Δ PoP | YoY (01–15/07/25) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Store acquisitions/ngày (daily avg) | 193,8 | 196,9 | **−1,6%** | 336,1 | **−42,3%** |

> ⚠️ **KHÔNG kết luận ASO organic — conditional.** Đây là total all-source (Google Play search + explore + "Ads and referrals"). Attribution cú −42,3% YoY cần **mix kênh 07/2025**, mà **dự án không có** → **không tách được organic vs paid trong delta YoY**. Mix T4–T5/2026 (Search 12,3% · Explore 8,8% · **Ads&ref 78,9%**) chỉ đo ở MỘT đầu (2026) → **không được áp cho 2025**. Nếu 07/2025 organic chiếm tỷ trọng cao hơn thì một phần cú sụp **có thể** là organic — chưa loại được. → Cần re-auth Play Console + export theo tháng để có mix 2025 (mục 2.3).

### 2.2 Organic-real Android JP (Search + Explore) — chỉ có tham chiếu T4–T5

- Mix T4–T5/2026 (JP, byCountry, data JP trực tiếp): Search 12,3% · Explore 8,8% → organic ≈ **21%**. Store CR (T4–T5): Search 20,98% · Explore 20,37% — **dưới peer p25 (~45%)** ngành Books&Reference → listing Android JP convert yếu (đo T4–T5, **chưa phải tháng 7**).
- **Không suy ra tháng 7** từ tỷ lệ này (⚠️ Assumption).

### 2.3 Data gap (dùng MCP + ghi rõ phần thiếu — như đã thống nhất)

Không tách được cho tháng 7 qua MCP: (1) Search/Explore/Ads split byCountry — tool disabled; (2) keyword-level JP — tool disabled; (3) store visitors + CR theo ngày tháng 7 — GCS chỉ trả acquisitions. Nguyên nhân: browser UI-export Play Console không phản hồi (nghi hết session). **Để lấp: re-auth Play Console** (đăng nhập lại account marketing@ trong browser — thao tác UI cần user, em không tự làm được) → export lại Store daily + Keyword + Crosstab byCountry + **mix theo tháng 2025** cho attribution YoY.

---

## 3. Đề xuất — điều tra phân định TRƯỚC, đòn bẩy SAU (owner + effort + thứ tự)

> Nguyên tắc: **chưa cam kết listing** cho tới khi phân định H2 (dilution, không cần listing) vs H1/H3/H4 (cần đòn bẩy khác nhau). Metric neo = **install −18,3% YoY**, không phải CR −45%.

| # | Hành động | Owner | Effort | Phân định / Kỳ vọng |
|---|---|---|---|---|
| **P0a** | **Điều tra "cái gì đổi T4/2026"**: metadata/keyword history + category iOS JP + quyết định ASA Category (impr 9k→32k) quanh T4 | ASO Specialist + **UA (TrungDT)** | 1–2 ngày | Xác nhận step T4 do phơi-bày category rộng (H2) hay đổi khác → nếu H2: **review ASA Category targeting**, KHÔNG đụng listing. Kết luận trong tuần. |
| **P0b** | **Competitor SERP audit** keyword từ điển/JLPT chính JP: rating/screenshot/ranking đối thủ 2025↔2026 (test H4) | ASO Specialist | 1–2 ngày | H4 đúng (đối thủ chiếm chỗ) → ASO competitive defense; H4 sai → loại 1 nhánh |
| **P0c** | **Định vị pha JLPT**: so CR/impression quanh 05–06/07 hai năm; tách phần PoP/dip thuộc hậu-thi mùa vụ | ASO Specialist | 0,5 ngày | Bóc phần seasonal khỏi "CR-driven" trước khi quy nội tại |
| **P1** | **Time-series rating hiển thị TỔNG** theo tháng 2025↔2026 (test H1) + reply cụm 1★ (CX, KHÔNG tính là đòn bẩy rating) | Product/Community | 1 ngày pull | H1 đúng chỉ khi rating hiển thị TỤT YoY. Reply = CX, không nghiệm thu bằng số sao. |
| **P2** | **PPO screenshots first-3** (hedge conversion, CHỈ nếu P0 cho thấy H1 residual) — **PPO chỉ test Icon/Screenshots/Preview, KHÔNG test subtitle** | designer-aso → brand-auditor gate → ASO submit | Sản xuất 3–5 ngày + Apple review + chạy đủ power | ⚠️ **Power gate**: lưu lượng ~2.050 install/15 ngày, chia ≥2 nhánh → lift <0,3pp **không đọc được** trong 2–3 tuần; PPO đọc trên PPV (report tự nói không tin) → tính MDE trước, chỉ hứa lift ≥ ngưỡng. **Subtitle/keyword đổi qua metadata release riêng** (đo bằng ranking, KHÔNG gọi A/B có control). |
| **P2** | **Re-auth Play Console + export** Store daily + Keyword + Crosstab JP tháng 7 **+ mix theo tháng 2025** | UA + user (re-auth) | User re-auth + 0,5 ngày | Mở funnel Android organic + attribution YoY |
| — | **Flag cross-team Product/QA** (SLA): product regression (ads dày, mất dịch-câu/grammar, crash, ép AI) + substitution ChatGPT | Leader MKT route | — | Nếu H1/H3 trội → gốc là Product/Monetization, ASO chỉ đỡ rating/creative |

**Guardrail (second-order):** nếu product còn regressed, **nâng CR đầu phễu (P2) kéo install chất-lượng-thấp → retention kém → thêm 1★ → rating tụt → vòng xoáy CR.** Đo retention/1★ cohort install mới khi chạy P2; ưu tiên sửa gốc product song song.

---

## Note

- **Metric neo = install (−18,3% YoY), KHÔNG phải CR −45%.** CR −45% bị thổi bởi impression +47,5% (step T4/2026). Dilution giải thích khoảng-cách CR↔install, KHÔNG giải thích cú giảm install.
- **KHÔNG stamp 🟢 Verified cho phân rã Mix-vs-Rate YoY.** Số học đúng (đã verify từ raw + khớp report iOS trước: baseline 2025 tuần 08–14 = 1.012), NHƯNG **comparability mẫu số impression 2025↔2026 chưa chứng minh cùng thước đo** (AppReferrer PPV nhảy 165× trong window = Apple có đổi cách đếm ở ≥1 source; anomaly-scan chỉ đo phân bố trong-năm, không phát hiện level-shift cross-year). Step T4 gắn ASA Category → nghiêng "phơi-bày thật" hơn "artifact đếm", nhưng chưa loại được artifact → **CR YoY = 🟡, không 🟢**.
- **JLPT là confounder bắt buộc** (kỳ thi ≈ 05/07/2026, 06/07/2025): PoP pre-exam vs CUR post-exam lệch pha → PoP −0,28pp một phần seasonal. Chuẩn hóa theo pha JLPT, không chỉ độ dài window. (Cần verify lịch thi chính xác — chưa chạy.)
- **Scope:** organic-real. iOS = 4-source ASC organic-only (file API, KHÔNG trừ ASA). Android = Search+Explore. ASA chỉ dùng **cross-ref confounder** (ASA Category T4 = bằng chứng timing cho H2), KHÔNG phân tích paid.
- **Android YoY = conditional**, không kết luận organic (thiếu mix 2025). Store CR JP đo T4–T5, chưa phải tháng 7.
- **Anomaly baseline 2025:** iOS StoreSearch 01–15/07/2025 daily đều (max/median 1,54×), không institutional spike.
- **Cross-check 10/07:** **KHÔNG dùng Android total** (79% paid) để validate dip iOS organic (apples-to-oranges) — đã gỡ khỏi lập luận; 10/07 để mở (hậu-JLPT + nhiễu).
- **Method:** ASC ONGOING keep-latest 1 giá-trị/ngày. Android qua MCP `play_get_store_performance` (GCS), độc lập session browser.

---

## The Evil — Phản biện (đã xử lý)

> Phản biện 21/07/2026, Brutal, **3/10 "Flawed"** trên bản v1 (7 Critical / 9 Major / 3 Minor). Bản v2 này đã sửa. Tóm tắt xử lý:

| # | Finding The Evil | Xử lý ở v2 |
|---|---|---|
| C1 | False-convergence "cả 3 → cùng đòn bẩy ASO"; H2 bị hạ trọng số | **CHẤP NHẬN.** Xóa câu hội tụ; xếp lại hypothesis theo bằng chứng (H2 leading cho CR, H1/H3/H4 secondary); tách đòn bẩy theo từng H; nâng escalation Product/UA lên P0, bỏ dòng "—". |
| C2 | Comparability impression YoY chưa kiểm → 🟢 Verified mất nền | **CHẤP NHẬN.** Hạ CR YoY xuống 🟡; thêm caveat comparability; **tìm được step T4/2026** (impr +57% gắn ASA Category 3×) → định vị nguồn impression surge thay vì giả định đồng nhất. |
| C3 | "Đã hồi 15/07 → transient" bị 16–18/07 bác | **CHẤP NHẬN + verify.** 15–18/07 agg CR=2,95%, 18/07=1,93% → **gỡ claim hồi phục**; caveat "impr thấp bơm CR" áp nhất quán. |
| C4 | Bỏ confounder JLPT (thi 05/07) | **CHẤP NHẬN.** Thêm JLPT confounder cho PoP + dip; P0c so pha JLPT. |
| C5 | P0 "subtitle qua PPO" — PPO không test subtitle | **CHẤP NHẬN.** Tách subtitle khỏi PPO; PPO chỉ screenshots/icon/preview; subtitle = metadata release riêng. |
| C6 | ROI over-promise ("+1.173 đáng lẽ", "+540 install") | **CHẤP NHẬN.** Bỏ counterfactual "+1.173" như số thật (mâu thuẫn H2); bỏ point-estimate install ROI; thêm power gate. |
| C7 | Review 92/500 không chứng minh H1 (selection bias, no time-window) | **CHẤP NHẬN.** Hạ H1 xuống ⚠️ Assumption; ghi rõ snapshot ≠ trend YoY; P1 = pull time-series rating hiển thị tổng. |
| M1 | 10/07 cross-check dùng Android total (paid) | **CHẤP NHẬN.** Gỡ Android total khỏi cross-check organic. |
| M2 | Thiếu H4 competitor SERP | **CHẤP NHẬN.** Thêm H4 + P0b competitor audit. |
| M3 | Android −42% YoY dùng mix hiện tại áp cho 2025 | **CHẤP NHẬN.** Hạ Exec Summary Android xuống conditional; cần mix 2025. |
| M4 | ASA cannibalization confounder (data có sẵn) | **CHẤP NHẬN + chạy.** ASA Category T4 3× = bằng chứng lõi cho H2 (mục 1.3). |
| M5 | PPO 2–3 tuần under-powered + đọc trên PPV | **CHẤP NHẬN.** Thêm power gate + caveat PPV vào P2. |
| M6 | P1 review-gating (prompt sau aha = manipulation) | **CHẤP NHẬN.** Prompt phải vô điều kiện; reply = CX không tính đòn bẩy rating; metric quan sát-được. |
| M7 | P2 ASA search terms ≠ organic keyword | **CHẤP NHẬN.** Bỏ "ASA terms → phân định organic"; đổi sang keyword-level organic + change-log T4. |
| M8 | P0 timeline bỏ sản xuất + brand gate + Apple review | **CHẤP NHẬN.** P2 ghi timeline end-to-end + owner từng khâu. |
| M9 | Nâng CR khi product regressed → vòng xoáy | **CHẤP NHẬN.** Thêm guardrail second-order. |
| m1 | Không định vị điểm gãy CR | **CHẤP NHẬN + chạy.** Mục 1.3 = chuỗi tháng, gãy T4/2026. |
| m2 | Bảng daily bắt đầu 06/07 (ẩn 01–05) | **CHẤP NHẬN.** Mục 1.5 liệt kê đủ 01–18/07. |
| m3 | Workstream không owner/effort | **CHẤP NHẬN.** Bảng P0–P2 có owner + effort + thứ tự. |
