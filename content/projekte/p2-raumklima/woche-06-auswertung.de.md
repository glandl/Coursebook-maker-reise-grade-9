+++
title = "Woche 6 · Erste Auswertung in Datasette (TB 11)"
weight = 6
+++

**Heute:** Euer Messknoten sendet seit einer Woche. Ihr schaut euch die eigenen Daten zum ersten Mal in **Datasette** an, stellt einfache Abfragen und beantwortet die Frage: **Lüften oder Heizen — was kostet wie viel Energie?**

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Du kannst in Datasette eine Tabelle durchsuchen und eine einfache SQL-Abfrage lesen und anpassen.
- Ihr habt einen typischen Schultag eures Raums als CO₂-Verlauf beschrieben.
- Ihr habt abgeschätzt, wie viel Energie euer eigener Messknoten im Jahr verbraucht.
- Journalauftrag 6 ist committet.
{{% /notice %}}

## 1. Stand-up (5 min)

Läuft der Messknoten weiter ohne Unterbrechung? Wer prüft kurz in Datasette, ob Lücken entstanden sind?

## 2. Datasette: eure Daten ansehen (20 min)

Datasette ist eine **Weboberfläche für SQL-Datenbanken**, rein lesend, läuft im Schulnetz. Öffnet sie im Browser (Adresse von der Lehrkraft) und sucht die Tabelle `messwerte`.

{{% notice style="note" title="SQL in zwei Sätzen" %}}
**SQL** ist eine Sprache für Fragen an eine Tabelle: `SELECT` wählt Spalten aus, `FROM` sagt welche Tabelle, `WHERE` filtert Zeilen, `ORDER BY` sortiert. Richtiges SQL-Handwerk (Datenmodellierung, Verknüpfungen mehrerer Tabellen) kommt erst in **P4** — heute reicht Lesen und leicht Anpassen.
{{% /notice %}}

Eure letzten 20 Werte:

```sql
SELECT zeit, co2_ppm, temperatur_c, luftfeuchte_prozent
FROM messwerte
WHERE raum = '<euer Raumcode>'
ORDER BY zeit DESC
LIMIT 20;
```

**Probiert aus:** Ändert `LIMIT 20` auf `LIMIT 200`. Ändert `raum = '<euer Raumcode>'` auf den Raum eines Nachbarteams (fragt nach). Was fällt euch auf, wenn ihr zwei Räume vergleicht?

## 3. Ein Schultag im CO₂-Verlauf (25 min)

Diese Abfrage fasst eure Werte **pro Stunde** zusammen:

```sql
SELECT strftime('%H', zeit) AS stunde,
       round(avg(co2_ppm), 0) AS durchschnitt_ppm,
       max(co2_ppm) AS maximum_ppm
FROM messwerte
WHERE raum = '<euer Raumcode>'
GROUP BY stunde
ORDER BY stunde;
```

`GROUP BY stunde` bündelt alle Zeilen derselben Stunde zu **einer** Ergebniszeile, `avg()` und `max()` rechnen über diese Gruppe.

**Auftrag im Team:** Trag die Ergebnisse in eine kleine Tabelle in `AUSWERTUNG.md` ein und beantwortet:

1. Zu welcher Uhrzeit ist der Durchschnitt am höchsten? Passt das zu einer Unterrichtsstunde oder zur Pause?
2. Gibt es einen sichtbaren Rückgang nach den Pausen? Was schließt ihr daraus übers Lüften in eurer Klasse?
3. Vergleicht mit einem Nachbarraum: Ist der Verlauf ähnlich oder ganz anders? Woran könnte ein Unterschied liegen (Raumgröße, Fensterzahl, Stundenplan)?

{{% expand title="Wenn eure Werte komisch aussehen" %}}
Wenige Stunden Daten sind eine **kleine Stichprobe** — ein einzelner stickiger Vormittag oder ein offenes Fenster während der Messung verzerrt den Schnitt stark. Das ist kein Fehler in eurer Abfrage, sondern genau das, was Datenauswertung mit wenig Daten schwierig macht. Mehr dazu in P4.
{{% /expand %}}

## 4. TB 11: Lüften oder Heizen? (25 min)

Lüften senkt CO₂, lässt aber auch **Wärme** entweichen, die neu erzeugt werden muss. Das ist ein klassischer Zielkonflikt zwischen **Luftqualität** und **Energieverbrauch**.

**Rechnet grob ab** (Werte als Diskussionsgrundlage, keine Messung):

- Ein Klassenzimmer hat ungefähr 150 m³ Luft. Einmal kurz und kräftig lüften (**Stoßlüften**, 5 Minuten, Fenster weit auf) tauscht die Luft fast komplett aus, kostet aber nur wenig Heizenergie, weil die Wände nicht auskühlen.
- **Dauerlüften** (Fenster auf Kipp über die ganze Stunde) senkt CO₂ kaum stärker, aber die Wände kühlen aus — das kostet deutlich mehr Heizenergie nachzuheizen.

