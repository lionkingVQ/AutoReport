# ASC & Play Console Data — Methodology

> **Cập nhật:** 13/04/2026 (REVISION 2 — chiều 13/04) | **Nguồn:** Reconciliation test 3-way (BM Tổng vs ASC, BM Org vs ASC−ASA, BM Ads vs ASA), phiên Leader MKT - LuongTD
> Giải thích chính xác ASC/Play Console data gì được export, gì KHÔNG được export, và cách xử lý. **BẮT BUỘC đọc trước khi dùng ASC/Play Console data cho organic analysis.**
>
> ⚠️ **REVISION HISTORY:** Phiên bản trước (sáng 13/04) ghi sai "ASC organic-only, không trừ ASA". Reconciliation test chiều 13/04 chứng minh **ngược lại: ASC INCLUDE ASA**. Logic compute ASC organic real đã sửa toàn bộ tại Section 2 + 3 + 5 + 6 + 7. Mọi report viết trước 13/04 chiều dựa trên methodology cũ cần verify lại.

---

## 1. App Store Connect (iOS) — 4 source đã export

Files trong `Raw Data/UA/ASO/App Store Connect/{Impression|ProductPageView|Install}/`:

| Source file | Apple label (French) | Meaning |
|---|---|---|
| `*_iOS_StoreSearch_*.csv` | Recherche dans l'App Store | User tìm trong App Store Search bar (gồm cả ASA result) |
| `*_iOS_Browse_*.csv` | Navigation dans l'App Store | User duyệt Today tab, Categories, Featured |
| `*_iOS_AppReferrer_*.csv` | App référente | User tap từ app khác trỏ đến App Store page Mazii |
| `*_iOS_WebReferrer_*.csv` | Site web référent | User tap từ web/safari → App Store page Mazii |

### 1.1 Hai chuẩn data iOS — file Pháp cũ (GỒM ASA) vs API mới (organic-only)

> **Cập nhật:** 26/06/2026 | Verify bằng số cứng (basis check JP/VN/TW T5/2025, phiên 26/06).
>
> **Cập nhật 17/07/2026 (Leader MKT - LuongTD):** đã re-pull snapshot API cho **cả 5 thị trường** (bổ sung ID + US) phủ **2025-01-01 → 2026-06-23** — verify cứng ID/US có data 2025 thật (Install StoreSearch 2025: ID = 22.737, US = 4.642). File `{Metric}_iOS_{Source}_api_2025-01_latest.csv` giờ chứa cột JP,VN,TW,ID,US. → **Chuẩn API organic-only đã phủ đủ 5 thị trường cho cả baseline 2025**, dùng làm chuẩn DUY NHẤT cho funnel/source organic iOS (gồm YoY). File Pháp cũ chỉ giữ làm raw archive/cross-check, **KHÔNG dùng cho phân tích organic nữa** (khỏi phải trừ ASA). Snapshot pinned tới 2026-06-23; ngày sau đó dùng file `ongoing`. Lưu ý low-volume (đúng bản chất, không phải sót): Install/Browse ~54 ngày có data, Install/WebReferrer ~35 ngày.

Hiện có **2 chuẩn** file iOS cho cùng 4 source, **KHÁC NHAU VỀ PHẠM VI ASA** (không phải chỉ restate ~9%) — **KHÔNG nối thẳng thành 1 chuỗi:**

| Chuẩn | File | Phạm vi ASA | Cách đọc | Cover |
|---|---|---|---|---|
| **Pháp cũ** (export tay) | `{Metric}_iOS_{Source}_2025_Q1-2026.csv` | **GỒM ASA** (organic + paid ở StoreSearch) → organic real = trừ ASA (§2) | Skip header tới dòng bắt đầu `Date,`, cột = quốc gia tiếng Pháp (Japon/Vietnam/Taïwan…), date DD/MM/YYYY | 2025 → ~Q1/2026 |
| **API mới** (`asc_pull.py`) | `{Metric}_iOS_{Source}_api_{period}.csv` | **ORGANIC-ONLY** (ASA đã loại sẵn ở source level) → **KHÔNG trừ ASA nữa** | Sạch: header `Date,<markets>`, date YYYY-MM-DD | pull được 2024-01 → ngày tạo snapshot |

