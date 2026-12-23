import ctypes,sys,math; from cfg import *
from model import *; from PIL import Image
def _so():
    import subprocess; p=WORK+'/r.so'
    if not os.path.exists(p): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC',HERE+'/r.c','-o',p,'-lm'],check=True)
    return p
L=ctypes.CDLL(_so()); P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
class Unit:
    def __init__(s,d,team=(.05,.22,.95)):
        s.sk,s.fig=load_fig(d+'/figure_human_scout.drs'); s.wp=load_static(d+'/weapon_human_scout_crossbow.drs'); s.tx={}
        for k in s.fig+s.wp:
            c,p=k['tex'][0][1],k['tex'][1][1]
            if c not in s.tx:
                a=np.array(Image.open(f'{d}/{c}.dds').convert('RGBA')).astype(float); m=np.array(Image.open(f'{d}/{p}.dds').convert('RGBA'))[...,3:]<128; gl=(a[...,2]>225)&(a[...,0]<120)
                lin=(a[...,:3]/255); lin=np.where(m,lin*np.sqrt(np.array(team)),lin); s.tx[c]=np.ascontiguousarray(np.dstack([(lin*255),gl*255]).astype('u1'))
    def draw(s,cv,an,t,off=(0,0,0),yaw=0):
        W=world(s.sk,an,t) if an else s.sk.bind; M=np.einsum('nij,njk->nik',s.sk.ib,W); H=W[s.sk.idx['palm_r']]; y=math.radians(yaw); R=np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]); it=[]
        for k in s.fig: it.append((skinned(k['V'],k['w'],k['b'],s.sk,W),np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3]),k))
        for k in s.wp: it.append((k['V']@H[:3,:3]+H[3,:3],k['N']@H[:3,:3],k))
        it=[((V@R+off),N@R,k) for V,N,k in it]
        for V,N,k in it: cv.shadow(V,k['F'])
        for V,N,k in it: cv.mesh(V,N,k['UV'],k['F'],s.tx[k['tex'][0][1]])
class Canvas:
    def __init__(c,w,h,az=25,el=12,dist=6,target=(0,1.05,0),fov=32,ss=2,bg=(.10,.125,.13)):
        c.W,c.H=w*ss,h*ss; c.ss=ss; c.o=np.ones((c.H,c.W,3),'f4')*np.array(bg,'f4')*np.linspace(1.5,.75,c.H)[:,None,None].astype('f4'); c.z=np.zeros((c.H,c.W),'f4'); a,e=math.radians(az),math.radians(el); T=np.array(target,float)
        c.eye=T+dist*np.array([-math.sin(a)*math.cos(e),math.sin(e),-math.cos(a)*math.cos(e)]); f=nr(T-c.eye); r=nr(np.cross(f,[0,1,0])); r=-r if False else r; u=np.cross(r,f); u=u if u[1]>0 else -u
        # left handed world: screen right for a viewer facing +z is +x
        r=np.array([f[2],0,-f[0]]); r/=np.linalg.norm(r); c.f,c.r,c.u=f,r,u; c.k=c.H/2/math.tan(math.radians(fov/2))
    def proj(c,V):
        d=V-c.eye; w=d@c.f; return np.ascontiguousarray(np.c_[c.W/2+(d@c.r)*c.k/w,c.H/2-(d@c.u)*c.k/w,1/w].astype('f4'))
    def shadow(c,V,F):
        l=nr(np.array([.55,-1.,.45])); G=V-(V[:,1:2]/l[1])*l; p=c.proj(G); f=np.ascontiguousarray(F.astype('i4')); L.tri(len(f),P(f),P(p),None,None,None,1,1,c.W,c.H,P(c.z),P(c.o),1)
    def mesh(c,V,N,UV,F,tex):
        k=nr(np.array([-.55,1.,-.45])); fl=nr(np.array([.8,.25,-.4])); rim=nr(np.array([.2,.5,1.])); lit=np.clip(N@k,0,1)[:,None]*np.array([1.5,1.42,1.3])+np.clip(N@fl,0,1)[:,None]*np.array([.25,.35,.5])+np.clip(N@rim,0,1)[:,None]*np.array([.35,.45,.55])+np.array([.36,.40,.46])+N[:,1:2]*.10
        p=c.proj(V); f=np.ascontiguousarray(F.astype('i4')); u=np.ascontiguousarray(UV.astype('f4')); li=np.ascontiguousarray(lit.astype('f4')); L.tri(len(f),P(f),P(p),P(u),P(li),P(tex),tex.shape[1],tex.shape[0],c.W,c.H,P(c.z),P(c.o),0)
    def img(c): 
        a=(np.sqrt(np.clip(c.o,0,1))*255).astype('u1'); return Image.fromarray(a).resize((c.W//c.ss,c.H//c.ss),Image.BOX)
def nr(v): return np.asarray(v,float)/np.linalg.norm(v)
