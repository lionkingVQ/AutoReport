# Kế hoạch test thị trường Myanmar — 6 tuần, 3 làn song song

> **Report Date:** 07/08/2026
> **Period:** Đề xuất chạy 6 tuần, dự kiến tuần 34–39/2026
> **Market × Platform:** Myanmar (trong nước) + người Myanmar tại Nhật × Android chủ đạo, iOS thứ yếu
> **Scope:** Thiết kế phép thử thị trường — mục tiêu, kênh, ngân sách, chỉ số, cổng dừng. KHÔNG phải kế hoạch scale, KHÔNG phải audit ASO.
> **Nguồn:** [Research Myanmar v3](../../../Research/mm/2026/08/mm_research_all_20260806_market-learner-deep-dive_2026-08.md) · kiểm khả năng target trực tiếp trên Google Ads API, Meta Graph API, TikTok Ads API (07/08/2026)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** Leader MKT (hub) — UA + Growth + Research | **Yêu cầu bởi:** Leader MKT - LuongTD

---

## TL;DR

Anh nghĩ ưu tiên UA. Em kiểm khả năng target trước khi thiết kế, và **ba dữ kiện cứng làm đổi hình dạng plan**:

1. **TikTok Ads không dùng được cho cả hai nhóm** — Myanmar không có trong danh sách vùng target, và tiếng Miến không có trong 42 ngôn ngữ target. Loại hoàn toàn.
2. **Không nền tảng nào target được "người Myanmar đang ở Nhật" theo quốc tịch.** Google Ads có tiếng Miến trong danh sách nhưng **không target được** (`targetable = false`); Meta không còn nhóm hành vi kiểu "expat Myanmar". Cách duy nhất còn lại là **để chữ Miến tự lọc người xem**.
3. **Có đúng một kênh nhắm trúng nhóm tại Nhật mà không lãng phí:** Apple Search Ads trong storefront Nhật, bid từ khoá **chữ Miến** — ai gõ chữ Miến trong App Store Nhật thì gần như chắc chắn là người Myanmar ở Nhật.

**Đề xuất:** chạy **3 làn song song trong 6 tuần**, ngân sách **~2.200 USD tiền quảng cáo**, có **cổng cứng ở tuần 2** — cộng thêm **14 nước đi phát Premium miễn phí** (§4b) mà chi phí cơ hội gần bằng 0. UA là công cụ chính — nhưng mục tiêu của phép thử **không phải lấy install**, vì Myanmar đã tự chạy ~1.555 install/tháng với 0 đồng marketing. Mục tiêu là trả lời ba câu chưa ai trả lời được, mà nếu không trả lời thì mọi khoản đầu tư sau đều là đoán.

---

## 1. Vì sao không thiết kế phép thử này quanh "lấy install"

| Sự thật đã có | Hệ quả cho thiết kế |
|---|---|
| Myanmar đã cho **~1.192 install/23 ngày** (~1.555/tháng), hạng 5 toàn cầu của Mazii, **0 đồng marketing** | Câu "có kéo được người dùng không" **đã được trả lời rồi**. Trả lời lại bằng tiền là lãng phí |
| Trần doanh thu trong nước ước **$400–700/năm**, cả bốn nguồn cộng lại dải $1.700–44.000 và **chưa nguồn nào đo được** | Không thể lấy doanh thu làm tiêu chí thành công của phép thử |
| Báo cáo research **chưa chọn được** giữa hai neo chiến lược: trục thi cử vs trục sau-khi-sang-Nhật | Đây mới là thứ đáng bỏ tiền ra để biết. Chọn sai = nhiều tháng công sản xuất nội dung đặt sai chỗ |
| **~96% người dùng Myanmar không để máy ở tiếng Miến** → nhiều khả năng chưa từng thấy giao diện tiếng Miến | Có thể là đòn bẩy lớn hơn toàn bộ ngân sách quảng cáo, và **chi phí gần bằng 0** |

**Ba câu phép thử này phải trả lời:**

| # | Câu hỏi | Vì sao đáng tiền |
|---|---|---|
| **Q-A** | Neo nào đúng — **thi cử** hay **giao tiếp sau khi sang Nhật**? | Quyết định toàn bộ hướng sản xuất nội dung. Hiện đang bế tắc vì hai phần của báo cáo trả lời ngược nhau |
| **Q-B** | Nhóm người Myanmar **tại Nhật** có thật sự tồn tại trong tệp, giữ chân và trả tiền không? | Đây là chỗ báo cáo đặt phần lớn giá trị kinh tế, và hiện **hoàn toàn chưa đo** |
| **Q-C** | CPI thật ở hai thị trường là bao nhiêu? | Không có con số này thì mọi tính toán quy mô sau đều vô nghĩa |

---

## 2. Khả năng target — kiểm trực tiếp trên API, 07/08/2026

Đây là phần quyết định plan, và nó khác với giả định thông thường.

