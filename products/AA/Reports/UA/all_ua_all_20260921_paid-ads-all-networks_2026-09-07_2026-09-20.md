# [BÁO CÁO PAID ADS] — Toàn bộ ad network, chia theo thị trường, 07–20/09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-21
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period so sánh:** PoP 24/08–06/09/2026 (14 ngày liền kề) | YoY: không có — tài khoản quảng cáo của sản phẩm mới mở 05/2025, cùng kỳ 2025 chỉ có Google Ads chạy lẻ
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv` · `.../Cleaned/paid_ads_AA_fb_cleaned.csv` · `.../Google Ads/google_ads_{campaign_daily,geo_daily,adgroup_network_daily,change_history}_7046230935_AA_*.csv` · `.../TikTok/tiktok_{geo,placement,platform}_daily_AA_2026-04-01_2026-09-21.csv` · `.../Meta/meta_placement_daily_AA_2026-04-01_2026-09-21.csv` · `.../Cleaned/asa_campaign_daily_usd_AA_2025-01-01_2026-09-21.csv` · sổ độ phủ `.../_pull_coverage.json`
**Scope:** 4 ad network (Google Ads · Meta · TikTok · Apple Search Ads), mọi thị trường có chi. CPI/IPM chỉ tính cho campaign mục tiêu cài đặt; campaign mục tiêu tiếp cận tách khối riêng. Cả 4 kênh trong kỳ này đều tính tiền bằng VND (ASA chi 0 nên không phát sinh quy đổi USD). Tỷ giá tham chiếu: 25.972,60 VND/USD (trung bình 14 ngày trong kỳ, nguồn currency-api, lấy ngày 21/09/2026).

---

## 0. Chốt

- **Tình hình:** Chi cho campaign mục tiêu cài đặt 45.143.081 VND (+917,6% so kỳ liền kề), lượt cài 1.316 (+437,1%), CPI gộp 34.303 VND (+89,4%). Mức chi 14 ngày này gấp 3,2 lần khối 14 ngày cao nhất của ba tháng trước đó.
- **Nguyên nhân chính:** Hai kênh vừa mở lại đẩy toàn bộ mức tăng — TikTok US iOS (31,3 triệu VND, CPI 144.065 VND) và Meta US (9,8 triệu VND, CPI 57.810 VND); Google Ads US giữ nguyên nhịp cũ ở CPI 17.020 VND. Indonesia mở ngày 17/09 trên Android, 737 lượt cài bằng 826.161 VND.
- **Cần quyết:** (1) TikTok US iOS đang tiêu 6,25 triệu VND mỗi ngày (5 ngày đã chạy, 16–20/09) ở CPI gấp 8,5 lần Google US cùng thị trường — chốt trần chi hay ngưỡng CPI dừng; (2) 6.841.625 VND cho hai campaign TikTok mục tiêu tiếp cận, chưa sinh kết quả đo đếm nào — chốt tiếp tục hay dừng; (3) Indonesia mới có 4 ngày chạy — chốt mức chi thử tiếp.
- **Rủi ro lớn nhất:** Lượt cài Indonesia hiện chỉ có một nguồn là Google Ads tự báo; dữ kiện cài đặt từ Google Play mới có tới 09/09 nên chưa đối chiếu được — chưa nên lấy con số 1.121 VND mỗi lượt cài làm căn cứ tăng ngân sách mạnh.

---

## 1. Executive Summary

### US (iOS)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|---|---|---|---|---|
| P1 | TikTok US iOS chiếm 70,5% chi cài đặt của thị trường US nhưng chỉ mang 37,5% lượt cài US | CPM 281.887 VND với IPM 1,96 — giá hiển thị cao nhất trong ba kênh mà năng suất thấp nhất | Đặt trần chi mỗi ngày và ngưỡng CPI dừng; giữ nguyên creative tới lúc campaign đủ 7 ngày rồi mới chấm | CPI kênh, tỉ trọng chi |
| P1 | Meta US dồn 57,1% chi vào Instagram Reels ở CPI 60.014 VND trong khi Facebook Feed đạt CPI 19.921 VND | Phân bổ hiển thị tự động của Meta; Facebook Feed chỉ nhận 5,3% chi dù IPM 9,91 (gấp 3,7 lần Reels) | Tách nhóm quảng cáo riêng cho Facebook Feed để ép tỉ trọng, thay vì để phân bổ tự động | Trần tiết kiệm lý thuyết 6.162.741 VND |
| P2 | 6.841.625 VND vào hai campaign TikTok mục tiêu tiếp cận, 0 kết quả đo đếm | Campaign đặt mục tiêu REACH nên nền tảng không trả lượt cài — đúng thiết kế; nhưng chỉ số xem cũng thấp: giữ 2s 7,37%, thời lượng xem trung bình 1,19 giây | Chốt mục đích với bộ phận đặt yêu cầu; nếu giữ thì chuyển sang đo bằng chỉ số của chính mình | Chi phí 1000 hiển thị, tỉ lệ giữ 2s |
| P3 | Meta US dừng chi từ 12/09, 9 ngày cuối kỳ không có mặt | Chưa có bản ghi cài đặt cho việc dừng (xem mục 3.2) | Xác nhận với người chạy kênh là chủ đích hay hết ngân sách | — |

### Indonesia (Android)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|---|---|---|---|---|
| P2 | Thị trường mới mở 17/09, mới có 4 ngày chạy, chưa đối chiếu được với cửa hàng | Dữ kiện cài đặt Google Play mới có tới 09/09 (độ trễ bản xuất) | Giữ mức chi hiện thời tới lúc dữ kiện cửa hàng phủ hết 17–20/09 rồi mới quyết tăng | Độ tin của lượt cài |
| P3 | Bản iOS của Indonesia mở 16/09 rồi tắt sau một ngày, không phát sinh chi | Bản ghi cài đặt cho thấy chuyển hướng sang Android (mục 3.3) | Ghi vào sổ hành động để lần tới không thử lại mù | — |

### Hành động hợp nhất (xếp theo tiền liên quan)

| # | Hành động | Kênh × Thị trường | Tiền liên quan trong kỳ |
|---|---|---|---|
| 1 | Chốt trần chi + ngưỡng CPI dừng cho campaign cài đặt TikTok | TikTok × US | 31.262.160 VND |
| 2 | Tách nhóm quảng cáo theo vị trí hiển thị để kéo tỉ trọng về Facebook Feed | Meta × US | 6.162.741 VND (trần tiết kiệm lý thuyết) |
| 3 | Chốt tiếp tục hay dừng hai campaign mục tiêu tiếp cận | TikTok × US + nhóm thị trường khác | 6.841.625 VND |
| 4 | Đối chiếu cửa hàng rồi chốt mức chi thử tiếp cho Indonesia | Google Ads × ID | 826.161 VND |

---

## 2. Bảng số tổng

### 2.1 Toàn bộ — campaign mục tiêu cài đặt

| Chỉ số | 07–20/09 | PoP 24/08–06/09 | Δ |
|---|---|---|---|
| Chi | 45.143.081 VND (1.738 USD) | 4.436.464 VND | +917,6% |
| Hiển thị | 246.942 | 19.355 | +1.175,8% |
| Lượt cài | 1.316 | 245 | +437,1% |
| CPI gộp | 34.303 VND (1,32 USD) | 18.108 VND | +89,4% |

> CPI gộp ở đây chỉ để thấy cơ cấu. Ba kênh đếm lượt cài theo ba cách khác nhau (Google: chuyển đổi của mục tiêu campaign; Meta và TikTok: nền tảng tự quy kết cộng SKAN) nên con số gộp không dùng để xếp hạng kênh — xếp hạng đọc ở mục 3.1.

### 2.2 Theo thị trường — campaign mục tiêu cài đặt

| Thị trường | Nền tảng | Chi | Hiển thị | Lượt cài | CPI | PoP chi |
|---|---|---|---|---|---|---|
| US | iOS | 44.316.920 VND | 178.592 | 579 | 76.540 VND | +898,8% |
| ID | Android | 826.161 VND | 68.350 | 737 | 1.121 VND | mới (PoP = 0) |

### 2.3 Theo thị trường — campaign mục tiêu tiếp cận (TikTok, tách riêng)

| Thị trường | Chi | Hiển thị | Chi phí 1000 hiển thị |
|---|---|---|---|
| US | 6.049.932 VND | 104.215 | 58.052 VND |
| IE | 444.692 VND | 47.051 | 9.451 VND |
| CA | 142.776 VND | 14.300 | 9.984 VND |
| AU | 67.567 VND | 6.213 | 10.875 VND |
| GB | 52.444 VND | 6.302 | 8.322 VND |
| SG | 52.225 VND | 5.876 | 8.887 VND |
| NZ | 31.989 VND | 3.560 | 8.986 VND |
| **Tổng** | **6.841.625 VND** | **187.517** | **36.485 VND** |

### 2.4 Nền so sánh của chính sản phẩm — 6 khối 14 ngày liên tiếp (mục tiêu cài đặt)

| Khối | Chi | Lượt cài | CPI |
|---|---|---|---|
| 29/06–12/07 | 10.670.326 VND | 677 | 15.761 VND |
| 13/07–26/07 | 13.946.656 VND | 597 | 23.361 VND |
| 27/07–09/08 | 10.730.279 VND | 456 | 23.531 VND |
| 10/08–23/08 | 8.822.554 VND | 387 | 22.797 VND |
| 24/08–06/09 | 4.436.464 VND | 245 | 18.108 VND |
| **07/09–20/09** | **45.143.081 VND** | **1.316** | **34.303 VND** |

---

## 3. Detail Report

### 3.1 Theo kênh × thị trường — campaign mục tiêu cài đặt

| Kênh | Thị trường | Nền tảng | Chi | % chi | Hiển thị | Lượt cài | IPM | CPI | CTR | PoP CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| TikTok Ads | US | iOS | 31.262.160 VND | 69,3% | 110.903 | 217 | 1,96 | 144.065 VND | 1,22% | mới |
| Meta Ads | US | không tách ra được | 9.769.946 VND | 21,6% | 55.808 | 169 | 3,03 | 57.810 VND | 1,73% (mọi lượt bấm) | 146.174 → 57.810 VND |
| Google Ads | US | iOS | 3.284.814 VND | 7,3% | 11.881 | 193 | 16,24 | 17.020 VND | 2,63% | 16.520 → 17.020 VND (+3,0%) |
| Google Ads | ID | Android | 826.161 VND | 1,8% | 68.350 | 737 | 10,78 | 1.121 VND | 5,93% | mới |
| Apple Search Ads | — | iOS | 0 VND | 0% | 0 | 0 | — | — | — | 0 |

**Apple Search Ads:** không chi đồng nào trong kỳ, và cũng không chi đồng nào trong 629 ngày trước đó. Đây là số đã kiểm, không phải thiếu dữ kiện: lượt hỏi lại đi đường không lọc campaign (gạn theo mã app phía mình) trả 0 USD, 0 hiển thị, 0 lượt cài. Tài khoản có đúng một campaign `US_AR_exact_hienbt_1/5` chưa từng chạy.

### 3.2 Meta × US — vị trí hiển thị đang ăn tiền

| Vị trí hiển thị | Chi | % chi | % hiển thị | IPM | CPI | Tiền treo |
|---|---|---|---|---|---|---|
| `instagram / instagram_reels` | 5.581.280 VND | 57,1% | 62,5% | 2,67 | 60.014 VND | 3.728.623 VND |
| `instagram / feed` | 2.051.552 VND | 21,0% | 19,0% | 2,36 | 82.062 VND | 1.553.526 VND |
| `instagram / instagram_stories` | 1.259.092 VND | 12,9% | 10,8% | 3,16 | 66.268 VND | 880.592 VND |
| `facebook / feed` | 517.947 VND | 5,3% | 4,7% | 9,91 | 19.921 VND | — (tốt nhất nhóm) |
| `facebook / facebook_reels` | 345.267 VND | 3,5% | 2,8% | 1,90 | 115.089 VND | dưới cổng trọng số — không xếp hạng |

"Tiền treo" là trần tiết kiệm lý thuyết nếu vị trí đó đạt CPI của vị trí tốt nhất; dùng để xếp thứ tự việc theo tiền, không phải dự báo.

Ba quảng cáo chạy trong kỳ, cùng nhóm `Relax`:

| Tên quảng cáo | Chi | Hiển thị | Lượt cài | CPI |
|---|---|---|---|---|
| `Romanticize resting` | 6.342.458 VND | 37.671 | 114 | 55.636 VND |
| `Create more than consume` | 2.207.497 VND | 11.295 | 37 | 59.662 VND |
| `Healthy hobby` | 1.219.991 VND | 6.842 | 15 | 81.333 VND |

Meta chỉ có chi trong 4 ngày 08–11/09 rồi dừng. Đã hỏi lại chính tài khoản quảng cáo theo từng ngày: từ 12/09 đến 21/09 không ngày nào phát sinh chi. Đây là **quan sát từ chỉ số**, chưa phải bản ghi cài đặt — bản xuất Meta không mang lịch sử đổi trạng thái nên chưa khẳng định được là tắt chủ đích hay hết ngân sách.

### 3.3 Thao tác đã triển khai — chỉ nhận thứ có bản ghi cài đặt

| Thời điểm | Campaign | Thay đổi | Cũ → Mới | Nguồn bản ghi |
|---|---|---|---|---|
| 16/09 11:38 | `ID_AA_ios_anhdm_16/9` | tạo campaign (đổi tên từ `US_AA_ios_anhdm_19/5 #2`) | — → tCPA 20.000 VND | `google_ads_change_history_7046230935_AA_2026-08-23_2026-09-21.csv` |
| 16/09 11:45 | `ID_AA_ios_anhdm_16/9` | tCPA | 20.000 → 1.000 VND | cùng trên |
| 16/09 11:48 | `ID_AA_ios_anhdm_16/9` | trạng thái | PAUSED → ENABLED | cùng trên |
| 17/09 10:31 | `ID_AA_ios_anhdm_16/9` | trạng thái | ENABLED → PAUSED | cùng trên |
| 17/09 10:32 | `ID_AA_and_anhdm_17/9` | tạo campaign Android | — → tCPA 1.000 VND | cùng trên |
| 17/09 10:34 | `ID_AA_and_anhdm_17/9 #2` | tạo campaign Android thứ hai | — → tCPA 3.999 VND | cùng trên |
| 17/09 10:36 | `ID_AA_and_anhdm_17/9 #2` | tCPA | 3.999 → 1.000 VND | cùng trên |
| 17/09 10:41 | `ID_AA_and_anhdm_17/9 #2` | trạng thái | PAUSED → ENABLED | cùng trên |
| 17/09 15:33 | `ID_AA_and_anhdm_17/9 #2` | tCPA | 1.000 → 2.125 VND | cùng trên |

