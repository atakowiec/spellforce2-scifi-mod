import sys; sys.path.insert(0,'/home/claude/pkg/_modding_work/toolkit/units'); import preview_magma_aura as PA; from preview_drone import *; from pose import world; from PIL import ImageFont; import math
PA.FXD=T+'out/fx6/'; BN={'SpellHit':'spine_5','SpellCastEye_R':'head_EFFECT_END'}
def us(w,h,L,**k):
    im=scene(w,h,L,**k); c=Canvas(w,h,**k); ps=[]; rng=np.random.default_rng(6)
    for u,an,t,o,y in L:
        Wd=world(u.sk,an,t); q=math.radians(y); R=np.eye(4); R[:3,:3]=[[math.cos(q),0,-math.sin(q)],[0,1,0],[math.sin(q),0,math.cos(q)]]; R[3,:3]=o; ps+=[p for p in PA.parts('Effect_RealmDrone.xml',lambda s:Wd[u.sk.idx[BN[s]]]@R,rng) if p[0][1]>.02]
    return PA.paint(im,c,ps)
F_=lambda n,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+n+'.ttf',z)
W=Image.new('RGB',(2400,1560),(24,27,30)); d=ImageDraw.Draw(W); K=dict(dist=40)
W.paste(us(900,820,[(U(WG),A('idle'),.25,(0,0,0),0)],fov=3.4,az=28,el=14,target=(0,1.25,0),**K),(0,0))
G=[(U(DR),A('chop_stone'),.5,(-2.6,0,1.2),-25),(U(WG),A('build'),.3,(0,0,1.8),15),(U(GO('iron')),A('carryshoulder'),.3,(2.4,0,1.2),50),(U(LC),A('pick_lenya'),.32,(-1.5,0,-1.4),10),(U(GO('stone')),A('carryshoulder'),.6,(.9,0,-1.6),-60),(U(WG),A('run'),.5,(3.1,0,-1.5),80)]
W.paste(us(1500,820,G,fov=8.6,az=20,el=38,target=(.3,.8,0),**K),(900,0))
for i,(w,a,t,nm) in enumerate(((WG,'build',.35,'Builds: welding gun'),(DR,'chop_silver',.5,'Stone and silver: rock drill'),(LC,'pick_lenya',.32,'Lenya: laser cutter'),(GO('stone'),'carryshoulder',.3,'Carries stone'),(GO('iron'),'carryshoulder',.3,'Carries silver'),(GO('lenya'),'carryshoulder',.3,'Carries lenya'),(WG,'attackright',.34,'Attack'),(WG,'die',.95,'Dies'))):
    x,y=(i%4)*600,840+(i//4)*360; W.paste(us(600,350,[(U(w),A(a),t,(0,0,0),0)],fov=4.0,az=35,el=24,target=(0,1.28 if a!='die' else .7,0),**K),(x,y)); d.text((x+14,y+10),nm,font=F_('',24),fill=(240,242,244))
W.save('/tmp/drone_final.png'); W.save('/mnt/user-data/outputs/builder_drone.jpg',quality=90); W.save('/home/claude/builder_drone.jpg',quality=90)
