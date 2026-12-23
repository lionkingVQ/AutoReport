"""Transform concepts (105 rows) per Mazii Community voice rules → write to v2 cols.

- Mechanical fixes (apply ALL 105 rows):
  - Vocab swap: flashcard/bộ thẻ/deck → sổ tay; mock → thi thử; grammar → ngữ pháp;
    desk → thư mục; panic → hoảng; template → mẫu
  - Title: replace em-dash —, replace → with =>, remove "buddy mazii"
  - Body: remove "buddy mazii", replace "Hi ace/mn" → "Chào ace/mn", replace
    "sách app gì cũng được" → "sách gì cũng được", replace "ib em"/"DM em" → "comment xuống"
- Reviewed rows (28): also apply per-row overrides hardcoded từ Leader MKT review.

Output: write v2 cols (post_title_v2, final_draft_v2, change_notes) lên sheet.
"""
import io
import json
import re
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

DUMP = Path(__file__).resolve().parent.parent / "Raw Data" / "_filtered" / "concepts_full_dump.json"

# === Per-row reviewed overrides (28 row) ===
# Key = sheet row number. Value = dict với title (str), body_patches (list[(old, new)]), notes (str)
# Title None = giữ mechanical-fixed title. body_patches áp dụng SAU mechanical pass.
REVIEWED_OVERRIDES = {
    2: {
        "title": "Tài liệu N2 chuyên ngành Business hộ em với ace ơi, em hơi đuối khúc đọc hiểu :((",
        "body_patches": [
            ("(sách app gì cũng được)", "(sách gì cũng được)"),
            ("ace nào đang dùng flashcard Mazii có chia deck cho từ chuyên ngành chưa ạ", "ace nào đang dùng sổ tay Mazii có chia thư mục cho từ chuyên ngành chưa ạ"),
            ("em chưa biết chia sao cho hiệu quả. Em cảm ơn ace, hứa khi nào đậu MEXT em vào share kinh nghiệm lại với cả nhà :v", "em chưa biết chia sao cho hiệu quả. Em cảm ơn ace nhìu :v"),
            ("Mock N2", "Thi thử N2"),
        ],
        "notes": "B2 (sách app→sách gì cũng được), C (flashcard→sổ tay, deck→thư mục, mock→thi thử), D2 (bỏ câu hứa)",
    },
    3: {
        "title": "13 tháng từ N3 lên N2 có kịp ko ạ, ace cho e xin ít động lực vs =((((",
        "body_patches": [
            ("bộ thẻ Mazii", "sổ tay Mazii"),
            ("em làm mock fix chỗ yếu", "em làm thi thử fix chỗ yếu"),
            ("bạn nào đang cùng đợt N2 N3 đang ôn comment 'em' xuống dưới đi mình theo dõi tiến độ nhau cho không ai bỏ cuộc giữa chừng nha :))", "ace nào cùng đợt MEXT 2027 đang ôn tới đâu rồi, share xuống cmt đi mình cùng theo dõi tiến độ nhau cho không ai bỏ cuộc giữa chừng nha :))"),
        ],
        "notes": "A2 (tiêu đề tự nhiên hơn), C (bộ thẻ→sổ tay, mock→thi thử), D5 (bỏ tag-mechanic 'cmt em')",
    },
    5: {
        "title": None,
        "body_patches": [
            ("flashcard", "sổ tay"),
            ("Flashcard", "Sổ tay"),
            ("bộ thẻ", "sổ tay"),
            ("Bộ thẻ", "Sổ tay"),
            ("desk", "thư mục"),
            ("Desk", "Thư mục"),
        ],
        "notes": "C (flashcard→sổ tay, desk→thư mục)",
    },
    6: {
        "title": "Còn mỗi 6 tháng để nộp MEXT mà chưa chắc đậu N2 em áp lực quá hic",
        "body_patches": [],
        "notes": "A2 (tiêu đề tự nhiên hơn)",
    },
    7: {
        "title": "Cho em hỏi cách phân biệt ~とともに vs ~につれて ace khai sáng giúp em vs",
        "body_patches": [
            ("hứa khi nào pass N2 ", ""),
            ("em hứa", "em "),
        ],
        "notes": "A2 (tiêu đề tự nhiên), D2 (bỏ câu hứa pass N2)",
    },
    8: {
        "title": "Hỏi em ôn như vậy có ổn chưa ạ, mng cho em xin góp ý",
        "body_patches": [],
        "notes": "A2 + D5 (CTA tự nhiên hơn)",
    },
    9: {
        "title": None,
        "body_patches": [
            ("bộ thẻ", "sổ tay"),
            ("Bộ thẻ", "Sổ tay"),
            ("flashcard", "sổ tay"),
        ],
        "notes": "Soft mention sổ tay Mazii + spaced repetition feature (cần verify)",
    },
    10: {
        "title": None,
        "body_patches": [
            ("huhu em chọn nguyện vọng đầu sai là khổ 2 năm", "cảm ơn ace trong cộng đồng nhìu"),
        ],
        "notes": "D1 (tone bớt drama)",
    },
    12: {
        "title": None,
        "body_patches": [],
        "notes": "A2 — tiêu đề cần rewrite tự nhiên hơn (cần manual)",
    },
    13: {
        "title": None,
        "body_patches": [],
        "notes": "B4 — verify feature claim app trước khi promote",
    },
    14: {
        "title": None,
        "body_patches": [],
        "notes": "A1 — tiêu đề ko dùng dấu gạch ngang (em-dash auto removed)",
    },
    15: {
        "title": None,
        "body_patches": [
            ("bộ thẻ", "sổ tay"),
            ("Bộ thẻ", "Sổ tay"),
        ],
        "notes": "C (bộ thẻ→sổ tay)",
    },
    17: {
        "title": None,
        "body_patches": [
            ("bộ thẻ", "sổ tay"),
            ("Bộ thẻ", "Sổ tay"),
        ],
        "notes": "C (bộ thẻ→sổ tay), E1 — cần thêm nghĩa của các từ vựng (cần manual)",
    },
    19: {
        "title": None,
        "body_patches": [
            ("bộ thẻ", "sổ tay"),
            ("Bộ thẻ", "Sổ tay"),
            ("mock", "luyện đề"),
            ("Mock", "Luyện đề"),
        ],
        "notes": "C (bộ thẻ→sổ tay, mock→luyện đề), F1 — cần cách dòng ý (cần manual)",
    },
    20: {
        "title": None,
        "body_patches": [],
        "notes": "A1 (em-dash auto removed)",
    },
    22: {
        "title": "ét o ét em mãi ko phân biệt được 人 入 大 太 犬",
        "body_patches": [
            ("mock", "thi thử"),
            ("Mock", "Thi thử"),
        ],
        "notes": "A2 (tiêu đề), C (mock→thi thử)",
    },
    23: {
        "title": None,
        "body_patches": [],
        "notes": "A1 + D3 — tiêu đề bỏ em-dash, body show vulnerability xin lời khuyên",
    },
    24: {
        "title": None,
        "body_patches": [],
        "notes": "A2 — tiêu đề cần rewrite (cần manual)",
    },
    33: {
        "title": None,
        "body_patches": [
            ("Chào ace trong cộng đồng, hoặc ", "Chào ace trong cộng đồng, "),
            ("Chào ace trong cộng đồng hoặc ", "Chào ace trong cộng đồng "),
        ],
        "notes": "D4 (greeting), E1 — cần thêm nghĩa+phiên âm từ vựng (cần manual), G2 — trùng ý với personas khác",
    },
    34: {
        "title": None,
        "body_patches": [],
        "notes": "F1 (cách dòng), D5 (CTA focus chia sẻ ko hỏi 3 câu) — cần manual",
    },
    43: {
        "title": "5 câu ngữ pháp N3 ace hay hỏi em nhất, em note lại đây cho mng :))",
        "body_patches": [
            ("buddy Mazii", ""),
            ("Buddy Mazii", ""),
            ("buddy mazii", ""),
            ("Buddy mazii", ""),
            ("grammar", "ngữ pháp"),
            ("Grammar", "Ngữ pháp"),
        ],
        "notes": "B1 (bỏ buddy mazii), C (grammar→ngữ pháp), F1 (cách dòng), E2 (ví dụ trong caption)",
    },
    44: {
        "title": None,
        "body_patches": [
            ("cô 50 học viên", "50 học viên"),
            ("cô có 50 học viên", "có 50 học viên"),
        ],
        "notes": "G1 — bỏ 'cô', bỏ quan sát cá nhân ko match persona giáo viên",
    },
    45: {
        "title": None,
        "body_patches": [],
        "notes": "H — lái content qua nhóm trượt T12/2025 chuẩn bị thi T7/2026 (cần manual rewrite)",
    },
    61: {
        "title": "3 mẫu email keigo báo trễ deadline cho các bác tham khảo :v",
        "body_patches": [
            ("panic", "hoảng"),
            ("Panic", "Hoảng"),
            ("template", "mẫu"),
            ("Template", "Mẫu"),
        ],
        "notes": "A2 (tiêu đề), C (panic→hoảng, template→mẫu), D5 (CTA tự nhiên: ace hay viết email keigo như nào share giúp em)",
    },
    67: {
        "title": None,
        "body_patches": [],
        "notes": "C1 (chêm Anh-Việt), G2 (trùng ý personas khác — cần manual)",
    },
    75: {
        "title": "30 từ 看護用語 EPA hay gặp nhất, Hán-Nhật khác Hán-Việt nhiều ace ơi",
        "body_patches": [
            ("buddy Mazii", ""),
            ("Buddy Mazii", ""),
            ("buddy mazii", ""),
            ("Buddy mazii", ""),
        ],
        "notes": "B1 (bỏ series label), C1 (chêm Anh-Việt — cần manual cho body)",
    },
    83: {
        "title": "5 câu phỏng vấn cty Nhật 90% nhà tuyển dụng hỏi, ace 27-35 lưu lại nha",
        "body_patches": [
            ("buddy Mazii", ""),
            ("Buddy Mazii", ""),
            ("buddy mazii", ""),
            ("Buddy mazii", ""),
            ("→", "=>"),
            ("DM trực tiếp với nhau", "comment xuống cộng đồng"),
            ("DM nhau", "comment xuống cộng đồng"),
            ("inbox riêng", "comment xuống cộng đồng"),
        ],
        "notes": "B1 (bỏ buddy mazii), B3 (DM→comment), A1 (em-dash), A3 (mũi tên→=>)",
    },
    95: {
        "title": "Góc xin kinh nghiệm...",
        "body_patches": [],
        "notes": "A2 (tiêu đề), A1 (em-dash), C1 (chêm Anh-Việt — cần manual)",
    },
}

