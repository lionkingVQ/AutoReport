# UAC Autopilot — cấu trúc vận hành và sổ tay duyệt qua email

> **Loại:** Reference · **Cập nhật:** 15/11/2026 · **Chủ sở hữu:** LuongTD (cấp quyền ghi 05/11/2026; đổi khung, ngân sách tự tăng giảm, test key content 11/11/2026)
> Bộ máy tự vận hành camp Google Ads App (UAC): đọc số → tìm vấn đề → đề xuất → tự sửa camp **trong phong bì đã duyệt**, xin duyệt qua email khi vượt phong bì, ghi sổ mọi thay đổi, tự rút lui khi số xấu. Tài liệu dùng chung cho mọi sản phẩm: KPI, camp được quản và người duyệt của từng sản phẩm nằm trong file khai báo của sản phẩm đó, không nằm ở đây.
> Luật cho người sửa code: `.claude/rules/uac-autopilot.md`. Chính sách quyền ghi: mục "Đề xuất tối ưu hằng ngày + quyền thay đổi trên network" trong skill `ua-paid-ads-specialist`.
> **Nhiều máy (LuongTD 14/11/2026):** không còn một máy chạy cố định — máy nào cũng cài được; sản phẩm chạy trên máy đang GIỮ KHOÁ (GG, MÃ) trên nhánh `autopilot-claims` (gọi tắt "máy giữ khoá"). Cài trên máy mới, xem máy nào đang chạy sản phẩm nào, gỡ: §2.17. Khoá kích hoạt chỉ còn control + người duyệt: code / policy có trong thư mục chạy của máy giữ khoá là áp ngay ở lượt kế, không về SHADOW chờ `KICHHOAT` (§2.15) — và cũng KHÔNG có cổng review nào trong code, nên máy giữ khoá chỉ nên chạy `main` đã review (§2.17).

---

## 1. Cấu trúc chờ LuongTD chốt (P0a, mốc 13/11/2026)

Ở P0a chỉ chốt **cấu trúc**: lớp nào được tự chạy, ai duyệt lớp nào, trần cứng, danh sách ngoại lệ. **Con số cụ thể** (ngưỡng, KPI theo ô, ngân sách) chốt sau giai đoạn shadow, bằng bằng chứng shadow.

### 1.1 Sáu lớp hành động

| Lớp | Gồm những gì | Ai quyết |
|---|---|---|
| **AUTO** | Giảm ngân sách ≤ 20% (tính trên chi thực) · phanh camp chi mà 0 conversion · hoàn **chiều giảm** thay đổi của chính máy · dời ngân sách giữa các camp trong cùng một ô · tăng ngân sách +10% / +20% theo bậc thang khi camp hết ngân sách, CPI dưới min(tCPA, KPI) và dự phóng tháng còn trong phong bì (chỉ Android; +20% cần chất lượng XANH, +10% nhận cả MẤT DỮ LIỆU; có 120 phút để VETO — §2.12) · cắt phần ngân sách không tiêu (`R5_BUDGET_TRIM`) · ép tCPA theo bậc, không dưới sàn; kéo slack ≤ 10% · tCPA tăng ≤ 10% với kết quả ≤ 0,90 × KPI (bật muộn nhất, P3 bước D4) · **từ 11/11/2026:** tạo camp / ad group / ad trong khuôn đã khai (luôn ở trạng thái không chi tiền, 120 phút để VETO) và tạm dừng camp / ad group / ad, trừ "cái cuối cùng" (§2.11) | Máy tự chạy trong phong bì đã kích hoạt |
| **T1** | Vượt trần AUTO nhưng còn trong trần cứng · tCPA trong (0,90; 1,00] × KPI · tạm dừng "cái cuối cùng" (camp đang chạy cuối của ô, ad group đang chạy cuối của camp…) và bật lại camp do máy dừng vì CPI (§2.11) · tạo ngoài khuôn khai báo · tăng ngân sách bị cổng tiền lệ CPI biên chặn, luỹ kế 28 ngày > × 1,5, hoặc bước > 20% (§2.12) · lần đầu chạm vào một camp · mở lại camp người đang giữ · đổi ngược chiều trong 28 ngày · ép bậc volume thấp · tăng hoặc ép ở sản phẩm chưa đo được chất lượng theo camp · lệnh tay của người vượt AUTO | UA phụ trách sản phẩm |
| **T2** | tCPA trong (1,00; 1,10] × KPI · vượt chi luỹ kế tháng ≤ +20% · dồn bù cuối tháng · thử mục tiêu chất lượng · chạy lại sau DỪNG | Leader |
| **T3** | tCPA trong (1,10; 1,20] × KPI · vượt chi +20–30% · đổi chế độ · kích hoạt (`KICHHOAT`) mọi thay đổi control (KPI, trần, camp, đòn bẩy) và người duyệt — đổi code / policy KHÔNG cần kích hoạt: máy tự kiểm rồi áp ở lượt kế (§2.15) · nâng chuẩn KPI tháng (ratchet) | LuongTD (CMO nhận bản sao) |
| **MANUAL** | Ảnh/video mới, geo, ngôn ngữ, network, mục tiêu chuyển đổi · dựng camp mới từ số 0 (máy chỉ nhân bản camp có sẵn) · lệnh tạo khi ô chưa khai `structure` hoặc thiếu media / thiếu ngân sách tối thiểu (máy ghi việc tay kèm số) | Claude viết đề xuất cụ thể, người làm trên giao diện Google Ads |
| **Thay chữ** (LuongTD mở 10/11/2026) | Thay MỘT dòng headline/description của MỘT ad (camp bật `text_assets`) — lớp theo `text_swap.class` (mặc định AUTO = cửa sổ phủ quyết như lệnh tăng; chế độ APPROVE luôn cần DUYET); lần đầu chạm camp → T1 | Như lớp tương ứng (§2.10) |
| **CẤM** | tCPA > 1,2 × KPI · bước vượt trần cứng · **xoá** bất kỳ thực thể nào (camp, ad group, ad, asset — muốn gỡ thì tạm dừng) · tải ảnh/video mới · đổi chiến lược bid, goal, conversion action, kể cả qua nhân bản · nhân bản tín hiệu audience · bật lại camp / ad group test đã đóng · ngân sách dùng chung · chấp nhận recommendation · cài đặt tài khoản · camp ngoài danh sách cho phép hoặc của sản phẩm khác · lệch tiền tệ · ghi từ máy không giữ khoá (GG, MÃ) (`NOT_CLAIM_HOLDER`) · ghi qua Codex, MCP, hoặc phiên Claude tự ý (lệnh tay của người ở chính lượt đó qua `google_ads_update.py --manual-order <handle>` là T1, không phải CẤM) | Không ai — máy từ chối kể cả khi đã duyệt |

- **Ô** = sản phẩm × thị trường × nền tảng × mục tiêu, dùng chung một KPI, khai trong file khai báo autopilot của sản phẩm. Một camp thuộc đúng một ô.
- Lớp được tính theo **vượt chi luỹ kế sau hành động**, không theo từng hành động riêng.
- Camp có token `_anhdm_` trong tên chỉ được đổi ngân sách và bật/tắt (theo bảng quyền của skill `ua-paid-ads-specialist`).
- iOS ở bản đầu chỉ đề xuất, không tự chạy.

### 1.2 Ai duyệt

| Tier | Người duyệt | Lấy từ đâu |
|---|---|---|
| T1 | UA phụ trách sản phẩm | Handle khai trong file khai báo autopilot của sản phẩm, đối chiếu cột "Project phụ trách" ở `config/team-roster.md` |
| T2 | Leader | Như trên; người ở tier cao hơn duyệt thay được tier thấp hơn |
| T3 | LuongTD | Người duyệt TOÀN CỤC `approval_people.super_approvers` của `config/autopilot_core.json` (gộp vào T3 mọi sản phẩm); CMO nhận bản sao |

**Danh bạ người duyệt = danh bạ HỢP NHẤT** (từ 15/11/2026, `config.load_unified_approvers`): danh bạ của máy `.secrets/uac-autopilot/approvers.json` (không lên git, mỗi máy một bản, có thể không có) ∪ danh bạ chung `config/autopilot_people.json` (có commit). Hai điểm cần biết:

- **Email của một người = GỘP cả hai nguồn**, không thay thế nhau: LuongTD khai 2 địa chỉ ở file chung thì mọi máy đều có đủ 2, dù danh bạ của máy chỉ ghi 1. Danh bạ hợp nhất dùng cho MỌI việc: xác minh người gửi lệnh, mọi người nhận thư (đề xuất, cảnh báo, thư kích hoạt, mã lệnh tay, tổng tuần, thư ngày, phiếu test), preflight. Địa chỉ được ghi tên trong danh bạ (vd hộp gmail của LuongTD) được nhận lệnh dù ngoài domain công ty — chỉ đúng địa chỉ đó, không mở cả domain; chữ ký DKIM/SPF, luồng thư và mã vẫn kiểm như mọi thư. Vì vậy email trong file chung quyết ai trả lời thư được tính là người duyệt: **sửa file này phải review như sửa quyền**.
- **Bậc duyệt:** người có tên trong danh bạ của máy giữ bậc / sản phẩm ghi ở đó (vẫn kẹp theo bậc trong control, §2.2). Người CHỈ có ở file chung lấy bậc theo control: người duyệt toàn cục = T3 mọi sản phẩm; có bậc trong control = bậc đó cho sản phẩm này; không có bậc = chỉ nhận thư. Máy không có danh bạ riêng thì domain công ty lấy từ policy `approval.company_domains` (hiện `eupgroup.net`).

Sổ chỉ lưu handle, không lưu địa chỉ.

**Người duyệt và người luôn được Cc TOÀN CỤC (LuongTD chốt 11/11/2026):** khai MỘT lần ở `config/autopilot_core.json` → `approval_people` `{"super_approvers": [handle…], "always_cc": [handle…]}` (hiện cả hai là LuongTD), không khai lại trong từng control. Lúc nạp control, engine gộp `super_approvers` vào `approver_tiers.T3` HIỆU LỰC (`scripts/autopilot_core/people.merge_uac_tiers`): G22, `run._tier_ok`, `TIEPTUC`/`KICHHOAT`, thư kích hoạt và `approvers_sha` đều thấy họ — duyệt mọi sản phẩm × engine × bậc, kể cả `KICHHOAT` và nâng KPI. Control vẫn nên ghi LuongTD ở T3 cho dễ đọc; việc gộp là idempotent. `always_cc` được Cc MỌI thư autopilot; riêng thư mã xác nhận 6 số chỉ tới người yêu cầu, người `always_cc` nhận thư báo riêng không có mã (§2.5). Cả khối vào `global.approval_people` → `policy_sha` (từ 14/11/2026 chỉ là mã kiểm toán): đổi `always_cc` áp ngay ở lượt kế; `super_approvers` còn băm vào mã KHOÁ `approvers_sha` nên đổi = mọi sản phẩm UAC (và ASA) về SHADOW tới `KICHHOAT`; khối sai / file chung hỏng = mọi network DỪNG và không ai duyệt toàn cục (fail-closed). Muốn DUYỆT qua thư, người trong khối phải có trong danh bạ hợp nhất (danh bạ của máy hoặc `config/autopilot_people.json`); nếu có tên trong danh bạ của máy thì ở đó phải là `max_tier` T3, `products: ["ALL"]`, không thì `preflight` báo. Email để Cc = gộp hai nguồn; người `always_cc` thiếu email ở cả hai → thư VẪN gửi, `preflight` + báo cáo ghi P1 "chưa Cc được <handle>".

### 1.3 Trần cứng và hạn mức

| Loại | Mức | Đổi được không |
|---|---|---|
| tCPA tối đa | ≤ 1,2 × KPI CPI | **Không** — hằng số trong công cụ ghi |
| Mỗi bước ngân sách | ≤ 50% | **Không** |
| Mỗi bước tCPA | ≤ 20% | **Không** |
| tCPA máy tự đặt | ≤ 0,90 × KPI; **không bao giờ tự đặt tCPA = KPI** | Chỉ qua kích hoạt |
| Luỹ kế 28 ngày | tCPA ±15% (AUTO), ±25% (tổng); ngân sách ×1,5 (AUTO), ×2 (tổng) | Chỉ qua kích hoạt |
| Nhịp đổi | ≤ 1 thay đổi/camp/ngày · ≤ 5/sản phẩm/ngày · ≤ 10/tài khoản quảng cáo/ngày · ≤ 2 lần đổi tCPA/camp/14 ngày · ≤ 40% camp được quản bị đổi trong 3 ngày | Chỉ qua kích hoạt |

Từ 11/11/2026 ngân sách luỹ kế 28 ngày × 2,0 (so ngân sách thấp nhất 28 ngày) và tổng ngân sách ngày các camp đang chạy của ô ≤ 1,5 × ngân sách ngày bình quân ô là **hằng số trong công cụ ghi** (không đổi được), cùng các trần của đổi khung và test (§2.11, §2.13). Tăng ngân sách theo luật mới ở §2.12: hết ngân sách + CPI dưới min(tCPA, KPI), bước +10% / +20%, tự hoàn khi chi phí cho install **thêm** (CPI biên) vượt KPI. Mốc "ngân sách thấp nhất 28 ngày" của công cụ ghi gộp cả giá trị trước trên sổ máy (đã kiểm chữ ký); sổ công cụ ghi của một tháng trong 28 ngày bị mất mà sổ máy có lệnh ghi tháng đó → từ chối tăng / bật (đọc lỗi = từ chối; giảm không bị chặn). Lệnh bật / gia hạn thực thể máy tạo hay test cũng phải trong phong bì LTV/CAC (kế hoạch × min(1, k)) như tăng ngân sách — vượt → T2.

### 1.4 Danh sách ngoại lệ

Ở giai đoạn "duyệt rồi chạy" (P2) **mọi** lệnh ghi đều cần duyệt, trừ:

| Ngoại lệ | Vì sao |
|---|---|
| **Phanh**: camp chi mà 0 conversion → ngân sách về mức an toàn | Chờ duyệt là mất tiền thật |
| **Hoàn chiều giảm** thay đổi của chính máy | Chỉ trả về giá trị cũ, làm giảm chi |
| Lệnh `DUNG` | Ai trong domain công ty cũng gửi được, không cần mã |

Lệnh hoàn **làm tăng chi** không thuộc ngoại lệ: phân lớp như một lệnh tăng.

### 1.5 Lịch chạy (giờ Việt Nam)

| Giờ | Việc |
|---|---|
| Thứ Hai 09:00 (thử lại 09:10, 09:20) | Kéo **số asset của tuần** (hiệu quả từng asset 7 ngày, nội dung + trạng thái duyệt, ad strength, gợi ý của Google — chỉ đọc). Dùng để chẩn đoán asset yếu và viết brief xoay asset. Lượt thử lại chỉ kéo phần còn thiếu |
| Thứ Hai 09:30 | Xuất bản sổ đã làm sạch (tháng trước + tháng này, không email, không mã) vào `knowledge-base/actions/uac-autopilot/` — nguồn cho báo cáo UA tuần và learning loop |
| Thứ Hai 09:40 (thử lại 09:50, 09:55) | Gửi **thư tổng tuần** cho từng người duyệt: "bạn đã duyệt …" trong 7 ngày qua (mỗi người một thư, mỗi tuần một lần). Gửi lỗi cho một người không chặn thư của người khác; lượt thử lại chỉ gửi người chưa nhận |
| **10:00 mỗi ngày, kể cả T7, CN** | Lượt chính (tự **kéo số Google Ads** trước khi phân tích): đọc lệnh DỪNG → kiểm kết nối Google Ads → kéo số (kể cả cấu hình conversion) → kiểm toàn vẹn dữ liệu → chẩn đoán → lập kế hoạch → chạy ngay lệnh giảm, phanh, hoàn chiều giảm và lệnh đã duyệt → gửi email tổng hợp + email xin duyệt (kèm danh sách AUTO tăng đang chờ; hạn VETO = 120 phút sau khi thư được gửi, in giờ cụ thể trong thư, thường 12:05–12:20) |
| 10:30–18:00, 30 phút/lần | Đọc thư trả lời → chạy lệnh đã duyệt trong khung giờ |
| 12:00 | Chạy lệnh AUTO **tăng** đã qua 120 phút mà không ai VETO. Hạn VETO tính từ lúc thư được gửi (lượt 10:00 kéo số xong mới gửi, nên hạn thường là 12:05–12:20) — lệnh chưa tới hạn lúc 12:00 chạy ở lượt đọc thư 30 phút đầu tiên sau hạn (vá 10/11/2026) |
| 13:30 | Làm mới nhịp chi, phanh, hoàn + đối soát (không kéo số mới) |
| **Thứ Năm 13:45 (1 lần/tuần)** | Kéo **chất lượng user** (GA4) của tuần T2–CN vừa xong (và tuần trước đó nếu còn thiếu) rồi chấm lại; chất lượng ĐỎ/VÀNG do traffic thì ghi đề xuất hoàn các lần tăng liên quan (không tự ghi Google ở lượt này). Chạy ở phút riêng, không trùng lượt 13:30 |
| 18:00 | Chỉ nhịp chi và phanh |

- Lệnh **tăng** (kể cả lệnh đã duyệt và lệnh hoàn làm tăng chi) chỉ chạy 10:00–17:00 từ thứ Hai tới thứ Sáu, không chạy T7, CN và ngày lễ (`global.holidays`); ngoài khung thì chờ tới khung kế tiếp. Riêng lệnh **AUTO tăng** (không ai duyệt, chỉ có cửa sổ VETO) chặt hơn: chỉ thứ Hai tới thứ Năm (không tự tăng thứ Sáu, vì cuối tuần không có người trực để VETO/HOAN — `global.no_auto_increase_weekdays`) và không tự tăng trong 2 ngày cuối tháng. Giảm, phanh, dừng, hoàn chiều giảm chạy mọi lúc. Thay chữ quảng cáo không đổi chi nên không theo khung giờ này; lịch đóng băng loại "chặn mọi thay đổi" vẫn chặn nó.
- Lịch đóng băng mùa vụ lấy từ `config/seasonal_calendar.json`, theo hai loại mốc:
  - **Mốc chung của thị trường** (ví dụ ngày lễ) áp cho MỌI sản phẩm — danh sách loại mốc này khai ở `freeze_calendar_shared_kinds` trong `config/uac_autopilot.json` (mục chung).
  - **Mốc riêng ngành** (ví dụ kỳ thi) chỉ áp cho sản phẩm nào ghi đúng tên mốc đó trong `season_events` của file khai báo camp của sản phẩm. Sản phẩm không ghi thì không bị đóng băng theo lịch của ngành khác.
- Máy tắt lúc 10:00 thì chạy ngay khi bật lại và người cài đã đăng nhập (Windows: task chạy theo phiên đăng nhập; Mac: chạy bù mốc đã lỡ khi đăng nhập lại trong ngày — §2.17); lỗi thì tự chạy lại sau 20 và 60 phút. Không thấy lượt 10:00 xong trước 11:30 → email cảnh báo. Email tổng hợp ngày chỉ gửi **một lần mỗi ngày**: lượt chạy lại không gửi trùng, đề xuất đã ghi không ghi và không xin duyệt lần hai.
- Cấu hình cấp tài khoản (cài đặt camp, cấu hình conversion, nhóm asset) kéo **một lần mỗi tài khoản mỗi ngày** cho mọi sản phẩm dùng chung tài khoản đó; sản phẩm chạy sau thấy đã kéo xong thì bỏ qua. Số theo ngày (chi, install, lịch sử thay đổi) vẫn kéo riêng từng sản phẩm vì mỗi sản phẩm có sổ độ phủ riêng.
- **Thứ Hai 11:20 — learning loop tuần** `autopilot--google-ads--all` (`scripts/autopilot_core/loop_job.py --network GG`, cài cùng `run.py install`): `loop.py run`; chạm ngưỡng nén thì thêm `distill-prepare`; tuần ISO chẵn thêm `measure` (các đợt từ 28 ngày trước); tuần ISO chia hết cho 4 thêm `audit`. Chỉ máy giữ khoá (GG, LOOP) chạy thật — `install` tự xin khoá này khi còn trống, không giành của máy khác — và chấm MỌI sản phẩm GG: sổ của chính máy + bản xuất đã làm sạch trong bản sao `mirror/GG/<MÃ>/` của máy khác (chỉ đọc; bản sao trễ bao lâu: §2.17 "Bàn giao sổ"); máy khác chỉ in kế hoạch. Trạng thái loop của context này (`ledger.csv`, `loop_state.json`, `aggregates.json` — file ĐANG theo dõi trong git) do máy giữ khoá LOOP ghi; chỉ người vận hành máy đó commit chúng, máy khác không sửa/commit (§2.17 "File máy ghi trong repo").
- **Một sổ lịch với ASA Autopilot trên mỗi máy** (`scripts/autopilot_core/schedule.py`): UAC giữ nguyên giờ ở bảng trên, ASA lệch phút (10:05, đọc thư :10/:40, 13:35 thứ Năm, 14:55, 18:05, xuất sổ 09:15, loop 11:50). `install` (và bước tự làm mới lịch sau pull) từ chối đăng ký nếu có job của hai engine trùng phút (kể cả khi đổi `global.quality.weekly_run`; sau pull thì giữ lịch cũ và báo lỗi). Phần kéo số của hai engine đi qua MỘT khoá chung (`.autopilot-runtime/pull.lock`): lượt sau chờ lượt trước kéo xong; chờ quá 45 phút = kéo hỏng → cổng toàn vẹn trượt → chỉ giảm. Sau khi lượt QUALITY xong (RUN_DONE), máy giữ khoá gửi biên nhận máy-đọc `[AUTOPILOT-NHIP] <MÃ> GG QUALITY <ngày>` tới chính hộp thư của máy, Cc người `always_cc` (máy canh đọc hộp của họ).

**Chất lượng user (R1, R3) — kiểm 1 lần/tuần** (LuongTD chốt 07/11/2026: kiểm hằng ngày tốn quá nhiều dữ liệu quét)

- **Đo gì:** người cài trong một tuần (thứ Hai → Chủ nhật) có quay lại app sau 1 ngày (R1) và sau 3 ngày (R3) không, so với 8 tuần trước của chính camp đó. Lượt tuần không kéo R7: muốn có R7 cho báo cáo thì chạy một lượt bù riêng (số R7 đã có không bị lượt tuần xoá).
- **Khi nào có số:** muốn biết R3 của người cài Chủ nhật phải đợi tới thứ Tư; dữ liệu GA4 của thứ Tư về trưa thứ Năm. Vì vậy máy kéo số của tuần vừa xong vào **thứ Năm 13:45** (đổi thứ/giờ ở `config/uac_autopilot.json` → `global.quality.weekly_run`; không được sớm hơn thứ Năm 13:30). Nếu R3 của một ngày trong tuần vẫn trống, hoặc bằng 0 ở ngày đông người (dấu hiệu bảng GA4 về trễ), máy coi tuần đó **chưa có số** và kéo lại.
- **Kết luận áp bao lâu:** kết luận XANH / VÀNG / ĐỎ của một tuần áp cho **mọi ngày** tới khi tuần sau được kéo (thứ Năm tuần sau). Email ngày luôn ghi rõ "chấm trên cohort tuần dd/mm–dd/mm".
- **Thiếu số thì sao:** lượt kéo thứ Năm hỏng → máy tự thử lại lúc 14:05 và 14:45. Cả ba lần đều hỏng → từ **thứ Sáu**, khi tuần vừa xong đã là BẮT BUỘC, cổng toàn vẹn trượt → máy **chỉ được giảm**, không tăng, tới lượt thứ Năm tuần sau; lượt đó kéo luôn cả tuần bị lỡ. Tức là một lần hỏng trọn ngày thứ Năm = khoảng một tuần chỉ giảm. Muốn có số sớm hơn thì người chạy `pull --backfill` trên máy giữ khoá. Thứ Hai → thứ Năm (trước lượt kéo) máy dùng tuần trước nữa — đó là tuần mới nhất có thể có.
- **ĐỎ sau một lần tăng:** máy quy lỗi cho lần tăng khi (a) tuần bị chấm ĐỎ nằm trong 7 ngày sau lần tăng, hoặc (b) lần tăng được làm lúc kết quả của tuần vừa xong **còn chưa có** (thứ Hai → sáng thứ Năm tuần kế tiếp): tăng mà chưa thấy tuần đó thì tuần đó ĐỎ vẫn phải hoàn. Tăng từ thứ Sáu trở đi (đã thấy kết quả tuần trước) thì tuần trước không bị tính. Nhiều lần tăng liên tiếp trên cùng camp → máy gom thành **một** lệnh hoàn từ mức đang chạy về mức trước lần tăng đầu tiên.
- **Chi phí:** một lượt tuần của sản phẩm lớn nhất quét ≈ 28 GiB (trần 35 GiB/lượt), thay cho ≈ 118 GiB/tuần khi kéo hằng ngày.
- **Tỉ lệ gắn GA4/Google — chỉ dùng tương quan** (LuongTD chốt 12/11/2026: "số để đánh giá user quality theo nguồn chỉ có thể tính tương quan, vì không thể tracking chính xác"). Cổng toàn vẹn vẫn tính tỉ lệ người GA4 gắn về camp ÷ install Google của camp trên cùng tuần chấm, nhưng ở chế độ mặc định `integrity.ga4_ratio_mode: "correlational"` dải cũ 0,85–1,05 **không còn chặn** — báo cáo chỉ in để tham khảo ("tỉ lệ gắn GA4/Google: 0,61 — chỉ dùng tương quan"), và kết luận chất lượng của camp ngoài dải có ghi chú "chỉ mang tính tương quan". Phép này chỉ trượt khi tỉ lệ của một camp **sụt** dưới `ga4_ratio_collapse_x` (0,5) × trung vị tỉ lệ của chính camp đó ở tối đa 4 tuần đủ ngày liền trước (dấu hiệu gắn GA4 hỏng); camp dưới 100 install/tuần bỏ qua; chưa có tuần nền → qua, có ghi chú. Thiếu bảng GA4 hay tuần thiếu ngày vẫn trượt như cũ. Tỉ lệ gắn camp thấp (< `quality.attach_rate_min`) vẫn lùi về chất lượng cấp ô, nhưng ô không có số thì máy dùng chất lượng GA4 của chính camp (ghi rõ tương quan), không tự chặn lệnh. Sản phẩm muốn luật cũ thì đặt `"absolute"` trong khối của mình (chỉ được siết, không được nới); đổi khoá = đổi policy: áp ở lượt kế của máy giữ khoá khi commit có trong thư mục chạy, sổ ghi `POLICY_UPDATE` (§2.17).

### 1.6 Learning loop hai tầng

| Tầng | Nhịp | Học gì | Giới hạn |
|---|---|---|---|
| **Vòng ngắn** (trong engine) | Mỗi ngày | Mỗi phán quyết sau thay đổi (GIỮ / BIÊN / HOÀN) cập nhật bộ nhớ camp: độ nhạy volume theo tCPA, sàn tCPA đã thử, điểm bão hoà ngân sách, tỉ lệ trúng của từng luật | Bộ nhớ suy ra từ sổ, tái lập được; **không tự nới trần** |
| **Vòng dài** (learning loop, context `autopilot--google-ads--all` theo sản phẩm) | Mỗi tuần | Chấm mọi hành động đã đủ cửa sổ, rút bài học vào playbook của sản phẩm, đề xuất chỉnh tham số | Đề xuất ra dạng commit, phải được review và gộp vào `main` TRƯỚC khi tới thư mục chạy: engine không kiểm commit đã review — đổi policy / code áp ở lượt kế của máy giữ khoá (`POLICY_UPDATE` / `ENGINE_UPDATE` + tự kiểm, §2.17); đổi control phải `KICHHOAT`. Mở AUTO cho một luật cần ≥ 8 bước có bằng chứng và verifier đã được LuongTD duyệt |

