# 🎯 Kế hoạch Thay đổi & Tracking UA — 4 app tiếng Nhật eUp

*Tài liệu sống (living tracker). Cập nhật cột **Trạng thái** mỗi kỳ review. Áp dụng skill `cmo-edtech` + `ua-campaign-review`.*

| Mục | Chi tiết |
|---|---|
| **Phạm vi** | 4 app: **Mazii (MA)**, **Migii JLPT (MJ)**, **HeyJapan (HJ)**, **Todaii Japanese (TJ)** — thuộc các BU khác nhau, cùng đấu một tệp nhu cầu tiếng Nhật |
| **Kênh** | ASA (Apple Search Ads) · UAC (Google App Campaigns) · Meta Ads |
| **Hai mục tiêu** | (1) **Giảm CPI** danh mục · (2) **Giảm cạnh tranh nội bộ** giữa 4 app → cải thiện UA toàn mảng tiếng Nhật eUp |
| **Ngày tạo** | 24/08/2026 |
| **Nguồn** | [[2026-08-20-asa-jp-keyword-audit-final]] · [[2026-08-22-uac-cannibalization-japan-4-apps]] · [[2026-08-24-ua-campaign-review-japan-4-apps-meta]] |
| **Tính chất** | Action cấp **toàn eUp** — 4 app thuộc các BU khác nhau, không thuộc chiến lược riêng của BU nào |

---

## 0. Đọc trước — 3 phát hiện định hình toàn bộ kế hoạch

Ba báo cáo trên ba kênh cho ra một bức tranh nhất quán. Ba kết luận dưới đây quyết định **vì sao** các hành động ở mục 3 được xếp như vậy — đọc trước khi thực thi bất kỳ dòng nào.

### 0.1 "Cạnh tranh nội bộ" có 3 hình thái — và gần như KHÔNG hình thái nào sửa bằng giảm bid

Đây là điểm chống trực giác quan trọng nhất. Trực giác "giảm giá thầu để 4 app bớt tự cạnh tranh" **sai trên cả ba kênh**:

| Kênh | Có bid war nội bộ không? | Hình thái cạnh tranh thật | Cách sửa đúng |
|---|---|---|---|
| **UAC** | ❌ **Không** — đã chứng minh (417 ngày, sai phân bậc 1, không cặp app nào có tương quan dương có ý nghĩa) | Trùng **nhu cầu** — 99,8% chi đi lạc dồn vào một lane `EXAM_JLPT` | Gỡ cụm HOOK luyện thi khỏi HJ/TJ/MA, đưa về đúng chủ lane; **không** giảm bid |
| **Meta** | ❌ Chưa có bằng chứng | **Audience overlap** (cần đo) + **asset trùng nguyên văn** TJ×HJ tại US | Đo overlap, xoá asset trùng, phân vai bản sắc |
| **ASA** | ✅ **Có thật** — kênh duy nhất đấu từ khoá thủ công | Chỉ ở **cross-brand keyword** (app này bid tên brand app eUp kia) + generic dùng chung | Rút cross-brand ngay; đổi bid **chỉ nơi ceiling đang chạm** |

> **Hàm ý:** Mục tiêu "giảm cạnh tranh nội bộ" được thực hiện bằng **dọn overlap tín hiệu (asset/keyword/lane) + phân vai bản sắc app**, KHÔNG bằng cắt giá thầu. Cắt bid ở kênh tự động (UAC/Meta) chỉ nhường hiển thị cho đối thủ ngoài mà không thu lại gì (SOV của eUp ở một thị trường = hàm của tổng chi eUp).

### 0.2 Giảm CPI đến từ chất lượng + kỷ luật learning phase, không từ giảm giá

| Kênh | Đòn bẩy giảm CPI thật |
|---|---|
| **Meta** | Thoát learning phase (gom ngân sách, để mỗi tài sản chạy ≥15 ngày / ~50 conv), refresh creative đã mòn, **không cắt tài sản mới quá sớm** (44% tài sản chạy ≤7 ngày là nhóm CPI tệ nhất — vì chưa thoát learning phase, không phải creative kém) |
| **UAC** | Dồn chi HOOK luyện thi về đúng chủ lane Migii JLPT — MJ mua nhu cầu này ở CPC 963 vs 2.161 của 3 app kia (**2,24x**) → cùng ngân sách được **+143% click** |
| **ASA** | Nhóm "không phải vấn đề bid" ($3.684 = 36% chi) — ceiling dư dả, đổi bid vô nghĩa; sửa **ngân sách/targeting/match type** |

