<div align="center">

# The middle version

**The common base with a ring of eight lasers on the roof: it sees the floor around itself as a
map.**

↑ [NIC-VZV](../README.md)

</div>

---

> ⚠️ An idea worked out on paper, with a model for its shape. Nothing is drawn or built.

<div align="center">

<img src="../pictures/VZV-middle.png" width="600" alt="The middle VZV from four sides"/>

</div>

It is the expensive one without its computer and cameras. In their place a hat with eight lasers
sits on the roof, and the STM32 on the board does the deciding. It is 295 mm long, 205 mm wide,
272 mm high and weighs about 2.0 kg by the model. About 7 000 CZK
([`PARTS.md`](../PARTS.md#what-they-cost)).

## The eyes

Eight VL53L8CX stand around the hat, one every 45 degrees, and look down at a slant. Each measures
8 × 8 distances at once, over 45 × 45 degrees (ST DS14161 Rev 12, table 2), 15 times a second ([ST
UM3109](https://www.pololu.com/file/0J2030/um3109-a-guide-for-using-the-vl53l8cx-lowpower-highperformance-timeofflight-multizone-ranging-sensor-stmicroelectronics.pdf)).
Together they make a belt of a sphere: **64 columns, 8 rows, 512 zones, and nothing turns.**

[`calc/eyes.py`](../calc/eyes.py) counts what the rows see from 246 mm above the floor, tilted so
that the highest edge of the belt looks 10 degrees down:

around: 64 columns of 5.6 degrees, 512 zones in all

| row | looks down by, degrees | meets the floor at, mm | a zone is wide, mm | height of the ray at a can 400 mm away, mm | a line running away fills | a line across |
|---|---|---|---|---|---|---|
| 1 | 13 | 1082 | 109 | 161 | 14 % | 3 % |
| 2 | 18 | 738 | 76 | 122 | 20 % | 6 % |
| 3 | 24 | 551 | 59 | 80 | 25 % | 10 % |
| 4 | 30 | 432 | 49 | 34 | 31 % | 15 % |
| 5 | 35 | 347 | 42 | floor before it | 36 % | 21 % |
| 6 | 41 | 284 | 37 | floor before it | 41 % | 27 % |
| 7 | 47 | 233 | 33 | floor before it | 45 % | 33 % |
| 8 | 52 | 191 | 31 | floor before it | 49 % | 39 % |

nearest floor seen 172 mm, farthest 1395 mm from the sensor

- **A can or the opponent:** the direction and the distance of a zone give the height of the point
  it hit. A can ends at 75 mm, a robot has to be at least 1.5 times as high.
- **How fine it is:** a zone is about as wide as a can at 45 cm and twice as wide at 1 m. What is
  far is a guess, and gets better as the robot comes closer.
- **Next to the robot,** within some 17 cm of the hat's edge, the belt sees nothing. The four
  rangefinders of the base, one to each side, watch there.
- **The floor is known,** so whatever is nearer than the floor should be is a thing that stands on
  it.

All eight share one SPI bus, each with its own select wire. The chip's program loads each of them
with its firmware after every start.

## Lines from a distance

Besides the distance each zone gives an estimate of how much light the floor returns, in percent
(UM3109, table 3). A black line returns less than the white around it. The last two columns of the
table say how much of a zone a 15 mm line fills:

- **Up to about 35 to 45 cm,** two squares, a line should be seen: it fills a third of a zone when
  it runs away from the robot and 15 to 20 % when it lies across.
- **Farther** only cans and the opponent remain.
- **Not certain:** the lasers shine in the infrared, where some black inks are not dark. The mat has
  to be tried.

The robot drives by the sensors under it all the same. The lines seen ahead are a check, and help it
find its way back when it has lost them.

## Open

- Whether a shiny can gives a good distance at a slant.
- Whether eight of them side by side disturb each other.
- How much the robot's own hood, mast and cans in the fork hide.
- Whether their modules bring the 1.8 V and the translators [our board](../board/BOARD.md#open)
  counts on.
