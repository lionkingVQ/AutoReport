# `scripts/ua_weekly/` — Bộ dựng báo cáo tuần UA (Overview + ASO + Paid Ads)

> **Loại:** công cụ dòng lệnh · **Cấu trúc báo cáo khoá cứng tại đây.**
> Hợp đồng cấu trúc (mục nào, cột nào, luật bằng chứng nào) đọc ở
> [`.claude/skills/_shared/ua-weekly-report-structure.md`](../../.claude/skills/_shared/ua-weekly-report-structure.md).

---

## Chạy

```bash
python scripts/ua_weekly/notes.py --new 2026-W29    # mở sổ ghi chú tuần mới
python scripts/ua_weekly/notes.py --check 2026-W29  # soi sổ ghi chú đủ + đúng chưa
python scripts/ua_weekly/run.py   --week 2026-W29   # dựng cả 7 chặng + tự kiểm 3 tầng
python scripts/ua_weekly/run.py   --week 2026-W29 --check         # chỉ kiểm lại
python scripts/ua_weekly/run.py   --week 2026-W29 --no-deep       # bỏ tầng soi trang thật
python scripts/ua_weekly/run.py   --week 2026-W29 --slices 8      # soi 8 lát đầu (nhanh)
python scripts/ua_weekly/run.py   --week 2026-W29 --product MJ    # đổi sản phẩm focus
python scripts/ua_weekly/run.py   --week 2026-W29 --only render   # dựng lại một chặng
python scripts/ua_weekly/period.py 2026-W29                       # xem 3 kỳ so sánh
python scripts/ua_weekly/selftest.py --week 2026-W29  # chứng minh cổng kiểm biết ĐỎ
```

Không truyền `--week` → lấy **tuần ISO vừa kết thúc**.

Mọi file ra nằm ở `Portfolio/Reports/UA/weekly/<tuần>/`.

## Trong thư mục có gì

| File | Vai |
|---|---|
| `run.py` | chạy cả 7 chặng theo thứ tự + **cổng kiểm 3 tầng** + ghi dấu niêm phong |
| `gate.py` | **cổng kiểm**: T1 khuôn · T2 dữ liệu · T3 mở trang bằng trình duyệt soi từng lát của cả ba tab |
| `selftest.py` | **chứng minh cổng biết ĐỎ** — 36 phép kiểm, 6 nhóm (tất định · khuôn · dữ liệu · sổ ghi chú · mốc độ phủ) |
| `manifest.py` | **sổ nguồn** một tuần: file nào đã đọc, mã băm, mốc ngày; phát hiện số bị chốt lại |
| `period.py` | mã tuần ISO → `cur` / `pop` (liền kỳ) / `yoy` (cùng tuần ISO năm trước) / 8 tuần trend |
| `notes.py` | đọc + tạo + **soi nội dung** sổ ghi chú tuần (`week-notes.json`); thiếu/sai là dừng |
| `common.py` | đường dẫn, registry, số kiểu Việt/Anh, **`pick_daily`** chọn bản pull phủ được kỳ, **`name_order`** sắp file tất định theo tên |
| `build_aso.py` | tầng số tab ASO → `aso_slices.json` |
| `build_paid.py` | tầng số tab Paid Ads → `paid_slices.json` |
| `build_ov.py` | tầng số tab Overview — ghép hai nửa thành User tổng → `ov_slices.json` |
| `ops_aso.py` | thao tác gian hàng vs sự kiện ngoài → `aso_ops.json` |
| `ops_paid.py` | thao tác có bản ghi vs quan sát từ chi tiêu → `paid_ops.json` |
| `short_paid.py` | câu vì-sao / hụt-được-ở-đâu từng lát → `paid_short.json` |
| `render.py` | **cấu trúc trang HTML** → `weekly-ua-report.html` |

## Đọc nguồn nào lúc chạy

