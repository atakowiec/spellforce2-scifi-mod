"""Craftsman concepts: 1 builder bot, 2 engineer in an exosuit, 3 hover drone. Posed on the original worker skeleton and clips."""
from dwarf_kit import *; import dwarf_kit as DK
WD=os.path.join(HERE,'..','..','extracted')+'/worker/'; WOOD,HAZ,HOT=CRACK,RUNE,ALT; SD=((1,'_l'),(-1,'_r')); T2=DK.T
MI=[(0,(20,120,150)),(.45,(60,226,214)),(1,(226,255,248))]
PAL['W']=dict(body=(222,160,34),dark=(40,41,46),trim=(150,156,164),glow=MI,crack=(92,62,40),cg=(60,226,214),rune=(40,40,42),alt=(0,0,0)); PAL['E']=dict(PAL['W'])
def mk(st):
    c,e=[x.copy() for x in atlas('W')]; T=T2; put=lambda k,x,g:(c.__setitem__((slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)),np.dstack([np.clip(x,0,255),np.full((T,T),255*g)]).astype('u1')),e.__setitem__((slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)),np.dstack([np.clip(x,0,255)*g,np.full((T,T),255*g)]).astype('u1')))
    r=np.random.default_rng(3); y,x=np.mgrid[0:T,0:T]; n=noise(r,T,6)*26+noise(r,T,60)*22
    s=(((x+y)//(T//6))%2)[...,None]; put(HAZ,np.where(s,np.array([226,164,30.]),np.array([34,34,38.]))+n[...,None],0)
    V=y/(T-1.); put(HOT,np.dstack([np.interp(V,[0,.5,1],a) for a in((255,255,255),(84,140,214),(4,22,120))]),1)
    if st=='W': b=noise(r,T,40)*60+np.sin(x/T*2*np.pi*11+noise(r,T,9)*9)*22; put(WOOD,np.array([104,70,46.])+b[...,None]*np.array([1,.8,.6]),0)
    else: put(WOOD,np.array([204,146,112.])+n[...,None]*.4,0)
    return np.ascontiguousarray(c),np.ascontiguousarray(e)
for q in'WE': DK._A[q]=mk(q)
_k=Skel(fig_chunks(WD+'figure_human_worker.drs')['skel']); SKW=(_k,{n:_k.bind[i][3,[0,2,1]] for n,i in _k.idx.items()}); WA=lambda n:Anim(rd(f'{WD}figure_human_worker_{n}.ska'))
FR=lambda c:(A3(*c),A3(1,0,0),UP,A3(0,-1,0))
def hand(m,s,q):
    w,p=m.P('wrist'+s),m.P('palm'+s); d=n_(p-w); m.b='wrist'+s; f=(p,n_(np.cross(d,A3(0,-1,0))),A3(0,-1,0),d); m.box((0,0,-.03),(.15,.17,.13),DARK,f); [m.box((a*.055,b,.08),(.035,.05,.12),TRIM,f) for a in(-1,1) for b in(-.05,.05)]
def helmet(m,c,R,brim=True):
    c=A3(*c); m.loft(c,c+UP*R*.95,[(0,R),(.45,R*.88),(.8,R*.55),(1,R*.2)],BODY,9,1.08); m.prism([(-.035,-R*1.1),(.035,-R*1.1),(.035,R*1.05),(-.035,R*1.05)],R*.60,R*1.05,(c,A3(1,0,0),A3(0,1,0),UP),TRIM,.75)
    if brim: m.loft(c-UP*.025,c+UP*.02,[(0,R*1.16),(1,R*1.10)],BODY,9,1.12); m.prism([(-R*.85,0),(R*.85,0),(R*.55,R*.42),(-R*.55,R*.42)],-.02,.02,(c+A3(0,-R*1.02,0),A3(1,0,0),A3(0,-1,0),UP),BODY)
def eye(m,c,R,d=(0,-1,0)): c,d=A3(*c),A3(*d); m.loft(c,c+d*.09,[(0,R*1.12),(1,R*1.25)],TRIM,10,hint=(0,0,1)); m.loft(c+d*.05,c+d*.10,[(0,R),(1,R)],DARK,10,hint=(0,0,1)); m.loft(c+d*.09,c+d*.125,[(0,R*.80),(1,R*.62)],GLOW,8,hint=(0,0,1))
def bot():
    m=K(SKW[1],.8)
    m.b='pelvis'; m.box((0,.01,1.08),(.46,.36,.20),DARK); m.loft((0,.01,1.12),(0,.01,1.20),[(0,.31),(1,.31)],HAZ,8,.82); m.prism([(-.13,1.12),(.13,1.12),(.10,.80),(-.10,.80)],.26,.30,FY(),TRIM)
    m.b='spine_5'; m.loft((0,.02,1.18),(0,.02,1.74),[(0,.29),(.25,.37),(.75,.41),(1,.27)],BODY,8,.86); m.prism([(-.20,1.22),(.20,1.22),(.24,1.56),(.14,1.66),(-.14,1.66),(-.24,1.56)],.30,.385,FY(),TRIM,.92); m.prism([(-.15,1.25),(.15,1.25),(.15,1.36),(-.15,1.36)],.38,.40,FY(),HAZ); m.loft((0,-.37,1.50),(0,-.42,1.50),[(0,.10),(1,.09)],DARK,8,hint=(0,0,1)); m.loft((0,-.41,1.50),(0,-.43,1.50),[(0,.07),(1,.06)],HOT,8,hint=(0,0,1))
    m.box((0,.44,1.46),(.56,.28,.46),DARK); m.box((0,.59,1.46),(.46,.05,.36),TEAM); m.box((0,.44,1.71),(.60,.32,.05),TRIM); [m.loft((q*.34,.44,1.26),(q*.34,.44,1.76),[(0,.085),(1,.085)],TRIM,7) for q in(-1,1)]; [m.loft((q*.34,.44,1.40),(q*.34,.44,1.62),[(0,.090),(1,.090)],HOT if q<0 else GLOW,7) for q in(-1,1)]
    m.cyl((.20,.44,1.72),(.20,.46,2.20),.016,DARK,None,4); m.loft((.20,.46,2.18),(.20,.46,2.28),[(0,.05),(1,.03)],HOT,6)
    m.b='head'; m.loft((0,.02,1.70),(0,.02,1.84),[(0,.12),(1,.13)],DARK,7); m.loft((0,.02,1.80),(0,.02,2.02),[(0,.17),(.5,.21),(1,.20)],TRIM,8,.95); eye(m,(0,-.13,1.915),.135); [m.loft((q*.18,.02,1.92),(q*.26,.02,1.92),[(0,.075),(1,.06)],DARK,7,hint=(0,0,1)) for q in(-1,1)]; helmet(m,(0,.02,2.02),.225)
    for q,s in SD:
        u,e,w=[m.P(n+s) for n in('upper_arm','lower_arm','wrist')]; h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]
        m.b='upper_arm'+s; m.cyl(u,e,.075,DARK,.065,7); d=n_(e-u); o=u+A3(q*.09,0,.02); m.loft(o-d*.12+UP*.10,o+d*.16,[(0,.10),(.25,.185),(.8,.20),(1,.19)],TEAM,8); m.loft(o+d*.14,o+d*.19,[(0,.205),(1,.205)],TRIM,8)
        m.b='lower_arm'+s; m.loft(e-(w-e)*.10,w+(w-e)*.10,[(0,.09),(.25,.135),(.75,.15),(1,.13)],BODY,8); m.loft(e+(w-e)*.72,w+(w-e)*.02,[(0,.158),(1,.153)],HAZ,8); hand(m,s,q)
        m.b='hip'+s; m.cyl(h,k,.10,DARK,.09,7); m.cyl(h+A3(q*.09,-.03,-.05),k+A3(q*.09,-.03,.05),.032,TRIM,None,5)
        m.b='knee'+s; m.loft(k+UP*.03,a+UP*.0,[(0,.10),(.25,.145),(.75,.165),(1,.15)],BODY,7); m.box((k[0],k[1]-.12,k[2]),(.17,.09,.16),TRIM); m.loft(a+UP*.03,a+UP*.12,[(0,.168),(1,.168)],HAZ,7)
        m.b='ankle'+s; x=A3(a[0]+q*.01,a[1]-.05,0); m.prism([(.17,0),(.17,.12),(.02,.18),(-.17,.12),(-.27,.07),(-.27,0)],-.12,.12,(x,A3(0,1,0),UP,A3(1,0,0)),DARK); m.prism([(-.18,0),(-.18,.105),(-.30,.06),(-.30,0)],-.125,.125,(x,A3(0,1,0),UP,A3(1,0,0)),TRIM)
    return m
def engineer():
    m=K(SKW[1],.8); SKIN=CRACK
    m.b='pelvis'; m.box((0,.01,1.10),(.32,.24,.20),TEAM); m.box((0,.20,1.10),(.62,.14,.16),BODY); m.loft((0,.01,1.16),(0,.01,1.22),[(0,.21),(1,.21)],DARK,8,.75)
    m.b='spine_5'; m.loft((0,.01,1.20),(0,.01,1.72),[(0,.18),(.6,.25),(1,.14)],TEAM,8,.72); [m.box((q*.12,-.17,1.48),(.05,.05,.44),HAZ) for q in(-1,1)]; m.box((0,.32,1.44),(.52,.26,.62),BODY); m.box((0,.47,1.44),(.34,.05,.42),HAZ); m.box((0,.32,1.80),(1.16,.20,.13),BODY)
    [(m.box((q*.56,.16,1.80),(.15,.42,.18),BODY),m.loft((q*.23,.34,1.76),(q*.23,.38,2.18),[(0,.055),(1,.05)],DARK,6),m.cyl((q*.33,.28,1.84),(q*.33,.22,2.22),.035,TRIM,None,5),m.cyl((q*.33,.22,2.22),(q*.33,-.20,2.24),.035,TRIM,None,5)) for q in(-1,1)]; m.cyl((-.34,-.20,2.24),(.34,-.20,2.24),.035,TRIM,None,5); [m.loft((q*.2,-.20,2.24),(q*.2,-.27,2.23),[(0,.07),(1,.075)],DARK,7,hint=(0,0,1),caps=(None,GLOW)) for q in(-1,1)]; m.loft((0,.33,1.86),(0,.33,2.0),[(0,.08),(1,.05)],HOT,6)
    m.b='head'; m.cyl((0,.03,1.70),(0,.03,1.80),.065,SKIN,None,6); m.loft((0,.0,1.77),(0,.0,2.0),[(0,.075),(.3,.105),(1,.11)],SKIN,8,1.1); m.prism([(-.10,.0),(.10,.0),(.075,-.09),(0,-.13),(-.075,-.09)],.06,.125,FR((0,0,1.87)),DARK,.85); m.box((0,-.115,1.925),(.20,.05,.065),DARK); [m.loft((q*.05,-.135,1.925),(q*.05,-.155,1.925),[(0,.035),(1,.033)],GLOW,7,hint=(0,0,1)) for q in(-1,1)]; helmet(m,(0,.0,1.97),.135)
    for q,s in SD:
        u,e,w=[m.P(n+s) for n in('upper_arm','lower_arm','wrist')]; h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]; O=A3(q*.11,.05,.07)
        m.b='upper_arm'+s; m.cyl(u,e,.075,TEAM,.06,7); m.loft(u+O-A3(q*.02,0,-.06),u+O+(e-u)*.25,[(0,.15),(1,.13)],BODY,8); m.box((0,0,0),(.11,.13,.36),BODY,(  (u+e)/2+O*1.05,)+m_fr(e-u)); m.cyl(u+O+A3(0,-.10,0),e+O*.9+A3(0,-.10,0),.028,TRIM,None,5)
        m.b='lower_arm'+s; m.cyl(e,w,.055,TEAM,.05,6); m.loft(e+O*.9-(w-e)*.15,w+O*.5+(w-e)*.2,[(0,.13),(.3,.16),(.85,.17),(1,.14)],BODY,8); m.loft(e+(w-e)*.75+O*.6,w+O*.55,[(0,.178),(1,.176)],HAZ,8); hand(m,s,q); m.b='wrist'+s; p=m.P('palm'+s); [m.loft(p+A3(q*.06,b,.05),p+A3(-q*.0,b*.7,-.16),[(0,.045),(1,.02)],TRIM,5) for b in(-.10,.10)]
        G=A3(q*.13,.03,0); m.b='hip'+s; m.cyl(h,k,.095,TEAM,.075,7); m.box((0,0,0),(.09,.13,.46),BODY,((h+k)/2+G,)+m_fr(k-h)); m.loft(h+G*1.0,h+G*1.55,[(0,.10),(1,.09)],TRIM,8,hint=(0,0,1))
        m.b='knee'+s; m.cyl(k,a,.075,DARK,.07,7); m.box((0,0,0),(.10,.17,.50),BODY,((k+a)/2+G*.9,)+m_fr(a-k)); m.loft(k+G*.7,k+G*1.6,[(0,.10),(1,.09)],TRIM,8,hint=(0,0,1)); m.cyl(k+G*1.0+A3(0,.12,-.05),a+G+A3(0,.12,.06),.028,TRIM,None,5)
        m.b='ankle'+s; x=A3(a[0]+q*.05,a[1]-.05,0); m.prism([(.22,0),(.22,.12),(.04,.20),(-.18,.14),(-.32,.07),(-.32,0)],-.155,.155,(x,A3(0,1,0),UP,A3(1,0,0)),BODY); m.prism([(-.20,0),(-.20,.115),(-.35,.06),(-.35,0)],-.16,.16,(x,A3(0,1,0),UP,A3(1,0,0)),HAZ)
    return m
