# Control UAC Autopilot của Mazii — nguồn từng con số

> **Trạng thái:** số liệu vẫn DRAFT — chờ LuongTD chốt (plan B4). Chế độ `AUTO` từ 14/11/2026 (mở quyền ghi theo thiết kế nhiều máy — mục 12): chỉ có hiệu lực trên máy đang giữ khoá (GG, MA) có chìa ghi, sau khi LuongTD trả lời thư đề nghị bằng `KICHHOAT`. Không còn khối `activation` phải khai: máy giữ khoá tự gửi thư đề nghị khi mã khoá lệch (`docs/uac-autopilot.md` §2.15).
> **Dựng ngày:** 06/11/2026 · **Yêu cầu bởi:** Leader MKT - LuongTD · **File máy đọc:** [`google_uac_control.json`](google_uac_control.json)
> **Số Google Ads tới 04/11/2026** — file `campaign_daily` kéo 05/11/2026. Hai ngày cuối (03–04/11) conversion có thể còn về thêm.

Ký hiệu nguồn dùng bên dưới (mọi đường dẫn tính từ `products/MA/`):

| Mã | File | Cửa sổ dùng |
|---|---|---|
| **[CD]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_campaign_daily_6370387918_MA_2024-10-01_2026-11-04.csv` | 60 ngày 06/09–04/11/2026; 28 ngày 08/10–04/11/2026 |
| **[GEO]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_geo_daily_6370387918_MA_2026-09-01_2026-10-07.csv` | 01/09–07/10/2026 |
| **[CA]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_conversion_action_6370387918_MA_snapshot.csv` | ảnh chụp (file ngày 11/10/2026) |
| **[UI]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_ui_change_history_6370387918_MA_2024-11-05_2026-11-05.csv` | thay đổi gần nhất tới 05/11/2026 |
| **[KPI]** | `product-info/kpi-targets-2026.md` | §0A (tab `Final KPI 2026 Ver2`) + §4 (KPI T8–T12 theo thị trường) |

---

## 1. Ô và camp được quản

Ô = thị trường × Android × install. Mỗi ô đúng một camp App campaign Android **đang ENABLED** của Mazii trên tài khoản `6370387918` [CD]. Tài khoản `6047750482` không có chi trong 60 ngày [CD bản `6047750482`, dữ liệu dừng 12/08/2025]. Tài khoản thứ ba trong khai báo sản phẩm (`4318252161`) chưa có file nào trên máy — chưa kiểm được có camp Mazii đang chạy ở đó hay không.

| Ô | Camp (campaign_id) | Tên camp | app_id | Người phụ trách |
|---|---|---|---|---|
| `JP\|android\|install` | 24380296981 | JP_MA_And_DuongPA | com.mazii.dictionary | DuongPA |
| `VN\|android\|install` | 19925808462 | VN_MA_Trungdt_T4 | com.mazii.dictionary | TrungDT |
| `TW\|android\|install` | 19934013094 | TW_MA_Trungdt_T4 ( Từ điển & dịch ) | com.mazii.dictionary | TrungDT |
| `ID\|android\|install` | 21129942194 | ID_MA_Trungdt_install_25/3 | com.mazii.dictionary | TrungDT |
| `US\|android\|install` | 21140370429 | US_MA_Trungdt_Install_1/4 | com.mazii.dictionary | TrungDT |

- **Không quản:** `JP_MA_And_Trungdt 3/4` (23723358427, đã PAUSED, chi tới 20/10) — khai ở `replaces` của camp JP mới, vì camp mới chạy từ 20/10 và ngân sách của nó được đổi tên từ ngân sách camp cũ [UI 20/10/2026]. `VN_MA_iOS_LuongTD_Install` (23979965264) là iOS, đã PAUSED.
- **Một nước mỗi camp:** 100% chi của 5 camp (trừ camp JP mới chưa có trong file) rơi vào đúng một nước [GEO] → `multi_country: false`.
- **app_id + Android:** 4 camp VN/TW/ID/US mang `com.mazii.dictionary`, `GOOGLE_APP_STORE` [GEO]. Camp JP mới chưa có trong [GEO]; app_id lấy theo camp cũ nó thay thế (cùng `com.mazii.dictionary`) — **máy sẽ kiểm lại app_id live trước mọi lệnh ghi**.
- **`allowed_levers`:** lúc dựng (06/11) cả 5 camp đủ 3 cần (ngân sách ngày, tCPA, bật/tắt); 13/11 thêm đòn cấu trúc (mục 11), 14/11 thêm `text_assets` (mục 12). Không camp nào mang token `_anhdm_` (bảng quyền ở `.claude/skills/ua-paid-ads-specialist/SKILL.md`), nên không có camp nào bị giới hạn chỉ ngân sách + bật/tắt.

