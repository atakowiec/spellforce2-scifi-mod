import bpy, bmesh, math, numpy as np, json, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
SP='/tmp/KayKit-Space-Base-Bits-1.0/addons/kaykit_space_base_bits/Assets/gltf/'
CT='/tmp/KayKit-City-Builder-Bits-1.0/addons/kaykit_city_builder_bits/Assets/gltf/'
layout=json.loads(sys.argv[-2]); OUT=sys.argv[-1]
# atlas quadrant (u offset, v offset in Blender UV space, v up): S=space TL, C=city TR, G=green space BL
QO={'S':(0,0.5),'C':(0.5,0.5),'G':(0,0)}
V=[];N=[];UV=[];F=[]
for item in layout:
    name,x,y,z,r=item[:5]; sc=item[5] if len(item)>5 else 1.0; tag=item[6] if len(item)>6 else 'S'
    path=(CT if tag=='C' else SP)+name+'.gltf'
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path)
    new=[o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.parent is None]: o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(r)); o.scale=(sc,sc,sc)
    bpy.context.view_layer.update()
    du,dv=QO[tag]
    for o in [o for o in new if o.type=='MESH']:
        me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.transform(o.matrix_world)
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(me); bm.free()
        uvl=me.uv_layers.active.data
        for t in me.loop_triangles:
            b0=len(V)
            for li in t.loops:
                L=me.loops[li]; V.append(tuple(me.vertices[L.vertex_index].co)); N.append(tuple(L.normal))
                u,v=uvl[li].uv; u=min(max(u,0.001),0.999); v=min(max(v,0.001),0.999); UV.append((u*0.5+du,v*0.5+dv))
            F.append((b0,b0+1,b0+2))
np.savez(OUT,V=np.array(V,'f4'),N=np.array(N,'f4'),UV=np.array(UV,'f4'),F=np.array(F,'i4'))
print('RAW',len(V),len(F),np.array(V).min(0).round(2),np.array(V).max(0).round(2))
