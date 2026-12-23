# Weekly Paid-Ads Report Structure — Biến thể nhịp 7 ngày (ĐÃ BỊ THAY THẾ)

> ## ⛔ KHÔNG dùng file này cho BÁO CÁO TUẦN ĐỊNH KỲ
>
> Từ 22/08/2026, báo cáo tuần UA (ASO + Paid Ads) do **bộ dựng khoá cứng** sinh ra:
> `python scripts/ua_weekly/notes.py --new <tuần>` → `python scripts/ua_weekly/run.py --week <tuần>`.
> Hợp đồng cấu trúc duy nhất: [`../../_shared/ua-weekly-report-structure.md`](../../_shared/ua-weekly-report-structure.md).
>
> **Bản dưới đây trái ba điều khoản của hợp đồng đó**, nên không được dùng thay:
>
> | Điểm | Bản dưới đây | Hợp đồng khoá cứng |
> |---|---|---|
> | Cùng kỳ năm trước | **bỏ YoY**, thay bằng xu hướng 4 tuần | **bắt buộc** bảng cùng tuần ISO năm trước |
> | Chuẩn hoá kỳ | 7 ngày cứng, PoP 7 ngày liền kề | ngày hiệu lực (`edays`) + tuần ISO |
> | Chuỗi thời gian | 4 tuần | 8 tuần |
> | Chiến dịch không phải install | có làn Non-Install riêng | **loại hẳn**, khai ở `excluded_campaigns` |
> | Cắt lát | per Market → kênh | 1 sản phẩm × 1 store × 1 thị trường |
> | Dạng file | markdown rời | một trang HTML, hai tab, có cổng kiểm ba tầng |
>
> **Còn dùng file này khi nào:** user yêu cầu RÕ một bản markdown rời cho một cửa sổ
> 7 ngày tuỳ ý (soi nhanh một đợt, không phải bản tuần định kỳ). Khi đó **ghi ngay
> trong header** rằng đây không phải báo cáo tuần chuẩn, để không ai đem so với bản
> tuần định kỳ.

> Reference cho ua-paid-ads-specialist. Template tháng đầy đủ vẫn dùng `../../_shared/report-structure-v2.md` (5 khối: Chốt → Exec → Số → Detail → Note + Health Score 100 + YoY + Me/Re). Nội dung dưới đây chốt với Leader MKT - LuongTD (15/07/2026), bổ sung Chốt tuần 29/07/2026, bị thay thế cho nhịp tuần định kỳ từ 22/08/2026.

---

## Khi nào dùng file này thay v2

| Nhịp | Structure | Nguồn |
|---|---|---|
| **Tuần định kỳ** | bộ dựng khoá cứng, một trang HTML hai tab | `scripts/ua_weekly` + `_shared/ua-weekly-report-structure.md` |
| **Tháng / quý** | 5 khối đầy đủ (Chốt → Exec → Số → Detail → Note) + Health Score 100 + PoP + YoY + Me/Re | `_shared/report-structure-v2.md` |
| **Cửa sổ 7 ngày tuỳ ý, user yêu cầu rõ bản markdown rời** | Biến thể dưới đây (§0–§5) | File này |

Cửa sổ mặc định: **7 ngày gần nhất có data đủ 4 kênh** (không phải 7 ngày tính đến hôm nay — data ads trễ). PoP = **7 ngày liền kề trước đó**. Ghi rõ 2 cửa sổ trong header.

---

## 7 khác biệt so với template tháng (đã chốt)

| # | Thay đổi | Lý do |
|:--:|---|---|
| 1 | Thêm **§0 Cổng toàn vẹn dữ liệu** lên đầu | Cửa sổ 7 ngày rất nhạy — 1 ngày lỗi/gap lệch cả so sánh |
| 2 | "Executive Summary" → **"Biến động tuần"** (delta + action, bỏ cột root-cause dài) | Tuần trả lời "đổi gì / làm gì tuần tới", không luận nhân quả dài |
| 3 | Detail tổ chức **per Market → kênh bên trong** (KHÔNG ép Market × Platform) | Google/ASA không tách platform → ô Market×Platform bị rỗng/lệch |
| 4 | **Bỏ YoY**, thay bằng **xu hướng 4 tuần** khi cần | YoY 1 tuần nhiễu do mùa vụ + ngày lẻ |
| 5 | **Bắt buộc nhãn định nghĩa conversion** mỗi kênh | Thiếu nhãn → install phồng (Google ACA event ≠ install) |
| 6 | **Non-Install có làn riêng** ở §1 & §3 | Chi Non-Install thường lớn hơn nhiều ô install |
| 7 | **Bỏ Campaign Health Score 100 hàng tuần** → verdict 1 dòng/market | Health Score hợp nhịp tháng; quá nặng cho tuần |

