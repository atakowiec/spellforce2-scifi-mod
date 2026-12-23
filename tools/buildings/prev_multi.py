import bpy, mathutils, math, sys, os
KIT=os.path.dirname(os.path.abspath(__file__)); WORK=os.environ.get('SF2_WORK',os.path.join(os.path.dirname(KIT),'work'))
bpy.ops.wm.read_factory_settings(use_empty=True)
names=sys.argv[sys.argv.index('--')+1:]
img=bpy.data.images.load(os.path.join(os.path.dirname(KIT),'assets','textures','scifi_atlas.png'))
mat=bpy.data.materials.new('m'); mat.use_nodes=True; nt=mat.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Closest'
nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='TEXTURE'
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
objs=[]
for n in names:
    bpy.ops.wm.obj_import(filepath=os.path.join(WORK,f'{n}.obj'), up_axis='Y', forward_axis='NEGATIVE_Z'); o=bpy.context.selected_objects[0]; o.data.materials.clear(); o.data.materials.append(mat); objs.append(o)
for i,o in enumerate(objs):
    for p in objs: p.hide_render=(p is not o)
    bpy.context.view_layer.update(); W=[o.matrix_world@mathutils.Vector(v) for v in o.bound_box]; mn=mathutils.Vector([min(w[j] for w in W) for j in range(3)]); mx=mathutils.Vector([max(w[j] for w in W) for j in range(3)])
    c=(mn+mx)/2; d=max(mx-mn)*2.3; az,el=math.radians(-60),math.radians(30)   # look from the front (-z game = +y blender)
    co.location=c+mathutils.Vector((d*math.cos(el)*math.sin(az)*-1, d*math.cos(el)*math.cos(az)*1, d*math.sin(el)))
    co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler()
    sc.render.resolution_x=360; sc.render.resolution_y=480; sc.render.filepath=os.path.join(WORK,f'pv_{names[i]}.png'); bpy.ops.render.render(write_still=True)