| Kênh | Người **ở Myanmar** | Người Myanmar **ở Nhật** | Bằng chứng |
|---|---|---|---|
| **Google Ads (UAC)** | ✅ **Dùng được** — geo Myanmar id `2104`, trạng thái ENABLED | ⚠️ Geo Nhật dùng được, nhưng **không lọc được theo tiếng Miến** | Trong 151 ngôn ngữ Google Ads có `my — Burmese`, nhưng **`targetable = false`**. Chỉ 51/151 ngôn ngữ target được, tiếng Miến không nằm trong đó |
| **Meta** | ✅ **Dùng được, và target được tới cấp THÀNH PHỐ** | ⚠️ Geo Nhật dùng được; **không có nhóm hành vi "expat Myanmar"** | `adgeolocation` trả về `MM Myanmar, supports_city = true` → khoanh được Yangon + Mandalay. Tra `adTargetingCategory` với "Myanmar" và "Expat" không ra nhóm nào liên quan quốc tịch |
| **TikTok Ads** | ❌ **KHÔNG dùng được** | ❌ **KHÔNG dùng được** | Myanmar không có trong danh sách vùng target (danh sách có Thái Lan, Bangladesh, Campuchia). Tiếng Miến không có trong 42 ngôn ngữ target |
| **Apple Search Ads** | ❌ Myanmar gần như chắc không phải storefront ASA | ✅ **Nhật là storefront ASA — và đây là kênh nhắm trúng nhất** | Bid từ khoá **chữ Miến** trong storefront Nhật: người gõ chữ Miến ở App Store Nhật gần như chắc chắn là người Myanmar tại Nhật |
| **ASO organic (miễn phí)** | ✅ Listing `my-MM` đã live | ✅ **Đã chạy sẵn mà chưa ai để ý** | Listing store hiển thị theo **ngôn ngữ máy**, không theo quốc gia → máy đặt tiếng Miến ở Nhật vẫn thấy listing tiếng Miến |

### Ba hệ quả bắt buộc phải chấp nhận

**(1) Bỏ TikTok Ads khỏi kế hoạch.** Không phải vì kém hiệu quả — vì **không chạy được**. TikTok vẫn là kênh organic/KOL số 1 tại Myanmar (21,0 triệu người 18+, gấp rưỡi Facebook), nên nó chuyển sang Làn C.

**(2) Với nhóm tại Nhật, cơ chế lọc duy nhất là CHỮ VIẾT.** Không có nền tảng nào cho target theo quốc tịch. Đặt creative bằng **chữ Miến** trong chiến dịch nhắm Nhật thì người Nhật sẽ không bấm — chữ họ không đọc được. Lọc bằng hành vi, không lọc bằng thiết lập.
→ Đánh đổi: **lãng phí impression, không lãng phí install.** Thuật toán sẽ học dần về nhóm bấm. Nhưng CPM Nhật đắt nên phải chấp nhận CPI cao hơn Myanmar nhiều lần.

**(3) ASA Nhật là kênh chính xác nhất của cả plan.** Vì từ khoá tiếng Miến trong App Store Nhật gần như không có nhiễu. Đây là chỗ đáng đặt tiền nhất trên mỗi đồng.

⚠️ **Hai thứ chưa verify được, cần kiểm trong giao diện quản lý trước khi bật:**
- Meta có cho target **locale tiếng Miến** không (API tra locale trả rỗng cho **mọi** ngôn ngữ nên phép kiểm không hợp lệ, không kết luận được).
- Apple Search Ads có bật được cho tài khoản ở storefront Nhật với từ khoá chữ Miến không.

---

## 3. Tuần 0 — sáu việc làm trước khi tiêu đồng nào

Chi phí gần bằng 0, đảo ngược được, và **mỗi việc trả về một con số mở khoá phần còn lại**. Bốn việc đầu đã có trong research; hai việc sau là mới, sinh ra từ chính phép thử này.

| # | Việc | Ai làm | Chi phí | Trả lời | Chặn cái gì nếu không có |
|---|---|---|---|---|---|
| **Đ1** | Mở báo cáo tài chính Google Play lọc buyer country = MM, và App Store Connect territory MMR | Leader MKT | vài phút | Đã có giao dịch nào từ Myanmar chưa, bằng phương thức gì | Toàn bộ phần doanh thu của research vẫn là suy đoán |
| **Đ2** | Rà toàn bộ chuỗi tiếng Miến trong app | Product | vài giờ | Bản địa hoá là dịch máy hay đã qua người bản ngữ | Không biết lợi thế cạnh tranh duy nhất có thật không |
| **Đ3** | Kéo dữ liệu từ khoá Google Play cho Myanmar | Extractor | vài giờ | Người dùng vào bằng từ khoá gì | Không tách được truy vấn tên app và truy vấn chung |
| **Đ4** | Lấy số lượt thi JFT-Basic và NAT-TEST tại Myanmar | Research | vài giờ | Cầu có đang dịch khỏi JLPT không | Không quyết được neo A hay neo B |
| **Đ5** 🆕 | **Kiểm cơ chế chọn ngôn ngữ giao diện của app** — theo ngôn ngữ máy hay theo quốc gia? | Product | vài giờ | ~96% người dùng Myanmar có đang bị chặn khỏi giao diện tiếng Miến không | **Nếu đúng thì đây là đòn bẩy lớn hơn toàn bộ ngân sách quảng cáo, và sửa gần như miễn phí** |
| **Đ6** 🆕 | **Dựng tag nhận diện cohort Myanmar → Nhật** (ngôn ngữ thiết bị + quốc gia cài đặt ban đầu, giữ qua khi đổi vùng store) | Product / Analytics | 1–2 ngày | Nhóm tại Nhật có tồn tại trong tệp không, giữ chân và trả tiền thế nào | **Không có tag này thì Làn B không đo được gì — chạy cũng bằng thừa** |

> **Cổng cứng:** Đ6 **phải xong trước khi bật Làn B.** Chạy quảng cáo nhắm người Myanmar tại Nhật mà không phân biệt được họ với người dùng Nhật sẵn có = đốt tiền không có kết quả đọc được.

---

## 4. Ba làn chạy song song

### Làn A — UA trong Myanmar · trả lời Q-A và Q-C

| | |
|---|---|
| **Mục tiêu** | Quyết neo chiến lược bằng creative, và lấy CPI thật |
| **Kênh** | Google Ads UAC (geo `2104`) · Meta (geo MM, khoanh **Yangon + Mandalay** — chiếm ~83% người dùng) |
| **Ngân sách** | **600 USD** / 6 tuần (~100 USD/tuần, chia đôi hai kênh) |
| **Ngôn ngữ creative** | **Tiếng Miến**, chữ Unicode. Kiểm render trên máy Zawgyi trước khi chạy |
| **Kỳ vọng CPI** | 0,10–0,40 USD — CPM Myanmar rất thấp, cạnh tranh gần như không có. ⚠️ Đây là **ước lượng chưa có căn cứ nội bộ**; nếu lệch quá 3 lần thì dừng đọc lại |
| **Install dự kiến** | 1.500–6.000 → đủ mẫu cho cohort retention |

**Ba nhánh creative — đây là phần trả lời Q-A:**

| Nhánh | Thông điệp | Neo |
|---|---|---|
| **A1** | Luyện thi JLPT N5→N3 có hệ thống, đề mô phỏng thi thật | Neo A — trục thi cử |
| **A2** | Nói chuyện được ở chỗ làm tại Nhật — kính ngữ, nghe, hội thoại chăm sóc người già | Neo B — trục sau khi sang |
| **A3** | Tra cứu + học trong một app, có tiếng Miến, dùng được khi mất mạng | Đối chứng — không neo |

Chia đều ngân sách ba nhánh. **Không tối ưu tự động giữa các nhánh trong 2 tuần đầu** — nếu để thuật toán dồn tiền vào nhánh CTR cao thì mất luôn dữ liệu so sánh.

⚠️ **Cảnh báo lồng vào creative A3:** chỉ hứa "dùng được khi mất mạng" và "có tiếng Miến" nếu Đ2 và Đ5 xác nhận hai thứ đó thật sự hoạt động. Hứa sai ở đúng thứ đang là lợi thế thì hại hơn không chạy.

---

### Làn B — Nhắm người Myanmar tại Nhật · trả lời Q-B

| | |
|---|---|
| **Mục tiêu** | Chứng minh nhóm này tồn tại, giữ chân được, và **trả tiền được** — đây là chỗ research đặt phần lớn giá trị mà chưa đo |
| **Điều kiện tiên quyết** | **Đ6 phải xong.** Không có tag cohort thì không bật |
| **Ngân sách** | **1.200 USD** / 6 tuần — đặt nặng hơn Làn A vì đây là nhóm trả được tiền |

**Ba kênh, xếp theo độ chính xác:**

| Ưu tiên | Kênh | Cách nhắm | Ngân sách | Vì sao |
|---|---|---|---|---|
| **1** | **Apple Search Ads — storefront Nhật** | Bid từ khoá **chữ Miến** (`ဂျပန်စာ`, `ဂျပန် မြန်မာ အဘိဓာန်`) + từ khoá tiếng Nhật `ミャンマー語`, `ビルマ語` | 500 USD | **Nhắm trúng nhất toàn plan.** Gõ chữ Miến ở App Store Nhật thì gần như chắc là người Myanmar tại Nhật |
| **2** | **Meta — geo Nhật, creative chữ Miến** | Không lọc được quốc tịch → **để chữ viết tự lọc**. Nếu Meta cho target locale tiếng Miến thì bật thêm (cần verify) | 450 USD | Quy mô lớn nhất, nhưng lãng phí impression |
| **3** | **Google Ads UAC — geo Nhật, asset chữ Miến** | Tương tự Meta. **Không** dùng language targeting — tiếng Miến không targetable | 250 USD | Kênh thứ ba để đối chiếu, ngân sách nhỏ nhất |

**Miễn phí, bật ngay, không cần ngân sách:** listing `my-MM` đã live và **hiển thị theo ngôn ngữ máy chứ không theo quốc gia** → máy đặt tiếng Miến tại Nhật đã thấy listing tiếng Miến rồi. Việc cần làm là **đo riêng luồng này** chứ không phải tạo mới.

⚠️ **Giới hạn thống kê phải nói trước:** với CPM Nhật, 1.200 USD nhiều khả năng chỉ ra **200–600 install**. Đó **không đủ để so sánh hai nhánh creative có ý nghĩa thống kê**. Làn B là **phép thử sự tồn tại + lấy CPI benchmark**, không phải phép thử A/B. Đừng đọc nó như A/B.

---

### Làn C — Kênh không phải UA · chạy song song vì rẻ và trả lời câu khác

Anh nói đừng giới hạn chiến lược vì ưu tiên UA. Ba việc dưới đây **không tốn ngân sách quảng cáo** và trả lời những câu mà tiền quảng cáo không mua được.

