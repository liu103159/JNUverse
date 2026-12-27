import bpy,json
from mathutils import Vector
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
mats={}
groups=defaultdict(list)
import sys
sys.path.insert(0,str(root))
import detail
from facades import PLAQUE_X
from campus_axis import world
items=json.loads((root/'Data/campus.json').read_text())
parts=detail.build(items)
def emit(item,c,verts,faces):

    mesh=bpy.data.meshes.new(item['name'])
    mesh.from_pydata(verts,[],faces); mesh.update()
    ob=bpy.data.objects.new(item['name'],mesh); sc.collection.objects.link(ob)
    ob['source']=item['source'];ob['height_m']=item.get('height',0)+item.get('z',0) if item.get('height') else 0
    if c not in mats:
        mat=bpy.data.materials.new(c)
        mat.diffuse_color=tuple((b/255)**2.2 for b in bytes.fromhex(c))+(1,)
        surface = mat.node_tree.nodes.get("Principled BSDF")
        surface.inputs["Base Color"].default_value = mat.diffuse_color
        if item['name']=='Lake':
            surface.inputs["Roughness"].default_value = .21
            surface.inputs["Metallic"].default_value = .27
            nodes = mat.node_tree.nodes
            links = mat.node_tree.links
            noise = nodes.new('ShaderNodeTexNoise')
            noise.inputs['Scale'].default_value = 1.75
            noise.inputs['Detail'].default_value = 2
            coord = nodes.new('ShaderNodeTexCoord')
            bump = nodes.new('ShaderNodeBump')
            bump.inputs['Strength'].default_value = .22
            bump.inputs['Distance'].default_value = .075
            links.new(coord.outputs['Object'], noise.inputs['Vector'])
            links.new(noise.outputs['Fac'], bump.inputs['Height'])
            links.new(bump.outputs['Normal'], surface.inputs['Normal'])
        if c == 'd9e1e4':
            surface.inputs["Roughness"].default_value = .115
            surface.inputs["Metallic"].default_value = .96
        if c in ('364958', '324550', '304752', '3a505e'):
            surface.inputs["Roughness"].default_value = .19
            surface.inputs["Metallic"].default_value = .32
        mats[c]=mat
    mesh.materials.append(mats[c])
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        for i in reversed(tri.vertices):
            x,y,z=verts[i];groups[c].extend((round(y,3),round(x,3),round(z,3)))
for item in items:
    c=item['color']; p=item['outline']; h=item['height']; z=item['z']
    if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p.reverse()
    n=len(p); verts=[(x,y,z) for x,y in p]; faces=[tuple(range(n))]
    if h:
        verts+=[(x,y,z+h) for x,y in p]
        faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    emit(item,c,verts,faces)
for (name,c),(verts,faces) in parts.items():
    emit(dict(name=name,source='aerial-approximation'),c,verts,faces)
# Bake signage to triangles so UE and saved scenes have no font dependency.
def signage():
    from math import sin, cos
    from os import environ
    fontfile = Path(environ.get('JNU_FONT', 'C:/Windows/Fonts/simkai.ttf'))
    if not fontfile.is_file():
        print("No Chinese font. Set JNU_FONT to a local CJK .ttf to include signage.")
        return
    font = bpy.data.fonts.load(str(fontfile))
    curve = bpy.data.curves.new('Sign', 'FONT')
    curve.font = font
    curve.resolution_u = 3
    curve.align_x = 'CENTER'
    curve.align_y = 'CENTER'
    obj = bpy.data.objects.new('Sign', curve)
    sc.collection.objects.link(obj)

    def letters(name, color, text, place):
        points, faces = [], []
        for j, character in enumerate(text):
            curve.body = character
            bpy.context.view_layer.update()
            glyph = obj.to_mesh()
            glyph.calc_loop_triangles()
            for poly in glyph.loop_triangles:
                tri = [place(j, *glyph.vertices[i].co.xy) for i in poly.vertices]
                # Ignore sub-millimetre slivers lost to scene.txt rounding.
                xyz = [Vector(tuple(round(a,3) for a in v)) for v in tri]
                if (xyz[1]-xyz[0]).cross(xyz[2]-xyz[0]).length > .000005:
                    k = len(points)
                    points.extend(tri)
                    faces.append(tuple(range(k,k+len(tri))))
            obj.to_mesh_clear()
        emit(dict(name=name, source='aerial-approximation'), color, points, faces)

    def arc_text(text, radius, spacing, size):
        def arch(j, x, y):
            a = (j-(len(text)-1)/2)*spacing + x*size/radius
            r = radius + y*size
            return world(r*sin(a), 216.45, .25+r*detail.S*cos(a))
        letters('GateName', 'a77730', text, arch)

    arc_text('暨南大学', 16.94, .221, 1.53)
    arc_text('JINAN UNIVERSITY', 15.71, .032, .68)
    # Two columns of traditional characters approximate the seal, read from right.
    letters('LibraryName', '943e24', '圖書',
            lambda j,x,y: world(PLAQUE_X+1+1.99*x,-62.74,22.4-j*3.48+3.2*y))
    letters('LibraryName', '943e24', '館',
            lambda j,x,y: world(PLAQUE_X-1+2.05*x,-62.74,20.65+6.36*y))
    letters('CafeName', 'f1dfc0', '湖景餐厅',
            lambda j,x,y: world(25+(j-1.5)*.86+.63*x,-44.73,3.41+.95*y))
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(curve)
    bpy.data.fonts.remove(font)


signage()


# Still water effects stay out of the UE collision mesh.
def fountains():
    from math import sin, cos
    from random import Random
    rng = Random(2026)
    spray = bpy.data.curves.new('FountainSpray', 'CURVE')
    spray.dimensions = '3D'
    spray.bevel_depth = .016
    spray.bevel_resolution = 0
    mat = bpy.data.materials.new('Foam')
    mat.diffuse_color = (.81,.95,1,1)
    mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = mat.diffuse_color
    spray.materials.append(mat)

    def strand(points):
        line = spray.splines.new('POLY')
        line.points.add(len(points)-1)
        for p,(v,r) in zip(line.points,points):
            p.co = (*v,1)
            p.radius = r

    for u in (-10,0,10):
        for j in range(78):
            a = j*2.4
            length = rng.uniform(2.55,4.3)
            h = rng.uniform(1.6,2.65)
            def jet(t):
                return world(u+length*cos(a)*t,16+length*sin(a)*t,.055+4*h*t*(1-t))
            strand([(jet(k/32),1.3-k*.047) for k in range(16)])
            for k in range(17,32):
                if rng.random() < .46:
                    strand([(jet(k/32),.68),(jet((k+.41)/32),.32)])
            strand([(world(u+length*cos(a+.018*k),16+length*sin(a+.018*k),.06),
                     rng.uniform(.65,1.75)) for k in range(7)])
    sc.collection.objects.link(bpy.data.objects.new('FountainSpray',spray))


fountains()
with (root/'Data/scene.txt').open('w') as f:
    for c,coords in groups.items():
        for i in range(0,len(coords),9000):print(c,*coords[i:i+9000],file=f)
bpy.ops.object.camera_add(location=(390,-1570,1580))
cam=bpy.context.object;cam.rotation_euler=(Vector((-14,28,0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO';cam.data.ortho_scale=1540;cam.data.clip_end=6000;sc.camera=cam
bpy.ops.object.light_add(type='SUN',location=(0,0,500))
sun=bpy.context.object;sun.rotation_euler=(.67,.39,.82);sun.data.energy=2.3;sun.data.angle=.115
sc.world=bpy.data.worlds.new('Sky');sky=sc.world.node_tree.nodes['Background']
sky.inputs['Strength'].default_value=.5
nodes = sc.world.node_tree.nodes
links = sc.world.node_tree.links
coord = nodes.new('ShaderNodeNewGeometry')
xyz = nodes.new('ShaderNodeSeparateXYZ')
gradient = nodes.new('ShaderNodeValToRGB')
gradient.color_ramp.elements[0].color=(1.02,1.30,1.52,1)
gradient.color_ramp.elements[1].position=.46
gradient.color_ramp.elements[1].color=(.26,.69,1.43,1)
gradient.color_ramp.elements.new(.86).color=(.78,.88,1.02,1)
height = nodes.new('ShaderNodeMath')
height.operation='MULTIPLY'
height.inputs[1].default_value=-1
links.new(coord.outputs['Incoming'],xyz.inputs[0])
links.new(xyz.outputs['Z'],height.inputs[0])
links.new(height.outputs[0],gradient.inputs[0])
links.new(gradient.outputs[0],sky.inputs['Color'])
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.max_bounces=3;sc.cycles.use_denoising=True
sc.render.resolution_x=1680;sc.render.resolution_y=1160;sc.render.resolution_percentage=100
sc.view_settings.view_transform='Standard'
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        a=area.spaces.active;a.clip_end=10000;a.region_3d.view_distance=1120;a.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
# Store each review angle in the blend, leaving the plan as the active camera.
cam.name = 'Panyu'
views = {'Panyu': cam}


def add_view(name, eye, target, lens):
    camera = bpy.data.objects.new('View_'+name, bpy.data.cameras.new(name))
    sc.collection.objects.link(camera)
    camera.location = eye
    camera.rotation_euler = (Vector(target)-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.lens = lens
    camera.data.clip_end = 6000
    views[name] = camera


add_view('Axis', world(-6,-85,112), world(0,49,1), 34)
add_view('Library', world(1,119,94), world(0,4,6), 34)
add_view('Residence', (-289,278,49), (-322,391,29), 36)
add_view('Bridge', world(-19,28,6), world(18,-15,7), 30)
add_view('Plaza', world(-15,72,7.6), world(0,48,7.3), 40)
add_view('Gate', world(0,261,6), world(0,215,12), 37)
add_view('Lake', world(25.3,20,5.7), world(16,-59,11), 36)
add_view('Steps', world(-9,3,27), world(0,54,1.8), 34)
sc.render.filepath='//Panyu.png'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Panyu.blend'),relative_remap=False)
for name, camera in views.items():
    sc.camera = camera
    sc.render.filepath = '//'+name+'.png'
    sc.cycles.samples = 6 if camera == cam else 12
    bpy.ops.render.render(write_still=True)
