# Data Notes — Phạm vi doanh thu & ngưỡng Me/Re của dự án

> **Cập nhật:** 26/08/2026 | **Nguồn:** tách khỏi CLAUDE.md P0 Rule 4 ngày 02/08 (kế hoạch agnostic P9-1); hợp đồng so ngang danh mục cập nhật 26/08/2026 theo Leader MKT chốt phạm vi cho tab Business của báo cáo danh mục UA.
> CLAUDE.md giữ **quy trình** (hỏi scope trước khi phân tích, default nào, không tự ý đổi); **tham số của dự án** sống ở file này.

---

## Cấu trúc doanh thu

| Nguồn | Thuộc scope MKT? | Ghi chú |
|---|:--:|---|
| **Transfer** (IAP + Mobile gộp 1 nguồn) | ✅ Có | Driver chính; phân rã = User × CR × ARPPU |
| **Web** | ⚠️ Tuỳ scope | Có kênh riêng, MKT can thiệp gián tiếp |
| **Admob** | ❌ Không | Product chủ động giảm ad placement T8-9/2025 → MKT can thiệp được rất ít |

> **Hợp đồng so ngang (máy đọc — `products_lint` V9 đối chiếu với `config/projects.json` → `metrics_contract`):** `revenue_scope=all` · `cost_scope=all` · `order_definition=so-don-tra-phi-trong-ky` · `currency=VND`
>
> **Đổi ngày 26/08/2026 — hợp đồng SO NGANG khác mặc định của báo cáo RIÊNG.** Leader MKT chốt cả 13 sản phẩm có Business Metrics dùng chung phạm vi đầy đủ cho tab Business của báo cáo danh mục, nên hai giá trị trên đổi từ `transfer-only` / `ads-install+ads-non-install+thue` sang `all` / `all`. Bảng ba lựa chọn bên dưới **giữ nguyên** vì nó là mặc định cho báo cáo RIÊNG của dự án — hai chỗ khác nhau là cố ý, không phải trôi khỏi nhau.
>
> Đo kỳ 2026-07 để thấy hệ quả, ba con số đều đúng theo phạm vi của nó: (1) báo cáo riêng cũ `306.746.295 / 823.358.538 = 37,25%`; (2) dòng `Me/Re` trên tab Business, tử số vẫn chỉ gồm chi quảng cáo còn mẫu số là Re đầy đủ, `306.746.295 / 1.215.488.371 = 25,24%` — chỉ đổi MẪU SỐ; (3) cột `Me/Re` của `scripts/portfolio_rollup.py` với `cost_scope=all`, đủ bảy khoản chi, `484.608.640 / 1.215.488.371 = 39,87%` — đổi cả tử lẫn mẫu. Trích số nào thì phải nói kèm phạm vi của số đó.
>
> Đổi mặc định ở bảng dưới thì **phải đổi cả dòng này và khối `metrics_contract`** — lệch một trong hai là bảng so ngang danh mục dùng phạm vi khác báo cáo từng sản phẩm.

## Ba lựa chọn scope (thứ tự trong AskUserQuestion)

| Lựa chọn | Công thức Re | Khi nào dùng |
|---|---|---|
| (a) Re = All | Transfer + Admob + Web | Khi cần bức tranh tài chính đầy đủ. **Đây là phạm vi mà bảng so ngang danh mục và tab Business đang dùng** (`revenue_scope=all`, chốt 26/08/2026) |
| (b) Re = Transfer + Web | loại Admob | Khi Web đang là kênh MKT chủ động |
| (c) **Re = Transfer only** ⭐ | loại cả Admob và Web | **Mặc định của báo cáo RIÊNG dự án này** — đúng phạm vi MKT can thiệp được. KHÔNG phải phạm vi của bảng danh mục |

## Me/Re — công thức và ngưỡng

- **Mặc định:** `Me/Re_NoAdmob = ME Tổng / (Re − Admob)`
- **KHÔNG** hiển thị Me/Re truyền thống (ME / Re tổng) trừ khi user yêu cầu rõ.
- **Ngưỡng theo giai đoạn thị trường:**

| Giai đoạn | Thị trường | Me/Re chấp nhận |
|---|---|---|
| Mature | JP, VN | < 30% |
| Growth | TW | < 60% |
| Growth | ID | < 50% |
| GTM | US | < 120% |

> **Me/Re KHÔNG đánh giá một chiều.** Bảng ngưỡng trên chỉ là một trong ba chiều bắt buộc
> khi kết luận về chi phí (theo CLAUDE.md §Số liệu):
> 1. `Me/Re_NoAdmob` — bảng trên
> 2. `Net Profit = Re_NoAdmob − ME` — Me/Re tăng mà Net vẫn dương và tăng = tăng trưởng có lãi
> 3. `LTV proxy = Transfer per User = CR × ARPPU` — Me/Re tăng mà LTV proxy cũng tăng = mua user đắt hơn nhưng đáng tiền
>
> Chỉ dùng chữ "xấu đi / tốt lên" khi cả ba chiều cùng hướng; nếu không, ghi số khách quan (+X ppt YoY) kèm Net và LTV.

> ⚠️ **Ngưỡng đang LỆCH giữa hai nguồn** — cần Leader MKT chốt: bảng này (theo giai đoạn: Mature <30%, Growth <50–60%) so với con số "<30%" ghi chung trong CLAUDE.md trước 02/08. Trước khi báo cáo nào dựa vào ngưỡng, xác nhận lại con số áp cho từng thị trường.

## Quy tắc xử lý Admob trong report

- Admob chỉ xuất hiện ở **Caveat** + route sang Product (báo cáo thôi).
- **KHÔNG** đưa Admob vào "Chỉ số impact" của Exec Summary.
- **KHÔNG** đề xuất action MKT cho Admob.
