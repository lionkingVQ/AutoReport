# Handoff — Kéo data Sensor Tower cho phân tích đối thủ (13 nhóm chỉ số)

> **Cập nhật:** 31/07/2026 | **Nguồn:** phiên làm việc với Leader MKT - LuongTD, tự dò trên phiên `app.sensortower.com` đã đăng nhập
> **Trạng thái: ĐÃ BUILD + ĐÃ CHẠY THẬT.** Công cụ: `scripts/sensortower_pull.py`. Bản đồ endpoint kỹ thuật: [sensortower-endpoints.md](sensortower-endpoints.md).
> Đọc doc này nếu bạn cần **số của đối thủ** (doanh thu, download, DAU, retention, thời lượng dùng, keyword, creative quảng cáo, nguồn install) mà không có quyền vào dashboard nội bộ của họ.

---

## 1. Trước và sau

**Trước:** đối thủ chỉ có mấy con số rời — file `Raw Data/Market Metrics/*/Market Share/` export tay từ Sensor Tower (downloads + revenue, theo tháng, hay lỗi đếm hụt — xem [sensor-tower-reliability](../knowledge-base/methodology/sensor-tower-reliability.md)). Muốn biết đối thủ giữ user tốt không, user dùng bao lâu mỗi ngày, họ chạy creative gì, install đến từ organic hay paid → **không có đường lấy**.

**Sau:** một lệnh kéo được **13 nhóm chỉ số của bất kỳ app nào** (mình hoặc đối thủ), theo ngày, tách theo thị trường, đổ thẳng ra CSV trong `Raw Data/Market Metrics/{năm}/SensorTower/`.

Điểm đáng giá nhất: **những chỉ số vốn chỉ chủ app mới thấy** — retention, thời lượng dùng, số session/ngày, tỷ lệ install organic vs paid — giờ có bản ước lượng cho cả đối thủ. Đây là thứ cho phép trả lời "đối thủ hơn mình ở đâu" bằng số, thay vì bằng cảm nhận.

---

## 2. Cách chạy (3 câu lệnh hay dùng nhất)

```bash
# 1) Toàn bộ chỉ số, cho Mazii + tất cả đối thủ đã ghi trong knowledge-base, 2 thị trường
python scripts/sensortower_pull.py --from-kb --countries JP,VN \
    --start 2026-06-01 --end 2026-06-30 --pull all \
    --metrics core,usage --retention 1,7,30 --keywords "mazii,jlpt,học tiếng nhật"

# 2) Chỉ số cốt lõi + retention cho vài app cụ thể
python scripts/sensortower_pull.py --apps com.mazii.dictionary,933081417,com.mojitec.mojidict \
    --countries JP --start 2026-06-01 --end 2026-06-30 --pull metrics,retention

# 3) Tìm đối thủ mới trong một thị trường (top app theo download)
python scripts/sensortower_pull.py --countries JP --start 2026-06-01 --end 2026-06-30 \
    --pull topapps --category 6017 --limit 50
```

### Chọn app — không cần gõ id tay

| Cách | Khi nào dùng |
|---|---|
| `--from-kb` | **mặc định nên dùng.** Đọc bảng đối thủ trong [knowledge-base/vertical/competitors.md](../knowledge-base/vertical/competitors.md) + app của mình (package lấy từ `.mcp.json`), tự tra ra app id |
| `--names "Anki,Renshuu"` | app chưa có trong knowledge-base, chỉ biết tên |
| `--apps com.mazii.dictionary,933081417` | đã biết id (iOS = số, Android = package name) |

Id tra được cache ở `config/sensortower-apps.json` nên lần sau nhanh hơn. Nếu tên tra ra lệch với tên yêu cầu, script in `[?] TÊN LỆCH — kiểm tra lại` → **phải kiểm tra**, đừng dùng luôn. Ví dụ thật: "WaniKani" trên Sensor Tower chỉ có app của bên thứ ba *Tsurukame — For WaniKani* (WaniKani gốc là web), số của nó **không** đại diện cho WaniKani.

### Phiên đăng nhập

Script tự lấy phiên theo thứ tự: cookie đã lưu `config/sensortower-session.json` → profile Brave tên `eUp` → `config/.sensortower-state`.

