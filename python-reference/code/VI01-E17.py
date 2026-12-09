import numpy as np
print('NumPy:', np.__version__)
xs = np.array([16777216., 1., -16777216.], dtype=np.float32)
print('float32 accumulation:', np.sum(xs, dtype=np.float32))
print('float64 accumulation:', np.sum(xs, dtype=np.float64))
y = np.array([16777217.], dtype=np.float32)
print('stored then widened:', y.astype(np.float64))
print('eps:', np.finfo(np.float32).eps, np.finfo(np.float64).eps)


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
