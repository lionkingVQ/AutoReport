# Input Contracts — Điều kiện input đủ để dispatch social-weekly-fanout

> Reference cho Social Leader khi chạy Pre-flight Gate (Mode 1) — single source of truth cho "input đủ là gì" trước khi gọi fan-out. Mục đích: đảm bảo lời hứa "scope đủ → sub-agent KHÔNG cần hỏi user". Gate verify từng required field; thiếu → fill bằng nguồn auto-resolve (KB / data scan) hoặc AskUserQuestion ở main loop. CHỈ dispatch khi contract pass.

---

## Cách dùng

```
Pre-flight Gate (chạy ở main loop, TRƯỚC khi gọi Workflow social-weekly-fanout):
1. Xác định danh sách kênh (platform × market) cần báo cáo
2. Lock taxonomy per kênh (KB brand/strategy nếu kênh quen; calibration nếu kênh mới)
3. Với mỗi required field: check theo thứ tự nguồn
   args → KB → data scan → nếu vẫn thiếu → AskUserQuestion
4. Field auto-resolve được thì tự điền; chỉ hỏi field thật sự thiếu
5. Đủ tất cả required → build `scope` object → dispatch workflow
6. Thiếu field bắt buộc không auto-resolve + user không cung cấp → KHÔNG dispatch, ghi blocker cụ thể
```

**Quy ước cột "Nguồn":** `args` (người gọi truyền) · `KB` (knowledge-base/) · `data scan` (glob Raw Data/Social Data/Audited/) · `ASK` (AskUserQuestion nếu 3 nguồn trên miss).

---

## Contract: scope tổng (social-weekly-fanout)

| Field | Bắt buộc | Nguồn auto-resolve | Ghi chú |
|-------|:--------:|--------------------|---------|
| `channels[]` | ✅ | args → data scan → ASK | Mỗi item: `{ channel, platform, market, audited_csv_path }` |
| `period` | ✅ | args → ASK | Tuần/tháng/range chính |
| `period_pop` | ✅ | tự tính từ period | Liền kỳ cùng độ dài (CLAUDE.md mandatory) |
| `period_yoy` | ✅ | tự tính từ period | Cùng kỳ năm trước (CLAUDE.md mandatory) |
| `audit_source` | ✅ | mặc định `external` | `external` (CSV đã audit, vd Codex) / `claude` (agent tự audit — cần browser MCP) / `manual` |
| `data_source` | ✅ | mặc định `csv` | `csv` (file CSV) / `sheet` (đọc trực tiếp Google Sheet → export Audited CSV về Raw Data/) |
| `analysis_context` | ✅ | KB → ASK 1 lượt | `{ objectives, ads_active, team_changes, known_events }` — thay các câu specialist vốn hỏi user |
| `visual_scan_authorized` | ⬜* | main loop pre-authorize | *Bắt buộc khi `audit_source = claude` + có kênh visual-first (IG/TikTok) |
| `kb_context` | ⬜ | KB strategy/product/insights | Brand voice, taxonomy, seasonal |
| `requested_by` | ✅ | session identity | `[Vị trí] - [Tên]` cho report headline |

## Contract per kênh (mỗi item trong `channels[]`)

| Field | Bắt buộc | Nguồn | Ghi chú |
|-------|:--------:|-------|---------|
| `platform` | ✅ | args → ASK | Facebook / Instagram / TikTok / ... |
| `market` | ✅ | args → ASK | VN / EN / TW / ID / ... → quyết folder report `Reports/Social/[Market]/` |
| `audited_csv_path` | ✅** | data scan → ASK | **Bắt buộc khi `data_source = csv`. Đã tag (external) / raw (claude). |
| `sheet` | ✅** | args → ASK | **Bắt buộc khi `data_source = sheet`: `{ spreadsheet_id, tab, range }`. Stage 1 đọc qua sheets_read → export Audited CSV → trả csv_path |
| `channel` | ⬜ | args | Tên page hiển thị (default: `platform market`) |

---

## Vì sao `analysis_context` bắt buộc

social-media-specialist Bước 1 vốn **hỏi user** context (mục tiêu page, ads boost, team change, event) trước khi phân tích. Nếu Social Leader cung cấp đủ `analysis_context` → specialist tự kết luận, không cần hỏi → đây là điều kiện then chốt để chạy parallel (giống `actions_log` của UA Leader). Thiếu → specialist vẫn chạy nhưng phải ghi caveat "chưa xác nhận [X]".

## Vì sao tách `audit_source`

Đây là điểm swap của pipeline: tầng Analyze KHÔNG quan tâm ai audit, miễn CSV đúng [`audited-csv-schema.md`](audited-csv-schema.md).
- `external` (default ban đầu): nhận CSV đã audit sẵn (hybrid — dùng ngay với Codex output). Stage 1 chỉ validate.
- `claude`: agent tự audit + tự validate. Cần tooling nhìn visual (browser MCP) cho IG/TikTok — bật sau khi test thắng.
- `manual`: chờ CSV người làm tay → stage 1 validate như external.

Đổi route = đổi 1 field `audit_source`, KHÔNG sửa stage Analyze / report.

## Vì sao tách `data_source`

Chiều độc lập với `audit_source` — quyết định data RAW/đã-tag đến từ đâu:
- `csv` (default): channel cung cấp `audited_csv_path`.
- `sheet`: channel cung cấp `sheet { spreadsheet_id, tab, range }`. Stage 1 đọc trực tiếp qua **google-workspace MCP** (`sheets_read`, service account — KHÔNG dùng Google Drive auth tay vì có thể vắng mặt khi chạy nền) → **luôn export Audited CSV** về `Raw Data/Social Data/Audited/` làm artifact chuẩn + đầu vào cho stage Analyze. **KHÔNG ghi tag ngược lên Sheet** (read-only, theo quyết định build).

Hai chiều kết hợp tự do: `sheet`+`external` (Sheet đã tag) / `sheet`+`claude` (Sheet raw → Claude audit, cần visual tooling cho IG/TikTok). Stage Analyze KHÔNG đổi dù `data_source` là gì — vì interface vẫn là Audited CSV đúng schema.

> **Lưu ý:** đọc từ Sheet KHÔNG giải quyết gap visual (Sheet chỉ có text+metric+URL). Nếu audit cần nhìn ảnh IG/TikTok → vẫn cần browser MCP, độc lập với chuyện CSV hay Sheet.

---

## Quy tắc fail-safe

- Field `✅` không auto-resolve được + user skip AskUserQuestion → **KHÔNG dispatch**. Ghi blocker: "Thiếu [field] từ [nguồn] — cần Sếp cung cấp".
- KHÔNG đoán bừa giá trị field bắt buộc (vi phạm no-input-bias).
- Workflow JS assert lại `channels` + `period` + per-channel fields (defense-in-depth) — nhưng Gate ở main loop là lớp chính (chỉ main loop hỏi user được).
- CSV không hợp lệ (HARD FAIL ở stage Audit-Ingest) → workflow trả `invalid_csv[]` với fix-list → Social Leader AskUserQuestion xin Sếp bổ sung/sửa rồi chạy lại kênh đó, hoặc bỏ kênh khỏi báo cáo lần này.
