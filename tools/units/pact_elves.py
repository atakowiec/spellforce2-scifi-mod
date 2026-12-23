"""Dark elves of the Void Cult: Shadowblade, Sorceress, Necromancer, Death Knight, Arachnis"""
from pactkit import *
def legs(r,sc=1.,mat=HULL,glowshin=False,spike=True):
    h,k,a,b=[q+'_r' for q in('hip','knee','ankle','ball')]; s=sc
    r.tube(J[h],J[k],[(0,.068*s,.076*s),(1,.046*s,.050*s)],h,DARK,8); cuff(r,J[h],J[k],.10,.84,.082*s,.092*s,h,mat,10)
    r.tube(J[k],J[a],[(.02,.040*s,.044*s),(1,.032*s,.034*s)],k,GLOW if glowshin else DARK,8); cuff(r,J[k],J[a],.10,.55,.066*s,.078*s,k,mat,10); cuff(r,J[k],J[a],.62,.98,.054*s,.062*s,k,mat,8)
    on(k); shard(r,J[k]+A3(0,-.065*s,.02),(0,-.15,1),.26*s,.050*s,ORNG if spike else mat,.6)
    x,y=J[a][0],J[a][1]-.02; foot(r,x,[(y+.075,.032*s,.07),(y+.01,.048*s,.135),(y-.09,.052*s,.10),(y-.15,.048*s,.07)],a,mat,(mat,None)); foot(r,x,[(y-.14,.048*s,.07),(y-.22,.038*s,.045),(y-.30,.006,.02)],b,mat,(None,mat))
def arm_(r,sc=1.,glow=True,hand=.80):
    u,l,w=[q+'_r' for q in('upper_arm','lower_arm','wrist')]; s=sc
    r.tube(J[u],J[l],[(0,.040*s,.044*s),(1,.036*s,.038*s)],u,DARK,8); r.tube(J[l],J[w],[(-.03,.036*s,.038*s),(1,.028*s,.028*s)],l,GLOW if glow else DARK,8); [cuff(r,J[l],J[w],a,b,.060*s*q,.064*s*q,l,HULL,8) for a,b,q in((.02,.34,1),(.42,1.0,1.02))]; hand_s(r,hand)
def spine(m,rows,mat=DARK):
    for b,w in rows: z=J[b][2]; y=J[b][1]; m.vert([(z-.02,w*.9,w*.76,y),(z+.02,w,w*.86,y),(z+.06,w,w*.86,y),(z+.09,w*.9,w*.76,y)],b,mat,n=10,crease=30)
def hood(m,y0,z0,mat=ACC,k=1.,peak=0,back=0,rim=ORNG):
    P_=[]
    for yy,R,zc,e,fw in((-.150,.098,0,1.24,.045),(-.105,.120,.005,1.26,.03),(-.02,.130,.010,1.22,.0),(.07,.115,.0,1.12,0),(.14,.075,-.025+back*.5,1.,0),(.185+back,.004,-.045+back,1.,0)):
        t=np.radians(np.linspace(-66,246,12)); P_.append(np.c_[np.cos(t)*R*k,y0+yy*k-fw*np.clip(np.sin(t),0,1)**2,z0+(zc+np.sin(t)*R*e+peak*np.clip(np.sin(t),0,1)**6)*k])
    m.sheet(P_,kit_b.B,mat,.016,away=(0,y0,z0-.02),rim=rim); ball(m,(0,y0-.01*k,z0),.094*k,BLACK,10,(1,1,1.2),6)
def eyes(m,y,z,w=.040,h=.012,tilt=.02,mat=HOT): [m.arm([(q*w*.40,y-.004,z),(q*w,y,z+tilt*.45),(q*w*1.75,y+.014,z+tilt)],[.004,h,.002],[.010,.012,.004],mat,5,2.,side=(0,0,1)) for q in(-1,1)]
# ------------------------------------------------------------------ Shadowblade: slim masked duellist, two long void blades, scarf tails
def shadowblade():
    gl=race('elf'); c,r=start('darkelf_shadowblade'); S='spine_5'; H='head'
    c.vert([(.98,.095,.085,.01),(1.05,.128,.108,.01),(1.12,.120,.100,.01)],'pelvis',DARK,n=10,caps=(DARK,None)); spine(c,(('spine_1',.104),('spine_2',.096),('spine_3',.100),('spine_4',.110)))
    c.vert([(1.07,.140,.120,.01),(1.10,.150,.130,.01),(1.15,.146,.126,.01),(1.18,.132,.112,.01)],'pelvis',TEAM,n=12,crease=30); on('pelvis'); c.plate([(-.05,.03),(.05,.03),(0,-.07)],(0,-.125,1.125),(1,0,0),UPz,(0,-1,0),'pelvis',ORNG,.028,det=None); tabard(c,1.09,.46,.060,-.112,'pelvis',lean=.10)
    c.vert([(1.44,.104,.092,0),(1.50,.146,.118,-.004),(1.60,.178,.134,-.008),(1.68,.160,.118,.0),(1.74,.090,.085,.015),(1.77,.06,.06,.02)],S,HULL,n=12,seam=(1,),caps=(DARK,None)); on(S)
    for q in(-1,1): c.plate([(-.060,.07),(.075,.08),(.092,.0),(.045,-.10),(-.030,-.11)] if q>0 else [(.060,.07),(-.075,.08),(-.092,.0),(-.045,-.10),(.030,-.11)],(q*.080,-.120,1.60),(1,0,0),UPz,nrm([q*.45,-1,.12]),S,HULL,.034,s1=.80)
    c.path([(-.150,-.105,1.71),(-.05,-.165,1.60),(.06,-.160,1.50),(.115,-.105,1.42)],.016,S,ORNG,5); shard(c,(0,-.158,1.60),(0,0,1),.16,.026,GLOW,.8)
    c.vert([(1.70,.128,.120,.012),(1.75,.140,.134,.012),(1.80,.128,.124,.014),(1.84,.100,.106,.014)],S,TEAM,n=12,crease=60)                                                        # scarf
    # closed mask, swept crest
    c.vert([(1.80,.052,.070,.0),(1.86,.090,.108,-.005),(1.94,.104,.118,.0),(2.02,.088,.104,.012),(2.07,.040,.055,.025)],H,HULL,n=12,caps=(DARK,HULL),seam=(2,)); on(H); c.plate([(-.030,.10),(.030,.10),(.052,.03),(.030,-.07),(0,-.125),(-.030,-.07),(-.052,.03)],(0,-.098,1.930),(1,0,0),UPz,(0,-1,.05),H,DARK,.030,det=None); eyes(c,-.136,1.930,.034,.014,.030); c.plate([(-.006,.12),(.006,.12),(.004,-.10),(-.004,-.10)],(0,-.128,1.925),(1,0,0),UPz,(0,-1,.05),H,ORNG,.016,det=None)
    blade(c,(0,-.06,2.04),(0,.40,2.22),.055,.020,(0,-.02,.07),HULL,GLOW,(0,-.35,1)); [blade(c,(q*.085,.0,1.97),(q*.13,.34,2.12),.038,.018,(q*.02,-.02,.04),ORNG,None,(0,-.3,1)) for q in(-1,1)]
    # two scarf tails on their own bones
    for q,b in((-1,'cloth_1_r'),(1,'cloth_1_l')):
        c.sheet([[(q*.10-.055*w*k+q*.012*i,.135+.055*i+.02*abs(k),1.12-.21*i-(0 if i<4 else .10*(1-abs(k)))) for k in(-1,-.35,.35,1)] for i,w in enumerate((.8,1.,1.15,1.25,1.3))],b,TEAM,.012,away=(0,-1,1),rim=ORNG,back=True)
        c.sheet([[(q*.075+.05*k,.150+.022*i,1.70-.17*i) for k in(-1,0,1)] for i in range(4)],S,TEAM,.012,away=(0,-1,1.5),rim=ORNG,back=True)
    u='upper_arm_r'; o=J[u]+A3(0,0,.015); dome(r,o,(-.55,0,1),(-1,0,-.2),(.135,.128,.112),'shoulder_r',HULL,0,92,-130,130,4,9,.02,seam=(2,)); on('shoulder_r'); blade(r,o+A3(-.02,.02,.085),o+A3(-.23,.16,.30),.052,.022,A3(-.05,0,.03),HULL,None,(.5,0,.8)); dome(r,o+A3(-.008,0,-.045),(-.55,0,1),(-1,0,-.2),(.146,.138,.112),'shoulder_r',ORNG,66,92,-90,90,3,8,.014)
    arm_(r,1.22,False,.98); f,L=seg('lower_arm_r','wrist_r'); out=f[2] if f[2][0]<0 else -f[2]; on('lower_arm_r'); blade(r,f[0]+f[3]*.16+out*.045,f[0]-f[3]*.13+out*.17,.040,.014,out*.02,HULL,None,f[3]); r.plate([(-.012,.04),(.012,.04),(.008,.17),(-.008,.17)],f[0]+out*.074,f[1],f[3],out,'lower_arm_r',GLOW,.010,det=None); legs(r,1.18)
    save('voidelf_shadowblade','darkelf_shadowblade',c,r); w=BP(); on('palm_r'); f=(0,0,1)
    w.tube((0,.22,0),(0,-.10,0),[(0,.012,.012),(.08,.026,.026),(.2,.016,.018),(1,.018,.020)],'palm_r',DARK,6,2.,f); blade(w,(0,-.09,.02),(0,-.16,-.17),.030,.018,(0,.03,0),ORNG,None,(0,1,0)); blade(w,(0,-.09,-.02),(0,-.13,.14),.026,.018,(0,.03,0),ORNG,None,(0,1,0)); blade(w,(0,-.10,0),(0,-1.08,.10),.072,.017,(0,0,-.13),HULL,GLOW,(0,0,-1),6,8); w.plate([(-.012,-.16),(.012,-.16),(.004,-.62),(-.004,-.62)],(0,0,-.040),(0,0,1),(0,1,-.05),(1,0,0),'palm_r',GLOW,.018,det=None); w.plate([(-.012,-.16),(.012,-.16),(.004,-.62),(-.004,-.62)],(0,0,-.040),(0,0,1),(0,1,-.05),(-1,0,0),'palm_r',GLOW,.018,det=None)
    weapon('voidelf_shadowblade','weapon_voidelf_shadowblade_dagger',w); return gl
