# AppTweak — dữ liệu keyword (visibility + keyword impact)

> **Cập nhật:** 13/08/2026 | **Nguồn:** AppTweak, export UI (app × country × store), dạng daily hoặc so-sánh-2-kỳ
> KHÁC `Keyword Traffic/` (search volume của keyword) và `Play Console/Keyword/` (search terms thật + PPV/Install).

Hai loại báo cáo, KHÔNG trộn:

| Loại | Prefix | Là gì | Dạng |
|---|---|---|---|
| Total Keywords | `TotalKW_` | Số keyword mà app xuất hiện trong kết quả tìm kiếm, cắt theo 3 chiều (rank / volume / brand) | time series theo ngày |
| Keyword Impact | `KWImpact_` | Từng keyword: volume + rank + **organic installs ước lượng**, so 2 kỳ | 1 dòng / keyword, 2 kỳ |

---

## Naming

`TotalKW_{Platform}_{Breakdown}_{Market}_{Granularity}_{period}.csv`

- Prefix: `TotalKW` (visibility daily) | `KWImpact` (so 2 kỳ, có organic installs)
- Platform: `Adr` (Google Play) | `iOS` (App Store)
- Breakdown: `Rank` | `Volume` | `BrandType`
- Period: ngày đầu_ngày cuối của export (`YYYY-MM-DD_YYYY-MM-DD`)

Export gốc của AppTweak (`total-keywords_breakdown_by_*.csv`) **không mang thông tin app / quốc gia / store** → phải đặt lại tên theo trên ngay khi land, nếu không mất luôn định danh.

## File hiện có — `TotalKW_*`

Mỗi thị trường 3 file × 396 dòng ngày liên tục, không thiếu ngày. Encoding UTF-8-BOM, số nguyên, cột `Annotations` rỗng.

| Breakdown | Cột dữ liệu |
|---|---|
| `BrandType` | Own Brand / Other Brands / Generic |
| `Rank` | 1 / 2-3 / 4-10 / 11-30 / 31-100 / 100+ |
| `Volume` | 81-100 / 61-80 / 41-60 / 21-40 / 6-20 / <=5 |

| Thị trường | Platform | Dải ngày |
|---|---|---|
| JP | `Adr` | 12/07/2025 → 11/08/2026 |
| VN | `Adr` | 12/07/2025 → 11/08/2026 |
| ID | `Adr` | **11/07/2025 → 10/08/2026** (lệch 1 ngày) |
| TW | `Adr` | 12/07/2025 → 11/08/2026 |
| JP | `iOS` | **10/07/2025 → 09/08/2026** (lệch 2 ngày) |
| VN | `iOS` | **11/07/2025 → 10/08/2026** (lệch 1 ngày) |
| TW | `iOS` | 12/07/2025 → 11/08/2026 |

**Dải ngày lệch nhau giữa các bản export** → khi so cross-market/cross-platform phải cắt về giao của các dải (12/07/2025 → 09/08/2026), đừng so "cả kỳ" của từng file. ID và JP iOS nhờ lệch ngày mà KHÔNG chứa ngày nhiễm 11/08/2026.

**Android và iOS là hai bộ đo riêng, KHÔNG cộng lại.** AppTweak track theo app × country × store; cùng một thị trường thì Adr và iOS là hai universe keyword khác nhau (tương quan theo ngày 0,55–0,70). So sánh được, cộng thì sai.

## Keyword Impact — `KWImpact_*`

`KWImpact_{Platform}_{Market}_{locale-device}_{kỳ1}_vs_{kỳ2}.csv` — ví dụ `KWImpact_iOS_TW_zh-iphone_2025-08-01_2025-12-31_vs_2026-01-01_2026-07-31.csv`. Tên gốc AppTweak mang `{app_id}-{country}-{lang}-{device}` (app id iOS đọc từ `config/projects.json` → `asc_app_id`); `locale-device` phải giữ trong tên vì **cùng thị trường mà iphone và ipad là hai bản khác nhau**.

11 cột: `Keyword` · `Volume {kỳ}` ×2 · `Volume growth` · `Max. Volume` · `Rank {kỳ}` ×2 · `Rank growth` · `Organic installs {kỳ}` ×2 · `Organic installs growth`.

Bản hiện có — cùng cặp kỳ 01/08–31/12/2025 vs 01/01–31/07/2026 ở cả 7 bản (iOS = iPhone):

