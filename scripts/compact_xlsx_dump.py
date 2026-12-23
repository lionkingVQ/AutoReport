"""Dump all xlsx sheets to a compact text view (non-empty cells only) for LLM processing."""
import sys
from pathlib import Path
from openpyxl import load_workbook


def dump(path: Path, out: Path):
    wb = load_workbook(path, data_only=True, read_only=True)
    lines = [f"# FILE: {path.name}", f"# Sheets: {len(wb.sheetnames)}", ""]
    for sn in wb.sheetnames:
        ws = wb[sn]
        lines.append(f"\n===== SHEET: {sn} =====")
        for r_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
            cells = [(i, c) for i, c in enumerate(row, start=1) if c is not None and str(c).strip() != ""]
            if not cells:
                continue
            # Compact form: row N | colA: val | colB: val ...
            parts = [f"r{r_idx}"]
            for col_i, val in cells:
                v = str(val).replace("\n", " | ").strip()
                parts.append(f"c{col_i}={v}")
            lines.append(" || ".join(parts))
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Written {out} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    dump(Path(sys.argv[1]), Path(sys.argv[2]))
