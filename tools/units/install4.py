"""Crystal elves (units 74 treant, 75 ranger, 76 druid): collects the files and edits only these three records.  install4.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK=sys.argv[1:3]; U='crystal_elves'; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'; X_=OUT+'/elves'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
cp=lambda src,rel:put(rel,rd(src))
for f in sorted(os.listdir(X_)):
    if f.endswith(('.drs','.dds','.ska')): cp(f'{X_}/{f}',F+f)
for f in sorted(os.listdir(X_+'/fx')): cp(f'{X_}/fx/{f}',FX_+f)
for f in sorted(os.listdir(OUT+'/fx3')): cp(f'{OUT}/fx3/{f}',FX_+f)
for f in sorted(os.listdir(OUT+'/snd4')): cp(f'{OUT}/snd4/{f}',W+f)
for n in('archer','druid','treant'): cp(f'{OUT}/icons/icon_unit_realm_elven_{n}_up.tga',I+f'icon_unit_realm_elven_{n}_up.tga')
put(F+'figure_realm_crystalranger.ams',rd(E0+'/archer/figure_elf_archer.ams'))                                   # keeps all original clips
for u in('druid','treant'):
    a=rd(f'{E0}/{u}/figure_elf_{u}.ams').decode().replace(f'figure_elf_{u}_',f'figure_realm_crystal{u}_'); put(F+f'figure_realm_crystal{u}.ams',a.encode())
V=lambda n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}realm_crystal_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
def an(clip,key,n,k,vol,near,far): keys=key if isinstance(key,tuple) else(key,); return f'    <animation fn="./{F}{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>' for t in keys)+'\r\n    </animation>\r\n'
s=rd(E0+'/archer/figure_elf_ranger.xml').decode(); s,c=re.subn(r'(\s*<variant weight="\d+">base/sound/09_combat/unit_ranger_hit\d\.wav</variant>)+',V('hit',4),s); assert c==3; s,c=re.subn(r'(\s*<variant weight="\d+">base/sound/09_combat/unit_ranger_die\d\.wav</variant>)+',V('shatter',2),s); assert c==1; put('base/sound/figure_realm_crystalranger.xml',s.encode())
wrap=lambda b:('<characterSoundSet version="2">\r\n'+''.join(b)+'</characterSoundSet>\r\n').encode()
P='figure_realm_crystaldruid_'; put('base/sound/figure_realm_crystaldruid.xml',wrap([an(P+'attack1',.40,'swing',4,.9,8,57),an(P+'die',.004,'shatter',2,.97,8,57)]+[an(P+f'hit{i}',0,'hit',4,.9,8,57) for i in(1,2,3)]+[an(P+c,.02,'shimmer',3,.35,2,40) for c in('idle','idlewar','run','walk')]+[an(P+'cast',.02,'shimmer',3,.8,6,50)]))
P='figure_realm_crystaltreant_'; put('base/sound/figure_realm_crystaltreant.xml',wrap([an(P+c,t,'smash',3,.98,9,58) for c,t in(('attackleft',.40),('attackright',.39),('attackspecial',.50))]+[an(P+'die',.004,'giant_fall',1,.98,9,58)]+[an(P+f'hit{i}',0,'hit',4,.95,9,58) for i in(1,2,3)]+[an(P+'idlespecial',.338,'groan',1,.6,6,48),an(P+'walk',(.0218182,.508364),'step',4,.58,7,53)]))
put(S4+'effect_realm_crystal_arrow.xml',('<fxSoundSet>\r\n'+''.join(f'  <variant weight="25">{W}realm_crystal_shot{i}.wav</variant>\r\n' for i in range(1,5))+'</fxSoundSet>\r\n').encode())
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts,names):
    r=old[u]; k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; print(' was',struct.unpack_from('<H',r,j+4)[0],r[j+10:j+10+struct.unpack_from('<I',r,j+6)[0]].decode()); j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
    for o,n in names: r=swap(r,o,n)
    return r
NB=(52,FX_+'Effect_NoEffect_NoSound.xml'); nm=lambda o,so,n:[(F+o,F+n),(f'base/sound/{so}.xml',f'base/sound/{n}.xml')]; T,R_,D_='figure_realm_crystaltreant','figure_realm_crystalranger','figure_realm_crystaldruid'
new={74:edit(74,[(5,F+T),(5,FX_+'Effect_RealmCrystal_Heart.xml'),NB],nm('figure_elf_treant','figure_elf_treant',T)),
     75:edit(75,[(5,F+R_),(7,F+'weapon_realm_crystalbow'),(7,FX_+'Effect_RealmCrystal_Bow.xml'),(16,FX_+'Effect_RealmCrystal_Arrow.xml'),NB],nm('figure_elf_archer','figure_elf_ranger',R_)),
     76:edit(76,[(5,F+D_),(8,F+'weapon_realm_crystalstaff'),(8,FX_+'Effect_RealmCrystal_Staff.xml'),NB],nm('figure_elf_druid','figure_elf_druid',D_))}
for i,s,e in reversed(cff.unit_records(tab)):
    if i in new: tab[s:e]=new[i]
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0]==9006)
t2=cff.table(b2,9006); n2={i:bytes(t2[s:e]) for i,s,e in cff.unit_records(t2)}; assert list(n2)==list(old); print('changed records',[i for i in n2 if n2[i]!=old[i]])
for u in new: print(u,re.findall(r'base/[\x20-\x7e]+?(?=[^\x20-\x7e.])',n2[u].decode('latin1')))
allf=[os.path.relpath(os.path.join(d,f),f'{PK}/{U}') for d,_,fs in os.walk(f'{PK}/{U}') for f in fs]; pk={x.lower() for x in allf}; print(len(pk),'files',sum(os.path.getsize(f'{PK}/{U}/{x}') for x in allf)//1024,'KB')
for f in allf:
    if f.endswith(('.xml','.ams')):
        for r in set(re.findall(r'base/[\w/.]+\.\w+',rd(f'{PK}/{U}/{f}').decode('latin1'))):
            if 'realm' in r.lower() and r.lower() not in pk: print('MISSING',f,r)
