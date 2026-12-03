+++
title = "Week 3 · Soldering: Traffic Light on Perfboard, Sprint Review 1"
weight = 3
+++

**Today:** The **CO₂ traffic light** comes together: three LEDs, soldered onto a perfboard. On top of that comes `hardware.py` for the sensor node. The lesson ends with **sprint review 1**.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- Your sensor node has a `hardware.py` with traffic-light LEDs and (if you chose it) a button.
- Traffic light, SCD41 and sending all run together in one `main.py`.
- The traffic-light LEDs are cleanly soldered onto a perfboard and continuity-tested.
- You presented at the sprint review and adjusted the backlog for sprint 2.
{{% /notice %}}

## 1. Stand-up (5 min)

Also today: **what are we showing at the review?** At minimum: the traffic light reacts to CO₂, a reading arrives at the server.

## 2. Hardware layer for the sensor node (15 min)

The sensor node doesn't need a `hardware.py` for several boards — just the **Pico 2 W**, see [ADR 0001](https://github.com/glandl/Coursebook5-informatics/blob/master/planning/adr/0001-bausteine-pico-2-w-only.md) (DE). The traffic-light functions still go into their own `hardware.py`, separate from `scd41.py` and `wlan_mqtt.py`: that keeps `logic.py` testable, exactly as in P1. (`scd41.py` and `wlan_mqtt.py` are the German-only Baustein files from weeks 1–2, so their function names — `start`/`bereit`/`lesen`, `verbinden`/`senden` — stay German on this page too.)

**Wiring** (USB unplugged):

| Component | Connection |
|-----------|------------|
| Red LED + 220 Ω | GP15 → resistor → LED (long leg) → GND |
| Yellow LED + 220 Ω | GP13 → resistor → LED (long leg) → GND |
| Green LED + 220 Ω | GP12 → resistor → LED (long leg) → GND |
| Button (optional, for your could-have story) | GP14 ↔ GND |

```python
# hardware.py – sensor node traffic light
from machine import Pin

_red = Pin(15, Pin.OUT)
_yellow = Pin(13, Pin.OUT)
_green = Pin(12, Pin.OUT)
_button = Pin(14, Pin.IN, Pin.PULL_UP)
_previous = 1


def traffic_light(color):
    """color is 'RED', 'YELLOW' or 'GREEN'; all other LEDs turn off."""
    _red.value(1 if color == "RED" else 0)
    _yellow.value(1 if color == "YELLOW" else 0)
    _green.value(1 if color == "GREEN" else 0)


def pressed():
    """True only in the moment the button goes down."""
    global _previous
    now = _button.value()
    new = _previous == 1 and now == 0
    _previous = now
    return new
```

Test briefly on the breadboard: type `traffic_light("RED")`, then `traffic_light("YELLOW")`, then `traffic_light("GREEN")` one at a time in the shell. Exactly one LED should light up each time.

## 3. Putting it all together: `main.py` (15 min)

Your `traffic_light_color(co2)` from week 1 now moves into its own `logic.py` (a pure function, no hardware), `main.py` wires everything together:

```python
# logic.py – no imports from hardware, scd41 or wlan_mqtt!

def traffic_light_color(co2):
    if co2 < 1000:
        return "GREEN"
    if co2 < 2000:
        return "YELLOW"
    return "RED"
```

```python
# main.py
from hardware import traffic_light
from logic import traffic_light_color
from scd41 import start, bereit, lesen
from wlan_mqtt import verbinden, senden
import time

TEAM = "<your team code>"
ROOM = "<room code>"

verbinden(TEAM, "<MQTT password>")
start()

while True:
    if bereit():
        result = lesen()
        if result:
            co2, temperature, humidity = result
            traffic_light(traffic_light_color(co2))
            senden(ROOM, TEAM, co2, temperature, humidity)
    time.sleep(60)
```

**Try it:** breathe towards the sensor until the light switches to yellow or red. How long does it take to go back to green?

## 4. Soldering: the traffic light onto the board (35 min)

The three LEDs with their resistors go onto a **perfboard**, with a **pin header** to the Pico (as described in [Soldering & Perfboard]({{% relref "werkzeuge/loeten" %}})). The SCD41 stays **on its four jumper wires** from the breadboard for now — it only moves into the case in week 4/5.

1. **Plan on squared paper** (part 1 of the guide): three LEDs, three resistors, one continuous GND line, pin header with GP15/GP13/GP12 (and GP14, if you're building in the button).
2. **Solder in pairs.** Safety briefing from the teacher first, then the five steps from the guide.
3. **Continuity test** with the multimeter, **before** power goes on (3V3 against GND must not beep!).
4. Connect the Pico to the pin header via jumper wires, the SCD41 stays on the breadboard next to it, connected by jumper wires.
5. Run `main.py` again: the traffic light must work **unchanged** — the code doesn't change, only the wiring.

Photo of the soldered board into the team repository, e.g. `case/perfboard-plan.jpg` and a photo of the finished board.

## 5. Sprint review 1 (20 min)

Same format as P1: **4 minutes per team** — demo (show M1/M2: traffic light reacts, reading arrives), briefly show the path of the data, feedback from the class.

After all demos: write feedback onto new cards, re-sort the backlog, pick cards for **sprint 2** (weeks 4–6, case and analysis).

## 6. Journal task 3 (10 min)

{{% notice style="primary" title="Journal task 3 · Traffic light and soldering" icon="book" %}}
```markdown
# P2 · <date> · Soldering, Sprint Review 1
Book page: [Week 3 · Soldering: Traffic Light on Perfboard, Sprint Review 1]({{% ref "projekte/p2-raumklima/woche-03-loeten-review" %}})

## Hardware and logic, separated
Why does traffic_light_color(co2) live in logic.py and not in hardware.py?

## Soldering
Photo of the soldered board. What didn't work on the first try (cold joint, solder bridge, ...)?

## Feedback from the review
The most important feedback, and what you'll change in sprint 2 because of it.
```
{{% /notice %}}

Commit message: `P2 <date>: traffic light soldered, review 1`.

## Quiz

{{< quiz title="Quiz · Week 3 (P2)" >}}
{{< question correct="2" >}}
Why does `traffic_light_color(co2)` live in `logic.py` instead of `hardware.py`?
---
Because `logic.py` runs faster.
Because it needs no hardware and can therefore be tested without a board.
Because `hardware.py` is already full.
Because `traffic_light_color` has a return value.
---
Just like `next_state` in P1: pure logic with no hardware import can be tested on the PC.
{{< /question >}}
{{< question correct="4" >}}
The continuity test beeps between 3V3 and GND. What does that mean?
---
Everything is fine, keep connecting.
The battery is empty.
The multimeter is set up wrong.
There's a short circuit, find it before connecting power.
---
3V3 and GND must never be directly connected. If it beeps, the fault must be found before USB is plugged in.
{{< /question >}}
{{< question correct="1" >}}
Why does the SCD41 stay on the breadboard this week instead of being soldered in too?
---
Because it only moves in with the case in week 4/5; soldering it needs more space and care than necessary right now.
Because the SCD41 can't be soldered.
Because the teacher forbids it.
Because the SCD41 has no pins of its own.
---
Only the three traffic-light LEDs are soldered today. The sensor moves in later, once the case is set.
{{< /question >}}
{{< /quiz >}}

## Before next week

- Commit journal task 3, upload photos of the soldered board.
- Cards for sprint 2 on the Kanban board.
- Next week: Onshape for everyone. If you already did the P1 "case" extension, you're today's expert for the other teams (jigsaw).
