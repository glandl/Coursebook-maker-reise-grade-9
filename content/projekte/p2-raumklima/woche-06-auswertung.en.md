+++
title = "Week 6 · First Analysis in Datasette (TA 11)"
weight = 6
+++

**Today:** Your sensor node has been sending for a week. You look at your own data in **Datasette** for the first time, run simple queries, and answer the question: **airing or heating — which costs how much energy?**

{{% notice style="info" title="What you have by the end of the lesson" %}}
- You can browse a table in Datasette and read and adjust a simple SQL query.
- You've described a typical school day as a CO₂ curve for your room.
- You've estimated how much energy your own sensor node uses in a year.
- Journal task 6 is committed.
{{% /notice %}}

## 1. Stand-up (5 min)

Is the sensor node still running without interruption? Who checks quickly in Datasette whether gaps appeared?

## 2. Datasette: looking at your data (20 min)

Datasette is a **web interface for SQL databases**, read-only, running on the school network. Open it in the browser (address from the teacher) and find the `messwerte` table.

{{% notice style="note" title="SQL in two sentences" %}}
**SQL** is a language for asking questions of a table: `SELECT` picks columns, `FROM` says which table, `WHERE` filters rows, `ORDER BY` sorts. Proper SQL craft (data modelling, joining several tables) only comes in **P4** — today, reading and lightly adjusting is enough.
{{% /notice %}}

Your last 20 readings:

```sql
SELECT zeit, co2_ppm, temperatur_c, luftfeuchte_prozent
FROM messwerte
WHERE raum = '<your room code>'
ORDER BY zeit DESC
LIMIT 20;
```

**Try it:** change `LIMIT 20` to `LIMIT 200`. Change `raum = '<your room code>'` to a neighboring team's room (ask them). What do you notice comparing two rooms?

## 3. A school day in CO₂ (25 min)

This query summarizes your readings **per hour**:

```sql
SELECT strftime('%H', zeit) AS hour,
       round(avg(co2_ppm), 0) AS average_ppm,
       max(co2_ppm) AS maximum_ppm
FROM messwerte
WHERE raum = '<your room code>'
GROUP BY hour
ORDER BY hour;
```

`GROUP BY hour` bundles all rows from the same hour into **one** result row, `avg()` and `max()` compute over that group.

**Team task:** enter the results into a small table in `ANALYSIS.md` and answer:

1. At what time of day is the average highest? Does that match a lesson, or a break?
2. Is there a visible drop after breaks? What does that tell you about airing in your classroom?
3. Compare with a neighboring room: is the curve similar, or completely different? What might explain a difference (room size, number of windows, timetable)?

{{% expand title="If your values look strange" %}}
A few hours of data is a **small sample** — one stuffy morning or one open window during measurement can skew the average a lot. That's not a bug in your query, it's exactly what makes data analysis with little data difficult. More on this in P4.
{{% /expand %}}

## 4. TA 11: airing or heating? (25 min)

Airing lowers CO₂, but also lets **heat** escape that then has to be generated again. That's a classic trade-off between **air quality** and **energy use**.

**Do a rough calculation** (values as a basis for discussion, not a measurement):

- A classroom holds roughly 150 m³ of air. A short, strong airing (**burst ventilation**, 5 minutes, windows wide open) swaps almost all the air but costs only a little heating energy, because the walls don't cool down.
- **Continuous airing** (windows tilted open for the whole lesson) barely lowers CO₂ any further, but the walls cool down — that costs noticeably more energy to reheat.

**Discuss as a team:** based on your CO₂ curve from part 3, what airing rule would you recommend to the class? When does burst ventilation pay off most (at which traffic-light state)?

### What does the sensor node itself use?

A Pico 2 W running with Wi-Fi draws roughly **0.3–0.5 watts** (depending on how often it sends). Scale that up:

```
0.4 W × 24 h × 365 days = 3,504 Wh ≈ 3.5 kWh per year
```

**Team task:** use your own estimate (0.3 to 0.5 W) to calculate the yearly consumption range. Compare: roughly how many kilowatt-hours does an hour of heating the classroom take (ask the teacher, or estimate)? How does the sensor node's consumption compare — is "reduce resource use" a more worthwhile question for the sensor node, or for heating?

{{% notice style="tip" title="Measure instead of just calculating" %}}
If you want to know exactly: a **USB power meter** (if available) between the power supply and the sensor node shows the real value in watts. Ask the teacher.
{{% /notice %}}

## 5. Journal task 6 (10 min)

{{% notice style="primary" title="Journal task 6 · First analysis" icon="book" %}}
```markdown
# P2 · <date> · Analysis, TA 11
Book page: [Week 6 · First Analysis in Datasette (TA 11)]({{% ref "projekte/p2-raumklima/woche-06-auswertung" %}})

## Our school day
The hourly table from part 3, and your answers to the three questions.

## Airing or heating
Your recommendation to the class, backed by your data.

## Resource use
The sensor node's yearly consumption range, compared with heating the room.
```
{{% /notice %}}

Commit message: `P2 <date>: analysis and energy question`.

## Quiz

{{< quiz title="Quiz · Week 6 (P2)" >}}
{{< question correct="3" >}}
What does `GROUP BY hour` do in the SQL query?
---
It sorts the rows by hour.
It deletes all rows except one per hour.
It bundles all rows from the same hour into one result row, over which `avg()` and `max()` compute.
It only shows the first hour.
---
Without `GROUP BY`, `avg(co2_ppm)` would average over **all** rows, not per hour.
{{< /question >}}
{{< question correct="1" >}}
Why does continuous airing (windows tilted open) cool the walls more than burst ventilation?
---
The walls steadily give off heat to the colder air over the long time, while burst ventilation leaves no time for that.
Tilted windows let through more air than fully open ones.
Burst ventilation raises the room temperature.
There's no difference.
---
With burst ventilation, the cold air is only in the room briefly, the walls stay warm and quickly reheat the new air.
{{< /question >}}
{{< question correct="4" >}}
Based on this lesson, which factor most affects the sensor node's energy use?
---
The color of the traffic-light LEDs.
The size of the room.
The SCD41 sensor alone.
How often it sends over Wi-Fi.
---
Sending over Wi-Fi draws noticeably more current than measuring alone — that's why the sensor node only sends once a minute (week 2).
{{< /question >}}
{{< question correct="2" >}}
Your sample covers one week of data. What does that mean for your conclusions?
---
One week is enough for final, reliable statements about the whole school year.
One week is a small sample, single events (an open window, a holiday) can skew the average a lot.
The less data, the more accurate the result.
It doesn't matter, Datasette corrects for that automatically.
---
With more data (P4 works with the whole school year), single outliers matter less.
{{< /question >}}
{{< /quiz >}}

## Before next week

- Commit journal task 6, finish `ANALYSIS.md`.
- Prepare next week's presentation (as in P1 week 6/7): 3 minutes, case, traffic-light demo, one result from the analysis.
- Check your P2 learning journal for completeness.
