import os
"""Mech soldier + rifle design. Blender-style coords: x (right side is -x), -y front, z up. One primitive: chamfered prism."""
import numpy as np, sys
from cfg import *
from model import *
sk,_orig=load_fig(X+'figure_human_scout.drs')
J={n:sk.bind[i][3,[0,2,1]] for n,i in sk.idx.items()}
LITE=os.environ.get('SF2_MECH_LITE','1')=='1'   # 0 = the first, detailed version (4,800 triangles)
HULL,DARK,TEAM,GLOW,ORNG,STEEL=range(6)
def nrm(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def inset(P,c):
    P=np.asarray(P,float); n=len(P); A=0.5*np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); s=1 if A>0 else -1; out=[]
    for i in range(n):
        a,b,d=P[i-1],P[i],P[(i+1)%n]; e1,e2=nrm(b-a),nrm(d-b); n1,n2=s*np.array([-e1[1],e1[0]]),s*np.array([-e2[1],e2[0]]); m=n1+n2; k=m@m
        out.append(b+m*(2*c/max(k,.35)) if k>1e-6 else b+n1*c)
    return np.array(out)
class Parts:
    def __init__(s): s.V=[];s.N=[];s.F=[];s.fm=[];s.vb=[];s.caps=[];s.n=0;s.lowV=[];s.lowF=[];s.lowb=[];s.ln=0;s.isl=[];s.ni=0
    def prism(s,poly,z0,z1,fr,bone,mat=HULL,cham=.012,smooth=False,det=None,capmat=None,sidemat=None,scale1=1.,shift1=(0,0),low=True,c0=None):
        """poly in fr X,Y; extruded along fr Z from z0 to z1. fr=(O,X,Y,Z). scale1: taper of the z1 end"""
        if LITE:   # light version: only big armour keeps its bevel, tiny non-glowing parts go
            if not low and mat!=GLOW and scale1>.5: return
            cham=cham if cham>=.03 else 0.; c0=None
        O,XX,YY,ZZ=[np.asarray(a,float) for a in fr]; P=np.asarray(poly,float); A=np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])
        if A<0: P=P[::-1]
        if np.linalg.det(np.array([XX,YY,ZZ]))<0: ZZ=-ZZ; z0,z1=-z1,-z0; flip=True
        else: flip=False
        n=len(P); cen=P.mean(0)
        def ring(q,z):
            t=(z-z0)/(z1-z0); t=1-t if flip else t; f=1+(scale1-1)*t; q=(q-cen)*f+cen+np.asarray(shift1)*t; return O+q[:,:1]*XX+q[:,1:]*YY+z*ZZ
        c=min(cham,(z1-z0)*.45); Pi=inset(P,c) if c>0 else P; ca=c if c0 is None else c0
        r0,r1,r2,r3=ring(Pi,z0),ring(P,z0+ca),ring(P,z1-c),ring(Pi,z1)
        cm=mat if capmat is None else capmat; sm=mat if sidemat is None else sidemat; B=s.n; V=[];N=[];F=[];M=[];I=[]
        def addv(v,no): V.extend(v); N.extend(no); return B+len(V)-len(v)
        c0i=addv(r0,[-ZZ]*n); c1i=addv(r3,[ZZ]*n)
        for i in range(1,n-1): F.append((c0i,c0i+i+1,c0i+i)); F.append((c1i,c1i+i,c1i+i+1)); M+=[cm,cm]; I+=[0,1]
        if smooth: 
            ax=ring(np.repeat(cen[None],n,0),z0); no=[nrm(a) for a in r1-ring(np.repeat(cen[None],n,0),z0+ca)]; a=addv(r1,no); b=addv(r2,no); sa=[(a+i,a+(i+1)%n,b+i,b+(i+1)%n) for i in range(n)]
        else:
            sa=[]
            for i in range(n):
                j=(i+1)%n; no=nrm(np.cross(r1[j]-r1[i],r2[i]-r1[i])); a=addv([r1[i],r1[j],r2[i],r2[j]],[no]*4); sa.append((a,a+1,a+2,a+3))
        for i,(a,b,d,e) in enumerate(sa):
            j=(i+1)%n; F+= [(a,b,e),(a,e,d)]; M+=[sm]*2; I+=[2]*2
            if c>0: F+=[(d,e,c1i+j),(d,c1i+j,c1i+i),(c0i+i,c0i+j,b),(c0i+i,b,a)]; M+=[sm]*4; I+=[2]*4
        s.V+=V; s.N+=N; s.F+=F; s.fm+=M; s.vb+=[sk.idx[bone]]*len(V); s.n+=len(V); s.isl+=[(s.ni,i) for i in I]
        s.caps.append(dict(c0=(c0i,n,-ZZ),c1=(c1i,n,ZZ),flip=flip,det=det,mat=cm,part=s.ni)); s.ni+=1
        if low:
            L=np.r_[ring(P,z0),ring(P,z1)]; b=s.ln; s.lowV.append(L); s.lowb+=[sk.idx[bone]]*len(L); s.ln+=len(L)
            for i in range(1,n-1): s.lowF+=[(b,b+i+1,b+i),(b+n,b+n+i,b+n+i+1)]
            for i in range(n): j=(i+1)%n; s.lowF+=[(b+i,b+j,b+n+j),(b+i,b+n+j,b+n+i)]
    def box(s,c,sz,bone,mat=HULL,cham=.012,fr=None,**k):
        O,XX,YY,ZZ=fr if fr else (np.zeros(3),np.array([1,0,0.]),np.array([0,1.,0]),np.array([0,0,1.])); O=np.asarray(O)+c[0]*np.asarray(XX)+c[1]*np.asarray(YY)+c[2]*np.asarray(ZZ); a,b=sz[0]/2,sz[1]/2
        s.prism([(-a,-b),(a,-b),(a,b),(-a,b)],-sz[2]/2,sz[2]/2,(O,XX,YY,ZZ),bone,mat,cham,**k)
    def cyl(s,p,q,r,bone,mat=DARK,n=8,cham=.008,r1=None,**k):
        p,q=np.asarray(p,float),np.asarray(q,float); Z=nrm(q-p); a=np.array([0,-1.,0]) if abs(Z[1])<.8 else np.array([1.,0,0]); XX=nrm(np.cross(a,Z)); YY=np.cross(Z,XX)
        sm=n>6
        if LITE: n=6 if n>6 else 4 if mat==GLOW else 3 if r<.012 else 5
        t=(np.arange(n)+.5)*2*np.pi/n; s.prism(np.c_[np.cos(t),np.sin(t)]*r,0,np.linalg.norm(q-p),(p,XX,YY,Z),bone,mat,cham,smooth=sm,scale1=1 if r1 is None else r1/r,**k)
