# `config/` — Nơi khai báo mọi thứ riêng của dự án

> **Cập nhật:** 03/08/2026 | **Loại:** Reference
> Đây là **một trong bốn vùng** chứa thông tin riêng của sản phẩm (ba vùng còn lại: `knowledge-base/`, `references/product-info/`, `Raw Data/`). Engine trong `scripts/`, `.claude/skills/`, `tools/` **không biết tên sản phẩm nào** — chúng đọc từ đây lúc chạy.
> Thêm sản phẩm mới vào repo: [`docs/add-new-product.md`](../docs/add-new-product.md).

---

## 0. Hai nhóm file

| Nhóm | Là gì | Sửa khi nào |
|---|---|---|
| **Registry** (`.json` không phải credential) | Khai báo dự án, thị trường, tham số phân tích, luật cổng | Nhân bản dự án · thêm thị trường · đổi ngưỡng |
| **Credential** (`.json` service account, `.p8`, `.pem`, token) | Chìa khoá vào nền tảng | Đổi tài khoản · xoay key · nhân sự nghỉ |

## ⚠️ Chính sách bảo mật

- Credential trong `config/` **được commit** — quyết định có chủ đích: repo private nội bộ, để "pull về là chạy" không cần setup.
- **Tuyệt đối không** đẩy repo ra public / chia sẻ ngoài team. Lộ một file = lộ quyền Play Console + App Store + Google Workspace.
- Nhân sự nghỉ hoặc nghi lộ → **xoay key ngay** rồi cập nhật bảng §2.
- **Ngoại lệ không commit** (đã gitignore): `google-ads-credentials.json` (token tạo quảng cáo = tiêu tiền) · `gcal-personal-credentials.json` (OAuth cá nhân) · `teams-personal-credentials.json` (OAuth cá nhân) · `tiktok-dm-personal-credentials.json` (token hộp thư TikTok cá nhân) · `figma-token.local`.

---

## 1. Registry — khai báo dự án

### 1.1 Nền tảng (đổi đầu tiên khi nhân bản)

| File | Khai gì | Ai đọc |
|---|---|---|
| **`projects.json`** | Mã dự án, tên, chuỗi nhận diện campaign, **định danh app** (App Store / Play / ASA / Google Ads / GA4), domain, thị trường, phân loại danh mục, **hợp đồng chỉ số** (`metrics_contract` — định nghĩa doanh thu/chi phí/đơn/tiền tệ dùng khi so ngang). **Ngoại lệ brand token dùng chung** (từ 11/11/2026, lint V13): khi hai sản phẩm cùng tài khoản Apple Ads cố ý khai brand token trùng / lồng nhau, khai trong khối sản phẩm `"brand_token_shared_ok": ["<mã>"]` kèm `"_why_brand_token_shared_ok": "<lý do>"` (hoặc dạng `{"codes": [...], "_why": "..."}`); một bên khai là đủ cho cả cặp; thiếu lý do / trỏ mã chưa khai / trỏ chính mình = lỗi lint. Đây là quyết định thương hiệu của người, máy không tự thêm | `scripts/registry.py`, `scripts/lib/registry.mjs` → hơn 20 script + 2 MCP |
| **`markets.json`** | Thị trường: mã, tên, locale, tiền tệ, tên cột trong export từng nền tảng, alias — cùng **6 "view"** giữ đúng thứ tự cũ của từng nơi dùng | Như trên |

> **Hai cái bẫy trong `markets.json`:**
> `Other`/`Total` là **nhóm gộp** (`tier: "bucket"`), coi là thị trường sẽ nhân đôi số **mà không crash**. Và **đổi thứ tự trong một view = lệch cột mọi báo cáo so kỳ** — thêm thị trường thì thêm vào cuối.

### 1.2 Tham số phân tích

> **Khoá theo SẢN PHẨM (21/08/2026).** Bảy file dưới đây có hình thái `{ "_default": …, "<MÃ>": … }` và đọc qua `scripts/product.py::product_config(name, code)`. Thiếu khối của sản phẩm đang xét → **báo lỗi rõ**, KHÔNG mượn khối của sản phẩm khác: mượn thì bộ phân tích tra tên event/ngưỡng không tồn tại và trả **0** chứ không báo lỗi. `ga4_event_classes.json` là luật chung nên nằm ở `_default`.

