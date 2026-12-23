# BÁO CÁO TRẠNG THÁI LEARNING LOOP — Apple Search Ads (ASA), danh mục 14 sản phẩm

**Sản phẩm:** So sánh danh mục — MA, MJ, MTK, MH, 4E, HA, TJ, TG, HC, HJ, HKR, AA, 4U, TS
**Ngày báo cáo:** 2026-11-05 (bản cập nhật lần 2, loop ASA đã dựng xong)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude Code — khảo sát `scripts/loops/`, `products/*/knowledge-base/insights/loops/`, `Raw Data/UA/Paid Ads/`; số loop ASA đọc từ sổ ghi của lượt chạy 05/11
**Period so sánh:** không áp dụng (khảo sát hiện trạng); dữ liệu ASA đọc trong khoảng 2025-01-01 → 2026-11-04; nhật ký thay đổi ASA chỉ có từ 2026-05-09 (Apple chỉ cho lùi 183 ngày)
**Nguồn dữ liệu:** `products/<MÃ>/Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_<MÃ>_*.csv` · `products/<MÃ>/Raw Data/UA/Paid Ads/Cleaned/asa_adgroup_daily_usd_<MÃ>_*.csv` · `products/<MÃ>/Raw Data/UA/Paid Ads/ASA/asa_change_history_*.csv` · `products/<MÃ>/Raw Data/UA/Paid Ads/_pull_coverage.json` · `Portfolio/Raw Data/UA/Paid Ads/ASA Portfolio/asa_pf_bids_*.csv` · `Portfolio/Audited/asa-portfolio/` · `products/*/knowledge-base/insights/loops/` (gồm `change--asa--all`) · `scripts/loops/adapter_asa_changes.py` · `scripts/asa_change_history_pull.py` · `scripts/asa_bid_headroom.py` · `scripts/asa_bid_watch.py`
**Scope:** trạng thái loop ASA (có/không, cơ chế, dữ liệu đầu vào, số hiện tại). Bản đầu trong ngày chỉ khảo sát (không kéo dữ liệu, không chạy loop) và ghi "ASA chưa có loop"; bản cập nhật này ghi hiện trạng khi đã kéo nhật ký thay đổi ASA (commit `8fff6185`), kéo bù chi tiêu tới 04/11, dựng và chạy loop `change--asa--all` (commit `dec4d470`).

---

## 0. Chốt

- **ASA đã có learning loop** (từ 05/11/2026): context `change--asa--all`, family `change`, adapter `adapter_asa_changes.py`, verifier `delta-v0` (chờ duyệt Leader MKT), đăng ký ở `_registry.json` của 14 sản phẩm. Câu "ASA chưa có learning loop" của bản đầu trong ngày không còn đúng.
- **Kết quả lượt chạy 05/11:** 1.403 unit · 84 đã chấm bậc (WIN 17 · MID 56 · CUT 11) = 6,0% · 1.089 `CONFOUNDED` (77,6%). Chưa sản phẩm nào chạm ngưỡng nén 100 unit chấm bậc (cao nhất TJ = 23) nên chưa có playbook.
- **Chưa dùng được để rút quy tắc:** nhiễu nền của CPI cấp ad group cao (phân vị 80 của ngày giả: 18–44%), mẫu chấm bậc còn mỏng (cao nhất 23/sản phẩm). MJ: thay đổi thật WIN 30,0% so với ngày giả 14,5% nhưng chỉ 20 mẫu — chưa kết luận.
- **Bộ hạ bid + bộ gác 14 ngày chạy tay vẫn chạy riêng** (`asa_bid_headroom.py`, `asa_bid_watch.py`), chưa nối vào khung loop; đo giá bấm và thị phần hiển thị, còn loop mới đo CPI và lượt cài.
- **Kế hoạch hạ bid 132 dòng (đề xuất 17/08) vẫn gần như chưa được áp** (đo trên ảnh chụp bid 30/10: 79/121 dòng còn bid cũ, 2 dòng đúng bid đề xuất, 40 dòng đã đổi sang giá trị khác) ⇒ chưa có đợt "hạ bid theo kế hoạch" nào để chấm; loop chỉ đang chấm các thay đổi bid người chỉnh tay đã làm.
- **Quyết định cần gật:** (1) duyệt verifier `delta-v0` (dùng chung với loop Google Ads) trước khi rút quy tắc từ bậc; (2) áp bảng hạ bid theo đúng đề xuất, ghi ngày áp, để có "trước/sau" sạch.

