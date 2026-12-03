+++
title = "Woche 7 · Review und Retrospektive"
weight = 7
+++

**Heute:** Das Finale von P2. Ihr präsentiert eure Messknoten, blickt in der **Retrospektive** auf die Zusammenarbeit zurück und schließt euer Lernjournal für dieses Projekt ab.

{{% notice style="info" title="Was du am Ende der Stunde hast" %}}
- Euer Team hat den Messknoten präsentiert und Feedback bekommen.
- Du hast mindestens einem anderen Team schriftliches Feedback gegeben.
- Euer Team hat 1–2 konkrete Vorsätze für P3.
- Dein Journal für P2 ist vollständig, mit Projektrückblick und Selbsteinschätzung, und committet.
{{% /notice %}}

## 1. Aufbauen und Technik-Check (10 min)

- Messknoten (oder ein Ersatzgerät, falls eurer schon an der Wand hängt und bleiben soll) für die Demo bereit, Foto/Video vom hängenden Gerät am Beamer.
- Weg-der-Daten-Diagramm und ein Code-Ausschnitt bereit (Team-Repository im Browser geöffnet).
- Datasette-Auswertung aus Woche 6 bereit zum Zeigen.
- Reihenfolge der Teams steht an der Tafel. Jede Person bekommt **ein Team zugelost**, dem sie schriftlich Feedback gibt.

## 2. Präsentationen (45 min)

Pro Team **3 Minuten Präsentation + 2 Minuten Fragen**:

| Zeit | Inhalt |
|------|--------|
| 0:45 | Messknoten zeigen (Foto/Video der Montage), Ampel-Demo |
| 0:45 | Weg-der-Daten-Diagramm und ein Code-Ausschnitt, auf den ihr stolz seid |
| 0:45 | Ein Ergebnis aus eurer Auswertung (Woche 6): Wann ist die Luft am schlechtesten, was empfehlt ihr? |
| 0:30 | Gelernt und schwierig: ein echter Stolperstein (Löten, Gehäuse, Netzwerk) |
| 0:15 | Ausblick |

**Feedback-Karte** (für das zugeloste Team):

```markdown
Team: …

Mir gefällt: …
Ich frage mich: …
Wie wäre es, wenn: …

Die Auswertung hat gezeigt, dass … (welche Erkenntnis?)
```

Worauf die Lehrkraft achtet, steht in den [Rubrik-Vorlagen]({{% relref "lehrkraefte/rubriken" %}}) — dieselben Kriterien wie in P1, angewendet auf den Messknoten.

## 3. Retrospektive (20 min)

Format **Start · Stop · Continue**, wie in P1 — mit einem Unterschied: Schaut diesmal auch auf eure **Vorsätze aus der P1-Retro** zurück. Habt ihr sie umgesetzt?

| Schritt | Zeit | Was passiert |
|---------|------|--------------|
| Still schreiben | 5 min | Start / Stop / Continue, eine Idee pro Zettel |
| Vorstellen und ordnen | 8 min | Reihum vorlesen, Ähnliches zusammenschieben |
| Entscheiden | 5 min | 2 Punkte pro Person, die meistpunktigen Zettel werden Vorsätze für **P3** |
| Festhalten | 2 min | Foto, Vorsätze in die `README.md` unter **Retrospektive** |

Denkanstöße: Wie lief das Löten in der Gruppe? Hat das Gruppenpuzzle beim Onshape geholfen? War die Verteilung Hardware/Software/Gehäuse fair?

## 4. Journal-Abgabe (15 min)

{{% notice style="primary" title="Journalauftrag 7 · Projektrückblick P2" icon="book" %}}
Datei `p2/woche-JJJJMMTT.md` mit dem Datum von heute:

```markdown
# P2 · <Datum> · Projektrückblick
Buchseite: [Woche 7 · Review und Retrospektive]({{% ref "projekte/p2-raumklima/woche-07-review-retro" %}})

## Unser Messknoten
Ein Satz, ein Foto des hängenden Geräts, Link zum Team-Repository.

## Mein bester Beitrag
Ein Code-Ausschnitt oder ein Teil des Gehäuses, den du selbst gemacht hast, und was daran gut ist.

## Selbsteinschätzung
| Ich kann … | 1 | 2 | 3 | 4 | Beleg (Link) |
|------------|---|---|---|---|--------------|
| den Weg eines Messwerts von der Erfassung bis zur Analyse benennen (Sensor → WLAN → Broker → Server → Datasette) | | | | | |
| ein Gerät mit Sensoren und grundlegender Netzwerkfunktionalität in Betrieb nehmen | | | | | |
| die Grundidee eines lokalen Netzwerks und eines einfachen Protokolls (MQTT) erklären und ein Gerät eigenständig einbinden | | | | | |
| erklären, welche Faktoren den Energieverbrauch eines digitalen Systems beeinflussen, und ein System danach beurteilen | | | | | |
| ein digitales Artefakt (das Gehäuse) erstellen und fremde Teile unter Beachtung der Lizenz weiterverwenden | | | | | |

1 = noch nicht · 2 = mit Hilfe · 3 = selbstständig · 4 = kann es anderen erklären

## Retrospektive
Die Vorsätze eures Teams für P3, und ein persönlicher Vorsatz.

## Feedback
Das Feedback aus der Präsentation, in einem Satz, und was du davon hältst.
```
{{% /notice %}}

