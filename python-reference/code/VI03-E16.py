import hashlib, struct
import numpy as np
shape = (3,4)
raw = struct.pack('<12H', 90,95,100,105,110,115,120,125,130,135,140,145)
dtype = np.dtype('<u2')
if len(raw) != shape[0]*shape[1]*dtype.itemsize:
    raise ValueError('invalid payload size')
original_hash = hashlib.sha256(raw).hexdigest()
image = np.frombuffer(raw,dtype=dtype).reshape(shape)
roi = image[0:2,1:3]
corrected = roi.astype(np.float32,copy=True)
corrected -= 100.0
print('raw image:',image.tolist())
print('ROI shared:',np.shares_memory(roi,image))
print('corrected:',corrected.tolist())
print('mean:',float(corrected.mean()))
assert not image.flags.writeable
assert not np.shares_memory(corrected,image)
assert hashlib.sha256(raw).hexdigest() == original_hash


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
