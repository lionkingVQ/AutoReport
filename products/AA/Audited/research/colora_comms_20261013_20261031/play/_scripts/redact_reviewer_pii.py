"""Che tên / id / ảnh đại diện của người viết đánh giá trong các trang Play thô đã lưu (luật dữ liệu cá nhân của đợt này).
Đọc khối ds:10 (đánh giá nhúng), gom mọi chuỗi trong nhánh người viết ([1] và [9] của mỗi đánh giá), rồi thay bằng REDACTED ngay trong tệp thô
(cả dạng chuỗi thường và dạng Google thoát ký tự \\u003d / \\u0026). KHÔNG in tên ra màn hình. Chỉ in số chuỗi đã che và kiểm tra còn sót hay không.
Cũng xoá các tệp đối chứng control_*.page.txt nếu còn (chứa người viết đánh giá của app khác).
usage: python -I -X utf8 redact_reviewer_pii.py
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"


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
    v = {s, s.replace("=", "\\u003d"), s.replace("&", "\\u0026"), s.replace("=", "\\u003d").replace("&", "\\u0026")}
    return v


for f in sorted(RAW.glob("control_*.page.txt")):
    f.unlink()
    print("đã xoá", f.name)

total_files = total_strings = 0
for f in sorted(RAW.glob("app.getcolora.android_*.page.txt")):
    t = f.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"AF_initDataCallback\(\{key: 'ds:10', hash: '\d+', data:(.*?), sideChannel: \{\}\}\);</script>", t, re.S)
    if not m:
        continue
    try:
        b = json.loads(m.group(1))
    except Exception:  # noqa: BLE001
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
        continue
    new = t
    for s in sorted(secrets, key=len, reverse=True):
        for v in variants(s):
            new = new.replace(v, "REDACTED")
    still = [s for s in secrets if any(v in new for v in variants(s))]
    f.write_text(new, encoding="utf-8")
    total_files += 1
    total_strings += len(secrets)
    print(f.name, "| chuỗi đã che:", len(secrets), "| còn sót:", len(still))
print("tệp đã xử lý:", total_files, "| tổng chuỗi:", total_strings)
