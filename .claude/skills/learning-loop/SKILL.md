---
name: learning-loop
description: >-
  Orchestrator GENERIC cho mọi vòng lặp tự cải thiện (eval-driven, bộ nhớ nén). Chạy BẤT KỲ
  loop context nào đã đăng ký trong registry — content/aso/social/paid-pacing, mỗi network/dept
  là một context (channel × stage) với verifier + playbook riêng. Thu thập số thật → chấm (verifier
  versioned, đã duyệt) → rút bài học vào playbook → đề xuất viết lại → đo lại ground truth → audit
  verifier. Product-agnostic. Kích hoạt khi user nói "chạy learning loop", "review content/loop
  <context>", "cập nhật playbook", hoặc tới kỳ.
  KHÔNG kích hoạt khi: cần phản biện một kết luận cụ thể (→ the-evil); cần phân tích hiệu suất một kỳ (→ leader-mkt / social-media-leader); cần viết lại nội dung (→ copywriter).

---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Learning Loop — orchestrator generic

Hiện thực của [Loop Engineering cho Marketing Hub](../../../references/training/loop-engineering-marketing-hub.md) + [kiến trúc framework](../../../references/training/loop-framework-architecture.md).
**1 skill duy nhất chạy mọi loop. Thêm network/dept KHÔNG tạo skill mới** — chỉ thêm context vào registry.

## Cấu trúc 3 tầng
- **Engine** (chung): `scripts/loops/core.py` (ledger/state/archive) + `context_registry.py` + `loop.py` (CLI).
- **Family** (domain): `family_content.py` (unit=text; lang/features/apply) · `family_research.py` (unit=claim nghiên cứu; rubric + calibration) · `family_change.py` (unit=MỘT thay đổi cấu hình quảng cáo; trước/sau + đối chứng). Sau: `family_aso.py`...
- **Verifier** (per context, versioned, DUYỆT riêng): `verifier_capture.py` (high-intent) · `verifier_tofu.py` (demand-gen) · `verifier_research.py` (research-v1, chờ duyệt) · `verifier_delta.py` (delta-v0, chờ duyệt).
- **Adapter** (per nguồn): `adapter_google_ads_content.py` (API) · `adapter_research.py` (file-based: claims_inbox + resolutions) · `adapter_google_ads_changes.py` (file-based: lịch sử thay đổi đã tách theo sản phẩm + số theo ngày) · `adapter_asa_changes.py` (file-based: nhật ký thay đổi Apple Search Ads + số ad group theo ngày). Sau: `adapter_meta_content.py`...
- **Context** = `channel × (new/retarget)`, mỗi cái có namespace riêng `knowledge-base/insights/loops/<id>/` + playbook `knowledge-base/frameworks/playbooks/<id>.md`.

## Nguyên tắc bất biến
- Chấm bằng **SỐ THẬT**, **KHÔNG dùng nhãn nền tảng**. Mỗi context có verifier phù hợp funnel (capture=cost/conv; TOFU=ThruPlay).
- **TÁCH playbook theo context** — không gộp Meta-TOFU với Google high-intent, không gộp new với retarget.
- Mỗi dòng là "tham gia tổ hợp hiển thị" → tương quan có hướng, cần đủ mẫu.
- Loop chỉ ĐỌC ads → khâu áp do người dán. Bán tự động.
- **Đổi verifier CONFIG = version mới → TRÌNH DUYỆT lại + audit lại.**

## Lệnh (CLI 1 cửa — `scripts/loops/loop.py`)

| Bước | Lệnh |
|---|---|
| Liệt kê context | `python scripts/loops/loop.py --list` |
| ① COLLECT+EVAL (tuần) | `loop.py --context <id> run` |
| ③ DISTILL | `loop.py --context <id> distill-prepare` → cập nhật playbook → `distill-finalize` |
| ④ APPLY | `loop.py --context <id> apply [--market .. --language ..]` → copywriter điền → người dán |
| ⑤ MEASURE | `loop.py --context <id> measure --applied <ngày>` |
| 🔍 AUDIT verifier | `loop.py --context <id> audit` |

Nhiều sản phẩm đang hoạt động → mọi lệnh phải kèm sản phẩm: `PROJECT_CODE=<MÃ> python scripts/loops/loop.py …` (hoặc `--product <MÃ>`); sổ + ledger nằm ở `products/<MÃ>/knowledge-base/insights/loops/`.

Context đang có:
- `content--google-uac--new` (family content, verifier capture-v1, đã duyệt, gate 🟢).
- `research--insight--all` (family research, verifier research-v1 **chờ duyệt**, gate 🟡). Unit = claim/dự đoán trong report; số thật = calibration (confidence vs outcome resolve). Nguồn = `claims_inbox.jsonl` (researcher emit). Chi tiết: `knowledge-base/insights/loops/research--insight--all/README.md`.
- `change--google-ads--all` (family change, verifier delta-v0 **chờ duyệt**, gate 🟡) — **MỖI SẢN PHẨM một context riêng**, không trộn số. Câu hỏi: "đổi X (ngân sách · CPA mục tiêu · creative · quốc gia/ngôn ngữ) thì kết quả cấp campaign sau đó ra sao?". Nguồn = bản xuất 'Báo cáo lịch sử thay đổi' đã tách theo sản phẩm (`python scripts/gads_change_history_ingest.py --src …`) + `google_ads_campaign_daily` cùng sản phẩm. Phương pháp: gộp các nấc liền nhau thành một ĐỢT → CPA/lượng chuyển đổi 14 ngày TRƯỚC vs 14 ngày SAU (chừa 1–3 ngày học) → bóc ĐỐI CHỨNG (campaign khác cùng thị trường/sản phẩm không đổi gì); campaign còn thay đổi chi tiêu/phạm vi khác trong khung → `CONFOUNDED`, không chấm. Ngưỡng WIN/CUT = max(sàn, nhiễu nền đo bằng ngày giả của chính sản phẩm). `audit` so tỉ lệ WIN/CUT của thay đổi thật với ngày giả; chưa tách khỏi nhiễu hoặc mẫu <20 → KHÔNG rút quy tắc. **Tương quan có hướng**: người chỉnh thường chỉnh SAU khi CPA xấu đi (hồi quy về trung bình). Loop chỉ đọc; đổi thật trên nền tảng là việc của người (đường ghi duy nhất: `scripts/google_ads_update.py`). Playbook nằm NGAY trong thư mục context của sản phẩm, tên `playbook.md` (khai `playbook_scope: product` trong sổ context) — chỉ tạo khi chạm ngưỡng nén 100 unit đã chấm bậc VÀ audit cho thấy tách được khỏi nhiễu. Tự kiểm bộ bóc chữ: `python scripts/loops/adapter_google_ads_changes.py --selftest`.
- `change--asa--all` (family change, CÙNG verifier delta-v0 **chờ duyệt**, gate 🟡) — **MỖI SẢN PHẨM một context riêng**. Câu hỏi: "đổi bid từ khoá · bid mặc định nhóm · CPA goal · ngân sách campaign · thêm từ khoá/phủ định thì CPI và lượt cài sau đó ra sao?". Nguồn = nhật ký thay đổi Apple Ads (`python scripts/asa_change_history_pull.py` — API Platform `/v1/change-history`, **Apple chỉ cho lùi 183 ngày** nên lịch sử chỉ bắt đầu từ lúc kéo đầu và phải kéo định kỳ) + `asa_adgroup_daily_usd_<MÃ>_*` (`scripts/asa_pull.py --adgroup-daily`). Khác loop Google Ads: unit đo ở cấp **ad group** (bid/CPA goal/thêm từ khoá) hoặc **campaign** (ngân sách); chỉ số = CPI (chi tiêu ÷ lượt cài, USD) và lượt cài/ngày; đối chứng ưu tiên cùng thị trường + cùng loại campaign; từ khoá thêm trong 3 ngày sau khi tạo nhóm = "dựng nhóm", không phải một tác động; dòng `''↔MANUAL_CPT` của chiến lược giá thầu là dấu vết chuyển trường dữ liệu của Apple, không tính là đổi chiến lược. Giới hạn đã biết: CPI cấp ad group rất ồn (nhiễu nền đo bằng ngày giả cao hơn Google Ads) và bid thường được chỉnh liên tiếp nên đa số unit `CONFOUNDED`; chưa đo CPT/thị phần hiển thị (bộ gác 14 ngày chạy tay `scripts/asa_bid_watch.py` vẫn là đường chính cho quyết định lùi bid). Tự kiểm: `python scripts/loops/adapter_asa_changes.py --selftest`.

