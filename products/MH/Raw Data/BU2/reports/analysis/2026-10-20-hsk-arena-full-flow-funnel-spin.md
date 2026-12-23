# Migii HSK — Đấu trường HSK 3.0: toàn bộ hành trình app và web → vòng quay → free/premium

**Ngày phân tích:** 20/10/2026 · **Kỳ:** `HSK30-2610` (thi 12–18/10) · **Dữ liệu:** 12/10 00:00 → 19/10 23:47 (bảng ngày BQ, chưa gồm 20/10)
**Nguồn:** BigQuery GA4 `migii-hsk.analytics_283900292`, toàn bộ event `arena_*` của app và web prod, cộng tín hiệu premium/mua của chính các thiết bị đó. **Đã loại traffic test** bằng bộ lọc giống [[scripts/hsk-arena-dashboard.sql]]. **Không lọc bài "làm chơi"**: mọi lượt đều được tính, phần nghiêm túc / bỏ ngang / qua loa chỉ được thống kê riêng ở mục 3.
**Script:** [[scripts/hsk-arena-full-flow.sql]] + `scripts/hsk-arena-full-flow-pull.py` (kéo dữ liệu) + `scripts/hsk-arena-full-flow-analyze.py` (tính bảng)
**Trang tóm tắt (artifact):** https://claude.ai/artifact/G9zGFUEKYCDb8CEKmwjKVf
**Liên quan:** [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]], [[2026-10-14-hsk-arena-participation-by-source-platform]], [[2026-10-13-hsk-arena-result-dashboard-data-inventory]], [[2026-10-marketing-migii-hsk]], [[2026-Q4-HSK-plan]], [[migii-hsk-strategy-2026]], [[STRATEGY_4M_2026-2028]]

**Đơn vị đếm:** thiết bị (`user_pseudo_id`). App và web là hai id khác nhau. Trong 3.858 userId đã vào thi, chỉ 35 người thi trên cả hai nền tảng, nên số thiết bị ≈ số người.

---

## 1. TL;DR

1. **Cả kỳ có 3.991 thiết bị vào thi** (app 2.614 · web 1.377), tương đương ~3.880 người, sát ngưỡng Khả thi 4.000 của KPI. 3.681 thiết bị có nộp bài hoặc xem kết quả (app 2.357 · web 1.324).
2. **App rơi nhiều nhất ở đầu và cuối hành trình.** Đầu: 58% người xem sảnh không bấm tham gia (mất 5.474), vì 98% lượt vào sảnh đến từ popup tự mở. Cuối: **chỉ 30% người có kết quả mở vòng quay** (mất ~1.650), vì app chỉ có lối vào vòng quay qua nút nổi. Giữa đường, ~900 người mất từ "chọn nguồn" đến "vào thi" (màn chuẩn bị và bước kiểm tra thiết bị).
3. **Web rơi nhiều nhất ở bước bấm tham gia → popup chọn nguồn: mất 1.171 người (42%).** Máy tính qua được 72%, trình duyệt điện thoại 43%, trình duyệt nhúng (FB/Messenger, Webview) 36%. Lỗi này đã nêu từ 14/10 và vẫn là điểm rơi lớn nhất của web đến hết kỳ.
4. **Vào thi xong, app chỉ 49% làm đủ bài, web 82%.** Trên app, 31% thiết bị chỉ có lượt thoát ngang (trung vị 2 câu, 1,2 phút) và 14% vào thi mà không nộp. 88% lượt bỏ dở trên app dừng ngay ở phần Nghe.
5. **Vòng quay: web 54% người có kết quả đã quay, app chỉ 25%.** Tổng 1.750 lượt quay (app 818 · web 932). Vòng free gần đúng cấu hình nhưng nghiêng về `ARENA60`: **84% lượt quay free trúng mã giảm 60% gói 1 năm** (cấu hình 80%), 9% "may mắn lần sau", 4% mã giảm 50%, còn lại là lượt thi, 7 ngày Premium, Chatbot AI. Vòng premium: **66% "may mắn lần sau"**, 22% thêm lượt thi, 11–12% Chatbot AI.
6. **Tỷ lệ premium: web 8% người quay (đo trực tiếp), app khoảng 21–25%** (ba cách ước tính độc lập cho cùng kết quả, xem mục 6). Trên app, tỷ trọng premium gần như không đổi từ bước chọn nguồn đến bước quay, tức premium và free đi qua các bước với tỷ lệ tương đương nhau.
7. **Mã giảm giá từ vòng quay chưa ra đơn.** App: 423 thiết bị trúng `ARENA60`/`ARENA50`, 67% bấm "dùng", 86% xem paywall, nhưng chỉ 7 có event mua (1,7%). Web: 601 thiết bị trúng, 3 có event mua (0,5%). BQ đếm thiếu đơn chuyển khoản, nên cần đối chiếu purchase-history trước khi kết luận.
8. ⚠️ **Vòng premium cần soát lại.** Ngoài 65% ô trượt, file cấu hình còn hai món `ARENA_HSK_BOOK` (giáo trình) và `ARENA_MONEY_200K` (200k tiền mặt) với tỷ lệ 0%, và code đổi mọi lần trúng 200k thành "may mắn lần sau". Nếu hai món này vẫn hiển thị trên vòng quay thì user thấy giải nhưng không bao giờ trúng được. Trong khi đó, premium chiếm khoảng 1/4 người chơi trên app.

