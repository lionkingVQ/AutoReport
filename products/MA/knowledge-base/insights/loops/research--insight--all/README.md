# Research Calibration Loop — Context data (`research--insight--all`)

> **Loại:** Data-notes | **Cập nhật:** 07/07/2026 | **Nguồn:** learning-loop (family `research`)
> Namespace lưu trữ của context research calibration loop. Đơn vị = 1 **claim/dự đoán** trong report nghiên cứu (KHÔNG phải dòng quảng cáo). "Số thật" tối thượng = **hiệu chỉnh confidence** (calibration): confidence lúc viết so outcome đã resolve. Đọc trước khi đụng context này.

---

## Khác biệt với loop content (ads)

Loop ads chấm bằng số nền tảng (impr/clicks/conv/cost). Research KHÔNG có số đó. Thay vào:
- **Lúc VIẾT (leading):** verifier chấm **rubric chất lượng** (so_what đủ 3 tầng · falsifiable · có primary evidence · source tier · no-bias · proxy disclosed) → `quality_composite` → tier WIN/MID/CUT trong nhóm peer `market × mode`.
- **Lúc RESOLVE (lagging = số thật):** khi claim tới hạn `resolution_date`, người/data resolve outcome (correct/partial/incorrect) → `calibration_error = |expected_p − actual_p|`. Đây là trục audit (`MONEY_FIELD`), THẤP = tốt. `measure` báo hit-rate theo tier (Verified/Estimated/Speculative) → bắt overconfidence.
- **Giả thuyết verifier đang kiểm:** claim tier-WIN (rubric cao) có calibration tốt hơn tier-CUT không? Đóng vòng bằng `audit` + `measure`.

## File trong context

| File | Vai trò |
|---|---|
| `claims_inbox.jsonl` | Append-only. Researcher emit 1 dòng/claim khi finalize report (Bước 8). Nguồn cho `adapter_research.collect`. |
| `resolutions.json` | `{ "<unit_id>": {resolved, outcome, resolved_date, note, evidence} }`. Cập nhật khi claim tới hạn. |
| `gold_set.json` | Người chấm tay maintain: `[{text, expect(WIN\|CUT), note}]` — QA verifier (audit §4). Bắt đầu rỗng, curate từ claim thật đã resolve. |
| `ledger.csv` / `loop_state.json` / `aggregates.json` / `_archive/` | Engine tự tạo khi `run`. |

## Schema `claims_inbox.jsonl` (1 JSON/dòng)

```jsonc
{
  "report_id": "tw_research_20260411_japanese-learning-market",  // stable id, gộp claim cùng report → claim_idx
  "report_path": "Reports/Research/tw/...md",
  "date": "2026-04-11",                 // ngày report (lọc theo period)
  "project": "MA",                       // mặc định MA
  "market": "TW", "mode": "B",           // mode A=user-insight · B=market · C=synthesis
  "segment": "career-learner",
  "framework": "JTBD",                   // framework/khung dùng (Mode A) hoặc "" 
  "claim": "…nội dung claim…",
  "claim_type": "insight|prediction|recommendation",
  "confidence": "Verified|Estimated|Likely|Speculative|Assumption",
  "source": "Statista 2025", "source_url": "https://…",
  "source_tier": "primary|authoritative|aggregator|blog",
  "has_primary_evidence": true,          // có review/community/interview trực tiếp?
  "so_what": {"observation": "…", "so_what": "…", "therefore": "…"},  // đủ 3 = pass So-What
  "proxy_disclosed": false,              // nếu dùng proxy, đã ghi rõ chưa
  "resolution_criterion": "downloads đối thủ TW ↑ >X% trong 2 quý",   // điều gì xác nhận đúng/sai
  "resolution_date": "2026-10-01",       // khi nào kiểm được
  "is_falsifiable": true
}
```

## Lệnh
```
python scripts/loops/loop.py --list
python scripts/loops/loop.py --context research--insight--all run          # ingest inbox → chấm → ledger
python scripts/loops/loop.py --context research--insight--all audit        # verifier health
python scripts/loops/loop.py --context research--insight--all measure [--market TW]   # calibration theo tier
python scripts/loops/loop.py --context research--insight--all distill-prepare  # (khi ≥100 claim chưa nén)
```

## Governance
- Verifier `research-v1` — **CHỜ DUYỆT** (rubric weights + calibration anchors). Gate = `yellow`: loop thu thập + chấm được, nhưng **mọi hành động** rút ra phải người gác tới khi verifier được duyệt + audit. Đổi CONFIG = version mới → duyệt lại (bất biến learning-loop).
- Ground truth thật (calibration) chỉ đóng được sau khi claim resolve → cold-start chạy trên rubric leading; đừng kết luận calibration khi `n_resolved` nhỏ.