# ------------------------------------------------------------------ Sorceress: empty hood, halo of shards, floating rune plates
def sorceress():
    gl=race('elf'); m,r=start('darkelf_sorceress'); S='spine_4'; y=-.045
    spine(m,(('spine_1',.092),('spine_2',.084),('spine_3',.090))); m.vert([(1.385,.092,.082,y),(1.45,.130,.110,y),(1.55,.156,.126,y-.008),(1.625,.132,.098,y),(1.685,.06,.06,y+.02)],S,HULL,n=12,seam=(2,),caps=(DARK,DARK)); on(S); m.panel([(-.028,-.09),(.028,-.09),(.070,.05),(0,.09),(-.070,.05)],y-.120,ORNG,.02,None,z=1.53); rune(m,(0,y-.152,1.545),.040,(0,-1,.1),HOT)
    m.vert([(1.05,.120,.105,y+.02),(1.10,.146,.126,y+.01),(1.15,.142,.122,y+.01),(1.19,.112,.098,y)],'pelvis',ORNG,n=12,caps=(DARK,DARK),crease=30)
    robe(m,((1.09,.115,-.03),(.90,.150,-.02),(.68,.20,0),(.46,.23,.01)),ACC,'pelvis',12,.05,sq=.95)
    for a,L,mt in((0,.80,TEAM),(38,.64,HULL),(-38,.64,HULL),(80,.74,HULL),(-80,.74,HULL),(126,.88,HULL),(-126,.88,HULL),(180,.94,TEAM)):
        t=np.radians(a); d=A3(np.sin(t),-np.cos(t),0); X=A3(np.cos(t),np.sin(t),0); O=A3(0,y+.02,1.08)+d*.172; Z=nrm(UP-d*.34); n=nrm(np.cross(X,Z)); n=n if n@d>0 else -n; m.plate([(-.070,0),(.070,0),(.098,-L*.55),(0,-L),(-.098,-L*.55)],O,X,Z,n,'pelvis',mt,.026,det=None,s1=.9); m.plate([(-.010,-.08),(.010,-.08),(.005,-L*.78),(-.005,-L*.78)],O+n*.024,X,Z,n,'pelvis',GLOW if mt==HULL else ORNG,.010,det=None)
    H='head'; on(H); hood(m,0,1.875); eyes(m,-.104,1.872)
    for q in(-1,1): blade(m,(q*.085,-.03,1.97),(q*.20,.10,2.38),.040,.024,(q*.07,.0,-.02),HULL,None,(0,1,0))
    on(S); c=A3(0,.24,1.80)
    for i,a in enumerate(np.linspace(-118,118,9)): t=np.radians(a); d=A3(np.sin(t),.10,np.cos(t)); L=.46 if i%2==0 else .30; shard(m,c+d*(.45+.03*(i%2)),d,L,.058,HULL if i%2==0 else ORNG,.4); shard(m,c+d*.31,d,.13,.022,GLOW,1.)
    m.ring(c,(0,1,0),.335,.014,.014,GLOW,24)
    s0=mark(m); cape(m,((1.64,.15,0),(1.46,.19,.01),(1.25,.225,.03),(.95,.27,.07),(.60,.33,.12),(.30,.39,.17)),12,168,ACC,'cloak_1_l',.09,11); bones(m,lambda v:('cloak_1' if v[2]>1.5 else 'cloak_2' if v[2]>1.3 else 'cloak_3')+('_r' if v[0]<0 else '_l'),s0)
    u='upper_arm_r'; o=J[u]+A3(-.075,0,.075); dome(r,o,(-.5,0,1),(-1,0,-.2),(.140,.130,.118),'shoulder_r',HULL,0,88,-140,140,4,10,.02,seam=(2,)); dome(r,o+A3(-.012,0,-.052),(-.5,0,1),(-1,0,-.2),(.156,.142,.120),'shoulder_r',TEAM,58,94,-110,110,3,9,.018); on('shoulder_r'); shard(r,o+A3(-.03,.0,.16),(-.55,.1,1),.32,.044,ORNG,.5); ball(r,o+A3(.02,0,-.02),.055,GLOW,10)
    arm_(r,.95,True,.74); legs(r,.95,HULL,True); save('voidelf_sorceress','darkelf_sorceress',m,r)
    w=BP(); on('palm_r'); f=(0,0,1); w.tube((0,.95,0),(0,-.62,0),[(0,.004,.004),(.06,.020,.020),(1,.018,.018)],'palm_r',DARK,6,2.,f); [w.tube((0,a,0),(0,a-.07,0),[(0,.018,.018),(.5,.034,.034),(1,.018,.018)],'palm_r',ORNG,8,2.,f) for a in(.62,.30,-.28,-.55)]
    for q in(-1,1): blade(w,(q*.02,-.60,0),(q*.05,-1.26,0),.044,.022,(q*.21,0,0),HULL,None,(1,0,0))
    hole(w,(0,-.93,0),.092,(.25,.3,1.)); weapon('voidelf_sorceress','weapon_voidelf_sorceress_staff',w); return gl
# ------------------------------------------------------------------ Necromancer: mitre, bell robe, soul tanks, green light
def skull(m,o,k,mat=CONC,eye=GLOW,n=8):
    o=A3(*o); m.vert([(o[2]-.02*k,.052*k,.055*k,o[1]-.01*k),(o[2]+.05*k,.088*k,.095*k,o[1]),(o[2]+.13*k,.092*k,.105*k,o[1]+.01*k),(o[2]+.20*k,.045*k,.055*k,o[1]+.02*k)],kit_b.B,mat,x=o[0],n=n,caps=(mat,mat)); m.vert([(o[2]-.085*k,.040*k,.030*k,o[1]-.045*k),(o[2]-.01*k,.056*k,.042*k,o[1]-.040*k)],kit_b.B,mat,x=o[0],n=6,caps=(mat,mat))
    for q in(-1,1): m.rod(o+A3(q*.038,-.070,.060)*k,o+A3(q*.040,-.106,.058)*k,.026*k,kit_b.B,DARK,6,low=False); m.rod(o+A3(q*.038,-.090,.060)*k,o+A3(q*.040,-.110,.058)*k,.014*k,kit_b.B,eye,5,low=False)
    m.plate([(-.012*k,0),(.012*k,0),(0,.03*k)],o+A3(0,-.088,.020)*k,(1,0,0),UPz,(0,-1,0),kit_b.B,DARK,.012*k,det=None)
def necromancer():
    gl=race('necro'); m,r=start('darkelf_necromancer'); S='spine_4'; y=-.045
    s0=mark(m); robe(m,((1.20,.115,y),(1.08,.155,y+.01),(.86,.205,-.02),(.60,.265,0),(.34,.325,.01),(.10,.385,.02)),ACC,'pelvis',16,.02,fold=.09,sq=.95,mats=[ACC,ACC,ACC,ACC,ORNG]); bones(m,lambda v:'pelvis' if v[2]>.65 or abs(v[0])<.09 else 'knee_r' if v[0]<0 else 'knee_l',s0)
    m.vert([(1.12,.150,.134,y+.01),(1.16,.160,.142,y+.01),(1.21,.146,.128,y)],'pelvis',ORNG,n=12,crease=30); on('pelvis'); skull(m,(0,-.185,1.10),.62)
    s0=mark(m); tabard(m,1.03,.88,.125,-.215,'pelvis',lean=.27); bones(m,lambda v:'pelvis',s0)
    spine(m,(('spine_1',.108),('spine_2',.104),('spine_3',.110)),ACC); m.vert([(1.40,.112,.098,y),(1.50,.150,.125,y),(1.60,.158,.126,y),(1.68,.09,.085,0)],S,HULL,n=12,caps=(DARK,DARK)); on(S)
    m.vert([(1.46,.265,.205,.0),(1.56,.250,.196,.0),(1.66,.180,.150,.005),(1.75,.105,.110,.01)],S,[ORNG,ACC,ACC],n=14,crease=60); m.sheet([[A3(np.cos(t)*R,.02+np.sin(t)*R*.85,z+.05*np.sin(t)) for t in np.radians(np.linspace(-20,200,9))] for z,R in((1.70,.120),(1.80,.150),(1.94,.205))],S,HULL,.016,away=(0,0,1.8),rim=ORNG,back=True)  # tall collar
    m.path([(-.14,-.14,1.62),(0,-.19,1.50),(.14,-.14,1.62)],.014,S,ORNG,5); skull(m,(0,-.190,1.44),.50)
    # skull face under a split mitre
    H='head'; on(H); skull(m,(0,-.045,1.855),1.0); m.vert([(1.955,.118,.128,-.02),(1.985,.126,.136,-.02),(2.02,.120,.130,-.018)],H,ORNG,n=12,caps=(DARK,None))
    for s_ in(-1,1): m.sheet([[A3(np.cos(t)*.118*w,-.018+s_*(np.sin(t)*.126*w+(.012 if h>2.1 else 0)),h-(0 if j else 0)) for t in np.radians(np.linspace(4,176,7))] for j,(h,w) in enumerate(((2.01,1.),(2.16,1.14),(2.32,1.02),(2.46,.62),(2.58,.10)))],H,HULL,.016,away=(0,-.02,2.2),rim=ORNG,back=DARK,seam=(1,))
    m.plate([(0,.085),(.050,.0),(0,-.085),(-.050,.0)],(0,-.158,2.20),(1,0,0),(0,.02,1),(0,-1,0),H,GLOW,.022,det=None,s1=.8); m.plate([(0,.055),(.014,.0),(0,-.055),(-.014,.0)],(0,-.176,2.20),(1,0,0),(0,.02,1),(0,-1,0),H,DARK,.014,det=None); [m.plate([(-.010,-.05),(.010,-.05),(0,.06)],(x,-.150+.04*abs(x)*5,2.33),(1,0,0),(0,.1,1),(0,-1,.1),H,GLOW,.020,det=None) for x in(-.045,0,.045)]
    # soul tanks
    on(S); m.box((0,.205,1.56),(.34,.13,.30),S,DARK,.02)
    for x,z0,h,R in((-.165,1.38,.52,.082),(.165,1.38,.52,.082),(0,1.46,.62,.092)):
        yy=.27 if x else .30; m.vert([(z0-.06,R*.7,R*.7,yy),(z0-.02,R*1.12,R*1.12,yy),(z0+.03,R*1.12,R*1.12,yy)],S,ORNG,x=x,n=10,p=2.,caps=(DARK,DARK)); m.vert([(z0+.02,R*.94,R*.94,yy),(z0+h*.5,R,R,yy),(z0+h,R*.94,R*.94,yy)],S,GLOW,x=x,n=10,p=2.); m.vert([(z0+h-.01,R*1.12,R*1.12,yy),(z0+h+.04,R*1.10,R*1.10,yy),(z0+h+.12,R*.5,R*.5,yy),(z0+h+.20,.012,.012,yy)],S,HULL,x=x,n=10,p=2.,caps=(DARK,HULL)); [m.rod((x+np.cos(a)*R*1.05,yy+np.sin(a)*R*1.05,z0),(x+np.cos(a)*R*1.05,yy+np.sin(a)*R*1.05,z0+h),.011,S,ORNG,4,low=False) for a in np.radians((30,90,150))]
        ball(m,(x,yy+R*.62,z0+h*.66),R*.50,HOT,8,(1,1,1.2),5); [ball(m,(x+q*R*.2,yy+R*1.06,z0+h*.69),R*.13,DARK,5,(1,1,1.6),4) for q in(-1,1)]
    [m.path([(q*.17,.22,1.40),(q*.24,.12,1.34),(q*.20,-.02,1.42)],.020,S,DARK,6) for q in(-1,1)]
    # wide sleeves
    u,l,w_=[q+'_r' for q in('upper_arm','lower_arm','wrist')]; o=J[u]+A3(-.03,0,.03); dome(r,o,(-.5,0,1),(-1,0,-.2),(.115,.115,.10),'shoulder_r',HULL,0,92,-140,140,4,9,.02); r.tube(J[u],J[l],[(0,.066,.072),(.6,.064,.070),(1.04,.060,.068)],u,ACC,10); r.tube(J[l],J[w_],[(-.04,.058,.066),(.40,.072,.084),(.80,.092,.116,-.010),(.96,.104,.134,-.016),(1.0,.104,.134,-.016)],l,[ACC,ACC,ACC,ORNG],12,caps=(None,DARK)); hand_s(r,.80,CONC,CONC); x=J['ankle_r'][0]; foot(r,x,[(.02,.05,.10),(-.12,.052,.09),(-.30,.03,.04)],'ankle_r',HULL,(None,HULL))
    save('voidelf_necromancer','darkelf_necromancer',m,r); w=BP(); on('palm_r'); f=(0,0,1); w.tube((0,.95,0),(0,-.66,0),[(0,.006,.006),(.05,.024,.024),(1,.019,.019)],'palm_r',DARK,6,2.,f); [w.tube((0,a,0),(0,a-.09,0),[(0,.020,.020),(.5,.036,.036),(1,.020,.020)],'palm_r',ORNG,6,2.,f) for a in(.70,.24,-.30,-.60)]
    for i in range(5): a=np.pi*2/5*i; d=A3(np.cos(a),0,np.sin(a)); w.arm([d*.03+A3(0,-.64,0),d*.135+A3(0,-.78,0),d*.140+A3(0,-.92,0),d*.05+A3(0,-1.08,0),d*.012+A3(0,-1.22,0)],[.014,.018,.018,.014,.003],[.014,.018,.018,.014,.003],ORNG if i else HULL,5,2.,side=np.cross(d,[0,1,0]))
    w.tube((0,-.72,0),(0,-1.03,0),[(0,.02,.02),(.3,.085,.085),(.65,.080,.080),(1,.010,.010)],'palm_r',GLOW,10,2.,f,crease=70); w.tube((0,-.79,-.055),(0,-.93,-.06),[(0,.02,.02),(.5,.045,.045),(1,.02,.02)],'palm_r',HOT,8,2.,f); weapon('voidelf_necromancer','weapon_voidelf_necromancer_staff',w); return gl
