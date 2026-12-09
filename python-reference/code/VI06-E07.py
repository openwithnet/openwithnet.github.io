from pathlib import Path
import tempfile
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
t=np.array([0.,1.,2.,3.]); y=np.array([.10,.15,.225,.3375])
grid=np.linspace(0,3,100)
fig,ax=plt.subplots(figsize=(6,4))
ax.scatter(t,y,label='Observed')
ax.plot(grid,.10*np.exp(np.log(1.5)*grid),label='Model')
ax.set(xlabel='Time (h)',ylabel='OD600 (dimensionless)',title='Synthetic growth example')
ax.legend(); fig.tight_layout()
with tempfile.TemporaryDirectory() as d:
    out=Path(d)/'growth.svg'; fig.savefig(out)
    assert out.stat().st_size>0
    print('SVG written:',out.name)
plt.close(fig)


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
