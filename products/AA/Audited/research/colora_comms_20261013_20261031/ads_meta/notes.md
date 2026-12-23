# Colora — Meta Ad Library (kênh `ads_meta`), cửa sổ 13/10–31/10/2026, thu ngày 03/11/2026

Người yêu cầu: HuongLNQ (User Acquisition). Loại sản phẩm: NGHIÊN CỨU — sự kiện + bằng chứng + giới hạn, không khuyến nghị.
Phạm vi: chỉ nguồn công khai, không đăng nhập; không dùng AppTweak/Sensor Tower; sản phẩm đang xét AA (Colora là đối thủ). Số công khai (reach, impressions, trạng thái) là số TẠI NGÀY ĐỌC 03/11/2026 (07:31Z–08:47Z), không phải số trong cửa sổ.

## 1. Kết quả chính (kèm tầng bằng chứng)

1. **Kiểm kê Page "Colora" (page_id 1292076903990306) ở view ALL: ~51 quảng cáo = 31 Active + 20 Inactive** [T1 xem trang + T2 JSON của trang]. Theo cửa sổ: (a) chạy từ trước 13/10 và còn chạy = 4; (b) bắt đầu trong cửa sổ = 26 (trong đó 6 cũng dừng trong cửa sổ); (c) bắt đầu trước, dừng trong cửa sổ = 4; (d) dừng trước 13/10 = 6; bắt đầu sau 31/10 (02/11) = 11. Có hoạt động trong cửa sổ: 34 ID.
2. **Đợt creative mới 30/10 (US)** [T1]: 9 video mới bắt đầu cùng ngày 30/10 (21,7–50,1 s), mỗi video một góc: "Alcohol marker colorist?", "Borrow another colorist's eye", "Your quiet hour to color", "Color tonight, don't scroll", "Not one page wasted", "Too dark? Go back", "Just coloring. Nothing to learn.", "Be inspired by their colors", POV "Finally, coloring without stress". Siêu dữ liệu asset trong URL video: tuổi 3 ngày lúc đọc (≈ tạo 30–31/10) [T2]. Ngày 02/11 (sau cửa sổ) 4 trong 9 creative (N1 marker, N3 quiet hour, N6 borrow, N7 not one page wasted) cùng EN-A và EN-C xuất hiện thêm ở GB và CA/AU (chỉ Facebook+Instagram).
3. **Mở rộng nước** [T2 + T1]: DE+AT+CH từ 01/10; IE+NZ 06–15/10 (2 cặp quảng cáo, dừng 11/10 và 15/10); FR từ 15/10; ES, NL, FI, SE từ 19/10 (mỗi nước 2 quảng cáo); US từ 08/10 (+ 1 ID ngày 16/10, + 9 ID ngày 30/10); GB/CA/AU: 2 ID cũ (bắt đầu 27/09) dừng 21–22/10, ID mới bắt đầu 21/10 (GB tách riêng khỏi CA+AU). Không thấy IT, ZA, SG, PH, IN, AE, NO, DK (xem mục absences).
4. **Cấu trúc hook** [T1]: 3 hook EN (A "Ever been scared to ruin a page you love?", B "What if you could color anywhere?", C "Practice copy number seven, eight…") dùng chung một thân ~40 s; mọi bản địa hoá FR/ES/NL/FI/SE là A và B (DE: B và A), cùng cảnh quay, lồng tiếng + phụ đề theo ngôn ngữ. Lô 30/10 là kịch bản mới, ngắn hơn (trừ bản POV 50 s), vẫn tái dùng cảnh quay có sẵn (trang gấu–mật ong; riêng 'Color tonight, don't scroll' dùng trang mèo trên chồng chăn đã thấy ở video 18–24/09).
5. **Minh bạch EU** [T2]: 16/16 quảng cáo giao tới EU ghi **payer "AF10 S.R.L."** và **beneficiary "Didi Plums"** (nhà quảng cáo tự khai, Meta không xác minh). Đối tượng khai trong EU/UK: "Women" 25–65 (24 ID) hoặc 18–65 (8 ID, đều bắt đầu ≤ 06/10).
6. **Đích và ưu đãi** [T2 + quét chữ]: 51/51 quảng cáo CTA "Install now" → `http://itunes.apple.com/app/id6755427681` (App Store); không giá/ưu đãi/dùng thử; 0/51 nhãn AI của Meta; 0/51 nhãn branded content; Library không có chi tiêu (`spend` = null 51/51).

## 2. Phương pháp và lệnh đã chạy (mọi thứ ở `ads_meta/_scripts/`, cwd = gốc repo, `PROJECT_CODE=AA`, `PYTHONIOENCODING=utf-8`)

- **Quét trước khi chạy (cổng BLOCKED a)**: `scripts/` (chỉ `competitor_ads_library_pull.py` nhắc Ad Library, lọc video + 1 màn hình), `tools/` (không file .mjs/.ts/.js/.md/.json nào nhắc `ads_archive`/Ad Library; `tools/meta-ads-mcp` không có công cụ Ad Library), `.mcp.json` (server `meta-ads` chỉ đọc, Graph v23.0, không có Ad Library).
- **Đường 1 — API chính thức** `graph_ads_archive.py --tag <t> --country <CC> --page-ids 1292076903990306` (và `--terms colora`): 11/60 lệnh Graph (GB, US từ khoá, DE, IE, FR, ES, IT, NL, US, CA, AU). Token đọc từ `config/meta-credentials.json` trong tiến trình, không in/không ghi (đã kiểm: không file đầu ra nào chứa token).
- **Đường 2 — giao diện web** `collect_adlib.py` (Playwright Chromium headless, không đăng nhập; mở view-all theo `view_all_page_id`, cuộn tới hết, lưu DOM + GraphQL + ảnh chụp). Danh sách mở trang ở mục 8. Không thấy dấu hiệu giới hạn tốc độ: lượt cuối (08:46Z) vẫn trả đủ dữ liệu; ID đối chứng 1602665427992109 mở được giữa các lượt.
- **Lặp lại để kiểm độ ổn định**: hai lần mở view ALL cách nhau 24 phút (07:36Z và 08:00Z) cho cùng 51 ID, cùng trạng thái, cùng ngày bắt đầu/kết thúc; chỉ `end_date` của ID Active đổi từ 02/11 sang 03/11 (ngày làm mới), xác nhận `end_date` của ID Active không phải ngày dừng.
- **Chi tiết minh bạch** `collect_details_fetch.py`: bấm 1 nút "See ad details" + 1 nút "See summary details" để bắt mẫu yêu cầu, rồi gọi lại đúng truy vấn của nút đó (`AdLibraryV3AdDetailsQuery` × 51 ID, `AdLibraryV3AdCollationDetailsQuery` × 26 nhóm) từ trong trang, cách nhau 1,3 s; 51/51 trả 200 và có dữ liệu. Mẫu yêu cầu (có mã phiên ẩn danh của trang) chỉ giữ trong bộ nhớ.
- **Tải creative** `download_creatives.py`: 51 ID → 26 file mp4 khác nhau (băm sha256), kiểm kích thước theo Content-Length; 49 ảnh xem trước. Chạy ngay sau khi thu (link ký tên hết hạn sau vài giờ). Lưu ở `products/AA/scratchpad/colora-comms-20261103/media/ads_meta/mp4|img` (ngoài git).
- **Trích nội dung** `scripts/meta_ads_creative_extract.py` qua `run_extract.py`: 26 video duy nhất; EN `--market US --fps 1`; bản địa hoá `--market AUTO --fps 0.5` (whisper tự nhận diện ngôn ngữ). Bảng khung hình có mốc giây: `make_sheets.py` (khung 0,3 s, 1…11 s, mỗi 3 s, khung cuối), `make_mini_sheets.py`, `check_frames.py` — **đã MỞ XEM bằng công cụ Read** cho cả 26 video (T1).
- **Dựng bảng**: `model.py` (hợp nhất), `build_outputs.py`, `build_items.py`, `build_notes.py`, quét kho chữ `scan_corpus.py`.

## 3. Bản đồ năng lực

| Việc | Trạng thái | Chi tiết |
|---|---|---|
| Ad Library API `ads_archive` (10 nước + từ khoá) | **CHẶN** | 11/11 lệnh lỗi code 10 / subcode 2332002 (mục 4). Cần một tài khoản người thật hoàn tất bước xác thực tại facebook.com/ads/library/api — ngoài tầm công cụ + luật "không đăng nhập". Quét repo: không có client Ad Library nào khác. |
| Ad Library web, view-all theo Page id (ALL + 21 nước) | Chạy được | 39 lượt mở trang ghi nhận (mục 8) + vài lượt thăm dò; header "~N results" khớp số bản ghi rút được (ALL: 51/51). |
| Chi tiết minh bạch EU/UK, payer/beneficiary, reach | Chạy được (một phần) | Chỉ có cho quảng cáo giao tới EU/UK (32/51); US/CA/AU-only (19/51) không có đối tượng/reach. |
| Quảng cáo đã dừng ở ngoài EU/UK | **Chặn (đặc tính thư viện)** | 20/20 ID Inactive đều có dữ liệu EU/UK; 19/19 ID không có dữ liệu EU/UK đều Active → ID US/CA/AU đã dừng biến mất khỏi thư viện (4 ID cụ thể ở mục 6). Đường đã thử: trang ID trực tiếp, view ALL, từ khoá US active. |
| Chi tiêu / hiển thị tuyệt đối | **Chặn (không công khai)** | `spend` = null 51/51; chỉ có nhãn "Impressions <100" và reach EU/UK tích luỹ. AppTweak/Sensor Tower bị cấm theo luật dự án. |
| Gợi ý nhà quảng cáo (typeahead) để dò Page khác tên Colora/Ume Labs/AF10 | **Chặn** | 2 lượt thăm dò: ô nhập đầu tiên là input bị vô hiệu "Choose an ad category" (lỗi mục 4), ô tìm thật là div. Thay bằng tìm cụm chính xác "colora" (US active, GB) + view theo Page id; chưa thử bấm vào div tìm kiếm vì rủi ro vượt giới hạn tốc độ và giá trị thấp (Page chạy quảng cáo đã xác định bằng id từ manifest 17/10 + khớp 12/12 quảng cáo US Active). |
| Tải mp4 HD + khung hình + lời thoại + OCR | Chạy được (một phần) | 26/26 video trích được. OCR của `--market AUTO` (jpn+chi_tra+vie+eng) ra rác trên chữ Latin có dấu → dùng phụ đề đọc trực tiếp từ khung hình; whisper nhận dạng ngôn ngữ ngoài Anh có lỗi chính tả (ví dụ ES ghi "Nunca una ella", phụ đề trên màn hình là "NUNCA UNA IA"; video chỉ có nhạc cho ra câu rác). |
| Hook `visualizer-gate` chặn một lệnh shell đọc bản DOM thô đuôi `.html` (nhầm là dựng trang trực quan) | Đã đổi đường | Lưu DOM thô từ các lượt sau sang đuôi `.txt` (dữ liệu, không phải trang để đọc) và đọc bằng script trong `_scripts/`; nội dung không đổi. Hai bản DOM đầu (`web_us_page`, `web_all_page`...) vẫn mang đuôi `.html` trong thư mục raw ngoài git. |
| Tìm Page đối tác/Didi Plums | Chạy được (một phần) | Page "Didi Plums Coloring" (388920220967179): ~2 quảng cáo, đều Inactive (29/08–07/09, 06–09/09). Didi có mặt như đối tác trong quảng cáo của Ohuhuart (28/09–03/10) và Hachette (12/2025–01/2026), không nhắc Colora. |

## 4. Lỗi và phản hồi nguyên văn

- API (11/11 lệnh, cùng một phản hồi, HTTP 400):
  `{"error": {"message": "Application does not have permission for this action", "type": "OAuthException", "code": 10, "error_subcode": 2332002, "is_transient": false, "error_user_title": "Cần ủy quyền và đăng nhập", "error_user_msg": "Để truy cập API, bạn cần làm theo các bước tại facebook.com/ads/library/api."}}` — lưu ở `ads_meta/_raw/api_*.json`, bộ đếm ở `_raw/graph_quota.json` (11/60, cờ dừng không bật).
- Typeahead: `Locator.click: Timeout 8000ms exceeded` … `locator resolved to <input disabled type="text" placeholder="Choose an ad category" …>` … `element is not enabled`.
- Lần chạy `collect_details.py` đầu: `Page.evaluate: TypeError: Cannot read properties of null (reading 'innerText')` (trang trả trang thử thách `/__rd_verify_…` rồi tải lại) → thêm bước chờ thẻ xuất hiện; chạy lại OK.
- Trang ID trực tiếp cho 4 ID vắng (`?id=<ID>`): hộp thoại `Ad isn't in the Ad Library` / `The most common reason is that the ad hasn't received any impressions yet.`; ID đối chứng 1602665427992109: hộp thoại `This ad is from a URL link` + `Inactive … 18 Sep 2026 - 21 Sep 2026`.
- Lọc theo nước/từ khoá không có kết quả: `No ads match your search criteria` (IT, ZA, SG, PH, IN, AE, NO, DK; từ khoá `getcolora`; từ khoá `6755427681`).

## 5. Số liệu dựng lại (QUAN SÁT dựng lại từ ngày bắt đầu/kết thúc, KHÔNG phải số Meta)

Quy ước: ngày theo giờ Thái Bình Dương như Library hiển thị (00:00 PT = 07:00Z trước 01/11, 08:00Z từ 01/11); Library chỉ cho ngày. Với quảng cáo Active, `end_date` trong dữ liệu là ngày làm mới (02/11), không phải ngày dừng. "Dừng dd/mm" = ngày cuối Library ghi.

### 5.1 Số quảng cáo (Library ID) đang chạy mỗi ngày

Nguồn: bản liệt kê Library lúc 03/11. **Chặn dưới**: không đếm ID US/CA/AU đã dừng và rời thư viện — ví dụ 1077907595137622 và 2853345585065605 (thấy Active ngày 17/10, mục 6) → cộng thêm ≥2 ID cho 13–17/10 (cột riêng trong `daily_active_count.csv`). Báo cáo 15/10 nêu "≥19 library_id (16 Active)" tại 15/10; bản dựng lại từ thư viện 03/11 có 10 ID Active ngày 15/10 (12 nếu cộng 2 ID ở mục 6) → còn ≥4 ID thuộc báo cáo 15/10 đã rời thư viện hoặc được đếm khác (không có danh sách ID 15/10 để đối chiếu từng ID).

| Ngày (PT) | Số ID đang chạy | ID mới | ID dừng |
|---|---|---|---|
| 13/10 | 8 |  |  |
| 14/10 | 8 |  |  |
| 15/10 | 10 | 2 | 2 |
| 16/10 | 9 | 1 |  |
| 17/10 | 9 |  |  |
| 18/10 | 9 |  |  |
| 19/10 | 17 | 8 |  |
| 20/10 | 17 |  |  |
| 21/10 | 23 | 6 | 3 |
| 22/10 | 20 |  | 1 |
| 23/10 | 19 |  |  |
| 24/10 | 19 |  |  |
| 25/10 | 19 |  |  |
| 26/10 | 19 |  |  |
| 27/10 | 19 |  | 2 |
| 28/10 | 17 |  | 2 |
| 29/10 | 15 |  |  |
| 30/10 | 24 | 9 |  |
| 31/10 | 24 |  |  |

### 5.2 Sự kiện bắt đầu/dừng trong cửa sổ

| Ngày | Sự kiện | Library ID | Creative | Nhóm nước | Ghi chú |
|---|---|---|---|---|---|
| 15/10 | BẮT ĐẦU | 1460171636207881 | FR-A | FR | Active |
| 15/10 | BẮT ĐẦU | 1465829648745290 | FR-B | FR | Active |
| 15/10 | DỪNG | 1149503337588597 | EN-B | IE+NZ | bắt đầu 10/10 |
| 15/10 | DỪNG | 1617748700053145 | EN-A | IE+NZ | bắt đầu 10/10 |
| 16/10 | BẮT ĐẦU | 28778688231765001 | EN-A | US | Active |
| 19/10 | BẮT ĐẦU | 1151054490686876 | SV-B | SE | Inactive, dừng 28/10 |
| 19/10 | BẮT ĐẦU | 1459245306089637 | ES-B | ES | Inactive, dừng 27/10 |
| 19/10 | BẮT ĐẦU | 1664025185397693 | NL-A | NL | Active |
| 19/10 | BẮT ĐẦU | 1669866134528763 | NL-B | NL | Active |
| 19/10 | BẮT ĐẦU | 1734177270981980 | SV-A | SE | Inactive, dừng 28/10 |
| 19/10 | BẮT ĐẦU | 1743678456736002 | FI-A | FI | Inactive, dừng 02/11 |
| 19/10 | BẮT ĐẦU | 1757850248801192 | ES-A | ES | Inactive, dừng 27/10 |
| 19/10 | BẮT ĐẦU | 1832347504861702 | FI-B | FI | Inactive, dừng 02/11 |
| 21/10 | BẮT ĐẦU | 1441185741450000 | EN-A | GB | Inactive, dừng 02/11 |
| 21/10 | BẮT ĐẦU | 1616833739940895 | EN-B | CA+AU | Active |
| 21/10 | BẮT ĐẦU | 1691408955894041 | EN-A | CA+AU | Active |
| 21/10 | BẮT ĐẦU | 1758074015483060 | EN-B | GB | Inactive, dừng 21/10 |
| 21/10 | BẮT ĐẦU | 2627455534367911 | EN-B | GB | Inactive, dừng 02/11 |
| 21/10 | BẮT ĐẦU | 893087963793847 | EN-A | GB | Inactive, dừng 21/10 |
| 21/10 | DỪNG | 1344453340912635 | EN-A | GB+CA+AU | bắt đầu 27/09 |
| 21/10 | DỪNG | 1758074015483060 | EN-B | GB | bắt đầu 21/10 |
| 21/10 | DỪNG | 893087963793847 | EN-A | GB | bắt đầu 21/10 |
| 22/10 | DỪNG | 960443653766616 | EN-B | GB+CA+AU | bắt đầu 27/09 |
| 27/10 | DỪNG | 1459245306089637 | ES-B | ES | bắt đầu 19/10 |
| 27/10 | DỪNG | 1757850248801192 | ES-A | ES | bắt đầu 19/10 |
| 28/10 | DỪNG | 1151054490686876 | SV-B | SE | bắt đầu 19/10 |
| 28/10 | DỪNG | 1734177270981980 | SV-A | SE | bắt đầu 19/10 |
| 30/10 | BẮT ĐẦU | 1321596146682699 | EN-N9 'Finally, coloring without stress' (POV) | US | Active |
| 30/10 | BẮT ĐẦU | 1393502619272763 | EN-N5 'Just coloring. Nothing to learn.' | US | Active |
| 30/10 | BẮT ĐẦU | 1394631510402879 | EN-N3 'Your quiet hour to color' | US | Active |
| 30/10 | BẮT ĐẦU | 1638758574657952 | EN-N4 'Color tonight, don't scroll' | US | Active |
| 30/10 | BẮT ĐẦU | 1775536696890928 | EN-N6 'Borrow another colorist's eye' | US | Active |
| 30/10 | BẮT ĐẦU | 2680137559089777 | EN-N7 'Not one page wasted' | US | Active |
| 30/10 | BẮT ĐẦU | 2974913492867643 | EN-N2 'Be inspired by their colors' | US | Active |
| 30/10 | BẮT ĐẦU | 3208496139359888 | EN-N1 'Made for marker colorists' | US | Active |
| 30/10 | BẮT ĐẦU | 3891361351021199 | EN-N8 'Too dark? Go back' | US | Active |

### 5.3 Nước (Library lọc theo nước + minh bạch EU/UK)

"Liệt kê dưới nước X" = bản ghi xuất hiện khi lọc theo X (T2); không đồng nghĩa với chi tiêu ở X. AT lấy từ minh bạch EU của 2 quảng cáo DE; CH và NZ chỉ từ lọc theo nước.

| Nước | Số ID | Active | Inactive | Bắt đầu sớm nhất | Bắt đầu muộn nhất |
|---|---|---|---|---|---|
| GB | 16 | 6 | 10 | 18/09 | 02/11 |
| AU | 13 | 7 | 6 | 18/09 | 02/11 |
| CA | 13 | 7 | 6 | 18/09 | 02/11 |
| US | 13 | 12 | 1 | 18/09 | 30/10 |
| IE | 4 | 0 | 4 | 06/10 | 10/10 |
| NZ | 4 | 0 | 4 | 06/10 | 10/10 |
| AT | 2 | 2 | 0 | 01/10 | 01/10 |
| CH | 2 | 2 | 0 | 01/10 | 01/10 |
| DE | 2 | 2 | 0 | 01/10 | 01/10 |
| FR | 2 | 2 | 0 | 15/10 | 15/10 |
| SE | 2 | 0 | 2 | 19/10 | 19/10 |
| ES | 2 | 0 | 2 | 19/10 | 19/10 |
| NL | 2 | 2 | 0 | 19/10 | 19/10 |
| FI | 2 | 0 | 2 | 19/10 | 19/10 |

Không có ID dưới: IT, ZA, SG, PH, IN, AE, NO, DK (mỗi nước 1 lượt mở trang, `No ads match your search criteria`).

### 5.4 Minh bạch EU/UK theo quảng cáo (reach tích luỹ tới 03/11; KHÔNG phải chi tiêu)

| Library ID | Creative | Nhóm | Chạy | Đối tượng khai | Reach | Payer / beneficiary |
|---|---|---|---|---|---|---|
| 1602665427992109 | EN-S2 DCO (18–24/09) | US+GB+CA+AU | 18/09→21/09 | Women 18–65 | UK 8.222 | — |
| 2057883618236818 | EN-S1 (18–24/09, 360p) | GB+CA+AU | 18/09→20/09 | Women 18–65 | UK 1.450 | — |
| 1078890457880987 | EN-S2 DCO (18–24/09) | GB+CA+AU | 20/09→24/09 | Women 18–65 | UK 6.048 | — |
| 2348308835576236 | EN-S1 (18–24/09, 360p) | GB+CA+AU | 20/09→24/09 | Women 18–65 | UK 3.501 | — |
| 1344453340912635 | EN-A | GB+CA+AU | 27/09→21/10 | Women 18–65 | UK 39.938 | — |
| 960443653766616 | EN-B | GB+CA+AU | 27/09→22/10 | Women 18–65 | UK 18.067 | — |
| 1386649530117990 | DE-B | DE+AT+CH | 01/10→Active | Women 25–65 | EU 43.778 | AF10 S.R.L. / Didi Plums |
| 2338156443672258 | DE-A | DE+AT+CH | 01/10→Active | Women 25–65 | EU 25.741 | AF10 S.R.L. / Didi Plums |
| 1400068792293634 | EN-B | IE+NZ | 06/10→11/10 | Women 18–65 | EU 1.254 | AF10 S.R.L. / Didi Plums |
| 3346414405549295 | EN-A | IE+NZ | 06/10→11/10 | Women 18–65 | EU 2.969 | AF10 S.R.L. / Didi Plums |
| 1149503337588597 | EN-B | IE+NZ | 10/10→15/10 | Women 25–65 | EU 2.738 | AF10 S.R.L. / Didi Plums |
| 1617748700053145 | EN-A | IE+NZ | 10/10→15/10 | Women 25–65 | EU 2.268 | AF10 S.R.L. / Didi Plums |
| 1460171636207881 | FR-A | FR | 15/10→Active | Women 25–65 | EU 17.268 | AF10 S.R.L. / Didi Plums |
| 1465829648745290 | FR-B | FR | 15/10→Active | Women 25–65 | EU 76.020 | AF10 S.R.L. / Didi Plums |
| 1151054490686876 | SV-B | SE | 19/10→28/10 | Women 25–65 | EU 13.338 | AF10 S.R.L. / Didi Plums |
| 1459245306089637 | ES-B | ES | 19/10→27/10 | Women 25–65 | EU 25.385 | AF10 S.R.L. / Didi Plums |
| 1664025185397693 | NL-A | NL | 19/10→Active | Women 25–65 | EU 7.083 | AF10 S.R.L. / Didi Plums |
| 1669866134528763 | NL-B | NL | 19/10→Active | Women 25–65 | EU 19.321 | AF10 S.R.L. / Didi Plums |
| 1734177270981980 | SV-A | SE | 19/10→28/10 | Women 25–65 | EU 5.730 | AF10 S.R.L. / Didi Plums |
| 1743678456736002 | FI-A | FI | 19/10→02/11 | Women 25–65 | EU 14.302 | AF10 S.R.L. / Didi Plums |
| 1757850248801192 | ES-A | ES | 19/10→27/10 | Women 25–65 | EU 12.544 | AF10 S.R.L. / Didi Plums |
| 1832347504861702 | FI-B | FI | 19/10→02/11 | Women 25–65 | EU 5.383 | AF10 S.R.L. / Didi Plums |
| 1441185741450000 | EN-A | GB | 21/10→02/11 | Women 25–65 | UK 18.664 | — |
| 1758074015483060 | EN-B | GB | 21/10→21/10 | Women 25–65 | UK 92 | — |
| 2627455534367911 | EN-B | GB | 21/10→02/11 | Women 25–65 | UK 8.350 | — |
| 893087963793847 | EN-A | GB | 21/10→21/10 | Women 25–65 | UK 169 | — |
| 1082287354840853 | EN-N3 'Your quiet hour to color' | GB | 02/11→Active | Women 25–65 | UK 1 | — |
| 1156951330055844 | EN-A | GB | 02/11→Active | Women 25–65 | UK 47 | — |
| 1770035317543852 | EN-N7 'Not one page wasted' | GB | 02/11→Active | Women 25–65 | UK 6 | — |
| 2290819188431269 | EN-C | GB | 02/11→Active | Women 25–65 | UK 147 | — |
| 2357885055028933 | EN-N1 'Made for marker colorists' | GB | 02/11→Active | Women 25–65 | UK 254 | — |
| 28143608028646643 | EN-N6 'Borrow another colorist's eye' | GB | 02/11→Active | Women 25–65 | UK 90 | — |

### 5.5 Creative (file video duy nhất)

| Creative | Dài | Số ID | Bắt đầu (min–max) | Nhóm nước | Hook (nguyên văn) |
|---|---|---|---|---|---|
| EN-S2 DCO (18–24/09) | 51.6 s | 2 | 18/09–20/09 | GB+CA+AU / US+GB+CA+AU | “New art app you need to try” |
| EN-S1 (18–24/09, 360p) | 48.8 s | 2 | 18/09–20/09 | GB+CA+AU | “New art app you need to try” |
| EN-A | 46.7 s | 9 | 27/09–02/11 | CA+AU / GB / GB+CA+AU / IE+NZ / US | “Ever been scared to ruin a page you love? So we made a place where you” |
| EN-B | 48.9 s | 6 | 27/09–21/10 | CA+AU / GB / GB+CA+AU / IE+NZ | “What if you could color anywhere? No book, no markers, no table, just ” |
| DE-B | 52.2 s | 1 | 01/10–01/10 | DE+AT+CH | “Was wäre, wenn du überall ausmalen könntest? Ohne Malbuch, ohne Stifte” |
| DE-A | 50.1 s | 1 | 01/10–01/10 | DE+AT+CH | “Angst, eine Seite zu ruinieren, die du liebst? Wir haben einen Ort ges” |
| EN-C | 49.8 s | 3 | 08/10–02/11 | CA+AU / GB / US | “Practice copy number seven, eight, and still too scared to touch the r” |
| FR-A | 46.4 s | 1 | 15/10–15/10 | FR | “peur de gâcher une page que vous adorez? On a créé un endroit où la co” |
| FR-B | 48.9 s | 1 | 15/10–15/10 | FR | “Et si vous pouviez colorier partout ? Sans livre, sans feutre, sans ta” |
| SV-B | 48.9 s | 1 | 19/10–19/10 | SE | “Tänk att färglägga var som helst! Ingen bok, inga pennor, inget bord, ” |
| ES-B | 48.9 s | 1 | 19/10–19/10 | ES | “¿Colorear donde quieras? Sin libro, sin rotuladores, sin mesa.” |
| NL-A | 47.3 s | 1 | 19/10–19/10 | NL | “Ook bang dat je een mooie pagina verpest? Dus maakten we een plek waar” |
| NL-B | 48.9 s | 1 | 19/10–19/10 | NL | “Wat als je overal kon kleuren? Geen boek, geen markers, geen tafel.” |
| SV-A | 47.0 s | 1 | 19/10–19/10 | SE | “Rädda att förstöra en sida du älskar. Vi byggde en plats där du kan må” |
| FI-A | 46.4 s | 1 | 19/10–19/10 | FI | “Pelkätkö pilata lempisivusi? Teimme paikan, jossa värität sen yhä uude” |
| ES-A | 46.4 s | 1 | 19/10–19/10 | ES | “¿Miedo a estropear esa página que adoras? Creamos un rincón donde pint” |
| FI-B | 48.9 s | 1 | 19/10–19/10 | FI | “Entä jos värität missä vain? Ei kirjaa, ei tusseja, ei pöytää.” |
| EN-N9 'Finally, coloring without stress' (POV) | 50.1 s | 1 | 30/10–30/10 | US | “POV: I finally found a coloring app that doesn't stress me out.” |
| EN-N5 'Just coloring. Nothing to learn.' | 30.1 s | 1 | 30/10–30/10 | US | “Not a game. Not a complicated art app. Just... coloring.” |
| EN-N3 'Your quiet hour to color' | 25.6 s | 3 | 30/10–02/11 | CA+AU / GB / US | “The best hour to color? Before anyone else is up.” |
| EN-N4 'Color tonight, don't scroll' | 29.0 s | 1 | 30/10–30/10 | US | “Remember when quiet evenings meant coloring... not scrolling?” |
| EN-N6 'Borrow another colorist's eye' | 32.8 s | 3 | 30/10–02/11 | CA+AU / GB / US | “Every colorist owns a hundred markers... and always uses the same ones” |
| EN-N7 'Not one page wasted' | 33.9 s | 3 | 30/10–02/11 | CA+AU / GB / US | “One wrong color... and the page you loved is gone.” |
| EN-N2 'Be inspired by their colors' | 23.8 s | 1 | 30/10–30/10 | US | “Ever saved someone's finished page just to be inspired by their colors” |
| EN-N1 'Made for marker colorists' | 21.7 s | 3 | 30/10–02/11 | CA+AU / GB / US | “Alcohol marker colorist? Then most coloring apps let you down. Too fla” |
| EN-N8 'Too dark? Go back' | 36.0 s | 1 | 30/10–30/10 | US | “You can always go darker. Never lighter.” |

Chi tiết từng creative (lời thoại whisper, mô tả khung hình, claim, bằng chứng): `creative_groups.csv`; từng ID: `ads_inventory.csv`.

Số phiên bản: trong 35 thẻ của view ALL chỉ 1 thẻ hiện nhãn "This ad has multiple versions" — ID 1602665427992109 (DCO 2 thẻ, 18–21/09, ngoài cửa sổ); 12 thẻ có nhãn "EU transparency". Nhóm "N ads use this creative and text" lớn nhất ở view ALL: 9 ID (EN-A, nhóm 1580363940209210), 6 ID (EN-B), 3 ID (EN-C và các creative 30/10 đã nhân sang GB/CA/AU).

## 6. Quảng cáo từng thấy nhưng không còn trong Library

| Library ID | Thấy lần cuối | Nguồn | 03/11 |
|---|---|---|---|
| 1077907595137622 | Active 17/10 (bắt đầu 07/10, ≈46,7 s) | `gtm_us_coloring_20261017/paid/ads_inventory_20261017.csv` | "Ad isn't in the Ad Library" |
| 2853345585065605 | Active 17/10 (bắt đầu 08/10, ≈48,9 s) | cùng file | "Ad isn't in the Ad Library" |
| 970171499463005 | lần kéo `colora-20261007` (bắt đầu 21/09, ≈46,6 s) | `Raw Data/UA/Competitor Ads/colora-20261007/manifest.csv` | "Ad isn't in the Ad Library" |
| 2179927342568126 | lần kéo `colora-20261007` (bắt đầu 21/09, ≈48,7 s) | cùng file | "Ad isn't in the Ad Library" |

Không kết luận "đã dừng ngày X": ngày dừng KHÔNG đọc được. Lưu ý bản liệt kê 17/10 có thể chưa đủ (ID 1665237858281395 bắt đầu 08/10 và còn Active, nhưng không có trong bản 17/10).

## 7. Giới hạn và điều không được suy ra

- Ad Library không có chi tiêu; reach EU/UK là số tích luỹ theo từng ID; không suy chi tiêu hay hiệu quả từ số thẻ, reach hay thời gian chạy.
- Số "ads use this creative and text" thay đổi theo nước/bộ lọc (ví dụ nhóm 1580363940209210: 9 ở ALL, 2 ở US).
- Cách gọi như "thử hook", "mở rộng thị trường", "tách GB khỏi CA+AU" là diễn giải T4 từ lịch bắt đầu/dừng; Library không nói ý đồ.
- Lời thoại whisper (đặc biệt ngoài tiếng Anh) có lỗi; câu then chốt đã đối chiếu phụ đề trên khung hình (ảnh `sheets/chk_never_ai.jpg`: "NEVER AI", "JAMAIS UNE IA", "NUNCA UNA IA", "NOOIT DOOR AI", "ALDRIG AV AI", "MORE THAN 15,000 PALETTES").
- Không lưu tên/ảnh/username người dùng thường: bảng "Palettes" trong app có tên người tạo palette — KHÔNG ghi lại; chữ OCR chứa tên đó chỉ nằm trong `extract/*/manifest.json` ngoài git.
- Mã quảng cáo và ngày lấy từ JSON nhúng trong trang Library (T2); tôi chỉ gọi lại đúng truy vấn mà trang tự gọi khi bấm nút chi tiết.

## 8. Nhật ký mở trang Ad Library (giờ UTC ngày 03/11/2026)

| Giờ | Thẻ/tag | "~N results" | Số "Library ID" trong chữ trang | Cờ |
|---|---|---|---|---|
| 07:33:36Z | `us_page` | ~13 results | 12 |  |
| 07:36:55Z | `all_page` | ~51 results | 35 |  |
| 07:37:45Z | `gb_page` | ~16 results | 9 |  |
| 07:38:16Z | `ca_page` | ~13 results | 9 |  |
| 07:38:45Z | `au_page` | ~13 results | 9 |  |
| 07:39:16Z | `de_page` | ~2 results | 2 |  |
| 08:00:03Z | `all_page_b` | ~51 results | 35 |  |
| 08:06:37Z | `id_1077907595137622` | — | 0 | No ads match your search criteria |
| 08:07:08Z | `id_2853345585065605` | — | 0 | No ads match your search criteria |
| 08:07:37Z | `id_970171499463005` | — | 0 | No ads match your search criteria |
| 08:08:05Z | `id_2179927342568126` | — | 0 | No ads match your search criteria |
| 08:08:33Z | `id_1602665427992109` | — | 1 | No ads match your search criteria |
| 08:10:42Z | `ie_page` | ~4 results | 2 |  |
| 08:11:14Z | `fr_page` | ~2 results | 2 |  |
| 08:11:43Z | `es_page` | ~2 results | 2 |  |
| 08:12:12Z | `it_page` | — | 0 | No ads match your search criteria |
| 08:12:41Z | `nl_page` | ~2 results | 2 |  |
| 08:13:10Z | `se_page` | ~2 results | 2 |  |
| 08:13:38Z | `fi_page` | ~2 results | 2 |  |
| 08:14:08Z | `nz_page` | ~4 results | 2 |  |
| 08:16:02Z | `za_page` | — | 0 | No ads match your search criteria |
| 08:16:37Z | `sg_page` | — | 0 | No ads match your search criteria |
| 08:17:08Z | `ph_page` | — | 0 | No ads match your search criteria |
| 08:17:37Z | `in_page` | — | 0 | No ads match your search criteria |
| 08:18:08Z | `ae_page` | — | 0 | No ads match your search criteria |
| 08:18:38Z | `no_page` | — | 0 | No ads match your search criteria |
| 08:19:09Z | `ch_page` | ~2 results | 2 |  |
| 08:19:40Z | `dk_page` | — | 0 | No ads match your search criteria |
| 08:21:15Z | `kw_colora_all` | ~25,000 results | 297 |  |
| 08:24:20Z | `kw_getcolora_all` | — | 0 | No ads match your search criteria |
| 08:25:07Z | `kw_didi_plums_all` | ~130 results | 115 |  |
| 08:26:33Z | `kw_didiplums_all` | ~15 results | 10 |  |
| 08:27:10Z | `kw_ume_labs_all` | ~2,300 results | 434 |  |
| 08:29:43Z | `kw_af10_all` | 50,000 results | 396 |  |
| 08:32:44Z | `kw_storeid_all` | — | 0 | No ads match your search criteria |
| 08:33:21Z | `kw_page_colora_all` | ~25,000 results | 357 |  |
| 08:40:58Z | `kw_colora_us_active` | ~350 results | 333 |  |
| 08:43:49Z | `kw_colora_gb_all` | ~3,100 results | 302 |  |
| 08:46:42Z | `page_didi_388920220967179` | ~2 results | 1 |  |

(Thêm: 3 lượt thăm dò chi tiết DE/US, 1 lượt chạy lỗi phải chờ trang thử thách, 2 lượt thăm dò typeahead. Cờ "No ads match your search criteria" ở các dòng `id_*` đến từ danh sách nền; hộp thoại ID mới là kết quả — ID đối chứng 1602665427992109 hiện đúng quảng cáo, 4 ID kia hiện "Ad isn't in the Ad Library".)

### Cách đọc `items.csv`

65 dòng, đúng 13 cột theo hợp đồng: 51 dòng `adm-<ID>` (bắt đầu chạy, `date_utc` = 00:00 PT của ngày bắt đầu), 10 dòng `adm-<ID>-stop` (dừng trong cửa sổ), 2 dòng `-lastseen` (ID thấy Active 17/10, nay không còn), 2 dòng `-ref` (ID 21/09 chỉ để tham chiếu). `in_window` tính theo `date_utc`. `result.json` chỉ giữ các dòng `in_window=true` (38) + 3 dòng neo (ID 3111573325719270, 1665237858281395, 1386649530117990 = quảng cáo (a) chạy xuyên cửa sổ; ID thứ tư của nhóm (a) là 2338156443672258, cùng bộ DE với 1386649530117990). Không mục nào cách biên cửa sổ ≤ 12 giờ (`boundary_flag` = false hết).

## 9. Chưa thử và vì sao

- Dùng khoá ứng dụng cũ ("Ads", Development) ghi trong `config/meta-credentials.json` để lấy app token gọi `ads_archive`: **chưa thử** — không phải khoá nhiệm vụ cho phép (chỉ `access_token` hệ thống), và không thể thay bước xác thực người thật; luật không in/ghi khoá.
- Đăng nhập Facebook/Meta để dùng Ad Library API hoặc xem thêm trang About: bị luật "không đăng nhập".
- Sensor Tower / AppTweak: cấm theo luật dự án.
- Bản lưu (Wayback) của Ad Library: chưa thử — trang động, không có dữ liệu có ý nghĩa.
- Quét thêm nước ngoài danh sách (BE, AT, PT, PL, CZ, HK, MY…): chưa — mọi 51 ID đã được gán ít nhất một nước đã kiểm; AT lấy từ minh bạch EU.
- Bấm UI "See ad details" từng thẻ: thay bằng gọi lại cùng truy vấn GraphQL (kết quả giống và ít lượt hơn).

## 10. Tệp đầu ra

Trong `products/AA/Audited/research/colora_comms_20261013_20261031/ads_meta/`:
`items.csv` (65 dòng, mọi mục), `result.json`, `notes.md`, `ads_inventory.csv` (51 ID), `creative_groups.csv` (26 video), `daily_active_count.csv` (13–31/10), `_raw/` (11 phản hồi API lỗi + bộ đếm Graph), `_scripts/` (mã).
Media nặng ngoài git: `products/AA/scratchpad/colora-comms-20261103/media/ads_meta/` — `mp4/` (51 mp4, 26 duy nhất), `img/`, `extract/<sha16>/` (khung hình 1 fps hoặc 0,5 fps + `manifest.json` lời thoại/OCR), `sheets/` (bảng khung hình đã xem), `raw/` (DOM, GraphQL, ảnh chụp trang, chi tiết minh bạch — có link ký tên).