---

## 1. Executive Summary

| # | Priority | Vấn đề | Bằng chứng | Hành động | Owner |
|---|---|---|---|---|---|
| 1 | P1 | Kế hoạch hạ bid chưa áp đúng đề xuất → không có "trước/sau" theo kế hoạch để chấm | Ảnh chụp bid 30/10 (`asa_pf_bids_MA_MJ_MH_MTK_HA_HJ_HKR_HC_TJ_TG_TS.csv`) so với `bid_headroom_2026-04-01_2026-08-16.csv` | Áp bảng đề xuất, ghi ngày áp; loop sẽ tự lấy ngày áp từ nhật ký thay đổi ASA | UA |
| 2 | P2 | Nhật ký thay đổi ASA cần kéo định kỳ, nếu không sẽ mất lịch sử | Apple chỉ cho lùi 183 ngày ("eventTime start is beyond lookback window of 183 days"); lịch sử hiện có từ 09/05/2026. **Phần thiếu đã xử lý 05/11:** kéo qua `asa_change_history_pull.py` (API Platform `/v1/change-history`, 25.601 dòng, đối chiếu 0 lệch) | Chạy `python scripts/asa_change_history_pull.py` mỗi tuần (lượt sau chỉ kéo phần mới) | UA |
| 3 | P2 | Verifier `delta-v0` chờ duyệt và nhiễu nền CPI cấp ad group cao → bậc WIN/CUT chưa đủ tin | `verifier_health.md` từng sản phẩm; mục 2.3 | Leader MKT duyệt hoặc chỉnh ngưỡng; chưa rút quy tắc/playbook từ bậc | Leader MKT |
| 4 | P2 | HKR nạp thiếu chi tiêu ASA | `_pull_coverage.json` HKR: thiếu 38,9% (cửa sổ tới 15/09) và 46,7% (cửa sổ 16/09→04/11, `reportable:false`) ⇒ kết quả loop HKR chưa đáng tin | Tìm nguyên nhân nạp thiếu rồi nạp bù trước khi tin loop HKR | UA |
| 5 | P3 | Loop ASA chưa đo giá bấm và thị phần hiển thị | Loop dùng CPI + lượt cài/ngày; bộ gác bid dùng giá bấm + thị phần | Giữ `asa_bid_watch.py` làm đường chính cho quyết định lùi bid; cân nhắc verifier riêng cho ASA | UA |
| 6 | P3 | Hai file lùi bid không khớp báo cáo 17/08 | `rollback_full_…base14.csv` (9 dòng), `rollback_half_…base14.csv` (21 dòng) sinh từ kỳ không đổi bid; báo cáo ghi "không cụm nào phải lùi" | Không dán bid theo hai file này; soi lại hoặc xoá | UA |

**Đã xử lý trong ngày 05/11:** dữ liệu chi tiêu ASA của 7 sản phẩm dừng ở 15/09 (cũ 51 ngày) — đã kéo bù tới 04/11 cho cả 14 sản phẩm (28 lượt kéo, độ phủ OK 13/14; HKR còn thiếu, xem dòng 4).

---

## 2. Bảng số tổng

**2.1 Dữ liệu ASA theo sản phẩm** (tính lại 05/11 từ file theo ngày)

| SP | Cửa sổ | Chi cuối | Chi (USD) | Campaign từng có chi | Còn chi 30 ngày tới 04/11 | Độ phủ | Unit loop ASA |
|---|---|---|---:|---:|---:|---|---:|
| MA | 01/2025→04/11/2026 | 04/11 | 66.150 | 34 | 21 | OK | 162 |
| MJ | 01/2025→04/11/2026 | 04/11 | 64.822 | 77 | 53 | OK | 364 |
| MTK | 01/2025→04/11/2026 | 04/11 | 23.661 | 34 | 19 | OK | 165 |
| MH | 01/2025→04/11/2026 | 04/11 | 14.111 | 14 | 6 | OK | 82 |
| 4E | 01/2025→04/11/2026 | 04/11 | 70.317 | 7 | 6 | OK | 29 |
| HA | 06/2025→04/11/2026 | 04/11 | 110.669 | 43 | 18 | OK | 172 |
| TJ | 06/2025→04/11/2026 | 04/11 | 57.584 | 24 | 21 | OK | 285 |
| TG | 06/2025→04/11/2026 | 04/11 | 29.541 | 15 | 8 | OK | 61 |
| HC | 06/2025→04/11/2026 | 04/11 | 15.129 | 9 | 4 | OK | 5 |
| HJ | 06/2025→04/11/2026 | 04/11 | 8.779 | 11 | 5 | OK | 27 |
| HKR | 01/2025→04/11/2026 | 04/11 | 15.677 | 12 | 5 | THIẾU 46,7% (16/09→04/11) | 19 |
| AA | 06/2025→04/11/2026 | 30/09 | 13.083 | 8 | 0 | OK | 25 |
| 4U | 06/2025→04/11/2026 | 01/06 | 264 | 3 | 0 | OK | 2 |
| TS | 06/2025→04/11/2026 | 21/06 | 148 | 2 | 0 | OK | 5 |

