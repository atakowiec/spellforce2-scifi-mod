"""Gargoyles (fire, frost, stone), shadows (Assassin, Nightmare, Ravage) and the Titan of the Void Cult"""
from pact_elves import *
def block(m,a,b,bone,prof,mat=STEEL,n=7,front=(0,-1,0)): m.tube(a,b,prof,bone,mat,n,2.4,front,(mat,mat),crease=18)
FN=lambda a:J[a+'_r']
def flyer_arm(r,s,mat,plate,claw,joint=GLOW,spk=1):
    u,l,w=FN('upper_arm'),FN('lower_arm'),FN('wrist'); o=u+A3(-.02,0,.04); dome(r,o,(-.5,0,1),(-1,0,-.2),(.175*s,.165*s,.15*s),'shoulder_r',plate,0,94,-140,140,4,9,.03,seam=(2,)); on('shoulder_r'); r.tube(FN('shoulder')+A3(.04,0,-.02),u,[(0,.12*s,.13*s),(1,.10*s,.11*s)],'shoulder_r',mat,8)
    r.rod(u,l,.055*s,'upper_arm_r',joint,6); r.rod(l,w,.055*s,'lower_arm_r',joint,6); block(r,u,l,'upper_arm_r',[(.02,.085*s,.095*s),(.4,.108*s,.118*s),(.82,.080*s,.088*s)],mat); block(r,l,w,'lower_arm_r',[(.0,.085*s,.09*s),(.3,.120*s,.128*s),(.68,.112*s,.120*s),(.72,.09*s,.095*s)],mat); block(r,l,w,'lower_arm_r',[(.78,.105*s,.112*s),(1.02,.090*s,.10*s)],plate)
    r.tube(w,(FN('index_1')+FN('middle_1'))/2,[(0,.055*s,.075*s),(.6,.068*s,.095*s),(1,.055*s,.085*s)],'wrist_r',mat,7,crease=20)
    for a,oy in(('index',-.03),('middle',.0),('middle',.055)):
        P=[FN(f'{a}_{i}')+A3(0,oy,0) for i in(1,2,3)]; r.tube(P[0],P[1],[(0,.032*s,.034*s),(1,.032*s,.034*s)],a+'_1_r',mat,5); d=nrm(P[2]-P[1]); r.tube(P[1],P[2]+d*.10,[(0,.034*s,.036*s),(.4,.030*s,.032*s),(1,.002,.002)],a+'_2_r',claw,5)
    t=[FN(f'thumb_{i}') for i in(1,2,3)]; r.tube(t[0],t[2]+nrm(t[2]-t[1])*.08,[(0,.034*s,.036*s),(.5,.034*s,.034*s),(1,.002,.002)],'thumb_1_r',claw,5)
def flyer_leg(r,s,mat,plate,claw,joint=GLOW):
    h,k,a,b=[FN('animal_'+x) for x in('hip','knee','ankle','ball_fix_rot')]; H,K,A_,B_=['animal_'+x+'_r' for x in('hip','knee','ankle','ball_fix_rot')]
    r.rod(h,k,.06*s,H,joint,6); r.rod(k,a,.055*s,K,joint,6); r.rod(a,b,.045*s,A_,joint,6); block(r,h,k,H,[(.02,.115*s,.13*s),(.3,.135*s,.155*s),(.86,.09*s,.10*s)],mat); block(r,k,a,K,[(-.12,.085*s,.095*s),(.25,.10*s,.115*s),(.90,.068*s,.078*s)],mat); block(r,a,b,A_,[(-.02,.066*s,.075*s),(.5,.080*s,.088*s),(.98,.07*s,.08*s)],plate); on(K); shard(r,k+A3(0,-.08*s,.02),(0,-.25,1),.24*s,.05*s,claw,.6)
    for x in('a','b'): p,q=FN(f'animal_toe_{x}_1'),FN(f'animal_toe_{x}_3'); r.tube(p+A3(0,.08,.05),q+A3(0,-.10,-.02),[(0,.050*s,.060*s),(.45,.050*s,.055*s),(.6,.045*s,.045*s),(1,.003,.003)],B_,claw if 0 else mat,6,crease=24)
    p,q=FN('animal_toe_e_1'),FN('animal_toe_e_2'); r.tube(p+A3(0,-.06,.04),q+A3(0,.10,-.03),[(0,.045*s,.05*s),(1,.003,.003)],B_,claw,5)
def flyer_body(m,s,mat,plate,core=GLOW):
    m.rod((0,-.0,1.10),(0,-.02,1.62),.115*s,'spine_2',core,8); m.vert([(1.00,.10*s,.10*s,0),(1.08,.165*s,.145*s,0),(1.17,.155*s,.14*s,0)],'pelvis',mat,n=8,crease=18,caps=(mat,mat))
    for z,w,b in((1.21,.150,'spine_1'),(1.31,.155,'spine_3'),(1.41,.170,'spine_4')): m.vert([(z,w*s*.93,w*s*.82,-.01),(z+.035,w*s,w*s*.90,-.01),(z+.07,w*s*.94,w*s*.82,-.01)],b,mat,n=8,crease=18,caps=(mat,mat))
    m.vert([(1.50,.175*s,.15*s,-.02),(1.58,.245*s,.195*s,-.03),(1.70,.275*s,.210*s,-.035),(1.79,.20*s,.165*s,-.04),(1.84,.12*s,.12*s,-.05)],'spine_5',mat,n=9,crease=20,caps=(mat,mat)); on('spine_5')
    for q in(-1,1): m.plate([(-.09,.07),(.10,.07),(.12,-.03),(.03,-.11),(-.08,-.07)] if q>0 else [(.09,.07),(-.10,.07),(-.12,-.03),(-.03,-.11),(.08,-.07)],(q*.118*s,-.215*s,1.675),(1,0,0),UPz,nrm([q*.35,-1,.15]),'spine_5',plate,.04,det=None)
    m.arm([J['neck_1']+A3(0,.04,-.05),J['neck_1']+A3(0,-.03,.02),J['head']],[.115*s,.10*s,.09*s],[.12*s,.10*s,.09*s],mat,8,crease=30) if 0 else None
