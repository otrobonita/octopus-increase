"""Occasions from March to June. One function per image, built from kit.py."""
from kit import *


def field(y=9, z=0.0, h=0.0, mat="I", line="p"):
    card([(-14, -30, "c"), (-14, h + 0.1), (-7, h + 0.35), (0, h + 0.1), (6, h + 0.3), (14, h), (14, -30, "c")],
         up((0, y, z)), mat, line, name="horizon")


@scene("0320-nowruz")
def nowruz():
    cam((0, -2.5, 1.46), (0, 0, 1.23), 58)
    window((0, 0.27, 1.0), 1.12, 1.25, 2, 2, glass="P", frame="I", sill=False)
    box((1.9, 0.46, 0.06), (0, 0.02, 0.84), "P", name="windowsill")
    M = up((-0.35, 0.0, 0.955))
    card([(-0.12, 0), (0.12, 0), (0.125, 0.1), (-0.125, 0.1)], M, "I", None, False, name="wheat grass")
    for i in range(27):
        x = -0.118 + 0.236 * i / 26
        h, lean = 0.31 - 5.0 * x * x + random.uniform(-0.04, 0.04), x * 0.95 + random.uniform(-0.03, 0.03)
        card([(x - 0.0055, 0.08), (x + 0.0055, 0.08), (x + 0.004 + lean * 0.35, h * 0.6), (x + lean, h), (x - 0.004 + lean * 0.35, h * 0.6)], M, "I", None, False, z=0.0004 * i, name="blade")
    bowl((-0.35, 0, 0.9), 0.14, 0.075, "I")
    M = up((0.0, 0.05, 1.055))
    stroke([(0, -0.15), (0, -0.09)], M, 0.022, "I", False, 1)
    stroke([(-0.065, -0.148), (0.065, -0.148)], M, 0.022, "I", False, 1)
    disc(0.118, M, "I", None, name="mirror")
    disc(0.1, M, "P", None, 0.004, name="mirror")
    disc(0.092, M, "I", None, 0.006, name="mirror")
    stroke([(-0.045, -0.012), (0.02, 0.055)], M, 0.013, "P", False, 0.4, 0.01)
    stroke([(-0.03, -0.045), (0.05, 0.035)], M, 0.007, "P", False, 0.4, 0.01)
    for x, y, z in ((0.355, 0.05, 0.945), (0.475, 0.05, 0.945), (0.415, 0.035, 1.03), (0.415, -0.06, 0.95)):
        apple((x, y, z), 0.056, "G", leaf=z > 1)
    bowl((0.41, 0, 0.9), 0.155, 0.09, "I")


@scene("0322-holi")
def holi():
    cam((0.5, -6.2, 1.55), (0.1, 0, 1.45), 46)
    box((9, 0.3, 0.13), (0, 0.1, 3.0), "P", name="coping")
    stroke([(-4.5, 0), (4.5, 0)], up((0, -0.02, 0)), 0.022, "P", False, 1)
    for x in (-3.2, -2.1, -1.0, 0.1, 1.2, 2.3, 3.4):
        stroke([(x, 0), (x * 2.2, -4.5)], flat((0, 0, 0)), 0.02, "P", False, 1)
    for y in (-0.55, -1.3, -2.3, -3.5):
        stroke([(-6, y), (6, y)], flat((0, 0, 0)), 0.02, "P", False, 1)
    M = up((1.75, -0.02, 0))
    arch = [(-0.48, 0, "c"), (-0.48, 1.45), (-0.36, 1.85), (0, 2.15, "c"), (0.36, 1.85), (0.48, 1.45), (0.48, 0, "c")]
    card(arch, M, "I", name="archway")
    card([(p[0] * 0.8, p[1] * 0.93, *p[2:]) for p in arch], M, "I", "thin", z=0.01, name="archway")
    M = up((-0.62, -0.03, 1.55))
    powder(M, 0.72, "G", n=190, specks=420, lean=(0.05, 0.1))
    powder(M, 0.36, "P", (0.34, 0.26), 0.01, 80, 260, 1.4, (0.1, 0.1))
    powder(M, 0.13, "P", (-0.42, -0.22), 0.011, 30, 60, 1.6)
    for m, n in (("G", 60), ("P", 22)):
        out = []
        for _ in range(n):
            q, x, y = random.uniform(0.008, 0.028), random.gauss(-0.6, 0.42), -abs(random.gauss(0.1, 0.32)) - 0.04
            out.append([(x + q * 1.4 * math.cos(a), y + q * math.sin(a)) for a in (0, 1, 2, 3, 4, 5.2)])
        polys(out, flat((0, 0, 0.004)), m)