**Quan hệ đã verify (basis check 26/06):** `French StoreSearch ≈ API StoreSearch + ASA install` — JP T5/25: 11.503 ≈ 5.136 + 5.610 (gap +6,6%); VN gap +20%, TW −14% (do restate + FB iOS install). → API source-level đã ở mức organic; **trừ ASA khỏi API = double-removal** (ra số ÂM ở thị trường ASA cao như TW: ASA 1.433 > API StoreSearch 1.371).

**Kiểm lại 22/08/2026 (Leader MKT yêu cầu soi tài liệu chính thức của Apple):**
- Trang trợ giúp App Analytics của Apple mô tả nguồn **App Store Search** là *"Includes views
  and downloads from ads that appear in App Store search results"* → **tài liệu chính thức
  KHÔNG khẳng định nguồn của API là organic thuần**; ở giao diện App Analytics thì quảng cáo
  tìm kiếm nằm TRONG App Store Search. Bốn nguồn còn lại: App Store Browse · App Referrer
  (gồm link mở từ app khác qua StoreKit, gồm app của Apple như Messages, trừ Safari) · Web
  Referrer (link từ website trong Safari) · App Clip.
- Nhưng **số của bản pull API vẫn hành xử như organic**, kiểm bằng phản chứng trên dữ liệu
  tuần 03–09/08/2026: Nhật — API StoreSearch **600** trong khi ASA tự khai **995** lượt cài.
  Nếu ASA nằm trong StoreSearch thì StoreSearch không thể nhỏ hơn ASA. (VN: 1.028 vs 1.014 —
  một mình con số này chưa kết luận được; Nhật mới là ca chốt.)
- **Vì vậy:** không trừ ASA khỏi bản API, nhưng đây là kết luận từ **bằng chứng số**, không
  phải từ câu khẳng định của Apple. **Chạy lại đúng phép phản chứng này** (so StoreSearch với
  lượt cài ASA ở một thị trường chi quảng cáo nhiều) mỗi khi đổi cách pull ASC hoặc khi Apple
  đổi taxonomy nguồn — nếu StoreSearch bỗng lớn hơn hẳn ASA thì phải xem lại.
- Lượt cài do quảng cáo của kênh **ngoài Apple** (mạng xã hội, tìm kiếm ngoài) nằm ở **App
  Referrer / Web Referrer**, tức vẫn trong bốn nguồn. Cách xử lý đã chốt: **đối chiếu** (kênh
  tự khai bao nhiêu vs App+Web Referrer bao nhiêu), **không trừ ra**.

**Quy tắc:**
- **File API → dùng TRỰC TIẾP làm organic, KHÔNG trừ ASA.** File Pháp-cũ → organic real = `ASC − ASA` (§2). KHÔNG áp methodology của loại file này lên loại kia.
- So sánh YoY/PoP → dùng **CÙNG 1 chuẩn** cho cả 2 kỳ. Khuyến nghị: pull lại cả 2 kỳ qua `scripts/asc_pull.py --start <YYYY-MM-DD>` (ONE_TIME_SNAPSHOT chứa data 2024-01-01 → ngày tạo) để cả chuỗi cùng chuẩn API organic-only.
- API 4-source ≈ BM User Organic − Institutional − Unavailable → luôn THẤP HƠN BM Organic một ít (≈ 0,65–0,9× tuỳ thị trường, tuỳ tỷ lệ Institutional). Đây là **subset "App Store discovery"**, KHÔNG phải toàn bộ organic → "tổng organic" dùng BM User Organic, "funnel/source organic qua App Store" dùng API.
- Snapshot **pinned** ngày tạo; muốn data mới hơn phải tạo snapshot mới (generate vài giờ) hoặc đợi report ONGOING khoẻ lại.

## 2. ASC data INCLUDE ASA (Apple Search Ads) — KHÔNG phải organic-only

**ASC 4-source export bao gồm cả paid ASA traffic** ở CẢ 3 stage funnel (Impression + PPV + Install). Apple đếm unique app visibility qua "Recherche dans l'App Store" (StoreSearch) bất kể user thấy organic result hay paid ASA ad slot — cả hai đều là "search trong App Store".

### Cách compute organic real từ ASC

