# Control Autopilot của 4English — nguồn từng con số

> **Trạng thái:** KPI tạm theo số hiện tại — LuongTD chốt 11/11/2026 ("lấy số liệu hiện tại làm KPI cho User, Spend, CPI"); LuongTD sẽ gửi KPI cập nhật.
> **Dựng ngày:** 11/11/2026 · **Yêu cầu bởi:** Leader MKT - LuongTD · **File máy đọc:** [`google_uac_control.json`](google_uac_control.json) (UAC) · [`asa_autopilot_control.json`](asa_autopilot_control.json) (ASA)
> **Cửa sổ số:** 28 ngày 14/10–10/11/2026. Ngày 11/11 chưa trọn nên loại.

| Mã | File (tính từ `products/4E/`) |
|---|---|
| **[CD]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_campaign_daily_4539568301_4E_2025-01-01_2026-11-11.csv` |
| **[ST]** | `Raw Data/UA/Paid Ads/Google Ads/google_ads_campaign_settings_4539568301_4E_2026-11-11.csv` |
| **[ASA]** | `Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_4E_*.csv` (khử trùng kỳ chồng, lọc adamId 1287426517) |

## 1. Google Ads (UAC) — tài khoản 4539568301, VND, múi giờ Asia/Saigon [ST]

| Ô | Camp | Chi 28 ngày (₫) | Conversion 28 ngày | KPI CPI (₫) | Chi/ngày | User/ngày |
|---|---|---:|---:|---:|---:|---:|
| `VN\|ios\|install` | 23087054828 `VN_4E_ngant_FO# IOS` | 33.622.347 | 2.833 | **11.868** | 1.200.798 | 101 |
| `VN\|android\|install` | 23093002927 `VN_4E_ngant_FO# andr` | 44.133.369 | 20.531 | **2.150** | 1.576.192 | 733 |

- **CPI** = chi ÷ cột `conversions` của Google (conversion chính của camp, tên camp ghi "FO" = first open). Chưa đối chiếu với install của MMP — không đặt cạnh CPI kênh khác.
- **Ngân sách tháng** = chi bình quân ngày × số ngày của tháng, làm tròn lên 100.000 ₫. **User tháng** = ngân sách ÷ KPI.

| Ô | 2026-11 | 2026-12 | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|---:|---:|
| iOS (₫) | 36.100.000 | 37.300.000 | 37.300.000 | 33.700.000 | 37.300.000 |
| Android (₫) | 47.300.000 | 48.900.000 | 48.900.000 | 44.200.000 | 48.900.000 |

- **Cài đặt hiện tại** [ST]: iOS ngân sách ngày 1.350.000 ₫, tCPA 11.515 ₫; Android ngân sách ngày 1.560.000 ₫, tCPA 2.868 ₫ (Android tCPA > 1,2 × KPI → máy chỉ được hạ tCPA).
- **iOS:** theo luật engine, ô iOS chỉ đề xuất, không tự chạy.

## 2. Apple Search Ads — org 19340890, USD, múi giờ Asia/Ho_Chi_Minh [ASA]

- Chi 28 ngày 3.237,79 USD, 8.262 installs → **KPI CPI 0,39 USD**; bình quân 115,64 USD và 295 user mỗi ngày.
- Ngân sách tháng (USD, làm tròn lên 10): 11/2026 3.470 · 12/2026 3.590 · 01/2027 3.590 · 02/2027 3.240 · 03/2027 3.590.
- Chìa hiện có của org 19340890 chỉ **Read Only** — ASA ghi thật cần chìa Read & Write của org này trên máy giữ khoá (ASA, 4E): `.secrets/asa-autopilot/asa-write-credentials-19340890.json`. `bot_user_ids` không còn bắt buộc (từ 14/11/2026 máy tự lấy userId của chìa qua `GET /me`).

## 3. Người duyệt và người nhận (LuongTD 11/11/2026)

| | UAC | ASA |
|---|---|---|
| Duyệt (toàn quyền 4E từ 16/11/2026) | T2 NinhLT · T3 LuongTD, PhuongTTT1, AnhDH | leader NinhLT · owner LuongTD, PhuongTTT1, AnhDH |
| Thư | To PhuongTTT1, AnhDH · Cc NinhLT, LuongTD | To PhuongTTT1, AnhDH · Cc NinhLT, LuongTD |

