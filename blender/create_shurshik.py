# -*- coding: utf-8 -*-
"""
SHURSHIK — procedural Blender character builder
Target: Blender 3.6 LTS / 4.x. Built-in bpy only.
Run from Blender > Scripting > Open > Run Script.

Creates a stylized, low-complexity 3D squirrel, a usable starter armature,
materials, camera, lights, and reusable Actions:
  SHURSHIK_Idle, SHURSHIK_Point, SHURSHIK_Laugh, SHURSHIK_Startled,
  SHURSHIK_Smug, SHURSHIK_TailWag.

IMPORTANT:
This is a procedural first production blockout. It is not a hand-sculpted,
fully deformation-tested final asset. Inspect the render and adjust proportions.
The scene is replaced by this script; run in a new empty .blend file.
"""
import bpy
import math
from mathutils import Vector

# --------------------------- scene setup ---------------------------
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.actions,):
    pass
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 96
scene.render.fps = 24

def mat(name, color, rough=0.88):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1.0)
    bs.inputs["Roughness"].default_value = rough
    return m

FUR = mat("Fur | vivid squirrel orange", (0.88, 0.16, 0.018))
FUR_LIGHT = mat("Fur | warm orange highlights", (1.0, 0.29, 0.035))
CREAM = mat("Fur | pale cream", (1.0, 0.76, 0.49))
CREAM_LIGHT = mat("Muzzle | light cream", (1.0, 0.86, 0.66))
DARK = mat("Paws and brows | deep chestnut", (0.16, 0.047, 0.018))
NOSE = mat("Nose | dark brown", (0.12, 0.035, 0.018))
WHITE = mat("Eyes | warm white", (1.0, 0.985, 0.90))
PUPIL = mat("Pupils | espresso", (0.018, 0.012, 0.009))
MOUTH = mat("Mouth cavity", (0.095, 0.008, 0.012))
TONGUE = mat("Tongue | coral", (0.88, 0.12, 0.22))
INNER_EAR = mat("Inner ears", (0.76, 0.19, 0.16))
TOOTH = mat("Teeth | ivory", (1.0, 0.97, 0.82))
GROUND = mat("Backdrop | forest sage", (0.26, 0.39, 0.22))

# --------------------------- armature ---------------------------
arm_data = bpy.data.armatures.new("Shurshik_Rig")
rig = bpy.data.objects.new("SHURSHIK_RIG", arm_data)
bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
bones = {}
def bone(name, head, tail, parent=None, connected=False):
    b = arm_data.edit_bones.new(name)
    b.head = head
    b.tail = tail
    if parent:
        b.parent = bones[parent]
        b.use_connect = connected
    bones[name] = b
    return b

bone("root", (0,0,0.12), (0,0,0.52))
bone("torso", (0,0,0.52), (0,0,1.36), "root")
bone("head", (0,0,1.36), (0,0,2.43), "torso")
bone("arm.L", (-0.30,0,1.34), (-0.68,-0.02,1.12), "torso")
bone("arm.R", (0.30,0,1.34), (0.68,-0.02,1.12), "torso")
bone("leg.L", (-0.18,0,0.62), (-0.40,-0.05,0.20), "root")
bone("leg.R", (0.18,0,0.62), (0.40,-0.05,0.20), "root")
bone("tail.00", (-0.28,0.22,0.88), (-0.70,0.30,1.25), "torso")
bone("tail.01", (-0.70,0.30,1.25), (-1.02,0.34,1.72), "tail.00", True)
bone("tail.02", (-1.02,0.34,1.72), (-1.08,0.32,2.22), "tail.01", True)
bone("tail.03", (-1.08,0.32,2.22), (-0.86,0.30,2.62), "tail.02", True)
bone("ear.L", (-0.43,0,2.56), (-0.50,0,2.93), "head")
bone("ear.R", (0.43,0,2.56), (0.50,0,2.93), "head")
bone("jaw", (0,-0.34,1.76), (0,-0.34,1.56), "head")
bpy.ops.object.mode_set(mode='OBJECT')
rig.show_in_front = True
rig.display_type = 'WIRE'

# --------------------------- geometry helpers ---------------------------
def smooth(obj):
    if obj.type == 'MESH':
        for p in obj.data.polygons:
            p.use_smooth = True
    return obj

