"""Icons of all buildings and upgrades of the three factions, rendered from the installed models.
Background: teal = raw materials, gold = upgrade, other colours = race. Upgrades that only add parts: the main building is dimmed, the new part is bright.
icon13.py realm|clan|pact   (models under SF2_BLD/base/gfx/buildings, original icons under SF2_ICO/<faction>)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import icon12; from icon12 import *; from PIL import ImageOps
R=icon12.R; SRC=os.environ.get('SF2_BLD','/tmp/w/b13'); D=icon12.D=OUT+'/icons13'; os.makedirs(D,exist_ok=True); TX={}
BG.update(teal=((4,20),(30,150),(34,150)),gold=((60,205),(40,150),(10,50)),blue=((8,24),(20,84),(70,215)),green=((8,30),(34,150),(12,50)),orange=((60,205),(18,84),(6,16)),purple=((18,90),(6,14),(34,150)))
def tex_(p,dim):
    if (p,dim) not in TX:
        if '/pact/' in p and not dim: a,g=pvb.tx(os.path.basename(p)[:-4]); TX[p,dim]=(a,g); return TX[p,dim]
        a=np.array(Image.open(p).convert('RGB')); f=a.astype(int); mx,mn=f.max(2),f.min(2); g=(mx>225)&(mx-mn>95)&~((f[...,0]>200)&(f[...,1]>140)&(f[...,2]<110))
        if dim: l=f.mean(2,keepdims=True); a=((f*.45+l*.55)*.42).astype('u1'); g[:]=False
        TX[p,dim]=(np.ascontiguousarray(np.dstack([a,g*255]).astype('u1')),np.ascontiguousarray(np.dstack([np.where(g[...,None],a,0),np.full(g.shape,255)]).astype('u1')))
    return TX[p,dim]
def load13(fac,n):
    d=f'{SRC}/base/gfx/buildings/{fac}'; low={x.lower():x for x in os.listdir(d)}
    if fac=='pact': q=pvb.load(n)
    else:
        f=f'{d}/building_{fac}_{n}.drs'; q=[(k['V'],k['N'],k) for k in pvb.load_static(f)]
    out=[]
    for V,N,m in q:
        t=m['tex'][0][1].lower()+'.dds'; p=f'{d}/{low[t]}' if t in low else f'{pvb.PB}/{m["tex"][0][1]}.dds'; out.append((V,N,m,p.replace('/pactb/','/pact/../pactb/') if fac=='pact' else p))
    return out
def go(fac,name,main,new='',bg='blue',az=35,el=22,zoom=1.,k=1.55):
    A=[q for n in main.split('+') if n for q in load13(fac,n)]; B=[q for n in new.split('+') if n for q in load13(fac,n)]
    def draw(c,g):
        for L,dim in((A,bool(B)),(B,False)):
            for V,N,m,p in L: t=tex_(p,dim); c.mesh(V,N,m['UV'],m['F'],t[0]); g.mesh(V,N,m['UV'],m['F'],t[1])
    P=np.concatenate([q[0] for q in (B or A)]); a,e=np.radians(az),np.radians(el); probe=Canvas(100,100,az=az,el=el,dist=60,target=(0,0,0),fov=20)
    M=[Canvas(100,100,az=az,el=el,dist=60,target=(0,0,0),fov=20)]; right=np.array([np.cos(a),0,np.sin(a)]); fw=np.array([-np.sin(a)*np.cos(e),0,np.cos(a)*np.cos(e)])
    # screen axes measured by projecting unit steps
    def ext(tg,fov):
        c=Canvas(200,200,az=az,el=el,dist=60,target=tuple(tg),fov=fov,bg=(0,0,0)); c.shadow=lambda *a:None
        for V,N,m,p in (B or A): c.mesh(V,N,m['UV'],m['F'],tex_(p,False)[0])
        y,x=np.nonzero(c.z>0); h=c.z.shape[0]; return x.min()/h-.5,x.max()/h-.5,y.min()/h-.5,y.max()/h-.5
    tg=(P.min(0)+P.max(0))/2; x0,x1,y0,y1=ext(tg,24.); w=2*60*math.tan(math.radians(12)); r=max(x1-x0,y1-y0)*w*(k if B else 1.06)/zoom
    c1=ext(tg+np.array([1,0,0]),24.); c2=ext(tg+np.array([0,0,1]),24.); J=np.array([[(c1[0]+c1[1]-x0-x1)/2,(c2[0]+c2[1]-x0-x1)/2]]); off=(x0+x1)/2; s=J[0]; q=-off*s/(s@s); tg=tg+np.array([q[0],0,q[1]]); c3=ext(tg,24.); tg=tg+np.array([0,-(c3[2]+c3[3])/2*w/math.cos(e),0])
    if B: tg=tg+np.array([0,.0,0])
    o=dict(pact='pakt').get(fac,fac); n=f'icon_building_{o}_{name}'; org=f'{EI}/pact_icons/{n}.tga' if fac=='pact' else f'{SRC}/base/gfx/ui/icon/buildings/{fac}/{n}.tga'
    R.append(compose(n,org,*two(draw,dict(az=az,el=el,dist=60,target=tuple(tg),fov=2*math.degrees(math.atan(r/120)))),bg))
H,T='headquarter_main','tower_main'
def realm():
    f=lambda *a,**k:go('realm',*a,**k); hu=T; q='headquarter_upgrade_'; t='tower_upgrade_'
    f('headquarter_up',H,el=30); f('headquarter_human_upgrade_up',H,q+'human',bg='gold'); f('headquarter_elven_upgrade_up',H,q+'elves',bg='gold'); f('headquarter_dwarven_upgrade_up',H,q+'dwarves',bg='gold'); f('tower_up',T); f('tower_human_upgrade_up',T,t+'human',bg='gold',k=1.1); f('tower_elven_upgrade_up',T,t+'elves',bg='gold',k=1.1); f('tower_dwarf_upgrade_up',T,t+'dwarves',bg='gold',k=1.3)
    f('stone_mason_up','stonemason_main+stonemason_addon',bg='teal'); f('smeltery_up','smeltery_main+smeltery_addon+smeltery_addon2',bg='teal'); f('alchemist_up','alchemist_main',bg='teal'); f('farm_up','human_farm_main',bg='green'); f('cattle_farm_up','human_farm_upgrade',bg='gold'); f('blacksmith_up','blacksmith_main'); f('workshop_upgrade_up','blacksmith_main','blacksmith_upgrade_main+blacksmith_upgrade_addon',bg='gold')
    f('human_castle_up','castle_main'); f('order_stronghold__up','human_order_stronghold_main'); f('citadel_of_wisdom_upgrade_up','human_order_stronghold_upgrade',bg='gold'); f('hall_of_heroes_up','hall_of_heroes_main'); f('elven_fortress_up','elvenfortress_main',bg='green'); f('elen_shrine_up','elf_elen_shrine_main',bg='green'); f('eldar_grove_upgrade_up','elf_elen_shrine_main','elf_elen_shrine_upgrade',bg='gold',k=1.06)
    f('worrior_guild_up','warrior_guild_main',bg='orange'); f('dwarfen_forge_up','dwarven_forge_main',bg='orange'); f('master_armory_upgrade_up','dwarven_forge_upgrade_main+dwarven_forge_upgrade_addon',bg='gold')
def clan():
    f=lambda *a,**k:go('clan',*a,**k); q='headquarter_upgrade_'; t='tower_upgrade_'
    f('headquarter_up',H,bg='green'); f('headquarter_orc_upgrade',H,q+'orc',bg='gold'); f('headquarter_troll_upgrade_up',H,q+'troll',bg='gold'); f('headquarter_babarian_upgrade',H,q+'barbarian',bg='gold',k=1.1); f('tower_up',T,bg='green'); f('tower_orc_upgrade_up',T,t+'orc',bg='gold',k=2.6); f('tower_troll_upgrade_up',T,t+'troll',bg='gold',k=1.1); f('tower_babarian_upgrade_up',T,t+'barbarian',bg='gold',k=1.1)
    f('stonemason_up','stonemason_main',bg='teal'); f('smeltery_up','smeltery_main',bg='teal'); f('alchemist_up','alchemist_main',bg='teal'); f('farm_up','farm_main',bg='green'); f('pig_farm_upgrade_up','farm_upgrade_main',bg='gold'); f('bowyer_up','bowyer_main',bg='green'); f('armory_upgrade_up','bowyer_upgrade_main',bg='gold'); f('field_camp_up','field_camp_main',bg='green'); f('arena_up','arena_main',bg='green'); f('temple_of_zarach_upgrade_up','arena_upgrade',bg='gold')
    f('fightingpit_up','fighting_pit_main',bg='orange'); f('shrine_of_wrath_up','shrine_of_wrath_main',bg='orange'); f('shrine_of_blood_upgrade_up','shrine_of_wrath_upgrade_main',bg='gold'); f('troll_lair_up','troll_lair_main',bg='blue'); f('mace_carver_up','mace_carver_main',bg='blue'); f('siege_workshop_upgrade_up','mace_carver_upgrade',bg='gold'); f('hall_of_heroes_up','hall_of_heroes_main',bg='green')
def pact():
    f=lambda *a,**k:go('pact',*a,**k); q='headquarter_upgrade_'; t='tower_upgrade_'; p='purple'
    f('headquarter_up',H,bg=p); f('headquarter_darkelf_upgrade_up',H,q+'darkelves',bg='gold',k=1.1); f('headquarter_gargoyl_upgrade_up',H,q+'gargoyles',bg='gold',k=1.06,az=60); f('headquarter_shadow_upgrade_up',H,q+'shadows',bg='gold',k=1.9); f('tower_up',T,bg=p); f('tower_darkelf_upgrade_up',T,t+'darkelves',bg='gold',k=1.5); f('tower_gargoyl_upgrade_up',T,t+'gargoyles',bg='gold',k=1.3); f('tower_shadow_upgrade_up',T,t+'shadows',bg='gold',k=1.9)
    f('stonemason_up','stonemason_main+stonemason_addon',bg='teal'); f('smeltery_up',"smeltery_main+smeltery_main_addon",bg='teal',az=20); f('alchemist_up','alchemist_main+alchemist_addon',bg='teal'); f('farm_up','beetle_breeder_main+beetle_breeder_addon',bg=p,az=20,el=28); f('beetle_breeder_upgrade_up','beetle_breeder_main','beetle_breeder_upgrade',bg='gold',az=20,k=1.2); f('hall_of_heroes_up','hall_of_heroes_main',bg=p,az=26); f('dark_fortress_up','dark_fortress_main',bg=p,az=25); f('training_grounds_up','training_grounds_main',bg=p); f('academy_upgrade_up','training_grounds_main','training_grounds_upgrade',bg='gold',k=1.1)
    f('onyx_temple_up','onyx_temple_main',bg='orange',az=55); f('silver_dome_upgrade_up','onyx_temple_main','onyx_temple_upgrade',bg='gold',az=55,k=1.15); f('bloodfire_up','bloodfire_main',bg='orange',az=25,el=26); f('magma_forge_upgrade_up','bloodfire_main','bloodfire_upgrade_main+bloodfire_upgrade_addon_1',bg='gold',az=25,k=1.1); f('tower_of_faces_up','tower_of_faces_main',bg='blue',az=30,el=12); f('shadow_crystal_up','shadow_crystal_main',bg='blue',az=30,el=14); f('spire_of_negation_up','spire_of_negation_main+spire_of_negation_addon',bg='blue',az=-20,el=18); f('shadow_cathedral_upgrade_up','spire_of_negation_main','spire_of_negation_upgrade_main+spire_of_negation_upgrade_addon',bg='gold',az=-20,el=16,k=1.2)
if __name__=='__main__':
    globals()[sys.argv[1]](); n=9; W=Image.new('RGB',(n*155,155*((len(R)+n-1)//n)),(50,50,50)); [W.paste(q.resize((150,150),0),(155*(i%n),155*(i//n))) for i,q in enumerate(R)]; W.save(f'ic13_{sys.argv[1]}.png'); print(len(R))