**Phù hợp chiến lược:** Đấu trường phục vụ đúng định vị "biết mình đang ở đâu với HSK 3.0" của [[migii-hsk-strategy-2026]] và hướng Monetization Q4 (vòng quay phát mã giảm giá gói năm). Có hai điểm cần BO/Marketing lưu ý: (a) `ARENA60` trúng cho ~1.000 thiết bị trong kỳ. Rủi ro về luật sale T10 đã nêu ở [[2026-10-14-hsk-arena-hsk30-midpoint-evaluation]] (mục 7). (b) Vòng premium đang trải nghiệm kém hơn vòng free với chính nhóm user trả tiền, trái với mục tiêu giữ chân premium.

---

## 2. Hành trình và tỷ lệ qua từng bước

### Sơ đồ hành trình

```
APP  Nút nổi Home / popup tự mở → Sảnh → Bấm tham gia → Popup chọn nguồn → Chọn nguồn (Migii / Học Bá)
     → Màn chuẩn bị (overview) → Bấm bắt đầu → Kiểm tra thiết bị (loa, bàn phím) → Vào thi
     → Nghe → Đọc → Viết (HSK2+) → Nộp bài → Kết quả → [chứng nhận · BXH · livestream · popup gửi báo cáo]
     → Nút nổi vòng quay (result_fab / lobby_fab) → Quay → Bấm "dùng" voucher → Paywall

WEB  Link (FB/Zalo/Google/direct) → Sảnh → Bấm tham gia → (đăng nhập) → Popup chọn nguồn → Chọn nguồn
     → Chọn level → Đăng ký thành công → Vào thi → Nghe → Đọc → Viết → Nộp bài / Kết quả
     → Popup để lại SĐT → Vòng quay (wheel free/premium) · BXH · popup điểm
```

### Funnel app (tuần tự: đạt bước sau phải đã đạt bước trước)

13.062 thiết bị thấy nút nổi Đấu trường ở Home.

| Bước | Đạt | So bước trước | Mất | So sảnh | Có event (không xét bước trước) |
|---|---|---|---|---|---|
| Xem sảnh | 9.375 | | | 100% | 9.375 |
| Bấm tham gia | 3.901 | 41,6% | **5.474** | 41,6% | 3.901 |
| Thấy popup chọn nguồn | 3.829 | 98,2% | 72 | 40,8% | 3.829 |
| Chọn nguồn | 3.472 | 90,7% | 357 | 37,0% | 3.472 |
| Màn chuẩn bị | 2.942 | 84,7% | **530** | 31,4% | 3.006 |
| Bấm bắt đầu (overview) | 2.941 | 100% | 1 | 31,4% | 3.000 |
| Kiểm tra thiết bị xong | 2.559 | 87,0% | **382** | 27,3% | 2.617 |
| Vào thi | 2.556 | 99,9% | 3 | 27,3% | 2.614 |
| Nộp bài / xem kết quả | 2.218 | 86,8% | 338 | 23,7% | 2.357 |
| Mở vòng quay | 650 | **29,3%** | **1.568** | 6,9% | 1.060 |
| Quay (có kết quả quay) | 545 | 83,8% | 105 | 5,8% | 583 |

- Bước "Nộp bài / xem kết quả" trên app **gồm cả lượt thoát ngang** (app ghi `arena_exam_submit` kiểu `back_exit` khi người dùng bấm Back), nên tỷ lệ 87% là số thô. Số làm đủ bài xem mục 3.
- 1.060 thiết bị mở vòng quay, trong đó 349 mở từ sảnh khi chưa có bài nộp nào (chưa có lượt quay).

