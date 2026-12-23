# Thị phần Migii TOPIK: thí sinh TOPIK và nhóm app luyện TOPIK — 10/2026

**Ngày lập:** 10/10/2026
**Phạm vi:** Migii TOPIK, không tính các gói EPS-TOPIK (EPS-TOPIK không nằm trong số thí sinh TOPIK)
**Kỳ:** thị phần thí sinh so năm 2025 và 12 tháng gần nhất T10/2025–T9/2026 (**12T**); thị phần nhóm app so 9T/2025 với 9T/2026

| Nguồn | Nội dung |
|---|---|
| Doc "Người học tiếng Hàn & thí sinh TOPIK toàn cầu 2016–2025" | Lượt đăng ký TOPIK 2025 toàn cầu và VN, TH, ID; thực dự thi 2023 các nước khác; thi tại Hàn 43–50% tổng lượt; ước tính người học tích cực |
| Power BI BusMetrics, project Migii TOPIK (kéo 10/10/2026) | Số đơn theo quốc gia × gói (Order number, Renew User); New User; doanh thu tách IAP / chuyển khoản |
| Sensor Tower (kéo 10/10/2026) | 68 app thuộc hai group "TOPIK + EPS" và "KOREAN_TOPIK + EPS"; download và doanh thu store theo app × 27 thị trường |

Quy đổi 26.000 VND/USD.

---

## 1. Tóm tắt

| Lớp thị trường | Quy mô | Vị trí Migii TOPIK |
|---|---|---|
| **Thí sinh TOPIK** | 566.665 lượt đăng ký (2025) | Người mua ÷ lượt đăng ký: **0,86–0,97% (2025)**, **0,84–1,08% (12T)** |
| **Nhóm app luyện TOPIK** (38 app, 27 thị trường) | Đối thủ 9T/2026: $41,1K doanh thu store, 199K download | **#1**: 45,1% doanh thu IAP, tối đa 78% doanh thu trả phí |

**Kết luận**

1. **Migii TOPIK dẫn đầu nhóm app nhưng chỉ chạm khoảng 1% thí sinh.** Thị phần doanh thu IAP trong nhóm app tăng từ 40,3% lên 45,1% (9T); thị phần thí sinh đi ngang quanh 0,9–1%.
2. **Số đơn tăng nhờ gói mua thêm và gói EPS, không nhờ gói chính.** Số đơn 9T +17%, nhưng gói chính chỉ +8,6%; phần còn lại là gói mua thêm (30 → 288 đơn) và gói EPS (5 → 117 đơn). Lượt thi TOPIK tăng ~15%/năm giai đoạn 2023–2025; nếu 2026 giữ đà này, gói chính của Migii đang tăng chậm hơn thị trường.
3. **Thị trường lõi VN + thi tại Hàn: 1,1–1,6% thí sinh, đi ngang.** Theo cách gán quốc gia hiện tại của Power BI: đơn VN 9T −3% (New User −25%), nhưng VN không mất vào tay đối thủ vì doanh thu store của đối thủ tại VN cũng giảm 31%; đơn KR 9T ×2,1 và Migii giữ #1 doanh thu KR (52,8%), nhưng chỉ có 29–40% download.
4. **TOPIK Writing - Easy6 là đối thủ lên nhanh nhất:** doanh thu store $0,3K → $9,8K, #2 ở KR, TW, HK, TH và #1 ở UZ. App này chỉ làm luyện Viết, một nút thắt chung của thí sinh TOPIK II (câu 53–54).
5. **TW, HK, TH là thị trường mở mới thành công:** Migii #1 doanh thu (37–72%) và ~70% download.
6. **JP, ID là thị trường thua:** Migii #4 doanh thu (12–13%). JP do app Nhật dẫn (TOPIKでる単語2026, TopikOn); ID do Topik Practice, Topik Test, FunPik dẫn. CN, UZ, MN gần như chưa có mặt.

---

## 2. Phương pháp

### 2.1 Thị phần thí sinh