```
ASC_organic_real_INSTALL = ASC_Install − ASA_install_conversion
ASC_organic_real_IMPRESSION = ASC_Impression − ASA_Impression
ASC_organic_real_PPV = ASC_PPV − ASA_click  (caveat: methodology overlap, xem §2.1)
```

Hoặc per-source (gần đúng vì ASA chủ yếu show trong StoreSearch):
```
StoreSearch_organic ≈ StoreSearch_ASC − ASA  (approximation)
Browse, AppReferrer, WebReferrer organic ≈ ASC raw (ASA hầu như không hiển thị ở đây)
```

### 2.1 Impression methodology — verified 13/04/2026 (chiều, 2nd check)

**ASC Impression INCLUDE ASA Impression** — confirmed qua 2 nguồn:

1. **Apple Developer documentation:** "The Search metrics show organic search and Apple Search Ads. Search and Browse sources include both organic and paid traffic (ASA). For the Search source, the first impression happens in the search results — be it an ad or an organic result, meaning both paid and organic impressions are recorded in the same 'Search' source category."
2. **Empirical JP iOS 2025-2026 monthly data:** ASC SS Impression > ASA Impression trong tất cả 15 tháng (không violation), ratio ASA/ASC 10–40% median 24%, correlation ASC vs ASA Conv = 0,843 (high). Pattern consistent với "ASC contains ASA".

Nguồn: Apple Developer Metric Definitions · Splitmetrics glossary · MobileAction ASO blog · AppTweak ASO blog — tất cả xác nhận ASC Impression include ASA.

**PPV methodology caveat:** ASC PPV vs ASA click có overlap methodology phức tạp — ASA click ≠ unique PPV (user có thể tap ASA ad nhiều lần, Apple counts 1 PPV nhưng N clicks). Thêm vào đó, Install gồm re-download không qua PPV step. Hệ quả: Install/PPV > 100% có thể xảy ra hợp lệ. Khi compute Organic PPV:
- Aggregate level (4-source): `PPV_organic = ASC_PPV_total − ASA_click` — acceptable
- StoreSearch per-source: có thể âm khi ASA click > ASC SS PPV (rare) — skip per-source PPV split, chỉ dùng aggregate

### 2.2 Suggested Search edge case

Apple có quirk: Suggested Search placement impressions counted in "Search" source, nhưng resulting app units (installs) counted in "Browse" source. Tạo mismatch nhỏ giữa funnel stages của Search vs Browse. Trong thực tế, impact thường <5% volume per source — không làm invalid methodology tổng.

ASA tách trong các file paid ads:
- `Raw Data/UA/Paid Ads/asa1.csv` — raw ASA per campaign/country
- `Raw Data/UA/Paid Ads/Cleaned/paid_ads_asa_cleaned.csv` — cleaned
- `Raw Data/_filtered/paid_ads_*.csv` — filtered per period

### Bằng chứng reconciliation 3-way (JP iOS, phiên 13/04/2026 chiều)

**Test 1 — BM User Tổng ≈ ASC 4-source** (nếu ASC organic-only thì BM phải >> ASC vì gồm ASA, nhưng ngược lại):

| Period | BM Tổng | ASC 4-source | Diff |
|---|---:|---:|---:|
| T3/2025 (adj) | 11.415 | 11.051 | −3,2% |
| T11/25 | 12.275 | 12.062 | −1,7% |
| T1/2026 | 14.839 | 14.582 | −1,7% |
| T3/2026 | 11.693 | 11.299 | −3,4% |

→ ASC ≈ BM Tổng (chỉ thiếu ~3% là Institutional + Unavailable). Confirm ASC INCLUDE ASA.

**Test 2 — BM User Organic ≈ (ASC − ASA)** (nếu ASC gồm ASA, hai con số phải khớp):

| Period | BM Org (adj) | ASC − ASA | Diff |
|---|---:|---:|---:|
| T3/2025 | 6.633 | 6.585 | **−0,7%** ✓ |
| T1/2026 | 8.276 | 8.200 | **−0,9%** ✓ |
| T3/2026 | 5.419 | 5.095 | **−6,0%** ✓ |

→ Khớp cực chặt. Confirm BM compute `Organic = Tổng − Ads` và ASC organic real = `ASC − ASA`.

**Test 3 — BM User Ads ≈ ASA conv** (matching MMP↔ASA):

