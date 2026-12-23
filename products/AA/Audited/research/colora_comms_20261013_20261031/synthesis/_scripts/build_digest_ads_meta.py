# -*- coding: utf-8 -*-
"""Dựng digest_ads_meta.json (kênh ads_meta, Colora 13-31/10/2026) từ: kết quả thu thập + kết quả kiểm chứng + số tính lại.

Chỉ ĐỌC dữ liệu có sẵn; phần văn bản do agent chốt viết tay bên dưới. Chạy:
    set PROJECT_CODE=AA & set PYTHONIOENCODING=utf-8 & python -I -X utf8 build_digest_ads_meta.py
Trước khi chạy: python -I -X utf8 recompute_ads_meta.py (tạo recompute_ads_meta_output.json).
"""
import csv
import datetime as dt
import json

ROOT = r"C:\QH\products\AA"
RES = ROOT + r"\Audited\research\colora_comms_20261013_20261031"
ADS = RES + r"\ads_meta"
SYN = RES + r"\synthesis"
OUT = SYN + r"\digest_ads_meta.json"

PAGE = "1292076903990306"
VIEW_ALL = ("https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all"
            "&view_all_page_id=" + PAGE)
ABOUT = VIEW_ALL + "&search_type=page"


def lib(i):
    return "https://www.facebook.com/ads/library/?id=" + i


with open(ADS + r"\ads_inventory.csv", encoding="utf-8-sig", newline="") as f:
    INV = {r["ad_id"]: r for r in csv.DictReader(f)}
R = json.load(open(SYN + r"\_scripts\recompute_ads_meta_output.json", encoding="utf-8"))


def ids_where(start=None, stop=None, group=None, creative_prefix=None):
    out = []
    for i, r in INV.items():
        if start and r["bat_dau_ngay_pt"] != start:
            continue
        if stop and r["dung_ngay_pt"] != stop:
            continue
        if group and r["nhom_dia_ly"] != group:
            continue
        if creative_prefix and not r["creative"].startswith(creative_prefix):
            continue
        out.append(i)
    return sorted(out)


# ---- các nhóm mã (suy từ ads_inventory.csv, không gõ tay)
DE = ids_where(start="2026-10-01")
US_08 = ids_where(start="2026-10-08")
IENZ_STOP_15 = ids_where(stop="2026-10-15")
FR = ids_where(start="2026-10-15")
US_16 = ids_where(start="2026-10-16")
LOC_19 = ids_where(start="2026-10-19")
START_21 = ids_where(start="2026-10-21")
STOP_21_OLD = ["1344453340912635"]
SHORT_21 = ["893087963793847", "1758074015483060"]
STOP_22 = ids_where(stop="2026-10-22")
STOP_27 = ids_where(stop="2026-10-27")
STOP_28 = ids_where(stop="2026-10-28")
N30 = ids_where(start="2026-10-30")
assert len(DE) == 2 and len(US_08) == 2 and len(IENZ_STOP_15) == 2 and len(FR) == 2 and len(US_16) == 1
assert len(LOC_19) == 8 and len(START_21) == 6 and STOP_22 == ["960443653766616"]
assert len(STOP_27) == 2 and len(STOP_28) == 2 and len(N30) == 9
assert sorted(i for i in ids_where(stop="2026-10-21")) == sorted(STOP_21_OLD + SHORT_21)


def A(ids):
    return ["adm-" + i for i in ids]


def AS(ids):
    return ["adm-" + i + "-stop" for i in ids]


def row(date, in_window, event, tier, refs, url, verification, key, actor="colora", related="yes"):
    return {"date_utc": date, "in_window": in_window, "actor": actor, "event": event, "tier": tier,
            "refs": refs, "url": url, "verification": verification, "colora_related": related,
            "same_event_key": key, "boundary_flag": False}


T = []
T.append(row(
    "2026-09-14", False,
    "Page Facebook “Colora” (ID 1292076903990306, loại App Page) được tạo: tab About của Ad Library (mở xem 03/11 10:33Z) ghi “Page created on 14 Sep 2026” và “AF10 S.R.L. is responsible for this Page” (MILANO, Lombardia, Italy); quảng cáo đầu tiên của Page bắt đầu 18/09.",
    "T1", ["v-01"], ABOUT, "missed-by-collector", "colora-2026-09-14-fbpage-created"))
T.append(row(
    "2026-10-01", False,
    "Mốc neo (chạy xuyên cửa sổ): 2 mã DE+AT+CH bắt đầu chạy (DE-A “Angst, eine Seite zu ruinieren, die du liebst?”, DE-B “Was wäre, wenn du überall ausmalen könntest?”), còn Active 03/11; EU reach tích luỹ đọc lại 03/11 10:26Z: 25.828 (DE-A) và 43.779 (DE-B).",
    "T1", A(DE), VIEW_ALL, "corrected", "colora-2026-10-01-ads-start-dach"))
T.append(row(
    "2026-10-08", False,
    "Mốc neo (chạy xuyên cửa sổ): 2 mã US bắt đầu chạy (EN-A “Ever been scared to ruin a page you love?” và EN-C “Practice copy number seven, eight, and still too scared to touch the real one.”), còn Active 03/11; Library không có số reach cho mã ngoài EU/UK.",
    "T1", A(US_08), VIEW_ALL, "confirmed", "colora-2026-10-08-ads-start-us"))
T.append(row(
    "2026-10-15", True,
    "Dừng 2 mã IE+NZ (EN-A và EN-B, bắt đầu 10/10, đối tượng khai Women 25–65, EU reach tích luỹ 2.268 và 2.738); Library ghi ngày dừng 15/10 (PT).",
    "T2", AS(IENZ_STOP_15), VIEW_ALL, "confirmed", "colora-2026-10-15-ads-stop-ie-nz"))
T.append(row(
    "2026-10-15", True,
    "Bắt đầu 2 mã tại FR: FR-A “Peur de gâcher une page que vous adorez ?” và FR-B “Et si vous pouviez colorier partout ? Sans livre, sans feutres,” (lồng tiếng + phụ đề của hook EN-A/EN-B trên cùng cảnh quay); còn Active 03/11, EU reach tích luỹ 17.330 và 76.050 (FR-B cao nhất trong 32 mã có số liệu EU/UK).",
    "T1", A(FR), VIEW_ALL, "corrected", "colora-2026-10-15-ads-start-fr"))
T.append(row(
    "2026-10-15", True,
    "Ngày quan sát của báo cáo 17/10: 4–6 mã Active ngày 15/10 (16 Active theo báo cáo; dựng lại từ Library 03/11 được 10, hoặc 12 nếu 2 mã FR bắt đầu đúng 15/10 đã có trong bản đọc) không còn trong Library, gồm hook D “Ever printed the same page 10 times just to get one right?” (1 mã) và hook E “Be honest, have you ever bought the same coloring book twice because you're too scared to ruin the first one?” (2 mã), bắt đầu 08–12/10; ngày dừng không đọc được.",
    "T3", ["v-03", "v-04", "v-05"], "products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md",
    "missed-by-collector", "colora-2026-10-15-ads-gone-hooks-d-e"))
T.append(row(
    "2026-10-15", True,
    "Đặc điểm creative (không phải sự kiện có ngày riêng; ngày = ngày bắt đầu sớm nhất trong cửa sổ của mã mang creative này, EN-A/EN-C đã chạy từ trước): màn hình chủ app thoáng qua (~1–2 s trước thẻ cuối) trong ≥18/26 video hiện “Didi Plums” dưới từng trang tranh/bìa sách và trang/bìa theo mùa (“Trick or Treat”, “Hanging the Wreath”, “FALL CUTIES”, “FLUFFY HYGGE”, “SPOOKY DAYS”); thanh trạng thái iPad ghi “Sun 20 Sep”.",
    "T1", ["v-02"], lib("1465829648745290"), "missed-by-collector", "colora-2026-10-15-ads-creative-app-ui-didi-seasonal"))
T.append(row(
    "2026-10-15", True,
    "Đặc điểm creative (cùng cơ sở ngày như dòng trên): thẻ cuối là ảnh chụp trang getcolora.com (“Get Colora updates by email” / “Notify Me”) với huy hiệu App Store + Google Play ở 20/26 file, chỉ App Store ở 4/26 (EN-B, EN-C, DE-A, DE-B), không có thẻ cuối ở 2 file tháng 9; nút bấm của quảng cáo vẫn là “Install now” → App Store ở 51/51 mã.",
    "T1", ["v-06"], lib("1465829648745290"), "missed-by-collector", "colora-2026-10-15-ads-creative-endcard"))
