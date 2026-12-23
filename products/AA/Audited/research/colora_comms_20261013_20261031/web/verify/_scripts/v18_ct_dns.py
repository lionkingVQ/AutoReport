"""v18: duong doc lap de tim tai san web: Certificate Transparency (crt.sh) cho getcolora.com + didiplums.com, DNS (A/CNAME/TXT/MX) bang DNS-over-HTTPS cong khai.
Chi du lieu cong khai (khong dang nhap)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "ct": {}, "dns": {}}
for dom in ("getcolora.com", "didiplums.com"):
    url = f"https://crt.sh/?q=%25.{dom}&output=json"
    r = vlib.fetch(url, label="v18_ct", ua="chrome126", tag="ct", timeout=90)
    info = {"status": r["status"], "bytes": len(r["content"])}
    try:
        rows = json.loads(r["text"])
    except Exception:
        rows = []
        info["head"] = r["text"][:200]
    names = {}
    for x in rows:
        for n in str(x.get("name_value", "")).split("\n"):
            n = n.strip().lower()
            if not n:
                continue
            d = names.setdefault(n, {"first_seen": x.get("not_before"), "last_logged": x.get("entry_timestamp"), "issuer": x.get("issuer_name", "")[:60], "n_certs": 0})
            d["n_certs"] += 1
            if x.get("not_before") and x["not_before"] < d["first_seen"]:
                d["first_seen"] = x["not_before"]
            if x.get("entry_timestamp") and x["entry_timestamp"] > d["last_logged"]:
                d["last_logged"] = x["entry_timestamp"]
    info["names"] = names
    out["ct"][dom] = info
    print(dom, r["status"], "certs:", len(rows), "distinct names:", len(names))
    for n, d in sorted(names.items()):
        print("   ", n, d["first_seen"], d["last_logged"], d["n_certs"])

# DNS qua DoH (dns.google / cloudflare-dns)
def doh(name, typ):
    u = f"https://dns.google/resolve?name={name}&type={typ}"
    r = vlib.fetch(u, label="v18_doh", ua="chrome126", save=False, timeout=30)
    try:
        j = json.loads(r["text"])
    except Exception:
        return []
    return [a.get("data") for a in j.get("Answer", [])] if j.get("Answer") else []

cands = ["getcolora.com", "www.getcolora.com", "app.getcolora.com", "api.getcolora.com", "cdn.getcolora.com", "link.getcolora.com",
         "links.getcolora.com", "go.getcolora.com", "blog.getcolora.com", "status.getcolora.com", "help.getcolora.com", "mail.getcolora.com",
         "email.getcolora.com", "community.getcolora.com", "news.getcolora.com", "press.getcolora.com", "web.getcolora.com", "share.getcolora.com",
         "docs.getcolora.com", "support.getcolora.com", "dl.getcolora.com", "colora.onelink.me"]
for n in cands:
    a = doh(n, "A")
    c = doh(n, "CNAME")
    out["dns"][n] = {"A": a, "CNAME": c}
    print("DNS", n, "A:", a[:3], "CNAME:", c[:2])
for typ in ("TXT", "MX", "NS"):
    out["dns"][f"getcolora.com#{typ}"] = doh("getcolora.com", typ)
    print("getcolora.com", typ, out["dns"][f"getcolora.com#{typ}"][:8])
out["dns"]["_dmarc.getcolora.com#TXT"] = doh("_dmarc.getcolora.com", "TXT")
print("_dmarc", out["dns"]["_dmarc.getcolora.com#TXT"])
(vlib.VERIFY / "v18_ct_dns.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