Toàn bộ do `marketing2@eupgroup.net` thực hiện. Google Ads US không có thay đổi cài đặt nào trong kỳ.

**Quan sát từ chỉ số — chưa phải hành động đã ghi nhận:** TikTok có chi trở lại từ 11/09 (campaign tiếp cận) và 16/09 (campaign cài đặt); Meta có chi 08–11/09 rồi dừng. Bản xuất của hai kênh này không mang lịch sử đổi trạng thái nên chưa nâng lên mức bản ghi cài đặt được.

### 3.4 Yếu tố chính đẩy CPI

| Kênh × Thị trường | Yếu tố | Số đo |
|---|---|---|
| TikTok × US | Giá hiển thị cao, năng suất thấp | Campaign cài đặt chỉ chạy 5 ngày (16–20/09) ở mức 6,25 triệu VND mỗi ngày. CPM 281.887 VND, IPM 1,96. Video giữ 2s 24,84%, giữ tới nửa phim 10,28%, xem hết 7,91%, thời lượng xem trung bình 3,99 giây. Tần suất 1,47 trên 75.503 lượt tiếp cận — chưa phải cạn tệp xem |
| Meta × US | CPI cải thiện nhờ cả giá lẫn năng suất | So kỳ liền kề: giá hiển thị -47,55%, năng suất +45,21% (phân rã log của bộ phân rã phễu). IPM 1,93 → 3,03 |
| Google Ads × US | Đi ngang | CPI 16.520 → 17.020 VND (+3,0%) so kỳ liền kề. So cùng cửa sổ 14 ngày của tháng trước (07–20/08): CPI 13.304 → 17.020 VND (+27,9%), do tỉ lệ bấm-thành-cài rơi từ 96,47% xuống 61,86% trong khi giá hiển thị giảm 18,1% |
| Google Ads × ID | Chạy dưới mức giá thầu mục tiêu | Giá thầu mục tiêu đặt 2.125 VND từ 15:33 ngày 17/09; CPI thực tế 1.121 VND. Tỉ lệ bấm 5,93%, bấm-thành-cài 18,20%. Theo mạng: mạng hiển thị 84,2% chi (CPI 1.173 VND), mạng tìm kiếm 15,3% chi (CPI 916 VND) |

