# AA — Bộ screenshot "Creative Showcase" v3 (tham chiếu, 23/10/2026)

**Bộ này là chuẩn chất lượng sàn cho mọi bộ screenshot đồ hoạ về sau** (Leader MKT LuongTD chốt 23/10/2026: "tôi thích cách thiết kế này… làm sao để output sau ít nhất bằng bản này"). Quy trình, ngữ pháp bố cục và sổ quy tắc viết **dùng chung mọi sản phẩm** ở [`creative-showcase-playbook.md`](../../../../.claude/skills/designer-aso/references/creative-showcase-playbook.md); thư mục này giữ phần **riêng AA**: mã dựng, bảng khai, ảnh xem trước, khẩu vị của Leader.

| Cần gì | Mở |
|---|---|
| Quy trình 10 bước, ngữ pháp 8 khuôn (P1–P8), sổ review của Leader (A–E) | playbook ở trên |
| Bảng khai tranh/bảng màu/tính năng/claim → cổng máy đọc | [`showcase-manifest.json`](showcase-manifest.json) |
| Ảnh xem trước (en-US) | [`reference/`](reference/) |
| Bằng chứng từng lời hứa + checklist quyền artist | [`evidence/`](evidence/) |
| Nguồn Figma + kho tranh Drive (KHÔNG hỏi lại link) | [`../design-sources.md`](../design-sources.md) |
| Từng tài sản lấy ở đâu / dựng lại thế nào | [`assets-map.md`](assets-map.md) |
| Khẩu vị riêng của Leader ở AA | [`leader-feedback.md`](leader-feedback.md) |
| Mã dựng (snapshot, dựng lại giống từng pixel) | [`builders/`](builders/) + [`setup_workdir.py`](setup_workdir.py) |

## 1. Bộ ảnh gồm gì

8 khung × 4 kích thước × các ngôn ngữ đã có listing. Mỗi khung chứng minh MỘT tính năng bằng hình (cột `proof` trong manifest).

| # | Khung | Khuôn | Tính năng / thông điệp | Tranh (mã kho) |
|---|---|---|---|---|
| 1 | Make a lovely mess | P1 hook | Tô tự do — không có màu sai; tô dở trong máy bezel | 1260100001 |
| 2 | Palette | P2 | Nhiều bảng màu: 3 bản tô khác họ hue (Forest Bloom · Phoenix Dawn · Moonlit) | 1810340001 |
| 3 | Color Pick / Peek | P3 | Thẻ mẫu đã tô + ống hút + chấm màu bay về bánh xe; canvas = cùng tranh | 3200360001 |
| 4 | Brushes | P4 | 6 nét cọ khác loại | — |
| 5 | Artists | P5 | Bìa bộ sưu tập + chân dung + chữ ký của artist thật | — |
| 6 | Five minutes | P6 | Mục "5-minute Colorings" + 3 trang thành phẩm | 1710140001 · 2830260001 · 3190030001 |
| 7 | Your pace | P7 | Hoàn tác + phóng to; bong bóng zoom | 3190010001 |
| 8 | Color your calm | P8 closer | 5 trang nhiều chi tiết xếp quạt trên bánh xe Velvet Dermis, không logo | 1810310001 · 2880040001 · 1940440001 · 2820160001 · 3210010001 |

Cỡ ảnh: `apple` 1290×2796 · `apple_ipad` 2064×2752 · `play` 1080×1920 (Android = bố cục iPhone nới 126px mỗi bên rồi cắt/thu) · `play_tablet` 1548×2064 (≤ 8 MB — Play từ chối 10 MB). Ảnh sau cùng ở `Finalized/aso/{apple,apple_ipad,play,play_tablet}/<ngôn ngữ>/NN_slug.png`.

Ngôn ngữ: Apple `de-DE en-AU en-CA en-GB en-US es-ES fr-CA fr-FR vi` · Play `en-US en-AU en-GB en-CA fr-CA fr-FR de-DE`. **`vi` dùng ảnh en-US** (không có bản tiếng Việt — Leader 23/10). en-AU/en-CA dùng chữ en-GB.

## 2. Cấu trúc kỹ thuật (đã chứng minh tái lập)

```
base (lớp nền KHÔNG chữ, 1 lần/khung/biến thể)   ← build_s4_*.py chạy qua render_bases.py
   + chữ theo ngôn ngữ (copy_deck_i18n.json)      ← i18n_compose.py: tự co cỡ chữ, đo tương phản chữ/nền
   → Finalized/aso/<target>/<ngôn ngữ>/NN_slug.png → showcase_lint.py → push
```

Thêm ngôn ngữ = sửa `copy_deck_i18n.json` rồi chạy compose (không dựng lại nền). Đổi từ nhấn = sửa một khối JSON. Android/iPad/iPhone chỉ khác ở bước dựng nền.

**Dựng lại từ repo sạch** (chứng minh 23/10/2026: khung 6 và 8 ra giống bản gốc, chênh lệch pixel = 0):

