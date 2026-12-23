# 📊 UA Campaign Review — ASA Japan Track, v2 (rà soát toàn bộ + mở rộng phạm vi)

> ⚠️ **Đã thay thế** — dùng bản mới nhất tại [2026-08-20-asa-jp-keyword-audit-final.md](2026-08-20-asa-jp-keyword-audit-final.md) (thêm cột đề xuất bid cụ thể theo %/$ và ngưỡng an toàn). Giữ file này lại để tham chiếu lịch sử quá trình rà soát/sửa lỗi.

*Cập nhật báo cáo [2026-08-20-asa-jp-keyword-relevance-cpa-cap-audit.md](2026-08-20-asa-jp-keyword-relevance-cpa-cap-audit.md) theo yêu cầu rà soát lại logic, tiêu chí, và mở rộng đề xuất cho TOÀN BỘ từ khóa (không chỉ phần trùng lặp nội bộ).*

## Thông tin chung

| Mục | Chi tiết |
|---|---|
| App | Mazii, Migii JLPT, HeyJapan, Todaii |
| Kênh | ASA (Apple Search Ads) |
| Thị trường | Đài Loan, Nhật, Mỹ, Việt Nam, Hong Kong, Hàn Quốc, Thái Lan, Indonesia (8 thị trường — bổ sung Indonesia so với v1) |
| Thời gian | 2026-07-21 → 2026-08-19 (30 ngày) |
| Phạm vi | 581 dòng App×Thị trường×Từ khóa (toàn bộ từ khóa đang chạy, không chỉ 149 từ khóa trùng lặp của v1) |
| Mục tiêu | Giảm cạnh tranh nội bộ **và** tăng cạnh tranh với sản phẩm bên ngoài — cắt chi lãng phí, tăng SOV |

---

## 0. Rà soát bản audit trước — phát hiện & đã sửa

### Lỗi cộng dồn chi tiêu (quan trọng nhất)

Bản v1 tính Spend bằng cách **outer-join** báo cáo Performance (theo Keyword) với báo cáo SOV (theo Search Term), rồi lấy Spend của SOV làm fallback cho các dòng không khớp Keyword. Vấn đề: ~170 dòng/app chỉ tồn tại bên báo cáo SOV dưới dạng search-term không khớp bất kỳ Keyword nào bên Performance (do Search Match/broad-match sinh ra biến thể câu tìm kiếm thực tế) — outer-join đã **cộng nhầm Spend của các dòng này vào tổng**, dù chúng không phải chi phí keyword-level thực sự theo báo cáo Performance.

**Bằng chứng cụ thể**: tổng chi tiêu 149 từ khóa trùng lặp ở v1 là **$5,815** — tính lại chỉ dùng Spend từ báo cáo Performance (nguồn duy nhất đáng tin cho chi phí) ra **$5,077** — chênh **13%**. Ví dụ dòng bị ảnh hưởng nặng nhất: Migii JLPT trên `日文` (Đài Loan) — v1 ghi $102.42, thực tế Performance report = $0.

**Đã sửa**: Spend/Install/CPA lấy DUY NHẤT từ báo cáo Performance; SOV chỉ dùng cho Impression Share/Rank, không bao giờ dùng cho chi phí.

### Cách đặt CPA cap — nâng cấp từ global sang theo thị trường

v1 dùng 1 mức cap duy nhất cho mỗi (App, Tier), áp chung cho cả 8 thị trường. Vấn đề: CPA baseline chênh lệch 5-10 lần giữa thị trường (Mazii tại VN $0.05-0.24 vs tại Đài Loan $0.4-1.3) — cap global quá chặt ở thị trường đắt, quá lỏng ở thị trường rẻ.

**Đã sửa**: cap tính theo chuỗi fallback ưu tiên dữ liệu càng cụ thể càng tốt:
```
1. (App, Thị trường, Tier) nếu ≥20 installs  → độ tin cậy "high"
2. (App, Tier) toàn cầu nếu ≥20 installs      → độ tin cậy "medium"
3. (App, Thị trường) tổng                     → độ tin cậy "low"
4. (App) tổng                                 → độ tin cậy "low"
```
Cap = CPA blended của mức được chọn × 1.25. Kết quả: 564/581 dòng (97%) đạt độ tin cậy "high".

### Các sửa khác

- **Combined Impression Share >100%** (do Apple đo IS độc lập theo từng app, không loại trừ lẫn nhau) — nay giới hạn (clamp) về 100% khi phân loại mức độ cạnh tranh ngoài, tránh gây hiểu lầm là lỗi dữ liệu.
- **Ngưỡng bằng chứng**: xác định "app nào dẫn đầu" một từ khóa chỉ tính app có ≥3 installs; dòng có <10 installs được xếp vào "Test thêm"/"Theo dõi" thay vì khuyến nghị tăng/giảm mạnh ngân sách — tránh quyết định dựa trên nhiễu thống kê (Outlier Bias).
- **Mở rộng phạm vi**: từ 149 từ khóa (chỉ phần ≥2 app trùng nhau) sang toàn bộ 581 dòng — vì mục tiêu lần này gồm cả "tăng cạnh tranh với bên ngoài" (áp dụng cho từ khóa chỉ 1 app bid, không có xung đột nội bộ), không chỉ "giảm cạnh tranh nội bộ".

