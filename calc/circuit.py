"""NIC-VZV: the board's circuit, read from board/BOARD.md, checked and computed.

Checked: every part stands in the tables once; every pin of a chip, a transistor and a plug is on
one wire or among those left open; the pins have the makers' names; a resistor, a capacitor or a
coil joins two different wires; no wire ends nowhere; the STM32's pins agree with the table on
board/README.md and lead where it says. Computed: what the resistors and capacitors set, at the
worst corner of the makers' figures and of parts of 1 %. Nothing here replaces a measurement.
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = open(os.path.join(HERE, "..", "board", "BOARD.md"), encoding="utf-8").read()
README = open(os.path.join(HERE, "..", "board", "README.md"), encoding="utf-8").read()

# The makers' names of the pins, in the order of the pins.
NAMES = {
    "BQ41Z50RSNR": "SMBD SMBC LEDCNTLA LEDCNTLB ALERT GPIO3 PRES LEDCNTLC GPIO1 GPIO2 VSS FUSE PCHG"
    " VCC PACK DSG CHG BAT VC4 VC3 VC2 VC1 VC0 SRP SRN TS1 TS2 TS3 TS4 REG18 REG135 DISP PAD",
    "TPS259474LRPWR": "EN/UVLO OVLO PG PGTH IN OUT DVDT GND ILM ITIMER",
    "LM62460RPHR": "PGND2 VIN2 RBOOT CBOOT BIAS VCC FB AGND RT RESET SPSP SYNC/MODE EN VIN1 PGND1"
    " SW",
    "TPS61288RQQR": "FB COMP PGND SW VOUT EN VIN BST SW AGND VCC",
    "DRV8874PWPR": "EN/IN1 PH/IN2 nSLEEP nFAULT VREF IPROPI IMODE OUT1 PGND OUT2 VM VCP CPH CPL GND"
    " PMODE PAD",
    "TPS22918DBVR": "VIN GND ON CT QOD VOUT",
    "SN74LV1T34DBVR": "NC A GND Y VCC",
    "USBLC6-2SC6": "I/O1 GND I/O2 I/O2 VBUS I/O1",
    "LSM6DSV16XTR": "SDO/SA0 SDx SCx INT1 Vdd_IO GND GND Vdd INT2 OCS_Aux SDO_Aux CS SCL SDA",
    "CSD17576Q5B": "S S S G D D D D",
    "AO3400A": "G S D",
    "STM32H562VGT6": "PE2 PE3 PE4 PE5 PE6 VBAT PC13 PC14 PC15 VSS VDD PH0 PH1 NRST PC0 PC1 PC2 PC3"
    " VSSA VREF- VREF+ VDDA PA0 PA1 PA2 PA3 VSS VDD PA4 PA5 PA6 PA7 PC4 PC5 PB0 PB1 PB2 PE7 PE8"
    " PE9 PE10 PE11 PE12 PE13 PE14 PE15 PB10 VCAP VSS VDD PB12 PB13 PB14 PB15 PD8 PD9 PD10 PD11"
    " PD12 PD13 PD14 PD15 PC6 PC7 PC8 PC9 PA8 PA9 PA10 PA11 PA12 PA13 VDDUSB VSS VDD PA14 PA15"
    " PC10 PC11 PC12 PD0 PD1 PD2 PD3 PD4 PD5 PD6 PD7 PB3 PB4 PB5 PB6 PB7 BOOT0 PB8 PB9 PE0 VCAP"
    " VSS VDD",
}
# Plugs and parts whose pins are not simply 1, 2, 3.
PINS = {
    "TYPE-C-31-M-12": "A1 A4 A5 A6 A7 A8 A9 A12 B1 B4 B5 B6 B7 B8 B9 B12 SH",
    "TCRT5000": "A K C E", "BAT54": "A K", "SS34": "A K", "1N4148": "A K", "LED": "A K",
    "2 rows of 7": " ".join(map(str, range(1, 15))),
    "2 × 5 pins": " ".join(map(str, range(1, 11))),
    "2 × 10 pins": " ".join(map(str, range(1, 21))), "XT60": "1 2",
}
# Where each pin of the STM32 has to lead, by the table of pins on board/README.md.
ENDS = """
PC0 J14.4 PC1 J14.5 PC2 J14.6 PC3 J14.7 PA0 J15.4 PA1 J15.5 PA2 J15.6 PA3 J15.7
PA4 J16.4 PA5 J16.5 PA6 J16.6 PA7 J16.7 PC4 J17.4 PC5 J17.5 PB0 J17.6 PB1 J17.7
PA8 U9.1 PA9 U10.1 PA10 U11.1 PD0 U9.2 PD1 U10.2 PD2 U11.2 PE2 U9.4 PE3 U10.4 PE4 U11.4
PD3 J26.7 PE0 J26.8 PD12 J11.3 PD13 J11.4 PC6 J12.3 PC7 J12.4 PB10 U13.2
PE5 U14.4 PB12 U14.12 PB13 U14.13 PB14 U14.1 PB15 U14.14 PE6 U1.5 PB6 U1.2 PB7 U1.1
PE7 J24.2 PE8 J24.3 PE9 J24.4 PE10 J25.2 PC13 J26.4 PC8 U15.2 PH0 Q5.1 PH1 Q6.1 PD10 Q7.1
PE11 J18.6 PB8 J18.3 PB9 J18.4 PD4 J18.5 PD7 J19.5 PD11 J20.5 PD14 J21.5 PD15 J22.5
PC10 J23.9 PC11 J23.11 PC12 J23.12 PE12 J23.13 PE13 J23.14 PE14 J23.15 PE15 J23.16 PC9 J23.17
PA15 J23.18 PB4 J23.19 PB5 J23.20 PD5 J30.1 PD6 J30.3 PD8 J29.3 PD9 J29.4 PA11 J7.A7 PA12 J7.A6
PA13 J6.2 PA14 J6.4 PB3 J6.6 PB2 D301.A PC14 U5.6 PC15 Q4.1
""".split()
SUPPLIES = {"BAT+", "BAT-", "VBAT", "5V", "3V3", "12V", "VDDA", "GND"}
faults = []


def fault(text):
    faults.append(text)


def tables(text):
    """Rows of the page's tables under the head they belong to."""
    head = None
    for line in text.split("\n"):
        if not line.startswith("|"):
            head = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if head is None:
            head = cells
        elif not set(line) <= set("|-: "):
            yield head, cells