```bash
python products/AA/product-info/aso-showcase/setup_workdir.py          # tạo scratchpad/aso-showcase-work, báo tài sản thiếu
python products/AA/product-info/aso-showcase/setup_workdir.py --sync-back   # chép mã đã sửa ngược về snapshot
python scripts/aso-screenshot/showcase_lint.py --product AA            # cổng máy: 56 PASS · 3 WARN · 0 FAIL ở lần chốt (3 WARN: 2 điều chờ xác nhận + 1 cặp bảng màu khác khung gần nhau)
python scripts/aso-screenshot/showcase_lint.py --product AA --recount-arts   # đếm lại số vùng tô từng tranh từ SVG (cần Playwright)
python scripts/aso-screenshot/showcase_lint.py --product AA --selftest       # đục lỗ 21 ca: cổng phải đỏ đúng chỗ
```

Tài sản không nằm trong snapshot (nặng / lấy từ nguồn): `ui*/` (xuất Figma), `ui_el/` (thành phần lẻ + bìa), `art/` (tranh tô từ SVG kho Drive). Cách lấy từng thứ: [`assets-map.md`](assets-map.md).

## 3. Lịch sử đẩy lên store (để biết cái gì đang live)

| Nơi | Trạng thái 23/10/2026 | Nhật ký |
|---|---|---|
| App Store 2.2.0 (iPhone 6.7" + iPad 13") | Đã đẩy BẢN NHÁP, **chưa submit** (Leader: chỉ đẩy). 144 ảnh khớp checksum, trạng thái COMPLETE. `vi` = ảnh en-US. **25/10/2026:** thay riêng khung 1 iPhone ở 9 ngôn ngữ (máy dịch vào, không sát lề trái; 7 khung còn lại + iPad giữ nguyên, đã đối chiếu lại bằng kéo về) | `Finalized/aso/_logs/ios-screenshots-2.2.0-*` (lượt 25/10: `…-iphone-frame1_20261025.json`) |
| Google Play (phone, 7", 10") | **Đã đẩy và commit — live** (Leader cho phép submit). 7 ngôn ngữ | `Finalized/aso/_logs/play-screenshots-*` |
| Backup ảnh live trước khi ghi đè | `scratchpad/aso-creative-ipad-20261021/rollback/` (ios_2.2.0/, play/ — 832 MB, **chỉ trên máy đã dựng, không nằm trong git**; lần sau sinh bằng `scripts/asc_screenshots_backup.py` và `scripts/play_screenshots_backup.mjs`) | — |

Hai điều CHỜ XÁC NHẬN (giữ nguyên theo Leader 23/10, `pending_confirmations` trong manifest; lint luôn in ra khi chạy):

1. **Khung 3** — câu "Peek at the finished page. Tap to match." khẳng định Color Peek cho xem bản tô sẵn của chính trang đang tô. Cần Product xác nhận một dòng. Chưa có bằng chứng event/GA4 xác nhận hành vi này.
2. **Khung 5** — chân dung, chữ ký, tên artist + bìa bộ sưu tập. Dùng theo chỉ đạo Leader 22/10 ("có thể dùng hình artist thật"); chưa có văn bản đồng ý của artist/đối tác (checklist đầy đủ các tầng quyền ở [`evidence/03_checklist-quyen-su-dung-artist.md`](evidence/03_checklist-quyen-su-dung-artist.md); bằng chứng GA4 từng lời hứa ở [`evidence/01_bang-chung-tinh-nang.md`](evidence/01_bang-chung-tinh-nang.md)).

Cả hai đang nằm trên Play live; trên iOS mới ở bản nháp. Nếu Product/đối tác từ chối → chỉ phải thay lớp nền khung 3/5 rồi dựng lại + đẩy (script đẩy có bỏ qua ảnh không đổi nên nhanh).

## 4. Đẩy nhanh, không phải đẩy lại nhiều lần

Hai script đẩy đã được nâng cấp 23/10 (chi tiết + lệnh: `.claude/rules/aso-store-push.md`): retry khi Apple trả 500 tạm thời, bỏ qua ngôn ngữ đã khớp checksum, tải song song, chạy thử thật (`--dry-run`) và preflight (Play: ≤ 8 MB, cỡ tablet, không alpha, listing tồn tại) **trước khi ghi byte đầu tiên**, đối chiếu sha256 trước/sau commit, exit khác 0 khi có ngôn ngữ lỗi. **Play dừng tới khi có `--ack-pending`** vì manifest còn hai điều chờ xác nhận — chỉ thêm cờ sau khi Leader đồng ý. Backup bản live trước khi ghi đè: `scripts/asc_screenshots_backup.py` + `scripts/play_screenshots_backup.mjs` (đã nằm trong repo). Đo thật: kiểm lại 9 ngôn ngữ iOS ≈ 4 giây (trước đây phải đẩy lại cả lượt); mỗi ngôn ngữ ≈ 25 giây; kiểm 7 ngôn ngữ Play 19 giây.

## 5. Mở rộng cho bộ sau của AA

