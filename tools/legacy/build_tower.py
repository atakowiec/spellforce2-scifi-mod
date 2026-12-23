import struct, math, sys, io
import numpy as np
sys.path.insert(0,'/root/drs'); import drsc, nativemesh
from PIL import Image

# ---------- geometry (game space: y up) ----------
V=[]; F=[]
M=0.03
Q={'metal':(0+M,0+M,.5-M,.5-M),'glass':(.5+M,0+M,1-M,.5-M),'glow':(0+M,.5+M,.5-M,1-M),'dark':(.5+M,.5+M,1-M,1-M)}
def tri(a,b,c,ua,ub,uc,out=None):
    a,b,c=map(np.array,(a,b,c)); n=np.cross(b-a,c-a); L=np.linalg.norm(n)
    if L<1e-9: return
    n=n/L
    if out is not None and np.dot(n,out)<0: b,c=c,b; ub,uc=uc,ub; n=-n
    i=len(V)
    for p,uv in ((a,ua),(b,ub),(c,uc)): V.append((*p,*n,*uv))
    F.append((i,i+1,i+2))
def quad(bl,br,tr,tl,tex,out,u0=0,u1=1,v0=0,v1=1):
    x0,y0,x1,y1=Q[tex]; U=lambda u:x0+(x1-x0)*u; W=lambda v:y1-(y1-y0)*v  # v=0 bottom of face -> image lower
    a,b,c,d=(U(u0),W(v0)),(U(u1),W(v0)),(U(u1),W(v1)),(U(u0),W(v1))
    tri(bl,br,tr,a,b,c,out); tri(bl,tr,tl,a,c,d,out)
def ring_pt(r,y,a): return (r*math.cos(a),y,r*math.sin(a))
def frustum(n,y0,r0,y1,r1,tex,rot=0,alt=None,vt=1,inward=False):
    for k in range(n):
        a0=rot+2*math.pi*k/n; a1=rot+2*math.pi*(k+1)/n; am=(a0+a1)/2
        out=np.array([math.cos(am),0,math.sin(am)])*(-1 if inward else 1)
        t=alt[k%len(alt)] if alt else tex
        quad(ring_pt(r0,y0,a0),ring_pt(r0,y0,a1),ring_pt(r1,y1,a1),ring_pt(r1,y1,a0),t,out,0,1,0,vt)
def cap(n,y,r,tex,up=True,rot=0):
    x0,y0_,x1,y1_=Q[tex]; cu,cv=(x0+x1)/2,(y0_+y1_)/2; hs=(x1-x0)/2
    for k in range(n):
        a0=rot+2*math.pi*k/n; a1=rot+2*math.pi*(k+1)/n
        tri((0,y,0),ring_pt(r,y,a0),ring_pt(r,y,a1),(cu,cv),(cu+hs*math.cos(a0),cv+hs*math.sin(a0)),(cu+hs*math.cos(a1),cv+hs*math.sin(a1)),np.array([0,1 if up else -1,0]))
def annulus(n,y,ri,ro,tex,up=True):
    for k in range(n):
        a0=2*math.pi*k/n; a1=2*math.pi*(k+1)/n
        quad(ring_pt(ri,y,a0),ring_pt(ri,y,a1),ring_pt(ro,y,a1),ring_pt(ro,y,a0),tex,np.array([0,1 if up else -1,0]))
def band(n,y0,y1,ri,ro,tex):  # floating ring with rectangular cross-section
    frustum(n,y0,ro,y1,ro,tex); frustum(n,y0,ri,y1,ri,tex,inward=True)
    annulus(n,y1,ri,ro,tex,True); annulus(n,y0,ri,ro,tex,False)

R8=math.pi/8
# base platform
frustum(8,0.0,1.30,0.30,1.18,'dark',rot=R8); annulus(8,0.30,0.95,1.18,'dark'); 
frustum(8,0.30,0.95,0.55,0.90,'metal',rot=R8)
# glowing seam on the base
frustum(8,0.55,0.91,0.62,0.91,'glow',rot=R8); annulus(8,0.62,0.80,0.91,'dark')
# shaft: 3 tapering sections, alternating metal / window faces
secs=[(0.62,0.80,2.30,0.72),(2.30,0.72,3.90,0.64),(3.90,0.64,5.30,0.56)]
for i,(y0,r0,y1,r1) in enumerate(secs):
    frustum(8,y0,r0,y1,r1,'metal',rot=R8+(math.pi/8 if False else 0),alt=['metal','glass'])
# 4 support fins on the diagonals
for k in range(4):
    a=math.pi/4+k*math.pi/2; c,s=math.cos(a),math.sin(a); t=np.array([-s,0,c])*0.06; o=np.array([c,0,s])
    p=lambda r,y:np.array([c*r,y,s*r])
    pts=[p(0.78,0.62),p(1.22,0.30),p(0.95,1.4),p(0.70,2.6)]  # inner-bottom, outer-bottom, outer-mid, top
    A=[q+t for q in pts]; B=[q-t for q in pts]
    quad(A[0],A[1],A[2],A[3],'metal',t); quad(B[1],B[0],B[3],B[2],'metal',-t)
    quad(B[1],A[1],A[2],B[2],'glow',o)          # glowing outer edge
    quad(B[2],A[2],A[3],B[3],'glow',o+np.array([0,1,0]))
