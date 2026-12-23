import sys, math, struct, numpy as np; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import sf2kit as k, drsc
# ---------- Human: twin-cannon turret on the observation deck + armour plates ----------
h=k.Proc()
h.frustum(0,0,8,6.10,1.06,6.55,0.95,'dark'); h.frustum(0,0,8,6.10,0.42,6.55,0.42,'dark',inward=True)
h.disc(0,0,8,6.55,0.42,0.95,'metal'); h.disc(0,0,8,6.10,0.42,1.06,'dark',up=False)
h.frustum(0,0,16,6.32,1.07,6.38,1.07,'glow')
for sx in (-0.28,0.28):
    h.beam((sx,6.33,-0.85),(sx,6.33,-2.05),0.16,'dark'); h.box((sx,6.33,-2.08),0.11,0.11,0.06,'glow')
    h.box((sx,6.33,-1.0),0.17,0.17,0.2,'metal')
h.box((0,6.75,0.75),0.32,0.18,0.22,'dark'); h.beam((0,6.9,0.75),(0,7.35,0.75),0.04,'metal'); h.box((0,7.4,0.75),0.06,0.06,0.06,'glow')
for kk in range(4):
    a=math.pi/4+kk*math.pi/2; c,s=math.cos(a),math.sin(a)
    h.box((c*0.82,3.0,s*0.82),0.06,0.55,0.06,'metal')  # armour ribs on shaft
# ---------- Elves: floating crystal halo above the deck ----------
e=k.Proc()
e.ring(0,0,32,7.15,7.27,1.45,1.62,'glow'); e.ring(0,0,32,4.25,4.31,0.95,1.02,'glow')
def crystal(p,cx,cy,cz,r,hgt):
    for q in range(4):
        a0=q*math.pi/2; a1=a0+math.pi/2; E=lambda a:(cx+r*math.cos(a),cy,cz+r*math.sin(a)); x0,y0,x1,y1=k.Q['glow']
        for apex,up in (((cx,cy+hgt,cz),1),((cx,cy-hgt*0.45,cz),-1)):
            p.tri(E(a0),E(a1),apex,(x0,y1),(x1,y1),((x0+x1)/2,y0),np.array([math.cos(a0+math.pi/4),0.5*up,math.sin(a0+math.pi/4)]))
for q in range(6):
    a=q*math.pi/3; crystal(e,1.55*math.cos(a),6.55,1.55*math.sin(a),0.14,0.45)
for q in range(8):
    a=q*math.pi/4+math.pi/8; crystal(e,0.88*math.cos(a),6.1,0.88*math.sin(a),0.07,0.32)
# ---------- Dwarves: armoured bunker ring around the base ----------
d=k.Proc()
d.frustum(0,0,8,0,2.75,1.35,2.45,'dark'); d.frustum(0,0,8,0,1.75,1.35,1.75,'metal',inward=True)
d.disc(0,0,8,1.35,1.75,2.45,'metal'); d.frustum(0,0,8,1.35,2.46,1.42,2.46,'glow')
for q in range(8):
    a=math.pi/8+q*math.pi/4+math.pi/8; c,s=math.cos(a),math.sin(a)
    d.box((c*2.62,0.85,s*2.62),0.09,0.1,0.09,'glass') if False else None
    # firing slit (glowing window) on each outer face
    am=q*math.pi/4+math.pi/8+math.pi/8
for q in range(8):
    a=(q+0.5)*math.pi/4+math.pi/8; c,s=math.cos(a),math.sin(a); t=np.array([-s,0,c])
    p0=np.array([c*2.66,0.72,s*2.66]); 
    d.quad(p0-t*0.45,p0+t*0.45,p0+t*0.45+[0,0.22,0],p0-t*0.45+[0,0.22,0],'glass',np.array([c,0,s]))
for q in range(4):
    a=q*math.pi/2+math.pi/8; c,s=math.cos(a),math.sin(a)
    d.box((c*2.2,1.62,s*2.2),0.28,0.26,0.28,'dark'); d.beam((c*2.2,1.66,s*2.2),(c*3.05,1.72,s*3.05),0.13,'metal'); d.box((c*3.08,1.72,s*3.08),0.08,0.08,0.08,'glow')
for name,p in (('human',h),('elves',e),('dwarves',d)):
    V,F=p.arrays(); V,F=k.merge((V,F)); k.write(V,F,f'building_realm_tower_upgrade_{name}.drs',f'building_realm_tower_upgrade_{name}.drs'); np.savez(os.path.join(k.WORK,f'tu_{name}.npz'),V=V,F=F)
k.decal('building_realm_tower_decal_dwarves.drs','building_realm_tower_decal_dwarves.drs',scale=1.3)
# ---------- preview: tower + each upgrade ----------
tw=drsc.parse(open(k.TOWER_REF,'rb').read())
mf=[v for i,v in tw['payload'].items() if tw['infos'][i]['magic']==-1900395636][0]
vc,fc=struct.unpack_from('<ii',mf,36); TF=np.frombuffer(mf,'<u2',3*fc,44).reshape(-1,3).astype(int); TV=np.frombuffer(mf,'<f4',8*vc,44+6*fc+9).reshape(-1,8).copy()
TV[:,6]=0.75+TV[:,6]*0.25; TV[:,7]=TV[:,7]*0.5
for i,name in enumerate(('human','elves','dwarves')):
    z=np.load(os.path.join(k.WORK,f'tu_{name}.npz')); V=z['V'].copy(); F=z['F'].astype(int); V[:,0]+=0; 
    allV=np.concatenate([TV,V]); allF=np.concatenate([TF,F+len(TV)])
    k.obj(allV,allF,os.path.join(k.WORK,f'tu_prev_{name}.obj'))