## 2. KPI CPI theo ô — cầu nối định nghĩa

**Định nghĩa CPI của ô (`google_install_conversions`):** chi ÷ cột `conversions` của Google. Ở Mazii, conversion chính đang bật là Firebase **First open** Android (`Mazii All (iOS Android Web) - Japanese Translator & Dict. (Android) First open`, id 6458580646, `ONE_PER_CLICK`) [CA]. Hành động "Tu dien Nhat Viet Mazii (Android) installs" (lượt cài Play, id 238483342) cũng ENABLED nhưng không phải con số dùng để tính CPI.

**Cầu nối sang KPI của sản phẩm:**

| Định nghĩa | Đếm gì | Quan hệ với CPI của ô |
|---|---|---|
| `CPI ads` trong [KPI] | `ME Ads` ÷ `User Ads` (BusMetrics, gộp mọi kênh trả phí: Google, ASA, Meta, TikTok) | Nguồn của KPI ô, dùng **1 : 1** |
| `User Ads` (BusMetrics) | Install event gán cho quảng cáo (first + re-install) — `knowledge-base/data-notes/metric-definitions.md` | Cùng họ sự kiện "mở app lần đầu" với First open → không quy đổi |
| Google First open | Conversion chính của camp [CA] | = mẫu số CPI của ô |
| Google lượt cài Play | Hành động `GOOGLE_PLAY_DOWNLOAD` | ≈ 1,2 × First open (phát hiện P0a, commit `3fc5ddba`) → CPI theo lượt cài Play ≈ KPI ÷ 1,2. **Không so** cột này với KPI |

Giả định của bản nháp: KPI ô Google = `CPI ads` của thị trường, không hệ số. Hai điểm chưa kiểm: (a) KPI gộp mọi kênh, chưa tách riêng Google (BusMetrics trên đĩa chỉ tới 08/2026, không trùng cửa sổ 60 ngày); (b) tỉ lệ 1,2 lấy từ ghi chú commit P0a — file `campaign_conv_action_daily` không có trên máy này (bị gitignore), chưa đo lại theo từng camp.

| Ô | KPI CPI (VND) | Nguồn [KPI] | CPI Google thực 60 ngày [CD] | CPI 28 ngày [CD] | Thực ÷ KPI (60 ngày) |
|---|---|---|---|---|---|
| JP | **10.000** | §0A dòng "So với bản V1": `CPI ads JP = 10.000 VND (V1: 10.500)` | 9.143 (104.586.373 ₫ ÷ 11.439) | 9.085 | 0,91 |
| VN | **1.900** | §4 VN, dòng `CPI ads` T8–T12 (bản V1) | 1.506 (12.212.406 ₫ ÷ 8.109) | 1.600 | 0,79 |
| TW | **11.500** | §4 TW, dòng `CPI ads` (bản V1) | 8.936 (30.178.354 ₫ ÷ 3.377) | 9.073 | 0,78 |
| ID | **940** | §4 ID, dòng `CPI ads` (bản V1) | 868 (37.330.759 ₫ ÷ 42.998) | 895 | 0,92 |
| US | **11.747** | §4 US, dòng `CPI ads` (bản V1) | 12.279 (12.795.004 ₫ ÷ 1.042) | 13.364 | **1,05** |

