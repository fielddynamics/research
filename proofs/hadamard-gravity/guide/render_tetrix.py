"""Rebuild the four images for page 3 with Blender 4.3 in background mode."""
from itertools import product
from math import cos, radians, sin
from pathlib import Path
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from draw import vertices, address, sign

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.use_denoising = False
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = .035
scene.cycles.adaptive_min_samples = 12
scene.cycles.max_bounces = 5
scene.cycles.diffuse_bounces = 3
scene.cycles.seed = 5
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.world = bpy.data.worlds.new('Soft sky')
scene.world.use_nodes = True
sky = scene.world.node_tree.nodes['Background']
sky.inputs['Color'].default_value = (.60, .78, 1, 1)
sky.inputs['Strength'].default_value = .23
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'


def material(name, rgb, metal=.25, rough=.34):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    node = mat.node_tree.nodes['Principled BSDF']
    node.inputs['Base Color'].default_value = (*rgb, 1)
    node.inputs['Metallic'].default_value = metal
    node.inputs['Roughness'].default_value = rough
    return mat


teal = material('Teal', (.018, .32, .36))
amber = material('Gold', (1, .385, .018), .36, .27)
copper = material('Copper', (.82, .124, .043))
az, el = radians(-14), radians(13)


def rotate(x, y, z):
    return Vector((x*cos(az)-y*sin(az), x*sin(az)+y*cos(az), z))


def aim(obj, target):
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat('-Z', 'Y').to_euler()


def lamp(name, rgb, power, width, position):
    light = bpy.data.lights.new(name, 'AREA')
    light.energy, light.color = power, rgb
    light.shape, light.size = 'DISK', width
    obj = bpy.data.objects.new(name, light)
    scene.collection.objects.link(obj)
    obj.location = rotate(*position)
    aim(obj, (0, 0, .25))


lamp('Key', (1, .948, .843), 112, 1.75, (-1.8, 1.15, 1.9))
lamp('Rim', (.77, .9, 1), 48, 1.5, (.4, -1.5, 1.45))
lamp('Fill', (.8, .92, 1), 6, 1.5, (1.9, .8, .85))
bpy.ops.mesh.primitive_plane_add(size=100, location=(0, 0, -.0003))
floor = bpy.context.object
floor.visible_camera = False
floor.data.materials.append(material('Bounce', (.90, .92, .95), 0, .9))

# Keep the labels in the same order in all four views.
bpy.ops.object.camera_add()
cam = bpy.context.object
scene.camera = cam
cam.data.type = 'ORTHO'
cam.location = rotate(0, cos(el), sin(el))*4
aim(cam, (0, 0, 0))
q = cam.rotation_euler.to_quaternion()
proj = [q.inverted() @ Vector((-x, y, z)) for x, y, z in vertices]
l, r = min(p.x for p in proj), max(p.x for p in proj)
b, t = min(p.y for p in proj), max(p.y for p in proj)
cam.location += q @ Vector(((l+r)/2, (b+t)/2, 0))
cam.data.ortho_scale = max(r-l, t-b)*1.06
for i, p in enumerate(proj):
    print('Corner', i, .5+(p.x-(l+r)/2)/cam.data.ortho_scale,
          .5+(p.y-(b+t)/2)/cam.data.ortho_scale, flush=True)


def render(depth, signed, size, samples):
    for obj in list(scene.objects):
        if obj.name.startswith('Cell_'):
            bpy.data.objects.remove(obj, do_unlink=True)
    for word in product(range(4), repeat=depth):
        shift = Vector(address(word))
        points = [shift+Vector(v)*2**-depth for v in vertices]
        mesh = bpy.data.meshes.new('Tetrahedron')
        mesh.from_pydata([(-x, y, z) for x, y, z in points], [],
                         [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)])
        face = mesh.polygons[0]
        center = sum((v.co for v in mesh.vertices), Vector())*.25
        if (face.center-center).dot(face.normal) < 0:
            mesh.flip_normals()
        mesh.update()
        obj = bpy.data.objects.new('Cell_'+''.join(map(str, word)), mesh)
        scene.collection.objects.link(obj)
        if signed:
            color = teal if sign(word) > 0 else copper
        else:
            color = amber if word == (0, 1, 2) else teal
        mesh.materials.append(color)
        bevel = obj.modifiers.new('Edge glint', 'BEVEL')
        bevel.width = .007*2**(-depth)
        bevel.segments = 3
        bevel.harden_normals = True
        obj.modifiers.new('Normals', 'WEIGHTED_NORMAL')
    scene.render.resolution_x = scene.render.resolution_y = size
    scene.cycles.samples = samples
    name = f'tetrix-signs-{depth}' if signed else 'tetrix-012'
    scene.render.filepath = str(ROOT / (name+'.png'))
    bpy.ops.render.render(write_still=True)


render(3, False, 1440, 64)
for depth in range(1, 4):
    render(depth, True, 480, 36)
