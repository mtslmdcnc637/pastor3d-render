import bpy, sys, time, os
a = sys.argv[sys.argv.index("--")+1:]
inicio, fim, motor, amostras = int(a[0]), int(a[1]), a[2], int(a[3])
S = bpy.context.scene
if motor == "eevee":
    S.render.engine = "BLENDER_EEVEE_NEXT"
else:
    S.render.engine = "CYCLES"
    S.cycles.device = "CPU"
    S.cycles.samples = amostras
    S.cycles.use_denoising = True
    C = S.cycles
    C.use_adaptive_sampling = True
    C.adaptive_threshold = 0.02
    C.adaptive_min_samples = 16
    C.max_bounces = 6
    C.diffuse_bounces = 3
    C.glossy_bounces = 3
    C.transmission_bounces = 4
    C.volume_bounces = 0
    C.transparent_max_bounces = 4
    C.caustics_reflective = False
    C.caustics_refractive = False
    C.sample_clamp_indirect = 10.0
    print('CONFIG amostras', C.samples, 'adaptive', C.use_adaptive_sampling, C.adaptive_threshold, 'bounces', C.max_bounces, flush=True)
S.render.use_persistent_data = True
print('CONFIG resolucao', S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage, 'persistent', S.render.use_persistent_data, 'motion', S.render.use_motion_blur, flush=True)
S.render.image_settings.file_format = "PNG"
os.makedirs("frames", exist_ok=True)
S.render.filepath = os.path.abspath("frames/frame_")
S.frame_start, S.frame_end = inicio, fim
t0 = time.time()
bpy.ops.render.render(animation=True)
dt = time.time() - t0
n = fim - inicio + 1
print(f"RENDER_TOTAL {dt:.1f}s quadros={n} por_quadro={dt/n:.1f}s motor={motor} amostras={amostras}", flush=True)
with open("tempo.txt", "w") as f:
    f.write(f"{dt:.1f} {n} {dt/n:.1f} {motor} {amostras}\n")
