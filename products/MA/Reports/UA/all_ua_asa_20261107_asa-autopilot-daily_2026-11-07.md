# ASA Autopilot — báo cáo ngày Mazii 07/11/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-11-07
**Yêu cầu bởi:** Lịch chạy tự động ASA Autopilot (người nhận khai ở control file của sản phẩm)
**Phân tích bởi:** ASA Autopilot — engine `scripts/asa_autopilot/` (số và lý do do máy sinh tất định từ dữ liệu + sổ máy)
**Period so sánh:** luỹ kế tháng 01/11–05/11 so với KPI CPI và ngân sách tháng; dữ liệu tới 05/11/2026 (trễ theo múi giờ org)
**Nguồn dữ liệu:** `products/MA/Raw Data/UA/Paid Ads/Cleaned` · `products/MA/Raw Data/UA/Paid Ads/ASA` · `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio` · `products/MA/Raw Data/Product Performance Metrics/2026` · `products/MA/Raw Data/Business Metrics/2026` · sổ máy `Audited/asa-autopilot/ledger/`
**Scope:** Apple Search Ads của MA, mọi thị trường và loại camp máy quản; tiền USD; CPI = Spend ÷ Install. Mode LIVE (mô phỏng LIVE, client giả).

---

## 0. Chốt

- **Tình hình:** luỹ kế tháng 2.037 Install, CPI 0,21 USD (KPI 0,23 USD), Spend 427,89 USD; dự phóng cuối tháng 102% ngân sách — vượt mức đang được phép 100% — máy cắt (R7).
- **Máy đã làm:** 32 thay đổi (đã ghi qua client GIẢ (chạy khô, không đụng Apple Ads)); 0 chờ duyệt; 4 bị chặn/hoãn.
- **Cần quyết:** Không — máy giữ nhịp trong mức tự vượt, theo dõi CPI luỹ kế tháng tới hết tháng.
- **Rủi ro lớn nhất:** Cổng toàn vẹn 'perf' trượt: productPerf iOS tới 2026-10-25 (trần trễ 3 ngày) — chỉ phanh/giảm.

## 1. Thẻ chỉ số

| Kỳ | Install | CPI | Spend | CPI so với KPI |
|---|---:|---:|---:|---:|
| Ngày dữ liệu cuối (05/11) | 440 | 0,22 USD | 97,23 USD | ×0,96 |
| 7 ngày | 2.681 | 0,21 USD | 557,58 USD | ×0,91 |
| Luỹ kế tháng | 2.037 | 0,21 USD | 427,89 USD | ×0,91 |

| Nhịp ngân sách | Giá trị |
|---|---:|
| Ngân sách tháng (kế hoạch) | 2.600,00 USD |
| Spend dự phóng cuối tháng | 2.663,49 USD (102%) |
| Bậc hiện tại | vượt mức đang được phép 100% — máy cắt (R7) |
| Mức tự vượt / đang được phép / trần cứng | 100% / 100% / 150% |
| Chế độ tháng | CUT |
| Quỹ thử nghiệm đã dùng | 0,00 USD / 260,00 USD |

| Thị trường · loại camp | Install | CPI | Spend | KPI nội bộ ô | CPI biên |
|---|---:|---:|---:|---:|---:|
| HK · Generic | 0 | — | 0,00 USD | 0,23 USD | — |
| JP · Brand | 438 | 0,12 USD | 51,43 USD | 0,21 USD | — |
| JP · Competitor | 89 | 0,60 USD | 53,32 USD | 0,37 USD | — |
| JP · Generic | 187 | 0,65 USD | 122,12 USD | 0,37 USD | — |
| TW · Brand | 72 | 0,25 USD | 18,06 USD | 0,37 USD | — |
| TW · Discovery | 51 | 0,38 USD | 19,54 USD | 0,37 USD | — |
| US · Chưa phân loại | 92 | 0,42 USD | 38,56 USD | — | — |
| VN · Brand | 555 | 0,04 USD | 24,79 USD | 0,09 USD | — |
| VN · Competitor | 183 | 0,11 USD | 19,80 USD | 0,18 USD | — |
| VN · Generic | 26 | 0,20 USD | 5,16 USD | 0,23 USD | 0,20 USD |
| VN · Chưa phân loại | 344 | 0,22 USD | 75,11 USD | — | — |

## 1b. Đề xuất scale chờ duyệt

Không có đề xuất nào hôm nay.

## 2. Hôm nay máy đã thay đổi gì

Trạng thái: đã ghi qua client GIẢ (chạy khô, không đụng Apple Ads).

