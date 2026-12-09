import json, hashlib, math
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

def validate(ds):
    if ds['schema_version']!='1.0' or ds['time_unit']!='h' or ds['unit']!='1':
        raise ValueError('unsupported schema or unit')
    seen=set()
    for r in ds['records']:
        t,v,s=r['time'],r['value'],r['status']
        if not isinstance(r['sample_id'],str) or not r['sample_id'].strip():
            raise ValueError('sample ID')
        if type(t) not in (int,float) or not math.isfinite(t) or t<0:
            raise ValueError('time')
        key=(r['sample_id'],t)
        if key in seen: raise ValueError('duplicate coordinate')
        seen.add(key)
        if s=='valid':
            if type(v) not in (int,float) or not math.isfinite(v) or v<0:
                raise ValueError('invalid measurement')
        elif s=='below_lod':
            if v is not None or type(r['lod']) not in (int,float) or not math.isfinite(r['lod']) or r['lod']<=0:
                raise ValueError('LOD contract')
        elif s=='not_measured':
            if v is not None: raise ValueError('missing contract')
        else: raise ValueError('unknown status')

def reject_constant(s):
    raise ValueError(s)

ds={'schema_version':'1.0','assay':'OD600','unit':'1','time_unit':'h',
    'records':[{'sample_id':'S01','time':0,'value':0.,'status':'valid'},
               {'sample_id':'S01','time':2,'value':.42,'status':'valid'},
               {'sample_id':'S02','time':2,'value':None,'status':'below_lod','lod':.01}]}
validate(ds)
with TemporaryDirectory() as d:
    p=Path(d)/'dataset.json'
    raw=json.dumps(ds,allow_nan=False,ensure_ascii=False).encode('utf-8')
    expected=hashlib.sha256(raw).hexdigest()
    p.write_bytes(raw)
    restored=p.read_bytes()
    assert hashlib.sha256(restored).hexdigest()==expected
    result=json.loads(restored,parse_constant=reject_constant)
    validate(result)
    assert result==ds
    valid=np.array([r['value'] for r in result['records'] if r['status']=='valid'],dtype=np.float64)
    print('valid observations:',valid.tolist())
    print('excluded:',len(result['records'])-len(valid))
    print('sha256:',expected)
    result['records'].append(result['records'][0].copy())
    try: validate(result)
    except ValueError as e: print('rejected:',e)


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
