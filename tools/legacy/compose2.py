import bpy, bmesh, mathutils, math, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
D='/tmp/KayKit-Space-Base-Bits-1.0/addons/kaykit_space_base_bits/Assets/gltf/'
# (model, x, y, z, rot_deg)  -- KayKit units, z up
import json,sys
layout=json.loads(sys.argv[-2]); OUT=sys.argv[-1]
_unused=[('basemodule_C',0,0,0,0),('basemodule_E',0,0,1.0,180),
        ('basemodule_garage',-2.05,0.1,0,90),('roofmodule_solarpanels',-2.05,0.1,1.0,0),
        ('basemodule_A',2.05,0.1,0,-90),('roofmodule_solarpanels',2.05,0.1,1.0,45),
        ('structure_tall',0,2.1,0,0),('landingpad_large',0,2.1,2.0,0),
        ('cargodepot_A',-2.0,2.1,0,0),('windturbine_tall',2.0,2.2,0,0),
        ('lander_A',-1.9,-2.0,0,30),('cargo_A_stacked',1.9,-2.0,0,-20),('landingpad_small',0,-2.1,0,0)]
objs=[]
for name,x,y,z,r in layout:
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=D+name+'.gltf')
    new=[o for o in bpy.data.objects if o not in before]
    root=[o for o in new if o.parent is None]
    for o in root: o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(r))
    bpy.context.view_layer.update()
    objs+= [o for o in new if o.type=='MESH']
V=[];N=[];UV=[];F=[]
for o in objs:
    me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    me.transform(o.matrix_world); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
    me.calc_loop_triangles() if hasattr(me,'calc_loop_triangles') else None
    uvl=me.uv_layers.active.data
    for t in me.loop_triangles:
        base=len(V)
        for li in t.loops:
            L=me.loops[li]; co=me.vertices[L.vertex_index].co; n=L.normal
            V.append(tuple(co)); N.append(tuple(n)); UV.append(tuple(uvl[li].uv))
        F.append((base,base+1,base+2))
np.savez(OUT,V=np.array(V,'f4'),N=np.array(N,'f4'),UV=np.array(UV,'f4'),F=np.array(F,'i4'))
print('RAW',len(V),len(F),np.array(V).min(0),np.array(V).max(0))
