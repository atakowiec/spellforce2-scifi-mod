"""Magma dwarves: shared texture, builders and file writers. Materials: BODY black iron, DARK, TEAM, TRIM brass, GLOW, CRACK (lava rock), RUNE, LAVA (liquid)."""
from dwarf_kit import *; import dwarf_kit as DK; from crystal import *; from sf2fig import *; import drsc,nativemesh,dds_tools,struct
from dwarf_kit import BODY,DARK,TEAM,TRIM,GLOW,CRACK,RUNE,LAVA,FX,FY,FZ,T,K,A3,n_   # crystal.py uses the same names for its own tiles
ST='X'; UD=OUT+'/magma'; BD=OUT+'/mbuild'; UT='texture_realm_magmadwarves'; BT='building_realm_magma'
def textures():
    os.makedirs(UD+'/fx',exist_ok=True); os.makedirs(BD,exist_ok=True); col,em=at(ST); c=col[...,:3].astype(float); e=em[...,3]>0; base=dict([(BODY,46),(DARK,24),(TEAM,34),(TRIM,58),(GLOW,10),(CRACK,20),(RUNE,30),(LAVA,10)]); sp=np.zeros((2*T,4*T,4)); sp[...,3]=255
    for k,v in base.items(): sp[(k//4)*T:(k//4+1)*T,(k%4)*T:(k%4+1)*T,:3]=v
    sp[e,:3]=np.minimum(sp[e,:3],12); y,x=(TEAM//4)*T,(TEAM%4)*T; t=c[y:y+T,x:x+T].mean(2); g=np.clip(t/np.percentile(t,60)*214,0,255); u=c.copy(); u[y:y+T,x:x+T]=g[...,None]; us=sp.copy(); us[y:y+T,x:x+T,3]=0
    f=lambda a,s:Image.fromarray(np.clip(a,0,255).astype('u1')).resize(s,Image.BOX)
    dds_tools.write_dds(f(u,(1024,512)),f'{UD}/{UT}_col.dds','DXT1'); dds_tools.write_dds(f(us,(1024,512)),f'{UD}/{UT}_spec.dds','DXT3'); dds_tools.write_dds(f(c,(2048,1024)),f'{BD}/{BT}_col.dds','DXT1'); dds_tools.write_dds(f(sp[...,:3],(1024,512)),f'{BD}/{BT}_spec.dds','DXT1')
    dds_tools.write_dds(f(c,(512,256)),UD+'/fx/TX_RealmMagma_Boulder_col.dds','DXT1'); dds_tools.write_dds(Image.new('RGBA',(256,128),(18,16,14,255)),UD+'/fx/TX_RealmMagma_Boulder_spec.dds','DXT3')
def lowseg(m,a,b,r,bone):
    a,b=m.P(a),m.P(b); Z,L,X_,Y=m._fr(a,b,(0,-1,0)); m.low(a,[a+Z*L*.5+X_*np.cos(t)*r+Y*np.sin(t)*r for t in(.5,2.1,3.7,5.3)],b,bone)
def tri(m): return len(m.F)
idx=lambda g,p:[i for i,x in enumerate(p['infos']) if x['magic']==g][0]
def fig_drrs(m,sk,path,groups,skel,tex=UT):
    used=set(m.B); G=[[b for b in g if b in used] for g in groups]; assert not used-set(sum(G,[])),used-set(sum(G,[])); ms=[m.arrays(sk.idx,[sk.idx[b] for b in g]) for g in G if g]; write_figure(X+'figure_human_scout.drs',path,ms,tex+'_col',tex+'_spec',skel=skel); print(os.path.basename(path),'tris',sum(len(k['F']) for k in ms),'verts',sum(len(k['V']) for k in ms))
def stat(m,path,col=UT+'_col',spec=UT+'_spec'):
    if not m.lV: V=np.array(m.V); lowseg(m,A3(0,V[:,1].min(),0),A3(0,V[:,1].max(),0),.1,'b')
    a=m.arrays(); write_static(X+'weapon_human_scout_crossbow.drs',path,a,col,spec); print(os.path.basename(path),'tris',len(a['F']),'verts',len(a['V']))
def turned(m,ang,ox=0,oy=0,oz=0):
    t=np.radians(ang); M=np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1.]]); m.V=[v@M+A3(ox,oy,oz) for v in m.V]; m.N=[v@M for v in m.N]; return m
