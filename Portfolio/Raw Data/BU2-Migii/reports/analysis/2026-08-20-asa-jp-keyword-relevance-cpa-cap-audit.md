# 📊 BÁO CÁO REVIEW CAMPAIGN UA — ASA Japan Track

> ⚠️ **Đã thay thế** — dùng bản mới nhất tại [2026-08-20-asa-jp-keyword-audit-final.md](2026-08-20-asa-jp-keyword-audit-final.md) (đủ 581 từ khóa, đã đối soát chi phí, có đề xuất bid cụ thể). Giữ file này lại để tham chiếu lịch sử.

*Áp dụng skill `ua-campaign-review`, mở rộng thêm chiều "mức độ phù hợp từ khóa" (keyword relevance) theo yêu cầu.*

## Thông tin chung

| Mục | Chi tiết |
|-----|---------|
| App | Mazii, Migii JLPT, HeyJapan, Todaii (4 app tiếng Nhật của eUp) |
| Platform | iOS |
| Kênh quảng cáo | ASA (Apple Search Ads) |
| Loại campaign | Manual CPT (đa số) + Maximize Conversions/Target CPA (một phần của HeyJapan) |
| Thị trường | Đài Loan, Nhật, Mỹ, Thái Lan, Việt Nam, Hong Kong, Hàn Quốc (7 thị trường) |
| Thời gian review | 2026-07-21 → 2026-08-19 (30 ngày) |
| Người review | Claude (theo yêu cầu Ngọc — ngocnq@eupgroup.net) |
| Nguồn data | `eUp_bid.xlsx` (Performance theo Keyword), `eUp_SOV(first/all position).xlsx` (Impression Share theo Search Term) — Apple Search Ads |

---

## 1. Tổng quan dữ liệu

### Chỉ số hiệu suất theo app (toàn bộ 7 thị trường, 30 ngày)

| App | Spend | Installs | Số keyword | CPA (blended) |
|---|---|---|---|---|
| Mazii | $2,648.40 | 10,837 | 127 | $0.244 |
| Migii JLPT | $3,184.17 | 10,830 | 193 | $0.294 |
| Todaii | $3,310.04 | 6,201 | 143 | $0.534 |
| HeyJapan | $1,011.51 | 1,397 | 35 | $0.724 |
| **Tổng** | **$10,154.11** | 29,265 | — | — |

> ⚠️ **Cross-check tính nhất quán** (nguyên tắc bắt buộc mục 1.3 của skill): Taps của Mazii (9,609) thấp hơn Installs (10,837) → CR tính thô ra >100%, không hợp lệ về mặt logic (Click → Install không thể vượt 100%). Nhiều khả năng do cách Apple đếm lại tap/install lệch ngày trong report tổng hợp 30 ngày (re-attribution, multi-touch). **Không dùng CR gộp 30 ngày làm chỉ số đánh giá trong báo cáo này** — chỉ dùng CPA (Spend ÷ Install) vì ít bị ảnh hưởng bởi lỗi đếm tap.

### Governance hiện tại: cách đặt Max Bid / Target CPA đang vận hành ra sao

| App | Bid Strategy | Max CPT (mean / min / max) | Target CPA |
|---|---|---|---|
| HeyJapan | Manual CPT (451 dòng) + Maximize Conversions (361 dòng) | **$10.00 / $10.00 / $10.00 (flat tuyệt đối)** | **$1.00 (flat tuyệt đối)** |
| Mazii | 100% Manual CPT | $25.67 / $0.20 / $70.00 | — |
| Migii JLPT | 100% Manual CPT | $10.47 / $0.50 / $70.00 | — |
| Todaii | 100% Manual CPT | $9.07 / $0.70 / $21.67 | — |

### Đánh giá tổng quan

Campaign đã qua learning phase (30 ngày, volume đủ lớn — Mazii/JLPT >10k installs). Không có tín hiệu "đang gãy" ở mức tổng — vấn đề nằm ở **governance cấp keyword**, không phải hiệu suất tổng:

- **HeyJapan không hề phân biệt mức bid theo từ khóa** — mọi keyword, bất kể brand/generic/exam, đều nhận đúng $10 Max CPT hoặc đúng $1.00 Target CPA. Đây là dấu hiệu rõ nhất của việc **chưa có khung CPA cap theo mức độ phù hợp từ khóa**.
- Mazii/Migii JLPT/Todaii có Max Bid biến động rộng (khác biệt 100-300 lần giữa min-max), nhưng khi soi theo tier phù hợp (xem Mục 2), mức biến động này **không nhất quán với logic phù hợp sản phẩm** — nhiều khả năng là kết quả tích lũy lịch sử/thao tác tay theo từng keyword đơn lẻ, chứ không theo một khung phân loại chính thức.

---

## 2. Chẩn đoán vấn đề

### Vấn đề #1 — Không có khung phân loại "mức độ phù hợp từ khóa" để đặt CPA cap

| Mục | Chi tiết |
|-----|---------|
| **Mức độ** | 🟠 High |
| **Chỉ số liên quan** | Max CPT / Target CPA không tương quan với loại từ khóa |
| **Bằng chứng** | HeyJapan: Max Bid = $10.00 y hệt trên cả `五十音` (beginner, đúng sản phẩm) và `jlpt` (exam, xa sản phẩm). Mazii: Max Bid trung bình trên tier "Low fit" ($25.68) còn CAO hơn trên tier "Brand" ($7.77) — ceiling không phản ánh mức độ nên chi bao nhiêu. |
| **Nguyên nhân gốc** | Bid được set theo lịch sử/thao tác từng keyword, không có tiêu chí chính thức phân loại Brand / Core fit / Adjacent fit / Conquesting / Cross-brand nội bộ / Low fit (theo checklist ASA của skill: "Brand vs Generic vs Competitor vs Discovery keywords: phân bổ budget?"). |
| **Giải thích** | Không có khung phân loại → không có cơ sở để trả lời "từ khóa này nên cap CPA bao nhiêu" một cách nhất quán giữa app, dẫn đến vừa có rủi ro overspend trên từ khóa ít liên quan, vừa có rủi ro underbid trên từ khóa lõi. |
| **Bias check** | Đây là root cause suy từ pattern dữ liệu (Anchoring/Confirmation risk thấp vì dựa trên số liệu thô, không dựa vào giả định có sẵn) — nhưng cần Marketing/Product từng app xác nhận lại đây là "chưa từng làm" chứ không phải "đã làm nhưng không ghi log vào các cột này". |

### Vấn đề #2 — 24/149 từ khóa trùng lặp ($2,315.70, ~40% tổng chi tiêu trùng lặp) đang chọn sai app "dẫn đầu" nếu chỉ nhìn CPA

| Mục | Chi tiết |
|-----|---------|
| **Mức độ** | 🔴 Critical |
| **Chỉ số liên quan** | So sánh `cost_leader` (CPA rẻ nhất) vs `fit_leader` (ưu tiên theo tier phù hợp, CPA chỉ dùng để phân định trong cùng tier) |
| **Bằng chứng** | Xem bảng Mục 4. Ví dụ: từ khóa `日文學習` (Đài Loan, $407.57) — HeyJapan có CPA rẻ nhất ($0.74) nhưng HeyJapan chỉ ở tier "Adjacent fit" cho từ khóa này; Todaii ở tier "Core fit" (đúng định vị broad-learning của Todaii) dù CPA cao hơn ($0.99). Nếu chỉ nhìn CPA, báo cáo trước đây (audit lần 1) đã đề xuất sai app dẫn đầu ở các trường hợp này. |
| **Nguyên nhân gốc** | Audit lần 1 (báo cáo trước) chỉ dùng CPA thấp nhất để chọn "leader", chưa đưa "mức độ phù hợp từ khóa" vào — đúng như phản hồi của Ngọc. |
| **Giải thích** | CPA rẻ hôm nay không đảm bảo chất lượng install/LTV tương đương — một app có CPA rẻ trên từ khóa xa sản phẩm của nó nhiều khả năng đang thu hút user sai nhu cầu (rẻ vì ít cạnh tranh do các app khác đúng hơn không dồn lực vào, không phải vì app đó thực sự phù hợp). |
| **Bias check** | ⚠️ **Outlier/Survivorship risk**: một số dòng trong 24 conflict có sample nhỏ (installs <10) — CPA rẻ có thể là nhiễu thống kê, không phải hiệu quả thật. Đã đánh dấu riêng trong data chi tiết, xem Mục 6. |

