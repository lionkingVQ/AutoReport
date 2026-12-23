#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): gộp verdicts + mục sót + vắng mặt + blocked thành verify/final_payload.json
(bản này là nguồn cho phần trả về có cấu trúc). Chỉ ghi vào verify/."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent
REPORT17 = "products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md"
SCR = "products/AA/scratchpad/colora-comms-20261103/media/ads_meta/verify"

verdicts = json.load(open(V / "verdicts.json", encoding="utf-8"))

missed = [
    {
        "id": "v-01", "date_utc": "2026-11-03T10:33:00Z", "in_window": False, "kind": "profile_snapshot",
        "url": "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all&view_all_page_id=1292076903990306&search_type=page",
        "summary": "Tab About (Page transparency) của Page 'Colora' trên Ad Library, mở xem ảnh chụp, không đăng nhập: ID 1292076903990306, App Page, 9 người theo dõi Facebook, IG @colora_app 1K; lịch sử Page: gộp 0 Page, đổi tên 0 lần, tạo ngày 14/09/2026 (4 ngày trước quảng cáo đầu tiên 18/09); tổ chức quản lý Page 'AF10 S.R.L.' (MILANO, Lombardia 20159, Italy); người quản lý Page: vị trí chính gồm Italy (2). Page 'Didi Plums Coloring' (388920220967179) cùng tab: tạo 24/07/2024, người quản lý gồm Italy (2), không liệt kê tổ chức, IG @didiplums 69,1K, FB 3,7K.",
        "text_seen": "“AF10 S.R.L. is responsible for this Page.” | “Page created on 14 Sep 2026” | “Primary country location for people who manage this Page includes: Italy (2)”",
        "metrics": "FB 9 người theo dõi; IG @colora_app 1K (JSON chi tiết: 1.009) — đọc 03/11 10:33Z",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T1",
        "evidence_paths": [f"{SCR}/live/about_1292076903990306/about.png", f"{SCR}/live/about_1292076903990306/about_text.txt", f"{SCR}/live/about_388920220967179/about.png"],
        "date_basis": "ngày quan sát đầu tiên (ngày tạo Page 14/09/2026 nằm ngoài cửa sổ)", "boundary_flag": False,
        "note": "Tổ chức quản lý Page Colora = payer EU 'AF10 S.R.L.'. 'Didi Plums' chỉ là Advertiser/beneficiary do nhà quảng cáo tự khai (giao diện 'Ad details' ghi 'Advertiser: Didi Plums / Payer: AF10 S.R.L.', đã mở xem). Không suy ra quan hệ pháp nhân Didi Plums–AF10 (người quản lý cả hai Page đều gồm Italy (2) nhưng không chứng minh cùng người). Collector chỉ ghi loại Page và số thích từ JSON, chưa mở tab About.",
    },
    {
        "id": "v-02", "date_utc": "2026-10-15T07:00:00Z", "in_window": True, "kind": "ad_meta",
        "url": "https://www.facebook.com/ads/library/?id=1465829648745290",
        "summary": "Khung giao diện app (màn hình chủ Colora, ~1–2 s trước thẻ cuối) có trong ≥17/26 file video đang chạy trong cửa sổ (EN-A, EN-B, EN-C, DE-A/B, FR-A/B, ES-A/B, NL-A/B, SV-A/B, FI-A/B, EN-N3, EN-N9): hiện chữ nhỏ 'Didi Plums' dưới mỗi trang tranh và trên bìa sách, trang/sách theo mùa (Trick or Treat, Hanging the Wreath, FALL CUTIES, FLUFFY HYGGE, SPOOKY DAY!), nhãn 'Free pages', 'Premium', 'Owned'; thanh trạng thái iPad ghi 'Sun 20 Sep' (cảnh quay ngày 20/09). Là nội dung giao diện thoáng qua, không nằm trong lời thoại/chữ chính/tiêu đề.",
        "text_seen": "“Didi Plums” | “Trick or Treat” | “Hanging the Wreath” | “FALL CUTIES” | “FLUFFY HYGGE” | “SPOOKY DAY!” | “Free pages” | “Premium”",
        "metrics": "so khớp mẫu OpenCV: 16/26 video tương quan 0,81–0,99 (khung ở 45–51 s; EN-N3 ở 20 s); EN-N9 xem tay ở 48 s; đã mở xem crop EN-B, EN-A, EN-N3, DE-A, EN-N9",
        "mentions_colora": "yes", "cta_offer": "Install now → App Store id6755427681 (không giá/ưu đãi)", "tier": "T1",
        "evidence_paths": [f"{SCR}/frames/enb_47_6_crop.jpg", f"{SCR}/home/home_0dadff7e7c943a67.jpg", f"{SCR}/home/home_f027d3a3aed722ff.jpg", f"{SCR}/home/home_38551ac37a188731.jpg", f"{SCR}/frames/n2_n9_ui.jpg", "products/AA/Audited/research/colora_comms_20261013_20261031/ads_meta/verify/home_screen_hits.csv"],
        "date_basis": "ngày bắt đầu chạy (Library) của quảng cáo đầu tiên trong cửa sổ mang creative này (FR-A/FR-B 15/10); EN-A/EN-C đã chạy xuyên cửa sổ từ 08/10", "boundary_flag": False,
        "note": "Mâu thuẫn với 2 khẳng định vắng của collector (không mùa lễ, không tên Didi trên màn hình): OCR jpn+chi_tra+vie+eng của họ không đọc được chữ nhỏ. Báo cáo 17/10 trong repo cũng liệt kê IAP '7 cuốn sách Didi (Spooky Days, Spooky Nights, Cozy Hygge, Fall Cuties…)'.",
    },
    {
        "id": "v-03", "date_utc": "2026-10-15T00:00:00Z", "in_window": True, "kind": "ad_meta",
        "url": REPORT17,
        "summary": "Hook D (1 library_id, bắt đầu giữa 08/10 và 12/10, còn Active tới 15/10) có trong dữ liệu Ad Library kéo tới 15/10 (báo cáo 17/10 trong repo, 19 library_id) nhưng KHÔNG còn trong Library 03/11 và không có trong kết quả thu thập; dùng chung thân video ~40 s, primary text và headline 'The calm kind of creative' với hook A–C.",
        "text_seen": "“Ever printed the same page 10 times just to get one right?” (trích nguyên văn báo cáo 17/10)",
        "metrics": "1 ID (hook D); trạng thái Active ngày 15/10; không đọc được số khác",
        "mentions_colora": "yes", "cta_offer": "Install now → App Store id6755427681 theo báo cáo 17/10 (ghi được ở 1/5 ID nhóm B/D/E)", "tier": "T3",
        "evidence_paths": [REPORT17],
        "date_basis": "ngày quan sát (báo cáo 17/10 đọc Library tới 15/10; ngày bắt đầu 08–12/10)", "boundary_flag": False,
        "note": "Không còn mp4/ID để mở xem. ID vắng chỉ có thể là quảng cáo ngoài EU/UK đã dừng (Library không giữ). Hệ quả: số hook tiếng Anh trong cửa sổ ≥5 (A–E), không phải 3 như headline của collector.",
    },
    {
        "id": "v-04", "date_utc": "2026-10-15T00:00:00Z", "in_window": True, "kind": "ad_meta",
        "url": REPORT17,
        "summary": "Hook E (2 library_id, bắt đầu giữa 08/10 và 12/10, còn Active tới 15/10) có trong dữ liệu Ad Library kéo tới 15/10 (báo cáo 17/10) nhưng không còn trong Library 03/11 và không có trong kết quả thu thập; cùng thân video và primary text với hook A–D.",
        "text_seen": "“Be honest, have you ever bought the same coloring book twice because you're too scared to ruin the first one?” (trích nguyên văn báo cáo 17/10)",
        "metrics": "2 ID (hook E); Active ngày 15/10",
        "mentions_colora": "yes", "cta_offer": "Install now → App Store id6755427681 theo báo cáo 17/10", "tier": "T3",
        "evidence_paths": [REPORT17],
        "date_basis": "ngày quan sát (báo cáo 17/10 đọc Library tới 15/10; ngày bắt đầu 08–12/10)", "boundary_flag": False,
        "note": "Hook B của báo cáo 17/10 ('Practice copy number seven, eight…') là EN-C của collector: báo cáo ghi 2 ID, Library 03/11 chỉ còn 1 ID trong cửa sổ (US 08/10).",
    },
    {
        "id": "v-05", "date_utc": "2026-10-15T00:00:00Z", "in_window": True, "kind": "ad_meta",
        "url": "https://www.facebook.com/ads/library/?id=2225263995074519",
        "summary": "Library ID 2225263995074519 (thẻ chi tiết mà báo cáo 17/10 dùng để đọc nền tảng Facebook/Instagram/Audience Network/Threads của quảng cáo Colora) nay báo 'Ad isn't in the Ad Library' khi mở với country US, ALL, CA. Cộng với các ID cùng bản 15/10 mà collector chưa nêu: hook B thứ hai, hook A và hook C bắt đầu 12/10 => ≥6 ID Active ngày 15/10 (D×1, E×2, B×1, A@12/10, C@12/10; một trong số đó có thể là 2225263995074519) không còn trong bản liệt kê 03/11, ngoài 2 ID US 17/10 đã có trong kết quả.",
        "text_seen": "trang ID 03/11: “Ad isn't in the Ad Library” | “The most common reason is that the ad hasn't received any impressions yet.”",
        "metrics": "tính lại (T4): báo cáo 15/10 ghi 16 Active + 3 Inactive = 19 ID; Library 03/11 có 8 ID chạy ngày 15/10 (không tính 2 ID FR bắt đầu đúng 15/10, có thể chưa hiện lúc kéo) + 2 ID US thấy 17/10 + 6 ID hook D/E/B/A/C = 16",
        "mentions_colora": "yes", "cta_offer": "", "tier": "T3",
        "evidence_paths": [REPORT17, f"{SCR}/live/v_id_2225263995074519/body_text.txt"],
        "date_basis": "ngày quan sát (báo cáo 17/10 đọc Library tới 15/10)", "boundary_flag": False,
        "note": "Đường vòng đã thử cho các ID vắng: trang ?id= với country US/ALL/CA, truy vấn chi tiết (trả thông tin cấp Page, aaa_info/transparency=null), Wayback (0 bản lưu). Bảng daily_active_count.csv của collector (13/10: 8 ID, +2 ID vắng) vì vậy thấp hơn thực tế: ngày 13–15/10 ≥16 ID theo bản 15/10.",
    },
    {
        "id": "v-06", "date_utc": "2026-10-15T07:00:00Z", "in_window": True, "kind": "ad_meta",
        "url": "https://www.facebook.com/ads/library/?id=1465829648745290",
        "summary": "Thẻ cuối video (ảnh chụp trang getcolora.com, ô email 'Notify Me'): 20/26 file có cả huy hiệu App Store và Google Play (EN-A, FR-A/B, ES-A/B, NL-A/B, SV-A/B, FI-A/B và cả 9 video lô 30/10); 4/26 chỉ App Store (EN-B, EN-C, DE-A, DE-B); 2 video tháng 9 không có thẻ cuối. Nút bấm của quảng cáo vẫn là Install now → App Store ở 51/51 ID.",
        "text_seen": "“Get Colora updates by email” | “Notify Me” | “App Store” | “Google Play”",
        "metrics": "26/26 video đã trích khung cuối và xếp bảng; 20 có Google Play",
        "mentions_colora": "yes", "cta_offer": "Install now → App Store id6755427681", "tier": "T1",
        "evidence_paths": [f"{SCR}/sheets/v_endcards_all.jpg", f"{SCR}/sheets/v_enb_endcard.jpg"],
        "date_basis": "ngày bắt đầu chạy (Library) của quảng cáo đầu tiên trong cửa sổ mang creative này (FR-A/FR-B 15/10)", "boundary_flag": False,
        "note": "Làm rõ câu 'chỉ thẻ cuối video có nút Google Play' của collector: huy hiệu này có ở đa số video nhưng không phải nút bấm của quảng cáo; bản cũ (EN-B/EN-C/DE) chỉ có App Store.",
    },
]

