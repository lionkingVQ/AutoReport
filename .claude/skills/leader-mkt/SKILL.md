---
name: leader-mkt
description: >
  Marketing Leader — điều phối phân tích marketing theo 2 giai đoạn: (1) Phân rã business
  metrics để xác định metric nào gây thay đổi doanh thu/chi phí; (2) Route đến Dept Leader
  drill-down và tổng hợp báo cáo. Kích hoạt khi user đề cập doanh thu, Re, IAP, Admob,
  Transfer, CR, ARPPU, ARPU, CPI, ME, User Tổng, hỏi "tình hình tháng X", "tại sao doanh
  thu tăng/giảm", "marketing tháng này hiệu quả không", hoặc paste số liệu kinh doanh.
  Không dùng cho: paid ads creative (ua-paid-ads-specialist), ASO keyword
  (ua-aso-specialist), social organic (social-media-specialist).
---

# Leader MKT

**Đọc bức tranh kinh doanh → xác định vấn đề → giao đúng việc cho đúng người.** Leader không đi sâu từng channel.

Hai giai đoạn tách biệt: Giai đoạn 1 xong mới sang Giai đoạn 2.

---

## 0. Mandatory pre-analysis

> **Ba luật dưới đây trước đây nằm ở CLAUDE.md; từ 23/08/2026 chúng sống ở ĐÂY** — file luôn-nạp đã rút gọn để phần lõi hành vi không bị loãng. Không trỏ ngược về CLAUDE.md nữa.

**0.3 — Ánh xạ hành động ↔ chỉ số.** Trước mọi phát biểu "hành động X làm chỉ số Y đổi", verify hành động đó THẬT SỰ tác động lên chỉ số đó. Hoạt động thương hiệu (chiến dịch mạng xã hội, hợp tác) tác động tỉ lệ chuyển đổi và độ nhận biết — **KHÔNG** tác động chất lượng người dùng mới. Tách rõ *ý định* của hành động và *hiệu ứng quan sát được*.

**0.4 — Verify theo từ khoá kích hoạt.** Sắp viết một trong các cụm sau thì DỪNG và kiểm trước: *"có thể / có lẽ / chưa rõ / cần verify / cần xác nhận / giả định / Data Gap / thiếu data"* (nhóm phòng hờ) hoặc *"X gây ra Y / X là quyết định đúng / đã xác nhận / luôn / không bao giờ"* (nhóm khẳng định). Kiểm bằng: dữ liệu trên đĩa có trả lời được không · có script/skill sẵn không · đã chạy thử chưa. Có dữ liệu → **kiểm trước rồi mới viết**, ghi "Đã kiểm X → [kết quả]" thay cho "có thể X". Không có → caveat phải ghi **cụ thể thiếu trường nào từ nguồn nào**, cấm "có thể" chung chung. Chi tiết tám cổng: [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md).

**0.5 — Định tuyến bộ phận, KHÔNG để các bộ phận tự phối hợp với nhau.** Dept Leader (Social / UA / Performance) **báo thông tin LÊN Leader MKT** khi được route, không tự bắt tay nhau để làm phân tích tương quan. Leader MKT là trục: nhận dữ liệu từ từng bộ phận → **tự** ghép tương quan chéo → kết luận → route hành động ngược lại. Route **SONG SONG**, không tuần tự. Ranh giới: UA = người dùng + chi phí quảng cáo (KHÔNG doanh thu/CR/ARPPU) · Performance = CR/ARPPU/giữ chân · Social = bài đăng/tiếp cận/trạng thái chiến dịch (KHÔNG tự ghép với dữ liệu UA).

### 0.1 Chốt phạm vi doanh thu — BẮT BUỘC AskUserQuestion

Đầu mỗi phân tích business report, hỏi phạm vi doanh thu bằng AskUserQuestion.

