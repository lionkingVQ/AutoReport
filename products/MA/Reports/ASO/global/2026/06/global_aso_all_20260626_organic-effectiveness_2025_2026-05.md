# Organic Effectiveness — JP / VN / TW (iOS + Android) — 2025 → T5/2026

> **v3 (26/06/2026)** — viết lại sau 2 vòng The Evil. v1 (3/10): CR trộn surface. v2 (4/10): sai **altitude** — kê đơn ASO tactic trước khi loại confounder demand-shift. v3: test demand-shift bằng Sensor Tower → nhưng **ST 2026 đếm hụt** (cross-check vs BM) nên KHÔNG xác nhận được category co; premise đúng = **root cause (category-demand vs share-loss) CHƯA phân định được với data hiện có**. Changelog ở cuối.

---

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 26/06/2026 |
| Period (focal) | T5/2026 · So sánh: PoP (T4/2026, daily-avg) · YoY (T5/2025) · Trend 12 tháng |
| Scope | **ASO organic only**, **JP/VN/TW** (giới hạn data — KHÔNG đại diện ID/US). |
| Nguồn | BM (User Organic) · ASC API organic-only (tách SS/Browse) · Play Console Store/Keyword/Crosstab · **Sensor Tower Market Share (đối thủ, downloads)** · ASA (basis check) |
| Analyser | UA/ASO Specialist (fan-out 6) — synthesize Leader MKT — QC: The Evil ×2 (Brutal) |
| Requested by | Leader MKT - LuongTD |

---

## Câu hỏi gốc: sụt organic là CATEGORY co lại (demand-shift) hay Mazii mất share? — data hiện có CHƯA kết luận được

The Evil chỉ ra phải loại confounder demand-shift trước khi kê đơn ASO. Em test bằng Sensor Tower (đối thủ) — nhưng **chính ST có vấn đề tin cậy**, nên kết quả chỉ ở mức gợi ý. Phân tầng theo độ tin cậy:

**① TIN CẬY (BM, MMP attribution) — Mazii organic giảm THẬT:** iOS −36→−58% · Android −13→−57% YoY (bảng Detail). Đây là fact chắc.

**② GỢI Ý (Sensor Tower share) — Mazii có mất share vs đối thủ:** trong cùng file ST mỗi năm, Mazii share giảm ở mọi scope (JP iOS 14,7%→5,9% · TW iOS 20,3%→6,7% · VN iOS 36,7%→27,3%) → Mazii giảm **nhanh hơn** mặt bằng đối thủ → **có lớp share-loss (ASO/competitive xử lý được)**, lớn nhất **JP & TW**. *(Giả định: bias per-app của ST đồng đều trong mỗi năm.)*
> **Sản phẩm:** Mazii (MA)

**③ CHƯA CHỨNG MINH ĐƯỢC (ST absolute không tin cậy) — "category co −55→−82%":** ST 2026 **đếm hụt hệ thống** so 2025 → con số category contraction phần lớn là **artifact đo lường**, KHÔNG xác nhận được demand thật co:

> **Cross-check ST vs BM (bằng chứng ST 2026 undercount):** tỷ lệ ST-download / BM-organic của chính Mazii rớt từ ~0,85 (2025) xuống 0,17–0,28 (2026) — JP iOS 0,86→0,28; VN iOS 0,84→0,17. Tức ST 2026 chỉ bắt ~⅓–⅕ so với BM, trong khi 2025 bắt ~⁵⁄₆. → "−82% Mazii (ST)" mâu thuẫn "−46% Mazii (BM)"; phần chênh là ST hụt, không phải demand. Vậy **không dùng ST absolute để khẳng định category demand-shift.**

**→ Kết luận trung thực: demand-shift (AI/Translate ăn category) vẫn là giả thuyết SỐNG nhưng CHƯA test được** (ST không đủ tin; cần store search-volume trend + competitor data sạch). Phần **share-loss thì có tín hiệu** (mục ②). Tức: ta biết Mazii organic giảm thật và có mất share, nhưng **CHƯA biết bao nhiêu phần do category co (ngoài tầm ASO) vs Mazii mất rank (trong tầm ASO)**.

> **Hệ quả altitude (quan trọng cho Leader MKT):** KHÔNG kỳ vọng ASO "kéo organic về 2025" — nếu phần lớn là category demand-shift thì ASO vô hiệu phần đó. Chỉ phần share-loss (②) là ASO-addressable. **Quyết định đầu tư ASO bao nhiêu phải chờ diagnostic phân định ① category-demand vs ② share-loss** (xem §Strategic fork). Đây là lý do mọi lever dưới đây để **conditional ⚠️**, chưa cam kết.

---

