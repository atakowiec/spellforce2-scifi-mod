import json, subprocess, itertools
def bed(cx,cy,n=4):
    out=[('roofmodule_base',cx,cy,0.1,0,1.0,'S')]
    for i,j in itertools.product(range(n),range(n)):
        out.append(('bush',cx-0.5+i*1.0/(n-1),cy-0.5+j*1.0/(n-1),0.2,(i*37+j*61)%360,1.6,'C'))
    return out
main=[('basemodule_E',-1.15,-1.9,0,180,1.0,'G'),           # greenhouse dome
      ('solarpanel',-2.1,-0.55,0,0,1.0,'S'),('solarpanel',-1.15,-0.55,0,0,1.0,'S'),
      ('watertower',2.4,-2.55,0,0,2.6,'C'),
      ('windturbine_low',2.55,0.55,0,-30,1.0,'S')]+bed(0.55,-0.1)+bed(0.75,-1.65)+bed(2.25,-1.0)
upg=main+[('basemodule_B',-1.0,0.75,0,0,0.9,'G'),('cargo_B_stacked',-2.55,0.75,0,10,0.9,'S'),
          ('watertower',-2.5,-3.0,0,0,2.0,'C')]+bed(2.0,-2.6,3)
for k,v in {'farm':main,'farmup':upg}.items():
    r=subprocess.run(['python3','/tmp/hq/compose3.py','--',json.dumps(v),f'/tmp/hq/raw_{k}.npz'],capture_output=True,text=True)
    print(k,[l for l in r.stdout.splitlines() if 'RAW' in l] or r.stderr[-800:])
