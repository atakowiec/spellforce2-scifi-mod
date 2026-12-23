import sys, os, math, json, struct, numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import sf2kit as k
IDX=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'index.json')))
S=1.9
def g(x,y): return (x*S,-y*S)                       # kit (x, y-front) -> game (x, z)
def tf(V,R=np.eye(3),t=(0,0,0)):
    V=V.copy(); V[:,:3]=V[:,:3]@np.array(R).T+np.array(t); V[:,3:6]=V[:,3:6]@np.array(R).T; return V
def rotx(a): c,s=math.cos(a),math.sin(a); return [[1,0,0],[0,c,-s],[0,s,c]]
def crystal(p,cx,cy,cz,r,h,tex='glow'):
    for q in range(4):
        a0=q*math.pi/2; a1=a0+math.pi/2; E=lambda a:(cx+r*math.cos(a),cy,cz+r*math.sin(a)); x0,y0,x1,y1=k.Q[tex]
        for apex,up in (((cx,cy+h,cz),1),((cx,cy-h*0.4,cz),-1)):
            p.tri(E(a0),E(a1),apex,(x0,y1),(x1,y1),((x0+x1)/2,y0),np.array([math.cos(a0+math.pi/4),0.5*up,math.sin(a0+math.pi/4)]))
def stack(p,x,y,h,r=0.35):   # smokestack with glowing top
    cx,cz=g(x,y); p.frustum(cx,cz,10,0,r*1.25,h*0.9,r,'dark'); p.frustum(cx,cz,10,h*0.9,r,h,r,'glow'); p.frustum(cx,cz,10,h,r,h+0.15,r*1.05,'dark')
    p.disc(cx,cz,10,h+0.15,0,r*1.05,'dark')
def mast(p,x,y,h):
    cx,cz=g(x,y); p.frustum(cx,cz,6,0,0.3,h,0.08,'metal'); 
    for f in (0.45,0.7,0.9): p.ring(cx,cz,16,h*f,h*f+0.06,0.25,0.33,'glow')
    crystal(p,cx,h+0.15,cz,0.12,0.35)
def obelisk(p,x,y,h,base=1.0):
    cx,cz=g(x,y); p.frustum(cx,cz,8,0,base*1.6,0.35,base*1.4,'dark'); p.disc(cx,cz,8,0.35,0,base*1.4,'dark')
    p.frustum(cx,cz,4,0.35,base*0.45,h,base*0.08,'glass',rot=0)
    for f,r in ((0.3,1.2),(0.55,1.0),(0.8,0.75)): p.ring(cx,cz,24,h*f,h*f+0.07,base*r-0.08,base*r,'glow')
    crystal(p,cx,h+0.2,cz,0.18*base,0.6*base)
def spire(p,x,y,h,r=0.45):
    cx,cz=g(x,y); p.frustum(cx,cz,6,0,r,h*0.75,r*0.55,'metal',alt=['metal','glass']); p.frustum(cx,cz,6,h*0.75,r*0.55,h,0.03,'glass')
    p.ring(cx,cz,16,h*0.5,h*0.5+0.06,r*0.7,r*0.95,'glow'); crystal(p,cx,h*0.78,cz,r*0.5,r*1.2)
def wall(p,a,b,h=0.9):
    (x0,z0),(x1,z1)=g(*a),g(*b); p.beam((x0,h/2,z0),(x1,h/2,z1),0.0001,'dark') if False else None
    d=np.array([x1-x0,0,z1-z0]); L=np.linalg.norm(d); d/=L; n=np.array([-d[2],0,d[0]])*0.18
    A=np.array([x0,0,z0]); B=np.array([x1,0,z1])
    for sg in (1,-1):
        o=n*sg; p.quad(A+o,B+o,B+o+[0,h,0],A+o+[0,h,0],'dark',o)
    p.quad(A+n+[0,h,0],B+n+[0,h,0],B-n+[0,h,0],A-n+[0,h,0],'glow',np.array([0,1,0]))
def dish(x,y,z,r=0.9):
    p=k.Proc(); p.frustum(0,0,16,0,0.12,0.35,r,'metal'); p.frustum(0,0,16,0,0.12,0.35,r,'dark',inward=True); p.beam((0,0,0),(0,0.9,0),0.05,'metal'); p.box((0,0.95,0),0.07,0.07,0.07,'glow')
    V,F=p.arrays(); V=tf(V,rotx(-0.7)); cx,cz=g(x,y); V=tf(V,t=(cx,z*S,cz)); return V,F