def beast_head(m,s,mat,plate,claw,eye=HOT,mouth=GLOW,snout=1.,jaw=True):
    H='head'; on(H); z=1.90; y=-.16; m.shell([[(q[0]*w*s,y+yy*s,z+zz*s+q[1]*h*s) for q in oval(1,1,9,2.5)] for yy,zz,w,h in((.12,.0,.07,.08),(.04,.03,.125,.135),(-.07,.03,.125,.125),(-.13,-.01,.088,.085),(-.13-.09*snout,-.03,.070,.060),(-.13-.13*snout,-.04,.040,.035))],H,mat,(mat,DARK),crease=24)
    m.plate([(-.125*s,0),(.125*s,0),(.08*s,.06*s),(0,.025*s),(-.08*s,.06*s)],(0,y-.105*s,z+.055*s),(1,0,0),(0,.5,1),(0,-1,.5),H,plate,.04,det=None)
    for q in(-1,1): m.rod((q*.058*s,y-.105*s,z+.035*s),(q*.062*s,y-.140*s,z+.028*s),.024*s,H,eye,6)
    if jaw: m.shell([[(q[0]*w*s,y+yy*s,z+zz*s+q[1]*h*s) for q in oval(1,1,7,2.5)] for yy,zz,w,h in((-.0,-.105,.085,.035),(-.12,-.115,.070,.032),(-.23,-.115,.030,.016))],'jaw',mat,(mat,mat),crease=24); m.box((0,y-.10*s,z-.072*s),(.10*s,.16*s,.03*s),H,mouth,.0); [shard(m,(q*.045*s,y-.20*s*(.6+.4*snout),z-.075*s),(0,-.1,-1),.075*s,.014*s,claw,1.) for q in(-1,1)]
def wing(r,mats,edge,th=.03,torn=0,finger=.045,web=True):
    """membrane between the wing bones (they lie in the plane x = -.10 in the bind pose)"""
    A,E,W=FN('wing_arm'),FN('wing_elbow'),FN('wing_wrist'); F={n:[FN(f'wing_{n}_{i}') for i in(1,2,3)] for n in('index','middle','ring')}; bn=['wing_arm_r','wing_elbow_r','wing_wrist_r']+[f'wing_{n}_{i}_r' for n in('index','middle','ring') for i in(1,2)]; hide,bone_=mats
    r.tube(A,E,[(0,.075,.085),(1,.065,.075)],'wing_arm_r',bone_,6); r.tube(E,W,[(0,.070,.080),(1,.060,.070)],'wing_elbow_r',bone_,6); on('wing_wrist_r'); shard(r,W+A3(0,.02,.06),(0,.1,1),.40,.055,ORNG,.8)
    ext=lambda P:P[2]+nrm(P[2]-P[1])*.45
    for n,P in F.items():
        e=ext(P); r.tube(P[0],P[1],[(0,finger*1.2,finger*1.3),(1,finger,finger)],f'wing_{n}_1_r',bone_,5); r.tube(P[1],e,[(0,finger,finger),(.5,finger*.8,finger*.8),(1,.004,.004)],f'wing_{n}_2_r',bone_,5)
    if not web: return F,ext
    I=F['index']; M=F['middle']; R=F['ring']; root=A+A3(0,.10,-.30); low=E+A3(0,.12,-.75)
    def web_(P,Q,rag):
        """surface between two bone lines given as 4 points each"""
        rows=[]
        for i in range(4):
            a,b=P[i],Q[i]; row=[]
            for t in(0,.25,.5,.75,1.):
                p=a*(1-t)+b*t; 
                if i==3: p=p+(( (P[2]+Q[2])/2-(P[3]+Q[3])/2))*(4*t*(1-t))*.42+((P[2]+Q[2])/2-(P[3]+Q[3])/2)*rag*(.35 if t in(.25,.75) else 0)
                row.append(p)
            rows.append(row)
        s0=mark(r); r.sheet(rows,'wing_wrist_r',hide,th,away=(5,1,2),rim=edge,back=hide,crease=60); bones(r,near(*bn),s0)
    li=lambda P:[W,P[0]*.5+P[1]*.5,P[1]*.4+P[2]*.6,ext(P)]; web_(li(I),li(M),torn); web_(li(M),li(R),torn); web_(li(R),[E,E+A3(0,.10,-.25),E+A3(0,.18,-.55),low+A3(0,.05,-.25)],torn); web_([E,E+A3(0,.10,-.25),E+A3(0,.18,-.55),low+A3(0,.05,-.25)],[A,A+A3(0,.02,-.12),A+A3(0,.04,-.28),root],torn)
    return F,ext
def tailrow(m,mat,w,n=6): s0=mark(m); T=[J[f'tail_{i}'] for i in range(1,7)]; m.arm([T[0]+A3(0,-.10,0)]+T+[T[5]+A3(0,.12,0)],[w,w,w*.86,w*.70,w*.56,w*.42,w*.32,w*.25],[w,w,w*.86,w*.70,w*.56,w*.42,w*.32,w*.25],mat,7,2.2,crease=24); bones(m,near(*[f'tail_{i}' for i in range(1,7)]),s0); return T
def fire():
    gl=race('fire'); m,r=start('gargoyle_fire'); s=1.12; flyer_body(m,s,STEEL,HULL); beast_head(m,1.22,STEEL,HULL,ORNG); on('neck_1'); m.arm([(0,-.0,1.74),(0,-.08,1.84),(0,-.14,1.92)],[.15,.13,.12],[.15,.13,.12],STEEL,8,crease=24)
    H='head'; on(H)
    for q in(-1,1): m.arm([(q*.11,-.10,2.01),(q*.23,.01,2.10),(q*.33,.13,2.02),(q*.35,.14,1.86),(q*.33,.02,1.76),(q*.34,-.12,1.80),(q*.37,-.19,1.90)],[.070,.078,.074,.064,.050,.034,.004],[.066,.070,.066,.058,.046,.030,.004],[HULL,HULL,ORNG,HULL,ORNG,HULL],7,2.4,side=(1,0,0),crease=24)      # ram horns
    [shard(m,(0,.02+.09*i,2.08-.05*i),(0,.5,1),.24,.045,GLOW if i%2 else HULL,.7,(1,0,0)) for i in range(3)]; tabard(m,1.15,.52,.105,-.165*s,'pelvis',lean=.12)
    on('spine_5'); rune(m,(0,-.275*s,1.70),.085,(0,-1,.1),HOT); [shard(m,(q*.06,.20+.03*i,1.75-.13*i),(q*.3,1,.8),.30,.055,HULL,.7) for i in range(3) for q in(-1,1)]
    T=tailrow(m,STEEL,.125); on('tail_6'); ball(m,T[5]+A3(0,.18,0),.13,GLOW,8,k=5); [shard(m,T[5]+A3(0,.18,0)+A3(np.cos(a)*.10,0,np.sin(a)*.10),(np.cos(a),.35,np.sin(a)),.26,.05,HULL,.7,(0,1,0)) for a in np.arange(5)*2*np.pi/5]
    flyer_arm(r,1.32,STEEL,HULL,ORNG); on('shoulder_r'); r.arm([J['upper_arm_r']+A3(-.16,-.13,.10),J['upper_arm_r']+A3(-.20,.0,.05),J['upper_arm_r']+A3(-.16,.13,.10)],.05,.018,TEAM,4,3.,side=(0,0,1)); [shard(r,J['upper_arm_r']+A3(-.08-.09*i,.02,.22-.07*i),(-.5-.4*i,.1,1),.32-.06*i,.055,HULL,.7) for i in range(2)]
    flyer_leg(r,1.28,STEEL,HULL,ORNG); wing(r,(ACC,HULL),GLOW,.032,.0,.060); save('voidgarg_fire','gargoyle_fire',m,r); return gl
