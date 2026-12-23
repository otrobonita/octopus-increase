"""Flat ink-on-paper look and shared props for the occasion images (Blender 5.x).

Materials:  P paper   I ink   G gold   R red
            L paper in the sun, ink in shadow   S gold in the sun, ink in shadow   Q gold in the sun, paper in shadow
Lines:      paper, gold and red shapes get ink lines; ink shapes get paper lines (Freestyle).
            line="thin" for small details, line=None for no outline, line="p"/"i" to force a colour.
Units are metres, z is up, and the camera normally looks along +y.
"""
import math
import random
from contextlib import contextmanager

import bpy
from mathutils import Matrix, Vector

HEX = {"I": "#15110d", "P": "#fff4df", "G": "#d9a34a", "R": "#b8432e"}
LINE = 4.2   # px at 1080
THIN = 2.6
K = {}
SCENES = {}


def scene(slug):
    """Register a scene function under its image file name."""
    def deco(f):
        SCENES[slug] = f
        return f
    return deco


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c) + (1.0,)


# ---------------------------------------------------------------- scene setup
def reset(seed=1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    random.seed(seed)
    K.clear()
    K["M"] = Matrix.Identity(4)
    sc = bpy.context.scene
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    sc.eevee.taa_render_samples = 32
    r.resolution_x = r.resolution_y = 1080
    r.resolution_percentage = 100
    r.dither_intensity = 0
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    w = bpy.data.worlds.new("Ink")
    sc.world = w
    w.use_nodes = True
    bg = next((n for n in w.node_tree.nodes if n.type == "BACKGROUND"), None)
    if bg is None:
        bg = w.node_tree.nodes.new("ShaderNodeBackground")
        out = w.node_tree.nodes.new("ShaderNodeOutputWorld")
        w.node_tree.links.new(bg.outputs[0], out.inputs[0])
    bg.inputs[0].default_value = lin(HEX["I"])
    K["mat"] = {k: flat_mat(k) for k in HEX}
    K["mat"]["L"] = lit_mat("PAPER_LIT", "I", "P")
    K["mat"]["S"] = lit_mat("SUN_ON_INK", "I", "G")
    K["mat"]["Q"] = lit_mat("SUN_ON_PAPER", "P", "G")
    K["col"] = {}
    for n in ("lines_ink", "lines_paper", "lines_ink_thin", "lines_paper_thin", "no_lines"):
        c = bpy.data.collections.new(n)
        sc.collection.children.link(c)
        K["col"][n] = c
    freestyle()


def flat_mat(k):
    m = bpy.data.materials.new({"I": "INK", "P": "PAPER", "G": "ACCENT", "R": "ACCENT_RED"}[k])
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = lin(HEX[k])
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def lit_mat(name, dark, light):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    new, link = nt.nodes.new, nt.links.new
    d = new("ShaderNodeBsdfDiffuse")
    d.inputs[0].default_value = (1, 1, 1, 1)
    s = new("ShaderNodeShaderToRGB")
    b = new("ShaderNodeRGBToBW")
    g = new("ShaderNodeMath")
    g.operation = "GREATER_THAN"
    g.inputs[1].default_value = 0.25
    ink, pap = new("ShaderNodeEmission"), new("ShaderNodeEmission")
    ink.inputs[0].default_value, pap.inputs[0].default_value = lin(HEX[dark]), lin(HEX[light])
    mix, o = new("ShaderNodeMixShader"), new("ShaderNodeOutputMaterial")
    link(d.outputs[0], s.inputs[0])
    link(s.outputs[0], b.inputs[0])
    link(b.outputs[0], g.inputs[0])
    link(g.outputs[0], mix.inputs[0])
    link(ink.outputs[0], mix.inputs[1])
    link(pap.outputs[0], mix.inputs[2])
    link(mix.outputs[0], o.inputs[0])
    return m


def freestyle():
    sc = bpy.context.scene
    sc.render.use_freestyle = True
    sc.render.line_thickness_mode = "ABSOLUTE"
    vl = bpy.context.view_layer
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    for ls in list(fs.linesets):
        fs.linesets.remove(ls)
    fs.crease_angle = math.radians(140)
    for name, col, px in (("lines_ink", "I", LINE), ("lines_paper", "P", LINE),
                          ("lines_ink_thin", "I", THIN), ("lines_paper_thin", "P", THIN)):
        ls = fs.linesets.new(name)
        ls.select_by_collection = True
        ls.collection = K["col"][name]
        ls.select_silhouette = ls.select_border = ls.select_crease = True
        st = bpy.data.linestyles.new(name) if ls.linestyle is None else ls.linestyle
        st.name = name
        st.color = lin(HEX[col])[:3]
        st.thickness = px
        st.caps = "ROUND"
        n = st.thickness_modifiers.new("hand", "NOISE")
        n.amplitude, n.period = px * 0.22, 70


def cam(loc, to, lens=60, shift=(0, 0)):
    c = bpy.data.cameras.new("Camera")
    c.lens, c.shift_x, c.shift_y, c.clip_end = lens, shift[0], shift[1], 500
    o = bpy.data.objects.new("Camera", c)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = o
    bpy.context.view_layer.update()
    K["cam"] = o


def sun(frm, to=(0, 0, 0)):
    """Light for L surfaces; `frm` is the direction the light comes from."""
    l = bpy.data.lights.new("Sun", "SUN")
    l.energy, l.angle = 6, 0
    o = bpy.data.objects.new("Sun", l)
    bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (Vector(to) - Vector(frm)).to_track_quat("-Z", "Y").to_euler()


# ---------------------------------------------------------------- transforms
@contextmanager
def at(loc=(0, 0, 0), yaw=0, scale=1, pitch=0, roll=0):
    old = K["M"]
    s = scale if hasattr(scale, "__len__") else (scale,) * 3
    K["M"] = old @ T(loc, yaw, pitch, roll) @ Matrix.Diagonal((*s, 1))
    try:
        yield
    finally:
        K["M"] = old


def T(loc=(0, 0, 0), yaw=0, pitch=0, roll=0):
    r = math.radians
    return (Matrix.Translation(loc) @ Matrix.Rotation(r(yaw), 4, "Z")
            @ Matrix.Rotation(r(pitch), 4, "X") @ Matrix.Rotation(r(roll), 4, "Y"))


def flat(loc=(0, 0, 0), yaw=0):
    """2D drawing plane lying on the floor or a table (x right, y away)."""
    return T(loc, yaw)


def up(loc=(0, 0, 0), yaw=0, tilt=0):
    """2D drawing plane standing up and facing the camera (x right, y up)."""
    return T(loc, yaw, 90 + tilt)


def face(loc):
    """2D drawing plane turned square to the camera."""
    inv = K["M"].inverted()
    return inv @ Matrix.Translation(K["M"] @ Vector(loc)) @ K["cam"].matrix_world.to_3x3().to_4x4()


# ---------------------------------------------------------------- objects
def add(me, mat="P", line="auto", M=None, smooth=False, name="part"):
    o = bpy.data.objects.new(name, me)
    me.materials.clear()
    me.materials.append(K["mat"][mat])
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    if line is None:
        c = "no_lines"
    else:
        c = "lines_paper" if (line == "p" or line == "pthin" or (line in ("auto", "thin") and mat in "IS")) else "lines_ink"
        if line in ("thin", "pthin", "ithin"):
            c += "_thin"
    K["col"][c].objects.link(o)
    o.matrix_world = K["M"] @ (M or Matrix.Identity(4))
    return o


def mesh(v, f, name="part"):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(p) for p in v], [], f)
    me.update()
    return me


