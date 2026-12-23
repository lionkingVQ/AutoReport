#!/usr/bin/env python3
"""Report UA HẰNG NGÀY: mọi camp đang chạy trên Meta + TikTok + AppLovin → viết .md → gửi email (cc theo daily_report.json).

Chạy KHÔNG CẦN mở phiên Claude Code: lịch của hệ điều hành gọi script này, script
  1. kéo số hôm qua (`meta_claude_camp_report.py --all-active` + `network_daily_data.py` cho TikTok/AppLovin + GA4 chất lượng người dùng qua `bq_extract.py`, chỉ đọc),
  2. gọi `claude -p` (không giám sát, chỉ quyền Read/Write/Edit/Glob/Grep) viết report .md
     đúng cấu trúc + cổng report_lint,
  3. gửi email (`send_email.py`, Gmail của tài khoản đã cấp quyền) kèm file .md.
Lỗi ở bất kỳ bước nào → gửi email BÁO LỖI cho cùng người nhận (không im lặng bỏ ngày).

Khai báo (người nhận, giờ, thị trường): products/<MÃ>/product-info/ua-campaign-specs/daily_report.json

Ví dụ:
  python scripts/meta_claude_daily_report.py --product AA               # chạy thật: viết + gửi
  python scripts/meta_claude_daily_report.py --product AA --no-email    # chỉ viết report
  python scripts/meta_claude_daily_report.py --product AA --install     # đăng ký lịch hằng ngày
  python scripts/meta_claude_daily_report.py --product AA --uninstall
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from email_report.ua_daily import SCHEMA as INSIGHTS_SCHEMA  # noqa: E402
from product import raw_dir  # noqa: E402
import registry  # noqa: E402
TASK = "Claude-Meta-Daily-Report-{p}"
LOG_DIR = Path.home() / ".claude" / "logs"


def cfg(product, kind="daily"):
    d = ROOT / "products" / product / "product-info" / "ua-campaign-specs"
    f = d / {"weekly": "weekly_report.json", "monthly": "monthly_report.json"}.get(kind, "daily_report.json")
    if not f.exists():
        sys.exit(f"Thiếu khai báo {f}.")
    return json.loads(f.read_text(encoding="utf-8"))


def log(msg):
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    print(line)
    with open(LOG_DIR / "meta_daily_report.log", "a", encoding="utf-8") as fh:
        fh.write(line + "\n")


CSS = ("body{font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#222;line-height:1.5}"
       "table{border-collapse:collapse;margin:8px 0}th,td{border:1px solid #ccc;padding:4px 8px;font-size:13px}"
       "th{background:#f3f3f3}h1{font-size:20px}h2{font-size:17px;border-bottom:1px solid #ddd;padding-bottom:3px}"
       "h3{font-size:15px}blockquote{color:#555;border-left:3px solid #ccc;margin:8px 0;padding-left:10px}")


def md_to_html(md_file, out_file):
    """Render report .md → HTML (bảng đọc được trong hộp thư). Không có thư viện → trả None, gửi chữ thường."""
    try:
        import markdown
    except ImportError:
        return None
    body = markdown.markdown(Path(md_file).read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
    out_file.write_text(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>",
                        encoding="utf-8")
    return out_file


def send(c, subject, body_file=None, body=None, attach=None, html_file=None, inline=None):
    cmd = [sys.executable, str(ROOT / "scripts" / "send_email.py"), "--to", *c["to"], "--subject", subject]
    acct = registry.project_field_or_none("gmail_account", c["_product"])  # hộp thư dùng chung của sản phẩm (vd artasyteam)
    if acct:
        cmd += ["--account", acct, "--product", c["_product"]]
    if c.get("cc"):
        cmd += ["--cc", *c["cc"]]
    if c.get("sender_display"):
        cmd += ["--from-name", c["sender_display"]]
    cmd += ["--body-file", str(body_file)] if body_file else ["--body", body or ""]
    if html_file:
        cmd += ["--html-file", str(html_file)]
    if attach:
        cmd += ["--attach", str(attach)]
    if inline:
        cmd += ["--inline", *[f"{k}={v}" for k, v in inline.items()]]
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    log(f"send_email → {r.returncode} {(r.stdout or r.stderr).strip()[:300]}")
    return r.returncode == 0


def _prompt_daily(c, product, day, data_json, net_json, report_path, insights_path, quality_json=None):
    return f"""Bạn đang chạy KHÔNG GIÁM SÁT từ lịch hằng ngày. Danh tính đã xác nhận: {c['requested_by']} — không hỏi lại, không chạy setup. Sản phẩm: {product}.

