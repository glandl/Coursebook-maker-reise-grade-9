+++
title = "Extension · A Case for Your Gadget"
weight = 8
+++

**For whom:** teams whose must-have stories are done and tested. The extension is **optional**. You work at your own pace, about **2–3 double lessons** plus homework.

**What it's about:** your gadget moves from the breadboard to a **perfboard** and gets a **case** that you design in Onshape and print on the school's 3D printer. The prototype becomes a device you can pick up.

{{% notice style="info" title="What you have at the end" %}}
- The circuit is soldered onto a perfboard and runs with your unchanged code.
- An Onshape document with a base and a lid, built from **variables**.
- A test print, a final print, and in the team repository the folder `gehaeuse/` with measurements, STL files and a licence.
- Your journal entry for the extension.
{{% /notice %}}

{{% notice style="tip" title="You are the experts for P2" %}}
In P2 **every** team builds a sensor node with a case. If you do the extension now, you help the other teams there as an expert.
{{% /notice %}}

## Steps

| Stage | What | Tool |
|-------|------|------|
| 0 | User stories for the case, cards on the Kanban board | `ANFORDERUNGEN.md` |
| 1 | Solder the circuit onto the perfboard | [Soldering & Perfboard]({{% relref "werkzeuge/loeten" %}}) |
| 2 | Measure | calliper |
| 3 | Design the model | [Onshape]({{% relref "werkzeuge/onshape" %}}) |
| 4 | Test print of a critical spot | 3D printer (teacher) |
| 5 | Final print, assembly, test | 3D printer, `TESTS.md` |

The order matters: **perfboard first, then the case.** The soldered board sets the dimensions. If time runs short, you may stop after stage 1: a cleanly soldered board is already a result.

## Stage 0 · What should the case do?

Write **2–3 user stories** for the case in your `ANFORDERUNGEN.md`, with acceptance criteria you can **measure**. Examples:

```markdown
## Case

### G1 · Button from outside (must)
As a user I want to press the button without opening the case,
so that I can use the gadget when it's closed.
- [ ] The button sticks out of the case by at least 2 mm.
- [ ] Press it 10 times, the gadget reacts 10 times.

### G2 · Power without taking it apart (must)
As a user I want to plug in the USB cable without removing the lid,
so that I can connect the gadget anywhere.
- [ ] The USB plug goes in with the lid closed.

### G3 · The lid stays on (should)
- [ ] The lid stays on without glue when you turn the case over and shake it.
```

Think of everything that has to reach the outside: **light** for a light sensor, **a view** for a motion sensor, **holes** for the buzzer, **room** for LEDs.

## Stage 1 · Onto the perfboard

The perfboard carries the LEDs, resistors, button, buzzer and sensors, plus a **pin header** at the edge. The **Pico stays plugged in** and is connected to the pin header with **female-to-female jumper cables**.

1. Plan on squared paper, photo as `gehaeuse/lochraster-plan.jpg` in the repository.
2. Solder in pairs as described in [Soldering & Perfboard]({{% relref "werkzeuge/loeten" %}}). The teacher gives the safety briefing first.
3. **Continuity test**, then connect.
4. Go through the test protocol in `TESTS.md` again. The pins are the same as in the course wiring, so your code stays unchanged.

## Stage 2 · Measure

With a **calliper**, measure everything that goes into the case and enter it in `gehaeuse/MASSE.md`:

```markdown
| Part | Length | Width | Height | Note |
|------|--------|-------|--------|------|
| Perfboard with parts | | | | tallest part? |
| Pico 2 W | 51 | 21 | | mounting holes ⌀ 2.1 mm |
| Room for the cables | | | | plugs need height! |

| Opening | Side | Distance from left edge | Distance from floor | Size |
|---------|------|-------------------------|---------------------|------|
| Button | top | | | |
| USB | left | | | |
```

You measure the **parts**. The inside dimensions of the case are the part dimensions **plus clearance** (0.3–0.5 mm). The female jumper cables need more room than you'd think: plug them in while you measure.

## Stage 3 · Design

Work through the [Onshape guide]({{% relref "werkzeuge/onshape" %}}), then build your case:

1. Create **variables** from your measurements: `innen_l`, `innen_b`, `innen_h`, `wand`, `spiel`.
2. Box from the variables, **Shell**, then the **lid** as a second part.
3. **Openings** from the measurement table, dimensioned from the edge.
4. **Screw bosses** or supports for the perfboard and the Pico.

**Check:** as a test, change `innen_l` by 10 mm. Does everything move along correctly? If not, a fixed number is hiding somewhere instead of a variable.

**Parts by others:** if you use something from [Printables](https://www.printables.com/), such as a button cap, check the licence and record it in `gehaeuse/README.md` (see [Reusing parts made by others]({{% relref "werkzeuge/onshape" %}}#reusing-parts-made-by-others)). Your own model gets a licence there too.

## Stage 4 · Test print

Printing a whole case takes over an hour. If the button then doesn't fit its hole, that hour is wasted. So print only the **most critical spot** first, e.g. a corner with the button opening and the USB opening.

1. In Onshape, **duplicate** the Part Studio (right-click its tab → **Duplicate**) and use an **Extrude, Remove** there to cut away everything except the critical spot.
2. Export as `gehaeuse/test-<spot>.stl`, commit, tell the teacher.
3. Does it fit? If not: adjust a variable, don't redraw.

## Stage 5 · Final print, assembly, test

1. Export `gehaeuse/unterteil.stl` (base) and `gehaeuse/deckel.stl` (lid), commit, tell the teacher.
2. **Each team gets one test print and one final print.** If you need another print, first write under **Changes** in `gehaeuse/README.md` what you changed and why.
3. Assemble and repeat the test protocol from `TESTS.md` **with the case closed**. Then tick off your case stories.
4. Photos into the repository, add a **Case** section to `README.md`.

## Journal

{{% notice style="primary" title="Journal task · Case extension" icon="book" %}}
File `p1/erweiterung-gehaeuse.md`:

```markdown
# P1 · Extension · Case · <date>

## From breadboard to device
Photo before (breadboard) and after (in the case).

## What didn't fit
What was wrong in the test print or the final print? Which variable did you change, and by how much?

## Reused and licensed
Which parts by others did you use, under which licence? Which licence does your model have, and why?

## Self-assessment
| I can … | 1 | 2 | 3 | 4 | Evidence (link) |
|---------|---|---|---|---|-----------------|
| measure a real object and abstract it into a 3D model with variables | | | | | |
| create a digital artifact and reuse parts by others while respecting the licence | | | | | |
| solder a circuit cleanly and test it before switching on | | | | | |
```

Commit, done.
{{% /notice %}}
