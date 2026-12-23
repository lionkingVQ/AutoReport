---
name: business-weekly
description: >
  Báo cáo KINH DOANH TUẦN (routine) cho một NHÓM app khai trong config/routines/biz_weekly.json —
  đánh giá kết quả kinh doanh tuần vừa xong (ngày bắt đầu tuần khai theo nhóm trong config) theo khung top-down A→F (form BA Marketing đã chỉnh
  theo luật repo): Action log → Executive Summary → B1 Revenue (phân rã Δ Re = Admob + Web + User ×
  CR × ARPPU) · B2 User Acquisition · B3 CR mix-vs-rate · B4 ME/Re 7 khoản · B5 xu hướng 8 tuần →
  C Tín hiệu (chỉ điều số chứng minh) → D Việc cần kiểm (giả thuyết cạnh tranh + dữ liệu phân biệt +
  owner + hạn) → E Hành động (chỉ khi cơ chế đã kiểm) → F Data Gaps.
  Số do máy tính (scripts/biz_weekly/), skill chỉ viết diễn giải + tự đối chiếu nguyên nhân, qua
  bước rà số độc lập rồi lưu vào Portfolio/Reports/Business/ (không chạy The Evil — Leader MKT bỏ 28/09/2026). Kích hoạt khi user nói "báo cáo kinh doanh tuần",
  "báo cáo tuần [nhóm app]", "weekly business", "kết quả kinh doanh tuần", "chạy routine tuần",
  hoặc lịch chạy tự động gọi. KHÔNG kích hoạt: báo cáo tháng / phân rã tháng (→ leader-mkt);
  báo cáo UA tuần (→ scripts/ua_weekly, ua-leader); kéo data lẻ (→ extractor).
---

# Business Weekly — báo cáo kinh doanh tuần của một nhóm app

> **Số không gõ tay.** Mọi con số trong báo cáo lấy từ `<nhóm>_facts.json` do
> `scripts/biz_weekly/facts.py` dựng (cùng bộ đọc + cổng với tab Business của báo cáo UA tuần).
> Skill chỉ viết phần diễn giải, đối chiếu nguyên nhân, và đề xuất.

## 0. Chốt đầu vào (không hỏi user, trừ khi ghi rõ)

1. **Nhóm + tuần.** Nhóm đọc từ `config/routines/biz_weekly.json` (`groups.<khoá>`): danh sách app,
   `requested_by`, action log, `week_start`. Tuần theo `week_start` của nhóm (`sunday` = **Chủ nhật → Thứ 7**; Leader MKT chốt
   26/09/2026); cùng kỳ = **cùng ngày dương lịch năm trước** (`yoy_mode: calendar`, chốt 26/09/2026) — 13–19/09/2026 so với 13–19/09/2025; thứ trong tuần hai kỳ lệch 1–2 ngày nên khi đọc số theo ngày phải nhớ điều này. Mặc định = tuần gần nhất đã xong. Nhiều nhóm mà user không nói →
   AskUserQuestion một lần.
2. **Phạm vi doanh thu** = `metrics_contract` của từng app (`config/projects.json` +
   `products/<MÃ>/knowledge-base/data-notes/revenue-scope.md`). App trong nhóm khai khác nhau →
   DỪNG, không cộng nhóm.
3. **Trùng report:** có `Portfolio/Reports/Business/*weekly-<slug>_<tuần>.md` mà user không nói
   "làm mới" → AskUserQuestion.

## 1. Chạy máy

```bash
python scripts/biz_weekly/run.py --group <nhóm> [--week YYYY-Www] [--pull-ua] [--no-pull]
python scripts/biz_weekly/run.py --group <nhóm> --ban-som --pull-ua   # lịch Thứ 2: bản sớm
python scripts/biz_weekly/run.py --group <nhóm> --bo-sung --pull-ua   # lịch hằng sáng: dựng bản đủ
python scripts/biz_weekly/selftest.py --group <nhóm> --week <tuần>
```

- Mã thoát **3** = `User tổng` chưa về đủ (nguồn trễ ~1 tuần — đo 28/09/2026). KHÔNG viết báo cáo
  nửa vời — báo "chưa đủ dữ liệu, chạy lại sau" kèm ngày thiếu.