### 0.3 Điểm giao thoa 2 mục tiêu — nước đi không đánh đổi (ưu tiên #1)

**Dồn cụm HOOK JLPT về Migii JLPT trên UAC** vừa giảm cạnh tranh nội bộ (bớt overlap lane `EXAM_JLPT`) **vừa** giảm CPI danh mục (MJ mua rẻ hơn 2,24x). Bản sắc sản phẩm và hiệu quả mua media chỉ về cùng một hướng → làm trước, làm chắc.

---

## 1. Cổng điều kiện — phải chốt trước khi dịch chuyển bất kỳ đồng ngân sách nào

Có hai loại việc. **Loại A (dọn dẹp bản sắc)** đúng trong mọi kịch bản → làm ngay, không chờ. **Loại B (dịch chuyển ngân sách)** phải qua cổng dữ liệu dưới đây trước.

| # | Cổng | Vì sao chặn | Chặn hành động nào |
|:--:|---|---|---|
| **G1** | **LTV/ARPU theo thị trường × phiên bản** | Chưa có → mọi quyết định "chuyển tiền sang thị trường/app rẻ CPI" là mù | M-06 (scale ID), A-03/A-05 (ASA tăng), mọi tái phân bổ |
| **G2** | **Xác nhận định hướng UA của Migii JLPT** — MJ đang thu hẹp (16,5%→12,0% ngân sách UAC, gần như rút khỏi KR). Chủ ý hay trôi dạt? | Quyết định HOOK thu về **có** chuyển cho MJ (nếu MJ giữ lane luyện thi) hay **không** (mỗi app tự về lane P0) | Đích đến của U-01…U-06 |
| **G3** | **Cấu hình conversion 4 app đang đếm khác nhau** (lệch tới 12,9x giữa 2 cách suy click) | Chưa thống nhất → không được dùng CPI so hiệu quả chéo app | Mọi so sánh chéo app dùng CPI |

> **Loại A làm ngay bất kể G1/G2/G3:** gỡ cụm HOOK khỏi HJ/TJ/MA (sai bản sắc trong cả hai kịch bản G2), rút cross-brand ASA, xoá asset trùng nguyên văn, sửa cấu hình conversion (G3 chính là một action — U-10).

---

## 2. Bảng theo dõi mục tiêu (North Star của kế hoạch)

| Chỉ số | Baseline (nguồn) | Mục tiêu | Kênh | Cập nhật gần nhất |
|---|---|---|---|:--:|
| **CPI Đài Loan/tháng** | ~14.000 (đang xấu đi đều) | **≤ 12.000** | Meta | _(chưa đo lại)_ |
| **Chi ngoài bản sắc (P2) UAC** | 12,0% ngân sách (~$18.100/năm) | **< 5%** (cắt ~$15.500/năm) | UAC | _(chưa đo lại)_ |
| **% tài sản Meta chạy ≤ 7 ngày** | 44% | **< 25%** | Meta | _(chưa đo lại)_ |
| **% ad set Meta có 3–5 creative** | 27% | **≥ 60%** | Meta | _(chưa đo lại)_ |
| **CPI lát Migii JLPT · JP · iOS** | 12.316 (IPM 3,37) | **≤ 9.000 (IPM ≥ 4,4)** | Meta | _(chưa đo lại)_ |
| **Chi ASA "không phải vấn đề bid"** | $3.684 (36% chi, JP $1.451) | Có chẩn đoán root-cause + hành động | ASA | _(chưa đo lại)_ |
| **CPC lane EXAM_JLPT — 3 app không phải chủ lane** | 2.161 (vs MJ 963) | Chuyển HOOK → MJ; +143% click cùng ngân sách | UAC | _(chưa đo lại)_ |

---

## 2.1 Mục tiêu tách theo từng app

Hai đích chung được quy về **hai chỉ số mỗi app**, để theo dõi ai đang kéo lùi và ai đã đạt — thay vì chỉ nhìn số danh mục:
- **🎯C · CPI (Meta)** — trần CPI của riêng app (chặn đà tăng / giữ mức tốt).
- **🛡️K · % chi ngoài bản sắc (UAC P2)** — phần chi rơi vào lane KHÔNG phải P0/P1 của app = chi lấn sang lane app anh em. Thấp = ở đúng lane = bớt cạnh tranh nội bộ.

*Baseline lấy theo cửa sổ 28 ngày gần nhất (27/07–23/08/2026); mốc đặt bám baseline + benchmark báo cáo, không bịa số. Dashboard live cập nhật hai chỉ số này mỗi tuần: [[ua-japan-4apps-tracker]].*

