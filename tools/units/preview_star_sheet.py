import sys; import preview_magma_aura as PA; from preview_star import *; import preview_drone as PD, preview_magma_units as PM; from PIL import ImageFont
PA.FXD=T+'out/fx7/'; SL={'SpellHit':'spine_5','SpellCastHand_L':'palm_l','SpellCastHand_R':'palm_r'}
def us(w,h,L,extra=(),**k):
    im=scene(w,h,L+list(extra),**k); c=Canvas(w,h,**k); rng=np.random.default_rng(6); ps=[]
    for u,an,t,o,y in L:
        W=world(u.sk,an,t); q=math.radians(y); R=np.eye(4); R[:3,:3]=[[math.cos(q),0,-math.sin(q)],[0,1,0],[math.sin(q),0,math.cos(q)]]; R[3,:3]=o; M=lambda s:W[u.sk.idx[SL.get(s) or s[4:-8]]]@R
        for f in('Star','BladeL','BladeR'): ps+=[p for p in PA.parts(f'Effect_RealmTitan_{f}.xml',M,rng) if p[0][1]>-.3]
    return PA.paint(im,c,ps)
F_=lambda n,z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+n+'.ttf',z)
if __name__=='__main__':
    W=Image.new('RGB',(2400,1700),(20,18,20)); d=ImageDraw.Draw(W)
    W.paste(us(1100,1000,[(ST,SA('idle'),.10,(0,0,0),0)],fov=7.4,az=18,el=9,dist=60,target=(0,3.15,0)),(0,0))
    arm=[(PM.De,PM.A('defender','run'),.1+.2*i,(-5+2.0*i,0,-4.2-.3*(i%2)),0) for i in range(3)]+[(PM.El,PM.A('elite','run'),.2*i,(1.4+2.0*i,0,-4.3+.3*(i%2)),0) for i in range(3)]+[(PM.Ca,PM.CA('run'),.2,(-6.2,0,1.2),0),(PD.U(PD.WG),PD.A('walk'),.3,(5.6,0,-1.0),0),(PD.U(PD.GO('iron')),PD.A('carryshoulder'),.3,(7.2,0,.8),-20)]
    W.paste(us(1300,1000,[(ST,SA('walk'),.25,(0,0,.6),0)],arm,fov=12.6,az=14,el=33,dist=70,target=(.3,1.9,-.6)),(1100,0))
    for i,(a,t,nm) in enumerate((('attackleft',.45,'Attack: both blades'),('special_cast',.75,'Thunder spell: leap, blades to the sky'),('special_resolve',.04,'Thunder spell: landing'),('die',.80,'Death: the star falls'))):
        W.paste(us(600,690,[(ST,SA(a),t,(0,0,0),0)],fov=(8.6,9.6,9.8,9.4)[i],az=(30,20,14,24)[i],el=(12,8,14,20)[i],dist=60,target=(0,(3.1,4.4,2.6,1.6)[i],0)),(600*i,1010)); d.text((600*i+18,1022),nm,font=F_('',25),fill=(250,246,236))
    W.save('/tmp/star_final.png'); W.save('/mnt/user-data/outputs/living_star_titan.jpg',quality=91); W.save('/home/claude/living_star_titan.jpg',quality=90)
