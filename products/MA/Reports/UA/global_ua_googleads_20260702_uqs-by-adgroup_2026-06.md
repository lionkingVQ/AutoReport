# BÁO CÁO UQS THEO AD GROUP — Google UAC (Android) — Cohort 01–24/6/2026

**Ngày báo cáo:** 2026-07-02 (v3 — retention đã sửa tận gốc = active-return; v2 tích hợp phản biện The Evil, verdict v1 = Weak 4/10)
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** UQS framework `uac-user-quality-scorecard.md` v1.5 + GA4 per-ad-group extract
**Period:** Cohort cài đặt **2026-06-01 → 2026-06-24** (Android); quan sát hành vi tới 2026-07-01 (cắt 24/6 để mọi cohort đủ D3; 25–30/6 loại vì chưa đủ horizon + trùng đợt mở ad group spillover ~24/6)
**Nguồn:** GA4 `analytics_151427231` (`scripts/uqs_adgroup_extract.py`, 24,8 GiB) · `uqs_by_adgroup_ALL_android_2026-06.csv` · Google Ads adgroup daily
**Scope:** Google UAC, **chỉ Android** (iOS không tách nguồn tới ad group). Trọng số UQS: Activation 45 / Onboarding 25 / Retention D1-D3 20 / Monetization 10.

---

## 0. Bản này TRẢ LỜI và KHÔNG trả lời điều gì (đọc trước)

| ✅ Trả lời được (dữ liệu đủ) | ❌ KHÔNG trả lời được (dữ liệu chưa đủ — không kết luận) |
|---|---|
| User UAC Android có phải người thật + có dùng app không (onboarding, touch) | **Ad group nào "tốt/kém" hơn** — khác biệt giữa các ad group trong cùng thị trường **gần như KHÔNG đạt ý nghĩa thống kê** (CI chồng lấn), không xếp hạng được |
| Chất lượng ở đâu trên funnel: có mở từ điển (touch) vs có tra đủ ≥3 từ (activation/depth) | **Nên dồn/cắt ngân sách ad group nào** — không có số chi phí đáng tin (CPI export ~0,01, bỏ) + UAC tối ưu ở cấp **campaign** không phải ad group |
| Phần nào của activation thuộc UA (touch) vs Product/UX (depth) | **Tier chính thức S/A/B/C/D per ad group** — thiếu ≥2 kỳ lịch sử cấp ad group + nhiều nhóm <500 install |
| So sánh tương đối trong từng thị trường (kèm khoảng tin cậy) | **Chất lượng cross-market** — framework cấm so cross-market (intent + hành vi tra từ khác theo ngôn ngữ đích) |

> **Kết luận điều hành:** đây là **bản chẩn đoán chất lượng user** để định hướng *cần đo/test gì tiếp*, **KHÔNG phải lệnh phân bổ ngân sách**. Mọi hành động ngân sách bị chặn tới khi có (1) số chi phí per ad group/campaign, (2) cột guardrail chống-gài (D3 của nhóm đã-activation), (3) xác nhận cấu trúc campaign.

---

## 1. Bảng số tổng (mức thị trường)

Cohort: **27.277 install Android UAC** (01–24/6). Attribution tới ad group phủ >96% (unattributed 1,3–3,2%, loại khỏi so sánh).

| Thị trường | Install | Onboarding | **Touch** (mở từ điển ≥1) | **Activation** (tra ≥3 từ /3 ngày) | **Depth = act/touch** | **Retention D1/D3/D7%** (active-return) | Paywall | Paid CR 7d (≈ số mua) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ID | 17.200 (63%) | 92,9% | 31,2% | 12,3% | **39,5%** | 17,5 / 7,9 / 4,2 | 55,8% | 0,1% (~22) |
| JP | 4.889 (18%) | 84,0% | 37,6% | 20,2% | **53,8%** | 21,5 / 12,7 / 10,4 | 29,8% | 0,4% (~20) |
| VN | 3.438 (13%) | 94,3% | 42,7% | 21,8% | **51,0%** | 21,6 / 11,3 / 9,3 | 49,5% | 0,2% (~7) |
| TW | 1.310 (5%) | 81,6% | 34,0% | 18,2% | **53,4%** | 16,6 / 9,7 / 6,5 | 24,0% | 0,7% (~9) |
| US* | 440 (2%) | 93,2% | 34,3% | 14,3% | **41,7%** | 12,7 / 5,0 / 3,0 | 33,2% | 0% (0) |

