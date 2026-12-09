import math, json, platform, hashlib, sys
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_EVEN, localcontext
raw = ['0.412', '0.418', '0.421', '0.415']
blank = '0.050'
xs = [float(t) for t in raw]
b = float(blank)
assert all(math.isfinite(v) and v >= b >= 0 for v in xs)
reference = sum((Fraction(t)-Fraction(blank) for t in raw), Fraction())/len(raw)
result = math.fsum(v-b for v in xs)/len(xs)
# Compare exact binary result to exact decimal-input reference.
error = abs(Fraction(result)-reference)
tolerance = Fraction('0.000000000001')
assert error <= tolerance
with localcontext(prec=40):
    display = Decimal.from_float(result).quantize(Decimal('0.001'), rounding=ROUND_HALF_EVEN)
    exact_display = (Decimal(reference.numerator) / Decimal(reference.denominator)).quantize(Decimal('0.001'), rounding=ROUND_HALF_EVEN)
record = {
    'input_sha256': hashlib.sha256(json.dumps([raw,blank]).encode()).hexdigest(),
    'python': platform.python_version(), 'platform': platform.machine(),
    'float_mantissa_bits': sys.float_info.mant_dig,
    'algorithm': 'math.fsum of blank-corrected values / n',
    'reference': str(reference), 'result_hex': result.hex(),
    'absolute_error': str(error), 'absolute_tolerance': str(tolerance),
    'display_OD600': str(display), 'reference_display_OD600': str(exact_display), 'status': 'PASS'
}
print(json.dumps(record, indent=2))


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
