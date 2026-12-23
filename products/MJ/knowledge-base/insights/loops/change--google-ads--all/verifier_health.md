# Verifier Health — change--google-ads--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 421 · CONFOUNDED 365 · NO_CONTROL 20 · MID 18 · INSUFFICIENT 9 · CUT 5 · WIN 4
- Trạng thái đo: CONFOUNDED 365 · OK 47 · INSUFFICIENT 5 · NO_DATA 4
- Đủ mẫu & không chồng: 47 → có đối chứng 27 (57.4%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 365 (86.7% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 206 · WIN 14.6% · CUT 18.4% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 27 · WIN 14.8% · CUT 18.5%.
- Vượt nhiễu: WIN +0.3 điểm % · CUT +0.1 điểm %. ⚠️ Ngưỡng hiện chưa tách được tín hiệu khỏi nhiễu (chênh < 5 điểm) — đừng rút quy tắc từ bậc.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| budget_down | 8 | 12.5 | 25.0 |
| creative_swap | 7 | 0.0 | 0.0 |
| budget_up | 7 | 28.6 | 28.6 |
| creative_remove | 3 | 33.3 | 0.0 |
| creative_new_ad | 1 | 0.0 | 0.0 |
| geo_remove | 1 | 0.0 | 100.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.