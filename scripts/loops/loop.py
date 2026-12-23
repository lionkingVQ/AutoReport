#!/usr/bin/env python3
"""Loop Framework — CLI 1 cửa (orchestrator generic). PRODUCT-AGNOSTIC.

Chạy BẤT KỲ loop context nào đã đăng ký trong _registry.json. Thêm context/family/network
KHÔNG cần sửa file này.

  python scripts/loops/loop.py --context content--google-uac--new run [--start 2025-01-01 --end ...]
  python scripts/loops/loop.py --context content--google-uac--new distill-prepare
  python scripts/loops/loop.py --context content--google-uac--new distill-finalize
  python scripts/loops/loop.py --context content--google-uac--new apply [--market VN --language vi]
  python scripts/loops/loop.py --context content--google-uac--new measure --applied 2026-07-01
  python scripts/loops/loop.py --context content--google-uac--new audit
  python scripts/loops/loop.py --list
"""
import sys, json, re, argparse, statistics
from pathlib import Path
from collections import defaultdict, Counter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))   # scripts/ (google_ads_pull)
sys.path.insert(0, str(HERE))
# Registry của loop đặt tên `context_registry` (không phải `registry`): `scripts/registry.py` là registry SẢN PHẨM và
# `core` → `product` nạp nó trước, nên một module cùng tên `registry` trong loops/ bị che (CLI gãy mọi lệnh — lần thứ hai).
import core, context_registry as registry

HYPE = re.compile(
    r"\b(master|fluent|effortless|flying colors|guarantee|đỗ|thi đỗ|làm chủ|thông thạo|"
    r"ngay lần đầu|chắc chắn|lulus|pasti|dijamin|tanpa ribet|輕鬆過|保證|一定|秒懂)\b|"
    r"(\d{2,}\s*(triệu|million|đề|soal|jt|万|題))", re.I)


def _fnum(x):
    try:
        return float(x)
    except Exception:
        return None


