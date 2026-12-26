<div align="center">

# The parts

**The parts chosen, and what each is for.**

↑ [NIC-VZV](README.md)

</div>

---

The three forklifts share one base; only the eyes and the computer differ. The cheapest version is
[a robot of its own](#the-cheapest-one-a-robot-of-its-own). Prices are rough and were looked up at
the shops named; dollars are counted at 22 CZK, euros at 25 CZK.

## The base, the same in all three forklifts

### The board

Every part on it, down to the last resistor, stands with its code at LCSC in
[`board/BOARD.md`](board/BOARD.md); here are the main ones.

| part | for | price | from |
|---|---|---|---|
| STM32H562VGT6 | the controller | $4.80 | [TME](https://www.tme.com/us/en-us/details/stm32h562vgt6/st-microcontrollers/stmicroelectronics/) |
| 3 × DRV8874 | the motors' drivers; bear a blocked motor | $3.03 each | [TI](https://www.ti.com/lit/ds/symlink/drv8874.pdf), [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/DRV8874PWPR/11502339) |
| BQ41Z50 | protects, balances and measures the two cells | $8.68 | [TI](https://www.ti.com/product/BQ41Z50), [LCSC](https://www.lcsc.com/product-detail/C48397778.html) |
| 2 × CSD17576Q5B | the transistors that switch the cells on and off | $1.08 each | [LCSC](https://www.lcsc.com/product-detail/C157569.html) |
| TPS259474L | guards the charger's socket | $1.46 | [LCSC](https://www.lcsc.com/product-detail/C2864845.html) |
| 2 × LM62460 | 5 V for the servo and the lights, 3.3 V for the board; 6 A each, from 3 V up | $4.13 each | [TI](https://www.ti.com/product/LM62460), [LCSC](https://www.lcsc.com/product-detail/C3188408.html) |
| LSM6DSV16X | gyroscope | $2.87 | ST DS13510, [LCSC](https://www.lcsc.com/product-detail/C5267406.html) |
| the small parts | all the rest on the board, without the plugs | $6.40 | LCSC |
| 16 × TCRT5000 | line sensors, on four small strips | 190 CZK | [Vishay](https://www.vishay.com/en/product/83760/) |
| 4 × VL53L0X module | distance close to the robot, one to each side | 235 CZK | |

### Movement

| part | for | price | from |
|---|---|---|---|
| 2 × JGA25-370, 6 V, 170 rpm, metal gears | the front wheels; plain DC motors, no encoder | 340 CZK | [LaskaKit](https://www.laskakit.cz/en/motor-jga25-370-6v-s-prevodovkou-/) |
| 2 × wheel 65 mm with a hub | | 250 CZK | |
| servo MG90S, metal gears | turns the double wheel at the back | 90–320 CZK | [Koptery](https://www.koptery.cz/ostatni/mg90s-micro-servo/) |
| 2 × wheel 32 mm with rubber, 8 mm wide, axle 3 mm, bearing 608 | the double wheel at the back; the bearing carries the weight, not the servo | open | |
| GA12-N20, 6 V, about 600 rpm | the lift | 120 CZK | [LaskaKit](https://www.laskakit.cz/en/ga12-n20-12v-motor-s-prevodovkou/), the price of the 12 V one |
| screw T8, 2 mm a turn, with a nut | the lift | 170 CZK | [DeluxCNC](https://deluxcnc.eu/en/sliding-screws/769-trapezoidal-screw-t82mm.html) |
| 2 × ground rod 6 mm, 178 mm long | guide the lift | open | |
| 4 × small switch | three heights of the lift, a can in the fork | open | |

**Nothing special is asked of the motors.** At 0.1 g with two cans each gives about 0.06 Nm
([`calc/`](calc/RESULTS.md)). The shop states 0.0098 to 0.88 Nm for the whole row, not for this
gear, so the pull is still to be measured.

### Battery

| part | for | price | from |
|---|---|---|---|
| 2 × LiFePO4 cell BYD 4680, 15 Ah, 330 g, in series | 6.4 V, 96 Wh; the counterweight of the cans too | 995 CZK | [akkuteile.de](https://www.akkuteile.de/en/byd-4680-3-2v-3-3v-15000mah-lifepo4-lithium-iron-phosphate-rechargeable-battery-rechargeable_100735_3431), €19.90 each |
| fuse 20 A, a car's blade fuse in a holder | in the wire right at the cells | open | |
| charger for two LiFePO4 cells, 7.3 V, at most 3.9 A | bought ready made, outside the robot; it has to give its voltage without seeing a battery, see [`BOARD.md`](board/BOARD.md#1-the-battery-the-main-switch-the-charger) | open | |
| connector for the charger | on the right side of the body | open | |

**The cells are switched off at 2.8 V each.** Just before that, with everything at its most, the
expensive version takes 14.5 A, the middle one 8.4 A and the cheap one 7.9 A
([`calc/`](calc/RESULTS.md)). The cells give 15 A for good; lower, the same power would need more.
The expensive version has almost no reserve here; the
[FC4680P](https://www.batterydesign.net/byd-fc4680p/) for 45 A has the same size.

The cells have flat ends, so strips are welded on. One stands with its plus up, the other with its
plus down: a strip joins them at the top and both wires leave at the bottom.

### Buttons

| part | for | price | from |
|---|---|---|---|
| button 8 × 8 mm that stays pressed, two changeover contacts, red cap | stop | open | [the kind](https://www.swiclick.com/product/6pin-8mmx8mm-miniature-self-locking-switch/) |
| button 8 × 8 mm, green cap | start | open | |
| small switch that stays | the main switch | open | |

The stop button can be this small because no motor current runs through it, only the signal that
keeps the drivers awake. Pressed, it breaks both contacts. It is rated 0.1 A at 30 V. The main
switch is small for the same reason: it only tells the battery's protection to switch the
cells on.

### Lights and sound

| part | for | price | from |
|---|---|---|---|
| beeper TMB12A05, 5 V, its own tone | on while the robot goes backwards | with the small parts | |
| blue LED behind a slit and a lens | a stripe on the floor behind the robot | open | |
| white LED | the headlights | open | |
| ring of orange LEDs on one wire, under a clear cap | the beacon on the roof | open | |

LEDs, not lasers: people and other robots' cameras are around. The stripe falls about 50 cm behind
the robot, set by its tilt. On a real truck the spot falls some 2.5 to 5 m away; here that would be
out of the field.

### Wireless

| part | for | price | from |
|---|---|---|---|
| plug-in module Seeed XIAO ESP32C3 | tuning and driving the two cheaper ones from a phone; out in a match | 239 CZK | [Rotorama](https://www.rotorama.cz/product/seeed-studio-xiao-esp32c3) |
| flat antenna 45 × 10 mm, wire 27 cm, IPEX1 | for the module | 19 CZK | [LaskaKit](https://www.laskakit.cz/wifi-45x10mm-antena-2-4g--5db-u-fl--ipex1--konektor/) |
| antenna of the ROCK 5T | the same on the expensive one, by the ROCK's own Wi-Fi | in its package | [Radxa](https://docs.radxa.com/en/rock5/rock5t/getting-started/quick-start) |

Every robot has one Wi-Fi and one antenna; what goes where is on the
[board's page](board/README.md#wireless). An antenna comes with the module too, but its wire is 8 cm
long ([Seeed](https://files.seeedstudio.com/318020748/Res/318020748_M01-0601770R0A_Datasheet.pdf))
and does not reach the cab. Radxa's list of what is in the package calls the board ROCK 5B+, so the
shop has to be asked about the ROCK's antenna.

### The body

Printed from PETG. The cells stand in its rear corners under the hood, so no other weight is needed
against the cans. All of it is in [`model/`](model/README.md).

## What each version adds

| part | for | price | from |
|---|---|---|---|
| **the expensive one** | | | |
| Radxa ROCK 5T, 8 GB | the computer | 4 200–6 900 CZK | [Radxa](https://docs.radxa.com/en/rock5/rock5t/getting-started/interface-usage/mipi-csi) |
| cooler with a fan | for the ROCK | 310 CZK | [AliExpress](https://www.aliexpress.com/item/1005009930676090.html) |
| TPS61288, behind it a second TPS259474L, their small parts | 12 V for the ROCK from the two cells, 36 W at most | $4.41 | [TI](https://www.ti.com/product/TPS61288), [LCSC](https://www.lcsc.com/product-detail/C5219223.html) |
| 2 × USB camera, 2 Mpx, 120°, 38 × 38 mm | forward, on the lift | 1 700–3 000 CZK | [Arducam IMX291](https://rpishop.cz/usb-kamerove-moduly/2920-arducam-kamerovy-modul-2mp-imx291-120-usb-20-s-mikrofony.html) |
| 2 × CSI camera OV5647, 120° | backward, on the roof | 270–650 CZK | [eBay](https://www.ebay.com/itm/116006800180) |
| 2 × flat cable Radxa AC008 | for the CSI cameras | 100 CZK | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/cables-and-adapters/ffc/radxa-camera-fpc-cable-for-camera-8m-219-with-rock-5) |
| 1 × VL53L0X module | what is higher than a can, in front | 60 CZK | |
| **the middle one** | | | |
| 8 × VL53L8CX module | lasers of 64 zones around the roof | 2 640 CZK | [AliExpress](https://www.aliexpress.us/item/3256808954202508.html) |
| **the cheap one** | | | |
| 12 × VL53L0X module | 8 more low, 4 high | 705 CZK | |

## The cheapest one, a robot of its own

Ready modules from a shop, wires and a printed body; what they do together is on
[its page](cheapest/README.md).

| part | for | price | from |
|---|---|---|---|
| Arduino Nano, a clone | the controller | 128 CZK | [LaskaKit](https://www.laskakit.cz/arduino-nano-r3--atmega328p-klon--nepripajene-piny/) |
| 2 × yellow motor 1:48, plastic gears | the two wheels | 38 CZK each | [LaskaKit](https://www.laskakit.cz/tt-motor-s-prevodovkou-plastove-prevody/), its data from [Adafruit](https://www.adafruit.com/product/3777) |
| 2 × wheel 68 × 30 mm made for that motor | | 25 CZK each | [LaskaKit](https://www.laskakit.cz/kolo-s-prevodovanym-motorem/) |
| module with the DRV8833 | the driver of both motors, 1.5 A each | 29 CZK | [PostavRobota](https://www.postavrobota.cz/Driver-pro-2-stejnosmerne-motory-DRV8833-d796.htm), [TI](https://www.ti.com/lit/ds/symlink/drv8833.pdf) SLVSAR1E |
| HC-SR04 | ultrasonic rangefinder, sees the opponent | 38 CZK | [LaskaKit](https://www.laskakit.cz/arduino-ultrazvukovy-meric-vzdalenosti-hc-sr04/) |
| 6 × TCRT5000 on a small board | line sensors | 18 CZK each | [LaskaKit](https://www.laskakit.cz/arduino-infracerveny-senzor-sledovani-cary-s-lm393/) |
| 8 × accumulator AA NiMH LADDA, 2 450 mAh | 7.2 V from six of them; sold in fours | 398 CZK | [IKEA](https://www.ikea.com/cz/en/p/ladda-rechargeable-battery-hr06-aa-1-2v-50504692/) |
| box for six AA cells | | 38 CZK | [LaskaKit](https://www.laskakit.cz/bateriovy-box-6xaa-s-konektorem/) |
| PETG, about 275 g | the printed body | 80 CZK | an estimate |
| glass marble 16 mm, two buttons, main switch, wires, a small board to solder on | | 100 CZK | an estimate |

## What they cost

| | base, the priced parts | what it adds | about, with the rest |
|---|---|---|---|
| cheapest | – | 1 045 CZK | **1 000 CZK** |
| cheap | 3 350–3 580 CZK | 705 CZK | **5 000 CZK** |
| middle | 3 350–3 580 CZK | 2 640 CZK | **7 000 CZK** |
| expensive | 3 350–3 580 CZK | 6 735–11 115 CZK | **11 000–15 500 CZK** |

Added up by [`calc/cost.py`](calc/cost.py). The rest is an estimate of 900 CZK: the bare board, the
plugs, the printing and everything marked open. The charger, the wireless module with its antenna
and the postage are not in it. In the cheapest one all is counted but the charger and the postage;
the accumulators make 398 CZK of it.
