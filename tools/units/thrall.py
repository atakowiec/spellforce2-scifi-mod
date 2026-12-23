"""Void Thrall = Pact worker drone (unit 82): floating rune casket, black hole in the chest, broken rift ring instead of fans.
Skeleton and clip generator of the Realm builder drone. The four fan bones sit on the body axis and carry ring halves and shards that circle it."""
from pact_elves import *; import drone,struct
drone.FAN.clear(); AX=(0,.03); drone.FAN.update({'ball_l':(*AX,.80,.1),'ball_r':(*AX,.80,.1),'eyelid_l_END':(*AX,.62,.1),'eyelid_r_END':(*AX,.62,.1)}); N='voidelf_slave'
def thrall():
    race('elf'); raw=drone.skel_(); use(raw); m,r=BP(),BP(); S='spine_5'; Y=.03; on(S)
    m.vert([(1.00,.13,.12,Y),(1.10,.23,.20,Y),(1.30,.32,.27,Y),(1.55,.42,.33,Y),(1.72,.40,.32,Y),(1.86,.30,.25,Y),(1.90,.24,.20,Y)],S,HULL,n=10,caps=(DARK,DARK),seam=(3,),crease=34)
    for z,w,d in((1.20,.30,.262),(1.36,.375,.31)): m.vert([(z-.025,w*.97,d*.97,Y),(z,w*1.05,d*1.05,Y),(z+.025,w*.99,d*.99,Y)],S,ORNG,n=10,crease=30)
    m.vert([(1.735,.405,.33,Y),(1.80,.385,.315,Y),(1.865,.335,.285,Y)],S,TEAM,n=10,crease=30); m.vert([(1.86,.31,.26,Y),(1.93,.27,.225,Y)],S,ORNG,n=10,caps=(None,DARK),crease=30)
    c=A3(0,-.335,1.55); m.tube(c+A3(0,.10,0),c+A3(0,-.03,0),[(0,.24,.24),(.7,.235,.235),(1,.20,.20)],S,HULL,12,2.,(0,0,1),(DARK,DARK)); hole(m,c+A3(0,-.045,0),.095,(0,-1,0),18)
    for q in(-1,1):
        m.arm([(q*.10,-.34,1.80),(q*.27,-.33,1.70),(q*.33,-.27,1.50),(q*.25,-.29,1.28),(q*.10,-.27,1.10)],[.03,.045,.05,.045,.012],[.035]*5,ORNG,6,2.2,side=(1,0,.3),crease=30)        # ribs that hold the hole
        blade(m,(q*.17,.27,1.55),(q*.34,.52,2.42),.095,.05,(q*.05,.12,0),HULL,None,(1,0,0)); blade(m,(q*.29,.17,1.45),(q*.62,.45,1.98),.07,.04,(q*.03,.08,-.04),HULL,None,(1,0,0)); rune(m,(q*.345,-.10,1.50) if 0 else (q*.30,-.215,1.42),.0001,(q,-1,0)) if 0 else None
    m.plate([(-.10,-.22),(.10,-.22),(.13,.12),(0,.24),(-.13,.12)],(0,.365,1.52),(-1,0,0),UPz,(0,1,0),S,TEAM,.05,det=None,s1=.85); rune(m,(0,.42,1.52),.075,(0,1,0)); [shard(m,(0,.36,1.86+.0*i),(0,.35,1),.50,.05,GLOW,.6,(1,0,0)) for i in(0,)]
    tabard(m,1.24,.40,.095,-.262,S,lean=-.18); on('pelvis'); m.vert([(.94,.12,.11,Y),(1.0,.17,.155,Y),(1.05,.15,.14,Y)],'pelvis',ORNG,n=8,caps=(GLOW,None),crease=30)
    on('neck_1'); m.tube((0,Y,1.0),(0,Y,.42),[(0,.10,.10),(.35,.075,.075),(1,.004,.004)],'neck_1',GLOW,7)
    for b,a0 in(('ball_l',0),('ball_r',180)):
        on(b); T=np.radians(np.linspace(a0+16,a0+164,8)); C=A3(*AX,.80); P=[C+A3(np.cos(t),np.sin(t),0)*.40 for t in T]; m.arm(P,[.035,.06,.066,.07,.07,.066,.06,.035],[.045]*8,HULL,6,3.,side=(0,0,1),crease=30); m.arm([C+A3(np.cos(t),np.sin(t),0)*.352 for t in T],[.012]+[.024]*6+[.012],[.016]*8,GLOW,4,2.,side=(0,0,1))
        for a in(a0+45,a0+90,a0+135): d=pol(1,a); shard(m,C+d*.47,d+A3(0,0,-.35),.22 if a!=a0+90 else .30,.040,ORNG,.6,(0,0,1))
    for b,a0 in(('eyelid_l_END',90),('eyelid_r_END',270)):
        on(b)
        for a in(a0-40,a0+40): d=pol(1,a); shard(m,A3(*AX,.62)+d*.24,A3(0,0,-1)+d*.25,.34,.045,HULL if a<a0 else GLOW,.6,tuple(d))
    u,e,w=J['upper_arm_r'],J['lower_arm_r'],J['wrist_r']; on('upper_arm_r'); dome(r,u+A3(0,0,.03),(-.5,0,1),(-1,0,-.2),(.185,.175,.155),'upper_arm_r',HULL,0,94,-140,140,4,9,.03,seam=(2,)); dome(r,u+A3(0,0,-.01),(-.5,0,1),(-1,0,-.2),(.20,.19,.16),'upper_arm_r',TEAM,62,94,-115,115,3,8,.02); ball(r,u,.10,DARK,8); [shard(r,u+A3(-.06-.06*i,.04,.13-.04*i),(-.5-.4*i,.5,1),.34-.08*i,.04,ORNG,.7) for i in range(2)]
    r.tube(u,e,[(0,.058,.062),(1,.05,.054)],'upper_arm_r',DARK,7); r.rod(e-A3(0,.06,0),e+A3(0,.06,0),.075,'lower_arm_r',GLOW,8); cuff(r,e,w,.02,1.02,.105,.115,'lower_arm_r',HULL,9,seam=(1,)); on('lower_arm_r'); f,L=seg('lower_arm_r','wrist_r'); out=f[2] if f[2][0]<0 else -f[2]; shard(r,f[0]+f[3]*L*.25+out*.10,out-f[3]*.9,.36,.045,ORNG,.7); rune(r,f[0]+f[3]*L*.55+f[1]*.118,.055,f[1])
    hand_s(r,1.15,DARK,HULL); d=f'{PD}/{N}'; os.makedirs(d,exist_ok=True); figs(d,'figure_'+N,m,r,parts.sk,raw,1024,bk=dict(ao=.16,bev=.007,ns=12,spp=28))
