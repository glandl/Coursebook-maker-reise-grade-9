+++
title = "Week 4 · Onshape, Case Design, Test Print"
weight = 4
+++

**Today:** Unlike in P1, the case in P2 is **mandatory** for **every** team. The whole class designs together in **Onshape**, with help from teams who already did the P1 "case" extension.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- Your board (traffic light + SCD41 + Pico) is measured with a calliper.
- An Onshape document with a base, built from **variables**.
- Openings for the traffic light, the sensor and the USB cable, plus holes for wall mounting.
- A test print of the most critical spot is exported and handed to the teacher.
{{% /notice %}}

## 1. Jigsaw: experts from P1 (10 min)

If you did the P1 "case" extension, join a team that has no Onshape experience yet (one expert per team, where possible). Today experts mainly help with variables, shell and openings — they do **not** design for the other team, they show how it's done.

## 2. Four fixed case stories (10 min)

Unlike in P1, the case stories for the sensor node are **not freely chosen** (you already entered them in week 1 in `REQUIREMENTS.md`, M1–M3). One more gets added today, now that you know how the sensor works:

```markdown
### M4 · Air reaches the sensor, heat stays out (Must-have)
As a sensor node I want to measure room air, not my own electronics' waste heat,
so that the readings are accurate.
- [ ] The SCD41 has its own vents, separate from the Pico.
- [ ] There's at least 1 cm of distance or a divider between the SCD41 and the Pico.
```

The Pico and the Wi-Fi chip get noticeably warm during operation. If the SCD41 sits too close to them, it measures the **electronics**, not the room — a classic mistake in home-built measuring devices.

## 3. Measure (15 min)

With a **calliper**, measure your soldered board (from week 3), the SCD41 and the Pico, and enter it into `case/MEASUREMENTS.md` (same template as the [P1 extension]({{% relref "projekte/p1-code-gadget/erweiterung-gehaeuse" %}}#stufe-2--messen) (DE)):

```markdown
| Part | Length | Width | Height | Note |
|------|--------|-------|--------|------|
| Perfboard with traffic-light LEDs | | | | tallest component? |
| SCD41 breakout | | | | needs vents |
| Pico 2 W | 51 | 21 | | mounting holes ⌀ 2.1 mm |
| Space for Pico↔SCD41 jumper wires | | | | 4 wires, more room than expected |

| Opening | Side | Distance from left edge | Distance from bottom | Size |
|---------|------|--------------------------|-----------------------|------|
| Traffic light (3 LEDs visible) | front | | | |
| SCD41 vents | top/side | | | several small ones, not one big hole |
| USB | bottom | | | |
| Wall mount (2 holes) | back | | | for screw/anchor |
```

## 4. Design it (45 min)

If you haven't used Onshape before, go through parts 1–6 of the [Onshape guide]({{% relref "werkzeuge/onshape" %}}) briefly with your expert, then:

1. **Create a document:** `<team code>-case` (e.g. `265a-team-03-case`), invite the teacher.
2. **Variables** from your measurement table: `inner_l`, `inner_w`, `inner_h`, `wall`, `clearance`.
3. **Box, shell**, then the three openings from part 3: traffic-light window, SCD41 vents (several small holes instead of one big one — it keeps the case stiffer), USB cutout.
4. **Two holes for wall mounting** on the back, spaced to match your screw or anchor.
5. A **divider or standoff** between the Pico and the SCD41 area (M4).

**Sanity check, same as in P1:** change `inner_l` by 10 mm as a test. Does everything move with it? If a fixed number is still hiding somewhere, this is how you find it.

You'll build a **lid** next week — today the base with all openings is enough, it's the trickier half.

## 5. Test print (10 min)

As in P1, print only the **most critical spot** — for most teams that's the corner with both the vents **and** the USB opening, since that's where the most geometry crowds together.

1. Duplicate the Part Studio, cut away everything but the critical corner with **Extrude, Remove**.
2. Export as `case/test-<spot>.stl`, commit, tell the teacher.

## 6. Journal task 4 (5 min, rest at home)

{{% notice style="primary" title="Journal task 4 · From measurement to model" icon="book" %}}
```markdown
# P2 · <date> · Onshape, case design
Book page: [Week 4 · Onshape, Case Design, Test Print]({{% ref "projekte/p2-raumklima/woche-04-gehaeuse-design" %}})

## A variable instead of a number
One variable from your model and what it stands for.

## M4: air and heat
How did you solve vents and distance from the Pico?

## Expert or beginner
What did you learn from, or pass on to, the other role in the jigsaw today?
```
{{% /notice %}}

Commit message: `P2 <date>: case base, test print`.

## Quiz

{{< quiz title="Quiz · Week 4 (P2)" >}}
{{< question correct="3" >}}
Why is the case mandatory for every team in P2, but only an optional extension in P1?
---
Because Onshape wasn't available yet in P1.
Because there was no room for a case in P1.
Because every sensor node hangs on the wall and has to protect and display the sensor and traffic light, not just be an extra for fast teams.
Because the teacher simply forgot the case in P1.
---
The P1 gadget stays on the desk. The sensor node hangs permanently in the classroom, so it needs a fixed, safe place.
{{< /question >}}
{{< question correct="1" >}}
Why does the SCD41 need distance from the Pico inside the case (story M4)?
---
The Pico gets warm during operation, and the sensor would otherwise measure the electronics instead of the room air.
The Pico interferes with the sensor's Wi-Fi signal.
Without distance, the perfboard wouldn't fit in the case.
The SCD41 needs room for a display.
---
Heat right next to the sensor skews the temperature reading and, with it, the CO2 reading.
{{< /question >}}
{{< question correct="4" >}}
Why print only the most critical corner as a test, instead of printing the whole case right away?
---
A full print isn't technically possible.
The teacher only allows small prints.
Smaller prints need less license fees.
A full print takes over an hour — if the most critical spot doesn't fit, that time was wasted.
---
Same principle as the P1 extension: test the riskiest geometry first, then start the full print.
{{< /question >}}
{{< /quiz >}}

## Before next week

- Commit journal task 4, tidy up `MEASUREMENTS.md` and the Onshape document.
- Collect the test print, check it, adjust a variable if needed (don't redraw).
- Next week: design the lid, final print, assembly, mounting the sensor node.