def spread(text):
    """'C1, C4–C6' -> C1 C4 C5 C6."""
    for piece in text.split(", "):
        a = re.fullmatch(r"([A-Z]+)(\d+)(?:–\1(\d+))?", piece)
        if a:
            for n in range(int(a[2]), int(a[3] or a[2]) + 1):
                yield f"{a[1]}{n}"
        else:
            yield piece


parts, wires, opened = {}, {}, {}
for head, row in tables(PAGE):
    if head[:3] == ["ref", "part", "LCSC"]:
        for ref in spread(row[0]):
            if ref in parts:
                fault(f"{ref} is among the parts twice")
            parts[ref] = row[1]
    elif head == ["net", "pins"]:
        for pin in spread(row[1]):
            a = re.fullmatch(r"([A-Z]+\d+)(?:\.(\w+))?(?: \((.+)\))?", pin)
            if not a:
                fault(f"not understood: {pin}")
                continue
            name = "" if row[0] == "*left open*" else row[0].strip("`")
            wires.setdefault(name, []).append((a[1], a[2], a[3]))
where = {}                                  # part -> pin -> wires
for name, pins in wires.items():
    for ref, pin, label in pins:
        if ref not in parts:
            fault(f"{ref} is on a wire and not among the parts")
        where.setdefault(ref, {}).setdefault(pin, []).append((name, label))
    if name and len(pins) < 2:
        fault(f"the wire {name} has one end")
for ref, what in parts.items():
    pins = where.get(ref, {})
    maker = next((v.split() for k, v in NAMES.items() if k in what), None)
    ways = re.match(r"(\d+) ways", what)
    named = next((v.split() for k, v in PINS.items() if k in what), None)
    if maker:
        want = [str(n) for n in range(1, len(maker) + 1)]
        for n, label in zip(want, maker):
            for _, given in pins.get(n, []):
                if given != label:
                    fault(f"{ref}.{n} is {label}, the page says {given}")
    elif ways or named:
        want = named or [str(n) for n in range(1, int(ways[1]) + 1)]
    elif ref.startswith("TP"):
        want = [None]
    else:                                   # a resistor, a capacitor, a coil, a button, a beeper
        ends = [w for w, _ in pins.get(None, [])]
        if len(ends) != 2 or ends[0] == ends[1] or len(pins) != 1:
            fault(f"{ref} does not join two wires: {ends}")
        continue
    for n in want:
        if len(pins.get(n, [])) != 1:
            fault(f"{ref}.{n} stands on {len(pins.get(n, []))} wires")
    for n in set(pins) - set(want):
        fault(f"{ref} has no pin {n}")

# The STM32: the table on the board's page against the circuit.
cpu = next(r for r, w in parts.items() if "STM32H562VGT6" in w)
used = {label: w[0][0] for w in where[cpu].values() for label in [w[0][1]]
        if re.fullmatch(r"P[A-H]\d+", label)}