BOXF = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]


def box(size, loc=(0, 0, 0), mat="P", line="auto", yaw=0, pitch=0, roll=0, taper=1, name="box"):
    """Box with its base centre at `loc`. taper scales the top."""
    x, y, z = size[0] / 2, size[1] / 2, size[2]
    t = taper
    v = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0),
         (-x * t, -y * t, z), (x * t, -y * t, z), (x * t, y * t, z), (-x * t, y * t, z)]
    return add(mesh(v, BOXF, name), mat, line, T(loc, yaw, pitch, roll), name=name)


def beam(a, b, w=0.035, mat="P", line="auto", d=None, name="beam"):
    a, b = Vector(a), Vector(b)
    d = d or w
    L = (b - a).length
    v = [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0)]
    v += [(x, y, L) for x, y, _ in v]
    ax = (b - a).normalized()
    ref = Vector((1, 0, 0)) if abs(ax.x) < 0.9 else Vector((0, 1, 0))
    yv = ax.cross(ref).normalized()
    xv = yv.cross(ax).normalized()
    M = Matrix((xv, yv, ax)).transposed().to_4x4()
    M.translation = a
    return add(mesh(v, BOXF, name), mat, line, M, name=name)


def lathe(prof, loc=(0, 0, 0), mat="P", line="auto", seg=72, yaw=0, pitch=0, roll=0, scale=(1, 1, 1), name="lathe"):
    """Spin a list of (radius, z) round the z axis."""
    v, f, rings = [], [], []
    for r, z in prof:
        if r < 1e-6:
            rings.append([len(v)] * seg)
            v.append((0, 0, z))
        else:
            rings.append(list(range(len(v), len(v) + seg)))
            v += [(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for i in range(seg)]
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            q = []
            for k in (a[i], a[j], b[j], b[i]):
                if k not in q:
                    q.append(k)
            if len(q) > 2:
                f.append(q)
    M = T(loc, yaw, pitch, roll) @ Matrix.Diagonal((*scale, 1))
    return add(mesh(v, f, name), mat, line, M, smooth=True, name=name)


def arc(cx, cz, r, a0, a1, n=12, rz=None):
    rz = rz or r
    return [(max(0, cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n))),
             cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def ball(r, loc, mat="P", line="auto", scale=(1, 1, 1), name="ball"):
    return lathe(arc(0, 0, r, -90, 90, 24), loc, mat, line, scale=scale, name=name)


def curve(pts, closed=False, n=8):
    """Catmull-Rom through 2D/3D points. A point written as (x, y, "c") is a sharp corner."""
    corner = [p[-1] == "c" for p in pts]
    P = [Vector(p[:-1] if c else p) for p, c in zip(pts, corner)]
    m = len(P)
    out = []
    for i in range(m if closed else m - 1):
        a, b = P[i], P[(i + 1) % m]
        p0 = P[i - 1] if (closed or i > 0) else a
        p3 = P[(i + 2) % m] if (closed or i + 2 < m) else b
        t1 = (b - a) if corner[i] else (b - p0) / 2
        t2 = (b - a) if corner[(i + 1) % m] else (p3 - a) / 2
        for k in range(n):
            t = k / n
            out.append(a * (2 * t**3 - 3 * t**2 + 1) + t1 * (t**3 - 2 * t**2 + t)
                       + b * (-2 * t**3 + 3 * t**2) + t2 * (t**3 - t**2))
    if not closed:
        out.append(P[-1])
    return out


def card(pts, M, mat="P", line="auto", smooth=True, z=0, n=8, name="card"):
    """Filled 2D shape on a drawing plane (see flat, up, face)."""
    p = curve(pts, True, n) if smooth else [Vector(q[:2]) for q in pts]
    clean = [q for i, q in enumerate(p) if (q - p[i - 1]).length > 1e-6]
    return add(mesh([(q.x, q.y, z) for q in clean], [list(range(len(clean)))], name), mat, line, M, name=name)


def stroke(pts, M, w=0.01, mat="I", smooth=True, taper=0.25, z=0.003, n=8, name="stroke"):
    """Brush line on a drawing plane, thinning towards both ends."""
    p = curve(pts, False, n) if smooth else [Vector(q[:2]) for q in pts]
    v, f, m = [], [], len(p)
    for i, q in enumerate(p):
        d = (p[min(i + 1, m - 1)] - p[max(i - 1, 0)])
        d = d.normalized() if d.length else Vector((1, 0))
        t = i / max(1, m - 1)
        h = w / 2 * (taper + (1 - taper) * min(1, 5 * t, 5 * (1 - t)))
        v += [(q.x - d.y * h, q.y + d.x * h, z), (q.x + d.y * h, q.y - d.x * h, z)]
    f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(m - 1)]
    o = add(mesh(v, f, name), mat, None, M, name=name)
    o.visible_shadow = False
    return o


