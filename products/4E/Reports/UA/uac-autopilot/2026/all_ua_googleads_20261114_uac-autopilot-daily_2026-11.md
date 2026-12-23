# UAC Autopilot — báo cáo ngày 14/11/2026 (4English)

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-14
**Yêu cầu bởi:** Lịch chạy tự động - UAC Autopilot
**Phân tích bởi:** UAC Autopilot (engine tất định)
**Lượt chạy:** `4E-20261114T135244-ADHOC` · ADHOC · tạo lúc 2026-11-14 13:52
**Chế độ:** SHADOW (chỉ đề xuất) — control khai AUTO; máy không có khoá/danh sách người duyệt → SHADOW; máy không phải runner → chỉ báo cáo local; lượt dry_run: không ghi sổ, không email; hiệu lực SHADOW
**Nguồn dữ liệu:** CSV Google Ads trong Raw Data/UA/Paid Ads/Google Ads/: campaign_settings (3 file), campaign_daily (2 file), campaign_conv_action_daily (4 file), change_events (3 file), campaign_network_daily (2 file), adgroup_network_daily (2 file), conversion_action (1 file); dữ liệu tới 2026-11-13 (múi giờ Asia/Saigon)
**Scope:** Google Ads App campaign khai trong control file của sản phẩm; CPI = chi ÷ install Google (google_install_conversions), tiền VND
**So sánh với:** KPI CPI và kế hoạch tháng của từng ô (không so liền kỳ, không so chéo ô)

> **Chế độ chỉ đề xuất (P0.5 / SHADOW):** không có lệnh nào được thực thi. Mọi dòng dưới đây là đề xuất của engine để PIC chấm đồng ý/không.

## 0. Chốt (TL;DR — đọc 30 giây)

- **Tình hình:** 2 ô hợp lệ, chi tháng tới nay 38.199.980 VND = 48% trần tháng; VN · ios · install CPI tháng 11.600 so với KPI 11.500; VN · android · install CPI tháng 2.185 so với KPI 2.700.
- **Nguyên nhân chính:** Không có cờ P1 trong chẩn đoán D01–D22 của engine lượt này.
- **Cần quyết:** Không — giữ trạng thái, theo dõi CPI7 từng camp tới lượt sau.
- **Rủi ro lớn nhất:** Ô VN|ios|install: nhịp chi 1.81× kế hoạch — đóng băng mọi lệnh tăng; chi/ngày cần về 302924.61. Phần vượt 1047075.39/ngày không cắt được trên camp bot quản (camp người quản hoặc đã ở mức trước autopilot) — chủ camp xử lý..

## 1. Tóm tắt (Executive Summary)

Không có cờ P1/P2 trong lượt này — giữ trạng thái.

Hành động lượt này — Việc tay (MANUAL): 2.

## 2. Bảng số theo ô (tháng tới nay)

| Ô | Chế độ | Chế độ ô | Chi MTD (VND) | Trần tháng | Chi kế hoạch MTD | B (chi kỳ vọng ÷ phong bì) | CPI MTD | KPI CPI | Trần AUTO tCPA | Install MTD | Install kế hoạch MTD | Nhịp |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VN · ios · install | SHADOW | CPI_DOWN | 16.950.282 | 22.100.000 | 9.576.667 | 4,46 | 11.600 | 11.500 | 10.350 | 1.371 | 833 | 1,69 |
| VN · android · install | SHADOW | SCALE | 21.249.698 | 57.200.000 | 24.786.667 | 0,74 | 2.185 | 2.700 | 2.430 | 9.766 | 9.180 | 1,06 |

Trần AUTO tCPA = 0,90 × KPI CPI; B > 1 nghĩa là chi kỳ vọng vượt phong bì ngày. Install kế hoạch = trần tháng ÷ KPI CPI, chia theo số ngày đã qua.

## 3. Chi tiết

### 3.1 Đề xuất của engine (chưa chạy)

Không có đề xuất nào trong lượt này.

### 3.2 Việc tay (MANUAL — người làm trên giao diện)

| Mã | Ô | Camp | Luật | Thay đổi | Căn cứ (engine) | Kỳ vọng / mốc rà |
|---|---|---|---|---|---|---|
| GA-4E-20261114-02 | VN · android · install | `VN_4E_ngant_FO# andr` | `R9_ASSET` | Brief xoay asset (số asset 2026-10-31→2026-11-13): HEADLINE: 2 asset yếu nhưng phải giữ (chủ đề cốt lõi) — THÊM mới trước, chưa gỡ; MARKETING_IMAGE thay 1/6 (asset 296521674916); YOUTUBE_VIDEO thay 4/14 (asset 296561428914, 300398252559, 325260919270, 347195513116). Giữ, không gỡ (chủ đề cốt lõi của sản phẩm): HEADLINE asset 319900852798 — chưa đọc được chữ asset của camp — chưa kiểm được chủ đề cốt lõi; HEADLINE asset 319900852795 — chưa đọc được chữ asset của camp — chưa kiểm được chủ đề cốt lõi. Thêm asset mới trước khi gỡ, giữ đủ tỉ lệ khung. Định dạng thiếu: không. | kpi=2.700; cpi7=2.247; cpi7_lo80=2.159; cpi7_hi80=2.338 | spend_per_day trong — ngày 11-23, rà 2026-11-23 |
| GA-4E-20261114-01 | VN · ios · install | `VN_4E_ngant_FO# IOS` | `R9_ASSET` | Brief xoay asset (số asset 2026-10-31→2026-11-13): YOUTUBE_VIDEO thay 1/10 (asset 347195513116). Creative mỏi theo network: SEARCH_PARTNERS IPM -38%. Thêm asset mới trước khi gỡ, giữ đủ tỉ lệ khung. Định dạng thiếu: không. | kpi=11.500; cpi7=11.583; cpi7_lo80=10.591; cpi7_hi80=12.667 | spend_per_day trong — ngày 11-25, rà 2026-11-25 |

### 3.3 CẤM / bị chặn / lỗi

Không có.

### 3.4 Hết hạn / bị từ chối / bị thay thế

Không có.

### 3.5 Chất lượng user (R1, R3) — mức đo: CAMPAIGN

Chất lượng chấm trên cohort tuần 02/11–08/11/2026. Bảng GA4 kéo 1 lần/tuần (thứ Năm 13:45); kết luận này áp cho mọi ngày tới khi tuần sau được kéo.

Tỉ lệ gắn GA4/Google (user GA4 ÷ install Google tuần 02/11–08/11): camp 23087054828 0,47 · camp 23093002927 0,53 — chỉ dùng tương quan (không tracking chính xác được theo nguồn); dải [0,85–1,05] chỉ để tham khảo, không chặn. Cổng chỉ trượt khi tỉ lệ của một camp sụt dưới 0,50 × trung vị các tuần trước của chính camp đó (dấu hiệu gắn GA4 hỏng).

| Đơn vị | Trạng thái | Quy nguyên nhân | Tầng bằng chứng | n | Tuần cohort | Lý do |
|---|---|---|---|---:|---|---|
| ô VN · ios · install | THIẾU MẪU | NONE | T2 | 349 | 2026-11-02 | Gộp GA4 các camp của ô.; Tuần cohort 02/11: n = 349 < 500 — chưa gán trạng thái (THIẾU MẪU).; iOS: chất lượng chỉ để đề xuất, không tự hành động. |
| ô VN · android · install | CHƯA CÓ NỀN | NONE | T2 | 2.764 | 2026-11-02 | Gộp GA4 các camp của ô.; Nền chỉ có 1 tuần cohort (cần ≥ 4 trong 8 tuần trước) — CHƯA CÓ NỀN. |
| camp 23087054828 | THIẾU MẪU | NONE | T2 | 349 | 2026-11-02 | Tỉ lệ gắn camp GA4 26% < 85% nhưng cấp ô không có số (CHƯA CÓ NỀN) — dùng chất lượng GA4 của chính camp, chỉ mang tính tương quan.; Tuần cohort 02/11: n = 349 < 500 — chưa gán trạng thái (THIẾU MẪU).; iOS: chất lượng chỉ để đề xuất, không tự hành động.; Tỉ lệ gắn GA4/Google 0,47 ngoài dải [0,85–1,05] → kết luận chỉ mang tính tương quan. |
| camp 23093002927 | CHƯA CÓ NỀN | NONE | T2 | 2.764 | 2026-11-02 | Tỉ lệ gắn camp GA4 57% < 85% nhưng cấp ô không có số (CHƯA CÓ NỀN) — dùng chất lượng GA4 của chính camp, chỉ mang tính tương quan.; Nền chỉ có 1 tuần cohort (cần ≥ 4 trong 8 tuần trước) — CHƯA CÓ NỀN.; Tỉ lệ gắn GA4/Google 0,53 ngoài dải [0,85–1,05] → kết luận chỉ mang tính tương quan. |

### 3.6 Khả thi KPI theo ô (sàn volume, xem lại KPI)

| Ô | Trạng thái | CPI 14 ngày (VND) | Cận dưới 80% | KPI dùng | KPI control | Install/ngày (7 ngày) | Mốc | Sàn | Ngày không khả thi liên tục | Giữ ở sàn | Thiếu tiêu |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| VN · ios · install | khả thi | 12.158 | 11.760 | 11.500 | 11.500 | 117,4 | 104,1 | 52,1 | 0 | không | không |
| VN · android · install | khả thi | 2.171 | 2.144 | 2.700 | 2.700 | 726,4 | 734,0 | 367,0 | 0 | không | không |

Sàn volume = mức install/ngày tối thiểu của ô (mặc định một nửa mốc trước lần siết đầu tiên); lệnh giảm làm volume rơi dưới sàn thành việc tay, trừ khi CPI vượt trần chống đốt tiền. Máy không bao giờ tự nâng KPI: mọi phương án xem lại KPI cần người duyệt.

