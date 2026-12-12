
def render(name, w, h, engine="BLENDER_EEVEE"):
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
render("fuente.jpg", 960, 640)
top = cam("CAM_tecnica_arriba", (6.0, 0, 12), (0, 0, 0), 50)
top.data.type = "ORTHO"
top.data.ortho_scale = 16
scene.camera = top
render("arriba.jpg", 1200, 400, "BLENDER_WORKBENCH")
scene.camera = bpy.data.objects["CAM_fuente"]
