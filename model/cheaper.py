#!/usr/bin/env python3
"""Writes the model of the cheap or the middle version: cheaper.py cheap|middle FOLDER

Both are the expensive one without its computer and cameras; only their eyes and the wireless
module are added here.
Millimetres; x across, y to the back, z up, the front axle at y = 17.
"""
import math
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).parent
EXPENSIVE_ONLY = ("pocitac", "kamera", "kamera_csi", "nosic_kamer", "luzko_kamery")
if len(sys.argv) != 3 or sys.argv[1] not in ("cheap", "middle"):
    sys.exit(__doc__)
KIND, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

LOW, LOW_UP = 45, 5                  # low rangefinders: height, tilt up in degrees
HIGH, HIGH_UP = 88, 12               # high ones
CORNER, CX, CY = 18, 54, 133         # the rear corner of the body: radius, centre
OUTWARD = 21.6                       # modules on that corner: distance from its centre
ASIDE = {120: 13, 150: 7}            # and aside, so that the robot stays under 300 mm
ROOF, HAT, LASER_DOWN = 214, 36, 32.5   # top of the cab, height of the hat, lasers look down by


def out(angle):
    """Direction in the plan, counted from straight ahead to the right."""
    a = math.radians(angle)
    return math.sin(a), -math.cos(a)


def pts(points):
    return "[" + ", ".join(f"[{x:.3f} mm, {y:.3f} mm]" for x, y in points) + "]"


def vec(*v):
    return "[" + ", ".join(f"{c:.8f}" for c in v) + "]"


def place(x, y, z, zdir, xdir):
    return f"place(origin: [{x:.3f} mm, {y:.3f} mm, {z:.3f} mm], z: {vec(*zdir)}, x: {vec(*xdir)})"


def part(name, title, head, body):
    (OUT / f"{name}.part.txt").write_text(
        f'partdown 3\npart "{title}" {{\n{head}{body}'
        "  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n"
        "  // Pro zrcadlenou kopii.\n"
        "  frame om = place(origin: [0, 0, 0], z: [0, 0, 1], x: [-1, 0, 0])\n}\n")


PRINTED = '  material "PETG"\n  made by print(walls: 3, infill: 25)\n  color "#2e3135"\n'
lines = []


def use(name, file, where=None, frame="o", mirror=False):
    lines.append(f'  use {name} = part("{file}.part"{", mirror: yz" if mirror else ""})')
    if where:
        lines.append(f"  frame m_{name} = {where}")
    seat = f"m_{name}" if where else "podvozek.o"
    lines.append(f"  joint j_{name} = fixed({seat}, {name}.{frame}, same_way: true)")


def ranger(name, angle, x, y, z, up, lying=False):
    """A rangefinder with the middle of its back at x, y, z."""
    ux, uy = out(angle)
    c, s = math.cos(math.radians(up)), math.sin(math.radians(up))
    side = (-ux * s, -uy * s, c) if lying else (-uy, ux, 0)
    use(name, "dalkomer", place(x, y, z, (ux * c, uy * c, s), side), "back")


for f in HERE.glob("*.part.txt"):
    if f.name[:-9] not in EXPENSIVE_ONLY:
        shutil.copy(f, OUT)

# Without the ROCK the Wi-Fi is a module plugged into our board.
part("modul_wifi", "Bezdrátový modul", """\
  material "ABS"
  mass 3 g
  bought
  designation "Seeed XIAO ESP32C3"
  color "#15171a"
  // Obrys 21 x 17,8 mm a řady 15,24 mm od sebe jsou z podkladů Seeedu.
  // rough: výšky a hmotnost jsou odhad.
""", """\
  sketch pin_plan on xy(64.1 mm) {
    a = rect(2.5 mm, 17.8 mm, center: [-3.1 mm, 25 mm])
    b = rect(2.5 mm, 17.8 mm, center: [12.1 mm, 25 mm])
    outline = a + b
  }
  pins = extrude(pin_plan, 2.5 mm)
  sketch plan on xy(66.6 mm) {
    outline = rect(17.8 mm, 21 mm, center: [4.5 mm, 25 mm], corner: 2 mm)
  }
  board = extrude(plan, 1 mm)
  sketch can_plan on board.end { outline = rect(12 mm, 11 mm, center: [4.5 mm, 22 mm]) }
  can = extrude(can_plan, 1.5 mm)
  sketch usb_plan on board.end { outline = rect(9 mm, 7.3 mm, center: [4.5 mm, 33 mm]) }
  usb = extrude(usb_plan, 3.2 mm)
  color can.end "#c9ccd0"
  color usb.end "#c9ccd0"
""")
use("modul_wifi", "modul_wifi")