def pad_bushes(x,y,n=3,tag='C'):
    out=[['roofmodule_base',x,y,0.05,0,1.0,'S']]
    for i in range(n):
        for j in range(n): out.append(['bush',x-0.45+i*0.9/(n-1),y-0.45+j*0.9/(n-1),0.15,(i*37+j*61)%360,1.5,tag])
    return out
D={}  # name -> dict(main/upg layouts)
# ---- Stonemason: mining station ----
def stonemason():
    L=[['drill_structure',0,0.1,0,0,1.0,'R'],['terrain_mining',-1.25,0.9,0,0,0.75,'S'],['spacetruck',1.3,1.15,0,-35,1.0,'R'],
       ['cargo_B_stacked',-1.3,-0.9,0,10,1.0,'R'],['cargodepot_B',1.2,-1.0,0,0,1.0,'S'],['rocks_A',0.0,1.5,0,40,0.8,'S'],['lights',-0.2,-1.4,0,0,1.0,'S']]
    return [k.kit(L,tag='stonemason')]
# ---- Smeltery: silver refinery ----
def smeltery():
    L=[['basemodule_D',-0.55,0.35,0,0,1.0,'R'],['structure_tall',0.95,-0.6,0,0,1.0,'S'],['roofmodule_cargo_B',0.95,-0.6,2.0,0,1.0,'R'],
       ['cargo_A_stacked',1.05,0.95,0,-15,0.9,'S'],['containers_C',-0.6,-1.15,0,90,1.0,'R']]
    p=k.Proc(); stack(p,-1.35,-0.6,6.2,0.38); stack(p,-0.65,-0.95,5.0,0.3)
    return [k.kit(L,tag='smeltery'),p.arrays()]
# ---- Alchemist: research lab ----
def alchemist():
    L=[['basemodule_E',0,0.2,0,0,1.0,'V'],['basemodule_B',0,-1.2,0,180,0.9,'V'],['roofmodule_solarpanels',0,-1.2,0.9,0,0.9,'S'],['containers_A',1.1,0.9,0,0,0.9,'V']]
    p=k.Proc(); mast(p,-1.15,0.55,5.6); mast(p,1.15,-0.4,4.2)
    return [k.kit(L,tag='alchemist'),p.arrays()]
# ---- Warrior Guild: barracks ----
def warrior():
    L=[['basemodule_A',0,0,0,0,1.0,'S'],['basemodule_garage',-2.05,-0.4,0,90,1.0,'S'],['basemodule_garage',2.05,-0.4,0,-90,1.0,'S'],
       ['roofmodule_cargo_A',0,0,1.0,0,1.0,'S'],['landingpad_large',1.6,1.75,0,0,0.85,'S'],['lander_B',1.6,1.75,0.12,20,0.8,'S'],
       ['cargo_B_stacked',-1.8,1.55,0,0,0.9,'S'],['lights',-0.6,1.6,0,0,1.0,'S'],['lights',0.6,-1.7,0,0,1.0,'S'],['spacetruck',-0.2,-1.9,0,90,1.0,'S']]
    return [k.kit(L,tag='warrior')]
# ---- Blacksmith / Workshop ----
BL=[['basemodule_garage',0,0,0,0,1.0,'S'],['structure_low',1.35,-0.2,0,0,1.0,'S'],['spacetruck_large',-1.35,0.6,0,-80,0.9,'S'],['containers_B',1.3,1.0,0,0,0.9,'R'],['roofmodule_cargo_C',0,0,1.0,0,1.0,'R']]
def blacksmith(): return [k.kit(BL,tag='blacksmith')]
def workshop():
    L=BL+[['landingpad_small',0.1,1.6,0,0,1.0,'S'],['lander_A',0.1,1.6,0.08,0,0.75,'R'],['structure_tall',-1.3,-1.1,0,0,0.9,'S'],['roofmodule_cargo_A',-1.3,-1.1,1.8,0,0.9,'R']]
    return [k.kit(L,tag='workshop')]
# ---- Dwarven Forge / Master Armory ----
FL=[['basemodule_C',0,0,0,0,1.0,'R'],['cargodepot_A',1.35,0.3,0,-90,1.0,'R'],['cargo_A_stacked',-1.2,0.9,0,0,0.9,'S']]
def forge():
    p=k.Proc(); stack(p,-1.15,-0.6,5.4,0.4); stack(p,-0.5,-1.15,4.4,0.32); stack(p,0.4,-1.2,3.6,0.28)
    return [k.kit(FL,tag='forge'),p.arrays()]
