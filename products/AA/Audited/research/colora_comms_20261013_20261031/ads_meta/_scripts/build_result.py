#!/usr/bin/env python3
"""Ghép result.json (đúng cấu trúc trả về): items rút gọn + absences + blocked + headline + files_written + profile_deltas."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import model as M  # noqa: E402

OUT = M.OUT
ROOT = M.ROOT
AB = str(OUT).replace("/", "\\")
SCR_ABS = str(ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta").replace("/", "\\")

items = json.loads((HERE / "_items_result.json").read_text(encoding="utf-8"))

API_ERR = ('{"error":{"message":"Application does not have permission for this action","type":"OAuthException","code":10,'
           '"error_subcode":2332002,"error_user_title":"Cần ủy quyền và đăng nhập","error_user_msg":"Để truy cập API, bạn cần làm theo '
           'các bước tại facebook.com/ads/library/api."}}')

result = {
    "channel": "ads_meta",
    "scopes_checked": [
        "Meta Ad Library web (Playwright, không đăng nhập): Page Facebook 'Colora' page_id 1292076903990306, view-all country=ALL (~51 kết quả, 51 ID rút được) + lọc 21 nước: có quảng cáo ở US, GB, CA, AU, NZ, IE, DE, CH, FR, ES, NL, SE, FI; 0 thẻ ở IT, ZA, SG, PH, IN, AE, NO, DK",
        "Chi tiết minh bạch Ad Library cho 51 ID (AdLibraryV3AdDetailsQuery x51; AdLibraryV3AdCollationDetailsQuery x26): đối tượng, reach EU/UK, payer/beneficiary, thông tin Page",
        "Meta Ad Library API chính thức ads_archive (search_page_ids=1292076903990306 cho GB, DE, IE, FR, ES, IT, NL, US, CA, AU + search_terms=colora/US): 11/60 lệnh Graph, bị chặn",
        "Từ khoá Ad Library (country ALL): colora, getcolora, Didi Plums, didiplums, Ume Labs, AF10, 6755427681, page-search colora; cụm chính xác 'colora' US Active (~350 kết quả, nạp 336) và GB all (~3.100 kết quả, nạp 320)",
        "Page 'Didi Plums Coloring' page_id 388920220967179 (view-all ALL) và quảng cáo đối tác (Ohuhuart, Hachette) có nhãn branded content trỏ tới Didi",
        "Trang ID trực tiếp cho 1077907595137622, 2853345585065605, 970171499463005, 2179927342568126 (+ đối chứng 1602665427992109)",
        "26 file video creative (51 ID): khung hình + lời thoại whisper + OCR; bảng khung hình của 26/26 video đã mở xem",
    ],
    "coverage": {
        "method": ("Playwright Chromium headless mở view-all Ad Library theo page_id (ALL + 21 nước), đọc JSON nhúng + GraphQL của trang (51/51 ID khớp header '~51 results'); "
                   "gọi lại truy vấn chi tiết của nút 'See ad details' cho từng ID; tải 51 mp4 (26 file duy nhất) và xem bảng khung hình; dựng lại số ID đang chạy theo ngày từ ngày bắt đầu/kết thúc. "
                   "API ads_archive bị chặn nên không dùng được."),
        "listing_complete": False,
        "latest_item_date_seen": "2026-11-02",
        "items_total_seen": 55,
        "items_in_window": sum(1 for i in items if i["in_window"]),
        "limits": ("Library chỉ giữ quảng cáo Inactive có reach EU/UK (20/20 Inactive có dữ liệu EU/UK; 19/19 ID không có đều Active) nên ID US/CA/AU/NZ đã dừng biến mất — ít nhất 4 ID "
                   "(1077907595137622, 2853345585065605, 970171499463005, 2179927342568126) thấy ở lần kéo trước nay không còn, ngày dừng không đọc được; số ID/ngày là chặn dưới. "
                   "Ngày theo giờ Thái Bình Dương, độ phân giải ngày; không có chi tiêu; số public là số đọc 03/11 07:31Z–08:47Z; items_total_seen = 51 ID trong Library + 4 ID vắng."),
    },
    "items": items,
    "absences": [
        {"claim": "Không thấy quảng cáo Colora dưới IT, ZA, SG, PH, IN, AE, NO, DK trong cửa sổ",
         "proof": ("Mỗi nước 1 lượt mở view-all theo page_id 1292076903990306 (08:12–08:20Z ngày 03/11): 'No ads match your search criteria', 0 thẻ; các lượt cùng phiên (NZ, CH, FI...) vẫn trả thẻ nên không phải giới hạn tốc độ. "
                   "Có thể bỏ sót: ngoài EU/UK Library chỉ liệt kê quảng cáo đang Active lúc đọc (ZA, SG, PH, IN, AE, NO) nên quảng cáo đã dừng không thấy được; IT và DK (EU) giữ cả quảng cáo đã dừng; chỉ tra theo Page Colora.")},
        {"claim": "Không thấy quảng cáo dẫn tới Google Play (Android) hay trang web thay vì App Store",
         "proof": ("51/51 ID (49 video + 2 DCO) có link_url = http://itunes.apple.com/app/id6755427681, CTA 'Install now'. Chỉ thẻ cuối video (ảnh chụp trang getcolora.com) có nút Google Play. "
                   "Giới hạn: chỉ ID còn trong Library dưới Page Colora; ID US/CA/AU đã dừng không xem được.")},
        {"claim": "Không thấy giá, giảm giá, ưu đãi hay dùng thử miễn phí trong chữ quảng cáo, lời thoại và chữ trên màn hình",
         "proof": ("Quét regex (free/trial/discount/% off/$ €/premium/subscri/sale/deal/gratis/gratuit/kostenlos/prueba/...) trên 51 chữ chính + tiêu đề và 26 lời thoại whisper + OCR (103 mục): 0 khớp thật "
                   "(1 khớp duy nhất là OCR rác). Bỏ sót có thể: whisper sai ở ngôn ngữ ngoài Anh, OCR nhiễu, ID đã rời Library.")},
        {"claim": "Không thấy chủ đề Halloween/mùa lễ (spooky, Christmas, fall, holiday...) trong quảng cáo",
         "proof": "Cùng phép quét 103 mục chữ: 0 khớp; cảnh quay đều là trang gấu–mật ong hoặc mèo trên chồng chăn trong app, không có đồ họa mùa lễ ở khung hình đã xem (26/26 video). Giới hạn: không xem hết từng giây của 26 video."},
        {"claim": "Không thấy tên Didi/Didi Plums/Ohuhu trong chữ chính, tiêu đề, lời thoại, chữ trên màn hình; không có nhãn branded content",
         "proof": "Quét 103 mục chữ: 0 khớp; branded_content = null ở 51/51 ID. Lưu ý gián tiếp: minh bạch EU ghi beneficiary 'Didi Plums' ở 16/16 ID giao tới EU (nhà quảng cáo tự khai)."},
        {"claim": "Không thấy quảng cáo từ Page khác (creator/đối tác/Ume Labs/AF10) dẫn tới Colora",
         "proof": ("Cụm chính xác 'colora' US Active: ~350 kết quả, nạp 336: 12 thuộc Page Colora (= 12 ID Active ở view US), 0 ID ngoài Page có link id6755427681/getcolora; GB (3.100 kết quả, nạp 320): 0. "
                   "Từ khoá 'Ume Labs' (~2.300, nạp 488, 33 Page) và 'AF10' (>50.000, nạp 406, 182 Page): không Page nào tên Ume Labs/AF10; getcolora và 6755427681: 0 kết quả. "
                   "Giới hạn: GB/Ume Labs/AF10 không nạp hết (45 vòng cuộn), tìm từ khoá khớp tên/chữ chứ không khớp link, typeahead bị chặn.")},
        {"claim": "Không có quảng cáo của Page 'Didi Plums Coloring' (388920220967179) trong cửa sổ",
         "proof": ("View-all theo page_id: ~2 kết quả, cả 2 Inactive (29/08–07/09 và 06–09/09, link didiplums.com/digital, không nhắc Colora). Didi chỉ xuất hiện như đối tác trong quảng cáo của Ohuhuart (28/09–03/10) "
                   "và Hachette (12/2025–01/2026), đều ngoài cửa sổ. Giới hạn: Page ngoài EU/UK chỉ thấy quảng cáo đang Active.")},
        {"claim": "Không có nhãn AI-generated của Meta cho quảng cáo Colora",
         "proof": ("contains_digital_created_media = false ở 51/51 bản ghi. Giới hạn: cờ do Meta/nhà quảng cáo khai, không chứng minh video không dùng AI; quảng cáo tự nói 'Never AI' (EN), 'Jamais une IA', "
                   "'Nunca una IA', 'Nooit door AI', 'Aldrig av AI', 'Niemals von KI' (đã đối chiếu phụ đề trên khung hình cho EN/FR/ES/NL/SV).")},
        {"claim": "Không thấy chi tiêu hay hiển thị tuyệt đối",
         "proof": ("spend, reach_estimate = null và currency rỗng ở 51/51; chỉ có reach EU/UK tích luỹ (32 ID) và nhãn 'Impressions <100' ở 6 ID "
                   "(1321596146682699 US; 1758074015483060 GB; 4 ID GB bắt đầu 02/11). Không suy chi tiêu từ số thẻ/reach.")},
        {"claim": "Không thấy quảng cáo Colora bắt đầu trước 18/09/2026",
         "proof": "ID sớm nhất trong 51 ID: 18/09 (1602665427992109, 2057883618236818). Library chỉ giữ Inactive có reach EU/UK nên không bác được quảng cáo US/CA/AU cũ hơn (đã rời thư viện)."},
    ],
    "blocked": [
        {"what": "Meta Ad Library API chính thức (ads_archive)",
         "tried": ("11 lệnh Graph v25.0: search_page_ids=1292076903990306 cho GB, DE, IE, FR, ES, IT, NL, US, CA, AU và search_terms=colora cho US; token hệ thống đọc trong tiến trình. "
                   "Quét scripts/, tools/ (kể cả tools/meta-ads-mcp), .mcp.json: không có client Ad Library khác. Đường thay thế đã chạy: giao diện web + GraphQL của trang."),
         "status": "blocked",
         "why": ("Ứng dụng/người dùng chưa hoàn tất bước ủy quyền Ad Library API (xác thực danh tính tại facebook.com/ads/library/api) — cần người thật đăng nhập, trái luật 'không đăng nhập'. "
                 "Chưa thử app token từ khoá ứng dụng cũ ghi trong config vì ngoài khoá nhiệm vụ cho phép."),
         "error_verbatim": API_ERR},
        {"what": "Ngày dừng chính xác của ID US/CA/AU đã rời Library (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126)",
         "tried": "Trang ID trực tiếp x4 (+ đối chứng 1602665427992109 hiện bình thường), view ALL, 21 lượt lọc nước, cụm chính xác 'colora' US Active.",
         "status": "blocked",
         "why": "Library chỉ giữ Inactive khi có reach EU/UK: 20/20 Inactive có dữ liệu EU/UK, 19/19 ID không có đều Active. Sensor Tower/AppTweak bị cấm.",
         "error_verbatim": "Ad isn't in the Ad Library — The most common reason is that the ad hasn't received any impressions yet."},
        {"what": "Chi tiêu và hiển thị tuyệt đối",
         "tried": "Đọc spend, reach_estimate, impressions_with_index trong JSON của 51 ID; reach EU/UK trong chi tiết minh bạch.",
         "status": "blocked", "why": "Không công khai cho quảng cáo thương mại; nguồn thứ ba bị cấm theo luật dự án.", "error_verbatim": ""},
        {"what": "Đối tượng/reach của quảng cáo ngoài EU/UK (US, CA, AU, NZ: 19 ID)",
         "tried": "AdLibraryV3AdDetailsQuery x51 (200 OK, 51/51 có dữ liệu).", "status": "partial",
         "why": "Phần transparency_by_location chỉ có cho quảng cáo giao tới EU/UK (32/51).", "error_verbatim": ""},
        {"what": "Gợi ý nhà quảng cáo (typeahead) để dò Page khác tên Colora/Ume Labs/AF10",
         "tried": "2 lượt thăm dò gõ vào ô tìm; thay bằng cụm chính xác 'colora' (US Active, GB) và view theo page_id.",
         "status": "blocked", "why": "Input hiển thị đầu tiên bị vô hiệu cho tới khi chọn category; ô tìm thật là div. Chưa thử bấm div vì rủi ro giới hạn tốc độ và giá trị thấp.",
         "error_verbatim": "Locator.click: Timeout 8000ms exceeded ... locator resolved to <input disabled type=\"text\" placeholder=\"Choose an ad category\" ...> ... element is not enabled"},
        {"what": "Lời thoại/OCR chính xác cho bản địa hoá (DE, FR, ES, NL, FI, SV)",
         "tried": "scripts/meta_ads_creative_extract.py --market AUTO --fps 0.5 (OCR jpn+chi_tra+vie+eng, whisper small tự nhận ngôn ngữ) x12 video; xem bảng khung hình và phụ đề trực tiếp.",
         "status": "partial", "why": "OCR ra rác trên chữ Latin có dấu; whisper lỗi chính tả (ES 'Nunca una ella' vs phụ đề trên khung hình 'NUNCA UNA IA'; video chỉ có nhạc ra câu rác).", "error_verbatim": ""},
        {"what": "Danh sách ID đầy đủ của báo cáo 15/10 ('≥19 library_id, 16 Active')",
         "tried": "Dựng lại ngày 15/10 từ Library 03/11 (10 ID, 12 nếu cộng 2 ID vắng) và so với báo cáo 15/10.",
         "status": "partial", "why": "Danh sách ID 15/10 không còn trên máy; chênh ≥4 ID đã rời Library hoặc được đếm khác.", "error_verbatim": ""},
        {"what": "Liệt kê đủ kết quả từ khoá GB / Ume Labs / AF10",
         "tried": "Cuộn 45 vòng mỗi lần: nạp 320/3.100 (GB 'colora'), 488/2.300 (Ume Labs), 406/>50.000 (AF10).",
         "status": "partial", "why": "Trang nạp theo lô; từ khoá nhiễu (từ 'colora' tiếng Ý, AliExpress...).", "error_verbatim": ""},
    ],
    "headline": [
        "[T1/T2, đọc 03/11] Library liệt kê 51 quảng cáo dưới Page Colora (31 Active, 20 Inactive); 34 ID có hoạt động trong 13–31/10: 4 chạy xuyên cửa sổ (từ 01/10 và 08/10), 26 bắt đầu trong cửa sổ (6 trong số đó cũng dừng trong cửa sổ), 4 dừng trong cửa sổ; dựng lại theo ngày: 8 ID chạy ngày 13/10, đỉnh 24 ID ngày 30–31/10 (quan sát dựng lại, là chặn dưới vì ID US/CA/AU đã dừng rời thư viện).",
        "[T1] Ngày 30/10 (US) 9 video mới bắt đầu cùng lúc (21,7–50,1 s), mỗi video một góc: 'Alcohol marker colorist?', 'Borrow another colorist's eye', 'Your quiet hour to color', 'Color tonight, don't scroll', 'Not one page wasted', 'Too dark? Go back', 'Just coloring. Nothing to learn.', 'Be inspired by their colors', POV 'Finally, coloring without stress'; asset video tạo ≈30–31/10 [T2]; 02/11 (sau cửa sổ) 4 trong 9 creative cùng EN-A/EN-C chạy thêm ở GB và CA/AU.",
        "[T2/T1] Mở thêm nước trong cửa sổ: FR 15/10 (2 ID), ES/NL/FI/SE 19/10 (8 ID) bằng lồng tiếng + phụ đề bản địa hoá của hook EN-A và EN-B; DE+AT+CH chạy từ 01/10; IE+NZ 06–15/10 rồi dừng (2 ID dừng 15/10); GB/CA/AU: 2 ID bắt đầu 27/09 dừng 21–22/10, ID mới bắt đầu 21/10 (GB tách khỏi CA+AU).",
        "[T2] Minh bạch EU: 16/16 ID giao tới EU ghi payer 'AF10 S.R.L.' và beneficiary 'Didi Plums' (nhà quảng cáo tự khai, Meta không xác minh); đối tượng khai 'Women' 25–65 (24 ID) hoặc 18–65 (8 ID, bắt đầu ≤ 06/10); reach EU/UK tích luỹ cao nhất 76.020 (FR-B, từ 15/10), không phải chi tiêu.",
        "[T1] 3 hook EN (A 'Ever been scared to ruin a page you love?', B 'What if you could color anywhere?', C 'Practice copy number seven, eight...') dùng chung một thân ~40 s với claim 'More than 15,000 palettes made by other colorists' và 'A new page every day by a real artist. Never AI.'; 51/51 ID CTA 'Install now' → App Store id6755427681, không giá/ưu đãi/dùng thử, 0/51 nhãn AI của Meta.",
        "[T2] Ad Library API chính thức bị chặn (11/11 lệnh: code 10, subcode 2332002); 4 ID từng thấy Active ở 07/10–17/10 (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126) nay báo 'Ad isn't in the Ad Library', ngày dừng không đọc được.",
    ],
    "files_written": [
        AB + "\\items.csv", AB + "\\result.json", AB + "\\notes.md", AB + "\\ads_inventory.csv", AB + "\\creative_groups.csv", AB + "\\daily_active_count.csv",
        AB + "\\_raw\\api_01_gb_page.json ... api_11_au_page.json (11 phản hồi lỗi API) + graph_quota.json",
        AB + "\\_scripts\\*.py (25 tệp: collect_adlib.py, collect_details_fetch.py, graph_ads_archive.py, download_creatives.py, run_extract.py, make_sheets.py, model.py, build_*.py...)",
        SCR_ABS + "\\mp4 (51 mp4, 26 duy nhất), \\img, \\extract\\<sha16>\\manifest.json + frames (26 video), \\sheets (bảng khung hình đã xem), \\raw (DOM, GraphQL, ảnh chụp trang, chi tiết minh bạch; có link ký tên)",
    ],
    "profile_deltas": [
        {"what": "Số quảng cáo Meta liệt kê dưới Page Colora (Ad Library)", "baseline": "15/10: ~23 kết quả, thấy 19 ID (≥19, 16 Active, nhiều nước); 17/10: ~3 kết quả ở view US",
         "now": "03/11: ~51 kết quả ở view ALL (31 Active, 20 Inactive); US ~13 (12 Active); 34 ID có hoạt động trong 13–31/10",
         "source": "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all&view_all_page_id=1292076903990306", "tier": "T2"},
        {"what": "Số file creative (video) khác nhau", "baseline": "15/10: một thân ~46 s + 5 hook (báo cáo 15/10)",
         "now": "03/11: 26 file video khác nhau (24 có hoạt động trong cửa sổ): 3 hook EN dùng chung thân + 12 bản địa hoá + 9 creative mới 30/10 + 2 của tháng 9",
         "source": AB + "\\creative_groups.csv", "tier": "T1"},
        {"what": "Nước có quảng cáo Meta", "baseline": "15/10: GB/CA/AU/US/DE/IE",
         "now": "03/11: US, GB, CA, AU, NZ, IE, DE, AT, CH, FR, ES, NL, SE, FI (14 nước); mới so với 15/10: FR (15/10), ES/NL/FI/SE (19/10), NZ (cùng IE), AT/CH (cùng DE)",
         "source": AB + "\\ads_inventory.csv", "tier": "T2"},
        {"what": "Quan hệ pháp nhân Didi Plums với AF10 S.r.l.", "baseline": "17/10: chưa xác nhận",
         "now": "03/11: minh bạch EU ghi payer 'AF10 S.R.L.' và beneficiary 'Didi Plums' cho 16/16 ID giao tới EU (nhà quảng cáo tự khai, Meta không xác minh)",
         "source": SCR_ABS + "\\raw\\adetails_all\\detail_1386649530117990.json", "tier": "T2"},
        {"what": "Tên Didi trong quảng cáo", "baseline": "15/10: tên Didi bị gỡ (0/19 ID)",
         "now": "03/11: 0/51 ID có tên Didi trong chữ chính/tiêu đề/lời thoại/chữ trên màn hình, branded_content null 51/51 (chỉ có trong khai beneficiary EU)",
         "source": AB + "\\notes.md", "tier": "T1"},
        {"what": "Đích quảng cáo", "baseline": "17/10: App Store (3/3 ID US)",
         "now": "03/11: 51/51 ID App Store (http://itunes.apple.com/app/id6755427681), 0 Google Play",
         "source": AB + "\\ads_inventory.csv", "tier": "T2"},
        {"what": "Người theo dõi IG @colora_app (số do Ad Library page_info trả)", "baseline": "614 (17/10)", "now": "1.008–1.009 (03/11)",
         "source": SCR_ABS + "\\raw\\adetails_all\\detail_1386649530117990.json", "tier": "T2"},
        {"what": "Lượt thích Facebook Page Colora (page_info)", "baseline": "chưa có số trước đó", "now": "9 (03/11); loại Page 'App Page', chưa xác minh (NOT_VERIFIED)",
         "source": SCR_ABS + "\\raw\\adetails_all\\detail_1386649530117990.json", "tier": "T2"},
    ],
}

(OUT / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("result.json:", len(json.dumps(result, ensure_ascii=False)), "ký tự; items:", len(items))
