<div align="center">

# Dirt Cheap

**The cheapest version, a small robot of its own that only pushes: no lift, no search for cans,
nothing made to order but the print.**

↑ [NIC-VZV](../README.md)

</div>

---

> ⚠️ An idea worked out on paper, with a model for its shape. Nothing is drawn or built.

<div align="center">

<img src="../pictures/VZV-cheapest.png" width="600" alt="Dirt Cheap from four sides, with three cans in its pocket"/>

</div>

A printed box on two wheels and a glass marble. It pushes the cans home along the floor and shares
nothing with the three forklifts but the contest. It is 228 mm long, 196 mm wide, 118 mm high
without the buttons, and weighs about 0.7 kg by [its model](model/main.asm.txt). About 1 000 CZK,
650 CZK without the accumulators ([`PARTS.md`](../PARTS.md#dirt-cheap-a-robot-of-its-own)).

## How it collects

**It does not look for cans, it sweeps the field.** The pocket in front is 180 mm wide and the rows
are 200 mm apart, so a drive along every row takes nine tenths of the floor. A loop goes out along
one row to its fifth crossing, over to a row beside it and home along that one:

| loop | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| out along row | 4 | 2 | 6 | 1 | 3 | 5 | 2 |
| home along row | 5 | 3 | 7 | 2 | 4 | 6 | 1 |

It comes home along another row every time, so it never pushes into the cans it has brought before.
After the seventh loop it stops. The field looks the same from both ends, so it need not know on
which side it starts.

**It pushes low.** A round rod 6 mm thick touches the cans 7 mm above the floor; the wall behind it
stands 5 mm further back, so a can may lean back a little. Pushed there, a can climbs a sharp step
of about 0.4 of the rounding of its rim. At a higher one it stops, and the wheels slip before it
could fall. Pushed at its middle it climbs next to nothing and falls over
([`calc/`](../calc/PUSH.md)).

**With cans it turns around its inner wheel:** one motor stands, the other one drives, and the floor
presses the cans to the rod. In a turn on the spot the floor would pull the outer one out of the
pocket ([`calc/`](../calc/PUSH.md)). Empty, the robot turns on the spot.

**At home** it stops when the cans are 2 cm before the middle of the home line; a second row of them
then still touches it. It backs 12 cm and the cans stay.

## What it knows

- **The lines.** Four sensors right behind the pocket keep it on its line. One beside each wheel
  meets the lines across; the difference of the two times tells how askew the robot goes. The turn
  with cans starts 77 mm before the crossing, by the time since the last line.
- **The opponent.** One ultrasonic rangefinder above the pocket is tilted 10 degrees up: it looks
  over the cans, 75 mm high, and sees a robot, which has to be at least 113 mm high. Anything nearer
  than about 25 cm stops the robot. After 3 s it backs a square and goes on with the next loop.
- **That it is stuck.** A line comes every half a second. When none comes for a second, something
  holds the robot, most likely a can at a step. It backs a square and goes on with the next loop.

## What is in it

Ready modules on wires: an Arduino Nano, a driver with the DRV8833, the sensors, six AA
accumulators.

| pin of the Nano | what is on it |
|---|---|
| A0 to A3 | the four front line sensors |
| D2, D3 | the line sensors at the wheels, as interrupts |
| D5, D6 | the left motor |
| D9, D10 | the right motor |
| D7, D8 | the ultrasonic rangefinder: trigger, echo |
| D4 | the start button |
| A7 | the voltage of the accumulators, through a divider |

The Nano is fed straight from the accumulators and feeds the sensors. The motors get 6 V at most, by
pulses.

**The stop button breaks the wire from the accumulators to the driver,** so the motors lose their
power whatever the program does. Its cap is 24 mm wide; behind it the roof has the 10 × 7 cm for the
sticker free.

**It has no beeper, lights, beacon or Wi-Fi:** they belong to the forklifts. A new program goes in
by the cable.

## How it would do

It drives at 0.40 m/s. With three cans the motors give up to 0.56 m/s, and the wheels hold about
twice the force that is needed. One charge lasts for about 1.8 h of pushing
([`calc/`](../calc/PUSH.md)).

In the simulator, 100 matches each, with three cans at most in a turn and five on a straight way
([`sim/`](../sim/PUSH.md)):

| | its cans | the opponent's | its last can is home after |
|---|---|---|---|
| alone | 11.2 of 12 | | 62 s |
| alone, one and a half times slower | 11.2 of 12 | | 93 s |
| against VZV with the lift | 5.5 | 6.5 | |
| the same, one and a half times slower | 4.6 | 7.4 | |

A real match will be worse: the simulator knows no steps in the floor, no fallen cans and no robots
in each other's way.

## Open

- **The steps between the pieces of the floor:** how high they are, and how much the rim of a can is
  rounded.
- **How well a can slides on the mat:** the friction of 0.3 is an estimate.
- **Whether the ultrasonic rangefinder sees a robot:** its sheet asks for a target of at least
  0.5 m² ([Elecfreaks](https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf)). And
  whether it really leaves out the cans.
- **It sees only ahead,** and the rules want the opponent not to be hit in turns either.
- **How warm the regulator on the Nano gets:** it feeds all the sensors, and full accumulators have
  over 8 V.
- **The buttons and the main switch:** their types. The stop button has to stay pressed and to bear
  3 A.
- **The wires** are not in the model, and the program is not written.
