"""install14.py <current GameData.cff> <output folder>: Pact abilities (table 9002) get their own effect files, everything goes into one folder in game layout."""
import sys,os,re,struct,shutil,hashlib; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib')]; import cff; from cfg import OUT
A={158:{1:'Oracle_Cast',2:'Oracle_Resolve',3:'Void_Hit'},102:{2:'Spire_Resolve',3:'Spire_Hit'},176:{2:'SpirePlus_Resolve',3:'SpirePlus_Hit'},175:{2:'Gaze_Resolve',3:'Gaze_Hit',7:'Gaze_Flight'},153:{1:'Herald_Cast',2:'Herald_Resolve',3:'Herald_Hit'},
 257:{1:'Soul_Cast',2:'Soul_Resolve',3:'Soul_Hit'},267:{1:'Raise_Cast',2:'Raise_Resolve',3:'Raise_Hit'},268:{1:'Frost_Cast',2:'Frost_Resolve',3:'Frost_Hit'},157:{1:'Ember_Cast',2:'Ember_Resolve',3:'Ember_Hit',7:'Ember_Flight'},163:{1:'Rift_Cast',2:'Rift_Resolve',3:'Rift_Open'},
 115:{6:'Reaper_Start',3:'Reaper_Hit'},117:{6:'Wing_Start',3:'Wing_Hit'},116:{6:'Devourer_Start',5:'Devourer_Impact'}}
HD=re.compile(rb'(?s)[\x00-\x05](.[\x00-\x01]\x00\x00)[\x01-\x03][\x01-\x03].{2}\xe8\x03\x00\x00')
def recs(d): H=[(m.start(),struct.unpack('<I',m[1])[0]) for m in HD.finditer(d)]; return {i:(s,(H[k+1][0] if k+1<len(H) else len(d))) for k,(s,i) in enumerate(H)}
def edit(d):
    R=recs(d)
    for i in sorted(A,key=lambda i:-R[i][0]):
        s,e=R[i]; r=d[s:e]; n=0
        def f(m):
            nonlocal n; sl=m[1][0]
            if sl not in A[i]: return m[0]
            assert struct.unpack('<I',m[2])[0]==len(m[3]); n+=1; q=f'base/gfx/effects/Effect_PactFx_{A[i][sl]}.xml'.encode(); return m[1]+struct.pack('<I',len(q))+q
        r=re.sub(rb'(?s)([\x01-\x07])(.\x00\x00\x00)(base/gfx/effects/\w+\.xml)',f,r); assert n==len(A[i]),(i,n); d=d[:s]+r+d[e:]
    return d
def has(q,x):
    try: return cff.table(q,x) is not None
    except Exception: return False
if __name__=='__main__':
    src,out=sys.argv[1:]; os.makedirs(out+'/base/gfx/effects',exist_ok=True); os.makedirs(out+'/base/data',exist_ok=True); hdr,b=cff.load(src); t=cff.table(b,9002); old=bytes(t); t[:]=edit(old); dst=out+'/base/data/GameData.cff'; cff.save(dst,hdr,b)
    h2,b2=cff.load(dst); _,b1=cff.load(src); assert h2==hdr and len(b1)==len(b2); T=[x for x in range(9000,9100) if has(b1,x) and bytes(cff.table(b1,x))!=bytes(cff.table(b2,x))]; print('changed tables',T); assert T==[9002]
    n=bytes(cff.table(b2,9002)); Ro,Rn=recs(old),recs(n); assert list(Ro)==list(Rn); print('changed abilities',[i for i in Rn if n[slice(*Rn[i])]!=old[slice(*Ro[i])]]); st=lambda r:re.sub(rb'(?s).\x00\x00\x00base/gfx/effects/\w+\.xml',b'',r); assert all(st(n[slice(*Rn[i])])==st(old[slice(*Ro[i])]) for i in Rn); assert old[:4]==n[:4]; print('numbers of every ability unchanged')
    used={x.decode() for x in re.findall(rb'(Effect_PactFx_\w+\.xml)',n)}; have=set()
    for f in sorted(os.listdir(OUT+'/fx14')):
        if f.endswith('.png'): continue
        shutil.copyfile(OUT+'/fx14/'+f,out+'/base/gfx/effects/'+f); have.add(f)
    x=''.join(open(OUT+'/fx14/'+f,encoding='latin1').read() for f in have if f.endswith('.xml')); res=set(re.findall(r'resource="([^"]*PactFx[^"]*)"',x)); print('effects without file',used-have,'unused',{f for f in have if f.endswith('.xml')}-used,'pictures/meshes missing',res-have,'unused',{f for f in have if f[:2] in('ME','BB','DE')}-res)
    F=['base/data/GameData.cff']+['base/gfx/effects/'+f for f in sorted(have)]; open(out+'/../files.txt','w').write('\n'.join(F)+'\n'); open(out+'/../sums.txt','w').write(''.join(hashlib.md5(open(out+'/'+f,'rb').read()).hexdigest()+'  '+f+'\n' for f in F)); print(len(F),'files')
