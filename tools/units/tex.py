import bpy,bmesh; from asm import *; import cairocffi as cairo,math,sys
from PIL import Image,ImageFilter
TS=512 if LITE else 1024
rng=np.random.default_rng(7)
def unwrap(k,margin,ang):
    """weld -> smart project -> per-loop uv"""
    me=bpy.data.meshes.new('u'); V=np.round(k['V'],6); 
    key=np.c_[V,np.zeros(len(V))]; 
    # weld per part only
    part=np.zeros(len(V),int); part[k['F'].ravel()]=np.repeat(k['isl']//4,3); uq,inv=np.unique(np.c_[V,part],axis=0,return_inverse=True); inv=inv.ravel()
    me.from_pydata(uq[:,:3].tolist(),[],inv[k['F']].tolist()); assert len(me.polygons)==len(k['F'])
    o=bpy.data.objects.new('u',me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(ang),island_margin=margin,area_weight=0.,margin_method='FRACTION',rotate_method='AXIS_ALIGNED'); bpy.ops.object.mode_set(mode='OBJECT')
    uv=np.zeros(len(me.loops)*2,'f4'); me.uv_layers.active.data.foreach_get('uv',uv); return uv.reshape(-1,3,2),o
BK=dict(ao=.16,bev=.007,ns=14,spp=48)   # metres; buildings use larger values
def bake(objs,occl,size,uvs,ks):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=BK['spp']; s.cycles.use_denoising=False; s.render.bake.margin=6
    img=bpy.data.images.new('b',size,size,float_buffer=True); img.colorspace_settings.name='Non-Color'
    m=bpy.data.materials.new('b'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new
    ao=N('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=BK['ao']; ao.samples=8
    bv=N('ShaderNodeBevel'); bv.inputs['Radius'].default_value=BK['bev']; bv.samples=6; geo=N('ShaderNodeNewGeometry'); dot=N('ShaderNodeVectorMath'); dot.operation='DOT_PRODUCT'; n.links.new(bv.outputs[0],dot.inputs[0]); n.links.new(geo.outputs['Normal'],dot.inputs[1])
    ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=BK['ns']; ns.inputs['Detail'].default_value=6; tc=N('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],ns.inputs['Vector'])
    c=N('ShaderNodeCombineColor'); n.links.new(ao.outputs['AO'],c.inputs[0]); n.links.new(dot.outputs['Value'],c.inputs[1]); n.links.new(ns.outputs[0],c.inputs[2]); em=N('ShaderNodeEmission'); n.links.new(c.outputs[0],em.inputs[0]); out=N('ShaderNodeOutputMaterial'); n.links.new(em.outputs[0],out.inputs[0])
    t=N('ShaderNodeTexImage'); t.image=img; n.nodes.active=t
    for o in bpy.context.scene.objects: o.select_set(False)
    first=True
    for o in objs:
        o.data.materials.clear(); o.data.materials.append(m)
        for x in bpy.context.scene.objects: x.select_set(False)
        o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='EMIT',use_clear=first); first=False
    a=np.array(img.pixels[:],'f4').reshape(size,size,4)[::-1]; return a[...,:3],a[...,3]
# sRGB base colours, spec grey, team mask
PAL={HULL:((168,174,180),34),DARK:((44,48,56),44),TEAM:((232,232,236),36),GLOW:((70,225,255),10),ORNG:((214,106,28),34),STEEL:((104,112,122),78)}
GLOWS=[GLOW]; HOOK=[]     # buildings: more glowing materials, extra painting (kit_b.py)
def paint(k,uv,size):
    """base colour + details with cairo at 2x; returns rgb, material-id map"""
    S=size*2; sf=cairo.ImageSurface(cairo.FORMAT_RGB24,S,S); c=cairo.Context(sf); c.set_source_rgb(.2,.21,.23); c.paint(); ids=cairo.ImageSurface(cairo.FORMAT_RGB24,S,S); d=cairo.Context(ids); d.set_antialias(cairo.ANTIALIAS_NONE)
    P=uv.copy(); P[...,1]=1-P[...,1]; P*=S
    for ps in (0,1):
        for f in np.argsort(k['m']!=HULL,kind='stable'):
            q=P[f]; col=np.array(PAL[k['m'][f]][0])/255
            for ctx,cl,lw in ((c,col,9),(d,(0,0,(k['m'][f]*24+10)/255),7)):
                ctx.set_source_rgb(*cl); ctx.move_to(*q[0]); ctx.line_to(*q[1]); ctx.line_to(*q[2]); ctx.close_path(); ctx.set_line_width(lw if ps==0 else 1); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    for h_ in HOOK: h_(k,P,S,c)
    vuv={}
    for f in range(len(k['F'])):
        for j in range(3): vuv.setdefault(int(k['F'][f][j]),{})[int(k['isl'][f])]=P[f][j]
    def path(q,ctx=c):
        ctx.move_to(*q[0]); [ctx.line_to(*x) for x in q[1:]]; ctx.close_path()
    for cp in k['caps']:
        for w,cn in ((0,'c0'),(1,'c1')):
            i0,n,_=cp[cn]; q=[vuv.get(i0+i,{}).get(cp['part']*4+w) for i in range(n)]
            if cp['det'] is None or any(x is None for x in q): continue
            q=np.array(q); e=np.linalg.norm(q-np.roll(q,-1,0),axis=1); mn=np.ptp(q,axis=0).min(); hull=np.array(PAL[cp['mat']][0])/255
            if mn<26: continue
            def line(o,col,lw,al=1):
                path(inset(q,o)); c.set_source_rgba(*col,al); c.set_line_width(lw); c.stroke()
            if cp['det']=='panel':
                o=max(7,min(15,mn*.13)); line(o,hull*.38,3.2); line(o+3.2,np.minimum(hull*1.22,1),1.8,.8)
                r=inset(q,o*2.0+3)
                if mn>70:
                    for x,l in zip(r,e):
                        c.arc(*x,3.6,0,7); c.set_source_rgb(*hull*.45); c.fill(); c.arc(x[0]-.8,x[1]-.8,2.0,0,7); c.set_source_rgb(*np.minimum(hull*1.15,1)); c.fill()
            if cp['det']=='haz':
                a=np.argmax(e); u=nrm(q[(a+1)%n]-q[a]); v=np.array([-u[1],u[0]]); d_=nrm(u+v); w_=np.array([-d_[1],d_[0]]); cen=q.mean(0); c.save(); path(q); c.clip(); st=max(16,min(34,mn*.42))
                for t in np.arange(-S/2,S/2,st*2): A=cen+w_*t-d_*S; B=cen+w_*t+d_*S; c.move_to(*A); c.line_to(*B); c.set_source_rgb(.07,.07,.08); c.set_line_width(st); c.stroke()
                c.restore(); line(2.5,hull*.35,2.5)
            if cp['det'] in('vent','stripe'):
                r=inset(q,6 if cp['det']=='vent' else 3); a=np.argmax(e); u=nrm(q[(a+1)%n]-q[a]); v=np.array([-u[1],u[0]]); cen=q.mean(0); c.save(); path(r); c.clip(); 
                if cp['det']=='vent':
                    c.set_source_rgb(.05,.055,.065); c.paint()
                    for t in np.arange(-S,S,13.):
                        A=cen+u*t-v*S; B=cen+u*t+v*S; c.move_to(*A); c.line_to(*B); c.set_source_rgb(.30,.33,.37); c.set_line_width(5); c.stroke()
                else:
                    for t in (-22,-8,6):
                        w2=u+v*.0; A=cen+u*t-v*S; B=cen+u*t+v*S; c.move_to(*A); c.line_to(*B); c.set_source_rgb(*hull*.36); c.set_line_width(5); c.stroke()
                c.restore(); line(3,hull*.4,2.5)
    for f,i,j,kd in k.get('edges',()):                       # seams between armour segments, painted along mesh edges
        A,B_=P[f][i],P[f][j]; u=B_-A; L=np.linalg.norm(u)
        if L<4: continue
        hull=np.array(PAL[k['m'][f]][0])/255; v=np.array([-u[1],u[0]])/L; v=v if v@(P[f].mean(0)-A)>0 else -v; c.set_line_cap(cairo.LINE_CAP_BUTT)
        for o,cl,w in((1.6,hull*.30,4.2),(5.2,np.minimum(hull*1.25,1),1.8)): c.move_to(*(A+v*o)); c.line_to(*(B_+v*o)); c.set_source_rgb(*cl); c.set_line_width(w); c.stroke()
    def arr(s): return np.ndarray((S,S,4),'u1',s.get_data()).copy()[...,2::-1]
    col=np.array(Image.fromarray(arr(sf)).resize((size,size),Image.LANCZOS)); idm=(arr(ids)[::2,::2,2].astype(int)-10+12)//24; return col,idm
def finish_tex(col,idm,b,size,name,cov=None):
    from scipy.ndimage import distance_transform_edt as edt
    ao,edge,noise=b[...,0],b[...,1],b[...,2]; A=np.clip(ao,0,1)**1.25; E=np.clip((.985-edge)/.22,0,1); f=col.astype('f4')/255; glow=np.isin(idm,GLOWS)
    shade=(.34+.66*A)[...,None]; g=np.clip((noise-.36)/.3,0,1)[...,None]; out=f*shade*(.86+.18*g)
    fine=rng.normal(0,.012,(size,size,1)); out+=fine
    # worn bright edges on armour, only where noise lets them through
    wear=(E*np.clip((noise-.40)/.16,0,1))[...,None]*np.where(np.isin(idm,[HULL,DARK,ORNG,STEEL]),1,.35)[...,None]; hi=np.where((idm==DARK)[...,None],np.array([.42,.45,.5]),np.array([.86,.89,.92])); out=out*(1-.62*wear)+hi*.62*wear
    cav=np.clip((.55-A)/.4,0,1)[...,None]; out*=1-.35*cav
    out=np.where(glow[...,None],np.clip(f*(1.02),0,1),out); out=np.clip(out,0,1)
    sp=np.zeros((size,size)); [sp.__setitem__(idm==m,v[1]) for m,v in PAL.items()]; sp=np.clip(sp*(.55+.55*A)+wear[...,0]*36,0,110)
    ii=edt(b[...,2]<=.01,return_distances=False,return_indices=True); out=out[ii[0],ii[1]]; sp=sp[ii[0],ii[1]]; idm=idm[ii[0],ii[1]]; sp=np.clip(sp,0,110)
    a=np.where(idm==TEAM,0,255).astype('u1'); C=np.dstack([(out*255).astype('u1'),np.full((size,size),255,'u1')]); s3=np.repeat(sp.astype('u1')[...,None],3,2); s3[...,2]=np.clip(s3[...,2]*1.12,0,255)
    Image.fromarray(C).save(WORK+'/'+name+'_col.png'); Image.fromarray(np.dstack([s3,a])).save(WORK+'/'+name+'_spec.png')
def split(k,uv):
    """display verts = unique (vertex, uv)"""
    key=np.c_[k['F'].ravel(),np.round(uv.reshape(-1,2)*65536)].astype(int); uq,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); vi=uq[:,0]; UV=uv.reshape(-1,2)[ix].copy(); UV[:,1]=1-UV[:,1]
    return dict(V=k['V'][vi],N=k['N'][vi],UV=UV,b=k['b'][vi],F=inv.reshape(-1,3),lowV=k['lowV'],lowF=k['lowF'],lowb=k['lowb'])
def cat(a,b):
    q={}
    for n in a: 
        if n=='F': q[n]=np.r_[a[n],b[n]+len(a['V'])]
        elif n=='lowF': q[n]=np.r_[a[n],b[n]+len(a['lowV'])]
        elif n=='isl': q[n]=np.r_[a[n],b[n]+a['isl'].max()//4*4+4]
        elif n=='caps': 
            pn=a['isl'].max()//4+1; q[n]=a[n]+[dict(c,c0=(c['c0'][0]+len(a['V']),*c['c0'][1:]),c1=(c['c1'][0]+len(a['V']),*c['c1'][1:]),part=c['part']+pn) for c in b[n]]
        elif n=='edges': q[n]=[tuple(x) for x in a[n]]+[(x[0]+len(a['F']),*x[1:]) for x in b[n]]
        else: q[n]=np.r_[a[n],b[n]]
    return q
if __name__=='__main__':
    import pickle
    C,R_,Gn=[fixw(k) for k in make()]; nc=len(C['F']); both=cat(C,R_)
    bpy.ops.wm.read_factory_settings(use_empty=True); W=bpy.data.worlds.new('w'); bpy.context.scene.world=W
    uv,o=unwrap(both,.0035,58); L=mirror(R_); me=bpy.data.meshes.new('occ'); me.from_pydata(L['V'].tolist(),[],L['F'].tolist()); oc=bpy.data.objects.new('occ',me); bpy.context.scene.collection.objects.link(oc)
    b,cv=bake([o],None,TS,None,None); col,idm=paint(both,uv,TS); finish_tex(col,idm,b,TS,'mech',cv)
    sc=split(dict(both,F=both['F'][:nc]),uv[:nc]); sr=split(dict(both,F=both['F'][nc:]),uv[nc:])
    for q,k in ((sc,C),(sr,R_)): q['lowV'],q['lowF'],q['lowb']=k['lowV'],k['lowF'],k['lowb']
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.world=bpy.data.worlds.new('w')
    uvg,o=unwrap(Gn,.006,58); b,cv=bake([o],None,TS//2,None,None); col,idm=paint(Gn,uvg,TS//2); finish_tex(col,idm,b,TS//2,'rifle',cv); sg=split(Gn,uvg)
    pickle.dump(dict(center=sc,right=sr,rifle=sg),open(WORK+'/model.pkl','wb')); print('verts',len(sc['V']),len(sr['V']),len(sg['V']),'uv cover',np.abs(np.cross(np.c_[uv[:,1]-uv[:,0],np.zeros(len(uv))],np.c_[uv[:,2]-uv[:,0],np.zeros(len(uv))])[:,2]).sum()/2)