def fx(x=0): return (np.array([x,0,0.]),np.array([0,1.,0]),np.array([0,0,1.]),np.array([1.,0,0]))   # profile in (y,z), extrude x
def fy(y=0): return (np.array([0,y,0.]),np.array([1.,0,0]),np.array([0,0,1.]),np.array([0,-1.,0]))  # profile in (x,z), extrude towards front
def seg(a,b,front=(0,-1,0)):
    """limb frame: X=front, Y=lateral, Z=along a->b"""
    a,b=J[a] if isinstance(a,str) else np.asarray(a),J[b] if isinstance(b,str) else np.asarray(b); Z=nrm(b-a); Fv=np.array(front,float); Fv=nrm(Fv-Z*(Fv@Z)); Y=np.cross(Z,Fv); return (a,Fv,Y,Z),np.linalg.norm(b-a)
def center(p):
    # pelvis
    p.prism([(-.125,1.02),(-.115,1.14),(-.05,1.175),(.09,1.17),(.13,1.12),(.11,1.0),(.03,.965),(-.07,.965)],-.105,.105,fx(),'pelvis',DARK,.022)
    p.prism([(-.075,1.135),(.075,1.135),(.088,1.06),(.045,.90),(-.045,.90),(-.088,1.06)],.112,.158,fy(),'pelvis',HULL,.016,det='panel')
    p.prism([(-.035,1.105),(.035,1.105),(.035,1.075),(-.035,1.075)],.150,.168,fy(),'pelvis',GLOW,.006,low=False)
    p.prism([(-.08,1.14),(.08,1.14),(.10,1.05),(.06,.93),(-.06,.93),(-.10,1.05)],-.165,-.115,fy(),'pelvis',HULL,.016,det='panel')
    # abdomen: stacked bellows
    for z0,z1,r,b in ((1.15,1.215,.118,'spine_1'),(1.21,1.275,.112,'spine_2'),(1.27,1.335,.118,'spine_3'),(1.33,1.40,.128,'spine_4')):
        t=(np.arange(8)+.5)*np.pi/4; p.prism(np.c_[np.cos(t)*r*1.12,np.sin(t)*r*.92],z0,z1,(np.array([0,.0,0]),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.])),b,DARK,.016,det=None)
    for sx in (-1,1): p.cyl((sx*.095,-.085,1.13),(sx*.12,-.10,1.40),.018,'spine_3',STEEL,6,.004,low=False)
    # chest
    p.prism([(-.135,1.355),(-.205,1.47),(-.185,1.62),(-.075,1.735),(.10,1.745),(.165,1.65),(.155,1.44),(.09,1.35)],-.205,.205,fx(),'spine_5',HULL,.045,det='panel')
    for sx in (-1,1):
        q=[(.030,1.655),(.150,1.645),(.188,1.56),(.150,1.455),(.060,1.43),(.030,1.47)]
        O=np.array([0,-.182,0.]); n=nrm([sx*.10,-1,.10]); Xx=nrm(np.cross([0,0,1.],n)*-1); Xx=Xx if Xx[0]>0 else -Xx; Zu=nrm(np.array([0,0,1.])-n*n[2]); 
        p.prism([(a*sx,b-1.54) for a,b in q],0,.036,(O+Zu*0+np.array([0,0,1.54]),Xx,Zu,n),'spine_5',TEAM,.014,det='panel')
    t=(np.arange(6))*np.pi/3; p.prism(np.c_[np.cos(t)*.046,np.sin(t)*.046+1.425],.17,.215,fy(),'spine_5',DARK,.008); p.prism(np.c_[np.cos(t)*.030,np.sin(t)*.030+1.425],.20,.224,fy(),'spine_5',GLOW,.006,low=False)
    p.prism([(-.115,1.70),(-.135,1.775),(-.07,1.80),(.10,1.80),(.13,1.72)],-.118,.118,fx(),'spine_5',DARK,.02)
    # backpack
    p.prism([(.145,1.36),(.145,1.72),(.225,1.755),(.300,1.70),(.310,1.47),(.255,1.38)],-.145,.145,fx(),'spine_5',HULL,.03,det='panel',sidemat=HULL)
    p.box((0,.312,1.57),(.17,.02,.20),'spine_5',DARK,.006,det='vent',low=False)
    for sx in (-1,1):
        p.cyl((sx*.125,.255,1.40),(sx*.150,.285,1.80),.045,'spine_5',DARK,8,.012); p.cyl((sx*.150,.285,1.795),(sx*.1525,.288,1.835),.034,'spine_5',GLOW,8,.004,low=False)
    p.cyl((-.105,.20,1.74),(-.115,.235,2.23),.009,'spine_5',DARK,5,.002,r1=.004,low=False)
    # neck, head
    p.cyl((0,.02,1.75),(0,.02,1.86),.062,'neck_1',DARK,8,.01)
    p.prism([(-.125,1.815),(-.150,1.885),(-.128,1.985),(-.050,2.045),(.070,2.035),(.128,1.955),(.115,1.845),(.03,1.80)],-.098,.098,fx(),'head',HULL,.032,det='panel')
    p.prism([(-.080,1.948),(.080,1.948),(.084,1.905),(.036,1.888),(-.036,1.888),(-.084,1.905)],.110,.158,fy(),'head',GLOW,.012)
    p.prism([(-.062,1.885),(.062,1.885),(.045,1.805),(-.045,1.805)],.112,.168,fy(),'head',DARK,.014,det='vent')
    p.prism([(-.10,1.985),(-.04,2.095),(.09,2.085),(.150,1.985),(.06,2.02)],-.016,.016,fx(),'head',TEAM,.007)
    for sx in (-1,1): p.cyl((sx*.090,.015,1.925),(sx*.122,.015,1.925),.042,'head',DARK,8,.01); p.cyl((sx*.118,.015,1.925),(sx*.128,.015,1.925),.024,'head',ORNG,8,.003,low=False)
def right(p):
    # pauldron
    p.prism([(-.165,1.755),(-.20,1.815),(-.325,1.845),(-.435,1.76),(-.475,1.60),(-.425,1.555),(-.30,1.70),(-.20,1.70)],-.165,.150,fy(),'shoulder_r',TEAM,.032,det='panel')
    p.prism([(-.215,1.835),(-.315,1.862),(-.43,1.778),(-.490,1.612),(-.462,1.598),(-.405,1.745),(-.305,1.822),(-.225,1.812)],-.075,.075,fy(),'shoulder_r',HULL,.012)
    p.cyl((-.235,.007,1.62),(-.235,-.12,1.62),.03,'shoulder_r',ORNG,6,.006,low=False)
    # upper arm
    f,L=seg('upper_arm_r','lower_arm_r'); p.cyl(J['upper_arm_r']+(0.02,0,.0),J['lower_arm_r'],.052,'upper_arm_r',DARK,8,.01)
    h=lambda a,b:[(-a,-b),(-a*.55,-b*1.25),(a*.55,-b*1.25),(a,-b),(a,b),(a*.55,b*1.25),(-a*.55,b*1.25),(-a,b)]
    p.prism(h(.068,.058),.07,.225,f,'upper_arm_r',HULL,.014)
    # elbow + forearm
    e=J['lower_arm_r']; p.cyl(e-f[2]*0+np.array([0,-.075,0]),e+np.array([0,.075,0]),.055,'lower_arm_r',STEEL,8,.012)
    f,L=seg('lower_arm_r','wrist_r'); p.prism(h(.056,.046),.035,.255,f,'lower_arm_r',DARK,.01)
    p.prism([(-.075,.02),(-.05,.062),(.05,.062),(.075,.02),(.075,-.045),(.045,-.078),(-.045,-.078),(-.075,-.045)],.055,.238,f,'lower_arm_r',HULL,.018,scale1=.86,det=None)
    out=f[2] if f[2][0]<0 else -f[2]; fr=(f[0],f[1],f[3],out); p.prism([(-.036,.075),(.036,.075),(.030,.21),(-.030,.21)],.066,.092,fr,'lower_arm_r',TEAM,.008,det='stripe')
    # hand
    f,L=seg('wrist_r','palm_r'); p.box((0,0,.07),(.088,.05,.115),'wrist_r',DARK,.012,fr=f)
    out=f[2] if f[2][0]<0 else -f[2]; p.box((0,.035,.065),(.075,.02,.085),'wrist_r',HULL,.008,fr=(f[0],f[1],out,f[3]),low=False)
    for a,b,bn,l in (('index_1_r','index_2_r','index_1_r',None),('index_2_r',None,'index_2_r',.058)):
        A=J[a]; B=J[b] if b else A+nrm(J['index_2_r']-J['index_1_r'])*l; f,L=seg(A,B); 
        p.box((-.018,0,L/2),(.040,.030,L+.012),bn,DARK,.007,fr=f); p.box((-.018-.044,0,L/2),(.040,.030,L+.012),bn,DARK,.007,fr=f)
    for a,b,bn,l in (('thumb_1_r','thumb_2_r','thumb_1_r',None),('thumb_2_r','thumb_3_r','thumb_2_r',None),('thumb_3_r',None,'thumb_3_r',.03)):
        A=J[a]; B=J[b] if b else A+nrm(J['thumb_3_r']-J['thumb_2_r'])*l; f,L=seg(A,B); p.box((0,0,L/2),(.030,.034,L+.012),bn,DARK,.007,fr=f,low=False)
    # hip joint, thigh
    hp=J['hip_r']; p.cyl(hp+(.03,0,-.02),hp+(-.085,0,-.02),.088,'hip_r',DARK,10,.014)
    p.cyl(hp+(-.08,0,-.02),hp+(-.095,0,-.02),.05,'hip_r',ORNG,8,.004,low=False)
    f,L=seg('hip_r','knee_r'); p.cyl(hp,J['knee_r'],.062,'hip_r',DARK,8,.01)
    p.prism([(-.095,-.062),(-.050,-.094),(.060,-.094),(.102,-.050),(.102,.050),(.060,.094),(-.050,.094),(-.095,.062)],.085,.385,f,'hip_r',HULL,.022,scale1=.90)
    fo=(f[0],f[2],f[3],f[1]); p.prism([(-.056,.12),(.056,.12),(.066,.22),(.040,.340),(-.040,.340),(-.066,.22)],.085,.122,fo,'hip_r',HULL,.012,det='panel')
    out=f[2] if f[2][0]<0 else -f[2]; fs=(f[0],f[1],f[3],out); p.prism([(-.062,-.03),(.062,-.03),(.075,.10),(.045,.225),(-.045,.225),(-.075,.10)],.090,.126,fs,'hip_r',TEAM,.014,det='panel')
    # knee + shin
    kn=J['knee_r']; p.cyl(kn+(.075,0,0),kn+(-.075,0,0),.066,'knee_r',STEEL,10,.012)
    f,L=seg('knee_r','ankle_r'); fo=(f[0],f[2],f[3],f[1])
    p.prism([(-.058,-.095),(.058,-.095),(.072,-.02),(.040,.085),(-.040,.085),(-.072,-.02)],.062,.122,fo,'knee_r',TEAM,.018,det='panel')
    p.prism([(-.082,-.058),(-.046,-.086),(.056,-.086),(.094,-.046),(.094,.046),(.056,.086),(-.046,.086),(-.082,.058)],.055,.445,f,'knee_r',HULL,.02,scale1=1.22,shift1=(.004,0))
    p.prism([(-.046,.13),(.046,.13),(.072,.30),(.058,.432),(-.058,.432),(-.072,.30)],.090,.133,fo,'knee_r',HULL,.013,det='panel')
    p.prism([(-.012,.17),(.012,.17),(.012,.36),(-.012,.36)],.124,.138,fo,'knee_r',GLOW,.003,low=False)
    p.cyl(f[0]-f[1]*.095+f[3]*.06,f[0]-f[1]*.122+f[3]*.40,.028,'knee_r',DARK,6,.006); p.cyl(f[0]-f[1]*.10+f[3]*.28,f[0]-f[1]*.105+f[3]*.47,.018,'knee_r',STEEL,6,.004,low=False)
    # foot
    a=J['ankle_r']; p.cyl(a+(.07,0,-.005),a+(-.07,0,-.005),.055,'ankle_r',DARK,8,.012)
    p.prism([(.175,.004),(.185,.06),(.13,.125),(.03,.150),(-.075,.105),(-.080,.004)],-.078,.078,fx(a[0]),'ankle_r',HULL,.02,sidemat=HULL,det='panel')
    p.prism([(-.072,.004),(-.072,.092),(-.150,.078),(-.215,.045),(-.225,.004)],-.082,.082,fx(a[0]),'ball_r',DARK,.016)
    p.prism([(-.082,.060),(-.082,.108),(-.145,.094),(-.200,.058),(-.190,.035)],-.052,.052,fx(a[0]),'ball_r',TEAM,.012)