- `config/projects.json` + `config/markets.json` (qua `scripts/registry.py`) — mã dự án, danh sách thị trường, tên hiển thị. **Không nhúng cứng tên sản phẩm hay mã thị trường trong thư mục này.**
- `Raw Data/UA/ASO/**` — bản xuất App Store Connect + Play Console (giao diện, tự động, GCS).
- `Raw Data/UA/Paid Ads/**` — bản pull ASA, Google Ads (gồm `change_history`), Meta, TikTok.
- `Portfolio/Reports/UA/weekly/<tuần>/week-notes.json` — nội dung riêng của tuần.

## Dấu vết nguồn `_provenance` — hợp đồng với bên đọc lát

Cả ba file lát (`aso_slices.json` · `paid_slices.json` · `ov_slices.json`) mang một khối
`_provenance` ở cấp cao nhất, ghi **danh tính tập file thô** đã thật sự đọc để dựng ra lát
đó. Bên hạ nguồn (báo cáo danh mục `scripts/ua_portfolio/`) đọc khối này để biết lát còn
mới hay đã cũ — trước đây nó chỉ hỏi được "ba file lát có tồn tại không", nên lát dựng bằng
bộ mã cũ từ một tập nguồn hẹp hơn vẫn qua cổng và vẫn ghi đè 54 bảng bằng số cũ.

| Khoá | Kiểu | Nghĩa |
|---|---|---|
| `schema` | `int` | số hiệu khuôn, hiện là `1` |
| `stage` | `str` | chặng dựng ra lát: `build_aso` · `build_paid` · `build_ov` |
| `built_at` | `str` | giờ dựng, ISO-8601 có múi giờ. **Trường duy nhất đổi giữa hai lượt dựng cùng dữ liệu** — mọi phép so tất định phải bỏ nó ra |
| `weekly_rev` | `str \| null` | `git rev-parse HEAD:scripts/ua_weekly` — băm CÂY của riêng gói dựng, không phải HEAD cả kho. `null` = không hỏi được git |
| `weekly_dirty` | `bool \| null` | gói dựng có đang sửa dở lúc dựng không |
| `hash` | `str` | `"sha256-lf"` — băm **sau khi chuẩn hoá xuống dòng** |
| `n_files`, `bytes` | `int` | số file và tổng số byte đã chuẩn hoá |
| `files` | `list[dict]` | sắp theo `path`; mỗi mục: `path` (`str`, tương đối gốc kho, dấu `/`) · `bytes` (`int`, **sau** chuẩn hoá) · `bytes_raw` (`int`, trên đĩa máy dựng) · `sha256_lf` (`str`, 64 ký tự) · `kind` (`str`, họ nguồn) |
| `inherits` | `list[str]` | chỉ có ở `ov_slices.json`: hai file lát mà số của nó thừa hưởng |

**Tập nguồn đầy đủ của một kỳ = HỢP `files` của cả ba file lát** (`manifest.provenance_files`).
`build_ov` chỉ liệt kê phần nó tự đọc.

**Băm phải chuẩn hoá xuống dòng — băm nguyên byte là vô dụng ở đây.** Kho thô nằm trong git
và `git checkout` viết lại đầu dòng theo cấu hình từng máy: đo 26/08/2026 trên bản kê nguồn
kỳ 2026-07, **534/726 nguồn lệch kích thước thuần tuý vì CRLF↔LF, 0 nguồn đổi nội dung thật**.
Dùng `common.sha256_lf`, đừng dùng `common.sha256_of`.

Đối chiếu lát ↔ kho thô: `manifest.verify_provenance(<thư mục kỳ>)` → `khớp` · `lệch` ·
`không xác minh được` (lát cũ chưa có sổ). **Ba giá trị, không hai** — chưa có sổ thì không
được coi là khớp. Kết quả được ghi vào `gate.json` (khoá `provenance` + `provenance_chi_tiet`)
để bản đã xuất tự mang theo bằng chứng, chứ không chỉ trôi qua màn hình. Tầng này **không**
làm cổng đỏ: nó nói về độ tươi của số, không phải về hợp đồng cấu trúc.

## Ba luật khi sửa