T.append(row(
    "2026-10-16", True,
    "Bắt đầu thêm 1 mã US dùng lại EN-A (“Ever been scared to ruin a page you love?”), mã EN-A thứ hai tại US; còn Active 03/11.",
    "T1", A(US_16), lib(US_16[0]), "confirmed", "colora-2026-10-16-ads-start-us"))
T.append(row(
    "2026-10-17", True,
    "2 mã US (1077907595137622 bắt đầu 07/10; 2853345585065605 bắt đầu 08/10; headline “The calm kind of creative”) còn Active theo bản ghi 17/10 của đợt trước, nhưng 03/11 trang ID báo “Ad isn't in the Ad Library”; ngày dừng thật không đọc được (khoảng 17/10–03/11).",
    "T2", ["adm-1077907595137622-lastseen", "adm-2853345585065605-lastseen"], lib("1077907595137622"),
    "confirmed", "colora-2026-10-17-ads-lastseen-us"))
T.append(row(
    "2026-10-19", True,
    "Bắt đầu 8 mã bản địa hoá, 2 mã mỗi nước ES, NL, SE, FI (lồng tiếng + phụ đề của EN-A/EN-B: “¿Miedo a estropear esa página que adoras?”, “Ook bang dat je een mooie pagina verpest?”, “Rädd att förstöra en sida du älskar.”, “Pelkäätkö pilata lempisivusi?” và các bản “¿Colorear donde quieras?”, “Wat als je overal kon kleuren?”, “Tänk att färglägga var som helst!”, “Entä jos värität missä vain?”); ES dừng 27/10, SE dừng 28/10, NL còn Active, FI dừng 02–03/11.",
    "T1", A(LOC_19), VIEW_ALL, "corrected", "colora-2026-10-19-ads-start-es-nl-se-fi"))
T.append(row(
    "2026-10-21", True,
    "Bắt đầu 6 mã tiếng Anh: GB ×4 (EN-A ×2, EN-B ×2; đối tượng khai Women 25–65) và CA+AU ×2 (EN-A, EN-B), thay cho cặp mã GB+CA+AU bắt đầu 27/09.",
    "T1", A(START_21), VIEW_ALL, "corrected", "colora-2026-10-21-ads-start-gb-ca-au"))
T.append(row(
    "2026-10-21", True,
    "Dừng mã GB+CA+AU EN-A (1344453340912635; bắt đầu 27/09; đối tượng khai Women 18–65; UK reach tích luỹ 39.938).",
    "T2", AS(STOP_21_OLD), lib("1344453340912635"), "confirmed", "colora-2026-10-21-ads-stop-gb-ca-au-enA"))
T.append(row(
    "2026-10-21", True,
    "2 mã GB bắt đầu và dừng cùng ngày 21/10 (EN-A 893087963793847 và EN-B 1758074015483060): tổng thời gian chạy theo Library ≈43,8 và ≈43,4 phút, UK reach tích luỹ 169 và 92.",
    "T2", AS(SHORT_21), lib("893087963793847"), "confirmed", "colora-2026-10-21-ads-stop-gb-shortlived"))
T.append(row(
    "2026-10-22", True,
    "Dừng mã GB+CA+AU EN-B (960443653766616; bắt đầu 27/09; đối tượng khai Women 18–65; UK reach tích luỹ 18.067).",
    "T2", AS(STOP_22), lib("960443653766616"), "confirmed", "colora-2026-10-22-ads-stop-gb-ca-au-enB"))
T.append(row(
    "2026-10-27", True,
    "Dừng 2 mã ES (ES-A, ES-B; bắt đầu 19/10; EU reach tích luỹ 12.544 và 25.385).",
    "T2", AS(STOP_27), VIEW_ALL, "confirmed", "colora-2026-10-27-ads-stop-es"))
T.append(row(
    "2026-10-28", True,
    "Dừng 2 mã SE (SV-A, SV-B; bắt đầu 19/10; EU reach tích luỹ 5.730 và 13.338).",
    "T2", AS(STOP_28), VIEW_ALL, "corrected", "colora-2026-10-28-ads-stop-se"))
T.append(row(
    "2026-10-30", True,
    "Bắt đầu cùng lúc 9 mã US = 9 video mới (21,7–50,1 s), mỗi video một góc và một cặp primary text + headline riêng: EN-N1 “Made for marker colorists”, EN-N2 “Be inspired by their colors”, EN-N3 “Your quiet hour to color”, EN-N4 “Color tonight, don't scroll”, EN-N5 “Just coloring. Nothing to learn.”, EN-N6 “Borrow another colorist's eye”, EN-N7 “Not one page wasted”, EN-N8 “Too dark? Go back”, EN-N9 “Finally, coloring without stress”; còn Active 03/11.",
    "T1", A(N30), VIEW_ALL, "confirmed", "colora-2026-10-30-ads-start-us-n1-n9"))

# ---------------------------------------------------------------- phát hiện
F = []
F.append({
    "claim": "Page “Colora” có 51 mã quảng cáo trong Library đọc 03/11 (31 Active, 20 Inactive); 34 mã có hoạt động trong 13–31/10 (4 chạy xuyên cửa sổ, 26 bắt đầu mới, 4 bắt đầu trước và dừng trong cửa sổ; 10 mã dừng trong cửa sổ). Số mã đang chạy mỗi ngày dựng lại tăng từ 8 (13/10) lên 24 (30–31/10) nhưng chỉ là chặn dưới.",
    "evidence": "View ALL đọc 03/11 07:36Z và 10:01Z: 51/51 mã khớp tiêu đề “~51 results”; agent chốt chạy lại phân loại và chuỗi theo ngày từ ads_inventory.csv: 0 sai lệch so với bảng collector. Báo cáo 17/10 ghi 16 mã Active ngày 15/10, dựng lại từ Library 03/11 chỉ có 10 (8 mã còn + 2 mã US thấy ngày 17/10) nên thiếu 4–6 mã đã rời Library (4 nếu 2 mã FR bắt đầu đúng 15/10 đã có trong bản đọc 15/10, 6 nếu chưa).",
    "tier": "T1 (số mã đọc trên trang) · T4 (chuỗi theo ngày là dựng lại)",
    "confidence": "cao cho 51/31/20 và 34/26/10; thấp-trung bình cho chuỗi 8 → 24 (chặn dưới, không phải chi tiêu)",
    "alternative_explanations": "Số mã ≠ số creative (24 file video cho 34 mã; EN-A dùng ở 9 mã) ≠ chi tiêu: Meta tách mã theo nước/nhóm đặt quảng cáo nên một creative nhân nhiều mã; đỉnh 24 mã ngày 30–31/10 chủ yếu do 9 mã US mới là 9 creative khác nhau; mã US/CA/AU đã dừng bị Library xoá nên đỉnh thật có thể cao hơn.",
    "data_needed": "Chi tiêu và lượt hiển thị theo mã (không công khai; Library chỉ có reach EU/UK); ảnh chụp Library định kỳ trước khi mã dừng; cổng dữ liệu chính thức Ad Library (đang chặn vì cần xác thực danh tính người thật).",
    "refs": ["adm-1386649530117990", "adm-1465829648745290", "adm-1321596146682699", "v-05"]})
F.append({
    "claim": "Ngày 30/10 (PT) Colora bắt đầu cùng lúc 9 video mới ở US (21,7–36,0 s cho 8 video, 50,1 s cho 1 video POV), mỗi video một góc thông điệp và một cặp primary text + headline riêng (22 mã tiếng Anh cũ trong Library dùng chung một cặp); cảnh quay phần lớn dùng lại trang gấu–mật ong của lô trước. Ngày 02/11 (sau cửa sổ) 4 trong 9 creative (N1, N3, N6, N7) cùng EN-A và EN-C xuất hiện thêm ở GB và CA+AU (11 mã, chỉ Facebook + Instagram).",
    "evidence": "Agent chốt đã mở xem bảng khung hình đầy đủ của 9/9 video: chữ phủ và lời thoại khớp text_seen; primary text và headline đọc từ Library (T2); tuổi asset ≈3 ngày lúc đọc nên file tạo ≈30–31/10 (ước tính từ tham số liên kết video, T2). Khớp tự động khung 1 fps: 196/284 khung (69,0%) của 9 video mới trùng (tương quan ≥0,90) với khung của EN-A/EN-B/EN-C; EN-N4 chỉ 1/29 với 3 video đó nhưng 27/29 với video tháng 9 (trang mèo trên chồng chăn); gộp 224/284 (78,9%). Số mã 02/11 tính lại từ ads_inventory.csv: GB 6 + CA+AU 5.",
    "tier": "T1",
    "confidence": "cao cho sự kiện và nội dung; thấp cho ý đồ (T4)",
    "alternative_explanations": "(T4) thử nhiều góc cùng lúc để chọn góc tốt; dựng bộ nội dung riêng cho nhóm tô marker cồn; tận dụng cảnh quay sẵn có để giảm chi phí sản xuất; chuẩn bị nhân sang nước khác (đã xảy ra 02/11 với 4/9 creative).",
    "data_needed": "Trạng thái Active/Inactive và ngày dừng của 20 mã (9 mã 30/10 + 11 mã 02/11) ở các lần chụp Library sau 03/11; hiệu quả theo mã (không công khai).",
    "refs": A(N30)})
