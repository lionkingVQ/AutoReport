# Thêm một sản phẩm vào repo

> **Cập nhật:** 21/08/2026 | **Đối tượng:** người thêm sản phẩm mới vào danh mục
> Repo này quản lý **một danh mục nhiều sản phẩm trong CÙNG một repo**. Thêm sản phẩm = **khai báo + một lệnh**, không sửa engine, không clone repo.
>
> *Mô hình cũ (mỗi sản phẩm một bản sao repo) đã bỏ ngày 21/08/2026. Lý do đổi: một bản engine cho N sản phẩm — sửa một skill là cả danh mục được hưởng, và mới đo được cannibalization giữa app anh em.*

---

## 0. Nguyên tắc một câu

> **Sửa dữ liệu khai báo, đừng sửa engine.** Nếu thấy mình đang sửa file trong `scripts/`, `.claude/`, `tools/` để thêm một sản phẩm — dừng lại: giá trị đó đáng lẽ phải nằm trong `config/` hoặc `products/<MÃ>/`.

Ba cổng canh việc này: `scripts/agnostic_guard.py` (hỏi ngay lúc ghi), `scripts/product_paths_lint.py` (kiểm tĩnh, không chạy script), `scripts/agnostic_census.py --baseline` (chặn lúc commit khi nợ tăng).

---

## 1. Bảy bước

### Bước 1 — Khai định danh + phân loại (10 phút)

**`config/projects.json`** — thêm một khối:

```jsonc
"XX": {
  "name": "Tên sản phẩm",
  "active": true,
  "tier": "core",                                  // core | incubating | maintain
  "taxonomy": { "language": "ko", "line": "test-prep" },   // BẮT BUỘC đủ chiều required
  "brand_tokens": ["tenthuonghieu"],               // cho cổng agnostic
  "domain_anchors": ["TOPIK", "tiếng Hàn"],        // neo lĩnh vực riêng; [] nếu không có
  "campaign_name_substrings": ["chuỗi nhận diện trong tên campaign"],
  "asc_app_id": "...", "asc_provider_token": "...",
  "play_package": "com.company.app", "play_dev_id": "...", "play_console_app_id": "...",
  "asa_adam_id": "...", "asa_org_id": "...",
  "google_ads_customer_id": "...",
  "web_domain": "example.com", "deeplink_host": "link.example.com",
  "markets": ["VN", "KR"]
}
```

**Ba luật cứng:**

1. **Mã không được trùng mã thị trường** trong `config/markets.json`. Mã nằm giữa gạch dưới trùng khuôn tên file theo thị trường (`..._XX_iOS_...`) nên cổng agnostic buộc phải bỏ qua chính mã đó. Tiền lệ: Hey Korea từng dùng `HK` — trùng Hong Kong — đã đổi thành `HKR`. Mã dài 2–4 ký tự đều được.
2. **`taxonomy` phải đủ chiều `required`** khai trong `config/taxonomy.json` (hiện: `language` + `line`). Thiếu → `registry`/`products_lint` báo lỗi, không đoán.
3. **Không copy-paste binding.** `asc_app_id`, `play_package`, `ga4_dataset`, `meta_ad_account`… phải là của chính sản phẩm này. Hai sản phẩm cùng một nguồn số = hai báo cáo ra số giống nhau mà không cảnh báo — `products_lint` kiểm V5 chặn đúng lỗi này.

**Kiểm:** `python scripts/registry.py && python scripts/products_lint.py`

### Bước 2 — Dựng thư mục làm việc (1 phút)

```
python scripts/product_init.py XX
```

Tạo `products/XX/{Raw Data,Audited,Reports,Finalized,knowledge-base,product-info}` + 7 thư mục con KB + README. Bộ giải đường dẫn **cố ý không tự tạo thư mục khi đọc** — im lặng tạo thư mục rỗng là cách nhanh nhất sinh ra "Data Gap giả".

### Bước 3 — Thị trường (10 phút, chỉ khi có thị trường mới)

**`config/markets.json`** — mỗi thị trường một khối (`code`, `tier`, `active`, `name_vi`, `name_en`, `locale`, `currency`, `asc_csv_name` = tên cột tiếng Pháp trong export App Store Connect, `powerbi_name`, `aliases`).

> ⚠️ Hai cái bẫy: `Other`/`Total` là **nhóm gộp** (`tier: "bucket"`), coi là thị trường thì mọi vòng lặp nhân đôi số **mà không crash**. Và **đổi thứ tự trong `views` = lệch cột/dòng mọi báo cáo so kỳ** — thêm vào cuối, đừng sắp xếp lại.

