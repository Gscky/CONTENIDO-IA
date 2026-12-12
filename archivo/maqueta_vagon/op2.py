import bpy, bmesh, math
from mathutils import Vector

scene = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for c in list(bpy.data.collections):
    bpy.data.collections.remove(c)

def coll(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

C_ENV, C_SEAT, C_POLE, C_RIG = coll("ENV_vagon"), coll("ENV_asientos"), coll("ENV_barras"), coll("RIG_camaras_luz")

def mat(name, rgb, rough=0.5, metal=0.0, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit > 0:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    m.diffuse_color = (*rgb, 1)
    return m

M = {
    "floor": mat("MAT_piso_beige", (0.60, 0.58, 0.52), 0.22),
    "wall": mat("MAT_pared_crema", (0.70, 0.68, 0.60), 0.45),
    "ceil": mat("MAT_techo", (0.84, 0.83, 0.79), 0.55),
    "glass": mat("MAT_ventana_tunel", (0.015, 0.015, 0.018), 0.4),
    "door": mat("MAT_puerta_crema", (0.76, 0.74, 0.66), 0.4),
    "red": mat("MAT_asiento_rojo", (0.72, 0.04, 0.03), 0.3),
    "cush": mat("MAT_cojin_gris", (0.10, 0.10, 0.11), 0.9),
    "steel": mat("MAT_acero", (0.80, 0.80, 0.82), 0.22, metal=1.0),
    "lamp": mat("MAT_panel_luz", (1.0, 0.98, 0.94), 0.3, emit=6.0),
    "dark": mat("MAT_fuelle_oscuro", (0.05, 0.05, 0.05), 0.8),
}

def unit_cube():
    me = bpy.data.meshes.get("MESH_cubo")
    if me:
        return me
    me = bpy.data.meshes.new("MESH_cubo")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.to_mesh(me)
    bm.free()
    return me

def box(name, dims, loc, m, c, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, unit_cube())
    c.objects.link(o)
    o.scale = dims
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.clear() if False else None
    if not o.material_slots:
        o.data.materials.append(None)
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m
    return o

def tube(name, pts, c, r=0.018):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1)
    o = bpy.data.objects.new(name, cu)
    o.data.materials.append(M["steel"])
    c.objects.link(o)
    return o

def arc(p0, p1, p2, n=10):
    out = []
    for i in range(n + 1):
        t = i / n
        a = Vector(p0).lerp(Vector(p1), t)
        b = Vector(p1).lerp(Vector(p2), t)
        out.append(tuple(a.lerp(b, t)))
    return out

# --- medidas (metros) ---
LEN = 40.0          # varios carros unidos, como en la foto
HW = 1.30           # media anchura interior
H = 2.05            # alto al cielo
SEAT_FRONT = 0.66   # borde delantero del asiento (pasillo de ~1,32 m)
P = 3.0             # módulo: banca + puerta
DOOR_W = 1.30
BENCH_W = 1.50
X0 = -0.4

box("ENV_piso", (LEN, 2 * HW, 0.04), (LEN / 2 + X0, 0, -0.02), M["floor"], C_ENV)
box("ENV_techo", (LEN, 1.25, 0.04), (LEN / 2 + X0, 0, H + 0.02), M["ceil"], C_ENV)
for s in (1, -1):
    # techo inclinado hacia las paredes
    box(f"ENV_techo_lado_{s}", (LEN, 0.74, 0.04), (LEN / 2 + X0, s * 0.95, H - 0.125), M["ceil"], C_ENV, rot=(-s * 0.343, 0, 0))
    box(f"ENV_pared_union_{s}", (LEN, 0.04, 0.12), (LEN / 2 + X0, s * (HW - 0.01), 1.78), M["wall"], C_ENV)
    box(f"ENV_pared_baja_{s}", (LEN, 0.04, 0.9), (LEN / 2 + X0, s * HW, 0.45), M["wall"], C_ENV)
    box(f"ENV_pared_alta_{s}", (LEN, 0.04, 0.32), (LEN / 2 + X0, s * (HW - 0.02), 1.90), M["wall"], C_ENV)
    tube(f"POLE_riel_alto_{s}", [(X0, s * 0.52, 1.86), (X0 + LEN, s * 0.52, 1.86)], C_POLE, 0.016)

n = int(LEN / P) + 1
for k in range(n):
    xb = X0 + k * P                     # inicio de la banca
    xd = xb + BENCH_W + 0.15            # inicio de la puerta
    xc = xd + DOOR_W / 2                # centro de la puerta
    if xb > X0 + LEN:
        break
    for s in (1, -1):
        sd = "izq" if s > 0 else "der"
        # ventana sobre la banca
        box(f"ENV_ventana_{k}_{sd}", (BENCH_W - 0.2, 0.03, 0.80), (xb + BENCH_W / 2, s * (HW - 0.03), 1.30), M["glass"], C_ENV)
        # puerta doble con ventanas altas
        for j, off in enumerate((-0.33, 0.33)):
            box(f"ENV_puerta_{k}_{sd}_{j}", (0.62, 0.05, 1.90), (xc + off, s * (HW - 0.01), 0.95), M["door"], C_ENV)
            box(f"ENV_puerta_vidrio_{k}_{sd}_{j}", (0.34, 0.06, 1.05), (xc + off, s * (HW - 0.01), 1.22), M["glass"], C_ENV)
        # banca de 4 asientos rojos con cojín gris, mirando al pasillo
        nseat = 3
        sw = BENCH_W / nseat
        yc = s * (SEAT_FRONT + 0.23)
        for i in range(nseat):
            xs = xb + sw * (i + 0.5)
            box(f"SEAT_base_{k}_{sd}_{i}", (sw - 0.02, 0.46, 0.06), (xs, yc, 0.44), M["red"], C_SEAT)
            box(f"SEAT_cojin_{k}_{sd}_{i}", (sw - 0.12, 0.36, 0.02), (xs, yc, 0.48), M["cush"], C_SEAT)
            box(f"SEAT_respaldo_{k}_{sd}_{i}", (sw - 0.02, 0.05, 0.50), (xs, s * (HW - 0.10), 0.74), M["red"], C_SEAT, rot=(s * 0.12, 0, 0))
            box(f"SEAT_respaldo_cojin_{k}_{sd}_{i}", (sw - 0.12, 0.02, 0.38), (xs, s * (HW - 0.13), 0.74), M["cush"], C_SEAT, rot=(s * 0.12, 0, 0))
        box(f"SEAT_pie_{k}_{sd}", (BENCH_W, 0.06, 0.40), (xb + BENCH_W / 2, s * (SEAT_FRONT + 0.20), 0.21), M["red"], C_SEAT)
        # laterales rojos de la banca
        for e, xe in enumerate((xb + 0.02, xb + BENCH_W - 0.02)):
            box(f"SEAT_lateral_{k}_{sd}_{e}", (0.05, 0.50, 0.62), (xe, yc, 0.62), M["red"], C_SEAT)
        # barra curva que sube desde el extremo de la banca (lado puerta) hasta el riel del techo
        xe = xb + BENCH_W + 0.05
        tube(f"POLE_curva_{k}_{sd}", [(xe, s * SEAT_FRONT, 0.0), (xe, s * SEAT_FRONT, 0.95)] + arc((xe, s * SEAT_FRONT, 0.95), (xe, s * SEAT_FRONT, 1.85), (xe, s * 0.30, H))[1:], C_POLE)
        xe2 = xb - 0.05
        tube(f"POLE_curva_b_{k}_{sd}", [(xe2, s * SEAT_FRONT, 0.0), (xe2, s * SEAT_FRONT, 0.95)] + arc((xe2, s * SEAT_FRONT, 0.95), (xe2, s * SEAT_FRONT, 1.85), (xe2, s * 0.30, H))[1:], C_POLE)
        # apoyabrazo horizontal en el extremo
        tube(f"POLE_apoyo_{k}_{sd}", [(xe, s * SEAT_FRONT, 0.78), (xe, s * (HW - 0.05), 0.78)], C_POLE, 0.014)
    # barra central doble (forma de Y) frente a cada puerta
    for j, ang in enumerate((0, 2.094, 4.189)):
        dx, dy = 0.12 * math.cos(ang), 0.12 * math.sin(ang)
        tube(f"POLE_centro_{k}_{j}", arc((xc, 0, 0.0), (xc + 2 * dx, 2 * dy, 1.0), (xc, 0, H)), C_POLE, 0.018)
    # paneles de luz en el techo
    for s in (1, -1):
        box(f"LAMP_panel_{k}_{s}", (1.1, 0.34, 0.02), (xb + 0.8, s * 0.90, H - 0.13), M["lamp"], C_ENV, rot=(-s * 0.343, 0, 0))
    L = bpy.data.lights.new(f"LGT_techo_{k}", "POINT")
    L.energy = 40
    L.shadow_soft_size = 0.4
    lo = bpy.data.objects.new(f"LGT_techo_{k}", L)
    C_RIG.objects.link(lo)
    lo.location = (xb + P / 2, 0, H - 0.15)

# fondo oscuro al final del tren
box("ENV_fondo", (0.05, 2 * HW, H), (X0 + LEN, 0, H / 2), M["dark"], C_ENV)
box("ENV_fondo_atras", (0.05, 2 * HW, H), (X0 - 0.02, 0, H / 2), M["wall"], C_ENV)

# mundo
w = scene.world or bpy.data.worlds.new("World")
scene.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.05, 0.05, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.3

def cam(name, loc, rot_deg, lens):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_width = 36
    co = bpy.data.objects.new(name, cd)
    C_RIG.objects.link(co)
    co.location = loc
    co.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    return co

# cámara de control: la de la foto real (pasillo, a 1,25 m, mirando a lo largo)
cam("CAM_fuente", (0.0, 0.0, 1.15), (88, 0, -90), 18)
cam("CAM_A_pasillo", (0.3, 0.0, 1.38), (88, 0, -90), 20)
cam("CAM_B_banca", (3.35, -0.25, 1.22), (86, 0, 0), 22)
cam("CAM_C_piso", (0.3, 0.12, 0.13), (94, 0, -90), 16)
scene.camera = bpy.data.objects["CAM_fuente"]


def render(name, cam_name, w, h, engine="BLENDER_EEVEE"):
    scene.camera = bpy.data.objects[cam_name]
    scene.render.engine = engine
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.render.resolution_percentage = 100
    if engine == "BLENDER_EEVEE":
        scene.eevee.taa_render_samples = 16
    t = artifacts.file(name=name, media_type="image/jpeg")
    scene.render.filepath = str(t.path)
    scene.render.image_settings.media_type = "IMAGE"
    scene.render.image_settings.file_format = "JPEG"
    bpy.ops.render.render(write_still=True)
    t.publish()

scene.view_settings.view_transform = "AgX"
render("fuente.jpg", "CAM_fuente", 960, 640)
render("A_pasillo.jpg", "CAM_A_pasillo", 540, 960)
render("B_banca.jpg", "CAM_B_banca", 540, 960)
render("C_piso.jpg", "CAM_C_piso", 540, 960)
scene.camera = bpy.data.objects["CAM_fuente"]
result = {"objects": len(bpy.data.objects)}
