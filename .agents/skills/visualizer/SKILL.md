---
name: visualizer
description: >
  Chuyên gia trực quan hóa dữ liệu và báo cáo cho BẤT KỲ dự án nào. Tạo HTML dashboard / editorial
  report theo chuẩn **high-end website** (editorial-grade, không phải B2B dashboard template).
  Không chỉ vẽ biểu đồ — mà kể chuyện bằng data với typography-led layout, motion, và chart styling
  kiểu NYT/FT/Pudding. Hỗ trợ 3 cấp độ: Editorial (default), Overview, Deep Dive.
  Output là bản xem NỘI BỘ — không qua brand compliance gate; tiêu chí duy nhất là người xem
  thấy đẹp, đọc hiểu nhanh, và số không bị bóp méo.
  Sử dụng skill này khi: user muốn visualize data, tạo dashboard, tạo báo cáo trực quan, tạo chart
  từ CSV/Excel, muốn "nhìn thấy" dữ liệu, muốn trình bày kết quả phân tích dạng visual, hoặc bất kỳ
  yêu cầu nào liên quan đến biểu đồ, dashboard, data visualization, editorial report.
  Kích hoạt cả khi user nói "cho anh xem", "visualize", "tạo dashboard", "vẽ chart", "trình bày trực quan",
  "làm đẹp báo cáo", hoặc yêu cầu tương tự.
  KHÔNG kích hoạt khi: cần creative quảng bá — post, banner, popup, in-app event (→ designer); cần ảnh screenshot cửa hàng ứng dụng (→ designer-aso); cần duyệt thẩm mỹ một bộ ảnh đã có (→ art-director); chỉ cần bảng số trong report .md, không cần trang HTML.
---

> **BÁO CÁO TUẦN (ASO + Paid Ads) — CẤU TRÚC ĐÃ KHOÁ, KHÔNG DỰNG LẠI TỪ ĐẦU.** Leader MKT chốt 22/08/2026: report này làm hàng tuần nên cấu trúc phải đồng nhất. Có yêu cầu "báo cáo tuần ASO/Paid" → **KHÔNG tự dựng bảng/biểu mới**: đọc hợp đồng cấu trúc [`../_shared/ua-weekly-report-structure.md`](../_shared/ua-weekly-report-structure.md) rồi chạy bộ dựng có sẵn `python scripts/ua_weekly/notes.py --new <tuần>` (điền nội dung tuần) → `python scripts/ua_weekly/run.py --week <tuần>` (dựng + tự kiểm cấu trúc). Nội dung riêng của tuần đi vào `Portfolio/Reports/UA/weekly/<tuần>/week-notes.json`, **không đi vào code**. Ba luật cứng: bảng "Thao tác đã triển khai" chỉ nhận thứ có **bản ghi cài đặt** và **phải có cột "Nguồn bản ghi"** (thứ suy từ chỉ số xuống khối quan sát, nhãn nói rõ là quan sát) · tab Paid giữ **đơn vị tiền gốc từng kênh**, không cộng gộp, không so kênh với kênh · mọi bảng số có **cả** liền kỳ và cùng kỳ năm trước.

> **"FORMAT WEEKLY" META + TIKTOK — KHUÔN HTML KHOÁ CỨNG (HuongLNQ chốt 09/11/2026).** User nói "làm format weekly" / "báo cáo tuần Meta TikTok" → **dùng đúng khuôn** [`templates/weekly-meta-tiktok.html`](templates/weekly-meta-tiktok.html), KHÔNG dựng bố cục mới: 1 Tổng quan → 2 User Ads (quốc gia → iOS/Android → Meta/TikTok, nhãn TRẢ PHÍ) → 3 User Organic (quốc gia → store → nguồn, nhãn TỰ NHIÊN) + sidebar trái chọn quốc gia. Mỗi tuần chỉ thay khối `DATA` (đặt `sample:false`); Install, CPI, CTR, cr và mọi phân rã tự tính; chỉ in số tuần này + thay đổi %. Khuôn không đi qua cổng palette/motion của skill này (giữ nguyên diện mạo đã chốt). Khác báo cáo tuần ASO+Paid ở trên — mơ hồ giữa hai loại thì hỏi.
>
> **BÁO CÁO DANH MỤC UA (cấp Manager/CMO) — CŨNG ĐÃ KHOÁ CẤU TRÚC.** Yêu cầu "báo cáo UA cấp danh mục / portfolio", "SOV theo nhóm ngôn ngữ cả nhà", "tiền nên đi đâu giữa các sản phẩm" → **KHÔNG dựng bảng/biểu mới**: chạy `python scripts/ua_portfolio/run.py --period <kỳ> --new` (điền chữ của kỳ vào `Portfolio/Reports/Visual/_notes/ua-portfolio_<kỳ>.json`) rồi `python scripts/ua_portfolio/run.py --period <kỳ> --artifact` (tự chạy cổng ba tầng). Bộ này KHÔNG có đường ống dữ liệu riêng — nó đọc lại lát của báo cáo tuần nên hai báo cáo không thể lệch số. Luật khi sửa: [`.claude/rules/ua-portfolio-report.md`](../../rules/ua-portfolio-report.md).


# Visualizer — Editorial Data Visualization (v3)

Trực quan hóa dữ liệu cấp **editorial / product-grade web**. Benchmark thẩm mỹ: Linear, Stripe Press, Vercel, Apple Newsroom, NYT The Upshot, FT Graphics, Pudding.cool. **KHÔNG** phải Tailwind admin template, **KHÔNG** phải Google Data Studio, **KHÔNG** phải Canva dashboard.

Triết lý cốt lõi: **Typography first. Whitespace is a feature. One accent color. Motion is earned.**

## Phạm vi — output NỘI BỘ, không qua brand gate

Bản visual của skill này để **người trong team xem**, không phát hành ra ngoài. Vì vậy:

- **KHÔNG đọc brand guideline, KHÔNG dùng màu/font brand, KHÔNG gắn logo, KHÔNG gọi brand-auditor.** Đây là quyết định đã chốt — đừng thêm lại.
- Màu và font chọn theo **chủ thể của data** (§Bước 1), không theo hệ nhận diện.
- Ba tiêu chí nghiệm thu duy nhất: **(1)** người xem thấy đẹp, **(2)** đọc hiểu trong 30 giây đầu, **(3)** số không bị bóp méo về thị giác.
- Nếu bản visual sẽ đưa ra ngoài (đối tác, khách, store, social) → **đó không phải việc của skill này**, chuyển sang `designer` và lúc đó mới có brand gate.

---

## Bước 0 — Context (không hỏi lại thứ đã biết)

**Không AskUserQuestion về tên người yêu cầu** — session identity đã có từ đầu phiên, lấy trực tiếp vào footer metadata.

### 0.1. Đọc report + data

- `Reports/` → executive summary, key findings, recommendation làm xương narrative
- KB context (background, positioning, audience) → đọc theo `.claude/skills/_shared/kb-reading-protocol.md` **Phạm vi sản phẩm:** chốt sản phẩm đang xét theo `../_shared/product-scope-protocol.md` TRƯỚC khi đọc KB (nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ → hỏi một lần; KHÔNG mượn tri thức của sản phẩm khác), và truyền `product` xuống mọi lần fan-out.
- Data files (CSV, Excel, JSON) → chuẩn bị chart data
- Ghi path đầy đủ cho footer metadata (không phải header)

### 0.2. Chọn cấp độ — tự quyết, không hỏi

| Điều kiện | Cấp độ |
|---|---|
| Data < 200 dòng, 1 story chính | **Editorial** (default) |
| Recurring review, ≥4 dimension cần so sánh nhanh | **Overview** |
| Data > 500 dòng, > 5 dimension | **Deep Dive** |

Chỉ AskUserQuestion khi data có **≥2 story chính ngang nhau** (hỏi focus story nào), hoặc user cần bản **để in/gửi PDF** (đổi family + motion = 0).

---

## Bước 1 — CHỐT GU TRƯỚC KHI CODE (2 lượt, bắt buộc)

Không được viết dòng HTML nào trước khi xong lượt 2. Đây là bước chống output "trang nào cũng giống trang nào".

### Lượt 1 — Design plan (viết ra trong chat, ~12 dòng)

0. **Thanh ghi ngôn ngữ** — `nghiep-vu` (mặc định) hay `dien-giai`, kèm 1 câu lý do. Chủ thể không phải NGƯỜI DÙNG → `nghiep-vu`, không bàn thêm (§2.0).
1. **Chủ thể** — 1 câu: data này nói về cái gì, ai xem, xem để quyết định gì.
2. **Aesthetic family** — chọn 1 trong 3 bảng dưới + lý do gắn với chủ thể (không được chọn theo quán tính).
3. **Token** — accent hex + **lý do hex đó đến từ chủ thể**; 2 họ font; nền.
4. **Layout concept** — 1 câu + ASCII wireframe thô của trang.
5. **Signature** — đúng 1 chi tiết chỉ hợp report NÀY (cách đánh số chương, cách annotate chart, một đơn vị đo hiển thị lạ, một nhịp lặp).
6. **3 núm** — variance / motion / density (bảng §Núm điều chỉnh).

