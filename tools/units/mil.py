"""Military kit: rounded armour shells, curved plates and tubes on top of parts.Parts. Coordinates: x (right side is -x), -y front, z up."""
from makeunit import *; import parts; from parts import *; from model import fig_chunks
ACC=6; EX=os.path.join(HERE,'..','..','extracted')+'/'; UPz=np.array([0,0,1.]); A3=lambda *a:np.array(a,float)
def oval(rx,ry,n=10,p=2.6,ph=.5):
    n=n-2 if n>=10 else n          # army units: fewer sides, the smooth normals keep the round look
    t=(np.arange(n)+ph)*2*np.pi/n; c,s=np.cos(t),np.sin(t); return np.c_[np.sign(c)*np.abs(c)**(2/p)*rx,np.sign(s)*np.abs(s)**(2/p)*ry]
class MP(parts.Parts):
    def __init__(s): super().__init__(); s.ed=[]
    def _emit(s,Q,mats,kind,crease,bone,part,seam=()):
        """Q: dict (i,j)->4 points a,b,d,e (a-b along ring i, d-e along ring i+1), already facing outwards; normals smoothed below the crease angle"""
        nr={}; tri=[]
        for k,(a,b,d,e) in Q.items():
            c1,c2=np.cross(b-a,e-a),np.cross(e-a,d-a); n=c1+c2; l=np.linalg.norm(n)
            if l<1e-10: continue
            nr[k]=n/l
        at={}
        for k in nr:
            for p in Q[k]: at.setdefault(tuple(np.round(p,5)),[]).append(k)
        cs=np.cos(np.radians(crease)); vm={}
        def vid(p,k):
            n=sum(nr[o] for o in set(at[tuple(np.round(p,5))]) if nr[o]@nr[k]>=cs-1e-9); n=n/np.linalg.norm(n); q=(*np.round(p,5),*np.round(n,3))
            if q not in vm: vm[q]=s.n+len(s._V); s._V.append(p); s._N.append(n)
            return vm[q]
        s._V=[];s._N=[]
        for k in nr:
            a,b,d,e=Q[k]; ia,ib,id_,ie=[vid(p,k) for p in(a,b,d,e)]; m=mats(k)
            for t,(x,y,z) in(((ia,ib,ie),(a,b,e)),((ia,ie,id_),(a,e,d))):
                if np.linalg.norm(np.cross(y-x,z-x))<1e-9: continue
                f=len(s.F); s.F.append(t); s.fm.append(m); s.isl.append((part,kind))
                if k[0] in seam and t==(ia,ib,ie): s.ed.append((f,0,1,0))
                if k[0]+1 in seam and t==(ia,ie,id_): s.ed.append((f,1,2,0))
        s.V+=s._V; s.N+=s._N; s.vb+=[parts.sk.idx[bone]]*len(s._V); s.n+=len(s._V)
    def prism(s,poly,z0,z1,fr,bone,mat=HULL,cham=.012,**k):
        a=parts.LITE; parts.LITE=False
        try: super().prism(poly,z0,z1,fr,bone,mat,cham if cham>=.03 else 0.,**k)      # keep the small parts, bevel only big armour
        finally: parts.LITE=a
    def shell(s,rings,bone,mat=HULL,caps=(None,None),crease=44,seam=(),det=(None,None),low=True):
        """closed tube through rings (each n x 3). mat: one material or one per segment. caps: material of the end faces"""
        R=[np.asarray(r,float) for r in rings]; n=len(R[0]); m=len(R); part=s.ni; s.ni+=1; vol=0
        for i in range(m-1):
            c=(R[i].mean(0)+R[i+1].mean(0))/2
            for j in range(n): a,b,d,e=R[i][j],R[i][(j+1)%n],R[i+1][j],R[i+1][(j+1)%n]; vol+=(np.cross(b-a,e-a)+np.cross(e-a,d-a))@((a+b+d+e)/4-c)
        if vol<0: R=[r[::-1] for r in R]
        Q={(i,j):(R[i][j],R[i][(j+1)%n],R[i+1][j],R[i+1][(j+1)%n]) for i in range(m-1) for j in range(n)}
        s._emit(Q,(lambda k:mat[k[0]]) if isinstance(mat,(list,tuple)) else (lambda k:mat),2,crease,bone,part,seam); rec=dict(flip=False,det=None,mat=HULL,part=part,c0=(-10**9,n,None),c1=(-10**9,n,None))
        for w,(r,cm,dt) in enumerate(((R[0],caps[0],det[0]),(R[-1],caps[1],det[1]))):
            if cm is None: continue
            ax=(R[0].mean(0)-R[1].mean(0)) if w==0 else (R[-1].mean(0)-R[-2].mean(0)); no=sum(np.cross(r[j]-r.mean(0),r[(j+1)%n]-r.mean(0)) for j in range(n)); l=np.linalg.norm(no)
            if l<1e-9: continue
            no/=l; fl=no@ax<0; no=-no if fl else no; b=s.n; s.V+=list(r); s.N+=[no]*n; s.vb+=[parts.sk.idx[bone]]*n; s.n+=n
            for i in range(1,n-1): s.F.append((b,b+i+1,b+i) if fl else (b,b+i,b+i+1)); s.fm.append(cm); s.isl.append((part,w))
            rec[f'c{w}']=(b,n,no)
            if dt: s.caps.append(dict(rec,det=dt,mat=cm,**{f'c{1-w}':(-10**9,n,None)}))
        if low: s._low([R[0],R[int(np.argmax([np.ptp(r,axis=0).sum() for r in R]))],R[-1]] if m>2 else R,bone)
    def _low(s,R,bone):
        R=[r for i,r in enumerate(R) if i==0 or np.abs(r.mean(0)-R[i-1].mean(0)).max()>1e-4]
        if len(R)<2: return
        st=max(1,len(R[0])//5); R=[r[::st] for r in R]; n=len(R[0]); L=np.concatenate(R); b=s.ln; s.lowV.append(L); s.lowb+=[parts.sk.idx[bone]]*len(L); s.ln+=len(L)
        for i in range(1,n-1): s.lowF+=[(b,b+i+1,b+i),(b+(len(R)-1)*n,b+(len(R)-1)*n+i,b+(len(R)-1)*n+i+1)]
        for q in range(len(R)-1):
            for i in range(n): j=(i+1)%n; o=b+q*n; s.lowF+=[(o+i,o+j,o+n+j),(o+i,o+n+j,o+n+i)]
    def tube(s,a,b,prof,bone,mat=HULL,n=8,p=2.6,front=(0,-1,0),caps=(None,None),**k):
        """prof: (t 0..1 along a->b, half width, half depth, shift to the front, shift sideways)"""
        (O,F,Y,Z),L=seg(a,b,front); R=[]
        for q in prof: t,w,d,of,ol=(*q,0,0,0)[:5] if len(q)<5 else q; o=oval(w,d,n,p); R.append(O+Z*t*L+F*of+Y*ol+o[:,:1]*Y+o[:,1:]*F)
        s.shell(R,bone,mat,caps,**k)
    def vert(s,prof,bone,mat=HULL,x=0,n=10,p=2.6,caps=(None,None),**k):
        """prof: (z, half width, half depth, y centre)"""
        R=[]
        for q in prof: z,w,d,y=(*q,0)[:4]; o=oval(w,d,n,p); R.append(np.c_[x+o[:,0],y+o[:,1],np.full(len(o),z)])
        s.shell(R,bone,mat,caps,**k)
    def rod(s,a,b,r,bone,mat=DARK,n=8,r1=None,caps=None,**k):
        a,b=np.asarray(a,float),np.asarray(b,float); n=min(n,6) if max(r,r1 or 0)<.05 else n; fr=(0,-1,0) if abs(nrm(b-a)[1])<.9 else (0,0,1); r1=r if r1 is None else r1; s.tube(a,b,[(0,r,r),(1,r1,r1)],bone,mat,n,2.,fr,(mat,mat) if caps is None else caps,**k)
    def path(s,pts,r,bone,mat=DARK,n=6,caps=None,**k):
        """bent hose or pipe"""
        P=[np.asarray(p,float) for p in pts]; R=[]; X=None
        for i,p in enumerate(P):
            Z=nrm(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); X=nrm(np.cross(Z,[0,1.,0]) if X is None and abs(Z[1])<.9 else np.cross(Z,[1.,0,0]) if X is None else X-Z*(X@Z)); Y=np.cross(Z,X); q=r[i] if isinstance(r,(list,tuple)) else r; o=oval(q,q,n,2.); R.append(p+o[:,:1]*X+o[:,1:]*Y)
        s.shell(R,bone,mat,(mat,mat) if caps is None else caps,crease=60,low=False,**k)
    def sheet(s,P,bone,mat=HULL,th=.02,away=None,crease=50,seam=(),rim=None,back=False,mats=None):
        """curved plate: P (m,k,3) grid of the outer face, away: a point behind the plate. th: visible edge thickness"""
        P=np.asarray(P,float); m,k=P.shape[:2]; c=np.asarray(away if away is not None else [0,0,P[...,2].mean()],float); part=s.ni; s.ni+=1; v=0; N=np.zeros_like(P)
        for i in range(m-1):
            for j in range(k-1):
                a,b,d,e=P[i,j],P[i,j+1],P[i+1,j],P[i+1,j+1]; q=np.cross(b-a,e-a)+np.cross(e-a,d-a); v+=q@((a+b+d+e)/4-c)
                for x,y in((i,j),(i,j+1),(i+1,j),(i+1,j+1)): N[x,y]+=q
        if v<0: P=P[:,::-1]; N=-N[:,::-1]
        N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9); I=P-N*th; g=mats or (lambda q:mat); s._emit({(i,j):(P[i,j],P[i,j+1],P[i+1,j],P[i+1,j+1]) for i in range(m-1) for j in range(k-1)},g,2,crease,bone,part,seam)
        r=mat if rim is None else rim; E=[(P[0,j+1],P[0,j],I[0,j+1],I[0,j]) for j in range(k-1)]+[(P[-1,j],P[-1,j+1],I[-1,j],I[-1,j+1]) for j in range(k-1)]+[(P[i,0],P[i+1,0],I[i,0],I[i+1,0]) for i in range(m-1)]+[(P[i+1,-1],P[i,-1],I[i+1,-1],I[i,-1]) for i in range(m-1)]
        part=s.ni; s.ni+=1; s._emit({(100+i,0):q for i,q in enumerate(E)},lambda q:r,2,30,bone,part)
        if back: part=s.ni; s.ni+=1; s._emit({(i,j):(I[i,j+1],I[i,j],I[i+1,j+1],I[i+1,j]) for i in range(m-1) for j in range(k-1)},lambda q:back if back is not True else rim if rim is not None else DARK,2,crease,bone,part)
    def plate(s,poly,O,X,Z,n,bone,mat=HULL,th=.03,cham=.0,det='panel',s1=.86,**k):
        """flat armour plate with bevelled edges. poly in X,Z axes around O, n: outside direction"""
        O,X,Z,n=[np.asarray(a,float) for a in(O,X,Z,n)]; n=nrm(n); X=nrm(X-n*(X@n)); Z=nrm(Z-n*(Z@n)-X*(Z@X)); s.prism(poly,0,th,(O,X,Z,n),bone,mat,cham,scale1=s1,det=det,**k)