if KIND == "cheap":
    # A bumper in front of each wheel carries two rangefinders.
    part("naraznik", "Nárazník s dálkoměry", PRINTED, f"""\
  // Kouká šikmo dopředu, kolo ani vidlice nepřekáží.
  sketch plan on xy({LOW - 13} mm) {{ outline = polygon({pts([
      (61, -3), (61, -22), (64.8, -30.4), (75.2, -24.4), (89, -33.4), (95.5, -22.14), (95.5, -22),
      (69, -22), (69, -3)])}) }}
  body = extrude(plan, 26 mm)
""")
    seats = ""
    for i, a in enumerate((120, 150)):
        ux, uy = out(a)
        tx, ty = uy, -ux
        x = CX + (OUTWARD - 1.2) * ux + ASIDE[a] * tx
        y = CY + (OUTWARD - 1.2) * uy + ASIDE[a] * ty
        p = [(x + s * 5.4 * tx - d * ux, y + s * 5.4 * ty - d * uy)
             for s, d in ((1, 0), (-1, 0), (-1, 12), (1, 12))]
        seats += (f"  sketch seat_{i}_plan on xy({LOW - 13} mm) {{ outline = polygon({pts(p)})"
                  f" - circle(d: {2 * CORNER + 0.02} mm, center: [{CX} mm, {CY} mm])"
                  f" - rect(40.02 mm, 40 mm, center: [{CX + CORNER - 20} mm, {CY - 20} mm]) }}\n"
                  f"  seat_{i} = extrude(seat_{i}_plan, 26 mm)\n")
    seats += (f"  sketch web_plan on xy({LOW - 13} mm) {{ outline = (circle(d: 41 mm, center: "
              f"[{CX} mm, {CY} mm]) - circle(d: {2 * CORNER + 0.02} mm, "
              f"center: [{CX} mm, {CY} mm]))"
              f" & rect(12 mm, 20 mm, center: [{CX + CORNER + 2} mm, {CY + 10} mm]) }}\n"
              "  web = extrude(web_plan, 26 mm)\n")
    part("roh_dalkomeru", "Roh s dálkoměry", PRINTED, seats)
    for side, m in (("p", 1), ("l", -1)):
        use(f"naraznik_{side}", "naraznik", frame="o" if m > 0 else "om", mirror=m < 0)
        use(f"roh_{side}", "roh_dalkomeru", frame="o" if m > 0 else "om", mirror=m < 0)
        for a, x, y in ((30, 70 + 0.6, -27.4 - 1.04), (60, 92.25 + 1.04, -27.77 - 0.6)):
            ranger(f"dole_{a}_{side}", m * a, m * x, y, LOW, LOW_UP)
        for a in (120, 150):
            ux, uy = out(a)
            ranger(f"dole_{a}_{side}", m * a, m * (CX + OUTWARD * ux + ASIDE[a] * uy),
                   CY + OUTWARD * uy - ASIDE[a] * ux, LOW, LOW_UP)
        ranger(f"nahore_bok_{side}", m * 90, m * 73.2, 75, HIGH, HIGH_UP, True)
    ranger("nahore_vpredu", 0, -66.4, -2.9, HIGH, HIGH_UP)
    ranger("nahore_vzadu", 180, 0, 148.2, HIGH, HIGH_UP, True)
