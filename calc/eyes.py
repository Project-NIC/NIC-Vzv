"""NIC-VZV: what the ring of eight VL53L8CX and the single rangefinders see.

Each one has 8 x 8 zones over 45 x 45 degrees. They look down from the roof.
"""
import math

HEIGHT, TOP, FOV, ZONES, CAN = 246, 10, 45, 8, (55, 75)     # mm, degrees, count, the can's size
LINE = 15                                                  # mm
STEP = FOV / ZONES

print(f"around: {8 * ZONES} columns of {STEP:.1f} degrees, {8 * ZONES * ZONES} zones in all")
print()
print("| row | looks down by, degrees | meets the floor at, mm | a zone is wide, mm |"
      " height of the ray at a can 400 mm away, mm | a line running away fills | a line across |")
print("|---|---|---|---|---|---|---|")
for row in range(ZONES):
    down = TOP + (row + 0.5) * STEP
    far = HEIGHT / math.tan(math.radians(down))
    wide = 2 * math.hypot(HEIGHT, far) * math.tan(math.radians(STEP / 2))
    at_can = HEIGHT - (400 - CAN[0] / 2) * math.tan(math.radians(down))
    hit = f"{at_can:.0f}" if at_can > 0 else "floor before it"
    long = HEIGHT / math.tan(math.radians(TOP + row * STEP))
    long -= HEIGHT / math.tan(math.radians(TOP + (row + 1) * STEP))
    print(f"| {row + 1} | {down:.0f} | {far:.0f} | {wide:.0f} | {hit} | {LINE / wide * 100:.0f} % |"
          f" {LINE / long * 100:.0f} % |")
near = HEIGHT / math.tan(math.radians(TOP + FOV))
print()
print(f"nearest floor seen {near:.0f} mm, farthest {HEIGHT / math.tan(math.radians(TOP)):.0f} mm"
      " from the sensor")

# The single ones, VL53L0X: a cone of 25 degrees.
LOW, LOW_UP, HIGH, HIGH_UP, HALF_CONE = 45, 5, 88, 12, 12.5
print()
print(f"low rangefinder, {LOW} mm high, tilted {LOW_UP} degrees up: its cone meets the floor at"
      f" {LOW / math.tan(math.radians(HALF_CONE - LOW_UP)):.0f} mm")
edge = HALF_CONE - HIGH_UP
print(f"high one, {HIGH} mm high, tilted {HIGH_UP} degrees up: at 600 mm its lower edge is"
      f" {HIGH - 600 * math.tan(math.radians(edge)):.0f} mm up,"
      f" a can ends at {CAN[1]}")
