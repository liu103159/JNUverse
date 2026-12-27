import bpy,json
from mathutils import Vector
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
mats={}
groups=defaultdict(list)
for item in json.loads((root/'Data/campus.json').read_text()):
    c=item['color']; p=item['outline']; h=item['height']; z=item['z']
    if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p.reverse()
    n=len(p); verts=[(x,y,z) for x,y in p]; faces=[tuple(range(n))]
    if h:
        verts+=[(x,y,z+h) for x,y in p]
        faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh=bpy.data.meshes.new(item['name'])
    mesh.from_pydata(verts,[],faces); mesh.update()
    ob=bpy.data.objects.new(item['name'],mesh); sc.collection.objects.link(ob)
    ob['source']=item['source'];ob['height_m']=h
    if c not in mats:
        mat=bpy.data.materials.new(c)
        mat.diffuse_color=tuple((b/255)**2.2 for b in bytes.fromhex(c))+(1,)
        mat.use_nodes=True
        mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=mat.diffuse_color
        mats[c]=mat
    mesh.materials.append(mats[c])
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        for i in reversed(tri.vertices):
            x,y,z=verts[i];groups[c].extend((y,x,round(z,5)))
with (root/'Data/scene.txt').open('w') as f:
    for c,coords in groups.items():print(c,*coords,file=f)
bpy.ops.object.camera_add(location=(390,-1570,1580))
cam=bpy.context.object;cam.rotation_euler=(Vector((-14,28,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=1540;cam.data.clip_end=6000;sc.camera=cam
bpy.ops.object.light_add(type='SUN',location=(0,0,500))
sun=bpy.context.object;sun.rotation_euler=(.55,-.68,-.25);sun.data.energy=2.35;sun.data.angle=.09
sc.world=bpy.data.worlds.new('Sky');sc.world.color=(.52,.59,.65)
sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.max_bounces=2;sc.cycles.use_denoising=True
sc.render.resolution_x=1680;sc.render.resolution_y=1160;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Standard'
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        a=area.spaces.active;a.clip_end=10000;a.region_3d.view_distance=1120;a.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
sc.render.filepath='//Panyu.png'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Panyu.blend'),relative_remap=False)
bpy.ops.render.render(write_still=True)


