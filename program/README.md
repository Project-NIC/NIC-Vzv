<div align="center">

# The program

**What the programs do, part by part.**

↑ [NIC-VZV](../README.md)

</div>

---

The program on the STM32 drives and guards, and plays the match alone in the two cheaper versions.
In the expensive one a second program on the ROCK 5T sees and decides for it. For tuning and shows a
phone can look in and drive: the ROCK serves it, and in the two cheaper versions a third, small
program in the wireless module. A phone has no part in a match. The pins, the pace and the link
between them are on the [board's page](../board/README.md), what a match asks for in
[`REQUIREMENTS.md`](../REQUIREMENTS.md).

Nothing of this is written yet except the [simulator](../sim/sim.py).

The field looks the same from both ends. The program on the ROCK therefore calls its own start
"home" and does not need to know whether it stands at A4 or G4.

## The program on the ROCK, only in the expensive version

Linux, Python; the heavy work is done by the chip's video decoder and its neural unit.

| part | job | pace |
|---|---|---|
| `cameras` | takes pictures from 2 CSI and 2 USB cameras, each with its time | 30/s |
| `detect` | finds cans, the opponent and lines in a picture | 10/s from each camera |
| `range` | takes the 5 rangefinders from the STM32 | 20/s |
| `map` | keeps what stands on each crossing, how sure it is and how old it is | with every new picture |
| `plan` | chooses the next step | when a step ends or the map changes |
| `link` | sends steps to the STM32, receives its state | at least every 50 ms |
| `match` | start, clock, end | |
| `page` | gives a phone the [wireless module's page](#the-program-in-the-wireless-module) with the pictures and what was found in them, and passes its frames on; off in a match | when a phone asks |
| `record` | saves pictures, map, steps and states to the card | all the time |

- **Finding cans:** a small network (YOLO11n) trained on our own photos of the cans, the field and
  other robots. Radxa gives [18.74
  ms](https://docs.radxa.com/en/rock4/rock4d/application-dev/npu/rknn-custom-yolo) for a picture
  with its own trained YOLO11n (that page is for the ROCK 4D, another chip); 40 pictures a second
  would need 0.75 s of every second at that pace. Our own time on the RK3588 is *open*.
- **From a picture to the map:** the height and the angle of each camera are known, so a point on
  the floor has one place. The lift raises the front cameras, their height is taken from its state.
- **Cameras fail:** the robot goes on with the rangefinders and the known places D3 and D5.

### How it plans

1. Take the cans it is sure of and leave out those near the opponent.
2. For each can and each pair of cans, count the time: way, turns, lift, way home.
3. Take the one with the most cans a second. The fork holds two.
4. Send only one step, then look at the map again.

**The opponent:** the robot looks ahead before every step and waits or plans another way when the
opponent is there. If they touch all the same, it stops and backs away one crossing. It never drives
off the mat: a robot that leaves it does not come back.

In the last seconds it takes no new can, puts down what it carries and backs away. The time of the
way home is counted the whole match, so it always knows when to turn back.

### The match

| state | what happens | leaves when |
|---|---|---|
| check | cameras, STM32, battery, lift down | everything answers |
| wait | stands still, light shines | the start button |
| collect | plans and drives | the time for the last way home |
| finish | puts the cans on the home line, backs away | the cans are free |
| end | stands | power off |

## The program on the STM32

C, without an operating system: a few interrupts and one main loop. It is the same in all versions;
at the start it finds out which eyes are fitted and whether a ROCK speaks.

| part | job |
|---|---|
| `sense` | the ADC fills a buffer by itself; notes the time when each line sensor meets a line. A reading with the sensors' lights off takes the hall's light away |
| `wheels` | speed of both wheels, limits of acceleration; never a full 100 %, or the driver's [fault wire](../board/BOARD.md#4-the-motors-the-stop-button-the-servo) stays down |
| `line` | keeps the robot on the line, joins the sensors with the gyroscope |
| `eyes` | reads the rangefinders or the lasers, whichever are fitted |
| `map`, `plan` | the same work as on the ROCK, in small: what stands on each crossing and which can comes next. They rest while a ROCK gives the orders |
| `steer` | the angle of the rear wheel, waits until the servo gets there |
| `lift` | up and down by the switches, with a time limit |
| `step` | carries out one step from the ROCK and says when it is done |
| `battery` | writes [the settings](../board/BOARD.md#the-settings-of-u1) of the battery's protection, reads the charge; gives the ROCK its 12 V, not while charging |
| `lights` | beeper, blue stripe, headlights, beacon |
| `guard` | stop button, silence of the ROCK or the phone, driver faults, a push against something; it has the last word |
| `link` | frames over the two serial lines, to the ROCK and to the wireless module |

A watchdog in the chip restarts the program when it hangs. The drivers stay asleep until a new
start comes.

## The program in the wireless module

C, on the ESP32-C3, only in the cheap and the middle version. It joins a Wi-Fi network it knows or
makes its own, gives the phone one page and carries the frames between that page and the STM32. The
page shows the line sensors, the distances, the map, the battery and the faults, changes settings
and drives the robot. In the expensive version the ROCK gives the same page and adds its pictures.

## One can, step by step

In the expensive version; in the others the STM32 gives itself the same steps.

1. The ROCK sees a can two crossings ahead and one to the right. It sends "forward 2 crossings".
2. The STM32 drives, meets two cross lines and reports "done".
3. "Turn right". The rear wheel goes to 90 degrees and the robot turns until the sensors find the
   line.
4. "Forward to the can". The fork slides around it; the switch in the fork says that it is in.
5. "Lift to the driving height". The can is about 10 mm off the floor.
6. The way home, "lower", "back 2 crossings". The rails leave the can standing on the line.

A second can is taken the same way: the fork goes down, slides around it and pushes the first one to
the back.

## Without the robot

- **A simulator on a PC:** [`sim/sim.py`](../sim/sim.py) plays whole matches with the planning
  above and counts the cans; its results are in
  [`PRINCIPLE.md`](../PRINCIPLE.md#how-many-cans-in-a-match).
- **A stand-in for the STM32** that answers over the same link, so that the ROCK's program runs
  without the robot.
- **Recordings:** a saved match can be played again through `detect` and `map`.

## Open

- How a touch is recognised: by the gyroscope, or by wheels that turn slower than they should.
- Two CSI cameras of one kind running at the same time.
- The photos for the network.
