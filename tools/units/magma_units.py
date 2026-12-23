"""Defender (77), Elite (78) and Catapult (79) as magma + drill dwarves. Defender and Elite play the original clips; the catapult gets its own."""
from magma import *; from magma_buildings import bore; from skaw import write_ska,order_of
EX=os.path.join(HERE,'..','..','extracted')+'/dwarf_'; SD=((1,'_l'),(-1,'_r')); BONES=[b+s for _,s in SD for b in('shoulder','pad_1','upper_arm','lower_arm','wrist')],[b+s for _,s in SD for b in('hip','knee','ankle')]+['pelvis','spine_3','head','beard_1','beard_2','beard_3']
def limb_set(m,big,elite):
    for q,s in SD:
        u,e,w,p=[m.P(n+s) for n in('upper_arm','lower_arm','wrist','palm')]; h,k,a=[m.P(n+s) for n in('hip','knee','ankle')]
        m.b='upper_arm'+s; m.rock((u+e)/2,(.125*big,.125*big,.155*big),CRACK,11+q); lowseg(m,u,e,.11,m.b); m.b='lower_arm'+s
        if elite: m.rock((e+w)/2+[q*.01,0,0],(.145*big,.14*big,.18*big),CRACK,21+q); m.loft(e+(w-e)*.60,w+(w-e)*.05,[(0,.142*big),(1,.13*big)],TRIM,6)
        else: m.loft(e+(e-w)*.25,w+(w-e)*.2,[(0,.09*big),(.35,.145*big),(.9,.12*big)],BODY,6); m.loft(e+(w-e)*.20,e+(w-e)*.36,[(0,.152*big),(1,.152*big)],GLOW,6); m.loft(e+(w-e)*.60,w+(w-e)*.05,[(0,.146*big),(1,.13*big)],TEAM,6)
        lowseg(m,e,w,.13,m.b); m.b='wrist'+s; m.box((0,0,0),(.18*big,.17*big,.18*big),DARK,(p+(p-w)*.15,A3(1,0,0),A3(0,1,0),UP)); m.b='hip'+s; m.rock((h+k)/2+[q*.02,0,0],(.145,.145,.185),CRACK,31+q); lowseg(m,h,k,.13,m.b)
        m.b='knee'+s; m.loft(k+[0,0,.05],a-[0,0,.02],[(0,.10),(.4,.15),(1,.165)],BODY,6); m.prism([(-.09,-.11),(.09,-.11),(.07,.09),(0,.13),(-.07,.09)],.10,.18,(k+[0,0,-.02],A3(1,0,0),UP,A3(0,-1,0)),TRIM,.7); m.prism([(-.022,-.27),(.022,-.27),(.022,-.12),(-.022,-.12)],.12,.19,(k,A3(1,0,0),UP,A3(0,-1,0)),GLOW); lowseg(m,k,a,.14,m.b)
        m.b='ankle'+s; x=A3(a[0]+q*.01,a[1]-.05,0); m.prism([(.17,0),(.17,.13),(.02,.20),(-.17,.13),(-.28,.07),(-.28,0)],-.13,.13,(x,A3(0,1,0),UP,A3(1,0,0)),DARK); m.prism([(-.20,0),(-.20,.105),(-.31,.06),(-.31,0)],-.135,.135,(x,A3(0,1,0),UP,A3(1,0,0)),TRIM); lowseg(m,x+[0,.16,.08],x+[0,-.28,.06],.10,m.b)
def fbeard(m,elite):
    for i,(z,r,l) in enumerate(((1.27,.13,.21),(1.15,.105,.21),(1.03,.075,.24))):
        m.b=f'beard_{i+1}'; y=m.P(m.b)[1]-.03
        for q in(-1,0,1): m.flame((q*r*.8,y,z+.07),(q*r*(1.05 if elite else .7),y-.055,z-l),.058 if elite else .05,4,GLOW if elite or (i+q)%2==0 else CRACK)