\* US: cả thị trường < min-N 500 → **chỉ tham khảo**, không so ngang hàng thị trường đủ mẫu.

> **Retention (v3) = active-return** (chỉ đếm event chủ động: mở app / màn hình / thao tác; loại event thụ động `aud_*`/`notification_*`/`app_update`). Đây là **số chuẩn**, KHÔNG còn caveat. Con số cũ "đếm-mọi-event" (D1 ~96–98%) đã bị bơm ~5× bởi event hệ thống GA4 — đã sửa tận gốc trong mọi script (xem Note). Đường cong giờ hợp lý (D1>D3>D7); JP/VN retain cao nhất, US thấp nhất — **trùng hướng với activation**, củng cố chéo phần đọc chất lượng thị trường.

**Phát hiện chính (đã sửa từ v1 — đây là điểm The Evil bắt đúng):** Activation thấp không đồng nghĩa "UA kéo user kém". Tách 2 tầng cho thấy **`depth_conv` phân cụm theo THỊ TRƯỜNG chứ không theo ad group**: {ID, US} ~40% vs {JP, VN, TW} ~51–54%. Phân rã khoảng cách ID↔JP (log-decomposition): **~62% do depth** (user CÓ mở từ điển gần bằng JP nhưng tra <3 từ rồi dừng — thuộc **Product/UX + độ phù hợp của ngưỡng "≥3 từ/3 ngày" với thị trường beginner**) và **~38% do touch** (ít mở từ điển hơn — phần gần với UA/intent hơn). → **Phần lớn khoảng cách activation của ID KHÔNG nằm trong tầm UA.**

---

## 2. Dữ liệu ỦNG HỘ gì / KHÔNG ủng hộ gì

