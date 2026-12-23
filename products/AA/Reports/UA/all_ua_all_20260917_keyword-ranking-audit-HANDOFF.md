# HANDOFF — Đánh giá thứ hạng từ khoá Artasy (AA) và đề xuất cải thiện

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-17
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-aso-specialist + visualizer (phiên dừng giữa chừng)
**Period so sánh:** ảnh chụp thứ hạng 14/09/2026 · deck AppTweak 16/08–13/09/2026 · lưu lượng Play 08/2025–09/2026
**Nguồn dữ liệu:** xem §5
**Scope:** thứ hạng từ khoá tìm kiếm trong cửa hàng (iOS + Google Play), KHÔNG bao gồm creative/paid ads

---

## 0. Chốt

- **Tình hình:** công việc dừng ở bước phản biện theo yêu cầu. 59 phát hiện đã sinh ra; 12 giữ được, 17 bị bác, 30 chưa soi đủ.
- **Đã có sẵn để dùng lại:** 12 bộ dữ liệu đã xử lý trong `products/AA/Audited/aso/`, deck AppTweak đã lưu vào kho thô, toàn bộ phát hiện + lời phản biện đã đóng gói thành một file JSON.
- **Cần quyết:** phiên sau chạy tiếp từ bước phản biện (còn 3 chiều) hay bỏ qua, đi thẳng vào tổng hợp trên 12 phát hiện đã giữ được cộng deck AppTweak.
- **Rủi ro lớn nhất:** 17 phát hiện bị bác phần lớn KHÔNG sai số — sai ở cách quy nhân quả và ở phạm vi mẫu. Lấy lại nguyên văn mà không đọc lời bác là lặp lại đúng lỗi đó.

---

## 1. Đã làm xong

| Việc | Trạng thái | Nơi lưu |
|---|---|---|
| Khảo sát toàn bộ dữ liệu ASO của AA | Xong | — |
| Chốt trùng report với bản kiểm toán ASO 14/09/2026 | Xong — Leader MKT chọn làm bản mới chuyên sâu từ khoá | — |
| Kéo deck AppTweak từ Google Slides | Xong (txt + pdf) | `products/AA/Raw Data/UA/ASO/AppTweak/` |
| Dựng bộ dữ liệu đã xử lý cho chart | Xong, 12 file | `products/AA/Audited/aso/` |
| Vòng phân tích 6 chiều | Xong cả 6, 59 phát hiện | file JSON dưới |
| Vòng phản biện 3 lăng kính mỗi phát hiện | Dừng ở 29/59 phát hiện | file JSON dưới |
| Tổng hợp + đề xuất | **Chưa chạy** | — |
| Báo cáo `.md` + artifact | **Chưa dựng** | — |

---

## 2. Mười hai phát hiện đã qua phản biện

Mỗi phát hiện dưới đây đã qua đủ 3 lăng kính đối kháng (số liệu · nhân quả · giá trị hành động) và không bị bác quá một phiếu. Số liệu gốc và lời phản biện đầy đủ nằm trong file JSON ở §4.