### Vấn đề #3 — 109/267 (41%) cặp app-từ khóa đang chi vượt mức CPA "bình thường" của chính app đó cho loại từ khóa tương ứng

| Mục | Chi tiết |
|-----|---------|
| **Mức độ** | 🟡 Medium (là tín hiệu tổng hợp, cần tách theo từng case để định mức độ ưu tiên) |
| **Chỉ số liên quan** | CPA thực tế so với cap = blended CPA của app đó trên tier đó × 1.25 |
| **Bằng chứng** | Bảng tier ở Mục 3 |
| **Nguyên nhân gốc** | Hệ quả trực tiếp của Vấn đề #1 — không có cap nên không có cơ chế tự động cảnh báo khi 1 keyword cụ thể đang đắt hơn mức "bình thường" của chính app đó cho loại từ khóa này. |
| **Bias check** | ⚠️ **Đây chính là điểm cần cẩn trọng nhất**: cap ở đây được tính từ chi phí lịch sử của chính app đó — nếu app đó *đã luôn* overspend trên toàn tier (không chỉ 1 keyword lẻ), cap sẽ vô tình "hợp thức hóa" mức chi hiện tại (confirmation bias theo mục 6.1 của skill). Xem giới hạn ở Mục 6. |

---

## 3. Đề xuất tối ưu — Khung phân loại & cách đặt CPA cap theo từ khóa

### 3.1 Phân loại "mức độ phù hợp" (tier) — trả lời trực tiếp "phân chia từ khóa phụ thuộc mức độ phù hợp"

| Tier | Định nghĩa | Ví dụ |
|---|---|---|
| **Brand** | Từ khóa thương hiệu của chính app | Mazii bid `mazii`; Migii JLPT bid `migii jlpt` |
| **Core fit** | Từ khóa generic đúng định vị sản phẩm cốt lõi | JLPT: `jlpt`, `jlpt n1-n5` · Mazii: `kanji`, `từ điển` · HeyJapan: `hiragana`, `五十音` · Todaii: `japanese`, `tadoku` |
| **Adjacent fit** | Từ khóa generic liên quan nhưng không phải lõi | JLPT bid `kanji` (từ điển) · Mazii bid `jlpt`/`hiragana` (không phải dictionary thuần) · HeyJapan bid `japanese` broad |
| **Conquesting** | Tên app đối thủ thật (bên ngoài eUp) | `moji`, `bunpo`, `takoboto`, `riki nihongo`, `shirabe jisho` |
| **Cross-brand (nội bộ)** | Tên brand của MỘT APP EUP KHÁC | Migii JLPT bid `mazii`/`todaii`/`heyjapan` |
| **Low fit** | Không rơi vào nhóm nào trên, ít liên quan sản phẩm | (tùy app — vd JLPT bid `五十音` một mình không kèm exam content) |

**Quy tắc phân định khi 2+ app cùng bid 1 từ khóa**: xếp hạng theo tier trước (Brand > Core fit > Adjacent fit > Conquesting > Low fit > Cross-brand nội bộ), **CPA chỉ dùng để phân định giữa các app trong CÙNG một tier**. Cross-brand nội bộ luôn xếp cuối bất kể CPA rẻ thế nào — vì về bản chất sản phẩm, app A hiếm khi có lý do chính đáng để giữ SOV trên brand của app B cùng công ty.

### 3.2 Cách đặt CPA cap theo từng từ khóa — data-driven, không dùng multiplier áp đặt

Công thức Max CPT của skill (`Max CPT = Estimated CPI × Estimated CR`) cần một "Estimated CPI" đáng tin cậy làm gốc. **Cách làm sai mà báo cáo lần 1 đã mắc**: lấy CPA trên brand keyword làm gốc rồi nhân hệ số cố định (1.0–2.5×) cho các tier khác — hệ số này chỉ là suy đoán, và khi áp vào data thật, hầu hết CPA thực tế đều "vượt cap" một cách giả tạo (vì CPA trên brand luôn rẻ hơn CPA trên generic 5-10 lần trong thị trường này, không phải 1.5-2.5 lần như hệ số giả định) — đây là ví dụ cụ thể của **Anchoring Bias** (mục 6.1 skill).