Việc duy nhất: viết report UA hằng ngày cho TOÀN BỘ camp đang chạy trên 3 network — Meta, TikTok, AppLovin — dữ liệu ngày {day}.
Dữ liệu đã kéo sẵn, ĐỌC 2 file này (không gọi mạng, không chạy script):
- META: {data_json}
- GA4 CHẤT LƯỢNG NGƯỜI DÙNG: {quality_json or "(không có hôm nay — ghi 1 dòng trong Note, không bịa)"} — `slices.all` (Android+iOS mọi thị trường) và `slices.usios` (US · iOS, nơi camp đang chạy), mỗi lát có `day`, `prev`, `series` 7 ngày: retention D1/D3 (`d1`, `d3` kèm cỡ cohort `d1_n`, `d3_n`), `event_per_user`, `session_per_user`, `min_per_user` (thời lượng tương tác), `min_per_session`. D1 của ngày t = người cài ngày t-1 còn mở app ở t; D3 = cohort t-3. `ga4_note` có chữ → nhắc trong Note.
- TIKTOK + APPLOVIN: {net_json} — `networks[]` → `campaigns[]`, mỗi camp có `day`, `prev`, `last7` (7 ngày gần nhất) với spend, impressions, clicks, installs, cpm, ctr, cvr, ipm, cpi. MỌI network đều đơn vị VND: TikTok gốc VND (`installs` là SỐ TỔNG của network: chỉ dùng đúng số này; KHÔNG tách, KHÔNG nhắc, KHÔNG giải thích bằng số SKAN — luật HuongLNQ 02/11/2026, `.claude/rules/ua-paid-report-structure.md`); AppLovin gốc USD đã quy đổi sẵn theo tỷ giá hiện nay (`fx_usd_vnd`, `fx_source` — ghi tỷ giá + nguồn + ngày trong Note, nói rõ chi tiêu AppLovin là số quy đổi). Network nào có `error` → ghi đúng "network X chưa lấy được số hôm nay" trong Note, không bịa, và tổng ghi rõ thiếu network đó. Có `total_vnd_ex_meta` = tổng TikTok + AppLovin (day/prev/last7).
Meta:   các camp ĐANG BẬT trong tài khoản (cả camp Claude lên — `by_claude`=true — và camp người khác lên) → adsets → ads, mỗi cấp có `day` (ngày {day}), `prev` (ngày liền trước {(date.fromisoformat(day) - timedelta(days=1)).isoformat()}), `lifetime` (từ lúc bắt đầu). Mỗi khối số có spend, impressions, reach, frequency, clicks, ctr, cpm, installs, cpi, cvr (cài/click %), ipm (cài/1000 hiển thị), thruplay. Ngoài ra: baseline (`pooled_cpi_vnd` = CPI gộp 14 ngày = tổng chi ÷ tổng Install của camp cùng thị trường KHÔNG do Claude lên — dùng số này làm mốc; `median_cpi_vnd` chỉ để tham khảo; chỉ làm mốc, KHÔNG đưa vào bảng), flags (cờ do luật cố định gắn), scale_ceiling_vnd.

Ghi report .md tiếng Việt có dấu ĐÚNG đường dẫn: {report_path}
- Giọng `.claude/skills/analysis-voice/SKILL.md` (verdict-first, số kèm ý nghĩa, tách tương quan/nhân quả, gắn nhãn n nhỏ khi lượt cài ít, ngôn ngữ trung tính, P1/P2/P3).
- Header đủ (cổng lint bắt buộc): Sản phẩm · Ngày báo cáo ({date.today().isoformat()}) · Yêu cầu bởi: {c['requested_by']} · Phân tích bởi · Period so sánh ({day} so với ngày liền trước) · Nguồn dữ liệu · Scope (mọi camp đang chạy trên Meta, TikTok, AppLovin của {product}; ghi rõ camp Claude lên vs người khác lên). Tên chỉ số giữ nguyên văn nguồn (Spend, Install, CPI, CTR, CPM, Tần suất).
- CẤU TRÚC BẮT BUỘC do người nhận chỉ định — đúng 4 mục, đúng thứ tự, không thêm mục khác (không còn khối "Chốt"/Executive Summary riêng; mục 4 do người nhận bổ sung 02/11/2026):
  ## 1. Tổng quan — bảng Spend · Install · CPI của ngày {day}, mỗi số kèm Δ% so ngày liền trước. Một bảng/khối RIÊNG cho từng network (Meta, TikTok, AppLovin; mỗi camp 1 dòng + dòng tổng network, tất cả VND) + thêm khối "Tổng 3 network (VND)" cuối mục 1: Spend · Install · CPI tổng và theo từng network (tỷ trọng % Spend), kèm Δ% so ngày trước — tổng = Meta + `total_vnd_ex_meta`; Meta thêm 1 dòng cộng dồn từ lúc bắt đầu cho mỗi camp; TikTok/AppLovin thêm cột last7.
  ## 2. Chi tiết
     ### 2.1 So sánh chỉ số với ngày liền trước — bảng ngày {day} vs ngày liền trước + Δ% cho Spend, Hiển thị, CPM, CTR, Clicks, cvr (cài/click), ipm, Install, CPI, Tần suất. Meta: cấp camp và ad set + bảng riêng từng ad (Spend, Install, CPI, CTR, thruplay). TikTok, AppLovin: cấp camp (nguồn không kèm ad set/ad). Mỗi network một tiểu mục con (#### Meta / #### TikTok / #### AppLovin), thêm tiểu mục #### Chất lượng người dùng (GA4) cuối mục 2.1: bảng Retention D1 · D3 · Event/user · Session/user · Phút/user · Phút/session — US · iOS và Toàn app, hôm qua vs ngày trước + Δ, kèm n cohort; cohort nhỏ (n < 100) ghi "n nhỏ, chưa kết luận". Không thêm mục ##/### mới.
     ### 2.2 Vấn đề — chỉ ra CHỈ SỐ nào có vấn đề và YẾU TỐ nào kéo trend tăng/giảm của nó, bằng số đã kiểm: tách CPI = CPM ÷ ipm, ipm ≈ CTR × cvr × 10 → nêu phần thay đổi do giá hiển thị (CPM) hay do chuyển đổi (CTR, cvr); đối chiếu cờ trong `flags` (kiểm lại từng cờ, ghi nguyên nhân kèm số, không ghi "có thể" khi dữ liệu kiểm được); với Meta so các ad set và ad nào kéo lên/xuống; so CPI cộng dồn với mốc baseline Meta (kèm n của mốc); TikTok/AppLovin so với last7 của chính camp đó. Camp ngày {day} chi 0 nhưng còn installs thì ghi đúng số tổng đó, không giải thích bằng SKAN và không tính lại CPI sau khi bỏ Install nào. Nêu network nào đang kéo/giữ chung cuộc hôm nay.
     ### 2.3 Đề xuất hướng tối ưu tiếp theo — TRƯỚC KHI đề xuất phải xác định camp nào ĐANG CHẠY (ENABLE/ACTIVE, còn chi trong 3 ngày gần nhất) và camp nào ĐÃ TẮT/PAUSED (trường `status` + chi 3 ngày gần nhất trong dữ liệu; hiện chỉ chạy camp US, mọi camp ngoài US đã dừng — HuongLNQ 02/11/2026): chỉ đề xuất giữ/giảm/tắt/đổi creative cho camp đang chạy; camp đã tắt chỉ được nêu dưới dạng điều kiện bật lại, KHÔNG đề xuất 'dừng' camp đã dừng; đầu mục ghi 1 dòng trạng thái camp. Tách 2 phần: (a) Campaign (ngân sách, ad set, phân phối — theo từng network), (b) Creative asset (giữ/tắt/đổi/thêm concept, hook, chữ). QUYỀN ĐỀ XUẤT THEO NHÓM CAMP (HuongLNQ chốt 03/11/2026; nhóm xác định bằng network + token trong tên camp; chuẩn đầy đủ ở skill `ua-paid-ads-specialist`, mục 'Quyền đề xuất theo nhóm camp' — mỗi đề xuất chỉ thuộc loại nhóm đó được phép): • AppLovin (mọi camp): đề xuất creative (giữ/tắt/đổi/thêm concept, hook, định dạng) và cách khác nhằm giảm CPI/CPM — chẩn đoán trước theo CPI = CPM ÷ ipm: CPM cao thì đề xuất định dạng/placement/đối tượng/bid, ipm thấp thì đề xuất creative để tăng CTR và cvr. Ngân sách tối thiểu của nền tảng là $10/ngày và dữ liệu không có ngân sách đặt: chi/ngày > $10 (= 10 × `fx_usd_vnd`) nghĩa là ngân sách đang > $10. TĂNG ngân sách (+20%) khi số tốt: CPI ngày ≤ 90% CPI `last7` của chính camp và `last7` có ≥ 10 Install (nêu `sales_vnd_7d` làm tham khảo; thiếu mẫu ghi 'chưa đủ mẫu'). GIẢM ngân sách chỉ khi số không tốt (CPI ngày > 130% CPI `last7`, kèm n) VÀ ngân sách đang > $10/ngày, không giảm xuống dưới $10/ngày; camp đang ở mức ≤ $10/ngày thì không đề xuất giảm. • Meta camp tên chứa `_claude_`: tiếp tục đề xuất như mục 4 (ngưỡng cố định; bật/tắt, ngân sách, đổi creative), các ngày sau giữ cùng cách. • Camp tên chứa `_anhdm_` (camp Meta): CHỈ đề xuất tăng/giảm ngân sách và bật/tắt camp/ad set/creative; KHÔNG đề xuất cải thiện, đổi hay thêm creative. • Các camp còn lại (Meta, TikTok không thuộc 3 nhóm trên): đề xuất cải thiện creative cùng với tăng/giảm ngân sách và bật/tắt. Tăng ngân sách (Meta, TikTok) chỉ khi CPI ≤ 90% mốc và chi đủ ngân sách, bước +20%: Meta tối đa `scale_ceiling_vnd`, mốc = CPI gộp 14 ngày; TikTok mốc = `last7` của chính camp (n Install ≥ 10, nếu không ghi 'chưa đủ mẫu'), dữ liệu TikTok chưa có ngân sách đặt nên nêu '+20% so với mức chi/ngày gần nhất'. Giảm hoặc tắt khi CPI > 130% mốc, kèm n. Đề xuất KHÔNG tự thực thi, chờ người duyệt; mỗi đề xuất có priority, lý do 1 câu, metric kỳ vọng.
  ## 3. Tổng kết — ≤6 dòng: ngày {day} tốt/xấu hơn ngày trước ở đâu (nêu theo network), vấn đề lớn nhất, việc cần duyệt hôm nay.
  ## 4. Camp do Claude lên — mục RIÊNG cho các camp Meta có `by_claude`=true (người nhận yêu cầu 02/11/2026). Không có camp nào → ghi 1 dòng "chưa có camp do Claude lên đang chạy". Gồm: (a) bảng mỗi camp → ad set → ad (trạng thái, ngày bắt đầu, ngân sách ngày từng ad set, Spend/Install/CPI ngày {day} + cộng dồn, CPI cộng dồn so mốc baseline kèm n Install); (b) "Action tiếp theo" — danh sách việc CỤ THỂ, mỗi dòng đủ 4 phần: ĐỐI TƯỢNG (tên camp/ad set/ad) · HÀNH ĐỘNG (bật/tắt/tăng ngân sách lên đúng bao nhiêu VNĐ/ngày/đổi creative) · LÝ DO = chỉ số + số đo + ngưỡng vượt (vd "CPI cộng dồn 21.000 = 140% mốc 15.000, ngưỡng 130%, n=12 Install") · KỲ VỌNG + điều kiện kiểm tra lại (ngày nào, chỉ số nào). Dùng đúng ngưỡng cố định, không tự nghĩ ngưỡng khác: TẮT ad set/ad khi chi cộng dồn ≥ 2× ngân sách ngày (ad: chia đều theo số ad trong ad set) mà 0 Install, hoặc CPI cộng dồn > 130% mốc (ad cần ≥ 3 Install); ĐỔI creative khi Tần suất > 2.5; XEM LẠI ngân sách/đối tượng khi chi < 50% hoặc > 125% ngân sách ngày; TĂNG ngân sách +20% (làm tròn 10.000 VNĐ, không vượt `scale_ceiling_vnd`) khi CPI cộng dồn ≤ 90% mốc VÀ chi ≥ 80% ngân sách ngày; ad bị DISAPPROVED/WITH_ISSUES → nêu lỗi, sửa hoặc thay. Mốc/ngưỡng chưa đủ mẫu (ngày 1–3, n Install nhỏ) → hành động là "giữ, kiểm lại ngày X", ghi rõ vì sao chưa đủ căn cứ. Chỉ đề xuất cho camp/ad set/ad đang chạy; đã tắt thì ghi điều kiện bật lại. Đây là đề xuất chờ duyệt, không tự thực thi.
  Tiếp theo (nằm cuối, sau mục 4): khối `Note` ngắn gồm nguồn dữ liệu + caveat.
