<div align="center">

# Status

**Concept 0.1:** the mechanics modelled, the board's circuit worked out, the programs described, a
match simulated; nothing built.

↑ [NIC-VZV](README.md)

</div>

---

## What is closed

- the form: a fixed fork with two rails, a screw lift, two driven front wheels, a steered double
  wheel at the back ([`PRINCIPLE.md`](PRINCIPLE.md)),
- one size and one base for the three forklifts: chassis, body, lift, two cells, one board, one
  program for the STM32,
- beside them the cheapest version, a robot of its own that only pushes
  ([`cheapest/`](cheapest/README.md)),
- the models: 2.2 kg the expensive one, 2.0 kg the other two, 0.7 kg the cheapest; a quick check,
  with the forklifts' lift and rear wheel moved, found no parts in each other's way
  ([`model/`](model/README.md)),
- the main parts, the battery and its protection among them ([`PARTS.md`](PARTS.md)),
- the pins of the STM32 and the logic of the board ([`board/`](board/README.md)),
- its circuit, every part and every wire, held by a script ([`board/BOARD.md`](board/BOARD.md)),
- what the programs do ([`program/`](program/README.md)),
- how many cans a match gives on paper ([`sim/`](sim/sim.py)),
- what the rules of 2026 ask, read whole ([`REQUIREMENTS.md`](REQUIREMENTS.md)).

## What is open

- **Whether the three forklifts keep their lift.** Only pushing is quicker on a flat floor and saves
  the lift with its motor and switches; but a pushed can stops at a step in the floor which a lifted
  one passes over. The cheapest version is to show it. Until then their model stays.
- **The cheapest version:** what its page lists ([`cheapest/`](cheapest/README.md#open)).
- **The can:** the diameter of its body and of its rim, measured on a real one. The rails have about
  1 mm on each side. Whether it has a paper label or is shiny decides how the lasers see it.
- **What the rules want and the model does not have:** a free place of 10 × 7 cm for a sticker on
  the top side, a cab that is not see-through, rails without sharp ends. Whether the small stop
  button is big enough for the referee. The numbers are in
  [`REQUIREMENTS.md`](REQUIREMENTS.md#the-robot).
- **A fork that can be changed:** in the model it is one piece with the lift's carriage. As a part
  of its own, held by screws, it could give way to a blade or a scoop, and the same robot could
  enter other contests; by its size it fits most of them
  ([`REQUIREMENTS.md`](REQUIREMENTS.md#the-sizes-in-all-the-contests)).
- **The board:** its drawing; the kind of cells written into the battery's protection; how long the
  cells bear more than 15 A; and what else its page lists
  ([`board/BOARD.md`](board/BOARD.md#open)).
- **The main switch:** its type and its place on the body.
- **The wires in the body** and the fuse at the cells are not in the model.
- **The third switch of the lift** at 10 mm is in the logic, not yet in the model.
- **The board's size:** 126 × 40 mm is an estimate until it is drawn.
- **The motors' and the servo's data** come from shops; no maker's datasheet was found.
- **The lights and the beacon:** their LEDs. The beeper is not in the model.
- **The charger and its connector:** the type.
- **The hood:** what holds it and the cab is not in the model. It comes off when the wireless module
  is pulled out before a match.
- **The ROCK's antenna:** whether it comes with the board, whether its wire reaches the cab, and
  whether one is enough; the ROCK has two connectors for them.
- **The eyes of the two cheaper versions:** whether the single rangefinders see the floor in place
  of a can, and how dark the black lines are for the lasers.

## What awaits measurement

- two CSI cameras of one kind running together on the ROCK 5T,
- the time of the network for one picture,
- the pull and the blocked current of the motors, the blocked current of the servo,
- the braking at which the robot really tips,
- what the robot's own parts hide from the cameras.

## What anyone can check

```
python3 calc/circuit.py
python3 calc/sums.py
python3 calc/cost.py
python3 calc/eyes.py
python3 calc/push.py
python3 sim/sim.py
python3 sim/push.py
```

They need Python 3 and nothing else.