| # | Việc | Chi phí | Trả lời câu gì |
|---|---|---|---|
| **C1** | **Tiếp cận 5–10 cơ quan phái cử** ở Yangon (danh sách 517 cơ quan thực tập sinh + 382 cơ quan SSW, **có chồng lấn**) — chào mô hình bổ trợ cho khoá học của họ, không thay thế | Thời gian người, 0 đồng ads | Kênh duy nhất tại Myanmar có **đơn giá cao**. Cũng kiểm luôn giả thuyết "họ là đối thủ chứ không phải đối tác" |
| **C2** | **Liên hệ 3–5 kênh YouTube tiếng Miến** (Su Ei 277K · ANTT JAPAN 193K · Sagar Pyaw 84,9K · HINATA 79,7K · Akiyama II 73,9K) — chào hợp tác nội dung | 200–400 USD hoặc đổi nội dung | Kiểm chi phí mỗi install qua kênh organic so với quảng cáo. Nhiều khả năng **rẻ hơn UA nhiều lần** |
| **C3** | **Đo lại luồng organic Play** sau khi Đ3 có dữ liệu từ khoá | 0 | Tách được truy vấn tên app và truy vấn chung → biết truyền miệng có thật đang chạy không |

**Vì sao Làn C chạy song song chứ không chờ:** nó không cạnh tranh ngân sách với UA, và C1 có **chu kỳ chốt dài** (đàm phán tổ chức mất hàng tuần). Bắt đầu muộn thì kết quả rơi ra ngoài cửa sổ 6 tuần.

---

## 4b. Đổi khung — Premium là đạn miễn phí, và đang không được bắn

Phần này viết lại sau phản hồi của Leader MKT ngày 07/08/2026: *"mục tiêu giai đoạn này là New User, vậy nên làm mọi cách để đẩy mạnh new user"*, kèm ví dụ tài trợ Premium cho khán giả các kênh YouTube. Phản hồi đúng, và logic đằng sau nó mạnh hơn cả cách nêu.

### 4b.1 Bất đối xứng chưa ai dùng

| Vế | Con số | Nguồn |
|---|---|---|
| Trần doanh thu subscription của **toàn thị trường** Myanmar | **$400–700/năm** | Research §7.5 |
| → **Chi phí cơ hội của một suất Premium tặng ở Myanmar** | **≈ 0** | Suy trực tiếp từ trần trên |
| Giá trị cảm nhận của một suất Premium năm | **~21.000 MMK = 14% thu nhập trung vị tháng** | Research §7.4 |

> **Premium là thứ rẻ nhất Mazii có ở thị trường này, và đắt nhất trong mắt người nhận.** Đó là bất đối xứng lớn nhất chưa được dùng — và nó đảo ngược cách nghĩ thông thường: ở đây **không cần trả tiền cho kênh, chỉ cần trả bằng Premium**.

**Ba dữ kiện kỹ thuật xác nhận đường này đi được (kiểm catalog Google Play, 07/08/2026):**

| Dữ kiện | Ý nghĩa |
|---|---|
| Mazii **đã có sản phẩm `com.mazii.dict.3months.freetrial`** — "3 months premium version, Remove ads, access to unlimited features for 3 months" | **Rail đã tồn tại**, không phải dựng mới |
| Catalog có **74 dòng giá region `MM` / currency `MMK`** | Myanmar đã được khai đầy đủ trong hệ thống bán hàng |
| Tổng 71 productId trong catalog | Không thiếu chỗ để tạo gói tài trợ riêng |

### 4b.2 Mười bốn nước đi, xếp theo (New User × tốc độ) ÷ chi phí

#### Nhóm 1 — Phát Premium qua người đã có khán giả

| # | Nước đi | Quy mô tiếp cận | Chi phí | Tốc độ |
|---|---|---|---|---|
| **D1** | **Tài trợ Premium cho khán giả 5 kênh YouTube tiếng Miến** — mỗi kênh một mã riêng để đo. KOL **không nhận tiền mặt**, họ nhận thứ để tặng khán giả → họ trông hào phóng, Mazii tốn ~0 | **709.000 người đăng ký** cộng lại | ~0 tiền mặt | 🚀 Nhanh |
| **D2** | **Phát mã trong 8 Facebook group** đã xác minh URL — không chạy quảng cáo, phát quà | Chưa đo được quy mô | 0 | 🚀 Nhanh |
| **D3** | **Creator TikTok tiếng Miến** — TikTok phủ **21,0 triệu người 18+** nhưng **không chạy quảng cáo được**, nên organic là đường duy nhất. Premium miễn phí là mồi mạnh nhất để creator chịu nhắc tên | Lớn nhất trong mọi kênh | ~0 tiền mặt | 🚀 Nhanh |
| **D4** | **Viber community** — các trường tiếng Nhật Myanmar dùng **Viber làm kênh chốt học viên** (thấy trực tiếp trong dữ liệu TikTok của họ) | Chưa đo | 0 | 🟡 Trung bình |

#### Nhóm 2 — Phát Premium qua tổ chức

| # | Nước đi | Quy mô tiếp cận | Chi phí | Tốc độ |
|---|---|---|---|---|
| **D5** | **Tặng Premium cho TOÀN BỘ học viên mỗi khoá của cơ quan phái cử.** Cơ quan được một món quà để tặng học viên; Mazii vào đúng nhóm đang học **700 giờ, nội trú, có ngày bay cố định** | 517 cơ quan thực tập sinh + 382 cơ quan SSW (**chồng lấn**) | 0 | 🟡 Trung bình — chu kỳ đàm phán dài |
| **D6** | **Mở rộng sang 685 cơ sở đào tạo tiếng Nhật** — cùng cơ chế, rộng hơn | **99.699 người học** ngoài hệ thống trường học | 0 | 🟡 Trung bình |
| **D7** | **MAJA** (đơn vị tổ chức JLPT tại Myanmar) và **Japan Foundation Yangon** (4 chuyên gia thường trú) — tổ chức hệ thống, một lần chạm ra hàng chục nghìn người | Toàn bộ thí sinh JLPT | 0 | 🟠 Chậm — nhưng đòn bẩy lớn nhất |

