"""17 clips for the builder drone. Everything is procedural: the body is one rigid piece carried by the pelvis, arms by two-bone IK, fans spin on leaf bones. Durations = original clips."""
from drone import *; from skaw import write_ska,order_of; from scipy.spatial.transform import Rotation as Ro
RAW=skel_(); k=Skel(RAW); ID=k.idx; n_b=k.n; BI=k.bind; od=order_of(rd(WD+'figure_human_worker_build.ska')); C0=A3(0,1.50,.03); s2=2*np.pi; sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1)); G3=lambda d:A3(d[0],d[2],d[1])
rot=lambda ax,d:Ro.from_rotvec(np.radians(d)*np.asarray(ax,float)).as_matrix().T
PX=1 if (A3(0,1.,0)@rot((1,0,0),10))[2]<0 else -1                                # +pitch = nose down / top forward
def H(R=np.eye(3),p=(0,0,0)): M=np.eye(4); M[:3,:3]=R; M[3,:3]=p; return M
def body(d=(0,0,0),pitch=0,yaw=0,roll=0): return H(p=-C0)@H(rot((0,0,1),roll)@rot((1,0,0),PX*pitch)@rot((0,1,0),yaw))@H(p=C0+np.array(d,float))
inv=np.linalg.inv; un=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def rmin(a,b):
    a,b=un(a),un(b); v=np.cross(a,b); c=a@b; s=np.linalg.norm(v)
    if s<1e-9: return np.eye(3)
    return rot(v/s,np.degrees(np.arctan2(s,c)))
RT=1 if np.allclose(A3(1.,0,0)@rmin((1,0,0),(0,1,0)),(0,1,0),atol=1e-6) else -1
L_=lambda a,b:BI[ID[a]]@inv(BI[ID[b]])
def frame(a,phi):
    """palm frame whose -z (tool direction) is a"""
    z=-un(a); h=A3(0,1,0) if abs(z[1])<.95 else A3(0,0,1); x=un(np.cross(h,z)); y=np.cross(z,x); c,s=np.cos(np.radians(phi)),np.sin(np.radians(phi)); return np.array([x*c+y*s,-x*s+y*c,z])
def arm(W,s,MB,Pm):
    """Pm: palm matrix in world"""
    q=1 if s=='_l' else -1; Sh=(np.r_[A3(q*SHO[0],SHO[2],SHO[1]),1]@MB)[:3]; Ww=inv(L_('palm'+s,'wrist'+s))@Pm; u,e,w=[BI[ID[b+s]][3,:3] for b in('upper_arm','lower_arm','wrist')]; l1,l2=np.linalg.norm(e-u),np.linalg.norm(w-e); T=Ww[3,:3]; d=T-Sh; D_=np.linalg.norm(d)
    if D_>l1+l2-.01: Ww[3,:3]=T=Sh+d/D_*(l1+l2-.01); D_=l1+l2-.01
    if D_<.12: Ww[3,:3]=T=Sh+d/D_*.12; D_=.12
    d=un(T-Sh); a=(l1*l1-l2*l2+D_*D_)/(2*D_); h=np.sqrt(max(l1*l1-a*a,0)); hint=A3(q*1.0,-.55,.45)@MB[:3,:3]; hint=un(hint-d*(hint@d)); E_=Sh+d*a+hint*h; RB=MB[:3,:3]
    W['upper_arm'+s]=H(BI[ID['upper_arm'+s]][:3,:3]@RB@rmin((e-u)@RB,E_-Sh),Sh); W['lower_arm'+s]=H(BI[ID['lower_arm'+s]][:3,:3]@RB@rmin((w-e)@RB,T-E_),E_); W['wrist'+s]=Ww
    for b in('palm','thumb_1','index_1'): W[b+s]=L_(b+s,'wrist'+s)@Ww
    for b,p in(('thumb_2','thumb_1'),('thumb_3','thumb_2'),('index_2','index_1')): W[b+s]=L_(b+s,p+s)@W[p+s]
    W['lower_arm_attach'+s]=L_('lower_arm_attach'+s,'lower_arm'+s)@W['lower_arm'+s]; fw=un(T-E_); hd=un(W['palm'+s][3,:3]-T); return 1-fw@hd+max(0,(np.linalg.norm((inv(L_('palm'+s,'wrist'+s))@Pm)[3,:3]-Sh)-(l1+l2-.01)))*20