## Quy trình
- **Tuần:** `run` → cập nhật ledger + aggregates, báo còn bao xa tới ngưỡng nén (100 unit chưa nén).
- **Chạm ngưỡng:** `distill-prepare` → Claude đọc batch + playbook → cập nhật playbook (xác nhận pattern lặp, thêm mới, **loại pattern bị data mới bác**), tự kiểm bài học yếu (không tự gọi The Evil) → `distill-finalize` (archive + đánh dấu distilled + bump cycle).
- **Áp:** `apply` ra worksheet (cắt + chỗ viết lại) → **gọi copywriter ở CONTEXT SẠCH (session/subagent mới)**, KHÔNG viết inline trong session phân tích (tránh neo vào pattern vừa đọc → content gần trùng). Copywriter chạy đủ quy trình (đọc playbook đúng context, viết 10+ → chọn, khai Emotional State, né clickbait) → người dán. ⚠️ kiểm dòng conv lớn bất thường (dominant-asset) trước khi cắt.
- **Đo:** sau ~2 tuần (chừa LEARNING), `measure` so trước–sau cấp campaign — verifier tối thượng.

## 🔍 AUDIT VERIFIER (người soi VERIFIER, không soi từng output)
`audit` xuất `verifier_health.md` của context: (1) **Discrimination** WIN rẻ hơn CUT trên trục tiền của verifier; (2) **leak** (bait lọt WIN, phải=0); (3) **red-team** từ-hứa-hẹn lọt WIN → soi tay; (4) **gold set** (người chấm tay, maintain định kỳ); (5) **calibration thật** chỉ đóng được qua `measure` sau khi áp. Verifier càng được audit-tin → người spot-check càng ít; mới/nghi → giữ người gác.

## Thêm mới (scale)
- **Network content (Meta/TikTok):** viết `adapter_meta_content.py` + đăng ký context (`content--meta--prospecting` verifier=tofu, `content--meta--retargeting` verifier=capture) vào `_registry.json` + duyệt verifier. KHÔNG đụng skill/engine.
- **Dept khác (ASO):** thêm `family_aso.py` + verifier + context. Chung engine + skill này.
- Mỗi context PHẢI khai governance: verifier (versioned+duyệt) · audit · measure · gate_level · hard_stop.

## File
- Engine/CLI: `scripts/loops/{core,context_registry,loop}.py` · family `family_{content,research,change}.py` · verifier `verifier_{capture,tofu,research,delta}.py` · adapter `adapter_{google_ads_content,research,google_ads_changes,asa_changes}.py`
- Dữ liệu context: `knowledge-base/insights/loops/<id>/{ledger.csv,loop_state.json,aggregates.json,gold_set.json,_archive/,verifier_health.md}`
- Playbook: `knowledge-base/frameworks/playbooks/<id>.md` (context khai `playbook_scope: product` thì ở thư mục context của sản phẩm) · Registry: `knowledge-base/insights/loops/_registry.json`
