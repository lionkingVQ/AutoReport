# ASA Autopilot — báo cáo ngày 4English 13/11/2026

**Sản phẩm:** 4English (4E)
**Ngày báo cáo:** 2026-11-13
**Yêu cầu bởi:** Lịch chạy tự động ASA Autopilot (người nhận khai ở control file của sản phẩm)
**Phân tích bởi:** ASA Autopilot — engine `scripts/asa_autopilot/` (số và lý do do máy sinh tất định từ dữ liệu + sổ máy)
**Period so sánh:** luỹ kế tháng 01/11–11/11 so với KPI CPI và ngân sách tháng; dữ liệu tới 11/11/2026 (trễ theo múi giờ org)
**Nguồn dữ liệu:** `products/4E/Raw Data/UA/Paid Ads/Cleaned` · `products/4E/Raw Data/UA/Paid Ads/ASA` · `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio` · `products/4E/Raw Data/Product Performance Metrics/2026` · `products/4E/Raw Data/Business Metrics/2026` · sổ máy `Audited/asa-autopilot/ledger/`
**Scope:** Apple Search Ads của 4E, mọi thị trường và loại camp máy quản; tiền USD; CPI = Spend ÷ Install. Mode SHADOW.

---

## 0. Chốt

- **Tình hình:** luỹ kế tháng 3.248 Install, CPI 0,41 USD (KPI 0,41 USD), Spend 1.324,40 USD; dự phóng cuối tháng 112% ngân sách — vượt mức đang được phép 100% — máy cắt (R7).
- **Máy đã làm:** 19 thay đổi (Mode SHADOW: CHƯA ghi — đây là việc máy SẼ làm khi đã KICHHOAT); 0 chờ duyệt; 0 bị chặn/hoãn.
- **Cần quyết:** Không — máy giữ nhịp trong mức tự vượt, theo dõi CPI luỹ kế tháng tới hết tháng.
- **Rủi ro lớn nhất:** Cổng toàn vẹn 'quality_week' trượt: chưa có kết quả chất lượng tuần 2026-W45 (2026-11-02..2026-11-08) trong sổ — job tuần thứ Năm 13:35 chưa chạy/chưa ghi — chỉ phanh/giảm.

## 1. Thẻ chỉ số

| Kỳ | Install | CPI | Spend | CPI so với KPI |
|---|---:|---:|---:|---:|
| Ngày dữ liệu cuối (11/11) | 295 | 0,40 USD | 118,60 USD | ×0,98 |
| 7 ngày | 2.048 | 0,41 USD | 835,03 USD | ×1,00 |
| Luỹ kế tháng | 3.248 | 0,41 USD | 1.324,40 USD | ×1,00 |

| Nhịp ngân sách | Giá trị |
|---|---:|
| Ngân sách tháng (kế hoạch) | 3.200,00 USD |
| Spend dự phóng cuối tháng | 3.590,92 USD (112%) |
| Bậc hiện tại | vượt mức đang được phép 100% — máy cắt (R7) |
| Mức tự vượt / đang được phép / trần cứng | 100% / 100% / 150% |
| Chế độ tháng | CUT |
| Quỹ thử nghiệm đã dùng | 0,00 USD / 320,00 USD |

| Thị trường · loại camp | Install | CPI | Spend | KPI nội bộ ô | CPI biên |
|---|---:|---:|---:|---:|---:|
| VN · Brand | 1.350 | 0,09 USD | 117,14 USD | 0,16 USD | — |
| VN · Discovery | 861 | 0,46 USD | 397,50 USD | 0,49 USD | — |
| VN · Generic | 801 | 0,79 USD | 629,90 USD | 0,66 USD | — |
| VN · Chưa phân loại | 236 | 0,76 USD | 179,86 USD | — | — |

