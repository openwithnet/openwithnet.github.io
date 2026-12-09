import hashlib, json, platform, timeit
from statistics import median
import numpy as np
rng=np.random.default_rng(2026)
raw=rng.integers(0,4096,size=(512,512),dtype=np.uint16)
sha=lambda a:hashlib.sha256(a.tobytes()).hexdigest()
original=sha(raw)
x=raw.astype(np.float32)
background=np.float32(128)
y=np.empty_like(x)
z=np.empty_like(x)
def scalar():
    return np.array([max(float(v)-128,0) for v in x.flat],dtype=np.float32).reshape(x.shape)
def vector():
    np.subtract(x,background,out=y)
    np.maximum(y,0,out=y)
    return y
def chunked():
    for i in range(0,x.shape[0],64):
        s=slice(i,i+64)
        np.subtract(x[s],background,out=z[s])
        np.maximum(z[s],0,out=z[s])
    return z
ref=scalar()
for f in (vector,chunked):
    np.testing.assert_array_equal(f(),ref)
    assert not np.shares_memory(f(),raw)
record={'python':platform.python_version(),'numpy':np.__version__,
        'shape':raw.shape,'input_dtype':str(raw.dtype),'output_dtype':str(y.dtype),
        'raw_sha256':original,'seed':2026,'background':128,
        'scope':'warm compute only; output buffers preallocated for array methods'}
record['median_ms']={f.__name__:round(1000*median(timeit.repeat(f,number=3,repeat=5))/3,4) for f in (vector,chunked)}
assert sha(raw)==original
print(json.dumps(record,indent=2))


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
