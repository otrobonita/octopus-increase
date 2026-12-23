"""Render occasion scenes in background Blender.

    blender -b --factory-startup -P render.py -- [--fast] [--no-blend] [--out DIR] slug [slug ...] | all
"""
import sys
import time
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import kit
import scenes

args = sys.argv[sys.argv.index("--") + 1:]
fast = "--fast" in args
blend = "--no-blend" not in args
out = HERE.parent / "images" / "raw"
if "--out" in args:
    i = args.index("--out")
    out = Path(args[i + 1])
    del args[i:i + 2]
want = [a for a in args if not a.startswith("--")]
if want == ["all"]:
    want = list(scenes.SCENES)
for slug in want:
    t = time.time()
    kit.reset(seed=int(slug[:4]))
    try:
        scenes.SCENES[slug]()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"FAILED {slug}: {e}")
        continue
    sc = bpy.context.scene
    if fast:
        sc.render.resolution_percentage = 50
        sc.eevee.taa_render_samples = 8
        for ls in bpy.context.view_layer.freestyle_settings.linesets:
            ls.linestyle.thickness /= 2
    if blend and not fast:
        sc.render.filepath = f"//../../images/raw/{slug}.png"  # relative, so no personal path is stored
        (HERE / "blend").mkdir(exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(HERE / "blend" / f"{slug}.blend"), compress=True, copy=True)
    sc.render.filepath = str(out / f"{slug}.png")
    bpy.ops.render.render(write_still=True)
    print(f"RENDERED {slug} {time.time() - t:.1f}s")
