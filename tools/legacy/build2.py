import struct, sys, numpy as np
sys.path.insert(0,'/root/drs'); import drsc, nativemesh
S=1.9; E='/mnt/user-data/uploads/Spellforce 2 Gold Edition/_modding_work/extracted/'
tw=open('/mnt/user-data/outputs/building_realm_tower_main.drs','rb').read(); tp=drsc.parse(tw)
idx=lambda m,pp:[i for i,x in enumerate(pp['infos']) if x['magic']==m][0]
tm=tp['payload'][idx(-1900395636,tp)]; s=nativemesh.split_mesh(tm,36)
mat_hdr=tm[s['mat_start']:s['tex_start']]; after=tm[s['tex_end']:]
G0=tp['payload'][idx(100449016,tp)]; O0=tp['payload'][idx(-933519637,tp)]
def tex(ident,name): b=name.encode(); return struct.pack('<ii',ident,len(b))+b+struct.pack('<i',0)
allobj=[]
def build(npz, container, outname):
    r=np.load(npz); Vb,Nb,UVb,F=r['V'],r['N'],r['UV'],r['F']
    P=np.stack([Vb[:,0],Vb[:,2],-Vb[:,1]],1)*S; Nn=np.stack([Nb[:,0],Nb[:,2],-Nb[:,1]],1); UV=np.stack([UVb[:,0],1-UVb[:,1]],1)
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; g=np.cross(b-a,c-a); fl=(g*Nn[F].mean(1)).sum(1)<0; F=F.copy(); F[fl]=F[fl][:,[0,2,1]]
    key=np.round(np.concatenate([P,Nn,UV],1),5); uq,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1)
    Vf=uq.astype('<f4'); Fi=inv[F].astype('<u2'); assert len(Vf)<65535
    mn=Vf[:,:3].min(0); mx=Vf[:,:3].max(0); allobj.append(Vf)
    texs=struct.pack('<i',2)+tex(1684432499,'building_realm_futurehq_col')+tex(1936745324,'building_realm_futurehq_spec')
    bb=struct.pack('<6f',*mn,*mx)
    mesh=struct.pack('<ii',len(Vf),len(Fi))+Fi.tobytes()+bytes([1])+struct.pack('<ii',133121,32)+Vf.tobytes()+bb+mat_hdr+texs+after
    newmf=struct.pack('<iii',1314189598,0,1)+bb+mesh
    p=drsc.parse(open(E+container,'rb').read())
    gb=bytearray(G0); ob=bytearray(O0)
    ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv):
        x,y,z,w=struct.unpack_from('<4f',gb,o+16*k)
        struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>0.1 else max(mn[1],0),mx[2] if z>0 else mn[2],w)
    c=(mn+mx)/2; h=(mx-mn)/2
    struct.pack_into('<12f',ob,12,0,0,-h[2], h[0],0,0, 0,-h[1],0, c[0],c[1],c[2])
    pl=dict(p['payload']); pl[idx(-1900395636,p)]=newmf; pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    out=drsc.build(p,pl); open('/mnt/user-data/outputs/'+outname,'wb').write(out)
    print(outname,len(Vf),len(Fi),mn.round(2),mx.round(2),len(out))
build('/tmp/hq/raw_main.npz','building_realm_headquarter_main.drs','building_realm_headquarter_main.drs')
for k in ['human','elves','dwarves']:
    build(f'/tmp/hq/raw_{k}.npz',f'building_realm_headquarter_upgrade_{k}.drs',f'building_realm_headquarter_upgrade_{k}.drs')
Vall=np.concatenate(allobj)
with open('/tmp/hq/hq.obj','w') as f:
    f.write('mtllib hq.mtl\nusemtl m\n')
    for v in Vall: f.write(f'v {v[0]} {v[1]} {v[2]}\nvn {v[3]} {v[4]} {v[5]}\nvt {v[6]} {1-v[7]}\n')
# faces: re-run per block offset