### Lượt 2 — Tự phản biện (trước khi code)

- Mọi lựa chọn ở lượt 1 mà **đổi sang report khác vẫn dùng được y nguyên** → loại, chọn lại.
- Đối chiếu **3 vân tay AI** dưới đây. Trùng cụm nào → đổi cụm đó.
- Signature có thật là signature, hay chỉ là trang trí? Trang trí → cắt.
- Accent có derive được từ chủ thể không, hay chỉ là "màu xanh cho đẹp"?

### 3 vân tay AI — cấm rơi vào (quan trọng)

Ba cụm dưới là dấu hiệu output do AI sinh, xuất hiện ở hàng loạt trang. Đây là **cái bẫy gần nhất với gu mặc định của skill này** nên phải soi kỹ:

| Vân tay | Cụm cụ thể | Cách thoát |
|---|---|---|
| **VT1 — Cream editorial** | nền kem `#F4F1EA` + serif tương phản cao + accent đất/terracotta | Dùng family Paper thì accent **không** được là terracotta/đất; đổi sang hue derive từ chủ thể |
| **VT2 — Near-black + acid** | nền gần đen + accent xanh chanh / đỏ cam neon | Family Ink được dùng nền gần đen, nhưng **cấm accent acid-green và vermilion**; accent phải derive từ chủ thể và qua kiểm tương phản |
| **VT3 — Broadsheet** | hairline khắp nơi + `border-radius: 0` + cột chữ dày đặc | Hairline là ngôn ngữ của skill này → **bắt buộc lệch ≥1 yếu tố**: hoặc có radius nhẹ 4-6px ở đúng 1 loại phần tử, hoặc 1 khối full-bleed phá nhịp cột |

### 3 Aesthetic family

| Family | Nền | Text primary | Hairline | Khi dùng |
|---|---|---|---|---|
| **Ink** (default) | `#0C0C0D` warm near-black | `#EDEDED` | `#27272A` | Xem trên màn, trình chiếu tối, dashboard hay mở lại |
| **Paper** | `#F5F3EE` / `#FAFAF7` warm off-white | `#0A0A0A` | `#E3DFD6` | Đọc dài, longform, bản sẽ in hoặc xuất PDF |
| **Signal** | `#FFFFFF` | `#171717` | `#E5E5E5` | Overview cần in, chiếu trên máy chiếu sáng, ghép vào slide |

**CẤM TUYỆT ĐỐI làm nền:** `#f4f6fa`, `#fafafa`, `#f5f6fa`, `#f8f9fa` và mọi cool-gray tint — đó là màu B2B dashboard. Không mix 2 family trong 1 trang.

### Núm điều chỉnh

| Núm | Thang | Nó đổi cái gì | Editorial | Overview | Deep Dive |
|---|---|---|---|---|---|
| **Variance** | 1–3 | Độ lệch khỏi lưới đều: 1 = mọi khối cùng bề rộng; 2 = có break-out; 3 = có khối full-bleed + lệch trục | 2 | 1 | 1 |
| **Motion** | 0–3 | 0 = tắt hết (bản in); 1 = chỉ reveal; 2 = reveal + count-up + chart draw-in; 3 = thêm sticky compressed header + progress | 2 | 1 | 1 |
| **Density** | 1–3 | Nhân với spacing scale: 1 = ×1.0 (thưa, prose dominant); 2 = ×0.8; 3 = ×0.65 (dày, scan nhanh) | 1 | 2 | 3 |

Ba giá trị này phải **ghi ra ở lượt 1** và code đúng theo. Motion = 0 thì bỏ luôn IntersectionObserver, không để code chết.

---

## Bước 2 — CHỐT CÂU CHUYỆN (bắt buộc, trước khi code)

**Đọc [`references/data-storytelling.md`](references/data-storytelling.md) + [`references/chart-transformations.md`](references/chart-transformations.md)** — tầng kể chuyện và trung thực của chart. Bước 1 lo *chart trông thế nào*, bước này lo *chart nói gì*. Một chart đẹp mà tiêu đề sai hướng thì tệ hơn một chart xấu mà tiêu đề đúng.

### 2.0 — THANH GHI NGÔN NGỮ: nghiệp vụ là mặc định, văn vẻ phải đủ điều kiện

Báo cáo Sản phẩm X tháng 9/2026 sạch mọi phép lint, đúng power title, số không sai — và phản hồi đầu
tiên của Leader MKT là **"ngôn từ quá văn vẻ, không phải văn phong báo cáo"**. Hai câu bị chỉ đích
danh: *"Sản phẩm X đang mua iPad Mỹ, rồi mất 6 trên 10 người ngay ngày đầu."* và *"Sản phẩm X thắng ở những
câu tìm gần như không ai gõ."* Nguyên nhân: luật cũ chỉ đòi tiêu đề **nói kết luận**, không quy định
**nói bằng giọng nào** — nên gu editorial NYT/Pudding tràn sang cả báo cáo chỉ số.

Từ 18/09/2026: chọn thanh ghi **trước** khi viết dòng chữ đầu tiên, và **khai vào `<head>`** để máy
soi được:

```html
<meta name="report-register" content="nghiep-vu">   <!-- MẶC ĐỊNH -->
<meta name="report-register" content="dien-giai">   <!-- chỉ khi chủ thể là NGƯỜI DÙNG -->
```

| | **Nghiệp vụ** (MẶC ĐỊNH) | **Diễn giải** (phải đủ điều kiện) |
|---|---|---|
| Chủ thể báo cáo | chỉ số, chi phí, kênh, thị trường, từ khoá, doanh thu, funnel, thứ hạng | **con người**: hành vi, động cơ, rào cản, hành trình, tiếng nói người dùng |
| Áp cho | UA · ASO · Paid Ads · Performance · Social hiệu suất · doanh thu · báo cáo tuần/tháng/danh mục · mọi bản có bảng số | research user behavior · persona · insight · voice-of-customer · journey map · chương "người dùng nói gì" trong báo cáo lớn |
| Giọng | trung tính, đo được, như biên bản kỹ thuật | được mô tả trải nghiệm bằng ngôn ngữ người, vẫn buộc dẫn bằng chứng |
| Khuôn tiêu đề | `[chủ thể] + [chỉ số] + [hướng/mức CÓ SỐ] + [kỳ/phạm vi]`, 6–14 từ | vẫn là mệnh đề kết luận; được dùng lời người dùng làm bằng chứng |
| Ngôi | không ngôi — cấm "chúng ta / chúng tôi / bạn / mình" | nói **về** "người dùng"; vẫn cấm gọi "bạn" |

**Không có bản lai.** Báo cáo UA có một chương về hành vi người dùng → **chương đó** viết giọng diễn
giải, còn cả file vẫn khai `nghiep-vu` và mọi tiêu đề chỉ số vẫn theo nghiệp vụ. Không chắc thuộc
nhóm nào → `nghiep-vu`.

#### Bảy thủ pháp CẤM ở thanh ghi nghiệp vụ

Cổng `S9` của `scripts/visual_lint.py` đo các thủ pháp này trên hero statement, tiêu đề chương và
tiêu đề chart; FAIL là chặn.

| # | Thủ pháp | ❌ Đã viết | ✅ Viết lại |
|---|---|---|---|
| 1 | **Nhân cách hoá** — máy móc/chỉ số không "chọn", "muốn", "quyết định", "hiểu" | "Máy đã chọn iPad thay cho chúng ta" | "Từ T5/2026, phân phối UAC dồn 79% install sang iPad" |
| 2 | **Biến chỉ số thành hành động kịch tính của thương hiệu** | "Sản phẩm X đang mua iPad Mỹ, rồi mất 6 trên 10 người ngay ngày đầu" | "UAC Mỹ: 79% install là iPad; 69% rời app trong ngày đầu (T9/2026)" |
| 3 | **Từ vựng cảm xúc / báo động / thắng-thua** — thắng, thua, đốt tiền, chảy máu, rơi tự do, lao dốc, báo động, thảm hoạ, ngoạn mục, âm thầm, trớ trêu | "Sản phẩm X chưa thắng Đối thủ Y ở một ô nào" | "Sản phẩm X xếp sau Đối thủ Y ở toàn bộ 97 từ khoá cùng có mặt" |
| 4 | **Cường điệu & lượng từ mơ hồ** — "gần như không ai", "chẳng ai", "hầu như không" | "Sản phẩm X thắng ở những câu tìm gần như không ai gõ" | "49/53 vị trí Top 10 nằm ở từ khoá có lượt tìm dưới 100/tháng" |
| 5 | **Số viết bằng chữ để lấy nhịp văn** — số là chữ số + đơn vị, luôn luôn | "Một trăm người cài, bốn người ở lại" · "rẻ gấp ba, giữ chân gấp đôi" | "Giữ chân D7 = 4% (n=2.480)" · "CPI thấp hơn 68%; giữ chân D7 cao hơn 2,1 lần" |
| 6 | **Câu cụt, vế treo, nhịp kể nhiều hồi** — tiêu đề chương không phải lời dẫn truyện | "Và đang xấu dần theo từng tháng" · "Thị trường duy nhất đó lại giữ chân kém nhất" | "Tỉ lệ rời app ngày đầu của iPad: 50% (T5) → 69% (T9)" · "Mỹ: giữ chân D7 thấp thứ 4 trong 35 thị trường" |
| 7 | **Tỉ lệ kể theo lối truyện** — "6 trên 10 người", "cứ 100 người thì 4" | "Cứ 100 người cài, chỉ 4 người còn mở app sau một tuần" | "Giữ chân D7 = 4,0% (n=2.480)" |

**Đừng sửa quá tay.** Nghiệp vụ nghĩa là **bỏ kịch tính, GIỮ kết luận** — không phải quay về đặt tên
biến. "Retention theo thị trường" vẫn FAIL (S2b). Một tiêu đề đạt cả hai cổng luôn có **chủ thể +
con số + hướng**: *"Mỹ: giữ chân D7 4,0%, thấp thứ 4 trong 35 thị trường (T9/2026)"*.

Luật này áp cho **mọi chữ trên trang** — hero, chương, tiêu đề chart, phụ đề, chú thích, khối "việc
cần quyết" — không riêng tiêu đề. Cổng máy chỉ với tới được tiêu đề; phần còn lại là trách nhiệm ở
Lớp 0 và Lớp 2.

---

Chốt 6 thứ, ghi ra trong chat:

0. **VẼ CÁI CẦN QUYẾT, KHÔNG VẼ CHỈ SỐ THÔ.** Với **mỗi** chart: viết câu hỏi quyết định của người xem (một câu, có động từ) → chọn **một biến đổi** trong [`chart-transformations.md`](references/chart-transformations.md) → ghi tên biến đổi vào design plan. `Show the data` gần như luôn là câu trả lời tệ nhất; vẽ đúng số thô = đẩy hết việc suy luận sang người xem. Không biến đổi nào khớp → phải viết lý do cụ thể hơn "cho đơn giản".

1. **Direction hay Discovery** — người xem hỏi "đi hướng nào?" (Editorial/Overview) hay "số chính xác của X là bao nhiêu?" (Deep Dive). Chọn một, **cấm làm bản lai**: tiêu đề, mã hoá, mật độ nhãn, ghi chú phương pháp đều khác nhau theo lựa chọn này.
2. **Power title cho từng chart** — câu khẳng định 6–12 từ nói KẾT LUẬN, không nói tên chỉ số. "Reach theo tháng" → sai. "Reach rơi một nửa từ T5, do tắt 2 pillar chính" → đúng. Phụ đề nói đo gì / so với gì / đơn vị / kỳ.
3. **Tiêu đề ngược** — viết ra tiêu đề trái ngược với hero statement, kiểm data có đỡ được nó không. Đỡ được → tiêu đề gốc là *lựa chọn khung*, không phải *phát hiện* → đổi sang trung tính hoặc show cả hai mặt.
4. **Lý do mốc bắt đầu** — vì sao chart bắt đầu ở đúng ngày đó. "Vì nhìn gọn hơn" và "vì data có từ đó" **bị loại**. Điểm đầu chuỗi không được là ngày dị biệt (kiểm `scripts/anomaly_scan.py`).
5. **Với mọi cú giảm sắp gọi là "vấn đề": loại 7 khả năng** trước — mùa vụ · nhiễu tự nhiên · sự cố một lần · cả thị trường cùng giảm · nhu cầu bị kéo về trước · đổi cách đo · **data chưa đầy** (nguồn store thường trễ nhiều ngày → cắt hoặc tô nhạt ngày chưa chốt). Chưa loại hết mà đã viết "sụt/mất đà/báo động" là chạy trước data.

---

## Visual Language Contract (BẮT BUỘC)

### Typography System (8-step scale)

| Token | Size | Weight | Line-height | Tracking | Dùng cho |
|-------|------|--------|-------------|----------|----------|
| `display` | `clamp(72px, 9vw, 128px)` | 700-800 | 0.95 | -0.04em | Hero statement — **DUY NHẤT 1 per page** |
| `h1` | `clamp(48px, 5.5vw, 72px)` | 700 | 1.02 | -0.03em | Section opener / anchor headline |
| `h2` | `clamp(28px, 3vw, 40px)` | 600 | 1.12 | -0.02em | Sub-section |
| `h3` | `clamp(20px, 1.8vw, 24px)` | 600 | 1.3 | -0.01em | Chart title, inline emphasis |
| `body-lg` | `19-20px` | 400 | 1.6 | 0 | Prose chính (lead paragraph) |
| `body` | `16-17px` | 400 | 1.55 | 0 | Phụ trợ |
| `caption` | `13-14px` | 500 | 1.45 | 0.02em | Axis, footnote, eyebrow, metadata |
| `mono-data` | `14-16px` | 500 | 1.2 | 0 | Số trong bảng, KPI value, axis numbers |

**Font pairing:** 1 display/body font + 1 mono font (**bắt buộc có mono cho số**). Tối đa 2 font-family imports. Chọn theo chủ thể ở lượt 1, không theo brand. Weight chỉ dùng 400/500/700/800 — không trộn 300-600.

**Cấm:** Poppins, Roboto, Open Sans, Lato, Oswald.

### Color Discipline

- **1 accent** derive từ chủ thể + **1 positive** (green semantic) + **1 negative** (red semantic). Hết. Neutral ramp 12 stop theo family.
- Accent dùng **≤5% pixel**: số chương, span nhấn trong hero, line chart chính, link hover, progress bar. Không tô card, không tô background.
- Accent trên nền tối phải **lighten đủ tương phản** (kiểm bằng APCA, hoặc WCAG AA nếu không có công cụ). Ví dụ hue xanh đậm `#1B63C8` → `#4D9BFF` cho family Ink.
- **Multi-series chart: 1 hue × 4 mức opacity/lightness** (100% / 60% / 30% / 15%), KHÔNG 4 hue khác nhau.
- Semantic color chỉ cho **số và icon**, không tô nền.
- Không dựa vào màu một mình để phân biệt series → luôn kèm inline label hoặc pattern (người mù màu phải đọc được).
- Ambient glow (chỉ family Ink, optional): `radial-gradient` ≤8% opacity sau hero. Không full-screen gradient.

### Layout System

Spacing scale (nhân với núm Density):

| Token | Value (density 1) | Dùng cho |
|-------|------|----------|
| `--space-xs` | 6px | Gap trong group chip/tag |
| `--space-sm` | 12px | Gap giữa label/value |
| `--space-md` | 24px | Gap intra-section, padding card |
| `--space-lg` | 48px | Gap giữa paragraph → chart |
| `--space-xl` | 72px | Section padding, chapter opener |
| `--space-2xl` | 96px | Section-to-section, hero bottom |

Whitespace rhythm "chắc" không "thưa". Reference: Vercel (tight), Linear /method (medium-tight).

**Grid:** prose container `max-width: 640px` · break-out chart `max-width: 1120px` · full-bleed hero nằm trong page-grid column (không `100vw`) · section spacing 72-96px · intra-section 24-48px.

**Master Page Grid — BẮT BUỘC grid layout, KHÔNG fixed overlay:**

```css
.page-grid {
  display: grid;
  grid-template-columns: 1fr;   /* mobile: 1 col */
  max-width: 1440px;
  margin: 0 auto;
  padding: 0 24px;
}
@media (min-width: 1200px) {
  .page-grid { grid-template-columns: 200px 1fr; gap: 48px; padding: 0 40px; }
  .toc-col { display: block; }
  .toc { position: sticky; top: 120px; }   /* sticky INSIDE column */
}
.toc-col { display: none; }
```

**Cấm** `position: fixed; left: 32px` cho TOC/sidebar — overlap content ở mọi viewport. Breakpoint ≥1200px để laptop 13" vẫn thấy TOC.

**Hero Section — cấu trúc bắt buộc:**

