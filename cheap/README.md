<div align="center">

# The cheap version

**The common base with 16 rangefinders around it: no cameras, no computer, one chip does it all.**

↑ [NIC-VZV](../README.md)

</div>

---

> ⚠️ An idea worked out on paper, with a model for its shape. Nothing is drawn or built.

<div align="center">

<img src="../pictures/VZV-cheap.png" width="600" alt="The cheap VZV from four sides"/>

</div>

It is the expensive one without its computer and cameras. With them VZV sees the whole field and
plans ahead; the cheap one knows only what stands around it and finds its cans while it drives. It
is 297 mm long, 205 mm wide, 236 mm high and weighs about 2.0 kg by the model. About 5 000 CZK
([`PARTS.md`](../PARTS.md#what-they-cost)).

## The rangefinders

16 × VL53L0X, each looking into a cone of 25 degrees
([ST](https://www.elecrow.com/download/VL53L0X.pdf)):

- **12 low, every 30 degrees,** 40 to 48 mm above the floor. Four belong to the base; four sit on
  bumpers in front of the wheels and four on the rear corners. The gaps between the cones are
  5 degrees, that is 3.5 cm at a distance of 40 cm. A can is wider.
- **They look 5 degrees up.** Level, the cone would meet the floor 20 cm away; so it does at 34 cm
  ([`calc/`](../calc/EYES.md)).
- **4 high, one to each side,** 88 mm above the floor and tilted 12 degrees up, so that they look
  over every can on the floor. The rules want each robot at least 1.5 times as high as a can, so
  what only the low ones see is a can, and what the high ones see too is the opponent.

At every crossing the robot looks along the row and the column and writes into its map what stands
there. Further than two or three squares a cone covers the next line as well, so a far can is only a
guess until the robot comes closer.

All 16 hang on one I2C bus and share one interrupt wire. Each needs a wire of its own to switch it
on (XSHUT), because all of them wake up with the same address; see the
[board](../board/README.md#the-eyes).

## How it would do

It drives and lifts like the other two, so the [simulated
matches](../PRINCIPLE.md#how-many-cans-in-a-match) hold for it as far as driving goes. But **the
simulator tells the robot where the cans are,** and this one has to look for them. Those times are
the best that could be, not a forecast.

## Open

- **Whether the low rangefinders see the floor** in place of a can, and how far they can be trusted.
  This decides the whole version and is to be tried first.
- Whether the high ones see a robot that is only a little higher than its sensor.
- A can in the fork stands before the front low one. It shows that the fork is loaded, but what is
  low straight ahead is then not seen; the two beside it look 30 degrees aside.
- Whether 16 of them close together disturb each other.
- Every module brings its own pull-up resistors to the bus. Most of them have to be taken off.
