"""Write T5 (All) row to LuongTD's marketing report sheet.

Sheet: Mazii [LuongTD] - Báo cáo Marketing 2026
Tab:   Báo cáo Tháng/Tuần (gid=1077960694)
Row:   24 (T5 All)
Cols:  B (OVERVIEW), C (skip), D (YoY%), E (skip), F (Đánh giá chung per market×platform)

Compute summary:
  Transfer YoY                MeRe NoAdmob now/compare/YoY
  JP iOS  -38%                20,52% / 10,55% / +94%
  JP Adr  -30%                37,55% / 41,62% / -10%
  VN iOS  -37%                31,96% / 70,93% / -55%
  VN Adr  -25%                64,66% / 210,59% / -69%
  TW iOS  -39%                80,86% / 53,90% / +50%
  TW Adr  -43%                112,65% / 74,06% / +52%
  ID All  -41%                45,21% / 75,48% / -40%
"""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import gspread
from google.oauth2.service_account import Credentials

SHEET_ID = "1BGcxiCSKz5BK3hCMJs_WOPMO78exEM_LIK486fO3TtM"
TAB = "Báo cáo Tháng/Tuần"
ROW = 24  # T5 (All)
SA_PATH = Path(__file__).resolve().parent.parent / "config" / "google-service-account.json"
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

COL_B = "\n".join([
    "Re: 1.363tr",
    "NU: 102k",
    "CR: 2,15%",
    "MeRe: 27,03%",
])

COL_C = ""

COL_D = "\n".join([
    "Re -38,9%",
    "NU -41,5%",
    "CR -6,4%",
    "MeRe +4,8%",
])

COL_E = ""

COL_F = """Note: MeRe trong report dưới đây = NoAdmob (ME Tổng / Transfer), loại Admob khỏi mẫu số vì là chỉ số marketing không can thiệp được.
Other markets/Web không break down: ~139tr (10% Re tổng).

| JP |

iOS
Tổng RE -245tr (-27%), Admob -29tr (-9%), Transfer -217tr (-38%)
User Tổng -24%, User Ads +12%, User Org -53%
CR Tổng -21%, ARPPU ~ngang, Số đơn -40%
ME Tổng +22%, CPI +61%, MeRe +95%
>>> ME tăng +22% trong khi Re -27% → ROI Ads suy giảm, MeRe NoAdmob từ 10,5% lên 20,5%. User Ads +12% nhưng Organic crash -53%.

Adr
Tổng RE -188tr (-48%), Admob -138tr (-62%), Transfer -50tr (-30%)
User Tổng -52%, User Ads -40%, User Org -59%
CR Tổng +36%, ARPPU +8%, Số đơn -35%
ME Tổng -36%, CPI +32%, MeRe -10%
>>> User crash -52% nhưng CR +36% + ARPPU +8% cứu Transfer (-30%). ME cắt -36% giúp MeRe NoAdmob cải thiện -10%.

| VN |

iOS
Tổng RE -83tr (-36%), Admob -9tr (-31%), Transfer -74tr (-37%)
User Tổng -40%, User Ads -38%, User Org -41%
CR Tổng -7%, ARPPU +13%, Số đơn -44%
ME Tổng -71%, CPI -52%, MeRe -55%
>>> ME cắt -71% kéo MeRe NoAdmob từ 71% xuống 32%. Net profit absolute vẫn dương và tăng vs cùng kỳ (107tr vs 87tr).

Adr
Tổng RE -25tr (-26%), Admob -5tr (-29%), Transfer -20tr (-25%)
User Tổng -36%, User Ads -59%, User Org -18%
CR Tổng ~ngang, ARPPU +20%, Số đơn -38%
ME Tổng -77%, CPI -64%, MeRe -69%
>>> Booking + Branding kết thúc Campaign → ME -77%. MeRe NoAdmob từ 211% (lỗ vốn cost) về 65%. Net profit flip từ âm sang dương.

| TW |

iOS
Tổng RE -35tr (-38%), Admob -1tr (-15%), Transfer -34tr (-39%)
User Tổng -49%, User Ads -36%, User Org -62%
CR Tổng +14%, ARPPU ~ngang, Số đơn -42%
ME Tổng -9%, CPI +77%, MeRe +50%
>>> ME chỉ cắt -9% trong khi User -49% → CPI Tổng +77%. MeRe NoAdmob xấu đi từ 54% lên 81%. Spend không hiệu quả.

Adr
Tổng RE -23tr (-40%), Admob -2tr (-20%), Transfer -22tr (-43%)
User Tổng -47%, User Ads -54%, User Org -38%
CR Tổng ~ngang, ARPPU +7%, Số đơn -47%
ME Tổng -13%, CPI +63%, MeRe +52%
>>> ⚠️ MeRe NoAdmob 113% — ME chi nhiều hơn Transfer. CPI +63%, User Ads -54%. Cần review channel ngay.

| ID |

All (gộp platforms — iOS rất nhỏ)
Tổng RE -41tr (-42%), Admob -8tr (-48%), Transfer -32tr (-41%)
User Tổng -36%, User Ads -43%, User Org -26%
CR Tổng -21%, ARPPU +17%, Số đơn -50%
ME Tổng -65%, CPI -45%, MeRe -40%
>>> Campaign + Branding kết thúc → ME -65%. ARPPU +17% bù phần nào User -36%. MeRe NoAdmob từ 75% về 45%."""


def main():
    creds = Credentials.from_service_account_file(str(SA_PATH), scopes=SCOPES)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_ID)
    ws = sheet.worksheet(TAB)

    # Verify A24 = T5 (All) trước khi write
    a24 = ws.acell(f"A{ROW}").value
    print(f"A{ROW} = {a24!r}")
    if not (a24 and "T5" in a24 and "All" in a24):
        print(f"WARNING -- A{ROW} không match 'T5 (All)'. ABORT.")
        sys.exit(1)

    # Check current B:F to confirm empty
    current = ws.get(f"B{ROW}:F{ROW}")
    print(f"Current B{ROW}:F{ROW} = {current}")
    if current and any(any(c.strip() for c in row) for row in current):
        print(f"WARNING -- B{ROW}:F{ROW} đã có data. Confirm overwrite?")
        # Continue anyway since user authorized

    # Write
    values = [[COL_B, COL_C, COL_D, COL_E, COL_F]]
    ws.update(values=values, range_name=f"B{ROW}:F{ROW}",
              value_input_option="USER_ENTERED")
    print(f"OK -- Wrote B{ROW}:F{ROW}")

    # Read back
    written = ws.get(f"B{ROW}:F{ROW}")
    print(f"\n=== Verify B{ROW}:F{ROW} ===")
    if written:
        row = written[0] + [""] * (5 - len(written[0]))
        labels = ["B (OVERVIEW)", "C (vs target số)", "D (YoY%)", "E (vs target %)", "F (Đánh giá chung)"]
        for label, val in zip(labels, row):
            preview = val[:80] + ("..." if len(val) > 80 else "")
            print(f"  {label}: {preview}")


if __name__ == "__main__":
    main()
