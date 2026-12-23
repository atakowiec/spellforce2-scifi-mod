"""SpellForce 2 sci-fi building kit.
Coordinates for layouts: KayKit units, Blender axes (x right, y = FRONT, z up), scaled by S into game metres.
Game space: x right, y up, -z front.   build() writes main/upgrade files; scaffold() frames; decal() ground."""
import struct, sys, os, json, math, subprocess, io, numpy as np
KIT=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(KIT)
sys.path.insert(0,os.path.join(ROOT,'lib')); import drsc, nativemesh
# ---- configure these (env vars override) ----
EXTRACTED=os.environ.get('SF2_EXTRACTED', os.path.join(ROOT,'..','extracted'))   # folder with original .drs (search recursive subfolders below)
OUTD=os.environ.get('SF2_OUT', os.path.join(ROOT,'out'))+os.sep                    # where new files are written
TOWER_REF=os.environ.get('SF2_TOWER_REF', os.path.join(ROOT,'reference','building_realm_tower_main.drs'))  # working native-mesh reference (material block/trailer/box collision)
WORK=os.environ.get('SF2_WORK', os.path.join(ROOT,'work')); os.makedirs(WORK,exist_ok=True); os.makedirs(OUTD,exist_ok=True)
from PIL import Image
SRC=[EXTRACTED+os.sep, os.path.join(EXTRACTED,'realm_all')+os.sep, os.path.join(EXTRACTED,'decal')+os.sep]
TEX='building_realm_scifi'          # shared atlas for all new buildings
def src(name):
    for d in SRC:
        if os.path.exists(d+name): return d+name
    raise FileNotFoundError(name)
_tw=drsc.parse(open(TOWER_REF,'rb').read())
idx=lambda m,pp:[i for i,x in enumerate(pp['infos']) if x['magic']==m][0]
_tm=_tw['payload'][idx(-1900395636,_tw)]; _s=nativemesh.split_mesh(_tm,36)
MAT_HDR=_tm[_s['mat_start']:_s['tex_start']]; AFTER=_tm[_s['tex_end']:]
G0=_tw['payload'][idx(100449016,_tw)]; O0=_tw['payload'][idx(-933519637,_tw)]
# ---------- procedural geometry in GAME space, UVs into the 'P' tile ----------
PT=(0.75,0.0,1.0,0.5); M=0.008
Q={k:(PT[0]+(PT[2]-PT[0])*a+M, PT[1]+(PT[3]-PT[1])*b+M, PT[0]+(PT[2]-PT[0])*c-M, PT[1]+(PT[3]-PT[1])*d-M)
   for k,(a,b,c,d) in {'metal':(0,0,.5,.5),'glass':(.5,0,1,.5),'glow':(0,.5,.5,1),'dark':(.5,.5,1,1)}.items()}