MK (không áp dụng ASA) và EZ (không có mục `asa` trong sổ độ phủ; chỉ có 2 dòng nhật ký thay đổi từ 26/05) không nằm trong bảng.

**2.2 Loop Google Ads cùng khung `change` (đối chiếu)**

| Chỉ số | Giá trị | Nguồn |
|---|---:|---|
| Context `change--google-ads--all` đã đăng ký | 14 sản phẩm | `products/*/…/loops/_registry.json` |
| Tổng unit | 2.761 | `change--google-ads--all/ledger.csv` |
| CONFOUNDED | 2.367 (85,7%) | idem |
| Đã chấm bậc (WIN 14 · MID 86 · CUT 19) | 119 (4,3%) | idem |
| NO_CONTROL · INSUFFICIENT | 184 · 91 | idem |
| Sản phẩm chạm ngưỡng nén 100 unit đã chấm bậc | 0 (cao nhất MA = 46) | `loop_state.json`, `verifier_health.md` |
| Playbook đã rút | 0 | không có `playbook.md` ở sản phẩm nào |
| Lần chạy gần nhất | 2026-11-05 | `loop_state.json` |

**2.3 Loop ASA `change--asa--all` (chạy 05/11/2026)**

| SP | Unit | Chấm bậc (WIN/MID/CUT) | CONFOUNDED | INSUFFICIENT | NO_CONTROL | Đợt chờ cửa sổ SAU (chưa vào sổ) | Ngày giả | Nhiễu CPI p80 (ngày giả) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| MA | 162 | 15 (3/10/2) | 135 | 12 | 0 | 59 | 405 | 38,2% |
| MJ | 364 | 20 (6/11/3) | 277 | 67 | 0 | 31 | 332 | 24,1% |
| MTK | 165 | 3 (0/3/0) | 126 | 35 | 1 | 18 | 259 | 30,8% |
| MH | 82 | 6 (1/5/0) | 61 | 14 | 1 | 11 | 113 | 40,6% |
| 4E | 29 | 4 (0/4/0) | 20 | 5 | 0 | 1 | 380 | 18,3% |
| HA | 172 | 4 (0/4/0) | 161 | 7 | 0 | 13 | 397 | 31,4% |
| TJ | 285 | 23 (5/14/4) | 198 | 64 | 0 | 6 | 435 | 30,0% |
| TG | 61 | 9 (2/5/2) | 41 | 11 | 0 | 5 | 420 | 22,1% |
| HC | 5 | 0 | 2 | 0 | 3 | 0 | 20 | chưa đo |
| HJ | 27 | 0 | 27 | 0 | 0 | 5 | 119 | 44,4% |
| HKR | 19 | 0 | 13 | 0 | 6 | 3 | 134 | 41,2% |
| AA | 25 | 0 | 23 | 2 | 0 | 0 | 3 | chưa đo |
| TS | 5 | 0 | 3 | 2 | 0 | 12 | chưa có | chưa đo |
| 4U | 2 | 0 | 2 | 0 | 0 | 0 | chưa có | chưa đo |
| **Tổng** | **1.403** | **84 (17/56/11)** | **1.089** | **219** | **11** | | | |

Loại thay đổi được theo dõi: bid từ khoá · bid mặc định nhóm · CPA goal nhóm · ngân sách campaign · thêm từ khoá · thêm từ khoá phủ định. Nguồn: `ledger.csv`, `aggregates.json`, `verifier_health.md` của từng sản phẩm.

---

## 3. Detail

**3.1 Cơ chế bộ gác bid ASA (`scripts/asa_bid_watch.py`) so với family `change`**