| Period | BM Ads | ASA Conv | Diff |
|---|---:|---:|---:|
| T11/25 | 6.253 | 6.251 | +0,0% |
| T12/25 | 5.654 | 5.652 | +0,0% |
| T3/2026 | 6.274 | 6.204 | +1,1% |

→ Match gần như tuyệt đối. BM User Ads chính là ASA conv (cộng tí FB iOS không đáng kể).

### ❌ Lỗi đã từng làm và cách tránh

**Sai 1 (sửa nhầm sáng 13/04):** Compute "Organic StoreSearch = ASC StoreSearch − ASA" rồi báo cáo, ban đầu cho rằng đã sai. **Sự thật chiều 13/04:** Cách compute đó ĐÚNG, vì ASC bao gồm ASA. JP iOS StoreSearch organic real T3/26 ≈ 4.037 (vs ASC raw 10.241), YoY organic real ≈ −22,8%.

**Sai 2 (sáng 13/04):** Sau khi nhầm Sai 1 thành lỗi, viết KB "ASC organic-only, KHÔNG trừ ASA". Hệ quả: report dùng ASC raw làm organic → kết luận "iOS organic không giảm, BM giảm vì attribution leakage" — toàn bộ logic SAI. Thực tế iOS organic giảm thật ~22% YoY.

**Cách phòng:** Trước khi assert "data X organic-only", chạy 3-way reconciliation BM Tổng / BM Ads / BM Organic ↔ ASC ↔ ASA. Nếu BM Tổng ≈ ASC mà không cộng thêm ASA → chắc chắn ASC đã gồm ASA.

## 3. Institutional Purchase — source thứ 5, KHÔNG được export

ASC có 5+ sources. 4 source đã export + 2 source KHÔNG export:
- **Institutional Purchase** (Apple Business Manager / VPP bulk download) — **KHÔNG có file trong project**
- **Unavailable** (traffic không attribute được) — **KHÔNG có file trong project**

### Hậu quả: ASC 4-source total + ASA < tổng install thực tế

- ASC 4-source + ASA = phần lớn install nhưng vẫn thiếu Institutional + Unavailable
- BM User Tổng ≈ ASC 4-source + Institutional + Unavailable (gap thường ~3% trong tháng bình thường)
- **BM User Organic = BM Tổng − BM Ads = (ASC 4-source − ASA) + Institutional + Unavailable**
- → Khi compute "organic real" từ ASC, kết quả gần khớp BM Org nhưng vẫn thiếu Institutional + Unavailable (≈ vài % trong tháng bình thường, lớn vào ngày institutional dump)

### Anomaly quan trọng: JP iOS 2025-03-04 = 10.389 install Institutional dump

Ngày 04/03/2025: BM User Organic = 10.389. Cùng ngày ASC 4-source ≈ 407 (normal level). Gap ~9.982 chính là institutional dump (VPP bulk grant) đi qua source thứ 5 không xuất hiện trong ASC export.

| Ngày | BM User Organic | ASC 4-source | Diagnosis |
|---|---:|---:|---|
| 2025-03-04 JP iOS | 10.389 | ~407 | Institutional bulk purchase ngày này (~9.982 install qua source ngoài ASC) |
| Median JP iOS 2025 | 213 | ~290 | Baseline (BM ≈ ASC − ASA) |

→ **2025-03-04 = 48× median** → chắc chắn Institutional Purchase (VPP license bulk grant).

### Quy tắc xử lý Institutional

**Khi phân tích YoY User Organic T3/2026 vs T3/2025:**
1. Scan BM daily 2025 tìm anomaly days >5× median
2. Nếu có anomaly → subtract institutional portion khỏi T3/2025 baseline
3. Ghi rõ trong report: "T3/2025 clean (excluded institutional)"

**Hiện tại (13/04/2026) các anomaly đã phát hiện:**

| Market × Platform | Anomaly day(s) | Estimated institutional adj | Giữ or trừ? |
|---|---|---:|---|
| **JP iOS 2025** | 2025-03-04 | −10.176 | **TRỪ** khi so YoY |
| US iOS 2025 | 2025-03-31 | −156 | Trừ (nhỏ) |
| US iOS 2025 | 2025-12-31, 2025-04-01, 2025-04-28 | ngoài T3, không ảnh hưởng YoY T3 | Không |
| TW iOS 2025 | (clean) | 0 | — |
| VN iOS 2025 | (clean) | 0 | — |
| ID iOS 2025 | (clean) | 0 | — |

## 4. Play Console (Android) — đầy đủ hơn ASC

Files trong `Raw Data/UA/ASO/Play Console/`:

| Folder | Chứa | Đặc điểm |
|---|---|---|
| `Store/` per market | PPV + Install tổng (all sources) | Visitors + Installs + CR peer benchmark |
| `Keyword/` per market | Search keyword install + visitor (per keyword Total; daily aggregate) | Organic Search only |
| `TrafficType/` aggregate | Search, Explore, **Ads** (= UAC paid) per time | Aggregate all markets, không tách per market |
| `UTM/` aggregate | FB, Google, Insta, mazii_indo, Other, Unassigned | Paid UTM (FB/Insta/Google) + organic (Unassigned, Other) |

### Play Console Store Install = first-install only (~NU)

- Play Console đếm **first-install via store listing** (user visit store page rồi cài)
- **KHÔNG đếm re-install** (vì không cần visit store page khi cài lại từ "Your apps")
- → Play Console Store Install ≈ BM `New User Tổng` (confirmed JP T3/2026: PC 5.330 ≈ BM NU 5.828)

### Play Console Non-search = mixed (organic + paid UAC)

- Non-search = Store Install − Search Install = Explore + Ads (UAC) + Referrer organic + Direct
- **Trước T6/2026:** TrafficType chỉ aggregate tất cả market → không tách organic vs paid UAC per market; Search là cột organic thuần nhất tách được per market.
- **Từ T6/2026 (cập nhật 26/06):** đã có thêm **Crosstab byCountry** (`Raw Data/UA/ASO/Play Console/Crosstab/PPV+Install_Adr_Crosstab_{Search|Explore|Ads}_byCountry_*.csv`) + **Store daily per-market** → giờ **TÁCH được** Search / Explore / Ads theo từng thị trường. Per-market: organic ≈ Search + Explore; paid UAC ≈ Ads. (UTM Breakdown bổ sung nguồn social/Google.)

## 5. Cross-reconciliation BM vs ASC vs Play Console

Pattern kỳ vọng cho iOS market clean (không institutional bias):
- **BM User Tổng ≈ ASC 4-source + Institutional + Unavailable** (vì ASC đã gồm ASA)
- **BM User Organic ≈ (ASC 4-source − ASA) + Institutional + Unavailable**
- **BM User Ads ≈ ASA conv** (khớp chặt chẽ, sai lệch < 5% chủ yếu do FB iOS install nhỏ)

### Gap BM Tổng − ASC 4-source theo market T3/2025 (đã update với methodology mới):

⚠️ Bảng cũ dùng "BM Org − ASC 4-source" — diễn giải SAI vì giả định ASC organic-only. Bảng mới so BM Tổng − ASC 4-source (đã include ASA), gap còn lại ≈ Institutional + Unavailable.

| Market | BM Tổng (raw) | ASC 4-source | Gap | Nguyên nhân likely |
|---|---:|---:|---:|---|
| **JP iOS 2025 T3** | 21.591 | 11.051 | +10.540 | **Institutional 04/03 (10.176)** + Unavailable nhỏ |
| TW iOS 2025 T3 | (cần re-check) | 8.339 | — | Cần re-compute với methodology mới |
| VN iOS 2025 T3 | (cần re-check) | 19.859 | — | Cần re-compute |
| ID iOS 2025 T3 | (cần re-check) | 4.420 | — | Cần re-compute |
| US iOS 2025 T3 | (cần re-check) | 1.442 | — | Cần re-compute (có anomaly 31/03) |

**TODO:** Re-compute đầy đủ TW/VN/ID/US iOS 2025 với BM Tổng − ASC để xác nhận pattern Institutional + Unavailable consistent across markets.

→ Với JP iOS, gap khớp chính xác institutional dump 10.176 + ~360 Unavailable. Methodology validated.

## 6. Quick reference matrix — dùng data nào cho câu hỏi gì?

