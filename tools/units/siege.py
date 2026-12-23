"""Realm Defender (blast shield, power hammer) and Realm Elite (breacher with two chain saws): dwarves in heavy siege suits. Original dwarf skeletons and clips."""
from mil import *; import sys; SD_=EX+'dwarf_defender/figure_dwarf_defender.drs'; SE_=EX+'dwarf_elite/figure_dwarf_elite.drs'; GL=(255,140,40)
def colours(): pal(hull=(112,108,106),dark=(40,38,38),glow=GL,orng=(204,146,32),steel=(142,140,138),acc=(124,62,36),sp=(38,34,36,74,30))
def disc(m,c,n,r,h,b,mt,cap=None,k=8,t=.9): c=np.asarray(c,float); n=nrm(n); m.rod(c,c+n*h,r,b,mt,k,r1=r*t,caps=(None,mt if cap is None else cap))
def legs(m,g=1.):
    h,k,a_,b_=[n+'_r' for n in('hip','knee','ankle','ball')]; hp,kn,an=J[h],J[k],J[a_]; f,L=seg(h,k); out=f[2] if f[2][0]<0 else -f[2]
    m.tube(hp+A3(.02,0,.06),kn,[(0,.12*g,.13*g),(1,.10*g,.11*g)],h,DARK,8); m.tube(hp+A3(0,0,.04),kn,[(.10,.125*g,.135*g),(.24,.152*g,.160*g,.006),(.66,.148*g,.156*g,.008),(.88,.115*g,.122*g,.004)],h,HULL,10,seam=(2,)); m.plate([(-.085,.0),(.085,.0),(.095,.11),(.045,.21),(-.045,.21),(-.095,.11)],f[0]+out*.135*g,f[1],f[3],out,h,TEAM,.035)
    m.rod(kn+[.10*g,0,0],kn+[-.12*g,0,0],.082*g,k,ORNG,8); spindle(m,kn+A3(0,-.03,.13),kn+A3(-.005,-.02,-.12),.100*g,.075,.085*g,k,HULL,8); f,L=seg(k,a_); out=f[2] if f[2][0]<0 else -f[2]
    m.tube(kn,an,[(.06,.100*g,.108*g),(.24,.136*g,.142*g),(.72,.160*g,.166*g),(1.02,.150*g,.156*g)],k,HULL,10,seam=(2,),caps=(None,DARK)); m.plate([(-.018,.08),(.018,.08),(.018,.24),(-.018,.24)],f[0]+out*.146*g,f[1],f[3],out,k,GLOW,.020,det=None); m.plate([(-.060,-.10),(.060,-.10),(.070,.03),(.040,.09),(-.040,.09),(-.070,.03)],f[0]+f[1]*.150*g+f[3]*.20,f[2],-f[3],f[1],k,ORNG,.030,det='haz')
    x=an[0]-.01; foot(m,x,[(.245,.090*g,.120),(.200,.120*g,.190),(.09,.140*g,.235),(-.03,.142*g,.185),(-.09,.142*g,.140)],a_,HULL,(HULL,None),seam=(2,)); foot(m,x,[(-.082,.146*g,.142),(-.17,.148*g,.122),(-.25,.128*g,.090),(-.295,.080*g,.050)],b_,DARK,(None,DARK)); foot(m,x,[(.235,.130*g,.032),(-.085,.156*g,.032)],a_,DARK,(DARK,None),low=False)