# === Mechanical regex fixes ===

# Title-specific transforms
def fix_title(title: str) -> tuple[str, list[str]]:
    notes = []
    out = title

    # B1: remove [Buddy ... ] series brackets entirely (apply BEFORE em-dash so we don't ", " stray pieces)
    if re.search(r"\[\s*Buddy[^\]]*\]", out, re.I):
        out = re.sub(r"\[\s*Buddy[^\]]*\]\s*", "", out, flags=re.I).strip()
        notes.append("B1:buddy-bracket")

    # A1: em-dash → comma (with space)
    if "—" in out:
        out = re.sub(r"\s*—\s*", ", ", out).strip(", ")
        notes.append("A1:em-dash")

    # A3: → => =>
    if "→" in out:
        out = out.replace("→", "=>")
        notes.append("A3:arrow")

    # B1: remove standalone "buddy mazii" mention
    if re.search(r"buddy\s*mazii", out, re.I):
        out = re.sub(r"\s*buddy\s*mazii\s*", " ", out, flags=re.I).strip()
        out = re.sub(r"\s+", " ", out)
        notes.append("B1:buddy")

    # Title generic: "Hỏi đáp" → flag manual
    if out.strip().lower() in {"hỏi đáp", "hỏi đáp ạ", "câu hỏi", "xin lời khuyên"}:
        notes.append("A2:title-too-generic")

    # Tidy
    out = out.strip().strip("-—")
    return out, notes


