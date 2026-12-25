<div align="center">

# The cheap version

**The same task without cameras and without a computer: one chip, rings of sensors, two motors.**

↑ [VZV](../README.md)

</div>

---

> ⚠️ An idea worked out on paper, with a rough model for its shape. Nothing is drawn or built.

<div align="center">

<img src="../pictures/VZV-cheap.png" width="600" alt="The cheap VZV from four sides"/>

</div>

The model is 298 mm long, 204 mm wide and 227 mm high, the two cans in its pocket not counted. The
sizes of the bought parts are estimates. [`model/small.py`](../model/small.py) writes it.

The big VZV sees the whole field and plans ahead. The cheap one knows only what stands around it,
and finds its cans while it drives. It takes about 2 600 CZK in place of 10 000 to 15 000.

## What is different

| | the big VZV | the cheap version |
|---|---|---|
| sees by | 4 cameras, 5 rangefinders | 16 rangefinders around |
| decides in | ROCK 5T | the STM32H562 that also drives |
| line sensors | 16 in four strips | 16 in a ring |
| wheel encoders | yes | no, the lines measure the way |
| cans | lifted by a fork | pushed along the floor in a pocket for two |
| battery | 12.8 V, 42 Wh | 6.4 V, 38 Wh |

## The ring of line sensors

The 16 sensors sit on a circle 12 cm across, its middle between the two wheels. The robot turns
around that middle, so the lines pass under the ring and show by how much it has turned.

**The count of places must be odd.** Two or four arms of a line then never fall into the gaps all at
once. With 16 even places they do. The two front sensors are therefore 10 mm apart and count as one
place, the other 14 follow every 24 degrees. [`calc/ring.py`](../calc/ring.py) turns the ring over a
line 15 mm wide; a sensor sees it when it is less than 7.5 mm from its middle:

| sensors | worst miss on a line, mm | on a crossing, mm | always seen |
|---|---|---|---|
| 16 evenly | 11.7 | 11.7 | no |
| 15 evenly | 6.3 | 3.1 | yes |
| 15 evenly, the front one doubled | 6.3 | 5.0 | yes |

- **Along a line:** both front sensors are on it. When one leaves it, the robot steers back.
- **The speed and the way:** a cross line meets the front of the ring first and the back of it
  later. The distance is known, so the time gives the speed; the lines, 20 cm apart, give the
  place.
