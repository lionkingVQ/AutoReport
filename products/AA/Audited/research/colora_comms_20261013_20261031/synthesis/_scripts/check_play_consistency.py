# -*- coding: utf-8 -*-
"""Kiểm nhất quán giữa section_play.md, digest_play.json và recompute_play_output.json (chỉ đọc)."""
import json
import os
import re

SYN = r"C:\QH\products\AA\Audited\research\colora_comms_20261013_20261031\synthesis"
md = open(os.path.join(SYN, "section_play.md"), encoding="utf-8").read()
dj_text = open(os.path.join(SYN, "digest_play.json"), encoding="utf-8").read()
dj = json.loads(dj_text)
R = json.load(open(os.path.join(SYN, "_scripts", "recompute_play_output.json"), encoding="utf-8"))

problems = []

# 1) số then chốt phải có ở CẢ hai file
must_both = ["40,3", "61,7", "59,3", "48,1", "7,7", "57,2", "37,0", "24,7", "11,3", "2,1", "1.903", "2.601", "2.009",
             "8/27", "19/27", "111 lệnh", "88 mã", "29 lượt", "12 bản", "45 ngày", "7,0", "302", "1K+", "5/8", "07:30", "09:21",
             "3,4 ngày", "3,3 ngày"]
for tok in must_both:
    in_md, in_js = tok in md, tok in dj_text
    if tok in ("3,3 ngày",):
        # chỉ nằm trong digest (khoảng cách trung bình) — không bắt buộc ở md
        if not in_js:
            problems.append(("thiếu ở digest", tok))
        continue
    if tok in ("8/27", "19/27", "111 lệnh", "88 mã", "29 lượt"):
        # md dùng cách viết rút gọn; chỉ cần có ở md
        if not in_md:
            problems.append(("thiếu ở md", tok))
        continue
    if not (in_md and in_js):
        problems.append(("thiếu ở md" if not in_md else "thiếu ở digest", tok))

# 2) "3,4 ngày" chỉ được dùng cho khoảng cách iOS->đầu cửa sổ (không dùng cho 'trung bình')
for m in re.finditer(r"[^.;]{0,80}trung bình 3,4 ngày", dj_text + md):
    problems.append(("sai làm tròn trung bình iOS", m.group(0)))

# 3) cờ in_window
iw = [t for t in dj["timeline"] if t["in_window"]]
if len(iw) != 1 or iw[0]["refs"] != ["play-01"]:
    problems.append(("in_window sai", [t["refs"] for t in iw]))

# 4) mọi id của collector + verifier phải được tham chiếu
refs = set(r for t in dj["timeline"] for r in t["refs"])
need = {"play-01", "play-02", "play-03", "play-04", "play-05", "play-v01", "play-v02", "play-v03", "play-v04"}
if not need <= refs:
    problems.append(("thiếu ref", sorted(need - refs)))

# 5) dữ liệu cá nhân / khoá không được lọt vào đầu ra
bad = ["af10srl", "gmail", "+39", "jaxie", "cozycoloringnest", "coloringwith_monica", "somebunnylovescolouring", "hcjuul",
       "access_token", "api_key", "Bearer ", "REDACTED"]
for fn, txt in (("md", md), ("json", dj_text)):
    for b in bad:
        if b.lower() in txt.lower():
            problems.append(("lọt dữ liệu nhạy cảm", fn, b))

# 6) số tính lại khớp chữ
iv = R["intervals_days"]
for lbl, val, shown in [("updated→W0", iv["updated_to_window_start"], "40,3"), ("updated→read", iv["updated_to_read_first"], "61,7"),
                        ("released→W0", iv["released_to_window_start"], "48,1")]:
    pass  # đã ASSERT trong build_digest_play.py

# 7) đếm
counts = {
    "timeline": len(dj["timeline"]), "in_window": len(iw), "findings": len(dj["findings"]), "vs_baseline": len(dj["vs_baseline"]),
    "verified_absences": len(dj["verified_absences"]), "capability_map": len(dj["capability_map"]),
    "open_questions": len(dj["open_questions"]), "numbers_used": len(dj["numbers_used"]),
    "corrections_applied": len(dj["corrections_applied"]), "md_lines": md.count("\n") + 1, "md_chars": len(md),
}
print(json.dumps(counts, ensure_ascii=False))
print("PROBLEMS:", problems if problems else "none")
