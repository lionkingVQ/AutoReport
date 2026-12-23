# Creative Showcase — quy trình thiết kế bộ screenshot "đồ hoạ" (dùng chung mọi sản phẩm)

> **Loại:** reference của `designer-aso` · **Chế độ:** CREATIVE SHOWCASE (một dạng của mode `creative`, xem SKILL.md §Chọn MODE)
> **Nguồn gốc (23/10/2026):** rút từ bộ 8 khung × iPhone/iPad/Android × nhiều ngôn ngữ do Leader MKT duyệt và nói rõ *thích cách thiết kế này* — khác workflow ghép ảnh chuẩn (basic). Mọi quy tắc ở §9 đến từ **chính các review của Leader** trong lúc làm bộ đó; mục tiêu là **không để cùng một lỗi bị sửa lần thứ hai**.
> **Sản phẩm-agnostic:** tài liệu này không chứa tên sản phẩm. Phần riêng của từng sản phẩm (tài sản, tranh, mã node thiết kế, bộ ảnh tham chiếu) nằm ở `products/<MÃ>/product-info/aso-showcase/` — **đọc README ở đó trước khi dựng**.

---

## 0. Khi nào dùng — và "chất lượng sàn" là gì

**Dùng khi:** Leader nói "sáng tạo / đừng ép theo workflow / làm như ảnh store đang chạy / graphic design", hoặc sản phẩm sống bằng hình ảnh (app tô màu, vẽ, ảnh, thiết kế…) nên ảnh store là *tài sản thương hiệu* chứ không phải bảng chụp màn hình. **Không dùng** cho bộ listing chuẩn đồng đều (đi `scripts/aso_listing/run.py`).

**Chất lượng sàn = bộ tham chiếu của sản phẩm.** Một bộ mới phải **không thua** bộ tham chiếu ở cả 6 điểm — nếu thiếu 1 điểm thì chưa trình Leader:

| # | Điểm chạm chất lượng | Cách kiểm |
|---|---|---|
| 1 | **Mỗi khung chứng minh được đúng 1 tính năng bằng hình** (nhìn là hiểu, không cần đọc chữ) | Bảng story §2 + art-director R7 |
| 2 | **UI thật của app xuất hiện, nhưng được "nhấc ra"** (callout thành phần lẻ, không cắt ảnh chụp màn hình) | §4 + §9-A2 |
| 3 | **Nền có hồn nghệ sĩ** (màu nước, nét cọ, hạt giấy) — không lưới chấm/hoạ tiết công nghiệp | §6 + §9-C9 |
| 4 | **Tranh/nội dung hero đủ chi tiết, KHÔNG lặp giữa các khung**, tô đẹp, hợp lý | §7 + lint `R-ART-*` |
| 5 | **Không có khoảng trống, không tiếp tuyến, không đè nhầm** | §5 + §9-D |
| 6 | **Chữ đọc được ở mọi ngôn ngữ** (tương phản ≥ 4,5 / nhấn ≥ 3,0; vừa khung; không va trang trí) | lint `R-TEXT-*` |

---

## 1. Quy trình 10 bước (đi đúng thứ tự — sai chặng nào sửa chặng đó)

| Bước | Việc | Ra | Cổng |
|---|---|---|---|
| 1 | **Đọc tham chiếu + sổ §9** + `product-info/aso-showcase/README.md`; **kéo ảnh store ĐANG LIVE về làm tham chiếu** (Leader: "tham khảo bản hiện tại đang sử dụng trên store"); chốt nền tảng ưu tiên (nơi sản phẩm kiếm tiền chính — đọc số, đừng đoán) | Danh sách nền tảng × cỡ + ảnh live | — |
| 2 | **Kiểm kho tài sản** (xuất UI theo thành phần, kho tranh, bezel, phông). Thiếu → lấy theo `design-sources.md` của sản phẩm, KHÔNG hỏi lại Leader link | `assets-map` | Tài sản gốc độ phân giải thật, không phóng bitmap |
| 3 | **Bảng story** (§2): mỗi khung = 1 vai + 1 tính năng + "bằng chứng nhìn thấy" + câu claim + trạng thái claim | `showcase-manifest.json` bản nháp | Tính năng bắt buộc đều có khung; claim chưa xác nhận ghi `pending` |
| 4 | **Phân bổ tranh/nội dung** (§7): mỗi tranh 1 lần; chọn hero theo độ chi tiết; lập kế hoạch màu (bảng màu khác nhau thật sự) | Cột `arts`, `hero_palettes` | lint `R-ART-UNIQUE`, `R-PALETTE-UNIQUE`, `R-ART-DETAIL` |
| 5 | **Chọn mẫu bố cục** cho từng khung (§5) và dựng **LỚP NỀN KHÔNG CHỮ** (§3) cho cả 3 họ khổ: tablet · điện thoại · Android | `base/<họ>/…png` | art-director soi lớp nền (tiêu điểm, trống, tiếp tuyến) |
| 6 | **Viết chữ** (copywriter) rồi **dán chữ** từng ngôn ngữ lên lớp nền (§8): tự co cỡ, đo tương phản | `i18n_out/…` + `compose_report.json` | lint `R-TEXT-*` |
| 7 | **Brand-auditor Mode C** (hex/phông/brand-safety — brand guideline là rào duy nhất Leader đặt) rồi **art-director chấm CHỈ thẩm mỹ** (Leader đã nói: task sáng tạo không chạy The Evil, trừ khi Leader yêu cầu) — 1 agent / 1 ảnh, chạy engine màu + nhìn ảnh theo bảng kiểm showcase | Điểm + fix phân loại "lỗi thật / khẩu vị" | Lỗi thật phải sửa trước khi trình |
| 8 | **Lint bộ** `showcase_lint.py` (spec, dung lượng, trùng tranh, claim, tương phản…) | PASS/WARN/FAIL | FAIL = chặn |
| 9 | **Trình Leader** (contact sheet trước/sau + danh sách điều chưa xác nhận) | Duyệt / sửa | — |
| 10 | **Đẩy store** theo `aso-store-push.md` §1 (backup bản live → preflight → dry-run → đẩy → đối chiếu checksum). Apple = nháp, chỉ submit khi Leader nói; **Play = lên live ngay khi commit → chỉ đẩy khi Leader đồng ý trong phiên đó**, kèm `--ack-pending` nếu manifest còn điều chờ xác nhận | Log `Finalized/aso/_logs/` | `scripts/asc_screenshots_backup.py` + `scripts/play_screenshots_backup.mjs` TRƯỚC khi ghi đè |

