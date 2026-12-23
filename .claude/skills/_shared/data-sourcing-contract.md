# Data Sourcing Contract — Handoff Analysis-Skill → Extractor

> Reference dùng chung cho mọi skill phân tích (leader/specialist) + fan-out agent khi cần data từ `Raw Data/`. Single source của cơ chế "Extractor là puller DUY NHẤT". `CLAUDE.md §Dữ liệu & chất lượng đầu ra` và các SKILL.md phân tích trỏ về file này thay vì lặp lại.

---

## 1. Nguyên tắc gốc (KHÔNG đổi)

- **CSV-first giữ nguyên trình tự:** đọc CSV `Raw Data/` TRƯỚC → chỉ khi CSV chưa phủ period/scope mới bù → bù xong **đọc LẠI từ CSV**. Refactor chỉ đổi *cơ chế bù*, KHÔNG đổi trình tự.
- **Extractor là puller DUY NHẤT.** Skill phân tích KHÔNG tự chạy script pull và KHÔNG tự gọi MCP live để **kéo data về `Raw Data/`**. Bù thiếu = **gọi skill `extractor`**.
  **Danh sách script pull: `config/pull_tools.json`** — nguồn duy nhất, đừng liệt kê lại ở đây. (Bản cũ của file này liệt kê tay 10 script và đã lệch: thiếu `meta_ads_pull` · `tiktok_ads_pull` · `powerbi_me_totals` · `play_gcs_pull` · `play_reviews_export` · `sensortower_pull`. Thêm puller mới = 1 dòng trong file config đó.) BQ/GA4 nằm ngoài danh sách vì đã có cổng riêng `bq_query_guard.py`.
- **Lớp 2 — hook `R4-extractor-before-pull`** (`config/policy_rules.json`, chạy qua `scripts/policy_guard.py`): lệnh chạy puller mà phiên chưa qua Extractor → **hỏi** (ask, không chặn cứng), tự cho qua `refresh_data.py` và lệnh `--check`/`--dry-run`. Đây là **backstop cho main loop** — chỗ duy nhất không câu chữ nào chặn được (sự cố 05/08/2026: main loop chạy thẳng `powerbi_pull.py`, mọi skill đều tuân luật, chỉ vòng điều phối thì không). **Đừng bỏ kỷ luật vì "đã có hook"** — hook chỉ thấy `Bash`/`PowerShell`. Ba vùng mù, đã đo chứ không phỏng đoán:

| Vùng mù | Có tạo được data sai chuẩn trong `Raw Data/` không? | Rủi ro thật |
|---|---|---|
| **MCP** (`play-console`, `app-store-connect`, `meta-ads`, `tiktok-ads`) | **KHÔNG** — quét `tools/`: không server nào ghi file vào `Raw Data/`; mọi tool data đều trả số cho model | **Đã thu hẹp 07/08/2026** — xem §7 |
| **Codex trong sandbox** | **CÓ** — Codex ghi file được, hook không thấy shell của nó | Đúng lớp lỗi "file sai chuẩn". Chốt ở nghiệm thu: Claude phải tự verify output Codex, không echo lại lời Codex (`AGENTS.md` §7.5) |
| **Nguồn không ai đo** | Có — R4 route vào Extractor nhưng không gate nào soi output | Đã bịt `sensortower` (07/08/2026); còn `drive_pull` — asset brand, không phải chuỗi ngày nên cổng độ tươi không áp được, chấp nhận và ghi ra đây |
- **Slice ≠ pull:** `filter_data.py` và `extract_bm_period.py` chỉ cắt/đọc CSV đã có trong `Raw Data/` → KHÔNG phải pull → skill phân tích vẫn tự chạy bình thường. Tương tự `ga4_event_counts.py` đọc cache đã land.

## 1b. Đường đi dữ liệu (một chiều, không nhánh tắt)

```
nguồn nền tảng ──(Extractor)──> products/<MÃ>/Raw Data/     [immutable]
                                        │
                                  scripts/ audit·filter·phân loại
                                        ▼
                                products/<MÃ>/Audited/
                                        │
                                  skill phân tích
                                        ▼
                                products/<MÃ>/Reports/       [đề xuất nằm TRONG report]
                                        │
                                        ├──> user chốt trong phiên ──> sản xuất tiếp
                                        └──> knowledge-base/actions/  [tracking]

so ngang nhiều sản phẩm: scripts/portfolio_rollup.py ──> Portfolio/data/ ──> Portfolio/Reports/
```

Không có nhánh tắt: không ghi thẳng vào `Audited/`, không phân tích trên file chưa land, không tạo file đề xuất riêng.

## 1c. Trước khi kết luận "không có dữ liệu" — tra ĐỦ BA chỗ

