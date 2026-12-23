# Cấu trúc báo cáo Leader MKT — v1 (ARCHIVE)

> **[DEPRECATED 2026-04-20]** Canonical template đã chuyển sang [`../../_shared/report-structure-v2.md`](../../_shared/report-structure-v2.md) — cấu trúc 5 khối (Chốt → Executive Summary → Bảng số tổng → Detail Report → Note).
>
> File này giữ làm **archive reference** cho các rule bổ sung vẫn áp dụng:
> - Khung đánh giá chi phí 3 chiều (Me/Re_NoAdmob + Net Profit + LTV proxy) — đã inline sang v2 nhưng v1 có pattern judgment chi tiết hơn.
> - Quy tắc Actions đề xuất (không audit/verify, always → cải thiện chỉ số).
> - Re scope disambiguation (AskUserQuestion đầu phân tích).
>
> Đọc file này khi cần deep-dive 1 trong các rule trên. KHÔNG dùng template Per Market của v1 (đã bị thay thế bởi v2 Section 3 template).

---

## Tổng quan

Báo cáo gồm 2 phần chính:
1. **Executive Summary** — Sếp đọc nhanh, nắm toàn cảnh
2. **Per Market** — Chi tiết từng thị trường, tách theo platform, đánh giá + đề xuất ngay mỗi platform

---

## Scope bắt buộc xác định TRƯỚC phân tích

**Rule mới:** Đầu mỗi request Leader MKT report, **BẮT BUỘC dùng AskUserQuestion hỏi Re scope:**
- Re = All (Transfer + Admob + Web)
- Re = Transfer + Web (loại Admob)
- Re = Transfer only (loại cả Admob và Web — MKT core scope, default khuyến nghị)

**Me/Re mặc định = Me/Re_NoAdmob** = ME Tổng / (Re - Admob). ME là MKT spend → denominator phải là Re mà MKT tạo ra.

**Admob ở Caveat**, không analyze như driver. Route Product (report only).

**3-dimension cost evaluation (BẮT BUỘC, không judgment Me/Re một chiều):**
1. Me/Re_NoAdmob (ratio)
2. Net Profit = Re_NoAdmob - ME (absolute)
3. LTV proxy = Transfer / User Tổng (per-user value trend)

Pattern judgment:
- Me/Re ↑ + Net ↑ + LTV ↑ = Growth investment profitable
- Me/Re ↑ + Net ↑ + LTV flat/↓ = Caution (scale nhưng per-user value không tăng)
- Me/Re ↑ + Net ↓ = Thực sự xấu đi
- Me/Re ↓ + Net ↑ + LTV ↑ = Efficient growth (ideal)

---

## Phần 1: Executive Summary

Tổ chức **Per Market × Platform** (iOS / Adr / Web riêng, KHÔNG gộp platform). Mỗi block gồm 5 phần cố định:

### 1.1 Per [MARKET] [PLATFORM] — 5 phần bắt buộc

**(a) Tổng Re tăng/giảm:**
- Số tuyệt đối (VND) + % — cả **PoP daily avg** + **YoY** (quy tắc double compare).

**(b) Nguồn drive:**
- Transfer / Admob / Web đóng góp bao nhiêu % vào thay đổi tổng (ví dụ "Admob -45% YoY chiếm ~70% của Re drop").

**(c) Chỉ số impact (có trọng số):**
- CR / User / ARPPU / Số đơn / DAU / ad density... Liệt kê **tất cả** chỉ số drive, nếu nhiều → ước tính % contribution mỗi yếu tố.

**(d) Decomposition → Route dept (BẮT BUỘC kèm lý do ước đoán):**

Leader MKT **tự đặt hypothesis lý do Δ** cho mỗi driver trước khi route — KHÔNG chỉ ghi "cần dept leader drill-down". Format bảng:

| Driver metric | Lý do ước đoán (từ data + KB) | Route | Dept cần làm gì |
|---|---|---|---|

Ownership:
- CR, ARPPU, Số đơn, paywall, retention → **Performance Leader**
- User Ads, User Organic, CPI, paid channel → **UA Leader** (scope: User + Cost Ads)
- ME Non-Install brand, Booking, Branding → **Social Leader**
- Admob, ad placement, eCPM → **Product (report only)**

**Performance Leader status:** Skill đã có. Khi Performance Leader **chưa có kết luận chính thức** cho 1 driver → flag `[Performance Leader chưa tìm ra lý do]` + Leader MKT tự đặt hypothesis. KHÔNG dùng label `[CHƯA BUILD]` (sai — skill đã tồn tại).

**(e) Phương án cải thiện (BẮT BUỘC 4 thành phần per action):**

| # | Action | Cải thiện chỉ số | Mechanism (tại sao work) | Success metric + timeline |
|---|---|---|---|---|

- **Action:** cụ thể, không phải audit/verify/investigate
- **Cải thiện chỉ số:** gắn với metric đo lường được
- **Mechanism:** lý do logic/evidence tại sao action tác động metric (dựa trên data, KB insight, hoặc industry benchmark)
- **Success metric + timeline:** con số cần đạt sau X tuần

### 1.2 Web platform nhỏ

Nếu Web Re < 5% Re market → ghi 1 dòng tóm tắt, không đủ 5 phần.

### 1.3 Actions đã triển khai trong kỳ + kết quả

