# Verifier Health — change--asa--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 285 · CONFOUNDED 198 · INSUFFICIENT 64 · MID 14 · WIN 5 · CUT 4
- Trạng thái đo: CONFOUNDED 198 · NO_DATA 34 · INSUFFICIENT 30 · OK 23
- Đủ mẫu & không chồng: 23 → có đối chứng 23 (100.0%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 198 (69.5% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 435 · WIN 15.2% · CUT 14.7% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 23 · WIN 21.7% · CUT 17.4%.
- Vượt nhiễu: WIN +6.6 điểm % · CUT +2.7 điểm %. Có chênh ≥ 5 điểm ở ít nhất một đầu — vẫn cần đủ mẫu TỪNG loại thay đổi trước khi thành quy tắc.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| cpagoal_down | 10 | 40.0 | 10.0 |
| cpagoal_up | 5 | 0.0 | 20.0 |
| kwadd_add | 4 | 25.0 | 50.0 |
| negadd_add | 2 | 0.0 | 0.0 |
| bid_down | 1 | 0.0 | 0.0 |
| defbid_down | 1 | 0.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.