- **Between the lines** a gyroscope keeps the direction.
- **The sensors:** QRE1113GR, small parts for the board itself. They see best at 0.6 mm; white
  paper at 2 mm gives about 40 % of that and at 3 mm about 20 %
  ([onsemi](https://www.onsemi.com/pdf/datasheet/qre1113-d.pdf), figure 2). The board has to run
  about 2 mm above the floor.

## The rangefinders

16 × VL53L0X, each looking into a cone of 25 degrees
([ST](https://www.elecrow.com/download/VL53L0X.pdf)):

- **12 low, every 30 degrees.** The gaps between the cones are 5 degrees, that is 3.5 cm at a
  distance of 40 cm. A can is wider.
- **4 high, one to each side,** 102 mm above the floor, so that the front one looks over the cans in
  the pocket. The rules want every robot at least 1.5
  times as high as a can, so what only the low ones see is a can, and what the high ones see too is
  the opponent.

At every crossing the robot looks along the row and the column and writes into its map what stands
there. Further than two or three squares a cone covers the next line as well, so a far can is only a
guess until the robot comes closer.

## The chip

STM32H562VGT6: 1 MB of flash, 640 KB of RAM, 80 pins
(ST DS14258 Rev 6, table 2).

- **The line sensors need no interrupt.** The converter measures them in a circle and the DMA puts
  the results into memory.
- **The rangefinders need one interrupt or none.** All 16 are on one I2C bus and their interrupt
  outputs are open drain, so they may share one wire. Each gives a new distance about 30 times a
  second.
- **Every rangefinder needs a wire of its own to switch it on (XSHUT),** because all of them wake up
  with the same address. That takes 16 pins,
  see the [board](../board/README.md#pins-of-the-stm32-lqfp100).

## Movement and power

- Two geared DC motors for 3 to 6 V with 65 mm wheels, each on a DRV8874 driver. A blocked motor
  shows in the current that the driver measures.
- Two LiFePO4 cells 32700, 6 Ah, in series. The drivers work from 4.5 V and run straight from the
  battery; the program keeps the motors within 6 V when the battery is full.
- The BQ76922 of the big one needs at least three cells, so here a small ready-made protection for
  two cells does the job.
- **The back is that of the big one:** a double wheel with rubber tyres, turned by a servo, 107 mm
  behind the front axle.
- **The cells stand beside the double wheel,** so about 40 % of the weight lies on it and its rubber
  holds. By the masses in the model, a part of them estimates, the robot tips forward only when it
  brakes at about 0.6 g; it is allowed 0.2 g.
- The stop button works as on the big one: its contact puts the drivers to sleep.

## Beeper and lights

As on the big one: an orange beacon on the roof, a beeper and a blue stripe on the floor while it
goes backwards, white headlights in front.

## The cans

The pocket in front takes two cans one behind the other. They slide on the floor, their walls turn
them with the robot. To leave them on the home line the robot only backs away. It has to brake
gently, or a can slides out; if that is not enough, a small servo closes the pocket with an arm.

## What it costs

| part | price, CZK | from |
|---|---|---|
| STM32H562VGT6 | 105 | [TME](https://www.tme.com/us/en-us/details/stm32h562vgt6/st-microcontrollers/stmicroelectronics/) |
| 2 × motor with a wheel | 160 | [RPishop](https://rpishop.cz/dc-motory/1984-kolo-prevodovany-motor-motor.html) |
| 2 × DRV8874 | 50 | [LCSC](https://www.lcsc.com/product-detail/C1855818.html) |
| 16 × QRE1113GR | 240 | [LCSC](https://www.lcsc.com/product-detail/C232862.html) |
| 16 × VL53L0X module | 940 | as in [`PARTS.md`](../PARTS.md) |
| 2 × LiFePO4 32700 | 180 | [Mivvy](https://www.mivvyenergy.cz/en/lifepo4-cells), "from 89 CZK" |
| servo MG90S | 90 | as in [`PARTS.md`](../PARTS.md), the lowest price |
| **together** | **1 765** | |

With the board, the gyroscope, the small parts and the printing about 2 600 CZK is expected; that
part is an estimate. The charger is not in it.

## How it would do

[`sim/sim.py --cheap SPEED`](../sim/sim.py) lets it play alone, 100 matches for each line:

| speed, m/s | our times | our cans, mean | fewest | theirs, mean | our last, s |
|---|---|---|---|---|---|
| 0.3 | x 1.0 | 12.0 | 12 | 0.0 | 70 |
| 0.3 | x 1.5 | 12.0 | 12 | 0.0 | 106 |
| 0.3 | x 2.0 | 12.0 | 12 | 0.0 | 141 |
| 0.44 | x 1.0 | 12.0 | 12 | 0.0 | 62 |
| 0.44 | x 1.5 | 12.0 | 12 | 0.0 | 93 |
| 0.44 | x 2.0 | 12.0 | 12 | 0.0 | 123 |

**The simulator tells the robot where the cans are,** and this one has to look for them. So the
times are the best that could be, not a forecast.

## Open

- A can in the pocket stands before the front low rangefinder. It shows that the pocket is loaded,
  but what is low straight ahead is then not seen.
- **Whether the low rangefinders see the floor** in place of a can, and how far they can be trusted.
  This decides the whole version and is to be tried first.
- Whether 16 of them close together disturb each other.
- How a can slides in the pocket when the robot turns and brakes.
- The blocked current of the motors; no maker's datasheet was found.
- The protection of the two cells and the charger; 5 V for the servo from a battery of 6.4 V.
- The parts and the price of the beeper and the lights.
- The gyroscope: the LSM6DSV16X of the big one, or a cheaper one.
