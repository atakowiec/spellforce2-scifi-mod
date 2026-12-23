"""Living Star effects. One Titan per player, so he may use more particles and real lights. Emitters hang directly on bones (slot = full bone name, as in original effects)."""
import build_fx5 as F5; from build_fx5 import *; import fx; fx.FX=F5.old; from livingstar import skel_,PLAN,pc,PR,HC; from magma import Skel; D=OUT+'/fx7'; os.makedirs(D,exist_ok=True); k=Skel(skel_())
off=lambda b,p:tuple((np.array([p[0],p[2],p[1],1.])@k.ib[k.idx[b]])[:3]); BN=lambda b:f'Fig_{b}_tskel_a'; W_,Y,O,R=(1,.97,.80),(1,.80,.34),(1,.48,.08),(.80,.12,0); S='SpellHit'; Z=(0,0,0)
def E(name,slot,world,n,geo,at,c0,c1,a0,a1,s0,s1,**kw): return e(name,slot,world,n,Emitter_Geometry=geo,Translate=at,Start_Color=c0,End_Color=c1,Start_Alpha=a0,End_Alpha=a1,Start_Size=s0,End_Size=s1,**{**dict(Speed_Factor=.6),**kw})
UPF=lambda f,v=.35:dict(Force=f,Force_Direction=(0,.8,0),Force_Variance=(v,.15,v)); core=off('spine_5',(0,-.82,3.60)); mid=off('spine_5',(0,0,3.0))
LB=[x for x in elements(TX) if 'type="Light"' in x][0]
def lamp(slot,col,lo,hi,rng,at=Z):
    x=light(col,lo,hi,rng); x=tr(x,Translate=at); return link(x,slot,0)
els=[lamp(S,(1,.72,.30),.50,.80,16.,core),
 E('core',S,0,9,(.05,.05,.05),core,Y,O,.15,.06,1.1,1.6),E('corona',S,0,6,(.1,.1,.1),mid,Y,R,.13,.04,5.6,7.0,Speed_Factor=.35),
 E('plasma',S,1,34,(.50,1.0,.50),mid,O,R,.24,0,.60,.18,Shape=26,Shape2=27,Shape3=26,Rotation_Speed=.3,Speed_Factor=.9,**UPF(1.6,.2)),
 E('embers',S,1,44,(1.5,1.3,1.7),mid,W_,O,1,0,.11,.03,Speed_Factor=.40,**UPF(1.3,.45)),
 E('face',BN('head'),0,5,(.03,.03,.03),off('head',(0,-.46,4.46)),Y,O,.18,.07,.42,.60)]
for w in('up_wing','low_wing'):
    for s in('_l','_r'): b=f'{w}_index_1{s}'; els.append(E('dust_'+w[:2]+s,BN(b),1,11,(.55,.2,.55),Z,W_,O,.9,0,.17,.03,Speed_Factor=.45,Force=.5,Force_Direction=(0,-.6,0),Force_Variance=(.4,.2,.4)))
for s in('_l','_r'): els.append(E('step'+s,BN('ankle'+s),1,10,(.18,.06,.18),off('ankle'+s,(.53 if s=='_l' else -.53,-.1,.12)),Y,R,.55,0,.55,.15,Shape=26,Shape2=27,Shape3=26,Speed_Factor=.7,**UPF(.6,.2)))
for i,(b,c0,c1) in enumerate(zip(PLAN,((.45,1,.90),(1,.50,.10),(.45,.80,1)),((.05,.40,.60),(.8,.1,0),(.05,.25,.8)))): els+=[E(f'planet{i}',BN(b),0,3,(.02,.02,.02),off(b,pc(i)),c0,c1,.34,.14,PR[i]*3.0,PR[i]*3.8),E(f'trail{i}',BN(b),1,9,(.08,.08,.08),off(b,pc(i)),c0,c1,.55,0,.24,.05,Speed_Factor=.9)]
F='mouth_EFFECT_END'; I_='head_EFFECT_END'
els+=[E('flare',BN(F),0,9,(.1,.1,.1),Z,Y,O,.15,.05,3.4,5.4,Speed_Factor=1.3),E('rays',BN(F),1,36,(1.1,.6,1.1),Z,W_,O,1,0,.22,.05,Speed_Factor=1.2,Force=1.2,Force_Direction=(0,.4,0),Force_Variance=(.9,.7,.9)),lamp(BN(F),(1,.85,.50),.9,1.3,18.),
 E('burst',BN(I_),1,110,(.25,.05,.25),Z,W_,R,1,0,.20,.04,Speed_Factor=1.1,Force=6.0,Force_Direction=(0,.55,0),Force_Variance=(.75,.45,.75),Force_Gravity=(0,-.8,0)),
 E('ring',BN(I_),1,60,(.3,.02,.3),Z,O,R,.55,0,1.0,.35,Shape=26,Shape2=27,Shape3=26,Speed_Factor=1.2,Force=5.0,Force_Direction=(0,.03,0),Force_Variance=(1,.03,1)),
 E('flash',BN(I_),0,5,(.05,.05,.05),(0,.4,0),Y,O,.30,.06,3.0,4.8,Speed_Factor=2.0),lamp(BN(I_),(1,.75,.35),1.0,1.5,14.,(0,1.2,0))]
effect(D+'/Effect_RealmTitan_Star.xml',els)
L=dict(Emitter_Geometry=(.03,.03,1.45),Translate=(0,0,-2.0))
for n,sl in(('L','SpellCastHand_L'),('R','SpellCastHand_R')):
    g3=(.03,.03,1.45); at=(0,0,-2.0); effect(D+f'/Effect_RealmTitan_Blade{n}.xml',[E('halo',sl,0,30,g3,at,O,R,.17,.08,.62,.85,Speed_Factor=.6),*[E(f'drops{k}',sl,1,6,(.22,.22,.22),(0,0,z),W_,O,1,0,.10,.03,Speed_Factor=.6,Force=.8,Force_Direction=(0,-.4,0),Force_Variance=(.4,.3,.4)) for k,z in enumerate((-.9,-2.0,-3.1))]])
for f in sorted(os.listdir(D)): s=open(D+'/'+f,encoding='latin1').read(); print(f,sum(int(x) for x in re.findall(r'particles="(\d+)"',s)),'lights',s.count('type="Light"'),sorted(set(re.findall(r'slot="([^"]*)"',s)))[:30])
