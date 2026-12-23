# [BÁO CÁO KINH DOANH] — Tổng quan toàn danh mục · T9/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-05
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** leader-mkt
**Period so sánh:** MoM T8/2026 (31d) → T9/2026 (30d), **đã chuẩn hoá daily-avg** cho mọi chỉ số cộng dồn (Re/Admob/Transfer/User/Số đơn/ME) · YoY T9/2025 (30d) → T9/2026 (30d), cùng số ngày nên không cần chuẩn hoá
**Nguồn dữ liệu:** `products/MA/Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_*.csv` qua `scripts/extract_bm_period.py --all-markets --all-platforms` · `products/MA/Raw Data/Product Performance Metrics/{2025,2026}/MA_productPerf_monthly_*.csv` (R1/R7/R30) · Google Sheet "Mazii - Plan MKT Q3/2026", tab **T9 Report** (đã có %KH T9 + narrative từng bộ phận, "Phân tích bởi: Claude" 02/10/2026 — dùng làm input narrative, số liệu đối chiếu lại từ CSV) · 2 report trước: `all_business_all_20261003_admob-cr-correlation_2025-01_2026-09.md`, `all_business_all_20260908_retention-diagnosis-muc-tieu-t9_2026-08.md`
**Scope:** Re = All (Transfer + Admob + Web) theo AnhBTN chốt 2026-10-05. Me/Re hiển thị = Me/Re_NoAdmob = **ME Ads + ME Booking + ME Branding** / (Re − Admob) — **không gồm Lương NS/Thuế** (theo đúng tiền lệ report T8/2026; khác cách tính "Me tổng" rộng hơn trong sheet T9 Report, xem Note). 4 thị trường chính JP/VN/TW/ID (chiếm 83,6% Re Total T9/2026); Total gồm cả US/KR/HK/TH/DE/CN/FR/Other.

---

## 0. Chốt

- **Tình hình:** Re toàn danh mục 1.021,6 triệu VND, MoM −4,1% (daily-avg), YoY −48,4% — đạt 59,6% kế hoạch T9. Co ở cả LƯỢNG và CHUYỂN ĐỔI, không co ở giá (ARPPU Total +3,2% YoY).
- **Nguyên nhân chính:** Admob −62,8% YoY đồng nhất bất thường giữa mọi thị trường (62,7–64,5%, lệch <2pp dù quy mô/nền tảng khác hẳn) — nghi vấn kỹ thuật (SDK/mediation), **chưa đủ căn cứ** gọi "ngoài tầm MKT" cho tới khi Product/Tech xác nhận. VN: review Play+ASC đầu T9/2026 (iOS+Android, 5/12 bài, n nhỏ) ghi nhận lỗi tra từ/dịch — hypothesis MỚI cho CR sụp −47,9% YoY, đứng cạnh (chưa thay thế) giả thuyết paywall; retention R7 vẫn +6,6% MoM nên chưa chắc là vấn đề giữ chân.
- **Cần quyết:** (1) Escalate Product/Tech xác nhận SDK Admob + tình trạng tính năng tra từ/dịch VN đầu T9 (2 nghi vấn kỹ thuật, rẻ để kiểm, có thể giải thích nhiều hơn 1 chỉ số); (2) Route VN cho Performance Leader — BẮT BUỘC tách CR theo nguồn Ads/Organic trước khi kết luận "lỗi paywall" (xem Kill Question §3); (3) CHƯA duyệt sale 60% VN T10 — thiếu bằng chứng riêng cho VN, xem rủi ro phụ thuộc ở §1 VN.
- **Rủi ro lớn nhất:** Nền so sánh T9/2025 là đỉnh cục bộ của 2025 (1.981 triệu) nhưng CHƯA decompose theo thị trường — không biết JP/VN/TW/ID đóng góp bao nhiêu vào đỉnh đó, nên các kết luận YoY riêng-thị-trường (dùng để xếp ưu tiên hành động) có thể đổi khi decompose xong.