---

## 1. Khung quyết định (áp dụng cho toàn bộ 581 dòng)

**Bước 1 — Tier phù hợp**: Brand / Core fit / Adjacent fit / Conquesting / Low fit / Cross-brand (nội bộ) — như tiêu chí đã chốt trước đó.

**Bước 2 — Có cạnh tranh nội bộ hay không** (≥2 app eUp cùng bid 1 từ khóa/thị trường):

| | Là app đúng tier nhất trong nhóm | Không phải app đúng tier nhất |
|---|---|---|
| **Cross-brand (nội bộ)** | — | **Rút** (bất kể CPA) |
| **SOV ngoài An toàn (≥90%)** | Giữ dẫn đầu, hấp thụ SOV | **Giảm mạnh/rút** — nhường hẳn |
| **SOV ngoài Cẩn trọng (40-89%)** | Giữ dẫn đầu (siết cap nếu vượt) | **Giảm dần có kiểm soát** |
| **SOV ngoài Theo dõi (<40%)** | Giữ dẫn đầu | **Giữ tạm, theo dõi** — ưu tiên xử lý external trước |

**Bước 3 — Không có cạnh tranh nội bộ** (chỉ 1 app bid — thuần túy quyết định cạnh tranh với bên ngoài):

| Tier | Trong cap + đúng hướng | Vượt cap | Mẫu nhỏ (<10 installs) |
|---|---|---|---|
| Brand | Giữ nguyên (nếu SOV đã cao) / **Tăng bid — bảo vệ brand** (nếu SOV chưa áp đảo) | — | — |
| Core fit / Adjacent fit | **Tăng bid** nếu còn dư địa SOV | Giữ nguyên, không tăng | Test thêm |
| Conquesting | Giữ ngân sách test riêng | Giảm | Test thêm |
| Low fit | Giữ mức thấp | Giảm/dừng | Theo dõi |

---

## 2. Kết quả tổng hợp

| Chỉ số | Giá trị |
|---|---|
| Tổng chi tiêu 30 ngày (đã đối soát) | **$10,154** |
| Tổng số dòng | 581 |
| Có cạnh tranh nội bộ | 152 dòng, $3,932 |
| Đề xuất **tăng bid** (cơ hội tăng SOV) | 116 dòng, $3,658 |
| Đề xuất **giữ nguyên** (đang đúng) | ~193 dòng, $4,304 |
| Đề xuất **giảm/rút** (cắt lãng phí) | 67 dòng, $1,191 |
| Cần **test thêm/theo dõi** (mẫu nhỏ hoặc external đang thắng) | ~205 dòng, $904 |

### Theo thị trường

| Thị trường | Tổng chi tiêu | Tăng bid | Giữ nguyên | Giảm/rút | Theo dõi |
|---|---|---|---|---|---|
| Đài Loan | $3,779 | $544 (24 kw) | $2,356 (41 kw) | $788 (29 kw) | $90 (36 kw) |
| Nhật Bản | $2,465 | $1,445 (21 kw) | $716 (27 kw) | $171 (6 kw) | $133 (68 kw) |
| Mỹ | $1,258 | $670 (16 kw) | $362 (14 kw) | $63 (7 kw) | $163 (43 kw) |
| Việt Nam | $724 | $307 (15 kw) | $353 (22 kw) | $41 (6 kw) | $23 (26 kw) |
| Hong Kong | $592 | $156 (9 kw) | $324 (18 kw) | $60 (6 kw) | $52 (18 kw) |
| Hàn Quốc | $531 | $250 (21 kw) | $181 (10 kw) | $12 (2 kw) | $89 (19 kw) |
| Thái Lan | $498 | $138 (8 kw) | $207 (15 kw) | $39 (8 kw) | $114 (16 kw) |
| Indonesia | $307 | $148 (2 kw) | $133 (5 kw) | $18 (3 kw) | $8 (20 kw) |

**Nhận xét**: Nhật Bản có tỷ lệ "Tăng bid" cao nhất so với tổng chi tiêu (59%) — nhiều từ khóa generic đúng hướng nhưng đang underinvest, đặc biệt Mazii trên chính brand keyword của mình (SOV chưa áp đảo ngay tại thị trường quê nhà). Đài Loan vẫn là nơi có giá trị "Giảm/rút" lớn nhất về số tuyệt đối ($788) dù tỷ trọng trên tổng chi tiêu không cao nhất — phản ánh đúng thực tế: Đài Loan có QUY MÔ chi tiêu lớn nhất nên mọi loại hành động đều lớn theo tỷ lệ.

---

## 3. Ví dụ cụ thể theo thị trường (top 3 tăng / top 3 giảm mỗi thị trường theo chi tiêu)