@scene("0328-easter")
def easter():
    cam((0.05, -2.55, 1.5), (0.05, 0, 0.98), 62)
    sun((-3.2, -0.8, 2.0))
    M = up((0, 9, 0))
    card([(-6, 0.1), (6, 0.1), (6, 0.62), (-6, 0.62)], M, "P", None, False, name="dawn")
    card([(-6, -3), (-6, 0.3), (-4, 0.4), (-2.4, 0.24), (-0.6, 0.35), (1.2, 0.22), (3, 0.41), (4.6, 0.3), (6, 0.38), (6, -3)], M, "I", None, z=0.05, name="hills")
    box((3.4, 0.7, 0.24), (0, 0, 0.64), "L", name="ledge")
    for x0, x1, z0 in ((-0.62, -0.58, 0.64), (0.33, 0.37, 0.64)):
        stroke([(x0, 0.0), (x1, 0.12), (x0 + 0.01, 0.24)], up((0, -0.36, z0)), 0.01, "I", taper=0.5, name="crack")
    for i in range(3):
        box((3.4, 0.6, 0.02), (0, 0.02, 0.4 - 0.26 * i), "I", name="stone course")
    eggshell((-0.33, -0.02, 0.88), 0.088, "G", 0, 0, 10, 0.1)
    eggshell((-0.06, -0.16, 0.978), 0.088, "G", 24, 0, 122, 0.0)
    with at((0.4, 0.0, 0.88), -12):
        rbox((0.4, 0.28, 0.045), (0, 0, 0), "P", 0.02, name="folded cloth")
        rbox((0.385, 0.27, 0.04), (0.004, 0, 0.046), "P", 0.018, name="folded cloth")
        rbox((0.38, 0.265, 0.035), (-0.004, 0, 0.087), "P", 0.016, name="folded cloth")


@scene("0401-april-fools")
def april():
    cam((0.0, -4.2, 1.7), (-0.03, 0, 0.46), 68)
    club_chair((0.18, 0.25, 0), 14, "I", leg=0.3, back=1.17)
    M = T((0.13, -0.05, 0.075), 0, 34) @ Matrix.Rotation(math.radians(-68), 4, "Z")
    card([(0.045, 0.14, "c"), (0.05, 0.12), (0.16, 0.06), (0.17, -0.07), (0.09, -0.155), (-0.06, -0.165), (-0.165, -0.08), (-0.165, 0.05), (-0.055, 0.12), (-0.05, 0.14),
          (-0.075, 0.225, "c"), (0.075, 0.225, "c")], M, "P", name="whoopee cushion")
    stroke([(-0.105, 0.0), (-0.085, -0.085), (0.0, -0.115)], M, 0.011, "I")
    stroke([(-0.045, 0.135), (0.045, 0.135)], M, 0.012, "I")
    with at((-0.6, -0.55, 0), 15):
        for i, (dx, dy) in enumerate(((0.025, 0.02), (0.012, 0.01), (0, 0))):
            sheet((dx, dy, 0.004 + 0.008 * i), 0.6, 0.5)
        M = flat((0, 0, 0.024))
        card([(-0.26, 0.105), (0.26, 0.105), (0.26, 0.205), (-0.26, 0.205)], M, "G", None, False, name="headline")
        for c in range(3):
            x = -0.26 + c * 0.18
            for r in range(8):
                stroke([(x, 0.06 - r * 0.036), (x + 0.158 * (0.6 if r == 7 else 1), 0.06 - r * 0.036)], M, 0.008, "I", False, 1, name="column")


