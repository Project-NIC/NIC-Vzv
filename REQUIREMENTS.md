<div align="center">

# The requirements

**What VZV must do, and how we know that it does.**

↑ [VZV](README.md)

</div>

---

The task is Ketchup House at the Robotic Day in Prague: collect cans of tomato purée on a grid of
black lines and bring home more of them than the opponent. The rules below were read only from
search excerpts of the [rules of
2026](https://robotickyden.cz/2026/rules/2026-Ketchup_House-ENv1.pdf); where a year is given, from
the rules of that year ([2022](http://roboticday.org/2022/rules/2022-Ketchup_House-ENv1.pdf),
[2024](https://robotickyden.cz/2024/rules/2024-Ketchup_House-ENv1.pdf)), "FAQ" being the
organisers' answers of [2019](http://robotickyden.cz/2019/2019-faq_cz/) and
[2025](https://robotickyden.cz/2025/faq-2025/). **The whole document is still to be read and every
line checked against it.**

## What the rules ask

| rule | value |
|---|---|
| field | a grid of 7 × 7 lines about 20 cm apart, black on white, a line about 1.5 cm wide |
| around it | about 30 cm of free mat; a robot that leaves the mat must not be put back |
| start | robots at A4 and G4, the cans are laid out after that |
| cans at the start | 7: D3, D5 and five random places in columns C, D and E |
| new cans | a taken random can is replaced once both robots are at least a square away; 12 in all |
| can | about 55 mm across, 75 mm high, 165 g |
| match | 3 minutes |
| what counts | a can that touches the home line and lies outside the robot's outline |
| free cans | a can must be quite free at the end, not held by a magnet or a tape (FAQ) |
| a dropped can | stays where it is, nobody puts it back (FAQ 2025) |
| robot's size | 30 × 30 cm at most, at least 1.5 times as high as a can |
| robot's body | solid, not "mostly see-through", so that the opponent can see it |
| on its own | no connection from outside, the start included; started by hand at the referee's signal |
| emergency switch | on the top side; it switches all movement off |
| using it early | the match is lost (2024) |
| the opponent | must not be hit in the direction of movement; head to head both stop or turn away, otherwise the right has priority (2022) |
| touching the opponent | the robot must not push; it stops and backs away (FAQ) |

## What we ask

It holds for every version. The beeper, the lights and the beacon belong to them all: a forklift has
them.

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
| size | the longest version 29.7 × 20.5 cm, the highest 27.2 cm, lift down | from the model |
