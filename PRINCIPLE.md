<div align="center">

# The principle

**How VZV works: what it sees, how it decides, how it moves.**

↑ [NIC-VZV](README.md)

</div>

---

## In one paragraph

VZV is a small forklift. It drives along the lines, crossing by crossing, keeps a map of the field
and picks the cans worth the drive. The fork slides around a can, two rails lift it under its top
rim, and it holds two cans one behind the other. Nothing grips, so nothing has to close, and the
cans are put down by lowering the fork.

## One robot, three prices

**The chassis, the body, the wheels, the lift, the battery, the board and its program are the same
in all versions.** They differ in what they see by and who decides, and that makes the price:

| | cheap | middle | expensive |
|---|---|---|---|
| sees by | 16 rangefinders | 8 lasers of 64 zones, 4 rangefinders | 4 cameras, 5 rangefinders |
| decides | the STM32 | the STM32 | ROCK 5T |
| more in | [`cheap/`](cheap/README.md) | [`middle/`](middle/README.md) | this page |

This page is about these three. Dirt Cheap, the cheapest version, is another robot, which only
pushes the cans; it has [a page of its own](cheapest/README.md).

```
the expensive one only:
4 cameras, stop -----> ROCK 5T <---- UART ---> STM32 --+--> driver --> left wheel
                       sees and                moves   +--> driver --> right wheel
                       decides                 and     +--> driver --> lift
                                               guards  +--> servo ---> rear wheel
16 line sensors, eyes of the version, gyroscope, ^
start, stop, 4 switches, battery ----------------+
```

- **The controller (STM32H562)** keeps to the line, runs the motors and guards the robot. It is on
  our own board, in [`board/`](board/README.md). Without a computer it also plans.
- **The computer (ROCK 5T)** of the expensive one finds the cans, plans and gives whole steps:
  "forward two crossings". The controller carries a step out alone and answers when it is done. Its
  program is in [`program/`](program/README.md).
