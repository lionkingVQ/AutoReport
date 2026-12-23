"""Lược bỏ tên/username người viết đánh giá khỏi các trang App Store đã lưu (luật dữ liệu cá nhân).
Chỉ thay GIÁ TRỊ của các khoá chứa tên (reviewerName, dateAuthorText, userName, author trong ld+json),
không thay chuỗi toàn cục (tránh làm hỏng JSON). Sau đó đếm lần còn sót (không in tên).
usage: python -I -X utf8 scrub_pages.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AA = HERE.parents[4]
WEB = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios" / "web"

KEYS = ("reviewerName", "dateAuthorText", "userName")
VAL = r'"((?:[^"\\]|\\.)*)"'


def names_in(t):
    out = set()
    for k in KEYS:
        for m in re.finditer(r'"%s"\s*:\s*%s' % (k, VAL), t):
            v = m.group(1)
            if k == "dateAuthorText" and "·" in v:
                v = v.split("·", 1)[1]
            v = v.strip()
            if v and v not in ("null", "* null *"):
                out.add(v)
    for m in re.finditer(r'"author"\s*:\s*\{[^{}]*?"name"\s*:\s*%s' % VAL, t):
        out.add(m.group(1).strip())
    return out


# lời chào đầu phản hồi của nhà phát triển có thể chứa tên người dùng ("Hi <tên>, thank you ...")
GREET = re.compile(r"\b(Hi|Hello|Dear|Hey)\s+(?!there\b|all\b|everyone\b|team\b)[A-Za-z0-9_.\-]{5,40}(?=[,!])")


def scrub(t):
    for k in KEYS:
        t = re.sub(r'("%s"\s*:\s*)%s' % (k, VAL), r'\1"[đã lược]"', t)
    t = re.sub(r'("author"\s*:\s*\{[^{}]*?"name"\s*:\s*)%s' % VAL, r'\1"[đã lược]"', t)
    t = GREET.sub(r"\1 [đã lược]", t)
    # tên tác giả hiện trong DOM dựng sẵn: <span class="author svelte-...">TÊN</span>
    t = re.sub(r'(<span class="author[^"]*">)[^<]*(</span>)', r"\1[đã lược]\2", t)
    return t


def main():
    n_files = 0
    for p in sorted(WEB.glob("*.page.txt")):
        t = p.read_text(encoding="utf-8", errors="replace")
        names = names_in(t)
        t2 = scrub(t)
        # kiểm còn sót: tên xuất hiện dạng chuỗi JSON "NAME" hoặc sau dấu '·'
        resid = 0
        for s in names:
            if len(s) >= 4:
                resid += t2.count('"%s"' % s) + t2.count("· %s" % s)
        p.write_text(t2, encoding="utf-8")
        n_files += 1
        print(p.name, "tên lược:", len(names), "| còn sót (dạng chuỗi JSON):", resid)
    print("files:", n_files)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