| Câu hỏi | Data nên dùng |
|---|---|
| "Organic install YoY iOS (tổng)" | BM `User Organic` (đã loại institutional anomaly nếu có) HOẶC `ASC 4-source − ASA` (cross-validate) |
| "Organic install qua Search iOS" | **`ASC StoreSearch − ASA conv`** (vì StoreSearch raw gồm cả ASA result) |
| "Paid install từ ASA" | `paid_ads_asa_cleaned.csv` filter `channel='apple search ads'` `type='install'` |
| "Funnel Impression → PPV → Install per source iOS" | ASC 3 file (Impression/PPV/Install) — note: Impression và PPV cũng gồm ASA traffic |
| "Total organic install per market Android" | BM `User Organic`; per-source organic (Search/Explore vs Ads) tách per market qua **Crosstab byCountry** (từ T6/2026) |
| "Organic Search install per keyword Android" | Play Console Keyword Total per market (Play Console Search ≠ ASA, Search là organic thuần) |

## 7. Action-ready checks

Trước khi dùng ASC hoặc BM User Organic:
- [ ] **ASC data INCLUDE ASA** — khi cần organic real, compute `ASC − ASA conv` (đơn vị: tổng tháng/period)
- [ ] Check anomaly spike trong BM daily 2025 (>5× median) → nếu có, subtract institutional trước khi so YoY
- [ ] Cross-validate: BM Organic adj ≈ (ASC 4-source − ASA). Nếu lệch > 10% → có Institutional/Unavailable lớn hoặc data issue, ghi rõ
- [ ] Khi decompose organic per source — iOS có 4 source (StoreSearch − ASA + 3 source khác), Android chỉ có Search per market (Explore/Referrer chỉ aggregate)
- [ ] Khi report YoY organic per source iOS — phải dùng ASC StoreSearch − ASA cho cả 2 period (T3/2026 và T3/2025), không mix raw vs adjusted

## 8. Giới hạn LỊCH SỬ của bản xuất phân tích iOS (đo 23/08/2026)

> **Cập nhật:** 23/08/2026 | **Nguồn:** lượt kéo bù UA 2025-06 → 2026-07 cho toàn danh mục, phiên Leader MKT - LuongTD.
> Tầng phương pháp: nói về **cách nền tảng Apple cấp dữ liệu**, đúng cho mọi sản phẩm — không phải số của một app.

Ba dữ kiện phải nhớ trước khi hứa một cửa sổ lịch sử iOS:

1. **App nào chưa có "yêu cầu báo cáo phân tích" thì KHÔNG có dữ liệu, và không kéo bù được.** Apple chỉ bắt đầu sinh dữ liệu **từ lúc yêu cầu được tạo**. Soi + bật: `python scripts/asc_report_request_ensure.py --products active [--dry-run]`. Đo 23/08/2026: 5/12 sản phẩm đang hoạt động chưa bật (2 trong số đó bị chặn ở bước tạo vì chìa của nhà Apple đó không có quyền → phải bật trong giao diện).

2. **Bản ONGOING chỉ giữ khoảng 7 tháng gần nhất.** Đo trên một app có bật từ lâu: cửa sổ 426 ngày (2025-06-01 → 2026-07-31) chỉ có số ở **212 ngày**, mốc sớm nhất **2026-01-01**. Muốn xa hơn phải có bản ONE_TIME_SNAPSHOT **còn hiệu lực** — snapshot cũ hết hiệu lực thì API trả **0 dòng** (đã gặp). Vì vậy phần lịch sử xa chỉ còn tồn tại trong **file đã kéo về từ trước**; nó là tài sản không tái tạo được, đừng xoá và đừng ghi đè.

3. **Ngày ngoài phạm vi báo cáo phải để TRỐNG, không ghi 0.** Bản ghi cũ điền 0 cho cả trục ngày → file phủ 426 ngày mà nửa đầu toàn 0, trông y hệt "có đo và bằng 0"; ai làm so sánh cùng kỳ sẽ đọc thành "install = 0" thay vì "không có dữ liệu". `asc_pull.py` từ 23/08/2026 ghi ô trống cho ngày ngoài phạm vi và in ra số ngày bị để trống. **Đọc file cũ (kéo trước 23/08/2026) thì phải tự đối chiếu mốc `ONGOING data dates available` trước khi tin số 0.**

Hệ quả khi lập báo cáo YoY iOS: app mới bật báo cáo trong vòng 7 tháng **không có cùng kỳ năm trước** — phải khai là khuyết, tuyệt đối không lấy 0 làm nền so sánh.

