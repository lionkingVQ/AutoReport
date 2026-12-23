# Kế hoạch — Marketing Agents Rollout (Sheet masterplan)

> **Loại:** Tham chiếu (kế hoạch nằm ngoài repo, trong Google Sheet)
> **Cập nhật:** 29/10/2026 | **Nguồn:** ghi chú phiên làm việc 24/10/2026 với Leader MKT - LuongTD (chuyển vào repo 29/10/2026), đối chiếu với repo 29/10/2026; chưa mở lại Sheet | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần tìm bản kế hoạch chuyển phần việc lặp của UA và In-App sang agents, hoặc cần đọc / xoá / ẩn tab của Sheet đó.

---

## Sheet

- **Tên:** "LuongTD | Marketing Agents Rollout" — Google Sheet. **ID/link: xin LuongTD, cố ý không ghi vào repo:** theo ghi chú 24/10/2026 (chưa kiểm lại) Sheet mở xem được bằng link không cần đăng nhập và có đề xuất cơ cấu nhân sự chưa duyệt, trong khi repo được nhiều người đọc hơn nhóm CMO + Leader. Tìm bằng `drive_search` (MCP google-workspace) theo tên không ra (đo 29/10/2026), nên cần ID thì hỏi LuongTD — đừng đoán.
- **Quyền ghi từ repo:** tài khoản dịch vụ `config/sa-workspace.json` (xem `config/credentials-registry.md`) có vai trò Editor trên Sheet này: Drive `capabilities.canEdit = true`, đo 24/10/2026, chưa đo lại.
- Cách đọc, xoá, ẩn tab: `knowledge-base/methodology/google-workspace-api-gotchas.md` §7.

## Kế hoạch này là gì

**Loại:** Observation | **Độ tin:** 🟡 Likely — người và sản phẩm khớp `config/team-roster.md` và `config/projects.json`; phần còn lại theo mô tả của Sheet ngày 24/10/2026, chưa mở lại

- Masterplan ở trạng thái **ĐỀ XUẤT**: chuyển phần việc lặp của UA và In-App sang hệ thống agents (chính là repo này), giai đoạn 10/2026 → 06/2027.
- Lead: LuongTD (Leader MKT). CMO NinhLT quyết định cuối.
- Pilot: AA (Artasy), MA (Mazii), 4E (4English), 4B (4Buddy). 4B là sản phẩm NPD trong bộ pilot agents (Leader MKT xác nhận 21/10/2026, `config/team-roster.md`); hiện chưa có trong `config/projects.json` và chưa có `products/4B/`.
- Mục tiêu 06/2027 và phần cơ cấu tổ chức: xem trong Sheet, không chép vào repo (đề xuất chưa duyệt, có nội dung nhân sự).

## Các tab hiện có

**Loại:** Observation | **Độ tin:** 🟡 Likely — theo ghi chú 24/10/2026; Sheet có thể đã đổi, mở Sheet để chốt

| Tab | gid |
|---|---|
| Masterplan | 1631008336 |
| Bản đồ năng lực | 1261724177 |
| Phase & chỉ số | 1570279628 |
| PIC & việc cần chốt | 1816670119 |
| Gantt | 354873490 |

Nội dung ghi cập nhật 22/10/2026.

## Lịch sử

**Loại:** Decision | **Độ tin:** 🟡 Likely — theo ghi chú 24/10/2026 (lệnh của Leader MKT - LuongTD), chưa mở lại Sheet

- Trước 24/10/2026 Sheet có 24 tab: 5 tab ở trên và 19 tab ẩn chi tiết ("0. Chốt" … "13. Phase 0 (việc làm ngay)", "PL1" … "PL5"). 19 tab ẩn ghi cập nhật 21/10/2026, Claude dựng theo yêu cầu LuongTD; chứa ma trận duyệt / hàng rào tự chủ L0–L4, KPI K01–K18, RACI, thang năng lực, sổ rủi ro 19 dòng, 12 quyết định D1–D12, bằng chứng PL1–PL5, lộ trình P0–P4 với cổng G0–G4 (lệch với 5 phase của tab tóm tắt).
- **24/10/2026: theo yêu cầu của LuongTD, 19 tab ẩn bị xoá**; 5 tab còn lại giữ nguyên nội dung.
- Xem lại nội dung đã xoá: File → Version history của Sheet, chọn bản trước 24/10/2026. Bản XLSX chụp ngay trước khi xoá còn trên máy LuongTD, ngoài repo (có nội dung nhân sự nên không commit).

## Lưu ý đối chiếu

- Tab "Bản đồ năng lực" của Sheet (theo ghi chú 24/10/2026) ghi quyền ghi Google Ads / Meta / TikTok của AA là "chưa thử". Thực tế đã có ghi thật trên AA: Google Ads đổi tCPA 20/10/2026 và Meta đổi vị trí hiển thị 20/10/2026 (commit `bd21c1a3`), TikTok đổi trạng thái campaign 21/09/2026 — sổ hành động ở `products/AA/knowledge-base/actions/all/paid-ads.md` và `actions/us/paid-ads.md`. Khi trích tab đó, ưu tiên sổ của AA; bỏ dòng này khi tab đã được sửa.