F.append({
    "claim": "Trong cửa sổ Colora mở thêm 5 nước (FR 15/10; ES, NL, FI, SE 19/10) bằng bản lồng tiếng + phụ đề của hai hook EN-A/EN-B trên cùng cảnh quay, và từ 21/10 chạy GB tách khỏi CA+AU (4 mã GB mới + 2 mã CA+AU, thay cặp mã GB+CA+AU bắt đầu 27/09 dừng 21–22/10). Library liệt kê 14 nước, so với 6 nước ở bản đọc 15/10; NZ (06/10), AT và CH (01/10) đã chạy trước cửa sổ, chỉ chưa được liệt kê ở bản đọc 15/10.",
    "evidence": "Agent chốt đã mở xem 12/12 video bản địa hoá (phụ đề đúng ngôn ngữ trên cùng cảnh gấu–mật ong) và tính lại nhóm nước + ngày bắt đầu đầu tiên từ ads_inventory.csv. EU reach tích luỹ (03/11): FR-B 76.050 (cao nhất trong 32 mã có số liệu), ES-B 25.385, NL-B 19.339; cộng thô 14 mã EU/UK bắt đầu trong cửa sổ = 223.785 (không khử trùng người xem).",
    "tier": "T1 (nội dung, ngày bắt đầu) · T2 (reach tích luỹ)",
    "confidence": "cao cho nước/ngày/nội dung; reach chỉ là số tích luỹ tại giờ đọc",
    "alternative_explanations": "Library liệt kê nước mã được giao tới, không phải nơi tiêu tiền; thứ tự mở nước ≠ ưu tiên thị trường; ES và SE dừng 27–28/10 trong khi NL, FR còn Active, FI dừng 02–03/11 (lý do không công khai); (T4) thử bản dịch ở nhiều thị trường rồi giữ thị trường tốt.",
    "data_needed": "Lượt đánh giá/xếp hạng App Store theo storefront FR, ES, NL, SE, FI trước và sau 15/10, 19/10 (kênh ios); chi tiêu theo nước (không công khai).",
    "refs": A(FR) + A(LOC_19) + A(START_21)})
F.append({
    "claim": "15/15 file video cũ (EN-A, EN-B, EN-C và 12 bản địa hoá) dùng chung một thân ≈40 s với các claim “More than 15,000 palettes made by other colorists”, “A new page every day by a real artist. Never AI.” và “No layers, no complicated menus, nothing to set up”; 22 mã tiếng Anh cũ trong Library (kể cả 4 mã tháng 9) chung một primary text và headline “The calm kind of creative”. 9 video mới 30/10 không có “Never AI” và con số 15,000 (0/9): chuyển sang “thousands of palettes” (4/9), “real artist” (3/9) và tính năng hoàn tác “One tap, and it's gone” (2/9: N7, N8).",
    "evidence": "Agent chốt quét lời thoại + chữ nhận dạng ký tự của 26 bản trích: never AI (và bản dịch) 15/15 so với 0/9; 15,000 15/15 so với 0/9; real artist 15/15 so với 3/9; đã mở xem khung “NEVER AI”, “JAMAIS UNE IA”, “NUNCA UNA IA”, “NOOIT DOOR AI”, “ALDRIG AV AI”, “MORE THAN 15,000 PALETTES”; 9 primary text lô mới (đọc từ Library) không chứa “AI”.",
    "tier": "T1",
    "confidence": "cao cho 15/15 (hook + lời thoại + phụ đề); trung bình cho 0/9 (quét lời thoại, chữ 1 khung/giây và primary text; chưa xem từng giây; EN-N1 không có lời thoại, chữ phủ đã đọc hết)",
    "alternative_explanations": "Video ngắn hơn (22–36 s) nên bỏ claim vì thời lượng; claim “Never AI” có thể chuyển sang nơi khác (trang store, bài organic); hoặc bỏ có chủ đích. Không kết luận “Colora bỏ lập trường Never AI”.",
    "data_needed": "Lô mã tiếp theo sau 03/11 (xem claim có quay lại không); xem từng giây 9 video lô 30/10 để loại trừ chữ phủ thoáng qua.",
    "refs": A(N30) + A(["1344453340912635", "1465829648745290"])})
F.append({
    "claim": "Chữ chính, tiêu đề và lời thoại của quảng cáo không nhắc Didi hay mùa lễ (0/51 chữ, 0/26 lời thoại), nhưng giao diện app thoáng qua (~1–2 s, ≥18/26 video; thanh trạng thái iPad ghi “Sun 20 Sep”) hiện “Didi Plums” dưới từng trang tranh/bìa sách và các trang/bìa theo mùa (“Trick or Treat”, “Hanging the Wreath”, “FALL CUTIES”, “FLUFFY HYGGE”, “SPOOKY DAYS”); có cả trong lô 30/10 (EN-N3, EN-N6, EN-N9). Hai khẳng định vắng của collector (“không mùa lễ”, “không tên Didi trên màn hình”) bị bác.",
    "evidence": "Agent chốt mở xem khung màn hình chủ ở EN-A (45,5 s), EN-B (47,6 s), EN-N3 (20 s), EN-N6 (3,4 s, tự trích khung), EN-N9 (48 s; thanh trạng thái “Sun 20 Sep”); so khớp mẫu tự động của verifier: 16/26 video tương quan 0,81–0,99 (home_screen_hits.csv). Quét 26 bản trích của collector: 0 khớp “didi/season” (chữ nhỏ ngoài tầm nhận dạng ký tự), đúng như collector báo — đó là giới hạn công cụ, không phải bằng chứng vắng.",
    "tier": "T1",
    "confidence": "cao",
    "alternative_explanations": "Footage dùng lại từ một buổi quay 20/09 nên màn hình chủ lộ ngẫu nhiên; không chứng minh Colora cố ý nhắc Didi hay Halloween trong quảng cáo; (T4) cũng có thể là tín hiệu nhận diện tác giả cho người đã biết Didi.",
    "data_needed": "Xem từng giây 7 video chưa khớp mẫu (EN-N1, N2, N4, N5, N7, N8 và 2 file tháng 9) để biết số tuyệt đối thay cho “≥18/26”.",
    "refs": ["v-02", "adm-3111573325719270", "adm-1394631510402879", "adm-1775536696890928", "adm-1321596146682699"]})
F.append({
    "claim": "Page “Colora” tạo ngày 14/09/2026, do tổ chức “AF10 S.R.L.” (Milano, Italy) chịu trách nhiệm, 9 lượt theo dõi Facebook; 16/16 mã giao tới EU ghi payer “AF10 S.R.L.” và beneficiary “Didi Plums” (do nhà quảng cáo tự khai; Page “Colora” ở trạng thái chưa xác minh — NOT_VERIFIED trong dữ liệu Library). Quan hệ pháp nhân/hợp đồng giữa Didi Plums và AF10 S.R.L. vẫn chưa xác nhận.",
    "evidence": "Tab About của Page đã mở xem (T1: ảnh about.png); 16 chi tiết minh bạch EU đọc từ Library (T2: payer_beneficiary_data); giao diện “Ad details” của FR-B hiển thị “Advertiser: Didi Plums / Payer: AF10 S.R.L.” theo verifier (không có ảnh lưu). Page “Didi Plums Coloring” (388920220967179, tạo 24/07/2024) không liệt kê tổ chức quản lý; cả hai Page đều “người quản lý gồm Italy (2)” nhưng không chứng minh cùng người.",
    "tier": "T1 (Page About) · T2 (payer/beneficiary tự khai) · T4 (quan hệ Didi–AF10)",
    "confidence": "cao cho việc AF10 S.R.L. quản lý Page và là payer; thấp cho quan hệ Didi–AF10",
    "alternative_explanations": "Didi Plums được khai làm beneficiary vì có thỏa thuận hợp tác/chia sẻ doanh thu; hoặc chỉ là nhãn thương hiệu khai cho đủ trường; hoặc AF10 là công ty vận hành thay Didi. Trùng quốc gia người quản lý (Italy) không phải bằng chứng.",
    "data_needed": "Hồ sơ doanh nghiệp AF10 S.R.L. (người đại diện, cổ đông) ở Registro delle Imprese Milano; điều khoản hợp tác Didi–Colora (không công khai).",
    "refs": ["v-01"] + A(FR)})