| Thành phần | Cách tính |
|---|---|
| **Tử số** | Người mua Migii TOPIK, không tính gói EPS. Số đơn gồm cả người mua lại và gói mua thêm, nên người mua được ghi thành khoảng xấp xỉ: cận dưới = số đơn − số người đã từng mua (Renew User); cận trên = số đơn |
| **Mẫu số** | Lượt đăng ký TOPIK (지원자). Toàn cầu 566.665 (2025). VN, TH, ID dùng lượt đăng ký 2025; CN, JP, UZ, TW, MN, MM, RU chỉ có thực dự thi 2023, nên thị phần các nước này là mức trần (≤) và không xếp hạng cùng VN, TH, ID. Số người học tiếng Hàn trong doc không dùng làm mẫu số: với phần lớn các nước, số này được ước tính từ chính lượt thi TOPIK (× 4) |
| **Kỳ** | 2025 ÷ lượt đăng ký 2025. 12T ÷ (¼ × 2025 + ¾ × 2026e), với 2026e = 2025 × (1 + 0–15%) vì số 2026 chưa công bố (2024→2025: +14,9%) |
| **Quốc gia** | `dim_country` của Power BI so với nơi thi. Chưa xác minh `dim_country` lấy theo store, IP hay hồ sơ, nên người Việt thi tại Hàn có thể nằm ở VN hoặc KR. VN và thi tại Hàn được tính gộp |

### 2.2 Thị phần nhóm app

**Nhóm app:** 68 app của Sensor Tower chia làm ba nhóm. **38 app luyện TOPIK** (gồm Migii) làm mẫu số. **24 app EPS-TOPIK** được tách riêng (mục 5.3). **6 app học tiếng Hàn chung** (Eggbun, seemile, Type It!…) bị loại.

| Thước đo | Công thức | Ghi chú |
|---|---|---|
| **Download** | Download Migii ÷ (Migii + đối thủ), cùng nguồn Sensor Tower | Kèm biến thể thay download Migii bằng New User nội bộ. Biến thể này là cận trên (đối thủ vẫn dùng số Sensor Tower), sát thực tế hơn ở KR, ID, JP nơi Sensor Tower thiếu download Migii |
| **C1. Doanh thu IAP** | IAP Migii ÷ (IAP Migii + doanh thu store đối thủ) | Cùng kênh store; cận dưới vì Migii bán nhiều qua chuyển khoản |
| **C2. Doanh thu trả phí** | (IAP + chuyển khoản Migii) ÷ (đó + doanh thu store đối thủ) | Cận trên vì không đo được chuyển khoản của đối thủ. Thị phần thật nằm giữa C1 và C2 |

**Số của Migii lấy từ Power BI cho cả hai kỳ; số của đối thủ lấy từ Sensor Tower.** Đối chiếu Sensor Tower với số nội bộ của Migii:

| Thị trường | Doanh thu Sensor Tower ÷ IAP nội bộ, 9T/25 → 9T/26 | Download Sensor Tower ÷ New User nội bộ, 9T/25 → 9T/26 |
|---|---|---|
| 🇻🇳 VN | 1,19 → 1,19 | 0,90 → 0,81 |
| 🇰🇷 KR | 1,16 → 0,79 | 0,55 → 0,61 |
| 🇹🇼 TW | **2,44** → 1,07 | **0,31** → 0,97 |
| 🇭🇰 HK | **1,46** → 1,02 | **0,19** → 0,84 |
| 🇹🇭 TH | 0,99 → 0,87 | **0,12** → 0,97 |
| 🇮🇩 ID | **1,90** → 1,03 | **0,34** → 0,35 |
| 🇯🇵 JP | **6,56** → 0,86 | **0,00** → 0,31 |

- 9T/2026: Sensor Tower khớp doanh thu IAP ở mọi thị trường chính (0,79–1,19). Download khớp ở VN, TW, HK, TH; thiếu ở KR (~60%), ID và JP (~30–35%).
- 9T/2025: Sensor Tower lệch mạnh với Migii ở TW, HK, ID, JP.

