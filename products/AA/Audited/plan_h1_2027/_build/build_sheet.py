#!/usr/bin/env python3
"""Đẩy sheet_spec.json lên Google Sheet "AA 2027" bằng service account. Chạy lại được nhiều lần (idempotent).

Khác bản gốc products/AA/Audited/research/gtm_us_coloring_20261017/_build/build_sheet.py:
  - KHÔNG đổi tên/xoá tab lạ: chỉ THÊM hoặc THAY đúng các tab có tên trong spec (mỗi tab giữ sheetId cố định nên link #gid không đổi khi dựng lại);
  - tab trong spec["protected_tabs"] (Trang tính1) bị cấm đụng: script chụp giá trị trước và sau, báo lỗi nếu lệch;
  - mỗi ô có kiểu giá trị rõ ràng (chuỗi / số / công thức) nên Google không đoán ngày tháng theo locale vi_VN;
  - sau khi ghi, đọc lại cả ba tab: tìm #REF!/#ERROR!/#VALUE!/#NAME?/#DIV/0!, đối chiếu Re/User/CR/đơn với kpi_h1_2027.csv.

Dùng:
  python -I -X utf8 build_sheet.py                 # dựng + kiểm
  python -I -X utf8 build_sheet.py --verify-only   # chỉ đọc lại và kiểm
  python -I -X utf8 build_sheet.py --dry-run       # chỉ in kích thước các request, không ghi
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
DEFAULT_SA = os.path.join(REPO, "config", "sa-workspace.json")
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
ERR_RE = re.compile(r"^(#(REF|ERROR|VALUE|NAME|DIV/0|N/A|NUM|NULL)[!?]?|Err:\d+|#ERROR!)")


def rgb(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2], 16) / 255.0, "green": int(h[2:4], 16) / 255.0, "blue": int(h[4:6], 16) / 255.0}


def col_index(letters):
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def parse_a1(rng):
    m = re.match(r"^([A-Z]+)(\d+)(?::([A-Z]+)(\d+))?$", rng)
    c1 = col_index(m.group(1))
    r1 = int(m.group(2))
    c2 = col_index(m.group(3)) if m.group(3) else c1
    r2 = int(m.group(4)) if m.group(4) else r1
    return r1, c1, r2, c2   # hàng 1-based, cột 0-based, gồm cả hai đầu


def svc(sa_path):
    creds = service_account.Credentials.from_service_account_file(sa_path, scopes=SCOPES)
    return build("sheets", "v4", credentials=creds, cache_discovery=False)


def call(req, what="", tries=6):
    delay = 5
    for i in range(tries):
        try:
            return req.execute()
        except HttpError as e:
            code = getattr(e.resp, "status", 0)
            if code in (429, 500, 502, 503) and i < tries - 1:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise RuntimeError("%s: %s" % (what, str(e)[:600]))


# ------------------------------------------------------------------ định dạng ô
def resolve_grid(tab):
    """Trả lưới định dạng [hàng][cột] = dict theo thứ tự: kiểu dòng → fmts."""
    nrows = len(tab["rows"])
    nc = len(tab["widths"])
    styles = tab["row_styles"]
    grid = []
    for r in tab["rows"]:
        st = dict(styles.get(r["style"], styles["body"]))
        grid.append([dict(st) for _ in range(nc)])
    for f in tab["fmts"]:
        r1, c1, r2, c2 = parse_a1(f["range"])
        kw = {k: v for k, v in f.items() if k != "range"}
        for r in range(r1, min(r2, nrows) + 1):
            for c in range(c1, min(c2, nc - 1) + 1):
                grid[r - 1][c].update(kw)
    nfmt = {}
    for nf in tab["numfmts"]:
        r1, c1, r2, c2 = parse_a1(nf["range"])
        for r in range(r1, min(r2, nrows) + 1):
            for c in range(c1, min(c2, nc - 1) + 1):
                nfmt[(r - 1, c)] = nf["pattern"]
    return grid, nfmt


def cell_format(st, pattern):
    fmt = {}
    tf = {
        "bold": bool(st.get("bold")),
        "italic": bool(st.get("italic")),
        "fontSize": st.get("size", 10),
        "foregroundColor": rgb(st.get("fg", "#1A1A1A")),
    }
    fmt["textFormat"] = tf
    if st.get("bg"):
        fmt["backgroundColor"] = rgb(st["bg"])
    fmt["verticalAlignment"] = st.get("valign", "TOP")
    fmt["wrapStrategy"] = "WRAP" if st.get("wrap") else "OVERFLOW_CELL"
    if st.get("halign"):
        fmt["horizontalAlignment"] = st["halign"]
    if st.get("border"):
        b = {"style": "SOLID", "color": rgb("#C9CED4")}
        fmt["borders"] = {"top": b, "bottom": b, "left": b, "right": b}
    if pattern:
        fmt["numberFormat"] = {"type": "PERCENT" if pattern.rstrip('"').endswith("%") else "NUMBER", "pattern": pattern}
    fmt["padding"] = {"top": 3, "bottom": 3, "left": 4, "right": 4}
    return fmt


def cell_data(value, st, pattern):
    cd = {"userEnteredFormat": cell_format(st, pattern)}
    if isinstance(value, bool):
        cd["userEnteredValue"] = {"boolValue": value}
    elif isinstance(value, (int, float)):
        cd["userEnteredValue"] = {"numberValue": value}
    elif isinstance(value, str) and value != "":
        if value.startswith("="):
            cd["userEnteredValue"] = {"formulaValue": value}
        else:
            cd["userEnteredValue"] = {"stringValue": value}
    return cd


def tab_requests(tab, sid):
    """Danh sách request cho 1 tab (đã có sheetId = sid)."""
    reqs = []
    grid, nfmt = resolve_grid(tab)
    nc = len(tab["widths"])
    rows = tab["rows"]
    # 1) giá trị + định dạng, chia khối 60 dòng
    CH = 60
    for start in range(0, len(rows), CH):
        rd = []
        for ri in range(start, min(start + CH, len(rows))):
            vals = rows[ri]["cells"]
            rd.append({"values": [cell_data(vals[c] if c < len(vals) else None, grid[ri][c], nfmt.get((ri, c))) for c in range(nc)]})
        reqs.append({"updateCells": {"rows": rd, "fields": "userEnteredValue,userEnteredFormat",
                                     "start": {"sheetId": sid, "rowIndex": start, "columnIndex": 0}}})
    # 2) gộp ô
    for m in tab["merges"]:
        r1, c1, r2, c2 = parse_a1(m)
        reqs.append({"mergeCells": {"range": {"sheetId": sid, "startRowIndex": r1 - 1, "endRowIndex": r2, "startColumnIndex": c1, "endColumnIndex": c2 + 1},
                                    "mergeType": "MERGE_ALL"}})
    # 3) độ rộng cột
    for i, w in enumerate(tab["widths"]):
        reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "COLUMNS", "startIndex": i, "endIndex": i + 1},
                                                   "properties": {"pixelSize": w}, "fields": "pixelSize"}})
    # 4) chiều cao dòng (gộp dòng liền nhau cùng chiều cao)
    run = None
    for ri, r in enumerate(rows):
        h = r.get("height")
        if run and run[2] == h:
            run[1] = ri + 1
        else:
            if run and run[2]:
                reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": run[0], "endIndex": run[1]},
                                                           "properties": {"pixelSize": run[2]}, "fields": "pixelSize"}})
            run = [ri, ri + 1, h]
    if run and run[2]:
        reqs.append({"updateDimensionProperties": {"range": {"sheetId": sid, "dimension": "ROWS", "startIndex": run[0], "endIndex": run[1]},
                                                   "properties": {"pixelSize": run[2]}, "fields": "pixelSize"}})
    # 5) định dạng có điều kiện
    for cd in tab["conds"]:
        r1, c1, r2, c2 = parse_a1(cd["range"])
        rng = {"sheetId": sid, "startRowIndex": r1 - 1, "endRowIndex": r2, "startColumnIndex": c1, "endColumnIndex": c2 + 1}
        cond = {"type": cd["kind"], "values": [{"userEnteredValue": str(cd["value"])}]}
        fmt = {"backgroundColor": rgb(cd["bg"])}
        if cd.get("fg"):
            fmt["textFormat"] = {"foregroundColor": rgb(cd["fg"])}
        reqs.append({"addConditionalFormatRule": {"rule": {"ranges": [rng], "booleanRule": {"condition": cond, "format": fmt}}, "index": 0}})
    # 6) nhóm dòng gập
    for g in tab["groups"]:
        rg = {"sheetId": sid, "dimension": "ROWS", "startIndex": g["r1"] - 1, "endIndex": g["r2"]}
        reqs.append({"addDimensionGroup": {"range": rg}})
        if g["collapsed"]:
            reqs.append({"updateDimensionGroup": {"dimensionGroup": {"range": rg, "depth": 1, "collapsed": True}, "fields": "collapsed"}})
    return reqs


def sheet_props(tab, index):
    nrows = len(tab["rows"]) + 10
    return {
        "sheetId": tab["sheet_id"],
        "title": tab["name"],
        "index": index,
        "gridProperties": {
            "rowCount": max(nrows, 50), "columnCount": len(tab["widths"]) + 1,
            "frozenRowCount": tab.get("freeze_rows", 0), "frozenColumnCount": tab.get("freeze_cols", 0),
            "hideGridlines": bool(tab.get("hide_gridlines")), "rowGroupControlAfter": False,
        },
        "tabColor": rgb(tab["tab_color"]) if tab.get("tab_color") else None,
    }


# ------------------------------------------------------------------ chụp tab được bảo vệ
def snapshot_protected(sheets, sid, names):
    snap = {}
    for n in names:
        try:
            r = call(sheets.spreadsheets().values().get(spreadsheetId=sid, range="'%s'!A1:ZZ2000" % n, valueRenderOption="FORMULA"), "đọc " + n)
            vals = r.get("values", [])
        except RuntimeError as e:
            vals = ["ERR " + str(e)[:80]]
        snap[n] = hashlib.sha256(json.dumps(vals, ensure_ascii=False).encode("utf-8")).hexdigest()[:16] + ":%d" % sum(len(x) for x in vals if isinstance(x, list))
    return snap


# ------------------------------------------------------------------ đối chiếu số
def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def read_kpi_default():
    path = os.path.join(os.path.dirname(HERE), "kpi_h1_2027.csv")
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["la_mac_dinh"] == "True"]
    rows.sort(key=lambda r: r["thang"])
    return rows


def verify(sheets, sid, spec, protected_before=None, protected_after=None):
    problems, info = [], {}
    names = [t["name"] for t in spec["tabs"]]
    reg = spec["registry"]
    data = {}
    for n in names:
        fv = call(sheets.spreadsheets().values().get(spreadsheetId=sid, range="'%s'!A1:ZZ3000" % n, valueRenderOption="FORMATTED_VALUE"), "đọc " + n).get("values", [])
        uv = call(sheets.spreadsheets().values().get(spreadsheetId=sid, range="'%s'!A1:ZZ3000" % n, valueRenderOption="UNFORMATTED_VALUE"), "đọc " + n).get("values", [])
        data[n] = (fv, uv)
        n_err, n_cells = 0, 0
        for ri, row in enumerate(fv, start=1):
            for ci, v in enumerate(row):
                n_cells += 1
                if isinstance(v, str) and ERR_RE.match(v.strip()):
                    n_err += 1
                    problems.append("%s!%s%d lỗi công thức: %s" % (n, chr(65 + ci) if ci < 26 else "?", ri, v[:40]))
        for ri, row in enumerate(uv, start=1):
            for ci, v in enumerate(row):
                if isinstance(v, str) and ERR_RE.match(v.strip()) and ("%s!%s%d" % (n, chr(65 + ci), ri)) not in " ".join(problems):
                    problems.append("%s!%s%d lỗi (unformatted): %s" % (n, chr(65 + ci) if ci < 26 else "?", ri, v[:40]))
        info[n] = {"rows_read": len(fv), "cells_non_empty": n_cells, "errors": n_err}

    # đối chiếu Bảng 2 với kpi_h1_2027.csv (kịch bản mặc định)
    t1 = spec["tabs"][0]["name"]
    uv1 = data[t1][1]

    def cellv(key, col):
        row = reg[key]["row"]
        try:
            return fnum(uv1[row - 1][col])
        except IndexError:
            return None

    kr = read_kpi_default()
    checks = [
        ("Re_tg", "Re mục tiêu", 1e-9), ("u2", "User tổng", 1e-6), ("CR2", "%CR_Tổng", 1e-6), ("don2", "Số đơn", 1e-6),
        ("tep2", "User đúng tệp", 1e-6), ("ads2", "User Ads (tỉ trọng theo file KPI)", 1e-6), ("org2", "User Organic (tỉ trọng theo file KPI)", 1e-6),
        ("don_moi2", "đơn mới cần có @30%", 1e-6), ("ns", "ngân sách ngầm định = User Ads x CPI (đề xuất, chưa chốt)", 1e-6),
        ("gh_p", "đơn gia hạn gói năm @30%", 1e-6), ("crm2", "CR đơn mới @30% (đơn mới ÷ User tổng)", 1e-6),
    ]
    maxdev = {}
    for key, kcol, tol in checks:
        for i, r in enumerate(kr):
            got = cellv(key, 2 + i)
            exp = fnum(r.get(kcol))
            if got is None or exp is None:
                problems.append("không đối chiếu được %s tháng %d (ô=%s, csv=%s)" % (key, i + 1, got, exp))
                continue
            dev = abs(got - exp) / max(abs(exp), 1e-12)
            maxdev[key] = max(maxdev.get(key, 0), dev)
            if dev > max(tol, 5e-5 if key in ("crm2", "CR2") else tol) and key != "Re_tg":
                problems.append("%s T%d: sheet %.6f ≠ csv %.6f (lệch %.4f%%)" % (key, i + 1, got, exp, dev * 100))
            if key == "Re_tg" and dev > 1e-9:
                problems.append("Re mục tiêu T%d: sheet %.2f ≠ csv %.2f" % (i + 1, got, exp))
    info["max_dev_vs_kpi_csv"] = {k: round(v, 10) for k, v in maxdev.items()}
    # chk_dev ≤ 0,5%
    for i in range(6):
        d = cellv("chk_dev", 2 + i)
        if d is None or abs(d) > 0.005:
            problems.append("KIỂM User×CR×ARPPU lệch Re mục tiêu ở T%d: %s" % (i + 1, d))
    # tổng Re mục tiêu H1
    s = sum(cellv("Re_tg", 2 + i) or 0 for i in range(6))
    info["Re_H1_sheet"] = s
    if abs(s - 2110500000) > 1:
        problems.append("Tổng Re mục tiêu H1 = %s ≠ 2.110.500.000" % s)
    # ln(User)/ln(G) = wU
    import math
    for i in range(6):
        g_ = cellv("G", 2 + i)
        mu = cellv("mU", 2 + i)
        if g_ and mu and abs(math.log(mu) / math.log(g_) - 0.7) > 0.01:
            problems.append("ln(bội số User)/ln(G) ở T%d = %.4f ≠ 0,70" % (i + 1, math.log(mu) / math.log(g_)))

    # tab Action Plan: số cần đạt khớp tab 1
    t3 = spec["tabs"][2]["name"]
    uv3 = data[t3][1]
    tg_row = None
    for ri, row in enumerate(uv3, start=1):
        if len(row) > 1 and isinstance(row[1], str) and row[1].startswith("Re mục tiêu (triệu"):
            tg_row = ri
            break
    if tg_row:
        for i in range(6):
            got = fnum(uv3[tg_row - 1][2 + i])
            exp = cellv("Re_tg", 2 + i) / 1e6
            if got is None or abs(got - exp) > 1e-6:
                problems.append("Action Plan Re mục tiêu T%d = %s ≠ %.4f" % (i + 1, got, exp))
    else:
        problems.append("không tìm thấy dòng 'Re mục tiêu (triệu ₫)' ở Action Plan")

    # tab 2: ô số nối sang tab 1
    t2 = spec["tabs"][1]["name"]
    uv2 = data[t2][1]
    found = False
    for row in uv2:
        if len(row) > 3 and isinstance(row[1], str) and row[1].startswith("Re (VND/tháng)"):
            exp = cellv("Re_tg", 2)
            got = fnum(row[3])
            found = True
            if got is None or abs(got - exp) > 1:
                problems.append("Định hướng: Re T1 = %s ≠ %s" % (got, exp))
            break
    if not found:
        problems.append("không tìm thấy dòng số 'Re (VND/tháng)' ở tab Định hướng")
    # máy tính cổng: kết quả ban đầu
    gres = reg.get("g_res")
    if gres:
        row = data[t2][0][gres["row"] - 1]
        info["cong_ket_qua_mac_dinh"] = row[2] if len(row) > 2 else None

    # đề bài của Leader ở 'Trang tính1'!C12 phải còn nguyên (so trước/sau không bắt được ô đã trống từ trước khi dựng)
    prot = spec.get("protected_tabs", [])
    c12 = None
    if "Trang tính1" in prot:
        r = call(sheets.spreadsheets().values().get(spreadsheetId=sid, range="'Trang tính1'!C12", valueRenderOption="UNFORMATTED_VALUE"), "đọc Trang tính1!C12").get("values", [])
        c12 = r[0][0] if r and r[0] else ""
        info["trang_tinh1_C12_ky_tu"] = len(str(c12))
        if len(str(c12).strip()) < 200 or "Plan Q4" not in str(c12):
            problems.append("'Trang tính1'!C12 trống hoặc không còn đề bài của Leader (%d ký tự). Chạy: python -I -X utf8 restore_c12.py" % len(str(c12).strip()))
    if protected_before is not None:
        info["protected_before"] = protected_before
        info["protected_after"] = protected_after
        if protected_before != protected_after:
            problems.append("TAB ĐƯỢC BẢO VỆ BỊ ĐỔI: %s → %s" % (protected_before, protected_after))
        for n_, v_ in protected_before.items():
            if v_.endswith(":0"):
                problems.append("tab được bảo vệ '%s' đang trống ngay từ TRƯỚC khi dựng (so trước/sau không đủ để bắt)" % n_)
    return problems, info


# ------------------------------------------------------------------ chính
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", default=os.path.join(HERE, "sheet_spec.json"))
    ap.add_argument("--sa", default=DEFAULT_SA)
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-verify", action="store_true")
    a = ap.parse_args()

    with open(a.spec, encoding="utf-8") as f:
        spec = json.load(f)
    sid = spec["spreadsheet_id"]
    names = [t["name"] for t in spec["tabs"]]
    prot = spec.get("protected_tabs", [])
    for n in names:
        if n in prot:
            sys.exit("tab '%s' nằm trong danh sách được bảo vệ" % n)

    sheets = svc(a.sa)
    snap_before = snapshot_protected(sheets, sid, prot)

    if a.dry_run:
        for t in spec["tabs"]:
            rq = tab_requests(t, t["sheet_id"])
            print(t["name"], "requests:", len(rq), "bytes:", len(json.dumps(rq)))
        return

    if not a.verify_only:
        meta = call(sheets.spreadsheets().get(spreadsheetId=sid, fields="sheets(properties(sheetId,title,index))"), "đọc metadata")
        existing = [s["properties"] for s in meta["sheets"]]
        mine_ids = {t["sheet_id"] for t in spec["tabs"]}
        dels = []
        for p in existing:
            if p["title"] in names or p["sheetId"] in mine_ids:
                if p["title"] in prot:
                    sys.exit("không được xoá tab bảo vệ")
                dels.append({"deleteSheet": {"sheetId": p["sheetId"]}})
        if dels:
            call(sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": dels}), "xoá tab cũ của kế hoạch")
        n_other = len([p for p in existing if not (p["title"] in names or p["sheetId"] in mine_ids)])
        adds = []
        for i, t in enumerate(spec["tabs"]):
            sp = sheet_props(t, n_other + i)
            if sp["tabColor"] is None:
                sp.pop("tabColor")
            adds.append({"addSheet": {"properties": sp}})
        call(sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": adds}), "thêm tab mới")
        for t in spec["tabs"]:
            rq = tab_requests(t, t["sheet_id"])
            batch, size, nb = [], 0, 0
            for q in rq:
                qs = len(json.dumps(q))
                if batch and (size + qs > 1_500_000 or len(batch) >= 400):
                    call(sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": batch}), "ghi %s [lô %d]" % (t["name"], nb))
                    nb += 1
                    batch, size = [], 0
                batch.append(q)
                size += qs
            if batch:
                call(sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": batch}), "ghi %s [lô %d]" % (t["name"], nb))
                nb += 1
            print("đã ghi", t["name"], "(%d request, %d lô)" % (len(rq), nb), flush=True)

    snap_after = snapshot_protected(sheets, sid, prot)
    result = {"spreadsheetId": sid, "url": "https://docs.google.com/spreadsheets/d/%s/edit" % sid,
              "tabs": [{"name": t["name"], "gid": t["sheet_id"]} for t in spec["tabs"]]}
    if not a.no_verify:
        problems, info = verify(sheets, sid, spec, snap_before, snap_after)
        result["verify"] = info
        result["problems"] = problems
    print(json.dumps(result, ensure_ascii=False, indent=1))
    if result.get("problems"):
        sys.exit(2)


if __name__ == "__main__":
    main()