| Chỗ | Lệnh / đường dẫn | Bắt lỗi gì |
|---|---|---|
| Bảng dữ liệu thô của sản phẩm | `knowledge-base/data-notes/data-registry.md` (sinh bằng `python scripts/data_registry_scan.py`) | Kết luận thiếu cho thứ đang nằm sẵn trên đĩa |
| Sổ dữ liệu nặng ngoài git | `manifests/data-lake.jsonl` | Có trong sổ mà không có trên đĩa = **đã có dữ liệu, chỉ chưa kéo về** (`python scripts/data_sync.py --pull --apply`) |
| Bản đồ năng lực sản phẩm | `python scripts/product_readiness.py --product <MÃ>` | Nguồn chưa nối bao giờ, bị đọc thành "tụt về 0" |

Chưa tra đủ ba chỗ → **chưa được ghi** Data Gap / [PENDING] / "chưa có data".

## 2. Khi nào gọi Extractor

Sau bước coverage-check CSV: nếu `Raw Data/` chưa phủ đủ `{market, platform, metric, window}` mà phân tích cần.

**BẮT BUỘC gọi ở TẦNG ĐIỀU PHỐI — main loop của leader/specialist — TRƯỚC khi fan-out**, KHÔNG gọi giữa lúc phân tích. Lý do: agent fan-out (ví dụ `ua-aso-analyzer`, `growth-analyzer`, `per-growth-analyzer`, `per-monet-analyzer`, `ua-attribution-analyzer`) KHÔNG có quyền pull và KHÔNG AskUserQuestion được. Nếu để việc bù data rơi vào fan-out thì agent sẽ chạy trên CSV chưa đủ.

Điểm chèn theo skill:
- **leader-mkt:** Bước 0 (sau Data Scan, trước route xuống Dept Leaders).
- **ua-leader:** Bước 0.5 Input Readiness Gate (trước dispatch `ua-*-fanout.js`).
- **performance-leader:** Bước 0.5 Input Readiness Gate (trước dispatch `performance-specialist-fanout.js`).
- **ua-aso-specialist (Mode A):** §A.9.0 Data sourcing (trước §A.0 fan-out).

## 3. Input contract (skill phân tích truyền vào)

```
{
  sources,  // MỘT hoặc NHIỀU nguồn (busmetrics | aso_ios | aso_android | google_ads | asa |
            //   meta_ads | tiktok_ads | ga4 | drive | …; danh mục đầy đủ: config/extractor_sources.json).
            //   Cần nhiều nguồn → truyền HẾT trong MỘT lần gọi để Extractor fan-out SONG SONG;
            //   gọi mỗi nguồn một lần là kéo lần lượt (đã đo: ba sản phẩm 70 phút). `source` số ít vẫn nhận.
  scope,    // { market, platform, metric }  — độ phủ cần
  window    // { from, to }  hoặc period "YYYY-MM"/"YYYY-Qn"/"YYYY"
}
```

## 4. Hành vi Extractor

1. Đọc `Raw Data/` xem đã phủ tới đâu.
2. Pull **PHẦN THIẾU** tới **ngày mới nhất có thể** (source-priority + land/normalize + verify theo registry).
3. Nếu sau pull **vẫn chưa phủ hết `window`** (platform chưa cập nhật) → **AskUserQuestion: chờ data / phân tích phần đã có**. KHÔNG tự lùi window im lặng.
4. BQ/GA4 tốn tiền → tôn trọng `bq_query_guard` ask-first (real-run ở main loop, fan-out chỉ dry-run).

## 5. Output contract (coverage report trả về skill gọi)

```
{
  coverage,             // "đủ" | "thiếu N ngày cuối" | ...
  latest_date_available,// ngày mới nhất thực có sau pull
  gap_days,             // số ngày/phần window còn thiếu (0 nếu đủ) + lý do
  files_written,        // danh sách CSV mới đổ vào Raw Data/
  caveats               // ghi chú (partial month, reconcile delta, ...)
}
```

Skill gọi nhận report → **đọc lại từ CSV `Raw Data/`** (KHÔNG đọc trực tiếp output pull) → quyết định fan-out (đủ / partial theo lựa chọn user).

## 6. Ràng buộc fan-out agent (BẮT BUỘC)

- Fan-out agent **CHỈ đọc CSV** đã land. KHÔNG pull-to-`Raw Data/` (MCP/script), KHÔNG AskUserQuestion.
- Thiếu data cho scope → ghi `caveats: chưa có data cho [scope/period]`, đẩy cờ lên vòng điều phối. KHÔNG tự kéo. (Khuôn mẫu đúng: `.claude/agents/ua-paid-ads-analyzer.md`.)

## 7. Carve-out — nguồn live-snapshot KHÔNG thuộc Extractor (quyết định 17/07/2026)

Một số nguồn KHÔNG nằm trong 7 nguồn định kỳ và mang tính **live-snapshot** (không có semantics "window vượt CSV", chưa có puller land ra `Raw Data/`): **reviews, app-health (crash/ANR/rating), ASC subscription/sales report** (dùng cho iOS churn), và **bóc tách creative/social video-post** (`social_extract.py`, meta creative, tiktok-post-analysis), **metadata store listing công khai** (`fetch_itunes.py`, `fetch_playstore.py`, `compare_competitors.py`).

