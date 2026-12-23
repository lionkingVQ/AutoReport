"""Push concept drafts từ folder local lên Content distribution tab.

Phase 1 pilot: Push 5 concepts của Minh Anh.

Usage:
    python scripts/push_concepts_to_sheet.py
"""
import io
import re
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB, CONCEPTS_HEADERS

REPO_ROOT = Path(__file__).resolve().parent.parent
USERS_DIR = REPO_ROOT / "references" / "community-content" / "users"


# === Concept metadata ===
# Mapping per concept: file path, sequence, pillar, topic_id, hook_angle, engagement_target, date_rec, time_rec
# Date/time được extract từ Behavior Model trong profile.md (life-driven timing)
# Pillar + topic_id mapping với Content direction tab Row 13 (Minh Anh — Sample post angles)

# Launch model: 1-week cluster (06-15/05/2026) — anh's preference 04/05/2026
# Trade-off: ngắn hơn life-driven 6-month arc nhưng practical cho launch ngay
# Variety achieved bằng: edit identifier + score + tool reference (không lặp)
MINH_ANH_CONCEPTS = [
    {
        "id": "minh-anh-01",
        "persona_id": 1,
        "persona_name": "Minh Anh",
        "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre",
        "topic_id": "JP-09",  # Vocab kinh tế
        "concept_name": "n2-resource-ask",
        "sequence": 1,
        "concept_file": "du-hoc-nhat/minh-anh/02-n2-resource-ask.md",
        "hook_angle": "ask",
        "engagement_target": "comment",
        "date_rec": "2026-05-06",  # Thứ 4 (06/05) — opener establish profile
        "time_rec": "20:30",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "Mock N2 78/180, em yếu vocab kinh tế quá huhu",
    },
    {
        "id": "minh-anh-02",
        "persona_id": 1,
        "persona_name": "Minh Anh",
        "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre",
        "topic_id": "JP-12",  # Lộ trình MEXT
        "concept_name": "timeline-6months-tag",
        "sequence": 2,
        "concept_file": "du-hoc-nhat/minh-anh/04-timeline-6months-tag.md",
        "hook_angle": "tag-mechanic",
        "engagement_target": "comment",
        "date_rec": "2026-05-08",  # Thứ 6 — hành trình share + tag peer
        "time_rec": "20:00",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "6 tháng N3 → N2, ace nào cùng đợt MEXT 2027 tag tên xuống nha",
    },
    {
        "id": "minh-anh-03",
        "persona_id": 1,
        "persona_name": "Minh Anh",
        "cohort": "du-hoc-nhat",
        "pillar": "Life in JP",
        "topic_id": "LJ-01",  # Du học MEXT
        "concept_name": "research-plan-ask",
        "sequence": 3,
        "concept_file": "du-hoc-nhat/minh-anh/01-research-plan-ask.md",
        "hook_angle": "ask",
        "engagement_target": "comment",
        "date_rec": "2026-05-11",  # Chủ Nhật — ask senior research plan
        "time_rec": "21:00",
        "community_topic": "Du Học Nhật Bản",
        "post_title": "Stuck 研究計画書 cho MEXT 2027 — xin lời khuyên với ạ",
    },
    {
        "id": "minh-anh-04",
        "persona_id": 1,
        "persona_name": "Minh Anh",
        "cohort": "du-hoc-nhat",
        "pillar": "JLPT Pre",
        "topic_id": "JP-13",  # Resources
        "concept_name": "flashcard-deck-setup",
        "sequence": 4,
        "concept_file": "du-hoc-nhat/minh-anh/05-flashcard-deck-setup.md",
        "hook_angle": "utility",
        "engagement_target": "save",
        "date_rec": "2026-05-13",  # Thứ 4 — utility share (cuối tuần lower noise)
        "time_rec": "20:00",
        "community_topic": "Học Tiếng Nhật",
        "post_title": "4 deck flashcard Mazii của em — ace ngành chuyên môn vào trao đổi nha",
    },
    {
        "id": "minh-anh-05",
        "persona_id": 1,
        "persona_name": "Minh Anh",
        "cohort": "du-hoc-nhat",
        "pillar": "Motivation",
        "topic_id": "MO-04",  # Plan ôn 12 tháng
        "concept_name": "vulnerability-12months",
        "sequence": 5,
        "concept_file": "du-hoc-nhat/minh-anh/03-vulnerability-12months.md",
        "hook_angle": "vulnerability",
        "engagement_target": "comment",
        "date_rec": "2026-05-15",  # Thứ 6 — emotional spike close
        "time_rec": "20:30",
        "community_topic": "Góc Chia Sẻ",
        "post_title": "Tâm sự — còn 6 tháng nộp MEXT mà em đè áp lực thật sự",
    },
]


