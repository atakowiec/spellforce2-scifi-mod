"""Dwarven Catapult as a tracked howitzer: long gun with recoil cylinders, gun shield, rear spades that dig in when it stands, shell rack, dozer blade.
Onager skeleton (11 bones) with rewritten pivots, own clips. Bones: wheel_* = sprockets, throwing_arm_1 = gun, throwing_arm_attatchment_stone = muzzle heat, lever_1 = spades, glas_1 / shield_1 = lower / upper track links."""
from mil import *; from siege import colours,GL,disc; from skaw import write_ska,order_of; from scipy.spatial.transform import Rotation as Ro
CS=EX+'dwarf_onager/figure_dwarf_onager.drs'; PIT=.23; WR=.36; BAR=A3(0,.30,1.36); EL=48; LEN=2.75; SPD=A3(0,1.62,.62); BOT,TOP='glas_1','shield_1'; Zw=.46
WH={'wheel_front_1_r':(-.98,-1.30),'wheel_front_1_l':(.98,-1.30),'wheel_rear_1_r':(-.98,1.30),'wheel_rear_1_l':(.98,1.30)}; dirb=lambda e:A3(0,-np.cos(np.radians(e)),np.sin(np.radians(e)))
def cskel():
    raw=bytearray(fig_chunks(CS)['skel']); s=Skel(bytes(raw)); P=dict.fromkeys(s.name,A3(0,0,0)); P['root']=A3(0,0,.5); P['throwing_arm_1']=BAR; P['throwing_arm_attatchment_stone']=BAR+dirb(EL)*LEN; P['lever_1']=SPD; P['catapult_top']=A3(0,1.32,1.60); [P.__setitem__(b,A3(x,y,Zw)) for b,(x,y) in WH.items()]
    for i,n in enumerate(s.name):
        q=P[n][[0,2,1]]
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),-q)): struct.pack_into('<3f',raw,12+64*i+16*r,*v)
    return bytes(raw)
