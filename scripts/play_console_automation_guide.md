# Play Console UI-Export Automation — Hướng dẫn kỹ thuật

> **Mục đích:** Tài liệu này ghi lại các pattern, ID cố định, và bài học đã kiểm chứng
> cho scripts tự động hóa Play Console UI-export. Dành cho Claude và Codex khi maintain
> hoặc mở rộng tính năng.

---

## 1. Các ID cố định cần biết

| Biến | Giá trị | Nguồn | Ghi chú |
|------|---------|-------|---------|
| `DEVELOPER_ID` | `6250598781248816207` | URL Play Console sau khi chọn "Mastering Japanese" | ≠ GCS bucket ID |
| `GCS_BUCKET_ID` | `12831724581725512455` | GCS bucket trong MCP play-console | Dùng cho GCS, KHÔNG dùng trong URL |
| `PACKAGE_NAME` | `com.mazii.dictionary` | Play Console app listing | Dùng để chọn app sau khi vào developer account |
| `APP_ID` | Số, extract từ URL `/app/(\d+)` | Sau khi click vào app trong Play Console | Thay đổi theo môi trường — KHÔNG hardcode |

**Tại sao `DEVELOPER_ID` ≠ `GCS_BUCKET_ID`:** Play Console URL dùng internal developer ID;
GCS bucket ID là định danh storage riêng. Nhầm lẫn 2 giá trị này → Google trả 400/404.

---

## 2. Auth flow — Brave persistent profile

### Pattern đúng

```python
context = playwright.chromium.launch_persistent_context(
    user_data_dir=str(user_data_dir),      # .secrets/play_console_auto_profile/
    executable_path=str(brave_exe),
    headless=False,
    accept_downloads=True,
)
page = context.pages[0] if context.pages else context.new_page()
page.goto("https://play.google.com/console", wait_until="domcontentloaded")
```

### Kiểm tra đã auth (URL-only — không dùng DOM selector)

```python
def is_authenticated_console(page) -> bool:
    url = page.url
    if "play.google.com/console" not in url:
        return False
    if "accounts.google.com" in url or "ServiceLogin" in url:
        return False
    return True
```

**Lý do URL-only:** Play Console là Angular SPA nặng — DOM (header, nav, c-wiz) chưa render
kịp tại `domcontentloaded`. DOM check → false negative ngay cả khi đã auth xong.

### Quy trình operator login (1 lần)

```bash
# Bước 1: Mở Brave tay với profile automation
Start-Process "C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe" `
  --user-data-dir="D:\mazii-strategy\.secrets\play_console_auto_profile"

# Bước 2: Operator đăng nhập vào Play Console trong cửa sổ đó
# Bước 3: Đóng tất cả Brave processes trước khi chạy script
Stop-Process -Name "brave" -Force

# Bước 4: Chạy spike/collector
python scripts/play_console_spike.py
```

Nếu để Brave chạy song song → `TargetClosed` error vì Playwright không chiếm được profile.

---

## 3. Chọn developer account (chooser handling)

`marketing@eupgroup.net` có nhiều developer accounts — Play Console hiển thị trang chooser.
Chooser dùng `<button>` hoặc `<div>` **không phải** `<a href>` → không locate được bằng
`page.locator("a[href*='/developers/']")`.

### Pattern đúng

```python
# 1. Navigate đến console root
page.goto("https://play.google.com/console", wait_until="domcontentloaded", timeout=60_000)
page.wait_for_timeout(3_000)

# 2. Detect chooser: nếu URL không có /developers/ → đang ở chooser
if "/developers/" not in page.url:
    click_first_visible(page, ["Mastering Japanese"])
    page.wait_for_timeout(3_000)

# 3. Verify developer ID đúng
if DEVELOPER_ID not in page.url:
    raise PlaywrightError(f"Sai developer account, URL: {page.url}")
```

**Account cần chọn:** "Mastering Japanese" (không phải "Language Skills Studio" hay account khác).

### Capture APP_ID từ URL

```python
import re
deadline = time.monotonic() + 15
match = re.search(r"/app/(\d+)(?:/|$)", page.url)
while match is None and time.monotonic() < deadline:
    page.wait_for_timeout(250)
    match = re.search(r"/app/(\d+)(?:/|$)", page.url)
if match is None:
    raise PlaywrightTimeoutError(f"Không lấy được APP_ID từ URL: {page.url}")
