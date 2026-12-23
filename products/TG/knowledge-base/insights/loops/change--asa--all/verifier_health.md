# Verifier Health — change--asa--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 61 · CONFOUNDED 41 · INSUFFICIENT 11 · MID 5 · WIN 2 · CUT 2
- Trạng thái đo: CONFOUNDED 41 · OK 9 · NO_DATA 7 · INSUFFICIENT 4
- Đủ mẫu & không chồng: 9 → có đối chứng 9 (100.0%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 41 (67.2% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 420 · WIN 16.2% · CUT 13.3% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 9 · WIN 22.2% · CUT 22.2%.
- ⚠️ Thay đổi thật chấm được mới 9 (< 20) → chưa đủ để so với nhiễu. Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| cpagoal_up | 3 | 33.3 | 0.0 |
| negadd_add | 3 | 0.0 | 33.3 |
| kwadd_add | 2 | 50.0 | 0.0 |
| cpagoal_down | 1 | 0.0 | 100.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.