| Camp | Loại camp | Nguồn phân loại | Căn cứ |
|---|---|---|---|
| VN_4E_ngant_install_exact (2142779846) | Generic | suy từ cấu trúc | suy từ cấu trúc snapshot 2026-11-13: 30 từ khoá đang bật (bỏ 62 từ khoá tạm dừng); brand chủ 0% · đối thủ/app anh em 13% · khám phá 0% · exact 87% |
| VN_4E_ngant_install_broad (2142782582) | Discovery | suy từ cấu trúc | suy từ cấu trúc snapshot 2026-11-13: 23 từ khoá đang bật (bỏ 7 từ khoá tạm dừng); brand chủ 0% · đối thủ/app anh em 0% · khám phá 100% · exact 0% |
| VN_4E_ngant_brand (2142804187) | Brand | khai theo tên | nhãn loai_campaign 'Brand' |
| VN_4E_ngant_install_exact2 (2142820147) | Chưa phân loại | chưa phân loại | chưa phân loại theo tên; cấu trúc snapshot 2026-11-13: < 3 từ khoá đang bật — quá ít để suy (từ khoá tạm dừng không tính) |
| VN_4E_ngant_install_exact3 (2142828206) | Generic | suy từ cấu trúc | suy từ cấu trúc snapshot 2026-11-13: 29 từ khoá đang bật, 2 ad group bật Search Match; brand chủ 0% · đối thủ/app anh em 7% · khám phá 14% · exact 79% |
| VN_4E_ngant_install_exact4 (2143091036) | Generic | suy từ cấu trúc | suy từ cấu trúc snapshot 2026-11-13: 4 từ khoá đang bật; brand chủ 0% · đối thủ/app anh em 0% · khám phá 0% · exact 100% |
| VN_4E_tiennt_install_speak (2144015213) | Chưa phân loại | chưa phân loại | chưa phân loại theo tên; cấu trúc snapshot 2026-11-13: cấu trúc lẫn (không loại nào đủ ngưỡng) (11 từ khoá đang bật; brand chủ 0% · đối thủ/app anh em 0% · khám phá 55% · exact 45%) |

Loại suy từ cấu trúc được dùng như loại khai theo tên; camp chưa phân loại máy không đụng. Sai loại thì khai `control.campaign_types` theo campaign id rồi KICHHOAT.

## 1b. Đề xuất scale chờ duyệt

Không có đề xuất nào hôm nay.

## 1c. KPI có khả thi không

| Thị trường | KPI máy nhắm | CPI 14 ngày (khoảng 80%) | Install/ngày 7 ngày | Mốc | Sàn | Trạng thái | Ngày không khả thi liên tục |
|---|---:|---:|---:|---:|---:|---|---:|
| VN | 0,41 USD | 0,37 USD (0,37–0,38) | 272,1 | 360,0 | 180,0 | khả thi (đang loại trừ: integrity_gate, seasonal_freeze) | 0 |


Thiếu tiêu ngân sách: không — 0 ngày liên tục dưới nhịp kế hoạch; chi 7 ngày 103,03 USD/ngày so với kế hoạch 106,67 USD/ngày.

## 1d. Keyword cốt lõi

Khai báo: product_core.json, nhãn DRAFT.

| Thị trường | Keyword bảo vệ đang chạy (tối thiểu) | Chủ đề cốt lõi đang chạy (tối thiểu) |
|---|---|---|
| VN | — | reading 7 (1) |

Không keyword bảo vệ nào đang chạy trong dữ liệu hôm nay.


## 1e. LTV/CAC theo thị trường

Control chưa khai `value_guard` — máy không đo LTV/CAC, trần chi theo ngân sách kế hoạch.

## 2. Hôm nay máy đã thay đổi gì

Trạng thái: Mode SHADOW: CHƯA ghi — đây là việc máy SẼ làm khi đã KICHHOAT.

