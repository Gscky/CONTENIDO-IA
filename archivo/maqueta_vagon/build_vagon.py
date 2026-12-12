import bpy, bmesh, math
from mathutils import Vector

scene = bpy.context.scene
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 192
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100

def coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
    return c

C_ENV, C_PPL, C_HERO, C_RIG = coll("ENV_vagon"), coll("PPL_pasajeros"), coll("HERO_gabo"), coll("RIG_cam_luz")

def mat(name, rgb, rough=0.6, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if emit > 0:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    m.diffuse_color = (*rgb, 1)
    return m

M = {
    "floor": mat("MAT_piso", (0.16, 0.16, 0.17), 0.8),
    "wall": mat("MAT_pared", (0.78, 0.78, 0.76), 0.5),
    "ceil": mat("MAT_techo", (0.85, 0.85, 0.83), 0.6),
    "glass": mat("MAT_ventana_sol", (1.0, 0.82, 0.55), 0.2, emit=1.5),
    "door": mat("MAT_puerta", (0.32, 0.33, 0.35), 0.5),
    "seat": mat("MAT_asiento", (0.20, 0.26, 0.36), 0.7),
    "seatbase": mat("MAT_base_asiento", (0.28, 0.28, 0.29), 0.6),
    "pole": mat("MAT_pasamanos", (0.85, 0.86, 0.88), 0.25),
    "lamp": mat("MAT_tubo_luz", (0.95, 0.95, 0.9), 0.3, emit=0.4),
    "ppl": mat("MAT_pasajero", (0.55, 0.55, 0.56), 0.8),
    "ppl2": mat("MAT_pasajero_b", (0.45, 0.46, 0.48), 0.8),
    "prop": mat("MAT_objeto_aire", (0.80, 0.30, 0.25), 0.6),
    "hoodie": mat("MAT_heroe_poleron", (0.92, 0.48, 0.16), 0.8),
    "jeans": mat("MAT_heroe_jeans", (0.06, 0.06, 0.07), 0.8),
    "shoe": mat("MAT_heroe_zapatilla", (0.95, 0.95, 0.95), 0.5),
    "skin": mat("MAT_heroe_piel", (0.78, 0.6, 0.48), 0.6),
    "bud": mat("MAT_audifono", (0.02, 0.02, 0.02), 0.3),
}

def unit_mesh(kind):
    name = "MESH_unit_" + kind
    me = bpy.data.meshes.get(name)
    if me:
        return me
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    if kind == "cube":
        bmesh.ops.create_cube(bm, size=1.0)
    elif kind == "cyl":
        bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.5, radius2=0.5, depth=1.0)
    else:
        bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=0.5)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(None)
    return me

def prim(kind, name, dims, loc, mat_, coll_, rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, unit_mesh(kind))
    coll_.objects.link(o)
    o.scale = dims
    o.location = loc
    o.rotation_euler = rot
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = mat_
    o.color = mat_.diffuse_color
    if parent:
        o.parent = parent
    return o

def empty(name, loc, coll_, rotz=0.0):
    e = bpy.data.objects.new(name, None)
    coll_.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, rotz)
    e.empty_display_size = 0.2
    return e

# ---------- ENV: vagon 12 m x 2.7 m x 2.25 m (eje largo = X) ----------
L, W, H = 12.0, 2.7, 2.25
prim("cube", "ENV_piso", (L, W, 0.05), (0, 0, -0.025), M["floor"], C_ENV)
prim("cube", "ENV_techo", (L, W, 0.05), (0, 0, H + 0.025), M["ceil"], C_ENV)
for s, tag in ((1, "izq"), (-1, "der")):
    y = s * (W / 2 + 0.025)
    prim("cube", f"ENV_pared_baja_{tag}", (L, 0.05, 0.85), (0, y, 0.425), M["wall"], C_ENV)
    prim("cube", f"ENV_pared_alta_{tag}", (L, 0.05, 0.40), (0, y, 2.05), M["wall"], C_ENV)
    g = prim("cube", f"ENV_ventanas_{tag}", (L, 0.03, 1.0), (0, y + s * 0.02, 1.35), M["glass"], C_ENV)
    g.visible_shadow = False
    x = -5.6
    i = 0
    while x <= 5.6:
        prim("cube", f"ENV_marco_{tag}_{i:02d}", (0.12, 0.07, 1.0), (x, y, 1.35), M["wall"], C_ENV)
        x += 1.4
        i += 1
    for dx in (-4.5, 4.5):
        prim("cube", f"ENV_puerta_{tag}_{'a' if dx < 0 else 'b'}", (1.3, 0.06, 2.0), (dx, s * (W / 2 - 0.02), 1.0), M["door"], C_ENV)
    # asientos longitudinales
    yb = s * (W / 2 - 0.225)
    prim("cube", f"ENV_asiento_{tag}", (7.4, 0.45, 0.08), (0, yb, 0.45), M["seat"], C_ENV)
    prim("cube", f"ENV_respaldo_{tag}", (7.4, 0.06, 0.45), (0, s * (W / 2 - 0.04), 0.72), M["seat"], C_ENV)
    prim("cube", f"ENV_base_asiento_{tag}", (7.4, 0.40, 0.41), (0, yb, 0.205), M["seatbase"], C_ENV)
    # barra horizontal sobre asientos
    prim("cyl", f"ENV_barra_{tag}", (0.03, 0.03, 9.0), (0, s * 0.85, 1.95), M["pole"], C_ENV, rot=(0, math.pi / 2, 0))
    prim("cube", f"ENV_tubo_luz_{tag}", (10.0, 0.18, 0.03), (0, s * 0.6, H - 0.02), M["lamp"], C_ENV)