| Hạng mục | Bộ gác bid ASA | Loop `change--google-ads--all` | Loop `change--asa--all` |
|---|---|---|---|
| Đơn vị | Cụm app × thị trường gồm các từ khoá đã hạ bid | Một đợt thay đổi cấu hình của một campaign | Một đợt thay đổi ở ad group (bid, bid mặc định, CPA goal, thêm từ khoá/phủ định) hoặc campaign (ngân sách) |
| Chỉ số quyết định | Giá bấm, thị phần hiển thị (hiển thị, lượt tải chỉ bắt sự cố) | CPA ròng và lượng chuyển đổi/ngày ròng so với đối chứng | CPI (chi tiêu ÷ lượt cài) ròng và lượt cài/ngày ròng so với đối chứng |
| Cửa sổ | 14 ngày trước vs 14 ngày sau | 14 ngày trước vs 14 ngày sau, chừa 1–3 ngày học | 14 ngày trước vs 14 ngày sau, chừa 1–3 ngày học |
| Điều kiện đủ mẫu | Cụm ≥ 300 lượt bấm ở kỳ nền, dưới đó `THIẾU LƯỢNG` | ≥ 10 chuyển đổi mỗi cửa sổ, ≥ 60% ngày có số | ≥ 10 lượt cài mỗi cửa sổ, ≥ 60% ngày có số |
| Đối chứng | Không có | Campaign khác cùng thị trường/sản phẩm không đổi gì | Ad group (hoặc campaign) khác cùng thị trường + cùng loại campaign, rồi cùng thị trường, rồi cả sản phẩm; không đổi gì trong khung |
| Đo nhiễu nền | 180 cặp cửa sổ 14 ngày không đổi bid, báo động oan 4,6% | Ngày giả (placebo) của chính sản phẩm | Ngày giả (placebo) của chính sản phẩm, đo ở cấp ad group |
| Bậc | XANH · VÀNG (lùi nửa) · ĐỎ (lùi hẳn) · ĐỎ? (theo thêm 7 ngày) | WIN · MID · CUT · CONFOUNDED · NO_CONTROL · INSUFFICIENT | WIN · MID · CUT · CONFOUNDED · NO_CONTROL · INSUFFICIENT |
| Ngưỡng ĐỎ | Giá bấm > +12%, hoặc thị phần tụt > 15 điểm, hoặc hiển thị < −70%, hoặc giá bấm > +12% cùng lúc hiển thị < −25% | Theo `verifier_delta.py` (sàn 10%/25% hoặc nhiễu nền) | Theo `verifier_delta.py` (sàn 10%/25% hoặc nhiễu nền) |
| Verifier | Ngưỡng nằm trong mã, không có phiên bản/duyệt | `delta-v0`, chờ duyệt Leader MKT | `delta-v0`, chờ duyệt Leader MKT (dùng chung) |
| Sổ ghi / audit / playbook | Không có | `ledger.csv`, `verifier_health.md`, `playbook.md` khi chạm ngưỡng | `ledger.csv`, `verifier_health.md`, `playbook.md` khi chạm ngưỡng |
| Đường áp thay đổi | Dán tay (không có script ghi ASA) | Dán tay (`google_ads_update.py` là đường ghi duy nhất) | Dán tay (không có script ghi ASA; chìa ASA là Read Only) |

**3.2 Kế hoạch hạ bid đã sinh (`bid_headroom_2026-04-01_2026-08-16.csv`)**

| Mục | Giá trị |
|---|---:|
| Tổng dòng bảng | 277 |
| Dòng có bid đề xuất | 132 (MJ 48 · TJ 35 · MA 34 · HJ 15) |
| Thị trường có bid đề xuất | TW 56 · JP 30 · HK 16 · TH 10 · VN 9 · KR 6 · US 4 · ID 1 |
| Đối chiếu ảnh chụp bid 30/10: tìm thấy | 121 / 132 |
| — còn bid cũ | 79 |
| — đúng bid đề xuất | 2 |
| — đổi sang giá trị khác | 40 |
| Kỳ chạy thử bộ gác (20/07–02/08 vs 03/08–16/08, không đổi bid) | 10 cụm XANH · 1 cụm ĐỎ? · 6 cụm THIẾU LƯỢNG |