#### Nhóm 3 — Khoảnh khắc có chủ đích cao nhất

| # | Nước đi | Quy mô | Chi phí | Tốc độ |
|---|---|---|---|---|
| **D8** | **Ngày thi JLPT** — **85.188 người ngồi thi mỗi kỳ** tại Yangon và Mandalay. Phát mã tại điểm thi, hoặc chạy quảng cáo khoanh vùng quanh điểm thi **đúng ngày thi**. Kỳ tháng 12 sắp tới | 85.188/kỳ | Thấp | 🚀 Nhanh, nhưng **theo lịch cố định** |
| **D9** | **Sáu tới tám tuần trước kỳ thi** — mùa ôn cao điểm, cường độ học vọt lên (bằng chứng: *"sắp thi rồi nên ngày nào cũng xem"*) | Như trên | Thấp | 🚀 Nhanh |
| **D10** | **Điểm chạm lúc mới sang Nhật** — nghiệp đoàn, ký túc, hội người Myanmar tại Nhật. Premium như **quà chào mừng**. Đây là nhóm **trả được tiền sau này** | 163.311 người, tăng 42,5%/năm | Thấp | 🟡 Trung bình |

#### Nhóm 4 — Đòn bẩy cấu trúc, chi phí bằng 0

| # | Nước đi | Vì sao đáng làm trước cả quảng cáo | Chi phí |
|---|---|---|---|
| **D11** | **Sửa cơ chế chọn ngôn ngữ giao diện theo quốc gia** (việc Đ5) | **~96% người dùng Myanmar chưa từng thấy giao diện tiếng Miến.** Sửa xong thì mọi người dùng — cũ lẫn mới — mới thật sự nhận được thứ mình đang quảng cáo | ~0 |
| **D12** | **Viết lại mô tả store nói rõ CÓ TIẾNG MIẾN** ngay dòng đầu | Người tìm app không biết app nói tiếng của họ thì không tải | 0 |
| **D13** | **Referral trong app cho người dùng Myanmar** — mời bạn, cả hai được Premium | Chi phí biên **bằng 0** vì Premium ở Myanmar vốn không sinh doanh thu. Đây là cỗ máy New User tự chạy | ~0 |
| **D14** | **Đàm phán zero-rating hoặc gói cước với nhà mạng** — "dùng Mazii không tốn data" | **Cước data ăn 25% thu nhập trung vị.** Đây là rào cản lớn thứ hai sau điện. ATOM đã có quan hệ kỹ thuật với Mazii qua carrier billing. **Không đối thủ nào làm** | 0 tiền, nhưng tốn thời gian đàm phán |

### 4b.3 Cơ chế phát — đây mới là chỗ quyết định làm được hay không

Ý tưởng không khó; **cơ chế mới khó**. Bốn đường, và ba trong bốn có trần cứng.

| Cách | Quy mô tối đa | Đo được không | Đánh giá |
|---|---|---|---|
| **Mã khuyến mãi của store** (Google Play / App Store Connect) | ⚠️ **Có hạn mức cứng theo quý và theo phiên bản** — cần Product xác nhận hạn mức hiện hành | ✅ Từng mã | **Không scale được cho phát đại trà.** Chỉ hợp cho KOL và tổ chức, nơi cần đo chính xác từng kênh |
| **Gói dùng thử sẵn có** `com.mazii.dict.3months.freetrial` | Theo cấu hình gói | 🟡 Theo gói, không theo kênh | **Rail đã có sẵn** — dùng được ngay, nhưng không phân biệt được nguồn |
| **Cấp quyền phía máy chủ theo tài khoản** | ♾️ Không giới hạn | ✅ Đầy đủ, gắn được nguồn | **Đường scale thật.** Mazii tự quản tài khoản nên cấp được, không phụ thuộc hạn mức store. **Cần Product dựng** |
| **Mở Premium miễn phí cho toàn region MM trong N tháng** | ♾️ | ❌ Không phân biệt nguồn | Đơn giản nhất, nhưng **mất hoàn toàn khả năng đo kênh nào hiệu quả** |

**Khuyến nghị:** dùng **hai đường song song** — mã store cho D1/D2/D3/D5 (cần đo kênh), và cấp quyền phía máy chủ cho phần còn lại khi Product dựng xong. Không chọn cách "mở miễn phí toàn region" vì nó phá luôn mục đích học hỏi của phép thử.

### 4b.4 Ba rủi ro của việc phát Premium — phải xử trước khi bật

