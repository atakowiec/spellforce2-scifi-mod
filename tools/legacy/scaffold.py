import struct, math, sys, numpy as np
sys.path.insert(0,'/root/drs'); import drsc, nativemesh
E='/mnt/user-data/uploads/Spellforce 2 Gold Edition/_modding_work/extracted/'
M=0.03; Q={'metal':(0+M,0+M,.5-M,.5-M),'glass':(.5+M,0+M,1-M,.5-M),'glow':(0+M,.5+M,.5-M,1-M),'dark':(.5+M,.5+M,1-M,1-M)}
def gen(x0,x1,z0,z1,H,crane_corner=0):
    V=[];F=[]
    def tri(a,b,c,ua,ub,uc,out):
        a,b,c=map(np.array,(a,b,c)); n=np.cross(b-a,c-a); L=np.linalg.norm(n)
        if L<1e-9: return
        n/=L
        if np.dot(n,out)<0: b,c=c,b; ub,uc=uc,ub; n=-n
        i=len(V); [V.append((*p,*n,*uv)) for p,uv in ((a,ua),(b,ub),(c,uc))]; F.append((i,i+1,i+2))
    def beam(p,q,w,tex):
        p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); d/=L
        up=np.array([0,1,0]) if abs(d[1])<0.9 else np.array([1,0,0])
        s=np.cross(d,up); s/=np.linalg.norm(s); t=np.cross(s,d)
        c=[p+(s*i+t*j)*w/2 for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; e=[x+d*L for x in c]
        u0,v0,u1,v1=Q[tex]; vr=v0+(v1-v0)*min(1,L/4)
        mid=(p+q)/2
        for k in range(4):
            a,b=c[k],c[(k+1)%4]; A,B=e[k],e[(k+1)%4]; out=(a+b)/2-p
            tri(a,b,B,(u0,v0),(u1,v0),(u1,vr),out); tri(a,B,A,(u0,v0),(u1,vr),(u0,vr),out)
        for ring,sgn in ((c,-1),(e,1)):
            tri(ring[0],ring[1],ring[2],(u0,v0),(u1,v0),(u1,v1),d*sgn); tri(ring[0],ring[2],ring[3],(u0,v0),(u1,v1),(u0,v1),d*sgn)
    def box(c,h,tex): beam((c[0],c[1]-h,c[2]),(c[0],c[1]+h,c[2]),2*h,tex)
    xs=np.linspace(x0,x1,max(2,int((x1-x0)/3.2)+1)); zs=np.linspace(z0,z1,max(2,int((z1-z0)/3.2)+1))
    per=[(x,z0) for x in xs]+[(x1,z) for z in zs[1:]]+[(x,z1) for x in xs[::-1][1:]]+[(x0,z) for z in zs[::-1][1:-1]]
    corners=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    # foundation ring (dark) + glowing ground seam
    for (a,b) in zip(corners,corners[1:]+corners[:1]):
        beam((a[0],0.06,a[1]),(b[0],0.06,b[1]),0.28,'dark'); beam((a[0],0.17,a[1]),(b[0],0.17,b[1]),0.07,'glow')
    for (x,z) in per: beam((x,0,z),(x,H,z),0.2,'dark')
    levels=[H*0.38,H*0.72,H]
    for y in levels:
        for (a,b) in zip(corners,corners[1:]+corners[:1]):
            beam((a[0],y,a[1]),(b[0],y,b[1]),0.16,'metal')
    for (a,b) in zip(corners,corners[1:]+corners[:1]):
        beam((a[0],H+0.12,a[1]),(b[0],H+0.12,b[1]),0.06,'glow')
    # cross braces between neighbouring posts on lower bay
    ring=per+per[:1]
    for (p,q) in zip(ring,ring[1:]):
        beam((p[0],0.1,p[1]),(q[0],levels[0],q[1]),0.09,'metal'); beam((q[0],0.1,q[1]),(p[0],levels[0],p[1]),0.09,'metal')
        beam((p[0],levels[0],p[1]),(q[0],levels[1],q[1]),0.08,'dark')
    for (x,z) in corners: box((x,H+0.3,z),0.16,'glow')
    # crane
    cx,cz=corners[crane_corner]; ox,oz=(cx-(x0+x1)/2),(cz-(z0+z1)/2); n=math.hypot(ox,oz); ox,oz=ox/n,oz/n
    CH=H*1.35; mx,mz=cx+ox*0.6,cz+oz*0.6
    beam((mx,0,mz),(mx,CH,mz),0.35,'metal')
    for k in range(1,int(CH/1.2)): beam((mx-0.17,k*1.2-0.6,mz),(mx+0.17,k*1.2,mz),0.05,'dark')
    jx,jz=(x0+x1)/2-mx,(z0+z1)/2-mz; jl=math.hypot(jx,jz); jx,jz=jx/jl,jz/jl; JL=min(jl*1.1,7)
    beam((mx-jx*1.5,CH,mz-jz*1.5),(mx+jx*JL,CH,mz+jz*JL),0.25,'metal'); box((mx-jx*1.3,CH-0.3,mz-jz*1.3),0.35,'dark')
    box((mx,CH+0.35,mz),0.3,'glass'); box((mx+jx*JL,CH,mz+jz*JL),0.14,'glow')
    hx,hz=mx+jx*JL*0.7,mz+jz*JL*0.7; beam((hx,CH,hz),(hx,H*0.75,hz),0.03,'dark'); box((hx,H*0.75-0.15,hz),0.15,'glow')
    return np.array(V,'<f4'),np.array(F,'<u2')
tw=drsc.parse(open('/mnt/user-data/outputs/building_realm_tower_main.drs','rb').read())
idx=lambda m,pp:[i for i,x in enumerate(pp['infos']) if x['magic']==m][0]
tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mat_hdr=tm[s['mat_start']:s['tex_start']]; after=tm[s['tex_end']:]
G0=tw['payload'][idx(100449016,tw)]; O0=tw['payload'][idx(-933519637,tw)]
def tex(i,n): b=n.encode(); return struct.pack('<ii',i,len(b))+b+struct.pack('<i',0)
objs=[]
for name,bb,cc in [('tower',(-2.0,2.0,-2.0,2.0,7.4),1),('headquarter',(-6.3,6.3,-6.2,6.6,5.6),2),('human_farm',(-5.1,6.1,-2.5,6.3,3.4),1)]:
    Vf,Fi=gen(*bb,crane_corner=cc); objs.append(Vf)
    mn=Vf[:,:3].min(0); mx=Vf[:,:3].max(0); b=struct.pack('<6f',*mn,*mx)
    texs=struct.pack('<i',2)+tex(1684432499,'building_realm_future_col')+tex(1936745324,'building_realm_future_spec')
    newmf=struct.pack('<iii',1314189598,0,1)+b+struct.pack('<ii',len(Vf),len(Fi))+Fi.tobytes()+bytes([1])+struct.pack('<ii',133121,32)+Vf.tobytes()+b+mat_hdr+texs+after
    p=drsc.parse(open(E+f'building_realm_{name}_frame.drs','rb').read())
    gb=bytearray(G0); ob=bytearray(O0); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv):
        x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>0.1 else 0,mx[2] if z>0 else mn[2],w)
    c=(mn+mx)/2; h=(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-h[2],h[0],0,0,0,-h[1],0,c[0],c[1],c[2])
    pl=dict(p['payload']); pl[idx(-1900395636,p)]=newmf; pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    out=drsc.build(p,pl); open(f'/mnt/user-data/outputs/building_realm_{name}_frame.drs','wb').write(out); print(name,len(Vf),len(Fi),mn.round(1),mx.round(1))
    with open(f'/tmp/hq/frame_{name}.obj','w') as f:
        f.write('mtllib x.mtl\nusemtl m\n')
        for v in Vf: f.write(f'v {v[0]} {v[1]} {v[2]}\nvn {v[3]} {v[4]} {v[5]}\nvt {v[6]} {1-v[7]}\n')
        for a,b_,c_ in Fi.astype(int)+1: f.write(f'f {a}/{a}/{a} {b_}/{b_}/{b_} {c_}/{c_}/{c_}\n')