@scene("0422-earth-day")
def earth():
    cam((0, -3.7, 2.0), (0, 0.6, 0.98), 46)
    window((0, 2.4, 1.32), 1.5, 1.0, 3, 1, glass="P", frame="P", t=0.07)
    stroke([(-0.75, 0.17), (0.75, 0.15)], up((0.02, 2.44, 1.32)), 0.014, "I", taper=1, name="ground")
    M = up((0.02, 2.35, 1.32))
    tube([(0.0, 2.34, 1.48), (0.008, 2.34, 1.62), (0, 2.34, 1.74)], 0.013, "G", "thin", name="trunk")
    blob(M, 0.135, 0.17, "G", "auto", 0.13, 11, 0.0, (0, 0.5), name="tree")
    stroke([(-0.03, 0.42), (0.0, 0.36)], M, 0.01, "I", z=0.004)
    stroke([(0.045, 0.5), (0.005, 0.42)], M, 0.01, "I", z=0.004)
    box((3.0, 2.5, 0.06), (0, 0.35, 0.69), "I", name="conference table")
    for x in (-1.0, 1.0):
        box((0.1, 0.1, 0.69), (x, -0.6, 0), "I", name="table leg")
    for r in range(6):
        for c in range(7):
            x, y = (c - 3) * 0.36, -0.68 + r * 0.38
            sheet((x, y, 0.753), 0.2, 0.28)
            M = flat((x, y, 0.756))
            leaf(M, -0.035, -0.055, 58, 0.14, 0.3, "I", None)
            stroke([(-0.06, 0.105), (0.06, 0.105)], M, 0.012, "I", False, 1)


@scene("0430-walpurgis")
def walpurgis():
    cam((0, -4.6, 1.35), (0, 0, 1.3), 50)
    M = up((0, 30, 0))
    card([(-16, -30, "c"), (-16, 1.6), (-9, 2.4), (-3, 4.1), (1.6, 5.3), (4.6, 5.2), (8, 3.7), (12, 2.4), (16, 2.0), (16, -30, "c")], M, "I", "p", name="hill")
    F = up((2.9, 29.5, 5.28))
    card([(-0.62, 0), (-0.7, 0.5), (-0.42, 0.95), (-0.4, 1.5, "c"), (-0.12, 1.15), (0.08, 2.2, "c"), (0.3, 1.2), (0.5, 1.55, "c"), (0.62, 0.8), (0.72, 0.35), (0.6, 0)], F, "G", None, name="bonfire")
    for a, b in (((-0.75, -0.12), (0.6, 0.16)), ((0.75, -0.12), (-0.6, 0.16))):
        stroke([a, b], F, 0.13, "I", False, 1, 0.02, name="logs")
    for x, y in ((-0.5, 2.0), (0.42, 2.5), (0.05, 3.0), (-0.2, 2.6), (0.7, 2.1)):
        disc(0.05, F @ Matrix.Translation((x, y, 0)), "G", None, name="spark")
    for x, h in ((-8.2, 1.3), (-7.6, 0.9), (9.4, 1.2), (10.1, 1.6)):
        y = 2.45 if x < 0 else 3.0
        card([(x - 0.35, y - 0.3), (x, y + h, "c"), (x + 0.35, y - 0.3)], M, "I", "pthin", False, z=0.1, name="spruce")
    for y in (-0.17, 0.0, 0.17):
        box((2.3, 0.15, 0.04), (0, y, 0.46), "P", name="bench slat")
    for z in (0.64, 0.82):
        box((2.3, 0.035, 0.12), (0, 0.29, z), "P", name="bench back")
    for x in (-0.95, 0.95):
        box((0.07, 0.44, 0.46), (x, 0, 0), "P", name="bench leg")
        box((0.07, 0.05, 0.94), (x, 0.32, 0), "P", name="bench post")
    # a heap of folded winter coats at one end, a scarf over the backrest, a hat on the seat
    M = up((-0.4, -0.1, 0.5))
    for i, (dx, w, mat) in enumerate(((0.0, 0.98, "P"), (0.05, 0.93, "I"), (-0.03, 0.9, "P"), (0.04, 0.84, "I"), (-0.02, 0.76, "P"))):
        y, h, ink, zz = i * 0.128, 0.13, "I" if mat == "P" else "P", 0.012 * i
        X = lambda u: dx + u * w / 2
        card([(X(-0.96), y + 0.01), (X(-1.03), y + 0.065), (X(-0.95), y + h - 0.005), (X(-0.4), y + h + 0.012), (X(0.3), y + h + 0.004), (X(0.9), y + h - 0.004), (X(1.0), y + 0.06), (X(0.94), y + 0.004), (X(0.0), y - 0.004)],
             M, mat, z=zz, name="folded coat")
        stroke([(X(-0.93), y + 0.068), (X(-0.2), y + 0.074), (X(0.3), y + 0.066)], M, 0.011, ink, z=zz + 0.003, name="fold")
        for u in (0.5, 0.68):
            disc(0.015, M @ Matrix.Translation((X(u), y + 0.04, 0)), ink, None, z=zz + 0.004, name="button")
    # collar of the top coat, and one sleeve that slipped out
    card([(-0.2, 0.64, "c"), (-0.1, 0.72), (0.06, 0.72), (0.17, 0.645, "c"), (0.06, 0.61), (-0.02, 0.575, "c"), (-0.1, 0.61)], M, "P", z=0.07, name="collar")
    stroke([(-0.12, 0.665), (-0.02, 0.645), (0.09, 0.665)], M, 0.011, "I", z=0.074)
    card([(0.13, 0.33, "c"), (0.34, 0.33, "c"), (0.345, 0.05), (0.335, -0.2, "c"), (0.19, -0.21, "c"), (0.155, 0.05)], M, "P", z=0.075, name="sleeve")
    stroke([(0.186, -0.15), (0.338, -0.14)], M, 0.012, "I", False, 1, z=0.08, name="cuff")
    stroke([(0.225, 0.26), (0.262, 0.03)], M, 0.011, "I", z=0.08, name="crease")
    M = up((0.62, 0.2, 0.5))
    ribbon([(0.0, 0.44), (0.0, 0.2), (0.012, 0.03)], M, 0.15, 0.15, "I", "p", name="scarf")
    for y in (0.36, 0.26, 0.16):
        stroke([(-0.072, y), (0.074, y)], M, 0.03, "P", False, 1, z=0.004, name="scarf stripe")
    M = up((0.32, -0.2, 0.5))
    card([(-0.15, 0.06), (-0.135, 0.15), (-0.06, 0.215), (0.045, 0.21), (0.12, 0.15), (0.14, 0.06)], M, "I", "p", z=0.0, name="knitted hat")
    card([(-0.17, 0.0, "c"), (0.16, 0.0, "c"), (0.155, 0.075, "c"), (-0.165, 0.075, "c")], M, "P", z=0.005, name="hat brim")
    for i in range(7):
        stroke([(-0.135 + i * 0.045, 0.012), (-0.135 + i * 0.045, 0.064)], M, 0.008, "I", False, 1, z=0.01, name="ribbing")
    disc(0.045, M @ Matrix.Translation((-0.005, 0.245, 0)), "P", z=0.008, name="pompom")


