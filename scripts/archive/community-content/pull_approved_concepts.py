"""Pull các concepts có status = 'approved' từ Content distribution tab.

Output:
- List concepts ready to post: id, persona_name, community_topic, post_title, final_draft, schedule
- Check Personas tab cho access_key của user → có thể auto-post hoặc remind only

Usage:
    python scripts/pull_approved_concepts.py
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

PERSONAS_TAB = "Personas"
PERSONAS_HEADER_ROW = 7  # Row chứa headers


def get_personas_consent():
    """Đọc Personas tab → return dict {persona_id: {email, access_key}}."""
    sheet = open_sheet()
    ws = sheet.worksheet(PERSONAS_TAB)

    # Headers ở row 7
    headers = ws.row_values(PERSONAS_HEADER_ROW)
    # Data từ row 8 trở xuống
    all_data = ws.get_values(f"A{PERSONAS_HEADER_ROW + 1}:Z30")

    consent = {}
    for row in all_data:
        if len(row) < 2:
            continue
        # Col B = #, col C = Tên (theo inspect)
        try:
            persona_id = int(row[1]) if row[1].strip() else None
        except (ValueError, IndexError):
            continue
        if persona_id is None:
            continue

        # Map all fields
        record = dict(zip(headers, row))
        consent[persona_id] = {
            "name": record.get("Tên", "").strip(),
            "email": record.get("email", "").strip(),
            "access_key": record.get("access_key", "").strip(),
        }
    return consent


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    rows = ws.get_all_values()
    headers = rows[0]
    data_rows = rows[1:]

    # Filter approved
    approved = []
    for r_idx, row in enumerate(data_rows, 2):
        d = dict(zip(headers, row))
        if d.get("status", "").strip().lower() == "approved":
            d["_sheet_row"] = r_idx
            approved.append(d)

    if not approved:
        print("Không có concept nào status = 'approved'.")
        print("\nCheck status hiện tại trong sheet:")
        statuses = {}
        for row in data_rows:
            d = dict(zip(headers, row))
            s = d.get("status", "(empty)")
            statuses[s] = statuses.get(s, 0) + 1
        for s, c in statuses.items():
            print(f"  - {s}: {c}")
        return

    print(f"Found {len(approved)} approved concept(s):\n")

    # Get consent info
    consent = get_personas_consent()

    for c in approved:
        persona_id = int(c["persona_id"])
        user_consent = consent.get(persona_id, {})
        has_access_key = bool(user_consent.get("access_key"))

        print(f"{'=' * 70}")
        print(f"ID: {c['id']}  |  Sheet row: {c['_sheet_row']}")
        print(f"User: #{persona_id} {c['persona_name']} ({c['cohort']})")
        print(f"Schedule: {c['date_rec']} {c['time_rec']}")
        print(f"Community topic: {c['community_topic']}")
        print(f"Post title: {c['post_title']}")
        print(f"Char count: {c['char_count']}")
        print(f"Final draft preview:")
        preview = c['final_draft'][:200].replace("\n", " ⏎ ")
        print(f"  {preview}{'...' if len(c['final_draft']) > 200 else ''}")
        print(f"\nUser consent:")
        print(f"  Email: {user_consent.get('email') or '(chưa fill)'}")
        if has_access_key:
            print(f"  Access key: ✓ filled (auto-post OK)")
        else:
            print(f"  Access key: ✗ chưa fill → Mazii chỉ remind user tự post")
        print()


if __name__ == "__main__":
    main()