| Mã | Nội dung | Mức |
|---|---|---|
| D1-2 | Thứ hạng đảo ngược giữa hai cách viết: `coloring book` có mặt 6/49 cửa hàng, `colouring book` 46/49 — mà `colouring` là biến thể AppTweak không ghi nhận lượt tìm tại US | chặn đường |
| D1-4 | Giả thuyết "chỉ index đúng chữ trong metadata" **bị bác**; điều dữ liệu đỡ được là chữ trong title/subtitle quyết định **độ sâu** thứ hạng (trung vị 18–20 thay vì 100+), không quyết định có xếp hạng hay không | lớn |
| D1-7 | Trên các ô cả hai cùng có hạng: Artasy sau Pigment 54 bậc (thắng 0/259 ô), sau Lake 50 bậc (6/269). Với ColorPop đã thắng 66/194 ô (34%), với Infinity 68% | lớn |
| D4-2 | Hai trường lượt tìm của AppTweak (`volume` và `apptweak_volume`) nằm trên hai thang khác nhau, không chồng lấn — không được gộp hoặc so chéo | lớn |
| D4-3 | Cột `n_results` bão hoà ở trần API (87,6% nằm trong dải 170–199) nên **không** dùng làm thước đo độ khó | lớn |
| D4-4 | Danh sách ứng viên từ khoá tại US rút từ dữ liệu repo chỉ còn 30, trong đó mới 5 được kiểm chứng là Artasy không xếp hạng | lớn |
| D2-3 | Đúng 10 cửa hàng iOS không có bản dịch — App Store trả về tên danh mục ở ô subtitle, mất 207/300 ký tự index. Mười cửa hàng này không nằm trong top 9 doanh thu | vừa |
| D5-2 | Từ khoá chung trên Google Play đóng góp 3,0% Store listing visitors và 1,3% Store listing acquisitions | lớn |
| D5-4 | Từ khoá thương hiệu `artasy` tạo 50,8% acquisitions từ 25,1% visitors — nhu cầu được tạo ngoài store, store chỉ thu hoạch | lớn |
| D5-6 | Cơ cấu installs Android lệch khỏi cơ cấu doanh thu: US 9,8% installs / 65,2% doanh thu; Philippines 9,5% installs / 1,7% doanh thu | vừa |
| D5-8 | Google Play chỉ có 7 locale (en-US, en-AU, en-GB, en-CA, fr-CA, fr-FR, de-DE); 83,3% installs xem listing tiếng Anh không bản địa hoá | vừa |
| D5-9 | Artasy không có video quảng bá ở bất kỳ locale Android nào (cả 2 đối thủ đều có); mô tả dài chỉ bằng 57–62% đối thủ mạnh nhất | lớn |

---

## 3. Mười bảy phát hiện bị bác — đừng dùng lại nguyên văn

Lỗi lặp lại nhiều nhất: **số đúng nhưng cơ chế nhân quả không đỡ nổi câu kết luận**, hoặc phép tính bỏ sót một phần mẫu.

| Mã | Câu đã bị bác | Lý do bác (rút gọn) |
|---|---|---|
| D1-1 | "0 ô Top 10 trên 451 ô là trần thứ hạng tuyệt đối" | Một file cùng thư mục sản phẩm phủ định mệnh đề trung tâm |
| D1-3 | "Artasy gần như không xếp hạng ở 5 từ khoá có lượt tìm tại US" | 3 lỗi số/phạm vi, 1 chỗ bị bằng chứng khác phủ định |
| D1-5 | "Mạnh nhất ở đúng thị trường ít doanh thu nhất" | Số khớp nhưng suy luận vượt quá mức dữ liệu đỡ được |
| D1-6 | "Có ranh giới ngành cứng ở `color by number` / `paint by number`" | Phần đếm ô đúng, phần quy ranh giới ngành không đứng được |
| D1-8 | "Metadata iOS chạy hai định vị và bản dùng ở thị trường 65,2% doanh thu là bản yếu" | Phép tính lại trên 49 dòng không đỡ được câu kết |
| D2-1, D2-2, D2-4 | Các phiên bản mạnh của câu chuyện chính tả Anh–Mỹ | D2-2 bỏ sót 12/18 dòng keyword của US; D2-1 và D2-4 quy nhân quả vượt bằng chứng |
| D4-1 | "Dữ liệu lượt tìm không đủ phân giải để xếp ưu tiên" | Số tái lập đúng nhưng kết luận quá rộng — nay đã có deck AppTweak thay thế nguồn này |
| D4-5, D4-8 | "Thất bại đúng ở đầu ngành, thành công đều ở đuôi dài" → kết luận đặt cược | Cơ chế nhân quả không đỡ được bước nhảy từ "có mặt ở đuôi dài" sang "năng lực đã chứng minh" |
| D4-6 | "Cơ chế chặn đầu ngành là uy tín app, không phải keyword coverage" | Phép tính "262 năm" sai cả phương pháp lẫn số chia |
| D4-7 | "Câu tìm kiếm chung không phải nguồn sống" | Trùng nội dung D5-2/D5-4 nhưng phát biểu mạnh hơn mức dữ liệu |
| D5-1 | "Toàn bộ lưu lượng Google Play search đến từ duy nhất `artasy`" | Số học khớp nhưng Google Play che giấu phần lớn search term, nên "duy nhất" không kết luận được |
| D5-3 | "Người đến từ từ khoá chung convert thấp hơn cả người lướt" | So sánh không cùng cách đo |
| D5-5 | "69% mức rơi conversion rate là do đổi cơ cấu lưu lượng" | Phần phân rã không đứng được |
| D5-7 | "UK, Canada, Úc có listing riêng nhưng không có bộ ảnh riêng" | Dữ kiện thô đúng, mắt xích suy luận đứt |