- Bộ mới (mùa/chiến dịch): copy `showcase-manifest.json`, đổi `frames`/`arts`/`claims`, giữ `rules`. Lint phải xanh TRƯỚC khi đưa art-director.
- Tranh mới: lấy từ kho Drive theo [`../design-sources.md`](../design-sources.md), tô bằng `colorize_batch.py` (cần bộ màu chấm tay — không tô ngẫu nhiên), ghi số vùng kín vào `arts`.
- Review mới của Leader: thêm một dòng vào sổ §9 của playbook (hoặc `leader-feedback.md` nếu là khẩu vị riêng AA) **trước** khi sửa ảnh; nếu đo được thì thêm phép đo vào `showcase_lint.py`.
- Ảnh store iPad/iPhone ĐANG LIVE dùng làm tham chiếu (vd `aso-screenshots-live-ios/us-ipad/04.png`, nguồn tên bảng màu trong `evidence/01_bang-chung-tinh-nang.md`) nằm ở máy dựng, **không vào git** (158 MB); kéo lại bằng iTunes search → `ipadScreenshotUrls` (xem `../design-sources.md`). Ảnh thành phẩm `Finalized/aso/{apple,apple_ipad,play,play_tablet}` (~1,1 GB) cũng chưa vào git — dựng lại bằng `setup_workdir.py` + `i18n_compose.py`.

## 6. Header trang sản phẩm + ảnh Search Result (23/10/2026, Apple creative assets mới)

Theo bài Apple 05/10/2026 (chi tiết spec + luật: playbook §12). **Chỉ hiện trên iOS/iPadOS 27+** — đo GA4 AA 16–22/10/2026: 17,0% người dùng iPad (642/3.768) và 25,8% người dùng iPhone (234/908) đã ở bản 27; máy cũ vẫn thấy bộ screenshot.

| Asset | File (đã dựng) | Cỡ | Nội dung |
|---|---|---|---|
| Header | `Finalized/aso/creative-assets/header_3840x1646.{png,jpg}` | 3840×1646 (21:9) | Không chữ. MỘT tranh kín khung (Leader duyệt 23/10): tranh `1315040001-02` mở rộng hai bên bằng GPT Image (outpaint, tâm do AI vẽ lại gần giống bản gốc) rồi phóng 2× — không thẻ, không viền |
| Search Result | `Finalized/aso/creative-assets/search-result/<locale>/search-result_3840x2560.{png,jpg}` (9 ngôn ngữ Apple; `vi` dùng ảnh en-US) | 3840×2560 (3:2) | CÓ tiêu đề "Make a lovely mess" (2 dòng, giữa, bản địa hoá) + ~23 thẻ tranh đã tô quanh (collage "a lovely mess"), nền violet đậm. KHÔNG bánh xe/cọ |

- **Tranh:** Header = `1315040001` bản `-02` (nghệ sĩ tô sẵn). Search Result = tranh Header (góc trên-trái, tô full) + 10 tranh nghệ sĩ tô sẵn khác + 12 tranh bộ screenshot (tô tự động). Nguồn Drive (file id từng tranh): `design-sources.md` §2 và `builders/render_arts.py`. Search Result không cùng màn với screenshot nên dùng lại tranh được; Header không trùng tranh nào trong 8 khung screenshot (lint `R-CREATIVE-ART`).
- **Dựng lại:** trong thư mục làm việc: `python build_assets.py prep header` (Header) · `python render_arts.py` (kéo + render 10 tranh nghệ sĩ) · `python build_search_collage.py H5 --audit` (cổng hình học, phải 0 vấn đề) rồi `python build_search_collage.py H5 --decks all` (6 bộ chữ: en-US/en-GB/de-DE/es-ES/fr-FR/fr-CA) · `python export_search.py` (xuất 9 ngôn ngữ vào Finalized). Mã ở `builders/` (`build_search_collage.py`, `build_search_gallery.py`, `render_arts.py`, `export_search.py`, `_measure_title.py`).
- **Gate:** art-director nhiều vòng (số đo + nhìn ảnh, KHÔNG The Evil; vòng 23/10 dùng workflow 4 lăng kính + kiểm chứng đối kháng); lint `R-CREATIVE-FILES` (đúng cỡ/tỉ lệ Apple, RGB không alpha, đủ 9 ngôn ngữ). Ảnh xem trước: `reference/creative-header_21x9.jpg`, `reference/creative-search-result_3x2.jpg` (en-US).
- **Chưa làm / chờ:** (1) CHƯA tải template Apple nên chưa có số vùng an toàn — tiêu đề + hero ở ô giữa, vành tranh sát mép là trang trí; (2) **Đã đưa lên App Store Connect bản nháp 2.2.0 ngày 24/10/2026** (9 ngôn ngữ × Header + Search Result, `scripts/asc_creative_assets.py`; khoá đủ quyền) — **CHƯA submit review**, nộp cùng version 2.2.0 khi Leader nói; (3) quyền dùng tranh trong kho cho quảng bá store vẫn chưa ai xác nhận — nay áp cho cả 10 tranh nghệ sĩ ở Search Result (như bộ screenshot); (4) Header: giữa tranh do AI vẽ lại — Leader đã duyệt hình, nhưng chưa ai kiểm quyền/nguồn của phần AI mở rộng.
