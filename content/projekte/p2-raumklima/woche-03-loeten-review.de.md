+++
title = "Woche 3 · Löten: Ampel auf Lochrasterplatine, Sprint-Review 1"
weight = 3
+++

**Heute:** Die **CO₂-Ampel** entsteht: drei LEDs, gelötet auf eine Lochrasterplatine. Dazu kommt `hardware.py` für den Messknoten. Am Ende steht das **Sprint-Review 1**.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Euer Messknoten hat eine `hardware.py` mit Ampel-LEDs und (falls gewählt) Taste.
- Ampel, SCD41 und Senden laufen zusammen in einem `main.py`.
- Die Ampel-LEDs sind sauber auf eine Lochrasterplatine gelötet und durchgangsgeprüft.
- Ihr habt beim Sprint-Review vorgeführt und den Backlog für Sprint 2 angepasst.
{{% /notice %}}

## 1. Stand-up (5 min)

Zusätzlich heute: **Was zeigen wir beim Review?** Mindestens: Ampel reagiert auf CO₂, Messwert kommt am Server an.

## 2. Hardware-Schicht für den Messknoten (15 min)

Der Messknoten braucht kein `hardware.py` für Boards im Plural — nur **Pico 2 W**, siehe [ADR 0001](https://github.com/glandl/Coursebook5-informatics/blob/master/planning/adr/0001-bausteine-pico-2-w-only.md). Die Ampel-Funktionen kommen trotzdem in eine eigene `hardware.py`, getrennt von `scd41.py` und `wlan_mqtt.py`: So bleibt `logik.py` testbar, genau wie in P1.

**Anschluss** (USB abgezogen):

| Bauteil | Anschluss |
|---------|-----------|
| LED Rot + 220 Ω | GP15 → Widerstand → LED (langes Bein) → GND |
| LED Gelb + 220 Ω | GP13 → Widerstand → LED (langes Bein) → GND |
| LED Grün + 220 Ω | GP12 → Widerstand → LED (langes Bein) → GND |
| Taste (optional, für eure Kann-Story) | GP14 ↔ GND |

```python
# hardware.py – Ampel des Messknotens
from machine import Pin

_rot = Pin(15, Pin.OUT)
_gelb = Pin(13, Pin.OUT)
_gruen = Pin(12, Pin.OUT)
_taste = Pin(14, Pin.IN, Pin.PULL_UP)
_vorher = 1


def ampel(farbe):
    """farbe ist 'ROT', 'GELB' oder 'GRUEN'; alle anderen LEDs gehen aus."""
    _rot.value(1 if farbe == "ROT" else 0)
    _gelb.value(1 if farbe == "GELB" else 0)
    _gruen.value(1 if farbe == "GRUEN" else 0)


def gedrueckt():
    """True nur in dem Moment, in dem die Taste hinuntergeht."""
    global _vorher
    jetzt = _taste.value()
    neu = _vorher == 1 and jetzt == 0
    _vorher = jetzt
    return neu
```

Testet kurz am Steckbrett: `ampel("ROT")`, dann `ampel("GELB")`, dann `ampel("GRUEN")` einzeln in der Shell eintippen. Genau eine LED soll jeweils leuchten.

## 3. Alles zusammen: `main.py` (15 min)

Euer `ampel_farbe(co2)` aus Woche 1 wandert jetzt in eine eigene `logik.py` (reine Funktion, ohne Hardware), `main.py` verbindet alles:

```python
# logik.py – keine Imports von hardware, scd41 oder wlan_mqtt!

def ampel_farbe(co2):
    if co2 < 1000:
        return "GRUEN"
    if co2 < 2000:
        return "GELB"
    return "ROT"
```

```python
# main.py
from hardware import ampel
from logik import ampel_farbe
from scd41 import start, bereit, lesen
from wlan_mqtt import verbinden, senden
import time

TEAM = "<euer Team-Kürzel>"
RAUM = "<Raumcode>"

verbinden(TEAM, "<MQTT-Passwort>")
start()

while True:
    if bereit():
        ergebnis = lesen()
        if ergebnis:
            co2, temperatur, feuchte = ergebnis
            ampel(ampel_farbe(co2))
            senden(RAUM, TEAM, co2, temperatur, feuchte)
    time.sleep(60)
```

**Probiert aus:** Pustet in Richtung Sensor, bis die Ampel auf Gelb oder Rot springt. Wie lange dauert es, bis sie wieder auf Grün zurückgeht?

## 4. Löten: die Ampel auf die Platine (35 min)

Die drei LEDs samt Widerständen kommen auf eine **Lochrasterplatine**, mit einer **Stiftleiste** zur Pico (wie in [Löten & Lochraster]({{% relref "werkzeuge/loeten" %}}) beschrieben). SCD41 bleibt vorerst **auf den vier Jumperkabeln** vom Steckbrett — es zieht erst in Woche 4/5 mit ins Gehäuse um.

1. **Plan auf Karopapier** (Teil 1 der Anleitung): drei LEDs, drei Widerstände, eine durchgehende GND-Leitung, Stiftleiste mit GP15/GP13/GP12 (und GP14, falls ihr die Taste verbaut).
2. **Löten in Zweierteams.** Sicherheitseinweisung der Lehrkraft zuerst, dann die fünf Schritte aus der Anleitung.
3. **Durchgangsprüfung** mit dem Multimeter, **bevor** Strom draufkommt (3V3 gegen GND darf nicht piepen!).
4. Pico über Buchse-Buchse-Kabel an die Stiftleiste, SCD41 bleibt am Steckbrett daneben, per Jumperkabel verbunden.
5. `main.py` noch einmal laufen lassen: Die Ampel muss **unverändert** funktionieren, der Code ändert sich nicht, nur die Verkabelung.

Foto der gelöteten Platine ins Team-Repository, z. B. `gehaeuse/lochraster-plan.jpg` und ein Foto der fertigen Platine.

## 5. Sprint-Review 1 (20 min)

Format wie in P1: **4 Minuten pro Team** — Demo (M1/M2 vorführen: Ampel reagiert, Messwert kommt an), kurz den Weg-der-Daten zeigen, Feedback aus der Klasse.

Nach allen Vorführungen: Feedback auf neue Karten, Backlog neu sortieren, Karten für **Sprint 2** (Woche 4–6, Gehäuse und Auswertung) auswählen.

## 6. Journalauftrag 3 (10 min)

{{% notice style="primary" title="Journalauftrag 3 · Ampel und Lötstelle" icon="book" %}}
```markdown
# P2 · <Datum> · Löten, Sprint-Review 1
Buchseite: [Woche 3 · Löten: Ampel auf Lochrasterplatine, Sprint-Review 1]({{% ref "projekte/p2-raumklima/woche-03-loeten-review" %}})

## Hardware und Logik getrennt
Warum steht ampel_farbe(co2) in logik.py und nicht in hardware.py?

## Löten
Foto der gelöteten Platine. Was ist beim ersten Versuch nicht gelungen (kalte Lötstelle, Lötbrücke, …)?

## Feedback aus dem Review
Das wichtigste Feedback, und was ihr in Sprint 2 deshalb ändert.
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: Ampel gelötet, Review 1`.

## Quiz

{{< quiz title="Quiz · Woche 3 (P2)" >}}
{{< question correct="2" >}}
Warum steht `ampel_farbe(co2)` in `logik.py` statt in `hardware.py`?
---
Weil `logik.py` schneller ausgeführt wird.
Weil sie keine Hardware braucht und sich so ohne Board testen lässt.
Weil `hardware.py` schon voll ist.
Weil `ampel_farbe` einen Rückgabewert hat.
---
Genau wie bei `naechster_zustand` in P1: Reine Logik ohne Hardware-Import lässt sich am PC testen.
{{< /question >}}
{{< question correct="4" >}}
Beim Durchgangsprüfen piept es zwischen 3V3 und GND. Was bedeutet das?
---
Alles ist in Ordnung, weiter anschließen.
Die Batterie ist leer.
Der Multimeter ist falsch eingestellt.
Es gibt einen Kurzschluss, erst suchen, dann Strom anschließen.
---
3V3 und GND dürfen nie direkt verbunden sein. Piept es, muss der Fehler gefunden werden, bevor USB angeschlossen wird.
{{< /question >}}
{{< question correct="1" >}}
Warum bleibt der SCD41 in dieser Woche noch auf dem Steckbrett statt mitgelötet zu werden?
---
Weil er erst mit dem Gehäuse in Woche 4/5 einzieht, Löten mit Kriechwegen braucht mehr Platz und Sorgfalt als nötig.
Weil der SCD41 nicht gelötet werden kann.
Weil die Lehrkraft das verbietet.
Weil der SCD41 keine eigenen Pins hat.
---
Nur die drei Ampel-LEDs werden heute gelötet. Der Sensor zieht erst später mit um, wenn das Gehäuse feststeht.
{{< /question >}}
{{< /quiz >}}

## Bis nächste Woche

- Journalauftrag 3 committen, Fotos der Lötstelle hochladen.
- Karten für Sprint 2 im Kanban-Board.
- Nächste Woche: Onshape für alle. Wer die P1-Erweiterung "Gehäuse" schon gemacht hat, ist heute Expertin oder Experte für die anderen Teams (Gruppenpuzzle).
