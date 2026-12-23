# Verifier Health — change--asa--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 162 · CONFOUNDED 135 · INSUFFICIENT 12 · MID 10 · WIN 3 · CUT 2
- Trạng thái đo: CONFOUNDED 135 · OK 15 · NO_DATA 7 · INSUFFICIENT 5
- Đủ mẫu & không chồng: 15 → có đối chứng 15 (100.0%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 135 (83.3% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 405 · WIN 14.1% · CUT 15.6% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 15 · WIN 20.0% · CUT 13.3%.
- ⚠️ Thay đổi thật chấm được mới 15 (< 20) → chưa đủ để so với nhiễu. Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| kwadd_add | 6 | 16.7 | 16.7 |
| cpagoal_up | 3 | 33.3 | 0.0 |
| budget_down | 1 | 0.0 | 0.0 |
| cpagoal_down | 1 | 0.0 | 0.0 |
| negadd_add | 1 | 100.0 | 0.0 |
| defbid_up | 1 | 0.0 | 0.0 |
| budget_up | 1 | 0.0 | 0.0 |
| bid_up | 1 | 0.0 | 100.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.