"""Energy-blade trooper on the human_guard skeleton: slim dark suit, light armour shells, cloth in player colour. Same coords as parts.py"""
from cfg import *; import parts; from parts import *
from model import fig_chunks
EX=os.path.join(HERE,'..','..','extracted')+'/'; SRC=EX+'guard/figure_human_guard.drs'
def use():
    parts.sk=Skel(fig_chunks(SRC)['skel']); J.clear(); J.update({n:parts.sk.bind[i][3,[0,2,1]] for n,i in parts.sk.idx.items()}); return parts.sk
def oct8(a,b,k=.55,m=1.25): return [(-a,-b),(-a*k,-b*m),(a*k,-b*m),(a,-b),(a,b),(a*k,b*m),(-a*k,b*m),(-a,b)]
def center(p):
    p.prism([(-.10,1.04),(-.095,1.14),(-.03,1.17),(.08,1.165),(.11,1.10),(.095,1.0),(.02,.965),(-.05,.97)],-.10,.10,fx(),'pelvis',DARK,.0)
    p.prism([(-.115,1.10),(-.115,1.165),(.115,1.165),(.115,1.10)],-.150,.150,fx(),'pelvis',HULL,.0)                       # belt
    p.prism([(-.032,1.105),(.032,1.105),(.040,1.13),(.032,1.158),(-.032,1.158),(-.040,1.13)],.110,.134,fy(),'pelvis',GLOW,.0,low=False)
    for sx in(-1,1): p.box((sx*.115,-.085,1.115),(.055,.075,.075),'pelvis',DARK,.0)
    p.prism([(-.062,1.10),(.062,1.10),(.075,.80),(.0,.70),(-.075,.80)],.112,.128,fy(),'pelvis',TEAM,.0,det='panel')          # front tabard
    for sx,b in((-1,'cloth_1_r'),(1,'cloth_1_l')):                                                                             # coat tails, moved by the cloth bones
        p.prism([(sx*.004,1.11),(sx*.135,1.11),(sx*.165,.66),(sx*.12,.56),(sx*.012,.60)],-.165,-.140,fy(),b,TEAM,.0,det='panel')
    for z0,z1,r,b in((1.16,1.25,.112,'spine_1'),(1.24,1.33,.108,'spine_3'),(1.32,1.41,.118,'spine_4')):
        t=(np.arange(8)+.5)*np.pi/4; p.prism(np.c_[np.cos(t)*r*1.1,np.sin(t)*r*.88],z0,z1,(np.zeros(3),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.])),b,DARK,.0)
    p.prism([(-.045,1.18),(.045,1.18),(.062,1.30),(.045,1.385),(-.045,1.385),(-.062,1.30)],.090,.116,fy(),'spine_3',HULL,.0,det='panel')
    p.prism([(-.125,1.37),(-.175,1.48),(-.165,1.61),(-.085,1.715),(.085,1.725),(.140,1.62),(.130,1.44),(.07,1.37)],-.185,.185,fx(),'spine_5',HULL,.04,det='panel')
    for sx in(-1,1):                                                                                                           # chevron breastplate
        O=np.array([0,-.176,1.54]); n=nrm([sx*.22,-1,.12]); Xx=nrm(np.cross(n,[0,0,1.])); Xx=Xx if Xx[0]>0 else -Xx; Zu=nrm(np.array([0,0,1.])-n*n[2])
        p.prism([(sx*.012,.105),(sx*.150,.080),(sx*.178,-.01),(sx*.095,-.075),(sx*.012,-.135)],0,.030,(O,Xx,Zu,n),'spine_5',TEAM,.0,det='panel')
    p.prism([(-.018,1.40),(.018,1.40),(.018,1.655),(-.018,1.655)],.165,.212,fy(),'spine_5',GLOW,.0,low=False)                    # core strip
    p.prism([(-.095,1.70),(-.105,1.775),(-.03,1.80),(.09,1.80),(.11,1.71)],-.098,.098,fx(),'spine_5',DARK,.0)
    p.prism([(.125,1.42),(.125,1.69),(.185,1.71),(.215,1.62),(.215,1.46),(.175,1.41)],-.095,.095,fx(),'spine_5',DARK,.0,det='vent')
    for sx in(-1,1): p.prism([(.205,1.46),(.205,1.63),(.225,1.63),(.225,1.46)],sx*.062-.014,sx*.062+.014,fx(),'spine_5',GLOW,.0,low=False)
    p.cyl((0,.02,1.75),(0,.02,1.86),.056,'neck_1',DARK,8,.0)
    # helmet: smooth shell, dark face plate, one slanted eye line per side, knightly plume fin
    p.prism([(-.095,1.800),(-.130,1.860),(-.135,1.935),(-.105,2.010),(-.035,2.058),(.050,2.050),(.110,1.985),(.120,1.890),(.085,1.815),(.02,1.795)],-.090,.090,fx(),'head',HULL,.036,det='panel')
    p.prism([(-.058,1.925),(.058,1.925),(.070,1.880),(.036,1.800),(.0,1.785),(-.036,1.800),(-.070,1.880)],.100,.146,fy(),'head',DARK,.0)
    for sx in(-1,1): p.prism([(sx*.006,1.890),(sx*.072,1.918),(sx*.074,1.900),(sx*.006,1.868)],.120,.156,fy(),'head',GLOW,.0)
    p.prism([(-.118,1.985),(-.060,2.105),(.045,2.135),(.150,2.060),(.175,1.930),(.120,1.960),(.050,2.045),(-.035,2.050)],-.013,.013,fx(),'head',TEAM,.0)
    for sx in(-1,1): p.cyl((sx*.082,.02,1.90),(sx*.106,.02,1.90),.034,'head',DARK,6,.0)