else:
    # A hat on the roof with eight edges, a tilted seat for a laser on each.
    cy, hx, hy, c = 51, 65, 50, 26
    edge8 = [(-hx + c, cy - hy), (hx - c, cy - hy), (hx, cy - hy + c), (hx, cy + hy - c),
             (hx - c, cy + hy), (-hx + c, cy + hy), (-hx, cy + hy - c), (-hx, cy - hy + c)]
    inner = [(x * 0.96, cy + (y - cy) * 0.95) for x, y in edge8]
    top, zc, half = ROOF + HAT, ROOF + HAT - 4, 7
    cos, sin = math.cos(math.radians(LASER_DOWN)), math.sin(math.radians(LASER_DOWN))
    wedges, eyes = "", []
    for i in range(8):
        ux, uy = out(45 * i)
        # The middle of the edge: how far out it is, and how far aside.
        mx = math.copysign(hx if i % 4 == 2 else hx - c / 2, ux) if abs(ux) > 0.1 else 0
        my = math.copysign(hy if i % 4 == 0 else hy - c / 2, uy) if abs(uy) > 0.1 else 0
        far, aside = mx * ux + my * uy, mx * uy - my * ux
        profile = [(far - 2, zc + half * cos), (far + 4 + half * sin, zc + half * cos),
                   (far + 4 - half * sin, zc - half * cos), (far - 2, zc - half * cos)]
        frame = place((aside - 9) * uy, cy - (aside - 9) * ux, 0, (uy, -ux, 0), (ux, uy, 0))
        wedges += (f"  frame edge_{i} = {frame}\n"
                   f"  sketch wedge_{i} on edge_{i} {{ outline = polygon({pts(profile)}) }}\n"
                   f"  seat_{i} = extrude(wedge_{i}, 18 mm)\n")
        eyes.append(place(ux * (far + 4) + aside * uy, cy + uy * (far + 4) - aside * ux, zc,
                          (ux * cos, uy * cos, -sin), (-uy, ux, 0)))
    part("cepice", "Čepice s lasery", PRINTED, f"""\
  sketch wall_plan on xy({ROOF} mm) {{
    outer = polygon({pts(edge8)})
    inner = polygon({pts(inner)})
    outline = outer - inner
  }}
  wall = extrude(wall_plan, {HAT - 5} mm)
  sketch top_plan on xy({top - 5} mm) {{ outline = polygon({pts(edge8)}) }}
  top = extrude(top_plan, 5 mm)
{wedges}  button_holes = hole(top.top, at: [[0, 20 mm], [32 mm, 20 mm]], d: 13 mm)
""")
    part("laser_8x8", "Laser 8 x 8 zón", """\
  material "ABS"
  mass 3 g
  bought
  designation "VL53L8CX, modul"
  color "#5b2d86"
  // rough: rozměry a hmotnost jsou odhad.
""", """\
  sketch plan on xy { outline = rect(18 mm, 13 mm, corner: 1 mm) }
  board = extrude(plan, 1.6 mm)
  sketch chip_plan on board.end { outline = rect(6.4 mm, 3 mm) }
  chip = extrude(chip_plan, 1.8 mm)
  color chip.end "#15171a"
""")
    use("cepice", "cepice")
    for i, where in enumerate(eyes):
        use(f"laser_{i}", "laser_8x8", where)

text = (HERE / "main.asm.txt").read_text()
before, rest = text.split("  // -- jen drahá verze", 1)
after = rest.split("  // -- konec drahé verze --\n", 1)[1]
title = {"cheap": "VZV levný", "middle": "VZV prostřední"}[KIND]
text = before.replace('assembly "VZV"', f'assembly "{title}"') + "\n".join(lines) + "\n" + after
if KIND == "middle":                 # the buttons and the beacon sit on the hat
    for name in ("tlacitko", "tlacitko_start", "majak"):
        old = f"{name}.o, same_way: true"
        assert text.count(old) == 1, name
        text = text.replace(old, f"{old}, offset_a: {place(0, 0, HAT, (0, 0, 1), (1, 0, 0))}")
(OUT / "main.asm.txt").write_text(text)
