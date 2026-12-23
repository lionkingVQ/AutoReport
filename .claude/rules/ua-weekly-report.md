---
paths:
  - "scripts/ua_weekly/**"
  - "products/*/Reports/UA/weekly/**"
  - "Reports/UA/weekly/**"
---

# Báo cáo tuần UA — luật khi đụng vào bộ dựng

> Path-scoped rule — tự nạp khi Claude đụng `scripts/ua_weekly/**` hoặc `Portfolio/Reports/UA/weekly/**`.
> Hợp đồng cấu trúc đầy đủ: [`.claude/skills/_shared/ua-weekly-report-structure.md`](../skills/_shared/ua-weekly-report-structure.md).

---

## Sáu điều phải nhớ trước khi sửa bất cứ gì

1. **Cấu trúc báo cáo này ĐÃ KHOÁ** (Leader MKT chốt 22/08/2026: *"report này sẽ được làm hàng tuần nên cấu trúc cần được đồng nhất"*). Nội dung tuần đi vào `Portfolio/Reports/UA/weekly/<tuần>/week-notes.json`, **không đi vào code**. Sửa `scripts/ua_weekly/*.py` để thêm một dòng nội dung của tuần = phá cấu trúc.

2. **Cấu trúc trang khai ở ĐÚNG MỘT chỗ**: hằng `SECTIONS` trong `scripts/ua_weekly/render.py`. Khung mục của cả ba tab sinh ra từ đó (`render.view_html`), cổng kiểm nhập điểm neo từ đó (`render.anchors()`). Đổi cấu trúc = sửa `SECTIONS` **và** `.claude/skills/_shared/ua-weekly-report-structure.md`, rồi chạy `run.py` + `selftest.py`. **Không còn danh sách `ANCHORS` gõ tay** — trước đây có ba bản chép tay và hai bản không ai đọc.

2.5. **Một tài khoản quảng cáo chạy cho NHIỀU app** → khoá của `paid_ops` / `paid_short` phải mang **mã sản phẩm** (`SẢNPHẨM|thị trường|store|kênh`). Thiếu chiều đó thì thao tác của app A hiện trên báo cáo của app B mà không có gì báo lỗi (đã mắc, sửa 22/08/2026).

3. **Luật bằng chứng của bảng "Thao tác đã triển khai"**: chỉ nhận thứ có **bản ghi cài đặt** (giá trị cũ → mới, hoặc dấu vết người thao tác để lại), và **phải có cột "Nguồn bản ghi"**. Thứ suy từ chỉ số xuống khối quan sát, nhãn nói rõ là quan sát (`Chi tiêu đổi −x%`, không phải `Giảm ngân sách x%`). Chi tiêu về 0 có thể là hết ngân sách / nền tảng ngừng phân phối / **gián đoạn thanh toán** — bản ghi không nói được ý định. Cổng kiểm áp luật này cho **mọi tab có bảng thao tác** (bản cũ chỉ soi tab Paid).

4. **Chạy xong phải xanh cổng kiểm ba tầng**: `python scripts/ua_weekly/run.py --week <tuần> --check`. Cổng đỏ → không có `gate.json`, có `GATE-FAILED.md`, và hook `scripts/ua_weekly_gate_guard.py` chặn không cho đăng.

5. **Sửa gì trong `scripts/ua_weekly/` cũng phải chạy lại `selftest.py --week <tuần>`** — bộ này đục lỗ có chủ ý rồi đòi cổng phải kêu (36 phép kiểm, 6 nhóm, trong đó 3 phép riêng cho tab Overview). Phải 0 điểm chưa đạt.

6. **Chỉ số dẫn xuất tính ở TẦNG DỮ LIỆU, không tính trong `render.py`.** Mọi CR / CPI / Δ / tỷ trọng / quy đổi tỷ giá / chuẩn hoá kỳ phải nằm sẵn trong `*_slices.json`. Renderer còn giữ một số phép tính cũ — đừng thêm phép mới vào đó.

7. **Danh sách thị trường do DỮ LIỆU của kỳ quyết, không phải hằng số 5 nước.**
   `common.resolve_market_pool(P)` giải danh sách một lần cho mỗi kỳ (đủ thị trường core + top 12 kỳ
   này + top 12 kỳ so sánh, trần 15 dòng, rổ gộp `Other`/`ZZ` không được ứng cử), ghim vào tiến
   trình, và **ghi vào cả ba file lát** (`_markets`) để báo cáo danh mục dùng ĐÚNG danh sách đó. Mọi
   chỗ gộp `Other` đi qua **một** hàm `common.market_of` — bốn bản chép trước đây là cách chắc nhất
   để hai spine gộp theo hai luật khác nhau. Cổng kiểm đỏ khi ba file khai ba danh sách, khi không
   file nào khai, hoặc khi một lát mang thị trường ngoài danh sách.

8. **Nhãn chỉ số lấy từ sổ khai `config/portfolio_metrics.json`** qua `scripts/metric_labels.py`
   (`label_en` để hiện, `label_vi` để chú nghĩa) — một bộ từ vựng cho cả họ báo cáo UA. **Khoá trong
   sổ khai là TÊN CỘT Business Metrics**, 6 script khác tra theo khoá đó nên chỉ được THÊM `label_en`,
   tuyệt đối không đổi khoá. `CLAUDE.md` §Audience: thuật ngữ marketing **giữ tiếng Anh**.

## Năm bẫy dữ liệu đã trả giá