### Funnel web

| Bước | Đạt | So bước trước | Mất | So sảnh | Có event (không xét bước trước) |
|---|---|---|---|---|---|
| Xem sảnh | 5.882 | | | 100% | 5.882 |
| Bấm tham gia | 2.778 | 47,2% | **3.104** | 47,2% | 2.778 |
| Thấy popup chọn nguồn | 1.607 | **57,8%** | **1.171** | 27,3% | 1.607 |
| Chọn nguồn | 1.583 | 98,5% | 24 | 26,9% | 1.583 |
| Đăng ký thành công | 1.364 | 86,2% | 219 | 23,2% | 1.492 |
| Vào thi | 1.226 | 89,9% | 138 | 20,8% | 1.377 |
| Nộp bài / xem kết quả | 1.032 | 84,2% | 194 | 17,5% | 1.324 |
| Quay | 613 | 59,4% | **419** | 10,4% | 720 |

- 151 thiết bị web vào thi mà không có đủ chuỗi sảnh → tham gia → đăng ký trong khung 12–19/10. Lý do có thể là đã đăng ký trước 12/10, hoặc mở link thẳng vào bài thi. Cột "Có event" cho số đầy đủ.

### Top điểm rơi

| # | App | Web |
|---|---|---|
| 1 | Sảnh → bấm tham gia: mất 5.474 (58%). Sảnh hầu hết mở bằng popup tự mở (`auto_open` 9.188/9.375), nhiều người chỉ đóng popup | Sảnh → bấm tham gia: mất 3.104 (53%) |
| 2 | Có kết quả → mở vòng quay: chỉ 30% người có kết quả mở (711/2.357). Vòng quay chỉ vào được qua nút nổi | Bấm tham gia → popup chọn nguồn: mất 1.171 (42%), tập trung ở điện thoại và trình duyệt nhúng |
| 3 | Chọn nguồn → vào thi: mất ~900 (26%): 530 ở màn chuẩn bị, 382 ở bước kiểm tra thiết bị | Có kết quả → quay: mất 419 (41%) |
| 4 | Trong bài thi: 803 thiết bị chỉ thoát ngang, 376 không nộp (mục 3) | Trong bài thi: 231 thiết bị không nộp (mục 3) |

### Theo nền tảng / trình duyệt

| Phân khúc | Xem sảnh | Sảnh → bấm | Bấm → chọn nguồn | Chọn nguồn → vào thi | Vào thi → nộp/kết quả | Vào thi | Sảnh → thi |
|---|---|---|---|---|---|---|---|
| App iOS | 6.106 | 37,0% | 88,4% | 74,0% | 86,4% | 1.478 | 24,2% |
| App Android | 3.269 | 50,3% | 89,8% | 73,0% | 87,3% | 1.078 | **33,0%** |
| Web máy tính | 2.611 | 55,1% | 71,9% | 77,8% | 88,1% | 804 | 30,8% |
| Web trình duyệt điện thoại | 2.269 | 41,3% | **43,2%** | 73,3% | 79,1% | 297 | 13,1% |
| Web trình duyệt nhúng | 1.002 | 40,0% | **35,9%** | 86,8% | 71,2% | 125 | **12,5%** |

- App iOS có nhiều lượt xem sảnh nhất nhưng bấm tham gia thấp nhất (37%). Popup tự mở trên iOS nhiều người chỉ lướt qua.
- Web điện thoại và trình duyệt nhúng mất 57–64% ở bước bấm → chọn nguồn, so với 28% trên máy tính. Hai nhóm này cũng ít nộp bài hơn sau khi vào thi (71–79%).

### App: nguồn vào sảnh

| `entry_source` (lần đầu) | Xem sảnh | Vào thi | Tỷ lệ |
|---|---|---|---|
| `auto_open` (popup tự mở) | 9.188 | 2.567 | 27,9% |
| `floating_button` | 120 | 32 | 26,7% |
| `banner` | 58 | 13 | 22,4% |
| `notification` | 9 | 2 | 22,2% |

---

## 3. Trong bài thi: làm đủ, bỏ ngang, qua loa

