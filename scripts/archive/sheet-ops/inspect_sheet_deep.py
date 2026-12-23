"""Deep inspect existing tabs Personas + Content direction để hiểu structure."""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet


def main():
    sheet = open_sheet()

    # Personas — show first 30 rows
    print("=" * 70)
    print("PERSONAS TAB")
    print("=" * 70)
    ws = sheet.worksheet("Personas")
    data = ws.get_values("A1:AA30")
    for i, row in enumerate(data, 1):
        # Trim trailing empty
        while row and not row[-1]:
            row.pop()
        if row:
            print(f"R{i}: {row}")

    # Content direction — 30 rows
    print("\n" + "=" * 70)
    print("CONTENT DIRECTION TAB")
    print("=" * 70)
    ws = sheet.worksheet("Content direction")
    data = ws.get_values("A1:Z40")
    for i, row in enumerate(data, 1):
        while row and not row[-1]:
            row.pop()
        if row:
            print(f"R{i}: {row}")

    # Content distribution — full
    print("\n" + "=" * 70)
    print("CONTENT DISTRIBUTION TAB")
    print("=" * 70)
    ws = sheet.worksheet("Content distribution")
    data = ws.get_values("A1:Z30")
    for i, row in enumerate(data, 1):
        while row and not row[-1]:
            row.pop()
        if row:
            print(f"R{i}: {row}")
        else:
            print(f"R{i}: <empty>")


if __name__ == "__main__":
    main()