for dx in (-6.0, 6.0):
    prim("cube", f"ENV_testero_{'a' if dx < 0 else 'b'}", (0.05, W, H), (dx, 0, H / 2), M["wall"], C_ENV)
# pasamanos verticales (el del heroe junto a el)
for i, (px, py) in enumerate([(-4.5, 0.0), (-2.4, 0.35), (-0.05, 0.35), (2.4, -0.35), (4.5, 0.0)]):
    prim("cyl", f"ENV_pasamanos_{i}", (0.035, 0.035, H), (px, py, H / 2), M["pole"], C_ENV)

# ---------- PERSONAS de bloques ----------
def person(name, x, y, rotz, coll_, m_body, pose="stand", arm_up=False, stride=0.0, hero=False):
    root = empty(name, (x, y, 0), coll_, rotz)
    mb = m_body
    ml = M["jeans"] if hero else m_body
    if pose == "stand":
        for side, sy in (("i", 0.1), ("d", -0.1)):
            ang = stride if side == "i" else -stride
            prim("cube", f"{name}_pierna_{side}", (0.13, 0.14, 0.84), (0.42 * math.sin(ang), sy, 0.42), ml, coll_, rot=(0, ang, 0), parent=root)
            if hero:
                prim("cube", f"{name}_zapatilla_{side}", (0.29, 0.11, 0.09), (0.05 + 0.84 * math.sin(ang), sy, 0.045), M["shoe"], coll_, parent=root)
        tw, td = (0.46, 0.30) if hero else (0.38, 0.24)
        prim("cube", f"{name}_torso", (td, tw, 0.62), (0, 0, 1.15), mb, coll_, parent=root)
        hz = 1.6
        prim("sph", f"{name}_cabeza", (0.21, 0.19, 0.25), (0, 0, hz), M["skin"] if hero else mb, coll_, parent=root)
        if hero:
            prim("cube", f"{name}_capucha", (0.12, 0.26, 0.18), (-0.15, 0, 1.5), mb, coll_, parent=root)
            for sy in (0.1, -0.1):
                prim("sph", f"{name}_audifono_{'i' if sy > 0 else 'd'}", (0.035, 0.035, 0.035), (0.0, sy, hz), M["bud"], coll_, parent=root)
        # brazos: el derecho (-y local) arriba si arm_up
        prim("cube", f"{name}_brazo_i", (0.09, 0.09, 0.58), (0, tw / 2 + 0.06, 1.12), mb, coll_, parent=root)
        if arm_up:
            prim("cube", f"{name}_brazo_d", (0.09, 0.09, 0.6), (0.03, -(tw / 2 + 0.03), 1.68), mb, coll_, parent=root)
        else:
            prim("cube", f"{name}_brazo_d", (0.09, 0.09, 0.58), (0, -(tw / 2 + 0.06), 1.12), mb, coll_, parent=root)
    else:  # sentado mirando +x local
        for side, sy in (("i", 0.1), ("d", -0.1)):
            prim("cube", f"{name}_muslo_{side}", (0.42, 0.14, 0.14), (0.21, sy, 0.53), mb, coll_, parent=root)
            prim("cube", f"{name}_pantorrilla_{side}", (0.13, 0.13, 0.46), (0.42, sy, 0.23), mb, coll_, parent=root)
        prim("cube", f"{name}_torso", (0.24, 0.38, 0.6), (-0.04, 0, 0.82), mb, coll_, parent=root)
        prim("sph", f"{name}_cabeza", (0.21, 0.19, 0.25), (-0.02, 0, 1.27), mb, coll_, parent=root)
        prim("cube", f"{name}_brazos", (0.3, 0.3, 0.09), (0.12, 0, 0.68), mb, coll_, parent=root)
    return root

yS = W / 2 - 0.3  # centro del asiento
# sentados (lado izq +y mira -y; lado der -y mira +y), lejos del eje del heroe
seated = [(-3.4, 1), (-2.7, 1), (-1.4, 1), (1.4, 1), (2.3, 1), (3.3, 1), (-3.1, -1), (-1.8, -1), (1.7, -1), (2.9, -1)]
for i, (x, s) in enumerate(seated):
    person(f"PPL_sentado_{i:02d}", x, s * yS, -s * math.pi / 2, C_PPL, M["ppl"] if i % 2 else M["ppl2"], pose="sit")
