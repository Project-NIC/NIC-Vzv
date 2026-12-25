"""NIC-VZV: the sums behind the pages. Masses and middles come from the model's build.

A part's middle is the middle of its outline; printed parts weigh as printed, not as solid ones.
Wires are not counted. Rough on purpose.
"""
import math

# name, grams, y and z of the middle in mm (y grows to the rear, the front axle is at y = 17)
FIXED = """
podvozek 136 74 66
karoserie 84.2 65 43
kapota 111 77 95
kabina 66.2 57 166
stozar 72.3 -12 96
pricka 14.4 26 46
zdvih_motor 14 -12 196
sroub 66.8 -12 94
clanek_p 330 125 63
clanek_l 330 125 63
drzak_serva 18.3 124 37
lozisko 12 124 42
servo 14 119 61
zadni_vidlice 2.86 124 29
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
konektor 5 94 34
antena 1 99 163
"""
LIFTED = """
sane 102 -74 54
matice 12.2 -12 96
lista_p 23.6 -95 50
lista_l 23.6 -95 50
spinac 2 -29 35
"""
# What a version adds; the last group of the expensive one goes up with the lift.
EXPENSIVE = """
tlacitko 4 20 208
tlacitko_start 4 20 208
majak 8 87 225
pocitac 140 70 80
kamera_vzadu_vpravo 10 91 233
kamera_vzadu_vlevo 10 91 233
dalkomer_nahore 2 -4 88
luzko_kamery_p 2.48 85 220
luzko_kamery_l 2.48 85 220
"""
EXPENSIVE_LIFTED = """
kamera_zdvih_p 25 -50 206
kamera_zdvih_l 25 -50 206
nosic_kamer 30.3 -36 150
"""
CHEAP = """
modul_wifi 3 26 67
tlacitko 4 20 208
tlacitko_start 4 20 208
majak 8 87 225
naraznik_p 7.29 -18 45
roh_p 3.41 136 45
dole_30_p 2 -29 45
dole_60_p 2 -29 45
dole_120_p 2 133 45
dole_150_p 2 149 45
nahore_bok_p 2 75 88
naraznik_l 7.29 -18 45
roh_l 3.41 136 45
dole_30_l 2 -29 45
dole_60_l 2 -29 45
dole_120_l 2 133 45
dole_150_l 2 149 45
nahore_bok_l 2 75 88
nahore_vpredu 2 -4 88
nahore_vzadu 2 149 88
"""
MIDDLE = """
modul_wifi 3 26 67
tlacitko 4 20 244
tlacitko_start 4 20 244
majak 8 87 261
cepice 83.4 51 233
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
V, EMPTY, WH = 0.44, 2 * 2.8, 2 * 3.2 * 15 # m/s; volts at which the cells are switched off; energy
CELL_AMPS = 15                             # what a cell gives for good: the shop's figure
none = math.pi * WHEEL * RPM / 60
print(f"without load at {RPM} rpm: {none:.2f} m/s; the program holds {V} m/s,"
      f" {V / none * 100:.0f} %")
print(f"stop from it at 0.2 g: {V * V / 2 / (0.2 * G) * 100:.1f} cm")
print(f"a 15 mm line under a sensor: {15 / V:.0f} ms, {15 / V * 10:.0f} samples at 10 kHz")
print(f"lift 65 mm, 2 mm a turn at 600 rpm: {65 / (2 * 600 / 60):.2f} s; 10 mm: {10 / 20:.2f} s")
heavy = balance(2, 10, EXPENSIVE, EXPENSIVE_LIFTED)[0] / 1000
for a in (0.05, 0.1):
    print(f"torque of one drive motor at {a} g, {heavy:.1f} kg, rolling taken as 4 %:"
          f" {heavy * G * (a + 0.04) / 2 * WHEEL / 2:.3f} Nm")
print("tightest turn that keeps both front wheels going forward: double wheel at"
      f" {math.degrees(math.atan(WHEELBASE / HALF_TRACK)):.0f} degrees")
print()
# A at 3.3 V at the most: the STM32 at 250 MHz (ST DS14258, table 28), the lights of the 16 line
# sensors (circuit.py), the gyroscope and small things; a VL53L0X (ST DocID029104, table 9), a
# VL53L8CX with its 1.8 V (ST DS14161, table 14)
CHIP, FLIGHT, LASER = 0.118 + 0.20 + 0.01, 0.040, 0.150
sensors = (CHIP + 5 * FLIGHT, CHIP + 4 * FLIGHT + 8 * LASER, CHIP + 16 * FLIGHT)
rock = 36 / 0.9 / EMPTY
radio = 0.335 * 5 / 0.9 / EMPTY
print(f"| two cells nearly empty, {EMPTY} V, everything at its most: A from the battery |"
      " expensive | middle | cheap |")
print("|---|---|---|---|")
loads = (("ROCK 5T, 36 W through a converter of 90 %", (rock, 0, 0)),
         ("three motors at the drivers' limit of 1.5 A", (4.5,) * 3),
         ("servo, 2 A at 5 V, 90 %", (2 * 5 / 0.9 / EMPTY,) * 3),
         ("lights and beacon, 0.5 A at 5 V, 90 %", (0.5 * 5 / 0.9 / EMPTY,) * 3),
         ("the wireless module, 0.335 A at 5 V, 90 %", (0, radio, radio)),
         ("the STM32 and the sensors, " + ", ".join(f"{a:.2f}" for a in sensors)
          + " A at 3.3 V, 90 %", [a * 3.3 / 0.9 / EMPTY for a in sensors]))
for what, amps in loads:
    print(f"| {what} | " + " | ".join(f"{a:.1f}" if a else "–" for a in amps) + " |")
total = [sum(a[i] for _, a in loads) for i in range(3)]
print("| **together** | " + " | ".join(f"**{a:.1f}**" for a in total) + " |")
print("| the cells give for good |" + f" {CELL_AMPS:.1f} |" * 3)
print()
ripple = EMPTY * (1 - EMPTY / 12) / (2.2e-6 * 500e3)
print("converter for the ROCK, 12 V, 2.2 uH, 500 kHz: peak"
      f" {rock + ripple / 2:.1f} A in its switch")
print(f"battery: {WH:.0f} Wh, {WH / 25:.1f} h at 25 W, {WH / 8:.1f} h at 8 W")
print()
print("| version | cans | lift, mm | mass, kg | tips when braking at |"
      " weight on the double wheel |")
print("|---|---|---|---|---|---|")
for name, extra, up in (("expensive", EXPENSIVE, EXPENSIVE_LIFTED), ("middle", MIDDLE, ""),
                        ("cheap", CHEAP, "")):
    for cans, lift in ((0, 0), (1, 10), (2, 10), (2, 65)):
        m, a, share = balance(cans, lift, extra, up)
        print(f"| {name} | {cans} | {lift} | {m / 1000:.2f} | {a:.2f} g | {share * 100:.0f} % |")
