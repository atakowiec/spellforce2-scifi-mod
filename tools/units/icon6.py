import sys; from cfg import *; src_=open(HERE+'/icon2.py').read().split("team=(.03,.10,.45)")[0]; exec(src_); team=(.03,.10,.45); DD=OUT+'/drone'; none=shape(lambda c:None); WD=E0+'/worker_data/'; Q=[]
def shot2(U,an,t,**k): return shot(U,an,t,**k)
from preview_drone import WG,GO,A
for n,w,a,t,k in(('',WG,'idle',.25,dict(az=22,el=14,fov=8.8,target=(-.02,1.42,0))),('_stone',GO('stone'),'idleshoulder',.25,dict(az=22,el=20,fov=9.4,target=(0,1.62,0))),('_iron',GO('iron'),'idleshoulder',.25,dict(az=22,el=20,fov=9.4,target=(0,1.62,0))),('_lenya',GO('lenya'),'idleshoulder',.25,dict(az=22,el=20,fov=9.4,target=(0,1.62,0)))):
    f=shot(U2(DD,'figure_realm_builderdrone',[w],team),A(a),t,dist=8,**k); o='icon_unit_realm_worker'+n+'_up'; Q.append(compose(o,WD+o+'.tga',f,none,None,n)[0])
W=Image.new('RGB',(1700,420),(60,60,60)); [W.paste(q.convert('RGB').resize((400,400),0),(410*i,0)) for i,q in enumerate(Q)]; [W.paste(q.convert('RGB'),(1645,60*i)) for i,q in enumerate(Q)]; W.save('/tmp/ic6.png')