- Ô JP gồm cả camp cũ (06/09–20/10) và camp mới (20/10–04/11) để đủ 60 ngày.
- **Tháng:** 2026-11 và 2026-12 lấy cột T11, T12 của [KPI] (CPI ads không đổi giữa các tháng). **2027-01 → 2027-03 chưa có KPI 2027 trong repo**; bản nháp giữ nguyên mức T12 để ô không bị đánh INVALID khi sang năm. LuongTD cần thay bằng KPI 2027 khi có.
- `pre_autopilot_cpi` của ô = CPI Google thực 60 ngày ở bảng trên (sàn 0,8 × dùng giá trị này).
- `seasonal_factor = 1,0`, `tcpa_floor = null`, `daily_budget_ceiling = null` — không có nguồn nào cho các giá trị khác.

## 3. Ngân sách tháng theo ô

Không có nguồn ngân sách riêng cho Google trong knowledge-base/product-info. `ME Ads` ở [KPI] §4 là ngân sách gộp mọi kênh, không dùng làm trần Google. Vì vậy:

**`monthly_budget` = chi 60 ngày của ô ÷ 60 × số ngày của tháng, làm tròn lên 100.000 ₫** [CD, 06/09–04/11/2026].

| Ô | Chi 60 ngày (₫) | Chi TB/ngày (₫) | 2026-11 (30 ngày) | 2026-12 | 2027-01 | 2027-02 (28 ngày) | 2027-03 | Chi thực T10/2026 [CD] | Chi TB/ngày 28 ngày |
|---|---|---|---|---|---|---|---|---|---|
| JP | 104.586.373 | 1.743.106 | 52.300.000 | 54.100.000 | 54.100.000 | 48.900.000 | 54.100.000 | 52.358.118 | 1.637.516 |
| VN | 12.212.406 | 203.540 | 6.200.000 | 6.400.000 | 6.400.000 | 5.700.000 | 6.400.000 | 6.437.924 | 205.628 |
| TW | 30.178.354 | 502.973 | 15.100.000 | 15.600.000 | 15.600.000 | 14.100.000 | 15.600.000 | 14.524.972 | 466.632 |
| ID | 37.330.759 | 622.179 | 18.700.000 | 19.300.000 | 19.300.000 | 17.500.000 | 19.300.000 | 18.942.474 | 609.434 |
| US | 12.795.004 | 213.250 | 6.400.000 | 6.700.000 | 6.700.000 | 6.000.000 | 6.700.000 | 6.460.881 | 215.730 |

Hệ quả cần biết khi chốt: phong bì ngày của máy = min(phần còn lại ÷ số ngày còn lại, 1,10 × ngân sách tháng ÷ số ngày) (plan §3.2). Với ngân sách tháng = mức chi hiện tại, máy chỉ có ~10% chỗ để scale. Muốn máy được tăng volume khi CPI biên còn rẻ thì LuongTD nâng `monthly_budget` của ô đó.

Tham chiếu (không đưa vào file): `ME Ads` T11 bản V1 [KPI §4] — JP 147 tr, VN 25 tr, TW 52 tr, ID 28 tr, US 14 tr; chi Google theo mức hiện tại chiếm khoảng 36% · 25% · 29% · 67% · 46%.

## 4. Mốc trước autopilot của từng camp (`pre_autopilot`)

| Camp | `cpi28` [CD 08/10–04/11] | `tcpa` gần nhất [UI] | `budget` ngày gần nhất [UI] |
|---|---|---|---|
| JP 24380296981 | 9.000 (chỉ 16 ngày: camp chạy từ 20/10) | 8.800 (20/10/2026) | chưa có — [UI] chỉ ghi đổi tên ngân sách, không ghi số tiền |
| VN 19925808462 | 1.600 | 2.400 (05/11/2026, từ 1.600) | 400.000 (07/10/2026) |
| TW 19934013094 | 9.073 | 8.840 (27/05/2026) | 800.000 (16/09/2026) |
| ID 21129942194 | 895 | 900 (15/10/2026) | 800.000 (07/10/2026) |
| US 21140370429 | 13.364 | 12.054 (16/04/2026) | 600.000 (05/02/2026) |

tCPA và ngân sách lấy từ dòng thay đổi gần nhất cấp camp trong [UI], chưa đối chiếu ảnh chụp `campaign_settings` (chưa có file trên máy này). Máy luôn đọc giá trị live trước khi đề xuất, nên lệch ở đây không gây ghi sai.

