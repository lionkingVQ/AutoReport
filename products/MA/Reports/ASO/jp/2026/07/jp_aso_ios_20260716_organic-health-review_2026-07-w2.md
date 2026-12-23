# ASO Organic — Mazii — JP iOS — Tuần 08–14/07/2026

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 16/07/2026 |
| Period | 08–14/07/2026 (7 ngày) |
| So sánh với | PoP: 01–07/07/2026 · YoY: 08–14/07/2025 |
| Data có đến | ASC iOS: 14/07/2026 (organic-only, ASC Analytics ONGOING, keep-latest 1 giá-trị/ngày) |
| Nguồn dữ liệu | [ASC Install/Impression/PPV per-source](../../../../Raw%20Data/UA/ASO/App%20Store%20Connect/) · ASC reviews JP (MCP) · ASA daily (cross-ref cliff) |
| Analyser | UA & ASO Specialist (Mode A) |
| Requested by | Leader MKT - LuongTD |
| Scope | CHỈ User Organic (iOS 4-source ASC organic-only, ASA loại sẵn ở source level) |

---

## Executive Summary

**JP iOS: −35% User Organic (PoP) · YoY −27% — nguồn organic = StoreSearch (97%); CR store là driver (YoY 4,95%→2,49% dù impression +45%), NHƯNG nguyên nhân CR chưa phân định.**

- Toàn bộ organic install đến từ **StoreSearch** (739/760 = 97%). Browse: 53% impression nhưng **0 install** mọi kỳ → CR blended vô nghĩa, chỉ đọc CR StoreSearch.
- **YoY:** impression StoreSearch tăng +45% nhưng install vẫn −27% vì **CR giảm gần một nửa**. Đây là số học chắc (🟢); **nguyên nhân CR giảm chưa phân định được** — 3 giả thuyết cạnh tranh (reputation ↓ · traffic-mix loãng · substitution AI), thiếu data keyword-level iOS để tách.
- **PoP −35%:** cú sụt **tập trung 1 ngày (10/07, dạng bậc thang)**, impression phẳng → **sự kiện rời rạc**, KHÔNG phải suy giảm dần. ASA JP cũng giảm cùng ngày (không phải cannibalization) → cross-channel, cần điều tra release/listing quanh 09–10/07.
- **Sản phẩm:** Mazii (MA)

---

## Detail Report — JP iOS — User Organic [−35% PoP · −27% YoY]

### 1. Journey tổng (Impression → Install → CR)

| Stage | CUR (08–14/07) | PoP (01–07/07) | Δ PoP | YoY (08–14/07/25) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Impression (4-source) | 62.999 | 69.531 | −9,4% | 60.326 | +4,4% |
| Install (organic) | **760** | **1.170** | **−35,0%** | **1.017** | **−25,3%** |

*Data hợp lệ (Install).* **KHÔNG đọc CR blended** (Browse 53% impression / 0 install pha loãng mẫu số) và **KHÔNG dùng PPV** (Install/PPV StoreSearch >100% do re-download bỏ qua PPV; AppReferrer PPV 2026 nhảy bất thường = đổi cách đếm referral). CR hợp lệ chỉ đọc theo source có chuyển đổi = **StoreSearch** (mục 2).

### 2. Theo Source Type

| Source | Install CUR | Δ PoP | Δ YoY | Impr CUR | CR Inst/Impr | Install-share |
|---|---:|---:|---:|---:|---:|---:|
| **StoreSearch** | **739** | **−35,4%** | **−27,0%** | 29.679 | **2,49%** | 97,2% |
| Browse | 0 | — | — | 33.320 | 0,00% | 0,0% |
| AppReferrer | 21 | −19% | +320% | 0 (referral) | *n/a* | 2,8% |
| WebReferrer | 0 | — | — | 0 (referral) | *n/a* | 0,0% |