**Kiểm:** `python scripts/registry.py && node scripts/lib/registry.mjs` (hai bộ đọc phải khớp)

### Bước 4 — Kết nối nền tảng (30–60 phút)

| Nền tảng | Đa sản phẩm thế nào |
|---|---|
| **App Store Connect** | Tool MCP nhận `appId` per-request; khoá `individual` đã thấy cả danh mục. Khai `asc_app_id` là xong. |
| **Play Console** | Tool **ĐỌC** nhận `product` per-request (đã kiểm với app thứ hai). Tool **GHI** (đổi giá gói) khoá vào app trong `.mcp.json` — cần ghi cho app khác thì đổi env + restart. Khai `play_package`; nếu app thuộc **tài khoản nhà phát hành khác** thì khai thêm `gcs_bucket`. |
| **Meta / TikTok Ads** | MCP nhận `account` / `advertiser_id` per-request; khai `meta_ad_account` / `tiktok_advertiser_id`. |
| **Apple Search Ads** | Nhiều app cùng `asa_org_id`; script danh mục nhận `--apps`. |
| **GA4 / BigQuery** | Mỗi app một property → khai **`ga4_dataset` + `ga4_billing_project`** (+ `ga4_property_id`). Hai trường này là nguồn số VÀ nơi ghi hoá đơn truy vấn: dùng chung dataset thì sản phẩm mới đọc số của sản phẩm cũ mà không có cảnh báo nào. Chưa khai → script GA4 báo lỗi rõ, không chạy bằng dataset của ai khác. **Chi phí query tính theo byte quét** — mọi nhu cầu định kỳ phải khai trong `config/bq_query_registry.json` (đường dẫn output mang `products/{product}/…`). |
| **Power BI** | Khai `powerbi_project`. |

**Khai chìa/ID thành THẺ TRUY CẬP (làm ngay sau khi nối nền tảng, cùng lượt commit):** mọi chìa/ID riêng của sản phẩm khai ở `config/projects.json` — `asc_account`, `asa_credentials` (+ `asa_extra_credentials` khi sản phẩm chạy thêm ở tài khoản Apple Ads thứ hai — `asa_pull.py` gộp số vào cùng một file), `ga4_sa_key`, `gcs_bucket`, `google_ads_accounts`, `meta_ad_account` / `tiktok_advertiser_id` (chỉ khi tài khoản đó CHỈ của sản phẩm này), `singular_apps`, `admin_db_credentials`… Sản phẩm nằm trong tài khoản quảng cáo DÙNG CHUNG thì KHÔNG khai các trường duy nhất đó mà ghi vào `_note_<nguồn>`. Rồi chạy `python scripts/data_access.py --product XX` (xem ô nào còn `CHƯA NỐI`), `--write` để sinh `products/XX/product-info/data-access.md`, và `python scripts/data_access.py --check` (khai báo phải khớp file chìa: `orgId`, ID có trong token, đường dẫn). Có thẻ này thì Claude/Codex không phải dò từng chìa khi một lệnh pull lỗi.

**Kiểm:** `python setup.py --check` · `python scripts/mcp_smoke.py` · `python scripts/data_access.py --check`

### Bước 5 — Brand & thông tin sản phẩm (1–2 giờ)

Điền `products/XX/product-info/`: `brand-guideline.md`, `brand-tokens.json` (alias màu, mẫu tìm font, locale CJK, gói OCR theo locale, chữ chìm nền, bảng màu nền), `brand-assets/` (font + mascot thật), `kpi-targets-*.md`, `aso-screenshot-guideline.md`.

> Không khai `background_watermark_glyphs` → engine **TẮT** chữ chìm, **không mượn bộ của sản phẩm khác**. Font không tìm thấy → báo, không lặng lẽ đổi font.

**Kiểm:** `PROJECT_CODE=XX python scripts/aso-screenshot/resolve_brand_pack.py --out /tmp/brand.json` rồi mở xem màu/font.

### Bước 6 — Tri thức sản phẩm (1–2 ngày, làm dần)

Điền `products/XX/knowledge-base/`: `product/global.md`, `product/packages-pricing.md`, `strategy/markets.md`, `strategy/positioning-global.md` + `positioning-<market>.md`, `insights/global.md` (**mùa vụ** — phân biệt *tháng diễn ra sự kiện* và *tháng cao điểm nhu cầu*), `insights/competitors.md`, `data-notes/revenue-scope.md`, `data-notes/metric-definitions.md`.

