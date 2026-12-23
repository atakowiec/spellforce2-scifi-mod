"""Realm Titan (unit 80) as Living Star: files and one record in GameData.cff.  install7.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK=sys.argv[1:3]; U='living_star'; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'; X_=OUT+'/titan'; B='base/gfx/buildings/realm/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
cp=lambda src,rel:put(rel,rd(src))
for f in sorted(os.listdir(X_)):
    if f.endswith(('.drs','.dds','.ska')): cp(f'{X_}/{f}',F+f)
for d_,t_ in((OUT+'/fx7',FX_),(OUT+'/snd7',W)): [cp(f'{d_}/{f}',t_+f) for f in sorted(os.listdir(d_))]
cp(OUT+'/icons/icon_unit_realm_titan_up.tga',I+'icon_unit_realm_titan_up.tga'); TI=E0+'/titan/'; O='figure_human_titan'; DN='figure_realm_livingstar'
a=rd(TI+O+'.ams').decode(); assert a.count('yOffset="5.76"')==1; a=a.replace(O+'_',DN+'_').replace('yOffset="5.76"','yOffset="6.0"'); have={f for f in os.listdir(X_) if f.endswith('.ska')}; use=set(re.findall(DN+r'_\w+\.ska',a)); assert use<=have,(use-have); print('clips not used by the list:',have-use); put(F+DN+'.ams',a.encode())
V=lambda n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}realm_star_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
s=rd(TI+O+'.xml').decode().replace(O+'_',DN+'_')
for pat,n,k in((r'base/sound/09_combat/unit_realmtitan_att\d\.wav','swing',4),(r'base/sound/09_combat/unit_realmtitan_hit\d\.wav','hit',4),(r'base/sound/09_combat/unit_realmtitan_die\d\.wav','die',1),(r'base/sound/02_units/step_wings_large\d\.wav','wing',4),(r'base/sound/02_units/step_beast_large\d\.wav','step',4)): s,c_=re.subn(r'(\s*<variant weight="\d+">'+pat+r'</variant>)+',lambda m:V(n,k),s); assert c_>0,pat; print(n,c_)
def an(clip,ts,n,k,vol): return f'    <animation fn="./{F}{DN}_{clip}.ska" minFalloff="10" maxFalloff="80" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>' for t in ts)+'\r\n    </animation>\r\n'
new_=[('special_cast',.02,'charge',1),('special_resolve',.003,'slam',2)]
for clip,t,n,k in new_:
    if f'{DN}_{clip}.ska' in s: s,c_=re.subn(r'(<animation fn="[^"]*'+DN+'_'+clip+r'\.ska"[^>]*>)',lambda m:m[1]+f'\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>',s); assert c_==1
    else: s=s.replace('</characterSoundSet>',an(clip,(t,),n,k,.97)+'</characterSoundSet>')
q=re.search(r'<animation fn="[^"]*'+DN+r'_attackspecial\.ska".*?</animation>',s,re.S)[0]; s=s.replace(q,q.replace('</animation>',f'    <keyframe time="0.745">{V("slam",2)}\r\n        </keyframe>\r\n    </animation>'))
put(f'base/sound/{DN}.xml',s.encode())
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts,names):
    r=old[u]; k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; print(' was',struct.unpack_from('<H',r,j+4)[0],r[j+10:j+10+struct.unpack_from('<I',r,j+6)[0]].decode()); j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
    for o,n in names: r=swap(r,o,n)
    return r
NB=(52,FX_+'Effect_NoEffect_NoSound.xml'); X=lambda n:FX_+f'Effect_RealmTitan_{n}.xml'; BL=F+'weapon_realm_starblade'
new={80:edit(80,[(5,F+DN),(5,X('Star')),(8,BL),(8,X('BladeR')),(7,BL),(7,X('BladeL')),NB],[(F+O,F+DN),(f'base/sound/{O}.xml',f'base/sound/{DN}.xml')])}
for i,s,e in reversed(cff.unit_records(tab)):
    if i in new: tab[s:e]=new[i]
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0] in(9006,9008))
t2=cff.table(b2,9006); n2={i:bytes(t2[s:e]) for i,s,e in cff.unit_records(t2)}; assert list(n2)==list(old); print('changed records',[i for i in n2 if n2[i]!=old[i]])
for u in new: print(u,re.findall(r'base/[\x20-\x7e]+?(?=[^\x20-\x7e.])',n2[u].decode('latin1')))
allf=[os.path.relpath(os.path.join(d,f),f'{PK}/{U}') for d,_,fs in os.walk(f'{PK}/{U}') for f in fs]; pk={x.lower() for x in allf}; print(len(pk),'files',sum(os.path.getsize(f'{PK}/{U}/{x}') for x in allf)//1024,'KB')
for f in allf:
    if f.endswith(('.xml','.ams')):
        for r in set(re.findall(r'base/[\w/.]+\.\w+',rd(f'{PK}/{U}/{f}').decode('latin1'))):
            if 'realm' in r.lower() and r.lower() not in pk: print('MISSING',f,r)