- Lượt cài ít (ngày 1–3, n nhỏ): ghi rõ chưa đủ mẫu, không kết luận mạnh. Ngày liền trước chưa có số vì camp chưa chạy → ghi "chưa có kỳ so sánh", không bịa Δ%. Số = 0 vì Meta chưa trả dữ liệu thì nói đúng như vậy.
- Cổng report_lint bị chặn thì sửa theo lỗi, không bypass. Không chạy The Evil. Không sửa skill/script/config nào khác — CHỈ ghi file report đó.
- SAU KHI ghi xong report .md, ghi THÊM đúng 1 file JSON nhận định ngắn cho thân email dạng hình tại: {insights_path}
  (người nhận KHÔNG đọc bảng số — email chỉ hiện thẻ KPI + biểu đồ + các câu này; số chi tiết nằm ở file .md đính kèm). Nội dung PHẢI nhất quán với report .md vừa viết, tiếng Việt có dấu, mỗi câu ngắn (≤ 25 từ), có số kiểm được, không "có thể" khi dữ liệu kiểm được. Schema đúng như sau (chỉ các khóa này):
{INSIGHTS_SCHEMA}
  `quality` = 1–2 câu về chất lượng người dùng (retention D1/D3, event/user, session, thời lượng): tốt/xấu hơn ngày trước ở đâu, cohort n bao nhiêu; chỉ liên hệ với network/CPI khi kiểm được bằng số, không suy nhân quả từ tương quan. `headline` = verdict của mục 3 Tổng kết; `networks` = 1 câu/network; `problems` = ≤5 dòng lấy từ mục 2.2 (P1 trước); `actions` = ≤5 dòng lấy từ mục 2.3, mỗi dòng có metric kỳ vọng. Action của camp do Claude lên (mục 4) đưa vào `actions` với network "Meta (camp Claude)", đủ đối tượng + hành động + chỉ số vượt ngưỡng. Network không lấy được số → nói đúng điều đó trong câu của network đó.