| Mã | Thực thể | Thay đổi (trước → sau) | Vì sao | Kỳ vọng | Ngày chấm | Điều kiện tự hoàn |
|---|---|---|---|---|---|---|
| AS-MA-20261107-02 | từ khoá 2351065723 'mazii' (camp 2144893741) · TW · Brand | bid: 15,00 USD → 12,00 USD | R4_HEADROOM: Share hiển thị 90,5% ≥ 85%, bid/CPT 28 ngày = 54,01 (bid 15,00 USD, CPT 0,28 USD) → hạ bid 20% (15,00 → 12,00 USD), sàn 0,37 USD | direction: down; share_min: 0,81 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 15,00 |
| AS-MA-20261107-03 | từ khoá 2351066313 'maji' (camp 2144893995) · VN · Brand | bid: 2,00 USD → 1,64 USD | R4_HEADROOM: Share hiển thị 83,8% ≥ 70%, bid/CPT 28 ngày = 20,26 (bid 2,00 USD, CPT 0,10 USD) → hạ bid 18% (2,00 → 1,64 USD), sàn 0,13 USD | direction: down; share_min: 0,74 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,00 |
| AS-MA-20261107-04 | từ khoá 2351066314 'mazi' (camp 2144893995) · VN · Brand | bid: 2,20 USD → 1,76 USD | R4_HEADROOM: Share hiển thị 88,8% ≥ 85%, bid/CPT 28 ngày = 23,45 (bid 2,20 USD, CPT 0,09 USD) → hạ bid 20% (2,20 → 1,76 USD), sàn 0,13 USD | direction: down; share_min: 0,79 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,20 |
| AS-MA-20261107-05 | từ khoá 2351066315 'mazii' (camp 2144893995) · VN · Brand | bid: 4,00 USD → 3,20 USD | R4_HEADROOM: Share hiển thị 85,5% ≥ 85%, bid/CPT 28 ngày = 40,64 (bid 4,00 USD, CPT 0,10 USD) → hạ bid 20% (4,00 → 3,20 USD), sàn 0,13 USD | direction: down; share_min: 0,76 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 4,00 |
| AS-MA-20261107-06 | từ khoá 2351077399 'jlpt kotoba' (camp 2144894048) · JP · Competitor | bid: 30,00 USD → 25,50 USD | R3_REPAIR: CPI 14 ngày 0,65 USD = 1,77 × KPI ô, 25 install, chi 16,28 USD; từ khoá chiếm 11,8% chi ô → hạ bid 15% (30,00 → 25,50 USD) | CPI ≈ 0,37; direction: down; from: 0,65 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,65; revert_to: 30,00 |
| AS-MA-20261107-07 | từ khoá 2351065330 'dũng mori' (camp 2144894048) · JP · Competitor | bid: 20,00 USD → 16,40 USD | R4_HEADROOM: Share hiển thị 78,8% ≥ 70%, bid/CPT 28 ngày = 58,62 (bid 20,00 USD, CPT 0,34 USD) → hạ bid 18% (20,00 → 16,40 USD), sàn 0,45 USD | direction: down; share_min: 0,69 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 20,00 |
| AS-MA-20261107-08 | từ khoá 2351065331 'minano nihongo' (camp 2144894048) · JP · Competitor | bid: 25,00 USD → 21,25 USD | R3_REPAIR: CPI 14 ngày 0,75 USD = 2,03 × KPI ô, 51 install, chi 38,07 USD; từ khoá chiếm 27,6% chi ô → hạ bid 15% (25,00 → 21,25 USD) | CPI ≈ 0,37; direction: down; from: 0,75 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,75; revert_to: 25,00 |
| AS-MA-20261107-10 | từ khoá 2351072679 'maji' (camp 2144894540) · JP · Brand | bid: 10,00 USD → 9,50 USD | R6_SQUEEZE: 93 install 14 ngày, CPI 0,18 USD = 0,87 × KPI ô → ép bid 5% (10,00 → 9,50 USD) | direction: down; installs_drop_max: 0,05 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 10,00 |
| AS-MA-20261107-11 | từ khoá 2351055281 'kanji' (camp 2144895087) · JP · Generic | bid: 35,00 USD → 29,75 USD | R3_REPAIR: CPI 14 ngày 0,73 USD = 1,97 × KPI ô, 27 install, chi 19,60 USD; từ khoá chiếm 6,5% chi ô → hạ bid 15% (35,00 → 29,75 USD) | CPI ≈ 0,37; direction: down; from: 0,73 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,73; revert_to: 35,00 |
| AS-MA-20261107-12 | từ khoá 2351054287 'tiếng nhật' (camp 2144895087) · JP · Generic | bid: 25,00 USD → 20,00 USD | R4_HEADROOM: Share hiển thị 95,5% ≥ 85%, bid/CPT 28 ngày = 60,12 (bid 25,00 USD, CPT 0,42 USD) → hạ bid 20% (25,00 → 20,00 USD), sàn 0,55 USD | direction: down; share_min: 0,86 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 25,00 |
| AS-MA-20261107-13 | từ khoá 2351054288 'app học tiếng nhật' (camp 2144895087) · JP · Generic | bid: 35,00 USD → 28,00 USD | R4_HEADROOM: Share hiển thị 95,5% ≥ 85%, bid/CPT 28 ngày = 96,01 (bid 35,00 USD, CPT 0,36 USD) → hạ bid 20% (35,00 → 28,00 USD), sàn 0,48 USD | direction: down; share_min: 0,86 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 35,00 |
| AS-MA-20261107-14 | từ khoá 2351054289 'từ điển nhật việt' (camp 2144895087) · JP · Generic | bid: 35,00 USD → 29,75 USD | R3_REPAIR: CPI 14 ngày 0,60 USD = 1,63 × KPI ô, 14 install, chi 8,42 USD; từ khoá chiếm 2,8% chi ô → hạ bid 15% (35,00 → 29,75 USD) | CPI ≈ 0,37; direction: down; from: 0,60 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,60; revert_to: 35,00 |
| AS-MA-20261107-15 | từ khoá 2351054290 'học tiếng nhật' (camp 2144895087) · JP · Generic | bid: 35,00 USD → 28,00 USD | R4_HEADROOM: Share hiển thị 92,2% ≥ 85%, bid/CPT 28 ngày = 109,02 (bid 35,00 USD, CPT 0,32 USD) → hạ bid 20% (35,00 → 28,00 USD), sàn 0,42 USD | direction: down; share_min: 0,82 | 21/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 35,00 |
| AS-MA-20261107-16 | từ khoá 2351063192 'japanese learning' (camp 2144895087) · JP · Generic | bid: 30,00 USD → 25,50 USD | R3_REPAIR: CPI 14 ngày 0,88 USD = 2,38 × KPI ô, 11 install, chi 9,63 USD; từ khoá chiếm 3,2% chi ô → hạ bid 15% (30,00 → 25,50 USD) | CPI ≈ 0,37; direction: down; from: 0,88 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,88; revert_to: 30,00 |
| AS-MA-20261107-17 | từ khoá 2351054839 'japanese translator' (camp 2144895087) · JP · Generic | bid: 30,00 USD → 25,50 USD | R3_REPAIR: CPI 14 ngày 0,70 USD = 1,90 × KPI ô, 10 install, chi 7,01 USD; từ khoá chiếm 2,3% chi ô → hạ bid 15% (30,00 → 25,50 USD) | CPI ≈ 0,37; direction: down; from: 0,70 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,70; revert_to: 30,00 |
| AS-MA-20261107-18 | từ khoá 2351063095 'japan dictionary' (camp 2144895087) · JP · Generic | bid: 30,00 USD → 25,50 USD | R3_REPAIR: CPI 14 ngày 0,83 USD = 2,26 × KPI ô, 20 install, chi 16,60 USD; từ khoá chiếm 5,5% chi ô → hạ bid 15% (30,00 → 25,50 USD) | CPI ≈ 0,37; direction: down; from: 0,83 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,83; revert_to: 30,00 |
| AS-MA-20261107-19 | từ khoá 2351063096 'japanese dictionary' (camp 2144895087) · JP · Generic | bid: 40,00 USD → 34,00 USD | R3_REPAIR: CPI 14 ngày 0,66 USD = 1,80 × KPI ô, 51 install, chi 33,70 USD; từ khoá chiếm 11,1% chi ô → hạ bid 15% (40,00 → 34,00 USD) | CPI ≈ 0,37; direction: down; from: 0,66 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,66; revert_to: 40,00 |
| AS-MA-20261107-20 | ad group 2151900721 (camp 2144894048) · JP · Competitor | CPA goal: 0,80 USD → 0,68 USD | R3_REPAIR: CPI 14 ngày ad group 0,61 USD = 1,66 × KPI ô, 50 install, chi 30,59 USD → hạ CPA goal 15% (0,80 → 0,68 USD) | CPI ≈ 0,37; direction: down; from: 0,61 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,61; revert_to: 0,80 |
| AS-MA-20261107-21 | ad group 2151902714 (camp 2144894048) · JP · Competitor | CPA goal: 1,00 USD → 0,90 USD | R3_REPAIR: CPI 14 ngày ad group 0,50 USD = 1,36 × KPI ô, 174 install, chi 86,90 USD → hạ CPA goal 10% (1,00 → 0,90 USD) | CPI ≈ 0,37; direction: down; from: 0,50 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,50; revert_to: 1,00 |
| AS-MA-20261107-24 | ad group 2151900446 (camp 2144895087) · JP · Generic | CPA goal: 1,00 USD → 0,85 USD | R3_REPAIR: CPI 14 ngày ad group 0,78 USD = 2,11 × KPI ô, 74 install, chi 57,49 USD → hạ CPA goal 15% (1,00 → 0,85 USD) | CPI ≈ 0,37; direction: down; from: 0,78 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,78; revert_to: 1,00 |
| AS-MA-20261107-25 | ad group 2151901054 (camp 2144895087) · JP · Generic | CPA goal: 1,00 USD → 0,90 USD | R3_REPAIR: CPI 14 ngày ad group 0,46 USD = 1,26 × KPI ô, 128 install, chi 59,26 USD → hạ CPA goal 10% (1,00 → 0,90 USD) | CPI ≈ 0,37; direction: down; from: 0,46 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,46; revert_to: 1,00 |
| AS-MA-20261107-26 | ad group 2151902098 (camp 2144895087) · JP · Generic | CPA goal: 1,00 USD → 0,85 USD | R3_REPAIR: CPI 14 ngày ad group 0,77 USD = 2,08 × KPI ô, 51 install, chi 39,04 USD → hạ CPA goal 15% (1,00 → 0,85 USD) | CPI ≈ 0,37; direction: down; from: 0,77 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,77; revert_to: 1,00 |
| AS-MA-20261107-27 | ad group 2151902504 (camp 2144895087) · JP · Generic | CPA goal: 1,00 USD → 0,85 USD | R3_REPAIR: CPI 14 ngày ad group 0,65 USD = 1,77 × KPI ô, 50 install, chi 32,65 USD → hạ CPA goal 15% (1,00 → 0,85 USD) | CPI ≈ 0,37; direction: down; from: 0,65 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,65; revert_to: 1,00 |
| AS-MA-20261107-28 | ad group 2151902505 (camp 2144895087) · JP · Generic | CPA goal: 1,00 USD → 0,85 USD | R3_REPAIR: CPI 14 ngày ad group 0,70 USD = 1,91 × KPI ô, 100 install, chi 70,12 USD → hạ CPA goal 15% (1,00 → 0,85 USD) | CPI ≈ 0,37; direction: down; from: 0,70 | 21/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,70; revert_to: 1,00 |
| AS-MA-20261107-29 | camp 2144892897 · TW · Discovery | ngân sách ngày: 70,00 USD → 56,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô TW/DISCOVERY có CPI biên cao nhất 0,45 USD → cắt ngân sách ngày 20% (70,00 → 56,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-30 | camp 2144893446 · JP · Generic | ngân sách ngày: 50,00 USD → 40,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô JP/GENERIC có CPI biên cao nhất 0,54 USD → cắt ngân sách ngày 20% (50,00 → 40,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-31 | camp 2144893741 · TW · Brand | ngân sách ngày: 20,00 USD → 16,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô TW/BRAND có CPI biên cao nhất 0,25 USD → cắt ngân sách ngày 20% (20,00 → 16,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-32 | camp 2144893995 · VN · Brand | ngân sách ngày: 5,00 USD → 4,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô VN/BRAND có CPI biên cao nhất 0,05 USD → cắt ngân sách ngày 20% (5,00 → 4,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-33 | camp 2144894048 · JP · Competitor | ngân sách ngày: 35,00 USD → 28,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô JP/COMPETITOR có CPI biên cao nhất 0,54 USD → cắt ngân sách ngày 20% (35,00 → 28,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-34 | camp 2144894493 · US · Chưa phân loại | ngân sách ngày: 100,00 USD → 80,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô US/UNKNOWN có CPI biên cao nhất 0,40 USD → cắt ngân sách ngày 20% (100,00 → 80,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-35 | camp 2144894540 · JP · Brand | ngân sách ngày: 10,00 USD → 8,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô JP/BRAND có CPI biên cao nhất 0,12 USD → cắt ngân sách ngày 20% (10,00 → 8,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |
| AS-MA-20261107-36 | camp 2144895087 · JP · Generic | ngân sách ngày: 50,00 USD → 40,00 USD | R7_PACING: Dự phóng chi tháng 2.663,49 USD = 102,4% ngân sách, vượt mức đang được phép 100%; ô JP/GENERIC có CPI biên cao nhất 0,54 USD → cắt ngân sách ngày 20% (50,00 → 40,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 21/11 | type: none |

## 3. Kết quả các thay đổi trước

Chưa có thay đổi nào đủ cửa sổ chấm hôm nay.

## 4. Việc máy đã cân nhắc nhưng không làm

| Mã | Thực thể | Việc | Vì sao không làm |
|---|---|---|---|
| AS-MA-20261107-01 | từ khoá 2351077296 '日文字典' (camp 2144892897) · TW · Discovery | bid: 40,00 USD → 32,00 USD | G12_HUMAN: người sửa thực thể cha C:2144892897/A:2151900520 1.4 ngày trước (đóng băng 3 ngày) |
| AS-MA-20261107-09 | từ khoá 2351069648 'jisho' (camp 2144894048) · JP · Competitor | bid: 25,00 USD → 21,25 USD | G12_HUMAN: người sửa thực thể cha C:2144894048/A:2151903672 1.5 ngày trước (đóng băng 3 ngày) |
| AS-MA-20261107-22 | ad group 2151902662 (camp 2144894493) · US · Chưa phân loại | CPA goal: 1,07 USD → 0,96 USD | G15_ABS_CAP: thiếu KPI ô US/UNKNOWN |
| AS-MA-20261107-23 | ad group 2151902932 (camp 2144894493) · US · Chưa phân loại | CPA goal: 1,40 USD → 1,19 USD | G15_ABS_CAP: thiếu KPI ô US/UNKNOWN |
| — | C:2144894336/A:2151901160/K:2351062355 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062356 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062357 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062358 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062359 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062360 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062361 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062362 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062363 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062364 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062365 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062366 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901160/K:2351062367 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062313 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062328 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062332 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062333 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062335 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351062336 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064144 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064149 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064150 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064151 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064156 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894336/A:2151901553/K:2351064158 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151900315/K:2351065716 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151900315/K:2351065717 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151900315/K:2351065718 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151900315/K:2351065719 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351066775 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351077242 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351077244 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351077255 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351077258 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902662/K:2351077261 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902932/K:2351069767 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902932/K:2351069768 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902932/K:2351069769 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902932/K:2351069770 | R0_FREEZE | không phân loại được loại camp |
| — | C:2144894493/A:2151902932/K:2351069771 | R0_FREEZE | không phân loại được loại camp |

Còn 24 dòng cùng loại (xem sổ máy).

## 5. Máy đã học được gì và cảnh báo

- Bộ nhớ không đổi đáng ghi hôm nay.
- Cảnh báo: Cổng toàn vẹn 'perf' trượt: productPerf iOS tới 2026-10-25 (trần trễ 3 ngày) — chỉ phanh/giảm
- Cảnh báo: Cổng toàn vẹn 'install_metric' trượt: control.install_metric chưa chốt (installs / …) — cột `installs` gồm cả view-through và tải lại — chỉ phanh/giảm
- Cảnh báo: Chất lượng VN: AMBER — không tăng chi
- Ghi chú phân bổ: không tự vượt 100%: CPI biên chưa ước được (chênh install 14 ngày chưa rõ); chất lượng/User Ads không đạt ở ['TW', 'VN']
- Ghi chú phân bổ: regime CUT: CPI tháng 0.21 / KPI 0.23, dự phóng 102% / trần 100%
- Đối soát sổ ↔ change history: khớp (bot không có dòng sổ: 0; sổ không thấy trên Apple: 0; người sửa: 1933).

## 6. Cách dừng

- Dừng ngay: trả lời thư báo cáo, dòng đầu ghi `DUNG MA` (hoặc `DUNG ALL`).
- Dừng và trả mọi lần tăng chi 7 ngày qua: `DUNG HOAN MA`.
- Đổi KPI CPI hoặc ngân sách tháng: sửa control file rồi kích hoạt lại bằng thư KICHHOAT.
- Mã đầu chuỗi băm của sổ: `24b2c8881a7a5206` (dòng 2038).

## Note

- Số do engine tính từ CSV đã kéo (không gọi API khi lập báo cáo); CPI biên và KPI nội bộ ô do `allocate.py` suy, dự phóng tháng = chi luỹ kế + nhịp chi theo ngân sách đang đặt.
- Mỗi thay đổi có ngày chấm; watch so cửa sổ trước/sau với nhóm đối chứng cùng ô rồi GIỮ / BIÊN / HOÀN.
