"""Extract all sheets of a research xlsx into JSON for downstream report generation."""
import json
import sys
from pathlib import Path
from openpyxl import load_workbook


def extract(path: Path) -> dict:
    wb = load_workbook(path, data_only=True, read_only=True)
    out = {"file": path.name, "sheets": {}}
    for sn in wb.sheetnames:
        ws = wb[sn]
        rows = []
        for row in ws.iter_rows(values_only=True):
            if any(c is not None and str(c).strip() != "" for c in row):
                rows.append([("" if c is None else str(c)) for c in row])
        out["sheets"][sn] = {
            "rows": rows,
            "n_rows": len(rows),
            "n_cols": max((len(r) for r in rows), default=0),
        }
    return out


if __name__ == "__main__":
    p = Path(sys.argv[1])
    data = extract(p)
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    if out_path:
        Path(out_path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        # also print summary
        sys.stdout.reconfigure(encoding="utf-8")
        for sn, s in data["sheets"].items():
            print(f"{sn}: {s['n_rows']}r x {s['n_cols']}c")
    else:
        print(json.dumps(data, ensure_ascii=False, indent=2))
