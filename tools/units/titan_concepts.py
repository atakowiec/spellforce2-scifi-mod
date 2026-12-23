"""Realm Titan concepts on the original skeleton: A Trinity (mech + crystal + magma), B Storm Archangel, C War Colossus, D Living Star"""
from worker_concepts import *; import dwarf_kit as DK
TD=os.path.join(HERE,'..','..','extracted')+'/titan/'; _t=Skel(fig_chunks(TD+'figure_human_titan.drs')['skel']); SKT=(_t,{n:_t.bind[i][3,[0,2,1]] for n,i in _t.idx.items()}); TA=lambda n:Anim(rd(f'{TD}figure_human_titan_{n}.ska'))
PLAS=CRACK; OBS=ALT; VENT=RUNE
CY=[(0,(30,96,220)),(.45,(90,206,255)),(1,(240,253,255))]; MT=[(0,(16,110,140)),(.45,(60,226,214)),(1,(230,255,248))]; SU=[(0,(226,96,10)),(.45,(255,190,60)),(1,(255,250,214))]
P0=dict(dark=(44,47,54),trim=(206,160,66),alt=(30,30,36))
PAL['H']=dict(P0,body=(158,166,178),glow=CY,crack=(26,34,54),cg=(90,206,255),rune=(58,62,70)); PAL['Q']=dict(P0,body=(24,150,160),dark=(18,40,92),glow=MT,crack=(214,232,236),cg=(60,226,214),rune=(30,60,110),alt=(120,226,218)); PAL['C']=dict(P0,body=(74,80,88),trim=(150,156,164),glow=[(0,(200,40,6)),(.5,(255,120,20)),(1,(255,226,140))],crack=(26,34,54),cg=(90,206,255),rune=(40,42,46)); PAL['S']=dict(P0,body=(36,33,40),dark=(22,20,26),trim=(206,146,50),glow=SU,crack=(26,22,28),cg=(255,190,60),rune=(50,44,40))
def mkt(st):
    c,e=[x.copy() for x in atlas(st)]; T=T2; r=np.random.default_rng(11); y,x=np.mgrid[0:T,0:T]/T
    def put(k,im,g):
        g=np.broadcast_to(np.asarray(g,float),(T,T)); a=(slice((k//4)*T,(k//4+1)*T),slice((k%4)*T,(k%4+1)*T)); c[a]=np.dstack([np.clip(im,0,255),(g>.5)*255]).astype('u1'); e[a]=np.dstack([np.clip(im,0,255)*g[...,None],(g>.03)*255]).astype('u1')
    if st in'HC': # vents
        v=((y*12)%1<.55)[...,None]; put(VENT,np.where(v,np.array([22,24,28.]),np.array([92,98,108.]))+(noise(r,T,40)*20)[...,None],0)
    if st=='Q':
        for k,base,hi in((BODY,(14,112,128),(96,236,224)),(DARK,(14,30,84),(70,120,220)),(CRACK,(186,214,222),(255,255,255)),(ALT,(60,190,190),(214,255,248))):
            n=np.clip(.5+noise(r,T,7)*1.3+noise(r,T,24)*.5+.5*np.sin((x*.8+y)*9+noise(r,T,5)*6)*.35,0,1); n=np.round(n*5)/5*.6+n*.4; im=np.array(base,float)*(1-n[...,None])+np.array(hi,float)*n[...,None]; put(k,im,.10 if k!=DARK else .04)
    if st=='S': # star surface
        n=np.clip(.55+noise(r,T,9)*.9+noise(r,T,30)*.7+noise(r,T,80)*.3,0,1); put(ALT,np.dstack([np.interp(n,[0,.4,.75,1],a) for a in((150,240,255,255),(36,120,206,250),(4,14,70,214))]),1)
    return np.ascontiguousarray(c),np.ascontiguousarray(e)
for q in'HQCS': DK._A[q]=mkt(q)
N_=lambda sc=1.9:K(SKT[1],sc); FYz=lambda x,y,z:(A3(x,y,z),A3(1,0,0),UP,A3(0,-1,0))
def blade2(m,o,ang,L,w,mat,y=0,edge=None,th=.03,tip=.75):
    """flat feather in the x-z plane; ang from +x, counter clockwise"""
    a=np.radians(ang); d=A3(np.cos(a),0,np.sin(a)); s=A3(-d[2],0,d[0]); fr=(A3(*o)+A3(0,y,0),d,s,A3(0,-1,0)); m.prism([(0,-w*.35),(L*.25,-w*.5),(L*tip,-w*.42),(L,.0),(L*tip,w*.42),(L*.2,w*.5),(0,w*.3)],-th,th,fr,mat,.8)
    if edge is not None: m.prism([(L*.08,-w*.52),(L*tip,-w*.46),(L*1.02,.0),(L*tip,-w*.26),(L*.08,-w*.32)],-th*1.4,th*1.4,fr,edge,.9)
def legs(m,B,D_,G,GL,big=1.,TE=None):
    for q,s in SD:
        h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]; m.b='hip'+s; m.loft(h,k,[(0,.24*big),(.5,.25*big),(1,.17*big)],D_,8); m.prism([(-.22*big,-.95),(.20*big,-.95),(.26*big,-.1),(.10,.12),(-.24*big,.05)],.10,.30*big,(h+A3(q*.06,0,0),A3(1,0,0),n_(h-k),n_(np.cross(A3(1,0,0),h-k))*-1),B,.82)
        m.b='knee'+s; m.loft(k+UP*.05,a-UP*.05,[(0,.17*big),(.3,.28*big),(.8,.25*big),(1,.22*big)],B,8); m.prism([(-.19*big,-.22),(.19*big,-.22),(.14*big,.18),(0,.34),(-.14*big,.18)],.14,.34*big,(k,A3(1,0,0),UP,A3(0,-1,0)),G,.6); m.prism([(-.035,-.85),(.035,-.85),(.06,-.30),(-.06,-.30)],.18,.31*big,(k,A3(1,0,0),UP,A3(0,-1,.0)),GL)
        m.b='ankle'+s; x=A3(a[0]+q*.01,0,0); m.prism([(.42,0),(.44,.26),(.10,.44),(-.32,.32),(-.52,.14),(-.52,0)],-.24*big,.24*big,(x,A3(0,1,0),UP,A3(1,0,0)),D_ if TE is None else TE); m.prism([(-.34,0),(-.34,.27),(-.62,.13),(-.62,0)],-.25*big,.25*big,(x,A3(0,1,0),UP,A3(1,0,0)),G)
def arm_(m,s,q,B,D_,G,big=1.,fore=True):
    u,e,w,p=[m.P(n+s) for n in('upper_arm','lower_arm','wrist','palm')]; m.b='upper_arm'+s; m.loft(u,e,[(0,.20*big),(.5,.21*big),(1,.15*big)],D_,8); m.b='lower_arm'+s
    if fore: m.loft(e+(e-w)*.12,w+(w-e)*.06,[(0,.15*big),(.3,.25*big),(.8,.23*big),(1,.19*big)],B,8); m.loft(e+(w-e)*.78,w+(w-e)*.02,[(0,.255*big),(1,.235*big)],G,8)
    d=n_(p-w); f=(p,n_(np.cross(d,A3(0,-1,0))),A3(0,-1,0),d); m.b='wrist'+s; m.box((0,0,-.05),(.32,.36,.34),D_,f); m.b='palm'+s; m.box((0,0,.06),(.30,.40,.16),G,f)
def torso(m,B,D_,G,GL,big=1.):
    m.b='pelvis'; m.loft((0,.02,2.42),(0,.02,2.86),[(0,.30),(.5,.42),(1,.36)],D_,8,.8); m.loft((0,.02,2.72),(0,.02,2.88),[(0,.46*big),(1,.46*big)],G,8,.8); m.prism([(-.16,-.14),(.16,-.14),(.13,.12),(0,.20),(-.13,.12)],.28,.44,FYz(0,0,2.78),GL,.7)
    m.b='spine_3'; m.loft((0,.0,2.84),(0,.02,3.30),[(0,.33),(.6,.36),(1,.42)],D_,8,.8); [m.box((0,-.30,z),(.36,.12,.10),B) for z in(2.98,3.12)]
    m.b='spine_5'; m.loft((0,.03,3.20),(0,.05,4.02),[(0,.36*big),(.35,.56*big),(.75,.62*big),(1,.36)],B,8,.72)
    for q in(-1,1): m.prism([(q*.05,3.28),(q*.42*big,3.36),(q*.60*big,3.72),(q*.40*big,3.96),(q*.05,3.84)],.30,.52*big,FYz(0,0,0),B,.86); m.prism([(q*.07,3.80),(q*.42*big,3.92),(q*.60*big,3.72),(q*.56*big,3.64),(q*.38*big,3.82),(q*.07,3.70)],.38,.56*big,FYz(0,0,0),G,.96)
def tabard(m,TE,G,GL=None,rear=True):
    for q,s in SD:
        for part,wd in(('cloth_front',.27),('cloth_rear',.30),('cloth_side',.30)):
            if part=='cloth_rear' and not rear: continue
            for i in(1,2,3):
                a,b=m.P(f'{part}_{i}{s}'),m.P(f'{part}_{i+1}{s}'); n=A3(0,-1,0) if 'front' in part else A3(0,1,0) if 'rear' in part else A3(q,0,0); d=n_(b-a); x=n_(np.cross(n,d)); L=np.linalg.norm(b-a); m.b=f'{part}_{i}{s}'; w0,w1=wd*(1+.12*i),wd*(1+.12*(i+1)); m.prism([(-w0,-.04),(w0,-.04),(w1,L+.02),(-w1,L+.02)],-.03,.03,(a+n*.09,x,d,n),TE)
                if i==3: m.prism([(-w1,L-.10),(w1,L-.10),(w1*.9,L+.10),(0,L+.22),(-w1*.9,L+.10)],-.045,.045,(a+n*.09,x,d,n),G)
def helm(m,B,D_,G,GL,TE,crest=True,horn=1.):
    m.b='head'; c=A3(0,-.02,4.42); fr=(c,A3(1,0,0),UP,A3(0,-1,0)); m.loft((0,.02,4.0),(0,.02,4.30),[(0,.17),(1,.15)],D_,7); m.prism([(-.20,-.20),(.20,-.20),(.26,.06),(.20,.28),(0,.36),(-.20,.28),(-.26,.06)],-.26,.20,fr,B,.86); m.prism([(-.12,-.30),(.12,-.30),(.20,-.04),(.05,-.06),(0,-.12),(-.05,-.06),(-.20,-.04)],.08,.30,fr,G,.9); [m.prism([(q*.02,-.03),(q*.20,.05),(q*.19,.12),(q*.02,.05)],.18,.27,fr,GL) for q in(-1,1)]; m.prism([(-.25,.12),(0,.06),(.25,.12),(.20,.22),(0,.18),(-.20,.22)],.12,.29,fr,G,.92)
    if crest: m.prism([(-.30,.10),(-.20,.36),(.12,.62),(.50,.66),(.34,.34),(.30,.05)],-.045,.045,(c,A3(0,1,0),UP,A3(1,0,0)),TE)
    for q in(-1,1):
        if horn: m.loft(c+[q*.22,.0,.10],c+[q*.50*horn,-.04,.22],[(0,.085),(1,.07)],G,6); m.loft(c+[q*.47*horn,-.04,.20],c+[q*.66*horn,-.14,.78*horn],[(0,.075),(1,.004)],G,6)
def sword(L,w,gm,bm,edge,core,guard=.46,curve=0.):
    """returns K; blade along -y"""
    m=K(None,1.2); z=FZ(); m.loft((0,.30,0),(0,-.24,0),[(0,.06),(1,.06)],gm[0],6); m.loft((0,.30,0),(0,.44,0),[(0,.10),(1,.05)],gm[1],6); m.prism([(-guard,-.16),(-guard*.9,-.30),(0,-.40),(guard*.9,-.30),(guard,-.16),(.10,-.22),(-.10,-.22)],-.09,.09,z,gm[1]); m.prism([(-w*.7,-.36),(-w,-.9),(-w*.92,-L*.78),(curve,-L),(w*.92,-L*.78),(w,-.9),(w*.7,-.36)],-.05,.05,z,bm,.90); m.prism([(-w*.28,-.42),(-w*.34,-L*.70),(0,-L*.86),(w*.34,-L*.70),(w*.28,-.42)],-.075,.075,z,core,.92)
    if edge is not None: [m.prism([(q*w*.98,-.9),(q*w*.90,-L*.78),(curve,-L*1.01),(curve+q*.0,-L*.93),(q*w*.66,-L*.76),(q*w*.72,-.9)],-.056,.056,z,edge) for q in(-1,1)]
    return m
ALLW=[(w,s,q) for q,s in SD for w in('up_wing','low_wing')]
def spar(m,mat,r=.09):
    for w,s,q in ALLW:
        P=[m.P(f'{w}_{n}{s}') for n in('arm','elbow','wrist','index_1','index_2')]
        for i,n in enumerate(('arm','elbow','wrist','index_1')): m.b=f'{w}_{n}{s}'; m.loft(P[i],P[i+1],[(0,r*(1.2-.2*i)),(1,r*(1.05-.2*i))],mat,6)
def feathers(m,f,up=((86,1.55),(66,1.75),(45,1.8),(24,1.65),(4,1.4)),lo=((20,1.55),(0,1.7),(-20,1.7),(-42,1.5),(-64,1.25))):
    for w,s,q in ALLW:
        A=up if w=='up_wing' else lo; bs=('index_2','index_1','index_1','middle_1','elbow')
        for i,((an,L),b) in enumerate(zip(A,bs)): m.b=f'{w}_{b}{s}'; f(m,m.P(m.b),an if q>0 else 180-an,L,i)
# ------------------------------------------------------------ A
def trinity():
    H=N_(); X=N_(); Q=N_(); torso(H,BODY,DARK,TRIM,GLOW,1.08); legs(H,BODY,DARK,TRIM,GLOW,1.08); tabard(H,TEAM,TRIM); helm(H,BODY,DARK,TRIM,GLOW,TEAM,True,1.0); arm_(H,'_l',1,BODY,DARK,TRIM,1.05,False); arm_(H,'_r',-1,BODY,DARK,TRIM,1.05,False)
    H.b='spine_5'; H.loft((0,-.40,3.58),(0,-.60,3.58),[(0,.27),(1,.24)],TRIM,10,hint=(0,0,1),caps=(None,DARK)); X.b='spine_5'; X.loft((0,-.58,3.58),(0,-.64,3.58),[(0,.19),(1,.15)],LAVA,10,hint=(0,0,1)); [Q.shard((np.cos(a)*.20,-.56,3.58+np.sin(a)*.20),(np.cos(a)*.42,-.66,3.58+np.sin(a)*.42),.06,ALT,'spine_5',4) for a in(np.pi/2,np.pi*7/6,-np.pi/6)]
    H.box((0,.56,3.66),(.80,.36,.72),DARK); H.box((0,.75,3.66),(.50,.06,.50),VENT); spar(H,TRIM,.10)
    o=X.P('upper_arm_r')+A3(-.10,0,.12); X.b='upper_arm_r'; X.rock(o,(.46,.42,.40),CRACK,7); [X.bip(o+A3(-.12,y,.18),o+A3(-.40-.10*i,y*1.6,.62+.12*(i==1)),.12,DARK,X.b,5,.3) for i,y in enumerate((-.24,0,.24))]; [X.flame(o+A3(-.02,y,.22),o+A3(-.02,y*1.2,.85),.12,5) for y in(-.14,.14)]; X.b='lower_arm_r'; e,w=X.P('lower_arm_r'),X.P('wrist_r'); X.loft(e+(e-w)*.15,w+(w-e)*.05,[(0,.17),(.3,.30),(.8,.28),(1,.22)],CRACK,7); X.rock((e+w)/2,(.30,.30,.34),CRACK,9); [X.bip(e+(w-e)*t+A3(-.10,.05,.12),e+(w-e)*t+A3(-.42,.15,.40),.09,DARK,X.b,4,.3) for t in(.15,.5)]
    o=Q.P('upper_arm_l')+A3(.10,0,.12); Q.b='upper_arm_l'; [Q.shard(o+A3(.0,y*.3,-.05),o+A3(dx,y,dz),r,mt,Q.b,5) for dx,y,dz,r,mt in((.55,0,.85,.20,BODY),(.75,-.12,.45,.17,CRACK),(.35,.22,1.0,.16,DARK),(.80,.20,.20,.15,BODY),(.30,-.28,.60,.15,ALT))]; H.b='upper_arm_l'; H.loft(o-A3(.05,0,.32),o+A3(.05,0,.10),[(0,.36),(1,.38)],TRIM,9); Q.b='lower_arm_l'; e,w=Q.P('lower_arm_l'),Q.P('wrist_l'); [Q.shard(e+(e-w)*.25+A3(np.cos(a)*.10,np.sin(a)*.10,np.cos(a)*.10),w+(w-e)*.12+A3(np.cos(a)*.17,np.sin(a)*.20,np.cos(a)*.17),.15,(BODY,CRACK,BODY,DARK,ALT)[i],Q.b,5) for i,a in enumerate(np.arange(5)*2*np.pi/5)]; Q.shard(e+(w-e)*.4+A3(.12,0,.10),e+A3(.55,.1,.55),.10,ALT,Q.b,4)
    feathers(Q,lambda m,p,an,L,i:m.shard(p-A3(np.cos(np.radians(an)),0,np.sin(np.radians(an)))*.12,p+A3(np.cos(np.radians(an))*L,.06*(i-2),np.sin(np.radians(an))*L),.15,(BODY,CRACK,DARK,ALT,BODY)[i],m.b,5,fl=.55))
    s1=sword(3.35,.24,(DARK,TRIM),DARK,GLOW,LAVA); s2=sword(3.35,.22,(DARK,TRIM),BODY,CRACK,GLOW); return [('H',H,[]),('X',X,[(s1,'palm_r')]),('Q',Q,[(s2,'palm_l')])]
# ------------------------------------------------------------ B
def archangel():
    H=N_(); torso(H,BODY,DARK,TRIM,GLOW,.95); legs(H,BODY,DARK,TRIM,GLOW,.95); tabard(H,TEAM,TRIM); helm(H,BODY,DARK,TRIM,GLOW,TRIM,True,0); H.b='head'; c=A3(0,-.02,4.42)
    for q in(-1,1): [H.prism([(0,-.05),(.50-.10*i,.14),(.62-.10*i,.34),(.10,.10)],-.03,.03,(c+A3(q*.22,.05,.02+.13*i),A3(q,.35,0),UP,A3(0,-1,0)),TRIM) for i in(0,1,2)]
    H.b='spine_5'; R=.95; [H.prism([(-.21,R-.07),(.21,R-.07),(.24,R+.05),(0,R+(.34 if i%2==0 else .10)),(-.24,R+.05)],-.04,.04,(A3(0,.50,4.55),A3(np.cos(a),0,-np.sin(a)),A3(np.sin(a),0,np.cos(a)),A3(0,-1,0)),TRIM) for i,a in enumerate(np.arange(14)*2*np.pi/14)]; H.loft((0,-.42,3.58),(0,-.58,3.58),[(0,.24),(1,.20)],TRIM,8,hint=(0,0,1),caps=(None,GLOW))
    for q,s in SD:
        arm_(H,s,q,BODY,DARK,TRIM,.95); o=H.P('upper_arm'+s)+A3(q*.06,0,.08); H.b='upper_arm'+s; [H.loft(o+A3(q*.16*i,0,-.20*i)-A3(q*.12,0,-.10),o+A3(q*(.16*i+.16),0,-.20*i+.02),[(0,.40-.05*i),(.6,.38-.05*i),(1,.20)],(TEAM,BODY,BODY)[i],8,hint=(0,-1,0)) for i in(0,1,2)]; H.loft(o-A3(q*.16,0,-.13),o-A3(q*.08,0,-.09),[(0,.43),(1,.43)],TRIM,8)
    spar(H,TRIM,.085); feathers(H,lambda m,p,an,L,i:(blade2(m,p,an,L*1.12,.26,GLOW,.0,None,.02),blade2(m,p,an,L*.42,.30,TRIM,.0,None,.05)))
    s=lambda:sword(3.6,.17,(DARK,TRIM),GLOW,None,GLOW,.55); return [('H',H,[(s(),'palm_r'),(s(),'palm_l')])]
# ------------------------------------------------------------ C
def colossus():
    H=N_(); torso(H,BODY,DARK,TRIM,GLOW,1.32); legs(H,BODY,DARK,TRIM,GLOW,1.42); H.b='spine_5'; H.prism([(-.62,3.30),(.62,3.30),(.86,3.80),(.55,4.12),(-.55,4.12),(-.86,3.80)],.10,.66,FYz(0,0,0),BODY,.9); H.prism([(-.42,3.36),(.42,3.36),(.52,3.60),(-.52,3.60)],.62,.72,FYz(0,0,0),VENT,.95); H.prism([(-.60,3.68),(.60,3.68),(.70,3.80),(-.70,3.80)],.60,.70,FYz(0,0,0),TEAM,.97); H.box((0,.62,3.75),(1.25,.62,1.0),DARK); [H.loft((q*.42,.75,4.1),(q*.50,.90,4.95),[(0,.14),(1,.12)],TRIM,7,caps=(None,GLOW)) for q in(-1,1)]
    H.b='head'; c=A3(0,-.22,4.22); fr=(c,A3(1,0,0),UP,A3(0,-1,0)); H.prism([(-.26,-.16),(.26,-.16),(.30,.10),(.18,.26),(-.18,.26),(-.30,.10)],-.24,.22,fr,BODY,.88); H.prism([(-.22,.0),(.22,.0),(.20,.09),(-.20,.09)],.18,.26,fr,GLOW); H.prism([(-.12,.16),(.12,.16),(.05,.62),(-.05,.62)],-.10,.05,fr,TEAM)
    for q,s in SD:
        arm_(H,s,q,BODY,DARK,TRIM,1.38); o=H.P('upper_arm'+s)+A3(q*.20,0,.14); H.b='upper_arm'+s; H.prism([(-.44,-.34),(.44,-.34),(.50,.10),(.30,.40),(-.30,.40),(-.50,.10)],-.34,.46,(o,A3(0,q,0),UP,A3(q,0,0)),TEAM,.78); H.prism([(-.48,-.40),(.48,-.40),(.48,-.26),(-.48,-.26)],-.36,.50,(o,A3(0,q,0),UP,A3(q,0,0)),TRIM); [H.loft(o+A3(q*.10+x,.30,.52),o+A3(q*.10+x,-.95,.60),[(0,.13),(.7,.10),(.72,.14),(1,.14)],DARK,7,hint=(0,0,1),caps=(None,GLOW)) for x in(-.15,.15)]; H.box((o[0]+q*.10,.15,o[2]+.55),(.58,.50,.36),BODY)
    for w,s,q in ALLW:     # jump jets on the wing bones
        b='elbow'; H.b=f'{w}_{b}{s}'; p=H.P(H.b)*A3(.92,1,1)+(A3(0,.15,-.05) if w=='up_wing' else A3(q*.12,.15,-.25)); d=n_(A3(q*.35,.55,-1)); H.loft(p-d*.45,p+d*.45,[(0,.10),(.2,.24),(.7,.26),(1,.32)],BODY,8); H.loft(p+d*.10,p+d*.24,[(0,.285),(1,.285)],TRIM,8); H.loft(p+d*.40,p+d*1.35,[(0,.24),(.25,.26),(1,.01)],GLOW,8); H.b=f'{w}_arm{s}'; H.loft(H.P(H.b),p,[(0,.12),(1,.10)],DARK,6)
    E=N_(); E.b='spine_5'
    for q in(-1,1): E.loft((q*.95,.95,4.2),(q*1.10,1.05,5.45),[(0,.07),(1,.05)],TRIM,6); [E.loft((q*(.98+.05*i),.97+.03*i,4.45+.26*i),(q*(.98+.05*i),.97+.03*i,4.53+.26*i),[(0,.19-.02*i),(1,.19-.02*i)],GLOW,9) for i in range(4)]; E.rock((q*1.11,1.06,5.55),(.15,.15,.15),PLAS,3)
    def chain():
        m=sword(3.2,.27,(DARK,TRIM),DARK,None,VENT,.40); [m.bip((q*.24,-.95-.24*i,0),(q*.42,-1.05-.24*i,0),.09,GLOW,'b',4,.3) for q in(-1,1) for i in range(8)]; m.box((0,-.45,0),(.62,.42,.30),BODY); return m
    return [('C',H,[(chain(),'palm_r'),(chain(),'palm_l')]),('H',E,[])]
# ------------------------------------------------------------ D
def star():
    S=N_(); L_=lambda a,b,R,mt,n=8:S.loft(a,b,R,mt,n)
    for q,s in SD:
        h,k,a=[S.P(n+s) for n in('hip','knee','ankle')]; S.b='hip'+s; L_(h,k,[(0,.17),(.5,.14),(1,.09)],ALT); S.prism([(-.24,-.85),(.22,-.85),(.32,-.15),(.05,.18),(-.30,.0)],.24,.36,(h+A3(q*.10,0,0),A3(1,0,0),n_(h-k),A3(0,-1,0)),BODY,.8); S.prism([(-.24,-.85),(.24,-.85),(.32,.0),(0,.20),(-.32,.0)],.24,.34,(h+A3(q*.10,0,0),A3(0,-q,0),n_(h-k),A3(q,0,0)),TRIM,.8); S.b='knee'+s; L_(k,a,[(0,.10),(.4,.15),(1,.10)],ALT); S.prism([(-.24,-.95),(.24,-.95),(.28,-.25),(0,.30),(-.28,-.25)],.26,.42,(k,A3(1,0,0),UP,A3(0,-1,0)),BODY,.7); S.prism([(-.22,-1.0),(.22,-1.0),(.26,-.2),(0,.05),(-.26,-.2)],.24,.36,(k+A3(q*.06,.1,0),A3(0,-q,0),UP,A3(q,0,0)),BODY,.75); S.prism([(-.08,-.7),(.08,-.7),(.10,-.2),(0,.10),(-.10,-.2)],.40,.46,(k,A3(1,0,0),UP,A3(0,-1,0)),TRIM,.7)
        S.b='ankle'+s; x=A3(a[0],0,0); S.prism([(.36,0),(.36,.20),(.0,.34),(-.32,.24),(-.60,.06),(-.60,0)],-.21,.21,(x,A3(0,1,0),UP,A3(1,0,0)),BODY); S.loft(a,(a[0],-.02,.28),[(0,.12),(1,.14)],GLOW,7)
        u,e,w,p=[S.P(n+s) for n in('upper_arm','lower_arm','wrist','palm')]; S.b='upper_arm'+s; L_(u,e,[(0,.15),(.5,.14),(1,.09)],ALT); o=u+A3(q*.20,0,.20); [S.prism([(-.40+.05*i,-.24),(.40-.05*i,-.24),(.34-.05*i,.10),(0,.34),(-.34+.05*i,.10)],.02,.14,(o+A3(q*.18*i,0,-.24*i+.06),A3(0,q,0),n_([-q*.55,0,1]),n_([q,0,.55])),(TEAM,BODY,TRIM)[i],.85) for i in(0,1,2)]; S.b='lower_arm'+s; L_(e,w,[(0,.09),(.5,.15),(1,.10)],ALT); d=n_(w-e); sd=n_(np.cross(d,A3(0,1,0))); [S.prism([(-.18,.0),(.18,.0),(.24,.50),(0,.80),(-.24,.50)],.22,.32,(e-d*.12,n_(np.cross(n,d)),d,n),mt,.8) for n,mt in((sd,BODY),(-sd,BODY),(A3(0,-1,0),TRIM))]
        f=(p,n_(np.cross(n_(p-w),A3(0,-1,0))),A3(0,-1,0),n_(p-w)); S.b='wrist'+s; S.box((0,0,-.04),(.26,.32,.36),BODY,f)
    S.b='spine_5'; S.rock((0,-.02,3.62),(.46,.40,.46),ALT,3,.06); S.b='spine_3'; L_((0,0,2.6),(0,0,3.4),[(0,.16),(.5,.20),(1,.30)],ALT); S.b='pelvis'; S.rock((0,.01,2.66),(.26,.22,.22),ALT,5,.06); S.prism([(-.42,-.10),(.42,-.10),(.36,.16),(-.36,.16)],.30,.40,FYz(0,0,2.72),TRIM,.9); S.b='spine_5'
    for q in(-1,1): S.prism([(q*.16,3.30),(q*.44,3.42),(q*.70,3.80),(q*.46,4.06),(q*.22,3.90)],.44,.58,FYz(0,0,0),BODY,.85); S.prism([(q*.20,3.26),(q*.48,3.38),(q*.40,3.10),(q*.18,3.02)],.36,.48,FYz(0,0,0),TRIM,.85); S.prism([(-.30,-.40),(.30,-.40),(.36,.20),(0,.46),(-.36,.20)],.52,.62,(A3(0,0,3.6),A3(0,-q,0),UP,A3(q,0,0)),BODY,.8)
    S.prism([(-.50,3.25),(.50,3.25),(.62,3.85),(0,4.12),(-.62,3.85)],.48,.60,(A3(0,0,0),A3(-1,0,0),UP,A3(0,1,0)),BODY,.85); S.b='head'; S.rock((0,-.02,4.40),(.19,.19,.22),ALT,8,.05); c=A3(0,-.02,4.40); fr=(c,A3(1,0,0),UP,A3(0,-1,0)); [S.prism([(q*.03,-.34),(q*.17,-.20),(q*.27,.10),(q*.20,.24),(q*.05,.02)],.18,.27,fr,BODY,.92) for q in(-1,1)]; [S.shard(c+A3(np.sin(a)*.24,.05,.18+.10*np.cos(a)),c+A3(np.sin(a)*.62,.12,.25+.62*np.cos(a)),.07,TRIM,'head',4) for a in(-1.25,-.65,0,.65,1.25)]
    tabard(S,TEAM,TRIM,rear=False); feathers(S,lambda m,p,an,L,i:(blade2(m,p+A3(np.cos(np.radians(an)),0,np.sin(np.radians(an)))*.25,an,L*.95,.30,BODY,.0,TRIM,.045),blade2(m,p,an,L*1.05,.10,GLOW,.05,None,.02)))
    S.b='spine_5'; R=1.05; [S.shard((np.sin(a)*R,.55,3.75+np.cos(a)*R),(np.sin(a+.30)*R,.55,3.75+np.cos(a+.30)*R),.09,TRIM if i%2 else GLOW,'spine_5',4) for i,a in enumerate(np.arange(16)*np.pi/8)]
    s=lambda:sword(3.6,.23,(DARK,TRIM),BODY,GLOW,ALT,.5); return [('S',S,[(s(),'palm_r'),(s(),'palm_l')])]
# ------------------------------------------------------------ painting
def bolt(c,A,B,rng,w=2.2,col=(.55,.85,1.),fork=2,j=.16):
    """list of screen segments of a lightning bolt between two world points"""
    A,B=np.array(A,float),np.array(B,float); P=[A,B]; L=np.linalg.norm(B-A); d=j*L
    for _ in range(6):
        Q=[P[0]]
        for a,b in zip(P,P[1:]): Q+=[(a+b)/2+rng.normal(0,d/2,3)*A3(1,.6,.4)[[0,1,2]],b]
        P=Q; d*=.55
    out=[(np.array(P),w)]
    for _ in range(fork): i=rng.integers(8,len(P)-14); e=P[i]+(B-A)/L*L*.25+rng.normal(0,L*.14,3); out+=bolt(c,P[i],e,rng,w*.5,col,0,j)
    return out
def light(im,c,segs,glows,col=(.45,.78,1.)):
    k=c.ss; S=Image.new('L',im.size,0); d=ImageDraw.Draw(S); 
    for P,w in segs: q=c.proj(P)[:,:2]/k; d.line([tuple(x) for x in q],fill=255,width=max(1,int(round(w))),joint='curve')
    s=np.asarray(S).astype(float)/255; a=np.asarray(im).astype(float)/255; b=sum(np.asarray(S.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*g for r,g in((3,1.2),(10,1.6),(30,2.0))); a+=b[...,None]*np.array(col)*.8+s[...,None]*.95
    for p,r,cl,al in glows:
        x,y,w=c.proj(np.array([p],float))[0]; R=r*c.k*w/k; x/=k; y/=k; Y,X=np.ogrid[:im.size[1],:im.size[0]]; g=np.clip(1-np.hypot(X-x,Y-y)/R,0,1)**2; a+=g[...,None]*np.array(cl)*al
    return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
def its(M,an,t,**k): return [(st,items((SKT[0],m,W),an,t,**k)) for st,m,W in M]
def tris(M): return sum(len(m.F)+sum(len(w.F) for w,_ in W) for _,m,W in M)
def wb(an,t,b): return world(SKT[0],an,t)[SKT[0].idx[b]]
def tipw(an,t,b,L): H=wb(an,t,b); return (np.array([0,0,-L,1])@H)[:3]
if __name__=="__main__":
    F_=lambda n,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+n+'.ttf',z); M=dict(A=trinity(),B=archangel(),C=colossus(),D=star()); print({k:tris(v) for k,v in M.items()}); import pickle
    a,t=TA('idle'),.12; rng=np.random.default_rng(3); AG=(.45,.78,1.); AO=(1.,.42,.08); AS=(1.,.72,.25)
    def aura(M_,an,t,im,c,key,off=(0,0,0),big=1):
        o=np.array(off,float); tr,tl=tipw(an,t,'palm_r',3.0)+o,tipw(an,t,'palm_l',3.0)+o; hr,hl=[tipw(an,t,b,.6)+o for b in('palm_r','palm_l')]; co=wb(an,t,'spine_5')[3,:3]+o; W_=[wb(an,t,f'{w}_index_1{s}')[3,:3]+o for w in('up_wing','low_wing') for s in('_l','_r')]; S=[]; col={'A':AG,'B':AG,'C':AG,'D':AS}[key]; g=[(co,3.6,col,.16)]
        if key=='A': S+=bolt(c,hl,tl,rng,1.6*big,fork=2,j=.07)+bolt(c,W_[0],W_[2],rng,1.4*big,fork=1); g+=[((hr+tr)/2,1.6,AO,.38),((hl+tl)/2,1.5,AG,.34),(co+[0,.25,-.6],.9,AO,.45),(wb(an,t,'upper_arm_r')[3,:3]+o+[0,.4,0],1.2,AO,.30)]
        if key=='B': S+=sum((bolt(c,p,q_,rng,1.8*big,fork=2,j=.08) for p,q_ in((hr,tr),(hl,tl))),[])+bolt(c,W_[0],W_[2],rng,1.6*big)+bolt(c,W_[1],W_[3],rng,1.6*big)+bolt(c,W_[0],W_[1],rng,1.4*big,fork=1,j=.10); g+=[((hr+tr)/2,1.6,AG,.35),((hl+tl)/2,1.6,AG,.35)]
        if key=='C':
            H_=wb(an,t,'spine_5'); B_=inv_(SKT[0].bind[SKT[0].idx['spine_5']])@H_; p=[(np.array([q*1.11,5.55,1.06,1])@B_)[:3]+o for q in(-1,1)]; S+=bolt(c,p[0],p[1],rng,2.2*big,fork=2)+bolt(c,p[0],p[1],rng,1.4*big,fork=1); g+=[(x,1.0,AG,.7) for x in p]+[((hr+tr)/2,1.3,AO,.25),((hl+tl)/2,1.3,AO,.25)]
        if key=='D': g+=[(co,2.2,AS,.45),((hr+tr)/2,1.6,AS,.35),((hl+tl)/2,1.6,AS,.35),(wb(an,t,'head')[3,:3]+o,.8,AS,.5)]; S=[]
        im=light(im,c,S,g); 
        k=c.ss; arr=np.asarray(im).astype(float)/255                                             # embers and sparks
        for _ in range(90 if key in'AD' else 50):
            p=co+rng.normal(0,1,3)*A3(1.6,1.5,1.0)[[0,1,2]]; x,y,w=c.proj(p[None])[0]; x/=k; y/=k; X,Y=int(x),int(y); R=2 if big>=1 else 1
            if R<X<im.size[0]-R and R<Y<im.size[1]-R: arr[Y-R//2:Y+R//2+1,X-R//2:X+R//2+1]+=np.array(AO if key=='A' and p[0]<co[0] else col)*rng.uniform(.3,1)
        return Image.fromarray((np.clip(arr,0,1)*255).astype('u1'))
    inv_=np.linalg.inv
    W=Image.new('RGB',(2400,1700),(24,27,30)); d=ImageDraw.Draw(W); NM=(('A','1  Trinity','mech + crystal + magma in one body'),('B','2  Storm Archangel','wings and swords of pure lightning'),('C','3  War Colossus','jump jets, cannons, tesla coils, chain swords'),('D','4  Living Star','armour floating around a sun'))
    for i,(k,nm,sb) in enumerate(NM):
        V=dict(az=20,el=9,dist=60,fov=7.7,target=(0,3.35,0)); c=Canvas(1200,850,**V); im=render(its(M[k],a,t),1200,850,**V); im=aura(M[k],a,t,im,c,k); x,y=(i%2)*1200,(i//2)*850; W.paste(im,(x,y)); d.text((x+34,y+770-10),nm,font=F_('-Bold',40),fill=(255,255,255)); d.text((x+36,y+808),sb,font=F_('',24),fill=(215,221,226))
    W.save('/tmp/titan1.png')
    # ------------------------------ action
    W=Image.new('RGB',(2400,1500),(24,27,30)); d=ImageDraw.Draw(W); X_=M['A']
    for i,(an,t,nm) in enumerate((('attackleft',.47,'Slash with both swords'),('cast',.88,'Leap: he charges the thunder in the air'),('resolve',.10,'Thunder slam: lightning from the sky'))):
        an=TA(an); V=dict(az=(32,24,28)[i],el=(12,8,20)[i],dist=60,fov=(8.4,9.4,10.4)[i],target=(0,(3.0,4.3,3.6)[i],0)); c=Canvas(800,800,**V); im=render(its(X_,an,t),800,800,**V); im=aura(X_,an,t,im,c,'A'); S=[]; g=[]
        tr,tl=tipw(an,t,'palm_r',3.2),tipw(an,t,'palm_l',3.2)
        if i==1: S=bolt(c,(1.5,11,2),tl,rng,4,j=.10)+bolt(c,(-2,11,1),tr,rng,3.4,j=.10)+bolt(c,tl,tr,rng,2.6); g=[(tl,2.2,AG,.8),(tr,2.0,(.9,.7,.6),.6),((0,3.2,0),5,AG,.22)]
        if i==2:
            for x,z in((-3.2,-1.8),(2.9,-2.2),(-1.2,-3.4),(3.6,1.0),(-3.9,1.4)): S+=bolt(c,(x*.5+rng.normal(0,.6),11.5,z*.5+2),(x,0,z),rng,3.6,j=.09); g.append(((x,.1,z),1.5,AG,.9))
            for q in range(26): a0=q*2*np.pi/26; a1=(q+1)*2*np.pi/26; S+=bolt(c,(np.cos(a0)*3.7,.08,np.sin(a0)*3.7),(np.cos(a1)*3.7,.08,np.sin(a1)*3.7),rng,2.4,fork=0,j=.14)
            g.append(((0,.3,-.8),4.5,(1,.62,.35),.55))
        im=light(im,c,S,g); W.paste(im,(800*i,0)); d.text((800*i+24,752),nm,font=F_('',28),fill=(255,255,255))
    d.text((34,812),'All four at the game camera, next to your army',font=F_('-Bold',32),fill=(255,255,255))
    import preview_drone as PD, preview_magma_units as PM
    V=dict(az=0,el=34,dist=70,fov=8.6,target=(0,2.35,-.2)); L=[]; off=[(-13.2+8.6*i,0,1.6) for i in range(4)]; an=TA('idle')
    for (k,_,_),o in zip(NM,off): L+=its(M[k],an,.12,off=o)
    # small units drawn into the same canvas
    c=Canvas(2400,630,**V); g=Canvas(2400,630,**{**V,'bg':(0,0,0)}); g.shadow=lambda *a:None
    small=[]
    for i,o in enumerate(off): small+=[(PM.De,PM.A('defender','idle'),.2,(o[0]-2.2,0,-3.4),10),(PM.El,PM.A('elite','idlewar'),.3,(o[0]+.2,0,-3.9),0),(PD.U(PD.WG),PD.A('idle'),.3,(o[0]+2.6,0,-3.3),-15)]
    for st,it in L: [c.shadow(v.astype('f4'),f) for v,n,u,f in it]
    for st,it in L:
        col,em=at(st)
        for v,n,u,f in it: c.mesh(v.astype('f4'),n,u,f,col); g.mesh(v.astype('f4'),n,u,f,em)
    for u,an_,t_,o,y in small: u.draw(c,an_,t_,o,y); tx=u.tx; u.tx=u.gx; u.draw(g,an_,t_,o,y); u.tx=tx
    A_=np.asarray(c.img()).astype(float); s_=g.img(); b=sum(np.asarray(s_.filter(ImageFilter.GaussianBlur(r))).astype(float)*q for r,q in((2,.35),(6,.4),(16,.45))); im=Image.fromarray(np.clip(255-(255-A_)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
    for (k,_,_),o in zip(NM,off): im=aura(M[k],an,.12,im,c,k,o,.8)
    W.paste(im,(0,870)); W.save('/tmp/titan2.png')