F.append({
    "claim": "Trên 32 mã có số liệu EU/UK, reach tích luỹ phân theo giới/tuổi do Library công bố: nữ 96,1%, nam 3,2%, chưa rõ 0,7%; 25–34 tuổi 67,0%, 35–44 tuổi 18,5%, 18–24 tuổi 8,8%. Ở 24 mã khai Women 25–65: 25–34 chiếm 73,6%, 35–44 chiếm 20,4%; ở 8 mã khai Women 18–65 (bắt đầu 18/09–06/10): nhóm 18–24 chiếm 41,5% reach. Từ 21/10 cả 4 mã GB mới khai 25–65, thay hai mã GB 18–65 bắt đầu 27/09 (dừng 21–22/10).",
    "evidence": "Tính lại từ chi tiết minh bạch EU/UK của 32 mã (tổng 380.502 trong bảng giới/tuổi, so với 380.168 mã báo): số đọc của collector 03/11 07:3x–08:4xZ; phân bố khớp phần khai Women + khung tuổi; 2 mã GB 18–65 (27/09) có 18–24 = 40,6% reach; 4 mã GB 25–65 (21/10) có 25–34 = 69,6%, 35–44 = 24,1%.",
    "tier": "T2",
    "confidence": "cao cho các số do Library báo (chỉ EU/UK); không suy ra “nhắm ai/vì sao” (T4)",
    "alternative_explanations": "Phân bố phản ánh cả thiết lập đối tượng (Women, 25–65) lẫn cách hệ thống phân phối; 3% nam là phân loại của hệ thống; reach là tài khoản duy nhất, không phải chi tiêu hay cài đặt; (T4) việc thay 18–65 bằng 25–65 phù hợp với giả thuyết thu hẹp tệp sau khi thấy 18–24 chiếm ~41% reach, nhưng DE (01/10) đã 25–65 ngay từ đầu nên không phải quy luật theo ngày.",
    "data_needed": "Cơ cấu tương tự cho US, CA, AU (Library không công khai cho mã ngoài EU/UK).",
    "refs": A(FR) + A(LOC_19) + A(START_21) + A(["1344453340912635", "960443653766616"])})
F.append({
    "claim": "Số liệu của kênh này là chặn dưới: Library chỉ giữ mã đã dừng khi có reach EU/UK (20/20 mã Inactive có; 19/19 mã không có đều Active), nên mã US/CA/AU đã dừng biến mất — ít nhất 4 mã từng thấy ở 07/10–17/10 và 4–6 mã Active ngày 15/10 (gồm hook D, E) không còn; không có chi tiêu (spend null 51/51); cổng dữ liệu chính thức bị chặn (11/11 lệnh lỗi).",
    "evidence": "Tính lại từ ads_inventory.csv: 20 Inactive đều có reach EU/UK; 19 mã không có reach = US 12 + CA+AU 7, đều Active; trang ID của 1077907595137622 và 2853345585065605 báo “Ad isn't in the Ad Library” ở 3 biến thể nước (US, ALL, CA; verifier), 970171499463005 và 2179927342568126 báo như vậy ở 1 lượt (collector); bản lưu Wayback 0 bản.",
    "tier": "T2",
    "confidence": "cao",
    "alternative_explanations": "Các mã vắng cũng có thể bị gỡ do vi phạm chính sách/xoá bởi nhà quảng cáo; nhưng đặc tính “chỉ giữ mã Inactive có reach EU/UK” khớp 20/20 mã Inactive và 19/19 mã không có reach (đều Active) nên là giải thích đơn giản nhất.",
    "data_needed": "Ngày dừng và chi tiêu theo mã: cổng ads_archive (cần xác thực danh tính người thật, hiện chặn) hoặc ảnh chụp Library định kỳ trước khi mã dừng.",
    "refs": ["adm-1077907595137622-lastseen", "adm-2853345585065605-lastseen", "v-03", "v-04", "v-05"]})

# ---------------------------------------------------------------- so với 15–17/10
V = [
    {"what": "Số mã quảng cáo dưới Page Colora trong Library",
     "before": "15/10: thấy 19 mã (≈23 kết quả, 16 Active); 17/10 view US: ≈3 kết quả",
     "now": "03/11: 51 mã (31 Active, 20 Inactive); US 13 (12 Active); 35 mã bắt đầu sau 15/10 (26 trong cửa sổ + 11 ngày 02/11); 4–6 mã của 15/10 không còn",
     "tier": "T2", "note": "MỚI (tăng) nhưng khác cách đếm và Library xoá mã ngoài EU/UK đã dừng nên chỉ so định tính."},
    {"what": "Creative (file video)",
     "before": "15/10: một thân ≈46 s + 5 hook (A–E), 100% video, 0 ảnh tĩnh",
     "now": "26 file (24 có hoạt động trong cửa sổ): 3 hook EN (A/B/C) + 12 bản địa hoá + 9 video mới 30/10 (+2 file tháng 9); hook D, E không còn trong Library",
     "tier": "T1 (file còn) · T3 (hook D, E)", "note": "MỚI (12 bản địa hoá + 9 video 30/10) · DỪNG (hook D, E: ngày dừng không đọc được)."},
    {"what": "Thân video và claim cốt lõi",
     "before": "“Ever been scared to ruin a page you love?”, “a screen isn't paper”, “A new page every day by a real artist. Never AI.”",
     "now": "Giữ nguyên ở 15/15 file cũ; 0/9 video 30/10 có “Never AI” hoặc “15,000”",
     "tier": "T1", "note": "LẶP LẠI (file cũ) · THAY (lô mới)."},
    {"what": "Nước có quảng cáo",
     "before": "15/10: GB, CA, AU, US, DE, IE (6 nước)",
     "now": "14 nước (thêm FR, ES, NL, FI, SE trong cửa sổ; NZ, AT, CH đã chạy từ 06/10 và 01/10 nhưng chưa được liệt kê ở 15/10)",
     "tier": "T2", "note": "MỚI (5 nước bắt đầu trong cửa sổ)."},
    {"what": "Đích quảng cáo",
     "before": "17/10: App Store (3/3 mã US)",
     "now": "51/51 mã “Install now” → App Store; thẻ cuối 20/26 file có thêm huy hiệu Google Play",
     "tier": "T2 (đích) · T1 (thẻ cuối)", "note": "LẶP LẠI (đích); chi tiết thẻ cuối MỚI."},
    {"what": "Tên Didi trong quảng cáo",
     "before": "15/10: tên Didi bị gỡ (0/19 mã)",
     "now": "0/51 mã nhắc Didi trong chữ chính/tiêu đề, 0/26 lời thoại; nhưng “Didi Plums” hiện trên giao diện app ở ≥18/26 video",
     "tier": "T1", "note": "LẶP LẠI (lớp chữ/lời) · MỚI (lớp giao diện app, collector đã bỏ sót)."},
    {"what": "Người trả tiền / pháp nhân",
     "before": "17/10: quan hệ Didi – AF10 S.r.l. chưa xác nhận",
     "now": "EU 16/16 mã: payer AF10 S.R.L. / beneficiary Didi Plums (tự khai); Page Colora tạo 14/09 do AF10 S.R.L. quản lý",
     "tier": "T1/T2", "note": "MỚI (bằng chứng); quan hệ Didi–AF10 vẫn chưa xác nhận."},
    {"what": "Đối tượng và người xem thực tế (EU/UK)",
     "before": "Chưa có (Library không có đối tượng cho mã US)",
     "now": "32 mã: Women 25–65 (24) hoặc 18–65 (8); reach thực 96,1% nữ, 25–34 chiếm 67,0%",
     "tier": "T2", "note": "MỚI."},
    {"what": "Người theo dõi IG @colora_app (số do Library báo)",
     "before": "614 (17/10)",
     "now": "1.009 (03/11; Graph của kênh ig: 1.007): +395 (+64,3%)",
     "tier": "T2", "note": "MỚI nhưng chỉ là tương quan: trùng giai đoạn quảng cáo mở rộng và một reel IG ngày 21/10; chưa tách được nguyên nhân."},
    {"what": "Mã đã dừng",
     "before": "Trước 13/10: 4 mã tháng 9 và cặp IE+NZ 06→11/10 đã dừng",
     "now": "Trong cửa sổ dừng thêm 10 mã (15/10 ×2, 21/10 ×3, 22/10 ×1, 27/10 ×2, 28/10 ×2) + 2 mã US thấy 17/10 không còn trong Library",
     "tier": "T2", "note": "DỪNG (ngày dừng là ngày cuối Library ghi, độ phân giải ngày, múi giờ PT)."},
]