## 5. Người duyệt và người nhận (chỉ handle — email nằm ở `config/autopilot_people.json` và/hoặc danh bạ người duyệt riêng của máy giữ khoá, hai nguồn được gộp)

| Tier | Handle | Căn cứ |
|---|---|---|
| T1 | TrungDT, DuongPA | plan §5 ("UA phụ trách sản phẩm (MA: TrungDT, DuongPA)"); `config/team-roster.md` — User Acquisition, project MA |
| T2 | AnhBTN, LuongTD | plan §5; roster — Leader MKT |
| T3 | LuongTD | plan §5 + đầu plan (LuongTD có quyền cao nhất dự án automation) |

Người nhận (LuongTD chốt 11/11/2026 cho mọi sản phẩm): `to` = người phụ trách UA + Leader MKT (TrungDT, DuongPA, AnhBTN); `cc` = NinhLT + LuongTD; `t3_cc` rỗng vì NinhLT đã nhận mọi thư. LuongTD còn được Cc mọi thư của hệ thống qua khối `approval_people` của `config/autopilot_core.json`. `no_campaign_quality_policy = T1` (mặc định plan Q9; Mazii có GA4 gắn camp nên chính sách này ít khi dùng tới).

## 6. Việc LuongTD cần chốt trước khi kích hoạt

1. **KPI VN/TW/ID/US đang là số bản V1.** [KPI] ghi các bảng chi phí §2–§5 là số V1 "không dùng làm KPI", và bản Ver2 chỉ ghi lại CPI ads của JP. Cần đọc lại tab `Final KPI 2026 Ver2` để thay 4 số này.
2. **KPI 2027-01 → 2027-03** đang tạm giữ mức T12/2026.
3. **Ô US đang vượt KPI** (thực ÷ KPI = 1,05 trong 60 ngày, 1,14 trong 28 ngày) → máy sẽ xếp ô này vào chế độ sửa CPI ngay ở bản shadow đầu tiên.
4. **tCPA của camp VN vừa đặt 2.400 (05/11/2026)**, cao hơn trần cứng 1,2 × KPI = 2.280. Máy không bao giờ đặt tCPA trên trần này, nên đề xuất đầu tiên cho VN có thể là kéo tCPA xuống — nếu 2.400 là chủ ý (đợt JLPT, nhóm quảng cáo `JLPT T12/2026` tạo cùng ngày) thì cần nâng KPI VN hoặc khai `blackouts` cho ô VN.
5. **`time_zone` = `Asia/Saigon`**: lấy theo `customer.timeZone` của tài khoản 6370387918, nơi có cả 5 camp được quản, trong ảnh chụp `campaign_settings` ngày 07/11/2026. Tài khoản 6047750482 dùng `Asia/Tokyo`, nhưng ở đó chỉ có camp MA đang PAUSED. Thêm camp của tài khoản đó vào danh sách quản thì phải xem lại múi giờ. Thiếu `time_zone` thì sản phẩm không lên được chế độ ghi.
6. **`season_events`**: lịch mùa vụ trong `config/seasonal_calendar.json` theo thị trường, không theo ngành — nên ngoài ngày lễ (áp cho mọi sản phẩm), máy chỉ đóng băng lệnh tăng quanh các mốc kỳ thi có tên trong danh sách này. Đang khai 5 mốc JLPT đã công bố của JP/VN/TW/ID (sản phẩm thuộc nhóm ngôn ngữ `ja`); HSK/TOPIK/TestDaF/TOCFL không còn chặn tăng của sản phẩm này.
7. Ngân sách tháng = mức chi hiện tại (mục 3) — nâng lên nếu muốn máy có chỗ scale.

## 7. Từ khoá và nội dung cốt lõi — không bao giờ gỡ (LuongTD yêu cầu 10/11/2026)

**Luật:** máy và người đều không được gỡ phần cốt lõi về từ điển của Mazii.
- **ASA:** không pause, không negative, không dừng camp chứa từ khoá `japanese dictionary` (và các biến thể cùng nghĩa). Được chỉnh bid, nhưng không hạ tới mức làm từ khoá mất hiển thị.
- **UAC:** brief xoay asset không được đề xuất gỡ asset mang thông điệp từ điển (dictionary). Nếu asset đó yếu thì chỉ được thêm bản mới cùng thông điệp, không gỡ bản cũ.

