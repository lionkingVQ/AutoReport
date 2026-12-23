# Product — Cơ cấu gói & bảng giá

> **Cập nhật:** 28/10/2026 | **Nguồn:** nhật ký giá App Store Connect (kéo 02/10 và 06/10/2026), báo cáo bán hàng Apple/Play, thông báo giao dịch từ backend AA, nhật ký thao tác giá ở `Finalized/pricing/_logs/` (23/09, 21/10 và 28/10/2026) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Cơ cấu gói, bậc giá và cơ chế giảm giá theo từng thị trường. Skill phân tích doanh thu đọc file này để biết ARPPU kỳ vọng và để giải thích thay đổi doanh thu do đổi giá.

---

## Điền gì vào đây

Ba khối, theo thứ tự:

1. **Cấu trúc tổng quan** — có mấy loại gói (dùng thử / theo tháng / theo năm / trọn đời / gói cộng thêm), gói nào mở tính năng nào.
2. **Hệ thống bậc giảm giá** — bậc nào tồn tại, ai được, áp lúc nào. Đây là thứ hay giải thích các cú nhảy ARPPU mà nhìn giá niêm yết không thấy.
3. **Bảng giá từng thị trường** — mỗi thị trường một bảng, ghi rõ tiền tệ và ngày cập nhật gần nhất.

## Cấu trúc tổng quan

| Gói | Thời hạn | Mở gì | Ghi chú |
|---|---|---|---|
| Gói tuần (iOS có 6 SKU; gói chính `artasy_sub_weekly`) | 7 ngày | — | Ẩn trên iOS từ 24/07/2026; Leader MKT chốt giữ ẩn ngày 29/09/2026 (xem `actions/all/pricing.md`). Đơn tuần mới cuối cùng trên iOS là 29/07/2026 (báo cáo Sales Apple tới 25/10/2026); đơn gia hạn của người đăng ký cũ vẫn còn |
| Gói tháng (iOS có 4 SKU; gói chính `artasy_sub_monthly`) | 1 tháng | — | |
| Gói năm (iOS có 7 SKU) | 1 năm | — | Chỉ cặp `artasy_sub_yearly` và `artasy_sub_yearly_offer` phải khớp giá; xem phần dưới bảng |

**Loại:** Observation | **Độ tin:** ✅ Verified (danh sách SKU đọc từ nhật ký giá App Store 06/10/2026; trạng thái bán đọc từ báo cáo Sales Apple)

- **17 SKU thuê bao ở trạng thái APPROVED trên App Store** (nhật ký giá kéo 06/10/2026): tuần `artasy_sub_weekly`, `artasy_sub_weekly_sale30`, `artasy_sub_weekly_sale30_bait`, `artasy_sub_weekly_sale50`, `base_artasy_sub_weekly`, `trial_artasy_sub_weekly`; tháng `artasy_sub_monthly`, `artasy_sub_monthly_sale30`, `base_artasy_sub_monthly`, `trial_artasy_sub_monthly`; năm (7 SKU) `artasy_sub_yearly` (Yearly), `artasy_sub_yearly_offer` (Yearly Offer, mã subscription 6786588966), `artasy_sub_trial_yearly` (Yearly Special), `trial_artasy_sub_yearly` (Free Trial), `base_artasy_sub_yearly` (Base), `artasy_sub_yearly_sale30` (niêm yết neo cao, US 49,99 từ 03/12/2025) và `artasy_sub_yearly_sale50`.
- **Hai SKU gói năm cần phân biệt:** `artasy_sub_yearly` là gói năm giá thường; `artasy_sub_yearly_offer` là gói có intro offer, và đây là thứ nhóm marketing gọi là "intro offer" hoặc "gói 1Y ưu đãi". Yearly Special (`artasy_sub_trial_yearly`) là gói năm có dùng thử miễn phí 3 ngày ở 175 vùng (theo đọc trực tiếp 23/10/2026, chưa kiểm lại).
- **Cột "Mở gì" để trống:** repo chưa có tài liệu quyền lợi theo từng gói nên không suy đoán.

## Hệ thống bậc giảm giá

| Bậc | Mức giảm | Điều kiện | Áp khi nào |
|---|---|---|---|
| Intro offer iOS của `artasy_sub_yearly_offer` | 50% giá niêm yết 1 năm của chính gói, theo từng nước: 173 trên 175 nước ở 49,2–50,5% từ 21/10/2026; NG và TZ đặt lại 49,93% và 49,95% ngày 28/10/2026 | Người đăng ký mới; trả theo năm, 1 kỳ (1 năm); **giá tuyệt đối theo nước**, không tự đổi khi đổi giá niêm yết | 175 nước có intro offer: 170 nước từ 02/07/2026, GB và 3 nước khác từ 22/09, US từ 07/10; mức 50% áp từ 21/10/2026 |
| Offer Google Play `welcome-offer-30` của `artasy_sub_yearly_offer` | 50% giá base plan ở 174 vùng từ 21/10/2026 (trước đó 30%; AU, CA, GB, SG 50%; US 30,194%) | Người đăng ký mới; **giảm theo phần trăm**, nên tự đổi theo khi đổi giá base plan | Mã offer giữ `welcome-offer-30` vì Play không cho đổi mã; mức giảm thật là 50% |

