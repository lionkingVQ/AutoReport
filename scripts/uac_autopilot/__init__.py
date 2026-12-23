"""UAC Autopilot — bộ máy tự vận hành camp Google Ads App (UAC). PRODUCT-AGNOSTIC.

Gói chỉ biết KHÁI NIỆM (sản phẩm, tài khoản, app, ô, camp, nguồn chất lượng), không biết GIÁ TRỊ
nào: định danh qua scripts/registry.py, đường dẫn qua scripts/product.py, KPI/camp/người duyệt từ
control file của từng sản phẩm. Ghi Google Ads CHỈ qua scripts/google_ads_update.py, CHỈ từ
executor.py, CHỈ trên runner, CHỈ khi sản phẩm đã kích hoạt (4 mã băm). Mặc định mọi sản phẩm SHADOW.

Luật cho người sửa code: .claude/rules/uac-autopilot.md · sổ tay vận hành: docs/uac-autopilot.md.

Quy ước import (scripts/ phải nằm trên sys.path):
    from uac_autopilot import types as T
    from uac_autopilot import config, ledger, facts, stats, ...

Không import module con ở đây: nạp gói không được kéo theo executor hay writer.

SPEC v3 (LuongTD 11/11/2026): structure.py (đổi khung: nhân bản camp, tạo ad group, tạm dừng / bật — không bao giờ
xoá) · testing_uac.py (test key content theo yêu cầu: phiếu, xác nhận, mở, chấm, kết luận) · copy_gate.py (cổng chữ).
"""

ENGINE_PACKAGE = "uac_autopilot"