def uv(name, loc, scale, material, parent_bone=None, rot=(0,0,0), segments=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.rotation_euler = rot
    o.data.materials.append(material)
    smooth(o)
    if parent_bone:
        world_matrix = o.matrix_world.copy()
        o.parent = rig
        o.parent_type = 'BONE'
        o.parent_bone = parent_bone
        o.matrix_world = world_matrix
    return o

def tube(name, points, radius, material, parent_bone=None):
    c = bpy.data.curves.new(name, 'CURVE')
    c.dimensions = '3D'
    c.resolution_u = 16
    c.bevel_depth = radius
    c.bevel_resolution = 4
    s = c.splines.new('BEZIER')
    s.bezier_points.add(len(points)-1)
    for p, co in zip(s.bezier_points, points):
        p.co = co
        p.handle_left_type = 'AUTO'
        p.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, c)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(material)
    if parent_bone:
        world_matrix = o.matrix_world.copy()
        o.parent = rig
        o.parent_type = 'BONE'
        o.parent_bone = parent_bone
        o.matrix_world = world_matrix
    return o

def cone(name, loc, radius, depth, material, parent_bone=None, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=radius, radius2=0.015,
                                   depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    smooth(o)
    bevel = o.modifiers.new("Soft rounded edges", 'BEVEL')
    bevel.width = 0.045
    bevel.segments = 3
    o.modifiers.new("Weighted normals", 'WEIGHTED_NORMAL')
    if parent_bone:
        world_matrix = o.matrix_world.copy()
        o.parent = rig
        o.parent_type = 'BONE'
        o.parent_bone = parent_bone
        o.matrix_world = world_matrix
    return o

# --------------------------- torso and tail ---------------------------
uv("Body | compact pear shape", (0,0,0.98), (0.43,0.34,0.70), FUR, "torso")
uv("Chest and belly bib", (0,-0.285,1.02), (0.285,0.075,0.53), CREAM, "torso")
uv("Tail | large main plume", (-0.88,0.36,1.64), (0.67,0.34,1.02), FUR, "tail.00", (0,math.radians(-22),math.radians(-8)), 32, 24)
uv("Tail | upper plume", (-1.00,0.34,2.17), (0.47,0.30,0.62), FUR_LIGHT, "tail.02", (0,math.radians(15),0), 28, 20)
uv("Tail | cream accent", (-1.28,0.04,2.33), (0.23,0.13,0.30), CREAM, "tail.02")
# Tail tufts create a readable squirrel silhouette without fur simulation.
tube("Tail tuft outer", [(-1.25,0.22,1.80),(-1.52,0.18,2.05),(-1.49,0.18,2.31)], 0.075, FUR_LIGHT, "tail.02")
tube("Tail tuft inner", [(-0.72,0.18,2.35),(-0.57,0.16,2.62),(-0.63,0.16,2.78)], 0.065, FUR_LIGHT, "tail.03")

# --------------------------- head and face ---------------------------
uv("Head | oversized", (0,-0.035,2.02), (0.69,0.44,0.59), FUR, "head", segments=32, rings=24)
uv("Cheek.L | cream", (-0.34,-0.365,1.83), (0.36,0.145,0.265), CREAM, "head")
uv("Cheek.R | cream", (0.34,-0.365,1.83), (0.36,0.145,0.265), CREAM, "head")
uv("Muzzle | cream", (0,-0.475,1.77), (0.31,0.105,0.16), CREAM_LIGHT, "head")
uv("Nose", (0,-0.574,1.91), (0.088,0.052,0.062), NOSE, "head")
# Ears
cone("Ear.L", (-0.43,-0.015,2.60), 0.205, 0.54, FUR, "ear.L", (0,math.radians(-17),0))
cone("Ear.R", (0.43,-0.015,2.62), 0.205, 0.56, FUR, "ear.R", (0,math.radians(17),0))
uv("Ear inner.L", (-0.43,-0.17,2.58), (0.095,0.035,0.17), INNER_EAR, "ear.L")
uv("Ear inner.R", (0.43,-0.17,2.60), (0.095,0.035,0.17), INNER_EAR, "ear.R")
# Forehead tufts
cone("Forehead tuft center", (0,-0.01,2.66), 0.13, 0.34, FUR_LIGHT, "head", (0,math.radians(-10),0))
cone("Forehead tuft.L", (-0.19,-0.005,2.60), 0.105, 0.28, FUR, "head", (0,math.radians(-25),0))
cone("Forehead tuft.R", (0.18,-0.005,2.62), 0.10, 0.29, FUR, "head", (0,math.radians(22),0))

# Eyes are deliberately broad and slightly asymmetrical for cheeky acting.
uv("Eye white.L", (-0.235,-0.438,2.13), (0.245,0.082,0.285), WHITE, "head")
uv("Eye white.R", (0.235,-0.438,2.12), (0.235,0.082,0.27), WHITE, "head")
uv("Iris.L", (-0.18,-0.512,2.11), (0.083,0.032,0.12), DARK, "head")
uv("Iris.R", (0.28,-0.512,2.10), (0.080,0.032,0.115), DARK, "head")
uv("Pupil.L", (-0.17,-0.539,2.11), (0.045,0.018,0.078), PUPIL, "head")
uv("Pupil.R", (0.29,-0.539,2.10), (0.043,0.018,0.075), PUPIL, "head")
uv("Eye shine.L", (-0.195,-0.557,2.16), (0.024,0.012,0.032), WHITE, "head", segments=12, rings=8)
uv("Eye shine.R", (0.265,-0.557,2.15), (0.023,0.012,0.030), WHITE, "head", segments=12, rings=8)
tube("Brow.L", [(-0.48,-0.49,2.38),(-0.27,-0.52,2.46),(-0.06,-0.49,2.39)], 0.048, DARK, "head")
tube("Brow.R", [(0.07,-0.49,2.38),(0.29,-0.52,2.43),(0.49,-0.48,2.35)], 0.046, DARK, "head")

# Smile cavity, tongue and iconic buck teeth.
uv("Mouth cavity | open grin", (0,-0.466,1.61), (0.275,0.055,0.185), MOUTH, "head")
uv("Tongue", (0.025,-0.520,1.535), (0.135,0.025,0.055), TONGUE, "head")
uv("Buck tooth.L", (-0.065,-0.526,1.735), (0.066,0.035,0.095), TOOTH, "head")
uv("Buck tooth.R", (0.065,-0.526,1.735), (0.066,0.035,0.095), TOOTH, "head")
# Mouth corners and freckles
for x in (-0.49,0.49):
    uv("Cheek freckle", (x,-0.493,1.82), (0.018,0.012,0.018), DARK, "head", segments=12, rings=8)


# --------------------------- face controls: eyelids and mouth shapes ---------------------------
# Eye lids are independent orange shells. Their scale-Z is the blink control.
lidL = uv("Eyelid.L | blink control", (-0.235,-0.535,2.13), (0.247,0.025,0.002), FUR, "head", segments=24, rings=16)
lidR = uv("Eyelid.R | blink control", (0.235,-0.535,2.12), (0.237,0.025,0.002), FUR, "head", segments=24, rings=16)
for lid in (lidL, lidR):
    lid["control"] = "Blink: animate local scale Z from 0.002 to about 0.27 and back"
    lid.shape_key_add(name="Basis")
    closed = lid.shape_key_add(name="Closed")
    for v in closed.data:
        v.co.z *= 135.0
    # Use a short blink loop with two blinks per 48 frames.
    for frame, value in ((1,0.002),(9,0.002),(11,0.27),(13,0.002),(37,0.002),(39,0.27),(41,0.002),(48,0.002)):
        lid.scale.z = value
        lid.keyframe_insert(data_path="scale", index=2, frame=frame, group="Blink")
    if lid.animation_data and lid.animation_data.action:
        lid.animation_data.action.name = "SHURSHIK_Blink_" + ("L" if lid==lidL else "R")
        lid.animation_data.action.use_fake_user = True

# Mouth cavity shape keys provide reusable cartoon phoneme/expression controls.
mouth_obj = bpy.data.objects.get("Mouth cavity | open grin")
if mouth_obj and mouth_obj.type == 'MESH':
    mouth_obj.shape_key_add(name="Basis")
    wide = mouth_obj.shape_key_add(name="Wide_Smile")
    open_m = mouth_obj.shape_key_add(name="Open_A")
    round_m = mouth_obj.shape_key_add(name="Round_O")
    for i, v in enumerate(mouth_obj.data.vertices):
        co = v.co.copy()
        # Local sphere coordinates are normalized around the mesh origin.
        wide.data[i].co.x = co.x * 1.22
        wide.data[i].co.z = co.z * 0.78
        open_m.data[i].co.z = co.z * 1.32
        round_m.data[i].co.x = co.x * 0.62
        round_m.data[i].co.z = co.z * 1.18
    mouth_obj["face_controls"] = "Wide_Smile, Open_A, Round_O shape keys; animate values 0..1"
    for key in (wide, open_m, round_m):
        key.slider_min = 0.0
        key.slider_max = 1.0

# Exposed animator-friendly custom properties on the rig.
rig["character"] = "SHURSHIK"
rig["face_controls"] = "Mouth shape keys on Mouth cavity | open grin; eyelid objects scale Z"
rig["tail_controls"] = "tail.00 through tail.03 pose bones"
rig["animation_notes"] = "Actions are stored in the Action datablock; select SHURSHIK_RIG to preview body clips."

# --------------------------- arms, fingers, legs ---------------------------
for side, sgn in (("L",-1),("R",1)):
    shoulder=(sgn*0.32,-0.015,1.36)
    elbow=(sgn*0.53,-0.12,1.17)
    wrist=(sgn*0.62,-0.22,1.42)
    tube("Arm."+side, [shoulder,elbow,wrist], 0.092, FUR, "arm."+side)
    uv("Palm."+side, (sgn*0.64,-0.245,1.44), (0.12,0.075,0.105), FUR, "arm."+side)
    # Three rounded digits per hand; stylized rather than anatomical.
    for j in range(3):
        x=sgn*(0.60+0.075*j)
        tube("Finger."+side+"."+str(j), [(sgn*0.65,-0.26,1.46),(x,-0.29,1.53+0.025*(j%2))], 0.027, FUR, "arm."+side)
    tube("Leg."+side, [(sgn*0.18,0.02,0.63),(sgn*0.25,-0.05,0.34),(sgn*0.39,-0.15,0.20)], 0.105, FUR, "leg."+side)
    uv("Foot."+side, (sgn*0.43,-0.21,0.16), (0.23,0.15,0.095), DARK, "leg."+side)

# --------------------------- ground, camera, lights ---------------------------
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,0))
ground=bpy.context.object
ground.name="Studio ground"
ground.data.materials.append(GROUND)

