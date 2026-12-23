# Chiến lược — Danh sách thị trường & giai đoạn

> **Cập nhật:** — | **Nguồn:** `config/markets.json` (nguồn máy đọc) + positioning per market
> File này là bản **người đọc**. Nguồn sự thật máy đọc là [`config/markets.json`](../../config/markets.json) — mọi script/skill lấy danh sách thị trường qua `scripts/registry.py` hoặc `scripts/lib/registry.mjs`, KHÔNG tự khai lại.

---

## Điền gì vào đây

Bảng dưới là **khung trống**. Điền sau khi đã khai thị trường trong [`config/markets.json`](../../config/markets.json) — mỗi dòng ở đây tương ứng một mục `active: true` trong file đó. Hai nơi lệch nhau là lỗi: file máy đọc thắng, sửa lại bản người đọc cho khớp.

## Thị trường đang hoạt động

| Mã | Thị trường | Locale | Tiền tệ | Giai đoạn | Positioning |
|---|---|---|---|---|---|
| `<MÃ>` | `<tên thị trường>` | `<locale>` | `<tiền tệ>` | `<Mature / Growth / GTM>` | [positioning-`<ma>`.md](positioning-global.md) |

**Giai đoạn** (Mature / Growth / GTM) quyết định benchmark áp cho thị trường đó — đọc chi tiết ở [positioning-global.md](positioning-global.md).

## Thị trường ứng viên (chưa hoạt động)

Khai trong `config/markets.json` với `active: false`. Bật một thị trường = đổi `active` thành `true` trong file đó; mọi script sẽ tự nhận vì đều đọc chung registry.

---

## Vì sao có hai nơi

`config/markets.json` là thứ máy đọc — script và skill lấy danh sách thị trường từ đó qua registry, nên thêm/bớt thị trường chỉ cần sửa một chỗ. File này là bản người đọc, dùng để tra nhanh khi làm việc và để giữ đường dẫn tới tài liệu định vị từng thị trường. Đừng nhúng cứng mã thị trường vào script — nếu thấy chỗ nào làm vậy thì đó là lỗi cần sửa, không phải quy ước.
