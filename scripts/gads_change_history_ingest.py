#!/usr/bin/env python3
"""Tách file "Báo cáo lịch sử thay đổi" (xuất tay từ giao diện Google Ads, tiếng Việt) theo sản phẩm.

Vì sao có script này: giao diện Google Ads chỉ xuất được lịch sử thay đổi THEO TỪNG TÀI KHOẢN, mà một
tài khoản chạy nhiều app (tên tài khoản không mang mã sản phẩm). File xuất KHÔNG có cột
tài khoản hay app — chỉ có: Ngày & giờ · Người dùng · Chiến dịch · Nhóm quảng cáo · Thay đổi.
Script gán từng dòng về sản phẩm theo thang bằng chứng (mạnh → yếu), ghi cột `map_basis` để người
dùng sau lọc được theo độ tin:

  raw_app_id        tên chiến dịch nằm trong dữ liệu Google Ads đã kéo `--by-app` (gán theo app_id của Google)
  rename_chain      chiến dịch đã đổi tên (lịch sử ghi "từ A thành B") và một trong các tên nằm trong dữ liệu đã kéo
  text_budget_ref   dòng cấp tài khoản (cột Chiến dịch trống) nhưng nội dung nêu tên chiến dịch (ngân sách)
  name_code         mã sản phẩm ở ô thứ hai của tên chiến dịch (`VN_<MÃ>_...`) — đã kiểm chéo với tập raw_app_id,
                    tỉ lệ khớp in ra mỗi lần chạy
  account_single_product  dòng cấp tài khoản của tài khoản chỉ chạy đúng một sản phẩm
  account_level / unmapped / multi-product / other-apps   KHÔNG gán được cho một sản phẩm → Portfolio

Đường ra (đúng quy ước file Google Ads của repo, phần tên giữ tài khoản + mã sản phẩm):
  products/<MÃ>/Raw Data/UA/Paid Ads/Google Ads/google_ads_ui_change_history_<tài khoản>_<MÃ>_<từ>_<đến>.csv
  Portfolio/Raw Data/UA/Paid Ads/Google Ads/google_ads_ui_change_history_<tài khoản>_<nhóm>_<từ>_<đến>.csv
KHÁC `google_ads_change_history_*` (do `google_ads_pull.py --preset change_history` kéo qua API, chỉ 30 ngày, lược đồ
có old_tcpa/new_tcpa): họ file `google_ads_ui_change_history_*` này là bản xuất giao diện, dài tới 2 năm, nội dung
thay đổi là CHỮ tiếng Việt — hai họ khác lược đồ nên khác tiền tố để `ua_weekly/ops_paid.py` (glob họ API) không đọc nhầm.
Giá trị 5 cột gốc giữ NGUYÊN VĂN; chỉ thêm cột nguồn gốc ở cuối. Nguồn không bị sửa / xoá.
Chạy lại cho cùng đầu vào + cùng dữ liệu raw → ra đúng cùng kết quả (idempotent).

  python scripts/gads_change_history_ingest.py --src "<file1.csv>" "<file2.csv>" ... [--dry-run]
"""
import argparse
import collections
import csv
import json
import os
import re
import sys
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import registry as reg  # noqa: E402  (registry sản phẩm của scripts/, không phải scripts/loops)
from product import portfolio_dir, raw_dir  # noqa: E402

ROOT = HERE.parent
csv.field_size_limit(10 ** 9)

