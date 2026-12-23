"""Own animations for the mech rifleman: body from blended poses, both hands IK-locked to the rifle."""
import sys,os; from cfg import *
from skaw import *; from model import *; from scipy.spatial.transform import Rotation as Ro, Slerp
sk,_=load_fig(X+'figure_human_scout.drs'); ID=sk.idx; A={n:Anim(rd(X+f'figure_human_scout_{n}.ska')) for n in ('aim','aim_65degree','shoot','shoot_65degree','idle','idlewar','idlespecial','walk','run')}
Q=lambda M:Ro.from_matrix(M)            # row-vector matrices, same convention as q2m
def pose(an,t): 
    return [(an.ev(sk.hash[i],0,t)[:3].copy(),q2m(an.ev(sk.hash[i],1,t))) for i in range(sk.n)]
def blend(P,R,w):
    return [(p*(1-w)+r*w,Slerp([0,1],Ro.concatenate([Q(a),Q(b)]))(w).as_matrix()) for (p,a),(r,b) in zip(P,R)]
def fk(P):
    W=np.zeros((sk.n,4,4))
    for i,(p,M) in enumerate(P):
        L=np.eye(4); L[:3,:3]=M; L[3,:3]=p; W[i]=L@(W[sk.par[i]] if sk.par[i]>=0 else np.eye(4))
    return W
def rot(ax,deg): # world rotation in row convention: v' = v@R, right-hand rule about ax in the stored coordinates
    return Ro.from_rotvec(np.radians(deg)*np.asarray(ax,float)).as_matrix().T
def setworld(P,W,i,R):   # give bone i world rotation R
    par=W[sk.par[i]][:3,:3] if sk.par[i]>=0 else np.eye(3); P[i]=(P[i][0],R@par.T)
def limb(P,up,lo,end,target,Rend,pole):
    """two bone IK. target/Rend: world position and rotation of 'end'; pole: world direction the joint should point to"""
    W=fk(P); S=W[up][3,:3]; a=np.linalg.norm(P[lo][0]); b=np.linalg.norm(P[end][0]); d=target-S; D=np.linalg.norm(d); miss=max(0,D-(a+b)*.998); D=np.clip(D,abs(a-b)*1.02,(a+b)*.998); dn=d/np.linalg.norm(d)
    c=(a*a+D*D-b*b)/(2*a*D); pv=np.asarray(pole,float); pv=pv-dn*(pv@dn); pv/=np.linalg.norm(pv); E=S+dn*a*c+pv*a*np.sqrt(max(0,1-c*c)); T=S+dn*D
    # keep each bone's own twist: minimal rotation from its current axis to the new one
    for bone,child,q in ((up,lo,E),(lo,end,T)):
        W=fk(P); cur=W[child][3,:3]-W[bone][3,:3]; new=q-W[bone][3,:3]; cur/=np.linalg.norm(cur); new/=np.linalg.norm(new); v=np.cross(cur,new); s=np.linalg.norm(v)
        if s>1e-9: ang=np.arctan2(s,cur@new); setworld(P,W,bone,W[bone][:3,:3]@Ro.from_rotvec(v/s*ang).as_matrix().T)
    W=fk(P); setworld(P,W,end,Rend); return miss
PLR=np.linalg.inv(sk.local[ID['palm_r']]); PLL=np.linalg.inv(sk.local[ID['palm_l']])
# left palm relative to right palm (= rifle) taken from the original two-handed aim
_w=fk(pose(A['aim'],1.0)); LREL=_w[ID['palm_l']]@np.linalg.inv(_w[ID['palm_r']]); FWD=np.array([-1.,0,0]); UPL=np.array([0,-.633,-.774])
def hands(P,G,slide=0.,wl=1.,pr=(-.55,-1,.35),pl=(.45,-1,.1)):
    """G: 4x4 world transform of palm_r (=rifle). slide: move left hand forward along the fore-end"""
    P[ID['palm_r']]=(sk.local[ID['palm_r']][3,:3],sk.local[ID['palm_r']][:3,:3]); P[ID['palm_l']]=(sk.local[ID['palm_l']][3,:3],sk.local[ID['palm_l']][:3,:3])
    Wr=PLR@G; m=limb(P,ID['upper_arm_r'],ID['lower_arm_r'],ID['wrist_r'],Wr[3,:3],Wr[:3,:3],pr)
    if wl>0:
        L=LREL.copy(); L[3,:3]+=FWD*slide; Wl=PLL@(L@G); m2=limb(P,ID['upper_arm_l'],ID['lower_arm_l'],ID['wrist_l'],Wl[3,:3],Wl[:3,:3],pl); m=max(m,m2)
    return m