```
[Eyebrow — "REPORT · CONTEXT · DATE", caption size, tracking +0.08em, uppercase]

[HERO STATEMENT — 1 câu 8-14 từ, display size, max-width 900px]

[Hero lead caption — 1-2 dòng body-lg, max-width 600px]

[Hero figure — con số quan trọng nhất, display size, màu accent, + delta chip mono]
[Hero figure caption — caption size]

[Vertical space 120px × density]
```

Không logo, không wordmark (nội bộ). Metadata (Report Date, Period, Source, Analyst, Requested by) → **footer** dạng definition list hairline, không phải table đầu trang.

### Chữ trên trang — ĐỘ DÀI LÀ MỘT QUYẾT ĐỊNH THIẾT KẾ (có cổng đo)

Skill này vốn đã khai "Hero lead caption — 1–2 dòng" và cột chữ ≤42em, nhưng **không có gì ĐO** nên
luật thua thói quen viết: báo cáo danh mục UA giao 23/08/2026 sạch mọi phép lint, đủ chú giải, đủ
mẫu số — và phản hồi đầu tiên của người đọc là *"viết thành đoạn văn nên rất khó đọc"*. Nguyên nhân:
một đoạn 6 câu với 8 con số ở hero, mỗi việc cần quyết là một đoạn 4–6 câu. Từ 24/08/2026:

- **Trần độ dài, không phải gợi ý.** `scripts/visual_lint.py` phép **P1** đo chữ trần của từng `<p>`
  và `<li>`: **WARN >520 ký tự, FAIL >900**. Đoạn dài không phải "chữ nhiều", nó là **lỗi trình
  bày** — người đọc phải dò từng câu mới tìm ra số.
- **Số ra khỏi câu.** Trên 3 con số trong một đoạn → tách thành **dải số chốt** (mỗi ô: một con số
  cỡ lớn mono + một mệnh đề nhãn). Phép so **nhiều chiều** (hai năm × nhiều nhóm) → **bảng nhỏ**,
  đừng viết thành câu; mắt tự ghép cặp trong bảng, không tự ghép trong câu.
- **Khối "việc cần quyết" là ô có nhãn, không phải văn xuôi.** Bốn phần rời nhau: *điều đã đo* ·
  *số làm bằng chứng* · *phải quyết cái gì* · *cách biết là đúng*. Trộn cả bốn vào một đoạn thì
  người duyệt không tách được "đã đo" với "phải quyết" — đúng hai thứ họ cần.
- **Danh sách cảnh báo/giới hạn có NHÃN đứng đầu** (in đậm, ≤80 ký tự) rồi mới đến phần giải thích:
  người đọc quét nhãn, chỉ đọc kỹ dòng liên quan tới việc mình đang quyết.
- Với báo cáo **định kỳ**, những luật này phải nằm ở **cổng của bộ dựng** (khuôn trong code, chữ
  trong sổ ghi chú của kỳ) — không thì kỳ sau lại lùi về đoạn văn. Ví dụ đang chạy:
  `gate.check_readable` của `scripts/ua_portfolio/`.

### Section Structure (editorial anchor)

**Cấm** `<div class="section-label">Section 1</div>`. **Dùng:**

```html
<section class="chapter" id="ch-01">
  <div class="chapter-anchor">
    <span class="chapter-number">01</span>
    <span class="chapter-em-dash">—</span>
    <h2 class="chapter-title">Reach is empty</h2>
  </div>
  <p class="chapter-lead">[1 câu tổng kết chapter, body-lg]</p>
  [prose + inline chart + break-out chart]
</section>
```

Chapter number 2 chữ số mono. Em-dash thật `—` (U+2014), không phải hyphen.

---

## Chọn loại chart theo CÂU HỎI (không chọn theo thói quen)

| Câu hỏi data đang trả lời | Chart đúng | Cấm |
|---|---|---|
| So sánh mức giữa ≤8 hạng mục | Bar **ngang**, sort theo giá trị | Sort theo alphabet; bar dọc khi nhãn dài |
| Thay đổi theo thời gian | Line (nhiều series → 1 hue × opacity) | Bar cho chuỗi thời gian dài |
| Cơ cấu/tỉ trọng biến động theo thời gian | 100% stacked area hoặc stacked bar | Nhiều pie cạnh nhau theo tháng |
| Tỉ trọng 1 thời điểm, ≤5 phần, tổng = 100% | Doughnut được | Doughnut > 5 phần → bar ngang |
| Phân bố | Histogram hoặc strip plot | Chỉ show trung bình |
| Tương quan 2 chỉ số | Scatter + đường xu hướng, ghi rõ `n` | Suy nhân quả từ scatter |
| Cái gì đóng góp vào biến động | Waterfall | Bar tổng rồi để người xem tự trừ |
| Trước/sau trên nhiều hạng mục | Slope chart hoặc dumbbell | 2 bar group cạnh nhau |
| Thứ bậc/tỉ trọng lồng nhau | Treemap (≤12 ô) | Sunburst nhiều lớp |
| **> 4 series cùng loại** | **Small multiples** — lưới chart nhỏ, **dùng chung một thang**, các series khác vẽ mờ xám làm nền trong từng ô, sort theo giá trị | Nhồi 7 đường vào 1 chart; mỗi ô một thang riêng |
| Cần tra số chính xác, ít hàng, nhiều đơn vị khác nhau | **Bảng** (+ sparkline cho hướng, kèm cột số cho độ lớn) | Bịa một trục để vẽ cho có chart |
| **Trung bình của một tập có phân tán** | **Box plot / beeswarm / ECDF / density** — chọn theo câu hỏi (xem [`chart-transformations.md`](references/chart-transformations.md) §11–14) | Vẽ 4 cột trung bình rồi thôi — bốn nhóm trung bình y hệt nhau vẫn có thể phân bố hoàn toàn khác |
| Có đạt mục tiêu không | **Bullet chart** (thanh thực tế + dải ngưỡng + vạch mục tiêu) | Cột trơ rồi để người xem tự nhớ mục tiêu |
| Vượt/thiếu bao nhiêu so với kế hoạch | **Show the excess** — cột xám + đường ngưỡng có nhãn, CHỈ phần vượt tô màu và ghi số | Vẽ cột tổng, để người xem tự trừ |
| Ai lên ai xuống giữa 2 kỳ | **Slope chart** — nhãn tên + số ở cả hai đầu | Bar group 2 kỳ |
| Ai đang dẫn đầu, đổi ngôi lúc nào | **Show the leaders** — mỗi thời kỳ chỉ tô đường dẫn đầu, biên thời kỳ là đường dọc có nhãn | Ba đường chồng nhau để người xem tự dò điểm giao |
| Dữ liệu có phần dự báo | **Fan chart** — dải khoảng tin cậy 2 lớp quanh đường dự báo | Đường nét gãy trơ trọi (vẽ dự báo như thể chắc chắn) |
| Scatter chồng chấm thành cục đen | **Hexbin / 2D density** | Giữ nguyên scatter overplot |
| Danh sách đuôi dài (>8 hạng mục) | **Top N + cột `Khác` màu xám** | Vẽ hết 20 cột trong đó 14 cột bé xíu |
| Chuỗi vượt một ngưỡng quan trọng | **Show the point** — xám phần trước, tô màu + mũi nhọn phần sau khi vượt | Một đường một màu suốt |

**Data integrity — vi phạm là FAIL, không phải góp ý** (7 kỹ thuật bóp méo đầy đủ ở [`references/data-storytelling.md`](references/data-storytelling.md) §9):

- Bar và area: **trục giá trị bắt đầu từ 0**. Line được cắt trục nhưng phải ghi rõ trong caption.
- **Không dual-axis.** Cần so 2 đơn vị → tách 2 chart, hoặc index hoá cả hai về 100 tại kỳ gốc.
- Phần trăm và số tuyệt đối không chung một trục.
- **Mọi số trong một chart so sánh phải được đo cùng một cách.** Các nguồn số trong repo có định nghĩa khác nhau — trộn chúng vào một chart so sánh là bóp méo dù chart vẽ đúng. Trước mỗi chart so sánh, hỏi: *hai số này có so được với nhau không?*
- Gridline phải **khoảng đều** (hoặc bỏ hẳn) — khoảng lệch làm tỉ lệ sai.
- **Trục không được kéo quá cao.** Trục lên 800 khi data nằm 100–135 làm mức tăng 35% trông phẳng lì — đây là mặt ngược của lỗi cắt trục, và cũng là bóp méo. Trục khít với biên độ thật; bar/area vẫn phải từ 0.
- **Không cắt lấy khúc đẹp.** Chỉ vẽ 6 kỳ cuối đang lên của một chuỗi đã xuống nhiều năm = bóp méo. Vẽ cả chuỗi rồi **tô nền vùng đang nói**.
- **Không bỏ bớt hạng mục** khỏi bộ so sánh. Buộc phải lược thì vẽ **cột bóng gạch chéo** để người xem biết có thứ bị lược.
- Small multiples **dùng chung thang y**; mỗi ô một thang là bẫy đã bắt cả những bản viz tốt.
- So sánh liền kỳ phải **normalize độ dài kỳ** (T3 31 ngày vs T2 28 ngày → daily avg) và ghi methodology trong caption.
- `n < 30` → ghi `n` cạnh chart; không vẽ % từ mẫu nhỏ mà không cảnh báo.
- Không mã hoá giá trị bằng diện tích (bubble) nếu không có legend kích thước.
- Số đã derive (CPI, Me/Re, CR) trong chart phải tính lại từ raw, lệch >2% so với bảng gốc thì dừng.
- **Ngày chưa chốt số** (nguồn còn trễ) → cắt khỏi chuỗi, hoặc tô nhạt + ghi "chưa đủ ngày". Không để nó tạo ra một cái dốc giả ở cuối đường.

