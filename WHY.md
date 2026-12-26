<div align="center">

# Why not

**The graveyard: what was weighed and set aside, and why.**

↑ [NIC-VZV](README.md)

</div>

---

## Mechanics

- **Jaws that grip the can:** more parts, a motor of their own and time for closing. Two rails under
  the rim do the same with the lift alone.
- **Hydraulics:** a pump, valves and oil for 330 g of cans; a screw does it.
- **A ball at the back:** simpler, but it slides, and the robot is to steer like a forklift.
- **One wide rear wheel:** it grinds on the spot when the servo turns it.
- **Two steered wheels far apart,** as on a real forklift: in a turn on the spot each needs another
  angle, 25 degrees from straight across for wheels 10 cm apart. That takes a linkage.
- **One driven wheel and a mechanical differential:** a motor for each front wheel does it without
  gears.
- **Cameras on the fork:** the can would hide the view. They sit on top of the lift.
- **Steel at the back:** 625 g that do nothing else. Two large cells weigh as much and hold two
  and a half times the energy of the small ones.
- **Two cells 40135 of 20 Ah:** cheaper, stronger and a better balance, but 14 cm high. They would
  stick out of the hood and hide the floor behind the robot from the rear cameras.
- **Carrying at the full height:** 3.25 s each way in place of 0.5 s, and the robot tips sooner.

## Electronics

- **Raspberry Pi:** weaker at finding things in pictures than the ROCK 5T, which costs little more.
- **A small backup computer for the time when cameras fail:** the STM32 on the board can play alone.
- **An STM32 in a 48-pin package (G431, H503):** too few analog pins for 16 line sensors.
- **The STM32H523 in a 64-pin package:** all of its 49 pins were taken before the beeper and the
  lights came. The STM32H562 with 80 pins has more memory and costs the same.
- **An interrupt for every line sensor:** the converter reads all of them 10 000 times a second by
  itself, and tells how dark the floor is, not only that something changed.
- **The TB6612 driver:** 1.2 A for good. A motor of this kind takes 1.8 to 2.2 A when blocked.
- **Separate modules with wires between them:** wires are what breaks on such a robot.
- **The motors' current through the stop button:** small buttons mostly bear 3 A at most, and
  the one on the roof has to be small.
- **A main switch in the wire from the cells:** it would have to break 15 A. The protection has two
  transistors in that wire already, a small switch only tells it to turn them off.
- **A bought battery protection:** no datasheet to be found, so nobody knows when it switches off.
  The BQ41Z50 has one and sits on our board.
- **Four cells for 12.8 V:** other motors than in the cheaper versions, and only the ROCK needs more
  than 6 V. One converter makes its 12 V.
- **The BQ76922 as protection:** it needs at least three cells.
- **Wheel encoders:** a line comes every 20 cm and shows the way and the speed. The motors with them
  cost about twice as much. Their pins stay on the board.
- **The yellow plastic motors:** they stop at 0.8 kg·cm, 0.078 Nm
  ([Adafruit](https://www.adafruit.com/products/3777)), and the robot asks 0.056 Nm of each at
  0.1 g. At such a load they only crawl. The metal ones cost about 215 CZK more a side,
  wheel included. Dirt Cheap has a third of the weight and gets by with them.
- **USB between the ROCK and the board:** it wants drivers and a stack on both sides for a few kB a
  second. Two wires do it.
- **Ethernet between them:** the STM32H562 has none.
- **One wireless module wired to both boards:** the ROCK has Wi-Fi on board, and a serial line is
  too slow for pictures.
- **Wi-Fi on our board of the expensive version as well:** two radios and two antennas for one
  phone. The ROCK passes the values of our board on.
- **A wireless module with a printed antenna:** it has to stand clear of metal, and our board lies
  between the motors, the lift and the cells. With a connector the antenna sits in the cab.
- **The ESP32-C3 Super Mini for the wireless:** cheaper, but the shop itself calls its signal weak
  ([LaskaKit](https://www.laskakit.cz/en/esp32-c3-super-mini-wifi-bluetooth-modul/)).
- **A ring of 16 line sensors under the cheaper versions:** the four strips of the expensive one do
  the same, and the board and the program stay one.

## Eyes of the cheaper versions

- **A turning radar at 60 GHz:** one with a single beam gives one distance, and its beam is 65 × 53
  degrees wide; for 10 degrees it needs a lens or a dish of 3.5 cm, for 6 degrees one of 6 cm. Eight
  lasers of 64 zones see more finely and nothing turns.
- **A radar with several antennas:** tells directions 15 to 30 degrees apart at best, for about
  $200.
- **A turning lidar with one level line:** from the roof it looks over the cans, lower down the
  robot itself stands in its way.
- **One laser of 64 zones that turns:** it measures 15 times a second, so the picture smears.

## Dirt Cheap, the cheapest version

- **A sensor that finds the cans:** the robot drives along all the rows anyway. Leaving out the
  empty ones brings about half a can against VZV ([`sim/`](sim/PUSH.md)).
- **Pushing a can at its middle or its top:** it trips over the smallest step and falls at 1.2 N or
  less. Near the floor it takes 6.4 N, more than the wheels can give ([`calc/`](calc/PUSH.md)).
- **The L298N driver,** the usual one on small robots: at 1 A it takes 1.8 to 3.2 V of the 7.2 V
  for itself (ST DS0218 Rev 5, table 4), and with three cans up to a third of the speed is gone
  ([`calc/`](calc/PUSH.md)). The DRV8833 takes 0.36 V (TI SLVSAR1E, 360 mΩ), and its module costs
  less.

## Cameras

- **Four USB cameras of one kind:** dearer. Two of them at the back can be small CSI ones.
- **100 degrees across the diagonal:** that is only about 87 degrees across the width, and four of
  them leave gaps.
