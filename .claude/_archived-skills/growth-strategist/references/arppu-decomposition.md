# ARPPU Decomposition — Mix vs Rate & quan hệ ARPPU ↔ CR

> Reference cho growth-strategist khi giải mã WHY của ARPPU và khi ARPPU đổi cùng chiều/ngược chiều CR.
> Mở rộng mục "Phân rã Mix-vs-Rate (kỹ thuật lõi)" trong SKILL.md. Product-agnostic: dùng "gói/tier/bậc chiết khấu" chung, KHÔNG hardcode SKU/sản phẩm.

---

## 0. Nguyên tắc trước khi phân rã (kỷ luật số cứng)

- **Số CỨNG luôn có:** Doanh thu (Re) và Số đơn. **ARPPU = Re / Số đơn** (per-ORDER) là số cứng.
- **User Tổng có thể là ƯỚC** (khi BM/GA4 thiếu ngày). Khi User là ước → **CR = Số đơn / User là SỐ DƯ suy ra**, KHÔNG phải đo độc lập. Lúc đó:
  - Trình **User và CR theo DẢI** (theo cách điền), không chốt 1 điểm.
  - Chốt kết luận cứng chỉ trên **Số đơn** và **Re**.
  - CẤM trình "User × CR × ARPPU khớp tuyệt đối" như bằng chứng — đó là **đồng nhất thức** (luôn khớp), không xác nhận chất lượng input.
- **Baseline anomaly-scan TRƯỚC khi so YoY/PoP** (bắt buộc, `pre-analysis-checklist` Step 3): một **tuần sale** đẩy Số đơn (và CR) lên bất thường; nếu kỳ so sánh chứa sale mà kỳ kia không → chênh lệch là **ảo do đáy sale**. Áp anomaly-scan **đối xứng cho CẢ hai kỳ** (không chỉ loại spike một phía). Verify bản chất spike (sale theo lịch vs institutional/bulk) với Product trước khi dùng làm nền.
- **FX (thị trường ngoại tệ):** nếu giá gói niêm yết bằng ngoại tệ (vd JPY) mà Re báo bằng VND → biến động tỷ giá lẫn vào ΔRe và ΔARPPU. Tính **constant-currency** (quy 2 kỳ về cùng tỷ giá) để tách phần FX khỏi phần hành vi.

## 1. Hai công thức phân rã

**ARPPU blended = Σ ( share_gói × giá_gói )** với `share = đơn_gói / tổng đơn`, `giá = rev_gói / đơn_gói`.

Phân rã ΔARPPU (2 kỳ) — dùng bản **symmetric/Shapley** (không phụ thuộc chọn kỳ gốc):

```
MIX_i  = (share_i,mới − share_i,cũ) × (giá_i,cũ + giá_i,mới)/2      # user dịch cơ cấu gói
RATE_i = (share_i,cũ + share_i,mới)/2 × (giá_i,mới − giá_i,cũ)      # giá/đơn từng gói tự đổi
ΔARPPU = Σ MIX_i + Σ RATE_i        (kiểm: phải ≈ ARPPU_mới − ARPPU_cũ)
```

- **RATE dương** = bán ở giá thực cao hơn (tăng giá / bớt chiết khấu / dịch lên gói đắt trong cùng nhóm).
- **MIX dương** = tỉ trọng dịch sang gói đắt hơn; **MIX âm** = dịch sang gói rẻ hơn (downtrading).

**Log-decomposition cho toàn chuỗi doanh thu** (khi cần trọng số đóng góp giảm/tăng):
```
Re = User × CR × ARPPU
Δln(Re) = Δln(User) + Δln(CR) + Δln(ARPPU)
trọng số mỗi yếu tố = Δln(yếu tố) / Δln(Re)   (yếu tố >0 = đẩy tăng/bù; <0 = kéo giảm)
```

## 2. Đọc bậc chiết khấu từ định danh gói (nếu có)

Nhiều hệ đặt tên gói kèm **bậc % giảm giá** ở đuôi (vd `...30/40/50/60`, `...sale60`). Cách verify + dùng:
- **Verify đơn điệu:** giá/đơn phải **giảm** khi số (chiết khấu) **tăng** — vd giảm-60% rẻ nhất, giảm-30% đắt nhất. Nếu đơn điệu → gần như chắc đuôi số = % giảm.
- **Suy giá gốc:** `giá_gốc ≈ giá_đơn / (1 − disc%)`; các bậc phải cho ra cùng một giá gốc (± nhỏ).
- **CẤM chốt cứng** ý nghĩa đuôi SKU khi chưa có xác nhận Product — ghi "suy từ tên gói + giá/đơn, chờ Product xác nhận change-log giá/khuyến mãi".

