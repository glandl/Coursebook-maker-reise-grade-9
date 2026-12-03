+++
title = "Erweiterung · Gehäuse für dein Gadget"
weight = 8
+++

**Für wen:** Teams, deren Muss-Stories fertig und getestet sind. Die Erweiterung ist **freiwillig**. Ihr arbeitet in eurem eigenen Tempo, etwa **2–3 Doppelstunden** plus Hausübung.

**Worum es geht:** Euer Gadget zieht vom Steckbrett auf eine **Lochrasterplatine** und bekommt ein **Gehäuse**, das ihr in Onshape konstruiert und auf dem 3D-Drucker der Schule druckt. Aus dem Versuchsaufbau wird ein Gerät, das man in die Hand nehmen kann.

{{% notice style="info" title="Was ihr am Ende habt" %}}
- Die Schaltung ist auf eine Lochrasterplatine gelötet und läuft mit eurem unveränderten Code.
- Ein Onshape-Dokument mit Unterteil und Deckel, aufgebaut aus **Variablen**.
- Ein Testdruck, ein Enddruck und im Team-Repository der Ordner `gehaeuse/` mit Maßen, STL-Dateien und Lizenz.
- Dein Journal-Eintrag zur Erweiterung.
{{% /notice %}}

{{% notice style="tip" title="Ihr seid die Expert:innen für P2" %}}
In P2 baut **jedes** Team einen Messknoten mit Gehäuse. Wer die Erweiterung jetzt macht, hilft dort den anderen Teams als Expert:in.
{{% /notice %}}

## Ablauf

| Stufe | Was | Werkzeug |
|-------|-----|----------|
| 0 | User Stories für das Gehäuse, Karten aufs Kanban-Board | `ANFORDERUNGEN.md` |
| 1 | Schaltung auf die Lochrasterplatine löten | [Löten & Lochraster]({{% relref "werkzeuge/loeten" %}}) |
| 2 | Messen | Messschieber |
| 3 | Modell konstruieren | [Onshape]({{% relref "werkzeuge/onshape" %}}) |
| 4 | Testdruck einer kritischen Stelle | 3D-Drucker (Lehrkraft) |
| 5 | Enddruck, Einbau, Test | 3D-Drucker, `TESTS.md` |

Die Reihenfolge ist wichtig: **Erst die Platine, dann das Gehäuse.** Die gelötete Platine bestimmt die Maße. Wird die Zeit knapp, dürft ihr nach Stufe 1 aufhören, eine sauber gelötete Platine ist schon ein Ergebnis.

## Stufe 0 · Was soll das Gehäuse können?

Schreibt **2–3 User Stories** für das Gehäuse in eure `ANFORDERUNGEN.md`, mit Annahmekriterien, die man **nachmessen** kann. Beispiele:

```markdown
## Gehäuse

### G1 · Taste von außen (Muss)
Als Benutzer:in möchte ich die Taste drücken, ohne das Gehäuse zu öffnen,
damit ich das Gadget im geschlossenen Zustand bedienen kann.
- [ ] Die Taste ragt mindestens 2 mm aus dem Gehäuse.
- [ ] 10-mal drücken, 10-mal reagiert das Gadget.

### G2 · Strom ohne Ausbauen (Muss)
Als Benutzer:in möchte ich das USB-Kabel einstecken, ohne den Deckel abzunehmen,
damit ich das Gadget überall anschließen kann.
- [ ] Der USB-Stecker lässt sich bei geschlossenem Deckel einstecken.

### G3 · Deckel hält (Soll)
- [ ] Der Deckel hält ohne Kleber, wenn man das Gehäuse umdreht und schüttelt.
```

Denkt an alles, was nach außen muss: **Licht** für einen Lichtsensor, **Sicht** für einen Bewegungsmelder, **Löcher** für den Summer, **Platz** für LEDs.

## Stufe 1 · Auf die Lochrasterplatine

Auf die Platine kommen LEDs, Widerstände, Taste, Summer und Sensoren, dazu eine **Stiftleiste** am Rand. Die **Pico bleibt gesteckt** und wird über **Buchse-Buchse-Kabel** mit der Stiftleiste verbunden.

1. Plan auf Karopapier, Foto als `gehaeuse/lochraster-plan.jpg` ins Repository.
2. Löten in Zweierteams, wie in [Löten & Lochraster]({{% relref "werkzeuge/loeten" %}}) beschrieben. Die Lehrkraft gibt vorher die Sicherheitseinweisung.
3. **Durchgangsprüfung**, dann anschließen.
4. Testprotokoll aus `TESTS.md` noch einmal durchgehen. Die Pins sind dieselben wie in der Kurs-Verkabelung, also bleibt euer Code unverändert.

## Stufe 2 · Messen