def disc(r, M, mat="P", line="auto", z=0, ry=None, name="disc"):
    ry = ry or r
    return card([(r * math.cos(a * math.pi / 32), ry * math.sin(a * math.pi / 32)) for a in range(64)],
                M, mat, line, False, z, name=name)


def tube(pts, r, mat="P", line="auto", smooth=True, closed=False, n=8, name="tube"):
    p = curve(pts, closed, n) if smooth else [Vector(q) for q in pts]
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 4, True
    s = cu.splines.new("POLY")
    s.points.add(len(p) - 1)
    for q, w in zip(s.points, p):
        q.co = (*w, 1)
    s.use_cyclic_u = closed
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o)
    return add(me, mat, line, smooth=True, name=name)


# ---------------------------------------------------------------- props
def table(w, d, h, loc=(0, 0, 0), yaw=0, top="P", legs="I", t=0.045, leg=0.06, apron=0.09):
    with at(loc, yaw):
        box((w, d, t), (0, 0, h - t), top, name="table top")
        if apron:
            box((w - 0.12, d - 0.12, apron), (0, 0, h - t - apron), legs, name="table apron")
        for x in (-1, 1):
            for y in (-1, 1):
                box((leg, leg, h - t), (x * (w / 2 - leg), y * (d / 2 - leg), 0), legs, name="table leg")


def chair(loc=(0, 0, 0), yaw=0, mat="P", seat=0.46, w=0.44, d=0.42, back=0.95, slats=2, line="auto", vertical=False):
    """Plain wooden chair. At yaw 0 the back is away from the camera."""
    s = 0.036
    with at(loc, yaw):
        for x in (-1, 1):
            beam((x * w / 2, -d / 2, 0), (x * w / 2, -d / 2, seat), s, mat, line, name="chair leg")
            beam((x * w / 2, d / 2 + 0.03, 0), (x * w / 2, d / 2, seat), s, mat, line, name="chair leg")
            beam((x * w / 2, d / 2, seat), (x * w / 2, d / 2 + 0.07, back), s, mat, line, name="chair post")
            beam((x * w / 2, -d / 2, seat * 0.42), (x * w / 2, d / 2, seat * 0.42), s * 0.6, mat, line, name="rung")
        box((w + 0.05, d + 0.06, 0.035), (0, 0, seat), mat, line, name="chair seat")
        n = slats
        if vertical:
            box((w, 0.028, 0.08), (0, d / 2 + 0.065, back - 0.09), mat, line, name="chair rail")
            for i in range(n):
                x = -w / 2 + w * (i + 1) / (n + 1)
                beam((x, d / 2 + 0.01, seat + 0.03), (x, d / 2 + 0.06, back - 0.08), 0.022, mat, line, name="spindle")
        else:
            for i in range(n):
                z = seat + (back - seat) * (i + 1) / n - 0.1
                box((w, 0.026, 0.085), (0, d / 2 + 0.07 * (z - seat) / (back - seat), z), mat, line, name="chair slat")


def flame(loc, h=0.07, mat="G", line=None, wick=True):
    M = face(loc)
    if wick:
        stroke([(0, -h * 0.18), (0.004, h * 0.16)], M, h * 0.07, "I" if mat == "P" else "P", False, 1, z=0.002)
    w = h * 0.27
    card([(0, 0), (w * 0.68, h * 0.07), (w, h * 0.26), (w * 0.78, h * 0.5), (w * 0.34, h * 0.78), (h * 0.02, h, "c"), (-w * 0.28, h * 0.76),
          (-w * 0.74, h * 0.48), (-w, h * 0.25), (-w * 0.68, h * 0.07)], M, mat, line, z=0.001, name="flame")
    if wick and mat != "P":
        stroke([(0, -h * 0.05), (0.002, h * 0.25)], M, h * 0.07, "I", False, 0.6, z=0.004)


def candle(loc, h=0.2, r=0.013, lit=False, mat="P", fl="G", fh=0.07, holder=None, line="auto"):
    x, y, z = loc
    if holder:
        lathe([(0, 0), (r * 3, 0), (r * 3, 0.008), (r * 1.6, 0.012), (r * 1.6, 0.03), (0, 0.03)], loc, holder, "thin", name="holder")
        z += 0.022
    lathe([(0, 0), (r, 0), (r, h * 0.985), (r * 0.8, h), (0, h)], (x, y, z), mat, line, seg=40, name="candle")
    if lit:
        flame((x, y, z + h + fh * 0.15), fh, fl)
    else:
        tube([(x, y, z + h - 0.002), (x + 0.001, y, z + h + 0.009), (x + 0.004, y, z + h + 0.017)], 0.0016, "P", None, name="wick")


