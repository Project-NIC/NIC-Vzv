#!/usr/bin/env python3
"""Writes the model of the cheap or the middle version: small.py cheap|middle FOLDER

Both stand on the same chassis and differ only by their eyes. Millimetres; x across, y to the back,
z up; the front wheels turn on the line y = 0, z = 32.5. The rear steering and other parts are those
of the big one, whose front axle is at y = 17.
"""
import math
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).parent
FRONT, BACK, HALF = -70, 130, 70     # the body
CORNER = 24                          # its rear corners
BIG = -17                            # parts of the big one move by this along y
BASE = 107                           # from the front axle to the rear one
LOW = 45                             # middle of the low rangefinders
HIGH = 102                           # middle of the high ones, to look over the cans in the pocket
TILT = 32.5                          # the lasers on the roof look down by, degrees
ROOF = {"cheap": 200, "middle": 245}  # underside of the roof

# Low rangefinders: angle from the front, middle of the back of the module. The front one sits in a
# window, so that a can in the pocket does not hit it.
RING = [(0, 0, FRONT + 4), (30, 48, FRONT - 3.5), (60, HALF + 3.5, -53), (90, HALF + 1, 62),
        (120, 0, 0), (150, 0, 0), (180, 0, BACK + 1)]
for n, a in ((4, 120), (5, 150)):    # these two sit on the rounded corner
    c, s = math.cos(math.radians(a - 90)), math.sin(math.radians(a - 90))
    RING[n] = (a, HALF - CORNER + (CORNER + 1) * c, BACK - CORNER + (CORNER + 1) * s)
RING += [(-a, -x, y) for a, x, y in RING if 0 < a < 180]
if len(sys.argv) != 3 or sys.argv[1] not in ROOF:
    sys.exit(__doc__)
KIND, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
if KIND == "middle":
    RING = [r for r in RING if r[0] % 90 == 0]
OUT.mkdir(parents=True, exist_ok=True)


def out(angle):
    a = math.radians(angle)
    return math.sin(a), -math.cos(a)


def pts(points):
    return "[" + ", ".join(f"[{x:.3f} mm, {y:.3f} mm]" for x, y in points) + "]"


def vec(*v):
    return "[" + ", ".join(f"{c:.8f}" for c in v) + "]"


def place(x, y, z, zdir, xdir):
    return f"place(origin: [{x:.3f} mm, {y:.3f} mm, {z:.3f} mm], z: {vec(*zdir)}, x: {vec(*xdir)})"


ORIGIN = "  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n"
MIRROR = "  frame om = place(origin: [0, 0, 0], z: [0, 0, 1], x: [-1, 0, 0])\n"


def part(name, title, head, body):
    text = f'partdown 3\npart "{title}" {{\n{head}{body}{ORIGIN}{MIRROR}}}\n'
    (OUT / f"{name}.part.txt").write_text(text)


def printed(color):
    return f'  material "PETG"\n  made by print(walls: 3, infill: 25)\n  color "{color}"\n'


def bought(what, mass, color):
    return (f'  material "ABS"\n  mass {mass} g\n  bought\n  designation "{what}"\n'
            f'  color "{color}"\n  // rough: rozměry a hmotnost jsou odhad.\n')


# Yellow body with a seat for every low rangefinder.
seats = ""
for i, (a, x, y) in enumerate(RING):
    ux, uy = out(a)
    tx, ty = -uy, ux
    deep = 3 if abs(a) > 100 else 5
    p = [(x + s * 6.5 * tx - d * ux, y + s * 6.5 * ty - d * uy)
         for s, d in ((1, 0), (-1, 0), (-1, deep), (1, deep))]
    seats += (f"  sketch seat_plan_{i} on xy({LOW - 13} mm) {{ outline = polygon({pts(p)}) }}\n"
              f"  seat_{i} = extrude(seat_plan_{i}, 26 mm)\n")
