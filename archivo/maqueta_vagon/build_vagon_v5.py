import bpy, bmesh, math
from mathutils import Vector

scene = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for c in list(bpy.data.collections):
    bpy.data.collections.remove(c)
for a in list(bpy.data.actions):
    bpy.data.actions.remove(a)
for l in list(bpy.data.lights):
    bpy.data.lights.remove(l)
for cm in list(bpy.data.cameras):
    bpy.data.cameras.remove(cm)

FPS, F_END, F_CLICK, F_RESUME = 24, 240, 48, 168
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = F_END
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100

def coll(name):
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
    "platform": mat("MAT_anden_sol", (1.0, 0.86, 0.62), 0.6, emit=1.2),
    "seat": mat("MAT_asiento", (0.20, 0.26, 0.36), 0.7),
    "seatbase": mat("MAT_base_asiento", (0.28, 0.28, 0.29), 0.6),
    "pole": mat("MAT_pasamanos", (0.85, 0.86, 0.88), 0.25),
    "lamp": mat("MAT_tubo_luz", (0.95, 0.95, 0.9), 0.3, emit=0.4),
    "ppl": mat("MAT_pasajero", (0.55, 0.55, 0.56), 0.8),
    "ppl2": mat("MAT_pasajero_b", (0.45, 0.46, 0.48), 0.8),
    "prop": mat("MAT_objeto_aire", (0.80, 0.30, 0.25), 0.6),
    "phone": mat("MAT_celular", (0.05, 0.05, 0.06), 0.3),
    "hoodie": mat("MAT_heroe_poleron", (0.92, 0.48, 0.16), 0.8),
    "jeans": mat("MAT_heroe_jeans", (0.06, 0.06, 0.07), 0.8),
    "shoe": mat("MAT_heroe_zapatilla", (0.95, 0.95, 0.95), 0.5),
    "skin": mat("MAT_heroe_piel", (0.78, 0.6, 0.48), 0.6),
    "bud": mat("MAT_audifono", (0.95, 0.95, 0.95), 0.3),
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
    if len(o.material_slots) == 0:
        o.data.materials.append(None)
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = mat_
    o.color = mat_.diffuse_color
    if parent:
        o.parent = parent
    return o

def empty(name, loc, coll_, rotz=0.0, parent=None):
    e = bpy.data.objects.new(name, None)
    coll_.objects.link(e)
    e.location = loc
    e.rotation_euler = (0, 0, rotz)
    e.empty_display_size = 0.15
    if parent:
        e.parent = parent
    return e

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def lerp(a, b, t):
    return Vector(a).lerp(Vector(b), t)

# ---------------- VAGON ----------------
L, W, H = 12.0, 2.7, 2.25
prim("cube", "ENV_piso", (L, W, 0.05), (0, 0, -0.025), M["floor"], C_ENV)
prim("cube", "ENV_techo", (L, W, 0.05), (0, 0, H + 0.025), M["ceil"], C_ENV)
DOOR_X = -4.5
for s, tag in ((1, "izq"), (-1, "der")):
    y = s * (W / 2 + 0.025)
    for nm, x0, x1 in (("a", -6.0, DOOR_X - 0.65), ("b", DOOR_X + 0.65, 6.0)):
        cx, ln = (x0 + x1) / 2, (x1 - x0)
        if s == 1:
            prim("cube", f"ENV_pared_baja_{tag}_{nm}", (ln, 0.05, 0.85), (cx, y, 0.425), M["wall"], C_ENV)
            g = prim("cube", f"ENV_ventanas_{tag}_{nm}", (ln, 0.03, 1.0), (cx, y + 0.02, 1.35), M["glass"], C_ENV)
            g.visible_shadow = False
    if s == -1:
        prim("cube", f"ENV_pared_baja_{tag}", (L, 0.05, 0.85), (0, y, 0.425), M["wall"], C_ENV)
        g = prim("cube", f"ENV_ventanas_{tag}", (L, 0.03, 1.0), (0, y - 0.02, 1.35), M["glass"], C_ENV)
        g.visible_shadow = False
    prim("cube", f"ENV_pared_alta_{tag}", (L, 0.05, 0.40), (0, y, 2.05), M["wall"], C_ENV)
    x = -5.6
    i = 0
    while x <= 5.6:
        if not (s == 1 and abs(x - DOOR_X) < 0.8):
            prim("cube", f"ENV_marco_{tag}_{i:02d}", (0.12, 0.07, 1.0), (x, y, 1.35), M["wall"], C_ENV)
        x += 1.4
        i += 1
    yb = s * (W / 2 - 0.225)
    for nm, x0, x1 in (("a", -3.9, -0.6), ("b", 0.6, 3.9)):
        cx, ln = (x0 + x1) / 2, (x1 - x0)
        prim("cube", f"ENV_asiento_{tag}_{nm}", (ln, 0.45, 0.08), (cx, yb, 0.45), M["seat"], C_ENV)
        prim("cube", f"ENV_respaldo_{tag}_{nm}", (ln, 0.06, 0.45), (cx, s * (W / 2 - 0.04), 0.72), M["seat"], C_ENV)
        prim("cube", f"ENV_base_asiento_{tag}_{nm}", (ln, 0.40, 0.41), (cx, yb, 0.205), M["seatbase"], C_ENV)
    prim("cyl", f"ENV_barra_{tag}", (0.03, 0.03, 10.0), (0, s * 0.85, 1.95), M["pole"], C_ENV, rot=(0, math.pi / 2, 0))
    prim("cube", f"ENV_tubo_luz_{tag}", (10.0, 0.18, 0.03), (0, s * 0.6, H - 0.02), M["lamp"], C_ENV)
