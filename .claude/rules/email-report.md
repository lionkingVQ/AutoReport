---
paths:
  - "scripts/email_report/**"
  - "scripts/meta_claude_daily_report.py"
  - "scripts/network_daily_data.py"
  - ".claude/skills/_shared/ua-period-report-structure.md"
---

# Email báo cáo định kỳ — luật dựng và gửi

> Path-scoped rule — tự nạp khi Claude đụng `scripts/email_report/**`. Chuẩn các email gửi Leader MKT (Paid Ads · In-app · Business Metrics) mà code không canh được. Công thức, cột bảng và tiêu đề In-app/Business đã nằm trong code + `scripts/README.md` (mục `email_report/`) — không lặp ở đây. Product-agnostic: màu, số, người nhận đọc theo sản phẩm lúc chạy.

## 1. Quy trình (mọi loại email)

1. **Dùng khung `scripts/email_report/` hiện có** (`shell.py` Email/Col/Row + `palette.py`; `inapp.py`, `business.py`). Chỉ import; sửa khung là việc riêng vì đụng cả ba loại email. Màu đọc từ brand guideline của sản phẩm, không gõ hex.
2. **Mỗi sản phẩm MỘT email**, số chỉ của sản phẩm đó. Chữ ký chuẩn do Leader chốt: `SENDER_NAME` + role theo loại (Paid Ads: `Paid Ads Specialist (AI)`; In-app/Business: `ROLE` trong code).
3. **Chỉ DỰNG; gửi là bước riêng** `send_email.py`: soi HTML bằng mắt (Playwright) → `--dry-run` → người nhận duyệt bản nháp → gửi. "Kiểm tra và gửi" của Leader trong chính yêu cầu = đã duyệt lượt đó (20/10/2026), không áp cho lượt sau. Lỗi token Gmail: mục Gmail của `config/credentials-registry.md`.
4. **Người nhận theo vai và sản phẩm; địa chỉ KHÔNG ghi trong repo**, không suy từ handle (`config/team-roster.md`, cột `Project phụ trách`, cho biết ai phụ trách sản phẩm nào). Leader MKT đã đặt báo cáo luôn nhận, kèm địa chỉ Cc họ đã dùng các kỳ trước. In-app gửi thêm Leader MKT phụ trách sản phẩm đó nếu là người khác (đã gửi như vậy 20 và 26/10/2026); Paid Ads và Business (bản thử 20/10/2026) chỉ gửi người đặt — thêm người khi được yêu cầu và KHÔNG áp sang kỳ sau. Không có danh sách kỳ trước → hỏi người đặt báo cáo một lần qua AskUserQuestion (gửi ra ngoài không rút lại được).
5. **Số** từ CSV đã kéo; thiếu thì ghi thiếu gì, không điền 0. Mốc kỳ trước TÍNH LẠI từ dữ liệu, không chép từ email cũ (20/10/2026: có lần CPI của một kỳ bị đọc nhầm thành của kỳ liền trước). Tổng bảng phải khớp tổng file nguồn từng kênh; ghép market/platform qua bảng ánh xạ phải assert không rơi dòng (26/10/2026: campaign Google mới thiếu trong bảng cũ bị groupby bỏ im lặng).
6. **Đề xuất nào cũng có mốc đánh giá**; email kỳ sau đọc lại từng mốc bằng số mới (mốc đã đặt / kết quả / kết luận) và ĐẢO đề xuất khi số đổi (đã có kỳ CPI biên xấu đi thay vì tốt lên). Áp cho Paid Ads và In-app.
7. Văn phong như report: tiếng Việt có dấu, tên chỉ số giữ nguyên văn nguồn; mọi câu nhận định truy được về một ô số.

## 2. Paid Ads — chuẩn Leader MKT (đã gửi 09, 20, 26/10/2026)

Repo chưa có bộ dựng Paid Ads: viết script trên khung ở mục 1; nếu giữ lại để tuần sau chạy lại thì đặt trong `scripts/email_report/` và ghi vào mục `email_report/` của `scripts/README.md`.

