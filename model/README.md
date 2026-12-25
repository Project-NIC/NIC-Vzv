<div align="center">

# The model

**The robot part by part, and where each thing sits.**

↑ [VZV](../README.md)

</div>

---

![VZV from four sides](../pictures/VZV.png)

The files are the source of the model in the text format of Claude's *3D Builds*:
[`main.asm.txt`](main.asm.txt) puts the parts together, one `*.part.txt` describes each part. Their
names and notes are in Czech. Lengths are in millimetres; x is across, y grows to the back, z up;
the front axle is at y = 17.

| files | what |
|---|---|
| `podvozek`, `karoserie`, `kapota`, `kabina` | chassis, yellow body, hood, cab |
| `stozar`, `sane`, `lista`, `pricka` | mast, the lift's carriage with the fork, the rail under the rim, crossbar |
| `zdvih_motor`, `sroub`, `matice`, `tyc` | the lift: motor, screw, nut, rod |
| `motor`, `kolo`, `ozdobne_kolo` | drive motor, front wheel, a wheel only for looks |
| `zadni_vidlice`, `zadni_kolo`, `osa_kola`, `lozisko`, `servo`, `drzak_serva` | the double wheel at the back: its pivot, one of its wheels, axle, bearing, servo, holder |
| `pocitac`, `ridici_deska`, `baterie`, `zavazi` | computer, our board, battery, steel weights |
| `kamera`, `kamera_csi`, `dalkomer`, `cidla_cary`, `spinac` | cameras, rangefinder, line sensors, switch |
| `tlacitko`, `tlacitko_start` | stop button, start button |
| `majak`, `svetlo`, `modre_svetlo` | beacon, headlight, blue light for backing |

The [cheap](../cheap/README.md) and the [middle](../middle/README.md) version share one chassis, and
[`small.py`](small.py) writes the files of either: `python3 small.py cheap FOLDER`.

The robot is 295 mm long, 205 mm wide and 249 mm high with the lift down. Printed parts are counted
as solid, so the real robot will be lighter. Bought parts are simple shapes; a note `rough` in a
file marks a size that is an estimate. Neither the strength nor the tipping has been tried on the
model.