def pad(m,elite):
    for q,s in SD:
        m.b='pad_1'+s; o=m.P(m.b)
        if elite:
            m.rock(o+[q*.09,0,.02],(.215,.20,.165),CRACK,41+q); [m.bip(o+[q*.08,y,.06],o+[q*(.16+l*.35),y*1.5,.10+l],.058,DARK,m.b,4,.3) for y,l in((-.10,.26),(.0,.36),(.11,.26))]; m.prism([(-.13,-.10),(.13,-.10),(.10,.10),(-.10,.10)],.14,.205,(o+[q*.07,0,.0],A3(0,-q,0),n_([-q*.4,0,1]),n_([q,0,.4])),TEAM,.8)
        else:
            R=.235; m.loft(o+[-q*.02,0,-.10],o+[q*.13,0,.20],[(0,R),(.35,R*1.02),(.75,R*.72),(1,R*.25)],TEAM,7); m.loft(o+[-q*.035,0,-.13],o+[0,0,-.06],[(0,R*1.1),(1,R*1.1)],TRIM,7); m.bip(o+[q*.10,0,.10],o+[q*.25,0,.44],.06,DARK,m.b,4,.3)
            for y in(-.15,0,.15): m.flame(o+[q*.12,y*.9,-.10],o+[q*.13,y,-.30-.05*(y==0)],.035,3)                                     # dripping lava
        lowseg(m,o-[q*.1,0,.1],o+[q*.2,0,.15],.2,m.b)