FING=[i for n,i in ID.items() if n.startswith(('thumb','index'))]; GRIP=pose(A['aim'],1.0)
def grip(P): 
    for i in FING: P[i]=GRIP[i]
def turn(P,names,R):
    """extra world-space rotation spread over a chain"""
    k=len(names); r=Ro.from_matrix(R).as_rotvec()/k
    for n in names: W=fk(P); setworld(P,W,ID[n],W[ID[n]][:3,:3]@Ro.from_rotvec(r).as_matrix())
SP=['spine_1','spine_2','spine_3','spine_4','spine_5']; ex=np.array([1.,0,0]); ey=np.array([0,1.,0]); ez=np.array([0,0,1.])
def feet(P,W0):
    """keep the feet where W0 had them after the pelvis moved"""
    for s in 'rl':
        k=W0[ID['knee_'+s]][3,:3]-(W0[ID['hip_'+s]][3,:3]+W0[ID['ankle_'+s]][3,:3])/2; limb(P,ID['hip_'+s],ID['knee_'+s],ID['ankle_'+s],W0[ID['ankle_'+s]][3,:3],W0[ID['ankle_'+s]][:3,:3],k+np.array([0,0,-.05]))
def gunrot(G,pitch=0,yaw=0,back=0,up=0,side=0):
    """move the rifle in its own frame: pitch>0 = muzzle up, back = metres of recoil"""
    f=FWD@G[:3,:3]; u=UPL@G[:3,:3]; r=np.cross(f,u); H=G.copy(); R=Ro.from_rotvec(r*np.radians(pitch)).as_matrix().T; f2=f@R
    if f2@u<0 and pitch>0 or f2@u>0 and pitch<0: R=R.T
    H[:3,:3]=G[:3,:3]@R@rot(ey,yaw); H[3,:3]=G[3,:3]-f*back+u*up+r*side; return H
sm=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1))
def bake(path,fn,dur,n,loop,order):
    """fn(t 0..1) -> local pose"""
    T=np.arange(n)/n if loop else np.linspace(0,1,n); PP=[fn(t) for t in T]; tr={}
    for i in range(sk.n):
        tr[(sk.hash[i],0)]=(T,np.array([np.r_[p[i][0],1] for p in PP])); q=np.array([Q(p[i][1]).as_quat() for p in PP])
        for j in range(1,len(q)):
            if q[j]@q[j-1]<0: q[j]*=-1
        tr[(sk.hash[i],1)]=(T,q)
    write_ska(path,order,tr,dur,loop)
ORD=order_of(rd(X+'figure_human_scout_idle.ska')); miss=[]
# ---------------- shooting: heavy rail-rifle kick, settle, vent, lower
def shoot(hi,lo):
    P0,P1=pose(A[hi],1.0),pose(A[hi],0.0); Wa=fk(P0); Ga=Wa[ID['palm_r']]; W1=fk(P1)
    def f(t):
        s=t*1.4167; w=sm((s-.80)/.56); P=blend(P0,P1,w); W=fk(P); feet_ref=W.copy(); G=W[ID['palm_r']].copy()
        # recoil envelope: 40 ms rise, damped return; small second-order wobble from the actuators
        k=(sm(s/.045) if s<.045 else np.exp(-(s-.045)/.13)); wob=0 if s<.045 else np.exp(-(s-.045)/.22)*np.sin((s-.045)*30)*.22
        vent=np.exp(-((s-.62)/.10)**2)              # short cooling nudge before lowering
        x=(k+wob)*(1-w)
        P[0]=(P[0][0]+np.array([0,-.022*x,.030*x]),P[0][1]); feet(P,feet_ref)
        turn(P,SP,rot(ex,5.0*x)); turn(P,['neck_1','neck_2'],rot(ex,-3.5*x))
        W=fk(P); G2=gunrot(G,pitch=6.5*x-3.0*vent*(1-w),back=.085*x,up=.012*x); miss.append(hands(P,G2)); grip(P); return P
    return f
