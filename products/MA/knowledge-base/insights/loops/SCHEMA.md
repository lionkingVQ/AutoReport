# Content Learning Loop — Schema & Kiến trúc dữ liệu

> **Loại:** Data-notes | **Cập nhật:** 27/06/2026 | **Nguồn:** UA — Content Learning Loop (eval-driven, long-term memory)
> Định nghĩa schema sổ thô (episodic) + playbook (semantic) + cơ chế nén. Đọc trước khi đụng vào hệ thống learning-loop content.

---

## Nguyên tắc product-agnostic

Hệ thống KHÔNG nhúng tên sản phẩm/thị trường/theme nào vào code. Tất cả lấy lúc chạy:
- **Sản phẩm/thị trường** = tham số `--project` + tự parse từ tên campaign (country/project/platform).
- **Ngôn ngữ** = nhận diện từ CHÍNH câu chữ (Unicode script), KHÔNG suy từ thị trường. Vì 1 thị trường có thể đa ngôn ngữ (vd thị trường Nhật của dự án này phục vụ nhiều ngôn ngữ học viên).
- **Theme** = nổi lên từ data + ngữ cảnh `knowledge-base/`, KHÔNG phải danh sách cứng.
- Output (playbook) là của từng sản phẩm, nằm trong KB sản phẩm đó. Lõi (script + công thức) dùng chung mọi sản phẩm.

## Tầng dữ liệu

```
TẦNG NGUỒN (mỗi nền tảng 1 adapter)   →   TẦNG HỌC (dùng chung)
google_ads (v1)  ─┐
[meta — sau]      ├─►  ledger.csv (episodic)  ──đủ 100──►  playbook.md (semantic)
[aso — sau]       │         │                                     ▲
[social — sau]   ─┘    aggregates.json (số tổng sống mãi) ────────┘
                            │
                       _archive/ (dòng thô đã hấp thụ)
```

## ledger.csv — sổ thô (episodic), schema dùng chung mọi nguồn

| Cột | Ý nghĩa |
|---|---|
| `unit_id` | khoá đơn vị đánh giá = `source:asset_id:market:field_type` |
| `source` | `google_ads` \| `meta` \| `aso` \| `social` — **khoá scale** |
| `asset_id` | id gốc bên nguồn |
| `market` | thị trường (parse từ campaign) |
| `language` | ngôn ngữ NHẬN TỪ CÂU CHỮ (`ja/vi/en/zh/ko/th/...`) — KHÔNG suy từ market |
| `field_type` | `HEADLINE` \| `DESCRIPTION` (loại slot) |
| `text` | nội dung gốc |
| `theme` | theme gán ở tầng phân tích (nổi từ data) |
| `impr / clicks / conv / cost` | số thật cộng dồn trong kỳ |
| `ctr` | clicks/impr (%) |
| `cost_per_conv` | cost/conv (VND) — thước tiền |
| `cvr` | conv/clicks (%) |
| `ctr_pct / eff_pct / vol_pct` | thứ hạng phần trăm TRONG NHÓM peer (market×language×field_type) |
| `composite` | điểm tổng (ưu tiên tiền) |
| `tier` | `WIN` \| `MID` \| `CUT` \| `INSUFFICIENT` \| `SMALL_GROUP` |
| `clickbait` | cờ: CTR cao nhưng tiền tệ (kéo click sai người) |
| `features` | đặc điểm cấu trúc (has_number, length, is_question, has_cjk...) |
| `period` | kỳ data |
| `cycle` | chu kỳ nén nạp dòng này |
| `distilled` | đã hấp thụ vào playbook chưa (để dọn khi nén) |

## Cách chấm (EVAL)

- **Số thật, không dùng nhãn Google.** Nhãn bị loại vì kiểm chứng cho thấy nó bám CTR nhưng đi NGƯỢC hiệu quả tiền (xem `Reports/UA/`).
- **3 luật công bằng:** (1) ngưỡng tối thiểu mới chấm (mặc định impr≥500 & clicks≥30 & conv≥10); (2) so trong cùng nhóm `market×language×field_type`; (3) bẫy clickbait (CTR cao + tiền tệ → loại).
- **Trọng số mặc định (ưu tiên tiền):** `cost_per_conv 50% · CTR 30% · lượng conv 20%`. Chỉnh trong `CONFIG` của script.
- Nhóm < 4 đơn vị đủ chuẩn → `SMALL_GROUP` (không xếp bậc, vẫn ghi số).
- Giới hạn trung thực: số per-dòng là **tham gia** (dòng góp mặt trong tổ hợp hiển thị), không phải A/B cô lập → luôn cần đủ mẫu + tích lũy nhiều kỳ.

## Cơ chế nén (DISTILL)

Khi số dòng `distilled=false` ≥ **100** (hoặc đủ 1 tháng): cộng dồn `aggregates.json` theo theme/feature → cập nhật playbook (loại bài học yếu bằng data) → cô gọn (tối đa N bài/theme) → chuyển dòng thô sang `_archive/` → đóng dấu chu kỳ. **Số tổng + bài học sống mãi; chỉ dòng thô bị cất kho** → không phình, không mất trí nhớ.

---

## Family khác — `research` (unit = claim, ground truth = calibration)

> Engine (core/loop/registry) + cơ chế nén dùng chung. Family `research` (`family_research.py`) có **unit khác** (claim/dự đoán trong report, KHÔNG có số ads) nên **ledger cols riêng** + **ground truth riêng**. Schema chi tiết + inbox format: `knowledge-base/insights/loops/research--insight--all/README.md`.

- **Nguồn:** `adapter_research.py` đọc `claims_inbox.jsonl` (researcher emit) + `resolutions.json` — KHÔNG API.
- **Chấm 2 pha (verifier `research-v1`, chờ duyệt):** lúc-viết = rubric chất lượng (`quality_composite` → WIN/MID/CUT theo `market × mode`); lúc-resolve = `calibration_error = |expected_p − actual_p|` (`MONEY_FIELD`, thấp=tốt → trục discrimination cho `audit`).
- **Số thật tối thượng = calibration** (hit-rate theo confidence tier, đóng qua `measure`) — chống overclaim. Cold-start chưa resolve → chạy trên rubric leading, chưa kết luận calibration.
- Cột ledger `research`: `claim/text · confidence/confidence_norm · has_so_what/is_falsifiable/has_primary/source_tier/no_bias/proxy_disclosed · quality_composite/quality_pct/tier · resolved/outcome/expected_p/actual_p/calibration_error` (+ `theme/features/period/cycle/distilled` chung).
