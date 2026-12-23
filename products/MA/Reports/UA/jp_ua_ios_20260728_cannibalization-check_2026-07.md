# JP iOS — Kiểm tra Cannibalization: User Organic ↓ vs User Ads ↑ (tháng 7/2026 YoY)

> **Report Date:** 28/07/2026 (**v2 — sửa sau phản biện The Evil**, xem §Changelog)
> **Period:** Tháng 7/2026 (cửa sổ day-matched **01–22/07**, đối chiếu 01–22/07/2025)
> **Market × Platform:** JP × iOS
> **Scope:** Install acquisition (User Ads vs User Organic, install events) — KHÔNG phải scope doanh thu/Re. Chỉ JP iOS.
> **Nguồn:** BusMetrics (Power BI, pull 28/07 — full June + July verified), ASA campaign daily (tới 22/07), ASC StoreSearch (tới 20/07), paid_ads Meta cleaned
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA Leader (leader-mkt hub) | **Yêu cầu bởi:** Leader MKT - LuongTD

---

## TL;DR — Trả lời trực tiếp (đã rebalance)

**CÓ cannibalization/substitution trong App Store search, mức MATERIAL (không nhỏ) — nhưng nó KHÔNG phải toàn bộ câu chuyện.** Mức organic giảm là **đa nhân quả** và với data hiện tại **chưa xếp hạng chắc chắn được** phần nào lớn hơn.

- YoY sạch (01–22/07): **User Ads +44% (+1.584)**, **User Organic −32% (−1.468)**. User Tổng **phụ thuộc cửa sổ**: +1,4% (01-22) nhưng **−8,3% (01-27)** → KHÔNG dùng "tổng phẳng" làm chỗ dựa.
- **Trần cannibalization = dải 26%–43%** mức organic giảm (26% nếu chỉ ASA Brand ăn organic; 43% nếu toàn bộ mức organic StoreSearch giảm −627 là do paid lấn search). Cộng ~580 install paid **chưa gán được kênh** → trần trên có thể cao hơn.
- Phần còn lại: **install search −20% dù impression +42%** (không phải mất ranking; nhưng KHÔNG phải "conversion collapse" — ~61% con số CR drop là artifact mẫu số, xem report root-cause) + **≥3 nhánh chưa loại**: dilution, tap-through vs page-conversion (PPV lỗi nên chưa định vị tầng), attribution relabel (H3), cạnh tranh (H5). **KHÔNG đủ bằng chứng để chốt "phần lớn là product/AI"** — claim thừa kế Q2 (09/07), chưa re-verify tháng 7.
- **Cái giá của việc giữ tổng gần-phẳng:** blended CPI paid **+~30% YoY** (spend +91% cho +44% install) — đang **trả tiền nhiều hơn/install**.

**Confidence:** ⚠️ Assumption cho việc xếp hạng driver (chưa loại H3/H5, chưa re-verify H2 tháng 7). Chỉ số YoY 01-22 = 🟢 (verified từ raw, gồm The Evil re-pull).

---

## Changelog v1 → v2 (sau The Evil, verdict v1 = Flawed 3/10)

| Sửa | v1 (sai) | v2 (đúng) |
|---|---|---|
| **PoP tháng 6** | Ads +37%, Org +39% (cùng tăng) — **chia sai /30 khi June chỉ ~20 ngày** | Full June verified (Ads 7235/Org 5005). PoP daily-avg: Ads **−3%**, Org **−15%** |
| **Trend 2026** | "giảm đều Apr→Jul" | Artifact do June partial. Full June cao hơn Apr/May → **không có giảm đơn điệu** |
| **Trần cannibalization** | "≤26%, nhỏ" | Dải **26%–43%**, material |
| **User Tổng** | "phẳng +1,4%" (dùng làm trụ) | Window-sensitive: +1,4% (1-22) / −8,3% (1-27) — bỏ làm trụ |
| **H2 product/AI** | "nhánh trội" + route Product ngay | Hạ xuống **conditional**, chưa re-verify tháng 7; evidence −32% vs −20% **không phân biệt được H2 vs H3** |
| **Nhánh cạnh tranh** | thiếu | Thêm **H5** (đối thủ bid brand/generic) |
| **Blended CPI** | không có | +~30% YoY (cái giá giữ tổng phẳng) |

