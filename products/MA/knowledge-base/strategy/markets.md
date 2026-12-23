# Chiến lược — Danh sách thị trường & giai đoạn

> **Cập nhật:** 02/08/2026 | **Nguồn:** `config/markets.json` (nguồn máy đọc) + positioning per market
> File này là bản **người đọc**. Nguồn sự thật máy đọc là [`config/markets.json`](../../config/markets.json) — mọi script/skill lấy danh sách thị trường qua `scripts/registry.py` hoặc `scripts/lib/registry.mjs`, KHÔNG tự khai lại.

---

## Thị trường đang hoạt động

| Mã | Thị trường | Locale | Tiền tệ | Giai đoạn | Positioning |
|---|---|---|---|---|---|
| JP | Nhật Bản | ja | JPY | Mature | [positioning-jp.md](positioning-jp.md) |
| VN | Việt Nam | vi | VND | Mature | [positioning-vn.md](positioning-vn.md) |
| TW | Đài Loan | zh-TW | TWD | Growth | [positioning-tw.md](positioning-tw.md) |
| ID | Indonesia | id | IDR | Growth | [positioning-id.md](positioning-id.md) |
| US | Mỹ | en | USD | GTM | [positioning-us.md](positioning-us.md) |

**Giai đoạn** (Mature / Growth / GTM) quyết định benchmark áp cho thị trường đó — đọc chi tiết ở [positioning-global.md](positioning-global.md).

## Thị trường ứng viên (chưa hoạt động)

HK · TH · KR · MM · NP — đã khai trong `config/markets.json` với `active: false`. Bật một thị trường = đổi `active` thành `true` trong file đó; mọi script sẽ tự nhận vì đều đọc chung registry.

---

## Hai nhóm gộp — KHÔNG phải thị trường

| Mã | Nghĩa |
|---|---|
| `Other` | Gộp mọi thị trường ngoài nhóm chính |
| `Total` | Tổng tất cả |

Chúng nằm trong `config/markets.json` với `tier: "bucket"`. **Vòng lặp nào coi chúng là thị trường sẽ nhân đôi số mà không báo lỗi** — đây là lý do `registry.market_codes()` mặc định chỉ trả 5 thị trường thật; muốn có nhóm gộp phải hỏi rõ (`view="bm_period"` hoặc `include_buckets=True`).

---

## Vì sao mỗi nơi lại có thứ tự khác nhau

Trước 02/08/2026, 19 nơi trong repo tự khai danh sách thị trường với **3 thứ tự khác nhau** và **2 cách gộp khác nhau**. Đổi thứ tự sẽ làm lệch cột/dòng của mọi bảng so kỳ, nên registry giữ nguyên từng thứ tự cũ dưới dạng **view** thay vì ép về một mối:

| View | Thứ tự | Nơi dùng |
|---|---|---|
| `core` | JP, VN, TW, ID, US | mặc định |
| `bm_period` | + Other, Total | `extract_bm_period.py` |
| `bm_parse` | JP, VN, ID, TW, US, Other | `parse_busmetrics_v2.py` |
| `anomaly` | JP, TW, VN, ID, US | `anomaly_scan.py` |
| `brand_pack` | VN, JP, TW, ID, US | bộ nền ASO |
| `aso_keyword` | JP, ID, TW, VN | dashboard ASO (chỉ 4 thị trường có export keyword) |

Thêm thị trường mới = thêm 1 khối vào `config/markets.json` + thêm mã vào các view liên quan.