REF=os.environ.get('SF2_TOWER_REF','/home/claude/b4/_modding_work/toolkit/reference/building_realm_tower_main.drs'); BX=os.environ.get('SF2_REALM_ORIG','/home/claude/dwx/orig')+'/'
def write_building(m,name,out=None,loc={},add=(),src=None,tex=BT):
    """loc: {(type,n):(x,y,z)} game coords; add: extra locators (type,(x,y,z)). The mesh goes into the original container"""
    a=m.arrays(); V=np.c_[a['V'],a['N'],a['UV']].astype('<f4'); F=a['F']; mn,mx=V[:,:3].min(0),V[:,:3].max(0); assert len(V)<65535; bb=struct.pack('<6f',*mn,*mx); t=lambda i,n:struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    tw=drsc.parse(rd(REF)); tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+tm[s['mat_start']:s['tex_start']]+struct.pack('<i',2)+t(1684432499,tex+'_col')+t(1936745324,tex+'_spec')+tm[s['tex_end']:]
    p=drsc.parse(rd(src or f'{BX}building_realm_{name}.drs')); pl=dict(p['payload']); pl[idx(-1900395636,p)]=mf; gb=bytearray(tw['payload'][idx(100449016,tw)]); ob=bytearray(tw['payload'][idx(-933519637,tw)]); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv): x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c,hh=(mn+mx)/2,(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c); pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    if loc or add: pl[idx(-196433635,p)]=locators(pl[idx(-196433635,p)],loc,add)
    os.makedirs(BD,exist_ok=True); open(out or f'{BD}/building_realm_{name}.drs','wb').write(drsc.build(p,pl)); print(name,'tris',len(F),'verts',len(V),'box',mn.round(2),mx.round(2))
def locators(lb,loc,add=()):
    lb=bytearray(lb); seen={}; hit=set(); n=struct.unpack_from('<i',lb,8)[0]; tm={}
    if not n: r=drsc.parse(rd(f'{BX}building_realm_dwarven_forge_main.drs')); z=r['payload'][idx(-196433635,r)]; tm={struct.unpack_from('<i',z,60+52*i)[0]:bytes(z[12+52*i:64+52*i]) for i in range(struct.unpack_from('<i',z,8)[0])}
    for i in range(n):
        k=struct.unpack_from('<i',lb,60+52*i)[0]; j=seen.get(k,0); seen[k]=j+1; tm.setdefault(k,bytes(lb[12+52*i:64+52*i]))
        if (k,j) in loc: struct.pack_into('<3f',lb,48+52*i,*loc[(k,j)]); hit.add((k,j))
    assert hit==set(loc),(hit,loc)
    for k,p in add: e=bytearray(tm[k]); struct.pack_into('<3f',e,36,*p); lb=lb[:12+52*n]+e+lb[12+52*n:]; n+=1
    struct.pack_into('<i',lb,8,n); return bytes(lb)
def decal(name,src=None,tex=BT+'_decal'):
    p=drsc.parse(rd(src or f'{BX}building_realm_{name}.drs')); mi=idx(-1900395636,p); mf=p['payload'][mi]; st=mf.index(b'\x02\x00\x00\x00sffd')+4; o=st; tb=b''
    for n in(tex+'_col','building_realm_future_decal_spec'): i,L=struct.unpack_from('<ii',mf,o); o+=8+L+4; tb+=struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    pl=dict(p['payload']); pl[mi]=mf[:st]+tb+mf[o:]; open(f'{BD}/building_realm_{name}.drs','wb').write(drsc.build(p,pl))
def decal_tex(N=1024):
    """scorched ground: glowing cracks that get hotter towards the middle"""
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N); c=cairo.Context(s); r=np.random.default_rng(12); c.set_source_rgb(.085,.07,.07); c.paint(); P=r.uniform(-.1,1.1,(150,2))*N; vo=Voronoi(P); R_=[(a,b,r.random()) for a,b in vo.ridge_vertices]
    for q in vo.regions:
        if not q or -1 in q: continue
        g=r.uniform(-.02,.035); v=vo.vertices[q]; m=v.mean(0); v=m+(v-m)*.95; c.move_to(*v[0]); [c.line_to(*w) for w in v[1:]]; c.close_path(); c.set_source_rgb(.115+g,.10+g*.9,.10+g*.8); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w,col in((44,(.9,.12,.0,.13)),(22,(1,.20,.01,.30)),(10,(1,.32,.03,.95)),(4,(1,.66,.2,1))):
        for a,b,z in R_:
            if a<0 or b<0: continue
            A,Q=vo.vertices[a],vo.vertices[b]; m=(A+Q)/2-N/2; k=np.hypot(*m)/N
            if k<.47 and z<(1 if k<.36 else .9): f=np.clip(1.25-k*2.1,.25,1); c.set_line_width(w*f); c.set_source_rgba(*col[:3],col[3]*np.clip(1.6-k*2.2,.3,1)); c.move_to(*A); c.line_to(*Q); c.stroke()
    b=np.frombuffer(s.get_data(),'u1').reshape(N,N,4)[...,[2,1,0]].copy(); y,x=np.mgrid[0:N,0:N]; a=np.arctan2(y-N/2,x-N/2); q=np.hypot(x-N/2,y-N/2)/(N/2)*(1+.05*np.sin(5*a+1)+.035*np.sin(11*a)); al=(np.clip((.96-q)/.16,0,1)**1.3*255).astype('u1'); dds_tools.write_dds(Image.fromarray(np.dstack([b,al]),'RGBA'),f'{BD}/{BT}_decal_col.dds','DXT5')
