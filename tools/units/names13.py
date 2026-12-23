"""New names and descriptions of all Realm and Pact units, buildings and upgrades in the game's language files.
names13.py <english.cff> <polish.cff> <output folder>
Tables 9036 (buildings), 9037 (upgrades), 9047 (units): u32 count, then u32 id, description, name; strings = u32 length + UTF-16LE. Table 9003 = interface texts (u8, key, text).
The Polish file stores cp1250 byte values as characters."""
import sys,os,struct; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lib')); import cff
def S(d,i): n=struct.unpack_from('<I',d,i)[0]; return d[i+4:i+4+2*n].decode('utf-16le'),i+4+2*n
P=lambda s:struct.pack('<I',len(s.encode('utf-16le'))//2)+s.encode('utf-16le')
def read(d):
    i=4; R=[]
    for _ in range(struct.unpack_from('<I',d,0)[0]): k=struct.unpack_from('<I',d,i)[0]; a,i=S(d,i+4); c,i=S(d,i); R.append([k,a,c])
    assert i==len(d); return R
write=lambda R:struct.pack('<I',len(R))+b''.join(struct.pack('<I',k)+P(a)+P(c) for k,a,c in R)
def ui(d):
    i=4; R=[]
    for _ in range(struct.unpack_from('<I',d,0)[0]): f=d[i]; l=struct.unpack_from('<I',d,i+1)[0]; k=d[i+5:i+5+l].decode('latin1'); s,i=S(d,i+5+l); R.append([f,k,s])
    assert i==len(d); return R
wui=lambda R:struct.pack('<I',len(R))+b''.join(bytes([f])+struct.pack('<I',len(k))+k.encode('latin1')+P(s) for f,k,s in R)
UNITS={69:'Builder Drone',70:'Rifle Mech',71:'Cyber Knight',72:'Missile Tank',73:'Arc Gunship',74:'Assault Walker',75:'Stealth Sniper',76:'Field Tech',77:'Siege Guard',78:'Breacher',79:'Siege Howitzer',80:'Living Star',81:'Blade Trooper',
 82:'Thrall',96:'Void Blade',97:'Void Oracle',98:'Hollow Rider',99:'Soul Binder',100:'Rift Weaver',101:'Rime Fiend',102:'Ember Fiend',103:'Basalt Golem',104:'Gloom Reaper',105:'Dread Wing',106:'Abyss Devourer',107:'Void Herald'}
B={115:'Stone Quarry',116:'Silver Foundry',118:'Lenya Lab',119:'War Factory',120:'Lance Tower',121:'Siege Bunker',122:'Revival Gate',123:'Stealth Base',124:'Cyber Academy',125:'Recon Post',126:'Blast Furnace',128:'Robot Garage',130:'Hydro Farm',131:'Command Center',
 133:'Stone Rift',134:'Silver Crucible',136:'Lenya Distillery',137:'Cult Fortress',138:'Void Spire',139:'Abyss Crystal',140:'Hall of Rebirth',141:'Tower of Screams',142:'Obsidian Temple',143:'Ember Pit',144:'Spire of Silence',145:'Ritual Circle',146:'Brood Nest',147:'Void Citadel'}
UP={7:'Missile Deck',8:'Repair Array',6:'Armored Ring',9:'Robo Ranch',10:'Mech Workshop',11:'Strike Command',12:'Stealth Command',13:'Siege Command',14:'Arc Reactor',15:'Bio Lab',16:'Heavy Arsenal',
 18:'Abyss Crown',20:'Rune Ring',22:'Stone Guardians',24:'Brood Hive',26:'Dark Academy',28:'Void Gate',30:'Gargoyle Court',32:'Shadow Crown',34:'Bone Dome',36:'Infernal Forge',38:'Abyss Cathedral'}
u=UNITS; pl_=lambda n:{'Living Star':'Living Stars'}.get(n,n+'s')
def en(ids): L=[pl_(u[i]) for i in ids]; return L[0] if len(L)==1 else ', '.join(L[:-1])+' and '+L[-1]
def lst(ids): return ', '.join(u[i] for i in ids)
ED,PD_={},{}
RES={'stone':'kamienie','silver':'srebro','Lenya':'lenyę'}
for b,r,w in((115,'stone',69),(116,'silver',69),(118,'Lenya',69),(133,'stone',82),(134,'silver',82),(136,'Lenya',82)): ED[b]=f'Collection building for {r}. Raises the efficiency of the {pl_(u[w])} gathering {r}.'; PD_[b]=f'Budynek zbiorczy: {dict(stone="kamień",silver="srebro",Lenya="lenya")[r]}. Podnosi wydajność jednostek {u[w]} zbierających {RES[r]}.'
for b,L in((119,(81,70,72,71,73)),(121,(77,78,79)),(123,(75,76,74)),(137,(96,97,98,99,100)),(139,(104,105,106)),(141,(101,102,103))): ED[b]=f'Produces {en(L)}.'; PD_[b]=f'Produkuje: {lst(L)}.'
for b,L in((131,(69,81,70,80)),(147,(82,96,97,107))): ED[b]=f'Produces {en(L)}. Also serves as a collection building for all raw materials.'; PD_[b]=f'Produkuje: {lst(L)}. Służy także jako budynek zbiorczy dla wszystkich surowców.'
ED[120]='Defense building of the Realm. Fires energy lances at enemies in the vicinity.'; PD_[120]='Budynek obronny Królestwa. Strzela lancami energii w przeciwników w pobliżu.'
ED[138]='Defense building of the Pact. Casts a Black Magic damage spell on enemies in the vicinity.'; PD_[138]='Budynek obronny Paktu. Rzuca niszczące zaklęcie czarnej magii na przeciwników w pobliżu.'
for b in(122,140): ED[b]=f'At the {B[b]} the avatar and his/her companions can be resurrected.'; PD_[b]=f'{B[b]}: tutaj można wskrzesić awatara i jego towarzyszy.'
for b,x,y,z in((124,71,119,14),(125,76,123,15),(126,78,121,16),(128,81,131,10),(142,99,137,34),(143,102,141,36),(144,105,139,38),(145,96,147,26)): n=UP[z]; ED[b]=f'Enables the production of {pl_(u[x])} in the {B[y]}. Can be upgraded to {"an" if n[0] in "AEIOU" else "a"} {n}.'; PD_[b]=f'Pozwala produkować jednostkę {u[x]} w budynku {B[y]}. Można ulepszyć do: {n}.'
ED[130]=f'Raises the number of slots for military units. Can be upgraded to a {UP[9]}.'; ED[146]=f'Raises the number of slots for military units. Can be upgraded to a {UP[24]}.'
for b,z in((130,9),(146,24)): PD_[b]=f'Zwiększa liczbę miejsc na jednostki wojskowe. Można ulepszyć do: {UP[z]}.'
EU,PU={},{}
EU[7]='Fires missiles with a higher range that cause more damage.'; PU[7]='Wystrzeliwuje rakiety o większym zasięgu, które zadają większe obrażenia.'
EU[8]='Repairs and heals allied units in the vicinity.'; PU[8]='Naprawia i leczy sojusznicze jednostki w pobliżu.'
EU[18]='Drags shadow creatures in the vicinity out of the shadow world.'; PU[18]='Ściąga pobliskie stworzenia cienia ze świata cienia.'
for z,r,p in((11,'human','ludzi'),(12,'elven','elfów'),(13,'dwarven','krasnoludów'),(28,'Dark Elven','mrocznych elfów'),(30,'Gargoyle','gargulców'),(32,'Shadow','cieni')): EU[z]=f'Enables the construction of advanced {r} buildings and enables you to raise the number of slots for military units.'; PU[z]=f'Pozwala wznosić zaawansowane budynki {p} oraz zwiększa liczbę miejsc na jednostki wojskowe.'
for z,L,y in((10,(81,70),131),(14,(71,73),119),(15,(76,74),123),(16,(78,79),121),(26,(96,97),147),(34,(99,100),137),(36,(102,103),141),(38,(105,106),139)): EU[z]=f'Enables the production of {en(L)} in the {B[y]}.'; PU[z]=f'Pozwala produkować w budynku {B[y]}: {lst(L)}.'
QA=dict(QACastle=119,QAStronghold=123,QAWarriorHall=121,QADarkFortress=137,QATowerOfFaces=141,QAShadowCrystal=139)
def run(src,dst,DB,DU,enc):
    h,bl=cff.load(src); old=[bytes(x[1]) for x in bl]; log=[]
    for t,N,D in((9047,UNITS,{}),(9036,B,DB),(9037,UP,DU)):
        d=cff.table(bl,t); R=read(bytes(d)); assert write(R)==bytes(d) and set(N)<=({r[0] for r in R}); assert set(D)<=set(N)
        for r in R:
            if r[0] in N: log.append((t,r[0],r[2],N[r[0]],r[1],D.get(r[0],r[1]))); r[2]=N[r[0]]; r[1]=enc(D[r[0]]) if r[0] in D else r[1]
        d[:]=write(R)
    d=cff.table(bl,9003); U=ui(bytes(d)); assert wui(U)==bytes(d); K={r[1]:r for r in U}
    for k,b in QA.items():
        if k in K:
            K[k][2]=B[b]
            if k+'Desc' in K: K[k+'Desc'][2]=enc(f'Select the next {B[b]}.' if DB is ED else f'Wybierz następny budynek {B[b]}.')
        else: print('no ui key',k,[x for x in K if 'Crystal' in x])
    d[:]=wui(U); print(os.path.basename(dst),cff.save(dst,h,bl)); h2,b2=cff.load(dst); assert h2==h and [x[0][0] for x in b2]==[x[0][0] for x in bl]; ch=[x[0][0] for x,o in zip(b2,old) if bytes(x[1])!=o]; assert set(ch)=={9036,9037,9047,9003},ch
    for t in(9036,9037,9047): 
        o={k:(a,c) for k,a,c in read(old[[x[0][0] for x in bl].index(t)])}; assert all(o[k]==(a,c) for k,a,c in read(bytes(cff.table(b2,t))) if k not in dict(**{str(0):0},).keys() and k not in {9036:B,9037:UP,9047:UNITS}[t])
    return log
if __name__=='__main__':
    e,p,o=sys.argv[1:4]; os.makedirs(o,exist_ok=True); assert len({*UNITS.values(),*B.values(),*UP.values()})==len(UNITS)+len(B)+len(UP)
    for t,i,a,n,d0,d in run(e,o+'/english.cff',ED,EU,lambda s:s): print(f'{t} {i:3} {a:20} -> {n:17} | {d}')
    run(p,o+'/polish.cff',PD_,PU,lambda s:s.encode('cp1250').decode('latin1'))
