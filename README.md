<div align="center">

<img src="pictures/VZV.png" width="600" alt="VZV"/>

★ N.I.C. ★

# VZV

**English** · [Čeština](README.cs.md) · [Русский](README.ru.md)

**A small autonomous forklift that collects cans** — it finds them by itself, drives along the lines
of the field and brings them home two at a time. In three versions on one common base. Made for
Ketchup House at the Robotic Day in Prague.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Concept 0.1:** the mechanics are modelled, the logic of the board and the programs are
> described and a match is simulated on a PC. Nothing is built or measured.

## What it is

- **It lifts, it does not grip.** The fork slides around a can and two rails take it under its rim.
- **It sees all around:** by four cameras, by eight lasers or by 16 rangefinders.
- **It drives by the lines.** 16 sensors under the robot meet every line; a delay in the computer
  never throws it off.
- **It steers like a forklift:** two driven wheels in front, a steered double wheel at the back. It
  turns on the spot.
- **It beeps when it backs,** with a blue stripe on the floor behind it. White lights in front and
  an orange beacon on the roof belong to it too.

About 30 × 20.5 × 25 cm, 2.0 to 2.2 kg, 0.44 m/s.

## Three versions, one base

The chassis, the body, the wheels, the lift, the battery, the board and its program are the same.

| | [cheap](cheap/README.md) | [middle](middle/README.md) | big |
|---|---|---|---|
| sees by | 16 rangefinders | 8 lasers of 64 zones | 4 cameras |
| decides | the STM32 on the board | the STM32 on the board | ROCK 5T |
| parts, about | 4 400 CZK | 6 300 CZK | 11 000–15 000 CZK |

## The parts

| part | what it does |
|---|---|
| our board with an STM32H562 | reads the lines, runs the motors, guards the battery and the robot; without a computer it also plans |
| ROCK 5T, only the big one | finds the cans, keeps the map, chooses the way |
| the lift | a screw, a fork, three heights |
| the battery | 2 LiFePO4 cells 4680, 6.4 V, 96 Wh; they stand at the back and balance the cans |

## How it works

In the big one the computer sends one step at a time, for example "forward two crossings", and the
board carries it out alone. In the simulator the robot without an opponent brings all 12 cans home
in 74 s; against one that drives as well but lifts its cans higher it ends 8 to 4. A real match will
be worse, the simulator leaves out mistakes.

## Where to find what

| page | what it holds |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | what the rules ask and what we ask |
| [`PRINCIPLE.md`](PRINCIPLE.md) | how it works, with the sums and the simulated matches |
| [`PARTS.md`](PARTS.md) | the parts chosen, with prices |
| [`board/`](board/README.md) | the logic of the board: pins, pace, link, states, faults |
| [`program/`](program/README.md) | what the programs do |
| [`middle/`](middle/README.md) | the middle version: a ring of lasers in place of cameras |
| [`cheap/`](cheap/README.md) | the cheap version: rangefinders in place of cameras |
| [`model/`](model/README.md) | the 3D model |
| [`calc/`](calc/sums.py), [`sim/`](sim/sim.py) | the sums and the simulator |
| [`WHY.md`](WHY.md) | what was set aside and why |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | how a change comes in |

## Open

The size of the can, the whole text of the rules and the circuit of the board. All of it is in
[`STATUS.md`](STATUS.md).

The software under the MIT licence, see [LICENSE](LICENSE); the hardware design, the pages and
the pictures, under the CERN-OHL-P v2, see [LICENSE-HW](LICENSE-HW).

## Acknowledgements

To the AI assistant Claude (Anthropic), for its great help with this project.

Vive la résistance ! ✊
