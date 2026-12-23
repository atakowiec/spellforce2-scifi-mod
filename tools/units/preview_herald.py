"""Void Herald with its aura. python preview_herald.py out.jpg [xml]"""
from preview_fx14 import *
X=sys.argv[2] if len(sys.argv)>2 else OUT+'/fx15/Effect_PactVoid_Titan.xml'
def one(j):
    clip,ct,az,el,w,h,fov,cy=j; A_=Who('titan',clip,ct,(0,0,0),0); return play(w,h,[A_],[(X,A_.S,None,0)],1.7,az=az,el=el,dist=60,target=(0,cy,0),fov=fov)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('idle',.1,28,12,1000,1100,8.0,3.15),('special_cast',.6,-25,30,1000,1100,8.8,2.8)]
    with Pool(2) as p: L=p.map(one,J)
    W=Image.new('RGB',(2000,1100)); [W.paste(q,(1000*i,0)) for i,q in enumerate(L)]; W.save(sys.argv[1],quality=90)