**Tín nhiệm — mỗi chart phải trả lời được ngay tại chỗ:** nguồn (link tương đối) · đơn vị trên trục · kỳ chính xác kèm "số đến ngày X" · `n` khi vẽ tỉ lệ · công thức cho chỉ số derive · **chính tả nhãn** (sai chính tả mất lòng tin nhanh hơn sai số, vì ai cũng thấy).

### Chart Styling Contract

**Cấm Chart.js defaults.** Override tất cả:

```javascript
const editorialChartDefaults = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },        // Cấm legend box — dùng inline label
    tooltip: {
      backgroundColor: '#0A0A0A',
      titleFont: { family: 'Geist Mono', size: 12 },
      bodyFont:  { family: 'Geist Mono', size: 13 },
      padding: 12, cornerRadius: 4, displayColors: false
    }
  },
  scales: {
    x: {
      grid: { display: false },
      border: { color: 'var(--hairline)' },
      ticks: { font: { family: 'Geist Mono', size: 11, weight: 500 }, color: 'var(--n500)' }
    },
    y: {
      grid: { display: false },
      border: { display: false },
      ticks: { font: { family: 'Geist Mono', size: 11, weight: 500 }, color: 'var(--n500)' }
    }
  }
};
```

- **Tiêu đề chart = power title** (§Bước 2): câu khẳng định 6–12 từ nói kết luận, `h3` size. Ngay dưới là phụ đề caption size: đo gì / so với gì / đơn vị / kỳ. Tiêu đề chỉ có tên chỉ số ("Reach theo tháng") = FAIL.
- **Dẫn mắt:** xám hoá mọi series trừ series đang nói, tô màu accent đúng một cái. Bảy đường cùng màu = không đường nào quan trọng.
- **Dữ liệu thô mờ, đường tổng hợp đậm:** điểm raw giữ ở opacity thấp (bằng chứng vẫn còn), đường trung bình/xu hướng chiếm ưu thế thị giác. Hạ bằng chứng xuống, không xoá.
- **Line:** width 2-2.5px, cap/join `round`; point radius 0, hover 5 với border 2px; fill opacity 0.04-0.08 (không 0.3+); **inline label cuối line** cách 8px, màu match line.
- **Đường tham chiếu phải được gán nghĩa ngay trên chart** — ghi "trung bình 12 tháng", "ngưỡng hoà vốn", không để trơ một mốc số.
- **Trục bỏ phép tính trong đầu** — nếu ý nghĩa là "trước/sau một mốc", ghi thẳng "3 tháng trước khi tăng giá / 3 tháng sau", đừng để số âm.
- **Annotation:** text + leader line 1px đến data point, caption size. Đặt **ngay tại đoạn đường xảy ra chuyện** (đoạn lên có chú thích vì sao lên, đoạn rơi có chú thích vì sao rơi), không dồn xuống caption xa. Nội dung phải nói **nguyên nhân hoặc hệ quả**, không nhắc lại con số đã có trên trục. Tối đa 2/chart. Không dùng annotation plugin default circles. Tiêu chuẩn đạt: *người không biết đọc scatter vẫn nắm được câu chuyện chỉ nhờ tiêu đề + chú thích*.
- **Gridline:** mặc định bỏ cả x và y. *Ngoại lệ:* chart phân bố/độ phân tán (beeswarm, strip, scatter dày) giữ gridline **opacity thấp** — bỏ hẳn làm mất mốc đọc; nhãn trục có thể đặt trên đầu gridline để tiết kiệm bề ngang cho màn nhỏ.
- **Legend:** mặc định tắt, dùng inline label. *Ngoại lệ:* khi màu mang nghĩa hai chiều (xanh = tốt cho bên này / đỏ = tốt cho bên kia) thì cần key — đặt **ngay dưới tiêu đề**, để người xem biết luật mã hoá TRƯỚC khi mắt tới các điểm dữ liệu.
- **Số:** `font-variant-numeric: tabular-nums` trên mọi số. Format `1,234` · `1.2M` / `12.5K` · `2.51%` giữ 2 decimal cho tỉ lệ.
- Chart phức tạp (annotation dày, layout lạ) → **viết SVG inline** thay vì bẻ Chart.js.

---

## Motion Vocabulary (theo núm Motion)

| Motion | Có gì |
|---|---|
| 0 | Không animation. Bỏ IntersectionObserver. Dùng cho bản in/PDF |
| 1 | Stagger reveal: grid item delay 80ms, translateY 12px→0 + opacity 0→1, 400ms |
| 2 | + Hero number count-up 0→giá trị, 1200ms, `cubic-bezier(0.22, 1, 0.36, 1)`; chart draw-in trái→phải khi vào viewport (stroke-dasharray), 800ms |
| 3 | + Sticky compressed header 56px sau hero, kèm progress bar 2px top |

**Chuyển động trang trí vs chuyển động LÀ data:** bảng trên là trang trí — tắt hết vẫn không mất thông tin. Khi thứ cần kể chính là *diễn biến theo thời gian* mà bản tĩnh không kể được (dòng chảy theo giờ, lan theo ngày) thì animation là **mã hoá dữ liệu**, nằm ngoài núm Motion. Lúc đó: nền tối giản không có gì cạnh tranh chú ý · ưu tiên mẫu hình chung hơn chính xác từng đơn vị · cho tạm dừng và tua · **luôn kèm một bản tĩnh** cho người bật giảm-chuyển-động hoặc máy yếu.

**Bắt buộc ở mọi mức > 0:**

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

Chỉ animate `transform` và `opacity`. **Không** `transition: all`. Không animate `width`/`height`/`top`/`left`/`margin`.

**Cấm:** parallax, bounce, scale 1.05 hover trên card, confetti, marquee, autoplay.

---

## Craft floor — 13 dòng phải có trong MỌI file

Nền tảng kỹ thuật, không phải thẩm mỹ. Thiếu là lỗi, không phải khẩu vị.

> **Cổng "đã kiểm" — cổng 7 [`../_shared/analysis-integrity.md`](../_shared/analysis-integrity.md):** trước khi báo xong một thay đổi có hình, phải **đo cái người đọc nhìn thấy** (khối có chiếm chỗ thật không, số render ra bao nhiêu, tooltip hiện gì), KHÔNG suy từ dấu hiệu gián tiếp (lớp/thuộc tính đã gắn, hàm đã gọi, không có lỗi console) — và kiểm ở đúng lát + đúng trạng thái người đọc sẽ mở, gồm cả sau khi họ bấm/lọc/đổi tab. Sự cố 22/08/2026: báo "đã tách 2 tab" trong khi trang thật hiện chồng cả hai khối, vì phần kiểm chỉ đọc thuộc tính chứ không đo chiều cao.

1. `<html lang="vi">`
2. `:root { color-scheme: dark; }` (hoặc `light` theo family) — nếu không, scrollbar và form control lệch tông
3. `<meta name="theme-color" content="[màu nền]">` — thanh browser khớp trang
4. `:focus-visible` ring rõ trên mọi phần tử focus được (dùng `:focus-visible`, không `:focus`)
5. Nhánh `prefers-reduced-motion` (§Motion)
6. Không `transition: all`; chỉ animate compositor-friendly property
7. `font-variant-numeric: tabular-nums` cho mọi số
8. `scroll-margin-top` cho heading có anchor (TOC nhảy mục không bị header che)
9. `@media print`: nền trắng, chữ đen, tắt motion, `break-inside: avoid` cho chart và bảng
10. `<link rel="preconnect">` tới font host + preload font chính (chống chữ nhảy)
11. Hit target ≥24px (44px trên mobile); `touch-action: manipulation` cho control
12. Toggle sáng/tối 1 nút (nội bộ mở trên nhiều máy/máy chiếu) — lưu lựa chọn vào `localStorage`
13. `<meta name="report-register" content="nghiep-vu">` — khai thanh ghi ngôn ngữ (§2.0). Thiếu dòng này thì máy soi mặc định `nghiep-vu` và báo WARN

