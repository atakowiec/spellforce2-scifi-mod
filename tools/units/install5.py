"""Magma dwarves (units 77, 78, 79) and dwarven buildings: collects the files and edits only these records plus five torch paths in table 9008.  install5.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK=sys.argv[1:3]; U='magma_dwarves'; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'; X_=OUT+'/magma'; B='base/gfx/buildings/realm/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
cp=lambda src,rel:put(rel,rd(src))
for f in sorted(os.listdir(X_)):
    if f.endswith(('.drs','.dds','.ska')): cp(f'{X_}/{f}',F+f)
for d,t in((X_+'/fx',FX_),(OUT+'/fx5',FX_),(OUT+'/snd5',W),(OUT+'/mbuild',B),(OUT+'/bfix',B)):
    for f in sorted(os.listdir(d)): cp(f'{d}/{f}',t+f)
E_=lambda n:f'{E0}/dwarf_{n}/'
for n in('defender','elite','onager'): cp(f'{OUT}/icons/icon_unit_realm_dwarven_{n}_up.tga',I+f'icon_unit_realm_dwarven_{n}_up.tga')
D1,D2,D3='figure_realm_magmadefender','figure_realm_magmaelite','figure_realm_magmamortar'
put(F+D1+'.ams',rd(E_('defender')+'figure_dwarf_defender.ams')); put(F+D2+'.ams',rd(E_('elite')+'figure_dwarf_elite.ams'))      # all original clips
a=rd(E_('onager')+'figure_dwarf_onager.ams').decode(); assert a.count('yOffset="2.73"')==1; put(F+D3+'.ams',a.replace('figure_dwarf_onager_',D3+'_').replace('yOffset="2.73"','yOffset="3.15"').encode())
V=lambda n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}realm_magma_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
def sset(n,out,att):
    s=rd(E_(n)+f'figure_dwarf_{n}.xml').decode()
    for o,new,k,c_ in(('att',att,4,3),('hit','hit',4,3),('die','crumble',2,1)): s,c=re.subn(r'(\s*<variant weight="\d+">base/sound/09_combat/unit_'+n+'_'+o+r'\d\.wav</variant>)+',lambda m:V(new,k),s); assert c==c_,(n,o,c)
    put(f'base/sound/{out}.xml',s.encode())
sset('defender',D1,'hammer'); sset('elite',D2,'saw')
def an(clip,t,n,k,vol,near,far): return f'    <animation fn="./{F}{D3}_{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>\r\n    </animation>\r\n'
put(f'base/sound/{D3}.xml',('<characterSoundSet version="2">\r\n'+an('aim',.33,'charge',2,.75,9,58)+an('hit1',.0025,'metal',3,.9,9,58)+an('hit2',.0024,'metal',3,.9,9,58)+an('run',.004,'treads',1,.50,3,53)+an('shoot',.007,'mortar',4,.98,9,78)+'</characterSoundSet>\r\n').encode())
put(S4+'effect_realm_magma_boulder.xml',('<fxSoundSet>\r\n'+''.join(f'  <variant weight="50">{W}realm_magma_boulder{i}.wav</variant>\r\n' for i in(1,2))+'</fxSoundSet>\r\n').encode())
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts,names):
    r=old[u]; k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; print(' was',struct.unpack_from('<H',r,j+4)[0],r[j+10:j+10+struct.unpack_from('<I',r,j+6)[0]].decode()); j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
    for o,n in names: r=swap(r,o,n)
    return r
NB=(52,FX_+'Effect_NoEffect_NoSound.xml'); nm=lambda o,so,n:[(F+o,F+n),(f'base/sound/{so}.xml',f'base/sound/{n}.xml')]; X=lambda n:FX_+f'Effect_RealmMagma_{n}.xml'; G=F+'weapon_realm_magma'
new={77:edit(77,[(5,F+D1),(5,X('DefenderAura')),(8,G+'hammer'),(8,X('Hammer')),(10,G+'shield'),NB],nm('figure_dwarf_defender','figure_dwarf_defender',D1)),
     78:edit(78,[(5,F+D2),(5,X('EliteAura')),(7,G+'saw'),(7,X('SawL')),(8,G+'saw'),(8,X('SawR')),NB],nm('figure_dwarf_elite','figure_dwarf_elite',D2)),
     79:edit(79,[(5,F+D3),(5,X('MortarAura')),(16,X('Boulder')),(24,F+D3+'_die'),NB],nm('figure_dwarf_onager','figure_dwarf_catapult',D3))}
o=bytes.fromhex('508d173de3a533400e2db2be'); assert new[79].count(o)==1; new[79]=new[79].replace(o,struct.pack('<3f',0.,2.77,-.66))        # shots leave the mortar's mouth
t8=cff.table(blocks,9008); T0=b'base/gfx/effects/Effect_Building_Torch.xml'
for main,fx in(('building_realm_dwarven_forge_main','Effect_RealmDwarf_Lava.xml'),('building_realm_warrior_guild_main','Effect_RealmDwarf_Lava.xml'),('building_realm_elvenfortress_main','Effect_RealmCrystal_Lamp.xml'),('building_realm_elf_elen_shrine_main','Effect_RealmCrystal_Lamp.xml')):
    i=bytes(t8).lower().index(main.encode()); j=bytes(t8).index(T0,i); k=bytes(t8).lower().find(b'_main',i+len(main)); assert j<k and j-i<1100 and t8[j-10:j-4][4]==0x2a and struct.unpack_from('<I',t8,j-4)[0]==len(T0),(main,i,j,k); p=(FX_+fx).encode(); t8[j-4:j+len(T0)]=struct.pack('<I',len(p))+p; print('9008',main,'->',fx)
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
