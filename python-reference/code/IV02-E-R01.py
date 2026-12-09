from importlib.metadata import Distribution
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    d=Path(tmp,'ow_demo-0.1.dist-info'); d.mkdir()
    (d/'METADATA').write_text('Name: ow-demo\nVersion: 0.1\n')
    (d/'entry_points.txt').write_text('[console_scripts]\now-demo = ow_demo.cli:main\n')
    dist=Distribution.at(d)
    ep=next(iter(dist.entry_points))
    assert dist.version=='0.1' and ep.value=='ow_demo.cli:main'
    print(dist.metadata['Name'],dist.version)
    print(ep.name,ep.value)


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
