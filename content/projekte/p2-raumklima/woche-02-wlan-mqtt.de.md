+++
title = "Woche 2 · WLAN und MQTT"
weight = 2
+++

**Heute:** Euer Messknoten bekommt eine **Netzwerkverbindung**. Ihr lernt, wie ein Gerät sich selbstständig in ein lokales Netzwerk einbindet und wie **MQTT** als einfaches Protokoll kleine Nachrichten an einen Server schickt. Am Ende kommt euer erster Messwert nachweislich am Schulserver an.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Du kannst erklären, was ein **Broker**, ein **Thema (Topic)** und eine **Nachricht** bei MQTT sind.
- Euer Messknoten verbindet sich eigenständig mit dem Schul-WLAN.
- Ein Testmesswert von eurem Team ist nachweislich am Server angekommen (von der Lehrkraft in Datasette bestätigt).
- Journalauftrag 2 ist committet.
{{% /notice %}}

## 1. Stand-up (5 min)

Vor dem Kanban-Board: Was ist aus Sprint 1 schon fertig, was ist dran?

## 2. Wie Geräte sich ein Netzwerk teilen (15 min)

Euer Messknoten ist eines von bald 16 Geräten im selben Schul-WLAN. Damit das funktioniert, braucht jedes Gerät eine eigene **Adresse** im Netzwerk (das übernimmt das WLAN automatisch, **DHCP** genannt) und eine Möglichkeit, Nachrichten gezielt an die richtige Stelle zu schicken, ohne dass alle Geräte alle Nachrichten lesen müssen.

**MQTT** löst das zweite Problem nach dem Prinzip **Publish/Subscribe**:

- Ein zentraler **Broker** (bei uns: `Mosquitto` auf dem Schulserver) nimmt Nachrichten entgegen und verteilt sie weiter.
- Jede Nachricht gehört zu einem **Thema** (*Topic*), z. B. `raumklima/R-12/265a-team-03`.
- Ein Gerät **veröffentlicht** (*publish*) eine Nachricht zu einem Thema. Andere Geräte, die dieses Thema **abonniert** (*subscribe*) haben, bekommen sie automatisch.
- Euer Messknoten **veröffentlicht nur**, er abonniert nichts. Der Ingest-Dienst auf dem Server abonniert **alle** Themen (`raumklima/+/+`) und schreibt jede Nachricht in die Datenbank.

```mermaid
flowchart LR
    S[SCD41] --> P(Pico 2 W)
    P -- veröffentlicht --> M[Mosquitto-Broker]
    M -- abonniert --> I[ingest.py]
    I --> D[(SQLite)]
```

**Diskutiert im Team:** Warum ist es sinnvoller, dass der Messknoten nur sendet (statt z. B. eine eigene Webseite anzubieten, die man aufrufen müsste)? Was würde passieren, wenn zwei Teams versehentlich dasselbe Thema verwenden?

{{% notice style="note" title="Zugriffskontrolle (ACL)" %}}
Jedes Team hat am Server ein eigenes Konto und darf laut **Access Control List (ACL)** nur unter dem **eigenen Team-Kürzel** veröffentlichen, z. B. `raumklima/+/265a-team-03` (der Raumteil `+` darf beliebig sein, der Teamteil nicht). Schreibt ihr versehentlich an das Thema eines anderen Teams, blockt der Broker die Nachricht stillschweigend — das ist kein Bug, sondern Absicht.
{{% /notice %}}

## 3. Verbinden und senden (40 min)

Folgt [Baustein: WLAN und MQTT]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}): Bibliothek installieren, WLAN-Zugangsdaten und Server-Adresse von der Lehrkraft eintragen, euer **Team-Kürzel** und **MQTT-Passwort** verwenden.

**Testlauf:** Sendet **einen einzelnen** Messwert (nicht in der Schleife) und meldet euch bei der Lehrkraft. Sie prüft in Datasette, ob eure Nachricht angekommen ist.

```python
from wlan_mqtt import verbinden, senden

TEAM = "<euer Team-Kürzel>"
RAUM = "<Raumcode von der Lehrkraft>"

verbinden(TEAM, "<euer MQTT-Passwort>")
senden(RAUM, TEAM, co2=500, temperatur=21.0, luftfeuchte=40.0)
print("gesendet")
```

Kommt die Nachricht nicht an, hilft die Checkliste im [Baustein]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}#fehlerbehebung).

## 4. Zusammenspiel: SCD41 sendet live (20 min)

Jetzt kombiniert ihr Woche 1 (SCD41) und den Testlauf von eben zu einer Dauerschleife, die **einmal pro Minute** sendet:

```python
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
            senden(RAUM, TEAM, co2, temperatur, feuchte)
            print("gesendet:", co2, "ppm")
    time.sleep(60)
```

Speichert das als `main.py` **auf dem Board**, damit es auch ohne Thonny läuft. Lasst es zehn Minuten laufen und prüft dann gemeinsam mit der Lehrkraft in Datasette, wie viele Messwerte angekommen sind. Ungefähr zehn sollten es sein — steht eine andere Zahl da, überlegt gemeinsam, woran es liegen könnte (z. B. `bereit()` war öfter `False` als erwartet, oder die WLAN-Verbindung ist einmal abgebrochen).

## 5. Weg der Daten dokumentieren (10 min)

**Auftrag im Team:** Zeichnet (oder übernehmt) das Diagramm aus Teil 2 mit euren eigenen Stationsnamen und legt es als `WEG-DER-DATEN.md` in euer Team-Repository. Das ist die Blaupause für das Endprodukt-Diagramm aus dem [Projektbrief]({{% relref "projekte/p2-raumklima" %}}).

## 6. Journalauftrag 2 (5 min, Rest zu Hause)

{{% notice style="primary" title="Journalauftrag 2 · Erste Daten am Server" icon="book" %}}
```markdown
# P2 · <Datum> · WLAN und MQTT
Buchseite: [Woche 2 · WLAN und MQTT]({{% ref "projekte/p2-raumklima/woche-02-wlan-mqtt" %}})

## MQTT in eigenen Worten
Was ist ein Broker, was ein Thema, was heißt "publish"?

## Weg der Daten
Euer Diagramm aus Teil 5 (Foto oder Mermaid-Block).

## Erster Messwert
Hat die Lehrkraft eure Nachricht in Datasette bestätigt?
Wie viele Messwerte kamen in euren zehn Minuten an?
```
{{% /notice %}}

Commit-Nachricht: `P2 <Datum>: WLAN und MQTT`.

## Quiz

{{< quiz title="Quiz · Woche 2 (P2)" >}}
{{< question correct="2" >}}
Was macht der Mosquitto-Broker bei MQTT?
---
Er misst selbst die Temperatur.
Er nimmt veröffentlichte Nachrichten entgegen und verteilt sie an Abonnent:innen des passenden Themas.
Er speichert die Messwerte dauerhaft in einer SQL-Datenbank.
Er verschlüsselt das WLAN-Passwort.
---
Der Broker ist die Vermittlungsstelle. Gespeichert wird erst danach, vom `ingest`-Dienst.
{{< /question >}}
{{< question correct="3" >}}
Euer Messknoten sendet an `raumklima/R-12/265a-team-03`, aber euer Konto heißt `265a-team-04`. Was passiert?
---
Die Nachricht wird an beide Teams zugestellt.
Der Broker benennt das Thema automatisch um.
Der Broker blockt die Nachricht wegen der Zugriffskontrolle (ACL).
Nichts, Themen sind frei wählbar.
---
Jedes Konto darf laut ACL nur unter seinem eigenen Team-Kürzel veröffentlichen.
{{< /question >}}
{{< question correct="4" >}}
Warum sendet der Messknoten nur einmal pro Minute, obwohl der SCD41 alle 5 Sekunden misst?
---
Weil `umqtt.simple` öfter nicht funktioniert.
Weil das WLAN das nicht schneller schafft.
Weil der Broker sonst abstürzt.
Weil eine Messung pro Minute für die Auswertung reicht und so weniger Nachrichten durchs Netz gehen.
---
Mehr Daten als nötig zu senden, verschwendet Netzwerk und Speicher, ohne die Auswertung in Woche 6 zu verbessern.
{{< /question >}}
{{< question correct="1" >}}
Wer setzt den Zeitstempel für einen Messwert?
---
Der Server, beim Empfang der Nachricht.
Der Pico, über eine eigene Echtzeituhr.
Der SCD41-Sensor.
Niemand, Zeitstempel gibt es erst in P4.
---
Der Messknoten braucht deshalb keine eigene Uhr: Der Server trägt Datum und Uhrzeit beim Empfang ein.
{{< /question >}}
{{< /quiz >}}

## Bis nächste Woche

- Journalauftrag 2 committen, `WEG-DER-DATEN.md` fertigstellen.
- `main.py` läuft weiter auf dem Board (lasst es bis zur nächsten Stunde eingesteckt, dann habt ihr schon ein paar Stunden Daten).
- Nächste Woche: Löten. Wer noch nie gelötet hat, liest vorab [Löten & Lochraster]({{% relref "werkzeuge/loeten" %}}) einmal durch.
