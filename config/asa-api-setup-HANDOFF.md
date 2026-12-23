# ASA (Apple Search Ads) API — Handoff & Setup

> **Loại:** Handoff kỹ thuật — pipeline pull + phân tích Apple Ads (Apple Search Ads)
> **Cập nhật:** 01/07/2026 | **Người dựng:** Claude (UA / Paid Ads) — yêu cầu bởi Leader MKT - LuongTD
> **Trạng thái:** Kết nối + pull + phân tích JP đã chạy được. Quyền API = **read-only** (xem, không đổi bid).

---

## 0. Đọc nhanh (TL;DR)

- Đã kết nối **Apple Ads Campaign Management API v5** cho Mazii (org `173550`), pull được data keyword + impression-share.
- Script trung tâm: [`scripts/asa_pull.py`](../scripts/asa_pull.py). Creds: [`config/asa-api-credentials.json`](asa-api-credentials.json) + `config/asa-api-private-key.pem`.
- Đã ra 1 deliverable: [báo cáo tối ưu bid campaign JP Category](../Reports/UA/asa-jp-category-bid-optimization_2026-04-01_2026-06-29.md) + [file hành động per-keyword](../Reports/UA/asa-jp-category-bid-actions.csv).
- **Giới hạn quan trọng:** API đang ở quyền **API Account Read Only** → *không đổi bid/không tạo campaign qua API được*. Mọi hành động bid phải thực thi tay trong **UI Apple Ads** → giao **UA (TrungDT)**.
- **Zero-setup:** creds ASA **được commit** (read-only, không tiêu tiền — khác Google Ads). Team pull repo về + có Python là chạy được ngay, không cần xin key.

---

## 1. Phần này là gì (scope)

Một pipeline lấy dữ liệu quảng cáo Apple Search Ads về `Raw Data/` rồi phân tích tối ưu bid/chi tiêu. Gồm 3 lớp:

| Lớp | File | Vai trò |
|---|---|---|
| **Kết nối + pull** | `scripts/asa_pull.py` | Lấy token, kéo keyword report + impression-share, xuất CSV |
| **Credentials** | `config/asa-api-credentials.json`, `config/asa-api-private-key.pem`, `config/asa-api-public-key.pem` | Xác thực API (JWT ES256) |
| **Deliverable** | `Reports/UA/asa-jp-category-bid-optimization_*.md` + `asa-jp-category-bid-actions.csv` | Phân tích + bảng hành động bid |

Data thô đã kéo: `Raw Data/UA/Paid Ads/Cleaned/asa_api_keywords_2026-05-31_2026-06-29.csv` (keyword-level, JP).

---

## 2. Credentials & quyền truy cập

File `config/asa-api-credentials.json` (đã điền thật, được commit):

| Trường | Ý nghĩa |
|---|---|
| `clientId` / `teamId` | Định danh API client Apple cấp (Apple Ads → Account Settings → API) |
| `keyId` | ID của private key (khớp file `.pem`) |
| `orgId` | `173550` — org Mazii. Nếu trống, tự lấy bằng `--fetch-orgid` (gọi endpoint `/acls`) |
| `private_key_path` | Trỏ tới `config/asa-api-private-key.pem` (EC P-256) |

**Cơ chế auth** (script tự lo, không cần can thiệp): tạo client_secret dạng **JWT ES256** ký bằng private key (hết hạn 24h) → đổi lấy `access_token` ở `appleid.apple.com` (scope `searchadsorg`) → gọi API `api.searchads.apple.com/api/v5`. Token tự refresh trong mỗi lần chạy.

**Bảo mật:** đây là **API Account Read Only** — không đổi bid, không tạo/sửa campaign, không tiêu tiền. Vì vậy an toàn để commit vào repo (giống meta/tiktok read-only, khác Google Ads). Nếu lộ hoặc nhân sự nghỉ → **rotate key** trong Apple Ads → Account Settings → API, thay file `.pem` + `keyId`.

---

## 3. Dependencies

Đã khai trong `requirements.txt` (thêm cùng phần này):
- `PyJWT` — ký JWT ES256 cho client_secret
- `cryptography` — backend ký EC P-256 mà PyJWT cần
- `requests` — gọi HTTP (đã có sẵn từ trước)

Team pull về chạy `python setup.py` là tự cài đủ (đã theo chuẩn zero-setup).

---

## 4. Cách dùng `asa_pull.py`

