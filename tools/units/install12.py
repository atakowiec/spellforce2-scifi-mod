"""Void Cult = the whole Pact: collects models, textures, clips, effects, sounds, icons and edits the Pact units (table 9006), the lamps of the Pact buildings (table 9008) and the Pact tools in workertools.xml.
install12.py <source GameData.cff> <source workertools.xml> <output folder>"""
import sys; A=sys.argv[1:4]; sys.argv=sys.argv[:1]; from cfg import *; import re,struct,shutil; import xml.dom.minidom as MD; import numpy as np
sys.path.insert(0,LIB); import cff,drsc
rd=lambda p:open(p,'rb').read(); E0=os.path.join(HERE,'..','..','extracted'); SRC,WT,PK=A; U='pact_void_cult'; F='base/gfx/figures/fraction_3/'; FX_='base/gfx/effects/'; W='base/sound/02_units/'; I='base/gfx/ui/icon/units/pact/'; IB='base/gfx/ui/icon/buildings/pakt/'; B='base/gfx/buildings/pact/'; PU=E0+'/pact_units/'
for x in(U,'data'): shutil.rmtree(f'{PK}/{x}',ignore_errors=True)
def put(rel,data):
    p=f'{PK}/{U}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data)
    if rel.endswith(('.xml','.ams')): MD.parseString(data)
    if rel.endswith('.drs') and data[:4]!=b'drrs' and data[:4]!=b'srrd': drsc.parse(data)
cp=lambda src,rel:put(rel,rd(src))
NEW=dict(darkelf_shadowblade='voidelf_shadowblade',darkelf_sorceress='voidelf_sorceress',darkelf_shadowknight='voidelf_shadowknight',darkelf_necromancer='voidelf_necromancer',darkelf_arachnis='voidelf_arachnis',gargoyle_ice='voidgarg_ice',gargoyle_fire='voidgarg_fire',gargoyle_stone='voidgarg_stone',shadow_assassin='voidsh_assassin',shadow_nightmare='voidsh_nightmare',shadow_ravage='voidsh_ravage',darkelf_titan='voidelf_titan')
for d in [*NEW.values(),'voidelf_slave']:
    for f in sorted(os.listdir(f'{OUT}/pact/{d}')):
        if f.startswith(('figure_void','weapon_void')) and f.endswith(('.drs','.dds','.ska')): cp(f'{OUT}/pact/{d}/{f}',F+f)
for f in sorted(os.listdir(OUT+'/pactb')): cp(f'{OUT}/pactb/{f}',B+f)
for f in sorted(os.listdir(OUT+'/fx12')): cp(f'{OUT}/fx12/{f}',FX_+f)
for f in sorted(os.listdir(OUT+'/snd9')): cp(f'{OUT}/snd9/{f}',W+f)
for f in sorted(os.listdir(OUT+'/icons12')): cp(f'{OUT}/icons12/{f}',(I if '_unit_' in f else IB)+f)
# ---- .ams: copies of the originals (original clips and sounds), only the health bar moves
from pose import *; from sf2skin import *; from model import load_fig
for o,n in NEW.items():
    a=rd(f'{PU}figure_{o}.ams').decode(); sk,L_=load_fig(f'{OUT}/pact/{n}/figure_{n}.drs'); w_=world(sk,Anim(rd(f'{PU}figure_{o}_idle.ska')),.1); top=max(np.percentile(skinned(k['V'],k['w'],k['b'],sk,w_)[:,1],99.5) for k in L_); m=re.search(r'name="HealthBar">\s*<link[^>]*yOffset="([^"]*)"',a); y=round(max(float(m[1]),top+.18),2)
    a,c=re.subn(r'(name="HealthBar">\s*<link[^>]*yOffset=")[^"]*',lambda m:m[1]+str(y),a); assert c==1; print(n,'top',round(float(top),2),'health bar',m[1],'->',y); put(F+f'figure_{n}.ams',a.encode())