| File | Khai gì |
|---|---|
| `paid_ads_engines.json` | Đơn vị tiền + ngưỡng chi phí từng kênh quảng cáo · bảng phân loại campaign · mốc lịch sử dữ liệu |
| `keyword_taxonomy.json` | Bộ luật phân loại keyword (Brand / nhóm chủ đề / từ loại bỏ). **Chưa khai cho dự án nào thì script dừng** kèm giải thích — không chạy tiếp rồi dồn hết vào "Khác" |
| `ga4_funnels.json` | Phễu GA4: id, `enabled`, `owner` (growth/monet), `role`, chuỗi event. Agent đọc lúc chạy, không liệt kê tên event trong prompt |
| `ga4_event_classes.json` | Phân loại event cho tính giữ chân |
| `growth_config.json` | Định nghĩa aha (event + ngưỡng), paywall mix, feature usage |
| `user_quality_scorecard.json` | Trọng số chấm chất lượng người dùng từ quảng cáo |
| `campaign_kpi_map.json` | Ánh xạ KPI campaign |
| `bq_query_registry.json` | Mọi truy vấn BigQuery định kỳ. **Query ngoài registry bị cổng chi phí hỏi lại** |
| `bq_query_registry.json` (nguồn GA4) | **Dự án tính tiền + dataset KHÔNG khai ở đây** — chúng là định danh nền tảng của từng sản phẩm, khai trong `projects.json` (`ga4_billing_project`, `ga4_dataset`). Đường dẫn output phải mang `products/{product}/…` |
| `product_capabilities.json` | Sản phẩm nối được nguồn nào, và **nối rồi thì phải khai thêm tham số nào**. `products_lint` kiểm V8: khai `ga4_dataset` mà thiếu khối trong `ga4_funnels`/`growth_config`/`user_quality_scorecard` → chặn |
| `sensortower-apps.json` | Danh sách app đối thủ theo dõi |

### 1.3 Vận hành & con người