said = set()
for head, row in tables(README):
    cells = row[1:2] if head[:2] == ["function", "pins"] else \
        row[:1] if head[:2] == ["pins", "cheap"] else []
    for a in re.finditer(r"P([A-H])(\d+)(?:–P\1(\d+))?", " ".join(cells)):
        said |= {f"P{a[1]}{n}" for n in range(int(a[2]), int(a[3] or a[2]) + 1)}
ends = dict(zip(ENDS[::2], ENDS[1::2]))
if not set(used) == said == set(ends):
    fault(f"the STM32's pins differ: {set(used) ^ said | said ^ set(ends)}")


def reach(name):
    """The pins on a wire and behind the resistors on it."""
    seen, todo, found = set(), [name], set()
    while todo:
        w = todo.pop()
        if w in seen or w in SUPPLIES or not w:
            continue
        seen.add(w)
        for ref, pin, _ in wires[w]:
            found.add(f"{ref}.{pin}")
            if ref[0] == "R":
                todo += [x for x, _ in where[ref][None]]
    return found


for pin, end in ends.items():
    if pin in used and end not in reach(used[pin]):
        fault(f"{pin} does not lead to {end}")


# ---- what the parts set ----
def value(ref):
    a = re.match(r"([\d.]+) (mΩ|Ω|kΩ|MΩ|pF|nF|µF|µH)", parts[ref])
    return float(a[1]) * {"mΩ": 1e-3, "Ω": 1, "kΩ": 1e3, "MΩ": 1e6, "pF": 1e-12, "nF": 1e-9,
                          "µF": 1e-6, "µH": 1e-6}[a[2]]


def divider(pin, top, bottom):
    """The voltage at the top that gives (min, typical, max) at the pin; resistors of 1 %."""
    k = value(top) / value(bottom)
    return (pin[0] * (1 + k * .99 / 1.01), pin[1] * (1 + k), pin[2] * (1 + k * 1.01 / .99))


rows = []


def say(what, text, need, holds, source):
    rows.append((what, text, need, source))
    if not holds:
        fault(f"out of its bounds: {what}: {text}, has to be {need}")


def three(v, unit, digits=2):
    return f"{v[1]:.{digits}f} {unit} ({v[0]:.{digits}f} to {v[2]:.{digits}f})"


EMPTY, FULL, CHARGER, CUT = 5.6, 7.3, 7.3, 7.5     # two cells: empty, full, the charger, U1's cut
UP, DOWN = (1.183, 1.20, 1.223), (1.076, 1.09, 1.116)
EFUSE = "TI SLVSFC9C, 6.5"
BUCK = (.985, 1, 1.025)                             # with the slow pace at light load
v5, v33 = divider(BUCK, "R201", "R202"), divider(BUCK, "R221", "R222")
v12 = divider((.588, .6, .612), "R241", "R242")
say("5 V, U3", three(v5, "V"), "4.75 to 5.25 V", v5[0] > 4.75 and v5[2] < 5.25,
    "TI SNVSBZ4A, 7.8")
say("3.3 V, U4", three(v33, "V"), "3.13 to 3.47 V, the lasers", v33[0] > 3.13 and v33[2] < 3.47,
    "TI SNVSBZ4A, 7.8; ST DS14161")
say("12 V, U5", three(v12, "V"), "11.4 to 12.6 V", v12[0] > 11.4 and v12[2] < 12.6,
    "TI SLVSFP3C, 7.5")
on, off = divider(UP, "R122", "R123"), divider(DOWN, "R122", "R123")
say("the charger is let in from, U2", three(on, "V"), f"under {EMPTY} V, two empty cells",
    on[2] < EMPTY, EFUSE)
top = divider(UP, "R124", "R125")
say("a charger is cut off over, U2", three(top, "V"), f"over {CHARGER} V", top[0] > CHARGER, EFUSE)
say("the charger's current, U2 of 750 Ω", "4.45 A (3.96 to 4.84)", "R126 = R248 = 750 Ω",
    value("R126") == value("R248") == 750, EFUSE)
gate = [v * value("R121") / (value("R120") + value("R121")) for v in (CHARGER, 28)]
say("gate of Q3 with a charger in", f"{gate[0]:.2f} V; {gate[1]:.1f} V at 28 V",
    "over 2.5 V, under 12 V", gate[0] > 2.5 and gate[1] < 12, "AOS AO3400A rev. 3.1")
on, off = divider(UP, "R244", "R245"), divider(DOWN, "R244", "R245")
say("the ROCK gets its 12 V from, U6", three(on, "V"), f"under {v12[0]:.1f} V", on[2] < v12[0],
    EFUSE)