def hull(m,wreck=False):
    R='root'; W=lambda b:R if wreck else b
    # hull: rounded tub through sections from nose to tail
    sec=lambda y,w,z0,z1,c=.28:[(x*w,y,z0+(z1-z0)*t) for x,t in((-.80,0),(.80,0),(1,c),(1,.72),(.80,1),(-.80,1),(-1,.72),(-1,c))]
    m.shell([sec(-1.78,.52,.46,.78),sec(-1.62,.66,.34,.96),sec(-1.05,.72,.30,1.10),(sec(.95,.72,.30,1.10)),sec(1.50,.70,.34,1.04),sec(1.72,.58,.46,.90)],R,HULL,(DARK,DARK),seam=(1,2,3,4))
    for q in(-1,1):
        x=q*.98; prof=[(-1.72,.46),(-1.62,.72),(-1.36,.84),(1.36,.84),(1.62,.72),(1.72,.46),(1.62,.20),(1.36,.08),(-1.36,.08),(-1.62,.20)]; m.shell([[(x+o,a*k,Zw+(b-Zw)*k) for a,b in prof] for o,k in((-.20,.985),(-.17,1.),(.17,1.),(.20,.985))],R,DARK,(DARK,DARK),crease=30)
        for y in(-.78,-.26,.26,.78): disc(m,(x+q*.16,y,.33),(q,0,0),.225,.07,R,STEEL,DARK,10); disc(m,(x+q*.23,y,.33),(q,0,0),.085,.03,R,ORNG,DARK,6)
        # fender: curved plate over the track, skirt with panels
        P_=[[(x+q*dx,y,z+dz) for dx,dz in((-.30,.0),(.20,.0),(.30,-.05),(.33,-.16))] for y,z in((-1.92,.66),(-1.70,.90),(-1.36,1.00),(1.36,1.00),(1.70,.90),(1.86,.72))]; m.sheet(P_,R,HULL,.045,away=(x-q*.2,0,.3),rim=DARK,seam=(2,3),back=True)
        for i,(y0,y1,mt) in enumerate(((-1.30,-.48,HULL),(-.44,.44,TEAM),(.48,1.30,HULL))): m.plate([(y0,.0),(y1,.0),(y1-.05,-.34),(y0+.05,-.34)],(x+q*.315,0,.88),(0,1,0),UPz,(q,0,0),R,mt,.045)
        m.plate([(-.20,0),(.20,0),(.20,.15),(-.20,.15)],(x+q*.02,-1.93,.52),(1,0,0),UPz,(0,-1,.15),R,ORNG,.04,det='haz',s1=.97); m.rod((x-q*.30,-1.60,.99),(x-q*.30,-1.72,.99),.085,R,DARK,8); m.rod((x-q*.30,-1.715,.99),(x-q*.30,-1.735,.99),.066,R,GLOW,8,low=False)
        m.vert([(.98,.17,.36,-.55),(1.03,.19,.40,-.55),(1.20,.19,.40,-.55),(1.25,.16,.36,-.55)],R,ACC,x=q*.98,n=10,p=3.6,caps=(DARK,ACC)); m.box((q*.98,-.55,1.262),(.16,.05,.02),R,DARK,.0,low=False)
    # dozer blade
    P_=[[(X_,-2.14-.16*np.cos(t)+.10*abs(X_)**2,.46+.36*np.sin(t)) for X_ in(-1.12,-.75,0,.75,1.12)] for t in np.radians((-78,-40,0,40,72))]; m.sheet(P_,R,STEEL,.05,away=(0,-1.2,.46),rim=DARK,back=True,mats=lambda k:ORNG if k[0]==0 else STEEL,seam=(1,)); m.plate([(-.42,-.085),(.42,-.085),(.42,.085),(-.42,.085)],(0,-2.285,.50),(1,0,0),UPz,(0,-1,.02),R,ORNG,.035,det='haz',s1=.97); [m.rod((q*.50,-1.60,.52),(q*.62,-2.16,.46),.07,R,DARK,8) for q in(-1,1)]
    # turntable, cheeks, engine deck with furnace, exhausts
    m.vert([(1.06,.66,.66,.30),(1.12,.70,.70,.30),(1.20,.66,.66,.30),(1.24,.56,.56,.30)],R,DARK,n=14,p=2.,crease=30); m.vert([(1.105,.72,.72,.30),(1.165,.72,.72,.30)],R,ORNG,n=14,p=2.)
    for q in(-1,1):
        m.shell([[(q*o,.30+y*k,1.16+z*k) for y,z in((-.50,.0),(.50,.0),(.46,.26),(.24,.50),(-.10,.52),(-.36,.34))] for o,k in((.34,.96),(.38,1.),(.50,1.),(.55,.92))],R,HULL,(DARK,HULL),seam=(2,)); disc(m,(q*.54,.30,1.40),(q,0,0),.170,.06,R,ORNG,DARK,10); disc(m,(q*.595,.30,1.40),(q,0,0),.085,.025,R,STEEL,DARK,8)
        m.path([(q*.46,1.52,.95),(q*.56,1.62,1.15),(q*.58,1.66,1.86)],[.10,.105,.095],R,DARK,8); m.rod((q*.58,1.66,1.74),(q*.585,1.67,1.98),.125,R,STEEL,8,caps=(STEEL,GLOW))
    m.vert([(1.02,.36,.24,1.30),(1.08,.42,.30,1.30),(1.28,.42,.28,1.30),(1.36,.34,.21,1.30)],R,ACC,n=10,p=3.4,seam=(1,),caps=(None,ACC)); [m.box((0,1.12+.12*i,1.366),(.50,.045,.022),R,GLOW if i%2==0 else DARK,.0,low=False) for i in range(4)]
    for i in range(3):          # ready rack
        for q in(-1,1): x=q*(.60+.0*i); y=.98+.20*i; m.tube((x,y,1.06),(x,y,1.62),[(0,.075,.075),(.62,.075,.075),(.66,.070,.070),(.86,.045,.045),(1,.006,.006)],R,[STEEL,ORNG,ACC,ACC],8,2.,(0,-1,0),(DARK,None))
    [m.box((q*.60,1.18,1.20),(.20,.66,.045),R,DARK,.0) for q in(-1,1)]
    if not wreck:
        for b,(x,y) in WH.items():
            q=np.sign(x); disc(m,(x-q*.19,y,Zw),(q,0,0),WR,.40,b,STEEL,DARK,10,1.); disc(m,(x+q*.20,y,Zw),(q,0,0),WR*.62,.045,b,ORNG,DARK,6); [m.box((0,0,0),(.05,WR*1.75,.07),b,ORNG if a else DARK,.0,fr=(A3(x+q*.215,y,Zw),A3(1,0,0),A3(0,np.cos(a),np.sin(a)),A3(0,-np.sin(a),np.cos(a))),low=False) for a in(0,np.pi/3,-np.pi/3)]
    for b,z,n in((BOT,.050,12),(TOP,.865,12)): [m.box((q*.98,-1.27+i*PIT,z),(.46,.11,.055),W(b),STEEL,.0,low=False) for q in(-1,1) for i in range(n)]