**Máy CHƯA canh luật này (đã kiểm code 10/11/2026):**
- ASA chỉ bảo vệ tên thương hiệu (`mazii | mazi | maji dictionary`, `config/asa_portfolio.json`), và chỉ chặn lệnh thêm negative chứa thương hiệu. Từ khoá chung `japanese dictionary` không được bảo vệ. Máy vẫn có thể:
  - tạm dừng từ khoá (luật R1);
  - hạ bid nhiều lần (R3, R4, R6);
  - thêm negative ở camp khác (S2);
  - dừng cả camp chứa nó (S6).
- UAC chọn asset cần thay chỉ theo số (IPM, tỉ trọng hiển thị), không xét nội dung. Một headline về từ điển có thể bị đề xuất thay. Máy không tự sửa asset, người vẫn làm tay trên Google Ads.

**Tạm thời, trước khi máy có danh sách bảo vệ:** ở ASA, khai mã thực thể của từ khoá vào mục `hold` trong `asa_autopilot_control.json`, hoặc gắn `claude-hold` vào tên camp/ad group. Cách này đóng băng hoàn toàn (máy cũng không chỉnh bid nữa). Ở UAC, người đọc brief giữ lại asset từ điển.

## 8. Phanh giá trị LTV/CAC (`value_guard`) — bản nháp, chưa bật (11/11/2026)

Khối `value_guard` trong `google_uac_control.json` đang `enabled: false`: máy chỉ tính và in LTV/CAC 28 ngày, mục tiêu và hệ số trần chi k vào báo cáo ngày (mục "LTV/CAC theo thị trường"), chưa đụng trần chi. Sổ tay: `docs/uac-autopilot.md` §2.8.

| Thị trường | Me/Re KPI cả năm 2026 | Phần chi quảng cáo trong Me (`ads_share`) | Mục tiêu LTV/CAC suy ra |
|---|---|---|---|
| JP | 19,1% | 72,9% (ME Ads 67,7% + Thuế 5,2%) | 7,18 |
| VN | 18,6% | 43,8% (40,0% + 3,8%) | 12,27 |
| TW | 52,5% | 79,4% (73,9% + 5,5%) | 2,40 |
| ID | 46,2% | 63,5% (59,6% + 3,9%) | 3,41 |
| US | 60,3% | 93,9% (90,8% + 3,1%) | 1,77 |

Nguồn: `kpi-targets-2026.md` §0A (cột "Me/Re cả năm", tab Final KPI 2026 Ver2) và §3 (cơ cấu chi theo thị trường). Mục tiêu = 1 ÷ (Me/Re KPI × phần chi quảng cáo), vì Me KPI gồm cả Lương NS, Tool, Booking, Branding còn ME trong BusMetrics theo nền tảng chỉ có quảng cáo + thuế.

**Vì sao chưa bật — cần LuongTD chốt:**
1. `ads_share` lấy từ cơ cấu chi của bản V1; tab Ver2 không có cơ cấu chi theo thị trường.
2. Me/Re KPI theo thị trường chỉ có số cả năm 2026, chưa có theo tháng và chưa có KPI 2027 (từ tháng 1/2027 máy coi như chưa khai mục tiêu).
3. Báo cáo chỉ-báo-cáo ngày 11/11/2026 (cửa sổ 12/10–08/11): JP 4,59 so với mục tiêu 7,18 (tỉ số 0,64), VN 5,12 so với 12,27 (0,42); TW, ID, US sát hoặc trên mục tiêu. Bật ngay thì máy cắt trần chi JP và VN mỗi tuần 15% cho tới sàn, xung đột với KPI volume. Khi Me/Re và volume mâu thuẫn thì KPI nào thắng là quyết định của LuongTD/CMO.
4. Nên chạy chỉ-in 2–4 tuần rồi mới bật.

## 9. Trả lời thư bằng câu tự nhiên (`approval_nl`) — bật, có hiệu lực sau KICHHOAT (11/11/2026)

