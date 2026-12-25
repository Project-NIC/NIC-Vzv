<div align="center">

<img src="pictures/VZV.png" width="600" alt="VZV"/>

★ N.I.C. ★

# VZV

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Malý samostatný vysokozdvižný vozík, který sbírá plechovky** — najde je čtyřmi kamerami, jezdí po
čarách hřiště a vozí je domů po dvou. Vzniká pro soutěž Ketchup House na Robotickém dni v Praze.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.1:** mechanika je v modelu, logika desky a programy jsou popsané a zápas je
> odsimulovaný na počítači. Nic není postavené ani změřené.

## Co to je

- **Zvedá, nesvírá.** Vidlice objede plechovku a dvě lišty ji vezmou pod horním lemem.
- **Vidí dokola.** Dvě kamery koukají ze střechy dozadu, dvě z vršku zdvihu dopředu.
- **Jezdí podle čar.** Každou čáru potká 16 čidel pod robotem; zpoždění v počítači ho z ní nikdy
  nevyhodí.
- **Zatáčí jako vysokozdvih:** vpředu dvě poháněná kola, vzadu řízené dvojkolo. Otočí se na místě.
- **Při couvání pípá,** za sebou svítí na zem modrý proužek. Nechybí bílá světla dopředu a oranžový
  maják na střeše.

29,5 × 20,5 × 25 cm, asi 2,8 kg, 0,44 m/s, díly zhruba za 10 000–15 000 Kč.

## Díly

| díl | co dělá |
|---|---|
| ROCK 5T | hledá plechovky, vede mapu, vybírá cestu |
| naše deska s STM32H562 | čte čáry, řídí motory, hlídá baterii i robota |
| zdvih | šroub, vidlice, tři výšky |
| baterie | 4 články LiFePO4, 12,8 V, 42 Wh |

## Jak to funguje

Počítač posílá vždy jeden krok, třeba „dopředu o dvě křižovatky“, a deska ho odjede sama. V
simulátoru sveze robot bez soupeře všech 12 plechovek za 74 s; proti soupeři, který jezdí stejně
dobře, ale plechovky zvedá výš, to končí 8 : 4. Skutečný zápas bude horší, simulátor s chybami
nepočítá.

## Kde co najdete

Stránky jsou anglicky.

| stránka | co v ní je |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | co chtějí pravidla a co chceme my |
| [`PRINCIPLE.md`](PRINCIPLE.md) | jak to funguje, s výpočty a odsimulovanými zápasy |
| [`PARTS.md`](PARTS.md) | vybrané díly s cenami |
| [`board/`](board/README.md) | logika desky: piny, tempo, spojení, stavy, poruchy |
| [`program/`](program/README.md) | co dělají oba programy |
| [`middle/`](middle/README.md) | prostřední verze: místo kamer obruč laserů, asi za 4 500 Kč |
| [`cheap/`](cheap/README.md) | levná verze: bez kamer, asi za 2 600 Kč |
| [`model/`](model/README.md) | 3D model |
| [`calc/`](calc/sums.py), [`sim/`](sim/sim.py) | výpočty a simulátor |
| [`WHY.md`](WHY.md) | co jsme zavrhli a proč |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | jak přichází změna |

## Co je otevřené

Rozměr plechovky, celé znění pravidel a napájecí část desky. Všechno je v [`STATUS.md`](STATUS.md).

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod
CERN-OHL-P v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊
