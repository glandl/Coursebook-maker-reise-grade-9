+++
title = "Soldering & Perfboard"
weight = 7
+++

On a breadboard, a circuit only holds as long as nobody catches a cable. For a case, you move it to a **perfboard** and **solder** the parts in place. The Pico stays plugged in: it is connected through a **pin header** on the perfboard and **female-to-female jumper cables**. The pins stay the same (course wiring), so your code keeps running **without changes**.

{{% notice style="warning" title="Safety: before you switch on the soldering iron" %}}
- The tip is **about 350 °C**. The iron always sits **in its stand**, never on the table.
- Wear **safety glasses**: clipped wire ends fly, hot solder can spatter.
- **Open a window or switch on the fume extractor.** Don't breathe the smoke directly.
- Tie back long hair, keep cables away from the hot tip.
- No eating or drinking while soldering, **wash your hands** afterwards.
- Burnt yourself? Straight away **10 minutes under cold water**, and tell the teacher.
{{% /notice %}}

## Materials

| What | Note |
|------|------|
| Soldering station | about 350 °C for lead-free solder |
| Solder, **lead-free**, ⌀ 0.8–1 mm | with flux core |
| Perfboard (pads, 2.54 mm pitch) | every pad is separate, you make the connections |
| Pin header (2.54 mm pitch) | for the connection to the Pico |
| Female-to-female jumper cables | from the pin header to the Pico |
| Side cutters, tweezers, safety glasses | |
| Multimeter | for the continuity test |
| Brass wool or damp sponge | to clean the tip |

## Part 1 · Plan on paper

Plan first, then solder. A mistake on paper costs an eraser; on the board it costs half an hour.

1. Take **squared paper**: one square = one hole.
2. Draw the parts from **above** (component side): LEDs, resistors, button, buzzer, sensor.
3. Put the **pin header at the edge**. Label each pin: `GP15`, `GP14`, …, `3V3`, `GND`.
4. Draw the connections. One continuous **GND line** and one **3V3 line** save a lot of wires.
5. Check the **polarity**: the long leg of the LED (anode) goes towards the pin, the short one towards the resistor or GND.

{{% notice style="tip" title="Watch out: mirror image" %}}
You solder on the **underside**, where everything is **mirrored**. Lay the plan upside down next to you while soldering, or draw the underside as a second sketch straight away.
{{% /notice %}}

Take a photo of the plan and put it in the team repository, e.g. as `gehaeuse/lochraster-plan.jpg`.

## Part 2 · One solder joint in five steps

1. **Prepare the tip:** wipe it on the sponge, add a touch of solder. A shiny tip conducts the heat.
2. **Heat:** place the tip so it touches **pad and leg at the same time**. Wait 1–2 seconds.
3. **Add solder:** hold the solder to the **joint**, not to the tip. It flows around the leg.
4. **Take the solder away first, then the iron.**
5. **Don't move it for 3 seconds**, until the solder is solid. Then clip the leg just above the joint, holding it so it doesn't fly off.

A good joint looks like a **small cone**, like a volcano, with the pad completely covered. Lead-free solder is less shiny than leaded solder; **slightly dull is normal**.

You make connections between pads on the underside: **bend** a part's leg over to the next pad, or solder in a piece of wire.

| Mistake | How to spot it | Fix |
|---------|---------------|-----|
| **Cold joint** | grey, crumbly, the leg wobbles | reheat, add a little fresh solder |
| **Solder bridge** | solder connects two pads that should be separate | drag the iron through the bridge, use desoldering braid if needed |
| **Too much solder** | a fat ball instead of a cone | reheat, pull off the excess with the tip |
| **Part the wrong way round** | the LED doesn't light | desolder, turn it round. That's why you check polarity first. |

## Part 3 · Test before power goes on

With the **multimeter in continuity mode** (speaker or diode symbol): touch two points with the probes, **beep = connected**.

1. **3V3 against GND: it must not beep.** If it beeps, there's a short. Find it before you connect anything.
2. Check every line from your plan once: pin `GP15` to the resistor, resistor to the LED …
3. Only then connect the Pico with the female-to-female cables and plug in USB.
4. Go through the test protocol in `TESTS.md` again. The code is unchanged, so everything has to work as it did on the breadboard.

## Further reading

- [Adafruit Guide to Excellent Soldering](https://learn.adafruit.com/adafruit-guide-excellent-soldering), with lots of photos of good and bad joints
- [SparkFun: How to Solder, Through-Hole Soldering](https://learn.sparkfun.com/tutorials/how-to-solder-through-hole-soldering)
