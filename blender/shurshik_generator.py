# -*- coding: utf-8 -*-
# SHURSHIK - procedural cartoon squirrel, Blender 3.6+
# Run from Blender > Scripting > Open > Run Script.
# Creates a stylized first-pass 3D character using only Blender's built-in Python API.
import bpy, math
from mathutils import Vector

# Clean scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*color, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.78
    return m

ORANGE = material("Shurshik | orange", (0.95, 0.22, 0.025))
CREAM  = material("Shurshik | cream", (1.0, 0.72, 0.43))
BROWN  = material("Shurshik | dark brown", (0.19, 0.065, 0.025))
WHITE  = material("Eyes | ivory", (1.0, 0.97, 0.86))
BLACK  = material("Pupils | near black", (0.018, 0.012, 0.009))
PINK   = material("Mouth and ears | coral", (0.78, 0.12, 0.16))
GROUND = material("Backdrop | pale forest green", (0.30, 0.48, 0.25))

def smooth(obj):
    if obj.type == "MESH":
        for p in obj.data.polygons: p.use_smooth = True
    return obj

def ball(name, loc, scale, mat, rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.rotation_euler=rot
    o.data.materials.append(mat); smooth(o); return o

def tube(name, pts, radius, mat):
    c=bpy.data.curves.new(name, "CURVE"); c.dimensions="3D"; c.resolution_u=16
    c.bevel_depth=radius; c.bevel_resolution=4
    s=c.splines.new("BEZIER"); s.bezier_points.add(len(pts)-1)
    for p,co in zip(s.bezier_points,pts):
        p.co=co; p.handle_left_type="AUTO"; p.handle_right_type="AUTO"
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); o.data.materials.append(mat)
    return o

def cone(name, loc, radius, depth, mat, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius, radius2=0.035, depth=depth, location=loc, rotation=rot)
    o=bpy.context.object; o.name=name; o.data.materials.append(mat); smooth(o)
    be=o.modifiers.new("Rounded cartoon edges","BEVEL"); be.width=0.055; be.segments=3
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

# Front of character faces toward -Y. Character proportions are deliberately simple/cartoonish.
# Huge tail behind the body, with a cream-colored tip.
ball("Huge fluffy tail",(-0.92,0.42,1.62),(0.78,0.38,1.15),ORANGE,(0,math.radians(-24),math.radians(-8)))
ball("Tail cream tip",(-1.28,0.12,2.34),(0.32,0.23,0.35),CREAM)
ball("Body",(0,0,1.05),(0.43,0.34,0.72),ORANGE)
ball("Cream belly",(0,-0.30,1.05),(0.29,0.075,0.52),CREAM)

# Oversized head, cheeks and muzzle
ball("Big head",(0,-0.04,2.12),(0.73,0.46,0.62),ORANGE)
ball("Left cream cheek",(-0.36,-0.39,1.91),(0.37,0.15,0.27),CREAM)
ball("Right cream cheek",(0.36,-0.39,1.91),(0.37,0.15,0.27),CREAM)
ball("Muzzle",(0,-0.49,1.83),(0.34,0.11,0.19),CREAM)
ball("Nose",(0,-0.60,1.98),(0.095,0.055,0.07),BROWN)

# Ears and inner-ear patches
cone("Left ear",(-0.47,0,2.72),0.23,0.58,ORANGE,(0,math.radians(-17),0))
cone("Right ear",(0.47,0,2.74),0.23,0.60,ORANGE,(0,math.radians(17),0))
ball("Left inner ear",(-0.47,-0.17,2.69),(0.105,0.035,0.18),PINK)
ball("Right inner ear",(0.47,-0.17,2.71),(0.105,0.035,0.18),PINK)