---

## 1. Executive Summary

### JP

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Re YoY −45,9% (629,7tr); Re không-Admob YoY −29,2% nhẹ hơn nhiều | Admob −62,7% YoY (67,9% tỉ trọng giảm Re) + User Organic −56,9% YoY (browse/search giảm, Referral mất vì Meta tắt T9) — CR +20,0% YoY và ARPPU +0,3% YoY đều ổn, không phải vấn đề chuyển đổi | Đã có kế hoạch T10 (ghi trong sheet T9 Report, dept UA): scale ASA giữa tháng nếu tín hiệu bid/kw giữ, resume Meta bằng asset từ camp IMC Cộng đồng, mở rộng organic tệp EN tại Nhật | User Organic JP, theo dõi từ khi action chạy; target chặn đà giảm YoY |
| P2 | JP-Adr Re YoY −60,0% dù CPI ads YoY +59,0% (install đắt hơn nhiều, không bù được bằng chi thêm) | ME Ads JP-Adr YoY +22,4% (chi tăng) nhưng User tổng JP-Adr YoY −44,6% — cạnh tranh hiển thị từ UAC đẩy CPI lên | Theo dõi hiệu quả ASA/UAC JP-Adr riêng trước khi tăng thêm budget nền tảng này | CPI ads JP-Adr, target quay về vùng YoY ổn định trước khi scale |

### VN

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Re YoY −56,3% (162,6tr) — nặng nhất danh mục, đạt 48,2% KH T9 (thấp nhất 4 thị trường). CR 1,54% (YoY −47,9%, MoM −13,5%) trong khi Retention R7 T9 11,49% (MoM **+6,6%**, YoY −22,4% — nhẹ hơn CR) | **Chưa xác định — 2 hypothesis cạnh nhau, CHƯA loại trừ cái nào:** (a) Review Play+ASC VN đầu T9/2026 (02–05/9, 5/12 bài — toàn bộ khối lượng có trên đĩa trong kỳ, không phải mẫu rút nhỏ hơn) ghi nhận lỗi tra từ/dịch — "tra từ bị làm sao k ra được" (02/9), "mua gói trọn đời... không dịch được, app lừa đảo" (03/9), "lag 5-7s khi tra từ" (03/9) — T1 evidence (lời user, có ngày), nhưng n nhỏ chưa đại diện; (b) CR blended có thể lẫn mix-shift: tỉ trọng User Ads trong tổng User VN tăng từ 24,3%→43,6% cùng kỳ (Organic co lại nhanh hơn) — CR Ads/Organic CHƯA được tách riêng nên chưa loại được khả năng CR giảm thuần do đổi cơ cấu nguồn, không phải lỗi chuyển đổi. KB (T2/2026) từng cảnh báo "VN phụ thuộc CR cao bù User giảm — không bền vững nếu Organic không phục hồi" — nay cả hai cùng giảm, nhưng đây là bối cảnh, không phải cơ chế đã kiểm chứng | (1) Escalate Product/Tech xác nhận tình trạng tính năng tra từ/dịch VN quanh 02–05/9 (log lỗi/crash, phiên bản release) — rẻ, nhanh, loại trừ được cả giả thuyết (a); (2) **Trước khi Performance Leader kết luận "lỗi paywall":** tách CR theo nguồn Ads/Organic bằng data busMetrics/GA4 sẵn có — xem Kill Question §3; (3) Kéo GA4 paywall funnel VN T9/2026 (hiện chỉ có tới 13–16/08) làm input bổ sung, không phải điều kiện bắt buộc để bắt đầu (1)-(2) | CR VN theo nguồn (Ads riêng, Organic riêng) — chưa đặt target tổng cho tới khi tách được |
| P2 | User Ads VN YoY **+40,6%** nhưng tăng tuyệt đối chỉ +2.709 user, trong khi Organic mất **−8.596 user** (gấp >3 lần) → **User tổng VN vẫn giảm ròng YoY −21,5%** (27.430→21.543) — không nên đọc dòng Ads là tín hiệu bù đắp | Tăng trưởng Ads là %-growth trên nền nhỏ; không offset được quy mô mất của Organic | Giữ nguyên chiến lược UA hiện tại (không scale thêm theo đúng kế hoạch T10); không dùng %Ads tăng làm lý do lạc quan hoá bức tranh User tổng | User tổng VN, theo dõi mức giảm ròng có chậm lại không sau khi có kết quả CR theo nguồn |