def defender():
    k=Skel(fig_chunks(EX+'defender/figure_dwarf_defender.drs')['skel']); m=K({n:k.bind[i][3,[0,2,1]] for n,i in k.idx.items()}); limb_set(m,1.06,False)
    m.b='pelvis'; m.loft((0,0,.60),(0,0,.86),[(0,.24),(.5,.30),(1,.30)],CRACK,7,.85); m.loft((0,0,.80),(0,0,.89),[(0,.325),(1,.325)],TRIM,8,.85); m.prism([(-.12,.82),(.12,.82),(.10,.50),(0,.42),(-.10,.50)],.25,.31,FY(),TEAM,.95); lowseg(m,(0,0,.6),(0,0,.9),.28,'pelvis')
    m.b='spine_3'; m.loft((0,.02,.84),(0,.03,1.42),[(0,.31),(.25,.40),(.62,.42),(1,.30)],BODY,8,.88); lowseg(m,(0,.02,.85),(0,.03,1.45),.4,'spine_3'); w,h,z=.19,.19,1.08; P_=[(-w,-h),(w,-h),(w,h*.35),(w*.6,h*.85),(-w*.6,h*.85),(-w,h*.35)]; fr=(A3(0,-.33,z),A3(1,0,0),UP,A3(0,-1,0)); m.prism([(a*1.22,b*1.16) for a,b in P_],-.06,.03,fr,TRIM); m.prism(P_,.02,.05,fr,GLOW); [m.prism([(x-.017,-h),(x+.017,-h),(x+.017,h*.72),(x-.017,h*.72)],.045,.09,fr,DARK) for x in(-.12,-.04,.04,.12)]
    for q in(-1,1): m.rock((q*.27,-.20,1.29),(.12,.10,.10),CRACK,60+q); m.loft((q*.20,.30,1.10),(q*.23,.36,1.70),[(0,.085),(1,.07)],DARK,6); m.loft((q*.228,.355,1.62),(q*.23,.36,1.73),[(0,.092),(1,.098)],TRIM,6,caps=(None,GLOW)); m.flame((q*.23,.36,1.70),(q*.24,.38,1.96),.07,4)
    m.box((0,.36,1.12),(.44,.18,.40),DARK); m.box((0,.46,1.12),(.28,.03,.24),CRACK); pad(m,False)
    m.b='head'; c=A3(0,-.07,1.44); fr=(c,A3(1,0,0),UP,A3(0,-1,0)); m.prism([(-.17,-.13),(.17,-.13),(.20,.05),(.14,.19),(-.14,.19),(-.20,.05)],-.15,.15,fr,BODY,.92); m.prism([(-.14,-.01),(.14,-.01),(.12,.055),(-.12,.055)],.13,.168,fr,GLOW); m.box((0,-.155,.03),(.03,.045,.11),DARK,(c,A3(1,0,0),A3(0,1,0),UP)); m.prism([(-.20,.06),(.20,.06),(.16,.13),(-.16,.13)],.12,.19,fr,TRIM); lowseg(m,c-[0,0,.15],c+[0,0,.2],.18,'head')
    for q in(-1,1): m.loft(c+[q*.15,0,.10],c+[q*.36,-.04,.20],[(0,.065),(1,.05)],TRIM,5); m.loft(c+[q*.34,-.04,.18],c+[q*.41,-.11,.47],[(0,.055),(1,.004)],TRIM,5); m.loft(c+[q*.27,-.023,.158],c+[q*.31,-.03,.178],[(0,.066),(1,.064)],GLOW,5)
    m.prism([(-.13,.17),(-.02,.30),(.13,.26),(.17,.14)],-.025,.025,(c,A3(0,1,0),UP,A3(1,0,0)),TEAM); fbeard(m,False); fig_drrs(m,k,UD+'/figure_realm_magmadefender.drs',BONES,fig_chunks(EX+'defender/figure_dwarf_defender.drs')['skel'])
    s=K(); c=A3(.12,-.03,0); s.loft(c,c+UP*.10,[(0,.61),(1,.59)],BODY,12,hint=(0,1,0)); s.loft(c+UP*.09,c+UP*.13,[(0,.61),(1,.61)],TRIM,12,hint=(0,1,0),caps=(None,DARK)); s.loft(c+UP*.12,c+UP*.145,[(0,.54),(1,.54)],DARK,12,hint=(0,1,0),caps=(None,LAVA)); s.teeth(c+UP*.08,.60,12,(0,0,1),.055,.13,DARK)          # tunnel borer over a lava face
    for i in range(3):
        a=2*np.pi/3*i+.5; d=A3(np.cos(a),np.sin(a),0); s.box((0,0,0),(.46,.11,.08),TRIM,(c+d*.33+UP*.16,d,A3(-d[1],d[0],0),UP)); [s.bip(c+d*r+UP*.17,c+d*r+UP*.33,.06,DARK,'b',3,.3) for r in(.28,.46)]; a+=np.pi/3; s.prism([(.17,-.07),(.44,-.17),(.44,.17),(.17,.07)],.12,.185,(c,A3(np.cos(a),np.sin(a),0),A3(-np.sin(a),np.cos(a),0),UP),TEAM)
    s.loft(c+UP*.12,c+UP*.44,[(0,.17),(.35,.14),(1,.01)],TRIM,7,hint=(0,1,0)); [s.bip(c+UP*(.18+.05*i)+A3(np.cos(i*1.9),np.sin(i*1.9),0)*(.12-.02*i),c+UP*(.20+.05*i)+A3(np.cos(i*1.9),np.sin(i*1.9),0)*(.20-.025*i),.03,GLOW,'b',3,.35) for i in range(5)]; lowseg(s,c+A3(0,-.6,.05),c+A3(0,.6,.05),.5,'b'); stat(s,UD+'/weapon_realm_magmashield.drs')
    s=K(); y=-.86; s.loft((0,.28,0),(0,y,0),[(0,.036),(1,.036)],DARK,5); s.loft((0,.24,0),(0,.34,0),[(0,.05),(1,.05)],TRIM,5); s.box((0,y,0),(.40,.27,.25),BODY); [(s.box((q*.215,y,0),(.07,.31,.29),TRIM),s.box((q*.265,y,0),(.06,.25,.23),GLOW)) for q in(-1,1)]; [s.box((0,y,q*.13),(.24,.20,.03),CRACK) for q in(-1,1)]; s.box((0,y-.16,0),(.13,.07,.13),TRIM); [s.loft((q*.05,y+.10,q*.10),(q*.05,.0,q*.06),[(0,.028),(1,.028)],TRIM,4) for q in(-1,1)]; lowseg(s,(-.25,y,0),(.25,y,0),.15,'b'); stat(s,UD+'/weapon_realm_magmahammer.drs')