**Loại:** Observation | **Độ tin:** ✅ Verified (cấu hình đọc trực tiếp 21/10 và 28/10/2026, nhật ký ở `Finalized/pricing/_logs/`) · 🟡 Likely (phần ghi chú về công cụ đọc: theo phiên 21/10, chưa kiểm lại)

- **iOS và Play khác cơ chế:** intro iOS là giá tuyệt đối đặt theo từng nước; offer Play là phần trăm giảm trên giá base plan. Hạ giá niêm yết gói Yearly Offer thì Play tự đi theo, iOS thì không. Ví dụ VN: ngày 24/09/2026 giá niêm yết Offer hạ từ 390.000đ xuống 165.000đ trong khi intro iOS vẫn 209.000đ (đặt từ 02/07), nên năm đầu đắt hơn năm gia hạn cho tới khi sửa ngày 21/10 (intro 82.000đ). Quy tắc: đổi giá niêm yết gói Offer ở nước nào thì đổi intro iOS của nước đó cùng lúc (`actions/all/pricing.md`).
- **Đọc ở đâu:** intro offer iOS nằm ở `introductoryOffers` của từng subscription trong API App Store Connect, không có trong kết quả MCP `asc_list_subscriptions`. Offer Play nằm ở `offers` của base plan, không có trong `play_get_iap_catalog` (chỉ giá base plan). Báo cáo `all_research_inapp_20260922_yearly-intro-offer-effect_2026-09.md` đọc catalog bằng hai công cụ này nên ghi "0 introductory offer": đó là khuyết dữ liệu chứ không phải số đo (đã có banner đính chính ở đầu báo cáo). Cách gọi API đọc và đổi giá: `knowledge-base/methodology/store-pricing-operations.md`.
- **Cặp Yearly và Yearly Offer từ 29/10/2026 (đã đặt lịch ngày 28/10):** không còn nước iOS nào có giá `artasy_sub_yearly` cao hơn niêm yết `artasy_sub_yearly_offer` (VN, ID hạ Yearly; NG, TZ nâng Offer; Apple chỉ nhận ngày hiệu lực từ hôm sau), và 8 vùng Play có Yearly cao hơn đã hạ bằng Offer ngay ngày 28/10. Còn lại 4 nước iOS (US, ISL, NPL, UKR) và 13 vùng Play có Yearly thấp hơn niêm yết Offer, giữ nguyên vì đặt bằng Offer nghĩa là tăng giá gói chính. Chi tiết: `actions/all/pricing.md`.

## Bảng giá — `<MÃ THỊ TRƯỜNG>` (`<tiền tệ>`) | Cập nhật: `<dd/mm/yyyy>`

| Gói | Giá niêm yết | Giá sau giảm | Ghi chú |
|---|---|---|---|
| `<tên gói>` | | | |

*(nhân bảng trên cho mỗi thị trường đang hoạt động trong `config/markets.json`)*

---

## Nhật ký đổi giá niêm yết (App Store, 7 thị trường)

**Loại:** Observation | **Độ tin:** ✅ Verified (US, gói tháng/tuần/năm) · 🟡 Likely (gói năm + offer, Android)

Ngày hiệu lực lấy từ nhật ký giá App Store Connect, kéo ngày 02/10/2026 cho US, GB, CA, AU, DE, FR, VN (file `Raw Data/Business Metrics/Price History/AA_iosPriceHistory_US-GB-CA-AU-DE-FR-VN_20261002.csv`). Giá niêm yết, đơn vị tiền địa phương. Leader MKT (LuongTD) xác nhận 02/10/2026 là gói năm có tăng giá gần đây.

