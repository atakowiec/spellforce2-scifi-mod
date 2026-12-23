"""Writes all files of the Realm base buildings to out/base: models, moving parts, building sites, ground, lamp effects."""
from base_buildings import *; import cairocffi as cairo, sys
def ground(name,farm=False,N=1024):
    r=np.random.default_rng(8 if farm else 6); s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); c.set_source_rgb(*((.19,.15,.10) if farm else (.17,.18,.20))); c.paint(); k=8; q=N/k
    if farm:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(-2,30):
            y=i*N/26; c.move_to(0,y); c.curve_to(N*.3,y+14,N*.6,y-14,N,y+6); c.set_line_width(15); c.set_source_rgba(.10,.075,.05,.75); c.stroke()
        for _ in range(5200):
            i=r.integers(0,26); x=r.uniform(0,N); y=(i+.5)*N/26+r.normal(0,5); g=r.uniform(.30,.62); a=r.uniform(0,6.28); l=r.uniform(4,13); c.set_source_rgba(g*.42,g,g*.22,.85); c.set_line_width(r.uniform(1.5,3.5)); c.move_to(x,y); c.line_to(x+np.cos(a)*l,y+np.sin(a)*l); c.stroke()
    else:
        for i in range(k):
            for j in range(k):
                g=r.uniform(-.022,.03); c.rectangle(i*q+3,j*q+3,q-6,q-6); c.set_source_rgb(.20+g,.21+g,.235+g); c.fill(); c.rectangle(i*q+3,j*q+3,q-6,3); c.set_source_rgba(.42,.45,.50,.7); c.fill()
                if r.random()<.10: [(c.set_source_rgba(.62,.44,.10,.55),c.move_to(i*q+12+t*22,j*q+q-14),c.line_to(i*q+30+t*22,j*q+q-38),c.set_line_width(9),c.stroke()) for t in range(4)]
        c.set_line_width(5); [(c.arc(N/2,N/2,R,0,6.2832),c.set_source_rgba(.22,.62,.82,.55),c.stroke()) for R in(N*.40,)]
        for _ in range(70): x,y=r.uniform(0,N,2); R=r.uniform(10,60); g=cairo.RadialGradient(x,y,0,x,y,R); g.add_color_stop_rgba(0,.05,.045,.04,.35); g.add_color_stop_rgba(1,.05,.045,.04,0); c.set_source(g); c.arc(x,y,R,0,6.2832); c.fill()
    b=np.frombuffer(s.get_data(),'u1').reshape(N,N,4)[...,[2,1,0]].astype(float); n=(noise(r,N,120)*34+noise(r,N,12)*26)[...,None]; y,x=np.mgrid[0:N,0:N]; a=np.arctan2(y-N/2,x-N/2); d=np.maximum(np.abs(x-N/2),np.abs(y-N/2))*.55+np.hypot(x-N/2,y-N/2)*.45; d=d/(N/2)*(1+.03*np.sin(5*a+1)+.02*np.sin(13*a)); al=np.clip((.95-d)/.20,0,1)**1.2*255
    dds_tools.write_dds(Image.fromarray(np.dstack([np.clip(b+n,0,255),al]).astype('u1'),'RGBA'),f'{BD}/{name}_col.dds','DXT5')
def ground_file(name,tex):
    decal(name,src=OO+name+'.drs',tex=tex)
def ground_rect(name,tex,x0,x1,z0,z1):
    """flat ground of any size, square to the building (the original farm ground is a square turned by 45 degrees)"""
    ground_file(name,tex); f=f'{BD}/building_realm_{name}.drs'; r=drsc.parse(rd(OO+'stonemason_decal.drs')); own=drsc.parse(rd(f)); pl=dict(r['payload']); mi=idx(NODE['mesh'],r); c=((x0+x1)/2,(z0+z1)/2); h=((x1-x0)/2,(z1-z0)/2); mp=lambda x,z:(c[0]+np.sign(x)*h[0],c[1]+np.sign(z)*h[1])
    m=bytearray(pl[mi]); nv,nf=struct.unpack_from('<ii',m,36); o=44+nf*6+1+8; box=(x0,0.02,z0,x1,0.02,z1); struct.pack_into('<6f',m,12,*box); struct.pack_into('<6f',m,o+32*nv,*box)
    for k in range(nv): x,y,z=struct.unpack_from('<3f',m,o+32*k); struct.pack_into('<2f',m,o+32*k,mp(x,z)[0],.02); struct.pack_into('<f',m,o+32*k+8,mp(x,z)[1])
    st=m.index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for n in(tex+'_col','building_realm_future_decal_spec'): i,L=struct.unpack_from('<ii',m,o); o+=8+L+4; tb+=struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    pl[mi]=bytes(m[:st])+tb+bytes(m[o:]); g=bytearray(pl[idx(NODE['geom'],r)])
    for k in range(4): x,y,z=struct.unpack_from('<3f',g,24+16*k); q=mp(x,z); struct.pack_into('<3f',g,24+16*k,q[0],.02,q[1])
    pl[idx(NODE['geom'],r)]=bytes(g); bi=idx(-933519637,r); b=bytearray(pl[bi]); struct.pack_into('<12f',b,12,h[0],0,0,0,0,h[1],0,0,0,c[0],.02,c[1]); pl[bi]=bytes(b); open(f,'wb').write(drsc.build(r,pl))