### 3.5 Next Steps

| Hành động | Kênh × Thị trường | Loại | Mục tiêu | Thời hạn |
|---|---|---|---|---|
| Đặt trần chi mỗi ngày và ngưỡng CPI dừng | TikTok × US | Kiểm soát | Chốt ngưỡng trước lúc campaign chạy đủ 7 ngày | 23/09 |
| Tách nhóm quảng cáo theo vị trí hiển thị, ép tỉ trọng về Facebook Feed | Meta × US | Thử nghiệm | Kéo CPI kênh về vùng dưới 40.000 VND | 30/09 |
| Chốt mục đích và cách đo hai campaign mục tiêu tiếp cận | TikTok × US + nhóm thị trường khác | Quyết định | Có chỉ số nghiệm thu, hoặc dừng | 23/09 |
| Đối chiếu lượt cài Indonesia với dữ kiện cửa hàng rồi mới quyết tăng chi | Google Ads × ID | Kiểm chứng | Xác nhận con số 737 lượt cài | lúc dữ kiện Google Play phủ tới 20/09 |
| Bổ sung quy ước: không đổi tên campaign đang chạy | Meta, TikTok | Vận hành | Tránh lặp lỗi nhân đôi số (mục 4) | 30/09 |

---

## 4. Note

**Phương pháp.** Cửa sổ 14 ngày 07–20/09/2026; kỳ so sánh là 14 ngày liền kề 24/08–06/09/2026. Ngày 21/09 bị loại vì chưa đủ ngày. Bộ phân rã phễu của Google Ads mặc định so với cùng cửa sổ của tháng trước (07–20/08) — chỗ nào dùng mốc đó đã ghi rõ trong bảng. CPI/IPM chỉ tính cho campaign mục tiêu cài đặt; campaign mục tiêu tiếp cận nằm ở mục 2.3 với bộ chỉ số riêng, không gộp vào CPI kênh. Thị trường và nền tảng đọc từ bản xuất breakdown thật của từng kênh, không suy từ tên campaign. Phân rã theo kênh chạy bằng `scripts/{google_ads,meta_ads,tiktok_ads,asa}_funnel_decomp.py` trên đúng cửa sổ này.