# ---------------------------------------------------------------- vắng mặt đã kiểm chứng (chỉ holds = true)
AB = [
    {"claim": "Không thấy quảng cáo Colora dưới IT, ZA, SG, PH, IN, AE, NO, DK (kiểm thêm BE, PL, JP, BR, MX) trong cửa sổ",
     "proof": "Mỗi nước 1 lượt mở view-all theo page_id (collector 03/11 08:12–08:20Z; verifier chạy lại 10:03–10:09Z, thêm 13 lượt 10:35–10:40Z; agent chốt mở xem trang Italy: “No ads match your search criteria”) trong khi cùng phiên US trả ≈13, GB 16, CA 13, AU 13, NZ 4, IE 4, DE/AT/CH/FR/ES/NL/SE/FI 2 mỗi nước; tập cha view ALL = 51 mã và 51/51 đã gán nước; mã mới nhất trong ALL bắt đầu 02/11. Có thể bỏ sót: ngoài EU/UK Library chỉ hiện quảng cáo đang Active (ZA, SG, PH, IN, AE, NO, JP, BR, MX không loại trừ quảng cáo đã dừng); IT, DK, BE, PL (EU, giữ 1 năm) chắc hơn; chỉ tra theo Page Colora; quảng cáo mới có thể hiện sau ≤24 giờ."},
    {"claim": "Không thấy quảng cáo dẫn tới Google Play hoặc trang web thay vì App Store",
     "proof": "Đọc lại 51/51 mã (10:01Z): link http://itunes.apple.com/app/id6755427681, nút “Install now” (INSTALL_MOBILE_APP), chú thích “itunes.apple.com” (49 VIDEO + 2 DCO); mã mới nhất bắt đầu 02/11. Lưu ý: huy hiệu Google Play có ở thẻ cuối của 20/26 file (agent chốt mở xem bảng 26/26) nhưng không phải nút bấm. Bỏ sót: ≥8 mã đã rời Library không kiểm được."},
    {"claim": "Không thấy giá, giảm giá, ưu đãi hay dùng thử miễn phí trong chữ quảng cáo, lời thoại và chữ trên màn hình",
     "proof": "Quét 16 bản chữ chính + 16 tiêu đề (7 ngôn ngữ, 51 quảng cáo; 2 khớp giả “pris” trong “prisas”), 26 bản lời thoại và chữ nhận dạng ký tự của 26 video (agent chốt quét lại: 1 khớp giả “€3” là nhiễu ở EN-N9 giây 46, khung 45 s agent chốt đã xem không có giá); mã mới nhất bắt đầu 02/11. Bỏ sót: lời thoại ngoài tiếng Anh có lỗi chính tả, nhận dạng ký tự không đọc chữ nhỏ; nhãn giao diện app “Free pages”, “Premium”, “Owned” có trong khung hình nhưng không phải ưu đãi."},
    {"claim": "Không thấy quảng cáo từ Page khác (creator, đối tác, Ume Labs, AF10) dẫn tới Colora",
     "proof": "Cụm chính xác “colora” Active ở US (≈350 kết quả, nạp 336: 12 thuộc Page Colora, 0 ngoài Page có link id6755427681/getcolora), GB (≈3.100, nạp 320: 0), CA (139/170), AU (160/170); verifier thêm 24 lượt tìm cụm hook/“Didi Plums”/“getcolora”/“Ume Labs”/“social app for color lovers”; “Ume Labs” (≈2.300, nạp 488) chỉ ra “Perfume Labs”, “AF10” (>50.000, nạp 406) không có Page AF10/Ume Labs, “getcolora” và “6755427681” 0 kết quả; mã mới nhất của Page bắt đầu 02/11. Bỏ sót: phần chưa nạp của GB/DE/FR/IE/Ume Labs/AF10; tìm theo chữ không theo link; gợi ý nhà quảng cáo chỉ trả 10 mục đầu."},
    {"claim": "Không có quảng cáo của Page “Didi Plums Coloring” (388920220967179) trong cửa sổ",
     "proof": "View-all của Page (ALL): ≈2 kết quả, cả 2 Inactive (29/08–07/09 và 06–09/09, link didiplums.com/digital, “Choose any 4 Didi Plums digital coloring books and pay for only 3”, không nhắc Colora); mới nhất kết thúc 09/09. Didi chỉ xuất hiện như đối tác trong quảng cáo của Ohuhuart (28/09–03/10) và Hachette (12/2025–01/2026), đều ngoài cửa sổ. Bỏ sót: ngoài EU/UK Library chỉ hiện quảng cáo đang Active."},
    {"claim": "Không có nhãn “AI-generated” của Meta cho quảng cáo Colora",
     "proof": "contains_digital_created_media = false ở 51/51 mã (đọc lại 03/11 10:01Z; mã mới nhất 02/11). Giới hạn: cờ do nhà quảng cáo/Meta khai, không chứng minh video không dùng AI; video tự nói “Never AI” (đã xem phụ đề EN, FR, ES, NL, SV; DE, FI qua lời thoại)."},
    {"claim": "Không thấy chi tiêu hay lượt hiển thị tuyệt đối",
     "proof": "spend, reach_estimate = null và tiền tệ rỗng ở 51/51; page_spend (tuần hiện tại) null; chỉ có reach EU/UK tích luỹ (32 mã) và nhãn “Impressions <100” (5 mã khi đọc lại). Reach tăng theo giờ với mã Active (FR-B 76.020 → 76.050 → 76.132 trong ≈3,5 giờ). Không suy chi tiêu từ số mã hay reach."},
    {"claim": "Không thấy quảng cáo Colora bắt đầu trước 18/09/2026",
     "proof": "Ngày bắt đầu sớm nhất trong 51 mã: 18/09 (1602665427992109, 2057883618236818); tab About ghi Page “Colora” tạo 14/09/2026 nên Page này không thể có quảng cáo sớm hơn. Bỏ sót: Page khác của cùng chủ (đã tra: không có)."},
    {"claim": "Không có bài hợp tác trả phí (branded content) gắn Colora, @didiplums hay “Didi Plums Coloring” trong 13–31/10",
     "proof": "Tab Branded content của Ad Library (không đăng nhập), khoảng ngày 13–31/10/2026: Instagram @colora_app 0 kết quả (agent chốt mở xem ảnh), @didiplums 0, Facebook “Didi Plums Coloring” 0; cả 01/10–03/11: @colora_app 0, @didiplums 0. Đối chứng dương: @nike 47 kết quả (06/10–02/11, agent chốt mở xem), @ohuhuart 1 kết quả ngày 29/10 (một Reel của creator khác, không gắn Colora). Bỏ sót: Page Facebook “Colora” (9 lượt theo dõi) không hiện trong gợi ý nên chưa tra được trên Facebook."},
]