MAIN={ # name: (builder, moved locators)
 'headquarter_main':(hq,{(12,0):G(0,.45,6.7),(17,0):G(-1.55,-4.95,.70),(17,1):G(1.55,-4.95,.70),(17,2):G(0,4.15,3.05)}),
 'tower_main':(tower,{(12,0):G(0,0,7.55),(13,0):G(.74,-.74,3.10),(17,0):G(0,0,7.15),(17,1):G(0,-1.08,3.45)}),
 'human_farm_main':(farm,{(17,0):G(5.5,-1.6,.92),(17,1):G(-4.45,-2.05,.92)}),
 'human_farm_upgrade':(cattle,{}),
 'stonemason_main':(stonemason,{(17,0):G(-1.4,-3.9,.92),(17,1):G(4.6,-1.5,.92)}),
 'smeltery_main':(smeltery,{(14,0):G(-3.0,-1.1,0),(17,0):G(3.1,-1.2,1.02),(17,1):G(-3.15,-2.9,1.02),(18,0):G(2.45,2.55,5.05)}),
 'alchemist_main':(alchemist,{(12,0):G(1.7,1.6,4.9),(17,0):G(.45,-3.2,.97),(17,1):G(-1.85,-3.2,.97)}),
 'blacksmith_main':(blacksmith,{(13,0):G(.62,-1.80,2.45),(17,0):G(4.3,-2.9,.97),(17,1):G(-3.75,-3.5,.97),(18,0):G(-.05,2.3,4.45)}),
 'blacksmith_upgrade_main':(workshop,{}),
 'hall_of_heroes_main':(hall,{(17,0):G(1.5,-3.0,1.02),(17,1):G(-1.5,-3.0,1.02)})}
SITE={'headquarter':(-5.8,5.8,-4.9,5.8,4.4),'tower':(-1.9,1.9,-1.9,1.9,4.8),'human_farm':(-4.8,5.8,-2.2,6.1,3.3),'stonemason':(-4.3,4.9,-4.3,3.6,3.6),'smeltery':(-3.4,3.4,-3.8,3.8,3.8),'alchemist':(-4.3,3.2,-3.8,4.1,3.6),'blacksmith':(-4.0,4.6,-3.8,3.4,3.4),'hall_of_heroes':(-4.2,4.2,-3.2,4.2,3.8)}
GROUND=['headquarter_decal','tower_decal','stonemason_decal','smeltery_decal','alchemist_decal','blacksmith_decal','blacksmith_upgrade_decal','hall_of_heroes_decal']
def lamps():
    """lamp effects in the place of the torches"""
    import build_fx5 as F5, fx; from build_fx5 import light,e,effect
    for n,L,g in(('Blue',(.42,.78,1.),(.10,.36,.95)),('Amber',(1.,.62,.22),(.80,.22,.03)),('Purple',(.78,.45,1.),(.36,.06,.85))):
        effect(f'{BD}/Effect_RealmBase_Lamp{n}.xml',[light(L,.26,.36,13.),e('glow',None,0,6,Emitter_Geometry=(.03,.03,.03),Translate=(0,.02,0),Start_Color=L,End_Color=g,Start_Alpha=.42,End_Alpha=.14,Start_Size=.62,End_Size=.9,Speed_Factor=.5)],like='effect_building_torch')
if __name__=='__main__':
    textures(); ground(BT+'_decal'); [ground_file(n,BT+'_decal') for n in GROUND]; ground_rect('human_farm_decal',BT+'_decal',-6.9,7.9,-4.6,8.2); ground_rect('human_farm_upgrade_decal',BT+'_decal',-7.9,7.9,-5.0,8.2)
    for n,(f,l) in MAIN.items(): build(f(),n,l)
    for n,(*a,) in SITE.items(): build(frame(*a),n+'_frame')
    addon('stonemason_addon','stonemason_addon_animation_1',stone_addon,dict(joint1=(1.25,.95,4.7),joint2=(1.25,.95,2.0),joint3=(.15,-2.9,.9),joint5=(1.6,-2.6,.9),joint6=(1.6,-2.9,1.25),joint4=(0,0,0)),stone_anim(),N=161)
    addon('smeltery_addon','smeltery_addon_animation_1',smelt_addon,dict(joint1=(-.95,-.6,0),joint2=(-.95,-.6,2.9),joint3=(.95,-.6,2.4)),smelt_anim(),N=129)
    addon('smeltery_addon2','smeltery_addon2_animation',smelt_addon2,{f'joint{i}':(-2.6+(i-1)*.8,-2.05,.47) for i in range(1,7)},{f'joint{i}':belt(i) for i in range(1,7)},N=161)
    addon('blacksmith_upgrade_addon','blacksmith_upgrade_addon_animation_1',work_addon,dict(joint1=(3.0,1.3,4.6)),work_anim(),N=33)
    lamps()
    # the dwarven upgrades lose their extra fire lights: the main building now lights its lamps blue
    import magma_buildings as MB
    m=K(None,1.8); MB.hq(m); MB.turned(m,45,-4.15,-4.0); write_building(m,'headquarter_upgrade_dwarves',out=f'{BD}/building_realm_headquarter_upgrade_dwarves.drs',src=OO+'headquarter_upgrade_dwarves.drs',tex='building_realm_magma')
    m=K(None,1.8); m.sc=1.4; MB.tower(m); write_building(m,'tower_upgrade_dwarves',out=f'{BD}/building_realm_tower_upgrade_dwarves.drs',src=OO+'tower_upgrade_dwarves.drs',tex='building_realm_magma')