`approval_nl.enabled: true`: người duyệt trả lời thẳng trên thư đề xuất / biên nhận / thư ngày bằng câu thường ("ok duyệt hết", "cái thứ 2 thì không", "chỉ tăng 10% thôi", "dừng lại"). Máy luôn trả lời lại "Máy hiểu: …" trong cùng luồng; lệnh tăng chi chưa rõ thì máy hỏi lại và chỉ làm khi người trả lời "đúng". Sổ tay: `docs/uac-autopilot.md` §2.9.

| Điều kiện | Nguồn |
|---|---|
| Policy `approval.nl` (model ghim, trần lượt gọi, hạn xác nhận) | `config/uac_autopilot.json` → `_default.approval.nl` |
| Máy giữ khoá (GG, MA) có lệnh `claude` đã đăng nhập | **Chưa kiểm trên máy nào** (rep_36 §2). Không có thì máy tự tắt phần hiểu câu, ghi cảnh báo P2 `NL_UNAVAILABLE`, vẫn đọc cú pháp cứng và mọi câu có chữ "dừng" |
| Có hiệu lực | Sau `KICHHOAT` (khối này nằm trong mã băm control) |

Muốn tắt: đặt `enabled: false` rồi `KICHHOAT` lại. Lệnh `DỪNG` bằng câu tự nhiên ("dừng lại", "tạm dừng hết") luôn được hiểu kể cả khi tắt.

## 10. Máy tự thay chữ quảng cáo (`text_assets`) — đã khai cho 5 camp (14/11/2026), CHƯA ghi được vì thiếu `copy_policy`

Engine đã có đòn thay chữ (LuongTD mở ngoại lệ 10/11/2026, `docs/uac-autopilot.md` §2.10): mỗi lần đổi đúng một dòng headline/description của một ad, qua bộ kiểm chữ tất định, tự hoàn khi Google từ chối hoặc chấm +14 ngày không đạt. Ảnh/video vẫn chỉ gợi ý.

Bảng dưới là hiện trạng lúc viết (11/11/2026); cập nhật 14/11/2026 ở cuối mục. Lúc đó control MA **chưa** khai `text_assets` cho camp nào, vì:

| Việc | Hiện trạng |
|---|---|
| Ngôn ngữ máy được viết theo camp (`text_languages`) | Chưa chốt — camp JP chạy chữ Latin, Việt và Hán cùng lúc (rep_35 §3), không suy ra được từ thị trường |
| Khối `copy_policy` (thuật ngữ bổ sung, chữ cấm riêng, số được viết như "N5") | Chưa khai — thiếu thì bộ kiểm chữ từ chối mọi dòng |
| `product_core.json` | Đang DRAFT (chủ đề từ điển đa ngôn ngữ là thuật ngữ bắt buộc của dòng mới) |
| Bản chụp chữ theo ad (preset `ad_text` của bộ kéo Google Ads) | Preset mới; máy giữ khoá chỉ kéo hằng ngày khi có camp bật đòn chữ |
| Ba điểm chưa xác minh trên Google thật (rep_35 §1) | Sửa danh sách chữ có đưa cả ad vào duyệt lại không; khôi phục chữ cũ có trả đúng asset cũ không; lượt kiểm hợp lệ bắt được bao nhiêu lỗi chính sách. Cách thử: chạy thử công cụ ghi với `--text-swap` (không ghi thật) trên đúng một ad |

Bật: thêm `"text_assets"` vào `allowed_levers` + `"text_languages": [...]` của camp, khai `copy_policy`, rồi `KICHHOAT` (các khối này nằm trong mã băm control). Khuyến nghị chạy chỉ đề xuất 2–4 tuần trước khi cho máy ghi.

**Cập nhật 14/11/2026:** `text_languages` đã khai (mục 11) và `text_assets` đã thêm cho cả 5 camp (mục 12). Còn thiếu `copy_policy` (`product_core.json` vẫn DRAFT): bộ kiểm chữ từ chối mọi dòng → máy CHƯA ghi chữ nào, kể cả chữ cho ad group mới, và yêu cầu `TEST` bị từ chối ngay. Ba điểm chưa xác minh trên Google thật ở bảng trên vẫn còn nguyên.

