import pandas as pd
obs=pd.DataFrame({'sample_id':['A','A','B'],'time_h':[0,1,0]})
meta=pd.DataFrame({'sample_id':['A','B'],'condition':['control','treated']})
assert obs.sample_id.notna().all() and meta.sample_id.notna().all()
joined=obs.merge(meta,on='sample_id',how='left',validate='many_to_one',indicator=True)
assert joined['_merge'].eq('both').all() and len(joined)==len(obs)
print(joined.to_string(index=False))
try:
    obs.merge(pd.concat([meta,meta.iloc[:1]]),on='sample_id',validate='many_to_one')
except pd.errors.MergeError:
    print('duplicate metadata key rejected')
else:
    raise AssertionError('expected MergeError')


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
