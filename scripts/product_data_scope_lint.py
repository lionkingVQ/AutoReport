#!/usr/bin/env python3
"""Cổng LÂY NHIỄM DỮ LIỆU — file trong `products/<MÃ>/` có phải của đúng sản phẩm đó không.

Vì sao có file này (11-14/09/2026): repo đã có cổng canh *mã nguồn* (`product_paths_lint.py`
bắt script gõ cứng đường dẫn) nhưng KHÔNG có cổng nào canh *kết quả ghi ra đĩa*. Hậu quả đo
được ngày 14/09/2026: 47 file CSV nằm trong cây của một sản phẩm nhưng chứa dòng của sản phẩm
khác — ví dụ `products/HKR/.../paid_ads_HKR_all_cleaned.csv` (phân tích paid ads  agnostic-ok: bằng chứng sự cố
của HKR đọc) có 374 dòng MA + 446 dòng TJ + 302 dòng MJ trên tổng 4.000; và  agnostic-ok: bằng chứng sự cố
`meta_creative_snapshot_MA_*.csv` nằm trong 8 thư mục sản phẩm khác nhau.  agnostic-ok: bằng chứng sự cố

Đây là lỗi KHÔNG AI THẤY BẰNG MẮT: file đúng tên, đúng chỗ, mở ra vẫn là CSV hợp lệ; chỉ có
số là của app khác. Luật KHÔNG MƯỢN trong CLAUDE.md nói rõ nhưng luật không tự chạy.

Hai phép kiểm:

  N1 — TÊN FILE mang mã sản phẩm khác chủ thư mục.
       `products/HJ/.../MA_busMetrics_MeTotals_2026.csv` = file của MA nằm trong nhà HJ.  agnostic-ok: bằng chứng sự cố
       Bắt được lớp lỗi "chạy vòng lặp nhiều sản phẩm nhưng thư mục ra bị chốt một lần".

  N2 — NỘI DUNG CSV có dòng thuộc sản phẩm khác.
       Dò cột tên campaign rồi hỏi bộ khớp DÙNG CHUNG (`scripts/campaign_project_match.py`)
       xem dòng đó thuộc sản phẩm nào. Bắt được lớp lỗi "script kéo cả tài khoản của công ty
       rồi đổ vào thư mục sản phẩm đang chạy mà quên lọc".

MỐC (`config/product_data_scope_baseline.json`): nợ đang có được ghi lại để không chặn cứng
cả repo ngay hôm nay. File VI PHẠM MỚI (không có trong mốc) = CHẶN. Mốc chỉ được co lại:
dọn xong một file thì chạy `--update-baseline` để chốt lại mức thấp hơn.

CLI:
    python scripts/product_data_scope_lint.py                 # bảng người đọc
    python scripts/product_data_scope_lint.py --json          # cho repo_consistency_guard
    python scripts/product_data_scope_lint.py --baseline      # exit 1 nếu có vi phạm MỚI
    python scripts/product_data_scope_lint.py --update-baseline
    python scripts/product_data_scope_lint.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from fnmatch import fnmatch
from pathlib import Path

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

BASELINE_REL = "config/product_data_scope_baseline.json"
# Bộ nhớ đệm cho phép kiểm NỘI DUNG: đọc hết CSV của mọi sản phẩm mất hơn một phút, mà cổng
# repo_consistency_guard chỉ chờ 60 giây rồi fail-open — cổng chạy quá giờ là cổng không tồn
# tại. Khoá theo (đường dẫn, mtime, kích thước) nên file đổi một byte là tự quét lại.
CACHE_REL = "config/.product_data_scope_cache.json"

# Cột có thể mang tên campaign, theo thứ tự ưu tiên. Giữ ở đây vì đây là HÌNH DẠNG DỮ LIỆU
# của các nguồn quảng cáo, không phải giá trị riêng của sản phẩm nào.
CAMPAIGN_COLUMNS = ("campaign_name", "campaignName", "campaign.name", "campaign")

# Định danh ứng dụng mà campaign QUẢNG CÁO, do CHÍNH NỀN TẢNG giữ (Google:
# `campaign.app_campaign_setting.app_id`). Đây là bằng chứng MẠNH HƠN tên campaign: tên do
# người đặt nên sai được, còn app_id thì khớp 1-1 với `play_package`/`asc_app_id` khai trong
# `config/projects.json`. Đo 27/09/2026 trên toàn cây products/: 240 file có cột chủ sở hữu,
# KHÔNG file nào có app_id mâu thuẫn với cột đó — nên ưu tiên app_id không làm lệch file nào
# đang đúng, mà gỡ oan cho lớp campaign đặt tên nhầm mã.
# `app_id` = Google Ads · `adamId`/`adam_id` = Apple Search Ads (mã app Apple của campaign).
APP_ID_COLUMNS = ("app_id", "adamId", "adam_id", "app_adam_id")

# Thư mục bỏ qua: bản lưu trữ của chính chủ + thư mục tạm.
SKIP_DIR_PARTS = {"_archive_meta", "_scratch", "scratchpad", "__pycache__", ".git"}

# KHÔNG cắt ngang file. Trần 4.000 dòng (bản 14/09/2026) là một vùng mù thật: lây nhiễm nằm ở
# dòng 4.001 trở đi thì cổng in XANH. Chi phí gỡ trần đo được: quét nguội toàn bộ CSV của 17
# sản phẩm hết ~20 giây, và bộ nhớ đệm khoá theo (mtime, kích thước) nên lượt sau gần như 0.
MAX_ROWS_SCANNED = None


def load_codes() -> list[str]:
    data = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    return [str(c).upper() for c in (data.get("projects") or {})]


def load_account_level_globs() -> list[str]:
    """Mẫu đường dẫn của bản pull cấp TÀI KHOẢN — khai trong `config/data_scopes.json`.

    Một tài khoản quảng cáo chạy cho nhiều app, nên file cấp tài khoản chứa campaign của
    nhiều sản phẩm là ĐÚNG THIẾT KẾ: `ua_weekly/build_paid.py:load_asa` cố ý ưu tiên nó rồi
    gán từng dòng về sản phẩm bằng mã app. Gọi nó là "lây nhiễm" thì cổng vừa sai, vừa dạy
    người đọc bỏ qua cảnh báo thật.
    """
    try:
        data = json.loads((ROOT / "config" / "data_scopes.json").read_text(encoding="utf-8-sig"))
    except Exception:
        return []
    return [str(g) for g in (data.get("account_level_pulls") or [])]


def load_app_owner() -> dict[str, str]:
    """{định danh ứng dụng -> mã sản phẩm} đọc từ khai báo, không gõ cứng mã nào."""
    data = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    out: dict[str, str] = {}
    for code, conf in (data.get("projects") or {}).items():
        if not isinstance(conf, dict):
            continue
        for field in ("play_package", "asc_app_id", "asa_adam_id"):
            value = str(conf.get(field) or "").strip()
            if value:
                out[value] = str(code).upper()
    return out


def codes_in_filename(name: str, codes: list[str]) -> list[str]:
    """Mã sản phẩm xuất hiện như một TOKEN trong tên file (giữa hai dấu phân cách).

    So KHỚP ĐÚNG CHỮ HOA: mã sản phẩm luôn viết hoa trong tên file thật (`QA_busMetrics_...`,
    `paid_ads_QZZ_all_cleaned`). So không phân biệt hoa/thường thì từ thường như "Me" trong
    "Better Me" bị đọc thành mã sản phẩm ME — dương tính giả đã chặn commit ngày 10/11/2026.
    """
    stem = name.rsplit(".", 1)[0]
    tokens = {t for t in re.split(r"[_\-. ]+", stem) if t}
    return [c for c in codes if c in tokens]


def scan_filenames(codes: list[str]) -> list[dict]:
    out = []
    products = ROOT / "products"
    if not products.is_dir():
        return out
    for pdir in sorted(products.iterdir()):
        if not pdir.is_dir():
            continue
        owner = pdir.name.upper()
        for path in sorted(pdir.rglob("*")):
            # xét thư mục bỏ qua TRƯỚC khi stat: file hỏng / không đọc được trong thư mục nháp (scratchpad, đã gitignore)
            # không được làm cả lượt quét ném lỗi — kết quả không đổi vì các thư mục này vốn không bao giờ được báo
            if SKIP_DIR_PARTS & set(path.parts) or not path.is_file():
                continue
            foreign = [c for c in codes_in_filename(path.name, codes) if c != owner]
            if foreign:
                out.append({
                    "check": "N1",
                    "owner": owner,
                    "foreign": foreign,
                    "file": path.relative_to(ROOT).as_posix(),
                    "detail": f"tên file mang mã {', '.join(foreign)} nhưng nằm trong nhà {owner}",
                })
    return out


def _load_cache() -> dict:
    try:
        return json.loads((ROOT / CACHE_REL).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


def _save_cache(cache: dict) -> None:
    try:
        (ROOT / CACHE_REL).write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass  # fail-open: mất cache chỉ làm chậm, không làm sai


def _read_one(path: Path):
    """Đọc MỘT CSV, trả (đếm tên campaign, {tên campaign -> mã suy từ khai báo app}).

    `csv.reader` + chỉ số cột, KHÔNG dùng DictReader: DictReader dựng một dict cho MỖI dòng,
    đo trên 800 MB dữ liệu quảng cáo là 183 giây so với 12 giây. Cổng chạy quá giờ hook là
    cổng không tồn tại, nên tốc độ ở đây là điều kiện để phép kiểm quét TRỌN file thay vì
    cắt ngang giữa chừng.
    """
    app_owner = load_app_owner()
    with open(path, encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        fields = next(reader, [])
        ci = next((fields.index(c) for c in CAMPAIGN_COLUMNS if c in fields), -1)
        ai = next((fields.index(c) for c in APP_ID_COLUMNS if c in fields), -1)
        if ci < 0 and ai < 0:
            return None, None
        width = max(ci, ai)
        names: dict[str, int] = {}
        declared: dict[str, str] = {}
        for index, row in enumerate(reader):
            if MAX_ROWS_SCANNED is not None and index >= MAX_ROWS_SCANNED:
                break
            if len(row) <= width:
                continue
            name = row[ci] if ci >= 0 else ""
            names[name] = names.get(name, 0) + 1
            if ai >= 0:
                code = app_owner.get(row[ai].strip(), "")
                if code:
                    # Nền tảng đã KHAI dòng này quảng cáo ứng dụng nào. Một tên campaign
                    # khai hai app khác nhau = không phân định được, để "?" cho vòng sau bỏ.
                    prev = declared.get(name)
                    declared[name] = code if prev in (None, code) else "?"
    return names, declared


def _name_owner(name, declared, declared_all, resolve, memo) -> str:
    """Mã sản phẩm của một TÊN campaign; tên rỗng = không biết ("?"), không bao giờ có chủ.

    Dòng không có tên campaign (lịch sử thay đổi cấp TÀI KHOẢN, dòng tổng…) không thuộc app
    nào. Đo 29/10/2026: một file của sản phẩm khác có dòng tên rỗng kèm app_id nên bảng
    `declared_all[""]` nhận mã của MỘT sản phẩm — rồi MỌI dòng tên rỗng ở file khác bị tính là
    của sản phẩm đó, và cổng chặn commit ba file change_history của ba sản phẩm cùng nhóm vì
    "4 dòng thuộc sản phẩm khác", trong khi 4 dòng đó chỉ là thay đổi cấp tài khoản không mang
    tên campaign.
    """
    if not name:
        return "?"
    code = declared.get(name) or declared_all.get(name) or ""
    if not code:
        code = memo.get(name)
        if code is None:
            code = resolve(name) or ""
            memo[name] = code
    return (code or "?").upper()


def _gitignored_csvs(products: Path) -> set[str]:
    """CSV bị .gitignore chặn (dữ liệu chạy máy chỉ có ở máy đó, vd ảnh chụp cài đặt của autopilot).

    Loại khỏi CẢ hai vai — file bị soi và nguồn khai báo chủ app — để kết quả cổng không đổi theo
    máy: một file local không lên git không được làm đỏ (hay xanh) một file đã commit. Đo 07/11/2026:
    ảnh chụp `campaign_settings` (gitignore) khai một tên campaign cho sản phẩm A trong khi sổ loop
    của sản phẩm B có campaign TRÙNG TÊN nhưng khác campaign_id → báo lây nhiễm giả.
    Lỗi git (không có repo, quá giờ) → tập rỗng, quét như cũ."""
    import subprocess  # noqa: PLC0415
    files = [p.relative_to(ROOT).as_posix() for p in products.rglob("*.csv")]
    if not files:
        return set()
    try:
        # -z + bytes: chế độ text trên Windows đổi \n thành \r\n → git đọc sai đường dẫn
        r = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "-z", "--stdin"],
                           input="\0".join(files).encode("utf-8"), capture_output=True, timeout=60)
    except Exception:  # noqa: BLE001
        return set()
    if r.returncode not in (0, 1):
        return set()
    return {p for p in r.stdout.decode("utf-8", "replace").split("\0") if p}


def scan_contents(codes: list[str]) -> list[dict]:
    """Quét nội dung CSV trong cây products/, hai vòng.

    Vòng 1 đọc file (hoặc lấy lại từ bộ nhớ đệm) và gom hai thứ: đếm theo TÊN campaign, và
    chủ sở hữu mà NỀN TẢNG khai qua `app_id`/`adamId`. Vòng 2 mới kết luận, theo đúng thứ tự
    bằng chứng: (1) khai báo app ngay trong file; (2) khai báo app của CÙNG TÊN CAMPAIGN tìm
    thấy ở file khác — file dẫn xuất (`Cleaned/`) thường rụng mất cột app, nên tri thức phải
    chảy được từ file thô sang; (3) cuối cùng mới đoán theo tên.

    Vì sao thứ tự đó: tên campaign là nhãn NGƯỜI đặt nên sai được. Đo 28/09/2026: campaign
    `TW_MTK_Chintq_MAX` mang nhãn MTK (bí danh của một sản phẩm) nhưng Apple khai nó quảng
    cáo app của sản phẩm khác — 125/126 campaign cùng nhãn thì khai đúng, một cái đặt nhầm.
    Đoán theo tên sẽ báo động giả và đẩy người dọn đi xoá dữ liệu THẬT.
    """
    from campaign_project_match import resolve_project  # noqa: PLC0415

    cache = _load_cache()
    fresh: dict = {}
    seen: list[tuple[str, str, dict]] = []
    declared_all: dict[str, str] = {}
    products = ROOT / "products"
    if not products.is_dir():
        return []

    ignored = _gitignored_csvs(products)
    for pdir in sorted(products.iterdir()):
        if not pdir.is_dir():
            continue
        owner = pdir.name.upper()
        for path in sorted(pdir.rglob("*.csv")):
            if SKIP_DIR_PARTS & set(path.parts):
                continue
            if path.relative_to(ROOT).as_posix() in ignored:
                continue
            rel = path.relative_to(ROOT).as_posix()
            try:
                stat = path.stat()
                key = f"{stat.st_mtime_ns}:{stat.st_size}"
            except OSError:
                continue
            hit = cache.get(rel)
            if isinstance(hit, dict) and hit.get("key") == key and "names" in hit:
                names, declared = hit["names"], hit.get("declared") or {}
            else:
                try:
                    names, declared = _read_one(path)
                except Exception:
                    continue  # fail-open: file hỏng là việc của cổng khác
                if names is None:
                    fresh[rel] = {"key": key, "names": None}
                    continue
            fresh[rel] = {"key": key, "names": names, "declared": declared}
            if names is None:
                continue
            for name, code in (declared or {}).items():
                if not name:
                    continue  # tên rỗng không có chủ — xem _name_owner
                prev = declared_all.get(name)
                declared_all[name] = code if prev in (None, code) else "?"
            seen.append((rel, owner, {"names": names, "declared": declared or {}}))

    _save_cache(fresh)

    account_globs = load_account_level_globs()
    out = []
    memo: dict[str, str] = {}
    for rel, owner, data in seen:
        tally: dict[str, int] = {}
        for name, count in data["names"].items():
            code = _name_owner(name, data["declared"], declared_all, resolve_project, memo)
            tally[code] = tally.get(code, 0) + count
        foreign = {k: v for k, v in tally.items() if k not in ("?", owner)}
        if not foreign:
            continue
        worst = sorted(foreign.items(), key=lambda kv: -kv[1])
        if any(fnmatch(rel, g) for g in account_globs):
            continue  # bản pull cấp tài khoản — đã khai trong config/data_scopes.json
        out.append({
            "check": "N2",
            "owner": owner,
            "foreign": [k for k, _ in worst],
            "file": rel,
            "detail": ("%d/%d dòng thuộc sản phẩm khác (%s)"
                       % (sum(foreign.values()), sum(tally.values()),
                          ", ".join(f"{k}={v}" for k, v in worst[:4]))),
        })
    return out


def collect() -> list[dict]:
    codes = load_codes()
    return scan_filenames(codes) + scan_contents(codes)


def load_baseline() -> dict:
    try:
        return json.loads((ROOT / BASELINE_REL).read_text(encoding="utf-8-sig"))
    except Exception:
        return {}


def known_set(baseline: dict) -> set[tuple[str, str]]:
    return {(str(r.get("check")), str(r.get("file"))) for r in (baseline.get("known") or [])}


def split_new_old(rows: list[dict], baseline: dict):
    known = known_set(baseline)
    new = [r for r in rows if (r["check"], r["file"]) not in known]
    old = [r for r in rows if (r["check"], r["file"]) in known]
    return new, old


def write_baseline(rows: list[dict]) -> None:
    payload = {
        "_doc": ("Nợ LÂY NHIỄM DỮ LIỆU đã biết tại thời điểm chốt mốc — file nằm trong cây của "
                 "một sản phẩm nhưng mang tên hoặc chứa dòng của sản phẩm khác. "
                 "scripts/product_data_scope_lint.py CHẶN mọi vi phạm KHÔNG có trong danh sách này. "
                 "Dọn xong một file thì chạy `--update-baseline` để chốt lại mức thấp hơn; "
                 "mốc chỉ được co lại, không được phình ra."),
        "_sinh_boi": "python scripts/product_data_scope_lint.py --update-baseline",
        "count": len(rows),
        "known": [{"check": r["check"], "file": r["file"], "owner": r["owner"],
                   "foreign": r["foreign"], "detail": r["detail"]} for r in rows],
    }
    (ROOT / BASELINE_REL).write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def selftest() -> int:
    bad = 0
    # Mã GIẢ, cố ý: ca thử đo LUẬT TÁCH TOKEN, không đo danh sách sản phẩm thật. Dùng mã thật
    # ở đây vừa làm cổng agnostic báo động, vừa làm ca thử gãy mỗi lần danh mục đổi.
    codes = ["QA", "QZZ", "7Q", "QB"]

    def check(label, ok, detail=""):
        nonlocal bad
        if not ok:
            bad += 1
            print(f"  FAIL  {label}{(' — ' + detail) if detail else ''}")

    got = codes_in_filename("QA_busMetrics_MeTotals_2026.csv", codes)
    check("bắt mã ở đầu tên file", got == ["QA"], f"ra {got}")
    got = codes_in_filename("creative_snapshot_QA_2026-04-01_2026-09-14.csv", codes)
    check("bắt mã ở giữa tên file", got == ["QA"], f"ra {got}")
    got = codes_in_filename("paid_ads_QZZ_all_cleaned.csv", codes)
    check("bắt mã nhiều ký tự", got == ["QZZ"], f"ra {got}")
    got = codes_in_filename("asa_api_keywords_2026-09.csv", codes)
    check("tên không mang mã thì không báo", got == [], f"ra {got}")
    got = codes_in_filename("ads_campaign_daily_9999999999_TW_2025.csv", codes)
    check("mã thị trường KHÔNG bị nhầm thành mã sản phẩm", got == [], f"ra {got}")
    got = codes_in_filename("busmetrics_7Q_2026.csv", codes)
    check("mã mở đầu bằng chữ số", got == ["7Q"], f"ra {got}")
    got = codes_in_filename("QABC_report.csv", codes)
    check("không cắt giữa từ (QABC không phải QA)", got == [], f"ra {got}")
    got = codes_in_filename("Campaign_Better_Qa_2026.csv", codes)
    check("từ thường trùng chữ với mã (Qa) không bị đọc thành mã QA", got == [], f"ra {got}")

    # Tên campaign rỗng không có chủ, dù bảng khai báo chung có lỡ chứa khoá "".
    got = _name_owner("", {}, {"": "QA"}, lambda n: "QB", {})
    check("tên campaign rỗng không bị gán chủ", got == "?", f"ra {got}")
    got = _name_owner("x", {"x": "qz"}, {}, lambda n: "QB", {})
    check("khai báo app thắng đoán theo tên", got == "QZ", f"ra {got}")
    got = _name_owner("y", {}, {}, lambda n: "qb", {})
    check("không khai báo thì lùi về đoán theo tên", got == "QB", f"ra {got}")

    rows = collect()
    check("quét được cây products/", isinstance(rows, list))
    new, old = split_new_old(rows, load_baseline())
    check("tách được mới/cũ theo mốc", isinstance(new, list) and isinstance(old, list))

    print(f"[product-data-scope] selftest: {'PASS' if not bad else str(bad) + ' FAIL'}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Cổng lây nhiễm dữ liệu giữa các sản phẩm")
    ap.add_argument("--json", action="store_true", help="in JSON cho cổng khác đọc")
    ap.add_argument("--baseline", action="store_true", help="exit 1 nếu có vi phạm MỚI so với mốc")
    ap.add_argument("--update-baseline", action="store_true", help="chốt lại mốc bằng hiện trạng")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return selftest()

    rows = collect()
    if args.update_baseline:
        write_baseline(rows)
        print(f"[product-data-scope] Đã chốt mốc: {len(rows)} file còn nợ → {BASELINE_REL}")
        return 0

    new, old = split_new_old(rows, load_baseline())

    if args.json:
        print(json.dumps({"new": new, "known": old}, ensure_ascii=False))
        return 1 if new else 0

    if not rows:
        print("[product-data-scope] OK — không file nào trong cây sản phẩm mang dữ liệu của sản phẩm khác.")
        return 0

    if new:
        print(f"[product-data-scope] {len(new)} VI PHẠM MỚI (chặn):")
        for r in new:
            print(f"  [{r['check']}] {r['file']}")
            print(f"        {r['detail']}")
    if old:
        print(f"\n[product-data-scope] {len(old)} file nợ cũ đã ghi trong mốc (không chặn):")
        for r in old[:12]:
            print(f"  [{r['check']}] {r['file']} — {r['detail']}")
        if len(old) > 12:
            print(f"  … còn {len(old) - 12} file nữa, xem {BASELINE_REL}")

    # Vi phạm MỚI là vi phạm mới, bất kể có truyền `--baseline` hay không: chữ "(chặn)" đã
    # in ra màn hình mà mã thoát vẫn 0 thì mọi cách chạy thường ngày — kể cả trong script,
    # kể cả trong CI — đều đọc thành "xanh". `--baseline` chỉ là cờ tương thích ngược.
    return 1 if new else 0


if __name__ == "__main__":
    raise SystemExit(main())
