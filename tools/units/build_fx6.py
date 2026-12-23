"""Builder drone: thruster glow, beacon, work sparks (the spark slot sits far below the ground except while a tool works)."""
import build_fx5 as F5; from build_fx5 import *; import fx; fx.FX=F5.old; from drone import skel_; from magma import Skel; D=OUT+'/fx6'; os.makedirs(D,exist_ok=True); k=Skel(skel_()); i=k.idx['spine_5']; p=lambda x,y,z:tuple((np.array([x,z,y,1.])@k.ib[i])[:3]); S='SpellHit'
gl=lambda n,q,sz,al,c,a,b:e(n,S,0,c,Emitter_Geometry=(.02,.02,.02),Translate=q,Start_Color=a,End_Color=b,Start_Alpha=al,End_Alpha=al*.45,Start_Size=sz,End_Size=sz*1.3,Speed_Factor=.6)
effect(D+'/Effect_RealmDrone.xml',[gl('thruster',p(0,.03,.90),.62,.34,5,(.45,1,.92),(.06,.42,.62)),gl('beacon',p(0,.52,2.09),.30,.42,3,(1,.62,.16),(1,.20,.02)),
    e('sparks','SpellCastEye_R',1,24,Emitter_Geometry=(.03,.03,.03),Translate=(0,0,0),Start_Color=(1,.95,.70),End_Color=(1,.30,.02),Start_Alpha=1,End_Alpha=0,Start_Size=.075,End_Size=.02,Speed_Factor=1.9,Force=1.5,Force_Direction=(0,.45,0),Force_Variance=(.75,.6,.75),Force_Gravity=(0,-.6,0))])
print(re.findall(r'particles="(\d+)"',open(D+'/Effect_RealmDrone.xml',encoding='latin1').read()))
