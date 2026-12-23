# Verifier Health — change--google-ads--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 377 · CONFOUNDED 310 · MID 36 · INSUFFICIENT 15 · NO_CONTROL 6 · CUT 6 · WIN 4
- Trạng thái đo: CONFOUNDED 310 · OK 52 · NO_DATA 12 · INSUFFICIENT 3
- Đủ mẫu & không chồng: 52 → có đối chứng 46 (88.5%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 310 (82.2% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 446 · WIN 13.0% · CUT 15.0% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 46 · WIN 8.7% · CUT 13.0%.
- Vượt nhiễu: WIN -4.3 điểm % · CUT -2.0 điểm %. ⚠️ Ngưỡng hiện chưa tách được tín hiệu khỏi nhiễu (chênh < 5 điểm) — đừng rút quy tắc từ bậc.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| creative_swap | 14 | 14.3 | 14.3 |
| budget_up | 10 | 20.0 | 20.0 |
| budget_down | 9 | 0.0 | 11.1 |
| tcpa_up | 6 | 0.0 | 16.7 |
| creative_new_ad | 3 | 0.0 | 0.0 |
| tcpa_down | 3 | 0.0 | 0.0 |
| creative_remove | 1 | 0.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.