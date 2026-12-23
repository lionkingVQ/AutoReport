# -*- coding: utf-8 -*-
def patch(fn, pairs):
    t = open(fn, encoding="utf-8").read()
    for a, b in pairs:
        n = t.count(a)
        print(fn, repr(a[:70]), "x", n)
        assert n == 1, (a, n)
        t = t.replace(a, b)
    open(fn, "w", encoding="utf-8").write(t)


patch("make_md.py", [
    ("import content_core as C\n", "import content_core as C\nimport content_extra as X\n"),
    ('''    A("### 6.3 Lộ trình")''',
     '''    A("Điểm là phán đoán của người phân tích (T4) dựa trên cột căn cứ ở mục 5; đổi điểm ở Google Sheet (tab 3) thì cột Xếp tự đổi.")
    A("")
    A("### 6.3 Lộ trình")'''),
    ("    A(table(C.GAP_HDR, C.GAP))", "    A(table(C.GAP_HDR, C.GAP + X.GAP_EXTRA))"),
    ("    for c in C.CAVEAT:\n        A(f\"- {c}\")",
     "    for c in C.CAVEAT[:-1] + X.CAVEAT_EXTRA + [C.CAVEAT[-1]]:\n        A(f\"- {c}\")"),
    ('''             ["Pháp lý và nền tảng", "FTC, FCC, Apple, Google, TikTok, Meta, hồ sơ tòa (31 hàng)", "T1/T3", "`legal/`"]]))
    A("")
    return "\\n".join(L) + "\\n"''',
     '''             ["Pháp lý và nền tảng", "FTC, FCC, Apple, Google, TikTok, Meta, hồ sơ tòa (31 hàng)", "T1/T3", "`legal/`"]]))
    A("")
    A("## Phụ lục E — Sổ nguồn các số then chốt")
    A("")
    A("Cột cuối cho biết số đó đã được mở lại tại nguồn gốc hoặc tính lại từ dữ liệu thô trong phiên này, hay lấy nguyên từ nhánh thu thập.")
    A("")
    A(table(X.LEDGER_HDR, X.LEDGER))
    A("")
    return "\\n".join(L) + "\\n"'''),
])

patch("make_sheet_spec.py", [
    ("import content_core as C\n", "import content_core as C\nimport content_extra as X\n"),
    ("    rows += [row(r) for r in C.GAP]", "    rows += [row(r) for r in C.GAP + X.GAP_EXTRA]"),
    ("    rows += [row([c]) for c in C.CAVEAT]",
     "    rows += [row([c]) for c in C.CAVEAT[:-1] + X.CAVEAT_EXTRA + [C.CAVEAT[-1]]]\n"
     "    rows += [blank(), row([\"Sổ nguồn các số then chốt\"], \"section\"), row(X.LEDGER_HDR, \"header\")]\n"
     "    rows += [row(r) for r in X.LEDGER]"),
])
print("ok")