- **Bản sớm** (`--ban-som`, Leader MKT chốt 28/09/2026 để có báo cáo sáng Thứ 2): tuần báo cáo thiếu
  `User tổng` thì vẫn dựng; facts mang `_ban_som`, mọi chỉ số dựa trên user của tuần này (User tổng/Ads/
  Organic, %CR, CPI, LTV proxy, CR mix, ô user) để trống và phân rã Δ Re tách theo **Số đơn × ARPPU**.
  Khi viết: giữ khối "BẢN SỚM" của khung, KHÔNG nhận định gì dựa trên user/CR/CPI tuần này. Kỳ so sánh
  thiếu user thì vẫn thoát 3. `--bo-sung` chỉ chạy khi tuần gần nhất đang là bản sớm (không thì thoát
  **10**): kéo lại, đủ user thì dựng bản đủ để viết đè báo cáo + trang.
- Mã thoát **2** = kéo Business Metrics lệch tổng Power BI. Dừng, báo tác động.
- Mã thoát **4** = `audit.py` thấy số trong facts lệch số cộng lại từ dòng ngày / công thức / Power BI.
  Không viết báo cáo; đọc `<nhóm>_audit.md`, sửa bộ tính số rồi chạy lại.
- **Đơn vị:** mọi chỉ số in ra phải kèm đơn vị (`render_md.UNIT`): VND · người · đơn · % · VND/đơn ·
  VND/user · lần. Chênh hai tỷ lệ viết "điểm %", không viết tắt "đ%" (dễ đọc thành đồng). Phần đóng
  góp vào Δ Re là TIỀN (VND), không phải số user/đơn — nhãn phải nói rõ "phần do …".
- `--pull-ua` kéo paid ads + ASO (chậm). Không kéo được thì B2 ghi rõ kênh nào chưa phủ tới ngày nào
  (bảng đã tự in "chưa đủ kỳ") — không suy CPI từ kỳ thiếu.

## 2. Viết báo cáo

**Thiết kế (Leader MKT chốt 26/09/2026 sau 6 vòng The Evil của lượt chạy thử):**
- **A (Tóm tắt) và C (Tín hiệu) chỉ khẳng định điều số đã chứng minh** — đứng được ở mọi cửa sổ trong
  `season_sensitivity`, không phụ thuộc một ngày vọt (`cross_app_spikes`), có tuần sau (`next_week`) nếu đã đủ.
- **D (Việc cần kiểm tuần này)** thay cho "Nguyên nhân + Hành động": mỗi dòng = câu hỏi · các giả thuyết
  cạnh tranh · dữ liệu phân biệt được · người phụ trách · hạn.
- **E (Hành động) chỉ có khi cơ chế đã kiểm** (action log xác nhận, hoặc dữ liệu đã loại giả thuyết cạnh
  tranh). Không có thì ghi thẳng "Tuần này chưa có hành động nào đủ bằng chứng" — KHÔNG đề xuất tăng/cắt
  ngân sách từ một giả thuyết.
- **Không chạy The Evil** cho routine này (Leader MKT bỏ điều kiện 28/09/2026 — ngoại lệ riêng của
  business-weekly, luật chung "mọi báo cáo qua The Evil" vẫn áp cho báo cáo khác). Lưới chất lượng
  thay thế: `audit.py` (rà độc lập, 0 lệch mới dựng) + `report_lint` + mọi số đọc từ facts.

Mở `Portfolio/Audited/biz-weekly/<tuần>/<nhóm>_draft.md` (khung đủ bảng) + `<nhóm>_facts.json`.
Báo cáo cuối ~250–300 dòng: giữ bảng tổng nhóm + bảng gọn từng app (Re, Số đơn, User tổng/Ads/
Organic, %CR_Tổng, ARPPU, ME, Me/Re, Lợi nhuận ròng), bảng phân rã, top ô. Bảng đầy đủ ở lại draft
(ghi đường dẫn trong header `Scope`).

**Đối chiếu nguyên nhân TRƯỚC khi viết D** (CLAUDE.md P0.3 — không hỏi user "do đâu"):