def use(raw):
    parts.sk=Skel(raw); J.clear(); J.update({n:parts.sk.bind[i][3,[0,2,1]] for n,i in parts.sk.idx.items()}); return parts.sk
def arc(c,R,a0,a1,k,z,X=(1,0,0),Y=(0,1,0),e=1.):
    """k points on an arc (degrees, 0 = +X)"""
    t=np.radians(np.linspace(a0,a1,k)); return np.asarray(c,float)+np.cos(t)[:,None]*R*np.asarray(X,float)+np.sin(t)[:,None]*R*e*np.asarray(Y,float)+np.array([0,0,z])
def pal(hull,dark,glow,orng,steel=(112,118,126),acc=(120,120,120),team=(232,232,236),sp=(34,40,34,70,44)):
    tex.PAL.update({HULL:(hull,sp[0]),DARK:(dark,sp[1]),TEAM:(team,34),GLOW:(glow,10),ORNG:(orng,sp[2]),STEEL:(steel,sp[3]),ACC:(acc,sp[4])})
def figs(D,name,center,right,sk,raw,size=1024,texname=None,bk=None):
    if bk: tex.BK.update(bk)
    if not bk or 'spp' not in bk: tex.BK['spp']=32
    if os.environ.get('DRAFT'): tex.BK['spp']=6; size=512
    figure(D,name,texname or name,center,right,sk,raw,size)