length, middle = BACK - FRONT, (BACK + FRONT) / 2
part("telo", "Tělo", printed("#f4b70f"), f"""\
  sketch ring_plan on xy(14 mm) {{
    outer = rect({2 * HALF} mm, {length} mm, center: [0, {middle} mm], \
corner: [3 mm, 3 mm, {CORNER} mm, {CORNER} mm])
    inner = rect({2 * HALF - 5} mm, {length - 5} mm, center: [0, {middle} mm], \
corner: [1 mm, 1 mm, {CORNER - 2.5} mm, {CORNER - 2.5} mm])
    outline = outer - inner
  }}
  ring = extrude(ring_plan, 58 mm)
  sketch fender_plan on yz({HALF - 1} mm) {{
    band = circle(d: 78 mm, center: [0, 32.5 mm]) - circle(d: 73 mm, center: [0, 32.5 mm])
    outline = band & rect(90 mm, 60 mm, center: [0, 68.5 mm])
  }}
  fender = extrude(fender_plan, 33 mm)
  other_fender = mirror(fender, across: yz)
  sketch shaft_plan on yz {{ outline = circle(d: 26 mm, center: [0, 32.5 mm]) }}
  shaft_ways = cut(shaft_plan)
  // Tudy procházejí stěny kapsy.
  sketch slot_plan on xz({-FRONT + 1} mm) {{
    outline = rect(4 mm, 22 mm, center: [30.5 mm, 24 mm]) + \
rect(4 mm, 22 mm, center: [-30.5 mm, 24 mm])
  }}
  slots = cut(slot_plan, depth: 5 mm)
  sketch window_plan on xz({-FRONT + 1} mm) {{ outline = rect(13 mm, 27 mm, \
center: [0, {LOW} mm]) }}
  window = cut(window_plan, depth: 4.9 mm)
{seats}""")

# Floor with the pocket: two walls lead two cans one behind the other.
wall = [(29, FRONT + 5), (32, FRONT + 5), (32, -155), (36, -164), (33.5, -164), (29, -155)]
part("podlaha", "Podlaha s kapsou", printed("#2e3135"), f"""\
  sketch floor_plan on xy(16 mm) {{ outline = rect(134 mm, {length - 6} mm, \
center: [0, {middle} mm], corner: [1 mm, 1 mm, 21 mm, 21 mm]) }}
  floor = extrude(floor_plan, 4 mm)
  sketch wall_plan on xy(8 mm) {{ a = polygon({pts(wall)})
    outline = a + mirror(a, across: y) }}
  walls = extrude(wall_plan, 26 mm)
  wheel_way = hole(floor.bottom, at: [0, {-BASE} mm], d: 41 mm)
  foot_ways = hole(floor.bottom, at: [[17.6 mm, -90.5 mm], [-17.6 mm, -90.5 mm], \
[17.6 mm, -123.5 mm], [-17.6 mm, -123.5 mm]], d: 2.8 mm)
""")

# Hood.
part("kapota", "Kapota", printed("#2e3135"), """\
  sketch wall_plan on xy(72 mm) {
    outer = rect(132 mm, 194 mm, center: [0, 31 mm], corner: [6 mm, 6 mm, 22 mm, 22 mm])
    inner = rect(126 mm, 188 mm, center: [0, 31 mm], corner: [4 mm, 4 mm, 19 mm, 19 mm])
    outline = outer - inner
  }
  walls = extrude(wall_plan, 41 mm)
  sketch top_plan on xy(113 mm) { outline = rect(132 mm, 194 mm, center: [0, 31 mm], \
corner: [6 mm, 6 mm, 22 mm, 22 mm]) }
  top = extrude(top_plan, 3 mm)
""")

# Cab; in the middle version the roof has eight edges and a tilted seat on each.
r = ROOF[KIND]
cy, hx, hy, c = 34, 65, 50, 26
roof = [(-hx + c, cy - hy), (hx - c, cy - hy), (hx, cy - hy + c), (hx, cy + hy - c),
        (hx - c, cy + hy), (-hx + c, cy + hy), (-hx, cy + hy - c), (-hx, cy - hy + c)]
