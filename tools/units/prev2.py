from cfg import *; from fast import *
class U2(Unit):
    def __init__(s,d,fig,weapons,team=(.05,.22,.95)):
        s.sk,s.fig=load_fig(f'{d}/{fig}.drs'); s.att=[(k,s.sk.idx[b]) for n,b in weapons for k in load_static(f'{d}/{n}.drs')]; s.tx={}; s.wp=[]
        for k in s.fig+[a for a,_ in s.att]:
            c,p=k['tex'][0][1],k['tex'][1][1]
            if c in s.tx: continue
            a=np.array(Image.open(f'{d}/{c}.dds').convert('RGBA')).astype(float); m=np.array(Image.open(f'{d}/{p}.dds').convert('RGBA').resize(a.shape[1::-1],0))[...,3:]<128; gl=(a[...,2]>225)&(a[...,0]<120); lin=a[...,:3]/255; lin=np.where(m,lin*np.sqrt(np.array(team)),lin); s.tx[c]=np.ascontiguousarray(np.dstack([lin*255,gl*255]).astype('u1'))
    def draw(s,cv,an,t,off=(0,0,0),yaw=0):
        W=world(s.sk,an,t) if an else s.sk.bind; M=np.einsum('nij,njk->nik',s.sk.ib,W); y=math.radians(yaw); R=np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]]); it=[]
        for k in s.fig: it.append((skinned(k['V'],k['w'],k['b'],s.sk,W),np.einsum('vk,vj,vkjl->vl',k['w'],k['N'],M[k['b']][:,:,:3,:3]),k))
        for k,b in s.att: H=W[b]; it.append((k['V']@H[:3,:3]+H[3,:3],k['N']@H[:3,:3],k))
        it=[((V@R+off),N@R,k) for V,N,k in it]; [cv.shadow(V,k['F']) for V,N,k in it]; [cv.mesh(V,N,k['UV'],k['F'],s.tx[k['tex'][0][1]]) for V,N,k in it]