**Cách làm đúng hơn**: dùng chính CPA thực tế của app đó trên đúng tier đó (toàn bộ 7 thị trường, 30 ngày) làm mức tham chiếu, cộng biên độ 25%:

```
CPA cap (app, tier) = Blended CPA thực tế của app trên tier đó × 1.25
```

| App | Tier | Blended CPA thực tế | CPA cap (×1.25) | Số keyword / installs |
|---|---|---|---|---|
| Mazii | Brand | $0.125 | **$0.156** | 6 kw / 7,282 installs |
| Mazii | Adjacent fit | $0.192 | **$0.241** | 4 kw / 337 installs |
| Mazii | Conquesting | $0.461 | **$0.577** | 3 kw / 383 installs |
| Mazii | Low fit | $0.514 | **$0.643** | 34 kw / 1,691 installs |
| Mazii | Core fit | $0.542 | **$0.677** | 18 kw / 1,124 installs |
| Migii JLPT | Brand | $0.080 | **$0.100** | 1 kw / 750 installs |
| Migii JLPT | Low fit | $0.271 | **$0.338** | 37 kw / 1,486 installs |
| Migii JLPT | Conquesting | $0.286 | **$0.358** | 15 kw / 870 installs |
| Migii JLPT | Core fit | $0.312 | **$0.390** | 48 kw / 7,127 installs |
| Migii JLPT | Adjacent fit | $0.412 | **$0.515** | 10 kw / 542 installs |
| Migii JLPT | Cross-brand (nội bộ) | $0.679 | **$0.849** ⚠️ *xem lưu ý* | 1 kw / 11 installs |
| Todaii | Brand | $0.122 | **$0.152** | 4 kw / 1,453 installs |
| Todaii | Conquesting | $0.585 | **$0.731** | 8 kw / 176 installs |
| Todaii | Adjacent fit | $0.602 | **$0.753** | 36 kw / 874 installs |
| Todaii | Core fit | $0.675 | **$0.844** | 59 kw / 3,676 installs |
| HeyJapan | Adjacent fit | $0.705 | **$0.881** | 18 kw / 880 installs |
| HeyJapan | Core fit | $0.743 | **$0.929** | 10 kw / 493 installs |
| HeyJapan | Low fit | $1.050 | **$1.313** ⚠️ *sample nhỏ (24 installs)* | 2 kw / 24 installs |

> ⚠️ **Cross-brand (nội bộ) không nên có cap theo công thức trên** — cap tính ra $0.849 chỉ vì sample nhỏ (1 keyword/11 installs), không phản ánh gì cả. Quy tắc đúng cho tier này: **bid gần 0 / rút hẳn**, không đàm phán mức cap, vì đây thuần là cạnh tranh nội bộ không có giá trị.

**Nhận xét đáng chú ý (không suy đoán, đọc thẳng từ bảng)**:
- Với Mazii, tier "Adjacent fit" ($0.192) đang **rẻ hơn** tier "Core fit" ($0.542) — ngược với kỳ vọng "đúng sản phẩm phải hiệu quả nhất". Có thể vì generic dictionary terms (kanji, từ điển...) bị cạnh tranh gắt hơn (Hanzii và các app từ điển khác), còn nhóm exam/beginner-adjacent ít đối thủ hơn. **Cần Product Mazii xác nhận** đây là tín hiệu thật hay chỉ do sample lệch — chưa nên đổi định vị chỉ từ 30 ngày data.
- Với Migii JLPT, tier "Conquesting" ($0.286) rẻ hơn cả "Core fit" ($0.312) — bid tên app đối thủ hiện đang hiệu quả hơn bid từ khóa exam chung, gợi ý còn room để tăng nhẹ đầu tư conquesting.
- Với Todaii, "Core fit" ($0.675) lại là tier **đắt nhất** trong 4 tier có data — vì "japanese"/"tadoku" là nhóm từ khóa rộng nhất, cạnh tranh nhiều nhất (từ cả nội bộ và bên ngoài), không phải vì Todaii kém phù hợp.

### 3.3 Quy trình áp dụng

1. Với mỗi từ khóa mới muốn bid: xác định tier theo app (Mục 3.1).
2. Set Max CPT/Target CPA ≤ cap tương ứng (Mục 3.2). Nếu tier chưa có đủ data (< ~50 installs) → dùng cap tạm bằng CPA blended toàn app × 1.25, gắn cờ "cần theo dõi thêm".
3. Theo dõi 2-4 tuần: nếu CPA thực tế vượt cap 2 kỳ liên tiếp → giảm bid hoặc rút, không tăng cap để "khớp" với chi tiêu thực tế (tránh confirmation bias).
4. Với từ khóa có ≥2 app eUp cùng bid: áp quy tắc phân định tier trước, CPA chỉ phân định trong cùng tier (Mục 3.1).

---

## 4. So sánh app trên cùng từ khóa — nơi CPA và mức độ phù hợp "cãi nhau"

12 từ khóa có chi tiêu lớn nhất trong số 24 trường hợp app rẻ nhất ≠ app phù hợp nhất:

| Từ khóa | Thị trường | Chi tiêu | App rẻ nhất (CPA) | App phù hợp nhất (tier) | Khuyến nghị |
|---|---|---|---|---|---|
| `日文` | Đài Loan | $436.30 | Mazii ($0.38, Low fit) | **Todaii** (Core fit) | Todaii dẫn đầu; Mazii giảm mạnh — CPA rẻ nhưng sai tier |
| `日文學習` | Đài Loan | $407.57 | HeyJapan ($0.74, Adjacent) | **Todaii** (Core fit) | Todaii dẫn đầu, đã có installs lớn (376) — tăng cường thay vì thay app |
| `日文單字` | Đài Loan | $297.63 | HeyJapan ($0.57, Adjacent) | **Mazii** (Core fit — dictionary) | Xem xét dồn sang Mazii, nhưng theo dõi vì HeyJapan IS đang cao |
| `日文` | Hong Kong | $164.96 | Mazii ($0.13, Low fit — sample nhỏ 4 installs) | **Todaii** (Core fit) | Mazii's CPA rẻ nhưng n=4, không đủ tin cậy — không vội chuyển hẳn |
| `japanese` | Mỹ | $160.35 | Mazii ($0.27, Low fit) | **Todaii** (Core fit) | Cả 2 đều **vượt cap tier của chính mình** ở đây (xem Mục 6) — cần review riêng, không chỉ đổi leader |
| `日語` | Đài Loan | $125.12 | HeyJapan ($0.39, Adjacent) | **Todaii** (Core fit) | Todaii dẫn đầu |
| `일본어` | Hàn Quốc | $107.76 | Migii JLPT ($0.25, Low fit — n=18) | **Todaii** (Core fit) | Todaii dẫn đầu, JLPT rút |
| `japanese` | Đài Loan | $100.04 | HeyJapan ($0.42, Adjacent) | **Todaii** (Core fit) | Todaii dẫn đầu |
| `kanji` | Nhật | $76.03 | Migii JLPT ($0.35, Adjacent — n=4) | **Mazii** (Core fit) | Sample JLPT quá nhỏ để kết luận — giữ Mazii dẫn đầu |
| `五十音輕鬆學` | Đài Loan | $70.61 | Migii JLPT ($0.46, Low fit) | **HeyJapan** (Core fit) | HeyJapan dẫn đầu, JLPT rút — đúng như bản đồ phân vùng đã đề xuất trước |
| `五十音` | Đài Loan | $65.87 | Migii JLPT ($0.26, Low fit) | **HeyJapan** (Core fit) | HeyJapan dẫn đầu |
| `kana` | Đài Loan | $62.63 | Migii JLPT ($0.30, Low fit) | **HeyJapan** (Core fit) | HeyJapan dẫn đầu |

**Pattern rõ nhất**: Migii JLPT và Mazii thường có CPA "rẻ nhất" trên các từ khóa 五十音/kana/日文/japanese — nhưng đó là tier **Low fit** của chính chúng (không phải vì chúng phù hợp, mà vì chúng đang test ngân sách nhỏ trên từ khóa xa sản phẩm với ít cạnh tranh). Đây chính xác là "bẫy CPA rẻ" mà Ngọc đã chỉ ra cần tính thêm mức độ phù hợp mới tránh được.

