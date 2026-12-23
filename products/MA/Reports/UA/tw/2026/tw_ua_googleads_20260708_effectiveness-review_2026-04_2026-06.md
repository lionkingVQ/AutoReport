# Google Ads — Đánh giá hiệu quả · Mazii · Đài Loan (TW) · T4–T6/2026

> **Report Date:** 08/07/2026
> **Scope:** Google Ads (paid acquisition) — Mazii, thị trường Đài Loan (TW). Chỉ số acquisition (spend/install/CPI/CTR/CvR); không gồm doanh thu/ROAS theo kênh.
> **Period:** 01/04/2026 – 30/06/2026 (3 tháng gần nhất) · so sánh liền kỳ Q1/2026 (T1–T3) + YoY T4–T6/2025
> **Nguồn:** Google Ads API — tài khoản `637-038-7918` (Eup.Mazii), pull trực tiếp 08/07/2026 (campaign_daily + device_daily + **geo_daily** + **campaign_network_daily** + conversion_action + change_history). Cross-channel: ASA (`asa_campaign_daily_usd_MA`), Meta (`paid_ads_fb_cleaned` + verify Meta API act_275799364).
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA / Paid Ads (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Đơn vị tiền:** VND (tài khoản Google Ads TW dùng VND). Quy đổi tham chiếu 1 USD ≈ 26.000 VND.

---

## 0. Lưu ý phương pháp — vì sao dùng số API, không dùng file cleaned

Trong quá trình làm, phát hiện file lịch sử `paid_ads_gg_cleaned.csv` **phồng ~7x** cho TW năm 2025 (ghi 1.897M VND cho FY2025, trong khi API Google Ads chỉ 256M VND — lệch 7,4 lần; khớp cảnh báo đã ghi ở `knowledge-base/data-notes/global.md` §"Google Ads December 2025 data inflated"). Vì vậy **toàn bộ số trong báo cáo lấy trực tiếp từ Google Ads API**, cùng một nguồn cho cả 3 kỳ (hiện tại + liền kỳ + YoY) → so sánh đồng nhất, không dính lỗi phồng.

Số TW được đo ở **cấp geo (country = Đài Loan, criterion 2158)** để bắt cả chiến dịch "global" phân phối vào TW (vd `Global(TW,FR)_MA_...` năm 2025), sau đó loại nhiễu non-Mazii (Hanzii/HeyJapan + vài chiến dịch search phần mềm Mac lạc vào tài khoản). Phân phối kỳ hiện tại: **100% đúng Đài Loan, không rò rỉ sang thị trường khác.**

---

## 1. Tóm tắt điều hành (TL;DR)

1. **Quy mô nhỏ, ổn định.** Google Ads TW T4–T6/2026 chi **39,7M VND** (~1.527 USD/quý ≈ ~13,2M VND/tháng), thu **4.593 install**, CPI **8.644 VND/install** (~0,33 USD).
2. **Liền kỳ (vs Q1/2026): tiền tăng nhẹ nhưng install giảm và CPI lên.** Spend **+9,3%**, install **−9,0%**, CPI **+20,0%** (7.201 → 8.644). Trong quý CPI leo đều: T4 8.023 → T5 8.764 → T6 9.184 VND (**+14,5%**).
3. **YoY (vs T4–T6/2025): còn ~một nửa.** Spend **−51,6%**, install **−48,2%**; CPI khá hơn năm ngoái **−6,7%**, CTR **cải thiện** (1,18% → 2,11%, gần gấp đôi). Đây là điểm cuối của một quá trình **giảm dần có chủ đích suốt 2025** (đỉnh ~40M/tháng T3–T4/2025 → ~10–13M/tháng cuối 2025 → phẳng ~12–15M/tháng năm 2026), **không phải sụt đột ngột**.
4. **Chạy như "chế độ tự động".** 98,5% chi tiêu dồn vào **1 chiến dịch App (UAC) Android** — `TW_MA_Trungdt_T4 (Từ điển & dịch)`. Test thứ 2 (`Hiragana`) chỉ chạy **3 ngày** (01–03/04) rồi tắt → chưa kết luận được. Không có chiến dịch mới trong kỳ.
5. **iOS trên Google đã dừng hẳn.** Năm 2025 có chiến dịch iOS riêng (`TW_MA_Trungdt_install_ios`, 82,5M VND = 32% chi TW Google). Năm 2026: **0 VND iOS trên Google** — iOS TW chuyển sang ASA (~1.377 USD/quý).
6. **So kênh (CPI mỗi install): Google ở GIỮA, KHÔNG phải đắt nhất.** Xếp đúng: Meta ~6.850đ ($0,26) < **Google 8.644đ ($0,33)** < ASA ~10.900đ ($0,42). **ASA (iOS) mới là kênh đắt nhất mỗi install.** ⚠️ Không phải so like-for-like: Google = Android, Meta = iOS+Android, ASA = iOS; CPI cũng chưa tính chất lượng user (retention/CR). Cần đối chiếu cùng nền tảng + chất lượng trước khi tái phân bổ (xem §7). *(Meta đã verify qua API: số install khớp file cleaned trong ~11%.)*

---

## 2. Bảng chỉ số chính (nguồn: Google Ads API, Mazii-TW)

| Chỉ số | **T4–T6/2026** | Q1/2026 (liền kỳ) | Δ PoP | T4–T6/2025 (YoY) | Δ YoY |
|---|---|---|---|---|---|
| Spend (VND) | **39.700.011** | 36.337.201 | **+9,3%** | 82.071.737 | **−51,6%** |
| Install (conv) | **4.593** | 5.046 | **−9,0%** | 8.861 | **−48,2%** |
| CPI (VND) | **8.644** | 7.201 | **+20,0%** | 9.262 | **−6,7%** |
| CTR | **2,11%** | 2,28% | −0,17pp | 1,18% | +0,93pp |
| CvR (click→install) | **32,9%** | 36,4% | −3,5pp | 41,4% | −8,5pp |
| Impressions | **660.694** | 607.724 | +8,7% | 1.806.494 | −63,4% |

*Đọc bảng:* liền kỳ — bỏ nhiều tiền hơn nhưng ra ít install hơn, giá mỗi install lên (+20%). YoY — ngân sách và install cùng về ~một nửa; bù lại quảng cáo được click nhiều hơn (CTR gần gấp đôi) và CPI nhỉnh hơn năm ngoái, nhưng tỉ lệ click chuyển thành install (CvR) thấp hơn.

### Diễn biến theo tháng (12 tháng, VND — cho thấy đây là giảm dần, không phải sụp)

| Tháng | Spend | Install | CPI | CTR |
|---|---|---|---|---|
| 2025-03 | 40.308.403 | 3.758 | 10.726 | 0,52% |
| 2025-06 | 18.876.687 | 2.260 | 8.353 | 1,74% |
| 2025-09 | 17.820.374 | 2.302 | 7.741 | 2,24% |
| 2025-12 | 10.139.248 | 1.474 | 6.879 | 2,52% |
| 2026-04 | 13.438.298 | 1.675 | 8.023 | 2,14% |
| 2026-05 | 11.182.332 | 1.276 | 8.764 | 2,08% |
| 2026-06 | 15.079.381 | 1.642 | 9.184 | 2,11% |

---

## 3. Cấu trúc chi tiêu kỳ hiện tại

| Chiến dịch | Loại | Trạng thái | Spend (VND) | Install | CPI | Ghi chú |
|---|---|---|---|---|---|---|
| TW_MA_Trungdt_T4 (Từ điển & dịch) | App/UAC · **Android** | ENABLED | 39.116.491 | 4.528 | 8.639 | Chạy cả 91 ngày — gánh **98,5%** chi tiêu |
| TW_MA_Trungdt 9/1 (Học Hiragana) | App/UAC | PAUSED | 583.521 | 65 | 8.977 | Chỉ 3 ngày (01–03/04) → test dở dang |

- **Nền tảng:** chiến dịch chính là **App campaign (MULTI_CHANNEL/UAC) cho app Android** (đối chiếu lịch sử: `TW_MA_Trungdt_T4` 100% Android). Máy nhận quảng cáo: 94,4% điện thoại, 5,5% tablet, 0,15% CTV.
- **Thay đổi tài khoản 30 ngày gần nhất:** chỉ **1 sự kiện** (27/06, `marketing@eupgroup.net`, thiết lập lại cấu hình 1 chiến dịch App). Việc CPI leo trong quý **không** khớp một thay đổi bid/budget thủ công nào được ghi nhận.

---

## 4. Bối cảnh cross-channel — Paid UA tại TW, T4–T6/2026

| Kênh | Spend (campaign install) | Install | CPI/install (VND) | CPI/install (USD) | Nền tảng |
|---|---|---|---|---|---|
| **Meta** | 71,3M VND | 10.416 | **~6.850** | ~$0,26 | iOS + Android |
| **Google Ads** | 39,7M VND | 4.593 | **8.644** | ~$0,33 | Android |
| **ASA (Apple Search Ads)** | ~$1.377 (~35,8M VND) | 3.289 | **~10.900** | **~$0,42** | iOS |
| TikTok | 0 | 0 | — | — | (không chạy TW) |

> **Xếp hạng CPI/install: Meta (rẻ nhất) < Google (giữa) < ASA (đắt nhất).** FX ~26.000 VND/USD.
> **Lưu ý so sánh:** (1) mỗi kênh một nền tảng khác nhau → **không** so like-for-like được; (2) spend ở đây là **spend campaign install**. Meta còn chi thêm ~106M VND cho brand/engagement/video ở TW (tổng Meta TW mọi mục tiêu = **177,5M VND**, verify qua Meta API) → tổng đầu tư Meta ở TW ~4,5x Google. Google TW gần như thuần install.

→ Google chiếm **~25%** install paid của TW. **Meta là kênh chủ lực** (tổng chi TW ~4,5x Google, install ~2,3x, CPI/install thấp hơn). iOS TW gần như chỉ còn ASA lo — và ASA là kênh **đắt nhất** mỗi install.

---

## 5. Đánh giá hiệu quả (verdict)

**Google Ads TW hiện là một kênh Android quy mô nhỏ, chạy đều nhưng chưa được tối ưu chủ động, và hiệu suất đang mềm đi.**

- **Đang làm được:** kéo ổn định ~1.500 install Android/tháng, CPI ~8.600 VND (~0,33 USD) — mức bình thường cho UAC dictionary; phân phối geo sạch 100% TW; CTR cải thiện rõ so với năm ngoái (creative/targeting tốt lên).
- **Điểm yếu về hiệu suất:** CPI **+20% liền kỳ** và **leo đều trong quý** (+14,5% T4→T6); toàn bộ dựa vào **1 chiến dịch**; test creative mới bị tắt sau 3 ngày; iOS đã rời Google. Nguyên nhân CPI leo đã truy được: **không phải giá click** (CPC ~phẳng) mà do **tỉ lệ chuyển đổi giảm**, kéo bởi mạng Display (xem §6.1).
- **Vị trí CPI:** Google ở **giữa** (Meta rẻ hơn, ASA đắt hơn) — KHÔNG phải kênh đắt nhất.
- **Chưa kết luận (thiếu data):** không có retention/CR theo kênh cho TW → **chưa** khẳng định được user Google chất-hơn/kém-hơn Meta. Vì vậy "Meta rẻ hơn Google/kênh" mới là tín hiệu **định hướng**, chưa phải căn cứ cắt ngân sách (theo quy tắc UQS: không xếp hạng kênh chỉ bằng CPI khi thiếu chất lượng, và các kênh khác nền tảng).

---

## 6. Vấn đề / cờ theo dõi

1. **CPI leo trong quý (8.023 → 9.184, +14,5%) — đã truy nguyên nhân (không phải "mỏi creative").** Phân rã CPI = CPC ÷ CvR:

   | Tháng | CPI | CPC (giá click) | CvR (click→install) | CTR |
   |---|---|---|---|---|
   | T4 | 8.023 | 2.823 | 35,2% | 2,14% |
   | T5 | 8.764 | 2.833 | 32,3% | 2,08% |
   | T6 | 9.184 | 2.882 | 31,4% | 2,11% |

   → **CPC gần như phẳng (+2,1%); CPI lên gần như hoàn toàn do CvR giảm (−3,8pp).** Truy tiếp theo mạng phân phối: mạng **Display (CONTENT) chiếm 34–42% ngân sách nhưng CvR chỉ ~20%** (T4 23,4% → T6 19,7%), bằng **nửa** mạng Search (~44%, CPI ~6.400–7.600) — chính Display kéo tụt CvR blended. Tháng 5 Display vọt lên 41,8% ngân sách → đúng lúc CPI nhảy.
   **Đã loại 3 giả thuyết khác bằng bằng chứng:** (a) *giá đấu/mùa JLPT* — bác vì CPC phẳng + lịch sử 18 tháng KHÔNG có bump CPI trước kỳ thi (T6/2025 CPI còn thấp hơn T5/2025); (b) *mỏi creative* — bác vì CTR phẳng (click vẫn hấp dẫn như cũ; vấn đề nằm SAU click); (c) *đổi bid thủ công* — CPC phẳng loại; riêng change-history Google chỉ tra được 30 ngày gần nhất nên T4–T5 không soi trực tiếp được (xem §8). *(Caveat: T6 là tháng mới nhất, một phần install T6 có thể chưa "chín" → CvR T6 có thể được điều chỉnh lên sau, tức CPI T6 hơi bị thổi.)*
2. **Rủi ro tập trung:** 98,5% chi tiêu ở 1 chiến dịch, không có phương án dự phòng nếu chiến dịch này tụt.
3. **iOS trên Google = 0** trong khi ASA TW rất nhỏ (~1.377 USD/quý, 3.289 install) → cần xác nhận đây là **quyết định có chủ đích** (dồn iOS về ASA) hay **khoảng trống** iOS TW đang bị bỏ.
4. **CvR click→install giảm** (36,4% → 32,9% PoP; 41,4% → 32,9% YoY) — click nhiều hơn nhưng chốt install kém hơn.

---

## 7. Khuyến nghị (Google Ads TW) — có thể làm ngay

**7.1 — Xử lý gốc CPI leo = CvR/mạng Display, KHÔNG chỉ là "làm mới creative" (ưu tiên cao).**
Vì CPI lên do CvR giảm (mạng Display CvR ~20%), đòn bẩy chính nằm ở **phía chuyển đổi + phân bổ mạng**, không phải chỉ đổi câu chữ:
- Kiểm tra target CPA/bidding: tCPA đặt cao có thể đẩy UAC "mua" thêm inventory Display rẻ-nhưng-CvR-thấp. Cân nhắc hạ tCPA hoặc siết để Google dồn về Search/YouTube (CvR ~40–48%).
- Tăng **asset video mạnh cho YouTube** (CvR YouTube ~40%, tốt hơn Display ~20%) để Google có đường phân phối chất lượng thay Display.
- Soi store listing (Play) — CvR thấp có thể do trang store, không chỉ do ad.
- **Bổ trợ (không phải fix chính): làm mới bộ text/creative.** Đã có sẵn bộ 3 ad group zh-TW mới bám công thức thắng (file `tw_ua_googleads_20260708_adcopy_3adgroups_zh-TW.md`), gồm các dòng đã thắng như `日語學習辭典` (6.152), `多功能日語學習詞典` (7.684). Giúp Search/YouTube, nhưng KHÔNG kỳ vọng tự sửa được vấn đề CvR Display.

**7.2 — Chạy test chiến dịch thứ 2 cho đủ độ dài.**
Test Hiragana bị tắt sau 3 ngày = không kết luận được. Nếu muốn mở angle mới (JLPT / Hiragana / Sổ tay từ vựng) thì chạy tối thiểu 2–3 tuần với ngân sách đủ học, rồi mới quyết giữ/bỏ.

**7.3 — Chốt vai trò iOS.**
Ra quyết định rõ: (a) tái khởi động 1 UAC iOS nhỏ cho TW trên Google, hoặc (b) xác nhận ASA là kênh iOS chính thức cho TW và cân nhắc mở rộng ASA nếu muốn thêm install iOS. Hiện iOS TW đang gần như chỉ dựa vào một ngân sách ASA rất nhỏ.

**7.4 — So chất lượng trước khi tái phân bổ Google↔Meta.**
Trước khi dịch ngân sách theo hướng "Meta rẻ hơn", kéo retention D7 + CR paid theo kênh cho TW (GA4 Android). Nếu chất lượng ngang nhau → dịch phần ngân sách biên sang Meta (CPI thấp hơn). Nếu Google chất hơn → giữ, và tối ưu CPI theo §7.1.

---

## 8. Caveat & Data Gap

- **Chất lượng user theo kênh (retention/CR) cho TW:** chưa có → không so được "giá trị thật" mỗi install giữa Google và Meta. Cần GA4 Android TW theo source.
- **Doanh thu/ROAS theo kênh TW:** ngoài phạm vi pull này (BusMetrics không tách Re theo kênh paid) → báo cáo dừng ở chỉ số acquisition (spend/install/CPI/CTR/CvR).
- **Nền tảng chiến dịch chính:** xác nhận Android qua đối chiếu lịch sử; App campaign về bản chất là UAC (Google tự phân phối Search/Display/YouTube).
- **File `paid_ads_gg_cleaned.csv` cho TW không đáng tin về độ lớn 2025** (phồng ~7x) — mọi số Google ở đây đã thay bằng API. Đề xuất: dọn/tái tạo file cleaned từ API cho các phân tích sau (ngoài scope report này).
- **Số Meta lấy từ `paid_ads_fb_cleaned.csv`** (spend campaign-install). Đã **verify qua Meta API** (act_275799364): số install khớp trong ~11% (cleaned 10.416 vs API 11.587); chênh spend là do API gộp mọi mục tiêu (tổng TW 177,5M VND) còn cleaned chỉ tính campaign install (71,3M). CPI/install ~6.850 giữ giá trị định hướng.
- **Change-history Google chỉ tra được 30 ngày gần nhất** (giới hạn cứng của API) → không soi trực tiếp được thay đổi bid/budget T4–T5. Kết luận "CPI leo không do đổi bid" dựa vào **CPC phẳng** (bằng chứng gián tiếp nhưng đủ mạnh), không dựa vào change-history.
- **CvR T6 có thể chưa "chín"** (install tháng mới nhất còn được attribution điều chỉnh lên) → CPI T6 (9.184) có thể được hạ nhẹ khi pull lại sau ~2–4 tuần.

---

## Phụ lục — Nguồn & cách tính

- **Kỳ hiện tại (Mazii-clean):** `google_ads_campaign_daily_6370387918_TW_2026-04-01_2026-06-30.csv` (lọc tên `TW_`, đều là Mazii) — 39.700.011 VND / 4.593 conv.
- **So sánh 3 kỳ đồng nhất:** đo ở cấp geo (criterion 2158 = Taiwan) từ `google_ads_geo_daily_6370387918_*` (2025 full + 2026 H1), loại campaign non-Mazii. Bắt được cả chiến dịch global phân phối vào TW.
  - *Ghi chú nguồn (bổ sung 27/09/2026):* hai file gốc `..._2025-01-01_2025-12-31.csv` và `..._2026-01-01_2026-06-30.csv` đã được gộp vào `google_ads_geo_daily_6370387918_MA_2025-01-01_2026-09-12.csv` khi dọn lây nhiễm dữ liệu giữa các sản phẩm. Bản gộp phủ trọn cả hai cửa sổ, cùng bộ cột (thêm `campaign.id`, `app_id`, `app_store`, `product_code`), khớp từng khoá và từng đồng cho phần của Mazii — trừ campaign `VN_MA_KhaNv_Install` (2 dòng, 12–13/08/2025) nay đã về đúng nhà MiGii HSK theo `app_id`. Dựng lại bảng từ bản gộp cho ra cùng số.
- **CPI** = Spend / conversions; **CTR** = clicks / impressions; **CvR** = conversions / clicks. Conversions ≈ install (CPI ~8.600 nhất quán với lịch sử install TW ⇒ hành động chuyển đổi chính là install).
- **Phân rã CPI/mạng:** `google_ads_campaign_network_daily_6370387918_TW_2026-04-01_2026-06-30.csv` (segments.adNetworkType: SEARCH/CONTENT/YOUTUBE/SEARCH_PARTNERS).
- **Cross-channel:** ASA `asa_campaign_daily_usd_MA_2025-01-01_2026-07-04.csv` (cột market=TW); Meta `paid_ads_fb_cleaned.csv` (market=TW, type=install) + **verify Meta API** (`mcp meta-ads`, act_275799364, breakdown country=TW).
- Normalize kỳ: PoP so Q1/2026 (90 ngày) vs T4–T6/2026 (91 ngày) — chênh 1 ngày, không normalize daily-avg vì <2%.