| # | Phát biểu | Trạng thái | Bằng chứng |
|:---:|---|:---:|---|
| 1 | User UAC Android là người thật, cổng validity đạt | **Ủng hộ (có điều kiện)** | Onboarding (proxy HomeScr_Show) 81–96%. *Điều kiện:* proxy nới lỏng, chỉ nói về phần user QUA được onboarding; chưa loại giả thuyết install kém chất lượng ở phần rớt sớm (ID CTR 5,3% + Paid CR 0 → giữ ngỏ, chưa scan). |
| 2 | Activation (tra ≥3 từ) là điểm thấp toàn kênh (10–22%) | **Ủng hộ (mô tả)** | Đúng như số. Nhưng KHÔNG kết luận nhân quả "UA kéo kém" (xem #3–#4). |
| 3 | Khoảng cách activation giữa thị trường chủ yếu do **depth (Product/UX)**, không phải UA | **Ủng hộ** | depth_conv cụm theo thị trường (ID/US ~40% vs JP/VN/TW ~52%); ~62% gap ID↔JP là depth. |
| 4 | Ad group A "tốt hơn" ad group B trong cùng thị trường | **KHÔNG ủng hộ** | z-test 2 tỉ lệ: hầu hết cặp **n.s.** (TW Từ điển vs Học tiếng Nhật p=0,29; VN mọi cặp p>0,4; US p=0,16). CI chồng lấn. Chỉ 2 ngoại lệ đạt sig: ID *JLPT-ID* thấp hơn ID *SSW* (p=0,035), JP *Dịch & Tra cứu* thấp hơn nhóm dẫn (p=0,001, nhưng THIN 460). |
| 5 | "ID keyword rẻ/rộng → kéo user lệch intent" (claim v1) | **RÚT** | (a) "rẻ" không verify được (cost export không đáng tin); (b) confound ngược: ID onboarding 92,9% > JP 84,0% (giữ user tốt hơn, ngược "user rác"); (c) 62% gap là depth = Product. Đây là Fundamental Attribution Error → gỡ. |
| 6 | Paid CR ~0 ở ID = "WTP thị trường ID thấp" (claim v1) → route Product "market pessimism" | **RÚT / đổi hướng** | Số mua tuyệt đối 7 ngày là vài chục (nhiễu), maturity monetization của framework = 31 ngày. r(paywall_reach, paid_cr) ≈ −0,63 + paywall chạm nhiều hơn activation → **giả thuyết cạnh tranh: paywall bung sớm** (trước khi user kịp trải nghiệm tra từ) gây ĐỒNG THỜI activation thấp + CR~0. Cần kiểm thứ tự event, không kết luận WTP. |

---

## 3. Chi tiết

### 3.1 UQS raw theo ad group (Android, cohort 01–24/6) — kèm khoảng tin cậy

`touch` = mở từ điển ≥1 · `act` = tra ≥3 từ/3 ngày (**45% điểm**) · `CI act` = Wilson 95% · `depth` = act/touch (tỉ lệ toucher tra đủ) · **THIN** = <500 install. Chỉ liệt kê ad group ≥100 install.

| Thị trường | Ad group | Install | onb% | touch% | **act%** | **CI act (95%)** | depth% | D1/D3% | Ghi chú |
|---|---|---:|---:|---:|---:|:---:|---:|---:|---|
| ID | Từ điển - ID | 8.811 | 95 | 31,9 | 12,6 | 11,9–13,3 | 39,5 | 17,3 / 7,7 | volume lõi |
| ID | Sổ tay từ vựng - ID | 5.956 | 95 | 32,8 | 13,2 | 12,4–14,1 | 40,4 | 18,0 / 8,5 | volume lõi |
| ID | SSW Chuyên ngành ID | 865 | 95 | 33,1 | 13,6 | 11,5–16,1 | 41,3 | 17,1 / 6,8 | |
| ID | JLPT - ID | 887 | 94 | 31,3 | 10,4 | 8,5–12,6 | 33,1 | 18,4 / 8,9 | thấp hơn SSW (p=0,035) |
| JP | Học tiếng Nhật | 898 | 89 | 40,2 | 22,3 | 19,7–25,1 | 55,4 | 21,3 / 12,9 | |
| JP | JLPT | 1.853 | 89 | 40,3 | 21,5 | 19,7–23,4 | 53,3 | 22,7 / 12,3 | |
| JP | SSW Chuyên ngành - EN tại JP | 1.577 | 83 | 37,5 | 20,3 | 18,4–22,3 | 54,1 | 22,1 / 13,7 | 3 nhóm trên: khác biệt n.s. |
| JP | Dịch & Tra cứu | 460 | 69 | 27,8 | 14,6 | 11,6–18,1 | 52,3 | 15,9 / 10,7 | THIN · thấp hơn nhóm dẫn (p=0,001); onb 69% → nghi confound onboarding/tracking |
| VN | Từ điển | 1.521 | 95 | 42,4 | 22,7 | 20,6–24,9 | 53,5 | 19,8 / 10,9 | |
| VN | Học tiếng Nhật | 1.405 | 96 | 43,3 | 21,2 | 19,2–23,4 | 48,9 | 23,3 / 11,3 | |
| VN | Kanji | 234 | 96 | 45,3 | 23,5 | 18,5–29,3 | 51,9 | 18,4 / 9,8 | THIN · mọi cặp VN n.s. |
| VN | Từ vựng SSW chuyên ngành | 225 | 90 | 47,1 | 21,8 | 16,9–27,6 | 46,2 | 25,8 / 12,9 | THIN |
| TW | Từ điển | 644 | 84 | 35,9 | 20,0 | 17,1–23,3 | 55,8 | 16,6 / 9,5 | |
| TW | Học tiếng Nhật | 479 | 84 | 33,6 | 17,5 | 14,4–21,2 | 52,2 | 18,4 / 10,2 | THIN · vs Từ điển p=0,29 (n.s.) |
| US | Tiếng Anh - Từ điển | 132 | 92 | 40,2 | 18,2 | 12,5–25,6 | 45,3 | 12,9 / 7,6 | THIN |
| US | EN Best | 264 | 95 | 32,6 | 12,9 | 9,4–17,5 | 39,5 | 12,5 / 3,8 | THIN · vs trên p=0,16 (n.s.) |

*(Loại khỏi bảng: bucket `(unattributed)` 1,3–3,2%/thị trường — onb 24–42%, act ~0–4%, là phần GA4 không gán ad group; không đại diện chất lượng ad group.)*

**Đọc bảng:** trong mỗi thị trường, các ad group **không phân biệt được về mặt thống kê** (CI chồng lấn) — trừ ID *JLPT-ID* (dưới ID *SSW*) và JP *Dịch & Tra cứu* (dưới nhóm dẫn, nhưng THIN + onboarding bất thường 69% → có thể là lỗi onboarding/tracking, không phải chất lượng keyword). → **Không đủ cơ sở xếp hạng ad group để dồn/cắt.**

### 3.2 Touch vs Depth — tầng nào thuộc ai

`depth_conv` (trong số user đã mở từ điển, bao nhiêu tra đủ ≥3 từ) **phân cụm theo thị trường, gần như phẳng giữa các ad group cùng thị trường** (ID mọi nhóm 33–41%; JP 52–55%; VN 46–54%). Depth là tính chất **thị trường/Product**, không phải đòn bẩy ad group của UA.

| Tầng | Ý nghĩa | Thuộc | Quan sát |
|---|---|---|---|
| **Touch** (mở từ điển) | User có vào chức năng lõi không — gần intent/audience | UA (một phần) | ID/US touch ~31–34% < JP/VN 38–43% |
| **Depth** (đã mở → tra đủ ≥3) | Vào rồi có tra sâu không — trải nghiệm/UX/độ khó ngưỡng | **Product/UX** | ID/US ~40% << JP/VN/TW ~51–54% → đây là phần lớn khoảng cách |

→ Với ID (đòn bẩy volume lớn nhất), **~62% khoảng cách activation là depth (Product/UX)**, chỉ ~38% là touch (UA). Route phần depth sang Product/Growth; UA chỉ giữ phần touch (và ngay cả phần này cũng chưa phân biệt được ở cấp ad group).

### 3.3 Đối chiếu acquisition-side (chỉ CTR — cost không dùng)

Bổ trợ, KHÔNG phải UQS. Install GA4 **thấp hơn Google-conversions một chiều 5–8%** (attribution loss, KHÔNG "khớp hoàn toàn"; JP lệch nhiều nhất −8,3%). **Chi phí/CPI export ~0,01 → không đáng tin, không dùng.** CTR (đáng tin) chỉ đo độ liên quan creative/keyword, **không dự báo activation** (ID CTR 5,3% cao nhất nhưng activation thấp nhất → đúng lý do cần đo post-install).

| Thị trường | Impression | Click | CTR | Google-conv | GA4 install | Lệch |
|---|---:|---:|---:|---:|---:|---:|
| ID | 939.842 | 49.588 | 5,3% | 18.054 | 17.200 | −4,7% |
| JP | 602.676 | 12.252 | 2,0% | 5.331 | 4.889 | −8,3% |
| VN | 140.636 | 7.572 | 5,4% | 3.638 | 3.438 | −5,5% |
| TW | 200.947 | 4.205 | 2,1% | 1.362 | 1.310 | −3,7% |
| US | 74.466 | 2.256 | 3,0% | 623 | 440 | −29% |

### 3.4 Tham chiếu UQS self-baseline (chỉ TW — 1 điểm dữ liệu, 5% volume)

Chỉ TW Android đủ ≥2 kỳ để engine gắn tier: cohort 14–27/5 = UQS 58,7 **Tier B**. **KHÔNG khái quát cho ID/JP/VN** (TW chỉ 5% volume). *Lưu ý:* các score TW này chạy TRƯỚC khi sửa retention (dùng định nghĩa cũ đếm-mọi-event) → phần retention trong tier đó bị bơm; chỉ để minh hoạ engine chạy được khi đủ lịch sử, không đọc con số tuyệt đối.

### 3.5 Ad group mới mở / spillover — chưa đủ dữ liệu

Campaign JP có loạt ad group "spillover thị trường" mới bật ~24/6 (VN-Video, VN-Dictionary, ID-JLPT, TW-Dictionary…), mỗi nhóm ~1 ngày, vài chục install → **chưa chấm được**. Trùng thời điểm cắt cohort (24/6) → thêm một lý do loại 25–30/6.

---

## 4. Next Steps (test có kiểm soát + tiền đề — KHÔNG phải lệnh ngân sách)

| Priority | Việc | Vì sao | Route | Điều kiện dừng / falsify |
|:---:|---|---|---|---|
| **P1** | Điều tra **depth gap** ID/US: user mở từ điển nhưng tra <3 từ rồi dừng — xem funnel DictScr, độ phủ từ điển JP↔ID, và xét lại ngưỡng "≥3 từ/3 ngày" có quá chặt cho beginner market | 62% gap activation ID là depth, thuộc Product/UX ngoài UA | **Product / Growth** | Nếu depth ID nâng lên ~50% (mức JP/VN) → activation ID tự lên ~15% không cần đụng UA |
| **P1** | Kiểm **thứ tự event paywall vs activation** + mở window mua tới ≥31 ngày trước khi kết luận WTP | Paid CR 7d = vài chục người (nhiễu); r(paywall,paid)≈−0,63; paywall chạm > activation | **Product / Monetization** | Nếu paywall bung TRƯỚC lần tra đầu → timing sửa được, không phải WTP |
| **P2** | *Nếu* muốn test đổi conversion UAC sang event Activation → làm **tiền đề trước**, chưa rollout | Đây là đòn bẩy UA duy nhất còn hợp lệ, nhưng chưa đủ điều kiện an toàn | **UA** | (a) extract cột **D3-của-nhóm-đã-activation** (chốt chặn Goodhart, framework §7) — HIỆN CHƯA CÓ; (b) có spend/CPI per campaign; (c) xác nhận đủ ~30–50 conversion Activation/tuần/market để thoát learning (JP volume mỏng → KHÔNG bắt đầu ở JP); (d) **falsify: nếu Activation↑ mà D3-activated hoặc Paid CR không↑ → gài, rollback** |
| **P2** | Lấy **spend per ad group/campaign** từ Google Ads UI + xác nhận ad group có phải đơn vị budget độc lập trong UAC không | Mọi quyết định phân bổ cần trục chi phí; UAC thường tối ưu ở cấp campaign (Google tự routing giữa ad group) | **UA** | Nếu ad group không phải đơn vị kiểm soát → chuyển đòn bẩy sang audience signal / asset / keyword theme cấp campaign |
| **P3** | Để có Tier per ad group: giữ composition ổn định, tích lũy **≥2–3 kỳ** (~mỗi kỳ 2 tuần) + mỗi ad group ≥500 install/kỳ (nhiều nhóm TW/VN/US **sẽ không bao giờ đủ** ở spend hiện tại); **đăng ký query vào `bq_query_registry.json`** (24,8 GiB/kỳ) | Bản này chưa gắn Tier được | **UA** | Mâu thuẫn cần chọn: đổi bidding (P2) sẽ **phá** self-baseline → hoãn P2 nếu muốn tích lũy tier |

---

## Note

### Phương pháp (đã thực hiện)
- Per-ad-group từ GA4: first_open UAC (google/cpc) Android; ad group = `session_traffic_source_last_click.google_ads_campaign.ad_group_name` lúc click; metric theo `config/user_quality_scorecard.json`.
- Ý nghĩa thống kê: two-proportion z-test + Wilson 95% CI cho activation từng ad group; tách activation = touch × depth_conv; log-decomposition gap cross-market.
- Retention = active-return (loại event thụ động/hệ thống theo `config/ga4_event_classes.json`) — đã sửa tận gốc + tính lại (BQ re-run 25,8 GiB), verify D1 rơi từ ~96% xuống ~16–22% khớp probe.
- Cross-check: install GA4 vs Google-conversions lệch một chiều 5–8% (attribution loss, không "khớp hoàn toàn").

### Caveats (đã sửa theo phản biện The Evil — verdict v1 Weak 4/10)
- **Không xếp hạng ad group / không hành động ngân sách:** khác biệt trong-thị-trường hầu hết n.s. (CI chồng lấn) + không có cost data + UAC tối ưu cấp campaign, ad group thường KHÔNG là đơn vị budget độc lập.
- **Cross-market không phải phán xét chất lượng:** framework cấm; hành vi tra từ khác theo ngôn ngữ đích + giai đoạn learner. Bảng §1 chỉ mô tả, không "ID kém JP".
- **Retention = active-return (ĐÃ SỬA TẬN GỐC — số chuẩn, không còn caveat):** mọi script tính retention giờ chỉ đếm event chủ động (mở app / màn hình / thao tác) và **loại event thụ động/hệ thống** theo danh sách dùng chung `config/ga4_event_classes.json` (prefix `aud_` + `notification_*` received/shown, `app_update`, `app_remove`, `daily_active`, `os_update`, `first_visit`, `app_exception`…). Trước sửa, định nghĩa "đếm-mọi-event" bơm D1 lên ~96–98% (driver #1 là `aud_enter_at_risk_wau` — event audience tự động GA4, 77,9% user; rồi `notification_receive` 52,4%). **Số v3 sau sửa (D1/D3/D7 mức thị trường):** ID 17,5/7,9/4,2 · JP 21,5/12,7/10,4 · VN 21,6/11,3/9,3 · TW 16,6/9,7/6,5 · US 12,7/5,0/3,0 — đường cong hợp lý (D1>D3>D7), khớp probe (~18,8%). Script đã sửa: `user_quality_extract.py`, `uqs_adgroup_extract.py`, `ga4_single_pass_extract.py`, `ga4_retention_probe.py` (tất cả đọc chung 1 config, không hardcode). BigQuery số luôn đúng — lỗi cũ ở tầng định nghĩa, nay đã chuẩn hoá.
- **Onboarding = proxy nới lỏng** (HomeScr_Show D0–7), không phải 5 bước tuần tự; chỉ nói về phần user sống-sót, chưa loại giả thuyết install kém chất lượng ở phần rớt sớm (ID CTR cao + CR 0 → chưa scan fraud/incentivized).
- **Chốt chặn Goodhart chưa tính được:** framework §7 đòi D3-của-nhóm-đã-activation; extract hiện KHÔNG có cột này → mọi đề xuất đổi bidding phải extract cột này trước.
- **Attribution gộp theo tên ad group xuyên campaign:** một số tên (vd "Học tiếng Nhật") xuất hiện ở nhiều campaign (JP/TW/VN) — nhóm theo (market geo × tên ad group), KHÔNG phải "cùng 1 campaign" (đã sửa claim sai ở v1).
- **Tên ad group theo GA4 lúc click**; nhãn hiện tại trên tài khoản có thể khác (JP dùng tiền tố "EN -") do đổi tên — map theo chủ đề.
- **Cost/CPI export không đáng tin** (~0,01) → không dùng. **Monetization maturity = 31 ngày**, số 7 ngày ở đây chỉ tham khảo. **US < min-N 500** → chỉ tham khảo. **Cohort = 01–24/6** (không phải cả tháng).

### Nguồn dữ liệu
- `Raw Data/GA4/user_quality/uqs_by_adgroup_ALL_android_2026-06.csv` (extract: `scripts/uqs_adgroup_extract.py`, GA4 24,8 GiB)
- `Raw Data/UA/Paid Ads/Google Ads/google_ads_adgroup_network_daily_6370387918_MA_2025-01-01_2026-06-29.csv`
- `Raw Data/GA4/user_quality/uqs_TW_android_*_score.csv` · Framework: `knowledge-base/frameworks/uac-user-quality-scorecard.md` v1.5 · Config: `config/user_quality_scorecard.json` + **`config/ga4_event_classes.json`** (định nghĩa active-return dùng chung)
- Phản biện: The Evil (Brutal, 9C/6M/3m, Weak 4/10) → **v2** gỡ khuyến nghị ngân sách + thêm ý nghĩa thống kê + tách touch/depth. **v3** sửa retention tận gốc (active-return) trong mọi script + tính lại.