@scene("0501-workers-day")
def workers():
    cam((0.02, -5.1, 1.5), (0.02, 0, 1.36), 50)
    box((2.3, 0.05, 0.12), (-0.48, 0, 1.94), "P", name="hook rail")
    for i, x in enumerate((-1.36, -0.77, -0.18, 0.42)):
        hook((x, -0.03, 1.97), "I")
        coat(up((x, -0.13, 1.99)), 0.94, "P", kind=i)
    clock((1.16, -0.02, 2.2), 0.24, (5, 0), "G")
    tube([(-1.1, -0.1, 3.6), (-1.1, -0.1, 2.72)], 0.032, "P", name="steam pipe")
    tube([(-1.1, -0.1, 2.9), (-0.9, -0.1, 2.9), (-0.72, -0.1, 2.9)], 0.022, "P", smooth=False, name="steam pipe")
    lathe([(0, 0), (0.05, 0), (0.05, 0.03), (0.09, 0.04), (0.09, 0.09), (0.03, 0.1), (0.03, 0.13), (0.1, 0.13), (0.1, 0.32), (0.07, 0.38), (0.02, 0.4), (0.02, 0.44), (0, 0.44)],
          (-0.7, -0.1, 2.52), "P", name="whistle")
    tube([(-0.7, -0.1, 2.52), (-0.7, -0.1, 2.36)], 0.006, "P", None, name="pull cord")
    ball(0.022, (-0.7, -0.1, 2.35), "P", name="pull cord")
    stroke([(-3, 0), (3, 0)], up((0, 0.35, 0.12)), 0.012, "P", False, 1)
    coat_on_chair((1.1, -0.75, 0.12), -22, "P", "P", 1.0)


