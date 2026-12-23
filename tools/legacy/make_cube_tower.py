import sys, os, bpy, addon_utils, math, mathutils, bmesh
sys.path.insert(0,'/tmp/srp'); import sr_impex; sr_impex.register()
bpy.ops.wm.read_factory_settings(use_empty=True)
tpl, glb, out = sys.argv[-3], sys.argv[-2], sys.argv[-1]
bpy.ops.import_scene.drs(filepath=tpl)
tgt=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith('CDspMeshFile')][0]
mn=mathutils.Vector((1e9,)*3); mx=-mn
for v in tgt.bound_box:
    w=tgt.matrix_world@mathutils.Vector(v); mn=mathutils.Vector(map(min,mn,w)); mx=mathutils.Vector(map(max,mx,w))
print('TEMPLATE world bbox',tuple(round(x,2) for x in mn),tuple(round(x,2) for x in mx))
# import the internet cube
before=set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=glb)
cube=[o for o in bpy.data.objects if o not in before and o.type=='MESH'][0]
bm=bmesh.new(); bm.from_mesh(cube.data); bm.transform(cube.matrix_world)
bmesh.ops.triangulate(bm, faces=bm.faces[:])
vs=[v.co for v in bm.verts]; cmn=mathutils.Vector(map(min,*vs)) if False else mathutils.Vector((min(v.x for v in vs),min(v.y for v in vs),min(v.z for v in vs))); cmx=mathutils.Vector((max(v.x for v in vs),max(v.y for v in vs),max(v.z for v in vs)))
# target box in template world space: footprint centred where template is, Realm tower size (game x=2.6 wide, depth 4.8, height 5)
center=(mn+mx)/2; up_axis=max(range(3),key=lambda i:(mx-mn)[i])
size=[4.8,2.6,5.0]
for v in bm.verts:
    t=[(v.co[i]-cmn[i])/(cmx[i]-cmn[i]) for i in range(3)]  # 0..1
    w=mathutils.Vector(((t[0]-0.5)*size[0], (t[1]-0.5)*size[1], t[2]*size[2]))
    v.co=tgt.matrix_world.inverted()@w
# keep uv layer name the template uses
me=bpy.data.meshes.new('cube_tower'); bm.to_mesh(me); bm.free()
if tgt.data.uv_layers and me.uv_layers: me.uv_layers[0].name=tgt.data.uv_layers[0].name
for a in tgt.data.attributes:
    pass
mat=tgt.material_slots[0].material
me.materials.append(mat)
old=tgt.data; tgt.data=me
bpy.data.objects.remove(cube)
# point material at Realm Tower textures
for n in mat.node_tree.nodes:
    if n.type=='TEX_IMAGE' and n.image is not None:
        kind='col' if '_col' in n.image.name else 'spec'
        img=bpy.data.images.load(f'/tmp/work/building_realm_tower_id1_{kind}.dds'); n.image=img
        print('texture slot',n.label,'->',img.name)
me.update(); bpy.context.view_layer.update(); mn2=mathutils.Vector((1e9,)*3); mx2=-mn2
for v in tgt.bound_box:
    w=tgt.matrix_world@mathutils.Vector(v); mn2=mathutils.Vector(map(min,mn2,w)); mx2=mathutils.Vector(map(max,mx2,w))
print('NEW world bbox',tuple(round(x,2) for x in mn2),tuple(round(x,2) for x in mx2),'verts',len(me.vertices),'tris',len(me.polygons))
for o in bpy.context.scene.objects: o.select_set(True)
print('EXPORT',bpy.ops.export_scene.drs(filepath=out, flip_normals=True))