### 1.7 Những gì LuongTD cần chốt trước 13/11

1. Sáu lớp ở §1.1 (đặc biệt: những gì được vào AUTO khi tới P3).
2. Người duyệt từng tier ở §1.2.
3. Ba trần cứng ở §1.3.
4. Danh sách ngoại lệ ở §1.4.

Chốt bằng một dòng trong sổ điều chỉnh của skill `ua-paid-ads-specialist` (ở P0a chưa có email kích hoạt). Từ P0b, mọi thay đổi control / người duyệt đi qua `KICHHOAT` (code / policy: §2.15).

---

## 2. Sổ tay cho người duyệt (không cần biết code)

### 2.1 Các email bạn sẽ nhận

| Tiêu đề | Ý nghĩa | Bạn cần làm |
|---|---|---|
| `[UAC-DUYET] <MÃ> <dd/mm> — n đề xuất` | Máy muốn làm n thay đổi vượt quyền tự quyết. Mỗi dòng có camp, giá trị trước → sau, lý do kèm số, kỳ vọng, ngày đánh giá, điều kiện hoàn, tier cần duyệt, mã hành động `GA-<MÃ>-<YYYYMMDD>-<nn>` và mã xác nhận 10 ký tự | Trả lời bằng lệnh (§2.2) hoặc câu tự nhiên (§2.9). Không trả lời = không làm |
| `<Tên sản phẩm> UAC Autopilot [DDMM]` | Báo cáo ngày: chi vs nhịp, CPI vs KPI, chế độ từng nhóm camp, đã chạy gì (kèm mã HOAN), đã tự hoàn gì, AUTO đang chờ (hạn VETO), chất lượng user, camp đang đóng băng | Đọc. VETO hoặc HOAN nếu không đồng ý |
| Biên nhận thực thi | Một thay đổi vừa chạy và đã đọc lại khớp | Lưu để đối chiếu; muốn trả lại thì `HOAN` |
| Cảnh báo P1 | Máy đã DỪNG hoặc gặp chuyện cần người: đọc lại lệch, đối soát lệch, phanh, chất lượng ĐỎ, xung đột với người sửa tay, token hỏng, hộp thư bot hỏng (`MAILBOX_UNAVAILABLE`, §2.16) | Đọc ngay; máy đã tự dừng ở trạng thái an toàn |
| Tổng tuần "bạn đã duyệt …" | Danh sách việc bạn đã duyệt trong tuần | Báo ngay nếu có dòng bạn không làm |
| `[UAC-KICH-HOAT] <MÃ> — thay đổi cấu hình cần đọc (thư 1/2)` + `[UAC-DUYET] <MÃ> — mã kích hoạt (thư 2/2)` (người T3 hiệu lực — gồm người duyệt toàn cục `approval_people.super_approvers`; Cc người `always_cc`) | Thư 1/2: mã KHOÁ (control, người duyệt — 12 ký tự đầu, trước → nay, ĐỔI/giữ nguyên; chỉ phần này cần KICHHOAT) + mã kiểm toán (engine, policy — thông tin, đã áp ngay), người duyệt hiệu lực + thêm/bớt so với lần kích hoạt trước, commit của máy — không có mã. Thư 2/2: mã một lần, hạn 24 giờ (§2.15) | Đọc thư 1/2 rồi trả lời thư 2/2 bằng `KICHHOAT <MÃ> <mã>` nếu đồng ý |
| `[UAC-XAC-NHAN] <MÃ> — mã xác nhận lệnh tay` | Mã 6 số cho MỘT lệnh tay bạn vừa xin (camp, trước → sau), chỉ gửi tới email của chính bạn (thư riêng, không Cc ai), hạn 30 phút | Dùng mã khi chạy lệnh tay (§2.5). Không phải bạn xin: trả lời `DUNG <MÃ>` |
| `[UAC-LENH-TAY] <MÃ> — <handle> xin mã lệnh tay (thư báo, không có mã)` (người `approval_people.always_cc`) | Ai xin mã lệnh tay, camp, trước → sau — KHÔNG có mã. Không gửi khi chính người `always_cc` xin mã | Đọc; không phải lệnh hợp lệ thì trả lời `DUNG <MÃ>` |
| Phiếu test (trả lời thư `TEST` của bạn; Cc người có bậc T2 trở lên cả trong danh bạ người duyệt của máy lẫn trong control hiệu lực, cộng người `always_cc` ở điểm gửi — mã chỉ người gửi `TEST` dùng được) | Máy hiểu yêu cầu test thế nào: cách tách, ngân sách, số ngày, tiêu chí thắng/thua có số, ngày Google tự dừng camp test, chữ + ảnh/video sẽ dùng, cảnh báo, mã xác nhận (§2.13). Hộp thư bot hỏng ở lượt đó → phiếu chưa gửi, lượt sau gửi | Người đã gửi `TEST` trả lời `DUYET <mã test> <mã>` hoặc "đúng" trong 72 giờ; không trả lời = không mở |
| `[UAC-BAN-GIAO] <MÃ> — đổi hộp thư nhận lệnh` (người nhận thư ngày, Cc `always_cc`; từ 15/11/2026) | Sản phẩm vừa chuyển sang máy khác: từ nay trả lời vào hộp <địa chỉ>; thư cũ từ hộp của máy trước KHÔNG còn hiệu lực (§2.2, §2.17). Mỗi lần bàn giao gửi một lần | Từ nay trả lời / gửi `DUNG` vào hộp mới |
| Thư "Đã hiểu: … — đã làm: …" / thư hỏi lại "Máy chưa chắc … Trả lời MỘT số" (trong luồng thư bạn vừa trả lời bằng câu tự nhiên) | Máy báo lại nó hiểu câu của bạn thành việc gì và đã làm gì; chưa chắc thì CHƯA LÀM và hỏi lại bằng lựa chọn đánh số, hoặc xin "đúng" (§2.9) | Đọc; trả lời một số / "đúng" / "không" nếu máy hỏi; "hoàn lại" nếu máy hiểu sai |

**Ai nhận thư nào** (quy tắc LuongTD 11/11/2026: To = người phụ trách UA + Leader MKT, Cc = NinhLT + LuongTD — 4E: To PhuongTTT1, AnhDH; MA: To TrungDT, DuongPA, AnhBTN; `t3_cc` để trống vì NinhLT đã nhận mọi thư):

- Thư đề xuất / biên nhận / "Đã hiểu" / hỏi lại: To = `recipients.to`, Cc = `recipients.cc` (+ `t3_cc` với mục T3).
- Cảnh báo và **thư ngày**: Cc = `recipients.cc` + `t3_cc` (trước 11/11/2026 thư ngày bỏ qua `t3_cc` mà không báo).
- MỌI thư autopilot còn được Cc người `approval_people.always_cc`, thêm ở MỘT điểm gửi (`run.GmailMailClient.send`; hộp thư giả của selftest làm y như vậy). Ngoại lệ: thư mã xác nhận lệnh tay `[UAC-XAC-NHAN]` gửi `private` (chỉ người ra lệnh, không Cc); người `always_cc` nhận thư báo riêng `[UAC-LENH-TAY]` không có mã.
- Biên nhận máy-đọc `[AUTOPILOT-NHIP]` gửi tới ĐỊA CHỈ THẬT của hộp thư bot (`send_email.mailbox_address` — Gmail profile), không tới danh tính bot của Google Ads.

### 2.2 Lệnh trả lời

Trả lời **ngay trên luồng thư** máy gửi, từ email công ty. Gõ lệnh ở **đầu thư** (phần trên nội dung trích dẫn), **mỗi dòng một lệnh**, tối đa 5 lệnh mỗi thư, viết không dấu đúng như dưới. Sản phẩm bật `approval_nl` thì có thể viết câu tự nhiên thay cho cú pháp (§2.9); cú pháp dưới đây vẫn luôn dùng được.

| Lệnh | Tác dụng | Ví dụ |
|---|---|---|
| `DUYET <id> <mã>` | Duyệt một đề xuất | `DUYET GA-XX-20261112-03 7K2QH9MZ4D` |
| `TUCHOI <id> <lý do>` | Từ chối; máy không đề xuất lại việc đó trong 7 ngày | `TUCHOI GA-XX-20261112-03 đang chạy event` |
| `VETO <id>` | Chặn một lệnh AUTO tăng / thay chữ đang chờ (trước hạn in trong thư — 120 phút sau khi thư được gửi) | `VETO GA-XX-20261112-05` |
| `HOAN <id> <mã>` | Trả một thay đổi đã chạy về giá trị cũ | `HOAN GA-XX-20261110-01 Q8M3ZP1KTA` |
| `DUNG <MÃ>` hoặc `DUNG ALL` | Dừng ngay sản phẩm đó / tất cả — **mọi network** (Google Ads + Apple Ads). Không cần mã | `DUNG ALL` |
| `DUNG <MÃ> GG` · `DUNG <MÃ> ASA` · `DUNG ALL GG` | Chỉ dừng **một network**: `GG` = Google Ads (máy này), `ASA` = Apple Search Ads. `DUNG GG` (không mã) = `DUNG ALL GG`. Từ thứ hai không phải tên network → không phải lệnh | `DUNG XX GG` |
| `DUNG HOAN <MÃ>` | Dừng + trả lại các lần tăng của máy trong 7 ngày | `DUNG HOAN XX` |
| `TIEPTUC <MÃ> <mã>` | Cho chạy lại sau khi dừng (cần T2) | `TIEPTUC XX 4HZ8Q2MV1P` |
| `KICHHOAT <MÃ> <mã>` | Kích hoạt cấu hình mới (chỉ T3 — LuongTD; §2.15) | `KICHHOAT XX 9TQ2M7ZK5B` |
| `TEST <MÃ> GG <THỊ_TRƯỜNG> <chủ đề> …` | Yêu cầu test một key content (từ 11/11/2026). Máy trả phiếu, chưa mở gì (§2.13) | `TEST XX GG M1 "AI" 15% 21 ngày chữ: "AI Kaiwa"` |
| `DUYET <mã test> <mã>` · `TUCHOI <mã test>` · `HOAN <mã test> <mã>` | Xác nhận phiếu test (chỉ người đã gửi `TEST`) · bỏ phiếu · dừng test giữa chừng (tạm dừng mọi thực thể của test). Mã test có đuôi số 9000–9999 | `HOAN GA-XX-20261112-9001 Q8M3ZP1KTA` |

`XX` và các mã trong ví dụ là minh hoạ; dùng đúng mã in trong email.

**Lưu ý:**
- Mã hết hạn sau 24 giờ và chỉ dùng được một lần.
- Trả lời vào hộp thư của máy ĐANG giữ khoá sản phẩm. Mỗi máy chạy có thể dùng hộp riêng và chỉ đọc hộp của mình. Hộp đúng nằm ở dòng "trả lời DUNG vào hộp <địa chỉ>" của thư ngày MỚI NHẤT; `python scripts/autopilot_core/claims.py status` cũng liệt kê hộp của từng máy. `DUNG ALL` gửi vào một hộp chỉ tới các sản phẩm chạy trên máy đọc hộp đó — muốn dừng hết thì gửi vào mọi hộp đang chạy.
- **Sau khi sản phẩm chuyển máy** (§2.17), máy mới gửi MỘT thư `[UAC-BAN-GIAO] <MÃ> — đổi hộp thư nhận lệnh` nêu hộp mới. Từ đó:
  - thư cũ (gửi từ hộp của máy trước) KHÔNG còn hiệu lực, mã do máy cũ cấp không dùng được — dùng thư và mã do máy mới gửi;
  - lỡ gửi `DUNG` vào hộp máy cũ: máy cũ chỉ chuyển tiếp được khi nó còn chạy sản phẩm khác dùng chung hộp đó. Khi đó nó trả lời bạn kèm hộp mới (cảnh báo P1 `HANDED_OVER_STOP`) và ghi yêu cầu dừng lên nhánh khoá; máy đang giữ dừng sản phẩm ở lượt kế (cảnh báo P1 `STOP_RELAYED`). Máy cũ đã gỡ hết thì không ai đọc hộp đó;
  - không chắc thư tới đâu: gửi lại `DUNG` vào hộp mới, hoặc trên máy bất kỳ có repo chạy `python scripts/autopilot_core/claims.py stop --network GG --product <MÃ> --reason "<lý do>" --yes` (cần mạng + quyền push lên GitHub; ghi yêu cầu dừng lên nhánh khoá, máy đang giữ dừng ở lượt kế — cả UAC và ASA đọc yêu cầu này ở đầu mỗi lượt; đổi `--network ASA` cho ASA).
- Duyệt chỉ có hiệu lực nếu kế hoạch hôm đó **vẫn** sinh ra đúng thay đổi đó theo cùng chiều; số đã đổi thì máy bỏ đề xuất cũ và gửi đề xuất mới.
- Không chuyển tiếp (forward) email duyệt cho người khác trả lời thay; máy chỉ nhận thư từ người có tên trong danh sách duyệt và đủ tier.
- Quyền theo control (`TIEPTUC` / `KICHHOAT` từ 11/11/2026; mọi lệnh khác từ 12/11/2026): mọi lệnh trừ `DUNG` — `DUYET` / `TUCHOI` / `VETO` / `HOAN` / `TIEPTUC` / `KICHHOAT`, kể cả đổi mức bằng câu tự nhiên — ngoài bậc trong danh bạ hợp nhất (§1.2 — danh bạ của máy nếu có tên ở đó), người gửi phải có bậc đủ (`TIEPTUC` ≥ T2, `KICHHOAT` T3) trong `approver_tiers` HIỆU LỰC của control (đã gộp người duyệt toàn cục, §1.2). Chỉ có trong danh bạ → từ chối `TIER_TOO_LOW`; thiếu control → từ chối. `DUNG` nhận từ mọi địa chỉ thuộc domain công ty và mọi địa chỉ có tên trong danh bạ hợp nhất (§1.2); `DUNG HOAN` của người ngoài control chỉ DỪNG, không hoàn.
- Hộp thư bot dùng chung nhiều sản phẩm (từ 12/11/2026): lệnh nhắm sản phẩm khác bị bỏ qua im lặng (ghi chú P3 `OTHER_PRODUCT`) — trừ thư DỪNG nhắm sản phẩm máy này đã bàn giao cho máy khác: chuyển tiếp như trên (từ 15/11/2026). `DUNG ALL` và "dừng tất cả sản phẩm" vẫn áp mọi sản phẩm.
- Xác minh người gửi (từ 12/11/2026): chỉ tin header Authentication-Results trên cùng, đọc theo từng phương thức; mọi `fail` tường minh, hơn một kết quả spf/dmarc, chữ ký DKIM không pass của domain người gửi, header mơ hồ/sai khuôn hoặc thiếu tên máy nhận ⇒ từ chối.
- Không nhờ Claude soạn hay gửi thư duyệt thay bạn: hệ thống chặn việc đó.

### 2.3 Tình huống thường gặp

| Bạn muốn | Làm gì |
|---|---|
| Dừng gấp mọi thứ | Gửi `DUNG ALL` (trả lời bất kỳ email nào của máy) — các máy dùng hộp khác nhau thì gửi vào hộp của TỪNG máy đang chạy (§2.2) |
| Trả lại một thay đổi | `HOAN <id> <mã>` lấy từ biên nhận hoặc báo cáo ngày |
| Giữ một camp, không cho máy đụng | Gắn nhãn `claude-hold` cho camp trên Google Ads |
| Trả camp lại cho máy sau khi bạn tự chỉnh | Gắn nhãn `claude-release` (bỏ `claude-hold` nếu có) |
| Tự sửa trên giao diện | Cứ sửa. Sửa ngân sách / tCPA / trạng thái → máy đóng băng đòn bẩy đó 14 ngày, đòn kia 3 ngày. Sửa asset hoặc ad group → máy khoá tCPA 3 ngày. Đặt giá trị ngoài dải chính sách → máy thôi đụng camp đó tới khi gắn `claude-release`. Máy **không bao giờ** sửa ngược giá trị người đặt |
| Chạy lại sau khi dừng | `TIEPTUC <MÃ> <mã>` (Leader) |
| Tự ra một lệnh tay qua công cụ ghi (đổi tCPA / ngân sách / bật-tắt một camp) | Xin mã 6 số rồi chạy lệnh tay trong 30 phút (§2.5) |
| Xem máy nào đang chạy sản phẩm nào | `python scripts/autopilot_core/claims.py status` (§2.17) |
| Chuyển sản phẩm sang máy khác | Máy cũ `uninstall --yes`, rồi máy mới `install --yes` — máy mới tự nhập sổ của máy cũ và gửi thư `[UAC-BAN-GIAO]` báo hộp thư mới (§2.17) |
| Dừng mà không chắc hộp nào đang đọc | `python scripts/autopilot_core/claims.py stop --network GG --product <MÃ> --reason "<lý do>" --yes` trên máy bất kỳ có repo (§2.2) |

### 2.4 Máy không bao giờ xoá, và những gì máy không bao giờ làm

**Không bao giờ xoá** camp, ad group, ad, asset hay bất cứ thứ gì (LuongTD 11/11/2026: giữ lịch sử để người kiểm). Muốn "gỡ" thì máy tạm dừng; hoàn một lần tạo = tạm dừng thực thể đó (§2.11). Xoá chỉ do người làm tay trên ads.google.com.

Ngoài ra máy không bao giờ: tải ảnh/video mới (chỉ dùng lại asset có sẵn của chính sản phẩm) · đổi geo, ngôn ngữ, network, mục tiêu chuyển đổi của camp đang có (chữ headline/description: máy tự thay MỘT dòng mỗi lần theo §2.10) · dựng camp từ số 0 (chỉ nhân bản camp có sẵn, §2.11) · đổi chiến lược bid, kể cả qua nhân bản · chấp nhận recommendation của Google · dùng ngân sách chung · dời ngân sách giữa sản phẩm · để chữ do AI viết quyết định con số · nhận lệnh duyệt từ trong phiên Claude · ghi qua Codex, MCP hay phiên Claude tự ý (lệnh tay của người ở chính lượt đó vẫn đi qua công cụ ghi, tính là T1).

### 2.5 Lệnh tay với mã 6 số, và "giấy phép" của công cụ ghi

Công cụ ghi (`google_ads_update.py`) là cửa duy nhất lên Google Ads. Từ P0b nó **tự kiểm** quyền trước mỗi lần ghi thật, không tin lời ai — chỉ có hai đường vào:

**Đường 1 — máy tự chạy (đề xuất đã duyệt).** Khi máy chạy một đề xuất, nó kèm một "giấy phép": con dấu điện tử ký bằng khoá bí mật chỉ có trên máy đang giữ khoá sản phẩm (mỗi máy tự sinh khoá riêng lúc `install`), gắn với đúng sản phẩm, tài khoản, camp, trường, giá trị trước và sau. Công cụ ghi kiểm lại từng thứ trong sổ máy rồi mới ghi:

1. Con dấu khớp đúng lệnh (đổi một con số là hỏng con dấu).
2. Sổ máy còn nguyên vẹn (không ai sửa tay).
3. Đề xuất đó **đã được duyệt** trong sổ, máy đã ghi dòng "sắp làm" (INTENT), và chưa có dòng kết thúc nào (chưa chạy, chưa bị huỷ, chưa bị VETO).
4. Giá trị trong sổ khớp lệnh sắp gửi.
5. Sản phẩm không đang bị `DUNG` (kể cả dừng tự động khi có lệnh ghi chưa rõ đã áp chưa, chờ đối soát).
6. Camp nằm trong danh sách camp được quản của control file, trường được phép; tCPA ≤ 1,2 × KPI tháng của ô.

Sai một điều → không ghi, ghi lại lý do; nếu sổ bị đụng giữa chừng thì máy tự dừng sản phẩm. Mỗi giấy phép chỉ dùng **một lần**.

**Đường 2 — người ra lệnh tay.** Dùng khi bạn muốn tự đổi một camp qua công cụ ghi (thay vì sửa trên giao diện Google Ads). Lệnh tay **chỉ ghi thật trên máy đang giữ khoá (GG, MÃ)** (khoá xác nhận chỉ có ở đó) — từ máy khác công cụ ghi từ chối `NOT_CLAIM_HOLDER`, từ phiên Claude bình thường cũng từ chối:

1. Nhờ người vận hành máy giữ khoá (`python scripts/autopilot_core/claims.py status` cho biết máy nào, ai) chạy `run.py --product <MÃ> manual-confirm --campaign-id <id> --field target_cpa|daily_budget|status --after <giá trị mới> --expect-before <giá trị hiện tại> --by <handle của bạn>`. Camp phải nằm trong danh sách camp được quản của control file và trường đó phải được phép trên camp; tCPA cần KPI tháng của ô.
2. Máy ghi dòng "đã phát mã" vào sổ máy rồi mới gửi **mã 6 số** tới email công ty của chính bạn (tiêu đề `[UAC-XAC-NHAN]`). Mã không in ra màn hình, không nằm trong sổ, chỉ đúng cho bạn, đúng lệnh đó và đúng lần phát đó, **hết hạn sau 30 phút**, **dùng một lần**. Mã chỉ tới người ra lệnh; người `approval_people.always_cc` (LuongTD) nhận thư báo `[UAC-LENH-TAY]` không có mã.
3. Người vận hành máy giữ khoá chạy lệnh tay của công cụ ghi **trên chính máy đó** với `--manual-order <handle của bạn>` + `--confirm-code <mã>` + đúng giá trị trước/sau đã xin. Lệnh ghi thật bắt buộc có `--expect-before` (giá trị hiện tại): live đã khác thì công cụ từ chối.

Đổi giá trị, đổi camp, người khác dùng mã, dùng lại mã, hay quá 30 phút → công cụ từ chối, phải xin mã mới. Nhập sai mã 5 lần trong 30 phút → lệnh tay của bạn trên sản phẩm đó bị khoá 30 phút. Sản phẩm đang `DUNG` (hoặc có lệnh ghi chưa rõ đã áp chưa, chờ đối soát) → lệnh tay cũng bị từ chối: `TIEPTUC` trước hoặc sửa trên giao diện Google Ads. Trần cứng (bước ≤ 20%/50%, tCPA ≤ 1,2 × KPI tháng đọc từ control file) và danh sách camp được quản áp như mọi lệnh khác.

### 2.6 Khi KPI không thể đạt (LuongTD yêu cầu 10/11/2026)

Máy không còn "siết tới khi volume về 0" khi KPI CPI đặt thấp hơn mức thị trường cho được. Nó hành xử như một UA giỏi:

| Tình huống | Máy làm gì | Bạn làm gì |
|---|---|---|
| Một lệnh giảm (tắt camp, hạ tCPA, cắt ngân sách) làm install/ngày của ô rơi dưới **sàn volume** (mặc định một nửa volume trước lần siết đầu tiên; muốn sàn khác thì khai `min_installs_per_day` cho ô trong control) | Không chạy lệnh đó; ghi một **việc tay "sàn volume giữ lại"** kèm số + cảnh báo P1. Ngoại lệ: CPI 14 ngày của camp đã vượt 2 × KPI (đốt tiền; camp chưa có CPI thì lấy CPI của ô) → vẫn đề xuất lệnh đó, nhưng luôn cần bạn duyệt (T1) và có cảnh báo P1 | Đọc số, quyết giữ volume hay chấp nhận volume thấp |
| Đề xuất tắt camp chưa ai duyệt | Không đứng im: hôm sau thử hạ tCPA hoặc cắt ngân sách thay thế; nhắc lại đề xuất tắt sau 3 ngày | — |
| Ô bị chấm **"KPI không khả thi"** — phải đủ cả bốn điều kiện (chi tiết ngay dưới bảng) | Cờ P1 trong báo cáo + mục "Khả thi KPI theo ô"; TL;DR luôn là "Cần quyết: Có (P1)" | Theo dõi |
| "KPI không khả thi" liên tục ≥ 7 ngày | Gửi đề xuất **xem lại KPI** (`KPI_REVIEW`) với 3 phương án có số: (a) nâng KPI tới CPI khả thi, tối đa +30% mỗi lần và không quá 1,3 × KPI control; (b) giữ KPI, chấp nhận volume X/ngày (kèm khoảng 80%); (c) giảm ngân sách tháng về mức chi được ở KPI. KPI đã ở trần 1,3 × KPI control → thư ghi "không còn phương án nâng" và khuyến nghị (c). **Bậc duyệt tính trên mức nâng luỹ kế so với KPI control** (lấy mức lớn hơn giữa bước lần này và luỹ kế): ≤ +15% → Leader (T2), hơn → LuongTD (T3); không có phương án nâng → T2. Không thể chia một lần nâng lớn thành hai lần nhỏ để chỉ cần Leader: lần sau tính cả phần đã nâng trước đó trong tháng (vd +10% rồi thêm +8% = luỹ kế ~+19% → cần T3) | `DUYET` = áp phương án (a) tới hết tháng (KPI duyệt lưu trên sổ máy); `TUCHOI` = phương án (b): giữ KPI, chấp nhận volume thấp — luật siết của ô chạy lại về KPI (sàn volume không giữ lệnh siết của ô đó) và máy không hỏi lại trong tháng; KPI đã duyệt hết hiệu lực khi người đổi KPI control của ô trong tháng (phải xem lại theo KPI mới); phương án (c) thì sửa `monthly_budget` trong control |
| **Trong lúc chờ xem lại KPI** (đến hạn hỏi hoặc thư đang chờ duyệt; người đã `TUCHOI` trong tháng thì KHÔNG còn giữ) | Giữ ô ở sàn volume, ngừng luật siết của ô — nhưng **không im lặng** và **trần chống đốt tiền vẫn sống**: (1) lệnh ép giá khi đang đạt (R6) chỉ ghi chú; (2) lệnh sửa CPI (hạ tCPA, cắt ngân sách, tắt camp — R3) của camp có CPI 14 ngày **vượt 2 × KPI** (`hard_max_cpi_x_kpi`) vẫn được đề xuất, luôn bậc T1 + cảnh báo P1 `VOLUME_FLOOR_BREACH`; (3) lệnh R3 còn lại thành **việc tay** kèm số (CPI, trần chống đốt tiền) + cảnh báo P1 `KPI_REVIEW_HOLD`, mỗi camp một việc. Phanh, cắt nhịp chi, lệnh hoàn và luật chất lượng (R2) vẫn chạy như thường | Đọc việc tay; quyết tay nếu muốn, hoặc trả lời thư xem lại KPI |
| Chi chậm kế hoạch ≥ 10 ngày mà tiền thêm không mua được install dưới KPI (CPI **biên** ≥ KPI) | Cờ "Thiếu tiêu ngân sách ở KPI" + đề xuất xem lại KPI/ngân sách như trên; không còn báo "còn dư địa" chỉ vì CPI bình quân tháng thấp | Chọn (a) hoặc (c) |
| Camp do máy tắt đã dừng ≥ 14 ngày | Đề xuất bật lại (T1). Camp bạn tự tắt: máy không bao giờ tự bật | Duyệt hoặc bỏ qua |

**Khi nào máy tuyên "KPI không khả thi" (đủ cả bốn, ngưỡng ở khối `feasibility` của `config/uac_autopilot.json`):**

