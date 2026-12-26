<div align="center">

<img src="pictures/VZV.png" width="600" alt="VZV"/>

★ N.I.C. ★

# NIC-VZV

[English](README.md) · **Čeština** · [Русский](README.ru.md)

**Malý samostatný vysokozdvižný vozík, který sbírá plechovky** — sám je najde, jezdí po čarách
hřiště a vozí je domů po dvou. Jeden robot, jedna velikost, tři verze podle ceny; a k nim
nejlevnější Dirt Cheap, která plechovky jen tlačí. Vzniká pro soutěž Ketchup House na Robotickém
dni v Praze.

[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](https://opensource.org/licenses/MIT)
[![License: CERN-OHL-P v2](https://img.shields.io/badge/License-CERN--OHL--P%20v2-red.svg)](https://ohwr.org/cern_ohl_p_v2.txt)
![Version: 0.1 — concept](https://img.shields.io/badge/version-0.1%20concept-blue.svg)

</div>

> ⚠️ **Koncept 0.1:** mechanika je v modelu, zapojení desky je navržené, programy jsou popsané a
> zápas je odsimulovaný na počítači. Nic není postavené ani změřené; viz
> [co je hotové a co chybí](#co-je-hotové-a-co-chybí).

## Co to je

- **Zvedá, nesvírá.** Vidlice objede plechovku a dvě lišty ji vezmou pod horním lemem.
- **Vidí dokola:** 16 dálkoměry, osmi lasery, nebo čtyřmi kamerami.
- **Jezdí podle čar.** Každou čáru potká 16 čidel pod robotem; zpoždění v počítači ho z ní nikdy
  nevyhodí.
- **Zatáčí jako vysokozdvih:** vpředu dvě poháněná kola, vzadu řízené dvojkolo. Otočí se na místě.
- **Při couvání pípá,** za sebou svítí na zem modrý proužek. Nechybí bílá světla dopředu a oranžový
  maják na střeše.

Asi 30 × 20,5 cm, na výšku 24 až 27 cm podle toho, co stojí na střeše, 2,0 až 2,2 kg, 0,44 m/s.

## Jeden robot, tři ceny

Podvozek, karoserie, kola, zdvih, baterie, deska i její program jsou stejné. Cenu dělá to, čím robot
vidí a kdo mu velí.

| | [levná](cheap/README.md) | [prostřední](middle/README.md) | [drahá](PRINCIPLE.md#what-the-expensive-one-sees) |
|---|---|---|---|
| | <img src="pictures/VZV-cheap.png" width="200" alt="levná verze"/> | <img src="pictures/VZV-middle.png" width="200" alt="prostřední verze"/> | <img src="pictures/VZV.png" width="200" alt="drahá verze"/> |
| **díly asi za** | **5&nbsp;000 Kč** | **7&nbsp;000 Kč** | **11&nbsp;000–15&nbsp;500 Kč** |
| čím vidí | 16 dálkoměrů | 8 laserů po 64 bodech | 4 kamery |
| co z toho ví | vzdálenosti ve 12 směrech | mapu podlahy kolem sebe | obraz celého hřiště |
| kdo velí | STM32 na desce | STM32 na desce | počítač ROCK 5T |
| vydrží asi | 12&nbsp;h při 8&nbsp;W | 12&nbsp;h při 8&nbsp;W | 3,8&nbsp;h při 25&nbsp;W |

## Dirt Cheap jen tlačí

<div align="center">

<img src="pictures/VZV-cheapest.png" width="400" alt="Dirt Cheap se třemi plechovkami"/>

</div>

Nejlevnější verze, samostatný malý robot asi za 1 000 Kč: tištěná krabička na dvou kolech, Arduino
Nano a hotové moduly z obchodu. Nemá zdvih a plechovky nehledá. Projíždí hřiště řadu po řadě a
všechno, co tam stojí, tlačí domů tyčkou nízko nad zemí. Na papíře sveze asi za minutu 11 z 12
plechovek. Víc je na [jeho stránce](cheapest/README.md).

## Díly vozíků

| díl | co dělá |
|---|---|
| naše deska s STM32H562 | čte čáry, řídí motory, hlídá baterii i robota; bez počítače i plánuje |
| ROCK 5T, jen drahá verze | hledá plechovky, vede mapu, vybírá cestu |
| zdvih | šroub, vidlice, tři výšky |
| baterie | 2 články LiFePO4 4680, 6,4 V, 96 Wh; stojí vzadu a vyvažují plechovky |
| Wi-Fi | ladění a ježdění z mobilu, v zápase nikdy; drahá verze ji má v ROCKu, ostatní v zásuvném modulu |

## Jak to funguje

U drahé verze posílá počítač vždy jeden krok, třeba „dopředu o dvě křižovatky“, a deska ho odjede
sama. U zbylých dvou si deska kroky i vybírá. V simulátoru sveze robot bez soupeře všech 12
plechovek za 74 s; proti soupeři, který jezdí stejně dobře, ale plechovky zvedá výš, to končí 8 : 4.
Skutečný zápas bude horší, simulátor s chybami nepočítá.

## Kde co najdete

Stránky jsou anglicky.

| stránka | co v ní je |
|---|---|
| [`REQUIREMENTS.md`](REQUIREMENTS.md) | co chtějí pravidla a co chceme my |
| [`PRINCIPLE.md`](PRINCIPLE.md) | jak to funguje, s výpočty a odsimulovanými zápasy |
| [`PARTS.md`](PARTS.md) | vybrané díly s cenami |
| [`board/`](board/README.md) | logika desky: piny, tempo, spojení, stavy, poruchy |
| [`board/BOARD.md`](board/BOARD.md) | zapojení desky: každá součástka a každý spoj |
| [`program/`](program/README.md) | co dělají programy |
| [`cheapest/`](cheapest/README.md) | Dirt Cheap, nejlevnější verze: samostatný robot, který jen tlačí |
| [`cheap/`](cheap/README.md) | levná verze: místo kamer dálkoměry |
| [`middle/`](middle/README.md) | prostřední verze: místo kamer obruč laserů |
| [`model/`](model/README.md) | 3D model |
| [`calc/`](calc/sums.py), [`sim/`](sim/sim.py) | výpočty a simulátor |
| [`WHY.md`](WHY.md) | co jsme zavrhli a proč |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | jak přichází změna |

## Co je hotové a co chybí

| | hotové | chybí |
|---|---|---|
| mechanika | 3D model všech tří i Dirt Cheap; při rychlé kontrole si díly nikde nepřekážejí | kabely, pojistka, třetí spínač zdvihu, pípák a uchycení kapoty v modelu; pevnost dílů |
| díly | hlavní vybrané, s cenami | LED do světel a majáku, nabíječka, hlavní vypínač, konektory |
| naše deska | logika, celé zapojení ověřené skriptem | výkres |
| programy | popsané část po části; simulátor hraje celé zápasy | samotné programy |
| výpočty | váha, převážení, baterie | jakékoli měření, nic není postavené |
| soutěž | celá pravidla 2026, v tabulce vedle toho, co VZV má | místo na nálepku na střeše, jestli stačí malé stop tlačítko, otevřená kabina; změřená plechovka kvůli vidlici |

Podrobněji je to ve [`STATUS.md`](STATUS.md).

Software pod licencí MIT, viz [LICENSE](LICENSE); návrh hardwaru, stránky a obrázky pod
CERN-OHL-P v2, viz [LICENSE-HW](LICENSE-HW).

## Poděkování

AI asistentovi Claude (Anthropic) za velkou pomoc s tímto projektem.

Vive la résistance ! ✊