"Toàn cầu" là tổng 27 thị trường, áp dụng cho cả Migii và đối thủ: VN, KR, TW, HK, TH, ID, JP, US, CN, UZ, MM, RU, PH, KH, MY, SG, IN, KZ, LA, BD, LK, AU, CA, GB, FR, DE, MO. Sensor Tower không trả số Worldwide qua API và không hỗ trợ Mông Cổ, Nepal. 27 thị trường chiếm 94% IAP và 95% New User của Migii TOPIK (9T/2026).

---

## 3. Thị phần trên thí sinh TOPIK

### 3.1 Theo thị trường

| Thị trường | Mẫu số (lượt) | Người mua 2025 | Người mua 12T | **Thị phần 2025** | **Thị phần 12T** |
|---|---|---|---|---|---|
| **Toàn cầu** | 566.665 | 4.867–5.498 | 5.315–6.125 | **0,86–0,97%** | **0,84–1,08%** |
| **🇻🇳 VN + 🇰🇷 thi tại Hàn** | 85.896 + 245.000–285.000 | 4.311–4.802 | 4.472–5.148 | **1,16–1,45%** | **1,08–1,56%** |
| — 🇻🇳 Việt Nam, nếu gán theo nơi mua | 85.896 | 3.732–4.070 | 3.399–3.906 | 4,34–4,74% | 3,56–4,55% |
| — 🇰🇷 Thi tại Hàn, nếu gán theo nơi mua | 245.000–285.000 | 579–732 | 1.073–1.242 | 0,20–0,30% | 0,34–0,51% |
| 🇹🇭 Thái Lan | 6.818 | 18–29 | 50–54 | 0,26–0,43% | 0,66–0,79% |
| 🇮🇩 Indonesia* | 3.913 | 114–131 | 86–107 | 2,91–3,35% | 1,98–2,73% |
| 🇹🇼 Đài Loan | 7.722 (dự thi 2023) | 30–35 | 235–237 | ≤ 0,45% | ≤ 3,07% |
| 🇷🇺 Nga | 2.887 (2023) | 21–29 | 18–22 | ≤ 1,00% | ≤ 0,76% |
| 🇯🇵 Nhật Bản | 32.993 (2023) | 59–88 | 78–97 | ≤ 0,27% | ≤ 0,29% |
| 🇨🇳 Trung Quốc | 60.834 (2023) | 21–25 | 29–31 | ≤ 0,04% | ≤ 0,05% |
| 🇺🇿 🇲🇳 🇲🇲 Uzbekistan, Mông Cổ, Myanmar | 29.335 (2023) | 7 | 6–7 | ≤ 0,02% | ≤ 0,02% |

\* ID: New User Migii 12T (7.347) gần gấp đôi số lượt đăng ký TOPIK; tệp gồm nhiều người luyện EPS mua gói chung, nên thị phần bị thổi phồng.

Mỹ (91–103 người mua 12T) và Hồng Kông (63–65) có người mua nhưng không có số thí sinh.

### 3.2 Tăng trưởng đơn theo loại gói, 9T/2025 → 9T/2026

| Loại đơn | 9T/2025 | 9T/2026 | Thay đổi |
|---|---|---|---|
| Gói chính (Premium 1M–Lifetime, AI) | 4.304 | 4.673 | **+8,6%** |
| Gói mua thêm (đề dự đoán, MIA, ngữ pháp, video) | 30 | 288 | +258 |
| Gói EPS-TOPIK | 5 | 117 | +112 |
| **Tổng đơn** | **4.339** | **5.078** | **+17,0%** |

---

## 4. Thị phần trong nhóm app luyện TOPIK