1. Ô có ≥ 14 ngày dữ liệu đã chín.
2. Máy đã siết ≥ 2 bước trong 28 ngày, **hoặc** lệnh siết bị chặn trong 7 ngày qua (đang chờ duyệt từ hôm trước, hết hạn không ai trả lời, bị guard chặn, bị sàn volume giữ, hoặc ô đang chờ xem lại KPI). Lệnh siết bạn chủ động `VETO`/`TUCHOI` **không** tính (đó là quyết định "đừng cắt", không phải bằng chứng KPI bất khả); đề xuất của chính hôm nay chưa ai kịp trả lời cũng không tính.
3. Cận lạc quan (cận dưới 80%) của CPI trên 14 ngày có chi gần nhất (trong 28 ngày) vẫn cao hơn KPI × 1,05.
4. Volume 7 ngày gần nhất ≤ 85% mốc (mốc = install/ngày trung bình 28 ngày trước lần siết đầu tiên của máy trong 60 ngày; chưa siết lần nào thì 28 ngày gần nhất), **hoặc** máy không thể siết thêm vì một chặn cấu trúc (sàn volume giữ lệnh, ô đang chờ xem lại KPI). Lệnh siết chỉ "chưa ai trả lời" thì không thay được điều kiện này: volume đứng yên mà người chưa trả lời thì chưa chứng minh được KPI bất khả.

Camp đang học chiếm ≥ 50% chi 7 ngày của ô, ngày đóng băng mùa vụ, hoặc cổng toàn vẹn trượt → ô tối đa "có nguy cơ không đạt", không bao giờ "không khả thi".

**Chuỗi ngày neo ở ngày dữ liệu đã chín:** ngày cuối của ô = ngày sớm hơn giữa ngày cuối lượt kéo số và (hôm nay − 2 ngày; ô có iOS hoặc không rõ nền tảng thì − 4 ngày), không phải dòng cuối cùng của ô. **Ngày Google không trả dòng nào** cho các camp của ô (camp không hiển thị) được tính là chi 0 / install 0 — đúng ca sụp thật khi Google ngừng phân phối, không bị bỏ qua. Chuỗi "không khả thi N ngày liên tục" được chấm lại cho từng ngày từ dữ liệu + sổ máy (không cần trạng thái riêng). Volume 7 ngày < 50% mốc hoặc không chi ≥ 3 ngày liền → báo cáo gắn "volume sụp".

Máy **không bao giờ tự nâng KPI**; KPI chỉ được nâng bằng một đề xuất `KPI_REVIEW` có người đủ bậc `DUYET` (mã HMAC trên sổ), kẹp ≤ 1,3 × KPI control, hết tháng hết hiệu lực. KPI duyệt chỉ đổi mục tiêu của máy, trần cứng của công cụ ghi (tCPA ≤ 1,2 × KPI) vẫn tính theo KPI trong control. Thư duyệt cùng nội dung chỉ gửi một lần, nhắc lại sau 3 ngày. Báo cáo ngày không bao giờ sập vì một dòng sai hình thức nữa: dòng đó bị bỏ và báo cáo mang cờ P1 `REPORT_DEGRADED`.

### 2.7 Đặc tính cốt lõi của sản phẩm trong chữ quảng cáo (LuongTD yêu cầu 10/11/2026)

Mỗi sản phẩm khai chủ đề nội dung mà chữ quảng cáo không được mất, trong `products/<MÃ>/product-info/ua-campaign-specs/product_core.json` (dùng chung với ASA Autopilot; dựng nháp bằng `python scripts/product_core_draft.py --product <MÃ>`, người chốt đổi `status` sang `FINAL`).

| Tình huống | Máy làm gì | Bạn làm gì |
|---|---|---|
| File thiếu, hỏng hoặc khai sai (sai mã sản phẩm, mẫu bảo vệ trúng brand chủ…; mẫu cũng khớp tên đối thủ chỉ là cảnh báo — keyword mang tên đối thủ tự bị trừ lúc chạy) | Sản phẩm chỉ chạy SHADOW; dòng "Chế độ" và bảng khoảng trống dữ liệu của báo cáo nêu lý do; không đề xuất gỡ dòng chữ nào, không ghi chữ | Sửa file theo lý do, rồi `KICHHOAT` lại |
| Sửa file đặc tính cốt lõi | Mã băm control đổi (file được băm chung) → sản phẩm về SHADOW | `KICHHOAT` lại |
| Camp có ít dòng headline/description mang chủ đề hơn mức tối thiểu khai trong file | Cờ P2 `D21` + việc tay "thêm dòng mang chủ đề" kèm thuật ngữ gợi ý; mục "Chủ đề cốt lõi trong chữ quảng cáo" của báo cáo có bảng đếm từng camp | Thêm dòng chữ mang chủ đề trên giao diện |
| Dòng chữ yếu (IPM thấp/slot chết) nhưng là dòng mang chủ đề mà gỡ đi thì camp dưới mức tối thiểu | Việc tay xoay asset ghi "Giữ, không gỡ" cho dòng đó, chỉ đề xuất gỡ dòng khác | — |

Báo cáo và JSON quyết định chỉ chứa số đếm, không chép chữ asset. Lệnh thay chữ tự động (khi mở) phải qua bộ kiểm độ phủ chủ đề + chữ cấm của file này; file không dùng được thì mọi lệnh ghi chữ bị từ chối.

### 2.8 LTV/CAC — máy tự cân trần chi theo doanh thu (LuongTD yêu cầu 10/11/2026)

**LTV/CAC trong repo = Re ÷ ME tổng của cả thị trường** (cộng iOS + Android + Web) trong 28 ngày, bỏ 3 ngày gần nhất vì doanh thu Android theo ngày còn bị nguồn dồn qua lại. Nó luôn bằng 1 ÷ Me/Re cùng kỳ, không phải giá trị vòng đời theo nhóm cài. Khai trong khối `value_guard` của control file (mỗi sản phẩm một khối, dùng chung khuôn với ASA Autopilot):

- **Mục tiêu** khai thẳng (`targets`) hoặc suy từ KPI Me/Re (`derive_from_me_re`). Khi KPI Me tính cả Lương NS/Tool/Booking/Branding còn số thực chỉ có chi quảng cáo + thuế, phải khai `ads_share` (phần chi quảng cáo trong Me KPI). Thiếu thì máy báo lỗi, không tự dùng 1 ÷ Me/Re (lệch 27–56% trên số thật).
- **Mỗi tuần một lần** (lượt chất lượng thứ Năm, sau khi máy giữ khoá kéo BusMetrics), máy tính hệ số trần chi k cho từng thị trường: LTV/CAC thấp hơn mục tiêu thì k < 1, cao hơn thì k > 1. Mỗi lần đổi tối đa 15%, lệch nhỏ (vùng chết = max(0,1; độ biến động CV28) trên thang log) thì giữ nguyên. Mỗi lần tính ghi một dòng sổ đủ đầu vào để tính lại đúng k.
- **Lượt tuần luôn tính lại trên số vừa kéo:** lượt 10:00 cùng ngày (chạy trước khi kéo BusMetrics) đã ghi một dòng thì lượt tuần vẫn tính lại và ghi dòng mới — dòng mới thắng khi đọc lại; lượt tuần chạy lại trong ngày không ghi trùng. Các lượt khác dùng lại lần tính gần nhất trên sổ, chỉ tự tính khi sổ chưa có hoặc lần gần nhất đã quá 7 ngày.
- **k luôn trong dải 0,70–1,20** (cận dưới = số lớn hơn giữa `k_min` 0,70 và `min_spend_x_plan` 0,60): k cũ nằm ngoài dải (vd sau khi đổi chính sách) được kéo về dải trước khi tính bước mới. UAC chỉ áp phần k ≤ 1 vào phong bì; k > 1 chỉ mở đường đề xuất mở rộng phong bì.
- **Thiếu file của một nền tảng = không tính, chặn nới:** thị trường thiếu file BusMetrics của một nền tảng có khai trong `platforms` (trừ Web — nền tảng chỉ có doanh thu), hoặc cửa sổ 28 ngày thiếu ngày ở nền tảng có chi, hoặc chi phí chung chưa phủ tới cuối cửa sổ (khi `cost_basis` cần) → máy không tính LTV/CAC trên phần còn lại; xử lý như số cũ ở dòng "BusMetrics chưa về / cũ" bên dưới.

| Tình huống | Máy làm gì | Bạn làm gì |
|---|---|---|
| LTV/CAC dưới mục tiêu (k < 1) | Trần tháng của mọi ô trong thị trường nhân k (cả phong bì ngày lẫn nhịp volume) → máy tự bớt tăng/kéo ngân sách về phần phong bì; không đề xuất mở rộng phong bì | — |
| LTV/CAC trên mục tiêu (k > 1) | **Không** tự tăng chi; chỉ cho phép đề xuất mở rộng phong bì (T2) kèm căn cứ LTV/CAC | Duyệt hoặc từ chối đề xuất mở rộng phong bì |
| BusMetrics chưa về / cũ / thiếu nền tảng | Giữ hệ số cũ tối đa 7 ngày rồi về 1,0; luôn chặn mở rộng phong bì; báo cáo ghi khoảng trống dữ liệu | Kiểm lượt kéo BusMetrics trên máy giữ khoá |
| Dưới 0,6 × mục tiêu 4 lần tính liền | Ngừng cắt thêm, cờ P1 `D22`, đề xuất xem lại KPI Me/Re (T3, 3 phương án) | Quyết KPI nào thắng: giữ Me/Re (chấp nhận trần thấp), sửa mục tiêu trong control, hay tắt phanh |
| Khối `value_guard` khai sai | Báo cáo vẫn ra; cảnh báo P2; khối đang bật thì chặn mọi đề xuất mở rộng phong bì, không cắt theo cấu hình hỏng | Sửa khối, `KICHHOAT` lại |
| `enabled: false` (bản nháp) | Chỉ tính và in LTV/CAC, mục tiêu, k vào báo cáo; trần chi vẫn theo kế hoạch tháng | Theo dõi 2–4 tuần rồi mới bật |

Hệ số k không bao giờ đổi KPI CPI hay vượt trần cứng của công cụ ghi. Sửa khối `value_guard` làm đổi mã băm control → sản phẩm về SHADOW tới khi `KICHHOAT`. Báo cáo ngày có mục "LTV/CAC theo thị trường (phanh giá trị trần chi)".

### 2.9 Trả lời bằng câu tự nhiên (LuongTD yêu cầu 10/11/2026; bật mặc định cho mọi máy từ 16/11/2026)

Bấm **Trả lời** ngay trên thư của máy (thư đề xuất, biên nhận, thư ngày, thư báo dừng, thư 2/2 kích hoạt) rồi viết như nói với người. Tiếng Việt có dấu, không dấu, gõ sai nhẹ hay tiếng Anh đều được: "ok duyệt hết", "duyet 1 va 3", "bỏ cái 2", "đồng ý trừ cái 2", "approve all", "reject 2", "hoàn lại", "dừng lại", "chạy lại đi". Không cần mã, không cần gõ mã đề xuất hay mã sản phẩm: máy lấy đích từ **luồng thư** (thư bạn bấm Trả lời; thiếu header thì theo luồng Gmail, phần trích dẫn chỉ dùng để tách khi một luồng có nhiều thư máy).

Tính năng **bật sẵn** trên mọi máy, mọi sản phẩm — không cần khai control, không cần `KICHHOAT`. Chỉ khai tường minh `approval.nl.enabled: false` (policy) hoặc `approval_nl.enabled: false` (control) mới tắt; khi tắt, chữ "dừng" vẫn được hiểu. Chỉ người có tên trong danh bạ duyệt và đủ bậc mới làm được việc, như lệnh gõ tay.

**Viết thế nào để máy làm ngay (không phải hỏi lại):**
- Bấm **Trả lời** ngay trên thư có các mục bạn muốn quyết (thư đề xuất / biên nhận), mỗi thư một ý rõ. Đừng soạn thư mới.
- Chỉ mục bằng số in trong thư: "duyệt 1 và 3", "bỏ cái 2", "duyệt hết trừ cái 2", "duyệt 2 cái cuối", "3 cái đầu duyệt". "ok" / "duyệt" đứng riêng = mọi mục đang chờ trong thư.
- Có thể viết ngay DƯỚI từng mục trong phần trích dẫn (trả lời xen kẽ): chữ viết dưới dòng "> [1] …" chỉ áp cho mục [1], dưới "> [2] …" chỉ áp cho [2]. Chữ xen kẽ không nằm dưới mục có số → máy hỏi lại.
- Muốn dừng: "dừng lại", "dừng hết", "tạm dừng", "tắt quảng cáo đi", "stop", "turn off", "shut it down".
- Ra lệnh bằng câu khẳng định. Câu hỏi ("ok à?", "duyệt hả anh", "có nên duyệt không", "Can you approve…") là hỏi, không phải lệnh — máy không làm.
- Lời chào / cảm ơn / tên ký cuối thư không ảnh hưởng ("Hi anh, ok nhé", "duyệt hết, thanks"). Riêng "ok cảm ơn" đứng một mình thì máy hỏi lại vì có thể chỉ là lời báo đã đọc.

**Máy đọc một thư theo thứ tự:**
1. **Dòng cú pháp cứng** (§2.2) — giữ nguyên, luôn ưu tiên. Thư chỉ có dòng gần đúng cú pháp mà không thành lệnh (vd `DUYET` trần) thì máy đọc tiếp như câu tự nhiên (lỗi cú pháp ghi P3 nếu câu đã được hiểu).
2. **Bộ luật cụm từ tất định** (không mạng, không LLM) cho ý thường gặp: đồng ý / duyệt / ok / được / chạy đi / approve / yes; không / từ chối / bỏ / reject; phủ quyết; hoàn lại / quay về như cũ / rollback / undo; tiếp tục / chạy lại / resume; chọn mục "hết", "1 và 3", "cái 2", "trừ cái 2". Câu khớp rõ → máy làm ngay, không gọi LLM.
3. **LLM** (`claude -p` không công cụ, model ghim trong policy) cho phần còn lại: đổi mức ("chỉ tăng 10% thôi"), test, câu dài khó. Máy không có lệnh `claude`, LLM lỗi hoặc quá giờ (`approval.nl.max_seconds_per_poll`, mặc định 300 giây mỗi lượt đọc thư) → bỏ bước này, ghi cảnh báo P3, các bước khác vẫn chạy. Prompt không chứa email, số điện thoại, link hay mã duyệt.
4. **Vẫn chưa chắc → máy HỎI LẠI, chưa làm gì:** "Máy chưa chắc … nên CHƯA LÀM GÌ. Trả lời MỘT số: 1 — DUYỆT [1] · 2 — TỪ CHỐI [2] · 3 — KHÔNG LÀM GÌ". Trả lời một số → máy làm đúng lựa chọn đó; trả lời bằng câu mới → máy đọc lại câu đó trên các mục của thư gốc; "không" / "thôi" → bỏ. Chỉ câu trả lời của chính người viết thư gốc mới được tính.

**Thư xác nhận "Đã hiểu".** Sau khi làm, máy trả lời trong cùng luồng: **"Đã hiểu: … — đã làm: …. Hiểu sai? Trả lời 'hoàn lại' … 'dừng lại' để dừng."** (sau KÍCH HOẠT / TIẾP TỤC thư dặn "dừng lại" thay cho "hoàn lại"). Thư không có việc gì ("cảm ơn", "đã xem") thì máy im. Trả lời lên thư "Đã hiểu" (từ 16/11/2026):
- chỉ áp cho ĐÚNG các mục thư đó báo đã làm — "hoàn lại" / "dừng lại" dùng được;
- "ok", "đúng rồi", "ok cảm ơn" lên thư "Đã hiểu" = bạn đã đọc → máy không làm gì, không gửi thư (không duyệt nốt mục bạn đã bỏ ra);
- muốn quyết mục khác của thư đề xuất ("duyệt cái 2", "duyệt hết") → bấm Trả lời ngay trên thư đề xuất; viết lên thư "Đã hiểu" thì máy chỉ đường, không làm.

| Bạn viết | Máy làm |
|---|---|
| "ok duyệt hết", "duyệt cái 1 với cái 3", "ok", "được", "yes" | DUYỆT đúng các mục đó; "ok" đứng riêng = mọi mục đang chờ trong thư. Số [1], [2]… là số in trong thư |
| "duyệt 2 cái cuối", "3 cái đầu duyệt", "bỏ 2 cái cuối, còn lại duyệt" | Số đứng trước "cái / mục" là SỐ LƯỢNG: duyệt / bỏ đúng chừng ấy mục cuối / đầu. "duyệt 2 cái" trần hoặc số lớn hơn số mục → HỎI LẠI |
| "duyệt nốt cái 2" | DUYỆT [2] ("nốt" có dấu không phải "not"). Viết không dấu "duyet not cai 2" → HỎI LẠI (nốt hay not?) |
| "> [1] …" / "ok" / "> [2] …" (viết dưới mục [1] trong trích dẫn) | Chỉ DUYỆT [1]; [2] không đụng |
| "ok cảm ơn", "ok thanks", "yes, thanks" | HỎI LẠI — có thể chỉ là lời báo đã đọc, máy không duyệt mù |
| "cái thứ 2 thì không", "bỏ cái 2", "reject 2" | TỪ CHỐI mục đó (máy không đề xuất lại 7 ngày) |
| "đồng ý trừ cái 2", "duyệt hết trừ camp X" | Duyệt các mục khác, **không đụng** mục bị trừ (để nó tự hết hạn). "duyệt hết trừ ngân sách" (máy không biết trừ mục nào) → HỎI LẠI |
| "ok, bỏ cái 2" | HỎI LẠI — chưa rõ "ok" có duyệt phần còn lại không |
| "không duyệt" | TỪ CHỐI. Phủ định ("đừng duyệt", "chưa", "khoan", "không") không bao giờ thành đồng ý |
| "chưa duyệt", "khoan đã", "để mai" | Không làm gì (chờ) |
| "duyệt hết, nhưng khoan", "ok nhưng chờ chút", "ok but not now" | HỎI LẠI — vừa đồng ý vừa chờ |
| "tạm thời đừng tăng nữa" | Từ chối **mọi** mục TĂNG đang chờ duyệt trong thư, phủ quyết **mọi** mục AUTO tăng đang chờ. Câu không đọc được → máy DỪNG (phía an toàn). Tăng ở camp khác vẫn có thể được đề xuất sau |
| "chỉ tăng 10% thôi" | (LLM) Không chạy mức gốc; dựng đề xuất mới ở mức bạn nói (chỉ khi nằm giữa hiện tại và đề xuất gốc), qua đủ guard rồi mới chạy. Mức xa hơn đề xuất gốc: từ chối |
| "dừng lại", "dừng hết", "tạm dừng", "stop", "tắt quảng cáo đi", "turn off", "shut it down" | DỪNG sản phẩm ngay (mọi network), kể cả khi phần khác của thư mơ hồ hay LLM đang lỗi |
| "đừng chạy nữa", "không chạy nữa" | HỎI LẠI — lựa chọn 1 là DỪNG cả sản phẩm, lựa chọn khác là chỉ từ chối các mục |
| "ok nhưng dừng lại" | CHỈ DỪNG; phần đồng ý KHÔNG làm, thư báo lại nói rõ |
| "chạy lại đi" (trả lời thư báo dừng) | TIẾP TỤC ngay — người T2 trở lên, sản phẩm phải đang dừng. "chạy lại, bỏ cái 2", "chạy lại nhưng chưa phải bây giờ", "chạy lại à" → HỎI LẠI / không chạy |
| "đồng ý" / "đồng ý kích hoạt" / "kích hoạt" (trả lời thư 2/2) | KÍCH HOẠT — chỉ người T3, chỉ NGAY TRÊN thư 2/2 hiện hành. "ok", "được", "good", "dạ" trên thư 2/2 → HỎI LẠI (chưa đủ rõ) |

**Khi nào máy HỎI LẠI (chưa làm gì):**
- câu vừa đồng ý vừa từ chối / chờ / dừng không chỉ mục ("duyệt hết, nhưng khoan", "ok but not now", "chạy lại, không");
- "ok cảm ơn" / "ok thanks"; "ok, bỏ cái 2"; "trừ / except" mà máy không tìm được mục bị trừ;
- số lượng không khớp ("duyệt 2 cái", "duyệt 7 cái cuối" khi thư có 5 mục);
- chữ xen kẽ trong trích dẫn không nằm dưới mục có số; dòng cuối thư chỉ có một chữ Viết Hoa trùng động từ ("ok" rồi xuống dòng "Duyệt" ngay sau — có thể là tên ký; tên ký đứng sau "cảm ơn" / "Noted" / dòng trống thì máy bỏ qua);
- "đừng chạy nữa" / "không chạy nữa" (dừng cả sản phẩm hay chỉ từ chối?); "hoan" không dấu (hoàn hay hoãn?); "duyet not" không dấu;
- câu cần LLM (đổi mức, câu dài, chữ lạ) mà máy không có `claude` hoặc LLM chưa chắc;
- lời đồng ý yếu trên thư 2/2 kích hoạt.

Thư hỏi lại có dạng "Máy chưa chắc bạn muốn gì (<lý do>) nên CHƯA LÀM GÌ. Trả lời MỘT số: 1 — … · n — KHÔNG LÀM GÌ". Câu có ý tắt / ngừng → lựa chọn 1 là DỪNG.

**An toàn (DESIGN v5 N-d):**
- **"Dừng" luôn làm ngay**, kể cả khi các phần khác của thư mơ hồ, LLM chết hay tính năng câu tự nhiên đang tắt.
- **Ý làm TĂNG chi** (duyệt đề xuất tăng, tiếp tục, test, kích hoạt) chỉ làm khi: người gửi qua đúng các kiểm như cú pháp cứng (danh bạ hợp nhất + bậc), câu KHÔNG mơ hồ (luật khớp rõ; hoặc LLM đọc hai lần trùng nhau với độ tin ≥ `approval.nl.min_confidence`, mặc định 0,8), và đích rõ từ luồng thư. Câu vừa đồng ý vừa phủ định / chờ → hỏi lại (ý dừng trong câu vẫn áp). LLM đọc chưa chắc → máy chưa làm, gửi thư "Trả lời 'đúng' để xác nhận" (hạn tối đa 24 giờ, không quá hạn của đề xuất); "đúng" thì làm, "không" thì bỏ.
- **Lệnh về phía an toàn áp NGAY, kể cả khi thư mơ hồ hay đang chờ xác nhận:** từ chối, phủ quyết một mục TĂNG, và hoàn một lần TĂNG (không làm tăng chi). Lý do: chờ xác nhận là mặc định về phía tăng chi — mục AUTO tăng sẽ tự chạy khi hết cửa sổ phủ quyết trước khi bạn kịp trả lời. **Hai ngoại lệ (phản biện v2, 11/11/2026):** (1) từ chối / phủ quyết một mục GIẢM chi (gỡ một phanh) trong thư mơ hồ KHÔNG chạy ngay mà chờ "đúng"; (2) LLM đọc thư hai lần ra hai ý khác nhau → không làm việc nào cả, kể cả từ chối, và hỏi lại toàn bộ.
- **KICHHOAT bằng câu:** chỉ khi bạn bấm Trả lời NGAY TRÊN thư 2/2 HIỆN HÀNH của chính máy (thư đó nằm trong luồng — In-Reply-To / References), người gửi là T3 / người duyệt toàn cục (từ bất kỳ địa chỉ nào ghi tên họ trong `config/autopilot_people.json`), và câu là đồng ý rõ ("đồng ý", "kích hoạt", "duyệt", "chạy đi"); "ok" / "được" / "good" / "dạ" → hỏi lại. Mã do máy tự tính từ đề nghị đó (mã ngầm); LLM không bao giờ sinh ra kích hoạt. Trả lời thư 1/2, thư 2/2 cũ, hoặc thư báo khác của máy trong cùng luồng → máy chỉ dẫn, không kích hoạt; câu "kích hoạt" ngoài luồng đó → hỏi lại. Dòng `KICHHOAT <MÃ> <mã>` vẫn dùng được.
- **TIẾP TỤC bằng câu:** trả lời "chạy lại" ngay trên thư báo dừng của máy (thư "Đã hiểu: DỪNG …") → chạy tiếp ngay nếu người gửi T2 trở lên và sản phẩm đang dừng; sản phẩm không dừng thì máy bỏ ý đó. Mã ngầm gắn đúng lần dừng đó và hết hạn sau `approval.ttl_hours` (24 giờ) kể từ lúc dừng: quá hạn thì máy báo `TOKEN_EXPIRED`, không chạy tiếp — giới hạn hiện tại (UAC chưa có thư cấp mã TIẾP TỤC như ASA); khi đó dùng dòng `TIEPTUC <MÃ> <mã>` trong thư cảnh báo dừng nếu có.

**Thư quá dài** (hơn 2.000 ký tự phần chữ mới): máy không đọc câu tự nhiên, không làm gì và xin bạn trả lời ngắn hơn. Chữ "dừng" ở bất kỳ đâu trong thư vẫn DỪNG; thư dài có "đừng tăng" mà máy không đọc được → máy DỪNG (phía an toàn).

**Xác nhận "đúng" chỉ nhận câu đồng ý thuần:** cả thư trả lời chỉ gồm lời đồng ý ("đúng", "ok", "đồng ý", "xác nhận"…) và từ đệm, tối đa 8 từ. Có từ phủ định ("không", "sai", "chưa", "hủy", "thôi"…) → máy BỎ các lệnh đang chờ ("duyệt thì không" cũng là bỏ). Có thêm điều kiện ("ok trừ cái 2") hoặc là câu hỏi ("đúng không?", "duyệt hết không") → máy coi là chưa hiểu, hỏi lại. Với thư HỎI LẠI đánh số: chỉ lời phủ định trần ("không", "thôi", "không làm gì cả") mới bỏ; câu có chỉ mục ("bỏ cái 2 nhé", "duyệt cái 1 thôi") được đọc lại như một câu trả lời mới.

**Máy không làm gì (và báo lại) khi:** thư bạn trả lời đã hết hạn; bạn viết thư mới thay vì bấm Trả lời (trừ thư ghi mã sản phẩm + "dừng"); máy không chắc bạn nói mục nào. Khi đó viết lại rõ hơn hoặc dùng cú pháp §2.2.

**Sổ (N-f):** dòng lệnh / duyệt ghi `approval.via` = `syntax` | `rules` | `llm` và `excerpt` = câu gốc rút gọn ≤ 200 ký tự, đã lọc email / số điện thoại / link / mã duyệt; dòng `NL_INTENT` ghi đường hiểu, độ tin, lựa chọn hỏi lại. Đây là chỗ DUY NHẤT sổ giữ chữ thư (đã lọc), và sổ đi theo bản sao lên nhánh `autopilot-claims` (§2.17).

**Giới hạn cố ý:**
- Chữ "dừng" / "ngừng" / "tạm dừng" / "stop" ở bất kỳ đâu trong thư trả lời trên luồng của máy (hoặc thư ghi mã sản phẩm) đều làm máy DỪNG, kể cả "đừng dừng" — phía an toàn. Thư có dòng lệnh cú pháp (§2.2): chính các dòng lệnh không bị đọc lại thành câu dừng, nhưng phần chữ tự do NGOÀI các dòng lệnh vẫn được lọc: có "dừng" → máy DỪNG và không áp `DUYET`/`TIEPTUC`/`KICHHOAT`/`TEST` trong thư đó; có "đừng tăng" cạnh `DUYET` / `TEST` → máy chưa duyệt, báo mâu thuẫn để bạn trả lời lại một ý.
- Luật tất định không đọc số tiền / %, test hay câu hỏi — các câu đó đi LLM; máy không có `claude` thì máy hỏi lại bằng lựa chọn đánh số.
- Câu tự nhiên chỉ chọn mục và việc; mọi con số (mức mới, mã) do máy tự tính từ chữ bạn viết và từ sổ, rồi vẫn qua đủ kiểm tra như lệnh gõ tay.
- Đích theo luồng Gmail chỉ dùng khi Gmail xếp thư vào đúng luồng của thư máy; thư soạn mới (không trả lời) không được đoán đích.