| # | Rủi ro | Mức | Xử lý |
|---|---|---|---|
| **R1** | **Mã rò rỉ sang thị trường đang kiếm tiền** (Việt Nam, Nhật, Đài Loan). Một mã phát ở Yangon có thể được chia sẻ và dùng ở Hà Nội — nơi Premium **có** sinh doanh thu | 🔴 Cao | Gắn mã theo **quốc gia cài đặt ban đầu** hoặc **ngôn ngữ thiết bị**, không gắn theo vùng tài khoản store (vùng tài khoản đổi được). Giới hạn số lần đổi mỗi mã. **Theo dõi tỉ lệ đổi mã ngoài Myanmar hằng tuần** |
| **R2** | **Mất khả năng đo ý định chi trả.** Phát Premium miễn phí thì không còn biết người Myanmar có chịu trả tiền không | 🟡 | Chấp nhận — trần doanh thu vốn ~0 nên thông tin này ít giá trị **ở giai đoạn này**. Nhưng phải giữ **nhóm đối chứng** (dưới đây) và ghi rõ: quyết định giá sau này cần một phép thử riêng |
| **R3** | **Kéo về nhóm săn đồ miễn phí** thay vì người học thật | 🟠 | Đo bằng **retention D7/D30 và tỉ lệ chạm tính năng học**, không đo bằng số install. Nếu người nhận Premium có retention thấp hơn nhóm đối chứng thì kênh đó đang kéo sai người |

### 4b.5 Nhóm đối chứng — bắt buộc, nếu không thì phát Premium xong chẳng biết nó có tác dụng gì

**Giữ 20% người dùng mới tại Myanmar KHÔNG được tặng Premium.** Chia ngẫu nhiên, không theo kênh.

Không có nhóm này thì sau 6 tuần sẽ không trả lời được câu đơn giản nhất: *tặng Premium có làm người dùng ở lại lâu hơn không, hay họ vẫn thế?* Và nếu không trả lời được thì việc tặng Premium sẽ thành một thói quen không ai dám bỏ vì không ai biết nó có tác dụng.

### 4b.6 Điều chỉnh bộ chỉ số theo mục tiêu New User

Leader chốt mục tiêu giai đoạn này là **New User**. Bộ chỉ số điều chỉnh theo:

| Vai trò | Chỉ số | Ghi chú |
|---|---|---|
| **Chỉ số Bắc Đẩu** | **New User / tuần** (organic + ads + mã Premium), tách theo kênh | Thay cho CPI ở vị trí trung tâm |
| **Chỉ số chất lượng — bắt buộc đi kèm** | **Retention D7 và D30** theo kênh, so với **nhóm đối chứng** | Không có cái này thì New User là con số rỗng |
| **Chỉ số hiệu suất kênh** | **Tỉ lệ kích hoạt mã** = mã được đổi ÷ mã phát ra, theo kênh | Đo chất lượng kênh chính xác hơn số install |
| **Chỉ số kiểm soát rủi ro** | **Tỉ lệ đổi mã ngoài Myanmar** | Cảnh báo rò rỉ sang thị trường kiếm tiền — xem R1 |
| **Vẫn đo, nhưng không làm tiêu chí** | CR, ARPPU, số đơn | Giữ để biết việc phát Premium có làm hỏng chuyển đổi ở nơi khác không |
| **Giữ nguyên** | Chỉ số phân giải neo chiến lược (§06) | Vẫn miễn phí, vẫn là thứ đắt giá nhất phép thử tạo ra |

### 4b.7 Cái em vẫn giữ nguyên, và vì sao

Anh nói đừng bó hẹp — em mở rộng đúng theo hướng đó. Nhưng hai thứ em giữ nguyên và muốn nói rõ vì sao:

**Vẫn giữ nhóm đối chứng 20%.** Nó làm giảm New User đi một chút trong ngắn hạn. Nhưng không có nó thì sáu tuần tới sẽ tạo ra một con số New User đẹp mà không ai biết nó đến từ đâu và có bền không.

**Vẫn giữ hai việc Đ2 và Đ5 làm cổng.** Nếu chuỗi tiếng Miến trong app là dịch máy hỏng, hoặc 96% người dùng không thấy được giao diện tiếng Miến, thì mọi đồng bỏ ra kéo New User đang đổ người vào một sản phẩm chưa sẵn sàng đón họ. Kéo nhiều người vào một cánh cửa hỏng thì hỏng nhanh hơn, không phải tốt hơn.

---

## 5. Bộ chỉ số — đo gì, lấy ở đâu

Anh yêu cầu đầy đủ từ organic tới in-app. Bảng dưới ghi rõ **nguồn thật** cho từng chỉ số, và cái nào **chưa có đường lấy**.

### 5.1 Tầng thu hút

| Chỉ số | Tách theo | Nguồn | Trạng thái |
|---|---|---|---|
| **User Organic** | Ngày × thị trường × nền tảng | BusMetrics (Power BI) · Play Console · App Store Connect | ✅ Có sẵn |
| **User Ads** | Ngày × kênh × nhánh creative | BusMetrics + báo cáo từng nền tảng | ✅ Có sẵn |
| **Install theo nguồn store** | Search / Explore / Ads | Play Console store performance | ✅ Có sẵn |
| **Từ khoá dẫn tới install** | Từ khoá × thị trường | Play Console | ❌ **Chưa có cho Myanmar — Đ3** |
| **Impression, CTR, CVR** | Kênh × nhánh creative | Google Ads · Meta · ASA | ✅ Có sẵn |
| **CPI** | Kênh × nhánh × thị trường | Chi phí ÷ install cùng nguồn | ✅ Tính được |
| **CPI thật (đã trừ organic nền)** | Kênh | Install có trả tiền − mức organic nền cùng kỳ | ⚠️ Cần chốt cách tính organic nền trước khi chạy |

### 5.2 Tầng giữ chân và sử dụng

