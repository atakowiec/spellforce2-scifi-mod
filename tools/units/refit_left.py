"""Weapon slot 7 (crossbow, bows) is attached to Fig_palm_l. The rifle is designed in palm_r space; both hands are locked
to it, so palm_l = LREL @ palm_r and the vertices only need v_left = v_right @ inv(LREL)."""
from anims import *; from export import D,place_gun; from sf2fig import *
d=OUT+'/step8'; os.makedirs(d,exist_ok=True); I=np.linalg.inv(LREL); k=D['rifle']
tv=lambda V:(np.c_[V,np.ones(len(V))]@I)[:,:3]; V,N=place_gun(k,'orig'); lv,_=place_gun(dict(V=k['lowV'],N=k['lowV']),'orig')
write_static(X+'weapon_human_scout_crossbow.drs',d+'/weapon_realm_mechs_crossbow.drs',dict(V=tv(V).astype('f4'),N=(N@I[:3,:3]).astype('f4'),UV=k['UV'],F=k['F'][:,::-1],lowV=tv(lv),lowF=k['lowF'][:,::-1]),'weapon_realm_mech_rifle_col','weapon_realm_mech_rifle_spec')
w=load_static(d+'/weapon_realm_mechs_crossbow.drs')[0]; a,b,c=(w['V'][w['F'][:,q]] for q in range(3)); print('det',np.linalg.det(I[:3,:3]).round(4),'outward',((np.cross(b-a,c-a)*w['N'][w['F']].sum(1)).sum(1)>0).mean(),w['tex'][0][1])
for n in ('idle','idlespecial','die','hit1','hit2','hit3'):
    x=Anim(rd(X+f'figure_human_scout_{n}.ska')); e=[]
    for t in np.linspace(0,.99,30): Wd=world(sk,x,t); L=Wd[ID['palm_l']]@np.linalg.inv(Wd[ID['palm_r']]); e.append((np.linalg.norm(L[3,:3]-LREL[3,:3]),np.degrees(np.arccos(np.clip((np.trace(L[:3,:3]@LREL[:3,:3].T)-1)/2,-1,1)))))
    print(n,'grip offset cm / degrees, worst',np.max(e,0).round(2))
