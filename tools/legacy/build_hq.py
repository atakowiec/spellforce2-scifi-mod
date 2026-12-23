import struct, sys, io, numpy as np
sys.path.insert(0,'/root/drs'); import drsc, nativemesh
from PIL import Image, ImageEnhance
S=1.9
r=np.load('/tmp/hq/raw.npz'); Vb,Nb,UVb,F=r['V'],r['N'],r['UV'],r['F']
P=np.stack([Vb[:,0],Vb[:,2],-Vb[:,1]],1)*S          # game: y up
Nn=np.stack([Nb[:,0],Nb[:,2],-Nb[:,1]],1)
UV=np.stack([UVb[:,0],1-UVb[:,1]],1)
# winding: geometric normal must agree with vertex normal (as in the working tower)
a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; g=np.cross(b-a,c-a); n=Nn[F].mean(1)
flip=(g*n).sum(1)<0; F=F.copy(); F[flip]=F[flip][:,[0,2,1]]; print('flipped',flip.sum(),'of',len(F))
# dedupe vertices
key=np.round(np.concatenate([P,Nn,UV],1),5); uq,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1)
Vf=uq.astype('<f4'); Fi=inv[F].astype('<u2'); print('verts',len(Vf),'tris',len(Fi))
assert len(Vf)<65535
mn=Vf[:,:3].min(0); mx=Vf[:,:3].max(0); print('bbox',mn.round(2),mx.round(2))
# material blocks from the working tower mesh
tw=open('/mnt/user-data/outputs/building_realm_tower_main.drs','rb').read(); tp=drsc.parse(tw)
tm=[p for i,p in tp['payload'].items() if tp['infos'][i]['magic']==-1900395636][0]; s=nativemesh.split_mesh(tm,36)
mat_hdr=tm[s['mat_start']:s['tex_start']]; after=tm[s['tex_end']:]
def tex(ident,name): b=name.encode(); return struct.pack('<ii',ident,len(b))+b+struct.pack('<i',0)
texs=struct.pack('<i',2)+tex(1684432499,'building_realm_futurehq_col')+tex(1936745324,'building_realm_futurehq_spec')
bb=struct.pack('<6f',*mn,*mx)
mesh=struct.pack('<ii',len(Vf),len(Fi))+Fi.tobytes()+bytes([1])+struct.pack('<ii',133121,32)+Vf.tobytes()+bb+mat_hdr+texs+after
newmf=struct.pack('<iii',1314189598,0,1)+bb+mesh
# container: original HQ (keeps locators, collision + placement footprint)
src=open('/mnt/user-data/uploads/Spellforce 2 Gold Edition/_modding_work/extracted/building_realm_headquarter_main.drs','rb').read(); p=drsc.parse(src)
idx=lambda m,pp:[i for i,x in enumerate(pp['infos']) if x['magic']==m][0]
mi,gi,oi=idx(-1900395636,p),idx(100449016,p),idx(-933519637,p)
# box collision mesh + OBB (taken from the tower file's box, resized)
g=bytearray(tp['payload'][idx(100449016,tp)]); ob=bytearray(tp['payload'][idx(-933519637,tp)])
ni=struct.unpack_from('<i',g,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',g,o)[0]; o+=4
hx=float(max(-mn[0],mx[0])); hz=float(max(-mn[2],mx[2])); top=float(mx[1])
for k in range(nv):
    x,y,z,w=struct.unpack_from('<4f',g,o+16*k); struct.pack_into('<4f',g,o+16*k,hx if x>0 else -hx,top if y>0.1 else 0.0,hz if z>0 else -hz,w)
fl=list(struct.unpack_from('<12f',ob,12)); fl[2]=-hz; fl[3]=hx; fl[7]=-top/2; fl[10]=top/2; struct.pack_into('<12f',ob,12,*fl)
pl=dict(p['payload']); pl[mi]=newmf; pl[gi]=bytes(g); pl[oi]=bytes(ob)
out=drsc.build(p,pl); open('/mnt/user-data/outputs/building_realm_headquarter_main.drs','wb').write(out); print('drs',len(out))
# textures
def dds_mip(img, path):
    img=img.convert('RGB'); levels=[]; w,h=img.size; im=img
    while True:
        bio=io.BytesIO(); im.save(bio,'DDS',pixel_format='DXT1'); levels.append(bio.getvalue())
        if w==1 and h==1: break
        w,h=max(1,w//2),max(1,h//2); im=img.resize((w,h),Image.LANCZOS)
    hdr=bytearray(levels[0][:128]); W,H=img.size
    struct.pack_into('<I',hdr,8,(struct.unpack_from('<I',hdr,8)[0]|0x20000|0x80000|0x1000|0x7)&~0x8)
    struct.pack_into('<I',hdr,20,((W+3)//4)*((H+3)//4)*8); struct.pack_into('<I',hdr,28,len(levels))
    struct.pack_into('<I',hdr,88,0); struct.pack_into('<I',hdr,108,struct.unpack_from('<I',hdr,108)[0]|0x401008)
    open(path,'wb').write(bytes(hdr)+b''.join(l[128:] for l in levels))
t=Image.open('/tmp/KayKit-Space-Base-Bits-1.0/addons/kaykit_space_base_bits/Assets/gltf/spacebits_texture.png').convert('RGB')
t=ImageEnhance.Color(ImageEnhance.Brightness(t).enhance(0.8)).enhance(1.25)
dds_mip(t,'/mnt/user-data/outputs/building_realm_futurehq_col.dds')
dds_mip(Image.new('L',t.size,40),'/mnt/user-data/outputs/building_realm_futurehq_spec.dds')
# preview OBJ
with open('/tmp/hq/hq.obj','w') as f:
    f.write('mtllib hq.mtl\nusemtl m\n')
    for v in Vf: f.write(f'v {v[0]} {v[1]} {v[2]}\nvn {v[3]} {v[4]} {v[5]}\nvt {v[6]} {1-v[7]}\n')
    for a_,b_,c_ in Fi.astype(int)+1: f.write(f'f {a_}/{a_}/{a_} {b_}/{b_}/{b_} {c_}/{c_}/{c_}\n')
t.save('/tmp/hq/tex.png')
