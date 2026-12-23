"""Realm Titan (unit 80) = Living Star: plates of black armour around a small sun, spinning halo, three planets (crystal, magma, metal) in orbit, two star blades."""
from titan_concepts import *; from magma import fig_drrs,stat,lowseg,dds_tools; import titan_concepts as TC
UD=OUT+'/titan'; UT='texture_realm_livingstar'; os.makedirs(UD,exist_ok=True); HALO='special_1_l'; PLAN=('special_1_r','cloth_rear_1_l','cloth_rear_1_r'); HC=A3(0,.55,3.75); OC=A3(0,0,3.45); OR=2.25; PR=(.27,.30,.25)
GR=[['pelvis','spine_3','spine_5','head',HALO,*PLAN],[b+s for _,s in SD for b in('upper_arm','lower_arm','wrist')],[b+s for _,s in SD for b in('hip','knee','ankle')]+[f'{p}_{i}{s}' for _,s in SD for p in('cloth_front','cloth_side') for i in(1,2,3)],[f'{w}_{b}{s}' for w in('up_wing','low_wing') for _,s in SD for b in('arm','elbow','wrist','index_1','index_2','middle_1')]]
def atlas_star():
    """RUNE tile becomes four small tiles: crystal, magma / metal, ring"""
    c,e=[x.copy() for x in DK._A['S']]; T=T2; h=T//2; oy,ox=(RUNE//4)*T,(RUNE%4)*T; q,x_=DK._A['Q'],DK.at('X'); g=lambda A,k:np.asarray(Image.fromarray(A[0][(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]).resize((h,h),Image.BOX)).astype(float); ge=lambda A,k:np.asarray(Image.fromarray(A[1][(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]).resize((h,h),Image.BOX))
    H=DK._A['H']; m=g(H,BODY); y=np.mgrid[0:h,0:h][0]/h; m[(np.abs(y-.5)<.05)]=(110,220,255); me=np.zeros((h,h,3)); me[np.abs(y-.5)<.05]=(110,220,255)
    for (i,j),im,em in(((0,0),g(q,BODY)*1.1,g(q,BODY)*.35),((0,1),g(x_,CRACK),ge(x_,CRACK)),((1,0),m,me),((1,1),g(DK._A['S'],TRIM),np.zeros((h,h,3)))):
        s=(slice(oy+i*h,oy+(i+1)*h),slice(ox+j*h,ox+(j+1)*h)); c[s]=np.dstack([np.clip(im,0,255),np.zeros((h,h))]).astype('u1'); e[s]=np.dstack([np.clip(em,0,255),np.full((h,h),255)]).astype('u1')
    return np.ascontiguousarray(c),np.ascontiguousarray(e)