SRC_COLS = ["Ngày & giờ", "Người dùng", "Chiến dịch", "Nhóm quảng cáo", "Thay đổi"]
EXTRA_COLS = ["event_ts", "gads_account", "product", "map_basis", "src_file", "src_row"]
PORTFOLIO = "PORTFOLIO"
STAMP_RE = re.compile(r"^(\d{1,2}):(\d{2}):(\d{2}) (\d{1,2}) thg (\d{1,2}), (\d{4})$")
RENAME_RE = re.compile(r'tên Chiến dịch từ "([^"\n]*)" thành "([^"\n]*)"')
# Dòng cấp tài khoản của ngân sách (cột Chiến dịch trống). Tên ngân sách mặc định trùng tên chiến dịch.
# PRIMARY = "<tên>: ...ngân sách" (tên chiến dịch được nêu thẳng); SECONDARY = nhãn ngân sách ("Ngân sách X được tạo"),
# có thể là nhãn tự sinh kiểu "App promotion-App-626" nên chỉ dùng khi không có PRIMARY.
REF_PRIMARY = [
    re.compile(r"^\s*(.+?): Đã (?:thay đổi|tăng|giảm|cập nhật)[^\n]*?ngân sách", re.M),
    re.compile(r"^\s*(.+?): Số tiền ngân sách (?:mới là|hiện là)", re.M),
    re.compile(r"^\s*(.+?): Kỳ ngân sách là", re.M),
]
REF_SECONDARY = [
    re.compile(r"^\s*Ngân sách (.+?) được tạo\s*$", re.M),
    re.compile(r"Ngân sách được đặt thành (.+?)\s*$", re.M),
    re.compile(r'Tên ngân sách đã thay đổi từ "[^"\n]*" thành "([^"\n]*)"'),
]
PKG_RE = re.compile(r"^[A-Za-z0-9]+(?:\.[A-Za-z0-9_]+){2,}$")
INVOICE_RE = re.compile(r"Hóa đơn tài khoản (\d{4})")


def ts_iso(s: str) -> str:
    m = STAMP_RE.match(s.strip())
    if not m:
        return ""
    h, mi, se, d, mo, y = (int(x) for x in m.groups())
    return f"{y:04d}-{mo:02d}-{d:02d} {h:02d}:{mi:02d}:{se:02d}"


# ----------------------------------------------------------------- chỉ mục tên chiến dịch đã xác thực
def build_verified_index():
    """{tên chiến dịch: {sản phẩm|PORTFOLIO: {tài khoản}}} từ dữ liệu Google Ads đã kéo gán theo app_id."""
    idx = collections.defaultdict(lambda: collections.defaultdict(set))
    dirs = []
    for code in sorted(reg.project_codes()):
        base = raw_dir("UA", "Paid Ads", code=code)
        if base.is_dir():
            dirs.append((code, base))
    pf = portfolio_dir("Raw Data", "UA", "Paid Ads", "Google Ads")
    if pf.is_dir():
        dirs.append((PORTFOLIO, pf))
    n_files = 0
    for owner, base in dirs:
        for root, _, files in os.walk(base):
            low = root.lower().replace("\\", "/")
            if "google" not in low and "_archive_gg" not in low:
                continue
            for f in files:
                # Tránh tự đọc lại chính file lịch sử thay đổi (vòng tròn).
                if not f.endswith(".csv") or "change_history" in f:
                    continue
                m = re.search(r"_(\d{10})_", f)
                acct = m.group(1) if m else "?"
                try:
                    with open(Path(root) / f, encoding="utf-8-sig", newline="") as fh:
                        r = csv.reader(fh)
                        h = next(r)
                        col = next((h.index(c) for c in ("campaign.name", "Campaign", "campaign_name") if c in h), None)
                        if col is None:
                            continue
                        n_files += 1
                        for row in r:
                            if len(row) > col and row[col]:
                                idx[row[col]][owner].add(acct)
                except (StopIteration, OSError, UnicodeDecodeError):
                    continue
    return idx, n_files


