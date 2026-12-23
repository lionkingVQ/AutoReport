"""Sanity check on consolidated HTML output."""
import re
import os

path = 'Reports/Visual/global_visual_brand_20260416_5-markets-action-plan_2026-Q2.html'
with open(path, 'r', encoding='utf-8') as f:
    h = f.read()

print(f'File size: {os.path.getsize(path) // 1024} KB')
print(f'Total chars: {len(h)}')
print()

# 1. Structure balance
open_iframes = len(re.findall(r'<iframe', h))
close_iframes = len(re.findall(r'</iframe>', h))
print(f'iframes open={open_iframes}, close={close_iframes} -> {"OK" if open_iframes == close_iframes == 5 else "FAIL"}')

# 2. DOCTYPE + closing
has_doctype = h.startswith('<!DOCTYPE html>')
closes_html = h.rstrip().endswith('</html>')
print(f'DOCTYPE: {has_doctype}, </html> close: {closes_html}')

# 3. f-string leak check (outer shell only)
first_iframe_pos = h.find('<iframe')
outer = h[:first_iframe_pos]
# Look for {identifier} patterns that shouldn't be there
leaks = re.findall(r'\{[a-z_][a-z_0-9]*\}', outer)
print(f'f-string leaks in outer shell: {leaks if leaks else "none"}')

# 4. Tabs + summary
tab_order = re.findall(r'<button class="tab-btn[^"]*" data-tab="(\w+)"', h)
print(f'Tab nav order: {tab_order}')

# 5. Each srcdoc contains ~full HTML (has closing </html>)
srcdoc_count = h.count('srcdoc=')
closing_html_in_srcdoc = h.count('&lt;/html&gt;') + h.count('</html&gt;')
# Actually we used &quot; escaping + HTML escape &amp; but not &lt;&gt; — so </html> inside srcdoc is literal </html>
# Count total </html> occurrences: expect 5 (inside srcdocs) + 1 (outer closing) = 6
total_closing = len(re.findall(r'</html>', h))
print(f'srcdoc attributes: {srcdoc_count}, total </html> tags: {total_closing} (expect 6: 5 in srcdocs + 1 outer)')

# 6. Each srcdoc preview (first 80 chars to verify escaping)
print('\nSrcdoc samples (first 80 chars after srcdoc="):')
for m in re.finditer(r'data-market="(\w+)"[^>]*srcdoc="(.{0,80})', h):
    slug = m.group(1)
    preview = m.group(2).replace('\n', '\\n')
    print(f'  [{slug}] {preview}')

# 7. Check inner HTMLs have expected structure (each should have Mazii/brand marker)
for slug in ['jp', 'tw', 'id', 'vn', 'us']:
    # find srcdoc for that market
    m = re.search(rf'data-market="{slug}"[^>]*srcdoc="([^"]{{200,800}})', h)
    if m:
        sample = m.group(1)
        has_html_tag = '&lt;html' in sample or '<html' in sample or '<!DOCTYPE' in sample
        # We didn't escape <> so <html should be literal in srcdoc
        # But wait - it WILL be, because srcdoc attribute allows < and > unescaped, only " and & need escaping
        print(f'  [{slug}] sample starts with DOCTYPE/html: {has_html_tag}')
