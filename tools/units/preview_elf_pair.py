from preview_magma_units import U2,Canvas,Anim,rd,np,Image,world; from PIL import ImageFilter; import sys
D='/home/claude/pkg/_modding_work/toolkit/units/out/elves'; E=D+'/../../../../extracted/'
def mk(D,T=(.02,.42,.04)):
    try: return U2(D,'figure_realm_crystalranger',[('weapon_realm_crystalbow','palm_l')],T),U2(D,'figure_realm_crystaldruid',[('weapon_realm_crystalstaff','palm_r')],T)
    except TypeError: return U2(D,'figure_realm_crystalranger',[('weapon_realm_crystalbow','palm_l')]),U2(D,'figure_realm_crystaldruid',[('weapon_realm_crystalstaff','palm_r')])
def shot(P,w,h,L,**k):
    c=Canvas(w,h,**{**dict(bg=(.24,.28,.13)),**k})
    for u,a,t,o,y in L: P[u].draw(c,a,t,o,y)
    return c.img()
R=Anim(rd(E+'archer/figure_elf_archer_idlewar.ska')) ; S=Anim(rd(D+'/figure_realm_crystaldruid_idle.ska')); r=np.random.default_rng(3)
G=[(int((i+j)%2),(R,S)[(i+j)%2],float(r.random()),((i-2)*1.6+r.uniform(-.3,.3),0,(j-1)*1.7+r.uniform(-.3,.3)),0) for i in range(5) for j in range(3)]
if __name__=='__main__':
    W=Image.new('RGB',(1900,1000)); 
    for k,d in enumerate(sys.argv[1:] or [D]):
        P=mk(d); W.paste(shot(P,900,1000,[(0,R,.1,(-.75,0,0),0),(1,S,.1,(.75,0,0),0)],fov=4.0,az=15,el=20,dist=45,target=(0,1.25,0)).resize((900,1000)) if k==0 else shot(P,1,1,[]),(0,0)) if k==0 else None; W.paste(shot(P,1000,500,G,fov=7,az=15,el=42,dist=60,target=(0,1,0)),(900,500*k))
    W.save('/tmp/ep.png')