def m_fr(d): z=n_(d); x=n_(np.cross(A3(0,1,0),z)); return x,np.cross(z,x),z
def drone():
    m=K(SKW[1],.8); m.b='spine_5'; c=A3(0,.03,1.52)
    m.loft((0,.03,1.10),(0,.03,1.92),[(0,.16),(.18,.34),(.45,.44),(.70,.42),(.9,.27),(1,.12)],BODY,10,.92); m.loft((0,.03,1.40),(0,.03,1.50),[(0,.455),(1,.455)],HAZ,10,.92); m.loft((0,.03,1.90),(0,.03,2.0),[(0,.06),(1,.04)],HOT,6); m.prism([(-.24,.12),(.24,.12),(.16,.30),(-.16,.30)],.24,.30,(c,A3(1,0,0),A3(0,.55,.83),n_([0,-.83,.55])),TEAM); eye(m,(0,-.34,1.60),.155)
    m.box((0,.46,1.50),(.40,.22,.34),DARK); m.box((0,.585,1.50),(.32,.04,.26),TEAM); [m.loft((q*.14,.50,1.64),(q*.16,.56,1.86),[(0,.05),(1,.06)],TRIM,6,caps=(None,HOT)) for q in(-1,1)]
    m.b='pelvis'; m.loft((0,.03,.98),(0,.03,1.12),[(0,.24),(1,.20)],TRIM,10,.95); m.loft((0,.03,.94),(0,.03,.985),[(0,.17),(1,.20)],GLOW,10); m.loft((0,.03,.62),(0,.03,.94),[(0,.02),(1,.15)],GLOW,8)
    for a in(.6,2.54,-1.57+3.14+1.57+.0):
        pass
    for x,y in((.56,.34),(-.56,.34),(.50,-.16),(-.50,-.16)):
        o=A3(x,y,1.20); m.cyl((x*.5,y*.5+.02,1.28),o,.04,DARK,None,5); m.loft(o-UP*.07,o+UP*.07,[(0,.17),(.5,.20),(1,.18)],TRIM,10,caps=(None,DARK)); m.loft(o-UP*.10,o-UP*.065,[(0,.12),(1,.14)],GLOW,8); [m.box((0,0,.075),(.30,.035,.015),BODY,(o,A3(np.cos(t),np.sin(t),0),A3(-np.sin(t),np.cos(t),0),UP)) for t in(.4,1.97)]
    for q,s in SD:
        u,e,w=[m.P(n+s) for n in('upper_arm','lower_arm','wrist')]; m.b='upper_arm'+s; o=u+A3(q*.16,0,-.02); m.loft(o-A3(q*.12,0,0),o+A3(q*.10,0,0),[(0,.13),(1,.12)],TEAM,8,hint=(0,0,1)); m.cyl(o,e,.05,DARK,.045,6); m.b='lower_arm'+s; m.loft(e-(w-e)*.08,w+(w-e)*.08,[(0,.07),(.3,.10),(1,.11)],BODY,7); m.loft(e+(w-e)*.75,w,[(0,.116),(1,.116)],HAZ,7); hand(m,s,q)
    return m
