"""NIC-VZV, the cheapest version: the sums behind its page. Rough on purpose, nothing is measured.

Frictions are estimates; the motors' figures are Adafruit's for its TT motor 3777 at 6 V.
"""
import math

G, CAN, R, CELL = 9.81, 0.165, 27.5, 200      # kg, mm: the rules
FLOOR, ROLL, GRIP = 0.3, 0.04, 0.6            # can on the floor, robot rolling, tyre on the floor
RPM, PULL, IDLE, BLOCKED = 250, 0.8 * G / 100, 0.16, 1.5     # rpm, Nm, A
WHEEL, BALL = 0.068, 102                      # m; mm behind the axle
AH, REST = 2.45, 0.25                         # the cells; A for the boards and sensors, an estimate
VOLTS, DROP = 7.2, 2.55                       # DROP: ST DS0218 Rev 5, table 4, typical

# name, grams, y and z of the middle of its outline in mm (y grows to the rear, the axle is at 0)
PARTS = """
vana 113 37 26
kapsa 51 -76 32
kryt 110 37 82
kulicka 5 102 8
baterie 207 34 53
nano 7 35 20
budic 2 -8 20
tlacitko_stop 15 -6 114
tlacitko_start 4 -6 114
motorky 60 24 34
kola 92 0 34
ultrazvuk 9 -43 99
cary_vpredu 12 -24 8
cary_u_kol 6 12 8
"""
rows = [[float(x) for x in line.split()[1:]] for line in PARTS.split("\n") if line]
mass = sum(m for m, _, _ in rows)
y, z = (sum(row[0] * row[i] for row in rows) / mass for i in (1, 2))
on_wheels = 1 - y / BALL
grip = GRIP * on_wheels * mass / 1000 * G
print(f"the robot weighs {mass / 1000:.2f} kg, {on_wheels * 100:.0f} % of it on the driven wheels;"
      f" they hold {grip:.1f} N")
print(f"empty it tips forward when braking at {y / z:.2f} g")
print()
print("| cans pushed | force, N | part of the motors' pull | speed at 6 V, m/s |")
print("|---|---|---|---|")
for cans in (0, 1, 2, 3, 5):
    force = cans * CAN * G * FLOOR + mass / 1000 * G * ROLL
    part = force * WHEEL / 2 / 2 / PULL
    print(f"| {cans} | {force:.1f} | {part * 100:.0f} % |"
          f" {RPM * (1 - part) / 60 * math.pi * WHEEL:.2f} |")
    if cans == 3:
        amps = 2 * (IDLE + part * (BLOCKED - IDLE)) * 6 / VOLTS + REST
        volts = VOLTS - DROP                  # the motors behind the older driver
        old = RPM * (volts / 6 - part) / 60 * math.pi * WHEEL
print()
print(f"three cans with an L298N, which takes {DROP} V at 1 A: {old:.2f} m/s")
print(f"battery: {amps:.1f} A while it pushes three cans, {AH / amps:.1f} h on one charge")
print()


def force_over(h, s):
    """Push in N at the height h that lifts a can's front over a sharp step.

    s is the step's height as a part of the rounding of the can's rim, 1 mm here. None: the push
    presses the front down instead.
    """
    a, w = math.acos(1 - s), CAN * G
    up, along = math.cos(a) - FLOOR * math.sin(a), math.sin(a) + FLOOR * math.cos(a)
    lever = (2 * R - 1 + math.sin(a)) * up + s * along - h * along + h * FLOOR * up
    if lever <= 0:
        return None
    n = (w * R + h * FLOOR * w) / lever
    return n * along + FLOOR * (w - n * up) if n * up <= w else None


print("| push at, mm above the floor | highest step, in roundings of the rim | tips a stuck can |")
print("|---|---|---|")
for h in (3, 7, 15, 25, 37.5, 72):
    steps = 0
    while steps < 999:
        f = force_over(h, (steps + 1) / 1000)
        if f is None or f > grip:
            break
        steps += 1
    print(f"| {h:g} | {steps / 1000:.2f} | {CAN * G * R / h:.1f} N |")
print()

# The pocket seen from above: x to the right, f ahead of the axle. The floor drags the cans along,
# the rod, the arms and the other cans hold them; friction between cans is left out.
ROD, HALF, TIP, ARM, TRACK = 50, 90, 108.5, 8, 77


def dragged(cans, moves):
    """The cans after moves (mm/s ahead, turning left in rad/s, seconds)."""
    dt = 0.005
    for ahead, w, t in moves:
        for _ in range(round(t / dt)):
            cans = [[x + w * f * dt, f - (ahead + w * x) * dt] for x, f in cans]
            for _ in range(20):
                for i, a in enumerate(cans):
                    for b in cans[:i]:
                        d = math.dist(a, b)
                        if d < 2 * R:
                            k = (R / d - 0.5) if d else 0
                            dx, df = (a[0] - b[0]) * k, (a[1] - b[1]) * k
                            a[0], a[1], b[0], b[1] = a[0] + dx, a[1] + df, b[0] - dx, b[1] - df
                    side = math.copysign(1, a[0])
                    x, f = abs(a[0]), a[1]
                    if f <= TIP and HALF - R < x < HALF + ARM + R:
                        a[0] = side * (HALF - R if x < HALF + ARM / 2 else HALF + ARM + R)
                    elif f > TIP:
                        dx, df = x - HALF - ARM / 2, f - TIP
                        d = math.hypot(dx, df)
                        if d < R + ARM / 2:
                            k = (R + ARM / 2) / d
                            a[0], a[1] = side * (HALF + ARM / 2 + dx * k), TIP + df * k
                    if a[1] < ROD + R and abs(a[0]) < HALF:
                        a[1] = ROD + R
    return cans


V = 400
places = {1: (0,), 2: (-28, 28), 3: (-57, 0, 57)}
arc = [(V / 2, V / 2 / TRACK, math.pi * TRACK / V)]
spot = [(0, V / TRACK, math.pi / 2 * TRACK / V)]
print("| cans at the rod | left after two turns around the inner wheel | after two on the spot |")
print("|---|---|---|")
for n, xs in places.items():
    left = []
    for turn, gap in ((arc, CELL - 2 * TRACK), (spot, CELL)):
        end = dragged([[x + 0.5, ROD + R] for x in xs],
                      turn + [(V, 0, gap / V)] + turn + [(V, 0, 0.75)])
        left.append(sum(abs(x) < HALF and f < 2 * R + ROD + R for x, f in end))
    print(f"| {n} | {left[0]} | {left[1]} |")
print()
print(f"on the spot its corner reaches {math.hypot(98, 110):.0f} mm from the axle's middle,"
      f" the next can stands at {CELL - R:.1f} mm")
print(f"a can touches the home line when its middle is within {R + 7.5:.0f} mm of the line's")
