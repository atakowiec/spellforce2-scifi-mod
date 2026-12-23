"""Void Cult effects: worker drone, casters, blades, shadows (thick smoke), Titan, lamps for the Pact buildings. Units stay below ~60 particles."""
from fx import *; import fx,numpy as np; from magma import Skel,fig_chunks; D=OUT+'/fx12'; os.makedirs(D,exist_ok=True); PU=os.path.join(HERE,'..','..','extracted','pact_units')+'/figure_'
g=el('effect_misc_bolttrail_sound','trail').replace('RGB_Particles.dds','base/gfx/effects/std_particles.dds'); C=dict(Particle_Texture_Division=3,Shape=4,Shape2=4,Shape3=4,Force=0,Force_Direction=(0,0,0),Particle_BlendMode=1,Rotation_Speed=0,Random_Size=0,Trail_Length=0)
def e(name,slot,world,n,**k): return link(tr(g,**{**C,**k},Particles=n),slot,world).replace('particles="300"',f'particles="{n}"').replace('name="trail"',f'name="{name}"')
def loc(raw,bone): k=Skel(raw); i=k.idx[bone]; return lambda x,y,z:tuple((np.array([x,z,y,1.])@k.ib[i])[:3])
def hit(f):
    """frame of the bone that the slot SpellHit is tied to"""
    n=re.search(r'name="SpellHit">\s*<link bone="([^"]*)"',open(PU+f+'.ams').read())[1]; k=Skel(sk(f)); c=[b for b in(n,re.sub(r'^Fig_|_tskel_a$','',n)) if b in k.idx]; print(f,n); return loc(sk(f),c[0])