## 11. Khung camp v3: key content, gán tải, test (13/11/2026)

Theo SPEC Autopilot v3 §E. Bản nháp máy dựng từ dữ liệu thật nằm ở [`structure_draft.json`](structure_draft.json) cùng thư mục (`python scripts/autopilot_structure_draft.py --product MA --write`). Thêm `--diff` để so bản nháp với control và `product_core.json` hiện tại. **Mọi sửa dưới đây làm đổi mã băm → MA về SHADOW ở cả UAC và ASA, cần LuongTD `KICHHOAT` lại sau khi đọc báo cáo SHADOW đầu tiên.**

**Sửa thẳng — lỗi khai báo rõ ràng:**

| # | Đã sửa | Vì sao | Nguồn |
|---|---|---|---|
| E1-a | `unmanaged_assign`: camp 24435887738 (`VN_MA_JLPT_Duongpa 6/11`) → ô `VN\|android\|install` | Camp ENABLED từ 06/11 chưa khai làm máy chỉ cho GIẢM ở cả 5 ô Android. Đây chỉ là gán tải: máy không ghi camp này, không quyết ngân sách | `campaign_settings` 07/11: ENABLED / LEARNING, tCPA 1.700, 200.000 ₫/ngày |
| E1-b | `ignore`: 20880998531, 20953777592, 21185579903 | Ba camp KhaNV còn "ENABLED" nhưng đã hết hạn chạy (2024), 0 chi 60 ngày | `campaign_settings` 07/11 + `adgroup_network_daily` 08/09–06/11 |
| E1-e | `ad_groups` + `text_languages` cho 5 camp: 47 ad group gán key content, `EN Best` = trộn chủ đề, `VN - Video` chưa khai | Máy chỉ thay chữ, dừng vì thua, lấy media theo chủ đề ở ad group đã khai. `VN - Video` tên không cho biết chủ đề — người khai | tên ad group + chữ đang bật 09/11 (camp JP chạy 4 ngôn ngữ → ngôn ngữ theo tiền tố tên `EN` / `VN` / `ID` / `TW`) |
| E1-f | 5 camp thêm đòn `ad_group_status`, `ad_status`, `ad_group_create`, `campaign_clone` | Quyền tạo / tạm dừng LuongTD cấp 11/11/2026 (không bao giờ xoá). Lúc đó **không** thêm `text_assets` (14/11/2026 đã thêm — mục 12) | — |

`text_languages` nay đã khai cho cả 5 camp (dòng "Ngôn ngữ máy được viết theo camp" ở mục 10 không còn là việc chờ). Từ 14/11/2026 camp có `text_assets`, nhưng chừng nào chưa có `copy_policy` thì máy vẫn không tự thay chữ (mục 10).

**Để nháp — quyết định kinh doanh (SPEC §E.3):**
- 5 ô core: `structure.allow_test = true` (LuongTD đã yêu cầu cơ chế test; mỗi test vẫn cần thư TEST + người xác nhận), lúc đó `allow_create = false` (14/11/2026 đã mở — mục 12), không khai `ad_group_plan` → máy không tự thêm ad group key content.
- Ô chuyên đề `VN|android|install_jlpt` chỉ ghi ở `_proposed_cells` (engine không đọc): KPI 1.900; T11 5,0 tr (200.000 ₫ × 25 ngày 06–30/11); T12 1,2 tr (200.000 ₫ × 6 ngày tới kỳ thi 06/12); `end_after` 06/12/2026, hết hạn thì tạm dừng. Người chốt: PIC VN + LuongTD — chuyển khối này sang `cells` và đổi `unmanaged_assign` của 24435887738 thành `campaigns[]` thuộc ô mới. Lưu ý: T12 1,2 tr ≈ 38,7 nghìn/ngày = 22,8 × tCPA 1.700, dưới mức 50 × Google khuyên (≈ 85 nghìn/ngày); máy không tự dựng camp chuyên đề dưới mức này.