Mỗi lượt thi bắt đầu từ `arena_exam_start`, ghép với event nộp / kết quả / phần thi đầu tiên sau đó (trước lượt kế tiếp, tối đa 4 giờ). Mỗi thiết bị được xếp vào **một nhóm theo lượt tốt nhất**: làm đủ nộp tay > làm đủ hết giờ > qua loa > thoát ngang > không nộp.

- **Qua loa:** có nộp nhưng làm < 50% số câu, hoặc thời gian < 5 giây × số câu, hoặc < 10 giây cho mỗi câu đã làm; web điểm 0 khi đã có điểm đủ.
- **Thoát ngang:** `submit_type = back_exit` (chỉ app có).
- **Không nộp:** vào thi nhưng không có event nộp lẫn kết quả (đóng app/tab, mất mạng, hoặc web kẹt chuyển phần).

### App: 2.614 thiết bị, 3.380 lượt

| Nhóm | Thiết bị | % | Trung vị câu đã làm | Trung vị phút |
|---|---|---|---|---|
| Làm đủ, tự bấm nộp | 1.251 | 47,9% | 40 | 25,7 |
| Làm đủ, hết giờ tự nộp | 25 | 1,0% | 57 | 60,3 |
| Nộp nhưng làm qua loa | 159 | 6,1% | 32 | 5,9 |
| **Thoát ngang** | **803** | **30,7%** | **2** | **1,2** |
| Vào thi, không nộp/kết quả | 376 | 14,4% | — | — |

Theo lượt: làm đủ 46,6% · qua loa 6,4% · thoát ngang 32,5% · không nộp 14,4%.

### Web: 1.377 thiết bị, 1.790 lượt

| Nhóm | Thiết bị | % | Trung vị phút |
|---|---|---|---|
| Làm đủ, tự bấm nộp | 1.074 | 78,0% | 37,8 |
| Làm đủ, hết giờ tự nộp | 60 | 4,4% | 77,6 |
| Nộp nhưng làm qua loa | 12 | 0,9% | 2,8 |
| Vào thi, không nộp/kết quả | 231 | 16,8% | — |

Theo lượt: làm đủ 80,8% · qua loa 2,8% · không nộp 16,4%. Web không có `answered` nên không có trung vị số câu. Web cũng không có kiểu thoát ngang: người đóng tab giữa chừng nằm trong nhóm "không nộp".

### Lượt bỏ dở dừng ở phần nào

| Nền tảng | Lượt bỏ dở (thoát ngang + không nộp) | Chưa vào phần nào | Dừng ở Nghe | Dừng ở Đọc | Dừng ở Viết |
|---|---|---|---|---|---|
| App | 1.584 | 18 (1%) | **1.393 (88%)** | 154 (10%) | 19 (1%) |
| Web | 293 | 0 | 206 (70%) | 54 (18%) | 33 (11%) |

- Trên app, gần như mọi lượt bỏ dở đều dừng ngay phần Nghe, sau khoảng 1 phút. Hành vi này là "vào xem thử" (khớp với popup tự mở), không phải bỏ giữa bài vì khó.
- Trên web, 30% lượt bỏ dở xảy ra ở Đọc/Viết, cao hơn app. Cần đối chiếu với lỗi kẹt chuyển Nghe → Đọc trên iOS Safari/in-app đã sửa ở nhánh `fix/KB-17137-arena-listening-stuck` (QA 14/10).

### Đi qua từng phần theo level (tỷ lệ trên lượt)

| Nền tảng | Level | Lượt | Nghe | Đọc | Viết | Có nộp/kết quả | Làm đủ |
|---|---|---|---|---|---|---|---|
| App | HSK1 | 1.829 | 99% | 51% | — | 86% | 42% |
| App | HSK2 | 469 | 99% | 67% | 62% | 87% | 60% |
| App | HSK3 | 522 | 100% | 63% | 57% | 83% | 53% |
| App | HSK4 | 354 | 100% | 64% | 57% | 88% | 54% |
| App | HSK5 | 135 | 98% | 42% | 37% | 82% | 33% |
| App | HSK6 | 71 | 100% | 48% | 35% | 85% | 25% |
| Web | HSK1 | 487 | 100% | 85% | — | 86% | 84% |
| Web | HSK2 | 310 | 100% | 89% | 86% | 88% | 86% |
| Web | HSK3 | 458 | 100% | 83% | 77% | 80% | 78% |
| Web | HSK4 | 298 | 100% | 87% | 83% | 86% | 82% |
| Web | HSK5 | 162 | 100% | 75% | 69% | 75% | 71% |
| Web | HSK6 | 75 | 100% | 76% | 71% | 80% | 77% |