### TW

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Re YoY −47,4% nhưng đạt 86,7% KH T9 — cao nhất 4 thị trường; ME tổng YoY −55,7%, Me/Re_NoAdmob cải thiện (YoY −19,8%, MoM −23,8%); CR +1,9% YoY, ARPPU +2,1% YoY đều ổn | Doanh thu giảm chủ yếu theo lượng (User tổng YoY −46,9%, Organic −53,8%) đi cùng mức cắt chi tương xứng — không phải vấn đề hiệu quả chi phí | Đã có kế hoạch T10: tối ưu ASA/UAC (không scale), scale Meta bằng asset mới, theo dõi impression/organic từ 25/9 | User Organic TW từ mốc 25/9; giữ Me/Re_NoAdmob trong ngưỡng Growth <60% |

### ID

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Re MoM **+24,3%** (daily-avg) — duy nhất tăng MoM trong 4 thị trường, nhưng YoY vẫn −40,0%; Me/Re_NoAdmob 46,1% sát trần ngưỡng Growth (<50%); cỡ mẫu nhỏ (Số đơn ~170/tháng, sàn nhiễu ước tính ±20%) | Dept Performance: trùng lịch đăng ký JLPT T12 (31/8–6/9) kéo chuyển đổi dồn vào đầu T9; sale 70% NU (30/9) còn quá mới để đọc kết quả | Không scale thêm acquisition ID trong T10 (đúng kế hoạch — đợi camp Meta T11); theo dõi thêm 1–2 kỳ trước khi kết luận là cải thiện bền vững hay hiệu ứng lịch JLPT | Me/Re_NoAdmob giữ <50%; Số đơn 2 kỳ tới để phân biệt base rate vs lịch JLPT |

### Hành động hợp nhất (xếp theo Net Profit YoY mất đi — tuyệt đối)