# tools: handle along y, working side on -x; cargo sits in the left hand
def T_(): return K(None,.6)
def saw():
    m=T_(); z=FZ(); m.cyl((0,.45,0),(0,-.10,0),.028,DARK,None,6); m.box((0,-.22,0),(.20,.30,.15),BODY); m.box((.02,-.22,0),(.10,.20,.17),DARK); m.box((.13,-.20,0),(.06,.22,.10),TRIM); m.prism([(-.09,-.36),(.09,-.36),(.10,-.92),(.0,-1.0),(-.10,-.92)],-.022,.022,z,TRIM); [m.bip((q*.09,-.42-.085*i,0),(q*.145,-.45-.085*i,0),.03,HOT,'b',3,.3) for q in(-1,1) for i in range(6)]; m.cyl((-.10,-.10,0),(.10,-.10,0),.03,DARK,None,5); return m
def rockdrill():
    m=T_(); m.cyl((0,.48,0),(0,-.45,0),.03,DARK,None,6); m.box((.06,-.50,0),(.34,.20,.18),BODY); m.box((.25,-.50,0),(.08,.24,.22),HAZ); m.loft((-.10,-.50,0),(-.20,-.50,0),[(0,.10),(1,.09)],TRIM,8,hint=(0,0,1)); m.loft((-.18,-.50,0),(-.60,-.50,0),[(0,.09),(.5,.065),(1,.005)],TRIM,7,hint=(0,0,1)); [m.bip((-.22-.08*i,-.50+np.cos(i*2.1)*(.075-.013*i),np.sin(i*2.1)*(.075-.013*i)),(-.25-.08*i,-.50+np.cos(i*2.1)*(.13-.016*i),np.sin(i*2.1)*(.13-.016*i)),.03,HOT,'b',3,.3) for i in range(4)]; return m
