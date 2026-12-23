"""Rifle combat stance v2: combat idle, aim and shoot all share one shouldered pose, so the rifle stays up between shots.
The game uses the '65degree' clips for ordinary arcing shots, so ours only raise the muzzle by UP degrees."""
from anims import *
import anims
UP=14.; B0=pose(A['aim'],1.0)
def aimdir(G,elev,yaw=0):
    f=FWD@G[:3,:3]; u=UPL@G[:3,:3]; e,y=np.radians(elev),np.radians(yaw); f2=np.array([np.sin(y)*np.cos(e),np.sin(e),-np.cos(y)*np.cos(e)]); u2=np.array([0,1.,0]); u2=u2-f2*(u2@f2); u2/=np.linalg.norm(u2); u=u-f*(u@f); u/=np.linalg.norm(u)
    a=np.array([f,u,np.cross(f,u)]); b=np.array([f2,u2,np.cross(f2,u2)]); H=G.copy(); H[:3,:3]=G[:3,:3]@(a.T@b); return H
def stance(elev=1.5,kick=0.,sway=(0,0,0)):
    P=[(p.copy(),M.copy()) for p,M in B0]; W0=fk(P); P[0]=(P[0][0]+np.array([0,-.035-.02*kick+sway[0],.03*kick]),P[0][1]); feet(P,W0)
    lean=.45*(elev-1.5); turn(P,SP,rot(ex,LEAN*lean+5*kick)); turn(P,['neck_1','neck_2'],rot(ex,-3.5*kick)); W=fk(P)
    G=aimdir(W[ID['palm_r']],elev+sway[1]+5.5*kick,sway[2]); f=FWD@G[:3,:3]; G[3,:3]+=np.array([0,-.015,0])-f*.085*kick; miss.append(hands(P,G)); grip(P); return P
# which sign of rot(ex,..) tips the torso backwards
LEAN=0; _w=fk(stance())[ID['head']][3,2]; _q=[(p.copy(),M.copy()) for p,M in B0]; _z=fk(_q)[ID['head']][3,2]; turn(_q,SP,rot(ex,5)); LEAN=1 if fk(_q)[ID['head']][3,2]>_z else -1
def f_idle(t): a=2*np.pi*t; return stance(sway=(.006*np.sin(3*a),.8*np.sin(2*a)-.5,2.2*np.sin(a)))
def f_aim(up):
    def f(t): s=t*1.5; return stance(1.5+(UP-1.5)*(sm(s/.35) if up else 0),sway=(0,-.5*(1-sm(s/.3)),0))
    return f
def f_shoot(up,dur):
    def f(t):
        s=t*dur; k=sm(s/.045) if s<.045 else np.exp(-(s-.045)/.12); k+=0 if s<.045 else np.exp(-(s-.045)/.2)*np.sin((s-.045)*30)*.2; e=UP+(1.5-UP)*sm((s-.45)/.5) if up else 1.5; w=sm((s-1.0)/.3); return stance(e,k,sway=(0,-.5*w,0))
    return f
CL={'idlewar':(f_idle,A['idlewar'].dur,48,1,'idlewar'),'aim':(f_aim(0),A['aim'].dur,31,0,'aim'),'aim_65degree':(f_aim(1),A['aim_65degree'].dur,31,0,'aim_65degree'),'shoot':(f_shoot(0,1.4167),A['shoot'].dur,43,0,'shoot'),'shoot_65degree':(f_shoot(1,1.375),A['shoot_65degree'].dur,43,0,'shoot_65degree')}
if __name__=='__main__':
    d=OUT+'/step6'; os.makedirs(d,exist_ok=True); print('LEAN',LEAN)
    for n,(f,dur,k,lp,o) in CL.items():
        miss.clear(); p=f'{d}/figure_realm_mech_{n}.ska'; bake(p,f,dur,k,lp,order_of(rd(X+f'figure_human_scout_{o}.ska'))); a=Anim(rd(p)); el=[];dr=[]
        for t in np.linspace(0,.999,60): W=world(sk,a,t); g=FWD@W[ID['palm_r']][:3,:3]; el.append(np.degrees(np.arcsin(g[1]))); dr.append(np.linalg.norm((W[ID['palm_l']]@np.linalg.inv(W[ID['palm_r']]))[3,:3]-LREL[3,:3]))
        print(n,'dur',round(a.dur,3),'reach miss',round(float(max(miss)),4),'muzzle elevation',round(min(el),1),round(max(el),1),'hand drift',round(max(dr),4))
    E=[Anim(rd(f'{d}/figure_realm_mech_{n}.ska')) for n in CL]; H=[world(sk,E[i],t)[ID['palm_r']][3,:3].round(3) for i,t in ((0,0),(1,0),(1,1),(3,0),(3,1),(2,0),(2,1),(4,0),(4,1))]; print('joins',H)
    from fast import *; U=Unit(OUT+'/step2',(.1,.8,.05)); W=Image.new('RGB',(1900,1000))
    for r,(az,L) in enumerate(((60,[(E[0],0),(E[1],1),(E[3],.032),(E[3],.12),(E[3],1),(E[2],1),(E[4],.032)]),(-20,[(E[0],0),(E[1],1),(E[3],.032),(E[3],.12),(E[3],1),(E[2],1),(E[4],.032)]))):
        c=Canvas(1900,500,az=az,el=14,dist=15,fov=13); [U.draw(c,a,t,off=c.r*(i-3)*1.95) for i,(a,t) in enumerate(L)]; W.paste(c.img(),(0,500*r))
    W.save('/tmp/st.png')