for dx in (-6.0, 6.0):
    prim("cube", f"ENV_testero_{'a' if dx < 0 else 'b'}", (0.05, W, H), (dx, 0, H / 2), M["wall"], C_ENV)
# puerta del lado izquierdo (+y) en dos hojas que se abren; anden con sol afuera
door_a = prim("cube", "ENV_puerta_hoja_a", (0.66, 0.06, 2.0), (DOOR_X - 0.33, W / 2 - 0.0, 1.0), M["door"], C_ENV)
door_b = prim("cube", "ENV_puerta_hoja_b", (0.66, 0.06, 2.0), (DOOR_X + 0.33, W / 2 - 0.0, 1.0), M["door"], C_ENV)
prim("cube", "ENV_puertas_der", (1.3, 0.06, 2.0), (DOOR_X, -(W / 2 - 0.02), 1.0), M["door"], C_ENV)
prim("cube", "ENV_anden", (4.0, 3.0, 0.05), (DOOR_X, W / 2 + 1.5, -0.025), M["platform"], C_ENV)
prim("cube", "ENV_anden_muro", (4.0, 0.05, 3.0), (DOOR_X, W / 2 + 3.0, 1.5), M["platform"], C_ENV)
for i, (px, py) in enumerate([(-4.5, 0.0), (-2.15, 0.4), (-0.05, 0.35), (2.4, -0.35), (4.5, 0.0)]):
    prim("cyl", f"ENV_pasamanos_{i}", (0.035, 0.035, H), (px, py, H / 2), M["pole"], C_ENV)

# ---------------- PASAJEROS ----------------
def person(name, x, y, rotz, mb, pose="stand", arm_up=False, stride=0.0):
    root = empty(name, (x, y, 0), C_PPL, rotz)
    if pose == "stand":
        for side, sy in (("i", 0.1), ("d", -0.1)):
            ang = stride if side == "i" else -stride
            prim("cube", f"{name}_pierna_{side}", (0.13, 0.14, 0.84), (0.42 * math.sin(ang), sy, 0.42), mb, C_PPL, rot=(0, ang, 0), parent=root)
        prim("cube", f"{name}_torso", (0.24, 0.38, 0.62), (0, 0, 1.15), mb, C_PPL, parent=root)
        prim("sph", f"{name}_cabeza", (0.21, 0.19, 0.25), (0, 0, 1.6), mb, C_PPL, parent=root)
        prim("cube", f"{name}_brazo_i", (0.09, 0.09, 0.58), (0, 0.25, 1.12), mb, C_PPL, parent=root)
        if arm_up:
            prim("cube", f"{name}_brazo_d", (0.09, 0.09, 0.6), (0.03, -0.22, 1.68), mb, C_PPL, parent=root)
        else:
            prim("cube", f"{name}_brazo_d", (0.09, 0.09, 0.58), (0, -0.25, 1.12), mb, C_PPL, parent=root)
    else:
        for side, sy in (("i", 0.1), ("d", -0.1)):
            prim("cube", f"{name}_muslo_{side}", (0.42, 0.14, 0.14), (0.21, sy, 0.53), mb, C_PPL, parent=root)
            prim("cube", f"{name}_pantorrilla_{side}", (0.13, 0.13, 0.46), (0.42, sy, 0.23), mb, C_PPL, parent=root)
        prim("cube", f"{name}_torso", (0.24, 0.38, 0.6), (-0.04, 0, 0.82), mb, C_PPL, parent=root)
        prim("sph", f"{name}_cabeza", (0.21, 0.19, 0.25), (-0.02, 0, 1.27), mb, C_PPL, parent=root)
        prim("cube", f"{name}_brazos", (0.3, 0.3, 0.09), (0.12, 0, 0.68), mb, C_PPL, parent=root)
    return root

