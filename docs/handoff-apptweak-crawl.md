# AppTweak — bộ công cụ kéo data qua phiên web

> **Loại:** Handoff
> **Cập nhật:** 14/08/2026 | **Nguồn:** bộ script do LuongTD thêm vào repo 14/08/2026 (README gốc của gói đã gộp vào file này khi land)
> Kéo dữ liệu AppTweak bằng **phiên đăng nhập trình duyệt** — không cần mua gói API của AppTweak.

---

## 1. Bộ này gồm những gì

| Thành phần | Vị trí trong repo | Là gì |
|---|---|---|
| Đăng nhập | [`scripts/apptweak_login.py`](../scripts/apptweak_login.py) | Đăng nhập 1 lần bằng trình duyệt rồi giữ phiên |
| Kéo data | [`scripts/apptweak_pull.py`](../scripts/apptweak_pull.py) | **107 nhóm data** (phủ 132/133 endpoint đã dò), xuất CSV |
| Bản đồ endpoint | [`docs/apptweak-endpoints.md`](apptweak-endpoints.md) | Toàn bộ 133 endpoint đã dò + ý nghĩa từng cái + thứ nào không lấy được và vì sao |
| Phiên + mật khẩu | `config/apptweak-{credentials,session}.json`, `config/.apptweak-{auth.json,state/}` | **Gitignored** — mỗi máy tự đăng nhập, không đi kèm repo |

Cùng mô hình với bộ Sensor Tower đã có (`scripts/sensortower_{login,pull}.py` + [`docs/sensortower-endpoints.md`](sensortower-endpoints.md)): script thì commit, phiên và mật khẩu thì giữ local.

## 2. Vì sao không dùng API chính thức

AppTweak có API công khai (`public-api.apptweak.com`) nhưng cần gói trả phí riêng — tài khoản không mua thêm gói đó thì token có tồn tại vẫn trả `403 NotEnoughCredits`. Bộ này đi đường khác: đăng nhập web như người dùng bình thường, rồi gọi chính các API mà giao diện AppTweak đang gọi (`app.apptweak.com/api/v3/...`).

## 3. Cần chuẩn bị

- Python 3.10+ và Playwright — **đã khai trong `requirements.txt`**, `python setup.py` tự cài cả thư viện lẫn Chromium, không cần gõ tay.
- **Một tài khoản AppTweak** có quyền ASO Intelligence (và Market Intelligence nếu cần nhóm thị trường). Repo không kèm tài khoản/mật khẩu.

## 4. Cách dùng

**Bước 1 — đăng nhập, chỉ làm 1 lần:**

```bash
python scripts/apptweak_login.py --login    # mở trình duyệt để tự đăng nhập
python scripts/apptweak_login.py --check    # kiểm phiên còn hạn (exit 0/1)
```

Cửa sổ trình duyệt mở ra → đăng nhập bằng tài khoản AppTweak → để nguyên, script tự nhận ra và lưu phiên. Phiên hết hạn thì chạy lại đúng lệnh `--login`.

**Bước 2 — xem có những nhóm data nào:**

```bash
python scripts/apptweak_pull.py --list      # 107 nhóm, chia theo App / Keyword / Market / Workspace…
```

**Bước 3 — kéo:**

```bash
# Lượt tải + doanh thu + thứ hạng, 2 app, 2 thị trường, tháng 7
python scripts/apptweak_pull.py --apps <app-id-ios>,<package-android> --countries jp,vn \
    --start 2026-07-01 --end 2026-07-31 --pull downloads,revenues,rankings

# Keyword: volume, độ khó, thứ hạng app trên keyword
python scripts/apptweak_pull.py --apps <package-android> --countries vn \
    --start 2026-07-01 --end 2026-07-31 --pull keywords --keywords "<kw1>,<kw2>"

# A/B test store + Custom Product Pages + In-App Events của đối thủ
python scripts/apptweak_pull.py --apps <app-id-đối-thủ> --countries jp \
    --start 2026-05-01 --end 2026-08-14 --pull experiments,cpps,app_events

# Tất cả các nhóm, lấy luôn danh sách app + thị trường từ workspace
python scripts/apptweak_pull.py --from-followed --pull all --start 2026-07-01 --end 2026-07-31
```

Kéo được cho **app của mình lẫn app đối thủ**, ở **mọi thị trường** — chỉ cần app ID (iOS = dãy số, Android = package name; định danh app của dự án đọc từ `config/projects.json`, đừng gõ cứng vào lệnh trong tài liệu).

## 5. Kết quả ra đâu

```
Raw Data/Market Metrics/<năm>/AppTweak/
├── at_<nhóm>_<app>_<thị-trường>_<từ-ngày>_<đến-ngày>.csv
└── _raw/          ← bản JSON gốc, phòng khi bảng CSV làm rơi trường lồng nhau
```

**Khác `Raw Data/UA/ASO/AppTweak/`** — thư mục đó chứa **export UI dán tay** (Total Keywords + Keyword Impact, xem README trong chính thư mục đó). Hai nguồn cùng tên AppTweak nhưng khác cách lấy, khác lược đồ cột: đừng trộn vào cùng một phân tích mà không đối chiếu trước.

## 6. Khi AppTweak đổi API

- Thiếu tham số nào → thêm bằng `--extra tên=giá-trị` (áp cho mọi nhóm), không phải sửa script.
- Endpoint chưa khai trong danh sách → gọi thẳng:

  ```bash
  python scripts/apptweak_pull.py --raw "ios/applications/<app-id>/metadata.json" \
      --param country=jp --param language=ja --param device=iphone
  ```

- Giao diện AppTweak đổi nhiều → dò lại theo cách ghi ở §5 của [`docs/apptweak-endpoints.md`](apptweak-endpoints.md).

## 7. Giới hạn đã biết

- **Bốn thứ không lấy được** (do gói, không phải do công cụ): nội dung review dạng text (Reviews Management), dữ liệu Search Ads, Creatives Explorer, xuất tự động. Chi tiết ở §4 của [`docs/apptweak-endpoints.md`](apptweak-endpoints.md).
- Chạy chậm là bình thường — mỗi lời gọi đi qua trình duyệt thật, có nghỉ giữa các lần gọi để không bị chặn.
- Tài khoản dùng để dò là **bản dùng thử Enterprise hết hạn 17/08/2026**; sau ngày đó quyền xem data phụ thuộc gói thật của mỗi tài khoản. Endpoint duy nhất chưa nối được là `ios/applications/{app}/top-taxonomy` (AppTweak đã gỡ route).