def solve(S,phis=None):
    """S: dict MB, r=(pos,axis) l=(pos,axis) | l_frame, tool grip. Positions in body space, game coords"""
    MB=S['MB']; W={}; out={}
    def tr(p,a,phi): return H(frame(a,phi),p)@MB
    cost=lambda s,p,a,phi:arm({},s,MB,tr(p,a,phi))
    p,a=S['r']; phi=S.get('rphi'); 
    if phi is None: phi=phis['r'] if phis else min(range(0,360,10),key=lambda f:cost('_r',p,a,f))
    out['r']=phi; arm(W,'_r',MB,tr(p,a,phi))
    if 'lm' in S: arm(W,'_l',MB,S['lm']@MB); out['l']=0
    else:
        p,a=S['l']; phi=phis['l'] if phis else min(range(0,360,10),key=lambda f:cost('_l',p,a,f)); out['l']=phi; arm(W,'_l',MB,tr(p,a,phi))
    for i,b in enumerate(k.name):
        if b not in W: W[b]=BI[i]@MB
    if S.get('flame'): W['neck_1']=BI[ID['neck_1']]@H(p=(0,S['flame'],0))@MB
    W['head_EFFECT_END']=H(p=S.get('sp',(0,-4,0))); return W,out
def tip(S,y): 
    """world position of a point y along the tool"""
    p,a=S['r']; return (np.r_[np.asarray(p)+un(a)*y,1]@S['MB'])[:3]
def clip(name,f,n,loop,turns,dur=None,steps=(),spin=None):
    o=Anim(rd(f'{WD}figure_human_worker_{name}.ska')); dur=dur or o.dur; e=.9995 if loop else 1; ts=np.linspace(0,e,n); ts=np.array(sorted(set(np.round(ts,5))|{round(x,5) for s in steps for x in(s-.0008,s) if 0<x<e})); _,ph=solve(f(.0)); WW=[solve(f(t),ph)[0] for t in ts]; tr={}
    for i,b in enumerate(k.name):
        if b in FAN: continue
        P_=k.name[k.par[i]] if k.par[i]>=0 else None; Q=[w[b]@inv(w[P_]) if P_ else w[b] for w in WW]; p=np.array([np.r_[q[3,:3],1] for q in Q]); r=np.array([Ro.from_matrix(q[:3,:3].T).as_quat() if False else Ro.from_matrix(q[:3,:3]).as_quat() for q in Q])
        for j in range(1,len(r)):
            if r[j]@r[j-1]<0: r[j]*=-1
        for ty,v in((0,p),(1,r)):
            if np.abs(v-v[0]).max()<2e-5: tr[(k.hash[i],ty)]=(np.zeros(1),v[:1]); continue
            if b=='head_EFFECT_END': tr[(k.hash[i],ty)]=(ts,v,np.zeros_like(v)); continue
            tr[(k.hash[i],ty)]=(ts,v,np.gradient(v,ts,axis=0,edge_order=2))
    for j,b in enumerate(FAN):
        i=ID[b]; P_=k.par[i]; sg=(1,-1,-1,1)[j]; m=max(2,int(turns*16)+1) if spin is None else 60; tf=np.linspace(0,e,m); A=[spin(t,j)*sg for t in tf] if spin else [sg*360*turns*t/e for t in tf]; Q=[H(rot((0,1,0),a),BI[i][3,:3])@inv(BI[P_]) for a in A]; r=np.array([Ro.from_matrix(q[:3,:3]).as_quat() for q in Q])
        for q in range(1,m):
            if r[q]@r[q-1]<0: r[q]*=-1
        tr[(k.hash[i],0)]=(np.zeros(1),np.r_[Q[0][3,:3],1][None]); tr[(k.hash[i],1)]=(tf,r,np.gradient(r,tf,axis=0,edge_order=2))
    assert set(od)==set(tr); f_=f'{UD}/figure_realm_builderdrone_{name}.ska'; write_ska(f_,od,tr,dur,loop); a=Anim(rd(f_)); W0,W1=[world(k,a,t) for t in(0,.9995)]; nf=[i for i,b in enumerate(k.name) if b!='head_EFFECT_END']; print(f'{name:14s} {a.dur:.3f} loop {int(a.rep)} {os.path.getsize(f_)//1024} KB  loop gap {np.abs(W0[nf]-W1[nf]).max():.4f}')
