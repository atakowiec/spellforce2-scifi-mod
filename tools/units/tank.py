"""Missile tank on the horse+rider skeleton. We keep bone names, hashes and hierarchy but move every bind pivot to where the tank needs it."""
from cfg import *; import parts; from parts import *; from model import fig_chunks
EX=os.path.join(HERE,'..','..','extracted')+'/'; SRC=EX+'mounted/figure_human_mounted_crossbowman.drs'
POD=np.array([0,.22,1.66]); TUR=np.array([0,.12,1.02]); RAD=np.array([0,.60,1.40]); R=.30
AX=[('Aanimal_hip_r',-1.40,.47,.25),('Aanimal_hip_l',-.90,.35,R),('Atail_1',-.30,.35,R),('Aanimal_fh_shoulder_r',.30,.35,R),('Aanimal_fh_shoulder_l',.90,.35,R),('Aneck_1',1.40,.47,.25)]
BOT,TOP,TB,LB,RB,PB='hip_r','hip_l','spine_sfk_1','shoulder_r','neck_1','palm_r'; HB='Aanimal_pelvis'
def pivots(names):
    P={n:np.array([0,0,.5]) for n in names}
    for b,y,z,_ in AX: P[b]=np.array([0,y,z])
    for n in names:
        if n in('pelvis_sfk',TB,'spine_sfk_2'): P[n]=TUR
        elif n in('shoulder_r','upper_arm_r','lower_arm_r','wrist_r','palm_r','lower_arm_attach_r'): P[n]=POD
        elif n in('neck_1','head','head_EFFECT_END'): P[n]=RAD
        elif n in(BOT,TOP): P[n]=np.array([0,0,0.])
        elif n in('shoulder_l','upper_arm_l','lower_arm_l','wrist_l','palm_l','lower_arm_attach_l'): P[n]=np.array([0,1.45,1.0])   # exhaust: used as an effect slot
    return P
def skeleton():
    raw=bytearray(fig_chunks(SRC)['skel']); s=Skel(bytes(raw)); P=pivots(s.name)
    for i,n in enumerate(s.name):
        p=P[n]; q=(p[0],p[2],p[1]); o=12+64*i
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),(-q[0],-q[1],-q[2]))): struct.pack_into('<3f',raw,o+16*r,*v)
    return bytes(raw)
def use(): 
    parts.sk=Skel(skeleton()); J.clear(); J.update({n:parts.sk.bind[i][3,[0,2,1]] for n,i in parts.sk.idx.items()}); return parts.sk
