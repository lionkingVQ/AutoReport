# 📊 UA Campaign Review — ASA Japan Track

*Áp dụng skill `ua-campaign-review`.*

## Thông tin chung

| Mục | Chi tiết |
|---|---|
| App | Mazii, Migii JLPT, HeyJapan, Todaii |
| Kênh | ASA (Apple Search Ads) |
| Thị trường | Đài Loan, Nhật, Mỹ, Việt Nam, Hong Kong, Hàn Quốc, Thái Lan, Indonesia |
| Thời gian | 2026-07-21 → 2026-08-19 (30 ngày) |
| Phạm vi | 581 dòng App × Thị trường × Từ khóa — toàn bộ từ khóa 4 app đang chạy ASA |
| Mục tiêu | Giảm cạnh tranh nội bộ **và** tăng cạnh tranh với sản phẩm bên ngoài — cắt chi lãng phí, tăng SOV |
| Nguồn chi phí | `eUp_bid.xlsx` (báo cáo Performance theo Keyword) — nguồn duy nhất cho Spend/Install/CPA/Avg CPT |
| Nguồn Impression Share | `eUp_SOV(all position).xlsx` (báo cáo SOV theo Search Term) — chỉ dùng cho mức độ cạnh tranh ngoài |

---

## 1. Khung phân loại & quyết định

### 1.1 Tier phù hợp sản phẩm

| Tier | Định nghĩa |
|---|---|
| **Brand** | Từ khóa thương hiệu của chính app |
| **Core fit** | Từ khóa generic đúng định vị sản phẩm cốt lõi |
| **Adjacent fit** | Generic liên quan nhưng không phải lõi |
| **Conquesting** | Tên app đối thủ thật bên ngoài eUp |
| **Low fit** | Không rơi vào nhóm nào — ít liên quan sản phẩm |
| **Cross-brand (nội bộ)** | Tên brand của MỘT APP EUP KHÁC — luôn rút, không đàm phán cap |

### 1.2 CPA cap theo (App, Thị trường, Tier)

```
Cap = CPA thực tế của app trên đúng (thị trường, tier) đó × 1.25
```
Ưu tiên dùng mức cụ thể nhất khi đủ dữ liệu (≥20 installs), fallback dần khi thiếu mẫu: `(App, Thị trường, Tier)` → `(App, Tier)` toàn cầu → `(App, Thị trường)` → `(App)`. Cap này là "sàn vệ sinh" theo chi phí lịch sử — dùng để đánh giá CPA hiện tại có bất thường không, KHÔNG phải một nút bấm trên ASA.

**Cap có tính riêng theo thị trường không?** Có — 564/581 dòng (97%) dùng đúng mức `(App, Thị trường, Tier)`, chỉ 17 dòng (Hong Kong, Japan, US, Indonesia — nơi một vài kết hợp app+tier có mẫu quá nhỏ trong đúng thị trường đó) phải fallback lên mức global. Bảng chi tiết đánh dấu rõ mức nào đang dùng qua cột "Độ tin cậy cap" (high/medium/low).

**Riêng "ceiling đang chạm" (bid_headroom ≥30%, mục 1.3) KHÔNG tính theo benchmark thị trường** — vì đây là tỷ lệ giữa giá đang trả thực tế và ceiling của CHÍNH từ khóa đó (một phép so sánh nội tại, không phải so với thị trường khác), nên giữ một mốc tuyệt đối áp dụng chung là đúng về mặt cơ chế đấu giá. Headroom trung vị vẫn khác nhau rõ theo thị trường (Nhật 1.7%, Đài Loan 3.6%, Việt Nam 2.9%, Hàn Quốc 3.8%, Thái Lan 7.1%, Hong Kong 8.1%, Indonesia 8.3%, Mỹ 4.8% — nhưng mean Mỹ bị kéo lên bởi các outlier chạm ceiling) — Mỹ là thị trường duy nhất có số lượng đáng kể từ khóa ceiling thực sự chạm (9/15 toàn portfolio), phản ánh auction ở Mỹ cạnh tranh sát ceiling hơn hẳn.