@scene("0502-orthodox-easter")
def orthodox():
    cam((0, -2.15, 1.45), (0, 0, 0.9), 62)
    sun((-2.6, -1.2, 2.4))
    table(1.7, 0.8, 0.75, top="L")
    candle((-0.36, 0.12, 0.75), 0.27, 0.017, True, fl="P", fh=0.09, holder="P")
    egg = [(0.05 * math.sin(math.radians(t)) * (1 + 0.09 * math.cos(math.radians(t))), 0.062 * (1 - math.cos(math.radians(t)))) for t in range(8, 173, 8)]
    lathe([(0, 0)] + egg + [(0, 0.124)], (-0.1, -0.13, 0.755), "R", name="red egg", roll=12)
    with at((0.24, 0.03, 0.75)):
        for x, a, s in ((-0.04, 24, 1.0), (0.23, -22, 0.9)):
            with at((x, 0.0, 0), a, s):
                ball(0.135, (0, 0.06, 0.066), "I", scale=(0.86, 1.1, 0.64), name="dark crust")
                M = up((0, -0.1, 0.07), 0, -8)
                blob(M, 0.115, 0.078, "I", "p", 0.05, 15, 0.008, name="crust edge")
                blob(M, 0.094, 0.06, "P", None, 0.1, 17, 0.014, name="torn bread")
                for _ in range(16):
                    b, d = random.uniform(0, 6.28), random.uniform(0, 0.8)
                    blob(M, random.uniform(0.004, 0.009), random.uniform(0.003, 0.006), "I", None, 0.3, 7, 0.018, (0.078 * d * math.cos(b), 0.046 * d * math.sin(b)), name="crumb")
        for x, y in ((0.0, -0.2), (0.08, -0.17), (0.13, -0.23), (0.05, -0.26)):
            blob(flat((x, y, 0.004)), 0.011, 0.009, "I", None, 0.3, 7, name="crumb")


@scene("0516-eid-al-adha")
def adha():
    cam((0.55, -4.0, 1.95), (0.2, 0, 0.6), 57)
    sun((-2, -2.2, 3.4))
    table(1.25, 0.85, 0.75, top="L", legs="I")
    plate((-0.38, -0.2, 0.75), 0.16)
    plate((0.36, -0.2, 0.75), 0.16)
    lathe([(0, 0), (0.18, 0), (0.22, 0.02), (0.22, 0.028), (0, 0.028)], (-0.02, 0.14, 0.75), "P", name="platter")
    lathe([(0, 0.03), (0.168, 0.03), (0.168, 0.05)] + arc(0, 0.05, 0.164, 4, 80, 14, 0.13) + [(0.03, 0.183), (0.02, 0.19), (0.03, 0.205), (0.02, 0.226), (0, 0.228)],
          (-0.02, 0.14, 0.75), "G", name="covered dish")
    chair((0.76, -0.66, 0), 146)
    chair((-0.36, 0.72, 0), 6)


@scene("0519-vesak")
def vesak():
    cam((0, -2.4, 1.3), (0.03, 0, 0.66), 64)
    box((1.5, 0.6, 0.05), (0, 0, 0.4), "P", name="low table")
    for x in (-0.62, 0.62):
        box((0.07, 0.5, 0.4), (x, 0, 0), "I", name="leg")
    X = -0.14
    bowl((X, 0, 0.45), 0.2, 0.11, "I")
    disc(0.182, flat((X, 0, 0.545)), "I", None, name="water")

    def petal(ang, L, w, z):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        R = lambda u, v: (u * c - v * s, u * s + v * c)
        card([R(-0.02, 0), R(L * 0.22, L * w * 0.72), R(L * 0.5, L * w), R(L * 0.78, L * w * 0.66), (*R(L, 0), "c"), R(L * 0.78, -L * w * 0.66), R(L * 0.5, -L * w), R(L * 0.22, -L * w * 0.72)],
             up((X, -0.02, 0.55)), "G", z=z, name="lotus petal")

    for i, (a, L, w) in enumerate(((75, 0.34, 0.24), (105, 0.34, 0.24), (48, 0.335, 0.22), (132, 0.335, 0.22), (12, 0.33, 0.19), (168, 0.33, 0.19), (28, 0.325, 0.23), (152, 0.325, 0.23),
                                   (54, 0.3, 0.3), (126, 0.3, 0.3), (90, 0.285, 0.36))):
        petal(a, L, w, 0.004 * i)
    candle((0.4, 0.02, 0.45), 0.22, 0.021, True, fl="P", fh=0.09, holder="I")


@scene("0530-mothers-day-se")
def mothers():
    cam((-0.04, -2.5, 1.5), (-0.04, 0, 1.13), 55)
    sun((-2.6, 0.6, 2.2))
    table(1.7, 0.75, 0.75, top="L")
    cup((-0.28, -0.08, 0.75), 0.064, 0.082, "P", "I", 0)
    steam((-0.28, -0.08, 0.86), 0.17)
    cup((0.2, -0.02, 0.75), 0.064, 0.082, "P", "I", 25)
    window((-0.86, 0.72, 1.2), 0.66, 1.0, 2, 2, glass="P", frame="P")
    M = up((0.32, 0.7, 1.52)) @ Matrix.Rotation(math.radians(-4), 4, "Z")
    card([(-0.27, -0.21), (0.27, -0.21), (0.27, 0.21), (-0.27, 0.21)], M, "P", None, False, name="child's drawing")

    def S(p, w=0.014, sm=True):
        stroke(p, M, w, "G", sm, 0.7, 0.006, name="crayon")

    S([(-0.12, -0.15), (-0.125, 0.0), (-0.02, 0.105), (0.095, -0.005), (0.085, -0.155)], sm=False)
    S([(-0.135, 0.0), (0.1, -0.006)])
    S([(-0.225, -0.15), (-0.05, -0.158), (0.1, -0.15), (0.23, -0.157)])
    S([(-0.045, -0.15), (-0.045, -0.07), (0.005, -0.068), (0.008, -0.15)], 0.011, False)
    disc(0.042, M @ Matrix.Translation((0.17, 0.115, 0)), "G", None, z=0.006, name="crayon")
    for i in range(9):
        a = 2 * math.pi * i / 9
        S([(0.17 + 0.057 * math.cos(a), 0.115 + 0.057 * math.sin(a)), (0.17 + 0.084 * math.cos(a), 0.115 + 0.084 * math.sin(a))], 0.009, False)
    S([(0.185, -0.152), (0.18, -0.07)], 0.01)
    for i in range(5):
        a = 2 * math.pi * i / 5 + 0.3
        disc(0.014, M @ Matrix.Translation((0.18 + 0.02 * math.cos(a), -0.06 + 0.02 * math.sin(a), 0)), "G", None, z=0.007, name="crayon")
    disc(0.013, M @ Matrix.Translation((0, 0.186, 0)), "I", None, z=0.008, name="pin")


@scene("0605-environment-day")
def environment():
    cam((0.12, -3.7, 1.35), (0.12, 0, 1.13), 50)
    M = up((-0.28, 0, 1.5))
    st = up((-0.28, 0.02, 1.5))
    card([(-0.62, 0.82), (0.62, 0.82), (0.62, -0.28), (0.12, -0.82), (-0.62, -0.82)], M, "P", None, False, name="poster")
    rnd = random.Random(4)
    for r in range(8):
        for c in range(6):
            x, y = -0.5 + c * 0.205 + (0.1 if r % 2 else 0), 0.72 - r * 0.205
            if x > 0.52 or (x - 0.12) * 1.08 + (-0.82 - y) > -0.14 or y < -0.76:
                continue
            a = 62 if (r + c) % 2 else 118
            leaf(M, x - 0.085 * math.cos(math.radians(a)), y - 0.085, a, 0.19, 0.27, "I", None, 0.004)
            stroke([(x - 0.05 * math.cos(math.radians(a)), y - 0.05), (x + 0.06 * math.cos(math.radians(a)), y + 0.055)], M, 0.007, "P", z=0.007, name="vein")
    card([(0.62, -0.28, "c"), (0.5, -0.32), (0.27, -0.42), (0.17, -0.6), (0.12, -0.82, "c"), (0.35, -0.6)], M, "P", "auto", z=0.03, name="curl")
    stroke([(0.5, -0.36), (0.33, -0.5), (0.2, -0.7)], M, 0.012, "I", z=0.034)
    for k, w in ((1, 0.013), (0.72, 0.009)):
        cx, cy = 0.45, -0.72
        stroke([(cx + 0.02 * k, cy + 0.25 * k), (cx + 0.2 * k, cy + 0.13 * k), (cx + 0.25 * k, cy - 0.08 * k), (cx + 0.14 * k, cy - 0.24 * k), (cx - 0.08 * k, cy - 0.27 * k),
                (cx - 0.23 * k, cy - 0.2 * k)], st, w, "P", name="stain")
    for x, y0, y1 in ((0.44, -0.98, -1.2), (0.58, -0.92, -1.08), (0.33, -0.99, -1.1)):
        stroke([(x, y0), (x + 0.005, y1)], st, 0.013, "P", False, 0.3, name="stain")
    for _ in range(24):
        disc(rnd.uniform(0.004, 0.011), st @ Matrix.Translation((0.46 + rnd.gauss(0, 0.1), -0.72 + rnd.gauss(0, 0.1), 0)), "P", None, name="stain")
    stroke([(-3, 0), (3, 0)], up((0, 0.05, 0.16)), 0.013, "P", False, 1)
    X, Y = 0.88, -0.4
    lathe([(0, 0), (0.12, 0), (0.17, 0.03), (0.2, 0.16), (0.17, 0.29), (0.145, 0.31), (0.12, 0.3), (0, 0.3)], (X, Y, 0.09), "G", name="designer pot")
    disc(0.13, flat((X, Y, 0.397)), "I", None, name="soil")
    M = up((X, Y - 0.05, 0.39))
    for pts, ls in (([(0, 0), (0.0, 0.26), (-0.08, 0.42), (-0.2, 0.4), (-0.25, 0.27)], (-105, -80, -128)),
                    ([(0.01, 0), (0.05, 0.3), (0.13, 0.41), (0.21, 0.33), (0.23, 0.18)], (-75, -98, -50)),
                    ([(0, 0), (0.03, 0.4), (0.0, 0.6), (-0.07, 0.66), (-0.13, 0.58)], (-110, -85, -140))):
        stroke(pts, M, 0.016, "P", taper=0.6, z=0.01, name="stem")
        x, y = pts[-1]
        for i, a in enumerate(ls):
            leaf(M, x, y, a, 0.19 - 0.02 * i, 0.17, "P", "thin", 0.012 + 0.002 * i, True)
    for x, y, a in ((0.5, -0.62, 20), (1.18, -0.7, 200)):
        leaf(flat((0, 0, 0.09)), x, y, a, 0.18, 0.25, "P", "thin", 0, True)