Làm **một khung chuẩn bài trước** (khung hook) → Leader/art-director chốt ngôn ngữ thị giác (nền, chữ, callout — nếu Leader chưa chọn được, đưa vài phương án callout/hook để chọn) → mới nhân ra các khung còn lại. Làm hết các khung cùng lúc mà chưa chốt ngôn ngữ = sửa từng khung nhiều lần.

---

## 2. Bảng story — mỗi khung một tính năng, chứng minh bằng hình

Điền trước khi dựng bất kỳ pixel nào:

| Cột | Ý nghĩa | Ví dụ cách điền |
|---|---|---|
| `n`, `role` | Thứ tự + vai (hook / feature / proof / pace / closer) | 1 = hook (khung duy nhất được **tô dở**), cuối = closer |
| `feature` | Tính năng khung này phải làm người xem hiểu | "chọn màu từ tranh mẫu" |
| `proof` | **Thứ nhìn thấy được** chứng minh tính năng | "thẻ tranh mẫu ĐÃ TÔ nhấc ra + nhãn tên tính năng + ống hút + chấm màu bay về bánh xe" |
| `claims` | Mọi câu chữ khẳng định về sản phẩm; mỗi claim có `evidence` (đường dẫn dữ liệu) và `status` (`verified` / `pending` / `message`) | `pending` → vẫn dựng được nhưng **ghi vào `pending_confirmations`** và in ra lúc đẩy store |
| `arts` | Mã từng tranh/nội dung hero dùng trong khung | mỗi mã chỉ ở 1 khung (trừ khung so sánh bảng màu) |
| `hero_palettes` | Bảng màu xuất hiện ở **cấp callout** (bánh xe, thẻ palette) — không tính bảng màu nằm sẵn trong ảnh UI | mỗi bảng chỉ ở 1 khung |
| `elements` | Các phần tử nổi dùng | KHÔNG có `logo`/`app_icon` |

Bộ phải phủ: mọi tính năng Leader bắt buộc nêu + hook + 1 khung "nhịp dùng/độ thoải mái" + 1 khung closer. Closer **không** dùng logo/icon sản phẩm (người xem đang đứng trên trang sản phẩm).

---

## 3. Cấu trúc kỹ thuật — LỚP NỀN tách khỏi LỚP CHỮ (cái làm cho localize + Android rẻ)

```
builders (mỗi khung 1 script, dựng HTML+SVG, render bằng Playwright)
   │  SHOWCASE_BASE=1 → ẩn <h1>/.sub, render PNG KHÔNG CHỮ
   ▼
base/<họ>/<dev>/<khung>.png   (họ: tablet · phone · android)
   │  + copy_deck_i18n.json (chữ từng ngôn ngữ)
   ▼  i18n_compose.py: mở HTML nền → ẩn mọi thứ trừ chữ → gán chữ → TỰ CO CỠ → chụp lớp chữ RGBA → dán
i18n_out/<đích>/<locale>/NN_slug.png  +  compose_report.json (vừa khung? co bao nhiêu? tương phản?)
```

- **Dựng nền 1 lần, dán chữ N ngôn ngữ**: không dựng lại cảnh khi đổi chữ; ngôn ngữ mới = thêm 1 khối JSON.
- **Android** = dựng cùng bố cục điện thoại nhưng **trang rộng hơn** (`SHOWCASE_WIDEN` = px thêm mỗi bên; nội dung giữ nguyên toạ độ, dịch +N) rồi cắt đỉnh + thu về 9:16 (1080×1920). Làm vậy vì tỉ lệ 9:16 hẹp hơn iPhone 19,5:9 — thu thẳng sẽ làm lệch lề/chạm mép.
- **Máy tính bảng của Play** = thu bản tablet về cỡ Play cho phép (cạnh 320–3840, tỉ lệ ≤ 2:1) và **≤ 8 MB/ảnh** (Play từ chối quá 8.000.000 byte). Pipeline tự thu 0,75 rồi thu thêm nếu còn nặng.
- **Mọi thứ ngoài chữ phải sống trong lớp nền**: sao/hoa văn trang trí cũng nằm ở nền → chúng KHÔNG biết chữ dài bao nhiêu → gate tương phản (R-TEXT-CONTRAST) đo **trên mọi ngôn ngữ** để bắt va chạm.
- Hai sự cố đã thấy khi tách lớp, nay là luật: (1) chữ gradient `background-clip:text` cắt cụt đuôi chữ (y, g, j) và đầu chữ nghiêng → phần tử chữ nhấn phải có **padding đáy ≥ 0,24em + padding phải ≥ 0,1em**; (2) trang trí cạnh phụ đề (ngôi sao) va chữ dài của ngôn ngữ dài → trang trí **không đặt trong dải ±60px quanh dòng phụ đề**.

---

## 4. Callout — "nhấc UI thật ra khỏi máy" (điểm khác biệt lớn nhất so với workflow chuẩn)

1. **Nguồn = thành phần lẻ xuất riêng từ file thiết kế** (bánh xe, công cụ, thẻ, nút, bìa) ở độ phân giải gốc/`rawImages`; **không cắt từ ảnh chụp màn hình đã ghép** (Leader hỏi thẳng: "sao không lấy element lẻ?"). Xuất PNG nền giấy đặc → tách nền bằng flood-fill từ mép.
2. **Phóng tối đa ≈ 1,15× cỡ gốc** của file nguồn; phần tử nhỏ (icon) dựng lại bằng vector từ chính icon.
3. **Ngôn ngữ nhãn dán thống nhất**: viền trắng 11–14px bao silhouette, bóng mềm cùng hướng (xuống dưới), nghiêng 2–12°, đè mép máy hoặc đè nhau. Dụng cụ (bút, cọ) có viền trắng mịn để không chìm vào UI trắng.
4. **Máy có bezel thật** (bezel chính thức của hãng, mặt nạ màn hình theo ảnh mặt nạ, không đoán bo góc) ở **một số** khung; khung còn lại không máy. Không bỏ hẳn khung máy (Leader: UI thật mang chính vibe của thiết bị).
5. **Đừng để callout che thứ nó mô tả** (mặt nhân vật, vùng đang tô). Bong bóng zoom: vòng khoanh phải **đủ tương phản trên nền tranh** (đo, đừng đoán — vòng hồng trên vật hồng/cam chìm ở 1,5:1; dùng trắng + bóng).
6. **Nhãn tên tính năng** (viên thuốc có icon thật + tên) cho tính năng khó nhận ra bằng hình: gắn vào mép thẻ chứ không đè lên đầu/mặt nhân vật.

---

## 5. Ngữ pháp bố cục

**Vùng cố định** (px theo khổ tablet 2064×2752 / điện thoại 1290×2796; khổ khác nhân tỉ lệ):