| Gói | TT | Chuỗi đổi giá (giá ban đầu → các lần đổi) |
|---|---|---|
| Tháng | US | 4,99 → **9,99** (07/01/2026) → **12,99** (12/05/2026) |
| Tháng | GB | 4,99 → **9,49** (07/01) → **9,99** (12/05) |
| Tháng | CA | 6,99 → **11,49** (07/01) → **14,99** (12/05) → **17,99** (04/08) |
| Tháng | AU | 7,99 → **12,99** (07/01) → **16,99** (12/05) → **18,99** (04/08) |
| Tháng | DE, FR | 5,99 → **8,99** (07/01) → **10,99** (12/05) |
| Tháng | VN | 55.000, chưa đổi |
| Tuần | US | 2,99 → **4,99** (07/01) → **6,99** (22/06) |
| Tuần | GB | 2,99 → **4,49** (07/01) → **6,49** (22/06) |
| Tuần | CA | 3,99 → **6,99** (07/01) → **9,99** (22/06) |
| Tuần | AU | 4,99 → **6,99** (07/01) → **9,99** (22/06) |
| Tuần | DE | 2,99 → **3,99** (07/01) → **5,99** (22/06) |
| Tuần | FR | 2,99 → **4,99** (07/01) → **6,99** (22/06) |
| Tuần | VN | 29.000 → **39.000** (22/06) |
| Năm | US | 27,99 → **39,99** (16/02/2026) |
| Năm | GB | 27,49 → **29,99** (02/04/2026) |
| Năm | CA | 29,99 → **41,99** (02/04) → **55,99** (03/06) |
| Năm | AU | 49,99 → **56,99** (02/04) |
| Năm | DE | 24,99 → **34,99** (02/04) |
| Năm | FR | 29,99 → **34,99** (02/04) |
| Năm | VN | 149.000 → **209.000** (02/04) → **299.000** (03/06) → **390.000** (04/08) |
| **Năm + offer** (`yearly_offer`) | US | 39,99 → **52,99** (**30/09/2026**, lần đổi mới nhất) |

- **Gói năm + offer:** chỉ US có lần đổi trong nhật ký; GB, CA, AU, DE, FR, VN chưa có lần đổi nào. Giá khách trả cho đơn mới ở US là giá ưu đãi giới thiệu, không nằm trong nhật ký: **27,99** (01/08–29/09/2026, 111 đơn theo báo cáo Apple). Backend ghi **1 đơn 36,99** lúc 00:07 UTC ngày 01/10 — suy ra giá ưu đãi chuyển từ 27,99 sang 36,99 cùng đợt đổi niêm yết lên 52,99. Mới có 1 đơn nên **chưa xác nhận**.
- **Biến thể US có ngày đổi (giá ban đầu → giá mới):** `base_artasy_sub_monthly` 8,99 → 9,99 (17/12/2025) → 12,99 (12/05/2026); `base_artasy_sub_weekly` 5,99 → 6,99 (22/06/2026); `artasy_sub_weekly_sale30` 4,99 → 6,99 (03/12/2025); `artasy_sub_yearly_sale30` 27,99 → 49,99 (03/12/2025).
- **Đối chiếu giá khách thực trả, đơn mới US iOS (báo cáo Apple 06/04–29/09/2026):** gói tháng 9,99 đến 11/05 rồi 12,99 từ 13/05; gói tuần 4,99 đến 11/05, 6,99 từ 22/06 đến 23/07 (44 đơn), sau 23/07 hầu như không còn đơn tuần mới; gói năm 39,99 suốt kỳ. Khớp ngày hiệu lực trong nhật ký.
- **Android (Play):** Google Play không có nhật ký lịch sử giá, chỉ có ảnh chụp giá hiện tại (25/09/2026). Suy từ giá thực trả: gói tháng US 12,99 từ 13/05 (trùng iOS); gói năm US 39,99 từ khoảng đầu tháng 4; gói tuần US vẫn 4,99 (iOS đã 6,99 từ 22/06); đơn tuần Android mới cuối cùng 13/07/2026.
- **Yếu tố gây nhiễu chưa loại / giới hạn:** nhật ký chỉ ghi giá niêm yết và ngày hiệu lực, không ghi giá ưu đãi giới thiệu; cột `preserved` trong file chưa giải thích được nên không dùng; thay đổi sau 02/10/2026 chưa có.
- **Đính chính 28/10/2026 (VN):** hai chỗ ở trên nói về VN (gói tháng "55.000, chưa đổi" và gói năm + offer "chưa có lần đổi nào") chỉ đúng với nhật ký giá kéo 02/10, không đúng với thực tế. Nhật ký thao tác `Finalized/pricing/_logs/vn_price_change_20260923.json` ghi App Store VN: gói tháng 130.000 xuống 55.000 và gói Yearly Offer 390.000 xuống 165.000, hiệu lực 24/09/2026 (Play 23/09), áp cho cả người đang đăng ký. Báo cáo bán hàng Apple khớp: gói tháng VN bán ở 130.000 đến 16/09 và ở 55.000 từ 25/09. File giá kéo 02/10 chỉ còn bản ghi giá hiện hành của hai gói này (55.000 và 165.000, không có ngày bắt đầu) nên không dùng nó để kết luận "chưa đổi".

---

## Vì sao giá phải nằm ở đây chứ không nằm trong skill

Giá đổi vài lần một năm, còn skill thì không nên phải sửa theo. Skill đọc file này lúc chạy; đổi giá là sửa một chỗ. Nếu thấy một con số giá nằm cứng trong `scripts/` hay `.claude/` thì đó là lỗi cần sửa, không phải quy ước.
