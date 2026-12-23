# -*- coding: utf-8 -*-
"""Kiểm hình thức digest_web.json + section_web.md (không gọi mạng). Chạy: python -I -X utf8 web_validate.py"""
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SYN = HERE.parent
UTC = timezone.utc
W0 = datetime(2026, 10, 13, tzinfo=UTC)
W1 = datetime(2026, 10, 31, 23, 59, 59, tzinfo=UTC)

d = json.loads((SYN / "digest_web.json").read_text(encoding="utf-8"))
need = ["channel", "timeline", "findings", "vs_baseline", "verified_absences", "capability_map", "open_questions", "numbers_used", "corrections_applied"]
errs = []
for k in need:
    if k not in d:
        errs.append("thiếu khóa " + k)
assert d["channel"] == "web"

tkeys = ["date_utc", "in_window", "actor", "event", "tier", "refs", "url", "verification", "colora_related", "same_event_key"]
actors = {"colora", "founder", "partner", "third_party", "platform"}
ver = {"confirmed", "corrected", "missed-by-collector", "unverified"}
rel = {"yes", "no", "indirect"}
seen_keys = {}
for i, t in enumerate(d["timeline"]):
    for k in tkeys:
        if k not in t:
            errs.append(f"timeline[{i}] thiếu {k}")
    if t["actor"] not in actors:
        errs.append(f"timeline[{i}] actor lạ {t['actor']}")
    if t["verification"] not in ver:
        errs.append(f"timeline[{i}] verification lạ {t['verification']}")
    if t["colora_related"] not in rel:
        errs.append(f"timeline[{i}] colora_related lạ")
    ds = t["date_utc"]
    dt = datetime.fromisoformat(ds.replace("Z", "+00:00")) if "T" in ds else datetime.fromisoformat(ds).replace(tzinfo=UTC)
    inside = W0 <= dt <= W1
    if t["in_window"] != inside and "T" in ds:
        errs.append(f"timeline[{i}] in_window={t['in_window']} nhưng ngày {ds} {'trong' if inside else 'ngoài'} cửa sổ")
    if t["in_window"]:
        near = min(abs((dt - W0).total_seconds()), abs((W1 - dt).total_seconds())) <= 12 * 3600
        if near != t.get("boundary_flag", False):
            errs.append(f"timeline[{i}] boundary_flag sai ({near})")
    seen_keys.setdefault(t["same_event_key"], []).append(t["refs"])
    if not re.fullmatch(r"(colora|founder|partner|third_party|platform)-\d{4}-\d{2}-\d{2}(-\d{4})?-[a-z0-9_-]+", t["same_event_key"]):
        errs.append(f"timeline[{i}] same_event_key lạ: {t['same_event_key']}")
dups = {k: v for k, v in seen_keys.items() if len(v) > 1}
if dups:
    errs.append("same_event_key trùng: " + str(dups))
fk = ["claim", "evidence", "tier", "confidence", "alternative_explanations", "data_needed", "refs"]
if len(d["findings"]) > 8:
    errs.append("findings > 8")
for i, f in enumerate(d["findings"]):
    for k in fk:
        if k not in f:
            errs.append(f"findings[{i}] thiếu {k}")
for i, v in enumerate(d["vs_baseline"]):
    for k in ["what", "before", "now", "tier", "note"]:
        if k not in v:
            errs.append(f"vs_baseline[{i}] thiếu {k}")
for i, v in enumerate(d["verified_absences"]):
    if not v.get("claim") or not v.get("proof"):
        errs.append(f"verified_absences[{i}] thiếu")
okstat = ("chạy được", "một phần", "chặn-vì", "chưa-thử-vì")
for i, v in enumerate(d["capability_map"]):
    if not v["status"].startswith(okstat):
        errs.append(f"capability_map[{i}] status lạ: {v['status']}")
for i, v in enumerate(d["open_questions"]):
    for k in ["question", "missing_field", "source_to_get_it"]:
        if not v.get(k):
            errs.append(f"open_questions[{i}] thiếu {k}")

md = (SYN / "section_web.md").read_text(encoding="utf-8")
lines = md.split("\n")
heads = ["## Web + bản tin sở hữu", "### Kết luận kênh", "### Mốc thời gian", "### Nội dung và thông điệp đáng kể", "### So với 15–17/10",
         "### Vắng mặt đã kiểm chứng", "### Giới hạn và bản đồ năng lực", "### Câu hỏi mở", "### Điều đáng chú ý"]
for h in heads:
    if not any(l.startswith(h) for l in lines):
        errs.append("MD thiếu tiêu đề " + h)
# bảng: số cột nhất quán trong từng bảng
block = []
for l in lines + [""]:
    if l.startswith("|"):
        block.append(l)
    else:
        if block:
            cols = {len(re.findall(r"(?<!\\)\|", b)) for b in block}
            if len(cols) != 1:
                errs.append("bảng có số cột không nhất quán: " + block[0][:60] + " " + str(cols))
            block = []
bad = ["khuyến nghị", "nên làm", "cần làm", "đề xuất", "hãy ", "Artasy nên", "AA nên"]
for b in bad:
    for i, l in enumerate(lines, 1):
        if b in l and "không phải khuyến nghị" not in l and "KHÔNG khuyến nghị" not in l:
            errs.append(f"MD dòng {i} chứa '{b}'")
# jargon còn sót (kiểm tra thô)
for w in ["JSON", "WAF", "loader", "slug", "Playwright", "hook chặn"]:
    for i, l in enumerate(lines, 1):
        if w in l:
            print(f"[lưu ý] MD dòng {i} còn '{w}'")
print("MD:", len(lines) - 1, "dòng;", len(md), "ký tự")
print("timeline:", len(d["timeline"]), "(trong cửa sổ:", sum(1 for t in d["timeline"] if t["in_window"]), ")")
print("LỖI:" if errs else "OK — không lỗi hình thức")
for e in errs:
    print(" -", e)
