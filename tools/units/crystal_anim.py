"""Orbiting crystals for druid and treant: original clips, only the free bones (druid: legs under the skirt, treant: inner toes) get new tracks."""
from crystal_elves import *; from skaw import *; pi2=2*np.pi; sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
def quats(M):
    m=M; w=np.sqrt(max(0,1+np.trace(m)))/2                     # row-vector matrix -> quaternion used by q2m
    if w>1e-3: return np.array([(m[2,1]-m[1,2])/(4*w),(m[0,2]-m[2,0])/(4*w),(m[1,0]-m[0,1])/(4*w),w])
    from scipy.spatial.transform import Rotation as R; return R.from_matrix(m).as_quat()
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]]).T
def Rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]]).T
def run(u,fig,new,bones,centre,cfg,clips,fixed=()):
    sk,_=skel(u); raw=lambda n:rd(f'{EX}{u}/{fig}_{n}.ska'); ID=[sk.idx[b] for b in bones]; n=len(ID)
    for name,(turn,mode) in clips.items():
        r=raw(name); a=Anim(r); order=order_of(r); tr={k:(T,K[:,:4],K[:,4:]) for k,(T,K) in a.tr.items()}
        for b in fixed:                                                              # still parents
            i=sk.idx[b]; tr[(sk.hash[i],0)]=(np.zeros(1),np.r_[sk.local[i][3,:3],1][None]); tr[(sk.hash[i],1)]=(np.zeros(1),quats(sk.local[i][:3,:3])[None])
        class A: pass
        N=max(16,int(a.dur*24))+1; ts=np.linspace(0,.9995 if a.rep else 1,N); A=Anim(r); A.tr={k:(np.asarray(v[0],float),np.c_[v[1],v[2] if len(v)>2 else np.zeros_like(v[1])]) for k,v in tr.items()}; P=np.zeros((n,N,4)); Q=np.zeros((n,N,4)); c0=None
        for k,t in enumerate(ts):
            W=world(sk,A,t); c=W[sk.idx[centre]][3,:3]; c0=c if c0 is None else c0; NW={}
            for j,i in enumerate(ID):
                th=pi2*(j/n+turn*t); R,h,tl=cfg['r'],cfg['h'],cfg['tilt']; up=0; lean=.35
                if mode=='cast': g=sm(t/.8); R=R*(1-.25*g); up=cfg['up']*g; th+=pi2*g/3; lean=.35-.7*g
                if mode=='res': g=1-sm((t-.12)/.88); b=np.sin(np.pi*np.clip((t-.0)/.55,0,1)); R=R*(1-.25*g+.75*b); up=cfg['up']*g; lean=.35-.7*g+.9*b
                pos=np.array([c[0]+R*np.sin(th),h+up+tl*np.sin(th+.6)+(c[1]-cfg['c0']),c[2]-R*np.cos(th)]); M=Rz(lean)@Ry(-th)
                if mode=='die':
                    d0=.10+.035*j; f=np.clip((t-d0)/.22,0,1); f2=f*f; gr=np.array([c0[0]+R*1.15*np.sin(th),cfg['ground'],c0[2]-R*1.15*np.cos(th)]); p0=np.array([c0[0]+R*np.sin(th),h+tl*np.sin(th+.6),c0[2]-R*np.cos(th)]); pos=p0*(1-f2)+gr*f2; M=Rz(lean+(1.45-lean)*f2)@Ry(-th)
                X=np.eye(4); X[:3,:3]=M; b0=sk.bind[i][3,:3]; X[3,:3]=pos-b0@M; w=sk.bind[i]@X; NW[i]=w; p=sk.par[i]; L=w@np.linalg.inv(NW.get(p,W[p])); P[j,k]=np.r_[L[3,:3],1]; Q[j,k]=quats(L[:3,:3])
        for j,i in enumerate(ID):
            for k in range(1,N):
                if Q[j,k]@Q[j,k-1]<0: Q[j,k]*=-1
            for ty,v in((0,P[j]),(1,Q[j])): tr[(sk.hash[i],ty)]=(ts,v,np.gradient(v,ts,axis=0,edge_order=2))
        for k in list(tr):
            if len(tr[k])==2: tr[k]=(tr[k][0],tr[k][1])
        assert set(order)==set(tr); f=f'{D}/{new}_{name}.ska'; write_ska(f,order,tr,a.dur,a.rep); B=Anim(rd(f)); e=0; drift=0
        for t in np.linspace(0,.999,41):                                              # the body must not change; the loop must close onto the next crystal
            W0,W1=world(sk,a,t),world(sk,B,t); o=[i for i in range(sk.n) if i not in ID and not any(sk.name[i].startswith(x) for x in('hip','knee','ankle','ball','toe')) ]; e=max(e,np.abs(W0[o]-W1[o]).max())
        if a.rep: s0=world(sk,B,0); s1=world(sk,B,.9995); st=int(round(turn*n)); drift=max(np.abs(s1[ID[j]][3,:3]-s0[ID[(j+st)%n]][3,:3]-(world(sk,B,1)[0][3,:3]-world(sk,B,0)[0][3,:3])*0).max() for j in range(n))
        print(name,round(a.dur,2),'keys',N,'body diff',round(e,5),'loop gap',round(float(drift),4),os.path.getsize(f))
CL=lambda **k:{**k,**{f'hit{i}':(0,'') for i in(1,2,3)}}; T3=1/3
if __name__=='__main__':
    sk,J=skel('druid'); run('druid','figure_elf_druid','figure_realm_crystaldruid',ORB,'pelvis',dict(r=.66,h=1.02,tilt=.20,up=.55,c0=1.15,ground=.06),CL(idle=(1,''),idlespecial=(1,''),idlewar=(4*T3,''),run=(T3,''),walk=(T3,''),attack1=(2*T3,''),cast=(T3,'cast'),resolve_enemy=(T3,'res'),resolve_self=(T3,'res'),die=(0,'die')),fixed=('hip_l','hip_r'))
    sk,J=skel('treant'); c=sk.bind[sk.idx['head']][3,1]; run('treant','figure_elf_treant','figure_realm_crystaltreant',ORT,'head',dict(r=1.30,h=4.05,tilt=.28,up=.35,c0=c,ground=.14),CL(idle=(T3,''),idlespecial=(2*T3,''),walk=(T3,''),attackleft=(T3,''),attackright=(T3,''),attackspecial=(2*T3,''),cast=(T3,'cast'),resolve_enemy=(T3,'res'),die=(0,'die')))
