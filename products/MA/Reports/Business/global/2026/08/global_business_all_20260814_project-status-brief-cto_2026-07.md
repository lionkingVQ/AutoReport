# Báo cáo tình hình dự án Mazii

> **Report Date:** 14/08/2026
> **Kỳ số liệu:** Kinh doanh chuỗi T6/2025–T7/2026 (14 tháng, tách iOS/Android) · Retention T1–T7/2026 so TB 2025 (mobile gộp)
> **Nguồn:** Business Metrics · Dự án Retention (sheet 010826) · KB positioning · báo cáo đối thủ AppTweak · tài liệu Product (report-dailies) · campaign "Sống tốt ở Nhật" · số đến 31/07/2026
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Marketing Intelligence Hub (Claude)
> **Yêu cầu bởi:** Leader MKT - LuongTD

Bản trực quan (dashboard 4 tab, có biểu đồ): [`Reports/Visual/global_visual_all_202608_overview_2026-07.html`](../../../../Visual/global_visual_all_202608_overview_2026-07.html)

---

## 1 · Tổng quan — Mazii là gì

Mazii là **từ điển & nền tảng học tiếng Nhật**, từ điển tiếng Nhật lớn nhất thế giới với **~5,5 triệu người dùng/năm**. Chạy trên **Android, iOS, Web**. Kiếm tiền chủ yếu qua gói trả phí (Transfer/IAP) + quảng cáo (Admob) + Web.

**Sản phẩm làm gì (chi tiết tính năng):**
- **Từ điển** Nhật–Việt/Anh: tra từ vựng + Hán tự (kanji) — tính năng lõi.
- **Dịch đa phương thức**: hình ảnh, văn bản, giọng nói; OCR kanji (đã xác nhận tốt hơn Google Translate).
- **Học từ vựng · SRS**: Personalized Notebook + Flashcard + lặp lại ngắt quãng riêng (không dùng Anki) — nâng cấp lớn T4/2026.
- **Đọc báo song ngữ**: tin tiếng Nhật kèm tra từ tại chỗ.
- **Luyện thi JLPT**: ~100 đề, có tính mùa vụ.
- **Cộng đồng in-app**: hỏi đáp, học cùng nhau.

Linh vật **Maziiko**. **Ưu tiên kinh doanh 2026:** cải thiện **retention**; giữ **CR & ARPPU** không giảm (TW: tối ưu CPI + giữ lượng user; ID: fix CR + tăng ARPPU). Tầm nhìn 2030: hệ sinh thái tiếng Nhật số 1 thế giới.

**Bốn thị trường chính (US đã loại khỏi trọng tâm kỳ này):**
| TT | Trạng thái | Vị thế | Ưu tiên |
|---|---|---|---|
| JP | Mature | Contender #2 | Tối ưu hiệu suất, dựng lại organic |
| VN | Mature | Dominant #1 (~50%) | Phòng thủ + monetization |
| TW | Growth | Contender | Tối ưu CPI + giữ lượng user |
| ID | Growth | Contender | Fix CR + tăng ARPPU |

---

## 2 · Kinh doanh & thị trường (chuỗi T6/2025 – T7/2026)

**Điểm chốt (đã hiệu chỉnh sau phản biện):** Doanh thu báo cáo (gồm Admob) giảm ~27% YoY, và **~81% mức giảm nằm ở Admob**. Admob giảm vì **hai lý do**: (a) Product **chủ động cắt** quảng cáo — chiến lược ứng phó khi thấy retention giảm (ads hại trải nghiệm); (b) **retention/user giảm → ít lượt hiển thị**. Nên không đọc là "thị trường sập", cũng không phải "chỉ là quyết định nội bộ". Bóc Admob ra, **doanh thu ex-Admob (phần MKT can thiệp) chỉ giảm ~9% YoY** (iOS −6%, Android −15%); **purchase CR gần đi ngang** ở tổng và **ARPPU tăng**. Điểm cần theo dõi thật: Android ex-Admob mềm hơn iOS, lượt cài organic bào mòn (vấn đề volume), và ID có purchase CR giảm thật.