# ---------------------------------------------------------------- preview
import fast; from fast import Canvas,nr as _nr; from PIL import ImageFilter
class UM:
    """figure + weapons with the right glow colour. weapons: (file, bone)"""
    def __init__(s,d,fig,weapons=(),glow=(70,225,255),team=(.05,.22,.95)):
        s.sk,s.fig=load_fig(f'{d}/{fig}.drs'); s.att=[(k,s.sk.idx[b]) for n,b in weapons for k in load_static(f'{d}/{n}.drs')]; s.tx={}; s.gx={}
        for k in s.fig+[a for a,_ in s.att]:
            c,p=k['tex'][0][1],k['tex'][1][1]
            if c in s.tx: continue
            a=np.array(Image.open(f'{d}/{c}.dds').convert('RGBA')).astype(float); m=np.array(Image.open(f'{d}/{p}.dds').convert('RGBA').resize(a.shape[1::-1],0))[...,3:]<128; gl=np.abs(a[...,:3]-np.array(glow)).max(2)<16; lin=a[...,:3]/255; lin=np.where(m,lin*np.sqrt(np.array(team)),lin); s.tx[c]=np.ascontiguousarray(np.dstack([lin*255,gl*255]).astype('u1')); g_=np.where(gl[...,None],a[...,:3],0); s.gx[c]=np.ascontiguousarray(np.dstack([g_,np.full(gl.shape,255)]).astype('u1'))
    def draw(s,cv,gv,an,t,off=(0,0,0),yaw=0):
        W=world(s.sk,an,t) if an else s.sk.bind; M=np.einsum('nij,njk->nik',s.sk.ib,W); y=math.radians(yaw); R=np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]); it=[]
        for k in s.fig: it.append((skinned(k['V'],k['w'],k['b'],s.sk,W),np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3]),k))
        for k,b in s.att: H=W[b]; it.append((k['V']@H[:3,:3]+H[3,:3],k['N']@H[:3,:3],k))
        it=[((V@R+off),N@R,k) for V,N,k in it]; [cv.shadow(V,k['F']) for V,N,k in it]
        for V,N,k in it: c=k['tex'][0][1]; cv.mesh(V,N,k['UV'],k['F'],s.tx[c]); gv.mesh(V,N,k['UV'],k['F'],s.gx[c])
