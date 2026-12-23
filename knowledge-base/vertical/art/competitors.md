# Insights — Đối thủ cạnh tranh (Competitors) — ngành app tô màu

> **Cập nhật:** 28/10/2026 | **Nguồn:** danh sách tên do Tam KTM cung cấp trong Teams ngày 09/09/2026, trả lời yêu cầu của Lương TD ("và file dtct, chỉ cần tên dtct là được"); định danh cửa hàng do Claude tra và đối chiếu trên App Store + Google Play ngày 10/09/2026; bảng kệ hàng 30 cửa hàng đo ngày 14/09/2026 qua AppTweak, bổ sung 21/09/2026; 8 đối thủ tìm thêm từ báo cáo hoạt động Giáng sinh 2025 ngày 04/10/2026, định danh iOS tra bằng iTunes lookup (cửa hàng US) ngày 04/10/2026, đưa vào file này 28/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> File này khai báo danh sách và định danh, cộng một lát đo hiện diện trên kệ hàng (§Ai đang thật sự chiếm kệ) và 8 ứng viên tìm thêm ngày 04/10/2026 (§Đối thủ tìm thêm). Chưa chấm mức độ đe doạ, chưa so tính năng, chưa so giá.

---

## Vì sao danh sách này sống ở đây

Đối thủ và thị phần là **dữ liệu dọc ngành**, khai ở gốc repo chứ không nằm trong thư mục sản phẩm (`config/data_scopes.json` → `Market Metrics` scope `vertical`; cùng khuôn với `knowledge-base/vertical/ja/competitors.md`).

Ngành ở đây là **app tô màu / sáng tạo**, khác ngành học ngôn ngữ của 13 sản phẩm còn lại, nên là một thư mục dọc ngành riêng.

**Mã sản phẩm đã chốt: `AA`** (Leader MKT chốt 10/09/2026). Mã thư mục dọc ngành `art` phải khớp `taxonomy.language` khai cho `AA` trong `config/projects.json` — sản phẩm này **chưa được khai vào đó**, nên nếu khai mã ngành khác `art` thì đổi tên thư mục này theo.

## Sản phẩm nhà mình trong ngành này

| Mã | Sản phẩm | iOS | Android |
|---|---|---|---|
| **AA** | Artasy | `6744361460` — Cozy Coloring Book · ARTASY COMPANY LIMITED · bundle `com.eup.artasy` | `com.eup.artasy` — Adult Coloring Book · nhà phát hành ARTASY · 50K+ |

## Danh sách đối thủ

Tên do team chốt 09/09/2026. Định danh cửa hàng tra ngày 10/09/2026.

| # | Tên | iOS | Android |
|---|-----|-----|---------|
| 1 | **Lake** | `1183717726` — Lake: Coloring Book for Adults · Lake d.o.o. · bundle `com.lake.coloring` · 4,62★ / 81.492 đánh giá | không có |
| 2 | **Pigment** | `1062006344` — Adult Coloring Book - Pigment · Pixite Inc. · bundle `com.pixite.pigment` · 4,59★ / 216.742 đánh giá | không có |
| 3 | **Color Pop** | `1517805311` — Color Pop: AI Coloring Book · MWM · bundle `com.mwm.procolor` · 4,76★ / 749.324 đánh giá | `com.mwm.procolor` — Color Pop - Fun Coloring Games · MWM · 10M+ |
| 4 | **Bloom Coloring** | không có | `com.bloom.coloringbook` — Adult Coloring Book - Bloom · Koi Apps · 50K+ |
| 5 | **Infinity Coloring** | `6752579720` — Infinity Coloring Book · Infinitefy OU · bundle `colorzoom` · 4,55★ / 1.353 đánh giá | không có |

Đây là danh sách đầy đủ tại thời điểm chốt. Thêm hoặc bớt thì sửa ở đây, đừng dựng danh sách thứ hai ở file khác.

## Cách xác định định danh — để lần sau không phải tra lại

- **Color Pop** là cặp iOS–Android chắc chắn: hai cửa hàng dùng **cùng một bundle** `com.mwm.procolor`, cùng nhà phát hành MWM.
- **Lake, Pigment, Infinity Coloring — chỉ có iOS.** Đã thử package trùng bundle iOS, các biến thể tên package, và trang nhà phát hành trên Play; không có kết quả nào.
- **Bloom Coloring — chỉ có Android.** Nhà phát hành Koi Apps có 6 app trên Play và chỉ một app tô màu là `com.bloom.coloringbook`; không tìm thấy app tô màu nào của họ trên App Store.

**Hai cái bẫy trùng tên — đừng gắn nhầm:**

- Trên Play có app tên **"Infinity Coloring Book" của Gizmotron LLC** (10+ lượt tải). **Khác nhà phát hành**, không phải bản Android của Infinity Coloring ở bảng trên.
- Trên Play cũng có **"Pigment - Daily Color Puzzle" của CatLaboratory** (10K+) và vài app tên "Color Pop" của nhà khác (BNT global, LoveColoring Game, Smart Experiences...). Bảng trên chọn app **nổi bật nhất đúng tên** trong ngành tô màu; nếu team nhắm app khác thì sửa lại.