def rich(A):
    """engraved armour: graphite with golden inlays, hammered gold with bands, dark ring mail, player colour with a sun"""
    c,e=[x.copy() for x in A]; T=T2; r=np.random.default_rng(17); y,x=np.mgrid[0:T,0:T]/T; cell=lambda k:(slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)); n=lambda a:sum(noise(r,T,f)*v for f,v in a)[...,None]
    def art(fn,base):
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,T,T); g=cairo.Context(s); g.scale(T,T); fn(g); b=np.frombuffer(s.get_data(),'u1').reshape(T,T,4).astype(float); al=b[...,3:]/255; return base*(1-al)+b[...,[2,1,0]]
    def body(g):
        for i in range(4):
            for j in range(4):
                a,b=i/4,j/4; k=r.uniform(-.05,.05); g.rectangle(a+.006,b+.006,.238,.238); g.set_source_rgba(1 if k>0 else 0,1 if k>0 else 0,1 if k>0 else 0,abs(k)); g.fill(); g.rectangle(a+.006,b+.006,.238,.238); g.set_source_rgba(.10,.09,.13,.75); g.set_line_width(.006); g.stroke(); g.rectangle(a+.022,b+.022,.206,.206); g.set_source_rgba(.62,.47,.24,.7); g.set_line_width(.004); g.stroke()
                g.set_line_width(.007); t=(i+2*j)%4
                if t==0: [(g.arc(a+.125,b+.125,.030,0,6.29),g.stroke()),*[(g.move_to(a+.125+np.cos(q)*.042,b+.125+np.sin(q)*.042),g.line_to(a+.125+np.cos(q)*.075,b+.125+np.sin(q)*.075),g.stroke()) for q in np.arange(8)*np.pi/4]]
                if t==1: [(g.move_to(a+.05,b+.07+z),g.line_to(a+.125,b+.11+z),g.line_to(a+.20,b+.07+z),g.stroke()) for z in(0,.045,.09)]
                if t==2: [(g.arc(a+.04,b+.21,R,-np.pi/2,0),g.stroke()) for R in(.06,.10,.14)]
                g.set_source_rgba(.80,.62,.30,1); [(g.arc(a+u,b+v,.008,0,6.29),g.fill()) for u in(.035,.215) for v in(.035,.215)]
    def gold(g):
        for i in range(8): b=i/8; g.set_source_rgba(.30,.17,.04,.75); g.set_line_width(.007); g.move_to(0,b+.01); g.line_to(1,b+.01); g.stroke(); g.set_source_rgba(1,.93,.66,.65); g.set_line_width(.005); g.move_to(0,b+.02); g.line_to(1,b+.02); g.stroke(); g.set_source_rgba(.34,.20,.05,.55); g.set_line_width(.006); [(g.move_to(k/12+.01,b+.105),g.line_to(k/12+.042,b+.045),g.line_to(k/12+.074,b+.105),g.stroke()) for k in range(12) if i%2]
    def mail(g):
        g.set_line_width(.006)
        for j in range(26):
            for i in range(27): u,v=(i+.5*(j%2))/26,j/26; g.arc(u,v,.021,0,np.pi); g.set_source_rgba(.46,.44,.52,.9); g.stroke()
    def team(g):
        g.set_source_rgba(1,1,1,.55); g.set_line_width(.022); g.rectangle(.05,.04,.90,.92); g.stroke(); g.arc(.5,.42,.13,0,6.29); g.set_source_rgba(1,1,1,.60); g.fill(); [(g.move_to(.5+np.cos(q-.10)*.16,.42+np.sin(q-.10)*.16),g.line_to(.5+np.cos(q)*(.30 if k%2 else .23),.42+np.sin(q)*(.30 if k%2 else .23)),g.line_to(.5+np.cos(q+.10)*.16,.42+np.sin(q+.10)*.16),g.fill()) for k,q in enumerate(np.arange(16)*np.pi/8)]
    for k,base,fn in((BODY,np.ones((T,T,3))*np.array((92,88,106.))+n(((7,26),(30,18),(90,14))),body),(TRIM,np.ones((T,T,3))*np.array((206,150,58.))+n(((6,40),(26,34),(80,26))),gold),(DARK,np.ones((T,T,3))*np.array((40,38,46.))+n(((9,14),(60,10))),mail),(TEAM,c[cell(TEAM)][...,:3].astype(float),team)): c[cell(k)]=np.dstack([np.clip(art(fn,base),0,255),np.zeros((T,T))]).astype('u1'); e[cell(k)]=0
    return np.ascontiguousarray(c),np.ascontiguousarray(e)
