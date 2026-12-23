import sys, os, bpy, addon_utils, math, mathutils
sys.path.insert(0,'/tmp/srp'); import sr_impex; sr_impex.register()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.drs(filepath=sys.argv[-1])
for o in bpy.context.scene.objects:
    if o.type=='MESH' and o.name.startswith('CDspMeshFile'):
        print('OBJ',o.name,'parent',o.parent.name if o.parent else None,'coll',[c.name for c in o.users_collection],'props',list(o.keys()))
        for ms in o.material_slots:
            m=ms.material; print('MAT',m.name,list(m.keys()))
            for n in m.node_tree.nodes:
                print('  node',n.type,n.name,n.label, getattr(getattr(n,'image',None),'name',None), getattr(getattr(n,'image',None),'filepath',None))
print('COLLS',[(c.name,[o.name for o in c.objects][:5]) for c in bpy.data.collections][:12])