def Lf(m,a,b,R,mt,n=7,caps=(DARK,DARK)): m.tube(a,b,[(t,w,w) for t,w in R],kit_b.B,mt,n,2.2,(0,0,1),caps,crease=34)
def grip(m): Lf(m,(0,.16,0),(0,-.14,0),[(0,.03),(.2,.036),(1,.032)],DARK,6); shard(m,(0,.20,0),(0,1,0),.18,.035,ORNG,.8)
def saw_():
    """axe slot: round blade of runes"""
    m=BP(); on('palm_r'); grip(m); Lf(m,(0,-.10,0),(0,-.36,0),[(0,.05),(.5,.075),(1,.06)],HULL); c=A3(0,-.56,0); m.ring(c,(1,0,0),.20,.045,.045,HULL,16); m.ring(c,(1,0,0),.14,.016,.03,GLOW,16); ball(m,c,.055,BLACK,8,k=5)
    for a in np.arange(8)*45.: d=A3(0,np.cos(np.radians(a)),np.sin(np.radians(a))); t=A3(0,-np.sin(np.radians(a)),np.cos(np.radians(a))); shard(m,c+d*.235,d+t*.9,.15,.035,ORNG,.4,(1,0,0))
    [m.arm([(q*.05,-.30,0),(q*.075,-.44,0),(q*.05,-.57,0)],[.03,.03,.02],[.018]*3,DARK,5,2.,side=(0,0,1)) for q in(-1,1)]; return m
def welder():
    """hammer slot: rune welder, spark point .58"""
    m=BP(); on('palm_r'); grip(m); Lf(m,(0,-.06,.03),(0,-.32,.03),[(0,.05),(.2,.085),(.8,.09),(1,.05)],HULL,8); Lf(m,(0,-.14,.03),(0,-.19,.03),[(0,.098),(1,.098)],TEAM,8); [m.arm([A3(0,-.28,.03)+pol(.07,a)[[0,2,1]],A3(0,-.40,.03)+pol(.115,a)[[0,2,1]],A3(0,-.53,.03)+pol(.035,a)[[0,2,1]]],[.022,.024,.003],[.022,.024,.003],ORNG,5) for a in(90,210,330)]; ball(m,(0,-.42,.03),.05,HOT,8,k=5); return m
def drill_():
    m=BP(); on('palm_r'); m.rod((-.13,.04,0),(.13,.04,0),.028,'palm_r',DARK,6); Lf(m,(0,.08,0),(0,-.44,0),[(0,.05),(.25,.10),(.8,.125),(1,.09)],HULL,8); Lf(m,(0,-.26,0),(0,-.32,0),[(0,.133),(1,.133)],TEAM,8); m.rod((0,-.22,0),(0,-.22,.20),.026,'palm_r',DARK,6); Lf(m,(0,-.42,0),(0,-1.02,0),[(0,.075),(.3,.055),(1,.004)],GLOW,6)
    for j in range(2): T=np.linspace(0,1,9); m.arm([A3(np.cos(t*8+j*np.pi)*(.115-.10*t),-.44-.52*t,np.sin(t*8+j*np.pi)*(.115-.10*t)) for t in T],[.030-.020*t for t in T],[.030-.020*t for t in T],ORNG,5)
    return m
def sickle():
    m=BP(); on('palm_r'); grip(m); Lf(m,(0,-.10,0),(0,-.26,0),[(0,.045),(.6,.07),(1,.05)],HULL); m.arm([(0,-.20,.04),(0,-.36,.17),(0,-.55,.17),(0,-.70,.06),(0,-.76,-.06)],[.05,.055,.045,.03,.004],[.022,.022,.018,.014,.004],HULL,6,2.,side=(0,.5,1),crease=24); m.arm([(0,-.24,.0),(0,-.38,.115),(0,-.54,.115),(0,-.67,.03),(0,-.74,-.06)],[.012,.02,.02,.016,.004],[.014]*4+[.004],GLOW,5,2.,side=(0,.5,1)); ball(m,(0,-.27,.0),.04,HOT,8,k=5); return m
TOOLS=dict(axe=saw_,hammer=welder,pickaxe=drill_,sickle=sickle)
if __name__=='__main__':
    a=sys.argv[1:] or ['body',*TOOLS]
    for n in a:
        if n=='body': thrall()
        else: race('elf'); raw=drone.skel_(); use(raw); weapon(N,f'weapon_voidelf_slave_{n}',TOOLS[n]())