def gun(m,b,o,d,cold=False,mb=None):
    u=nrm(np.cross(A3(1,0,0),d)); u=u if u[2]>0 else -u; fr=(0,-1,0) if abs(d[1])<.9 else (0,0,1); at=lambda t,x=0,v=0:o+d*t+A3(x,0,0)+u*v
    T=lambda t0,t1,prof,mt,n=10,cp=(None,None),x=0,v=0,**k:m.tube(at(t0,x,v),at(t1,x,v),prof,b,mt,n,k.pop('p',2.),tuple(u),cp,**k)
    T(-.62,.72,[(0,.17,.19),(.06,.25,.28),(.40,.27,.30),(.52,.22,.24),(.95,.21,.23),(1,.16,.17)],HULL,10,(DARK,DARK),p=3.0,seam=(1,3)); T(-.74,-.58,[(0,.13,.14),(1,.16,.17)],ORNG,8,(DARK,None)); T(.60,LEN,[(0,.155,.155),(.30,.145,.145),(.31,.120,.120),(1,.105,.105)],[STEEL,DARK,STEEL],10)
    T(LEN-.46,LEN,[(0,.13,.13),(.08,.185,.185),(.40,.185,.185),(.42,.14,.14),(.55,.14,.14),(.57,.185,.185),(.92,.185,.185),(1,.16,.16)],[DARK,DARK,DARK,GLOW if not cold else DARK,DARK,DARK,DARK],10,(None,DARK),crease=30); T(1.02,1.12,[(0,.165,.165),(1,.165,.165)],ORNG,10,(DARK,DARK))
    for q in(-1,1): T(-.10,1.35,[(0,.050,.050),(.06,.075,.075),(.55,.075,.075),(.60,.045,.045),(1,.045,.045)],[DARK,ACC,DARK,STEEL],8,(DARK,DARK),x=q*.115,v=.235); m.box((0,0,0),(.36,.10,.10),b,DARK,.0,fr=(at(.98,0,.17),A3(1,0,0),u,d)) if q>0 else 0; T(-.34,.10,[(0,.13,.13),(1,.13,.13)],DARK,8,x=q*.24)
    # shield: sloped wings left and right of the cradle
    for q in(-1,1):
        P_=[[at(.52+back,q*x,v) for x,back in((.20,.0),(.48,-.05),(.74,-.20))] for v in(-.30,-.10,.22,.52)]; m.sheet(P_,b,HULL,.05,away=at(-.4,0,0),rim=ORNG,back=True,mats=lambda k:TEAM if k[0]==1 else HULL,seam=(1,2))
    m._low([np.array([at(t,x,v) for x,v in((-.7,-.3),(.7,-.3),(.7,.5),(-.7,.5))]) for t in(.45,.55)],b)