| File | Khai gì |
|---|---|
| `social-channels.json` | Tài khoản mạng xã hội mà công cụ **được phép đăng bài lên**. Không có trong đây = từ chối đăng |
| `team-roster.md` | Nhân sự: handle, tên, vị trí, xưng hô |
| `report_recipients.json` | Người nhận + người gửi email báo cáo định kỳ theo sản phẩm (hiện: `4E.paywall_daily`) |
| `paywall_touchpoints.json` | Sự kiện GA4 của phễu paywall (`events`), cách đếm đơn (`orders`: có cộng đơn IAP vào tổng không, tên gọi, ghi chú riêng), đơn mua theo điểm chạm gốc (`entry_orders`), điểm chạm vào paywall theo sản phẩm (tham số nguồn `entry`, hoặc màn paywall + màn nội bộ cần loại + nhóm màn trước đó) và PIC (`owners`, theo nhóm việc marketing/product) của các việc nên làm, cho `scripts/email_report/paywall_daily.py` (hiện: `4E`, `AA`) |
| `event_tracking_sources.json` | Sheet event tracking theo sản phẩm (ID sheet, khoá đọc, regex event cần theo dõi) cho `scripts/event_tracking_check.py` (hiện: `4E`) |
| `team-calendars.json` | Lịch theo bộ phận |
| `uac_autopilot.json` | Chính sách chung UAC Autopilot (Google Ads App): ngưỡng luật, trần AUTO, lịch, chất lượng tuần. Khối sản phẩm chỉ được siết. Đổi = đổi mã policy — từ 14/11/2026 chỉ là mã kiểm toán: áp ở lượt kế của máy giữ khoá ngay khi commit có trong thư mục chạy (engine KHÔNG kiểm commit đã review — review + gộp `main` trước), sổ ghi `POLICY_UPDATE` + thư / báo cáo ngày tóm tắt khoá nới / siết; KHÔNG cần `KICHHOAT` (chỉ control + người duyệt cần) (`docs/uac-autopilot.md` §2.15). **Từ 11/11/2026 (SPEC v3, LuongTD)** thêm bốn khối trong `_default`, mỗi khoá có chiều siết ở `TIGHTEN_RULES`: `scale_v3` (ngân sách tự tăng theo bậc thang — điều kiện hết ngân sách chỉ đếm ngày sau lần đổi, bước +10% / +20%, thang ≤ +30% so mức thấp nhất 28 ngày, cổng tiền lệ CPI biên `marginal_cpi_max_x_kpi`, ngưỡng hoàn r_max kẹp `revert_rise_floor_pct`–`revert_rise_cap_pct`, cắt phần ngân sách không tiêu `trim_*`; khối `scale` cũ chỉ còn để không vỡ bản ghi đè) · `scale_v3_down` (giảm đối xứng −10% / −20%) · `structure` (đổi khung: công tắc `enabled`, trần `caps` camp / ad group / lệnh trạng thái, ngày chấm thực thể mới, thua sớm, tạo lại tối đa `regen_max_generations` thế hệ + khoá `regen_relock_days`, `overlap_pause_after_conversions`, `veto_minutes_create`) · `testing` (test key content: `max_share_month` 0,20, thời hạn 21–28 ngày, 7 ngày học, phanh, tiêu chí thắng / thua / volume / ăn chéo, `camp_min_budget_x_tcpa` 50, `require_media`, `max_open_per_cell` / `max_open_per_product`, `confirm_ttl_hours`). Trần cứng (xoá, 20% test, luỹ kế × 2,0, trần ô 1,5 ×, số thực thể tạo) là hằng số trong `scripts/google_ads_update.py`, không nằm ở đây. **Từ 15/11/2026:** `_default.approval.company_domains` (`["eupgroup.net"]`) = domain công ty của danh bạ người duyệt hợp nhất khi máy KHÔNG có `.secrets/uac-autopilot/approvers.json` (máy mới); khối sản phẩm chỉ được đặt bằng đúng giá trị này. **Từ 16/11/2026:** `_default.approval.nl` — trả lời thư bằng câu tự nhiên, BẬT mặc định (`enabled: false` tường minh mới tắt; `rules` luật tất định, `min_confidence` 0,8 cho LLM, `max_seconds_per_poll` 300, `max_chars`, `confirm_ttl_hours`) — cùng bộ khoá ở `asa_autopilot.json` (`docs/uac-autopilot.md` §2.9) |
| `brand_safety_lexicon.json` | Bộ từ brand safety dùng chung, đa ngôn ngữ (tôn giáo, LGBTQ+, hôn nhân, người lớn, lời hứa tuyệt đối, phần trăm / giảm giá viết bằng chữ) cho bộ kiểm chữ quảng cáo tất định của UAC Autopilot (`scripts/uac_autopilot/copy_gate.py`, máy tự thay chữ). Không theo sản phẩm (phần riêng: control `copy_policy` + `product_core.forbidden_terms`). Thiếu/hỏng → máy không ghi chữ. Đổi = đổi mã băm control của sản phẩm có camp bật chữ → `KICHHOAT` lại |
| `asa_autopilot.json` | Chính sách chung ASA Autopilot (Apple Search Ads): ngưỡng luật, dải `tuning`, cấu trúc camp/CPP, ngưỡng suy loại camp từ cấu trúc (`classification.structural`), domain công ty nhận lệnh thư (`global.company_domains` = `eupgroup.net`). Đổi = đổi mã policy — từ 14/11/2026 chỉ là mã kiểm toán: áp ở lượt kế của máy giữ khoá ngay khi commit có trong thư mục chạy (engine KHÔNG kiểm commit đã review — review + gộp `main` trước), sổ ghi `POLICY_UPDATE` + thư / báo cáo ngày tóm tắt khoá nới / siết; KHÔNG cần `KICHHOAT` (chỉ control + người duyệt cần) (`docs/asa-autopilot.md` §7d). **Từ 11/11/2026 (SPEC v3, LuongTD)** thêm: `rules.R5_scale.budget_*` (nhánh ngân sách R5 theo bậc thang, cùng lõi với UAC: `budget_hit_*`, `budget_step_small` / `budget_step_strong`, `budget_ladder_max`, `budget_cum28_auto_x` 1,5 / `budget_cum28_approve_x` 2,0, `budget_revert_rise_floor` / `_cap`, `budget_precedent_min_events`; cùng `brand_max_impr_share`, `allow_modes`, `quality_missing_max_step`; bí danh cũ `budget_capped_days`, `budget_step` vẫn đọc) · `structure.enabled`, `structure.template` (số hạt tối thiểu cho từng loại camp của khuôn 5 loại, `discovery_broad_max`, `competitor_auto_min_installs`) · `structure.split` (tách camp trộn) · `structure.cross_negative` (negative chéo, `unblock_after_days`) · `structure.dedupe` (một keyword Exact một chỗ) · `structure.audience.enabled` (S8, mặc định tắt) · `structure.regen_*` · khối `testing` (test key content; `asa_exact_only` khối sản phẩm không được tắt, `min_daily_x_kpi_cell`). Trần cứng là hằng số trong `scripts/asa_update.py`. **Từ 16/11/2026:** `_default.approval.nl` (câu trả lời tự nhiên, BẬT mặc định — như `uac_autopilot.json`; `docs/asa-autopilot.md` §15) |
| `product_core_seeds.json` | Hạt giống dựng nháp `product_core.json`, khai theo dòng sản phẩm × ngôn ngữ, không chứa mã sản phẩm (từ khoá/tính năng cốt lõi không bao giờ gỡ, cụm chữ bắt buộc giữ). Chỉ là gợi ý cho `scripts/product_core_draft.py`; bản chốt nằm ở `products/<MÃ>/product-info/ua-campaign-specs/product_core.json` |
| `content_theme_seeds.json` | (Từ 11/11/2026, SPEC v3) Hạt giống **key content** (`content_themes` của `product_core.json` v2): tên chủ đề, nhãn, dòng sản phẩm × ngôn ngữ đích, thuật ngữ theo ngôn ngữ chữ, `case_sensitive`, cùng quy ước suy khai báo cấu trúc camp. Không chứa mã sản phẩm. Chỉ đọc bởi `scripts/autopilot_structure_draft.py`; thuật ngữ chỉ vào bản nháp khi có bằng chứng trong dữ liệu của chính sản phẩm. Bản nháp luôn là DRAFT, không sửa control |
| `autopilot_core.json` | Cấu hình chung của hai autopilot: `runner` chỉ còn `secrets_root` + `schedule_tz` (nhiều máy 14/11/2026 — KHÔNG còn máy/tài khoản Windows cố định; khoá `host`/`user`/`worktree` cũ bị bỏ qua kèm cảnh báo) + khối `claims` (sổ khoá (network, sản phẩm) trên nhánh `autopilot-claims`: `remote`, `branch`, `lease_hours` 48, `heartbeat_hours` 6, `retries` 5 — khối sai = không máy nào nhận/giữ khoá; nhận / nhả khoá sản phẩm thật chỉ qua `install` / `uninstall` của engine, `claims.py` chỉ còn tự nhận / nhả khoá LOOP; yêu cầu dừng chuyển qua `stops/` bằng `claims.py stop`) + công tắc dừng chung `kill_switch` / `kill_networks` + khối `approval_people` (người duyệt TOÀN CỤC `super_approvers` — gộp vào bậc cao nhất của mọi sản phẩm: UAC T3, ASA owner — và người luôn được Cc mọi thư `always_cc`; chỉ handle, hiện LuongTD; vào mã policy (kiểm toán) của cả hai engine — `super_approvers` còn thuộc mã KHOÁ người duyệt nên đổi = về SHADOW tới `KICHHOAT`, đổi `always_cc` áp ngay; khối sai = mọi network dừng). `runner`, `claims`, công tắc dừng KHÔNG vào mã nào. Hướng dẫn cài trên máy mới: `docs/uac-autopilot.md` §2.17 · `docs/asa-autopilot.md` §7d |
| `autopilot_people.json` | Danh bạ email CHUNG của Autopilot (nhiều máy 14/11/2026): `{"directory": {"<handle>": "<email>" hoặc ["<email>", …]}}` — hợp nhất với danh bạ cục bộ `.secrets/<engine>/approvers.json` của từng máy (có thể không có); trùng handle thì GỘP email, không thay thế (15/11/2026 — LuongTD có 2 địa chỉ thì mọi máy Cc đủ 2). Danh bạ hợp nhất dùng cho CẢ xác minh người gửi lệnh qua thư LẪN mọi người nhận thư; địa chỉ ghi ở đây được nhận lệnh dù ngoài domain công ty (chỉ đúng địa chỉ đó, chữ ký thư vẫn kiểm). Bậc duyệt không lấy từ file này: người có trong danh bạ cục bộ theo bậc ở đó, người chỉ có ở đây theo bậc trong control (+ `super_approvers`). Thiếu email người `always_cc` → thư vẫn gửi, preflight + báo cáo ghi P1. Email ở đây quyết ai trả lời thư được tính là người duyệt → sửa phải review như sửa quyền. Không vào mã khoá kích hoạt. Đọc bởi `scripts/autopilot_core/people.py` |
| `chat_bot.json` | Cấu hình CHUNG của bot chat nội bộ (`scripts/chat_bot/`): User-Agent bắt buộc (cổng dịch vụ chặn mặc định của Python), thời gian poll, độ dài tối đa một tin. Phần riêng sản phẩm (lệnh `/weekly`, lịch, file KPI, sheet Social, nhóm nhận) ở `products/<MÃ>/product-info/chat-bot.json`; token ở `chat-bot-credentials.json` (gitignore). |
| `campaign-workbook-registry.json` | Workbook Google Sheet vận hành campaign: id + gid từng tab (Master Plan, KPI Tracking…) |

### 1.4 Cổng & tự kiểm (không đụng khi nhân bản)

| File | Khai gì |
|---|---|
| `agnostic_tokens.json` | Token riêng-sản-phẩm cần canh + định nghĩa 11 tầng dùng chung. **Đổi sản phẩm = sửa mỗi file này** thì cổng canh đúng sản phẩm mới |
| `agnostic_baseline.json` | Mốc chỉ-giảm — số chỉ được giảm |
| `pointer_lint.json` · `pointer_goldset.json` · `pointer_baseline.json` | Luật dò con trỏ gãy + 20 mẫu verify tay + mốc |
| `policy_rules.json` | Luật khai báo cho cổng chính sách |
| `hook_gates.json` | Ngưỡng cảnh báo hàng đợi commit dùng chung; công tắc cho cổng loại NHẮC: hiện hộp thoại hỏi (`ask`) hay im lặng và bơm lời nhắc vào context Claude (`auto_allow`). `keep_asking` giữ quyền hỏi cho cổng có hậu quả không đảo ngược (BigQuery tiêu tiền) |
| `repo_consistency_checks.json` | Các check chạy lúc commit + mức (`warn`/`block`) |
| `orchestration_graph.json` | Đồ thị điều phối: danh sách agent CÓ SẴN của Claude Code (không có file trong repo nên phải khai, thiếu là báo gãy oan), chỗ khai tay cạnh skill → skill, và allowlist nút được miễn kiểm |
| `report_lint.json` | Luật lint cấu trúc báo cáo; khối `analysis_gates` khai cụm cho cổng phân tích W18–W21 |
| `correction_capture.json` | Bảng cụm nhận diện lời chỉnh của Leader cho `scripts/correction_capture_hook.py` (lỗi lặp · sai · luật-sở-thích mới) |
| `terminology.json` | Từ vựng chuẩn: tên cột nguyên văn của nguồn, thuật ngữ giữ nguyên không dịch, và bảng bản-dịch-bị-cấm → tên phải dùng (cổng W16 của report_lint đọc bảng này) |
| `commit_message_policy.json` | Chuẩn message commit/push: types, ngưỡng dòng đầu/thân, danh sách message rỗng nghĩa, mức `block`/`warn` |
| `branch_policy.json` | Luật nhánh cho commit/push: nhánh được bảo vệ (`main`) và danh sách người duy trì được đẩy/gộp vào (`protected_branch_maintainers`), nhánh trạng thái máy `machine_state_branches` (`autopilot-claims` — chỉ nhận push tiến thẳng, không xoá, không commit gộp, chỉ đổi `claims/**` + `mirror/**` + `stops/**` với tên an toàn; hook không tự chuyển/gộp nhánh khi push nhắm nhánh này), nhánh tự do, chặn đẩy vào nhánh cá nhân của người khác, ngoại lệ tên nhánh. Nhánh cá nhân suy từ session identity (`scripts/session_identity.py`). Đọc bởi `scripts/personal_branch_guard.py` |
| `memory_policy.json` | Bảng "điều đáng nhớ → ghi ở đâu trong repo" khi chặn memory local, và `ignored_project_dirs` (thư mục dự án trong `~/.claude/projects/` đã xác nhận là của dự án khác nên cổng bỏ qua). Đọc bởi `scripts/memory_redirect_guard.py` |
| `secret_scan_policy.json` | Luật cổng bí mật ở tầng git: mẫu khoá CHẶN (khoá riêng PEM, token GitHub/Google/Meta/Slack/các hãng LLM…, JWT, Bearer dài; mỗi mẫu khai `anchors` để lọc nhanh) và mẫu NHẮC ("tên mật khẩu = giá trị", URL có user:mật-khẩu), tên file khoá riêng chặn theo tên (`key_file_names`), `skip_globs` (CSV, bundle đã dựng) loại hẳn khỏi phép quét còn `bulk_globs` (Raw Data, Audited) quét ở lượt hai, `allow_paths` cho file cố ý commit mà không nằm ở sổ khoá, dấu `secret-ok:` cho ví dụ cố ý, ngưỡng thời gian/dung lượng. Chìa chủ ý commit thì khai ở sổ khoá của `.gitignore` (khớp đường dẫn đầy đủ). Đọc bởi `scripts/secret_scan.py` |

### 1.6 Khai báo & cổng còn lại (bổ sung 22/09/2026)

Hai mươi hai file dưới đây đã chạy thật nhưng chưa từng có mặt trong mục lục này — trong đó có
ba file mà `CLAUDE.md` trực tiếp trỏ tới. Cổng `config-readme-drift` nay đối chiếu thư mục với
bảng này mỗi lượt commit, nên chỗ lệch sẽ tự lộ thay vì âm thầm lớn thêm.

| File | Khai gì |
|---|---|
| `repo_layout.json` | Bố cục repo: mục được phép ở GỐC repo và ở cấp đầu `products/<MÃ>/` + hai lớp được tự sửa. Đọc bởi `scripts/repo_layout_guard.py` (cổng commit/gộp + cổng Write). Thêm thư mục mới ở gốc = thêm một dòng kèm lý do |
| `data_scopes.json` | Phạm vi từng họ dữ liệu (`product`/`vertical`/`global`/`portfolio`) + cờ `migrated` từng vùng + `multi_product_scripts`. `CLAUDE.md` trỏ thẳng vào đây |
| `extractor_sources.json` | Danh mục nguồn của skill extractor (label, alias, handoff, mục registry, nhóm gộp, nguồn bị cấm / cần target) — một nguồn duy nhất cho `scripts/extractor_dispatch.py` |
| `pull_tools.json` | Danh sách puller — nguồn sự thật cho luật "chỉ Extractor được pull" (R4) + luật cổng `sequential_pull_guard` (khối `sequential_guard`) |
| `pull_redundancy.json` | Ngưỡng + miễn trừ cho cổng chặn kéo lại kỳ đã có đủ trên đĩa |
| `rule_coverage.json` | Sổ luật đã rời `CLAUDE.md` + trần kích thước file luôn-nạp và tầng rule |
| `portfolio_metrics.json` | Hợp đồng cột số cho báo cáo cấp danh mục |
| `product_data_scope_baseline.json` | Mốc file lây nhiễm đã ghi nhận (chỉ được co lại) |
| `data_lake.json` | Khai kho dữ liệu nặng để ngoài git: nhánh `managed`, backend, chính sách băm |
| `seasonal_calendar.json` | Lịch mùa vụ + kỳ thi theo thị trường — dữ kiện lịch cho Cổng 6 |
| `market_sources.json` | Toà soạn / RSS / nguồn tin theo từng thị trường (bộ market-trends) |
| `topic_taxonomy_universal.json` | Bộ luật phân loại chủ đề dùng chung mọi thị trường |
| `google_geo_targets.json` | Bảng mã vùng đầy đủ của Google (125+ mã) cho `--geo` |
| `asc-accounts.json` | Bảng nhiều "nhà" Apple cho MCP app-store-connect |
| `asa-api-credentials-4E.json` | Apple Ads của org riêng nhóm 4E/4U (xem §2) |
| `asa-api-credentials-AA.json` | Apple Ads của org riêng eUp_Art (Artasy) — chuyển sang tài khoản riêng 25/09/2026 |
| `asa-api-credentials-eUpGlobal.json` | Apple Ads của org 'eUp global' (8496940), quyền Read Only, tạo 12/11/2026 — khai ở `asa_extra_credentials` của HJ, TJ, MJ, MTK, MH (chạy cả hai org) |
| `asa_portfolio.json` | Nhãn brand nội bộ / đối thủ cho lượt kéo ASA cấp danh mục |
| `aso_listing.json` | Khai listing ASO theo sản phẩm × thị trường |
| `aso_keyword_grid_art.json` · `aso_keyword_grid_art_head49.json` | Lưới từ khoá ASO của một sản phẩm; bản `_head49` là lát rút gọn |
| `dynamic-link-registry.json` | Link đo lường theo sản phẩm |
| `marketing-report-registry.json` | Google Sheet báo cáo marketing theo sản phẩm (Sheet ID + tab) mà skill `em-thu-ky` điền số liệu BM theo kỳ (mục 8 của skill). Đọc qua `product_config`; thiếu khối của sản phẩm thì hỏi user một lần rồi ghi vào đây, không mượn khối của sản phẩm khác |
| `social-read-registry.json` · `social-competitor-registry.json` | Kênh social đọc được + registry đối thủ/hashtag |
| `gcal-oauth-client.json` | OAuth client DÙNG CHUNG cho lịch cá nhân (khoá riêng từng người thì không commit) |
| `sa-bigquery-AA.json` | Service account BigQuery/GA4 của một dự án GCP riêng (xem §2) |
| `sa-bigquery-migii.json` | Service account BigQuery/GA4 dùng chung cho một nhóm sản phẩm — sản phẩm nào dùng thì khai `ga4_sa_key` trong `config/projects.json` |