- **Wi-Fi** lets a phone see the values and drive the robot, for tuning and for shows, never in a
  match. The expensive one uses the ROCK's, the others a module plugged into the board; see
  [`board/`](board/README.md#wireless).

A delay in the computer costs time, never the line. When it falls silent, the controller goes on
alone.

## Where it is

1. **The line sensors:** 5 in front, 3 at the back, 4 on each side. The front and back ones keep the
   robot on its line. Every cross line passes under them one after another; the times give the place
   along the line and the heading. The side ones see a line beside the robot and help when turning.
2. **Between two crossings** the robot knows its speed from the times of the last line and the
   voltage it gives the motors. The next line corrects it.
3. **The gyroscope** measures a turn, the lines correct it.
4. **The cameras or the lasers** see lines around the robot and check the whole; the rangefinders of
   the cheap one do not see them.

## What the expensive one sees

Two cameras look back from the roof, two look forward from the top of the lift and go up with it, so
that raised cans do not hide the view. Each sees 120 degrees across the diagonal; together they
leave no gap around the robot. That is computed from their angles alone; what the robot's own parts
hide is not in it.

Five rangefinders measure where the cameras are weak, close to the robot: front low, front high,
left, right and back.

## How it moves

- **Two front wheels, each with its own plain DC motor.** In a bend they turn at different speeds,
  so no differential gear is needed.
- **A double wheel at the back,** two small wheels with rubber tyres side by side on one pivot,
  turned by one servo. It is not driven. Each of the two turns freely: when the servo turns them on
  a standing robot they roll against each other, and in a turn on the spot neither slides.
- **On the spot:** the double wheel turns to 90 degrees, then the front wheels run against each
  other.

## How it lifts

A motor turns a screw, the screw moves the carriage with the fork; in the expensive one the front
cameras go up with it. The screw holds the load by itself. Three switches mark the heights:

| height | for |
|---|---|
| down | sliding around a can, putting it down |
| about 10 mm | driving with cans |
| 65 mm | room under the cans, for tests |

**Driving low is what makes the robot quick.** A full lift takes 3.25 s each way, 10 mm half a
second. A trip for two cans has four moves of the lift, so it saves 11 s.

## The sums

[`calc/sums.py`](calc/sums.py) gives the numbers on these pages, its output is in
[`calc/RESULTS.md`](calc/RESULTS.md). The weights come from the model, printed parts as printed,
and are partly estimates.

| version | cans | lift, mm | mass, kg | tips when braking at | weight on the double wheel |
|---|---|---|---|---|---|
| expensive | 0 | 0 | 2.17 | 0.53 g | 37 % |
| expensive | 1 | 10 | 2.33 | 0.43 g | 29 % |
| expensive | 2 | 10 | 2.50 | 0.29 g | 19 % |
| expensive | 2 | 65 | 2.50 | 0.25 g | 19 % |
| middle | 0 | 0 | 2.03 | 0.55 g | 39 % |
| middle | 1 | 10 | 2.19 | 0.44 g | 31 % |
| middle | 2 | 10 | 2.36 | 0.30 g | 20 % |
| middle | 2 | 65 | 2.36 | 0.26 g | 20 % |
| cheap | 0 | 0 | 1.97 | 0.63 g | 39 % |
| cheap | 1 | 10 | 2.13 | 0.50 g | 31 % |
| cheap | 2 | 10 | 2.30 | 0.33 g | 20 % |
| cheap | 2 | 65 | 2.30 | 0.28 g | 20 % |

- At full speed the robot stops in 5 cm at 0.2 g.
- **The battery is the counterweight,** as on a real electric forklift: its two cells, 660 g, stand
  in the rear corners. The robot carries no dead weight.
- Two cans at 65 mm tip the expensive one at 0.25 g, at 10 mm at 0.29 g. Braking is therefore held
  to 0.2 g, and the robot carries low.
- A 15 mm line passes under a sensor in 34 ms, which is 341 samples.

## How many cans in a match

[`sim/sim.py`](sim/sim.py) plays the match on paper, 100 times for each line of the table, with cans
in random places. "Our times" multiplies every drive, turn and lift: 1.0 is the robot as computed,
1.5 one that needs half as much time again.

| lift, mm | our times | opponent | our cans, mean | fewest | theirs, mean | our last, s |
|---|---|---|---|---|---|---|
| 65 | x 1.0 | none | 12.0 | 12 | 0.0 | 140 |
| 65 | x 1.5 | none | 10.0 | 9 | 0.0 | 170 |
| 10 | x 1.0 | none | 12.0 | 12 | 0.0 | 74 |
| 10 | x 1.5 | none | 12.0 | 12 | 0.0 | 110 |
| 65 | x 1.0 | as quick as ours at best | 6.0 | 6 | 6.0 | 67 |
| 65 | x 1.5 | as quick as ours at best | 5.3 | 4 | 6.7 | 91 |
| 10 | x 1.0 | as quick as ours at best | 8.0 | 8 | 4.0 | 48 |
| 10 | x 1.5 | as quick as ours at best | 6.1 | 6 | 5.9 | 52 |
| 65 | x 1.0 | half as quick | 8.0 | 8 | 4.0 | 92 |
| 65 | x 1.5 | half as quick | 6.0 | 6 | 6.0 | 101 |
| 10 | x 1.0 | half as quick | 8.7 | 8 | 3.3 | 52 |
| 10 | x 1.5 | half as quick | 8.0 | 8 | 4.0 | 72 |

The opponent lifts the full way in all rows.

- **The low lift is worth two cans** against an opponent that drives as well as we do: 8 to 4 in
  place of 6 to 6.
- **Alone it always gets all 12,** except for the slow robot with the full lift.
- **What the simulator leaves out:** the robots do not stand in each other's way, the robot always
  knows where the cans are, none is dropped and none is taken from a home line. A real match will be
  worse, most of all for the two cheaper versions, which see less far.