def arms(m,g=1.,elite=False):
    s,u,l,w=[n+'_r' for n in('shoulder','upper_arm','lower_arm','wrist')]; U,E_,Wr=J[u],J[l],J[w]
    m.tube(U+A3(.08,0,.02),E_,[(0,.10*g,.11*g),(1,.088*g,.095*g)],u,DARK,8); m.tube(U,E_,[(.42,.100*g,.106*g),(.54,.122*g,.128*g),(.86,.118*g,.124*g),(.96,.092*g,.098*g)],u,ACC if not elite else HULL,8); m.rod(E_+[0,-.115*g,0],E_+[0,.115*g,0],.088*g,l,ORNG,8)
    f,L=seg(l,w); out=f[2] if f[2][0]<0 else -f[2]; m.tube(E_,Wr,[(.02,.100*g,.105*g),(.22,.138*g,.145*g),(.70,.150*g,.156*g),(.98,.128*g,.134*g),(1.12,.10*g,.105*g)],l,HULL,10,seam=(2,3),caps=(DARK,DARK)); m.plate([(-.080,.02),(.080,.02),(.090,.12),(.050,.19),(-.050,.19),(-.090,.12)],f[0]+out*.138*g,f[1],f[3],out,l,TEAM,.036); m.plate([(-.055,.055),(.055,.055),(.055,.080),(-.055,.080)],f[0]+out*.168*g,f[1],f[3],out,l,GLOW,.012,det=None)
    if elite: [m.rod(f[0]-out*.10*g+f[1]*z+f[3]*-.04,f[0]-out*.13*g+f[1]*z+f[3]*.20,.026,l,STEEL,6) for z in(-.07,.07)]
    p=J['palm_r']; d=nrm(p-Wr); m.tube(Wr-d*.02,p+d*.09,[(0,.085*g,.09*g),(.3,.100*g,.115*g),(.8,.095*g,.110*g),(1,.07*g,.085*g)],w,DARK,8,3.2,caps=(None,DARK)); f2,_=seg(w,'palm_r'); ou=f2[2] if f2[2][0]<0 else -f2[2]; m.plate([(-.075,.03),(.075,.03),(.070,.14),(-.070,.14)],f2[0]+ou*.085*g,f2[1],f2[3],ou,w,ORNG,.028,det=None)
def beard(m,hoses=False):
    """steel beard: three plates on the beard bones, glowing gaps; the breacher gets breathing hoses instead"""
    for i,(z0,z1,w0,w1,d) in enumerate(((1.330,1.215,.125,.118,.050),(1.235,1.100,.105,.082,.046),(1.120,.955,.070,.010,.040))):
        b=f'beard_{i+1}'; y=(-.300,-.372,-.392)[i]
        if hoses:
            for q in(-1,0,1): (m.rod((q*(.060+.085*i),y,z0),(q*(.060+.085*(i+1)),y-.010,z1),.036-.003*i,b,DARK if i%2 else ACC,6),m.rod((q*(.060+.085*(i+.8)),y-.008,z1+.026),(q*(.060+.085*(i+1)),y-.010,z1),.044-.003*i,b,ORNG,6)) if q else 0
        else: m.shell([[(q[0],y+q[1]-o,z) for q in oval(w_,d_,8,3.2)] for z,w_,d_,o in((z0,w0*.92,d*.8,0),(z0-.02,w0,d,0),((z0+z1)/2,(w0+w1)/2,d,.008),(z1,w1,d*.75,.012))],b,(HULL,STEEL,HULL)[i],(DARK,GLOW if i<2 else None)); m.box((0,y-d-.006,(z0+z1)/2+.01),(.030,.022,(z0-z1)*.55),b,ORNG,.0,low=False)
def pack(m,b,stacks,g=1.):
    m.vert([(.86,.21,.10,.285),(.93,.26,.15,.295),(1.24,.27,.16,.290),(1.34,.20,.11,.265)],b,ACC,n=10,p=3.2,seam=(1,2),caps=(DARK,DARK)); m.shell([[(q[0],y,1.09+q[1]) for q in oval(r,r,10,2.)] for y,r in((.42,.135),(.475,.120))],b,ORNG,(None,DARK)); m.shell([[(q[0],y,1.09+q[1]) for q in oval(r,r,8,2.)] for y,r in((.465,.085),(.488,.078))],b,GLOW,(None,GLOW)); [m.box((0,.492,1.09+z),(.20,.018,.020),b,DARK,.0,low=False) for z in(-.035,.035)]
    for x,y,h,r in stacks: m.tube((x,y,1.16),(x*1.06,y+.03,h),[(0,r,r),(.80,r*.92,r*.92),(.82,r*1.22,r*1.22),(.95,r*1.22,r*1.22),(1,r*.95,r*.95)],b,[DARK,STEEL,STEEL,STEEL],8,2.,(0,-1,0),(None,GLOW))
