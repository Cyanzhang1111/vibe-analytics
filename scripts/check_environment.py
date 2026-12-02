from pathlib import Path
import sys, importlib, importlib.metadata
import tempfile
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge

root = Path(__file__).resolve().parents[1]
for name in ('AGENTS.md', 'rules/RULES.md', 'RULE_INDEX.md', 'templates/ANALYSIS_REPORT.md', 'projects/APC5/CURRENT_STATUS.md'):
    assert (root / name).is_file(), name
for name in ('numpy','pandas','scipy','scikit-learn','matplotlib','seaborn','statsmodels','openpyxl','pyarrow','python-docx','joblib','pytest'):
    print(name, importlib.metadata.version(name))
for module in ('scipy','matplotlib','seaborn','statsmodels','openpyxl','pyarrow','docx','joblib','pytest'):
    importlib.import_module(module)
train=np.array([[1.],[2.],[3.]])
scaler=StandardScaler().fit(train)
assert np.allclose(scaler.mean_,[2.])
assert np.allclose(scaler.scale_,[np.sqrt(2/3)])
assert np.allclose(scaler.inverse_transform(scaler.transform([[100.]])),[[100.]])
# Synthetic lagged regression; no project data used.
u=np.random.default_rng(42).normal(size=200)
X=np.column_stack([u[1:-1],u[:-2]])
y=2*X[:,0]+0.5*X[:,1]
model=Ridge(alpha=0.001).fit(X[:150],y[:150])
assert np.max(np.abs(model.predict(X[150:])-y[150:]))<0.01
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'test.xlsx'
    pd.DataFrame({'x':[1,2]}).to_excel(p,index=False)
    assert pd.read_excel(p).x.tolist()==[1,2]
print('PASS: synthetic scaler, lagged Ridge, Excel; Python', sys.version)

