"""Aura of the Void Herald, second version: storm of void motes, rolling dark fog, burning wisps, real violet light. Written over Effect_PactVoid_Titan.xml (same name, no GameData change)."""
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from build_fx12 import *
import math; D=OUT+'/fx15'; os.makedirs(D,exist_ok=True); p=hit('darkelf_titan'); FX_D=(.075,.035,.13),(.17,.05,.26); c=(0,1.02,4.12)
arc=lambda a,r=1.80:p(math.cos(math.radians(a))*r,c[1],c[2]+math.sin(math.radians(a))*r); H_L,H_R='LeftHand','RightHand'   # slots that the .ams already has
lick=lambda n,s,q,geo,c1,c2,k,sz,al,up,sh=27:e(n,s,1,k,Emitter_Geometry=geo,Translate=q,Shape=26,Shape2=sh,Shape3=26,Start_Color=c1,End_Color=c2,Start_Alpha=al,End_Alpha=0,Start_Size=sz,End_Size=sz*.45,Speed_Factor=.75,Force=up,Force_Direction=(0,1,0),Force_Variance=(.18,.2,.18),Rotation_Speed=.12)
def lum(b,lo,hi): b,n=re.subn(r'(<Track type="Radiance"[^>]*>).*?(</Track>)',lambda m:m[1]+''.join(f'\r\n      <Entry index="{i:.8f}" value="{v:.8f}" />' for i,v in((0,lo),(.5,hi),(.98999995,lo)))+'\r\n    '+m[2],b,flags=re.S); assert n==1; return b
E_=[link(lum(light(V1,.3,.5,11.,0),.30,.48),S).replace('value1="0.00000000" value2="0.00000000" value3="0.00000000"','value1="%.8f" value2="%.8f" value3="%.8f"'%p(0,-1.6,3.2),1),
 glow('hole',S,p(0,-1.02,3.92),1.7,.15,V1,V2,6),glow('core',S,p(0,-1.04,3.92),.42,.12,VH,V1,3),glow('halo',S,p(*c),5.4,.13,V1,V2,5)]
E_+=[glow(f'arc{i}',S,arc(a),1.35,.22,V1,V2,3) for i,a in enumerate((8,70,110,172,242,298))]
E_+=[*[lick(f'halo fire {i}',S,arc(a,1.95),(.30,.06,.20),V1,V2,6,.42,.42,.8) for i,a in enumerate((12,58,78,102,122,168))],lick('shoulder fire',S,p(0,.35,4.55),(1.35,.30,.20),V1,V2,20,.50,.36,1.0),lick('chest fire',S,p(0,-.95,4.02),(.36,.05,.12),V1,V2,7,.30,.20,.8),
 motes('storm',S,p(0,.6,3.6),(2.3,1.6,1.6),VH,V1,50,.16,.9),motes('embers',S,p(0,.1,.6),(1.9,.2,1.9),VH,V1,34,.14,2.2),
 fog('back smoke',S,p(0,.75,4.0),1.25,14,.50,(.95,.30,.25),.9,*FX_D),fog('ground fog',S,p(0,.2,.25),1.9,26,.50,(1.9,.06,2.0),.30,*FX_D,.35),
 e('ground glow',S,1,12,Emitter_Geometry=(1.7,.05,1.8),Translate=p(0,.1,.30),Shape=24,Shape2=25,Shape3=24,Start_Color=(.42,.12,.80),End_Color=(.14,.02,.34),Start_Alpha=.26,End_Alpha=0,Start_Size=1.6,End_Size=2.6,Speed_Factor=.4,Force=.25,Force_Direction=(0,.3,0),Force_Variance=(.4,.1,.4),Rotation_Speed=.2)]
for n,s in(('l',H_L),('r',H_R)): E_+=[glow('claw glow '+n,s,(0,0,0),1.05,.22,V1,V2,4),lick('claw fire '+n,s,(0,0,0),(.26,.26,.26),V1,V2,10,.50,.45,.7)]
effect(f'{D}/Effect_PactVoid_Titan.xml',E_)
s=open(f'{D}/Effect_PactVoid_Titan.xml',encoding='latin1').read(); print('particles',sum(int(x) for x in re.findall(r'particles="(\d+)"',s)),'elements',s.count('<Element '))
