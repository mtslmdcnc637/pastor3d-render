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