### Đài Loan
- **Tăng**: HeyJapan `學習 日語` ($102.96, Adjacent fit), HeyJapan `日語五十音` ($45.45, Core fit), Migii JLPT `jlpt n2 vocab` ($40.56, Core fit)
- **Giảm**: HeyJapan `學日文` ($147.83, Adjacent fit — Todaii đúng tier hơn), Migii JLPT `日文單字` ($133.46, Adjacent fit — 3 app khác cùng bid), Mazii `moji` ($64.61, Conquesting — trùng với Todaii)

### Nhật Bản
- **Tăng**: Mazii `mazii` — chính brand của mình ($468.35!) — SOV chưa áp đảo ngay tại Nhật; Migii JLPT `jlpt` ($235.50, Core fit); Mazii `japanese dictionary` ($188.56, Core fit)
- **Giảm**: Mazii `japanese grammar` ($71.25, Low fit, không overlap — tự thân không đúng hướng); Mazii `nihongo` ($47.44, Low fit, trùng Migii JLPT); Mazii `japanese english` ($27.37, Low fit)

### Mỹ
- **Tăng**: Todaii `japanese learning` ($106.81), Todaii `learn japanese` ($89.98), Migii JLPT `jlpt exam` ($83.82) — đều Core fit
- **Giảm**: Todaii `kanji study` ($22.82, Conquesting, không overlap — tự thân vượt cap), Todaii `jlpt test` ($17.74, Adjacent fit, trùng Migii JLPT), Todaii `takoboto` ($9.54, Conquesting, trùng Mazii)

### Việt Nam
- **Tăng**: Mazii `mazii` ($118.39, Brand), Migii JLPT `đề thi jlpt` ($50.10, Core fit), Mazii `từ điển hiragana` ($48.61, Adjacent fit)
- **Giảm**: Migii JLPT `kanji` ($19.59, Adjacent fit, trùng Mazii), Mazii `japanese` ($7.56, Low fit), Migii JLPT `minano nihongo 50 bài` ($6.26, Low fit)

### Hong Kong
- **Tăng**: Todaii `日語學習` ($32.33), `easy japanese` ($29.14), `日语` ($27.17) — đều Core fit
- **Giảm**: Migii JLPT `moji` ($42.48, Conquesting, trùng Todaii), Todaii `jlpt` ($7.95, Adjacent, trùng Migii JLPT), **Migii JLPT `todaii japanese` ($7.47, Cross-brand nội bộ — đang bid brand của chính Todaii, nên rút ngay bất kể CPA)**

### Hàn Quốc
- **Tăng**: Todaii `일본어 공부` ($33.61), `일본어 한자` ($22.40), `일본어 문법` ($17.89) — Core fit
- **Giảm**: Todaii `회독jlpt` ($6.36, trùng Migii JLPT), Migii JLPT `japanese` ($5.28, Low fit, trùng Todaii)

### Thái Lan
- **Tăng**: Todaii `เรียนภาษาญี่ปุ่น` ($78.89), `5ส ภาษาญี่ปุ่น` ($11.70), Migii JLPT `jlpt n4` ($11.60)
- **Giảm**: Todaii `jlpt` ($13.81, trùng Migii JLPT), Migii JLPT `kanji` ($11.45, trùng Todaii), Migii JLPT `japanese` ($6.66, Low fit, trùng Todaii)

### Indonesia (thị trường mới trong v2)
- **Tăng**: Migii JLPT `jlpt n5` ($141.17, Core fit) — chi tiêu lớn nhất thị trường này, đúng hướng, còn dư địa
- **Giảm**: Migii JLPT `jepang` ($7.93, Low fit), `belajar bahasa jepang` ($7.72, Low fit), `japanese` ($2.12, Low fit)

*Toàn bộ 581 dòng (không chỉ top ví dụ) có trong data chi tiết và artifact tương tác.*

---

## 4. Giới hạn & Bias (không đổi so với v1, vẫn cần nhắc lại)

- Cap vẫn là "sàn vệ sinh" theo chi phí lịch sử — chưa có data LTV/retention theo từ khóa.
- Tier phân loại theo heuristic từ khóa của Claude, chưa được Product/Marketing từng app xác nhận.
- 1 giai đoạn 30 ngày — chưa loại trừ yếu tố mùa vụ.
- Riêng v2: việc mở rộng sang "Tăng bid" cho từ khóa external-only dựa trên combined_is thấp (còn dư địa) — nhưng "còn dư địa SOV" không tự động nghĩa là "đáng đầu tư thêm"; vẫn cần xác nhận nhu cầu thị trường thực tế (search volume) trước khi tăng ngân sách lớn, đặc biệt các từ khóa mẫu nhỏ.

## Related

- Data chi tiết: `data/operational/marketing/2026/2026-08-20-asa-jp-full-keyword-recommendation-converted.md`
- Artifact tương tác: xem link đã publish trong hội thoại
- Tiêu chí gốc: `decisions/2026-08-20-marketing-asa-noi-bo-canh-tranh-tieu-chi.md`
- Audit v1 (đã phát hiện lỗi, xem mục 0 ở trên): `reports/analysis/2026-08-20-asa-jp-keyword-relevance-cpa-cap-audit.md`