| Vùng | Quy ước |
|---|---|
| Tiêu đề | `h1` 2 dòng căn giữa, cỡ 214 / 158, `top` 128 / 150; chữ nhấn = 1 từ in nghiêng gradient + gạch uốn |
| Phụ đề | 1 dòng, cỡ 74 / 60, ngay dưới tiêu đề (`top` 640 / 540); **ngắn hơn ~38 ký tự** |
| Vùng hero | bắt đầu ≈ 26% chiều cao; chiếm trọn phần còn lại |
| Lề an toàn | chữ ≥ 150 / 92px; thẻ/máy ≥ 48 / 30px mép (hoặc **tràn hẳn** — không "xê xích" 14px) |

**Tám mẫu khung** (chọn mẫu theo vai, rồi tinh chỉnh — đừng sáng tác cấu trúc mới nếu mẫu có sẵn đủ dùng):

| Mẫu | Dùng cho | Cấu trúc |
|---|---|---|
| **P1 Máy-hero + quạt công cụ** | hook | Máy bezel lớn lệch trái, tranh **tô dở** trong màn; bánh xe bung khỏi góc; bó công cụ xoè quạt; xô sơn nghiêng; vệt cọ nền |
| **P2 Thẻ-so-sánh zigzag** | so sánh biến thể (bảng màu…) | 3 hàng so le: thẻ tranh + thẻ biến thể đè mép; mỗi hàng tông màu riêng; thanh tab thật ở đáy |
| **P3 Thẻ-tham-chiếu nhấc ra + máy** | tính năng "trước/sau", "tham chiếu" | Thẻ mẫu ĐÃ HOÀN THÀNH (nguyên tranh, không crop) nổi trên trái; máy có **cùng tranh dạng trống**; nhãn tên tính năng ghim mép thẻ; đường chấm nối chấm màu từ thẻ về bánh xe |
| **P4 Trường-nét-cọ** | công cụ đa dạng | Không máy; mỗi nét cọ thật một loại + dụng cụ tạo nét đó; xô sơn + dải hoa văn dưới đáy |
| **P5 Collage-thẻ-người-làm** | nghệ sĩ/nguồn gốc | Bìa thật so le + chân dung tròn lớn ở giữa + chữ ký; không máy |
| **P6 Thẻ-mục + thẻ-thành-phẩm** | "nhanh/dễ/bộ sưu tập" | Thẻ mục nhấc từ màn Home thật (khoanh tiêu đề mục) phía trên; 3 thẻ thành phẩm polaroid lớn xếp chéo đè nhau phía dưới; **không máy, không vùng mờ lớn** |
| **P7 Máy + vệ tinh** | nhịp dùng (hoàn tác, phóng to…) | Máy bezel; bong bóng zoom + vòng khoanh + nút nhấc ra + viên thuốc hoàn tác + cột chấm màu, mỗi vệ tinh cách nhau ≥ 45px |
| **P8 Quạt-thẻ trên bánh xe quạt** | closer | Bánh xe/quạt màu đặc toả từ đáy (cả hình quạt, không lòng rỗng) + 5 thẻ tranh chi tiết đứng chồng mép bánh xe; bút/cọ 2 góc dưới cách thẻ ≥ 50px |

**Quy tắc bố cục chung** (mỗi quy tắc là một lỗi đã bị Leader/art-director bắt):
- **Không có "lỗ"**: sau khi gỡ phần tử (logo, máy), **dựng lại bố cục** chứ không để chừa chỗ; khoảng trống lớn nhất ≲ 1 thẻ nhỏ. Không dùng vùng làm mờ rộng để "lấp" (đọc ra như ô chưa tải).
- **Không tiếp tuyến**: hai vật hoặc đè rõ (≥ 60px) hoặc cách ≥ 40–50px; không để hai mép chạm khẽ (bút chạm góc thẻ, cánh khinh khí cầu chạm mép thẻ khác).
- **Lề trái–phải đối xứng** (± 15px) trừ khi cố ý tràn; đáy ≥ 45px hoặc tràn hẳn.
- **Mặt nhân vật luôn sạch**: không bóng đổ lên mặt, không nhãn/callout che, không thẻ che quá 15% chủ thể.
- **Trọng lượng thị giác**: thẻ lớn nhất không được là thẻ nhạt nhất; thẻ bão hoà mạnh nhất không nằm lệch rìa.
- Mọi thẻ kể cùng một chuyện đều **cùng ngôn ngữ**: viền trắng + bóng + băng washi; thẻ không khung tô nền → đặt nền pastel nhạt để đồng đều với thẻ có nền.

---

## 6. Màu & nền

- **Nền xoay 4 sắc cùng họ thương hiệu** (tím–chàm–lan–mâm xôi…), đủ **sâu** để UI trắng và tranh bật ra (tương phản tiêu đề ≥ 4,5 đo trên nền SÁNG nhất dưới chữ). Nền quá nhạt = "chìm, bệt" (Leader).
- **Nền vẽ tay**: màu nước loang có viền ướt + hạt màu, nét cọ bản rộng có lông cọ, vệt sơn bắn, doodle phác; **thớ giấy CHỈ nằm dưới UI** (phủ lên trên cùng làm UI như kim loại xước). Mảng sáng không được chạm vùng tiêu đề.
- **Chữ nhấn**: gradient từ 3 màu sáng của thương hiệu + gạch uốn kem; **đầu tối nhất của gradient ≥ 3,0:1 với nền** (đo, đừng nhìn).
- **Bảng màu minh hoạ phải KHÁC NHAU thật** (khác họ hue, khác chroma). Đo bằng `R-PALETTE-DIST`: với mọi cặp bảng màu **đặt cạnh nhau trong cùng một khung**, chồng hue ≤ 35% (histogram 12 khoảng, trọng số theo độ bão hoà) **và** ΔE2000 trung bình theo màu gần nhất ≥ 20. Hiệu chỉnh trên dữ liệu thật: cặp bị Leader bác vì "chưa rõ mức độ khác nhau" (cùng hồng–cam) ra 71% và 18,6; ba bảng được duyệt ra 0–16% và 24,6–35,5. Hai bảng ở HAI khung khác nhau mà gần nhau chỉ bị WARN (khẩu vị) — luật cứng là không trùng TÊN (`R-PALETTE-UNIQUE`).
- **Màu tranh phải hợp lý**: da là da, lá là lá, cùng một vật cùng một họ màu; không tô "bừa". Mỗi tranh có bộ màu chấm tay (không ngẫu nhiên); pastel đơn điệu = fail; vivid vừa đủ để làm tiêu điểm.
- Accent diện tích nhỏ bù màu (cam/vàng trên tím) là kỹ thuật thương hiệu — không phạt; hai mảng bão hoà cao gần-bù cỡ 1:1 mới là rung mắt.

---

## 7. Tranh / nội dung hero

1. **Mỗi tranh chỉ xuất hiện MỘT lần trong cả bộ** (trừ khung so sánh bảng màu — một tranh × N bảng). Lặp tranh = người xem tưởng kho nghèo (Leader).
2. **Hero đủ chi tiết**: khung hook và khung closer chọn tranh có ≥ 55 vùng tô được (`R-ART-DETAIL`; vùng kín KHÔNG phải nền ngoài, diện tích ≥ 350px ở lưới 1024 — cùng định nghĩa với bộ màu tô, đếm lại bằng `showcase_lint.py --recount-arts`). Sàn 55 hiệu chỉnh trên bộ tham chiếu (hero được duyệt 56–93, tranh "đơn giản" dành cho khung nói "nhanh/ít phút" ≤ 47). Đây chỉ là **điều kiện cần**: Leader từng loại một tranh đứng khung đầu vì "hơi đơn giản" dù số vùng không thấp — độ giàu chi tiết thị giác còn do art-director chấm (bảng kiểm, mục "Tranh hero").
3. **Cặp trước/sau là CÙNG một tranh**: tranh trống trên canvas = bản nét của tranh mẫu; màu "chọn" lấy đúng từ tranh mẫu (điểm lấy màu nằm trong mảng phẳng); thẻ mẫu hiện **nguyên tranh** (không crop mất khung/góc).
4. **Tô dở chỉ ở khung hook**; mọi khung khác tô **hết** (trừ khung cố ý minh hoạ trang trắng → "trang nét" là bản nét thật của app).
5. Tranh không khung tô nền → thêm nền pastel nhạt để thẻ đồng đều.
6. Tuyển tranh trước khi dựng (contact sheet) và ghi mã vào manifest — đừng chọn tranh trong lúc dựng.

---

## 8. Chữ & đa ngôn ngữ

- **Hệ chữ**: tiêu đề serif đậm, từ nhấn serif nghiêng gradient + gạch uốn; phụ đề sans vừa. Ngắt dòng **theo cụm nghĩa** bằng `<br>` thủ công, không để tự cuộn cắt lẻ 1 từ.
- **Hook**: 2–4 từ, một cảm xúc; **kiểm đối thủ** trước khi chốt (đã có app dùng câu đó thì bỏ — Leader loại một hook vì lý do này). **Đưa ≥ 3 phương án kèm lý do cho Leader chọn** (không tự chốt). Từ nhấn là từ mang cảm xúc chính (Leader chọn từ nhấn cụ thể).
- **Tiêu đề mỗi dòng ≲ 14 ký tự, phụ đề ≲ 38 ký tự** để vừa 1 dòng ở mọi ngôn ngữ; ngôn ngữ dài (Đức, Pháp) cho phép tự co tới 74% — dưới đó viết lại câu, đừng co thêm.
- **Chữ UI nằm sẵn trong ảnh** (tên tính năng, nhãn tab, tên bảng màu) **giữ nguyên ngôn ngữ app** khi app chưa có bản dịch; ghi chú vào báo cáo để Leader biết.
- **Biến thể vùng** (en-GB/AU/CA dùng chính tả Anh) là một bộ chữ riêng; ngôn ngữ không cần làm riêng thì **trỏ về bộ có sẵn** (`store_map`), không dịch bừa (Leader: locale tiếng Việt dùng bản tiếng Anh).
- **Chữ do AI viết cần native review** trước khi gửi duyệt App Store; ghi vào danh sách xác nhận.
- Cấm: ngôn ngữ y khoa/trị liệu, so sánh đối thủ có tên, tôn giáo/LGBTQ+/hôn nhân, số liệu/claim mới chưa có nguồn, logo/icon sản phẩm trong ảnh.

---

## 9. SỔ QUY TẮC TỪ REVIEW CỦA LEADER (nguồn gốc → quy tắc → cách cưỡng chế)

> Mỗi dòng là một lần Leader phải nói. `Cưỡng chế` = cổng máy (`showcase_lint.py` mã `R-…`) hoặc câu hỏi bắt buộc cho art-director/builder. **Khi thêm review mới: thêm một dòng ở đây trước, rồi mới sửa ảnh.** Bản riêng sản phẩm (tuỳ chọn, khẩu vị): `product-info/aso-showcase/leader-feedback.md`.

### A. Quy trình & phạm vi
| ID | Review gốc (rút gọn) | Quy tắc | Cưỡng chế |
|---|---|---|---|
| A1 | "đừng bị ép cứng bởi workflow có sẵn, thử sáng tạo, đúng brand guideline là được" | Task đồ hoạ = mode CREATIVE SHOWCASE; brand guideline là rào duy nhất → brand-auditor Mode C vẫn chạy (hex/phông/brand-safety), còn bố cục/quy trình thì tự do | SKILL §Chọn MODE; §1 bước 7 |
| A2 | "sao không lấy element lẻ trên Figma làm callout mà phải crop từ ảnh sẵn?" | Callout dựng từ thành phần lẻ xuất riêng, độ phân giải gốc | §4.1; `assets-map.md` ghi nguồn từng thành phần; art-director bảng kiểm "Nguồn callout" |
| A3 | "không phải loại bỏ hoàn toàn khung iPad… có ảnh có bezel, có ảnh không" | Trộn khung có/không bezel; bezel thật | §4.4; `R-MIXED-DEVICE` |
| A4 | "task sáng tạo, The Evil phản biện quá kỹ, chỉ cần art director chấm mỹ thuật" | Creative: art-director Gate, KHÔNG The Evil (trừ khi Leader yêu cầu) | §1 bước 7 |
| A5 | "sản phẩm đang monet chính trên iPad" | Ưu tiên nền tảng kiếm tiền chính (đọc số) | §1 bước 1 |
| A6 | "tôi không muốn lần sau phải gửi lại link kho tranh/figma" | Nguồn tài sản ghi vào `product-info/design-sources.md`; không hỏi lại | `showcase_lint` R-ASSET-SOURCES |
| A7 | "không muốn lỗi lặp lại khiến sửa đi sửa lại tốn thời gian" | Mọi review → dòng trong sổ này + cổng máy nếu đo được | file này (quy trình: SKILL bước 6 nhắc thêm dòng trước khi sửa; chưa có hook ép) |
| A8 | "tham khảo bản hiện tại đang sử dụng trên store"; "làm callout sáng tạo như bản hiện tại trên store" | Kéo ảnh store ĐANG LIVE về trước khi thiết kế; callout học ngôn ngữ nhãn dán của bản live (§4) | §1 bước 1; §4 |
| A9 | "tại sao đến bước push rồi mà phải chạy lâu và push lại nhiều lần?" | Đẩy store phải nhanh và không phải lặp: backup, preflight cả bộ, bỏ qua cái đã khớp, retry, dry-run (nhóm E) | `aso-store-push.md` §1 |

### B. Câu chuyện & chữ
| ID | Review gốc | Quy tắc | Cưỡng chế |
|---|---|---|---|
| B1 | "hook… câu đó đã bị app đối thủ dùng" | Kiểm đối thủ trước khi chốt hook | §8; art-director bảng kiểm "Hook" |
| B2 | "tính năng cần mention: palette, color pick, đa dạng brush… ảnh đầu là hook" | Tính năng bắt buộc đều có khung; khung 1 = hook, khung cuối = closer | `R-FEATURES` (cả `role`) |
| B3 | "ảnh nói có nghệ sĩ thật thì hình phải thể hiện nghệ sĩ thật; ảnh nói bảng màu phải thấy bảng màu; ảnh tính năng tham chiếu chưa thể hiện là tính năng đó" | Mỗi claim phải **nhìn thấy** trong ảnh (bảng story cột `proof`); tính năng khó nhận ra → nhãn tên tính năng | §2, §4.6; R-CLAIMS |
| B4 | "text đang gạch chân đổi màu luôn cho nổi bật" | Từ nhấn = gradient + gạch uốn, đo tương phản ≥ 3,0 | R-TEXT-CONTRAST |
| B5 | "chữ nhấn là từ này thay vì từ kia" (Leader chọn từ nhấn) | Từ nhấn do Leader chọn thì giữ; đổi từ nhấn = đổi 1 khối JSON, dựng lại chữ | copy deck |
| B6 | "tại sao phải thêm logo vào screenshot khi user đang ở product page" | Không logo/icon sản phẩm trong ảnh store | R-NO-LOGO |
| B7 | "localize tất cả ngôn ngữ hiện có" / "locale tiếng Việt dùng bản tiếng Anh" | Lớp nền 1 lần + chữ theo ngôn ngữ; ngôn ngữ không làm riêng trỏ về bộ có sẵn | §3, §8; `R-FILES` (đủ thư mục mọi locale) |
| B8 | "đề xuất cho tôi vài option đi" (hook) rồi chọn một | Hook: đưa ≥ 3 phương án có lý do + kết quả kiểm đối thủ để Leader chọn; không tự chốt | §8; SKILL bước showcase |
| B9 | "đánh giá xem font chữ, cách đặt chữ thẳng/nghiêng/đậm… đã đủ girly, đủ mindful chưa" | Phong cách chữ + cách đặt chữ phải khớp TÍNH CÁCH thương hiệu (khai ở `leader-feedback.md` của sản phẩm); trả lời bằng đánh giá có lý do, không chỉ sửa | art-director bảng kiểm "Phong cách chữ" |

### C. Hình ảnh & màu
| ID | Review gốc | Quy tắc | Cưỡng chế |
|---|---|---|---|
| C1 | "tranh hiện tại hơi đơn giản quá"; "chọn tranh nhiều chi tiết hơn ở ảnh cuối" | Hero (khung hook + closer) ≥ 55 vùng tô được (điều kiện cần) + art-director chấm độ giàu chi tiết thị giác | `R-ART-DETAIL`; bảng kiểm "Tranh hero" |
| C2 | "mỗi tranh trên screenshot chỉ xuất hiện 1 lần" | Mỗi tranh 1 khung (trừ khung so sánh bảng màu) | R-ART-UNIQUE |
| C3 | "tranh tô sẵn và tranh trống phải giống nhau… chọn màu trên tranh mẫu" | Cặp trước/sau cùng 1 tranh; màu lấy từ tranh mẫu | R-PAIR-SAME-ART |
| C4 | "tô một nửa chỉ phù hợp với ảnh đầu tiên" | Tô dở chỉ ở khung hook | R-PARTIAL |
| C5 | "màu tô trong tranh mẫu bất hợp lý, bị crop quá tay" | Bộ màu hợp lý (da/lá…), thẻ mẫu hiện nguyên tranh (không crop) | art-director bảng kiểm "Màu tranh"/"Thẻ mẫu" + §7.3 |
| C6 | "3 version được tô cũng mang vibe pastel giống nhau"; "chưa rõ mức độ khác nhau của palette 1 và 2" | Bảng màu minh hoạ khác họ hue/chroma thật; đo, đổi nếu giống | §6; `R-PALETTE-DIST` (chồng hue ≤ 35%, ΔE ≥ 20, cùng khung) |
| C7 | "color palette ở ảnh 1 và 8 dùng trùng nhau dẫn đến thiếu sáng tạo" | Bảng màu cấp callout không lặp giữa các khung | R-PALETTE-UNIQUE |
| C8 | "tổng thể bị chìm, màu bệt vào nhau, chưa đủ vivid" | Nền đủ sâu, tranh vivid vừa đủ, tiêu điểm bão hoà | §6; art-director R4/R7 |
| C9 | "họa tiết chấm trắng nhìn rất công nghiệp, thiếu artist vibe" | Nền vẽ tay (màu nước/cọ/hạt), cấm lưới chấm | §6 |
| C10 | (playable) "auto tô phải ra tranh đẹp, màu hợp lý, không bừa" | Bộ màu chấm tay cho mỗi tranh | §6 (chưa có cổng máy — art-director "Màu tranh") |
| C11 | (playable) "ảnh tham chiếu để chọn màu phải là tranh final, không phải bảng mờ" | Tham chiếu = tranh hoàn chỉnh, rõ nét | §4/§7.3 |

### D. Bố cục
| ID | Review gốc | Quy tắc | Cưỡng chế |
|---|---|---|---|
| D1 | "bố cục đang hơi trống nên thiết kế lại"; "thiết kế lại cho đỡ khoảng trống khi bỏ logo" | Không có lỗ; gỡ phần tử thì dựng lại bố cục | §5; art-director R7 |
| D2 | (art-director) bút/cọ chạm góc thẻ; cánh khinh khí cầu bị cắt tiếp tuyến | Không tiếp tuyến: đè ≥ 60px hoặc cách ≥ 45px (vệ tinh P7) / ≥ 50px (bút, cọ P8) | §5; art-director bảng kiểm "Tiếp tuyến" |
| D3 | (art-director) thẻ chạm mép trái/máy cách mép phải 14px | Lề đối xứng hoặc tràn hẳn | §5 |
| D4 | (art-director) bóng thẻ ám xám lên mặt nhân vật; nhãn đè đỉnh tóc | Mặt nhân vật sạch | §5 |
| D5 | (art-director) vùng màn mờ lớn đọc như lỗi | Không dùng vùng mờ rộng để lấp | §5 |
| D6 | (art-director) đuôi chữ "y" cắt cụt; ngôi sao đè phụ đề dài | Padding chữ gradient; trang trí cách dòng phụ đề | §3; R-TEXT-CONTRAST |
| D7 | (art-director) chấm màu bay về bánh xe nhưng không có ô nào gần màu đó | Điểm kết của đường nối phải là ô gần đúng màu vừa lấy | art-director R7 |
| D8 | (art-director) vòng khoanh hồng chìm trên vật cam (1,5:1) | Phần tử chỉ dẫn đo tương phản ≥ 3:1 với nền nó nằm trên | art-director R6 |

