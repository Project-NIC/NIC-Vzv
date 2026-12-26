<div align="center">

# The requirements

**What the contest asks in numbers, what VZV has, and what we ask of it.**

↑ [NIC-VZV](README.md)

</div>

---

The task is Ketchup House at the Robotic Day in Prague: collect cans of tomato purée on a grid of
black lines and bring home more of them than the opponent.

The rules here are from the whole document *Robotic Day 2026, all rules*, version 2026/1, of the
[organisers](http://www.roboticday.org): its chapter Ketchup House and, in the rows marked **G**,
its General rules. Its English text comes before the Czech one. The organisers may change the rules
at any time.

## What the rules ask

### The robot

| | the rules | VZV |
|---|---|---|
| width and length | 30 × 30 cm at most | 20.5 × 29.7 cm the cheap one, 20.5 × 29.5 cm the other two |
| height | at least 1.5 times a can, that is 11.3 cm; no upper limit | 23.6 cm cheap, 27.2 cm middle, 24.9 cm expensive |
| weight | no limit | 2.0 to 2.2 kg |
| place for a sticker | 10 × 7 cm on the top side | **open:** 4.9 cm are free between the buttons and the beacon |
| emergency switch | on the top side, switches off all that moves; "big enough and well distinct", easy to reach | on the roof, red; **open:** whether a cap 1.2 cm wide is big enough |
| body | solid, not "mostly see-through", so that the opponent detects it | the body is solid; **open:** the cab is mostly not |
| edges (G) | nothing sharp outside | **open:** the rails of the fork end 1.5 mm thick |
| on its own | no connection from outside, the start included | the wireless module is out, the ROCK's Wi-Fi off |
| the start | by hand, at the referee's signal; from the preparation on nobody touches the robot | a button on the roof |
| the opponent | must not be hit in the direction of movement, turning included; hits bring penalties or the end | looks before every step, stops and backs away |
| never (G) | lift the opponent, keep it from moving, throw anything, do damage, make the field dirty | the fork stays low while the robot drives |
| noise | must not be "excessively annoying" | the beeper is switched by the program, so it can be silent |

Before the first match every robot shows that it can score and that it avoids the opponent. Robots
from one "nest", a school or a club, have to be significantly different in the same contest (G), so
only one of the three forklifts can enter. The table is about them; Dirt Cheap, the cheapest
version, has its sizes on [its page](cheapest/README.md).

### The field and the cans

| | the rules |
|---|---|
| field | 7 × 7 black lines on white, about 20 cm apart and 1.5 cm wide; about 120 × 120 cm in all |
| around it | about 30 cm free on each side, there may be markings |
| floor (G) | may be made of more pieces with slight steps between them |
| can | about 5.5 cm across, 7.5 cm high, 165 g; its colours are not given |
| start | robots at A4 and G4, the cans are laid out after that |
| cans at the start | 7, two of them at D3 and D5 |
| the other five | in columns C, D and E: four symmetrically about the centre, the fifth on any free place |
| new cans | on the place of a taken random can, once its robot and the opponent are a square away; 12 in all |

### The match

| | the rules |
|---|---|
| length | 3 minutes |
| home line | A for the robot that starts at A4, G for the other one |
| what counts | a can that touches the home line at least a bit and lies outside the robot's convex outline |
| cans already brought home | may be taken, by either robot |
| off the mat | a robot that leaves it must not be put back |
| stopped early (G) | by its emergency switch or by the team: out of the match, no points |
| not moving (G) | a robot that does not move by itself cannot win |

The rules do not say whether the robot has to stop by itself after the 3 minutes.

### From earlier years

Not in the document of 2026, and read only in search excerpts: the rules of
[2022](http://roboticday.org/2022/rules/2022-Ketchup_House-ENv1.pdf) and the organisers' answers
(FAQ) of [2019](http://robotickyden.cz/2019/2019-faq_cz/) and
[2025](https://robotickyden.cz/2025/faq-2025/).

| | |
|---|---|
| free cans | quite free at the end, not held by a magnet or a tape (FAQ) |
| a dropped can | stays where it is, nobody puts it back (FAQ 2025) |
| head to head | both stop or turn away, otherwise the right has priority (2022) |
| touching the opponent | the robot must not push; it stops and backs away (FAQ) |

## The sizes in all the contests

One robot may enter more contests (G). VZV is made for Ketchup House; the last column says only
whether it would fit by its size.

| contest | the robot at most | time | VZV by its size |
|---|---|---|---|
| **Ketchup House** | 30 × 30 cm; at least 1.5 times as high as a can | 3 min | fits |
| Bear Rescue | the starting area, about 40 × 70 cm by the drawing | 5 min | fits |
| Toy Cleanup | the same | 5 min; 2.5 min when driven by a person | fits |
| Line Follower | 32 cm wide, 32 cm high, any length | 3 min | fits |
| Puck Collect | 50 × 50 cm; at least 3 times as high as a puck of about 2 cm | 3 min | fits |
| Roadside Assistance | 150 cm around at the start, 200 cm later; 35 cm high and a stand at 43 cm | 128 s | fits, without the stand |
| RoboCarts | 20 × 10 × 10 cm | said before the race | too big |
| Mini Sumo | 15 × 15 cm, 1 kg, only from a construction kit | 2 min | too big |
| Free Style | no limit, a big work after an agreement | the whole event | fits |

## What we ask

It holds for the three forklifts. The beeper, the lights and the beacon belong to them all: a
forklift has them.

| | value | how we know |
|---|---|---|
| cans carried at once | 2 | tried on the real cans |
| speed | 0.44 m/s | measured over two squares |
| stop from full speed | 5 cm, nothing tips over, two cans up | tried on a tilted board, then driving |
| sight | all around the robot; the cheap version may have gaps of 5 degrees | a can carried around the robot is seen all the time |
| line and crossing | none missed in 100 crossings | counted from the record |
| stop button | motors and servo without power in any state of the programs | tried with the programs stopped |
| computer silent, the expensive version | the robot brakes within 0.2 s and goes on alone | the cable to the computer pulled out while driving |
| wireless | live values, settings and driving from a phone; none in a match | the module out of its socket; on the expensive version the ROCK's Wi-Fi off |
| battery | a whole day of matches with charging between them | about 3.8 h at 25 W, computed |
| backing | beeps all the time it goes backwards | heard over a talking hall |
| light at the back | a blue stripe on the floor about 50 cm behind, seen before the robot comes | seen in a lit hall |
| light in front | white | seen in a lit hall |
| orange beacon on the roof | runs while the robot may move by itself | stops with the stop button |
| touching the opponent | stops and backs away by itself | tried against a dummy robot |
