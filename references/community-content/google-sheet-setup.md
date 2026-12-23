# Google Sheet Integration — Setup Guide

> **Loại:** Reference (Setup Guide)
> **Cập nhật:** 29/04/2026 (post-deployment) | **Nguồn:** Leader MKT - LuongTD
> Hướng dẫn chi tiết kết nối Claude/Mazii content workflow với Google Sheet để: (1) push concept drafts từ folder local lên sheet cho user duyệt, (2) đọc status approve để trigger schedule reminder.

## ✅ Hiện trạng (29/04/2026)

Sheet đã setup hoàn tất:
- **Sheet:** [Mazii] Kế hoạch phát triển Community In-app — [link](https://docs.google.com/spreadsheets/d/1-9Rb8x2G3-rGzqu31y08OFefOHZ-Yf2NL5vFdTVB-k8)
- **Sheet ID:** `1-9Rb8x2G3-rGzqu31y08OFefOHZ-Yf2NL5vFdTVB-k8`
- **Service Account:** `id-mazii-content-bot@mazii-community-auto-content.iam.gserviceaccount.com`
- **JSON credential:** `config/google-service-account.json` (committed vào repo — team-shared, repo bảo mật riêng)
- **4 tabs:** Master Plan / Personas (20 personas) / Content direction (5 pillars × 20 personas matrix + 44 topics) / **Content distribution** (target push concepts)
- **20-col schema** đã setup ở Content distribution: id / persona_id / persona_name / cohort / pillar / topic_id / concept_name / sequence / final_draft / char_count / hook_angle / engagement_target / suggested_time / status / user_reviewed_at / posted_at / comments / saves / likes / notes
- **Connection tested OK** (read + write).

## Scripts đã build

| Script | Purpose |
|--------|---------|
| `scripts/sheet_config.py` | Shared config (Sheet ID + auth helpers + schema constants) — import từ scripts khác |
| `scripts/archive/sheet-ops/test_sheet_connection.py` | Verify connection + check tab structure |
| `scripts/archive/sheet-ops/inspect_sheet_tabs.py` | Peek headers + sample rows tất cả tabs |
| `scripts/archive/sheet-ops/inspect_sheet_deep.py` | Deep peek Personas + Content direction + Content distribution |
| `scripts/archive/sheet-ops/setup_distribution_tab.py` | Init headers + format + data validation cho tab Content distribution |
| `scripts/archive/sheet-ops/test_sheet_write.py` | Test append 1 sample row |
| `scripts/archive/sheet-ops/delete_test_rows.py` | Cleanup test rows (id bắt đầu với 'TEST-') |

Workflow chạy script:
```bash
cd "d:/eUp/Mazii/mazii-strategy"
python scripts/archive/sheet-ops/test_sheet_connection.py  # verify connect
python scripts/archive/sheet-ops/setup_distribution_tab.py  # init tab (chỉ chạy 1 lần)
python scripts/archive/sheet-ops/test_sheet_write.py        # test append
python scripts/archive/sheet-ops/delete_test_rows.py        # cleanup test rows
```

---

## Tài liệu setup chi tiết (cho team handover sau này)

Phần dưới giữ nguyên nội dung setup gốc — useful nếu sau này cần tạo sheet mới hoặc onboard team member khác.

---

## 0. Mục lục

1. Tổng quan workflow
2. Prerequisites
3. Phase A — Tạo Google Cloud project + enable APIs
4. Phase B — Tạo Service Account + download credentials
5. Phase C — Tạo Sheet template + share với Service Account
6. Phase D — Setup local environment (Python + libs + secrets)
7. Phase E — Test connection
8. Sheet template structure (columns chuẩn)
9. Apps Script automation (optional)
10. Security best practices
11. Troubleshooting
12. Next steps sau setup

---

## 1. Tổng quan workflow

```
LOCAL (Mazii team)                    GOOGLE SHEET (User-facing)

references/community-content/
 └── users/[cohort]/[user]/
     └── NN-concept.md  ──push──►  Google Sheet (cột final_draft)
                                     │
                                     │ (User review + approve)
                                     ▼
                                     Sheet status = "approved"
                                     │
                                     │ Apps Script trigger
                                     ▼
Reminder noti tới user ◄────────  Email/Webhook
(đến giờ post)
```

**Authentication mechanism:** Service Account (KHÔNG dùng OAuth user — vì script chạy server-side, không có browser flow). Service Account = "robot user" của Google Cloud, có email riêng dạng `name@project-id.iam.gserviceaccount.com`. Mazii share Sheet với robot email này → robot có Edit permission.

**Tại sao Service Account thay vì API key?** API key có thể access public Sheets nhưng không write. Service Account là cách chuẩn cho server-to-Sheet integration.

---

## 2. Prerequisites

Trước khi start, anh cần:

- [ ] **Google Account** (Gmail) để login Google Cloud Console — recommend tạo account chuyên cho Mazii (vd `mazii.tech@gmail.com`) thay vì account cá nhân, để team handover dễ
- [ ] **Tài khoản billing Google Cloud** — Google Sheets API + Drive API miễn phí trong free tier (60 requests/phút/user). KHÔNG cần card credit cho Mazii's scale (~100 requests/ngày)
- [ ] **Python 3.9+** đã cài (Mazii team đã dùng cho scripts) — verify: `python --version`
- [ ] **Local repo Mazii** đã clone (`d:/eUp/Mazii/mazii-strategy/`) — anh đã có
- [ ] **15-20 phút** thực hiện Phase A-E

---

## 3. Phase A — Google Cloud project + enable APIs

### Bước 3.1 — Login Google Cloud Console

1. Mở https://console.cloud.google.com trong browser
2. Login bằng Gmail account của anh (recommend `mazii.tech@gmail.com` shared)
3. Nếu là lần đầu vào Cloud Console: chấp nhận Terms of Service

### Bước 3.2 — Tạo project mới

1. Đầu trang, click dropdown **"Select a project"** (cạnh logo Google Cloud)
2. Trong popup, click **"NEW PROJECT"** (góc trên phải)
3. Điền:
   - **Project name:** `Mazii Content Workflow`
   - **Organization:** No organization (hoặc chọn nếu Mazii có Workspace)
4. Click **CREATE**
5. Đợi 30 giây project được tạo xong (notification top-right)
6. Click vào project name vừa tạo để switch vào project

### Bước 3.3 — Enable Google Sheets API

1. Sidebar trái → **APIs & Services** → **Library**
2. Search box gõ: `Google Sheets API`
3. Click vào kết quả "Google Sheets API"
4. Click button **ENABLE** (xanh, giữa trang)
5. Đợi 10-20 giây enable xong

### Bước 3.4 — Enable Google Drive API

⚠️ **Bắt buộc** vì gspread library cần Drive API để tạo/share/list Sheets.

1. Quay lại **APIs & Services** → **Library**
2. Search: `Google Drive API`
3. Click vào kết quả → **ENABLE**

✅ **Phase A xong** — Project có 2 APIs enabled.

---

## 4. Phase B — Service Account + Credentials

### Bước 4.1 — Tạo Service Account

1. Sidebar trái → **APIs & Services** → **Credentials**
2. Click **+ CREATE CREDENTIALS** (top) → **Service account**
3. Form **Service account details**:
   - **Service account name:** `mazii-content-bot`
   - **Service account ID:** sẽ tự fill `mazii-content-bot` (giữ nguyên)
   - **Description:** `Bot push community content drafts to Sheet`
4. Click **CREATE AND CONTINUE**
5. **Role** (Step 2 của form): SKIP (click **CONTINUE** không chọn role) — Service Account này không cần Cloud-level role, chỉ cần Sheet-level permission set ở Phase C
6. **Grant users access** (Step 3): SKIP click **DONE**

### Bước 4.2 — Lấy Service Account email

Sau khi tạo, list Credentials hiện ra. Click vào Service Account `mazii-content-bot` vừa tạo.

Trong tab **Details**, copy giá trị **Email** — sẽ có dạng:

```
mazii-content-bot@mazii-content-workflow-xxxxx.iam.gserviceaccount.com
```

→ **Lưu lại email này** — Phase C sẽ share Sheet với email này.

### Bước 4.3 — Download JSON key

1. Vào tab **KEYS** (cạnh tab Details)
2. Click **ADD KEY** → **Create new key**
3. Chọn **JSON** → **CREATE**
4. Browser sẽ download file `.json` (vd `mazii-content-workflow-xxxxx-abc123.json`)

⚠️ **CRITICAL — File này = mật khẩu của bot:**
- Đừng share qua chat, email
- Đừng commit vào Git
- Lưu ở folder `secrets/` local Mazii repo (em đã add `.gitignore` rule)

### Bước 4.4 — Move file vào secrets/

Trong terminal:

```bash
cd "d:/eUp/Mazii/mazii-strategy"
mkdir -p secrets
mv "C:/Users/Admin/Downloads/mazii-content-workflow-xxxxx-abc123.json" secrets/google-service-account.json
```

(Đường dẫn Downloads thay theo browser của anh.)

✅ **Verify:** `ls secrets/` → thấy `google-service-account.json`

✅ **Phase B xong** — Có Service Account + JSON key downloaded.

---

## 5. Phase C — Sheet template + share

### Bước 5.1 — Tạo Google Sheet mới

1. Vào https://sheets.google.com
2. Click **+ Blank** (tạo sheet mới)
3. Đổi tên: `Mazii Community Content — 2026`

### Bước 5.2 — Setup tab "concepts" với columns chuẩn

Sheet mặc định có 1 tab "Sheet1". Đổi tên thành **`concepts`**.

Row 1 (header) — nhập 17 cột chính xác:

| Cell | Value |
|------|-------|
| A1 | `id` |
| B1 | `user_slug` |
| C1 | `cohort` |
| D1 | `concept_name` |
| E1 | `sequence` |
| F1 | `final_draft` |
| G1 | `char_count` |
| H1 | `hook_angle` |
| I1 | `engagement_target` |
| J1 | `suggested_time` |
| K1 | `status` |
| L1 | `user_reviewed_at` |
| M1 | `posted_at` |
| N1 | `comments` |
| O1 | `saves` |
| P1 | `likes` |
| Q1 | `notes` |

Format header row:
- Highlight row 1
- **Bold** + freeze top row (View → Freeze → 1 row)
- Set background color row 1 (vd dark blue)

Set formula tự động char_count cột G (từ row 2 trở xuống):
- Cell G2: `=IF(F2="","",LEN(F2))`
- Drag formula xuống các row khác (G3, G4...) — Google Sheet sẽ auto-fill formula khi push data lên

### Bước 5.3 — Lấy Sheet ID

URL Sheet có dạng:

```
https://docs.google.com/spreadsheets/d/[SHEET_ID]/edit#gid=0
```

Vd: `https://docs.google.com/spreadsheets/d/1AbCdEfGhIjKlMnOpQrStUvWxYz1234567890/edit`

→ Sheet ID = `1AbCdEfGhIjKlMnOpQrStUvWxYz1234567890`

→ **Lưu Sheet ID** — script Python sẽ dùng để target sheet.

### Bước 5.4 — Share Sheet với Service Account

1. Top-right Sheet → click **Share**
2. Trong field "Add people and groups": paste **Service Account email** (Bước 4.2)
   - Vd: `mazii-content-bot@mazii-content-workflow-xxxxx.iam.gserviceaccount.com`
3. Đổi permission → **Editor** (dropdown bên phải email)
4. **UNCHECK** "Notify people" (Service Account không có inbox)
5. Click **Share**

✅ Sau Bước 5.4: Service Account đã có Edit permission Sheet này.

### Bước 5.5 — (Optional) Tạo các tab phụ

Em đề xuất 3 tab thêm cho workflow đầy đủ:

| Tab | Purpose |
|-----|---------|
| `concepts` | Main — chứa concept drafts (Bước 5.2 vừa tạo) |
| `users` | Index 19 user profiles (sync với folder local) |
| `schedule` | Calendar phân bổ posts theo tuần |
| `metrics` | Aggregate engagement metrics weekly |

Phase 1 chỉ cần `concepts` tab. Các tab khác build sau khi pilot work.

✅ **Phase C xong** — Sheet template ready, Service Account đã có Edit permission.

---

## 6. Phase D — Local environment setup

### Bước 6.1 — Verify Python + pip

```bash
python --version
# Should print: Python 3.9.x or higher

pip --version
# Should print: pip xx.x.x
```

### Bước 6.2 — Install libraries

```bash
cd "d:/eUp/Mazii/mazii-strategy"
pip install gspread google-auth python-dotenv
```

3 libs:
- `gspread` — Google Sheets client (high-level wrapper)
- `google-auth` — auth via Service Account JSON
- `python-dotenv` — load env variables (Sheet ID etc.)

Verify install:

```bash
python -c "import gspread; print(gspread.__version__)"
# Should print version number
```

### Bước 6.3 — Update .gitignore

Em đã add rule sau vào `.gitignore` cùng commit này:

```
# Secrets — service account JSON, env vars
secrets/
.env
.env.local
```

### Bước 6.4 — Tạo .env file local

Tạo file `.env` ở root repo (KHÔNG commit):

```bash
# d:/eUp/Mazii/mazii-strategy/.env
GOOGLE_SHEET_ID=1AbCdEfGhIjKlMnOpQrStUvWxYz1234567890
GOOGLE_SERVICE_ACCOUNT_PATH=secrets/google-service-account.json
```

Replace `1AbCdEf...` bằng Sheet ID anh lấy ở Bước 5.3.

### Bước 6.5 — Folder structure final

Sau Phase D, repo có:

```
mazii-strategy/
├── .env                                 # Local secret (gitignored)
├── .gitignore                            # Updated
├── secrets/                              # gitignored
│   └── google-service-account.json       # Bot credential (Phase B)
└── scripts/
    └── push_concepts_to_sheet.py         # Em sẽ build sau khi anh test connection OK
```

✅ **Phase D xong** — Local environment ready.

---

## 7. Phase E — Test connection

### Bước 7.1 — Test script đơn giản

Tạo file test `scripts/archive/sheet-ops/test_sheet_connection.py`:

```python
"""Test Google Sheet connection."""
import os
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials
from dotenv import load_dotenv

load_dotenv()

SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
SA_PATH = os.getenv("GOOGLE_SERVICE_ACCOUNT_PATH")

if not SHEET_ID or not SA_PATH:
    raise SystemExit("Missing env: GOOGLE_SHEET_ID or GOOGLE_SERVICE_ACCOUNT_PATH")

scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]
creds = Credentials.from_service_account_file(SA_PATH, scopes=scopes)
client = gspread.authorize(creds)

sheet = client.open_by_key(SHEET_ID)
print(f"OK -- Connected to: {sheet.title}")
print(f"Worksheets: {[ws.title for ws in sheet.worksheets()]}")

ws = sheet.worksheet("concepts")
headers = ws.row_values(1)
print(f"Headers: {headers}")
print(f"Total rows: {ws.row_count}")
```

### Bước 7.2 — Chạy test

```bash
cd "d:/eUp/Mazii/mazii-strategy"
python scripts/archive/sheet-ops/test_sheet_connection.py
```

**Expected output:**

```
OK -- Connected to: Mazii Community Content — 2026
Worksheets: ['concepts']
Headers: ['id', 'user_slug', 'cohort', ..., 'notes']
Total rows: 1000
```

**Common errors + fix:**

| Error | Reason | Fix |
|-------|--------|-----|
| `gspread.exceptions.APIError: 403` | Service Account chưa được share Sheet | Quay lại Bước 5.4, share với SA email |
| `FileNotFoundError: secrets/google-service-account.json` | Path sai trong .env hoặc file không có | Verify file exists tại `secrets/` |
| `google.auth.exceptions.RefreshError` | JSON key bị corrupt hoặc revoked | Tạo lại key ở Bước 4.3 |
| `gspread.exceptions.WorksheetNotFound` | Tab tên không phải "concepts" | Verify tab name = `concepts` exact (case-sensitive) |
| `KeyError: 'GOOGLE_SHEET_ID'` | .env không load | `pip install python-dotenv`, verify .env file ở root |

### Bước 7.3 — Test write operation

Tạo `scripts/archive/sheet-ops/test_sheet_write.py`:

```python
"""Test write 1 row vào sheet."""
import os
from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
from dotenv import load_dotenv

load_dotenv()

scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]
creds = Credentials.from_service_account_file(
    os.getenv("GOOGLE_SERVICE_ACCOUNT_PATH"), scopes=scopes
)
client = gspread.authorize(creds)
sheet = client.open_by_key(os.getenv("GOOGLE_SHEET_ID"))
ws = sheet.worksheet("concepts")

# Append 1 test row
test_row = [
    "test-001",                          # id
    "test-user",                         # user_slug
    "test-cohort",                       # cohort
    "test-concept",                      # concept_name
    "1",                                 # sequence
    "Đây là test row, xóa sau test",    # final_draft
    "",                                  # char_count (auto formula)
    "test",                              # hook_angle
    "test",                              # engagement_target
    "now",                               # suggested_time
    "draft",                             # status
    "",                                  # user_reviewed_at
    "",                                  # posted_at
    "0",                                 # comments
    "0",                                 # saves
    "0",                                 # likes
    f"Test write at {datetime.now().isoformat()}",  # notes
]
ws.append_row(test_row)
print(f"OK -- Test row appended.")
print(f"Check sheet: https://docs.google.com/spreadsheets/d/{os.getenv('GOOGLE_SHEET_ID')}")
```

Chạy:

```bash
python scripts/archive/sheet-ops/test_sheet_write.py
```

**Verify:** Mở Sheet trên browser → row 2 có data test → xóa row 2 sau khi verify.

✅ **Phase E xong** — Connection working both read + write.

---

## 8. Sheet template structure

### Tab `concepts` — 17 cột

| # | Field | Type | Description | Example |
|---|-------|------|-------------|---------|
| A | `id` | string | Unique ID format `[user-slug]-[NN]` | `minh-anh-01` |
| B | `user_slug` | string | Match folder slug | `minh-anh` |
| C | `cohort` | string | Match cohort folder | `du-hoc-nhat` |
| D | `concept_name` | string | Concept slug | `research-plan-ask` |
| E | `sequence` | integer | Position in launch wave (1-N) | `2` |
| F | `final_draft` | text (long) | Full text concept | *"Em chào ace cộng đồng Mazii ạ..."* |
| G | `char_count` | formula | `=IF(F2="","",LEN(F2))` auto | `530` |
| H | `hook_angle` | string | ask / vulnerability / utility / tag-mechanic / story | `ask` |
| I | `engagement_target` | string | comment / save / both | `comment` |
| J | `suggested_time` | string | "Tối T3 20-22h" | `Tối T3 20-22h` |
| K | `status` | string | draft / pending review / approved / posted / archived | `draft` |
| L | `user_reviewed_at` | timestamp | Khi user duyệt | `2026-05-03 14:23` |
| M | `posted_at` | timestamp | Khi post lên Community | `2026-05-04 20:35` |
| N | `comments` | integer | Engagement post-launch | `12` |
| O | `saves` | integer | Engagement | `5` |
| P | `likes` | integer | Engagement | `34` |
| Q | `notes` | text | Free text feedback / edit history | *"User edit lại từ vựng N2 phần đọc"* |

### Status workflow

```
draft (Mazii push)
   ↓
pending review (Mazii notify user)
   ↓
approved (User duyệt OK)
   ↓
posted (User post lên Community)
   ↓
archived (Sau 30 ngày, lưu để review metric)
```

Hoặc nếu user reject:

```
draft → pending review → rejected (Notes ghi lý do, em sẽ revise → push lại)
```

### Data validation (Sheet feature)

Để tránh user nhập sai status/hook_angle, set Data Validation cho cột K + H:

1. Cột H (hook_angle) → Data → Data validation → List of items: `ask, vulnerability, utility, tag-mechanic, story`
2. Cột I (engagement_target) → List: `comment, save, both`
3. Cột K (status) → List: `draft, pending review, approved, posted, archived, rejected`

→ User chỉ chọn được giá trị từ list, không tự gõ sai.

---

## 9. Apps Script automation (optional, build sau Phase 1 OK)

Apps Script chạy server-side miễn phí trong Google Workspace, có thể trigger workflows khi Sheet thay đổi.

### Trigger 1: User approve → notify Mazii admin

```javascript
// Apps Script -- Tools -> Script editor
function onEdit(e) {
  const sheet = e.source.getActiveSheet();
  const range = e.range;

  // Only trigger on tab "concepts", column K (status)
  if (sheet.getName() !== "concepts" || range.getColumn() !== 11) return;

  const newStatus = range.getValue();
  if (newStatus !== "approved") return;

  // Get row data
  const row = range.getRow();
  const userSlug = sheet.getRange(row, 2).getValue();
  const conceptName = sheet.getRange(row, 4).getValue();
  const suggestedTime = sheet.getRange(row, 10).getValue();

  // Send email to Mazii admin
  MailApp.sendEmail({
    to: "marketing1@eupgroup.net",
    subject: `[Mazii] User ${userSlug} approved concept "${conceptName}"`,
    body: `Concept đã approved.
User: ${userSlug}
Concept: ${conceptName}
Suggested time: ${suggestedTime}
Action: Schedule reminder noti tới user đúng giờ post.`
  });

  // Auto-set timestamp cột L (user_reviewed_at)
  sheet.getRange(row, 12).setValue(new Date());
}
```

Setup:

1. Sheet → **Extensions** → **Apps Script**
2. Paste code → Save
3. Triggers (clock icon) → **Add Trigger**
   - Function: `onEdit`
   - Event source: `From spreadsheet`
   - Event type: `On edit`
4. Authorize permissions

### Trigger 2: Reminder 30 phút trước suggested_time

Build sau Phase 1 — cần thêm logic parsing `suggested_time` (vd "Tối T3 20-22h" → cron-style schedule).

---

## 10. Security best practices

### 10.1 Service Account JSON key

❌ **KHÔNG BAO GIỜ:**
- Commit JSON key vào Git
- Share qua chat/email/Slack
- Paste content vào prompt LLM
- Upload lên Google Drive shared

✅ **Luôn:**
- Lưu trong `secrets/` folder (gitignored)
- Permission file: chỉ owner read (`chmod 600` trên Mac/Linux)
- Backup ở vault encrypt (1Password / Bitwarden)
- Rotate key 6 tháng/lần (delete old key, tạo new key)

### 10.2 .env file

❌ KHÔNG commit
✅ Có `.env.example` (commit OK) làm template:

```bash
# .env.example (commit OK)
GOOGLE_SHEET_ID=your-sheet-id-here
GOOGLE_SERVICE_ACCOUNT_PATH=secrets/google-service-account.json
```

### 10.3 Permission scope

Service Account chỉ cần Editor access vào 1 Sheet cụ thể, KHÔNG phải cả Drive.
- ✅ Share Sheet → SA email → Editor (current setup)
- ❌ KHÔNG add SA vào Workspace organization-level role

### 10.4 Audit trail

Sheet "Activity dashboard" (View → Activity dashboard) cho thấy ai edit khi nào. Review monthly để detect anomaly (vd SA write từ IP lạ).

### 10.5 Khi nhân viên Mazii nghỉ

Nếu nhân viên có access local repo nghỉ:
1. Rotate JSON key (Bước 4.3 lại)
2. Revoke old key (Console → Service Account → Keys → delete old)
3. Update `.env` với key mới

---

## 11. Troubleshooting

### Lỗi 11.1 — `403 Forbidden` khi connect

**Cause:** Service Account chưa được share Sheet, hoặc share email sai.

**Fix:**
1. Verify SA email (Bước 4.2)
2. Vào Sheet → Share → check list có SA email + Editor permission
3. Nếu không thấy: Add lại với SA email exact

### Lỗi 11.2 — `WorksheetNotFound: 'concepts'`

**Cause:** Tab name khác `concepts`.

**Fix:** Đổi tên tab thành `concepts` exact (case-sensitive, không space). Hoặc update script với tab name thực tế.

### Lỗi 11.3 — `RefreshError: invalid_grant`

**Cause:** JSON key revoked hoặc Service Account bị disable.

**Fix:**
1. Console → APIs & Services → Credentials → check Service Account còn enable
2. Tạo lại JSON key (Bước 4.3)
3. Update `secrets/google-service-account.json`

### Lỗi 11.4 — Sheet quá nhiều rows → API rate limit

**Cause:** Free tier 60 read/write requests/phút/user.

**Fix:**
- Batch operations (vd `ws.append_rows([row1, row2, row3])` thay vì loop append)
- Add `time.sleep(1)` giữa batch nếu gần limit

### Lỗi 11.5 — Đổi locale Sheet làm sai formula

**Cause:** Sheet locale (en-US vs vi-VN) khác nhau, formula syntax khác (`,` vs `;`).

**Fix:** Set Sheet locale → File → Settings → Locale → United States. Hoặc adjust formula syntax theo locale.

---

## 12. Next steps sau setup

Sau khi anh complete Phase A-E (test connection OK), em sẽ:

### Step 1 — Build script `push_concepts_to_sheet.py`

Script tự động:
- Scan folder `references/community-content/users/[cohort]/[user]/` cho file `NN-*.md`
- Parse frontmatter + final draft từ markdown
- Push lên sheet với status = "draft"
- Skip row đã có (ID match) — không duplicate

### Step 2 — Build script `pull_status_from_sheet.py`

Script ngược chiều:
- Đọc rows status = "approved" từ sheet
- Output list user + concept + suggested_time
- (Optional) Trigger reminder noti

### Step 3 — Setup Apps Script trigger

- onEdit trigger gửi email khi status thay đổi
- Time-based trigger gửi reminder 30 phút trước post time

### Step 4 — Pilot launch

- Push 5 concept Minh Anh lên sheet
- Test workflow: Mazii admin DM Minh Anh link sheet → cô review → approve → post

---

## Quick checklist sau khi anh setup xong

```
[ ] Phase A — Google Cloud project tạo, Sheets API + Drive API enabled
[ ] Phase B — Service Account tạo, JSON key downloaded → secrets/google-service-account.json
[ ] Phase C — Sheet "Mazii Community Content — 2026" tạo, tab "concepts" có 17 cột header, share Editor với SA email
[ ] Phase D — pip install gspread google-auth python-dotenv, .env file có SHEET_ID + SA path, .gitignore updated
[ ] Phase E — test_sheet_connection.py chạy OK, test_sheet_write.py append row OK
[ ] Service Account email + Sheet ID đã save vào notes của anh (private)
```

Sau khi check xong → ping em, em start build production script `push_concepts_to_sheet.py`.

---

## Em help thêm

Nếu anh stuck ở bước nào, paste error message → em diagnose. Em đã prep troubleshooting Section 11 cho lỗi thường gặp, nhưng có gì lạ em help debug.
