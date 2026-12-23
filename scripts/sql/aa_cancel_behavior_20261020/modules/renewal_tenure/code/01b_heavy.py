"""Heavy-user flag for the leave-out replication: top 5% of DB pictures started in the 90 days before each period start (BP rows)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rt_common import *  # noqa
import warnings
warnings.filterwarnings("ignore")

con = fk.connect()
bp = pd.read_csv(TAB / "bp.csv", parse_dates=["pd", "exp", "opd"])
act = con.execute("select uid, ts from actions where status='started' and uid is not null").df()
by = {k: g.ts.values for k, g in act.groupby("uid")}
h = []
for r in bp.itertuples():
    a = by.get(int(r.uid)) if pd.notna(r.uid) else None
    if a is None:
        h.append(0)
        continue
    lo, hi = np.datetime64(r.pd - pd.Timedelta(days=90)), np.datetime64(r.pd)
    h.append(int(((a >= lo) & (a < hi)).sum()))
bp["hist_started_90d"] = h
thr = bp.hist_started_90d.quantile(0.95)
bp["heavy5"] = (bp.hist_started_90d >= max(thr, 1)).astype(int)
bp[["otx", "pd", "hist_started_90d", "heavy5"]].to_csv(TAB / "heavy.csv", index=False)
print("threshold", thr, "heavy rows", int(bp.heavy5.sum()), "of", len(bp), "| hist started 90d: mean", bp.hist_started_90d.mean(), "median", bp.hist_started_90d.median(), "share zero", (bp.hist_started_90d == 0).mean())
