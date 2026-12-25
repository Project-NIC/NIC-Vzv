<div align="center">

# The parts

**The parts chosen, and what each is for.**

↑ [VZV](README.md)

</div>

---

Prices are rough and were looked up at the shops named; dollars are counted at 22 CZK.

## Sight and decisions

| part | for | price | from |
|---|---|---|---|
| Radxa ROCK 5T, 8 GB | the computer; runs straight from the battery (9 to 20 V) | 4 200–6 900 CZK | [Radxa](https://docs.radxa.com/en/rock5/rock5t/getting-started/interface-usage/mipi-csi) |
| cooler with a fan | for the ROCK | 310 CZK | [AliExpress](https://www.aliexpress.com/item/1005009930676090.html) |
| 2 × USB camera, 2 Mpx, 120°, 38 × 38 mm | forward, on the lift | 1 700–3 000 CZK | [Arducam IMX291](https://rpishop.cz/usb-kamerove-moduly/2920-arducam-kamerovy-modul-2mp-imx291-120-usb-20-s-mikrofony.html) |
| 2 × CSI camera OV5647, 120° | backward, on the roof | 270–650 CZK | [eBay](https://www.ebay.com/itm/116006800180) |
| 2 × flat cable Radxa AC008 | for the CSI cameras | 100 CZK | [TinyTronics](https://www.tinytronics.nl/en/cables-and-connectors/cables-and-adapters/ffc/radxa-camera-fpc-cable-for-camera-8m-219-with-rock-5) |
| 5 × VL53L0X module | distance close to the robot | 300 CZK | |

## The board

| part | for | price | from |
|---|---|---|---|
| STM32H562VGT6 | the controller, the same in all versions | $4.80 | [TME](https://www.tme.com/us/en-us/details/stm32h562vgt6/st-microcontrollers/stmicroelectronics/) |
| 3 × DRV8874 | the motors' drivers; bear a blocked motor | $0.62–1.17 each | [TI](https://www.ti.com/lit/ds/symlink/drv8874.pdf), [LCSC](https://www.lcsc.com/product-detail/C1855818.html) |
| BQ76922 | protects, balances and measures the battery | about $3 | [TI](https://www.ti.com/lit/ds/symlink/bq76922.pdf) |
| LSM6DSV16X | gyroscope | open | ST DS13510 |
| 16 × TCRT5000 | line sensors, on four small strips | 190 CZK | [Vishay](https://www.vishay.com/en/product/83760/) |
| 5 V supply, at least 2 A | the servo | open | |

## Movement

| part | for | price | from |
|---|---|---|---|
| 2 × GA25-370, 12 V, 130 rpm, encoder | the front wheels | 620 CZK | [data of a shop](https://mostelectronic.com/shop/motors-drives-2/dc-motors-motors-drives-2/ga25-370-130rpm-encoder-motor/) |
| 2 × wheel 65 mm with a hub | | 250 CZK | |
| servo MG90S, metal gears | turns the double wheel at the back | 90–320 CZK | [Koptery](https://www.koptery.cz/ostatni/mg90s-micro-servo/) |
| 2 × wheel 32 mm with rubber, 8 mm wide, axle 3 mm, bearing 608 | the double wheel at the back; the bearing carries the weight, not the servo | open | |
| GA12-N20, 12 V, about 600 rpm | the lift | 120 CZK | [LaskaKit](https://www.laskakit.cz/en/ga12-n20-12v-motor-s-prevodovkou/) |
| screw T8, 2 mm a turn, with a nut | the lift | 170 CZK | [DeluxCNC](https://deluxcnc.eu/en/sliding-screws/769-trapezoidal-screw-t82mm.html) |
| 2 × ground rod 6 mm, 178 mm long | guide the lift | open | |
| 4 × small switch | three heights of the lift, a can in the fork | open | |

## Battery

| part | for | price | from |
|---|---|---|---|
| 4 × LiFePO4 26650, 3 300 mAh, in series | 12.8 V, 42 Wh | 630 CZK | [Battery.cz](https://www.battery.cz/nabijeci-prumyslovy-clanek--baterie-26650-3-2v-3300mah/) |
| charger 14.6 V, 1.5 A | outside the robot, about 2.5 h | 980 CZK | [EVERCON](https://eshop.evercon.cz/solarni-baterie/816-nabijecka-pro-lifepo4-baterie-4s-128-v-8594208421320.html) |

## Buttons

| part | for | price | from |
|---|---|---|---|
| button 8 × 8 mm that stays pressed, two changeover contacts, red cap | stop | open | [the kind](https://www.swiclick.com/product/6pin-8mmx8mm-miniature-self-locking-switch/) |
| button 8 × 8 mm, green cap | start | open | |

The stop button can be this small because no motor current runs through it, only the signal that
keeps the drivers awake. Pressed, it breaks both contacts. It is rated 0.1 A at 30 V.

## Lights and sound

In every version, as on a real forklift.

| part | for | price | from |
|---|---|---|---|
| beeper with its own tone | on while the robot goes backwards | open | |
| blue LED behind a slit and a lens | a stripe on the floor behind the robot | open | |
| white LED | the headlights | open | |
| ring of orange LEDs on one wire, under a clear cap | the beacon on the roof | open | |

LEDs, not lasers: people and other robots' cameras are around. The stripe falls about 50 cm behind
the robot, set by its tilt. On a real truck the spot falls some 2.5 to 5 m away; here that would be
out of the field.

## The body

Printed from PETG, with two steel blocks 50 × 20 × 40 mm at the back, 312 g each, against the weight
of the cans. All of it is in [`model/`](model/README.md).

**The whole robot** comes to roughly 10 000–15 000 CZK without postage, the making of the board, its
small parts, the printing, the steel and the parts marked open.