def armory():
    p=k.Proc(); stack(p,-1.15,-0.6,5.4,0.4); stack(p,-0.5,-1.15,4.4,0.32); stack(p,0.4,-1.2,3.6,0.28)
    L=FL+[['containers_D',1.3,-1.1,0,0,0.9,'R'],['spacetruck_trailer',0.3,1.45,0,90,0.9,'S'],['roofmodule_cargo_B',0,0,1.0,0,1.0,'R'],['lights',1.6,1.3,0,0,1.0,'S']]
    return [k.kit(L,tag='armory'),p.arrays()]
# ---- Elen Shrine / Eldar Grove ----
def shrine():
    p=k.Proc(); obelisk(p,0,0,5.4,1.0)
    L=[]
    for (x,y) in ((-1.1,0.9),(1.1,0.9),(-1.1,-0.9),(1.1,-0.9)): L+= [['bush',x,y,0,(x*50+y*30)%360,2.4,'C']]
    return [k.kit(L,tag='shrine'),p.arrays()]
def grove():
    p=k.Proc(); obelisk(p,0,0,5.4,1.0)
    L=[['basemodule_E',-1.45,-0.9,0,90,0.8,'G']]+pad_bushes(1.35,0.85)+pad_bushes(-1.35,0.95)+pad_bushes(1.35,-0.95)
    return [k.kit(L,tag='grove'),p.arrays()]
# ---- Elven Fortress ----
def efort():
    p=k.Proc(); spire(p,0,-0.85,7.4,0.55); spire(p,-1.05,0.55,5.6,0.42); spire(p,1.05,0.55,5.6,0.42)
    L=[['basemodule_E',0,0.25,0,0,0.95,'G'],['bush',-0.9,-0.9,0,0,2.0,'C'],['bush',0.9,-0.9,0,90,2.0,'C']]
    return [k.kit(L,tag='efort'),p.arrays()]
# ---- Order Stronghold / Citadel ----
OL=[['basemodule_A',-1.3,0.75,0,0,0.85,'B'],['basemodule_B',1.3,0.75,0,0,0.85,'B'],['landingpad_small',0,1.45,0,0,0.85,'S'],['structure_low',-1.35,-0.9,0,0,0.9,'B'],['structure_low',1.35,-0.9,0,0,0.9,'B']]
def ctower(p):
    cx,cz=g(0,-0.35); R=math.pi/8
    p.frustum(cx,cz,8,0,1.55,0.5,1.4,'dark',rot=R); p.disc(cx,cz,8,0.5,1.0,1.4,'dark',rot=R)
    p.frustum(cx,cz,8,0.5,1.0,6.4,0.78,'metal',rot=R,alt=['metal','glass'])
    for y in (2.2,3.9,5.5): p.frustum(cx,cz,8,y,1.0,y+0.12,1.0,'glow',rot=R)
    p.frustum(cx,cz,8,6.4,0.78,6.8,1.25,'dark',rot=R); p.frustum(cx,cz,8,6.8,1.25,7.3,1.25,'glass',rot=R); p.frustum(cx,cz,8,7.3,1.25,7.45,1.3,'metal',rot=R)
    p.disc(cx,cz,8,7.45,0,1.3,'dark',rot=R); p.beam((cx,7.45,cz),(cx,9.2,cz),0.09,'metal'); p.box((cx,9.25,cz),0.1,0.1,0.1,'glow')
def stronghold():
    p=k.Proc(); ctower(p); return [k.kit(OL,tag='stronghold'),p.arrays()]
def citadel():
    L=OL+[['windturbine_low',1.7,-1.75,0,0,1.0,'B']]
    p=k.Proc(); ctower(p); mast(p,-1.6,-1.6,5.6)
    return [k.kit(L,tag='citadel'),p.arrays(),dish(1.3,0.75,0.95,0.8)]
# ---- Hero Hall ----
def herohall():
    L=[['basemodule_D',0,-0.3,0,0,1.05,'Y'],['basemodule_B',-1.45,-0.3,0,90,0.9,'Y'],['basemodule_B',1.45,-0.3,0,-90,0.9,'Y'],['roofmodule_solarpanels',-1.45,-0.3,0.9,0,0.9,'S']]
    p=k.Proc(); cx,cz=g(0,1.35); p.frustum(cx,cz,8,0,0.75,0.45,0.65,'dark'); p.disc(cx,cz,8,0.45,0,0.65,'metal'); p.frustum(cx,cz,16,0.45,0.66,0.52,0.66,'glow')
    crystal(p,cx,2.0,cz,0.42,2.2); p.ring(cx,cz,24,1.6,1.68,0.62,0.7,'glow'); p.ring(cx,cz,24,2.8,2.86,0.5,0.56,'glow')
    return [k.kit(L,tag='herohall'),p.arrays()]
