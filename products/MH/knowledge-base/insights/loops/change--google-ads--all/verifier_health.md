# Verifier Health — change--google-ads--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 142 · CONFOUNDED 126 · NO_CONTROL 12 · INSUFFICIENT 3 · CUT 1
- Trạng thái đo: CONFOUNDED 126 · OK 13 · NO_DATA 3
- Đủ mẫu & không chồng: 13 → có đối chứng 1 (7.7%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 126 (88.7% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 11 · WIN 27.3% · CUT 36.4% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 1 · WIN 0.0% · CUT 100.0%.
- ⚠️ Ngày giả mới 11 (< 30) → nhiễu nền CHƯA đo được; ngưỡng đang là sàn cứng, không phải ngưỡng theo độ ồn của sản phẩm.
- ⚠️ Thay đổi thật chấm được mới 1 (< 20) → chưa đủ để so với nhiễu. Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| budget_down | 1 | 0.0 | 100.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.