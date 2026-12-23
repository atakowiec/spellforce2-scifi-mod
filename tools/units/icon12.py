"""Icons of the Void Cult: units (race colour in the background like the originals), worker drone with its goods, buildings and upgrades"""
import sys; from pv import *; import pvb; from PIL import ImageFilter,ImageEnhance
D=OUT+'/icons12'; os.makedirs(D,exist_ok=True); S=600; EI=os.path.join(HERE,'..','..','extracted'); team=(.05,.16,.80)
BG=dict(elf=((18,90),(6,14),(34,150)),garg=((60,190),(8,24),(10,20)),shadow=((8,18),(18,80),(60,200)),gold=((60,190),(44,140),(12,50)),green=((8,24),(26,96),(24,70)))
def compose(name,orig,rgb,al,bg):
    y,x=np.mgrid[0:S,0:S]/S; g=np.exp(-(((x-.40)/.36)**2+((y-.42)/.46)**2)); im=Image.fromarray(np.dstack([a+g*(b-a) for a,b in BG[bg]]).clip(0,255).astype('u1')); im.paste((6,4,10),(0,0),al.filter(ImageFilter.MaxFilter(13))); im.paste(ImageEnhance.Brightness(rgb).enhance(1.12),(0,0),al)
    s=im.resize((50,50),Image.LANCZOS); s=ImageEnhance.Contrast(s).enhance(1.12).filter(ImageFilter.UnsharpMask(.7,70,0)); o=rd(orig); oi=np.array(Image.open(orig).convert('RGBA')); assert oi.shape==(50,50,4); px=np.dstack([np.array(s)[...,::-1],oi[...,3]])[::-1]; b=o[:18]+px.astype('u1').tobytes()+o[18+10000:]; assert len(b)==len(o); open(f'{D}/{name}.tga','wb').write(b); return Image.open(f'{D}/{name}.tga').convert('RGB')
def two(draw,k):
    c=Canvas(S,S,bg=(0,0,0),**k); c.shadow=lambda *a:None; g=Canvas(S,S,**{**k,'bg':(0,0,0)}); g.shadow=lambda *a:None; draw(c,g); al=Image.fromarray(((c.z>0)*255).astype('u1')).resize((S,S),Image.BOX); a=np.asarray(c.img()).astype(float); q=g.img(); b=sum(np.asarray(q.filter(ImageFilter.GaussianBlur(r))).astype(float)*.35 for r in(3,10)); return Image.fromarray(np.clip(255-(255-a)*(255-b.clip(0,255))/255,0,255).astype('u1')),al
def ud(u,an,t):
    return lambda c,g:u.draw(c,g,an,t)
R=[]
def unit_icon(n,name,bg,head,sz,az=28,el=8,clip='idle',t=.1,dy=-.12,dx=0):
    """head: bone the picture is centred on; sz: height of the picture in metres"""
    u,o=unit(n); A=an(o,clip); W=world(u.sk,A,t); h=W[u.sk.idx[head]][3,:3]; R.append(compose(f'icon_unit_pact_{name}_up',f'{EI}/pact_misc/icon_unit_pact_{name}_up.tga',*two(ud(u,A,t),dict(az=az,el=el,dist=30,target=(h[0]+dx,h[1]+dy*sz,h[2]),fov=2*math.degrees(math.atan(sz/60)))),bg))
def bld(name,parts_,az=35,el=24,fov=11.,ty=3.,bg='elf'):
    it=[q for n in parts_.split('+') for q in pvb.load(n)]
    def f(c,g):
        for V,N,m in it: t=pvb.tx(m['tex'][0][1]); c.mesh(V,N,m['UV'],m['F'],t[0]); g.mesh(V,N,m['UV'],m['F'],t[1])
    R.append(compose(f'icon_building_pakt_{name}_up',f'{EI}/pact_icons/icon_building_pakt_{name}_up.tga',*two(f,dict(az=az,el=el,dist=60,target=(0,ty,0),fov=fov)),bg))