def defender_c(m):
    P,T_,H='pelvis','spine_3','head'
    m.vert([(.56,.17,.15,.01),(.64,.25,.20,.01),(.80,.28,.23,.01),(.90,.27,.22,.01)],P,DARK,n=10,caps=(DARK,None)); m.vert([(.725,.300,.250,.01),(.745,.325,.270,.01),(.835,.325,.270,.01),(.855,.300,.250,.01)],P,ORNG,n=12,crease=30); disc(m,(0,-.255,.79),(0,-1,0),.080,.045,P,HULL,DARK); disc(m,(0,-.295,.79),(0,-1,0),.045,.016,P,GLOW)
    m.plate([(-.115,.0),(.115,.0),(.130,-.12),(.075,-.30),(0,-.35),(-.075,-.30),(-.130,-.12)],(0,-.262,.735),(1,0,0),(0,-.10,1),(0,-1,-.1),P,TEAM,.035); m.plate([(-.12,.0),(.12,.0),(.13,-.14),(.07,-.28),(-.07,-.28),(-.13,-.14)],(0,.262,.735),(1,0,0),(0,.10,1),(0,1,-.1),P,ACC,.03)
    # barrel chest with furnace grille and hazard belly plate
    m.vert([(.84,.26,.21,.01),(.90,.36,.295,.0),(1.06,.425,.345,-.005),(1.22,.420,.330,.0),(1.34,.33,.265,.01),(1.42,.21,.19,.01)],T_,HULL,n=14,p=2.7,seam=(1,3),caps=(DARK,DARK))
    fr=dict(X=(1,0,0),Z=(0,.0,1)); m.plate([(-.20,-.17),(.20,-.17),(.23,-.02),(.17,.15),(-.17,.15),(-.23,-.02)],(0,-.325,1.055),(1,0,0),UPz,(0,-1,.04),T_,ORNG,.055,cham=.03,det=None); m.plate([(-.145,-.115),(.145,-.115),(.165,-.015),(.125,.100),(-.125,.100),(-.165,-.015)],(0,-.375,1.057),(1,0,0),UPz,(0,-1,.04),T_,GLOW,.012,det=None,s1=1.); [m.box((0,-.394,1.057+z),(.30-.1*abs(z)*4,.030,.024),T_,DARK,.0,low=False) for z in(-.075,-.025,.025,.072)]
    for q in(-1,1): m.plate([(-.09,.07),(.11,.05),(.11,-.05),(.03,-.09),(-.07,-.05)] if q>0 else [(.09,.07),(-.11,.05),(-.11,-.05),(-.03,-.09),(.07,-.05)],(q*.235,-.225,1.305),(1,0,0),UPz,nrm([q*.5,-1,.55]),T_,TEAM,.04); m.path([(q*.24,-.33,.98),(q*.33,-.27,.90),(q*.34,-.10,.84),(q*.28,.16,.90)],.034,T_,DARK,6); m.rod((q*.285,-.30,.945),(q*.325,-.275,.905),.045,T_,ORNG,6)
    m.vert([(1.34,.27,.24,-.01),(1.40,.285,.255,-.01),(1.46,.25,.225,-.01)],T_,ACC,n=12); pack(m,T_,((.17,.30,1.86,.062),(-.17,.30,1.86,.062)))
    # helmet: heavy dome, slit, brow, side lamps, crest, short horns
    m.vert([(1.33,.140,.155,-.075),(1.38,.185,.200,-.080),(1.48,.200,.212,-.080),(1.57,.175,.188,-.070),(1.635,.110,.120,-.060),(1.655,.03,.035,-.055)],H,HULL,n=12,p=2.5,seam=(3,),caps=(DARK,HULL)); P_=[[(np.sin(t)*R,-.080-np.cos(t)*R*1.06,z) for t in np.radians(np.linspace(-58,58,7))] for z,R in((1.418,.190),(1.434,.214),(1.476,.216),(1.492,.194))]; m.sheet(P_,H,GLOW,.012,away=(0,0,1.45),rim=DARK,mats=lambda k:GLOW if k[0]==1 else DARK)
    m.box((0,-.305,1.452),(.030,.022,.085),H,DARK,.0,low=False); m.plate([(-.175,.0),(.175,.0),(.120,.080),(-.120,.080)],(0,-.262,1.497),(1,0,0),(0,.55,1),(0,-1,.55),H,ORNG,.035,det=None); m.shell([[(q[0]*k,y,1.358+q[1]*k) for q in oval(.110,.050,8,3.)] for y,k in((-.22,1.05),(-.300,1.),(-.325,.8))],H,DARK,(None,DARK),det=(None,'vent'))
    m.prism([(-.23,1.60),(-.14,1.70),(.04,1.70),(.11,1.58),(-.05,1.64)],-.028,.028,fx(),H,TEAM,.0); [(disc(m,(q*.180,-.075,1.475),(q,0,.1),.070,.045,H,ORNG,DARK),m.tube((q*.215,-.075,1.485),(q*.330,-.150,1.690),[(0,.040,.040),(.35,.046,.046),(1,.004,.004)],H,STEEL,6,2.)) for q in(-1,1)]; beard(m)
