"""Void Herald, second version: forged dark iron with tarnished brass rims, muscle and torn cloth under the plates, bone horns, broken eclipse halo.
python pact_titan.py   (DRAFT=1 = quick). Same file names as the first version (pact_beasts.titan)."""
from pact_beasts import *; import tex as TX_,makeunit as MU,pactkit as PK_
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,distance_transform_edt,zoom,label
BRASS,FLESH,CLOTH=STEEL,CONC,ACC
def look():
    race('elf'); pal(hull=(66,60,76),dark=(20,18,26),glow=(150,46,255),orng=(150,136,116),steel=(132,104,70),acc=(44,30,62),team=(206,204,214),sp=(66,22,30,84,8)); tex.PAL[HOT]=((222,150,255),10); tex.PAL[FLESH]=((46,34,58),30); tex.PAL[BLACK]=((5,3,8),2); tex.GLOWS[:]=[GLOW,HOT]; CR.clear()
base_paint=PK_._paint
def forged(k,uv,size):
    """brass rim and engraved lines follow the outline of every plate; hammer marks, soot, scratches; muscle fibres with burning veins; ringed horn; woven, dirty cloth"""
    from scipy.spatial import cKDTree
    col,idm=base_paint(k,uv,size); col=col.astype('f4'); idm=idm.copy(); u=size/2048; P_=uv.copy(); P_[...,1]=1-P_[...,1]; P_*=size; im=Image.new('L',(size,size),255); dr=ImageDraw.Draw(im); [dr.polygon([tuple(x) for x in P_[f]],fill=int(k['m'][f])) for f in range(len(k['F']))]; pure=np.asarray(im); ok=(pure<255)&(idm!=GLOW)&(idm!=HOT); idm[ok]=pure[ok]; inside=distance_transform_edt(pure<255)/u; R_=np.random.default_rng(5)
    def n(s,sd,sy=None):
        q=2 if s*u>=3 else 1; h=size//q; a=gaussian_filter(np.random.default_rng(sd).normal(size=(h,h)).astype('f4'),((sy or s)*u/q,s*u/q),mode='wrap'); a/=a.std(); return zoom(a,2,order=1,grid_mode=True,mode='nearest') if q==2 else a
    big,mid,fine,grit=n(60,1),n(16,2),n(4,3),n(1.2,4); H=idm==HULL; d=distance_transform_edt(H&(pure==HULL))/u; w3=lambda a:a[...,None]
    band=lambda a,b,s=1.:np.clip((d-a)/s+.5,0,1)*np.clip((b-d)/s+.5,0,1)
    # iron: hammered, blued, sooty
    t=np.array((60,55,69.))*w3(1+.16*big+.13*mid+.09*fine+.06*grit)+w3(np.clip(big-.5,0,1.5))*np.array((3,-3,9.)); dents=np.clip(-n(9,6)-.9,0,2); t*=w3(1-.22*dents)
    sc=np.clip(n(26,7,.7)*n(40,8,40)-1.6,0,1.5)+np.clip(n(.7,9,22)*n(40,10,40)-1.7,0,1.5); t+=w3(sc)*np.array((58,54,64.))
    lb,nl=label(H&(pure==HULL)); from scipy.ndimage import maximum; mx=np.r_[0,maximum(d,lb,np.arange(1,nl+1))][lb]; bigp=np.clip((mx-13)/8,0,1); rim=band(0,3.1); t=t*(1-w3(rim))+w3(rim)*(w3(bigp)*np.array((124,98,68.))+w3(1-bigp)*np.array((78,72,82.)))*w3(1+.18*mid+.16*fine+.10*grit)*(1-.55*w3(np.clip(n(12,11)-.2,0,1)))      # brass, black where tarnished
    for a,b,q in((3.1,5.0,.26),(12.5,14.0,.45),(30,31.6,.55)): t*=w3(1-(1-q)*band(a,b))
    for a,b in((5.2,6.4),(14.2,15.4),(31.8,33.0)): t+=w3(band(a,b))*34
    tooth=(np.sin(np.arange(size)*2*np.pi/(11*u))[None]*np.sin(np.arange(size)*2*np.pi/(11*u))[:,None]>.12); t*=w3(1-.42*band(7.4,11.6)*tooth*bigp)
    col=np.where(w3(H),t,col)
    # muscle
    F=idm==FLESH; fib=n(26,12,1.6)+.7*n(60,13,3.2); t=np.array((50,36,62.))*w3(1+.30*fib+.18*mid+.08*grit)+w3(np.clip(fib-.9,0,1.5))*np.array((34,16,44.)); col=np.where(w3(F),t,col)
    # horn and bone
    O=idm==ORNG; t=np.array((150,136,116.))*w3(1+.10*n(3,14,40)+.10*n(40,15,3)+.12*big+.06*grit); t=t*(1-w3(np.clip(-mid-.35,0,1.3))*np.array((.38,.42,.40))); col=np.where(w3(O),t,col)
    S_=idm==BRASS; t=np.array((132,104,70.))*w3(1+.20*mid+.16*fine+.10*grit)*w3(1-.55*np.clip(n(18,16)-.1,0,1.1)); col=np.where(w3(S_),t,col)
    for M_,c in((CLOTH,(44,30,62.)),(TEAM,(214,212,220.))):
        m=idm==M_; t=np.array(c)*w3((1+.20*n(9,17,70)+.10*n(5,23,30)+.10*mid+.06*grit)*(1-.55*np.clip(n(44,18)-.1,0,1.2))*(.62+.38*np.clip(inside/26,0,1))); col=np.where(w3(m),t,col)
    # cracks: thin, light inside, only in some places
    q=size//2; y,x=np.mgrid[0:q,0:q]/q; c=16; P=R_.uniform(-.05,1.05,(int(c*c*1.3),2)); wx,wy=[zoom(n(18,s),.5,order=0)[:q,:q]*.0045 for s in(19,20)]; dd,_=cKDTree(P).query(np.c_[(x+wx).ravel(),(y+wy).ravel()],k=2,workers=4); e=zoom((dd[:,1]-dd[:,0]).reshape(q,q),2,order=1,grid_mode=True,mode='nearest'); fine_=np.exp(-(e/.0010)**2)*H*(d>30); col=col*(1-.45*w3(fine_)); hot=n(80,21)
    for mt,wd,th in((HULL,.0013,.75),(FLESH,.0017,.30)):
        m=idm==mt; w=wd*np.clip(1+.6*mid,.25,2.2)*np.clip((hot-th)*2.2,0,1.3); g_=m&(e<w)&(d>22 if mt==HULL else inside>16); hal=np.exp(-np.maximum(e-w,0)/(wd*2.6))*np.clip((hot-th)*2,0,1)*m*np.clip((inside-10)/14,0,1); col=col*(1-w3(hal)*.62)+np.array((120,34,214.))*w3(hal)*.62; col[g_]=tex.PAL[GLOW][0]; idm[g_]=GLOW; core=g_&(e<w*.35); col[core]=tex.PAL[HOT][0]; idm[core]=HOT
    return np.clip(col,0,255).astype('u1'),idm
def horn(m,a,d,bend,L,w,mat=ORNG,n=6,k=6,flat=.9):
    """curved, tapering horn with a thick root"""
    a,d,bend=A3(*a),nrm(d),A3(*bend); T=np.linspace(0,1,k); P=[a-d*w*.5+d*L*t+bend*t*t for t in T]; W=[w*(1.12 if t==0 else 1)*max((1-t)**.75,.02) for t in T]; s=np.cross(d,bend+A3(.01,.013,.007)); m.arm(P,W,[x*flat for x in W],mat,n,2.,side=nrm(s),crease=50)
def rag(m,P0,P1,W0,W1,bone,mat,out,k=4,r=5,fold=.05,tear=.28,seed=0,bow=0.,back=True,th=.012):
    """torn strip of cloth from the line P0 (half width W0) to P1"""
    R=np.random.default_rng(seed); P0,P1,W0,W1,o=[A3(*x) for x in(P0,P1,W0,W1,out)]; o=nrm(o); L=np.linalg.norm(P1-P0); cut=R.uniform(0,1,k)*tear; cut[k//2]*=.25; G_=[]
    for i in range(r):
        t=i/(r-1); G_.append([P0+(P1-P0)*t*(1-cut[j]*t**3)+(W0*(1-t)+W1*t)*(2*j/(k-1)-1)+o*(fold*(.35+t)*np.sin(j*2.3+seed+t*2.2)+bow*4*t*(1-t)) for j in range(k)])
    m.sheet(G_,bone,mat,th,away=(P0+P1)/2-o*2,back=mat if back else False)
def lames(m,A,E,L,bone,mat=HULL,n=11,**k):
    """overlapping plates around a limb: (t0,t1,width,depth), the lower edge flares"""
    for t0,t1,w,d in L: m.tube(A,E,[(t0,w*.88,d*.88),(t0+(t1-t0)*.25,w*.99,d*.99),(t1,w*1.06,d*1.06)],bone,mat,n,2.4,caps=(DARK,DARK),crease=40,**k)
def herald():
    look(); gl=[(150,46,255),(222,150,255)]; m,r=start('darkelf_titan'); MU.paint=forged; S='spine_5'
    # ---- body: muscle, then plates
    s0=mark(m); m.arm([(0,.02,2.50),(0,-.02,2.80),(0,-.05,3.10),(0,-.08,3.45),(0,-.10,3.80),(0,-.12,4.12),(0,-.22,4.34)],[.46,.52,.50,.62,.84,.74,.40],[.38,.44,.43,.52,.62,.54,.36],FLESH,10,2.3,crease=70); bones(m,near('pelvis','spine_2','spine_4',S),s0)
    m.vert([(2.40,.40,.34,-.02),(2.50,.60,.50,-.02),(2.66,.66,.55,-.02),(2.78,.62,.51,-.03),(2.84,.55,.45,-.03)],'pelvis',HULL,n=12,caps=(DARK,DARK),crease=34); m.vert([(2.74,.655,.545,-.03),(2.80,.68,.565,-.03),(2.86,.655,.545,-.03)],'pelvis',BRASS,n=12,caps=(DARK,DARK),crease=30)
    for z,w,b in((2.96,.555,'spine_1'),(3.10,.560,'spine_2'),(3.24,.585,'spine_3'),(3.38,.625,'spine_4')): m.vert([(z-.085,w*1.05,w*.92,-.05),(z+.04,w*.98,w*.86,-.05),(z+.085,w*.88,w*.77,-.05)],b,HULL,n=12,crease=34,caps=(DARK,DARK))
    # chest shell, open in front around the void
    on(S); m.sheet([[A3(np.cos(a)*w,-.10+np.sin(a)*dp,z) for a in np.radians(np.linspace(-52,232,14))] for z,w,dp in((3.46,.70,.58),(3.62,.90,.72),(3.84,1.04,.82),(4.06,1.02,.80),(4.26,.82,.66),(4.38,.60,.50))],S,HULL,.07,away=(0,-.1,3.9),seam=(2,),rim=BRASS)
    for q in(-1,1):
        m.plate([(-.30,.27),(.18,.33),(.38,.16),(.40,-.16),(.10,-.42),(-.16,-.36),(-.05,-.05)] if q>0 else [(.30,.27),(-.18,.33),(-.38,.16),(-.40,-.16),(-.10,-.42),(.16,-.36),(.05,-.05)],(q*.52,-.74,3.97),(1,0,0),UPz,nrm([q*.50,-1,.22]),S,HULL,.12,det=None,s1=.90)
        m.plate([(-.14,.17),(.12,.19),(.25,.06),(.24,-.12),(.05,-.25),(.02,-.02)] if q>0 else [(.14,.17),(-.12,.19),(-.25,.06),(-.24,-.12),(-.05,-.25),(-.02,-.02)],(q*.56,-.865,4.00),(1,0,0),UPz,nrm([q*.50,-1,.22]),S,HULL,.07,det=None,s1=.86)
        for i,(z,l) in enumerate(((3.80,.74),(3.66,.68),(3.53,.60),(3.41,.50))): m.arm([(q*.80,-.42,z+.10),(q*.72,-.66,z+.05),(q*.52,-.84,z-.0),(q*.30,-.93,z-.05),(q*(.13+.02*i),-.93,z-.02)],[.050,.062,.058,.046,.012],[.050,.055,.052,.042,.012],ORNG,7,2.,side=(0,0,1),crease=60)   # ribs close over the void
    ball(m,(0,-.66,3.90),.30,BLACK,14,k=7); m.ring((0,-.86,3.92),(0,-1,.1),.345,.030,.05,GLOW,20); m.ring((0,-.875,3.92),(0,-1,.1),.302,.012,.05,HOT,20); m.ring((0,-.84,3.92),(0,-1,.1),.43,.055,.09,BRASS,20)
    for i in range(8): t=i*np.pi/4+.39; horn(m,(np.cos(t)*.45,-.87,3.92+np.sin(t)*.45),(np.cos(t),-.35,np.sin(t)),(0,-.02,0),.20,.034,BRASS,4,4)
    # spine blades on the back
    for z,b,l in((4.22,S,.62),(3.98,S,.74),(3.72,S,.70),(3.46,'spine_4',.56),(3.24,'spine_3',.48),(3.02,'spine_2',.42)): on(b); horn(m,(0,.44 if z<3.6 else .62,z),(0,1,.45),(0,.0,.26),l,.10,ORNG,6,6,.55)
    # high collar of blades
    on(S)
    for i,a in enumerate(np.linspace(-14,194,7)):
        t=np.radians(a); c=A3(np.cos(t)*.60,-.10+np.sin(t)*.44,4.30); L=.52+.34*np.sin(t)**2; blade(m,c,c+A3(np.cos(t)*.34,np.sin(t)*.26,1)*L,.105,.04,(np.cos(t)*-.07,np.sin(t)*-.07,0),HULL,None,(-np.sin(t),np.cos(t),0),6,5)
    # ---- broken eclipse behind the shoulders
    c=A3(0,1.02,4.12); at=lambda a,R_:c+A3(np.cos(np.radians(a))*R_,0,np.sin(np.radians(a))*R_)
    for a0,a1 in((-30,34),(47,133),(146,208),(222,262),(276,316)):
        T=np.linspace(a0,a1,max(5,int((a1-a0)/10))); e=np.minimum(1,np.minimum(np.arange(len(T)),np.arange(len(T))[::-1])*.45+.18); m.arm([at(a,1.93) for a in T],[.10]*len(T),[.13*x for x in e],HULL,6,3.,side=(0,1,0),crease=30); m.arm([at(a,1.76) for a in T],[.030]*len(T),[.022*x for x in e],GLOW,4,2.,side=(0,1,0)); m.arm([at(a,1.67) for a in T[1:-1]],[.05]*(len(T)-2),[.028]*(len(T)-2),BRASS,4,2.,side=(0,1,0))
        for j,a in enumerate(np.arange(a0+9,a1-3,20.)): p=at(a,2.02); d=nrm(p-c); s_=nrm(np.cross(d,(0,1,0))); horn(m,p,d,s_*(.10 if a<90 or a>270 else -.10),.50 if j%2 else .30,.060,HULL,5,5,.6)
    horn(m,at(90,2.0),(0,0,1),(0,.12,0),1.25,.12,HULL,7,7,.5); R1=np.random.default_rng(3)
    for a in(40,140,214,269,322,350,190,66): p=at(a+R1.uniform(-4,4),R1.uniform(2.05,2.45))+A3(0,R1.uniform(-.2,.2),0); f=nrm(R1.normal(size=3)); m.tube(p-f*.09,p+f*R1.uniform(.07,.15),[(0,.02,.03),(.3,.085,.06),(.7,.07,.075),(1,.02,.02)],S,HULL,5,2.,crease=10)
    # ---- head: narrow helm, bone mask, crown of long horns
    on('neck_1'); m.arm([(0,-.24,4.10),(0,-.50,4.17),(0,-.78,4.22)],[.40,.33,.28],[.38,.33,.28],FLESH,12,crease=70); H='head'; on(H); o=A3(0,-.95,4.30)
    m.shell([[(q[0]*w,o[1]+y,o[2]+z+q[1]*h) for q in oval(1,1,12,2.3)] for y,z,w,h in((.42,.10,.16,.18),(.30,.10,.30,.33),(.06,.09,.36,.40),(-.14,.07,.345,.385),(-.30,.05,.29,.33))],H,HULL,(DARK,DARK),crease=40)
    for q in(-1,1):
        X=lambda P:[(q*x,y) for x,y in P]; pl=lambda P,O,n,mt,th,s1=.9:m.plate(X(P),A3(q*O[0],o[1]+O[1],o[2]+O[2]),(1,0,0),UPz,nrm([q*n[0],n[1],n[2]]),H,mt,th,det=None,s1=s1)
        pl([(-.10,.20),(.12,.13),(.17,-.02),(.10,-.06),(-.09,-.0)],(.11,-.37,.20),(.45,-1,.45),HULL,.07)                    # brow
        pl([(-.115,.12),(-.04,.10),(.03,-.02),(.09,-.03),(.08,-.17),(-.01,-.34),(-.10,-.40)],(.105,-.42,.05),(.62,-1,.05),ORNG,.05)   # mask, two faces meet at the nose
        m.arm([(q*.075,o[1]-.475,o[2]+.090),(q*.16,o[1]-.425,o[2]+.105),(q*.255,o[1]-.33,o[2]+.150)],[.008,.030,.008],[.03,.035,.02],HOT,5,2.,side=(0,0,1))
        pl([(-.07,.16),(.07,.19),(.09,-.10),(.0,-.32),(-.06,-.24)],(.29,-.20,-.10),(1,-.45,-.1),HULL,.05)                   # cheek guard
        on('jaw'); horn(m,(q*.13,o[1]-.36,o[2]-.31),(q*.25,-1,-.1),(0,-.02,.20),.34,.042,ORNG,6,6); horn(m,(q*.22,o[1]-.20,o[2]-.30),(q*.6,-1,-.25),(-q*.05,-.05,.26),.46,.05,ORNG,6,6); m.arm([(q*.24,o[1]-.02,o[2]-.20),(q*.21,o[1]-.26,o[2]-.31),(q*.08,o[1]-.42,o[2]-.36),(0,o[1]-.45,o[2]-.36)],[.05,.06,.055,.05],[.06,.05,.045,.045],HULL,7,2.4,side=(0,0,1)); on(H)
        for a,l,w,b in((.13,1.10,.080,(q*.05,.70,.05)),(.30,.86,.075,(q*.26,.62,-.08))): horn(m,(q*a,o[1]-.10+a*.4,o[2]+.44-a*.55),(q*a*1.6,-.12,1),b,l,w,ORNG,6,6)
        horn(m,(q*.34,o[1]+.02,o[2]+.12),(q*1,.10,.12),(-q*.24,-.92,.62),1.02,.115,ORNG,8,8)                                # great horns forward
    m.arm([(0,o[1]-.36,o[2]+.30),(0,o[1]-.20,o[2]+.47),(0,o[1]+.10,o[2]+.53),(0,o[1]+.36,o[2]+.34)],[.035,.045,.05,.03],[.05,.06,.06,.04],BRASS,6,2.,side=(1,0,0)); horn(m,(0,o[1]-.24,o[2]+.44),(0,-.2,1),(0,.55,.0),.72,.07,HULL,7,7,.6)
    # ---- cloth
    rag(m,(0,-.60,2.70),(0,-.76,1.18),(.27,0,0),(.33,0,.0),'pelvis',TEAM,(0,-1,0),6,7,.035,.26,3); m.plate([(-.30,.10),(.30,.10),(.24,-.10),(0,-.20),(-.24,-.10)],(0,-.585,2.72),(1,0,0),UPz,(0,-1,.05),'pelvis',HULL,.09,det=None); on('pelvis'); rune(m,(0,-.70,2.70),.075,(0,-1,.05)); rune(m,(0,-.775,2.02),.19,(0,-1,.05))
    for i,(a,l,mt) in enumerate(((-38,1.05,CLOTH),(-12,1.22,CLOTH),(16,1.05,CLOTH),(48,1.30,CLOTH),(132,1.30,CLOTH),(164,1.05,CLOTH),(192,1.22,CLOTH),(218,1.05,CLOTH))): t=np.radians(a); e=A3(np.cos(t),np.sin(t)*.84,0); s_=A3(-np.sin(t),np.cos(t)*.84,0); rag(m,A3(0,-.02,2.64)+e*.63,A3(0,-.02,2.64-l)+e*(.80+.1*(i%2)),s_*.19,s_*.24,'pelvis',mt,e,4,5,.05,.40,i)
    for i,(x,l,mt) in enumerate(((-.80,2.25,CLOTH),(-.44,2.05,TEAM),(.44,2.15,TEAM),(.80,2.30,CLOTH))): rag(m,(x*.92,.60,4.22),(x*1.18,.98,4.22-l),(.21,.05*np.sign(-x),0),(.26,0,0),S,mt,(0,1,.1),5,7,.07,.34,20+i,.10)
    # ---- tail: vertebrae grow into each other, blades on top
    T=[J[f'tail_{i}'] for i in range(1,11)]; s0=mark(m); m.arm([A3(0,.18,2.72)]+T,[.36,.34,.30,.26,.225,.19,.16,.135,.11,.085,.05],[.34,.32,.28,.24,.21,.18,.15,.125,.10,.08,.05],FLESH,7,2.2,crease=70); bones(m,near(*[f'tail_{i}' for i in range(1,10)]),s0)
    for i in range(9):
        b=f'tail_{i+1}'; a,e=T[i],T[i+1]; w=.375-.034*i; m.tube(a-(e-a)*.10,a+(e-a)*.84,[(0,w*1.05,w*.98),(.7,w*.93,w*.87),(1,w*.78,w*.72)],b,HULL,8,2.4,(0,0,1),(DARK,DARK),crease=34); on(b); horn(m,a+(e-a)*.25+A3(0,0,w*.78),(0,.55,1),(0,.24,-.05),.58-.035*i,.085-.005*i,ORNG,6,6,.55)
    on('tail_9'); blade(m,T[9]+A3(0,-.05,0),T[9]+A3(0,1.25,.10),.20,.06,(0,0,.16),HULL,None,(1,0,0),6,8); [blade(m,T[9]+A3(q*.04,.05,0),T[9]+A3(q*.50,.55,.05),.09,.045,(q*.14,-.10,0),ORNG,None,(1,-q*.5,0),6,6) for q in(-1,1)]
    # ---- arms
    u,l,w=J['upper_arm_r'],J['lower_arm_r'],J['wrist_r']; s_='shoulder_r'; on(s_); dn=nrm(l-u); df=nrm(w-l)
    r.arm([J[s_]+A3(.18,0,-.12),u+A3(.02,0,0),u+dn*.30],[.40,.40,.33],[.42,.40,.34],FLESH,8,2.2,side=(0,1,0),crease=70); s0=mark(r); r.arm([u,u+dn*.35,u+dn*.8,l,l+df*.35,l+df*.85,w,w+df*.10],[.30,.345,.29,.255,.33,.30,.23,.24],[.30,.335,.28,.25,.32,.29,.24,.26],FLESH,8,2.2,side=(0,1,0),crease=70); bones(r,lambda v:'upper_arm_r' if (v-l)@dn<.02 else 'lower_arm_r',s0)
    o=u+A3(-.02,0,.12)
    for i,(dz,k_,a1) in enumerate(((-.34,.60,96),(-.20,.67,94),(-.05,.71,90),(.09,.68,84))): dome(r,o+A3(-.10*(3-i)*.7,0,dz),(-.52,0,1),(-1,0,-.3),(k_,k_*.98,.54),s_,HULL,38 if i<3 else 0,a1,-150,150,3 if i<3 else 5,12,.045,rim=BRASS)
    dome(r,o+A3(-.28,0,-.40),(-.55,0,1),(-1,0,-.3),(.60,.585,.54),s_,TEAM,62,112,-120,120,4,12,.03); on(s_)
    for i,(a,lh,wd) in enumerate(((24,1.00,.135),(-16,.72,.110))): t=np.radians(a); d=A3(-np.sin(t)*.9-.2,.0,np.cos(t)); horn(r,o+A3(0,.05,.05)+d*A3(.56,.56,.52),d,(.18,.10,.36) if a>0 else (.22,.15,.10),lh,wd,ORNG,7,6)
    lames(r,u,l,[(.40,.66,.375,.375),(.62,.92,.345,.35)],'upper_arm_r',n=9); lames(r,l,w,[(.10,.34,.36,.375),(.30,.62,.395,.41),(.57,.96,.425,.44)],'lower_arm_r',n=9); r.tube(l,w,[(.90,.44,.455),(.965,.46,.475),(1.0,.41,.425),(1.03,.30,.33)],'lower_arm_r',HULL,9,2.4,caps=(DARK,DARK),crease=34); f,L=seg('lower_arm_r','wrist_r'); ot=f[2] if f[2][0]<0 else -f[2]; on('lower_arm_r'); rune(r,f[0]+f[3]*L*.78+f[1]*.445,.13,f[1])
    for i in range(2): horn(r,f[0]+f[3]*L*(.24+.40*i)+ot*(.36+.02*i),ot-f[3]*.55,-f[3]*.30,.74-.18*i,.090,ORNG,6,6,.7)
    on(s_); q=nrm(A3(-.52,-.80,.30)); rune(r,o+q*A3(.735,.735,.70),.17,q); on('wrist_r')
    # hand: knuckle plates and long claws
    r.tube(w-df*.02,w+df*.46,[(0,.22,.26),(.35,.26,.35),(.8,.27,.40),(1,.22,.35)],'wrist_r',FLESH,12,caps=(None,DARK),crease=60); r.tube(w+df*.05,w+df*.40,[(0,.27,.34),(.3,.30,.40),(.9,.31,.44),(1,.27,.40)],'wrist_r',HULL,10,2.6,caps=(DARK,DARK),crease=30); p=w+df*.40; e2=nrm(A3(.35,-.05,-1))
    for j,o_ in enumerate((-.30,-.10,.10,.29)):
        a=p+A3(-.06,o_,-.0); b=a+nrm(df*.62+e2*.45)*(.32-.03*abs(j-1.4)); c_=b+nrm(df*.35+e2)*.24; r.arm([a-df*.08,a,b,c_],[.075,.092,.080,.066],[.08,.095,.085,.07],FLESH,6,2.,side=(0,1,0),crease=60,caps=(DARK,DARK)); f1=nrm(b-a); f2=nrm(c_-b); on('wrist_r')
        r.tube(a+f1*.02,a+f1*.24,[(0,.100,.105),(.2,.112,.118),(1,.100,.105)],'wrist_r',HULL,8,2.4,caps=(DARK,DARK)); r.tube(b+f2*.02,b+f2*.17,[(0,.092,.095),(.2,.100,.102),(1,.086,.09)],'wrist_r',HULL,8,2.4,caps=(DARK,DARK)); horn(r,c_,f2,A3(.20,0,-.02),.52-.05*abs(j-1.4),.066,ORNG,6,6,.75)
    a,b=w+A3(.10,-.30,-.05),w+A3(.03,-.47,-.32); r.arm([a,b],[.11,.085],[.11,.085],FLESH,6,2.,side=(0,1,0),crease=60); r.tube(a+(b-a)*.25,a+(b-a)*.85,[(0,.118,.118),(1,.105,.105)],'wrist_r',HULL,8,2.4,caps=(DARK,DARK)); horn(r,b,(.02,.0,-1),(.10,.12,0),.46,.07,ORNG,6,6,.8)
    # ---- legs
    P=[J['animal_'+x+'_r'] for x in('hip','knee','ankle','ball_fix_rot')]; Bn=['animal_'+x+'_r' for x in('hip','knee','ankle','ball_fix_rot')]; D_=[nrm(P[i+1]-P[i]) for i in range(3)]
    on(Bn[0]); r.arm([P[0]+A3(.05,0,.05),P[0]+D_[0]*.35,P[0]+D_[0]*.80,P[1]],[.35,.41,.31,.24],[.38,.45,.34,.27],FLESH,8,2.2,side=(1,0,0),crease=70)
    on(Bn[1]); r.arm([P[1]-D_[1]*.04,P[1]+D_[1]*.30,P[1]+D_[1]*.75,P[2]],[.24,.275,.19,.155],[.27,.31,.21,.18],FLESH,8,2.2,side=(1,0,0),crease=70); on(Bn[2]); r.arm([P[2]-D_[2]*.05,P[2]+D_[2]*.2,P[3]],[.165,.18,.17],[.185,.20,.19],FLESH,7,2.2,side=(1,0,0),crease=70)
    lames(r,P[0],P[1],[(-.06,.24,.43,.47),(.16,.44,.445,.49),(.38,.68,.415,.46),(.64,.90,.36,.40)],Bn[0],n=9); lames(r,P[1],P[2],[(.12,.46,.315,.355),(.42,.72,.275,.31),(.68,.96,.235,.265)],Bn[1],n=9); lames(r,P[2],P[3],[(.10,.60,.225,.25),(.55,1.0,.24,.27)],Bn[2],n=8)
    on(Bn[1]); dome(r,P[1]+A3(0,-.10,.02),(0,-1,.25),(0,.1,1),(.33,.27,.26),Bn[1],HULL,0,82,-180,180,5,14,.04,rim=BRASS); horn(r,P[1]+A3(0,-.32,.08),(0,-.75,.7),(0,.05,.42),.66,.10,ORNG,7,6,.8)
    on(Bn[2]); horn(r,P[2]+A3(0,.14,.05),(0,1,.35),(0,.0,.26),.46,.08,ORNG,6,6,.8); on(Bn[3])
    r.shell([[(P[3][0]+q[0]*w_,y,max(.012,z+q[1]*h)) for q in oval(1,1,12,2.6)] for y,z,w_,h in((.34,.13,.17,.13),(.16,.18,.29,.18),(-.02,.16,.33,.16),(-.14,.12,.31,.12))],Bn[3],HULL,(DARK,DARK),crease=36)
    for x,k_ in(('a',.9),('b',1.1),('c',.9)):
        p,q=J[f'animal_toe_{x}_1_r'],J[f'animal_toe_{x}_3_r']; d=nrm((q-p)*A3(1,1,0)); a=A3(*p[:2],.12)+d*.05; r.tube(a,a+d*.40*k_,[(0,.12,.12),(.3,.135,.13),(1,.10,.095)],Bn[3],HULL,8,2.4,caps=(DARK,DARK),crease=34); horn(r,a+d*.38*k_+A3(0,0,.01),d+A3(0,0,.32),(0,0,-.36),.52*k_,.085,ORNG,6,6,.8)
    PK_.save('voidelf_titan','darkelf_titan',m,r,2048,dict(ao=.50,bev=.012,ns=7,spp=24)); MU.paint=PK_.paint2; return gl
if __name__=='__main__': herald()