| # | Priority | Market | Action | Metric + Target | Net Profit Δ YoY (tr VND) | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | VN | Escalate Product/Tech xác nhận lỗi tra từ/dịch (02–05/9) + tách CR theo nguồn Ads/Organic — 2 việc trước khi kết luận root cause | CR VN theo nguồn, chưa có target tổng | **−170,7** | product/tech + performance-leader |
| 2 | P1 | JP/Total | Escalate Product/Tech xác nhận Admob giảm đồng nhất (62,7–64,5% mọi thị trường) có phải SDK/mediation, trước khi coi "ngoài tầm MKT" | Admob, chưa đặt target tới khi rõ nguyên nhân | **−167,0**¹ | product/tech |
| 3 | P2 | JP | Thực thi kế hoạch T10 đã chốt: scale ASA giữa tháng, resume Meta (asset IMC Cộng đồng), mở organic EN | User Organic JP, chặn đà giảm YoY | (gộp vào #2) | ua-leader |
| 4 | P2 | ID / TW | Theo dõi 1–2 kỳ, không scale thêm acquisition (ID −26,9tr · TW −19,2tr — **2 số nằm trong vùng nhiễu chồng lấn**, Số đơn <180/tháng mỗi thị trường, không đọc như ranking cứng) | Me/Re_NoAdmob giữ <60%/<50% | −26,9 / −19,2 | leader-mkt (theo dõi) + ua-leader |

¹ Net Profit JP gán cho vấn đề Organic/Admob gộp chung — tách riêng phần do Admob chưa làm được (thiếu data eCPM/impression).
> Hành động JP/TW/ID (scale ASA, resume Meta, tối ưu ASA/UAC) đã được chính dept viết sẵn trong sheet T9 Report (T10 plan) — báo cáo này xác nhận lại bằng số, không đổi hướng, và chưa stress-test riêng cho rủi ro base-effect T9/2025 (xem Chốt). Hành động MỚI của báo cáo này là #1 và #2 (escalate kỹ thuật).

---

## 2. Bảng số tổng (Headline Metrics)

| Market | Re (tr) | Δ MoM (daily) | Δ YoY | Re không-Admob (tr) | Admob (tr) | Số đơn | ARPPU (K) | User tổng | Me/Re_NoAdmob | Net Profit (tr) | LTV proxy (K/user) | %KH T9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Total** | 1.021,6 | −4,1% | −48,4% | 758,7 | 262,9 | 1.769 | 401,6 | 101.375 | 30,16% | 529,8 | 7,01 | 59,6% |
| JP | 630,7 | −3,9% | −45,9% | 414,5 | 216,2 | 927 | 429,2 | 19.156 | 28,22% | 297,6 | 20,77 | 70,8% |
| VN | 162,6 | −9,8% | −56,3% | 140,1 | 22,5 | 332 | 350,3 | 21.543 | 26,20% | 103,4 | 5,40 | 48,2% |
| TW | 91,1 | −5,3% | −47,5% | 82,6 | 8,5 | 157 | 511,8 | 6.762 | 46,01% | 44,6 | 11,88 | 86,7% |
| ID | 63,2 | +24,3% | −40,0% | 54,1 | 9,1 | 170 | 295,8 | 39.194 | 46,07% | 29,2 | 1,28 | 77,2% |

**Δ YoY đầy đủ theo chỉ số** (tự-kiểm-chứng, tránh chọn lọc số có lợi cho narrative):

| Market | Δ Admob | Δ Số đơn | Δ ARPPU | Δ User tổng | Δ CR | Δ Me/Re_NoAdmob | Δ Net Profit | Δ LTV proxy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Total | −62,8% | −42,5% | +3,2% | −34,0% | −12,9% | +5,9% | −41,9% | −10,2% |
| JP | −62,7% | −28,4% | +0,3% | −40,3% | +20,0% | +36,6% | −35,9% | +20,3% |
| VN | −63,0% | −59,1% | +3,8% | −21,5% | −47,9% | +120,2% | −62,3% | −46,0% |
| TW | −64,5% | −45,9% | +1,7% | −46,9% | +1,9% | −19,8% | −30,1% | +3,6% |
| ID | −58,9% | −50,0% | +27,7% | −16,7% | −40,0% | +41,5% | −48,0% | −23,4% |

> LTV proxy = Transfer (IAP+Purchase Mobile) / User tổng. ARPPU = (Re−Admob)/Số đơn. Công thức đủ 2 chỉ số này ghi lại đây vì The Evil không tái tạo được từ bảng chính.

**3-dimension cost eval (YoY):**
- **JP:** Me/Re +36,6% (xấu đi) · Net Profit −35,9% · LTV proxy **+20,3%** → Me/Re tăng nhưng LTV tăng cùng chiều = mua user đắt hơn nhưng giá trị mỗi user cũng tăng — đọc có điều kiện: LTV proxy là số trung bình trên quần thể đang co + đổi cơ cấu (Organic rơi nhanh hơn Ads, −56,9% vs −15,6% YoY), nên một phần mức tăng có thể là composition effect (nhóm rời đi chi tiêu khác nhóm còn lại), chưa decompose theo cohort để tách riêng. CR +20,0% YoY độc lập xác nhận chiều hướng tích cực, nhưng kết luận "CHẤT user tăng thật" cần thêm bước decompose trước khi coi là chắc.
- **VN:** Me/Re +120,2% (xấu đi mạnh nhất) · Net Profit −62,3% · LTV proxy −46,0% → cả ba cùng xấu = Thực sự kém hiệu quả, không phải đánh đổi có chủ đích.
- **TW:** Me/Re −19,8% (cải thiện) · Net Profit −30,1% · LTV proxy +3,6% → chi phí hiệu quả hơn, nhưng Net Profit vẫn giảm vì co lượng — Contraction có kỷ luật, không phải lãng phí.
- **ID:** Me/Re +41,5% (xấu đi) · Net Profit −48,0% · LTV proxy −23,4% → cùng xấu, nhưng cỡ mẫu nhỏ (Số đơn ~170/tháng) nên đọc dạng khoảng, chưa kết luận chắc.

---

## 3. Detail Report

### VN — anomaly chính của kỳ

**1. Số liệu:**

| Metric | T9/2025 | T8/2026 | T9/2026 | Δ MoM (daily) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re (tr) | 371,8 | 186,3 | 162,6 | −9,8% | −56,3% |
| CR | 2,96% | 1,78% | 1,54% | −13,5% | −47,9% |
| R7 (retention) | — | 10,78% | 11,49% | **+6,6%** | −22,4%* |
| User Ads | 6.677 | 9.239 | 9.386 | +5,0% | **+40,6%** |
| User Organic | 20.753 | 14.388 | 12.157 | −12,7% | −41,4% |
| ARPPU (K) | 337,4 | 336,8 | 350,3 | +4,0% | +3,8% |

\* R7 YoY so T9/2025 (14,81%) — nguồn `MA_productPerf_monthly_2025.csv`, không đổi theo daily-avg vì là tỉ lệ.

**2. VoC — review Play/ASC VN quanh đầu T9/2026** (tự chạy, nguồn `Raw Data/Reviews/asc_reviews_MA_...csv` + `Raw Data/UA/ASO/Reviews/play_reviews_...csv`, lọc territory VNM / language vi)

| Ngày | Nền tảng | Rating | Nội dung (trích) |
|---|:---:|:---:|---|
| 02/09 | Android | 2★ | "dạo này tra từ bị làm sao k ra được" |
| 03/09 | Android | 1★ | "mua gói trọn đời từ 2023 mà bh không dịch được là sao. app lừa đảo à" |
| 03/09 | Android | 1★ | "mazii dạo này rất lag với chậm. ấn vào tra từ mà mh tối đen 5 7 giây" |
| 04/09 | iOS | 3★ | "App search từ vựng không hiện ra thông tin như xưa nữa, AI và quảng cáo quá nhiều" |
| 05/09 | iOS | 1★ | "Lỗi nặng — Sao không tra được từ vựng nhỉ?" |

**Đọc có điều kiện:** n=5/12 bài VN quanh kỳ (iOS Sept n=6, Android Sept 1–7 n=6 — toàn bộ khối lượng có trên đĩa, KHÔNG phải mẫu rút từ tập lớn hơn) — quá nhỏ để định lượng % user bị ảnh hưởng, nhưng 5 bài độc lập trên CẢ 2 nền tảng cùng than phiền đúng 1 triệu chứng cụ thể (tra từ/dịch lỗi hoặc chậm) trong cùng 1 tuần là tín hiệu đáng escalate kỹ thuật, không phải nhiễu ngẫu nhiên. Một bài từ user ĐÃ MUA gói trọn đời phàn nàn tính năng lõi — chạm cả trục giữ chân lẫn trục niềm tin trả phí.

**3. Actions đã triển khai trong kỳ** (nguồn: sheet T9 Report, dept UA/Performance, narrative T9/2026)

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| Tối ưu ASA + UAC VN, không scale thêm | Đã chạy | T9/2026 | Sheet T9 Report — dept UA, khối Digital/JP (phần "Chi tiết VN") | User Ads YoY +40,6%, CPI ads YoY −0,1% | Acquisition hiệu quả; chưa loại được là nguồn gây CR giảm (xem mix-shift §1) |
| Sale 60% (3 đợt) | Đã chạy T8, KHÔNG chạy T9 | T8 vs T9/2026 | Sheet T9 Report — dept Performance | Số đơn các ngày sale T8 vs T9 chênh 91 đơn | Quan sát từ chỉ số, đo ở ngữ cảnh T8 VN — chưa phải bản ghi nguyên nhân YoY, và cơ chế sale→CR trong báo cáo Performance vốn đo ở JP không phải VN |

**4. Yếu tố chính gây thay đổi + trọng số**

| Yếu tố | Δ metric | Trọng số ước tính | Note ngắn |
|---|---|---:|---|
| CR giảm (chuyển đổi) | −47,9% YoY | ~55% phần giảm Transfer | Tách biệt khỏi retention (R7 MoM dương); CHƯA tách được Ads/Organic lẫn lỗi tính năng — xem Kill Question |
| User Organic giảm | −41,4% YoY | ~35% phần giảm Transfer | **[GIẢ THUYẾT CHƯA KIỂM CHỨNG]** UA ghi "giảm nhu cầu toàn thị trường VN, đã tracking app khác giảm tương tự" — không có tên app/nguồn/số cụ thể trong sheet gốc; cần verify trước khi dùng làm lý do không hành động |
| Admob | −63,0% YoY | phần còn lại của Re giảm | **Chưa chắc ngoài tầm MKT** — biên độ giống hệt JP/TW/ID (62,7–64,5%), nghi vấn kỹ thuật chung toàn app, xem Chốt |

**5. Next Steps**

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Product/Tech xác nhận tình trạng tính năng tra từ/dịch VN 02–05/9 (log lỗi, phiên bản release liên quan) | 5 review độc lập 2 nền tảng cùng than phiền 1 triệu chứng trong 1 tuần | Có/không xác nhận lỗi kỹ thuật | Trong tuần | product/tech |
| P1 | Tách CR VN theo nguồn Ads/Organic (data busMetrics/GA4 đã có, không cần pull thêm) — nếu CR Organic không giảm mà CR Ads kéo blended xuống thì đổi hướng chẩn đoán sang chất lượng traffic Ads | Loại Simpson's paradox trước khi kết luận "lỗi chuyển đổi" | CR theo nguồn | Trước khi Performance Leader chẩn đoán paywall | performance-leader |
| P2 | Kéo GA4 paywall funnel VN T9/2026 qua Extractor (hiện chỉ tới 13–16/08) — chạy song song, không chờ P1 xong mới bắt đầu | Input bổ sung cho chẩn đoán paywall nếu 2 hypothesis P1 không giải thích hết | Coverage funnel VN T9 | Trong tuần | extractor |
| — | **CHƯA đề xuất** áp lại sale 60% VN T10 | Thiếu bằng chứng riêng VN (cơ chế đo ở JP) + rủi ro lặp lại phụ thuộc CR-qua-giảm-giá mà KB đã cảnh báo (Me/Re VN đã xấu nhất danh mục, +120,2% YoY) | — | Chờ kết quả P1 trước khi xét | performance-leader |

### Kill Question (từ The Evil)

> Trước khi route Performance Leader chẩn đoán paywall cho hành động ưu tiên cao nhất báo cáo (−170,7 tr VND Net Profit Δ YoY): **đã tách CR theo nguồn Ads vs Organic chưa** — nếu CR riêng Organic VN T9 không giảm so với T8 trong khi CR Ads thấp hơn kéo CR blended xuống (tỉ trọng User Ads VN đã tăng từ 24,3% lên 43,6% cùng kỳ), thì kết luận "lỗi ở chuyển đổi trả phí" có còn đứng vững, hay toàn bộ hướng chẩn đoán phải đổi sang chất lượng traffic Ads/phân bổ ngân sách kênh? **Chưa trả lời được trong báo cáo này** — đây là việc đầu tiên Performance Leader phải làm, không phải chẩn đoán paywall ngay.

### JP, TW, ID — tóm tắt (action đã chốt sẵn trong sheet T9 Report, không mở lại)

| Market | Vấn đề chính | Action T10 đã chốt (nguồn: sheet T9 Report) | Route theo dõi |
|---|---|---|---|
| JP | Admob + User Organic kéo Re YoY −45,9%; CR/ARPPU ổn | Scale ASA giữa tháng (có điều kiện) · resume Meta (asset IMC Cộng đồng) · mở organic EN | ua-leader |
| TW | Re YoY −47,4% nhưng cắt chi đồng bộ, CR/ARPPU ổn, đạt 86,7% KH | Tối ưu ASA/UAC (không scale) · scale Meta asset mới · theo dõi organic từ 25/9 | ua-leader |
| ID | Re MoM +24,3% (duy nhất dương) nhưng YoY −40,0%, Me/Re sát trần | Không scale thêm, đợi camp Meta T11; theo dõi JLPT-cycle hypothesis | leader-mkt (theo dõi) |

---

## 4. Note

### Phương pháp phân tích (đã thực hiện trong đầu)
- Đã chuẩn hoá MoM daily-avg (T8=31 ngày, T9=30 ngày) cho mọi chỉ số cộng dồn — sheet T9 Report dùng tổng thô (MoM Re Total −7,3%), báo cáo này dùng daily-avg (−4,1%); tỉ lệ (CR/ARPPU/Me-Re) không cần chuẩn hoá vì tử-mẫu cùng co giãn theo ngày.
- Đã cross-check Re Total T9/2026 từ CSV (1.021.552.067) với số sheet (1.021.003.702) — lệch 0,05%, trong sai số thời điểm kéo data.
- Đã đối chiếu CR VN với Retention R7 (nguồn Product Performance Metrics) để tách retention khỏi conversion — không gộp 2 khái niệm.
- Đã áp 3-dimension cost eval (Me/Re_NoAdmob + Net Profit + LTV proxy) cho cả 4 thị trường, không kết luận "xấu đi" một chiều.
- Đã đọc report Admob×CR correlation (2026-10-03): hệ số yếu/không đủ ý nghĩa thống kê ở cả 8 ô thị trường×nền tảng — **không** suy ra "Admob giảm giúp CR tăng" dù JP/TW/ID CR cải thiện cùng lúc Admob giảm.
- Đã đối chiếu KB `insights/vn.md` (T2/2026): rủi ro "VN phụ thuộc CR cao bù User giảm" từng được flag — nay cả CR và Organic cùng giảm, rủi ro đã thành hiện thực.
- Đã chạy VoC scan review Play+ASC VN quanh đầu T9/2026 (`Reviews/asc_reviews_MA_*.csv`, `UA/ASO/Reviews/play_reviews_*.csv`) — phát hiện hypothesis mới (lỗi tra từ/dịch), n nhỏ nên không dùng để kết luận, chỉ để escalate kiểm tra kỹ thuật.
- Đã tính Δ YoY cho toàn bộ 8 chỉ số headline (không chỉ Re) để tự-kiểm-chứng không chọn lọc số có lợi — bảng đầy đủ ở Section 2.
- Báo cáo bản đầu đã qua phản biện The Evil (Brutal, 6 Critical/5 Major/3 Minor) — các fix áp dụng: thêm VoC VN, tách rõ giả thuyết chưa kiểm chứng (demand VN, sale→CR, LTV composition), soften kết luận Admob + paywall VN từ khẳng định sang hypothesis cạnh tranh, thêm cảnh báo base-effect chưa decompose theo thị trường, thêm cảnh báo nhiễu ranking ID/TW. **Chưa fix** (ngoài khả năng 1 phiên): decompose đỉnh T9/2025 theo thị trường, hypothesis đối thủ/platform-wide shock — ghi là data gap, không fix giả.

### Caveats
- **Me/Re khác định nghĩa giữa 2 nguồn:** sheet T9 Report tính "Me tổng" gồm cả Lương NS (104,0tr, số ĐẶT BẰNG cho T9/2025 vì BI không có) + Thuế → Me/Re 32,71%/44,04%. Báo cáo này theo tiền lệ report T8/2026 (`...retention-diagnosis-muc-tieu-t9...`), chỉ tính ME Ads + Booking + Branding (không Lương NS/Thuế, vì đây là chi phí công ty/thuế, không phải chi MKT theo kênh) → Me/Re_NoAdmob 30,16%. Hai số đúng theo định nghĩa riêng, không đối chiếu trực tiếp được.
- GA4 paywall funnel VN T9/2026 chưa có trên đĩa (mới nhất 13–16/08/2026) — cần Extractor trước khi Performance Leader chẩn đoán sâu.
- Cỡ mẫu nhỏ ở ID (Số đơn ~170/tháng) và TW (Số đơn ~157/tháng) — đọc % theo khoảng, không theo điểm (tham chiếu sàn nhiễu đã tính trong report T8/2026, ID iOS ±29%, TW Android ±27%).
- Dept narrative UA/ASO/Performance trong sheet T9 Report chỉ viết chi tiết riêng cho JP; phần VN/TW/ID nằm lồng trong đoạn tổng quan MoM/YoY của UA và Performance — đã trích đúng phần liên quan từng thị trường, không suy diễn thêm.
- Lương NS Thuế T9/2025 là số đặt-bằng theo chỉ định Leader MKT trước (không phải số BI gốc) — nếu loại khoản này, Me tổng kiểu-sheet YoY Total đổi từ −28,5% thành −8,0%; không ảnh hưởng Me/Re_NoAdmob của báo cáo này vì công thức này vốn đã loại Lương NS.
- **Chưa kiểm** giả thuyết đối thủ/thay đổi chính sách store (ranking, ATT/privacy) cùng kỳ — User Organic giảm hai chữ số đồng loạt ở cả 4 thị trường (JP −56,9%, VN −41,4%, TW −53,8%, ID −33,6%) có thể là cú sốc tầm ngành, chưa đối chiếu lịch chạy campaign đối thủ hay policy store T9/2026.
- T9/2025 là đỉnh cục bộ 2025 nhưng **chưa decompose theo thị trường** — không biết JP/VN/TW/ID đóng góp bao nhiêu vào đỉnh, nên độ lớn YoY riêng-thị-trường (dùng xếp ưu tiên ở §1) có thể đổi sau khi decompose.
- Review VoC VN (§3) là toàn bộ khối lượng có trên đĩa trong kỳ, không phải mẫu — n=12 là giới hạn cứng của nguồn hiện tại (ASC pull tới 13/09, Play pull tới 07/09), không phải do lọc.

### Nguồn dữ liệu
- `products/MA/Raw Data/Business Metrics/{2025,2026}/MA_busMetrics_{JP,VN,TW,ID,US,KR,HK,TH,DE,CN,FR,Other}_{iOS,Adr,Web}_*.csv` + `MA_busMetrics_Overhead_{năm}.csv`
- `products/MA/Raw Data/Product Performance Metrics/{2025,2026}/MA_productPerf_monthly_*.csv`
- `products/MA/Raw Data/Reviews/asc_reviews_MA_2025-09-01_2026-09-13.csv` (lọc territory=VNM) · `products/MA/Raw Data/UA/ASO/Reviews/play_reviews_2026-06-09_2026-09-07.csv` (lọc reviewer_language=vi)
- Google Sheet `1hJIQvdCwIE6-UZhl4qFy3SFWsNm3v9B5r7M_5oMVg0s`, tab "T9 Report" (gid=263940469)
- `products/MA/knowledge-base/insights/vn.md`, `global.md`
- `products/MA/Reports/Business/all/2026/10/all_business_all_20261003_admob-cr-correlation_2025-01_2026-09.md`
- `products/MA/Reports/Business/all/2026/09/all_business_all_20260908_retention-diagnosis-muc-tieu-t9_2026-08.md`
