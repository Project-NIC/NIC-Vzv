288 parts, 212 wires, 80 pins of the STM32 in use.
Every pin is on one wire or left open on purpose, the names are the makers'.

| what | value | has to be | from |
|---|---|---|---|
| 5 V, U3 | 5.02 V (4.86 to 5.22) | 4.75 to 5.25 V | TI SNVSBZ4A, 7.8 |
| 3.3 V, U4 | 3.31 V (3.22 to 3.45) | 3.13 to 3.47 V, the lasers | TI SNVSBZ4A, 7.8; ST DS14161 |
| 12 V, U5 | 12.07 V (11.61 to 12.55) | 11.4 to 12.6 V | TI SLVSFP3C, 7.5 |
| the charger is let in from, U2 | 4.96 V (4.82 to 5.13) | under 5.6 V, two empty cells | TI SLVSFC9C, 6.5 |
| a charger is cut off over, U2 | 8.08 V (7.83 to 8.37) | over 7.3 V | TI SLVSFC9C, 6.5 |
| the charger's current, U2 of 750 Ω | 4.45 A (3.96 to 4.84) | R126 = R248 = 750 Ω | TI SLVSFC9C, 6.5 |
| gate of Q3 with a charger in | 2.95 V; 11.3 V at 28 V | over 2.5 V, under 12 V | AOS AO3400A rev. 3.1 |
| the ROCK gets its 12 V from, U6 | 8.72 V (8.45 to 9.04) | under 11.6 V | TI SLVSFC9C, 6.5 |
| U6 lets go under | 7.92 V (7.69 to 8.25) | over 7.5 V, the most the cells give | TI SLVSFC9C, 6.5 |
| U6 cuts off over | 14.32 V (13.86 to 14.86) | over 12.5 V | TI SLVSFC9C, 6.5 |
| the loop of U5 crosses at | 6.9 kHz | under 12.5 kHz | TI SLVSFP3C, eq. 12 to 14 |
| its zero | 1.8 kHz | under the crossing | the same |
| the current limit of a motor | 1.51 A (1.37 to 1.69) | under 6 A, the driver's peak | TI SLVSF66A, 6.3, 6.5 and 7.3.3 |
| the wire RUN, awake | 3.09 V at least | over 1.5 V | TI SLVSF66A, 6.5 |
| the motors and the servo lose power in | 2.6 ms | under 3 ms | TI SLVSF66A, SLVSD76C |
| gate of Q4 | 2.92 V at least | over 2.5 V | AOS AO3400A rev. 3.1 |
| the light of one line sensor | 10 mA (12 at the most) | under 60 mA | Vishay 83760 |
| the lights of all 16 | 0.17 A (0.20 at the most) | from the 3.3 V | from the row above |
| rangefinders on the bus that may keep their 10 kΩ | 12 at the most | 4 of 16 lose it | ST DocID029104, table 10: 4 mA |
| the start: the capacitors draw over 50 A for | 34 µs at the most | well under U1's 183 µs | 236 µF at 7.3 V |
| heat of Q1 and of Q2 at 15 A | 0.65 W each at the most | under 1 W | TI SLPS497A |
| heat of R101 at 15 A | 0.23 W | under 2 W | YAGEO PA |