def welder():
    m=T_(); m.cyl((0,.14,0),(0,-.40,0),.028,DARK,None,6); m.box((0,-.44,0),(.24,.17,.16),BODY); m.box((-.15,-.44,0),(.06,.21,.20),TRIM); m.box((-.195,-.44,0),(.03,.15,.14),HOT); m.loft((.12,-.44,0),(.22,-.44,0),[(0,.07),(1,.05)],TRIM,6,hint=(0,0,1)); return m
def cutter():
    m=T_(); m.cyl((0,.12,0),(0,-.16,0),.035,BODY,None,6); m.loft((0,-.14,0),(0,-.20,0),[(0,.05),(1,.05)],TRIM,7); P=[A3(.0,-.20,0),A3(.13,-.32,0),A3(.15,-.46,0),A3(.05,-.58,0),A3(-.12,-.62,0)]; [m.cyl(a,b,.022-.003*i,GLOW,.018-.003*i,5,hint=(0,0,1)) for i,(a,b) in enumerate(zip(P,P[1:]))]; return m
def log(): m=T_(); c=lambda y:(-.09,y,.11); m.loft(c(-1.0),c(.90),[(0,.155),(1,.14)],WOOD,8,hint=(0,0,1)); [m.loft(c(y),c(y+.10),[(0,.175),(1,.175)],HAZ,8,hint=(0,0,1)) for y in(-.62,.42)]; return m
def crate(hot=GLOW): m=T_(); c=lambda y:(-.05,y,.20); m.loft(c(-.46),c(.32),[(0,.19),(1,.19)],hot,8,hint=(0,0,1)); [m.loft(c(y),c(y+w),[(0,.225),(1,.225)],TRIM,8,hint=(0,0,1)) for y,w in((-.52,.14),(-.11,.07),(.24,.14))]; return m
def rocks(): m=T_(); m.box((-.05,-.07,.04),(.46,.72,.12),BODY); [m.box((-.05,-.07+q*.35,.13),(.48,.05,.22),HAZ) for q in(-1,1)]; [m.rock((x,y,.18),(.15,.16,.13),TRIM,i+3,.22) for i,(x,y) in enumerate(((-.12,-.22),(.03,.0),(-.10,.14),(.04,-.20)))]; return m
PR,PL='palm_r','palm_l'
if __name__=='__main__':
    B,E_,D_=bot(),engineer(),drone(); print('tris',[len(x.F) for x in(B,E_,D_)],{f.__name__:len(f().F) for f in(saw,rockdrill,welder,cutter,log,crate,rocks)})
    F_=lambda n,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+n+'.ttf',z); W=Image.new('RGB',(2400,1700),(24,27,30)); d=ImageDraw.Draw(W)
    IT=lambda st,md,wp,an,t,**k:[(st,items((SKW[0],md,wp),WA(an),t,**k))]
    for i,(st,md,nm,sb,t) in enumerate((('W',B,'1  Builder bot','the machine that built the mechs',.2),('E',E_,'2  Engineer in an exosuit','the last human',.2),('W',D_,'3  Hover drone','no legs, four fans',.2))):
        wp=[(welder(),PR)]; x=IT(st,md,wp,'idle',t); W.paste(render(x,800,900,az=28,el=12,dist=40,fov=4.25,target=(0,1.33,0)),(800*i,0)); d.text((800*i+36,28),nm,font=F_('-Bold',40),fill=(255,255,255)); d.text((800*i+38,80),sb,font=F_('',25),fill=(200,206,210))
    d.text((36,918),'The builder bot at work, in the original animations',font=F_('-Bold',32),fill=(255,255,255))
    for i,(wp,an,t,nm) in enumerate((([(welder(),PR)],'build',.2,'Build: welding hammer'),([(saw(),PR)],'chop',.5,'Wood: chain saw'),([(rockdrill(),PR)],'chop_stone',.45,'Stone, metals: rock drill'),([(cutter(),PR)],'pick_lenya',.4,'Lenya: laser cutter'),([(log(),PL)],'carryshoulder',.3,'Carries logs'),([(crate(),PL)],'carryshoulder',.55,'Carries metal canisters'))):
        W.paste(render(IT('W',B,wp,an,t),400,430,az=(35,35,35,35,-40,-75)[i],el=20,dist=40,fov=4.6,target=(0,1.18,0)),(400*i,975)); d.text((400*i+18,985),nm,font=F_('',23),fill=(235,238,240))
    d.text((36,1418),'All three at the game camera distance',font=F_('-Bold',28),fill=(255,255,255)); L=[]; X=[('W',B),('E',E_),('W',D_)]
    for i in range(3):
        for j in range(4): st,md=X[i]; wp,an,t=(([(welder(),PR)],'build',.35),([(saw(),PR)],'chop',.2),([(rocks() if i else log(),PL)],'carryshoulder',.2),([(rockdrill(),PR)],'chop_silver',.6))[j]; L+=IT(st,md,wp,an,t,off=(-13.2+10.1*i+1.95*j,0,(j%2)*1.0),yaw=(20,-30,60,10)[j])
    W.paste(render(L,2400,240,az=0,el=38,dist=60,fov=3.15,target=(-.2,1.12,.5)),(0,1460)); W.save('/tmp/worker.png')
