"""v44 (2026-11-04): kiem DNS + 1 lan GET trang goc (cong khai, khong dang nhap, khong do duong) cho cac ten mien phu
thay trong nhat ky chung chi (admin.getcolora.com, beta.getcolora.com) va ten mien ung vien cua X (getcolora.app)."""
import json, re, socket, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402
vlib.LOG = vlib.VERIFY / "fetch_log_20261104.csv"
out = {"read_utc": vlib.now_utc(), "hosts": {}}
for h in ("beta.getcolora.com", "admin.getcolora.com", "getcolora.com", "www.getcolora.com", "api.getcolora.com", "app.getcolora.com", "getcolora.app"):
    rec = {}
    try:
        rec["A"] = sorted({a[4][0] for a in socket.getaddrinfo(h, 443, proto=socket.IPPROTO_TCP)})
    except Exception as e:  # noqa: BLE001
        rec["A_err"] = f"{type(e).__name__}: {e}"[:120]
    ns = subprocess.run(["nslookup", "-type=CNAME", h, "1.1.1.1"], capture_output=True, text=True, timeout=20)
    rec["nslookup_cname"] = re.sub(r"\s+", " ", ns.stdout)[-220:]
    if rec.get("A") and h in ("beta.getcolora.com", "admin.getcolora.com", "www.getcolora.com"):
        r = vlib.fetch(f"https://{h}/", label="v44_host_root", ua="chrome126", tag="host", timeout=25)
        t = r["text"]
        rec.update(status=r["status"], final_url=r["final_url"], bytes=len(r["content"]), sha16=r["sha"][:16], error=r["error"][:120],
                   title=(re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I) or [None, ""])[1].strip()[:120],
                   text_head=re.sub(r"\s+", " ", vlib.html_text(t))[:240] if t else "", server=r["headers"].get("Server", ""),
                   history=r["history"][:3])
    out["hosts"][h] = rec
    print(h, rec.get("A") or rec.get("A_err"), rec.get("status"), rec.get("title"), "|", (rec.get("text_head") or "")[:100].encode("ascii", "replace").decode())
(vlib.VERIFY / "v44_ct_hosts_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