def scene(w,h,L,bloom=1.,**k):
    """L: (unit, clip, time, offset, yaw)"""
    c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); [u.draw(c,g,a,t,o,y) for u,a,t,o,y in L]
    a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*f for r,f in((2,.25),(8,.38),(22,.42)))*bloom; return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
# ---------------------------------------------------------------- shared body parts
def dome(m,O,T,F,R,bone,mat=HULL,a0=0,a1=95,z0=-120,z1=120,r=4,k=8,th=.022,rim=None,seam=(),mats=None):
    """armour cap: part of an ellipsoid. T: pole, F: middle direction, R: (along F, across, along T)"""
    T=nrm(T); F=nrm(np.asarray(F,float)-T*(np.asarray(F,float)@T)); S=np.cross(T,F); O=np.asarray(O,float); P=[]
    k=max(5,k-2)
    for a in np.radians(np.linspace(a0,a1,r)): P.append([O+np.sin(a)*(np.cos(b)*R[0]*F+np.sin(b)*R[1]*S)+np.cos(a)*R[2]*T for b in np.radians(np.linspace(z0,z1,k))])
    m.sheet(P,bone,mat,th,away=O,rim=rim,seam=seam,mats=mats)
def hand_r(m,sc=1.,mat=DARK,plate=HULL):
    f,L=seg('wrist_r','palm_r'); m.tube(J['wrist_r'],J['wrist_r']+f[3]*.13*sc,[(0,.030*sc,.034*sc),(.35,.034*sc,.050*sc),(.8,.032*sc,.052*sc),(1,.024*sc,.044*sc)],'wrist_r',mat,8,3.,caps=(None,mat))
    out=f[2] if f[2][0]<0 else -f[2]; m.box((0,.036*sc,.065*sc),(.078*sc,.022*sc,.085*sc),'wrist_r',plate,.0,fr=(f[0],f[1],out,f[3]),low=False)
    d=nrm(J['index_2_r']-J['index_1_r'])
    for a,b,bn,l in (('index_1_r','index_2_r','index_1_r',None),('index_2_r',None,'index_2_r',.058)):
        A=J[a]; B=J[b] if b else A+d*l*sc; f,L=seg(A,B)
        for o in(-.0,-.044): m.box((-.018*sc+o*sc,0,L/2),(.040*sc,.032*sc,L+.012),bn,mat,.0,fr=f)
    for a,b,bn,l in (('thumb_1_r','thumb_2_r','thumb_1_r',None),('thumb_2_r','thumb_3_r','thumb_2_r',None),('thumb_3_r',None,'thumb_3_r',.03)):
        A=J[a]; B=J[b] if b else A+nrm(J['thumb_3_r']-J['thumb_2_r'])*l*sc; f,L=seg(A,B); m.box((0,0,L/2),(.032*sc,.036*sc,L+.012),bn,mat,.0,fr=f)