def units():
    for a in(('shadowblade','shadowblade','elf','head',1.05),('sorceress','sorceress','elf','head',1.35),('necromancer','necromancer','green','head',1.25),('deathknight','shadowknight','elf','spine_5' if 0 else None,2.6),('arachnis','arachnis','elf',None,4.4),('fire','gargoyle_fire','garg','head',1.7),('frost','gargoyle_ice','garg','head',1.7),('stone','gargoyle_stone','garg','head',1.7),('assassin','shadow_assasin','shadow','head',1.15),('nightmare','shadow_nightmare','shadow','head',1.8),('ravage','shadow_ravage','shadow','head',2.3),('titan','titan','gold','head',4.6)):
        n,name,bg,h,sz=a
        if h is None: u,_=unit(n); c=[b for b in u.sk.name if 'head' in b.lower()]; print(n,'head bones',c); h=c[0]
        unit_icon(n,name,bg,h,sz)
def drone_():
    P=PD+'/voidelf_slave'; g=race('elf'); A=lambda n:Anim(rd(f'{P}/figure_voidelf_slave_{n}.ska'))
    for n,w,a in(('',('weapon_voidelf_slave_hammer','palm_r'),'idle'),('_stone',('good_human_worker_stone','palm_l'),'idleshoulder'),('_iron',('good_human_worker_iron','palm_l'),'idleshoulder'),('_lenya',('good_human_worker_lenya','palm_l'),'idleshoulder')):
        u=U2(P,'figure_voidelf_slave',[w],g); R.append(compose(f'icon_unit_pact_worker{n}_up',f'{EI}/pact_misc/icon_unit_pact_worker{n}_up.tga',*two(ud(u,A(a),.06),dict(az=24,el=14,dist=40,target=(0,1.52 if n else 1.45,0),fov=2.9)),'elf'))
def buildings():
    H='headquarter_main'; T='tower_main'
    for a in(('headquarter',H,35,24,11.5,4),('headquarter_darkelf_upgrade',H+'+headquarter_upgrade_darkelves',10,16,11.5,3.4),('headquarter_gargoyl_upgrade',H+'+headquarter_upgrade_gargoyles',60,18,11.5,3.4,'garg'),('headquarter_shadow_upgrade',H+'+headquarter_upgrade_shadows',35,16,12.5,4.8,'shadow'),('tower',T,35,16,8,3.4),('tower_darkelf_upgrade',T+'+tower_upgrade_darkelves',35,14,6.4,3.0),('tower_gargoyl_upgrade',T+'+tower_upgrade_gargoyles',35,16,7.4,3.2,'garg'),('tower_shadow_upgrade',T+'+tower_upgrade_shadows',35,12,5.6,5.6,'shadow'),
      ('stonemason','stonemason_main+stonemason_addon',35,26,8.6,2.2),('smeltery','smeltery_main',20,24,8.6,2.2),('alchemist','alchemist_main+alchemist_addon',35,22,7.8,2.7,'green'),('farm','beetle_breeder_main+beetle_breeder_addon',20,28,6.6,1.4),('beetle_breeder_upgrade','beetle_breeder_main+beetle_breeder_upgrade',20,20,7,2.8),('hall_of_heroes','hall_of_heroes_main',26,20,9.6,3.2),('dark_fortress','dark_fortress_main',25,20,10.4,3.1),('training_grounds','training_grounds_main',35,24,7,1.6),('academy_upgrade','training_grounds_main+training_grounds_upgrade',35,18,7.4,3.2),
      ('onyx_temple','onyx_temple_main',55,20,8,2.4,'garg'),('silver_dome_upgrade','onyx_temple_main+onyx_temple_upgrade',55,20,8,3,'garg'),('bloodfire','bloodfire_main',25,26,12,2,'garg'),('magma_forge_upgrade','bloodfire_main+bloodfire_upgrade_main+bloodfire_upgrade_addon_1',25,18,8,4.2,'garg'),('tower_of_faces','tower_of_faces_main+tower_of_faces_decoration',30,12,8.6,4,'shadow'),('shadow_crystal','shadow_crystal_main',30,14,8,3.6,'shadow'),('spire_of_negation','spire_of_negation_main+spire_of_negation_addon',-20,18,9,3.4,'shadow'),('shadow_cathedral_upgrade','spire_of_negation_upgrade_main+spire_of_negation_upgrade_addon',30,12,6,5.2,'shadow')): bld(*a)
if __name__=='__main__':
    k=sys.argv[1:] or ['units','drone_','buildings']; [globals()[x]() for x in k]; n=13; W=Image.new('RGB',(n*105,105*((len(R)+n-1)//n)),(50,50,50)); [W.paste(q.resize((100,100),0),(105*(i%n),105*(i//n))) for i,q in enumerate(R)]; W.save(f'ic_{k[0]}.png')
