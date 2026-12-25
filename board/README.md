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

| | ROCK 5T | STM32H562VGT6 |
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

## Pins of the STM32 (LQFP100)

The chip is the STM32H562VGT6, the same in all three versions, so the base of the program is common.
Of its 80 I/O pins this version uses 54. Each one is checked by a script against ST's datasheet
DS14258 Rev 6, tables 14 to 16 (the package's pins and their functions).

| function | pins | count | peripheral |
|---|---|---|---|
| line sensors, 16 analog | PC0–PC3, PA0–PA7, PC4, PC5, PB0, PB1 | 16 | ADC1, ADC2 |
| speed: left, right, lift | PA8, PA9, PA10 | 3 | TIM1 CH1–CH3 |
| direction: left, right, lift | PD0, PD1, PD2 | 3 | output |
| drive enable | PD3 | 1 | output, through the stop button |
| encoder left | PD12, PD13 | 2 | TIM4 CH1, CH2 |
| encoder right | PC6, PC7 | 2 | TIM3 CH1, CH2 |
| steering servo | PB10 | 1 | TIM2 CH3, through a 3.3/5 V translator |
| stop sensed behind the button | PE0 | 1 | interrupt 0 |
| fault: left, right, lift | PE2, PE3, PE4 | 3 | interrupt 2, 3, 4 |
| gyroscope, data ready | PE5 | 1 | interrupt 5 |
| battery protection, alert | PE6 | 1 | interrupt 6 |
| lift: down, driving height, up | PE7, PE8, PE9 | 3 | interrupt 7, 8, 9 |
| can in the fork | PE10 | 1 | interrupt 10 |
| gyroscope LSM6DSV16X | PB12, PB13, PB14, PB15 | 4 | SPI2 |
| battery protection BQ76922 | PB6, PB7 | 2 | I2C1 |
| USB to the ROCK | PA11, PA12 | 2 | USB |
| programming and trace | PA13, PA14, PB3 | 3 | SWD, SWO |
| beeper, blue stripe, headlights | PD8, PD9, PD10 | 3 | output |
| beacon | PB8 | 1 | TIM16 CH1, through the translator |
| status light on the board | PB2 | 1 | output |

- Everything that interrupts is on port E, and the number of the pin is the number of the interrupt.
  Every one has a line of its own.
- The gyroscope and the battery protection are on separate buses, so a slow answer from the battery
  does not hold the steering.
- No crystal: the chip runs from its own oscillators, and its clock recovery system keeps the USB's
  clock right by the computer's own frames (DS14258).

**The smaller versions** leave out the lift, the encoders and the battery protection,
and use free pins for their eyes:

| version | function | pins |
|---|---|---|
| cheap | 16 × VL53L0X: bus | PB6, PB7 (I2C1) |
| | their common interrupt | PE6 |
| | switching each of them on | PC8–PC11, PD4–PD7, PD11, PD14, PD15, PE11–PE15 |
| middle | 8 × VL53L8CX: bus | PC10, PC11, PC12 (SPI3) |
| | their selects | PD11, PD14, PD15, PE11–PE15 |
| | 4 × VL53L0X: bus, interrupt | PB6, PB7 (I2C1), PE6 |
| | switching each of them on | PD4–PD7 |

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
- **The double wheel at the back** is set to `atan(107 mm * w / v)`, 107 mm being the distance
  between the axles.
- **Turn on the spot:** stop, double wheel to 90 degrees, wait for it, then the wheels turn against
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
| LSM6DSV16X | SPI, its interrupt on PE5 | ST DS13510 Rev 4 |
| servo MG90S | 5 V from its own supply of at least 2 A, switched by the stop button; the signal through a translator to 5 V | no maker's sheet in hand |
| stop button | two contacts, both closed when released; only small currents flow through it | |

## Beeper and lights

The STM32 knows best when the robot goes backwards, so it switches the beeper and the blue stripe
itself: on just before the wheels turn back, off when they stop. The headlights shine from the
start of the match to its end.

**The orange beacon** on the roof is a ring of LEDs that light one after another, so nothing in it
turns. It runs while the drivers are awake; when it stands still, the robot will not move by
itself. The LEDs hang on one wire and take their colour and order from the program.

A pressed stop button does not switch the lights off.

## Open

- The parts of the beeper, the lights and the beacon, and the current they take from the 5 V.
- The can's body and rim diameter decide the fork.
- **Line sensors:** they sit 6 mm above the floor, the TCRT5000's best distance is 2.5 mm
  ([Vishay 83760](https://www.vishay.com/en/product/83760/)); the current of their lights, the load
  resistors and the influence of the hall's lighting.
- The encoder's pulses per turn; no maker's sheet is in hand.
- The times 50 ms and 200 ms and the braking 0.2 g are first values, to be tuned.