def right(p):
    p.prism([(-.150,1.745),(-.215,1.785),(-.310,1.765),(-.375,1.665),(-.385,1.575),(-.335,1.590),(-.270,1.690),(-.180,1.690)],-.120,.115,fy(),'shoulder_r',HULL,.030,det='panel')
    p.prism([(-.225,1.800),(-.318,1.785),(-.392,1.678),(-.400,1.585),(-.378,1.585),(-.362,1.665),(-.300,1.755),(-.225,1.772)],-.055,.055,fy(),'shoulder_r',TEAM,.0)
    f,L=seg('upper_arm_r','lower_arm_r'); p.cyl(J['upper_arm_r']+(0.02,0,0),J['lower_arm_r'],.050,'upper_arm_r',DARK,8,.0); p.prism(oct8(.060,.050),.10,.225,f,'upper_arm_r',HULL,.0)
    e=J['lower_arm_r']; p.cyl(e+np.array([0,-.062,0]),e+np.array([0,.062,0]),.048,'lower_arm_r',STEEL,8,.0)
    f,L=seg('lower_arm_r','wrist_r'); p.prism(oct8(.050,.042),.03,.255,f,'lower_arm_r',DARK,.0); p.prism(oct8(.066,.054),.075,.235,f,'lower_arm_r',HULL,.0,scale1=.84)
    out=f[2] if f[2][0]<0 else -f[2]; p.prism([(-.010,.09),(.010,.09),(.010,.21),(-.010,.21)],.055,.074,(f[0],f[1],f[3],out),'lower_arm_r',GLOW,.0,low=False)
    f,L=seg('wrist_r','palm_r'); p.box((0,0,.07),(.082,.046,.115),'wrist_r',DARK,.0,fr=f)
    for a,b,bn,l in(('index_1_r','index_2_r','index_1_r',None),('index_2_r',None,'index_2_r',.055)):
        A=J[a]; B=J[b] if b else A+nrm(J['index_2_r']-J['index_1_r'])*l; f,L=seg(A,B); p.box((-.040,0,L/2),(.082,.030,L+.012),bn,DARK,.0,fr=f)
    for a,b,bn,l in(('thumb_1_r','thumb_2_r','thumb_1_r',None),('thumb_2_r','thumb_3_r','thumb_2_r',None)):
        f,L=seg(J[a],J[b]); p.box((0,0,L/2),(.030,.034,L+.012),bn,DARK,.0,fr=f)
    hp=J['hip_r']; p.cyl(hp+(.03,0,-.02),hp+(-.065,0,-.02),.078,'hip_r',DARK,8,.0)
    f,L=seg('hip_r','knee_r'); p.cyl(hp,J['knee_r'],.066,'hip_r',DARK,8,.0); p.prism(oct8(.084,.062,.6,1.28),.11,.375,f,'hip_r',HULL,.0,scale1=.86)
    out=f[2] if f[2][0]<0 else -f[2]; p.prism([(-.055,-.02),(.055,-.02),(.068,.10),(.030,.23),(-.030,.23),(-.068,.10)],.076,.100,(f[0],f[1],f[3],out),'hip_r',TEAM,.0,det='panel')
    kn=J['knee_r']; p.cyl(kn+(.062,0,0),kn+(-.062,0,0),.056,'knee_r',STEEL,8,.0)
    f,L=seg('knee_r','ankle_r'); fo=(f[0],f[2],f[3],f[1]); p.prism([(-.046,-.075),(.046,-.075),(.058,-.01),(0,.085),(-.058,-.01)],.048,.094,fo,'knee_r',HULL,.0,det='panel')
    p.prism(oct8(.074,.056,.55,1.3),.055,.445,f,'knee_r',HULL,.0,scale1=.90); p.prism([(-.034,.12),(.034,.12),(.042,.26),(.0,.40),(-.042,.26)],.066,.096,fo,'knee_r',TEAM,.0)
    p.prism([(-.008,.15),(.008,.15),(.008,.31),(-.008,.31)],.090,.104,fo,'knee_r',GLOW,.0,low=False)
    a=J['ankle_r']; p.cyl(a+(.055,0,-.005),a+(-.055,0,-.005),.048,'ankle_r',DARK,8,.0)
    p.prism([(.150,.004),(.155,.06),(.115,.120),(.03,.150),(-.070,.100),(-.080,.004)],-.062,.062,fx(a[0]),'ankle_r',HULL,.0,det='panel'); p.prism([(-.070,.004),(-.070,.085),(-.150,.070),(-.205,.040),(-.212,.004)],-.066,.066,fx(a[0]),'ball_r',DARK,.0)