# ---- worker drone
DN='figure_voidelf_slave'; O='figure_human_worker'; a=rd(f'{E0}/worker/{O}.ams').decode().replace('fraction_1/'+O+'_','fraction_3/'+DN+'_')
for sl,o,n in(('SpellCastEye_R','Fig_eyelid_r_END_tskel_a','Fig_head_EFFECT_END_tskel_a'),('SpellCastEye_L','Fig_eyelid_l_END_tskel_a','Fig_head_tskel_a')): a,c=re.subn(r'(<slot name="'+sl+r'">\s*<link bone=")'+o,lambda m:m[1]+n,a); assert c==1
a,c=re.subn(r'(name="HealthBar">\s*<link[^>]*yOffset=")[^"]*',lambda m:m[1]+'2.65',a); assert c==1 and O not in a
cl=set(re.findall(r'/('+DN+r'_\w+\.ska)',a)); have={f for f in os.listdir(f'{OUT}/pact/voidelf_slave') if f.endswith('.ska')}; assert cl==have,(cl^have); put(F+DN+'.ams',a.encode())
V=lambda n,k:''.join(f'\r\n            <variant weight="{100//k+(100%k if i==0 else 0)}">{W}pact_thrall_{n}{i+1 if k>1 else ""}.wav</variant>' for i in range(k))
def an(clip,ts,n,k,vol,near,far): return f'    <animation fn="./{F}{DN}_{clip}.ska" minFalloff="{near}" maxFalloff="{far}" volume="{vol}" pitch="1">'+''.join(f'\r\n        <keyframe time="{t}">{V(n,k)}\r\n        </keyframe>' for t in ts)+'\r\n    </animation>\r\n'
put(f'base/sound/{DN}.xml',('<characterSoundSet version="2">\r\n'+an('attackright',(.3228,),'zap',2,.9,8,57)+an('build',(.05,),'weld',4,.6,6,50)+''.join(an(c,(.12,),'drill',4,.62,6,50) for c in('chop','chop_silver','chop_stone'))+an('pick_lenya',(.25,.75),'beam',3,.6,5,48)+an('die',(0,),'crash',2,.95,8,57)+''.join(an(f'hit{i}',(0,),'hit',3,.85,8,57) for i in(1,2,3))+an('walk',(.02,),'hover',1,.30,2,34)+an('carryshoulder',(.02,),'hover',1,.32,2,34)+an('run',(.02,),'hoverfast',1,.32,2,36)+'</characterSoundSet>\r\n').encode())
t=rd(WT).decode('utf-8-sig'); f2=re.search(r'<fraction id="2">.*?</fraction>',t,re.S); g=f2[0]
for n in('axe','hammer','pickaxe','sickle'): assert g.count(f'weapon_darkelf_slave_{n}.drs')==1; g=g.replace(f'weapon_darkelf_slave_{n}.drs',f'weapon_voidelf_slave_{n}.drs')
put('base/data/workertools.xml',(t[:f2.start()]+g+t[f2.end():]).encode())
# ---- unit records
hdr,blocks=cff.load(SRC); tab=cff.table(blocks,9006); L=lambda s:struct.pack('<I',len(s))+s.encode(); ent=lambda u,sl,p:struct.pack('<IH',u,sl)+L(p)+b'\0'*4; X=lambda n:FX_+f'Effect_PactVoid_{n}.xml'; w=lambda n:F+'weapon_'+n; span={i:(s,e) for i,s,e in cff.unit_records(tab)}; host=lambda u:max(i for i in span if i<=u); buf={}
def edit(u,o,n,change,sound=None):
    """change: list of (slot, path, new slot list) on top of the parts that are there"""
    h=host(u); s,e=span[h]; r=buf.get(h,bytes(tab[s:e])); q=re.search(re.escape(struct.pack('<IH',u,5)),r).start()-4; c=struct.unpack_from('<I',r,q)[0]; j=q+4; P=[]
    for _ in range(c): a,sl,ln=struct.unpack_from('<IHI',r,j); assert a==u; P.append((sl,r[j+10:j+10+ln].decode())); assert r[j+10+ln:j+14+ln]==b'\0'*4; j+=14+ln
    P=[(sl,p.replace(F+'figure_'+o,F+'figure_'+n).replace('weapon_'+o,'weapon_'+n)) for sl,p in P]; P=change(P); r=r[:q]+struct.pack('<I',len(P))+b''.join(ent(u,*x) for x in P)+r[j:]; k=L(F+'figure_'+o); assert r.count(k)==1,(u,r.count(k)); r=r.replace(k,L(F+'figure_'+n))
    if sound: assert r.count(L(sound[0]))==1; r=r.replace(L(sound[0]),L(sound[1]))
    buf[h]=r; print(u,P)
NB=(52,FX_+'Effect_NoEffect_NoSound.xml'); add=lambda *x:(lambda P:sorted(P+list(x),key=lambda q:q[0]) if 0 else P[:1]+[q for q in x if q[0]==5]+P[1:]+[q for q in x if q[0]!=5])
edit(82,'darkelf_slave','voidelf_slave',add((5,X('Thrall')),NB),('base/sound/figure_darkelf_worker.xml',f'base/sound/{DN}.xml'))
edit(96,'darkelf_shadowblade',NEW['darkelf_shadowblade'],add((8,X('BladeR')),(7,X('BladeL')))); edit(97,'darkelf_sorceress',NEW['darkelf_sorceress'],add((8,X('Staff')))); edit(98,'darkelf_shadowknight',NEW['darkelf_shadowknight'],add((5,X('Knight')),(8,X('Sword')))); edit(99,'darkelf_necromancer',NEW['darkelf_necromancer'],add((5,X('NecroAura')),(8,X('NecroStaff')))); edit(100,'darkelf_arachnis',NEW['darkelf_arachnis'],add((5,X('Arachnis'))))
edit(101,'gargoyle_ice',NEW['gargoyle_ice'],add()); edit(102,'gargoyle_fire',NEW['gargoyle_fire'],add()); edit(103,'gargoyle_stone',NEW['gargoyle_stone'],add((5,X('Stone')))); edit(104,'shadow_assassin',NEW['shadow_assassin'],add((5,X('Assassin')),(8,X('DaggerR')),(7,X('DaggerL')))); edit(105,'shadow_nightmare',NEW['shadow_nightmare'],add((5,X('Nightmare')))); edit(106,'shadow_ravage',NEW['shadow_ravage'],add((5,X('Ravage')))); edit(107,'darkelf_titan',NEW['darkelf_titan'],add((5,X('Titan'))))
for h in sorted(buf,reverse=True): s,e=span[h]; tab[s:e]=buf[h]
# ---- building lamps
t8=cff.table(blocks,9008); n8=0
for main,lamp in dict(stonemason='Violet',smeltery='Violet',alchemist='Green',dark_fortress='Violet',tower='Violet',hall_of_heroes='Violet',tower_of_faces='Magenta',onyx_temple='Violet',bloodfire='Fire',spire_of_negation='Magenta',training_grounds='Violet',beetle_breeder='Violet',headquarter='Violet').items():
    b=bytes(t8); k=(B+f'building_pact_{main}_main').encode(); k=struct.pack('<I',len(k))+k; assert b.count(k)==1,(main,b.count(k)); i=b.index(k); T0=(b'base/gfx/effects/Effect_Misc_Campfire.xml' if main=='alchemist' else b'base/gfx/effects/Effect_Building_Torch.xml'); j=b.index(T0,i); nx=b.find(b'_main',i+len(k)+30); assert j-i<700 and struct.unpack_from('<I',b,j-4)[0]==len(T0),(main,j-i); p=X('Lamp'+lamp).encode(); t8[j-4:j+len(T0)]=struct.pack('<I',len(p))+p; n8+=1
os.makedirs(PK+'/data',exist_ok=True); print('cff bytes',cff.save(PK+'/data/GameData.cff',hdr,blocks),'lamps',n8)
# ---- checks
h2,b2=cff.load(PK+'/data/GameData.cff'); _,b1=cff.load(SRC); assert h2==hdr and len(b1)==len(b2)
for x,y in zip(b1,b2): assert x[0][0]==y[0][0] and (bytes(x[1])==bytes(y[1]) or x[0][0] in(9006,9008)),x[0][0]
o6,n6=[{i:bytes(z[s:e]) for i,s,e in cff.unit_records(z)} for z in(cff.table(b1,9006),cff.table(b2,9006))]; assert list(o6)==list(n6); print('changed unit records',[i for i in n6 if n6[i]!=o6[i]])
allf=[os.path.relpath(os.path.join(d,f),f'{PK}/{U}') for d,_,fs in os.walk(f'{PK}/{U}') for f in fs]; pk={x.lower() for x in allf}; need=set()
for f in allf:
    d=rd(f'{PK}/{U}/{f}')
    if f.endswith(('.xml','.ams')): need|={r.lower() for r in re.findall(r'base/[\w/.]+\.\w+',d.decode('latin1'))}
    if f.endswith('.drs'): need|={os.path.dirname(f).lower()+'/'+r.decode().lower()+'.dds' for r in re.findall(rb'(?:figure|weapon|building)_\w+?_(?:col|spec)\b',d)}
for i in n6:
    if n6[i]!=o6[i]: need|={(p if p.endswith('.xml') else p+'.drs').lower() for p in re.findall(r'base/gfx/(?:effects|figures)/[\w/.]+',n6[i].decode('latin1')) for p in[p]}
miss=sorted(x for x in need if x not in pk); open(PK+'/need.txt','w').write('\n'.join(miss)); print(len(allf),'files',sum(os.path.getsize(f'{PK}/{U}/{x}') for x in allf)//1024//1024,'MB; not in this package:',len(miss),[x for x in miss if 'void' in x][:10])