### 1.3 Hai cơ chế bid của Apple Search Ads — và vì sao phải phân biệt trước khi đề xuất

ASA vận hành theo 2 chế độ đấu giá loại trừ nhau cho mỗi từ khóa:

- **Manual CPT** (568/581 dòng): advertiser tự đặt **Max CPT bid** — mức giá tối đa sẵn sàng trả. Auction là second-price: giá thực trả thường thấp hơn ceiling. **Ceiling chỉ thực sự là giới hạn khi giá đang trả (Avg CPT) đã sát ceiling** — đo bằng `bid_headroom = Avg CPT ÷ Max CPT bid`.
- **Maximize Conversions** (13/581 dòng, toàn bộ thuộc HeyJapan): không có Max CPT riêng — advertiser chỉ đặt **Target CPA**, và thuật toán Apple tự động bid để đạt mục tiêu đó. **Target CPA vừa là "bid" vừa là "cap" — cùng một đòn bẩy.** Tăng SOV mà không tăng Target CPA sẽ không có tác dụng, vì thuật toán bị giới hạn đúng bởi con số đó; ngược lại giảm SOV/chi tiêu cũng phải giảm Target CPA trực tiếp, không có "giảm bid" nào khác để làm.

**Phát hiện quan trọng nhất từ data**: trong 568 từ khóa Manual CPT, **median bid_headroom chỉ 3.8%** — nghĩa là giá đang trả trung bình chỉ bằng ~4% mức ceiling đã đặt. Chỉ 15 từ khóa (2.6%) có headroom >30% (ceiling thực sự là giới hạn); còn lại ceiling gần như không liên quan gì đến kết quả đang chạy. Hệ quả trực tiếp:
- **Tăng Max CPT ở phần lớn từ khóa sẽ KHÔNG tăng được SOV/installs** — vì ceiling chưa từng là thứ chặn lại. Muốn tăng khối lượng, phải xem ngân sách campaign hàng ngày, targeting/match type, hoặc chấp nhận nhu cầu tìm kiếm thị trường có hạn — không phải vấn đề giá thầu.
- **Giảm Max CPT một mức nhỏ ở phần lớn từ khóa cũng KHÔNG cắt được chi tiêu thật** — vì giá thực trả đã thấp hơn ceiling rất nhiều từ trước; phải giảm ceiling xuống dưới mức đang trả thực tế (Avg CPT) hoặc tắt hẳn mới có tác dụng.

### 1.4 Quyết định hành động

**Bước 1 — Hướng chiến lược** (dựa trên tier + cạnh tranh nội bộ + SOV ngoài, như trước):

*Có cạnh tranh nội bộ:*

| | Đúng tier phù hợp nhất | Không phải app đúng tier nhất |
|---|---|---|
| Cross-brand (nội bộ) | — | **Rút** |
| SOV ngoài An toàn (≥90%) | Giữ dẫn đầu | **Giảm mạnh** |
| SOV ngoài Cẩn trọng (40-89%) | Giữ dẫn đầu (siết nếu vượt cap) | **Giảm dần** |
| SOV ngoài Theo dõi (<40%) | Giữ dẫn đầu | **Giữ tạm, theo dõi** |

*Không có cạnh tranh nội bộ:*

| Tier | Trong cap, đúng hướng | Vượt cap | Mẫu nhỏ (<10 installs) |
|---|---|---|---|
| Brand | Giữ nguyên (SOV cao) / Tăng (SOV chưa áp đảo) | — | — |
| Core fit / Adjacent fit | Tăng nếu còn dư địa SOV | Giữ, không tăng | Test thêm |
| Conquesting | Giữ ngân sách test riêng | Giảm | Test thêm |
| Low fit | Giữ mức thấp | Giảm/dừng | Theo dõi |

**Bước 2 — Đòn bẩy nào thực sự tạo ra thay đổi** (áp lên kết quả Bước 1):