## 1. Số liệu lõi (BM, day-matched)

| Chỉ số | 2025 (1-22) | 2026 (1-22) | YoY | 2025 (1-27) | 2026 (1-27) | YoY |
|---|---:|---:|---:|---:|---:|---:|
| User Ads | 3.582 | 5.166 | **+44%** | 4.280 | 5.743 | +34% |
| User Organic | 4.570 | 3.102 | **−32%** | 5.402 | 3.137 | −42% |
| **User Tổng** | 8.152 | 8.268 | **+1,4%** | 9.682 | 8.880 | **−8,3%** |

> Cửa sổ 1-22 dùng làm chính (ASA tới 22/07, ASC tới 20/07). ⚠️ **Đuôi organic 2026 settle chậm** (23-27 chỉ +35 org vs +577 ads) → ngay cả 16-22/07 có thể chưa chín 100%, trong khi baseline 2025 đã chín → mức giảm YoY organic có thể bị **phóng đại nhẹ**. Baseline 7/2025 scan anomaly — sạch.

**PoP (full June/ngày → July 1-22/ngày):** Ads 241,2 → 234,8 (**−3%**), Org 166,8 → 141,0 (**−15%**). Organic giảm nhanh hơn paid; paid gần phẳng PoP. **Trend 2026 daily-avg** (đã sửa June partial): Ads 238→204→**241**→235; Org 154→125→**167**→141 — **dao động, không giảm đơn điệu**.

## 2. Phân rã mức ads tăng — brand hay incremental?

Reconcile: ASA installs ≈ 101% BM User Ads (2025) → paid JP iOS ≈ toàn bộ từ ASA (+ Meta mới 2026).

| Nguồn tăng (01-22) | Δ installs | Ăn organic search? |
|---|---:|---|
| ASA **Brand** | +388 | Có (brand-search) |
| ASA **Non-brand** (Category +419, Discovery mới +278, JLPT mới +330, Competitor −583) | +444 | **Một phần** — Category/JLPT là generic search, có thể lấn organic generic (The Evil đúng: không phải "hoàn toàn incremental") |
| **Meta** (kênh mới 0→173+, 9,2M VND) | ~+173 | Không (feed/video) |
| **Chưa gán được kênh** | ~+580 | **Không rõ** — KHÔNG mặc định là incremental |

→ Không còn khẳng định "chỉ 25% là brand / 75% user mới". Phần brand-prone ≥388; phần generic-search-prone thêm không rõ; +580 chưa gán.

## 3. Test tầng store — organic search bị paid lấn? (ASC, 01-20)

| Bucket App Store Search | 2025 | 2026 | YoY |
|---|---:|---:|---:|
| Organic StoreSearch | 3.075 | 2.448 | **−20%** (−627) |
| ASA (toàn bộ, = search paid) | 3.292 | 4.212 | +28% (+920) |
| **Tổng lượt search install** | 6.367 | 6.660 | **+5%** |
| Paid share of search | 52% | 63% | dịch sang paid |

**Đọc (thận trọng 2 chiều):** Tổng search **gần phẳng/nhích** (+5%) mà paid share nhảy 52%→63% = **chữ ký substitution trong search** (nghiêng ỦNG HỘ cannibalization, không phải bác). NHƯNG +5% gồm campaign type MỚI (Discovery+JLPT = 608 install); trừ ra thì search comparable **−5%**. → Ambiguous, **không dùng một chiều**.

## 4. Trần cannibalization (dải, không phải 1 số)

