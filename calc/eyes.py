"""VZV, the middle version: what the ring of eight VL53L8CX sees on the floor.

Each one has 8 x 8 zones over 45 x 45 degrees. They look down from the roof.
"""
import math

HEIGHT, TOP, FOV, ZONES, CAN = 250, 10, 45, 8, (55, 75)     # mm, degrees, count, the can's size
STEP = FOV / ZONES

print(f"around: {8 * ZONES} columns of {STEP:.1f} degrees, {8 * ZONES * ZONES} zones in all")
print()
print("| row | looks down by, degrees | meets the floor at, mm | a zone is wide, mm |"
      " height of the ray at a can 400 mm away, mm |")
print("|---|---|---|---|---|")
for row in range(ZONES):
    down = TOP + (row + 0.5) * STEP
    far = HEIGHT / math.tan(math.radians(down))
    wide = 2 * math.hypot(HEIGHT, far) * math.tan(math.radians(STEP / 2))
    at_can = HEIGHT - (400 - CAN[0] / 2) * math.tan(math.radians(down))
    hit = f"{at_can:.0f}" if at_can > 0 else "floor before it"
    print(f"| {row + 1} | {down:.0f} | {far:.0f} | {wide:.0f} | {hit} |")
near = HEIGHT / math.tan(math.radians(TOP + FOV))
print()
print(f"nearest floor seen {near:.0f} mm, farthest {HEIGHT / math.tan(math.radians(TOP)):.0f} mm"
      " from the sensor")