PITCH=2*np.pi*R/6
def ngon(r,n,o=.5): t=(np.arange(n)+o)*2*np.pi/n; return np.c_[np.cos(t)*r,np.sin(t)*r]
def body(p):
    # hull tub, deck, fenders
    p.prism([(-1.34,.30),(-1.60,.52),(-1.56,.70),(-1.02,1.00),(1.22,1.03),(1.50,.86),(1.44,.42),(1.25,.30)],-.62,.62,fx(),HB,HULL,.035,det='panel')
    p.prism([(-.30,-.02),(.30,-.02),(.44,.36),(.30,.46),(-.30,.46),(-.44,.36)],.0,.028,(np.array([0,-1.565,.72]),np.array([1.,0,0]),nrm([0,.54,.30]),nrm([0,-.30,.54])),HB,TEAM,.0,det='panel')
    for sx in(-1,1):
        p.prism([(-1.62,.80),(-1.50,.88),(1.45,.90),(1.60,.80),(1.60,.76),(-1.62,.76)],sx*.80-.24,sx*.80+.24,fx(),HB,DARK,.0)                             # fender
        O=np.array([sx*1.035,0,0]); p.prism([(-1.48,.86),(1.42,.88),(1.52,.70),(1.25,.52),(-1.25,.52),(-1.58,.68)],0,.045,(O,np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])),HB,HULL,.0,det='panel')
        p.prism([(-.95,.82),(.35,.82),(.20,.58),(-1.10,.58)],.040,.062,(O,np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])),HB,TEAM,.0,det='stripe')
        p.box((sx*.50,-1.50,.80),(.16,.10,.08),HB,DARK,.0); p.box((sx*.50,-1.555,.805),(.12,.03,.045),HB,GLOW,.0,low=False)                              # lights
        p.box((sx*.80,1.28,.98),(.30,.50,.18),HB,HULL,.0); p.cyl((sx*.46,1.30,.86),(sx*.50,1.66,1.02),.070,HB,DARK,8,.0); p.cyl((sx*.495,1.62,1.002),(sx*.503,1.685,1.032),.050,HB,ORNG,8,.0,low=False)
        p.box((sx*.52,1.505,.62),(.14,.03,.06),HB,ORNG,.0,low=False)
        # track belt (fixed part) and wheels
        tr=[(-1.12,.035),(-1.62,.38),(-1.66,.56),(-1.48,.72),(1.48,.72),(1.66,.56),(1.62,.38),(1.12,.035)]
        for a,b in zip(tr,tr[1:]+tr[:1]):
            a,b=np.array(a),np.array(b); d=nrm(b-a); m=(a+b)/2; L=np.linalg.norm(b-a); p.box((0,0,0),(L+.02,.36,.05),HB,DARK,.0,fr=(np.array([sx*.80,m[0],m[1]]),np.array([0,d[0],d[1]]),np.array([1.,0,0]),np.array([0,-d[1],d[0]])))
        for b,y,z,r in AX:
            fr=(np.array([sx*.80,y,z]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])); p.prism(ngon(r,12),-.12,.12,fr,b,DARK,.0,smooth=True); p.prism(ngon(r*.76,6),.10,.150,fr,b,HULL,.0,scale1=.80); p.prism(ngon(r*.26,6,0),.145,.175,fr,b,ORNG,.0)
        for k in range(8):
            y=-1.10+(k+.0)*PITCH*.955; p.box((sx*.80,y,.010),(.37,.075,.040),BOT,STEEL,.0)
        for k in range(9): p.box((sx*.80,-1.36+k*PITCH*.955,.752),(.37,.075,.034),TOP,STEEL,.0,low=False)
    p.box((0,1.10,1.04),(.80,.44,.05),HB,DARK,.0,det='vent'); p.prism([(1.44,.50),(1.44,.82),(1.53,.82),(1.53,.50)],-.36,.36,fx(),HB,DARK,.0,det='vent')
    # turret
    fr=(np.zeros(3),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.])); p.prism(ngon(.50,10)+[0,.12],1.0,1.07,fr,TB,DARK,.0)
    p.prism([(-.34,-.62),(.34,-.62),(.62,-.18),(.58,.62),(-.58,.62),(-.62,-.18)],1.06,1.38,fr,TB,HULL,.035,scale1=.84,det='panel')
    p.prism([(-.26,1.20),(.26,1.20),(.22,1.27),(-.22,1.27)],.52,.625,fy(),TB,GLOW,.0); p.cyl((.24,-.50,1.15),(.24,-.98,1.15),.034,TB,STEEL,8,.0); p.box((.24,-.98,1.15),(.09,.12,.09),TB,DARK,.0)
    for sx in(-1,1): p.prism([(-.10,1.12),(.50,1.12),(.44,1.32),(-.02,1.32)],sx*.575-.03,sx*.575+.03,fx(),TB,TEAM,.0,det='panel'); p.prism([(.02,1.34),(.42,1.34),(.30,1.74),(.14,1.74)],sx*.055-.035,sx*.055+.035,fx(),TB,DARK,.0)
    p.cyl((-.34,.40,1.36),(-.34,.40,1.42),.10,TB,STEEL,8,.0); p.cyl((.44,.50,1.36),(.46,.54,2.10),.010,TB,DARK,5,.0,r1=.004)
    p.cyl((0,.60,1.34),(0,.60,1.44),.030,RB,STEEL,6,.0); p.prism([(-.30,1.45),(.30,1.45),(.24,1.58),(-.24,1.58)],-.625,-.590,fy(),RB,HULL,.0,det='vent'); p.box((0,.585,1.515),(.42,.012,.030),RB,GLOW,.0,low=False)
def pod(p,b=HB):
    """origin = tilt axis"""
    p.cyl((-.20,0,0),(.20,0,0),.070,b,STEEL,8,.0)
    for sx in(-1,1):
        x=sx*.36; p.box((x,-.02,.02),(.38,.98,.42),b,HULL,.031 if False else .0,det='panel'); p.box((x,-.52,.02),(.40,.05,.44),b,DARK,.0); p.box((x,.48,.02),(.40,.05,.44),b,DARK,.0,det='vent')
        fr=(np.array([sx*.55,0,.02]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([sx,0,0.])); p.prism([(-.40,-.13),(.24,-.13),(.36,.13),(-.28,.13)],-.005,.020,fr,b,TEAM,.0,det='stripe')
        for dx in(-.095,.095):
            for dz in(-.10,.10): p.cyl((x+dx,-.53,.02+dz),(x+dx,-.565,.02+dz),.082,b,STEEL,8,.0,low=False) if False else None; p.prism(ngon(.080,8),.53,.560,(np.array([x+dx,0,.02+dz]),np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,-1.,0])),b,STEEL,.0); p.prism(ngon(.054,6),.555,.660,(np.array([x+dx,0,.02+dz]),np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,-1.,0])),b,ORNG,.0,scale1=.25)
