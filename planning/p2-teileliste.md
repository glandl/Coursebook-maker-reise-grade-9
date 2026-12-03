# Parts list · P2 Raumklima (16 Messknoten)

For 2 classes × 8 teams = **16 Messknoten**, plus **2 spares** where a part can break or go missing. Decided in the grilling session of 2026-12-03 (see `PLAN.md`, section "Gehäuse and the P2 Messknoten"). Quantities are per order; prices vary too much to list.

The Pico 2 W comes from P1: each team keeps its board, and it stays in the Messknoten until the end of the school year. The P1 Gadgets are taken apart for that, unless a team has a second board.

## Per Messknoten (order 18)

| Part | Qty per node | Order | Requirement |
|------|-------------|-------|-------------|
| **SCD41** CO₂ sensor on a breakout board | 1 | 18 | **SCD41, not SCD40** (SCD40 is only specified up to 2000 ppm). True NDIR sensor, I²C, works at 3.3 V, breakout with 2.54 mm pin header (soldered or included). Not CCS811/MQ-135 "eCO₂". |
| Perfboard (pads), about 50 × 70 mm | 1 | 18 (+ 16 for the P1 extension) | 2.54 mm pitch, single pads, ideally with mounting holes |
| LED 5 mm red / yellow / green | 1 each | 20 each | traffic light on GP15 / GP13 / GP12 |
| Resistor 220 Ω | 3 | 60 | for the LEDs (Kurs-Verkabelung) |
| Push button | 1 | 4 spare | already in the P1 stock; GP14 |
| Male pin header strip, 2.54 mm, 40 pins | 1 | 20 | cut to length on the perfboard |
| Jumper cables **female-to-female**, 10–15 cm | ~10 | 2 × 120-packs | Pico ↔ perfboard (5–6), Pico ↔ SCD41 (4: 3V3, GND, SDA GP4, SCL GP5) |
| USB power supply 5 V, ≥ 1 A, USB-A | 1 | 18 | one per room, stays plugged in |
| **Micro-USB** cable, 1.5–2 m | 1 | 18 | the Pico 2 W has micro-USB, not USB-C |
| Self-tapping screws for plastic, M2.5 or M3 × 8 mm | 4–6 | 1 box of 100 | perfboard and Pico into the Gehäuse |
| Wall mounting | 1 set | 18 | ask the caretaker: screws + anchors, or adhesive strips if drilling isn't allowed |

## For the class (soldering and printing)

| Part | Qty | Note |
|------|-----|------|
| Lead-free solder, ⌀ 0.8–1 mm, flux core | 2 × 100 g | |
| Desoldering braid | 2 | |
| Soldering stations | one per pair at work | count the stations you have; students solder in pairs |
| Safety glasses | one per person soldering | |
| Fume extractor, or a room with open windows | 1+ | |
| Multimeter with continuity beep | 4+ | |
| Digital calliper | 4+ | for measuring before designing the Gehäuse |
| PLA filament | about 2–3 kg | ~60–100 g per Gehäuse, plus test prints and the P1 extension |

## Server

No hardware to buy: everything runs as Docker containers on the school's on-prem server (see `server/README.md`).
