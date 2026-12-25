<div align="center">

# The board: its logic

**What the STM32 reads, what it drives, and what happens when something goes wrong.**

↑ [VZV](../README.md)

</div>

---

One board of our own, about 120 × 28 mm, carries the STM32, the three motor drivers, the gyroscope,
the battery's protection and the supplies. This page covers its logic. The power side is chosen, see
[`PARTS.md`](../PARTS.md), its circuit is not drawn yet.

## Who does what

| | ROCK 5T | STM32H523RCT6 |
|---|---|---|
| job | sees and decides | moves and guards |
| inputs | 4 cameras, 5 rangefinders, start button, stop button (contact 1) | 16 line sensors, 2 encoders, gyroscope, 4 switches, battery |
| outputs | orders to the STM32 | 2 drive motors, lift motor, rear steering servo |
| pace | tens of milliseconds | 0.1 to 1 ms |

The ROCK gives a whole step, for example "forward two crossings". The STM32 carries it out alone,
follows the line, counts the crossings and reports back. A delay in the ROCK or on the USB
therefore cannot throw the robot off the line.

## Blocks

    4 cameras ----------+
    5 rangefinders -----+--> ROCK 5T <---- USB ----> STM32 --+--> driver --> left motor
    start, stop --------+                              ^     +--> driver --> right motor
                                                       |     +--> driver --> lift motor
    16 line sensors, 2 encoders, gyroscope,            |     +--> 3.3/5 V --> steering servo
    4 switches, battery protection --------------------+

    drive enable: STM32 --> stop, contact 2 (closed) --> 3 drivers awake + the servo's 5 V on

A pressed stop button opens contact 2. The drivers and the servo's supply go off without any
program. A pull-down resistor holds them off when a wire breaks or the STM32 is not running.

## Pins of the STM32 (LQFP64)

