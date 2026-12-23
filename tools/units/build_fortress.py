"""python build_fortress.py castle|stronghold|citadel"""
import makeunit; makeunit.HALF=True; from makeunit import *; import fortress as Q, sys; sys.path.insert(0,os.path.join(HERE,'..','lib')); import drsc,nativemesh
D=OUT+'/buildings'; os.makedirs(D,exist_ok=True); BX=os.environ.get('SF2_REALM_ORIG','/home/claude/b4/_modding_work/extracted/realm_all')+'/'; REF=os.environ.get('SF2_TOWER_REF','/home/claude/b4/_modding_work/toolkit/reference/building_realm_tower_main.drs')
tex.BK.update(ao=1.0,bev=.035,ns=1.6,spp=24); tex.PAL[TEAM]=((36,84,196),36)
JOB={'castle':(Q.castle_center,Q.castle_right,'building_realm_castle_main','building_realm_mechcastle',Q.CASTLE_LOC,ORNG),'stronghold':(Q.strong_center,Q.strong_right,'building_realm_human_order_stronghold_main','building_realm_mechstronghold',Q.STRONG_LOC,'gold'),'citadel':(Q.citadel_center,Q.citadel_right,'building_realm_human_order_stronghold_upgrade','building_realm_mechcitadel',{},'gold')}
idx=lambda m,p:[i for i,x in enumerate(p['infos']) if x['magic']==m][0]; h=.5**.5
def turn(P): x,y,z=P[:,0],P[:,1],P[:,2]; return np.c_[(x+z)*h,y,(-x+z)*h]                       # game frame with front -z  ->  front towards (-x,-z)
def main(job,size=2048):
    fc,fr,name,tx,loc,acc=JOB[job]
    if acc=='gold': tex.PAL[ORNG]=((206,158,62),46)
    c,r=parts.Parts(),parts.Parts(); fc(c); fr(r); C,R=fin(c),fin(r); LR=lrmap(parts.sk); both=cat(C,R); n=len(C['F']); M=mir(R,LR)
    G=np.array([[-9,-9,.0],[9,-9,.0],[9,9,.0],[-9,9,.0]]); occ=dict(V=np.r_[M['V'],G],F=np.r_[M['F'],np.array([[0,1,2],[0,2,3]])+len(M['V'])])
    uv=bakeset(both,size,tx,occ); ms=[]
    for a,b in((0,n),(n,None)): q=split(dict(both,F=both['F'][a:b]),uv[a:b]); q.update(lowV=C['lowV'],lowF=C['lowF'],lowb=C['lowb']); ms.append(q)
    ms.append(mir(ms[1],LR)); ms=[conv(m) for m in ms]; V=np.concatenate([np.c_[turn(m['V']),turn(m['N']),m['UV']] for m in ms]).astype('<f4'); o=0; F=[]
    for m in ms: F.append(m['F']+o); o+=len(m['V'])
    F=np.concatenate(F); a,b,d=V[F[:,0],:3],V[F[:,1],:3],V[F[:,2],:3]; bad=(np.cross(b-a,d-a)*V[F,3:6].mean(1)).sum(1)<0; F[bad]=F[bad][:,::-1]; print(job,'tris',len(F),'verts',len(V),'flipped',bad.sum(),'bbox',V[:,:3].min(0).round(2),V[:,:3].max(0).round(2)); assert len(V)<65535
    write(V,F,name,tx,loc)
    im=Image.open(f'{WORK}/{tx}_col.png').convert('RGB'); dds_tools.write_dds(im,f'{D}/{tx}_col.dds','DXT1'); s=np.array(Image.open(f'{WORK}/{tx}_spec.png').convert('RGB')).astype(float); s=np.clip(s*.8,0,58); s[(np.array(im)[...,2]>225)&(np.array(im)[...,0]<120)]=20
    dds_tools.write_dds(Image.fromarray(s.astype('u1')).resize((size//2,size//2),Image.BOX),f'{D}/{tx}_spec.dds','DXT1')
def write(V,F,name,tx,loc):
    tw=drsc.parse(rd(REF)); tm=tw['payload'][idx(-1900395636,tw)]; s=nativemesh.split_mesh(tm,36); mn,mx=V[:,:3].min(0),V[:,:3].max(0); bb=struct.pack('<6f',*mn,*mx); t=lambda i,n:struct.pack('<ii',i,len(n))+n.encode()+struct.pack('<i',0)
    mf=struct.pack('<iii',1314189598,0,1)+bb+struct.pack('<ii',len(V),len(F))+F.astype('<u2').tobytes()+bytes([1])+struct.pack('<ii',133121,32)+V.tobytes()+bb+tm[s['mat_start']:s['tex_start']]+struct.pack('<i',2)+t(1684432499,tx+'_col')+t(1936745324,tx+'_spec')+tm[s['tex_end']:]
    p=drsc.parse(rd(BX+name+'.drs')); pl=dict(p['payload']); pl[idx(-1900395636,p)]=mf; gb=bytearray(tw['payload'][idx(100449016,tw)]); ob=bytearray(tw['payload'][idx(-933519637,tw)]); ni=struct.unpack_from('<i',gb,4)[0]; o=8+2*ni; nv=struct.unpack_from('<i',gb,o)[0]; o+=4
    for k in range(nv): x,y,z,w=struct.unpack_from('<4f',gb,o+16*k); struct.pack_into('<4f',gb,o+16*k,mx[0] if x>0 else mn[0],mx[1] if y>.1 else max(0,mn[1]),mx[2] if z>0 else mn[2],w)
    c,hh=(mn+mx)/2,(mx-mn)/2; struct.pack_into('<12f',ob,12,0,0,-hh[2],hh[0],0,0,0,-hh[1],0,*c)
    if any(x['magic']==100449016 for x in p['infos']): pl[idx(100449016,p)]=bytes(gb); pl[idx(-933519637,p)]=bytes(ob)
    if loc:
        li=idx(-196433635,p); lb=bytearray(pl[li]); seen={}
        for i in range(struct.unpack_from('<i',lb,8)[0]):
            k=struct.unpack_from('<i',lb,60+52*i)[0]; j=seen.get(k,0); seen[k]=j+1
            if (k,j) in loc: x,y,z=loc[(k,j)]; old=struct.unpack_from('<3f',lb,48+52*i); struct.pack_into('<3f',lb,48+52*i,(x+y)*h,z,(-x+y)*h); print('  locator',k,j,np.round(old,2),'->',np.round(struct.unpack_from('<3f',lb,48+52*i),2))
        pl[li]=bytes(lb)
    open(f'{D}/{name}.drs','wb').write(drsc.build(p,pl))
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2048)
