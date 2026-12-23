"""V10 (kiểm chứng độc lập, kênh Google Play): che tên / ảnh đại diện của người viết đánh giá trong các trang Play thô mà VERIFIER đã lưu
(luật dữ liệu cá nhân: không lưu tên/ảnh/username của người dùng thường). Không in tên ra màn hình; chỉ in số chuỗi đã che và số chuỗi còn sót.
Phạm vi: media/play/verify/raw/*.page.txt (các trang chi tiết hl_gl do v1_fetch_parse.py lưu).
usage: python -I -X utf8 v10_redact_my_raw_pages.py
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
AA_ROOT = HERE.parents[5]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "raw"
dec = json.JSONDecoder()


def strings_in(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from strings_in(x)
    elif isinstance(o, dict):
        for x in o.values():
            yield from strings_in(x)


def variants(s):
    a = s.replace("=", "\\u003d")
    b = s.replace("&", "\\u0026")
    return {s, a, b, a.replace("&", "\\u0026")}


done = 0
for f in sorted(RAW.glob("??_??.page.txt")):
    t = f.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"AF_initDataCallback\(\{key: 'ds:10', hash: '[^']*', data:", t)
    if not m:
        print(f.name, "| không có ds:10")
        continue
    try:
        b, _ = dec.raw_decode(t, m.end())
    except Exception as e:  # noqa: BLE001
        print(f.name, "| lỗi parse ds:10:", type(e).__name__)
        continue
    secrets = set()
    for rv in (b[0] or []):
        for idx in (1, 9):
            try:
                for s in strings_in(rv[idx]):
                    if s and len(s) >= 3:
                        secrets.add(s)
            except (IndexError, TypeError):
                pass
    if not secrets:
        print(f.name, "| ds:10 không có đánh giá")
        continue
    new = t
    for s in sorted(secrets, key=len, reverse=True):
        for v in variants(s):
            new = new.replace(v, "REDACTED")
    still = [s for s in secrets if any(v in new for v in variants(s))]
    f.write_text(new, encoding="utf-8")
    done += 1
    print(f.name, "| chuỗi đã che:", len(secrets), "| còn sót:", len(still))
print("tệp đã xử lý:", done)
