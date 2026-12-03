"""Raumklima ingest: reads every reading from the MQTT broker and stores it in SQLite.

This is the middle of the "Weg der Daten" in P2:
Messknoten --WLAN/MQTT--> Mosquitto --> ingest.py --> raumklima.db --> Datasette

A Messknoten publishes to   raumklima/<raum>/<team>
with a JSON payload like    {"co2": 812, "temperatur": 22.4, "luftfeuchte": 41.2}

Valid readings go into the table `messwerte`. Anything else goes into `verworfen`
together with the reason, so a team can see why its data didn't arrive.
"""

import json
import os
import re
import sqlite3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import paho.mqtt.client as mqtt

TOPIC = "raumklima/+/+"
NAME = re.compile(r"^[A-Za-z0-9-]{1,30}$")
SCHULZEIT = ZoneInfo("Europe/Vienna")

# Plausible ranges. The SCD41 reports up to 40000 ppm; outdoor air is about 420 ppm.
GRENZEN = {
    "co2": (300, 40000),
    "temperatur": (-10.0, 50.0),
    "luftfeuchte": (0.0, 100.0),
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS messwerte (
    id                  INTEGER PRIMARY KEY,
    zeit                TEXT    NOT NULL,  -- Ortszeit Wien, 'YYYY-MM-DD HH:MM:SS'
    zeit_utc            TEXT    NOT NULL,  -- UTC, ISO 8601
    raum                TEXT    NOT NULL,
    team                TEXT    NOT NULL,
    co2_ppm             INTEGER NOT NULL,
    temperatur_c        REAL    NOT NULL,
    luftfeuchte_prozent REAL    NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_messwerte_zeit      ON messwerte (zeit);
CREATE INDEX IF NOT EXISTS idx_messwerte_raum_zeit ON messwerte (raum, zeit);

CREATE TABLE IF NOT EXISTS verworfen (
    id      INTEGER PRIMARY KEY,
    zeit    TEXT NOT NULL,
    topic   TEXT NOT NULL,
    payload TEXT NOT NULL,
    grund   TEXT NOT NULL
);
"""


def datenbank_oeffnen(pfad):
    db = sqlite3.connect(pfad)
    db.execute("PRAGMA journal_mode=WAL")  # Datasette may read while we write
    db.executescript(SCHEMA)
    return db


def zeitstempel(jetzt=None):
    jetzt = jetzt or datetime.now(timezone.utc)
    lokal = jetzt.astimezone(SCHULZEIT).strftime("%Y-%m-%d %H:%M:%S")
    utc = jetzt.strftime("%Y-%m-%dT%H:%M:%SZ")
    return lokal, utc


def pruefen(topic, payload):
    """Return (raum, team, werte) or raise ValueError with a reason in German."""
    teile = topic.split("/")
    if len(teile) != 3 or teile[0] != "raumklima":
        raise ValueError("Topic muss raumklima/<raum>/<team> sein")
    _, raum, team = teile
    if not NAME.match(raum) or not NAME.match(team):
        raise ValueError("Raum und Team: nur Buchstaben, Ziffern und '-'")
    try:
        daten = json.loads(payload)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Payload ist kein gültiges JSON")
    if not isinstance(daten, dict):
        raise ValueError("Payload muss ein JSON-Objekt sein")
    werte = {}
    for schluessel, (unten, oben) in GRENZEN.items():
        wert = daten.get(schluessel)
        if isinstance(wert, bool) or not isinstance(wert, (int, float)):
            raise ValueError(f"'{schluessel}' fehlt oder ist keine Zahl")
        if not unten <= wert <= oben:
            raise ValueError(f"'{schluessel}' = {wert} liegt nicht zwischen {unten} und {oben}")
        werte[schluessel] = wert
    return raum, team, werte


def speichern(db, topic, payload, jetzt=None):
    """Store one message. Returns True if it went into `messwerte`."""
    lokal, utc = zeitstempel(jetzt)
    try:
        raum, team, werte = pruefen(topic, payload)
    except ValueError as fehler:
        text = payload.decode("utf-8", errors="replace")[:500]
        db.execute(
            "INSERT INTO verworfen (zeit, topic, payload, grund) VALUES (?, ?, ?, ?)",
            (lokal, topic, text, str(fehler)),
        )
        db.commit()
        return False
    db.execute(
        "INSERT INTO messwerte (zeit, zeit_utc, raum, team, co2_ppm, temperatur_c, luftfeuchte_prozent)"
        " VALUES (?, ?, ?, ?, ?, ?, ?)",
        (lokal, utc, raum, team, round(werte["co2"]),
         round(werte["temperatur"], 2), round(werte["luftfeuchte"], 2)),
    )
    db.commit()
    return True


def main():
    db = datenbank_oeffnen(os.environ.get("DB_PATH", "/data/raumklima.db"))
    with open(os.environ["MQTT_PASSWORD_FILE"]) as f:
        passwort = f.read().strip()

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="raumklima-ingest")
    client.username_pw_set(os.environ.get("MQTT_USER", "ingest"), passwort)

    def verbunden(client, userdata, flags, reason_code, properties):
        print(f"verbunden: {reason_code}", flush=True)
        if not reason_code.is_failure:
            client.subscribe(TOPIC, qos=1)

    def nachricht(client, userdata, msg):
        speichern(db, msg.topic, msg.payload)

    client.on_connect = verbunden
    client.on_message = nachricht
    client.connect_async(os.environ.get("MQTT_HOST", "mosquitto"), 1883)
    client.loop_forever(retry_first_connection=True)


if __name__ == "__main__":
    main()