def elite():
    k=Skel(fig_chunks(EX+'elite/figure_dwarf_elite.drs')['skel']); m=K({n:k.bind[i][3,[0,2,1]] for n,i in k.idx.items()}); limb_set(m,1.0,True)
    m.b='pelvis'; m.loft((0,0,.60),(0,0,.84),[(0,.20),(.5,.27),(1,.26)],CRACK,7,.85); m.loft((0,0,.78),(0,0,.86),[(0,.285),(1,.285)],TRIM,8,.85); m.prism([(-.12,.80),(.12,.80),(.09,.46),(0,.38),(-.09,.46)],.23,.28,FY(),TEAM,.95); [m.prism([(-.10,.78),(.10,.78),(.08,.52),(-.08,.52)],.0,.05,(A3(q*.27,0,0),A3(0,1,0),UP,A3(q,0,0)),TEAM,.95) for q in(-1,1)]; lowseg(m,(0,0,.6),(0,0,.86),.26,'pelvis')
    m.b='spine_3'; m.rock((0,.02,1.08),(.38,.30,.35),CRACK,3); m.rock((0,-.24,1.06),(.15,.10,.19),GLOW,5,.12); [m.rock((q*.19,-.20,1.21),(.16,.11,.13),CRACK,6+q) for q in(-1,1)]; [m.prism([(-.035,-.30),(.035,-.30),(.035,.36),(-.035,.36)],.31,.36,(A3(q*.19,0,1.08),n_([1,0,-q*.25]),n_([q*.25,0,1]),A3(0,-1,0)),TRIM) for q in(-1,1)]; lowseg(m,(0,.02,.8),(0,.03,1.42),.37,'spine_3')
    m.box((0,.33,1.14),(.36,.16,.36),DARK); m.box((0,.42,1.14),(.22,.03,.22),LAVA); [(m.loft((q*.15,.33,1.20),(q*.17,.38,1.60),[(0,.075),(1,.062)],DARK,6),m.loft((q*.168,.375,1.54),(q*.17,.38,1.63),[(0,.082),(1,.088)],TRIM,6,caps=(None,GLOW)),m.flame((q*.17,.38,1.60),(q*.18,.40,1.84),.06,4)) for q in(-1,1)]; [m.bip((0,.26-.0*i,1.40-.16*i),(0,.50,1.52-.16*i),.05,DARK,'spine_3',4,.3) for i in range(1)]; pad(m,True)
    m.b='head'; c=A3(0,-.08,1.42); fr=(c,A3(1,0,0),UP,A3(0,-1,0)); m.rock(c+[0,.02,.02],(.17,.17,.19),CRACK,8,.1); [m.prism([(q*.025,.015),(q*.135,.06),(q*.115,-.005),(q*.035,-.02)],.13,.195,fr,GLOW) for q in(-1,1)]; m.prism([(-.17,.065),(.17,.065),(.10,.125),(-.10,.125)],.10,.20,fr,DARK); lowseg(m,c-[0,0,.15],c+[0,0,.4],.17,'head')
    for a,l in((-.10,.27),(-.03,.40),(.05,.45),(.13,.34)): m.flame(c+[0,a,.10],c+[0,a+.13,.12+l],.066)
    for q in(-1,1): m.flame(c+[q*.08,.02,.12],c+[q*.18,.15,.38],.054); m.bip(c+[q*.14,0,.08],c+[q*.34,-.02,.36],.048,DARK,'head',4,.3)
    fbeard(m,True); fig_drrs(m,k,UD+'/figure_realm_magmaelite.drs',BONES,fig_chunks(EX+'elite/figure_dwarf_elite.drs')['skel'])
    s=K(); z=(A3(0,0,0),A3(1,0,0),A3(0,1,0),UP); s.loft((0,.34,0),(0,-.72,0),[(0,.032),(1,.032)],DARK,5); s.loft((0,.30,0),(0,.40,0),[(0,.04),(1,.05)],TRIM,5); P_=[(.05,-.40),(-.10,-.32),(-.33,-.43),(-.42,-.62),(-.33,-.83),(-.08,-.92),(.05,-.84)]                 # chain saw axe with burning teeth, blade on -x
    s.prism(P_,-.045,.045,z,BODY,.96); s.prism([(a*.62-.05,(b+.62)*.62-.62) for a,b in P_],-.066,.066,z,CRACK); L_=[np.array(P_[i],float) for i in(1,2,3,4,5)]
    for a,b in zip(L_,L_[1:]):
        d=b-a; n=np.array([d[1],-d[0]])/np.linalg.norm(d); n=n if n@(a-np.array([0,-.62]))>0 else -n
        for t in(.14,.62): c=a+d*t; s.bip((*(c-n*.02),0),(*(c+n*.13+d*.16),0),.062,GLOW,'b',4,.3)
    s.prism([(.05,-.68),(.05,-.50),(.21,-.59)],-.03,.03,z,GLOW); s.loft((.03,-.36,0),(.03,-.12,0),[(0,.068),(1,.068)],TRIM,6); s.box((.10,-.24,0),(.08,.12,.08),BODY); lowseg(s,(-.05,-.35,0),(-.1,-.9,0),.2,'b'); stat(s,UD+'/weapon_realm_magmasaw.drs')