### 1.5 Sắp bỏ

`powerbi_projects.json` — **chỉ còn là lớp ghi đè tuỳ chọn** cho trường hợp tên hiện trên báo cáo Power BI khác tên sản phẩm. Bảng tên↔mã chuẩn lấy từ `projects.json` qua `registry.project_display_names()` (13 mã). Không có file này là bình thường, hai script kéo Business Metrics vẫn chạy. Trước 21/08/2026 nó là nguồn duy nhất (3 mã) và khi thiếu thì hai script rơi về một cặp tên-mã gõ cứng — sản phẩm thứ tư kéo BM sẽ mang nhãn + mã của sản phẩm đầu tiên mà không báo lỗi.

`powerbi_models.json` — **khai báo MODEL Power BI**: mỗi report trên Power BI là một model riêng, tên bảng đo và tên cột chiều khác nhau, và quan trọng nhất là HẠT của từng đo khác nhau. File này khai ba thứ cho từng report: chiều (ngày/nước/nền tảng) nằm ở bảng-cột nào · tên đo chung chiếu về bảng-cột nào · đo nào KHÔNG cắt được theo nền tảng (`grain`) và giá trị tổng-giả nào phải loại (`exclude_platform`). Thiếu khai `grain` là lớp lỗi tệ nhất của nguồn này: đo không cắt theo nền tảng sẽ lặp nguyên giá trị trên mọi dòng nền tảng, cộng lại là nhân số dòng — số vẫn ra, vẫn hợp lý, không cảnh báo nào. Report không khai gì thì rơi về hình dạng của model dùng chung, nên thêm một report cùng hình dạng chỉ tốn ba dòng. Sản phẩm trỏ tới report của mình bằng trường `powerbi_report` trong `projects.json`; không khai = dùng report chung của danh mục.

