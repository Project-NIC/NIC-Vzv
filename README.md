<div align="center">

<img src="pictures/VZV.png" width="600" alt="VZV"/>

★ N.I.C. ★

# NIC-VZV

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**A small autonomous forklift that collects cans** — it finds them by itself, drives along the lines
of the field and brings them home two at a time. One robot, one size, three versions by price; and
beside them the cheapest one, Dirt Cheap, which only pushes. Made for Ketchup House at the Robotic
Day in Prague.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.1:** the mechanics are modelled, the circuit of the board is worked out, the
> programs are described and a match is simulated on a PC. Nothing is built or measured; see
> [what is done and what is open](#done-and-open).

## What it is

- **It lifts, it does not grip.** The fork slides around a can and two rails take it under its rim.
- **It sees all around:** by 16 rangefinders, by eight lasers or by four cameras.
- **It drives by the lines.** 16 sensors under the robot meet every line; a delay in the computer
  never throws it off.
- **It steers like a forklift:** two driven wheels in front, a steered double wheel at the back. It
  turns on the spot.
- **It beeps when it backs,** with a blue stripe on the floor behind it. White lights in front and
  an orange beacon on the roof belong to it too.

About 30 × 20.5 cm, 24 to 27 cm high by what stands on the roof, 2.0 to 2.2 kg, 0.44 m/s.

## One robot, three prices

The chassis, the body, the wheels, the lift, the battery, the board and its program are the same.
What the robot sees by and who decides makes the price.

| | [cheap](cheap/README.md) | [middle](middle/README.md) | [expensive](PRINCIPLE.md#what-the-expensive-one-sees) |
|---|---|---|---|
| | <img src="pictures/VZV-cheap.png" width="200" alt="the cheap one"/> | <img src="pictures/VZV-middle.png" width="200" alt="the middle one"/> | <img src="pictures/VZV.png" width="200" alt="the expensive one"/> |
| **parts, about** | **5&nbsp;000 CZK** | **7&nbsp;000 CZK** | **11&nbsp;000–15&nbsp;500 CZK** |
| sees by | 16 rangefinders | 8 lasers of 64 zones | 4 cameras |
| what it knows | distances in 12 directions | a map of the floor around it | a picture of the whole field |
| decides | the STM32 on the board | the STM32 on the board | the computer ROCK 5T |
| lasts about | 12&nbsp;h at 8&nbsp;W | 12&nbsp;h at 8&nbsp;W | 3.8&nbsp;h at 25&nbsp;W |

## Dirt Cheap only pushes

<div align="center">

<img src="pictures/VZV-cheapest.png" width="400" alt="Dirt Cheap with three cans"/>

</div>

The cheapest version, a small robot of its own for about 1 000 CZK: a printed box on two wheels, an
Arduino Nano and ready modules from a shop. It has no lift and does not look for cans. It drives
through the field row by row and pushes home whatever stands there, by a rod low above the floor. On
paper it brings 11 of the 12 cans in about a minute. More on [its page](cheapest/README.md).

## The parts of the forklifts

| part | what it does |
|---|---|
| our board with an STM32H562 | reads the lines, runs the motors, guards the battery and the robot; without a computer it also plans |
| ROCK 5T, only the expensive one | finds the cans, keeps the map, chooses the way |
| the lift | a screw, a fork, three heights |
| the battery | 2 LiFePO4 cells 4680, 6.4 V, 96 Wh; they stand at the back and balance the cans |
| Wi-Fi | tuning and driving from a phone, never in a match; the expensive one has it in the ROCK, the others in a plug-in module |

## How it works

In the expensive one the computer sends one step at a time, for example "forward two crossings",
and the board carries it out alone. In the other two the board chooses the steps as well. In the
simulator the robot without an opponent brings all 12 cans home in 74 s; against one that drives as
well but lifts its cans higher it ends 8 to 4. A real match will be worse, the simulator leaves out
mistakes.

## Where to find what

| page | what it holds |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what the rules ask and what we ask |
| [`PRINCIPLE.md`](PRINCIPLE.md) | how it works, with the sums and the simulated matches |
| [`PARTS.md`](PARTS.md) | the parts chosen, with prices |
| [`board/`](board/README.md) | the logic of the board: pins, pace, link, states, faults |
| [`board/BOARD.md`](board/BOARD.md) | the circuit of the board: every part and every wire |
| [`program/`](program/README.md) | what the programs do |
| [`cheapest/`](cheapest/README.md) | Dirt Cheap, the cheapest version: a robot of its own that only pushes |
| [`cheap/`](cheap/README.md) | the cheap version: rangefinders in place of cameras |
| [`middle/`](middle/README.md) | the middle version: a ring of lasers in place of cameras |
| [`model/`](model/README.md) | the 3D model |
| [`calc/`](calc/sums.py), [`sim/`](sim/sim.py) | the sums and the simulator |
| [`WHY.md`](WHY.md) | what was set aside and why |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | how a change comes in |

## Done and open

| | done | open |
|---|---|---|
| mechanics | a 3D model of all three and of Dirt Cheap; a quick check found no parts in each other's way | wires, the fuse, the lift's third switch, the beeper and what holds the hood in the model; the strength of the parts |
| parts | the main ones, with prices | the LEDs of the lights and the beacon, the charger, the main switch, the plugs |
| our board | the logic, the whole circuit, checked by a script | the drawing |
| programs | described part by part; a simulator plays whole matches | the programs themselves |
| sums | weight, tipping, battery | every measurement, for nothing is built |
| the contest | the whole rules of 2026, in a table beside what VZV has | a place for the sticker on the roof, whether the small stop button is enough, the open cab; a measured can for the fork |

More of it is in [`STATUS.md`](STATUS.md).

The software under the MIT licence, see [LICENSE](LICENSE); the hardware design, the pages and
the pictures, under the CERN-OHL-P v2, see [LICENSE-HW](LICENSE-HW).

## Acknowledgements

To the AI assistant Claude (Anthropic), for its great help with this project.

Vive la résistance ! ✊