| App | Bản sắc P0 | CPI 28d | 🎯 Mục tiêu CPI | P2 gần nhất | 🛡️ Mục tiêu P2 | Vai trò trong cạnh tranh nội bộ | Action chính |
|---|---|--:|--:|--:|--:|---|---|
| **MA** Mazii | Từ điển · Dịch · Kanji | **17.703** ↗ xấu đi | **≤ 12.000** | 26% | **≤ 15%** | Lấn ra ngoài bản sắc nhiều nhất (EXAM/READING/BEGINNER…) | M-01, M-05, A-02, U-07 |
| **MJ** Migii JLPT | Luyện thi JLPT | **4.439** ✅ tốt nhất | giữ **≤ 5.000**; lát JP·iOS **≤ 9.000** | 0% | giữ **≤ 5%** | **Chủ lane luyện thi** — là *nạn nhân* bị 3 app kia lấn, không phải thủ phạm | M-04, A-01, U-09 (G2) |
| **TJ** Todaii Japanese | Đọc báo · Nghe hiểu | — *(gần như không chạy Meta)* | **≤ 9.000** sau khi gom đủ volume | 28% | **≤ 10%** | Lấn luyện thi của MJ mạnh nhất trên UAC (218tr HOOK) | M-02, U-03/04/05/06, U-08 |
| **HJ** HeyJapan | Nhập môn · Kana · Giao tiếp | **11.333** — chuẩn TW | giữ **≤ 10.000** | 10% | **≤ 5%** | Còn ít chi ngoài bản sắc; creative TW khoẻ → làm chuẩn | M-05, U-01/02, U-08 |

> **Đọc bảng:** MA gánh cả hai vấn đề (CPI xấu nhất **và** lệch bản sắc nhất) → điểm nóng số một. MJ ngược lại — sạch cả hai, cần *bảo vệ* lane luyện thi khỏi 3 app kia (đó là lý do U-01…U-06 gỡ HOOK khỏi HJ/TJ/MA). TJ hầu như không có mặt trên Meta nhưng lấn UAC nhiều nhất → việc của TJ nằm ở UAC (dọn lane) chứ không phải Meta. HJ gần đạt — giữ vai chuẩn creative.

---

## 3. Registry hành động (tracker chính)

**Quy ước cột:** `Mục tiêu` = 🎯C (giảm CPI) / 🛡️K (giảm cạnh tranh nội bộ) / 📊M (đo lường/unblock). `Ưu tiên` theo severity `ua-campaign-review`: 🔴 Critical · 🟠 High · 🟡 Medium. `Trạng thái`: ⬜ Chưa bắt đầu · 🟦 Đang làm · ✅ Xong · ⏸️ Chờ cổng.

### 3.1 UAC — dọn overlap nhu cầu (lane EXAM_JLPT)