def foot(m,x,ys,bone,mat,caps=(None,None),**k):
    """boot segment. ys: (y, half width, height)"""
    R=[[(x-w,y,.004),(x+w,y,.004),(x+w*1.03,y,h*.42),(x+w*.72,y,h*.88),(x,y,h),(x-w*.72,y,h*.88),(x-w*1.03,y,h*.42)] for y,w,h in ys]; m.shell(R,bone,mat,caps,**k)
def crystal(m,a,b,r,bone,mat=GLOW,n=6,t=.38): m.tube(a,b,[(0,.002,.002),(t,r,r),(.72,r*.8,r*.8),(1,.002,.002)],bone,mat,n,2.,(0,-1,0) if abs(nrm(np.asarray(b,float)-np.asarray(a,float))[1])<.9 else (0,0,1),crease=12,low=False)
def spindle(m,a,b,w,d,of,bone,mat=HULL,n=8,front=(0,-1,0),**k): m.tube(a,b,[(0,w*.25,d*.2,of*.6),(.22,w*.85,d*.8,of),(.55,w,d,of*.95),(1,w*.3,d*.25,of*.4)],bone,mat,n,2.6,front,(mat,mat),**k)
def gun_static(D,name,p,size=512,left=True):
    """long gun designed in parts.rifle space (-y muzzle, z up, origin right grip), stored for the left hand slot like the mech rifle"""
    from anims import LREL; from asm import gun_local
    k=fin(p); uv=bakeset(k,size,name); q=split(k,uv); M=gun_local(k,'orig'); I=np.linalg.inv(LREL) if left else np.eye(4); tv=lambda V:(np.c_[V@M,np.ones(len(V))]@I)[:,:3]
    m=dict(V=tv(q['V']).astype('f4'),N=(q['N']@M@I[:3,:3]).astype('f4'),UV=q['UV'],F=q['F'][:,::-1],lowV=tv(k['lowV']),lowF=k['lowF'][:,::-1]); write_static(X+'weapon_human_scout_crossbow.drs',f'{D}/{name}.drs',m,name+'_col',name+'_spec'); dds(name,name,D); print(name,'triangles',len(m['F']))