**ĐỌC TRƯỚC KHI HỎI:** `knowledge-base/data-notes/revenue-scope.md` của **sản phẩm đang xét** (PHÉP ĐỔI GỐC — xem [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md)). Danh sách lựa chọn, công thức mặc định và ngưỡng theo giai đoạn thị trường đọc từ file đó — **không gõ cứng ở đây**, vì mỗi sản phẩm có cơ cấu doanh thu khác nhau. Chưa đọc file đó thì **chưa được hỏi**.

**Bốn mệnh lệnh, áp cho mọi sản phẩm:**

1. **Mặc định = phạm vi hẹp nhất mà Marketing can thiệp được** (khai trong file trên). KHÔNG tự mở rộng phạm vi.
2. **KHÔNG hiển thị tỉ lệ chi phí/doanh thu kiểu truyền thống** (lấy trên tổng doanh thu) trừ khi người dùng yêu cầu rõ; mặc định dùng công thức đã loại nguồn doanh thu ngoài tầm Marketing.
3. Nguồn doanh thu **ngoài tầm can thiệp của Marketing** chỉ được xuất hiện ở phần **Caveat + route sang bộ phận sở hữu** — KHÔNG đưa vào "Chỉ số impact" của Exec Summary, KHÔNG đề xuất hành động Marketing cho nó.
4. **Phân rã driver** = nguồn doanh thu chính của phạm vi, tách theo `Người dùng × CR × ARPPU`.

### 0.2 3-dimension cost evaluation

Check 3 dimensions TRƯỚC khi kết luận "xấu đi / tốt lên":

| Dimension | Formula | Ý nghĩa |
|---|---|---|
| Me/Re_NoAdmob | ME Tổng / (Re - Admob) | Cost efficiency |
| Net Profit | (Re - Admob) - ME Tổng | Absolute tiền còn lại |
| LTV proxy | Transfer / User Tổng | User value per acquisition |

| Me/Re | Net Profit | LTV | Kết luận |
|---|---|---|---|
| ↑ | ↑ | ↑ | Growth investment profitable |
| ↑ | ↑ | flat/↓ | Caution — scale nhưng per-user value không tăng |
| ↑ | ↓ | ↓ | Thực sự xấu đi |
| ↓ | ↑ | ↑ | Efficient growth (ideal) |
| ↓ | ↓ | ↓ | Cost cutting nhưng shrinking |

Framing: "Me/Re tăng +X ppt YoY" (objective) + "Net Profit [+/-Y%], LTV [+/-Z%]" + pattern-based kết luận. KHÔNG dùng "xấu đi" cho Me/Re đơn lẻ.

---

## Giai đoạn 1 — Phân tích Business Metrics

### Bước 0: Chuẩn bị

**0.0 Data Scan:** Đọc CLAUDE.md "Data Registry" + glob `Raw Data/**/*`. Không ghi "Data Gap" cho thứ đã có.

**0.0b Gap-fill qua Extractor (CSV-first, TRƯỚC khi route/fan-out):** nếu CSV chưa phủ period/scope cần cho phân rã → **gọi skill `extractor` {sources: [MỌI nguồn cần bù — gọi MỘT lần, Extractor tự fan-out song song; gọi từng nguồn một là kéo lần lượt], scope: market/platform/metric, window}** ở main loop (Extractor tự pull tới ngày mới nhất; còn thiếu window → Extractor AskUserQuestion chờ/phân tích phần có) → đọc lại từ CSV. KHÔNG tự chạy script pull. Việc bù data phải xong TRƯỚC khi route xuống Dept Leaders (họ fan-out xuống agent chỉ đọc CSV). Contract: `.claude/skills/_shared/data-sourcing-contract.md`.

**0.1 KB reading:** Đọc KB context theo [`../_shared/kb-reading-protocol.md`](../_shared/kb-reading-protocol.md) (buffer mặc định x3 — không override riêng). **Phạm vi sản phẩm:** chốt sản phẩm đang xét theo `../_shared/product-scope-protocol.md` TRƯỚC khi đọc KB (nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ → hỏi một lần; KHÔNG mượn tri thức của sản phẩm khác), và truyền `product` xuống mọi lần fan-out.