bpy.ops.object.camera_add(location=(3.0,-8.5,3.15))
cam=bpy.context.object
cam.name="Shurshik portrait camera"
target=Vector((-0.28,0.0,1.55))
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
cam.data.ortho_scale=4.15
scene.camera=cam

def area_light(name, loc, energy, size, color):
    bpy.ops.object.light_add(type='AREA', location=loc)
    l=bpy.context.object
    l.name=name
    l.data.energy=energy
    l.data.shape='DISK'
    l.data.size=size
    l.data.color=color
    l.rotation_euler=(Vector((0,0,1.4))-l.location).to_track_quat('-Z','Y').to_euler()
area_light("Key | softbox", (1,-4,5), 420, 4.0, (1.0,0.78,0.60))
area_light("Fill | cool", (-4,-2,3), 230, 4.0, (0.68,0.78,1.0))
area_light("Rim | warm", (1.5,3,4), 380, 3.0, (1.0,0.36,0.12))

# Toon-friendly settings: simple materials, no fur simulation, low render cost.
scene.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(bpy.types, "BLENDER_EEVEE_NEXT") else 'BLENDER_EEVEE'
if hasattr(scene, "eevee"):
    scene.eevee.taa_render_samples = 32
scene.render.resolution_x=900
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.film_transparent=False
scene.view_settings.view_transform='Standard'
scene.view_settings.look='Medium High Contrast'
scene.camera.data.lens=50
scene.world.color=(0.12,0.12,0.12)

# --------------------------- animation helpers ---------------------------
def set_pose(frame, values):
    scene.frame_set(frame)
    for name, rot in values.items():
        pb=rig.pose.bones.get(name)
        if pb:
            pb.rotation_mode='XYZ'
            pb.rotation_euler=rot
            pb.keyframe_insert(data_path="rotation_euler", frame=frame, group=name)

def make_action(name, keys, loop=False):
    # Give every clip its own Action before inserting any keyframes.
    action=bpy.data.actions.new(name)
    rig.animation_data.action=action
    # Reset all bones before each action.
    for pb in rig.pose.bones:
        pb.rotation_mode='XYZ'
        pb.rotation_euler=(0,0,0)
    for frame, values in keys:
        set_pose(frame, values)
    action.use_fake_user=True
    if loop:
        for fc in action.fcurves:
            mod=fc.modifiers.new('CYCLES')
    return action

rig.animation_data_create()
make_action("SHURSHIK_Idle", [
    (1, {"torso":(0,0,0), "head":(0,0,0), "tail.00":(0,0,0)}),
    (13, {"torso":(math.radians(-1.5),0,0), "head":(0,0,math.radians(1.5)), "tail.00":(0,0,math.radians(-3)), "tail.01":(0,0,math.radians(4))}),
    (25, {"torso":(0,0,0), "head":(0,0,0), "tail.00":(0,0,0)}),
], True)
make_action("SHURSHIK_Point", [
    (1, {}),
    (8, {"arm.R":(math.radians(-15),0,math.radians(-25)), "head":(0,0,math.radians(-4))}),
    (16, {"arm.R":(math.radians(-8),0,math.radians(-48)), "head":(0,0,math.radians(-5)), "tail.00":(0,0,math.radians(5))}),
    (24, {"arm.R":(math.radians(-8),0,math.radians(-48)), "head":(0,0,math.radians(-5))}),
    (32, {}),
])
make_action("SHURSHIK_Laugh", [
    (1, {}),
    (5, {"head":(math.radians(-5),0,math.radians(5)), "torso":(math.radians(3),0,0), "tail.00":(0,0,math.radians(-8))}),
    (10, {"head":(math.radians(5),0,math.radians(-5)), "torso":(math.radians(-3),0,0), "tail.01":(0,0,math.radians(12))}),
    (15, {"head":(math.radians(-5),0,math.radians(5)), "torso":(math.radians(3),0,0), "tail.00":(0,0,math.radians(-8))}),
    (24, {}),
])
make_action("SHURSHIK_Startled", [
    (1, {}),
    (4, {"head":(math.radians(-8),0,math.radians(-7)), "ear.L":(0,0,math.radians(-15)), "ear.R":(0,0,math.radians(15)), "tail.00":(0,0,math.radians(-18))}),
    (10, {"head":(math.radians(-5),0,math.radians(-4)), "tail.01":(0,0,math.radians(-12))}),
    (18, {}),
])
make_action("SHURSHIK_Smug", [
    (1, {}),
    (8, {"head":(0,0,math.radians(-5)), "arm.R":(0,0,math.radians(-12))}),
    (18, {"head":(0,0,math.radians(-5)), "arm.R":(0,0,math.radians(-12)), "tail.00":(0,0,math.radians(7))}),
    (26, {}),
])
make_action("SHURSHIK_TailWag", [
    (1, {"tail.00":(0,0,math.radians(-8)), "tail.01":(0,0,math.radians(5))}),
    (7, {"tail.00":(0,0,math.radians(8)), "tail.01":(0,0,math.radians(-5)), "tail.02":(0,0,math.radians(-8))}),
    (13, {"tail.00":(0,0,math.radians(-8)), "tail.01":(0,0,math.radians(5)), "tail.02":(0,0,math.radians(8))}),
], True)