## Cách kéo dữ liệu đối thủ

Danh mục công cụ dọc ngành hiện **chỉ có AppTweak** — không có Sensor Tower:

```
python scripts/apptweak_pull.py --apps <app-id-ios hoặc package-android> --countries us --pull <nhóm> --start ... --end ...
```

Lệnh nhận id gõ trực tiếp, không cần khai thêm config nào.

> `config/sensortower-apps.json` là sổ cũ của Sensor Tower — **đừng thêm đối thủ Artasy vào đó**, sẽ khai một nguồn không dùng được.

## Ai đang thật sự chiếm kệ — đo 30 cửa hàng, 14/09/2026

Bảng dưới đếm số cửa hàng mà mỗi app lọt top-10 kết quả tìm kiếm cho **cụm từ bản ngữ** của ngành
(`coloring book`, `adult coloring`, `malbuch`, `coloriage`, `libro para colorear`, `kleurboek`,
`kolorowanka`, `раскраска`, `boyama kitabı`, `塗り絵`, `컬러링북`, `livro de colorir`,
`libro da colorare`, `tô màu`), trên 30 cửa hàng có dữ liệu. Nguồn: `at_exact_searches_*` trong
`Raw Data/Market Metrics/art/2026/AppTweak/`, gộp lại thành
`products/AA/Audited/research/shelf_by_country_AA_2025-10_2026-09.csv` (388 dòng) bằng
`python scripts/market_signal_scan.py --product AA --start 2025-10-01 --end 2026-09-20`.

| App | Nhà phát hành | Bundle | Số cửa hàng lọt top-10 | Điểm / lượt đánh giá |
|---|---|---|---:|---|
| Happy Color® – Colouring Games | X-Flow | `com.coloring.color.number.ios` | 30/30 | 4,8★ / 419.647 |
| Zen Color - Color By Number | Oakever Games | `happy.paint.color.coloring.number` | 19/30 | 4,8★ / 44.155 |
| Adult Colouring Book - Pigment | Pixite Inc. | `com.pixite.pigment` | 13/30 | 4,5★ / 18.054 |
| Colouring Book for Me | Mosaic S.r.l. | `com.apalonapps.clrbook` | 11/30 | 4,5★ / 6.090 |
| Colouring Book for Adults | Advanced Studio LLC | `com.advancedstudios.colormania` | 9/30 | 4,2★ / 138 |
| Adult Colouring | Adult Coloring Book Apps, LLC | `com.wtfapps.apollo5` | 9/30 | 4,8★ / 19 |
| Paint by Number Coloring Games | Oakever Games | `com.paint.bynumber` | 8/30 | 4,7★ / 3.936 |
| Recolor: Colouring Book | Sumoing Ltd | `com.sumoing.ReColor` | 8/30 | 4,3★ / 10.793 |
| Pixel Art - Colour by Numbers | Easybrain Ltd | `com.europosit.pixelcoloring` | 7/30 | 4,7★ / 18.680 |

**Ba điều bảng này nói mà danh sách tên ở trên không nói:**

1. **Danh sách 5 đối thủ team chốt không trùng với đội hình đang chiếm kệ.** Trong 388 dòng đo được:
   Pigment xuất hiện 21 dòng, Lake 5, Color Pop 2, Infinity Coloring 1, Bloom Coloring 0. Bốn app
   chiếm kệ nhiều nhất — Happy Color, Zen Color, Colouring Book for Me, Recolor — **chưa có tên
   trong danh sách**. Đây không phải lỗi của danh sách: nó được chốt bằng tên do team nêu, còn
   bảng này đo bằng kết quả tìm kiếm thật.
2. **Đội hình chiếm kệ là app tô màu THEO SỐ, không phải tô màu tự do.** Happy Color, Zen Color,
   Paint by Number, Pixel Art đều là dạng điền số. Artasy là tô màu tự do — cùng một ô kết quả
   tìm kiếm nhưng khác cách chơi, nên so tính năng trực tiếp với chúng sẽ lệch.
3. **Artasy xuất hiện đúng 1 lần trong 388 dòng** (cửa hàng Thuỵ Sĩ, cụm `malbuch`, không có thứ
   hạng bảng xếp hạng). Đây là cách đọc khác của cùng một sự việc đã ghi ở báo cáo trước
   ("không lọt tìm kiếm ở 48/49 cửa hàng"), lần này đo trên từ bản ngữ chứ không chỉ từ tiếng Anh.