# ------------------------------------------------------------------ Death Knight: burning empty armour on an armoured void beast
def deathknight():
    gl=race('elf'); m,r=start('darkelf_shadowknight'); A='Aanimal_'; bk=A+'spine_3'
    names=[A+'pelvis',A+'spine_3',A+'spine_5',A+'spine_8']
    # barrel of the beast
    s0=mark(m); R=[]; 
    for y,z,w,h in((1.00,1.72,.10,.14),(.86,1.70,.27,.32),(.60,1.66,.34,.40),(.25,1.60,.33,.38),(-.15,1.60,.34,.42),(-.48,1.62,.33,.44),(-.70,1.66,.24,.34),(-.80,1.70,.10,.16)): o=oval(w,h,12,2.3); R.append(np.c_[o[:,0],np.full(len(o),y),z+o[:,1]])
    m.shell(R,bk,DARK,(DARK,DARK),crease=60); bones(m,near(*names),s0)
    # armour hoops over the back, glowing gaps
    for i,(y0,y1,w,h,b) in enumerate(((.98,.62,.40,.44,A+'pelvis'),(.56,.26,.39,.43,A+'spine_3'),(-.02,-.34,.39,.45,A+'spine_5'),(-.40,-.74,.40,.47,A+'spine_8'))):
        P=[]
        for y,k in((y0,.90),(y0*.7+y1*.3,1.02),(y0*.3+y1*.7,1.03),(y1,.92)): t=np.radians(np.linspace(-28,208,11)); P.append(np.c_[np.cos(t)*w*k,np.full(11,y),1.63+np.sin(t)*h*k])
        m.sheet(P,b,HULL,.022,away=(0,(y0+y1)/2,1.6),rim=ORNG,seam=(1,))
    m.rod((0,.70,1.98),(0,-.60,2.02),.075,bk,GLOW,8); on(A+'pelvis'); [shard(m,(0,.92-.16*i,2.08),(0,.55,1),.26,.040,ORNG,.5,(1,0,0)) for i in range(2)]
    # caparison in the player's colour
    for q in(-1,1): m.sheet([[A3(q*(.40+.05*i),y,1.62-.20*i-(.10*abs(np.sin(4*y)) if i==3 else 0)) for y in(-.32,-.10,.14,.36,.58)] for i in range(4)],bk,TEAM,.014,away=(0,.1,1.4),rim=ORNG,back=ACC)
    # neck and head
    s0=mark(m); N=[J['Aneck_1'],J['Aneck_2'],J['Aneck_3'],J['Aneck_4'],J['Aneck_5'],J['Ahead']]; m.arm([N[0]+A3(0,.14,.02),N[1]+A3(0,.06,-.06),N[2],N[3],N[5]+A3(0,.02,.02)],[.23,.19,.15,.13,.12],[.30,.24,.19,.16,.14],DARK,10,2.2,side=(1,0,0),crease=60); fn=near('Aneck_1','Aneck_3','Aneck_5'); bones(m,fn,s0)
    s0=mark(m)
    for i in range(5):
        t=i/4; p=N[0]*(1-t)+N[4]*t+A3(0,.17-.05*t,.05); kit_b.B='Aneck_1'; blade(m,p+A3(0,-.08,0),p+A3(0,.24,.22),.080-.008*i,.030,(0,0,.03),HULL if i%2==0 else ORNG,None,(0,-.6,1)); p=p+A3(0,-.30+.04*i,-.06); m.arm([p+A3(-.19+.02*i,.06,0),p+A3(-.12,-.05,-.01),p+A3(0,-.09,-.02),p+A3(.12,-.05,-.01),p+A3(.19-.02*i,.06,0)],.085,.022,HULL,6,3.,side=(0,-.5,1))
    bones(m,near('Aneck_1','Aneck_3','Aneck_5'),s0)
    on('Ahead'); h=J['Ahead']; m.shell([[(q[0]*w,h[1]+y,h[2]+z+q[1]*hh) for q in oval(1,1,10,2.4)] for y,z,w,hh in((.14,.02,.08,.09),(.02,.03,.14,.16),(-.16,-.01,.13,.14),(-.34,-.09,.088,.10),(-.50,-.17,.070,.075),(-.56,-.19,.045,.05))],'Ahead',HULL,(DARK,DARK),crease=50,seam=(2,)); m.plate([(-.055,.18),(.055,.18),(.045,-.22),(0,-.32),(-.045,-.22)],(0,h[1]-.20,h[2]+.115),(1,0,0),(0,1,.30),(0,-.3,1),'Ahead',ORNG,.026,det=None)
    for q in(-1,1): m.arm([(q*.085,h[1]-.30,h[2]+.005),(q*.118,h[1]-.19,h[2]+.045),(q*.140,h[1]-.08,h[2]+.09)],[.008,.028,.004],[.02,.02,.01],HOT,5,2.,side=(0,0,1)); blade(m,(q*.09,h[1]+.0,h[2]+.12),(q*.26,h[1]+.34,h[2]+.50),.052,.038,(q*.10,-.02,-.06),HULL,None,(0,1,.3))
    # tail of smoke-black shards
    s0=mark(m); T=[J[f'Atail_{i}'] for i in(1,3,5,6,7,8)]; m.arm([T[0]+A3(0,-.06,.02)]+T[1:]+[T[-1]+A3(0,.05,-.35)],[.10,.13,.15,.15,.12,.09,.01],[.09,.11,.12,.12,.10,.07,.01],ACC,8,2.,crease=60); bones(m,near('Atail_1','Atail_3','Atail_5','Atail_7'),s0)
    # legs of the beast
    q=lambda n:J[A+n+'_r']; f1,f2,f3,f4,f5=[q('fh_'+n) for n in('upper_arm','lower_arm','wrist','index_1','index_2')]; B1,B2,B3,B4=[A+'fh_'+n+'_r' for n in('upper_arm','lower_arm','wrist','index_1')]
    r.tube(q('fh_shoulder')+A3(0,0,-.05),f1,[(0,.14,.20),(.6,.12,.15),(1,.09,.10)],A+'fh_shoulder_r',DARK,8); r.tube(f1,f2,[(0,.10,.12),(.4,.105,.13),(1,.075,.085)],B1,DARK,8); r.tube(f2,f3,[(0,.075,.085),(1,.055,.06)],B2,DARK,8); r.tube(f3,f4,[(0,.055,.06),(1,.050,.055)],B3,GLOW,8); cuff(r,f1,f2,.0,.9,.125,.150,B1,HULL); cuff(r,f2,f3,.05,.92,.096,.110,B2,HULL,10); cuff(r,f3,f4,.10,1.0,.082,.090,B3,HULL,8); on(B2); shard(r,f2+A3(0,-.10,.02),(0,-.2,1),.34,.065,ORNG,.6)
    hoof=lambda p,b:r.vert([(.0,.105,.125,p[1]-.05),(.06,.100,.115,p[1]-.04),(.17,.070,.080,p[1]),(.24,.062,.066,p[1])],b,HULL,x=p[0],n=8,caps=(DARK,None),seam=(1,)); hoof(f4,B4)
    h1,h2,h3,h4=[q(n) for n in('hip','knee','ankle','toe_a_1')]; C1,C2,C3,C4=[A+n+'_r' for n in('hip','knee','ankle','toe_a_1')]; r.tube(h1+A3(0,.02,.10),h2,[(0,.13,.22),(.4,.14,.22),(1,.085,.11)],C1,DARK,8); r.tube(h2,h3,[(0,.085,.11),(1,.055,.065)],C2,DARK,8); r.tube(h3,h4,[(0,.055,.065),(1,.052,.055)],C3,GLOW,8); cuff(r,h1+A3(-.02,.02,.06),h2,.05,.85,.165,.235,C1,HULL,10); cuff(r,h2,h3,.08,.85,.105,.125,C2,HULL,10); cuff(r,h3,h4,.12,1.0,.082,.092,C3,HULL,8); on(C2); shard(r,h3+A3(0,.09,.05),(0,.35,1),.32,.055,ORNG,.6); hoof(h4,C4)
    # rider
    P='pelvis_sfk'; S='spine_sfk_2'; o=J[S]; y=1.52; on(P); m.vert([(2.98,.15,.15,y),(3.06,.185,.165,y),(3.16,.170,.150,y),(3.22,.135,.120,y)],P,HULL,n=12,caps=(DARK,DARK),seam=(1,)); m.vert([(3.19,.125,.11,y),(3.28,.120,.105,y),(3.38,.13,.11,y)],'spine_sfk_1',GLOW,n=10)
    m.vert([(3.33,.140,.125,y),(3.42,.200,.165,y),(3.56,.250,.190,y),(3.68,.215,.160,y),(3.75,.13,.12,y)],S,HULL,n=12,seam=(1,2),caps=(DARK,DARK)); on(S); m.panel([(-.05,-.13),(.05,-.13),(.12,.06),(0,.13),(-.12,.06)],1.0,ORNG,.03,None,z=3.55) if 0 else m.plate([(-.05,-.13),(.05,-.13),(.12,.06),(0,.13),(-.12,.06)],(0,y-.185,3.55),(1,0,0),UPz,(0,-1,.05),S,ORNG,.03,det=None); rune(m,(0,y-.225,3.56),.060,(0,-1,.05),HOT)
    # helmet: cage around a flame, crown of blades
    H='head'; on(H); z=J[H][2]; ball(m,(0,y,z+.10),.092,HOT,10,(1,1,1.3)); m.sheet([[A3(np.cos(t)*R,y+np.sin(t)*R*1.1,zz) for t in np.radians(np.linspace(-52,232,12))] for zz,R in((z-.04,.115),(z+.06,.135),(z+.16,.135),(z+.25,.10),(z+.29,.02))],H,HULL,.022,away=(0,y,z+.1),rim=ORNG,back=DARK,seam=(2,)); [m.arm([(x,y-.135-.01*(x==0),z+.20),(x*1.02,y-.150,z+.08),(x*.75,y-.145,z-.05)],[.012,.013,.010],[.014,.014,.01],HULL,5,2.) for x in(-.062,-.021,.021,.062)]
    for a,L in((-90,.38),(-50,.30),(-130,.30),(-10,.26),(190,.26)): d=pol(1,a); shard(m,A3(0,y,z+.24)+d*.115,A3(d[0]*.35,d[1]*.35,1),L,.036,ORNG,.5,np.cross(d,UP))
    s0=mark(m); cape(m,((3.70,.20,y),(3.50,.27,y+.03),(3.20,.33,y+.10),(2.85,.40,y+.20),(2.50,.50,y+.34)),6,174,TEAM,S,.09,11,front=(0,1.0,3.3),mats=lambda k:TEAM); bones(m,lambda v:S if v[2]>3.35 else P,s0)
    u,l,w_,h_,k_,a_=[J[n+'_r'] for n in('upper_arm','lower_arm','wrist','hip','knee','ankle')]; o=u+A3(-.01,0,.03); dome(r,o,(-.5,0,1),(-1,0,-.2),(.185,.175,.150),'shoulder_r',HULL,0,94,-140,140,4,10,.024,seam=(2,)); dome(r,o+A3(-.01,0,-.07),(-.5,0,1),(-1,0,-.2),(.200,.185,.150),'shoulder_r',TEAM,62,94,-105,105,3,8,.02); on('shoulder_r'); [shard(r,o+A3(-.05-.09*i,0,.17-.05*i),(-.5-.4*i,0,1),.36-.08*i,.045,ORNG,.5) for i in range(2)]
    r.tube(u,l,[(0,.060,.065),(1,.050,.055)],'upper_arm_r',GLOW,8); r.tube(l,w_,[(0,.05,.055),(1,.045,.05)],'lower_arm_r',GLOW,8); cuff(r,u,l,.25,.88,.085,.092,'upper_arm_r'); cuff(r,l,w_,.02,.45,.088,.096,'lower_arm_r'); cuff(r,l,w_,.52,1.0,.080,.088,'lower_arm_r'); f,L=seg('wrist_r','palm_r'); r.box((0,0,.05),(.11,.075,.13),'wrist_r',DARK,.0,fr=f); r.box((0,.04,.03),(.10,.03,.10),'wrist_r',HULL,.0,fr=f)
    r.tube(h_,k_,[(0,.085,.095),(1,.06,.065)],'hip_r',DARK,8); cuff(r,h_,k_,.08,.90,.105,.118,'hip_r',HULL,10); r.tube(k_,a_,[(0,.055,.06),(1,.045,.05)],'knee_r',GLOW,8); cuff(r,k_,a_,.04,.50,.088,.10,'knee_r',HULL,10); cuff(r,k_,a_,.58,1.0,.076,.088,'knee_r',HULL,8); on('knee_r'); shard(r,k_+A3(0,-.08,.03),(0,-.2,1),.28,.055,ORNG,.6); x,yy,z=a_; r.shell([[(x+q[0]*w,yy+y1,z-.10+q[1]*hh) for q in oval(1,1,8,2.6)] for y1,w,hh in((.09,.05,.06),(-.04,.065,.085),(-.18,.058,.055),(-.33,.01,.015))],'ankle_r',HULL,(HULL,HULL))
    save('voidelf_shadowknight','darkelf_shadowknight',m,r)
    w=BP(); on('palm_r'); f=(0,0,1); w.tube((0,.26,0),(0,-.10,0),[(0,.02,.02),(.1,.038,.038),(.22,.022,.024),(1,.024,.026)],'palm_r',DARK,6,2.,f); blade(w,(0,-.10,.0),(0,-.26,-.30),.045,.030,(0,.05,0),ORNG,None,(0,1,0)); blade(w,(0,-.10,0),(0,-.26,.30),.045,.030,(0,.05,0),ORNG,None,(0,1,0)); w.tube((0,-.10,0),(0,-1.50,0),[(0,.075,.022),(.12,.105,.026),(.60,.115,.024),(.82,.125,.020),(1,.003,.003)],'palm_r',HULL,8,2.,(1,0,0),crease=20); [w.plate([(-.018,-.18),(.018,-.18),(.012,-1.12),(-.012,-1.12)],(0,0,0),(0,0,1),(0,1,0),(q,0,0),'palm_r',GLOW,.034,det=None) for q in(-1,1)]; [blade(w,(0,-1.08,q*.09),(0,-1.00,q*.25),.05,.018,(0,-.05,0),HULL,None,(0,1,0)) for q in(-1,1)]; weapon('voidelf_shadowknight','weapon_voidelf_shadowknight_sword',w); w=BP(); shield_(w); weapon('voidelf_shadowknight','weapon_voidelf_shadowknight_shield',w); return gl
