# Data notes — Mã dựng và bằng chứng của nghiên cứu TOEIC VN (MTC, 24/10/2026)

> **Cập nhật:** 29/10/2026 | **Nguồn:** ghi chú phiên làm việc (24/10/2026), đối chiếu với thư mục làm việc, `.gitignore` và git ngày 28–29/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần sửa, làm lại hoặc mở rộng hai báo cáo nghiên cứu TOEIC VN của MTC, hoặc gặp đường dẫn `products/MTC/scratchpad/…` trong báo cáo mà mở không ra.

---

## Cái gì nằm trong git, cái gì chỉ có trên một máy

**Loại:** Observation | **Độ tin:** ✅ Verified

- **Trong git** (commit `7397edd7`, 25/10/2026): hai báo cáo `products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md` và `products/MTC/Reports/Competitors/vn/2026/10/vn_competitors_all_20261024_toeic-competitor-landscape_2026-10.md`, cùng sổ 78 quảng cáo đối thủ `products/MTC/Raw Data/UA/Competitor Ads/toeic-vn_20261024/manifest.csv`. Trang tổng hợp là artifact riêng tư của LuongTD (link ghi trong thông điệp commit, chỉ chủ sở hữu mở được).
- **Chỉ có trên máy LuongTD:** mã dựng, JSON trung gian và toàn bộ bằng chứng gốc nằm ở `products/MTC/scratchpad/mr-20261024/` (2.844.787 KB theo `du -sk`, đo 28–29/10/2026). `.gitignore` chặn thư mục `scratchpad/` (dòng 35) và 78 video quảng cáo (~380 MB, `*.mp4`). Máy khác pull về không có chúng, nên các đường dẫn `products/MTC/scratchpad/mr-20261024/…` trong báo cáo mở không ra. Thư mục này CHƯA có bản sao nào ngoài ổ D: (đã kiểm 29/10/2026: bản sao lưu ngày 24/10/2026 ở ổ C: của máy LuongTD không có `products/MTC/`), trong khi ổ D: đang hỏng vật lý (`knowledge-base/methodology/process-incidents.md` #16) — cần LuongTD sao lưu nếu còn muốn giữ mã dựng và bằng chứng gốc; Phụ lục D của báo cáo Research và Phụ lục C của báo cáo Competitors đã nói điều này ở mục Caveat phương pháp.
- **Cây thư mục** (`ls` ngày 28–29/10/2026): `_out/` (JSON, `synth/`, `reports_draft/`), `_tk/` (14 script, 1.160 dòng), `_site/` (4 script, một khung trang, `img/` 154 ảnh, `fonts/` 2 font), cùng bốn nhóm bằng chứng thô `market/`, `competitors/` (~1,3 GB), `discovery/`, `ads_digest/` (~1 GB).
- **Chưa đưa mã dựng lên git.** Mã còn giá trị khoá cứng của đợt này (ngày, người yêu cầu, tên sản phẩm; `make_wf2b.py` còn đường dẫn tuyệt đối), nên chưa đặt nguyên xi vào `scripts/` được.

## Dòng chạy từ JSON đến báo cáo và trang

**Loại:** Observation | **Độ tin:** 🟡 Likely (đọc theo docstring và mã từng script; chưa chạy lại cả chuỗi)

1. Kết quả từng agent trong các đợt Workflow được rút ra JSON bằng `_tk/extract_journal.py`. Rồi gộp: `merge_market.py` ra `_out/market_final.json`, `merge_competitors.py` ra `_out/competitors_final.json`, `assemble_synthesis.py` ra `_out/synth/synthesis.json`.
2. `patch_synthesis.py` áp các đính chính của người soát độc lập vào `synthesis.json`. **Chạy lại sau mỗi lần `assemble_synthesis.py` ghi đè**, nếu không các câu sai quay lại.
3. `overview_main.py` chạy trước `overview_reco.py`: file sau đọc `_out/overview.json` do file trước tạo (khối Chốt, trả lời nhanh; phần định vị và Đợt 1 điền khi có kết quả chấm). `overview_dims.py` ghi riêng khoá `dim_summaries`.
4. `make_report.py <thư mục ra>` dựng hai file .md từ JSON (đợt này ra `_out/reports_draft/`). `lint_as.py <nháp.md> <đường dẫn đích tương đối repo>` chạy `report_lint` như thể file đã nằm ở đích (lý do: `scripts/README.md`, mục `report_lint.py`). Qua cổng mới chép sang `products/MTC/Reports/…`. Hai bản trong git trùng nội dung với hai bản nháp (so ngày 28–29/10/2026, bỏ khác biệt ký tự xuống dòng).
5. Lệnh chạy trên Windows: `python -X utf8 <script> …`.

## Trang tổng hợp (Artifact)

**Loại:** Observation | **Độ tin:** ✅ Verified

- `python -X utf8 build_site.py` (script nằm trong `_site/`) dựng trang `_site/index.html` (2,2 MB) từ khung `_site/template.html`; nó gọi `sections.py`, và `sections.py` gọi `sec_competitors.py` cùng `sec_more.py`. Hàm `put_image` chép ảnh bằng chứng vào `_site/img/`, hạ về rộng tối đa 900 px, chất lượng 72.
- Publish MỘT lần với `root` là thư mục `_site` và `files` dạng danh sách: 154 ảnh + 2 font (`MomoTrustDisplay-Regular.ttf`, `MomoTrustSans-VariableFont_wght.ttf`) + trang `_site/index.html` = 157 file, dưới giới hạn 255 file mỗi lượt publish của công cụ Artifact (theo mô tả công cụ Artifact hiện hành; công cụ có thể đổi giới hạn).
- Trang và hai báo cáo dựng từ CÙNG bộ JSON ở `_out/` nên số liệu khớp nhau; muốn đổi số thì sửa JSON rồi dựng lại cả ba.

## Quy tắc khi sửa hoặc mở rộng

**Loại:** Recommendation | **Độ tin:** 🟡 Likely (cách làm đã dùng ở đợt này)

- Đổi nội dung: sửa JSON (`_out/*.json`) hoặc script dựng rồi chạy lại cả chuỗi; không sửa tay `.md` hay trang đã sinh vì lần dựng sau ghi đè.
- Workflow bị ngắt do hết hạn mức phiên: viết script tiếp nối chỉ gồm các bước còn lại, dùng lại bằng chứng đã lưu. Đợt này có `make_wf2b.py` (chạy lại đợt đào sâu đối thủ) và `make_wf3b.py` (dựng lại đợt tổng hợp).
- Mở rộng sang thị trường khác: mã dựng và JSON chưa có trong git (mục đầu file), nên việc làm lại phải chạy từ máy LuongTD hoặc đưa mã lên git trước.

## Chỗ mã dựng xử lý các bẫy khi xuất báo cáo

**Loại:** Observation | **Độ tin:** ✅ Verified

- **Đường dẫn tuyệt đối do agent ghi:** `_tk/make_report.py` bỏ tiền tố ổ đĩa bằng `LOCAL_RE` (dòng 32, dùng ở dòng 72); `_site/build_site.py` làm lại ở dòng 409. Trang dựng xong còn 0 chuỗi dạng ổ đĩa (đếm ngày 28–29/10/2026). Bài học chung: `knowledge-base/methodology/analytical-discipline.md` §15.
- **Cổng W7 của `report_lint`:** bảng `REPHRASE` (`make_report.py`, dòng 39–43) diễn đạt lại hai từ bị đếm nhầm; `finalize()` rút URL về tên miền và gom địa chỉ đầy đủ vào khối mã “Phụ lục — Địa chỉ nguồn đầy đủ” cuối báo cáo. Hai báo cáo trong git qua cổng, không còn phát hiện nào (chạy lại ngày 28–29/10/2026). Chi tiết bẫy: `scripts/README.md`, mục `report_lint.py`.
- **Ảnh bị che:** `BLOCKED_IMG` (`_site/sec_competitors.py`, dòng 15–21) liệt kê 10 ảnh loại khỏi trang, soi bằng mắt 25/10/2026; số liệu của các hãng đó vẫn nằm trong chữ của hồ sơ. Bài học chung: `analytical-discipline.md` §16.