| Bản | Keyword | Có rank kỳ 2 | Top-10 kỳ 2 | Install/ngày kỳ 1 → kỳ 2 | Share brand kỳ 2 | Keyword ở đáy volume (=5) kỳ 1 → kỳ 2 |
|---|---:|---:|---:|---|---:|---|
| Adr JP `ja` | 1.537 | 1.177 | 27 | 11,9 → 25,6 | 89,7% | 170 → 188 |
| Adr VN `vi` | 521 | 384 | 15 | 99,0 → 110,9 | 96,5% | 84 → 75 |
| Adr ID `id` | 409 | 293 | 9 | 4,4 → 5,2 | **0%** (không có keyword brand trong bộ) | 35 → 26 |
| Adr TW `zh` | 156 | 131 | 16 | 0,2 → 2,7 | 87,0% | 20 → 17 |
| iOS JP `ja-iphone` | 934 | 689 | 28 | 36,0 → 87,5 | 95,9% | **70 → 677** |
| iOS VN `vi-iphone` | 599 | 516 | 29 | 33,8 → 36,4 | 100,0% | **32 → 457** |
| iOS TW `zh-iphone` | 225 | 188 | 5 | 3,9 → 6,2 | 58,7% | **21 → 120** |

**Năm điều bắt buộc biết trước khi dùng:**

1. **Hai kỳ dài khác nhau** — 153 ngày vs 212 ngày ở cả 7 bản. Mọi cột `growth` trong file là **hiệu số thô**, phóng đại ~+39%. Luôn quy về **/ngày** trước khi kết luận.
2. **`Volume` là chỉ số 5–100 (5 = đáy thang, không phải số lượt tìm).** Ở **các bản iOS**, số keyword bị đẩy về đáy 5 nổ ra trong kỳ 2 (cột cuối bảng trên: JP 70 → 677, VN 32 → 457, TW 21 → 120), trùng mốc AppTweak chấm lại volume 02–03/02/2026 đã thấy độc lập trong `TotalKW_*`. **Các bản Android KHÔNG bị** (đáy volume gần như đứng yên). Phân biệt cho đúng: mốc chấm-lại 02–03/02/2026 trúng cả hai nền tảng, nhưng ở Android nó chỉ **xáo keyword giữa các bucket**, còn ở iOS nó **dồn khối lượng lớn về đáy thang** — đúng dạng lỗi volume của store iOS ở mục dưới. Hai loại báo cáo khác nhau cùng chỉ vào một chỗ.
3. **HỆ QUẢ — `Organic installs` của bản iOS KHÔNG so được giữa 2 kỳ; bản Android thì SO ĐƯỢC.** AppTweak ước lượng install từ volume × rank, nên keyword bị hạ về volume 5 thì install ước lượng về 0 **dù hạng không đổi**: iOS VN `maji` hạng 1→1 install 408→0, `từ điển tiếng nhật` 1→1 install 61→0, `jdict` 2→2 install 64→0; iOS JP `maji` 1→1 install 137→0; iOS TW `日文字典` 2→2 install 8→0. Kết quả trên iOS: install kỳ 2 dồn vào nhóm giữ được volume (JP 186 keyword giữ vol ≥15 chiếm 99,7% install; VN 112 keyword chiếm 100%; TW 77 keyword chiếm 97%) → **số keyword có install > 0 tụt giả** (iOS VN 13 → 2) và **share brand phồng giả** (iOS VN 95% → 100%). Với iOS chỉ so install cho keyword có volume ≥15 ở CẢ HAI kỳ. **Cũng vì lệch chuẩn này mà KHÔNG so install Android vs iOS với nhau** — tỉ lệ nền tảng phải lấy từ Play Console / App Store Connect, không lấy từ ước lượng này.
4. **`Rank growth` dương = cải thiện** (số hạng nhỏ đi). Kỳ trước `null` (không rank) thì AppTweak lấy 251 − rank làm growth, nên "growth +2" của keyword hạng 249 chỉ nghĩa là mới xuất hiện ở đáy.
5. **Danh sách keyword gồm nhiều truy vấn không liên quan** — Adr ID: cụm `kbbi`/`kamusku` là từ điển tiếng Indonesia, không dính tiếng Nhật, mà chiếm 54,9% install kỳ 2; Adr JP có `しめじ無料iphone`, `まじかアプリ`; iOS JP có `google`, `safari`, `word`, `カメラ`, `マガポケ`, `majica` (ví điện tử Nhật, volume 71–73, trùng chuỗi "maji"); TW có `google`, `free fire`, `蛋仔`, `1 1 1 1`. Volume 60–90 nhưng app đứng hạng 100–250 và 0 install (JP 53/934 keyword thuộc dạng này). Đó là mọi truy vấn app có mặt đâu đó trong 250 kết quả. Đừng đọc "N keyword" như N keyword liên quan; lọc theo rank + install trước, và **đừng gộp `majica`/`majika`/`まじか` vào nhóm brand** dù khớp chuỗi.