def plate(loc, r=0.13, mat="P", line="auto"):
    lathe([(0, 0.004), (r * 0.6, 0.004), (r * 0.66, 0.006), (r, 0.018), (r, 0.021), (r * 0.7, 0.011), (r * 0.62, 0.008), (0, 0.008)],
          loc, mat, line, name="plate")
    x, y, z = loc
    ring = [(r * 0.64 * math.cos(a * math.pi / 24), r * 0.64 * math.sin(a * math.pi / 24)) for a in range(49)]
    stroke(ring, flat((x, y, z + 0.0125)), 0.0035, "I" if mat != "I" else "P", False, 1)


def bowl(loc, r=0.1, h=0.07, mat="P", fill=None, line="auto", fill_line="thin"):
    lathe([(0, 0), (r * 0.45, 0), (r * 0.45, 0.008)] + arc(0, h, r, -72, 0, 14, h - 0.006)
          + [(r * 0.94, h)] + [(q[0] * 0.94, q[1]) for q in arc(0, h, r, 0, -90, 14, h - 0.014)], loc, mat, line, name="bowl")
    if fill:
        disc(r * 0.9, flat((loc[0], loc[1], loc[2] + h * 0.86)), fill, fill_line, name="bowl contents")


def mug(loc, r=0.042, h=0.09, mat="P", fill="I", yaw=0, line="auto"):
    with at(loc, yaw):
        tube([(r * 0.9, 0, h * 0.8), (r * 1.6, 0, h * 0.78), (r * 1.75, 0, h * 0.45), (r * 1.4, 0, h * 0.2), (r * 0.9, 0, h * 0.2)],
             r * 0.13, mat, line, name="mug handle")
        lathe([(0, 0), (r * 0.94, 0), (r, 0.006), (r, h), (r * 0.9, h), (r * 0.9, h * 0.8), (0, h * 0.8)], (0, 0, 0), mat, line, name="mug")
        if fill:
            disc(r * 0.89, flat((0, 0, h * 0.86)), fill, None, name="coffee")


def cup(loc, r=0.045, h=0.06, mat="P", fill="I", yaw=0, saucer=True):
    with at(loc, yaw):
        z = 0
        if saucer:
            plate((0, 0, 0), r * 1.75, mat)
            z = 0.01
        tube([(r * 0.9, 0, z + h * 0.8), (r * 1.55, 0, z + h * 0.8), (r * 1.5, 0, z + h * 0.42), (r * 0.7, 0, z + h * 0.3)], r * 0.1, mat, name="cup handle")
        lathe([(0, z), (r * 0.5, z)] + arc(0, z + h, r, -62, 0, 12, h * 0.95) + [(r * 0.92, z + h), (r * 0.86, z + h * 0.8), (0, z + h * 0.8)],
              (0, 0, 0), mat, name="cup")
        if fill:
            disc(r * 0.86, flat((0, 0, z + h * 0.84)), fill, None, name="coffee")


def clock(loc, r=0.16, time=(5, 0), mat="P", hands="I", yaw=0, rim="P"):
    """Wall clock with plain ticks and no numerals."""
    M = up(loc, yaw)
    ink = "I" if mat != "I" else "P"
    disc(r * 1.13, M, "I" if rim == "P" else "P", "p" if rim == "P" else "auto", z=0.0, name="clock rim")
    disc(r, M, mat, "auto", z=0.012, name="clock face")
    for i in range(12):
        a = math.radians(30 * i)
        k = 0.74 if i % 3 == 0 else 0.82
        stroke([(r * k * math.sin(a), r * k * math.cos(a)), (r * 0.92 * math.sin(a), r * 0.92 * math.cos(a))], M,
               r * (0.055 if i % 3 == 0 else 0.03), ink, False, 1, z=0.02)
    h, m = time
    for ang, ln, w in ((30 * (h % 12) + m / 2, 0.5, 0.075), (6 * m, 0.76, 0.05)):
        a = math.radians(ang)
        stroke([(-r * 0.12 * math.sin(a), -r * 0.12 * math.cos(a)), (r * ln * math.sin(a), r * ln * math.cos(a))], M, r * w, hands if hands != mat else ink,
               False, 1, z=0.024)
    disc(r * 0.06, M, hands if hands != mat else ink, None, z=0.028)