def shield_(m):
    on('lower_arm_attach_l'); Z=(0,1,0); n=(0,0,1); P=[(-.30,-.34),(0,-.46),(.30,-.34),(.34,-.05),(.24,.36),(0,.74),(-.24,.36),(-.34,-.05)]
    m.plate(P,(0,0,.02),(1,0,0),Z,n,B_,ORNG,.05,det=None,s1=.98); m.plate([(a*.88,b*.90) for a,b in P],(0,.01,.06),(1,0,0),Z,n,B_,HULL,.05,det=None,s1=.86); m.plate([(-.09,-.30),(.09,-.30),(.13,.10),(0,.50),(-.13,.10)],(0,0,.10),(1,0,0),Z,n,B_,TEAM,.035,det=None,s1=.9); ball(m,(0,-.02,.15),.085,BLACK,10,k=5); m.ring((0,-.02,.155),(0,0,1),.12,.022,.03,GLOW,16)
    for q in(-1,1): blade(m,(q*.27,-.28,.06),(q*.36,-.62,.02),.045,.03,(q*.05,0,0),HULL,None,(1,0,0)); blade(m,(q*.22,.30,.06),(q*.40,.56,.02),.04,.03,(0,0,.02),HULL,None,(1,0,0))
B_='lower_arm_attach_l'
def shield():
    """hangs on the left forearm: same place and size as the original shield"""
    q=load_static(PU+'weapon_darkelf_shadowknight_shield.drs')[0]['V'][:,[0,2,1]]; print('orig shield',q.min(0).round(2),q.max(0).round(2))