Organic giảm −1.468 (1-22). 
- **Chặn hẹp** (chỉ ASA Brand +388 là ăn organic): **26%**.
- **Chặn rộng** (toàn bộ organic StoreSearch giảm −627 do paid lấn search): **43%**.
- Cả hai đều là **upper bound** (giả định phần đó 100% do paid). Điểm thật nằm dưới, chưa định lượng được vì organic search cũng mất do CR collapse (report root-cause) + chưa gán +580.

## 5. DELTA-RCA — nhánh nguyên nhân (đã tách H2/H3, thêm H5)

| Nhánh | Verdict |
|---|---|
| **H1 Cannibalization/substitution trong search** (Brand + generic ASA lấn organic search) | **Material, 26–43% trần** — chữ ký "tổng search phẳng, mix dịch paid" ủng hộ |
| **H2 Mất cầu/conversion thật** (product v6.8, AI substitution) | **Conditional 🟡** — CR collapse có thật (report root-cause) nhưng CR giảm cũng tương thích cannibalization; evidence product/AI là Q2, **chưa re-verify tháng 7** |
| **H3 Attribution relabel** (MMP gán organic-search→paid) | **Chưa loại** — tạo ĐÚNG signature "−32% BM > −20% ASC" giống H2 → 2 nhánh **không phân biệt được** bằng data hiện có. Cần check SKAN/attribution config 2026 |
| **H4 Ads scaling độc lập** | **Một phần** — Meta + ASA non-brand mới là thật; nhưng PoP KHÔNG còn chứng minh "cùng chiều" (đã sửa số) |
| **H5 Cạnh tranh** (đối thủ bid "mazii"/generic JLPT lấn organic) | **Chưa test** — cần Sensor Tower/ASA competitive intel. Nếu đúng → route UA-ASO defense, KHÔNG phải Product |

**RC-6:** KHÔNG chốt root đơn nhất. H1 material; H2/H3 không phân biệt được; H5 chưa test. Điểm dừng = capability map + việc cần làm §7.

## 6. Cái giá của "giữ tổng gần phẳng"

Blended CPI paid JP iOS (spend/install, 1-22): 2025 ~5.300 → 2026 ~7.000 VND/install (**+~30%**, FX xấp xỉ). Paid spend +91% (ASA + Meta mới) chỉ để net User Tổng +116 (1-22) / −802 (1-27). → Việc "paid bù organic hụt" **có chi phí đang tăng**, không trung tính. (UA scope — cần theo dõi blended CPI trend.)

## 7. Khuyến nghị (đã rebalance — KHÔNG over-route Product)

1. **Chưa route Product làm "gốc".** Trước khi giao Product/QA: **re-pull review + crash/rating tháng 7/2026** (không dùng Q2). Chỉ route khi pattern Q2 lặp lại. — *em tự chạy được.*
2. **Loại H3 (attribution) + H5 (cạnh tranh) song song:** (a) UA xác nhận có đổi SKAN/attribution window 2026 không; (b) pull Sensor Tower/ASA competitive JP tháng 7 xem đối thủ có tăng bid brand/generic. Hai cái này có thể **đảo hướng routing**.
3. **Đo cannibalization thật:** incrementality test kill-switch — **mở rộng cả ASA Brand LẪN Non-brand generic** (không chỉ Brand); trong 48h theo dõi cả organic bù LẪN đối thủ có nhảy vào (tránh đọc nhầm khi competitor intercept).
4. **Theo dõi blended CPI** — nếu leo tiếp mà organic không hồi → "trả tiền để đứng yên".

## 8. Caveat

- ⚠️ Xếp hạng driver = ⚠️ Assumption: H2/H3 chưa phân biệt được, H5 chưa test, H2 chưa re-verify tháng 7. KHÔNG trình leadership như đã chốt nguyên nhân.
- Phép trừ BM(MMP) − ASC(store-level) khác universe → "search vs ngoài-search" chỉ định hướng.
- Blended CPI dùng FX xấp xỉ (USD→VND ~15.400) + denominator BM User Ads; directional, không phải số tài chính chốt.
- +580 install paid chưa gán kênh (37% mức ads tăng) — KHÔNG mặc định incremental.
