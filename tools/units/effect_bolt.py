"""The VISIBLE crossbow projectile: a Mesh element inside effect_misc_bolttrail_sound.xml (originally ME_Arrow.drs), not projectile_*.drs.
usage: effect_bolt.py <current effect xml>"""
from cfg import *; from sf2fig import *; import dds_tools,re,sys; from PIL import Image
import xml.dom.minidom as M
D=OUT+'/step5'; os.makedirs(D,exist_ok=True); n=8
P=[(-.20,0,1.),(-.08,.055,.95),(.10,.040,.75),(.75,0,0.)]   # z, radius, v ; tip at -z like ME_Arrow
V=[];N=[];U=[];F=[]
for a in range(3):
    for i in range(n):
        q=np.array([(r*np.cos(2*np.pi*j/n),r*np.sin(2*np.pi*j/n),z) for z,r,_ in (P[a],P[a+1]) for j in (i,i+1)]); uv=[(k,v) for *_,v in (P[a],P[a+1]) for k in (.2,.8)]
        c=[np.cross(q[1]-q[0],q[3]-q[0]),np.cross(q[3]-q[0],q[2]-q[0])]; no=max(c,key=np.linalg.norm); no=no/np.linalg.norm(no); no=no if no@(q.mean(0)*[1,1,0])>0 else -no; b=len(V); V+=list(q); N+=[no]*4; U+=uv
        for f in ((0,1,3),(0,3,2)):
            cr=np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]])
            if np.linalg.norm(cr)>1e-9: F.append([b+k for k in (f if cr@no>0 else f[::-1])])
V=np.array(V,'f4');F=np.array(F); write_static(X+'me_arrow.drs',D+'/ME_RealmMech_Bolt.drs',dict(V=V,N=np.array(N,'f4'),UV=np.clip(np.array(U,'f4'),.02,.98),F=F,lowV=V,lowF=F),'TX_RealmMech_Bolt_col','TX_RealmMech_Bolt_spec')
y=np.linspace(0,1,64)[:,None,None]; a=np.broadcast_to(np.array([30,140,255])*(1-y)+np.array([215,253,255])*y,(64,64,3)); al=np.full((64,64),255)
dds_tools.write_dds(Image.fromarray(np.dstack([a,al]).astype('u1')),D+'/TX_RealmMech_Bolt_col.dds','DXT3'); dds_tools.write_dds(Image.fromarray(np.dstack([a*.35,al]).astype('u1')),D+'/TX_RealmMech_Bolt_spec.dds','DXT3')
s=open(sys.argv[1],newline='').read(); i,j,k=s.index('name="Kern Hell'),s.index('name="trail"'),s.index('<Element type="Mesh"'); 
def tr(b,name,vals):
    e=' '.join(f'value{x+1}="{v:.8f}"' for x,v in enumerate(vals)) if len(vals)>1 else f'value="{vals[0]:.8f}"'; r,c=re.subn(r'(<Track type="'+re.escape(name)+r'"[^>]*>\s*<Entry index="0.00000000" )[^/]*/>',lambda m:m[1]+e+' />',b); assert c==1,(name,c); return r
core,trail,mesh=s[i:j],s[j:k],s[k:]
for nme,v in (('Start Color',(.35,.85,1)),('End Color',(.10,.45,1)),('Start Size ',(.34,))): core=tr(core,nme,v)
for nme,v in (('Start Color',(.25,.80,1)),('End Color',(.05,.25,.95)),('Start Alpha ',(.75,)),('Particle BlendMode',(1,)),('Start Size ',(.26,))): trail=tr(trail,nme,v)
assert mesh.count('ME_Arrow.drs')==1; o=s[:i]+core+trail+mesh.replace('ME_Arrow.drs','ME_RealmMech_Bolt.drs'); M.parseString(o.encode()); open(D+'/effect_misc_bolttrail_sound.xml','w',newline='').write(o)
w=load_static(D+'/ME_RealmMech_Bolt.drs')[0]; a,b,c=(w['V'][w['F'][:,q]] for q in range(3)); print(len(w['V']),len(w['F']),'outward',((np.cross(b-a,c-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['V'].min(0),w['V'].max(0),w['tex'],'nan',np.isnan(w['N']).any())