def saber(p,b='palm_r'):
    """local = (x, z, y) of these coords: blade along -y, like the original sword"""
    p.cyl((0,.135,0),(0,-.130,0),.021,b,STEEL,8,.0); p.cyl((0,.150,0),(0,.120,0),.026,b,DARK,8,.0); p.cyl((0,-.085,0),(0,-.150,0),.029,b,DARK,8,.0,r1=.034)
    for y in(.085,.045,.005): p.cyl((0,y,0),(0,y-.018,0),.0255,b,DARK,8,.0)
    p.box((0,-.060,.026),(.018,.040,.014),b,ORNG,.0); p.cyl((0,-.145,0),(0,-1.02,0),.024,b,GLOW,8,.0,r1=.019); p.cyl((0,-1.018,0),(0,-1.075,0),.0185,b,GLOW,8,.0,r1=.004)
def buckler(p,b='palm_r'):
    """local = (x, z, y): outside is +z here, lower tip is +y"""
    F=(np.zeros(3),np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.])); h=lambda s:[(-.20*s,-.24*s),(.20*s,-.24*s),(.27*s,-.10*s),(.20*s,.24*s),(0,.44*s),(-.20*s,.24*s),(-.27*s,-.10*s)]
    p.prism(h(.97),-.006,.016,F,b,DARK,.0); p.prism(h(1.0),.014,.042,F,b,GLOW,.0); p.prism(h(.93),.016,.062,F,b,DARK,.0,scale1=.95); p.prism(h(.78),.055,.088,F,b,TEAM,.031,det='panel'); p.prism([(np.cos(a)*.075,np.sin(a)*.075) for a in np.arange(6)*np.pi/3],.085,.108,F,b,HULL,.0); p.prism([(np.cos(a)*.040,np.sin(a)*.040) for a in np.arange(6)*np.pi/3],.105,.118,F,b,GLOW,.0,low=False)