def window(loc, w=1.0, h=1.2, cols=2, rows=2, glass="I", frame="P", sill=True, yaw=0, t=0.06, depth=0.07):
    with at(loc, yaw):
        card([(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], up((0, 0.05, 0)), glass, None, False, name="window glass")
        for x in (-1, 1):
            box((t, depth, h + t), (x * w / 2, 0, -t / 2), frame, name="window frame")
        for z in (0, h):
            box((w + t, depth, t), (0, 0, z - t / 2), frame, name="window frame")
        for i in range(1, cols):
            box((t * 0.6, depth * 0.6, h - t), (-w / 2 + w * i / cols, 0, t / 2), frame, name="mullion")
        for i in range(1, rows):
            box((w - t, depth * 0.55, t * 0.5), (0, 0.0, h * i / rows), frame, name="glazing bar")
        if sill:
            box((w + 0.24, 0.2, 0.04), (0, -0.07, -t / 2 - 0.04), frame, name="window sill")


def door(loc, w=0.9, h=2.05, mat="P", yaw=0, panels=((0.12, 0.42), (0.52, 0.9)), frame="P", knob="I", cols=1):
    with at(loc, yaw):
        for x in (-1, 1):
            box((0.1, 0.1, h + 0.1), (x * (w / 2 + 0.05), -0.02, 0), frame, name="door frame")
        box((w + 0.26, 0.13, 0.11), (0, -0.02, h + 0.02), frame, name="door frame")
        box((w, 0.05, h), (0, 0.02, 0), mat, name="door")
        cw = (w - 0.12 * (cols + 1)) / cols
        for c in range(cols):
            x0 = -w / 2 + 0.12 + c * (cw + 0.12)
            for a, b in panels:
                card([(x0, a * h), (x0 + cw, a * h), (x0 + cw, b * h), (x0, b * h)], up((0, -0.008, 0)), mat, "auto", False, name="door panel")
                g = 0.03
                card([(x0 + g, a * h + g), (x0 + cw - g, a * h + g), (x0 + cw - g, b * h - g), (x0 + g, b * h - g)], up((0, -0.012, 0)), mat, "thin", False,
                     name="door panel")
        ball(0.028, (w / 2 - 0.07, -0.045, h * 0.47), knob, "thin", name="door knob")


def sheet(loc, w=0.21, d=0.297, yaw=0, mat="P", curl=0, line="auto"):
    M = flat(loc, yaw)
    p = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]
    if curl:
        p = [(-w / 2, -d / 2), (w / 2 - curl, -d / 2), (w / 2, -d / 2 + curl), (w / 2, d / 2), (-w / 2, d / 2)]
    card(p, M, mat, line, False, name="sheet")
    if curl:
        card([(w / 2 - curl, -d / 2), (w / 2, -d / 2 + curl), (w / 2 - curl * 0.95, -d / 2 + curl * 0.9)], M, mat, line, False, z=0.004, name="curl")


def apple(loc, r=0.04, mat="P", leaf=True, line="auto", tilt=0):
    prof = [(0, r * 0.12)] + [(r * a, r * b) for a, b in ((0.25, 0.03), (0.55, 0.1), (0.85, 0.45), (1.0, 0.95), (0.98, 1.3), (0.8, 1.65), (0.5, 1.78), (0.25, 1.72), (0.08, 1.58), (0, 1.52))]
    p = curve([(a, b) for a, b in prof], False, 5)
    with at(loc, random.uniform(0, 90), pitch=tilt):
        lathe([(max(0, q.x), q.y) for q in p], (0, 0, 0), mat, line, name="apple")
    x, y, z = loc
    F = face((x, y - r * 0.3, z + r * 1.62))
    stroke([(0, 0), (r * 0.03, r * 0.16)], F, r * 0.13, "I" if mat != "I" else "P", False, 1, name="stalk")
    stroke([(r * 0.03, r * 0.13), (r * 0.08, r * 0.3), (r * 0.17, r * 0.5)], F, r * 0.13, mat, taper=0.8, name="stalk")
    if leaf:
        M = face((x + r * 0.1, y, z + r * 1.95))
        card([(0, 0, "c"), (r * 0.45, r * 0.32), (r * 1.0, r * 0.28, "c"), (r * 0.55, -r * 0.02)], M, "P" if mat == "I" else mat, "thin", z=0.01, name="leaf").visible_shadow = False


def leaf(M, x, y, ang, L, w=0.32, mat="P", line="thin", z=0.0, vein=False):
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    card([(*R(0, 0), "c"), R(L * 0.45, L * w), (*R(L, 0), "c"), R(L * 0.45, -L * w)], M, mat, line, z=z, name="leaf")
    if vein:
        stroke([R(L * 0.1, 0), R(L * 0.8, 0)], M, L * 0.05, "I" if mat != "I" else "P", z=z + 0.002)


def coat(M, s=1.0, mat="P", line="auto", kind=0, z=0, buttons=True, hood=False):
    """A coat hanging from a hook at the origin of the drawing plane."""
    ink = "I" if mat != "I" else "P"
    k = [1.0, 0.86, 1.12][kind % 3]
    body = [(-0.03, -0.02), (-0.12, -0.07), (-0.235, -0.16), (-0.285, -0.42), (-0.30, -0.72 * k), (-0.225, -0.75 * k), (-0.205, -0.60 * k, "c"),
            (-0.215, -1.02 * k), (-0.10, -1.06 * k), (0.02, -1.03 * k), (0.13, -1.06 * k), (0.225, -1.01 * k), (0.205, -0.60 * k, "c"),
            (0.23, -0.74 * k), (0.30, -0.70 * k), (0.285, -0.40), (0.235, -0.15), (0.12, -0.06), (0.03, -0.02)]
    P = [(p[0] * s, p[1] * s, *p[2:]) for p in body]
    card(P, M, mat, line, z=z, name="coat")
    S = lambda pts, w=0.011, dz=0.004: stroke([(a * s, b * s) for a, b in pts], M, w * s, ink, z=z + dz)
    S([(-0.2, -0.26), (-0.215, -0.42), (-0.205, -0.6 * k)])
    S([(0.2, -0.25), (0.215, -0.42), (0.205, -0.6 * k)])
    S([(0.0, -0.2), (0.012, -0.6 * k), (0.02, -1.02 * k)])
    card([(q[0] * s, q[1] * s, *q[2:]) for q in ((-0.03, -0.015), (-0.115, -0.06), (-0.075, -0.17), (0.0, -0.235, "c"), (0.075, -0.17), (0.115, -0.06), (0.03, -0.015), (0, -0.045))],
         M, mat, line, z=z + 0.006, name="collar")
    S([(0, -0.05), (0, -0.23)], 0.009, 0.009)
    if buttons:
        for i in range(3):
            disc(0.013 * s, M @ Matrix.Translation((0.05 * s, (-0.32 - 0.17 * i) * s, 0)), ink, None, z=z + 0.006)
    if kind % 3 != 1:
        S([(-0.16, -0.66 * k), (-0.06, -0.68 * k)])
        S([(0.09, -0.68 * k), (0.17, -0.66 * k)])
    stroke([(0, -0.045 * s), (0, 0.0)], M, 0.012 * s, mat, False, 1, z=z + 0.01)


