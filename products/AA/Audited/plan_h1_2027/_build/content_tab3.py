#!/usr/bin/env python3
"""Tab 3 "Action Plan H1": cột T1..T6, hàng theo plan/calendar.json (lịch sự kiện · mốc roadmap · Social · UA · Monet · IAM · đòn bẩy)."""
import re

from spec_lib import PAL, Tab
from content_tab2 import shorten
from src_loader import Data

TAB3 = "Action Plan H1"
W3 = [96, 210] + [262] * 6 + [330]
NC = 9
MC = ["C", "D", "E", "F", "G", "H"]   # cột tháng (trùng cột tháng ở Bảng 2 của tab Plan số)
SN = "[[sn:Re_moc]]"


def iso_vn(s):
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", s or "")
    return "%s/%s/%s" % (m.group(3), m.group(2), m.group(1)) if m else (s or "")


def bullets(v):
    if isinstance(v, list):
        return "\n".join("• " + x for x in v)
    return v or ""


def build_tab3(reg, D):
    t = Tab(TAB3, W3, reg, sheet_id=20273, tab_color="#E69138")
    t.freeze_rows = 2
    t.freeze_cols = 0
    cal = D.cal
    months = cal["months"]

    t.add(["ARTASY (AA) · ACTION PLAN H1/2027 (T1–T6/2027)"], "title", height=30, merge=[(0, 8)])
    hdr = ["", ""] + ["%s\n%s" % (m["label"], m["range"]) for m in months] + ["CƠ CHẾ · KPI · CỜ"]
    r_h = t.add(hdr, "header", height=40)
    t.fmt("C%d:H%d" % (r_h, r_h), bg=PAL["plan"], halign="CENTER")

    t.add([
        "Lịch việc theo tháng cho Social, UA, Monet, IAM, đi từ đòn bẩy U1–U4 và C1–C4 ở tab Định hướng truyền thông H1; số cần đạt lấy bằng công thức từ tab Plan số H1/2027. "
        "Ngày sự kiện đã kiểm nguồn ngày %s (bảng cuối tab, mã D1–D24). Các mục ASO, Monet, IAM là ĐỀ XUẤT cho owner và Leader: kế hoạch không đổi chữ/ảnh store, giá hay offer, không chốt ngân sách H1. "
        "Mức tin: T1 bản ghi · T2 quan sát từ chỉ số · T3 nguồn ngoài hoặc lời Leader/roadmap · T4 suy diễn có nhãn. Nội dung trong từng ô viết theo mặc định (70/30, ARPPU phẳng); số ở khối 'Số cần đạt' tự đổi khi sửa ô vàng. "
        "Mỗi việc đúng một handle theo config/team-roster.md (TrangDMT cho Social, HuongLNQ cho UA); Monet, IAM, Product chưa có người nên LuongTD giữ tạm, vai trò cần có ghi cạnh handle." % cal["meta"]["ngay_kiem_nguon"]
    ], "subtitle", merge=[(0, 8)])
    r = t.add(["Chú giải:", "Thực tế", "Kế hoạch", "Ô giả định (sửa ở tab Plan số)", "Cờ 🟡 = chưa xác nhận"], "body")
    t.fmt_rc(r, 0, 0, bold=True)
    t.fmt_rc(r, 1, 1, bg=PAL["actual"], halign="CENTER")
    t.fmt_rc(r, 2, 2, bg=PAL["plan"], halign="CENTER")
    t.fmt_rc(r, 3, 3, bg=PAL["input"], halign="CENTER")
    t.fmt_rc(r, 4, 4, bg=PAL["flag"], halign="CENTER")
    t.blank()

    # ------------------------------------------------------------- số cần đạt
    t.add(["SỐ CẦN ĐẠT THEO THÁNG — công thức nối tab Plan số H1/2027 (mục tiêu mặc định 70/30, ARPPU phẳng)"], "section", height=24, merge=[(0, 8)])

    def num(name, key, pat, note, scale=None, bold=False):
        cells = ["", name]
        for c in MC:
            f = "=%s%s[[r:%s]]" % (SN, c, key)
            if scale:
                f += "/" + scale
            cells.append(f)
        cells.append(note)
        r = t.add(cells, "tbody")
        t.fmt("C%d:H%d" % (r, r), bg=PAL["plan"], halign="CENTER")
        t.numfmt("C%d:H%d" % (r, r), pat)
        t.fmt_rc(r, 1, 1, bold=bold)
        return r

    num("Re mục tiêu (triệu ₫)", "Re_tg", "#,##0.0", "KPI file 2027, chỉnh được ở tab Plan số (ô vàng).", "1000000", True)
    num("Re SÀN B (triệu ₫; KHUYẾN NGHỊ làm sàn chính thức: số đơn theo đà, ARPPU phẳng)", "Re_san", "#,##0.0", "Khớp điều kiện 'ARPPU giữ phẳng'; Leader chọn sàn ở QĐ12; tab Plan số giữ sẵn cả hai dòng (SÀN A, SÀN B), chưa có ô chuyển.", "1000000")
    num("Re SÀN A (triệu ₫; đà CAGR Re/ngày T4→T10; tham chiếu nếu ARPPU tiếp tục tăng)", "Re_da", "#,##0.0", "Cao hơn KPI ở T5–T6 và đòi ARPPU tăng tiếp tới 536.836 ở T6 (trần 521.666), nên không dùng làm sàn.", "1000000")
    num("User tổng", "u2", "#,##0", "Mốc T10 17.990. T2 chỉ có 28 ngày: đọc theo tháng, không so theo ngày với T3.", None, True)
    num("  user đúng tệp (US+GB+CA+AU, iOS)", "tep2", "#,##0", "Mốc T10 5.950. Leader theo dõi chỉ số này.")
    num("  User Ads", "ads2", "#,##0", "Mốc T10 4.265.")
    num("  User Organic", "org2", "#,##0", "Mốc T10 13.725.")
    num("%CR_Tổng", "CR2", "0.00%", "Mốc T10 3,81%.", None, True)
    num("  CR đơn mới (đơn mới ÷ User tổng)", "crm2", "0.00%", "Mốc T10 2,20%.")
    num("  đơn mới/ngày", "dm_ngay2", "0.0", "Mốc T10 12,7. T2 cao hơn T3 theo ngày vì tháng 2 có 28 ngày; KPI tháng của file không đổi nhịp, đọc theo tháng.")
    num("Đơn gói năm đến hạn gia hạn", "due", "#,##0", "Đơn gói năm mới của cùng tháng 2026 (cộng 337); gia hạn ở 15/30/45% xem tab Plan số.")
    num("Ngân sách ngầm định (triệu ₫) — ĐỀ XUẤT", "ns", "#,##0.0", "User Ads × CPI 22.000 ₫. Chưa chốt; ở CPI US 3 network T10 (41.297 ₫) gấp 1,9 lần.", "1000000")
    t.blank()

    # ------------------------------------------------------------- hàng lịch
    t.add(["LỊCH VIỆC — theo nhóm; ô trống = không có việc mới trong tháng đó"], "section", height=24, merge=[(0, 8)])
    group_title = {
        "Lịch sự kiện": "LỊCH SỰ KIỆN",
        "Social": "SOCIAL",
        "UA": "UA",
        "Monet": "MONET",
        "IAM": "IAM",
        "Đòn bẩy": "ĐÒN BẨY",
        "Mốc roadmap": "MỐC ROADMAP",
    }
    prev = None
    for row in cal["rows"]:
        grp = group_title.get(row["group"], row["group"])
        own_row = row["owner"] if " · " in row["owner"] else "LuongTD (giữ tạm) · vai trò cần có: " + row["owner"]
        cells = [grp if grp != prev else "", row["name"] + "\nOwner: " + own_row]
        prev = grp
        for k in ("T1", "T2", "T3", "T4", "T5", "T6"):
            cells.append(bullets(row["cells"].get(k)))
        fl = row.get("flags") or []
        side = "Cơ chế: " + row["mechanism"] + "\nKPI: " + (row["kpi"] if isinstance(row["kpi"], str) else "; ".join(row["kpi"]))
        if fl:
            side += "\nCờ:\n" + "\n".join("• " + f for f in fl)
        cells.append(side)
        r = t.add(cells, "tbody")
        t.fmt_rc(r, 0, 0, bold=True)
        t.fmt_rc(r, 1, 1, bold=True)
        t.fmt_rc(r, 8, 8, size=9, fg="#444444")
    t.blank()

    # ------------------------------------------------------------- ngày đọc số
    t.add(["NGÀY ĐỌC SỐ VÀ MỐC CẦN NHỚ"], "section", height=24, merge=[(0, 8)])
    t.add(["Ngày", "Thứ", "Việc", "", "", "", "Nhóm", "", ""], "header", height=22, merge=[(2, 5), (6, 8)])
    for x in cal["reading_dates"]:
        r = t.add([iso_vn(x["ngay"]), x["thu"], x["viec"], None, None, None, x["dong"], None, None], "tbody", merge=[(2, 5), (6, 8)])
        t.fmt_rc(r, 0, 0, bold=True)
    t.blank()

    # ------------------------------------------------------------- IAE
    t.add(["THẺ IN-APP EVENT (ĐỀ XUẤT) — chỉ áp dụng nếu Leader mở lại IAE (QĐ1); lệnh dừng IAE ngày 25/10/2026 vẫn còn hiệu lực"], "section", height=24, merge=[(0, 8)])
    t.add(["Mã", "Nhãn", "Chủ đề", "", "Bắt đầu", "Xuất bản sớm nhất", "Kết thúc", "Hạn đề cử (3 tuần, tính từ ngày bắt đầu thẻ)", "Hạn đề cử (8 tuần, bài story)"], "header", height=40, merge=[(2, 3)])
    for e in cal["in_app_events"]:
        r = t.add([e["ma"], e["badge"], e["chu_de"], None, iso_vn(e["bat_dau"]), iso_vn(e["xuat_ban_som_nhat"]), iso_vn(e["ket_thuc"]), iso_vn(e["de_cu_3_tuan"]), iso_vn(e["de_cu_8_tuan"])],
                  "tbody", merge=[(2, 3)])
        t.fmt_rc(r, 0, 0, bold=True)
    t.add(["Luật Apple (T1): thẻ tối đa 31 ngày; xuất bản tối đa 14 ngày trước ngày bắt đầu; đề cử featuring nên nộp tối thiểu 3 tuần trước ngày xuất bản (8 tuần nếu muốn thành bài story). "
           "Mốc tính hạn đề cử: Apple chỉ nói 'tối thiểu 3 tuần' và ngày nhập là ngày xuất bản dự kiến, không nói rõ tính từ đâu. Bảng tính hạn từ ngày BẮT ĐẦU thẻ; cách an toàn là nhập ngày bắt đầu thẻ làm ngày xuất bản dự kiến trong form đề cử (giữ 21/12 cho E1). Nếu tính từ ngày xuất bản sớm nhất thì hạn sớm hơn 1 tuần (E1: 07/12/2026). "
           "Toàn bộ khối này chỉ áp dụng nếu Leader mở lại IAE (QĐ1): hạn E1 (21/12/2026) và E2 (18/01/2027, hoặc 14/12/2026 cho bài story) rơi trước hoặc sát đầu kỳ test nên cần Leader quyết sớm."], "note", merge=[(0, 8)])
    t.blank()

    # ------------------------------------------------------------- chi tiết đòn bẩy (gập)
    t.add(["CHI TIẾT VIỆC THEO ĐÒN BẨY (U1–U5, C1–C4, ARPPU phẳng, cổng 31/01) — bấm dấu + bên trái để mở"], "section", height=24, merge=[(0, 8)])
    first = t.n + 1
    t.add(["Mã", "Đòn bẩy · owner"] + ["%s\n%s" % (m["label"], m["range"]) for m in months] + ["KPI (mốc → mục tiêu)"], "header", height=40)
    t.fmt("C%d:H%d" % (t.n, t.n), bg=PAL["plan"], halign="CENTER")
    levers = [("USER", l) for l in D.lu["dong_bay"]] + [("CR", l) for l in D.lc["dong_bay"]]
    for grp, l in levers:
        n = l["name"][len(l["id"]) + 3:] if l["name"].startswith(l["id"] + " — ") else l["name"]
        own = "%s · %s" % (Data.owner_handle(l), Data.owner_role_text(l))
        kp = "\n".join("• %s: %s — mốc: %s; mục tiêu: %s" % (
            k["id"], k["metric"], str(k["baseline"]),
            "; ".join("%s: %s" % (a, b) for a, b in k["target"].items()) if isinstance(k["target"], dict) else str(k["target"])) for k in l["kpi"])
        cells = [l["id"], n + "\nOwner: " + own] + [l["actions"].get(k, "") for k in ("T1", "T2", "T3", "T4", "T5", "T6")] + [kp]
        r = t.add(cells, "tbody")
        t.fmt_rc(r, 0, 0, bold=True)
        t.fmt_rc(r, 1, 1, bold=True)
        t.fmt_rc(r, 8, 8, size=9, fg="#444444")
    t.group(first, t.n, True)
    t.blank()

    # ------------------------------------------------------------- ngày đã kiểm nguồn (gập)
    t.add(["NGÀY ĐÃ KIỂM NGUỒN (24 ngày và quy tắc; kiểm %s) — bấm dấu + bên trái để mở" % cal["meta"]["ngay_kiem_nguon"]], "section", height=24, merge=[(0, 8)])
    first = t.n + 1
    t.add(["Mã", "Ngày", "Plan ghi", "Kết quả kiểm", "", "", "Nguồn", "", "Tầng"], "header", height=22, merge=[(3, 5), (6, 7)])
    for x in cal["dates_verified"]:
        src = x["nguon"]
        src = "\n".join(src) if isinstance(src, list) else src
        r = t.add([x["id"], x["ngay"], x["plan_ghi"], x["ket_qua"], None, None, src, None, x["tier"]], "tbody", merge=[(3, 5), (6, 7)])
        t.fmt_rc(r, 0, 0, bold=True)
        t.fmt_rc(r, 6, 6, size=9)
    t.group(first, t.n, True)
    for note in cal["meta"].get("ghi_chu", []):
        t.add([note], "note", merge=[(0, 8)])
    return t