def defender_r(m):
    legs(m,1.); arms(m,1.); b='pad_1_r'; o=J[b]; dome(m,o+A3(.02,0,-.06),(-.42,0,1),(-1,0,-.25),(.275,.265,.235),b,HULL,0,84,-150,150,5,11,.035,seam=(3,)); dome(m,o+A3(.02,0,-.11),(-.52,0,1),(-1,0,-.25),(.300,.285,.245),b,TEAM,58,96,-118,118,3,9,.030,rim=ORNG); n=nrm([-.62,0,1]); disc(m,o+A3(.02,0,-.06)+n*.215,n,.070,.045,b,ORNG,DARK); m.tube(o+A3(.02,0,-.06)+n*.24,o+A3(.02,0,-.06)+n*.44,[(0,.045,.045),(1,.004,.004)],b,STEEL,6,2.)
S_D=nrm([.64,.76,0]); S_E=nrm([-.76,.64,0]); S_C=A3(.13,-.02,.115)
def shield(m,b='palm_r'):
    """curved blast shield. outside +z, long axis along S_D (hangs down in the idle pose), viewing slit near the top"""
    R=.62; pt=lambda e,d,dr=0:S_C+S_D*d+S_E*(np.sin(e)*(R+dr))+UPz*(np.cos(e)*(R+dr)-R+.075); w=np.radians(np.linspace(-41,41,7)); lv=((-.66,.80),(-.56,1.),(-.42,1.),(-.30,1.),(.30,1.),(.52,1.),(.66,.72)); P_=[[pt(e*k,d) for e in w] for d,k in lv]
    m.sheet(P_,b,HULL,.050,away=S_C-UPz*.3,rim=ORNG,back=True,mats=lambda k:{0:ORNG,1:HULL,2:(GLOW if 1<=k[1]<=4 else HULL),3:HULL,4:HULL,5:ORNG}[k[0]],seam=(1,4,5)); L=[A3(0,0,0),(S_C+S_D*-.66+S_E*-.4)]
    P2=[[pt(e,d,.035) for e in np.radians(np.linspace(-30,30,5))] for d in(-.17,.24)]; m.sheet(P2,b,TEAM,.035,away=S_C-UPz*.3,rim=DARK); m.plate([(-.20,-.055),(.20,-.055),(.20,.055),(-.20,.055)],S_C+S_D*.40+UPz*.060,S_E,S_D,UPz,b,ORNG,.045,det='haz',s1=.96)
    c=pt(0,.035,.03); disc(m,c,UPz,.125,.050,b,ORNG,DARK,10); disc(m,c+UPz*.045,UPz,.072,.035,b,STEEL,ACC,8); [disc(m,pt(np.radians(e),d,.0),UPz,.026,.022,b,STEEL,None,6) for e in(-36,36) for d in(-.47,-.10,.22,.44)]; [m.box((0,0,0),(.050,.040,.13),b,DARK,.0,fr=(pt(0,-.32,.012)+S_E*x,S_E,UPz,S_D),low=False) for x in(-.115,.115)]
    m._low([np.array([pt(e,-.6),pt(0,-.6),pt(-e,-.6),pt(-e,-.6)-UPz*.08,pt(e,-.6)-UPz*.08]) if 0 else np.array([pt(e,d,o) for e,o in((-.7,0),(0,0),(.7,0),(.7,-.08),(-.7,-.08))]) for d in(-.6,.6)],b)