**Độ phủ.** Sổ độ phủ `_pull_coverage.json` (lượt kiểm 21/09/2026) báo cả bốn kênh đạt, độ hụt 0,00%: Google Ads đối chiếu với tổng cấp campaign, Meta với chỉ số cấp campaign đi đường khác với đường đã nạp, TikTok với báo cáo cấp nhà quảng cáo, ASA với báo cáo campaign không lọc.

**Một lỗi số đã sửa trong lượt này.** Bảng Meta trước lúc dựng lại đang đếm chi tháng 9 gấp đôi: campaign `US_AA_anhdm_8/9` từng mang tên `US_AA_reach_anhdm_8/9`, mà bộ nạp nhận diện dòng bằng TÊN campaign, nên một khi tên đổi thì mỗi ngày nằm hai lần dưới hai tên. Số sai là 19.539.892 VND cho kỳ này; số đúng, dựng lại theo dữ kiện nền tảng, là 9.769.946 VND — khớp con số hỏi lại trực tiếp từ tài khoản quảng cáo. Lỗi này lặp lại được với bất kỳ campaign nào bị đổi tên giữa chừng ở Meta.

**Caveat.**
- Cửa sổ kết thúc 20/09 nằm trong vùng trễ quy kết của Meta và TikTok (SKAN cộng mô hình hoá, 1–3 ngày): lượt cài cuối kỳ có thể cộng thêm về sau, tức CPI hai kênh này có xu hướng giảm nhẹ lúc đọc lại. Không lấy đuôi kỳ làm căn cứ dừng campaign.
- Lượt cài Indonesia hiện chỉ có một nguồn là Google Ads tự báo. Dữ kiện cài đặt Google Play mới phủ tới 09/09 nên chưa đối chiếu được 17–20/09.
- Không có số kinh doanh để đối chiếu cho kỳ này: bảng Business Metrics mới đóng tới 31/08/2026.
- Meta không trả được chiều thiết bị cùng lúc với chiều quốc gia nên cột nền tảng của Meta để trống, không suy đoán.
- Chưa có dữ kiện giữ chân hay doanh thu theo kênh cho kỳ này, nên báo cáo không kết luận kênh nào mang người dùng tốt hơn — chỉ nói về chi phí mỗi lượt cài.
- Không so sánh hiệu quả giữa US và Indonesia: sức mua và mặt bằng giá đấu khác nhau, mỗi thị trường chỉ so với chính nó.
