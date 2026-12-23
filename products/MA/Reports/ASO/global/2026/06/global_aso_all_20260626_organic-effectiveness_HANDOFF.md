# Handoff — Organic Effectiveness (JP/VN/TW) + ASO Skill Fixes

> **Cập nhật:** 26/06/2026 | **Nguồn:** Phiên Leader MKT - LuongTD (Claude + Codex; phần này Claude tự làm — skill marketing)
> Trạng thái tiếp nối phân tích "hiệu quả User Organic" + các bản vá skill ASO. **TẤT CẢ uncommitted** — chờ anh quyết push. Đọc file này trước khi tiếp tục để không lặp lỗi đã sửa.

---

## 0. TL;DR

- **Report v3** (chẩn đoán trung thực): [`global_aso_all_20260626_organic-effectiveness_2025_2026-05.md`](global_aso_all_20260626_organic-effectiveness_2025_2026-05.md).
- **Câu hỏi gốc CHƯA trả lời được với data hiện có:** biết Mazii organic **giảm thật** (BM, chắc), có **share-loss** (ST, gợi ý), nhưng **chưa phân định** bao nhiêu do **category demand co** (ngoài tầm ASO) vs **Mazii mất rank** (trong tầm ASO). Quyết định đầu tư ASO phụ thuộc câu này.
- **Skill `ua-aso-specialist` + KB đã vá** (4 file) — đúng methodology để fan-out không sai lại.
- **QC:** The Evil ×2 (v1 3/10 → v2 4/10 → v3 patched). Dừng iterate vì đã chạm giới hạn data, không phải lỗi.
- **Nothing committed.** Branch hiện tại: luongtd.

## 1. Kết luận TIN CẬY (dùng được ngay)

**Mazii organic giảm thật — BM User Organic YoY (T5/26 vs T5/25), daily-avg:**
> **Sản phẩm:** Mazii (MA)

| | iOS | Android |
|---|---:|---:|
| JP | −46,0% (125,1/d) | −56,6% (182,8/d) |
| VN | −35,6% (242,8/d) | −13,3% (238,9/d) |
| TW | −57,6% (37,5/d) | −35,8% (69,9/d) |

**iOS funnel (ASC API organic-only, StoreSearch surface — verify <2%):**
- JP: SS install −34,7%, SS imp **+39,7%** (⚠️ step-change T3→T4/2026, chưa rõ nguyên nhân), SS CR 5,13→2,40%.
- VN: SS install −41,8%, SS imp **−31,6%** (mất search visibility), SS CR 7,58→6,44%.
- TW: SS install −71,9%, SS CR 6,01→2,07% — **nhưng SS chỉ 40-45% organic TW**, AppReferrer 55-60% (không có impression). Base nhỏ.

**Android organic Search visitors YoY:** VN −30,2%, TW −43,0% (JP: total visitor −37,7% nhưng lẫn paid UAC, chưa tách).

**Share-loss (ST — GỢI Ý, không phải chắc):** Mazii share giảm mọi scope (JP iOS 14,7→5,9% · TW iOS 20,3→6,7% · VN iOS 36,7→27,3%) → Mazii giảm nhanh hơn đối thủ → có lớp share-loss, lớn nhất **JP & TW**.

## 2. CHƯA GIẢI QUYẾT — diagnostic cần làm (theo ưu tiên)

Mục tiêu chung: **phân định category-demand (ngoài tầm ASO) vs Mazii share-loss (ASO xử lý được)** → quyết §Strategic fork.

| # | Diagnostic | Cách làm | Nguồn data | Doable? |
|---|---|---|---|:--:|
| **D1** | **Pull organic ID/US** | BM User Organic + MCP (play-console/asc) ID/US, YoY. Nếu ID/US cũng giảm → vấn đề global (demand-shift); nếu tăng → chỉ 3 thị trường Đông Á bão hoà → cơ hội dồn ID/US | BM + MCP (có sẵn) | ✅ **làm được ngay phiên sau** |
| **D2** | **Store search-volume trend 12 tháng** per head-term | So volume head-term ("辞書","dịch tiếng nhật","日文字典"...) qua 12 tháng → demand co hay share co | ⚠️ KB kw Volume hiện là **Google Ads VN**, KHÔNG phải store search vol → cần pull đúng nguồn (Sensor Tower/AppTweak/MobileAction) | ❌ cần data ngoài |
| **D3** | **Refresh competitor ranking T5/2026** | Mazii mất rank vs chính mình hay cả ngành rớt | Sensor Tower **live** (file CSV trong project không tin được — xem §5) | ❌ cần Sensor Tower live |
| **D4** | **Tách Play "Search visitors" khỏi Search Ads** | Xác nhận Search visitors là organic thuần (Play search cũng serve UAC) | Google Play docs / UA Leader | một phần |
| **D5** | **Tách re-install khỏi BM organic** | BM User Organic gồm re-install (retention, không phải discovery mới) → tách Returning User để biết discovery-mới thật mất bao nhiêu | BM (có cột Returning User) | ✅ làm được |
| **D6** | **JP iOS: soi composition SS impression +40%** | Query/keyword nào bơm vào T3→T4/2026 — intent-relevant hay rác → quyết creative có nghĩa không | cần per-query (Apple không export → proxy) | một phần |
| **D7** | **TW iOS: truy nguồn AppReferrer −66%** (55-60% organic) | Cross-ref social post dates + web source — nguồn referral nào mất | social data + web analytics | một phần |

