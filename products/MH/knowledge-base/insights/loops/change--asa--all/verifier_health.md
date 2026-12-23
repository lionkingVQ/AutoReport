# Verifier Health — change--asa--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 82 · CONFOUNDED 61 · INSUFFICIENT 14 · MID 5 · NO_CONTROL 1 · WIN 1
- Trạng thái đo: CONFOUNDED 61 · NO_DATA 13 · OK 7 · INSUFFICIENT 1
- Đủ mẫu & không chồng: 7 → có đối chứng 6 (85.7%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 61 (74.4% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 113 · WIN 8.0% · CUT 15.9% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 6 · WIN 16.7% · CUT 0.0%.
- ⚠️ Thay đổi thật chấm được mới 6 (< 20) → chưa đủ để so với nhiễu. Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| negadd_add | 3 | 0.0 | 0.0 |
| bid_up | 1 | 100.0 | 0.0 |
| kwadd_add | 1 | 0.0 | 0.0 |
| cpagoal_down | 1 | 0.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.