### Forbidden CSS Recipes

| Pattern | Thay bằng |
|---------|-----------|
| `border-radius: 16px` + `box-shadow: 0 1px 3px` | Hairline `border: 1px solid var(--hairline)`, radius 4-6px nếu cần |
| `background: linear-gradient(...)` trên card | Background solid; hierarchy bằng typography/space |
| `text-align: center` trên KPI/stat | Luôn `left`: number trên, label dưới |
| `text-transform: uppercase` cho label >20 ký tự | Uppercase chỉ cho eyebrow ≤4 từ |
| `border-left: Xpx solid` callout stripe | Hairline top/bottom, hoặc không border |
| `background: var(--accent-tint-50)` | Nền giữ nguyên; accent dùng ở text/border |
| `.kpi-card { padding; border; shadow; hover:translate }` trong grid 4 cột | KPI Row hairline (§Overview) |

**Cấm trong text/comment:** `Section 1/2/N` (dùng `01 — [title]`) · nhãn viết tắt cứng "Total"/"Avg"/"Sum" (dùng "Total reach", "Average ER") · emoji trong heading · `...` ba dấu chấm (dùng `…`).

---

## Nghiệm thu — 4 lớp, không bỏ lớp nào

### Lớp 0 — Checklist kể chuyện

Chạy checklist rút gọn ở cuối [`references/data-storytelling.md`](references/data-storytelling.md): 4 nhóm (Câu chuyện · Thị giác dẫn hướng · Trung thực · Tín nhiệm). Đây là lớp **duy nhất** bắt được lỗi "chart đẹp nhưng nói sai" — máy không soi hộ được.

Thêm 3 câu chốt của Bước 2:
- Mỗi chart đã áp **một biến đổi** trong [`chart-transformations.md`](references/chart-transformations.md) chưa, hay vẫn đang `Show the data`?
- Mỗi KPI đã mang **ít nhất một so sánh** chưa (so mục tiêu / so kỳ trước / vạch target)?
- **Thanh ghi** (§2.0): đọc lại toàn bộ chữ trên trang — hero, chương, tiêu đề chart, phụ đề, chú thích, khối "việc cần quyết" — còn câu nào dính 1 trong 7 thủ pháp văn vẻ không? Cổng máy chỉ soi tiêu đề, phần chữ còn lại chỉ có lớp này bắt được.

### Lớp 1 — Máy soi code

```
python scripts/visual_lint.py --html <file.html>
```

Trả về danh sách FAIL/WARN theo mã. **Nhóm G — craft:** G1 font · G2 màu · G3 nền/color-scheme · G5 nhãn section · G6 KPI grid · G7 TOC · G8 motion + reduced-motion · G9 chart + trục + tabular-nums · G10 a11y · G11 ellipsis · G12 print · G13 CSS recipe · G14 hiệu năng · G15 heading. **Nhóm S — kể chuyện:** S1 chart có tiêu đề · S2 power title (≥5 từ) · S2b tiêu đề nói kết luận không nói cách cắt data · S3 phụ đề · S4 trích nguồn · S5 mốc "số đến ngày X" · S6 cỡ mẫu `n=` · S7 dẫn mắt (số màu đường) · S8 small multiples chung thang · **S9 thanh ghi ngôn ngữ** (S9a ngôi nhân xưng · S9b số viết bằng chữ · S9c từ vựng cảm xúc / nhân cách hoá · S9d câu cụt mở đầu bằng liên từ · S9e tỉ lệ kể theo lối truyện · S9f tiêu đề chart không có con số).

**0 FAIL mới đi tiếp.** WARN thì hoặc sửa, hoặc ghi lý do giữ. Lưu ý: nhóm S dựa vào class `chart-title` / `chart-sub` — dùng đúng tên class này để máy soi được.

### Lớp 2 — Nhìn bằng mắt (bắt buộc, không thay bằng grep)

```
python scripts/visual_lint.py --html <file.html> --shots <dir>
```

Sinh 3 ảnh full-page (1440 / 1024 / 390) **+ các lát cao 1400px ở khổ 1440, tỉ lệ gốc**. Trước khi chụp, script tự cuộn hết trang để reveal-on-scroll kịp bắn rồi ép `opacity:1` — nếu không, mọi section dưới màn hình đầu chụp ra **băng trống**, trông y như lỗi layout (sự cố 07/08/2026).

**Soi bằng các LÁT, không soi ảnh full-page.** Ảnh full-page của trang dài bị thu nhỏ 4–8 lần khi xem; với nền tối thì mọi thứ nhoè thành đen và em sẽ báo sai. Ảnh full-page chỉ để nhìn nhịp tổng thể và đưa vào art-director Gate.

Mở các lát bằng Read rồi tự trả lời 8 câu:

1. Ở khổ 1440 thu nhỏ, mắt có **đúng 1 điểm neo** không, hay bị chia đều?
2. Chữ có chỗ nào tràn, ngắt dòng xấu, hoặc mồ côi 1 từ cuối đoạn?
3. Ở khổ 390, chart nào **không còn đọc được**? (đổi loại chart hoặc cho scroll ngang trong khung riêng)
4. Có khoảng trắng nào "rơi" — trống mà không có nhịp?
5. Thứ tự nhìn thấy có khớp thứ tự quan trọng của nội dung?
6. Có khối nào trông như **template admin**? (card bo tròn + shadow + tô nền nhạt)
7. Che tiêu đề đi — nhìn riêng chart, có **tự đọc ra được** kết luận mà tiêu đề đang nói không? Không ra được thì tiêu đề đang gánh hộ chart.
8. Trong mỗi chart, mắt có bị **chia đều cho nhiều series** không? (dấu hiệu chưa xám hoá phần còn lại)

Câu nào "có vấn đề" → sửa rồi chụp lại. Không tự tha.

### Lớp 3 — art-director Gate

Gọi `art-director` chế độ Gate trên ảnh 1440 (đo bằng `scripts/analyze_image_palette.py`: harmony, garish, ΔE palette, extension accent, tương phản). FAIL/REVISE → sửa rồi re-gate. Đây là **lớp duy nhất còn lại** sau khi bỏ brand gate, nên không được bỏ.

Xong 4 lớp mới giao. Test cuối: *"Đặt cạnh một trang của Linear/Stripe, người ta có nhận ra cái nào là dashboard không?"* — nếu nhận ra ngay thì chưa xong.

---

## 3 Cấp độ báo cáo

### Editorial (DEFAULT) — chế độ **Direction**

Cho leadership, cần impact, storytelling-driven. Chart : prose = **30 : 70**. Power title cho mọi chart · một mẫu hình chung, hạng mục lẻ là phụ · chỉ nhãn số ở điểm có ý nghĩa · ghi chú phương pháp ngắn ở footer.

```
┌─────────────────────────────────────────┐
│ [EYEBROW]                               │
│ HERO STATEMENT  (display 96-120px)      │
│ Lead caption (body-lg)                  │
│ [Hero figure]  12.2M  ↓ -47% vs Q3      │
│ [space 128px]                           │
├─────────────────────────────────────────┤
│ 01 — Chapter title                      │
│ Chapter lead                            │
│ [prose 640px] [inline chart 640px]      │
│ [break-out chart 1120px — optional]     │
├─────────────────────────────────────────┤
│ 02 — ...                                │
└─────────────────────────────────────────┘
```

### Overview — chế độ **Direction**

Recurring review, scan nhanh. Vẫn power title, nhưng ngắn hơn; mỗi chart 1 câu caption chốt.

```
┌─────────────────────────────────────────┐
│ [EYEBROW]  HERO STATEMENT (h1 size)     │
├─────────────────────────────────────────┤
│ KPI ROW (hairline)                      │
│ 505      12.2M      2.51%      <10%     │
│ Posts    Reach      Avg ER     Growth   │
├─────────────────────────────────────────┤
│ 01 — Trend    [chart break-out] + caption│
│ 02 — By pillar [chart] + caption        │
└─────────────────────────────────────────┘
```

KPI Row pattern (thay cho 4-card grid):

```html
<div class="kpi-row">
  <div class="kpi-item">
    <span class="kpi-value">12.2M</span>
    <span class="kpi-label">Total reach</span>
    <span class="kpi-delta neg">↓ 47%</span>
  </div>
  <div class="kpi-divider"></div>
  <div class="kpi-item">…</div>
</div>
```

KPI item: `text-align: left`, value mono 36-48px weight 600, label caption size.

**Ba luật KPI/dashboard (BẮT BUỘC — chi tiết [`chart-transformations.md`](references/chart-transformations.md) §B):**

