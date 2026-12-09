import hashlib, io, json, platform, tempfile
from pathlib import Path
from importlib.metadata import version
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
raw=b'sample_id,time_h,od600,status\nS1,0,0.10,VALID\nS1,1,0.15,VALID\nS1,2,0.225,VALID\nS1,3,0.3375,VALID\nS1,4,1.5,QC_FAILED\n'
source_hash=hashlib.sha256(raw).hexdigest()
frame=pd.read_csv(io.BytesIO(raw))
assert not frame[['sample_id','time_h']].isna().any().any()
assert not frame.duplicated(['sample_id','time_h']).any()
assert frame.status.isin(['VALID','QC_FAILED']).all()
valid=frame.loc[frame.status.eq('VALID')].sort_values('time_h')
t=valid.time_h.to_numpy(dtype=np.float64,copy=True)
y=valid.od600.to_numpy(dtype=np.float64,copy=True)
assert len(t)>=3 and np.isfinite(t).all() and np.isfinite(y).all()
assert np.all(np.diff(t)>0) and np.all(y>0)
fit=least_squares(lambda p:p[0]*np.exp(p[1]*t)-y,[.09,.3],bounds=([0,0],[np.inf,2]))
assert fit.success
rmse=float(np.sqrt(np.mean(fit.fun**2)))
assert rmse<1e-6
assert hashlib.sha256(raw).hexdigest()==source_hash
with tempfile.TemporaryDirectory() as folder:
    out=Path(folder)
    grid=np.linspace(t.min(),t.max(),100)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.scatter(t,y,label='Valid observations')
    ax.plot(grid,fit.x[0]*np.exp(fit.x[1]*grid),label='Fitted model')
    ax.set(xlabel='Time (h)',ylabel='OD600 (dimensionless)'); ax.legend()
    fig.tight_layout(); fig.savefig(out/'fit.svg'); plt.close(fig)
    run={'source_sha256':source_hash,'model':'a*exp(r*t_h)',
         'python':platform.python_version(),'os':platform.system(),
         'versions':{name:version(name) for name in ['numpy','pandas','scipy','matplotlib']},
         'a':float(fit.x[0]),'r_per_h':float(fit.x[1]),'rmse':rmse,
         'n_valid':len(t),'n_excluded':len(frame)-len(t),
         'figure_sha256':hashlib.sha256((out/'fit.svg').read_bytes()).hexdigest()}
    (out/'run.json').write_text(json.dumps(run,indent=2),encoding='utf-8')
    print((out/'run.json').read_text())


# --- License for this downloadable source file ---
# MIT License
#
# Copyright (c) 2026 HK Yoon
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