def frost():
    gl=race('frost'); m,r=start('gargoyle_ice'); s=.92; flyer_body(m,s,STEEL,HULL,GLOW); beast_head(m,1.05,STEEL,HULL,HOT,snout=1.6); on('neck_1'); m.arm([(0,-.0,1.74),(0,-.08,1.84),(0,-.14,1.92)],[.115,.10,.09],[.115,.10,.09],STEEL,8,crease=24); on('head')
    for i,a in enumerate((-72,-44,-16,16,44,72)): t=np.radians(a); d=A3(np.sin(t),.32,np.cos(t)); L=.52-.10*abs(abs(a)-16)/28; shard(m,A3(0,-.10,1.99)+d*.11,d,L,.040,GLOW if i in(2,3) else ORNG,.8)     # icicle crown
    for q in(-1,1): shard(m,(q*.03,-.33,1.72),(0,-.05,-1),.20,.022,ORNG,1.)
    tabard(m,1.15,.50,.085,-.150,'pelvis',lean=.10); on('spine_5'); rune(m,(0,-.250,1.70),.075,(0,-1,.1),HOT); [shard(m,(q*.05,.17+.03*i,1.78-.12*i),(q*.5,1,1.),.42-.05*i,.042,ORNG,.8) for i in range(4) for q in(-1,1)]
    T=tailrow(m,STEEL,.090); on('tail_6'); shard(m,T[5]+A3(0,.18,0),(0,1,.08),.62,.085,GLOW,.6,(1,0,0)); [shard(m,T[4]+A3(q*.05,.10,0),(q*.7,1,.1),.30,.04,ORNG,.7,(0,0,1)) for q in(-1,1)]
    flyer_arm(r,1.02,STEEL,HULL,GLOW); on('shoulder_r'); [shard(r,J['upper_arm_r']+A3(-.05-.07*i,.02,.17-.05*i),(-.45-.4*i,.1,1),.46-.08*i,.040,ORNG,.8) for i in range(3)]; r.arm([J['upper_arm_r']+A3(-.13,-.11,.07),J['upper_arm_r']+A3(-.165,.0,.03),J['upper_arm_r']+A3(-.13,.11,.07)],.040,.016,TEAM,4,3.,side=(0,0,1)); flyer_leg(r,1.0,STEEL,HULL,ORNG)
    F,ext=wing(r,(HULL,STEEL),HOT,web=False,finger=.036)
    for n,L in(('index',(.62,.95,1.05)),('middle',(.62,.95,1.0)),('ring',(.55,.75,.80))):                                    # hanging blades of ice instead of a skin
        P=F[n]; d=nrm(P[2]-P[1]); dn=A3(0,.35,-1) if n=='index' else A3(0,.50,-1) if n=='middle' else A3(0,.10,-1); dn=nrm(dn-d*(dn@d)*.35)
        for i,(p,b,l) in enumerate(((P[0]*.35+P[1]*.65,f'wing_{n}_1_r',L[0]),(P[1]*.75+P[2]*.25,f'wing_{n}_2_r',L[1]),(P[2]+d*.02,f'wing_{n}_2_r',L[2]*.8))): on(b); blade(r,p-dn*.06,p+dn*l*.78,.125,.022,d*.04,(HULL,STEEL,GLOW)[i] if n!='middle' else (STEEL,HULL,ORNG)[i],None,d)
    on('wing_elbow_r'); E=J['wing_elbow_r']; [blade(r,E+A3(0,.04+.13*i,.05+.18*i),E+A3(0,.18+.20*i,-.62+.12*i),.105,.022,A3(0,.05,0),(STEEL,HULL)[i%2],None,(0,1,.2)) for i in range(3)]
    save('voidgarg_ice','gargoyle_ice',m,r); return gl
