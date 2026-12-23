"""Collects both units into a game-relative folder tree and edits their records in GameData.cff (units 81 and 72 only)."""
from cfg import *; import re,struct,shutil,hashlib,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read()
E0=os.path.join(HERE,'..','..','extracted'); SRC=sys.argv[1]; PK=sys.argv[2]; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'
for x in ('blade_trooper','missile_tank','data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(u,rel,data):
    p=f'{PK}/{u}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
def cp(u,src,rel): put(u,rel,rd(src))
B,T='blade_trooper','missile_tank'
for n in ('figure_realm_bladetrooper','weapon_realm_energyblade','weapon_realm_energybuckler'):
    for e in ('.drs','_col.dds','_spec.dds'): cp(B,f'{OUT}/soldier/{n}{e}',F+n+e)
for n in ('figure_realm_missiletank','weapon_realm_missilepod'):
    for e in ('.drs','_col.dds','_spec.dds'): cp(T,f'{OUT}/tank/{n}{e}',F+n+e)
CL=sorted(f for f in os.listdir(OUT+'/tank') if f.endswith('.ska'))
for f in CL: cp(T,f'{OUT}/tank/{f}',F+f)
# action lists
put(B,F+'figure_realm_bladetrooper.ams',rd(E0+'/guard/figure_human_guard.ams'))
a=rd(E0+'/mounted/figure_human_mounted_crossbowman.ams').decode().replace('figure_human_mounted_crossbowman','figure_realm_missiletank')
a=re.sub(r'\s*<variant weight="20">[^<]*idlespecial2\.ska</variant>','',a).replace('<variant weight="60">','<variant weight="80">').replace('distance="8"','distance="3.6"').replace('distance="2.3"','distance="3.6"').replace('yOffset="3.33"','yOffset="2.75"')
assert {x.split('/')[-1] for x in re.findall(r'>\./([^<]*\.ska)',a)}==set(CL),(set(CL)); put(T,F+'figure_realm_missiletank.ams',a.encode())
# sounds
s=rd(E0+'/guard/figure_human_soldier.xml').decode()
def swing(m): return re.sub(r'(<keyframe[^>]*>).*?(\s*</keyframe>)',lambda k:k[1]+''.join(f'\r\n            <variant weight="25">{W}realm_blade_swing{i}.wav</variant>' for i in range(1,5))+k[2],m[0],flags=re.S)
s,c=re.subn(r'<animation fn="[^"]*attack[^"]*".*?</animation>',swing,s,flags=re.S); assert c==3 and s.count('realm_blade_swing')==12
put(B,'base/sound/figure_realm_bladetrooper.xml',s.encode())
def an(clip,keys,vol,near,far): return f'    <animation fn="./{F}figure_realm_missiletank_{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">\r\n'+''.join(f'        <keyframe time="{t}">\r\n'+''.join(f'            <variant weight="{w}">{p}</variant>\r\n' for p,w in v)+'        </keyframe>\r\n' for t,v in keys)+'    </animation>\r\n'
hit=[(W+f'realm_tank_hit{i}.wav',w) for i,w in((1,33),(2,33),(3,34))]
t='<characterSoundSet version="2">\r\n'+an('die',[(0,[(W+'realm_tank_explode.wav',100)])],0.97,8,57)+''.join(an(f'hit{i}',[(0,hit)],0.67,8,57) for i in(1,2,3))+an('run',[(0.1,[(W+'realm_tank_run.wav',100)])],0.45,2,47)+an('walk',[(0.1,[(W+'realm_tank_walk.wav',100)])],0.45,2,47)+'</characterSoundSet>\r\n'
put(T,'base/sound/figure_realm_missiletank.xml',t.encode())
put(T,S4+'effect_realm_tank_launch.xml',('<fxSoundSet>\r\n'+''.join(f'  <variant weight="{w}">{W}realm_missile_launch{i}.wav</variant>\r\n' for i,w in((1,34),(2,33),(3,33)))+'</fxSoundSet>\r\n').encode())
for f in sorted(os.listdir(OUT+'/snd')): cp(B if 'blade' in f else T,f'{OUT}/snd/{f}',W+f)
cp(B,OUT+'/fx/Effect_RealmBlade_Glow.xml',FX_+'Effect_RealmBlade_Glow.xml')
for f in ('Effect_RealmTank_Missile.xml','Effect_RealmTank_Exhaust.xml','ME_RealmTank_Missile.drs','TX_RealmTank_Missile_col.dds','TX_RealmTank_Missile_spec.dds'): cp(T,f'{OUT}/fx/{f}',FX_+f)
I='base/gfx/ui/icon/units/realm/'
cp(B,OUT+'/icons/icon_unit_realm_guard_up.tga',I+'icon_unit_realm_guard_up.tga'); cp(T,OUT+'/icons/icon_unit_realm_mounted_crossbowman_up.tga',I+'icon_unit_realm_mounted_crossbowman_up.tga')
# database
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,strings,parts):
    r=old[u]
    for o,n in strings: r=swap(r,o,n)
    m=re.search(re.escape(struct.pack('<IH',u,5)),r); k=m.start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    return r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
new={81:edit(81,[],[(5,F+'figure_realm_bladetrooper'),(8,F+'weapon_realm_energyblade'),(10,F+'weapon_realm_energybuckler'),(8,FX_+'Effect_RealmBlade_Glow.xml')]),
     72:edit(72,[],[(5,F+'figure_realm_missiletank'),(8,F+'weapon_realm_missilepod'),(16,FX_+'Effect_RealmTank_Missile.xml'),(5,FX_+'Effect_RealmTank_Exhaust.xml'),(52,FX_+'Effect_NoEffect_NoSound.xml')])}
new[81]=swap(swap(new[81],F+'figure_human_guard',F+'figure_realm_bladetrooper'),'base/sound/figure_human_soldier.xml','base/sound/figure_realm_bladetrooper.xml') if new[81].count(L(F+'figure_human_guard'))==1 else 1/0
new[72]=swap(swap(new[72],F+'figure_human_mounted_crossbowman',F+'figure_realm_missiletank'),'base/sound/figure_human_mounted_crossbowman.xml','base/sound/figure_realm_missiletank.xml')
o=bytes.fromhex('0000803e128320400ad7233d'); assert new[72].count(o)==1; new[72]=new[72].replace(o,struct.pack('<3f',.36,1.85,.30))
for i,s,e in reversed(cff.unit_records(tab)):
    if i in new: tab[s:e]=new[i]
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0]==9006)
t2=cff.table(b2,9006); n2={i:bytes(t2[s:e]) for i,s,e in cff.unit_records(t2)}; assert list(n2)==list(old); print('changed records',[i for i in n2 if n2[i]!=old[i]])
for u in (81,72): print(u,re.findall(r'base/[\x20-\x7e]+?(?=[^\x20-\x7e.])',n2[u].decode('latin1')))
# every loose path that the new files mention must be in the package or be an original
pk={os.path.relpath(os.path.join(d,f),f'{PK}/{u}').lower() for u in(B,T) for d,_,fs in os.walk(f'{PK}/{u}') for f in fs}; print(len(pk),'files')
for u in(B,T):
    for d,_,fs in os.walk(f'{PK}/{u}'):
        for f in fs:
            if f.endswith(('.xml','.ams')):
                for r in set(re.findall(r'base/[\w/.]+\.\w+',rd(d+'/'+f).decode('latin1'))):
                    if r.lower() not in pk and 'realm' in r: print('MISSING',f,r)