yS = W / 2 - 0.3
seated = [(-3.5, 1), (-2.9, 1), (-2.3, 1), (-1.6, 1), (-1.0, 1), (1.0, 1), (1.7, 1), (2.6, 1), (3.4, 1),
          (-3.6, -1), (-3.0, -1), (-2.4, -1), (-1.7, -1), (-1.0, -1), (1.2, -1), (2.0, -1), (2.9, -1), (3.6, -1)]
for i, (x, s) in enumerate(seated):
    person(f"PPL_sentado_{i:02d}", x, s * yS, -s * math.pi / 2, M["ppl"] if i % 2 else M["ppl2"], pose="sit")

HERO_XY = Vector((-3.2, 0.2))
# de pie alrededor del heroe (a 1 m o mas: la camara gira a 0,6 m entre el y la gente)
standing_spec = [
    ("PPL_pie_00", -2.2, 0.55, math.pi, True),
    ("PPL_pie_01", -2.25, -0.5, math.pi * 0.9, False),
    ("PPL_pie_02", -4.2, -0.05, 0.0, True),
    ("PPL_pie_03", -4.05, -0.7, 0.2, False),
    ("PPL_pie_04", -2.55, 1.05, -math.pi / 2, False),
    ("PPL_pie_05", -3.45, -0.85, math.pi / 2, True),
    ("PPL_pie_06", -1.3, 0.3, math.pi, True),
    ("PPL_pie_07", -1.2, -0.45, math.pi, False),
    ("PPL_pie_08", -0.4, 0.1, math.pi, True),
    ("PPL_pie_09", 0.5, -0.4, math.pi, False),
    ("PPL_pie_10", 1.4, 0.35, math.pi, True),
    ("PPL_pie_11", 2.3, -0.1, math.pi, False),
]
standing = []
for i, (nm, x, y, rz, up) in enumerate(standing_spec):
    r = person(nm, x, y, rz, M["ppl"] if i % 2 else M["ppl2"], arm_up=up)
    standing.append((r, rz, 0.7 * i))

# objetos que quedan detenidos en el aire
phone = prim("cube", "PRP_celular_cayendo", (0.075, 0.15, 0.008), (-2.6, -0.35, 1.15), M["phone"], C_PPL, rot=(0.6, 0.3, 0.4))
prim("cyl", "PRP_vaso_cafe", (0.08, 0.08, 0.12), (-2.3, 0.45, 1.27), M["prop"], C_PPL, rot=(0.7, 0.0, 0.0))
prim("sph", "PRP_cafe_salpicando", (0.18, 0.07, 0.05), (-2.38, 0.42, 1.19), M["prop"], C_PPL, rot=(0.3, 0.5, 0))
prim("cube", "PRP_mochila_aire", (0.18, 0.3, 0.4), (-2.45, -0.72, 1.15), M["prop"], C_PPL, rot=(0, -0.45, 0.2))

# ---------------- HEROE (Gabo) ----------------
hero = empty("HERO_gabo", (HERO_XY.x, HERO_XY.y, 0), C_HERO, 0.0)
legs = {}
for side, sy in (("i", 0.1), ("d", -0.1)):
    lp = empty(f"HERO_cadera_{side}", (0, sy, 0.84), C_HERO, parent=hero)
    prim("cube", f"HERO_pierna_{side}", (0.14, 0.15, 0.84), (0, 0, -0.42), M["jeans"], C_HERO, parent=lp)
    prim("cube", f"HERO_zapatilla_{side}", (0.29, 0.11, 0.09), (0.05, 0, -0.795), M["shoe"], C_HERO, parent=lp)
    legs[side] = lp
prim("cube", "HERO_torso", (0.30, 0.46, 0.62), (0, 0, 1.15), M["hoodie"], C_HERO, parent=hero)
prim("sph", "HERO_cabeza", (0.21, 0.19, 0.25), (0, 0, 1.6), M["skin"], C_HERO, parent=hero)
for sy in (0.1, -0.1):
    prim("sph", f"HERO_audifono_{'i' if sy > 0 else 'd'}", (0.035, 0.035, 0.035), (0.0, sy, 1.6), M["bud"], C_HERO, parent=hero)
