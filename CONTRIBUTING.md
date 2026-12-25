<div align="center">

# Contributing

**How a change comes into NIC-VZV.**

↑ [NIC-VZV](README.md)

</div>

---

NIC-VZV is a concept, and its pages are the design. A change is welcome: open an issue with what you
found, or a pull request against `main`. It is read, and taken in with credit in its commit.

## What helps most

Anyone who has been in Ketchup House with a robot of their own: what went wrong in the match, how
the light in the hall changes the line sensors, how the cans slide. What is open is listed in
[`STATUS.md`](STATUS.md#what-is-open).

## The pages

- **One page owns each fact.** A change goes into the page that owns it; another page may repeat
  it, never contradict it.
- **A page states the design alone:** what is, not what was or what else was weighed. What was set
  aside and why goes into [`WHY.md`](WHY.md); what is not yet decided into
  [`STATUS.md`](STATUS.md), *What is open*.
- **Every fact cites its source:** the datasheet with its revision, the standard, the paper, a
  measurement, or a script in `calc/`; and gives the figure as the source gives it.
- **The form:** English; the decimal point, a space between thousands and before the unit (3.2 V,
  12 000 mAh); lines of 100 characters at most outside tables and links.
- **Prices are rough,** only an idea of what a thing costs: a part's price beside the part, with
  where it comes from, and what a whole unit costs in the README once it is known; a price that
  decides a choice stays in the `WHY.md` that tells it. No stock: it changes faster than the pages.
- **The three READMEs go together:** a change to `README.md` is made in `README.cs.md` and
  `README.ru.md` too, in the same place.
- **Links hold:** relative links and `#anchors` keep working; a moved section takes its links with
  it.

## The code

- **The scripts,** in `calc/` and `sim/`, are Python without any library; each has its output beside
  it in a page in capitals, and a page quotes that output.
- A change to the design and a change to the scripts go together.

## Licence

By contributing you agree that your contribution is licensed as the repository is: the software
under the MIT licence ([`LICENSE`](LICENSE)); the hardware design, the pages and the pictures under
the CERN-OHL-P v2 ([`LICENSE-HW`](LICENSE-HW)).