All 49 I/O pins are used. Each one is checked by a script against ST's datasheet DS14540 Rev 3,
tables 13 to 15 (the package's pins and their functions).

| function | pins | count | peripheral |
|---|---|---|---|
| line sensors, 16 analog | PC0–PC3, PA0–PA7, PC4, PC5, PB0, PB1 | 16 | ADC1, ADC2 |
| speed: left, right, lift | PA8, PA9, PA10 | 3 | TIM1 CH1–CH3 |
| direction: left, right, lift | PC8, PC9, PC10 | 3 | output |
| fault: left, right, lift | PC12, PD2, PB4 | 3 | interrupt 12, 2, 4 |
| drive enable | PC11 | 1 | output, through the stop button |
| stop sensed behind the button | PH0 | 1 | interrupt 0 |
| encoder left | PA15, PB3 | 2 | TIM2 CH1, CH2 |
| encoder right | PC6, PC7 | 2 | TIM3 CH1, CH2 |
| steering servo | PB8 | 1 | TIM4 CH3, through a 3.3/5 V translator |
| lift down, lift up, can in fork | PC13, PC14, PC15 | 3 | interrupt 13, 14, 15 |
| lift at the driving height | PH1 | 1 | interrupt 1 |
| gyroscope LSM6DSV16X | PB12, PB13, PB14, PB15 | 4 | SPI2 |
| gyroscope, data ready | PB5 | 1 | interrupt 5 |
| battery protection BQ76922 | PB6, PB7 | 2 | I2C1 |
| battery protection, alert | PB10 | 1 | interrupt 10 |
| USB to the ROCK | PA11, PA12 | 2 | USB |
| programming | PA13, PA14 | 2 | SWD |
| status light | PB2 | 1 | output |

- Every interrupt has a line of its own, none is shared.
- The gyroscope and the battery protection are on separate buses, so a slow answer from the battery
  does not hold the steering.
- No crystal: PH0 and PH1 are inputs. The chip runs from its own oscillators, its USB is made for
  that (DS14540, the first page: crystal-less).
- PB3 is used by an encoder, so the trace output (SWO) is not available.

## What runs when

| pace | work |
|---|---|
| 10 kHz | read the 16 line sensors; note the time when each one meets a line |
| 1 kHz | speed of both wheels, line following, limits of acceleration |
| 50 Hz | new angle for the servo |
| 100 Hz | report to the ROCK |
| 10 Hz | battery: cells, current, temperature |
| at once | stop, driver fault, lift switches |

At 0.44 m/s the 15 mm line passes under a sensor in 34 ms, which is 339 samples.

## Driving

- **Two front motors, no differential.** For a speed `v` and a turning rate `w` the wheels run at
  `v - 88 mm * w` and `v + 88 mm * w` (the wheels are 176 mm apart).
- **The rear wheel** is set to `atan(107 mm * w / v)`, 107 mm being the distance between the axles.
- **Turn on the spot:** stop, rear wheel to 90 degrees, wait for it, then the wheels turn against
  each other. The gyroscope measures the turn, the lines correct it.
- **Crossing:** the front, side and rear sensors meet the cross line one after another. Their times
  give the position and the heading; the distance from the encoders starts again from zero.
- **Braking** is held to 0.2 g, about 5 cm from full speed, so that lifted cans do not tip the
  robot. The masses behind this number are estimates.

## Lift

- Up or down until the wanted switch: down, driving height (about 10 mm) or up (65 mm). A time limit
  stops the motor when the switch does not come.
- The driver limits the current. When the limit is reached, the fault pin tells the STM32 that the
  lift is stuck.
- With cans the robot drives only when they are off the floor.

## The link

USB, seen by the ROCK as a serial port. One frame for everything, both ways:

| field | size | meaning |
|---|---|---|
| kind | 1 B | what the data are |
| number | 1 B | rises by one; the answer carries the same number |
| length | 2 B | bytes of data |
| data | 0 to 512 B | |

| kind | direction | data |
|---|---|---|
| step | to the STM32 | forward n crossings, turn by an angle, lift up or down, stop |
| setting | both | a number of a setting and its value |
| state | to the ROCK | step done or running, position, lift, battery, faults |
| samples | to the ROCK | raw sensors, for tuning |

The ROCK sends at least one frame every 50 ms. After 200 ms of silence the STM32 brakes and puts the
drivers to sleep.

## States

| state | drivers | leaves when |
|---|---|---|
| start | asleep | sensors, gyroscope and battery answer |
| ready | awake, standing | a step comes |
| moving | awake | the step is done |
| stopped | asleep | the button is released **and** the ROCK sends a new start |
| fault | asleep | the cause is gone and the ROCK confirms it |

| event | what the STM32 does |
|---|---|
| stop pressed | the drivers are already off; it forgets the step |
| ROCK silent for 200 ms | brakes, then sleep |
| driver fault | stops that motor, reports which one |
| pushing against something | stops, backs away one crossing, reports |
| line lost | brakes, reports the last good crossing |
| battery low | reports; at the lower limit finishes the step and stops |

## The parts and how they are connected

| part | setting | source |
|---|---|---|
| 3 × DRV8874 | speed on EN, direction on PH (PMODE low); current limit 1.5 A by 4.87 kΩ on IPROPI with VREF 3.3 V | TI DRV8874 datasheet |
| BQ76922 | 4 LiFePO4 cells, I2C at 400 kHz; its settings are written once, before the cells are connected, from a supply of 10 to 12 V | TI SLUSE86A |
| LSM6DSV16X | SPI, its interrupt on PB5 | ST DS13510 Rev 4 |
| servo MG90S | 5 V from its own supply of at least 2 A, switched by the stop button; the signal through a translator to 5 V | no maker's sheet in hand |
| stop button | two contacts, both closed when released; only small currents flow through it | |

## Beeper and lights

The STM32 knows best when the robot goes backwards, so it switches the beeper and the blue stripe
itself: on just before the wheels turn back, off when they stop. The headlights shine from the
start of the match to its end. A pressed stop button does not switch the lights off.

That takes three more outputs, and this package has no pin left; see *Open*.

## Open

- **Three pins for the beeper, the blue and the white light.** The STM32H562VGT6 of the cheap
  version has 80 pins in place of 49 and costs about the same.
- The can's body and rim diameter decide the fork.
- **Line sensors:** they sit 6 mm above the floor, the TCRT5000's best distance is 2.5 mm
  ([Vishay 83760](https://www.vishay.com/en/product/83760/)); the current of their lights, the load
  resistors and the influence of the hall's lighting.
- The encoder's pulses per turn; no maker's sheet is in hand.
- The times 50 ms and 200 ms and the braking 0.2 g are first values, to be tuned.