# Facial expression clips are independent object Actions (do not replace rig Actions).
def animate_face_object(obj, name, frames):
    obj.animation_data_create()
    act=bpy.data.actions.new(name)
    obj.animation_data.action=act
    for frame, scale_z in frames:
        obj.scale.z=scale_z
        obj.keyframe_insert(data_path="scale", index=2, frame=frame, group="Face")
    act.use_fake_user=True

animate_face_object(lidL, "SHURSHIK_Blink_Left", [(1,0.002),(9,0.002),(11,0.27),(13,0.002),(37,0.002),(39,0.27),(41,0.002),(48,0.002)])
animate_face_object(lidR, "SHURSHIK_Blink_Right", [(1,0.002),(9,0.002),(11,0.27),(13,0.002),(37,0.002),(39,0.27),(41,0.002),(48,0.002)])
if mouth_obj and mouth_obj.data.shape_keys:
    for key_name, samples in {
        "Wide_Smile":[(1,0.0),(8,1.0),(20,1.0),(28,0.0)],
        "Open_A":[(1,0.0),(6,1.0),(12,0.0)],
        "Round_O":[(1,0.0),(6,1.0),(12,0.0)]
    }.items():
        key=mouth_obj.data.shape_keys.key_blocks.get(key_name)
        if key:
            for frame,value in samples:
                key.value=value
                key.keyframe_insert(data_path="value",frame=frame,group="Mouth")

# Restore idle action and a clean neutral pose for the opening scene.
rig.animation_data.action=bpy.data.actions.get("SHURSHIK_Idle")
scene.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
rig.select_set(True)
bpy.context.view_layer.objects.active=rig
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.region_3d.view_perspective='CAMERA'

# Save optional .blend to a predictable path if running from a saved project.
# User can use File > Save As if this is the first run.
print("SHURSHIK generated: character geometry, starter armature, six Actions, camera and lights.")
print("Next: inspect front/side/3-quarter views, test each Action in Dope Sheet, then refine.")
