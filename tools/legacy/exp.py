import sys, bpy, io, contextlib, traceback
sys.path.insert(0,'/tmp/srp')
import sr_impex; sr_impex.register()
bpy.ops.wm.read_factory_settings(use_empty=True)
f=sys.argv[-2]; out=sys.argv[-1]
print('IMPORT',bpy.ops.import_scene.drs(filepath=f))
# select collection/objects
for o in bpy.context.scene.objects: o.select_set(True)
try:
    print('EXPORT',bpy.ops.export_scene.drs(filepath=out))
except Exception as e:
    traceback.print_exc()
from sr_impex.definitions.drs_definitions import DRS
import os
if os.path.exists(out):
    d=DRS().read(out); m=d.cdsp_mesh_file.meshes
    print('REREAD OK meshes',len(m),'verts',sum(x.vertex_count for x in m),'tris',sum(x.face_count for x in m),'nodes',[getattr(n,'name','') for n in d.nodes])