def spades(m,wreck=False):
    b='root' if wreck else 'lever_1'
    for q in(-1,1):
        o=SPD+A3(q*.42,0,0); e=A3(q*.62,2.52,.12); m.rod(o+[-.10,0,0],o+[.10,0,0],.12,b,ORNG,8); m.tube(o,e,[(0,.08,.09),(.12,.11,.12),(.80,.085,.095),(1,.06,.07)],b,HULL,8,3.,(0,0,1),(DARK,DARK),seam=(1,)); m.rod(o+[0,.08,.16],o+(e-o)*.62+[0,0,.10],.040,b,STEEL,6)
        P_=[[(e[0]+x,e[1]+.05+.05*abs(x)*4+dy,z) for x in(-.27,0,.27)] for z,dy in((.40,.02),(.18,.0),(-.02,-.08))]; m.sheet(P_,b,STEEL,.05,away=(e[0],e[1]-1,.3),rim=DARK,back=True,mats=lambda k:ORNG if k[0]==1 else STEEL)
def shell_mesh(m,b='root'):
    m.tube((0,.42,0),(0,-.62,0),[(0,.10,.10),(.06,.15,.15),(.52,.15,.15),(.56,.158,.158),(.64,.158,.158),(.68,.145,.145),(.90,.07,.07),(1,.008,.008)],b,[DARK,STEEL,STEEL,ORNG,ACC,ACC,ACC],10,2.,(0,0,1),(GLOW,None))
    for a in range(4): t=np.pi/2*a+.78; d=A3(np.cos(t),0,np.sin(t)); m.prism([(.12,.44),(.27,.50),(.27,.30),(.13,.10)],-.012,.012,(np.zeros(3),d,A3(0,1.,0),np.cross(d,A3(0,1,0))),b,DARK,.0)
D=OUT+'/howitzer'; NAME='figure_realm_howitzer'
def clips(k,raw):
    ID=k.idx; piv=k.bind[:,3,:3].copy(); od=order_of(rd(EX+'dwarf_onager/figure_dwarf_onager_shoot.ska')); R=lambda ax,d:Ro.from_rotvec(np.radians(d)*np.asarray(ax,float)).as_matrix().T; sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1)); s2=2*np.pi
    UPX=1 if (A3(0,0,-1.)@R((1,0,0),10))[1]>0 else -1; ROLL=1 if (A3(0,-1.,0)@R((1,0,0),10))[2]>0 else -1
    def pose(el=0,wheel=0,rec=0,heat=1,hull=(0,0,0),pitch=0,roll=0,sp=0):
        """el: gun elevation against the bind pose, rec: barrel recoil, sp: spades folded up (degrees)"""
        L=[[piv[i]-(piv[k.par[i]] if k.par[i]>=0 else 0),np.eye(3)] for i in range(k.n)]; d=dirb(EL)[[0,2,1]]; L[0]=[piv[0]+np.array(hull,float),R((1,0,0),UPX*pitch)@R((0,0,1),roll)]
        for b in WH: L[ID[b]][1]=R((1,0,0),ROLL*wheel)
        a=ID['throwing_arm_1']; ra=R((1,0,0),UPX*el); L[a][0]=L[a][0]-(d@ra)*rec; L[a][1]=ra; L[ID['lever_1']][1]=R((1,0,0),-UPX*sp); return L
    def clip(name,f,dur,n,loop,step=0):
        ts=np.linspace(0,.9995 if loop else 1,n); PP=[f(t) for t in ts]; tr={}
        for i in range(k.n):
            p=np.array([np.r_[q[i][0],1] for q in PP]); r=np.array([Ro.from_matrix(q[i][1]).as_quat() for q in PP])
            for j in range(1,n):
                if r[j]@r[j-1]<0: r[j]*=-1
            for ty,v in((0,p),(1,r)): tr[(k.hash[i],ty)]=(np.zeros(1),v[:1]) if np.abs(v-v[0]).max()<1e-6 else (ts,v,np.gradient(v,ts,axis=0,edge_order=2))
        if step:                                                                                                                            # track links: sawtooth, lower run backwards, upper run forwards
            for b,s in((BOT,1),(TOP,-1)):
                i=ID[b]; e=.0012; base=piv[i]-piv[0]; T_,V_,D_=[],[],[]
                for q in range(step):
                    for x,o in((q/step,0),((q+1)/step-e,PIT*(1-e*step))): T_.append(x); V_.append(np.r_[base+[0,0,s*o],1]); D_.append([0,0,s*PIT*step,0])
                tr[(k.hash[i],0)]=(T_,V_,D_)
        assert set(od)==set(tr); f_=f'{D}/{NAME}_{name}.ska'; write_ska(f_,od,tr,dur,loop); a=Anim(rd(f_)); print(name,round(a.dur,2),a.rep,os.path.getsize(f_))
    E0=-9
    idle=lambda t:pose(el=E0+1.2*np.sin(s2*t),hull=(0,.004*np.sin(s2*13*t),0)); run=lambda t:pose(el=-30+1.2*np.sin(s2*4*t),wheel=360*t*2.3/(s2*WR)*1.0 if 0 else 360*t,hull=(0,.012*np.sin(s2*4*t),0),pitch=.7*np.sin(s2*4*t+1),roll=.5*np.sin(s2*2*t),sp=66)
    def aim(t): b=sm(t/.55); return pose(el=E0-E0*b+1.2*np.sin(np.pi*min(t/.55,1))*0,hull=(0,-.02*b,0),pitch=.8*b)
    def shoot(t): s=t*1.0417; r=np.exp(-s/.13)*np.cos(s*8); return pose(el=E0*sm((s-.45)/.5)+2.5*r,rec=.34*np.exp(-s/.17),pitch=3.2*r,hull=(0,.02*r,.14*np.exp(-s/.18)))
    clip('idle',idle,4.0,65,1); clip('run',run,2.0,49,1,10); clip('aim',aim,2.4583,33,0); clip('shoot',shoot,1.0417,33,0); [clip(f'hit{i}',lambda t,q=q:pose(el=E0,roll=q*3*np.sin(np.pi*t),pitch=1.5*np.sin(np.pi*t)),.4167,7,0) for i,q in((1,1),(2,-1))]
if __name__=='__main__':
    os.makedirs(D,exist_ok=True); raw=cskel(); sk=use(raw); colours(); tex.BK.update(dict(ao=.35,bev=.014,ns=7)); c=MP(); hull(c); gun(c,'throwing_arm_1',BAR,dirb(EL)); spades(c); a=BAR+dirb(EL)*LEN; c.rod(a-dirb(EL)*.02,a+dirb(EL)*.012,.085,'throwing_arm_attatchment_stone',GLOW,8,low=False)
    figs(D,NAME,c,None,sk,raw,1024); clips(sk,raw)
    if '--all' in sys.argv:
        w=MP(); hull(w,True); w.V=[v@np.array([[1,0,0],[0,.985,.17],[0,-.17,.985]])+A3(0,.1,-.10) for v in w.V]; gun(w,'root',A3(1.30,.35,.40),nrm([.42,-1,.03]),True); w.V=[A3(v[0],v[1],max(v[2],.0)) for v in w.V]; [w.shell([[(x+q[0]*k_,y+q[1]*k_,z) for q in oval(r,r,8,2.4)] for z,k_ in((0,1),(.12,.8),(.2,.3))],'root',DARK,(None,HULL),crease=20) for x,y,r in((-1.6,-.9,.26),(-1.5,1.1,.20),(.4,-2.5,.24),(2.0,1.4,.18))]
        old=X+'weapon_human_scout_crossbow.drs'; import makeunit as MU; ws=MU.write_static; MU.write_static=lambda t_,*a_:ws(EX+'dwarf_onager/figure_dwarf_onager_die.drs',*a_); tex.PAL[HULL]=((58,54,52),24); tex.PAL[TEAM]=((90,86,86),20); tex.PAL[STEEL]=((74,70,68),30); MU.static(D,NAME+'_die',NAME+'_die',w,1024 if not os.environ.get('DRAFT') else 256); MU.write_static=ws; colours()
        g_=MP(); shell_mesh(g_); static(D,'ME_RealmHowitzer_Shell','TX_RealmHowitzer_Shell',g_,128)