| Thị trường | Đối thủ 9T/2026: doanh thu store · download | **Download 9T/26** (biến thể New User) | **C1. Doanh thu IAP** 9T/25 → 9T/26 | **C2. Doanh thu trả phí** 9T/25 → 9T/26 | Hạng (C1) | Đối thủ #1 (C1) |
|---|---|---|---|---|---|---|
| **Toàn cầu** (27 thị trường) | $41,1K · 199K | — (46,3%) | 40,3% → **45,1%** | 78,0% → 77,9% | #1 | Topik Test 16,7% |
| 🇻🇳 VN | $11,2K · 11,8K | **87,9%** (90,0%) | 29,1% → 35,4% | 86,8% → **89,7%** | #2 (#1 theo C2) | Topik Test 56,1% |
| 🇰🇷 KR | $8,1K · 24,4K | 29,2% (40,2%) | 54,0% → **52,8%** | 61,7% → 76,6% | #1 | Easy6 17,8% |
| 🇹🇼 TW | $2,7K · 6,1K | **67,6%** (68,3%) | 49,7% → **72,4%** | = C1 | #1 | Easy6 21,4% |
| 🇭🇰 HK | $1,1K · 0,8K | **69,5%** (73,2%) | 43,6% → **63,4%** | 43,6% → 63,8% | #1 | Easy6 19,9% |
| 🇹🇭 TH | $2,5K · 2,6K | **72,3%** (72,9%) | 10,3% → **37,2%** | = C1 | #1 | Easy6 28,7% |
| 🇮🇩 ID | $2,5K · 19,4K | 9,9% (23,9%) | 14,1% → 12,4% | 36,1% → 34,6% | #4 | Topik Practice 30,6% |
| 🇯🇵 JP | $9,0K · 43,2K | 1,7% (5,4%) | 38,0% → **12,6%** | 46,1% → 15,1% | #4 | TOPIKでる単語2026 40,4% |
| 🇺🇿 UZ | $0,5K · 39,1K | 3,8% (7,0%) | 80,9% → 7,1% | = C1 | #2 | Easy6 80,0% |

- **Doanh thu:** Migii tăng thị phần ở TW, HK, TH, VN; gần như giữ ở KR, ID; giảm ở JP vì doanh thu đối thủ tại JP tăng từ $2,1K lên $9,0K nhờ app Nhật mới; giảm ở UZ vì Easy6 vào (quy mô UZ rất nhỏ).
- **Download:** download đối thủ giảm 57% (461K → 199K), chủ yếu FunPik (−82%) và TOPIK - 한국어능력시험 (−24%); New User Migii giảm 11%. Thị phần download Migii toàn cầu tăng từ 29,5% lên 46,3% (biến thể New User) vì đối thủ co lại, không phải vì Migii tăng.
- **Dòng tiền đối thủ:** doanh thu store đối thủ +11% ($37,0K → $41,1K). Easy6 (+$9,5K), TOPIKでる単語2026 (+$3,9K), TopikOn (+$1,9K) tăng, bù cho Topik Test (−$3,5K), FunPik (−$2,7K), TOPIK - 한국어능력시험 (−$1,1K) giảm. Trong nhóm đối thủ, doanh thu đang dịch chuyển từ app cũ sang app mới.

---

## 5. Đối thủ

### 5.1 Đối thủ chính