Cuối Exec Summary. Bảng liệt kê actions đã triển khai (từ KB actions/ hoặc Sếp confirm) + kết quả đo được (hoặc "chưa đo được" + timeline).

### 1.4 Tóm tắt phương án (end of Exec Summary)

Bảng next step per market × platform: chỉ số cần cải thiện → action → timeline → dept. Đây là master list quyết định.

---

## Phần 2: Per Market

### Template 1 market

```markdown
## [MARKET] — [Position: Dominant/Contender/Challenger/GTM]

### Tổng quan

| Chỉ số | T hiện tại | Kỳ trước | YoY | MoM |
|--------|-----------|---------|-----|-----|
| Re Tổng | | | | |
| CR Tổng | | | | |
| User Tổng | | | | |
| ME Tổng | | | | |
| Me/Re | | | | |

### iOS

**Bảng chỉ số:**

| Chỉ số | Giá trị | YoY | Ghi chú |
|--------|---------|-----|---------|
| Re | | | |
| — Admob | | | [Phân tích riêng: DAU × Revenue/DAU] |
| — Transfer (IAP + Mobile) | | | [Phân tích riêng: User × CR × ARPPU] |
| — Web | | | |
| CR | | | |
| ARPPU | | | |
| User Tổng | | | |
| — User Ads | | | |
| — User Organic | | | |
| Số đơn | | | |
| ME Tổng | | | |
| — ME Ads Install | | | |
| Me/Re | | | |
| CPI Ads | | | |

**Đánh giá lý do tăng giảm:**

Re thay đổi [+/-X%] do:

| Yếu tố | Contribution | Chi tiết |
|---------|-------------|---------|
| [Chỉ số A] | ~X% | [Giải thích] |
| [Chỉ số B] | ~Y% | [Giải thích] |

Nếu nhiều chỉ số → liệt kê TẤT CẢ với trọng số ước tính.

**Đánh giá yếu tố gây nên (từ Dept Leaders):**

| Dept | Kết luận | Confidence |
|------|---------|-----------|
| UA Leader | [Kết luận] | [✅/🟡/⚠️] |
| Social Leader | [FLAG — cần bổ sung] + hướng đề xuất sơ bộ | — |
| Performance Leader | [FLAG — cần bổ sung] + hướng đề xuất sơ bộ | — |

**Actions đề xuất cho iOS:**

| # | Cải thiện chỉ số | Action | Timeline | Dept |
|---|-----------------|--------|----------|------|
| 1 | | | | |

### Android

[Cấu trúc tương tự iOS: bảng chỉ số → đánh giá → đề xuất]

### Web

[Nếu data đáng kể → cấu trúc tương tự. Nếu không → 1 dòng: "Web Re = X, chiếm Y% — không phân tích chi tiết."]
```

---

## Quy tắc

1. **Đánh giá + đề xuất NGAY dưới mỗi platform** — không gom đánh giá ra cuối market. Mỗi platform block = số liệu + lý do + action, đọc xong 1 platform là hiểu hết.
0. **YoY seasonal check (BẮT BUỘC trước khi phân tích)** — check sự kiện di động (Tết, Ramadan, Golden Week...) có rơi vào kỳ phân tích không. Nếu có → ghi caveat, ước lượng inflate/deflate. Xem SKILL.md mục "Nguyên tắc phân tích" cho checklist đầy đủ.
2. **Tách Admob và Transfer riêng** khi phân tích Revenue — Admob là report only (không thuộc MKT), Transfer là core business metric
3. **Per Platform bắt buộc** (iOS, Adr, Web) — giúp thấy platform nào drive, platform nào drag
4. **Platform data nhỏ** (Re < 5% tổng market) → ghi 1 dòng, không bảng đầy đủ
5. **Trọng số contribution** khi nhiều yếu tố → ước tính % contribution mỗi yếu tố
6. **Dept Leader chưa có output** → ghi `[FLAG — cần bổ sung]` kèm hướng đề xuất sơ bộ từ data đã có
7. **Actions phải gắn với chỉ số cụ thể** — "cải thiện chỉ số nào" + "bằng action gì" + "timeline"

### Quy tắc Actions đề xuất (QUAN TRỌNG)

**Actions phải là phương án CẢI THIỆN chỉ số, KHÔNG phải bước thu thập thông tin.**

- SAI: "Audit ASO listing", "Đo ROI Campaign", "Verify CR sustainability", "Investigate AppReferrer"
- ĐÚNG: "Cải thiện Store Listing TW: refresh metadata + screenshots → target PPV Rate >8%"

**Quy trình:**
1. **Thông tin thiếu → tự tìm hoặc hỏi user TRƯỚC khi đề xuất.** Nếu đã có data (ASC, Paid Ads, Social...) → tự phân tích trong quá trình làm báo cáo, không để thành action.
2. **Nếu user xác nhận không có data** → đặt Hypothesis + phương án kiểm tra.
3. **Nếu chưa biết điều kiện** → ghi cả 2 nhánh hành động:
   ```
   Cải thiện User Organic TW:
   → PPV Rate hiện tại 6.5% (thấp) → refresh metadata: title nhấn mạnh [keyword], subtitle bổ sung [USP]. Refresh 3 screenshots đầu theo hook [X].
   → Nếu sau refresh PPV Rate vẫn <8% → test icon mới + app preview video
   ```
4. **Không bao giờ** để "Audit" hoặc "Review" là action cuối cùng — audit là bước giữa, action cuối phải là thay đổi cải thiện.
