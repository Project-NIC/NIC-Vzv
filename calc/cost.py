"""NIC-VZV: what the versions cost, added up from the prices in PARTS.md.

Dollars at 22 CZK, one piece of each. The three forklifts: the wireless module, its antenna and the
charger are left out, what PARTS.md marks open is in REST. Dirt Cheap has every part in its own
table. Says so when the table in PARTS.md differs.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = open(os.path.join(HERE, "..", "PARTS.md"), encoding="utf-8").read()
DOLLAR, REST = 22, 900      # CZK; REST is an estimate: the bare board, plugs, printing, the open


def price(part, cell):
    """Lowest and highest in CZK; '3 × ...' with a price 'each' counts three times."""
    a = re.fullmatch(r"(\$?)([\d .]+?)(?:–([\d .]+?))?(?: CZK)?( each)?", cell)
    if not a:
        return 0, 0
    k = (DOLLAR if a[1] else 1) * (int(part.split(" ×")[0]) if a[4] else 1)
    return tuple(k * float(x.replace(" ", "")) for x in (a[2], a[3] or a[2]))


sums, group = {}, None
for line in PAGE.split("\n"):
    if line.startswith("#"):
        group = "Dirt Cheap" if "Dirt Cheap" in line else "base"
        if "Wireless" in line or "What they cost" in line:
            group = None
    cells = [c.strip() for c in line.strip("|").split("|")]
    if not line.startswith("|") or len(cells) != 4 or not group:
        continue
    named = re.fullmatch(r"\*\*the (\w+) one\*\*", cells[0])
    if named:
        group = named[1]
    low, high = sums.get(group, (0, 0))
    a, b = price(cells[0], cells[2])
    sums[group] = low + a, high + b


def text(low, high, step):
    low, high = (f"{round(x / step) * step:,}".replace(",", " ") for x in (low, high))
    return f"{low} CZK" if low == high else f"{low}–{high} CZK"


base, own = sums["base"], sums["Dirt Cheap"]
rows = [f"| Dirt Cheap | – | {text(*own, 5)} | **{text(*own, 500)}** |"]
for name in ("cheap", "middle", "expensive"):
    low, high = (base[i] + sums[name][i] + REST for i in (0, 1))
    if high - low < 500:
        low = high = (low + high) / 2
    rows += [f"| {name} | {text(*base, 5)} | {text(*sums[name], 5)} | **{text(low, high, 500)}** |"]
for row in rows:
    print(row if row in PAGE else row + "   <- PARTS.md says otherwise")
