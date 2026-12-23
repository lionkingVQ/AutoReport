# `scripts/ua_auto/` — Báo cáo UA tự động (Artifact 2 tầng)

> **Loại:** công cụ dòng lệnh. Điều phối bởi skill `.claude/skills/ua-weekly-auto/`.
> Số + phân tích **tái dùng** engine `scripts/ua_weekly` (KHÔNG tính lại cách đo); bộ này chỉ
> lo KHUNG THỜI GIAN riêng của báo cáo, tự điền notes suy-ra-được, và render Artifact 2 tầng.

## Vì sao tách khỏi ua_weekly
`ua_weekly` là report 3 tab (Overview·ASO·Paid) **cấu trúc đã khoá**, tuần ISO (T2→CN). Yêu cầu
mới (Leader 18/09/2026): tuần **CN→T7**, tự cắt tại ngày-đủ-số, so **đúng các thứ tuần trước** +
YoY, trình bày **2 tầng** (tổng theo nhóm ngôn ngữ + chi tiết dự án) dạng **Artifact tương tác**,
ASO tách bản tháng. Khác đủ để có bộ riêng, nhưng **tái dùng builder + cách đo** của ua_weekly.

## File
| File | Vai |
|---|---|
| `window.py` | Tính khung: CN→ngày-đủ-số · liền kỳ cùng-thứ-tuần-trước · YoY. Dò "ngày đủ số" bằng `refresh_data.py --check` (tái dùng bộ dò độ phủ). |
| `run.py` | Điều phối: khung → (pull) → tự điền week-notes → build 3 chặng lát (khung `aln:`) → render. |
| `render_artifact.py` | Đọc `{ov,paid,aso}_slices.json` → HTML Artifact 2 tầng (tổng theo nhóm ngôn ngữ + chi tiết dự án). Chỉ TRÌNH BÀY, không tính lại. |

## Chạy
```bash
python scripts/ua_auto/window.py --mode weekly --products active --dry-run   # xem khung + độ phủ
python scripts/ua_auto/run.py --mode weekly --focus <MÃ> --pull              # build lát + render nháp
python scripts/ua_auto/run.py --reuse <label> --analysis <file.json>         # render lại kèm phân tích AI
python scripts/ua_auto/run.py --mode monthly-aso --focus <MÃ> --pull         # bản tháng ASO
python scripts/ua_auto/run.py --mode weekly --focus <MÃ> --window 2026-09-06:2026-09-10  # ép khung
```
Ra: `Portfolio/Reports/UA/weekly/<label>/ua-auto-report.html` (+ `{ov,paid,aso}_slices.json`, `week-notes.json`).

## Khung thời gian (period aligned)
`scripts/ua_weekly/period.py` có thêm chế độ **bổ sung** `aln:CN:ngày-đủ-số` (constructor
`from_aligned`) — cur = khoảng đó, pop = ĐÚNG các thứ tuần trước, yoy = cùng ngày năm ngoái.
Bốn trường `pop_s/pop_e/yoy_s/yoy_e` chỉ ghi đè khi dùng `aln:`; ISO/range **không đổi hành vi**
(đã chứng minh: selftest ua_weekly ra kết quả giống hệt trước/sau khi thêm).

## Cạm bẫy đã trả giá
- **Builder chạy standalone cần `scripts/` trên PYTHONPATH** (chúng import `product`/`registry`).
  `run.build_slices` set sẵn; gọi tay thì thêm `PYTHONPATH=scripts:scripts/ua_weekly`.
- **Build stage đòi `week-notes.json` hợp lệ.** `run.ensure_notes` tự điền trường suy-ra-được
  (report_date, requested_by, FX từ cache `Raw Data/FX/usdvnd_daily.csv`, sources, seasonal
  none_reason). Narrative + thao tác-có-bản-ghi để trống cho AI/người bổ — KHÔNG bịa.
- **Khung dùng chung = min độ phủ toàn danh mục** (một app data cũ kéo lùi cả report). Trong
  production `--pull` làm độ tươi hội tụ (~D-5 do Play install). Snapshot chưa pull → khung lùi
  về tuần đủ số gần nhất, đúng thiết kế "không so thiếu số".
- **FX đọc từ cache, không gọi mạng** (fx_rate.py cần `requests`; cache bền hơn cho nhịp tự động).
