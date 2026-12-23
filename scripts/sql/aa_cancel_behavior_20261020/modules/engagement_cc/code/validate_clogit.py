import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))   # thư mục gốc nghiên cứu: paths.py, featurekit.py
import paths  # noqa: E402
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib_cc import *
from statsmodels.discrete.conditional_models import ConditionalLogit
F = load_feat()
d = F[["case_id","role01","g_sess_w336","g_eng_w336","g_trend_sess","d_start_w720"]].dropna()
d = keep_strata(d)
Z, mu, sd = zmat(d, [("g_sess_w336","log1p"),("g_eng_w336","log1p"),("g_trend_sess","raw"),("d_start_w720","log1p")])
mine = clogit_fit(Z, d.role01.values, d.case_id.values)
sm = ConditionalLogit(d.role01.values, Z, groups=d.case_id.values).fit(disp=False)
print("beta mine", mine["beta"].round(5)); print("beta sm  ", np.asarray(sm.params).round(5))
print("se mine", mine["se"].round(5)); print("se sm  ", np.asarray(sm.bse).round(5))
print("llf", mine["llf"], sm.llf, "ll0", mine["ll0"], ConditionalLogit(d.role01.values, Z, groups=d.case_id.values).loglike(np.zeros(4)))
print(mine["conv"], mine["n_strata"], len(d))
# permutation p for first column vs wald
z = Z[:,0]
print("perm p", perm_p(z, d.role01.values, d.case_id.values), "wald", mine["p"][0])
# single predictor vs statsmodels
m1 = clogit_fit(Z[:,0], d.role01.values, d.case_id.values)
s1 = ConditionalLogit(d.role01.values, Z[:,[0]], groups=d.case_id.values).fit(disp=False)
print(m1["beta"], s1.params, m1["se"], s1.bse)