def hammer(m,b='palm_r'):
    """power hammer: piston head at y=-.86, energy cell in the shaft"""
    z=(0,0,1); m.tube((0,.26,0),(0,-.66,0),[(0,.036,.036),(1,.036,.036)],b,DARK,6,2.,z); m.tube((0,.36,0),(0,.20,0),[(0,.030,.030),(.3,.060,.060),(1,.044,.044)],b,ORNG,8,2.,z,(ORNG,None)); m.tube((0,-.18,0),(0,-.50,0),[(0,.042,.042),(.15,.062,.062),(.85,.062,.062),(1,.042,.042)],b,[ORNG,HULL,ORNG],8,2.,z); [m.box((q*.058,-.34,0),(.018,.17,.026),b,GLOW,.0,low=False) for q in(-1,1)]; y=-.80
    bx=lambda R,mt,cp=(None,None),**k:m.shell([[(x,y+q[0],q[1]) for q in oval(w_,h,8,3.6)] for x,w_,h in R],b,mt,cp,**k); bx([(-.13,.115,.110),(-.10,.155,.148),(.10,.155,.148),(.13,.115,.110)],HULL,(DARK,DARK),seam=(1,2))
    for q in(-1,1): bx([(q*.12,.100,.095),(q*.20,.100,.095)],STEEL); bx([(q*.19,.120,.115),(q*.205,.160,.155),(q*.330,.170,.165),(q*.350,.135,.130)],ACC if q>0 else ORNG,(None,DARK),seam=(1,)); bx([(q*.155,.112,.107),(q*.175,.112,.107)],GLOW); bx([(q*.345,.09,.088),(q*.362,.085,.083)],STEEL,(None,STEEL))
    [m.plate([(-.075,-.10),(.075,-.10),(.075,.10),(-.075,.10)],(0,y,q*.145),(1,0,0),(0,1,0),(0,0,q),b,TEAM,.028) for q in(-1,1)]; m.tube((0,-.92,0),(0,-1.02,0),[(0,.075,.075),(.6,.060,.060),(1,.020,.020)],b,ORNG,8,2.,z,(None,ORNG)); [m.path([(q*.05,-.52,.05),(q*.10,-.60,.10),(q*.085,-.68,.12)],.020,b,DARK,5) for q in(-1,1)]