### 2.10 Máy tự thay chữ quảng cáo (LuongTD mở ngoại lệ 10/11/2026)

Máy được tự thay **chữ** headline/description; **ảnh/video vẫn chỉ là gợi ý** cho người làm. Mỗi lần ghi máy đổi **đúng một dòng của một ad** — lệnh thay chữ không thêm, không xoá ad (ad mới chỉ ra đời cùng ad group mới, §2.11; xoá thì không bao giờ).

**Bật cho camp nào:** chỉ camp khai `text_assets` trong `allowed_levers` **và** `text_languages` (ngôn ngữ máy được viết, vd `["vi"]`) trong file khai báo autopilot của sản phẩm; file còn cần khối `copy_policy` (thuật ngữ cốt lõi bổ sung, chữ cấm riêng, số được phép viết như "N5"). Camp không khai → máy không bao giờ đụng chữ. Sửa các khối này = đổi mã băm → sản phẩm về chỉ đề xuất tới khi `KICHHOAT` lại.

**Máy chọn dòng nào để thay (tất định, không do AI):** dòng bị Google từ chối trước — kể cả khi nhãn cũ của nó là BEST/GOOD (dòng bị từ chối không chạy, nhãn cũ không còn ý nghĩa); dòng này không được tính vào độ phủ chủ đề trước khi thay, vì vốn không hiển thị. Sau đó dòng nhãn LOW suốt 14 ngày mà phần hiển thị trong ad dưới một nửa phần chia đều (28 ngày). Ngoài dòng bị từ chối, không bao giờ thay dòng BEST/GOOD; không thay ad đang được Google duyệt; không thay khi camp đang học, dưới 100 conversion/28 ngày, người vừa sửa camp/ad trong 14 ngày, ad đã được thay trong 14 ngày, hoặc camp đã thay 20% số dòng trong 28 ngày. Một camp có lệnh tiền/trạng thái trong lượt thì lượt đó không thay chữ.

**Chữ mới từ đâu, kiểm thế nào:** AI (không công cụ) viết 3 ứng viên từ đặc tính sản phẩm + dòng anh em (+ playbook loop chữ của CHÍNH sản phẩm ở `knowledge-base/insights/loops/content--google-uac--new/playbook.md` nếu có — playbook ở kho chung `frameworks/playbooks/` dựng từ số của một sản phẩm khác nên không đọc); **bộ kiểm chữ tất định** chọn ứng viên đầu tiên qua được: đúng ngôn ngữ của các dòng anh em, có thuật ngữ cốt lõi của sản phẩm, không URL/@/số điện thoại/emoji/ký tự ẩn, không viết HOA cả dòng, không `!!`, chỉ dùng số trong danh sách cho phép, không trúng bộ từ brand safety (tôn giáo, LGBTQ+, hôn nhân, người lớn, lời hứa tuyệt đối, phần trăm / giảm giá viết bằng chữ như "fifty percent", "半額", "giảm giá" — `config/brand_safety_lexicon.json`; muốn hứa giá thì viết bằng số và khai trong danh sách số cho phép), ngôn ngữ Trung đúng biến thể (dòng nhắm phồn thể / TW / HK không có chữ chỉ-giản-thể và ngược lại; thuật ngữ cốt lõi lấy đúng biến thể), không chứa tên đối thủ/app anh em, không trùng dòng đang có hay dòng từng bị hoàn, độ rộng ≤ 30 (headline) / 90 (description) với chữ Trung/Nhật/Hàn tính 2, độ phủ chủ đề cốt lõi của camp không giảm dưới tối thiểu. Không ứng viên nào qua → không ghi gì. Công cụ ghi chạy lại bộ kiểm này một lần nữa ngay trước khi ghi. Lệnh gửi Google mang **đúng chữ đang chạy** của 4 dòng không đổi (không chuẩn hoá lại dấu toàn hình/nửa hình hay khoảng trắng của chúng) — chỉ dòng mới được chuẩn hoá, nên mỗi lần ghi đổi thật đúng một dòng.

**Danh sách tên đối thủ / app anh em / brand chủ** lấy từ `config/asa_portfolio.json` (các khoá `rival_brand_terms`, `sibling_brand_aliases`, `owner_brand_aliases`). File thiếu, trống hoặc đọc lỗi → bộ kiểm chữ **từ chối, máy không ghi chữ** (không âm thầm bỏ phép kiểm tên đối thủ). Khi sản phẩm có camp bật `text_assets`, ba khoá này được băm chung vào mã control cùng bộ từ brand safety: thêm/bớt một tên đối thủ hay xoá file = đổi điều máy được viết → sản phẩm về chỉ đề xuất tới khi `KICHHOAT` lại. Khoá khác của file đổi thì không ảnh hưởng.

**Bạn thấy gì:** thư đề xuất/biên nhận in **«chữ cũ» → «chữ mới»** kèm lý do; báo cáo ngày có mục "Chữ quảng cáo đã thay". Lớp AUTO: máy chạy sau cửa sổ phủ quyết nếu không ai `VETO`; chế độ APPROVE: cần `DUYET`. Muốn hoàn: `HOAN` trên thư biên nhận như mọi lệnh khác.

**Máy tự hoàn khi:** Google từ chối/giới hạn dòng mới (theo dõi mỗi ngày qua bản chụp chữ); hoặc tới +14 ngày dòng mới vẫn nhãn LOW, phần hiển thị dưới một nửa dòng cũ, hoặc CPI camp xấu đi > 20%. Dòng đã bị hoàn hoặc bị Google từ chối vào danh sách đen, không đề xuất lại.

**Người sửa ad thì máy không hoàn chữ (không sửa ngược người):**
- Chữ đang chạy của loại dòng đó (headline hoặc description) đã khác danh sách máy đặt → máy GIỮ nguyên, không hoàn, kể cả khi Google từ chối dòng mới.
- Hoàn vì **kết quả chấm** (LOW, hiển thị thấp, CPI xấu): người đã sửa ad/asset/chữ của camp sau lệnh gốc → không hoàn. Guard G27 kiểm điều này hai lần — trên sổ máy lúc lập kế hoạch và trên nhật ký thay đổi của Google ngay trước khi ghi; không đọc được giờ chạy của lệnh gốc → không hoàn.
- Người chỉ đổi ngân sách / tCPA / trạng thái camp, hoặc Google tự áp: **không** tính là sửa ad — máy vẫn hoàn theo luật trên. Hoàn vì Google từ chối/giới hạn dòng mới (phía an toàn) không bị chặn bởi dấu người đổi tiền/trạng thái.
- Lệnh `HOAN` / `DUNG HOAN` bạn gửi qua thư không bị xét điều kiện này.

**Chưa xác minh trên Google thật (rep_35 §1):** sửa danh sách chữ có đưa cả ad vào duyệt lại không; khôi phục chữ cũ có trả đúng asset cũ không. Trước khi bật cho sản phẩm thật nên chạy chỉ đề xuất 2–4 tuần và một lần chạy thử (`google_ads_update.py --text-swap` không `--apply`) trên đúng một ad.

### 2.11 Máy tự đổi khung (LuongTD cấp quyền 11/11/2026)

**LuongTD cấp quyền 11/11/2026: máy được tạo camp/ad group/ad/keyword và tạm dừng/bật lại; không bao giờ xoá (giữ lịch sử).** Google App campaign không có keyword, nên phía UAC là camp, ad group, ad. Quyền chỉ chạy qua executor trên máy giữ khoá (GG, MÃ), sau `KICHHOAT`, như mọi lệnh ghi khác.

**Bảng quyền**

| Thực thể | Máy tạo | Máy tạm dừng / bật lại | Xoá |
|---|---|---|---|
| Camp | Có, **chỉ nhân bản** camp có sẵn của chính sản phẩm (cùng app, goal, chiến lược bid, conversion action, geo / ngôn ngữ). Luôn tạo ở trạng thái **tạm dừng**. Camp test và camp chuyên đề có hạn mang **ngày kết thúc đặt phía Google** | Có. Camp test đã đóng thì **không** bật lại | **Không bao giờ** |
| Ad group | Có. Tạo **tạm dừng** khi nằm trong camp đang chạy; tạo bật sẵn khi nằm trong camp mới (camp còn tạm dừng nên chưa chi) | Có | **Không** |
| Ad | Có, chỉ cùng lúc với ad group mới; mỗi ad group đúng **một** App ad | Có | **Không** |
| Ảnh / video | **Không tải mới.** Chỉ dùng lại asset đang chạy ở ad của chính sản phẩm (asset của sản phẩm khác dù cùng tài khoản → từ chối) | — | — |
| Chữ headline / description | Viết mới, chỉ thành lệnh ghi khi qua bộ kiểm chữ tất định (`copy_gate`) ba lần: lúc lập kế hoạch, ở guard, trong công cụ ghi | — | — |

**Vẫn CẤM** (hằng số trong công cụ ghi, đã duyệt cũng không làm): xoá bất kỳ thứ gì · đổi chiến lược bid / goal / conversion action, kể cả qua nhân bản · ngân sách dùng chung · chấp nhận recommendation · cài đặt tài khoản · tải ảnh / video mới · dùng thực thể hoặc asset của sản phẩm khác · camp ngoài phạm vi · lệch tiền tệ · nhân bản tín hiệu audience của ad group.

**Máy tạo khi nào**

| Luật | Khi nào | Làm gì |
|---|---|---|
| `STRUCT_THEMATIC_CAMP` | Ô chuyên đề (`role: thematic`) có `structure.allow_create` + `create_campaign`, chưa có camp nào | Nhân bản camp chi nhiều nhất 28 ngày của ô cha (camp phải mở đòn `campaign_clone`). Ngân sách ngày = ngân sách tháng ô ÷ số ngày tháng, phải ≥ 50 × tCPA (mức Google khuyên); thiếu thì không tạo, ghi việc tay "cần X/ngày, ô cho Y/ngày". tCPA = min(tCPA camp nguồn, 0,9 × KPI ô). Ô có `end_after` → camp mang ngày kết thúc đó |
| `STRUCT_KEY_CONTENT` | Camp khai `ad_group_plan` mà thiếu ad group đang chạy cùng key content + ngôn ngữ | Tạo ad group (tạm dừng, trong camp đó) + một ad |
| `T_OPEN` | Test đã được người xác nhận (§2.13) | Tạo ad group test hoặc camp test |
| `STRUCT_ENABLE` | Lượt sau khi tạo | Bật thực thể vừa tạo — một lệnh riêng, tính là **tăng chi**, đi qua phong bì ô |
| `STRUCT_PAUSE_LOSER` | Thực thể **máy tạo** thua (bỏ 7 ngày học; 0 chuyển đổi với chi ≥ 10 × tCPA, hoặc cận dưới CPI 80% > 1,5 × KPI trên ≥ 7 ngày số đã chín, hoặc tới ngày 21 cận dưới vẫn > 1,2 × KPI) | Tạm dừng. Thực thể **người** tạo mà kém → chỉ việc tay trong báo cáo |
| `STRUCT_DISAPPROVED_PAUSE` | Ad bị Google từ chối | Tạm dừng ad group đó; lượt sau tạo bản mới với chữ khác, tối đa 2 lần / 30 ngày rồi chuyển việc tay |
| `STRUCT_OVERLAP_PAUSE` | Camp chuyên đề của key content K đã qua 100 chuyển đổi | Tạm dừng các ad group mang đúng K trong camp core cùng thị trường (Google khuyên tránh nhiều App campaign cùng geo) — AUTO nếu ad group do máy tạo, T1 nếu do người tạo |

- **Chữ của ad mới:** dùng lại nguyên văn các dòng đang chạy tốt (không bị từ chối, nhãn khác LOW) của ad group nguồn cùng key content + ngôn ngữ; còn thiếu so mục tiêu 5 headline + 5 description thì máy viết phần thiếu, qua bộ kiểm chữ. Dưới sàn 3 headline + 2 description → không tạo, ghi việc tay. Chữ trong ad group key content K **không** bị ép thuật ngữ chủ đề cốt lõi; K chỉ cần đủ số dòng mang K trên cả ad group, không phải từng dòng.
- **Ảnh / video:** cần ≥ 1 ảnh + ≥ 1 video đang chạy cùng key content (cùng thị trường, hoặc mọi thị trường nếu control khai `reuse_same_key_content_any_market`). Thiếu → không tạo, ghi việc tay "brief media cho key content K".
- **Chống vòng lặp tạo lại:** mỗi ý định tạo tối đa 3 thế hệ; một thế hệ bị dừng vì thua → ý định đó khoá 90 ngày.

**Một lệnh tạo đi qua những bước nào**

1. Máy lập kế hoạch (Python tất định): dựng tệp spec (chỉ dữ liệu) + mã ý định; tên thực thể do Python dựng.
2. Phân lớp (bảng dưới) + guard (G28 cho đổi khung, G29 cho test, cùng bộ guard chung).
3. Sổ máy: đề xuất → hết 120 phút VETO (AUTO) hoặc có người `DUYET` (T1) → dòng "sắp làm".
4. Executor: kiểm dừng → đọc live cây camp nguồn + tìm tên đích (đã có → chỉ đăng ký, không tạo lại) → chạy thử `validate_only` với Google → guard lần cuối → công cụ ghi gửi **một** lời gọi `GoogleAdsService.Mutate` nguyên tử (cha trước con, hỏng một phần là hỏng cả lệnh) → đọc lại toàn cây, lệch → máy tự DỪNG sản phẩm.
5. Sổ ghi kết quả + bản ghi `STRUCT_CREATED` (camp nào, ngân sách, ngày kết thúc, mục đích, mã test nếu có). Camp máy tạo được nhận vào ô của nó ngay, nhận đủ phanh như camp người khai, **không** đổi mã băm control.
6. Lượt sau: bật (`STRUCT_ENABLE`) → theo dõi → thua / hết hạn thì tạm dừng.

**Lớp duyệt**

| Hành động | Lớp |
|---|---|
| Tạo trong khuôn khai báo (ô đã opt-in `structure.allow_create`, còn trong trần policy) | AUTO, 120 phút để VETO |
| Tạo ngoài khuôn: ô chưa opt-in nhưng camp có đòn `ad_group_create` / `campaign_clone`, hoặc vượt trần policy nhưng còn trong trần công cụ ghi | T1 (DUYET rồi máy làm) |
| Thiếu đòn bẩy trong control, hoặc vượt trần công cụ ghi | CẤM (chỉ báo cáo) |
| Bật camp / ad group máy tạo | Như tăng ngân sách. Phần chi tăng = ngân sách ngày live của camp; ad group trong camp đang chạy = ngân sách camp − chi TB 7 ngày (không âm). Trong phong bì → AUTO · vượt ≤ +20% → T2 · ≤ +30% → T3 · hơn → CẤM. Thiếu số để tính → CẤM, không bao giờ coi là 0 |
| Bật lại camp / ad group test đã đóng | CẤM (công cụ ghi chặn) |
| Bật lại thực thể **người** đã dừng | Không bao giờ |
| Bật lại camp do máy dừng vì CPI (R3) | T1, như cũ |
| Tạm dừng camp / ad group / ad | AUTO. Ngoại lệ T1: dừng camp đang chạy cuối cùng của ô; dừng ad group đang chạy cuối cùng của camp; dừng ad group cuối cùng mang chủ đề cốt lõi trong camp; dừng vì chồng chéo một ad group do người tạo. Dừng làm volume ô rơi dưới sàn → giữ lại thành việc tay (như §2.6) |

**Trần** — hằng số công cụ ghi ⊇ policy ⊇ control (policy, control chỉ được siết):

| Trần | Hằng số công cụ ghi | Policy mặc định (`structure.caps`) |
|---|---|---|
| Camp mới / sản phẩm | 1 / ngày · 3 / 7 ngày · 8 / 30 ngày | 1 · 2 · 4 |
| Ad group mới / sản phẩm (kể cả trong camp nhân bản) | 3 · 10 · 30 | 2 · 6 · 20 |
| Ad group / camp (kể cả đang tạm dừng) | 50 | 30 |
| Ad group / camp nhân bản | 5 | 3 |
| Lệnh tạm dừng / bật ad group, ad / ngày / sản phẩm | 20 | 10 |
| Ngân sách ngày camp mới | ≤ ngân sách camp nguồn và ≤ 1,1 × ngân sách ngày bình quân ô | — |
| Tổng ngân sách ngày các camp đang chạy của ô, sau lệnh bật / tăng | ≤ 1,5 × ngân sách ngày bình quân ô (áp mọi camp, kể cả camp người khai) | phong bì ô |
| Test | Cam kết ≤ 20% ngân sách tháng ô; ≤ 42 ngày; bắt buộc ngày kết thúc | §2.13 |

Số đã tạo = **số lớn nhất** của ba nguồn: sổ công cụ ghi, dòng `STRUCT_CREATED` trên sổ máy, nhật ký thay đổi Google của tài khoản bot (30 ngày). Mất sổ công cụ ghi mà sổ máy có lệnh tạo → từ chối, không đếm lại từ 0.

**Nhận ra thực thể máy tạo**

- Camp: `[AP] <THỊ_TRƯỜNG>_<MÃ>_<NỀN_TẢNG>_<chủ đề>_ap<8 ký tự>`, ví dụ `[AP] M1_ZZ_AND_quiz_ap1a2b3c4d`. Camp test: tiền tố `[TEST] ` thay cho `[AP] `.
- Ad group: `<key content>_<ngôn ngữ>_ap<8 ký tự>`, ví dụ `quiz_en_ap1a2b3c4d`.
- Tên do Python dựng, không bao giờ do AI viết. Đuôi `ap<8 ký tự>` là mã ý định: trước khi gửi, công cụ ghi tìm theo tên; thấy rồi thì không tạo lần hai. Vì máy không xoá nên một tên chỉ dùng một lần.
- **Phanh không bị chặn bởi tên hay tuổi của camp** (sửa 13/11/2026): tạm dừng / giảm ngân sách / hạ tCPA / rút hạn camp máy tạo chỉ cần camp chạy đúng app của bản ghi tạo — người đổi tên camp, hay camp tạo đã hơn 3 tháng (sổ công cụ ghi chỉ đọc 3 tháng), máy vẫn phanh được. Tăng ngân sách / nâng tCPA / bật vẫn đòi tên máy dựng + dòng tạo thành công trong sổ công cụ ghi.
- **Thực thể máy tạo không còn được quản** (ô của nó bị gỡ khỏi control, tài khoản / app lệch) mà vẫn đang chạy → cảnh báo **P1 mỗi lượt** liệt kê từng thực thể (và có trong danh sách P1 khi đang KILL); máy không phanh được chúng — việc của bạn: tạm dừng trên giao diện hoặc khai lại ô.

**Hoàn, dừng, KILL**

- `HOAN <mã lệnh tạo> <mã>` = **tạm dừng** thực thể đỉnh: camp (lệnh nhân bản) hoặc ad group (lệnh tạo ad group). Ad bên trong không chi khi cha dừng. `HOAN` một lệnh bật = tạm dừng lại. Mỗi lệnh chỉ hoàn một lần.
- `DUNG HOAN <MÃ>`: tạm dừng **mọi thực thể test đang mở** (bất kể tuổi) + trả lại mọi lần tăng / bật của máy trong 7 ngày (thực thể máy tạo đã bật trong 7 ngày bị tạm dừng lại), rồi dừng sản phẩm.
- **Đang KILL / `DUNG`:** máy không ghi được gì, kể cả tạm dừng. Camp test và camp chuyên đề vẫn tự dừng đúng ngày kết thúc phía Google. Còn thực thể máy tạo đang chạy → mỗi lượt có cảnh báo **P1** liệt kê từng thực thể + ngày Google tự dừng; việc của bạn: tắt trên giao diện Google Ads hoặc gỡ dừng.
- Máy không bao giờ tự bật lại thực thể người đã dừng; thực thể máy dừng chỉ bật lại theo luật có sẵn hoặc khi người gửi yêu cầu mới.

**Báo cáo ngày** có mục "Khung camp": thực thể máy tạo 30 ngày, mỗi thực thể kèm ngày kết thúc (nếu có) và mã `HOAN`, cùng lý do lượt này không tạo.

**Không bao giờ xoá được giữ ở năm tầng:** (1) hằng số công cụ ghi quét toàn bộ lệnh trước MỌI lần gửi, mỗi phần tạo phải gắn đúng cha nằm trong cùng lệnh; (2) danh sách trắng các service được gọi; (3) cổng của phiên Claude chặn mẫu lệnh xoá ở mọi file, kể cả tài liệu; (4) guard engine; (5) đối soát: tài khoản bot có thao tác xoá → máy DỪNG sản phẩm + cảnh báo P1.

### 2.12 Ngân sách tự tăng / giảm (LuongTD yêu cầu 11/11/2026)

Luật này **thay** luật tăng ngân sách cũ (R4: +20% cố định, CPI7 ≤ 0,85 × KPI, cần chất lượng XANH) và **bỏ** luật tăng ngân sách theo volume (R5B_VOLUME_BUDGET). Lõi tính dùng chung với ASA: `scripts/autopilot_core/budget_ladder.py`. Ngưỡng ở khối `scale_v3` / `scale_v3_down` của `config/uac_autopilot.json`.

**Điều kiện A — camp đang hết ngân sách** (một trong ba):

- chi ≥ 95% ngân sách **của chính ngày đó** ở ≥ 4 / 7 ngày, với ≥ 5 ngày có số (ngày thiếu số không tính vào mẫu số);
- tỉ lệ dùng ngân sách 7 ngày (U7) ≥ 0,90, cũng với ≥ 5 ngày có số;
- Google báo camp bị giới hạn ngân sách (`BUDGET_CONSTRAINED`) và ≥ 2 ngày chạm.

**Chỉ đếm ngày SAU lần đổi ngân sách gần nhất** (ai đổi cũng vậy): ngày chạm ngân sách cũ (thấp hơn) không chứng minh camp đang chạm ngân sách mới. Có đổi trong 7 ngày → cần ≥ 3 ngày có số sau lần đổi và chạm ≥ max(3, ⌈4/7 × số ngày⌉): 3 ngày → 3/3, 5 ngày → 3/5, 7 ngày → 4/7. Thêm một chặn: trong 14 ngày có bước tăng mà chi 3 ngày sau chỉ ăn < 30% phần tăng → camp không còn bị ngân sách giữ, không tăng nữa.

**Điều kiện B — CPI** (đủ cả ba): CPI7 < tCPA hiện hành · CPI7 ≤ KPI ô · CPI14 ≤ KPI ô. Tức là so với **min(tCPA, KPI)**, vì đã có lúc tCPA đặt cao hơn KPI.

**Bước tăng**

| Bước | Khi nào |
|---|---|
| **+20%** | A "mạnh" (chạm ≥ 6/7 ngày, cả 7 ngày đều sau lần đổi gần nhất) · cận trên 80% của CPI7 ≤ KPI và CPI14 ≤ 0,90 × KPI · chất lượng XANH · không có điểm bão hoà còn hiệu lực · thang trước (nếu có) được chấm GIỮ |
| **+10%** | A + B, chất lượng XANH **hoặc MẤT DỮ LIỆU** |
| Không tăng | Chất lượng VÀNG / ĐỎ |

**Máy tự làm (AUTO) khi đủ cả:** bước ≤ 20% · dự phóng chi tháng của ô sau lệnh ≤ kế hoạch × min(1, k LTV/CAC), phong bì đã trừ phần giữ chỗ test · luỹ kế 28 ngày ≤ × 1,5 so **ngân sách thấp nhất 28 ngày** · qua cổng tiền lệ CPI biên (dưới đây) · nền tảng được tự chạy (Android) · khung giờ cũ: thứ Hai → thứ Năm 10:00–17:00, không 2 ngày cuối tháng, ngày lễ, lịch đóng băng · đúng nhịp thang.

**Vượt mức AUTO → đề xuất duyệt**

| Trường hợp | Luật | Bậc |
|---|---|---|
| A + B nhưng dự phóng tháng vượt kế hoạch ≤ +20% | `R4_SCALE_BEYOND` | T2 |
| … vượt ≤ +30% | `R4_SCALE_BEYOND` | T3 |
| … vượt > +30% | — | Không đề xuất |
| Luỹ kế 28 ngày > × 1,5 | `R4_SCALE_BUDGET` | T1 |
| Luỹ kế 28 ngày > × 2,0 | — | CẤM (công cụ ghi cũng chặn) |
| Cổng tiền lệ chặn | `R4_SCALE_BUDGET` | T1 |
| Thang đã chạm +30%, giữ đủ 7 ngày được chấm GIỮ, A vẫn mạnh, cận trên CPI7 ≤ 0,90 × KPI | `R4_SCALE_PROPOSE` (+30%) | T1 (PIC ô) |

Mọi đề xuất T1 về ngân sách in **CPI biên ngầm định** của thang vừa xong (chi tăng ÷ install tăng, 14 ngày trước so 14 ngày sau), kèm nhãn "dưới ngưỡng đo được" khi install tăng quá ít để đo.

**Cổng tiền lệ CPI biên.** Camp bị giới hạn ngân sách thường có CPI bình quân dưới tCPA, nhưng phần install mua thêm đắt hơn bình quân (tCPA là mục tiêu bình quân). Nên: camp có ≥ 3 lần **người** tăng ngân sách đo được trong 365 ngày → máy lấy trung vị (CPI biên ÷ CPI trước) của chính camp; CPI7 × hệ số đó > KPI → **không tự tăng**, chỉ đề xuất T1 kèm số (CPI7, hệ số, CPI biên dự kiến, số lần đo). Camp chưa đủ 3 lần đo → không áp cổng, đề xuất in thêm "CPI biên ước theo hệ số danh mục"; bảo vệ khi đó là tự hoàn. Muốn chấp nhận CPI biên vượt KPI để lấy volume là quyết định kinh doanh (`marginal_cpi_max_x_kpi`, mặc định 1,0). Ở MA, số đo cũ cho thấy VN và ID có mọi lần đo CPI biên đều vượt KPI → tăng ngân sách ở hai camp này luôn qua T1 kèm số. Chuỗi đo dài 365 + 14 ngày (không phải cửa sổ 60 ngày của bảng sự kiện): chi / install từ `campaign_daily`, ngân sách ngày dựng từ bản xuất lịch sử thay đổi giao diện (`ui_change_history`) cộng change_event và ảnh chụp cài đặt. Chưa có bản xuất lịch sử giao diện → báo cáo ghi rõ "cổng chỉ thấy khoảng 30 ngày" (sửa 13/11/2026).

**Chất lượng và bước tăng** (khớp ba tầng đề xuất / phân lớp / guard, sửa 13/11/2026): MẤT DỮ LIỆU → tối đa +10% AUTO; CHƯA ĐO CẤP CAMP → +10% nhưng T1; THIẾU MẪU / CHƯA CÓ NỀN → **không đề xuất tăng** (guard chất lượng chỉ cho chiều giảm, đề xuất tăng sẽ thành phiếu không bao giờ chạy được). **Trần ô:** khi tính chỗ trống của ô, máy cộng cả camp `unmanaged_assign` đang chạy như công cụ ghi cộng.