| Hướng Bước 1 | Maximize Conversions | Manual CPT — ceiling chạm (≥30% headroom) | Manual CPT — ceiling dư dả (<30%) |
|---|---|---|---|
| Tăng | **Tăng Target CPA** | **Tăng Max CPT bid** | **Giữ nguyên — không phải vấn đề bid** (xem ngân sách/targeting) |
| Giảm | **Giảm Target CPA** | **Giảm Max CPT bid** | **Giảm sâu xuống dưới Avg CPT / tắt hẳn** (giảm nhẹ vô nghĩa) |
| Rút (cross-brand) | Tắt hẳn — không đánh đổi SOV thật, mức bid không liên quan | | |

---

## 2. Kết quả tổng hợp

| Nhóm hành động | Số dòng | Chi tiêu |
|---|---|---|
| **Tăng** (Max CPT hoặc Target CPA — ceiling/target đang chạm, đổi bid có tác dụng thật) | 3 | $134 |
| **Giữ** (đang đúng, không cần đổi) | 145 | $4,469 |
| **Giảm/Rút** (Max CPT/Target CPA đang chạm, hoặc cross-brand — đổi bid có tác dụng thật) | 68 | $1,194 |
| **Không phải vấn đề bid** (ceiling dư dả — tăng/giảm bid không đổi được gì, cần xem ngân sách/targeting) | 119 | $3,684 |
| **Theo dõi/Test thêm** (mẫu nhỏ hoặc external đang thắng) | 246 | $673 |

**Điểm mấu chốt**: nhóm "Không phải vấn đề bid" ($3,684, 36% tổng chi tiêu) lớn hơn cả nhóm "Giảm/Rút" — nghĩa là một phần đáng kể chi tiêu đang nằm ở những từ khóa mà đúng là có vấn đề (sai tier, hoặc còn dư địa SOV) nhưng **giải pháp không phải là chỉnh giá thầu**, mà là ngân sách campaign, targeting/match type, hoặc chấp nhận giới hạn nhu cầu thị trường.

### Theo thị trường

| Thị trường | Tổng chi tiêu | Tăng | Giữ | Giảm/Rút | Không phải bid | Theo dõi |
|---|---|---|---|---|---|---|
| Đài Loan | $3,779 | $114 (2) | $2,356 (41) | $788 (29) | $430 (22) | $90 (36) |
| Nhật Bản | $2,465 | $0 (0) | $706 (25) | $174 (7) | $1,451 (22) | $133 (68) |
| Mỹ | $1,258 | $20 (1) | $362 (14) | $63 (7) | $650 (15) | $163 (43) |
| Việt Nam | $724 | $0 (0) | $344 (21) | $41 (6) | $316 (16) | $23 (26) |
| Hong Kong | $592 | $0 (0) | $320 (17) | $60 (6) | $160 (10) | $52 (18) |
| Hàn Quốc | $531 | $0 (0) | $40 (7) | $12 (2) | $391 (24) | $89 (19) |
| Thái Lan | $498 | $0 (0) | $207 (15) | $39 (8) | $138 (8) | $114 (16) |
| Indonesia | $307 | $0 (0) | $133 (5) | $18 (3) | $148 (2) | $8 (20) |

**Nhật Bản** là ví dụ rõ nhất: 59% chi tiêu ($1,451) rơi vào "Không phải vấn đề bid" — kể cả `mazii` (Mazii tự bid brand của mình, $468, headroom 2.3%) và `jlpt` (Migii JLPT, $235, headroom 0.5%). Cả hai đều đúng hướng (nên tăng SOV) nhưng ceiling hiện tại không phải là thứ đang chặn — tăng Max CPT sẽ không giúp gì.

---

## 3. Ví dụ cụ thể theo thị trường