def hook(loc, mat="P"):
    x, y, z = loc
    tube([(x, y, z + 0.05), (x, y - 0.04, z + 0.045), (x, y - 0.07, z + 0.005), (x, y - 0.09, z + 0.035)], 0.008, mat, "thin", name="hook")


def grass(loc, s=0.1, n=4, mat="P"):
    M = face(loc)
    for i in range(n):
        x = (i - (n - 1) / 2) * s * 0.18
        b = (i - (n - 1) / 2) * s * 0.22 + random.uniform(-0.05, 0.05) * s
        h = s * random.uniform(0.6, 1.0)
        stroke([(x, 0), (x + b * 0.3, h * 0.55), (x + b, h)], M, s * 0.07, mat, taper=0.15)


def light_patch(pts, z=0.002, mat="P", line=None):
    """Lit shape on a floor, e.g. light falling through a window."""
    card(pts, flat((0, 0, z)), mat, line, False, name="light")


def rbox(size, loc=(0, 0, 0), mat="P", r=0.03, line="auto", yaw=0, pitch=0, roll=0, seg=4, name="soft box"):
    """Box with rounded edges, for upholstery and ceramics."""
    import bmesh
    x, y, z = size[0] / 2, size[1] / 2, size[2]
    v = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    me = mesh(v, BOXF, name)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=seg, profile=0.5, affect="EDGES")
    bm.to_mesh(me)
    bm.free()
    return add(me, mat, line, T(loc, yaw, pitch, roll), smooth=True, name=name)


def blob(M, rx, ry, mat="P", line="auto", wob=0.15, n=12, z=0, at_=(0, 0), name="blob"):
    pts = []
    for i in range(n):
        a, k = 2 * math.pi * i / n, 1 + random.uniform(-wob, wob)
        pts.append((at_[0] + rx * k * math.cos(a), at_[1] + ry * k * math.sin(a)))
    return card(pts, M, mat, line, z=z, name=name)


def flower(M, x, y, r, mat="G", petals=5, line="thin", centre="I", z=0, turn=0):
    for i in range(petals):
        a = math.radians(turn + 360 * i / petals)
        c, s = math.cos(a), math.sin(a)
        R = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
        card([R(r * 0.12, 0), R(r * 0.55, r * 0.36), R(r, r * 0.2), R(r, -r * 0.2), R(r * 0.55, -r * 0.36)], M, mat, line, z=z + i * 0.0004, name="petal")
    if centre:
        disc(r * 0.24, M @ Matrix.Translation((x, y, 0)), centre, None, z=z + 0.004, name="flower centre")


def polys(shapes, M, mat, z=0, name="flecks"):
    """Many small unlined shapes in one mesh."""
    v, f = [], []
    for sh in shapes:
        f.append(list(range(len(v), len(v) + len(sh))))
        v += [(x, y, z) for x, y in sh]
    return add(mesh(v, f, name), mat, None, M, name=name)


def powder(M, r, mat, at_=(0, 0), z=0, n=150, specks=260, spread=1.0, lean=(0.0, 0.0)):
    """A burst of thrown colour powder: a soft clumped cloud that thins out into grains."""
    out = []

    def grain(x, y, q):
        k = 9 if q > r * 0.03 else 6
        a0 = random.uniform(0, 6.28)
        out.append([(x + q * random.uniform(0.82, 1.12) * math.cos(a0 + 6.283 * i / k), y + q * random.uniform(0.82, 1.12) * math.sin(a0 + 6.283 * i / k)) for i in range(k)])

    for _ in range(n):
        a, d = random.uniform(0, 6.283), min(1.0, abs(random.gauss(0, 0.5)))
        q = r * (0.05 + 0.2 * (1 - d) ** 1.1) * random.uniform(0.7, 1.15)
        grain(at_[0] + r * d * math.cos(a) * 0.95 + lean[0] * d, at_[1] + r * d * math.sin(a) * 0.85 + lean[1] * d, q)
    for _ in range(specks):
        a, d = random.uniform(0, 6.283), 0.72 + abs(random.gauss(0, 0.42)) * spread
        q = r * random.uniform(0.006, 0.034) * max(0.35, 1.5 - 0.6 * d)
        grain(at_[0] + r * d * math.cos(a) + lean[0] * d, at_[1] + r * d * math.sin(a) * 0.9 + lean[1] * d, q)
    polys(out, M, mat, z, "powder")


def eggshell(loc, r=0.05, mat="G", yaw=0, pitch=0, roll=0, cut=0.15, tall=1.25):
    """Half an eggshell with a jagged edge, open side up."""
    for k, m, ln in ((1.0, mat, "auto"), (0.93, "I", None)):
        seg, v, f, prev = 56, [], [], None
        jag = random.Random(7)
        rim = [cut + jag.uniform(-0.13, 0.13) if i % 4 else cut + jag.choice((-0.16, 0.18)) for i in range(seg)]
        for j in range(11):
            row = []
            for i in range(seg):
                a, t = 2 * math.pi * i / seg, j / 10
                zt = -1 + (rim[i] + 1) * t
                row.append(len(v))
                rr = r * k * math.sqrt(max(0, 1 - zt * zt))
                v.append((rr * math.cos(a), rr * math.sin(a), r * tall * (zt * k + 1)))
            if prev:
                f += [(prev[i], prev[(i + 1) % seg], row[(i + 1) % seg], row[i]) for i in range(seg)]
            prev = row
        add(mesh(v, f, "eggshell"), m, ln, T(loc, yaw, pitch, roll), smooth=True, name="eggshell")