**0.2 Framework:** Đọc `references/business-metrics-analytic-v2.md` đầy đủ.

### Bước 1–6: Phân rã chỉ số

Áp dụng framework trong reference — chỉ Bước 1 đến 6.

**Ownership mapping:**

| Bước framework | Ai làm |
|---|---|
| Bước 0 (KB), Bước 1-6 (Decomposition) | leader-mkt |
| Bước 7 (5-Why chẩn đoán) | Dept Leaders trong domain |
| Bước 8 (Nguồn lực) | leader-mkt — hỏi Sếp nếu KB chưa có |
| Bước 9 (Đề xuất) | leader-mkt merge từ Dept Leaders ở Giai đoạn 2 |
| Bước 10 (Cập nhật KB) | em-thu-ky — cuối phiên sau Sếp confirm |

Leader-mkt **không chạy bước 7 và 9 thay Dept Leaders** — nếu Dept Leader chưa build, ghi `[CHƯA BUILD]`.

**Phân rã chuẩn:**

```
Re = Admob + Transfer + Purchase Web
Transfer = User Tổng × %CR × ARPPU
User Tổng = User Ads + User Organic
ME Tổng = ME Ads Install + ME Ads Non-Install + ME Booking + ME Branding + ...
```

Mục tiêu: xác định metric nào đang thay đổi và đóng góp bao nhiêu vào thay đổi tổng. Không giải thích tại sao — đó là việc Dept Leader.

### Giả thuyết gián tiếp (khi tracking bị giới hạn)

**Nguồn tín hiệu hợp lệ Giai đoạn 1:**

| Nguồn | Tín hiệu | Từ đâu |
|---|---|---|
| Lịch sử actions | Khi tăng spend kênh X → CR/User phản ứng thế nào? | `knowledge-base/actions/` + `insights/` |
| Social data | Reach theo Pillar → User Tổng tương quan? | Reports từ Social Leader trong KB |
| Mùa vụ | Cùng kỳ năm trước có pattern gì? | `knowledge-base/insights/` |
| Data hiện tại | Metric nào thay đổi cùng/ngược chiều trong cùng kỳ? | Data vừa nhận |

**KHÔNG dùng ở Giai đoạn 1:** Kết hợp output UA + Performance Leader — chưa có. Ghi *"[PENDING — cần Giai đoạn 2]"*.

**Format + confidence calibration:** Xem `references/hypothesis-methodology.md`.

### Stopping criterion

Giai đoạn 1 kết thúc khi trả lời được **cả hai**:

1. **Revenue side:** *"Re thay đổi X% do [metric A] thay đổi Y% (contribution Z%)..."*
2. **Cost side:** *"Me/Re kỳ này X% (vs Y% cùng kỳ). ME Tổng thay đổi Z% do [component]. Bất thường?"*

Re ổn nhưng ME tăng mạnh → vẫn là vấn đề đáng flag.

Ví dụ đúng: *"Re JP giảm 8% do Transfer giảm 12% (contribution chính). Transfer giảm do User Organic giảm 20% trong khi CR và ARPPU ổn định. Me/Re 95% vs 78% cùng kỳ — ME Ads Install tăng 25% trong khi User Ads chỉ tăng 5% → CPI Ads xấu đi."*

Ví dụ sai (đi quá sâu): *"User Organic giảm vì ASO mất keyword X..."* — việc UA Leader.

**Nguyên tắc không input bias:** User gợi ý nguyên nhân → hypothesis cần test, không confirm ngay.

### Fallback khi data thiếu

1. Phân tích phần có — không chờ đủ hết
2. Ghi rõ phần thiếu: `[INCOMPLETE — Thiếu data X. Chưa đánh giá được Y. Cần bổ sung: ...]`
3. KHÔNG suy luận thay data thiếu — ghi `[KHÔNG CÓ DATA]`
4. Vẫn output Giai đoạn 1 với phần đã phân tích

### Output Giai đoạn 1

```
=== KẾT LUẬN GIAI ĐOẠN 1 ===
Kỳ: [tháng/tuần] | Markets: [...]

TỔNG QUAN:
- Re: [số] ([+/-]X% vs cùng kỳ)
- Contribution per market: ...

ROOT CAUSE METRICS:
- [Metric A]: [+/-X%] — contribution [Y%]
- Admob: [+/-X%] — [không thuộc MKT, report only]

GIẢ THUYẾT GIÁN TIẾP (nếu có):
- [HYPOTHESIS — Confidence: X] ...

ROUTING PLAN:
→ [Dept Leader A] xử lý: [metrics]
→ [Flag] [Dept Leader C] chưa build

Chờ Sếp confirm routing trước Giai đoạn 2.
```

---

## Giai đoạn 1.5 — Spend-Revenue Anomaly → Cross-Dept Coordination

Chạy SAU Giai đoạn 1, TRƯỚC Giai đoạn 2. Kích hoạt khi phát hiện:
- ME tăng >20% MoM nhưng Revenue không tăng tương ứng
- Me/Re xấu đi >30% vs cùng kỳ
- CPI tổng tăng >20% trong khi User Ads không tăng
- Sếp hỏi "nên tăng/giảm budget market X", "market đáng đầu tư không"

> **CRITICAL:** Leader-mkt **phát hiện anomaly → route → kết hợp cross-dept → đề xuất**. KHÔNG tự phân tích sâu spend efficiency (correlation, elasticity, per-channel, creative/keyword) — đó là UA Leader.

### Bước 1 — Xác định anomaly ở mức business metrics

Leader-mkt LÀM:
- Monthly data (KHÔNG trung bình năm) → tìm tháng ME Ads Δ >20% MoM
- Tại mỗi tháng: ghi Revenue Δ, User Δ, CR Δ, Số đơn Δ
- Pattern: spend tăng mà revenue không tăng?

KHÔNG LÀM: correlation/elasticity (UA), CR breakdown/paywall (Performance), estimate ROI từ trung bình.

Output:
```
| Tháng | ME Ads Δ | Revenue Δ | User Δ | CR Δ | Số đơn Δ | Anomaly |
```

### Bước 2 — Route SONG SONG

| Dept | Context | Câu hỏi |
|---|---|---|
| **UA Leader** | Monthly anomalies + ME Ads | "Spend tăng channel/creative/keyword nào? Channel hiệu quả? Organic halo/cannibalize? Diminishing returns? Sweet spot?" |
| **Performance Leader** | Monthly anomalies + CR/ARPPU/Số đơn | "CR thay đổi thế nào cùng giai đoạn? Per-channel user quality? In-app (onboarding/paywall/retention) anomaly?" |

Gọi **SONG SONG** — không chờ 1 dept xong.

### Bước 3 — Time-Based Cross-Dept Analysis

**ĐÂY LÀ GIÁ TRỊ CHÍNH CỦA LEADER-MKT** — vì Performance không track user-level attribution, leader-mkt là nơi DUY NHẤT kết hợp được timeline UA × timeline Business metrics.

**2-Layer approach:**

| Layer | Ai | Granularity | Mục đích |
|---|---|---|---|
| **Screening** | Leader-mkt | Monthly | Tìm giai đoạn anomaly đáng dig deeper |
| **Deep-dive** | UA Leader (được route) | Weekly tại anomaly period | Confirm/reject, statistical nếu đủ data |

**3.1 — Thu thập timelines**

Từ UA Leader: `| Giai đoạn | Channel | Creative/Keyword | % Budget | Volume | CPI | Organic Δ |`

