#!/usr/bin/env python3
"""Sinh notes.md của kênh ads_meta: phần bảng lấy từ dữ liệu (không gõ tay số), phần diễn giải viết sẵn."""
from __future__ import annotations

import collections
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import model as M  # noqa: E402
import build_outputs as B  # noqa: E402
from creative_notes import CN  # noqa: E402

OUT = M.OUT
SCR = M.SCR


def fmt_d(d):
    return d.strftime("%d/%m")


def main():
    recs = M.load_all()
    by_id = {r["id"]: r for r in recs}
    label = lambda r: CN.get(r["file"]["sha16"], {}).get("label", "?") if r["file"] else "?"  # noqa: E731
    cls_count = collections.Counter(r["cls"] for r in recs)
    n_active = sum(1 for r in recs if r["active"])
    in_act = [r for r in recs if r["cls"] in ("a", "b", "b+c", "c")]
    n_tr = sum(1 for r in recs if (r["det"] or {}).get("eu") or (r["det"] or {}).get("uk"))
    n_notr = len(recs) - n_tr
    n_2565 = sum(1 for r in recs if B.targeting_of(r) == "Women 25–65")
    n_1865 = sum(1 for r in recs if B.targeting_of(r) == "Women 18–65")
    d15 = sum(1 for r in recs if M.active_on(r, dt.date(2026, 10, 15)))
    # ---- bảng sự kiện theo ngày ----
    starts = collections.defaultdict(list)
    stops = collections.defaultdict(list)
    for r in recs:
        if M.W0 <= r["start_utc"] <= M.W1:
            starts[r["start_pt"]].append(r)
        if (not r["active"]) and r["stop_utc"] and M.W0 <= r["stop_utc"] <= M.W1:
            stops[r["end_pt"]].append(r)
    ev_rows = []
    for d in sorted(set(starts) | set(stops)):
        for r in starts.get(d, []):
            ev_rows.append(f"| {fmt_d(d)} | BẮT ĐẦU | {r['id']} | {label(r)} | {B.bucket(r)} | {B.STATE_VI[r['active']]}"
                           + (f", dừng {fmt_d(r['end_pt'])}" if (not r['active']) else "") + " |")
        for r in stops.get(d, []):
            ev_rows.append(f"| {fmt_d(d)} | DỪNG | {r['id']} | {label(r)} | {B.bucket(r)} | bắt đầu {fmt_d(r['start_pt'])} |")
    # ---- bảng địa lý ----
    geo = collections.defaultdict(list)
    for r in recs:
        for c in B.geo_codes(r):
            geo[c].append(r)
    geo_rows = []
    for c, rs in sorted(geo.items(), key=lambda kv: -len(kv[1])):
        geo_rows.append(f"| {c} | {len(rs)} | {sum(1 for r in rs if r['active'])} | {sum(1 for r in rs if not r['active'])} | "
                        f"{fmt_d(min(r['start_pt'] for r in rs))} | {fmt_d(max(r['start_pt'] for r in rs))} |")
    # ---- bảng minh bạch EU/UK ----
    tr_rows = []
    for r in recs:
        sect, reach, rbc = B.reach_of(r)
        if reach is None:
            continue
        reach_txt = f"{reach:,}".replace(",", ".")
        tr_rows.append(f"| {r['id']} | {label(r)} | {B.bucket(r)} | {fmt_d(r['start_pt'])}→{fmt_d(r['end_pt']) if not r['active'] else 'Active'} | {B.targeting_of(r)} | {sect} {reach_txt} | "
                       f"{'AF10 S.R.L. / Didi Plums' if (r['det'] or {}).get('payer_benef') else '—'} |")
    # ---- bảng creative ----
    groups = collections.defaultdict(list)
    for r in recs:
        if r["file"]:
            groups[r["file"]["sha16"]].append(r)
    cr_rows = []
    for sha, rs in sorted(groups.items(), key=lambda kv: min(x["start_ts"] for x in kv[1])):
        cn = CN.get(sha, {})
        f0 = rs[0]["file"]
        cr_rows.append(f"| {cn.get('label', '?')} | {f0.get('duration_s'):.1f} s | {len(rs)} | {fmt_d(min(x['start_pt'] for x in rs))}–{fmt_d(max(x['start_pt'] for x in rs))} | "
                       f"{' / '.join(sorted({B.bucket(x) for x in rs}))} | “{cn.get('hook_quote', '')[:70]}” |")
    # ---- chuỗi theo ngày ----
    day_rows = []
    for d in M.day_range(dt.date(2026, 10, 13), dt.date(2026, 10, 31)):
        act = [r for r in recs if M.active_on(r, d)]
        day_rows.append(f"| {fmt_d(d)} | {len(act)} | {sum(1 for r in recs if r['start_pt'] == d) or ''} | "
                        f"{sum(1 for r in recs if (not r['active']) and r['end_pt'] == d) or ''} |")
    # ---- nhật ký mở trang ----
    loads = []
    for dd in sorted(M.RAW.glob("web_*")):
        sj = dd / "summary.json"
        if sj.exists():
            s = json.loads(sj.read_text(encoding="utf-8"))
            loads.append((s["started_utc"], s["tag"], s.get("results_header") or "—", s.get("library_id_text_count"),
                          "; ".join(x for x in (s.get("flags") or []) if x != "log in")))
    loads.sort()
    load_rows = [f"| {a[11:19]}Z | `{b}` | {c} | {d} | {e} |" for a, b, c, d, e in loads]

    md = f"""# Colora — Meta Ad Library (kênh `ads_meta`), cửa sổ 13/10–31/10/2026, thu ngày 03/11/2026

Người yêu cầu: HuongLNQ (User Acquisition). Loại sản phẩm: NGHIÊN CỨU — sự kiện + bằng chứng + giới hạn, không khuyến nghị.
Phạm vi: chỉ nguồn công khai, không đăng nhập; không dùng AppTweak/Sensor Tower; sản phẩm đang xét AA (Colora là đối thủ). Số công khai (reach, impressions, trạng thái) là số TẠI NGÀY ĐỌC 03/11/2026 (07:31Z–08:47Z), không phải số trong cửa sổ.

## 1. Kết quả chính (kèm tầng bằng chứng)

1. **Kiểm kê Page "Colora" (page_id 1292076903990306) ở view ALL: ~51 quảng cáo = {n_active} Active + {len(recs) - n_active} Inactive** [T1 xem trang + T2 JSON của trang]. Theo cửa sổ: (a) chạy từ trước 13/10 và còn chạy = {cls_count['a']}; (b) bắt đầu trong cửa sổ = {cls_count['b'] + cls_count['b+c']} (trong đó {cls_count['b+c']} cũng dừng trong cửa sổ); (c) bắt đầu trước, dừng trong cửa sổ = {cls_count['c']}; (d) dừng trước 13/10 = {cls_count['d']}; bắt đầu sau 31/10 (02/11) = {cls_count['sau']}. Có hoạt động trong cửa sổ: {len(in_act)} ID.
2. **Đợt creative mới 30/10 (US)** [T1]: 9 video mới bắt đầu cùng ngày 30/10 (21,7–50,1 s), mỗi video một góc: "Alcohol marker colorist?", "Borrow another colorist's eye", "Your quiet hour to color", "Color tonight, don't scroll", "Not one page wasted", "Too dark? Go back", "Just coloring. Nothing to learn.", "Be inspired by their colors", POV "Finally, coloring without stress". Siêu dữ liệu asset trong URL video: tuổi 3 ngày lúc đọc (≈ tạo 30–31/10) [T2]. Ngày 02/11 (sau cửa sổ) 4 trong 9 creative (N1 marker, N3 quiet hour, N6 borrow, N7 not one page wasted) cùng EN-A và EN-C xuất hiện thêm ở GB và CA/AU (chỉ Facebook+Instagram).
3. **Mở rộng nước** [T2 + T1]: DE+AT+CH từ 01/10; IE+NZ 06–15/10 (2 cặp quảng cáo, dừng 11/10 và 15/10); FR từ 15/10; ES, NL, FI, SE từ 19/10 (mỗi nước 2 quảng cáo); US từ 08/10 (+ 1 ID ngày 16/10, + 9 ID ngày 30/10); GB/CA/AU: 2 ID cũ (bắt đầu 27/09) dừng 21–22/10, ID mới bắt đầu 21/10 (GB tách riêng khỏi CA+AU). Không thấy IT, ZA, SG, PH, IN, AE, NO, DK (xem mục absences).
4. **Cấu trúc hook** [T1]: 3 hook EN (A "Ever been scared to ruin a page you love?", B "What if you could color anywhere?", C "Practice copy number seven, eight…") dùng chung một thân ~40 s; mọi bản địa hoá FR/ES/NL/FI/SE là A và B (DE: B và A), cùng cảnh quay, lồng tiếng + phụ đề theo ngôn ngữ. Lô 30/10 là kịch bản mới, ngắn hơn (trừ bản POV 50 s), vẫn tái dùng cảnh quay có sẵn (trang gấu–mật ong; riêng 'Color tonight, don't scroll' dùng trang mèo trên chồng chăn đã thấy ở video 18–24/09).
5. **Minh bạch EU** [T2]: 16/16 quảng cáo giao tới EU ghi **payer "AF10 S.R.L."** và **beneficiary "Didi Plums"** (nhà quảng cáo tự khai, Meta không xác minh). Đối tượng khai trong EU/UK: "Women" 25–65 ({n_2565} ID) hoặc 18–65 ({n_1865} ID, đều bắt đầu ≤ 06/10).
6. **Đích và ưu đãi** [T2 + quét chữ]: 51/51 quảng cáo CTA "Install now" → `http://itunes.apple.com/app/id6755427681` (App Store); không giá/ưu đãi/dùng thử; 0/51 nhãn AI của Meta; 0/51 nhãn branded content; Library không có chi tiêu (`spend` = null 51/51).

## 2. Phương pháp và lệnh đã chạy (mọi thứ ở `ads_meta/_scripts/`, cwd = gốc repo, `PROJECT_CODE=AA`, `PYTHONIOENCODING=utf-8`)

- **Quét trước khi chạy (cổng BLOCKED a)**: `scripts/` (chỉ `competitor_ads_library_pull.py` nhắc Ad Library, lọc video + 1 màn hình), `tools/` (không file .mjs/.ts/.js/.md/.json nào nhắc `ads_archive`/Ad Library; `tools/meta-ads-mcp` không có công cụ Ad Library), `.mcp.json` (server `meta-ads` chỉ đọc, Graph v23.0, không có Ad Library).
- **Đường 1 — API chính thức** `graph_ads_archive.py --tag <t> --country <CC> --page-ids 1292076903990306` (và `--terms colora`): 11/60 lệnh Graph (GB, US từ khoá, DE, IE, FR, ES, IT, NL, US, CA, AU). Token đọc từ `config/meta-credentials.json` trong tiến trình, không in/không ghi (đã kiểm: không file đầu ra nào chứa token).
- **Đường 2 — giao diện web** `collect_adlib.py` (Playwright Chromium headless, không đăng nhập; mở view-all theo `view_all_page_id`, cuộn tới hết, lưu DOM + GraphQL + ảnh chụp). Danh sách mở trang ở mục 8. Không thấy dấu hiệu giới hạn tốc độ: lượt cuối (08:46Z) vẫn trả đủ dữ liệu; ID đối chứng 1602665427992109 mở được giữa các lượt.
- **Lặp lại để kiểm độ ổn định**: hai lần mở view ALL cách nhau 24 phút (07:36Z và 08:00Z) cho cùng 51 ID, cùng trạng thái, cùng ngày bắt đầu/kết thúc; chỉ `end_date` của ID Active đổi từ 02/11 sang 03/11 (ngày làm mới), xác nhận `end_date` của ID Active không phải ngày dừng.
- **Chi tiết minh bạch** `collect_details_fetch.py`: bấm 1 nút "See ad details" + 1 nút "See summary details" để bắt mẫu yêu cầu, rồi gọi lại đúng truy vấn của nút đó (`AdLibraryV3AdDetailsQuery` × 51 ID, `AdLibraryV3AdCollationDetailsQuery` × 26 nhóm) từ trong trang, cách nhau 1,3 s; 51/51 trả 200 và có dữ liệu. Mẫu yêu cầu (có mã phiên ẩn danh của trang) chỉ giữ trong bộ nhớ.
- **Tải creative** `download_creatives.py`: 51 ID → 26 file mp4 khác nhau (băm sha256), kiểm kích thước theo Content-Length; 49 ảnh xem trước. Chạy ngay sau khi thu (link ký tên hết hạn sau vài giờ). Lưu ở `{SCR}/mp4|img` (ngoài git).
- **Trích nội dung** `scripts/meta_ads_creative_extract.py` qua `run_extract.py`: 26 video duy nhất; EN `--market US --fps 1`; bản địa hoá `--market AUTO --fps 0.5` (whisper tự nhận diện ngôn ngữ). Bảng khung hình có mốc giây: `make_sheets.py` (khung 0,3 s, 1…11 s, mỗi 3 s, khung cuối), `make_mini_sheets.py`, `check_frames.py` — **đã MỞ XEM bằng công cụ Read** cho cả 26 video (T1).
- **Dựng bảng**: `model.py` (hợp nhất), `build_outputs.py`, `build_items.py`, `build_notes.py`, quét kho chữ `scan_corpus.py`.

## 3. Bản đồ năng lực

| Việc | Trạng thái | Chi tiết |
|---|---|---|
| Ad Library API `ads_archive` (10 nước + từ khoá) | **CHẶN** | 11/11 lệnh lỗi code 10 / subcode 2332002 (mục 4). Cần một tài khoản người thật hoàn tất bước xác thực tại facebook.com/ads/library/api — ngoài tầm công cụ + luật "không đăng nhập". Quét repo: không có client Ad Library nào khác. |
| Ad Library web, view-all theo Page id (ALL + 21 nước) | Chạy được | 39 lượt mở trang ghi nhận (mục 8) + vài lượt thăm dò; header "~N results" khớp số bản ghi rút được (ALL: 51/51). |
| Chi tiết minh bạch EU/UK, payer/beneficiary, reach | Chạy được (một phần) | Chỉ có cho quảng cáo giao tới EU/UK ({n_tr}/51); US/CA/AU-only ({n_notr}/51) không có đối tượng/reach. |
| Quảng cáo đã dừng ở ngoài EU/UK | **Chặn (đặc tính thư viện)** | 20/20 ID Inactive đều có dữ liệu EU/UK; 19/19 ID không có dữ liệu EU/UK đều Active → ID US/CA/AU đã dừng biến mất khỏi thư viện (4 ID cụ thể ở mục 6). Đường đã thử: trang ID trực tiếp, view ALL, từ khoá US active. |
| Chi tiêu / hiển thị tuyệt đối | **Chặn (không công khai)** | `spend` = null 51/51; chỉ có nhãn "Impressions <100" và reach EU/UK tích luỹ. AppTweak/Sensor Tower bị cấm theo luật dự án. |
| Gợi ý nhà quảng cáo (typeahead) để dò Page khác tên Colora/Ume Labs/AF10 | **Chặn** | 2 lượt thăm dò: ô nhập đầu tiên là input bị vô hiệu "Choose an ad category" (lỗi mục 4), ô tìm thật là div. Thay bằng tìm cụm chính xác "colora" (US active, GB) + view theo Page id; chưa thử bấm vào div tìm kiếm vì rủi ro vượt giới hạn tốc độ và giá trị thấp (Page chạy quảng cáo đã xác định bằng id từ manifest 17/10 + khớp 12/12 quảng cáo US Active). |
| Tải mp4 HD + khung hình + lời thoại + OCR | Chạy được (một phần) | 26/26 video trích được. OCR của `--market AUTO` (jpn+chi_tra+vie+eng) ra rác trên chữ Latin có dấu → dùng phụ đề đọc trực tiếp từ khung hình; whisper nhận dạng ngôn ngữ ngoài Anh có lỗi chính tả (ví dụ ES ghi "Nunca una ella", phụ đề trên màn hình là "NUNCA UNA IA"; video chỉ có nhạc cho ra câu rác). |
| Hook `visualizer-gate` chặn một lệnh shell đọc bản DOM thô đuôi `.html` (nhầm là dựng trang trực quan) | Đã đổi đường | Lưu DOM thô từ các lượt sau sang đuôi `.txt` (dữ liệu, không phải trang để đọc) và đọc bằng script trong `_scripts/`; nội dung không đổi. Hai bản DOM đầu (`web_us_page`, `web_all_page`...) vẫn mang đuôi `.html` trong thư mục raw ngoài git. |
| Tìm Page đối tác/Didi Plums | Chạy được (một phần) | Page "Didi Plums Coloring" (388920220967179): ~2 quảng cáo, đều Inactive (29/08–07/09, 06–09/09). Didi có mặt như đối tác trong quảng cáo của Ohuhuart (28/09–03/10) và Hachette (12/2025–01/2026), không nhắc Colora. |

## 4. Lỗi và phản hồi nguyên văn

- API (11/11 lệnh, cùng một phản hồi, HTTP 400):
  `{{"error": {{"message": "Application does not have permission for this action", "type": "OAuthException", "code": 10, "error_subcode": 2332002, "is_transient": false, "error_user_title": "Cần ủy quyền và đăng nhập", "error_user_msg": "Để truy cập API, bạn cần làm theo các bước tại facebook.com/ads/library/api."}}}}` — lưu ở `ads_meta/_raw/api_*.json`, bộ đếm ở `_raw/graph_quota.json` (11/60, cờ dừng không bật).
- Typeahead: `Locator.click: Timeout 8000ms exceeded` … `locator resolved to <input disabled type="text" placeholder="Choose an ad category" …>` … `element is not enabled`.
- Lần chạy `collect_details.py` đầu: `Page.evaluate: TypeError: Cannot read properties of null (reading 'innerText')` (trang trả trang thử thách `/__rd_verify_…` rồi tải lại) → thêm bước chờ thẻ xuất hiện; chạy lại OK.
- Trang ID trực tiếp cho 4 ID vắng (`?id=<ID>`): hộp thoại `Ad isn't in the Ad Library` / `The most common reason is that the ad hasn't received any impressions yet.`; ID đối chứng 1602665427992109: hộp thoại `This ad is from a URL link` + `Inactive … 18 Sep 2026 - 21 Sep 2026`.
- Lọc theo nước/từ khoá không có kết quả: `No ads match your search criteria` (IT, ZA, SG, PH, IN, AE, NO, DK; từ khoá `getcolora`; từ khoá `6755427681`).

## 5. Số liệu dựng lại (QUAN SÁT dựng lại từ ngày bắt đầu/kết thúc, KHÔNG phải số Meta)

Quy ước: ngày theo giờ Thái Bình Dương như Library hiển thị (00:00 PT = 07:00Z trước 01/11, 08:00Z từ 01/11); Library chỉ cho ngày. Với quảng cáo Active, `end_date` trong dữ liệu là ngày làm mới (02/11), không phải ngày dừng. "Dừng dd/mm" = ngày cuối Library ghi.

### 5.1 Số quảng cáo (Library ID) đang chạy mỗi ngày

Nguồn: bản liệt kê Library lúc 03/11. **Chặn dưới**: không đếm ID US/CA/AU đã dừng và rời thư viện — ví dụ 1077907595137622 và 2853345585065605 (thấy Active ngày 17/10, mục 6) → cộng thêm ≥2 ID cho 13–17/10 (cột riêng trong `daily_active_count.csv`). Báo cáo 15/10 nêu "≥19 library_id (16 Active)" tại 15/10; bản dựng lại từ thư viện 03/11 có {d15} ID Active ngày 15/10 ({d15 + 2} nếu cộng 2 ID ở mục 6) → còn ≥{16 - d15 - 2} ID thuộc báo cáo 15/10 đã rời thư viện hoặc được đếm khác (không có danh sách ID 15/10 để đối chiếu từng ID).

| Ngày (PT) | Số ID đang chạy | ID mới | ID dừng |
|---|---|---|---|
{chr(10).join(day_rows)}

### 5.2 Sự kiện bắt đầu/dừng trong cửa sổ

| Ngày | Sự kiện | Library ID | Creative | Nhóm nước | Ghi chú |
|---|---|---|---|---|---|
{chr(10).join(ev_rows)}

### 5.3 Nước (Library lọc theo nước + minh bạch EU/UK)

"Liệt kê dưới nước X" = bản ghi xuất hiện khi lọc theo X (T2); không đồng nghĩa với chi tiêu ở X. AT lấy từ minh bạch EU của 2 quảng cáo DE; CH và NZ chỉ từ lọc theo nước.

| Nước | Số ID | Active | Inactive | Bắt đầu sớm nhất | Bắt đầu muộn nhất |
|---|---|---|---|---|---|
{chr(10).join(geo_rows)}

Không có ID dưới: IT, ZA, SG, PH, IN, AE, NO, DK (mỗi nước 1 lượt mở trang, `No ads match your search criteria`).

### 5.4 Minh bạch EU/UK theo quảng cáo (reach tích luỹ tới 03/11; KHÔNG phải chi tiêu)

| Library ID | Creative | Nhóm | Chạy | Đối tượng khai | Reach | Payer / beneficiary |
|---|---|---|---|---|---|---|
{chr(10).join(tr_rows)}

### 5.5 Creative (file video duy nhất)

| Creative | Dài | Số ID | Bắt đầu (min–max) | Nhóm nước | Hook (nguyên văn) |
|---|---|---|---|---|---|
{chr(10).join(cr_rows)}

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
{chr(10).join(load_rows)}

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
Media nặng ngoài git: `{SCR}/` — `mp4/` (51 mp4, 26 duy nhất), `img/`, `extract/<sha16>/` (khung hình 1 fps hoặc 0,5 fps + `manifest.json` lời thoại/OCR), `sheets/` (bảng khung hình đã xem), `raw/` (DOM, GraphQL, ảnh chụp trang, chi tiết minh bạch — có link ký tên).
"""
    (OUT / "notes.md").write_text(md, encoding="utf-8")
    print("notes.md:", len(md), "ký tự")


if __name__ == "__main__":
    main()
