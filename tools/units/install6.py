"""Craftsman (unit 69) as builder drone: files, workertools.xml (tools per race) and one record in GameData.cff.  install6.py <source GameData.cff> <output folder>"""
from cfg import *; import re,struct,shutil,sys; import xml.dom.minidom as MD
sys.path.insert(0,LIB); import cff
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,PK=sys.argv[1:3]; U='builder_drone'; F='base/gfx/figures/fraction_1/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; S4='base/sound/04_spells/'; I='base/gfx/ui/icon/units/realm/'; X_=OUT+'/drone'; B='base/gfx/buildings/realm/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
cp=lambda src,rel:put(rel,rd(src))
for f in sorted(os.listdir(X_)):
    if f.endswith(('.drs','.dds','.ska')): cp(f'{X_}/{f}',F+f)
cp(OUT+'/fx6/Effect_RealmDrone.xml',FX_+'Effect_RealmDrone.xml'); [cp(f'{OUT}/snd6/{f}',W+f) for f in sorted(os.listdir(OUT+'/snd6'))]
for n in('','_stone','_iron','_lenya'): cp(f'{OUT}/icons/icon_unit_realm_worker{n}_up.tga',I+f'icon_unit_realm_worker{n}_up.tga')
WK=E0+'/worker/'; WX=E0+'/worker_data/'; DN='figure_realm_builderdrone'; O='figure_human_worker'
a=rd(WK+O+'.ams').decode().replace(O+'_',DN+'_')
for sl,o,n in(('SpellCastEye_R','Fig_eyelid_r_END_tskel_a','Fig_head_EFFECT_END_tskel_a'),('SpellCastEye_L','Fig_eyelid_l_END_tskel_a','Fig_head_tskel_a')): a,c=re.subn(r'(<slot name="'+sl+r'">\s*<link bone=")'+o,lambda m:m[1]+n,a); assert c==1
cl={x for x in re.findall(r'/('+DN+r'_\w+\.ska)',a)}; have={f for f in os.listdir(X_) if f.endswith('.ska')}; assert cl==have,(cl^have); put(F+DN+'.ams',a.encode())
t=rd(WX+'workertools.xml').decode('utf-8-sig'); f1=re.search(r'<fraction id="1">.*?</fraction>',t,re.S); g=f1[0]
for o,n in(('axe','chainsaw'),('hammer','weldgun'),('pickaxe','rockdrill'),('sickle','lasercutter')): assert g.count(f'weapon_human_worker_{o}.drs')==1; g=g.replace(f'weapon_human_worker_{o}.drs',f'weapon_realm_{n}.drs')
put('base/data/workertools.xml',(t[:f1.start()]+g+t[f1.end():]).encode())
V=lambda n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}realm_drone_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
def an(clip,ts,n,k,vol,near,far): return f'    <animation fn="./{F}{DN}_{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>' for t in ts)+'\r\n    </animation>\r\n'
put(f'base/sound/{DN}.xml',('<characterSoundSet version="2">\r\n'+an('attackright',(.3228,),'zap',2,.9,8,57)+an('build',(.05,),'weld',4,.6,6,50)+''.join(an(c,(.12,),'drill',4,.62,6,50) for c in('chop','chop_silver','chop_stone'))+an('pick_lenya',(.25,.75),'laser',3,.6,5,48)+an('die',(0,),'crash',2,.95,8,57)+''.join(an(f'hit{i}',(0,),'hit',3,.85,8,57) for i in(1,2,3))+an('walk',(.02,),'hover',1,.30,2,34)+an('carryshoulder',(.02,),'hover',1,.32,2,34)+an('run',(.02,),'hoverfast',1,.32,2,36)+'</characterSoundSet>\r\n').encode())
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); old={i:bytes(tab[s:e]) for i,s,e in cff.unit_records(tab)}
L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4
def swap(r,o,n): assert r.count(L(o))==1,(o,r.count(L(o))); return r.replace(L(o),L(n))
def edit(u,parts,names):
    r=old[u]; k=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; n=struct.unpack_from('<I',r,k)[0]; j=k+4
    for _ in range(n): assert struct.unpack_from('<I',r,j)[0]==u; print(' was',struct.unpack_from('<H',r,j+4)[0],r[j+10:j+10+struct.unpack_from('<I',r,j+6)[0]].decode()); j+=10+struct.unpack_from('<I',r,j+6)[0]+4
    r=r[:k]+struct.pack('<I',len(parts))+b''.join(ent(u,s,p) for s,p in parts)+r[j:]
    for o,n in names: r=swap(r,o,n)
    return r
NB=(52,FX_+'Effect_NoEffect_NoSound.xml')
new={69:edit(69,[(5,F+DN),(5,FX_+'Effect_RealmDrone.xml'),(8,F+'weapon_realm_weldgun'),NB],[(F+O,F+DN),(f'base/sound/{O}.xml',f'base/sound/{DN}.xml')])}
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