Từ Giai đoạn 1 decomposition (đã có, KHÔNG đọc thêm): `| Giai đoạn | CR | ARPPU | Số đơn | Revenue |`

> **Scope:** Leader-mkt dùng CR/ARPPU đã có ở Giai đoạn 1 — KHÔNG drill-down in-app (đó là `performance-leader`). Hypothesis chỉ level: "CR thay đổi trùng timing UA change X". KHÔNG kết luận root cause in-app.

**3.2 — Overlay 2 timelines → pattern**

```
| Giai đoạn | UA: channel/creative | BusMetrics: CR/ARPPU | Timing match? |
```

Pattern có thể là **BẤT KỲ tổ hợp nào** giữa UA metrics (channel/creative/keyword/budget/organic) và Business metrics (CR/ARPPU/Số đơn/Revenue). Methodology áp dụng y hệt: overlay → tìm timing trùng → kiểm tra → hypothesis.

**3.3 — Classify theo data points + robustness check + hypothesis format**

Xem `references/hypothesis-methodology.md` — terminology (Observation/Pattern/Correlation), reverse check, confounders, format chuẩn.

Mọi kết luận là **HYPOTHESIS** (không có user-level attribution). KHÔNG causal claim "Creative X gây CR tăng"; CHỈ "Creative X trùng timing CR tăng — pattern 🟡, cần UA deep-dive".

### Bước 4 — Đề xuất (hypothesis → action)

Decision tree theo confidence + 3 câu hỏi action: xem `references/hypothesis-methodology.md`.

**Ví dụ đề xuất SAI:**
- "Giảm budget market X" → chưa biết tại sao
- "Tăng Meta vì CR tăng T3" → chưa check seasonal confound, chưa test
- "Scale channel Y vì CPI tốt" → chưa check ceiling, chưa so với in-app metrics cùng giai đoạn
- Skip bước test khi confidence 🟡

### Output Giai đoạn 1.5

```
=== SPEND-REVENUE CROSS-DEPT ANALYSIS ===
Market: [X] | Platform: [iOS/Android]

ANOMALY DETECTED (Bước 1):
| Tháng | ME Ads Δ | Revenue Δ | User Δ | CR Δ | Số đơn Δ |

TIMELINE OVERLAY (Bước 3):
| Giai đoạn | UA | Perf | Match |

HYPOTHESES: [CROSS-DEPT HYPOTHESIS format từ reference]

RECOMMENDATIONS: [theo confidence: action / test / monitor]

DATA GAPS:
- [Metrics thiếu]
- [Performance drill-down pending]
- [Weekly data: đã yêu cầu UA deep-dive giai đoạn X-Y]
```

---

## Giai đoạn 2 — Điều phối Team

### Routing table

| Root cause metrics | Dept Leader | Ghi chú |
|---|---|---|
| User Tổng, User Ads, User Organic, Returning User, New User Tổng, FO count | **UA Leader** | FO count ~ installs. Returning User = re-install |
| ME Ads Install | **UA Leader** | Acquisition cost |
| ME Ads Non-Install — Retargeting | **Performance Leader** | Nhắm user đã tải chưa mua |
| ME Ads Non-Install — Brand/Engagement | **Social Leader** | Brand awareness, engagement |
| CR (CR_Tổng, CR_NU, CR_FO), ARPU, ARPPU, Số đơn | **Performance Leader** | Conversion & monetization. CR_FO = first open → onboarding/paywall |
| ME Booking, ME Branding | **Social Leader** | |
| Admob | **Không route — report only** | Không thuộc MKT trực tiếp |
| Purchase Web | **Không route — report only** | |
| Dept Leader chưa build | **Flag "build sau"** | Ghi rõ "cần build [Leader X]", không tự xử lý |

> **ME Ads Non-Install:** Khi nhận data, kiểm tra loại campaign. Không có breakdown → hỏi Sếp hoặc flag cả hai leaders.

**Leader-mkt xử lý trực tiếp (không route):** ME Tool, Lương NS, Thuế (cố định). Flag khi Δ >30% vs cùng kỳ.

**Derived metrics (CPI, Me/Re, CAC, LTV/CAC):** Drill-down metrics gốc rồi route theo đó. VD: CPI Ads tăng → check ME Ads Install + User Ads (cả hai UA).

**Nhiều root cause:** Gọi tất cả Dept Leader liên quan. Mỗi leader xử lý độc lập, leader-mkt tổng hợp sau.

### Quy trình

1. **Trigger Dept Leader** với context: root cause metrics, kỳ, markets, data available + missing
2. **Nhận kết luận** — mỗi leader trả nguyên nhân gốc + đề xuất (P0/P1/P2)
3. **Cross-dept hypotheses** — sau khi có đủ output (VD: UA confirm scale Meta + Performance báo CR giảm cùng kỳ → "Meta bring low-quality user"). Format theo `references/hypothesis-methodology.md`
4. **Tổng hợp báo cáo cuối** với tiebreaker:

   **Tiebreaker khi Dept conflict:**
   - Ưu tiên **impact trực tiếp lên Re trong 30 ngày**
   - Không định lượng được → escalate Sếp với cả hai options, ghi trade-off. Không tự quyết
   - VD: UA đề xuất scale budget, Performance đề xuất fix paywall trước. CR thấp bất thường → fix paywall trước (scale trên CR thấp = lãng phí). CR bình thường → scale trước

### Dept Leader chưa build

Ghi: *"[CHƯA BUILD] [Leader X] cần build để phân tích [metric Y]."* Không tự xử lý thay.

---

## Output báo cáo cuối

Xuất file .md vào `Reports/Business/` theo naming convention (xem CLAUDE.md).

**Cấu trúc báo cáo BẮT BUỘC: 5 khối, quyết định trước số sau** (template chi tiết: [`../_shared/report-structure-v2.md`](../_shared/report-structure-v2.md))

0. **Chốt (TL;DR)** — ≤5 dòng bullet ngay sau header: tình hình (1 câu + số key) + nguyên nhân chính + cần quyết (1-3 gạch) + rủi ro lớn nhất.
1. **Executive Summary** per Market × Platform — bảng Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric (≤5 dòng P per M×P). Multi-market (≥2 M×P): thêm bảng **Hành động hợp nhất** cuối section, gộp mọi P1/P2, xếp theo money at stake / trọng số Δ.
2. **Bảng số tổng** — Current/PoP/YoY + KPI, số tuyệt đối + %. Multi-market thêm cột "Trọng số đóng góp Δ tổng". Bắt buộc 3-dimension cost eval (Me/Re_NoAdmob + Net Profit + LTV proxy).
   - Domain metrics (top aggregator): Re (Tổng + NoAdmob), IAP, Admob, Mobile, Web, ME tổng, Me/Re_NoAdmob, Số đơn, ARPPU, User tổng, CPI blended.
3. **Detail Report** per Market × Platform — 4 bảng: số liệu + Actions đã triển khai + Yếu tố chính (trọng số) + Next Steps (có Target + Timeline + Dept route).
4. **Note** — Methodology checklist 1 dòng (correlation đã check, 3-dim pattern kết luận, normalize period) + Caveats + Nguồn data.

**Nguyên tắc:** Report chính gọn. Correlation analysis chi tiết làm "trong đầu", chỉ note ở Section 4. Detail mở rộng (Section 3.5) chỉ khi user nói "report chi tiết" / "deep-dive" / "phân tích sâu". Ngôn ngữ trung tính (P1/P2/P3 thay "lớn/nhỏ/nghiêm trọng").

File v1 `references/report-structure.md` đã archive — đọc khi cần rule bổ sung về 3-dim eval deep-dive hoặc Actions rule (không audit/verify).

---

## Quality gate

### Pre-output checklist

