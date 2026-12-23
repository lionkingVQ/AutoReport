# Tiêu chí & Phương pháp đánh giá cạnh tranh từ khóa ASA nội bộ giữa các app BU2

**Ngày:** 2026-08-20
**Mục tiêu:** Xác định khi nào 2+ app eUp đang tự cạnh tranh nhau trên cùng từ khóa Apple Search Ads (ASA), và cách xử lý **không đơn thuần bằng giảm bid/CPI** — vì giảm bid đồng loạt sẽ nhường Share of Voice (SOV) lại cho đối thủ **bên ngoài** thật sự, không giải quyết được xung đột nội bộ.

---

## 0. Data nền tảng đã kiểm chứng

Rà 3 file SOV hiện có (`data/converted/ua-jlpt-sov-ios-vn.md`, `ua-topik-sov-ios-vn.md`, `ua-hsk-sov-ios-vn.md`) cho thấy pattern rõ ràng:

| Từ khóa | App đang bid | SOV app | Đối thủ nội bộ | Đối thủ external mạnh nhất |
|---|---|---|---|---|
| `migii` | Migii JLPT | 8.3% | Migii TOPIK **89.9%** | không đáng kể |
| `migii hsk` | Migii JLPT | 2.31% | TOPIK 17.44% + HSK 15.47% | 小红书 13.4%, Mondly 9.76% |
| `luyện tiếng nhật` | Migii HSK | 34.26% | Migii JLPT **65.74%** | **không có** — 100% SOV chia hết nội bộ |
| `thi jlpt` | Migii HSK | 29.13% | Migii JLPT 70.87% | không có |
| `học tiếng nhật`/`kanji`/`hiragana`/`nihongo` | Migii JLPT | 12–44% | **Mazii** 36–52% | LENGO, Mondly ~5–10% |
| `hey korea`/`korean`/`eggbun`/`funpik` | Migii TOPIK | 7–30% | **HeyKorea** **58–93%** | Teuida ~9–22% |
| `tiếng trung`/`luyện tiếng trung` | Migii HSK | 10–38% | **HeyChina** 5–51% | Hanzii 12–40% (không phải app eUp) |

**Insight chính:** vấn đề nội bộ nặng nhất không phải JLPT/TOPIK/HSK đụng nhau (chỉ trùng ở brand "migii") — mà là **Mazii, HeyKorea, HeyChina đang là "đối thủ" ASA lớn nhất của chính JLPT/TOPIK/HSK** trên hầu hết từ khóa generic. `data/product-wiki/topik-product-bible.md:306` hiện liệt kê HeyKorea là "đối thủ ASA chính" của TOPIK — không có cờ phân biệt nội bộ/bên ngoài. Đây chính là lỗ hổng cần vá bằng khung tiêu chí dưới đây.

---

## 1. Tiêu chí đánh giá

**Tiêu chí 1 — Nhận diện nội bộ (Internal Flag).** So `Competitor App ID` trong SOV report với danh sách App ID các app eUp: JLPT `1463267540`, TOPIK `6445801713`, HSK `6444041413`, Mazii `933081417`, HeyKorea `6449217947`, HeyChina `1627376962` (HeyJapan chưa xác nhận App ID). Khớp → INTERNAL, không khớp → EXTERNAL.

**Tiêu chí 2 — SOV cộng gộp (Combined SOV).** `Combined SOV = SOV(app đang bid) + Σ SOV(các app eUp khác xuất hiện)`. Đây là số phải bảo toàn — mọi xử lý internal conflict không được làm số này giảm.

**Tiêu chí 3 — Có/không có external threat.** So Combined SOV với SOV của đối thủ EXTERNAL mạnh nhất. Nếu không có đối thủ external nào đáng kể (như `luyện tiếng nhật`: 100% chia hết nội bộ) → xử lý không rủi ro. Nếu có external mạnh → cần điều phối cẩn thận hơn (Tiêu chí 4).

