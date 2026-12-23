"""Crystal arrow, bow / staff / heart glow. Few particles: these are army units."""
import numpy as np; from fx import *; from crystal_elves import skel; D=OUT+'/fx3'; os.makedirs(D,exist_ok=True)
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds')
C=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Particle_BlendMode=1,Rotation_Speed=0)
def e(name,slot,world,n,**k): return link(tr(g,**{**C,'Random_Size':0,**k},Particles=n),slot,world).replace('particles="300"',f'particles="{n}"').replace('name="trail"',f'name="{name}"')
MI,DE=(.45,1,.88),(.06,.42,.62)
bt=src('effect_misc_bolttrail_sound'); mesh=elements(bt)[-1]; assert 'ME_Arrow.drs' in mesh; mesh=mesh.replace('ME_Arrow.drs','ME_RealmCrystal_Arrow.drs')
effect(D+'/Effect_RealmCrystal_Arrow.xml',[e('trail',None,1,44,Emitter_Geometry=(.01,.01,.05),Translate=(0,0,-.35),Start_Color=MI,End_Color=DE,Start_Alpha=.55,End_Alpha=0,Start_Size=.19,End_Size=.04,Trail_Length=3.2,Speed_Factor=1.4),
    e('dust',None,1,14,Emitter_Geometry=(.06,.06,.10),Translate=(0,0,-.2),Start_Color=(1,1,1),End_Color=MI,Start_Alpha=.9,End_Alpha=0,Start_Size=.055,End_Size=.02,Trail_Length=5,Speed_Factor=1.0,Force=.5,Force_Variance=(.4,.4,.4)),mesh],'base/sound/04_spells/effect_realm_crystal_arrow.xml',like='effect_misc_bolttrail_sound')
L,R='SpellCastHand_L','SpellCastHand_R'
effect(D+'/Effect_RealmCrystal_Bow.xml',[e('string',L,0,26,Emitter_Geometry=(.01,.01,.85),Translate=(.18,0,0),Start_Color=MI,End_Color=DE,Start_Alpha=.32,End_Alpha=.10,Start_Size=.13,End_Size=.08,Trail_Length=0,Speed_Factor=.7)])
VI,VD=(1,.48,.95),(.42,.06,.70)                                          # the druid is violet
effect(D+'/Effect_RealmCrystal_Staff.xml',[e('halo',R,0,14,Emitter_Geometry=(.02,.02,.18),Translate=(.02,0,-1.06),Start_Color=VI,End_Color=VD,Start_Alpha=.34,End_Alpha=.10,Start_Size=.36,End_Size=.50,Trail_Length=0,Speed_Factor=.6),
    e('motes',R,1,22,Emitter_Geometry=(.15,.15,.15),Translate=(.02,0,-1.06),Start_Color=(1,.82,1),End_Color=VI,Start_Alpha=.9,End_Alpha=0,Start_Size=.055,End_Size=.015,Trail_Length=0,Speed_Factor=.45,Force=.35,Force_Direction=(0,.6,0),Force_Variance=(.25,.15,.25))])
sk,J=skel('treant'); h=np.array([0,2.64,-.50,1])@sk.ib[sk.idx['spine02']]; print('heart in bone space',h.round(3)); S='SpellHit'
effect(D+'/Effect_RealmCrystal_Heart.xml',[e('heart',S,0,16,Emitter_Geometry=(.05,.05,.05),Translate=tuple(h[:3]),Start_Color=MI,End_Color=DE,Start_Alpha=.30,End_Alpha=.08,Start_Size=.75,End_Size=1.05,Trail_Length=0,Speed_Factor=.5),
    e('motes',S,1,26,Emitter_Geometry=(.7,.7,.5),Translate=(0,0,0),Start_Color=(.8,1,.95),End_Color=MI,Start_Alpha=.9,End_Alpha=0,Start_Size=.09,End_Size=.03,Trail_Length=0,Speed_Factor=.35,Force=.6,Force_Direction=(0,.7,0),Force_Variance=(.35,.2,.35))])
print({f:os.path.getsize(D+'/'+f) for f in os.listdir(D)})