class Resolver:
    def __init__(self, idx, codes, aliases, packages=None):
        self.idx = idx
        self.codes = codes                      # {MÃ.upper(): MÃ}
        self.aliases = aliases                  # {token.upper(): MÃ}
        self.packages = packages or {}          # {tên gói app (thường): MÃ}
        self.parent = {}                        # union-find tên cũ/mới theo tài khoản
        self.cache = {}

    # ---- tên đổi qua lại
    def _find(self, k):
        self.parent.setdefault(k, k)
        while self.parent[k] != k:
            self.parent[k] = self.parent[self.parent[k]]
            k = self.parent[k]
        return k

    def add_rename(self, acct, a, b):
        ra, rb = self._find((acct, a)), self._find((acct, b))
        if ra != rb:
            self.parent[ra] = rb

    def component(self, acct, name):
        root = self._find((acct, name))
        return [k[1] for k in list(self.parent) if k[0] == acct and self._find(k) == root] or [name]

    # ---- gán trực tiếp từ dữ liệu raw
    def verified(self, acct, name):
        """Trả (đích, ambiguous). Đích = mã sản phẩm hoặc PORTFOLIO; None nếu tên không có trong raw."""
        c = self.idx.get(name)
        if not c:
            return None, False
        cands = {p: a for p, a in c.items()}
        regs = [p for p in cands if p != PORTFOLIO]
        if regs:                                 # cùng tên vừa ở sản phẩm vừa ở Portfolio (AA thời chưa khai) → sản phẩm thắng
            cands = {p: cands[p] for p in regs}
        if len(cands) == 1:
            return next(iter(cands)), False
        same_acct = [p for p, a in cands.items() if acct in a]
        if len(same_acct) == 1:
            return same_acct[0], False
        return None, True

    def code_of(self, name):
        """Đọc mã sản phẩm từ chính tên chiến dịch. Trả (đích, cơ sở) hoặc (None, None)."""
        parts = name.split("_")
        # (a) tên gói app ngay trong tên (dạng `<thị trường>_<gói app>_...`) — định danh app, mạnh hơn mã viết tắt
        for tok in parts[:3]:
            if PKG_RE.match(tok.strip()):
                pk = tok.strip().lower()
                return (self.packages.get(pk) or PORTFOLIO), "name_package"
        if len(parts) < 2:
            return None, None
        raw = parts[1].strip()
        tok = raw.upper()
        if not re.fullmatch(r"[0-9A-Z]{2,4}", tok):
            return None, None
        known = self.codes.get(tok) or self.aliases.get(tok)
        if known:                                 # `BE_HJ` (2 ô) vẫn được nếu là mã đã khai
            return known, "name_code"
        if len(parts) < 3 or raw != tok:          # mã ngoài danh mục chỉ tin khi viết HOA và đủ khuôn `<TT>_<MÃ>_...`
            return None, None
        return PORTFOLIO, "name_code"             # mã ngoài danh mục đã khai ⇒ app ngoài danh mục (BK, AL, ME, HW...)

    def resolve(self, acct, name):
        """(đích, cơ sở). đích None ⇒ chưa gán được."""
        key = (acct, name)
        if key in self.cache:
            return self.cache[key]
        out = self._resolve(acct, name)
        self.cache[key] = out
        return out

    def _resolve(self, acct, name):
        d, amb = self.verified(acct, name)
        if d:
            return d, "raw_app_id"
        if amb:
            return None, "ambiguous"
        members = self.component(acct, name)
        found = set()
        for m in members:
            if m == name:
                continue
            dm, _ = self.verified(acct, m)
            if dm:
                found.add(dm)
        regs = {x for x in found if x != PORTFOLIO}
        if len(regs) == 1:
            return next(iter(regs)), "rename_chain"
        if len(found) == 1:
            return next(iter(found)), "rename_chain"
        if len(found) > 1:
            return None, "ambiguous"
        d, how = self.code_of(name)
        if d:
            return d, how
        return None, "unmapped"