| ID | Ưu tiên | App | TT | Hành động | Đòn bẩy | Mục tiêu | KPI / mốc | Owner | TT |
|---|:--:|---|---|---|---|:--:|---|---|:--:|
| **U-01** | 🔴 | HJ | KR | Gỡ cụm `시험/JLPT 대비/합격` khỏi 2 campaign *Khoá học* + *Tính năng* | Sửa asset text (KHÔNG giảm bid) | 🛡️K | Chi đi lạc $580/30d → $0; campaign mới mở 18/06 đang scale, sửa sớm rẻ hơn | HJ BU | ⬜ |
| **U-02** | 🔴 | HJ | TW | Gỡ `JLPT模擬 / 完整學習 JLPT 考試技能 / 透過詳細模擬測驗提升 JLPT 分數` | Sửa asset text | 🛡️K | $291/30d → $0 | HJ BU | ⬜ |
| **U-03** | 🟠 | TJ | TW | Gỡ `JLPT完全網羅 / 一発合格 / 模擬試験 / 題庫` | Sửa asset text | 🛡️K | $161/30d → $0 | TJ BU | ⬜ |
| **U-04** | 🟠 | TJ | US | Gỡ `100+ JLPT mock tests`, `Practice JLPT exam 2026`, `Pass JLPT Faster Today`, `Ready for JLPT? Practicing now` | Sửa asset text | 🛡️K | $127/30d → $0 | TJ BU | ⬜ |
| **U-05** | 🟠 | TJ | TH | Chuyển **toàn bộ** ngân sách TH sang lane đọc-nghe của chính TJ (100% ngân sách TH đang nằm ở lane luyện thi) | Đổi định hướng asset | 🛡️K | $114/30d về đúng lane TJ | TJ BU | ⬜ |
| **U-06** | 🟡 | TJ | JP | Gỡ `JLPT集中試験対策 / 一発合格へ` (gộp vào đợt sửa copy chung) | Sửa asset text | 🛡️K | $55/30d → $0 | TJ BU | ⬜ |
| **U-07** | 🟠 | 4 app | Toàn bộ | Phân biệt copy lane **P1** (VOCAB/KANJI/GRAMMAR/WORK_JOB/TRAVEL): mỗi app nói rõ **phương thức**. Cấm cụm trần "học từ vựng tiếng Nhật" | Quy ước copy — **không chuyển tiền** | 🛡️K | VOCAB US ($7.074, MA+HJ đang chạy) ưu tiên đầu | 4 BU + MKT | ⬜ |
| **U-08** | 🟠 | TJ, HJ | US | Xoá 5 asset **trùng nguyên văn** + 3 cặp gần trùng (Tomo↔Shibi…). CONVERSATION là P0 của HJ (giữ), P1 của TJ → TJ viết lại gắn nội dung đọc/video | Sửa asset text | 🛡️K | Chi asset trùng $1.417 → 0 chuỗi trùng | TJ + HJ BU | ⬜ |
| **U-09** | 🔴 | MJ | — | **[CỔNG G2]** Chốt định hướng UA của Migii JLPT trước khi định đích đến của HOOK thu về | Quyết định BU | 📊M | Trả lời: giữ/mở rộng lane luyện thi ↔ rút khỏi UAC | Migii BU lead | ⏸️ |
| **U-10** | 🔴 | 4 app | — | **[CỔNG G3]** Thống nhất **một** conversion action chính = `first_open`/install cho cột báo cáo chính; in-app event làm cột phụ | Sửa cấu hình conversion | 📊M | Tỷ lệ lệch 2 cách suy click về ~1x | MKT Ops + 4 BU | ⬜ |

### 3.2 Meta — giảm CPI qua learning phase + creative

| ID | Ưu tiên | App | TT | Hành động | Đòn bẩy | Mục tiêu | KPI / mốc | Owner | TT |
|---|:--:|---|---|---|---|:--:|---|---|:--:|
| **M-01** | 🔴 | MA, MJ, HJ | TW | Chặn đà tăng CPI Đài Loan mọi phiên bản. So lứa creative mới vs cũ (chung nhà SX?), lấy **HJ TW iOS làm chuẩn** (CPI 9–13k). Giảm ngân sách `TW 2` của MA (active, 50,3tr, CPI 17.144) | Creative + ngân sách + kiểm tra overlap | 🎯C 🛡️K | CPI TW/tháng ≤ 12.000 | MKT + 3 BU | ⬜ |
| **M-02** | 🔴 | TJ | US→? | Gom ngân sách TJ về 1–2 ad set, mỗi ad set 3–5 creative tốt nhất (`kawasou 1/2.mp4` IPM 5,94–7,98). Cắt tài sản nhận <100k. Nếu không đủ ~50 conv/tuần → thu về Đài Loan (CPM = 1/3 Hoa Kỳ) | Gom ngân sách (thoát learning phase) | 🎯C | CPM < 80.000; mỗi tài sản chạy liên tục ≥ 15 ngày | TJ BU | ⬜ |
| **M-03** | 🟠 | 4 app | Toàn bộ | Kỷ luật learning phase: ít tài sản hơn, mỗi tài sản đủ ngân sách chạy ≥ 15 ngày (~50 conv) mới phán xét. Không tắt tài sản mới vì CPI cao trong vài ngày đầu | Quy trình vận hành (ongoing) | 🎯C | % tài sản chạy ≤ 7 ngày: 44% → < 25% | MKT (chính sách) | ⬜ |
| **M-04** | 🟠 | MJ | JP · iOS | Đưa creative mới chất lượng cao vào (lát 264tr, tài sản >60 ngày gánh 72% chi nhưng IPM ~3,0). Dùng nhóm 31–60 ngày (IPM 7,3) làm mẫu. Bật lại tài sản CPI thấp đang tắt: `Advantage+ app campaign 10/31/2024`, `booking tháng 5_hiyu`, `LinLin`, `Saiwa` (nếu tắt vì hết ngân sách) | Refresh creative + reactivate | 🎯C | IPM lát ≥ 4,4; CPI lát ≤ 9.000 | Migii BU | ⬜ |
| **M-05** | 🟠 | HJ, MA | Toàn bộ | Bổ sung creative vào ad set đơn creative. **HJ trước** (55% chi app qua ad set đơn creative) → **MA** (62% số ad set) | Đa dạng creative/ad set | 🎯C | Ad set có 3–5 creative: 27% → ≥ 60% | HJ + MA BU | ⬜ |
| **M-06** | 🟡 | MJ | ID · Android | **[CỔNG G1]** Cân nhắc tăng ngân sách (CPI ~1.200 rẻ nhất, ổn định 14 tháng) — **chỉ sau khi** đối chiếu LTV/ARPU user Indonesia | Tăng ngân sách (scale winner) | 🎯C | Sau G1: kế hoạch scale có LTV hậu thuẫn | Migii BU | ⏸️ |