### 3.7 LTV/CAC theo thị trường (phanh giá trị trần chi)

Sản phẩm chưa khai phanh giá trị LTV/CAC (khối `value_guard` trong control) — trần chi chỉ theo kế hoạch tháng.

### 3.8 Chủ đề cốt lõi trong chữ quảng cáo (product_core)

File đặc tính cốt lõi: trạng thái DRAFT (bản nháp — người chốt rà rồi đổi sang FINAL); 1 chủ đề, 4 nhóm chữ cấm.

Chưa có dữ liệu chữ asset của camp nào (asset_content kéo thứ Hai) — chưa đếm được độ phủ.

### 3.9 Chữ quảng cáo đã thay

Chưa camp nào bật đòn thay chữ (control: `text_assets` trong allowed_levers + `text_languages`). Ảnh/video luôn chỉ là gợi ý cho người làm.

### 3.10 Camp đang đóng băng

Không có camp nào đang đóng băng.

### 3.11 MDE theo camp (mức thay đổi CPI7 nhỏ nhất phát hiện được)

| Camp | Ô | MDE CPI7 | Install/ngày | Install 7 ngày | CPI7 |
|---|---|---:|---:|---:|---:|
| `VN_4E_ngant_FO# andr` | VN · android · install | 10% | 737,0 | 5.085 | 2.247 |
| `VN_4E_ngant_FO# IOS` | VN · ios · install | 25% | 102,1 | 822 | 11.583 |

MDE cao = camp ít install, thay đổi CPI nhỏ hơn mức này là nhiễu (n nhỏ).

### 3.12 Theo dõi đề xuất cũ (mục tiêu / kết quả / kết luận)

Chưa có đề xuất nào tới mốc rà.

### 3.13 Cờ chẩn đoán của engine

| Ưu tiên | Mã | Ở đâu | Nội dung | Số |
|:---:|---|---|---|---|
| P3 | D01 | camp 23087054828 · VN_4E_ngant_FO# IOS | Bị giới hạn ngân sách | managed=True; u7=1,07; budget=1.350.000; spend_avg7=1.444.257 |
| P3 | D01 | camp 23093002927 · VN_4E_ngant_FO# andr | Bị giới hạn ngân sách | managed=True; u7=1,05; budget=1.560.000; spend_avg7=1.638.601 |
| P3 | D02 | camp 23087054828 · VN_4E_ngant_FO# IOS | Bị target ràng buộc | managed=True; b=1,06; tcpa=11.515; cpi14=12.158 |
| P3 | D03 | camp 23093002927 · VN_4E_ngant_FO# andr | Vượt chỉ tiêu (slack): CPI thấp hơn hẳn tCPA | managed=True; b=0,76; tcpa=2.868; cpi14=2.171 |
| P3 | D06 | camp 23093002927 · VN_4E_ngant_FO# andr | tCPA lệch thực tế quá ngưỡng | managed=True; cpi7=2.247; tcpa=2.868; gap=−0,22 |
| P3 | D11 | camp 23087054828 · VN_4E_ngant_FO# IOS | Creative mỏi: IPM giảm trong cùng network, CPM gần như đứng yên | managed=True |
| P3 | D12 | camp 23087054828 · VN_4E_ngant_FO# IOS | Asset yếu/thiếu | managed=True |
| P3 | D12 | camp 23093002927 · VN_4E_ngant_FO# andr | Asset yếu/thiếu | managed=True |

### 3.14 Diễn giải của Claude (chữ diễn giải, không phải số của engine)

<!-- uac-narrative:start -->
_Lượt này không có diễn giải của Claude; báo cáo chỉ gồm số của engine._
<!-- uac-narrative:end -->

## 4. Note

- Số trong báo cáo do engine tất định tính từ CSV đã kéo; chữ diễn giải của Claude không bao giờ thành tham số ghi.
- CPI tính trên ngày đã chín (D-2, iOS D-4) theo múi giờ tài khoản; CI 80% quasi-Poisson; R1/R3 đếm người theo cohort, chỉ chấm khi n đủ ngưỡng của policy.
- Cổng toàn vẹn: đạt 10 phép kiểm.
- Cảnh báo P1 `PACE_OVERSPEND`: Ô VN|ios|install: nhịp chi 1.81× kế hoạch — đóng băng mọi lệnh tăng; chi/ngày cần về 302924.61. Phần vượt 1047075.39/ngày không cắt được trên camp bot quản (camp người quản hoặc đã ở mức trước autopilot) — chủ camp xử lý..

| Khoảng trống | Nguồn lấy | Vì sao |
|---|---|---|
| ghi chú lượt chạy | engine | product_core: status DRAFT — bản nháp máy dựng, chưa có người chốt |
| ghi chú lượt chạy | engine | product_core: chưa khai keyword bảo vệ nào (`protected_keywords` rỗng) — chỉ chủ đề được giữ |