HR=lambda dy=0,dz=0,dx=0:(A3(-.57+dx,1.02+dy,-.12+dz),A3(.0,-.55,-.83)); HL=lambda dy=0,dz=0,dx=0:(A3(.57+dx,1.02+dy,-.12+dz),A3(0,-.9,-.35))
CARGO=H(np.array([(0,0,-1.),(0,1,0),(1,0,0)]),(0.07,1.965,-.01))                       # palm under the load, long side left-right
if np.linalg.det(CARGO[:3,:3])<0: CARGO[0,:3]*=-1; CARGO[3,2]=.07
def idle(t,c=2): return dict(MB=body((0,.045*np.sin(s2*c*t),0),pitch=1.5*np.sin(s2*c*t+1),yaw=9*np.sin(s2*t),roll=1.8*np.sin(s2*c*t+.5)),r=HR(.03*np.sin(s2*c*t-1)),l=HL(.03*np.sin(s2*c*t-1.2)))
def special(t):
    y=38*(sm((t-.08)/.10)-sm((t-.30)/.10))-38*(sm((t-.36)/.12)-sm((t-.60)/.10)); hop=sum(np.sin(np.pi*np.clip((t-a)/.10,0,1))**2 for a in(.70,.80)); return dict(MB=body((0,.045*np.sin(s2*2*t)+.10*hop,0),pitch=-6*hop,yaw=y,roll=.18*y+1.5*np.sin(s2*2*t)),r=HR(.03*np.sin(s2*2*t-1)+.10*hop),l=HL(.03*np.sin(s2*2*t-1.2)+.16*hop,-.06*hop))
def war(t): return dict(MB=body((0,.03*np.sin(s2*3*t),-.05),pitch=9,roll=2.5*np.sin(s2*3*t)),r=(A3(-.44,1.20,-.42),A3(.10,-.12,-1)),l=(A3(.44,1.18,-.40),A3(-.2,-.3,-.9)))
def carryidle(t): S=idle(t); S['MB']=body((0,-.03+.04*np.sin(s2*2*t),0),yaw=5*np.sin(s2*t),roll=1.2*np.sin(s2*2*t+.5)); S['lm']=CARGO; return S
def move(tilt,b,back,c=1,yaw=0): return lambda t:dict(MB=body((0,b*np.sin(s2*c*t)-.02,0),pitch=tilt+1.2*np.sin(s2*c*t+1),roll=2.0*np.sin(s2*c*t)),r=(A3(-.57,1.06+.02*np.sin(s2*c*t-1),back),A3(0,-.85,-.5)),l=(A3(.57,1.06+.02*np.sin(s2*c*t-1.3),back),A3(0,-.95,.15)))
def carry(t): S=move(7,.02,.0)(t); S['lm']=CARGO; return S
SPK=(0,-4,0)
def build(t): a=s2*t; S=dict(MB=body((.03*np.sin(a),.02*np.cos(a)-.04,-.04),pitch=9,yaw=6*np.sin(a),roll=2*np.cos(a)),r=(A3(-.20+.05*np.cos(2*a),1.17+.035*np.sin(2*a),-.56),A3(.18,-.22,-1)),l=(A3(.36,1.22+.03*np.sin(a),-.50),A3(-.4,-.2,-.9))); S['sp']=tip(S,.60) if .08<=t<.80 else SPK; return S
def drill(t):
    v=np.sin(s2*9*t); u=.5-.5*np.cos(s2*t); a=un(A3(.06,-.62,-.80)); p=A3(-.10,1.27,-.47)+a*(.075*u+.013*v*u); S=dict(MB=body((0,-.05-.05*u+.006*v*u,-.05*u),pitch=7+7*u,roll=.8*v*u),r=(p,a),rphi=RP); R=frame(a,RP); S['l']=(p+R[2]*-.22+R[1]*.19,A3(.1,.95,.3)); S['sp']=tip(S,1.02) if .25<=t<.82 else SPK; return S
