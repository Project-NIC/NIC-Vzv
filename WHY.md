<div align="center">

# Why not

**The graveyard: what was weighed and set aside, and why.**

↑ [VZV](README.md)

</div>

---

## Mechanics

- **Jaws that grip the can:** more parts, a motor of their own and time for closing. Two rails under
  the rim do the same with the lift alone.
- **Hydraulics:** a pump, valves and oil for 330 g of cans; a screw does it.
- **A ball at the back:** simpler, but it slides, and the robot is to steer like a forklift.
- **One wide rear wheel:** it grinds on the spot when the servo turns it.
- **Two steered wheels far apart,** as on a big forklift: in a turn on the spot each needs another
  angle, 25 degrees from straight across for wheels 10 cm apart. That takes a linkage.
- **One driven wheel and a mechanical differential:** a motor for each front wheel does it without
  gears.
- **Cameras on the fork:** the can would hide the view. They sit on top of the lift.
- **Carrying at the full height:** 3.25 s each way in place of 0.5 s, and the robot tips sooner.

## Electronics

- **Raspberry Pi:** weaker at finding things in pictures than the ROCK 5T, which costs little more.
- **A small backup computer for the time when cameras fail:** the rangefinders and the line sensors
  go straight into the main system.
- **An STM32 in a 48-pin package (G431, H503):** too few analog pins for 16 line sensors.
- **The STM32H523 in a 64-pin package:** all of its 49 pins were taken before the beeper and the
  lights came. The STM32H562 with 80 pins has more memory and costs the same.
- **An interrupt for every line sensor:** the converter reads all of them 10 000 times a second by
  itself, and tells how dark the floor is, not only that something changed.
- **The TB6612 driver:** 1.2 A for good. A motor of this kind takes 1.8 to 2.2 A when blocked.
- **Separate modules with wires between them:** wires are what breaks on such a robot.
- **The motors' current through the stop button:** small buttons mostly bear 3 A at most, and
  the one on the roof has to be small.
- **A bought battery protection:** 700 to 840 CZK and no datasheet to be found, so nobody knows when
  it switches off. The BQ76922 has one and sits on our board.

## Eyes of the small versions

- **A turning radar at 60 GHz:** one with a single beam gives one distance, and its beam is 65 × 53
  degrees wide; for 10 degrees it needs a lens or a dish of 3.5 cm, for 6 degrees one of 6 cm. Eight
  lasers of 64 zones see more finely and nothing turns.
- **A radar with several antennas:** tells directions 15 to 30 degrees apart at best, for about
  $200.
- **A turning lidar with one level line:** from the roof it looks over the cans, lower down the
  robot itself stands in its way.
- **One laser of 64 zones that turns:** it measures 15 times a second, so the picture smears.

## Cameras

- **Four USB cameras of one kind:** dearer. Two of them at the back can be small CSI ones.
- **100 degrees across the diagonal:** that is only about 87 degrees across the width, and four of
  them leave gaps.
