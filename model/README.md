<div align="center">

# The model

**The robot part by part, and where each thing sits.**

↑ [NIC-VZV](../README.md)

</div>

---

![VZV from four sides](../pictures/VZV.png)

This is the expensive version. The other two are made from it by [`cheaper.py`](cheaper.py). The
cheapest one is another robot with a model of its own in the same format, in
[`cheapest/model/`](../cheapest/model/main.asm.txt); `s_plechovkami.asm.txt` there adds three cans.

The files are the source of the model in the text format of Claude's *3D Builds*:
[`main.asm.txt`](main.asm.txt) puts the parts together, one `*.part.txt` describes each part. Their
names and notes are in Czech. Lengths are in millimetres; x is across, y grows to the back, z up;
the front axle is at y = 17.

| files | what |
|---|---|
| `podvozek`, `karoserie`, `kapota`, `kabina` | chassis, yellow body, hood, cab |
| `stozar`, `sane`, `lista`, `pricka` | mast, the lift's carriage with the fork, the rail under the rim, crossbar |
| `zdvih_motor`, `sroub`, `matice`, `tyc` | the lift: motor, screw, nut, rod |
| `motor`, `kolo` | drive motor, front wheel |
| `zadni_vidlice`, `zadni_kolo`, `osa_kola`, `lozisko`, `servo`, `drzak_serva` | the double wheel at the back: its pivot, one of its wheels, axle, bearing, servo, holder |
| `pocitac`, `ridici_deska`, `clanek` | computer, our board, one of the two cells of the battery |
| `konektor` | connector for the charger |
| `nosic_kamer`, `luzko_kamery` | what holds the front and the rear cameras, only on the expensive one |
| `kamera`, `kamera_csi`, `dalkomer`, `cidla_cary`, `spinac` | cameras, rangefinder, line sensors, switch |
| `tlacitko`, `tlacitko_start` | stop button, start button |
| `majak`, `svetlo`, `modre_svetlo` | beacon, headlight, blue light for backing |
| `antena` | the Wi-Fi antenna, inside the cab |

**One base for all.** `python3 cheaper.py cheap FOLDER` or `middle FOLDER` copies the parts, leaves
out the computer and the cameras and adds the wireless module and the eyes of that version: bumpers
and corners with rangefinders for the [cheap](../cheap/README.md) one, a hat with eight lasers for
the [middle](../middle/README.md) one.

**The computer has its connectors to the back,** because only between the cells is there room for
the plugs of the two front cameras. They go into its two USB 2.0 ports, each on a bus of its own
([schematic](https://dl.radxa.com/rock5/5t/docs/hw/radxa_rock5t_schematic_v1.2_20250109.pdf),
sheet 3). Its outline, holes and connectors are from
[Radxa's drawing](https://docs.radxa.com/en/rock5/rock5t/download) of the board 1.2.

The expensive one is 295 mm long, 205 mm wide and 249 mm high with the lift down; the cheap one 297
× 205 × 236 mm, the middle one 295 × 205 × 272 mm. The weights count printed parts as printed, not
as solid. Bought parts are simple shapes; a note `rough` in a file marks a size that is an estimate.
Wires are not drawn. Neither the strength nor the tipping has been tried on the model.
