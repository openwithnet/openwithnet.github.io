raw = bytearray(b'abc')
with memoryview(raw) as v:
    with v.toreadonly() as ro:
        raw[0] = ord('z')
        print(ro.tobytes())
        try:
            ro[0] = 1
        except TypeError as e:
            print(type(e).__name__)
        try:
            raw.append(100)
        except BufferError as e:
            print(type(e).__name__)
raw.append(100)
print(raw)
try:
    v[0]
except ValueError as e:
    print(type(e).__name__)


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
