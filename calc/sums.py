"""VZV: the sums behind the pages. Masses and middles come from the model's build.

A part's middle is the middle of its outline; printed parts count as solid. Rough on purpose.
"""
import math

# name, grams, y and z of the middle in mm (y grows to the rear, the front axle is at y = 17)
FIXED = """
podvozek 176.6 74 66
karoserie 91.8 65 43
kapota 117.5 75 95
kabina 117.5 57 172
stozar 114.9 -12 96
pricka 20.4 26 46
baterie 360 76 46
zavazi 312.5 126 45
zavazi_l 312.5 126 45
pocitac 140 90 94
zdvih_motor 14 -12 196
sroub 66.8 -12 94
tlacitko 4 20 208
tlacitko_start 4 20 208
drzak_serva 22.9 124 37
lozisko 12 124 42
servo 14 119 61
zadni_vidlice 3.1 124 29
osa_kola 1.3 124 16
zadni_kolo_p 7 124 16
zadni_kolo_l 7 124 16
majak 8 87 225
svetlo_p 4 15 79
svetlo_l 4 15 79
modre_svetlo 5 108 208
motor_p 100 17 32
motor_l 100 17 32
tyc_p 39.8 -12 98
tyc_l 39.8 -12 98
kolo_p 38 17 32
kolo_l 38 17 32
dalkomer_dole 2 -2 40
dalkomer_nahore 2 -2 100
dalkomer_p 2 81 48
dalkomer_l 2 81 48
cary_vpredu 10 9 11
cary_vzadu 10 98 11
ridici_deska 35 20 54
dalkomer_vzadu 2 150 40
cary_vpravo 10 75 11
cary_vlevo 10 75 11
kamera_vzadu_vpravo 10 91 233
kamera_vzadu_vlevo 10 91 233
"""
LIFTED = """
sane 247.7 -74 111
matice 12.2 -12 96
lista_p 32 -95 50
lista_l 32 -95 50
spinac 2 -29 35
kamera_zdvih_p 25 -50 206
kamera_zdvih_l 25 -50 206
"""
AXLE, WHEELBASE, HALF_TRACK = 17, 107, 88
CAN, CAN_H = 165, 75                       # grams, mm: the rules
CANS_Y = (AXLE - 75.5, AXLE - 130.5)       # the two places in the fork
G = 9.81


def rows(text):
    return [(float(m), float(y), float(z)) for _, m, y, z in
            (line.split() for line in text.split("\n") if line)]


def balance(cans, lift):
    """Braking that tips the robot, in g, and the rear wheel's share of the weight."""
    parts = rows(FIXED) + [(m, y, z + lift) for m, y, z in rows(LIFTED)]
    parts += [(CAN, y, CAN_H / 2 + lift) for y in CANS_Y[:cans]]
    m = sum(p[0] for p in parts)
    y = sum(p[0] * p[1] for p in parts) / m
    z = sum(p[0] * p[2] for p in parts) / m
    return m, (y - AXLE) / z, (y - AXLE) / WHEELBASE


v = math.pi * 0.065 * 130 / 60
print(f"top speed, 65 mm wheels at 130 rpm: {v:.2f} m/s")
print(f"stop from it at 0.2 g: {v * v / 2 / (0.2 * G) * 100:.1f} cm")
print(f"a 15 mm line under a sensor: {15 / v:.0f} ms, {15 / v * 10:.0f} samples at 10 kHz")
print(f"lift 65 mm, 2 mm a turn at 600 rpm: {65 / (2 * 600 / 60):.2f} s; 10 mm: {10 / 20:.2f} s")
print(f"battery: {4 * 3.2 * 3.3:.0f} Wh, {4 * 3.2 * 3.3 / 25:.1f} h at 25 W")
print(f"tightest turn that keeps both front wheels going forward: double wheel at"
      f" {math.degrees(math.atan(WHEELBASE / HALF_TRACK)):.0f} degrees")
print()
print("| cans | lift, mm | mass, kg | tips when braking at | weight on the double wheel |")
print("|---|---|---|---|---|")
for cans, lift in ((0, 0), (1, 10), (2, 10), (1, 65), (2, 65)):
    m, a, share = balance(cans, lift)
    print(f"| {cans} | {lift} | {m / 1000:.2f} | {a:.2f} g | {share * 100:.0f} % |")