def rifle(p,b='palm_r'):
    """gun frame: -y forward (muzzle), z up, origin = middle of the right-hand grip"""
    p.prism([(.028,-.075),(.05,.055),(-.022,.055),(-.030,-.055),(-.012,-.082)],-.019,.019,fx(),b,DARK,.007)               # grip
    p.prism([(.13,.04),(.15,.075),(.13,.135),(-.02,.165),(-.26,.160),(-.31,.13),(-.30,.055),(-.10,.045),(-.06,.03),(-.02,.045)],-.034,.034,fx(),b,HULL,.013,det='panel')  # receiver
    p.prism([(.12,.055),(.36,.045),(.40,.055),(.405,-.055),(.375,-.065),(.33,-.01),(.13,.028)][::-1],-.024,.024,fx(),b,DARK,.010)   # stock
    p.prism([(.31,.052),(.41,.06),(.418,-.06),(.375,-.07),(.345,-.02)],-.031,.031,fx(),b,TEAM,.008)
    p.prism([(-.27,.045),(-.25,.150),(-.52,.140),(-.56,.115),(-.55,.055)],-.030,.030,fx(),b,TEAM,.012,det='stripe')              # handguard
    for y in (-.31,-.38,-.45): p.box((0,y,.098),(.068,.022,.055),b,GLOW,.004,low=False)                                             # coil windows
    p.prism([(-.30,.05),(-.32,.012),(-.50,.018),(-.53,.058)],-.022,.022,fx(),b,DARK,.007)                                         # fore-grip
    p.cyl((0,-.54,.10),(0,-.80,.10),.021,b,STEEL,8,.004)                                                                           # barrel
    for sx in (-1,1): p.box((sx*.026,-.66,.10),(.012,.24,.040),b,DARK,.004)                                                        # rails
    p.box((0,-.80,.10),(.072,.085,.066),b,DARK,.014); p.cyl((0,-.84,.10),(0,-.850,.10),.017,b,GLOW,8,.002,low=False)                # muzzle
    p.prism([(-.10,.16),(-.085,.205),(-.20,.205),(-.225,.185),(-.215,.16)],-.021,.021,fx(),b,DARK,.007); p.cyl((0,-.218,.187),(0,-.228,.187),.013,b,GLOW,6,.002,low=False)  # scope
    p.prism([(-.09,.045),(-.105,-.085),(-.165,-.095),(-.175,.045)],-.024,.024,fx(),b,ORNG,.009,det='stripe')                         # energy cell
def mirror_index(p):
    pass