**Đánh giá người dùng của ngành, theo cửa hàng nước** — 25.233 đánh giá có chữ của 10 app, trên
40 cửa hàng, kéo ngày 21/09/2026 bằng `python scripts/store_reviews_rss_pull.py --product AA
--apps <danh sách id> --countries <danh sách nước>`, lưu ở
`Raw Data/Market Metrics/art/2026/StoreReviews/`. Đây là nguồn định tính lớn nhất hiện có cho
ngành này: đánh giá của chính Artasy chỉ có 69 cái trên iOS và 209 trên Play, quá mỏng để đọc
theo nước. Chủ đề lặp lại nhiều nhất trong nhóm 1–2★ ở mọi cửa hàng là tường phí và quảng cáo
xen ngang (`pay`, `free`, `subscription`, `ads` / `abo` / `pagar`, `anuncios`, `gratis`).

## Đối thủ tìm thêm ngày 04/10/2026 — chưa vào danh sách chính thức

Báo cáo hoạt động Giáng sinh 2025 của đối thủ (Leader MKT yêu cầu ngày 04/10/2026, mở rộng ra ngoài các app đã có) tìm thêm 8 app chưa có ở bảng trên: 5 app tô màu/tô số và 3 app thiền/self-care (đối thủ gián tiếp). Đây là ứng viên, chưa phải danh sách chính thức; việc chốt vẫn là quyết định của team. Định danh iOS tra bằng iTunes lookup (cửa hàng US) ngày 04/10/2026; chưa tra bản Android vì lượt nghiên cứu chỉ phủ App Store US.

| # | Tên | Nhóm | iOS | Android |
|---|-----|------|-----|---------|
| 1 | **Dazzly** | tô theo số kiểu kim cương | `1318233975` — Dazzly: Color by Number Game · GEODE · bundle `com.coeurdejeu.dazzly` · 4,74★ / 271.085 đánh giá | chưa tra |
| 2 | **Paint.ly** | tô màu/tô số | `1441501929` — Paint.ly: Color by Number · PICFUN TECH LIMITED · bundle `com.picfun.paintbynumber.color` · 4,69★ / 148.757 đánh giá | chưa tra |
| 3 | **Tayasui** | tô màu/tô số | `1442080343` — Tayasui Coloring Book · SKETCHES SRL · bundle `com.tayasui.color2` · 4,50★ / 259 đánh giá | chưa tra |
| 4 | **Colorscapes** | tô màu/tô số | `1502948858` — Colorscapes® · Jump Plaid GmbH · bundle `com.artlife.coloringbook` · 4,77★ / 183.198 đánh giá | chưa tra |
| 5 | **Color Party (Impala)** | tô màu/tô số | `1358361039` — Coloring Book∘ Color Party · Impala Studios B.V. · bundle `com.impalastudios.drawingcoloringbook` · 4,55★ / 21.815 đánh giá | chưa tra |
| 6 | **Headspace** | thiền (gián tiếp) | `493145008` — Headspace: Sleep & Meditation · Headspace Inc. · bundle `com.getsomeheadspace.headspace` · 4,84★ / 973.827 đánh giá | chưa tra |
| 7 | **Finch** | self-care (gián tiếp) | `1528595748` — Finch: Self-Care Pet · Finch Care Public Benefit Corporation · bundle `com.finch.finch` · 4,95★ / 758.981 đánh giá | chưa tra |
| 8 | **Calm** | thiền (gián tiếp) | `571800810` — Calm · Calm.com, Inc. · bundle `com.calm.calmapp` · 4,77★ / 1.985.254 đánh giá | chưa tra |

Dấu hiệu hoạt động mùa lễ từng app (11/2025–01/2026), kèm tầng bằng chứng và độ phủ từng kênh: `products/AA/Reports/Competitors/us/2026/10/us_competitors_all_20261004_christmas-2025-competitor-activity_2025-11_2026-01.md`, bảng §1 (các dòng "Mới"). Trong 388 dòng đo kệ hàng (§Ai đang thật sự chiếm kệ), Dazzly có 1 dòng (cửa hàng JP, cụm `塗り絵`) và Colorscapes có 2 dòng (BE cụm `coloriage`, JP cụm `塗り絵`); 6 app còn lại không có dòng nào.

## Chưa làm (cố ý, không phải bỏ sót)

- Chưa phân loại đối thủ (trực tiếp / gián tiếp / cùng nhà).
- Chưa chấm mức độ đe doạ, chưa so tính năng, chưa so giá.
- Chưa quyết định có đưa Happy Color, Zen Color, Colouring Book for Me, Recolor vào danh sách đối thủ chính thức hay không — bảng §Ai đang thật sự chiếm kệ mới là số đo, việc chốt danh sách là quyết định của team.
- Chưa khai `rival_brand_terms` cho Artasy trong `config/asa_portfolio.json`. Trường đó là **một biểu thức dùng chung cả danh mục**: nhét các từ tiếng Anh phổ thông như `lake`, `pigment`, `bloom` vào sẽ gán nhãn sai cho truy vấn của những sản phẩm học ngôn ngữ. Khi Artasy bắt đầu chạy Apple Search Ads thật thì tách nhãn cho cẩn thận, đừng thêm thẳng.