### 3.3 ASA — rút cross-brand + đổi bid đúng nơi binding

| ID | Ưu tiên | App | TT | Hành động | Đòn bẩy | Mục tiêu | KPI / mốc | Owner | TT |
|---|:--:|---|---|---|---|:--:|---|---|:--:|
| **A-01** | 🔴 | MJ | HK, VN | **Rút ngay cross-brand nội bộ** (không đàm phán cap): MJ bid `todaii japanese` HK ($7.47 — brand của TJ); rà `kanji` VN trùng Mazii | Tắt hẳn (bid không liên quan) | 🛡️K | 0 keyword bid tên brand app eUp khác | Migii BU | ⬜ |
| **A-02** | 🟠 | 4 app | Toàn bộ | Giảm/Rút **68 dòng ($1.194)** nơi Max CPT/Target CPA **đang chạm** (headroom ≥30% hoặc Maximize Conversions) — đổi bid có tác dụng thật. VD giảm sâu MJ TW `日文單字` ($133,46, headroom thấp → giảm nhẹ vô nghĩa, cần giảm sâu/tắt) | Giảm Max CPT / Target CPA | 🎯C 🛡️K | Chi 68 dòng về đúng hướng cap | 4 BU | ⬜ |
| **A-03** | 🟠 | 4 app | JP là điểm nóng | **"Không phải vấn đề bid" ($3.684, 36%)** — ceiling dư dả, đổi bid vô nghĩa. Rà **ngân sách/match type/geo-device targeting**. JP 59% chi ($1.451) gồm cả `mazii` (MA tự bid brand $468, headroom 2,3%) và `jlpt` (MJ $235, headroom 0,5%) — đúng hướng nhưng bid không chặn | Ngân sách + targeting (KHÔNG bid) | 🎯C | Mỗi dòng lớn có chẩn đoán root-cause thật | 4 BU + MKT Ops | ⬜ |
| **A-04** | 🟠 | HJ | TW | HeyJapan 13 kw **Maximize Conversions**: Target CPA vừa là bid vừa là cap. **Tăng** Target CPA `學習 日語` ($102,96, đang $1,00); **giảm** `學日文` ($147,83 — TJ đúng tier hơn) | Điều chỉnh Target CPA | 🎯C 🛡️K | CPA về đúng hướng; nhường `學日文` cho TJ | HJ BU | ⬜ |
| **A-05** | 🟡 | TJ | US | **[CỔNG G1]** Tăng 3 dòng ($134) nơi ceiling **đang chạm** & đúng hướng: `japanese word` ($19,57, headroom 36,7%) — chỉ tăng sau khi LTV xác nhận | Tăng Max CPT | 🎯C | Sau G1: SOV↑ có LTV hậu thuẫn | TJ BU | ⏸️ |
| **A-06** | 🟡 | 4 app | Toàn bộ | Theo dõi/test **246 dòng ($673)** mẫu nhỏ hoặc external đang thắng — chưa hành động, gom dữ liệu | Monitor | 📊M | Đủ mẫu (≥20 install) → phân loại lại | 4 BU | ⬜ |

### 3.4 Cross-cutting — mở khoá dữ liệu (prerequisites)