sk=lambda f:fig_chunks(PU+f+'.drs')['skel']; L_,R_,S,EY='SpellCastHand_L','SpellCastHand_R','SpellHit','SpellCastEye_R'
glow=lambda n,s,p,sz,al,a,b,c=5,geo=(.02,.02,.02):e(n,s,0,c,Emitter_Geometry=geo,Translate=p,Start_Color=a,End_Color=b,Start_Alpha=al,End_Alpha=al*.45,Start_Size=sz,End_Size=sz*1.3,Speed_Factor=.55)
motes=lambda n,s,p,geo,a,b,c=8,sz=.05,up=.5:e(n,s,1,c,Emitter_Geometry=geo,Translate=p,Start_Color=a,End_Color=b,Start_Alpha=.9,End_Alpha=0,Start_Size=sz,End_Size=sz*.3,Speed_Factor=.45,Force=up,Force_Direction=(0,.7,0),Force_Variance=(.25,.15,.25))
fog=lambda n,s,p,sz,c,al=.45,geo=(.2,.05,.2),up=.35,a=(.10,.05,.15),b=(.20,.07,.24),d=.7:e(n,s,1,c,Emitter_Geometry=geo,Translate=p,Shape=24,Shape2=25,Shape3=24,Particle_BlendMode=5,Start_Color=a,End_Color=b,Start_Alpha=al,End_Alpha=0,Start_Size=sz,End_Size=sz*1.9,Speed_Factor=.45,Force=up,Force_Direction=(0,d,0),Force_Variance=(.35,.15,.35),Rotation_Speed=.25)
V1,V2,VH=(.72,.34,1),(.30,.05,.62),(.93,.74,1); M1,M2,MH=(1,.26,.62),(.55,.02,.26),(1,.76,.90); G1,G2,GH=(.40,1,.66),(.04,.45,.22),(.85,1,.92); F=lambda n:f'{D}/Effect_PactVoid_{n}.xml'
from thrall import drone; raw=drone.skel_(); p=loc(raw,'spine_5')
effect(F('Thrall'),[glow('flame',S,p(0,.03,.86),.70,.36,V1,V2,6),glow('hole',S,p(0,-.42,1.55),.42,.30,V1,V2,4),motes('sparks',EY,(0,0,0),(.03,.03,.03),VH,V1,22,.075,1.4)])
effect(F('Staff'),[glow('hole',R_,(0,0,-.93),.46,.40,V1,V2,7),motes('motes',R_,(0,0,-.93),(.13,.10,.13),VH,V1,14,.05,.35)])
effect(F('NecroStaff'),[glow('head',R_,(0,0,-.95),.46,.38,G1,G2,7),motes('souls',R_,(0,0,-.95),(.12,.10,.12),GH,G1,14,.055,.6)])
p=hit('darkelf_necromancer'); effect(F('NecroAura'),[fog('mist',S,p(0,.05,.22),.55,9,.38,(.35,.04,.35),.15,(.05,.16,.10),(.08,.30,.18)),motes('souls',S,p(0,.05,.8),(.45,.45,.45),GH,G1,10,.055,.7)])
for n,s in(('L',L_),('R',R_)): effect(F('Blade'+n),[glow('edge',s,(0,0,-.42),.26,.26,V1,V2,5,(.02,.02,.20)),motes('motes',s,(0,0,-.42),(.06,.06,.25),VH,V1,5,.035,.3)]); effect(F('Dagger'+n),[glow('edge',s,(0,0,-.42),.26,.26,M1,M2,5,(.02,.02,.20)),motes('drops',s,(0,0,-.55),(.05,.05,.20),MH,M1,6,.04,-.5)])
effect(F('Sword'),[glow('edge',R_,(0,0,-.70),.36,.28,V1,V2,7,(.02,.02,.40)),motes('motes',R_,(0,0,-.70),(.07,.07,.45),VH,V1,10,.045,.4)])
p=hit('darkelf_shadowknight'); effect(F('Knight'),[fog('hooves',S,p(0,.1,.20),.55,10,.36,(.30,.03,.70),.12),motes('motes',S,p(0,.2,1.2),(.45,.5,.8),VH,V1,10,.05,.6)])
p=hit('darkelf_arachnis'); effect(F('Arachnis'),[glow('hole',S,p(0,2.35,2.55),1.10,.34,V1,V2,7),motes('motes',S,p(0,2.35,2.6),(.6,.5,.6),VH,V1,14,.09,.6)])
p=hit('gargoyle_stone'); effect(F('Stone'),[glow('rune',S,p(0,-.52,2.10),.55,.34,V1,V2,5),motes('dust',S,p(0,0,1.9),(.5,.45,.5),VH,V1,9,.055,.35)])
p=hit('shadow_assassin'); effect(F('Assassin'),[fog('smoke',S,p(0,.12,.30),.42,14,.50,(.18,.05,.18)),glow('eyes',S,p(0,-.16,1.93),.24,.34,M1,M2,4)])
p=hit('shadow_nightmare'); effect(F('Nightmare'),[fog('smoke',S,p(0,.45,.55),.46,14,.46,(.18,.10,.40)),glow('heart',S,p(0,-.28,1.66),.42,.36,M1,M2,5),motes('embers',S,p(0,.1,1.4),(.45,.45,.45),MH,M1,10,.05,.5)])
p=hit('shadow_ravage'); effect(F('Ravage'),[fog('smoke',S,p(0,.08,.35),.95,20,.55,(.45,.08,.40),.40),fog('back',S,p(0,.45,1.9),.60,8,.40,(.30,.10,.10),.6),glow('heart',S,p(0,-.50,2.03),.85,.42,M1,M2,6),motes('embers',S,p(0,0,1.6),(.7,.5,.6),MH,M1,14,.07,.6)])
p=hit('darkelf_titan'); effect(F('Titan'),[glow('hole',S,p(0,-1.0,3.92),1.5,.38,V1,V2,7),glow('ring',S,p(0,1.05,4.05),4.6,.13,V1,V2,5),motes('motes',S,p(0,.9,4.05),(2.0,.25,2.0),VH,V1,24,.14,.7),fog('rift',S,p(0,.2,.4),1.5,12,.38,(1.1,.1,1.2),.25)])
# building lamps from the Light element of the torch
E1=os.path.join(HERE,'..','..','extracted','pact_misc')+'/'; TX=open(E1+'effect_building_torch.xml',encoding='latin1',newline='').read(); LI=[x for x in elements(TX) if 'type="Light"' in x][0]
def light(col,lo,hi,rng,y=1.):
    x=tr(LI,Color=col,Light_Range=rng,Translate=(0,y,0)); x=re.sub(r'range="[^"]*"',f'range="{rng:.8f}"',x,1); a,c=re.subn(r'(<Track type="Radiance"[^>]*>).*?(</Track>)',lambda m:m[1]+''.join(f'\r\n      <Entry index="{i:.8f}" value="{v:.8f}" />' for i,v in((0,lo),(.5,hi),(.98999995,lo)))+'\r\n    '+m[2],x,flags=re.S); assert c==1; return x
fx.FX=E1
for n,(a,b,h) in dict(Violet=(V1,V2,VH),Magenta=(M1,M2,MH),Green=(G1,G2,GH),Fire=((1,.50,.10),(.85,.12,.0),(1,.82,.40))).items(): effect(F('Lamp'+n),[light(a,.24,.38,13.),glow('glow',None,(0,.05,0),.85,.40,a,b,6),motes('motes',None,(0,.05,0),(.25,.10,.25),h,a,10,.065,.8)],like='effect_building_torch')
fx.FX=os.path.join(HERE,'..','..','extracted','effects')+'/'
print({f[16:-4]:sum(int(x) for x in re.findall(r'particles="(\d+)"',open(D+'/'+f,encoding='latin1').read())) for f in sorted(os.listdir(D))})
