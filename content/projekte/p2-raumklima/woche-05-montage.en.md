+++
title = "Week 5 · Final Print, Assembly, Mounting the Sensor Node"
weight = 5
+++

**Today:** The lid comes together, the case gets printed, the sensor node is assembled — and by the end it's hanging **on the wall** and sending from there.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- Your case has a base **and** a lid, both printed.
- Traffic light, SCD41 and Pico are built into the case, the test report has been repeated **with the case closed**.
- The sensor node hangs on the wall and sends readings from there.
{{% /notice %}}

## 1. Stand-up (5 min)

What's still missing before mounting: lid, final print, test report, mounting hardware?

## 2. Design the lid (20 min)

In the same Onshape document as last week:

1. New sketch on the top edge of the base, rectangle at the **outer dimensions**.
2. **Extrude** with the **New** option (not **Add**), so a second, separate part is created.
3. A narrow **lip** on the lid that fits into the base with `#clearance` spacing, so it doesn't slide around.
4. Did the test print from week 4 not fit (too tight, too loose)? Adjust the variable now, **before** the final print starts.

## 3. Final print (10 min)

1. Export `case/base.stl` and `case/lid.stl`, commit.
2. Tell the teacher — **one final print per team**. If you need another one, first write under **Changes** in `case/README.md` what you changed and why.

While the print runs (often longer than the lesson), continue with part 4.

## 4. Assembly and test report (35 min)

1. Fit the soldered board (traffic light), the SCD41 and the Pico into the case. Place the SCD41 so the vents stay clear and nothing blocks air circulation.
2. Close the lid (the print should be done by now; otherwise simulate it provisionally with the test print from week 4).
3. **Repeat the test report from `TESTS.md` in full, this time with the case closed:**

```markdown
| # | Starting state | Action | Expected | Observed | ok? |
|---|-----------------|--------|----------|----------|-----|
| 1 | Case closed, room air | wait 1 minute | Traffic light shows green | | |
| 2 | as 1 | breathe towards the vents | Traffic light switches to yellow/red within 2 min | | |
| 3 | Case closed | plug in USB cable | plugs in without removing the lid | | |
| 4 | Case closed, from the back row | look at the traffic light | all three colors individually recognizable | | |
```

Every ❌ becomes a card on the Kanban board — some can be fixed today (e.g. drilling out a vent), others only at the next print.

## 5. Mounting (20 min)

With the teacher (and the caretaker, depending on the school's rules):

1. **Wall mounting** with anchor/screw or adhesive strips as specified by the teacher, at the spot agreed with the school beforehand.
2. Plug in the **USB power supply**, route the cable so nobody trips over it.
3. Watch for a moment: does the traffic light show a plausible value for this room after a few minutes?

{{% notice style="warning" title="Safety while mounting" %}}
Drilling and setting anchors is done by the teacher or an authorized person, not by students on their own. Don't route cables across door frames or escape routes.
{{% /notice %}}

## 6. Server check (5 min)

Together with the teacher in Datasette: are your readings arriving **without gaps** since mounting? Is the right room code attached?

## 7. Journal task 5 (10 min)

{{% notice style="primary" title="Journal task 5 · The sensor node is hanging" icon="book" %}}
```markdown
# P2 · <date> · Assembly
Book page: [Week 5 · Final Print, Assembly, Mounting the Sensor Node]({{% ref "projekte/p2-raumklima/woche-05-montage" %}})

## From breadboard to device
Photo before (open, soldered board) and after (closed case on the wall).

## Test report with the case closed
What's different compared to the open case? Which ❌ did you have to fix?

## Mounted
Exactly where does your sensor node hang (room code), and does the traffic light show a plausible value?
```
{{% /notice %}}

Commit message: `P2 <date>: assembly, sensor node mounted`.

## Quiz

{{< quiz title="Quiz · Week 5 (P2)" >}}
{{< question correct="2" >}}
Why does the lid in Onshape need **Extrude, New** instead of **Extrude, Add**?
---
New is faster to compute.
Add would merge the lid and the base into one single, inseparable body.
New allows more variables.
There's no difference, both options do the same thing.
---
The lid and the base have to stay two **separate** parts, or the case could never be opened again.
{{< /question >}}
{{< question correct="3" >}}
Why is the test report from `TESTS.md` repeated this time **with the case closed**?
---
Because the test report with the case open becomes invalid.
Because the teacher requires it, with no technical reason.
Because the case can change things that don't show up on the open breadboard (air circulation, button press, traffic-light visibility).
Because the code changes when it's built into the case.
---
Just like in the P1 extension: the code stays the same, but the case itself can cause new problems.
{{< /question >}}
{{< question correct="1" >}}
Who drills the holes for mounting the sensor node on the wall?
---
The teacher or an authorized person, not students on their own.
Each team on its own, once the case is ready.
The caretaker alone, without checking with the teacher.
Nobody, the sensor node is just leaned against the wall.
---
Drilling is the teacher's or an authorized person's job — a safety rule, not a technical restriction.
{{< /question >}}
{{< /quiz >}}

## Before next week

- Commit journal task 5, add a **Case** section to README.md (as in P1).
- Leave the sensor node plugged in and sending — next week you'll analyze exactly this data.
- Case not finished yet? Per the project brief, the sensor node still goes up without it, the case follows later.
