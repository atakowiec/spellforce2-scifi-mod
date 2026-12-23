"""Magma aura: chest / weapon glow, embers, burning boulder, lava light for dwarven buildings, mint lamp for elven buildings. Units stay below ~60 particles."""
from fx import *; import numpy as np; from sf2fig import *; from magma import Skel,fig_chunks; D=OUT+'/fx5'; os.makedirs(D,exist_ok=True)
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds'); C=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Particle_BlendMode=1,Rotation_Speed=0,Random_Size=0,Trail_Length=0)
def e(name,slot,world,n,**k): return link(tr(g,**{**C,**k},Particles=n),slot,world).replace('particles="300"',f'particles="{n}"').replace('name="trail"',f'name="{name}"')
Y,O,R=(1,.80,.34),(1,.42,.06),(.85,.09,.0); L_,R_,S,EY='SpellCastHand_L','SpellCastHand_R','SpellHit','SpellCastEye_L'
def loc(fig,bone):                                                              # design point -> bone space
    k=Skel(fig_chunks(f'{OUT}/magma/{fig}.drs')['skel']); i=k.idx[bone]; return lambda x,y,z:tuple((np.array([x,z,y,1.])@k.ib[i])[:3])
glow=lambda n,s,p,sz,al,c=8,geo=(.03,.03,.03):e(n,s,0,c,Emitter_Geometry=geo,Translate=p,Start_Color=O,End_Color=R,Start_Alpha=al,End_Alpha=al*.45,Start_Size=sz,End_Size=sz*1.35,Speed_Factor=.55)
embers=lambda n,s,p,geo,c=20,sz=.06,up=.9:e(n,s,1,c,Emitter_Geometry=geo,Translate=p,Start_Color=Y,End_Color=(1,.22,.02),Start_Alpha=1,End_Alpha=0,Start_Size=sz,End_Size=sz*.3,Speed_Factor=.42,Force=up,Force_Direction=(0,.8,0),Force_Variance=(.38,.15,.38))
flame=lambda n,s,p,c=10,sz=.26,up=.8,w=1,geo=(.05,.05,.05):e(n,s,w,c,Emitter_Geometry=geo,Translate=p,Shape=26,Shape2=27,Shape3=26,Start_Color=Y,End_Color=R,Start_Alpha=.75,End_Alpha=0,Start_Size=sz,End_Size=sz*.35,Speed_Factor=1.1,Force=up,Force_Direction=(0,.8,0),Force_Variance=(.12,.1,.12),Rotation_Speed=.3)
F1,F2,F3='figure_realm_magmadefender','figure_realm_magmaelite','figure_realm_magmamortar'
p=loc(F1,'spine_3'); effect(D+'/Effect_RealmMagma_DefenderAura.xml',[glow('furnace',S,p(0,-.42,1.08),.62,.42),glow('aura',S,p(0,0,.95),2.1,.10,5),embers('embers',S,p(0,.1,1.2),(.42,.42,.42),18),flame('stack1',S,p(.23,.37,1.80),4,.20,.7,1,(.02,.02,.02)),flame('stack2',S,p(-.23,.37,1.80),4,.20,.7,1,(.02,.02,.02))])
effect(D+'/Effect_RealmMagma_Hammer.xml',[glow('head',R_,(0,0,-.86),.50,.30,7,(.18,.05,.05)),embers('sparks',R_,(0,0,-.86),(.25,.12,.12),10,.045,.5)])
p=loc(F2,'spine_3'); h=loc(F2,'eyelid_l_END') if 'eyelid_l_END' in Skel(fig_chunks(f'{OUT}/magma/{F2}.drs')['skel']).idx else None; print('eyelid bone',h is not None)
effect(D+'/Effect_RealmMagma_EliteAura.xml',[glow('core',S,p(0,-.30,1.06),.60,.40),glow('aura',S,p(0,0,.95),2.1,.11,5),embers('embers',S,p(0,.05,1.3),(.42,.42,.42),18)]+([flame('hair',EY,h(0,.06,1.72),12,.30,.9,1,(.09,.09,.05))] if h else [flame('hair',S,p(0,.0,1.72),12,.30,.9,1,(.09,.09,.05))]))
for n,s in(('L',L_),('R',R_)): effect(D+f'/Effect_RealmMagma_Saw{n}.xml',[glow('teeth',s,(-.32,0,-.62),.46,.30,6,(.06,.03,.16)),embers('sparks',s,(-.34,0,-.62),(.10,.05,.22),6,.045,.5)])
p=loc(F3,'root'); q=loc(F3,'throwing_arm_attatchment_stone'); BM=np.array([0,.40-np.cos(np.radians(52))*1.90,1.12+np.sin(np.radians(52))*1.90])
effect(D+'/Effect_RealmMagma_MortarAura.xml',[glow('crucible',S,p(0,1.34,1.72),1.35,.36,8,(.18,.05,.18)),glow('aura',S,p(0,0,.9),3.6,.09,5,(.3,.1,.5)),embers('embers',S,p(0,1.34,1.7),(.42,.05,.42),20,.075,1.2),glow('muzzle','SpellCast',q(*BM),.75,.34,6)])
# boulder: own mesh, flame, sparks and smoke in the frame of the bolt effect
bt=src('effect_misc_bolttrail_sound'); mesh=elements(bt)[-1]; assert 'ME_Arrow.drs' in mesh; mesh=mesh.replace('ME_Arrow.drs','ME_RealmMagma_Boulder.drs'); FT='effect_fireball_tower_trajectory'
cut=lambda x,n:re.sub(r'particles="\d+"',f'particles="{n}"',tr(x,Particles=n))
fire=cut(tr(el(FT,'Kern Hell'),Start_Size=1.15,End_Size=.40,Translate=(0,0,0)),40); tail=cut(tr(el(FT,'Feuertrail'),Start_Size=.85,End_Size=.30,Translate=(0,0,-.10),Trail_Length=6),60); smoke=cut(tr(el(FT,'Rauch'),Start_Size=.35,End_Size=1.35,Translate=(0,0,0),Emitter_Geometry=(.10,.10,.10)),40)
drip=e('drips',None,1,24,Emitter_Geometry=(.25,.25,.25),Translate=(0,0,0),Start_Color=Y,End_Color=(1,.18,.02),Start_Alpha=1,End_Alpha=0,Start_Size=.12,End_Size=.05,Trail_Length=4,Speed_Factor=.8,Force=1.0,Force_Direction=(0,-.7,0),Force_Variance=(.35,.2,.35))
effect(D+'/Effect_RealmMagma_Boulder.xml',[fire,tail,smoke,drip,mesh],'base/sound/04_spells/effect_realm_magma_boulder.xml',like='effect_misc_bolttrail_sound')
# buildings: the Light element of the torch, recoloured, plus soft glow and embers
TX=open(os.environ.get('SF2_DWX','/home/claude/dwx')+'/fx/effect_building_torch.xml',encoding='latin1',newline='').read(); LI=[x for x in elements(TX) if 'type="Light"' in x][0]
def light(col,lo,hi,rng,y=1.):
    x=tr(LI,Color=col,Light_Range=rng,Translate=(0,y,0)); x=re.sub(r'range="[^"]*"',f'range="{rng:.8f}"',x,1); a,c=re.subn(r'(<Track type="Radiance"[^>]*>).*?(</Track>)',lambda m:m[1]+''.join(f'\r\n      <Entry index="{i:.8f}" value="{v:.8f}" />' for i,v in((0,lo),(.5,hi),(.98999995,lo)))+'\r\n    '+m[2],x,flags=re.S); assert c==1; return x
