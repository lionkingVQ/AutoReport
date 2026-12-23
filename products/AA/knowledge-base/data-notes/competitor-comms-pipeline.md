# Data notes — Pipeline dựng báo cáo truyền thông và IMC đối thủ của AA (đợt 15–17/10/2026)

> **Cập nhật:** 28/10/2026 | **Nguồn:** thư mục `products/AA/scratchpad/comms-research-20261013/` (liệt kê bằng `ls`, đọc đầu các script nhỏ ngày 28/10/2026); hai báo cáo trong `products/AA/Reports/Competitors/all/2026/10/` (15/10 và 17/10/2026); ghi chú phiên làm việc của LuongTD ngày 16/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần sửa nội dung hoặc dựng lại trang “Competitor Marketing Analysis” (5 tab) của AA, hoặc làm đợt nghiên cứu truyền thông đối thủ tương tự cho sản phẩm khác.

---

## 1. Pipeline nằm đâu, máy nào có

**Loại:** Observation | **Độ tin:** ✅ Verified — `ls`, `git check-ignore`, `git ls-files` ngày 28/10/2026

- Dữ liệu agent, mã dựng trang và ảnh nguồn nằm ở `products/AA/scratchpad/comms-research-20261013/`. Thư mục này bị `.gitignore` chặn (dòng `scratchpad/`) nên máy khác `git pull` KHÔNG có.
- Phần đã commit (7b07dd04, 18/10/2026): hai báo cáo .md (15/10: kênh, nội dung, đối tượng, thông điệp, IMC của 4 hãng; 17/10: IMC chi tiết từng hãng, đánh giá Blue Ocean, phương án cho AA), trang HTML `products/AA/Reports/Visual/all_visual_competitors_202610_editorial_2026-04_2026-10.html` và 343 ảnh trong `products/AA/Reports/Visual/assets/competitor-marketing-analysis/img/`. Danh sách nguồn của từng IMC không được chép vào .md: 66/66 thẻ chỉ ghi “liệt kê trong JSON và trong artifact”.
- Bản đầy đủ chỉ có trên máy của LuongTD, hai nơi cùng một máy: ổ D: (hỏng dần, chưa thay tính tới 25/10/2026, xem `knowledge-base/methodology/process-incidents.md` #16) và bản sao lưu 24/10/2026 ở ổ C:. Chưa có bản thứ ba trong git.
- `_out/` + `_artifact/` là đợt 15/10, `_out2/` + `_artifact2/` là đợt 17/10 (suy từ ngày sửa thư mục); các mục dưới nói về đợt 17/10.

## 2. Các lớp của pipeline

**Loại:** Observation | **Độ tin:** ✅ Verified — đối chiếu từng đường dẫn bằng `ls` ngày 28/10/2026 và đọc đầu `wrap.py`, `shoot.py`, `make_report.py`, `export_repo.py`, `publish_prep.py`, `validate_json.py`

Đường dẫn tính từ `products/AA/scratchpad/comms-research-20261013/`.

| Lớp | Ở đâu | Việc làm |
|---|---|---|
| Dữ liệu agent | `_out2/*.json`: `<hãng>_imc_v`, `<hãng>_tab_v`, `<hãng>_ads_v` (hãng = lake, pigment, colora, colorpop) · `aafacts` · `nc_a`, `nc_b` · `canvas_1..3` · `patterns` · `blue_v` · `strat_1..3_options` · `judge_1..3` · `vacancy_1..3` · `final` | Kết quả từng bước của workflow; bản `_v` là bản đã qua kiểm chứng |
| Thu thập | `_tk/` (`ig_pull.py`, `adlib_pull.py`, `vid_pull.py`, `web_shot.py`, `appstore_assets.py`…) | Kéo nguồn công khai: Instagram Graph API chỉ đọc, Meta Ad Library US, yt-dlp, website/blog, App Store lookup. KHÔNG dùng Sensor Tower, AppTweak |
| Kiểm khuôn JSON | `_tk/validate_json.py --schema <tên> --file <json>` (tên: imc, ads, tab, aafacts, nc, canvas, patterns, blue, options, judge, vacancy, final) | Thoát 0 = đúng khuôn; thoát 1 = in lỗi theo từng trường |
| Dựng trang | `_artifact2/build.py` + `template.html` | Ra `site/index.html` (không có khung doctype) và ảnh `site/img/` |
| Kiểm trang | `_artifact2/wrap.py`, rồi `python scripts/visual_lint.py --html site/_lint.html`; `_artifact2/shoot.py` | `wrap.py` bọc `index.html` vào khung doctype/head/body (Artifact tự bọc lúc đăng) để lint chạy được; `shoot.py` bấm từng tab thật, cuộn để nạp ảnh, chụp ở 1440 và 390 (đối số `dark` cho nền tối), cắt lát, đo tràn ngang |
| Báo cáo .md | `_artifact2/make_report.py` | Đọc `_out2/*.json`, ghi báo cáo 17/10 vào `products/AA/Reports/Competitors/all/2026/10/` (đổi nơi ghi bằng biến `REPORT_DEST`), sau đó chạy `scripts/report_lint.py` |
| Đưa vào repo | `_artifact2/export_repo.py` | Chép `site/_lint.html` + ảnh sang `products/AA/Reports/Visual/`, đổi đường dẫn ảnh `img/` thành `assets/competitor-marketing-analysis/img/` |
| Chia lô đăng | `_artifact2/publish_prep.py` → `pub_batches.json` | Xem mục 7 |
| Workflow tiếp nối | `_artifact2/gen_part2.py` → `wf_part2.js`; `gen_part3.py` → `wf_part3.js` | Sinh script chỉ gồm các bước còn lại: phần 2 (mẫu hình ngành, Blue Ocean, 3 chiến lược gia × 3 phương án, 3 giám khảo + 3 người kiểm khoảng trống, tổng hợp, rà cuối), phần 3 (sửa các khoảng trống mức trung bình rồi kiểm lại). Script workflow gốc `aa-imc-blue-ocean-…js` nằm trong thư mục session Claude của máy LuongTD (`~/.claude/projects/…/workflows/scripts/`), không có trong repo |

## 3. Trang 5 tab và thẻ IMC

**Loại:** Observation | **Độ tin:** ✅ Verified — đọc HTML đã commit và báo cáo 17/10 ngày 28/10/2026

- Năm tab: `Tổng quan` · `Lake` · `Pigment` · `Colora` · `Color Pop`. Phần Blue Ocean và phương án cho AA nằm TRONG tab `Tổng quan`, không có tab riêng.
- Báo cáo 17/10 có 66 thẻ IMC (Lake 16, Pigment 16, Colora 17, Color Pop 17). Mỗi thẻ có: Loại / trạng thái / thời gian · Làm gì · Mục tiêu suy luận · Cách chạy (từng bước) · Thông điệp chính và phụ · Kênh / định dạng · Nghệ sĩ / đối tác · Ưu đãi / CTA · Kết quả quan sát · Điều đáng học · Bằng chứng.

## 4. Vì sao có trang này

**Loại:** Decision | **Độ tin:** 🟡 Likely — (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 với cấu trúc báo cáo 17/10); chưa đối chiếu được tin nhắn gốc

- Leader MKT - LuongTD cần báo cáo đối thủ chia 5 tab; mỗi IMC phải nói rõ làm gì, chạy từng bước ra sao, thông điệp là gì; kèm đánh giá Blue Ocean và phương án cho AA. Làm lại hay mở rộng thì dùng đúng pipeline này.

## 5. Cách sửa và dựng lại

**Loại:** Recommendation | **Độ tin:** 🟡 Likely — (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 bằng cách đọc các script, chưa chạy lại cả chuỗi)

1. Sửa nội dung = sửa JSON trong `_out2/` (chạy `validate_json.py` tới khi thoát 0) hoặc sửa `build.py` / `template.html`, rồi chạy lại `build.py`. Không viết tay HTML.
2. Kiểm: `wrap.py` → `python scripts/visual_lint.py --html site/_lint.html` (0 FAIL mới qua) → `shoot.py` xem từng tab ở 1440 và 390.
3. Báo cáo .md: `make_report.py`, rồi `scripts/report_lint.py`. Đưa trang vào repo: `export_repo.py`. Đăng link: mục 7.
4. Ba bẫy:
   - Mọi script trong scratchpad gõ cứng đường dẫn tuyệt đối của máy LuongTD (`D:/eUp/...`) nên không chạy được trên máy khác nếu chưa sửa; đừng chép nguyên vào `scripts/` (trái `.claude/rules/portability-dev.md` §2).
   - `export_repo.py` ghi .html vào `products/AA/Reports/Visual/`, vùng mà cổng `scripts/visualizer_gate_guard.py` canh: phiên phải gọi skill `visualizer` trước (script dùng-một-lần ở scratchpad không được miễn; trang này không mang marker `<!-- visualizer` nên không có đường khác). Cổng cũng chặn lệnh `python -` mở file .html trong vùng đó dù chỉ để đọc (đo 28/10/2026): đọc bằng `grep`.
   - `export_repo.py` xoá cả thư mục ảnh `Reports/Visual/assets/competitor-marketing-analysis/img/` rồi chép lại từ `site/img/`; chỉ chạy khi `site/img/` còn đủ ảnh (script có `assert` dừng nếu thiếu ảnh trang cần).

## 6. Chạy lại một bước: cất bản sao trước

**Loại:** Observation | **Độ tin:** 🟡 Likely — (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026: có hai thư mục sao lưu trong `_out2/`)

- Agent kiểm chứng ghi ĐÈ lên các file `_v.json` (theo memory). Trước khi chạy lại một bước, kiểm các `_v.json` chưa bị đổi (xem ngày sửa) rồi cất bản sao.
- Pipeline đã cất bản sao trước hai bước: `_out2/bak_before_verify/` (9 file: `blue_v`, `final`, `patterns`, `strat_1..3_options`, `vacancy_1..3`) và `_out2/bak_before_fix/` (11 file, thêm `nc_a`, `nc_b`).

## 7. Đăng Artifact: 343 ảnh phải chia hai lần

**Loại:** Observation | **Độ tin:** 🟡 Likely — số liệu đo lại 28/10/2026; cách gọi publish theo memory (ghi 16/10/2026), lệnh gốc không còn để đối chiếu

- Trang dùng 343 ảnh (23.652.412 byte ≈ 22,6 MB; nhúng base64 ra ≈ 30 MB, vượt trần 16 MB của một trang) nên phải đăng dạng nhiều file. `site/img/` có 415 file nhưng chỉ 343 file được trang dùng.
- Công cụ Artifact (mô tả ngày 28/10/2026): MỖI LẦN publish tối đa 255 file và 64 MB; một bản chứa tối đa 511 file / 256 MB; lần publish sau thêm vào file đã có ở cùng `url`. 343 ảnh + trang vượt 255 file nên phải đăng hai lần. Đây là số của nền tảng, đổi thì sửa mục này.
- `publish_prep.py` đọc `site/index.html`, lấy các ảnh `img/…` được dùng, chia lô tối đa 240 file và 55 MB (chừa biên) rồi ghi `pub_batches.json`; đo: hai lô 240 + 103.
- Cách đăng: tham số `root` = `…/_artifact2/site`, `files` là danh sách đường dẫn tương đối `img/…` (đường dẫn đăng trùng đường dẫn trong thẻ ảnh); đăng trang cùng lô đầu, rồi đăng lô còn lại vào cùng `url`.
