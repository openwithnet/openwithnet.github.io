import subprocess, sys, os
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    Path(tmp,'ow_recovery_demo_module.py').write_text('value = 1')
    env = {k:v for k,v in os.environ.items() if not k.startswith('PYTHON')}
    for args, expected in [([],True),(['-P'],False),(['-I'],False)]:
        result = subprocess.check_output([sys.executable,*args,'-c',"import importlib.util; print(importlib.util.find_spec('ow_recovery_demo_module') is not None)"],cwd=tmp,env=env,text=True).strip()
        assert result == str(expected)
        print(args or ['default'],result)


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
