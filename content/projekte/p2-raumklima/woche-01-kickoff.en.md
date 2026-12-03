+++
title = "Week 1 · Kickoff: Indoor Climate, CO₂, SCD41"
weight = 1
+++

**Today:** Your gadget becomes a **sensor node**. You learn why CO₂ matters in classrooms, write requirements for the sensor node, and get the **SCD41** CO₂ sensor running for the first time.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- You can explain what CO₂ has to do with indoor air quality, and when to open the windows.
- Your team has a new team repository `p2-sensor-node-<teamname>` with user stories for the sensor node.
- The SCD41 is connected on the breadboard and delivers CO₂, temperature and humidity in the shell.
- Journal task 1 is committed.
{{% /notice %}}

## 1. Outlook P2: Indoor Climate (10 min)

Read the [project brief]({{% relref "projekte/p2-raumklima" %}}) again. Your board from P1 becomes a **sensor node**: it measures CO₂, temperature and humidity in your classroom, shows with a **traffic light** when it's time to air the room, and sends the readings over Wi-Fi to the school server. All sensor nodes together stay up until the end of the school year — you'll need this data again in **P4** and **P5**.

{{% notice style="tip" title="Which board?" %}}
The sensor node only runs on the **Raspberry Pi Pico 2 W** (the "W" stands for Wi-Fi). If you built in P1 with a micro:bit, a Pico (without W) or an Arduino, you now get a **Pico 2 W** from the teacher. If you already built with a Pico W or ESP32: the gadget gets taken apart, the sensor node gets a fresh board.
{{% /notice %}}

## 2. Why CO₂? (15 min)

In a classroom full of people, the CO₂ concentration rises steadily — exhaled air contains far more CO₂ than the surrounding air. CO₂ itself isn't dangerous at these levels, but it's a good **indicator**: a lot of CO₂ in the air means the room hasn't been aired for a while, and other things accumulate along with it (smells, aerosols, stale air) that are harder to measure directly.

Austria's environment agency (Umweltbundesamt) recommends keeping the classroom CO₂ concentration below **1000 ppm** (parts per million) on average. Outdoor air is around **420 ppm**.

| Range | Meaning |
|-------|---------|
| up to 1000 ppm | good air (**green**) |
| 1000–2000 ppm | air the room (**yellow**) |
| over 2000 ppm | air the room now! (**red**) |

**Discuss as a team:** When have you already noticed "stuffy air" in a classroom today (tired, headache, stuffy)? What do you think the CO₂ level is right here, right now?

## 3. User stories for the sensor node (20 min)

Create a new, **private** team repository `p2-sensor-node-<teamname>` (invite collaborators as in P1), with a `REQUIREMENTS.md`. The sensor node has **three fixed must-have stories**, the same for every team — enter them unchanged:

```markdown
# Sensor node <team name>

## Must-have (same for every team)

### M1 · Traffic light shows the air quality
As a person in the classroom I want to see at a glance whether the room needs airing,
so that I don't have to look up the exact value.
- [ ] Below 1000 ppm it shows green, 1000–2000 ppm yellow, above 2000 ppm red.
- [ ] The traffic light is visible from the back row.

### M2 · Readings arrive at the server
As a teacher I want to see the readings from every room in one place,
so that I can spot trends over the day and the year.
- [ ] At least once a minute a reading with CO2, temperature and humidity arrives at the server.

### M3 · Case protects and holds
As a person in the classroom I want the sensor node to hang securely on the wall,
so that it can't fall on anyone and nobody accidentally pulls the cable.
- [ ] The sensor node hangs firmly on the wall, the USB cable can be plugged in with the case closed.

## Your own stories (should-have/could-have)
<What else do you want? e.g. a button to send a reading manually,
a second display for the exact number, an alarm tone at red.>
```

Add **2–3 of your own** should-have or could-have stories, e.g. an exact numeric display or a button. Set up a Kanban board (as in P1), pick cards for sprint 1 (weeks 1–3).

## 4. SCD41 on the breadboard (35 min)

Wire up the sensor per [Baustein: SCD41]({{% relref path="werkzeuge/bausteine/scd41-sensor" lang="de" %}}) (DE) (four wires, I²C on GP4/GP5) and save `scd41.py` **to the board**.

{{% notice style="note" title="German function names" %}}
`scd41.py` is the Baustein file itself, written in German (the Bausteine section is German-only for now, see [Werkzeuge]({{% relref "werkzeuge" %}})). Its function names (`start`, `bereit`, `lesen`) stay German even on this English page, because you save the exact same file to your board that the German page links to — renaming the functions here would break the import.
{{% /notice %}}

```python
from scd41 import start, bereit, lesen
import time

start()
while True:
    if bereit():
        result = lesen()
        if result:
            co2, temperature, humidity = result
            print(co2, "ppm ·", temperature, "°C ·", humidity, "%")
    time.sleep_ms(200)
```

**Try it:** Breathe (carefully, not directly on it) near the sensor. How fast does the value rise, how fast does it drop again? Hold the sensor briefly inside a closed fist.

{{% expand title="The value stays around 420 ppm" %}}
That's the normal value for outdoor air or a well-aired room — the sensor is working correctly. To see a higher value, you need either many people in the room over a longer time, or breath close to the sensor.
{{% /expand %}}

**Team task:** Write a function `traffic_light_color(co2)` that returns `"GREEN"`, `"YELLOW"` or `"RED"` (thresholds from the table above). That's pure logic, with no hardware involved — you can already test it on the PC against a few sample values (`traffic_light_color(500)`, `traffic_light_color(1500)`, `traffic_light_color(2500)`). Next week it goes into your `logic.py`.

{{% expand title="Hint" %}}
```python
def traffic_light_color(co2):
    if co2 < 1000:
        return "GREEN"
    if co2 < 2000:
        return "YELLOW"
    return "RED"
```
{{% /expand %}}

## 5. Journal task 1 · P2 (15 min)

{{% notice style="primary" title="Journal task 1 · Indoor climate kickoff" icon="book" %}}
```markdown
# P2 · <date> · Kickoff
Book page: [Week 1 · Kickoff: Indoor Climate, CO₂, SCD41]({{% ref "projekte/p2-raumklima/woche-01-kickoff" %}})

## CO2 and airing
In your own words: why is CO2 a good indicator of air quality?
At what value should you air the room?

## Our sensor node
Link to the new team repository. Your own should-have/could-have stories.

## SCD41
Screenshot of the shell with CO2/temperature/humidity values.
What happened when you breathed towards the sensor?

## What worked / where you got stuck
```
{{% /notice %}}

Commit message: `P2 <date>: indoor climate kickoff`.

## Check yourself

{{% expand title="Why isn't a VOC sensor (e.g. an SCD40) good enough for the sensor node?" %}}
The SCD40 only estimates CO₂ indirectly through volatile organic compounds, and tops out at 2000 ppm. The SCD41 measures CO₂ directly with an optical method (NDIR) and gives real readings across the full range you need.
{{% /expand %}}

{{% expand title="Why do the SCD41 and a possible OLED display share the same two pins (GP4/GP5)?" %}}
Both sit on the same **I²C bus**. I²C lets several devices share the same two wires, because each device has its own address (SCD41: 0x62). The bus itself only needs two pins, no matter how many devices hang off it.
{{% /expand %}}

## Before next week

- Commit journal task 1, finish `REQUIREMENTS.md`.
- `traffic_light_color(co2)` done and tried out on the PC.
- Ask the teacher for your **team code** and the **MQTT password** for next week.