| Đối thủ | Kiểu cạnh tranh | Thị phần C1 toàn cầu 9T/26 | Doanh thu store 9T/25 → 9T/26 | Download 9T/25 → 9T/26 | Mạnh ở | Xu hướng |
|---|---|---|---|---|---|---|
| **Topik Test - Learn Korean** | Giá rẻ trọn đời ($9,99), dựa ASO | 16,7% (#2) | $16,0K → $12,5K | 13,5K → 7,6K | VN 56,1%, ID 27,4%, TH 11,6% | Giảm; không cập nhật |
| **TOPIK Writing - Easy6** | Ngách luyện Viết, giá trị cao (~$2,7 doanh thu/download) | 13,1% (#3) | $0,3K → $9,8K | 0,4K → 3,6K | KR 17,8%, TW 21,4%, HK 19,9%, TH 28,7%, JP 17,2%, UZ 80,0% | Tăng nhanh nhất |
| **TOPIKでる単語2026** | Bản địa hóa JP | 5,8% | $0,4K → $4,4K | 0,1K → 16,0K | JP 40,4% | Bản 2026 mới, dẫn JP |
| **FunPik - Learn Korean & TOPIK** | Miễn phí, dẫn download | 5,4% | $6,8K → $4,1K | 212K → 38K | KR 12,4%, HK 11,5%; 76% download ID | Giảm sau khi dừng UA (T5/2026) |
| **TOPIK - 한국어능력시험** | Miễn phí, dẫn ASO KR | 3,5% | $3,7K → $2,6K | 60K → 46K | 44% download KR, 39% download UZ | Kiếm tiền yếu |
| **TopikOn - 韓国語能力試験対策** | Bản địa hóa JP | 3,1% | $0,4K → $2,3K | ~0 | JP 20,6% | Tăng ở JP |
| **Topik Practice - Topik Exam** | Bản địa hóa ID | 1,3% | $0 → $0,9K | ~0 | ID 30,6% | Mới, chỉ ở ID |
| **Edmicro TOPIK** | Nội địa VN | < 1% | VN: $2,5K → $0,4K | VN: 16,2K → 7,5K | 7,7% download VN | Đang rút |

### 5.2 Tác động tới Migii

| Kiểu đối thủ | Tác động |
|---|---|
| **Ngách kỹ năng** (Easy6) | Lấy 18–29% doanh thu ở KR, TW, HK, TH ngay trong năm đầu, đúng các thị trường Migii đang dẫn |
| **Giá rẻ dựa ASO** (Topik Test) | Giữ 56% doanh thu IAP VN nhưng đang giảm; Migii thắng VN nhờ kênh chuyển khoản |
| **Bản địa hóa sâu** (TOPIKでる単語2026, TopikOn, Topik Practice) | Chiếm JP và ID, nơi Migii chưa bản địa hóa. JP là thị trường doanh thu store lớn thứ 3 của nhóm |
| **Miễn phí, dẫn download** (TOPIK - 한국어능력시험, FunPik, KOKOA) | Chiếm đầu phễu KR, UZ, ID; kiếm tiền yếu |

### 5.3 Nhóm app EPS-TOPIK

- Doanh thu store nhóm EPS: $10,7K → $17,9K (9T), trong đó 95% từ một app "EPS-TOPIK" ở Thái Lan ($17,0K).
- Download nhóm EPS: 177K → 98K, tập trung ở KH (18,6K), MM (17,7K), TH (14,0K), LK (13,6K), BD (13,4K), PH (8,6K), ID (4,5K); gần như không có doanh thu ngoài TH.
- Migii bán 117 đơn gói EPS trong 9T/2026 (VN 71, TH 16, ID 12).

---

## 6. Ma trận thị trường

| Vị thế | Thị trường | Thí sinh | Nhóm app (C1 · download) | Chẩn đoán |
|---|---|---|---|---|
| **A. Lõi, đi ngang** | 🇻🇳 VN + 🇰🇷 thi tại Hàn | 1,1–1,6%; chiếm 84% người mua Migii | VN #2 IAP, #1 trả phí · 88% download. KR #1 · 29–40% download | VN mất người dùng mới (mất ranking "topik", ASA bị khóa — báo cáo 9T), không mất về đối thủ. KR tăng đơn nhưng thua đầu phễu trước TOPIK - 한국어능력시험 |
| **B. Mở mới thành công** | 🇹🇼 TW, 🇭🇰 HK | TW ≤ 3,07%; HK không có số thí sinh | #1 · 63–72% · ~70% download | Phụ thuộc viral Threads; Easy6 đã chiếm ~20% doanh thu |
| **C. Học đông, thi ít** | 🇹🇭 TH | 0,66–0,79% (~91.000 người học, chủ yếu học sinh phổ thông, nhưng chỉ 6.818 lượt thi) | #1 · 37% · 72% download | Thắng trong nhóm app nhưng thị trường thí sinh nhỏ; Easy6 chiếm 29% doanh thu |
| **D. Thua đối thủ bản địa** | 🇯🇵 JP, 🇮🇩 ID | JP ≤ 0,29%; ID 2,0–2,7% (thổi phồng do EPS) | #4 · 12–13% | Đối thủ bản địa hóa dẫn |
| **E. Chưa có mặt** | 🇨🇳 CN, 🇺🇿 UZ, 🇲🇳 MN | ≤ 0,05% | UZ #2 · 7% | UZ, MN thuộc nhóm "thi để đi" như VN nhưng Migii chưa có ngôn ngữ và kênh thanh toán |
| **F. Thị trường EPS (đo riêng)** | 🇮🇩 ID, 🇲🇲 MM, 🇰🇭 KH, 🇳🇵 NP | Không thuộc mẫu số TOPIK | Nhóm EPS đông download, gần như không có doanh thu ngoài TH | Cần mẫu số EPS-TOPIK (HRD Korea) |

---

## 7. Đối chiếu với chiến lược

- **"Niche share 39% (#1)"** (`STRATEGY_4M` §2.2) gần với thị phần doanh thu IAP trong nhóm app 9T/2025 (40,3%), nay là **45,1% (#1)**. Đây là thị phần trong nhóm app, không so trực tiếp với thị phần thí sinh. Chiến lược nên ghi rõ cách đo.
- **SOM ~4% thí sinh** (§3.2): Migii TOPIK ở 0,9–1% toàn cầu. Mức 4% chỉ đạt ở VN nếu gán toàn bộ đơn VN cho thí sinh tại VN; tính gộp với thi tại Hàn còn 1,1–1,6%.
- **"Growth — Scale"** (§2.2): gói chính +8,6% (9T), thấp hơn mức tăng lượt thi ~15%/năm giai đoạn 2023–2025. Migii TOPIK chưa tăng nhanh hơn thị trường.
- **TAM TOPIK** (§3.2, số 2024: ~495.000 thí sinh/năm): tổng khớp lượt đăng ký 2024 (493.287), nhưng cơ cấu lệch. VN·ID·TH ghi ~145.000, lượt đăng ký 2025 chỉ 96.627; Japan ghi ~100.000, thực dự thi 2023 là 32.993; Korea ghi ~250.000, khớp dải 245.000–285.000. Cần cập nhật tổng lên số 2025 (566.665) và sửa cơ cấu theo thị trường.

---

## 8. Giới hạn và việc cần làm

| Giới hạn | Ảnh hưởng | Cách thu hẹp |
|---|---|---|
| Chưa rõ `dim_country` của Power BI theo store, IP hay hồ sơ | Không tách được VN và thi tại Hàn | Xác minh với team data |
| Mẫu số 7 nước là thực dự thi 2023; số 2026 chưa công bố | Thị phần các nước này là mức trần; 12T là dải | Tải bảng NIIED "TOPIK 지원자 현황" (data.go.kr) theo quốc gia |
| Lượt đăng ký ≠ người: một người thi nhiều kỳ, nhất là tại Hàn | Thị phần theo người cao hơn số trong báo cáo, nhiều nhất ở KR | — |
| Không có số người mua duy nhất | Người mua là khoảng [đơn − Renew User; đơn] | Lấy số người mua duy nhất theo năm từ backend |
| Người mua gói chung để luyện EPS chưa tách được | Thị phần ID, VN, TH bị thổi | Tách người dùng module EPS qua GA4/backend |
| Sensor Tower không đo chuyển khoản, Admob của đối thủ; số đối thủ không kiểm chứng được | C2 là cận trên; xu hướng đối thủ ở TW, HK, ID, JP cần đọc thận trọng | — |
| Nhóm 38 app do team chọn | Có thể sót app nhỏ hoặc app mới | Rà lại group, theo dõi hằng tháng Easy6, TOPIKでる単語2026, Topik Practice |

*Related: [[2026-10-07-migii-jlpt-thi-phan-9T-2026]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-09-marketing-migii-topik]] · [[STRATEGY_4M_2026-2028]]*