| Chỉ số | Nguồn | Trạng thái |
|---|---|---|
| **Retention D1 / D7 / D30** theo cohort | GA4 — quy tắc "ngày hoạt động" đã khai trong `config/ga4_event_classes.json` (loại sự kiện thụ động như thông báo) | ✅ Có sẵn |
| **Funnel Onboarding / Activation** (4 bước) | GA4 funnel `activation_onboarding` | ✅ Đã khai |
| **Funnel dẫn tới paywall** | GA4 funnel `path_to_paywall` | ✅ Đã khai |
| **Funnel thanh toán** | GA4 funnel `monetization_feature` | ✅ Đã khai |
| **CR lõi (Home → mua)** | GA4 funnel `core_kpi_purchase` | ✅ Đã khai |
| **Vòng đời subscription / huỷ** | GA4 funnel `subscription_lifecycle` | ✅ Đã khai |
| **Sự kiện chính theo tính năng** | GA4 funnel `feat_jlpt_test` (5 bước) · `feat_ai_chatbot` · `feat_ocr` | ✅ Đã khai |
| **ARPPU, số đơn, doanh thu** | BusMetrics + báo cáo tài chính store | ⚠️ Kỳ vọng gần 0 tại Myanmar — xem §6 |

> Chín funnel đã được khai sẵn trong `config/ga4_funnels.json`. **Không cần dựng gì mới** cho phép thử này — chỉ cần cắt theo thị trường và cohort. Truy vấn BigQuery phải khai vào `config/bq_query_registry.json` trước khi chạy (BQ tính tiền theo byte quét).

### 5.3 Chỉ số quyết định — đây là phần trả lời Q-A

**Chỉ số phân giải neo chiến lược.** Trong cohort Myanmar, trong 7 ngày đầu:

```
Tỉ lệ chạm JLPT     = số người chạm feat_jlpt_test ≥1 lần / tổng cohort
Tỉ lệ chạm hội thoại = số người chạm feat_ai_chatbot ≥1 lần / tổng cohort
```

| Kết quả | Kết luận | Hành động |
|---|---|---|
| JLPT ≥ **2×** hội thoại | **Neo A thắng** — trục thi cử | Dồn nội dung vào JLPT/JFT/NAT-TEST theo cấp N4–N3 |
| Hội thoại ≥ **0,6×** JLPT | **Neo B có cơ sở** | Mở nhánh nội dung kính ngữ + hội thoại nghề nghiệp |
| Nằm giữa hai ngưỡng | **Chưa quyết được** | Chỉ làm phần giao: Kanji · trợ từ · tiếng Miến chuẩn |

Chỉ số này **miễn phí** — funnel đã có sẵn, chỉ cần cắt theo cohort. Và nó là thứ đắt giá nhất phép thử này tạo ra.

---

## 6. Tiêu chí thành công — và điều kiện bác bỏ

**Phép thử này KHÔNG lấy doanh thu làm tiêu chí.** Trần trong nước là $400–700/năm; đòi doanh thu trong 6 tuần là tự đặt một bài kiểm tra không thể qua.

| # | Tiêu chí | Ngưỡng ĐẠT | Ngưỡng DỪNG |
|---|---|---|---|
| **1** | Phân giải được neo chiến lược | Chỉ số §5.3 rơi rõ về một phía | Nằm giữa hai ngưỡng sau 4 tuần → chấp nhận "chưa quyết được", chỉ làm phần giao |
| **2** | Chất lượng người dùng trả tiền không tệ hơn organic | **Retention D7 của cohort trả tiền ≥ 70% mức của cohort organic** cùng kỳ | < 50% → quảng cáo đang kéo người dùng rác, dừng Làn A |
| **3** | Nhóm tại Nhật có thật | **≥ 100 install** có tag cohort Myanmar → Nhật, và **retention D7 ≥ mức trung bình thị trường Nhật** | < 30 install sau 4 tuần → giả thuyết "giá trị nằm ở nhóm tại Nhật" **chưa đứng được**, dừng Làn B |
| **4** | CPI nằm trong vùng có thể lập luận | Myanmar ≤ **0,50 USD** · Nhật ≤ **8 USD** | Myanmar > 1,50 USD → thị trường không rẻ như giả định, tính lại toàn bộ |
| **5** | Có ít nhất một giao dịch thật từ Myanmar | ≥ 1 đơn, bất kể phương thức | 0 đơn sau 6 tuần **cộng với** Đ1 cũng cho 0 → xác nhận trần doanh thu, ngừng mọi tính toán doanh thu in-market |

### Điều kiện bác bỏ chính phép thử này

| Nếu thấy | Thì |
|---|---|
| Đ5 cho thấy app chọn ngôn ngữ theo **quốc gia** chứ không theo ngôn ngữ máy | Luận điểm "96% không thấy giao diện tiếng Miến" sai → bỏ ưu tiên Đ5, nhưng phép thử vẫn chạy |
| Đ2 cho thấy chuỗi tiếng Miến **đã qua người bản ngữ** | Lợi thế cạnh tranh vững hơn dự kiến → tăng ngân sách Làn A |
| Đ2 cho thấy phần lớn là **dịch máy** | **Dừng toàn bộ quảng cáo**, sửa bản địa hoá trước. Kéo người dùng vào một giao diện hỏng ở đúng thứ mình quảng cáo là tự phá |
| Đ4 cho thấy JFT-Basic ≥ 30% lượt thi JLPT | Nhánh creative A1 phải viết lại — không phải "luyện thi JLPT" mà là "luyện thi đi Nhật" phủ cả ba bài |

---

## 7. Ngân sách và lịch