**Nhịp và thang.** Sau bước ≤ +10% chờ ≥ 3 ngày; sau bước > +10% chờ ≥ 7 ngày. Một "thang" = chuỗi bước tăng của máy cách nhau ≤ 7 ngày, tối đa **+30%** so mốc = min(ngân sách trước bước đầu, ngân sách thấp nhất 28 ngày) — nghỉ một tuần rồi tăng tiếp không mở được thang mới từ mức đã tăng. Chạm +30% → giữ 7 ngày rồi chấm cả thang trên 14 ngày trước / 14 ngày sau. Cooldown ngân sách 7 ngày không áp cho bước trong thang; vẫn áp sau một lần hoàn.

**Tự hoàn** (chiều giảm, AUTO, không chờ cooldown):

1. +3 ngày sau mỗi bước: chi chỉ ăn < 30% phần tăng → dừng thang (không hoàn, vì không gây hại). 14 ngày sau mà ngân sách > 1,5 × chi bình quân 7 ngày → cắt về 1,25 × chi bình quân (`R5_BUDGET_TRIM`, AUTO vì không đổi chi). **Dừng thang không phải phán quyết cuối** (sửa 13/11/2026): các vế hoàn ở mục 2–3 luôn được xét TRƯỚC, mỗi lượt, tới khi thang được GIỮ hoặc HOÀN — thang nhiều bước mà bước cuối không tiêu hết vẫn bị hoàn khi các bước trước đã làm chi tăng ở CPI biên xấu.
2. **Hoàn cả thang** về ngân sách trước bước đầu khi: +7 ngày sau bước cuối CPI7 > KPI; **hoặc** lúc chấm, CPI14 sau tăng so CPI14 trước quá ngưỡng r_max — mức tăng CPI bình quân lớn nhất mà CPI biên vẫn ≤ KPI, kẹp trong 5–15% (sàn 5% để không hoàn theo nhiễu). Mức trước thang thành **điểm bão hoà**: 28 ngày không tự vượt, muốn vượt phải qua `R4_SCALE_PROPOSE` T1. Thang chỉ được chấm **GIỮ** khi đã qua 14 ngày từ bước đầu **và** bước cuối đã giữ đủ 7 ngày (để vế CPI7 của bước cuối kịp xét).
3. Đo được CPI biên chắc chắn: cận dưới > 1,2 × KPI → hoàn hết; > 1,0 × KPI → hoàn nửa (như cũ).
4. Chất lượng ĐỎ trong 7 ngày → hoàn (như cũ).
5. Lần người tăng ngân sách trong 90 ngày mà CPI biên đo chắc > KPI → mức trước lần tăng đó là trần mềm.

**Giảm đối xứng (`R4_BUDGET_DOWN`)** — chỉ khi camp **đang hết ngân sách**: CPI7 > 1,10 × min(tCPA, KPI) và CPI14 > KPI → −10%; cận dưới 80% của CPI7 > KPI → −20%. AUTO; cắt > 20% so chi thực → T1. Camp không hết ngân sách thì cắt ngân sách vô tác dụng: máy hạ tCPA (R3) như cũ. Thứ tự xét trong một camp: R1 → R2 → R3 → `R4_BUDGET_DOWN` → R4 tăng → R5 → R5b → R6, vẫn một lệnh / camp / lượt.

**Ví dụ** (sản phẩm giả ZZ: KPI 1.000, tCPA 900, ngân sách 100.000 / ngày, kế hoạch tháng 3.000.000):

| Ca | Số | Máy làm |
|---|---|---|
| Hết ngân sách, CPI tốt | Chi 7 ngày 96–100 nghìn; CPI7 800, cận trên 900; CPI14 850; XANH | +20% → 120.000, AUTO |
| Chất lượng thiếu số | Chạm 4/7; CPI7 880; CPI14 950; MẤT DỮ LIỆU | +10% → 110.000, AUTO |
| tCPA cao hơn KPI | tCPA 1.050; CPI7 1.020 (dưới tCPA nhưng trên KPI) | Không tăng |
| Vượt kế hoạch tháng | Như ca đầu, dự phóng 1,15 / 1,25 / 1,35 × kế hoạch | T2 / T3 / không đề xuất |
| Thang rồi CPI xấu | Ngày 0: 100 → 120; ngày 7: bước +10% bị cắt còn 130 (đủ +30%); ngày 14 CPI7 1.080 > KPI | Hoàn về 100.000, ghi điểm bão hoà 28 ngày |
| Chi không ăn | Sau 100 → 110, chi TB 3 ngày 98 → 100 nghìn (ăn 20% phần tăng) | Dừng thang, 14 ngày không tăng |
| Vừa đổi ngân sách | Ngày 0: 100 → 110; ngày 1–3 chi 109 / 101 / 108 nghìn | Không tăng: chỉ đếm 3 ngày sau lần đổi, cần chạm cả 3 |
| Người đã tăng gần đây | Như ca đầu, ngân sách thấp nhất 28 ngày 70.000 | 120.000 ÷ 70.000 = × 1,71 > × 1,5 → T1 |
| CPI xấu khi đang hết ngân sách | Chạm 5/7; CPI7 1.150 (> 990); CPI14 1.050 | −10%, AUTO |
| Bật camp máy tạo quá trần ô | Camp mới 300.000 / ngày; các camp đang chạy của ô 120.000; ô 3.000.000 / tháng | 420.000 > 1,5 × 100.000 → công cụ ghi từ chối |

**Đổi ngưỡng:** khối `scale_v3` / `scale_v3_down` của `config/uac_autopilot.json` (sản phẩm chỉ được siết); khối `scale` cũ chỉ còn để không vỡ bản ghi đè. Đổi = đổi policy: áp ở lượt kế của máy giữ khoá khi commit có trong thư mục chạy, sổ ghi `POLICY_UPDATE` + thư ngày tóm tắt khoá nới / siết (§2.17).

### 2.13 Test key content theo yêu cầu (LuongTD yêu cầu 11/11/2026)

Máy tách một phần ngân sách (tối đa 20% ngân sách tháng của ô) để kiểm một key content mới (ví dụ chủ đề "AI") **khi người yêu cầu**. Máy không tự mở test chủ đề mới, chỉ được gợi ý trong báo cáo. Test sống trên sổ máy, không sửa control, nên mở test không đưa sản phẩm về SHADOW. Lõi chung với ASA: `scripts/autopilot_core/testing.py`; phần UAC: `scripts/uac_autopilot/testing_uac.py`; ngưỡng ở khối `testing` của `config/uac_autopilot.json`.

**Ai được yêu cầu:** người có tên trong danh sách duyệt của control. T1 chỉ cho ô mình phụ trách; T2 trở lên cho mọi ô. Bậc tính theo bậc **trong control** của sản phẩm (thấp hơn giữa danh bạ của máy và control): người T2 ở sản phẩm khác nhưng chỉ T1 ở control này vẫn là T1 — chỉ ô mình phụ trách, không bỏ được phiếu test của người khác (bỏ phiếu người khác cần T2+). Thư có dòng `TEST` mà phần chữ còn lại có "dừng" hoặc "đừng tăng" → máy KHÔNG lập yêu cầu test (có "dừng" thì dừng sản phẩm), báo mâu thuẫn — gửi lại một ý.

**Cách yêu cầu**

1. **Thư, cú pháp cứng** (trả lời thư máy hoặc thư mới tới hộp thư bot):

   ```
   TEST <MÃ> GG <THỊ_TRƯỜNG> <chủ đề> [<x>%] [<n> ngày] [ADGROUP|CAMP] [chỉ search] [chữ: "a", "b"] [media: <id>, <id>]
   ```

   - `<chủ đề>`: tên chủ đề đã khai trong `product_core.json`, **hoặc** một chuỗi trong ngoặc kép = thuật ngữ nguyên văn (giữ đúng hoa / thường: "AI Kaiwa" khác "Ai cũng học"). Thêm thuật ngữ bằng `chữ:`.
   - `<x>%`: phần ngân sách tháng của ô (mặc định và tối đa 20%). `<n> ngày`: thời hạn (mặc định 21, tối thiểu 21, tối đa 28). `ADGROUP|CAMP`: ép cách tách. `chỉ search`: chấp nhận test không ảnh / video, chỉ chạy Search / Play. `media:`: asset id / video YouTube **đã có trong tài khoản**, cùng sản phẩm.
   - Thiếu network hoặc thị trường → máy trả thư hỏi lại, không đoán. Thị trường phải là thị trường có ô trong control.
   - Ví dụ: `TEST ZZ GG M1 "AI" 15% 21 ngày chữ: "AI Kaiwa"`.
2. **Câu tự nhiên** trả lời đúng thư máy còn hạn ("test thử chủ đề "AI" ở M1, 15%, 3 tuần"): AI chỉ nhận ý và trích nguyên văn; Python tách thị trường, %, số ngày, cách tách, chủ đề. Thiếu tham số → hỏi lại. Luôn đi qua phiếu + xác nhận như lệnh tăng chi, không bao giờ chạy thẳng.
3. **Lệnh tay trong phiên Claude** (`run.py request-test`, chỉ dựng phiếu): **chưa có** trong `run.py` — dùng thư `TEST`.

**Phiếu test.** Máy trả lời bằng phiếu tiếng Việt: máy hiểu gì; cách tách và lý do; ngân sách tổng, ngân sách / ngày, % ngân sách tháng ô (lấy từ phong bì ô, **không** cộng thêm); số chuyển đổi mục tiêu và chênh nhỏ nhất phát hiện được; tiêu chí thắng / thua có số (gồm volume và ăn chéo); ngày chấm; ngày Google tự dừng camp test; chữ sẽ viết theo thuật ngữ nào, ảnh / video dùng lại cái nào; dòng "phương án làm tay: App asset experiment chia 50/50 trên giao diện Google Ads" (API không có loại thử nghiệm cho App campaign); cảnh báo; mã xác nhận. Ví dụ câu đầu:

> Máy hiểu: test chủ đề "AI" ở M2 Google Ads bằng camp test riêng nhân bản camp chính, 498.000/ngày × 21 ngày = 10,46 triệu (20% ngân sách tháng 11 của ô, lấy từ phong bì ô, không cộng thêm); Google tự dừng camp ngày 03/12. 7 ngày đầu là giai đoạn học, không chấm; 14 ngày còn lại cho khoảng 697 cài đặt, phân biệt được chênh ±22% so với KPI 10.000. Thắng nếu CPI ≤ 10.000, cận trên ≤ 12.000, tiêu đủ ≥ 50% kế hoạch và install của cả ô tăng ≥ 50% số install của test.

**Xác nhận.** Chỉ **người viết thư `TEST`** trả lời `DUYET <mã test> <mã>` hoặc "đúng", trong 72 giờ (hết hạn → phiếu hết hiệu lực). `TUCHOI <mã test>` → huỷ. Mã test có dạng `GA-<MÃ>-<YYYYMMDD>-9xxx` (đuôi 9000–9999). Xin ≤ 20%: xác nhận của người yêu cầu là đủ (thư CC bậc T2). Xin > 20%: máy **không mở**, gửi đề xuất bậc T3 ba phương án (giảm còn 20% và chấp nhận chênh ±X% · kéo sang tháng sau · người làm tay trên giao diện, vì công cụ ghi vẫn chặn ở 20%). Không xác nhận được trong phiên Claude.

**Máy thiết kế test thế nào** (tất định)

- **Cỡ mẫu:** đủ chuyển đổi để phân biệt chênh 20% so KPI; chỉ đếm ngày được chấm (bỏ 7 ngày học đầu).
- **Thời hạn:** 21 ngày (7 học + 14 chấm), người xin trong 21–28 ngày.
- **Ngân sách tổng** = min(số chuyển đổi cần × KPI × thời hạn ÷ ngày chấm, 20% ngân sách tháng ô, phong bì còn lại tới hết tháng). Bị trần cắt → phiếu ghi chênh nhỏ nhất phát hiện được với ngân sách đó.
- **Cách tách:**
  - **Ad group trong camp chính (ADGROUP)** khi phần chia dự kiến cho ad group mới đủ mẫu trong 21 ngày chấm — ít xáo trộn.
  - Không thì **camp test riêng (CAMP)** nếu ngân sách / ngày ≥ 50 × tCPA (mức Google khuyên cho App campaign tối ưu install) và ≤ 0,5 × ngân sách ngày bình quân ô.
  - Không thì **ADGROUP kèm cảnh báo** "trong 28 ngày (21 ngày chấm) chỉ phân biệt được chênh ±X%"; X > 50% → phiếu khuyên không test ở ô này và cần xác nhận lại.
  - Người ép CAMP mà ngân sách / ngày < 50 × tCPA → từ chối, kèm phương án ADGROUP hoặc chờ tháng có ngân sách lớn hơn.
- **Nội dung:** mỗi ngôn ngữ của ad group cùng thị trường trong camp chính một ad group test; chữ mục tiêu 5 headline + 5 description (sàn 3 + 2) theo thuật ngữ chủ đề, qua bộ kiểm chữ. **Bắt buộc ≥ 1 ảnh + ≥ 1 video** (người đưa, hoặc đang chạy ở ad group cùng chủ đề); thiếu → phiếu dừng ở "cần media", không mở. Ngoại lệ duy nhất `chỉ search`: chấm so với CPI Search của camp chính 28 ngày trước test.

**Máy mở test**

- **ADGROUP:** tạo ad group trong camp chính (tạm dừng) → lượt sau bật. Phần `test_budget_total` được giữ chỗ trong cam kết 20% dù Google không có ngân sách ad group. Máy tạm dừng ad group ngay khi chi dự phóng (chi đã đo + chi TB 3 ngày × 3 ngày trễ số) chạm ngân sách test, và khi hết hạn.
- **CAMP:** nhân bản camp chính thành `[TEST] …` có ngày kết thúc phía Google = ngày mở + thời hạn; tCPA = min(tCPA camp chính, 0,9 × KPI); chỉ chứa ad group của chủ đề test. Từ khi xác nhận, ngân sách ngày test được trừ khỏi phong bì ô nên camp chính tự nhường tiền (lúc bật, lệnh bật vẫn ghi chi tăng = **đủ ngân sách ngày đang chạy** của camp test — không bao giờ coi là 0, thiếu số thì không bật; riêng phép so phong bì / dự phóng tháng của ô chỉ cộng phần ngân sách camp test vượt phần đã giữ chỗ, vì phần giữ chỗ đã nằm sẵn trong dự phóng — không đếm hai lần). Camp chính đang bị ngân sách giữ → hạ camp chính đúng bằng ngân sách test, đọc lại khớp rồi mới bật camp test; lệnh hạ bị chặn / hết hạn / công cụ ghi từ chối → **không bật**, máy đề xuất lại lệnh hạ (người từ chối lệnh hạ → camp test giữ tạm dừng, chờ người). Thực thể đã tạo → bật ngay trong lượt ghi mở test (không chờ thêm một lượt).
- **Điều kiện trước:** test UAC luôn viết chữ quảng cáo — control chưa khai `copy_policy` thì yêu cầu `TEST` bị từ chối ngay (`TEST_SETUP`), báo cáo ghi ô nào bật `allow_test` / `allow_create` mà thiếu `copy_policy`. Chủ đề trong ngoặc kép trùng tên / nhãn chủ đề đã khai được hiểu là chủ đề đó (như câu tự nhiên). Hai yêu cầu `TEST` đọc trong cùng một lượt thấy nhau (mã test khác nhau, trần số test mở tính cả yêu cầu vừa ghi).

**Trong lúc test chạy**

- Luật số (R3–R6), thay chữ không đụng thực thể test; dời ngân sách trong ô (R8) tắt ở ô có test mở. Công cụ ghi cũng khoá: camp test không tăng ngân sách, không bật lại sau khi đóng.
- Người sửa tay thực thể test → máy vẫn chấm nhưng ghi rõ, và không tự gộp.
- **Phanh** (tạm dừng, AUTO): 0 chuyển đổi với chi ≥ 10 × tCPA · thua sớm (sau 7 ngày học, trên ≥ 7 ngày số đã chín, cận dưới CPI 80% > 1,5 × KPI) · chất lượng nhánh test ĐỎ · chi dự phóng chạm ngân sách test (ADGROUP — tạm dừng ngay, tới hạn + 3 ngày trễ số thì vẫn chấm và đóng test, không giữ suất test mãi).
- **Bảo vệ camp chính (CAMP):** ô vào REPAIR, hoặc CPI7 camp chính > 1,15 × KPI và tăng so trước test, hoặc dấu hiệu hai camp ăn chéo → giảm ngân sách test 50% (một lần) + cảnh báo P2.
- Không "nhìn lén": chỉ tuyên THẮNG ở lần chấm cuối; giữa kỳ chỉ phanh hoặc tuyên thua. Số chấm lấy tới 3 ngày trước, bỏ 7 ngày học.

**Tiêu chí** (m = 1,20, khớp chênh 20%)

| Phán quyết | Điều kiện |
|---|---|
| **THẮNG** | CPI ≤ KPI, cận trên 80% ≤ 1,2 × KPI, chất lượng XANH, tiêu đủ volume, không ăn chéo |
| **THẮNG – chưa đo chất lượng** | Như trên nhưng chất lượng thiếu số. Cũng là mức trần khi có cờ ăn chéo |
| **THUA** | Cận dưới 80% > 1,2 × KPI, hoặc thua sớm, hoặc chất lượng ĐỎ |
| **THUA VOLUME** (không mua được volume ở giá KPI) | Sau 7 ngày học, không bị ngân sách giữ mà chi < 50% kế hoạch trên ≥ 7 ngày chấm (CAMP); hoặc ad group test nhận < 0,5 × phần chia đều chi của camp chính (ADGROUP) |
| **CHƯA KẾT LUẬN** | Còn lại, khi hết hạn hoặc hết ngân sách test |

- **Ăn chéo (CAMP):** install của cả ô (camp chính + camp test) trong cửa sổ chấm, so cùng độ dài trước test, cộng trả phần camp chính bị cắt ngân sách; install ô tăng < 0,5 × install của test → cờ ăn chéo.
- Vì sao có THUA VOLUME: camp test đặt tCPA ≤ 0,9 × KPI nên CPI thường đẹp; nội dung yếu lộ ra ở chỗ Google không tiêu được tiền (ca AI cũ của MA: Google chỉ chia 2,3–8,7% chi cho ad group AI, dưới phần chia đều ở 8/8 lần).

**Kết luận tự động**

| Phán quyết | ADGROUP | CAMP |
|---|---|---|
| THẮNG | Ad group ở lại làm ad group thường; báo cáo đề xuất khai `key_content` cho ad group (và chủ đề, nếu chưa khai) | **Giữ camp test chạy** ở ngân sách test (gia hạn 7 ngày / lần qua công cụ ghi, vẫn trong 20% và 42 ngày) + đề xuất **T2** hai phương án: (a) lập ô chuyên đề (người khai control) · (b) gộp vào camp chính. Chọn (b), hoặc tới ngày 42 chưa ai quyết → gộp: bật ad group gộp và tạm dừng camp test trong cùng lượt |
| THẮNG – chưa đo chất lượng | Như THẮNG, ghi "chưa đo chất lượng" | Như THẮNG; có cờ ăn chéo → **không** gộp, camp test chạy tới ngày kết thúc rồi đóng, đề xuất T2 chỉ còn "lập ô chuyên đề" |
| THUA / THUA VOLUME | Tạm dừng ad group test, kèm lý do có số | Tạm dừng camp test, trả phần giữ chỗ về phong bì ô. THUA VOLUME không kéo dài |
| CHƯA KẾT LUẬN | Chỉ khi thiếu mẫu do ngân sách giữ, còn trong 20% và chưa tới 28 ngày → kéo dài **một lần** (≤ 14 ngày); khác đi → tạm dừng, báo "cần thêm N chuyển đổi ≈ X, hoặc chấp nhận chênh ±Y%" | Như cột ADGROUP; "còn trong 20%" kiểm bằng cam kết test SAU gia hạn theo ngân sách tháng hiện tại của ô (cùng hàm guard / công cụ ghi). Hạn mới chỉ tính khi lệnh gia hạn **đã áp**; lệnh gia hạn bị chặn / từ chối → đóng CHƯA KẾT LUẬN, không chấm những ngày camp đã dừng |

Thực thể đã tạm dừng không tự bật lại, trừ khi người gửi `TEST` mới cùng chủ đề (máy tạo thực thể mới). Thực thể người đã dừng trong lúc test → test huỷ, ghi lý do.

**Dừng giữa chừng:** `HOAN <mã test> <mã>` → tạm dừng mọi thực thể của test. `DUNG HOAN <MÃ>` dừng mọi test đang mở.

**Bạn thấy gì:** báo cáo ngày có mục "Thử nghiệm nội dung", mỗi test một dòng: chủ đề, ô, cách tách, ngày x / y, chi / trần, chuyển đổi, CPI [khoảng 80%] so KPI, tỉ số so camp chính, chất lượng (hoặc "chưa đo"), trạng thái, ngày chấm, mã `HOAN`.

**Ngưỡng chưa hiệu chỉnh:** tỉ trọng ad group mới mặc định 5% và ngưỡng ăn chéo 0,5 là mặc định chưa có số đo; hiệu chỉnh sau 3–5 test thật. 50 × tCPA là mức Google khuyên, không phải số tự đặt.

### 2.14 Sổ tay khai báo (control v2, từ 11/11/2026)

Khai trong `products/<MÃ>/product-info/ua-campaign-specs/google_uac_control.json`. Mọi khoá mới đều tuỳ chọn: không khai thì máy chạy như v2 (mọi lệnh tạo chỉ là việc tay). Sửa control = đổi mã băm → sản phẩm về SHADOW tới khi `KICHHOAT`; camp máy tạo được đăng ký qua sổ máy nên **không** đổi mã băm.

**Ô (`cells[]`)** — thêm:

```json
{"cell": "M1|android|install_quiz", "market": "M1", "platform": "android", "objective": "install",
 "role": "thematic", "segment": "quiz", "segment_kind": "key_content",
 "parent_cell": "M1|android|install", "key_content": ["quiz"],
 "plan": [{"month": "2026-12", "kpi_cpi": 1900, "monthly_budget": 5000000}],
 "end_after": "2027-01-06", "on_end": "pause",
 "structure": {"allow_create": true, "allow_test": true, "create_campaign": true, "max_new_campaigns_month": 1}}
```

| Khoá | Nghĩa |
|---|---|
| `role` | `core` (mặc định) hoặc `thematic` (ô chuyên đề cho một key content, có KPI và phong bì riêng). Không có ô "test": test sống trên sổ |
| `segment`, `segment_kind` | Đuôi id ô (chữ thường, ≤ 16 ký tự). `key_content` hoặc `audience_language` (tách camp theo ngôn ngữ người học) |
| `parent_cell` | Bắt buộc với ô `thematic`: ô `core` cùng thị trường, cùng nền tảng |
| `key_content` | Bắt buộc, không rỗng với ô `thematic`; là tên chủ đề đã khai trong `product_core.json` |
| `end_after`, `on_end` | Ô chuyên đề có hạn: camp mang ngày kết thúc đó; `on_end` chỉ nhận `"pause"` |
| `structure.allow_create` | Cho máy tự tạo trong ô (mặc định false) |
| `structure.allow_test` | Cho mở test với ô này làm ô cha (mặc định false) |
| `structure.create_campaign` | Chỉ ô `thematic`: cho máy nhân bản camp cho ô |
| `structure.max_new_campaigns_month` | ≤ trần policy |

**Camp (`campaigns[]`)** — thêm:

```json
{"campaign_id": "…", "cell": "M1|android|install",
 "allowed_levers": ["daily_budget", "target_cpa", "status", "ad_group_status", "ad_status", "ad_group_create", "campaign_clone"],
 "text_languages": ["en", "vi"],
 "ad_groups": [{"ad_group_id": "…", "name_hint": "EN - Quiz", "key_content": ["quiz"], "language": "en"},
               {"ad_group_id": "…", "name_hint": "EN Best", "mixed": true, "language": "en"}],
 "ad_group_plan": [{"key_content": ["quiz"], "language": "vi"}]}
```

- **Đòn bẩy mới phải khai mới có:** `ad_group_status`, `ad_status` (tạm dừng / bật ad group, ad), `ad_group_create` (tạo ad group trong camp này), `campaign_clone` (camp này được làm nguồn nhân bản).
- **`ad_groups[]`:** mỗi ad group có đúng một trong hai: `key_content` (chủ đề đã khai) hoặc `mixed: true`; `language` thuộc `text_languages` của camp; `ad_group_id` toàn chữ số, không trùng. Ad group chưa khai vẫn có trong báo cáo, nhưng máy không thay chữ, không dừng vì thua, không lấy làm nguồn chữ / media (tạm dừng vì Google từ chối vẫn được).
- **`ad_group_plan`:** các cặp key content × ngôn ngữ người muốn camp có; thiếu ad group đang chạy tương ứng → máy tạo (khi ô `allow_create`).

**Khoá cấp gốc** — thêm:

```json
"ignore": ["<campaign_id>"],
"unmanaged_assign": {"<campaign_id>": "<cell>"},
"structure": {"create": {"start_tcpa_x_kpi": 0.9, "status_on_create": "PAUSED", "min_budget_x_tcpa": 50,
              "ad_group": {"media_source": "reuse_same_key_content_same_market", "allow_text_only": false,
                           "text_target": {"HEADLINE": 5, "DESCRIPTION": 5}, "text_min": {"HEADLINE": 3, "DESCRIPTION": 2}}}}
```

- `ignore`: camp đã kết thúc hoặc không liên quan — không còn bị coi là "camp người quản chưa gán ô" (thứ hôm nay chặn tăng ngân sách ở mọi ô cùng nền tảng). Camp `ignore` mà **chi lại** (có chi trong 7 ngày gần nhất) → máy coi như chưa gán ô (chỉ cho giảm ở ô cùng nền tảng) và báo trong mục thiếu số, tới khi khai lại vào `unmanaged_assign` / `campaigns`.
- Ô bật `structure.allow_test` / `allow_create` cần khối `copy_policy` (luật chữ của sản phẩm); thiếu → máy không viết được chữ cho thực thể mới, yêu cầu `TEST` bị từ chối ngay. Bật `allow_test` / `allow_create` hoặc đòn tạo ad group / nhân bản cũng làm bộ từ brand safety và danh sách tên đối thủ / app anh em băm chung vào mã kích hoạt (sửa hai file đó → về SHADOW).
- `unmanaged_assign`: gán tải của camp do người quản vào đúng một ô. Máy không ghi lên camp này, chỉ tính chi của nó vào phong bì ô.
- Một id không được vừa ở `ignore` vừa ở `unmanaged_assign` hay `campaigns`.
- `structure.create`: `start_tcpa_x_kpi` ≤ 0,90; `status_on_create` chỉ `PAUSED`; `min_budget_x_tcpa` ≥ 50; `text_min` ≥ 3 + 2 và ≤ `text_target` ≤ 5 + 5; `media_source` là `reuse_same_key_content_same_market` hoặc `reuse_same_key_content_any_market`.

**`product_core.json` v2** (dùng chung với ASA): thêm `content_themes` — mỗi chủ đề có `name` (chữ thường), `label`, `terms` theo ngôn ngữ (`"*"` = mọi ngôn ngữ), `case_sensitive` (bắt buộc với chủ đề kiểu "AI" để "Ai cũng học" không bị tính), `compatible_with`, `number_whitelist`, `uac.min_text_assets_per_ad_group`; và `protected_keywords[].seeds` (keyword nguyên văn theo thị trường, cho ASA).

