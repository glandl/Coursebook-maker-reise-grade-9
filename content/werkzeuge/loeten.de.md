+++
title = "Löten & Lochraster"
weight = 7
+++

Auf dem Steckbrett hält eine Schaltung nur, solange niemand an einem Kabel hängen bleibt. Für ein Gehäuse übertragt ihr sie auf eine **Lochrasterplatine** und **lötet** die Bauteile fest. Die Pico bleibt gesteckt: Sie wird über eine **Stiftleiste** auf der Platine und **Buchse-Buchse-Kabel** verbunden. Weil die Pins gleich bleiben (Kurs-Verkabelung), läuft euer Code danach **ohne Änderung** weiter.

{{% notice style="warning" title="Sicherheit: vor dem ersten Einschalten des Lötkolbens" %}}
- Die Spitze ist **rund 350 °C** heiß. Der Lötkolben liegt **immer in der Ablage**, nie auf dem Tisch.
- **Schutzbrille** tragen: Beim Abzwicken fliegen Drahtenden, heißes Zinn kann spritzen.
- **Lüften oder Absaugung einschalten.** Den Rauch nicht direkt einatmen.
- Lange Haare zusammenbinden, Kabel nicht über die heiße Spitze führen.
- Beim Löten nicht essen oder trinken, danach **Hände waschen**.
- Verbrannt? Sofort **10 Minuten unter kaltes Wasser** und der Lehrkraft Bescheid geben.
{{% /notice %}}

## Material

| Was | Hinweis |
|-----|---------|
| Lötstation | etwa 350 °C für bleifreies Lötzinn |
| Lötzinn, **bleifrei**, ⌀ 0,8–1 mm | mit Flussmittelkern |
| Lochrasterplatine (Lötpunkte, Raster 2,54 mm) | jeder Lötpunkt ist einzeln, Verbindungen macht ihr selbst |
| Stiftleiste (Raster 2,54 mm) | für die Verbindung zur Pico |
| Buchse-Buchse-Kabel | von der Stiftleiste zur Pico |
| Seitenschneider, Pinzette, Schutzbrille | |
| Multimeter | für die Durchgangsprüfung |
| Messingschwamm oder feuchter Schwamm | Spitze reinigen |

## Teil 1 · Plan auf Papier

Erst planen, dann löten. Ein Fehler auf Papier kostet einen Radiergummi, auf der Platine eine halbe Stunde.

1. Nehmt **Karopapier**: ein Kästchen = ein Loch.
2. Zeichnet die Bauteile von **oben** (Bauteilseite) ein: LEDs, Widerstände, Taste, Summer, Sensor.
3. Setzt die **Stiftleiste an den Rand**. Jeder Stift bekommt eine Beschriftung: `GP15`, `GP14`, …, `3V3`, `GND`.
4. Zeichnet die Verbindungen ein. Eine durchgehende **GND-Leitung** und eine **3V3-Leitung** sparen viele Kabel.
5. Prüft die **Polung**: Das lange Beinchen der LED (Anode) zeigt zum Pin, das kurze zum Widerstand bzw. zu GND.

{{% notice style="tip" title="Achtung, Spiegelung" %}}
Gelötet wird auf der **Unterseite**. Dort ist alles **seitenverkehrt**. Legt den Plan beim Löten umgedreht daneben oder zeichnet die Unterseite gleich als zweite Skizze.
{{% /notice %}}

Den Plan fotografiert ihr und legt ihn ins Team-Repository, z. B. als `gehaeuse/lochraster-plan.jpg`.

## Teil 2 · Eine Lötstelle in fünf Schritten

1. **Spitze vorbereiten:** kurz am Schwamm abstreifen, einen Hauch Zinn auf die Spitze geben. Eine glänzende Spitze leitet die Wärme.
2. **Erhitzen:** Spitze so anlegen, dass sie **Lötpunkt und Beinchen gleichzeitig** berührt. 1–2 Sekunden warten.
3. **Zinn zuführen:** Lötzinn an die **Stelle** halten, nicht an die Spitze. Es fließt um das Beinchen.
4. **Zuerst das Zinn weg, dann den Kolben.**
5. **3 Sekunden nicht wackeln**, bis das Zinn fest ist. Danach das Beinchen knapp über der Lötstelle abzwicken und dabei festhalten, damit es nicht wegfliegt.

So sieht eine gute Lötstelle aus: ein **kleiner Kegel**, wie ein Vulkan, der Lötpunkt ist ganz bedeckt. Bleifreies Zinn glänzt weniger als bleihaltiges, **leicht matt ist normal**.

Verbindungen zwischen Lötpunkten macht ihr auf der Unterseite: das Beinchen eines Bauteils **umbiegen** und zum nächsten Punkt führen, oder ein Stück Draht einlöten.

| Fehler | So erkennst du ihn | Abhilfe |
|--------|-------------------|---------|
| **Kalte Lötstelle** | grau, krümelig, Beinchen wackelt | nachheizen, eine Spur frisches Zinn dazu |
| **Lötbrücke** | Zinn verbindet zwei Punkte, die getrennt sein sollen | Kolben durch die Brücke ziehen, notfalls Entlötlitze |
| **Zu viel Zinn** | dicke Kugel statt Kegel | nachheizen, überschüssiges Zinn mit der Spitze abziehen |
| **Bauteil verkehrt** | LED leuchtet nicht | auslöten, umdrehen. Darum vorher die Polung prüfen. |

## Teil 3 · Prüfen, bevor Strom drauf kommt

Mit dem **Multimeter im Durchgangsmodus** (Symbol mit Lautsprecher oder Diode): Zwei Messspitzen berühren zwei Punkte, **Piepen = verbunden**.

1. **3V3 gegen GND: Es darf nicht piepen.** Piept es, gibt es einen Kurzschluss. Erst suchen, dann anschließen.
2. Jede Leitung aus eurem Plan einmal prüfen: Stift `GP15` bis zum Widerstand, Widerstand bis zur LED …
3. Erst dann die Pico über die Buchse-Buchse-Kabel anschließen und mit USB verbinden.
4. Euer Testprotokoll aus `TESTS.md` noch einmal durchgehen. Der Code bleibt gleich, also muss alles wie auf dem Steckbrett funktionieren.

## Zum Weiterlesen

- [Adafruit Guide to Excellent Soldering](https://learn.adafruit.com/adafruit-guide-excellent-soldering) (Englisch, mit vielen Fotos guter und schlechter Lötstellen)
- [SparkFun: How to Solder, Through-Hole Soldering](https://learn.sparkfun.com/tutorials/how-to-solder-through-hole-soldering) (Englisch)