- Bình thường: chạy được ngay, **không cần đóng Brave**.
- Khi cookie hết hạn (phiên hiện tại đến **29/08/2026**) script sẽ báo không mượn được phiên → **đóng hẳn Brave** rồi chạy lại kèm `--session-source brave`; nó tự lấy phiên từ Brave và lưu cookie mới cho các lần sau.
- Tài khoản Sensor Tower có **giới hạn số thiết bị**: đăng nhập mới từ máy khác có thể bị chặn (`too-many-devices`). Vì vậy cách dùng lại phiên trong Brave là đường chính, không phải đường tạm.
- File `config/sensortower-session.json` và `sensortower-credentials.json` **không commit** (đã gitignore). Người mới cần xin lại từ người đang giữ, hoặc tự đăng nhập Sensor Tower trong Brave rồi chạy `--session-source brave`.

---

## 3. 13 nhóm data — mỗi nhóm dùng để trả lời câu hỏi gì

Chọn bằng `--pull`, nhiều nhóm cách nhau bằng dấu phẩy, `all` = tất cả.

### 3.1 `metrics` — quy mô và tiền
`st_metrics_{granularity}_{kỳ}.csv`

| Cột | Nghĩa | Dùng để |
|---|---|---|
| `units` | Downloads | quy mô thu nạp; so tốc độ tăng với mình |
| `revenue` | Doanh thu store (net, đơn vị cent USD) | đối thủ kiếm được bao nhiêu ở thị trường nào |
| `rpd` | Doanh thu / download | chất lượng thu nạp: kéo user rẻ mà không ra tiền thì rpd thấp |
| `arpdau` | Doanh thu / DAU | mức khai thác trên mỗi user hoạt động |
| `dau` / `wau` / `mau` | Người dùng hoạt động | quy mô thật, khác hẳn "tổng download từ trước tới nay" |
| `time_spent` | Thời lượng dùng mỗi user mỗi ngày (**giây**) | mức độ dính app |
| `session_duration` | Thời lượng mỗi lần mở (**giây**) | dùng lâu hay tra nhanh rồi thoát |
| `session_count` | Số lần mở / user / ngày | tần suất quay lại trong ngày |
| `total_session_count`, `total_time_spent` | Tổng toàn app | quy mô tiêu thụ nội dung |

Preset: `--metrics core` (units, revenue, dau) · `usage` (bộ thời lượng + session) · `monetization` (revenue, rpd, arpdau) · `all`.

Lưu ý: `wau` chỉ chạy với `--granularity weekly`, `mau` chỉ với `monthly` (script tự bỏ metric không khớp).

### 3.2 `retention` — chất lượng sản phẩm
`st_retention_{kỳ}.csv` · chọn mốc bằng `--retention 1,7,30` (có tới D365)

Tỷ lệ user còn quay lại sau N ngày. **Đây là chỉ số phân biệt "app kéo được người" với "app giữ được người"** — retention cao hơn mình nghĩa là onboarding/aha moment của họ tốt hơn, không phải marketing của họ mạnh hơn.

Kỳ phải là kỳ **đã chốt** (không nằm trong tháng đang chạy), nếu không Sensor Tower trả rỗng.

### 3.3 `channels` — install đến từ đâu
`st_channels_{granularity}_{kỳ}.csv`

Tách theo ngày: `organic_browse` (dạo store), `organic_search` (tìm kiếm), `paid_search`, `paid`, `browser` — cả số tuyệt đối (`*_abs`) và tỷ lệ (`*_frac`).

Giá trị: biết **đối thủ sống bằng organic hay bằng tiền quảng cáo**. Một đối thủ tăng download 40% mà `paid_frac` nhảy từ 10% → 35% là đang đốt tiền mua tăng trưởng; tăng nhờ `organic_search` là họ vừa thắng về ASO.

### 3.4 `overlap` — giao thoa tệp user
`st_overlap_{kỳ}.csv`

`share_users_also_using` = bao nhiêu % user app A cũng dùng app B, kèm `likelihood_multiplier` và cột kỳ trước để thấy xu hướng. Dùng để biết user của mình đang dùng song song app nào (đối thủ thật sự tranh thời gian với mình), và ai đang tiến vào tệp của mình.

