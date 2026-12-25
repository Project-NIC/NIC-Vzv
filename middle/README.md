<div align="center">

# The middle version

**The cheap version with better eyes: a ring of eight lasers sees the floor around the robot as a
map.**

↑ [VZV](../README.md)

</div>

---

> ⚠️ An idea worked out on paper, with a rough model for its shape. Nothing is drawn or built.

<div align="center">

<img src="../pictures/VZV-middle.png" width="600" alt="The middle VZV from four sides"/>

</div>

The model is 284 mm long, 204 mm wide and 272 mm high, the two cans in its pocket not counted. The
sizes of the bought parts are estimates. [`model/small.py`](../model/small.py) writes it.

It drives, pushes the cans and is powered as the [cheap version](../cheap/README.md), with the same
chip and the same ring of line sensors. Only its eyes are different. It has no camera and no
computer of its own, and costs about 4 500 CZK.

## The eyes

Eight VL53L8CX stand on the edge of the roof, one every 45 degrees, and look down at a slant. Each
measures 8 × 8 distances at once, over 45 × 45 degrees (ST DS14161 Rev 12, table 2), 15 times a
second ([ST
UM3109](https://www.pololu.com/file/0J2030/um3109-a-guide-for-using-the-vl53l8cx-lowpower-highperformance-timeofflight-multizone-ranging-sensor-stmicroelectronics.pdf)).
Together they make a belt of a sphere: **64 columns, 8 rows, 512 zones, and nothing turns.**

[`calc/eyes.py`](../calc/eyes.py) counts what the rows see from 250 mm above the floor, tilted so
that the highest edge of the belt looks 10 degrees down:

around: 64 columns of 5.6 degrees, 512 zones in all

| row | looks down by, degrees | meets the floor at, mm | a zone is wide, mm | height of the ray at a can 400 mm away, mm |
|---|---|---|---|---|
| 1 | 13 | 1099 | 111 | 165 |
| 2 | 18 | 750 | 78 | 126 |
| 3 | 24 | 560 | 60 | 84 |
| 4 | 30 | 439 | 50 | 38 |
| 5 | 35 | 353 | 42 | floor before it |
| 6 | 41 | 288 | 37 | floor before it |
| 7 | 47 | 237 | 34 | floor before it |
| 8 | 52 | 194 | 31 | floor before it |

nearest floor seen 175 mm, farthest 1418 mm from the sensor

- **A can or the opponent:** the direction and the distance of a zone give the height of the point
  it hit. A can ends at 75 mm, a robot has to be at least 1.5 times as high.
- **How fine it is:** a zone is about as wide as a can at 40 cm and twice as wide at 1 m. What is
  far is a guess, and gets better as the robot comes closer.
- **Next to the robot,** within some 18 cm of the roof's edge, the belt sees nothing. Four cheap
  VL53L0X near the floor, one to each side, watch there.
- **The floor is known,** so whatever is nearer than the floor should be is a thing that stands on
  it.

All eight share one SPI bus, each with its own select wire. The chip's program loads each of them
with its firmware after every start.

## What it costs

| part | price, CZK |
|---|---|
| the cheap version | 2 500 |
| without 12 of its 16 VL53L0X | −705 |
| 8 × VL53L8CX module, about [$15 each](https://www.aliexpress.us/item/3256808954202508.html) | 2 640 |
| **together** | **about 4 500** |

The bare sensor costs [$3.60 by the
thousand](https://compoundsemiconductor.net/article/118309/ST_announces_next-gen_multizone_time-of-flight_sensor),
so on our own board it could be much less; its price by the piece is not looked up.

## Open

- Whether a shiny can gives a good distance at a slant.
- Whether eight of them side by side disturb each other.
- How much the robot's own hood and pocket hide.
- The current they take, for the size of the supply.