- HSK1 trên app chiếm 54% số lượt app, nhưng chỉ 51% lượt sang được phần Đọc. Đây là nhóm "vào xem thử" lớn nhất.
- HSK5–6 trên app chỉ 25–33% lượt làm đủ, thấp nhất trong mọi nhóm. Trên web cùng level vẫn đạt 71–77%. Bài dài (60–80 phút) khó làm trọn trên điện thoại.

### Số lượt thi mỗi thiết bị

| Nền tảng | 1 lượt | 2 lượt | 3 lượt | ≥4 lượt |
|---|---|---|---|---|
| App | 2.052 (78,5%) | 394 (15,1%) | 153 (5,9%) | 15 (0,6%) |
| Web | 1.050 (76,3%) | 249 (18,1%) | 71 (5,2%) | 7 (0,5%) |

---

## 4. Sau kết quả

### App: 2.357 thiết bị có nộp/kết quả

| Hành vi | Thiết bị | % |
|---|---|---|
| Thẻ livestream: thấy | 2.341 | 99,3% |
| … bấm xem livestream | 181 | 7,7% |
| Popup gửi báo cáo kết quả: thấy | 2.148 | 91,1% |
| … gửi | 924 | 39,2% |
| Xem chứng nhận | 923 | 39,2% |
| Bấm chia sẻ chứng nhận | 531 | 22,5% |
| Xem BXH | 527 | 22,4% |
| **Mở vòng quay** | **711** | **30,2%** |
| Quay | 582 | 24,7% |
| Bấm dùng voucher | 283 | 12,0% |
| Bấm CTA Premium | 84 | 3,6% |

### Web: 1.324 thiết bị có nộp/kết quả

| Hành vi | Thiết bị | % |
|---|---|---|
| Popup để lại SĐT: thấy | 1.129 | 85,3% |
| … gửi SĐT | 860 | 65,0% |
| … bỏ qua | 267 | 20,2% |
| **Quay** | **718** | **54,2%** |
| Popup điểm: thấy | 367 | 27,7% |
| … bấm | 318 | 24,0% |
| Xem BXH | 265 | 20,0% |

---

## 5. Vòng quay

### Cơ chế (đọc từ backend `migii_hsk_api_v2`, `src/modules/v1/lucky-spin/`)

- Mỗi bài nộp được cộng 1 lượt quay (`arena-session.service.ts`). Lượt quay dùng chung cả kỳ.
- Có hai vòng: `free` và `premium`. Client gửi loại vòng theo trạng thái gói của user. Backend chọn món theo tỷ lệ cấu hình, chia quota mỗi 100 lượt cho từng instance; khi các món khác hết quota thì rơi về món có tỷ lệ cao nhất.
- Tỷ lệ cấu hình (file seed `json/lucky-spin.json`; cấu hình thật trong DB có thể khác):

| Món | Mã | Vòng free | Vòng premium |
|---|---|---|---|
| Giảm 60% gói 1 năm | `ARENA60` | 80% | — |
| May mắn lần sau | `ARENA_CHANCE_1` + `_2` | 10% | 65% |
| Giảm 50% gói 1 năm | `ARENA50` | 5% | — |
| Thêm 1 lượt thi | `ARENA_TURN_1` | 2% | 20% |
| 7 ngày Premium | `ARENA_PREMIUM_7` | 2% | — |
| 500 lượt Chatbot AI | `ARENA_CHATBOT_500` | 1% | 10% |
| 1.000 lượt Chatbot AI | `ARENA_CHATBOT_1000` | — | 5% |
| Giáo trình HSK | `ARENA_HSK_BOOK` | — | 0% |
| 200k tiền mặt | `ARENA_MONEY_200K` | — | 0% (code ép thành "may mắn lần sau") |

### Phễu quay

| Nền tảng | Có lượt quay (có nộp/kết quả) | Mở vòng quay | Đã quay | Lượt quay | Lượt / người quay |
|---|---|---|---|---|---|
| App | 2.357 | 711 (30,2%) | 582 (24,7%; 82% người đã mở) | 818 | 1,40 |
| Web | 1.324 | không có event mở | 718 (54,2%) | 932 | 1,29 |

- App mở vòng quay qua hai nút nổi: `lobby_fab` (937 lượt mở) và `result_fab` (741 lượt mở). Web hiện vòng quay ngay trong luồng sau kết quả, nên tỷ lệ quay cao gấp đôi app.

