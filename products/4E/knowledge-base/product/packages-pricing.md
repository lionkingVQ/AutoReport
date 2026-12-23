# Product — Cơ cấu gói & bảng giá

> **Cập nhật:** — | **Nguồn:** `<nguồn giá chính thức của bạn — App Store Connect / Play Console / sổ kinh doanh>`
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
| `<tên gói>` | `<thời hạn>` | `<tính năng>` | |

## Hệ thống bậc giảm giá

| Bậc | Mức giảm | Điều kiện | Áp khi nào |
|---|---|---|---|
| `<tên bậc>` | `<%>` | `<điều kiện>` | |

## Bảng giá — `<MÃ THỊ TRƯỜNG>` (`<tiền tệ>`) | Cập nhật: `<dd/mm/yyyy>`

| Gói | Giá niêm yết | Giá sau giảm | Ghi chú |
|---|---|---|---|
| `<tên gói>` | | | |

*(nhân bảng trên cho mỗi thị trường đang hoạt động trong `config/markets.json`)*

---

## Vì sao giá phải nằm ở đây chứ không nằm trong skill

Giá đổi vài lần một năm, còn skill thì không nên phải sửa theo. Skill đọc file này lúc chạy; đổi giá là sửa một chỗ. Nếu thấy một con số giá nằm cứng trong `scripts/` hay `.claude/` thì đó là lỗi cần sửa, không phải quy ước.