## Quy tắc đọc file `TotalKW_*` (BẮT BUỘC — 6 điểm)

1. **Tổng của `BrandType` = tổng của `Rank`** mỗi ngày (khớp 100% ở cả 7 bản export). Tổng của `Volume` **JP** thấp hơn trung bình 19,5 keyword/ngày (biên 0–57) = phần keyword AppTweak chưa gán được volume → KHÔNG dùng tổng file Volume làm tổng độ phủ. **VN, ID, TW và cả 3 bản iOS** lệch 0 mọi ngày — nhưng xem mục lỗi của JP iOS bên dưới: lệch 0 không có nghĩa là cơ cấu volume dùng được.
2. **Loại ngày 11/08/2026 khỏi mọi trend — nhưng CHỈ các bản Android.** Đúng ngày add danh sách keyword lên AppTweak (`Finalized/aso/apptweak/README.md`): JP Adr Own Brand 2→7, hạng 1 4→14, ≤5 rơi 134→48; VN Adr Own Brand 1→4, hạng 1 3→7, ≤5 rơi 72→24; TW Adr tổng đứng 61 nhưng 28% keyword đổi bucket volume. **TW iOS có ngày 11/08 mà KHÔNG nhiễm** (tổng 79→78, cơ cấu đứng) → danh sách mới hiệu lực ở store Android trước; nếu sau này add cho iOS thì phải soi lại ngày add đó. ID và 2 bản iOS JP/VN không chứa ngày này.
3. **AppTweak đổi cách chấm volume — 01–02/10/2025 và 02–03/02/2026 — trúng nhiều thị trường cùng ngày** (JP: tổng đứng 183→189→187 và 251→258 nhưng 41-60/21-40 rơi, ≤5 tăng; VN: 62→64→53 và 78→73→64 cùng dạng; ID: mốc 03/02/2026 dịch 29% keyword; TW: 03/02/2026 dịch 45% keyword trong khi tổng đứng 22, thêm 24/10/2025 và 25/04/2026). Độc lập thị trường mà cùng ngày → nguồn dữ liệu, không phải cầu thị trường đổi. Chỉ so cơ cấu volume trong cùng một đoạn giữa hai mốc đó.
4. **Bước nhảy bậc thang một ngày — kiểm cross-market VÀ cross-platform trước khi gán nguyên nhân.** Trùng cả 4 bản **Android**: **21/03/2026** (TW +247%, VN +157%, JP +22%, ID +22%) và 02/05/2026 (JP +42%, ID +30%, TW +20%). **Cả hai mốc này KHÔNG trúng iOS** (21/03: TW iOS 43→42→44, JP iOS +5%, VN iOS +1%) ⇒ đó là sự kiện bộ keyword của store Android, không phải toàn nền tảng. Trùng 3: 23/08, 11–12/09/2025, 31/01/2026. Trùng 2: 26/03/2026 (JP −29%, ID −32%), 19/06/2026 (VN +33%, ID +16%). Riêng JP: 03/08, 31/10–01/11, 01/12, 24/12/2025, 19/03, 06/08/2026. Riêng VN: 20/08, 12/12/2025, 01/01, 19/06/2026. Riêng ID: 21/08, 27/08/2025, 06/02/2026. **Có ngày các thị trường chạy NGƯỢC chiều nhau** (01/11/2025 ID +30% vs JP −31%; 24/12/2025 JP +55%, TW +25% vs ID −38%, VN −12%) — dấu hiệu nguồn xáo lại bộ keyword, không đọc thành biến động thị trường.
5. **Own Brand rất nhỏ và không phải "độ phủ brand"**: JP Adr 1–2, VN 1, TW 0→1 (từ T2/2026), **ID = 0, và CẢ BA bản iOS (JP, VN, TW) = 0 suốt cả kỳ** — trên store iOS AppTweak không nhận diện keyword brand nào. Đây là số keyword brand AppTweak tự nhận diện (danh sách brand đã add: JP 10, VN 12, ID 9, TW 8 keyword).
6. **Ngày nhiễm riêng của JP iOS: 11–13/07/2026** — tổng 219 → 331 → 350 → 238 (+112 rồi −112 trong 3 ngày). Loại khỏi trend; Adr JP cùng ngày chỉ +15%.

## File `Volume` của iOS — HỎNG từ 01–02/10/2025 ở CẢ BA thị trường, đừng dùng

Cùng mốc 01–02/10/2025, cả ba bản iOS bị một dạng lỗi: bucket `21-40` và `6-20` sập gần về 0, toàn bộ dồn vào `<=5`, trong khi tổng độ phủ đứng yên.