### Món trúng theo lượt quay

**Web, vòng free:** 847 lượt, 662 thiết bị

| Món | Lượt | % lượt | Thiết bị trúng | Cấu hình |
|---|---|---|---|---|
| Giảm 60% gói 1 năm | 710 | **83,8%** | 582 | 80% |
| May mắn lần sau | 75 | 8,9% | 72 | 10% |
| Giảm 50% gói 1 năm | 32 | 3,8% | 32 | 5% |
| Thêm 1 lượt thi | 14 | 1,7% | 14 | 2% |
| 7 ngày Premium | 10 | 1,2% | 10 | 2% |
| 500 lượt Chatbot AI | 6 | 0,7% | 6 | 1% |

**Web, vòng premium:** 85 lượt, 61 thiết bị

| Món | Lượt | % lượt | Thiết bị trúng | Cấu hình |
|---|---|---|---|---|
| May mắn lần sau | 56 | **65,9%** | 47 | 65% |
| Thêm 1 lượt thi | 19 | 22,4% | 19 | 20% |
| 500 lượt Chatbot AI | 9 | 10,6% | 9 | 10% |
| 1.000 lượt Chatbot AI | 1 | 1,2% | 1 | 5% |

**App, gộp hai vòng** (app không gửi tên vòng và ghi `ARENA_CHANCE` không có hậu tố): 818 lượt, 583 thiết bị

| Món | Lượt | % lượt | Thiết bị trúng | Kỳ vọng nếu ~620 lượt free + ~203 lượt premium |
|---|---|---|---|---|
| Giảm 60% gói 1 năm | 497 | 60,8% | 401 | 496 |
| May mắn lần sau | 194 | 23,7% | 153 | 194 |
| Thêm 1 lượt thi | 55 | 6,7% | 50 | 53 |
| Giảm 50% gói 1 năm | 33 | 4,0% | 33 | 31 |
| 500 lượt Chatbot AI | 23 | 2,8% | 22 | 27 |
| 7 ngày Premium | 9 | 1,1% | 9 | 12 |
| 1.000 lượt Chatbot AI | 7 | 0,9% | 7 | 10 |

- Trên web, tỷ lệ thực tế bám sát cấu hình. Vòng free nghiêng nhẹ về `ARENA60` (+3,8 điểm), khớp với cơ chế rơi về món tỷ lệ cao nhất khi các món khác hết quota.
- Trên app, kết quả khớp gần như tuyệt đối với giả định **~76% lượt quay ở vòng free và ~24% ở vòng premium**. Đây là một trong các bằng chứng cho tỷ lệ premium ở mục 6.
- Cả kỳ có **~1.000 thiết bị trúng `ARENA60`** (app 401 · web 582) và 65 thiết bị trúng `ARENA50`.

### Sau khi trúng mã giảm giá

| Nền tảng | Trúng ARENA60/50 | Bấm "dùng" voucher | Xem paywall 12–19/10 | Có event mua 12–19/10 |
|---|---|---|---|---|
| App | 423 | 283 (66,9%) | 363 (85,8%) | 7 (1,7%) |
| Web | 601 | không có event | 331 (55,1%) | 3 (0,5%) |

- Người trúng mã có xem paywall, nhưng gần như không mua trong kỳ. Event mua trên BQ thiếu phần lớn đơn chuyển khoản VietQR (~90% doanh thu VN), nên cần đối chiếu purchase-history theo userId. Event mua cũng không ghi mã giảm giá, nên chưa biết đơn nào dùng `ARENA60`.

---

## 6. Free và premium

### Cách xác định

GA4 không có cờ premium đầy đủ: user property `is_premium` của app chỉ có ở ~6% người thi. Báo cáo dùng các tín hiệu sau, theo thứ tự ưu tiên:

1. **Web: param `wheel`** trên `arena_spin` (free/premium). Đây là trạng thái tại lúc quay, chính xác.
2. **App: món trúng chỉ có ở một vòng.** `ARENA60`/`ARENA50`/`ARENA_PREMIUM_7` → free; `ARENA_CHATBOT_1000` → premium.
3. Cùng userId với thiết bị đã biết.
4. purchase-history (gói Premium/MIA còn hạn tại 12/10; file đến 05/10), GA4 `is_premium=true`, GA4 có event mua trước 12/10 → premium.
5. **App thấy popup bán Premium ở Home** (`home_popup_premium_scr_view`) → free. Đã kiểm định: popup hiện ở 66% thiết bị free đã biết, chỉ 1% thiết bị premium đã biết.
6. App chỉ trúng món có ở cả hai vòng và không thấy popup bán Premium → premium (suy luận). 150 thiết bị chỉ trúng món chung, trong đó chỉ 13% thấy popup (nhóm free là 66%), nên phần lớn nhóm này là premium.