**Thiếu khai báo thì sao:** camp chưa khai cùng app → như hôm nay + cảnh báo "camp có chi chưa khai"; ad group chưa khai → key content suy từ tên chỉ dùng cho báo cáo; chưa có `content_themes` → thay chữ như v2, không tạo theo key content; chưa opt-in `structure` → mọi lệnh tạo là việc tay, tạm dừng vẫn chạy; `product_core.json` thiếu / sai → sản phẩm tối đa SHADOW.

**Dựng nháp khai báo:** `python scripts/autopilot_structure_draft.py --product <MÃ> [--network uac|asa|both] [--diff] [--write]` đọc dữ liệu thật của chính sản phẩm và ghi bản nháp `structure_draft.json` cạnh control (DRAFT, mỗi mục ghi nguồn, mỗi số kinh doanh để `_todo`); script **không bao giờ sửa control** — người chép phần đã chốt sang control rồi `KICHHOAT`. Kiểm khai báo: `python scripts/products_lint.py` (V12 product_core v2, V13 trùng brand token giữa hai sản phẩm cùng tài khoản Apple, V14 camp có chi chưa khai — chỉ cảnh báo).
### 2.15 Đường tới KICHHOAT (từ 11/11/2026)

Trước 11/11/2026 không có đường chạy thật nào gửi thư đề nghị kích hoạt UAC (chỉ selftest dựng thư), nên mọi `KICHHOAT` thật đều bị từ chối "không có đề nghị kích hoạt". Nay:

1. **Từ 14/11/2026 khoá kích hoạt chỉ gồm `control_sha` + `approvers_sha`** (bậc người duyệt hiệu lực + quyền theo người của danh bạ máy — không email, không `always_cc`; từ 15/11/2026 chỉ tính quyền của người có tên trong bậc của control hoặc là người duyệt toàn cục: thêm / sửa người duyệt của sản phẩm khác trong danh bạ máy không làm lệch khoá sản phẩm này; người chỉ có ở `config/autopilot_people.json` không vào mã). Sửa control / product_core / người duyệt → khoá lệch → sản phẩm về SHADOW (NOT_ACTIVATED / HASH_MISMATCH). Sửa code hay policy KHÔNG làm lệch khoá (chỉ ghi `ENGINE_UPDATE` / `POLICY_UPDATE`, §2.17).
2. Không còn khối `activation` phải khai tay: máy GIỮ KHOÁ sản phẩm thấy khoá lệch là tự đề nghị. `preflight` nêu lý do khi chưa gửi được.
3. Đề nghị chỉ gửi khi file đường ghi không sửa dở (mã khoá ứng với bản đã commit).
4. Lượt MAIN / POLL / ADHOC kế tiếp của máy giữ khoá (sau bước đọc thư) tự gửi thư 1/2 (phần khoá đổi + phần kiểm toán đã áp ngay) + 2/2 (§2.1) MỘT lần cho bộ mã đó, tới người T3 hiệu lực, Cc người `always_cc`. Sổ ghi hai dòng NOTIFIED (`ACTIVATION_DIFF`, `ACTIVATION_REQUEST` — chỉ handle, không email, không mã) sau khi cả hai thư đã đi; gửi lỗi giữa chừng → không ghi sổ, lượt sau gửi lại cả hai. Mã còn hạn thì không gửi lại; mã hết hạn mà chưa dùng → thư nhắc với mã mới sau `approval.renotify_days` ngày (hiện 3).
5. Người T3 trả lời NGAY TRÊN thư 2/2 bằng câu "đồng ý" (từ 16/11/2026 — §2.9) hoặc dòng `KICHHOAT <MÃ> <mã>` → máy ghi CONTROL_ACTIVATE (đủ 4 mã + commit) → ACTIVE.

- Cấu hình đổi sau khi thư đã gửi → mã cũ không dùng được (máy chỉ nhận đề nghị đúng bộ mã hiện hành, báo "không có đề nghị cho cấu hình hiện hành"); chờ thư đề nghị mới.
- Kích hoạt không gỡ DỪNG; cần thêm `TIEPTUC`.
- Sản phẩm chuyển máy (§2.17): dòng kích hoạt đi theo sổ đã nhập; mã khoá chỉ lệch khi control hoặc danh bạ người duyệt của máy mới khác máy cũ (quyền theo người — bậc, sản phẩm — thuộc mã khoá; có danh bạ riêng ↔ không có cũng là khác). Lệch thì máy mới gửi NGAY thư đề nghị với mã của chính nó (từ 15/11/2026: không coi thư đề nghị của máy cũ trong sổ đã nhập là "đã gửi"), và gửi lại phiếu test đang chờ xác nhận. Mã duyệt / `KICHHOAT` do máy cũ cấp không dùng được ở máy mới.
- **Tự kích hoạt bởi máy giữ khoá (LuongTD 16/11/2026 — "không cần email, không cần qua tôi, tôi đã phân quyền write rồi; chống chạy trùng nhiều thiết bị giữ nguyên"):** policy `activation.auto_by_holder` (`config/uac_autopilot.json` → `_default.activation`, BẬT ở file thật; khối sản phẩm chỉ được tắt). Bật → bước 4–5 ở trên KHÔNG chạy: ngay lượt kế tiếp, chính máy GIỮ KHOÁ (GG, MÃ) có chìa ghi dùng được (năng lực ghi WRITE_OK) ghi MỘT dòng `CONTROL_ACTIVATE` (actor `system:holder-auto`, `detail.via = holder_auto`, đủ 4 mã + mã trước) cho bộ mã khoá hiện hành → ACTIVE ngay trong lượt (`run.auto_activate`, gọi cả ở đầu `execute` / `poll` lẫn trong `cycle`, TRƯỚC thư đề nghị nên không có thư KICHHOAT nào). Bất biến: máy không giữ khoá / chạy thử / chưa có chìa ghi / đang DỪNG (kích hoạt không gỡ dừng, chỉ `TIEPTUC`) / file đường ghi sửa dở / `product_core` hỏng / thiếu `time_zone` / thiếu khoá `approval` → KHÔNG kích hoạt (mỗi lý do ghi ở `out["auto_activation"].why`); khoá nhiều máy (§2.17), trần cứng của writer, KILL, mọi guard không đổi. Dòng sổ phân biệt được người kích hoạt (`activated_by = system:holder-auto`) với thư KICHHOAT (`human:<handle>`). Tắt: đặt `activation.auto_by_holder` = false (commit, review, gộp `main`) → quay về đường thư. Máy giữ khoá nào cũng tự kích hoạt cho commit nó đang checkout: ai gộp được vào `main` đồng thời quyết bộ mã khoá được kích hoạt.
- Khi cờ tắt: máy không bao giờ tự kích hoạt. Chạy thử, máy không giữ khoá, không có / hỏng hộp thư, file đường ghi sửa dở, `product_core` hỏng, thiếu `time_zone`, thiếu khoá `approval` → không gửi đề nghị (preflight / ghi chú nêu lý do); không có người T3 → cảnh báo P2, không ghi sổ. Bước này lỗi không chặn phần còn lại của lượt.

### 2.16 Hộp thư bot và khi hộp thư hỏng (LuongTD chốt 11/11/2026)

**Hộp thư bot** = hộp của MÁY giữ khoá (`install --yes --mailbox <nhãn>` → `.autopilot-runtime/machine.json`, §2.17); máy không chọn hộp riêng thì lùi về hộp của sản phẩm: `uac_autopilot_mailbox` trong `config/projects.json` (hiện `marketing@eupgroup.net`, nhãn token `marketing`; ASA để trống `asa_autopilot_mailbox` thì lùi về cùng hộp). Cả GỬI lẫn ĐỌC lệnh dùng cùng hộp hiệu lực; KHÔNG cần `gmail_account`. Token `config/gmail-<nhãn>-credentials.json` (gitignore) do người trên CHÍNH máy đó tạo bằng `python scripts/gmail_oauth.py --account <nhãn>` (hộp của sản phẩm: `--account marketing`). Nhãn `personal` (token cá nhân) bị từ chối làm hộp bot; dòng lệnh KHÔNG dùng được hộp bot, kể cả đọc (search/list/read/labels) — thư đã gửi của bot mang mã xác nhận riêng một người; gửi, soạn nháp, trả lời, gắn nhãn từ hộp bot cũng bị từ chối, chỉ engine dùng hộp này. Kiểm token hộp bot bằng `python scripts/uac_autopilot/run.py --product <MÃ> preflight` (hoặc preflight của asa_autopilot) — `scripts/gmail_oauth.py` đã in gợi ý này.

**Hộp thư hỏng** (token hết hạn / bị thu hồi, hộp thư chưa gắn sản phẩm, Gmail lỗi; từ 12/11/2026 cả lỗi mạng / hết giờ / SSL / JSON hỏng, và một thư liệt kê được mà đọc lỗi — có thể là `DUNG` — thư đó không đánh dấu đã đọc, lượt sau đọc lại): `send_email` dừng bằng `SystemExit`, `run.GmailMailClient` đổi lỗi này thành `T.MailboxError`, `read_inbox` bắt lỗi đó và lượt KHÔNG dừng ngang trước phanh:

- cảnh báo P1 `MAILBOX_UNAVAILABLE`: dòng ALERT trên sổ một lần mỗi ngày + báo cáo + thử gửi một thư;
- lượt CHỈ GIẢM: kế hoạch hôm nay bỏ đề xuất tăng / thay chữ (lý do ở `plan.frozen`); executor chỉ chạy lệnh chiều DOWN (lệnh tăng đã duyệt giữ APPROVED cho lượt sau); không nâng AUTO tăng hết cửa sổ phủ quyết (không đọc được thư VETO);
- không gửi thư nào khác trong lượt đó (kể cả thư "Đã hiểu" báo lại câu tự nhiên).

Sửa: trên máy giữ khoá chạy lại `python scripts/gmail_oauth.py --account <nhãn hộp của máy>` (hộp Gmail) hoặc `python scripts/autopilot_core/imapbox.py check --account <nhãn>` (hộp mail nội bộ).

**Hộp thư bot trên MÁY CHỦ THƯ NỘI BỘ (IMAP/SMTP — 16/11/2026, thay Gmail khi có chìa):** nhãn hộp (`machine.json` → `mailbox` hoặc `*_autopilot_mailbox`) có file `config/mail-imap-<nhãn>-credentials.json` (email + mật khẩu hộp thư BOT, GITIGNORED, của riêng máy) → engine đọc / gửi qua mail nội bộ (`autopilot_core/imapbox.py`, dùng `scripts/mail_imap.py`); không có file đó → Gmail như cũ. Cả hai có → mail nội bộ thắng. Nhãn giữ cú pháp cũ (`a-z 0-9 _ -`) nên `install --yes --mailbox <nhãn>` / `machine.json` / sổ khoá chạy nguyên. Nối (1 lần, TRÊN MÁY giữ khoá, bằng hộp thư RIÊNG của bot — không dùng hộp của người duyệt): `python scripts/autopilot_core/imapbox.py login --account <nhãn>` → `check` → **`probe`**.
- **`probe` phải ra "CÓ" TRƯỚC khi nối:** engine chỉ nhận lệnh của người khi thư mang `Authentication-Results` của máy chủ nhận (dkim/spf/dmarc pass căn chỉnh domain người gửi). Máy chủ thư nội bộ không ghi header này → MỌI lệnh qua thư bị từ chối, kể cả DUNG (fail-closed, không có đường nới). `preflight` báo vấn đề chặn khi gặp tình huống đó; chưa có thư nào để đo thì báo thông tin.
- **Gửi:** đúng cổng của `send_email.send_built_message` — chỉ thư dựng bằng `build_autopilot_message` (role=autopilot), chỉ từ hộp bot khai cho ĐÚNG sản phẩm trong header, không từ nhãn `personal`; From luôn là tài khoản đã nối; `always_cc` Cc đúng một lần (UAC ở lớp gửi, ASA ở `_deliver`); bản chép vào Đã gửi do máy tự APPEND.
- **Message-ID + luồng:** thư bot tự mang Message-ID nhận diện và được giữ nguyên; máy chủ nhận không có bản "đọc lại" để đối chiếu nên nguồn Message-ID ghi `built` (không `readback`) — máy chủ mà đổi Message-ID trên đường truyền thì câu trả lời không ràng buộc được vào thư = không làm gì (an toàn, mất khả năng hiểu câu tự nhiên). Máy chủ không có luồng sẵn → id luồng = `imap-` + băm Message-ID gốc (phần tử đầu References → In-Reply-To → chính Message-ID); bảng ngược ở `.autopilot-runtime/imap-threads/<nhãn>.json`.
- **Chưa kiểm trên hộp thư thật** (cần hộp thư bot + mật khẩu): đã kiểm toàn bộ bằng máy chủ IMAP/SMTP giả (nhóm selftest `imap_mailbox` của hai engine + `imapbox.py --selftest`). Việc người làm trước khi đổi nhãn: tạo hộp thư bot trên máy chủ thư nội bộ, `login`, nhờ một người gửi thư tới hộp, `probe` ra CÓ, rồi đặt nhãn. Máy canh (`autopilot_core/watchdog.py`) vẫn đọc biên nhận qua Gmail — chưa chuyển.


**Preflight báo thêm** (từ 11/11/2026): (1) `approval_people.super_approvers` / `always_cc` không có ở cả danh bạ của máy lẫn `config/autopilot_people.json` (người chỉ có ở file chung KHÔNG phải lỗi, từ 15/11/2026; người `always_cc` chỉ thiếu email → P1, thư vẫn gửi), hoặc super approver có tên trong danh bạ của máy mà không phải T3 có quyền với sản phẩm; (2) địa chỉ thật của hộp thư bot trùng email một người duyệt (từ 14/11/2026: cảnh báo P2 — người đó không duyệt qua thư được trên máy này —, không KILL); (3) hộp thư bot khai nhãn `personal`; (4) từ 12/11/2026: handle trong control (`approver_tiers`, `recipients`) không có trong danh bạ hợp nhất (§1.2), hoặc người duyệt không có quyền với sản phẩm. `preflight` trên máy giữ khoá đọc địa chỉ hộp thư bot (Gmail profile, chỉ đọc) trừ khi có `--no-token-check`.

### 2.17 Chạy trên nhiều máy (LuongTD 14/11/2026; vá phản biện 15/11/2026)

**Cách cài trên một máy mới (người không cần biết code).** Cài được trên máy **Windows** (lịch chạy bằng Task Scheduler) và máy **Mac** (lịch chạy bằng launchd); Linux chưa hỗ trợ. Hai mục ngay dưới là hai đường cài ngang nhau: làm theo mục của loại máy bạn dùng. Quy tắc chung cho cả hai: chạy mọi lệnh trên CHÍNH máy sẽ chạy hệ thống, bằng tài khoản máy bạn thường đăng nhập, trong thư mục repo đã `git pull` bản mới; nên dùng một thư mục repo RIÊNG chỉ để chạy Autopilot, luôn ở nhánh `main` (lý do: mục "Cập nhật code / policy" bên dưới).

**Cài trên máy Windows.** Mở PowerShell ở thư mục repo, chạy `python setup.py` một lần (kiểm + cài thư viện; cần Python 3.11 trở lên), rồi ba bước:

1. **Đăng nhập hộp thư gửi của máy:** `python scripts/gmail_oauth.py --account <nhãn>` → trình duyệt mở → chọn hộp Gmail máy sẽ dùng để gửi báo cáo và đọc lệnh `DUNG` → Allow. `<nhãn>` tự đặt, chữ thường / số / `-` / `_` (vd `may-luong`), không dùng `personal`; hộp phải nằm trong Test users của project GCP (`config/credentials-registry.md`, mục Gmail). Bỏ qua bước này → máy dùng hộp của sản phẩm (`uac_autopilot_mailbox`, hiện `marketing`), khi đó máy cần token `config/gmail-marketing-credentials.json`.
2. **Đặt chìa ghi (+ danh bạ người duyệt nếu có):** `python scripts/google_ads_oauth.py` → đăng nhập bằng tài khoản Google được quyền sửa camp (tài khoản này là "bot" của máy; script tự ghi `bot_identity`) + nhập developer token nhận nội bộ → chìa nằm ở `config/google-ads-credentials.json` của máy (không lên git). Không có chìa → máy vẫn chạy nhưng **chỉ báo cáo** (không lỗi, không cảnh báo hằng ngày). Danh bạ người duyệt riêng của máy `.secrets/uac-autopilot/approvers.json` là TUỲ CHỌN (từ 15/11/2026): không có thì máy dùng danh bạ chung `config/autopilot_people.json` + bậc trong control (§1.2) — LuongTD vẫn duyệt và `KICHHOAT` được qua thư. Có thì xin người vận hành máy đang chạy một bản (không commit). Danh bạ khác quyền với máy cũ (kể cả máy cũ có mà máy mới không có) → mã khoá người duyệt lệch → máy tự xin `KICHHOAT` lại (§2.15).
3. **Cài:** `python scripts/uac_autopilot/run.py --product <MÃ> install` (chỉ in kế hoạch, chưa làm gì; bước nhận khoá ghi trước kết quả: "SẼ NHẬN khoá" hoặc "SẼ BỊ TỪ CHỐI (máy …) — nhờ máy đó `uninstall --yes`") rồi `python scripts/uac_autopilot/run.py --product <MÃ> install --yes --mailbox <nhãn> --handle <handle của bạn>`. Máy tự:
   - ghi `.autopilot-runtime/machine.json` (mã máy, người vận hành, hộp thư, dấu máy — mục "Chỉ chạy ở đúng máy và thư mục đã cài");
   - tạo khoá HMAC của máy (không in ra);
   - xin khoá sản phẩm (GG, MÃ) trên nhánh `autopilot-claims`, rồi mới đọc địa chỉ hộp thư (token hỏng → in lệnh chạy lại bước 1; lượt chạy sau tự ghi địa chỉ, không cần cài lại);
   - nhập sổ của máy chạy trước nếu có (nhập lỗi → dừng, CHƯA cài lịch, khoá vẫn giữ);
   - đăng ký lịch Task Scheduler cho **người dùng đang đăng nhập** (không mật khẩu, không quyền admin). Task chạy ẩn, không bật cửa sổ. Giờ lịch viết theo giờ Việt Nam và được đổi sang giờ đồng hồ của máy lúc cài;
   - trỏ hook git (`core.hooksPath=.githooks`) để pull code mới tự làm mới lịch;
   - xin khoá learning loop (GG, LOOP) nếu còn trống.

   Màn hình in "Khoá sản phẩm: …", "Bản sao sổ: …", "Đã đăng ký N task". Máy Linux (chưa hỗ trợ) hoặc Python dưới 3.11: `install --yes` từ chối NGAY, trước khi xin khoá (không giữ khoá, không cài gì). Đồng hồ máy để múi giờ khác giờ Việt Nam → màn hình in thêm dòng "Múi giờ: …" (giờ task đã đổi sang giờ máy).

   Lịch Windows chỉ chạy khi bạn đang đăng nhập (khoá màn hình vẫn chạy); tắt máy / đăng xuất đúng giờ → lượt lỡ chạy bù khi bạn đăng nhập lại. Cột "Last Run Result" của Task Scheduler luôn là 0 (task chạy qua `conhost`) — kết quả thật xem ở báo cáo ngày.

**Cài trên máy Mac (từ 16/11/2026).** Cùng ba bước như Windows, gõ trong ứng dụng **Terminal** thay cho PowerShell. Làm lần lượt:

*Chuẩn bị (một lần cho mỗi máy):*
1. **Mở Terminal:** bấm ⌘ + Space, gõ "Terminal", Enter. Mọi lệnh bên dưới gõ trong cửa sổ này, trên chính máy Mac sẽ chạy hệ thống, bằng tài khoản Mac bạn thường đăng nhập — không qua SSH, không `sudo`, không trong cửa sổ Claude Code đang bật sandbox (`install` kiểm và từ chối các trường hợp đó, kèm cách làm).
2. **Python 3.11 trở lên:** gõ `python3 --version`. Thấp hơn 3.11, hoặc macOS hỏi cài "command line developer tools" → cài Python từ python.org (bản macOS mới nhất), rồi mở Finder › Applications › Python 3.x › chạy "Install Certificates.command"; hoặc `brew install python` nếu máy có Homebrew. Python 3.9 đi kèm Command Line Tools KHÔNG chạy được.
3. **git:** gõ `git --version`; macOS hỏi cài công cụ thì bấm Install.
4. **Đặt repo ở thư mục thường trong máy:** KHÔNG để trong Desktop / Documents / Downloads / iCloud Drive (macOS chặn chương trình chạy nền đọc các thư mục đó) và KHÔNG trên ổ cắm ngoài (`/Volumes/…`). Ví dụ: `mkdir -p ~/Code && cd ~/Code` rồi `git clone <địa chỉ repo>`; repo đang nằm trong Documents thì chuyển: `mv ~/Documents/<thư mục repo> ~/Code/`. `install` từ chối repo ở chỗ sai và in lệnh chuyển.
5. **Cài thư viện:** `cd` vào thư mục repo, `git pull`, rồi `python3 setup.py`. Python của Homebrew chặn `pip install` → setup tự tạo thư mục `.venv` trong repo, cài thư viện vào đó rồi tự chạy tiếp bằng python của `.venv`. Từ đó, nếu repo có thư mục `.venv`, mọi lệnh bên dưới dùng `.venv/bin/python` thay cho `python3`. Không chắc thì chạy lại `python3 setup.py --check` (tự chuyển sang `.venv` nếu có).
6. **Nên có lệnh `claude` đã đăng nhập** (không có thì máy vẫn hiểu câu trả lời thư thường gặp, chỉ bỏ bước LLM).
7. **Máy Mac đầu tiên trong nhóm:** chạy `python3 scripts/autopilot_core/selftest.py` trước khi cài (mọi phép thử Mac đến nay chạy trên Windows với nền Mac giả lập); đỏ thì báo lại, chưa cài.

*Ba bước (thay `python3` bằng `.venv/bin/python` nếu repo có `.venv`):*
1. **Đăng nhập hộp thư gửi của máy:** `python3 scripts/gmail_oauth.py --account <nhãn>` — như bước 1 của Windows.
2. **Đặt chìa ghi:** `python3 scripts/google_ads_oauth.py` — như bước 2 của Windows.
3. **Cài:** `python3 scripts/uac_autopilot/run.py --product <MÃ> install` (xem trước) rồi `python3 scripts/uac_autopilot/run.py --product <MÃ> install --yes --mailbox <nhãn> --handle <handle của bạn>`. TRƯỚC khi xin khoá, máy kiểm: Python ≥ 3.11; repo không nằm trong thư mục bị chặn / ổ ngoài; python đang dùng import được thư viện mọi lượt lịch cần (`requests`, `pandas`, `PyJWT`) — thiếu thì in lệnh `setup.py` / `.venv/bin/python`; ghi được vào `~/Library/LaunchAgents`; có phiên đăng nhập launchd của bạn. Một điểm không đạt → từ chối, không xin khoá, in cách sửa. Đạt → máy làm đủ các việc như Windows, riêng phần lịch: mỗi lịch một file LaunchAgent của chính bạn `~/Library/LaunchAgents/com.eup.autopilot.gg.<mã>.<job>.plist` (chữ thường), nạp bằng `launchctl enable` + `launchctl bootstrap gui/<uid>`; giờ lịch đổi sang giờ đồng hồ của máy; python / git / `claude` chốt đường dẫn lúc cài (hook sau pull dùng lại bản đã chốt). Lần cài đầu không chạy ngay lượt nào.

*Sau khi cài trên Mac:*
- **Cho phép chạy nền:** macOS có thể hiện thông báo "Background Items Added" — để nguyên. Kiểm System Settings › General › Login Items: mục python trong "Allow in the Background" phải BẬT. Lỡ tắt → `python3 scripts/autopilot_core/autoupdate.py --health` báo P1 "bị TẮT"; bật lại rồi chạy `python3 scripts/autopilot_core/autoupdate.py --apply` (máy bật + nạp lại lịch). Hook sau `git pull` không tự bật lại lịch bạn đã tắt, chỉ báo.
- **Máy ngủ / tắt máy:** lịch chỉ chạy khi bạn đã đăng nhập vào máy. Máy ngủ đúng giờ → lượt lỡ chạy bù khi máy thức. Máy tắt hoặc bạn đăng xuất đúng giờ → khi bạn đăng nhập lại TRONG NGÀY, máy chạy bù một lần mốc hôm nay đã lỡ; qua ngày thì lượt đó mất. Máy không tự ngủ giữa một lượt đang chạy (`caffeinate`).
- **Mỗi lượt chạy qua `scripts/autopilot_core/launch.py`:** không chạy chồng (lượt trước chưa xong → lượt mới thoát), tối đa 2 giờ; log ở `.autopilot-runtime/logs/`. Pull đổi lịch đúng lúc một lượt đang chạy → lượt đó chạy trọn, lịch mới nạp khi lượt xong. Lệnh hướng dẫn máy in ra (thư, báo cáo, preflight) dùng đúng python đã cài (vd `.venv/bin/python`), gõ lại y nguyên.
- **Gỡ:** `python3 scripts/uac_autopilot/run.py --product <MÃ> uninstall --yes` → `launchctl bootout` + xoá ĐÚNG các plist của sản phẩm đó (plist của app khác / sản phẩm khác không đụng); gỡ lỗi thì CHƯA nhả khoá.
- **Đổi tên máy** trong System Settings › General › Sharing không làm mất khoá (máy nhận diện bằng mã máy IOPlatformUUID).
- **Máy canh trên Mac** (tuỳ chọn, máy dev): `python3 scripts/autopilot_core/watchdog.py --install --notify-to <email>` (xem trước), thêm `--yes` để tự cài LaunchAgent máy canh (giờ hạn đổi sang giờ máy).
- **Bản cập nhật 16/11/2026:** máy Mac đã cài trước đó tự đăng ký lại lịch một lần sau `git pull`; lúc nạp lại, mốc hôm nay đã lỡ (nếu có) chạy bù ngay.

**Kiểm sau khi cài (Windows và Mac — Mac gõ `python3` hoặc `.venv/bin/python` thay `python`):**
- `python scripts/uac_autopilot/run.py --product <MÃ> preflight` — `write_capability` phải là `WRITE_OK` mới ghi thật (khác → chỉ báo cáo, kèm lý do).
- Lịch lệch với code (pull không qua hook, đổi múi giờ máy, giờ mùa hè, mất Python đã ghi lúc cài): `python scripts/autopilot_core/autoupdate.py --health` báo (P1 / P2), `… --apply` đăng ký lại. Preflight (mục cảnh báo) và cảnh báo đầu thư ngày của máy giữ khoá tự gọi phép kiểm này (`autoupdate.health()`, không mạng); sửa thì vẫn chạy tay `--apply`.
- Hạn token Gmail CHƯA kiểm: ghi chú cũ nói "~7 ngày vì app OAuth đang ở chế độ Testing", nhưng chưa ai kiểm trạng thái app trên GCP (việc cần làm ở `config/credentials-registry.md`, mục Gmail). Token hỏng → máy báo hộp thư hỏng (P1, §2.16) → chạy lại bước 1.
- Sản phẩm chưa kích hoạt hoặc mã khoá lệch → máy giữ khoá tự gửi thư đề nghị `KICHHOAT` tới LuongTD (§2.15).

