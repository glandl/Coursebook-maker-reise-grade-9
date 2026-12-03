# Raumklima server (P2)

The school-side half of the P2 measuring network. Decided in the grilling session of 2026-12-03, see [`planning/PLAN.md`](../planning/PLAN.md) and [`planning/adr/0002`](../planning/adr/0002-p2-raumklima-one-dataset-for-the-year.md).

```
Messknoten ──WLAN, MQTT──▶ mosquitto ──▶ ingest ──▶ data/raumklima.db ──▶ datasette (SQL + JSON)
 (Pico 2 W)                  :1883        (Python)        (SQLite)              :8001
                                                              │
                                                   nightly ▼ export.py
                                                   export/raumklima.db + messwerte.csv
```

| Container | Job |
|-----------|-----|
| `mosquitto` | MQTT broker. No anonymous access, one account per team, ACL in `mosquitto/acl` |
| `ingest` | `ingest/ingest.py`: subscribes to `raumklima/+/+`, checks each message, writes it to SQLite. Rejected messages go into the table `verworfen` with a reason. |
| `datasette` | Read-only SQL in the browser and a JSON API on the same database (P4 queries, P5 dashboards). CORS is on so student pages can fetch from it. |

## What IT has to confirm

- Devices on the **2.4 GHz WPA2-Personal** WLAN can reach this server on **TCP 1883** (MQTT). The Pico 2 W can't join WPA2-Enterprise networks.
- Student PCs in the school network can reach **TCP 8001** (Datasette).
- Neither port is reachable **from the internet**.

## Setup

```bash
cd server
cp teams.example.txt teams.txt        # one Team-Kürzel per line, e.g. 265a-team-03
./zugaenge-anlegen.sh                 # creates the accounts, passwords in zugangsdaten.csv
docker compose up -d --build
```

`zugangsdaten.csv`, `teams.txt`, `secrets/`, `data/` and `export/` are in `.gitignore`. This repository is public: **never commit them**. Each team gets only its own line from `zugangsdaten.csv`.

Run `./zugaenge-anlegen.sh` again whenever `teams.txt` changes. Existing passwords stay the same, and Mosquitto reloads the accounts.

## Check that data arrives

Send one reading by hand, as team `265a-team-01` (password from `zugangsdaten.csv`):

```bash
docker compose exec mosquitto mosquitto_pub -u 265a-team-01 -P '<passwort>' \
  -t raumklima/R-12/265a-team-01 -m '{"co2": 812, "temperatur": 22.4, "luftfeuchte": 41.2}'
```

Then open `http://<server>:8001/raumklima/messwerte`. Nothing there? Look at `http://<server>:8001/raumklima/verworfen` and `docker compose logs ingest`.

Watch everything that comes in (teacher account):

```bash
docker compose exec mosquitto mosquitto_sub -u lehrkraft -P '<passwort>' -t 'raumklima/#' -v
```

## Rules for the Messknoten

| What | Rule |
|------|------|
| Topic | `raumklima/<raum>/<team>`, e.g. `raumklima/R-12/265a-team-03`. A team can only publish under its own Team-Kürzel. |
| Raum | a room **code** (`R-12`), never a class name or a person. Letters, digits, `-`. |
| Payload | JSON: `{"co2": 812, "temperatur": 22.4, "luftfeuchte": 41.2}` (ppm, °C, %) |
| Rate | one message per minute is plenty (the SCD41 measures every 5 s) |
| Time | the **server** stamps each reading, so the Pico needs no clock |

Minimal MicroPython for the Pico 2 W. If `umqtt.simple` isn't in your firmware, install it once with `import mip; mip.install("umqtt.simple")` while connected to the WLAN.

```python
import json
from umqtt.simple import MQTTClient

client = MQTTClient("265a-team-03", "<server>", user="265a-team-03", password="<passwort>")
client.connect()
client.publish(b"raumklima/R-12/265a-team-03",
               json.dumps({"co2": 812, "temperatur": 22.4, "luftfeuchte": 41.2}))
```

## Nightly export for work at home

Datasette stays inside the school network. For P4 and P5 at home, `export.py` writes a consistent copy of the database (without `verworfen`) and a CSV file to `export/`:

```bash
docker compose run --rm ingest python export.py
```

To publish it each night, make `export/` a clone of a separate GitHub repository and add a cron job on the server, for example:

```cron
30 2 * * *  cd /srv/coursebook/server && docker compose run --rm ingest python export.py && cd export && git add -A && git commit -qm "Export $(date +\%F)" && git push -q
```

The data contains room codes, team codes and times only. CO₂ curves still show when a room is in use; P4 uses exactly that as its privacy case.

## Backup and reset

- The whole dataset is the single file `data/raumklima.db`. Back it up like any file (or use the nightly export).
- Start over for a new school year: `docker compose down`, move `data/raumklima.db` away, `docker compose up -d`.
