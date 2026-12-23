from fx import *; D=OUT+'/fx2'; os.makedirs(D,exist_ok=True)
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds')
C=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Particle_BlendMode=1,Random_Size=0,Rotation_Speed=0)
def e(name,slot,world,n,**k): return link(tr(g,**C,Particles=n,**k),slot,world).replace('particles="300"',f'particles="{n}"').replace('name="trail"',f'name="{name}"')
R='SpellCastHand_R'; line=dict(Emitter_Geometry=(0,0,.60),Translate=(0,0,-.79))
effect(D+'/Effect_RealmPaladin_Glow.xml',[e('halo',R,0,90,**line,Start_Color=(.10,.42,1),End_Color=(.05,.25,1),Start_Alpha=.60,End_Alpha=.45,Start_Size=.24,End_Size=.20,Trail_Length=0,Speed_Factor=.6),
    e('core',R,0,100,**line,Start_Color=(.65,.92,1),End_Color=(.45,.80,1),Start_Alpha=.55,End_Alpha=.45,Start_Size=.09,End_Size=.08,Trail_Length=0,Speed_Factor=.6)])
# coil tip and arc: the arc slots sit on bones that are parked inside the nose except during the attack
arc=lambda n,s:e(n,s,0,34,Emitter_Geometry=(.03,.03,.36),Translate=(0,0,-.10),Start_Color=(.35,.75,1),End_Color=(.10,.35,1),Start_Alpha=.5,End_Alpha=.2,Start_Size=.17,End_Size=.12,Trail_Length=0,Speed_Factor=1.5)
effect(D+'/Effect_RealmGunship_Coil.xml',[e('coil',R,0,24,Emitter_Geometry=(.015,.015,.03),Translate=(0,0,-.03),Start_Color=(.30,.70,1),End_Color=(.10,.35,1),Start_Alpha=.45,End_Alpha=.15,Start_Size=.17,End_Size=.28,Trail_Length=0,Speed_Factor=1.0),arc('arc1','LeftHand'),arc('arc2','SpellCastEye_R'),arc('arc3','SpellCastEye_L')])
F='effect_misc_flyingdeath_fire'; bb=[x for x in elements(src('effect_misc_explosionsmall_1')) if 'BB_Explosion' in x]; assert len(bb)==1
sp=el('effect_misc_explosionsmall_1',[re.search('name="([^"]*)"',x)[1] for x in elements(src('effect_misc_explosionsmall_1')) if 'Sparks' in x][0])
effect(D+'/Effect_RealmGunship_Death.xml',elements(src(F))+[sp]+bb,'base/sound/04_spells/effect_realm_gunship_death.xml',scale=1.5,like=F,dmin=8,dmax=57)
print(os.listdir(D))