**Tiêu chí 4 — App nào nên dẫn đầu (Intent Match).** Không dựa vào ai đang bid cao hơn, mà dựa vào: (a) match với sản phẩm cốt lõi — từ khóa thi cử (jlpt/topik/hsk/luyện thi/đề thi) → app luyện thi dẫn đầu; từ khóa tra cứu/học chung chung (từ điển, kanji tra cứu, hangul...) → app dictionary/learning dẫn đầu; (b) CR/LTV thực tế theo keyword nếu có data ASA cost thật (hiện repo chưa có, chỉ có SOV); (c) cùng Market Track hay không (xem [[STRATEGY_4M_2026-2028]] mục Trục 2, Japan/Korea/China Track) — nhường SOV cho app cùng track vẫn giữ user trong hệ sinh thái, rủi ro thấp hơn nhiều so với nhường cho app ngoài.

**Tiêu chí 5 — Ngưỡng ưu tiên.** Chỉ xử lý từ khóa có Traffic score ≥2.0 **và** tổng SOV nội bộ ≥15%. Từ khóa long-tail traffic thấp không đáng chi phí phối hợp.

---

## 2. Phương pháp đánh giá — Ma trận quyết định

Với mỗi từ khóa có ≥1 đối thủ INTERNAL, xếp vào 1 trong 4 ô dựa trên **mức độ overlap nội bộ** (Combined SOV nội bộ) và **mức độ đe dọa external** (SOV đối thủ ngoài mạnh nhất):

| | External threat THẤP (top external SOV nhỏ/không có) | External threat CAO (top external SOV lớn) |
|---|---|---|
| **Internal overlap CAO** (≥30%) | 🟢 **Rút ngay, không cần bù** — lãng phí thuần túy, không ai để mất SOV vào tay (vd `luyện tiếng nhật`, `migii`) | 🟡 **Tái phân bổ có kiểm soát** — app không dẫn đầu giảm/rút, app dẫn đầu tăng bid hấp thụ, theo dõi Combined SOV 2-4 tuần (vd các từ khóa Mazii/HeyKorea/HeyChina) |
| **Internal overlap THẤP** (<30%) | ⚪ **Không cần xử lý** — overlap không đáng kể | 🔵 **Theo dõi, chưa hành động** — external mới là vấn đề chính, không phải nội bộ |

**Nguyên tắc bắt buộc khi xử lý ô 🟡 (trường hợp phức tạp nhất, cũng là mối lo chính của Ngọc):** không bao giờ giảm bid cả hai app cùng lúc. App không dẫn đầu rút/giảm → app dẫn đầu tăng bid tương ứng để hấp thụ đúng phần SOV vừa trống ra. Đo lại Combined SOV sau 2-4 tuần để xác nhận nhóm eUp không bị tụt tổng thể vào tay external.

---

## 3. Quy trình áp dụng (từng từ khóa)

1. Lấy SOV report của app đang bid trên từ khóa đó.
2. Gắn nhãn Internal/External cho từng đối thủ (Tiêu chí 1).
3. Tính Combined SOV nội bộ và SOV external mạnh nhất (Tiêu chí 2, 3).
4. Lọc theo ngưỡng ưu tiên (Tiêu chí 5) — bỏ qua nếu traffic/overlap quá thấp.
5. Xếp vào ô tương ứng trong ma trận quyết định (Mục 2).
6. Nếu rơi vào ô 🟡: xác định app dẫn đầu bằng Tiêu chí 4, áp dụng nguyên tắc tái phân bổ.

**Gap cần lưu ý khi áp dụng:** repo hiện chỉ có data SOV (thị phần hiển thị) và ASO rank (organic), **chưa có data CPI/cost/spend theo từ khóa ASA thật** — nên Tiêu chí 4(b) tạm thời chỉ dựa vào suy luận intent, chưa có bằng chứng ROI trực tiếp.

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Market Track logic dùng cho Tiêu chí 4
- [[topik-product-bible]] — nơi phát hiện HeyKorea bị gọi là "đối thủ ASA chính" mà không phân biệt nội bộ
- `data/converted/ua-jlpt-sov-ios-vn.md`, `ua-topik-sov-ios-vn.md`, `ua-hsk-sov-ios-vn.md` — nguồn data dùng để kiểm chứng