*Data hợp lệ.* Organic JP iOS = **StoreSearch**. Browse impression lớn nhưng 0 install cả 3 kỳ (attribution quirk: impression Browse, install đổ về Search — KB `asc-data-methodology.md §2.2`) → không phải lever. AppReferrer/WebReferrer rất nhỏ (21/0 install).

**Phân rã StoreSearch (Mix-vs-Rate):**

| So sánh | Δ Install | Do impression (volume) | Do CR (rate) | CR |
|---|---:|---|---|---|
| **PoP** (vs tuần 01–07) | −405 | −163 (40%): impr −14% | −242 (60%): −0,82pp | 3,31% → 2,49% |
| **YoY** (vs 2025) | −273 | **+458**: impr +45% | **−731**: −2,46pp | 4,95% → 2,49% |

- **YoY** = thuần vấn đề CR: impression TĂNG (đáng lẽ +458 install) nhưng CR giảm nửa (−731) lấn át. Phép tính này 🟢 Verified (cùng basis organic-only cả 2 năm). **Diễn giải nguyên nhân → mục "3 giả thuyết" bên dưới, KHÔNG stamp Verified.**
- **PoP** = impression (−14%, một phần hậu-JLPT) + CR (−25%) cùng giảm; nhưng phần lớn Δ nằm ở **cú sụt ngày 10/07** (mục "Cliff").

**3 giả thuyết cạnh tranh cho CR StoreSearch giảm YoY (chưa phân định — ⚠️ Assumption):**

| # | Giả thuyết | Bằng chứng ủng hộ | Cách bác/xác nhận (chưa chạy) |
|---|---|---|---|
| H1 | **Reputation/product regression** kéo CR | Cụm review 1-sao (92/500 = 18% review gần nhất): bản UI mới khó dùng, mất dịch câu/đoạn, ép gói AI, quảng cáo dày, crash | Cần rating-trend hiển thị trên search results theo thời gian (hiện chỉ có phân bố, chưa có time-trend) |
| H2 | **Traffic-mix loãng** — impression +45% là query rộng/low-intent hơn (broad-match) → CR giảm cơ học, KHÔNG cần reputation đổi | Impression +45% YoY trùng thời điểm CR giảm; app có thể đang xuất hiện cho tệp keyword rộng hơn | Cần keyword-level iOS (ASA search terms / ASC) — **dự án chưa có file keyword iOS** → không loại được bằng data hiện tại |
| H3 | **Substitution sang AI/ChatGPT** — user tra bằng ChatGPT thay Mazii → giảm ý định cài | Review JP trực tiếp nêu "dùng ChatGPT thay", "dịch không sát bằng gpt" | Cần khảo sát/định tính (researcher) + trend "japanese dictionary" vs AI apps |

