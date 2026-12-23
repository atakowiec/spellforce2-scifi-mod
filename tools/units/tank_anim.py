"""All tank clips. Every bone has identity bind rotation, so poses are written as pivot offset + rotation."""
from cfg import *; import tank as T; from skaw import *; from scipy.spatial.transform import Rotation as Ro
D=OUT+'/tank'; sk=T.use(); ID=sk.idx; piv=sk.bind[:,3,:3].copy(); PR='figure_realm_missiletank_'
def rx(d): return Ro.from_rotvec([np.radians(d),0,0]).as_matrix().T
def ry(d): return Ro.from_rotvec([0,np.radians(d),0]).as_matrix().T
def rz(d): return Ro.from_rotvec([0,0,np.radians(d)]).as_matrix().T
NOSE=1 if (np.array([0,0,-1.])@rx(10))[1]>0 else -1           # rx(NOSE*d) lifts the front (-z)
ROLL=1 if (np.array([0,-1.,0])@rx(10))[2]>0 else -1           # wheel bottom moves back (+z) when driving forward
def pose(turret=0,pod=6,wheel=0,radar=0,hull=(0,0,0),pitch=0,roll=0,podback=0,free=None):
    L=[(piv[i]-(piv[sk.par[i]] if sk.par[i]>=0 else 0),np.eye(3)) for i in range(sk.n)]
    L[ID[T.HB]]=(piv[ID[T.HB]]+np.array(hull,float),rx(NOSE*pitch)@rz(roll))
    for b,*_ in T.AX: L[ID[b]]=(L[ID[b]][0],rx(ROLL*wheel))
    L[ID[T.TB]]=(L[ID[T.TB]][0],ry(turret)); L[ID[T.LB]]=(L[ID[T.LB]][0]+np.array([0,0,podback]),rx(NOSE*pod)); L[ID[T.RB]]=(L[ID[T.RB]][0],ry(radar))
    if free:                                                       # world transforms for parts that fly off
        W=fkL(L)
        for b,(p,M) in free.items(): i=ID[b]; X=np.eye(4); X[:3,:3]=M; X[3,:3]=p; l=X@np.linalg.inv(W[sk.par[i]]); L[i]=(l[3,:3],l[:3,:3]); W=fkL(L)
    return L
def fkL(L):
    W=np.zeros((sk.n,4,4))
    for i,(p,M) in enumerate(L): X=np.eye(4); X[:3,:3]=M; X[3,:3]=p; W[i]=X@(W[sk.par[i]] if sk.par[i]>=0 else np.eye(4))
    return W
ORD=order_of(rd(T.EX+'mounted/figure_human_mounted_crossbowman_idle.ska')); assert {h for h,_ in ORD}==set(sk.hash)
def clip(name,fn,dur,n,loop,treads=0):
    t=np.arange(n)/n if loop else np.linspace(0,1,n); PP=[fn(x) for x in t]; tr={}
    for i in range(sk.n):
        tr[(sk.hash[i],0)]=(t,np.array([np.r_[p[i][0],1] for p in PP])); q=np.array([Ro.from_matrix(p[i][1]).as_quat() for p in PP])
        for j in range(1,n):
            if q[j]@q[j-1]<0: q[j]*=-1
        tr[(sk.hash[i],1)]=(t,q)
    if treads:                                                     # links move one pitch, then snap back
        P=T.PITCH*.955; e=.0015
        for b,s in((T.BOT,1),(T.TOP,-1)):
            i=ID[b]; base=piv[i]-piv[sk.par[i]]; TT,VV,DD=[],[],[]
            for k in range(treads):
                for x,o in((k/treads,0),((k+1)/treads-e,P*(1-e*treads))): TT.append(x); VV.append(np.r_[base+[0,0,s*o],1]); DD.append([0,0,s*P*treads,0])
            tr[(sk.hash[i],0)]=(TT,VV,DD)
    write_ska(f'{D}/{PR}{name}.ska',ORD,tr,dur,loop); a=Anim(rd(f'{D}/{PR}{name}.ska')); print(name,round(a.dur,3),a.rep,'keys',len(ska_parse(rd(f'{D}/{PR}{name}.ska'))['T']))
sm=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1)); pi2=2*np.pi
LINKS=12; DIST=LINKS*T.PITCH*.955
drive=lambda amp,cyc:(lambda t:pose(pod=4,wheel=720*t,radar=0,hull=(0,amp*np.sin(pi2*cyc*t),0),pitch=amp*45*np.sin(pi2*cyc*t+1),roll=amp*30*np.sin(pi2*2*t)))
def scan(t): return pose(turret=26*np.sin(pi2*t)*(1-.35*np.cos(pi2*2*t)),pod=5+3*np.sin(pi2*2*t),radar=1440*t,hull=(0,.0025*np.sin(pi2*11*t),0))
def special(t): u=sm((t-.08)/.2)-sm((t-.72)/.2); return pose(turret=-75*u*np.sin(pi2*(t-.1)*1.0),pod=6+24*(sm((t-.25)/.12)-sm((t-.6)/.12)),radar=1440*t,hull=(0,.0025*np.sin(pi2*11*t),0))
def war(t): return pose(turret=5*np.sin(pi2*t),pod=12,radar=1440*t,hull=(0,.0025*np.sin(pi2*11*t),0))
def aim(E): return lambda t:pose(pod=12+(E-12)*sm(t/.45))
def shoot(E):
    def f(t):
        s=t*1.0833; k=sm(s/.05) if s<.05 else np.exp(-(s-.05)/.16)*np.cos((s-.05)*9); r=0 if s<.05 else np.exp(-(s-.05)/.10)
        return pose(pod=E+(12-E)*sm((s-.55)/.45)+2.5*k,podback=.13*(k if s<.05 else r),pitch=2.2*k,hull=(0,0,.05*k))
    return f
def die(t):
    s=t*1.875; k=np.clip(s/.42,0,1); hop=.22*4*k*(1-k); set_=sm((s-.30)/.25); hull=(0,hop-.07*set_,0)
    # turret: ballistic, lands on its side next to the hull
    a=np.clip((s-.03)/1.12,0,1); p0=piv[ID[T.TB]]; end=np.array([1.75,.42,.35]); p=p0+(end-p0)*a; p[1]+=2.0*4*a*(1-a); b=np.clip((s-1.15)/.30,0,1); p[1]+=.10*4*b*(1-b); M=rz(-105*a)@ry(230*a)@rx(NOSE*150*a*(1-a)*4*.5)
    P=pose(pod=12,hull=hull,pitch=-3.5*set_,roll=5*set_); return pose(pod=12+30*a,hull=hull,pitch=-3.5*set_,roll=5*set_,free={T.TB:(p,M)}) if a>0 else P
def hit(sx): return lambda t:pose(pod=8,roll=sx*1.6*t,pitch=1.2*t)
if __name__=='__main__':
    clip('run',drive(.007,3),.7,24,1,LINKS); clip('walk',drive(.003,3),1.5,24,1,LINKS); clip('idle',scan,7.7083,64,1); clip('idlespecial',special,7.7083,72,1); clip('idlewar',war,7.7083,64,1)
    clip('aim',aim(16),.9167,12,0); clip('aim_65degree',aim(30),.9167,12,0); clip('shoot',shoot(16),1.0833,40,0); clip('shoot_65degree',shoot(30),1.0833,40,0); clip('die',die,1.875,57,0)
    for i,s in enumerate((1,-1,.4),1): clip(f'hit{i}',hit(s),.0417,2,0)
    print('distance per cycle',round(DIST,3))