- **Tiêu đề** `<MÃ> Paid Ads Report W<n> <Mon> (<dd>-<dd>/<mm>/<yyyy>)`, vd `… W3 Oct (18-24/10/2026)`; kỳ so sánh = số ngày bằng nhau liền trước.
- **Thứ tự:** chào ngắn → (1) bảng "Tổng User Ads, Spend, CPI" theo market × platform, có dòng tổng từng market, Spend quy VND (ASA tính USD: quy theo tỷ giá trung bình tuần `scripts/fx_rate.py --avg`, ghi tỷ giá + nguồn) → (2) bảng chi tiết market → platform → network: không trộn market, mỗi network giữ tiền gốc, chiến dịch non-install tách ra ô lưu ý, không tính vào CPI → (3) lưu ý → (4) "Kết quả theo dõi các đề xuất đã đặt" → (5) "Đề xuất cải thiện": `#` | Market · Platform · Network | Đề xuất | Căn cứ | Mốc đánh giá.
- **Không so CPI chéo market hay chéo network.** CPI biên = Δ chi tiêu/ngày ÷ Δ conversion/ngày, tính trên CÙNG một market · platform · network giữa hai kỳ.
- Thay đổi cài đặt (tCPA, ngân sách, tạo/tắt chiến dịch) chỉ nêu khi có bản ghi cài đặt — luật bằng chứng ở mục 3 của `.claude/skills/_shared/ua-weekly-report-structure.md`; chi tiêu đổi không phải "đã giảm ngân sách".

## 3. In-app — bố cục Leader MKT chốt 20/10/2026 (phản hồi bản đầu: "dài quá")

- **Vấn đề lên ĐẦU, chi tiết xuống DƯỚI:** `intro` ngắn (mở "Hi Leaders," in đậm, nêu vấn đề chính, kết bằng lời mời xem bảng bên dưới) → mục "Tóm tắt các vấn đề chính và đề xuất" = `headline` một câu + bảng (số làm căn cứ · việc nên làm · mốc đánh giá; ≤5 dòng ngắn) → kết quả theo dõi → bảng chi tiết. Bất thường (vd Android một market onboarding thấp) nằm Ở ĐÂY, không dồn xuống cuối.
- **Không so chéo:** mỗi dòng market × platform × tính năng chỉ so với CHÍNH NÓ ở kỳ trước (CR nền mỗi tính năng khác nhau); chênh tỉ lệ chỉ in khi mẫu đủ (`MIN_N_RATE` trong `inapp.py`). Số nhiễu (vd cụm cài kiểm thử) → `tone_off` kèm lý do ở mục Tóm tắt.
- **Paywall theo loại phủ MỌI market × platform trong danh sách** (bản đầu chỉ lấy 2 nơi nhiều lượt xem nhất — giới hạn của người dựng, không có lý do kinh doanh) và hiện thay đổi SỐ NGƯỜI vào từng loại paywall, không chỉ CR bước 2.
- **Tách theo bản app là LÀM luôn, không đề xuất:** dòng nào rơi thì chạy `scripts/ga4_funnel_by_version.py --bin-days 7` (khai ở `config/bq_query_registry.json`; `--dry-run` trước) rồi mới viết nhận định.
- Phễu Thanh toán cần đủ `window_days` theo dõi (`config/ga4_funnels.json`): tính lại phễu kỳ TRƯỚC khi đã đủ ngày; kỳ mới nhất chưa đủ = tạm tính, không so với kỳ trước đã đủ (code tự bỏ Δ và màu).

## 4. Business Metrics

Công thức, bảng, tiêu đề (Leader chốt 20/10/2026) ở `business.py` + `scripts/README.md` — chỉ trỏ, không gõ lại. Kéo số Business Metrics và cơ cấu gói theo `.claude/rules/commands-cookbook.md`.

## 5. UA Daily Report hằng ngày (Meta + TikTok + AppLovin) — `scripts/meta_claude_daily_report.py`

Lịch 09:30 (khai ở `products/<MÃ>/product-info/ua-campaign-specs/daily_report.json`: người nhận, cc, tiêu đề `<Tên> UA Daily Report [DDMM]` = ngày gửi). Khác mục 1–4: report tự viết bằng `claude -p` rồi gửi, không qua khung `email_report/`.