| Làn | Kênh | Ngân sách | Tuần |
|---|---|---:|---|
| **A** | Google Ads UAC Myanmar | 300 USD | 1–6 |
| **A** | Meta — Yangon + Mandalay | 300 USD | 1–6 |
| **B** | Apple Search Ads — storefront Nhật, từ khoá chữ Miến | 500 USD | 2–6 |
| **B** | Meta — geo Nhật, creative chữ Miến | 450 USD | 2–6 |
| **B** | Google Ads UAC — geo Nhật, asset chữ Miến | 250 USD | 2–6 |
| **C** | Hợp tác kênh YouTube tiếng Miến | 200–400 USD | 1–6 |
| | **Tổng** | **~2.000–2.200 USD** | |

**Vì sao chỉ ~2.200 USD:** trần kinh tế của cả thị trường, theo chính research, nằm trong dải 1.700–44.000 USD/năm và **chưa nguồn nào đo được**. Bỏ ra nhiều hơn để thử một thị trường có trần như vậy là không cân đối. Nếu phép thử trả lời được ba câu Q-A/Q-B/Q-C thì **giá trị nằm ở chỗ tránh được nhiều tháng công đặt sai chỗ**, không nằm ở doanh thu 6 tuần.

### Lịch và cổng

| Mốc | Việc | Cổng |
|---|---|---|
| **Tuần 0** | Sáu việc Đ1–Đ6 | **Đ6 chưa xong thì không bật Làn B.** Đ2 báo dịch máy thì không bật gì cả |
| **Tuần 1** | Bật Làn A (3 nhánh chia đều, khoá tối ưu tự động) · khởi động C1, C2 | |
| **Tuần 2** | Bật Làn B | **Cổng cứng:** CPI Myanmar > 1,50 USD → dừng Làn A đọc lại |
| **Tuần 3** | Đọc lần 1: CTR, CVR, CPI theo nhánh | Mở tối ưu tự động ở Làn A sau khi đã có đủ dữ liệu so sánh |
| **Tuần 4** | Đọc lần 2: **retention D7 + chỉ số phân giải neo** | **Cổng cứng:** Làn B < 30 install có tag → dừng Làn B |
| **Tuần 6** | Đọc cuối: retention D30 cohort tuần 1–2, CR, sự kiện theo tính năng | Chốt neo chiến lược, quyết scale hay dừng |

---

## 8. Rủi ro — và cách xử

| Rủi ro | Mức | Xử lý |
|---|---|---|
| **Chữ Miến render sai** trên máy Zawgyi → creative hiện chữ vỡ | 🔴 Cao | Test render trên cả máy Unicode và Zawgyi **trước khi chạy**. Meta đã bỏ tự chuyển đổi font từ 26/06/2025 nên không còn lưới an toàn |
| **Hạ giá cho Myanmar rò sang cohort tại Nhật** — vùng tài khoản đi theo quốc gia đăng ký, không theo vị trí | 🟠 | **Không đổi giá trong 6 tuần phép thử.** Đo trước, quyết giá sau |
| Chưa verify được Meta có target locale tiếng Miến không | 🟠 | Kiểm trong giao diện quản lý ở tuần 0. Không có thì vẫn chạy được bằng cách để chữ viết tự lọc |
| Chưa verify Apple Search Ads bật được cho storefront Nhật | 🟠 | Kiểm tuần 0. Không được thì dồn ngân sách sang Meta Nhật |
| Làn B **quá ít mẫu** để kết luận | 🟠 | Đã nói trước ở §4: Làn B là phép thử sự tồn tại, không phải A/B. Đừng đọc sai |
| **Brand safety** — bối cảnh Myanmar nhạy cảm | 🔴 Cao | Creative chỉ nói **cơ hội học tập và việc làm ở Nhật**. Tuyệt đối không quân sự, xung đột, sắc tộc, tôn giáo, quốc kỳ. Không dùng khung "rời bỏ / trốn chạy" |
| Cơ quan phái cử coi Mazii là **đối thủ** chứ không phải đối tác | 🟡 | C1 chào mô hình **bổ trợ cho khoá học của họ** (ôn ngoài giờ, tra cứu, theo dõi tiến độ học viên), không chào thay thế |
| Truy vấn BigQuery **tốn tiền** | 🟡 | Mọi truy vấn khai vào `config/bq_query_registry.json` trước, chạy qua `bq_extract.py`. Không query lẻ |

---

## 9. Cái phép thử này KHÔNG trả lời

Nói trước để không ai kỳ vọng nhầm:

- **Không trả lời được Myanmar có sinh ra doanh thu ở quy mô có ý nghĩa không.** Trần quá thấp, 6 tuần quá ngắn. Q-B chỉ chứng minh nhóm tại Nhật **tồn tại và giữ chân**, không chứng minh được giá trị vòng đời.
- **Không trả lời được mô hình B2B có chạy không.** C1 chỉ mở đàm phán; chu kỳ chốt của tổ chức dài hơn 6 tuần.
- **Không thay thế được vòng rà đối thủ** ở mảng hội thoại, kính ngữ, tiếng Nhật nghề nghiệp — hai mệnh đề định vị nặng nhất của research vẫn dựa trên vắng mặt bằng chứng.
- **Không đo được tuổi và giới tính** người dùng Myanmar. Vẫn phải lấy riêng từ thống kê cư trú của Nhật (miễn phí) và truy vấn GA4 tách nước (tốn phí, cần duyệt).