# ---- Castle: fortress ----
def castle():
    C=[(-1.9,-1.9),(1.9,-1.9),(1.9,1.9),(-1.9,1.9)]
    L=[['basemodule_C',0,0,0,0,1.1,'B'],['basemodule_E',0,0,1.1,0,1.1,'B'],['basemodule_A',0,-1.3,0,0,0.9,'B']]
    for (x,y) in C: L+=[['structure_tall',x,y,0,0,0.85,'S'],['landingpad_small',x,y,1.75,0,0.75,'B']]
    p=k.Proc()
    for a,b in zip(C,C[1:]+C[:1]): wall(p,a,b,1.1)
    for (x,y) in C:
        cx,cz=g(x,y); p.box((cx,4.05,cz),0.35,0.3,0.35,'dark'); p.beam((cx,4.1,cz),(cx*1.25,4.2,cz*1.25),0.14,'metal'); p.box((cx*1.27,4.2,cz*1.27),0.08,0.08,0.08,'glow')
    return [k.kit(L,tag='castle'),p.arrays()]
# name -> (builder, container for fit/footprint, output file, frame, decal, elf?)
B={
 'stonemason':(stonemason,'stonemason_main','stonemason_main','stonemason_frame','stonemason_decal',0),
 'smeltery':(smeltery,'smeltery_main','smeltery_main','smeltery_frame','smeltery_decal',0),
 'alchemist':(alchemist,'alchemist_main','alchemist_main','alchemist_frame','alchemist_decal',0),
 'warrior':(warrior,'warrior_guild_main','warrior_guild_main','warrior_guild_frame','warrior_guild_decal',0),
 'blacksmith':(blacksmith,'blacksmith_main','blacksmith_main','blacksmith_frame','blacksmith_decal',0),
 'workshop':(workshop,'blacksmith_main','blacksmith_upgrade_main',None,'blacksmith_upgrade_decal',0),
 'forge':(forge,'dwarven_forge_main','dwarven_forge_main','dwarven_forge_frame','dwarven_forge_decal',0),
 'armory':(armory,'dwarven_forge_main','dwarven_forge_upgrade_main',None,None,0),
 'shrine':(shrine,'elf_elen_shrine_main','elf_elen_shrine_main','elen_shrine_frame','elf_elen_shrine_decal',1),
 'grove':(grove,'elf_elen_shrine_upgrade','elf_elen_shrine_upgrade',None,None,1),
 'efort':(efort,'elvenfortress_main','elvenfortress_main','elvenfortress_frame','elvenfortress_decal',1),
 'stronghold':(stronghold,'human_order_stronghold_main','human_order_stronghold_main','order_stronghold_frame','human_order_stronghold_decal',0),
 'citadel':(citadel,'human_order_stronghold_main','human_order_stronghold_upgrade',None,None,0),
 'herohall':(herohall,'hall_of_heroes_main','hall_of_heroes_main','hall_of_heroes_frame','hall_of_heroes_decal',0),
 'castle':(castle,'castle_main','castle_main','castle_frame','castle_decal',0),
}
def fit(V,bb,hmax):
    x0,y0,z0,x1,y1,z1=bb; mn=V[:,:3].min(0); mx=V[:,:3].max(0); w=mx-mn
    s=min((x1-x0)/w[0],(z1-z0)/w[2])*0.95
    if w[1]*s>hmax: s=hmax/w[1]
    V=V.copy(); c=(mn+mx)/2
    V[:,0]=(V[:,0]-c[0])*s+(x0+x1)/2; V[:,2]=(V[:,2]-c[2])*s+(z0+z1)/2; V[:,1]=(V[:,1]-mn[1])*s; return V
if __name__=='__main__':
    only=sys.argv[1:] or list(B)
    for name in only:
        fn,fitc,out,frame,dec,elf=B[name]
        parts=fn(); V,F=k.merge(*parts)
        bb=IDX[f'building_realm_{fitc}.drs']['bbox']; V=fit(V,bb,max(bb[4]*1.35,5.5))
        mn,mx=k.write(V,F,f'building_realm_{out}.drs',f'building_realm_{out}.drs')
        np.savez(os.path.join(k.WORK,f'b_{name}.npz'),V=V,F=F); k.obj(V,F,os.path.join(k.WORK,f'b_{name}.obj'))
        if frame: k.scaffold((mn[0]-0.3,mx[0]+0.3,mn[2]-0.3,mx[2]+0.3,max(3.2,mx[1]*0.8)),f'building_realm_{frame}.drs',f'building_realm_{frame}.drs')
        if dec: k.decal(f'building_realm_{dec}.drs',f'building_realm_{dec}.drs',col='building_realm_futurefarm_decal_col' if elf else 'building_realm_future_decal_col')
