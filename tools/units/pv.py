import sys; sys.path.insert(0,__file__.rpartition('/')[0] or '.')
from pactkit import *
R=dict(shadowblade=('voidelf_shadowblade','darkelf_shadowblade','elf',[('weapon_voidelf_shadowblade_dagger','palm_r'),('weapon_voidelf_shadowblade_dagger','palm_l')]),
 sorceress=('voidelf_sorceress','darkelf_sorceress','elf',[('weapon_voidelf_sorceress_staff','palm_r')]),
 necromancer=('voidelf_necromancer','darkelf_necromancer','necro',[('weapon_voidelf_necromancer_staff','palm_r')]),
 deathknight=('voidelf_shadowknight','darkelf_shadowknight','elf',[('weapon_voidelf_shadowknight_sword','palm_r'),('weapon_voidelf_shadowknight_shield','lower_arm_attach_l')]),
 arachnis=('voidelf_arachnis','darkelf_arachnis','elf',[]),
 fire=('voidgarg_fire','gargoyle_fire','fire',[]),frost=('voidgarg_ice','gargoyle_ice','frost',[]),stone=('voidgarg_stone','gargoyle_stone','stone',[]),
 assassin=('voidsh_assassin','shadow_assassin','shadow',[('weapon_voidsh_assassin_dagger','palm_r'),('weapon_voidsh_assassin_dagger','palm_l')]),
 nightmare=('voidsh_nightmare','shadow_nightmare','shadow',[]),ravage=('voidsh_ravage','shadow_ravage','shadow',[]),titan=('voidelf_titan','darkelf_titan','elf',[]))
def unit(n): a,o,rc_,w=R[n]; g=race(rc_); w=[x for x in w if os.path.exists(f'{PD}/{a}/{x[0]}.drs')]; return U2(f'{PD}/{a}','figure_'+a,w,g),o
def an(o,c): return Anim(rd(f'{PU}figure_{o}_{c}.ska'))
def fit(u,A,t,w,h,az,el,k=1.06):
    W=world(u.sk,A,t); V=np.concatenate([skinned(q['V'],q['w'],q['b'],u.sk,W) for q in u.fig]+[q['V']@W[b][:3,:3]+W[b][3,:3] for q,b in u.att]); c=(V.min(0)+V.max(0))/2; cv=Canvas(8,8,az=az,el=el,dist=30,target=tuple(c),fov=10,ss=1); d=V-c; hh=max(np.abs(d@cv.u).max(),np.abs(d@cv.r).max()*h/w)*k; return dict(az=az,el=el,dist=30,target=tuple(c),fov=2*math.degrees(math.atan(hh/30)))
if __name__=='__main__':
    L=[]
    for n in sys.argv[2:]:
        n,*cl=n.split(':'); u,o=unit(n); cl=(cl or ['idle'])[0]; c,*t=cl.split('@'); A=an(o,c); t=float(t[0]) if t else .1
        print(n,'tris',sum(len(k['F']) for k in u.fig),'weapons',sum(len(k['F']) for k,_ in u.att)//max(1,1))
        for az in(28,205): L.append(scene(520,620,[(u,A,t,(0,0,0),0)],bloom=.8,**fit(u,A,t,520,620,az,14)))
    k=min(6,len(L)); W=Image.new('RGB',(520*k,620*((len(L)+k-1)//k))); [W.paste(q,(520*(i%k),620*(i//k))) for i,q in enumerate(L)]; W.save(sys.argv[1],quality=90)
