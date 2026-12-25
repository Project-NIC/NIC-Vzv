<div align="center">

# The board: its circuit

**Every part of our board and every wire between them, block by block.**

↑ [The board](README.md) · [NIC-VZV](../README.md)

</div>

---

> ⚠️ Worked out on paper from the makers' datasheets. Nothing is simulated, drawn or built.

One board for all three versions; [what each leaves out](#what-each-version-leaves-out). How the
parts work together is on the [board's page](README.md). Here each block has two tables:

- **parts:** the mark on the board, the part, its code at LCSC, what it is for,
- **wires:** the name of a wire and every pin on it, `U1.14 (VCC)` being pin 14 of U1. A resistor, a
  capacitor or a coil stands on two wires, a wire of the same name in two blocks is one wire.

[`calc/circuit.py`](../calc/circuit.py) reads these tables and checks that no pin is forgotten or
used twice, that the pins have the makers' names and that the STM32's agree with the
[board's page](README.md#pins-of-the-stm32-lqfp100). It also computes [the values](#the-values).

The type of the plugs is settled when the board is drawn; here they only have their ways.

## 1. The battery, the main switch, the charger

The cells come in by J1 and go through Q1 and Q2 to `VBAT`, which feeds everything. U1 rules the two
transistors: it cuts the charge when a cell is full, the discharge when one is empty, and both when
the current or the heat is too high. The circuit is TI's for two cells (SLUSFB5A, table 4-1 and
figure 7-1), without a separate transistor for charging cells that are quite empty; Q1 does it.

- **The main switch is a small one.** It only pulls U1's pin PRES to ground; open, both transistors
  are off. No motor current runs through it.
- **A charger switches the battery on by itself:** its voltage turns Q3 on, which does what the main
  switch does. So the robot charges whether it is switched on or not.
- **U2 guards the charger's socket.** It takes 5.2 to 7.8 V and about 4 A, bears a plug wired the
  wrong way round and lets nothing out. The charger therefore sees no battery there and has to give
  its voltage without waiting for one.
- R105 and R106 start right at the pads of R101. The ground of U1 is the minus of the cells, `BAT-`;
  R101 parts it from `GND` by 15 mV at 15 A, U1 bears 300 mV (5.1).

| ref | part | LCSC | for |
|---|---|---|---|
| J1 | XT60PW-M | C98732 | the two cells; the fuse of 20 A sits at them |
| J2 | 6 ways | — | thin leads from the tabs of the cells, and two thermistors |
| J3 | 2 ways | — | the main switch |
| J4 | 2 ways | — | the socket for the charger |
| U1 | TI BQ41Z50RSNR, 4 × 4 mm | C48397778 | protects, balances and measures the cells |
| Q1 | TI CSD17576Q5B, 5 × 6 mm | C157569 | lets the charge in |
| Q2 | TI CSD17576Q5B, 5 × 6 mm | C157569 | lets the current out |
| R101 | 1 mΩ 2 W 50 ppm 2512, YAGEO PA2512FKE7W0R001E | C326570 | measures the current |
| R102–R104 | 100 Ω 0603 | C22775 | the cells' voltages, each lead |
| C101, C102 | 100 nF 50 V X7R 0603 | C14663 | across each cell |
| R105, R106 | 100 Ω 0603 | C22775 | from the measuring resistor |
| C103 | 100 nF 50 V X7R 0603 | C14663 | across them |
| R107, R108 | 5.1 kΩ 0603 | C23186 | to the gates of Q1, Q2 |
| R109, R110 | 10 MΩ 0603 | C114606 | keep Q1, Q2 off |
| C104, C105 | 100 nF 50 V X7R 0603 | C14663 | one after the other across Q1 and Q2 |
| D101 | BAT54HT1G, SOD-323 | C21107 | U1's supply from the cells |
| C106, C107 | 1 µF 50 V X7R 0805 | C28323 | U1's supplies |
| R111 | 100 Ω 0603 | C22775 | U1's supply from between the transistors |
| R112 | 10 kΩ 0603 | C25804 | U1 sees the switched side |
| C108, C109 | 1 µF 50 V X5R 0603 | C15849 | U1's own 1.8 V and 1.35 V |
| R113, R114, R117 | 100 Ω 0603 | C22775 | to the STM32 |
| R115, R116 | 4.7 kΩ 0603 | C23162 | pull-ups of the bus |
| R118 | 10 kΩ 0603 | C25804 | its pull-up |
| R119 | 100 Ω 0603 | C22775 | to the main switch |
| Q3 | AOS AO3400A, SOT-23 | C20917 | stands in for the main switch when a charger is in |
| R120 | 100 kΩ 0603 | C25803 | the gate of Q3 from the charger |
| R121 | 68 kΩ 0603 | C23231 | the same, to ground |
| U2 | TI TPS259474LRPWR, 2 × 2 mm | C2864845 | guards the input of the charger |
| R122 | 470 kΩ 0603 | C23178 | the lowest voltage it takes, top |
| R123 | 150 kΩ 0603 | C22807 | the same, bottom |
| R124 | 470 kΩ 0603 | C23178 | the highest voltage it takes, top |
| R125 | 82 kΩ 0603 | C23254 | the same, bottom |
| R126 | 750 Ω 0603 | C23241 | the highest current |
| C110 | 1 µF 50 V X7R 0805 | C28323 | at its input |
| C111 | 1 nF 50 V X7R 0603 | C1588 | its slope |
| C112 | 10 nF 50 V X7R 0603 | C57112 | its delay |
| C113, C114 | 47 µF 50 V hybrid, Panasonic EEHZC1H470P | C454346 | the store of the whole board |
| C115 | 10 µF 50 V X5R 1206 | C13585 | at U2's output |
| C116 | 100 nF 50 V X7R 0603 | C14663 | at U2's output |

| net | pins |
|---|---|
| `BAT+` | J1.1, Q1.1 (S), Q1.2 (S), Q1.3 (S), D101.A, C104, R109 |
| `VBAT` | Q2.1 (S), Q2.2 (S), Q2.3 (S), U2.6 (OUT), C105, C113–C116, R110, R112 |
| `3V3` | R115, R116, R118 |
| `BAT-` | J1.2, J2.6, U1.11 (VSS), U1.12 (FUSE), U1.28 (TS3), U1.29 (TS4), U1.33 (PAD), C106–C109, R101, R105 |
| `GND` | J3.2, J4.2, Q3.2 (S), U2.4 (PGTH), U2.8 (GND), C110–C116, R101, R106, R121, R123, R125, R126 |
| `TAB+` | J2.1, R102 |
| `TAB_MID` | J2.2, R103 |
| `TAB-` | J2.3, R104 |
| `NTC1` | J2.4, U1.26 (TS1) |
| `NTC2` | J2.5, U1.27 (TS2) |
| `PRES` | J3.1, Q3.3 (D), R119 |
| `CHARGER` | J4.1, U2.5 (IN), C110, R120, R122, R124 |
| `U1_SDA` | U1.1 (SMBD), R113 |
| `U1_SCL` | U1.2 (SMBC), R114 |
| `U1_ALERT` | U1.5 (ALERT), R117 |
| `U1_PRES` | U1.7 (PRES), R119 |
| `U1_VCC` | U1.14 (VCC), C107, R111 |
| `U1_PACK` | U1.15 (PACK), R112 |
| `U1_DSG` | U1.16 (DSG), R108 |
| `U1_CHG` | U1.17 (CHG), R107 |
| `U1_BAT` | U1.18 (BAT), D101.K, C106 |
| `U1_VC2` | U1.19 (VC4), U1.20 (VC3), U1.21 (VC2), C101, R102 |
| `U1_VC1` | U1.22 (VC1), C101, C102, R103 |
| `U1_VC0` | U1.23 (VC0), C102, R104 |
| `U1_SRP` | U1.24 (SRP), C103, R105 |
| `U1_SRN` | U1.25 (SRN), C103, R106 |
| `U1_1V8` | U1.30 (REG18), C108 |
| `U1_1V35` | U1.31 (REG135), C109 |
| `Q1_G` | Q1.4 (G), R107, R109 |
| `FET_D` | Q1.5 (D), Q1.6 (D), Q1.7 (D), Q1.8 (D), Q2.5 (D), Q2.6 (D), Q2.7 (D), Q2.8 (D), R111 |
| `Q2_G` | Q2.4 (G), R108, R110 |
| `FET_C` | C104, C105 |
| `BAT_SDA` | R113, R115 |
| `BAT_SCL` | R114, R116 |
| `BAT_ALERT` | R117, R118 |
| `Q3_G` | Q3.1 (G), R120, R121 |
| `U2_EN` | U2.1 (EN/UVLO), R122, R123 |
| `U2_OVLO` | U2.2 (OVLO), R124, R125 |
| `U2_DVDT` | U2.7 (DVDT), C111 |
| `U2_ILM` | U2.9 (ILM), R126 |
| `U2_TMR` | U2.10 (ITIMER), C112 |
| *left open* | U1.3 (LEDCNTLA), U1.4 (LEDCNTLB), U1.6 (GPIO3), U1.8 (LEDCNTLC), U1.9 (GPIO1), U1.10 (GPIO2), U1.13 (PCHG), U1.32 (DISP), U2.3 (PG) |

## 2. The converters

U3 and U4 run whenever `VBAT` is there; their circuit is TI's for 2.2 MHz (SNVSBZ4A). U5 makes the
12 V for the ROCK (SLVSFP3C). When U5 is off, the battery still leaks through its upper switch, so
U6 stands behind it: below about 7.9 V it is off. **The ROCK gets 12 V or nothing,** and one pin of
the STM32, PC14, switches it: off at the start and with an empty chip, and by the program also while
charging.

| ref | part | LCSC | for |
|---|---|---|---|
| U3 | TI LM62460RPHR, 4.5 × 3.5 mm | C3188408 | 5 V: the servo, the lights, the beeper, the wireless module |
| C201, C202 | 10 µF 50 V X5R 1206 | C13585 | at U3's two inputs |
| C203, C204, C223, C224 | 470 nF 50 V X7R 0603 | C513577 | at the inputs of U3 and U4, the closest to the pins |
| C205 | 100 nF 50 V X7R 0603 | C14663 | U3's upper switch |
| C206 | 1 µF 50 V X5R 0603 | C15849 | U3's own supply |
| C207 | 100 nF 50 V X7R 0603 | C14663 | at U3's BIAS |
| L201 | 0.68 µH, Sunlord MWSA0603S-R68MT, 7 × 6.6 mm | C408441 | U3's coil |
| C208–C211 | 22 µF 25 V X5R 1206 | C12891 | the 5 V output |
| R201 | 100 kΩ 0603 | C25803 | sets the 5 V, top |
| R202 | 24.9 kΩ 0603 | C25962 | the same, bottom |
| C212 | 15 pF 50 V C0G 0603 | C1644 | steadies U3, with the resistor below |
| R203, R223 | 4.99 kΩ 0603 | C23046 | in series with C212, C233 |
| U4 | TI LM62460RPHR, 4.5 × 3.5 mm | C3188408 | 3.3 V: the STM32 and all sensors |
| C221, C222 | 10 µF 50 V X5R 1206 | C13585 | at U4's two inputs |
| C225 | 100 nF 50 V X7R 0603 | C14663 | U4's upper switch |
| C226 | 1 µF 50 V X5R 0603 | C15849 | U4's own supply |
| C227 | 100 nF 50 V X7R 0603 | C14663 | at U4's BIAS |
| L202 | 0.68 µH, Sunlord MWSA0603S-R68MT, 7 × 6.6 mm | C408441 | U4's coil |
| C228–C232 | 22 µF 25 V X5R 1206 | C12891 | the 3.3 V output |
| R221 | 100 kΩ 0603 | C25803 | sets the 3.3 V, top |
| R222 | 43.2 kΩ 0603 | C23053 | the same, bottom |
| C233 | 15 pF 50 V C0G 0603 | C1644 | steadies U4, with the resistor below |
| U5 | TI TPS61288RQQR, 2.5 × 3 mm | C5219223 | 12 V for the ROCK; only the expensive version |
| C241, C242 | 10 µF 50 V X5R 1206 | C13585 | at the coil |
| C243 | 100 nF 50 V X7R 0603 | C14663 | at U5's input |
| L203 | 2.2 µH, Sunlord MWSA1004S-2R2MT, 11 × 10 mm | C408482 | U5's coil |
| C244 | 100 nF 50 V X7R 0603 | C14663 | U5's upper switch |
| C245 | 2.2 µF 16 V X5R 0603 | C23630 | U5's own supply |
| C246–C251 | 22 µF 25 V X5R 1206 | C12891 | the 12 V output |
| R241 | 130 kΩ 0603 | C22795 | sets the 12 V, top |
| R242 | 6.8 kΩ 0603 | C23212 | the same, bottom |
| R243 | 27 kΩ 0603 | C22967 | steadies U5's loop |
| C252 | 3.3 nF 50 V X7R 0603 | C1613 | the same |
| U6 | TI TPS259474LRPWR, 2 × 2 mm | C2864845 | gives the ROCK 12 V and nothing else |
| R244 | 470 kΩ 0603 | C23178 | the lowest voltage it lets through, top |
| R245 | 75 kΩ 0603 | C23242 | the same, bottom |
| R246 | 470 kΩ 0603 | C23178 | the highest voltage it lets through, top |
| R247 | 43 kΩ 0603 | C23172 | the same, bottom |
| R248 | 750 Ω 0603 | C23241 | the highest current |
| C253 | 1 µF 50 V X7R 0805 | C28323 | at its input |
| C254 | 1 nF 50 V X7R 0603 | C1588 | its slope |
| C255 | 10 nF 50 V X7R 0603 | C57112 | its delay |
| C256 | 10 µF 50 V X5R 1206 | C13585 | at its output |
| C257 | 100 nF 50 V X7R 0603 | C14663 | at its output |
| D201 | SS34, SMA | C8678 | catches the kick of the cable |
| J5 | 2 ways | — | the ROCK's pins 12V and GND |

| net | pins |
|---|---|
| `VBAT` | U3.2 (VIN2), U3.13 (EN), U3.14 (VIN1), U4.2 (VIN2), U4.13 (EN), U4.14 (VIN1), U5.7 (VIN), C201–C204, C221–C224, C241–C243, L203 |
| `5V` | U3.5 (BIAS), C207–C212, L201, R201 |
| `3V3` | U4.5 (BIAS), C227–C233, L202, R221 |
| `12V` | U6.6 (OUT), D201.K, J5.1, C256, C257 |
| `GND` | U3.1 (PGND2), U3.8 (AGND), U3.9 (RT), U3.11 (SPSP), U3.12 (SYNC/MODE), U3.15 (PGND1), U4.1 (PGND2), U4.8 (AGND), U4.9 (RT), U4.11 (SPSP), U4.12 (SYNC/MODE), U4.15 (PGND1), U5.3 (PGND), U5.10 (AGND), U6.4 (PGTH), U6.8 (GND), D201.A, J5.2, C201–C204, C206–C211, C221–C224, C226–C232, C241–C243, C245–C257, R202, R222, R242, R245, R247, R248 |
| `U3_BOOT` | U3.3 (RBOOT), U3.4 (CBOOT), C205 |
| `U3_VCC` | U3.6 (VCC), C206 |
| `U3_FB` | U3.7 (FB), R201–R203 |
| `U3_SW` | U3.16 (SW), C205, L201 |
| `U3_FF` | C212, R203 |
| `U4_BOOT` | U4.3 (RBOOT), U4.4 (CBOOT), C225 |
| `U4_VCC` | U4.6 (VCC), C226 |
| `U4_FB` | U4.7 (FB), R221–R223 |
| `U4_SW` | U4.16 (SW), C225, L202 |
| `U4_FF` | C233, R223 |
| `U5_FB` | U5.1 (FB), R241, R242 |
| `U5_COMP` | U5.2 (COMP), R243 |
| `U5_SW` | U5.4 (SW), U5.9 (SW), C244, L203 |
| `12V_RAW` | U5.5 (VOUT), U6.5 (IN), C246–C251, C253, R241, R244, R246 |
| `ROCK_ON` | U5.6 (EN) |
| `U5_BST` | U5.8 (BST), C244 |
| `U5_VCC` | U5.11 (VCC), C245 |
| `U5_CC` | C252, R243 |
| `U6_EN` | U6.1 (EN/UVLO), R244, R245 |
| `U6_OVLO` | U6.2 (OVLO), R246, R247 |
| `U6_DVDT` | U6.7 (DVDT), C254 |
| `U6_ILM` | U6.9 (ILM), R248 |
| `U6_TMR` | U6.10 (ITIMER), C255 |
| *left open* | U3.10 (RESET), U4.10 (RESET), U6.3 (PG) |

## 3. The processor

No crystal. The USB is only for service; its 5 V feeds nothing, for the board has its own, and no
pin is left to tell whether a PC is there. S301 held at power-on starts ST's loader, so the first
program needs no programmer, only a USB cable.

| ref | part | LCSC | for |
|---|---|---|---|
| U7 | ST STM32H562VGT6, LQFP100 | C22452133 | the controller |
| C301–C305 | 100 nF 50 V X7R 0603 | C14663 | one at each VDD |
| C306 | 10 µF 25 V X5R 0603 | C96446 | the store of the 3.3 V at the chip |
| C307, C308 | 2.2 µF 16 V X5R 0603 | C23630 | one at each VCAP, the two pins joined |
| FB301 | 120 Ω bead 0603, Murata BLM18PG121SN1D | C14709 | keeps the analog supply clean |
| C309, C310 | 1 µF 50 V X5R 0603 | C15849 | at VDDA and VREF+ |
| C311, C312 | 100 nF 50 V X7R 0603 | C14663 | at VDDA and VREF+ |
| C313 | 1 µF 50 V X5R 0603 | C15849 | at VDDUSB |
| C314, C315 | 100 nF 50 V X7R 0603 | C14663 | at VDDUSB and VBAT |
| C316 | 100 nF 50 V X7R 0603 | C14663 | at NRST |
| R301 | 10 kΩ 0603 | C25804 | starts the program, not the loader |
| S301 | Alps SKRPACE010, button | C139797 | held at power-on, it starts the loader for the USB |
| R302 | 1 kΩ 0603 | C21190 | the status light |
| D301 | red LED 0603, KT-0603R | C2286 | the status light |
| J6 | 2 × 5 pins, 1.27 mm | C2935458 | programming and trace |
| J7 | USB-C, 16 pins, TYPE-C-31-M-12 | C165948 | service from a PC |
| R303, R304 | 5.1 kΩ 0603 | C23186 | say to the PC that a device is here |
| U8 | ST USBLC6-2SC6, SOT-23-6 | C7519 | takes sparks from the plug |
| C317 | 100 nF 50 V X7R 0603 | C14663 | at U8 |

| net | pins |
|---|---|
| `3V3` | U7.11 (VDD), U7.28 (VDD), U7.50 (VDD), U7.75 (VDD), U7.100 (VDD), U7.6 (VBAT), U7.73 (VDDUSB), J6.1, C301–C306, C313–C315, FB301, S301 |
| `VDDA` | U7.22 (VDDA), U7.21 (VREF+), C309–C312, FB301 |
| `GND` | U7.10 (VSS), U7.27 (VSS), U7.49 (VSS), U7.74 (VSS), U7.99 (VSS), U7.19 (VSSA), U7.20 (VREF-), D301.K, J6.3, J6.5, J6.9, J7.A1, J7.A12, J7.B1, J7.B12, J7.SH, U8.2 (GND), C301–C317, R301, R303, R304 |
| `VCAP` | U7.48 (VCAP), U7.98 (VCAP), C307, C308 |
| `NRST` | U7.14 (NRST), J6.10, C316 |
| `BOOT0` | U7.94 (BOOT0), R301, S301 |
| `STATUS` | U7.37 (PB2), R302 |
| `SWDIO` | U7.72 (PA13), J6.2 |
| `SWCLK` | U7.76 (PA14), J6.4 |
| `SWO` | U7.89 (PB3), J6.6 |
| `USB_DP` | U7.71 (PA12), J7.A6, J7.B6, U8.1 (I/O1), U8.6 (I/O1) |
| `USB_DM` | U7.70 (PA11), J7.A7, J7.B7, U8.3 (I/O2), U8.4 (I/O2) |
| `EN_LEFT` | U7.67 (PA8) |
| `PH_LEFT` | U7.81 (PD0) |
| `FAULT_LEFT` | U7.1 (PE2) |
| `EN_RIGHT` | U7.68 (PA9) |
| `PH_RIGHT` | U7.82 (PD1) |
| `FAULT_RIGHT` | U7.2 (PE3) |
| `EN_LIFT` | U7.69 (PA10) |
| `PH_LIFT` | U7.83 (PD2) |
| `FAULT_LIFT` | U7.3 (PE4) |
| `ENC_A_LEFT` | U7.59 (PD12) |
| `ENC_B_LEFT` | U7.60 (PD13) |
| `ENC_A_RIGHT` | U7.63 (PC6) |
| `ENC_B_RIGHT` | U7.64 (PC7) |
| `DRIVE_ON` | U7.84 (PD3) |
| `RUN` | U7.97 (PE0) |
| `SERVO` | U7.47 (PB10) |
| `IMU_CS` | U7.51 (PB12) |
| `IMU_SCK` | U7.52 (PB13) |
| `IMU_MISO` | U7.53 (PB14) |
| `IMU_MOSI` | U7.54 (PB15) |
| `IMU_INT` | U7.4 (PE5) |
| `LINE_FRONT1` | U7.15 (PC0) |
| `LINE_FRONT2` | U7.16 (PC1) |
| `LINE_FRONT3` | U7.17 (PC2) |
| `LINE_FRONT4` | U7.18 (PC3) |
| `LINE_REAR1` | U7.23 (PA0) |
| `LINE_REAR2` | U7.24 (PA1) |
| `LINE_REAR3` | U7.25 (PA2) |
| `LINE_REAR4` | U7.26 (PA3) |
| `LINE_LEFT1` | U7.29 (PA4) |
| `LINE_LEFT2` | U7.30 (PA5) |
| `LINE_LEFT3` | U7.31 (PA6) |
| `LINE_LEFT4` | U7.32 (PA7) |
| `LINE_RIGHT1` | U7.33 (PC4) |
| `LINE_RIGHT2` | U7.34 (PC5) |
| `LINE_RIGHT3` | U7.35 (PB0) |
| `LINE_RIGHT4` | U7.36 (PB1) |
| `LINE_LIGHT` | U7.9 (PC15) |
| `EYE_ON1` | U7.85 (PD4) |
| `EYE_ON2` | U7.88 (PD7) |
| `EYE_ON3` | U7.58 (PD11) |
| `EYE_ON4` | U7.61 (PD14) |
| `EYE_ON5` | U7.62 (PD15) |
| `EYE_SCL` | U7.95 (PB8) |
| `EYE_SDA` | U7.96 (PB9) |
| `EYE_INT` | U7.42 (PE11) |
| `EYES_4` | U7.43 (PE12) |
| `EYES_5` | U7.44 (PE13) |
| `EYES_6` | U7.45 (PE14) |
| `EYES_7` | U7.46 (PE15) |
| `EYES_8` | U7.66 (PC9) |
| `EYES_9` | U7.77 (PA15) |
| `EYES_10` | U7.90 (PB4) |
| `EYES_11` | U7.91 (PB5) |
| `EYES_1` | U7.78 (PC10) |
| `EYES_2` | U7.79 (PC11) |
| `EYES_3` | U7.80 (PC12) |
| `DOWN_IN` | U7.38 (PE7) |
| `DRIVE_IN` | U7.39 (PE8) |
| `UP_IN` | U7.40 (PE9) |
| `CAN_IN` | U7.41 (PE10) |
| `START_IN` | U7.7 (PC13) |
| `BEACON` | U7.65 (PC8) |
| `BEEP` | U7.12 (PH0) |
| `STRIPE` | U7.13 (PH1) |
| `HEAD` | U7.57 (PD10) |
| `WIFI_RX` | U7.55 (PD8) |
| `WIFI_TX` | U7.56 (PD9) |
| `LINK_TX` | U7.86 (PD5) |
| `LINK_RX` | U7.87 (PD6) |
| `ROCK_ON` | U7.8 (PC14) |
| `BAT_SCL` | U7.92 (PB6) |
| `BAT_SDA` | U7.93 (PB7) |
| `BAT_ALERT` | U7.5 (PE6) |
| `D301_A` | D301.A, R302 |
| `VBUS` | J7.A4, J7.A9, J7.B4, J7.B9, U8.5 (VBUS), C317 |
| `USB_CC1` | J7.A5, R303 |
| `USB_CC2` | J7.B5, R304 |
| *left open* | J6.7, J6.8, J7.A8, J7.B8 |

## 4. The motors, the stop button, the servo

**The stop:** PD3 sends its voltage up to the roof, through the button's second contact and back as
`RUN`. That one wire keeps the three drivers awake and the servo's 5 V on. Pressed button, broken
wire, unplugged cable or a sleeping STM32: R411 pulls it down and everything that moves loses its
power, within 3 ms and without any program.

The drivers cut each pulse at the current limit. Their fault wire goes low then and is released by
the next pulse (SLVSF66A, 7.3.3.2.2), so the program never gives a full 100 %.

| ref | part | LCSC | for |
|---|---|---|---|
| U9 | TI DRV8874PWPR, HTSSOP-16 | C1855818 | the left wheel |
| U10 | TI DRV8874PWPR, HTSSOP-16 | C1855818 | the right wheel |
| U11 | TI DRV8874PWPR, HTSSOP-16 | C1855818 | the lift |
| C401–C403 | 100 nF 50 V X7R 0603 | C14663 | at VM of each |
| C404–C406 | 10 µF 50 V X5R 1206 | C13585 | at VM of each |
| C407–C409 | 100 nF 50 V X7R 0603 | C14663 | VCP of each |
| C410–C412 | 22 nF 50 V X7R 0603 | C21122 | CPH to CPL of each |
| R401–R403 | 10 kΩ 0603 | C25804 | pull-up of the fault wire |
| R404–R406 | 4.87 kΩ 0603 | C137709 | the current limit |
| R407–R409 | 20 kΩ 0603 | C4184 | IMODE: cut each pulse at the limit, come back by itself |
| J8 | 2 ways | — | the left motor |
| J9 | 2 ways | — | the right motor |
| J10 | 2 ways | — | the lift's motor |
| J11 | 4 ways, not fitted | — | an encoder on the left motor |
| J12 | 4 ways, not fitted | — | an encoder on the right motor |
| R410 | 330 Ω 0603 | C23138 | to the stop button |
| R411 | 10 kΩ 0603 | C25804 | off when the wire breaks |
| C413 | 100 nF 50 V X7R 0603 | C14663 | takes noise off the wire |
| U12 | TI TPS22918DBVR, SOT-23-6 | C131941 | switches the servo's 5 V |
| C414 | 1 µF 50 V X5R 0603 | C15849 | at its input |
| C415 | 1 nF 50 V X7R 0603 | C1588 | its slope |
| R412 | 100 Ω 0603 | C22775 | empties the output when off |
| C416, C417 | 22 µF 25 V X5R 1206 | C12891 | at the servo |
| U13 | TI SN74LV1T34DBVR, SOT-23-5 | C100024 | the servo's signal from 3.3 to 5 V |
| C418 | 100 nF 50 V X7R 0603 | C14663 | at U13 |
| R413 | 100 Ω 0603 | C22775 | to the servo |
| J13 | 3 ways | — | the servo |

| net | pins |
|---|---|
| `VBAT` | U9.11 (VM), U10.11 (VM), U11.11 (VM), C401–C409 |
| `5V` | U12.1 (VIN), C414 |
| `3V3` | U9.5 (VREF), U10.5 (VREF), U11.5 (VREF), J11.1, J12.1, R401–R403 |
| `GND` | U9.9 (PGND), U9.15 (GND), U9.16 (PMODE), U9.17 (PAD), U10.9 (PGND), U10.15 (GND), U10.16 (PMODE), U10.17 (PAD), U11.9 (PGND), U11.15 (GND), U11.16 (PMODE), U11.17 (PAD), J11.2, J12.2, U12.2 (GND), U13.3 (GND), J13.1, C401–C406, C413–C418, R404–R409, R411 |
| `EN_LEFT` | U9.1 (EN/IN1) |
| `PH_LEFT` | U9.2 (PH/IN2) |
| `RUN` | U9.3 (nSLEEP), U10.3 (nSLEEP), U11.3 (nSLEEP), U12.3 (ON), C413, R411 |
| `FAULT_LEFT` | U9.4 (nFAULT), R401 |
| `U9_IPROPI` | U9.6 (IPROPI), R404 |
| `U9_IMODE` | U9.7 (IMODE), R407 |
| `M1_LEFT` | U9.8 (OUT1), J8.1 |
| `M2_LEFT` | U9.10 (OUT2), J8.2 |
| `U9_VCP` | U9.12 (VCP), C407 |
| `U9_CPH` | U9.13 (CPH), C410 |
| `U9_CPL` | U9.14 (CPL), C410 |
| `EN_RIGHT` | U10.1 (EN/IN1) |
| `PH_RIGHT` | U10.2 (PH/IN2) |
| `FAULT_RIGHT` | U10.4 (nFAULT), R402 |
| `U10_IPROPI` | U10.6 (IPROPI), R405 |
| `U10_IMODE` | U10.7 (IMODE), R408 |
| `M1_RIGHT` | U10.8 (OUT1), J9.1 |
| `M2_RIGHT` | U10.10 (OUT2), J9.2 |
| `U10_VCP` | U10.12 (VCP), C408 |
| `U10_CPH` | U10.13 (CPH), C411 |
| `U10_CPL` | U10.14 (CPL), C411 |
| `EN_LIFT` | U11.1 (EN/IN1) |
| `PH_LIFT` | U11.2 (PH/IN2) |
| `FAULT_LIFT` | U11.4 (nFAULT), R403 |
| `U11_IPROPI` | U11.6 (IPROPI), R406 |
| `U11_IMODE` | U11.7 (IMODE), R409 |
| `M1_LIFT` | U11.8 (OUT1), J10.1 |
| `M2_LIFT` | U11.10 (OUT2), J10.2 |
| `U11_VCP` | U11.12 (VCP), C409 |
| `U11_CPH` | U11.13 (CPH), C412 |
| `U11_CPL` | U11.14 (CPL), C412 |
| `ENC_A_LEFT` | J11.3 |
| `ENC_B_LEFT` | J11.4 |
| `ENC_A_RIGHT` | J12.3 |
| `ENC_B_RIGHT` | J12.4 |
| `DRIVE_ON` | R410 |
| `STOP_OUT` | R410 |
| `U12_CT` | U12.4 (CT), C415 |
| `U12_QOD` | U12.5 (QOD), R412 |
| `5V_SERVO` | U12.6 (VOUT), U13.5 (VCC), J13.2, C416–C418, R412 |
| `SERVO` | U13.2 (A) |
| `U13_Y` | U13.4 (Y), R413 |
| `SERVO_5V` | J13.3, R413 |
| *left open* | U13.1 (NC) |

## 5. The sensors

- **The line sensors** sit on [four strips](#7-a-strip-of-line-sensors). Q4 switches their lights,
  so the program can read the hall's light with them off and take it away.
- **The rangefinders' switching wires** are only pulled down or let go; the modules pull them up to
  their own 2.8 V (ST DocID029104).
- **Their bus:** the modules bring their own pull-ups, usually 10 kΩ. A module can pull 4 mA (ST
  DocID029104, table 10), so together they must not be under 725 Ω: of 16 modules at least four
  lose theirs.

| ref | part | LCSC | for |
|---|---|---|---|
| U14 | ST LSM6DSV16XTR, 2.5 × 3 mm | C5267406 | the gyroscope |
| C501, C502 | 100 nF 50 V X7R 0603 | C14663 | at its two supply pins |
| J14 | 7 ways | — | the front strip of line sensors |
| J15 | 7 ways | — | the rear strip of line sensors |
| J16 | 7 ways | — | the left strip of line sensors |
| J17 | 7 ways | — | the right strip of line sensors |
| C503–C518 | 1 nF 50 V X7R 0603 | C1588 | at each of the 16 inputs of the converter |
| Q4 | AOS AO3400A, SOT-23 | C20917 | switches the lights of the line sensors |
| R501 | 10 kΩ 0603 | C25804 | its gate |
| R502 | 100 kΩ 0603 | C25803 | off at the start |
| J18 | 6 ways | — | the front rangefinder |
| J19 | 6 ways | — | the right rangefinder |
| J20 | 6 ways | — | the left rangefinder |
| J21 | 6 ways | — | the rear rangefinder |
| J22 | 6 ways | — | the high front rangefinder |
| R503, R504 | 4.7 kΩ 0603, not fitted | C23162 | the bus's pull-ups, should the modules have none |
| R505 | 10 kΩ 0603 | C25804 | pull-up of the common interrupt |
| J23 | 2 × 10 pins | — | the eyes of the version |
| R506, R507 | 33 Ω 0603 | C23140 | the clock and the data out, against ringing |
| J24 | 4 ways | — | the lift's three switches |
| J25 | 2 ways | — | the switch in the fork |
| R508–R511 | 10 kΩ 0603 | C25804 | pull-up of each switch |
| R512–R515 | 1 kΩ 0603 | C21190 | with the capacitor, against bounce and noise |
| C519–C522 | 100 nF 50 V X7R 0603 | C14663 | the same |

| net | pins |
|---|---|
| `5V` | J23.4 |
| `3V3` | U14.5 (Vdd_IO), U14.8 (Vdd), J14.1, J15.1, J16.1, J17.1, J18.1, J19.1, J20.1, J21.1, J22.1, J23.1, J23.2, C501, C502, R503–R505, R508–R511 |
| `GND` | U14.2 (SDx), U14.3 (SCx), U14.6 (GND), U14.7 (GND), J14.3, J15.3, J16.3, J17.3, Q4.2 (S), J18.2, J19.2, J20.2, J21.2, J22.2, J23.3, J23.8, J23.10, J24.1, J25.1, C501–C522, R502 |
| `IMU_MISO` | U14.1 (SDO/SA0) |
| `IMU_INT` | U14.4 (INT1) |
| `IMU_CS` | U14.12 (CS) |
| `IMU_SCK` | U14.13 (SCL) |
| `IMU_MOSI` | U14.14 (SDA) |
| `LINE_LEDS` | J14.2, J15.2, J16.2, J17.2, Q4.3 (D) |
| `LINE_FRONT1` | J14.4, C503 |
| `LINE_FRONT2` | J14.5, C504 |
| `LINE_FRONT3` | J14.6, C505 |
| `LINE_FRONT4` | J14.7, C506 |
| `LINE_REAR1` | J15.4, C507 |
| `LINE_REAR2` | J15.5, C508 |
| `LINE_REAR3` | J15.6, C509 |
| `LINE_REAR4` | J15.7, C510 |
| `LINE_LEFT1` | J16.4, C511 |
| `LINE_LEFT2` | J16.5, C512 |
| `LINE_LEFT3` | J16.6, C513 |
| `LINE_LEFT4` | J16.7, C514 |
| `LINE_RIGHT1` | J17.4, C515 |
| `LINE_RIGHT2` | J17.5, C516 |
| `LINE_RIGHT3` | J17.6, C517 |
| `LINE_RIGHT4` | J17.7, C518 |
| `Q4_G` | Q4.1 (G), R501, R502 |
| `LINE_LIGHT` | R501 |
| `EYE_SCL` | J18.3, J19.3, J20.3, J21.3, J22.3, J23.5, R503 |
| `EYE_SDA` | J18.4, J19.4, J20.4, J21.4, J22.4, J23.6, R504 |
| `EYE_ON1` | J18.5 |
| `EYE_INT` | J18.6, J19.6, J20.6, J21.6, J22.6, J23.7, R505 |
| `EYE_ON2` | J19.5 |
| `EYE_ON3` | J20.5 |
| `EYE_ON4` | J21.5 |
| `EYE_ON5` | J22.5 |
| `EYES_A` | J23.9, R506 |
| `EYES_2` | J23.11 |
| `EYES_B` | J23.12, R507 |
| `EYES_4` | J23.13 |
| `EYES_5` | J23.14 |
| `EYES_6` | J23.15 |
| `EYES_7` | J23.16 |
| `EYES_8` | J23.17 |
| `EYES_9` | J23.18 |
| `EYES_10` | J23.19 |
| `EYES_11` | J23.20 |
| `EYES_1` | R506 |
| `EYES_3` | R507 |
| `DOWN` | J24.2, R508, R512 |
| `DRIVE` | J24.3, R509, R513 |
| `UP` | J24.4, R510, R514 |
| `CAN` | J25.2, R511, R515 |
| `DOWN_IN` | C519, R512 |
| `DRIVE_IN` | C520, R513 |
| `UP_IN` | C521, R514 |
| `CAN_IN` | C522, R515 |
| *left open* | U14.9 (INT2), U14.10 (OCS_Aux), U14.11 (SDO_Aux) |

## 6. The roof, the lights, the sound, the wireless module, the ROCK

- **The link to the ROCK** is one plug of four pins side by side on its header: 19, 21, 23, 25
  ([Radxa](https://docs.radxa.com/en/rock5/rock5t/hardware-design/hardware-interface)). They carry
  its UART4, the stop button's first contact and ground. Pins 8 and 10 stay free: Linux writes its
  console there. While the ROCK's 12 V are off, the STM32 lets its wire go, so that nothing feeds
  the ROCK through it.
- J29 is for the [wireless module](README.md#wireless), its two rows 15.24 mm apart.

| ref | part | LCSC | for |
|---|---|---|---|
| J26 | 8 ways | — | the cable to the roof: beacon, start, stop |
| R601 | 10 kΩ 0603 | C25804 | the start button's pull-up |
| R602 | 1 kΩ 0603 | C21190 | with the capacitor, against bounce and noise |
| C601 | 100 nF 50 V X7R 0603 | C14663 | the same |
| U15 | TI SN74LV1T34DBVR, SOT-23-5 | C100024 | the beacon's signal from 3.3 to 5 V |
| C602 | 100 nF 50 V X7R 0603 | C14663 | at U15 |
| R603 | 330 Ω 0603 | C23138 | to the beacon |
| C603 | 22 µF 25 V X5R 1206 | C12891 | the beacon's 5 V |
| BZ1 | beeper TMB12A05, 5 V, its own tone | C96093 | on while the robot goes backwards |
| D601 | 1N4148W, SOD-123 | C81598 | catches the beeper's kick |
| Q5 | AOS AO3400A, SOT-23 | C20917 | switches the beeper |
| R604, R606, R608 | 100 Ω 0603 | C22775 | the gates |
| R605, R607, R609 | 100 kΩ 0603 | C25803 | off at the start |
| Q6 | AOS AO3400A, SOT-23 | C20917 | switches the blue stripe |
| Q7 | AOS AO3400A, SOT-23 | C20917 | switches the headlights |
| R610 | 10 Ω 1 W 2512 | C47019 | the blue LED's current |
| J27 | 2 ways | — | the blue stripe at the back |
| R611, R612 | 100 Ω 0603 | C22775 | the headlights' current, each its own |
| J28 | 3 ways | — | the two headlights |
| J29 | 2 rows of 7 sockets, 2.54 mm | — | the module XIAO ESP32C3; empty with a ROCK |
| D602 | SS34, SMA | C8678 | keeps the module's own USB off our 5 V |
| C604 | 10 µF 25 V X5R 0603 | C96446 | at the module |
| J30 | 4 ways | — | the ROCK's pins 19, 21, 23, 25 |
| R613, R614 | 1 kΩ 0603 | C21190 | the link to the ROCK, each way |
| TP1–TP6 | bare pad | — | to touch with a meter |

| net | pins |
|---|---|
| `VBAT` | TP1 |
| `5V` | J26.1, U15.5 (VCC), D601.K, D602.A, BZ1, C602, C603, R610–R612, TP2 |
| `3V3` | R601, TP3 |
| `12V` | TP4 |
| `GND` | J26.3, J26.6, U15.3 (GND), Q5.2 (S), Q6.2 (S), Q7.2 (S), J29.13, J30.4, C601–C604, R605, R607, R609, TP5 |
| `BEACON_5V` | J26.2, R603 |
| `START` | J26.4, R601, R602 |
| `STOP_ROCK` | J26.5, J30.2 |
| `STOP_OUT` | J26.7 |
| `RUN` | J26.8, TP6 |
| `START_IN` | C601, R602 |
| `BEACON` | U15.2 (A) |
| `U15_Y` | U15.4 (Y), R603 |
| `BEEP_K` | D601.A, Q5.3 (D), BZ1 |
| `Q5_G` | Q5.1 (G), R604, R605 |
| `BEEP` | R604 |
| `Q6_G` | Q6.1 (G), R606, R607 |
| `STRIPE_K` | Q6.3 (D), J27.2 |
| `STRIPE` | R606 |
| `Q7_G` | Q7.1 (G), R608, R609 |
| `HEAD_K` | Q7.3 (D), J28.3 |
| `HEAD` | R608 |
| `STRIPE_A` | J27.1, R610 |
| `HEAD_A1` | J28.1, R611 |
| `HEAD_A2` | J28.2, R612 |
| `WIFI_RX` | J29.3 |
| `WIFI_TX` | J29.4 |
| `5V_WIFI` | J29.14, D602.K, C604 |
| `ROCK_RX` | J30.1, R613 |
| `ROCK_TX` | J30.3, R614 |
| `LINK_TX` | R613 |
| `LINK_RX` | R614 |
| *left open* | U15.1 (NC), J29.1, J29.2, J29.5, J29.6, J29.7, J29.8, J29.9, J29.10, J29.11, J29.12 |

## 7. A strip of line sensors

A small board of its own, four pieces: J14 to J17 lead to them. White gives a high voltage, a black
line a low one.

| ref | part | LCSC | for |
|---|---|---|---|
| J701 | 7 ways | — | to J14, J15, J16 or J17 |
| V701–V704 | Vishay TCRT5000 | — | the four sensors |
| R701–R704 | 200 Ω 0603 | C8218 | the light of each |
| R705–R708 | 3.3 kΩ 0603 | C22978 | turns the current of each into a voltage |
| C701 | 100 nF 50 V X7R 0603 | C14663 | at the plug |

| net | pins |
|---|---|
| `S_3V3` | J701.1, V701.C, V702.C, V703.C, V704.C, C701, R701–R704 |
| `S_LEDS` | J701.2, V701.K, V702.K, V703.K, V704.K |
| `S_GND` | J701.3, C701, R705–R708 |
| `S_1` | J701.4, V701.E, R705 |
| `S_2` | J701.5, V702.E, R706 |
| `S_3` | J701.6, V703.E, R707 |
| `S_4` | J701.7, V704.E, R708 |
| `V701_A` | V701.A, R701 |
| `V702_A` | V702.A, R702 |
| `V703_A` | V703.A, R703 |
| `V704_A` | V704.A, R704 |

## The values

What the resistors and the capacitors set, at the worst corner of the makers' figures, is computed
from the tables above by [`calc/circuit.py`](../calc/circuit.py); the results with their sources are
in [`calc/CIRCUIT.md`](../calc/CIRCUIT.md).

## The settings of U1

U1 leaves the factory for three cells of another kind (SLUSFB5A, table 7-1) and would cut off after
3 s at 8 A. At the very first start the charger, or any supply of 7.3 V, has to be in; then the
STM32 writes these (names, steps and what each does: TI SLUUCP8B, chapters 2, 8, 18, appendix A):

| setting | value | why |
|---|---|---|
| DA Configuration: CC1, CC0 | 0, 1 | two cells |
| DA Configuration: NR | 0 | the pin PRES is watched, every 0.25 s |
| FET Options: PCHG_COMM | 1 | empty cells are charged through Q1 |
| Manufacturing Status Init: FET_EN | 1 | U1 rules the transistors |
| CUV: Threshold | 2800 mV | a cell is empty |
| Protection Configuration: CUV_RECOV_CHG | 1 | then it waits for a charger; an empty cell recovers when it rests and would start the robot again and again |
| COV: Threshold and Recovery, all five of each | 3750, 3500 mV | a cell is full; the charger stops at 3650 mV |
| OCD1, OCD2: Threshold, Delay | −18 000 mA, 2 s | over the most the robot takes, under the fuse |
| AFE: OCD1, OCD2 | 30 mV, 20 ms | 30 A |
| AFE: Short Circuit Discharge | 50 mV, 183 µs | 50 A; filling the capacitors at the start takes more, but [too shortly](../calc/CIRCUIT.md) to trip it |
| Enabled Protections D: OCDL; OCD, AOCD, ASCD: Latch Limit | 1; 1, 1, 1 | the first overload keeps the cells off until the main switch goes off and on |
| OCD: Recovery Threshold | −200 mA | otherwise only a charger would bring them back |
| OCC1: Threshold, Delay | 5000 mA, 2 s | U2 lets in 4.84 A at the most |
| Enabled Protections C: CHGC, OC; D: PCHGC | 0, 0; 0 | they want a charger that obeys U1 and a count of charge that is right; ours is a plain one and U2 holds its voltage and current |
| Balancing Configuration: CBV | 1 | the cells are balanced by voltage, which works without knowing their kind |
| Voltage Cell Balance Threshold | 3400 mV | the voltage of these cells tells them apart only when nearly full |
| Design Capacity, Design Voltage | 15 000 mAh, 9600 cWh, 6400 mV | for the count of charge |
| IT Cfg: Term Voltage | 5600 mV | the count ends where the cells are switched off |

The values are first ones.

## What each version leaves out

| | cheap, middle | expensive |
|---|---|---|
| the 12 V: U5, U6, L203, D201, J5, R241–R248, C241–C257 | empty | fitted |
| the ROCK's plug J30 with R613, R614 | empty | fitted |
| the wireless module in J29 | plugged in | not |
| J22, the high rangefinder in front | cheap only | fitted |
| J23, the eyes | cheap: 11 rangefinders; middle: 8 lasers | nothing in it |

Fitted in none: the encoders' J11 and J12, the pull-ups R503 and R504.

## The footprints

Each is checked against the maker's own drawing before the board is ordered.

| ref | package | the maker's drawing |
|---|---|---|
| U1 | VQFN 32, 4 × 4 mm, pitch 0.4 mm | TI RSN0032B, in SLUSFB5A |
| U2, U6 | VQFN-HR 10, 2 × 2 mm | TI RPW0010A, in SLVSFC9C |
| U3, U4 | VQFN-HR 16, 4.5 × 3.5 mm | TI RPH0016A or RPH0016B, both in SNVSBZ4A |
| U5 | VQFN-HR 11, 2.5 × 3 mm | TI RQQ0011A, in SLVSFP3C |
| U7 | LQFP 100, 14 × 14 mm, pitch 0.5 mm | ST DS14258, the package's chapter |
| U8 | SOT-23-6 | ST USBLC6-2 |
| U9–U11 | HTSSOP 16 with a pad | TI PWP0016J, in SLVSF66A |
| U12 | SOT-23-6 | TI DBV0006A, in SLVSD76C |
| U13, U15 | SOT-23-5 | TI DBV0005A, in SCLS743E |
| U14 | LGA 14, 2.5 × 3 mm | ST DS13510, the package's chapter |
| Q1, Q2 | VSON 8, 5 × 6 mm | TI Q5B, in SLPS497A |
| Q3–Q7 | SOT-23 | AOS AO3400A |
| L201, L202 | 7 × 6.6 mm | Sunlord MWSA0603S |
| L203 | 11 × 10 mm | Sunlord MWSA1004S |

## Open

- **The kind of cells in U1.** It counts the charge right only with TI's data for LiFePO4, and they
  are written by TI's program bqStudio on a PC. Protection and balancing work without them.
- **How long the cells bear more than 15 A,** which decides the 18 A and 2 s.
- **The lasers' modules** of the middle version: the chip itself wants 1.2 or 1.8 V on its wires
  (ST DS14161), so the module has to carry its own supply and translators. To be read at the shop.
- **The line sensors:** 200 Ω and 3.3 kΩ are first values, until it is tried how much the mat
  returns.
- **The lights:** R610, R611, R612 are first values, their LEDs are not chosen.
- **The plugs,** the charger's among them, and the main switch: the type.
- **The package of U3 and U4:** which of TI's two drawings the part from LCSC has.
