# Plain-language — từ điển dịch jargon cho bản phân tích

> Người đọc là **team Marketing, không phải coder**. Mở file này khi cần tra một token tiếng Anh: giữ nguyên hay dịch? Quy tắc 3 rổ ở `SKILL.md` mục "Giọng văn"; đây là bảng tra đầy đủ.
> **Product-agnostic:** bảng dưới là thuật ngữ chung, không gắn sản phẩm/thị trường nào.

## Nguyên tắc

**Mặc định là DỊCH.** Chỉ GIỮ nguyên token nằm trong rổ **KEEP** (tên chỉ số nguồn/BI + viết tắt marketing đã chuẩn hoá). Mọi thuật ngữ phân tích/kinh doanh/tài chính → **DỊCH**. Thuật ngữ hạ tầng/kỹ thuật → **BỎ**, báo bằng tác động. Phân vân "có phải tên chỉ số nguồn không?" mà không chắc → coi là KHÔNG, và dịch.

---

## ① KEEP — giữ nguyên văn (rổ ĐÓNG)

| Token | Ghi chú |
|---|---|
| `CPI` `CVR` `CR` `ROAS` `ARPPU` `ARPU` `CAC` | tên chỉ số chuẩn, giữ |
| `Retention` `D1/D7/D30` | giữ; có thể mở ngoặc "(giữ chân)" lần đầu nếu người đọc lạ |
| `Số đơn` `User Ads` `User Organic` `Re` `ME` | tên cột BusMetrics, giữ NGUYÊN VĂN |
| `funnel` `ASO` `hook` `install` | viết tắt/thuật ngữ marketing quen thuộc |
| `LTV/CAC` | giữ, **chú giải lần đầu**: "(giá trị vòng đời một khách ÷ chi phí kéo được 1 khách; trên 1 = thu về nhiều hơn chi để kéo khách)" |
| `iOS` `Android` | tên nền tảng |
| `D2` | chuẩn hoá từ ký hiệu lạ như "r2" → "D2 (tỷ lệ quay lại ngày 2)" |

## ② DỊCH — chuyển sang tiếng Việt

| Jargon | Plain-VN |
|---|---|
| pool | nhóm/tập đang xét; theo ngữ cảnh "bể đơn" / tổng lượng khách của thị trường |
| Δ / Δrate / Δ số đơn | mức thay đổi (tăng/giảm) / mức cải thiện tỷ lệ / mức tăng-giảm số đơn |
| % gap | khoảng cách % (còn thiếu bao nhiêu để đạt chuẩn) |
| completion | tỷ lệ hoàn tất (một bước, vd thanh toán xong) |
| margin | biên lợi nhuận (lời trên mỗi đơn) |
| P&L | lãi/lỗ |
| checkout | bước thanh toán |
| carrier billing | thanh toán qua nhà mạng (trừ vào cước điện thoại) |
| e-wallet | ví điện tử |
| dunning | quy trình nhắc & thử lại khi thẻ trừ tiền lỗi |
| involuntary billing churn | rời bỏ ngoài ý muốn do thẻ/thanh toán lỗi (không phải khách chủ động huỷ) |
| voluntary churn | khách chủ động huỷ |
| PPP | chênh lệch sức mua giữa các vùng/nước |
| benchmark | mức chuẩn / mốc so sánh (ngành) |
| falsify | điều kiện chứng minh SAI (nếu xảy ra thì giả thuyết sai) — dùng nhãn "Sai khi:" |
| vs | so với |
| P1 / P2 | Ưu tiên 1 / Ưu tiên 2 |
| ACT NOW | Làm ngay |
| tag | nhãn |
| ANALYTICS / MONET / ENG (nhãn phòng ban) | Phân tích-Đo lường / Doanh thu / Kỹ thuật |
| mã nước lạ (DE, FR…) | viết tên nước ("Đức", "Pháp"); US/VN/JP quen mắt thì giữ được |

## ③ BỎ — không đưa vào bản phân tích (báo bằng tác động)

| Token hạ tầng | Thay bằng |
|---|---|
| API / endpoint / 404 / 401 | "nguồn chưa truy cập được nên tạm thiếu số" |
| JSON / row / số row | "N dòng dữ liệu" chỉ khi thật cần, hoặc bỏ |
| auth / OAuth / token | "đăng nhập/cấp quyền" hoặc bỏ |
| stack trace / dependency / build | mô tả tác động, không nêu cơ chế |
| StoreKit / SDK | gộp vào "đo qua [Apple/Google]" |
| tên tool đo (ASC, GA4, RevenueCat) | nêu kèm nhãn "nguồn đo của Apple/Google" / "theo dữ liệu ngành"; đừng để trần |

---

## Quy tắc chốt

Mọi token Latin **ngoài rổ KEEP** phải được dịch, hoặc **chú giải tiếng Việt trong ngoặc ở lần xuất hiện đầu** rồi mới dùng lại token gốc nếu thật cần — ví dụ "biên lợi nhuận (margin) mỏng…", "rời do lỗi thanh toán (involuntary churn)…". Không trộn Anh–Việt lộn xộn trong cùng câu.
