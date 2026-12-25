<div align="center">

# The board: its logic

**What the STM32 reads, what it drives, and what happens when something goes wrong.**

↑ [NIC-VZV](../README.md)

</div>

---

One board of our own, about 126 × 40 mm, the same in all three versions. It carries the STM32, the
three motor drivers, the gyroscope, the battery's protection and the supplies. A version only leaves
some parts and connectors empty. This page covers its logic; every part and every wire of it is in
[`BOARD.md`](BOARD.md).

## One program, with or without a computer

**The STM32 can play the whole match alone.** In the cheap and the middle version it does. In the
expensive one the ROCK 5T sees more and plans better, so it gives the orders and the STM32 carries
them out. The program is the same: when frames from a ROCK come, it obeys them; when none come, it
decides by its own eyes.

| | ROCK 5T, only the expensive one | STM32H562VGT6 |
|---|---|---|
| job | sees and decides | moves and guards; without a ROCK also decides |
| inputs | 4 cameras, stop button (contact 1) | 16 line sensors, rangefinders or lasers, gyroscope, 4 switches, battery, start button |
| outputs | orders to the STM32 | 2 drive motors, lift motor, rear steering servo, lights, beeper |
| pace | tens of milliseconds | 0.1 to 1 ms |

The ROCK gives a whole step, for example "forward two crossings". The STM32 carries it out alone,
follows the line, counts the crossings and reports back. A delay in the ROCK or on the link
therefore cannot throw the robot off the line.

## Blocks

    4 cameras, stop -----> ROCK 5T <---- UART ---> STM32 --+--> driver --> left motor
                           only the expensive one    ^     +--> driver --> right motor
                                                     |     +--> driver --> lift motor
    16 line sensors, rangefinders or lasers,         |     +--> 3.3/5 V --> steering servo
    gyroscope, start, 4 switches, battery -----------+
    wireless module, where no ROCK is <--- UART -----+

    drive enable: STM32 --> stop, contact 2 (closed) --> 3 drivers awake + the servo's 5 V on

A pressed stop button opens contact 2. The drivers and the servo's supply go off without any
program. A pull-down resistor holds them off when a wire breaks or the STM32 is not running.

## Pins of the STM32 (LQFP100)

