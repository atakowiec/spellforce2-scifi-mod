"""install16.py <current GameData.cff> <output folder>: abilities of Field Tech, Arc Gunship, Breacher and Living Star (table 9002) get their own effect files (build_fx16.py), everything goes into one folder in game layout.
Uses the record reader and the checks of install14.py."""
import sys,os,re,struct,shutil,hashlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import install14 as I; from install14 import cff,recs,has,OUT
A={264:{1:'Repair_Cast',2:'Repair_Beam',3:'Repair_Hit'},263:{1:'Arc_Cast',2:'Arc_Bolt',3:'Arc_Hit'},259:{6:'Slam_Start',3:'Slam_Hit',5:'Slam_Impact'},152:{1:'Sun_Cast',2:'Sun_Release',3:'Sun_Hit',5:'Sun_Beam'}}
PATH=re.compile(rb'(?s)([\x01-\x07])(.\x00\x00\x00)(base/gfx/effects/\w+\.xml)')
def edit(d):
    R=recs(d)
    for i in sorted(A,key=lambda i:-R[i][0]):
        s,e=R[i]; n=0
        def f(m):
            nonlocal n; sl=m[1][0]; assert struct.unpack('<I',m[2])[0]==len(m[3])
            if sl not in A[i]: return m[0]
            n+=1; q=f'base/gfx/effects/Effect_RealmFx_{A[i][sl]}.xml'.encode(); return m[1]+struct.pack('<I',len(q))+q
        r=PATH.sub(f,d[s:e]); assert n==len(A[i]),(i,n); d=d[:s]+r+d[e:]
    return d
if __name__=='__main__':
    src,out=sys.argv[1:]; [os.makedirs(out+'/'+p,exist_ok=True) for p in('base/gfx/effects','base/data')]; hdr,b=cff.load(src); t=cff.table(b,9002); old=bytes(t); t[:]=edit(old); dst=out+'/base/data/GameData.cff'; cff.save(dst,hdr,b)
    h2,b2=cff.load(dst); _,b1=cff.load(src); assert h2==hdr and len(b1)==len(b2); T=[x[0][0] for x,y in zip(b1,b2) if bytes(x[1])!=bytes(y[1])]; print('changed tables',T); assert T==[9002]
    n=bytes(cff.table(b2,9002)); Ro,Rn=recs(old),recs(n); assert list(Ro)==list(Rn) and old[:4]==n[:4]; C=[i for i in Rn if n[slice(*Rn[i])]!=old[slice(*Ro[i])]]; print('changed abilities',C); assert sorted(C)==sorted(A)
    st=lambda r:PATH.sub(b'',r); assert all(st(n[slice(*Rn[i])])==st(old[slice(*Ro[i])]) for i in Rn); print('numbers of every ability unchanged')
    F=sorted(f for f in os.listdir(OUT+'/fx16') if not f.endswith('.png')); [shutil.copyfile(OUT+'/fx16/'+f,out+'/base/gfx/effects/'+f) for f in F]
    used={x.decode() for x in re.findall(rb'(Effect_RealmFx_\w+\.xml)',n)}; X=''.join(open(OUT+'/fx16/'+f,encoding='latin1').read() for f in F if f.endswith('.xml')); res=set(re.findall(r'resource="([^"]*RealmFx[^"]*)"',X)); print('effects without file',used-set(F),'unused',{f for f in F if f.endswith('.xml')}-used,'pictures/meshes missing',res-set(F),'unused',{f for f in F if f[:2] in('ME','BB','DE')}-res)
    L=['base/data/GameData.cff']+['base/gfx/effects/'+f for f in F]; open(out+'/../files.txt','w').write('\n'.join(L)+'\n'); open(out+'/../sums.txt','w').write(''.join(hashlib.md5(open(out+'/'+f,'rb').read()).hexdigest()+'  '+f+'\n' for f in L)); print(len(L),'files',sum(os.path.getsize(out+'/'+f) for f in L)/1e6,'MB')
