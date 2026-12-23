"""Robot knight (unit 71) and hover gunship (unit 73): collects the files and edits only these two records.  install3.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK=sys.argv[1:3]; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'
K,G='robot_paladin','hover_gunship'
for x in(K,G,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(u,rel,data):
    p=f'{PK}/{u}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
def cp(u,src,rel): put(u,rel,rd(src))
for u,d,ns in((K,'knight',('figure_realm_cyberpaladin','weapon_realm_longsaber','weapon_realm_kiteshield')),(G,'gunship',('figure_realm_hovergunship','weapon_realm_arccoil'))):
    for n in ns:
        for e in('.drs','_col.dds','_spec.dds'): cp(u,f'{OUT}/{d}/{n}{e}',F+n+e)
P='figure_realm_hovergunship'; CL=sorted(f for f in os.listdir(OUT+'/gunship') if f.endswith('.ska') and 'walk' not in f)
for f in CL: cp(G,f'{OUT}/gunship/{f}',F+f)
put(K,F+'figure_realm_cyberpaladin.ams',rd(E0+'/paladin/figure_human_paladin.ams'))
a=rd(E0+'/mage/figure_human_mage.ams').decode().replace('figure_human_mage',P); assert {x.split('/')[-1] for x in re.findall(r'>\./([^<]*\.ska)',a)}==set(CL)
def bone(a,slot,b):
    a,c=re.subn(r'(<slot name="'+slot+r'">\s*<link [^>]*bone=")[^"]*',lambda m:m[1]+b,a); assert c==1,slot; return a
for s,b in(('LeftHand','Fig_shoulder_l'),('SpellCastEye_R','Fig_lower_arm_l'),('SpellCastEye_L','Fig_palm_l'),('SpellCastHand_L','Fig_palm_r'),('SpellHit','AFig_animal_spine_3')): a=bone(a,s,b+'_tskel_a')
assert a.count('yOffset="2.12"')==1; put(G,F+P+'.ams',a.replace('yOffset="2.12"','yOffset="1.55"').encode())
V=lambda fs:''.join(f'\r\n            <variant weight="{w}">{p}</variant>' for p,w in fs)
s=rd(E0+'/paladin/figure_human_paladin.xml').decode()
s,c=re.subn(r'(\s*<variant weight="25">base/sound/09_combat/unit_paladin_att\d\.wav</variant>)+',V([(W+f'realm_blade_swing{i}.wav',25) for i in range(1,5)]).replace('\\','\\\\'),s); assert c==3
s=s.replace('base/sound/02_units/unit_horse_die.wav',W+'realm_horse_shutdown.wav')
for i in range(1,6): s=s.replace(f'base/sound/02_units/unit_horse_idle{i}.wav',W+f'realm_horse_servo{(i-1)%3+1}.wav')
put(K,'base/sound/figure_realm_cyberpaladin.xml',s.encode())
def an(clip,keys,vol,near,far): return f'    <animation fn="./{F}{P}_{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">'+V(v)+'\r\n        </keyframe>' for t,v in keys)+'\r\n    </animation>\r\n'
hv=[(W+f'realm_gunship_hover{i}.wav',w) for i,w in((1,34),(2,33),(3,33))]; zp=[(W+f'realm_gunship_zap{i}.wav',25) for i in range(1,5)]; ht=[(W+f'realm_tank_hit{i}.wav',w) for i,w in((1,34),(2,33),(3,33))]
t='<characterSoundSet version="2">\r\n'+''.join(an(f'attack{i}',[(0,hv),(.435,zp),(.52,hv)],.90,8,57) for i in(1,2))+an('cast',[(0,[(W+'realm_gunship_charge.wav',100)])],.8,8,57)+''.join(an(f'hit{i}',[(0,ht)],.67,8,57) for i in(1,2,3))+''.join(an(c,[(q,hv) for q in(0,.25,.5,.75)],.40,2,47) for c in('idle','idlespecial','run'))+an('resolve',[(0,hv)],.5,2,47)+'</characterSoundSet>\r\n'
put(G,'base/sound/figure_realm_hovergunship.xml',t.encode()); put(G,S4+'effect_realm_gunship_death.xml',f'<fxSoundSet>\r\n  <variant weight="100">{W}realm_tank_explode.wav</variant>\r\n</fxSoundSet>\r\n'.encode())
for f in sorted(os.listdir(OUT+'/snd3')): cp(K if 'horse' in f else G,f'{OUT}/snd3/{f}',W+f)
cp(K,OUT+'/fx2/Effect_RealmPaladin_Glow.xml',FX_+'Effect_RealmPaladin_Glow.xml'); [cp(G,f'{OUT}/fx2/{f}',FX_+f) for f in('Effect_RealmGunship_Coil.xml','Effect_RealmGunship_Death.xml')]
cp(K,OUT+'/icons/icon_unit_realm_paladin_up.tga',I+'icon_unit_realm_paladin_up.tga'); cp(G,OUT+'/icons/icon_unit_realm_mage_up.tga',I+'icon_unit_realm_mage_up.tga')
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts,names):
    r=old[u]; k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; print(' was',struct.unpack_from('<H',r,j+4)[0],r[j+10:j+10+struct.unpack_from('<I',r,j+6)[0]].decode()); j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
    for o,n in names: r=swap(r,o,n)
    return r
new={71:edit(71,[(5,F+'figure_realm_cyberpaladin'),(8,F+'weapon_realm_longsaber'),(10,F+'weapon_realm_kiteshield'),(8,FX_+'Effect_RealmPaladin_Glow.xml')],[(F+'figure_human_paladin',F+'figure_realm_cyberpaladin'),('base/sound/figure_human_paladin.xml','base/sound/figure_realm_cyberpaladin.xml')]),
     73:edit(73,[(5,F+P),(8,F+'weapon_realm_arccoil'),(8,FX_+'Effect_RealmGunship_Coil.xml'),(52,FX_+'Effect_NoEffect_NoSound.xml'),(53,FX_+'Effect_RealmGunship_Death.xml')],[(F+'figure_human_mage',F+P),('base/sound/figure_human_mage.xml','base/sound/figure_realm_hovergunship.xml')])}
for i,s,e in reversed(cff.unit_records(tab)):
    if i in new: tab[s:e]=new[i]
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks))
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0]==9006)
t2=cff.table(b2,9006); n2={i:bytes(t2[s:e]) for i,s,e in cff.unit_records(t2)}; assert list(n2)==list(old); print('changed records',[i for i in n2 if n2[i]!=old[i]])
for u in new: print(u,re.findall(r'base/[\x20-\x7e]+?(?=[^\x20-\x7e.])',n2[u].decode('latin1')))
pk={os.path.relpath(os.path.join(d,f),f'{PK}/{u}').lower() for u in(K,G) for d,_,fs in os.walk(f'{PK}/{u}') for f in fs}; print(len(pk),'files')
have={x.lower() for x in open('/tmp/live.txt').read().split()} if os.path.exists('/tmp/live.txt') else set()
for u in(K,G):
    for d,_,fs in os.walk(f'{PK}/{u}'):
        for f in fs:
            if f.endswith(('.xml','.ams')):
                for r in set(re.findall(r'base/[\w/.]+\.\w+',rd(d+'/'+f).decode('latin1'))):
                    if r.lower() not in pk and 'realm' in r and r.lower() not in have: print('NEEDS',f,r)