1. **Nội dung của một tuần KHÔNG được đi vào code.** Cần nói thêm gì về tuần này → `week-notes.json`.
2. Đổi cấu trúc (thêm/bớt mục, đổi cột, đổi nhãn) → sửa hằng **`SECTIONS` trong `render.py`** (nguồn duy nhất: khung trang sinh từ đó, điểm neo cổng kiểm nhập từ đó) **và** file hợp đồng cấu trúc, rồi chạy `run.py`.
3. **Chạy lại `selftest.py --week <tuần>`, phải 0 điểm chưa đạt.** Cổng xanh không nói gì nếu chưa chứng minh nó biết đỏ.
4. **Chỉ số dẫn xuất tính ở TẦNG DỮ LIỆU, không tính trong `render.py`.** Mọi CR / CPI / Δ / tỷ trọng / quy đổi tỷ giá / chuẩn hoá kỳ phải nằm sẵn trong `*_slices.json`. Renderer còn giữ một số phép tính cũ — đừng thêm phép mới vào đó.

## Bẫy đã trả giá

- **"File mới nhất" là bẫy.** Thư mục dữ liệu có cả bản pull dài (`2025-01-01 → nay`) và bản pull ngắn cho một đợt kiểm (`2026-07-01 → 2026-07-20`); sắp theo tên thì bản ngắn đứng sau và chuỗi 8 tuần lặng lẽ mất nửa lịch sử. Dùng `common.pick_daily(pattern, từ, đến)`.
- **"Giờ sửa file" là bẫy nặng hơn.** `git pull` đặt lại giờ sửa → cùng commit, cùng dữ liệu, máy khác ra số khác mà không có gì báo. Thư mục App Store Connect có tới 8 bản xuất chồng cửa sổ nhau cho một chỉ số. Dùng `common.name_order()`.
- **Cửa hàng chốt lại số của ngày đã qua** trong bản xuất "ongoing" → dựng lại tuần cũ ra số khác. `manifest.py` ghi mã băm từng file và in `⟳ nguồn bị ghi lại`; trang hiện dòng đỏ ở phần Nguồn dữ liệu.
- **Mốc "số có đến ngày X" KHÔNG gõ tay.** Nó sinh từ sổ nguồn; dòng người viết trong `week-notes` chỉ nói cách đọc nguồn. Gõ tay thêm một mốc nữa là có hai mốc trái nhau trên cùng trang (đã mắc: dòng người viết cũ hơn dữ liệu 15 ngày).
- **Trạng thái tích luỹ cấp module phải xoá đầu mỗi `main()`** — gọi hai lần trong một tiến trình mà không xoá thì số cộng dồn, và phép kiểm "dựng lại ra kết quả giống nhau" đỏ.
- **Thư mục portfolio ASA trộn hai độ hạt**: file theo ngày và file gộp theo tháng, cả hai đều có cột `period_start`. File dưới 10 mốc ngày bị loại, nếu không một tháng bị cộng vào một tuần.
- **Các file portfolio là cửa sổ 14 ngày chồng nhau** → phải chống đếm trùng theo khoá dòng.
- **Chi tiêu giảm ≠ giảm ngân sách.** Xem §3 của file hợp đồng cấu trúc.
- **Một tài khoản quảng cáo chạy cho nhiều app** → mọi khoá của phần paid (`paid_ops`,
  `paid_short`) phải mang **mã sản phẩm**. Thiếu chiều đó thì thao tác của app A hiện trên
  báo cáo của app B, trông hoàn toàn hợp lý (đã mắc, sửa 22/08/2026).
- **Không cộng số của cửa hàng với số kênh tự báo.** Hai bên đếm khác nhau: cửa hàng đếm
  người cài mới theo nước của tài khoản, kênh đếm theo quy công của mình và theo thị trường
  ghi trong tên chiến dịch. Chỉ tab Overview được ghép, theo đúng công thức ở §2.5 hợp đồng.
- **Kỳ chưa đo được phần tự nhiên thì không có User tổng.** Lấy 0 làm số tự nhiên sẽ ra một
  "tổng" trông hợp lý và mọi so sánh cùng kỳ thành rác.