| Nền tảng | Re T7/26 | YoY (báo cáo) | ex-Admob YoY | Admob % mức giảm | Admob % Re | Organic YoY | Paid YoY |
|---|---|---|---|---|---|---|---|
| iOS | 775M | -19.7% | **-6.1%** | ~81% | 30.8% | -34% | +65% |
| Android | 313M | -39.5% | **-14.9%** | ~81% | 27.9% | -25% | -7% |

### iOS — chi tiết từng thị trường (số T7/2026)
Re báo cáo −20% YoY nhưng ex-Admob chỉ −6%; paid +65% YoY. Purchase CR ở tổng đi ngang, ARPPU +3%. Organic hụt chủ yếu do cầu tìm kiếm category co lại (thứ hạng store giữ) — xem phần 3.

| TT | Re T7/26 | YoY | ex-Admob YoY | PoP | User tổng (ΔYoY) | CR (ΔYoY) | ARPPU (ΔYoY) | Me/Re* |
|---|---|---|---|---|---|---|---|---|
| JP | 565.2M | -21.5% | -5.5% | -26.5% | 11,167 (+1%) | 6.89% (-3%) | 448,294 (-4%) | 24.8% |
| VN | 128.3M | -7.6% | +0.2% | -12.5% | 13,848 (-16%) | 2.21% (+8%) | 377,509 (+10%) | 12.2% |
| TW | 68.5M | -13.9% | -6.5% | +14.8% | 3,505 (+7%) | 3.59% (-19%) | 510,250 (+8%) | 53.2% |
| ID | 12.8M | -51.0% | -48.1% | -37.2% | 3,464 (-26%) | 1.24% (-45%) | 268,087 (+28%) | 0.0% |

### Android — chi tiết từng thị trường (số T7/2026)
Rơi sâu hơn: ex-Admob −15% YoY (không chỉ do Admob). Cả organic lẫn paid đều co (paid −7%). ARPPU vẫn tăng.

| TT | Re T7/26 | YoY | ex-Admob YoY | PoP | User tổng (ΔYoY) | CR (ΔYoY) | ARPPU (ΔYoY) | Me/Re* |
|---|---|---|---|---|---|---|---|---|
| JP | 175.7M | -45.6% | +0.7% | -26.0% | 10,971 (-43%) | 2.33% (+61%) | 437,821 (+11%) | 75.0% |
| VN | 57.1M | -13.9% | -5.0% | -12.1% | 12,130 (-19%) | 1.01% (+1%) | 392,686 (+17%) | 56.0% |
| TW | 34.4M | -50.3% | -49.4% | -9.2% | 4,359 (-30%) | 1.38% (-25%) | 493,919 (-3%) | 73.0% |
| ID | 45.7M | -23.0% | -19.6% | -10.0% | 44,047 (-0%) | 0.27% (-30%) | 306,911 (+15%) | 70.3% |

\* YoY = T7/25→T7/26 (thật); PoP = T6/26→T7/26 (chuẩn hoá theo ngày); ex-Admob YoY = (Re−Admob) YoY. CR = purchase CR (Số đơn/Lượt cài, KHÁC onboarding CR). ARPPU = Transfer/Số đơn. Me/Re = ME/(Re−Admob), chưa phân bổ lương/booking/branding.