### E. Giao hàng
| ID | Sự cố | Quy tắc | Cưỡng chế |
|---|---|---|---|
| E1 | Play từ chối ảnh tablet 10 MB → 2 lượt đẩy hỏng | Đúng cỡ + ≤ 8 MB ngay từ pipeline; preflight mọi ngôn ngữ trước khi ghi | `play_push_screenshots.mjs` preflight; R-FILES |
| E2 | Apple trả 500 tạm thời → dừng cả lượt, chạy lại tay | Đẩy có retry + bỏ qua ngôn ngữ đã khớp checksum + song song | `asc_push_version_screenshots.mjs` |
| E3 | Khoá Team thiếu `iss` → 401 đọc như sai quyền | Script đẩy phải ký đúng loại khoá | đã vá |
| E4 | Claim chưa xác nhận lên Play live | `pending_confirmations`: lint WARN; iOS in nhắc; **Play DỪNG tới khi có `--ack-pending`** (chỉ thêm sau khi Leader đồng ý trong phiên); Leader quyết giữ/hoàn tác | `R-CLAIMS`; `play_push_screenshots.mjs` |
| E5 | Đẩy ghi đè ảnh live | Backup ảnh live (độ phân giải gốc) TRƯỚC khi ghi đè — bản nháp/live không khôi phục được qua API | `scripts/asc_screenshots_backup.py`, `scripts/play_screenshots_backup.mjs` |
| E6 | Ngôn ngữ/listing lỗi chỉ lộ SAU khi vài ngôn ngữ đã lên live; script thoát 0 dù có ngôn ngữ lỗi; log mất khi crash | Preflight cả bộ (ảnh + listing + metadata) trước ghi; đối chiếu sha256 trước commit; exit ≠ 0 khi có ngôn ngữ không đạt; log ghi dần | `aso-store-push.md` §1 |