LuongTD duyệt mọi thứ và luôn được Cc mọi thư qua khối `approval_people` của `config/autopilot_core.json`. Email: `luongtd@`, `anhdh@`, `phuongttt1@`, `ninhlt@eupgroup.net` — khai ở danh bạ chung `config/autopilot_people.json` (LuongTD, PhuongTTT1, AnhDH — NinhLT chưa có) và/hoặc danh bạ người duyệt riêng của máy giữ khoá (danh bạ riêng của máy mà ghi bậc thấp hơn thì KẸP bậc của người đó xuống — sửa `.secrets/<engine>/approvers.json` hoặc bỏ tên họ khỏi file đó để bậc theo control); hai nguồn được gộp (`docs/uac-autopilot.md` §1.2). Hộp thư bot: hộp của máy giữ khoá, máy không chọn thì lùi về `marketing@eupgroup.net`.

## 4. Mở quyền ghi 14/11/2026 (nhiều máy, D7)

- **UAC** (`google_uac_control.json`): `mode` AUTO (sản phẩm + 2 camp); 2 ô bật `structure.allow_create` + `allow_test`; 2 camp thêm đòn `ad_group_status`, `ad_status`, `ad_group_create`, `campaign_clone`. KHÔNG thêm `text_assets`: camp chưa khai `text_languages`. Control chưa có `copy_policy` → máy không viết được chữ cho thực thể mới và yêu cầu `TEST` bị từ chối ngay, tới khi người khai (`docs/uac-autopilot.md` §2.14).
- **ASA** (`asa_autopilot_control.json`): thị trường VN mở `allow_create` / `allow_split` / `allow_cross_negative`, `allow_test` true.
- Đổi control = mã khoá control đổi → máy giữ khoá tự gửi thư 1/2 + 2/2 xin `KICHHOAT`; LuongTD xác nhận lần cuối qua thư. Máy chưa có chìa ghi vẫn chỉ báo cáo.

## 5. Còn thiếu để chạy thật (ngoài repo, làm trên máy sẽ chạy)

1. **Một máy Windows cài 4E** cho từng engine: `python scripts/uac_autopilot/run.py --product 4E install --yes --mailbox <nhãn> --handle <handle>` và `python scripts/asa_autopilot/run.py --product 4E install --yes …` — các bước ở `docs/uac-autopilot.md` §2.17 và `docs/asa-autopilot.md` §7d.
2. **Email người nhận / người duyệt** PhuongTTT1, AnhDH, NinhLT: thêm vào `config/autopilot_people.json` (dùng chung mọi máy; sửa file này phải review như sửa quyền) hoặc danh bạ người duyệt riêng của máy (`.secrets/uac-autopilot/approvers.json`, `.secrets/asa-autopilot/approvers.json`). Thiếu thì thư không tới họ và preflight báo.
3. **Hộp thư của máy:** `python scripts/gmail_oauth.py --account <nhãn>` trên chính máy đó; không chọn hộp riêng thì cần token hộp sản phẩm (`--account marketing`, đăng nhập marketing@eupgroup.net).
4. **UAC:** chìa ghi Google Ads có `bot_identity` (`python scripts/google_ads_oauth.py` trên máy đó). Không còn khối `activation` phải khai tay: máy giữ khoá tự gửi thư đề nghị `KICHHOAT` tới LuongTD khi mã khoá lệch (`docs/uac-autopilot.md` §2.15).
5. **ASA:** chìa Read & Write của org 19340890 (mục 2). Chưa có chìa thì máy chỉ báo cáo và giữ thư `KICHHOAT` (báo cáo ngày ghi `CHO_CHIA_GHI`).
6. **Cổng dữ liệu UAC:** GA4 chỉ thấy 2% conversion Google của camp iOS và 61% của camp Android. Từ 12/11/2026 (LuongTD: chất lượng user theo nguồn chỉ tính tương quan) tỉ lệ này chỉ để tham khảo; cổng chỉ trượt khi tỉ lệ tụt mạnh so với chính nó các tuần trước (tracking hỏng). Cổng bảng GA4 cần thêm một tuần cohort đủ ngày — máy giữ khoá tự kéo mỗi thứ Năm.
