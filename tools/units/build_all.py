"""One entry point, always in this order: model+textures -> step1 -> step2 (step1 + bolt + own animations)"""
import subprocess,sys,shutil,os
from cfg import *; O=OUT
def run(*a): subprocess.run([sys.executable,os.path.join(HERE,a[0]),*a[1:]],check=True)
if '--skip-bake' not in sys.argv: run('tex.py')
for d in ('step1','step2'): shutil.rmtree(f'{O}/{d}',ignore_errors=True)
run('export.py'); shutil.copytree(f'{O}/step1',f'{O}/step2'); run('bolt.py'); run('anims.py')
