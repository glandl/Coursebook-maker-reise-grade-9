# P2 measures classroom climate, and its data is the year's one dataset

P2 was planned as a "Wetterstation". On 2026-12-03 it became **Raumklima / IoT**: each team builds a Messknoten (Pico 2 W + SCD41 for CO₂, temperature and humidity, plus a CO₂ traffic light) that hangs in a classroom and sends its readings over the school's 2.4 GHz WPA2 WLAN to the school's own server. The data it collects is reused later in the year: **P4 Datendetektive** queries it with SQL (TB 01, grade 10), and **P5 Web-Portfolio** builds a web dashboard on it (TB 08, grade 11). Indoor climate gives students data about their own rooms and a real question ("Wann müssen wir lüften?"). It also ties TB 11 (energy: ventilating vs. heating) to measurements, and one shared dataset running P2 → P4 → P5 makes the year a single story instead of five separate projects.

## Considered options

- **Weather station (outdoor):** the original plan. Dropped because outdoor mounting is harder to arrange, the data is less personal to the students, and it doesn't give P4 and P5 a shared dataset.
- **Dashboard only in P5, or only in P4:** rejected in favour of using the data in both, P4 for SQL and P5 for the web.

## Consequences

- P4 and P5 depend on P2 producing data. If the Messknoten fail or the data is too thin, P4 and P5 need a fallback dataset (e.g. an export from the previous class).
- Messknoten keep running after P2 ends, so P4 and P5 get months of data, not seven weeks.
- The data store has to be reachable by SQL in P4 and by HTTP in P5, so it's chosen for both uses, not just for P2.
