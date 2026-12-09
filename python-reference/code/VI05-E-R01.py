import numpy as np
signal=np.array([10.,20.,30.,40.]); background=np.array([2.,0.,np.nan,4.])
valid=np.isfinite(signal)&np.isfinite(background)&(background!=0)
result=np.full(signal.shape,np.nan,dtype=np.float64)
with np.errstate(divide='raise',invalid='raise'):
    np.divide(signal,background,out=result,where=valid)
assert np.isnan(result[~valid]).all()
np.testing.assert_allclose(result[valid],[5.,10.])
print(result)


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
