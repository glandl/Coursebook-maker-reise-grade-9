+++
title = "P2 · Indoor Climate / IoT"
weight = 20
aliases = ["/projekte/p2-wetterstation/"]
+++

**Duration:** ~7 weeks · **Team:** same as in P1 · **Board:** Raspberry Pi Pico 2 W · **Topic areas:** 04, 05, 01, 11 (supplementary 08)

## What is it about?

How good is the air in our classrooms? Every team builds a **sensor node**: a Pico 2 W with a **CO₂ sensor** (SCD41) that also measures temperature and humidity. A **traffic light** shows the room when it's time to open the windows. Over the school Wi-Fi the node sends its readings to the **school server**, where they are stored.

Together, all sensor nodes form a **measuring network** across the school. They stay up until the end of the school year. You keep working with the data you collect: in **P4 Data Detectives** you query it with SQL, in **P5 Web Portfolio** you build a web dashboard for it.

## The end product

1. A **sensor node**: Pico 2 W, SCD41 and traffic light on a soldered perfboard, in a **case** you design in Onshape and print on the school's 3D printer. It hangs in a classroom and sends data.
2. The **source code** in the team repository, structured as in P1 (`hardware.py`, `logic.py`, `main.py`, tests).
3. A diagram of the **path of the data**: from the sensor over Wi-Fi and MQTT into the database.
4. A first **analysis** of your data and an answer to the question: airing or heating, which costs how much energy?
5. A presentation at the review and your **learning journal entries**.

## Learning goals (curriculum)

| TA | Competency (curriculum wording) | Grade |
|----|--------------------------------|-------|
| 01 Data and information | examine and name the path of data from collection to analysis, and by which actors it is used and collected for which purposes. | 9 |
| 04 Systems | configure computer systems with peripherals, sensors or actuators as well as basic network functionality, and use them for real-world tasks. *(network part; the device part was P1)* | 10 |
| 05 Networks | explain the basic idea of local networks and simple protocols, and independently integrate a device into a local network. | 9 |
| 11 Responsibility | explain which technical factors (e.g. computing power, data transfer, storage) affect the energy and resource consumption of digital systems, and design systems sustainably. | 9 |
| 08 Digital creativity *(supplementary)* | create and adapt digital artifacts … and reuse them responsibly with regard to intellectual property: the case. | 9 |

## Schedule (frame)

| Week | Content |
|------|---------|
| 1 | **Kickoff:** indoor climate, CO₂ and airing · user stories for the sensor node · SCD41 on the breadboard |
| 2 | **Wi-Fi and MQTT:** the sensor node sends, the readings arrive on the server |
| 3 | **Soldering:** traffic light on the perfboard · **sprint review 1** |
| 4 | **Onshape** for everyone, with the experts from the P1 extension · design the case, test print |
| 5 | Final print, assembly, **mount the sensor nodes** |
| 6 | First analysis of the data · airing or heating? How much does the node itself use? |
| 7 | **Review & Retro** |

In P2 the case has three fixed must-have stories: air has to reach the sensor (and the sensor has to be away from the warm Pico), the traffic light has to be visible from the back row, and the node has to go on the wall with a USB cable. If the case isn't ready in week 5, the node goes up without it for now.

## Tools

- [Python & Thonny]({{% relref "werkzeuge/python-thonny" %}}) and [MicroPython Boards]({{% relref "werkzeuge/micropython-boards" %}}) as in P1
- [Soldering & Perfboard]({{% relref "werkzeuge/loeten" %}}) — week 3
- [Onshape]({{% relref "werkzeuge/onshape" %}}) — week 4

- [Bausteine: SCD41]({{% relref path="werkzeuge/bausteine/scd41-sensor" lang="de" %}}) (DE) and [WLAN/MQTT]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}) (DE) — weeks 1–2