# Large expressive eyes and pupils
ball("Left eye white",(-0.23,-0.445,2.25),(0.265,0.09,0.30),WHITE)
ball("Right eye white",(0.25,-0.445,2.24),(0.25,0.09,0.28),WHITE)
ball("Left iris",(-0.18,-0.525,2.23),(0.09,0.035,0.13),BROWN)
ball("Right iris",(0.29,-0.525,2.22),(0.085,0.035,0.12),BROWN)
ball("Left pupil",(-0.17,-0.554,2.23),(0.048,0.02,0.08),BLACK)
ball("Right pupil",(0.30,-0.554,2.22),(0.045,0.02,0.075),BLACK)
ball("Eye glint L",(-0.20,-0.574,2.29),(0.025,0.012,0.035),WHITE)
ball("Eye glint R",(0.27,-0.574,2.28),(0.024,0.012,0.033),WHITE)
tube("Left eyebrow",[(-0.52,-0.51,2.52),(-0.28,-0.55,2.59),(-0.06,-0.51,2.53)],0.045,BROWN)
tube("Right eyebrow",[(0.08,-0.51,2.52),(0.31,-0.55,2.57),(0.53,-0.50,2.49)],0.043,BROWN)

# Big open grin, tongue and two recognizable front teeth
ball("Open mouth",(0,-0.505,1.68),(0.29,0.06,0.20),BROWN)
ball("Tongue",(0.02,-0.56,1.60),(0.14,0.025,0.065),PINK)
ball("Front tooth L",(-0.07,-0.57,1.80),(0.075,0.035,0.105),WHITE)
ball("Front tooth R",(0.07,-0.57,1.80),(0.075,0.035,0.105),WHITE)

# Arms, palms, legs and feet
tube("Left arm",[(-0.34,-0.01,1.43),(-0.57,-0.18,1.35),(-0.62,-0.31,1.62)],0.095,ORANGE)
tube("Right arm",[(0.34,-0.01,1.43),(0.56,-0.18,1.35),(0.64,-0.31,1.63)],0.095,ORANGE)
ball("Left palm",(-0.62,-0.33,1.65),(0.13,0.08,0.11),ORANGE)
ball("Right palm",(0.64,-0.33,1.66),(0.13,0.08,0.11),ORANGE)
tube("Left leg",[(-0.18,0.02,0.55),(-0.25,-0.08,0.30),(-0.40,-0.18,0.19)],0.11,ORANGE)
tube("Right leg",[(0.18,0.02,0.55),(0.25,-0.08,0.30),(0.40,-0.18,0.19)],0.11,ORANGE)
ball("Left foot",(-0.43,-0.22,0.16),(0.24,0.16,0.10),BROWN)
ball("Right foot",(0.43,-0.22,0.16),(0.24,0.16,0.10),BROWN)

# A few small tufts on top of the head
cone("Hair tuft center",(0,0.0,2.98),0.13,0.38,ORANGE,(0,math.radians(-12),0))
cone("Hair tuft left",(-0.20,0.02,2.91),0.10,0.30,ORANGE,(0,math.radians(-28),0))
cone("Hair tuft right",(0.20,0.02,2.92),0.10,0.30,ORANGE,(0,math.radians(28),0))

# Ground and portrait camera
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,0))
bpy.context.object.name="Ground"; bpy.context.object.data.materials.append(GROUND)
bpy.ops.object.camera_add(location=(3.6,-8.5,3.0))
cam=bpy.context.object; cam.name="Shurshik portrait camera"
target=Vector((0,-0.02,1.55)); cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.type="ORTHO"; cam.data.ortho_scale=4.25; bpy.context.scene.camera=cam

def area(name,loc,energy,size,color):
    bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object
    l.name=name; l.data.energy=energy; l.data.shape="DISK"; l.data.size=size; l.data.color=color
    l.rotation_euler=(Vector((0,0,1.5))-l.location).to_track_quat("-Z","Y").to_euler()
area("Key light",(1,-4,5),420,4,(1.0,0.78,0.60))
area("Fill light",(-4,-2,3),220,4,(0.68,0.78,1.0))
area("Rim light",(1,3,4),380,3,(1.0,0.38,0.15))

scene=bpy.context.scene
try: scene.render.engine="BLENDER_EEVEE_NEXT"
except: scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=900; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
scene.camera.data.lens=50

# Select body and set camera view on open
bpy.ops.object.select_all(action="DESELECT")
body=bpy.data.objects.get("Body"); body.select_set(True); bpy.context.view_layer.objects.active=body
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=="VIEW_3D":
            a.spaces.active.region_3d.view_perspective="CAMERA"
print("SHURSHIK created. Press F12 to render. This is a first-pass model; rigging and refined silhouette are next.")
