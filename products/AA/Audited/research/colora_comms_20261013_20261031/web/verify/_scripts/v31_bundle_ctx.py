"""v31: in ngu canh quanh chuoi ngay 2026-08-15T00:34:20.109Z + cac tu khoa feature (challenge, buddy, ohuhu, halloween, october, premium, adsbygoogle) trong chunk JS cong khai."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

info = json.loads((vlib.VERIFY / "v30_webapp_bundle_dates.json").read_text(encoding="utf-8"))
target = info["date_strings"]["2026-08-15T00:34:20.109Z"]
print("chunk files containing the date:", target)
kws = ["Challenges", "challenge", "halloween", "October", "Ohuhu", "adsbygoogle", "ca-pub-", "Buddy", "Premium", "hashtag", "Rainbow"]
for c in info["chunks"]:
    if c.split("/")[-1] in target or True:
        rr = vlib.fetch("https://getcolora.com" + c, label="v31_chunk", ua="chrome126", save=False, timeout=60)
        body = rr["text"]
        if c.split("/")[-1] in target:
            i = body.find("2026-08-15T00:34:20.109Z")
            print("DATE CTX:", body[max(0, i - 260): i + 200].replace("\n", " "))
        for kw in ("halloween", "October", "adsbygoogle", "ca-pub-", "Rainbow"):
            for m in list(re.finditer(kw, body))[:1]:
                print(f"[{c.split('/')[-1]}] {kw}:", body[max(0, m.start() - 90): m.start() + 140].replace("\n", " "))