```bash
# (0) Lần đầu / khi orgId trống — tự lấy orgId ghi vào config
python scripts/asa_pull.py --fetch-orgid

# (1) Pull keyword report theo THÁNG → mặc định ghi vào Raw Data/UA/Paid Ads/Cleaned/
python scripts/asa_pull.py --period 2026-05

# (2) Pull keyword report theo KHOẢNG NGÀY tùy chọn
python scripts/asa_pull.py --start 2026-05-31 --end 2026-06-29 --out scratch.csv

# (3) Đào sâu MỘT campaign (config + ad groups + keywords + report daily)
python scripts/asa_pull.py --campaign-deep 1552026758 --outdir <thư mục>

# (4) Impression Share report (async custom report — thị phần hiển thị theo search term)
python scripts/asa_pull.py --impression-share --country JP --granularity WEEKLY \
    --date-range LAST_4_WEEKS --out scratch_imprshare.csv
```

**Các cờ hữu ích:** `--adam-id` (mặc định app Mazii `6445801713`), `--country` (mặc định `JP`), `--granularity DAILY|WEEKLY`, `--date-range LAST_WEEK|LAST_2_WEEKS|LAST_4_WEEKS` (bắt buộc khi WEEKLY), `--polls` / `--poll-interval` (chờ Apple sinh custom report), `--config` (đổi đường dẫn creds).

**Output mặc định (production):** `Raw Data/UA/Paid Ads/Cleaned/asa_api_keywords_<period>.csv`, mỗi dòng = 1 ngày × campaign × ad group × keyword.

---

## 5. Deliverable hiện có (tóm tắt findings)

Báo cáo [`asa-jp-category-bid-optimization_2026-04-01_2026-06-29.md`](../Reports/UA/asa-jp-category-bid-optimization_2026-04-01_2026-06-29.md) — campaign **JP_MA Category** (ID `1552026758`, iOS Search Results, MANUAL_CPT, budget $100/ngày), kỳ 01/04→29/06/2026:

- **Chi tiêu chỉ dùng ~36% budget** (0/90 ngày chạm trần $100). CPI(tap) $0,96, **đang giảm ~18%**.
- **38% search term của Mazii gần như không hiển thị** (impression share ~0) dù nhu cầu search có thật → đang **thua đối thủ ở bid** (đấu giá giá-nhì, thắng theo bid × relevance), *không phải* hết cầu, *không phải* budget.
- **Khuyến nghị:** nâng bid từng bước ở keyword CPI tốt (+25–40%), giảm/pause keyword CPI cao & off-intent (`translate`, `翻译`, `日本語入力`, `japanese keyboard`). Mục tiêu: spend ~$36 → ~$55–70/ngày mà giữ/giảm CPI.
- Chi tiết hành động từng keyword: [`asa-jp-category-bid-actions.csv`](../Reports/UA/asa-jp-category-bid-actions.csv) (cột `bid_action`, `target_bid`, `rationale`).

---

## 6. Bàn giao hành động

- **Người thực thi bid:** **UA - TrungDT** — chạy các thay đổi bid trong **UI Apple Ads** (API read-only nên không tự đổi được). Bảng hành động: `asa-jp-category-bid-actions.csv`.
- **Cách theo dõi sau khi đổi bid:** pull lại impression-share sau 5–7 ngày (`--impression-share`) → nếu share/taps tăng = đang bị outbid (bid đúng hướng); không đổi = trần relevance (phải sửa metadata/CPP thay vì bid).

---

## 7. Giới hạn & gotcha đã biết

- **Read-only:** không đổi bid / không tạo campaign qua API. Muốn tự động đổi bid cần Apple nâng quyền lên **API Account Read & Write** (cấp trong Apple Ads → Account Settings → API). Chưa làm.
- **Impression-share là org-level** — gộp mọi campaign Mazii JP (brand/JLPT/category), không tách riêng từng campaign. Một term "đã bid" có thể được campaign khác phủ.
- **Custom report bất đồng bộ:** `--impression-share` tạo report rồi *poll* tới khi Apple sinh xong (mặc định 20 lần × 5s). Report chậm → tăng `--polls`.
- **Apple lọc term < 10 impression/ngày** khỏi impression-share → nhiều long-tail không xuất hiện.
- `searchPopularity` là thang 1–5; share trả về dạng khoảng decile (vd 0,0–0,1), không phải số chính xác.
- Script **không in** private key / full token ra log (an toàn khi paste output).

---

## 8. Việc còn lại (next steps)

- [ ] **Đặt lịch pull định kỳ** impression-share + keyword (vd hằng tuần) nếu muốn theo dõi liên tục — hiện chạy tay.
- [ ] Cân nhắc **nâng quyền API lên Read & Write** nếu muốn tự động hoá đổi bid (bỏ bước thực thi tay).
- [ ] Đổi tên báo cáo theo convention `Reports/UA/jp_ua_appstore_<date>_asa-bid-optimization_<period>.md` (hiện đặt tên rút gọn ở `Reports/UA/` — minor, chưa bắt buộc).
- [ ] Mở rộng sang market khác (hiện chỉ pull + phân tích JP).