# Body-specific transforms
VOCAB_SWAPS = [
    # (regex, replacement, note tag)
    (r"\bflashcards?\b", "sổ tay", "C:flashcard"),
    (r"\bbộ thẻ\b", "sổ tay", "C:bộ-thẻ"),
    (r"\bBộ thẻ\b", "Sổ tay", "C:bộ-thẻ"),
    (r"\bdeck\b", "thư mục", "C:deck"),
    (r"\bDeck\b", "Thư mục", "C:deck"),
    (r"\bdesk\b", "thư mục", "C:desk"),
    (r"\bDesk\b", "Thư mục", "C:desk"),
    (r"\bmock test\b", "thi thử", "C:mock-test"),
    (r"\bMock test\b", "Thi thử", "C:mock-test"),
    (r"\bmock\b", "thi thử", "C:mock"),
    (r"\bMock\b", "Thi thử", "C:mock"),
    (r"\bgrammar\b", "ngữ pháp", "C:grammar"),
    (r"\bGrammar\b", "Ngữ pháp", "C:grammar"),
    (r"\bpanic\b", "hoảng", "C:panic"),
    (r"\bPanic\b", "Hoảng", "C:panic"),
    (r"\btemplates?\b", "mẫu", "C:template"),
    (r"\bTemplates?\b", "Mẫu", "C:template"),
]


def fix_body(body: str) -> tuple[str, list[str]]:
    notes = []
    out = body

    # B1: remove "buddy mazii" / [Buddy ... ] in body
    if re.search(r"\[\s*Buddy[^\]]*\]", out, re.I):
        out = re.sub(r"\[\s*Buddy[^\]]*\]\s*", "", out, flags=re.I)
        notes.append("B1:buddy-bracket")
    if re.search(r"buddy\s*mazii", out, re.I):
        out = re.sub(r"\s*buddy\s*Mazii\s*", " ", out)
        out = re.sub(r"\s*buddy\s*mazii\s*", " ", out, flags=re.I)
        out = re.sub(r"\s+", " ", out)
        notes.append("B1:buddy")

    # B2: "sách app gì cũng được" → "sách gì cũng được"
    if "sách app gì cũng được" in out.lower():
        out = re.sub(r"sách\s+app\s+gì\s+cũng\s+được", "sách gì cũng được", out, flags=re.I)
        notes.append("B2:sách-app")

    # D4: greeting Hi → Chào (only at sentence start or post start)
    if re.search(r"(?:^|\n)\s*Hi\s+(ace|mn|mng|cả nhà|mọi người)", out):
        out = re.sub(r"(^|\n)\s*Hi\s+(ace|mn|mng|cả nhà|mọi người)", r"\1Chào \2", out)
        notes.append("D4:greeting")

    # B3: DM/inbox suggestion → comment
    if re.search(r"\bib\s+em\b", out, re.I):
        out = re.sub(r"\bib\s+em\b", "comment xuống đây", out, flags=re.I)
        notes.append("B3:DM")
    if re.search(r"\bDM\s+em\b", out):
        out = re.sub(r"\bDM\s+em\b", "comment xuống đây", out)
        notes.append("B3:DM")

    # Vocab swaps
    for pattern, repl, tag in VOCAB_SWAPS:
        if re.search(pattern, out):
            out = re.sub(pattern, repl, out)
            if tag not in notes:
                notes.append(tag)

    # A3: arrow → =>
    if "→" in out:
        out = out.replace("→", "=>")
        notes.append("A3:arrow")

    return out, notes


def transform_row(row: dict) -> dict:
    sheet_row = row["_row"]
    title = row.get("post_title", "") or ""
    body = row.get("final_draft", "") or ""

    new_title, t_notes = fix_title(title)
    new_body, b_notes = fix_body(body)

    # Apply per-row overrides for reviewed rows
    override = REVIEWED_OVERRIDES.get(sheet_row)
    override_notes = []
    if override:
        if override.get("title") is not None:
            new_title = override["title"]
            override_notes.append("OVERRIDE-TITLE")
        for old, new in override.get("body_patches", []):
            if old in new_body:
                new_body = new_body.replace(old, new)
        if override.get("notes"):
            override_notes.append(override["notes"])

    all_notes = t_notes + b_notes + override_notes

    # If review exists but no actual change → flag
    if (row.get("user_reviewed_at") or "").strip() and not all_notes:
        all_notes.append("FLAG: reviewed nhưng chưa apply auto-fix — cần manual")

    return {
        "_row": sheet_row,
        "post_title_v2": new_title if (new_title != title or all_notes) else "",
        "final_draft_v2": new_body if (new_body != body or all_notes) else "",
        "change_notes": "; ".join(all_notes) if all_notes else "",
        "_changed": (new_title != title) or (new_body != body),
    }


def main():
    data = json.load(open(DUMP, encoding="utf-8"))
    rows = data["rows"]
    transformed = [transform_row(r) for r in rows]

    n_changed = sum(1 for t in transformed if t["_changed"])
    n_reviewed_changed = sum(1 for t in transformed if t["_changed"] and t["_row"] in REVIEWED_OVERRIDES)
    print(f"Total rows: {len(transformed)}")
    print(f"Rows with mechanical/override changes: {n_changed}")
    print(f"  Reviewed rows changed: {n_reviewed_changed}/{len(REVIEWED_OVERRIDES)}")

    # Sample preview
    print("\n=== Sample transforms (5 reviewed) ===")
    for t in transformed:
        if t["_row"] in (2, 3, 22, 43, 83):
            print(f"\nRow {t['_row']}:")
            print(f"  title_v2: {t['post_title_v2'][:120]}")
            print(f"  notes: {t['change_notes']}")

    # Save
    out_path = DUMP.parent / "concepts_v2_transformed.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(transformed, f, ensure_ascii=False, indent=2)
    print(f"\nSaved -> {out_path}")


if __name__ == "__main__":
    main()