eyes, wedges = [], ""
if KIND == "middle":
    cos, sin = math.cos(math.radians(TILT)), math.sin(math.radians(TILT))
    for i in range(8):
        a = 45 * i
        ux, uy = out(a)
        # The middle of the edge: how far out it is, and how far aside.
        mx = ux and math.copysign(hx if a % 90 == 0 else hx - c / 2, ux) * (abs(ux) > 0.1)
        my = uy and math.copysign(hy if a % 90 == 0 else hy - c / 2, uy) * (abs(uy) > 0.1)
        edge, aside = mx * ux + my * uy, mx * uy - my * ux
        zc, half = r + 1, 7
        profile = [(edge - 4, zc + half * cos), (edge + 4 + half * sin, zc + half * cos),
                   (edge + 4 - half * sin, zc - half * cos), (edge - 4, zc - half * cos)]
        frame = place((aside - 9) * uy, cy - (aside - 9) * ux, 0, (uy, -ux, 0), (ux, uy, 0))
        wedges += (f"  frame edge_{i} = {frame}\n"
                   f"  sketch wedge_{i} on edge_{i} {{ outline = polygon({pts(profile)}) }}\n"
                   f"  seat_{i} = extrude(wedge_{i}, 18 mm)\n")
        eyes.append((ux * (edge + 4) + aside * uy, cy + uy * (edge + 4) - aside * ux, zc,
                     (ux * cos, uy * cos, -sin),
                     (-uy, ux, 0)))
outer = [(-28, 114), (92, 114), (63, r + 3), (5, r + 3)]
inner = [(-18, 119), (81, 119), (54, r - 3), (14, r - 3)]
part("kabina", "Kabina", printed("#2e3135"), f"""\
  sketch frame_plan on yz(54 mm) {{
    outer = polygon({pts(outer)})
    inner = polygon({pts(inner)}, corner: 5 mm)
    outline = outer - inner
  }}
  side = extrude(frame_plan, 7 mm)
  other_side = mirror(side, across: yz)
  sketch cut_plan on yz {{ outline = rect(200 mm, 10 mm, center: [32 mm, 111 mm]) }}
  flat = cut(cut_plan)
  sketch roof_plan on xy({r} mm) {{ outline = polygon({pts(roof)}) }}
  roof = extrude(roof_plan, 5 mm)
{wedges}  button_holes = hole(roof.bottom, at: [[0, -3 mm], [32 mm, -3 mm]], d: 13 mm)
""")

# Ring of 16 line sensors: 15 places every 24 degrees, the front one doubled.
eye = "rect(3.6 mm, 2.9 mm"
places = [(5, -60), (-5, -60)] + [(60 * out(24 * k)[0], 60 * out(24 * k)[1]) for k in range(1, 15)]
part("kruh_cary", "Kruh čidel čáry", bought("16 x QRE1113GR na desce", 25, "#1b5e3a"), f"""\
  sketch plan on xy(3.7 mm) {{ outline = circle(d: 132 mm) - circle(d: 100 mm) }}
  board = extrude(plan, 1.6 mm)
  sketch eye_plan on xy(3.7 mm) {{ outline = repeat({eye}), at: {pts(places)}) }}
  sensors = extrude(eye_plan, 1.7 mm, down: true)
""")
part("motor_tt", "Motor s převodovkou", bought("Motor 3 až 6 V s převodovkou", 30, "#e8c22a"), """\
  sketch plan on yz(47 mm) { outline = rect(66 mm, 22 mm, center: [22 mm, 32.5 mm], corner: 3 mm) }
  body = extrude(plan, 19 mm)
  sketch shaft_plan on yz(66 mm) { outline = circle(d: 4 mm, center: [0, 32.5 mm]) }
  shaft = extrude(shaft_plan, 18 mm)
""")
part("clanek", "Článek 32700", bought("LiFePO4 32700, 6 Ah", 145, "#2f6fb5"), """\
  sketch plan on xy(20.2 mm) { outline = circle(d: 32 mm) }
  body = extrude(plan, 70 mm)
""")
part("deska", "Naše deska", bought("Deska s STM32H562 a dvěma budiči", 40, "#1b5e3a"), """\
  sketch plan on xy(74 mm) { outline = rect(100 mm, 80 mm, center: [0, 15 mm], corner: 3 mm) }
  board = extrude(plan, 1.6 mm)
  sketch chip_plan on board.top { outline = rect(16 mm, 16 mm, center: [0, 15 mm]) }
  chip = extrude(chip_plan, 1.4 mm)
""")
part("plechovka", "Plechovka", bought("Rajčatový protlak, 55 x 75 mm", 165, "#c8372d"), """\
  sketch plan on xy(0.2 mm) { outline = circle(d: 55 mm) }
  body = extrude(plan, 75 mm)
""")
part("laser_8x8", "Laser 8 x 8 zón", bought("VL53L8CX, modul", 3, "#5b2d86"), """\
  sketch plan on xy { outline = rect(18 mm, 13 mm, corner: 1 mm) }
  board = extrude(plan, 1.6 mm)
  sketch chip_plan on board.end { outline = rect(6.4 mm, 3 mm) }
  chip = extrude(chip_plan, 1.8 mm)
  color chip.end "#15171a"
""")