- **Flow đã khoá — HuongLNQ duyệt 28/10/2026, không thêm/bớt mục, không đổi thứ tự:** header lint → `1. Tổng quan` (Spend, Install, CPI + Δ% so ngày liền trước) → `2. Chi tiết` (2.1 so sánh ngày liền trước · 2.2 Vấn đề + yếu tố kéo trend CPI = CPM ÷ ipm · 2.3 Đề xuất tối ưu tách campaign / creative asset) → `3. Tổng kết` → Note. Prompt khoá trong `prompt()` của script. Mục 2.3 (đề xuất) đã được HuongLNQ duyệt 02/11/2026 và ghi vào skill `ua-paid-ads-specialist` (mục "Đề xuất tối ưu hằng ngày + quyền thay đổi trên network") + `ua-leader`; đề xuất chỉ để người duyệt, KHÔNG tự thay đổi trên network quảng cáo.
- **Phạm vi (HuongLNQ yêu cầu 29/10/2026):** MỌI camp Meta đang bật (`meta_claude_camp_report.py --all-active`, gắn `by_claude`) + mọi camp TikTok và AppLovin của sản phẩm (`network_daily_data.py`). Mỗi network một bảng + khối tổng 3 network. **Tất cả quy VND:** AppLovin gốc USD đổi theo tỷ giá hiện nay từ `scripts/fx_rate.py` (một tỷ giá cho cả ngày báo cáo, ngày trước, 7 ngày; ghi tỷ giá + nguồn trong Note). TikTok iOS: install = SỐ TỔNG (`conversion` + `skan_app_install` gộp một lần từ API; trong spine đã nằm ở cột `conversion`) — không báo/không cộng riêng số SKAN (HuongLNQ 02/11/2026). Google UAC chưa vào (chạy VN/ID, máy thiếu `config/google-ads-credentials.json`).
- **Camp do Claude dựng** đặt tên `{Thị trường}_{mã sản phẩm}_{nền tảng}_claude_{ngày/tháng}` (vd `US_<mã>_ios_claude_27/10`, HuongLNQ yêu cầu 27/10/2026) — ghi `claude` ở trường `name` của file khai báo trong `ua-campaign-specs/` khi tạo qua `scripts/meta_ads_create_campaign.py`; script report nhận camp Claude theo chuỗi `_claude_` trong tên.
- Network lỗi → email vẫn gửi, Note nêu network thiếu; ngày đã gửi được ghi ở `~/.claude/logs/meta_daily_report_<MÃ>_sent.json` (chạy lại cần `--force`; `--sample` không cc, không ghi sổ).
- **Thân thư DẠNG HÌNH (HuongLNQ yêu cầu 02/11/2026: "không đọc file báo cáo toàn số"):** `scripts/email_report/ua_daily.py` dựng từ số đã kéo + file nhận định ngắn `tmp/ua_daily/insights_<ngày>.json` (schema `ua_daily.SCHEMA`, Claude ghi sau khi viết .md, phải nhất quán với .md): 3 thẻ KPI (Spend · Install · CPI tổng + Δ) → 1 dòng/network → 3 biểu đồ PNG nhúng cid (tỷ trọng Spend vs Install · CPI từng network hôm qua vs hôm trước · camp theo Spend, màu theo CPI so mốc) → bảng vấn đề (≤5) → bảng đề xuất (≤5, chờ duyệt). Bản `.md` đầy đủ số vẫn là hồ sơ lưu + đính kèm, KHÔNG còn là thân thư. Muốn đổi bố cục: sửa `ua_daily.py`, không sửa prompt. Dựng hình lỗi → script rơi về HTML từ .md, không bỏ ngày. Thêm network mới = thêm vào `NETS` + `collect()`. Soi bản dựng trước khi đổi: chạy `python scripts/email_report/ua_daily.py --product <MÃ> --meta … --net … --insights … --out-dir …` rồi chụp bằng Playwright.
- **Khối chất lượng người dùng (HuongLNQ yêu cầu 02/11/2026):** thêm từ báo cáo ngày 03/11 — GA4 qua `bq_extract.py` (id khai ở `ga4_extract_ids` trong `daily_report.json`; SQL `scripts/sql/aa_daily_*_last8.sql`, cửa sổ 8 ngày tính từ CURRENT_DATE, quét ≈ 2 GiB/ngày): Retention D1/D3 theo ngày quan sát (D1 = cohort cài hôm trước hôm qua còn mở app hôm qua; D3 = cohort t-3; chỉ dùng ô đã đủ ngày), Event/user, Session/user, Phút tương tác/user (Σ `engagement_time_msec`), Phút/session — hai lát: Toàn app (Android + iOS mọi thị trường) và US · iOS (nơi camp chạy). Trong .md nằm ở `#### Chất lượng người dùng (GA4)` cuối 2.1; trong email là bảng + biểu đồ 4 đường 7 ngày. GA4 ngày vừa rồi có thể chưa về đủ → script tự cảnh báo khi người dùng hoạt động < 75% trung bình 3 ngày trước. Thiếu GA4 → email vẫn gửi, bỏ khối này.
- **Báo cáo TUẦN (HuongLNQ yêu cầu 02/11/2026): mỗi Thứ 2 09:30**, gửi người đặt báo cáo (`weekly_report.json`, không cc nếu chưa được yêu cầu), tiêu đề `<Tên> UA Weekly Report W<tuần ISO> (<Thứ 2> - <Chủ nhật>)`. Chạy `meta_claude_daily_report.py --kind weekly` (lịch Windows `Claude-UA-Weekly-Report-<MÃ>`, đăng ký bằng `--kind weekly --install`). Kỳ = Thứ 2–Chủ nhật vừa qua so với tuần liền trước; Meta/TikTok/AppLovin kéo bằng `--span 7`; hành vi in-app GA4 8 tuần qua `bq_extract.py` (id `aa_ga4_weekly_*_8w`, SQL `scripts/sql/aa_weekly_*_8w.sql`, quét ≈ 18 GiB/tuần) → bảng 11 chỉ số + biểu đồ xu hướng 8 tuần. Retention tuần gần nhất tính trên cohort đã đủ ngày quan sát (D1 tới Thứ 7, D3 tới Thứ 5) và ghi chú rõ.
- **Khung CHUNG daily · weekly · monthly:** thứ tự, luật bất biến và phần khác nhau theo kỳ ghi ở `.claude/skills/_shared/ua-period-report-structure.md` (**DRAFT — HuongLNQ sẽ sửa; bản sau khi sửa là chuẩn cho cả ba loại**). Monthly chưa dựng.

