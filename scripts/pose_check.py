# Looks for body faults in an animated Blender character: joints bent too far, standing feet that slide, lost balance. It measures only, it changes nothing.
# Usage: blender -b file.blend -P pose_check.py -- [--armature NAME] [--joint upper_arm.L:forearm.L:148 ...] [--feet foot.L,foot.R] [--hips hips] [--floor 0]
# Without names it finds bones called like upper_arm/forearm, thigh/shin, foot, hips (Rigify, Mixamo and similar). Prints FAIL lines, exit code 1 when there are some.
import re, sys, math, argparse, bpy
p = argparse.ArgumentParser(); p.add_argument("--armature"); p.add_argument("--joint", action="append", default=[]); p.add_argument("--feet"); p.add_argument("--hips"); p.add_argument("--floor", type=float, default=0.0)
a = p.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
arm = bpy.data.objects.get(a.armature) if a.armature else next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
if not arm or arm.type != "ARMATURE": print("NOT MEASURED: no armature in this file"); sys.exit(2)
N = [b.name for b in arm.pose.bones]; key = lambda n: re.sub(r"[^a-z]", "", n.split(":")[-1].lower())
def find(rx): return [n for n in N if re.fullmatch(rx, key(n))]
side = lambda n: "l" if re.search(r"(^|[^a-z])l($|[^a-z])|left", n.split(":")[-1].lower()) else "r"
def pairs(up, low, lim): return [(u, l, lim) for u in find(up) for l in find(low) if side(u) == side(l)]
S = "(l|r|left|right)?"; J = [(x.split(":")[0], x.split(":")[1], float(x.split(":")[2])) for x in a.joint] or pairs(f"{S}(upperarm|arm){S}", f"{S}(forearm|lowerarm){S}", 148) + pairs(f"{S}(thigh|upleg|upperleg){S}", f"{S}(shin|calf|leg|lowerleg){S}", 153)
feet = a.feet.split(",") if a.feet else find(f"{S}foot{S}"); hips = a.hips or next(iter(find("(hips?|pelvis|torso|spine)")), None)
miss = [n for n in [x for j in J for x in j[:2]] + feet + ([hips] if hips else []) if n not in N]
if miss: print("NOT MEASURED: no bones called", ", ".join(miss), "| bones here:", ", ".join(N[:60])); sys.exit(2)
print(f"{arm.name}: joints {[f'{u}>{l}' for u, l, _ in J] or 'none found'}, feet {feet or 'none found'}, hips {hips or 'none found'}")
sc = bpy.context.scene; fps = sc.render.fps / sc.render.fps_base; bad = {}; last = {}; W = arm.matrix_world; size = max((W @ b.tail_local).z for b in arm.data.bones) - min((W @ b.head_local).z for b in arm.data.bones) or 1
rest = {f: min((W @ arm.data.bones[f].head_local).z, (W @ arm.data.bones[f].tail_local).z) for f in feet}
def note(what, fr, v): bad.setdefault(what, []).append((fr, v))
for fr in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(fr); B = arm.evaluated_get(bpy.context.evaluated_depsgraph_get()).pose.bones; at = lambda n, e: arm.matrix_world @ getattr(B[n], e)
    for u, l, lim in J:
        d = math.degrees((at(u, "tail") - at(u, "head")).angle(at(l, "tail") - at(l, "head"), 0))
        if d > lim + 1: note(f"{l} bends too far (limit {lim:g} degrees)", fr, d)
    down = []
    for f in feet:
        h, t = at(f, "head"), at(f, "tail"); z = min(h.z, t.z) - a.floor; m = (h + t) / 2; stands = z < rest[f] - a.floor + .02 * size
        if z < -.02 * size: note(f"{f} goes through the floor", fr, -z)
        if stands:
            down.append((h, t))
            if f in last and (m.xy - last[f]).length * fps > .06 * size: note(f"{f} slides while it stands (speed a second)", fr, (m.xy - last[f]).length * fps)
            last[f] = m.xy.copy()
        else: last.pop(f, None)
    if hips and feet and down:
        c = at(hips, "head"); P = [q for x in down for q in x]; r = .12 * size   # the feet as a box with a little room around them
        out = max(min(q.x for q in P) - r - c.x, c.x - max(q.x for q in P) - r, min(q.y for q in P) - r - c.y, c.y - max(q.y for q in P) - r)
        if out > 0: note("out of balance: the hips are not over the feet (right only for falling, walking or leaning)", fr, out)
for k, v in bad.items(): print(f"FAIL {k}: {len(v)} frames, first {v[0][0]}, worst {max(v, key=lambda t: t[1])[1]:.2f} at frame {max(v, key=lambda t: t[1])[0]}")
if not (J or feet): print("NOT MEASURED: no arms, legs or feet found by name, give --joint and --feet"); sys.exit(2)
print(f"{'NO: ' + str(len(bad)) + ' faults' if bad else 'No fault measured'} in frames {sc.frame_start}-{sc.frame_end}. Hands through objects and strange faces are not measured: look at the sheet."); sys.exit(1 if bad else 0)