# ------------------------------------------------------------------ Arachnis: walking altar on spider legs
def arachnis():
    gl=race('elf'); m,r=start('darkelf_arachnis'); S='spine07'
    # spider body, a carved black platform
    s0=mark(m); R=[]
    for y,z,w,h in((-.42,1.02,.16,.16),(-.25,1.02,.42,.30),(.10,1.02,.60,.40),(.60,1.02,.66,.44),(1.05,1.03,.52,.38),(1.25,1.05,.32,.26)): o=oval(w,h,12,2.8); R.append(np.c_[o[:,0],np.full(len(o),y),z+o[:,1]])
    m.shell(R,'root',HULL,(HULL,DARK),crease=40,seam=(2,3)); on('root'); [rune(m,(q*.67,.55,1.12),.13,(q,0,.15)) for q in(-1,1)]; [m.plate([(-.08,.0),(.08,.0),(0,-.55)],(q*.22,-.40,1.02),(1,0,0),(0,-.2,1),(0,-1,0),'root',ORNG,.05,det=None) for q in(-1,1)]; [ball(m,(x,-.40,1.16+.05*(abs(x)<.1)),.055,HOT,8,k=5) for x in(-.26,-.09,.09,.26)]
    # shrine on the abdomen
    T='tail'; on(T); m.vert([(.62,.35,.45,2.35),(.90,.80,1.05,2.35),(1.25,1.02,1.32,2.35),(1.48,1.00,1.30,2.35),(1.58,.90,1.18,2.35)],T,[DARK,HULL,HULL,ORNG],n=16,p=2.3,caps=(DARK,CONC),crease=36,seam=(2,)); m.rod((0,1.05,1.12),(0,1.5,1.18),.24,T,DARK,10)
    m.vert([(1.56,.62,.82,2.35),(1.80,.56,.74,2.35),(1.84,.62,.82,2.35),(1.92,.60,.78,2.35)],T,[STEEL,ORNG,STEEL],n=12,p=2.,caps=(None,DARK),crease=30); [m.ring((0,2.35,1.595),UP,.96*k,.03,.03,GLOW,24) for k in(.92,)]
    for i in range(6):
        a=60*i+30; x,y=np.cos(np.radians(a))*.80,2.35+np.sin(np.radians(a))*1.05; h=1.15+(.45 if y>2.6 else 0); m.arm([(x,y,1.45),(x*1.04,y+(y-2.35)*.04,1.45+h*.35),(x*.92,y-(y-2.35)*.08,1.45+h*.72),(x*.62,y-(y-2.35)*.35,1.45+h*1.12)],[.13,.115,.085,.006],[.13,.115,.085,.006],[HULL,HULL,HULL],6,2.4,crease=24); m.arm([(x*1.02,y,1.45+h*.30),(x*1.0,y,1.45+h*.40)],[.135,.125],[.135,.125],ORNG,6,2.4)
    hole(m,(0,2.35,2.55),.30,(.2,-.5,1.),20); m.ring((0,2.35,2.55),(-.45,.25,1),.60,.035,.06,HULL,24); [m.vert([(1.90,.05,.05,2.35+b),(2.02,.05,.05,2.35+b),(2.09,.012,.012,2.35+b)],T,[CONC,HOT],x=a,n=6,p=2.) for a,b in((-.38,.2),(.38,.2),(-.30,-.35),(.30,-.35))]
    on(T); m.arm([(0,3.45,1.25),(0,4.05,1.45),(0,4.45,1.95),(0,4.35,2.50)],[.30,.20,.12,.004],[.24,.16,.10,.004],HULL,8,2.4,crease=30,seam=(1,))
    for q in(-1,1): m.sheet([[A3(q*(.98+.03*i),2.35+b,1.42-.18*i-(.10*(1-abs(b)/.6) if i==3 else 0)) for b in(-.6,-.2,.2,.6)] for i in range(4)],T,TEAM,.02,away=(0,2.35,1.2),rim=ORNG,back=ACC)
    # priestess
    s0=mark(m); m.arm([J['spine00']+A3(0,-.02,-.10),J['spine02']+A3(0,-.03,0),J['spine04']+A3(0,-.02,.08),A3(0,.05,1.86)],[.34,.25,.20,.24],[.30,.21,.17,.20],DARK,10,2.4,side=(1,0,0),crease=60); bones(m,near('spine00','spine02','spine04','spine06'),s0)
    for b,z,w in(('spine00',1.28,.33),('spine02',1.42,.27),('spine04',1.58,.235),('spine05',1.74,.24)): m.vert([(z-.03,w*.98,w*.84,J[b][1]-.02),(z+.04,w*1.06,w*.92,J[b][1]-.02),(z+.10,w*.96,w*.82,J[b][1]-.02)],b,HULL,n=10,crease=30)
    m.vert([(1.86,.24,.20,.06),(2.05,.36,.28,.05),(2.28,.44,.32,.07),(2.46,.36,.26,.12),(2.60,.18,.17,.17),(2.72,.13,.13,.18)],S,HULL,n=12,caps=(DARK,DARK),seam=(1,2)); on(S); m.plate([(-.09,-.26),(.09,-.26),(.20,.08),(0,.22),(-.20,.08)],(0,-.25,2.22),(1,0,0),(0,.05,1),(0,-1,.1),S,ORNG,.05,det=None); rune(m,(0,-.315,2.24),.12,(0,-1,.1),HOT); tabard(m,1.46,.95,.15,-.26,'spine00',lean=.30)
    # silver mask and a fan of blades
    on('head'); m.vert([(2.72,.10,.12,.02),(2.86,.175,.20,-.01),(3.04,.205,.22,.0),(3.20,.17,.19,.03),(3.29,.08,.10,.05)],'head',DARK,n=12,caps=(DARK,DARK)); m.plate([(-.13,.17),(0,.22),(.13,.17),(.155,.03),(.09,-.15),(0,-.25),(-.09,-.15),(-.155,.03)],(0,-.175,2.99),(1,0,0),UPz,(0,-1,.05),'head',ORNG,.06,det=None,s1=.72); eyes(m,-.238,3.015,.062,.020,.045); m.plate([(-.008,.0),(.008,.0),(.006,-.17),(-.006,-.17)],(0,-.232,2.97),(1,0,0),UPz,(0,-1,.05),'head',DARK,.014,det=None)
    for i,a in enumerate((-78,-50,-24,0,24,50,78)): t=np.radians(a); d=A3(np.sin(t),.12,np.cos(t)); blade(m,A3(0,.06,3.05)+d*.15,A3(0,.10,3.05)+d*(.86-.12*abs(i-3)*.6),.070,.030,A3(0,.05,0),HULL if i%2 else ORNG,None,np.cross(d,[0,1,0]))
    # arms with claws
    u,l,w_=[J[n+'_r'] for n in('upper_arm','lower_arm','wrist')]; o=u+A3(-.02,0,.05); dome(r,o,(-.5,0,1),(-1,0,-.2),(.30,.27,.24),'shoulder_r',HULL,0,94,-140,140,4,10,.03,seam=(2,)); dome(r,o+A3(-.01,0,-.10),(-.5,0,1),(-1,0,-.2),(.32,.29,.24),'shoulder_r',TEAM,62,94,-105,105,3,8,.03); on('shoulder_r'); [shard(r,o+A3(-.08-.14*i,0,.26-.08*i),(-.5-.4*i,.1,1),.55-.12*i,.065,ORNG,.5) for i in range(2)]
    r.tube(u,l,[(0,.10,.11),(1,.085,.09)],'upper_arm_r',DARK,8); r.tube(l,w_,[(0,.08,.085),(1,.06,.065)],'lower_arm_r',GLOW,8); cuff(r,u,l,.25,.92,.135,.145,'upper_arm_r'); cuff(r,l,w_,.0,.40,.150,.160,'lower_arm_r',HULL,10); cuff(r,l,w_,.46,.98,.140,.150,'lower_arm_r',HULL,10); r.tube(w_,J['mid00_r'],[(0,.08,.09),(.6,.10,.13),(1,.07,.11)],'wrist_r',DARK,8)
    for a,b,oy in(('index00','index02',0),('mid00','mid02',0),('mid00','mid02',.09)):
        A,E=J[a+'_r']+A3(0,oy,0),J[b+'_r']+A3(0,oy,0); d=nrm(E-A); r.tube(A-d*.04,E+d*.42,[(0,.040,.040),(.35,.045,.045),(1,.003,.003)],a+'_r',ORNG,6)
    r.tube(J['thumb00_r'],J['thumb02_r']+nrm(J['thumb02_r']-J['thumb01_r'])*.15,[(0,.045,.045),(1,.003,.003)],'thumb00_r',ORNG,6)
    # eight legs
    for n in('leg_fr','leg_side_fr','leg_side_bck','leg_bck'):
        a,b,c_,d=[J[f'{n}_{q}_r'] for q in('upper','lower','ankle','toe')]; k=1.0 if n in('leg_fr','leg_bck') else .84; B1,B2,B3=[f'{n}_{q}_r' for q in('upper','lower','ankle')]; fr=(0,0,1)
        r.tube(a,b,[(0,.10*k,.12*k),(1,.075*k,.085*k)],B1,DARK,6,front=fr); cuff(r,a,b,.16,.94,.155*k,.175*k,B1,HULL,8,front=fr); r.rod(b+A3(0,-.11,0)*k,b+A3(0,.11,0)*k,.10*k,B2,GLOW,8); r.tube(b,c_,[(0,.08*k,.09*k),(.12,.13*k,.16*k),(.6,.12*k,.14*k),(1,.075*k,.08*k)],B2,HULL,8,front=fr,seam=(1,)); on(B2); e=nrm(b-(a+c_)/2); shard(r,b+e*.18*k,e+UP*.3,.62*k,.085*k,ORNG,.5); r.tube(c_,d,[(0,.085*k,.10*k),(.10,.115*k,.13*k),(.55,.075*k,.085*k),(1,.004,.004)],B3,HULL,6,front=fr,crease=24)
    save('voidelf_arachnis','darkelf_arachnis',m,r); return gl
U=dict(shadowblade=shadowblade,sorceress=sorceress,necromancer=necromancer,deathknight=deathknight,arachnis=arachnis)
if __name__=='__main__':
    for n in sys.argv[1:] or U: U[n]()
