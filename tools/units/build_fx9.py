"""Realm Tower shot: abilities 148 (tower) and 149 (tower with human upgrade). Same file names as the originals, so no change in GameData.cff.
148: ice blue lance with three energy rings. 149: two amber bolts side by side. Impacts get the same colours. Tips point to -z."""
from fx import *; from sf2fig import *; import dds_tools; from PIL import Image
D=OUT+'/fx9'; os.makedirs(D,exist_ok=True); O=os.path.join(HERE,'..','..','extracted','tower_shot')+'/'
rdx=lambda f:open(O+f+'.xml',encoding='latin1',newline='').read()
class G:
    def __init__(s): s.V=[];s.N=[];s.U=[];s.F=[]
    def quad(s,q,c,uv):
        q=np.asarray(q,float); n=max((np.cross(q[1]-q[0],q[3]-q[0]),np.cross(q[3]-q[0],q[2]-q[0])),key=np.linalg.norm); n/=np.linalg.norm(n); n=n if n@(q.mean(0)-c)>0 else -n; b=len(s.V); s.V+=list(q); s.N+=[n]*4; s.U+=uv
        for f in((0,1,3),(0,3,2)):
            cr=np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]])
            if np.linalg.norm(cr)>1e-9: s.F.append([b+k for k in(f if cr@n>0 else f[::-1])])
    def spindle(s,P,u,n=8,x=0):
        for a in range(len(P)-1):
            for i in range(n):
                q=[(x+r*np.cos(2*np.pi*j/n),r*np.sin(2*np.pi*j/n),z) for z,r,_ in P[a:a+2] for j in(i,i+1)]; s.quad(q,np.array([x,0,np.mean([p[2] for p in q])]),[(k,v) for *_,v in P[a:a+2] for k in(u-.1,u+.1)])
    def ring(s,z,R,r,u,v,n=12,m=4):
        p=lambda i,j:((R+r*np.cos(2*np.pi*j/m))*np.cos(2*np.pi*i/n),(R+r*np.cos(2*np.pi*j/m))*np.sin(2*np.pi*i/n),z+1.4*r*np.sin(2*np.pi*j/m))
        for i in range(n):
            a=2*np.pi*(i+.5)/n
            for j in range(m): s.quad([p(i,j),p(i+1,j),p(i,j+1),p(i+1,j+1)],np.array([R*np.cos(a),R*np.sin(a),z]),[(u,v)]*4)
    def save(s,f):
        V=np.array(s.V,'f4'); F=np.array(s.F); write_static(X+'me_arrow.drs',f'{D}/{f}.drs',dict(V=V,N=np.array(s.N,'f4'),UV=np.clip(np.array(s.U,'f4'),.02,.98),F=F,lowV=V,lowF=F),'TX_RealmTower_Shot_col','TX_RealmTower_Shot_spec')
        w=load_static(f'{D}/{f}.drs')[0]; a,b,c=(w['V'][w['F'][:,q]] for q in range(3)); print(f,'tris',len(w['F']),'outward',((np.cross(b-a,c-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['V'].min(0).round(2),w['V'].max(0).round(2),w['tex'],'nan',np.isnan(w['N']).any())
B,A=.25,.75
g=G(); g.spindle([(-1.05,0,1.),(-.72,.085,.97),(-.15,.060,.80),(1.05,0,.05)],B)
for z,R in((-.42,.27),(.02,.21),(.42,.15)): g.ring(z,R,.022,B,.62)
g.save('ME_RealmTower_Lance')
g=G()
for x in(-.17,.17): g.spindle([(-.62,0,1.),(-.42,.090,.95),(-.05,.075,.75),(.62,0,.0)],A,x=x)
g.save('ME_RealmTower_Twin')
y=np.linspace(0,1,64)[:,None,None]; half=lambda a,b:np.broadcast_to(np.array(a)*(1-y)+np.array(b)*y,(64,32,3)); im=np.concatenate([half((40,130,255),(225,250,255)),half((255,96,10),(255,244,200))],1); al=np.full((64,64),255)
dds_tools.write_dds(Image.fromarray(np.dstack([im,al]).astype('u1')),D+'/TX_RealmTower_Shot_col.dds','DXT3'); dds_tools.write_dds(Image.fromarray(np.dstack([im*.35,al]).astype('u1')),D+'/TX_RealmTower_Shot_spec.dds','DXT3')
s=rdx('effect_arrow_tower_trajectory'); core,trail,mesh=elements(s); LI=[e for e in elements(src('effect_fireball_tower_trajectory')) if 'type="Light"' in e][0]
def put(f,like,els): h=like[:like.index('<Element')]; o=h+'\r\n  '.join(els)+'\r\n</Effect>'; M.parseString(o.encode('latin1')); open(f'{D}/{f}.xml','w',encoding='latin1',newline='').write(o)
def em(b,name,n,**k): b=tr(b,**{**dict(Random_Color=0,Random_Luminance=0),**k},Particles=n); b=re.sub(r'particles="\d+"',f'particles="{n}"',b,count=1); return re.sub(r'name="[^"]*"',f'name="{name}"',b,count=1)
me=lambda n,z:tr(mesh.replace('ME_Arrow.drs',n+'.drs'),Translate=(0,0,z)); li=lambda c,r:tr(LI,Color=c,Radiance=r)
assert mesh.count('ME_Arrow.drs')==1
put('effect_arrow_tower_trajectory',s,[em(core,'core',60,Start_Color=(.45,.80,1),End_Color=(.10,.40,1),Start_Size=.42,End_Size=.08,Translate=(0,0,-.9)),
    em(trail,'trail',220,Start_Color=(.40,.78,1),End_Color=(.05,.20,1),Start_Alpha=.85,Start_Size=.36,Trail_Length=6,Translate=(0,0,-.5)),me('ME_RealmTower_Lance',-.3),li((.35,.70,1),2.2)])
TT=lambda x,n:em(trail,n,130,Start_Color=(1,.62,.16),End_Color=(.95,.14,.02),Start_Alpha=.85,Start_Size=.30,Trail_Length=4.5,Translate=(x,0,-.5)); CC=lambda x,n:em(core,n,30,Start_Color=(1,.80,.40),End_Color=(1,.32,.04),Start_Size=.36,End_Size=.08,Translate=(x,0,-.65))
put('effect_arrow_tower_improved_trajectory',s,[CC(-.17,'core_l'),CC(.17,'core_r'),TT(-.17,'trail_l'),TT(.17,'trail_r'),me('ME_RealmTower_Twin',-.3),li((1,.60,.18),2.6)])
for f,a,b,c in(('effect_arrow_tower_hit',(.55,.85,1),(.06,.30,1),(.35,.70,1)),('effect_arrow_tower_improved_hit',(1,.74,.30),(1,.22,.03),(1,.58,.16))):
    h=rdx(f); gl,sp,l=elements(h); put(f,h,[tr(gl,Start_Color=tuple(.67*q for q in a),End_Color=tuple(.67*q for q in b),Start_Emissive_Color=b,End_Emissive_Color=tuple(.67*q for q in a)),tr(sp,Start_Color=a,End_Color=b),tr(l,Color=c)])
print({f:os.path.getsize(D+'/'+f) for f in sorted(os.listdir(D))})