# ---------------------------------------------------------------- bản đồ năng lực
CM = [
    {"what": "Cổng dữ liệu chính thức Ad Library (ads_archive) cho 10 nước + từ khoá US", "status": "chặn-vì",
     "note": "11/11 lệnh Graph (dùng 11/60) lỗi: {\"error\":{\"message\":\"Application does not have permission for this action\",\"type\":\"OAuthException\",\"code\":10,\"error_subcode\":2332002,\"error_user_title\":\"Cần ủy quyền và đăng nhập\"}} — cần người thật xác thực danh tính tại facebook.com/ads/library/api (trái luật “không đăng nhập”). Đã quét scripts/, tools/ (kể cả tools/meta-ads-mcp), .mcp.json: không có client Ad Library khác (competitor_ads_library_pull.py chỉ là Playwright). Chưa thử vì: Meta MCP chính thức cần token đăng nhập riêng (config/meta-mcp-oauth.json); khoá ứng dụng cũ nằm ngoài khoá nhiệm vụ cho phép."},
    {"what": "Ad Library web: view-all theo Page id (ALL + 27 nước: 21 của collector + AT, BE, PL, JP, BR, MX của verifier)", "status": "chạy được",
     "note": "Playwright không đăng nhập; tiêu đề “~N results” khớp số bản ghi (ALL 51/51); hai lần đọc cách 24 phút cùng 51 mã."},
    {"what": "Chi tiết minh bạch EU/UK (payer/beneficiary, đối tượng, reach, giới/tuổi)", "status": "một phần",
     "note": "Chỉ có cho mã giao tới EU/UK (32/51); US 12 + CA+AU 7 mã không có (đều Active)."},
    {"what": "Ngày dừng của mã US/CA/AU đã rời Library (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126, ID 2225263995074519, hook D/E)", "status": "chặn-vì",
     "note": "Library không giữ mã Inactive không có reach EU/UK. Đã thử: trang ?id= với country US/ALL/CA (verifier: 3 biến thể × 3 mã gồm 1077907595137622, 2853345585065605, 2225263995074519; collector: 1 lượt × 4 mã), truy vấn chi tiết (aaa_info/transparency = null), Wayback availability (0 bản lưu: {\"archived_snapshots\": {}}), view ALL, 21 lượt lọc nước, cụm chính xác “colora” US Active. Lỗi nguyên văn: “Ad isn't in the Ad Library — The most common reason is that the ad hasn't received any impressions yet.”"},
    {"what": "Chi tiêu và lượt hiển thị tuyệt đối", "status": "chặn-vì",
     "note": "Không công khai cho quảng cáo thương mại (spend/reach_estimate null 51/51); chỉ có nhãn “Impressions <100” và reach EU/UK. Chưa thử vì: Sensor Tower/AppTweak bị cấm theo luật dự án."},
    {"what": "Gợi ý nhà quảng cáo (typeahead) để dò Page khác tên Colora/Ume Labs/AF10", "status": "một phần",
     "note": "Collector bị chặn: Locator.click: Timeout 8000ms exceeded … <input disabled … placeholder=\"Choose an ad category\"> element is not enabled. Verifier chọn “All ads” trước thì chạy được: chỉ 10 gợi ý đầu; Page “Colora” (9 theo dõi) không hiện; không có Page Ume Labs/AF10/getcolora."},
    {"what": "Nạp đủ kết quả từ khoá GB / Ume Labs / AF10 / DE / FR / IE", "status": "một phần",
     "note": "Nạp 320/3.100 (GB “colora”), 488/2.300 (Ume Labs), 406/>50.000 (AF10); CA 139/170, AU 160/170; DE/FR/IE nhiễu vì “Colora” là tên chuỗi sơn (120/139/130)."},
    {"what": "Lời thoại và chữ trên màn hình cho 6 ngôn ngữ ngoài EN + chữ giao diện app", "status": "một phần",
     "note": "Nhận dạng ký tự (jpn+chi_tra+vie+eng) ra rác trên chữ Latin có dấu và không đọc chữ nhỏ; nhận dạng giọng nói sai chính tả (“Rädda” so với phụ đề “RÄDD”, “Nunca una ella” so với “NUNCA UNA IA”, “Pelkätkö” so với “PELKÄÄTKÖ”). Đường khác chạy được: trích khung 2 fps, xem bảng khung hình + đọc phụ đề, so khớp mẫu OpenCV tìm màn hình chủ app."},
    {"what": "Danh sách mã đầy đủ của báo cáo 15/10 (≥19 mã, 16 Active)", "status": "một phần",
     "note": "Digest gốc 15/10 không còn trên đĩa; chỉ có 3 mã US ở gtm-us-20261017/manifest_meta.csv và 2 mã 21/09 ở colora-20261007/manifest.csv; dựng lại 16 = 8 mã còn (+2 mã FR nếu đã có) + 2 mã US 17/10 + 4–6 mã vắng (T4)."},
    {"what": "Tab About (Page transparency) của Page", "status": "chạy được",
     "note": "Verifier chạy; collector chưa thử. Cho tổ chức quản lý, ngày tạo, lịch sử đổi tên/gộp Page."},
    {"what": "Tab Branded content của Ad Library", "status": "chạy được",
     "note": "Verifier chạy (collector chưa thử): 0 kết quả Colora/Didi, đối chứng @nike 47 kết quả; Page Facebook “Colora” không hiện trong gợi ý nên chưa tra được."},
    {"what": "Bản lưu Wayback cho mã Library", "status": "chạy được",
     "note": "Trả 0 bản lưu cho 4 mã vắng (collector chưa thử vì trang động)."},
    {"what": "Xem lại hook D/E và mã vắng (mở ảnh/video)", "status": "chặn-vì",
     "note": "Không còn mp4/ID để mở; chỉ còn văn bản hook trong báo cáo 17/10 (T3)."},
    {"what": "Hook visualizer-gate (kiểm sau lệnh Bash)", "status": "một phần",
     "note": "Collector: hook chặn lệnh đọc DOM thô đuôi .html → đã đổi sang .txt. Agent chốt: sau một lệnh chỉ-đọc JSON hook báo 13 file products/MA/Reports/… “vừa đổi” (không do kênh này tạo, không thuộc AA) → bỏ qua, không xoá/không sửa, tiếp tục bằng lệnh không chạm HTML."},
    {"what": "Ghi tên người tạo bảng màu trong video (dữ liệu người dùng thường)", "status": "chưa-thử-vì",
     "note": "Cố ý không ghi (luật dữ liệu cá nhân); chữ nhận dạng chứa tên chỉ nằm trong extract/*/manifest.json ngoài git."},
]

# ---------------------------------------------------------------- câu hỏi mở
Q = [
    {"question": "Ngày dừng thật của các mã US/CA/AU đã rời Library (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126, hook D/E, 4–6 mã Active ngày 15/10) là khi nào?",
     "missing_field": "end_date theo từng Library ID",
     "source_to_get_it": "Cổng ads_archive của Meta (cần một người thật hoàn tất xác thực danh tính ở facebook.com/ads/library/api; hiện chặn code 10/subcode 2332002) hoặc ảnh chụp Library định kỳ (ví dụ 10/11, 17/11) bằng view-all theo page_id 1292076903990306 trước khi mã dừng."},
    {"question": "Chín video 30/10 và 11 mã 02/11 được giữ, dừng hay nhân bản thế nào sau 03/11 (thử góc tạm thời hay bộ nội dung dài hạn)?",
     "missing_field": "trạng thái Active/Inactive + ngày dừng theo ID của 20 mã (9 mã 30/10, 11 mã 02/11) ở các lần chụp sau 03/11",
     "source_to_get_it": "Lần chụp Library tiếp theo bằng cùng phương pháp (view-all page_id 1292076903990306, lọc US/GB/CA/AU), so ID với ads_inventory.csv."},
    {"question": "Quan hệ pháp nhân/hợp đồng giữa Didi Plums và AF10 S.R.L. là gì (beneficiary “Didi Plums” là tự khai)?",
     "missing_field": "người đại diện, cổ đông, mã số đăng ký của AF10 S.R.L.; điều khoản hợp tác Didi–Colora",
     "source_to_get_it": "Registro delle Imprese (Camera di Commercio Milano Monza Brianza Lodi) cho AF10 S.R.L., Milano 20159; tên pháp nhân “AF10 S.r.l.” đã có ở seller App Store (kênh ios/web); điều khoản hợp tác không có nguồn công khai."},
    {"question": "Reel IG 21/10 “POV: you finally found a coloring app that doesn't stress you out” (kênh ig) và quảng cáo EN-N9 30/10 “POV: I finally found a coloring app that doesn't stress me out.” có cùng một kịch bản chạy organic trước, paid sau không?",
     "missing_field": "nội dung reel 21/10 (lời thoại + khung hình), nhãn Sponsored/Partnership của reel, và có mã Library nào dùng chính reel đó làm creative",
     "source_to_get_it": "Digest reel 2026-10-21T16:24Z của kênh ig + tìm Library theo cụm “finally found a coloring app that doesn't stress” (cụm này verifier đã tra: v_kw_stress)."},
    {"question": "Các nước mở mới (FR 15/10; ES, NL, FI, SE 19/10) có tác động tới lượt cài/đánh giá App Store theo nước không?",
     "missing_field": "ratingCount/xếp hạng theo storefront FR, ES, NL, SE, FI theo ngày (trước/sau 15/10 và 19/10)",
     "source_to_get_it": "Kênh ios (tra storefront 03/11) + bản lưu 17/10 nếu có; lưu ý sổ đánh giá RSS báo 0 chữ ở mọi nước trong khi US có 255 lượt đánh giá, nên dùng ratingCount."},
    {"question": "Danh sách đầy đủ 19 Library ID và ngày bắt đầu của bản đọc 15/10 (gồm ID 2225263995074519, hook D/E) là gì?",
     "missing_field": "19 library_id + ngày bắt đầu + trạng thái ở 15/10",
     "source_to_get_it": "Raw của phiên 15/10 nếu còn (products/AA/Raw Data/UA/Competitor Ads/*); hiện chỉ có 3 mã US ở gtm-us-20261017/manifest_meta.csv và 2 mã ở colora-20261007/manifest.csv."},
    {"question": "Quy mô ngân sách và hiệu quả của từng mã/creative là bao nhiêu?",
     "missing_field": "spend, impressions, CPI/CVR theo mã",
     "source_to_get_it": "Không có nguồn công khai hợp lệ (Ad Library chỉ có reach EU/UK; Sensor Tower/AppTweak bị cấm theo luật dự án)."},
]

