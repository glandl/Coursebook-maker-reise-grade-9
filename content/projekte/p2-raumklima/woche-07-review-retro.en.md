+++
title = "Week 7 · Review and Retrospective"
weight = 7
+++

**Today:** The finale of P2. You present your sensor nodes, look back at your teamwork in the **retrospective**, and close out your learning journal for this project.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- Your team has presented the sensor node and received feedback.
- You've given written feedback to at least one other team.
- Your team has 1–2 concrete resolutions for P3.
- Your journal for P2 is complete, with a project review and self-assessment, and committed.
{{% /notice %}}

## 1. Setup and tech check (10 min)

- Sensor node (or a spare device, if yours is already on the wall and should stay there) ready for the demo, photo/video of the mounted device on the projector.
- Data-path diagram and a code excerpt ready (team repository open in the browser).
- The Datasette analysis from week 6 ready to show.
- The team order is on the board. Each person is **assigned a team** to give written feedback to.

## 2. Presentations (45 min)

Per team **3 minutes presentation + 2 minutes questions**:

| Time | Content |
|------|---------|
| 0:45 | Show the sensor node (photo/video of mounting), traffic-light demo |
| 0:45 | Data-path diagram and a code excerpt you're proud of |
| 0:45 | One result from your analysis (week 6): when is the air worst, what do you recommend? |
| 0:30 | Learned and difficult: a real stumbling block (soldering, case, network) |
| 0:15 | Outlook |

**Feedback card** (for the assigned team):

```markdown
Team: ...

I like: ...
I wonder: ...
What if: ...

The analysis showed that ... (which finding?)
```

What the teacher looks for is in the [rubric templates]({{% relref "lehrkraefte/rubriken" %}}) — the same criteria as in P1, applied to the sensor node.

## 3. Retrospective (20 min)

**Start · Stop · Continue** format, as in P1 — with one difference: this time also look back at your **resolutions from the P1 retro**. Did you carry them out?

| Step | Time | What happens |
|------|------|---------------|
| Write silently | 5 min | Start / Stop / Continue, one idea per sticky note |
| Share and group | 8 min | Read out in turn, cluster similar ones |
| Decide | 5 min | 2 points per person, the highest-scoring notes become resolutions for **P3** |
| Record | 2 min | Photo, resolutions into `README.md` under **Retrospective** |

Prompts: how did soldering go as a group? Did the jigsaw help with Onshape? Was the hardware/software/case split fair?

## 4. Journal submission (15 min)

{{% notice style="primary" title="Journal task 7 · P2 project review" icon="book" %}}
File `p2/week-YYYYMMDD.md` with today's date:

```markdown
# P2 · <date> · Project review
Book page: [Week 7 · Review and Retrospective]({{% ref "projekte/p2-raumklima/woche-07-review-retro" %}})

## Our sensor node
One sentence, a photo of the mounted device, link to the team repository.

## My best contribution
A code excerpt or a part of the case you made yourself, and what's good about it.

## Self-assessment
| I can ... | 1 | 2 | 3 | 4 | Evidence (link) |
|-----------|---|---|---|---|-----------------|
| name the path of a reading from collection to analysis (sensor → Wi-Fi → broker → server → Datasette) | | | | | |
| put a device with sensors and basic network functionality into operation | | | | | |
| explain the basic idea of a local network and a simple protocol (MQTT), and independently connect a device | | | | | |
| explain which factors affect a digital system's energy use, and judge a system accordingly | | | | | |
| create a digital artifact (the case) and reuse third-party parts while respecting licensing | | | | | |

1 = not yet · 2 = with help · 3 = independently · 4 = can explain it to others

## Retrospective
Your team's resolutions for P3, and one personal resolution.

## Feedback
The feedback from the presentation, in one sentence, and what you think of it.
```
{{% /notice %}}

**Checklist before the final commit:**

- [ ] Every P2 double lesson has an entry `p2/week-YYYYMMDD.md`.
- [ ] Journal tasks 1–7 are answered, except for lessons you missed (there, "Absent.").
- [ ] Images are in `images/` and display correctly.
- [ ] The team repository's `README.md` has sections **Hardware**, **Case**, **Path of the Data** and **Retrospective**.
- [ ] No passwords (MQTT credentials!) committed to the repository.

Commit message: `P2 <date>: project review, P2 submission`.

## 5. Final quiz P2

{{< quiz title="Final quiz · P2 Indoor Climate" >}}
{{< question correct="2" >}}
What path does a reading take from the sensor to the analysis?
---
Sensor → Datasette → Mosquitto → SQLite
Sensor → Pico → Mosquitto broker → ingest.py → SQLite → Datasette
Sensor → Wi-Fi router → Datasette directly
Sensor → Pico → USB cable → PC → Excel
---
The Pico reads the sensor, publishes via MQTT to the broker, `ingest.py` subscribes and stores in SQLite, Datasette reads from there.
{{< /question >}}
{{< question correct="4" >}}
Why doesn't the sensor node need its own real-time clock?
---
Because the SCD41 delivers the time too.
Because time doesn't matter in P2.
Because MQTT automatically generates timestamps.
Because the server sets the timestamp itself when it receives each message.
---
The time comes from the server, not the board — that saves hardware and avoids a wrongly set clock.
{{< /question >}}
{{< question correct="1" >}}
Why does the SCD41 logic (`traffic_light_color`) live in `logic.py` instead of directly in the main program?
---
So it can be tested without hardware, just like in P1.
Because `main.py` would otherwise be too long.
Because `logic.py` runs faster.
It doesn't matter, as long as the code runs.
---
Same separation as in P1: logic with no hardware import can be checked on the PC.
{{< /question >}}
{{< question correct="3" >}}
A team wants its sensor node to send more often to make the data "more precise." What speaks against that?
---
Sending more often is technically impossible.
The SCD41 can only measure once a minute.
It raises energy use and network load without really improving the analysis (hourly averages).
The broker allows at most one message per hour.
---
Exactly the trade-off from week 6: more data isn't automatically better if it only costs resources.
{{< /question >}}
{{< question correct="2" >}}
Why does the case only count as **supplementary** evidence for TA 08/TA 09, not as the main evidence?
---
Because it's badly designed.
Because the curriculum text (sheet 2) contains no CAD/3D wording, the main evidence sits in P5 and P1 respectively.
Because only some teams build a case.
Because Onshape isn't an approved tool.
---
See ADR 0003: only the current curriculum version counts, and it names no CAD at this point.
{{< /question >}}
{{< /quiz >}}

## Outlook: P3 AI Lab

You now have a measuring network that keeps collecting real data — exactly the kind of dataset you can find patterns in. [P3 AI Lab]({{% relref "projekte/p3-ki-labor" %}}) is about decision trees, machine learning and neural networks. Your indoor-climate data shows up there as a practice dataset, before it takes center stage again in **P4** (SQL) and **P5** (web dashboard). Take today's retrospective resolutions with you.