## 6. Báo cáo hằng ngày theo sản phẩm có sheet event tracking — ĐỌC LẠI SHEET TRƯỚC KHI DỰNG

Leader MKT chốt 04/11/2026: sheet event tracking của đội sản phẩm cập nhật liên tục (event mới, đổi nghĩa, ngừng bắn, tham số mới), nên **mỗi lần trước khi làm báo cáo phải đọc lại**. Sheet khai ở `config/event_tracking_sources.json` (theo sản phẩm; thiếu khối thì báo lỗi, không mượn của sản phẩm khác); công cụ `scripts/event_tracking_check.py` đọc, lưu bản chụp khi sheet đổi và nêu event liên quan phễu đã thay đổi. Bộ dựng `scripts/email_report/paywall_daily.py` tự gọi ở bước đầu và in tóm tắt ra màn hình. Đây là việc của người làm báo cáo, KHÔNG đưa vào báo cáo (Leader MKT chốt 05/11/2026): đọc tóm tắt, dùng nó để hiểu nghĩa event trước khi soạn, và chỉ nêu thay đổi ở lời nhắn cho Leader. Tác vụ định kỳ chạy qua bộ dựng này nên không được dựng báo cáo bằng đường khác. Khi không đọc được sheet, báo cáo vẫn dựng nhưng phải nói rõ ở lời nhắn là lần này chưa đọc lại được. Sheet là bản khai: lệch GA4 thì GA4 là cái app thật sự gửi. Nghĩa event đã kiểm của từng sản phẩm nằm ở `knowledge-base/product/event-tracking.md` của sản phẩm đó. Cách đếm đơn khác nhau theo sản phẩm nên khai ở `config/paywall_touchpoints.json` (khối `orders`, `entry_orders`), không gõ cứng trong bộ dựng.