# ---------------------------------------------------------------- số đã dùng
NU = [
    "Số mã quảng cáo dưới Page Colora = 51 (Meta Ad Library view ALL, collector 03/11 07:36Z & 08:00Z, verifier 10:01Z; tính lại từ ads_inventory.csv)",
    "Mã Active = 31; Inactive = 20 (như trên)",
    "Mã có hoạt động 13–31/10 = 34 = 4 chạy xuyên (01/10 ×2, 08/10 ×2) + 26 bắt đầu trong cửa sổ + 4 bắt đầu trước và dừng trong cửa sổ (tính lại)",
    "Mã bắt đầu trong cửa sổ = 26: 15/10 ×2, 16/10 ×1, 19/10 ×8, 21/10 ×6, 30/10 ×9 (tính lại)",
    "Mã dừng trong cửa sổ = 10: 15/10 ×2, 21/10 ×3, 22/10 ×1, 27/10 ×2, 28/10 ×2; trong đó 6 mã bắt đầu cũng trong cửa sổ (tính lại)",
    "Mã dừng trước 13/10 = 6; mã bắt đầu sau 31/10 = 11 (tất cả 02/11) (tính lại)",
    "Mã bắt đầu sau mốc 15/10 = 35 (= 26 + 11); mã bắt đầu ≤ 15/10 = 16 (tính lại)",
    "Mã đang chạy mỗi ngày (múi giờ PT, dựng lại, chặn dưới) = 8 (13–14/10), 10 (15/10), 9 (16–18/10), 17 (19–20/10), 23 (21/10), 20 (22/10), 19 (23–27/10), 17 (28/10), 15 (29/10), 24 (30–31/10) (daily_active_count.csv; tính lại 0 sai lệch)",
    "Mã Active ngày 15/10: báo cáo 17/10 ghi 16; dựng lại từ Library 03/11 = 10 (8 + 2 mã US thấy 17/10), hoặc 12 nếu tính 2 mã FR bắt đầu đúng 15/10 → thiếu 6 hoặc 4 (tính lại)",
    "Số nước trên Library = 14: GB 16, AU 13, CA 13, US 13 (12 Active), IE 4, NZ 4, AT 2, CH 2, DE 2, FR 2, SE 2, ES 2, NL 2, FI 2 mã; báo cáo 15/10 liệt kê 6 nước (GB, CA, AU, US, DE, IE)",
    "Ngày bắt đầu sớm nhất theo nước: US/GB/CA/AU 18/09; DE, AT, CH 01/10; IE, NZ 06/10; FR 15/10; ES, NL, FI, SE 19/10 (tính lại)",
    "Nước kiểm không có quảng cáo = IT, ZA, SG, PH, IN, AE, NO, DK (collector 08:12–08:20Z; verifier chạy lại 10:03–10:09Z) + BE, PL, JP, BR, MX (verifier 10:35–10:40Z)",
    "File video khác nhau = 26 (24 có hoạt động trong cửa sổ): 3 EN gốc + 12 bản địa hoá + 9 lô 30/10 + 2 tháng 9; định dạng 49 VIDEO + 2 DCO (creative_groups.csv, ads_inventory.csv)",
    "Độ dài: lô 30/10 = 21,66–36,04 s (8 file) + 50,13 s (EN-N9), trung vị 30,09 s; 15 file cũ = 46,39–52,22 s (tính lại)",
    "Số mã dùng chung một creative: EN-A 9, EN-B 6, EN-C 3 (creative_groups.csv)",
    "Ngày tạo file ước tính từ tuổi asset (tham số liên kết video, T2): lô 30/10 ≈30–31/10; FR/ES/NL/SV/FI ≈15–16/10; DE ≈01–02/10; EN-A, EN-B ≈21–22/09; EN-C ≈08–09/10",
    "Claim trong 15 file cũ so với 9 file lô 30/10 (quét lời thoại + chữ nhận dạng ký tự của 26 bản trích; tính lại): “Never AI” và bản dịch 15/15 so với 0/9; “15,000” 15/15 so với 0/9; “real artist” 15/15 so với 3/9 (N3, N4, N5); “thousands of palettes” 0/15 so với 4/9; hoàn tác (“one tap”) 0/15 so với 2/9 (N7, N8)",
    "Khung hình lô 30/10 trùng cảnh cũ (khớp tự động, tương quan ≥0,90, khung 1 fps): 196/284 (69,0%) với EN-A/EN-B/EN-C; EN-N4 27/29 với video tháng 9; gộp 224/284 (78,9%) (check_footage_reuse_ads_meta.py)",
    "Màn hình chủ app trong video = ≥18/26 file (16 khớp mẫu tự động tương quan 0,81–0,99; EN-N9 xem ở 48 s; EN-N6 xem ở 3,4 s)",
    "Thẻ cuối video: App Store + Google Play 20/26; chỉ App Store 4/26 (EN-B, EN-C, DE-A, DE-B); không thẻ cuối 2/26 (agent chốt mở xem bảng 26/26)",
    "Payer/beneficiary EU = 16/16 mã giao tới EU: “AF10 S.R.L.” / “Didi Plums” (chi tiết minh bạch; collector 03/11 07:3x–08:4xZ, verifier 10:01Z)",
    "Mã có reach EU/UK = 32/51; 19 mã không có = US 12 + CA+AU 7, đều Active; 20/20 mã Inactive đều có reach EU/UK",
    "Đối tượng khai (32 mã EU/UK) = Women 25–65: 24 mã; Women 18–65: 8 mã (bắt đầu 18/09, 20/09, 27/09, 06/10)",
    "Reach EU/UK tích luỹ tại 03/11: FR-B 76.020 (07:36–08:47Z) → 76.050 (10:26Z) → 76.132 (~11:03Z); DE-B 43.779; GB EN-A 27/09 39.938; DE-A 25.828; ES-B 25.385; NL-B 19.339; GB EN-A 21/10 18.664; FR-A 17.330; FI-A 14.302; SV-B 13.338; ES-A 12.544; GB EN-B 21/10 8.350; NL-A 7.109; SV-A 5.730; FI-B 5.383; GB 169 và 92 (mã chạy ≈43 phút)",
    "Reach cộng thô (không khử trùng người xem) của 14 mã EU/UK bắt đầu trong cửa sổ = 223.785: FR 93.380 · ES 37.929 · GB 27.275 · NL 26.448 · FI 19.685 · SE 19.068 (tính lại; dùng số đọc lại của verifier 10:2xZ khi có, nên lệch nhẹ so với bảng giới/tuổi 224.166 đọc lúc 07:3x–08:4xZ)",
    "Cơ cấu reach EU/UK của 32 mã (380.502 trong bảng giới/tuổi; số đọc collector 03/11 07:3x–08:4xZ): nữ 96,1%, nam 3,2%, chưa rõ 0,7%; 18–24 8,8%, 25–34 67,0%, 35–44 18,5%, 45–54 4,2%, 55–64 1,1%, 65+ 0,4% (tính lại từ chi tiết minh bạch)",
    "Cơ cấu reach 24 mã khai 25–65: nữ 96,4%; 25–34 73,6%; 35–44 20,4%; 45–54 4,5%. 8 mã khai 18–65: nữ 95,1%; 18–24 41,5%; 25–34 42,6% (tính lại)",
    "14 mã EU/UK bắt đầu trong cửa sổ: nữ 96,5%; 25–34 72,5%; 35–44 21,1% (tính lại)",
    "2 mã GB 27/09 (18–65): 18–24 = 40,6% reach (23.387/57.539); 4 mã GB 21/10 (25–65): 25–34 = 69,6%, 35–44 = 24,1% (tính lại)",
    "Thời gian chạy theo Library của 2 mã GB 21/10 = 2.628 s (≈43,8 phút) và 2.605 s (≈43,4 phút)",
    "11 mã bắt đầu 02/11 (sau cửa sổ) = GB 6 + CA+AU 5, chỉ Facebook + Instagram; creative: EN-N1 ×2, EN-N3 ×2, EN-N6 ×2, EN-N7 ×2, EN-C ×2, EN-A ×1 (tính lại)",
    "34/34 mã hoạt động trong cửa sổ chạy 4 nền tảng (Facebook, Instagram, Audience Network, Threads); 11 mã 02/11 chỉ 2 nền tảng (tính lại)",
    "Đích/nhãn: 51/51 “Install now” → http://itunes.apple.com/app/id6755427681; nhãn AI của Meta 0/51; spend null 51/51 (verifier đọc lại 10:01Z)",
    "IG @colora_app = 614 (17/10) → 1.009 (Ad Library page_info, 03/11); +395 = +64,3% (tính lại); Graph của kênh ig: 1.007 (+64,0%)",
    "Page Facebook “Colora” = 9 lượt theo dõi, App Page, tạo 14/09/2026, chưa xác minh (tab About + chi tiết, 03/11 10:33Z)",
    "Page “Didi Plums Coloring” = 2 quảng cáo Inactive (29/08–07/09, 06–09/09); Page tạo 24/07/2024; IG @didiplums 69,1K (tab About, 03/11)",
    "Branded content 13–31/10: @colora_app 0; @didiplums 0; Facebook “Didi Plums Coloring” 0; đối chứng @nike 47 kết quả (06/10–02/11) (verifier 03/11)",
    "Cổng dữ liệu chính thức: 11/11 lệnh lỗi (code 10, subcode 2332002); hạn mức Graph đã dùng 11/60 (collector 03/11)",
    "Kiểm chứng: 41 mục (31 confirmed, 10 corrected, 0 refuted); 6 mục sót (v-01…v-06); 12 khẳng định vắng (9 đúng, 3 sai)",
]

