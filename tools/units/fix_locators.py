"""Moves only the torch (17) and banner (13) locators of the finished mech castle and stronghold; geometry stays byte-identical."""
from magma import *; import fortress as Q; h=np.sqrt(.5); os.makedirs(OUT+'/bfix',exist_ok=True)
for n,L in(('castle_main',Q.CASTLE_LOC),('human_order_stronghold_main',Q.STRONG_LOC)):
    f=f'building_realm_{n}.drs'; p=drsc.parse(rd(f'{OUT}/buildings/{f}')); pl=dict(p['payload']); i=idx(-196433635,p); o=pl[i]; pl[i]=locators(o,{k:((x+y)*h,z,(-x+y)*h) for k,(x,y,z) in L.items()}); open(f'{OUT}/bfix/{f}','wb').write(drsc.build(p,pl))
    q=drsc.parse(rd(f'{OUT}/bfix/{f}')); assert all(a==b for (k,a),(_,b) in zip(sorted(p['payload'].items()),sorted(q['payload'].items())) if k!=i); print(n,sum(a!=b for a,b in zip(o,pl[i])),'bytes differ',{k:tuple(np.round(((x+y)*h,z,(-x+y)*h),2)) for k,(x,y,z) in L.items() if k[0] in(13,17)})