app_id = match.group(1)
```

---

## 4. Navigate đến report page — Direct URL (ưu tiên sidebar click)

### Direct URL (ưu tiên)

```python
acquisition_url = (
    f"https://play.google.com/console/u/0/developers/"
    f"{DEVELOPER_ID}/app/{app_id}/acquisition/store-listing-performance"
)
page.goto(acquisition_url, wait_until="domcontentloaded", timeout=60_000)
page.wait_for_timeout(3_000)
```

**Tại sao direct URL tốt hơn sidebar click:** Angular SPA render lazy — sidebar links không
xuất hiện ngay hoặc intercepted bởi JS router. Direct URL bỏ qua JS routing client-side.

### URL pattern các report

| Report | Path sau `/app/{app_id}/` |
|--------|--------------------------|
| Acquisition / Store listing performance | `acquisition/store-listing-performance` |
| Acquisition / Conversion analysis | `acquisition/store-listing-performance` (tab khác, thường cùng page) |
| Reviews | `reviews/all-reviews` |
| Ratings | `android-vitals/rating` |
| Crashes | `android-vitals/crash` |
| ANR | `android-vitals/anr` |

### Sidebar fallback (khi direct URL fail)

```python
click_first_visible(page, ["Grow users", "Tăng người dùng", "User acquisition"])
click_first_visible(page, ["Store performance", "Hiệu suất cửa hàng"])
click_first_visible(page, ["Conversion analysis", "Phân tích lượt chuyển đổi"])
page.wait_for_timeout(3_000)
```

---

## 5. CSV export

```python
def export_csv(page) -> bytes | None:
    with page.expect_download(timeout=30_000) as download_info:
        click_first_visible(page, [
            "Export", "Xuất", "Download CSV", "Tải xuống CSV",
            "Download", "Tải xuống",
        ])
    download = download_info.value
    import io
    buf = io.BytesIO()
    download.save_as(buf)       # hoặc download.path() nếu cần đường dẫn file
    return buf.getvalue()
```

**Lưu ý:** `expect_download` phải wrap **trước** click action. Click sau context manager
→ download event bị miss.

---

## 6. Market filter và breakdown

```python
# Market filter
click_first_visible(page, ["Add filter", "Thêm bộ lọc", "Filter"])
click_first_visible(page, ["Country / region", "Country", "Quốc gia / khu vực"])
fill_first_visible(page, ["Search", "Tìm kiếm"], "Japan")
click_first_visible(page, ["Japan"])
click_first_visible(page, ["Apply", "Áp dụng", "Done"])

# Breakdown (traffic source)
click_first_visible(page, ["Break down by", "Breakdown", "Phân tích theo"])
click_first_visible(page, ["Traffic source", "Nguồn truy cập", "Acquisition channel"])
```

---

## 7. Helper functions chuẩn

### `click_first_visible`

```python
def click_first_visible(page, candidates: list[str], timeout_ms: int = 10_000) -> None:
    deadline = time.monotonic() + timeout_ms / 1000
    while time.monotonic() < deadline:
        for label in candidates:
            loc = page.get_by_text(label, exact=False).filter(has_not_text="disabled")
            try:
                if loc.first.is_visible(timeout=500):
                    loc.first.click(timeout=2_000)
                    return
            except Exception:
                pass
        page.wait_for_timeout(500)
    raise PlaywrightTimeoutError(f"Không tìm thấy element visible: {candidates}")
```

### `fill_first_visible`

```python
def fill_first_visible(page, candidates: list[str], value: str, timeout_ms: int = 10_000) -> None:
    deadline = time.monotonic() + timeout_ms / 1000
    while time.monotonic() < deadline:
        for label in candidates:
            loc = page.get_by_placeholder(label)
            try:
                if loc.first.is_visible(timeout=500):
                    loc.first.fill(value)
                    return
            except Exception:
                pass
        page.wait_for_timeout(500)
    raise PlaywrightTimeoutError(f"Không tìm thấy input visible: {candidates}")
```

---

## 8. Error handling pattern

```python
def guarded_action(name: str, fn, result: SpikeResult, fatal: bool = False) -> bool:
    try:
        fn()
        return True
    except Exception as exc:
        msg = f"{name}: {type(exc).__name__}: {exc}"
        result.errors.append(msg)
        if fatal:
            raise
        return False
```

**Rule:** Dùng `fatal=True` cho auth + app selection (không thể tiếp tục nếu fail).
Dùng `fatal=False` cho market filter, breakdown, export (non-blocking — ghi lỗi, tiếp tục).

---

## 9. Bảo mật

- `.secrets/` — TUYỆT ĐỐI không commit. `setup.py` có guard chặn commit file cookie/state.
- File state JSON chứa cookie SAPISID/HSID/SID = bí mật cấp chiếm-tài-khoản.
- Dùng tài khoản analyst non-Owner (`marketing@eupgroup.net`), tách khỏi account publish.
- KHÔNG log/print cookie, token, storage state.
- KHÔNG dùng endpoint-replay/batchexecute/jspb — vi phạm ToS "reverse engineer/circumvent".
- Brave profile automation nằm tách hoàn toàn khỏi profile "eUp" hằng ngày.

---

## 10. Maintenance checklist

- [ ] `DEVELOPER_ID` thay đổi? → cập nhật trong `play_console_spike.py` + `play_console_brave_session.py`
- [ ] Play Console thay đổi URL scheme report? → cập nhật bảng URL pattern mục 4
- [ ] Thêm market mới? → thêm vào list market filter
- [ ] Cookie expire? → chạy lại `python scripts/play_console_login.py` (operator login 1 lần)
- [ ] Sau Play Console UI update lớn: chạy spike để re-measure 6 unknowns

---

## 11. Files trong project

| File | Mô tả |
|------|-------|
| `scripts/play_console_login.py` | Operator login 1 lần — lưu Brave profile session |
| `scripts/play_console_brave_session.py` | Context manager Playwright với Brave profile |
| `scripts/play_console_spike.py` | Phase 0 spike — đo 6 unknowns |
| `scripts/play_console_uiexport_HANDOFF.md` | Context đầy đủ cho Phase 1 production collector |
| `scripts/play_console_automation_guide.md` | File này — hướng dẫn kỹ thuật |
