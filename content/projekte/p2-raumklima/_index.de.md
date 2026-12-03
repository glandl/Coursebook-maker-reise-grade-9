+++
title = "P2 · Raumklima / IoT"
weight = 20
aliases = ["/projekte/p2-wetterstation/"]
+++

**Dauer:** ~7 Wochen · **Team:** wie in P1 · **Board:** Raspberry Pi Pico 2 W · **Themenbereiche:** 04, 05, 01, 11 (ergänzend 08)

## Worum geht es?

Wie gut ist die Luft in unseren Klassenzimmern? Jedes Team baut einen **Messknoten**: eine Pico 2 W mit einem **CO₂-Sensor** (SCD41), der auch Temperatur und Luftfeuchte misst. Eine **Ampel** zeigt im Raum, wann gelüftet werden muss. Über das WLAN der Schule schickt der Messknoten seine Messwerte an den **Schulserver**, wo sie gespeichert werden.

Alle Messknoten zusammen bilden ein **Messnetz** über die ganze Schule. Sie bleiben bis zum Schulschluss hängen. Mit den gesammelten Daten arbeitet ihr später weiter: In **P4 Datendetektive** fragt ihr sie mit SQL ab, in **P5 Web-Portfolio** baut ihr ein Web-Dashboard dafür.

## Das Endprodukt

1. Ein **Messknoten**: Pico 2 W, SCD41 und Ampel auf einer gelöteten Lochrasterplatine, in einem **Gehäuse**, das ihr in Onshape konstruiert und auf dem 3D-Drucker der Schule druckt. Er hängt in einem Klassenzimmer und sendet.
2. Der **Quellcode** im Team-Repository, aufgebaut wie in P1 (`hardware.py`, `logik.py`, `main.py`, Tests).
3. Ein Diagramm vom **Weg der Daten**: vom Sensor über WLAN und MQTT bis in die Datenbank.
4. Eine erste **Auswertung** eurer Daten und eine Antwort auf die Frage: Lüften oder Heizen, was kostet wie viel Energie?
5. Präsentation beim Review und eure **Lernjournal-Einträge**.

## Lernziele (Lehrplan)

| TB | Kompetenz (Lehrplan-Wortlaut) | Schulstufe |
|----|-------------------------------|-----------|
| 01 Daten und Informationen | den Weg von Daten von der Erfassung bis zur Analyse untersuchen und benennen, von welchen Akteurinnen und Akteuren sie zu welchen Zwecken genutzt und erfasst werden. | 9 |
| 04 Systeme | Rechnersysteme mit Peripherie, Sensoren oder Aktoren sowie grundlegender Netzwerkfunktionalität konfigurieren und für lebensweltliche Aufgaben einsetzen. *(Netzwerk-Teil; der Geräte-Teil war P1)* | 10 |
| 05 Netzwerke | die Grundidee lokaler Netzwerke sowie einfache Protokolle erklären und ein Gerät eigenständig in ein lokales Netzwerk einbinden. | 9 |
| 11 Verantwortung | erklären, welche technischen Faktoren (zB Rechenleistung, Datenübertragung, Speicherung) den Energie- und Ressourcenverbrauch digitaler Systeme beeinflussen und Systeme nachhaltig gestalten. | 9 |
| 08 Digitale Kreativität *(ergänzend)* | digitale Artefakte … erstellen, anpassen und unter Berücksichtigung von geistigem Eigentum verantwortungsvoll weiterverwenden: das Gehäuse. | 9 |

## Ablauf (Rahmen)

| Woche | Inhalt |
|-------|--------|
| 1 | **Kickoff:** Raumklima, CO₂ und Lüften · User Stories für den Messknoten · SCD41 am Steckbrett |
| 2 | **WLAN und MQTT:** Der Messknoten sendet, die Messwerte kommen auf dem Server an |
| 3 | **Löten:** Ampel auf die Lochrasterplatine · **Sprint-Review 1** |
| 4 | **Onshape** für alle, mit den Expert:innen aus der P1-Erweiterung · Gehäuse konstruieren, Testdruck |
| 5 | Enddruck, Einbau, **Messknoten aufhängen** |
| 6 | Erste Auswertung der Daten · Lüften oder Heizen? Was verbraucht der Messknoten selbst? |
| 7 | **Review & Retro** |

Das Gehäuse hat in P2 drei feste Muss-Stories: Die Luft muss zum Sensor kommen (und der Sensor weg von der warmen Pico), die Ampel muss von der letzten Reihe aus sichtbar sein, und der Messknoten muss an die Wand mit USB-Kabel. Ist das Gehäuse in Woche 5 noch nicht fertig, hängt der Messknoten erst einmal ohne.

## Werkzeuge

- [Python & Thonny]({{% relref "werkzeuge/python-thonny" %}}) und [MicroPython-Boards]({{% relref "werkzeuge/micropython-boards" %}}) wie in P1
- [Löten & Lochraster]({{% relref "werkzeuge/loeten" %}}) — Woche 3
- [Onshape]({{% relref "werkzeuge/onshape" %}}) — Woche 4
- [Bausteine: SCD41]({{% relref path="werkzeuge/bausteine/scd41-sensor" lang="de" %}}) und [WLAN/MQTT]({{% relref path="werkzeuge/bausteine/wlan-mqtt" lang="de" %}}) — Woche 1–2