Kiểm định trên web cho thấy nguồn 4 bắt đúng premium (10/10 không nhầm) nhưng chỉ bắt được 10/59 người premium thật. Nghĩa là tín hiệu mua/gói **không đủ để đếm premium**. Vì vậy, tỷ lệ premium dưới đây dựa chủ yếu vào vòng quay và popup.

### Tỷ lệ premium ở người quay (đáng tin nhất)

| Nền tảng | Thiết bị quay | Free | Premium | Cách đo |
|---|---|---|---|---|
| Web | 720 | 661 (91,8%) | **59 (8,2%)** | `wheel` trên từng lượt quay; theo lượt: 85/932 = 9,1% |
| App | 583 | 447 (76,7%) | **136 (23,3%)** | gán nhãn theo món trúng + popup |
| App, đối chiếu | 818 lượt | ~620 lượt | ~203 lượt (24,8%) | mô hình hỗn hợp theo tỷ lệ cấu hình (mục 5) |
| App, đối chiếu | 545 | | ~21% | tỷ lệ thấy popup bán Premium |

Ba cách đo độc lập trên app cho cùng một kết quả: **khoảng 21–25% người quay trên app là premium**, gấp ~3 lần web.

### Tỷ lệ premium theo bước funnel app (ước tính theo tỷ lệ thấy popup bán Premium)

Công thức: tỷ lệ thấy popup của nhóm = 66% × (1 − premium) + 1% × premium.

| Bước | Thiết bị | Thấy popup bán Premium | Ước tính premium |
|---|---|---|---|
| Xem sảnh | 9.375 | 45,5% | 32%* |
| Bấm tham gia | 3.901 | 50,0% | 25% |
| Chọn nguồn | 3.472 | 50,3% | 25% |
| Bấm bắt đầu (overview) | 2.941 | 51,0% | 23% |
| Vào thi | 2.556 | 50,9% | 24% |
| Nộp bài / xem kết quả | 2.218 | 52,8% | 21% |
| Mở vòng quay | 650 | 51,7% | 22% |
| Quay | 545 | 52,7% | 21% |

\* Bước xem sảnh có nhiều user ít hoạt động. Nhóm này ít mở Home nên ít thấy popup hơn, khiến ước tính premium bị thổi lên. Từ bước bấm tham gia trở đi, ước tính ổn định hơn.

- Tỷ trọng premium **gần như phẳng (21–25%)** từ bấm tham gia đến quay. Như vậy premium và free đi qua các bước với tỷ lệ tương đương nhau: premium không bỏ ít hơn, cũng không bỏ nhiều hơn.
- **Web:** trước bước quay chỉ xác định được 16–61% thiết bị. Phần lớn user web không có tín hiệu premium nào (web không có popup tương đương, nhiều người chưa đăng nhập). Trong số đã xác định, premium chiếm 6–10% ở mọi bước, khớp với 8% ở người quay.

---

## 7. Rủi ro / điểm cần xác nhận

| # | Vấn đề | Tác động | Owner đề xuất |
|---|---|---|---|
| 1 | App chỉ mở vòng quay qua nút nổi: 30% người có kết quả mở, web 54% | Vòng quay là nơi phát mã giảm giá, nên mất ~1.650 cơ hội tiếp cận paywall trên app | Product + Tech app |
| 2 | Web: bấm tham gia → chọn nguồn vẫn mất 42% (điện thoại 57%, nhúng 64%) đến hết kỳ | Học Bá đi chủ yếu qua web điện thoại / nhúng → ảnh hưởng nặng nhất | Tech web |
| 3 | Vòng premium: 65% trượt; `ARENA_HSK_BOOK`, `ARENA_MONEY_200K` tỷ lệ 0% (200k bị ép thành trượt) | Nếu hai món còn hiển thị: user thấy giải không thể trúng (rủi ro uy tín) với chính nhóm trả tiền (~1/4 người chơi app) | Product + Marketing |
| 4 | `ARENA60` trúng ~1.000 thiết bị, chuyển đổi thấy được rất thấp | Mã giảm sâu bị phát rộng nhưng chưa ra đơn; rủi ro luật sale T10 (báo cáo 14/10) | Marketing Lead |
| 5 | App: ~900 người mất giữa chọn nguồn và vào thi (530 ở màn chuẩn bị, 382 ở kiểm tra thiết bị) | Bước kiểm tra loa / bàn phím có thể là rào cản; cần xem lý do (`audio_ok`, `ime_tested`) | Product |
| 6 | App HSK5–6 chỉ 25–33% làm đủ | Bài dài, khó làm trọn trên điện thoại | Product + Content |
| 7 | Thiếu tracking: app không gửi `wheel`, bỏ hậu tố `ARENA_CHANCE_1/2`; không có `is_premium` trên event arena; web thiếu event mở vòng quay, dùng voucher, thoát ngang | Không đo trực tiếp được free/premium trên app và hành vi sau trúng mã trên web | Tech app + web |

