#!/usr/bin/env python3
"""Bản đồ năng lực từng sản phẩm — và CỔNG chặn ô phân tích không tồn tại.

Vì sao có script này (kế hoạch đa sản phẩm, hạng mục 3):
Khi repo chỉ có một sản phẩm, "thị trường nào × nền tảng nào × nguồn nào" là kiến thức ngầm
trong đầu người làm. Có nhiều sản phẩm thì nó thành nguồn sai kiểu mới:

  * Phân tích chạy cho một ô sản phẩm KHÔNG có (app chỉ có Android mà đòi cắt iOS; thị
    trường sản phẩm chưa mở) → đọc rỗng → báo cáo viết "không có dữ liệu / giảm về 0",
    trong khi sự thật là **chưa bao giờ có**. Không lỗi, chỉ sai.
  * Nguồn "tưởng đã nối": khai định danh app rồi nên pipeline chạy, nhưng chưa từng kéo
    được dữ liệu nào — bảng vẫn hiện ra, chỉ toàn số 0.

Script trả lời hai câu, bằng BẰNG CHỨNG trên đĩa chứ không bằng bảng khai tay:
  1. Sản phẩm này đang nối được gì, đến đâu?          → `--product MA`
  2. Danh sách ô hợp lệ để fan-out là gì?              → `--cells --markets JP,VN --platforms iOS,Android`

Trạng thái tự đo (không khai tay — khai tay thì bảng nói "đã nối" rất lâu sau khi đứt):
    chưa khai → thiếu chìa → khai rồi, chưa có dữ liệu → có dữ liệu (đến ngày X)

CLI:
    python scripts/product_readiness.py                       # sản phẩm đang focus
    python scripts/product_readiness.py --product MJ
    python scripts/product_readiness.py --all                  # mọi sản phẩm đã khai
    python scripts/product_readiness.py --json
    python scripts/product_readiness.py --cells --markets JP,VN --platforms both
    python scripts/product_readiness.py --selftest
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from product import ProductError, focus, raw_dir  # noqa: E402
from registry import RegistryError, market_codes, project, project_codes, repo_root  # noqa: E402

CAPS_REL = "config/product_capabilities.json"

ST_UNDECLARED = "chưa khai"
ST_NO_KEY = "thiếu chìa"
ST_NO_DATA = "khai rồi, chưa có dữ liệu"
ST_OK = "có dữ liệu"

DATE_RE = re.compile(r"(20\d{2})[-_]?(\d{2})(?:[-_]?(\d{2}))?")


def _caps() -> dict:
    path = repo_root() / CAPS_REL
    if not path.exists():
        raise SystemExit(f"[readiness] Không tìm thấy {CAPS_REL} — file khai báo PHẢI được commit.")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise SystemExit(f"[readiness] Không đọc được {CAPS_REL}: {exc}")


def _newest_date(paths: list) -> str | None:
    """Ngày mới nhất đọc được TỪ TÊN FILE — không dùng mtime.

    mtime đổi mỗi lần `git pull`/checkout nên nó nói về lần sao chép file, không nói dữ liệu
    mới đến đâu. Tên file trong repo này luôn mang kỳ dữ liệu.
    """
    best = None
    for p in paths:
        for m in DATE_RE.finditer(p.name):
            y, mo, d = m.group(1), m.group(2), m.group(3) or "01"
            try:
                got = date(int(y), int(mo), int(d))
            except ValueError:
                continue
            if got > date.today():
                continue  # kỳ tương lai trong tên file = nhãn kế hoạch, không phải dữ liệu
            if best is None or got > best:
                best = got
    return best.isoformat() if best else None


COVERAGE_LEDGER = "_pull_coverage.json"
MONTH_RE = re.compile(r"20\d{2}-\d{2}")
DAY_RE = re.compile(r"20\d{2}-\d{2}-\d{2}")


def _probe_root(pattern: str) -> str:
    """Phần đường dẫn CỐ ĐỊNH của một mẫu `data_probe` — cắt tại ký tự đại diện đầu tiên."""
    head = []
    for part in str(pattern).replace("\\", "/").split("/"):
        if any(ch in part for ch in "*?["):
            break
        if part:
            head.append(part)
    return "/".join(head)


def _coverage_latest(root: Path, probes: list) -> tuple:
    """(kỳ mới nhất DÙNG ĐƯỢC, ghi chú) đọc từ sổ độ phủ `_pull_coverage.json` của nguồn.
    Nguồn không có sổ → trả (None, "") để người gọi lùi về `_newest_date` như cũ.

    VÌ SAO không suy kỳ từ tên file cho nguồn kiểu này: BusMetrics đặt tên theo QUÝ với năm
    đứng CUỐI (`<MÃ>_busMetrics_<thị trường>_<nền tảng>_Q3_2026.csv`) nên `DATE_RE` mù — đo
    được 221/221 file BusMetrics của một sản phẩm không khớp, và dòng in ra là "không đọc
    được kỳ từ tên file" cho 11 sản phẩm.
    Dạy `DATE_RE` đọc khuôn quý cũng SAI SỐ: `_Q3_2026` → 30/09/2026 vượt hôm nay nên bị
    hàng rào "kỳ tương lai" chặn, tụt xuống `_Q2_2026` → in 30/06/2026 trong khi sự thật là
    31/07/2026 — đổi một lời thú nhận trung thực lấy một con số sai thấp hơn một tháng.
    Tệ hơn nữa: sản phẩm duy nhất "đọc được kỳ" lại đang in SỐ SAI, vì mẫu quét
    `Business Metrics/**/*.csv` trúng cả file `<MÃ>_iosPriceHistory_*_20260814.csv` — ngày
    ảnh chụp GIÁ iOS, không phải kỳ doanh thu.

    Sổ độ phủ là nguồn ĐÚNG và đã nằm sẵn trên đĩa (13 sản phẩm có
    `Business Metrics/_pull_coverage.json`, do powerbi_pull.py ghi mỗi lượt kéo). Áp ĐÚNG
    luật của `refresh_data.py::_max_from_busmetrics` để hai đường không in hai ngày khác
    nhau cho cùng một thư mục: BỎ tháng bị đánh dấu cụt (`complete: false`), lấy tháng dùng
    được lớn nhất, quy về ngày cuối tháng.

    Không khai riêng cho từng nguồn: chỗ nào có sổ thì đọc sổ. Nguồn khác bắt đầu ghi cùng
    khuôn sổ là tự động được hưởng, không phải sửa script lần nữa.
    """
    for pattern in probes or []:
        head = _probe_root(pattern)
        if not head:
            continue
        book_path = root / head / COVERAGE_LEDGER
        if not book_path.is_file():
            continue
        try:
            book = json.loads(book_path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        # Sổ có cả khoá chú thích (`_readme`) — chỉ nhận khoá dạng YYYY-MM có thân là bản ghi.
        months = {k: v for k, v in book.items()
                  if isinstance(v, dict) and MONTH_RE.fullmatch(str(k))}
        if not months:
            continue
        cut = sorted((m for m in months if months[m].get("complete") is False), reverse=True)
        usable = sorted((m for m in months if months[m].get("complete") is not False), reverse=True)
        if not usable:
            return None, (f"sổ {head}/{COVERAGE_LEDGER} chưa có tháng nào trọn"
                          + (f" (đang cụt: {', '.join(cut)})" if cut else ""))
        newest = usable[0]
        end = str(months[newest].get("month_end") or "")
        if not DAY_RE.fullmatch(end):
            y, mo = int(newest[:4]), int(newest[5:7])
            nxt = date(y + 1, 1, 1) if mo == 12 else date(y, mo + 1, 1)
            end = (nxt - timedelta(days=1)).isoformat()
        # Tháng cụt bị bỏ phải NÓI RA, không in trơn con số: người đọc cần biết mốc này thấp
        # hơn tháng đã kéo vì tháng đó chưa đóng, chứ không phải vì nguồn đứt.
        newer_cut = [m for m in cut if m > newest]
        return end, (f"đã bỏ tháng cụt {', '.join(newer_cut)}" if newer_cut else "")
    return None, ""


def source_status(code: str, key: str, spec: dict) -> dict:
    """Đo trạng thái MỘT nguồn của MỘT sản phẩm."""
    out = {"source": key, "label": spec.get("label", key), "status": ST_UNDECLARED,
           "missing_fields": [], "files": 0, "latest": None, "latest_from": None,
           "latest_note": "", "note": spec.get("note")}

    try:
        p = project(code)
    except RegistryError as exc:
        out["note"] = str(exc)
        return out

    missing = [f for f in (spec.get("requires_fields") or []) if not p.get(f)]
    out["missing_fields"] = missing
    if missing:
        return out

    # `requires_any_fields`: khai MỘT trong các trường là đủ. Cần cho nguồn mà một tài khoản chạy
    # nhiều app (Google Ads: `google_ads_accounts` là danh sách nơi cần quét, và `google_ads_pull.py`
    # nhận cả hai trường) — đòi riêng `google_ads_customer_id` làm 11 sản phẩm đã có dữ liệu bị báo
    # "chưa khai" (đo 27/10/2026).
    any_fields = spec.get("requires_any_fields") or []
    if any_fields and not any(p.get(f) for f in any_fields):
        out["missing_fields"] = [" hoặc ".join(any_fields)]
        return out

    for rel in spec.get("credentials") or []:
        if not (repo_root() / rel).exists():
            out["status"] = ST_NO_KEY
            out["note"] = f"Thiếu {rel}"
            return out

    probes = spec.get("data_probe") or []
    if not probes:
        # Nguồn không có dữ liệu trong thư mục sản phẩm (ví dụ dữ liệu dọc ngành ở gốc repo).
        out["status"] = ST_NO_DATA if spec.get("scope") != "vertical" else "ngoài phạm vi sản phẩm"
        return out

    try:
        root = raw_dir(code=code)
    except ProductError as exc:
        out["status"] = ST_NO_DATA
        out["note"] = str(exc)
        return out

    hits: list = []
    for pattern in probes:
        hits.extend(f for f in root.glob(pattern) if f.is_file())
    out["files"] = len(hits)
    if hits:
        out["status"] = ST_OK
        ledger, note = _coverage_latest(root, probes)
        if ledger:
            out["latest"], out["latest_from"], out["latest_note"] = ledger, COVERAGE_LEDGER, note
        else:
            out["latest"], out["latest_from"] = _newest_date(hits), "tên file"
            out["latest_note"] = note
    else:
        out["status"] = ST_NO_DATA
    return out


def platforms_for(code: str, caps: dict | None = None) -> list:
    """Nền tảng của sản phẩm: khai tường minh > suy từ định danh app đã khai."""
    caps = caps or _caps()
    declared = ((caps.get("products") or {}).get(code) or {}).get("platforms")
    if declared:
        return list(declared)
    p = project(code)
    out = []
    if p.get("asc_app_id"):
        out.append("iOS")
    if p.get("play_package"):
        out.append("Android")
    return out


def markets_for(code: str, caps: dict | None = None) -> list:
    caps = caps or _caps()
    declared = ((caps.get("products") or {}).get(code) or {}).get("markets")
    if declared:
        return list(declared)
    p = project(code)
    return list(p.get("markets") or [])


def readiness(code: str, caps: dict | None = None) -> dict:
    caps = caps or _caps()
    src_specs = {k: v for k, v in (caps.get("sources") or {}).items() if not k.startswith("_")}
    expected = ((caps.get("products") or {}).get(code) or {}).get("sources_expected")
    keys = list(expected) if expected else list(src_specs)

    sources = [source_status(code, k, src_specs.get(k) or {}) for k in keys if k in src_specs]
    live = {s["source"] for s in sources if s["status"] == ST_OK}

    plats = []
    for name in platforms_for(code, caps):
        spec = (caps.get("platforms") or {}).get(name) or {}
        need = spec.get("requires_any") or []
        plats.append({
            "platform": name,
            "ready": (not need) or bool(set(need) & live),
            "requires_any": need,
            "have": sorted(set(need) & live),
        })

    return {
        "product": code,
        "name": project(code).get("name", code),
        "active": bool(project(code).get("active")),
        "markets": markets_for(code, caps),
        "platforms": plats,
        "sources": sources,
    }


def cells(code: str, markets: list, platforms: list, caps: dict | None = None,
          analysis: str | None = None) -> dict:
    """Ô hợp lệ để fan-out + ô bị loại KÈM LÝ DO (không loại im lặng).

    `analysis` (khai trong `analyses`) siết thêm, theo MỘT TRONG HAI cơ sở đo — trường `basis`:

      * `basis="data"` (mặc định, dùng `sources_any`) — nền tảng chỉ hợp lệ khi có ÍT NHẤT
        một nguồn của loại đó ĐANG CÓ DỮ LIỆU. Không có nó thì 'Web' lọt vào phân tích phễu
        store rồi trả rỗng, và người đọc hiểu là "tụt về 0". Đây là cổng cho việc ĐỌC SỐ.
      * `basis="declared"` (dùng `sources_declared_any`) — nền tảng hợp lệ khi sản phẩm ĐÃ
        KHAI định danh trên gian hàng đó, KHÔNG cần có số. Đây là cổng cho việc SẢN XUẤT ẤN
        PHẨM cửa hàng: dựng ảnh không đọc số nào, nên "khai rồi, chưa có dữ liệu" không phải
        lý do để chặn. Nếu ép nhánh này đi qua cơ sở DỮ LIỆU thì một app có mặt thật trên
        cửa hàng vẫn bị từ chối dựng ảnh chỉ vì chưa kéo được analytics về (ca PA, 03/09/2026).
    """
    caps = caps or _caps()
    rd = readiness(code, caps)
    ok_markets = {m.upper() for m in rd["markets"]}
    ready_plats = {p["platform"] for p in rd["platforms"] if p["ready"]}
    known_plats = {p["platform"] for p in rd["platforms"]}

    analysis_label, analysis_plats, analysis_basis = None, None, "data"
    if analysis:
        spec = (caps.get("analyses") or {}).get(analysis)
        if not spec:
            valid = ", ".join(k for k in (caps.get("analyses") or {}) if not k.startswith("_"))
            raise SystemExit(f"[readiness] Loại phân tích '{analysis}' chưa khai trong {CAPS_REL}. Hợp lệ: {valid}")
        analysis_label = spec.get("label", analysis)
        analysis_basis = spec.get("basis") or "data"
        src_specs = caps.get("sources") or {}
        analysis_plats = set()
        if analysis_basis == "declared":
            # ĐÃ KHAI = mọi trạng thái trừ "chưa khai" (thiếu chìa / chưa có dữ liệu vẫn tính
            # là có mặt trên gian hàng — đó là câu hỏi về ĐỊNH DANH, không phải về SỐ).
            declared = {s["source"] for s in rd["sources"] if s["status"] != ST_UNDECLARED}
            for key in spec.get("sources_declared_any") or []:
                if key in declared:
                    analysis_plats |= set((src_specs.get(key) or {}).get("platforms") or [])
            # KHÔNG giao với `ready_plats`: ready_plats đòi có dữ liệu sống, chính là thứ
            # nhánh này cố ý không hỏi tới.
            ready_plats = known_plats & analysis_plats
        else:
            live = {s["source"] for s in rd["sources"] if s["status"] == ST_OK}
            for key in spec.get("sources_any") or []:
                if key in live:
                    analysis_plats |= set((src_specs.get(key) or {}).get("platforms") or [])
            ready_plats = ready_plats & analysis_plats

    keep, drop = [], []
    for m in markets:
        mm = m.strip().upper()
        for pl in platforms:
            pp = pl.strip()
            pp = {"ios": "iOS", "android": "Android", "adr": "Android", "web": "Web"}.get(pp.lower(), pp)
            if mm not in ok_markets:
                drop.append({"market": mm, "platform": pp,
                             "why": f"Sản phẩm {code} không khai vận hành ở thị trường {mm} "
                                    f"(đang khai: {', '.join(sorted(ok_markets)) or 'chưa khai'})"})
            elif pp not in known_plats:
                drop.append({"market": mm, "platform": pp,
                             "why": f"Sản phẩm {code} không có nền tảng {pp} "
                                    f"(đang có: {', '.join(sorted(known_plats)) or 'chưa khai'})"})
            elif pp not in ready_plats:
                if analysis_plats is not None and pp not in analysis_plats:
                    if analysis_basis == "declared":
                        why = (f"Sản phẩm {code} chưa khai định danh trên gian hàng của nền tảng {pp} "
                               f"— không có gì để '{analysis_label}'")
                    else:
                        why = (f"Nền tảng {pp} không có nguồn nào cho '{analysis_label}' — phân tích sẽ đọc "
                               "rỗng và trông như 'giảm về 0'")
                else:
                    need = next((p["requires_any"] for p in rd["platforms"] if p["platform"] == pp), [])
                    why = (f"Nền tảng {pp} chưa có nguồn dữ liệu nào ({' hoặc '.join(need)}) "
                           "— phân tích sẽ đọc rỗng và trông như 'giảm về 0'")
                drop.append({"market": mm, "platform": pp, "why": why})
            else:
                keep.append({"market": mm, "platform": pp})
    return {"product": code, "cells": keep, "dropped": drop}


def _print(rd: dict) -> None:
    print(f"[readiness] {rd['product']} — {rd['name']} ({'đang hoạt động' if rd['active'] else 'chưa bật'})")
    print(f"  Thị trường: {', '.join(rd['markets']) or '— chưa khai —'}")
    for p in rd["platforms"]:
        mark = "OK  " if p["ready"] else "CHƯA"
        have = ", ".join(p["have"]) or "không nguồn nào"
        print(f"  {mark} {p['platform']:8s} nguồn: {have}")
    if not rd["platforms"]:
        print("  CHƯA nền tảng nào — chưa khai định danh app (asc_app_id / play_package).")
    print("  Nguồn:")
    for s in rd["sources"]:
        extra = ""
        if s["status"] == ST_OK:
            extra = f"{s['files']} file, mới nhất {s['latest'] or 'không đọc được kỳ từ tên file'}"
            if s.get("latest_note"):
                extra += f" ({s['latest_note']})"
        elif s["missing_fields"]:
            extra = "thiếu khai: " + ", ".join(s["missing_fields"])
        elif s.get("note"):
            extra = s["note"]
        print(f"    {s['status']:28s} {s['label']}" + (f"  — {extra}" if extra else ""))


def _selftest() -> int:
    """Ca thử trên khai báo giả — không đụng file thật."""
    # Mã dùng để thử = một dự án ĐÃ KHAI nhưng chưa bật (không gõ cứng mã của sản phẩm nào):
    # bộ đọc registry cố tình báo lỗi với mã chưa khai, nên ca thử phải dùng mã thật.
    spare = next((c for c in project_codes() if not project(c).get("active")), None)
    if not spare:
        print("  BỎ QUA selftest: registry chưa có dự án nào ở trạng thái chưa bật để thử.")
        return 0
    caps = {
        "platforms": {"iOS": {"requires_any": ["asc"]}, "Android": {"requires_any": ["play_console"]}},
        "sources": {"asc": {"label": "ASC", "requires_fields": ["asc_app_id"], "data_probe": []},
                    "play_console": {"label": "Play", "requires_fields": ["play_package"], "data_probe": []}},
        "products": {spare: {"platforms": ["iOS"], "markets": ["JP"]}},
    }
    ok = True

    def chk(label, cond, extra=""):
        nonlocal ok
        print(f"  {'OK  ' if cond else 'FAIL'} {label} {extra}")
        ok = ok and bool(cond)

    got = cells(spare, ["JP", "VN"], ["iOS", "Android"], caps)
    chk("thị trường chưa khai bị loại KÈM LÝ DO",
        any(d["market"] == "VN" and "thị trường" in d["why"] for d in got["dropped"]))
    chk("nền tảng sản phẩm không có bị loại",
        any(d["platform"] == "Android" and "nền tảng" in d["why"] for d in got["dropped"]))
    chk("nguồn chưa có dữ liệu ⇒ ô iOS cũng bị loại (không đọc rỗng)",
        any(d["market"] == "JP" and d["platform"] == "iOS" for d in got["dropped"]))
    chk("không im lặng: mọi ô bị loại đều có lý do",
        all(d.get("why") for d in got["dropped"]), f"{len(got['dropped'])} ô")

    caps_an = json.loads(json.dumps(caps))
    caps_an["analyses"] = {"aso": {"label": "ASO", "sources_any": ["asc"]}}
    got2 = cells(spare, ["JP"], ["iOS"], caps_an, "aso")
    chk("--for loại phân tích: nguồn chưa có dữ liệu ⇒ ô bị loại đúng lý do",
        any("ASO" in d["why"] or "nguồn dữ liệu" in d["why"] for d in got2["dropped"]))
    try:
        cells(spare, ["JP"], ["iOS"], caps_an, "khong_ton_tai")
        chk("loại phân tích chưa khai phải BÁO LỖI", False)
    except SystemExit:
        chk("loại phân tích chưa khai phải BÁO LỖI", True)

    # basis="declared": ĐÃ KHAI gian hàng là đủ, KHÔNG cần có số. Đây là cặp ca thử canh
    # đúng cái bẫy 03/09/2026 — cùng một sản phẩm, cùng một nền tảng: nhánh ĐỌC SỐ phải
    # chặn, nhánh DỰNG ẢNH phải cho qua. Hai ca này phải luôn đi cùng nhau.
    caps_pr = json.loads(json.dumps(caps))
    # `platforms` trên từng nguồn là thứ ánh xạ nguồn → nền tảng; fixture ở trên không cần
    # nó, nhánh declared thì cần. Thêm luôn một gian hàng KHÔNG sản phẩm nào khai
    # (`web_store`) để có ca đối chứng cho vế "không nới".
    caps_pr["sources"]["asc"]["platforms"] = ["iOS"]
    caps_pr["sources"]["play_console"]["platforms"] = ["Android"]
    caps_pr["sources"]["web_store"] = {"label": "Web store", "requires_fields": ["web_store_id"],
                                       "data_probe": [], "platforms": ["Web"]}
    caps_pr["platforms"]["Web"] = {"requires_any": ["web_store"]}
    caps_pr["products"][spare]["platforms"] = ["iOS", "Web"]
    caps_pr["analyses"] = {
        "aso": {"label": "ASO", "sources_any": ["asc"]},
        "store_presence": {"label": "Có mặt trên gian hàng", "basis": "declared",
                           "sources_declared_any": ["asc", "play_console", "web_store"]},
    }
    got_pr = cells(spare, ["JP"], ["iOS", "Web"], caps_pr, "store_presence")
    chk("basis=declared: khai rồi mà chưa có số vẫn ĐƯỢC dựng ảnh",
        any(c["market"] == "JP" and c["platform"] == "iOS" for c in got_pr["cells"]))
    chk("basis=declared KHÔNG nới cho gian hàng chưa khai định danh",
        not any(c["platform"] == "Web" for c in got_pr["cells"])
        and any(d["platform"] == "Web" and "chưa khai định danh" in d["why"]
                for d in got_pr["dropped"]))
    chk("cùng ô đó nhánh ĐỌC SỐ vẫn phải bị chặn (guardrail còn nguyên)",
        not cells(spare, ["JP"], ["iOS"], caps_pr, "aso")["cells"])

    # requires_any_fields: một trong các trường là đủ (Google Ads: customer_id HOẶC accounts).
    st_any = source_status(spare, "gads", {"label": "G", "requires_any_fields": ["__no_such_a__", "__no_such_b__"]})
    chk("requires_any_fields: không khai trường nào ⇒ chưa khai, nêu cả hai tên",
        st_any["status"] == ST_UNDECLARED and "hoặc" in "".join(st_any["missing_fields"]), st_any["status"])
    st_any = source_status(spare, "gads", {"label": "G", "requires_any_fields": ["__no_such_a__", "name"], "data_probe": []})
    chk("requires_any_fields: khai MỘT trường là qua cổng khai báo", st_any["status"] != ST_UNDECLARED, st_any["status"])

    caps2 = json.loads(json.dumps(caps))
    caps2["sources"]["asc"]["data_probe"] = None
    chk("đọc được ngày mới nhất từ tên file",
        _newest_date([Path("uqs_JP_ios_2026-07.csv"), Path("x_2025-03-04.csv")]) == "2026-07-01")
    chk("bỏ qua kỳ tương lai trong tên file", _newest_date([Path("plan_2099-01.csv")]) is None)

    # Sổ độ phủ: ca thử trên sổ GIẢ ghi ra thư mục tạm — không đụng dữ liệu thật.
    chk("cắt mẫu data_probe tại ký tự đại diện đầu tiên",
        _probe_root("Business Metrics/**/*.csv") == "Business Metrics"
        and _probe_root("UA/Paid Ads/asa_*.csv") == "UA/Paid Ads")
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "Fam").mkdir()
        book = {
            "_readme": "khoá chú thích, không phải tháng",
            "2026-06": {"month_end": "2026-06-30", "complete": True},
            "2026-07": {"month_end": "2026-07-31", "complete": True},
            "2026-08": {"month_end": "2026-08-31", "covered_to": "2026-08-15", "complete": False},
        }
        (root / "Fam" / COVERAGE_LEDGER).write_text(json.dumps(book), encoding="utf-8")
        got, note = _coverage_latest(root, ["Fam/**/*.csv"])
        chk("sổ độ phủ: lấy tháng TRỌN mới nhất, quy về cuối tháng", got == "2026-07-31", got)
        chk("sổ độ phủ: nói rõ đã bỏ tháng cụt", "2026-08" in note, note)
        chk("sổ độ phủ: bỏ qua khoá chú thích `_readme`", got is not None)
        chk("nguồn KHÔNG có sổ độ phủ thì lùi về tên file",
            _coverage_latest(root, ["Khac/**/*.csv"]) == (None, ""))
        (root / "Fam" / COVERAGE_LEDGER).write_text(
            json.dumps({"2026-08": {"complete": False}}), encoding="utf-8")
        got2, note2 = _coverage_latest(root, ["Fam/**/*.csv"])
        chk("sổ chỉ có tháng cụt → không bịa mốc, nói rõ lý do",
            got2 is None and "chưa có tháng nào trọn" in note2, note2)
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Bản đồ năng lực sản phẩm + cổng chặn ô không tồn tại")
    ap.add_argument("--product", "-P", help="mã sản phẩm (bỏ trống = sản phẩm đang focus)")
    ap.add_argument("--all", action="store_true", help="mọi sản phẩm đã khai")
    ap.add_argument("--json", action="store_true", help="máy đọc")
    ap.add_argument("--cells", action="store_true", help="in danh sách ô hợp lệ để fan-out")
    ap.add_argument("--markets", help="danh sách thị trường cách nhau bằng dấu phẩy | 'all'")
    ap.add_argument("--platforms", help="iOS,Android,Web | both | all")
    ap.add_argument("--for", dest="analysis",
                    help="loại phân tích khai trong config/product_capabilities.json → analyses "
                         "(aso/paid/growth/business/social = có SỐ thật; store_presence = chỉ cần ĐÃ KHAI "
                         "gian hàng, dành cho khâu dựng ảnh cửa hàng)")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return _selftest()

    caps = _caps()

    if args.cells:
        code = args.product or focus()
        mk = markets_for(code, caps) if (not args.markets or args.markets == "all") \
            else [x for x in args.markets.split(",") if x.strip()]
        if not args.platforms or args.platforms.lower() in ("all", "both"):
            pl = platforms_for(code, caps) if args.platforms != "both" else ["iOS", "Android"]
        else:
            pl = [x for x in args.platforms.split(",") if x.strip()]
        got = cells(code, mk, pl, caps, args.analysis)
        if args.json:
            print(json.dumps(got, ensure_ascii=False, indent=2))
        else:
            head = f" cho {args.analysis}" if args.analysis else ""
            print(f"[readiness] {code}:{head} {len(got['cells'])} ô hợp lệ")
            for c in got["cells"]:
                print(f"  OK   {c['market']} × {c['platform']}")
            for d in got["dropped"]:
                print(f"  LOẠI {d['market']} × {d['platform']} — {d['why']}")
        # Ô bị loại KHÔNG phải lỗi của lệnh; nó là kết quả. Chỉ báo lỗi khi không còn ô nào.
        return 0 if got["cells"] else 1

    codes = project_codes() if args.all else [args.product or focus()]
    out = [readiness(c, caps) for c in codes]
    if args.json:
        print(json.dumps(out if args.all else out[0], ensure_ascii=False, indent=2))
        return 0
    for rd in out:
        _print(rd)
        print("")
    active = set(market_codes())
    declared = set(market_codes(include_buckets=True, include_inactive=True))
    for rd in out:
        stray = [m for m in rd["markets"] if m.upper() not in declared]
        if stray:
            print(f"[readiness] LƯU Ý {rd['product']}: thị trường chưa khai trong config/markets.json: "
                  f"{', '.join(stray)} — khai trước khi phân tích, không thì mọi bảng theo thị trường sẽ bỏ qua nó.")
        # Mã đã khai nhưng chưa bật (tier candidate / active:false) vẫn sinh ô ở đây, nhưng
        # bộ kéo Power BI và các view mặc định chỉ tách mã core → số của nó nằm trong 'Other'.
        inactive = [m for m in rd["markets"] if m.upper() in declared and m.upper() not in active]
        if inactive:
            print(f"[readiness] LƯU Ý {rd['product']}: thị trường đã khai nhưng chưa bật: {', '.join(inactive)} — "
                  f"Business Metrics / Product Performance / cơ cấu gói gộp chúng vào 'Other'; "
                  f"số riêng chỉ có ở nguồn tách theo nước (GA4, cửa hàng, quảng cáo).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
