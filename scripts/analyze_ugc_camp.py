"""Analyze Mazii UGC camp 11/05-31/05/2026 — cutoff 26/05/2026 23:59.

Parses the Google Sheet markdown dump (Form UGC VN + Form Affiliate + Form UGC ID),
produces per-market report (VN gộp + ID).
"""
import json
import re
import sys
import io
from datetime import datetime
from statistics import median

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

DUMP_PATH = r'C:\Users\HP\.claude\projects\c--Users-HP-Documents-mazii-strategy\7517d7a0-bb5e-4965-9343-386ca4825157\tool-results\mcp-claude_ai_Google_Drive-read_file_content-1779845108294.txt'

CUTOFF = datetime(2026, 5, 26, 23, 59, 59)
CAMP_START = datetime(2026, 5, 11)


def parse_dump():
    with open(DUMP_PATH, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['fileContent'].split('\n')


def split_row(line):
    """Split a markdown table row into cells (strip pipes + outer whitespace)."""
    if not line.startswith('|'):
        return None
    # Strip leading and trailing pipes, then split
    inner = line.strip()
    if inner.startswith('|'):
        inner = inner[1:]
    if inner.endswith('|'):
        inner = inner[:-1]
    cells = [c.strip() for c in inner.split('|')]
    return cells


def parse_dt(s):
    """Parse '08/05/2026 8:52:36' -> datetime."""
    s = s.strip()
    if not s:
        return None
    for fmt in ('%d/%m/%Y %H:%M:%S', '%d/%m/%Y %H:%M', '%d/%m/%Y'):
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def parse_int(s):
    """Parse view count — may contain ',' or '.' as thousand separators or be empty."""
    if s is None:
        return None
    s = s.strip().replace(',', '').replace('.', '').replace(' ', '')
    if not s:
        return None
    try:
        return int(s)
    except ValueError:
        try:
            return int(float(s))
        except ValueError:
            return None


def normalize_phone(p):
    """Strip leading 0 + country code for dedup."""
    if not p:
        return ''
    s = re.sub(r'[^\d]', '', p)
    # Strip Vietnam country code 84 or Indonesia 62
    for cc in ('84', '62'):
        if s.startswith(cc):
            s = s[len(cc):]
            break
    # Strip leading zero
    s = s.lstrip('0')
    return s


def parse_form(lines, header_idx, n_cols):
    """Parse rows after header_idx (skip separator at header_idx+1) until empty line or column-count mismatch."""
    rows = []
    i = header_idx + 2
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            break
        cells = split_row(line)
        if cells is None:
            break
        # tolerate slight mismatch — pad/truncate
        if len(cells) < n_cols:
            cells = cells + [''] * (n_cols - len(cells))
        rows.append(cells)
        i += 1
    return rows


def date_str(dt):
    return dt.strftime('%d/%m')


def main():
    lines = parse_dump()

    # ID form: header L0, separator L1, data starts L2
    # VN form: header L20
    # Aff form: header L285
    id_rows = parse_form(lines, 0, 12)
    vn_rows = parse_form(lines, 20, 14)
    aff_rows = parse_form(lines, 285, 13)

    print(f'Parsed: ID={len(id_rows)}, VN-UGC={len(vn_rows)}, Affiliate={len(aff_rows)}', file=sys.stderr)

    # === Normalize into common schema ===
    # ID columns: 0=ts, 1=name, 2=phone, 3=email, 4=link, 5=bank, 6=cccd, 7=cccd_img, 8=closing_time, 9=view, 10=mail_status, 11=reward
    # VN columns: 0=ts, 1=name, 2=phone, 3=link, 4=bank, 5=email, 6=cccd_img, 7=cccd, 8=closing_time, 9=view, 10=mail_status, 11=payment, 12=tinh_trang_video, 13=col1
    # Aff: 0=ts, 1=name, 2=aff_code, 3=phone, 4=email, 5=link, 6=bank, 7=cccd, 8=cccd_img, 9=closing_time, 10=view, 11=mail_status, 12=reward

    def is_error_marker(s):
        """True if value in view column is a textual error note (cút, lỗi, sai link, etc.)."""
        if not s:
            return False
        sl = s.lower()
        markers = ['cút', 'lỗi', 'sai link', 'nhầm link', 'facebook', 'sai', 'nhầm']
        # Don't flag pure numbers or >XXXX style
        if s.replace(',', '').replace('.', '').replace(' ', '').lstrip('>').isdigit():
            return False
        return any(m in sl for m in markers)

    def norm_id(r):
        raw_view = r[9] if len(r) > 9 else ''
        return {
            'ts': parse_dt(r[0]),
            'ts_raw': r[0],
            'name': r[1],
            'phone': r[2],
            'phone_norm': normalize_phone(r[2]),
            'email': r[3].lower().strip(),
            'link': r[4],
            'view': parse_int(raw_view),
            'view_raw': raw_view,
            'is_error_note': is_error_marker(raw_view),
            'mail_status': r[10].strip() if len(r) > 10 else '',
            'tinh_trang_video': None,  # ID does not have this column
            'source': 'ID',
        }

    def norm_vn(r):
        tt = r[12].strip() if len(r) > 12 else ''
        raw_view = r[9] if len(r) > 9 else ''
        return {
            'ts': parse_dt(r[0]),
            'ts_raw': r[0],
            'name': r[1],
            'phone': r[2],
            'phone_norm': normalize_phone(r[2]),
            'email': r[5].lower().strip(),
            'link': r[3],
            'view': parse_int(raw_view),
            'view_raw': raw_view,
            'is_error_note': is_error_marker(raw_view),
            'mail_status': r[10].strip() if len(r) > 10 else '',
            'tinh_trang_video': tt,
            'source': 'VN-UGC',
        }

    def norm_aff(r):
        raw_view = r[10] if len(r) > 10 else ''
        return {
            'ts': parse_dt(r[0]),
            'ts_raw': r[0],
            'name': r[1],
            'phone': r[3],
            'phone_norm': normalize_phone(r[3]),
            'email': r[4].lower().strip(),
            'link': r[5],
            'view': parse_int(raw_view),
            'view_raw': raw_view,
            'is_error_note': is_error_marker(raw_view),
            'mail_status': r[11].strip() if len(r) > 11 else '',
            'tinh_trang_video': None,  # Affiliate does not have this column
            'source': 'Affiliate',
        }

    id_all = [norm_id(r) for r in id_rows]
    vn_all = [norm_vn(r) for r in vn_rows]
    aff_all = [norm_aff(r) for r in aff_rows]

    # === Filter: cutoff ≤ 26/05 23:59 and ts is valid ===
    def in_range(rec):
        return rec['ts'] is not None and rec['ts'] <= CUTOFF

    # Remove pre-camp test rows: VN 07/05 + ID 08/05 (these are < CAMP_START)
    def is_pre_camp(rec):
        return rec['ts'] is not None and rec['ts'] < CAMP_START

    id_in = [r for r in id_all if in_range(r) and not is_pre_camp(r)]
    vn_in = [r for r in vn_all if in_range(r) and not is_pre_camp(r)]
    aff_in = [r for r in aff_all if in_range(r) and not is_pre_camp(r)]

    id_pre = [r for r in id_all if is_pre_camp(r)]
    vn_pre = [r for r in vn_all if is_pre_camp(r)]
    aff_pre = [r for r in aff_all if is_pre_camp(r)]

    print(f'After filter: ID={len(id_in)} (excluded {len(id_pre)} pre-camp), '
          f'VN-UGC={len(vn_in)} (excluded {len(vn_pre)}), '
          f'Affiliate={len(aff_in)} (excluded {len(aff_pre)})',
          file=sys.stderr)

    # === VN = VN-UGC + Affiliate gộp ===
    vn_combined = vn_in + aff_in

    # ---------- VN SECTION ----------
    print('# Báo cáo Camp UGC Mazii "Người trong cộng đồng JLPT"')
    print()
    print('> **Camp:** 11/05 - 31/05/2026 | **Cutoff dữ liệu:** 26/05/2026 23:59 | **Loại pre-camp:** 4 row VN 07/05 + 1 row ID 08/05')
    print('>')
    print('> **Lưu ý loại trừ sum view:** 4 submission VN có ghi chú lỗi rõ ("cút", "video lỗi", "gửi sai link", "gửi nhầm link facebook") được loại khỏi sum view nhưng vẫn đếm vào total submit. Mã hoá qua cột "Tình trạng video"/"Cột 1" trong Form UGC VN.')
    print()
    print('---')
    print()

    # --- VN Section 1: Total ---
    print('## VN (Form UGC VN + Form Affiliate gộp)')
    print()
    print('### 1. Tổng số lượng video ≤ 26/05')
    print()
    total_vn = len(vn_combined)

    # "Tình trạng video" — chỉ Form VN có. Affiliate không có.
    # Quy ước: phân loại theo cột tinh_trang_video của VN-UGC only.
    # Aff = unknown (không có cột).
    vn_ugc_in = [r for r in vn_combined if r['source'] == 'VN-UGC']
    aff_only = [r for r in vn_combined if r['source'] == 'Affiliate']

    def classify_vn(rec):
        """Classify VN-UGC row by 'tinh_trang_video' column."""
        tt = (rec['tinh_trang_video'] or '').lower().strip()
        if not tt:
            return 'empty'
        # Negative markers
        neg_kw = ['ko hợp lệ', 'không hợp lệ', 'cút', 'lỗi', 'sai link', 'nhầm link',
                  'sai', 'nhầm', 'fail', 'không đạt', 'ko đạt']
        # Positive markers
        pos_kw = ['hợp lệ', 'đạt', 'ok', 'pass', 'valid']
        for kw in neg_kw:
            if kw in tt:
                return 'invalid'
        for kw in pos_kw:
            if kw in tt:
                return 'valid'
        return 'other'

    # Show distinct values of tinh_trang_video
    distinct_tt = sorted(set((r['tinh_trang_video'] or '').strip() for r in vn_ugc_in))
    print(f'> **Phân loại theo cột "Tình trạng video" (Form UGC VN — Form Affiliate không có cột này)**')
    print(f'> Distinct values: {distinct_tt}', file=sys.stderr)

    cls_counts = {'valid': 0, 'invalid': 0, 'empty': 0, 'other': 0}
    invalid_examples = []
    for r in vn_ugc_in:
        c = classify_vn(r)
        cls_counts[c] += 1
        if c == 'invalid':
            invalid_examples.append((r['ts_raw'], r['name'], r['tinh_trang_video'], r['view']))

    n_valid = cls_counts['valid']
    n_invalid = cls_counts['invalid']
    n_empty = cls_counts['empty'] + cls_counts['other']
    n_aff = len(aff_only)

    print(f'- Total submit (VN UGC + Affiliate): **{total_vn}** (Form UGC VN: {len(vn_ugc_in)}, Form Affiliate: {n_aff})')
    print(f'- Hợp lệ (theo cột "Tình trạng video", chỉ tính Form VN): **{n_valid}**')
    print(f'- Không hợp lệ (theo cột "Tình trạng video"): **{n_invalid}**')
    print(f'- Trống / chưa rà (Form VN): **{n_empty}**')
    print(f'- Form Affiliate (không có cột phân loại): **{n_aff}**')
    pass_rate_vn = (n_valid / (n_valid + n_invalid) * 100) if (n_valid + n_invalid) > 0 else 0
    print(f'- **Pass rate** (Form VN, hợp lệ / (hợp lệ + không hợp lệ)): **{pass_rate_vn:.1f}%**')
    print()

    # --- VN Section 2: Video quality (view > 0) ---
    print('### 2. Chất lượng video (chỉ row có view > 0)')
    print()

    def stats(vs):
        if not vs:
            return (0, 0, 0, 0, '-', '-')
        n = len(vs)
        s = sum(vs)
        mean = s / n
        med = median(vs)
        mn = min(vs)
        mx = max(vs)
        # p25, p75
        sv = sorted(vs)
        def pct(p):
            k = (len(sv) - 1) * p / 100
            f = int(k)
            c = min(f + 1, len(sv) - 1)
            return sv[f] + (sv[c] - sv[f]) * (k - f)
        p25 = pct(25)
        p75 = pct(75)
        return (n, s, mean, med, f'{mn} – {mx}', f'{p25:.0f} / {p75:.0f}')

    # Error-noted rows = view column contains textual error marker (cút / lỗi / sai link / nhầm link)
    # These rows are ALREADY excluded from view stats since view=None when not parseable.
    # But we report the count explicitly.
    def is_error_noted(rec):
        return rec.get('is_error_note', False)

    # All view > 0 (error-noted rows are auto-excluded since view=None)
    all_views = [r['view'] for r in vn_combined if r['view'] and r['view'] > 0]
    valid_views = [r['view'] for r in vn_ugc_in if classify_vn(r) == 'valid' and r['view'] and r['view'] > 0]
    invalid_views = [r['view'] for r in vn_ugc_in if classify_vn(r) == 'invalid' and r['view'] and r['view'] > 0]
    # Affiliate views (no classification)
    aff_views = [r['view'] for r in aff_only if r['view'] and r['view'] > 0]

    print('| Phân loại | N | Sum view | Mean | Median | Min – Max | P25 / P75 |')
    print('|---|---:|---:|---:|---:|---:|---:|')
    for label, vs in [('All (Form VN + Aff)', all_views),
                      ('Hợp lệ (Form VN)', valid_views),
                      ('Không hợp lệ (Form VN)', invalid_views),
                      ('Affiliate (không phân loại)', aff_views)]:
        n, s, mean, med, rng, p2575 = stats(vs)
        if n == 0:
            print(f'| {label} | 0 | 0 | - | - | - | - |')
        else:
            print(f'| {label} | {n} | {s:,} | {mean:,.0f} | {med:,.0f} | {rng} | {p2575} |')
    print()
    # Count error-noted rows across VN combined
    err_rows = [r for r in vn_combined if is_error_noted(r)]
    print(f'> **Error-noted rows loại khỏi sum view (cột view chứa text như "cút", "video lỗi", "gửi sai link", "gửi nhầm link facebook" — vẫn đếm total submit):** {len(err_rows)} row')
    if err_rows:
        for r in err_rows:
            print(f'>   - {r["ts_raw"]} | {r["name"]} | source={r["source"]} | view_raw="{r["view_raw"]}" | tinh_trang_video="{r.get("tinh_trang_video") or "-"}"')
    if invalid_examples:
        print(f'> *(Tham chiếu)* Một số marker "không hợp lệ" trong cột Tình trạng video Form VN:')
        seen = set()
        for ts, name, tt, v in invalid_examples[:8]:
            key = (tt or '').lower()
            if key in seen:
                continue
            seen.add(key)
            print(f'> - {ts} | {name} | "{tt}" | view={v}')
    print()

    # --- VN Section 3: Creator growth by day ---
    print('### 3. Tăng trưởng creator theo ngày (11/05 – 26/05)')
    print()
    # Creator key = phone_norm (or email if phone empty)
    def creator_key(r):
        return r['phone_norm'] or r['email'] or r['name']

    days = []
    d = CAMP_START
    while d <= CUTOFF:
        days.append(d.date())
        d = datetime(d.year, d.month, d.day) + (datetime(2026, 5, 12) - datetime(2026, 5, 11))

    seen_creators = set()
    cumulative = 0
    print('| Ngày | Creator mới | Cumulative creator | Unique creator submit trong ngày |')
    print('|---|---:|---:|---:|')
    total_new = 0
    for day in days:
        day_rows = [r for r in vn_combined if r['ts'] and r['ts'].date() == day]
        day_creators = set(creator_key(r) for r in day_rows)
        new_creators = day_creators - seen_creators
        seen_creators.update(new_creators)
        cumulative = len(seen_creators)
        unique_today = len(day_creators)
        total_new += len(new_creators)
        if day_rows or new_creators:
            print(f'| {day.strftime("%d/%m")} | {len(new_creators)} | {cumulative} | {unique_today} |')
    print()
    print(f'> Tổng creator unique (≤26/05): **{cumulative}** | Total submit: **{total_vn}** | Avg submit/creator: **{total_vn/cumulative:.2f}**')
    print()

    # --- VN Section 4: Video by day ---
    print('### 4. Số lượng video theo ngày')
    print()
    print('| Ngày | Video/ngày | Cumulative video |')
    print('|---|---:|---:|')
    cum_v = 0
    for day in days:
        cnt = sum(1 for r in vn_combined if r['ts'] and r['ts'].date() == day)
        cum_v += cnt
        if cnt > 0 or cum_v > 0:
            print(f'| {day.strftime("%d/%m")} | {cnt} | {cum_v} |')
    print()

    # ---------- ID SECTION ----------
    print('---')
    print()
    print('## ID (Form UGC ID)')
    print()
    print('### 1. Tổng số lượng video ≤ 26/05')
    print()

    # ID classification by 'mail_status' (Trạng thái mail)
    def classify_id(rec):
        ms = (rec['mail_status'] or '').lower().strip()
        if not ms:
            return 'empty'
        if 'ko hợp lệ' in ms or 'không hợp lệ' in ms:
            return 'invalid_mail'
        if 'thông báo' in ms or 'thong bao' in ms:
            return 'mail_thongbao'
        if 'hợp lệ' in ms:
            return 'valid_mail'
        return 'other'

    id_cls = {'valid_mail': 0, 'mail_thongbao': 0, 'invalid_mail': 0, 'empty': 0, 'other': 0}
    for r in id_in:
        id_cls[classify_id(r)] += 1
    distinct_id_status = sorted(set((r['mail_status'] or '').strip() for r in id_in))
    print(f'Distinct mail_status ID: {distinct_id_status}', file=sys.stderr)

    print(f'- Total submit: **{len(id_in)}**')
    print(f'- Hợp lệ (Đã gửi mail hợp lệ): **{id_cls["valid_mail"]}**')
    print(f'- Mail thông báo: **{id_cls["mail_thongbao"]}**')
    print(f'- Không hợp lệ (Đã gửi mail ko hợp lệ): **{id_cls["invalid_mail"]}**')
    print(f'- Trống / chưa rà: **{id_cls["empty"] + id_cls["other"]}**')
    print()

    # --- ID Section 2: Video quality ---
    print('### 2. Chất lượng video (chỉ row có view > 0)')
    print()
    print('| Phân loại | N | Sum view | Mean | Median | Min – Max |')
    print('|---|---:|---:|---:|---:|---:|')
    id_all_views = [r['view'] for r in id_in if r['view'] and r['view'] > 0]
    id_valid_views = [r['view'] for r in id_in if classify_id(r) == 'valid_mail' and r['view'] and r['view'] > 0]
    id_invalid_views = [r['view'] for r in id_in if classify_id(r) == 'invalid_mail' and r['view'] and r['view'] > 0]
    id_thongbao_views = [r['view'] for r in id_in if classify_id(r) == 'mail_thongbao' and r['view'] and r['view'] > 0]
    id_err = [r for r in id_in if r.get('is_error_note')]

    for label, vs in [('All', id_all_views),
                      ('Hợp lệ mail', id_valid_views),
                      ('Mail thông báo', id_thongbao_views),
                      ('Không hợp lệ mail', id_invalid_views)]:
        n, s, mean, med, rng, _ = stats(vs)
        if n == 0:
            print(f'| {label} | 0 | 0 | - | - | - |')
        else:
            print(f'| {label} | {n} | {s:,} | {mean:,.0f} | {med:,.0f} | {rng} |')
    print()
    print(f'> **Error-noted rows ID loại khỏi sum view:** {len(id_err)} row')
    for r in id_err:
        print(f'>   - {r["ts_raw"]} | {r["name"]} | view_raw="{r["view_raw"]}" | mail_status="{r["mail_status"]}"')
    print()

    # --- ID Section 3: Creator growth ---
    print('### 3. Tăng trưởng creator theo ngày')
    print()
    print('| Ngày | Creator mới | Cumulative creator | Unique creator/ngày |')
    print('|---|---:|---:|---:|')
    id_seen = set()
    id_cum = 0
    for day in days:
        day_rows = [r for r in id_in if r['ts'] and r['ts'].date() == day]
        day_creators = set(creator_key(r) for r in day_rows)
        new_c = day_creators - id_seen
        id_seen.update(new_c)
        id_cum = len(id_seen)
        if day_rows or len(new_c) > 0:
            print(f'| {day.strftime("%d/%m")} | {len(new_c)} | {id_cum} | {len(day_creators)} |')
    print()
    print(f'> Tổng creator ID unique (≤26/05): **{id_cum}** | Total submit: **{len(id_in)}** | Avg submit/creator: **{len(id_in)/id_cum if id_cum else 0:.2f}**')
    print()

    # --- ID Section 4: Video by day ---
    print('### 4. Số lượng video theo ngày')
    print()
    print('| Ngày | Video/ngày | Cumulative |')
    print('|---|---:|---:|')
    id_cum_v = 0
    for day in days:
        cnt = sum(1 for r in id_in if r['ts'] and r['ts'].date() == day)
        id_cum_v += cnt
        if cnt > 0 or id_cum_v > 0:
            print(f'| {day.strftime("%d/%m")} | {cnt} | {id_cum_v} |')
    print()

    # === Assumptions summary ===
    print('---')
    print()
    print('## Ghi chú & Assumptions')
    print()
    print('- **VN gộp** = Form UGC VN + Form Affiliate. Form Affiliate KHÔNG có cột "Tình trạng video" → các submission Affiliate không tham gia phân loại hợp lệ/không hợp lệ, vẫn đếm trong total submit.')
    print('- **Pass rate VN** chỉ tính trên Form UGC VN (có cột phân loại).')
    print('- **Phân loại "không hợp lệ"** trong cột "Tình trạng video" gồm các marker: `ko hợp lệ`, `không hợp lệ`, `cút`, `video lỗi`, `gửi sai link`, `gửi nhầm link facebook`. **Phân loại "hợp lệ"** gồm marker: `hợp lệ`, `đạt`, `ok`, `pass`, `valid`.')
    print('- **Error-noted rows** (4 marker: "cút", "video lỗi", "gửi sai link", "gửi nhầm link facebook") loại khỏi sum view nhưng vẫn đếm total submit.')
    print('- **Creator key** = phone đã normalize (strip leading 0 + country code 84/62). Fallback: email → name. Cùng 1 creator gửi nhiều video chỉ tính 1 lần trong cumulative creator.')
    print('- **Pre-camp test loại trừ:** 4 row VN ngày 07/05 + 1 row ID ngày 08/05 (test trước camp).')
    print('- **ID Form không có cột "Tình trạng video"** → dùng cột "Trạng thái mail" để phân loại (`Đã gửi mail hợp lệ` / `Đã gửi mail ko hợp lệ` / `Đã gửi mail thông báo`).')


if __name__ == '__main__':
    main()
