import sys; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
from pactkit import *; D=PD+'/voidelf_slave'; g=race('elf')
A=lambda n:Anim(rd(f'{D}/figure_voidelf_slave_{n}.ska')); T=lambda n:(f'weapon_voidelf_slave_{n}','palm_r'); G=lambda n:(f'good_human_worker_{n}','palm_l'); H,D_,S,X=[T(n) for n in('hammer','pickaxe','sickle','axe')]
C={}
def U(w): 
    if w not in C: C[w]=U2(D,'figure_voidelf_slave',[w],g)
    return C[w]
P=[(H,'idle',.05,30),(X,'idle',.3,205),(H,'run',.3,35),(H,'build',.3,35),(D_,'chop_stone',.5,35),(S,'pick_lenya',.33,35),(H,'attackright',.33,35),(G('stone'),'carryshoulder',.3,35),(G('iron'),'idleshoulder',.3,205),(H,'die',.2,35),(H,'die',.4,35),(H,'die',1.,35)]
W=Image.new('RGB',(6*400,2*470))
for i,(w,a,t,az) in enumerate(P): W.paste(scene(400,470,[(U(w),A(a),t,(0,0,0),0)],bloom=.8,az=az,el=16,dist=40,fov=4.4,target=(0,1.35,0)),((i%6)*400,(i//6)*470))
W.save(sys.argv[1],quality=90)