@scene("0606-national-day-se")
def national():
    cam((0.02, -2.5, 1.6), (0, 0, 0.97), 58)
    sun((-2.6, -1.4, 2.8))
    table(1.7, 0.85, 0.75, top="L")
    lathe([(0, 0), (0.075, 0), (0.075, 0.012), (0.03, 0.03), (0.012, 0.045), (0, 0.045)], (-0.36, 0.08, 0.75), "P", name="flag foot")
    with at((-0.36, 0.08, 0.79), roll=8):
        tube([(0, 0, 0), (0, 0, 0.55)], 0.0065, "P", name="flag pole")
        ball(0.014, (0, 0, 0.56), "P", name="flag pole")
        M = up((0.008, 0, 0.32))
        W, H = 0.33, 0.21

        def band(x0, x1, y0, y1, mat, line, z):
            xs = [x0 + (x1 - x0) * i / 24 for i in range(25)]
            wave = [0.012 * math.sin(x / W * 6.0) for x in xs]
            card([(x, y0 + q) for x, q in zip(xs, wave)] + [(x, y1 + q) for x, q in reversed(list(zip(xs, wave)))], M, mat, line, False, z, name="flag")

        band(0, W, 0, H, "I", "p", 0)
        band(0.004, W - 0.004, H * 0.4, H * 0.6, "G", None, 0.004)
        band(W * 0.3, W * 0.42, 0.003, H - 0.003, "G", None, 0.005)
    X, Y = 0.3, -0.04
    lathe([(0, 0), (0.12, 0), (0.24, 0.012), (0.24, 0.02), (0, 0.02)], (X, Y, 0.75), "P", name="cake plate")
    v, f, R = [], [], 0.185
    a0, a1, n = 62, 256, 40
    for z in (0.77, 0.905):
        v.append((X, Y, z))
        v += [(X + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), Y + R * math.sin(math.radians(a0 + (a1 - a0) * i / n)), z) for i in range(n + 1)]
    m = n + 2
    f += [(0, *range(n + 1, 0, -1)), (m, *range(m + 1, m + n + 2))]
    f += [(i, i + 1, m + i + 1, m + i) for i in range(1, n + 1)]
    f += [(1, 0, m, m + 1)[::-1], (0, n + 1, m + n + 1, m)[::-1]]
    add(mesh(v, f, "cake"), "P", name="cake")
    for ang in (a0, a1):
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        nx, ny = (s, -c) if ang == a0 else (-s, c)
        for z in (0.812, 0.858):
            beam((X + nx * 0.002 + c * 0.004, Y + ny * 0.002 + s * 0.004, z), (X + nx * 0.002 + c * 0.183, Y + ny * 0.002 + s * 0.183, z), 0.007, "I", None, name="cake layer")
    for i in range(6):
        a = math.radians(a0 + 16 + (a1 - a0 - 32) * i / 5)
        lathe([(0, 0), (0.026, 0.004), (0.028, 0.014), (0.017, 0.026), (0.02, 0.03), (0.01, 0.043), (0, 0.05)], (X + 0.145 * math.cos(a), Y + 0.145 * math.sin(a), 0.905), "P", "thin", name="cream")
    for x, y in ((0.42, -0.16), (0.36, -0.12), (0.46, -0.08), (0.39, -0.2)):
        blob(flat((x, y, 0.774)), 0.009, 0.007, "I", None, 0.3, 7, name="crumb")
    beam((0.52, -0.33, 0.754), (0.66, -0.2, 0.754), 0.012, "I", d=0.004, name="fork")