**3.3 Bản đồ năng lực ASA cho loop**

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Số ASA theo ngày cấp campaign/ad group/keyword | Chạy được, 11/14 sản phẩm còn chi trong 30 ngày gần nhất (AA, 4U, TS đã dừng chi) | Mục 2.1 |
| Ảnh chụp bid/ngân sách/trạng thái | Chạy được (`asa_portfolio_pull.py --stages bids`) | `asa_pf_bids_*.csv`, cột `keywordBid`, `keywordModified` |
| Bộ đề xuất hạ bid + bộ gác 14 ngày | Chạy được, chạy tay | `asa_bid_headroom.py`, `asa_bid_watch.py` |
| Nhật ký thay đổi ASA (giá trị cũ → mới, có giờ) | **Chạy được từ 05/11:** qua API Apple Ads Platform, chỉ lùi 183 ngày (từ 09/05/2026) | `scripts/asa_change_history_pull.py`, `products/<MÃ>/Raw Data/UA/Paid Ads/ASA/asa_change_history_*.csv` |
| Family/adapter/verifier/context ASA | **Có từ 05/11** | `scripts/loops/adapter_asa_changes.py`, `family_change.py`, `verifier_delta.py`, `change--asa--all` trong `_registry.json` |
| Nhóm đối chứng cho ASA | **Có trong loop** (cùng thị trường + loại campaign); bộ gác bid vẫn so trước/sau trên cùng cụm | `adapter_asa_changes.py`, `asa_bid_watch.py` |
| Ghi thay đổi lên ASA bằng script | Thiếu (chìa ASA là Read Only; cần Apple nâng quyền Read & Write) | Không có `asa_update.py` (có `google_ads_update.py`, `meta_ads_update.py`) |
| Lấy lịch sử thay đổi qua API Apple Ads | **Chạy được** — thử 05/11 trên cả 3 org, quyền Read Only đủ | `asa_change_history_coverage.json`, mục 2.3 |

---

## 4. Note

- **Cách đối chiếu bid:** khớp theo (app, thị trường, từ khoá chuẩn hoá), lấy bid cao nhất mỗi từ khoá — cùng cách `asa_bid_headroom.py` tính `bid_now`. Ngày ảnh chụp bid lấy theo ngày sửa file.
- **Số chi ASA** (mục 2.1) tính lại 05/11 từ file có tiền tố mã sản phẩm, loại trùng theo (ngày, campaignId), bản có ngày cuối muộn hơn thắng. Với 12/14 sản phẩm, cách này tái lập đúng số của bản đầu trong ngày; MA lệch khoảng 0,1% vì bản đầu lấy từ `landed_spend` của sổ độ phủ. Cột đếm campaign được đếm lại theo một cách thống nhất (campaign có chi > 0), nên có thể lệch vài campaign so với bản đầu.
- **Độ phủ chi tiêu:** 13/14 sản phẩm đối chiếu khớp với Apple (lệch 0%) trên cửa sổ vừa kéo; HKR thiếu 46,7% trên cửa sổ 16/09→04/11 (nguyên nhân chưa tìm ra).
- **Số loop Google Ads** đọc trực tiếp từ `ledger.csv` và `loop_state.json` ngày 2026-11-05; audit nhiễu nền của loop đó nằm ở `verifier_health.md` từng sản phẩm (MA: thay đổi thật vượt ngày giả −4,3 điểm WIN, −2,0 điểm CUT, ngưỡng chưa tách được tín hiệu khỏi nhiễu).
- **Số loop ASA** đọc từ `ledger.csv`, `aggregates.json` và `verifier_health.md` của `change--asa--all` sau lượt chạy 05/11. Một unit của MA đã đối chiếu tay với dữ liệu gốc (chi tiêu và lượt cài trước/sau khớp từng đồng). Thay đổi chỉ tính từ 09/05/2026 nên số unit sẽ lớn dần khi nhật ký được kéo định kỳ. Tương quan có hướng, không phải nhân quả: bid thường được chỉnh khi CPI đã xấu đi nên hồi quy về trung bình có thể giả làm "WIN".
- **Ghi chú múi giờ:** sự kiện nhật ký ghi theo UTC, số theo ngày của org Apple Ads; lệch tối đa một ngày ở biên và ngày đó bị loại khỏi cả hai cửa sổ.
- **Phạm vi:** khảo sát hiện trạng, không đề xuất thay đổi bid cụ thể; bảng bid đề xuất thuộc báo cáo ASA 17/08 (`products/MA/Reports/UA/all_ua_asa_20260817_eup-portfolio-sov-bid_2026-04_2026-08.md`).
