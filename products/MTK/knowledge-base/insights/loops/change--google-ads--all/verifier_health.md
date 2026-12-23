# Verifier Health — change--google-ads--all (verifier delta-v0, (chờ duyệt - Leader MKT))

## 1. Độ phủ — bao nhiêu thay đổi chấm được
- Tổng unit: 185 · CONFOUNDED 167 · NO_CONTROL 13 · INSUFFICIENT 3 · CUT 1 · WIN 1
- Trạng thái đo: CONFOUNDED 167 · OK 15 · NO_DATA 3
- Đủ mẫu & không chồng: 15 → có đối chứng 2 (13.3%) — phần còn lại là `NO_CONTROL` (có số thô, không xếp bậc).
- Bị thay đổi khác CHỒNG khung (loại khỏi chấm): 167 (90.3% unit) — đây là phần dễ bị quy oan nhất, cố ý không chấm.

## 2. Nhiễu nền — ngày GIẢ (không có thay đổi nào quanh đó), CÙNG phương pháp
- Ngày giả chấm được: 25 · WIN 28.0% · CUT 16.0% (đây là mức 'thắng/thua' do NHIỄU thuần).
- Thay đổi thật chấm được: 2 · WIN 50.0% · CUT 50.0%.
- ⚠️ Ngày giả mới 25 (< 30) → nhiễu nền CHƯA đo được; ngưỡng đang là sàn cứng, không phải ngưỡng theo độ ồn của sản phẩm.
- ⚠️ Thay đổi thật chấm được mới 2 (< 20) → chưa đủ để so với nhiễu. Mọi bậc chỉ để xem, KHÔNG rút quy tắc/playbook.

| Loại | n thật | WIN thật % | CUT thật % |
|---|---:|---:|---:|
| creative_new_ad | 1 | 0.0 | 100.0 |
| budget_down | 1 | 100.0 | 0.0 |

## 3. Thiên lệch chọn thời điểm (KHÔNG đo được bằng ngày giả)
- Người chỉnh ngân sách/CPA mục tiêu thường SAU khi thấy CPA xấu đi → CPA sau chỉnh tự tốt lên (hồi quy về trung bình). Đối chứng cùng thị trường bóc được cú sốc CHUNG, không bóc được lựa chọn riêng campaign. → mọi 'WIN' của budget/tcpa là giả thuyết, không phải bằng chứng nhân quả.

## 4. Gold set (người chấm tay)
- Chưa có gold_set.json — nên có người chấm tay ≥ 20 thay đổi (định dạng: [{"unit_id":..., "expect":"WIN|MID|CUT"}]).

## 5. Calibration thật — đóng bằng `measure` sau khi người ÁP một gợi ý của playbook (so thay đổi đã áp với kết quả playbook dự đoán). Chưa có lượt áp nào → chưa đóng được.