hood = prim("cube", "HERO_capucha", (0.12, 0.28, 0.18), (-0.16, 0, 1.5), M["hoodie"], C_HERO, parent=hero)
arms = {}
for side, sy in (("i", 0.29), ("d", -0.29)):
    piv = empty(f"HERO_hombro_{side}", (0, sy, 1.42), C_HERO, parent=hero)
    prim("cube", f"HERO_brazo_{side}", (0.09, 0.09, 0.58), (0, 0, -0.29), M["hoodie"], C_HERO, parent=piv)
    arms[side] = piv

# ---------------- LUCES ----------------
sun_data = bpy.data.lights.new("LGT_key_sol", "SUN")
sun_data.color = (1.0, 0.70, 0.42)
sun_data.energy = 4.0
sun_data.angle = math.radians(1.5)
sun = bpy.data.objects.new("LGT_key_sol", sun_data)
C_RIG.objects.link(sun)
sun.rotation_euler = Vector((0.45, -0.85, -0.32)).normalized().to_track_quat("-Z", "Y").to_euler()
fill_data = bpy.data.lights.new("LGT_fill", "POINT")
fill_data.color = (0.75, 0.82, 1.0)
fill_data.energy = 120
fill_data.shadow_soft_size = 1.0
fill = bpy.data.objects.new("LGT_fill", fill_data)
fill.location = (-2.5, 0, 2.0)
C_RIG.objects.link(fill)
world = scene.world or bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.95, 0.75, 0.5, 1)
bg.inputs["Strength"].default_value = 0.25

# ---------------- CAMARA ----------------
cam_data = bpy.data.cameras.new("CAM_main")
cam_data.lens = 18
cam_data.sensor_width = 36
cam_data.clip_start = 0.05
cam = bpy.data.objects.new("CAM_main", cam_data)
C_RIG.objects.link(cam)
scene.camera = cam
tgt = empty("TGT_mira", (HERO_XY.x, HERO_XY.y, 1.58), C_RIG)
con = cam.constraints.new("TRACK_TO")
con.target = tgt
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"

def moving(f):
    return f < F_CLICK or f >= F_RESUME

def shake(f, k=1.0):
    return Vector((0.008 * math.sin(f * 0.9) + 0.005 * math.sin(f * 2.3),
                   0.008 * math.sin(f * 1.3 + 1.0) + 0.004 * math.sin(f * 3.1),
                   0.006 * math.sin(f * 1.7 + 2.0))) * k

HOLD = Vector((-2.45, 0.08, 1.66))
R0 = (HOLD.xy - HERO_XY).length
R1, Z0 = 0.72, 1.7
th0 = math.atan2(HOLD.y - HERO_XY.y, HOLD.x - HERO_XY.x)
EXIT_A, EXIT_B = Vector((HERO_XY.x, HERO_XY.y, 0)), Vector((DOOR_X - 0.05, W / 2 + 0.9, 0))
HEADING = math.atan2(EXIT_B.y - EXIT_A.y, EXIT_B.x - EXIT_A.x)

