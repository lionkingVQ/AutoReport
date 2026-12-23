# Resources — Hệ thống kênh owned Mazii

> **Cập nhật:** 30/09/2026 | **Nguồn:** AnhBTN (Campaign Holder) xác nhận trực tiếp 30/09/2026 + đối chiếu harvest social nội bộ (`Raw Data/Social Data/Graph Harvest/harvest_manifest.json`, chốt 10/08/2026)
> Danh bạ kênh mạng xã hội chính chủ (owned) của Mazii theo thị trường × nền tảng. Đọc khi cần link/tên kênh để lên kế hoạch đăng bài, đo hiệu suất, brief KOL/design, hoặc đối chiếu số liệu social.

---

## 1. Danh sách chốt (AnhBTN xác nhận 30/09/2026)

### Facebook

| Thị trường | Tên kênh | Link | Page ID |
|---|---|---|---|
| VN | **Mazii** (kênh chủ lực) | https://facebook.com/mazii.net | 450268778436163 |
| VN | **Mazii Việt Nam** | https://www.facebook.com/mazii.vn | 540729915800505 |
| TW | **Mazii辞書 – 日語學習詞典・日文翻譯・能力考JLPT** | https://www.facebook.com/MaziiTaiWan | 356142497574940 |

### Instagram

| Thị trường | Tên kênh | Link | IG ID |
|---|---|---|---|
| EN (global) | **@mazii.japanese** | https://instagram.com/mazii.japanese | 17841448406205631 |
| TW | **@mazii.tw** | https://instagram.com/mazii.tw | 17841464059382693 |
| ID | **@mazii.indonesia** | https://instagram.com/mazii.indonesia | — |

### TikTok

| Thị trường | Tên kênh | Link |
|---|---|---|
| EN (global) | **@mazii.japanese** | https://www.tiktok.com/@mazii.japanese |

---

## 2. Kênh còn dữ liệu lịch sử nhưng KHÔNG có trong danh sách chốt — cần AnhBTN xác minh

Ba kênh dưới đây có dữ liệu bài đăng thật trong repo (harvest Graph API 10/08/2026 hoặc file audit) nhưng không nằm trong danh sách AnhBTN gửi 30/09/2026. Chưa rõ là đã ngừng dùng, đổi tên, hay chỉ sót khi liệt kê. **Chưa gộp vào danh sách chốt cho tới khi được xác nhận.**

| Thị trường | Nền tảng | Tên/handle | Bằng chứng trong repo | Type · Confidence |
|---|---|---|---|---|
| ? | Facebook | **Learn Japanese with Maziiko** (Page ID 1331930533336016) | Cùng token business Meta của Mazii (page_token=yes); ĐANG hoạt động — 29 bài tháng 9/2026, 1 bài ngày 29/09/2026 | Observation · 🟡 Likely — page mới/sub-brand, cần AnhBTN xác nhận là kênh gì |
| EN | Facebook | **Mazii - Dictionary for learning Japanese** (Page ID 154714871067346) | 160 bài trong harvest (2025Q1–2026Q3); **0 bài trong toàn bộ 29/09–04/10/2026** | Observation · 🟡 Likely — **AnhBTN quyết định 05/10/2026: bỏ khỏi theo dõi hằng ngày** (xác nhận ngừng hoạt động) |
| VN | Instagram | **@mazii.vietnam** (IG ID 17841427881766149) | 19 bài trong harvest (2024Q3–2026Q3); **0 bài trong toàn bộ 29/09–04/10/2026** | Observation · 🟡 Likely — **AnhBTN quyết định 05/10/2026: bỏ khỏi theo dõi hằng ngày** (xác nhận ngừng hoạt động) |
| VN | TikTok | **@mazii.vietnam** | `audit_tiktok_mazii_vn.csv` + `MA_VN_TikTokPage_2025032026.csv` + nhiều report Social VN | Observation · 🟡 Likely (đã inactive giai đoạn 2025 theo report Tết minicamp) |

---

## 3. Ghi chú đo lường (giới hạn kỹ thuật khi lấy số post / reach)

- **Reach của Facebook Page** đã bị Meta gỡ khỏi Graph API → không lấy tự động được; phải lấy tay qua Power BI / Meta Business Suite. Số bài (post count) thì vẫn lấy được qua Graph API.
- **Reach của Instagram** (media của kênh owned) còn lấy được qua Graph API.
- **TikTok organic** (kênh owned) chưa có công cụ pull trong repo → số post/reach phải lấy tay hoặc scrape.
- Kênh **IG @mazii.indonesia** không nằm trong đợt harvest Graph API 10/08/2026 (data ID trước đó đến từ bản xuất Business Suite tay) → có thể token Graph hiện tại chưa có quyền; cần xác nhận khi pull.
