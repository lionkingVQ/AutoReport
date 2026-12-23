"""Shared config + auth helpers cho Google Sheet integration Mazii content workflow.

Import từ scripts khác:
    from scripts.sheet_config import get_client, SHEET_ID, CONCEPTS_HEADERS

Tại sao hardcode (không dùng .env):
- Team Mazii dùng chung 1 Sheet + 1 Service Account
- Repo bảo mật riêng team
- Đơn giản hóa workflow: mở project là chạy được, không cần setup .env
"""
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

# === Config ===
SHEET_ID = "1-9Rb8x2G3-rGzqu31y08OFefOHZ-Yf2NL5vFdTVB-k8"
SERVICE_ACCOUNT_PATH = Path(__file__).resolve().parent.parent / "config" / "svc-mazii-community.json"

# Existing tabs trong sheet (anh đã setup):
# - "Master Plan"        — meta info
# - "Personas"            — 20 personas (chân dung user)
# - "Content direction"   — 5 Pillars + 20 Personas × Pillars matrix + 44 Topics master list
# - "Content distribution" — empty, target tab cho concepts (em build schema vào đây)

# Target tab cho concept drafts
CONCEPTS_TAB = "Content distribution"

# 24-col schema — link với Content direction + Mazii Community in-app post fields
CONCEPTS_HEADERS = [
    "id",                  # A: persona_id-NN (vd 1-01, 5-03)
    "persona_id",          # B: 1-20 (match Personas tab #)
    "persona_name",        # C: Minh Anh, Tuấn Kiên...
    "cohort",              # D: du-hoc-nhat / sang-nhat-lam-viec / cong-viec-tai-vn / chuyen-nghiep-n1 / hobby-passion / doan-tu-doi-song
    "pillar",              # E: JLPT Pre / Life in JP / Motivation / Off-topic / Hỏi đáp (5 pillars Content direction)
    "topic_id",            # F: JP-07, LJ-01, MO-04, OT-05, QA-02 (44 topics master list)
    "concept_name",        # G: slug (research-plan-ask)
    "sequence",            # H: 1-N trong launch wave
    "final_draft",         # I: full text concept
    "char_count",          # J: =IF(I2="","",LEN(I2)) auto formula
    "hook_angle",          # K: ask / vulnerability / utility / tag-mechanic / story
    "engagement_target",   # L: comment / save / both
    "date_rec",            # M: ngày recommend post (YYYY-MM-DD)
    "time_rec",            # N: giờ recommend post (HH:MM 24h format, vd "20:30")
    "status",              # O: draft / pending review / approved / posted / archived / rejected
    "user_reviewed_at",    # P: timestamp khi user duyệt
    "posted_at",           # Q: timestamp khi user post
    "link_to_post",        # R: URL post Mazii Community sau khi đăng
    "comments",            # S: engagement metric
    "saves",               # T: engagement metric
    "likes",               # U: engagement metric
    "notes",               # V: free text feedback / edit history
    "community_topic",     # W: chủ đề Mazii Community (17 options — see MAZII_COMMUNITY_TOPICS)
    "post_title",          # X: tiêu đề post user tự đặt khi đăng
]

# 17 Mazii Community topics có sẵn (từ in-app dropdown)
MAZII_COMMUNITY_TOPICS = [
    "Dịch",
    "Học Tiếng Nhật",
    "Du Học Nhật Bản",
    "Việc Làm Tiếng Nhật",
    "Văn Hóa Nhật Bản",
    "Du Lịch Nhật Bản",
    "Góc Chia Sẻ",
    "CNTT",
    "Cơ Khí",
    "Xây dựng",
    "Y Tế",
    "Tìm bạn học chung",
    "Tìm gia sư tiếng nhật",
    "Cuộc sống hàng ngày ở Nhật Bản",
    "Ẩm thực Nhật Bản",
    "Hỏi đáp Mazii Premium",
    "Khác",
]

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def get_client():
    """Authorize gspread client. Return authorized client object."""
    if not SERVICE_ACCOUNT_PATH.exists():
        raise SystemExit(f"Service Account JSON not found: {SERVICE_ACCOUNT_PATH}")
    creds = Credentials.from_service_account_file(str(SERVICE_ACCOUNT_PATH), scopes=SCOPES)
    return gspread.authorize(creds)


def open_sheet():
    """Open the Mazii content workflow sheet. Return Spreadsheet object."""
    client = get_client()
    return client.open_by_key(SHEET_ID)


def get_concepts_worksheet(sheet=None):
    """Get the 'Content distribution' worksheet target. Set up headers if empty."""
    if sheet is None:
        sheet = open_sheet()
    try:
        ws = sheet.worksheet(CONCEPTS_TAB)
    except gspread.exceptions.WorksheetNotFound:
        # Tab "Content distribution" should already exist (anh setup). Create as fallback.
        ws = sheet.add_worksheet(title=CONCEPTS_TAB, rows=1000, cols=len(CONCEPTS_HEADERS))
        print(f"  [+] Auto-created tab '{CONCEPTS_TAB}' (fallback)")
    return ws