say("U6 lets go under", three(off, "V"), f"over {CUT} V, the most the cells give", off[0] > CUT,
    EFUSE)
top = divider(UP, "R246", "R247")
say("U6 cuts off over", three(top, "V"), f"over {v12[2]:.1f} V", top[0] > v12[2],
    EFUSE)

# The loop of U5: eq. 12 to 14 of its sheet; a 22 µF of 25 V keeps 5.83 µF at 12 V (Samsung).
out = [r for r, _, _ in wires["12V_RAW"] if r[0] == "C" and parts[r].startswith("22 µF")]
cap, amps, coil = 5.83e-6 * len(out), 3.0, value("L203")
rest = EMPTY / v12[1]
cross = value("R243") * rest * .6 * 180e-6 * 13.5 / (2 * math.pi * v12[1] * cap)
zero = v12[1] / amps * rest ** 2 / (2 * math.pi * coil)
say("the loop of U5 crosses at", f"{cross / 1e3:.1f} kHz", f"under {zero / 5e3:.1f} kHz",
    cross < min(zero / 5, 50e3), "TI SLVSFP3C, eq. 12 to 14")
lag = 1 / (2 * math.pi * value("R243") * value("C252"))
say("its zero", f"{lag / 1e3:.1f} kHz", "under the crossing", lag < cross, "the same")

limit = [v / (k * value("R404") * t) for v, k, t in zip(v33, (477e-6, 450e-6, 423e-6),
                                                        (1.01, 1, .99))]
say("the current limit of a motor", three(limit, "A"), "under 6 A, the driver's peak",
    limit[2] < 6, "TI SLVSF66A, 6.3, 6.5 and 7.3.3")
pull = 1 / (1 / value("R411") + 3 / 100e3)
run = v33[0] * pull / (pull + value("R410") * 1.01)
say("the wire RUN, awake", f"{run:.2f} V at least", "over 1.5 V", run > 1.5, "TI SLVSF66A, 6.5")
fall = pull * value("C413") * 1.1 * math.log(v33[2] / .5)
say("the motors and the servo lose power in", f"{(fall + 1e-3) * 1e3:.1f} ms", "under 3 ms",
    fall + 1e-3 < 3e-3, "TI SLVSF66A, SLVSD76C")
gate = v33[0] * value("R502") * .99 / (value("R502") * .99 + value("R501") * 1.01)
say("gate of Q4", f"{gate:.2f} V at least", "over 2.5 V", gate > 2.5, "AOS AO3400A rev. 3.1")
light = [(v - f) / (value("R701") * t) for v, f, t in zip(v33[1:], (1.25, 1.0), (1, .99))]
say("the light of one line sensor", f"{light[0] * 1e3:.0f} mA ({light[1] * 1e3:.0f} at the most)",
    "under 60 mA", light[1] < .06, "Vishay 83760")
say("the lights of all 16", f"{light[0] * 16:.2f} A ({light[1] * 16:.2f} at the most)",
    "from the 3.3 V", light[1] * 16 < 1, "from the row above")

keep = int((4e-3 - 2.4 / 10e3) / ((v33[2] - .4) / 10e3))
say("rangefinders on the bus that may keep their 10 kΩ", f"{keep} at the most", "4 of 16 lose it",
    keep == 12, "ST DocID029104, table 10: 4 mA")

store = sum(value(r) for r in {r for r, _, _ in wires["VBAT"] if r[0] == "C"}
            & {r for r, _, _ in wires["GND"]}) * 1.2
spike = store * FULL / 50
say("the start: the capacitors draw over 50 A for", f"{spike * 1e6:.0f} µs at the most",
    "well under U1's 183 µs", spike < 60e-6, f"{store * 1e6:.0f} µF at {FULL} V")
heat = 15 ** 2 * 2.9e-3
say("heat of Q1 and of Q2 at 15 A", f"{heat:.2f} W each at the most", "under 1 W", heat < 1,
    "TI SLPS497A")
say("heat of R101 at 15 A", f"{225 * value('R101'):.2f} W", "under 2 W", 225 * value("R101") < 2,
    "YAGEO PA")

chips = sum(1 for w in parts.values() if any(k in w for k in NAMES))
print(f"{len(parts)} parts, {len(wires) - 1} wires, {len(used)} pins of the STM32 in use.")
print("Every pin is on one wire or left open on purpose, the names are the makers'."
      if not faults else "\n".join(["FAULTS:"] + faults))
print()
print("| what | value | has to be | from |")
print("|---|---|---|---|")
for row in rows:
    print("| " + " | ".join(row) + " |")
sys.exit(bool(faults))