def stone():
    gl=race('stone'); m,r=start('gargoyle_stone'); S='spine_5'
    m.vert([(1.24,.18,.15,-.03),(1.34,.31,.24,-.03),(1.46,.29,.23,-.04)],'pelvis',STEEL,n=8,crease=18,caps=(STEEL,STEEL)); m.rod((0,-.05,1.40),(0,-.06,1.95),.14,'spine_2',GLOW,8); tabard(m,1.42,.60,.15,-.27,'pelvis',lean=.10)
    for z,q,b in((1.51,.24,'spine_1'),(1.645,.27,'spine_2')): m.vert([(z,q*.92,q*.8,-.05),(z+.045,q,q*.88,-.05),(z+.09,q*.93,q*.8,-.05)],b,STEEL,n=8,crease=18,caps=(STEEL,STEEL))
    m.vert([(1.78,.30,.25,-.06),(1.90,.46,.36,-.07),(2.12,.55,.39,-.06),(2.28,.44,.31,-.03),(2.36,.24,.20,-.0)],S,STEEL,n=9,crease=18,caps=(STEEL,STEEL)); on(S)
    for q in(-1,1): m.plate([(-.16,.12),(.17,.10),(.19,-.05),(.04,-.17),(-.15,-.10)] if q>0 else [(.16,.12),(-.17,.10),(-.19,-.05),(-.04,-.17),(.15,-.10)],(q*.23,-.395,2.07),(1,0,0),UPz,nrm([q*.35,-1,.15]),S,CONC,.06,det=None)
    rune(m,(0,-.48,2.10),.115,(0,-1,.1),HOT)
    H='head'; on(H); m.vert([(2.22,.09,.10,-.32),(2.30,.165,.18,-.30),(2.42,.185,.20,-.27),(2.52,.15,.165,-.24),(2.58,.05,.06,-.22)],H,STEEL,n=9,crease=20,caps=(STEEL,STEEL)); m.shell([[(q[0]*k,yy,2.315+q[1]*k) for q in oval(.105,.080,8,2.8)] for yy,k in((-.38,1.1),(-.50,.95),(-.55,.6))],H,STEEL,(None,DARK),crease=20); m.plate([(-.18,0),(.18,0),(.10,.07),(0,.03),(-.10,.07)],(0,-.44,2.42),(1,0,0),(0,.5,1),(0,-1,.5),H,CONC,.05,det=None)
    for q in(-1,1): m.rod((q*.075,-.435,2.395),(q*.080,-.485,2.390),.032,H,HOT,6); m.arm([(q*.13,-.24,2.48),(q*.30,-.24,2.60),(q*.38,-.34,2.76),(q*.33,-.46,2.88)],[.085,.080,.060,.006],[.080,.070,.050,.006],HULL,6,2.3,side=(0,1,0),crease=24); shard(m,(q*.06,-.54,2.27),(0,-.15,1),.13,.026,ORNG,1.)
    s,u,l,wr,h,k_,a_,b_=[q+'_r' for q in('shoulder','upper_arm','lower_arm','wrist','hip','knee','ankle','ball')]; o=J[u]+A3(-.10,0,.12); on(s)
    dome(r,o,(-.45,0,1),(-1,0,-.2),(.34,.33,.29),s,STEEL,0,92,-150,150,4,9,.06); dome(r,o+A3(-.01,0,-.06),(-.45,0,1),(-1,0,-.2),(.365,.345,.30),s,HULL,60,96,-115,115,3,8,.05,mats=lambda q:TEAM if q[0]==1 else HULL); ball(r,o+A3(.04,0,-.05),.12,GLOW,8); [block(r,o+A3(*c),o+A3(*c)+A3(*d),s,[(0,.09,.09),(.6,.075,.075),(1,.04,.04)],CONC,5) for c,d in(((-.06,.0,.24),(-.10,0,.20)),((-.21,.06,.16),(-.18,.03,.12)))]
    r.rod(J[u],J[l],.08,u,GLOW,6); r.rod(J[l],J[wr],.085,l,GLOW,6); block(r,J[u],J[l],u,[(.10,.14,.15),(.4,.175,.185),(.80,.14,.15)]); W2=J[wr]; block(r,J[l],W2,l,[(-.05,.15,.16),(.25,.215,.23),(.60,.215,.23)]); block(r,J[l],W2,l,[(.70,.21,.225),(.95,.20,.215),(1.10,.16,.17)],HULL); f,L=seg(l,wr); out=f[2] if f[2][0]<0 else -f[2]; on(l); rune(r,f[0]+f[3]*L*.40+out*.225,.085,out)
    i1,i2=J['index_1_r'],J['index_2_r']; block(r,J[wr],i1,wr,[(.1,.15,.17),(.6,.20,.22),(1.05,.18,.21)],STEEL); d=nrm(J['index_3_r']-i1)
    for o_ in(-.15,-.05,.05,.15): r.tube(i1+A3(0,o_,0),i2+A3(0,o_*1.05,0),[(0,.05,.055),(.6,.058,.058),(1,.05,.05)],'index_1_r',STEEL,6,crease=20); r.tube(i2+A3(0,o_*1.05,0),i2+d*.20+A3(0,o_*1.05,0),[(0,.054,.054),(.7,.048,.048),(1,.03,.03)],'index_2_r',HULL,6,crease=20,caps=(None,HULL))
    r.tube(J['thumb_1_r'],J['thumb_4_END_r'],[(0,.055,.055),(.5,.065,.065),(1,.03,.03)],'thumb_1_r',STEEL,6,caps=(None,STEEL),crease=20)
    r.rod(J[h],J[k_],.10,h,GLOW,6); r.rod(J[k_],J[a_],.09,k_,GLOW,6); block(r,J[h],J[k_],h,[(.02,.17,.19),(.3,.215,.235),(.80,.17,.185)]); block(r,J[k_],J[a_],k_,[(-.12,.15,.16),(.10,.185,.20),(.52,.18,.19)]); block(r,J[k_],J[a_],k_,[(.62,.175,.19),(1.0,.20,.22)],HULL); r.plate([(-.09,-.14),(.09,-.14),(.12,.06),(0,.16),(-.12,.06)],J[k_]+A3(-.01,-.18,.0),(1,0,0),UPz,(0,-1,.1),k_,CONC,.07,det=None)
    x=J[a_][0]; foot(r,x,[(.33,.11,.14),(.22,.18,.28),(.02,.19,.26),(-.05,.19,.20)],a_,STEEL,(STEEL,STEEL),crease=20); [r.tube(A3(x+q,-.04,.10),A3(x+q*1.35,-.33,.05),[(0,.07,.10),(.6,.065,.085),(1,.045,.05)],b_,STEEL if q else HULL,6,caps=(None,STEEL),crease=20) for q in(-.13,0,.13)]
    # broken stub wings
    w3='wing_3_r'; on(w3); o=J[w3]; r.path([J['wing_1_r'],J['wing_2_r'],o],[.07,.08,.07],'wing_2_r',STEEL,6)
    for i,(b,e,wd) in enumerate((((-.05,.05,.10),(-.30,.22,-.62),.17),((-.22,.08,.24),(-.62,.26,-.36),.16),((-.36,.10,.40),(-.86,.30,.02),.15),((-.40,.10,.56),(-.86,.26,.50),.12))): b,e=o+A3(*b),o+A3(*e); X=nrm(np.cross(e-b,[0,1,0])); r.arm([b,b+(e-b)*.5,e],[wd*.7,wd,wd*.72],[.05,.06,.045],STEEL if i%2 else CONC,5,3.,side=X,crease=20)
    save('voidgarg_stone','gargoyle_stone',m,r); return gl
# ------------------------------------------------------------------ shadows
def smokecol(m,P,R,fn,mat=HIDE,n=11,fold=.12,flat=.9,rag=.0,cap=None,sd=0):
    """thick, wavy column that ends in ragged tongues"""
    q=np.linspace(0,1,len(P)); from scipy.interpolate import PchipInterpolator as I; x=np.linspace(0,1,max(len(P),6)); p=I(q,np.array(P,float))(x); r=I(q,np.array(R,float))(x); L=[]
    for i,(c,w) in enumerate(zip(p,r)):
        Z=nrm(p[min(i+1,len(p)-1)]-p[max(i-1,0)]); X=nrm(A3(1,0,0)-Z*Z[0]); Y=np.cross(Z,X); t=(np.arange(n)+.5)*2*np.pi/n; f=1+fold*np.sin(4*t+sd+i*.9)*(.4+.6*x[i]); L.append(c+np.cos(t)[:,None]*(w*f)[:,None]*X+np.sin(t)[:,None]*(w*f*flat)[:,None]*Y+(Z*(rag*np.where(np.arange(n)%2,1,-.6))[:,None] if i==len(p)-1 else 0))
    s0=mark(m); m.shell(L,kit_b.B,mat,(cap,DARK),crease=70); bones(m,fn,s0)
def demon(m,o,k,H,jaw=None,horn=1.,wide=1.,glow=GLOW,mat=HULL):
    """long horned skull with an open burning mouth; o = middle of the skull"""
    o=A3(*o); on(H); sh=lambda L,b,mt,c:m.shell([[(o[0]+q[0]*w*k*wide,o[1]+y*k,o[2]+z*k+q[1]*h*k) for q in oval(1,1,10,2.4)] for y,z,w,h in L],b,mt,c,crease=40)
    sh(((.20,.05,.08,.08),(.10,.05,.145,.135),(-.06,.02,.140,.125),(-.20,-.03,.100,.085),(-.33,-.07,.060,.045)),H,mat,(mat,mat)); sh(((.06,-.13,.115,.045),(-.12,-.20,.095,.042),(-.28,-.24,.045,.020)),jaw or H,HIDE,(DARK,DARK)); m.arm([o+A3(0,.05,-.07)*k,o+A3(0,-.10,-.10)*k,o+A3(0,-.22,-.13)*k],[.085*k*wide,.075*k*wide,.03*k],[.05*k,.045*k,.02*k],glow,7)
    for q in(-1,1):
        X=A3(q,1,1); m.arm([o+A3(.045,-.185,.045)*X*k,o+A3(.095,-.12,.070)*X*k,o+A3(.140,-.03,.105)*X*k],[.006*k,.028*k,.004*k],[.02*k,.022*k,.01*k],HOT,5,2.,side=(0,0,1)); [shard(m,o+A3((.080-.018*i)*wide,-.10-.075*i,-.075-.012*i)*X*k,(0,-.1,-1),.095*k,.016*k,ORNG,1.) for i in range(3)]
        if horn: blade(m,o+A3(.09,.05,.13)*X*k,o+A3(.09+.32*horn,.42*horn,.13+.40*horn)*X*k,.060*k,.050*k,A3(q*.12,-.02,.08)*k*horn,mat,None,(0,0,1)); blade(m,o+A3(.12,.10,.03)*X*k,o+A3(.12+.30*horn,.42*horn,.03+.10*horn)*X*k,.044*k,.036*k,A3(q*.08,-.02,.04)*k*horn,HIDE,None,(0,0,1))
def assassin():
    gl=race('shadow'); m,r=start('shadow_assassin'); S='spine_5'
    fn=lambda v:('spine_5' if v[2]>1.42 else 'spine_3' if v[2]>1.26 else 'pelvis' if v[2]>.68 or abs(v[0])<.07 else 'knee_r' if v[0]<0 else 'knee_l')
    on('pelvis'); smokecol(m,[A3(0,.02,1.72),A3(0,.0,1.56),A3(0,.0,1.32),A3(0,.02,1.08),A3(0,.05,.72),A3(0,.09,.34),A3(0,.12,.16)],[.085,.150,.105,.135,.200,.235,.16],fn,HIDE,12,.16,.90,.14)          # one ragged body, no feet
    for q,a in((-1,.4),(1,1.7)): smokecol(m,[A3(q*.10,.05,.90),A3(q*.20,.08,.50),A3(q*.25,.16,.10)],[.10,.11,.03],fn,ACC,7,.18,.9,.06,sd=a)
    m.vert([(1.44,.110,.10,0),(1.52,.155,.128,-.005),(1.62,.182,.138,-.005),(1.70,.150,.115,.0),(1.76,.08,.08,.015)],S,HULL,n=11,caps=(DARK,DARK),crease=34); on(S)
    for i in range(3): [m.arm([(q*.02,-.135,1.61-.055*i),(q*.09,-.140,1.625-.055*i),(q*.155,-.085,1.645-.055*i)],[.012,.016,.004],[.012,.012,.006],GLOW if i==1 else ORNG,5,2.) for q in(-1,1)]
    m.vert([(1.12,.150,.135,.01),(1.16,.158,.142,.01),(1.20,.145,.130,.01)],'pelvis',TEAM,n=11,crease=30); tabard(m,1.13,.50,.06,-.14,'pelvis',lean=.10)
    # deep pointed cowl with one long eye slit
    H='head'; on(H); hood(m,.0,1.93,HULL,1.08,.10,.20,ORNG); m.plate([(-.095,.012),(0,.024),(.095,.012),(.085,-.010),(0,-.004),(-.085,-.010)],(0,-.118,1.935),(1,0,0),UPz,(0,-1,0),H,HOT,.020,det=None); m.sheet([[A3(np.cos(t)*R,.0+np.sin(t)*R*.85,z-.05*abs(np.sin(2.5*t))) for t in np.radians(np.linspace(-30,210,11))] for z,R in((1.80,.115),(1.70,.185),(1.58,.225))],S,ACC,.014,away=(0,0,1.6),rim=ORNG,back=True)
    for i in range(4): shard(m,(0,.12+.02*i,1.72-.12*i),(0,1,.55),.30-.03*i,.034,HULL,.8,(1,0,0))
    u,l,w=J['upper_arm_r'],J['lower_arm_r'],J['wrist_r']; o=u+A3(.0,0,.02); dome(r,o,(-.55,0,1),(-1,0,-.2),(.110,.106,.095),'shoulder_r',HULL,0,92,-130,130,4,8,.02); on('shoulder_r'); [shard(r,o+A3(-.03-.05*i,.04,.08-.03*i),(-.6-.4*i,.7,1),.34-.07*i,.030,HULL,.8) for i in range(3)]
    r.tube(u,l,[(0,.050,.054),(.5,.046,.050),(1,.034,.036)],'upper_arm_r',HIDE,7); r.tube(l,w,[(0,.036,.038),(.35,.058,.062),(1,.034,.036)],'lower_arm_r',HULL,7,caps=(DARK,DARK)); on('lower_arm_r'); shard(r,l+A3(0,.04,.0),(-.3,1,.5),.30,.030,ORNG,.8); hand_s(r,.92,HIDE,HULL)
    save('voidsh_assassin','shadow_assassin',m,r); w=BP(); on('palm_r'); f=(0,0,1); w.tube((0,.16,0),(0,-.08,0),[(0,.012,.012),(.2,.024,.024),(1,.020,.022)],'palm_r',DARK,6,2.,f); w.arm([(0,-.06,.02),(0,-.24,.055),(0,-.46,.03),(0,-.66,-.07),(0,-.78,-.20)],[.055,.062,.050,.034,.003],[.020,.020,.016,.011,.003],ORNG,6,2.,side=(0,0,1),crease=24); [w.arm([(0,-.20,-.02),(0,-.24,-.12),(0,-.36,-.17)],[.022,.018,.003],[.014,.012,.003],HULL,5,2.,side=(0,1,0))]; w.arm([(0,-.10,.02),(0,-.26,.050),(0,-.46,.025)],[.014,.016,.003],[.026,.026,.02],GLOW,4,2.,side=(0,0,1)); weapon('voidsh_assassin','weapon_voidsh_assassin_dagger',w); return gl