| Bản | Dấu hiệu tại mốc | Số ngày có `21-40` = 0 **và** `6-20` = 0 |
|---|---|---|
| JP iOS | 57% keyword đổi bucket, tổng 150→151; ≤5 từ ~18–22 lên 118+ | 185/396 (T10/2025 17 ngày · T11 16 · T12 19 · T1/2026 23 · T2 22 · T3 26 · T4 22 · T5 16 · T6 9 · T7 6 · T8 9) |
| VN iOS | `21-40` 54→1→0, ≤5 13→83→103; tổng 117→122→116 | 242/396 (T10/2025 8 · T11 10 · T12 14 · T1/2026 26 · T2 28 · T3 31 · T4 30 · T5 29 · T6 28 · T7 30 · T8 8) |
| TW iOS | 02/10/2025 dịch 43% keyword, tổng 38→37 | 54/396 (nặng nhất T1/2026 15 ngày, T10/2025 10, T2 11; từ T5/2026 gần hết) |

Phân bố dồn hết vào `<=5` + `41-60/61-80` là bất khả thi, không phải cầu thị trường. Trùng mốc ở ba thị trường độc lập ⇒ lỗi ở tầng store iOS của AppTweak, khả năng cao áp cho MỌI bản iOS sẽ export sau này.

→ **KHÔNG đọc cơ cấu volume của bất kỳ bản iOS nào sau 30/09/2025**; export bản iOS mới thì kiểm hai bucket đó TRƯỚC khi dùng. Hai file `Rank` và `BrandType` của iOS không bị lỗi này (tổng vẫn khớp nhau 100% mọi ngày) — dùng bình thường.

## Hai bản iOS nhiễu theo ngày — đọc theo tháng

| Bản | Biên độ | Ngày nhảy ≥15% không trùng bản khác |
|---|---|---|
| VN iOS | T7/2026 105–244 · T3/2026 117–216 | 14 ngày (26/03, 02/05, 08/05 −31%, 25/06, 28/06, 14/07 +25%, 17/07 −24%, 06–10/08/2026…) |
| TW iOS | T7/2026 32–92 · T8/2026 66–95 | 35 ngày (dày nhất T4–T7/2026; base 40–60 nên ±10 keyword đã là ±20%) |

Với hai bản này dùng **bình quân tháng**, không đọc delta ngày. JP iOS ổn định hơn (CV tháng 2–7%) trừ cụm nhiễu 11–13/07/2026 đã ghi ở quy tắc 6 — cụm đó cũng đội TW iOS +59% ngày 11/07 nên là sự kiện chung của store iOS, không riêng JP.

Điểm chưa kết luận được: nhóm `11-30` của VN iOS rơi từ ~30 (T7/2026) xuống 5,7 (01–10/08/2026) — cần bản export kỳ sau để biết là thật hay lỗi crawl.

## Đứt mạch riêng của TW **Adr** — KHÔNG so xuyên 21/03/2026

TW Adr đứng 10–22 keyword/ngày suốt 12/07/2025–20/03/2026, nhảy lên 66 đúng ngày 21/03/2026 (+247%) rồi giữ 60–85 tới nay. Vì cùng ngày đó cả 3 bản Android khác cũng nhảy (+22% đến +157%) mà **TW iOS thì không** (43→42→44), phần lớn bước nhảy này là **AppTweak mở rộng bộ keyword tiếng Trung phồn thể ở store Android**, không phải app leo hạng. Hệ quả bắt buộc:

- KHÔNG tính YoY cho TW Adr trên bộ này (baseline 2025 thuộc chế độ đo khác). **TW iOS không bị** — YoY của TW iOS đọc được bình thường.
- Với TW Adr chỉ đọc từ 21/03/2026 trở đi; trước mốc đó chỉ dùng để biết "đã từng rất mỏng".
- Base TW Adr nhỏ (10–20 keyword ở 2025) → mọi %/ngày là nhiễu ±3 keyword. Đọc số tuyệt đối, không đọc %.

## Ghi chú nhỏ

- Ngày dữ liệu đứng y nguyên ngày trước (nghi crawl carry-forward): TW Adr 9 ngày, TW iOS 6, VN Adr 3 (19–21/06/2026), JP iOS 2, ID 1, JP Adr và VN iOS 0. Đừng đọc biến động ngày trong các đoạn đó.
- Tương quan độ phủ theo ngày: JP Adr vs VN Adr 0,62 · JP iOS vs JP Adr 0,70 · VN iOS vs VN Adr 0,55 · TW iOS vs TW Adr 0,60 (~395 ngày mỗi cặp) — một phần biến động là nhịp chung của nguồn, không phải riêng thị trường.