**Trần ô của bộ ghi** (Σ ngân sách ngày các camp đang chạy của ô, kể cả camp gán tải, ≤ 1,5 × ngân sách tháng ô ÷ 30 ngày tháng 11). Ngân sách ngày đọc từ ảnh chụp `campaign_settings` 07/11/2026:

| Ô | Ngân sách tháng 11 | Trần ngày (1,5 ×) | Σ ngân sách ngày đang chạy | Hệ quả |
|---|---:|---:|---:|---|
| JP | 52,3 tr | 2.615.000 | 2.500.000 | còn chỗ ~4% |
| VN | 6,2 tr | 310.000 | 600.000 (camp VN 400.000 + camp JLPT 200.000) | bộ ghi chặn mọi lệnh TĂNG / bật ở ô VN |
| TW | 15,1 tr | 755.000 | 800.000 | bộ ghi chặn lệnh TĂNG |
| ID | 18,7 tr | 935.000 | 800.000 | còn chỗ ~17% |
| US | 6,4 tr | 320.000 | 600.000 | bộ ghi chặn lệnh TĂNG |

Giảm, tạm dừng không bị trần này chặn. Muốn máy tăng được ở VN / TW / US thì phải nâng ngân sách tháng của ô (mục 3) hoặc chốt ô JLPT.

**`product_core.json` lên schema 2:** 9 key content (kanji, jlpt, ssw, ai, learn, translate, notebook, hiragana, jft). Chỉ thuật ngữ có bằng chứng trong dữ liệu của MA (tên ad group, chữ asset, keyword ASA) vào `terms`; còn lại ở `_unverified_terms` (máy bỏ qua). Chủ đề `ai` phân biệt hoa thường ("Ai cũng học được" không tính là AI). Hạt keyword lợi thế (`seeds`) cho JP / US / VN / TW = keyword có chi + install 90 ngày khớp mẫu bảo vệ.

**ASA (`asa_autopilot_control.json`):** khai loại 23 camp có chi 90 ngày (gồm 12 camp đã dừng); khuôn 5 nhóm; thị trường JP / VN / TW / US / ID khai đủ, lúc đó chưa mở dựng khuôn / tách / negative chéo (14/11/2026 đã mở cả 5 — mục 12); `install_metric` vẫn trống; `structure.allow_test = true`. Bộ dựng nháp xếp loại theo tỉ trọng chi keyword và đánh dấu 10 camp là "trộn" (≥ 2 loại cùng ≥ 25% chi); 14/11/2026 control đã khai `mixed: true` cho đủ 10 camp này theo số đo (lệnh tăng ở camp trộn phải qua LEADER duyệt) — leader ASA xem lại từng camp.

**Dữ liệu còn thiếu cho lần dựng sau:** trạng thái từng ad group (ad group 0 chi chưa biết đang dừng hay không được phân phối) và chữ theo từng ad (preset `ad_groups`, `ad_group_ad_media` của bộ kéo Google Ads — chưa kéo cho MA).

## 12. Mở quyền ghi 14/11/2026 (nhiều máy, D7)

Theo thiết kế nhiều máy (R2: quyền ghi thật nằm ở chìa ghi trên từng máy; cửa người còn lại là `KICHHOAT`). Không bịa thêm KPI / ngân sách / camp.

- **UAC** (`google_uac_control.json`): `mode` AUTO (sản phẩm + 5 camp); 5 ô bật `structure.allow_create` + `allow_test`; 5 camp thêm `text_assets` (đã có `text_languages`). `copy_policy` CHƯA khai → chưa ghi chữ được (mục 10); `value_guard` (tắt) và `approval_nl` (bật) giữ nguyên.
- **ASA** (`asa_autopilot_control.json`): JP / VN / TW / US / ID mở `allow_create` / `allow_split` / `allow_cross_negative`; 10 camp trộn khai `mixed: true`.
- Đổi control = mã khoá control đổi → máy đang giữ khoá (GG, MA) / (ASA, MA) tự gửi thư 1/2 + 2/2 xin `KICHHOAT`; LuongTD đọc báo cáo rồi xác nhận lần cuối qua thư. Máy không có chìa ghi vẫn chỉ báo cáo. Các việc chốt số ở mục 6 vẫn còn nguyên.
