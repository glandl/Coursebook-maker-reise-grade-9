+++
title = "WLAN und MQTT · Messwerte an den Schulserver senden"
weight = 2
+++

Damit euer Messknoten Messwerte an den Schulserver schickt, braucht er zwei Dinge: eine **WLAN-Verbindung** zum Schulnetz und **MQTT**, ein einfaches Protokoll, mit dem kleine Geräte Nachrichten an einen Server schicken. Beides kann nur die **Pico 2 W** (das "W" steht für WLAN) — der normale Pico hat keine Antenne.

{{% notice style="info" title="Was du am Ende hast" %}}
- Dein Pico 2 W verbindet sich mit dem Schul-WLAN.
- `wlan_mqtt.py` stellt die Funktionen `verbinden()` und `senden(raum, team, co2, temperatur, luftfeuchte)` bereit.
- Ein Testmesswert kommt nachweislich am Schulserver an (die Lehrkraft prüft das in Datasette).
{{% /notice %}}

## Einmalig: Bibliothek installieren

MicroPython bringt MQTT nicht von Haus aus mit. Einmal pro Board, solange der Pico mit WLAN verbunden ist:

```python
import network, time
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect("<SSID>", "<Passwort>")
while not wlan.isconnected():
    time.sleep(1)

import mip
mip.install("umqtt.simple")
```

Das installiert `umqtt/simple.py` dauerhaft auf dem Board (Thonny zeigt die Datei danach im Dateisystem des Geräts).

## Anschluss

Kein zusätzliches Bauteil — die Pico 2 W hat WLAN eingebaut. Nur WLAN-Name (SSID) und Passwort braucht ihr von der Lehrkraft: Das Schulnetz läuft auf **2,4 GHz WPA2**, das einzige, womit die Pico 2 W sich verbinden kann (kein 5 GHz, kein WPA2-Enterprise).

## `wlan_mqtt.py`

```python
# wlan_mqtt.py – WLAN-Verbindung und Messwerte per MQTT senden
import network
import json
import time
from umqtt.simple import MQTTClient

_SSID = "<Schul-WLAN>"
_PASSWORT = "<Passwort>"
_SERVER = "<Server-Adresse von der Lehrkraft>"

_wlan = network.WLAN(network.STA_IF)
_client = None


def verbinden(team, passwort_mqtt):
    """WLAN und MQTT-Verbindung aufbauen. team ist euer Team-Kürzel, z. B. '265a-team-03'."""
    global _client
    _wlan.active(True)
    _wlan.connect(_SSID, _PASSWORT)
    wartezeit = 0
    while not _wlan.isconnected() and wartezeit < 20:
        time.sleep(1)
        wartezeit += 1
    if not _wlan.isconnected():
        raise RuntimeError("WLAN-Verbindung fehlgeschlagen")

    _client = MQTTClient(team, _SERVER, user=team, password=passwort_mqtt)
    _client.connect()


def senden(raum, team, co2, temperatur, luftfeuchte):
    """Einen Messwert als JSON an raumklima/<raum>/<team> senden."""
    thema = "raumklima/{}/{}".format(raum, team)
    nachricht = json.dumps({
        "co2": co2,
        "temperatur": temperatur,
        "luftfeuchte": luftfeuchte,
    })
    _client.publish(thema.encode(), nachricht.encode())
```

`team` ist euer **Team-Kürzel** (z. B. `265a-team-03`) — es ist gleichzeitig euer MQTT-Benutzername **und** der letzte Teil des Themas (*Topic*) `raumklima/<raum>/<team>`. Die Lehrkraft richtet dieses Konto einmalig am Server ein und gibt euch das MQTT-Passwort. `raum` ist ein Raumcode wie `R-12`, den die Lehrkraft vorgibt — nie der Klassenname.

## Ausprobieren

```python
from wlan_mqtt import verbinden, senden
from scd41 import start, bereit, lesen
import time

TEAM = "265a-team-03"
RAUM = "R-12"

verbinden(TEAM, "<MQTT-Passwort von der Lehrkraft>")
start()

while True:
    if bereit():
        ergebnis = lesen()
        if ergebnis:
            co2, temperatur, feuchte = ergebnis
            senden(RAUM, TEAM, co2, temperatur, feuchte)
            print("gesendet:", co2, "ppm ·", temperatur, "°C ·", feuchte, "%")
    time.sleep(60)          # einmal pro Minute reicht, siehe unten
```

{{% notice style="tip" title="Warum nur einmal pro Minute senden?" %}}
Der SCD41 misst alle 5 Sekunden, aber der Schulserver braucht nicht jeden einzelnen Wert — eine Messung pro Minute reicht völlig für die Raumklima-Auswertung in Woche 6. Den **Zeitstempel** setzt der Server beim Empfang automatisch, euer Messknoten braucht also keine eigene Uhr.
{{% /notice %}}

{{% expand title="Fehlerbehebung" %}}
- **`RuntimeError: WLAN-Verbindung fehlgeschlagen`:** SSID oder Passwort falsch, oder das Schulnetz sendet auf 5 GHz (die Pico 2 W kann nur 2,4 GHz). Mit dem Handy prüfen, auf welchem Band das Netz läuft.
- **`OSError` beim `connect()` des MQTT-Clients:** Server-Adresse falsch, oder der Server läuft gerade nicht — bei der Lehrkraft nachfragen. Kein Internetzugriff nötig, der Server steht im Schulnetz.
- **Verbindung klappt, aber am Server kommt nichts an:** Thema (Topic) falsch geschrieben — Raum- und Team-Teil müssen exakt mit eurem MQTT-Konto übereinstimmen, sonst blockt die Zugriffskontrolle (**ACL**) des Servers die Nachricht stillschweigend.
- **Board startet neu, sobald WLAN aktiviert wird:** Stromversorgung zu schwach (USB-Hub ohne eigenes Netzteil). Direkt an die Steckdose oder ein eigenes Netzteil verwenden.
{{% /expand %}}

## Weg der Daten

```mermaid
flowchart LR
    S[SCD41] --> P(Pico 2 W)
    P -- MQTT --> M[Mosquitto]
    M --> I[ingest.py]
    I --> D[(SQLite)]
    D --> DS[Datasette]
```

Genau dieses Diagramm — mit euren eigenen Stationsnamen — gehört in Woche 2 in euer Team-Repository.