---

## 4. Ba mươi phát hiện chưa soi đủ

| Chiều | Số phát hiện chờ phản biện |
|---|---|
| Sức mạnh cạnh tranh (rating, mô tả, tần suất cập nhật vs thứ hạng) | 15 |
| Ưu tiên thị trường (nơi xếp hạng tốt vs nơi ra tiền) | 10 |
| Chính tả & bản địa hoá | 5 |

Toàn bộ nội dung — phát hiện, bằng chứng, lời phản biện từng lăng kính, bảng số cho chart — nằm ở:

`products/AA/Audited/aso/aso_kw_audit_findings_2026-09-17.json`

---

## 5. Dữ liệu đã dựng sẵn

**Kho thô mới thêm** — `products/AA/Raw Data/UA/ASO/AppTweak/`
- `AppTweakDeck_iOS_KeywordPerformance_us_2026-08-16_2026-09-13.txt` và `.pdf` — deck "Artasy: Keyword Performance & Opportunity", AppTweak, 150 từ khoá theo dõi, US App Store

**Đã xử lý** — `products/AA/Audited/aso/`

| File | Nội dung |
|---|---|
| `aso_kw_phanbo_thuhang_AA_ios_2026-09-14.csv` | Phân bố thứ hạng 5 app trên 217 ô |
| `aso_kw_theo_tukhoa_AA_ios_2026-09-14.csv` | 34 từ khoá: độ phủ, hạng tốt nhất, hạng giữa, so với 4 đối thủ |
| `aso_kw_theo_thitruong_AA_ios_2026-09-14.csv` | 19 cửa hàng: độ phủ, hạng giữa, số ô Top 10 của đối thủ, tỉ trọng doanh thu |
| `aso_kw_chinhta_49cuahang_AA_ios_2026-09-14.csv` | 6 từ khoá × 49 cửa hàng — phép thử chính tả |
| `aso_kw_luottim_us_AA_ios_2026-09-14.csv` | 18 từ khoá US kèm lượt tìm và thứ hạng 5 app |
| `aso_play_nguon_truycap_AA_adr_2025-08_2026-09.csv` | Google Play theo tháng × nguồn × search term |
| `aso_apptweak_17tukhoa_coluuluong_us_2026-09-13.csv` | 17 từ khoá có lượt tìm thật mà Artasy đang xếp hạng |
| `aso_apptweak_39cohoi_us_2026-09-13.csv` | 30 cơ hội chia 3 nhóm độ khó |
| `aso_apptweak_tran_caidat_us_2026-09-13.csv` | Mô hình trần cài đặt 30 ngày ở hạng 1/2/3 |
| `aso_apptweak_top10_theonhom_us_2026-09-13.csv` | 49 vị trí Top 10 ở lượt tìm 5, chia theo nghĩa |
| `aso_apptweak_vaora_bang_us_2026-09-13.csv` | Từ khoá mới vào và rơi khỏi bảng giữa hai kỳ |
| `aso_kw_audit_findings_2026-09-17.json` | Toàn bộ 59 phát hiện + phản biện + lỗ hổng dữ liệu |

**Nguồn gốc đọc lại:** `products/AA/Raw Data/UA/ASO/Keyword Rank/` · `.../Store Listing/` · `.../Play Console/GCS/` · `Raw Data/Market Metrics/art/2026/AppTweak/` · `config/projects.json` khoá AA

---

## 6. Lỗ hổng dữ liệu đã xác minh