def book(loc, w=0.17, d=0.24, h=0.035, yaw=0, mat="I", pages="P"):
    """Closed book lying flat."""
    with at(loc, yaw):
        box((w, d, 0.005), (0, 0, 0), mat, name="book cover")
        box((w - 0.012, d - 0.014, h - 0.01), (0.004, 0, 0.005), pages, "thin", name="book pages")
        box((w, d, 0.005), (0, 0, h - 0.005), mat, name="book cover")
        box((0.008, d, h), (-w / 2 + 0.002, 0, 0), mat, name="book spine")


def coat_on_chair(loc, yaw=0, mat="P", chair_mat="P", k=1.0, back=0.95):
    """Coat over the back of a chair, seen from the front, shoulders still filled as if worn."""
    ink = "I" if mat != "I" else "P"
    with at(loc, yaw):
        chair((0, 0, 0), 0, chair_mat, back=back)
        # tails hang behind the seat
        card([(-0.235 * k, 0.03), (0.235 * k, 0.03), (0.25 * k, -0.16), (0.245 * k, -0.27), (0.1, -0.29), (0.0, -0.275), (-0.12, -0.292), (-0.245 * k, -0.27), (-0.25 * k, -0.16)],
             up((0, 0.27, 0.47)), mat, name="coat tails")
        stroke([(0.01, 0.0), (0.0, -0.27)], up((0, 0.265, 0.47)), 0.011, ink, name="vent")
        M = up((0, 0.13, back + 0.045))
        card([(-0.075, 0.03), (0.075, 0.03), (0.06, -0.1), (0.0, -0.29, "c"), (-0.06, -0.1)], M, "I", None, z=-0.002, name="lining")
        disc(0.085, M @ Matrix.Translation((0, 0.012, 0)), "I", "p" if mat == "I" else "auto", z=-0.01, ry=0.04, name="empty collar")
        for x in (-1, 1):
            card([(x * 0.13, -0.005), (x * 0.215 * k, -0.03), (x * 0.30 * k, -0.11), (x * 0.345 * k, -0.33), (x * 0.36 * k, -0.62), (x * 0.33 * k, -0.665), (x * 0.265 * k, -0.655),
                  (x * 0.245 * k, -0.6), (x * 0.24 * k, -0.33), (x * 0.18 * k, -0.12)], M, mat, z=-0.004, name="sleeve")
            stroke([(x * 0.252 * k, -0.6), (x * 0.352 * k, -0.612)], M, 0.011, ink, True, 0.7, z=0.0, name="cuff")
        for x in (-1, 1):
            card([(x * 0.06, 0.035), (x * 0.14, 0.0), (x * 0.215 * k, -0.035), (x * 0.25 * k, -0.1), (x * 0.238 * k, -0.3), (x * 0.255 * k, -0.47), (x * 0.25 * k, -0.52), (x * 0.12, -0.535),
                  (x * (0.004 if x > 0 else -0.012), -0.53, "c"), (x * 0.004, -0.27, "c"), (x * 0.05, -0.08)], M, mat, z=0.004 if x < 0 else 0.002, name="coat front")
            card([(x * 0.05, 0.045), (x * 0.115, 0.02), (x * 0.15, -0.07), (x * 0.115, -0.115), (x * 0.012, -0.275, "c"), (x * 0.04, -0.12)], M, mat, z=0.009, name="lapel")
            stroke([(x * 0.12, -0.39), (x * 0.205 * k, -0.375)], M, 0.013, ink, z=0.012, name="pocket")
        for i in range(2):
            disc(0.013, M @ Matrix.Translation((-0.045, -0.335 - 0.11 * i, 0)), ink, None, z=0.012, name="button")


def ribbon(pts, M, w0, w1, mat="G", line="auto", z=0, n=10, name="ribbon"):
    """Outlined band that follows a curve, with a round tip."""
    p = curve(pts, False, n)
    a, b, m = [], [], len(p)
    for i, q in enumerate(p):
        d = (p[min(i + 1, m - 1)] - p[max(i - 1, 0)]).normalized()
        h = (w0 + (w1 - w0) * i / (m - 1)) / 2
        a.append((q.x - d.y * h, q.y + d.x * h))
        b.append((q.x + d.y * h, q.y - d.x * h))
    d = (p[-1] - p[-2]).normalized()
    t0 = math.atan2(d.y, d.x)
    tip = [(p[-1].x + w1 / 2 * math.cos(t0 + math.radians(90 - 18 * i)), p[-1].y + w1 / 2 * math.sin(t0 + math.radians(90 - 18 * i))) for i in range(1, 10)]
    return card(a + tip + b[::-1], M, mat, line, False, z, name=name)


def club_chair(loc, yaw=0, mat="I", leg=0.12, w=0.92, d=0.86, back=0.95, tuft=True):
    ink = "I" if mat != "I" else "P"
    with at(loc, yaw):
        for x in (-1, 1):
            for y in (-1, 1):
                lathe([(0, 0), (0.018, 0), (0.03, leg), (0, leg)], (x * (w / 2 - 0.09), y * (d / 2 - 0.09), 0), mat, seg=24, name="chair leg")
        rbox((w - 0.04, d - 0.04, 0.17), (0, 0, leg), mat, 0.03, name="base")
        rbox((w - 0.32, d - 0.16, 0.17), (0, -0.07, leg + 0.17), mat, 0.055, name="seat cushion")
        rbox((w - 0.2, 0.24, back - leg - 0.1), (0, d / 2 - 0.13, leg + 0.1), mat, 0.075, pitch=-7, name="back")
        for x in (-1, 1):
            rbox((0.19, d - 0.05, 0.46), (x * (w / 2 - 0.09), -0.02, leg + 0.03), mat, 0.07, name="arm")
        if tuft:
            M = up((0, d / 2 - 0.262, leg + 0.1), 0, -7)
            for r_, n in ((0.44, 4), (0.58, 3)):
                for i in range(n):
                    disc(0.012, M @ Matrix.Translation(((i - (n - 1) / 2) * 0.15, r_, 0)), ink, None, z=0.012, name="button")


