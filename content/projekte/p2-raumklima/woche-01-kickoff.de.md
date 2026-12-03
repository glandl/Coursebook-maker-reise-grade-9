+++
title = "Woche 1 · Kickoff: Raumklima, CO₂, SCD41"
weight = 1
+++

**Heute:** Aus eurem Gadget wird ein **Messknoten**. Ihr lernt, warum CO₂ in Klassenzimmern eine Rolle spielt, schreibt Anforderungen für den Messknoten und bringt den CO₂-Sensor **SCD41** zum ersten Mal zum Laufen.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Du kannst erklären, was CO₂ mit der Luftqualität im Klassenzimmer zu tun hat und wann man lüften sollte.
- Euer Team hat ein neues Team-Repository `p2-messknoten-<teamname>` mit User Stories für den Messknoten.
- Der SCD41 ist am Steckbrett angeschlossen und liefert CO₂, Temperatur und Luftfeuchte in der Shell.
- Journalauftrag 1 ist committet.
{{% /notice %}}

## 1. Ausblick P2: Raumklima (10 min)

Lies noch einmal den [Projektbrief]({{% relref "projekte/p2-raumklima" %}}). Euer Board aus P1 wird zum **Messknoten**: Es misst CO₂, Temperatur und Luftfeuchte in eurem Klassenzimmer, zeigt mit einer **Ampel**, wann gelüftet werden muss, und schickt die Werte über WLAN an den Schulserver. Alle Messknoten zusammen bleiben bis zum Schulschluss hängen — die Daten davon braucht ihr in **P4** und **P5** wieder.

{{% notice style="tip" title="Welches Board?" %}}
Der Messknoten läuft nur auf dem **Raspberry Pi Pico 2 W** (das "W" steht für WLAN). Wer in P1 mit micro:bit, Pico (ohne W) oder Arduino gebaut hat, bekommt jetzt eine **Pico 2 W** von der Lehrkraft. Wer schon mit Pico W oder ESP32 gebaut hat: Das Gadget wird auseinandergebaut, der Messknoten bekommt ein frisches Board.
{{% /notice %}}

## 2. Warum CO₂? (15 min)

In einem Klassenzimmer voller Menschen steigt die CO₂-Konzentration stetig an — ausgeatmete Luft enthält weit mehr CO₂ als die Umgebungsluft. CO₂ selbst ist in diesen Mengen nicht gefährlich, aber es ist ein guter **Indikator**: Ist viel CO₂ in der Luft, wurde lange nicht gelüftet, und mit ihm reichern sich auch andere Dinge an (Gerüche, Aerosole, verbrauchte Luft), die man schlechter messen kann.

Das Umweltbundesamt empfiehlt: Die CO₂-Konzentration im Klassenzimmer sollte **1000 ppm** (parts per million) im Schnitt nicht überschreiten. Außenluft hat etwa **420 ppm**.

| Bereich | Bedeutung |
|---------|-----------|
| bis 1000 ppm | gute Luft (**grün**) |
| 1000–2000 ppm | lüften (**gelb**) |
| über 2000 ppm | jetzt lüften! (**rot**) |

**Diskutiert im Team:** Wann habt ihr heute schon "dicke Luft" im Klassenzimmer bemerkt (müde, Kopfweh, stickig)? Was glaubt ihr, wie hoch der CO₂-Wert gerade hier im Raum ist?

## 3. User Stories für den Messknoten (20 min)

Legt ein neues, **privates** Team-Repository `p2-messknoten-<teamname>` an (Collaborators wie in P1 einladen), mit einer `ANFORDERUNGEN.md`. Der Messknoten hat **drei feste Muss-Stories**, die für alle Teams gleich sind — tragt sie unverändert ein:

```markdown
# Messknoten <Teamname>

## Muss (für alle Teams gleich)

### M1 · Ampel zeigt den Luftzustand
Als Person im Klassenzimmer möchte ich auf einen Blick sehen, ob gelüftet werden muss,
damit ich nicht erst den genauen Wert nachschauen muss.
- [ ] Unter 1000 ppm leuchtet Grün, 1000–2000 ppm Gelb, über 2000 ppm Rot.
- [ ] Die Ampel ist von der letzten Reihe aus erkennbar.

### M2 · Messwerte kommen am Server an
Als Lehrkraft möchte ich die Werte aller Räume an einem Ort sehen,
damit ich Trends über den Tag und das Jahr erkennen kann.
- [ ] Mindestens einmal pro Minute kommt ein Messwert mit CO₂, Temperatur und Luftfeuchte am Server an.

### M3 · Gehäuse schützt und hält
Als Person im Klassenzimmer möchte ich, dass der Messknoten sicher an der Wand hängt,
damit er niemandem herunterfällt und niemand versehentlich das Kabel zieht.
- [ ] Der Messknoten hängt fest an der Wand, das USB-Kabel lässt sich bei geschlossenem Gehäuse einstecken.

## Eigene Stories (Soll/Kann)
<Was möchtet ihr zusätzlich? z. B. ein Taster zum manuellen Senden eines Messwerts,
eine zweite Anzeige für die genaue Zahl, ein Alarmton ab Rot.>
```

Ergänzt **2–3 eigene** Soll- oder Kann-Stories, z. B. eine genaue Zahlenanzeige oder einen Taster. Kanban-Board neu aufsetzen (wie in P1), Karten für Sprint 1 (Woche 1–3) auswählen.

## 4. SCD41 am Steckbrett (35 min)

Schließt den Sensor laut [Baustein: SCD41]({{% relref path="werkzeuge/bausteine/scd41-sensor" lang="de" %}}) an (vier Kabel, I²C auf GP4/GP5) und speichert `scd41.py` **auf das Board**.

```python
from scd41 import start, bereit, lesen
import time

start()
while True:
    if bereit():
        ergebnis = lesen()
        if ergebnis:
            co2, temperatur, feuchte = ergebnis
            print(co2, "ppm ·", temperatur, "°C ·", feuchte, "%")
    time.sleep_ms(200)
```

**Probiert aus:** Pustet (vorsichtig, nicht direkt drauf) in die Nähe des Sensors. Wie schnell steigt der Wert, wie schnell sinkt er wieder? Haltet den Sensor kurz in eine geschlossene Faust.

{{% expand title="Der Wert bleibt bei ca. 420 ppm" %}}
Das ist der normale Wert für Außenluft oder einen gut gelüfteten Raum — der Sensor funktioniert richtig. Um einen höheren Wert zu sehen, braucht es entweder viele Personen über längere Zeit im Raum oder die Atemluft nah am Sensor.
{{% /expand %}}

**Auftrag im Team:** Schreibt eine Funktion `ampel_farbe(co2)`, die `"GRUEN"`, `"GELB"` oder `"ROT"` zurückgibt (Grenzen siehe Tabelle oben). Das ist reine Logik, ganz ohne Hardware — ihr könnt sie schon jetzt am PC gegen ein paar Beispielwerte testen (`ampel_farbe(500)`, `ampel_farbe(1500)`, `ampel_farbe(2500)`). Nächste Woche kommt sie in euer `logik.py`.

{{% expand title="Tipp" %}}
```python
def ampel_farbe(co2):
    if co2 < 1000:
        return "GRUEN"
    if co2 < 2000:
        return "GELB"
    return "ROT"
```
{{% /expand %}}

## 5. Journalauftrag 1 · P2 (15 min)

{{% notice style="primary" title="Journalauftrag 1 · Kickoff Raumklima" icon="book" %}}
```markdown
# P2 · <Datum> · Kickoff
Buchseite: [Woche 1 · Kickoff: Raumklima, CO₂, SCD41]({{% ref "projekte/p2-raumklima/woche-01-kickoff" %}})

## CO2 und Lüften
In eigenen Worten: Warum ist CO2 ein guter Indikator für Luftqualität?
Ab welchem Wert sollte gelüftet werden?

## Unser Messknoten
Link zum neuen Team-Repository. Eure eigenen Soll/Kann-Stories.

## SCD41
Screenshot der Shell mit CO2/Temperatur/Luftfeuchte-Werten.
Was ist passiert, als ihr in Richtung Sensor geatmet habt?

## Geklappt / hängen geblieben
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: Kickoff Raumklima`.

## Check dich selbst

{{% expand title="Warum reicht ein VOC-Sensor (z. B. ein SCD40) für den Messknoten nicht?" %}}
Der SCD40 schätzt CO₂ nur indirekt über flüchtige organische Verbindungen und endet bei 2000 ppm. Der SCD41 misst CO₂ direkt mit einem optischen Verfahren (NDIR) und liefert echte Werte über den ganzen gebrauchten Bereich.
{{% /expand %}}

{{% expand title="Warum teilen sich SCD41 und ein mögliches OLED-Display dieselben zwei Pins (GP4/GP5)?" %}}
Beide hängen am selben **I²C-Bus**. I²C erlaubt mehrere Geräte an denselben zwei Leitungen, weil jedes Gerät eine eigene Adresse hat (SCD41: 0x62). Der Bus selbst braucht dafür nur zwei Pins, egal wie viele Geräte daranhängen.
{{% /expand %}}

## Bis nächste Woche

- Journalauftrag 1 committen, `ANFORDERUNGEN.md` fertigstellen.
- `ampel_farbe(co2)` fertig und am PC durchprobiert.
- Von der Lehrkraft: euer **Team-Kürzel** und das **MQTT-Passwort** für nächste Woche erfragen.
