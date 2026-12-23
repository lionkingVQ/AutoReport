# ASO Callout Prototype (reference)

> Bản copy runnable của prototype hệ screenshot ASO (callout nâng cao + khung đa nền tảng). Tham chiếu cho Codex build production. Chi tiết spec + việc còn lại: [`docs/handoff-aso-screenshot-callout-platform.md`](../handoff-aso-screenshot-callout-platform.md).

## Chạy
```bash
python docs/aso-callout-prototype/build_platform.py   # khung iOS+Android + callout In-place + checklist 9 mục
python docs/aso-callout-prototype/build_set.py         # ráp full 8 frame VI standalone
python docs/aso-callout-prototype/build_callouts3.py   # In-place pop trên block auto-detect
```
Output vào `docs/aso-callout-prototype/out*/`. Cần Python + Playwright Chromium (`python setup.py` lo). Tái dùng `scripts/render_html.py`.

## Files
- `build_platform.py` — bản định nghĩa: `segment()`/`fine_element()` auto-detect block, In-place pop/lift-out có CAP zoom + fallback spotlight, khung iOS (Dynamic Island) / Android (punch-hole), layout cân đối, dim nhẹ 0.20, checklist trước-final.
- `build_set.py` — layout cả bộ 8 frame (bg + phone cover-fit + headline + mascot + wordmark).
- `build_callouts3.py` — In-place pop gọn trên block auto-detect.
- `app-shots/` — ảnh app PLACEHOLDER (tách từ video quay màn hình). Finalized cần ảnh full-res thật.

## Lưu ý
Đây là PROTOTYPE (không phải production). Production sống ở `scripts/aso-screenshot/` + `.claude/skills/designer-aso/`. Còn thiếu: detector word-level (Codex), ảnh app full-res, tích hợp + wire checklist thành gate.