class Proc:
    def __init__(s): s.V=[]; s.F=[]
    def tri(s,a,b,c,ua,ub,uc,out):
        a,b,c=map(np.array,(a,b,c)); n=np.cross(b-a,c-a); L=np.linalg.norm(n)
        if L<1e-9: return
        n=n/L
        if np.dot(n,out)<0: b,c=c,b; ub,uc=uc,ub; n=-n
        i=len(s.V); [s.V.append((*p,*n,*uv)) for p,uv in ((a,ua),(b,ub),(c,uc))]; s.F.append((i,i+1,i+2))
    def quad(s,bl,br,tr,tl,tex,out,vt=1):
        x0,y0,x1,y1=Q[tex]; W=lambda v:y1-(y1-y0)*v
        s.tri(bl,br,tr,(x0,W(0)),(x1,W(0)),(x1,W(vt)),out); s.tri(bl,tr,tl,(x0,W(0)),(x1,W(vt)),(x0,W(vt)),out)
    def frustum(s,cx,cz,n,y0,r0,y1,r1,tex,rot=None,alt=None,inward=False):
        rot=math.pi/n if rot is None else rot
        P=lambda r,y,a:(cx+r*math.cos(a),y,cz+r*math.sin(a))
        for k in range(n):
            a0=rot+2*math.pi*k/n; a1=rot+2*math.pi*(k+1)/n; am=(a0+a1)/2
            out=np.array([math.cos(am),0,math.sin(am)])*(-1 if inward else 1)
            s.quad(P(r0,y0,a0),P(r0,y0,a1),P(r1,y1,a1),P(r1,y1,a0),alt[k%len(alt)] if alt else tex,out)
    def disc(s,cx,cz,n,y,ri,ro,tex,up=True,rot=None):
        rot=math.pi/n if rot is None else rot; P=lambda r,a:(cx+r*math.cos(a),y,cz+r*math.sin(a))
        for k in range(n):
            a0=rot+2*math.pi*k/n; a1=rot+2*math.pi*(k+1)/n
            if ri<=0: 
                x0,y0,x1,y1=Q[tex]; s.tri((cx,y,cz),P(ro,a0),P(ro,a1),((x0+x1)/2,(y0+y1)/2),(x0,y0),(x1,y0),np.array([0,1 if up else -1,0]))
            else: s.quad(P(ri,a0),P(ri,a1),P(ro,a1),P(ro,a0),tex,np.array([0,1 if up else -1,0]))
    def ring(s,cx,cz,n,y0,y1,ri,ro,tex):
        s.frustum(cx,cz,n,y0,ro,y1,ro,tex); s.frustum(cx,cz,n,y0,ri,y1,ri,tex,inward=True)
        s.disc(cx,cz,n,y1,ri,ro,tex,True); s.disc(cx,cz,n,y0,ri,ro,tex,False)
    def beam(s,p,q,w,tex):
        p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); d/=L
        up=np.array([0,1,0]) if abs(d[1])<0.9 else np.array([1,0,0]); a=np.cross(d,up); a/=np.linalg.norm(a); b=np.cross(a,d)
        c=[p+(a*i+b*j)*w/2 for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; e=[x+d*L for x in c]
        for k in range(4): s.quad(c[k],c[(k+1)%4],e[(k+1)%4],e[k],tex,(c[k]+c[(k+1)%4])/2-p,vt=min(1,L/4))
        x0,y0,x1,y1=Q[tex]
        for rg,sg in ((c,-1),(e,1)): s.tri(rg[0],rg[1],rg[2],(x0,y0),(x1,y0),(x1,y1),d*sg); s.tri(rg[0],rg[2],rg[3],(x0,y0),(x1,y1),(x0,y1),d*sg)
    def box(s,c,hx,hy,hz,tex):
        x,y,z=c; s.beam((x,y-hy,z),(x,y+hy,z),1,tex) if False else None
        P=[(x+i*hx,y+j*hy,z+k*hz) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
        f=lambda i,j,k:P[(i>0)*4+(j>0)*2+(k>0)]
        for ax in range(3):
            for sg in(-1,1):
                o=np.zeros(3); o[ax]=sg; quads={0:[(sg,-1,-1),(sg,-1,1),(sg,1,1),(sg,1,-1)],1:[(-1,sg,-1),(1,sg,-1),(1,sg,1),(-1,sg,1)],2:[(-1,-1,sg),(1,-1,sg),(1,1,sg),(-1,1,sg)]}[ax]
                s.quad(*[f(*q) for q in quads],tex,o)
    def arrays(s):
        if not s.V: return np.zeros((0,8),'<f4'),np.zeros((0,3),int)
        return np.array(s.V,'<f4'),np.array(s.F,int)
# ---------- KayKit compose (Blender subprocess) -> game-space arrays ----------
def kit(layout,S=1.9,tag='x'):
    if not layout: return np.zeros((0,8),'<f4'),np.zeros((0,3),int)
    jf=os.path.join(WORK,f'lay_{tag}.json'); nz=os.path.join(WORK,f'raw_{tag}.npz'); json.dump(layout,open(jf,'w'))
    r=subprocess.run([sys.executable,os.path.join(KIT,'compose4.py'),'--',jf,nz],capture_output=True,text=True)
    if 'RAW' not in r.stdout: raise RuntimeError(r.stderr[-1500:])
    z=np.load(nz); Vb,Nb,UVb,F=z['V'],z['N'],z['UV'],z['F']
    P=np.stack([Vb[:,0],Vb[:,2],-Vb[:,1]],1)*S; Nn=np.stack([Nb[:,0],Nb[:,2],-Nb[:,1]],1); UV=np.stack([UVb[:,0],1-UVb[:,1]],1)
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; fl=(np.cross(b-a,c-a)*Nn[F].mean(1)).sum(1)<0; F=F.copy(); F[fl]=F[fl][:,[0,2,1]]
    return np.concatenate([P,Nn,UV],1).astype('<f4'),F
def merge(*parts):
    Vs=[];Fs=[];o=0
    for V,F in parts:
        if len(V)==0: continue
        Vs.append(V); Fs.append(F+o); o+=len(V)
    V=np.concatenate(Vs); F=np.concatenate(Fs)
    key=np.round(V,5); uq,inv=np.unique(key,axis=0,return_inverse=True)
    return uq.astype('<f4'),inv.reshape(-1)[F].astype('<u2')
# ---------- write a building file into an original container ----------
def write(V,F,container,outname,tex=TEX):
    assert len(V)<65535, len(V)
    mn=V[:,:3].min(0); mx=V[:,:3].max(0); bb=struct.pack('<6f',*mn,*mx)
    def t(i,n): b=n.encode(); return struct.pack('<ii',i,len(b))+b+struct.pack('<i',0)
    texs=struct.pack('<i',2)+t(1684432499,tex+'_col')+t(1936745324,tex+'_spec')
    mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+MAT_HDR+texs+AFTER
    p=drsc.parse(open(src(container),'rb').read())
    gb=bytearray(G0); ob=bytearray(O0); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv):
        x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>0.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c=(mn+mx)/2; h=(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-h[2],h[0],0,0,0,-h[1],0,c[0],c[1],c[2])
    pl=dict(p['payload']); pl[idx(-1900395636,p)]=mf
    try: pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    except IndexError: pass
    out=drsc.build(p,pl); open(OUTD+outname,'wb').write(out)
    print(f'{outname}: {len(V)} verts {len(F)} tris  bbox {mn.round(1)} .. {mx.round(1)}'); return mn,mx
def obj(V,F,path):
    with open(path,'w') as f:
        f.write('usemtl m\n')
        for v in V: f.write(f'v {v[0]} {v[1]} {v[2]}\nvn {v[3]} {v[4]} {v[5]}\nvt {v[6]} {1-v[7]}\n')
        for a,b,c in F.astype(int)+1: f.write(f'f {a}/{a}/{a} {b}/{b}/{b} {c}/{c}/{c}\n')
# ---------- scaffold ----------
exec(open(os.path.join(KIT,'scaffold_gen.py')).read())
# ---------- ground decal ----------
def decal(container,outname,col='building_realm_future_decal_col',spec='building_realm_future_decal_spec',scale=1.0,off=(0,0)):
    p=drsc.parse(open(src(container),'rb').read()); mi=idx(-1900395636,p); mf=bytearray(p['payload'][mi])
    vc,fc=struct.unpack_from('<ii',mf,36); vo=44+6*fc+9
    V=np.frombuffer(bytes(mf[vo:vo+32*vc]),'<f4').reshape(vc,8).copy(); V[:,0]=V[:,0]*scale+off[0]; V[:,2]=V[:,2]*scale+off[1]; mf[vo:vo+32*vc]=V.tobytes()
    mn=V[:,:3].min(0); mx=V[:,:3].max(0); bb=struct.pack('<6f',*mn,*mx); mf[12:36]=bb; mf[vo+32*vc:vo+32*vc+24]=bb
    T=np.frombuffer(bytes(mf[-48:]),'<f4').reshape(3,4).copy(); T[:,0]=T[:,0]*scale+off[0]; T[:,2]=T[:,2]*scale+off[1]; mf[-48:]=T.astype('<f4').tobytes()
    st=bytes(mf).index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for k in range(2):
        i,L=struct.unpack_from('<ii',mf,o); o+=8+L+4; n=(col if k==0 else spec).encode(); tb+=struct.pack('<ii',i,len(n))+n+struct.pack('<i',0)
    mf=bytes(mf[:st])+tb+bytes(mf[o:]); pl=dict(p['payload']); pl[mi]=mf; open(OUTD+outname,'wb').write(drsc.build(p,pl)); print(outname,'decal ok')
