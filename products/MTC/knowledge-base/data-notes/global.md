# Ghi chú dữ liệu — Chung

> **Cập nhật:** 29/10/2026 | **Nguồn:** hai báo cáo trong `products/MTC/Reports/` (commit 7397edd7, 25/10/2026), thư mục `products/MTC/Raw Data/UA/Competitor Ads/toeic-vn_20261024/`, `config/projects.json`; ghi chú phiên làm việc 25/10/2026, kiểm lại 29/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: bắt đầu bất kỳ việc nào cho MTC (thị trường khác, khảo sát, brief, ASO, quảng cáo) để biết dữ liệu nào đã có, nằm ở đâu và vì sao một số file không xuất hiện sau `git pull`.

---

## Nguồn dữ liệu đang dùng

**Loại:** Observation | **Độ tin:** Verified

MTC (Migii TOEIC) chưa phát hành (`active: false`, `tier: incubating` trong `config/projects.json`), nên trong `products/MTC/` chưa có số nội bộ; dữ liệu hiện có là dữ liệu công khai gom cho hai báo cáo nghiên cứu thị trường Việt Nam. Việc MTC tiếp theo (thị trường khác, khảo sát, brief) bắt đầu từ hai báo cáo này. Các việc cần Leader quyết nằm ở dòng "Cần quyết", mục 0 của báo cáo nghiên cứu.

| Nguồn | Nằm ở đâu | Ngày | Dùng cho |
|---|---|---|---|
| Báo cáo nghiên cứu thị trường và người học TOEIC Việt Nam | `products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md` | 24/10/2026 | Quy mô, người học, giá, kênh, mùa vụ. Mục 0 "Chốt" và mục 2 "Hàm ý hành động" là đề xuất của báo cáo, không phải quyết định đã chốt |
| Báo cáo bản đồ cạnh tranh luyện thi TOEIC Việt Nam | `products/MTC/Reports/Competitors/vn/2026/10/vn_competitors_all_20261024_toeic-competitor-landscape_2026-10.md` | 24/10/2026 | 59 đối thủ, 12 hồ sơ đào sâu: giá, store, review, kênh, quảng cáo |
| Google Trends Việt Nam, 4 từ khoá: toeic, luyện thi toeic, lịch thi toeic, đề thi toeic | `Raw Data/Social Data/google_trends/gt_interest_over_time.csv` (1.044 dòng của MTC, lọc theo cột `keyword`) và `gt_related_queries.csv`. Nằm ở gốc repo vì Trends có phạm vi `global` (`config/data_scopes.json`), dùng chung với sản phẩm khác | Kéo 24/10/2026; theo tuần, từ 24/10/2021 đến 18/10/2026 | Mùa vụ, xu hướng tìm kiếm |
| Review công khai của app đối thủ: 17 file Google Play, 16 file App Store | `Raw Data/Market Metrics/en/2026/Reviews/` (`play_reviews_*`, `ios_reviews_*`, sổ kéo `_pull_coverage.json`). Nằm ở gốc repo vì Market Metrics có phạm vi `vertical`, nhánh ngành `en` | Đưa vào repo 25/10/2026 (commit 7397edd7) | Nỗi đau người học, so sánh app |
| Sổ quảng cáo video đối thủ: 70 từ Meta Ad Library, 8 từ TikTok Creative Center, thị trường VN | `products/MTC/Raw Data/UA/Competitor Ads/toeic-vn_20261024/manifest.csv` (78 dòng: nguồn, từ khoá, nhà quảng cáo, mã quảng cáo, ngày bắt đầu, lời quảng cáo, link, tên file). Video: xem mục "Bẫy đã gặp" | Tải 24/10/2026 | Thông điệp và hình thức quảng cáo của đối thủ |

## Bẫy đã gặp

**Loại:** Observation | **Độ tin:** Verified

- **Video quảng cáo đối thủ không đi theo git: thấy sổ mà không thấy video không phải là thiếu dữ liệu.** 78 file `.mp4` (379,7 MB, đo 29/10/2026) trong `products/MTC/Raw Data/UA/Competitor Ads/toeic-vn_20261024/` (thư mục con `meta/` và `tiktok/`) bị `.gitignore` của chính thư mục đó chặn bằng `*.mp4`; trong git chỉ có `manifest.csv` và `.gitignore`. Sổ kho dữ liệu ngoài git (`manifests/data-lake.jsonl`) chưa có dòng nào của thư mục này (0 dòng khớp `toeic` hoặc `MTC`, đo 29/10/2026). Link tải trong sổ hết hạn sau vài giờ nên tải lại không chắc còn (theo chú thích trong `.gitignore` của thư mục). Bản đủ 78 file đo được trên máy đã tải; qua git, máy khác chỉ nhận sổ.
- **Không mượn số Migii JLPT cho MTC.** MTC chưa khai `asc_app_id`, `play_package`, `ga4_dataset` và tài khoản quảng cáo trong `config/projects.json`, nên chưa có nguồn số nội bộ để kéo. Số của bản app cũ 2021–2023 (lượt tải, người trả, lý do gỡ) và CPI, tỷ lệ trả phí của Migii JLPT/HSK/TOPIK phải xin qua đội data/UA (báo cáo nghiên cứu, mục 2, hạng mục (b)); không đọc `products/MJ/` hay thư mục sản phẩm khác để thay số (luật KHÔNG MƯỢN, `CLAUDE.md`, mục Phạm vi sản phẩm).