def nightmare():
    gl=race('shadow'); m,r=start('shadow_nightmare'); S='spine_5'
    fn=lambda v:('spine_5' if v[2]>1.50 else 'spine_3' if v[2]>1.30 else 'pelvis'); on('pelvis')
    smokecol(m,[A3(0,-.02,1.80),A3(0,-.03,1.62),A3(0,-.0,1.34),A3(0,.02,1.08),A3(0,.14,.74),A3(0,.40,.42),A3(0,.78,.20),A3(0,1.22,.10)],[.12,.235,.165,.185,.180,.145,.10,.03],fn,HIDE,12,.12,.92,.05)
    m.vert([(1.50,.17,.15,-.02),(1.60,.25,.20,-.03),(1.71,.27,.205,-.03),(1.80,.18,.155,-.04)],S,HULL,n=11,caps=(DARK,DARK),crease=34); on(S); ball(m,(0,-.20,1.66),.085,HOT,8,k=5)
    for i in range(3): [m.arm([(q*.05,-.235+.03*i,1.70-.09*i),(q*.17,-.20+.03*i,1.72-.09*i),(q*.245-.0*i,-.06,1.74-.09*i)],[.020,.024,.008],[.02,.02,.01],ORNG,5,2.,side=(0,0,1)) for q in(-1,1)]
    for i in range(6): t=i/5; on(S if i<2 else 'pelvis'); shard(m,(0,.17+.02*i if i<4 else .30+.22*(i-4),1.74-.17*i if i<4 else .92-.30*(i-4)),(0,1,.6),.36-.03*i,.042,HULL,.8,(1,0,0))
    on('neck_1'); m.arm([(0,-.02,1.76),(0,-.10,1.88),(0,-.20,1.95)],[.13,.11,.10],[.14,.11,.10],HIDE,8); demon(m,(0,-.27,1.98),1.18,'head','jaw',1.15)
    tabard(m,1.20,.42,.075,-.175,'pelvis',lean=.05); m.vert([(1.17,.185,.165,.005),(1.21,.190,.17,.005),(1.25,.18,.16,.0)],'pelvis',TEAM,n=11,crease=30)
    flyer_arm(r,1.0,HIDE,HULL,ORNG,HIDE); on('shoulder_r'); [shard(r,J['upper_arm_r']+A3(-.04-.06*i,.04,.14-.04*i),(-.5-.4*i,.6,1),.36-.06*i,.040,HULL,.8) for i in range(3)]
    # legs melt into trailing wisps
    a,b,c_=[FN('animal_'+x) for x in('hip','knee','ankle')]; fl=near('animal_hip_r','animal_knee_r','animal_ankle_r'); on('animal_hip_r'); smokecol(r,[a+A3(0,0,.04),b+A3(0,.0,.05),c_,c_+A3(-.03,.18,-.28),c_+A3(-.04,.40,-.42)],[.135,.115,.085,.055,.012],fl,HIDE,8,.10,.95,.03)
    wing(r,(ACC,HULL),GLOW,.022,1.6,.042); save('voidsh_nightmare','shadow_nightmare',m,r); return gl
def ravage():
    """the ghost of the first picture, filled out: barrel chest, tree-trunk arms, thick smoke body"""
    gl=race('shadow'); m,r=start('shadow_ravage'); S='spine_5'
    fn=lambda v:('spine_5' if v[2]>1.86 else 'spine_2' if v[2]>1.56 else 'pelvis' if v[2]>.95 or abs(v[0])<.12 else 'knee_r' if v[0]<0 else 'knee_l'); on('pelvis')
    smokecol(m,[A3(0,-.02,2.34),A3(0,-.06,2.08),A3(0,-.05,1.78),A3(0,-.03,1.46),A3(0,.02,1.02),A3(0,.07,.55),A3(0,.10,.20)],[.26,.50,.40,.41,.47,.50,.40],fn,HIDE,15,.10,.80,.14)
    for q,a in((-1,.4),(1,1.9)): smokecol(m,[A3(q*.22,.0,1.20),A3(q*.36,.03,.72),A3(q*.42,.05,.30),A3(q*.46,.12,.06)],[.24,.26,.27,.12],fn,HULL,10,.12,.95,.10,sd=a); smokecol(m,[A3(q*.16,.24,1.25),A3(q*.22,.46,.75),A3(q*.30,.74,.28)],[.18,.20,.05],fn,ACC,8,.16,.8,.08,sd=a+1)
    # plated chest with a burning heart between open ribs
    m.vert([(1.88,.44,.34,-.06),(2.02,.56,.41,-.07),(2.18,.57,.40,-.06),(2.32,.42,.31,-.04),(2.40,.24,.20,-.06)],S,HULL,n=12,caps=(DARK,DARK),crease=34); on(S); ball(m,(0,-.36,2.03),.16,HOT,10,(1,1,1.2),k=6)
    for i in range(4):
        for q in(-1,1): m.arm([(q*(.05+.015*i),-.475+.03*i,2.24-.12*i),(q*.24,-.47+.03*i,2.27-.12*i),(q*.44-.02*q*i,-.28,2.29-.12*i)],[.034,.044,.014],[.034,.036,.02],ORNG if i%2 else HULL,6,2.2,side=(0,0,1),crease=34)
    m.vert([(1.40,.435,.345,-.03),(1.47,.445,.355,-.03),(1.54,.42,.34,-.035)],'pelvis',TEAM,n=14,crease=30); tabard(m,1.44,.72,.17,-.36,'pelvis',lean=.06)
    for i in range(5):
        for q in((-1,1) if i<3 else (0,)): shard(m,(q*.18,.30+.02*i,2.36-.20*i),(q*.4,1,.75),.62-.07*i,.075,HULL,.8,(1,0,0) if q==0 else (0,-1,0))
    on('neck_1'); m.arm([(0,-.05,2.28),(0,-.20,2.38),(0,-.30,2.44)],[.24,.20,.17],[.24,.19,.16],HIDE,9); demon(m,(0,-.42,2.46),1.75,'head','jaw',1.0,1.15)
    u,l,w=J['upper_arm_r'],J['lower_arm_r'],J['wrist_r']; s_='shoulder_r'; o=u+A3(-.06,0,.08); r.tube(J['shoulder_r']+A3(.05,0,-.03),u,[(0,.27,.27),(1,.24,.25)],s_,HIDE,10); dome(r,o,(-.5,0,1),(-1,0,-.2),(.36,.34,.31),s_,HULL,0,94,-145,145,4,11,.03,seam=(2,)); on(s_); [shard(r,o+A3(-.06-.11*i,.05,.30-.09*i),(-.45-.45*i,.35,1),.62-.10*i,.075,HULL if i%2 else ORNG,.8) for i in range(3)]
    fa=near('upper_arm_r','lower_arm_r','wrist_r'); s0=mark(r); r.arm([u,u*.5+l*.5,l,l*.55+w*.45,w+nrm(w-l)*.06],[.21,.215,.185,.235,.20],[.21,.22,.19,.245,.21],HIDE,10,2.2,side=(0,1,0),crease=70); bones(r,lambda v:'upper_arm_r' if (v-l)@nrm(l-u)<-.02 else 'lower_arm_r',s0); cuff(r,l,w,.10,1.05,.262,.272,'lower_arm_r',HULL,10,seam=(1,)); on('lower_arm_r'); f,L=seg('lower_arm_r','wrist_r'); out=f[2] if f[2][0]<0 else -f[2]; [shard(r,f[0]+f[3]*L*(.25+.35*i)+out*.24,out-f[3]*.7,.44,.06,ORNG if i else HULL,.8) for i in range(2)]; rune(r,f[0]+f[3]*L*.6+f[1]*.275,.10,f[1])
    i1,i2,i3=J['index_1_r'],J['index_2_r'],J['index_3_r']; r.tube(w,i1,[(0,.19,.21),(.6,.20,.235),(1.05,.15,.20)],'wrist_r',HIDE,9,caps=(None,DARK)); d=nrm(i3-i2)
    for o_ in(-.16,-.055,.055,.16): r.tube(i1+A3(0,o_,0),i2+A3(0,o_*1.15,0),[(0,.062,.066),(1,.060,.062)],'index_1_r',HIDE,6); r.arm([i2+A3(0,o_*1.15,0)-d*.02,i2+A3(0,o_*1.2,0)+d*.20,i2+A3(.05,o_*1.25,-.03)+d*.44],[.064,.052,.003],[.064,.052,.003],ORNG,6,2.,side=(0,1,0),crease=24)
    t1,t4=J['thumb_1_r'],J['thumb_4_END_r']; r.tube(t1,t4+nrm(t4-t1)*.16,[(0,.070,.070),(.5,.065,.065),(1,.003,.003)],'thumb_1_r',ORNG,6)
    save('voidsh_ravage','shadow_ravage',m,r); return gl
# ------------------------------------------------------------------ Titan: half through its own rift
def titan():
    gl=race('elf'); m,r=start('darkelf_titan'); CR[HULL]=(9,GLOW,.34); S='spine_5'; k=2.0
    s0=mark(m); m.arm([(0,.02,2.55),(0,-.03,2.95),(0,-.06,3.35),(0,-.08,3.75),(0,-.15,4.15)],[.50,.46,.50,.66,.50],[.42,.38,.42,.55,.45],DARK,12,2.4,crease=60); bones(m,near('pelvis','spine_2','spine_4','spine_5'),s0); m.rod((0,-.04,2.75),(0,-.10,3.8),.44,'spine_2',GLOW,10)
    m.vert([(2.42,.36,.30,-.02),(2.58,.62,.50,-.02),(2.80,.58,.47,-.03)],'pelvis',HULL,n=12,caps=(DARK,DARK),seam=(1,),crease=34)
    for z,w,b in((2.93,.54,'spine_1'),(3.12,.55,'spine_2'),(3.31,.60,'spine_3')): m.vert([(z-.07,w*.94,w*.82,-.05),(z,w*1.02,w*.90,-.05),(z+.07,w*.95,w*.83,-.05)],b,HULL,n=12,crease=34,caps=(DARK,DARK))
    m.vert([(3.48,.66,.56,-.08),(3.70,.98,.76,-.10),(3.98,1.10,.82,-.10),(4.24,.86,.66,-.12),(4.38,.50,.42,-.18)],S,HULL,n=14,caps=(DARK,DARK),seam=(1,2),crease=34); on(S)
    for q in(-1,1): m.plate([(-.32,.26),(.36,.24),(.42,-.10),(.14,-.40),(-.24,-.34)] if q>0 else [(.32,.26),(-.36,.24),(-.42,-.10),(-.14,-.40),(.24,-.34)],(q*.42,-.80,3.95),(1,0,0),UPz,nrm([q*.4,-1,.15]),S,HULL,.14,det=None,s1=.84)
    ball(m,(0,-.80,3.92),.26,BLACK,14); m.ring((0,-.88,3.92),(0,-1,.1),.42,.075,.10,GLOW,24); m.ring((0,-.90,3.92),(0,-1,.1),.31,.022,.10,HOT,24)
    # broken rift ring behind the shoulders with floating shards
    c=A3(0,1.05,4.05)
    for a0,a1 in((-38,38),(52,128),(142,205),(232,306)):
        T=np.radians(np.linspace(a0,a1,7)); m.arm([c+A3(np.cos(t)*2.05,0,np.sin(t)*2.05) for t in T],[.14,.20,.20,.22,.20,.20,.12],[.16]*7,HULL,6,3.,side=(0,1,0),crease=30); m.arm([c+A3(np.cos(t)*1.86,0,np.sin(t)*1.86) for t in T],[.03,.05,.05,.05,.05,.05,.02],[.05]*7,GLOW,4,2.,side=(0,1,0))
    for a in(45,135,215,320,90): t=np.radians(a); d=A3(np.cos(t),0,np.sin(t)); shard(m,c+d*2.30,d,.95 if a!=90 else 1.25,.15,ORNG if a!=90 else HULL,.6)
    [m.arm([(q*.45,.45,4.05),(q*.85,.85,4.25),(q*1.50,1.02,4.75)],[.16,.13,.10],[.16,.13,.10],DARK,7) for q in(-1,1)]
    # head: horned helm low between the shoulders
    on('neck_1'); m.arm([(0,-.30,4.12),(0,-.60,4.18),(0,-.80,4.22)],[.42,.36,.34],[.38,.34,.32],DARK,10); H='head'; on(H); o=A3(0,-.95,4.30); m.shell([[(q[0]*w,o[1]+y,o[2]+z+q[1]*h) for q in oval(1,1,12,2.5)] for y,z,w,h in((.34,.02,.22,.24),(.18,.06,.40,.42),(-.08,.05,.42,.40),(-.28,-.01,.33,.30),(-.42,-.05,.20,.18))],H,HULL,(DARK,DARK),crease=36,seam=(2,)); m.plate([(-.13,.42),(.13,.42),(.20,.08),(.12,-.36),(0,-.46),(-.12,-.36),(-.20,.08)],(0,o[1]-.40,o[2]+.0),(1,0,0),(0,.15,1),(0,-1,.15),H,ORNG,.10,det=None,s1=.8)
    for q in(-1,1): m.arm([(q*.16,o[1]-.44,o[2]+.03),(q*.27,o[1]-.36,o[2]+.09),(q*.37,o[1]-.20,o[2]+.19)],[.01,.060,.01],[.05,.06,.03],HOT,5,2.,side=(0,0,1)); blade(m,(q*.30,o[1]+.05,o[2]+.26),(q*1.02,o[1]-.35,o[2]+1.05),.17,.14,(q*.32,.12,-.06),HULL,None,(0,1,0)); m.arm([(q*.30,o[1]-.10,o[2]-.24),(q*.34,o[1]-.40,o[2]-.34),(q*.22,o[1]-.62,o[2]-.22)],[.08,.07,.006],[.08,.07,.006],ORNG,6,2.)
    for i,a in enumerate((-50,-25,0,25,50)): t=np.radians(a); shard(m,o+A3(np.sin(t)*.36,.10,.34*np.cos(t)+.05),(np.sin(t)*.7,.1,1),.62+.30*(i==2)+.12*(i%2),.085,ORNG if i%2 else HULL,.6)
    s0=mark(m); tabard(m,2.62,1.50,.30,-.52,'pelvis',lean=.10); [rune(m,(q*.55,-.52,2.62),.12,(q*.6,-1,0)) for q in(-1,1)] if 0 else None
    # tail: floating armour segments on a core of light
    T=[J[f'tail_{i}'] for i in range(1,11)]; s0=mark(m); m.arm([T[i] for i in(0,2,4,6,9)],[.26,.18,.13,.10,.02],[.26,.18,.13,.10,.02],GLOW,6,2.); bones(m,near('tail_2','tail_4','tail_6','tail_8'),s0)
    for i,b in enumerate(('tail_1','tail_3','tail_5','tail_7','tail_9')):
        a=J[b]; e=a+A3(0,.80,-.01); w=.42-.065*i; m.tube(a,e,[(0,w*.75,w*.7),(.3,w,w*.92),(.75,w*.86,w*.8),(1,w*.5,w*.45)],b,HULL,8,2.4,(0,0,1),(DARK,DARK),crease=34); on(b); shard(m,a+A3(0,.35,w*.9),(0,.6,1),.62-.08*i,.10,ORNG,.6,(1,0,0))
    on('tail_9'); shard(m,J['tail_10']+A3(0,.30,0),(0,1,0),1.1,.18,HULL,.5,(0,0,1))
    # arms
    u,l,w=J['upper_arm_r'],J['lower_arm_r'],J['wrist_r']; h_=J['thumb_2_r']; o=u+A3(-.04,0,.14); s_='shoulder_r'; r.tube(J[s_]+A3(.1,0,-.1),u,[(0,.36,.40),(1,.34,.38)],s_,DARK,10); dome(r,o,(-.5,0,1),(-1,0,-.2),(.66,.62,.56),s_,HULL,0,94,-145,145,5,12,.06,seam=(2,)); dome(r,o+A3(-.02,0,-.20),(-.5,0,1),(-1,0,-.2),(.71,.66,.57),s_,TEAM,60,94,-110,110,3,10,.05); on(s_); [shard(r,o+A3(-.12-.24*i,0,.56-.16*i),(-.45-.45*i,.1,1),1.15-.22*i,.14,ORNG if i%2==0 else HULL,.6) for i in range(3)]
    r.tube(u,l,[(0,.24,.26),(1,.20,.22)],'upper_arm_r',GLOW,8); r.tube(l,w,[(0,.20,.22),(1,.20,.22)],'lower_arm_r',GLOW,8); cuff(r,u,l,.22,.90,.34,.36,'upper_arm_r',HULL,10); cuff(r,l,w,.0,.40,.38,.40,'lower_arm_r',HULL,10,seam=(1,)); cuff(r,l,w,.47,1.02,.46,.48,'lower_arm_r',HULL,12,seam=(1,)); f,L=seg('lower_arm_r','wrist_r'); out=f[2] if f[2][0]<0 else -f[2]; on('lower_arm_r'); rune(r,f[0]+f[3]*L*.75+f[1]*.49,.18,f[1]); [shard(r,f[0]+f[3]*L*(.12+.40*i)+out*.40,out-f[3]*.8,.85,.12,ORNG if i else HULL,.6) for i in range(2)]
    d=nrm(w-l); r.tube(w-d*.05,w+d*.45,[(0,.30,.34),(.5,.38,.44),(1,.30,.38)],'wrist_r',DARK,10,caps=(None,DARK))
    p=w+d*.42; e2=nrm(A3(.35,-.05,-1))
    for o_ in(-.28,-.09,.10,.29): a=p+A3(-.08,o_,-.02); b=a+(d*.6+e2*.5)*.40; r.tube(a-d*.06,b,[(0,.105,.11),(1,.095,.10)],'wrist_r',HULL,6,caps=(DARK,DARK)); r.arm([b-e2*.03,b+e2*.28,b+e2*.62+A3(.10,0,0)],[.10,.075,.005],[.10,.075,.005],ORNG,6,2.,side=(0,1,0),crease=24)
    a,b=J['thumb_1_r']+A3(.30,-.30,.10),J['thumb_2_r']+A3(.42,-.40,.0); r.arm([a,b,b+A3(.05,.02,-.40)],[.12,.10,.005],[.12,.10,.005],ORNG,6,2.,side=(0,1,0),crease=24) if 0 else r.arm([w+A3(.10,-.30,-.05),w+A3(.02,-.48,-.35),w+A3(.10,-.40,-.75)],[.12,.10,.005],[.12,.10,.005],ORNG,6,2.,side=(0,1,0),crease=24)
    # legs
    P=[J['animal_'+x+'_r'] for x in('hip','knee','ankle','ball_fix_rot')]; Bn=['animal_'+x+'_r' for x in('hip','knee','ankle','ball_fix_rot')]; r.tube(P[0],P[1],[(0,.34,.40),(1,.20,.24)],Bn[0],DARK,8); r.tube(P[1],P[2],[(0,.20,.24),(1,.14,.17)],Bn[1],GLOW,8); r.tube(P[2],P[3],[(0,.15,.18),(1,.15,.17)],Bn[2],GLOW,6); cuff(r,P[0],P[1],.06,.90,.43,.50,Bn[0],HULL,10,seam=(1,)); cuff(r,P[1],P[2],.06,.48,.33,.38,Bn[1],HULL,10); cuff(r,P[1],P[2],.56,1.0,.27,.31,Bn[1],HULL,10); cuff(r,P[2],P[3],.12,1.0,.25,.29,Bn[2],HULL,8); on(Bn[1]); shard(r,P[1]+A3(0,-.32,.06),(0,-.25,1),1.0,.20,ORNG,.6)
    for x in'abc': p,q=J[f'animal_toe_{x}_1_r'],J[f'animal_toe_{x}_3_r']; r.tube(p+A3(0,.30,.12),q+A3(0,-.40,-.10),[(0,.17,.22),(.45,.17,.19),(.62,.14,.14),(1,.01,.01)],Bn[3],HULL if x!='b' else ORNG,7,crease=30)
    save('voidelf_titan','darkelf_titan',m,r,1024,dict(ao=.45,bev=.018,ns=5,spp=28)); CR.pop(HULL,None); return gl
U=dict(fire=fire,frost=frost,stone=stone,assassin=assassin,nightmare=nightmare,ravage=ravage,titan=titan)
if __name__=='__main__':
    for n in sys.argv[1:] or U: U[n]()
