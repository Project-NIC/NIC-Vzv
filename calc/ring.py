"""VZV, the cheap version: does the ring of line sensors always see the line under the robot?

The ring is centred on a line or on a crossing and turned through all angles. A sensor sees the line
when it is less than half the line's width from its middle.
"""
import math

RADIUS, LINE, PAIR = 60, 15, 10             # mm; PAIR is the distance of the two front sensors


def worst(places, arms):
    miss = 0
    for k in range(3600):
        turn = k / 10
        miss = max(miss, min(abs((turn + 360 / arms * j - p + 180) % 360 - 180)
                             for j in range(arms) for p in places))
    return RADIUS * math.radians(miss)


half = math.degrees(PAIR / 2 / RADIUS)
layouts = {
    "16 evenly": [i * 22.5 for i in range(16)],
    "15 evenly": [i * 24 for i in range(15)],
    "15 evenly, the front one doubled": [-half, half] + [i * 24 for i in range(1, 15)],
}
print("| sensors | worst miss on a line, mm | on a crossing, mm | always seen |")
print("|---|---|---|---|")
for name, places in layouts.items():
    line, cross = worst(places, 2), worst(places, 4)
    seen = "yes" if max(line, cross) < LINE / 2 else "no"
    print(f"| {name} | {line:.1f} | {cross:.1f} | {seen} |")