**Diskutiert im Team:** Was würdet ihr der Klasse als Lüftungsregel empfehlen, basierend auf eurem CO₂-Verlauf aus Teil 3? Wann lohnt sich Stoßlüften am meisten (bei welchem Ampel-Zustand)?

### Was verbraucht der Messknoten selbst?

Ein Pico 2 W zieht im Betrieb mit WLAN ungefähr **0,3–0,5 Watt** (je nach Sendehäufigkeit). Rechnet hoch:

```
0,4 W × 24 h × 365 Tage = 3 504 Wh ≈ 3,5 kWh pro Jahr
```

**Auftrag im Team:** Rechnet mit eurem eigenen Schätzwert (0,3 bis 0,5 W) die Jahresverbrauch-Spanne aus. Vergleicht: Wie viele Kilowattstunden braucht etwa eine Stunde Heizen des Klassenzimmers (von der Lehrkraft erfragen oder schätzen)? Wie verhält sich der Messknoten-Verbrauch dazu — lohnt sich die Frage "Ressourcenverbrauch senken" eher beim Messknoten oder beim Heizen?

{{% notice style="tip" title="Nachmessen statt nur rechnen" %}}
Wer es genau wissen will: Ein **USB-Strommessgerät** (falls vorhanden) zwischen Netzteil und Messknoten zeigt den echten Wert in Watt an. Fragt die Lehrkraft.
{{% /notice %}}

## 5. Journalauftrag 6 (10 min)

{{% notice style="primary" title="Journalauftrag 6 · Erste Auswertung" icon="book" %}}
```markdown
# P2 · <Datum> · Auswertung, TB 11
Buchseite: [Woche 6 · Erste Auswertung in Datasette (TB 11)]({{% ref "projekte/p2-raumklima/woche-06-auswertung" %}})

## Unser Schultag
Die Stunden-Tabelle aus Teil 3, und eure Antworten auf die drei Fragen.

## Lüften oder Heizen
Eure Empfehlung an die Klasse, mit Begründung aus euren Daten.

## Ressourcenverbrauch
Jahresverbrauch-Spanne des Messknotens, Vergleich mit dem Heizen des Raums.
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: Auswertung und Energiefrage`.

## Quiz

{{< quiz title="Quiz · Woche 6 (P2)" >}}
{{< question correct="3" >}}
Was macht `GROUP BY stunde` in der SQL-Abfrage?
---
Es sortiert die Zeilen nach Stunde.
Es löscht alle Zeilen außer einer pro Stunde.
Es fasst alle Zeilen derselben Stunde zu einer Ergebniszeile zusammen, über die `avg()` und `max()` rechnen.
Es zeigt nur die erste Stunde an.
---
Ohne `GROUP BY` würde `avg(co2_ppm)` den Durchschnitt über **alle** Zeilen bilden, nicht pro Stunde.
{{< /question >}}
{{< question correct="1" >}}
Warum kühlt Dauerlüften (Fenster auf Kipp) die Wände stärker aus als Stoßlüften?
---
Die Wände geben über die lange Zeit stetig Wärme an die kältere Luft ab, bei Stoßlüften bleibt dafür keine Zeit.
Kipp-Fenster lassen mehr Luft durch als ganz geöffnete.
Stoßlüften erhöht die Raumtemperatur.
Es gibt keinen Unterschied.
---
Beim Stoßlüften ist die kalte Luft nur kurz im Raum, die Wände bleiben warm und heizen die neue Luft schnell wieder auf.
{{< /question >}}
{{< question correct="4" >}}
Welcher Faktor beeinflusst laut dieser Stunde den Energieverbrauch des Messknotens am meisten?
---
Die Farbe der Ampel-LEDs.
Die Raumgröße.
Der SCD41-Sensor allein.
Wie oft er über WLAN sendet.
---
Senden über WLAN zieht deutlich mehr Strom als Messen allein — deshalb sendet der Messknoten nur einmal pro Minute (Woche 2).
{{< /question >}}
{{< question correct="2" >}}
Eure Stichprobe umfasst eine Woche Daten. Was bedeutet das für eure Schlussfolgerungen?
---
Eine Woche reicht für endgültige, sichere Aussagen über das ganze Schuljahr.
Eine Woche ist eine kleine Stichprobe, einzelne Ereignisse (offenes Fenster, Feiertag) können den Schnitt stark verzerren.
Je weniger Daten, desto genauer das Ergebnis.
Das spielt keine Rolle, Datasette korrigiert das automatisch.
---
Mit mehr Daten (P4 arbeitet mit dem ganzen Schuljahr) werden einzelne Ausreißer weniger wichtig.
{{< /question >}}
{{< /quiz >}}

## Bis nächste Woche

- Journalauftrag 6 committen, `AUSWERTUNG.md` fertigstellen.
- Präsentation für nächste Woche vorbereiten (wie in P1 Woche 6/7): 3 Minuten, Gehäuse, Ampel-Demo, ein Ergebnis aus der Auswertung.
- Lernjournal für P2 auf Vollständigkeit prüfen.