---

## 2. Credential — ai dùng cái gì

| File | Loại | Dùng cho | Trạng thái |
|---|---|---|---|
| `AuthKey_GU2LH86M24.p8` | Apple key (**team**, kèm issuerId) | nhà `apple-1` — `app-store-connect` MCP + script; đã kiểm đọc app MA và báo cáo analytics (27/10/2026) | ✅ đang dùng |
| `ApiKey_LTULVM22S0FQ.p8` | Apple key (individual) | nhà `apple-2` (MH, MTK, MJ… 22 app) | ✅ đang dùng từ 29/10/2026 |
| `AuthKey_R0PE1MN5CTT6.p8` · `ApiKey_S1QEQO8JZOJ2.p8` | Apple key (individual, cũ) | nhà `apple-1` / `apple-2` — Apple trả 401 (nghi bị thu hồi) | 🔴 hỏng, KHÔNG dùng |
| `svc-handy-platform.json` | Google service account | `play-console` MCP (Publisher + bucket) | ✅ đang dùng |
| `sa-workspace.json` | Google service account | `google-workspace` MCP (Sheets/Docs/Drive/Calendar) | ✅ đang dùng |
| `sa-bigquery.json` | Google service account | Script BigQuery / GA4 | ✅ đang dùng |
| `meta-credentials.json` | Access token (System User) | `meta-ads` MCP + script kéo số Meta | ✅ đang dùng |
| `tiktok-credentials.json` | Access token Marketing API | `tiktok-ads` MCP + script kéo số TikTok | ✅ đang dùng |
| `singular-credentials.json` | Reporting API key (chỉ đọc) | `scripts/singular_pull.py` — đo lường cài đặt (MMP) | ✅ đang dùng (17/10/2026) |
| `applovin-credentials.json` | Report Key (chỉ đọc) | `scripts/applovin_pull.py` — báo cáo quảng cáo AppLovin | ✅ đang dùng (17/10/2026) |
| `asa-api-credentials.json` + `asa-api-*.pem` | Cặp khoá Apple Search Ads | `scripts/asa_pull.py` | ✅ đang dùng |
| `powerbi-credentials.json` | Đăng nhập Power BI | `scripts/powerbi_pull.py` | ✅ đang dùng |
| `gcal-personal-credentials.json` | OAuth cá nhân | `gcal-personal` MCP | 🔒 không commit |
| `teams-personal-credentials.json` | OAuth cá nhân (device-code) | `teams` MCP | 🔒 không commit |
| `teams-oauth-client.json` | Client đăng nhập dùng chung (công khai, không secret) | `scripts/teams_oauth.py` | ✅ commit |
| `tiktok-dm-personal-credentials.json` | Token cá nhân của chủ tài khoản TikTok (refresh_token 1 năm) | `tiktok-dm` MCP | 🔒 không commit |
| `tiktok-dm-app.json` | Link cấp quyền + redirect URL của app TikTok (công khai, không secret) | `scripts/tiktok_dm_oauth.py` | ✅ commit |
| `google-ads-credentials.json` | Phần RIÊNG TỪNG MÁY của chìa Google Ads: `developer_token` (nhận nội bộ) + `refresh_token` (máy tự đăng nhập browser, quyền đọc/ghi của máy nào là của máy đó) | `scripts/google_ads_creds.py` → script Google Ads | 🔒 không commit |
| `google_ads_oauth_client.json` | Danh tính app OAuth Google Ads (`client_id`/`client_secret`) dùng chung — tự nó không đọc/ghi được tài khoản quảng cáo nào; ghép với file chìa local lúc chạy | `scripts/google_ads_creds.py` → `google_ads_oauth.py`, `google_ads_pull.py`, writer `google_ads_update.py` | ✅ commit |
| `sa-play-console.json` | Google service account | *Bản sao của `svc-handy-platform.json`* | ⚠️ trùng |
| `svc-mazii-mkt.json` | Google service account | Dự phòng Play/BigQuery | 🟡 chưa nối |
| `svc-mazii-community.json` | Google service account | Bot ghi Google Sheet nội dung cộng đồng | 🟡 ngoài MCP |
| `figma-token.local` | Token Figma | Tải component thiết kế | 🔒 không commit |