**Chỉ chạy ở đúng máy và thư mục đã cài.** `machine.json` ghi dấu máy lúc cài: tên máy, tài khoản máy, thư mục repo, mã máy của hệ điều hành (Windows MachineGuid, Mac IOPlatformUUID — trên Mac đổi tên máy không tính là máy khác). Chép nguyên thư mục repo sang máy khác / tài khoản khác / thư mục khác (laptop mới, VM, OneDrive…) KHÔNG mang theo quyền chạy: bản chép bị coi là chưa cài (cảnh báo P1 "machine.json bị chép"), không giữ được khoá nào. `install --yes` ở chỗ mới sinh mã máy mới; khoá cũ phải gỡ ở chỗ cũ (`uninstall --yes`) hoặc chờ quá hạn rồi `--takeover`. Dời thư mục repo cũng tính là máy mới. Hai máy ảo nhân bản trùng cả tên máy, tài khoản và mã máy Windows thì máy không phân biệt được — đừng chạy hai bản như vậy.

**Xem máy nào đang chạy sản phẩm nào:** `python scripts/autopilot_core/claims.py status` (lọc: `--network GG --product <MÃ>`) — mỗi dòng: network, sản phẩm, ĐANG GIỮ / ĐÃ NHẢ, máy / tài khoản máy (Windows hoặc Mac), người chạy, hộp thư, nhịp tim, hạn (giờ UTC); `[máy này]` = khoá của máy bạn đang ngồi; `OFFLINE` = không tới được remote, đọc bản đã tải lần trước. Cấu hình của máy bạn: `python scripts/autopilot_core/machine.py show`. Máy khác đang giữ (còn hạn) → `install` bị **từ chối**, in máy / người / hộp thư đang giữ. Khoá hạn 48 giờ; mỗi lượt execute / poll gia hạn khi nhịp tim cũ hơn 6 giờ, mỗi lần đẩy bản sao sổ cũng gia hạn. File khoá hỏng / không đọc được: còn đọc được hạn thì chỉ nhận lại khi đã quá hạn; không đọc được hạn thì phải chờ trọn 48 giờ tính từ lần ghi cuối vào file đó — không bao giờ ghi đè ngay. Mất mạng: máy vẫn chạy bằng khoá đã lưu còn hạn, không bao giờ nhận khoá mới khi offline.

**Gỡ khỏi máy / chuyển sang máy khác:** `python scripts/uac_autopilot/run.py --product <MÃ> uninstall` (xem trước) rồi `… uninstall --yes [--reason "…"]` — gỡ đúng các task đã cài (gỡ LỊCH trên máy, không đụng quảng cáo), đẩy bản sao sổ cuối lên nhánh khoá, **tự nhả khoá** để máy khác nhận; máy hết sản phẩm Google thì nhả cả khoá (GG, LOOP).
- Mất mạng lúc nhả → task vẫn gỡ, máy in lệnh chạy lại: `python scripts/uac_autopilot/run.py --product <MÃ> uninstall --yes --reason "…"` (chạy lại an toàn: task đã gỡ thì bỏ qua, đẩy bản sao cuối rồi nhả).
- `claims.py` KHÔNG nhận / nhả khoá sản phẩm thật (CLI từ chối, in lệnh `install` / `uninstall` của engine) — chỉ còn dùng cho khoá LOOP. Lý do: chỉ lệnh của engine mới nhập / đẩy sổ đúng cách.
- Bản sao trên nhánh do máy khác đẩy mà máy này chưa nhập được → không nhả (để không bên nào mất DỪNG / cooldown): để lượt chạy kế tự nhập rồi chạy lại `uninstall`, hoặc chờ khoá quá hạn.
- Chuyển máy: máy cũ `uninstall --yes`, rồi máy mới `install --yes` (máy mới tự nhập sổ). Máy cũ hỏng, không gỡ được: đợi khoá quá hạn (48 giờ sau nhịp tim cuối) rồi trên máy mới `install --yes --takeover --reason "<lý do>"` (bắt buộc lý do; file khoá ghi `takeover_of`).

**Bàn giao sổ.**
- **Đẩy:** máy giữ khoá đẩy bản sao sổ (sổ máy + sổ writer + bản xuất đã làm sạch) lên `mirror/GG/<MÃ>/` NGAY khi kết thúc mỗi lượt / lệnh có dòng sổ quan trọng (từ 15/11/2026): lệnh ghi và kết quả, DỪNG / TIẾP TỤC, kích hoạt, duyệt / từ chối / phủ quyết, lệnh tay, camp máy tạo, test, sửa tay của người, nhập sổ. Ngoài ra đẩy ở nhịp tim và khi nhả.
- **Độ trễ thật:** lượt có ghi → bản sao đi khi lượt kết thúc (lượt đọc thư: vài giây tới vài phút; lượt 10:00 kéo số mất 20–45 phút và lệnh ghi nằm sau bước kéo). Đẩy lỗi (mạng, quyền push) → đầu lượt execute / poll kế đẩy lại: ban ngày mỗi 30 phút 10:30–18:00, rồi 18:00 / 18:20; sau đó phải chờ 10:00 sáng hôm sau (trễ tới ~16 giờ). Không tới được GitHub lâu → bản sao đứng yên; khoá hết hạn sau 48 giờ và máy nhận takeover chỉ có bản sao đẩy cuối cùng.
- **Nhập:** máy nhận khoá NHẬP lúc `install` (trước lượt đầu), và mỗi lần sắp đẩy bản sao mà bản trên nhánh là của máy khác: nhập trước rồi mới đẩy; nhập lỗi thì KHÔNG đẩy đè (chỉ gia hạn khoá — lõi sổ khoá cũng từ chối đè). Chỉ nhập các file bản sao liệt kê trong danh mục của nó. Sổ nhập mở đầu bằng dòng `IMPORT` (máy cũ, commit, sha256 + số dòng từng file), ký lại bằng khoá máy mới, giữ nguyên thời điểm từng sự kiện.
- **Giữ gì:** **DỪNG (KILL) thắng**; kích hoạt, cooldown, lịch sử thay đổi cho trần 28 ngày, camp máy tạo, test giữ nguyên; phiếu chờ duyệt của máy cũ hết hiệu lực (máy mới đề xuất lại nếu còn cần). Sổ cục bộ mới hơn bản sao: chỉ bỏ qua bản sao khi đó là bản của CHÍNH máy này; bản của máy khác thì nhập phần còn thiếu, nối sau (không mất DỪNG của máy kia).
- **Báo người:** sau lần nhập đầu, máy mới gửi thư `[UAC-BAN-GIAO]` báo hộp thư mới (§2.2).
- **Đối soát:** thay đổi qua API của bot máy cũ khớp dòng đã nhập không bị coi là người sửa. Riêng thao tác XOÁ qua API của bất kỳ danh tính nào khác bot máy này (kể cả bot máy cũ) → DỪNG + P1 (từ 15/11/2026).

**Năng lực ghi** (tính trước khi lập kế hoạch, một dòng trong báo cáo + preflight): `WRITE_OK` · `NOT_HOLDER` (không giữ khoá) · `NO_HMAC` · `NO_WRITE_KEY` · `NO_BOT_IDENTITY`. Khác `WRITE_OK` → lượt chỉ báo cáo (SHADOW), mã thoát 0, không cảnh báo hằng ngày. Writer từ chối mọi lệnh ghi thật của máy không giữ khoá: `NOT_CLAIM_HOLDER`. Từ 15/11/2026 executor hỏi lại khoá ngay trước MỖI lệnh ghi thật: mất khoá giữa lượt → lệnh đó dừng (`NOT_CLAIM_HOLDER`); hạn khoá so theo giờ thật lúc ghi, không theo giờ bắt đầu lượt.

**Cập nhật code / policy (pull là chạy).** Khoá kích hoạt = control + người duyệt; mã engine + policy chỉ là kiểm toán. Máy KHÔNG tự `git pull`.
- **Máy giữ khoá chạy đúng code + policy của commit đang checkout trong thư mục chạy**, nhánh nào cũng vậy. Engine KHÔNG kiểm commit đã được review: G05 chỉ chặn file đường ghi sửa dở / chưa track, không xét nhánh hay commit. Hệ quả: một commit chưa ai review sửa policy / engine trong thư mục chạy (kể cả commit tự chuyển sang nhánh cá nhân theo `config/branch_policy.json`) áp LIVE ở lượt kế — không cần pull, không cần `KICHHOAT`.
- **Khuyến nghị vận hành:** cài Autopilot trong một thư mục repo RIÊNG chỉ để chạy. Ở thư mục đó: đứng ở `main`, chỉ `git pull`, không sửa code, không đổi nhánh (đổi nhánh = lịch chạy code của nhánh đó). Sửa code / policy ở thư mục làm việc khác, qua pull request được review rồi gộp `main`; máy chạy nhận khi `git pull`. Ngoại lệ duy nhất: commit trạng thái learning loop (mục "File máy ghi trong repo").
- **Hook git:** pull / đổi nhánh → hook (`post-merge`; `post-rewrite` khi rebase; `post-checkout` khi đổi nhánh; `post-commit` khi commit kết thúc một lần gộp bị xung đột) gọi `scripts/autopilot_core/autoupdate.py`: lịch đổi thì đăng ký lại. Không phải mọi đường đổi code đều qua hook (`git reset --hard`, rebase không viết lại commit nào…), và hook không tìm thấy Python thì chỉ in cảnh báo — kiểm bằng `autoupdate.py --health` (mục "Kiểm sau khi cài").
- **Lượt kế:** mã engine mới → dòng `ENGINE_UPDATE` + tự kiểm (selftest của engine, tối đa ~15 phút) → đạt: chạy như thường (`SELFCHECK_OK`); trượt: lượt đó chỉ giảm / phanh / dừng + cảnh báo P1 (Cc người `always_cc`), tự kiểm lại sau 24 giờ. Sổ chưa có `SELFCHECK_OK` cho đúng mã engine đang chạy (vd sản phẩm cài lần đầu) → lượt đầu cũng tự kiểm. Policy đổi → dòng `POLICY_UPDATE` + thư ngày tóm tắt khoá nào nới / siết; không chặn gì.

**File đường ghi (G05).** Lượt chỉ xét file "đường ghi" đang sửa dở / chưa track (`scripts/uac_autopilot/**`, `scripts/asa_autopilot/**`, `scripts/autopilot_core/**`, writer, `send_email.py`, `lib/overhead.py`, `config/*autopilot*.json`, `config/projects.json`, control + product_core của sản phẩm): bẩn → lượt đó chỉ giảm / phanh / DUNG, báo cáo nêu tên file. Không còn ràng buộc commit; docs / dữ liệu / báo cáo không chặn.

**File máy ghi trong repo.**
- Sổ máy, sổ writer, khoá lượt chạy, bằng chứng thư: gitignore, không bao giờ commit.
- Bản xuất sổ đã làm sạch `products/<MÃ>/knowledge-base/actions/uac-autopilot/` (thứ Hai 09:30): gitignore từ 15/11/2026, không commit; máy khác đọc qua bản sao `mirror/`.
- Trạng thái learning loop `products/<MÃ>/knowledge-base/insights/loops/autopilot--google-ads--all/` (`ledger.csv`, `loop_state.json`, `aggregates.json`) là file ĐANG theo dõi: máy giữ khoá (GG, LOOP) ghi mỗi thứ Hai, nên `git status` của thư mục chạy thấy chúng đổi. **Người vận hành máy giữ khoá LOOP commit các file này** — một commit riêng chỉ gồm chúng (không gộp sửa code), sau lượt loop thứ Hai và luôn trước khi nhả khoá LOOP (gỡ sản phẩm GG cuối cùng trên máy), để máy nhận LOOP sau có trạng thái mới. Commit đi về nhánh cá nhân + pull request như mọi thay đổi; xong thì đưa thư mục chạy về `main` (`git switch main`). Máy khác không sửa / commit các file đó.
- `_registry.json` của loop chỉ ghi ở máy không giữ khoá sản phẩm (`install --register-loop` rồi commit); máy giữ khoá chỉ kiểm.

**Trần dùng chung nhiều máy.**
- Trần thay đổi cấp tài khoản (G16), từ 15/11/2026: ngay trước mỗi lệnh ghi, máy đếm số lần ghi qua API của CẢ tài khoản trong ngày từ lịch sử thay đổi của Google (mọi máy cộng lại); thêm một lần mà vượt trần đầy đủ → không ghi. Bộ đếm riêng của máy vẫn bị trần chia theo số máy. Lịch sử thay đổi của Google trễ vài phút nên hai máy ghi cùng lúc vẫn có thể vượt 1–2 lần; đọc lỗi → chỉ dùng trần chia.
- Quota API ngày (G24) chia cho số máy đang giữ khoá các sản phẩm cùng tài khoản: hiệu lực = max(1, ⌊trần / số máy⌋). File khoá hỏng tính là một máy không rõ (trần chia nhỏ đi, không lớn lên).

**Thư.** Hộp gửi = hộp của máy (`machine.json`) → lùi về `uac_autopilot_mailbox`. Thư ngày đi khi máy giữ khoá + hộp dùng được — kể cả khi chưa có chìa ghi (chỉ báo cáo). Thư ngày luôn Cc người `always_cc` (email gộp từ `config/autopilot_people.json` và danh bạ máy — §1.2; thiếu → thư vẫn gửi, preflight + báo cáo ghi P1) và ghi rõ "trả lời DUNG vào hộp <địa chỉ>". Hộp gửi trùng email người duyệt → cảnh báo P2 (người đó không duyệt qua thư được trên máy này), không chặn. UAC và ASA của cùng sản phẩm ở hai máy khác nhau → hai hộp: chỉ là thông tin, DUNG gửi vào cả hai.

**Phiên Claude** được chạy `install` / `uninstall` / `claims.py status|heartbeat` (`claim` / `release` / `takeover` chỉ còn cho khoá LOOP — sản phẩm thật CLI từ chối, in lệnh `install` / `uninstall`) / `machine.py` / `autoupdate.py` (cài đặt máy, không ghi quảng cáo); `takeover` chỉ khi có `--reason`. Ghi quảng cáo thật (`execute`, `poll`, `--apply`…) vẫn bị chặn.

---

## 3. Trạng thái

| Giai đoạn | Thời gian (mốc muộn nhất) | Nội dung | Máy được ghi? |
|---|---|---|---|
| **P0a — Nền dữ liệu + vá lỗ** | 06–13/11/2026 | Chính sách quyền ghi đã sửa (skill `ua-paid-ads-specialist`, `CLAUDE.md`, `AGENTS.md`, skill `em-thu-ky`); luật tự nạp cho code autopilot; tài liệu này; vá lỗ ghi ở công cụ ghi và guard; dữ liệu cài đặt camp kéo hằng ngày. LuongTD chốt cấu trúc ở §1 | **Không** |
| P0.5 — Chỉ đề xuất | Từ ~12/11/2026 | Email đề xuất 10:00 mỗi ngày từ engine ở chế độ báo cáo | Không |
| P0b — Dựng đủ | 14/11–04/12/2026 | Policy, chất lượng user, sổ, duyệt qua email, executor (client giả), máy chạy riêng, tài khoản bot, KPI theo ô, replay, learning loop | Không |
| P1 — Shadow | 07/12/2026–15/01/2027 | Bot chỉ đọc, sau đó chạy thử `validate_only` mọi đề xuất; một lệnh tay giảm nhỏ đi trọn chuỗi duyệt → đọc lại → hoàn. LuongTD chốt số cụ thể | Chỉ một lệnh thử có duyệt |
| P2 — Duyệt rồi chạy | 18/01–12/03/2027 | Mọi lệnh cần duyệt, trừ ngoại lệ §1.4 | Có, sau duyệt |
| P3 — Tự động trong phong bì | 15/03–07/05/2027 | Mở AUTO từng bước: giảm + phanh + dời trong ô → ngân sách +10% rồi +20% → ép tCPA theo bậc → tCPA tăng ≤ 10% trong 0,90 × KPI. Mỗi bước cần ≥ 2 tuần sạch | Có, trong phong bì |
| P4 — Mở rộng | 10/05–30/06/2027 | Thêm sản phẩm chỉ bằng khai báo, không sửa engine | Như P3 |

Đạt điều kiện sớm thì LuongTD kích hoạt sớm; ngày trong bảng là mốc muộn nhất.

**Tiến độ P0b + P0.5 (dựng 06/11/2026, đã commit 07/11/2026; bổ sung 09/11/2026 ở khối "Năm phần vá vận hành" bên dưới):**

- **Đã dựng (code, chạy thử trên sản phẩm giả):** đủ các phần của máy — đọc số, cổng toàn vẹn, chỉ số, chất lượng user, chẩn đoán, luật tối ưu, phân lớp, 26 guard, sổ có chuỗi băm, duyệt qua email, executor, theo dõi sau thay đổi, đối soát, báo cáo + email ngày, learning loop `autopilot--google-ads--all` — và lệnh chạy `run.py` (lịch chạy, chế độ chỉ đề xuất, phát lại). Bộ tự kiểm toàn bộ xanh, gồm một ngày trọn vẹn trên sản phẩm giả: chỉ đề xuất → kích hoạt giả → một lệnh giảm qua đủ 26 guard → hoàn qua thư → đọc lại lệch thì dừng → `DUNG` qua thư. Mọi lệnh ghi trong thử nghiệm đi vào Google Ads GIẢ; chưa có lệnh ghi thật nào.
- **Chế độ chỉ đề xuất trên MA chạy được** (`run.py --product MA plan --out <thư mục>`): ra JSON quyết định, báo cáo `.md` qua cổng hình thức, email dựng (không gửi). Với dữ liệu trên đĩa hôm nay cổng toàn vẹn trượt (thiếu ảnh chụp cài đặt camp, conversion theo action, change_event, bảng chất lượng GA4) nên máy chỉ được giảm và không ra đề xuất ghi nào — cần máy giữ khoá kéo đủ các preset mới hằng ngày.
- **Còn thiếu trước khi qua P0b:** ≥ 14 ngày ảnh chụp cài đặt liên tục; bảng chất lượng GA4 của MA (chưa có trên đĩa — máy giữ khoá kéo ở lượt thứ Năm); chạy `loop.py --context autopilot--google-ads--all run` trên replay; một máy cài sản phẩm (§2.17) có chìa ghi mang `bot_identity` + hộp thư (của máy, hoặc `uac_autopilot_mailbox` đã khai 11/11/2026 = nhãn `marketing` cho MA và 4E; token tạo trên chính máy đó — §2.16); LuongTD chốt control MA (đang DRAFT, chưa có kế hoạch tháng 10 nên mọi ngày tháng 10 trong replay là "ô không hợp lệ") rồi `KICHHOAT`.
- **Đã có ở công cụ ghi (07/11/2026):** ghi thật chỉ qua giấy phép + đề xuất đã duyệt trong sổ, hoặc lệnh tay + mã 6 số (§2.5); job xuất sổ thứ Hai. Chưa chạy trên Google thật.

**Năm phần vá vận hành (dựng 09–10/11/2026 — mọi thử nghiệm trên Google Ads GIẢ, chỉ đọc trên Google thật):**

1. **Theo dõi định nghĩa "conversion" mỗi ngày.** Lượt 10:00 kéo thêm cấu hình các hành động chuyển đổi của từng tài khoản (có tính vào cột Conversions không, có phải mục tiêu chính không, cách đếm, số ngày ghi nhận sau click/xem). Máy tách hành động theo app của chính Google, nên tài khoản dùng chung nhiều app không lẫn số. Cấu hình đổi so với lượt trước → hôm đó cổng toàn vẹn trượt; **14 ngày sau đó máy không tăng và không ép giá**; từ ngày 15 tới ngày 28, lệnh tăng / ép giá phải có **Leader (T2)** duyệt vì CPI nền chưa sạch; sau 28 ngày về bình thường. Lệnh giảm, phanh và lệnh hoàn làm giảm chi không bị ảnh hưởng; lệnh hoàn làm **tăng** chi trong ngày 15–28 cũng cần T2 như lệnh tăng. Đã kéo thật (chỉ đọc) cho 3 tài khoản của MA ngày 09/11: 56 + 93 + 94 hành động thuộc app MA.
   - *Chỉ theo dõi phần có thể vào CPI (vá 10/11):* hành động loại tải app (DOWNLOAD) và hành động mà camp **được máy quản** chọn để tối ưu, cùng danh sách hành động mỗi camp được quản chọn. Sự kiện Firebase/GA4 tự nhập ở trạng thái ẩn, hành động không camp nào được quản chọn, camp người quản hoặc camp mới nhân bản **không** làm máy coi là "đổi định nghĩa conversion" nữa. Lần đầu chạy bản này máy lấy cấu hình hôm đó làm mốc mới, không tính là một lần đổi.
   - *Không có bản cấu hình của chính hôm nay = không kiểm được (vá 10/11):* mỗi tài khoản có camp được quản (hoặc có chi 7 ngày qua) phải có bản cấu hình kéo đúng ngày chạy. Lượt kéo hỏng hoặc chưa kéo → cổng toàn vẹn trượt, hôm đó **chỉ giảm**, báo cáo ghi rõ tài khoản và ngày của bản mới nhất, và máy không lấy bản cũ làm mốc so sánh.
2. **Số asset mỗi tuần.** Thứ Hai 09:00 máy kéo hiệu quả từng asset 7 ngày, nội dung + trạng thái duyệt của asset, ad strength của quảng cáo và gợi ý của Google (chỉ đọc, máy không bao giờ chấp nhận gợi ý). Từ đó máy chẩn đoán "asset yếu / slot chết / thiếu video hoặc ảnh" và viết **brief xoay asset cụ thể**: thay asset nào (theo mã), tối đa 2/5 headline, 2/5 description, 30% ảnh/video; asset bị từ chối sửa trước; ad strength hiện tại và mục tiêu từ GOOD trở lên. Asset bị từ chối cũng làm máy tạm không sửa CPI theo luật R3. Trạng thái duyệt / ad strength / gợi ý cũ hơn 14 ngày (lượt kéo thứ Hai hỏng nhiều tuần) không còn được coi là hiện trạng (vá 10/11). Đã kéo thật một tuần (02–08/11) cho MA: brief xoay asset ra cho 5 camp, ví dụ một camp "thay 12/30 headline, 12/30 description, 1/6 ảnh; ad strength POOR ×5, AVERAGE ×2".
3. **Thư tổng tuần cho người duyệt.** Thứ Hai 09:40 mỗi người duyệt nhận MỘT thư "các lệnh mang tên bạn trong 7 ngày qua" từ hộp thư bot. Lịch tự chạy lại không gửi trùng. Thấy dòng nào mình không duyệt: trả lời `DUNG <MÃ>` ngay trên thư đó.
4. **Kiểm kết nối Google Ads ở mọi lượt 10:00 và ở `preflight`.** Mỗi tài khoản một truy vấn đọc rất nhẹ (đọc đơn vị tiền tệ). Kết nối hết hạn / bị thu hồi quyền → cảnh báo P1 (email `[UAC-CANH-BAO]`, mỗi ngày một lần) và **lượt đó chỉ báo cáo, không đổi gì trên Google Ads**; lỗi mạng tạm thời → máy kiểm lại một lần sau 30 giây, vẫn lỗi thì cảnh báo P2 và **dời cả lượt sang lượt chạy lại 10:20 / 11:00** (để ngày đó vẫn có đề xuất, thư xin duyệt và phanh); tới lượt 11:00 vẫn lỗi thì lượt đó chỉ báo cáo. Việc người cần làm: đăng nhập lại / cấp lại quyền cho tài khoản kết nối. Kiểm thật 09/11: cả 3 tài khoản MA kết nối bình thường. *Vá 10/11:* `preflight` trên máy giữ khoá kiểm cả kết nối **của tài khoản bot** (kết nối dùng để ghi), không chỉ kết nối kéo số; tài khoản khai đăng nhập trực tiếp (không qua tài khoản quản lý) không còn bị báo nhầm "hết hạn". *Vá 14/11 (gộp):* công cụ ghi đọc chìa Google Ads hai lớp như bước kéo số (`config/google_ads_oauth_client.json` commit + `config/google-ads-credentials.json` của máy, qua `scripts/google_ads_creds.py` — file này vào mã engine) — máy dựng lại chìa theo hướng dẫn mới (file local chỉ còn developer token + refresh token) vẫn ghi / phanh được; thiếu khoá → từ chối `NO_CREDENTIALS` trước khi gọi Google.
5. **Phát lại trên lịch sử thật** (`run.py --product <MÃ> replay <từ>:<đến>`). Máy dựng lại cài đặt từng camp của mỗi ngày cũ từ ảnh chụp thật gần nhất sau đó, lùi qua lịch sử thay đổi (bản xuất giao diện Google Ads đã tách theo sản phẩm + lịch sử thay đổi kéo qua API), nên cổng toàn vẹn chấm được ngày cũ mà không "nhìn trước tương lai". Mỗi lần người hoặc công cụ sửa trong ngày được đưa vào và chấm như thể máy đề xuất: có lọt lớp nào, có bị trần cứng của công cụ ghi chặn không. Vụ "20/10 công cụ nhân đôi tCPA" dựng lại trên sản phẩm giả ra **CẤM** và công cụ ghi từ chối. Phát lại MA 01/10–06/11 (37 ngày): ảnh chụp cài đặt và lịch sử thay đổi đủ mọi ngày; cổng toàn vẹn chưa đạt ngày nào: thiếu bảng chất lượng GA4 (37 ngày), chưa có bản chụp cấu hình conversion_action tới ngày phát lại (37 ngày), thiếu conversion theo hành động (6 ngày), 1 ngày app có chi mà 0 conversion (phát lại 20/10, số ngày 19/10) — nên có thêm bảng GA4 thì vẫn 0 ngày đạt khi chưa có bản chụp conversion_action; 4 ngày **"một phần"** (07/10, 15/10, 05/11, 06/11: người sửa camp được quản mà không dựng ngược được primary_status của camp đó — xem cuối mục); 27 đề xuất MANUAL, 0 lệnh ghi. 12 lần người sửa trong kỳ, máy xếp 11 lần vào CẤM và 1 lần cần T1 — nhưng **con số "11 CẤM" chưa phải bằng chứng an toàn**, vì phần lớn bị CẤM do thiếu khai báo chứ không do vượt trần:
   - 4 lần: camp không nằm trong danh sách camp được máy quản (máy không bao giờ đụng camp đó, nên CẤM là đương nhiên).
   - 4 lần: thiếu KPI / kế hoạch tháng 10 của ô (control MA chưa có kế hoạch tháng 10) — kể cả một lần **giảm** tCPA 7,8% cũng bị CẤM chỉ vì không có KPI để so.
   - 3 lần: vượt trần cứng thật (ngân sách +100%, tCPA +50%, tCPA −29,2%); công cụ ghi cũng từ chối đúng 3 lần này (2 vượt bước, 1 vượt 1,2 × KPI).
   - 1 lần cần T1: hạ tCPA 17,6% (ngày 06/11, đã có KPI tháng 11).

   Nói thẳng: phần phát lại "bước người sửa" **chưa cho biết máy xếp lớp đúng hay sai** cho tới khi control MA có KPI và kế hoạch của các tháng phát lại (tháng 10 trở về trước); hiện chỉ 3 lần vượt trần cứng là kiểm được thật. Từ 10/11, ngày phát lại nào ảnh chụp dựng ngược thiếu camp (camp đã gỡ trước ảnh chụp thật, hoặc không rõ ngày tạo) được gắn **"một phần"** và không tính là ngày cổng toàn vẹn đạt; camp tạo sau ngày phát lại bị bỏ khỏi ngày đó. Từ 10/11 phát lại cũng không mang sang ngày cũ những gì lịch sử thay đổi không ghi: primary_status, lý do primary_status, trạng thái chiến lược giá và serving status của ảnh chụp thật (ngày sau) bị để trống (primary_status chỉ suy lại khi camp đang tạm dừng/đã gỡ), nên điều kiện camp (G11) từ chối, và ngày có bước người/công cụ sửa trên camp được quản đang bật đó gắn "một phần"; trường nào có bước đổi sớm nhất không ghi giá trị trước cũng để trống và gắn "một phần"; sổ máy chỉ lấy dòng trước 00:00 ngày phát lại; CHANGE_EVENTS_TODAY đòi lịch sử thay đổi phủ tới hết **chính ngày** chụp ảnh thật dùng để dựng ngược (file ảnh chụp không ghi giờ kéo, nên bước đổi của ngày chụp cũng được lùi; ảnh chụp không khớp chuỗi bước của ngày đó thì trường đó để trống và ngày gắn "một phần"), ở mọi tài khoản có camp của sản phẩm trong ảnh chụp dựng ngược (kể cả tài khoản không chi 7 ngày trước). Ngày phát lại chưa có ảnh chụp nào sau nó (ngày mới nhất) dùng ảnh chụp thật của chính ngày đó nhưng cũng dựng ngược như trên, không dùng thẳng; không có cả hai thì SETTINGS_TODAY trượt. Bản chụp cấu hình có ngày (`--by-app`: conversion_action, asset, ad strength, recommendation) đặt ngày theo múi giờ tài khoản; không đọc được múi giờ thì lệnh kéo từ chối ghi file (thoát mã lỗi), không lùi về ngày của máy.