> **Lưu ý (rebuttal The Evil #1):** baseline organic 2025 = **1.012** (file API organic-only, `Install_iOS_StoreSearch_api_2025-01_latest.csv`). Con số 2.259 (file Pháp `..._2025_Q1-2026.csv`) **GỒM ASA** — chênh đúng 1.247 = phần ASA (khớp KB §1.1: French ≈ API + ASA). Vì 2026 là organic-only, **phải dùng API organic-only cho 2025** để cùng basis; dùng 2.259 sẽ lẫn ASA vào 1 năm.

### Cliff 10/07 — sự kiện rời rạc, chưa kết luận nguyên nhân (⚠️)

| Ngày | StoreSearch Impr | StoreSearch Install | CR | ASA JP install | ASA spend (USD) |
|---|---:|---:|---:|---:|---:|
| 08/07 | 4.389 | 144 | 3,28% | 244 | 97 |
| 09/07 | 3.859 | 137 | 3,55% | 226 | 86 |
| **10/07** | 4.131 | **66** | **1,60%** | **163** | **64** |
| 11/07 | 4.512 | 95 | 2,11% | 191 | 65 |
| 12/07 | 4.731 | 95 | 2,01% | 206 | 81 |
| 13/07 | 3.781 | 102 | 2,70% | — | — |
| 14/07 | 4.276 | 100 | 2,34% | — | — |

- **Bậc thang, không suy giảm dần:** 08–09/07 CR ~3,3–3,5% (ngang 2 tuần trước) → rơi vách 10/07 (1,60%) → plateau ~2,0–2,7%. Impression phẳng → số người thấy không đổi, số cài rớt ~nửa qua đêm. **Regression product/reputation là suy thoái từ từ → KHÔNG tạo được bậc gãy 1 ngày** ⇒ H1 KHÔNG giải thích cú 10/07.
- **Không phải data-lag:** 10/07 (66, cũ hơn) thấp hơn 14/07 (100, mới hơn) — ngược chiều lag.
- **Không phải ASA cannibalization:** ASA JP cũng GIẢM cùng ngày (spend $97→$64, install 244→163), không tăng để cướp organic.
- **Version churn cao trong window** (🟡): current v6.8.39 phát hành 13/07, trong khi đầu tháng còn chạy v6.8.37 → đang push build liên tục (khớp review "cứ dăm bữa lại cập nhật"). Một build quanh 09–10/07 là ứng viên hàng đầu cho cú sụt, NHƯNG iTunes lookup chỉ cho ngày version hiện tại → **cần release-log nội bộ (Product) để xác nhận build 09–10/07**.
- **Còn lại = sự kiện rời rạc cross-channel quanh 09–10/07** chưa điều tra hết: ngoài release build (ứng viên chính), còn đổi metadata/screenshot/giá store, đổi ranking keyword top, hoặc thay đổi cách Apple xếp/hiển thị. **Chưa loại → chưa được kết luận.**

### 3. Đề xuất (điều tra trước → lever sau)

| # | Vấn đề | Nguyên nhân (confidence) | Hành động | Kỳ vọng / cách đo |
|---|---|---|---|---|
| P0 | Cú sụt CR vách 10/07 (install −½ qua đêm, impression phẳng) | Sự kiện rời rạc chưa xác định (⚠️) | **Điều tra trước khi quy nguyên nhân:** đối chiếu release-note iOS + change-log metadata store + ranking keyword top + hoạt động ASA JP quanh 09–10/07 (cross-team UA/Product) | Xác định/loại sự kiện 10/07 trong 2–3 ngày; nếu là release → route Product |
| P1 | CR StoreSearch YoY 4,95%→2,49% (nguyên nhân chưa phân định H1/H2/H3) | ⚠️ Assumption | **Chạy PPO A/B** (screenshot first-3 + subtitle nhấn "từ điển + luyện JLPT + kanji") — test trực tiếp H2 "listing convert kém": biến thể lift CR ⇒ do listing; không lift ⇒ nguyên nhân ngoài listing | ±0,3–0,8pp CR (≈ +90–240 install/tuần ở impr ~29.679); đọc kết quả PPO 2–3 tuần |
| P1 | Rating hiển thị + cụm 1-sao (18%/500) | 🟡 Likely (H1 phần rating) | **Review management**: reply có cấu trúc cụm 1-sao (UI/dịch câu/AD/crash) + tinh chỉnh in-app review prompt (bắn sau aha, không sau lỗi) | Nâng rating hiển thị ở search results → hỗ trợ CR; đo rating trend 3–4 tuần |
| P2 | Không loại được H2 (traffic-mix) vì thiếu keyword-level iOS | Data gap | **Pull keyword-level iOS** (ASA search terms report / ASC nếu có) → phân rã impression theo nhóm keyword, kiểm CR có tụt vì query rộng/low-intent | Phân định H1 vs H2 |
| — | Trải nghiệm app (dịch câu/OCR/crash/ép AI) — ngoài scope ASO | 🟡 Likely block ASO (H1) | **Flag cross-team Product/QA** (không phải ASO lever): review evidence từ T1/2026; ASO chỉ đỡ rating + creative | — |

---

### Note

- **Data freshness + độ chín:** ASC iOS organic đến **14/07/2026**. Window "7 ngày" = 08–14/07 (đủ). ⚠️ **Mẫu nhỏ + chưa chín:** base ~100 install/ngày (dao động ngày lớn theo %); ASC ONGOING các ngày gần (10–14/07) có thể restate tăng → mức −35% PoP là **sơ bộ**, cần chốt lại sau 5–7 ngày khi data chín; chưa có dải biến động chuẩn (volatility band) cho 1 tuần đơn.
- **Scope:** organic-real, iOS 4-source ASC organic-only (ASA loại ở source level — KB `asc-data-methodology.md §1.1`). KHÔNG đụng User Ads/CPI/ROAS/Admob (ASA daily chỉ để cross-ref cliff, không phân tích paid).
- **Basis YoY:** organic-only CẢ 2 năm (2025 = API snapshot; 2026 = ONGOING keep-latest; đã verify khớp chính xác snapshot vùng chồng lấn 10–23/06 = 1929/1929). KHÔNG dùng file Pháp (GỒM ASA) cho YoY organic.
- **Phương pháp data (kỹ thuật):** ASC ONGOING re-phát cùng ngày qua nhiều instance chồng lấn → lấy **keep-latest 1 giá-trị/ngày**, KHÔNG cộng chồng. MCP `asc_get_analytics` (cộng chồng) trả install ~gấp đôi → CHỈ dùng xem cơ cấu, KHÔNG dùng số tuyệt đối.
- **Caveat metric:** CR blended vô hiệu (Browse 0-install); PPV không đáng tin (Install/PPV >100%, referral PPV đổi cách đếm).
- **Baseline YoY sạch:** StoreSearch install 08–14/07/2025 daily đều (max/median 1,29), không institutional spike.
- **Đối thủ:** không audit competitor ASO riêng (driver là CR internal + discrete event). Substitution AI (ChatGPT) đưa vào H3 thay vì bỏ qua — route researcher/Strategy nếu cần định lượng.

---

## The Evil — Phản biện (đã xử lý)

> Phản biện 16/07/2026, Brutal, 3/10 "Flawed" trên bản nháp v1. Đã sửa. Tóm tắt xử lý:

| Finding The Evil | Xử lý |
|---|---|
| **C1 — baseline YoY 2025 sai ~2,2× (1.012 vs 2.259)** | **BÁC bằng bằng chứng cứng.** 2.259 là file Pháp GỒM ASA; 1.012 là API organic-only; chênh 1.247 = ASA (KB §1.1). YoY organic phải cùng basis organic → 1.012 ĐÚNG. The Evil dùng nhầm file ASA-inclusive. Đã ghi rõ basis trong Note + rebuttal box. |
| **C2 — 🟢 Verified overclaim (mix-shift confounder)** | **CHẤP NHẬN.** Hạ interpretation xuống ⚠️; tách "số học CR giảm" (🟢) khỏi "nguyên nhân" (3 giả thuyết H1/H2/H3, chưa phân định); nêu rõ thiếu keyword-level iOS. |
| **C3 — cliff 10/07 là bậc thang, không suy giảm dần** | **CHẤP NHẬN.** Tách section Cliff riêng; loại H1 khỏi cú 10/07; loại data-lag + ASA cannibalization bằng số; P0 = điều tra sự kiện rời rạc trước khi quy nguyên nhân. |
| **C4 — delta từ 1 tuần, data chưa chín, không volatility band** | **CHẤP NHẬN.** Note ghi mức −35% là sơ bộ, mẫu nhỏ, cần chốt lại sau 5–7 ngày. |
| **Evidence chain — mechanism rating & expected-impact** | **CHẤP NHẬN.** Rating: nêu rõ chỉ có phân bố, thiếu time-trend. Expected-impact sửa về +90–240 install/tuần (0,3–0,8pp × 29.679) thay vì +80–120. |
| **Alternatives — chỉ 1 giả thuyết, SKIP đối thủ bằng logic sai** | **CHẤP NHẬN.** Thêm H2 (traffic-mix), H3 (substitution AI); bỏ logic "impression tăng → không phải competitor". |