def load_source(path: Path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.reader(fh))
    if len(rows) < 4 or rows[2] != SRC_COLS:
        raise SystemExit(f"{path.name}: không đúng khuôn 'Báo cáo lịch sử thay đổi' (cần hàng tiêu đề {SRC_COLS}).")
    bad = [i for i, r in enumerate(rows[3:], 4) if len(r) != 5]
    if bad:
        raise SystemExit(f"{path.name}: {len(bad)} dòng không đủ 5 cột (dòng {bad[:5]}).")
    return rows[0][0], rows[1][0], rows[3:]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", nargs="+", required=True, help="các file CSV 'Báo cáo lịch sử thay đổi'")
    ap.add_argument("--dry-run", action="store_true", help="chỉ in báo cáo, không ghi file")
    ap.add_argument("--report", default=None, help="đường dẫn ghi báo cáo JSON (mặc định: cạnh các file Portfolio)")
    args = ap.parse_args()

    projects = reg._load("projects.json")["projects"]
    codes = {c.upper(): c for c in projects}
    aliases = {}
    for c, meta in projects.items():
        for s in meta.get("campaign_name_substrings") or []:
            s = str(s).strip()
            if re.fullmatch(r"[0-9A-Za-z]{2,4}", s) and s.upper() not in codes:
                aliases[s.upper()] = c

    packages = {str(meta.get("play_package")).strip().lower(): c for c, meta in projects.items() if meta.get("play_package")}
    idx, n_idx_files = build_verified_index()
    R = Resolver(idx, codes, aliases, packages)
    print(f"Chỉ mục xác thực: {len(idx)} tên chiến dịch từ {n_idx_files} file Google Ads đã kéo (gán theo app_id).")

    # Kiểm chéo quy tắc mã-trong-tên với tập đã xác thực: nó đoán đúng bao nhiêu?
    agree = collections.Counter()
    for n in idx:
        d, _ = R.verified("?", n)
        if not d:
            continue
        p, _how = R.code_of(n)
        if p is None:
            agree["không đọc được mã"] += 1
        elif p == d:
            agree["khớp"] += 1
        else:
            agree["lệch"] += 1
    tot = sum(agree.values())
    name_code_validation = {"mẫu": tot, **dict(agree),
                            "tỉ lệ khớp (%)": round(100 * agree["khớp"] / max(1, tot - agree["không đọc được mã"]), 2)}
    print(f"Kiểm chéo mã-trong-tên vs app_id: {name_code_validation}")

    # ---- đọc nguồn
    srcs = []
    for i, p in enumerate(args.src, 1):
        p = Path(p)
        title, rng, rows = load_source(p)
        srcs.append({"no": i, "path": p, "title": title, "range": rng, "rows": rows})
        print(f"  nguồn {i}: {p.name} — {len(rows)} dòng — {rng}")

    # ---- tài khoản của từng file: số hoá đơn 4 số cuối + độ trùng tên chiến dịch với từng tài khoản
    acct_names = collections.defaultdict(set)
    for n, c in idx.items():
        for owner, accts in c.items():
            for a in accts:
                if a != "?":
                    acct_names[a].add(n)
    for s in srcs:
        names = {r[2] for r in s["rows"] if r[2]}
        overlap = {a: len(names & ns) for a, ns in acct_names.items()}
        inv = collections.Counter(m.group(1) for r in s["rows"] for m in [INVOICE_RE.search(r[4])] if m)
        best = max(overlap, key=overlap.get) if overlap else None
        s["overlap"] = overlap
        s["invoice_tail"] = dict(inv)
        tails = [t for t in inv]
        by_tail = [a for a in acct_names if tails and a.endswith(tails[0])]
        s["account"] = best if best and overlap[best] > 0 else (by_tail[0] if by_tail else None)
        ok_inv = (not tails) or (s["account"] and s["account"].endswith(tails[0]))
        print(f"  nguồn {s['no']} → tài khoản {s['account']} (trùng tên: {dict(sorted(overlap.items(), key=lambda x:-x[1])[:3])}; "
              f"số hoá đơn {s['invoice_tail'] or '—'} {'khớp' if ok_inv else '⚠ LỆCH'})")
        if not s["account"] or not ok_inv:
            raise SystemExit(f"Nguồn {s['no']}: không xác định chắc chắn tài khoản — dừng, không đoán.")

    # ---- chuỗi đổi tên chiến dịch (theo tài khoản)
    for s in srcs:
        for r in s["rows"]:
            for m in RENAME_RE.finditer(r[4]):
                if m.group(1) and m.group(2):
                    R.add_rename(s["account"], m.group(1), m.group(2))

    # ---- khử trùng giữa các file (cùng tài khoản): giữ số lần xuất hiện lớn nhất trong MỘT file
    per_acct = collections.defaultdict(list)
    for s in srcs:
        per_acct[s["account"]].append(s)
    kept, dropped = [], collections.Counter()

    def dedup_key(r):
        # Google xuất các dòng chi tiết của MỘT thay đổi theo thứ tự không cố định giữa các lần xuất,
        # nên so theo TẬP dòng chi tiết (đã bỏ khoảng trắng đầu/cuối), không theo chuỗi nguyên văn.
        lines = tuple(sorted(l.strip() for l in r[4].split("\n") if l.strip()))
        return (r[0], r[1], r[2], r[3], lines)

    for a, group in per_acct.items():
        seen_max = {}
        mult = [collections.Counter(dedup_key(r) for r in s["rows"]) for s in group]
        for key in {k for m in mult for k in m}:
            seen_max[key] = max(m.get(key, 0) for m in mult)
        used = collections.Counter()
        for s in group:
            for i, r in enumerate(s["rows"], 1):
                k = dedup_key(r)
                if used[k] < seen_max[k]:
                    used[k] += 1
                    kept.append((a, s["no"], i, r))
                else:
                    dropped[(s["no"], a)] += 1
    # Đối chiếu: mỗi file nguồn = giữ + trùng
    recon = {}
    for s in srcs:
        n_keep = sum(1 for a, no, i, r in kept if no == s["no"])
        recon[s["no"]] = {"file": s["path"].name, "account": s["account"], "rows": len(s["rows"]),
                          "kept": n_keep, "duplicate_dropped": dropped[(s["no"], s["account"])]}
        assert n_keep + dropped[(s["no"], s["account"])] == len(s["rows"]), "lệch số dòng khi khử trùng"

    # ---- tài khoản chỉ chạy một sản phẩm? (suy từ CHÍNH các chiến dịch trong lịch sử, không từ dữ liệu raw
    # vì raw có thể chưa phủ hết app của tài khoản — tài khoản chạy 4 app mà raw mới có dữ liệu của 1)
    acct_dests = collections.defaultdict(set)
    for a, no, i, r in kept:
        if r[2]:
            d, _b = R.resolve(a, r[2])
            acct_dests[a].add(d or "?")
    single_product = {a: next(iter(ds)) for a, ds in acct_dests.items()
                      if len(ds) == 1 and next(iter(ds)) in set(codes.values())}

    # ---- gán sản phẩm
    out = collections.defaultdict(list)           # (đích, tài khoản) -> [dòng]
    basis_counter = collections.Counter()
    unmapped_names = collections.Counter()
    multi_examples = []
    for a, no, i, r in kept:
        camp = r[2]
        dest, basis = None, None
        if camp:
            dest, basis = R.resolve(a, camp)
            if dest is None:
                bucket, basis_out = "UNMAPPED", basis
                unmapped_names[(a, camp)] += 1
            else:
                bucket, basis_out = dest, basis
        else:
            def refs_of(pats):
                out_ = []
                for rx in pats:
                    out_ += [m.group(1).strip() for m in rx.finditer(r[4])]
                return list(dict.fromkeys(x for x in out_ if x))
            refs = refs_of(REF_PRIMARY) or refs_of(REF_SECONDARY)
            res = [R.resolve(a, x) for x in refs]
            dests = {d for d, _ in res if d}
            if refs and len(dests) == 1 and all(d for d, _ in res):
                bucket, basis_out = next(iter(dests)), "text_budget_ref"
            elif refs and len(dests) > 1 and all(d for d, _ in res):
                bucket, basis_out = "UNMAPPED", "multi-product"
                if len(multi_examples) < 5:
                    multi_examples.append({"src": no, "row": i, "refs": refs[:6]})
            elif refs and any(d for d, _ in res):
                bucket, basis_out = "UNMAPPED", "partial_ref"
            elif a in single_product:
                bucket, basis_out = single_product[a], "account_single_product"
            else:
                bucket, basis_out = "ACCOUNT_LEVEL", "account_level"
        # Gom nhóm đích
        if bucket == PORTFOLIO:
            group_key, basis_out = ("other-apps", basis_out)
        elif bucket == "UNMAPPED":
            group_key = "unmapped"
        elif bucket == "ACCOUNT_LEVEL":
            group_key = "account-level"
        else:
            group_key = bucket
        out[(group_key, a)].append((camp, r, no, i, basis_out))
        basis_counter[(group_key if group_key in ("other-apps", "unmapped", "account-level") else "PRODUCT", basis_out)] += 1

    # ---- ghi file
    written = []
    summary = {}
    for (gkey, a), recs in sorted(out.items()):
        stamps = sorted(t for t in (ts_iso(rec[1][0]) for rec in recs) if t)
        d0, d1 = (stamps[0][:10], stamps[-1][:10]) if stamps else ("na", "na")
        name = f"google_ads_ui_change_history_{a}_{gkey}_{d0}_{d1}.csv"  # agnostic-ok: {gkey} = mã sản phẩm hoặc nhóm Portfolio
        if gkey in ("other-apps", "unmapped", "account-level"):
            folder = portfolio_dir("Raw Data", "UA", "Paid Ads", "Google Ads")
        else:
            folder = raw_dir("UA", "Paid Ads", "Google Ads", code=gkey)
        path = folder / name
        recs_sorted = sorted(recs, key=lambda x: (ts_iso(x[1][0]), -x[2], -x[3]), reverse=True)
        if not args.dry_run:
            folder.mkdir(parents=True, exist_ok=True)
            with open(path, "w", newline="", encoding="utf-8-sig") as fh:
                w = csv.writer(fh, lineterminator="\n")
                w.writerow(SRC_COLS + EXTRA_COLS)
                for camp, r, no, i, basis in recs_sorted:
                    prod = gkey if gkey not in ("other-apps", "unmapped", "account-level") else ""
                    w.writerow(list(r) + [ts_iso(r[0]), a, prod, basis, no, i])
        rel = str(path.relative_to(ROOT)).replace("\\", "/")
        written.append(rel)
        b = collections.Counter(rec[4] for rec in recs)
        summary.setdefault(gkey, []).append({"account": a, "file": rel, "rows": len(recs), "from": d0, "to": d1, "basis": dict(b)})

    total_out = sum(x["rows"] for v in summary.values() for x in v)
    total_src = sum(len(s["rows"]) for s in srcs)
    total_drop = sum(dropped.values())
    print("\n== ĐỐI CHIẾU SỐ DÒNG ==")
    for no, v in recon.items():
        print(f"  nguồn {no} ({v['account']}): {v['rows']} dòng = giữ {v['kept']} + trùng {v['duplicate_dropped']}")
    print(f"  Tổng nguồn {total_src} = ghi ra {total_out} + trùng-bỏ {total_drop} → {'KHỚP' if total_src == total_out + total_drop else '⚠ LỆCH'}")
    print("\n== THEO ĐÍCH ==")
    for g, v in sorted(summary.items()):
        for x in v:
            print(f"  {g:14} {x['account']}  {x['rows']:5} dòng  {x['from']} → {x['to']}  {x['basis']}")
    if unmapped_names:
        print("\n== CHIẾN DỊCH CHƯA GÁN ĐƯỢC ==")
        for (a, n), c in unmapped_names.most_common(40):
            print(f"  {a} | {n} | {c}")

    report = {
        "sources": [{"no": s["no"], "file": s["path"].name, "range": s["range"], "rows": len(s["rows"]),
                     "account": s["account"], "invoice_tail": s["invoice_tail"]} for s in srcs],
        "reconcile": recon, "total_source_rows": total_src, "total_written_rows": total_out,
        "total_duplicate_dropped": total_drop, "name_code_validation": name_code_validation,
        "single_product_accounts": single_product, "outputs": summary,
        "unmapped_campaigns": [{"account": a, "campaign": n, "rows": c} for (a, n), c in unmapped_names.most_common()],
        "multi_product_examples": multi_examples,
    }
    if not args.dry_run:
        rp = Path(args.report) if args.report else (portfolio_dir("Raw Data", "UA", "Paid Ads", "Google Ads")
                                                    / "google_ads_ui_change_history_split_report.json")
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nĐã ghi {len(written)} file + báo cáo {rp.relative_to(ROOT) if rp.is_relative_to(ROOT) else rp}")


if __name__ == "__main__":
    main()
