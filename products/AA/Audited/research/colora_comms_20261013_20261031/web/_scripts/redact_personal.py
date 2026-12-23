"""An ten/username cua nguoi dung thuong (nguoi binh luan, chu ho so ca nhan ngau nhien) khoi cac tep da luu (luat 10).
Che bang '[an]' hoac '<user>'. Chi giu noi dung/ngay. Chay: python -X utf8 -I redact_personal.py [--apply]
Quet web/ (tru _scripts) va scratchpad media/web/ (tep van ban).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

APPLY = "--apply" in sys.argv
NAMES = ["Colovaria Space Coloring Books", "Briana Denise Houser", "Lauren Carroll Whitlock", "Christina Velasquez Taylor", "Kelly Powell",
         "Sonya Whitmore", "Rita Lucero", "WallMii"]
USERS = {"carlymarie": "<user1>", "itscozypandaaa": "<user2>"}
TEXT_EXT = {".txt", ".json", ".csv", ".html", ".htm", ".xml", ".md"}
roots = [W.WEB, W.RAW]
hits = {}
for root in roots:
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT_EXT:
            continue
        if "_scripts" in p.parts or p.name == "notes.md":
            continue
        try:
            t = p.read_text(encoding="utf-8")
        except Exception:
            continue
        orig = t
        for n in NAMES:
            t = t.replace(n, "[an]")
        for u, rep in USERS.items():
            t = t.replace(u, rep)
        # nguoi dung thuong '/u/didi' (khong phai didiplums): chi doi khi KHONG theo sau bang 'plums'
        t = re.sub(r"/u/didi(?!plums)\b", "/u/<user3>", t)
        t = re.sub(r"@didi on Colora", "@<user3> on Colora", t)
        t = re.sub(r"og/u/didi\.png", "og/u/<user3>.png", t)
        if t != orig:
            hits[str(p.relative_to(W.REPO))] = True
            if APPLY:
                p.write_text(t, encoding="utf-8")
print(("APPLIED" if APPLY else "DRY-RUN"), "files with personal data:", len(hits))
for k in hits:
    print("  ", k)
# xoa tep raw cua ho so nguoi dung thuong (ten tep chua username)
for p in (W.RAW / "site").glob("getcolora.com_u_didi__*"):
    print("raw user-profile file:", p.name)
    if APPLY:
        p.unlink()