Quy tắc carve-out:
- Extractor **KHÔNG cầm** các nguồn này (chưa land ra CSV → KHÔNG được ghi "extractor land").
- Các read live-snapshot này xử lý ở **tầng điều phối (main loop)** — nơi có quyền gọi MCP + AskUserQuestion — rồi truyền kết quả/context cho fan-out. KHÔNG để fan-out tự pull-to-CSV.
- Đây là vùng để **mở rộng Extractor sau** (đưa reviews/app-health/ASC-subscription vào registry) — khi đó gỡ khỏi carve-out.

## 8. Enforcement: đã siết `tools:` cho nửa ĐÃ LAND (07/08/2026)

Trước đây enforce **chỉ bằng text**, còn frontmatter `tools:` của fan-out agent vẫn khai MCP để phục vụ carve-out §7. Hệ quả: agent giữ grant cho cả những nguồn **đã có sẵn CSV trên đĩa** — đọc lại số live trong khi file đã nằm đó, và số live đó không qua reconcile. Nay cắt grant cho đúng nửa đã land; giữ grant cho nửa carve-out kèm nghĩa vụ dán nhãn.

**Đã CẮT khỏi `tools:` (data đã land — phải đọc CSV):**

| MCP tool bị cắt | Cắt khỏi agent | CSV thay thế |
|---|---|---|
| `asc_get_analytics` | `ua-aso-analyzer` · `per-growth-analyzer` · `ua-attribution-analyzer` | `Raw Data/UA/ASO/App Store Connect/**` (91 file) |
| `play_get_store_traffic_cross` · `play_get_store_performance` · `play_get_installs_detail` · `play_get_keyword_installs` | `ua-aso-analyzer` · `per-growth-analyzer` · `ua-attribution-analyzer` | `Raw Data/UA/ASO/Play Console/**` (126 file) + `GCS/` |
| `play_get_reviews` | `per-growth-analyzer` · `research-scout` | `Raw Data/UA/ASO/Reviews/play_reviews_*.csv` |
| `meta_get_insights` | `ua-paid-ads-analyzer` · `ua-attribution-analyzer` | `paid_ads_{PROJECT}_fb_cleaned.csv` · `paid_ads_{PROJECT}_all_cleaned.csv` · `Meta/meta_{placement,engagement}_daily_*.csv` |

Hai agent (`ua-aso-analyzer`, `ua-attribution-analyzer`) vốn **đã ghi trong body** *"CHỈ đọc CSV — KHÔNG pull MCP"* — grant MCP của chúng là **đồ sót lại trái với chính lệnh của mình**; cắt xong thì `tools:` mới khớp prose.

**CÒN GIỮ (chưa có đường land — verify: `Raw Data/` không có file nào):** `play_get_crash_rate` · `play_get_anr_rate` · `play_get_ratings_detail` · `play_get_voided_purchases` · `asc_get_reviews` · `asc_get_review_stats` · `asc_get_sales_report` · `asc_list_subscriptions` · `meta_creative_performance` · `meta_ad_retention_curve`. Cộng metadata lookup vô hại: `play_get_app_info` · `asc_list_apps` · `meta_list_accounts`.

> **Nghĩa vụ khi dùng nhóm còn giữ:** ghi vào `caveats` → `số live chưa land: <chỉ số>, đọc lúc <ngày>, chưa có file trong Raw Data/ để đối chiếu`. Không dán nhãn = người đọc report tưởng số đã qua reconcile. Riêng **voided/refund: Google chỉ giữ 30 ngày** → không kéo là mất vĩnh viễn.

## 9. Enforcement: đã đóng vùng mù MCP ở vòng điều phối (25/08/2026)

§8 mới siết `tools:` của **fan-out agent**; vòng điều phối (main loop) vẫn giữ full grant và không cổng nào thấy — `R4-extractor-before-pull` chỉ soi `Bash|PowerShell`, nên gọi thẳng MCP là kéo được số live mà không ai chặn. Nay có `R6-extractor-before-mcp-pull` (`config/policy_rules.json` + matcher trong `.claude/settings.json`) hỏi lại khi phiên chưa qua Extractor, áp đúng nhóm **đã có đường land**: `asc_get_analytics` · `play_get_installs_detail` · `play_get_store_traffic_cross` · `play_get_store_performance` · `play_get_keyword_installs` · `play_get_reviews` · `meta_get_insights` · `tiktok_get_report`.

Nhóm carve-out §7 và tra cứu metadata (`play_get_app_info`, `asc_list_apps`, `meta_list_accounts`) **cố tình nằm ngoài** cổng — chặn chúng là chặn đúng thứ chưa có đường thay thế. Ca thử: `python scripts/policy_guard.py --selftest` (5 ca cho R6).

**Bước siết còn lại:** dựng đường land cho nhóm carve-out (ưu tiên `voided_purchases` vì mất vĩnh viễn, rồi `asc_get_reviews`/`review_stats` cho iOS, rồi app-health) → đưa vào `config/pull_tools.json` + `refresh_data.py` COVERAGE → cắt grant tương ứng. Khi đó §7 co lại và vùng mù MCP đóng hẳn.