### F. Header / Search Result của App Store (§12)
| ID | Review gốc (Leader 23/10/2026) | Quy tắc | Cưỡng chế |
|---|---|---|---|
| F1 | "header không cần text, chỉ cần 1 tranh đã tô đủ"; "tranh full frame luôn, không phải tranh trên 1 cái background — tự mở rộng tranh cho kín frame" | Header = MỘT tranh kín khung, không chữ, không thẻ/viền/nền phụ; thiếu độ rộng thì mở rộng tranh (outpaint) giữ trung thành phần giữa | §12 P9; `R-CREATIVE-ART` |
| F2 | "search result vẫn nên thêm text 'make a lovely mess' (chỉ title, không subtitle), cùng style khung 1, khác size" | Search Result có tiêu đề khung 1 (cùng phông/gradient/gạch uốn), KHÔNG subtitle; bản địa hoá theo `store_map`, chữ dài tự co | §12 P10; `R-CREATIVE-ART` (chữ ⇒ phải khai bản địa hoá) |
| F3 | "bỏ palette + các loại brush, thay vào đó thêm tranh vào để gọn gàng hơn" | Search Result không bánh xe/công cụ/cọ/giọt sơn — chỉ tranh + nền + sao | §12 P10 |
| F4 | "tiêu đề ra chính giữa, fill rất nhiều tranh xung quanh, 'a mess' thật nhưng nhìn rõ từng tranh, điểm nhìn rõ; tách 2 dòng" | Tiêu đề 2 dòng ở GIỮA (điểm nhìn #1), vành tranh bao quanh; "mess" = chồng nhẹ + nghiêng + dày, KHÔNG che chủ thể (lõi thẻ bị che ≤ 22%) | `build_search_collage.py --audit` |
| F5 | "bớt viền trắng quanh các tranh, tranh đè lên nhau một chút, số lượng dày hơn" | Viền thẻ ≈ 1,4% cạnh; **cắt sát vùng tranh** (file nguồn có lề trắng/trong suốt làm viền thật dày gấp 5–8 lần) + nền pastel nhuộm (multiply) cho tranh nền trắng; chồng 10–25%; ≥ 20 thẻ | `--audit` (chồng "sợi tóc", khe mỏng) |
| F6 | "dãn các ảnh gần trung tâm ra một chút để tập trung vào text" | Thẻ/washi cách khối chữ ≥ 150 px (đo bằng đa giác, KHÔNG lấy mẫu lưới) | `--audit` mã GẦN-CHỮ |
| F7 | "tranh góc trên-trái tô FULL; background hơi nhạt, chữ sáng thiếu nổi, làm nền đậm như các bản screenshot" | Tranh nửa nét–nửa màu CHỈ ở khung 1 của bộ screenshot; ảnh creative khác tô đủ. Nền phải đậm bão hoà ngang bộ screenshot (đo vùng nền quanh chữ ≈ RGB 94,57,175; tương phản chữ nhấn ≥ 3 ở MỌI chữ cái, đo theo ô cục bộ) | `build_search_collage.py` DEEPEN + pool; art-director R6 |
| F8 | (art-director vòng 1) khe/nêm tím mảnh giữa hai thẻ, chồng "sợi tóc", góc thẻ chạm nhau, washi bị che/cắt vụn, tranh bị cắt chủ thể ở mép | Mọi giao điểm thẻ hoặc chồng ≥ 8% hoặc cách ≥ 45 px (không nửa vời); chỉ vẽ washi còn thấy ≥ 60%; đừng lấy mẫu lưới 26×26 để đo (bỏ sót góc) | `--audit` mã KHE-MỎNG / CHỒNG-SỢI-TÓC / KHE-HẸP |

---

## 10. Manifest (`showcase-manifest.json`) — nguồn cho lint

```json
{
  "product": "<MÃ>",
  "asset_sources": "design-sources.md",
  "palettes_file": "builders/palettes.json",
  "region_counter": {"module": "<đường dẫn trong product-info>/author_colorway.py", "func": "regions", "min_area": 350},
  "compose_report": "<đường dẫn từ gốc repo>/compose_report.json",
  "required_features": ["<tính năng Leader bắt buộc nêu>"],
  "targets": {"apple_iphone": {"store": "apple", "folder": "apple", "w": 1290, "h": 2796, "min": 3, "max": 10, "max_bytes": null},
              "play_tablet":  {"store": "play", "folder": "play_tablet", "w": 1548, "h": 2064, "min": 1, "max": 8, "max_bytes": 8000000}},
  "locales": {"apple": ["en-US", "de-DE"], "play": ["en-US"]},
  "rules": {"unique_art": true, "unique_hero_palette": true, "partial_color_frames": [1], "no_own_logo": true,
            "hero_frames": [1, 8], "min_hero_regions": 55, "require_roles": true, "mixed_device": true,
            "palette_max_hue_overlap": 0.35, "palette_min_delta_e": 20,
            "pairs": [{"frame": 3, "same_art": ["canvas", "sample"]}]},
  "arts": {"<mã tranh>": {"regions": 67, "title": "…", "source": "<đường dẫn kho>"}},
  "builders": {"dir": "builders", "frame_scripts": {"1": ["build_1.py"]}},
  "frames": [{"n": 1, "slug": "hook", "role": "hook|feature|proof|closer", "pattern": "P1", "features": ["…"],
              "feature": "…", "proof": "<thứ nhìn thấy chứng minh tính năng>",
              "arts": ["<mã>"], "art_roles": {"canvas": "<mã>", "sample": "<mã>"}, "hero_arts": ["<mã>"],
              "hero_palettes": ["<tên trong palettes_file>"], "partial_color": true,
              "elements": ["device", "wheel", "tools"],
              "claims": [{"text": "…", "status": "message|verified|pending", "evidence": "<đường dẫn>"}]}],
  "creative_assets": {"folder": "creative-assets", "items": [
    {"id": "header", "file": "header_3840x1646.png", "w": 3840, "h": 1646, "ratio": "21:9", "art": "<mã>", "text": false, "on_product_page": true},
    {"id": "search-result", "file": "search-result_3840x2560.png", "w_range": [1920, 3840], "h_range": [1280, 2560], "ratio": "3:2", "art": "<mã hero>", "text": true, "localized": true, "per_locale": true, "store": "apple"}]},
  "pending_confirmations": [{"id": "…", "frames": [3], "text": "…", "live_on": ["play"]}]
}
```

- `asset_sources`: đường dẫn **tương đối `products/<MÃ>/product-info/`** (lint thử thêm gốc sản phẩm và thư mục manifest). `compose_report`: tương đối **gốc repo**; file này nằm trong scratchpad (không vào git) nên trên máy chưa dựng, lint chỉ WARN "chưa đo chữ".
- `palettes_file`: `{tên bảng: [mã #hex…]}` — dữ liệu để đo `R-PALETTE-DIST`. `regions`: số vùng tô được theo `region_counter` (định nghĩa chuẩn §7.2; đếm lại bằng `--recount-arts`).
- Thiếu khoá bắt buộc (targets thiếu `store`, frame thiếu `proof`…) → `R-MANIFEST` đỏ ngay — không để phép kiểm phía sau lặng lẽ biến mất.

Chạy: `python scripts/aso-screenshot/showcase_lint.py --product <MÃ> [--root <thư mục ảnh>] [--recount-arts] [--no-files] [--selftest]` → PASS/WARN/FAIL theo mã `R-…`, exit ≠ 0 nếu có FAIL. Thư mục ảnh đích vắng hoàn toàn trên máy (Finalized không nằm trong git) → WARN, không FAIL; thư mục có mà thiếu/sai ảnh → FAIL.

| Mã | Đo gì | Dòng sổ §9 |
|---|---|---|
| `R-MANIFEST` | manifest đủ khoá bắt buộc (hạ tầng) | — |
| `R-ART-UNIQUE` / `R-ART-DETAIL` | mỗi tranh 1 khung / hero ≥ sàn vùng tô được | C2 / C1 |
| `R-PALETTE-UNIQUE` / `R-PALETTE-DIST` | không trùng tên bảng màu giữa khung / bảng cùng khung khác nhau thật (đo) | C7 / C6 |
| `R-PARTIAL` / `R-PAIR-SAME-ART` | tô dở chỉ khung hook / cặp trước–sau cùng tranh | C4 / C3 |
| `R-NO-LOGO` / `R-MIXED-DEVICE` | không logo / trộn có–không bezel | B6 / A3 |
| `R-FEATURES` / `R-CLAIMS` | đủ tính năng + hook/closer + `proof` / claim có trạng thái, pending được theo dõi | B2, B3 / B3, E4 |
| `R-CREATIVE-ART` / `R-CREATIVE-FILES` | Header/Search Result (§12): tranh Header không trùng screenshot cùng trang, asset không chữ hoặc đã bản địa hoá / đúng cỡ + tỉ lệ Apple, RGB không alpha | C2 / §12 |
| `R-ASSET-SOURCES` / `R-BUILDER-ARTS` | nguồn tài sản đã ghi / manifest khớp mã tranh trong mã dựng (hạ tầng) | A6 / — |
| `R-FILES` | số ảnh, tên, px, RGB không alpha, dung lượng, mọi locale × đích | E1, B7 |
| `R-TEXT-FIT` / `R-TEXT-CONTRAST` | chữ vừa khung / tương phản chữ–nền mọi ngôn ngữ (thiếu số đo = đỏ) | D6, B4 |

Những dòng §9 KHÔNG có cổng máy (cần mắt art-director hoặc Leader): C5, C8–C11, D1–D5, D7, D8, A2, A5, A7, B1, B8, B9 — bảng kiểm art-director ở `art-director/SKILL.md`.

---

## 11. Bắt đầu một sản phẩm mới (checklist)

1. Tạo `products/<MÃ>/product-info/aso-showcase/` với README + manifest (copy từ sản phẩm tham chiếu, xoá nội dung riêng).
2. Điền `design-sources.md` (nguồn thiết kế + kho nội dung) — **một lần**, để lần sau không phải hỏi.
3. Xuất UI thật theo thành phần; lấy bezel chính thức; chuẩn bị phông thương hiệu (kiểm phủ glyph mọi ngôn ngữ cần).
4. Copy bộ dựng của sản phẩm tham chiếu làm khuôn; đổi **khối hằng số sản phẩm** ở đầu `kit.py` (kích thước, tông nền, màu bánh xe, đường dẫn bezel, phông) — logic dựng giữ nguyên.
5. Làm **khung hook** trước, cho Leader/art-director chốt ngôn ngữ thị giác, rồi mới nhân ra.
6. Chạy lint + art-director từng ảnh, trình Leader bằng contact sheet trước/sau.

---

## 12. Creative asset mới của App Store — Header trang sản phẩm + ảnh Search Result

> Nguồn (đọc 23/10/2026): Apple Developer News "Showcase your apps with new assets on the App Store" (05/10/2026) + trang *Creative assets specifications*, *App Store asset best practices*, *Manage your App Store assets*. Số liệu dưới đây là của Apple tại ngày đọc — đổi thì sửa ở đây trước.

**Điều kiện dùng.** Tuỳ chọn; chỉ hiện trên iOS/iPadOS **27 trở lên**. Không có asset thì Apple dùng In-App Events / app preview / screenshot như cũ → **không bỏ bộ screenshot**. Nộp qua Asset Library (có thể nộp trước cho mùa vụ, không cần bản app mới; được review theo bản app mới nhất). Vai trò cần có: Account Holder, Admin, App Manager hoặc Marketing. Trước khi đầu tư lớn, đo tỉ lệ người dùng đã ở bản 27 của chính sản phẩm (GA4: `device.operating_system_version`, người dùng duy nhất 7 ngày) — đừng đoán.

**Kích thước (ảnh: KHÔNG alpha).** Header 21:9 **3840×1646** (jpg/jpeg/png) hoặc 16:9 **5244×2950** (png) · Search Result 3:2 **1920×1280 → 3840×2560** (jpg/jpeg/png) hoặc 16:9 5244×2950 (png) · video 5–30 giây, 30/60 fps, lặp, tắt tiếng mặc định. Ảnh 16:9 PNG dùng chung được cho cả hai chỗ (asset "universal"). Apple không nêu dung lượng tối đa cho hai chỗ này.

**Luật nội dung của Apple.** Tránh giá/giảm giá/URL/©, giải thưởng chưa nhận hoặc nhãn của Apple (Editors' Choice…), logo nền tảng khác, nội dung vượt mức 4+. Chữ (nếu có) = cụm ngắn **bổ sung** cho hình chứ không mô tả lại hình, và phải bản địa hoá mọi ngôn ngữ app hỗ trợ. Vật chính nằm GIỮA (tránh bị cắt trên các máy/hướng). Header: một ý rõ, nghĩ cho người lần đầu. Search Result: mục đích hiện ngay + cho thấy trải nghiệm thật. Vùng an toàn chính xác nằm trong template của Apple (Figma/Photoshop/Pixelmator/Sketch); chưa tải thì giữ vật chính cách mép ≥ 10% ngang / ≥ 8% dọc, phần tràn mép chỉ là trang trí.

**Khuôn P9 — Header (không chữ, tranh KÍN KHUNG).** Một tranh nghệ sĩ tô sẵn phủ trọn khung 21:9, không thẻ/viền/nền phụ (Leader F1). Tranh gốc vuông nên **mở rộng hai bên bằng GPT Image** (`mcp__codex-imagegen__generate_image`, tham chiếu = bản màu của tranh, yêu cầu "tái tạo trung thành phần giữa, kéo dài cảnh sang trái/phải cùng nét/bảng màu, không chữ/viền") → ra ~1916×821 → phóng 2× Lanczos + làm nét nhẹ (unsharp 50%; 100% gây viền sáng quanh nét) vào 3840×1646. Lời nhắc + ảnh nguồn AI lưu trong repo ở `products/<MÃ>/product-info/aso-showcase/sources/` (AA: `header_panorama_PROMPT.txt`, `header_panorama_ai_1916x821.png`; `setup_workdir.py` chép vào `art_src/`) — **đầu ra AI không tái lập chính xác, giữ file nguồn**. Kiểm: không logo/chữ ký ẩn, không viền trắng/lề, không lặp mẫu, không nối lộ; vật chính ở giữa; lá/cuống không chạm mép trên (Apple có thể cắt ~75% chiều cao). Ghi `generated: ai_outpaint` trong manifest.

**Khuôn P10 — Search Result "a lovely mess" (CÓ tiêu đề, collage tranh).** Tiêu đề khung 1 tách **2 dòng ở CHÍNH GIỮA** (điểm nhìn #1; 340 px, chữ dài tự co để khối chữ ≤ 1900 px rộng; vệt tối violet hình elip phía sau để chữ nhấn hồng→vàng đạt ≥ 3:1 ở mọi chữ cái), bao quanh là **~23 thẻ tranh ĐÃ TÔ** — tranh Header tô full ở góc trên-trái làm điểm nhìn #2, tranh nghệ sĩ tô sẵn + tranh bộ screenshot xen nhau (mỗi tranh một lần), thẻ chồng 10–25%, nghiêng ±3–12°, to-nhỏ xen kẽ, thẻ nhỏ nằm trên thẻ lớn. Viền thẻ mỏng (≈1,4% cạnh), **cắt sát vùng tranh** và nhuộm nền pastel (multiply) cho tranh nền trắng (khác tông nhau giữa hai thẻ liền kề). Nền violet ĐẬM bão hoà ngang bộ screenshot (bgart + lớp nhân màu `DEEPEN`). Không bánh xe/cọ/giọt sơn. Dữ liệu bố cục + cổng đo nằm ở `build_search_collage.py` (`LAYOUTS`, `--audit`); bản địa hoá = `--decks all`.

**Quy tắc kèm theo.** (a) Tranh Header không trùng tranh nào trong bộ screenshot cùng trang (C2); Search Result không cùng màn nên được dùng lại tranh Header và tranh bộ screenshot. (b) Lớp màu: nếu kho có bản nghệ sĩ tô sẵn (SVG Illustrator, nhóm "Mang" = mảng màu, "Net" = nét) thì dùng bản đó; kéo + render bằng `render_arts.py` (Drive file id nằm trong file đó và `design-sources.md`). (c) Soi ở khổ nhỏ: Header thu 390 px rộng, Search Result thu 600 px rộng — chữ vẫn đọc ngay, từng tranh vẫn nhận ra. (d) Quyền dùng tranh trong kho cho quảng bá store (Tầng 1 trong checklist quyền) vẫn mở như ở bộ screenshot — nay áp cho cả các tranh nghệ sĩ dùng ở Search Result (AA: 10). (e) Đo hình học bằng **đa giác** (shapely) chứ đừng lấy mẫu lưới; kiểm `--audit` = 0 vấn đề rồi mới render, và **kiểm mtime PNG sau mỗi lần dựng** (một lần render im lặng không ghi đè làm ảnh xem trước cũ trông như "sửa không ăn").
(f) Chưa có template Apple nên chưa biết vùng an toàn: vành tranh sát mép là trang trí, tiêu đề + hero nằm trong ô giữa.
