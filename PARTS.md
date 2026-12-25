<div align="center">

# The parts

**The parts chosen, and what each is for.**

↑ [VZV](README.md)

</div>

---

All three versions share one base; only the eyes and the computer differ. Prices are rough and were
looked up at the shops named; dollars are counted at 22 CZK, euros at 25 CZK.

## The base, the same in all versions

### The board

| part | for | price | from |
|---|---|---|---|
| STM32H562VGT6 | the controller | $4.80 | [TME](https://www.tme.com/us/en-us/details/stm32h562vgt6/st-microcontrollers/stmicroelectronics/) |
| 3 × DRV8874 | the motors' drivers; bear a blocked motor | $0.62–1.17 each | [TI](https://www.ti.com/lit/ds/symlink/drv8874.pdf), [LCSC](https://www.lcsc.com/product-detail/C1855818.html) |
| BQ41Z50 | protects, balances and measures the two cells | $6–7.50 | [TI](https://www.ti.com/product/BQ41Z50), [prices](https://www.flux.ai/adrian95/bq41z50rsnr.md) |
| 2 × LM62460 | 5 V for the servo and the lights, 3.3 V for the board; 6 A each, from 3 V up | open | [TI](https://www.ti.com/product/LM62460) |
| LSM6DSV16X | gyroscope | open | ST DS13510 |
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

**Nothing special is asked of the motors.** At 0.1 g with two cans each gives about 0.07 Nm
([`calc/`](calc/RESULTS.md)). The shop states 0.0098 to 0.88 Nm for the whole row, not for this
gear, so the pull is still to be measured.

### Battery

| part | for | price | from |
|---|---|---|---|
| 2 × LiFePO4 32700, 6 Ah, in series | 6.4 V, 38 Wh | 180 CZK | [Mivvy](https://www.mivvyenergy.cz/en/lifepo4-cells), "from 89 CZK" |
| charger for two LiFePO4 cells, 7.3 V | bought ready made, outside the robot | open | |
| connector for the charger | on the right side of the body | open | |

With everything at its most and the cells nearly empty the big version takes about 16 A, the others
8 A ([`calc/`](calc/RESULTS.md)). Shops give cells of this size 18 A for good; the chosen cell's own
sheet is still to be read.

### Buttons

| part | for | price | from |
|---|---|---|---|
| button 8 × 8 mm that stays pressed, two changeover contacts, red cap | stop | open | [the kind](https://www.swiclick.com/product/6pin-8mmx8mm-miniature-self-locking-switch/) |
| button 8 × 8 mm, green cap | start | open | |

The stop button can be this small because no motor current runs through it, only the signal that
keeps the drivers awake. Pressed, it breaks both contacts. It is rated 0.1 A at 30 V.

### Lights and sound

| part | for | price | from |
|---|---|---|---|
| beeper with its own tone | on while the robot goes backwards | open | |
| blue LED behind a slit and a lens | a stripe on the floor behind the robot | open | |
| white LED | the headlights | open | |
| ring of orange LEDs on one wire, under a clear cap | the beacon on the roof | open | |

LEDs, not lasers: people and other robots' cameras are around. The stripe falls about 50 cm behind
the robot, set by its tilt. On a real truck the spot falls some 2.5 to 5 m away; here that would be
out of the field.

### The body

Printed from PETG, with two steel blocks 50 × 20 × 40 mm at the back, 312 g each, against the weight
of the cans. All of it is in [`model/`](model/README.md).

## What each version adds

| part | for | price | from |
|---|---|---|---|
| **the big one** | | | |
| Radxa ROCK 5T, 8 GB | the computer | 4 200–6 900 CZK | [Radxa](https://docs.radxa.com/en/rock5/rock5t/getting-started/interface-usage/mipi-csi) |
| cooler with a fan | for the ROCK | 310 CZK | [AliExpress](https://www.aliexpress.com/item/1005009930676090.html) |
| TPS61288 | 12 V for the ROCK from the two cells, 36 W at most | open | [TI](https://www.ti.com/product/TPS61288) |
| 2 × USB camera, 2 Mpx, 120°, 38 × 38 mm | forward, on the lift | 1 700–3 000 CZK | [Arducam IMX291](https://rpishop.cz/usb-kamerove-moduly/2920-arducam-kamerovy-modul-2mp-imx291-120-usb-20-s-mikrofony.html) |
| 2 × CSI camera OV5647, 120° | backward, on the roof | 270–650 CZK | [eBay](https://www.ebay.com/itm/116006800180) |
| 2 × flat cable Radxa AC008 | for the CSI cameras | 100 CZK | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/cables-and-adapters/ffc/radxa-camera-fpc-cable-for-camera-8m-219-with-rock-5) |
| 1 × VL53L0X module | what is higher than a can, in front | 60 CZK | |
| **the middle one** | | | |
| 8 × VL53L8CX module | lasers of 64 zones around the roof | 2 640 CZK | [AliExpress](https://www.aliexpress.us/item/3256808954202508.html) |
| **the cheap one** | | | |
| 12 × VL53L0X module | 8 more low, 4 high | 705 CZK | |

## What they cost

| | base, the priced parts | what it adds | about, with the rest |
|---|---|---|---|
| cheap | 1 920 CZK | 705 CZK | **3 600 CZK** |
| middle | 1 920 CZK | 2 640 CZK | **5 500 CZK** |
| big | 1 920 CZK | 6 640–11 020 CZK | **10 000–14 000 CZK** |

The rest is an estimate: the board and its small parts, the supplies, the gyroscope, the printing,
the steel and everything marked open. The charger and the postage are not in it.