# ---------------------------------------------------------------- catapult
CS=EX+'onager/figure_dwarf_onager.drs'; PIT=.23; WR=.40; BAR=A3(0,.40,1.12); EL=52; DP=A3(0,-1.62,.60); WH={'wheel_front_1_r':(-.92,-.98),'wheel_front_1_l':(.92,-.98),'wheel_rear_1_r':(-.92,1.18),'wheel_rear_1_l':(.92,1.18)}; BOT,TOP='glas_1','shield_1'; LEN=1.85
dirb=lambda e:A3(0,-np.cos(np.radians(e)),np.sin(np.radians(e)))
def cskel():
    raw=bytearray(fig_chunks(CS)['skel']); s=Skel(bytes(raw)); P=dict.fromkeys(s.name,A3(0,0,0)); P['root']=A3(0,0,.5); P['throwing_arm_1']=BAR; P['throwing_arm_attatchment_stone']=BAR+dirb(EL)*LEN; P['lever_1']=DP; P['catapult_top']=A3(0,1.32,1.60); [P.__setitem__(b,A3(x,y,WR+.04)) for b,(x,y) in WH.items()]
    for i,n in enumerate(s.name):
        q=P[n][[0,2,1]]
        for r,v in enumerate(((1,0,0),(0,1,0),(0,0,1),-q)): struct.pack_into('<3f',raw,12+64*i+16*r,*v)
    return bytes(raw)