## 9. Bẫy đọc số iOS — hai bẫy bổ sung (kiểm 28/10/2026)

> **Cập nhật:** 28/10/2026 | **Nguồn:** phiên phân tích UA/ASO iOS 09/07/2026 và 16/07/2026 (JP/VN/TW); số trên đĩa kiểm lại 28/10/2026; mã `tools/asc-mcp/src/index.ts` + `scripts/asc_pull.py`.
> Chỉ ghi hai bẫy chưa có ở §1–§8. Hai bẫy cùng nhóm đã có sẵn: Install/PPV > 100% ở §2.1, snapshot bị pin ngày tạo ở §1.1.

1. **Tỉ lệ PPV gộp 4 nguồn bị méo vì AppReferrer có PPV mà không có impression.** Ở bản pull API (`*_api_*.csv`), chỉ StoreSearch và Browse có chuỗi impression — không có file `Impression_iOS_AppReferrer` / `WebReferrer` kiểu `_api_` (bản xuất tay kiểu cũ thì có, nơi impression ≈ PPV: Nhật 01/2025–03/2026 là 30.098 impression so với 30.096 PPV) — trong khi PPV của cả 4 nguồn đều có. Chia tổng PPV 4 nguồn cho tổng impression thì phần PPV của AppReferrer không có mẫu số. Kiểm 28/10/2026 trên T7/2026 (`ProductPageView_*` và `Impression_*`, file `_api_ongoing_2026-07-01_2026-07-31.csv`): **Nhật** PPV gộp 80.544 (riêng AppReferrer **67.860**) / impression 271.448 = **29,7%**, trong khi riêng StoreSearch là 3.199 / 118.508 = **2,7%** (Browse 6,1%); Việt Nam 5,6% gộp so với 4,7% StoreSearch; Đài Loan 3,5% so với 3,6% — độ méo đổi theo lượng PPV AppReferrer của từng thị trường. PPV AppReferrer còn có thể đã đổi cách đếm (caveat trong báo cáo tuần ASO 16/07/2026). → PPV-rate chỉ dùng chỉ số **per-source** (StoreSearch, Browse); không báo PPV-rate hay install-CR gộp 4 nguồn.

2. **MCP `asc_get_analytics` cộng chồng instance — số tuyệt đối bị thổi ≈ 2×.** Bản ONGOING của Apple phát lại cùng một ngày dữ liệu qua nhiều instance chồng lấn (cùng `Date`, `processingDate` khác nhau). Apple quy định bản mới ghi đè bản cũ cho cùng `Date` và cấm gộp (xem `platform-data-apis.md` §1, mục "Chống trùng"); MCP lại đọc các instance trong khoảng `processingDate` (mặc định 14 cái gần nhất) rồi cộng thẳng mọi dòng, không khử trùng theo (ngày, nước, nguồn) — đọc mã `tools/asc-mcp/src/index.ts` (`fetchRowsForRequest` + nhánh `asc_get_analytics`) ngày 28/10/2026. Đo 16/07/2026: first-time download Nhật 01–14/07/2026 — MCP **3.876** so với số sạch **1.930** (≈ 2,0×); impression phình 2–6×, tăng theo độ sâu lịch sử (theo ghi chú phiên 16/07/2026, chưa gọi lại MCP để kiểm). Số sạch kiểm lại 28/10/2026 từ `Install_iOS_{StoreSearch,Browse,AppReferrer}_api_ongoing_2026-06-24_2026-07-14.csv`: 1.883 + 0 + 47 = 1.930. `asc_pull.py --access ongoing` giữ **bản mới nhất** cho mỗi khoá (ngày × nước × nguồn), đã kiểm khớp snapshot ở vùng chồng lấn 10–23/06/2026 — Nhật, install StoreSearch 1.929 = 1.929 (cả 4 nguồn 1.946 = 1.946, kiểm lại 28/10/2026; ghi ở báo cáo tuần ASO iOS Nhật 16/07/2026 của MA, `Reports/ASO/jp/2026/07/jp_aso_ios_20260716_organic-health-review_2026-07-w2.md`). → **Không dùng MCP làm số tuyệt đối**; chỉ để xem nhanh cơ cấu/tỷ trọng. Số tuyệt đối organic per-source lấy từ CSV `*_api_*.csv`.