**Checkliste vor dem letzten Commit:**

- [ ] Zu jeder P2-Doppelstunde gibt es einen Eintrag `p2/woche-JJJJMMTT.md`.
- [ ] Journalaufträge 1–7 sind beantwortet, außer in Stunden, in denen du nicht da warst (dort „Nicht anwesend.").
- [ ] Bilder liegen in `images/` und werden angezeigt.
- [ ] `README.md` des Team-Repositorys hat Abschnitte **Hardware**, **Gehäuse**, **Weg der Daten** und **Retrospektive**.
- [ ] Keine Passwörter (MQTT-Zugangsdaten!) im Repository committet.

Commit-Nachricht: `P2 <Datum>: Projektrückblick, Abgabe P2`.

## 5. Abschlussquiz P2

{{< quiz title="Abschlussquiz · P2 Raumklima" >}}
{{< question correct="2" >}}
Welchen Weg nimmt ein Messwert vom Sensor bis zur Auswertung?
---
Sensor → Datasette → Mosquitto → SQLite
Sensor → Pico → Mosquitto-Broker → ingest.py → SQLite → Datasette
Sensor → WLAN-Router → Datasette direkt
Sensor → Pico → USB-Kabel → PC → Excel
---
Der Pico liest den Sensor, veröffentlicht per MQTT an den Broker, `ingest.py` abonniert und speichert in SQLite, Datasette liest daraus.
{{< /question >}}
{{< question correct="4" >}}
Warum braucht der Messknoten keine eigene Echtzeituhr?
---
Weil der SCD41 die Uhrzeit mitliefert.
Weil Zeit in P2 keine Rolle spielt.
Weil MQTT automatisch Zeitstempel erzeugt.
Weil der Server beim Empfang jeder Nachricht den Zeitstempel selbst setzt.
---
Die Zeit kommt vom Server, nicht vom Board — das spart Hardware und vermeidet eine falsch gestellte Uhr.
{{< /question >}}
{{< question correct="1" >}}
Warum liegt die SCD41-Logik (`ampel_farbe`) in `logik.py` statt direkt im Hauptprogramm?
---
Damit sie ohne Hardware getestet werden kann, wie schon in P1.
Weil `main.py` sonst zu lang wäre.
Weil `logik.py` schneller läuft.
Das spielt keine Rolle, Hauptsache der Code läuft.
---
Dieselbe Trennung wie in P1: Logik ohne Hardware-Import lässt sich am PC prüfen.
{{< /question >}}
{{< question correct="3" >}}
Ein Team möchte, dass sein Messknoten öfter sendet, um die Daten "genauer" zu machen. Was spricht dagegen?
---
Häufigeres Senden ist technisch unmöglich.
Der SCD41 kann nur einmal pro Minute messen.
Es erhöht Energieverbrauch und Netzwerklast, ohne die Auswertung (Stundenmittelwerte) wirklich zu verbessern.
Der Broker erlaubt maximal eine Nachricht pro Stunde.
---
Genau die Abwägung aus Woche 6: mehr Daten sind nicht automatisch besser, wenn sie nur Ressourcen kosten.
{{< /question >}}
{{< question correct="2" >}}
Warum zählt das Gehäuse nur als **ergänzende** Evidenz für TB 08/TB 09 und nicht als Hauptbeleg?
---
Weil es schlecht konstruiert ist.
Weil der Lehrplantext (Blatt 2) keine CAD-/3D-Formulierung enthält, die Hauptevidenz liegt in P5 bzw. P1.
Weil nur ein Teil der Teams ein Gehäuse baut.
Weil Onshape kein zugelassenes Werkzeug ist.
---
Siehe ADR 0003: Nur die aktuelle Lehrplanfassung zählt, und die nennt an dieser Stelle kein CAD.
{{< /question >}}
{{< /quiz >}}

## Ausblick: P3 KI-Labor

Ihr habt jetzt ein Messnetz, das laufend echte Daten sammelt — genau die Art von Datensatz, mit dem sich Muster erkennen lassen. In [P3 KI-Labor]({{% relref "projekte/p3-ki-labor" %}}) geht es um Entscheidungsbäume, maschinelles Lernen und neuronale Netze. Eure Raumklima-Daten kommen dort als Übungsdatensatz wieder vor, bevor sie in **P4** (SQL) und **P5** (Web-Dashboard) noch einmal im Zentrum stehen. Die Vorsätze aus der heutigen Retrospektive nehmt ihr mit.