| Mã | Thực thể | Thay đổi (trước → sau) | Vì sao | Kỳ vọng | Ngày chấm | Điều kiện tự hoàn |
|---|---|---|---|---|---|---|
| AS-4E-20261113-01 | từ khoá 2160429249 'english vocabulary' (camp 2142782582) · VN · Discovery | bid: 13,00 USD → 12,35 USD | R6_SQUEEZE: 228 install 14 ngày, CPI 0,45 USD = 0,91 × KPI ô → ép bid 5% (13,00 → 12,35 USD) | direction: down; installs_drop_max: 0,05 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 13,00 |
| AS-4E-20261113-02 | từ khoá 2160429250 'từ vựng tiếng anh' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 9,02 USD | R4_HEADROOM: Share hiển thị 76,8% ≥ 70%, bid/CPT 28 ngày = 32,47 (bid 11,00 USD, CPT 0,34 USD) → hạ bid 18% (11,00 → 9,02 USD), sàn 0,45 USD | direction: down; share_min: 0,67 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-03 | từ khoá 2160429251 'học từ vựng tiếng anh' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 9,02 USD | R4_HEADROOM: Share hiển thị 79,2% ≥ 70%, bid/CPT 28 ngày = 29,96 (bid 11,00 USD, CPT 0,37 USD) → hạ bid 18% (11,00 → 9,02 USD), sàn 0,48 USD | direction: down; share_min: 0,69 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-04 | từ khoá 2160429254 'app học từ vựng tiếng anh' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 8,80 USD | R4_HEADROOM: Share hiển thị 87,2% ≥ 85%, bid/CPT 28 ngày = 31,70 (bid 11,00 USD, CPT 0,35 USD) → hạ bid 20% (11,00 → 8,80 USD), sàn 0,46 USD | direction: down; share_min: 0,77 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-05 | từ khoá 2160429255 'học từ vựng' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 9,02 USD | R4_HEADROOM: Share hiển thị 70,5% ≥ 70%, bid/CPT 28 ngày = 38,94 (bid 11,00 USD, CPT 0,28 USD) → hạ bid 18% (11,00 → 9,02 USD), sàn 0,37 USD | direction: down; share_min: 0,61 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-06 | từ khoá 2160428755 'learn english app' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 10,45 USD | R6_SQUEEZE: 80 install 14 ngày, CPI 0,43 USD = 0,88 × KPI ô → ép bid 5% (11,00 → 10,45 USD) | direction: down; installs_drop_max: 0,05 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-07 | từ khoá 2160428771 'english' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 10,45 USD | R6_SQUEEZE: 92 install 14 ngày, CPI 0,44 USD = 0,90 × KPI ô → ép bid 5% (11,00 → 10,45 USD) | direction: down; installs_drop_max: 0,05 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-08 | từ khoá 2160428772 'learn english' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 10,45 USD | R6_SQUEEZE: 85 install 14 ngày, CPI 0,45 USD = 0,93 × KPI ô → ép bid 5% (11,00 → 10,45 USD) | direction: down; installs_drop_max: 0,05 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-09 | từ khoá 2160428773 'giao tiếp tiếng anh' (camp 2142782582) · VN · Discovery | bid: 11,00 USD → 10,45 USD | R6_SQUEEZE: 47 install 14 ngày, CPI 0,45 USD = 0,91 × KPI ô → ép bid 5% (11,00 → 10,45 USD) | direction: down; installs_drop_max: 0,05 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,10; revert_to: 11,00 |
| AS-4E-20261113-10 | từ khoá 2162877473 '4english' (camp 2142804187) · VN · Brand | bid: 9,00 USD → 7,38 USD | R4_HEADROOM: Share hiển thị 75,5% ≥ 70%, bid/CPT 28 ngày = 53,16 (bid 9,00 USD, CPT 0,17 USD) → hạ bid 18% (9,00 → 7,38 USD), sàn 0,23 USD | direction: down; share_min: 0,66 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 9,00 |
| AS-4E-20261113-11 | từ khoá 2292208716 '4 english' (camp 2142804187) · VN · Brand | bid: 9,00 USD → 7,38 USD | R4_HEADROOM: Share hiển thị 80,5% ≥ 70%, bid/CPT 28 ngày = 65,31 (bid 9,00 USD, CPT 0,14 USD) → hạ bid 18% (9,00 → 7,38 USD), sàn 0,18 USD | direction: down; share_min: 0,70 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 9,00 |
| AS-4E-20261113-12 | từ khoá 2342638384 'luyện thi ielts' (camp 2142828206) · VN · Generic | bid: 1,00 USD → 0,90 USD | R3_REPAIR: CPI 14 ngày 0,79 USD = 1,20 × KPI ô, 40 install, chi 31,59 USD; từ khoá chiếm 4,1% chi ô → hạ bid 10% (1,00 → 0,90 USD); tách CPI 14v14: CPT 0,63 → 0,53 USD (-16,8%), install/tap 0,74 → 0,67 (-10%) — chủ yếu do install/tap tụt (trang store / độ liên quan / CPP): hạ bid chỉ bớt lượng, cần người kiểm trang | CPI ≈ 0,66; direction: down; from: 0,79 | 27/11 | type: installs_drop; metric: installs; op: drop_pct_gt; value: 0,30; unless_cpi_below: 0,79; revert_to: 1,00 |
| AS-4E-20261113-13 | từ khoá 2197889069 'học từ vựng tiếng anh' (camp 2143091036) · VN · Generic | bid: 2,00 USD → 1,64 USD | R4_HEADROOM: Share hiển thị 79,2% ≥ 70%, bid/CPT 28 ngày = 4,85 (bid 2,00 USD, CPT 0,41 USD) → hạ bid 18% (2,00 → 1,64 USD), sàn 0,54 USD | direction: down; share_min: 0,69 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,00 |
| AS-4E-20261113-14 | từ khoá 2197889070 'học từ vựng' (camp 2143091036) · VN · Generic | bid: 2,00 USD → 1,64 USD | R4_HEADROOM: Share hiển thị 70,5% ≥ 70%, bid/CPT 28 ngày = 4,99 (bid 2,00 USD, CPT 0,40 USD) → hạ bid 18% (2,00 → 1,64 USD), sàn 0,53 USD | direction: down; share_min: 0,61 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,00 |
| AS-4E-20261113-15 | từ khoá 2197889071 'app học từ vựng tiếng anh' (camp 2143091036) · VN · Generic | bid: 2,00 USD → 1,60 USD | R4_HEADROOM: Share hiển thị 87,2% ≥ 85%, bid/CPT 28 ngày = 4,96 (bid 2,00 USD, CPT 0,40 USD) → hạ bid 20% (2,00 → 1,60 USD), sàn 0,53 USD | direction: down; share_min: 0,77 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,00 |
| AS-4E-20261113-16 | từ khoá 2197889072 'từ vựng tiếng anh' (camp 2143091036) · VN · Generic | bid: 2,00 USD → 1,64 USD | R4_HEADROOM: Share hiển thị 76,8% ≥ 70%, bid/CPT 28 ngày = 5,23 (bid 2,00 USD, CPT 0,38 USD) → hạ bid 18% (2,00 → 1,64 USD), sàn 0,50 USD | direction: down; share_min: 0,67 | 27/11 | type: share_drop; metric: share; op: drop_gt; value: 0,10; revert_to: 2,00 |
| AS-4E-20261113-17 | camp 2142779846 · VN · Generic | ngân sách ngày: 15,00 USD → 12,00 USD | R7_PACING: Dự phóng chi tháng 3.590,92 USD = 112,2% ngân sách, vượt mức đang được phép 100%; ô VN/GENERIC có CPI biên cao nhất 0,76 USD → cắt ngân sách ngày 20% (15,00 → 12,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 27/11 | type: none |
| AS-4E-20261113-18 | camp 2142782582 · VN · Discovery | ngân sách ngày: 35,00 USD → 28,00 USD | R7_PACING: Dự phóng chi tháng 3.590,92 USD = 112,2% ngân sách, vượt mức đang được phép 100%; ô VN/DISCOVERY có CPI biên cao nhất 0,46 USD → cắt ngân sách ngày 20% (35,00 → 28,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 27/11 | type: none |
| AS-4E-20261113-19 | camp 2142828206 · VN · Generic | ngân sách ngày: 30,00 USD → 24,00 USD | R7_PACING: Dự phóng chi tháng 3.590,92 USD = 112,2% ngân sách, vượt mức đang được phép 100%; ô VN/GENERIC có CPI biên cao nhất 0,76 USD → cắt ngân sách ngày 20% (30,00 → 24,00 USD) | PROJECTION_PCT ≈ 1,00; direction: down | 27/11 | type: none |

## 3. Kết quả các thay đổi trước

Chưa có thay đổi nào đủ cửa sổ chấm hôm nay.

## 4. Việc máy đã cân nhắc nhưng không làm

| Mã | Thực thể | Việc | Vì sao không làm |
|---|---|---|---|
| — | C:2142820147 | R0_FREEZE | camp chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, không dừng) — CẢNH BÁO: CPI 14 ngày 0,76 USD = 1,85 × KPI thị trường VN (0,41 USD), 283 install, chi 214,34 USD — máy KHÔNG hạ bid / CPA goal, không cắt ngân sách camp chưa phân loại; việc của người: khai loại camp (tên theo taxonomy trong config/paid_ads_engines.json hoặc control.campaign_types theo campaign id) để máy quản lại, hoặc người tự giảm ngân sách / tạm dừng tay |
| — | C:2142820147/A:2143749024/K:2170589673 | R0_FREEZE | camp chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, không dừng) |
| — | C:2142820147/A:2143749024/K:2197635497 | R0_FREEZE | camp chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, không dừng) |
| — | C:2142820147/A:2143749024 | R0_FREEZE | camp chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, không dừng) |
| — | C:2143091036 | R7_PACING | camp chi TB 7 ngày 8,68 USD < ngân sách ngày 15,00 USD: cắt về 12,00 USD không giảm chi — để R3 hạ bid/CPA goal |
| — | C:2142804187 | R7_PACING | camp chi TB 7 ngày 10,92 USD < ngân sách ngày 15,00 USD: cắt về 12,00 USD không giảm chi — để R3 hạ bid/CPA goal |
| — | C:2142820147 | S6_PAUSE_LOSER | camp chưa phân loại — S6 không dừng camp Brand / camp chưa phân loại (máy không đụng) |
| — | * | S1_HARVEST | cổng toàn vẹn chưa đạt — chỉ negative / tạm dừng |

## 5. Máy đã học được gì và cảnh báo

- Bộ nhớ không đổi đáng ghi hôm nay.
- Cảnh báo: Cổng toàn vẹn 'quality_week' trượt: chưa có kết quả chất lượng tuần 2026-W45 (2026-11-02..2026-11-08) trong sổ — job tuần thứ Năm 13:35 chưa chạy/chưa ghi — chỉ phanh/giảm
- Cảnh báo: Camp VN_4E_ngant_install_exact2 (VN) chưa phân loại loại camp: CPI 14 ngày 0,76 USD = 1,85 × KPI thị trường VN (0,41 USD), 283 install, chi 214,34 USD — máy KHÔNG hạ bid / CPA goal, không cắt ngân sách camp chưa phân loại. Việc của người: khai loại camp (tên theo taxonomy trong config/paid_ads_engines.json hoặc control.campaign_types theo campaign id) để máy quản lại, hoặc người tự giảm ngân sách / tạm dừng tay
- Ghi chú phân bổ: không tự vượt 100%: CPI biên chưa ước được (chênh install 14 ngày chưa rõ); chất lượng/User Ads không đạt ở ['VN']; CPI tháng 0.41 > 0.95×KPI
- Ghi chú phân bổ: regime CUT: CPI tháng 0.41 / KPI 0.41, dự phóng 112% / trần 100%
- Đối soát sổ ↔ change history: khớp (bot không có dòng sổ: 0; sổ không thấy trên Apple: 0; người sửa: 214).
- Đối soát số với `asa_funnel_decomp` (15/10–11/11): **khớp** từng ô — engine 3.233,03 USD / 8.223 Install, funnel 3.233,03 USD / 8.223 Install.

