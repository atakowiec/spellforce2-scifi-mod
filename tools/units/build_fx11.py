"""Effects of the military elves and dwarves: small glows on real parts (reactor, coils, vents, exhausts), rail shot, artillery shell. Few particles: army units."""
from fx import *; import numpy as np; from mil import Skel,fig_chunks,MP,static,use,EX,A3,GLOW,ORNG,STEEL,DARK,HULL,pal,tex; import mil
D=OUT+'/fx11'; os.makedirs(D,exist_ok=True)
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds'); C=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Particle_BlendMode=1,Rotation_Speed=0,Random_Size=0,Trail_Length=0)
def e(name,slot,world,n,**k): return link(tr(g,**{**C,**k},Particles=n),slot,world).replace('particles="300"',f'particles="{n}"').replace('name="trail"',f'name="{name}"')
def loc(raw,bone): k=Skel(raw); i=k.idx[bone]; return lambda x,y,z:tuple((np.array([x,z,y,1.])@k.ib[i])[:3])
sk=lambda f:fig_chunks(EX+f+'.drs')['skel']; L_,R_,S='SpellCastHand_L','SpellCastHand_R','SpellHit'
glow=lambda n,s,p,sz,al,a,b,c=5,geo=(.02,.02,.02):e(n,s,0,c,Emitter_Geometry=geo,Translate=p,Start_Color=a,End_Color=b,Start_Alpha=al,End_Alpha=al*.45,Start_Size=sz,End_Size=sz*1.3,Speed_Factor=.55)
motes=lambda n,s,p,geo,a,b,c=8,sz=.05,up=.5:e(n,s,1,c,Emitter_Geometry=geo,Translate=p,Start_Color=a,End_Color=b,Start_Alpha=.9,End_Alpha=0,Start_Size=sz,End_Size=sz*.3,Speed_Factor=.45,Force=up,Force_Direction=(0,.7,0),Force_Variance=(.25,.15,.25))
smoke=lambda n,s,p,sz,c=7,al=.30,up=1.1:e(n,s,1,c,Emitter_Geometry=(.02,.02,.02),Translate=p,Shape=6,Shape2=7,Shape3=6,Particle_BlendMode=5,Start_Color=(.20,.19,.18),End_Color=(.34,.33,.32),Start_Alpha=al,End_Alpha=0,Start_Size=sz,End_Size=sz*4.2,Speed_Factor=.55,Force=up,Force_Direction=(0,.8,.10),Force_Variance=(.10,.08,.10),Rotation_Speed=.3)
M1,M2=(.50,1,.88),(.06,.42,.50); V1,V2=(.92,.50,1),(.36,.08,.62); O1,O2=(1,.56,.14),(.85,.14,.01)
# ---- elves
from anims import LREL; from asm import gun_local
G=gun_local(None,'orig'); I=np.linalg.inv(LREL); gp=lambda x,y,z:tuple((np.r_[np.array([x,y,z])@G,1]@I)[:3])
effect(D+'/Effect_RealmMil_Rifle.xml',[glow('coils',L_,gp(0,-.405,.10),.20,.34,M1,M2),glow('muzzle',L_,gp(0,-1.45,.10),.12,.40,M1,M2,4),glow('cell',L_,gp(0,.04,.17),.13,.30,M1,M2,4)])
p=loc(sk('druid/figure_elf_druid'),{'x':'spine_4'}['x']); effect(D+'/Effect_RealmMil_TechPack.xml',[glow('reactor',S,p(0,-.25,1.515),.26,.34,V1,V2),glow('crystal',S,p(0,.33,1.53),.34,.34,V1,V2,6,(.01,.08,.01)),motes('motes',S,p(0,.36,1.60),(.08,.10,.05),(1,.86,1),V1,8,.04)])
effect(D+'/Effect_RealmMil_Emitter.xml',[glow('core',R_,(.02,0,-1.16),.44,.36,V1,V2,8,(.02,.02,.14)),motes('motes',R_,(.02,0,-1.16),(.13,.13,.16),(1,.86,1),V1,14,.05,.35)])
p=loc(sk('treant/figure_elf_treant'),'spine02'); effect(D+'/Effect_RealmMil_Walker.xml',[glow('reactor',S,p(0,-.80,2.70),.85,.34,M1,M2,7),glow('battery',S,p(0,.62,3.75),1.05,.30,M1,M2,8,(.22,.25,.06)),motes('motes',S,p(0,.62,3.9),(.40,.35,.25),(.85,1,.96),M1,16,.09,.6),smoke('steam_l',S,p(.68,.58,3.46),.12,6,.20,1.3),smoke('steam_r',S,p(-.68,.58,3.46),.12,6,.20,1.3)])
# ---- dwarves
dw=lambda u:loc(sk(f'dwarf_{u}/figure_dwarf_{u}'),'spine_3'); p=dw('defender')
effect(D+'/Effect_RealmMil_SiegeGuard.xml',[glow('grille',S,p(0,-.42,1.05),.40,.36,O1,O2,6),glow('boiler',S,p(0,.53,1.09),.26,.34,O1,O2,4),smoke('stack_l',S,p(.182,.335,1.88),.055,7),smoke('stack_r',S,p(-.182,.335,1.88),.055,7),motes('sparks',S,p(0,.33,1.88),(.22,.04,.03),(1,.80,.34),O2,8,.035,.8)])
p=dw('elite'); effect(D+'/Effect_RealmMil_Breacher.xml',[glow('furnace',S,p(0,-.45,1.10),.50,.40,O1,O2,7),glow('boiler',S,p(0,.53,1.09),.26,.34,O1,O2,4),smoke('stack_l',S,p(.108,.345,2.0),.055,7,.34),smoke('stack_r',S,p(-.108,.345,2.0),.055,7,.34),motes('sparks',S,p(0,.33,1.95),(.30,.04,.08),(1,.80,.34),O2,12,.04,.9)])
effect(D+'/Effect_RealmMil_Hammer.xml',[glow('piston',R_,(0,0,-.80),.42,.28,O1,O2,6,(.14,.03,.03)),motes('sparks',R_,(0,0,-.80),(.25,.10,.10),(1,.80,.34),O2,6,.035,.4)])
for n,s in(('L',L_),('R',R_)): effect(D+f'/Effect_RealmMil_Saw{n}.xml',[glow('chain',s,(-.17,0,-.72),.30,.26,O1,O2,7,(.05,.02,.28)),motes('sparks',s,(-.20,0,-.80),(.10,.04,.25),(1,.80,.34),O2,8,.035,.5)])
import howitzer as H; raw=H.cskel(); p=loc(raw,'root'); q=loc(raw,'throwing_arm_attatchment_stone'); mz=H.BAR+H.dirb(H.EL)*(H.LEN+.06); effect(D+'/Effect_RealmMil_Howitzer.xml',[glow('muzzle','SpellCast',q(*mz),.42,.36,O1,O2,5),glow('engine',S,p(0,1.30,1.45),.70,.26,O1,O2,5,(.15,.02,.15)),smoke('exhaust_l',S,p(.585,1.67,2.02),.11,9,.36,1.4),smoke('exhaust_r',S,p(-.585,1.67,2.02),.11,9,.36,1.4),motes('sparks',S,p(0,1.67,2.0),(.6,.05,.05),(1,.80,.34),O2,8,.05,1.)])
# ---- shots
def nmesh(n,z): bt=src('effect_misc_bolttrail_sound'); m=elements(bt)[-1]; assert m.count('ME_Arrow.drs')==1; return tr(m.replace('ME_Arrow.drs',n+'.drs'),Translate=(0,0,z))
O_=os.path.join(HERE,'..','..','extracted','tower_shot')+'/'; ts=open(O_+'effect_arrow_tower_trajectory.xml',encoding='latin1',newline='').read(); core,trail,_=elements(ts)
def em(b,name,n,**k): b=tr(b,**{**dict(Random_Color=0,Random_Luminance=0),**k},Particles=n); b=re.sub(r'particles="\d+"',f'particles="{n}"',b,count=1); return re.sub(r'name="[^"]*"',f'name="{name}"',b,count=1)
effect(D+'/Effect_RealmMil_RailShot.xml',[em(core,'core',36,Start_Color=(.60,1,.92),End_Color=(.10,.70,.60),Start_Size=.24,End_Size=.05,Translate=(0,0,-.6)),em(trail,'trail',200,Start_Color=(.45,1,.86),End_Color=(.03,.36,.40),Start_Alpha=.80,Start_Size=.17,Trail_Length=9,Translate=(0,0,-.3)),nmesh('ME_RealmMil_RailSlug',-.3)],'base/sound/04_spells/effect_realm_mil_railshot.xml',like='effect_misc_bolttrail_sound',dmax=70)
FT='effect_fireball_tower_trajectory'; cut=lambda x,n:re.sub(r'particles="\d+"',f'particles="{n}"',tr(x,Particles=n))
effect(D+'/Effect_RealmMil_Shell.xml',[cut(tr(el(FT,'Rauch'),Start_Size=.30,End_Size=1.45,Translate=(0,0,.5),Emitter_Geometry=(.06,.06,.06)),50),cut(tr(el(FT,'Feuertrail'),Start_Size=.42,End_Size=.16,Translate=(0,0,.42),Trail_Length=4),50),cut(tr(el(FT,'Kern Hell'),Start_Size=.62,End_Size=.20,Translate=(0,0,.44)),30),nmesh('ME_RealmHowitzer_Shell',0)],'base/sound/04_spells/effect_realm_magma_boulder.xml',like='effect_misc_bolttrail_sound')
use(sk('druid/figure_elf_druid')); pal((74,112,116),(30,37,43),(130,255,224),(46,186,164)); m=MP(); m.tube((0,.50,0),(0,-.55,0),[(0,.004,.004),(.45,.030,.030),(.80,.042,.042),(1,.003,.003)],'pelvis',GLOW,6,2.,(0,0,1)); m.tube((0,.02,0),(0,-.12,0),[(0,.050,.050),(1,.056,.056)],'pelvis',STEEL,8,2.,(0,0,1),(DARK,DARK)); static(D,'ME_RealmMil_RailSlug','TX_RealmMil_RailSlug',m,64)
print({f:sum(int(x) for x in re.findall(r'particles="(\d+)"',open(D+'/'+f,encoding='latin1').read())) for f in sorted(os.listdir(D)) if f.endswith('.xml')})