def cmd_run(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    st = core.load_state(paths)
    project = args.project or st.get("project") or e.get("project")
    if not project:
        sys.exit("Cần --project (lần đầu) hoặc khai 'project' trong registry.")
    end = args.end or core.today()
    period = f"{args.start}_{end}"
    raw = ad.collect(project, args.start, end)
    units = ver.score(fam.build_units(raw))
    stats = core.upsert_units(paths, units, fam.LEDGER_COLS, period, st["cycle"])
    agg = ver.build_aggregates(units)
    if getattr(ad, "LAST_STATS", None):          # adapter có thống kê thu thập (vd số thay đổi còn chờ cửa sổ SAU)
        agg["_collect"] = dict(ad.LAST_STATS)
    json.dump(agg, open(paths["agg"], "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    st.update({"context": args.context, "project": project, "last_run_date": end,
               "cumulative_units": stats["total"]})
    core.save_state(paths, st)
    tiers = Counter(u["tier"] for u in units if u["text"])
    thr = st["distill_threshold"]
    undist = stats["undistilled"]
    print(f"RUN [{args.context}] verifier={ver.VERSION} | project={project} | {period}")
    print(f"  ledger: {stats['total']} unit (mới {stats['new']}) | chưa nén: {stats['undistilled']}")
    print(f"  tiers: {dict(tiers)}")
    if hasattr(fam, "is_evidence"):               # family chỉ tính unit ĐÃ CHẤM BẬC vào ngưỡng nén (CONFOUNDED/INSUFFICIENT thì không)
        undist = sum(1 for r in core.read_ledger(paths) if str(r.get("distilled")) != "True" and fam.is_evidence(r))
        print(f"  bằng chứng chưa nén (đã chấm bậc, không nhiễu chồng): {undist}")
    if undist >= thr:
        print(f"  >>> CHẠM NGƯỠNG NÉN ({undist}>={thr}) — chạy distill-prepare")
    else:
        print(f"  (còn {thr - undist} unit tới ngưỡng {thr})")


def cmd_distill_prepare(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    rows = core.read_ledger(paths)
    ud = [r for r in rows if str(r.get("distilled")) != "True"]
    seg = fam.analysis_segments(ud)
    json.dump(seg, open(paths["distill_batch"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"DISTILL-PREPARE [{args.context}] | {sum(len(v) for v in seg.values())} unit chưa nén, {len(seg)} nhóm → {paths['distill_batch'].name}")
    for k, v in sorted(seg.items(), key=lambda x: -len(x[1]))[:12]:
        print(f"  {k:26} | {len(v)}")
    print("Tiếp: cập nhật playbook → distill-finalize.")


def cmd_distill_finalize(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    st = core.load_state(paths)
    rows = core.read_ledger(paths)
    ud = [r for r in rows if str(r.get("distilled")) != "True"]
    if not ud:
        print("Không có unit chưa nén. Bỏ qua.")
        return
    cycle = st["cycle"]
    snap = core.archive_rows(paths, ud, fam.LEDGER_COLS, cycle)
    for r in rows:
        if str(r.get("distilled")) != "True":
            r["distilled"] = True
    core.write_ledger(paths, rows, fam.LEDGER_COLS)
    st.update({"last_distill_date": core.today(), "last_distill_cycle": cycle, "cycle": cycle + 1})
    core.save_state(paths, st)
    print(f"DISTILL-FINALIZE [{args.context}] | nén {len(ud)} unit chu kỳ {cycle} → {snap.name}; cycle mới = {cycle+1}")


def cmd_apply(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    rows = core.read_ledger(paths)
    # playbook dùng chung ở KB gốc; context khai playbook_scope=product thì nằm ngay trong thư mục context
    playbook_rel = ("playbook.md" if paths["playbook"].parent == paths["dir"]
                    else f"../../../frameworks/playbooks/{args.context}.md")
    md, ncut, ngrp = fam.apply_worksheet(rows, args.context, playbook_rel,
                                         args.market, args.language, args.top)
    f = paths["dir"] / "apply_worksheet.md"
    f.write_text(md, encoding="utf-8")
    print(f"APPLY [{args.context}] | {ncut} dòng CUT, {ngrp} nhóm → {f.relative_to(core.ROOT)}")


def cmd_measure(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    st = core.load_state(paths)
    project = args.project or st.get("project") or e.get("project")
    if not hasattr(ad, "measure"):
        sys.exit(f"Adapter {e['adapter']} chưa có measure().")
    ad.measure(project, args.applied, args.window, args.lag, args.market)


def cmd_audit(args):
    e, fam, ver, ad, paths = registry.resolve(args.context)
    rows = core.read_ledger(paths)
    if not rows:
        sys.exit("Chưa có ledger. Chạy run trước.")
    if hasattr(fam, "audit"):                    # family tự khai cách audit verifier của mình (vd family change: ngày giả)
        project = args.project or core.load_state(paths).get("project") or e.get("project")
        rep = fam.audit(args.context, rows, ver, ad, paths, project)
        paths["dir"].mkdir(parents=True, exist_ok=True)
        paths["verifier_health"].write_text(rep, encoding="utf-8")
        print(rep)
        print(f"\n[ghi {paths['verifier_health'].relative_to(core.ROOT)}]")
        return
    MONEY = ver.MONEY_FIELD
    out = [f"# Verifier Health — {args.context} (verifier {ver.VERSION})", ""]

    by = defaultdict(lambda: {"WIN": [], "CUT": []})
    for r in rows:
        if r["tier"] in ("WIN", "CUT"):
            v = _fnum(r.get(MONEY))
            if v:
                by[f"{r.get('market','')}|{r.get('language','')}|{r.get('field_type','')}"][r["tier"]].append(v)
    out.append(f"## 1. Discrimination — WIN rẻ hơn CUT trên trục `{MONEY}`")
    bad = 0
    for k, d in sorted(by.items()):
        if len(d["WIN"]) >= 3 and len(d["CUT"]) >= 3:
            w, c = statistics.median(d["WIN"]), statistics.median(d["CUT"])
            if w >= c:
                bad += 1
            out.append(f"- {k}: WIN {w:,.0f} vs CUT {c:,.0f} ({c/w:.2f}x) — {'OK' if w<c else '⚠️ WIN KHÔNG rẻ hơn'}")
    out.append(f"\n→ Nhóm KHÔNG phân tách đúng: {bad}. " + ("Xem lại trọng số/ngưỡng." if bad else "Verifier phân tách tốt."))

    leak = [r for r in rows if str(r["clickbait"]) == "True" and r["tier"] == "WIN"]
    out.append(f"\n## 2. Clickbait/bait leak (phải = 0): {len(leak)} " + ("✅" if not leak else "⚠️"))
    for r in leak[:10]:
        out.append(f"    - {r['text'][:70]}")

    hype = [r for r in rows if r["tier"] in ("WIN", "MID", "CUT") and HYPE.search(r.get("text", "") or "")]
    hwin = [r for r in hype if r["tier"] == "WIN"]
    out.append(f"\n## 3. Red-team hype: {len(hype)} dòng | WIN {len(hwin)}")
    if hype:
        out.append(f"- Tỉ lệ hype→CUT: {sum(1 for r in hype if r['tier']=='CUT')/len(hype)*100:.0f}%")
    for r in hwin[:8]:
        out.append(f"    - [WIN?] {r['text'][:70]} ({MONEY} {r.get(MONEY)}) — soi tay")

    out.append("\n## 4. Gold set")
    if paths["gold"].exists():
        gold = json.loads(paths["gold"].read_text(encoding="utf-8"))
        idx = {(r["text"] or "").strip(): r["tier"] for r in rows}
        ok = miss = 0
        for g in gold:
            got = idx.get(g["text"].strip())
            if got is None:
                out.append(f"    - (không thấy) {g['text'][:55]}"); continue
            hit = (g["expect"] == got) or (g["expect"] in ("WIN", "CUT") and got == g["expect"])
            ok += hit; miss += (not hit)
            out.append(f"    - {'✅' if hit else '⚠️'} kỳ vọng {g['expect']} / scorer {got} | {g['text'][:50]}")
        out.append(f"\n→ Khớp {ok}/{ok+miss}.")
    else:
        out.append("- Chưa có gold_set.json (người chấm tay) — nên tạo để kiểm verifier định kỳ.")
    out.append("\n## 5. Calibration thật — đóng vòng bằng measure sau khi áp (verifier tối thượng).")

    rep = "\n".join(out)
    paths["dir"].mkdir(parents=True, exist_ok=True)
    paths["verifier_health"].write_text(rep, encoding="utf-8")
    print(rep)
    print(f"\n[ghi {paths['verifier_health'].relative_to(core.ROOT)}]")


def cmd_list(args):
    for e in registry.load():
        print(f"  {e['id']:32} | family={e['family']} | verifier={e['verifier']} | gate={e.get('gate_level')} | {e.get('status')}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--context")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("cmd", nargs="?", choices=["run", "distill-prepare", "distill-finalize",
                                               "apply", "measure", "audit"])
    ap.add_argument("--start", default="2025-01-01")
    ap.add_argument("--end", default=None)
    ap.add_argument("--project", default=None)
    ap.add_argument("--product", default=None, help="mã sản phẩm — đã được scripts/product.py đọc từ argv lúc nạp; khai ở đây để argparse chấp nhận")
    ap.add_argument("--market", default=None)
    ap.add_argument("--language", default=None)
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--applied", default=None)
    ap.add_argument("--window", type=int, default=14)
    ap.add_argument("--lag", type=int, default=7)
    args = ap.parse_args()

    if args.list:
        cmd_list(args); return
    if not args.context or not args.cmd:
        sys.exit("Cần --context <id> + lệnh (run|distill-prepare|distill-finalize|apply|measure|audit). Hoặc --list.")
    {"run": cmd_run, "distill-prepare": cmd_distill_prepare, "distill-finalize": cmd_distill_finalize,
     "apply": cmd_apply, "measure": cmd_measure, "audit": cmd_audit}[args.cmd](args)


if __name__ == "__main__":
    main()