## 3. Conditional levers — CHỈ chạy SAU diagnostic, CHỈ cho phần share-loss

(Không kéo lại được category nếu đó là demand-shift. Tất cả ⚠️ Assumption tới khi D1-D3 xong.)
1. JP iOS: soi composition impression (D6) TRƯỚC creative — KHÔNG A/B screenshot mù.
2. TW iOS: phục hồi AppReferrer (D7) — root ngoài listing.
3. VN/TW iOS: refresh keyword rank focal (D3) RỒI mới tối ưu metadata — **KHÔNG dùng số rank Sensor Tower 2025 làm cơ sở action**.
4. Android: metadata non-brand (quota dư JP Short 44%/Long 18%) — đo Search visitors organic; kill nếu khớp nhịp cắt UAC.
5. Android CR về **p50** peer (~60-67%, KHÔNG phải p25 ~50%) — Store Listing Experiment; ưu tiên JP/TW.

## 4. §Strategic fork — quyết định Leader MKT (cao hơn lever)
- **A. Defend share (ASO):** nếu D1-D3 xác nhận share-loss recover được (JP/TW) → chạy lever, kỳ vọng modest.
- **B. Reallocate:** nếu category co cấu trúc → chuyển bandwidth sang retention/monetize base hiện có.
- **C. Growth market:** nếu chỉ 3 Đông Á bão hoà (D1 cho thấy ID/US khoẻ) → dồn ID/US.

## 5. Methodology learnings — ĐỪNG LẶP LỖI

1. **Sensor Tower 2026 đếm hụt ~3-5× so 2025** — Mazii ST/BM-organic ratio rớt 0,86→0,28 (JP iOS), 0,84→0,17 (VN iOS). → **KHÔNG tin ST absolute/YoY 2026**; chỉ dùng share tương đối trong cùng năm (và vẫn caveat). (Đã ghi KB [`sensor-tower-reliability.md`](../../../../knowledge-base/data-notes/sensor-tower-reliability.md).)
2. **File ASC API = organic-only → KHÔNG trừ ASA** (khác file Pháp cũ = organic+ASA). Verify `French SS ≈ API SS + ASA`. (KB asc-data-methodology §1.1.)
3. **CR iOS phải surface-consistent (SS-only)** — KHÔNG trộn Install(4 surface)/Impression(SS+Browse). Browse convert ~0, tách riêng. (KB §2.1, SKILL §A.4.)
4. **AppReferrer: check baseline spike** trước khi gọi "sụp cấu trúc" (VN T5/25 = đỉnh spike nhất thời → YoY −94% là artifact).
5. **Peer benchmark Play Console** lấy median (p50), không phải p25.
6. **YoY đã control seasonality** — không cộng thêm "giảm trong mùa JLPT" (double-count).
7. **The Evil bắt 2 lỗi tư duy chính:** (a) đọc co-occurrence (imp↑+CR↓) thành causation mà chưa loại confounder mẫu-số-phình; (b) sai altitude — kê đơn tactical trước khi loại confounder macro (demand-shift). Lần sau: test confounder macro TRƯỚC khi recommend.

## 6. Files & state (UNCOMMITTED)

**Report + handoff:** `Reports/ASO/global/2026/06/global_aso_all_20260626_organic-effectiveness_2025_2026-05.md` (+ file này).

**Skill/KB đã vá (Claude-only, sửa thẳng `.claude/`):**
- `knowledge-base/data-notes/asc-data-methodology.md` — §1.1 (iOS 2 chuẩn, organic-only) + §4/§6 (Android per-market Crosstab)
- `knowledge-base/data-notes/sensor-tower-reliability.md` — **MỚI** (ST 2026 undercount)
- `.claude/agents/ua-aso-analyzer.md` — G1/G2/G3/G4
- `.claude/skills/ua-aso-specialist/references/data-discipline.md` — G1 (trừ ASA)
- `.claude/skills/ua-aso-specialist/SKILL.md` — G2 (gate basis) + G4 (caveat PPV §A.4)

**Data mới (do `asc_pull.py` tạo, JP/VN/TW same-basis 2025-01→2026-06-23):** 10 file `*_api_2025-01_latest.csv` trong `Raw Data/UA/ASO/App Store Connect/{Impression,ProductPageView,Install}/`.

**Scripts tính toán (scratchpad, gitignored — chạy lại được):** `scratchpad/ios_organic_recompute.py` (surface + basis check), `ios_surface_split.py` (SS vs Browse + AppRef monthly), `competitor_demand_test.py` (ST category vs Mazii). *Lưu ý: scratchpad session-specific; nếu cần giữ → move vào `scripts/`.*

**QC outputs:** The Evil v1+v2 ở `tasks/w31e5nxkw.output`, `tasks/wozjgt471.output` (session transcript dir).

## 7. Nếu push (khi anh duyệt)
Branch luongtd. Gom: report + handoff + 4 file skill/KB vá + KB sensor-tower-reliability + 10 file `_api_2025-01_latest`. (Cân nhắc: data iOS `_api_` trước đó anh muốn "review format" — gồm luôn đợt này.) Scratchpad KHÔNG commit (gitignored).
