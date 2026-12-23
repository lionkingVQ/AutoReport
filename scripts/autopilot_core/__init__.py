"""Lõi network-agnostic DÙNG CHUNG của mọi engine Autopilot (UAC Google Ads + ASA Apple Search Ads).

Dời từ scripts/asa_autopilot/core/ (09/11/2026, theo docs/asa-autopilot.md §9). KHÔNG import engine nào
(scripts/uac_autopilot/, scripts/asa_autopilot/) — engine nạp lõi, không ngược lại. Không mã sản phẩm, không ID.

    activation  mã băm kích hoạt: KHOÁ = control + approvers; engine + policy = mã kiểm toán (đổi → áp ngay)
    clock       đồng hồ, ngày theo múi giờ
    commands    đọc lệnh thư trả lời (ngữ pháp, bỏ trích dẫn, mã HMAC, xác minh người gửi)
    kill        công tắc dừng sản phẩm (policy · sổ · file dừng khẩn)
    ledger      sổ chỉ ghi thêm, chuỗi băm HMAC (khuôn sổ của ASA — UAC giữ sổ riêng, xem export.py vì sao)
    runner      khoá lượt chạy, git, khoá kéo chung trên máy (không còn runner cố định — xem claims)
    claims      sổ khoá (network, sản phẩm) trên nhánh autopilot-claims: máy nào chạy sản phẩm nào + bản sao sổ
    machine     .autopilot-runtime/machine.json: machine_id, người vận hành, hộp thư của máy
    taskreg     đăng ký / gỡ lịch Task Scheduler cho người dùng hiện tại + installed.json
    autoupdate  hook sau git pull: lịch đổi thì đăng ký lại (code mới có hiệu lực ở lượt kế)
    people      danh bạ email hợp nhất (config/autopilot_people.json ∪ danh bạ cục bộ) + always_cc
    networks    sổ network + ngữ pháp DUNG theo network + định tuyến lệnh thư giữa các engine
    settings    config/autopilot_core.json: secrets_root, múi giờ lịch, khối claims, công tắc dừng chung
    schedule    MỘT sổ lịch cho mọi engine trên một máy + kiểm trùng phút
    export      khuôn bản xuất sổ đã làm sạch dùng chung (phong bì + khung nhìn chung)
    watchdog    máy canh trên máy dev: thiếu thư báo cáo ngày / biên nhận QUALITY → cảnh báo
    loop_job    job learning loop tuần cho mỗi network (máy giữ khoá (NET, LOOP) chấm mọi sản phẩm)
    structops   đổi khung (SPEC v3): intent_key, tên máy dựng, quét payload cấm xoá, cam kết test, trần đếm tạo
    budget_ladder  ngân sách v3: "hết ngân sách", bậc thang, luỹ kế 28 ngày, cổng tiền lệ CPI biên, r_max
    testing     test key content: thiết kế, cỡ mẫu, CI80, phán quyết, trạng thái + sổ TEST_*, mã test 9000–9999
    product_core  đặc tính cốt lõi + content theme (v2) của sản phẩm

Mọi file *.py ở đây (trừ selftest) được tính vào engine_sha của CẢ HAI engine. engine_sha chỉ là mã KIỂM TOÁN (D5,
14/11/2026): sửa lõi → lượt kế ghi ENGINE_UPDATE + tự kiểm, KHÔNG về SHADOW, không cần KICHHOAT.
"""