# floating energy rings
band(24,2.05,2.15,0.98,1.12,'glow'); band(24,3.45,3.53,0.86,0.98,'glow'); band(24,4.70,4.76,0.74,0.84,'glow')
# head: flared observation deck with glowing window band
frustum(8,5.30,0.56,5.55,0.92,'dark',rot=R8)
frustum(8,5.55,0.92,5.95,0.92,'glass',rot=R8)
frustum(8,5.95,0.92,6.10,0.98,'metal',rot=R8)
annulus(8,6.10,0.40,0.98,'dark')
# spire + crystal
frustum(8,6.10,0.40,7.60,0.07,'dark',rot=R8)
cy=7.75
for k in range(4):
    a0=k*math.pi/2; a1=(k+1)*math.pi/2; e=lambda a:(0.16*math.cos(a),cy,0.16*math.sin(a))
    x0,y0_,x1,y1_=Q['glow']
    for apex,up in (((0,cy+0.55,0),1),((0,cy-0.25,0),-1)):
        mid=np.array([math.cos((a0+a1)/2),0.4*up,math.sin((a0+a1)/2)])
        tri(e(a0),e(a1),apex,(x0,y1_),(x1,y1_),((x0+x1)/2,y0_),mid)
V=np.array(V,dtype='<f4'); Fa=np.array(F,dtype='<u2')
print('verts',len(V),'tris',len(Fa))
mn=V[:,:3].min(0); mx=V[:,:3].max(0); print('bbox',mn.round(2),mx.round(2))

# also write OBJ for preview
with open('/tmp/ft/tower.obj','w') as f:
    f.write('mtllib tower.mtl\nusemtl m\n')
    for v in V: f.write(f'v {v[0]} {v[1]} {v[2]}\nvn {v[3]} {v[4]} {v[5]}\nvt {v[6]} {1-v[7]}\n')
    for a,b,c in Fa+1: f.write(f'f {a}/{a}/{a} {b}/{b}/{b} {c}/{c}/{c}\n')
open('/tmp/ft/tower.mtl','w').write('newmtl m\nmap_Kd future_atlas.png\n')

# ---------- assemble native CDspMeshFile ----------
src=open('/mnt/user-data/outputs/building_realm_tower_main.drs','rb').read(); p=drsc.parse(src)
mi=[i for i,x in enumerate(p['infos']) if x['magic']==-1900395636][0]; mf=p['payload'][mi]
s=nativemesh.split_mesh(mf,36)
mat_hdr=mf[s['mat_start']:s['tex_start']]; after=mf[s['tex_end']:]   # 12 zero bytes + 48-byte trailer
def tex(ident,name): b=name.encode(); return struct.pack('<ii',ident,len(b))+b+struct.pack('<i',0)
texs=struct.pack('<i',2)+tex(1684432499,'building_realm_future_col')+tex(1936745324,'building_realm_future_spec')
bb=struct.pack('<6f',*mn,*mx)
mesh=struct.pack('<ii',len(V),len(Fa))+Fa.tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+mat_hdr+texs+after
newmf=struct.pack('<iii',1314189598,0,1)+bb+mesh
# ---------- collision mesh + OBB: scale the box to the new bounds ----------
gi=[i for i,x in enumerate(p['infos']) if x['magic']==100449016][0]; g=bytearray(p['payload'][gi])
ni=struct.unpack_from('<i',g,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',g,o)[0]; o+=4
hx,hz,top=1.0,1.0,float(mx[1])
for k in range(nv):
    x,y,z,w=struct.unpack_from('<4f',g,o+16*k)
    struct.pack_into('<4f',g,o+16*k, hx if x>0 else -hx, top if y>0.1 else 0.0, hz if z>0 else -hz, w)
oi=[i for i,x in enumerate(p['infos']) if x['magic']==-933519637][0]; ob=bytearray(p['payload'][oi])
fl=list(struct.unpack_from('<12f',ob,12))
fl[2]=-hz; fl[3]=hx; fl[7]=-top/2; fl[10]=top/2
struct.pack_into('<12f',ob,12,*fl)
pl=dict(p['payload']); pl[mi]=newmf; pl[gi]=bytes(g); pl[oi]=bytes(ob)
out=drsc.build(p,pl); open('/tmp/ft/building_realm_tower_main.drs','wb').write(out); print('drs bytes',len(out))
# sanity re-parse
q=drsc.parse(out); s2=nativemesh.split_mesh(q['payload'][mi],36); print(s2['vc'],s2['fc'],s2['texs'])