Chỉ nhận **kỳ tròn tháng** và không tính tháng đang chạy — script tự snap.

### 3.5 `installbase` — độ phủ trên thiết bị
`st_installbase_{kỳ}.csv`

`install_base` (số thiết bị đang cài), `install_penetration` (% thiết bị của thị trường), `usage_penetration`, `open_rate` (bao nhiêu % máy đã cài thực sự mở app). `open_rate` thấp = cài rồi để đó; đây là góc nhìn "app chết trong máy" mà download không cho thấy.

### 3.6 `keywords` — ASO
`st_keywords_{kỳ}.csv` · **bắt buộc** `--keywords "kw1,kw2"`

| Cột | Nghĩa |
|---|---|
| `rank`, `rank_previous`, `rank_delta` | vị trí của app với keyword đó, so kỳ trước |
| `traffic` | độ phổ biến của keyword (điểm ST) |
| `difficulty` | độ khó chen vào top |
| `opportunity` | điểm cơ hội (traffic cao + difficulty thấp) |
| `kw_downloads`, `kw_downloads_share` | ước lượng download đến từ keyword đó |
| `app_count` | số app đang cạnh tranh keyword |
| `top_ranking_app_ids` | 10 app đang xếp trên |
| `paid_search_state`, `top_bidder_app_ids`, `top_bidder_sov` | keyword đó có ai chạy Apple Search Ads, ai đang chiếm share of voice |

Chạy được cho app đối thủ → biết **họ xếp hạng ở keyword nào mình đang mất**, và ai đang bid keyword của mình.

### 3.7 `creatives` — quảng cáo đối thủ đang chạy
`st_creatives_{kỳ}.csv`

Từng nhóm creative: `network` (Facebook, Instagram, TikTok, Admob, Unity, Pangle…), `grouped_creative_first_seen_at` / `last_seen_at`, `grouped_creative_share`. Creative sống lâu (first→last seen dài) = đang hiệu quả với họ; creative mới xuất hiện đồng loạt = họ vừa đổi hướng thông điệp.

### 3.8 `impression` — mức chi quảng cáo tương đối
`st_impression_{kỳ}.csv` — `impression_share` theo ngày × nước, tính trên 24 network. Dùng để thấy ai đang tăng áp lực quảng cáo trong thị trường, và mình chiếm bao nhiêu phần.

### 3.9 `sdk` — bên trong app đối thủ
`st_sdk_{kỳ}.csv` — SDK họ nhúng + công ty + **ngày cài**. Cài SDK ad network mới = sắp/đang bật kiếm tiền quảng cáo. Cài SDK A/B testing hoặc attribution mới = đang nâng cấp cách đo. Đây là tín hiệu **sớm hơn** mọi chỉ số hiệu quả.

### 3.10 `ranks` — thứ hạng bảng xếp hạng
`st_ranks_{kỳ}.csv` — rank theo ngày, theo category × chart type, kèm cột `annotation` đánh dấu ngày có `update`. Nhiều tổ hợp category/chart trả rỗng là bình thường (app không lọt bảng đó).

### 3.11 `topapps` — tìm đối thủ mới
`st_topapps_{kỳ}.csv` — top app của một thị trường theo downloads/revenue, không cần biết trước tên. Dùng để phát hiện app mới nổi mà knowledge-base chưa ghi.

### 3.12 `updates` — timeline thay đổi listing
`st_update_changes_{kỳ}.csv` + JSON gốc trong `update_history/`

Mỗi dòng = một thay đổi có ngày: `version` (kèm release note), `name`, `description`, `icon`, `screenshot`, `price`, `category`, `top_in_app_purchase` (bảng gói + giá, iOS), `related_app` (danh sách app tương tự ST gán), `featured_user_feedback` (review nổi bật), `custom_product_pages`, `content_rating`, `file_size`…

Đây là **xương sống cho phân tích nhân quả**: ghép ngày đổi listing/giá/gói với đường DL–DAU–revenue–rank để xem thay đổi nào tạo ra chuyển động. Lưu ý dữ liệu trả về là **toàn bộ lịch sử** (Mazii Android VN có 1.215 ngày có thay đổi) — script cắt theo `--start/--end` khi ghi CSV, JSON giữ nguyên full.