CORR = [
    "adm-1386649530117990 (DE-B): EU reach 43.778 → 43.779 (verifier 03/11 10:26Z); mục neo ngoài cửa sổ",
    "adm-1460171636207881 (FR-A): EU reach 17.268 → 17.330 (+62; số tích luỹ của mã Active)",
    "adm-1465829648745290 (FR-B): EU reach 76.020 → 76.050 (10:26Z) → 76.132 (~11:03Z); giao diện “Ad details” ghi nhãn “Advertiser” cho trường beneficiary trong dữ liệu (theo verifier, không có ảnh lưu)",
    "adm-1664025185397693 (NL-A): EU reach 7.083 → 7.109",
    "adm-1669866134528763 (NL-B): EU reach 19.321 → 19.339",
    "adm-1734177270981980 và adm-1734177270981980-stop (SV-A): trích nguyên văn “Rädda att förstöra…” → “Rädd att förstöra en sida du älskar” (phụ đề trên màn hình; agent chốt đã xem lại khung 0,3 s)",
    "adm-1743678456736002 (FI-A): ngày dừng 02/11 → 03/11 (Library đọc 10:01Z; ngày dừng của mã vừa tắt không ổn định ±1 ngày, đều sau cửa sổ); phụ đề “PELKÄÄTKÖ PILATA LEMPISIVUSI” (không phải “Pelkätkö” của lời thoại)",
    "adm-1832347504861702 (FI-B): ngày dừng 02/11 → 03/11 (sau cửa sổ)",
    "adm-1441185741450000 (GB EN-A bắt đầu 21/10): ngày dừng 02/11 → 03/11 (sau cửa sổ); UK reach 18.664 không đổi",
    "Khẳng định vắng “không thấy chủ đề Halloween/mùa lễ trong quảng cáo” → BÁC cho lớp giao diện app: màn hình chủ ở ≥18/26 video hiện “Trick or Treat”, “Hanging the Wreath”, bìa “FALL CUTIES”, “FLUFFY HYGGE”, “SPOOKY DAYS” (agent chốt đã mở xem EN-A, EN-B, EN-N3, EN-N6, EN-N9); vẫn đúng với chữ chính/tiêu đề/lời thoại (0/51, 0/26)",
    "Khẳng định vắng “không thấy tên Didi trên màn hình” → BÁC: “Didi Plums” hiện trên giao diện app ở ≥18/26 video; phần “không có Didi/Ohuhu trong chữ chính, tiêu đề, lời thoại, nhãn branded content” vẫn đúng (0/51, 0/26, branded_content = null 51/51)",
    "Ngụ ý “chỉ 3 hook tiếng Anh” (headline collector) → BÁC: ≥5 hook EN trong cửa sổ (thêm hook D, E theo báo cáo 17/10, T3) và 4–6 mã Active ngày 15/10 đã rời Library; số file creative ≥26",
    "Câu “chỉ thẻ cuối video có nút Google Play” → làm rõ: huy hiệu Google Play có ở thẻ cuối của 20/26 file nhưng nút bấm của quảng cáo vẫn là Install now → App Store ở 51/51",
    "daily_active_count.csv (collector): giữ số, gắn nhãn “chặn dưới” — ngày 13–15/10 thiếu 4–6 mã (báo cáo 17/10: 16 Active ngày 15/10 so với 10–12 dựng lại)",
    "profile_deltas (collector) “nước mới so với 15/10: NZ, AT, CH” → chỉnh: NZ (06/10), AT và CH (01/10) đã chạy trước cửa sổ, chỉ chưa được liệt kê ở bản đọc 15/10; nước thực sự bắt đầu trong cửa sổ = FR, ES, NL, FI, SE",
    "6 mục sót của verifier (v-01…v-06) đã đưa vào mốc thời gian, ghi nguồn “kiểm chứng” (v-01 là mốc neo ngoài cửa sổ)",
]

META = {
    "agent": "chốt kênh ads_meta",
    "window_utc": "2026-10-13T00:00:00Z .. 2026-10-31T23:59:59Z",
    "read_date": "2026-11-03",
    "closed_on": "2026-11-04",
    "date_basis": "Ngày quảng cáo là ngày Library hiển thị theo múi giờ PT (độ phân giải ngày; giờ UTC không biết); date_utc ghi ngày, không ghi giờ. Không mục nào cách biên cửa sổ ≤ 12 giờ.",
    "tier_scale": "T1 đã tự mở xem ảnh/khung hình/trang; T2 ngày/số do nền tảng trả; T3 bên thứ ba/báo cáo cũ không mở lại được; T4 suy luận (khác Cổng 2 của analysis-integrity)",
    "closer_opened": "9/9 bảng khung hình lô 30/10; 12/12 bản địa hoá (phần đầu); EN-A (đủ), EN-B, EN-C (phần đầu); khung màn hình chủ app (EN-A, EN-B, EN-N3, EN-N6, EN-N9); bảng thẻ cuối 26/26; tab About của Page; trang Library ALL và trang lọc Italy; 2 trang Branded content (Colora, đối chứng Nike)",
    "scripts": ["synthesis/_scripts/recompute_ads_meta.py", "synthesis/_scripts/check_footage_reuse_ads_meta.py",
                "synthesis/_scripts/build_digest_ads_meta.py"],
}

digest = {
    "channel": "ads_meta",
    "meta": META,
    "timeline": T,
    "findings": F,
    "vs_baseline": V,
    "verified_absences": AB,
    "capability_map": CM,
    "open_questions": Q,
    "numbers_used": NU,
    "corrections_applied": CORR,
}

# ---- kiểm tự động trước khi ghi
assert R["n_ids"] == 51 and R["status"] == {"Inactive": 20, "Active": 31}
assert R["ids_active_in_window"] == 34 and R["starts_in_window"] == 26 and R["stops_in_window"] == 10
assert R["daily_mismatch_vs_collector"] == []
assert R["n_eu_payer_ids"] == 16 and R["n_creative_files"] == 26 and R["files_with_activity_in_window"] == 24
assert R["text_scan_by_family"]["new_30_10"].get("never_ai", 0) == 0
assert R["text_scan_by_family"]["en_base"]["never_ai"] == 3 and R["text_scan_by_family"]["localized"]["never_ai"] == 12
assert R["active_15_10_rebuilt"]["missing_if_fr_not_counted"] == 6 and R["active_15_10_rebuilt"]["missing_if_fr_counted"] == 4
assert len([t for t in T if t["in_window"]]) == 15 and len(T) == 18
assert all(set(t) >= {"date_utc", "in_window", "actor", "event", "tier", "refs", "url", "verification", "colora_related", "same_event_key"} for t in T)
assert len({t["same_event_key"] for t in T}) == len(T)
assert len(F) <= 8
# mọi ref dạng adm-… phải tồn tại trong items.csv hoặc ads_inventory.csv
with open(ADS + r"\items.csv", encoding="utf-8-sig", newline="") as f:
    ITEM_IDS = {r["id"] for r in csv.DictReader(f)}
for blk in (T, F):
    for e in blk:
        for ref in e["refs"]:
            if ref.startswith("adm-"):
                base = ref[4:].split("-")[0]
                assert ref in ITEM_IDS or base in INV, ref
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(digest, f, ensure_ascii=False, indent=1)
chk = json.load(open(OUT, encoding="utf-8"))
print("OK", OUT, "timeline", len(chk["timeline"]), "in_window", len([t for t in chk["timeline"] if t["in_window"]]),
      "findings", len(chk["findings"]), "vs_baseline", len(chk["vs_baseline"]), "absences", len(chk["verified_absences"]),
      "capability", len(chk["capability_map"]), "open_q", len(chk["open_questions"]), "numbers", len(chk["numbers_used"]),
      "corrections", len(chk["corrections_applied"]))
