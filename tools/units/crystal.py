"""Crystal builder: faceted shards with one shared painted atlas (no baking). Design coords as in parts.py: x right, -y front, z up. Every shard belongs to one bone."""
from cfg import *; from model import *; from sf2fig import *; import dds_tools; from PIL import Image
CRY,OPAL,TEAM,GOLD,GLOW,DARK,DEEP=range(7); TX='texture_realm_crystalelves'; T=256
n_=lambda v:np.asarray(v,float)/np.linalg.norm(v); A3=lambda *a:np.array(a,float)
def ramp(st,v): x=[s[0] for s in st]; return np.dstack([np.interp(v,x,[s[1][i] for s in st]) for i in range(3)])
def atlas(D,pal={},spec={},name=None):
    """4 x 2 tiles of 256: v runs from root (dark) to tip (bright). TEAM is grey and masked (spec alpha 0)"""
    C=np.zeros((2*T,4*T,3)); S=np.zeros((2*T,4*T,4)); V,U=np.mgrid[0:T,0:T]/(T-1.); rng=np.random.default_rng(3)
    R={CRY:[(0,(6,46,62)),(.32,(14,118,124)),(.68,(66,208,188)),(.9,(180,250,232)),(1,(236,255,250))],OPAL:[(0,(120,130,166)),(.45,(196,206,226)),(1,(252,254,255))],TEAM:[(0,(70,70,76)),(.45,(170,170,176)),(1,(255,255,255))],GOLD:[(0,(112,74,22)),(.5,(204,154,58)),(1,(255,228,152))],GLOW:[(0,(96,250,222)),(1,(228,255,250))],DARK:[(0,(18,20,40)),(1,(66,70,112))],DEEP:[(0,(24,20,84)),(.5,(58,92,196)),(1,(156,214,255))]}
    G={CRY:92,OPAL:84,TEAM:64,GOLD:70,GLOW:20,DARK:60,DEEP:92}
    R.update(pal); G.update(spec); name=name or TX
    for k,r in R.items():
        c=ramp(r,V); sp=np.full((T,T),float(G[k]))
        if k in(CRY,OPAL,TEAM,DEEP):
            for _ in range(7): a=rng.uniform(-1.3,1.3); o=rng.uniform(.05,.95); m=((U-o)+a*(V-.5))>0; q=rng.uniform(.03,.10); c*=np.where(m,1+q,1-q*.7)[...,None]; sp*=np.where(m,1.1,.92)
            for _ in range(4): a=rng.uniform(-1.3,1.3); o=rng.uniform(.1,.9); d=np.abs((U-o)+a*(V-.5)); c+=(np.clip(1-d/.012,0,1)*np.clip(V*1.5,0,1))[...,None]*(26 if k==OPAL else 60)      # inner cracks catch light
            e=np.minimum(U,1-U); c+=(np.clip(1-e/.05,0,1)**1.4)[...,None]*(np.array([80,110,104]) if k in(CRY,DEEP) else np.array([30,30,34]))
        x,y=(k%4)*T,(k//4)*T; C[y:y+T,x:x+T]=np.clip(c,0,255); S[y:y+T,x:x+T,:3]=np.clip(sp,0,120)[...,None]*np.array([.92,1,1.05]); S[y:y+T,x:x+T,3]=0 if k==TEAM else 255
    os.makedirs(D,exist_ok=True); dds_tools.write_dds(Image.fromarray(C.astype('u1')),f'{D}/{name}_col.dds','DXT1'); dds_tools.write_dds(Image.fromarray(np.clip(S,0,255).astype('u1')),f'{D}/{name}_spec.dds','DXT3'); Image.fromarray(C.astype('u1')).save('/tmp/atlas.png')
class Cr:
    def __init__(s,J=None): s.V=[];s.N=[];s.UV=[];s.F=[];s.B=[]; s.J=J; s.lV=[];s.lF=[];s.lB=[]
    def P(s,p): return np.asarray(s.J[p] if isinstance(p,str) else p,float)
    def face(s,P,uv,m,c,b):
        P=[np.asarray(p,float) for p in P]; n=np.cross(P[1]-P[0],P[2]-P[0]); L=np.linalg.norm(n)
        if L<1e-10: return
        n/=L
        if n@(sum(P)/len(P)-c)<0: P=P[::-1]; uv=uv[::-1]; n=-n
        i=len(s.V); s.V+=P; s.N+=[n]*len(P); s.B+=[b]*len(P); s.UV+=[(((m%4)+.03+.94*u)/4,((m//4)+.03+.94*v)/2) for u,v in uv]; s.F+=[(i,i+k,i+k+1) for k in range(1,len(P)-1)]
    def low(s,a,Q,e,b):
        i=len(s.lV); s.lV+=[a]+Q+[e]; s.lB+=[b]*(len(Q)+2); n=len(Q); c=(a+e)/2
        for k in range(n):
            for f in((0,1+k,1+(k+1)%n),(n+1,1+(k+1)%n,1+k)):
                p=[s.lV[i+x] for x in f]; s.lF.append(tuple(i+x for x in(f if np.cross(p[1]-p[0],p[2]-p[0])@(sum(p)/3-c)>0 else f[::-1])))
    def _fr(s,a,b,hint): Z=b-a; L=np.linalg.norm(Z); Z=Z/L; h=n_(hint); h=h if abs(h@Z)<.95 else A3(1,0,0); Y=n_(h-Z*(h@Z)); return Z,L,np.cross(Z,Y),Y
    def shard(s,a,b,r,m,bone,n=5,w=.32,k=.8,fl=1.,hint=(0,-1,0),low=True):
        """long crystal: root, two rings, tip"""
        a,b=s.P(a),s.P(b); Z,L,X,Y=s._fr(a,b,hint); t=(np.arange(n)+.5)*2*np.pi/n; c=(a+b)/2; z2=min(w+.34,.86); R=lambda z,q:[a+Z*L*z+X*np.cos(x)*q+Y*np.sin(x)*q*fl for x in t]; p,q=R(w,r),R(z2,r*k)
        for i in range(n): j=(i+1)%n; s.face([a,p[i],p[j]],[(.5,0),(0,w),(1,w)],m,c,bone); s.face([p[i],p[j],q[j],q[i]],[(0,w),(1,w),(1,z2),(0,z2)],m,c,bone); s.face([q[i],q[j],b],[(0,z2),(1,z2),(.5,1)],m,c,bone)
        if low: s.low(a,[a+Z*L*.5+X*np.cos(x)*r+Y*np.sin(x)*r*fl for x in(.5,2.6,4.7)],b,bone)
    def bip(s,a,b,r,m,bone,n=4,w=.4,fl=1.,hint=(0,-1,0),low=False):
        """light crystal: root, one ring, tip"""
        a,b=s.P(a),s.P(b); Z,L,X,Y=s._fr(a,b,hint); t=(np.arange(n)+.5)*2*np.pi/n; c=(a+b)/2; p=[a+Z*L*w+X*np.cos(x)*r+Y*np.sin(x)*r*fl for x in t]
        for i in range(n): j=(i+1)%n; s.face([a,p[i],p[j]],[(.5,0),(0,w),(1,w)],m,c,bone); s.face([p[i],p[j],b],[(0,w),(1,w),(.5,1)],m,c,bone)
        if low: s.low(a,[a+Z*L*.5+X*np.cos(x)*r+Y*np.sin(x)*r*fl for x in(.5,2.6,4.7)],b,bone)
    def band(s,c,ax,r,h,bone,m=GOLD,n=6,fl=1.):
        c=s.P(c); Z=n_(ax); X=n_(np.cross(Z,[0,1,.01])); Y=np.cross(Z,X); P=lambda i,q,z:c+X*np.cos(2*np.pi*i/n)*q+Y*np.sin(2*np.pi*i/n)*q*fl+Z*z
        for i in range(n): s.face([P(i,r*.93,-h),P(i+1,r*.93,-h),P(i+1,r,h),P(i,r,h)],[(0,.2),(1,.2),(1,.8),(0,.8)],m,c,bone); s.face([P(i,r,h),P(i+1,r,h),P(i+1,r*.62,h*1.15),P(i,r*.62,h*1.15)],[(0,.8),(1,.8),(1,1),(0,1)],m,c-Z,bone)
    def rod(s,a,b,r,m,bone,n=3):
        a,b=s.P(a),s.P(b); Z,L,X,Y=s._fr(a,b,(0,-1,0)); c=(a+b)/2; t=np.arange(n)*2*np.pi/n
        for i in range(n): u,v=[X*np.cos(x)*r+Y*np.sin(x)*r for x in(t[i],t[(i+1)%n])]; s.face([a+u,a+v,b+v,b+u],[(0,.1),(1,.1),(1,.9),(0,.9)],m,c,bone)
    def arrays(s,idx=None,bones=None):
        """display + hidden mesh in game coords; bones = subset"""
        V,N,UV=[np.array(x,float) for x in(s.V,s.N,s.UV)]; B=np.array([idx[b] for b in s.B]) if idx else np.zeros(len(V),int); F=np.array(s.F); lV=np.array(s.lV).reshape(-1,3); lB=np.array([idx[b] for b in s.lB],int) if idx else np.zeros(len(lV),int); lF=np.array(s.lF,int).reshape(-1,3)
        if bones is not None:
            F=F[np.isin(B[F[:,0]],bones)]; k=np.isin(lB[lF[:,0]],bones) if len(lF) else np.zeros(0,bool); lF=lF[k]; u,i=np.unique(lF,return_inverse=True); lF=i.reshape(-1,3); lV=lV[u]; lB=lB[u]
        key=np.c_[np.round(V*1e5),np.round(N*1e3),np.round(UV*1e5),B].astype(np.int64); u,i,j=np.unique(key[F.ravel()],axis=0,return_index=True,return_inverse=True); f=F.ravel()[i]; g=lambda a:a[:,[0,2,1]]
        return dict(V=g(V[f]).astype('f4'),N=g(N[f]).astype('f4'),UV=UV[f].astype('f4'),F=j.reshape(-1,3)[:,::-1],b=B[f],lowV=g(lV).astype('f4'),lowF=lF[:,::-1],lowb=lB)
def save_fig(m,sk,src,path,groups,tex=None):
    """groups: lists of bone names, one mesh each (max 24 bones)"""
    used=set(m.B); G=[[b for b in g if b in used] for g in groups]; rest=used-set(sum(G,[])); assert not rest,rest; ms=[m.arrays(sk.idx,[sk.idx[b] for b in g]) for g in G if g]
    write_figure(X+'figure_human_scout.drs',path,ms,(tex or TX)+'_col',(tex or TX)+'_spec',skel=fig_chunks(src)['skel']); print(os.path.basename(path),'tris',sum(len(k['F']) for k in ms),'verts',sum(len(k['V']) for k in ms),'hidden',sum(len(k['lowF']) for k in ms))
def save_static(m,path,tex=None): a=m.arrays(); write_static(X+'weapon_human_scout_crossbow.drs',path,a,(tex or TX)+'_col',(tex or TX)+'_spec'); print(os.path.basename(path),'tris',len(a['F']),'verts',len(a['V']))