- **Đừng lấy "file mới nhất"** trong thư mục dữ liệu: có cả bản pull dài và bản pull ngắn cho một đợt kiểm; sắp theo tên thì bản ngắn đứng sau và chuỗi 8 tuần mất nửa lịch sử. Dùng `common.pick_daily(pattern, từ, đến)`.
- **Đừng sắp file theo GIỜ SỬA FILE.** `git pull` / `git checkout` đặt lại giờ sửa, nên cùng một commit + cùng bộ dữ liệu ra số khác trên máy khác mà không có gì báo. Thư mục App Store Connect có tới 8 bản xuất chồng cửa sổ nhau cho một chỉ số. Dùng `common.name_order()` (đọc cửa sổ ngày từ **tên** file).
- **Cửa hàng CHỐT LẠI số của những ngày đã qua** trong bản xuất "ongoing" → dựng lại tuần cũ ra số khác bản in trước. Sổ nguồn `data_manifest.json` ghi mã băm từng file và danh sách `restated`; từ 06/10/2026 trang KHÔNG còn hiện dòng cảnh báo này (khối "Nguồn dữ liệu" đã bỏ, xem `../skills/_shared/ua-weekly-report-structure.md` §2.1) — vẫn phải tự tra `data_manifest.json.restated` khi nghi ngờ số lệch giữa hai lần dựng, đừng mặc định trang sẽ tự báo.
- **Mốc "số có đến ngày X" KHÔNG gõ tay** — nó sinh từ sổ nguồn. Dòng người viết trong `week-notes.sources` chỉ nói **cách đọc** nguồn; gõ thêm một mốc nữa là có hai mốc trái nhau trên cùng trang (đã mắc: dòng người viết cũ hơn dữ liệu 15 ngày). Cổng kiểm bắt dòng người viết ghi mốc cũ hơn dữ liệu quá 7 ngày.
- **Thư mục portfolio ASA trộn hai độ hạt** (file theo ngày và file gộp theo tháng, cùng có cột `period_start`) → loại file dưới 10 mốc ngày.
- **File portfolio là cửa sổ 14 ngày chồng nhau** → chống đếm trùng theo khoá dòng.

## Một bẫy code

Trạng thái tích luỹ cấp module (`ROWS`, `SRC_FILES`, `PICKED`… trong `build_paid.py`) phải **xoá sạch đầu mỗi `main()`**. Gọi `main()` lần thứ hai trong cùng tiến trình mà không xoá thì số cộng dồn — và "dựng lại ra kết quả giống nhau" là điều kiện để mọi so sánh về sau có nghĩa. `selftest.py` nhóm A canh đúng chỗ này.

## Tab Overview — năm luật không phá

Tab này ghép hai nửa của **cùng một lát** (không phải bảng tổng cả danh mục):

1. **Chỉ dùng số pull trực tiếp** (cửa hàng + kênh quảng cáo), KHÔNG đọc sổ nội bộ. Hai store ngược hướng: **Play** cột `Daily Device Installs` cho TỔNG → tự nhiên = tổng **−** lượt cài các kênh (số dư); **App Store** cho TỰ NHIÊN trực tiếp → tổng = tự nhiên **+** lượt cài các kênh. Phải là cột đếm theo **thiết bị** vì kênh quảng cáo cũng đếm theo thiết bị; lấy cột theo tài khoản Google thì User Ads vượt tổng. (Đã đo: cột theo tài khoản = `New User` của sổ nội bộ; `User tổng` của sổ = New + Returning, mà Returning không có trong đường xuất tự động.)
2. **KHÔNG trừ gì khỏi số của Apple** — bản pull qua API đã ở mức tự nhiên, trừ nữa là trừ hai lần (có tiền lệ ra số âm). Lượt cài của kênh ngoài Apple nằm trong nguồn "giới thiệu app/web" của Apple → **đối chiếu hai con số, không trừ**.
2c. **Số ngày hai kỳ lệch thì so THEO NGÀY** (bản pull của một kênh ngắn hơn tuần; so tổng ra âm giả −14%), và nói rõ trên trang.
3. **Kỳ chưa đo được User Organic thì KHÔNG có User tổng** — để trống, không lấy 0 làm số tự nhiên.
4. **Tiền quy về một đơn vị** ở tab này (tab Paid vẫn giữ đơn vị gốc), có ghi rõ đã quy đổi.
5. **Cộng hưởng / lấn nhau chỉ ra cờ + phép thử**, không phán nhân quả từ một tuần.

Hai bẫy phải in kèm khi xảy ra: kênh tự báo **vượt** số cửa hàng — chỉ có ở Android, do cách gán thị trường khác nhau, in kèm mốc mức sản phẩm; và bản pull của kênh **ngắn hơn tuần** (User Ads thiếu → số dư phồng, dòng kênh mang nhãn `N/7 ngày`). Riêng iOS còn một giới hạn phải in: lượt cài do quảng cáo của kênh khác Apple nằm lẫn trong User Organic của Apple, nên phần chồng lấn bị đếm hai lần khi cộng ra tổng.

## Tab Paid Ads — bốn luật không phá

Mỗi kênh giữ **đơn vị tiền gốc** (không quy đổi trong bảng, không dòng tổng tiền) · **không so kênh với kênh** · **không đối chiếu sổ nội bộ trong phần phân tích** (báo cáo để tối ưu từng kênh) · **chỉ chiến dịch mục tiêu lượt cài** (branding bị loại, khai ở `week-notes.excluded_campaigns`).