def extract_final_draft(concept_path: Path) -> str:
    """Extract text từ section '## Final draft' trong concept .md file."""
    content = concept_path.read_text(encoding="utf-8")

    # Find "## Final draft" header
    pattern = r"##\s+Final draft\s*\n+(.*?)(?=\n##\s|\Z)"
    match = re.search(pattern, content, re.DOTALL)
    if not match:
        raise ValueError(f"Cannot find '## Final draft' section in {concept_path}")

    raw = match.group(1).strip()

    # Remove blockquote markers "> " at start of each line
    lines = raw.split("\n")
    cleaned = []
    for line in lines:
        if line.startswith("> "):
            cleaned.append(line[2:])
        elif line.strip() == ">":
            cleaned.append("")
        else:
            cleaned.append(line)

    text = "\n".join(cleaned).strip()
    # Collapse multiple blank lines into 2 (paragraph break)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def get_existing_ids(ws) -> set:
    """Get existing IDs trong sheet để skip duplicate."""
    col_a = ws.col_values(1)
    return set(col_a[1:])  # skip header


def build_row(concept: dict) -> list:
    """Build 22-col row từ concept metadata + final draft text."""
    concept_path = USERS_DIR / concept["concept_file"]
    if not concept_path.exists():
        raise FileNotFoundError(f"Concept file missing: {concept_path}")

    final_draft = extract_final_draft(concept_path)

    row = [
        concept["id"],                # A: id
        concept["persona_id"],        # B: persona_id
        concept["persona_name"],      # C: persona_name
        concept["cohort"],            # D: cohort
        concept["pillar"],            # E: pillar
        concept["topic_id"],          # F: topic_id
        concept["concept_name"],      # G: concept_name
        concept["sequence"],          # H: sequence
        final_draft,                  # I: final_draft
        len(final_draft),             # J: char_count (compute locally — formula bị lỗi do Sheet locale VN)
        concept["hook_angle"],        # K: hook_angle
        concept["engagement_target"], # L: engagement_target
        concept["date_rec"],          # M: date_rec
        concept["time_rec"],          # N: time_rec
        "draft",                      # O: status (initial)
        "",                           # P: user_reviewed_at
        "",                           # Q: posted_at
        "",                           # R: link_to_post
        "",                           # S: comments
        "",                           # T: saves
        "",                           # U: likes
        "",                           # V: notes
        concept.get("community_topic", ""),  # W: community_topic (Mazii Community in-app)
        concept.get("post_title", ""),       # X: post_title (user tự đặt)
    ]
    return row


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    existing_ids = get_existing_ids(ws)
    print(f"Found {len(existing_ids)} existing rows in '{CONCEPTS_TAB}' tab")

    rows_to_push = []
    for concept in MINH_ANH_CONCEPTS:
        if concept["id"] in existing_ids:
            print(f"  [skip] {concept['id']} already exists — skipping")
            continue
        try:
            row = build_row(concept)
            rows_to_push.append((concept["id"], row))
        except Exception as e:
            print(f"  [error] {concept['id']}: {e}")

    if not rows_to_push:
        print("\nNo new rows to push. Done.")
        return

    # Batch append rows
    print(f"\nPushing {len(rows_to_push)} concept(s):")
    rows_data = [r[1] for r in rows_to_push]
    ws.append_rows(rows_data, value_input_option="USER_ENTERED")

    for concept_id, _ in rows_to_push:
        print(f"  [+] {concept_id}")

    print(f"\nDone. {len(rows_to_push)} concept(s) pushed.")
    print(f"View: https://docs.google.com/spreadsheets/d/{ws.spreadsheet.id}/edit#gid={ws.id}")
    print(f"\nNext step: anh review trong sheet → đổi status sang 'pending review' → forward Minh Anh")


if __name__ == "__main__":
    main()
