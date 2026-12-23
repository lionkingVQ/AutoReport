# Verifier Health — change--asa--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 364 · CONFOUNDED 277 · INSUFFICIENT 67 · MID 11 · WIN 6 · CUT 3
- Trạng thái đo: CONFOUNDED 277 · NO_DATA 52 · OK 20 · INSUFFICIENT 15
- Đủ mẫu & không chồng: 20 → có đối chứng 20 (100.0%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 277 (76.1% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 332 · WIN 14.5% · CUT 18.4% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 20 · WIN 30.0% · CUT 15.0%.
- Vượt nhiễu: WIN +15.5 điểm % · CUT -3.4 điểm %. Có chênh ≥ 5 điểm ở ít nhất một đầu — vẫn cần đủ mẫu TỪNG loại thay đổi trước khi thành quy tắc.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| bid_up | 10 | 20.0 | 30.0 |
| negadd_add | 4 | 25.0 | 0.0 |
| kwadd_add | 2 | 0.0 | 0.0 |
| cpagoal_up | 2 | 50.0 | 0.0 |
| budget_down | 1 | 100.0 | 0.0 |
| bid_down | 1 | 100.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.