### Đài Loan
- **Tăng thật** (HeyJapan, Maximize Conversions): `學習 日語` ($102.96) — tăng Target CPA (đang $1.00)
- **Giảm thật** (HeyJapan, Maximize Conversions): `學日文` ($147.83) — giảm Target CPA, Todaii đúng tier hơn
- **Giảm cần sâu** (Migii JLPT, Manual CPT, headroom thấp): `日文單字` ($133.46) — giảm nhẹ ceiling sẽ không đủ, cần giảm sâu hoặc tắt
- **Không phải bid**: HeyJapan `日語五十音` ($45.45, headroom 5.6%), Migii JLPT `jlpt n2 vocab` ($40.56, headroom 3.1%) — đúng hướng nhưng ceiling dư dả

### Nhật Bản
- **Không phải bid**: Mazii `mazii` — chính brand của mình ($468.35, headroom 2.3%), Migii JLPT `jlpt` ($235.50, headroom 0.5%) — cả hai đúng hướng tăng SOV nhưng vấn đề không nằm ở giá thầu
- **Giảm cần sâu**: Mazii `japanese grammar` ($71.25), `nihongo` ($47.44) — Low fit, ceiling dư dả

### Mỹ
- **Tăng thật** (Todaii, Manual CPT, headroom 36.7%): `japanese word` ($19.57) — ceiling đang chạm, tăng có tác dụng
- **Giảm thật** (Todaii, headroom 36.9%): `kanji study` ($22.82)
- **Không phải bid**: Todaii `japanese learning` ($106.81, headroom 7.2%), `learn japanese` ($89.98, headroom 6.9%)

### Việt Nam
- **Không phải bid**: Mazii `mazii` ($118.39, headroom 2.1%), Migii JLPT `đề thi jlpt` ($50.10, headroom 5.2%)
- **Giảm cần sâu**: Migii JLPT `kanji` ($19.59, trùng Mazii)

### Hong Kong
- **Giảm cần sâu**: Migii JLPT `moji` ($42.48, Conquesting)
- **Rút ngay** (không liên quan headroom — cross-brand): Migii JLPT `todaii japanese` ($7.47) — brand nội bộ của Todaii

### Hàn Quốc
- **Không phải bid**: Todaii `일본어 공부` ($33.61, headroom 3.8%), `일본어 한자` ($22.40, headroom 3.6%)

### Thái Lan
- **Không phải bid**: Todaii `เรียนภาษาญี่ปุ่น` ($78.89, headroom 2.6%)
- **Giảm thật** (headroom cao hơn): Migii JLPT `shirabe jisho` ($0.95)

### Indonesia
- **Không phải bid**: Migii JLPT `jlpt n5` ($141.17, headroom 5.0% — chi tiêu lớn nhất thị trường này nhưng ceiling không phải giới hạn)

*Toàn bộ 581 dòng — kèm bid_headroom, bid_strategy, và lý do đầy đủ — có trong data chi tiết và artifact tương tác.*

---

## 4. Giới hạn

- Cap CPA vẫn là "sàn vệ sinh" theo chi phí lịch sử — chưa có data LTV/retention theo từ khóa.
- Tier phân loại theo heuristic từ khóa, cần Product/Marketing từng app xác nhận lại.
- 1 giai đoạn 30 ngày — chưa loại trừ yếu tố mùa vụ.
- "Không phải vấn đề bid" chỉ cho biết bid KHÔNG phải nguyên nhân — không tự động chỉ ra nguyên nhân thật (ngân sách/targeting/nhu cầu thị trường); cần rà thêm trong tài khoản ASA (budget pacing, match type, geo/device targeting) mới xác định được hướng xử lý cụ thể.
- Ngưỡng "ceiling chạm" (≥30% headroom) là quy ước hợp lý dựa trên phân phối data (90th percentile chỉ ~12%), không phải số chính thức của Apple — có thể điều chỉnh nếu team có kinh nghiệm vận hành khác.

## Related

- Data chi tiết: `data/operational/marketing/2026/2026-08-20-asa-jp-keyword-recommendation-final-converted.md`
- Artifact tương tác: xem link đã publish trong hội thoại
- Tiêu chí gốc: `decisions/2026-08-20-marketing-asa-noi-bo-canh-tranh-tieu-chi.md`
