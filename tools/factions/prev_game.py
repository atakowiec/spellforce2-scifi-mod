import bpy, mathutils, math, sys, json, numpy as np
names=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='BLENDER_WORKBENCH'; sc.display.shading.light='STUDIO'; sc.display.shading.color_type='TEXTURE'; sc.display.shading.show_cavity=True
sc.render.resolution_x=280; sc.render.resolution_y=320; sc.render.resolution_percentage=100
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
for n in names:
    z=np.load(f'/tmp/sf2/bk/{n}_game.npz'); V=z['V']; F=z['F'].astype(int)
    me=bpy.data.meshes.new(n); P=[(v[0],-v[2],v[1]) for v in V]   # game -> blender (x, -z, y): front (-z) faces -y camera
    me.from_pydata(P,[],[tuple(f) for f in F]); me.update()
    uv=me.uv_layers.new(); 
    for poly in me.polygons:
        for li in poly.loop_indices: vi=me.loops[li].vertex_index; uv.data[li].uv=(V[vi,6],1-V[vi,7])
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/tmp/sf2/bk/{n}.png')
    m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m)
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o)
    mn=mathutils.Vector([min(p[i] for p in P) for i in range(3)]); mx=mathutils.Vector([max(p[i] for p in P) for i in range(3)])
    c=(mn+mx)/2; d=max(mx-mn)*2.0
    co.location=c+mathutils.Vector((d*0.55,-d*0.72,d*0.5)); co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/tmp/sf2/bk/pv_{n}.png'; bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(o)