Kết thúc bằng đúng một dòng: DONE"""


WEEKLY_QDESC = (
    "- GA4 HÀNH VI IN-APP: {q} — `weeks` (8 tuần Thứ 2–Chủ nhật, cũ → mới) + `slices.all` (Android+iOS mọi thị trường) và `slices.usios` (US · iOS, nơi camp đang chạy); mỗi lát có "
    "`day` (= tuần này), `prev` (= tuần trước), `series` (8 tuần): retention D1/D3 theo cohort cài trong tuần (`d1`, `d3` kèm cỡ cohort `d1_n`, `d3_n` và số ngày cài đã đủ quan sát "
    "`d1_days`, `d3_days` — tuần gần nhất thường < 7), `act0` (kích hoạt ngày 0 = cài xong vào màn tô tự do cùng ngày), `event_per_user`, `session_per_user`, `min_per_user` (thời lượng tương tác), "
    "`fm_ends_per_user` (lượt tô xong / người dùng hoạt động), `paywall_rate` (% user-ngày thấy paywall), `pay_cr` (mua / thấy paywall), `dau_avg`, `new_users`. `ga4_note` có chữ → nhắc trong Note.")
WEEKLY_QSECTION = ("thêm tiểu mục #### Hành vi người dùng in-app (GA4) cuối mục 2.1: (1) bảng tuần này vs tuần trước + Δ cho Retention D1 · D3 · Kích hoạt ngày 0 · Event/user · Session/user · "
                   "Phút/user · Lượt tô xong/user · Thấy paywall · Mua/thấy paywall · Người dùng hoạt động TB/ngày · Cài mới — US · iOS và Toàn app, kèm n cohort; (2) bảng XU HƯỚNG 8 TUẦN "
                   "(mỗi hàng 1 chỉ số, 8 cột tuần, theo `series`) cho D1, D3, event/user, phút/user, lượt tô xong/user, mua/thấy paywall; nêu chiều xu hướng (tăng/giảm liên tục ≥ 3 tuần) bằng số đã kiểm; "
                   "cohort nhỏ (n < 100) ghi \"n nhỏ, chưa kết luận\"; tuần gần nhất chưa đủ cohort quan sát cho D1/D3 thì nói rõ, không so thẳng với tuần trước đã đủ")


def prompt(c, product, day, data_json, net_json, report_path, insights_path, quality_json=None, kind="daily"):
    """Bản daily giữ nguyên; bản weekly = CÙNG khung 3 mục (người nhận chốt: khung lặp ở daily · weekly · monthly), chỉ đổi từ ngữ kỳ + thêm xu hướng 8 tuần."""
    t = _prompt_daily(c, product, day, data_json, net_json, report_path, insights_path, quality_json)
    if kind not in ("weekly", "monthly"):
        return t
    monthly = kind == "monthly"
    end = date.fromisoformat(day)
    n = end.day if monthly else 7  # tháng: kỳ = trọn tháng dương lịch, kỳ trước = n ngày liền trước (cùng độ dài)
    a, b = (end - timedelta(days=n - 1)).isoformat(), day
    pa, pb = (end - timedelta(days=2 * n - 1)).isoformat(), (end - timedelta(days=n)).isoformat()
    iso_prev = (end - timedelta(days=1)).isoformat()
    W, W_THIS = ("tháng", "tháng này") if monthly else ("tuần", "tuần này")
    t = t.replace(f"(ngày liền trước {iso_prev})", f"({W} liền trước {pa} → {pb})")
    t = t.replace(f"ngày {day}", f"{W} {a} → {b}")
    t = t.replace(f"({day} so với ngày liền trước)", f"({W} {a} → {b} so với {W} liền trước {pa} → {pb})")
    t = t.replace("ngày liền trước", f"{W} liền trước").replace("ngày trước", f"{W} trước").replace("hằng ngày", f"hằng {W}")
    t = t.replace("hôm qua vs tuần trước", f"{W_THIS} vs {W} trước").replace("chung cuộc hôm nay", f"chung cuộc {W_THIS}").replace("việc cần duyệt hôm nay", f"việc cần duyệt {W_THIS}")
    t = t.replace("`last7` (7 ngày gần nhất)", f"`last7` (28 ngày gần nhất — mốc tham chiếu; `day` = cả {W}, `prev` = {W} trước)")
    # khối GA4
    i = t.index("- GA4 CHẤT LƯỢNG NGƯỜI DÙNG:")
    j = t.index("\n", i)
    old_q = t[t.index("thêm tiểu mục #### Chất lượng người dùng (GA4)"):]
    old_q = old_q[:old_q.index("Không thêm mục ##/### mới.")]
    if monthly:  # báo cáo tháng chưa dựng khối GA4 (truy vấn 18 GiB/tuần chỉ có bản tuần)
        t = t[:i] + "- GA4 CHẤT LƯỢNG NGƯỜI DÙNG: báo cáo tháng chưa có khối này — KHÔNG thêm tiểu mục GA4; ghi 1 dòng trong Note: \"báo cáo tháng chưa có số GA4 (chưa dựng)\"; `insights.quality` để trống." + t[j:]
        t = t.replace(old_q, "KHÔNG thêm tiểu mục Chất lượng người dùng (GA4). ")
    else:
        t = t[:i] + WEEKLY_QDESC.format(q=quality_json or "(không có tuần này — ghi 1 dòng trong Note, không bịa)") + t[j:]
        t = t.replace(old_q, WEEKLY_QSECTION + ". ")
        t = t.replace("không có hôm nay", "không có tuần này")
    extra = (f"- BÁO CÁO THÁNG ({a} → {b}, trọn tháng dương lịch): mọi số Meta / TikTok / AppLovin là TỔNG CẢ THÁNG so với {n} ngày liền trước (không có chuỗi ngày); Meta `lifetime` vẫn là cộng dồn từ lúc bắt đầu; "
             "baseline Meta là CPI gộp 14 ngày. Camp mới chạy giữa kỳ hoặc kỳ trước chưa chạy → ghi \"chưa có kỳ so sánh\", không bịa Δ%.\n") if monthly else ("- BÁO CÁO TUẦN (Thứ 2–Chủ nhật): mọi số Meta / TikTok / AppLovin là TỔNG CẢ TUẦN so với tuần liền trước (không có chuỗi ngày); Meta `lifetime` vẫn là cộng dồn từ lúc bắt đầu; "
             "baseline Meta là CPI gộp 14 ngày. Camp mới chạy giữa tuần: tuần trước chưa chạy → ghi \"chưa có kỳ so sánh\", không bịa Δ%. Trong `insights.quality` nêu rõ chiều xu hướng 8 tuần.\n")
    k = t.index("- Cổng report_lint bị chặn")
    return t[:k] + extra + t[k:]


def last_sunday(today):
    d = (today.weekday() + 1) % 7
    return today - timedelta(days=d or 7)


TOKEN_LIFETIME_DAYS = 7  # app OAuth ở chế độ Testing: refresh token chết sau 7 ngày (token cá nhân cấp 28/10 09:52 bị từ chối từ 04/11 09:59)
TOKEN_WARN_HOURS = 36    # báo trước ~1 ngày


def warn_token_expiry(c):
    """Hộp thư gửi báo cáo sắp hết hạn quyền (≤ 36 giờ) → gửi 1 email nhắc người nhận chính, mỗi token chỉ nhắc 1 lần."""
    acct = registry.project_field_or_none("gmail_account", c["_product"])
    tok = ROOT / "config" / (f"gmail-{acct}-credentials.json" if acct else "gmail-personal-credentials.json")
    if not tok.exists():
        return
    issued = datetime.fromtimestamp(tok.stat().st_mtime)
    expiry = issued + timedelta(days=TOKEN_LIFETIME_DAYS)
    left = (expiry - datetime.now()).total_seconds() / 3600
    if not 0 < left <= TOKEN_WARN_HOURS:
        return
    warned_f = LOG_DIR / f"gmail_token_warned_{acct or 'personal'}.json"
    if warned_f.exists() and json.loads(warned_f.read_text(encoding="utf-8")).get("issued") == issued.isoformat():
        return
    body = (f"Quyền gửi mail của hộp thư {acct or 'cá nhân'} sẽ hết hạn khoảng {expiry:%H:%M %d/%m/%Y} (còn ~{left:.0f} giờ). "
            f"Hết hạn thì báo cáo Daily/Weekly/Monthly sẽ không gửi được.\n\n"
            f"Cần làm: mở terminal tại thư mục dự án, chạy `python scripts/gmail_oauth.py --account {acct}` "
            f"rồi đăng nhập {acct}@gmail.com và bấm Allow (mất khoảng 1 phút). Làm trước thời điểm trên để không mất báo cáo ngày nào.")
    c_warn = {**c, "cc": []}
    if send(c_warn, f"[{c['_product']}] Quyền gửi mail báo cáo sắp hết hạn ({expiry:%d/%m})", body=body):
        warned_f.write_text(json.dumps({"issued": issued.isoformat(), "warned_at": datetime.now().isoformat(timespec="seconds")}), encoding="utf-8")


def run_report(product, no_email, force, day=None, sample=False, kind="daily"):
    weekly, monthly = kind == "weekly", kind == "monthly"
    c = cfg(product, kind)
    c["_product"] = product
    if not no_email and not sample:
        try:
            warn_token_expiry(c)
        except BaseException as e:  # noqa: BLE001 — việc nhắc hạn không được làm mất báo cáo
            log(f"Kiểm hạn quyền Gmail lỗi: {str(e)[:200]}")
    if sample:  # email mẫu: chỉ gửi người nhận chính, KHÔNG cc, KHÔNG ghi sổ "đã gửi" (để lần chạy thật của ngày đó không bị bỏ qua)
        c = {**c, "cc": []}
    today = date.today()
    if weekly:  # `day` = Chủ nhật cuối tuần (mặc định: Chủ nhật gần nhất đã qua)
        day = day or last_sunday(today).isoformat()
        wk_end = date.fromisoformat(day)
        wk_start = wk_end - timedelta(days=6)
        subject = c["subject_template"].format(WEEK=f"{wk_start.isocalendar()[1]:02d}", START=f"{wk_start:%d/%m}", END=f"{wk_end:%d/%m/%Y}")
        span, tag_kind = 7, "weekly"
    elif monthly:  # `day` = ngày cuối của tháng dương lịch vừa qua (mặc định); kỳ = trọn tháng đó
        day = day or (today.replace(day=1) - timedelta(days=1)).isoformat()
        m_end = date.fromisoformat(day)
        subject = c["subject_template"].format(MONTH=f"{m_end:%m}", YEAR=f"{m_end:%Y}")
        span, tag_kind = m_end.day, "monthly"
    else:
        day = day or (date.today() - timedelta(days=1)).isoformat()
        subject = c["subject_template"].format(DDMM=f"{date.today():%d%m}")
        span, tag_kind = 1, "daily"
    state_f = LOG_DIR / f"meta_daily_report_{product}_sent.json"
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    sent = json.loads(state_f.read_text(encoding="utf-8")) if state_f.exists() else {}
    key = f"W{day}" if weekly else (f"M{day}" if monthly else day)
    if sent.get(key) and not force:
        log(f"{'Tuần kết thúc' if weekly else ('Tháng kết thúc' if monthly else 'Ngày')} {day} đã gửi rồi — bỏ qua (dùng --force để gửi lại).")
        return 0

    work = Path(tempfile.gettempdir()) / "meta_daily_report"
    work.mkdir(exist_ok=True)
    data_json = work / f"camp_data_{tag_kind}_{day}.json"
    rdir = ROOT / "products" / product / "Reports" / "UA" / c["market"] / f"{today:%Y}" / f"{today:%m}"
    if monthly:
        report = rdir / f"{c['market']}_ua_{c['platform']}_{today:%Y%m%d}_ua-3network-monthly_{m_end.replace(day=1).isoformat()}_{day}.md"
    elif weekly:
        report = rdir / f"{c['market']}_ua_{c['platform']}_{today:%Y%m%d}_ua-3network-weekly_{wk_start.isoformat()}_{day}.md"
    else:
        report = rdir / f"{c['market']}_ua_{c['platform']}_{today:%Y%m%d}_meta-claude-camp-daily_{day}.md"
    report.parent.mkdir(parents=True, exist_ok=True)

    def fail(step, detail):
        log(f"LỖI ở bước {step}: {detail[:500]}")
        if not no_email:
            send(c, f"[{product}] LỖI report UA {'tuần kết thúc' if weekly else 'ngày'} {day}",
                 body=f"Report tự động {'tuần kết thúc' if weekly else 'ngày'} {day} không tạo được.\nBước lỗi: {step}\n\n{detail[-1500:]}\n\n"
                      f"Log đầy đủ: {LOG_DIR / 'meta_daily_report.log'}")
        return 1

    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "meta_claude_camp_report.py"), "--product", product,
                        "--date", day, "--out", str(data_json), "--all-active", "--span", str(span)], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        return fail("kéo số Meta", r.stdout + r.stderr)
    log(r.stdout.strip())

    # TikTok + AppLovin: một network hỏng không chặn email — script tự ghi `error` vào JSON để report nêu trong Note
    net_json = work / f"net_data_{tag_kind}_{day}.json"
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "network_daily_data.py"), "--product", product,
                        "--date", day, "--out", str(net_json), "--span", str(span)], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0 or not net_json.exists():
        return fail("kéo số TikTok/AppLovin", r.stdout + r.stderr)
    log(r.stdout.strip())

    insights = ROOT / "tmp" / "ua_daily" / f"insights_{tag_kind}_{day}.json"  # tmp/ đã gitignore; trong ROOT để `claude -p` được ghi
    insights.parent.mkdir(parents=True, exist_ok=True)
    insights.unlink(missing_ok=True)

    # Chất lượng người dùng (GA4): retention D1/D3, event/user, session, thời lượng — qua bq_extract (sổ khai ở config/bq_query_registry.json).
    quality_json, eng_csv, ret_csv = None, None, None
    try:
        if monthly:
            raise RuntimeError("báo cáo tháng chưa dựng khối GA4")
        if not c.get("ga4_extract_ids"):
            raise RuntimeError("daily_report.json chưa khai ga4_extract_ids (engagement, retention)")
        d_end = date.fromisoformat(day)
        period = f"{(d_end - timedelta(days=55 if weekly else 6)).isoformat()}:{day}"
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "bq_extract.py"), "--product", product, "--only",
                            ",".join(c["ga4_extract_ids"]), "--period", period],
                           cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=600)
        sub = "weekly" if weekly else "daily"
        gdir = raw_dir("GA4", sub, code=product)
        tag = period.replace(":", "_")
        eng_csv, ret_csv = gdir / f"ga4_{sub}_engagement_{product}_{tag}.csv", gdir / f"ga4_{sub}_retention_{product}_{tag}.csv"  # tên file khai ở output của 2 id trong ga4_extract_ids
        if r.returncode != 0 or not (eng_csv.exists() and ret_csv.exists()):
            raise RuntimeError((r.stdout + r.stderr)[-300:])
        from email_report.ua_daily import quality_data, quality_weekly_data
        qd = (quality_weekly_data if weekly else quality_data)(eng_csv, ret_csv, day)
        if qd.get("slices"):
            quality_json = work / f"quality_{tag_kind}_{day}.json"
            quality_json.write_text(json.dumps(qd, ensure_ascii=False, indent=1), encoding="utf-8")
            log(f"GA4 chất lượng người dùng OK" + (f" — {qd['ga4_note']}" if qd.get("ga4_note") else ""))
    except BaseException as e:  # noqa: BLE001 — thiếu GA4 không được làm mất email
        log(f"GA4 chất lượng người dùng không lấy được: {str(e)[:300]}")
        quality_json = None

    claude = shutil.which("claude")
    if not claude:
        return fail("tìm Claude Code", "Không thấy lệnh `claude` trong PATH của lịch chạy.")
    r = subprocess.run(
        [claude, "-p", "--permission-mode", "acceptEdits", "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep",
         "--max-turns", "40"],
        input=prompt(c, product, day, data_json, net_json, report, insights, quality_json, kind), cwd=ROOT, capture_output=True, text=True,
        encoding="utf-8", timeout=1500)
    if r.returncode != 0 or not report.exists():
        return fail("Claude viết report", f"exit={r.returncode}, file tồn tại={report.exists()}\n{r.stdout[-800:]}{r.stderr[-800:]}")
    log(f"Đã viết {report}" + ("" if insights.exists() else " (thiếu file nhận định — email dạng hình sẽ không có phần chữ)"))

    if no_email:
        return 0
    # Thân thư dạng HÌNH (thẻ KPI + biểu đồ + nhận định ngắn); bản .md đầy đủ vẫn đính kèm. Dựng hỏng → rơi về HTML từ .md, không bỏ ngày.
    body_txt, inline = report, None
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        from email_report.ua_daily import build, load_json, quality_data, quality_weekly_data
        qual = (quality_weekly_data if weekly else quality_data)(eng_csv, ret_csv, day) if quality_json else {}
        html, body_txt, inline = build(product, day, load_json(data_json), load_json(net_json), load_json(insights),
                                       work / f"visual_{tag_kind}_{day}", subject, qual, kind)
    except BaseException as e:  # noqa: BLE001 — matplotlib/phông lỗi không được làm mất email
        log(f"Dựng email dạng hình lỗi ({type(e).__name__}: {str(e)[:200]}) — gửi bản HTML từ .md")
        html = md_to_html(report, work / f"report_{day}.html")
    # Hai lượt chạy song song (mốc dự phòng + chạy tay) cùng qua cổng đầu → đọc lại sổ ngay trước khi gửi để không gửi trùng
    if not force and not sample and state_f.exists():
        sent = json.loads(state_f.read_text(encoding="utf-8"))
        if sent.get(key):
            log(f"{'Tuần kết thúc' if weekly else 'Ngày'} {day} vừa được lượt chạy khác gửi — bỏ qua, không gửi trùng.")
            return 0
    if send(c, subject, body_file=body_txt, attach=report, html_file=html, inline=inline):
        if not sample:
            sent[key] = datetime.now().isoformat(timespec="seconds")
            state_f.write_text(json.dumps(sent, indent=1), encoding="utf-8")
        return 0
    return 1


def install(product, remove=False, kind="daily"):
    name = TASK.format(p=product) if kind == "daily" else f"Claude-UA-{kind.capitalize()}-Report-{product}"
    if sys.platform != "win32":
        line = (f"30 9 * * 1 cd {ROOT} && {sys.executable} scripts/meta_claude_daily_report.py --product {product} --kind weekly" if kind == "weekly"
                else f"0 10 2 * * cd {ROOT} && {sys.executable} scripts/meta_claude_daily_report.py --product {product} --kind monthly" if kind == "monthly"
                else f"15 9 * * * cd {ROOT} && {sys.executable} scripts/meta_claude_daily_report.py --product {product}")
        sys.exit(f"Máy không phải Windows — thêm dòng này vào `crontab -e`:\n{line}" if not remove else "Gỡ dòng tương ứng trong `crontab -e`.")
    if remove:
        r = subprocess.run(["schtasks", "/Delete", "/TN", name, "/F"], capture_output=True, text=True)
        sys.exit(r.stdout + r.stderr)
    hh, mm = cfg(product, kind)["time"].split(":")
    extra = f" --kind {kind}" if kind != "daily" else ""
    trig = "-Weekly -DaysOfWeek Monday" if kind == "weekly" else "-Daily"
    if kind == "monthly":  # PowerShell 5.1 không có trigger tháng: tạo bằng schtasks (ngày 2), rồi bổ sung cài đặt chạy bù/đánh thức
        day_of_month = cfg(product, kind).get("day_of_month", 2)
        cmd = f'"{sys.executable}" scripts/meta_claude_daily_report.py --product {product} --kind monthly'
        r = subprocess.run(["schtasks", "/Create", "/TN", name, "/SC", "MONTHLY", "/D", str(day_of_month), "/ST", f"{hh}:{mm}",
                            "/TR", f'cmd /c "cd /d {ROOT} && {cmd}"', "/F"], capture_output=True, text=True)
        print(r.stdout + r.stderr)
        if r.returncode == 0:
            ps = (f"$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries "
                  f"-ExecutionTimeLimit (New-TimeSpan -Hours 1) -MultipleInstances IgnoreNew; Set-ScheduledTask -TaskName '{name}' -Settings $s | Out-Null; "
                  f"(Get-ScheduledTaskInfo -TaskName '{name}').NextRunTime")
            r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8")
            print(r.stdout + r.stderr)
        sys.exit(r.returncode)
    ps = f"""