1. **Mỗi KPI phải mang ít nhất MỘT so sánh** — `82% của mục tiêu` · `▲18% so với cùng kỳ năm trước` · cột bóng xám kỳ trước phía sau · vạch mục tiêu trên thanh bullet · đường mục tiêu nét gãy có nhãn trên sparkline. **Con số trơ không nói được tốt hay xấu → tile vô dụng.**
2. **Gom theo quan hệ, không dàn đều.** ≥6 tile thì phải chia thành **vùng có tên** (vd `Doanh thu` / `Người dùng` / `Hiệu năng`), mỗi vùng một tile lớn dẫn đầu. Lưới 3×3 đều nhau nói với người xem rằng chín thứ này quan trọng như nhau và không liên quan gì nhau — cả hai đều sai.
3. **Một hero + phụ trợ, cắt tile vanity.** Trước khi giữ một tile, hỏi *ai sẽ làm gì khác đi vì con số này?* Không trả lời được → cắt.

### Deep Dive — chế độ **Discovery**

Overview + tabs dimension + data table sortable. Tab style: **underline tab active** (Stripe), không pill rounded. Bảng > 200 dòng → `content-visibility: auto` hoặc virtualize.

Khác Direction ở bản chất, không chỉ ở layout: tiêu đề chart **mô tả** (đo gì trên tập nào) thay vì nói kết luận · **từng điểm phải đọc được và trích dẫn được** · số đầy đủ + bảng đi kèm · **ghi chú phương pháp đặt ngay cạnh chart** chứ không ở footer · màu dùng để phân biệt hạng mục, không dùng để dẫn mắt về một chỗ.

**Bốn mẫu tương tác được dùng ở cấp này** (chi tiết [`chart-transformations.md`](references/chart-transformations.md) §C): range brush (dải tổng quan + kéo khung chọn khoảng) · hover reveal (trỏ vào điểm hiện chi tiết) · drag to summarize (khoanh vùng scatter → thống kê nhóm vừa khoanh) · time slider (kéo thời gian, chấm di chuyển).

**Luật kèm theo:** mọi tương tác phải có **bản tĩnh mặc định đọc được**. Người mở bằng máy yếu, người bật giảm-chuyển-động, người xuất PDF vẫn phải nắm câu chuyện mà không cần chạm chuột. Tương tác là *thêm*, không phải *điều kiện* để hiểu.

---

## References — xem 1 trong 8 trước khi code

- **linear.app/method** — typography-led minimalism, motion discipline
- **vercel.com/home** — Bento grid, dark-mode first
- **stripe.com/sessions** / Stripe Press — editorial + data
- **nytimes.com/interactive** (Upshot) — editorial chart + typographic annotation
- **pudding.cool** — scroll-driven storytelling
- **apple.com/environment** — hero statement + whitespace
- **rauno.me/craft** — craft-level grid + motion
- **bentogrids.com** — variable card size

---

## Source attribution

**KHÔNG** đặt metadata table đầu trang. Thay bằng:

- **Hairline tag chips** cạnh hero (≤3): `[VN · Facebook · Q1/2026]`
- **Footer definition list**: Report Date, Period, Source (link tương đối clickable), Analyst, Requested by
- Chart footnote inline: `Source: <tên file>.csv`, hover underline

```html
<a class="source-link" href="Raw%20Data/Social%20Data/Audited/audit_facebook_vn.csv">
  audit_facebook_vn.csv
</a>
```

## Lưu file

`Reports/Visual/[country]_visual_[platform]_[YYYYMM]_[level]_[period].html`

Ví dụ: `vn_visual_facebook_202604_editorial_2025-2026Q1.html`

---

## Kết hợp với skill khác

- **Analyst skills** (social-media-specialist, performance-leader, …) → visualizer nhận report + data → dựng editorial dashboard
- **em-thu-ky** → visualizer đọc KB lấy context cho narrative
- **art-director** → Gate thẩm mỹ trên ảnh 1440 (Lớp 3). Gọi **trực tiếp**, không qua brand gate
- **dataviz** (skill built-in) → khi cần luật chọn palette/loại chart chi tiết hơn bảng trên
- **the-evil** → `.claude/skills/the-evil/references/domain-checklist-data-visualization.md` khi bản visual chứa claim nhân quả. Phản biện nên soi thêm [`references/data-storytelling.md`](references/data-storytelling.md) §9 (7 kỹ thuật bóp méo) và §2 (test tiêu đề ngược)
- **brand-auditor** → **KHÔNG gọi.** Output nội bộ, không cần brand compliance

## AskUserQuestion — khi nào

- **Không** hỏi tên người yêu cầu (đã có session identity)
- **Không** hỏi brand guideline (đã bỏ khỏi luồng)
- Hỏi khi: scope không rõ visualize cái gì · data có ≥2 story chính ngang nhau · cần bản để in/gửi PDF (đổi family + motion = 0)

---

## Changelog

**v7 (18/09/2026)** — Thêm tầng **THANH GHI NGÔN NGỮ**. v4 lo chart *nói gì*, v7 lo chart *nói bằng giọng nào*. Nguồn: phản hồi Leader MKT - LuongTD trên báo cáo Sản phẩm X T9/2026 — "ngôn từ quá văn vẻ, không phải văn phong báo cáo":

1. **Bước 2 có §2.0 mới — nghiệp vụ là MẶC ĐỊNH, diễn giải phải đủ điều kiện.** Ngôn ngữ cảm xúc/văn vẻ chỉ được dùng khi chủ thể báo cáo là NGƯỜI DÙNG (research hành vi, persona, insight, voice-of-customer). Mọi báo cáo chỉ số (UA/ASO/Paid/Performance/doanh thu/tuần/tháng/danh mục) dùng giọng nghiệp vụ. Không có bản lai.
2. **Bảy thủ pháp cấm ở giọng nghiệp vụ**, mỗi cái kèm câu thật đã viết và câu viết lại: nhân cách hoá · biến chỉ số thành hành động kịch tính của thương hiệu · từ vựng cảm xúc/thắng-thua · cường điệu + lượng từ mơ hồ · số viết bằng chữ · câu cụt/vế treo · tỉ lệ kể theo lối truyện.
3. **Khai thanh ghi vào file**: `<meta name="report-register" content="nghiep-vu|dien-giai">`, thêm vào Craft floor (12 → 13 dòng).
4. **Cổng máy S9** trong `scripts/visual_lint.py` (S9a ngôi nhân xưng · S9b số viết bằng chữ · S9c từ vựng cảm xúc + nhân cách hoá · S9d câu cụt mở đầu bằng liên từ · S9e tỉ lệ kể theo lối truyện · S9f tiêu đề chart không có con số). Khai `dien-giai` thì S9c/S9d/S9e/S9f hạ xuống WARN hoặc bỏ qua; S9a/S9b giữ FAIL ở cả hai thanh ghi.
5. **Ranh giới chống sửa quá tay:** nghiệp vụ = bỏ kịch tính, GIỮ kết luận. Tiêu đề chỉ nêu tên chỉ số vẫn FAIL S2b như cũ.
6. Lớp 0 thêm câu chốt thanh ghi cho phần chữ máy không với tới (phụ đề, chú thích, khối "việc cần quyết").

**v6 (07/08/2026)** — Hoàn tất khai thác nguồn: tải 15 carousel, **đọc hết 74 slide** (v5 chỉ đọc 27). Bổ sung vào [`references/chart-transformations.md`](references/chart-transformations.md):

1. **Biến đổi 14 → 24.** Mười cái mới, ba cái đáng chú ý nhất: **Show the zone** (nền chia dải ngưỡng CÓ TÊN thay gridline trơ — dùng ngay được cho CR/retention/CPI/crash), **Show the meaning** (scatter chia bốn góc và ĐẶT TÊN nghĩa từng góc), **Show the crop context** (thumbnail định vị toàn chuỗi + vùng bị loại tô xám — cách trung thực để nhấn một đoạn mà không dính kỹ thuật bóp méo số 8).
2. Thêm: show the histograms · show the variability · diverging stacked bar cho thang đánh giá · so mục tiêu (chỉ tô cột vượt vạch) · show the difference (tô vùng chênh, đổi màu khi đổi dấu) · **show forecast vs reality** (bó dự báo + đường thực tế, mốc neo chung, nét gãy vs nét liền) · **ternary path** cho cơ cấu 3 phần cộng 100%.
3. **§A2 mới — bốn thủ pháp neo và định hướng** áp cho mọi biến đổi: index phải gán nhãn nghĩa cho mốc gốc ngay trên chart · nhãn hướng `NHIỀU HƠN ↑`/`ÍT HƠN ↓` ở hai đầu trục · màu chia đôi tại mốc neo · giải thích đơn vị mã hoá ngay trên chart (`Mỗi bong bóng là một thị trường`).
4. Enforcement: thêm Stop hook `scripts/artifact_read_audit.py` (chặn kết lượt khi còn hiện vật đã tải mà chưa đọc — chính lỗi của v5) + rule R5 trong `config/policy_rules.json` (quét công cụ repo trước khi bóc nội dung nền tảng bằng WebFetch).
5. **Sửa Lớp 2 sau khi nó tự bẫy em:** ảnh full-page của trang dài bị thu nhỏ 4–8 lần → nền tối nhoè thành đen, em đã báo sai là "lỗi layout, vùng trống lớn". Nguyên nhân thật: section reveal-on-scroll chưa bắn nên chụp ra trống. Nay `visual_lint.py --shots` tự cuộn hết trang + ép `opacity:1` trước khi chụp, và cắt **lát 1400px ở tỉ lệ gốc** — soi lát, không soi ảnh full-page. Thêm check **G16** đo băng trống lớn trong trang, dùng `checkVisibility` để tính cả opacity của tổ tiên (phép đo đầu tiên em viết chỉ soi đáy phần tử sâu nhất nên mù, vì container bọc cao bằng cả trang).