**Theo SẢN PHẨM (chìa/ID nào cho sản phẩm nào, nguồn nào chưa nối):** `python scripts/data_access.py --product <MÃ>` — thẻ truy cập ráp từ `projects.json` (ID/chìa riêng sản phẩm) + [`data_access.json`](data_access.json) (công thức từng nguồn), kèm bản chữ cố định `products/<MÃ>/product-info/data-access.md`. Bảng trên xếp theo CHÌA; thẻ xếp theo SẢN PHẨM — khi hai nơi lệch nhau, thẻ + `projects.json` thắng (cổng `data_access.py --check` đối chiếu khai báo với chính file chìa).

**Bảng chi tiết hơn** (Key ID, issuer, scope, trạng thái từng MCP): [`credentials-registry.md`](credentials-registry.md) — đó là file cổng tự kiểm đối chiếu với `.mcp.json`, thiếu server nào là báo lúc commit.

**Hướng dẫn lấy token từng nền tảng:** `meta-ads-token-setup-guide.md` · `tiktok-ads-token-setup-guide.md` · `asa-api-setup-HANDOFF.md` · `gcal-personal-setup-HANDOFF.md` · `teams-personal-setup-HANDOFF.md` · `tiktok-dm-setup-HANDOFF.md` · `google-ads-setup-HANDOFF.md`.

---

## 3. Xoay key

1. Tạo key mới trên console tương ứng.
2. **Ghi đè file cùng tên** trong `config/` — giữ tên để khỏi sửa `.mcp.json`.
3. Đổi tên file hoặc đổi tài khoản → sửa `env` trong `.mcp.json`.
4. Cập nhật bảng §2 + `credentials-registry.md`.
5. **Khởi động lại Claude Code.**

---

## 4. Thêm sản phẩm mới vào repo — làm theo thứ tự

1. `projects.json` — thêm khối dự án mới, đổi `default_project`.
2. `markets.json` — khai thị trường + cập nhật các view.
3. Thay credential (§2) + sửa `env` trong `.mcp.json`.
4. `paid_ads_engines.json` · `keyword_taxonomy.json` · `ga4_funnels.json` · `growth_config.json` — tham số phân tích.
5. `social-channels.json` · `team-roster.md` · `team-calendars.json` — vận hành.
6. `agnostic_tokens.json` — đổi danh sách token sang tên sản phẩm mới, rồi `python scripts/agnostic_census.py --update-baseline`.

**Kiểm:** `python scripts/registry.py && node scripts/lib/registry.mjs && python setup.py --check`

Chi tiết từng bước + ước lượng thời gian: [`docs/add-new-product.md`](../docs/add-new-product.md).

---

## 5. Thêm một file config mới

- Đặt `_doc` ở đầu file JSON nói **vì sao** file tồn tại (không chỉ nói nó chứa gì).
- Ghi thêm một dòng vào bảng §1 của file này.
- Nếu chứa giá trị riêng sản phẩm → thêm đường dẫn vào `exclude_globs` của `agnostic_tokens.json` (registry là vùng được phép chứa token, không tính vi phạm).
- Engine đọc file mới **phải báo lỗi rõ khi thiếu**, không được lặng lẽ dùng giá trị mặc định của sản phẩm hiện tại.
