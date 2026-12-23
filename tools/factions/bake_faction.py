# Blender: compose groups of pieces, join, unwrap, bake diffuse colour to one texture per group, export arrays
import bpy, bmesh, mathutils, math, sys, os, json, numpy as np
blend,spec,outdir,fac=sys.argv[-4:]
bpy.context.preferences.filepaths.use_scripts_auto_execute=False
bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False, use_scripts=False)
root=os.path.dirname(blend); files={}
for dp,dn,fn in os.walk(root):
    for f in fn: files.setdefault(os.path.splitext(f)[0].lower(),os.path.join(dp,f))
for im in bpy.data.images:
    if im.source!='FILE': continue
    p=bpy.path.abspath(im.filepath)
    if not os.path.exists(p):
        st=os.path.splitext(os.path.basename(p))[0].lower()
        c=files.get(st) or files.get(st.replace('_edited','')) or files.get(st+'_edited')
        if c: im.filepath=c
    try: im.reload()
    except: pass
BT=os.path.join(root,'baked_textures')
def baked_mat(o):
    n=o.name.strip()
    for cand in (n+'_diff_edited.jpg',n+'_diff.jpg',n+'_diff.png'):
        p=os.path.join(BT,cand)
        if os.path.exists(p):
            m=bpy.data.materials.new(n+'_baked'); m.use_nodes=True; nt=m.node_tree
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p,check_existing=True)
            nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
            o.data.materials.clear(); o.data.materials.append(m); return
def tint(im,fn):
    px=im.pixels[:]
    if im.size[0]==0: return
    a=np.array(px,dtype=np.float32).reshape(-1,4); fn(a); im.pixels[:]=a.ravel()
if fac=='clan':
    for o in bpy.data.objects:
        if o.type=='MESH': baked_mat(o)
    def warm(a):   # scrap-war: warmer, rustier, a bit more contrast
        a[:,0]*=1.12; a[:,1]*=0.95; a[:,2]*=0.78; a[:,:3]=np.clip((a[:,:3]-0.5)*1.12+0.5,0,1)
    for im in bpy.data.images:
        if im.source=='FILE' and ('_diff' in im.name or im.name.lower().endswith(('.jpg','.png'))): tint(im,warm)
if fac=='pact':
    def violet(a):
        r,g,b=a[:,0],a[:,1],a[:,2]; green=(g>r*1.15)&(g>b*1.1)
        if green.mean()>0.02:
            v=a[green,1].copy(); a[green,0]=np.clip(v*1.0,0,1); a[green,1]=v*0.22; a[green,2]=np.clip(v*1.25,0,1)
        a[:,:3]*=0.78
    for im in bpy.data.images:
        if im.source=='FILE': tint(im,violet)
sc=bpy.context.scene; src={o.name:o for o in sc.objects if o.type=='MESH'}
sc.render.engine='CYCLES'; sc.cycles.samples=1; sc.cycles.device='CPU'
G=json.load(open(spec))
for g in G:
    name=g['name']; made=[]
    bpy.ops.object.select_all(action='DESELECT')
    for it in g['items']:
        pname,x,y,size,rot=it[:5]; z=it[5] if len(it)>5 else 0
        s=src[pname]; o=s.copy(); o.data=s.data.copy(); sc.collection.objects.link(o)
        o.rotation_euler=(s.rotation_euler[0],s.rotation_euler[1],s.rotation_euler[2]+math.radians(rot))
        bpy.context.view_layer.update()
        W=[o.matrix_world@mathutils.Vector(v) for v in o.bound_box]; mn=mathutils.Vector([min(w[j] for w in W) for j in range(3)]); mx=mathutils.Vector([max(w[j] for w in W) for j in range(3)])
        o.scale=o.scale*(size/max(mx-mn)); bpy.context.view_layer.update()
        W=[o.matrix_world@mathutils.Vector(v) for v in o.bound_box]; mn=mathutils.Vector([min(w[j] for w in W) for j in range(3)]); mx=mathutils.Vector([max(w[j] for w in W) for j in range(3)])
        o.location+=mathutils.Vector((x-(mn.x+mx.x)/2, y-(mn.y+mx.y)/2, z-mn.z))
        if o.data.uv_layers: o.data.uv_layers[0].name='orig'
        else: o.data.uv_layers.new(name='orig')
        while len(o.data.uv_layers)>1: o.data.uv_layers.remove(o.data.uv_layers[1])
        made.append(o)
    for o in made: o.select_set(True)
    bpy.context.view_layer.objects.active=made[0]
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    if len(made)>1: bpy.ops.object.join()
    J=bpy.context.view_layer.objects.active; me=J.data
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
    bl=me.uv_layers.new(name='bake'); me.uv_layers.active=bl
    for l in me.uv_layers: l.active_render=(l.name=='orig')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.006, area_weight=0.0, correct_aspect=True, scale_to_bounds=True)
    bpy.ops.object.mode_set(mode='OBJECT')
    R=g.get('tex',1024); img=bpy.data.images.new(name+'_bake',R,R)
    for m in me.materials:
        if m is None: continue
        if not m.use_nodes: m.use_nodes=True
        t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.name='BAKE_TGT'; t.image=img; m.node_tree.nodes.active=t
    bpy.ops.object.select_all(action='DESELECT'); J.select_set(True); bpy.context.view_layer.objects.active=J
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, uv_layer='bake', margin=6, use_clear=True)
    img.filepath_raw=os.path.join(outdir,name+'.png'); img.file_format='PNG'; img.save()
    for m in me.materials:
        if m and 'BAKE_TGT' in m.node_tree.nodes: m.node_tree.nodes.remove(m.node_tree.nodes['BAKE_TGT'])
    uv=me.uv_layers['bake'].data; V=[];N=[];UV=[];F=[]
    for t in me.loop_triangles:
        b0=len(V)
        for li in t.loops:
            V.append(tuple(me.vertices[me.loops[li].vertex_index].co)); N.append(tuple(me.corner_normals[li].vector)); UV.append(tuple(uv[li].uv))
        F.append((b0,b0+1,b0+2))
    np.savez(os.path.join(outdir,name+'.npz'),V=np.array(V,'f4'),N=np.array(N,'f4'),UV=np.array(UV,'f4'),F=np.array(F,'i4'))
    print('BAKED',name,len(F),flush=True)
    bpy.data.objects.remove(J,do_unlink=True)
