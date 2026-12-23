"""old and new Void Herald side by side, near and from game distance"""
from preview_fx14 import *; import pv
O='/tmp/w/nm/herald_old'
def one(j):
    old,az,el,w,h,fov,cy=j
    pv.PD=O+'/p' if old else OUT+'/pact'
    if old: os.makedirs(O+'/p',exist_ok=True); os.path.exists(O+'/p/voidelf_titan') or os.symlink(O,O+'/p/voidelf_titan')
    A_=Who('titan','idle',.1,(0,0,0),0); return play(w,h,[A_],[((O if old else OUT+'/fx15')+'/Effect_PactVoid_Titan.xml',A_.S,None,0)],1.7,az=az,el=el,dist=60,target=(0,cy,0),fov=fov)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p: L=p.map(one,[(1,28,12,900,1100,8.0,3.15),(0,28,12,900,1100,8.0,3.15),(1,28,42,450,550,15,2),(0,28,42,450,550,15,2)],1)
    W=Image.new('RGB',(2250,1100)); [W.paste(q,x) for q,x in zip(L,((0,0),(900,0),(1800,0),(1800,550)))]; d=ImageDraw.Draw(W); F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
    for t,x in(('Before',(24,20)),('Now',(924,20)),('Before, game distance',(1810,14)),('Now, game distance',(1810,564))): d.text(x,t,font=F_ if x[0]<1800 else F_.font_variant(size=20),fill=(240,232,255))
    W.save(sys.argv[1],quality=91)
