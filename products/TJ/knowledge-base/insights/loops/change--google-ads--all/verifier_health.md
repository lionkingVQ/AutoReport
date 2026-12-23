# Verifier Health — change--google-ads--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 255 · CONFOUNDED 194 · NO_CONTROL 28 · MID 16 · INSUFFICIENT 8 · WIN 5 · CUT 4
- Trạng thái đo: CONFOUNDED 194 · OK 53 · NO_DATA 7 · INSUFFICIENT 1
- Đủ mẫu & không chồng: 53 → có đối chứng 25 (47.2%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 194 (76.1% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 69 · WIN 10.1% · CUT 13.0% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 25 · WIN 20.0% · CUT 16.0%.
- Vượt nhiễu: WIN +9.9 điểm % · CUT +3.0 điểm %. Có chênh ≥ 5 điểm ở ít nhất một đầu — vẫn cần đủ mẫu TỪNG loại thay đổi trước khi thành quy tắc.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| budget_up | 7 | 14.3 | 28.6 |
| budget_down | 6 | 16.7 | 0.0 |
| creative_swap | 5 | 40.0 | 20.0 |
| creative_new_ad | 3 | 0.0 | 0.0 |
| tcpa_up | 2 | 0.0 | 50.0 |
| tcpa_down | 2 | 50.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.