## 3. Quan hệ ARPPU ↔ CR (mấu chốt — vì sao phải phân rã trước khi kết luận)

ARPPU và CR thường **liên động qua đòn bẩy giá/chiết khấu**. Phân rã Mix/Rate cho biết ARPPU đổi vì lý do nào → hàm ý hành động khác hẳn:

| ARPPU đổi vì… | Ý nghĩa | Quan hệ với CR |
|---|---|---|
| **RATE ↑** (bớt chiết khấu / tăng giá thực) | Bán đắt hơn trên mỗi đơn | **Thường kéo CR xuống** (giá cao → ít người chốt). ARPPU↑ có thể là **nguyên nhân** CR↓. |
| **MIX ↑/↓** (dịch cơ cấu gói) | Cùng giá nhưng tỉ trọng gói đổi | ARPPU đổi là **hệ quả** của việc mất/được một tệp khách; không phải tín hiệu giá. Downtrading (MIX↓) = cầu/cam kết yếu. |

**Quy tắc đọc:**
1. **ARPPU blended PHẲNG KHÔNG có nghĩa "giá không đổi".** Nó có thể che **RATE dương lớn** bị **MIX âm lớn** triệt tiêu (Simpson). → **LUÔN đọc theo TỪNG tier**, không chỉ blended. (Ca thực: giá/đơn tăng mọi nhóm nhưng blended phẳng vì user downtrade sang gói rẻ.)
2. **ARPPU↑ + CR↓ cùng lúc (ở nhiều kỳ độc lập YoY & PoP)** = tín hiệu mạnh cho giả thuyết **giá/chiết khấu ép CR**. Nhưng tương quan ≠ nhân quả — còn confounder: đáy sale kỳ so sánh, regression sản phẩm, mix paid/organic, mùa vụ. **Chốt nhân quả = A/B độ chiết khấu**, đo **doanh thu tuyệt đối + CR**, KHÔNG chỉ ARPPU.
3. **Đẩy tỉ trọng về gói đắt (VV/lifetime) để nâng ARPPU** thường phải **giảm giá sâu lại** để kéo volume → hạ RATE. Đây là bài toán **đánh đổi giá × lượng**, không phải free win → test, đừng khuyến nghị mù.
4. **CR trộn đơn mới + đơn renew** ở tử số / install ở mẫu số → khi share renew đổi nhiều, tách "CR mới" (đơn mới/install) khỏi renew trước khi quy "chuyển đổi giảm". **Renew là chỉ báo TRỄ** (cohort quá khứ) — đừng gán vào phễu hiện tại.

## 4. Tổng đơn "phẳng" có thể che dịch chuyển new↔renew

Số đơn tổng đứng yên PoP/YoY vẫn có thể xấu bên trong: **đơn mới tăng bù đơn renew rụng** (hoặc ngược lại). Luôn tách **đơn MỚI vs đơn RENEW** (và doanh thu tương ứng). Renew rụng = cảnh báo retention/LTV kể cả khi tổng phẳng — thường là tín hiệu sớm của churn/substitution, và **KHÔNG đo được bằng install volume** (install = cài mới, không phản ánh sức khoẻ tệp cũ).

## 5. Checklist khi report ARPPU (thêm vào Quality Gate)

- [ ] ARPPU tách **Mix vs Rate** (symmetric), kiểm tổng ≈ ΔARPPU.
- [ ] Đọc **theo từng tier**, nêu rõ RATE (giá) vs MIX (cơ cấu) — không chỉ blended.
- [ ] Nếu ARPPU↑ ↔ CR↓: nêu là **giả thuyết cần A/B**, không chốt nhân quả; liệt kê confounder (đáy sale, product, mix, mùa vụ).
- [ ] **Anomaly-scan baseline** (sale-week) đối xứng 2 kỳ; verify spike với Product.
- [ ] **FX constant-currency** nếu giá niêm yết ngoại tệ.
- [ ] Tách **đơn mới vs renew**; renew = lagging.
- [ ] User ước → CR là **dải**, chốt cứng chỉ Đơn/Re.