absences = [
    {"claim": "Không thấy quảng cáo Colora dưới IT, ZA, SG, PH, IN, AE, NO, DK trong cửa sổ", "holds": True,
     "evidence": "Chạy lại 14 lượt lọc theo nước (03/11 10:03–10:09Z) và thêm 13 lượt (10:35–10:40Z): IT, ZA, SG, PH, IN, AE, NO, DK và thêm BE, PL, JP, BR, MX đều 'No ads match your search criteria' trong cùng phiên US trả ~13 kết quả; lọc GB 16, CA 13, AU 13, NZ 4, IE 4, DE/AT/CH/FR/ES/NL/SE/FI 2 mỗi nước, trùng bảng collector (AT collector chưa lọc trực tiếp, nay xác nhận 2). Cách khác: view ALL (51 ID) là tập cha, 51/51 đã có nước. Giới hạn do chính Meta nêu trên trang Ad Library: chỉ giữ quảng cáo đang chạy + quảng cáo từng chạy ở EU 1 năm/UK 1 năm; quảng cáo mới hiện sau ≤24 giờ => ZA/SG/PH/IN/AE/NO chỉ nói được về quảng cáo đang Active; IT/DK (EU) mạnh hơn."},
    {"claim": "Không thấy quảng cáo dẫn tới Google Play (Android) hay trang web thay vì App Store", "holds": True,
     "evidence": "Đọc lại 51/51: link_url = http://itunes.apple.com/app/id6755427681, CTA 'Install now' (INSTALL_MOBILE_APP), caption 'itunes.apple.com'; 49 VIDEO + 2 DCO (thẻ cùng link). Bổ sung: huy hiệu Google Play xuất hiện trong thẻ cuối của 20/26 video (EN-B, EN-C, DE-A, DE-B chỉ App Store) nhưng nút bấm vẫn App Store. ID đã rời Library (≥8) không kiểm được."},
    {"claim": "Không thấy giá, giảm giá, ưu đãi hay dùng thử miễn phí trong chữ quảng cáo, lời thoại và chữ trên màn hình", "holds": True,
     "evidence": "Quét lại chữ chính + tiêu đề của 51 quảng cáo (16 bản chữ chính, 16 tiêu đề, 7 ngôn ngữ): 0 từ giá/ưu đãi/dùng thử (2 khớp giả 'pris' trong 'prisas'); regex trên 26 bản lời thoại whisper: 0 khớp (giá, ưu đãi, mùa lễ, Didi); xem 26 video: không có chữ giá. Lưu ý: chữ giao diện app thoáng qua có 'Free pages', 'Premium', nhãn 'Owned' (xem v-02) — không phải ưu đãi; câu 'chữ trên màn hình: 0 khớp' của collector đúng với phụ đề nhưng OCR của họ không đọc được chữ giao diện."},
    {"claim": "Không thấy chủ đề Halloween/mùa lễ (spooky, Christmas, fall, holiday...) trong quảng cáo", "holds": False,
     "evidence": "Màn hình chủ của app (≥17/26 video, ~1–2 s) hiện 'Trick or Treat', 'Hanging the Wreath', bìa sách 'FALL CUTIES', 'FLUFFY HYGGE', 'SPOOKY DAY!' (mở xem khung EN-B 47,7 s, EN-A 45,5 s, EN-N3 20 s, DE-A 48,5 s, EN-N9 48 s). Đúng với chữ chính/tiêu đề/lời thoại: không có chủ đề mùa lễ. Collector dùng OCR jpn+chi_tra+vie+eng nên regex 'spooky|fall|hygge' không có gì để khớp; họ đã ghi giới hạn 'không xem hết từng giây'."},
    {"claim": "Không thấy tên Didi/Didi Plums/Ohuhu trong chữ chính, tiêu đề, lời thoại, chữ trên màn hình; không có nhãn branded content", "holds": False,
     "evidence": "Đúng: 0/51 chữ chính và tiêu đề, 0/26 lời thoại, branded_content=null 51/51, không thấy 'Ohuhu' (xem bảng Markers của EN-N7). SAI phần 'chữ trên màn hình': 'Didi Plums' hiện nhỏ dưới mỗi trang tranh và trên bìa sách ở màn hình chủ app (≥17/26 video, xem EN-B, EN-A, DE-A, EN-N9). Giao diện 'Ad details' của quảng cáo EU ghi 'Advertiser: Didi Plums / Payer: AF10 S.R.L.' (mở xem FR-B)."},
    {"claim": "Không thấy quảng cáo từ Page khác (creator/đối tác/Ume Labs/AF10) dẫn tới Colora", "holds": True,
     "evidence": "Đường khác: 24 lượt tìm cụm chính xác (hook EN/DE/FR/ES/NL/SV/FI, 'Didi Plums', 'getcolora', 'Ume Labs', 'social app for color lovers') và 'colora' Active CA (nạp 139/170), AU (160/170), DE/FR/IE (nhiễu, nạp 120/139/130): 0 quảng cáo ngoài Page Colora có link id6755427681/getcolora; 'Ume Labs' chỉ ra 'Perfume Labs', 'getcolora' 0 kết quả. Typeahead (chọn 'All ads'): không có Page tên Ume Labs/AF10/getcolora. Tab About: Page Colora do AF10 S.R.L. quản lý. Giới hạn: phần chưa nạp của DE/FR/IE."},
    {"claim": "Không có quảng cáo của Page 'Didi Plums Coloring' (388920220967179) trong cửa sổ", "holds": True,
     "evidence": "Mở lại view-all Page (ALL): ~2 kết quả, cả 2 Inactive: 1857075002317278 (29/08–07/09) và 1062326626647478 (06/09–09/09), link didiplums.com/digital, chữ 'Choose any 4 Didi Plums digital coloring books and pay for only 3', không nhắc Colora. Tab About: tạo 24/07/2024, người quản lý gồm Italy (2)."},
    {"claim": "Không có nhãn AI-generated của Meta cho quảng cáo Colora", "holds": True,
     "evidence": "contains_digital_created_media=false 51/51 khi đọc lại (10:01Z). Cờ do nhà quảng cáo/Meta khai; video tự nói 'Never AI' (đã xem phụ đề EN/FR/ES/NL/SV, DE qua lời thoại)."},
    {"claim": "Không thấy chi tiêu hay hiển thị tuyệt đối", "holds": True,
     "evidence": "spend/reach_estimate=null, currency rỗng 51/51; page_spend.current_week=null, lifetime_by_disclaimer=[], is_political_page=false. Nhãn Impressions '<100' đọc lại ở 5 ID (collector 6: ID 28143608028646643 đã vượt 100). Reach EU/UK là số tích luỹ tăng theo giờ (FR-B 76.020 → 76.050 → 76.132 trong ~3,5 giờ)."},
    {"claim": "Không thấy quảng cáo Colora bắt đầu trước 18/09/2026", "holds": True,
     "evidence": "Ngày bắt đầu sớm nhất trong 51 ID đọc lại: 2026-09-18 (PT). Mạnh hơn lập luận của collector: tab About ghi Page 'Colora' tạo ngày 14/09/2026 nên không thể có quảng cáo của Page này trước đó."},
    {"claim": "Chỉ có 3 hook tiếng Anh (A/B/C) trong cửa sổ (ngụ ý từ headline và profile_deltas của collector)", "holds": False,
     "evidence": "Báo cáo 17/10 trong repo (Ad Library tới 15/10) ghi thêm hook D 'Ever printed the same page 10 times just to get one right?' (1 ID) và hook E 'Be honest, have you ever bought the same coloring book twice…' (2 ID), cùng ≥6 ID không còn trong Library 03/11; Library 03/11 chỉ còn A, B, C. Số hook EN trong cửa sổ ≥5; số file creative ≥26 (24 còn + ≥2)."},
    {"claim": "Không có bài hợp tác trả phí (Branded content) trên Instagram/Facebook của @colora_app, @didiplums, Didi Plums Coloring trong 13–31/10 (kiểm mới, không thuộc danh sách collector)", "holds": True,
     "evidence": "Ad Library > Branded content (không đăng nhập), khoảng ngày tuỳ chọn 13–31/10/2026 UTC: IG @colora_app 0 kết quả, IG @didiplums 0, FB Didi Plums Coloring 0; cả quý 1/10–3/11: @colora_app 0, @didiplums 0. Đối chứng dương: @nike 47 kết quả (28 ngày), @ohuhuart 1 kết quả 29/10 (một Reel của creator khác, không liên quan Colora). Giới hạn: Page Facebook 'Colora' (9 người theo dõi) không hiện trong gợi ý nên chưa tra được trên FB."},
]

