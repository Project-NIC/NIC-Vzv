<div align="center">

<img src="pictures/VZV.png" width="600" alt="VZV"/>

★ N.I.C. ★

# VZV

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Malý samostatný vysokozdvižný vozík, který sbírá plechovky** — sám je najde, jezdí po čarách
hřiště a vozí je domů po dvou. Má tři verze na jednom společném základu. Vzniká pro soutěž Ketchup
House na Robotickém dni v Praze.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.1:** mechanika je v modelu, logika desky a programy jsou popsané a zápas je
> odsimulovaný na počítači. Nic není postavené ani změřené.

## Co to je

- **Zvedá, nesvírá.** Vidlice objede plechovku a dvě lišty ji vezmou pod horním lemem.
- **Vidí dokola:** čtyřmi kamerami, osmi lasery, nebo 16 dálkoměry.
- **Jezdí podle čar.** Každou čáru potká 16 čidel pod robotem; zpoždění v počítači ho z ní nikdy
  nevyhodí.
- **Zatáčí jako vysokozdvih:** vpředu dvě poháněná kola, vzadu řízené dvojkolo. Otočí se na místě.
- **Při couvání pípá,** za sebou svítí na zem modrý proužek. Nechybí bílá světla dopředu a oranžový
  maják na střeše.

Asi 30 × 20,5 × 25 cm, 2,0 až 2,2 kg, 0,44 m/s.

## Tři verze, jeden základ

Podvozek, karoserie, kola, zdvih, baterie, deska i její program jsou stejné.

| | [levná](cheap/README.md) | [prostřední](middle/README.md) | velká |
|---|---|---|---|
| čím vidí | 16 dálkoměrů | 8 laserů po 64 bodech | 4 kamery |
| kdo rozhoduje | STM32 na desce | STM32 na desce | ROCK 5T |
| díly asi za | 4 400 Kč | 6 300 Kč | 11 000–15 000 Kč |

## Díly

| díl | co dělá |
|---|---|
| naše deska s STM32H562 | čte čáry, řídí motory, hlídá baterii i robota; bez počítače i plánuje |
| ROCK 5T, jen velká verze | hledá plechovky, vede mapu, vybírá cestu |
| zdvih | šroub, vidlice, tři výšky |
| baterie | 2 články LiFePO4 4680, 6,4 V, 96 Wh; stojí vzadu a vyvažují plechovky |

## Jak to funguje

U velké verze posílá počítač vždy jeden krok, třeba „dopředu o dvě křižovatky“, a deska ho odjede
sama. V simulátoru sveze robot bez soupeře všech 12 plechovek za 74 s; proti soupeři, který jezdí
stejně dobře, ale plechovky zvedá výš, to končí 8 : 4. Skutečný zápas bude horší, simulátor s
chybami nepočítá.

## Kde co najdete

Stránky jsou anglicky.

| stránka | co v ní je |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | co chtějí pravidla a co chceme my |
| [`PRINCIPLE.md`](PRINCIPLE.md) | jak to funguje, s výpočty a odsimulovanými zápasy |
| [`PARTS.md`](PARTS.md) | vybrané díly s cenami |
| [`board/`](board/README.md) | logika desky: piny, tempo, spojení, stavy, poruchy |
| [`program/`](program/README.md) | co dělají programy |
| [`middle/`](middle/README.md) | prostřední verze: místo kamer obruč laserů |
| [`cheap/`](cheap/README.md) | levná verze: místo kamer dálkoměry |
| [`model/`](model/README.md) | 3D model |
| [`calc/`](calc/sums.py), [`sim/`](sim/sim.py) | výpočty a simulátor |
| [`WHY.md`](WHY.md) | co jsme zavrhli a proč |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | jak přichází změna |

## Co je otevřené

Rozměr plechovky, celé znění pravidel a zapojení desky. Všechno je v [`STATUS.md`](STATUS.md).

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod
CERN-OHL-P v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊
