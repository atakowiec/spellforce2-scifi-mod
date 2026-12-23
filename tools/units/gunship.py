"""Hover gunship on the human_mage (griffin + rider) skeleton. Names, hashes and hierarchy stay, every bind pivot is moved (identity rotations)."""
from cfg import *; import parts; from parts import *; from model import fig_chunks
EX=os.path.join(HERE,'..','..','extracted')+'/'; SRC=EX+'mage/figure_human_mage.drs'
HB='Aanimal_pelvis'; C0=np.array([0,0,.35]); FF=np.array([-1.22,-.60,.42]); FR=np.array([-1.10,1.00,.62]); RF,RR=.52,.43
TILT={'f':'Awing_arm','r':'Aanimal_hip'}; SPIN={'f':'Awing_elbow','r':'Aanimal_knee'}; YB,PB,TIP='spine_sfk_1','spine_sfk_2','palm_r'
YAW=np.array([0,-.98,.05]); PIT=np.array([0,-1.00,-.14]); CT=np.array([0,-1.62,-.14]); ZB=['shoulder_l','upper_arm_l','lower_arm_l','wrist_l','palm_l']; ZP=np.array([0,-.78,.42]); ZL=.42
def pivots(names):
    P={n:C0 for n in names}
    for s,m in(('_r',1),('_l',-1)):
        q=np.array([m,1,1])
        for n in names:
            if n.startswith('Awing') and n.endswith(s): P[n]=FF*q
            if n in('Aanimal_hip'+s,'Aanimal_knee'+s,'Aanimal_ankle'+s) or (n.startswith(('Aanimal_toe','Aanimal_ball')) and n.endswith(s)): P[n]=FR*q
    for n in('pelvis_sfk',YB): P[n]=YAW
    P[PB]=PIT
    for n in('shoulder_r','upper_arm_r','lower_arm_r','wrist_r','palm_r','lower_arm_attach_r'): P[n]=CT
    for n in ZB+['lower_arm_attach_l']: P[n]=ZP
    return P
def skeleton():
    raw=bytearray(fig_chunks(SRC)['skel']); s=Skel(bytes(raw)); P=pivots(s.name)
    for i,n in enumerate(s.name):
        p=P[n]; q=(p[0],p[2],p[1]); o=12+64*i
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),(-q[0],-q[1],-q[2]))): struct.pack_into('<3f',raw,o+16*r,*v)
    return bytes(raw)
def use():
    parts.sk=Skel(skeleton()); J.clear(); J.update({n:parts.sk.bind[i][3,[0,2,1]] for n,i in parts.sk.idx.items()}); return parts.sk
def ngon(r,n,o=.5): t=(np.arange(n)+o)*2*np.pi/n; return np.c_[np.cos(t)*r,np.sin(t)*r]
def sidef(sx): return (np.zeros(3),np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.]))
def flatf(c): return (np.asarray(c,float),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.]))
def center(p):
    p.prism([(-1.58,.28),(-1.34,.60),(-.80,.88),(.20,.96),(1.05,.82),(1.78,.68),(1.82,.56),(1.05,.30),(.35,.10),(-.85,.04),(-1.42,.12)],-.27,.27,fx(),HB,HULL,.055,det='panel')
    p.prism([(-1.40,.62),(-.84,.93),(-.50,.985),(-.42,.90),(-.90,.72),(-1.36,.50)],-.205,.205,fx(),HB,DARK,.0)                    # dark glass nose
    p.prism([(-1.455,.505),(-1.36,.640),(-1.32,.625),(-1.40,.49)],-.175,.175,fx(),HB,GLOW,.0)                                          # sensor slit
    p.prism([(-.44,.93),(.18,.99),(.98,.85),(.94,.80),(.18,.93),(-.44,.88)],-.150,.150,fx(),HB,TEAM,.0,det='panel')
    for y in(.30,.52,.74): p.prism([(y-.030,.18),(y+.030,.18),(y+.030,1.005-.17*max(0,y-.2)),(y-.030,1.005-.17*max(0,y-.23))],-.288,.288,fx(),HB,GLOW,.0)      # energy ribs
    for sx in(-1,1):
        p.prism([(-1.22,.26),(-1.02,.60),(-.20,.72),(.18,.60),(.18,.22),(-.80,.12)],.24,.40,sidef(sx),HB,HULL,.0,scale1=.84,det='panel')
        p.prism([(-1.00,.34),(-.88,.54),(-.25,.62),(-.05,.52),(-.10,.30),(-.72,.24)],.385,.415,sidef(sx),HB,TEAM,.0,scale1=.95,det='stripe')
        p.prism([(.86,.40),(.86,.72),(1.42,.64),(1.42,.46)],.22,.36,sidef(sx),HB,DARK,.0,det='vent')
        a,b=np.array([sx*.27,1.30,.56]),np.array([sx*.29,1.64,.55]); p.cyl(a,b,.085,HB,STEEL,8,.0,r1=.105); p.cyl(b-[0,.02,0],b+[0,.014,0],.075,HB,ORNG,8,.0)
        O=np.array([sx*.14,1.50,.64]); up=nrm([sx*.62,.0,.80]); n=np.cross(np.array([0,1.,0]),up); p.prism([(-.22,0),(.26,0),(.46,.62),(.20,.66)],-.018,.018,(O,np.array([0,1.,0]),up,n),HB,TEAM,.0,det='stripe')     # V tail
        p.prism([(.195,.645),(.465,.605),(.50,.70),(.27,.73)],-.022,.022,(O,np.array([0,1.,0]),up,n),HB,ORNG,.0)
        p.cyl((sx*.22,-.45,.10),(sx*.34,-.50,-.16),.026,HB,DARK,5,.0); p.cyl((sx*.22,.45,.16),(sx*.34,.42,-.16),.026,HB,DARK,5,.0); p.prism([(-.72,-.15),(-.62,-.20),(.60,-.20),(.70,-.15)],.315,.365,sidef(sx),HB,STEEL,.0)   # skids
    p.cyl((.10,.95,.80),(.11,1.02,1.32),.010,HB,DARK,5,.0,r1=.004)
    # chin turret
    p.prism(ngon(.20,8),-.02,.10,flatf(YAW),YB,DARK,.0); p.prism(ngon(.165,8),-.20,-.01,flatf(YAW),YB,HULL,.0)
    for sx in(-1,1): p.prism([(-1.10,-.25),(-1.12,-.03),(-.90,-.03),(-.90,-.22)],.125,.165,sidef(sx),YB,TEAM,.0)
    p.cyl(PIT+[-.13,0,0],PIT+[.13,0,0],.075,PB,STEEL,8,.0); p.prism([(-1.30,-.22),(-1.30,-.06),(-.92,-.05),(-.92,-.23)],-.085,.085,fx(),PB,DARK,.0)
    # five pieces of the arc, parked inside the nose; attack clips throw them out
    for k,b in enumerate(ZB):
        Q=[np.array([0,0,0]),np.array([.075,-.12,.03]),np.array([-.070,-.27,-.045]),np.array([0,-ZL-.01,0])]; m=(-1)**k; r=.030-.003*k
        for a,c in zip(Q[:-1],Q[1:]): a=a*[m,1,1]+ZP; c=c*[m,1,1]+ZP; f,L=seg(a,c,(0,0,1)); p.prism([(-r,-r),(r,-r),(r,r),(-r,r)],-.012,L+.012,f,b,GLOW,.0)
