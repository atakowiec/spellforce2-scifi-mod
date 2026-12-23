from fx import *; from makeunit import static,parts,tex; from parts import *; import tank as T
D=OUT+'/fx'; os.makedirs(D,exist_ok=True)
# --- lightsaber: a line of soft glows on the blade + a short ribbon left behind by swings
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds'); SL='SpellCastHand_R'
common=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Emitter_Geometry=(0,0,.44),Translate=(0,0,-.60),Particle_BlendMode=1,Random_Size=0,Rotation_Speed=0)
halo=link(tr(g,**common,Start_Color=(.10,.42,1),End_Color=(.05,.25,1),Start_Alpha=.60,End_Alpha=.45,Start_Size=.20,End_Size=.17,Particles=70,Trail_Length=0,Speed_Factor=.6),SL,0).replace('particles="300"','particles="70"').replace('name="trail"','name="halo"')
core=link(tr(g,**common,Start_Color=(.65,.92,1),End_Color=(.45,.80,1),Start_Alpha=.55,End_Alpha=.45,Start_Size=.075,End_Size=.07,Particles=80,Trail_Length=0,Speed_Factor=.6),SL,0).replace('particles="300"','particles="80"').replace('name="trail"','name="core"')
# no emitter with world=1 along the blade: the emitter box then keeps the axes of the map and shows as a line across the sword
effect(D+'/Effect_RealmBlade_Glow.xml',[halo,core])
# --- missile: own mesh, flame, smoke; same frame as the arrow effect (mesh sits 0.7 ahead)
T.use(); LITE_=parts.LITE; m=parts.Parts(); B=T.HB
m.cyl((0,-.20,0),(0,.42,0),.052,B,HULL,8,.0); m.cyl((0,-.36,0),(0,-.19,0),.012,B,ORNG,8,.0,r1=.052); m.cyl((0,.40,0),(0,.47,0),.036,B,DARK,8,.0); m.cyl((0,-.06,0),(0,0,0),.0545,B,ORNG,8,.0)
for a in(45,135): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); m.prism([(-.135,.44),(.135,.44),(.135,.36),(.05,.24),(-.05,.24),(-.135,.36)],-.006,.006,(np.zeros(3),np.array([c,0,s]),np.array([0,1.,0]),np.array([-s,0,c])),B,DARK,.0)
static(D,'ME_RealmTank_Missile','TX_RealmTank_Missile',m,128)
bt=src('effect_misc_bolttrail_sound'); mesh=elements(bt)[-1]; assert 'ME_Arrow.drs' in mesh; mesh=mesh.replace('ME_Arrow.drs','ME_RealmTank_Missile.drs')
F='effect_fireball_tower_trajectory'; fire=tr(el(F,'Kern Hell'),Start_Size=.55,End_Size=.18,Translate=(0,0,-.22)); tail=tr(el(F,'Feuertrail'),Start_Size=.34,End_Size=.16,Translate=(0,0,-.15),Trail_Length=5); smoke=tr(el(F,'Rauch'),Start_Size=.16,End_Size=.85,Translate=(0,0,0),Emitter_Geometry=(.04,.04,.04))
effect(D+'/Effect_RealmTank_Missile.xml',[fire,tail,smoke,mesh],'base/sound/04_spells/effect_realm_tank_launch.xml',like='effect_misc_bolttrail_sound')
# --- diesel puffs from the rear
ex=lambda n,x:link(tr(g,Particle_Texture_Division=3,Shape=6,Shape2=7,Shape3=6,Force=1.6,Force_Direction=(0,.55,.35),Force_Variance=(.12,.08,.08),Force_Gravity=(0,.12,0),Emitter_Geometry=(.03,.03,.03),Translate=(x,0,.15),Particle_BlendMode=5,Start_Color=(.22,.23,.25),End_Color=(.34,.35,.37),Start_Alpha=.32,End_Alpha=0,Start_Size=.10,End_Size=.55,Particles=13,Trail_Length=0,Speed_Factor=.55,Rotation_Speed=.3),'SpellCastHand_L',1).replace('particles="300"','particles="13"').replace('name="trail"',f'name="{n}"')
effect(D+'/Effect_RealmTank_Exhaust.xml',[ex('exhaust_l',.38),ex('exhaust_r',-.38)])
s=src('effect_misc_explosionsmall_1'); effect(D+'/Effect_RealmTank_Explosion.xml',elements(s),scale=2.4,like='effect_misc_explosionsmall_1')
print([(f,os.path.getsize(D+'/'+f)) for f in sorted(os.listdir(D))])
