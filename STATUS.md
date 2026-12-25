<div align="center">

# Status

**Concept 0.1:** the mechanics modelled, the logic and the programs described, a match simulated;
nothing built.

↑ [VZV](README.md)

</div>

---

## What is closed

- the form: a fixed fork with two rails, a screw lift, two driven front wheels, a steered rear wheel
  ([`PRINCIPLE.md`](PRINCIPLE.md)),
- the model: 46 bodies, 2.78 kg, nothing collides at any height of the lift or angle of the rear
  wheel ([`model/`](model/README.md)),
- the main parts ([`PARTS.md`](PARTS.md)),
- the pins of the STM32 and the logic of the board ([`board/`](board/README.md)),
- what the two programs do ([`program/`](program/README.md)),
- how many cans a match gives on paper ([`sim/`](sim/sim.py)).

## What is open

- **The can:** the diameter of its body and of its rim, measured on a real one. The rails have about
  1 mm on each side.
- **The rules:** the whole document, above all the home lines, the end of a match and the opponent's
  cans.
- **The cab** is mostly open and the rules want a solid body; it may have to be closed.
- **The power side of the board:** battery protection, the supplies, its circuit.
- **The third switch of the lift** at 10 mm is in the logic, not yet in the model.
- **The line sensors:** 6 mm above the floor is too high, the part sees best at 2.5 mm.
- **The board's size:** 120 × 28 mm is an estimate until it is drawn.
- **The motors' and the servo's data** come from shops; no maker's datasheet was found.
- **The beeper and the lights** are not in the model, and the STM32 needs three more pins for them
  ([`board/`](board/README.md#open)).
- **The middle version** ([`middle/`](middle/README.md)) is only an idea on paper.
- **The cheap version** ([`cheap/`](cheap/README.md)) is only an idea on paper; first its
  rangefinders have to be tried.

## What awaits measurement

- two CSI cameras of one kind running together on the ROCK 5T,
- the time of the network for one picture,
- the blocked current of the motors and of the servo,
- the braking at which the robot really tips,
- what the robot's own parts hide from the cameras.

## What anyone can check

```
python3 calc/sums.py
python3 calc/ring.py
python3 calc/eyes.py
python3 sim/sim.py
python3 sim/sim.py --cheap 0.3
```

They need Python 3 and nothing else.