**Vấn đề chính & định hướng từng thị trường (chung cho cả iOS & Android):**
- **JP** — Doanh thu báo cáo giảm mạnh nhưng gần như toàn bộ là Admob (Product cắt); **ex-Admob gần đi ngang**. Vấn đề thật: organic bào mòn — cầu tìm kiếm category co lại (thứ hạng store giữ); CR/ARPPU giữ. → Tối ưu hiệu suất, giành thêm nhóm nhu cầu/ngách. Nếu đổi đo sang "tiền/người hoạt động" → kèm guardrail giữ mẫu số (tránh game bằng thu hẹp tệp).
- **VN** — Dẫn đầu (~50% share), ex-Admob giảm ít; paid bù organic; Me/Re thấp. Điểm yếu: tiền/người thấp dù tệp lớn nhất. → Phòng thủ + đẩy ARPPU + community.
- **TW** — Mất lượt tải mạnh nhất và "mất một mình" (chi tiết phần 3). → **Tối ưu CPI + giữ lượng user** (ưu tiên 2026 không đặt mở kênh thanh toán).
- **ID** — Volume lớn nhất nhưng **CR thấp nhất**, purchase CR **giảm thật YoY** (iOS −45%, Android −30%). Nguyên nhân chính: **2 đợt tăng giá năm nay** (~30% mọi gói — T10–11/2025 + T2/2026) làm hụt số đơn; ARPPU tăng theo giá. → **Fix CR + tăng ARPPU**: phục hồi bằng bậc giá / gói / win-back thay vì tăng tiếp (Growth nhạy giá, đối thủ feature-parity → rủi ro mất TAM).

**Cần kiểm chứng trước khi kết luận nhân quả:**
1. **Overclaim "siêu app" (T7/2025–T6/2026) — ứng viên hàng đầu:** đổi định vị đúng đầu cửa sổ suy giảm; truyền thông hứa "toàn diện" nhưng Product chưa theo kịp → nhiều khả năng kéo In-App/retention xuống (đã quay về từ điển T7/2026). Đối chiếu đà In-App trước/sau mốc đổi định vị.
2. **Organic bào mòn — đã kiểm keyword:** chủ yếu do **cầu tìm kiếm category co lại** (VN core −36%, "mazii" −15÷18%; JP/TW/ID cũng co ~6–20%); **thứ hạng store của Mazii KHÔNG xấu đi** (giữ/tốt lên mọi tầng, top-10 tăng) → không bị đối thủ đẩy khỏi từ khoá; ngách = white-space. Chi tiết phần 3.
3. **Đổi category store (18/03 Android · 27/03 iOS) — đã đo:** giúp VN (cả 2) + JP-iOS, hại TW (cả 2), JP-Android, ID-iOS (bảng phần 3) — factor cần tách khi đọc lượt tải.
4. **Retention gộp (Simpson)** — xem phần 5.

> **Caveat:** Admob (~28% Re) do Product chủ động giảm hiển thị → ngoài tầm MKT, route Product. Web chưa đưa vào bảng nền tảng (nguồn Re riêng). ME = chi phí ads (chưa gồm lương/booking/branding); CAC ở phần Retention đo mobile gộp, khác scope ME/Re. VND quy đổi.

---

## 3 · Thị trường & cạnh tranh

**Bối cảnh thị trường (Sensor Tower — app tiếng Nhật 4 nước JP·VN·TW·ID, đã bỏ Duolingo/LingoDeer):** thị trường **gần đi ngang về lượt tải (-2.2% YoY)** và **nhỉnh lên về doanh thu (+5.1% YoY)** — **không co lại**. Mazii giảm ở hầu hết ô ⇒ **mất thị phần trong một thị trường ổn định**, không phải cầu sập kéo theo. (Duolingo/LingoDeer là app ngôn ngữ tổng quát, chiếm ~88% lượt tải & ~98% doanh thu nhóm → phải loại để không át tín hiệu.)

Phần dưới (báo cáo AppTweak 15/08) đo bằng **lượt tải** (khác thang doanh thu ở phần 2); khớp hướng Sensor Tower cùng kỳ (Mazii TW −58%, JP −32%, VN −29%, ID −22%). Hạng/% tính trong **nhóm 14 app đã lọc**, không phải thị phần toàn thị trường.