## Methodology (tóm tắt)
- **2 thước đo:** BM User Organic = volume tổng (gồm re-install). ASC API organic-only = subset App Store discovery; **CR iOS tính SS-only** (`SS install/SS impression`) — KHÔNG trộn surface (Browse convert ~0, tách riêng). File API organic-only → KHÔNG trừ ASA (`French SS≈API SS+ASA`; basis JP +6,6% chặt, VN/TW ±13-20% → confidence 🟡).
- **Android:** Store Visitors lẫn paid UAC → tín hiệu organic dùng **Search visitors (Keyword)** (caveat: Play search cũng serve Search Ads → "organic thuần" CHƯA verify 100%, xem Caveat).
- **YoY đã control seasonality** (T5 vs T5) → KHÔNG cộng thêm "giảm trong mùa JLPT" (double-count — đã bỏ khỏi v2).
- Số học đã recompute từ raw (The Evil verify đúng <2%). Verdict nhân quả: confidence theo evidence.

---

## Detail — quan sát funnel (phần share-loss biểu hiện thế nào)

> Các quan sát dưới mô tả **HOW phần share-loss biểu hiện trong funnel** — KHÔNG phải nguyên nhân gốc (gốc phần lớn là category, ở trên).

### iOS (ASC API organic-only, StoreSearch surface — số đã verify)

| Scope | SS imp YoY | SS install YoY | SS CR (T5/25→T5/26) | Ghi chú funnel |
|---|---:|---:|---|---|
| **JP iOS** | +39,7% | −34,7% | 5,13%→2,40% | ⚠️ SS imp tăng là **step-change T3→T4/2026** (3.036→4.924), install phẳng → CR rớt do **mẫu số phình**, chưa rõ nguyên nhân (Apple surfacing? query lệch intent?). **KHÔNG kết luận "nghẽn conversion"** tới khi soi composition impression. |
| **VN iOS** | −31,6% | −41,8% | 7,58%→6,44% | Mất search visibility (SS imp −32%); CR gần giữ. SS install rớt sâu nhất 3 iOS (khối lượng lớn). |
| **TW iOS** | −18,6% | −71,9% | 6,01%→2,07% | ⚠️ SS chỉ **40-45%** organic install TW; **AppReferrer 55-60%** (không có impression → không đo CR được). Verdict "SS CR collapse" chỉ áp cho <45% — phần lớn TW organic đi qua AppReferrer (nguồn referral, không phải listing). |

### Android (Play Console — Search = tín hiệu organic, Store Visitor lẫn paid)

| Scope | Search visitors YoY (organic*) | Store Install YoY | Store CR Δ YoY | Organic share store-install |
|---|---:|---:|---:|---:|
| **JP Adr** | (cần tách — total Visitor −37,7% lẫn UAC) | −44,2% | −2,77pp (23,87%) | ~21% (Ads 79%, 3,7×) |
| **VN Adr** | −30,2% | −38,3% | +5,67pp (37,55%) | ~39% (Ads 61%) |
| **TW Adr** | −43,0% | −57,0% | +3,75pp (28,73%) | ~13% (Ads **87,1%**, 6,8×) |

*Search visitors có thể còn lẫn Play Search Ads — chưa verify 100% organic (xem Caveat).

**Lưu ý survivorship (sửa từ v2):** "VN đỡ hơn" CHỈ đúng cho BM-organic Android (−13%); **VN iOS SS install −41,8% là funnel rớt sâu nhất 3 iOS** — VN không "khoẻ", chỉ Android-VN bớt sụt. CR Android tăng (VN/TW) đọc 2 chiều: có thể creative mới hiệu quả (tích cực) HOẶC vắt trên base co (harvesting) — chưa tách được.

---

## Levers — CHỈ cho phần share-loss, CÓ ĐIỀU KIỆN (không kéo lại được category)

> Mọi lever dưới chỉ nhắm **phần Mazii underperform category** (5–14pp share-loss), KHÔNG phục hồi category. Tất cả **conditional** trên diagnostic ở §Strategic fork. Ưu tiên theo nơi share-loss lớn nhất: **JP & TW** > VN.

| # | Lever | Scope | Mechanism + kỳ vọng | Đo / Kill | Conf |
|---|---|---|---|---|:--:|
| 1 | **Soi composition SS impression JP iOS TRƯỚC khi đụng creative** | JP iOS | Xác định +40% SS imp là query intent-relevant hay rác → quyết creative có nghĩa không | Pull query/keyword mix; nếu phần lớn low-intent → CR rớt là cơ học, KHÔNG chạy A/B | ⚠️ |
| 2 | **Truy nguồn AppReferrer TW iOS** (55-60% organic) | TW iOS | AppRef −66% = mất referral (social/web/partner) — root ngoài listing | Cross-ref social post + web source; phục hồi placement | ⚠️ |
| 3 | **Refresh keyword ranking focal-period RỒI mới tối ưu** | VN/TW iOS | Số rank "dịch 167/google dịch 27" là Sensor Tower 2025 — **KHÔNG dùng làm cơ sở hành động** tới khi refresh T5/2026 | Pull rank T5/2026 (Sensor Tower); so Mazii vs Migii/Todaii 12 tháng | ⚠️ |
| 4 | **Metadata non-brand Android** (quota dư JP Short 44%/Long 18%) | JP/VN/TW Adr | Mở coverage non-brand → kéo Search visitors organic | Search visitors/d (organic); kill nếu khớp nhịp cắt UAC (→ confounder paid) | ⚠️ |
| 5 | **Store CR Android về p50 peer** | JP/TW (gap lớn) | CR 24-29% vs peer p50 ~60-67% (KHÔNG phải "~50%"=p25) | Store Listing Experiment; kill nếu CR đã rising tự nhiên (VN) | ⚠️ |