def duct(p,C,R,tb,sb,h,n=10):
    for i in range(n):
        a0,a1=[2*np.pi*(i+j)/n for j in(0,1)]; q=[(np.cos(a)*r,np.sin(a)*r) for a,r in((a0,R),(a1,R),(a1,R-.065),(a0,R-.065))]; out=-np.cos((a0+a1)/2)
        p.prism(q,-h/2,h/2,flatf(C),tb,TEAM if out>.55 else HULL,.0,capmat=GLOW if out<=.55 else None)
    p.box((C[0],C[1],C[2]-h*.42),(2*R-.08,.060,.045),tb,DARK,.0); p.box((C[0],C[1],C[2]-h*.42),(.060,2*R-.08,.045),tb,DARK,.0)
    p.cyl(C+[0,0,-h*.55],C+[0,0,h*.20],.080,tb,DARK,8,.0); p.cyl(C+[0,0,h*.15],C+[0,0,h*.62],.088,sb,ORNG,8,.0,r1=.035)
    for i in range(5):
        a=2*np.pi*i/5; d=np.array([np.cos(a),np.sin(a),0]); t=np.array([-np.sin(a),np.cos(a),0]); c,s=np.cos(.42),np.sin(.42); X_=t*c+np.array([0,0,s]); Z_=-t*s+np.array([0,0,c])
        p.prism([(-.045,.05),(.045,.05),(.075,R-.085),(-.075,R-.085)],-.008,.008,(C+[0,0,h*.18],X_,d,Z_),sb,DARK,.0)
def right(p):
    p.prism([(-.95,.30),(-.95,.52),(-.28,.54),(-.28,.30)],.34,.60,sidef(-1),HB,DARK,.0,scale1=.62); p.cyl((-.52,-.60,.42),(-.78,-.60,.42),.062,TILT['f']+'_r',STEEL,8,.0)
    p.prism([(.72,.50),(.72,.72),(1.26,.70),(1.26,.52)],.22,.52,sidef(-1),HB,DARK,.0,scale1=.62); p.cyl((-.46,1.00,.62),(-.74,1.00,.62),.055,TILT['r']+'_r',STEEL,8,.0)
    duct(p,FF,RF,TILT['f']+'_r',SPIN['f']+'_r',.20); duct(p,FR,RR,TILT['r']+'_r',SPIN['r']+'_r',.17)
def emitter(p,b='palm_r'):
    """arc coil, origin = tip, body runs back along +y"""
    p.cyl((0,.40,0),(0,.02,0),.036,b,STEEL,8,.0)
    for y,r in((.31,.085),(.21,.074),(.11,.062)): p.cyl((0,y+.022,0),(0,y-.022,0),r,b,ORNG,8,.0)
    for y in(.26,.16): p.cyl((0,y+.018,0),(0,y-.018,0),.052,b,GLOW,8,.0); 
    p.cyl((0,.055,0),(0,-.02,0),.030,b,GLOW,8,.0,r1=.058); p.cyl((0,-.02,0),(0,-.085,0),.058,b,GLOW,8,.0,r1=.020)
    for a in(90,210,330): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); p.prism([(.10,.05),(.08,.095),(-.10,.075),(-.14,.035),(-.09,.052)],-.012,.012,(np.zeros(3),np.array([0,1.,0]),np.array([c,0,s]),np.array([-s,0,c])),b,DARK,.0)