$a = New-ScheduledTaskAction -Execute '{sys.executable}' -Argument 'scripts\\meta_claude_daily_report.py --product {product}{extra}' -WorkingDirectory '{ROOT}'
$base = [datetime]'{hh}:{mm}'
# Mốc chính + 2 mốc dự phòng: lần chạy trước chết đột ngột (mã 0xC000013A) thì mốc sau chạy lại; kỳ đã gửi thì script tự bỏ qua
$t = @(0, 20, 60 | ForEach-Object {{ New-ScheduledTaskTrigger {trig} -At $base.AddMinutes($_) }})
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 1) -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 5) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName '{name}' -Action $a -Trigger $t -Settings $s -Description 'UA report {kind} (Meta + TikTok + AppLovin) -> email' -Force | Out-Null
Get-ScheduledTask -TaskName '{name}' | Select-Object TaskName,State | Format-List
(Get-ScheduledTaskInfo -TaskName '{name}').NextRunTime
"""
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8")
    print(r.stdout + r.stderr)
    sys.exit(r.returncode)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--no-email", action="store_true", help="Chỉ viết report, không gửi")
    ap.add_argument("--force", action="store_true", help="Gửi lại dù ngày đó đã gửi")
    ap.add_argument("--sample", action="store_true", help="Email mẫu: không cc, không ghi sổ đã gửi")
    ap.add_argument("--kind", choices=("daily", "weekly", "monthly"), default="daily", help="daily = báo cáo ngày (mặc định); weekly = báo cáo tuần gửi Thứ 2; monthly = báo cáo tháng gửi ngày 2, cùng khung")
    ap.add_argument("--date", help="Ngày dữ liệu YYYY-MM-DD (mặc định: hôm qua; weekly: Chủ nhật cuối tuần gần nhất) — dùng khi chạy thử/bù kỳ")
    ap.add_argument("--install", action="store_true", help="Đăng ký lịch hằng ngày theo giờ khai trong daily_report.json")
    ap.add_argument("--uninstall", action="store_true")
    a = ap.parse_args()
    if a.install or a.uninstall:
        install(a.product, remove=a.uninstall, kind=a.kind)
    log(f"Bắt đầu chạy (pid {os.getpid()}, {sys.executable}, argv {sys.argv[1:]})")
    try:
        code = run_report(a.product, a.no_email, a.force, a.date, a.sample, a.kind)
    except BaseException:  # kể cả KeyboardInterrupt/SystemExit: lịch chạy ngầm không có màn hình, phải để lại dấu vết trong log
        import traceback
        log("DỪNG BẤT THƯỜNG:\n" + traceback.format_exc())
        raise
    log(f"Kết thúc, mã thoát {code}")
    sys.exit(code)


if __name__ == "__main__":
    main()