def cat_body(m,wreck=False):
    m.b='root'; d=dirb(EL)
    for q in(-1,1):
        x=q*.92; P_=[(-1.50,.36),(-1.30,.03),(1.50,.03),(1.70,.36),(1.52,.72),(-1.32,.72)]; m.prism(P_,-.17,.17,(A3(x,0,0),A3(0,1,0),UP,A3(1,0,0)),DARK); m.prism([(-1.58,.74),(1.72,.74),(1.50,.90),(-1.40,.90)],-.27,.25,(A3(x,0,0),A3(0,1,0),UP,A3(q,0,0)),BODY); m.prism([(-.62,.30),(.82,.30),(.70,.78),(-.50,.78)],.16,.27,(A3(x,0,0),A3(0,1,0),UP,A3(q,0,0)),TEAM,.95); [m.prism([(y-.09,.38),(y+.09,.38),(y+.09,.70),(y-.09,.70)],.26,.29,(A3(x,0,0),A3(0,1,0),UP,A3(q,0,0)),GLOW) for y in(-.36,.10,.56)]
    m.prism([(-1.42,.32),(-1.70,.62),(-1.12,1.02),(1.42,1.05),(1.66,.70),(1.55,.32)],-.74,.74,FX(),BODY); m.prism([(-.50,-.18),(.50,-.18),(.42,.18),(-.42,.18)],0,.07,(A3(0,-1.43,.84),A3(1,0,0),n_([0,.58,.4]),n_([0,-.4,.58])),CRACK,.95);
    [m.prism([(-1.30,-.17),(1.34,-.17),(1.34,.17),(-1.30,.17)],0,.035,(A3(q*.94,0,.895),A3(0,1,0),A3(q,0,0),UP),CRACK,.97) for q in(-1,1)]; m.prism([(-.60,-1.02),(.60,-1.02),(.60,-.28),(-.60,-.28)],1.0,1.055,(A3(0,0,0),A3(1,0,0),A3(0,1,0),UP),LAVA,.95)   # lava channels on the deck
    m.loft((0,.40,1.0),(0,.40,1.14),[(0,.60),(1,.55)],TRIM,8); [m.box((q*.56,.40,1.30),(.17,.66,.72),DARK,None,.8) for q in(-1,1)]; [m.loft((q*.64,.40,1.42),(q*.68,.40,1.42),[(0,.17),(1,.15)],GLOW,6,hint=(0,0,1)) for q in(-1,1)]
    m.loft((0,1.32,.95),(0,1.34,1.50),[(0,.44),(.7,.52),(1,.52)],BODY,8); m.loft((0,1.34,1.44),(0,1.34,1.58),[(0,.57),(1,.57)],TRIM,8,caps=(None,LAVA)); [m.rock((x,1.34+y,1.60),(.13,.13,.09),CRACK,i) for i,(x,y) in enumerate(((.18,.12),(-.20,-.06)))]; [m.flame((np.sin(a)*.53,1.34-np.cos(a)*.53,1.50),(np.sin(a)*.60,1.34-np.cos(a)*.60,1.50-l),.07,4) for a,l in((.5,.42),(-.6,.55),(2.4,.5),(-2.2,.38))]
    [(m.loft((q*.60,1.55,.95),(q*.62,1.62,2.0),[(0,.12),(1,.095)],DARK,6),m.loft((q*.618,1.61,1.92),(q*.62,1.62,2.06),[(0,.125),(1,.13)],TRIM,6,caps=(None,GLOW))) for q in(-1,1)]; m.loft((0,-1.40,.60),(0,-1.64,.60),[(0,.56),(1,.52)],DARK,8,hint=(0,0,1)); m.loft((0,-1.62,.60),(0,-1.70,.60),[(0,.50),(1,.48)],GLOW,8,hint=(0,0,1)); lowseg(m,(0,-1.5,.6),(0,1.6,.8),.9,'root')
    for q in(-1,1):
        for b,(x,y) in WH.items():
            if x*q<0: continue
            m.b='root' if wreck else b; c=A3(x,y,WR+.04); m.loft(c-[q*.20,0,0],c+[q*.24,0,0],[(0,WR),(1,WR)],BODY,9,hint=(0,0,1)); m.loft(c+[q*.23,0,0],c+[q*.27,0,0],[(0,WR*.80),(1,WR*.76)],CRACK,9,hint=(0,0,1)); m.loft(c+[q*.26,0,0],c+[q*.34,0,0],[(0,.13),(1,.10)],TRIM,6,hint=(0,0,1))
    for b,z,n in((BOT,.02,11),(TOP,.735,0)): m.b='root' if wreck else b; [m.box((q*.92,-1.22+i*PIT,z),(.40,.10,.05),TRIM) for q in(-1,1) for i in range(n)]