def pencil(a, b, r=0.004, mat="G"):
    a, b = Vector(a), Vector(b)
    t = (b - a).normalized()
    beam(a, b - t * r * 5, r * 2, mat, "thin", name="pencil")
    q = t.to_track_quat("Z", "Y").to_matrix().to_4x4()
    q.translation = b - t * r * 5
    add(lathe_mesh([(r * 1.1, 0), (r * 0.35, r * 3.6), (0, r * 5)]), "P", "thin", q, smooth=True, name="pencil tip")


def lathe_mesh(prof, seg=24):
    o = lathe(prof, seg=seg)
    me = o.data.copy()
    bpy.data.objects.remove(o)
    return me


def steam(loc, h=0.12, mat="P"):
    M = face(loc)
    for x, k in ((-0.018, 1), (0.018, 0.8)):
        stroke([(x, 0), (x + 0.014, h * 0.3 * k), (x - 0.012, h * 0.62 * k), (x + 0.01, h * k)], M, 0.006, mat, taper=0.2)


def floor_lines(y0, y1, xs, mat="P", w=0.012, z=0.001, vanish=0.0):
    for x in xs:
        stroke([(x, y0), (x * (1 - vanish), y1)], flat((0, 0, z)), w, mat, False, 0.6, name="floorboard")


def pole(loc, H=3.4, arm=1.1, ring=0.34, mat="P", s=1.0, dens=1.0):
    """Swedish midsummer pole: leaf-wrapped cross with two hanging rings."""
    with at(loc, scale=s):
        tube([(0, 0, 0), (0, 0, H)], 0.045, mat, None, False, name="pole")
        zc = H * 0.8
        tube([(-arm, 0, zc), (arm, 0, zc)], 0.04, mat, None, False, name="crossbar")
        M = up((0, -0.06, 0))
        def leaves(px, py, ang, L):
            leaf(M, px, py, ang + random.uniform(-14, 14), L * random.uniform(0.8, 1.15), 0.3, mat, "thin", random.uniform(0, 0.02))
        n = int(26 * dens)
        for i in range(n):
            z = H * (0.1 + 0.9 * i / n)
            leaves(0.02, z, 38, 0.17), leaves(-0.02, z, 142, 0.17)
        for i in range(int(13 * dens)):
            x = arm * (0.12 + 0.88 * i / int(13 * dens))
            for sx in (-1, 1):
                leaves(sx * x, zc, 60 if sx > 0 else 120, 0.15), leaves(sx * x, zc, -50 if sx > 0 else 230, 0.15)
        for sx in (-1, 1):
            cx, cz = sx * arm * 0.86, zc - ring - 0.16
            tube([(cx, 0, zc), (cx, 0, cz + ring)], 0.012, mat, None, False, name="string")
            tube([(cx + ring * math.cos(a * math.pi / 12), 0, cz + ring * math.sin(a * math.pi / 12)) for a in range(24)], 0.03, mat, None, closed=True, name="ring")
            for i in range(int(22 * dens)):
                a = 360 * i / int(22 * dens)
                c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
                leaves(cx + ring * c, cz + ring * q, a + 55, 0.12), leaves(cx + ring * c, cz + ring * q, a + 180 - 40, 0.1)


def crown(loc, r=0.17, mat="G", wilt=False, green="P", line="thin", s=1.0):
    """Flower crown lying down: flowers and leaves round a ring, each turned to the camera."""
    n = 11
    x0, y0, z0 = loc
    pts = [(x0 + r * math.cos(2 * math.pi * i / 24), y0 + r * math.sin(2 * math.pi * i / 24), z0 + 0.03) for i in range(24)]
    tube(pts, 0.011 * s, green, "thin", closed=True, name="crown ring")
    order = sorted(range(n), key=lambda i: -math.sin(2 * math.pi * (i + 0.5) / n))
    for i in order:
        a = 2 * math.pi * (i + 0.5) / n
        x, y = x0 + r * math.cos(a), y0 + r * math.sin(a)
        M = face((x, y - 0.012, z0 + (0.03 if wilt else 0.045) * s)) @ Matrix.Diagonal((s, s, 1, 1))
        out = 0 if math.cos(a) > 0 else 180
        leaf(M, 0, 0, out + (-35 if wilt else 30), 0.085, 0.27, green, line, -0.004)
        leaf(M, 0, 0, (out + 180 + (40 if wilt else -35)), 0.07, 0.27, green, line, -0.005)
        q = 0.043 + 0.008 * (i % 3)
        if not wilt:
            flower(M, 0, 0.004, q, mat, 6, line, "I", turn=17 * i)
        else:
            for k, ang in enumerate((-125, -95, -62, -150, -30)):
                leaf(M, 0, 0.01, ang + random.uniform(-9, 9), q * random.uniform(1.0, 1.4), 0.24, mat, line, 0.001 * k)
            disc(q * 0.3, M @ Matrix.Translation((0, 0.012, 0)), "I", None, z=0.008)