# ---------------- carrying the rifle
def carry(P,R5,rel,bob=(0,0),slide=.0):
    G=rel@R5; G=G.copy(); G[3,1]+=bob[0]; m=hands(P,G,slide=slide); miss.append(m); grip(P)
def chestrel():
    """low-ready: rifle across the front, muzzle left-down, both hands on it; defined in the space of spine_5"""
    W=fk(pose(A['idle'],0)); G=W[ID['palm_r']]; return G@np.linalg.inv(W[ID['spine_5']])
REL=chestrel()
def port_arms():
    """rifle in chest space, averaged from the two-handed combat idle"""
    R=[(lambda W:W[ID['palm_r']]@np.linalg.inv(W[ID['spine_5']]))(fk(pose(A['idlewar'],t))) for t in np.arange(8)/8]; G=np.eye(4); G[:3,:3]=Ro.concatenate([Q(r[:3,:3]) for r in R]).mean().as_matrix(); G[3,:3]=np.mean([r[3,:3] for r in R],0); return G
PORT=port_arms()
def locomotion(name,lag,amp,lean):
    an=A[name]
    def f(t):
        P=pose(an,t); turn(P,SP,rot(ex,lean)); turn(P,['neck_1','neck_2'],rot(ex,-lean)); W=fk(P)
        for s in 'rl': P[ID['shoulder_'+s]]=(P[ID['shoulder_'+s]][0],blend(P,pose(A['idlewar'],0),.6)[ID['shoulder_'+s]][1])
        W=fk(P); G=PORT@W[ID['spine_5']]; ph=2*np.pi*(2*t-lag); G=gunrot(G,pitch=amp*70*np.sin(ph),up=amp*np.sin(ph)); miss.append(hands(P,G)); grip(P); return P
    return f
CLIPS={'shoot':(shoot('aim','aim'),A['shoot'].dur,35,0),'shoot_65degree':(shoot('aim_65degree','aim_65degree'),A['shoot_65degree'].dur,35,0),'walk':(locomotion('walk',.15,.010,-1.5),A['walk'].dur,24,1),'run':(locomotion('run',.15,.018,-3),A['run'].dur,16,1)}
def build(d):
    os.makedirs(d,exist_ok=True)
    for n,(f,dur,k,loop) in CLIPS.items():
        miss.clear(); bake(f'{d}/figure_human_scout_{n}.ska',f,dur,k,loop,order_of(rd(X+f'figure_human_scout_{n}.ska'))); a=Anim(rd(f'{d}/figure_human_scout_{n}.ska')); o=Anim(rd(X+f'figure_human_scout_{n}.ska'))
        # checks: tracks, duration, left hand stays on the rifle between keys, feet vs original for locomotion
        e=[];ft=[]
        for t in np.linspace(0,1,97)[:-1]:
            W=world(sk,a,t); L=(W[ID['palm_l']]@np.linalg.inv(W[ID['palm_r']]))[3,:3]; e.append(np.linalg.norm(L-LREL[3,:3])); W0=world(sk,o,t); ft.append(max(np.linalg.norm(W[ID['ankle_'+s]][3,:3]-W0[ID['ankle_'+s]][3,:3]) for s in 'rl'))
        print(n,'dur',round(a.dur,4),'==',round(o.dur,4),'tracks',len(a.tr),'reach miss',round(float(max(miss)),4),'left hand drift max',round(max(e),4),'ankle diff vs original',round(max(ft),4),'bytes',os.path.getsize(f'{d}/figure_human_scout_{n}.ska'))
if __name__=='__main__': build(OUT+'/step2')