---

## 5. Quick Wins & Next Steps

### Quick Wins (làm ngay)
1. **HeyJapan**: bỏ mức flat $10 Max CPT / $1.00 Target CPA — áp bảng cap theo tier ở Mục 3.2 (Core fit $0.93, Adjacent fit $0.88).
2. **Cross-brand nội bộ**: rà toàn bộ 4 app tìm các trường hợp bid brand của app eUp khác (đã thấy 1 case ở Migii JLPT, n nhỏ — cần rà rộng hơn ngoài phạm vi 149 từ khóa trùng lặp) → rút bid gần 0.
3. **12 từ khóa ở Mục 4** có chi tiêu lớn ($2,315 tổng, riêng top 3 đã hơn $1,140): chuyển hướng bid theo app phù hợp nhất, trừ các case đã đánh dấu "sample nhỏ, chưa vội".

### Test Plan (2-4 tuần)
1. Với `五十音`, `五十音輕鬆學`, `kana` (Đài Loan): rút Migii JLPT, tăng bid HeyJapan tương ứng → đo lại Combined IS + CPA sau 2-4 tuần.
2. Với `japanese` (Mỹ): cả Mazii và Todaii đang vượt cap tier của chính mình — pause tạm 1 tuần, review lại targeting/audience trước khi bid lại, không chỉ đổi leader.
3. Xác nhận với Product Mazii: tier "Adjacent fit" rẻ hơn "Core fit" — insight thật hay do sample lệch?

### Theo dõi
- [ ] Combined IS của các từ khóa Loại A/B (báo cáo audit lần 1) sau khi áp cap mới — không để giảm dưới mức hiện tại (nguyên tắc "không nhường SOV cho external" vẫn giữ nguyên).
- [ ] CPA thực tế theo tier mỗi 2 tuần — nếu lệch cap liên tục, xem lại tier hoặc cap, không tự động nới cap để khớp chi tiêu.

---

## 6. Giới hạn & Bias cần lưu ý (mục 6 của skill)

- **Cap ở đây là "sàn vệ sinh" dựa trên chi phí lịch sử, KHÔNG phải câu trả lời cuối cùng cho "từ khóa này đáng giá bao nhiêu"**: chưa có data doanh thu/LTV/retention theo từng loại từ khóa (chỉ có Spend/Install từ ASA). Một app có CPA rẻ nhưng install chất lượng thấp (churn nhanh) vẫn có thể lọt qua cap này — đúng nguyên tắc "Simpson's Paradox" và "xem xét chất lượng install, không chỉ số lượng" của skill.
- **Confirmation bias risk**: cap = chi phí lịch sử × 1.25 có thể vô tình hợp thức hóa mức chi *đã luôn* kém hiệu quả trên toàn tier (nếu cả tier đó chưa từng được tối ưu). Nên coi cap này là điểm khởi đầu, review lại sau 1-2 chu kỳ.
- **Phân loại tier dựa trên heuristic từ khóa + nhận định sản phẩm của Claude** (không phải do Product/Marketing từng app xác nhận) — cần đội ngũ từng app rà lại, đặc biệt các case ngược trực giác ở Mục 3.2.
- **Sample nhỏ**: nhiều dòng trong Mục 4 có installs <10 — đã gắn cờ riêng, không nên hành động mạnh chỉ dựa trên các dòng này.
- Toàn bộ audit chỉ dựa trên **1 giai đoạn 30 ngày** (2026-07-21 → 2026-08-19) — chưa đủ để loại trừ yếu tố mùa vụ; nên chạy lại sau 1-2 chu kỳ nữa trước khi coi cap là chính thức.

---

*Data chi tiết đầy đủ (149 từ khóa × tier × cap × cost_leader/fit_leader) đã lưu tại `data/operational/marketing/2026/2026-08-20-asa-jp-apps-keyword-relevance-cap-converted.md`. Tiêu chí gốc (không có chiều relevance) tại `decisions/2026-08-20-marketing-asa-noi-bo-canh-tranh-tieu-chi.md`.*