blocked = [
    {"what": "Meta Ad Library API ads_archive (collector bị chặn)",
     "tried": "Quét lại scripts/ (competitor_ads_library_pull.py chỉ là Playwright; meta_mcp_call.py nhắc 'tra Ad Library' của Meta MCP chính thức nhưng cần token đăng nhập riêng config/meta-mcp-oauth.json), tools/meta-ads-mcp và .mcp.json (không có công cụ Ad Library). Đường mới đã chạy: (1) tab About của Page trên Ad Library; (2) 'See ad details' bằng giao diện + gọi lại truy vấn chi tiết cho 55 ID; (3) tab Branded content; (4) typeahead sau khi chọn 'All ads'. Không gọi thêm Graph (hạn mức giữ 11/60).",
     "error_verbatim": "{\"error\":{\"message\":\"Application does not have permission for this action\",\"type\":\"OAuthException\",\"code\":10,\"error_subcode\":2332002,\"is_transient\":false,\"error_user_title\":\"Cần ủy quyền và đăng nhập\"}} (trích _raw/api_01_gb_page.json của collector)",
     "result": "Vẫn chặn: không có đường API hợp lệ khi luật là 'không đăng nhập'. Tác động thấp: các trường mà API trả (ngày bắt đầu/dừng, chữ, nền tảng, reach EU/UK, payer/beneficiary) đã lấy lại được từ giao diện. Chưa thử vì: Meta MCP chính thức (cần đăng nhập), khoá ứng dụng cũ (ngoài khoá nhiệm vụ cho phép)."},
    {"what": "Ngày dừng của ID US/CA/AU đã rời Library (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126) và các ID mới tìm thấy (2225263995074519, hook D/E)",
     "tried": "Trang ?id= với country=US, ALL, CA (3 ID × 3 biến thể, 03/11 10:38–10:45Z); truy vấn AdLibraryV3AdDetailsQuery cho 4 ID (200 OK nhưng aaa_info=null, transparency=null, chỉ thông tin cấp Page); Wayback availability API cho 4 ID; snapshot 07/10, 17/10 và báo cáo 17/10 trong repo.",
     "error_verbatim": "Ad isn't in the Ad Library | The most common reason is that the ad hasn't received any impressions yet. | Wayback: {\"archived_snapshots\": {}}",
     "result": "Vẫn chặn: không nguồn công khai nào giữ ngày dừng. Tìm thêm được ID 2225263995074519 và hook D/E nhờ báo cáo 17/10; thư viện đã xoá quảng cáo ngoài EU/UK sau khi dừng (trang Ad Library nêu rõ phạm vi lưu)."},
    {"what": "Chi tiêu và hiển thị tuyệt đối",
     "tried": "page_info.page_spend (current_week=null, lifetime_by_disclaimer=[]), spend/reach_estimate/currency (51/51 null), impressions_with_index ('<100' ở 5 ID), total_active_time (có cho ID chạy <1 giờ và ID mới 02/11), reach EU/UK làm số thay thế (đọc 3 lần cách nhau vài giờ).",
     "error_verbatim": "",
     "result": "Chặn (không công khai cho quảng cáo thương mại). Dùng reach EU/UK tích luỹ làm chặn dưới của độ phủ, không phải chi tiêu."},
    {"what": "Gợi ý nhà quảng cáo (typeahead) để dò Page khác tên Colora/Ume Labs/AF10",
     "tried": "Chọn danh mục 'All ads' trước (bước collector chưa làm nên ô nhập bị vô hiệu), rồi gõ 'colora', 'colora app', 'getcolora', 'ume labs', 'af10', 'didi plums' và 9 biến thể khác.",
     "error_verbatim": "Locator.click: Timeout 8000ms exceeded ... element is not enabled (lỗi của collector); lần thăm dò đầu của tôi cũng timeout 6000 ms khi chưa chọn danh mục",
     "result": "Chạy được một phần: chỉ trả 10 gợi ý đầu theo độ phổ biến; Page 'Colora' (9 người theo dõi) không hiện; không có Page tên Ume Labs/AF10/getcolora; 'didi plums' → 'Didi Plums Coloring @didiplums 69,1K'."},
    {"what": "Lời thoại/OCR chính xác cho bản địa hoá và chữ giao diện app",
     "tried": "Tự trích khung 2 fps từ 26 mp4, xem 25 bảng khung hình + crop phóng to, so phụ đề trên màn hình với whisper; Tesseract eng 2x trên khung toàn màn hình (~6 s/khung, dừng ở 400/2.210 khung) rồi chuyển sang so khớp mẫu OpenCV để tìm khung màn hình chủ.",
     "error_verbatim": "",
     "result": "Chạy được: whisper sai 'Rädda' (phụ đề 'RÄDD'), 'Pelkätkö' (phụ đề 'PELKÄÄTKÖ'), 'Nunca una ella' (phụ đề 'NUNCA UNA IA'); OCR của collector không đọc được chữ nhỏ trên giao diện app => bỏ sót 'Didi Plums', 'SPOOKY DAY!'."},
    {"what": "Danh sách ID đầy đủ của báo cáo 15/10 ('≥19 library_id, 16 Active')",
     "tried": "Quét toàn bộ file AA có ID Colora (regex), đọc báo cáo 17/10 và 15/10 trong Reports/Competitors, so với 51 ID Library 03/11.",
     "error_verbatim": "",
     "result": "Một phần: báo cáo 17/10 cho số lượng theo hook (A 6, B/D/E 5, C 5, ASMR tháng 9 3), văn bản hook D/E và ID 2225263995074519; dựng lại 16 Active = 8 ID còn + 2 ID US 17/10 + 6 ID vắng (T4). Không dựng lại được từng ID vì digest gốc 15/10 không còn trên đĩa."},
    {"what": "Liệt kê đủ kết quả từ khoá GB / Ume Labs / AF10",
     "tried": "Dùng cụm chính xác thay từ khoá rộng: 'Ume Labs' (1 kết quả: Perfume Labs), 'getcolora' (0), 'Didi Plums' (~24, nạp 20), 'colora' Active CA/AU (đủ ~82–94%), DE/FR/IE (nhiễu vì 'Colora' là tên chuỗi sơn ở Bỉ/Hà Lan; nạp 120/139/130), 8 cụm hook EN + 6 cụm bản địa hoá.",
     "error_verbatim": "",
     "result": "Một phần: trong phần nạp được, 0 quảng cáo của Page khác dẫn tới Colora; DE/FR/IE không kết luận cho phần chưa nạp."},
    {"what": "Đường Branded content của Ad Library (chưa thử bởi collector)",
     "tried": "Chọn nền tảng + khoảng ngày tuỳ chọn 13–31/10 và cả quý, gõ handle: IG @colora_app, @didiplums, @ohuhuart; FB 'Didi Plums Coloring'; đối chứng @nike, @didierdrogba, @kimkardashian, @cristiano.",
     "error_verbatim": "",
     "result": "Chạy được: 0 kết quả cho Colora/Didi; đối chứng @nike 47 kết quả (nên 0 là có ý nghĩa); @ohuhuart 1 kết quả không liên quan. Page Facebook 'Colora' không tìm được qua gợi ý."},
]

