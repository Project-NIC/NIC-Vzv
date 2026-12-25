"""VZV: the sums behind the pages. Masses and middles come from the model's build.

A part's middle is the middle of its outline; printed parts count as solid. Rough on purpose.
"""
import math

# name, grams, y and z of the middle in mm (y grows to the rear, the front axle is at y = 17)
FIXED = """
podvozek 175.9 74 66
karoserie 91.5 65 43
kapota 117.5 75 95
kabina 109.1 57 166
stozar 114.9 -12 96
pricka 17.8 26 46
baterie 290 70 36
zavazi 312.5 126 45
zavazi_l 312.5 126 45
zdvih_motor 14 -12 196
sroub 66.8 -12 94
drzak_serva 22.9 124 37
lozisko 12 124 42
servo 14 119 61
zadni_vidlice 3.1 124 29
osa_kola 1.3 124 16
zadni_kolo_p 7 124 16
zadni_kolo_l 7 124 16
svetlo_p 4 15 80
svetlo_l 4 15 80
modre_svetlo 5 108 208
motor_p 92 17 32
motor_l 92 17 32
tyc_p 39.8 -12 98
tyc_l 39.8 -12 98
kolo_p 38 17 32
kolo_l 38 17 32
dalkomer_dole 2 -2 40
dalkomer_p 2 81 48
dalkomer_l 2 81 48
cary_vpredu 10 9 9
cary_vzadu 10 98 9
ridici_deska 45 26 55
dalkomer_vzadu 2 149 40
cary_vpravo 10 75 9
cary_vlevo 10 75 9
konektor 5 115 40
"""
LIFTED = """
sane 193.9 -74 54
matice 12.2 -12 96
lista_p 32 -95 50
lista_l 32 -95 50
spinac 2 -29 35
"""
# What a version adds; the last group of the big one goes up with the lift.
BIG = """
tlacitko 4 20 208
tlacitko_start 4 20 208
majak 8 87 225
pocitac 140 90 94
kamera_vzadu_vpravo 10 91 233
kamera_vzadu_vlevo 10 91 233
dalkomer_nahore 2 -4 88
luzko_kamery_p 4.2 85 220
luzko_kamery_l 4.2 85 220
"""
BIG_LIFTED = """
kamera_zdvih_p 25 -50 206
kamera_zdvih_l 25 -50 206
nosic_kamer 53.8 -36 150
"""
CHEAP = """
tlacitko 4 20 208
tlacitko_start 4 20 208
majak 8 87 225
naraznik_p 11.8 -18 45
roh_p 4.6 136 45
dole_30_p 2 -29 45
dole_60_p 2 -29 45
dole_120_p 2 133 45
dole_150_p 2 149 45
nahore_bok_p 2 75 88
naraznik_l 11.8 -18 45
roh_l 4.6 136 45
dole_30_l 2 -29 45
dole_60_l 2 -29 45
dole_120_l 2 133 45
dole_150_l 2 149 45
nahore_bok_l 2 75 88
nahore_vpredu 2 -4 88
"""
MIDDLE = """
tlacitko 4 20 244
tlacitko_start 4 20 244
majak 8 87 261
cepice 122 51 233
laser_0 3 -4 246
laser_1 3 11 246
laser_2 3 51 246
laser_3 3 91 246
laser_4 3 106 246
laser_5 3 91 246
laser_6 3 51 246
laser_7 3 11 246
"""
AXLE, WHEELBASE, HALF_TRACK = 17, 107, 88
CAN, CAN_H = 165, 75                       # grams, mm: the rules
CANS_Y = (AXLE - 75.5, AXLE - 130.5)       # the two places in the fork
G = 9.81


def rows(text):
    return [(float(m), float(y), float(z)) for _, m, y, z in
            (line.split() for line in text.split("\n") if line)]


def balance(cans, lift, extra, extra_lifted=""):
    """Mass, braking that tips the robot forward in g, the rear wheel's share of the weight."""
    parts = rows(FIXED) + rows(extra)
    parts += [(m, y, z + lift) for m, y, z in rows(LIFTED) + rows(extra_lifted)]
    parts += [(CAN, y, CAN_H / 2 + lift) for y in CANS_Y[:cans]]
    m = sum(p[0] for p in parts)
    y = sum(p[0] * p[1] for p in parts) / m
    z = sum(p[0] * p[2] for p in parts) / m
    return m, (y - AXLE) / z, (y - AXLE) / WHEELBASE


RPM, WHEEL = 170, 0.065                    # the motors without load at 6 V: the shop's figure
V, EMPTY, WH = 0.44, 5.0, 2 * 3.2 * 6      # m/s; volts of the two cells when nearly empty; energy
none = math.pi * WHEEL * RPM / 60
print(f"without load at {RPM} rpm: {none:.2f} m/s; the program holds {V} m/s,"
      f" {V / none * 100:.0f} %")
print(f"stop from it at 0.2 g: {V * V / 2 / (0.2 * G) * 100:.1f} cm")
print(f"a 15 mm line under a sensor: {15 / V:.0f} ms, {15 / V * 10:.0f} samples at 10 kHz")
print(f"lift 65 mm, 2 mm a turn at 600 rpm: {65 / (2 * 600 / 60):.2f} s; 10 mm: {10 / 20:.2f} s")
heavy = balance(2, 10, BIG, BIG_LIFTED)[0] / 1000
for a in (0.05, 0.1):
    print(f"torque of one drive motor at {a} g, {heavy:.1f} kg, rolling taken as 4 %:"
          f" {heavy * G * (a + 0.04) / 2 * WHEEL / 2:.3f} Nm")
print("tightest turn that keeps both front wheels going forward: double wheel at"
      f" {math.degrees(math.atan(WHEELBASE / HALF_TRACK)):.0f} degrees")
print()
print("| two cells nearly empty, 5.0 V, everything at its most | A from the battery |")
print("|---|---|")
rock = 36 / 0.9 / EMPTY
loads = (("ROCK 5T, 36 W through a converter of 90 %", rock),
         ("three motors at the drivers' limit of 1.5 A", 4.5),
         ("servo, 2 A at 5 V, 90 %", 2 * 5 / 0.9 / EMPTY),
         ("lights and beacon, 0.5 A at 5 V, 90 %", 0.5 * 5 / 0.9 / EMPTY),
         ("the board and its sensors, 1 A at 3.3 V, 90 %", 3.3 / 0.9 / EMPTY))
for what, amps in loads:
    print(f"| {what} | {amps:.1f} |")
total = sum(a for _, a in loads)
print(f"| **together** | **{total:.1f}** |")
print(f"| without the ROCK | {total - rock:.1f} |")
print()
ripple = EMPTY * (1 - EMPTY / 12) / (2.2e-6 * 500e3)
print("converter for the ROCK, 12 V, 2.2 uH, 500 kHz: peak"
      f" {rock + ripple / 2:.1f} A in its switch")
print(f"battery: {WH:.0f} Wh, {WH / 25:.1f} h at 25 W, {WH / 8:.1f} h at 8 W")
print()
print("| version | cans | lift, mm | mass, kg | tips when braking at |"
      " weight on the double wheel |")
print("|---|---|---|---|---|---|")
for name, extra, up in (("big", BIG, BIG_LIFTED), ("middle", MIDDLE, ""), ("cheap", CHEAP, "")):
    for cans, lift in ((0, 0), (2, 10), (2, 65)):
        m, a, share = balance(cans, lift, extra, up)
        print(f"| {name} | {cans} | {lift} | {m / 1000:.2f} | {a:.2f} g | {share * 100:.0f} % |")