| Nhãn | Nội dung |
|---|---|
| **Không có lưu lượng iOS** | App Store Connect chưa nối được cho AA — app 6744361460 thuộc nhà bán ARTASY, ngoài 3 chìa ASC của repo. Không có impressions, product page views, conversion rate phía iOS |
| **Thứ hạng chỉ có một ảnh chụp** | Cả hai file đo ngày 14/09/2026. Không có chuỗi thời gian nên không đo được xu hướng và chưa có đường cơ sở trước khi sửa metadata |
| **"Không xếp hạng" ≠ "không được index"** | Cột `n_results` chặn quanh 200, nên không phân biệt được "ngoài 200 kết quả đầu" với "không được index" |
| **Ô 100 ký tự từ khoá của iOS không quan sát được** | Đây là biến ẩn duy nhất còn lại giải thích vì sao Artasy xếp hạng ở những chữ không có trên trang |
| **Google Play che gần hết search term** | 14 tháng chỉ lộ 3 nhãn: `artasy`, `adult coloring book`, `Other` |
| **Không có chéo nguồn × quốc gia trên Play** | Không biết 21.039 lượt tìm `artasy` đến từ thị trường nào |
| **Đối thủ chỉ đủ 4 app ở 12/49 cửa hàng** | Phép so sức nặng đối thủ chỉ chạy được trên 12 cửa hàng |

---

## 7. Chạy tiếp thế nào

**Cách A — chạy nốt phản biện (giữ nguyên chất lượng cổng lọc)**

```
Workflow({
  scriptPath: "C:/Users/Admin/.claude/projects/D--eUp-Workspace-arch/79223a93-d5d2-48ea-b060-bc03a0470fac/workflows/scripts/aa-keyword-ranking-audit-wf_8d156686-8e0.js",
  resumeFromRunId: "wf_8d156686-8e0"
})
```

Kết quả của các agent đã chạy sẽ trả về từ cache, chỉ 3 chiều còn lại chạy thật.

**Cách B — đi thẳng vào tổng hợp**

Bỏ qua 30 phát hiện chưa soi, tổng hợp trên 12 phát hiện đã giữ được cộng deck AppTweak. Deck đã thay thế phần lớn việc mà chiều "cơ hội theo lượt tìm" đang cố làm: nó có lượt tìm, độ khó và độ liên quan cho chính Artasy, thay vì phải mượn vũ trụ từ khoá của đối thủ.

**Việc còn lại sau tổng hợp, theo đúng thứ tự**

1. Viết báo cáo `.md` vào `products/AA/Reports/UA/` theo khuôn `report-structure-v2.md`
2. Chạy phản biện The Evil trên báo cáo đó
3. Gọi skill `visualizer` dựng artifact, qua đủ 4 lớp nghiệm thu
4. Ghi lại vào `products/AA/knowledge-base/` nếu có quyết định được chốt

**Ba điều phải mang theo khi viết tiếp**

- Bản kiểm toán ASO ngày 14/09/2026 (`products/AA/Reports/Visual/all_visual_aso_202609_metadata-creative-audit_2025-10_2026-09.html`) đã bác cách đọc đơn giản "chữ trong tên quyết định có mặt". Bản mới không được lùi về cách đọc đó.
- Deck AppTweak và phép đo của repo dùng hai bộ từ khoá khác nhau nên không mâu thuẫn: deck đếm 51 vị trí Top 10 trên tập 150 từ khoá gồm đuôi dài; phép đo của repo chỉ đo 34 từ khoá đầu ngành và ra 0 ô Top 10.
- Deck là tài liệu của nhà cung cấp. Mọi con số lấy từ deck phải ghi rõ nguồn là AppTweak, không trộn vào cùng bảng với số đo của repo.

---

## 8. Note

- Phiên làm việc: 17/09/2026, chế độ Claude + Codex. MCP `codex` báo lỗi kết nối suốt phiên nên không có phần nào giao Codex.
- Google Slides API đang tắt trên dự án GCP `759579453833`; deck lấy được qua Drive export (`text/plain` + `application/pdf`), không qua Slides API.
- Vòng phản biện dùng luật: mỗi phát hiện qua 3 lăng kính, từ 2 phiếu bác trở lên thì loại. Phiếu bác không có nghĩa số liệu sai — đọc lời bác trong file JSON trước khi bỏ hẳn một phát hiện.