Tri thức **dùng chung** (`knowledge-base/frameworks/`, `kol-database/` ở gốc repo) **không nhân bản** — sản phẩm mới hưởng ngay.

> Skill đọc các file này lúc chạy. Thiếu file thì skill **hỏi hoặc ghi caveat, không bịa** và **không mượn của sản phẩm khác**.

### Bước 7 — Tham số phân tích + hợp đồng so ngang (30 phút)

| File | Thêm gì cho sản phẩm mới |
|---|---|
| `config/paid_ads_engines.json` | Khối `XX`: đơn vị tiền + ngưỡng chi phí + bảng phân loại campaign |
| `config/keyword_taxonomy.json` | Khối `XX` — **chưa khai thì script DỪNG** kèm giải thích, không phân loại hết vào "Other" |
| `config/keyword_taxonomy.json` → `portfolio_categories.language_groups` | Thêm mã `XX` vào **đúng một** nhóm ngôn ngữ (`JA`/`ZH`/`KO`/`DE`/`MULTI`). Bảng này phải KHỚP `taxonomy.language` trong `config/projects.json` (`ja`→`JA`, `zh`→`ZH`, `ko`→`KO`, `de`→`DE`, `multi`→`MULTI`). **Chưa khai = sản phẩm biến mất khỏi mọi bảng nhóm ngôn ngữ của báo cáo danh mục UA, không cổng nào kêu** — báo cáo vẫn ra đẹp, chỉ thiếu một app |
| `config/keyword_taxonomy.json` → `portfolio_categories.team_groups` | Thêm mã `XX` vào **đúng một** nhóm đội ngũ. Khác `language_groups`: nhóm ngôn ngữ trả lời "thị trường tiếng nào", nhóm team trả lời "ai chịu trách nhiệm". Chưa khai → sản phẩm bị **BỎ** khỏi phép gộp theo team (không rơi vào "Team khác") — gán mặc định là gán số của người này cho người kia |
| `config/asa_portfolio.json` | Một dòng `"XX": "<regex tên thương hiệu>"` trong `owner_brand_aliases` (app trực tiếp chạy Apple Search Ads) **hoặc** `sibling_brand_aliases` (app cùng nhà, ngoài nhóm đang phân tích) — mỗi mã đúng một sổ. Chưa khai → truy vấn mang tên thương hiệu của `XX` không được nhận là brand nhà mình: `asa_category_sov.py` xếp nó vào truy vấn **chung/đối thủ**, sai NHÃN phân loại và cột brand của app (số chi tiêu/CPI không đổi) |
| `config/ga4_funnels.json` · `growth_config.json` · `user_quality_scorecard.json` | Khối `XX`: phễu, định nghĩa aha, thang chấm chất lượng user của app này. **Đã khai `ga4_dataset` mà thiếu ba khối này thì `products_lint` chặn (V8)** — nối nguồn nhưng không khai tham số là trạng thái ra-số-0-im-lặng |
| `config/campaign_kpi_map.json` · `dynamic-link-registry.json` · `campaign-workbook-registry.json` | Khối `XX` khi sản phẩm bắt đầu chạy campaign (KPI, sổ link đo lường, workbook vận hành) |
| `config/social-channels.json` | Tài khoản social được phép **đăng bài lên** |
| `config/projects.json` → `metrics_contract` | **`revenue_scope`, `cost_scope`, `order_definition`, `currency`, `kb_source`** của sản phẩm mới. Chưa khai → sản phẩm vẫn cuộn riêng nhưng **không được đặt cạnh sản phẩm khác trong cùng cột so sánh** (`products_lint` V9 chặn). `kb_source` trỏ file tri thức giải thích cùng nội dung, và file đó phải có dòng máy-đọc `revenue_scope=…` khớp — hai nguồn lệch nhau thì báo cáo một sản phẩm và bảng so ngang ra hai con số, cái nào cũng 'đúng' |
| `config/portfolio_metrics.json` | **KHÔNG khai gì theo sản phẩm** — chỉ danh mục chỉ số được so + ba điều kiện công bằng, dùng chung cả danh mục |

### Bước 8 — Đặt lại mốc đo (5 phút)

