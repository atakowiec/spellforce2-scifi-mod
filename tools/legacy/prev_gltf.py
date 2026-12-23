import sys, bpy, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
f, out = sys.argv[-2], sys.argv[-1]
bpy.ops.import_scene.gltf(filepath=f)
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
mn=mathutils.Vector((1e9,)*3); mx=-mn
for o in objs:
    for v in o.bound_box:
        w=o.matrix_world@mathutils.Vector(v); mn=mathutils.Vector(map(min,mn,w)); mx=mathutils.Vector(map(max,mx,w))
c=(mn+mx)/2; s=max(mx-mn)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); bpy.context.scene.collection.objects.link(co)
co.location=c+mathutils.Vector((s*1.3,-s*1.3,s*0.9)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=co
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='TEXTURE'
sc.render.resolution_x=360; sc.render.resolution_y=420; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
print('BBOX',tuple(round(x,2) for x in mn),tuple(round(x,2) for x in mx))
