"""v10: doc object 'publication' + 'homePage' trong loader JSON archive beehiiv (thong tin cong khai: ten, social, so nguoi dang ky neu co, ngay tao...)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

r = vlib.fetch("https://didiplums.beehiiv.com/archive?page=1&_data=routes%2Farchive", label="v10_pub", ua="chrome126", tag="pub")
j = json.loads(r["text"])
pub = j.get("publication", {})
print("publication keys:", sorted(pub.keys()))
for k in sorted(pub.keys()):
    v = pub[k]
    s = json.dumps(v, ensure_ascii=False)
    if len(s) > 160:
        s = s[:160] + "..."
    print("  ", k, "=", s)
hp = j.get("homePage", {})
print("homePage keys:", sorted(hp.keys()) if isinstance(hp, dict) else type(hp))
if isinstance(hp, dict):
    for k in sorted(hp.keys()):
        s = json.dumps(hp[k], ensure_ascii=False)
        print("  ", k, "=", (s[:160] + "...") if len(s) > 160 else s)
slim = {"publication": {k: pub[k] for k in pub if not isinstance(pub[k], (dict, list)) or len(json.dumps(pub[k])) < 600}}
(vlib.VERIFY / "v10_beehiiv_publication.json").write_text(json.dumps({"read_utc": vlib.now_utc(), **slim}, ensure_ascii=False, indent=1), encoding="utf-8")