# de pie
person("PPL_pie_00", -1.9, 0.45, -math.pi / 2, C_PPL, M["ppl"], arm_up=True)
w = person("PPL_caminando_01", -2.9, -0.58, 0.0, C_PPL, M["ppl2"], stride=0.35)
person("PPL_pie_02", 2.25, -0.45, math.pi, C_PPL, M["ppl"], arm_up=True)
person("PPL_pie_03", 3.9, 0.45, math.pi, C_PPL, M["ppl2"])
person("PPL_pie_04", -4.0, -0.5, 0.3, C_PPL, M["ppl"])
# objetos congelados en el aire
prim("cube", "PRP_mochila_aire", (0.18, 0.3, 0.4), (-3.2, -0.58, 1.15), M["prop"], C_PPL, rot=(0, -0.45, 0.2))
prim("cyl", "PRP_vaso_cafe", (0.08, 0.08, 0.12), (1.98, -0.42, 1.25), M["prop"], C_PPL, rot=(0.6, 0.0, 0.0))
prim("sph", "PRP_cafe_salpicando", (0.16, 0.07, 0.05), (1.9, -0.4, 1.17), M["prop"], C_PPL, rot=(0.3, 0.5, 0))
prim("cube", "PRP_boleto_aire", (0.085, 0.055, 0.003), (-0.32, -0.15, 0.38), M["shoe"], C_PPL, rot=(0.5, 0.3, 0.8))

# ---------- HEROE (Gabo): centro del vagon, mirando -X, mano derecha al pasamanos ----------
hero = person("HERO_gabo", 0.0, 0.05, math.pi, C_HERO, M["hoodie"], arm_up=True, hero=True)

# ---------- LUCES ----------
sun_data = bpy.data.lights.new("LGT_key_sol", "SUN")
sun_data.color = (1.0, 0.70, 0.42)
sun_data.energy = 4.0
sun_data.angle = math.radians(1.5)
sun = bpy.data.objects.new("LGT_key_sol", sun_data)
C_RIG.objects.link(sun)
d = Vector((0.45, -0.85, -0.32)).normalized()
sun.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
fill_data = bpy.data.lights.new("LGT_fill", "POINT")
fill_data.color = (0.75, 0.82, 1.0)
fill_data.energy = 120
fill_data.shadow_soft_size = 1.0
fill = bpy.data.objects.new("LGT_fill", fill_data)
fill.location = (0, 0, 2.0)
C_RIG.objects.link(fill)
world = scene.world or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.95, 0.75, 0.5, 1)
bg.inputs["Strength"].default_value = 0.25

# ---------- CAMARA + objetivo ----------
cam_data = bpy.data.cameras.new("CAM_main")
cam_data.lens = 24
cam_data.sensor_width = 36
cam_data.clip_start = 0.05
cam = bpy.data.objects.new("CAM_main", cam_data)
C_RIG.objects.link(cam)
scene.camera = cam
tgt = empty("TGT_mira", (0, 0.05, 1.45), C_RIG)
con = cam.constraints.new("TRACK_TO")
con.target = tgt
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)

A, B = 1.6, 0.78
keys = []
for f in range(1, 193):
    if f <= 25:  # 0-1 s: entra por el pasillo hacia el heroe
        u = ease((f - 1) / 24)
        cp = lerp((-4.1, 0.32, 1.62), (-A, 0.0, 1.55), u)
        tp = Vector((0, 0.05, 1.45))
    elif f <= 121:  # 1-5 s: giro de 360 grados
        u = (f - 25) / 96
        th = math.pi + 2 * math.pi * (0.15 * ease(u) + 0.85 * u)
        z = 1.55 - 0.05 * u
        cp = Vector((A * math.cos(th), 0.05 + B * math.sin(th), z))
        tp = Vector((0, 0.05, 1.45))
    elif f <= 157:  # 5-6.5 s: se acerca al hombro izquierdo (la tela)
        u = ease((f - 121) / 36)
        cp = lerp((-A, 0.05, 1.5), (-0.42, -0.36, 1.48), u)
        tp = lerp((0, 0.05, 1.45), (0, -0.17, 1.4), u)
    else:  # 6.5-8 s: baja al jeans y las zapatillas
        u = ease((f - 157) / 35)
        cp = lerp((-0.42, -0.36, 1.48), (-0.9, -0.2, 0.42), u)
        tp = lerp((0, -0.17, 1.4), (0, 0.05, 0.12), u)
    cam.location = cp
    tgt.location = tp
    cam.keyframe_insert("location", frame=f)
    tgt.keyframe_insert("location", frame=f)
for ob in (cam, tgt):
    for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action, "fcurves") else []:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
scene.frame_set(1)

result = {
    "objects": len(bpy.data.objects),
    "people": len([o for o in C_PPL.objects if o.type == "EMPTY"]),
    "hero_dims_torso": list(bpy.data.objects["HERO_gabo_torso"].dimensions),
    "frames": [scene.frame_start, scene.frame_end],
}