for f in range(1, F_END + 1):
    # --- heroe: posicion, giro y caminata hacia la puerta ---
    if f < 196:
        hp, hz = EXIT_A.copy(), 0.0
    elif f < 210:
        hp, hz = EXIT_A.copy(), HEADING * ease((f - 196) / 14)
    else:
        hp, hz = EXIT_A.lerp(EXIT_B, min(1.0, (f - 210) / 30)), HEADING
    sway = 0.035 * math.sin(2 * math.pi * f / 32) if moving(f) and f < 196 else 0.0
    hero.location = (hp.x, hp.y, 0)
    hero.rotation_euler = (sway, 0, hz)
    hero.keyframe_insert("location", frame=f)
    hero.keyframe_insert("rotation_euler", frame=f)
    walk = 0.45 * math.sin(2 * math.pi * (f - 210) / 14) if 210 <= f <= 240 else 0.0
    legs["i"].rotation_euler = (0, walk, 0)
    legs["d"].rotation_euler = (0, -walk, 0)
    legs["i"].keyframe_insert("rotation_euler", frame=f)
    legs["d"].keyframe_insert("rotation_euler", frame=f)
    # brazo derecho al audifono (clic) y baja al volver; brazo izquierdo sube la capucha
    if f < 38:
        ad = 0.0
    elif f < 47:
        ad = 3.0 * ease((f - 38) / 9)
    elif f < 176:
        ad = 3.0
    else:
        ad = 3.0 * (1 - ease((f - 176) / 10))
    arms["d"].rotation_euler = (ad, 0, 0)
    if 82 <= f < 94:
        ai = -3.0 * ease((f - 82) / 12)
    elif 94 <= f < 106:
        ai = -3.0
    elif 106 <= f < 118:
        ai = -3.0 * (1 - ease((f - 106) / 12))
    else:
        ai = 0.0
    arms["i"].rotation_euler = (ai, 0, 0)
    arms["d"].keyframe_insert("rotation_euler", frame=f)
    arms["i"].keyframe_insert("rotation_euler", frame=f)
    u = ease((f - 88) / 16)
    hood.location = lerp((-0.16, 0, 1.5), (-0.02, 0, 1.66), u)
    hood.scale = lerp((0.12, 0.28, 0.18), (0.27, 0.27, 0.3), u)
    hood.keyframe_insert("location", frame=f)
    hood.keyframe_insert("scale", frame=f)
    # --- pasajeros: se mecen con el tren, se congelan en el clic, vuelven al final ---
    fe = f if moving(f) else F_CLICK - 1
    for r, rz, ph in standing:
        r.rotation_euler = (0.04 * math.sin(2 * math.pi * fe / 30 + ph), 0, rz)
        r.keyframe_insert("rotation_euler", frame=f)
    # --- celular que se cae ---
    if f < 40:
        pz = 1.15
    elif f < F_RESUME:
        pz = 1.15 - 0.2 * ease((min(f, F_CLICK) - 40) / 8)
    else:
        pz = max(0.01, 0.95 - 0.94 * ((f - F_RESUME) / 10) ** 2)
    phone.location = (-2.6, -0.35, pz)
    phone.keyframe_insert("location", frame=f)
    # --- puertas ---
    od = 0.62 * ease((f - 176) / 14)
    door_a.location = (DOOR_X - 0.33 - od, W / 2, 1.0)
    door_b.location = (DOOR_X + 0.33 + od, W / 2, 1.0)
    door_a.keyframe_insert("location", frame=f)
    door_b.keyframe_insert("location", frame=f)
    # --- camara ---
    head = Vector((HERO_XY.x, HERO_XY.y, 1.58))
    if f <= 44:
        cp = lerp((-1.9, 0.03, 1.64), (-2.2, 0.06, 1.64), ease((f - 1) / 43)) + shake(f)
        tp = head
    elif f <= F_CLICK:
        cp = lerp((-2.2, 0.06, 1.64), HOLD, ease((f - 44) / 4))
        tp = head
    elif f <= 58:
        cp = HOLD.copy()
        tp = head
    elif f <= 142:
        uu = (f - 58) / 84
        th = th0 + 2 * math.pi * (0.25 * ease(uu) + 0.75 * uu)
        rr = R0 + (R1 - R0) * ease(min(1.0, uu * 4))
        cp = Vector((HERO_XY.x + rr * math.cos(th), HERO_XY.y + rr * math.sin(th), HOLD.z + (Z0 - HOLD.z) * ease(min(1.0, uu * 4))))
        tp = Vector((HERO_XY.x, HERO_XY.y, 1.5))
    elif f < F_RESUME:
        uu = ease((f - 142) / 26)
        end = Vector((HERO_XY.x + R1 * math.cos(th0), HERO_XY.y + R1 * math.sin(th0), Z0))
        cp = end.lerp(Vector((-2.82, 0.04, 1.72)), uu)
        tp = Vector((HERO_XY.x, HERO_XY.y, 1.5)).lerp(Vector((HERO_XY.x, HERO_XY.y - 0.05, 1.62)), uu)
    elif f <= 200:
        uu = ease((f - F_RESUME) / 32)
        cp = Vector((-2.82, 0.04, 1.72)).lerp(Vector((-1.9, 0.02, 1.65)), uu) + shake(f)
        tp = head
    else:
        uu = ease((f - 200) / 40)
        cp = Vector((-1.9, 0.02, 1.65)).lerp(Vector((-2.25, -0.08, 1.62)), uu) + shake(f)
        tp = Vector((hero.location.x, hero.location.y, 1.45))
    cam.location = cp
    tgt.location = tp
    cam.keyframe_insert("location", frame=f)
    tgt.keyframe_insert("location", frame=f)

scene.frame_set(1)
# chequeo: distancia minima camara-pasajeros/objetos en el giro
check = [o for o in bpy.data.objects if o.type == "MESH" and (o.name.startswith(("PPL_pie", "PRP_", "ENV_pasamanos")))]
mind, worst = 9.0, None
for f in range(48, 169, 2):
    scene.frame_set(f)
    cp = cam.matrix_world.translation.copy()
    for o in check:
        d = (o.matrix_world.translation - cp).length
        if d < mind:
            mind, worst = d, (o.name, f)
scene.frame_set(1)
result = {"objects": len(bpy.data.objects), "min_dist_pausa": round(mind, 3), "worst": worst}
