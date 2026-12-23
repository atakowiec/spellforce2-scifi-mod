"""python view_b.py out.jpg  -- viewer helpers for static building files"""
from fast import *; from PIL import ImageFilter; import os,sys
NOWD=os.environ.get('SF2_REALM_NOW','')+'/'; NEWD=OUT+'/milb/'
GL=[(130,255,224),(255,146,42),(255,214,120),(255,120,226),(70,225,255)]; TX={}
def tx(n,d):
    if n not in TX:
        for q in(d,NEWD,NOWD):
            if os.path.exists(f'{q}/{n}.dds'): break
        a=np.array(Image.open(f'{q}/{n}.dds').convert('RGBA')); r=a[...,:3].astype(int); g=np.zeros(r.shape[:2],bool)
        mx=np.maximum(r.max(2),1)[...,None]; nn=r/mx
        for c in GL: g|=(np.abs(nn-np.array(c)/255.).max(2)<.09)&(mx[...,0]>165)
        c=np.ascontiguousarray(np.dstack([a[...,:3],g*255]).astype('u1')); e=np.ascontiguousarray(np.dstack([np.where(g[...,None],a[...,:3],0),np.full(g.shape,255)]).astype('u1')); TX[n]=(c,e)
    return TX[n]
def path(n):
    for q in(NEWD,NOWD):
        if os.path.exists(f'{q}building_realm_{n}.drs'): return f'{q}building_realm_{n}.drs'
def shot(L,w=900,h=800,**k):
    """L: (name or path, (x,y,z), yaw)"""
    k={**dict(az=45,el=33,dist=60,fov=11,target=(0,2.4,0),ss=2),**k}; c=Canvas(w,h,**k); g=Canvas(w,h,**{**k,'bg':(0,0,0)}); it=[]; us=[]
    for n,o,yaw in L:
        if not isinstance(n,str): us.append((n,o,yaw)); continue
        p=n if n.endswith('.drs') else path(n); y=math.radians(yaw); R=np.array([[math.cos(y),0,-math.sin(y)],[0,1,0],[math.sin(y),0,math.cos(y)]])
        for m in load_static(p): it.append((m['V']@R+np.array(o),m['N']@R,m,tx(m['tex'][0][1],os.path.dirname(p))))
    dc=[q for q in it if 'decal' in q[2]['tex'][0][1]]; it=[q for q in it if 'decal' not in q[2]['tex'][0][1]]
    if dc:
        o0=c.o.copy(); al=Canvas(w,h,**{**k,'bg':(0,0,0)}); 
        for V,N,m,t in dc:
            n=m['tex'][0][1]; q=next(x for x in(NEWD,NOWD) if os.path.exists(f'{x}/{n}.dds')); A=np.array(Image.open(f'{q}/{n}.dds').convert('RGBA'))[...,3]; ta=np.ascontiguousarray(np.dstack([A]*3+[np.full(A.shape,255,'u1')])); f=m['F']; d=(np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]])[:,1]<0); f=f.copy()
            for f_ in(f,f[:,::-1]): c.mesh(V,np.tile([0,1.,0],(len(V),1)),m['UV'],f_,np.dstack([t[0][...,:3],np.zeros(t[0].shape[:2],'u1')]).copy(order='C')); al.mesh(V,N,m['UV'],f_,ta)
        c.z[:]=0; A=np.sqrt(np.clip(al.o,0,1)); A=np.where(al.z[...,None]>0,A,0); c.o[:]=o0*(1-A)+c.o*A
    for V,N,m,t in it: c.shadow(V,m['F'])
    for n,o,yaw in us: n.draw(c,g,None,0,o,yaw)
    for V,N,m,t in it: c.mesh(V,N,m['UV'],m['F'],t[0]); g.mesh(V,N,m['UV'],m['F'],t[1])
    a=np.asarray(c.img()).astype('f4'); q=g.img(); sm=q.resize((w//4,h//4),Image.BOX); b=np.asarray(q.filter(ImageFilter.GaussianBlur(2))).astype('f4')*.18+sum(np.asarray(sm.filter(ImageFilter.GaussianBlur(r)).resize((w,h),Image.BILINEAR)).astype('f4')*.22 for r in(2,5)); return Image.fromarray(np.clip(255-(255-a)*(255-np.clip(b,0,255))/255,0,255).astype('u1'))
def tile(ims,cols=2):
    w,h=ims[0].size; o=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols))); [o.paste(i,(w*(j%cols),h*(j//cols))) for j,i in enumerate(ims)]; return o