**v5 (07/08/2026)** — Thêm **grammar biến đổi chart**, sau khi tải 15 carousel và đọc trực tiếp 27 slide dạy dựng chart của @chartosaur (tháng 3–8/2026) + playbook. File mới [`references/chart-transformations.md`](references/chart-transformations.md):

1. **Bước 2 có thêm mục 0 — "vẽ cái cần quyết, không vẽ chỉ số thô".** Mỗi chart phải chọn một trong **14 biến đổi** (`Show the data → Show the focus / point / excess / performance / context / confidence / leaders / movers / each story / density`; `Show the average → box / beeswarm / ECDF / density`). `Show the data` gần như luôn là câu trả lời tệ nhất.
2. **Luật phân tán:** vẽ trung bình của tập có phân tán mà không kèm phân tán = FAIL. Bốn nhóm trung bình y hệt nhau vẫn có thể phân bố hoàn toàn khác.
3. **Bảng chọn chart mở rộng thêm 8 dòng**: bullet chart (có đạt mục tiêu), show-the-excess (vượt kế hoạch bao nhiêu), slope chart, show-the-leaders, fan chart (dự báo phải có khoảng tin cậy), hexbin, top-N + Khác, show-the-point.
4. **Ba luật KPI/dashboard mới**: mỗi KPI phải mang ít nhất một so sánh (con số trơ = tile vô dụng) · ≥6 tile phải gom thành vùng có tên với một tile dẫn đầu, không dàn lưới đều · một hero + phụ trợ, cắt tile vanity.
5. **Data integrity thêm 3 luật**: trục kéo quá cao cũng là bóp méo (mặt ngược của cắt trục) · không cắt lấy khúc đẹp của chuỗi dài · không bỏ bớt hạng mục khỏi bộ so sánh (buộc lược thì vẽ cột bóng gạch chéo). Bảng kỹ thuật bóp méo: 7 → **10**.
6. **Bốn mẫu tương tác cho Deep Dive** (range brush · hover reveal · drag to summarize · time slider), kèm luật bắt buộc có bản tĩnh đọc được.
7. **Quy ước vẽ khi cú giảm có nguyên nhân đã biết**: tô nền dọc vùng thời gian + nhãn ngắn, không chỉ ghi chú bằng chữ.
8. `visual_lint.py` thêm nhóm kiểm KPI (so sánh + gom vùng).

**v4 (07/08/2026)** — Thêm tầng KỂ CHUYỆN. v3 lo chart trông thế nào; v4 lo chart nói gì. Nguồn phương pháp: chartosaur.com (playbook + blog teardown) — xem [`references/data-storytelling.md`](references/data-storytelling.md):

1. **Bước 2 mới — chốt câu chuyện trước khi code**: Direction hay Discovery · power title từng chart · test tiêu đề ngược · lý do mốc bắt đầu · loại 7 khả năng trước khi gọi một cú giảm là "vấn đề".
2. **Power title bắt buộc cho mọi chart** — câu khẳng định 6–12 từ nói kết luận + phụ đề nói đo gì/so gì/đơn vị/kỳ. Tiêu đề chỉ có tên chỉ số = FAIL. Kèm ranh giới trung thực: tiêu đề không được đi xa hơn mức data đỡ được.
3. **Discovery vs Direction thành khác biệt bản chất, không chỉ layout** — Editorial/Overview = Direction; Deep Dive = Discovery (tiêu đề mô tả, từng điểm trích dẫn được, methodology cạnh chart). Cấm bản lai.
4. **Dẫn mắt**: xám hoá phần còn lại tô màu đúng một series · raw mờ / đường tổng hợp đậm · đường tham chiếu phải gán nghĩa trên chart · trục bỏ phép tính trong đầu.
5. **Annotation đặt tại chỗ câu chuyện xảy ra**, nói nguyên nhân/hệ quả, không nhắc lại số trên trục. Tiêu chuẩn: người không đọc được scatter vẫn nắm câu chuyện.
6. **Thêm 2 dạng chart còn thiếu**: small multiples (>4 series, dùng chung thang) và bảng (+ sparkline cho hướng, cột số cho độ lớn).
7. **Data integrity +4 luật**: cùng cách đo trong một chart so sánh (bẫy khó bắt nhất — chart vẽ đúng nhưng hai số không so được) · gridline khoảng đều · small multiples chung thang · cắt/tô nhạt ngày chưa chốt số.
8. **Ngoại lệ có kiểm soát cho 2 luật cũ**: gridline opacity thấp cho chart phân bố; key dưới tiêu đề khi màu mang nghĩa hai chiều.
9. **Tách chuyển động trang trí vs chuyển động LÀ data** (animation chỉ đáng khi motion chính là mã hoá thời gian, và phải kèm bản tĩnh).
10. **Nghiệm thu 3 lớp → 4 lớp**: thêm Lớp 0 checklist kể chuyện. Lớp 2 thêm 2 câu soi mắt (che tiêu đề còn đọc ra kết luận không · mắt có bị chia đều không).

**v3 (06/08/2026)** — Bỏ brand + nâng craft, sau khảo sát các skill design đánh giá cao nhất (Anthropic `frontend-design`, Vercel `web-design-guidelines`, `ui-ux-pro-max`, `taste-skill`):

1. **Bỏ toàn bộ nhánh brand** (yêu cầu LuongTD): không đọc brand guideline, không màu/font brand, không logo, không gọi brand-auditor. Output nội bộ, tiêu chí là người xem thấy đẹp. Màu/font derive từ chủ thể data.
2. **Thêm Bước 1 — chốt gu 2 lượt** (design plan → tự phản biện) trước khi code, thay cho việc nhảy thẳng vào HTML với một gu cứng.
3. **Thêm 3 vân tay AI** phải tránh. Phát hiện: gu mặc định cũ (near-black + accent pop) trùng đúng 1 trong 3 dấu vân tay đó → nay cấm acid-green/vermilion, buộc accent derive từ chủ thể.
4. **Một gu cứng → 3 aesthetic family** (Ink / Paper / Signal) + **3 núm điều chỉnh** (variance / motion / density) có default theo cấp độ. Motion 0 cho bản in.
5. **Thêm bảng chọn chart theo câu hỏi** + **luật data integrity** (trục từ 0, không dual-axis, normalize độ dài kỳ, ghi n khi mẫu nhỏ).
6. **Thêm Craft floor 12 dòng** (color-scheme, theme-color, focus-visible, prefers-reduced-motion, tabular-nums, scroll-margin-top, @media print, preconnect font, hit target, toggle sáng/tối).
7. **Nghiệm thu 3 lớp thay cho 9 guardrail tự grep**: `scripts/visual_lint.py` soi code (0 FAIL mới qua) → screenshot 3 khổ rồi **nhìn bằng mắt** 6 câu → art-director Gate.
8. Bỏ AskUserQuestion hỏi tên người yêu cầu (đã có session identity) và hỏi brand guideline.

**v2.1 (15/04/2026)** — Default mode = Dark thay light; Master Page Grid thay TOC `position: fixed`; spacing tightened (space-xl 112→72px, space-2xl 160→96px, prose 680→640px, break-out 1200→1120px). Thêm guardrail background cool-gray + sidebar overlap.

**v2 (15/04/2026)** — Rewrite sau critique The Evil: "B2B dashboard template" → "editorial high-end". Thêm Visual Language Contract, guardrails, references. Default level Overview → Editorial. Chart:prose 60:40 → 30:70. Cấm CSS recipe B2B. 2 font max + mono cho số. Motion bắt buộc.

**v1 (04/2026)** — Bản đầu: KPI cards grid, 2 level, chart-dominant.