DK._A['S']=rich(atlas_star())
def textures():
    col,em=DK._A['S']; T=T2; c=col[...,:3].astype(float); sp=np.zeros((2*T,4*T,4)); sp[...,3]=255
    for k,v in {BODY:52,DARK:22,TEAM:30,TRIM:70,GLOW:10,CRACK:46,RUNE:40,ALT:8}.items(): sp[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]=v
    y,x=(TEAM//4)*T,(TEAM%4)*T; t=c[y:y+T,x:x+T].mean(2); u=c.copy(); u[y:y+T,x:x+T]=np.clip(t/np.percentile(t,60)*214,0,255)[...,None]; sp[y:y+T,x:x+T,3]=0; f=lambda a,s:Image.fromarray(np.clip(a,0,255).astype('u1')).resize(s,Image.BOX)
    dds_tools.write_dds(f(u,(2048,1024)),f'{UD}/{UT}_col.dds','DXT1'); dds_tools.write_dds(f(sp,(1024,512)),f'{UD}/{UT}_spec.dds','DXT3')
def ball(m,c,r,sub,n=9,k=5):
    P=lambda i,j:c+r*A3(np.cos(2*np.pi*i/n)*np.sin(np.pi*j/k),np.sin(2*np.pi*i/n)*np.sin(np.pi*j/k),np.cos(np.pi*j/k)); U=lambda i,j:((sub[1]+.04+.92*i/n)/2,(sub[0]+.04+.92*j/k)/2)
    for j in range(k):
        for i in range(n): Q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; Q=[Q[0],Q[2],Q[3]] if j==0 else Q[:3] if j==k-1 else Q; m.face([P(*a) for a in Q],[U(*a) for a in Q],RUNE,c,m.b)
def pface(m,P,sub,c): m.face(P,[((sub[1]+a)/2,(sub[0]+b)/2) for a,b in((.06,.06),(.94,.06),(.94,.94),(.06,.94))[:len(P)]],RUNE,c,m.b)
def pc(i): a=2*np.pi*i/3; return OC+A3(np.sin(a)*OR,-np.cos(a)*OR,0)
def feather(m,p,an,L,i,q,w=.46,y=0.,full=True,mat=None):
    """broad flat feather. full = with golden edge and a glowing quill"""
    a=np.radians(an); d=A3(np.cos(a),0,np.sin(a)); u=A3(-d[2],0,d[0])*q; o=p+d*.10+A3(0,.02*(i-2)+y,0); fr=(o,d,u,A3(0,-1,0))
    def sheet(P,t,mt): P=[o+d*x+u*z for x,z in P]; c=sum(P)/len(P); [m.f([p+A3(0,e*t,0) for p in P],mt,c) for e in(-1,1)]                # front and back only, no side walls
    W=[(0,-w*.30),(L*.25,-w*.5),(L*.72,-w*.46),(L,0),(L*.74,w*.44),(L*.2,w*.5),(0,w*.3)]
    if not full: return sheet(W,.03,mat if mat is not None else BODY)
    m.prism(W,-.04,.04,fr,BODY,.86); m.prism([(L*.04,w*.50),(L*.74,w*.46),(L*1.04,0),(L*.76,w*.28),(L*.08,w*.34)],-.06,.06,fr,TRIM,.9); sheet([(-.12,-.045),(L*.66,-.03),(L*.82,0),(L*.66,.03),(-.12,.045)],.062,GLOW)
def ringband(m,a,b,r,mt,n=10,fl=1.,k=1.): m.loft(a,b,[(0,r*k),(.5,r*1.06),(1,r)],mt,n,fl)
def plate(m,P,y0,y1,mt,back=False,s=.9): m.prism(P,y0,y1,(A3(0,0,0),A3(-1,0,0),UP,A3(0,1,0)) if back else FYz(0,0,0),mt,s)
def star_():
    """closed suit of armour with a sun in the chest. No gaps: dark undersuit volumes everywhere, armour shells around them"""
    m=N_(); L_=m.loft; m.shard=lambda a,b,r,mt,bone,n=4,fl=1.: m.bip(a,b,r,mt,bone,n,.36,fl,low=False)
    # ---- hips and belly
    m.b='pelvis'; L_((0,.01,2.36),(0,.01,2.86),[(0,.22),(.45,.43),(1,.38)],DARK,10,.78); ringband(m,(0,.01,2.66),(0,.01,2.84),.45,TRIM,12,.80)
    for y,s in((-1,1),(1,-1)): m.loft((0,y*.32,2.75),(0,y*.46,2.75),[(0,.20),(.7,.20),(1,.15)],TRIM,10,hint=(0,0,1),caps=(None,ALT))
    for q in(-1,1): plate(m,[(q*.10,2.70),(q*.44,2.66),(q*.50,2.10),(q*.30,1.82),(q*.12,2.02)],.30,.38,BODY,True); plate(m,[(q*.16,2.60),(q*.40,2.57),(q*.43,2.16),(q*.30,1.98),(q*.18,2.10)],.37,.42,TEAM,True)
    m.b='spine_3'; L_((0,0,2.80),(0,0,3.30),[(0,.33),(.5,.36),(1,.46)],DARK,10,.72)
    for i in range(3): z=2.88+.13*i; w=.25+.045*i; plate(m,[(-w,z+.02),(0,z-.05),(w,z+.02),(w*1.05,z+.12),(0,z+.06),(-w*1.05,z+.12)],.20,.31+.03*i,TRIM if i==1 else BODY,False,.92); m.box((0,.27+.03*i,z+.04),(.20,.12,.10),TRIM if i==1 else BODY,None,.85)
    # ---- chest with the sun
    m.b='spine_5'; L_((0,.01,3.12),(0,.02,4.04),[(0,.40),(.22,.58),(.58,.68),(.84,.60),(1,.30)],BODY,12,.70); ringband(m,(0,.01,3.16),(0,.01,3.27),.51,TRIM,12,.71)
    L_((0,-.34,3.60),(0,-.56,3.60),[(0,.42),(.7,.40),(1,.33)],TRIM,14,hint=(0,0,1),caps=(None,DARK)); L_((0,-.52,3.60),(0,-.76,3.60),[(0,.31),(.35,.28),(.75,.17),(1,.04)],ALT,10,hint=(0,0,1))
    for i in range(12):
        a=2*np.pi*i/12; r0,r1=.38,.62 if i%2==0 else .52; m.shard((np.sin(a)*r0,-.47,3.60+np.cos(a)*r0),(np.sin(a)*r1,-.42,3.60+np.cos(a)*r1),.055,TRIM if i%2==0 else GLOW,'spine_5',4)
    for q in(-1,1):
        plate(m,[(q*.30,3.98),(q*.62,3.90),(q*.70,3.62),(q*.56,3.40),(q*.46,3.62),(q*.40,3.82)],.30,.48,BODY,False,.86); plate(m,[(q*.36,3.95),(q*.60,3.87),(q*.63,3.76),(q*.44,3.80)],.42,.52,TEAM,False,.9); [m.prism([(-.16,z),(.16,z-.05),(.16,z+.0),(-.16,z+.05)],q*.52,q*(.63-.02*k),FX(),GLOW) for k,z in enumerate((3.58,3.46,3.34))]
        plate(m,[(q*.06,3.96),(q*.52,3.88),(q*.58,3.48),(q*.30,3.22),(q*.06,3.30)],.36,.50,BODY,True,.88); m.loft((q*.24,.36,3.78),(q*.42,.72,3.98),[(0,.20),(1,.15)],DARK,8); m.loft((q*.28,.34,3.46),(q*.52,.60,3.50),[(0,.18),(1,.14)],DARK,8); m.rock((q*.42,.72,3.98),(.19,.19,.19),TRIM,31,0); m.rock((q*.52,.60,3.50),(.17,.17,.17),TRIM,32,0)
    plate(m,[(-.17,3.44),(.17,3.44),(.22,3.78),(0,3.94),(-.22,3.78)],.46,.56,TEAM,True)
    L_((0,.02,3.92),(0,.04,4.24),[(0,.36),(.4,.38),(1,.50)],TRIM,10,.84,caps=(None,DARK)); L_((0,.02,3.90),(0,.03,4.06),[(0,.46),(1,.42)],BODY,10,.82)
    # ---- helmet and crown
    m.b='head'; c=.02; L_((0,.02,3.98),(0,.02,4.30),[(0,.19),(1,.17)],DARK,8); L_((0,c,4.20),(0,c+.02,4.84),[(0,.17),(.18,.25),(.55,.285),(.84,.20),(1,.05)],BODY,10,1.12); plate(m,[(-.18,4.56),(.18,4.56),(.16,4.36),(.07,4.20),(-.07,4.20),(-.16,4.36)],.18,.33,TRIM,False,.80); plate(m,[(-.25,4.58),(-.03,4.50),(.03,4.50),(.25,4.58),(.17,4.76),(-.17,4.76)],.16,.34,BODY,False,.86)
    for q in(-1,1): plate(m,[(q*.035,4.44),(q*.155,4.51),(q*.150,4.45),(q*.035,4.395)],.26,.345,GLOW,False,.95); m.prism([(-.22,4.24),(.10,4.30),(.12,4.62),(-.16,4.56)],q*.20,q*.30,FX(),TRIM,.85); [plate(m,[(q*x,4.24),(q*(x+.035),4.25),(q*(x+.035),4.33),(q*x,4.33)],.27,.315,DARK) for x in(.02,.075)]
    ringband(m,(0,c,4.62),(0,c+.01,4.71),.285,TRIM,10,1.12)
    for i,a in enumerate((-1.35,-.90,-.45,0,.45,.90,1.35)): k=(.72,.62,.80,1.08,.80,.62,.72)[i]; o=A3(np.sin(a)*.27,-.18*np.cos(a),4.68); m.shard(o,o+A3(np.sin(a)*k*.42,.10,k*.50),.065 if i!=3 else .085,GLOW if i==3 else TRIM,'head',4)
    # ---- arms
    for q,s in SD:
        u,e,w,p=[m.P(n+s) for n in('upper_arm','lower_arm','wrist','palm')]; m.b='upper_arm'+s; d=n_(e-u); L_(u-d*.10,e,[(0,.22),(.5,.225),(1,.17)],DARK,8); ax=n_(A3(q*.80,0,.62)); o=u+A3(q*.12,0,.13)
        L_(o-ax*.20,o+ax*.36,[(0,.46),(.30,.49),(.66,.38),(1,.14)],BODY,10); L_(o-ax*.25,o-ax*.12,[(0,.52),(.5,.54),(1,.50)],TRIM,10,caps=(DARK,None)); L_(o+ax*.17,o+ax*.45,[(0,.40),(.5,.32),(1,.12)],TEAM,10); m.shard(o+ax*.36,o+ax*.80+UP*.10,.12,TRIM,m.b,5)
        for y in(-.36,.36): r=o+A3(0,y,0)-ax*.05; m.shard(r,r+ax*.34+A3(0,y*.75,.12),.09,TRIM,m.b,4)
        L_(u+d*.24,u+d*.50,[(0,.33),(.8,.29),(1,.26)],BODY,9,caps=(DARK,DARK)); L_(u+d*.47,u+d*.54,[(0,.29),(1,.29)],TRIM,9)
        m.b='lower_arm'+s; f=n_(w-e); m.rock(e,(.21,.21,.21),TRIM,7,0); m.shard(e+A3(0,.10,0),e+A3(q*.10,.46,.10),.09,TRIM,m.b,4); L_(e+f*.06,w,[(0,.18),(.22,.285),(.75,.25),(1,.19)],BODY,9); [L_(e+f*t,e+f*(t+.07),[(0,r),(1,r)],TRIM,9) for t,r in((.10,.29),(.52,.27))]; sd=n_(np.cross(f,A3(0,1,0)))*(-1 if n_(np.cross(f,A3(0,1,0)))[0]*q<0 else 1); m.prism([(-.045,.12),(.045,.12),(.045,.50),(-.045,.50)],.22,.31,(e,A3(0,1,0),f,sd),GLOW)
        for y in(-.13,.13): m.prism([(.02,.0),(.52,.0),(.34,.12),(-.26,.30)],y-.025,y+.025,(e+sd*.22+f*.05,f,sd,np.cross(f,sd)),TRIM,.8)
        h=n_(p-w); fr=(p,n_(np.cross(h,A3(0,-1,0))),A3(0,-1,0),h); m.b='wrist'+s; m.box((0,0,-.06),(.30,.36,.34),DARK,fr); [m.box((x,0,-.10),(.07,.38,.26),TRIM if x*q>0 else BODY,fr,.85) for x in(-.18,.18)]; [m.box((0,y,.12),(.25,.15,.16),BODY,fr,.75) for y in(-.09,.09)]
    # ---- legs
        h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]; d=n_(k-h); m.b='hip'+s; o=A3(q*.06,0,0); L_(h+o+UP*.05,k,[(0,.29),(.3,.36),(.75,.29),(1,.22)],BODY,9,1.05); [L_(h+o*(1-t)+d*(t*1.15),h+o*(1-t)+d*(t*1.15+.08),[(0,r),(1,r)],TRIM,9,1.05) for t,r in((.30,.37),(.72,.31))]; m.prism([(-.05,-.78),(.05,-.78),(.06,-.42),(-.06,-.42)],.28,.41,(h+o,A3(0,-q,0),n_(h-k),A3(q,0,0)),GLOW); m.prism([(-.20,-.10),(.20,-.10),(.26,.42),(-.26,.42)],.27,.36,(h+o-UP*.42,A3(0,-q,0),UP,n_((q,0,.12))),TEAM,.85)
        m.b='knee'+s; m.rock(k+A3(0,-.04,0),(.23,.25,.24),TRIM,9,0); m.shard(k+A3(0,-.22,-.04),k+A3(q*.03,-.40,.40),.11,TRIM,m.b,4); g=n_(a-k); L_(k+g*.05,a+UP*.02,[(0,.22),(.28,.36),(.75,.27),(1,.27)],BODY,9,1.08); [L_(k+g*t,k+g*(t+.08),[(0,r),(1,r)],TRIM,9,1.08) for t,r in((.24,.375),(1.0,.29))]; m.prism([(-.075,-.98),(.075,-.98),(.12,-.30),(0,-.12),(-.12,-.30)],.29,.43,(k,A3(1,0,0),UP,A3(0,-1,0)),TRIM,.7); [m.prism([(-.05,-.80),(.05,-.80),(.05,-.45),(-.05,-.45)],.28,.375,(k,A3(0,-x,0),UP,A3(x,0,0)),GLOW) for x in(-1,1)]
        m.b='ankle'+s; x=A3(a[0],0,0); fr=(x,A3(0,1,0),UP,A3(1,0,0)); m.prism([(.44,0),(.42,.26),(.20,.50),(-.16,.46),(-.46,.24),(-.54,.0)],-.23,.23,fr,BODY,1.); m.prism([(-.40,.0),(-.38,.30),(-.56,.20),(-.68,.06),(-.68,0)],-.245,.245,fr,TRIM); m.prism([(.38,0),(.38,.30),(.54,.16),(.54,0)],-.17,.17,fr,TRIM); m.prism([(-.36,.02),(-.36,.09),(.36,.09),(.36,.02)],-.25,.25,fr,GLOW)
    tabard(m,TEAM,TRIM,rear=False)
    # ---- wings: armoured arms, five long feathers, filling feathers behind and short ones in front
    for w,s,q in ALLW:
        P=[m.P(f'{w}_{n}{s}') for n in('arm','elbow','wrist','index_1','index_2')]
        for i,n in enumerate(('arm','elbow','wrist','index_1')): m.b=f'{w}_{n}{s}'; m.loft(P[i],P[i+1],[(0,.17-.02*i),(.3,.19-.025*i),(1,.13-.02*i)],BODY if i%2 else DARK,7); m.rock(P[i+1],(.17-.02*i,)*3,TRIM,40+i,0)
        A=((86,1.6),(66,1.85),(45,1.9),(24,1.7),(4,1.4)) if w=='up_wing' else ((20,1.6),(0,1.75),(-20,1.75),(-42,1.55),(-64,1.3)); bs=('index_2','index_1','index_1','middle_1','elbow'); f=lambda an:an if q>0 else 180-an
        for i,((an,L),b) in enumerate(zip(A,bs)):
            m.b=f'{w}_{b}{s}'; o=m.P(m.b); feather(m,o,f(an),L,i,q); feather(m,o,f(an-3),L*.52,i,q,.44,-.10,False,TRIM if i%2 else TEAM)
            if i<4: m.b=f'{w}_{bs[i+1]}{s}'; feather(m,m.P(m.b),f((an+A[i+1][0])/2),(L+A[i+1][1])/2*.88,i,q,.46,.09,False,CRACK)
        m.b=f'{w}_wrist{s}'; o=m.P(m.b); [feather(m,o,f(A[2][0]+x),.95,2,q,.42,-.05,False,BODY) for x in(-26,8)]
    # ---- halo: closed double ring with rays
    m.b=HALO; n=18; R=1.10
    for i in range(n):
        a,a2=2*np.pi*i/n,2*np.pi*(i+1)/n; g=lambda t,r:(np.sin(t)*r,np.cos(t)*r); fr=(HC,A3(1,0,0),UP,A3(0,-1,0)); m.prism([g(a,R-.07),g(a2,R-.07),g(a2,R+.05),g(a,R+.05)],-.05,.05,fr,TRIM,.99); m.prism([g(a,R-.19),g(a2,R-.19),g(a2,R-.13),g(a,R-.13)],-.02,.02,fr,GLOW)
        if True: k=.58 if i%3==0 else .30; m.shard(HC+A3(np.sin(a)*(R-.04),0,np.cos(a)*(R-.04)),HC+A3(np.sin(a)*(R+k),0,np.cos(a)*(R+k)),.11 if i%3==0 else .08,GLOW if i%3==1 else TRIM,HALO,4,fl=.7)
    for i,b in enumerate(PLAN):
        m.b=b; c=pc(i); r=PR[i]
        if i==0:
            ball(m,c,r*.86,(0,0),8,4)
            for k,(x,y,z) in enumerate(((0,0,1),(.9,.2,.3),(-.8,.4,.4),(.2,-.9,.3),(-.3,-.5,-.8),(.5,.6,-.6),(-.2,.9,.1))): d=n_((x,y,z)); s=n_(np.cross(d,A3(.3,.5,.8))); t=np.cross(d,s); o=c+d*r*.7; [pface(m,[o+(s*np.cos(g)+t*np.sin(g))*r*.30,o+(s*np.cos(g+2.09)+t*np.sin(g+2.09))*r*.30,o+d*r*(.95 if k else 1.25)],(0,0),o) for g in(0,2.09,4.19)]
        if i==1: ball(m,c,r,(0,1),9,5)
        if i==2:
            ball(m,c,r,(1,0),9,5); X=n_((1,0,.35)); Y=A3(0,1,0); ang=[2*np.pi*k/12 for k in range(12)]
            for a,a2 in zip(ang,ang[1:]+ang[:1]): Q=[c+(X*np.cos(g)+Y*np.sin(g))*rr for g,rr in((a,r*1.35),(a2,r*1.35),(a2,r*1.95),(a,r*1.95))]; [pface(m,Q,(1,1),c+n_(np.cross(X,Y))*z) for z in(-1,1)]
    lowseg(m,(0,0,2.5),(0,0,4.6),.62,'spine_5')
    for q,s in SD: lowseg(m,'hip'+s,'knee'+s,.26,'hip'+s); lowseg(m,'knee'+s,'ankle'+s,.26,'knee'+s); lowseg(m,'upper_arm'+s,'lower_arm'+s,.22,'upper_arm'+s); lowseg(m,'lower_arm'+s,'wrist'+s,.22,'lower_arm'+s); [lowseg(m,f'{w}_elbow{s}',f'{w}_index_2{s}',.3,f'{w}_index_1{s}') for w in('up_wing','low_wing')]
    return m
def blade_():
    m=sword(3.7,.25,(DARK,TRIM),BODY,GLOW,ALT,.50); z=FZ(); [m.prism([(q*.30,-.30),(q*.62,-.52),(q*.70,-.86),(q*.50,-.60),(q*.26,-.46)],-.05,.05,z,GLOW,.8) for q in(-1,1)]; m.rock((0,-.26,0),(.13,.13,.15),ALT,2,.05); return m
def skel_():
    raw=bytearray(fig_chunks(TD+'figure_human_titan.drs')['skel']); k=Skel(bytes(raw))
    for b,p in((HALO,HC),*((b,OC) for b in PLAN)):
        for j,v in enumerate(((1,0,0),(0,1,0),(0,0,1),(-p[0],-p[2],-p[1]))): struct.pack_into('<3f',raw,12+64*k.idx[b]+16*j,*v)
    return bytes(raw)
if __name__=='__main__':
    raw=skel_(); textures(); m=star_(); fig_drrs(m,Skel(raw),UD+'/figure_realm_livingstar.drs',GR,raw,UT); stat(blade_(),UD+'/weapon_realm_starblade.drs',UT+'_col',UT+'_spec')