| ID | Ưu tiên | Hành động | Mục tiêu | Chặn action | Owner | TT |
|---|:--:|---|:--:|---|---|:--:|
| **X-01** | 🔴 | Bổ sung **LTV/ARPU theo thị trường × phiên bản** (cổng G1) | 📊M | M-06, A-03, A-05, mọi tái phân bổ | BO / Data + MKT | ⬜ |
| **X-02** | 🟠 | Xác nhận **nguồn sản xuất creative Đài Loan** của MA & MJ — có chung nhà cung cấp không (giải thích lứa mới kém lứa cũ) | 🎯C | M-01 | MA + Migii BU | ⬜ |
| **X-03** | 🟠 | Xác nhận **trạng thái app Android của HJ & TJ** — chủ đích hay khoảng trống vận hành | 📊M | Phạm vi M-02/M-05 | HJ + TJ BU | ⬜ |
| **X-04** | 🟠 | Đo **overlap tệp user thật** giữa 4 app (Firebase/AppsFlyer audience overlap) — validate cannibalization phía user, không chỉ tín hiệu | 🛡️K | M-01 (Meta overlap), xác nhận UAC | MKT Ops + Data | ⬜ |
| **X-05** | 🟠 | Xin **export UAC không lọc trạng thái** (gồm ads đã tắt/xoá) để đo đúng lịch sử (data hiện lệch về "sống sót") | 📊M | Độ tin cậy phân tích UAC sau này | MKT Ops | ⬜ |

---

## 4. Lộ trình theo sprint

Nguyên tắc: **Loại A (dọn bản sắc) không chờ cổng; Loại B (dịch chuyển ngân sách) chờ G1/G2.** Không sprint nào giảm tổng chi thị trường hay giảm bid ở kênh tự động.

### Sprint 0 — Tuần 1 (25–31/08): Unblock + dọn dẹp không hối tiếc
- **U-10** sửa cấu hình conversion (G3) · **U-01, U-02** gỡ HOOK KR/TW HeyJapan (đang scale — sửa sớm rẻ nhất) · **U-08** xoá asset trùng US · **A-01** rút cross-brand ASA.
- Mở cổng: **U-09** (G2 — hỏi Migii BU), **X-01** (G1 — yêu cầu LTV/ARPU), **X-03, X-05** (data requests).

### Sprint 1 — Tuần 2–4 (01–21/09): Sửa hiệu quả
- Gỡ HOOK còn lại: **U-03, U-04, U-05, U-06** · Quy ước phân biệt copy P1: **U-07**.
- Meta: **M-01** chặn CPI TW · **M-02** gom Todaii · **M-04** refresh Migii JP iOS + bật lại tài sản CPI thấp.
- ASA: **A-02** đổi bid nơi binding · **A-04** Target CPA HeyJapan TW.
- Data: **X-02** (nguồn creative TW), **X-04** (overlap user).

### Sprint 2 — Tuần 5–8 (22/09–19/10): Cấu trúc + scale (sau khi qua cổng)
- Meta: **M-03** kỷ luật learning phase (ongoing) · **M-05** bổ sung creative ad set đơn.
- ASA: **A-03** rà budget/targeting nhóm "không phải bid" (JP trước) · **A-06** gom mẫu test.
- **Sau G1 (LTV/ARPU):** **M-06** (scale ID Android), **A-05** (tăng ASA Todaii US).
- **Sau G2:** định đích đến cuối cho HOOK thu về (chuyển MJ nếu MJ giữ lane, hoặc mỗi app tự về P0).

---

## 5. Nhịp review & quản trị

- **Chủ tài liệu:** MKT Ops. Đây là **tracker duy nhất** cho đợt tối ưu UA 4 app tiếng Nhật.
- **Nhịp:** review 2 tuần/lần cùng nhịp báo cáo marketing tháng; cập nhật cột **Trạng thái** + bảng mục 2.
- **Cách cập nhật:** mỗi review, đo lại các chỉ số mục 2 (điền cột "Cập nhật gần nhất"), đổi trạng thái action, ghi chú chặn nếu có.
- **Quy tắc vàng (từ `ua-campaign-review`):** không đánh giá tài sản trong learning phase; không giảm bid ở UAC/Meta vì lý do "tránh tự cạnh tranh"; 1 test = 1 biến; chỉ so CPI cùng thị trường + cùng phiên bản (hoặc so một lát với chính quá khứ).

### Nhật ký thay đổi
| Ngày | Người | Thay đổi |
|---|---|---|
| 24/08/2026 | MKT | Tạo tracker từ 3 báo cáo ASA/UAC/Meta |

---

## Related
- [[2026-08-20-asa-jp-keyword-audit-final]] — ASA keyword audit (581 dòng, bid_headroom)
- [[2026-08-22-uac-cannibalization-japan-4-apps]] — UAC cannibalization (14 lane nhu cầu)
- [[2026-08-24-ua-campaign-review-japan-4-apps-meta]] — Meta CPI theo số ngày chạy thực tế