def barrel(m,b,o,d,cold=False):
    m.b=b; R=.42; m.loft(o-d*.38,o+d*LEN,[(0,R*.75),(.14,R*1.15),(.42,R*1.08),(.47,R*.84),(.86,R*.84),(.88,R*1.10),(1,R*1.10)],BODY,9,hint=(1,0,0),caps=(None,DARK)); m.loft(o+d*(LEN-.02),o+d*(LEN+.015),[(0,R*.90),(1,R*.86)],DARK if cold else GLOW,9,hint=(1,0,0)); [m.loft(o+d*t,o+d*(t+.10),[(0,R*r),(1,R*r)],mt,9,hint=(1,0,0)) for t,r,mt in((.22,1.22,TRIM),(.58,1.18,TRIM),(1.02,.92,GLOW),(1.26,.92,GLOW))]; lowseg(m,o,o+d*LEN,.4,b)
def catapult():
    raw=cskel(); k=Skel(raw); m=K({n:k.bind[i][3,[0,2,1]] for n,i in k.idx.items()},1.2); cat_body(m); barrel(m,'throwing_arm_1',BAR,dirb(EL)); m.b='throwing_arm_attatchment_stone'; m.rock(BAR+dirb(EL)*(LEN+.10),(.31,.31,.31),CRACK,9,.12); m.b='lever_1'; bore(m,DP,(0,-1,-.06),.48,1.10,14); fig_drrs(m,k,UD+'/figure_realm_magmamortar.drs',[k.name],raw)
    w=K(None,1.2); cat_body(w,True); w.V=[v@np.array([[1,0,0],[0,.985,.17],[0,-.17,.985]])+A3(0,.1,-.10) for v in w.V]; w.V=[A3(v[0],v[1],max(v[2],.0)) for v in w.V]; barrel(w,'root',A3(1.25,.2,.42),n_([.35,-1,.02]),True); w.b='root'; w.B=['b']*len(w.B); [w.rock((x,y,.12),(.24,.22,.18),CRACK,i+5,.2) for i,(x,y) in enumerate(((-1.5,-.8),(-1.35,.9),(.4,-2.2),(1.7,1.3)))]; w.lV=[];w.lF=[];w.lB=[]; w.B=['b']*len(w.B); w.b='b'
    write_building(w,'x',out=UD+'/figure_realm_magmamortar_die.drs',src=EX+'onager/figure_dwarf_onager_die.drs',tex=UT)
    s=K(); s.rock((0,0,0),(.34,.36,.34),CRACK,9,.14); s.lV=[]; lowseg(s,(0,-.3,0),(0,.3,0),.25,'b'); stat(s,UD+'/fx/ME_RealmMagma_Boulder.drs','TX_RealmMagma_Boulder_col','TX_RealmMagma_Boulder_spec'); clips(k)
