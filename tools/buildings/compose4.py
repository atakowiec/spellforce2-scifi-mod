# Blender: import KayKit parts per layout, bake to triangles with atlas UVs (8-tile 4x2 sheet)
import bpy, bmesh, math, numpy as np, json, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
import os
A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets')
SP=os.path.join(A,'kaykit_space')+os.sep
CT=os.path.join(A,'kaykit_city')+os.sep
ORDER=['S','C','G','P','V','R','B','Y']
layout=json.loads(open(sys.argv[-2]).read()); OUT=sys.argv[-1]
V=[];N=[];UV=[];F=[]
for item in layout:
    name,x,y,z,r=item[:5]; sc=item[5] if len(item)>5 else 1.0; tag=item[6] if len(item)>6 else 'S'
    i=ORDER.index(tag); du=(i%4)*0.25; dv=0.5 if i<4 else 0.0
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=(CT if tag=='C' else SP)+name+'.gltf')
    new=[o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.parent is None]:
        o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(r)); o.scale=(sc,sc,sc) if not isinstance(sc,list) else sc
    bpy.context.view_layer.update()
    for o in [o for o in new if o.type=='MESH']:
        me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.transform(o.matrix_world)
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
        uvl=me.uv_layers.active.data
        for t in me.loop_triangles:
            b0=len(V)
            for li in t.loops:
                L=me.loops[li]; V.append(tuple(me.vertices[L.vertex_index].co)); N.append(tuple(L.normal))
                u,v=uvl[li].uv; u=min(max(u,0.002),0.998); v=min(max(v,0.002),0.998); UV.append((u*0.25+du,v*0.5+dv))
            F.append((b0,b0+1,b0+2))
np.savez(OUT,V=np.array(V,'f4').reshape(-1,3),N=np.array(N,'f4').reshape(-1,3),UV=np.array(UV,'f4').reshape(-1,2),F=np.array(F,'i4').reshape(-1,3))
print('RAW',len(V),len(F))