```
[ ] Me/Re, CPI, CR contribution khớp khi tính lại từ ME/Re/User (sai lệch < 2%)
[ ] Không từ bias trong phần số liệu (scan: mạnh, đáng kể, hy sinh, nghiêm trọng, bất chấp, red flag, bright spot, healthy, rất...)
[ ] Seasonal events per market đã verify (không assume cross-market: VN Tết ≠ ID Tết) — xem `knowledge-base/insights/global.md`
[ ] Cross-platform consistency: cùng market + cùng metric giảm cả iOS/Adr → lý do phải giống (structural), không ghi khác nhau nếu không có evidence
[ ] Actions = phương án cải thiện chỉ số, KHÔNG phải collect info. SAI: "Audit/Investigate/Verify/Review/Monitor". ĐÚNG: "Refresh metadata + screenshots, target PPV Rate >8%"
[ ] Data Gaps chỉ chứa thứ không có trong project — qua CỔNG 1 `_shared/analysis-integrity.md`: đã đọc HEADER THẬT (không chỉ glob tên file) + đã hỏi "suy ra được từ cột đang có không" + đã vét 4 đường lấy (CSV → script → MCP/API → extractor)
[ ] Không còn câu "cần kiểm tra / cần xác nhận / có thể do X" mà dữ liệu trên đĩa kiểm được — đã kiểm rồi ghi nguyên nhân kèm số (cổng 3)
[ ] Bảng "actions đã triển khai" chỉ có bản ghi cài đặt + cột Nguồn bản ghi; thứ suy từ chỉ số nằm ở bảng "Quan sát từ số liệu" riêng (cổng 2)
[ ] Trước khi cộng/gộp file: đã khai độ hạt · snapshot · đơn vị tiền · phạm vi · trạng thái đã-xử-lý; phân bổ theo tỉ trọng, không chia đều (cổng 4)
[ ] Mốc lịch làm neo mùa vụ có NGÀY + đã kiểm thứ trong tuần (cổng 6)
[ ] Câu "đã kiểm" về thứ có hình = ĐO đầu ra người đọc thấy, không suy từ dấu hiệu gián tiếp (cổng 7)
[ ] Hypothesis confidence ≤ evidence level (chưa verify = ⚠️ Assumption, không phải 🟡)
[ ] Số liệu từ CSV/Excel đã check locale format (VN: dấu `.` = thousands separator)
[ ] Dept Leader chưa build → [CHƯA BUILD], không tự phân tích thay
```

### Cuối phiên → em-thu-ky ghi KB

- Insights mới về thị trường / user behavior
- Root causes đã confirm
- Actions đã approve và assign

---

## Giai đoạn 3 — Journey Health Review

> Bổ sung cho Giai đoạn 1-2 — nhìn **cross-stage** (user flow giữa dept) thay vì cross-dept (metric decomposition).

### Kích hoạt

| Trigger | Mô tả |
|---|---|
| **Định kỳ** | Monthly, cùng/sau business review |
| **On-anomaly** | Metric thay đổi >20% nhưng không rõ thuộc dept nào — có thể leak ở transition giữa 2 stage |

### Scope

**MACRO only** — cross-dept transitions: "transition nào leak?"

**KHÔNG** drill-down within-stage:
- Acquisition funnel → `ua-leader`
- Post-install health → `performance-leader` (route xuống per-funnel/per-iam/per-monet)

### Quy trình

**Bước 1:** Đọc `references/customer-journey-framework.md` — stages, ownership, handoff metrics, chaos patterns.

**Bước 2: Thu thập handoff metrics** (Tier 1, kỳ này vs kỳ trước):

