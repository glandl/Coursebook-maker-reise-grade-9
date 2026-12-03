+++
title = "Week 2 · Wi-Fi and MQTT"
weight = 2
+++

**Today:** Your sensor node gets a **network connection**. You learn how a device joins a local network on its own, and how **MQTT**, a simple protocol, sends small messages to a server. By the end, your first reading has provably arrived at the school server.

{{% notice style="info" title="What you have by the end of the lesson" %}}
- You can explain what a **broker**, a **topic** and a **message** are in MQTT.
- Your sensor node connects to the school Wi-Fi on its own.
- A test reading from your team has provably arrived at the server (confirmed by the teacher in Datasette).
- Journal task 2 is committed.
{{% /notice %}}

## 1. Stand-up (5 min)

In front of the Kanban board: what's already done from sprint 1, what's next?

## 2. How devices share a network (15 min)

Your sensor node is one of soon 16 devices on the same school Wi-Fi. For that to work, every device needs its own **address** on the network (the Wi-Fi handles that automatically, called **DHCP**) and a way to send messages to the right place without every device having to read every message.

**MQTT** solves the second problem with the **publish/subscribe** principle:

- A central **broker** (for us: `Mosquitto` on the school server) takes in messages and distributes them.
- Every message belongs to a **topic**, e.g. `raumklima/R-12/265a-team-03`.
- A device **publishes** a message to a topic. Other devices that have **subscribed** to that topic get it automatically.
- Your sensor node only **publishes**, it subscribes to nothing. The ingest service on the server subscribes to **every** topic (`raumklima/+/+`) and writes each message into the database.

```mermaid
flowchart LR
    S[SCD41] --> P(Pico 2 W)
    P -- publishes --> M[Mosquitto broker]
    M -- subscribed by --> I[ingest.py]
    I --> D[(SQLite)]
```

**Discuss as a team:** Why does it make sense for the sensor node to only send (instead of, say, offering its own web page you'd have to visit)? What would happen if two teams accidentally used the same topic?

{{% notice style="note" title="Access control (ACL)" %}}
Every team has its own account on the server and, per the **Access Control List (ACL)**, may only publish under its **own team code**, e.g. `raumklima/+/265a-team-03` (the room part `+` can be anything, the team part can't). If you accidentally write to another team's topic, the broker silently blocks the message — that's not a bug, it's intentional.
{{% /notice %}}

## 3. Connect and send (40 min)

Follow [Baustein: WLAN und MQTT]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}) (DE): install the library, enter the Wi-Fi credentials and server address from the teacher, use your **team code** and **MQTT password**.

{{% notice style="note" title="German function names" %}}
`wlan_mqtt.py` is the Baustein file itself, written in German — its function names (`verbinden`, `senden`) stay German here too, since you save the exact same file the German page links to. The teacher pages still explain every parameter in English.
{{% /notice %}}

**Test run:** send **a single** reading (not in a loop) and check in with the teacher. They'll confirm in Datasette whether your message arrived.

```python
from wlan_mqtt import verbinden, senden

TEAM = "<your team code>"
ROOM = "<room code from the teacher>"

verbinden(TEAM, "<your MQTT password>")
senden(ROOM, TEAM, 500, 21.0, 40.0)
print("sent")
```

If the message doesn't arrive, the checklist in the [Baustein]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}#fehlerbehebung) (DE) helps.

## 4. Putting it together: the SCD41 sends live (20 min)

Now combine week 1 (SCD41) and the test run above into a continuous loop that sends **once a minute**:

```python
from scd41 import start, bereit, lesen
from wlan_mqtt import verbinden, senden
import time

TEAM = "<your team code>"
ROOM = "<room code>"

verbinden(TEAM, "<MQTT password>")
start()

while True:
    if bereit():
        result = lesen()
        if result:
            co2, temperature, humidity = result
            senden(ROOM, TEAM, co2, temperature, humidity)
            print("sent:", co2, "ppm")
    time.sleep(60)
```

Save this as `main.py` **on the board**, so it runs without Thonny too. Let it run for ten minutes, then check together with the teacher in Datasette how many readings arrived. It should be around ten — if a different number shows up, think together about why (e.g. `ready()` returned `False` more often than expected, or the Wi-Fi connection dropped once).

## 5. Document the path of the data (10 min)

**Team task:** draw (or reuse) the diagram from part 2 with your own station names and save it as `DATA-PATH.md` in your team repository. This is the blueprint for the end-product diagram from the [project brief]({{% relref "projekte/p2-raumklima" %}}).

## 6. Journal task 2 (5 min, rest at home)

{{% notice style="primary" title="Journal task 2 · First data at the server" icon="book" %}}
```markdown
# P2 · <date> · Wi-Fi and MQTT
Book page: [Week 2 · Wi-Fi and MQTT]({{% ref "projekte/p2-raumklima/woche-02-wlan-mqtt" %}})

## MQTT in your own words
What is a broker, what is a topic, what does "publish" mean?

## Path of the data
Your diagram from part 5 (photo or Mermaid block).

## First reading
Did the teacher confirm your message in Datasette?
How many readings arrived in your ten minutes?
```
{{% /notice %}}

Commit message: `P2 <date>: Wi-Fi and MQTT`.

## Quiz

{{< quiz title="Quiz · Week 2 (P2)" >}}
{{< question correct="2" >}}
What does the Mosquitto broker do in MQTT?
---
It measures the temperature itself.
It takes in published messages and distributes them to subscribers of the matching topic.
It permanently stores the readings in an SQL database.
It encrypts the Wi-Fi password.
---
The broker is the switchboard. Storage only happens afterwards, done by the `ingest` service.
{{< /question >}}
{{< question correct="3" >}}
Your sensor node sends to `raumklima/R-12/265a-team-03`, but your account is `265a-team-04`. What happens?
---
The message is delivered to both teams.
The broker automatically renames the topic.
The broker blocks the message because of access control (ACL).
Nothing, topics can be chosen freely.
---
Every account may only publish under its own team code, per the ACL.
{{< /question >}}
{{< question correct="4" >}}
Why does the sensor node only send once a minute, even though the SCD41 measures every 5 seconds?
---
Because `umqtt.simple` often doesn't work otherwise.
Because the Wi-Fi can't handle it any faster.
Because the broker would otherwise crash.
Because one reading per minute is enough for the analysis, and it sends fewer messages over the network.
---
Sending more data than needed wastes network and storage without improving the analysis in week 6.
{{< /question >}}
{{< question correct="1" >}}
Who sets the timestamp for a reading?
---
The server, when it receives the message.
The Pico, via its own real-time clock.
The SCD41 sensor.
Nobody, timestamps only exist from P4 onward.
---
That's why the sensor node needs no clock of its own: the server records date and time on arrival.
{{< /question >}}
{{< /quiz >}}

## Before next week

- Commit journal task 2, finish `DATA-PATH.md`.
- Keep `main.py` running on the board (leave it plugged in until next lesson, so you'll already have a few hours of data).
- Next week: soldering. If you've never soldered before, read through [Soldering & Perfboard]({{% relref "werkzeuge/loeten" %}}) once in advance.
