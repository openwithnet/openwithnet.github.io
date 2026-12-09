from dataclasses import dataclass
from math import isfinite
@dataclass(frozen=True)
class Reading:
    sample_id: str
    time_h: float
    od600: float
    def __post_init__(self):
        if not isinstance(self.sample_id,str) or not self.sample_id.strip():
            raise ValueError('empty sample ID')
        for value in (self.time_h,self.od600):
            if type(value) not in (int,float) or not isfinite(value) or value < 0:
                raise ValueError('invalid numeric field')
print(Reading('S01',2.0,0.42))
try:
    Reading('S01',2.0,float('nan'))
except ValueError as e:
    print('rejected:',e)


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
