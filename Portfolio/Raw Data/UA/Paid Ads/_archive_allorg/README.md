# Bản lưu ASA kéo CẢ TÀI KHOẢN TỔ CHỨC (trước khi tách theo sản phẩm)

Sáu file ở đây là các lượt kéo Apple Search Ads ở mức **tài khoản tổ chức**: một lượt kéo ra
campaign của nhiều sản phẩm cùng lúc. Chúng ra đời trước khi bộ kéo học cách lọc theo sản phẩm.

**Vì sao nằm ở `Portfolio/` chứ không ở `products/MA/`.** Trước 28/09/2026 chúng nằm trong
`products/MA/Raw Data/UA/Paid Ads/Cleaned/_archive_allorg/`, nhưng 79–87% số dòng trong đó là
của HA · TJ · TG · MJ · MT · HKR — không phải của Mazii. Một thư mục dữ liệu cả-danh-mục nằm
trong nhà một sản phẩm là cái bẫy đúng nghĩa: agent hay người mở thư mục đó ra sẽ đọc số của
sản phẩm khác mà tưởng là của Mazii (luật KHÔNG MƯỢN, `CLAUDE.md` §Phạm vi sản phẩm). Chỗ ở
mới khai trong [`config/data_scopes.json`](../../../../../config/data_scopes.json) →
`families.UA.overrides` → `"Paid Ads/_archive_allorg": "portfolio"`, nên
`raw_dir("UA", "Paid Ads", "_archive_allorg")` trỏ thẳng về đây và sổ Data Registry vẫn nhìn thấy.

**KHÔNG xoá được**, dù ba file đã có bản thay thế rộng hơn:
`asa_campaign_daily_usd_2024-01-01_2026-07-04.csv` là nguồn **duy nhất** còn giữ lát năm 2024
cho cả danh mục — không kéo lại được vì cửa sổ báo cáo của Apple không lùi xa tới đó.

**Đừng đọc trực tiếp để phân tích một sản phẩm.** Muốn số của một sản phẩm thì đọc file trong
`products/<MÃ>/Raw Data/UA/Paid Ads/Cleaned/` — đã lọc sẵn. Thư mục này chỉ dùng cho câu hỏi
cấp danh mục, và khi dùng thì phải tự lọc theo `adamId` (Apple khai app nào, dùng
`asa_adam_id` trong `config/projects.json` để tra mã sản phẩm), **không lọc theo tên campaign**
— tên do người đặt nên sai được.

Khác `ASA Portfolio/` bên cạnh: thư mục đó là các lượt kéo cấp danh mục **đang dùng**, có khai
rõ sản phẩm nào trong tên file. Thư mục này là **bản lưu lịch sử**, không có lượt kéo mới.