**Vị thế Mazii theo ô (YoY lượt tải/ngày):**
| Ô | YoY tải | % nhóm | Hạng tải | Hạng tiền | Đối thủ đi ngược / dẫn đầu |
|---|---|---|---|---|---|
| JP · iOS | +15,1% | 18,8% | 2/14 | 3 | Migii +46,9%; MOJi giữ #1 tiền |
| JP · Android | −37,4% | 24,1% | 1/15 | 2 | Vỡ T12/2025 (463→187/ngày); Todaii +20,5% |
| VN · iOS | −18,2% | 40,6% | 1/14 | **1** | Cả nhóm giảm hơn: HeyJapan −39,9% |
| VN · Android | −26,5% | 24,6% | 2/15 | **1** | HeyJapan −51,5%; Mazii +20,3% nửa cuối |
| TW · iOS | −59,7% | 20,0% | 1/14 | 4 | Migii +60,2%; HeyJapan −4,2% |
| TW · Android | −51,8% | 16,0% | 2/15 | 3 | HeyJapan +13,1% (giữ #1 tiền) |
| ID · iOS | −20,5% | 19,8% | 3/14 | 4 | Bunpo +332,8% (giữ #1 tiền) |
| ID · Android | −33,3% | 20,7% | 3/15 | 2 | Bunpo +141,1% (giữ #1 tiền) |

- **Nhóm đo phần lớn là app cùng nhà eUp** (Mazii/Migii/Todaii/HeyJapan chiếm 49,6–83,9% lượt tải nhóm) → nhiều "cạnh tranh" là các app eUp giành nhau, quyết ở tầng công ty. **VN** là ô giữ tốt nhất (Mazii #1 doanh thu nhóm cả 2 nền tảng). **ID** có Bunpo tăng thật (+333% tải iOS, #1 doanh thu ID).

**Đổi danh mục store (Android 18/03, Education→Books&Reference; iOS 27/03, 6017→6006) — lượt tải sau đổi so nhóm đối chứng (ppt):**
| Ô | iOS | Android |
|---|---|---|
| JP | +85,8 | −36,4 |
| VN | +22,2 | +36,5 |
| TW | −33,0 | −13,5 |
| ID | −48,6 | +51,8 |

Giúp VN (cả 2) + JP-iOS; hại TW (cả 2), JP-Android, ID-iOS. Là số đo, không phải kết luận nhân quả đơn lẻ.

**Keyword — organic hụt chủ yếu do CẦU, không do mất hạng** (kiểm chuỗi thứ hạng AppTweak 2025 vs 2026 + lượng tìm Google Keyword Planner):
| TT | Cầu core YoY | Hạng Mazii (mọi tầng) | KW nhu cầu top-10 (2025→2026) | Cầu ngách |
|---|---|---|---|---|
| VN | −36% | giữ / tốt lên | 26 → 52 | +8% |
| JP | −6÷18% | tốt lên | 15 → 63 | ~phẳng |
| TW | −16÷18% | tốt lên | 4 → 10 | giữ |
| ID | ~−20% | giữ / tốt lên | 4 → 12 | ~−20% |

- **Thứ hạng store của Mazii KHÔNG xấu đi ở bất kỳ thị trường/tầng nào** (median giữ/tốt lên, số kw lọt top-10 tăng mọi tầng) → cơ chế "đối thủ đẩy Mazii khỏi từ khoá" **không được data ủng hộ**.
- **Organic hụt chủ yếu do cầu tìm kiếm co lại**: lượng tìm nhóm core giảm YoY ở cả 4 thị trường (VN −36%: dịch tiếng nhật −45%, học tiếng nhật −33%); ngay "mazii" ở VN cũng −15÷18%. Ít người tìm → ít install organic dù hạng giữ.
- **Từ khoá ngách = cơ hội (white-space)**, không phải chỗ mất: cầu ngách còn tăng/giữ (VN +8%, JP ~phẳng) nhưng Mazii under-index (hạng ngách ~4–17 vs brand/core ~1). Khớp hướng định vị "từ điển + sang Nhật làm việc".
- **Rủi ro cấu trúc — phụ thuộc brand**: install organic phần lớn từ người đã biết brand (48–83%), mà chính cầu tìm brand cũng đang mềm đi.

**Mất share vào ai — ngách × đối thủ × từ khoá** (Mazii ngoài top-10 ở các cửa nhu cầu một tầng; §4.5–4.6):
| Ngách | Đối thủ đang lên (đà YoY) | Từ khoá Mazii yếu/vắng top-10 | eUp? |
|---|---|---|---|
| Ngữ pháp | **Bunpo** +333% iOS ID · #1 doanh thu ID | ngách 文法 — Mazii chưa có sản phẩm ngữ pháp | **Ngoài** |
| Kana | **Hirakana** +64% iOS ID | hiragana · kana · hiragana katakana · bảng chữ cái (VN·ID: vắng) | **Ngoài** |
| Hán tự (kanji) | **Japanese Kanji Study** #1–3 | kanji · 漢字 (JP #1 · VN #2 · ID #3; Mazii dưới) | **Ngoài** |
| Luyện thi JLPT | **Migii JLPT** +60% iOS TW · +47% iOS JP | jlpt · jlpt test · n5 n1 (vắng) | eUp |
| Nhập môn / bản ngữ | **HeyJapan** +13% Adr TW | 日文學習·日文 (TW #1–2) · belajar bahasa jepang (ID #1) · học tiếng nhật (VN #1) | eUp |
| Đọc báo/tin | **Todaii** +20% Adr JP | 日本語·學日文 (Todaii #2–3) | eUp |

**Cơ chế:** install Mazii 48–83% từ người gõ thẳng "mazii"; đối thủ ngách (HeyJapan) hút 96–99% từ từ khoá **nhu cầu** → cửa nhu cầu do họ giữ, Mazii không có cửa để bù khi cầu brand mềm. **Đe doạ THẬT:** 3/6 ngách (Migii/HeyJapan/Todaii) là app **eUp** → phần lớn là dịch chuyển nội bộ; đe doạ NGOÀI eUp = **Bunpo (ngữ pháp) · Hirakana (kana) · Japanese Kanji Study (kanji)** — 3 ngách Mazii chưa có sản phẩm chuyên.

*Caveat keyword: cửa sổ 2025 (snapshot) ≠ 2026 (6 tháng) → % lượt-tải-quy-cho-từ-khoá tuyệt đối không so xuyên năm; kết luận dựa vào thứ hạng (độc lập cửa sổ) + lượng tìm GKP + share nội kỳ.*

Nguồn: [báo cáo đối thủ 15/08](../../../../Competitors/global/2026/08/global_competitors_all_20260815_analysis-apptweak-14doithu_2025-08_2026-07.md); kw Ranking + kw Volume (AppTweak / GKP).

---

## 4 · Định vị & truyền thông

**Hiện tại (từ T7/2026):** quay về trục **từ điển / core feature** sau giai đoạn thử "siêu app", target dịch sang **người sang Nhật làm việc** ("Mazii giúp cuộc sống tại Nhật dễ dàng hơn"). Định vị quốc tế "Super Japanese Dictionary" / VN "Bạn đồng hành tiếng Nhật".

**Chiến dịch đang chạy — "Sống tốt ở Nhật" (Hòa tan Nhật Bản):** 21/07–21/08/2026 · VN/JP/EN. Big idea: Mazii không hứa giúp thành công/đổi đời, mà giúp **sống dễ dàng hơn** qua các tình huống thực tế đời sống & công việc. Key message: **"Sống tốt ở Nhật từ những ngày đầu" / "Easy start in Japan with Mazii"**. Chốt target cụ thể = **người lao động đang sống & làm việc tại Nhật** (không còn "người học nói chung"):
- **Segment A — người Việt tại Nhật:** lao động SSW/TITP (kỹ năng đặc định / thực tập sinh), 18–35. Pain: không đọc được biển báo/quy trình/tài liệu an toàn; khó giao tiếp với quản lý.
- **Segment B — LĐ nước ngoài tại Nhật:** Philippines/Nepal/Indonesia/Myanmar, 18–35, SSW/TITP. Pain: rào cản ngôn ngữ với tài liệu an toàn/hợp đồng; hòa nhập môi trường Nhật.
- Tính năng neo vào nhu cầu: **OCR camera, từ vựng chuyên ngành, Luyện nói AI, tra offline, In-App Community** (cộng đồng đồng hương tại Nhật).

**Lịch sử định vị (3 giai đoạn):**
- **Trước T7/2025:** "Từ điển tiếng Nhật tốt nhất" — Mazii đã dominate mảng từ điển.
- **T7/2025 – T6/2026:** đổi sang **"Siêu ứng dụng học tiếng Nhật"** để scale (từ điển đã tới hạn). Nhưng In-App có dấu hiệu xấu: Marketing truyền thông "toàn diện" trong khi Product chưa đáp ứng kịp → **overclaim** (ứng viên nguyên nhân hàng đầu cho In-App/retention xấu đi — trùng đầu cửa sổ suy giảm 14 tháng).
- **Từ T7/2026:** **quay về trục từ điển** (core feature) + đổi target từ "người học tiếng Nhật nói chung" → **người sang Nhật làm việc**.

**Thông điệp lõi theo thị trường:**
- **VN** — "Bạn đồng hành tiếng Nhật" (đã dominate + có định vị cảm xúc, không reposition). Hướng: amplify brand love, shift In-App Community bổ sung "Learn Japanese", partnership inbound-only.
- **JP** — "Để cuộc sống tại Nhật không còn khó" / 辞書だけじゃない、日本語のすべてがここに.
- **TW** — 查字典、背單字、練考試，學日文一個APP就夠 (một app đủ dùng).
- **ID** — Serius mau ke Jepang? Latihan JLPT dan kamus lengkap, satu aplikasi.

**Kênh & mùa vụ:**
- Social Page VN: mục tiêu 60% Awareness / 25% Engagement / 10% Campaign / 5% Sale; hiện Engagement thiếu hụt.
- Cầu tải dồn vào **mùa ôn thi**, không phải tháng thi JLPT (T7/T12 là vùng đáy).
- Đang chạy: campaign JLPT T7/2026 + booking KOL/KOC.

> **Khoảng trống từ khoá nhu cầu (từ báo cáo đối thủ):** Mazii không tụt hạng nhưng under-index ở nhóm nhu cầu một tầng (kanji · hiragana · jlpt · 日文 · bahasa jepang) nơi cầu còn lớn; organic hụt chủ yếu do cầu category co lại + phụ thuộc brand. Định vị "từ điển + sang Nhật làm việc" cần đi kèm chiếm nhóm nhu cầu/ngách trên store (ASO/CPP). Chi tiết phần 3.

---

## 5 · Sản phẩm

**Chiến lược:** hệ sinh thái tiếng Nhật, ưu tiên doanh thu; giữ **từ điển** làm lõi, mở rộng học từ vựng/SRS + tầng AI.

**Cập nhật gần đây:**
- **T4/2026** — Nâng cấp học từ vựng (Notebook + SRS + Flashcard).
- **26/03/2026** — Đổi category iOS: Education+Productivity → Reference+Education.
- **T8–9/2025** — Giảm tần suất quảng cáo toàn cầu: **chiến lược ứng phó retention giảm** (ads hại trải nghiệm), đánh đổi Admob ngắn hạn để giữ user; dự án Retention cùng logic.
- **T7/2026** — Định vị quay về trục từ điển (rời "siêu app" T7/2025–T6/2026 do overclaim) — xem phần 4.
- **Tăng giá ID ~30% (đã triển khai)** — 2 đợt T10–11/2025 + T2/2026, mọi gói; ARPPU tăng nhưng số đơn hụt → purchase CR giảm.

**Đang triển khai / mới nhất (tài liệu Product nội bộ — report-dailies, cập nhật 12–14/08/2026):**
- **Chuyển toàn bộ AI sang "ví token/ngày" (pure metering) — quyết định 17/07, đang rollout:** mở hết tính năng AI cho **mọi user kể cả Free**, chỉ giới hạn bằng **hạn mức token/ngày**; mua gói = tăng token/ngày (bỏ khóa AI theo gói). Giữ 2 ngoại lệ khóa gói: Giọng/TTS + nội dung hội thoại chủ đề. → **Thay đổi lớn về mô hình monetization AI + paywall**; chưa rollout 100% (chờ owner duyệt).
- **Đưa "kinh tế AI" vào KPI:** activation AI 7 ngày, **biên gộp AI** (ngưỡng mở rộng ≥90%), token exhaustion, chi phí/user/ngày. Chi phí cần khóa: NMT Max đơn giá cao, Vision chưa đủ hiệu quả.
- **Activation "first-session loop" (gắn dự án Retention):** funnel tra ≥1 từ → lưu Notebook → xem sổ tay trong 7 ngày.
- **Tra cứu nhanh (Quick lookup):** tra theo ngữ cảnh (Chat AI / đọc / thi thử / dịch / web); đang A/B giới hạn Free + đo D30.
- **Khác:** Camera OCR dịch/tra, đặt mục tiêu học + tổng kết tuần, Home mới + linh vật + điểm danh (Camp 2026).
- *Rủi ro Product tự nêu (đối soát kế hoạch SP 2026, 12/08): xung đột paywall AI vs ví token/ngày; chi phí NMT Max/Vision chưa chốt.*

### ⭐ Dự án Retention (vấn đề hiện trạng lớn nhất)

**04/08 – 19/12/2026 (~20 tuần)** · PO Nguyễn Duy Đức chủ trì · PM Dương Khắc San · Leader MKT Thân Đức Lương · họp tuần · đo mobile gộp toàn app.

| Chỉ số | Giá trị |
|---|---|
| Retention D7 | 11,46% (TB'25) → **8,05% (T7/26), −29,8%** — thấp nhất 19 tháng |
| Sống sót D1→D7 | 51,1% → **40,6%** (chặng đang rò; sau D7 không xấu) |
| CAC | **+78%** |
| LTV/CAC | 5,13 → **2,53** (dưới ngưỡng an toàn 3) |

**Luận điểm của dự án:** retention là mắt xích trung tâm — bằng chứng chiến lược ủng hộ: Product **chủ động cắt Admob để bảo vệ retention**, đồng thời Admob giảm một phần **vì** retention giảm (ít hiển thị) → cắt Admob + lập dự án Retention là ứng phó **nhất quán**. Lưu ý đọc số: đừng đọc "doanh thu giảm vì retention" một chiều (~81% mức giảm nằm ở Admob); lợi ích trực tiếp của giữ retention là **giữ tệp user/MAU + LTV**. "Không do chuyển đổi" dựa trên **onboarding CR** (79→87%), KHÁC **purchase CR**: purchase CR tổng đi ngang nhưng **ID giảm thật**. Baseline −29,8% so T7 (đáy mùa vụ) với TB năm nên bị phóng đại.

**Lộ trình:** P0 nền đo (04–15/08) → P1 chẩn đoán (18/08–05/09) → **M1 31/10 chặn đà rơi** → P3–P5 → **M2 31/12 D7 ≥10%** (dài hạn ≥11,8%).

**Truy WHY retention rơi (Phase 1) — ứng viên hàng đầu: overclaim "siêu app" (T7/2025–T6/2026)** (truyền thông toàn diện, Product chưa theo kịp → user thất vọng/churn, trùng cửa sổ suy giảm). Loại thêm: (1) Mix-shift/Simpson (tách retention theo nguồn cài); (2) nâng cấp SRS T4/2026; (3) đổi category iOS 26/03; (4) app-health crash/ANR/TTFI (chưa có số — phải là ứng viên root-cause); (5) cohort mùa vụ (đáy JLPT).

**Mâu thuẫn mục tiêu (PM cần chọn):** đẩy paid (iOS +65%) và nâng D7 là hai đích đối kháng — user paid retain kém làm loãng D7; LTV/CAC=2,53 (dưới 3) nghĩa mỗi đồng paid mua tăng trưởng dưới giá vốn. Guardrail: chỉ scale paid khi D7 cohort paid đạt ngưỡng VÀ LTV/CAC ≥ 3.

**Neo cạnh tranh (đọc thận trọng):** Hanzii/Duolingo khác thể loại (habit / học tiếng Trung); Mazii là **từ điển** — D7 thấp là đặc tính dùng-theo-nhu-cầu, cần xác thực D7 có phải North Star đúng. DAU/MAU & rating cao đo trên tệp đã ở lại (lọc sống sót), không chứng minh sản phẩm khỏe; điểm yếu không chỉ D1/D7 mà còn monetization (ID).

**Việc cần PM nắm/quyết:**
- Chọn 20 tuần (đích D7 ≥10%) hay 26 tuần (đích ≥11%).
- Chốt M1/M2 (số mobile); **chỉ định Data/Analyst** (vai trò quan trọng nhất Phase 0).
- Bổ sung đo lường **lag/ANR/TTFI** (chưa có số) — và nâng thành ứng viên root-cause.
- Chọn ưu tiên paid vs retention (mâu thuẫn mục tiêu ở trên).

> ⚠️ **Hai thang đo:** retention ở đây đo mobile gộp, lệch 3,5–10,6× so với doanh thu all-platform ở phần 2 — không so trực tiếp.

---

## Phụ lục · Phản biện The Evil (đã tiếp thu)

Bản đầu bị The Evil chấm **Flawed (3/10)** với 6 lỗi Critical. Bản này đã hiệu chỉnh:

| Phản biện | Đã xử lý |
|---|---|
| Chốt "organic là nguyên nhân chính" khi chưa tách Admob | Tính lại: **~81% mức giảm là Admob (Product cắt)**; đổi trục truyện sang **ex-Admob** (−9%); hạ nhân quả xuống giả thuyết |
| Cột "YoY" per-market thực ra là biến thiên 14 tháng | Tính lại **YoY thật** (T7/25→T7/26) + thêm **PoP**, đổi nhãn đúng |
| Dùng onboarding CR để phủ nhận "chuyển đổi" | Tách rõ **onboarding vs purchase CR**; tính **purchase CR YoY** (ID giảm thật) |
| Paid +65% vs mục tiêu D7 đối kháng | Thêm cảnh báo **mâu thuẫn mục tiêu** + guardrail LTV/CAC |
| Retention nhắm chỉ số nghi artifact (Simpson) | Thêm 5 confounders cần loại Phase 1 (mix-shift, SRS, category, app-health, mùa vụ) |
| D7 cho app từ điển + benchmark khác thể loại | Thêm cảnh báo xác thực metric + benchmark cùng thể loại |
| ID pricing / JP metric game / Web bỏ sót | Thêm flag rủi ro tương ứng |

Báo cáo đối thủ (AppTweak 15/08) + kiểm keyword đã ráp vào — trả lời confounder "cạnh tranh": **thứ hạng Mazii KHÔNG xấu đi** (không bị đẩy khỏi từ khoá); organic hụt chủ yếu do **cầu category co lại** + phụ thuộc brand; ngách = white-space. TW "mất một mình" ở lượt tải (trộn yếu tố đổi category). Còn vùng mù: phần install từ Apple Search Ads trong nhóm brand, và giá/gói đối thủ.

*Bản xem nội bộ. Kỳ số liệu T6/2025–T7/2026.*