| Tín hiệu | Kiểm ở đâu |
|---|---|
| Δ lớn đồng loạt nhiều thị trường cùng một ngày | Re theo ngày × thị trường (CSV BM) → tìm mốc toàn cầu: công bố điểm / mở đăng ký kỳ thi (tra nguồn chính thức, ghi URL), `config/seasonal_calendar.json` |
| ARPPU đổi | `arppu_mix_price` (cơ cấu gói vs giá/đơn) → giá/đơn theo ngày trong sổ gói: giá tụt vài ngày liền = dấu hiệu ưu đãi |
| CR đổi | `cr_mix_rate` (dịch tỷ trọng ô vs CR trong ô) → ô dẫn đầu; ô < ~10 đơn/tuần = cỡ mẫu nhỏ, không kết luận xu hướng |
| User Organic đổi | `User Organic` âm ở ngày nào trong kỳ so sánh (nguồn ghi Ads > Tổng) → nêu mức Δ khi bỏ ngày đó; lượt cài store theo nguồn |
| User Ads / CPI đổi | chi paid theo kênh (chỉ khi `phu_ky`) |
| Action của team | action log nhóm + `products/<MÃ>/knowledge-base/actions/` |

**Bài học lượt chạy thử 25/09/2026 (The Evil vòng 1 chấm Flawed — đừng lặp lại):**

1. **Soi độ tươi CẢ BA kỳ, không chỉ kỳ hiện tại.** Một ngày kéo lúc nguồn chưa về đủ ở tuần so
   sánh (31/08: nửa số ô Android trống `User tổng`) làm CR tuần trước phồng lên → "CR giảm" ảo, và
   phân rã đổi hướng. `run.py` giờ chặn + tự kéo lại; nếu tự tính tay thì phải tự soi.
2. **Mốc mùa vụ đọc cả `ghi_chu`**, không chỉ `ngay_bat_dau/ket_thuc` (thông báo HSK 3.0 ngày 09/09 <!-- agnostic-ok: bằng chứng sự cố -->
   nằm trong ghi chú của mốc 13/12). Mốc chưa có trong lịch (cửa đăng ký JLPT ở Nhật <!-- agnostic-ok: bằng chứng sự cố -->) → tra nguồn,
   ghi rõ nguồn thứ cấp hay chính thức.
3. **Đừng kết luận "có sale" từ giá/đơn trung bình.** Đọc theo SKU: SKU `*sale*` có thể là giá bán
   thường trực (MJ: ~70% đơn mỗi ngày). Đơn giá từng SKU không đổi mà ARPPU giảm = lệch cơ cấu SKU.
4. **So với cùng mùa năm trước trước khi gọi mức nền.** Mức nền không phải một tuần lẻ trước đỉnh.
5. **Me/Re theo tuần lên xuống theo ngày ghi ME Booking** (ghi vào ngày trả tiền) — nói hiệu quả chi
   thì đọc ME Ads + CPI Ads.
6. **Ô dưới ~20 đơn/tuần hoặc biến động nằm trong dải 8 tuần = nhiễu**, không đưa vào C.
7. **Hành động ở E phải có điều kiện dừng/bác bỏ** và dựa trên tín hiệu trong dữ liệu; "điền log",
   "theo dõi thêm" là việc của F, không phải E.
8. **Mùa vụ: so cả mùa, không so một tỷ lệ tuần.** Cộng dồn các tuần của mùa và so cùng mùa năm trước;
   một tỷ lệ W/W−1 thấp sau đỉnh cao hơn chỉ là hồi quy về trung bình. Có tuần sau đã đủ Re thì dùng.
9. **CPI gộp che CPI từng thị trường.** Đề xuất đổi ngân sách phải tính trên CPI của đúng ô; CPI trung
   bình đứng yên không nói gì về CPI biên. Chỉ đề xuất tăng chi khi có CPI theo kênh + ô phủ đủ kỳ.
10. **Tách `User tổng` = `New User Tổng` + `Returning User`** trước khi nói về thu hút user.
11. **Doanh thu "chuyển kênh" phải xem cột nguồn:** VN · iOS có thể là `Mobile` (chuyển khoản trong app),
    không phải IAP — đừng suy "phí store".
