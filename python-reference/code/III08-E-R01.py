from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
items=iter(range(10)); seen=set(); peak=0
with ThreadPoolExecutor(max_workers=2) as pool:
    pending=set()
    def refill():
        while len(pending)<3:
            try: item=next(items)
            except StopIteration: break
            pending.add(pool.submit(lambda x:x,item))
    refill()
    while pending:
        peak=max(peak,len(pending))
        done,pending=wait(pending,return_when=FIRST_COMPLETED)
        for f in done: seen.add(f.result())
        refill()
assert seen==set(range(10)) and peak<=3
print('10 sample IDs verified; submission window <= 3')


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