independent = ("Tra theo NỘI DUNG thay vì theo Page-ID (đường thu thập = view-all theo page_id + GraphQL): gần 90 lượt mở trang Ad Library gồm 24 lượt cụm chính xác/từ khoá (ALL, CA, AU, DE, FR, IE), "
               "27 lượt lọc nước, typeahead nhà quảng cáo (sau khi chọn 'All ads'), tab About của Page, tab Branded content (IG/FB), 55 truy vấn chi tiết; đối chiếu snapshot cũ trong repo (07/10, 15/10, 17/10); "
               "quét lại 26 video bằng khung 2 fps + so khớp mẫu OpenCV + xem tay. Tìm được 6 mục sót (v-01…v-06): Page transparency (AF10 S.R.L., tạo 14/09), màn hình chủ app có 'Didi Plums' và sách mùa lễ trong ≥17/26 video, "
               "hook D, hook E, ≥6 ID Active 15/10 đã rời Library (gồm ID 2225263995074519), thẻ cuối có/không Google Play. Không thấy quảng cáo của Page khác dẫn tới Colora và không thấy bài hợp tác trả phí.")

summary = ("Đọc lại Library 03/11 (10:01Z) cho ra đúng 51 ID, trạng thái 31 Active/20 Inactive, ngày bắt đầu/dừng, đích App Store, nhãn AI, 8 nước vắng đều khớp collector; bảng số ID/ngày tính lại khớp 0 sai lệch. "
           "41/41 mục đã soát (đã mở xem 24/26 video: 23 bảng khung hình tự trích + crop DE-A, 2 video tháng 9 ngoài cửa sổ không xem; cùng trang Library, tab About và hộp 'Ad details'): 31 confirmed, 10 corrected (5 số reach tích luỹ của quảng cáo Active đã tăng; 3 ngày dừng sau cửa sổ không ổn định 02/11↔03/11; "
           "SV-A bắt đầu+dừng: phụ đề 'RÄDD' khác whisper 'Rädda'), 0 refuted; không mục nào thăng cấp tầng sai (ngày dừng/số reach vẫn là T2, nội dung creative T1). "
           "Vắng mặt: 12 khẳng định (10 của collector, 1 ngụ ý 'chỉ 3 hook EN', 1 kiểm mới), 3 sai: 'không có tên Didi trên màn hình' và 'không có chủ đề mùa lễ' (chữ 'Didi Plums', SPOOKY DAY!, FALL CUTIES, Trick or Treat HIỆN trên màn hình app trong ≥17/26 video, không nằm trong lời thoại/chữ chính), và 'chỉ 3 hook EN' (báo cáo 17/10 ghi thêm hook D, E và ≥6 ID Active 15/10 đã rời Library). "
           "Mục sót lớn nhất: tab About của Page (AF10 S.R.L., Milan, tạo 14/09/2026), hook D/E và ID 2225263995074519. Daily_active_count của collector thấp hơn thực tế ở 13–17/10 (≥16 ID theo bản 15/10). "
           "Chặn: API ads_archive vẫn chặn (cần đăng nhập); ngày dừng của ID vắng không còn nguồn công khai; typeahead chạy được sau khi chọn 'All ads'; Branded content 0 kết quả cho Colora/Didi (đối chứng @nike 47).")

payload = {
    "channel": "ads_meta",
    "verdicts": verdicts,
    "missed_items": missed,
    "absences_checked": absences,
    "blocked_retried": blocked,
    "independent_method": independent,
    "summary": summary,
}
(V / "final_payload.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
for name, key in (("absences.json", "absences_checked"), ("missed_items.json", "missed_items"), ("blocked_retried.json", "blocked_retried")):
    (V / name).write_text(json.dumps(payload[key], ensure_ascii=False, indent=1), encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print({k: (len(v) if hasattr(v, "__len__") else v) for k, v in payload.items()})
print(len(json.dumps(payload, ensure_ascii=False)))
