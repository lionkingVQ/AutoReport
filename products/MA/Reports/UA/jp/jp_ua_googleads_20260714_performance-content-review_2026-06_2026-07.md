# Google Ads — Hiệu suất & Content · Mazii · Nhật Bản (JP) · 30 ngày (14/06–13/07/2026)

> **Report Date:** 14/07/2026
> **Scope:** Google Ads (App campaign/UAC) — Mazii, thị trường Nhật (JP), Android. Gồm: hiệu suất 30 ngày + hành động thay đổi + chấm content (asset) theo cost/chuyển-đổi.
> **Period:** 14/06–13/07/2026 · so liền kỳ 15/05–13/06/2026 (30 ngày)
> **Nguồn:** Google Ads API — tài khoản `637-038-7918` (Eup.Mazii), pull 14/07/2026 (campaign_daily, geo_daily, change_history, asset_performance, asset_content). Chấm content bằng cost/chuyển-đổi (không dùng nhãn BEST/GOOD/LOW của Google).
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA / Paid Ads (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Đơn vị tiền:** VND.

---

## 1. Tóm tắt điều hành (TL;DR)

1. **Spend +41,6%, hiệu quả giảm.** 30 ngày: **68,3M VND**, **6.556 install**, CPI **10.413**. Liền kỳ: spend **+41,6%**, install **+14,1%**, **CPI +24,2%** (8.387 → 10.413). CTR & CvR đều giảm (2,11%→1,93% · 45,2%→40,2%).
2. **Nguyên nhân đã xác định (log cứng): tCPA được nâng 9.000 → 10.800 VND ngày 25/06** (+20%). Nới target → Google mua thêm volume nhưng ở giá cao hơn → CPI leo đúng từ tuần đó (W26+).
3. **Biên hiệu quả xấu đi vừa phải khi scale.** Trong kỳ, ngày chi cao có CPI **11.192** vs ngày chi thấp **9.333** (**+20%**) → chi thêm đắt hơn, nhưng ở mức vừa phải. *(Lưu ý: hiệu 2 kỳ cho "CPI biên" ~24.800 là con số THÔ, bị mùa JLPT tháng 7 đội lên — KHÔNG dùng làm thước; CPI trung bình thật ~10.400.)*
4. **Google gán nhãn sai lệch:** nhiều câu Google gắn **BEST** lại đắt nhất (`最大日文字典 免費查` 16.306đ, `Study SSW in 5 Min a Day` 15.305đ), trong khi câu **LOW** lại rẻ (`Pass JLPT on Your First Try` 3.406đ). → Chấm bằng cost/chuyển-đổi, bỏ nhãn Google.
5. **Content:** thắng rõ = **tự học SSW / hạ rào cản / chức năng 3 động từ / brand**; cần thay = **"5 phút/ngày", chụp ảnh-dịch (camera), "từ điển lớn nhất/miễn phí", social proof đám đông**.

---

## 2. Hiệu suất & hành động thay đổi

| Chỉ số | 30 ngày (nay) | Liền kỳ | Δ |
|---|---|---|---|
| Spend (VND) | **68.267.784** | 48.208.226 | **+41,6%** |
| Install | **6.556** | 5.748 | **+14,1%** |
| CPI | **10.413** | 8.387 | **+24,2%** |
| CTR | 1,93% | 2,11% | −0,18pp |
| CvR | 40,2% | 45,2% | −5,0pp |

Chạy **1 campaign Android** duy nhất: `JP_MA_And_Trungdt 3/4`.

**Diễn biến theo tuần:** CPI W24 8.333 → W25 9.192 → **W26 10.941 → W27 10.666 → W28 11.135** (W24, W29 là tuần cụt ở rìa cửa sổ). Bậc nhảy CPI khớp mốc **25/06**.

**Hành động thay đổi (change log, 30 ngày):**
- **25/06 — tCPA 9.000 → 10.800 VND (+20%)** trên camp chính. Đây là driver chính: giải thích CẢ spend +42% (nới target cho Google mua nhiều hơn) LẪN CPI +24% (mua install đắt hơn).
- 27/06 — tạo 1 campaign mới (tCPA 2.500), chưa phải nguồn spend chính trong kỳ.

> **DELTA-RCA:** nhánh [config: tCPA] là delta vừa đổi (prior cao) + giải thích đủ 2 triệu chứng (spend↑ và CPI↑) → root chính. Nhánh [mùa vụ JLPT tháng 7] có thể *khuếch đại* CPI (kỳ thi JLPT ~05/07) nhưng KHÔNG tự gây spend +42% (cần target/budget cho phép), và CPI đã leo từ trước kỳ thi + không hạ sau kỳ thi → phụ, không phải chính. Nhánh [budget] loại: xem §4.

---

## 3. Đánh giá: nới tCPA có đáng không?

**Thước chính — biên TRONG cùng kỳ** (chia 30 ngày theo mức chi):

| Nhóm ngày | Chi TB/ngày | CPI |
|---|---|---|
| Chi thấp (10d) | 1,93M | 9.333 |
| Vừa (10d) | 2,27M | 10.599 |
| Chi cao (10d) | 2,63M | **11.192** |

→ Ngày chi nhiều hơn thì CPI cao hơn **~+20%** (9.333 → 11.192). Biên xấu đi có thật nhưng **vừa phải**, không phải bậc nhảy lớn.

- **Cảnh báo về "CPI biên giữa 2 kỳ" (~24.800):** = Δspend/Δinstall = 20,06M / 808. Con số này bị **mùa JLPT tháng 7 đội lên** (kỳ này có kỳ thi ~05/07, kỳ trước không) + là hiệu 2-kỳ thô → **KHÔNG dùng làm thước quyết định**. CPI trung bình thật vẫn ~10.400.
- CvR giảm (45→40%) cho thấy traffic thêm khớp intent kém hơn phần nào.
- **Hàm ý:** tCPA 10.800 cho CPI ~+20% so mức cũ (9.000 → CPI ~8.400). Nếu ưu tiên hiệu quả → cân nhắc hạ tCPA về **~9.000–9.800**; nếu cần volume (mùa JLPT) → giữ, nhưng biết rõ đang trả CPI cao hơn ~20%. Quyết theo mục tiêu quý, không theo con số biên thô.

---

## 4. Content — dòng nào tốt, dòng nào cần thay
*(chấm bằng cost/chuyển-đổi trên asset có ≥20 chuyển-đổi, cửa sổ 15/04–13/07; đơn vị VND)*

### ✅ Đang tốt — GIỮ / SCALE

**Tiêu đề:**
| cost/conv | Content | Ghi chú |
|---|---|---|
| 3.255 (conv 1292) | `Self-studying SSW so easy` | **Tự học SSW** (特定技能) — volume lớn nhất + rẻ nhất |
| 3.320 | `Tra Hán tự, Kanji dễ dàng` (VI) | Tra kanji — đúng thế mạnh |
| 3.406 | `Pass JLPT on Your First Try` | Google gắn LOW nhưng rẻ |
| 3.630 (conv 546) | `Learn Japanese with Mazii` | Brand + học |
| 5.138 | `查單字 學日文好幫手` (ZH) | Từ điển tra từ |

**Mô tả:**
| cost/conv | Content | Ghi chú |
|---|---|---|
| 4.405 | `Japanese Is Hard? Think Again` | Hạ rào cản (khung thắng) |
| 4.820 | `Understand Anime — No Subs` | Tình huống/khát vọng |
| 4.869 | `Search, Learn, Translate` | Chức năng 3 động từ (câu vàng JP·EN) |
| 6.159 (conv 1810) | `Advanced Kanji & reading drills — all free` | Volume lớn nhất |
| 7.140 (conv 834) | `Search words by drawing, voice, or text` | Liệt kê đa phương thức — thắng ở JP (khác US) |

### 🔴 Cần TỐI ƯU / THAY — cost/conv cao

**Tiêu đề:**
| cost/conv | Content | Vì sao bỏ |
|---|---|---|
| 17.227 | `Snap a photo to translate now.` | Camera-dịch nêu trần — đắt nhất |
| 16.419 | `️ Never Forget A Word Again` | Hứa mơ hồ |
| 16.306 | `最大日文字典 免費查` | "Lớn nhất + miễn phí" — superlative rỗng (Google gắn BEST, thực tế đắt) |
| 15.305 | `Study SSW in 5 Min a Day` | **"5 phút/ngày" = clickbait** (playbook cấm) |
| 14.177 | `Translate Japanese Instantly` | "Instant dịch" nêu trần |
| 13.807 | `Train for JLPT N5–N1` · `Drill JLPT Kanji & Grammar` | Liệt kê N5–N1 trần + khung "drill/khổ luyện" |

**Mô tả:**
| cost/conv | Content | Vì sao bỏ |
|---|---|---|
| 22.181 | `Self-study Japanese for SSW in 5 minutes a day` | "5 phút/ngày" clickbait (dù SSW là tệp tốt — bỏ phần "5 min") |
| 17.531 | `最大的日文字典…通通查得到…免費…` | Liệt kê + "lớn nhất/miễn phí" (Google BEST, thực đắt) |
| 17.460 | `Từ điển Nhật–Việt với 5,5 triệu người dùng` | Social proof đám đông (playbook clickbait) |
| 16.903 | `Snap a photo to translate now.` | Camera-dịch |
| 14.826 | `Chụp ảnh menu, sách, biển báo…` | Camera-dịch |

### Pattern rút ra (JP)
- **Camera / "chụp ảnh dịch" nêu trần = đắt** ở JP (giống bài học đa-phương-thức khó thắng nếu nêu suông). Nếu giữ, phải đóng khung tình huống + kết quả, không nêu tính năng trần.
- **"5 phút/ngày", "từ điển lớn nhất/miễn phí", "X triệu người dùng" = clickbait**, hút click nhưng đốt tiền → thay.
- **Tệp SSW (特定技能 — lao động kỹ năng) là mỏ vàng ở JP**: `Self-studying SSW so easy` rẻ nhất + volume lớn. Nên khai thác thêm góc SSW (tự học, từ vựng theo ngành) — nhưng **bỏ biến thể "5 min/day"**.
- **Chức năng 3 động từ + hạ rào cản + brand + tra kanji** = nhóm rẻ, nên là lõi.

---

## 5. Khuyến nghị
1. **Bidding:** cân nhắc hạ tCPA về **~9.000–9.800** để lấy lại CPI, trừ khi có mục tiêu volume rõ (CPI biên hiện ~24.800 quá đắt). Đo lại install-tăng-thêm vs CPI-tăng-thêm sau khi đổi.
2. **Thay ngay** các asset cost/conv > ~13.000: camera-dịch nêu trần, "5 phút/ngày", "lớn nhất/miễn phí", social proof đám đông, "drill/train N5–N1" trần.
3. **Nhân bản** hướng thắng: tự học SSW (bỏ "5 min"), chức năng 3 động từ (Search/Learn/Translate), hạ rào cản ("Japanese Is Hard? Think Again"), brand, tra kanji.
4. **Khai thác SSW sâu hơn** (tệp lao động kỹ năng tại Nhật) — từ vựng theo ngành, tự học, đóng khung cụ thể (không hứa "5 phút").

---

## 6. Caveat
- **1 campaign, Android, đa ngôn ngữ** (en/vi/ja/zh) — asset chấm gộp toàn campaign; nhãn ngôn ngữ là heuristic.
- **Conversion ≈ install** (CPI ~8–10k nhất quán lịch sử install JP). Chưa tách theo conversion action.
- **CPI biên** là ước lượng blended (Δspend/Δinstall), chịu ảnh hưởng cả mùa vụ; dùng làm tín hiệu hướng.
- Content chấm trên cửa sổ 90 ngày để đủ mẫu; camp đang trong giai đoạn scale (tCPA vừa đổi) nên vài asset đang ở learning.

---

## Phụ lục — nguồn
- Hiệu suất: `google_ads_campaign_daily_6370387918_JP_*` (nay + liền kỳ), `geo_daily` (JP = 100%, không rò rỉ).
- Thay đổi: `google_ads_change_history_6370387918_JP_*`.
- Content: `google_ads_asset_performance_6370387918_JP_2026-04-15_2026-07-13.csv` join `google_ads_asset_content_6370387918_snapshot.csv` theo asset.id.
- Chấm: cost/conv = costMicros/conversions per asset; ngưỡng ≥20 conv để đủ mẫu.
