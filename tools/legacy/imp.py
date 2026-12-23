import sys, os, bpy, addon_utils, math, mathutils
sys.path.insert(0,'/tmp/srp')
import sr_impex
sr_impex.register()
bpy.ops.wm.read_factory_settings(use_empty=True)
sr_impex.register() if not hasattr(bpy.types,'IMPORT_SCENE_OT_drs') else None
f=sys.argv[-2]; out=sys.argv[-1]
try:
    r=bpy.ops.import_scene.drs(filepath=f)
    print('IMPORT RESULT',r)
except Exception as e:
    import traceback; traceback.print_exc()
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
print('mesh objects',len(objs),[ (o.name,len(o.data.vertices),len(o.data.polygons)) for o in objs][:8])
if objs:
    mn=mathutils.Vector((1e9,)*3); mx=-mn
    for o in objs:
        for v in o.bound_box:
            w=o.matrix_world@mathutils.Vector(v); mn=mathutils.Vector(map(min,mn,w)); mx=mathutils.Vector(map(max,mx,w))
    c=(mn+mx)/2; size=max(mx-mn)
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); bpy.context.scene.collection.objects.link(co)
    co.location=c+mathutils.Vector((size*1.2,-size*1.2,size*0.9)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler()
    bpy.context.scene.camera=co
    sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='TEXTURE'
    sc.render.resolution_x=640; sc.render.resolution_y=480; sc.render.filepath=out
    bpy.ops.render.render(write_still=True); print('rendered',out)