shared = ["dalkomer", "kolo", "tlacitko", "tlacitko_start", "majak", "svetlo", "modre_svetlo",
          "drzak_serva", "lozisko", "servo", "zadni_vidlice", "zadni_kolo", "osa_kola"]
for name in shared:
    shutil.copy(HERE / f"{name}.part.txt", OUT)
if KIND == "cheap":
    (OUT / "laser_8x8.part.txt").unlink()

lines, seen = [], 0


def use(name, file, x=0, y=0, z=0, zdir=(0, 0, 1), xdir=(1, 0, 0), frame="o", mirror=False):
    m = ", mirror: yz" if mirror else ""
    lines.append(f'  use {name} = part("{file}.part"{m})')
    lines.append(f"  frame m_{name} = {place(x, y, z, zdir, xdir)}")
    lines.append(f"  joint j_{name} = fixed(m_{name}, {name}.{frame}, same_way: true)")


def eye_at(name, angle, x, y, z):
    ux, uy = out(angle)
    use(name, "dalkomer", x, y, z, (ux, uy, 0), (-uy, ux, 0), "back")


for name in ("podlaha", "telo", "kapota", "kabina", "kruh_cary", "deska"):
    use(name, name)
use("motor_p", "motor_tt")
use("motor_l", "motor_tt", frame="om", mirror=True)
use("kolo_p", "kolo", 75, 0, 32.5, (1, 0, 0), (0, 1, 0), "axle")
use("kolo_l", "kolo", -75, 0, 32.5, (-1, 0, 0), (0, 1, 0), "axle", True)
for name in ("drzak_serva", "lozisko", "servo"):
    use(name, name, 0, BIG)
use("zadni_vidlice", "zadni_vidlice", 0, BASE, frame="pivot")
use("osa_kola", "osa_kola", 0, BASE, 16, (1, 0, 0), (0, 1, 0), "axle")
use("zadni_kolo_p", "zadni_kolo", 2.6, BASE, 16, (1, 0, 0), (0, 1, 0), "axle")
use("zadni_kolo_l", "zadni_kolo", -2.6, BASE, 16, (-1, 0, 0), (0, 1, 0), "axle")
# The cells stand beside the rear wheels: their weight gives the rubber its grip.
use("clanek_1", "clanek", 40.5, 100)
use("clanek_2", "clanek", -40.5, 100)
use("plechovka_1", "plechovka", 0, -98)
use("plechovka_2", "plechovka", 0, -153.5)
for i, (a, x, y) in enumerate(RING):
    eye_at(f"dole_{i}", a, x, y, LOW)
if KIND == "cheap":
    for i, (a, x, y) in enumerate([(0, 0, -66), (90, 66, 32), (180, 0, 128), (-90, -66, 32)]):
        eye_at(f"nahore_{i}", a, x, y, HIGH)
for i, (x, y, z, zdir, xdir) in enumerate(eyes):
    use(f"laser_{i}", "laser_8x8", x, y, z, zdir, xdir)
use("tlacitko", "tlacitko", 0, BIG, r - 209)
use("tlacitko_start", "tlacitko_start", 0, BIG, r - 209)
use("majak", "majak", 0, BIG - 6, r - 209)
use("svetlo_p", "svetlo", 0, BIG)
use("svetlo_l", "svetlo", 0, BIG, frame="om", mirror=True)
# The blue light: on the roof, or on the hood where the roof is full of lasers.
use("modre_svetlo", "modre_svetlo", 0, *((BIG, r - 209) if KIND == "cheap" else (15, -87)))
title = {"cheap": "VZV levný", "middle": "VZV prostřední"}[KIND]
text = f'partdown 3\nassembly "{title}" {{\n' + "\n".join(lines) + "\n}\n"
(OUT / "main.asm.txt").write_text(text)