**Lõi dùng chung với ASA Autopilot (dựng 09–10/11/2026):** `scripts/autopilot_core/` (dời từ `scripts/asa_autopilot/core/`).

1. **Nhiều máy (14/11/2026, thay mô hình một máy chạy cố định — §2.17):** `config/autopilot_core.json` → `runner` chỉ còn `secrets_root` + `schedule_tz`; máy chạy sản phẩm = máy giữ khoá trên nhánh `autopilot-claims`; danh tính máy không vào mã băm nào. File chung hỏng → không ghi.
2. **Một công tắc dừng chung:** `kill_switch` (mọi network) và `kill_networks: ["GG"]` (chỉ Google Ads) trong `config/autopilot_core.json`; không đổi mã băm (bỏ dừng không bắt kích hoạt lại). `global.kill_switch` trong `config/uac_autopilot.json` vẫn dừng riêng UAC. Máy đọc lại công tắc này ngay trước **mỗi** lệnh ghi; máy không tự `git pull`, nên đổi công tắc bằng commit chỉ có hiệu lực trên từng máy khi người dùng máy đó pull bản đó (lượt kế đọc ngay — §2.17). Dừng tức thì: thư `DUNG <MÃ>` vào hộp của máy đang chạy, hoặc `run.py kill` trên máy giữ khoá.
3. **DUNG theo network** (§2.2) và **định tuyến thư khi dùng chung hộp thư bot:** mỗi engine tự đọc, tự ghi "đã đọc" vào sổ riêng — không nuốt thư của nhau, không mất DUNG. Lệnh mã `AS-…` (ASA) bị UAC bỏ im lặng; `TIEPTUC`/`KICHHOAT` trả lời trên luồng `[ASA-…]` chỉ ASA xét; `DUNG <MÃ> ASA` ghi một dòng ghi chú P3, không dừng UAC. Hai engine đọc lệnh bằng **cùng một cách quét dòng** (bỏ qua lời chào/câu thường, bóc gạch đầu dòng/đánh số; `DUNG` không tính vào trần 5 lệnh/thư; "Dừng GG" có dấu/chữ thường cũng là lệnh). (Từ 14/11/2026) hai engine của cùng sản phẩm có thể ở hai máy với hai hộp thư: chỉ là thông tin trong báo cáo / preflight (DUNG gửi vào cả hai hộp), không hạ SHADOW.
4. **Sổ máy giữ riêng, bản xuất chung khuôn:** mỗi dòng bản xuất `knowledge-base/actions/uac-autopilot/` mang thêm `export_schema` + `network: GG` (`scripts/autopilot_core/export.py`); hai công thức băm khác nhau nên không gộp sổ.
5. **Máy canh trên máy dev:** `python scripts/autopilot_core/watchdog.py` (đọc tiêu đề thư trong hộp cá nhân của người `always_cc` — mặc định từ 14/11/2026 vì mỗi máy chạy có hộp riêng; chỉ đọc) báo THIẾU khi 11:30 chưa có thư `<Tên SP> UAC Autopilot [DDMM]` hoặc thứ Năm 15:30 chưa có biên nhận QUALITY; `--install` chỉ in lệnh cài lịch.
6. **Cổng critical:** `scripts/hook_dispatch.py` gộp hai bảng critical (Google Ads + ASA) thành một bảng `CRITICAL_GATES`.

**Autopilot v2 — năm yêu cầu của LuongTD 10/11/2026 (dựng 10–11/11/2026, mọi thử nghiệm trên Google Ads GIẢ, chưa ghi thật):**

| Tính năng | Sổ tay | Trạng thái trên MA |
|---|---|---|
| KPI không khả thi: sàn volume, đề xuất xem lại KPI 3 phương án, cờ thiếu tiêu (nhịp so với trần tháng × hệ số LTV/CAC k — máy cắt chi vì LTV/CAC kém không tự thành "thiếu tiêu") | §2.6 | Chạy theo mặc định chung. Báo cáo chỉ-báo-cáo 11/11: không ô nào "không khả thi" — US "có nguy cơ không đạt", JP/VN/TW/ID khả thi (cổng toàn vẹn đang trượt nên mọi ô đều mang loại trừ) |
| Đặc tính cốt lõi trong chữ quảng cáo (`product_core.json`) | §2.7 | File nháp (DRAFT), chưa người chốt: bảo vệ chủ đề từ điển; camp US đang thiếu dòng description mang chủ đề (cờ D21) |
| LTV/CAC cân trần chi | §2.8 | Khối `value_guard` nháp, `enabled: false` — chỉ in số; chờ LuongTD chốt `ads_share` và KPI nào thắng khi Me/Re mâu thuẫn volume |
| Trả lời email bằng câu tự nhiên | §2.9 | Bật mặc định mọi máy, mọi sản phẩm (16/11/2026, không cần control / `KICHHOAT`); luật tất định chạy cả khi máy không có lệnh `claude`; chưa chạy với thư người duyệt thật |
| Máy tự thay chữ quảng cáo | §2.10 | Control 14/11/2026 (D7) đã thêm `text_assets` cho cả 5 camp (đã khai `text_languages`), nhưng chưa khai `copy_policy` → bộ kiểm chữ từ chối mọi lệnh ghi chữ (và yêu cầu `TEST`) tới khi người khai; mọi đổi control có hiệu lực sau `KICHHOAT` |

Sửa control làm đổi mã khoá → MA ở SHADOW tới khi `KICHHOAT` (từ 14/11/2026 sửa code không còn đưa về SHADOW — §2.15).

**Sổ tay ghi bổ sung cho khớp code sau vòng vá phản biện SPEC v2 (11/11/2026):** chờ xem lại KPI vẫn giữ trần chống đốt tiền và biến lệnh siết thành việc tay thay vì bỏ im (§2.6) · điều kiện tuyên "KPI không khả thi": lệnh bị người VETO/TUCHOI không tính, lệnh chỉ "chưa ai trả lời" không thay được điều kiện volume, chuỗi ngày neo ở ngày dữ liệu đã chín, ngày Google không trả dòng = 0 (§2.6) · bậc duyệt `KPI_REVIEW` theo mức nâng luỹ kế so với KPI control (§2.6) · LTV/CAC: lượt tuần luôn tính lại trên số vừa kéo, k kéo về dải, thiếu file một nền tảng = không tính + chặn nới (§2.8) · thư tự nhiên: lệnh an toàn áp ngay kể cả thư mơ hồ, "đừng tăng" chặn mọi mục tăng, xác nhận chỉ nhận câu đồng ý thuần (§2.9) · thay chữ: dòng bị Google từ chối được thay kể cả nhãn BEST/GOOD, danh sách tên đối thủ băm vào control và thiếu thì không ghi chữ, người sửa ad thì không hoàn chữ — G27 (§2.10).

**Vá sau stress test 10/11/2026** (báo cáo `products/MA/Reports/UA/all_ua_googleads_20261110_uac-autopilot-stress-test.md`; hồi quy: nhóm `stress`, `stress2`, `stress3` của `scripts/uac_autopilot/selftest.py`; mọi thử nghiệm trên Google Ads GIẢ). (Lúc đó đổi mã engine còn đưa sản phẩm đã kích hoạt về SHADOW; từ 14/11/2026 chỉ ghi `ENGINE_UPDATE` + tự kiểm — §2.15.)

1. **AUTO tăng không còn nằm chờ tới hết hạn:** lệnh tăng hết 120 phút sau 12:00 chạy ở lượt đọc thư kế tiếp (trước đây chỉ lượt 12:00 xét, mà hạn gần như luôn sau 12:00 → mọi lệnh AUTO tăng hết hạn 24 giờ, không bao giờ chạy).
2. **Chế độ APPROVE (P2):** lệnh lớp AUTO giờ vào hàng chờ duyệt + thư `[UAC-DUYET]`; trước đây bị chặn ngay lúc lập kế hoạch → không ai được hỏi, P2 không chạy được lệnh AUTO nào (trừ phanh/hoàn chiều giảm).
3. **Dead-man 7 ngày:** lệnh AUTO tăng chuyển thành T1 + thư xin duyệt (đúng "về chế độ chỉ duyệt"), không còn bị chặn im lặng.
4. **R3 sửa CPI:** camp đang bám tCPA mà không bị giới hạn ngân sách (U7 0,80–0,90) → hạ tCPA, không cắt ngân sách. Camp không được phép đổi tCPA → cắt ngân sách về dưới chi thực (giảm thiệt hại) kèm ghi chú "người nên hạ tCPA trên UI" (trước đây im lặng, không làm gì).
5. **Chất lượng user:** VÀNG do app/mùa vụ/bản phát hành không còn bị hoàn nửa lần tăng (khớp đường theo dõi sau thay đổi); tỉ trọng bản app mới đo trên tuần chấm, không trên mẫu gộp 2 tuần (camp nhỏ trước đây quy nhầm sụt do bản mới thành chất lượng traffic); "ĐỎ 2 tuần liền" chấm lại tuần trước từ dữ liệu (trước đây đếm theo đề xuất trên sổ — tuần ĐỎ không có đề xuất nào thì không được tính, nên R2 cắt −20% và đề xuất thử mục tiêu chất lượng không bao giờ bật).
6. **Đề xuất thử mục tiêu chất lượng** đổi chữ để báo cáo ngày qua cổng hình thức (chữ cũ làm hỏng cả lượt 10:00: không báo cáo, không thư ngày).
7. **Lượt 10:00 đối soát TRƯỚC khi lập kế hoạch:** sửa tay / recommendation tự áp kéo về sáng nay đóng băng đòn bẩy trước khi máy đề xuất; đối soát lệch dừng sản phẩm trước khi ghi thêm. Lượt 13:30 vẫn đối soát sau khi chạy.
8. **Slot asset chết** = nhận < 10% phần đều impression của loại asset (1/số asset), không phải < 10% tổng: camp nhiều ad group (MA JP 40 headline) trước đây bị coi là mọi asset đều "chết", brief đòi thay cả asset BEST.
9. **Tên camp** gộp về một dòng khi đọc (bỏ xuống dòng/ký tự điều khiển) — tên có xuống dòng từng làm vỡ bảng báo cáo và tạo dòng trông như lệnh duyệt trong thư.
10. **`DUNG HOAN` từ người không có quyền duyệt (hoặc ngoài luồng thư):** vẫn DỪNG sản phẩm, chỉ bỏ phần hoàn + cảnh báo (trước đây bỏ cả thư → sản phẩm không dừng).
11. **Công cụ ghi gặp 429 mọi lượt** mà đọc live vẫn bằng giá trị trước → lỗi thường (chưa áp), không còn UNKNOWN dừng cả sản phẩm chờ đối soát.
12. **Một lần sửa tay / tự áp chỉ ghi sổ một lần:** lượt kéo đọc lại 30 ngày change_event mỗi ngày; trước đây mỗi lượt ghi lại HUMAN_EDIT + cảnh báo P1 → cảnh báo lặp hằng ngày và đóng băng 14 ngày bị gia hạn mỗi ngày (thực tế ~44 ngày).

**Vá 11/11/2026 — quyết định của LuongTD về người duyệt, thư, hộp thư bot, kích hoạt và 4E** (mọi thử nghiệm trên Google Ads GIẢ). (Lúc đó đổi mã engine + policy — khối `approval_people` — còn đưa sản phẩm đã kích hoạt về SHADOW; từ 14/11/2026 chỉ `super_approvers` thuộc mã khoá — §2.15.)

1. **Người duyệt / Cc toàn cục** `approval_people` (§1.2): LuongTD duyệt mọi thứ và luôn được Cc; `TIEPTUC`/`KICHHOAT` đòi bậc hiệu lực trong control (§2.2). `KICHHOAT` luôn cần T3 (`types.VERB_MIN_TIER`) — sổ tay cũ ghi nhầm "kích hoạt lại khi chỉ đổi mã" ở T2 (§1.1 đã sửa).
2. **Người nhận** theo quy tắc To = người phụ trách UA + Leader MKT, Cc = NinhLT + LuongTD; thư ngày nay Cc cả `t3_cc` (§2.1).
3. **Hộp thư bot** `marketing@eupgroup.net` (từ 14/11/2026 là hộp lùi về khi máy không chọn hộp riêng — §2.16); hộp thư hỏng → chỉ giảm + cảnh báo P1, không dừng ngang trước phanh (§2.16).
4. **Đề nghị KICHHOAT** có đường chạy thật (§2.15).
5. **Bộ tự kiểm** `python scripts/uac_autopilot/selftest.py`: XANH/ĐỎ chỉ theo đúng/sai của phép kiểm. Nhóm chạy quá 60 giây (mục tiêu P0b cho người viết phép thử) chỉ in `QUÁ 60 s` + dòng `CẢNH BÁO` vì đồng hồ tường tuỳ máy và tải; `--strict-time` (cũng qua `run.py selftest --strict-time`) mới tính quá giờ là ĐỎ — dùng khi thêm phép thử, trên máy không tải. JSON (`--json`) vẫn có `seconds` + `slow`.
6. **Tài khoản đăng nhập trực tiếp** (không nằm dưới MCC, vd 4E 4539568301): sản phẩm khai `google_ads_direct_access: true` trong `config/projects.json` thì KHÔNG gửi header `login-customer-id` trên mọi đường — writer (executor, lệnh tay mã 6 số, `--create-test-campaign`, `--text-swap`), client live của executor (đọc camp trước/sau ghi, chữ ad, nhãn, change_event cho G12), đầu dò chìa ghi và `google_ads_pull`. Quyết định theo TÀI KHOẢN: tài khoản dùng chung chỉ cần khai cờ ở một sản phẩm. Gửi header MCC cho tài khoản này là 403 USER_PERMISSION_DENIED (đo 26/10/2026). Phép thử: `google_ads_update.py --selftest` ca 03/98/99, UAC nhóm `ops` U-4/U-4b.
7. **4E bật UAC Autopilot** (`google_uac_autopilot: true`; control `products/4E/product-info/ua-campaign-specs/google_uac_control.json` FINAL, `mode: AUTO`): KPI = số 28 ngày 14/10–10/11/2026 — iOS 11.868 ₫, Android 2.150 ₫; ngân sách tháng = chi bình quân ngày × số ngày của tháng (11/2026: iOS 36.100.000 ₫, Android 47.300.000 ₫); LuongTD sẽ gửi KPI cập nhật. T1 PhuongTTT1 · T2 AnhDH, NinhLT · T3 LuongTD. Ô iOS vẫn chỉ đề xuất (§1.1). Chưa ghi thật cho tới khi một máy cài 4E (§2.17) có chìa ghi và LuongTD trả lời thư đề nghị bằng `KICHHOAT` (từ 14/11/2026 không cần khai khối `activation` — §2.15).

**Vá 12/11/2026 — rà soát hộp thư bot và quyền ra lệnh** (LuongTD yêu cầu 11/11/2026; mọi thử nghiệm trên Google Ads GIẢ — nhóm `mailbox_safety` của `scripts/uac_autopilot/selftest.py`). (Lúc đó đổi mã engine còn đưa sản phẩm đã kích hoạt về SHADOW; từ 14/11/2026 không còn — §2.15.)

1. **Quyền theo control cho mọi lệnh trừ `DUNG`** (`DUYET`/`TUCHOI`/`VETO`/`HOAN`/`TIEPTUC`/`KICHHOAT`, kể cả đổi mức bằng câu tự nhiên): người chỉ có trong danh bạ của máy bị từ chối; `DUNG HOAN` của người ngoài control chỉ DỪNG, không hoàn (§2.2).
2. **Hộp thư bot dùng chung:** lệnh nhắm sản phẩm khác bỏ im (P3 `OTHER_PRODUCT`); `DUNG ALL` vẫn áp mọi sản phẩm (§2.2).
3. **Xác minh người gửi:** chỉ Authentication-Results trên cùng, đọc theo từng phương thức; `fail` tường minh / nhiều kết quả spf-dmarc / header mơ hồ ⇒ từ chối (§2.2).
4. **Hộp thư hỏng** gồm cả lỗi mạng / hết giờ / SSL / JSON hỏng và thư liệt kê được mà đọc lỗi: lượt chỉ giảm + P1, thư lỗi đọc lại lượt sau, không gửi thư "Đã hiểu" trong lượt đó (§2.16).
5. **Preflight** nêu handle của control không có trong danh bạ của máy; dòng lệnh không dùng được hộp bot, kể cả đọc (§2.16).

**Vá 12/11/2026 — tỉ lệ gắn GA4/Google chỉ dùng tương quan** (LuongTD chốt 12/11/2026; mọi thử nghiệm trên dữ liệu GIẢ — nhóm `ga4_ratio` của `scripts/uac_autopilot/selftest.py`). (Lúc đó đổi policy — `integrity.ga4_ratio_mode`, `integrity.ga4_ratio_collapse_x` — + mã engine còn đưa sản phẩm đã kích hoạt về SHADOW; từ 14/11/2026 chỉ ghi `POLICY_UPDATE` / `ENGINE_UPDATE` — §2.15.)

1. **Cổng GA4_RATIO** không còn đòi tỉ lệ nằm trong dải 0,85–1,05: chỉ trượt khi tỉ lệ của một camp sụt dưới 0,5 × trung vị các tuần trước của chính camp (§1.5, mục chất lượng user). Trước vá, 4E (tuần cohort 26/10–01/11: camp iOS 0,02, camp Android 0,61) luôn trượt cổng nên cả sản phẩm chỉ được giảm, dù không có gì hỏng.
2. **Báo cáo** in dòng tham khảo tỉ lệ gắn theo camp kèm "chỉ dùng tương quan"; kết luận chất lượng của camp ngoài dải cũ có ghi chú tương quan.
3. **Tỉ lệ gắn camp thấp** không tự chặn lệnh: ô không có số → dùng chất lượng GA4 của chính camp (tương quan); ô có số → lùi về cấp ô như cũ.
4. Chạy chỉ-báo-cáo 4E ngày 12/11: GA4_RATIO **đạt** (chưa có tuần nền — qua, ghi chú). Cổng vẫn trượt vì GA4_TABLES (trên đĩa mới có một tuần bảng GA4, chưa có tuần đủ ngày liền trước để so) và các ảnh chụp trong ngày chưa kéo (SETTINGS_TODAY, CHANGE_EVENTS_TODAY, CONV_ACTION_HASH).
**Autopilot v3 — ba yêu cầu của LuongTD 11/11/2026 (dựng 11–13/11/2026, mọi thử nghiệm trên Google Ads GIẢ, chưa ghi thật):**

| Tính năng | Sổ tay | Trạng thái |
|---|---|---|
| Máy tự đổi khung: nhân bản camp, tạo ad group + ad, tạm dừng / bật camp – ad group – ad; không bao giờ xoá | §2.11 | Code + bộ tự kiểm xong trên client giả. Lần chạy thử `validate_only` thật đầu tiên của lệnh nhân bản / tạo ad group phải làm trên máy giữ khoá ở SHADOW trước khi bật AUTO cho lệnh đổi khung (việc của người vận hành máy đó) |
| Ngân sách tự tăng / giảm theo bậc thang | §2.12 | Code xong (tích hợp 13/11/2026): guard cooldown 7 ngày (G13) miễn cho bước trong thang và lệnh giảm đối xứng (nhịp 3 / 7 ngày do luật kiểm), cooldown sau lần hoàn vẫn áp; cắt phần ngân sách không tiêu và giảm đối xứng không bị nâng T1 vì "đổi ngược chiều". Lưu ý số liệu: cổng tiền lệ CPI biên đọc chuỗi ngân sách theo ngày trong bản kéo, mà bản kéo ghi ngân sách HIỆN TẠI cho mọi ngày nên ở MA chưa thấy lần người tăng nào — cổng chưa có tác dụng tới khi có nguồn lịch sử ngân sách |
| Test key content theo yêu cầu | §2.13 | Chạy đầu-cuối trên Google Ads GIẢ (13/11/2026): thư `TEST` → máy lập phiếu và tự gửi thư phiếu tới người yêu cầu, CC bậc T2 (mã xác nhận chỉ nằm trong thư) → `DUYET <mã test> <mã>` → nhân bản camp test tạm dừng, có ngày kết thúc phía Google (cửa sổ phủ quyết) → bật (duyệt theo lớp) → chấm, kết luận; `HOAN` / `DUNG HOAN` tạm dừng test; thư ngày có mục "Thử nghiệm nội dung" kèm dòng `HOAN <mã test> <mã>`. Còn thiếu: lệnh tay `run.py request-test` |
| Khai báo v2 (ô chuyên đề, ad group theo key content, `ignore`, `unmanaged_assign`) | §2.14 | Khuôn đã nhận. Khai báo của MA (gán camp JLPT bằng `unmanaged_assign`, map key content cho ad group) làm ở gói riêng; ngân sách / KPI ô JLPT và các số kinh doanh khác để DRAFT chờ người chốt |

Sửa control làm đổi mã khoá → sản phẩm về SHADOW tới khi `KICHHOAT` (sửa engine / lõi chung: `ENGINE_UPDATE` + tự kiểm, không về SHADOW — §2.15). Việc chỉ người làm (danh sách đầy đủ trong SPEC v3 §I.1): `KICHHOAT` sau khi đọc báo cáo SHADOW đầu tiên; chốt ô chuyên đề JLPT VN (KPI, ngân sách, ngày kết thúc); quyết `marginal_cpi_max_x_kpi` (có chấp nhận CPI biên vượt KPI để lấy volume không); chuẩn bị ảnh / video cho key content mới (thiếu thì máy không mở test, không tạo ad group); hiệu chỉnh ngưỡng test sau 3–5 test thật; chọn phương án cho test thắng trong 42 ngày.

**Nhiều máy (dựng 14/11/2026, LuongTD yêu cầu; mọi thử nghiệm trên Google Ads GIẢ, sổ khoá trên remote tạm):** sổ tay ở §2.17. Selftest hai máy đầu-cuối `python scripts/autopilot_core/_selftests/selftest_two_machines.py` (máy A cài, máy B bị từ chối, A chạy rồi pull code + policy mới vẫn chạy thật, A gỡ → B nhận + nhập sổ giữ KILL / cooldown / camp máy tạo, A "sống lại" không ghi được, takeover sau khi quá hạn). Việc của người, chưa làm thật: lần `install --yes` / `uninstall --yes` đầu với Task Scheduler thật; lần push đầu lên nhánh `autopilot-claims` của GitHub (chưa biết luật bảo vệ nhánh trên GitHub có chặn không); đăng nhập lại `google_ads_oauth.py` để chìa có `bot_identity`; kiểm hạn token Gmail (trạng thái app OAuth trên GCP — `config/credentials-registry.md`, mục Gmail). Email người `always_cc` đã điền: LuongTD có 2 địa chỉ trong `config/autopilot_people.json`. MA / 4E cần `KICHHOAT` một lần sau pull (mã khoá người duyệt đổi định nghĩa; control mở quyền tạo / test 14/11/2026).

**Vá phản biện nhiều máy (15/11/2026; mọi thử nghiệm trên Google Ads GIẢ, sổ khoá trên remote tạm — nhóm `multimachine_fix` + `handover` của `scripts/uac_autopilot/selftest.py`):** danh bạ hợp nhất, gộp email theo người, địa chỉ ghi tên được nhận lệnh (§1.2) · nhập bản sao của máy khác trước mỗi lần đẩy, đẩy bản sao ngay sau lượt có ghi (§2.17 "Bàn giao sổ") · thư `[UAC-BAN-GIAO]`, chuyển tiếp DUNG lạc hộp, `claims.py stop` (§2.2) · máy mới gửi ngay đề nghị KICHHOAT + phiếu test (§2.15) · executor hỏi lại khoá trước mỗi lệnh ghi, hạn khoá theo giờ thật · G16 đếm chung theo lịch sử thay đổi của Google · XOÁ qua API của bot máy cũ → DỪNG · dấu máy (chép thư mục không mang quyền chạy), task chạy ẩn, giờ theo múi giờ máy, chỉ Windows (install từ chối TRƯỚC khi xin khoá; từ 16/11/2026 Mac cũng cài được), bỏ chế độ chạy ở thư mục khác, hook `post-commit`, `autoupdate.py --health` (preflight + cảnh báo đầu thư ngày tự gọi) (§2.17) · writer `google_ads_update.py` fetch lại sổ khoá khi bản cục bộ cũ hơn 15 phút; khoá không đọc được tính là một máy khi chia trần tài khoản · bản xuất sổ vào gitignore, người vận hành máy giữ LOOP commit trạng thái loop (§2.17 "File máy ghi trong repo").

**Trả lời bằng câu tự nhiên bật mặc định + chạy trên máy Mac (16/11/2026, LuongTD yêu cầu; mọi thử nghiệm trên Google Ads GIẢ, LLM GIẢ, launchctl GIẢ):** câu trả lời thư đọc theo thứ tự cú pháp cứng → luật tất định → LLM → hỏi lại đánh số, bật cho mọi máy (§2.9); KICHHOAT bằng "đồng ý" ngay trên thư 2/2, TIẾP TỤC bằng "chạy lại" trên thư báo dừng. Máy Mac cài được bằng launchd (§2.17 "Cài trên máy Mac"). Selftest mô phỏng hai máy (`python scripts/autopilot_core/_selftests/selftest_two_machines.py`) có một máy Mac giả lập và luồng thư trả lời bằng câu tự nhiên ở cả hai engine (0 lần gọi LLM). Chưa thử trên máy Mac thật. **Vá phản biện cùng ngày:** câu hỏi không có "?" ("ok à", "Can you approve"), đồng ý kèm chờ / phủ định, "trừ" không tìm được mục, số lượng "2 cái cuối", tên ký trùng động từ, "tắt / turn off" = DỪNG, trả lời xen kẽ dưới từng mục, "duyệt nốt" ≠ "not", thư "Đã hiểu" chỉ mang mục đã làm ("ok" lên nó không duyệt nốt mục khác), KICHHOAT chỉ nhận đồng ý mạnh (§2.9) · Mac: Python ≥ 3.11, kiểm thư viện / quyền ghi LaunchAgents / phiên launchd trước khi xin khoá, `setup.py` tự tạo + dùng `.venv`, lệnh in ra dùng đúng python đã cài, chạy bù mốc lỡ trong ngày khi đăng nhập lại, repo trên ổ ngoài bị từ chối, máy canh tự cài LaunchAgent, thư / preflight ghi "Lịch launchd" thay "Task Scheduler" (§2.17).