12. **Một đỉnh ngày ở một app → soi các app khác cùng ngày** trước khi gán cho sự kiện riêng của app đó.
13. **Chỉ số gộp đứng yên có thể giấu một ô lệch (Simpson):** luôn đọc bảng `cr_mix_rate.top` và ô
    iOS vs Android cùng thị trường.
14. **Mọi con số trong câu chữ phải đọc từ `facts.json`** — viết câu bằng f-string trỏ vào facts, không
    gõ số tay. Cần số mà facts chưa có → thêm vào `facts.py` trước (vòng 3 chấm Flawed vì số tay sai nhãn tuần).
15. **Paid theo kênh chỉ dùng khi đủ ngày:** `paid.kenh.*.thung_ngay` > 0 hoặc `doi_chieu_bm.lech_pct`
    vượt 10% → bảng tự in "chưa đủ kỳ" và bỏ phân rã CPI; đừng viết kết luận kênh từ số thủng.
    API Meta hay trả thiếu ngày: kéo lại đúng cửa sổ tuần (`meta_ads_pull.py --start --end`) rồi
    `clean_paid_ads.py`, không kéo cả dải dài.
16. **Kết luận "cả mùa" phải đứng được ở `season_sensitivity`:** `doi_dau = true` thì không được viết
    "đi lùi/tăng" — viết khoảng dao động theo cửa sổ.
17. **Chỉ số chia cho tổng Số đơn (`cpo_ads`, `re_per_me_ads`) trộn cả đơn organic** — không dùng nó để
    nói user Ads mua nhiều/ít hơn.

Nhãn bắt buộc: **Fact** (số trong facts) / **Inference** (suy từ số) / **Hypothesis** (cần kiểm,
nêu kiểm bằng gì). Không có action log xác nhận → tối đa Hypothesis. Biến động >`leader_pct` mà
dữ liệu KHÔNG giải thích được → mục "Câu hỏi chờ Leader MKT" (hỏi về ACTION đã làm, không hỏi
"nguyên nhân là gì").

**Chỉnh so với skill BA Marketing gốc (giữ nguyên, đừng đảo lại):** Re phân rã theo cây ba nhánh
(Admob không sinh từ đơn, `User tổng` không có user Web) · ưu tiên P1–P3 thay mức độ · B5 = xu hướng
8 tuần (chưa có GA4/renew cho các app này) · E tối đa 5 hành động, mỗi cái gắn KPI + owner + timeline.

Chi phí: chưa có ngưỡng Me/Re được chốt → chỉ nêu số + xu hướng. Cột YoY của chỉ số chi phí để trống
khi kỳ so sánh thiếu `ME Tool`/`Lương NS` (facts tự đánh dấu `_khong_cung_pham_vi_chi_phi`).

## 3. Kiểm + lưu (không qua The Evil)

1. Kiểm lại: mọi con số trong phần viết tay phải truy được về `<nhóm>_facts.json`; `<nhóm>_audit.md`
   phải ĐẠT (run.py đã chặn nếu không).
2. Ghi thẳng `Portfolio/Reports/Business/all_business_all_<YYYYMMDD>_weekly-<slug>_<tuần>.md`.
   `report_lint` chặn khi sai hình thức — sửa, không bypass.
3. Dựng trang trực quan: `python scripts/biz_weekly/render_html.py --group <nhóm> --week <tuần> --report <file trên>`.
4. Báo user 1 lần: 3–5 ý chính + link file + câu hỏi chờ Leader (nếu có).

## 4. Lịch chạy

Prompt lịch: `.claude/routines/business-weekly.md` — hai task: bản sớm (`schedule`: Thứ 2 10:00 theo khai báo của nhóm)
và bổ sung (`schedule_bo_sung`, các sáng còn lại 10:00). Trang trực quan đăng đè lên `artifact_url` của nhóm.
Lượt lịch chạy **không cần duyệt**: phần máy đi qua đúng ba lệnh `python scripts/biz_weekly/routine.py
start|wait|finish` (đã cho phép sẵn trong `.claude/settings.json`, cùng quyền ghi `Portfolio/Reports/Business/`,
tool Artifact, skill visualizer). Trong lượt lịch KHÔNG gọi lệnh shell nào khác — đọc số bằng tool Read.