The chip is the STM32H562VGT6. The board uses all of its 80 I/O pins: 69 in every version and 11 on
the connector for the eyes. Each one is checked against ST's datasheet DS14258 Rev 6, tables 14 to
16 (the package's pins and their functions).

| function | pins | count | peripheral |
|---|---|---|---|
| line sensors, 16 analog | PC0–PC3, PA0–PA7, PC4, PC5, PB0, PB1 | 16 | ADC1, ADC2 |
| speed: left, right, lift | PA8, PA9, PA10 | 3 | TIM1 CH1–CH3 |
| direction: left, right, lift | PD0, PD1, PD2 | 3 | output |
| drive enable | PD3 | 1 | output, through the stop button |
| encoder left, not fitted | PD12, PD13 | 2 | TIM4 CH1, CH2 |
| encoder right, not fitted | PC6, PC7 | 2 | TIM3 CH1, CH2 |
| steering servo | PB10 | 1 | TIM2 CH3, through a 3.3/5 V translator |
| stop sensed behind the button | PE0 | 1 | interrupt 0 |
| fault: left, right, lift | PE2, PE3, PE4 | 3 | interrupt 2, 3, 4 |
| gyroscope, data ready | PE5 | 1 | interrupt 5 |
| battery protection, alert | PE6 | 1 | interrupt 6 |
| lift: down, driving height, up | PE7, PE8, PE9 | 3 | interrupt 7, 8, 9 |
| can in the fork | PE10 | 1 | interrupt 10 |
| rangefinders, common interrupt | PE11 | 1 | interrupt 11 |
| start button | PC13 | 1 | interrupt 13 |
| gyroscope LSM6DSV16X | PB12, PB13, PB14, PB15 | 4 | SPI2 |
| battery protection BQ41Z50 | PB6, PB7 | 2 | I2C1 |
| rangefinders VL53L0X | PB8, PB9 | 2 | I2C4 |
| switching on the first five of them | PD4, PD7, PD11, PD14, PD15 | 5 | output |
| link to the ROCK | PD5, PD6 | 2 | USART2 |
| wireless module | PD8, PD9 | 2 | USART3 |
| USB for service from a PC | PA11, PA12 | 2 | USB |
| programming and trace | PA13, PA14, PB3 | 3 | SWD, SWO |
| beeper, blue stripe, headlights | PH0, PH1, PD10 | 3 | output |
| beacon | PC8 | 1 | TIM8 CH3, through the translator |
| status light on the board | PB2 | 1 | output |
| the 12 V of the ROCK on | PC14 | 1 | output |
| the lights of the line sensors on | PC15 | 1 | output |

- The number of a pin that interrupts is the number of its interrupt, and every one has a line of
  its own.
- The gyroscope, the battery and the rangefinders each have a bus of their own, so a slow answer
  from one does not hold the others.
- No crystal: the chip runs from its own oscillators, and its clock recovery system keeps the USB's
  clock right by the computer's own frames (DS14258). The crystal's pins, PH0 and PH1, are plain
  outputs.

### The eyes

One connector with 11 pins of the chip serves all versions:

| pins | cheap | middle | expensive |
|---|---|---|---|
| PC10, PC11, PC12 | switching on 3 rangefinders | the lasers' bus, SPI3 | free |
| PE12–PE15, PC9, PA15, PB4, PB5 | switching on 8 rangefinders | selects of 8 × VL53L8CX | free |

The four low rangefinders of the base and the high one in front hang on the first five wires in all
versions; the middle one leaves the high one out.

## What runs when

| pace | work |
|---|---|
| 10 kHz | read the 16 line sensors; note the time when each one meets a line |
| 1 kHz | speed of both wheels, line following, limits of acceleration |
| 50 Hz | new angle for the servo |
| 100 Hz | report to the ROCK or to the wireless module, whichever is there |
| 15 to 30 Hz | read the rangefinders or the lasers |
| 10 Hz | battery: cells, current, temperature |
| at once | stop, driver fault, lift switches |

At 0.44 m/s the 15 mm line passes under a sensor in 34 ms, which is 341 samples.

## Driving

- **Two front motors, no differential.** For a speed `v` and a turning rate `w` the wheels run at
  `v - 88 mm * w` and `v + 88 mm * w` (the wheels are 176 mm apart).
- **The double wheel at the back** is set to `atan(107 mm * w / v)`, 107 mm being the distance
  between the axles.
- **Turn on the spot:** stop, double wheel to 90 degrees, wait for it, then the wheels turn against
  each other. The gyroscope measures the turn, the lines correct it.
- **Crossing:** the front, side and rear sensors meet the cross line one after another. Their times
  give the position and the heading.
- **Speed without encoders:** the voltage of the battery is known, so the program sets the motor's
  voltage for the speed it wants. The four side sensors stand 16 mm apart one behind the other: the
  times in which a cross line passes them show the true speed at every line and correct the setting.
  Encoders can be added later, their pins and connectors are kept.
- **Braking** is held to 0.2 g, about 5 cm from full speed, so that lifted cans do not tip the
  robot. The masses behind this number are estimates.

## Lift

- Up or down until the wanted switch: down, driving height (about 10 mm) or up (65 mm). A time limit
  stops the motor when the switch does not come.
- The driver limits the current. When the limit is reached, the fault pin tells the STM32 that the
  lift is stuck.
- With cans the robot drives only when they are off the floor.

## The link

**A serial line (UART): two wires and ground** between the board and the 40-pin header of the
[ROCK 5T](https://docs.radxa.com/en/rock5/rock5t), 3.3 V on both sides, 1.5 Mbit/s. DMA moves the
data on both ends, so it costs hardly any computing. The usual report of about 64 B takes 0.4 ms,
the longest frame 3.4 ms. One frame for everything, both ways:

| field | size | meaning |
|---|---|---|
| kind | 1 B | what the data are |
| number | 1 B | rises by one; the answer carries the same number |
| length | 2 B | bytes of data |
| data | 0 to 512 B | |

| kind | direction | data |
|---|---|---|
| step | to the STM32 | forward n crossings, turn by an angle, lift up or down, stop |
| drive | to the STM32, only from a phone | speed and rate of turning; it holds for 200 ms |
| setting | both | a number of a setting and its value |
| state | from the STM32 | step done or running, position, lift, battery, faults |
| samples | from the STM32 | raw sensors, for tuning |

The ROCK sends at least one frame every 50 ms. After 200 ms of silence the STM32 brakes. When the
ROCK stays silent, it goes on alone by its rangefinders: it brings home the cans it carries and then
plays as the cheap version does, with fewer eyes.

## Wireless

For tuning without a cable and for driving from a phone at a show. **Never in a match:** the
[rules](../REQUIREMENTS.md#what-the-rules-ask) allow no connection from outside.

**Every robot has one Wi-Fi and one antenna:**

| | cheap, middle | expensive |
|---|---|---|
| Wi-Fi | a module plugged into our board | the ROCK 5T's own ([Radxa](https://docs.radxa.com/en/rock5/rock5t/getting-started/introduction)) |
| the antenna goes into | the module | the ROCK, one of its two connectors ([CNX Software](https://www.cnx-software.com/2025/02/10/radxa-rock-5t-sbc-packs-rock-5-itx-mini-itx-motherboards-features-onto-a-110x80mm-pcb/)) |
| the phone gets | what the board knows | the same, and the pictures with what was found in them |
| before a match | the module is pulled out | it is switched off |

- **The module** with an ESP32-C3 gets 5 V and a serial line of its own. It carries the same frames
  as [the link](#the-link) between the STM32 and the phone and decides nothing.
- **The ROCK** hands the frames on between the phone and the STM32, by the same link as its own
  orders. When it falls silent, the phone sees nothing.
- **The socket** is in the middle of our board. Without a ROCK the 60 mm between the board and the
  hood are free, under a ROCK it stays empty. The hood has to come off to pull the module out.
- **The antenna** is stuck inside the cab, halfway up its right rear post, in every version. Around
  it is plastic; the motors, the lift and the cells are farther away. Its wire goes through the hole
  in the hood. From the module it takes about 17 cm by the model; the wire has 27 cm, so the hood
  can be lifted.
- **The phone needs only a browser.** The robot joins a Wi-Fi network it knows, for example the
  phone's own. When the module finds none, it makes one, with a password.
- **Driving from the phone:** after 200 ms of silence the robot brakes and stays standing; it does
  not go on alone, even when it is the ROCK that fell silent. The stop is the button on the roof,
  not the phone.
- **After a start by the button** the STM32 takes no orders from the module and no *drive* from the
  ROCK.

## States

| state | drivers | leaves when |
|---|---|---|
| start | asleep | sensors, gyroscope and battery answer |
| ready | awake, standing | a step comes, from the ROCK, its own plan or a phone |
| moving | awake | the step is done |
| stopped | asleep | the button is released **and** a new start comes, from the button or the ROCK |
| fault | asleep | the cause is gone and a new start comes |

| event | what the STM32 does |
|---|---|
| stop pressed | the drivers are already off; it forgets the step |
| ROCK silent for 200 ms | brakes, then goes on alone |
| phone, or the ROCK between them, silent for 200 ms while the phone drives | brakes and stays standing |
| driver fault | stops that motor, reports which one |
| pushing against something | stops, backs away one crossing, reports |
| line lost | brakes, reports the last good crossing |
| battery low | reports; at the lower limit finishes the step and stops |

## The parts and how they are connected

| part | setting | source |
|---|---|---|
| 3 × DRV8874 | speed on EN, direction on PH (PMODE low); current limit 1.5 A by 4.87 kΩ on IPROPI with VREF 3.3 V | TI DRV8874 datasheet |
| BQ41Z50 | 2 LiFePO4 cells; protection, balancing and the count of charge in one chip. It switches the cells off at 2.8 V each. At the very first start a charger has to be in; then the STM32 writes [its settings](BOARD.md#the-settings-of-u1) | TI SLUSFB5A, 7.2.1 |
| 2 × LM62460 | 5 V and 3.3 V. The chip needs 0.45 V more at its input than it gives (typical), so the 5 V holds down to the 5.6 V at which the cells are switched off | TI SNVSBZ4A, 7.8 |
| TPS61288 | only the expensive version: 12 V for the ROCK, 2.2 µH, 500 kHz. At 36 W and 5.6 V from the cells its switch sees 8.5 A at the peak; its limit is at least 12 A. The 12 V goes to the pins 12V and GND meant for the ROCK's PoE module, for its power jack faces a cell and no plug fits there | TI TPS61288 datasheet, 7.3 and 7.5; [ROCK 5T schematic 1.2](https://dl.radxa.com/rock5/5t/docs/hw/radxa_rock5t_schematic_v1.2_20250109.pdf), sheet 35 |
| LSM6DSV16X | SPI, its interrupt on PE5 | ST DS13510 Rev 4 |
| servo MG90S | 5 V, at least 2 A, switched by the stop button; the signal through a translator to 5 V | no maker's sheet in hand |
| stop button | two contacts, both closed when released; only small currents flow through it | |
| main switch | a small one: it only tells the BQ41Z50 to switch the cells on. A charger does the same by itself, so the robot charges either way | TI SLUUCP8B |
| module XIAO ESP32C3 | not with a ROCK. Plugged in by two rows of 7 pins; used are 5V, through a diode as Seeed asks, GND, D2 as RX on PD8 and D3 as TX on PD9, 3.3 V levels. Its pin TX stays free: the chip writes messages there when it starts. It takes 0.335 A at the most, when it sends | [Seeed](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/); [ESP32-C3 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf) v2.5, 3.2 and table 5-7 |

## Beeper and lights

The STM32 knows best when the robot goes backwards, so it switches the beeper and the blue stripe
itself: on just before the wheels turn back, off when they stop. The headlights shine from the
start of the match to its end.

**The orange beacon** on the roof is a ring of LEDs that light one after another, so nothing in it
turns. It runs while the drivers are awake; when it stands still, the robot will not move by
itself. The LEDs hang on one wire and take their colour and order from the program.

A pressed stop button does not switch the lights off.

## Open

- What is open in the circuit is on [its page](BOARD.md#open).
- The LEDs of the lights and the beacon, and the current they take from the 5 V.
- The can's body and rim diameter decide the fork.
- **Line sensors:** they sit 3 mm above the floor, the TCRT5000's best distance is 2.5 mm
  ([Vishay 83760](https://www.vishay.com/en/product/83760/)); whether they catch on the mat's
  joints.
- The motors' pull at this gear and their blocked current; the shops do not state them.
- How long the STM32 waits for the ROCK before it goes on alone.
- **Wireless:** whether the wire of the ROCK's antenna reaches the cab and whether one antenna is
  enough for it; how the hood is held, for it comes off with every pull of the module.
- The times 50 ms and 200 ms and the braking 0.2 g are first values, to be tuned.
