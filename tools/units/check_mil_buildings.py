"""structure check of the new building files against the installed ones: same nodes, sane geometry, textures present, locators only moved"""
import sys,os,struct,numpy as np; from cfg import *; import drsc; from model import load_static; NEW,OLD=sys.argv[1],sys.argv[2]
for f in sorted(os.listdir(NEW)):
    if not f.endswith('.drs'): continue
    a,b=[drsc.parse(open(f'{d}/{f}','rb').read()) for d in(NEW,OLD)]; assert [x['magic'] for x in a['infos']]==[x['magic'] for x in b['infos']],f
    for m in load_static(f'{NEW}/{f}'):
        V,F=m['V'],m['F']; assert np.isfinite(V).all() and F.max()<len(V)<65535 and np.isfinite(m['N']).all() and np.isfinite(m['UV']).all(); ln=np.linalg.norm(m['N'],axis=1); assert 'decal' in f or abs(ln-1).max()<.02,(f,ln.min(),ln.max())
        for t in [q[1] for q in m['tex']]: assert os.path.exists(f'{NEW}/{t}.dds') or os.path.exists(f'{OLD}/{t}.dds'),(f,t)
    L=[]
    for q in(a,b): i=[i for i,x in enumerate(q['infos']) if x['magic']==-196433635]; z=q['payload'][i[0]] if i else b''; L.append([(struct.unpack_from('<i',z,60+52*k)[0],np.round(struct.unpack_from('<3f',z,48+52*k),2).tolist()) for k in range(struct.unpack_from('<i',z,8)[0])] if z else [])
    assert [x[0] for x in L[0]]==[x[0] for x in L[1]]; print('ok',f[15:],len(V),'moved',[(p[0],q[1],p[1]) for p,q in zip(*L) if p[1]!=q[1]])