```
python scripts/data_registry_scan.py
python scripts/gen_skill_readme.py
python scripts/agnostic_census.py --update-baseline
python scripts/pointer_lint.py --update-baseline
```

---

## 2. Kiểm bản mới đã đủ chưa

```bash
python scripts/registry.py                      # định danh + thị trường
node scripts/lib/registry.mjs                   # bản Node phải khớp bản Python
python scripts/products_lint.py                 # khai báo danh mục (8 kiểm, gồm V8 nối-nguồn-thiếu-tham-số)
python scripts/product.py                       # bộ giải đường dẫn + so chéo Python↔Node
PROJECT_CODE=XX python scripts/product.py --show  # đường dẫn của sản phẩm mới
python scripts/product_init.py XX --check       # đủ thư mục
python scripts/product_readiness.py --product XX   # nối được gì, thiếu khai gì
python setup.py --check                         # môi trường + credentials
python scripts/mcp_smoke.py                     # từng kết nối nền tảng
python scripts/product_paths_lint.py            # không script nào gõ cứng đường dẫn
python scripts/agnostic_census.py --baseline    # mốc token (chỉ được giảm)
python scripts/golden_run.py --compare head     # 8 engine số liệu không đổi số
PROJECT_CODE=XX python scripts/bq_extract.py --dry-run --only <id>  # nguồn GA4 đúng sản phẩm
python scripts/pointer_lint.py                  # con trỏ gãy
python scripts/data_registry_scan.py --check    # bảng dữ liệu khớp đĩa
python scripts/data_manifest.py --verify        # sổ dữ liệu nặng khớp đĩa
python scripts/repo_consistency_guard.py --scan
```

**Tiêu chí "xong": thêm sản phẩm mà KHÔNG phải sửa một dòng nào trong `scripts/`, `.claude/`, `tools/`.** Nếu buộc phải sửa → đó là **thiếu sót của engine**, ghi lại và sửa engine để đọc từ khai báo, đừng sửa tại chỗ.

---

## 3. Chạy việc cho nhiều sản phẩm

```bash
# một lệnh, lần lượt từng sản phẩm (mỗi sản phẩm một tiến trình — cách ly tuyệt đối)
python scripts/for_each_product.py --products active -- python scripts/data_registry_scan.py

# chỉ một sản phẩm
PROJECT_CODE=XX python scripts/anomaly_scan.py --year 2026 --metric User_Organic
python scripts/asa_pull.py --campaign-daily --project XX --start ... --end ...

# cuộn số liệu cả danh mục
python scripts/portfolio_rollup.py --period 2026-05 --group language
```

**Mặc định: một lần fan-out = một sản phẩm.** So ngang nhiều sản phẩm là việc của tầng danh mục (`Portfolio/`), không nhồi vào fan-out cấp specialist — tổ hợp `sản phẩm × thị trường × nền tảng` nổ rất nhanh.

---

## 4. Thứ **không** cần đụng

`scripts/*.py` · `scripts/lib/` · `.claude/skills/*/SKILL.md` + `references/` · `.claude/agents/` · `.claude/workflows/` · `.claude/rules/` · `tools/*/src/` · `setup.py` · `build.py`

---

## 5. Đọc thêm

| Cần gì | Đọc file |
|---|---|
| Bản đồ toàn hệ thống | [`README.md`](../README.md) |
| Luật hành vi cho Claude | [`CLAUDE.md`](../CLAUDE.md) |
| Chốt sản phẩm đang xét, luật KHÔNG MƯỢN | [`.claude/skills/_shared/product-scope-protocol.md`](../.claude/skills/_shared/product-scope-protocol.md) |
| Phạm vi từng họ dữ liệu | [`config/data_scopes.json`](../config/data_scopes.json) |
| Dữ liệu/kết quả KHÔNG thuộc sản phẩm nào (scope=global) | [`Reports/README.md`](../Reports/README.md) · `config/data_scopes.json` → `global_output_dirs` |
| Hợp đồng so ngang danh mục | [`config/portfolio_metrics.json`](../config/portfolio_metrics.json) · [`Portfolio/README.md`](../Portfolio/README.md) |
| Kết nối nền tảng | [`tools/README.md`](../tools/README.md) · [`config/credentials-registry.md`](../config/credentials-registry.md) |
| Vì sao repo được dọn như hiện tại | [`product-agnostic-audit.md`](product-agnostic-audit.md) · [`plan-product-agnostic-migration.md`](plan-product-agnostic-migration.md) |
