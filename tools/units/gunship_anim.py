"""All gunship clips (new names). Poses = pivot offset + rotation, see gunship.py. Fans need an EVEN number of turns per loop (quaternion sign)."""
from cfg import *; import gunship as G; from skaw import *; from scipy.spatial.transform import Rotation as Ro
D=OUT+'/gunship'; sk=G.use(); ID=sk.idx; piv=sk.bind[:,3,:3].copy(); PR='figure_realm_hovergunship_'
def rx(d): return Ro.from_rotvec([np.radians(d),0,0]).as_matrix().T
def ry(d): return Ro.from_rotvec([0,np.radians(d),0]).as_matrix().T
def rz(d): return Ro.from_rotvec([0,0,np.radians(d)]).as_matrix().T
NOSE=1 if (np.array([0,0,-1.])@rx(10))[1]>0 else -1
def fkL(L):
    W=np.zeros((sk.n,4,4))
    for i,(p,M) in enumerate(L): X=np.eye(4); X[:3,:3]=M; X[3,:3]=p; W[i]=X@(W[sk.par[i]] if sk.par[i]>=0 else np.eye(4))
    return W
def pose(pos=(0,0,0),pitch=0,roll=0,yaw=0,tilt=0,diff=0,spin=0,ty=0,tp=-8,recoil=0,arc=None):
    """pos in game axes (x, up, back). tilt: fans lean forward. arc=None parked, else a seed that shapes the lightning"""
    L=[(piv[i]-(piv[sk.par[i]] if sk.par[i]>=0 else 0),np.eye(3)) for i in range(sk.n)]
    L[0]=(piv[0]+np.array(pos,float),rx(NOSE*pitch)@rz(roll)@ry(yaw))
    for s,m in(('_r',1),('_l',-1)):
        for k in('f','r'):
            i=ID[G.TILT[k]+s]; L[i]=(L[i][0],rx(-NOSE*(tilt+m*diff))); i=ID[G.SPIN[k]+s]; L[i]=(L[i][0],ry(spin*m*(1 if k=='f' else -1)))
    L[ID[G.YB]]=(L[ID[G.YB]][0],ry(ty)); L[ID[G.PB]]=(L[ID[G.PB]][0],rx(NOSE*tp)); i=ID['shoulder_r']; L[i]=(L[i][0]+np.array([0,0,recoil]),np.eye(3))
    W=fkL(L); hull=W[ID[G.HB]]; tip=W[ID[G.TIP]]; r=np.random.default_rng(arc if arc is not None else 0); at=np.array([0,0,-.03]); par=ID[G.PB]
    for k,b in enumerate(G.ZB):
        i=ID[b]
        if arc is None: X=np.eye(4); X[3,:3]=piv[i]-piv[0]; X=X@hull       # parked in the nose, whatever the turret does
        else: M=rz(r.uniform(0,360))@rx(r.uniform(-9,9))@ry(r.uniform(-9,9)); X=np.eye(4); X[:3,:3]=M; X[3,:3]=at; at=at+np.array([0,0,-G.ZL])@M; X=X@tip
        l=X@np.linalg.inv(W[sk.par[i]]); L[i]=(l[3,:3],l[:3,:3]); W[i]=X
    return L
ORD=order_of(rd(G.EX+'mage/figure_human_mage_idle.ska')); assert {h for h,_ in ORD}==set(sk.hash)
def clip(name,fn,dur,times,loop):
    t=np.array(times,float); PP=[fn(x) for x in t]; tr={}
    for i in range(sk.n):
        P=np.array([np.r_[p[i][0],1] for p in PP]); q=np.array([Ro.from_matrix(p[i][1]).as_quat() for p in PP])
        z=sk.name[i] in G.ZB
        for j in range(1,len(t)):
            if q[j]@q[0 if z else j-1]<0: q[j]*=-1
        for ty,v in((0,P),(1,q)):
            if np.abs(v-v[0]).max()<1e-7: tr[(sk.hash[i],ty)]=(t[:1],v[:1])
            elif z: tr[(sk.hash[i],ty)]=(t,v,np.zeros_like(v))
            else: tr[(sk.hash[i],ty)]=(t,v)
    write_ska(f'{D}/{PR}{name}.ska',ORD,tr,dur,loop); a=Anim(rd(f'{D}/{PR}{name}.ska')); print(name,round(a.dur,3),a.rep,'keys',len(ska_parse(rd(f'{D}/{PR}{name}.ska'))['T']))
sm=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1)); pi2=2*np.pi; lin=lambda n:np.arange(n)/n
up=lambda t,a,b:sm((t-a)/(b-a)); bump=lambda t,a,b,c,d:up(t,a,b)-up(t,c,d)
def idle(t): s=np.sin; return pose((.05*s(pi2*t),.07*s(pi2*2*t),.03*s(pi2*t+1)),1.5*s(pi2*2*t+.8),2.2*s(pi2*t+.4),0,2*s(pi2*2*t),2*s(pi2*t+.4),360*18*t,10*s(pi2*t),-8)
def special(t): s=np.sin; b=bump(t,.08,.26,.70,.90); return pose((.05*s(pi2*t),.07*s(pi2*2*t)+.12*b,.0),1.5*s(pi2*2*t+.8)-3*b,2.2*s(pi2*t+.4),22*b*s(pi2*(t-.1)*1.6),0,8*b*s(pi2*(t-.1)*1.6),360*18*t,-50*b*s(pi2*(t-.1)*1.6),-8-14*b)
def run(t): s=np.sin; return pose((.04*s(pi2*t),.22+.05*s(pi2*2*t),0),-11+1.2*s(pi2*2*t+.6),2.5*s(pi2*t),0,24+2*s(pi2*2*t),1.5*s(pi2*t),360*20*t,0,2)
def walk(t): s=np.sin; return pose((.04*s(pi2*t),.10+.05*s(pi2*2*t),0),-5+1.2*s(pi2*2*t+.6),2.5*s(pi2*t),0,11+2*s(pi2*2*t),1.5*s(pi2*t),360*18*t,0,-4)
F0,F1=.440,.600                                     # arc visible between these times; the game deals the blow around .45-.5
def attack(side):
    def f(t):
        s=np.sin; a=bump(t,.0,.26,.62,.95); h=bump(t,.05,.40,.60,.92); r=0 if t<F0 else np.exp(-(t-F0)/.07); on=F0<=t<=F1; q=int(np.floor((t-F0)/.016+1e-3))
        return pose((side*.35*a,.25*bump(t,.0,.2,.28,.46)-.05*h,.35*bump(t,.0,.2,.28,.46)-.55*h+.12*r),-10*h+3*r+5*bump(t,.0,.18,.25,.42),side*(-9)*a,side*7*a,14*h-10*bump(t,.0,.2,.28,.42),side*4*a,360*8*t,-side*9*h,-8-26*h,.07*r,(17+31*(side>0)+q) if on else None)
    return f
def cast(t): c=up(t,0,.55); s=np.sin; return pose((0,.45*c+.03*s(pi2*t),.18*c),7*c,3*s(pi2*t)*c,0,-7*c,0,360*4*t,0,-8+16*c,.05*c)
def resolve(t): k=1-up(t,.25,1); g=bump(t,0,.10,.18,.6); return pose((0,.45*k,.18*k-.38*g),7*k-13*g,0,0,-7*k+14*g,0,360*4*t,0,-8+16*k-10*g,.05*k+.10*bump(t,0,.05,.08,.3))
def hit(sx): return lambda t:pose((sx*.06,-.05,.08),4,sx*7,sx*2,-4,sx*3,90*t,0,-8)
if __name__=='__main__':
    A=lambda n:sorted(set(np.round(np.r_[lin(n),[F0-.0035,F0]+[F0+.016*k for k in range(1,11)]+[F0+.016*k-.0025 for k in range(1,11)]+[F1+.0035]],5)))
    clip('idle',idle,5.0,lin(72),1); clip('idlespecial',special,5.0,lin(108),1); clip('run',run,4.0,lin(80),1); clip('walk',walk,5.0,lin(72),1)
    clip('attack1',attack(1),2.1667,A(48),1); clip('attack2',attack(-1),2.1667,A(48),1); clip('cast',cast,1.1667,np.linspace(0,1,25),0); clip('resolve',resolve,.9167,np.linspace(0,1,31),0)
    for i,s in enumerate((1,-1,.4),1): clip(f'hit{i}',hit(s),.0833,(0,.5),1)