def clips(k):
    from scipy.spatial.transform import Rotation as Ro; ID=k.idx; piv=k.bind[:,3,:3].copy(); O_={h:t for h,t in ()}; od=order_of(rd(EX+'onager/figure_dwarf_onager_shoot.ska')); R=lambda ax,d:Ro.from_rotvec(np.radians(d)*np.asarray(ax,float)).as_matrix().T; sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1)); s2=2*np.pi
    UPX=1 if (A3(0,0,-1.)@R((1,0,0),10))[1]>0 else -1; ROLL=1 if (A3(0,-1.,0)@R((1,0,0),10))[2]>0 else -1; dax=n_([0,-.06,-1])                                      # drill axis in game coords
    def pose(el=0,wheel=0,drill=0,rec=0,stone=0,scale=1,hull=(0,0,0),pitch=0,roll=0,link=0):
        """el: extra elevation; rec: barrel recoil; stone: boulder shift along the barrel (negative = inside)"""
        L=[[piv[i]-(piv[k.par[i]] if k.par[i]>=0 else 0),np.eye(3)] for i in range(k.n)]; d=dirb(EL)[[0,2,1]]; L[0]=[piv[0]+np.array(hull,float),R((1,0,0),UPX*pitch)@R((0,0,1),roll)]
        for b in WH: L[ID[b]][1]=R((1,0,0),ROLL*wheel)
        L[ID['lever_1']][1]=R(dax,drill); a=ID['throwing_arm_1']; L[a][0]=L[a][0]-d*rec; L[a][1]=R((1,0,0),UPX*el); b=ID['throwing_arm_attatchment_stone']; L[b][0]=L[b][0]+d*stone; L[ID[BOT]][0]=L[ID[BOT]][0]+np.array([0,0,link]); L[ID[TOP]][0]=L[ID[TOP]][0]-np.array([0,0,link]); return L
    def clip(name,f,dur,n,loop,step=0):
        ts=np.linspace(0,.9995 if loop else 1,n); PP=[f(t) for t in ts]; tr={}
        for i in range(k.n):
            p=np.array([np.r_[q[i][0],1] for q in PP]); r=np.array([Ro.from_matrix(q[i][1]).as_quat() for q in PP])
            for j in range(1,n):
                if r[j]@r[j-1]<0: r[j]*=-1
            for ty,v in((0,p),(1,r)): tr[(k.hash[i],ty)]=(np.zeros(1),v[:1]) if np.abs(v-v[0]).max()<1e-6 else (ts,v,np.gradient(v,ts,axis=0,edge_order=2))
        if step:
            for b,s in((BOT,1),):
                i=ID[b]; e=.0012; base=piv[i]-piv[0]; T_,V_,D_=[],[],[]
                for q in range(step):
                    for x,o in((q/step,0),((q+1)/step-e,PIT*(1-e*step))): T_.append(x); V_.append(np.r_[base+[0,0,s*o],1]); D_.append([0,0,s*PIT*step,0])
                tr[(k.hash[i],0)]=(T_,V_,D_)
        assert set(od)==set(tr); f_=f'{UD}/figure_realm_magmamortar_{name}.ska'; write_ska(f_,od,tr,dur,loop); a=Anim(rd(f_)); print(name,round(a.dur,2),a.rep,os.path.getsize(f_))
    idle=lambda t:pose(el=2.0*np.sin(s2*t),drill=720*t,hull=(0,.004*np.sin(s2*13*t),0)); run=lambda t:pose(wheel=320*t,drill=1440*t,hull=(0,.012*np.sin(s2*4*t),0),pitch=.7*np.sin(s2*4*t+1),roll=.5*np.sin(s2*2*t))
    def aim(t): b=sm(t/.35); q=sm((t-.55)/.38); return pose(el=9*b-3*q,drill=900*t,stone=-.30*q,hull=(0,-.02*q,.05*q),pitch=1.5*q)                                                    # charge: barrel up, boulder pulled in
    def shoot(t):
        s=t*1.0417; r=np.exp(-s/.16)*np.cos(s*7); st=-1.7 if s<.55 else -1.7+1.7*sm((s-.55)/.42); return pose(el=6-6*sm((s-.45)/.5)+5*r,rec=.42*np.exp(-s/.20),stone=st,drill=360*t,pitch=3.5*r,hull=(0,0,.16*np.exp(-s/.22)))
    clip('idle',idle,4.0,65,1); clip('run',run,2.0,49,1,10); clip('aim',aim,2.4583,33,0); clip('shoot',shoot,1.0417,33,0); [clip(f'hit{i}',lambda t,q=q:pose(roll=q*3*np.sin(np.pi*t),pitch=1.5*np.sin(np.pi*t)),.4167,7,0) for i,q in((1,1),(2,-1))]
if __name__=='__main__': os.makedirs(UD+'/fx',exist_ok=True); defender(); elite(); catapult()