### 3.13 `entities` — sổ tra id
`st_entities_*.csv` — app_id ↔ tên ↔ `unified_app_id` (khoá gộp iOS+Android của Sensor Tower). Cần khi đối chiếu các file với nhau.

---

## 4. Đọc số này cho đúng (3 điều bắt buộc biết)

1. **Toàn bộ là ước lượng của Sensor Tower, không phải số nội bộ.** Repo đã có bằng chứng file ST 2026 đếm hụt 3–5× so với Business Metrics thật ([sensor-tower-reliability](../knowledge-base/methodology/sensor-tower-reliability.md)). → Dùng để **so tương đối giữa các app trong cùng một kỳ, cùng một file**; không dùng làm số tuyệt đối, không ghép chung bảng với số BM nội bộ.
2. **Có sai số hệ thống theo app.** Với app của mình, luôn cross-check ST vs BM để biết hệ số lệch trước khi suy ra điều gì về đối thủ.
3. **Đơn vị:** `time_spent`, `session_duration` là **giây** (suy từ quan hệ `time_spent = session_count × session_duration`; chưa đối chiếu 1 lần với số hiển thị trên giao diện Sensor Tower để chốt cứng). `revenue` giả định cent USD net theo quy ước ST — cũng chưa đối chiếu.

---

## 5. Không lấy được (đã xác nhận, đừng dò lại)

| Nhóm | Bằng chứng |
|---|---|
| Demographics (tuổi / giới tính user) | `/api/audience/demographics/averages` → **401 Not authorized**; facet `age`, `gender` được nhận nhưng trả rỗng |
| Ad monetization (doanh thu + impression quảng cáo trong app) | trang trả màn hình bán gói, không gọi API; mọi facet `est_ad_*`, `ecpm` → 422 không tồn tại |
| Webstore revenue | trang trả màn hình bán gói |
| Persona overlap, Web insights overlap | 401 Not authorized |
| Market size / IQ explorer | chưa dò ra endpoint với tham số tối giản (chưa kết luận là không có quyền) |

---

## 6. Khi gặp lỗi

| Hiện tượng | Xử lý |
|---|---|
| `Không mượn được phiên Sensor Tower` | đóng hẳn Brave (kể cả process nền trong tray) → chạy lại với `--session-source brave` |
| `429 too many requests` | chờ vài phút. Script đã để 2s/lần gọi; chạy `--pull all` cho nhiều app × nhiều nước thì nên tách thành nhiều lần |
| `retention` ra rỗng | kỳ đang nằm trong tháng hiện tại → chọn kỳ đã chốt tháng |
| `overlap` ra rỗng | kỳ chưa tròn tháng hoặc là tháng đang chạy (script tự snap, nhưng nếu vẫn rỗng thì lùi thêm 1 tháng) |
| `keywords` ra rỗng | thiếu `--keywords`; hoặc keyword đó app không xếp hạng ở thị trường đã chọn |
| `creatives` ra rỗng | đối thủ không chạy ads ở nước/kỳ đã chọn — mở rộng `--countries` và kỳ |
| `ranks` ra rỗng | app không lọt bảng xếp hạng ở category đó; xem `st_ranks` của category khác |
| `[?] TÊN LỆCH` | app tra ra không phải app cần — dùng `--apps` với id chính xác |

---

## 7. File liên quan

- `scripts/sensortower_pull.py` — công cụ kéo (13 nhóm).
- `scripts/sensortower_login.py` — đăng nhập tạo phiên riêng (đường dự phòng).
- [docs/sensortower-endpoints.md](sensortower-endpoints.md) — bản đồ endpoint kỹ thuật: body JSON từng lời gọi, danh sách facet hợp lệ, bảng 31 module kèm trạng thái quyền. Đọc khi cần thêm chỉ số mới vào script.
- [knowledge-base/methodology/sensor-tower-reliability.md](../knowledge-base/methodology/sensor-tower-reliability.md) — mức đếm hụt của ST, bắt buộc đọc trước khi dùng số vào báo cáo.
- `config/sensortower-apps.json` — cache id app đã tra (commit được, không phải bí mật).