Mit dem **Messschieber** messt ihr alles, was ins Gehäuse soll, und tragt es in `gehaeuse/MASSE.md` ein:

```markdown
| Teil | Länge | Breite | Höhe | Notiz |
|------|-------|--------|------|-------|
| Lochrasterplatine mit Bauteilen | | | | höchstes Bauteil? |
| Pico 2 W | 51 | 21 | | Befestigungslöcher ⌀ 2,1 mm |
| Platz für die Kabel | | | | Stecker brauchen Höhe! |

| Öffnung | Seite | Abstand vom linken Rand | Abstand vom Boden | Größe |
|---------|-------|-------------------------|-------------------|-------|
| Taste | oben | | | |
| USB | links | | | |
```

Ihr messt die **Bauteile**. Die Innenmaße des Gehäuses sind die Bauteilmaße **plus Spiel** (0,3–0,5 mm). Die Buchse-Buchse-Kabel brauchen mehr Platz, als man denkt: Steckt sie beim Messen an.

## Stufe 3 · Konstruieren

Arbeitet die [Onshape-Anleitung]({{% relref "werkzeuge/onshape" %}}) durch und baut dann euer Gehäuse:

1. **Variablen** aus euren Messwerten anlegen: `innen_l`, `innen_b`, `innen_h`, `wand`, `spiel`.
2. Box aus den Variablen, **Shell**, dann den **Deckel** als zweites Teil.
3. **Öffnungen** aus der Maßtabelle, vom Rand aus bemaßt.
4. **Schraubdome** oder Auflagen für die Platine und die Pico.

**Prüfstein:** Ändert testweise `innen_l` um 10 mm. Wandert alles richtig mit? Wenn nicht, hängt irgendwo eine feste Zahl statt einer Variablen.

**Fremde Teile:** Übernehmt ihr etwas von [Printables](https://www.printables.com/), etwa eine Tastenkappe, prüft die Lizenz und tragt es in `gehaeuse/README.md` ein (siehe [Teile von anderen weiterverwenden]({{% relref "werkzeuge/onshape" %}}#teile-von-anderen-weiterverwenden)). Euer eigenes Modell bekommt dort ebenfalls eine Lizenz.

## Stufe 4 · Testdruck

Ein ganzes Gehäuse zu drucken dauert über eine Stunde. Wenn dann die Taste nicht ins Loch passt, war die Stunde umsonst. Druckt darum zuerst nur die **kritischste Stelle**, z. B. eine Ecke mit der Tasten- und der USB-Öffnung.

1. In Onshape das Part Studio **duplizieren** (rechte Maustaste auf den Tab → **Duplicate**) und dort mit einem **Extrude, Remove** alles wegschneiden außer der kritischen Stelle.
2. Als `gehaeuse/test-<stelle>.stl` exportieren, committen, der Lehrkraft Bescheid geben.
3. Passt es? Wenn nicht: Variable anpassen, nicht neu zeichnen.

## Stufe 5 · Enddruck, Einbau, Test

1. `gehaeuse/unterteil.stl` und `gehaeuse/deckel.stl` exportieren, committen, der Lehrkraft Bescheid geben.
2. **Pro Team gibt es einen Testdruck und einen Enddruck.** Braucht ihr einen weiteren Druck, schreibt ihr vorher in `gehaeuse/README.md` unter **Änderungen**, was ihr geändert habt und warum.
3. Einbauen und das Testprotokoll aus `TESTS.md` **mit geschlossenem Gehäuse** wiederholen. Dann eure Gehäuse-Stories abhaken.
4. Fotos ins Repository, `README.md` um einen Abschnitt **Gehäuse** ergänzen.

## Journal

{{% notice style="primary" title="Journalauftrag · Erweiterung Gehäuse" icon="book" %}}
Datei `p1/erweiterung-gehaeuse.md`:

```markdown
# P1 · Erweiterung · Gehäuse · <Datum>

## Vom Steckbrett zum Gerät
Foto vorher (Steckbrett) und nachher (im Gehäuse).

## Was nicht gepasst hat
Was war beim Testdruck oder Enddruck falsch? Welche Variable habt ihr geändert, um wie viel?

## Weiterverwendet und lizenziert
Welche fremden Teile habt ihr verwendet, mit welcher Lizenz? Welche Lizenz hat euer Modell, und warum?

## Selbsteinschätzung
| Ich kann … | 1 | 2 | 3 | 4 | Beleg (Link) |
|------------|---|---|---|---|--------------|
| ein reales Objekt vermessen und als 3D-Modell mit Variablen abstrahieren | | | | | |
| ein digitales Artefakt erstellen und fremde Teile unter Beachtung der Lizenz weiterverwenden | | | | | |
| eine Schaltung sauber löten und vor dem Einschalten prüfen | | | | | |
```

Committen, fertig.
{{% /notice %}}
