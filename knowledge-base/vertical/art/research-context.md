# Bối cảnh nghiên cứu — Ngành app tô màu (`art`)

> **Cập nhật:** 25/09/2026 | **Nguồn:** khung phương pháp do Leader MKT - LuongTD duyệt trong kế hoạch E6 (25/09/2026); danh sách file dữ liệu ngành kiểm trên đĩa ngày 25/09/2026 (`Raw Data/Market Metrics/art/2026/`); tên listing đối thủ lấy từ `competitors.md` cùng thư mục | **Yêu cầu bởi:** Leader MKT - LuongTD
> Phần riêng NGÀNH app tô màu mà researcher / research-scout / per-monet-specialist / strategic-consultant đọc lúc chạy. Đọc khi sản phẩm đang xét có `taxonomy.language = art` trong `config/projects.json`.
> **Lưu ý:** mọi mục dưới đây là **PHƯƠNG PHÁP** (cách tìm, cách tính, cách xếp loại). File này **không chứa số liệu thị trường nào** (downloads, doanh thu, retention, CR…) — không trích nó làm bằng chứng số; số phải lấy từ nguồn mà từng mục chỉ tới. Hai con số có mặt chỉ là số đếm kiểm chất lượng file / tên listing, có ghi ngày kiểm.

---

## Phạm vi áp dụng

- Sản phẩm khai `taxonomy.language = art` tại 25/09/2026: Artasy (`AA`). Thị trường của sản phẩm đọc ở `config/projects.json` → `markets`, không khai ở đây.
- Đối thủ + định danh cửa hàng: `competitors.md` (cùng thư mục).
- Ngành này **không** dùng bất cứ thứ gì trong `knowledge-base/vertical/ja/` (truy vấn học ngôn ngữ, JLPT, peer-voice người học tiếng Nhật).

## Playbook nghiên cứu thị trường

Chưa có playbook riêng cho ngành này. Yêu cầu kiểu "nghiên cứu thâm nhập thị trường [X]" → chạy **Mode B** thường của researcher. Playbook "Market-Learner Deep-Dive" là của ngành học ngôn ngữ, không áp dụng.

## Segment cần kiểm

> Type: Hypothesis | Confidence: ⚠️ Assumption | Source: kế hoạch E6 do Leader MKT - LuongTD duyệt 25/09/2026 — chưa có dữ liệu kiểm chứng

| # | Segment | Mô hình kiếm tiền cần kiểm | Cách kiểm |
|---|---|---|---|
| 1 | Tô màu tự do (free-form) — người dùng tự chọn màu, tô vùng/nét theo ý | Thuê bao (subscription) mở thư viện / tính năng | Đọc listing + danh sách IAP của từng app trong `competitors.md` trên hai store; đọc chữ trong đánh giá store về gói trả phí |
| 2 | Tô theo số (color-by-number) — gần thể loại puzzle | Chủ yếu quảng cáo (ad-monetized) | Như trên; thêm dấu hiệu quảng cáo trong đánh giá store (phàn nàn về quảng cáo) |

- Xếp một app đối thủ vào segment nào **phải kiểm trên store trước**, chưa làm tại 25/09/2026.
- Xếp hạng HVU theo bốn chiều của researcher (WTP / tần suất / retention / reachability) cho TỪNG segment riêng — không gộp hai segment vì mô hình kiếm tiền khác nhau.
- **Không dùng trẻ em làm persona** (kể cả khi đánh giá store nhắc tới trẻ em).

## Bộ truy vấn

Danh sách gốc theo ngôn ngữ (dùng cho web search nghiên cứu — **không phải** volume tìm kiếm ASO; volume đi đường AppTweak / Keyword Planner):

| Ngôn ngữ | Truy vấn |
|---|---|
| EN | "adult coloring app", "coloring book for adults", "color by number", "mindful coloring", "art therapy app", "digital coloring ipad" |
| DE | "Malbuch für Erwachsene", "Ausmalbilder" |
| FR | "coloriage adulte", "livre de coloriage" |
| VN | "tô màu", "app tô màu" |

Cách ghép vào các ô của researcher (phương pháp ghép, không phải truy vấn đã thử):

- **Học thuật** (ghép `[topic]`): "[topic] art therapy", "[topic] mindful coloring".
- **Báo cáo ngành** (ghép `[topic]`): "[topic] adult coloring app", "[topic] color by number".
- **Sizing** (ghép `[country]`): "[country] adult coloring app", "[country] coloring book for adults" + truy vấn bản địa ở bảng trên cho đúng ngôn ngữ thị trường.
- **Benchmark**: "adult coloring app" / "color by number" ghép "retention" hoặc "benchmark".
- **Hành vi**: "mindful coloring", "art therapy app", "digital coloring ipad" + truy vấn bản địa.

## Nhóm proxy