Tất cả ⚠️ Assumption (chưa rõ category vs share-loss tách bạch; số keyword historical; Android organic chưa verify thuần). **KHÔNG có lever 🟡/🟢** cho tới khi diagnostic dưới chạy.

---

## §Strategic fork — quyết định của Leader MKT (cao hơn lever ASO)

Vì CHƯA phân định được phần category-demand (ngoài tầm ASO) vs share-loss (trong tầm ASO), câu hỏi gốc KHÔNG phải "tối ưu ASO thế nào" mà:

| Hướng | Khi nào chọn | Action |
|---|---|---|
| **A. Defend share (ASO tactical)** | Nếu diagnostic xác nhận share-loss đáng kể recover được (JP/TW) | Chạy lever 1-5 cho phần share-gap; kỳ vọng modest (giành lại 5-14pp share, KHÔNG kéo lại category) |
| **B. Reallocate** | Nếu category co cấu trúc + share-loss nhỏ | Chuyển bandwidth ASO sang **retention/monetize base hiện có** (LTV/user) thay vì acquire trong category đang teo |
| **C. Growth market** | Nếu chỉ 3 thị trường Đông Á mature bão hoà | Pull organic **ID/US** (chưa có trong report này) — nếu ID/US tăng → cơ hội ở đó, không phải JP/VN/TW |

**Diagnostic quyết định fork (P0, rẻ, làm TRƯỚC mọi lever):**
1. **Search-volume trend 12 tháng** per head-term (App Store/Play) — xác nhận demand category co (vs Sensor Tower restate). *(kw Volume hiện có trong project là Google Ads VN, không phải store search vol → cần pull đúng nguồn.)*
2. **Pull organic ID/US** (MCP play-console + ASC + BM) — kiểm bức tranh có đảo chiều không (saturation 3-core vs global).
3. **Refresh competitor rank T5/2026** — xác nhận Mazii mất rank vs chính mình hay cả ngành rớt.

---

## Notes & Caveats

- **Changelog v2→v3:** (1) Thêm bằng chứng category contraction (Sensor Tower) → đảo premise từ "lỗi ASO funnel" sang "category co + share-loss". (2) JP iOS: bỏ "nghẽn conversion → A/B screenshot #1"; flag SS imp +40% là step-change chưa rõ nguyên nhân (mẫu số phình). (3) TW iOS: tách SS (45%) vs AppReferrer (55-60%, không phải listing). (4) Bỏ deadlock Android (dùng Search-visitor proxy thay gate baseline 2025 bất khả). (5) Bỏ double-count seasonality (YoY đã control). (6) Sửa survivorship VN (iOS rớt sâu nhất). (7) Peer benchmark = **p25** không phải median; CR-gap so p50. (8) Số keyword 2025 KHÔNG dùng làm cơ sở action (chờ refresh focal). (9) Mọi lever hạ ⚠️ + conditional. (10) Thêm §Strategic fork (altitude).
- **Số học verify đúng <2%** (The Evil recompute). Vấn đề v1/v2 là suy luận nhân quả, đã sửa.
- **Search visitors Android = organic thuần CHƯA verify** (Play search serve cả Search Ads) → confidence Android ⚠️; cần xác nhận với Google Play docs/UA Leader.
- **Re-install chưa định lượng:** BM User Organic gồm re-install (retention/brand recall, không phải discovery mới — đích của ASO). Cần tách Returning User để biết discovery-mới thật mất bao nhiêu.
- **Ngoài scope ASO (flag):** paid/UAC efficiency, retention, cannibalization. Route: UAC budget delta → UA Leader; category-demand strategic → Leader MKT; retention base → Performance.

### Data gaps (chặn nâng confidence — cần external data)
- Search-volume trend 12 tháng per head-term (store, không phải Google Ads) — phân biệt demand co vs share co.
- Organic ID/US — kiểm saturation 3-core vs global.
- Competitor ranking focal-period (T5/2026) — Sensor Tower.
- Tách Search Ads khỏi Play "Search visitors"; tách re-install khỏi BM organic.