def elite_c(m):
    P,T_,H='pelvis','spine_3','head'
    m.vert([(.56,.17,.15,.01),(.64,.25,.20,.01),(.80,.29,.24,.01),(.90,.28,.23,.01)],P,DARK,n=10,caps=(DARK,None)); m.vert([(.735,.310,.260,.01),(.755,.335,.285,.01),(.835,.335,.285,.01),(.855,.310,.260,.01)],P,ACC,n=12,crease=30); m.plate([(-.10,-.05),(.10,-.05),(.12,.0),(.10,.05),(-.10,.05),(-.12,.0)],(0,-.275,.795),(1,0,0),UPz,(0,-1,0),P,ORNG,.045,det='haz')
    for q in(-1,1): m.plate([(-.075,.0),(.075,.0),(.080,-.16),(.0,-.26),(-.080,-.16)],(q*.095,-.268,.735),(1,0,0),(0,-.12,1),(q*.25,-1,-.12),P,TEAM,.03)
    m.plate([(-.14,.0),(.14,.0),(.15,-.14),(.08,-.28),(-.08,-.28),(-.15,-.14)],(0,.268,.735),(1,0,0),(0,.10,1),(0,1,-.1),P,TEAM,.03)
    # hunched hull, furnace core behind a cross-braced window
    m.vert([(.84,.27,.23,.01),(.91,.39,.325,.0),(1.07,.465,.385,-.01),(1.24,.470,.365,.01),(1.37,.37,.30,.03),(1.45,.24,.21,.03)],T_,HULL,n=14,p=2.8,seam=(1,3),caps=(DARK,DARK)); c=A3(0,-.350,1.10); disc(m,c,(0,-1,.05),.195,.060,T_,ORNG,DARK,12); disc(m,c+A3(0,-.052,0),(0,-1,.05),.145,.018,T_,GLOW,GLOW,10); [m.box((0,0,0),(.33,.036,.034),T_,DARK,.0,fr=(c+A3(0,-.078,0),A3(np.cos(a),0,np.sin(a)),A3(0,1,0),A3(-np.sin(a),0,np.cos(a))),low=False) for a in(0,np.pi/3,-np.pi/3)]
    for q in(-1,1):
        m.plate([(-.10,.09),(.13,.06),(.14,-.05),(.05,-.11),(-.08,-.06)] if q>0 else [(.10,.09),(-.13,.06),(-.14,-.05),(-.05,-.11),(.08,-.06)],(q*.265,-.265,1.330),(1,0,0),UPz,nrm([q*.5,-1,.6]),T_,TEAM,.045); [m.plate([(-.075,-.012),(.075,-.012),(.075,.012),(-.075,.012)],(q*.335,-.255,1.04+i*.052),(1,0,0),UPz,nrm([q*.85,-1,0]),T_,GLOW if i==1 else DARK,.028,det=None) for i in(0,1,2)]
        m.path([(q*.13,-.40,.95),(q*.25,-.36,.88),(q*.35,-.18,.83),(q*.31,.14,.88)],.038,T_,DARK,6); m.rod((q*.30,.05,1.36),(q*.33,.08,1.52),.060,T_,DARK,8)
    m.vert([(1.36,.30,.27,.01),(1.43,.315,.285,.01),(1.50,.27,.245,.01)],T_,ACC,n=12,seam=(1,)); pack(m,T_,((.10,.31,1.98,.056),(-.10,.31,1.98,.056),(.245,.29,1.80,.060),(-.245,.29,1.80,.060)))
    # helmet: angular breacher mask with two round eyes, exhaust comb
    m.vert([(1.33,.145,.160,-.085),(1.39,.190,.205,-.090),(1.49,.200,.212,-.085),(1.58,.165,.182,-.070),(1.63,.10,.115,-.055),(1.645,.03,.035,-.05)],H,HULL,n=12,p=2.8,seam=(3,),caps=(DARK,HULL)); [(disc(m,(q*.082,-.268,1.462),(q*.25,-1,.05),.066,.050,H,ORNG,DARK),disc(m,(q*.093,-.312,1.464),(q*.25,-1,.05),.044,.016,H,GLOW)) for q in(-1,1)]; m.plate([(-.19,.0),(.19,.0),(.13,.085),(.0,.055),(-.13,.085)],(0,-.255,1.515),(1,0,0),(0,.5,1),(0,-1,.5),H,DARK,.045,det=None)
    m.shell([[(q[0]*k,y,1.360+q[1]*k) for q in oval(.120,.062,8,2.6)] for y,k in((-.22,1.05),(-.315,1.),(-.345,.78))],H,ACC,(None,DARK),det=(None,'vent')); [m.tube((0,y,1.60-.02*abs(i-1)),(0,y+.035,z),[(0,.036,.036),(.75,.032,.032),(.78,.042,.042),(1,.036,.036)],H,[DARK,STEEL,STEEL],6,2.,caps=(None,GLOW)) for i,(y,z) in enumerate(((-.17,1.74),(-.07,1.80),(.03,1.76)))]; [disc(m,(q*.185,-.08,1.46),(q,0,0),.062,.040,H,ORNG,DARK) for q in(-1,1)]; beard(m,True)
def elite_r(m):
    legs(m,1.06); arms(m,1.12,True); b='pad_1_r'; o=J[b]; dome(m,o+A3(.0,0,-.05),(-.38,0,1),(-1,0,-.25),(.310,.300,.260),b,HULL,0,86,-150,150,5,11,.04,seam=(2,)); dome(m,o+A3(.0,0,-.10),(-.48,0,1),(-1,0,-.25),(.335,.320,.270),b,ACC,62,96,-120,120,3,9,.034,rim=DARK); T=nrm([-.38,0,1]); m.plate([(-.11,-.13),(.11,-.13),(.09,.12),(-.09,.12)],o+A3(.0,0,-.05)+nrm([-.95,0,.62])*.268,(0,1,0),(.55,0,1),nrm([-.95,0,.62]),b,TEAM,.04)
    for y in(-.10,.10): a=o+A3(-.03,y,.17); d=nrm([-.45,y*1.2,1]); m.tube(a,a+d*.27,[(0,.048,.048),(.70,.042,.042),(.73,.056,.056),(1,.050,.050)],b,[DARK,STEEL,STEEL],8,2.,caps=(None,GLOW))