Chưa chốt nhóm proxy cho ngành. Khi niche không có dữ liệu: dùng **category store mà chính các app trong `competitors.md` đang nằm** (đọc cột `category` trong file AppTweak, xem mục Sizing), ghi rõ "proxy + khoảng cách có thể lớn". Không lấy "education apps" hay "language learning apps" làm proxy.

## Sizing

**Top-down (cách chính):**

1. Đọc `Raw Data/Market Metrics/art/<YYYY>/AppTweak/at_mi_market_share_*.csv`.
2. **Bỏ dòng trùng trước khi cộng.** Đã kiểm file tháng 08/2026 ngày 25/09/2026: có dòng trùng hệt nhau (876 dòng, 761 dòng khác nhau).
3. Cộng downloads theo đúng tổ hợp `store × device × country × category`. File tháng 08/2026 có `category` = `lifestyle`, `entertainment` (iOS) và `ALL` (Android) — `ALL` là toàn store, **không** phải category của ngành, không dùng làm mẫu số ngành.
4. Downloads category × tỷ phần của nhóm app tô màu trong category đó (cộng các app trong `competitors.md` + app nhà mình). Ghi rõ đây là **cận dưới** vì chỉ cộng app đã khai.

**Tốc độ tăng số lượt đánh giá** (`at_ratings_*`) chỉ dùng để **XẾP HẠNG** app với nhau — không quy đổi ra downloads hay số người dùng.

**Bottom-up:** chưa có nguồn đã kiểm cho thừa số "tỷ lệ người lớn có thói quen tô màu" theo thị trường → chưa dựng bottom-up; report phải ghi rõ thiếu thừa số này và nguồn cần tìm (khảo sát công khai theo quốc gia).

## Benchmark

Loại nguồn, theo thứ tự ưu tiên (phương pháp — chưa trích số nào):

1. **AppTweak category benchmarks** — `at_category_benchmarks_*.csv` (tỷ lệ chuyển đổi trên store theo category / keyword: impression → page view → tải). Đây là benchmark **store conversion**, không phải retention hay LTV.
2. **Bảng xếp hạng store** — `at_top_charts_*.csv` (vị trí theo category, theo ngày).
3. **Báo cáo công khai** (web) — cho retention / CAC / LTV của app tô màu hoặc category gần. Tier Aggregator/Blog → trần 🟡, không cấp ✅.

## Mùa vụ

**Chưa có mùa vụ nào được kiểm cho ngành này** (25/09/2026). Không viện dẫn "mùa cao điểm" hay urgency sự kiện khi lên offer / sale cho tới khi có dữ liệu theo ngày của chính ngành (downloads category theo ngày, xếp hạng store theo ngày) cho ít nhất một năm.

## Nguồn tiếng nói người dùng (peer-voice)

- Chưa có file peer-voice đã tuyển cho ngành này. **Không** dùng `references/peer-voice-*.md` — hai file đó là của người học tiếng Nhật.
- `Raw Data/Social Data/research_voice/art/` chưa có (kiểm 25/09/2026).
- Đánh giá store của đối thủ có trên đĩa ngày 25/09/2026 ở `Raw Data/Market Metrics/art/2026/Reviews/` (iOS của Lake, Google Play của Color Pop) — đọc CHỮ, phân theme, gắn độ tin.

## Định vị (strategic-consultant)

> Type: Observation | Confidence: 🟡 Likely | Source: tên listing trong `competitors.md` (tra trên App Store + Google Play ngày 10/09/2026)

- **Cụm category neo:** "Coloring Book" — 7/8 tên listing trong `competitors.md` (kể cả hai listing của app nhà mình) chứa cụm này; listing còn lại dùng "Coloring Games". Đây là quan sát về cách đặt tên, **chưa** phải bằng chứng cụm nào chuyển đổi tốt hơn — vẫn là biến A/B test.
- **Thị trường nguồn:** chưa có bằng chứng ngành này có người dùng ở thị trường A dùng listing ngôn ngữ B → mặc định một listing phục vụ đúng thị trường của nó. Có bằng chứng khác thì sửa ở đây.
- **Feature hero:** lấy danh sách feature từ KB của chính sản phẩm (`products/<MÃ>/knowledge-base/product/`), không khai ở tầng ngành.

## An toàn thương hiệu

- **"Mandala" chỉ được dùng như một kiểu hoạ tiết** (visual pattern). Không gắn ý nghĩa tâm linh / tôn giáo, không dùng góc "thiền định tôn giáo".
- Không đưa **tôn giáo**, **LGBTQ+**, **hôn nhân** vào persona, pain point, góc nội dung ở mọi thị trường (luật toàn cục trong `CLAUDE.md`).
- **Không dùng trẻ em làm persona.**
- Sản phẩm ngành này chưa có `brand-safety.md` riêng (kiểm `products/AA/knowledge-base/brand/` ngày 25/09/2026 — chỉ có `brand-voice.md`) → áp các dòng trên + luật toàn cục.
