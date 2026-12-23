"""Parse Raw Data/post_from_2025(in).csv.

File structure is pathological:
  - Each line is wrapped in OUTER quotes, inner quotes are doubled (""...""),
    then followed by hundreds of trailing `;` (Excel padding).
  - Vietnamese text is mojibake (cp1252/UTF-8 double-encoded).

Pipeline:
  1. Strip trailing `;`s
  2. Unwrap outer quote + unescape inner `""` → `"`
  3. Parse unwrapped row as CSV (id, user_id, title, content, created_at)
  4. ftfy.fix_text() to recover Vietnamese diacritics
  5. Strip HTML, normalize whitespace
"""
import csv, re, io, sys
from pathlib import Path
import ftfy

sys.stdout.reconfigure(encoding='utf-8')

SRC = Path("Raw Data/post_from_2025(in).csv")
DST = Path("Raw Data/_filtered/community_posts_2025_clean.csv")
DST.parent.mkdir(parents=True, exist_ok=True)

TRAIL_SEMI = re.compile(r';+\s*$')
HTML_TAG   = re.compile(r'<[^>]+>')
WS         = re.compile(r'\s+')

def unwrap_line(raw: str) -> str | None:
    """Strip trailing `;` padding, then unwrap outer quotes + unescape inner."""
    s = TRAIL_SEMI.sub('', raw.rstrip('\r\n'))
    if not s:
        return None
    # Handle rows that span multiple lines (content with embedded newlines)
    # by returning as-is; we'll collapse later.
    if s.startswith('"') and s.endswith('"'):
        inner = s[1:-1].replace('""', '"')
        return inner
    return s  # already bare (header format variants)

def main():
    # Read all lines, unwrap per-line, then re-join logical rows.
    # A logical row ends when we can parse exactly 5 CSV fields.
    with open(SRC, 'r', encoding='utf-8', errors='replace', newline='') as f:
        lines = f.readlines()

    # Each line in this file appears self-contained (Excel quoted whole record).
    unwrapped = []
    for ln in lines:
        u = unwrap_line(ln)
        if u is None:
            continue
        unwrapped.append(u)

    # Parse each unwrapped line as CSV
    rows_out = []
    bad = 0
    for idx, u in enumerate(unwrapped):
        try:
            fields = next(csv.reader(io.StringIO(u)))
        except Exception:
            bad += 1
            continue
        if len(fields) < 5:
            bad += 1
            continue
        if idx == 0 and fields[0].lower().strip() == 'id':
            continue  # header
        id_, uid, title, content, created = fields[0], fields[1], fields[2], fields[3], fields[4]
        title_fixed   = WS.sub(' ', ftfy.fix_text(title)).strip()
        content_fixed = HTML_TAG.sub(' ', ftfy.fix_text(content))
        content_fixed = WS.sub(' ', content_fixed).strip()
        rows_out.append([id_, uid, title_fixed, content_fixed, created])

    with open(DST, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id','user_id','title','content','created_at'])
        w.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows (skipped {bad}) -> {DST}")
    print("\n--- SAMPLE 10 ---")
    for r in rows_out[:10]:
        print(f"[{r[4]}] title={r[2][:60]!r} | content={r[3][:120]!r}")

if __name__ == '__main__':
    main()