def saw(m,b='palm_r'):
    """chain saw: bar and chain on -x/-y like the original axe, motor at the grip"""
    z=(0,0,1); m.tube((0,.32,0),(0,-.22,0),[(0,.034,.034),(1,.034,.034)],b,DARK,6,2.,z); m.tube((0,.40,0),(0,.24,0),[(0,.028,.028),(.35,.056,.056),(1,.040,.040)],b,ORNG,8,2.,z,(ORNG,None)); m.shell([[(x+q[0],y,q[1]) for q in oval(w_,h,8,3.2)] for y,x,w_,h in((-.12,-.02,.06,.05),(-.16,-.03,.105,.082),(-.36,-.05,.115,.088),(-.41,-.06,.085,.06))],b,HULL,(DARK,DARK),seam=(1,2)); [m.plate([(-.06,-.075),(.06,-.075),(.06,.075),(-.06,.075)],(-.04,-.26,q*.082),(1,0,0),(0,1,0),(0,0,q),b,TEAM,.022) for q in(-1,1)]; m.rod((.06,-.22,0),(.13,-.20,.0),.040,b,ORNG,8); m.rod((.125,-.201,0),(.140,-.197,0),.026,b,GLOW,6,low=False); [m.path([(.05,-.32,q*.04),(.11,-.36,q*.05),(.12,-.46,q*.05)],.018,b,DARK,5) for q in(-1,1)]
    A,B=A3(-.075,-.36,0),A3(-.255,-1.02,0); d=nrm(B-A); n=A3(d[1],-d[0],0); n=n if n[0]<0 else -n; W_=.115; out=[(A+n*W_*t,) for t in(1,-1)]; L=np.linalg.norm(B-A); T=[]; 
    for s_ in np.linspace(0,1,5): T.append(A+n*W_+d*L*s_)
    for a in np.linspace(90,-90,5)[1:-1]: T.append(B+(n*np.sin(np.radians(a))+d*np.cos(np.radians(a)))*W_)
    for s_ in np.linspace(1,0,5): T.append(A-n*W_+d*L*s_)
    K_=[T[0]]+T[4:9]+[T[-1]]; poly=[(p[0],p[1]) for p in K_]; fr=(np.zeros(3),A3(1,0,0),A3(0,1,0),A3(0,0,1)); m.prism(poly,-.030,.030,fr,b,DARK,.0); c=np.mean(T,0); m.prism([((p[0]-c[0])*.72+c[0],(p[1]-c[1])*.86+c[1]) for p in K_],-.043,.043,fr,b,STEEL,.0,det='panel')
    for i in range(len(T)-1):
        for t in(.25,.75):
            p=T[i]*(1-t)+T[i+1]*t; e=nrm(T[i+1]-T[i]); o=A3(e[1],-e[0],0); o=o if o@(p-c)>0 else -o; m.prism([(-.030,0),(.030,0),(.034,.050),(.010,.032)],-.020,.020,(p-o*.004,e,o,np.cross(e,o)),b,ORNG if (i*2+(t>.5))%2 else GLOW,.0,low=False)
    disc(m,B,(0,0,1),.050,.055,b,ORNG,DARK,8); disc(m,B,(0,0,-1),.050,.055,b,ORNG,DARK,8)
D=OUT+'/siege'
def build(who):
    raw=fig_chunks(SD_ if who=='defender' else SE_)['skel']; sk=use(raw); colours(); c,r=MP(),MP(); BKs=dict(ao=.22,bev=.010)
    if who=='defender':
        defender_c(c); defender_r(r); figs(D,'figure_realm_siegeguard',c,r,sk,raw,1024,bk=BKs); g_=MP(); shield(g_); static(D,'weapon_realm_blastshield','weapon_realm_blastshield',g_,512); g_=MP(); hammer(g_); static(D,'weapon_realm_powerhammer','weapon_realm_powerhammer',g_,256)
    else: elite_c(c); elite_r(r); figs(D,'figure_realm_breacher',c,r,sk,raw,1024,bk=BKs); g_=MP(); saw(g_); static(D,'weapon_realm_breachsaw','weapon_realm_breachsaw',g_,256)
if __name__=='__main__': os.makedirs(D,exist_ok=True); [build(w) for w in(sys.argv[1:] or('defender','elite'))]