@scene("0625-midsummer-eve")
def eve():
    cam((0, -4.4, 1.15), (0.0, 0, 1.12), 44)
    field(26, 0.6)
    M = up((0, 26, 0.9))
    for x, y, h in ((-9.4, 0.0, 2.1), (-8.5, -0.05, 2.9), (7.9, -0.1, 2.4), (8.9, -0.05, 3.1), (9.8, 0.0, 1.9)):
        card([(x - 0.44, y), (x, y + h, "c"), (x + 0.44, y)], M, "I", "pthin", False, z=0.1, name="spruce")
    pole((0.25, 5.2, 0), 4.35, 1.35, 0.42, "P")
    crown((-0.6, -0.8, 0.0), 0.3, "G", s=1.3)
    with at((0.78, -0.35, 0), -20):
        for x in (-0.2, 0.2):
            rbox((0.12, 0.26, 0.4), (x, 0, 0), "P", 0.02, name="accordion")
        for i in range(8):
            box((0.024, 0.235 if i % 2 else 0.26, 0.375 if i % 2 else 0.395), (-0.119 + i * 0.034, 0, 0), "I", "p", name="bellows")
        for i in range(9):
            box((0.05, 0.012, 0.026), (0.2, -0.136, 0.05 + i * 0.034), "I", None, name="keys")
        for r in range(5):
            for c in range(2):
                disc(0.011, up((-0.222 + c * 0.044, -0.135, 0.08 + r * 0.055)), "I", None, name="buttons")
        box((0.36, 0.02, 0.03), (0, -0.12, 0.4), "P", "thin", name="strap")
    for x, y in ((-1.35, -0.9), (-0.1, -0.2), (1.35, -1.0), (0.3, -1.3), (-1.0, 0.8), (1.9, 1.7), (-0.3, 2.4), (-1.7, 2.2), (0.35, 0.6), (2.2, 3), (-1.2, -1.6)):
        grass((x, y, 0), 0.17, 5)


@scene("0626-midsummer-day")
def day():
    cam((0, -4.4, 1.75), (0.0, 0, 0.8), 44)
    sun((3.0, 3.6, 2.3))
    box((40, 34, 0.02), (0, 12, -0.02), "L", None, name="field")
    pole((1.15, 6.6, 0), 3.55, 1.12, 0.36, "P")
    with at((-0.24, -0.35, 0.004), -13):
        M = flat()
        W, H = 1.05, 0.8
        card([(-W, -H, "c"), (-W * 0.3, -H * 1.02), (W * 0.4, -H * 0.98), (W, -H, "c"), (W * 1.01, 0), (W, H, "c"), (0, H * 1.02), (-W, H, "c"), (-W * 0.99, 0)], M, "I", None, name="blanket")
        for x in (-0.84, -0.76, 0.74, 0.82):
            stroke([(x, -H * 0.97), (x, H * 0.97)], M, 0.022, "P", False, 1, name="check")
        for y in (-0.62, -0.54, 0.5, 0.58):
            stroke([(-W * 0.97, y), (W * 0.97, y)], M, 0.022, "P", False, 1, name="check")
        for i in range(27):
            x = -W + 2 * W * i / 26
            for s in (-1, 1):
                stroke([(x, s * H), (x + 0.008, s * (H + 0.05))], M, 0.012, "I", False, 1, name="fringe")
        for _ in range(80):
            disc(random.uniform(0.006, 0.013), M @ Matrix.Translation((random.uniform(-0.98, 0.98), random.uniform(-0.75, 0.75), 0)), "P", None, z=0.006, name="dew")
    crown((-0.26, -0.42, 0.02), 0.37, "G", True, s=1.65)
    for x, y in ((-1.7, 0.9), (1.45, -0.6), (0.9, 1.4), (-1.0, 2.6), (1.9, 2.6), (-2.6, 3.6), (1.15, -1.5), (-1.5, -1.5)):
        grass((x, y, 0), 0.17, 5, "I")
