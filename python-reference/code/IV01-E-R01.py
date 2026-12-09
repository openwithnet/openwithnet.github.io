import os, subprocess, venv
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    venv.EnvBuilder(with_pip=False).create(tmp)
    exe=Path(tmp)/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
    env={k:v for k,v in os.environ.items() if k!='VIRTUAL_ENV'}
    out=subprocess.check_output([str(exe),'-c',"import sys,os; print(sys.prefix != sys.base_prefix); print('VIRTUAL_ENV' in os.environ)"],env=env,text=True).splitlines()
    assert out==['True','False']
    print('venv detected:',out[0]); print('activation variable present:',out[1])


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