import fx; fx.FX,old=os.environ.get('SF2_DWX','/home/claude/dwx')+'/fx/',fx.FX
effect(D+'/Effect_RealmDwarf_Lava.xml',[light((1,.42,.08),.42,.62,15.),glow('glow',None,(0,.15,0),2.3,.24,7,(.25,.05,.25)),flame('flame',None,(0,.10,0),10,.55,1.3,0,(.16,.05,.16)),embers('embers',None,(0,.15,0),(.45,.05,.45),20,.085,1.8)],like='effect_building_torch')
effect(D+'/Effect_RealmCrystal_Lamp.xml',[light((.40,1,.86),.20,.32,12.),e('glow',None,0,6,Emitter_Geometry=(.03,.03,.03),Translate=(0,.05,0),Start_Color=(.45,1,.88),End_Color=(.06,.42,.62),Start_Alpha=.40,End_Alpha=.14,Start_Size=.7,End_Size=1.0,Speed_Factor=.5),e('motes',None,0,8,Emitter_Geometry=(.2,.05,.2),Translate=(0,.05,0),Start_Color=(.8,1,.95),End_Color=(.45,1,.88),Start_Alpha=.9,End_Alpha=0,Start_Size=.06,End_Size=.02,Speed_Factor=.35,Force=.7,Force_Direction=(0,.7,0),Force_Variance=(.2,.1,.2))],like='effect_building_torch')
for f in sorted(os.listdir(D)): s=open(D+'/'+f,encoding='latin1').read(); print(f,sum(int(x) for x in re.findall(r'particles="(\d+)"',s)),re.findall(r'SoundFilename" value="([^"]*)"',s))