def best():
    """twist of the drill that puts the side grip to the left hand"""
    a=un(A3(.06,-.62,-.80)); return max(range(0,360,5),key=lambda f:frame(a,f)[1]@A3(1,.25,0))
RP=best()
def lenya(t):
    w=np.sin(s2*2*(t-.10)); a=un(A3(.55*w,-.62,-.80)); g=.5-.5*np.cos(s2*2*(t-.05)); S=dict(MB=body((0,-.20+.02*np.sin(s2*t),-.05),pitch=15,yaw=5*w,roll=2*w),r=(A3(-.22+.06*w,1.12,-.50),a),l=(A3(.34,1.02+.10*g,-.50),A3(-.2,-.95,-.3))); S['sp']=tip(S,.74) if .27<=t<.40 or .77<=t<.90 else SPK; return S
def attack(t):
    h=.3228; x=np.sin(np.pi/2*np.clip((t-.16)/(h-.16),0,1))*(1-sm((t-.40)/.35)); b=np.sin(np.pi*np.clip(t/.26,0,1))**2; S=dict(MB=body((0,.03*b,.14*b-.34*x),pitch=-9*b+16*x,yaw=10*b-12*x),r=(A3(-.42+.20*x,1.14+.06*b+.10*x,-.24+.12*b-.34*x),A3(.15*x,-.35+.2*x,-1)),l=(A3(.46,1.14,-.30+.10*x),A3(-.1,-.5,-.85))); S['sp']=tip(S,.58) if h<=t<h+.12 else SPK; return S
def hit(q): return lambda t:dict(MB=body((.02*q*np.sin(s2*t),-.02*np.sin(s2*t),.03*np.sin(np.pi*t)**2),pitch=-4*np.sin(np.pi*t)**2,roll=4*q*np.sin(np.pi*t)**2),r=HR(),l=HL())
VB=None
def low(MB): return (np.c_[VB,np.ones(len(VB))]@MB)[:,1].min()
def die(t):
    s=t*2.708; f=s-.55; w=np.clip(s/.55,0,1); pit=-10*np.sin(s*9)*w-58*sm(f/.75); rol=14*np.sin(s*11)*w*(1-sm(f/.3))+38*sm(f/.9)+(3*np.exp(-(f-1)*4)*np.sin((f-1)*14) if f>1 else 0); yaw=70*sm(f/1.0); y=.07*np.sin(s*8)*w*(1-sm(f/.2))-(.5*6.5*f*f if f>0 else 0); M=body((0,y,0),pit,yaw,rol); g=low(M); tb=f-.62; b=.10*abs(np.sin(np.pi*np.clip(tb/.34,0,1)))+.03*abs(np.sin(np.pi*np.clip((tb-.34)/.2,0,1))) if tb>0 else 0
    if g<b: M=M@H(p=(0,b-g,0))
    L=sm(f/.8); return dict(MB=M,r=HR(.10*L,-.10*L,-.02),l=HL(.14*L,.05*L,.02),flame=.34*sm((s-.45)/.15))
def die_spin(t,j): s=t*2.708; T=(.35,.9,.6,1.3)[j]; w=720; return w*min(s,.25)+(w*T*(1-np.exp(-(s-.25)/T*2.2))/2.2 if s>.25 else 0)
if __name__=='__main__':
    m=drone_(); keep=[i for i,b in enumerate(m.B) if b in('spine_5',)]; VB=np.array(m.V)[keep][:,[0,2,1]]
    clip('idle',idle,34,1,10); clip('idlespecial',special,60,1,10); clip('idlewar',war,34,1,10); clip('idleshoulder',carryidle,34,1,12); clip('walk',move(8,.025,.02),13,1,2); clip('run',move(17,.02,.12),11,1,2); clip('carryshoulder',carry,13,1,2)
    clip('build',build,25,1,2,steps=(.08,.80)); [clip(c,drill,61,1,2,steps=(.25,.82)) for c in('chop','chop_stone','chop_silver')]; clip('pick_lenya',lenya,49,1,6,steps=(.27,.40,.77,.90)); clip('attackright',attack,33,1,2,steps=(.3228,.4428)); [clip(f'hit{i}',hit(q),5,1,.25) for i,q in((1,1),(2,-1),(3,.5))]; clip('die',die,68,0,0,spin=die_spin)