---

## 8. Đề xuất

1. **App: tự mở vòng quay sau màn kết quả** (giống web), hoặc đặt nút "Quay ngay" cố định trong màn kết quả. Nếu app đạt tỷ lệ quay như web (54%), số người tiếp cận mã giảm giá tăng từ ~580 lên ~1.270 mỗi kỳ.
2. **Web: sửa luồng tham gia trên điện thoại / trình duyệt nhúng trước kỳ sau.** Cho chọn nguồn trước khi bắt đăng nhập, hoặc thêm nút "Mở bằng trình duyệt / mở app".
3. **Giảm "vào xem thử" trên app:** màn chuẩn bị nói rõ thời lượng và cấu trúc đề. Cho xem trước 2–3 câu mẫu ngoài lượt thi chính thức. Không tính lượt `back_exit` < 2 phút vào số lượt.
4. **Vòng premium:** gỡ món 0% khỏi giao diện, hoặc cho tỷ lệ thật. Giảm ô trượt (65%) và thay bằng quyền lợi có giá trị với người đã có gói (lượt chấm Viết AI, lượt Chatbot, quà Học Bá).
5. **Mã giảm giá:** đối chiếu purchase-history theo userId của ~1.000 người trúng `ARENA60` để đo đơn thật. Từ kỳ sau, ghi mã giảm giá vào event mua.
6. **Tracking cho kỳ sau:** app gửi `wheel` trên `arena_spin_result` và giữ nguyên mã `ARENA_CHANCE_1/2`; thêm param `is_premium` cho mọi event `arena_*` (cả app và web); web thêm `arena_spin_open`, `arena_voucher_use` và event thoát giữa bài (`pagehide`).

---

## 9. Ghi chú dữ liệu và yêu cầu export để chốt số

- Funnel tuần tự: đạt bước k phải có event bước k và đã đạt bước k−1 (không xét thứ tự thời gian). Cột "Có event" là số thiết bị có event đó, không xét bước trước. Các bước sảnh / tham gia / chọn nguồn / đăng ký / vào thi / nộp-kết quả khớp đúng với [[scripts/hsk-arena-dashboard.sql]] cùng khung ngày.
- Bảng phân loại người thi cộng đủ 100% thiết bị vào thi. Tổng món trúng bằng tổng lượt quay ở mỗi nền tảng và mỗi vòng.
- Số câu mỗi đề (để xét qua loa): HSK1 40, HSK2 60, HSK3 70, HSK4 79, HSK5 72, HSK6 82 (giống [[scripts/hsk-arena-public-overview.sql]]).
- Event mua là proxy GA4 (`in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*`, web `purchase`), thiếu đơn chuyển khoản.
- purchase-history chỉ chứa user có giao dịch từ 01/01/2026, cập nhật đến 05/10. Thiếu người mua gói trọn đời trước 2026.
- **Yêu cầu Tech export để chốt free/premium** (không kèm email/SĐT):
  - `admin_hsk.event_turn`: `user_id`, `is_premium`, `event_code`, `turn_original`, `turn_current` của đợt Đấu trường HSK30-2610.
  - `admin_hsk.lucky_spin_prize`: `user_id`, `code`, `created_at`, 12–19/10. Bảng này không có cột vòng, nên cần ghép với `is_premium`.
  - `purchase`: `id_user`, `product_id`, `time_expired`, `active`, `created_at` cho các userId đã vào Đấu trường. Dùng để xác định premium tại 12/10 và đơn dùng mã `ARENA60`/`ARENA50`.
