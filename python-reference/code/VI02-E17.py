import math,json,sys
from statistics import fmean,stdev,quantiles,NormalDist
from random import Random
control=[.42,.46,.43,.45,.48,.44]
treated=[.51,.55,.53,.58,.54,.56]
for group in (control,treated):
    assert len(group)>=2 and all(math.isfinite(v) and v>=0 for v in group)
rng=Random(2026)
diffs=[fmean(rng.choices(treated,k=len(treated)))-fmean(rng.choices(control,k=len(control))) for _ in range(5000)]
q=quantiles(diffs,n=100,method='inclusive')
result={'python':sys.version.split()[0],'seed':2026,'unit':'OD600 (dimensionless)',
        'experimental_unit':'independent culture (synthetic)',
        'missing_policy':'reject','bootstrap_replicates':5000,
        'groups':{name:{'n':len(v),'mean':fmean(v),'sd':stdev(v)} for name,v in [('control',control),('treated',treated)]},
        'mean_difference':fmean(treated)-fmean(control),
        'bootstrap_percentile_interval':[q[1],q[97]],
        'simulated_control':NormalDist(fmean(control),stdev(control)).samples(3,seed=17),
        'simulation_seed':17}
assert math.isclose(result['mean_difference'],.09833333333333333,abs_tol=1e-12)
print(json.dumps(result,indent=2))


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
