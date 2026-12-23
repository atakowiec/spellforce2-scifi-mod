import bpy,numpy as np,math,os
from mathutils import Vector
def reset(w=480,h=600,spp=24,bg=(.32,.36,.42),ground=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.max_bounces=4
    s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Standard'; s.render.use_persistent_data=True
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(*bg,1); W.node_tree.nodes['Background'].inputs[1].default_value=.9
    for loc,e,col,sz in (((-3,-4,5),420,(1,.95,.88),1.5),((4,-1,3),160,(.6,.8,1),2),((0,4,4),260,(.7,.85,1),2)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=col; l.size=sz; o=bpy.data.objects.new('l',l); o.location=loc; o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(o)
    if ground:
        me=bpy.data.meshes.new('g'); q=40; me.from_pydata([(-q,-q,0),(q,-q,0),(q,q,0),(-q,q,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.1,.115,.12,1); me.materials.append(m); s.collection.objects.link(bpy.data.objects.new('g',me))
_im={}
def mat(col,spec=None,team=None,glow=None):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    def img(p,cs):
        i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name=cs; i.alpha_mode='CHANNEL_PACKED'; t=n.nodes.new('ShaderNodeTexImage'); t.image=i; return t
    c=img(col,'sRGB'); out=c.outputs['Color']
    if spec:
        s=img(spec,'Non-Color'); n.links.new(s.outputs['Color'],b.inputs['Specular IOR Level']); b.inputs['Roughness'].default_value=.45
        if team:
            mx=n.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MIX'; mu=n.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1
            n.links.new(out,mu.inputs[6]); mu.inputs[7].default_value=(*team,1); n.links.new(s.outputs['Alpha'],mx.inputs[0]); n.links.new(mu.outputs[2],mx.inputs[6]); n.links.new(out,mx.inputs[7]); out=mx.outputs[2]
    n.links.new(out,b.inputs['Base Color'])
    if glow: # approximates in-game look of bright texels
        g=img(glow,'sRGB'); n.links.new(g.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.6
    return m
def add(V,F,UV,m,N=None,off=(0,0,0),name='o'):
    """game coords (LH, y up) -> blender (x,z,y), winding reversed"""
    P=np.c_[V[:,0]+off[0],V[:,2]+off[1],V[:,1]+off[2]]; f=np.asarray(F)[:,::-1]
    me=bpy.data.meshes.new(name); me.from_pydata(P.tolist(),[],f.tolist()); u=me.uv_layers.new(); vi=np.asarray(f).ravel(); uv=np.c_[UV[vi,0],1-UV[vi,1]]; u.data.foreach_set('uv',uv.astype('f4').ravel()); me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if N is not None: me.normals_split_custom_set_from_vertices(np.c_[N[:,0],N[:,2],N[:,1]].tolist())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def shot(path,az=25,el=12,dist=5,target=(0,0,1.05),lens=60):
    s=bpy.context.scene; a,e=math.radians(az),math.radians(el); c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
    t=Vector(target); o.location=t+Vector((-math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist; o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); s.render.filepath=path; bpy.ops.render.render(write_still=True)