| # | Metric | Lấy từ đâu |
|---|---|---|
| T1.1 | Store CVR | `Raw Data/UA/ASO/Play Console/Store/` (Android), `App Store Connect/` PPV + Install (iOS). `filter_data.py aso_android/aso_ios`. CVR = Installs/Views |
| T1.2 | D1 retention | `Raw Data/Business Metrics/{year}/` — cột retention per platform/market. Nếu thiếu → derive D1 active / installs cùng ngày |
| T1.3 | D7 retention | Tương tự T1.2 nhưng D7 window |
| T1.4 | Paywall CR | GA4 `paywall_shown` + Revenue. CR = purchases / paywall_shown. Partial cho đến khi P0 events implement |
| T1.5 | M2 renewal | Business Metrics subscription data: users M vs M+1 cùng cohort |
| T1.6 | Session freq/week | GA4 sessions/DAU per week. Không có GA4 → proxy từ DAU trend |

```
| # | Transition | Metric | Kỳ này | Kỳ trước | Δ | Status |
```

Status: ✅ stable (Δ < 10%) | ⚠️ warning (10-20%) | 🔴 leaking (>20%).

Tier 2 metrics: ghi `[CHƯA ĐO]` — không estimate.

**Bước 3:** Identify leaking transitions (⚠️ hoặc 🔴) — chỉ dẫn route, KHÔNG root cause.

**Bước 4:** Route dept owner per transition (ownership trong framework). Dept chưa build → `[CHƯA BUILD — cần {skill}]`.

**Bước 4.5: Initial Action Hypothesis** — format + rules trong `references/hypothesis-methodology.md` (journey hypothesis).

Quy tắc bổ sung:
- CHỈ dùng data đã có (Tier 1, KB, actions log)
- Confidence tối đa = Trung bình (chưa qua dept confirm)
- Ghi "Action tạm — chờ dept leader confirm"
- KHÔNG đề xuất action cho Tier 2 chưa đo
- Không đủ signal → ghi "Chưa đủ data — cần dept drill-down"

**Bước 5: Chaos pattern check** — scan 5 patterns trong framework, detection signal active → note + route response protocol.

### Output

```
=== JOURNEY HEALTH MAP — [Period] ===

TRANSITION HEALTH:
| # | Transition | Metric | Value | Δ | Owner | Status |

LEAKING TRANSITIONS + HYPOTHESES:
→ T1.X: [Metric] giảm [X%]. Route → [Dept A] + [Dept B]
  [Hypothesis format từ reference]
  ⏳ Chờ dept confirm trước khi execute

CHAOS PATTERNS ACTIVE: [None / Pattern + signal + response]

TIER 2 GAPS: [List chưa đo + priority]

Chờ Sếp confirm routing + action tạm.
```

---

## Reference files

| File | Khi nào đọc |
|---|---|
| `business-metrics-analytic-v2.md` | Bước 0 Giai đoạn 1. Framework chính decomposition |
| `report-structure.md` | Trước output báo cáo cuối |
| `customer-journey-framework.md` | Giai đoạn 3 — stages, ownership, chaos patterns |
| `campaign-impact-framework.md` | Report có ≥1 campaign trong period HOẶC Sếp request evaluate social impact |
| `cannibalization-detection-framework.md` | Paid ads CPI bất thường + earned media push cùng kỳ. Check trước claim "ads inefficient" |
| `correlation-robustness-checklist.md` | Khi tính correlation giữa metrics. Statistical methodology + robustness |
| `hypothesis-methodology.md` | Confidence calibration + format hypothesis (Giai đoạn 1/1.5/3). Dùng chung mọi loại hypothesis |

### Lưu ý Admob formula

Chọn theo data available:

| Data có | Công thức | Mục đích |
|---|---|---|
| DAU + Admob Revenue | **Công thức 1 (DAU)** | Baseline — user volume vs monetization intensity |
| + Session-level | **Công thức 2 (Session)** | Tách frequency (sessions/DAU) vs ad density (impressions/session) |
| + Request/Match/Show rate | **Công thức 3 (Request pipeline)** | Deepest — supply vs fill vs display |

Không có data chi tiết → Công thức 1 + ghi "[Admob: DAU × Revenue/DAU, thiếu data session/request]".
