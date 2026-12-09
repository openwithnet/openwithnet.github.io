import os
os.environ['JAX_PLATFORMS']='cpu'
import jax
import jax.numpy as jnp
import numpy as np
from time import perf_counter
@jax.jit
def correct(x):
    return jnp.maximum(x-30,0)
x=jnp.arange(10000,dtype=jnp.float32)
x.block_until_ready()
for label in ('first','second'):
    t=perf_counter(); y=correct(x).block_until_ready(); dt=perf_counter()-t
    np.testing.assert_array_equal(np.asarray(y),np.maximum(np.arange(10000,dtype=np.float32)-30,0))
    print(label,f'{dt*1000:.3f} ms')
print(jax.default_backend(),jax.__version__)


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
