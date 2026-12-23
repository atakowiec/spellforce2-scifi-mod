"""Realm Tower with human upgrade (ability 149): missile with flame, smoke and explosion. Replaces the twin bolts of build_fx9.py, same file names."""
from fx import *; from makeunit import static,parts,tex; from parts import *; import tank as T
D=OUT+'/fx10'; os.makedirs(D,exist_ok=True); O=os.path.join(HERE,'..','..','extracted','tower_shot')+'/'; rdx=lambda f:open(O+f+'.xml',encoding='latin1',newline='').read()
T.use(); m=parts.Parts(); B=T.HB; c=lambda a,b,r,mat,n=10,**k:m.cyl((0,a,0),(0,b,0),r,B,mat,n,.0,**k)      # tip towards -y = -z in the file
c(-.50,.52,.115,HULL); c(-.86,-.49,.018,ORNG,r1=.115); c(-.40,-.30,.121,DARK); c(-.26,-.20,.121,ORNG); c(.28,.40,.121,DARK); c(.51,.66,.085,DARK,r1=.105); c(.655,.665,.070,ORNG)
for a in(45,135):
    q,s=np.cos(np.radians(a)),np.sin(np.radians(a)); fr=(np.zeros(3),np.array([q,0,s]),np.array([0,1.,0]),np.array([-s,0,q]))
    m.prism([(-.31,.62),(.31,.62),(.31,.44),(.11,.18),(-.11,.18),(-.31,.44)],-.013,.013,fr,B,ORNG,.0)
    m.prism([(-.20,-.02),(.20,-.02),(.11,-.16),(-.11,-.16)],-.011,.011,fr,B,DARK,.0)
static(D,'ME_RealmTower_Missile','TX_RealmTower_Missile',m,256)
def put(f,like,els): h=like[:like.index('<Element')]; o=h+'\r\n  '.join(els)+'\r\n</Effect>'; M.parseString(o.encode('latin1')); open(f'{D}/{f}.xml','w',encoding='latin1',newline='').write(o)
F='effect_fireball_tower_trajectory'; Z=.12
fire=tr(el(F,'Kern Hell'),Start_Size=.80,End_Size=.26,Translate=(0,0,Z)); tail=tr(el(F,'Feuertrail'),Start_Size=.50,End_Size=.20,Translate=(0,0,Z+.08),Trail_Length=5); smoke=tr(el(F,'Rauch'),Start_Size=.26,End_Size=1.25,Translate=(0,0,Z+.3),Emitter_Geometry=(.05,.05,.05))
LI=[e for e in elements(src(F)) if 'type="Light"' in e][0]; s=rdx('effect_arrow_tower_trajectory'); mesh=elements(s)[-1]; assert mesh.count('ME_Arrow.drs')==1
put('effect_arrow_tower_improved_trajectory',s,[smoke,tail,fire,tr(mesh.replace('ME_Arrow.drs','ME_RealmTower_Missile.drs'),Translate=(0,0,-.60)),tr(LI,Color=(1,.62,.22),Radiance=2.4)])
h=rdx('effect_arrow_tower_improved_hit'); gl,sp,l=elements(h); put('effect_arrow_tower_improved_hit',h,elements(src('effect_fireball_tower_hit'))+[tr(sp,Start_Color=(1,.80,.35),End_Color=(1,.28,.04)),tr(l,Color=(1,.60,.20))])
for f in('effect_arrow_tower_improved_trajectory','effect_arrow_tower_improved_hit'): x=open(f'{D}/{f}.xml',encoding='latin1').read(); print(f,[(re.search(r'name="([^"]*)"',e)[1],re.search(r'particles="(\d+)"',e) and re.search(r'particles="(\d+)"',e)[1]) for e in elements(x)],re.findall(r'SoundFilename" value="([^"]*)',x))
from sf2fig import load_static
w=load_static(D+'/ME_RealmTower_Missile.drs')[0]; a,b,k=(w['V'][w['F'][:,q]] for q in range(3)); print('tris',len(w['F']),'outward',((np.cross(b-a,k-a)*w['N'][w['F'][:,0]]).sum(1)>0).mean(),w['V'].min(0).round(2),w['V'].max(0).round(2),w['tex'],os.listdir(D))