---

## Header bắt buộc

```markdown
# BÁO CÁO PAID ADS — TUẦN (7 NGÀY) · [Product] · [Scope market]

**Ngày báo cáo:** YYYY-MM-DD  ·  **Yêu cầu bởi:** [Vị trí] - [Tên]  ·  **Phân tích bởi:** ua-paid-ads-specialist
**Cửa sổ:** [cur 7d] vs PoP [prior 7d]  ·  **Nguồn:** [kênh + max-date + freshness]
**Quy đổi:** 1 USD = [rate] VND ([rate] lấy từ `scripts/fx_rate.py` - nguồn công khai, ghi ngày lấy; chỉ để so ngang; số gốc giữ nguyên tệ từng kênh)
**Scope:** chỉ chi phí + install/traffic ads (không CR/ARPPU/organic)
```

---

## Chốt tuần (≤4 dòng — ngay sau header, TRƯỚC §0)

Cùng tinh thần Section 0 của template tháng (v2 §Chốt), bản rút cho tuần:

```markdown
## Chốt tuần

- **Tuần này:** [1 câu + số key — chi X, install Y, Δ đáng chú ý nhất]
- **Cần quyết/làm tuần tới:** [1-2 gạch — scale/kill/hold cụ thể, lấy từ P1 của §2]
- **Đang chờ:** [anomaly chờ xác nhận / data chưa đủ tuổi — bỏ dòng nếu không có]
```

Số trong Chốt phải khớp §1. Không có việc cần quyết → ghi "Giữ trạng thái, theo dõi [metric]".

---

## §0 · Cổng toàn vẹn dữ liệu (đọc trước mọi con số)

Bảng 1: mỗi kênh 1 dòng.

| Kênh | Data đến | Freshness | Cảnh báo trong tuần | Định nghĩa "conversion" |
|---|---|:---:|---|---|

- **Freshness:** ✓ nếu max-date ≥3 ngày tuổi (Meta/TikTok) / ≥1 ngày (ASA) / ≥2 ngày (Google). Nếu 3 ngày cuối cửa sổ chưa đủ tuổi → đánh dấu "provisional", không kết luận kill/scale trên đoạn đó.
- **Cảnh báo trong tuần:** liệt kê ngày gap (spend=0) hoặc ngày dip bất thường (spend/impr lệch >50% so với ngày kề). Cách phân biệt artifact vs thật: check **số dòng ad** ngày đó (dòng bình thường + spend thấp = nghi delivery/tracking, không phải pull thiếu).
- **Định nghĩa conversion (bắt buộc):** Google `ACi` = install / `ACA` = in-app event (KHÔNG phải install); ASA = install (có thể installs>taps do attribution); Meta/TikTok install = self-report (thường cao hơn BM/MMP); TikTok objective traffic/awareness = Non-Install.
- ⚠️ Nếu có ngày anomaly kéo PoP lệch >20% → nêu ở đây + trong lần chạy thật vào **AskUserQuestion xác nhận anomaly** trước khi kết luận (P0 Rule + CLAUDE.md >20% PoP).

---

## §1 · Ảnh chụp danh mục (per market)

| Market | Chi Install (USD) | Install-thực* | Chi Non-Install (USD) | ΔChi tuần | ΔInstall tuần | Ghi chú |
|---|---:|---:|---:|---:|---:|---|

- **Install-thực\*** = tổng conversion CHỈ từ kênh có định nghĩa = install (ASA + Google-ACi + Meta/TikTok-install). **Loại** Google-ACA event và traffic-conv. Ghi công thức dưới bảng.
- Dòng "Tổng": tổng chi (USD, có FX). **KHÔNG quy blended CPI toàn danh mục** (trộn install/event/traffic = vô nghĩa) — nêu lý do ở §5.
- Xu hướng 4 tuần: 1 cột sparkline chữ (↗↘→↗) hoặc note ngắn, khi Leader cần momentum.