| Thị trường · loại camp | Spend engine | Spend funnel | Lệch | Install engine | Install funnel | Lệch |
|---|---:|---:|---:|---:|---:|---:|
| VN · Brand | 306,45 USD | 306,45 USD | 0,00 USD | 3.440 | 3.440 | 0 |
| VN · Discovery | 972,23 USD | 972,23 USD | 0,00 USD | 2.129 | 2.129 | 0 |
| VN · Generic | 1.539,82 USD | 1.539,82 USD | 0,00 USD | 2.120 | 2.120 | 0 |
| VN · Chưa phân loại | 414,54 USD | 414,54 USD | 0,00 USD | 534 | 534 | 0 |

## 6. Cách dừng

- Dừng ngay: trả lời thư báo cáo, dòng đầu ghi `DUNG 4E` (hoặc `DUNG ALL`).
- Dừng và trả mọi lần tăng chi 7 ngày qua: `DUNG HOAN 4E`.
- Đổi KPI CPI hoặc ngân sách tháng: sửa control file rồi kích hoạt lại bằng thư KICHHOAT.
- Mã đầu chuỗi băm của sổ: `0000000000000000` (dòng 0).

## Note

- Số do engine tính từ CSV đã kéo (không gọi API khi lập báo cáo); CPI biên và KPI nội bộ ô do `allocate.py` suy, dự phóng tháng = chi luỹ kế + nhịp chi theo ngân sách đang đặt.
- Mỗi thay đổi có ngày chấm; watch so cửa sổ trước/sau với nhóm đối chứng cùng ô rồi GIỮ / BIÊN / HOÀN.