---

## §2 · Biến động tuần (thay Executive Summary)

| # | Biến động (số key) | Nguyên nhân ước đoán | Việc làm tuần tới | Chỉ số theo dõi |
|:--:|---|---|---|---|

- Priority P1/P2/P3. P1 = xử lý trước (gồm mọi anomaly cần xác nhận).
- "Việc làm tuần tới" = action cụ thể (scale/kill/test/hold + %), KHÔNG "audit/verify". Nếu chờ xác nhận anomaly → ghi "giữ nguyên tới khi xác nhận [ngày]".
- Ngôn ngữ trung tính (P1/P2/P3 thay severity; không "mạnh/yếu/nghiêm trọng").

---

## §3 · Chi tiết theo thị trường (kênh nằm bên trong)

Mỗi market material 1 khối: 1 bảng kênh + 2-3 bullet (đổi gì / vì sao / làm gì).

```markdown
### [MARKET]
| Kênh (nền tảng) | Chi tuần | Install/Conv | CPI (native) | ΔChi | ΔConv | Loại |
|---|---:|---:|---:|---:|---:|---|
```

- Cột **Loại** = nhãn conversion (install ACi / event ACA / self-report / Non-Install). Bắt buộc.
- CPI ghi **tệ gốc của kênh** (Google/Meta/TikTok = VND, ASA = USD) + ($USD) trong ngoặc để so ngang.
- Platform chỉ thêm khi kênh có tách (Meta iOS vs Android). Kênh không tách (Google/ASA) → 1 dòng.
- **Funnel decomposition (CPM/CTR/CVR)** CHỈ mở khi 1 kênh có anomaly CPI/CTR → 1-2 dòng chẩn đoán (dùng `google_ads_funnel_decomp.py` cho Google), không mở mặc định.
- Market quy mô nhỏ: 1 dòng ở §1, không cần khối §3.

---

## §4 · Channel-mix & phân bổ (lõi media-buyer, bản gọn tuần)

- Share chi install giữa các kênh trong cùng market (+ % Non-Install).
- Hướng ngân sách tuần tới: dồn về marginal-CPI thấp + đang ăn; giữ nguyên kênh có số bị artifact tới khi xác nhận. 1-2 câu/market, không mô hình đầy đủ (để tháng).

---

## §5 · Note

- **Phương pháp:** PoP 7d liền kề; Google qua `google_ads_funnel_decomp.py` (kiểm PASS reconcile); ASA/Meta/TikTok từ cleaned (verify cột).
- **Vì sao không blended CPI toàn danh mục:** trộn install (ACi/ASA/Meta) + event (ACA) + traffic (TikTok).
- **Caveats:** ngày gap/dip; Meta self-report > BM/MMP; Google ACA = event; FX chỉ để so ngang; rate phải cite source + ngày lấy qua `scripts/fx_rate.py`.
- **Verdict tuần:** 1 dòng/market (giữ / scale kênh X / hold chờ xác nhận). **KHÔNG chấm Health Score 100** — để báo cáo tháng.

---

## Checklist pre-output (tuần)

- [ ] Chốt tuần ≤4 dòng ngay sau header, số khớp §1, có dòng cần quyết/làm tuần tới
- [ ] §0 cổng toàn vẹn: freshness + ngày gap/dip + nhãn conversion mỗi kênh
- [ ] PoP = 7 ngày liền kề (KHÔNG month-shifted); nếu dùng `google_ads_funnel_decomp.py` thì tự set `--period` + kiểm PoP window đúng 7d trước
- [ ] Detail per Market → kênh bên trong (không ép Market×Platform)
- [ ] Cột "Loại" (định nghĩa conversion) có đủ mọi dòng
- [ ] Install-thực loại event ACA + traffic; không blended CPI toàn danh mục
- [ ] Non-Install tách làn riêng §1 + §3
- [ ] Anomaly >20% PoP → nêu §0 + (lần thật) AskUserQuestion xác nhận
- [ ] KHÔNG Health Score 100; verdict 1 dòng/market
- [ ] Ngôn ngữ trung tính; tiếng Việt có dấu; thuật ngữ ads giữ tiếng Anh
